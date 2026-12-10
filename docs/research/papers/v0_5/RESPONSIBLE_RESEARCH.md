# Responsible research checklist and disclosures — v0.5

Prepared for AfricaNLP 2027. Answers are drawn from the repository, not from
recollection.

## A. Claims and evidence

| | |
|---|---|
| Do the abstract and introduction state claims the results support? | Yes. Two claims from v0.3 were withdrawn after they failed verification (see the changelog). |
| Are limitations stated? | Yes, in a dedicated unnumbered section. |
| Are results that did not meet the registered criteria reported? | Yes. The paper's principal experimental outcome is a **negative** result under criteria frozen before implementation. |
| Are exploratory analyses labelled? | Yes. The $n$-best depth curve and the joint-realizability analysis are labelled exploratory and post-hoc in the abstract, the tables and the Limitations. The reconstructed BPE row is labelled as reconstruction. |
| Are hypotheses adjusted after seeing results? | No. SC1–SC9 and the $\lambda$ grid were frozen before implementation and were not rewritten. |

## B. Data

| | |
|---|---|
| Corpus provenance | Bible and Wikipedia Chichewa text; provenance recorded in the repository. |
| Sizes reported | Yes — Appendix A: 4,661,047 training characters, 639,767 validation characters. |
| Licensing | Source texts retain their own licences and are **not** redistributed. Original code is MIT. Annotations, trained artifacts and the manuscript are outside that grant. |
| Personally identifying or offensive content | Not assessed systematically. The sources are scripture and encyclopedia text; no user-generated content is included. |
| Held-out data | A test partition exists and is **procedurally locked**. No test metric appears in this paper. Freeze verification hashes every file in the split manifest, including test files, so the accurate statement is "not evaluated", not "never read". |
| Prior exposure | Protected test artifacts were previously present in public version control and were removed in a history rewrite. Caches may retain copies. This is disclosed in Limitations. |

## C. Computation

| | |
|---|---|
| Model size | 3,364,992 parameters in the primary condition. |
| Infrastructure | Single consumer GPU. |
| Budget | Primary runs average 3,932 optimizer updates and 108 seconds each; the three-seed primary comparison is minutes, not hours. |
| Hyperparameters | Appendix A, read from the frozen configuration. |
| Number of runs | 3 seeds × 2 systems in the primary condition; secondary tracks reported in the frozen results. |
| Statistics | Reported with the resolution three seeds afford: paired *t* = 0.407, *p* = 0.723, mean difference 0.59× the seed standard deviation. No equivalence claim is made. |

## D. Human annotation

| | |
|---|---|
| Who annotated | **The author**, a native Chichewa speaker (owner statement, 2026-12-10; D-0027). No third-party annotator was engaged. |
| Compensation and consent | **Not applicable.** The annotator is the author, so no third-party labour, compensation, or consent question arises (D-0027). |
| Instructions | The Level-B adjudication policy is published in the repository. |
| Agreement | **None.** There is no second annotator and no inter-annotator agreement statistic. This is stated plainly and no proxy is substituted. Because the annotator designed the instrument, the labels also carry no independence from the analysis they support; the Limitations section says so. |
| Ethics review | Not sought. The task is linguistic segmentation of published text. |

## E. AI assistance disclosure

Computational assistants were used for literature search, code authoring,
editorial revision, and verification scripting. Specifically:

- Analysis and evaluation code, the verification harness and the manuscript
  drafts were produced with AI assistance under author direction.
- Two unattributed AI-assisted linguistic reviews informed the granularity of
  the annotation policy. They are archived in the repository. They did **not**
  produce benchmark labels: every label passed through the published policy and
  native-speaker adjudication.
- AI assistance did **not** act as a second independent annotator, and no
  AI-generated segmentation entered the gold standard.
- The author is responsible for all scientific claims.

This disclosure is an `AI assistance` paragraph in the **Ethics statement**, so
it survives anonymisation and reviewers see it (D-0029). It previously sat in
the Acknowledgments, which the anonymiser strips in full, so no anonymous build
before 2026-12-10 carried an AI declaration at all.

## F. Reproducibility

Every table value is machine-verified against frozen result files by
`check_paper_v0_3.py` (31 checks), which fails on any mismatch and on the
reappearance of either withdrawn claim. The release lets a reviewer reproduce
all reported numbers without retraining a model.

---

## Authorship and acknowledgment assessment (item 12) — RESOLVED 2026-12-10

The annotator supplied the original labels for 200 records and made the final
decisions on 11 adjudicated exceptions. **The repository owner states that they
performed this annotation themselves** (D-0027).

Consequences:

1. Authorship offer — not owed. The annotator is the sole author.
2. Manuscript approval — the author's own.
3. Compensation — not applicable. No third-party annotator labour was engaged.
4. Acknowledgment wording — rewritten. The manuscript previously credited "a
   native Chichewa-speaking annotator" in the third person, which was literally
   true and implied an annotator independent of the authors. §3, the
   Limitations, the Ethics statement and the Acknowledgments now state that the
   annotator is the author and that the instrument's designer and its labeller
   are the same person. The first three carry into the anonymous review copy.

The ethics question is closed. The methodological one it replaces — a benchmark
labelled by the person who designed it, with no second annotator and no
agreement estimate — is now disclosed in the paper rather than implied away. A
second, independent annotator remains the highest-value improvement available
to this project.
