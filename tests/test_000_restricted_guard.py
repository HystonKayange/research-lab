#!/usr/bin/env python3
"""Install the restricted-path guard, then prove it fails closed.

This module is named ``test_000_*`` deliberately. Both ``unittest discover`` and
pytest collect modules in sorted order, so importing this file installs the
guard before any other test module is imported. That makes the naive command
``python -m unittest discover -s tests`` safe by default, which is the exact
command that caused the 2026-12-09 incident (D-0022, pending).

Do not rename this module without re-checking that it still sorts first.
"""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import _restricted_guard as guard  # noqa: E402

# Installed at import time, before any sibling test module loads.
guard.install()

REPO = guard.REPO_ROOT


class GuardIsActive(unittest.TestCase):
    def test_guard_installed_at_import(self) -> None:
        self.assertTrue(guard.status()["installed"])

    def test_repo_root_is_this_repository(self) -> None:
        self.assertTrue((REPO / "docs/research").is_dir())


class RestrictedReadsAreRefused(unittest.TestCase):
    """Locked paths must raise *before* any file is opened."""

    def _assert_refused(self, rel: str) -> None:
        target = REPO / rel
        with self.assertRaises(guard.RestrictedPathError):
            target.read_text(encoding="utf-8")
        with self.assertRaises(guard.RestrictedPathError):
            open(target, "r", encoding="utf-8")

    def test_holdout_manifest_refused(self) -> None:
        self._assert_refused(
            "data/research/morphology_benchmark_v0.1/locked/holdout_manifest.json"
        )

    def test_sealed_payload_refused(self) -> None:
        self._assert_refused(
            "data/research/morphology_benchmark_v0.1/locked/holdout_payload.sealed.json"
        )

    def test_release_blocked_marker_refused(self) -> None:
        # Stricter than scripts/security/check_public_repository.py on purpose:
        # that allowlist answers "may this file be published?", which is a
        # different question from "may a test touch the lock area at all?".
        self._assert_refused(
            "data/research/morphology_benchmark_v0.1/locked/RELEASE_BLOCKED"
        )

    def test_lm_test_split_refused(self) -> None:
        self._assert_refused("data/splits/chichewa_corpus_v0.1/test/combined.txt")

    def test_lm_test_metadata_refused(self) -> None:
        self._assert_refused(
            "data/splits/chichewa_corpus_v0.1/metadata/test_documents.jsonl"
        )

    def test_tokenizer_test_metrics_refused(self) -> None:
        self._assert_refused(
            "data/tokenizers/chichewa_corpus_v0.1/baselines_v0.1/evaluation/test_metrics.json"
        )

    def test_permitted_research_paths_still_readable(self) -> None:
        readable = REPO / "docs/research/MORPHOLOGY_EVALUATOR_SPEC_v0_1.md"
        self.assertIn("strict-internal-boundary", readable.read_text(encoding="utf-8"))

    def test_train_and_validation_splits_still_readable(self) -> None:
        for rel in (
            "data/splits/chichewa_corpus_v0.1/train/combined.txt",
            "data/splits/chichewa_corpus_v0.1/validation/combined.txt",
        ):
            restricted, _ = guard.is_restricted_read(REPO / rel)
            self.assertFalse(restricted, rel)


