#!/usr/bin/env python3
"""How deep must the n-best list go before a missed gold boundary appears?

The registered experiment used n-best = 16. Within that list, 49 of the 292
gold boundaries Unigram misses appear in no candidate, and v0.3 described those
as "unavailable at any rank" and called the right edge "a partial vocabulary
problem". Both statements are wrong, and this script is the evidence.

Two separate questions were being conflated:

1. **Vocabulary reachability.** Is there *any* segmentation of the word, using
   vocabulary pieces, with a boundary at that offset? For this tokenizer the
   answer is trivially yes for every offset, because the vocabulary has full
   single-character coverage, so the all-characters segmentation realises every
   boundary. Reported here for completeness, with that triviality stated: it
   rules out a vocabulary explanation rather than being interesting in itself.

2. **Search depth.** At what n-best size does the boundary actually appear?
   This is the informative question, and the answer is that all 49 appear well
   before k = 256.

Status: **exploratory, post-hoc**. It was not pre-registered, it changes no
registered value, and it is not a success criterion. It uses development data
and the frozen train-derived Unigram model only -- no holdout, no LM test
split, no training, no re-selection of any reported path.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/reports/boundary_availability_depth_v0_1.json"

INPUTS = {
    "oracle": "data/reports/unigram_nbest_oracle_v0_1.json",
    "unigram_model": "data/tokenizers/chichewa_corpus_v0.1/baselines_v0.1/unigram/vocab_8000/model.model",
}
DEPTHS = (16, 32, 64, 128, 256, 512)
MARKER = "▁"
REGISTERED_NBEST = 16


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def boundaries_from_plain(pieces: list[str]) -> set[int]:
    """Offsets from pieces already stripped of the word-start marker."""
    offsets, position = set(), 0
    for piece in pieces[:-1]:
        position += len(piece)
        offsets.add(position)
    return offsets


def boundaries_from_raw(pieces: list[str]) -> set[int]:
    """Offsets from raw SentencePiece pieces, which may carry the marker."""
    offsets, position = set(), 0
    for piece in pieces[:-1]:
        body = piece[1:] if piece.startswith(MARKER) else piece
        position += len(body)
        offsets.add(position)
    return offsets


def zone(word: str, cut: int) -> str:
    """The paper's coordinate bins; left edge takes precedence."""
    if cut <= 4:
        return "left_edge"
    if len(word) - cut <= 2:
        return "right_edge"
    return "internal"


def character_reachable(word: str, offset: int, vocab: set[str]) -> bool:
    """Is some vocabulary tiling with a boundary at this offset possible?"""

    def tileable(segment: str, marker_first: bool) -> bool:
        n = len(segment)
        ok = [False] * (n + 1)
        ok[n] = True
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n + 1):
                piece = (MARKER + segment[i:j]) if (i == 0 and marker_first) else segment[i:j]
                if piece in vocab and ok[j]:
                    ok[i] = True
                    break
        return ok[0]

    return tileable(word[:offset], True) and tileable(word[offset:], False)


