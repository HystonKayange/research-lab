# Reference audit — v0.5 related-work revision, 2026-12-10

Scope: the final literature pass before submission. No experimental result,
registered criterion, or protected dataset was touched.

## Method

Every claim attributed to a source below was checked against the **full text**
of the original publication, not an abstract or a secondary summary. Publisher
PDFs (ACL Anthology, arXiv) were retrieved and their text extracted locally
with `pdftotext`; the first extraction attempts returned compressed streams, so
the bodies were read from the decoded text.

Bibliographic metadata came from `aclanthology.org/<id>.bib` for every
Anthology-hosted entry, and from the Crossref API for the one IEEE record. All
18 entries were machine-compared field by field against those sources —
title, author, pages, year, DOI — rather than read by eye.

## New references, and the claim each supports

| Reference | Read | Supports |
|---|---|---|
| Munro & Manning (2010), NAACL 510–518 | full text | Earliest computational work on Chichewa we located. Their unsupervised segmenter ran at ~90–95% recall against 40–50% precision, and they conclude recall should be weighted above precision for a downstream classifier, because a spurious cut can be undone by a model that re-sequences tokens while a missed boundary leaves morphemes fused. Unigram's profile on our instrument is the inverse (precision 0.80, recall 0.45) — the direction they identify as unrecoverable. They also build their parser as CFGs over the affix inventory in Mchombo (2004), the same descriptive source our rubric uses. |
| Stephen & Libovický (2026), Findings EACL 3783–3791 | full text | (a) Independent corroboration of the Unigram > BPE ordering, via IBM Model 1 alignment between subwords and UniMorph features over ten languages. (b) Their metric tracks boundary **recall** (mean Spearman 0.86, split features) while correlating weakly or negatively with **precision** — direct support for reporting a boundary score's components separately. (c) Verified that they do **not** make the availability-versus-selection distinction: they score the single segmentation each tokenizer emits, with no n-best list, lattice, enumeration depth, or joint-representability analysis anywhere in the paper. Their ten languages (hy, fi, kn, en, de, nl, cs, hr, hu, sk) include no Bantu language. |
| Haslett & Cai (2025), TACL 13:408–423 | full text | Questions the yardstick itself: tokens match morpheme surface forms in only 21–42% of word pairs sharing both, and pairs sharing a token but no morpheme stay more semantically similar than length-matched controls. Their 41 languages are not enumerated in the body; the only African language named is Afrikaans, which they describe as Germanic. No Bantu language appears anywhere in the text. |
| Teklehaymanot et al. (2026), arXiv 2509.08812v2 | full text | The corrected MoVoC. See below. |

## The MoVoC correction

The published version (Findings EMNLP 2025, 13131–13144) is retained and cited
alongside the correction, as instructed. Read from the correction notice and
body of v2:

- It is a corrected version issued "following the advice of the EMNLP 2025
  programme chairs". The evaluation artifacts behind the published results were
  not recovered and the published figures could not be reproduced from the
  released code and data; every result is replaced by one reconstructed from the
  public repository. The method is unchanged.
- Part of each published evaluation set consisted of words whose morpheme
  boundaries had constrained the training of the MoVoC-Tok scoring them, which
  the baselines never saw. All results are now scored on held-out words only.
- Corrected intrinsic result: highest MorphScore in **three of four** languages,
  highest boundary precision in **two of four** — "not all four". All values are
  far below the published ones: boundary precision 0.24–0.56 against a published
  73.9–88.3.
- The translation table is **withdrawn**: decode outputs are absent from the
  repository, recorded hypothesis-to-reference length ratios of 2.06–15.10 show
  generation failing to terminate, and the decoding configuration and model
  initialisation cannot be established. "This version makes no extrinsic claim."
- The published qualitative examples are also withdrawn; the released tokenizers
  do not produce the segmentations shown.

Our §2 now states the 3-of-4 / 2-of-4 result, takes every MoVoC number from the
corrected version, and relies on neither the withdrawn extrinsic results nor the
superseded intrinsic ones. We additionally cite the correction's own observation
that the boundary constraint "does not reliably yield morpheme-aligned units"
for individual words and is visible only in aggregate, because it acts during
vocabulary construction while encoding applies the learned merges without
morphological information.

