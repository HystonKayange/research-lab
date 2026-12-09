#!/usr/bin/env python3
"""ARCHIVED, NEVER APPLIED. Do not run without a new decision-log entry.

Applies the completed 13-item self-review adjudication to a new morphology
version. Its inputs are complete and it runs clean -- `--dry-run` reports
13/13 decisions present and 9 records changed -- but it was never executed, and
its thread was superseded.

Timeline (D-0025):

* 2026-08-14  Level-B development benchmark v0.2 frozen (commit 9818d27), via
              the re-audit and native-speaker adjudication route. The active
              gold is data/research/morphology_benchmark_v0.2/development/
              annotations/annotator_a_level_b_adjudicated_v0_2.jsonl,
              SHA-256 73b948d782b6e979814de051ffad315ca282cbff5fc7f8c5de15b0c864852f67.
* 2026-11-10  The 13 decisions were committed (commit be86566) under the title
              "archive existing morphology audit and self-review provenance" --
              three months after the freeze, as provenance.
* 2026-12-09  This script archived unrun.

Why running it is hazardous: it writes `annotator_a_full_200_canonical_v0_2.jsonl`
and `annotator_a_active_v0_2.jsonl` *inside morphology_benchmark_v0.1*. Those
names read as "v0.2" but are a different lineage from the frozen v0.2 benchmark
above. It would not overwrite the frozen gold -- the paths differ -- but it would
leave two plausible "v0.2" annotation sets in the tree, and the research record
does not mention this adjudication thread at all.

The code itself is careful: it refuses locked holdout paths, refuses a partial
apply, requires a human reason per decision, verifies surface reconstruction,
and preserves the original blinded self-consistency metrics rather than
relabelling them as post-adjudication agreement.

Running it requires --apply-superseded-thread, which exists so that execution
is a deliberate act. If you pass it, open a decision-log entry first and say
which benchmark lineage is authoritative afterwards.

Does NOT overwrite:
  annotator_a_full_200.jsonl
  annotator_a_full_200_reviewed_v0_1.jsonl
  annotator_a_full_200_canonical_v0_1.jsonl

Emits (only after 13/13 decisions):
  annotator_a_full_200_canonical_v0_2.jsonl
  annotator_a_active_v0_2.jsonl
  data/reports/morphology_self_review_adjudication_v0_1.json
  data/reports/morphology_self_review_adjudication_v0_1.md

Preserves original blinded self-consistency metrics as historical observation
(not replaced by post-adjudication agreement).
"""

from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path
from typing import Any

_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from common import sha256_file, utc_now_iso, write_json, write_jsonl  # noqa: E402

TOOL_NAME = "apply_self_review_adjudication"
TOOL_VERSION = "0.1.0"

VALID = {"KEEP_PASS1", "KEEP_PASS2", "THIRD_ANALYSIS", "EXCLUDE", "TAGS_ONLY"}

# Observed blinded self-consistency (do not overwrite or relabel as post-adjudication)
BLINDED_SELF_CONSISTENCY_OBSERVED = {
    "n_compared": 25,
    "exact_segmentation_agreement": 0.52,
    "n_exact_agree": 13,
    "boundary_precision_mean": 0.804,
    "boundary_recall_mean": 0.962,
    "boundary_f1_mean": 0.841,
    "boundary_jaccard_mean": 0.794,
    "uncertainty_consistency": 1.0,
    "tag_jaccard_mean": 0.926,
    "n_reconsideration": 13,
    "reconsideration_rate": 0.52,
    "label": "original_blinded_single_annotator_repeatability",
    "note": "These numbers are historical. Post-adjudication agreement is a separate stage.",
}


def refuse_forbidden(path: Path | str) -> None:
    s = str(path).replace("\\", "/")
    if "/locked/" in s and "/released/" not in s:
        raise RuntimeError(f"refusing locked holdout path: {path}")
    if "/test/" in s:
        raise RuntimeError(f"refusing test path: {path}")


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def reconstructs(surface: str, seg: str) -> bool:
    return str(seg).replace("+", "") == str(surface)


def boundaries_csv(seg: str | None) -> str | None:
    if not seg or "+" not in seg:
        return None
    parts = str(seg).split("+")
    pos, cur = [], 0
    for p in parts[:-1]:
        cur += len(p)
        pos.append(str(cur))
    return ",".join(pos) if pos else None


