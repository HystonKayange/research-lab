# Final submission audit — GO / NO-GO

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

## Remaining blockers — author decisions

1. **Annotator authorship.** The sole annotator produced every label and decided
   11 adjudicated exceptions. The repository records nothing about an authorship
   offer, manuscript approval, compensation, or consent to the acknowledgment
   wording. For a paper whose central contribution is an annotation instrument,
   this should be decided deliberately.
2. **Author review** of §2, the Discussion and the Ethics statement — the
   sections written on the author's behalf.
3. **Venue facts unconfirmed**: submission URL, anonymity policy, whether the
   ACL template is mandatory, supplementary-material rules. The workshop site
   was a stub; email `africanlp-2027 [at] googlegroups.com`.
4. **Archival or non-archival.** Recommended: non-archival.

## Known, disclosed, not blocking

- 7 references remain unverified against source; all are long-established works
  and none carries a specific empirical claim in this paper.
- Three diagnostics touching published claims have no decision-log entries.
- No inter-annotator agreement exists; none was manufactured.
