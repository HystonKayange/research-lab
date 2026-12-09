#!/usr/bin/env python3
"""Typeset the v0.3 paper, author and anonymous versions, with pdflatex.

Builds in a temporary directory so no LaTeX by-product (.aux, .log, .bbl,
.out) lands in the repository, and so the figure paths can be flattened
without editing the source.

The ACL style files are **not** vendored. They are fetched once into a local
cache directory, or taken from ``--style-dir``. Get them from
``acl-org/acl-style-files`` (``acl.sty``, ``acl_natbib.bst``).

Checks that matter for a submission, enforced here rather than left to the eye:

* zero LaTeX errors;
* zero undefined references or citations;
* zero overfull horizontal boxes, which are the visible kind;
* a page count inside the venue limit.

Usage::

    python3 scripts/publication/build_paper_v0_3_pdf.py --style-dir <dir>
    python3 scripts/publication/build_paper_v0_3_pdf.py --max-pages 8
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
V03 = ROOT / "docs/research/papers/v0_5"
FIGURES = ROOT / "data/reports/figures/paper_v0_2"

VERSIONS = {
    "author": V03 / "unigram_undersegments_chichewa_v0_5.tex",
    "anonymous": V03 / "anonymous/unigram_undersegments_chichewa_v0_5_anon.tex",
}
STYLE_FILES = ("acl.sty", "acl_natbib.bst")


def find_styles(style_dir: Path | None) -> Path:
    candidates = [style_dir] if style_dir else []
    candidates += [V03 / "style", Path.home() / ".cache/acl-style-files"]
    for candidate in candidates:
        if candidate and all((candidate / f).is_file() for f in STYLE_FILES):
            return candidate
    raise SystemExit(
        "ACL style files not found. Supply --style-dir containing "
        f"{', '.join(STYLE_FILES)}, obtainable from the acl-org/acl-style-files "
        "repository. They are deliberately not vendored here."
    )


def build(name: str, source: Path, styles: Path, max_pages: int) -> dict:
    if not source.is_file():
        raise SystemExit(f"missing source: {source.relative_to(ROOT)}")
    if shutil.which("pdflatex") is None:
        raise SystemExit("pdflatex not found; install a LaTeX toolchain first")

    with tempfile.TemporaryDirectory(prefix=f"acl-{name}-") as td:
        work = Path(td)
        for style in STYLE_FILES:
            shutil.copy2(styles / style, work / style)
        shutil.copy2(source.parent / "references_v0_5.bib", work / "references_v0_5.bib")

        figures = work / "data/reports/figures/paper_v0_2"
        figures.mkdir(parents=True)
        for png in FIGURES.glob("*.png"):
            shutil.copy2(png, figures / png.name)

        tex = source.read_text(encoding="utf-8").replace(
            "../../../data/reports/figures/paper_v0_2/",
            "data/reports/figures/paper_v0_2/",
        )
        (work / "paper.tex").write_text(tex, encoding="utf-8")

        def run(cmd: list[str]) -> str:
            proc = subprocess.run(
                cmd, cwd=work, capture_output=True, text=True, timeout=300
            )
            return proc.stdout + proc.stderr

        run(["pdflatex", "-interaction=nonstopmode", "paper.tex"])
        run(["bibtex", "paper"])
        run(["pdflatex", "-interaction=nonstopmode", "paper.tex"])
        final_log = run(["pdflatex", "-interaction=nonstopmode", "paper.tex"])

        pdf = work / "paper.pdf"
        if not pdf.is_file():
            raise SystemExit(f"{name}: pdflatex produced no PDF\n{final_log[-2000:]}")

        errors = re.findall(r"^! .*", final_log, flags=re.M)
        undefined = re.findall(
            r"LaTeX Warning: (?:Reference|Citation).*undefined", final_log
        )
        overfull = re.findall(r"Overfull \\hbox", final_log)

        # ACL counts only the numbered body toward the page limit: Limitations,
        # Ethics and References are excluded. Checking total pages would reject a
        # compliant paper whose bibliography happens to be long.
        content_pages = None
        if shutil.which("pdftotext"):
            for page in range(1, 31):
                out = subprocess.run(
                    ["pdftotext", "-f", str(page), "-l", str(page), str(pdf), "-"],
                    capture_output=True,
                    text=True,
                ).stdout
                if not out.strip():
                    break
                if re.search(r"^(Limitations|References)\s*$", out, flags=re.M):
                    content_pages = page
                    break

        pages = 0
        if shutil.which("pdfinfo"):
            info = subprocess.run(
                ["pdfinfo", str(pdf)], capture_output=True, text=True
            ).stdout
            match = re.search(r"^Pages:\s+(\d+)", info, flags=re.M)
            pages = int(match.group(1)) if match else 0

        problems = []
        if errors:
            problems.append(f"{len(errors)} LaTeX error(s): {errors[:3]}")
        if undefined:
            problems.append(f"{len(undefined)} undefined reference(s)/citation(s)")
        if overfull:
            problems.append(f"{len(overfull)} overfull hbox(es)")
        counted = content_pages or pages
        if counted and counted > max_pages:
            problems.append(
                f"{counted} content pages exceeds the {max_pages}-page limit "
                f"(total with references: {pages})"
            )
        if problems:
            raise SystemExit(f"{name}: " + "; ".join(problems))

        destination = source.with_suffix(".pdf")
        shutil.copy2(pdf, destination)
        return {
            "version": name,
            "pdf": str(destination.relative_to(ROOT)),
            "content_pages_counted_toward_limit": content_pages,
            "total_pages_including_references": pages,
            "latex_errors": 0,
            "undefined_references": 0,
            "overfull_boxes": 0,
        }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--style-dir", type=Path, default=None)
    parser.add_argument(
        "--max-pages",
        type=int,
        default=8,
        help="venue limit; AfricaNLP 2027 full papers are 4-8 pages",
    )
    args = parser.parse_args()

    styles = find_styles(args.style_dir)
    results = [
        build(name, source, styles, args.max_pages)
        for name, source in VERSIONS.items()
    ]
    print(json.dumps({"style_files": str(styles), "built": results}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
