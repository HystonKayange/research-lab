# Changelog: v0.3 → v0.4

Every substantive scientific change, with its evidence. v0.3 is preserved
unchanged at `docs/research/papers/v0_3/`.

No registered value changed. No success criterion was altered. The morphology
holdout and the LM test split were not opened. All new analysis uses
development data and the frozen train-derived tokenizers.

---

## Critical: claims that were wrong in v0.3

### C1. The "vocabulary problem" is withdrawn

**v0.3 said:** 49 gold boundaries are "unavailable at any rank"; the right edge
is "a partial vocabulary problem"; "49 of the 292 missing boundaries are not
selectable at any rank".

**Why it was wrong:** "absent from every candidate" was computed over the 16
stored candidates. That is a statement about the registered `n`-best size, not
about the vocabulary or the lattice.

**Evidence:** `data/reports/boundary_availability_depth_v0_1.json`, produced by
`scripts/evaluation/boundary_availability_depth_v0_1.py`.

| `n`-best | Recovered |
|---|---|
| 16 (registered) | 0 / 49 |
| 32 | 32 / 49 |
| 64 | 44 / 49 |
| 128 | 47 / 49 |
| 256 | **49 / 49** |

Separately, 0 of 49 are unreachable under the vocabulary: with 909
single-character pieces, the all-characters segmentation realises every
boundary.

**v0.4 says:** none of the 292 missed boundaries is a vocabulary limitation;
243 are in the stored 16-best and all 49 others appear by `n`-best 256. The
failure is selection at two levels — rank within the beam, and beam width.

**Status:** exploratory, post-hoc, not pre-registered. Labelled as such in the
abstract, Table 2, and Limitations.

**Net effect:** the thesis is *strengthened*. "Availability is not selection"
becomes total rather than partial.

### C2. The BPE ordering claim is now supported rather than asserted

**v0.3 said:** "the ordering survives the stricter denominators", while Table 1
left BPE's strict row blank because per-item predictions were never stored. The
claim could not be checked.

**What changed:** BPE encoding is deterministic given a fixed model, so the
predictions are reconstructable. `scripts/evaluation/reconstruct_bpe_predictions_v0_1.py`
re-encodes the 162 development surfaces with the frozen BPE model.

**Controls, because a reconstruction must be validated and not assumed:**

| Control | Result |
|---|---|
| Same procedure applied to Unigram, whose paths *were* stored | **162 / 162 exact** |
| Reconstruction under registered rules vs frozen Phase-C aggregate | **F1 and recall identical to 16 d.p.** |
| Residual difference | precision and exact match only, = 1/162 |

The residual is `morph_dev_0161` (`fupi`), where BPE emits `▁`+`fupi`; after
marker-stripping that leaves an empty piece which the registered scorer retains
and the strict evaluator removes. It adds no gold boundary, which is exactly
why F1 and recall are unaffected.

**v0.4 adds:** BPE strict macro P/R/F1/exact = 0.6687 / 0.3779 / **0.4370** /
0.0617, against Unigram's 0.5222 F1. The ordering holds under both scorers.

**Status:** reconstructed, not retrieved. Marked with a dagger in Table 1 and
explained in §4.4. The registered BPE aggregate remains the registered result.

---

## Major

### M1. The worked example was mislabelled

The snapshot counts a path as adding a non-gold boundary when
`(oracle − unigram) − gold` is non-empty — that is, **newly introduced**. Of 125
changed paths:

| | Count |
|---|---|
| Introduces non-gold | **31** |
| Retains non-gold inherited from Unigram | **17** |
| No non-gold at all | 77 |

v0.3's example `Anawapitikitsabe` is in the **17**, not the 31: the oracle added
only offset 1, which *is* gold, while `pi+ti+ki+tsa` was already Unigram's. It
sat beside the "31 introduce" statistic and read as an instance of it.

**v0.4:** reports the three-way split; adds `wolonjezedwa` as a true member of
the 31 (oracle splits the stem `lonjez` → `lo+nje+z`, gaining F1 0.500 → 0.571
while introducing two unsupported cuts); keeps `Anawapitikitsabe` explicitly
labelled as retention. The supplement's selection rule was corrected to match
the statistic it illustrates.

### M2. A withdrawn result is no longer cited as evidence

MoVoC's authors have **withdrawn the machine-translation results** of the
published version. v0.3 cited MoVoC for "intrinsic gains without significant
automatic translation gains" — i.e. relied on the withdrawn claim.

**v0.4:** cites MoVoC only for its morpheme-aware vocabulary construction and
intrinsic results, with a footnote recording the withdrawal.

### M3. Related work no longer presents a one-sided evidence picture

v0.3's dissociation paragraph cited only null or negative findings.
`hudspeth2026latin` (EACL 2026, verified) reports that morphology-guided
tokenization **improves** four downstream tasks for Latin, with the largest
gains out of domain.

**v0.4:** states that the evidence is genuinely mixed and cites Hudspeth as the
positive case.

### M4. Metric versions are now labelled where counts are quoted

v0.3 wrote "292 missed gold boundaries against 64 non-gold predicted cuts",
mixing a figure identical under both scorers (292) with a registered-only count
(64; strict = 61).

**v0.4:** reports strict micro 197 / 61 / 292 and notes that the registered
scorer gives 64 false positives, the three-boundary difference being exactly the
three disclosed empty normalized pieces.

### M5. Over-generalisation guarded

**v0.4** adds to the Discussion that the conclusions are claims about how to
report tokenizer evaluations, drawn from one instrument, one language and one
annotator, and license no extrapolation to Bantu or African languages generally.

---

## Minor

- Page numbers added for two references confirmed during verification
  (Teklehaymanot et al. 13131–13144; Hudspeth et al. 5761–5775).
- The author build now uses the `preprint` option; only the anonymous build uses
  `review`. v0.3 built both in review mode, putting line numbers on the author
  copy for no reason.
- Page-limit checking now counts **content** pages (6) rather than total pages
  including references (8), which is what ACL venues actually limit.

---

## Verification

`scripts/publication/check_paper_v0_3.py` extended from 21 to **27 checks**,
now also asserting the BPE strict row against the reconstruction, the depth
table against its artifact, that the depth analysis is labelled exploratory,
and that neither withdrawn claim reappears. Each new guard is mutation-tested.

Statistics independently recomputed from frozen files: LM means, standard
deviations, paired *t* = 0.407, *p* = 0.723, and strict macro/micro
(197 / 61 / 292) all reproduce.

---

## What did not change

Registered morphology and LM values; success criteria SC1–SC9; λ\* = 0.25; the
frozen benchmark and its SHA-256; the annotation policy; the disclosure of
prior public exposure of protected test artifacts; the acknowledgment of
AI-assisted research.
