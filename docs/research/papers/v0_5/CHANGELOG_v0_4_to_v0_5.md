# Changelog: v0.4 → v0.5

Submission-readiness pass. No research redesign. v0.3 and v0.4 are preserved
unchanged; no registered value, success criterion or lock is affected.

## Scientific

**1. Limitations contradiction removed.** The section said the strict audit
"cannot cover BPE" while Table 1 reported a reconstructed strict BPE row. It now
states that BPE has no archived per-item predictions and that its row is
reconstructed, pointing to the controls in §4.4.

**3–4. Individual reachability separated from joint representability.** v0.4
established that no individual missed boundary is a vocabulary limitation. That
is a per-boundary claim and did not establish that a whole gold analysis is
available. New diagnostic (`gold_joint_realizability_v0_1.py`, exploratory):

| Property | Items |
|---|---|
| Gold pieces all present in the vocabulary | **23 / 162** |
| Complete gold boundary set in one candidate, *n*=16 | 22 / 162 |
| …*n*=32 | 23 / 162 |
| …*n*=512 | 23 / 162 |

Enumerating from 16 to 512 gains **one** item, and the plateau equals the number
of items the vocabulary can express. For 139 of 162 items the gold pieces
(`gaw`, `funs`, `teng`, `edw`, …) are not vocabulary entries, so a path carrying
every gold cut still reaches it through sub-morphemic pieces.

The paper now states both levels: enumeration depth governs whether a boundary
can be **placed**; the vocabulary governs whether the analysis can be
**expressed**. The abstract, contributions and conclusion were rewritten for
consistency — v0.4's "not a gap in the vocabulary" was true per-boundary and
misleading if read as a claim about whole analyses.

**6. Linguistic-deterioration claim withdrawn.** v0.4 said F1 rose "while the
analysis gets worse". The project has no independent utility function over
segmentations, so that is not supported. v0.5 says the metric credits the
recovered gold boundary more than it penalises the added ones, and states
explicitly that no claim of linguistic quality is made.

## Terminology

**2. "Beam" removed.** SentencePiece returns the *n* highest-scoring
segmentations under the unigram model, ordered by score, with no pruning
parameter exposed — verified against the implementation. Calling this a beam
was wrong. The paper now says *enumeration* and *n-best list*, describing the
observable property rather than asserting an algorithm.

**5. Heading changed** from "Why the oracle is not a training target" to
"Limits of unconstrained oracle distillation", matching what the evidence
supports.

## Presentation

**7. Reproducibility appendix added** (Appendix A), with corpus sizes, tokenizer
configuration, model architecture, parameter count (3,364,992), full training
hyperparameters, compute budget, metric definitions and environment versions —
all read from frozen configuration files. Placed after the bibliography per ACL
convention.

**8. Internal register commentary removed from the bibliography.** The
verification note on Msaka & Biberauer now records only the earlier version;
provenance stays in the internal register.

**10. Tone.** Seven conversational or defensive constructions replaced with
direct statements ("It is tempting to read those as unreachable" → "Those
offsets are nonetheless reachable", etc.).

## Verification

**9.** Checker extended 27 → **31 checks**, now also asserting the joint table
against its artifact and its exploratory labelling. All statistics and table
values re-verified against frozen files. Both copies pass.

## Build

| | Author | Anonymous |
|---|---|---|
| Content pages (counted toward limit) | 7 | 7 |
| Total incl. references and appendix | 9 | 9 |
| LaTeX errors / undefined refs / overfull boxes | 0 / 0 / 0 | 0 / 0 / 0 |

## Not changed

Registered morphology and LM values; SC1–SC9; λ\* = 0.25; the frozen benchmark
and its SHA-256; the annotation policy; disclosure of prior public exposure of
protected test artifacts; acknowledgment of AI-assisted research.
