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
| Who annotated | One native Chichewa speaker. |
| Compensation and consent | **Not recorded in the repository.** See the authorship assessment below. |
| Instructions | The Level-B adjudication policy is published in the repository. |
| Agreement | **None.** There is no second annotator and no inter-annotator agreement statistic. This is stated plainly and no proxy is substituted. |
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

This disclosure appears in the acknowledgments of the non-anonymous version and
is withheld from the anonymous copy only where it would identify the authors.

## F. Reproducibility

Every table value is machine-verified against frozen result files by
`check_paper_v0_3.py` (31 checks), which fails on any mismatch and on the
reappearance of either withdrawn claim. The release lets a reviewer reproduce
all reported numbers without retraining a model.

---

## Authorship and acknowledgment assessment (item 12)

The annotator supplied the original labels for 200 records and made the final
decisions on 11 adjudicated exceptions. Against common authorship criteria
— substantial contribution to data acquisition or interpretation, plus approval
of the submitted version, plus accountability for the work — the first is
clearly met.

**This is unresolved and requires the author's decision.** The repository does
not record whether the annotator:

1. was offered or declined authorship;
2. has reviewed and approved the manuscript;
3. was compensated, and on what terms;
4. consents to the acknowledgment wording in the current draft.

The manuscript currently names the annotator only as "a native Chichewa-speaking
annotator" in the acknowledgments. For a project whose central contribution is
an annotation instrument, acknowledgment-only treatment of the sole annotator
warrants deliberate justification rather than default. **Resolve before
submission.**