## Corrections made to the existing bibliography

1. **Three entries were silently losing their page numbers.** `bostrom2020bpe`,
   `kudo2018regularization` and `kudo2018sentencepiece` had `pages` fields added
   by the previous pass, but with **no comma after the preceding `url` field**.
   BibTeX dropped them, and the rendered bibliography carried no page numbers for
   any of the three. The previous pass's claim that the pages had been added was
   therefore true of the file and false of the PDF. Syntax repaired; the ranges
   4617–4624, 66–75 and 66–71 now render.
2. **`asgari2026morphbpe` had no page range at all** — 41610–41621 added.
3. **DOIs added to twelve entries** that lacked them, from the Anthology records.
   `poon2009morphology` and `munro2010subword` have no DOI at the Anthology
   either, so none was invented.
4. **Sälevä: we depart from the Anthology record deliberately.** Its BibTeX
   gives "Saleva, Jonne" without diacritics, and so does the paper's landing
   page and the PDF's embedded metadata. The **printed byline on page 1 of the
   paper reads "Jonne Sälevä"**, and the Anthology's own author page is headed
   "Jonne Sälevä" with "Also published as: Jonne Saleva". We keep the diacritics;
   the database record is the error.
5. **Checker bug fixed.** `check_paper_v0_3.py` resolved the bibliography from a
   hardcoded v0.3 path while taking the paper from the command line, so v0.4 and
   v0.5 were being checked against the v0.3 bibliography. That passed only
   because all three key sets were identical. It now resolves the bibliography
   from the `\bibliography{...}` directive of whichever paper is checked, and
   fails if that file is missing. This is what caught the four new keys.

Titles, author lists and years matched the authoritative records for all 14
Anthology-hosted entries with no discrepancies.

## Assessed and excluded

**Ndebvu, Anderson, Malema, Moyo & Ijebu — "Hybrid Approach for Automatic
Stemming of Chichewa Words Using Clustering with 4-grams and Affix Stripping",
2024 34th International Conference on Computer Theory and Applications (ICCTA),
IEEE.** Existence and venue confirmed via Crossref, DOI
`10.1109/ICCTA64612.2024.10974784`, dated 2024-12-14. **Not cited.** IEEE Xplore
returned HTTP 202 with an empty body, no open-access copy was found, and the
Crossref author field is itself malformed ("Anderson G", "Malema G"), so the
author list cannot be stated reliably. With no access to the method, data or
results, any sentence about it would rest on its title. The instruction was to
include it only if the original publication supports a meaningful connection,
and that could not be established.

This exclusion is a known gap, not a judgement that the work is irrelevant: it
is prior computational morphology on Chichewa specifically, and is the most
likely omission a reviewer with IEEE access would notice.

## Novelty claims

The manuscript makes no first-ever or priority claim, and none was added. §2
already carried "We make no novelty claim for log-linear reranking"; the new
positioning paragraph ends "We claim no tokenizer, metric or algorithm, and no
priority for any component." Munro & Manning (2010) is now cited as the earliest
computational work on Chichewa we located — stated as what we found, not as an
assertion that nothing earlier exists, and their own 2010 claim to be first is
reported as theirs.

## Unresolved verification limitations

1. The IEEE Chichewa stemming paper above could not be read at any source.
2. `mchombo2004chichewa` (Cambridge University Press) and `msaka2024nounclass`
   (Cambridge Occasional Papers in Linguistics) are not Anthology-hosted and were
   not re-verified in this pass. Both were verified against publisher records in
   the previous pass, and neither was edited here.
3. Haslett & Cai do not enumerate their 41 languages in the body. We state only
   that no Bantu language appears in the paper, which is what the text supports.
4. The claim that Stephen & Libovický do not make the availability-versus-
   selection distinction rests on a full reading of a nine-page paper and a
   search of its text for candidate, n-best, lattice and selection vocabulary.
   Their released code (`github.com/abishekjs/morph-tok-eval`) was not examined.

---

# Addendum — final corrections pass, 2026-12-10 (D-0029)

## All 18 references re-confirmed against the original publications

Eleven Anthology PDFs were downloaded and read in full this pass, rather than
trusted from the previous one. Every claim the paper attributes to a source was
checked against the source's own words.

