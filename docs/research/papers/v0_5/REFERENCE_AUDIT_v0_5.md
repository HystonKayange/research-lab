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
