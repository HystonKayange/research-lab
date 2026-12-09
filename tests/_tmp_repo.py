"""Temporary repository roots for tests that drive scripts via ``--repo-root``.

Why this exists
---------------
Several tests passed the *real* repository root to a script's ``main()``. Two
consequences followed, both observed on 2026-12-09 (D-0022):

* The scripts wrote their outputs into tracked ``data/`` files, silently
  de-freezing research artifacts -- an execution plan was regenerated and a
  tracked metadata file was deleted and not restored.
* ``lm_common.verify_frozen_split`` hashes **every** entry in the split's
  ``checksums.json``, and that file lists ``test/*``. So any training run or
  dry-run plan reads the locked LM test split as part of its integrity check.

The roots built here mirror the frozen inputs a script legitimately needs while
omitting the locked LM test split, so the integrity check still passes and no
restricted file is touched. Frozen inputs are symlinked rather than copied: the
checksums stay valid without duplicating megabytes of corpus text, and every
write lands in the temporary directory.

Tests using these roots are strictly stronger than the originals: they prove the
scripts work with the locked split absent, which is the configuration a
reproducer without the sealed data would actually have.
"""

from __future__ import annotations

import contextlib
import json
import shutil
import tempfile
from collections.abc import Iterator
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]

DEFAULT_CORPUS = "chichewa_corpus_v0.1"


def is_locked_split_entry(rel: str) -> bool:
    """Does this ``checksums.json`` key name locked LM test material?"""
    parts = Path(rel).parts
    return "test" in parts or Path(rel).name == "test_documents.jsonl"


@contextlib.contextmanager
def lm_repo_without_test_split(corpus: str = DEFAULT_CORPUS) -> Iterator[Path]:
    """Yield a temporary repo root holding train/validation but no test split.

    Symlinks: ``configs/``, ``data/tokenizers/``, and the train and validation
    split directories. Real directories, writable by the script under test:
    ``data/metadata/``, ``data/reports/``, ``data/models/``, and the split's
    ``metadata/`` (which carries a filtered ``checksums.json``).
    """
    with tempfile.TemporaryDirectory(prefix="mthandizi-repo-") as td:
        root = Path(td)

        (root / "configs").symlink_to(REPO / "configs", target_is_directory=True)

        data = root / "data"
        data.mkdir()
        (data / "tokenizers").symlink_to(
            REPO / "data" / "tokenizers", target_is_directory=True
        )
        for name in ("metadata", "reports", "models"):
            (data / name).mkdir()

        split_src = REPO / "data" / "splits" / corpus
        split_dst = data / "splits" / corpus
        split_dst.mkdir(parents=True)
        for part in ("train", "validation"):
            (split_dst / part).symlink_to(split_src / part, target_is_directory=True)

        meta_src = split_src / "metadata"
        meta_dst = split_dst / "metadata"
        meta_dst.mkdir()
        shutil.copy2(meta_src / "FROZEN_SPLIT.json", meta_dst / "FROZEN_SPLIT.json")

        checksums = json.loads(
            (meta_src / "checksums.json").read_text(encoding="utf-8")
        )
        kept = {
            rel: digest
            for rel, digest in checksums.items()
            if not is_locked_split_entry(rel)
        }
        if not kept:
            raise RuntimeError("filtered every checksum entry; fixture is wrong")
        if len(kept) == len(checksums):
            raise RuntimeError(
                "no locked entries filtered; checksums.json layout changed and "
                "this fixture would read the LM test split"
            )
        (meta_dst / "checksums.json").write_text(
            json.dumps(kept, indent=2) + "\n", encoding="utf-8"
        )

        # Make every kept checksum entry resolvable. train/ and validation/ are
        # already symlinked as whole directories; anything else (split-root
        # files such as README.md, and the metadata documents) is linked here,
        # so verify_frozen_split can hash exactly what it expects.
        for rel in kept:
            dst = split_dst / rel
            if dst.exists():
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.symlink_to(split_src / rel)

        missing = [rel for rel in kept if not (split_dst / rel).is_file()]
        if missing:
            raise RuntimeError(f"fixture could not resolve checksum entries: {missing}")

        yield root


MORPH_DEV = "data/research/morphology_benchmark_v0.1/development"


@contextlib.contextmanager
def morphology_repo_without_pass2() -> Iterator[Path]:
    """Yield a temporary root holding pass-1 annotations but no pass-2 file.

    ``measure_annotation_self_consistency`` reports
    ``status=awaiting_pass2_reannotation`` when the delayed re-annotation is
    absent. Asserting that against the real repository was fragile: once pass 2
    landed, the stored report said ``compared`` and the test went stale while
    still overwriting a tracked artifact on every run. Here the condition is
    constructed instead of assumed.
    """
    with tempfile.TemporaryDirectory(prefix="mthandizi-morph-") as td:
        root = Path(td)
        dev_src = REPO / MORPH_DEV
        dev_dst = root / MORPH_DEV
        (dev_dst / "annotations").mkdir(parents=True)
        (root / "data" / "reports").mkdir(parents=True)

        # Pass 1 and the blinded review id list are inputs; link them read-only.
        (dev_dst / "annotations" / "annotator_a_full_200.jsonl").symlink_to(
            dev_src / "annotations" / "annotator_a_full_200.jsonl"
        )
        review_ids = dev_src / "self_review_25_blinded.jsonl"
        if review_ids.is_file():
            (dev_dst / "self_review_25_blinded.jsonl").symlink_to(review_ids)

        # Pass 2 is deliberately absent.
        pass2 = dev_dst / "annotations" / "annotator_a_self_review_25_annotations.jsonl"
        if pass2.exists():
            raise RuntimeError("fixture must not provide pass 2")

        yield root


def write_canary_acceptance(root: Path, *, accepted: bool, corpus: str = DEFAULT_CORPUS) -> Path:
    """Place a canary-acceptance record in a temporary root."""
    path = root / "data/metadata/lm_baselines_v0_1_canary_acceptance.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"accepted": accepted}), encoding="utf-8")
    return path
