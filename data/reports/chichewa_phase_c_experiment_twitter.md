# Phase C social card — notes before posting

Asset: `chichewa_phase_c_experiment_twitter.png` (2026-08-14).

## The figures are correct

Every number on the card matches the registered Phase-C values in
[`phase_c_morphology_v0_2_results.json`](phase_c_morphology_v0_2_results.json):
BPE8k F1 0.4622 / TPC 0.2285; Unigram8k 0.5551 / 0.2281; StatBound 0.5551 at
every λ in {0.0, 0.25, 0.5, 1.0, 2.0}, TPC 0.2281–0.2283; "Provisional λ* = 0.25";
"SC4-dev: not met". The card reports a negative result as a negative result.

## Two things to fix before posting

**1. The footer overstates isolation.** It reads "No holdout or LM test
accessed". Frozen-split verification hashes every entry in the split's
`checksums.json`, and that file lists `test/*`, so any freeze-verifying code
path reads the LM test split. The Phase-C scorer itself is not among those
paths, so the claim is defensible for that run in isolation — but the
tokenizers it reports on were trained by scripts that do hash `test/*`. As a
flat statement on a public card it is the wording D-0024 corrected. Say "not
evaluated", not "not accessed".

**2. 0.5551 now travels with a qualification.** It remains the registered
result (D-0023), but a separately versioned post-hoc audit rescored the same
stored paths with fixed denominators and put Unigram at 0.5222. A card quoting
0.5551 with no pointer is not wrong, but it is less complete than the README
and the paper now are.

## Suggested replacement footer

> Development set only. Morphology holdout and LM test not evaluated.
> Registered scorer; a post-hoc fixed-denominator audit gives 0.5222 for
> Unigram. Negative result: SC4-dev not met.

If that will not fit, the minimum change is "not accessed" → "not evaluated".

The image is archived here as a record of what was prepared. Nothing in the
repository indicates it was ever posted.

## Decision: retired, not reissued (D-0026)

The card is **not to be posted in its current form**. It is kept as an archived
artifact of the Phase-C write-up and is not being regenerated: the image has no
committed source, so reissuing would mean rebuilding it by hand for an asset
with no established use, and the project is in write-up rather than promotion.

If a card is wanted later, build it from
[`publication_snapshot_v0_2.json`](publication_snapshot_v0_2.json) so its figures
are generated from the frozen source rather than transcribed, and use the
replacement footer above.
