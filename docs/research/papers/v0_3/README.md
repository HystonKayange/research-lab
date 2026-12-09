# v0.3 — SIGMORPHON/ACL format

`unigram_undersegments_chichewa_v0_3.tex` is the restructured paper targeting a
SIGMORPHON-style ACL workshop. v0.2 (Markdown + reportlab PDF, one directory up)
remains the released working draft and is unchanged; this is a parallel lineage,
not a replacement.

## What changed from v0.2

- Standard venue structure, with contributions stated explicitly in §1.
- The reranker is defined formally (Eq. 1–2) rather than described in prose.
- The primary LM result now reports what three seeds can resolve: the mean
  difference is 0.59× the seed-to-seed SD of Unigram, paired *t* = 0.407,
  *p* = 0.72. SC1 still fails on its pre-registered rule; the statistics bound
  the experiment's resolution, and no equivalence test is claimed.
- A worked-examples table (Table 4), selected by published partition rules
  rather than by eye.
- Registered and strict-evaluator scores appear side by side in Table 1.
- Mandatory ACL `Limitations` section, plus an ethics statement.

## Building

No LaTeX toolchain is vendored here, and none was available where this draft was
written, so the PDF has **not** been built. The `.tex` and `.bib` are the
submission artifacts.

The ACL style files (`acl.sty`, `acl_natbib.bst`) are not vendored either, to
keep third-party licensing out of this repository. Get them from the official
ACL template repository, or open the `.tex` in Overleaf's ACL template, then:

```bash
pdflatex unigram_undersegments_chichewa_v0_3
bibtex   unigram_undersegments_chichewa_v0_3
pdflatex unigram_undersegments_chichewa_v0_3
pdflatex unigram_undersegments_chichewa_v0_3
```

Remove the `review` option from `\usepackage[review]{acl}` for a camera-ready
build.

## Verification — run this before editing any number

```bash
python3 scripts/publication/build_paper_v0_3_supplement.py   # derive statistics and examples
python3 scripts/publication/check_paper_v0_3.py              # verify every table
```

The checker parses the LaTeX tabulars and asserts them against
`publication_snapshot_v0_2.json` and `paper_v0_3_supplement.json`. It also
refuses dangling citations, uncited bibliography entries, a missing benchmark
SHA, and any reappearance of the superseded "untouched" wording for the LM test
split (D-0024).

**Do not hand-edit a number in the `.tex`.** It caught two real errors while
this draft was being written: deltas transcribed from a scratch computation on
rounded inputs, and a *p*-value computed with the wrong closed form. Change the
experiment or the frozen report, rebuild, and let the checker confirm.

Its bite is verified by mutation: changing an F1 digit, reintroducing the
superseded wording, adding a dangling citation, or altering the *p*-value each
make it fail.

## Status

Working draft. Author review required before submission. The paper reports a
negative result under locks fixed before implementation; see the decision log.