def main() -> int:
    import sentencepiece as spm

    before = {k: sha(ROOT / v) for k, v in INPUTS.items()}
    oracle = json.loads((ROOT / INPUTS["oracle"]).read_text(encoding="utf-8"))
    if oracle.get("nbest_size") != REGISTERED_NBEST:
        raise SystemExit(
            f"expected the registered n-best of {REGISTERED_NBEST}, "
            f"found {oracle.get('nbest_size')}"
        )

    sp = spm.SentencePieceProcessor()
    sp.Load(str(ROOT / INPUTS["unigram_model"]))
    vocab = {sp.id_to_piece(i) for i in range(sp.get_piece_size())}
    single_chars = sum(1 for piece in vocab if len(piece) == 1 and not piece.startswith(MARKER))

    # Every missed gold boundary, with the word it belongs to.
    missed: list[tuple[str, int, str, bool]] = []
    for row in oracle["items"]:
        word = row["surface_form"]
        gold = boundaries_from_plain(row["gold_segmentation"].split("+"))
        top1 = boundaries_from_plain(row["unigram"]["pieces"])
        stored_union = set().union(
            *(boundaries_from_plain(c["pieces"]) for c in row["candidates"])
        )
        for offset in sorted(gold - top1):
            missed.append((word, offset, zone(word, offset), offset in stored_union))

    in_stored = sum(1 for *_, found in missed if found)
    absent = [(w, o, z) for w, o, z, found in missed if not found]

    # Recovery curve, computed per word and cached: words repeat across offsets.
    cache: dict[tuple[str, int], set[int]] = {}

    def union_at(word: str, k: int) -> set[int]:
        key = (word, k)
        if key not in cache:
            union: set[int] = set()
            for candidate in sp.NBestEncodeAsPieces(word, k):
                union |= boundaries_from_raw(candidate)
            cache[key] = union
        return cache[key]

    curve = []
    for depth in DEPTHS:
        recovered = sum(1 for w, o, _ in absent if o in union_at(w, depth))
        curve.append(
            {
                "nbest_size": depth,
                "recovered": recovered,
                "of": len(absent),
                "fraction": recovered / len(absent) if absent else None,
            }
        )

    by_zone = {}
    for zone_name in ("left_edge", "right_edge", "internal"):
        zone_absent = [(w, o) for w, o, z in absent if z == zone_name]
        first_full = None
        for depth in DEPTHS:
            if zone_absent and all(o in union_at(w, depth) for w, o in zone_absent):
                first_full = depth
                break
        by_zone[zone_name] = {
            "absent_from_stored_16best": len(zone_absent),
            "all_recovered_by_nbest": first_full,
        }

    unreachable = [
        {"surface": w, "offset": o, "zone": z}
        for w, o, z in absent
        if not character_reachable(w, o, vocab)
    ]

    result = {
        "schema_version": "boundary_availability_depth_v0_1",
        "analysis_type": "exploratory_post_hoc_not_registered",
        "scope": (
            "Development items and the frozen train-derived Unigram model only. "
            "No holdout, no LM test split, no training, no change to any "
            "registered value or reported path."
        ),
        "input_files": INPUTS,
        "input_sha256": before,
        "registered_nbest_size": REGISTERED_NBEST,
        "totals": {
            "gold_boundaries_missed_by_top1": len(missed),
            "present_in_stored_16best": in_stored,
            "absent_from_stored_16best": len(absent),
        },
        "recovery_by_nbest_size": curve,
        "by_zone": by_zone,
        "vocabulary_reachability": {
            "single_character_pieces_in_vocabulary": single_chars,
            "offsets_unreachable_under_the_vocabulary": len(unreachable),
            "unreachable_examples": unreachable[:5],
            "note": (
                "Trivially zero: full single-character coverage means the "
                "all-characters segmentation realises every boundary. This "
                "rules out a vocabulary explanation; it is not itself a "
                "finding about the tokenizer's useful behaviour."
            ),
        },
        "interpretation": (
            "No missed gold boundary is impossible under the vocabulary, and "
            "none is absent from the lattice. Absence from the stored list is a "
            "property of truncating n-best at the registered 16. The failure is "
            "therefore selection at two levels -- which candidate is ranked "
            "first, and how many candidates are considered at all -- not a gap "
            "in the vocabulary."
        ),
        "not_a_claim": (
            "A boundary appearing at some n-best depth does not mean a usable "
            "selector would choose it, nor that all desired boundaries coexist "
            "in one candidate. Widening the beam enlarges the candidate set; it "
            "does not supply a criterion for choosing within it. This analysis "
            "is exploratory and was not pre-registered."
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
                "missed_by_top1": len(missed),
                "present_in_stored_16best": in_stored,
                "absent_from_stored_16best": len(absent),
                "recovery": {c["nbest_size"]: f"{c['recovered']}/{c['of']}" for c in curve},
                "unreachable_under_vocabulary": len(unreachable),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
