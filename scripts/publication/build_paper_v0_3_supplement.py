#!/usr/bin/env python3
"""Derive the quantities the v0.3 (SIGMORPHON-format) paper adds over v0.2.

v0.2 reports the registered outcome of each pre-registered criterion. It does
not say whether the primary language-model difference is distinguishable from
seed noise, and it shows no segmentation examples. Both are standard
expectations at a morphology venue, and both are derivable from artifacts that
are already frozen -- no new tokenization, model inference, candidate
selection, or rescoring happens here.

Two additions:

1. ``lm_paired_statistics`` -- a paired characterization of the primary regime,
   computed from the per-seed values stored in the Phase-F results. This does
   not replace the registered criterion. SC1 is a pre-registered decision rule
   and it failed; the statistics say something different and narrower, namely
   how much of that outcome the three seeds can actually resolve.

2. ``worked_examples`` -- segmentations selected from the frozen per-item audit
   by explicit published criteria rather than by eye, so the paper's examples
   are reproducible and cannot be accused of being chosen to flatter the
   argument. Each example carries the rule that selected it.

Like the v0.2 snapshot builder, this reads an explicit input allowlist. It
never touches corpus text, the morphology holdout, or the LM test split.
"""

from __future__ import annotations

import ast
import csv
import hashlib
import json
import math
import statistics as st
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
REPORTS = ROOT / "data/reports"
OUT = REPORTS / "paper_v0_3_supplement.json"

INPUTS = {
    "phase_f": "data/reports/phase_f_lm_results_v0_1.json",
    "audit_items": "data/reports/morphology_evaluator_audit_v0_1_items.csv",
    "audit": "data/reports/morphology_evaluator_audit_v0_1.json",
}

PRIMARY_CONDITION = "parameter_matched_x_fixed_characters"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def hashes() -> dict[str, str]:
    return {k: sha(ROOT / v) for k, v in INPUTS.items()}


def _pdf_df2(x: float) -> float:
    """Student's t density with 2 degrees of freedom."""
    return (1.0 / (2.0 * math.sqrt(2.0))) * (1.0 + x * x / 2.0) ** -1.5


def two_sided_p_df2(t: float) -> float:
    """Exact two-sided p for Student's t with 2 degrees of freedom.

    For df=2 the CDF is F(t) = 1/2 + t / (2*sqrt(2 + t^2)), so the two-sided
    tail is 1 - |t| / sqrt(t^2 + 2). SciPy is deliberately not a dependency of
    the presentation environment, so ``verify_p_formula`` below checks this
    against numerical integration of the density at build time rather than
    asking the reader to trust it.
    """
    return float(1.0 - abs(t) / math.sqrt(t * t + 2.0))


def verify_p_formula(tolerance: float = 1e-6) -> None:
    """Check the closed form against Simpson integration of the df=2 density.

    An earlier draft of this script used (2/(2+t^2))^1, which is not the t
    tail: it gives 0.924 where the correct value is 0.723 at t=0.407. The
    error did not change any conclusion, because both are far from any
    threshold, but it would have put a wrong statistic in the paper. This
    assertion exists so that cannot recur silently.
    """
    for t in (0.0, 0.407, 1.0, 2.5):
        a, b, n = abs(t), 4000.0, 200_000
        h = (b - a) / n
        total = _pdf_df2(a) + _pdf_df2(b)
        for i in range(1, n):
            total += _pdf_df2(a + i * h) * (4 if i % 2 else 2)
        numeric = 2.0 * total * h / 3.0
        closed = two_sided_p_df2(t)
        if abs(numeric - closed) > tolerance:
            raise AssertionError(
                f"t={t}: closed form {closed:.8f} disagrees with numerical "
                f"integration {numeric:.8f}"
            )