| Reference | Our claim | Source wording | Verdict |
|---|---|---|---|
| `sennrich2016subword` | "builds a vocabulary by greedy merging" | "iteratively count all symbol pairs and replace each occurrence of the most frequent pair" | supported |
| `kudo2018regularization` | "scores alternative segmentations of a word under a learned distribution"; retains a scored n-best list | "we can use the n-best segmentations of P(x\|X) to incorporate multiple segmentation candidates" | supported |
| `kudo2018sentencepiece` | "both are available through SentencePiece" | "two subword segmentation algorithms, byte-pair-encoding (BPE) … and unigram language model" | supported |
| `bostrom2020bpe` | "Unigram aligns more closely with morphology than BPE in a pretraining setting" | "the latter method recovers subword units that align more closely with morphology" | supported |
| `richburg2020segmentation` | "comparable translation quality with better rare-word recall for Unigram on Swahili and Turkish" | "segmentations based on a unigram language model (Kudo, 2018) yield comparable BLEU and better recall for translating rare source words than BPE"; the comparison is Swahili and Turkish into English | supported — **abstract only**, see limitations |
| `saleva2021morphology` | "no reliable translation advantage for morphology-aware segmentation in low-resource settings" | "no consistent and reliable differences emerge between the segmentation methods" (English ↔ Nepali, Sinhala, Kazakh) | supported |
| `mager2022segmentation` | "better supervised segmentation scores can accompany worse translation" | "although supervised methods achieve better segmentation scores, they under-perform in MT challenges" | supported |
| `hudspeth2026latin` | "improves four downstream tasks … largest gains out of domain"; "condition segmentation on context" | "improves overall performance on four downstream tasks. Performance gains are most pronounced for out of domain texts"; "making our method context-aware" | supported |
| `asgari2026morphbpe` | "constrains merges during tokenizer training, leaving inference unchanged" | "constrains merge operations during tokenizer training to respect morpheme boundaries, while leaving inference…"; "the resulting tokenizer behaves identically to standard BPE at inference" | supported |
| `meyer2022nguni` | "learn segmentation jointly with the language model for four Nguni languages" | "learns how to segment words while being trained for autoregressive language modelling"; "the 4 Nguni languages of South Africa (isiXhosa, isiZulu, isiNdebele, and Siswati)" | supported |
| `poon2009morphology` | "learn unsupervised segmentation with log-linear models" | "the first log-linear model for unsupervised morphological segmentation" | supported |
| `munro2010subword` | 90–95% recall, 40–50% precision; recall weighted above precision | verified verbatim in §5.1 | supported, now scoped — see correction 1 |
| `stephen2026plausibility` | mean Spearman 0.86 over ten languages, recall not precision | "an average correlation of 0.86 with boundary recall when using split features" | supported |
| `haslett2025tokens` | 21–42% of word pairs sharing both | "the same surface forms only 42% of the time for GPT-4o, 32% for GPT-4, and 21% for GPT-2" | supported |
| `teklehaymanot2025movoc` / `…2026movoccorrected` | 3-of-4 MorphScore, 2-of-4 precision; translation withdrawn | verified in the correction notice and Tables 2 and 4 | supported, scale now consistent — see correction 3 |
| `msaka2024nounclass` | noun-class prefixes and deverbal nominalisation | PDF retrieved: COPiL vol. 16, art. 10, pp. 229–262, 2024, ISSN 2050-5949; title and authors confirmed | supported; author corrected to **Peter K. Msaka**, article number 10 added |
| `mchombo2004chichewa` | verb-stem morphology and argument-structure-reducing suffixes | Crossref: DOI 10.1017/CBO9780511486302, Sam Mchombo, Cambridge University Press, 2004, monograph | metadata confirmed, DOI added; chapter content not directly verified — see limitations |

No numerical claim required correction. The two additions to the bibliography
are the Msaka middle initial and article number, and the Mchombo DOI.

## The four textual corrections

1. **"Unrecoverable" qualified.** Munro and Manning's asymmetry is now scoped to
   what they actually claim — unsupervised morphological models feeding a
   *supervised classifier* — and the paper distinguishes explicit segmentation
   recovery from what a language model can learn: "a subword model can learn the
   distribution of a fused multi-morpheme token without ever decomposing it, so
   a missed boundary withholds the explicit unit rather than the information, at
   the cost of the parameter sharing a shared morpheme would permit across
   words." Their result is now read as a reason to report recall and precision
   separately, not as evidence that our recall figure is fatal downstream.

