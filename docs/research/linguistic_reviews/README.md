# Chichewa boundary-granularity reviews (archived provenance)

Two independent linguistic reviews, dated **2026-08-14**, commissioned to decide
how finely a Chichewa morphology benchmark should be segmented. They are the
origin of the **Level B** standard: review B's section 8 is titled "Independent
recommendation: Level B (Medium)", and the A/B/C granularity framing both
reports use is what
[`CHICHEWA_LEVEL_B_ADJUDICATION_POLICY_v0_2.md`](../CHICHEWA_LEVEL_B_ADJUDICATION_POLICY_v0_2.md)
later froze.

They were uncommitted until 2026-12-09, so until then the central annotation
standard had no recorded origin. They are archived here as **provenance, not
authority**. The frozen policy is the authority; where a review and the policy
differ, the policy governs. No benchmark label was taken from these documents
without passing through the policy and native-speaker adjudication.

| File | Notes |
|---|---|
| `chichewa-morphology-boundary-report.md` | Review A. Longer. Section "What is source-grounded and what is an inference" separates established facts from the report's own policy inferences. |
| `chichewa-morphology-boundary-report-grok.md` | Review B. Declares it did not use tokenizer outputs, scores, the morphology holdout, the LM test, "Claude labels, or any other research-agent report". Recommends Level B and flags "Needs a Bantu linguist" for several questions. |

Both analyse the same contested items as the self-review adjudication queue —
review B's example 11.1 *Tikukudalitsani* is `morph_dev_0007`, and 11.8
*itamaliza* is `morph_dev_0189`.

## Authorship: unattributed

Neither document names its author, and the repository cannot establish one:

- Review B states it did not use "Claude labels", so it is not Claude's output.
- Its filename says `grok`, which is suggestive but is not a statement by the
  document itself.
- Review A carries no authorship marker of any kind.
- The sibling archive at
  `data/research/morphology_benchmark_v0.1/development/ai_annotator_b_bundle/outputs/`
  has a `codex_AI/` directory that was created and left **empty**.

They are therefore recorded as **unattributed AI-assisted linguistic review**.
A guessed attribution in a provenance record is worse than none. The paper's
existing wording already covers their role: computational linguistic assistance
supported research and proposal generation and was not a second independent
human annotator.

**This question is closed (D-0026).** No record inside the repository can
attribute them, and the attribution does not affect any result: these documents
informed a policy that was then frozen and applied by a named human annotator,
and no benchmark label derives from them directly. If session records later
identify the author, add it here as a dated amendment rather than reopening the
provenance question.

## Citation status

Review B honestly disclosed that two designated sources were not retrieved in
its session: a Cambridge excerpt that "did not complete download", and a Msaka &
Biberauer PDF whose URL returned **404**. Review A nonetheless cited that work
with a precise page range, and the two reviews gave different years (2024 versus
2017) and different titles. That looked like a citation-integrity problem.

It was checked on 2026-12-09 and **resolved in the reviews' favour**. Both
citations are real, and they are two stages of the same work:

- Peter Msaka and Theresa Biberauer, "Noun class prefixes aren't nominalisers:
  Insights from deverbal nominalisation in Chichewa", *Cambridge Occasional
  Papers in Linguistics* **16 (2024), article 10, pp. 229–262**.
  Live PDF: <https://www.copil.mmll.cam.ac.uk/files/v16_Msaka_Biberauer.pdf>
- Msaka & Biberauer (2017), "Some aspects of the grammar of deverbal
  nominalisation in Chichewa" (SAMWOP-6), the earlier version of that work.

Review A's year, author order and page range are all correct. Review B's URL was
dead because the volume is served from `copil.mmll.cam.ac.uk`, not
`mmll.cam.ac.uk`; the Cambridge paths it tried still return 404 today. The
verified entry is recorded in
[`verified_references.csv`](../../../data/research/prior_art/verified_references.csv).

**Not every reference in these reviews has been verified** — only the one that
looked contradictory. Treat the remaining citations as unverified secondary
claims, consistent with
[`MTHANDIZI_TOKENIZER_PRIOR_ART_PLAN.md`](../MTHANDIZI_TOKENIZER_PRIOR_ART_PLAN.md),
which requires a DOI or authoritative URL and forbids fabricated references.

See decision log D-0025.