def lm_paired_statistics() -> dict[str, Any]:
    results = json.loads((ROOT / INPUTS["phase_f"]).read_text(encoding="utf-8"))
    cond = results["conditions"][PRIMARY_CONDITION]
    per_seed = cond["statbound"]["per_seed"]

    seeds = [int(r["seed"]) for r in per_seed]
    uni = [float(r["unigram_validation_bpc"]) for r in per_seed]
    sb = [float(r["statbound_validation_bpc"]) for r in per_seed]
    deltas = [float(r["delta_bpc_statbound_minus_unigram"]) for r in per_seed]

    # The stored deltas must equal the recomputed ones, or the input moved.
    for d, s, u in zip(deltas, sb, uni):
        assert abs(d - (s - u)) < 1e-12, "stored delta disagrees with per-seed BPC"

    mean_d = st.mean(deltas)
    sd_d = st.stdev(deltas)
    n = len(deltas)
    se = sd_d / n**0.5
    t = mean_d / se
    sd_uni = st.stdev(uni)
    sd_sb = st.stdev(sb)

    return {
        "condition": PRIMARY_CONDITION,
        "n_seeds": n,
        "seeds": seeds,
        "unigram_bpc": uni,
        "statbound_bpc": sb,
        "deltas_statbound_minus_unigram": deltas,
        "mean_delta": mean_d,
        "sd_delta": sd_d,
        "stderr_delta": se,
        "paired_t": t,
        "df": n - 1,
        "p_two_sided": two_sided_p_df2(t),
        "p_formula": "1 - |t| / sqrt(t^2 + 2)  (exact for df=2; checked "
                     "against numerical integration at build time)",
        "seed_sd_unigram": sd_uni,
        "seed_sd_statbound": sd_sb,
        "abs_mean_delta_over_seed_sd_unigram": abs(mean_d) / sd_uni,
        "mean_delta_as_fraction_of_bpc": mean_d / st.mean(uni),
        "seeds_favouring_statbound": sum(1 for d in deltas if d < 0),
        "interpretation": (
            "The mean difference is smaller than the seed-to-seed standard "
            "deviation of either system, and a paired test over three seeds "
            "does not distinguish them. This does not overturn SC1: SC1 is a "
            "pre-registered decision rule requiring a lower mean and at least "
            "two of three paired seeds improving, and it failed. The statistics "
            "bound what three seeds can resolve; they are not evidence that the "
            "systems are equivalent, and n=3 gives very low power."
        ),
        "not_a_claim": (
            "No equivalence test was pre-registered or performed. Failing to "
            "reject a null is not evidence for it."
        ),
    }


def _parse_list(cell: str) -> list[str]:
    value = ast.literal_eval(cell)
    if not isinstance(value, list):
        raise ValueError(f"expected a list, got {type(value)!r}")
    return [str(x) for x in value]


def _parse_offsets(cell: str) -> set[int]:
    value = ast.literal_eval(cell)
    return {int(x) for x in value}