2. **F1 is not a sum.** Both occurrences of "reports their sum" are replaced.
   The Introduction now says an aggregate F1 "identifies neither: as a harmonic
   mean of precision and recall it maps both failures onto one scalar, and
   distinct mixtures of them yield the same value." §2 now says "no single
   boundary score recovers them, because F1 does not decompose into an
   availability term and a selection term."

3. **MoVoC precision on one scale.** Was "0.24–0.56 against 73.9–88.3", which
   mixes fractions with percentages — an inconsistency the correction itself
   carries. Now "0.24–0.56 against a published 0.74–0.88, which that version
   states on a percentage scale". Table 4 of the correction reports fractions
   (0.2385–0.5642), confirming the scale.

4. **AI-assistance declaration reached no reviewer.** The CFP requires declaring
   AI assistance with its uses. The declaration lived in the Acknowledgments,
   which the anonymiser strips entirely, so the review copy contained **no AI
   declaration at all** — a compliance gap present in every anonymous build
   until now. It is now an `\paragraph{AI assistance.}` inside the Ethics
   statement, which survives anonymisation and does not de-anonymise. Confirmed
   present in the review PDF's text layer. The page counter stops where
   Limitations begins, so this cost nothing against the page limit.

## Submission compliance, verified on the final PDF

| Requirement | Result |
|---|---|
| Content pages | **8** of 4–8 (Limitations begins on page 8; Limitations, Ethics and References are excluded from the count) |
| Total pages | 10 |
| LaTeX errors / undefined refs / overfull boxes | 0 / 0 / 0 |
| Author block | renders "Anonymous ACL submission" from `acl.sty [review]` |
| PDF metadata | Title, Author, Subject, Keywords all empty |
| Identifying strings | 0 across 9 probes, benchmark SHA-256 included |
| Acknowledgments section | absent from the review copy (0 occurrences, either case) |
| Limitations section | present, required by the CFP |
| Ethics statement | present |
| AI assistance | declared in the review copy |
| Model as author | none listed |
| Responsible NLP checklist | **no OpenReview field exists for it** — see below |
| Paper checks | 31/31 both copies; v0.3 21/21 and v0.4 27/27 still pass, unedited |

### Responsible NLP checklist

The live venue has only the Submission invitation; no checklist stage is
deployed, so there is nowhere to submit one. Compliance was therefore verified
against the checklist's *content* requirements, which the paper must satisfy
whether or not the form collects them: a Limitations section, a risks
discussion, artifact licensing, compute and parameter reporting, variance
across runs, human-annotation disclosure, and an AI-assistance declaration. All
are present in the review copy; the last was added this pass.
`RESPONSIBLE_RESEARCH.md` holds the full answers if the chairs request them.

## Deadline — the form does not reflect the announced extension

The announced extension is to **17 December 2026**. The live OpenReview
Submission invitation, read 2026-12-10, still carries `duedate`
2026-12-16 12:00 UTC with `expdate` 12:30 UTC. Until the chairs update the
invitation the form will close on the **16th**, whatever the announcement says.
Treat 2026-12-16 21:00 KST as operative and re-read the invitation before
relying on the extra day.

## Verification limitations, this pass

1. **`richburg2020segmentation` has no PDF.** WiNLP 2020 was non-archival and
   the Anthology hosts the abstract only (`2020.winlp-1.40.pdf` returns 404, and
   the landing page carries no PDF link). The claim we attribute to it is stated
   in that abstract verbatim, so the attribution is sound, but no fuller text
   exists to check it against.
2. **`mchombo2004chichewa` chapter content is not directly verified.** It is a
   print monograph; Cambridge's site is behind a challenge page. Metadata is
   confirmed via Crossref. The attribution is independently corroborated:
   Munro and Manning built their Chichewa parser as "context-free grammars for
   all possible prefixes and suffixes according to the formal definitions of
   Chichewa morphology in Mchombo (2004)" — the same material we cite it for.
3. The IEEE Chichewa stemming paper remains unread and uncited, as recorded above.
