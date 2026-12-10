#!/usr/bin/env python3
"""Verify every number in the v0.3 LaTeX paper against frozen artifacts.

The v0.2 pipeline checked the paper's tables by parsing Markdown pipe-tables.
Moving to the ACL LaTeX template would have silently dropped that safety net,
which is the one thing standing between a transcription slip and a published
wrong number -- and this project has already had one near miss, a p-value
computed with the wrong closed form (D-0026).

So the check moves with the format. This parses LaTeX ``tabular`` rows and
asserts them against ``publication_snapshot_v0_2.json`` and
``paper_v0_3_supplement.json``. It reads no corpus text, no holdout, and no
test split, and it runs no model.

Usage::

    python3 scripts/publication/check_paper_v0_3.py            # the source paper
    python3 scripts/publication/check_paper_v0_3.py <path.tex> # e.g. the anonymous copy

The anonymous review copy is generated from the source, so checking it as well
confirms that anonymisation changed presentation and not numbers.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAPER = ROOT / "docs/research/papers/v0_3/unigram_undersegments_chichewa_v0_3.tex"
# No BIB constant: check_citations resolves the bibliography from the
# \bibliography{...} directive of whichever paper is being checked. A hardcoded
# v0.3 path silently checked v0.4 and v0.5 against the v0.3 bibliography, which
# passed only because the three key sets happened to be identical (D-0028).
SNAPSHOT = ROOT / "data/reports/publication_snapshot_v0_2.json"
SUPPLEMENT = ROOT / "data/reports/paper_v0_3_supplement.json"
AUDIT = ROOT / "data/reports/morphology_evaluator_audit_v0_1.json"
BPE_RECON = ROOT / "data/reports/bpe_strict_reconstruction_v0_1.json"
DEPTH = ROOT / "data/reports/boundary_availability_depth_v0_1.json"
JOINT = ROOT / "data/reports/gold_joint_realizability_v0_1.json"
GOLD_SHA = "73b948d782b6e979814de051ffad315ca282cbff5fc7f8c5de15b0c864852f67"

PRIMARY = "parameter_matched_x_fixed_characters"


class CheckError(AssertionError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckError(message)


def clean(cell: str) -> str:
    """Strip LaTeX decoration so a cell can be compared as text."""
    text = cell.strip()
    text = text.replace(r"\\", "").replace("$", "")
    text = re.sub(r"\\hfill", " ", text)
    text = re.sub(r"\\(?:textbf|emph|texttt|mathrm|multicolumn)\s*", "", text)
    text = re.sub(r"\{|\}", "", text)
    text = text.replace("\\,", "").replace("~", " ")
    text = text.replace("−", "-").replace("\u2212", "-")
    return " ".join(text.split()).strip()


def table_rows(tex: str) -> dict[str, list[list[str]]]:
    """Map each row label to **every** row carrying it, in document order.

    Labels repeat: ``Unigram-8000`` appears in both the registered and the
    strict block of Table 1. An earlier version of this function kept only the
    last occurrence, so the strict row silently masked the registered one and
    the registered numbers went unchecked. Collecting all occurrences keeps
    both verifiable, and is the LaTeX analogue of the label collision that the
    v0.2 Markdown checker is vulnerable to.
    """
    rows: dict[str, list[list[str]]] = {}
    for line in tex.splitlines():
        stripped = line.strip()
        if "&" not in stripped or stripped.startswith("%"):
            continue
        cells = [clean(c) for c in stripped.split("&")]
        if not cells[0]:
            continue
        rows.setdefault(cells[0], []).append(cells[1:])
    return rows


def approx(cell: str, value: float, places: int) -> bool:
    """Does a printed cell match a stored value at the printed precision?"""
    try:
        printed = float(cell.replace("+", ""))
    except ValueError:
        return False
    return abs(printed - round(value, places)) < 10 ** (-places) / 2


def _label_for(rows: dict[str, list[list[str]]], prefix: str) -> str:
    matches = [k for k in rows if k.startswith(prefix)]
    require(matches, f"no table row begins with {prefix!r}")
    return matches[0]


def check_morphology(
    rows: dict[str, list[list[str]]], snap: dict, audit: dict
) -> list[str]:
    checked = []

    # Block 1: registered scorer, first occurrence of each label.
    registered = {
        "BPE-8000": "bpe_8000",
        "Unigram-8000": "unigram_8000",
        "StatBound": "statbound_lambda_0_25",
    }
    for prefix, key in registered.items():
        label = _label_for(rows, prefix)
        agg = snap["morphology"][key]["aggregate"]
        tpc = snap["efficiency"][key]["sequence_efficiency"]["tokens_per_character"]
        wanted = [
            agg["boundary_precision"],
            agg["boundary_recall"],
            agg["boundary_f1"],
            agg["exact_match_rate"],
            tpc,
        ]
        row = rows[label][0]
        require(len(row) >= 5, f"{prefix}: expected 5 numeric cells, got {len(row)}")
        for cell, value in zip(row[:5], wanted):
            require(
                approx(cell, value, 4),
                f"{prefix} (registered): printed {cell!r}, frozen {value:.4f}",
            )
        checked.append(f"morphology/registered/{key}")

    # Block 2: strict evaluator, second occurrence. Unigram and StatBound share
    # one stored path set, so the audit certifies them identical.
    strict = audit["paths"]["unigram"]["strict"]
    macro = strict["macro"]
    exact = strict["exact_match"]
    wanted = [
        macro["boundary_precision"],
        macro["boundary_recall"],
        macro["boundary_f1"],
        exact["rate"],
    ]
    for prefix in ("Unigram-8000", "StatBound"):
        label = _label_for(rows, prefix)
        require(
            len(rows[label]) >= 2,
            f"{prefix}: expected a registered row and a strict row, found "
            f"{len(rows[label])}",
        )
        row = rows[label][1]
        for cell, value in zip(row[:4], wanted):
            require(
                approx(cell, value, 4),
                f"{prefix} (strict): printed {cell!r}, frozen {value:.4f}",
            )
        checked.append(f"morphology/strict/{prefix}")

    require(
        audit["paths"]["unigram"]["strict"]["evaluator_id"]
        == "strict-internal-boundary-v0.1",
        "strict block must come from the versioned evaluator",
    )
    require(
        not audit["bpe_8000"].get("available", False),
        "paper states BPE cannot be rescored; audit now reports it available",
    )
    checked.append("morphology/bpe_unavailable")
    return checked


def check_lm(rows: dict[str, list[list[str]]], snap: dict, supp: dict) -> list[str]:
    checked = []
    primary = snap["lm_conditions"][PRIMARY]
    for record in primary["statbound"]["per_seed"]:
        seed = str(record["seed"])
        require(seed in rows, f"LM table: no row for seed {seed}")
        cells = rows[seed][0]
        require(len(cells) >= 3, f"seed {seed}: expected 3 cells")
        require(
            approx(cells[0], record["unigram_validation_bpc"], 6),
            f"seed {seed}: unigram BPC {cells[0]!r} does not match frozen value",
        )
        require(
            approx(cells[1], record["statbound_validation_bpc"], 6),
            f"seed {seed}: statbound BPC {cells[1]!r} does not match frozen value",
        )
        require(
            approx(cells[2], record["delta_bpc_statbound_minus_unigram"], 6),
            f"seed {seed}: delta {cells[2]!r} does not match frozen value",
        )
        checked.append(f"lm/seed_{seed}")

    stats = supp["lm_paired_statistics"]
    body = PAPER.read_text(encoding="utf-8")
    # Anchored to math mode: a bare "t = " also matches inside
    # "\lambda^\ast = 0.25", which silently compared the wrong number.
    for symbol, value, places in [
        ("t", stats["paired_t"], 3),
        ("p", stats["p_two_sided"], 2),
    ]:
        needle = f"${symbol} = "
        match = re.search(r"\$" + symbol + r" = ([0-9.]+)\$", body)
        require(match is not None, f"paper does not state ${symbol} = ...$")
        require(
            abs(float(match.group(1)) - round(value, places)) < 10 ** (-places) / 2,
            f"paper states {needle}{match.group(1)}, supplement has {value:.{places}f}",
        )
        checked.append(f"lm_statistics/{needle.strip()}")

    require(
        "0.59" in body,
        "paper should state the mean delta relative to seed SD (0.59)",
    )
    ratio = stats["abs_mean_delta_over_seed_sd_unigram"]
    require(
        abs(ratio - 0.59) < 0.005,
        f"supplement ratio {ratio:.3f} no longer rounds to the 0.59 in the paper",
    )
    checked.append("lm_statistics/noise_ratio")
    return checked


def check_availability(rows: dict[str, list[list[str]]], snap: dict) -> list[str]:
    misses = snap["candidate_descriptives"]["misses"]
    labels = {
        "Left edge (\\leq 4)": "left_edge",
        "Right edge (\\leq 2 left)": "right_edge",
        "Internal": "internal",
    }
    checked = []
    for printed, key in labels.items():
        candidates = [k for k in rows if k.startswith(printed.split(" (")[0])]
        require(candidates, f"availability: no row starting {printed!r}")
        cells = rows[candidates[0]][0]
        wanted = [
            misses["unigram"][key],
            misses["selected_oracle"][key],
            misses["absent_from_union"][key],
        ]
        for cell, value in zip(cells[:3], wanted):
            require(
                cell == str(value),
                f"availability {key}: printed {cell!r}, frozen {value}",
            )
        checked.append(f"availability/{key}")

    require("Total" in rows, "availability: no Total row")
    totals = rows["Total"][0]
    for cell, key in zip(totals[:3], ("unigram", "selected_oracle", "absent_from_union")):
        require(
            cell == str(sum(misses[key].values())),
            f"availability total for {key}: printed {cell!r}",
        )
    checked.append("availability/total")
    return checked


def check_examples(supp: dict) -> list[str]:
    body = PAPER.read_text(encoding="utf-8")
    checked = []
    for bucket, items in supp["worked_examples"]["examples"].items():
        for item in items:
            surface = item["surface"]
            if surface not in body:
                continue  # the paper shows a subset; what it shows must be right
            for field in ("gold", "unigram", "f1_oracle"):
                printed = "+".join(item[field])
                require(
                    printed in body,
                    f"{surface}: paper does not contain the frozen {field} "
                    f"segmentation {printed!r}",
                )
            checked.append(f"example/{surface}")
    require(checked, "paper shows no worked example from the supplement")
    return checked


def check_bpe_reconstruction(rows: dict[str, list[list[str]]]) -> list[str]:
    """If the paper prints a strict BPE row, it must match the reconstruction."""
    if not BPE_RECON.is_file():
        return []
    label = [k for k in rows if k.startswith("BPE-8000")]
    if not label or len(rows[label[0]]) < 2:
        return []  # v0.3 has no strict BPE row
    recon = json.loads(BPE_RECON.read_text(encoding="utf-8"))
    require(
        recon["control"]["passed"] is True,
        "BPE reconstruction control did not pass; its row must not be printed",
    )
    macro = recon["bpe_8000_strict"]["macro"]
    wanted = [
        macro["boundary_precision"],
        macro["boundary_recall"],
        macro["boundary_f1"],
        recon["bpe_8000_strict"]["exact_match"]["rate"],
    ]
    row = rows[label[0]][1]
    for cell, value in zip(row[:4], wanted):
        require(
            approx(cell, value, 4),
            f"BPE strict: printed {cell!r}, reconstruction {value:.4f}",
        )
    body = " ".join(PAPER.read_text(encoding="utf-8").split())
    require(
        "reconstructed" in body.lower(),
        "a strict BPE row must be labelled as reconstructed, not retrieved",
    )
    return ["bpe/strict_reconstruction"]


def check_depth_table(rows: dict[str, list[list[str]]]) -> list[str]:
    """If the paper prints the n-best depth curve, it must match the artifact."""
    if not DEPTH.is_file():
        return []
    depth = json.loads(DEPTH.read_text(encoding="utf-8"))
    curve = {c["nbest_size"]: c for c in depth["recovery_by_nbest_size"]}
    checked = []
    for size, record in curve.items():
        label = [
            k for k in rows
            if k.split() and k.split()[0] == str(size)
            and rows[k] and rows[k][0] and "/" in rows[k][0][0]
        ]
        if not label:
            continue
        printed = rows[label[0]][0][0].replace(" ", "")
        expected = f"{record['recovered']}/{record['of']}"
        require(
            printed == expected,
            f"depth table n={size}: printed {printed!r}, artifact {expected!r}",
        )
        checked.append(f"depth/n{size}")
    if checked:
        body = " ".join(PAPER.read_text(encoding="utf-8").split())
        require(
            depth["vocabulary_reachability"]["offsets_unreachable_under_the_vocabulary"] == 0,
            "artifact now reports unreachable offsets; the paper's claim is stale",
        )
        require(
            "exploratory" in body.lower(),
            "the depth analysis must be labelled exploratory",
        )
        for stale in ("unavailable at any rank", "partial vocabulary problem"):
            require(
                stale not in body.lower(),
                f"paper repeats a withdrawn claim: {stale!r}",
            )
    return checked


def check_joint_table() -> list[str]:
    """If the paper reports joint realizability, it must match the artifact."""
    if not JOINT.is_file():
        return []
    body = " ".join(PAPER.read_text(encoding="utf-8").split())
    joint = json.loads(JOINT.read_text(encoding="utf-8"))
    rep = joint["vocabulary_representability"]
    curve = {c["nbest_size"]: c["complete_gold_realised"] for c in joint["joint_realizability_by_depth"]}
    n = joint["n_items"]
    if f"{curve[16]} / {n}" not in body and f"{curve[16]} of {n}" not in body:
        return []  # the paper does not report this analysis
    checked = []
    for size in (16, 32, 512):
        printed = f"{curve[size]} / {n}"
        require(
            printed in body or f"{curve[size]} of {n}" in body,
            f"joint table n={size}: paper does not show {printed}",
        )
        checked.append(f"joint/n{size}")
    require(
        f"{rep['complete_gold_pieces_in_vocabulary']} / {n}" in body
        or f"{rep['complete_gold_pieces_in_vocabulary']} of {n}" in body,
        "paper must report how many gold segmentations the vocabulary can express",
    )
    require(
        "exploratory" in body.lower(),
        "the joint analysis must be labelled exploratory",
    )
    checked.append("joint/vocabulary_representability")
    return checked


def check_citations() -> list[str]:
    """Check citations against the bibliography the paper actually declares.

    Resolving the path from the paper means adding a reference to one version's
    bibliography and citing it from another is caught, instead of passing
    because some other version's bibliography happens to define the key.
    """
    tex = PAPER.read_text(encoding="utf-8")
    declared = re.findall(r"\\bibliography\{([^}]+)\}", tex)
    require(
        len(declared) == 1,
        f"paper must declare exactly one bibliography, found {declared}",
    )
    bib_path = PAPER.parent / f"{declared[0].strip()}.bib"
    require(
        bib_path.is_file(),
        f"declared bibliography is missing: {bib_path}",
    )
    bib = bib_path.read_text(encoding="utf-8")
    defined = set(re.findall(r"@\w+\{([^,]+),", bib))
    cited: set[str] = set()
    for match in re.finditer(r"\\cite[a-z]*\{([^}]+)\}", tex):
        cited.update(k.strip() for k in match.group(1).split(","))
    missing = sorted(cited - defined)
    require(not missing, f"cited but not in the bibliography: {missing}")
    unused = sorted(defined - cited)
    require(not unused, f"in the bibliography but never cited: {unused}")
    return [f"citations/{len(cited)}_resolved"]


def check_provenance() -> list[str]:
    """Claims the paper must carry, checked against wrapped source text.

    LaTeX wraps lines, so a phrase can be split mid-sentence. Normalising
    whitespace first avoids a check that passes or fails on line length.
    """
    raw = PAPER.read_text(encoding="utf-8")
    body = " ".join(raw.split())
    # The hash carries \allowbreak so it wraps in a narrow column; strip
    # those before matching so formatting cannot hide a changed hash.
    body = body.replace("\\allowbreak{}", "").replace("\\allowbreak ", "")

    anonymous = "Anonymous Submission" in body
    if anonymous:
        # The hash is searchable in a public repository, so carrying it into a
        # blind submission would defeat anonymity.
        require(
            GOLD_SHA not in body,
            "anonymous copy must not carry the benchmark SHA-256: it is "
            "searchable and identifies the authors",
        )
        require(
            "SHA-256 withheld during anonymous review" in body,
            "anonymous copy must say the hash is withheld, not drop it silently",
        )
    else:
        require(GOLD_SHA in body, "paper must carry the frozen benchmark SHA-256")

    require(
        "no test metric is reported" in body,
        "paper must state that no test metric is reported",
    )
    # D-0024: frozen-split verification hashes test/*, so "not evaluated" is the
    # accurate claim and "never read" or "untouched" would be false.
    require(
        "not evaluated" in body,
        'paper must use the "not evaluated" framing for the LM test split',
    )
    for forbidden in ("never read the test", "test split untouched", "LM test untouched"):
        require(
            forbidden.lower() not in body.lower(),
            f"paper repeats superseded wording: {forbidden!r}",
        )
    require(
        "single-annotator" in body or "one annotator" in body.lower(),
        "paper must disclose the single-annotator limitation",
    )
    return ["provenance/gold_sha", "provenance/test_claim", "provenance/annotator"]


def main(argv: list[str] | None = None) -> int:
    global PAPER
    args = list(sys.argv[1:] if argv is None else argv)
    if args:
        candidate = Path(args[0]).resolve()
        require(candidate.is_file(), f"no such paper: {args[0]}")
        PAPER = candidate

    for path in (PAPER, SNAPSHOT, SUPPLEMENT, AUDIT):
        require(path.is_file(), f"missing input: {path.relative_to(ROOT)}")

    snap = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    supp = json.loads(SUPPLEMENT.read_text(encoding="utf-8"))
    audit = json.loads(AUDIT.read_text(encoding="utf-8"))
    rows = table_rows(PAPER.read_text(encoding="utf-8"))

    checked: list[str] = []
    checked += check_morphology(rows, snap, audit)
    checked += check_lm(rows, snap, supp)
    checked += check_availability(rows, snap)
    checked += check_examples(supp)
    checked += check_bpe_reconstruction(rows)
    checked += check_depth_table(rows)
    checked += check_joint_table()
    checked += check_citations()
    checked += check_provenance()

    print(
        json.dumps(
            {
                "paper": str(PAPER.relative_to(ROOT)),
                "checks_passed": len(checked),
                "tables_verified_against": [
                    str(SNAPSHOT.relative_to(ROOT)),
                    str(SUPPLEMENT.relative_to(ROOT)),
                ],
                "model_or_corpus_access": False,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except CheckError as exc:
        print(f"FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