class InTreeWritesAreRefused(unittest.TestCase):
    """The 2026-12-09 regression: a test run rewrote tracked frozen reports."""

    def test_frozen_report_write_refused(self) -> None:
        target = REPO / "data/reports/morphology_single_annotator_quality_v0_1.json"
        with self.assertRaises(guard.RestrictedPathError):
            target.write_text("{}", encoding="utf-8")
        with self.assertRaises(guard.RestrictedPathError):
            open(target, "w", encoding="utf-8")

    def test_execution_plan_write_refused(self) -> None:
        target = REPO / "data/reports/lm_baselines_v0_1_execution_plan.md"
        with self.assertRaises(guard.RestrictedPathError):
            target.write_text("x", encoding="utf-8")

    def test_append_and_update_modes_refused(self) -> None:
        target = REPO / "data/reports/SOURCE_ATTRIBUTION.md"
        for mode in ("a", "r+", "w+", "x"):
            with self.assertRaises(guard.RestrictedPathError):
                open(target, mode, encoding="utf-8")

    def test_rename_into_tree_refused(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "payload.json"
            src.write_text("{}", encoding="utf-8")
            with self.assertRaises(guard.RestrictedPathError):
                os.replace(src, REPO / "data/reports/injected.json")

    def test_tempdir_writes_are_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            probe = Path(td) / "ok.txt"
            probe.write_text("fine", encoding="utf-8")
            self.assertEqual(probe.read_text(encoding="utf-8"), "fine")

    def test_bytecode_cache_writes_are_allowed(self) -> None:
        protected, _ = guard.is_protected_write(REPO / "tests/__pycache__/x.pyc")
        self.assertFalse(protected)

    def test_virtualenv_writes_are_allowed(self) -> None:
        protected, _ = guard.is_protected_write(REPO / ".venv/lib/x.py")
        self.assertFalse(protected)


class InTreeDeletionsAreRefused(unittest.TestCase):
    """A write-only guard is a trap: see the 2026-12-09 canary-acceptance loss.

    ``test_full_blocked_without_acceptance`` removes a tracked file and restores
    it in a ``finally`` block. When removal was unguarded but the restoring
    write was blocked, the file was lost. Removal must therefore fail first.
    Each assertion below confirms the target still exists afterwards.
    """

    def test_tracked_file_removal_refused(self) -> None:
        target = REPO / "data/metadata/lm_baselines_v0_1_canary_acceptance.json"
        for attempt in (
            lambda: target.unlink(),
            lambda: os.unlink(target),
            lambda: os.remove(target),
        ):
            with self.assertRaises(guard.RestrictedPathError):
                attempt()
        self.assertTrue(target.is_file(), "guard must refuse before removing")

    def test_tracked_directory_removal_refused(self) -> None:
        import shutil

        reports = REPO / "data/reports"
        for attempt in (
            lambda: shutil.rmtree(reports),
            lambda: os.rmdir(reports),
        ):
            with self.assertRaises(guard.RestrictedPathError):
                attempt()
        self.assertTrue(reports.is_dir(), "guard must refuse before removing")

    def test_tempdir_cleanup_still_works(self) -> None:
        import shutil

        td = tempfile.mkdtemp()
        probe = Path(td) / "f.txt"
        probe.write_text("x", encoding="utf-8")
        probe.unlink()
        self.assertFalse(probe.exists())
        shutil.rmtree(td)
        self.assertFalse(Path(td).exists())


class OptInIsExplicit(unittest.TestCase):
    """Escape hatches must require a deliberate, visible environment flag."""

    def test_restricted_read_opt_in(self) -> None:
        target = REPO / "data/research/morphology_benchmark_v0.1/locked/RELEASE_BLOCKED"
        prior = os.environ.get(guard.ALLOW_RESTRICTED_ENV)
        os.environ[guard.ALLOW_RESTRICTED_ENV] = "1"
        try:
            # Permission is granted, but this test still declines to read the
            # file: it asserts only that the guard would no longer refuse.
            restricted, _ = guard.is_restricted_read(target)
            self.assertTrue(restricted)
            self.assertTrue(guard.status()["restricted_reads_allowed"])
        finally:
            if prior is None:
                os.environ.pop(guard.ALLOW_RESTRICTED_ENV, None)
            else:
                os.environ[guard.ALLOW_RESTRICTED_ENV] = prior

    def test_repo_write_opt_in(self) -> None:
        prior = os.environ.get(guard.ALLOW_REPO_WRITES_ENV)
        os.environ[guard.ALLOW_REPO_WRITES_ENV] = "1"
        try:
            self.assertTrue(guard.status()["repo_writes_allowed"])
        finally:
            if prior is None:
                os.environ.pop(guard.ALLOW_REPO_WRITES_ENV, None)
            else:
                os.environ[guard.ALLOW_REPO_WRITES_ENV] = prior

    def test_partial_or_truthy_values_do_not_unlock(self) -> None:
        prior = os.environ.get(guard.ALLOW_RESTRICTED_ENV)
        for value in ("0", "true", "yes", "", "2"):
            os.environ[guard.ALLOW_RESTRICTED_ENV] = value
            try:
                self.assertFalse(
                    guard.status()["restricted_reads_allowed"], value
                )
            finally:
                if prior is None:
                    os.environ.pop(guard.ALLOW_RESTRICTED_ENV, None)
                else:
                    os.environ[guard.ALLOW_RESTRICTED_ENV] = prior


class QuarantineLayoutIsIntact(unittest.TestCase):
    """Structural invariants that keep the restricted tier out of discovery.

    Any one of these failing means broad discovery can collect locked-material
    tests again, which is the root cause of D-0021 and D-0022.
    """

    TIER = Path(__file__).resolve().parent / "restricted"

    def test_tier_exists(self) -> None:
        self.assertTrue(self.TIER.is_dir())
        self.assertTrue((self.TIER / "restricted_test_holdout_lock.py").is_file())

    def test_tier_is_not_a_package(self) -> None:
        self.assertFalse(
            (self.TIER / "__init__.py").exists(),
            "an __init__.py here makes unittest recurse into the restricted tier",
        )

    def test_no_file_matches_default_discovery_patterns(self) -> None:
        for path in self.TIER.glob("*.py"):
            self.assertFalse(
                path.name.startswith("test"),
                f"{path.name} matches unittest's test*.py pattern",
            )
            self.assertFalse(
                path.name.endswith("_test.py"),
                f"{path.name} matches pytest's *_test.py pattern",
            )

    def test_default_discovery_does_not_reach_the_tier(self) -> None:
        import unittest.loader

        names = []

        def collect(suite):
            for item in suite:
                if isinstance(item, unittest.TestSuite):
                    collect(item)
                else:
                    names.append(type(item).__module__)

        collect(unittest.loader.TestLoader().discover(str(self.TIER.parent)))
        self.assertTrue(names, "discovery collected nothing; check the fixture")
        self.assertNotIn("restricted_test_holdout_lock", names)


class GuardIsIdempotent(unittest.TestCase):
    def test_second_install_is_a_no_op(self) -> None:
        self.assertFalse(guard.install())
        self.assertTrue(guard.status()["installed"])


if __name__ == "__main__":
    unittest.main()
