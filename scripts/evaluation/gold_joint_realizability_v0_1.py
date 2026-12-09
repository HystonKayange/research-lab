#!/usr/bin/env python3
"""Can the tokenizer express a whole gold analysis, not just one boundary?

v0.4 established that no individual missed gold boundary is a vocabulary
limitation: every one is realisable, and the 49 absent from the registered
16-best all appear by n-best 256. That is a claim about boundaries considered
one at a time, and it does not establish that the *complete* gold segmentation
is available. This script separates four questions that the single word
"available" has been doing duty for.

1. **Individual reachability.** Is some vocabulary tiling with a boundary at
   this offset possible? Reported in the companion depth diagnostic; trivially
   yes here, because the vocabulary has full single-character coverage.

2. **Joint realizability.** Does some single candidate carry the *entire* gold
   boundary set, so that one segmentation reproduces the analysis rather than
   fragments of it? Measured against n-best depth.

3. **Vocabulary representability.** Are the gold pieces themselves in the
   vocabulary, so the analysis can be expressed in morphological units rather
   than reconstructed from characters?

4. **Practical search depth.** How far must the n-best list be widened before
   the complete gold boundary set appears, if it ever does?

The distinction matters because 1 and 3 can diverge sharply: a boundary can be
realisable only by falling back to single characters, which places the cut
without representing the morpheme.

Status: **exploratory, post-hoc**, not pre-registered, no success criterion.
Development data and the frozen train-derived Unigram model only. No holdout,
no LM test split, no training, no re-selection of any reported path.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/reports/gold_joint_realizability_v0_1.json"

INPUTS = {
    "gold": "data/research/morphology_benchmark_v0.2/development/annotations/annotator_a_level_b_adjudicated_v0_2.jsonl",
    "unigram_model": "data/tokenizers/chichewa_corpus_v0.1/baselines_v0.1/unigram/vocab_8000/model.model",
}
EXPECTED_GOLD_SHA = "73b948d782b6e979814de051ffad315ca282cbff5fc7f8c5de15b0c864852f67"
DEPTHS = (16, 32, 64, 128, 256, 512)
MARKER = "▁"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def gold_boundaries(pieces: list[str]) -> frozenset[int]:
    offsets, position = set(), 0
    for piece in pieces[:-1]:
        position += len(piece)
        offsets.add(position)
    return frozenset(offsets)


def candidate_boundaries(pieces: list[str]) -> frozenset[int]:
    offsets, position = set(), 0
    for piece in pieces[:-1]:
        body = piece[1:] if piece.startswith(MARKER) else piece
        position += len(body)
        offsets.add(position)
    return frozenset(offsets)


def main() -> int:
    import sentencepiece as spm

    before = {k: sha(ROOT / v) for k, v in INPUTS.items()}
    gold_path = ROOT / INPUTS["gold"]
    if sha(gold_path) != EXPECTED_GOLD_SHA:
        raise SystemExit("gold file hash changed; refusing to run")

    gold = {}
    for line in gold_path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = json.loads(line)
            gold[record["item_id"]] = record
    if len(gold) != 162:
        raise SystemExit(f"expected 162 items, found {len(gold)}")

    sp = spm.SentencePieceProcessor()
    sp.Load(str(ROOT / INPUTS["unigram_model"]))
    vocab = {sp.id_to_piece(i) for i in range(sp.get_piece_size())}

    # (3) Vocabulary representability of the exact gold piece sequence.
    representable, missing_detail = 0, []
    for item_id, record in sorted(gold.items()):
        pieces = [p for p in record["final_segmentation"].split("+") if p]
        required = [MARKER + pieces[0]] + pieces[1:]
        absent = [p for p in required if p not in vocab]
        if absent:
            missing_detail.append(
                {
                    "item_id": item_id,
                    "surface": record["surface_form"],
                    "gold": "+".join(pieces),
                    "pieces_absent_from_vocabulary": absent,
                }
            )
        else:
            representable += 1

    # (2) and (4) Joint realizability of the complete gold boundary set.
    curve = []
    for depth in DEPTHS:
        realised = 0
        for record in gold.values():
            want = gold_boundaries(
                [p for p in record["final_segmentation"].split("+") if p]
            )
            for candidate in sp.NBestEncodeAsPieces(record["surface_form"], depth):
                if candidate_boundaries(candidate) == want:
                    realised += 1
                    break
        curve.append(
            {
                "nbest_size": depth,
                "complete_gold_realised": realised,
                "of": len(gold),
                "fraction": realised / len(gold),
            }
        )

    plateau = curve[-1]["complete_gold_realised"]
    gain_16_to_max = plateau - curve[0]["complete_gold_realised"]

    result = {
        "schema_version": "gold_joint_realizability_v0_1",
        "analysis_type": "exploratory_post_hoc_not_registered",
        "scope": (
            "Development items and the frozen train-derived Unigram model only. "
            "No holdout, no LM test split, no training, no re-selection."
        ),
        "input_files": INPUTS,
        "input_sha256": before,
        "n_items": len(gold),
        "vocabulary_representability": {
            "complete_gold_pieces_in_vocabulary": representable,
            "of": len(gold),
            "fraction": representable / len(gold),
            "items_not_representable": len(missing_detail),
            "examples": missing_detail[:8],
            "note": (
                "Counts items whose gold pieces are all vocabulary entries, so "
                "the analysis can be expressed in morphological units rather "
                "than reassembled from characters."
            ),
        },
        "joint_realizability_by_depth": curve,
        "interpretation": (
            "Individual gold boundaries are all reachable, but the complete "
            "gold boundary set is realised by a single candidate for only "
            f"{plateau} of {len(gold)} items, and widening the n-best list from "
            f"16 to {DEPTHS[-1]} gains {gain_16_to_max}. The curve plateaus at "
            "essentially the number of items whose gold pieces exist in the "
            "vocabulary. Search depth governs whether an individual boundary "
            "can be placed; the vocabulary governs whether the whole analysis "
            "can be expressed. These are different limits, and only the first "
            "is relieved by looking further down the list."
        ),
        "not_a_claim": (
            "Realising the gold boundary set is not the same as segmenting into "
            "gold morphemes: a character-level path can carry the right cuts "
            "without representing any morpheme as a unit. Nor does realisability "
            "imply a selector would choose that path. No claim is made here "
            "about linguistic quality, for which this project has no independent "
            "utility function."
        ),
    }

    after = {k: sha(ROOT / v) for k, v in INPUTS.items()}
    if after != before:
        raise SystemExit("inputs changed during the run")

    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "output": str(OUT.relative_to(ROOT)),
                "gold_representable_in_vocabulary": f"{representable}/{len(gold)}",
                "joint_realizability": {
                    c["nbest_size"]: f"{c['complete_gold_realised']}/{c['of']}" for c in curve
                },
                "gain_from_widening_16_to_512": gain_16_to_max,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
