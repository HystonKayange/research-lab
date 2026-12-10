# Final submission audit — GO / NO-GO

> **Superseded 2026-12-10 by `SUBMITTED.md`.** This audit describes a
> pre-submission state: a 7-content-page, 9-page build with a 14-entry
> bibliography, audited across 7 identifying-string probes. The paper that was
> actually submitted has 8 content pages, 10 pages, 18 references and was
> probed 9 ways. The figures below are kept as the record of that earlier pass
> and are deliberately not restated. The "URGENT" OpenReview-profile section and
> the four author decisions below are all resolved; see `SUBMITTED.md` and
> `BLOCKERS.md`.

Target: AfricaNLP 2027 @ EACL 2027. Deadline **15 December 2026, Anywhere on Earth**.

## Verdict: **GO**, conditional on four author decisions

No scientific or technical blocker remains. Every outstanding item is a
decision only the author can make. None requires further analysis.

## Audit results

| Check | Result |
|---|---|
| Paper checks, author copy | **31 / 31** |
| Paper checks, anonymous copy | **31 / 31** |
| LaTeX errors / undefined refs / overfull boxes | 0 / 0 / 0 |
| Content pages (counted toward limit) | **7** of 4–8 |
| Total pages incl. references and appendix | 9 |
| PDF metadata (Title/Author/Subject/Keywords) | **all empty** |
| Identifying strings in text layer | **0** across 7 probes |
| Benchmark SHA-256 in anonymous copy | **0** (withheld, as designed) |
| Embedded URLs | none |
| Appendix placement | after bibliography, ACL convention |
| Appendix counts toward limit | no |
| Repository security scan | 591 files, 0 findings |

## Issues found and fixed in this pass

1. **Joint-representability analysis** now named among the exploratory,
   post-hoc analyses in Limitations (previously only two were listed).
2. **Mchombo reference**: internal commentary and the front-matter URL removed.
3. **Reproducibility contradiction resolved.** The appendix previously said
   reviewers can reproduce every number while the release is withheld during
   review. It now states that the release follows acceptance, that reviewers
   have the description rather than the artifacts, and makes **no claim** of
   independent verifiability before release.
4. **Exact joint representability defined**: equality with the complete gold
   boundary set, every gold boundary present and no additional boundary.
   Implementation verified to enforce exactly this (`== want` on boundary sets).
5. **Training budget corrected.** The appendix claimed a target of 4×10⁶
   characters and an 8000-step cap, taken from a superseded config block. The
   reported runs used **138,713,970 characters (30 effective epochs)**, a 2%
   overshoot tolerance and a 100,000-step cap. Corpus figures now exclude line
   terminators, matching the budget's own definition.
6. **MoVoC claim softened.** "Strongest morpheme-boundary scores" overstated a
   result that is best-in-3-of-4 on MorphScore and best-in-2-of-4 on boundary
   precision.

## Verification performed

- **17 / 17 appendix values** re-verified against frozen configuration and
  result files: corpus sizes, budget, parameter count (3,364,992), optimizer
  settings, architecture widths, vocabulary statistics.
- **Diagnostics re-run**: BPE reconstruction control 162/162; joint
  representability 23/162 with the 22→23 plateau intact.
- **7 of 14 references verified** against ACL Anthology or arXiv, including
  every post-cutoff citation and every specific empirical claim attributed to a
  source. Mager et al. confirmed: supervised methods score better on
  segmentation yet under-perform in MT — exactly as cited.

## Venue requirements — now confirmed from the official CFP

| Requirement | Value | Our status |
|---|---|---|
| Platform | **OpenReview** | profile needed — see urgent item below |
| Direct submission deadline | 15 December 2026 | — |
| ARR commitment deadline | 22 December 2026 | not applicable (direct) |
| Full paper length | 4–8 pages | **7 content pages** |
| Template | ACL style files (GitHub or Overleaf) | **acl.sty from the official repo** |
| Review model | two-way anonymised | **anonymised; 0 identifying strings** |
| Limitations section | required | **present** |
| Responsible NLP checklist | required, on OpenReview | content drafted in `RESPONSIBLE_RESEARCH.md` |
| AI assistance | declare in the checklist, with uses | drafted |
| Model as author | prohibited | **one author; no model listed** |
| Supplementary material | optional | none submitted |
| Archival extra page | +1 page if accepted archival | noted |
| Desk rejection | 3 days to fix non-compliance | safety net |

**Theme fit, honestly.** The 2027 theme is "from research to real-world
AfricaNLP applications", and the CFP particularly welcomes deployment,
real-user evaluation, data governance and resource maintenance. This paper is
none of those. It fits the standing topic "NLP research for languages spoken in
Africa, including systems, resources and evaluation methodologies" and the
catch-all topic, so it is in scope — but it is off-theme, and a reviewer may say
so. Worth a sentence in the submission note framing the Level-B instrument as a
reusable resource for Chichewa.

## URGENT — may block submission regardless of the paper

**OpenReview profile moderation takes up to two weeks for profiles created
without an institutional email.** The deadline is 15 December 2026. If you do
not already have an OpenReview profile, or yours was created with a personal
address and is unmoderated, create or check it **today**. The paper being ready
does not help if the account is not.

## Remaining blockers — author decisions

1. **Annotator authorship.** The sole annotator produced every label and decided
   11 adjudicated exceptions. The repository records nothing about an authorship
   offer, manuscript approval, compensation, or consent to the acknowledgment
   wording. For a paper whose central contribution is an annotation instrument,
   this should be decided deliberately.
2. **Author review** of §2, the Discussion and the Ethics statement — the
   sections written on the author's behalf.
3. **OpenReview profile** — confirm it exists and is moderated in time.
4. **Archival or non-archival.** Recommended: non-archival.

## Known, disclosed, not blocking

- **All 14 references verified against ACL Anthology, arXiv or publisher
  records**, as the CFP requires ("Read every reference a model suggests before
  you cite it"). Verification corrected four errors: Sälevä & Lignos was cited
  to the EACL main volume when it is the **Student Research Workshop**, and the
  author's name lacked its diacritics; three entries were missing page numbers;
  and Mchombo was credited for the noun-class system, which that book — a
  syntax guide — does not cover in a dedicated treatment. Noun-class material
  is now attributed to Msaka & Biberauer, and Mchombo to the verb-stem and
  extension chapters it does cover. Claim support was checked individually for
  every reference, not only bibliographic detail.
- Three diagnostics touching published claims have no decision-log entries.
- No inter-annotator agreement exists; none was manufactured.
