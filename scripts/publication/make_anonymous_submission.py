#!/usr/bin/env python3
"""Generate the anonymous review copy of the v0.3 paper from its source.

Blind submission needs a second PDF, not a second paper. Hand-maintaining two
.tex files guarantees they drift, and the one that drifts is the one nobody
re-reads -- so this derives the anonymous copy mechanically and then asserts
that nothing identifying survived.

The transformation is deliberately small:

* the author block becomes an anonymous one;
* the acknowledgments section is removed, because it credits the annotator and
  the author;
* two phrases that point at a specific repository are generalised without
  changing what they claim.

Everything substantive -- every number, table, caveat, and the Limitations and
Ethics sections -- is carried through untouched, so ``check_paper_v0_3.py``
verifies the anonymous copy on the same terms as the source.

Usage::

    python3 scripts/publication/make_anonymous_submission.py
    python3 scripts/publication/check_paper_v0_3.py <generated path>
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "docs/research/papers/v0_3/unigram_undersegments_chichewa_v0_3.tex"
OUT_DIR = ROOT / "docs/research/papers/v0_3/anonymous"
OUT = OUT_DIR / "unigram_undersegments_chichewa_v0_3_anon.tex"

# Checked case-insensitively against the generated file. If any of these
# survives, the submission is not anonymous and the script fails rather than
# writing a file that looks ready.
FORBIDDEN = [
    # The instrument's content hash is searchable in the public repository and
    # would identify the authors, so it counts as identifying information here.
    "73b948d782b6e979814de051ffad315ca282cbff5fc7f8c5de15b0c864852f67",
    "kayange",
    "hylukayange",
    "@gmail",
    "github",
    "research-lab",
    "HystonKayange",
]


def anonymize(tex: str) -> str:
    author_block = re.search(r"\\author\{.*?\\\}\n", tex, flags=re.S)
    if author_block is None:
        raise SystemExit("could not locate the \\author block")
    tex = tex.replace(
        author_block.group(0),
        "\\author{Anonymous Submission \\\\}\n",
    )

    # Drop acknowledgments entirely: it names the annotator and the author.
    tex = re.sub(
        r"\\section\*\{Acknowledgments\}.*?(?=\\bibliography)",
        "",
        tex,
        flags=re.S,
    )

    # Generalise pointers to a specific repository. The claims are unchanged.
    tex = tex.replace(
        "accompanying repository, which reads no corpus, holdout, or test data.",
        "accompanying code release, which reads no corpus, holdout, or test "
        "data. The release is withheld during review and will be cited on "
        "acceptance.",
    )
    tex = tex.replace(
        "were removed in an owner-approved history rewrite",
        "were removed in a version-control history rewrite",
    )

    # The gold SHA-256 is a de-anonymisation vector: the hash is searchable in
    # the public repository that hosts the instrument, so a reviewer could
    # identify the authors from it. Withhold it for review and restore it in
    # the camera-ready, where it is useful provenance.
    tex = re.sub(
        r"SHA-256\s*\n?\\texttt\{[0-9a-f\\allowbreak{}\s]{64,}\}",
        "SHA-256 withheld during anonymous review; it identifies a public "
        "repository. It will be restored in the camera-ready",
        tex,
    )

    # Review mode: the ACL class anonymises and adds the line numbers
    # reviewers cite. The source builds as a preprint instead.
    if r"\usepackage[preprint]{acl}" not in tex:
        raise SystemExit("source should use the preprint option")
    tex = tex.replace(r"\usepackage[preprint]{acl}", r"\usepackage[review]{acl}")

    header = (
        "% ANONYMOUS REVIEW COPY -- generated, do not edit.\n"
        "% Source: docs/research/papers/v0_3/unigram_undersegments_chichewa_v0_3.tex\n"
        "% Regenerate: python3 scripts/publication/make_anonymous_submission.py\n"
        "% Edits belong in the source; this file is overwritten.\n"
    )
    return header + tex


def main() -> int:
    tex = SOURCE.read_text(encoding="utf-8")
    anon = anonymize(tex)

    lowered = anon.lower()
    leaked = [term for term in FORBIDDEN if term.lower() in lowered]
    if leaked:
        raise SystemExit(f"anonymisation failed; still present: {leaked}")

    if "Acknowledgments" in anon:
        raise SystemExit("acknowledgments section survived anonymisation")
    if "Anonymous Submission" not in anon:
        raise SystemExit("anonymous author block missing")

    # The substance must survive: these are the claims a reviewer needs.
    # Compared against whitespace-normalised text, because LaTeX wraps lines
    # and a phrase can be split mid-sentence.
    flat = " ".join(anon.split())
    for required in (
        "Limitations",
        "Ethics statement",
        "single-annotator",
        "not evaluated",
        "SHA-256 withheld during anonymous review",
    ):
        if required not in flat:
            raise SystemExit(f"anonymisation removed required content: {required!r}")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT.write_text(anon, encoding="utf-8")

    bib = SOURCE.parent / "references_v0_3.bib"
    (OUT_DIR / bib.name).write_text(bib.read_text(encoding="utf-8"), encoding="utf-8")

    source_lines = len(tex.splitlines())
    anon_lines = len(anon.splitlines())
    print(
        json.dumps(
            {
                "source": str(SOURCE.relative_to(ROOT)),
                "anonymous": str(OUT.relative_to(ROOT)),
                "bibliography": str((OUT_DIR / bib.name).relative_to(ROOT)),
                "identifying_terms_checked": len(FORBIDDEN),
                "identifying_terms_found": 0,
                "lines_source": source_lines,
                "lines_anonymous": anon_lines,
                "page_count_verified": False,
                "note": (
                    "Page count is NOT verified: no LaTeX toolchain was "
                    "available. AfricaNLP full papers are 4-8 pages. Build the "
                    "PDF and check the limit before submitting."
                ),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
