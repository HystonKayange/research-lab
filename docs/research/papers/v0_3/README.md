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

```bash
python3 scripts/publication/build_paper_v0_3_pdf.py --style-dir <dir-with-acl.sty>
```

Builds both versions in a temporary directory, so no `.aux`/`.log`/`.bbl`
by-products land in the repository, and **fails** on any LaTeX error, undefined
reference or citation, overfull horizontal box, or a page count over the limit
(`--max-pages`, default 8).

Current state, both clean — 0 errors, 0 undefined references, 0 overfull boxes:

| Version | Mode | Pages |
|---|---|---|
| `unigram_undersegments_chichewa_v0_3.pdf` | `preprint` — named authors, no line numbers | 7 |
| `anonymous/..._anon.pdf` | `review` — anonymised, line-numbered | 6 |

The ACL style files (`acl.sty`, `acl_natbib.bst`) are **not vendored**, to keep
third-party licensing out of this repository. Fetch them from
`acl-org/acl-style-files` into `~/.cache/acl-style-files` or pass `--style-dir`.
Overleaf's ACL template also builds the `.tex` as-is.

### Known cosmetic issue in the review copy

In the anonymous (`review`) build, line numbers near the two display equations
in §4.2 are typeset inside the text column and overlap a few words. This comes
from `acl.sty` itself, which loads `lineno` with the `mathlines` option; it is
not caused by anything in this paper, and it does not occur in the `preprint`
build, which has no line numbers. The text remains legible. Removing
`mathlines` would require editing the official style file, which is not done
here.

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