def is_excluded_row(row: dict[str, Any]) -> bool:
    if row.get("excluded") is True:
        return True
    hr = row.get("human_review") or {}
    if hr.get("excluded") is True:
        return True
    if str(hr.get("human_review_decision") or "").upper() == "EXCLUDE":
        return True
    if row.get("adjudication_status") == "excluded_by_human_review":
        return True
    return False


def apply_one(row: dict[str, Any], dec: dict[str, Any]) -> dict[str, Any]:
    out = copy.deepcopy(row)
    decision = str(dec["decision"]).upper()
    surface = str(out.get("surface_form") or "")
    reason = (dec.get("human_reason") or "").strip()
    if not reason:
        raise ValueError(f"{out['item_id']}: human_reason required")

    meta = {
        "self_review_adjudication_decision": decision,
        "self_review_adjudication_reason": reason,
        "pass1_segmentation": dec.get("pass1_segmentation"),
        "pass2_segmentation": dec.get("pass2_segmentation"),
        "adjudicated_at": dec.get("updated_at"),
    }

    if decision == "KEEP_PASS1":
        # leave current canonical/pass1-aligned fields unless they already match
        seg = dec.get("pass1_segmentation") or out.get("proposed_segmentation")
        if not reconstructs(surface, str(seg)):
            raise ValueError(f"{out['item_id']}: KEEP_PASS1 recon fail")
        out["proposed_segmentation"] = seg
        out["boundary_positions"] = boundaries_csv(str(seg))
        out["no_segmentation_required"] = "+" not in str(seg)
        out["self_review_adjudication"] = {**meta, "changed_from_canonical": seg != row.get("proposed_segmentation")}
        return out

    if decision == "KEEP_PASS2":
        seg = dec.get("pass2_segmentation") or dec.get("final_segmentation")
        if not reconstructs(surface, str(seg)):
            raise ValueError(f"{out['item_id']}: KEEP_PASS2 recon fail")
        out["proposed_segmentation"] = seg
        out["boundary_positions"] = boundaries_csv(str(seg))
        out["no_segmentation_required"] = "+" not in str(seg)
        if dec.get("final_tags") is not None:
            out["phenomenon_tags"] = dec["final_tags"]
        out["self_review_adjudication"] = {**meta, "changed_from_canonical": True}
        return out

    if decision == "THIRD_ANALYSIS":
        seg = dec.get("final_segmentation")
        if not seg:
            raise ValueError(f"{out['item_id']}: THIRD_ANALYSIS requires final_segmentation")
        if not reconstructs(surface, str(seg)):
            raise ValueError(f"{out['item_id']}: THIRD_ANALYSIS recon fail")
        out["proposed_segmentation"] = seg
        out["boundary_positions"] = boundaries_csv(str(seg))
        out["no_segmentation_required"] = "+" not in str(seg)
        if dec.get("final_tags") is not None:
            out["phenomenon_tags"] = dec["final_tags"]
        out["self_review_adjudication"] = {**meta, "changed_from_canonical": True}
        return out

    if decision == "EXCLUDE":
        out["proposed_segmentation"] = surface
        out["boundary_positions"] = None
        out["no_segmentation_required"] = True
        out["excluded"] = True
        out["adjudication_status"] = "excluded_by_self_review_adjudication"
        out["self_review_adjudication"] = {**meta, "excluded": True}
        return out

    if decision == "TAGS_ONLY":
        tags = dec.get("final_tags")
        if tags is None:
            raise ValueError(f"{out['item_id']}: TAGS_ONLY requires final_tags")
        out["phenomenon_tags"] = tags
        out["self_review_adjudication"] = {**meta, "segmentation_changed": False, "tags_changed": True}
        return out

    raise ValueError(f"unknown decision {decision}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--repo-root", type=Path, default=None)
    p.add_argument(
        "--canonical",
        type=Path,
        default=Path(
            "data/research/morphology_benchmark_v0.1/development/annotations/"
            "annotator_a_full_200_canonical_v0_1.jsonl"
        ),
    )
    p.add_argument(
        "--decisions",
        type=Path,
        default=Path(
            "data/research/morphology_benchmark_v0.1/development/review/"
            "annotator_a_self_review_adjudication_13_decisions.jsonl"
        ),
    )
    p.add_argument(
        "--queue",
        type=Path,
        default=Path(
            "data/research/morphology_benchmark_v0.1/development/review/"
            "annotator_a_self_review_adjudication_13.jsonl"
        ),
    )
    p.add_argument(
        "--out-canonical",
        type=Path,
        default=Path(
            "data/research/morphology_benchmark_v0.1/development/annotations/"
            "annotator_a_full_200_canonical_v0_2.jsonl"
        ),
    )
    p.add_argument(
        "--out-active",
        type=Path,
        default=Path(
            "data/research/morphology_benchmark_v0.1/development/annotations/"
            "annotator_a_active_v0_2.jsonl"
        ),
    )
    p.add_argument(
        "--report-json",
        type=Path,
        default=Path("data/reports/morphology_self_review_adjudication_v0_1.json"),
    )
    p.add_argument(
        "--report-md",
        type=Path,
        default=Path("data/reports/morphology_self_review_adjudication_v0_1.md"),
    )
    p.add_argument("--require-complete", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    p.add_argument(
        "--apply-superseded-thread",
        action="store_true",
        help=(
            "Required to write anything. This adjudication thread was superseded "
            "by the frozen Level-B v0.2 benchmark; see the module docstring and "
            "decision log D-0025."
        ),
    )
    args = p.parse_args()

    # --dry-run stays open: inspecting the thread is how anyone would evaluate it.
    if not args.dry_run and not args.apply_superseded_thread:
        raise SystemExit(
            "refusing to write: this script is archived and was never applied.\n"
            "The Level-B v0.2 benchmark was frozen on 2026-08-14 by a different\n"
            "route, and these 13 decisions were committed on 2026-11-10 as\n"
            "provenance. Writing here would create a second, confusable 'v0.2'\n"
            "annotation set inside morphology_benchmark_v0.1.\n"
            "Use --dry-run to inspect. To apply anyway, open a decision-log entry\n"
            "stating which lineage is authoritative, then pass\n"
            "--apply-superseded-thread."
        )
    root = (args.repo_root or Path(__file__).resolve().parents[2]).resolve()

    def resolve(path: Path) -> Path:
        return (root / path).resolve() if not path.is_absolute() else path

    can_path = resolve(args.canonical)
    dec_path = resolve(args.decisions)
    queue_path = resolve(args.queue)
    out_can = resolve(args.out_canonical)
    out_act = resolve(args.out_active)
    for path in (can_path, dec_path, queue_path, out_can, out_act):
        refuse_forbidden(path)
    if out_can.resolve() == can_path.resolve():
        raise SystemExit("refusing to overwrite immutable canonical v0.1")

    queue = load_jsonl(queue_path)
    qids = [str(r["item_id"]) for r in queue]
    if len(qids) != 13:
        raise SystemExit(f"expected 13 queue items, found {len(qids)}")

    decisions = {str(r["item_id"]): r for r in load_jsonl(dec_path)}
    missing = [i for i in qids if i not in decisions]
    if args.require_complete and missing:
        raise SystemExit(f"incomplete: {len(missing)} missing (e.g. {missing[:3]})")
    if missing and not args.dry_run:
        raise SystemExit("refusing partial apply; use --require-complete after 13/13 or --dry-run")

    for iid, d in decisions.items():
        dec = str(d.get("decision") or "").upper()
        if dec not in VALID:
            raise SystemExit(f"{iid}: invalid decision {dec!r}")
        if not (d.get("human_reason") or "").strip():
            raise SystemExit(f"{iid}: human_reason required")

    rows = load_jsonl(can_path)
    if len(rows) != 200:
        raise SystemExit(f"expected 200 canonical rows, found {len(rows)}")
    by_id = {str(r["item_id"]): r for r in rows}

    changed = []
    out_rows = []
    for r in rows:
        iid = str(r["item_id"])
        if iid in decisions:
            nr = apply_one(r, decisions[iid])
            if nr.get("proposed_segmentation") != r.get("proposed_segmentation") or nr.get(
                "phenomenon_tags"
            ) != r.get("phenomenon_tags") or is_excluded_row(nr) != is_excluded_row(r):
                changed.append(
                    {
                        "item_id": iid,
                        "decision": decisions[iid].get("decision"),
                        "reason": decisions[iid].get("human_reason"),
                        "before": r.get("proposed_segmentation"),
                        "after": nr.get("proposed_segmentation"),
                    }
                )
            out_rows.append(nr)
        else:
            out_rows.append(copy.deepcopy(r))

    for r in out_rows:
        seg, surf = r.get("proposed_segmentation"), r.get("surface_form")
        if seg is not None and str(seg).replace("+", "") != surf:
            raise SystemExit(f"reconstruction failure after apply: {r['item_id']}")

    # existing 5 excluded + any new EXCLUDE
    active = [r for r in out_rows if not is_excluded_row(r)]
    counts: dict[str, int] = {}
    for d in decisions.values():
        k = str(d.get("decision") or "").upper()
        counts[k] = counts.get(k, 0) + 1

    report = {
        "tool": {"name": TOOL_NAME, "version": TOOL_VERSION},
        "generated_at": utc_now_iso(),
        "methodology_stages": {
            "1_blinded_self_consistency": BLINDED_SELF_CONSISTENCY_OBSERVED,
            "2_human_adjudication": {
                "n_items": 13,
                "n_decisions": len(decisions),
                "decision_counts": counts,
                "changed_items": changed,
            },
            "3_final_development_benchmark": {
                "canonical_path": str(out_can.relative_to(root)),
                "active_path": str(out_act.relative_to(root)),
                "n_canonical": len(out_rows),
                "n_active": len(active),
                "n_excluded": len(out_rows) - len(active),
            },
        },
        "immutable_inputs": {
            "canonical_v0_1": str(can_path.relative_to(root)),
            "canonical_v0_1_sha256": sha256_file(can_path),
        },
        "original_canonical_overwritten": False,
        "morphology_holdout_accessed": False,
        "lm_test_accessed": False,
        "scientific_tokenizer_evaluation_run": False,
        "dry_run": args.dry_run,
        "status": "applied" if not args.dry_run and not missing else "incomplete_or_dry_run",
    }

    if args.dry_run:
        # Previously this wrote report_json into data/reports/, so --dry-run was
        # not side-effect free and left a stray artifact in the tree on every
        # inspection. Print the same payload instead (D-0025).
        print(
            json.dumps(
                {
                    "dry_run": True,
                    "missing": missing,
                    "would_change": len(changed),
                    "report_preview": report,
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return

    if missing:
        raise SystemExit("internal: missing after checks")

    write_jsonl(out_can, out_rows)
    write_jsonl(out_act, active)
    report["outputs"] = {
        "canonical_v0_2_sha256": sha256_file(out_can),
        "active_v0_2_sha256": sha256_file(out_act),
        "n_active": len(active),
    }
    write_json(resolve(args.report_json), report)

    md = [
        "# Morphology self-review adjudication v0.1",
        "",
        "## Stage 1 — original blinded self-consistency (preserved)",
        "",
        f"- n compared: {BLINDED_SELF_CONSISTENCY_OBSERVED['n_compared']}",
        f"- exact agreement: {BLINDED_SELF_CONSISTENCY_OBSERVED['exact_segmentation_agreement']}",
        f"- boundary F1: {BLINDED_SELF_CONSISTENCY_OBSERVED['boundary_f1_mean']}",
        "",
        "These figures are **not** post-adjudication agreement.",
        "",
        "## Stage 2 — human adjudication",
        "",
        f"- decisions: {len(decisions)}/13",
        f"- counts: {counts}",
        f"- items changed vs canonical v0.1: {len(changed)}",
        "",
        "## Stage 3 — new development files",
        "",
        f"- canonical v0.2: {out_can.relative_to(root)} (n={len(out_rows)})",
        f"- active v0.2: {out_act.relative_to(root)} (n={len(active)})",
        "",
        "v0.1 files were **not** overwritten.",
        "",
    ]
    resolve(args.report_md).write_text("\n".join(md), encoding="utf-8")
    print(
        f"applied n_changed={len(changed)} canonical={len(out_rows)} "
        f"active={len(active)} v0.1_preserved=true"
    )


if __name__ == "__main__":
    main()
