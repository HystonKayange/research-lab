# Anonymous review copy — submission notes

`unigram_undersegments_chichewa_v0_3_anon.tex` is **generated**. Edit the source
one directory up and regenerate:

```bash
python3 scripts/publication/make_anonymous_submission.py
python3 scripts/publication/check_paper_v0_3.py \
  docs/research/papers/v0_3/anonymous/unigram_undersegments_chichewa_v0_3_anon.tex
```

The checker verifies the anonymous copy on the same terms as the source — all
21 checks — so anonymisation is confirmed to change presentation and not
numbers.

## What anonymisation removes

| Removed | Why |
|---|---|
| Author block | Replaced with `Anonymous Submission`. |
| Acknowledgments | Credits the annotator and the author. |
| Benchmark SHA-256 | **De-anonymisation vector.** The hash is searchable and resolves to a public repository. Withheld for review with a note; restore it in the camera-ready, where it is useful provenance. |
| "owner-approved history rewrite" | Generalised to "version-control history rewrite". The claim is unchanged; the phrasing was distinctive enough to search. |
| Repository pointer | Generalised to a code release "withheld during review and cited on acceptance". |

The checker enforces all of this: it fails if the hash reappears, if the
acknowledgments survive, or if any identifying term is present.

## Target: AfricaNLP 2027 @ EACL 2027

Verified from the ACL portal announcement dated 26 November 2026.

| | |
|---|---|
| **Deadline** | **15 December 2026, Anywhere on Earth** |
| ARR commitment | 22 December 2026 |
| Notification | 9 January 2027 |
| Full papers | 4–8 pages, archival **or** non-archival |
| Extended abstracts | up to 2 pages, non-archival |
| Conference | EACL 2027, Athens, 9–14 March 2027 |
| Contact | `africanlp-2027 [at] googlegroups.com` |

Fit is good but not exact. The announced scope is "multilingual and multimodal
NLP, speech technologies, datasets and benchmarks, evaluation, responsible AI,
and real-world applications", under the theme "From Research to Real-World
AfricaNLP Applications". Morphology and tokenization are not named. This paper
fits under **datasets and benchmarks** and **evaluation**: it contributes a
Chichewa boundary instrument and an evaluation study.

Consider **non-archival**: it preserves the paper for a later archival venue
while still getting reviews by 9 January, which can then feed an ACL 2027 ARR
submission (deadline 4 January 2027).

## Before submitting — unresolved items

- [x] **Page limit — confirmed.** The anonymous PDF is **6 pages**
      including references, inside the 4–8 limit. It builds with 0 LaTeX
      errors, 0 undefined references, and 0 overfull boxes. Rebuild with
      `scripts/publication/build_paper_v0_3_pdf.py`, which fails if any of
      those regress.
- [ ] **Cosmetic:** in the review build, line numbers overlap a few words near
      the two display equations in §4.2. This comes from `acl.sty` loading
      `lineno` with `mathlines`; it is not present in the preprint build.
      Legible, but worth a look before submitting.
- [ ] **Confirm the deadline and get the submission URL.** The workshop site
      (`africanlp.github.io/2027`) was a 41-character stub when checked; the
      dates above come from the ACL portal announcement, not the full CFP.
- [ ] **Confirm anonymity requirements and whether the ACL template is
      mandatory.** Neither is stated in the portal announcement.
- [ ] **Author review of §2 and the ethics statement**, which contain editorial
      judgments made on the author's behalf.
- [ ] Decide archival vs non-archival.
- [ ] Get `acl.sty` and `acl_natbib.bst`; they are not vendored here.

## Camera-ready, on acceptance

- [ ] Restore the author block and acknowledgments.
- [ ] Restore the benchmark SHA-256.
- [ ] Cite the code release.
- [ ] Drop the `review` option from `\usepackage[review]{acl}`.