def worked_examples() -> dict[str, Any]:
    """Select illustrative items by published rules, not by eye."""
    rows = list(csv.DictReader((ROOT / INPUTS["audit_items"]).open(encoding="utf-8")))
    by_item: dict[str, dict[str, dict[str, str]]] = {}
    for row in rows:
        by_item.setdefault(row["item_id"], {})[row["path"]] = row

    # The distinction that matters, and that an earlier version of this file
    # got wrong: a path can *introduce* a boundary absent from gold, or merely
    # *retain* one it inherited from the Unigram top-1. Only the first is a new
    # error attributable to oracle selection. The snapshot's "31 paths add a
    # non-gold boundary" counts introductions, so an example chosen by
    # "contains a non-gold boundary" is not an instance of that statistic.
    buckets: dict[str, list[dict[str, Any]]] = {
        "oracle_recovers_all_gold": [],
        "oracle_introduces_non_gold": [],
        "oracle_retains_inherited_non_gold": [],
        "both_miss_gold": [],
    }

    for item_id, paths in sorted(by_item.items()):
        uni, orc = paths["unigram"], paths["f1_oracle"]
        gold_b = _parse_offsets(uni["gold_boundaries"])
        uni_b = _parse_offsets(uni["prediction_boundaries"])
        orc_b = _parse_offsets(orc["prediction_boundaries"])

        record = {
            "item_id": item_id,
            "surface": uni["surface_form"],
            "gold": _parse_list(uni["gold_pieces"]),
            "unigram": _parse_list(uni["prediction_pieces"]),
            "f1_oracle": _parse_list(orc["prediction_pieces"]),
            "unigram_strict_f1": float(uni["boundary_f1"]),
            "oracle_strict_f1": float(orc["boundary_f1"]),
            "gold_missed_by_unigram": sorted(gold_b - uni_b),
            "gold_missed_by_oracle": sorted(gold_b - orc_b),
            "non_gold_added_by_oracle": sorted(orc_b - gold_b),
        }

        added = orc_b - uni_b
        record["added_by_oracle"] = sorted(added)
        record["non_gold_introduced_by_oracle"] = sorted(added - gold_b)
        record["non_gold_inherited_from_unigram"] = sorted((orc_b - gold_b) & uni_b)

        improved = float(orc["boundary_f1"]) > float(uni["boundary_f1"])

        if gold_b - uni_b and not (gold_b - orc_b) and not (orc_b - gold_b):
            record["selected_by"] = (
                "Unigram misses at least one gold boundary; the oracle path "
                "recovers every gold boundary and adds none that are non-gold."
            )
            buckets["oracle_recovers_all_gold"].append(record)
        elif (added - gold_b) and improved:
            record["selected_by"] = (
                "The oracle path scores higher than Unigram while *introducing* "
                "at least one boundary absent from gold. These are the cases the "
                "snapshot counts as adding a non-gold boundary."
            )
            buckets["oracle_introduces_non_gold"].append(record)
        elif (orc_b - gold_b) and not (added - gold_b) and improved:
            record["selected_by"] = (
                "The oracle path scores higher than Unigram and still contains "
                "boundaries absent from gold, but every one was already in the "
                "Unigram top-1: they are retained, not introduced."
            )
            buckets["oracle_retains_inherited_non_gold"].append(record)
        elif (gold_b - uni_b) and (gold_b - orc_b):
            record["selected_by"] = (
                "Both the Unigram path and the oracle path miss at least one "
                "gold boundary, so the miss is not merely a selection failure."
            )
            buckets["both_miss_gold"].append(record)

    # Longest surface first: longer words carry more morphology, and the rule is
    # stated so the choice is reproducible rather than aesthetic.
    chosen = {
        name: sorted(items, key=lambda r: (-len(r["surface"]), r["item_id"]))[:2]
        for name, items in buckets.items()
    }

    return {
        "selection_rule": (
            "Items are partitioned by the relationship between the Unigram "
            "top-1 path, the stored F1-selected oracle path, and gold. Within "
            "each partition the two longest surfaces are taken, ties broken by "
            "item id. No item was chosen by inspection."
        ),
        "introduced_versus_retained": (
            "A non-gold boundary in the oracle path is *introduced* only if it "
            "is absent from the Unigram top-1. Otherwise it is inherited. The "
            "paper's count of paths that add a non-gold boundary refers to "
            "introductions."
        ),
        "paths_compared": [
            "unigram (stored top-1)",
            "f1_oracle (stored gold-selected path, not a deployable method)",
        ],
        "bpe_unavailable": (
            "BPE per-item predictions were not stored, so BPE cannot appear in "
            "these examples. Its aggregate scores remain in the main tables."
        ),
        "counts": {name: len(items) for name, items in buckets.items()},
        "examples": chosen,
    }


def build() -> dict[str, Any]:
    verify_p_formula()
    before = hashes()
    supplement = {
        "schema_version": "paper_v0_3_supplement",
        "scope": (
            "Quantities derived for the v0.3 paper from already frozen "
            "artifacts. No tokenization, model inference, candidate selection, "
            "or metric rescoring. No corpus, holdout, or LM test access."
        ),
        "input_files": INPUTS,
        "input_sha256": before,
        "lm_paired_statistics": lm_paired_statistics(),
        "worked_examples": worked_examples(),
        "registered_outcomes_unchanged": True,
    }
    assert hashes() == before, "inputs changed while building the supplement"
    return supplement


def main() -> int:
    supplement = build()
    OUT.write_text(json.dumps(supplement, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    stats = supplement["lm_paired_statistics"]
    print(
        json.dumps(
            {
                "supplement": str(OUT.relative_to(ROOT)),
                "paired_t": round(stats["paired_t"], 3),
                "p_two_sided": round(stats["p_two_sided"], 3),
                "mean_delta": stats["mean_delta"],
                "examples": supplement["worked_examples"]["counts"],
                "new_evaluation": False,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
