# v0.4 submission readiness

Target: **AfricaNLP 2027**, co-located with EACL 2027, Athens.

## Build status

| | |
|---|---|
| Content pages counted toward the limit | **6** |
| Total pages including references | 8 |
| LaTeX errors | 0 |
| Undefined references or citations | 0 |
| Overfull boxes | 0 |
| Automated paper checks | **27 / 27** |

Rebuild and re-verify:

```bash
python3 scripts/evaluation/reconstruct_bpe_predictions_v0_1.py
python3 scripts/evaluation/boundary_availability_depth_v0_1.py
python3 scripts/publication/build_paper_v0_3_supplement.py
python3 scripts/publication/make_anonymous_submission.py
python3 scripts/publication/check_paper_v0_3.py docs/research/papers/v0_4/unigram_undersegments_chichewa_v0_4.tex
python3 scripts/publication/check_paper_v0_3.py docs/research/papers/v0_4/anonymous/unigram_undersegments_chichewa_v0_4_anon.tex
python3 scripts/publication/build_paper_v0_3_pdf.py
```

## Venue requirements

Verified from the ACL portal announcement dated 26 November 2026
("Second Call for Papers | 8th AfricaNLP Workshop at EACL 2027").

| Requirement | Value | Status |
|---|---|---|
| Submission deadline | **15 December 2026, Anywhere on Earth** | confirmed on the portal |
| ARR commitment deadline | 22 December 2026 | confirmed |
| Notification | 9 January 2027 | confirmed |
| Full paper length | 4–8 pages | **met (6 content pages)** |
| Archival / non-archival | both offered | **decision required** |
| Conference | EACL 2027, Athens, 9–14 March | confirmed |
| Contact | `africanlp-2027 [at] googlegroups.com` | — |

**Not confirmed, because the workshop's own site was a 41-character stub when
checked:** submission URL and system, anonymity policy, whether the ACL
template is mandatory, supplementary-material rules, and any responsible-research
requirement. These come from the full CFP, which was not reachable. **Email the
organisers before submitting.**

Scope fit is good but not exact. The announced scope is "multilingual and
multimodal NLP, speech technologies, datasets and benchmarks, evaluation,
responsible AI, and real-world applications", under the theme "From Research to
Real-World AfricaNLP Applications". Morphology and tokenization are not named.
This paper fits under **datasets and benchmarks** and **evaluation**.

## Anonymity

The anonymous copy is generated, not hand-maintained, and the generator fails
if anything identifying survives. Removed: author block, acknowledgments,
repository pointers, the distinctive "owner-approved history rewrite" phrasing,
and the **benchmark SHA-256** — which is searchable and resolves to a public
repository, so it is a de-anonymisation vector. The checker refuses an
anonymous copy that carries it.

## Research-integrity statement

- Registered results unchanged; success criteria untouched; λ\* not retuned.
- Morphology holdout and LM test split **not opened**.
- Two analyses are new, both **exploratory and post-hoc**, both labelled in the
  paper: the `n`-best depth curve and the reconstructed BPE strict row.
- The BPE row is reconstruction, not retrieval, and its controls are reported.
- Prior public exposure of protected test artifacts remains disclosed.
- AI-assisted research remains acknowledged.

## Checklist

- [x] Page limit met (6 content pages against 4–8)
- [x] Builds clean: 0 errors, 0 undefined references, 0 overfull boxes
- [x] All 27 automated checks pass on both the author and anonymous copies
- [x] Anonymous copy verified free of identifying material
- [x] Statistics independently recomputed from frozen artifacts
- [x] Withdrawn and unsupported claims removed (C1, C2, M1–M4)
- [x] Exploratory analyses labelled as such
- [x] Mandatory ACL Limitations section present
- [x] Ethics statement present
- [ ] **Author review of §2, the Discussion, and the Ethics statement**
- [ ] **Confirm submission URL, anonymity policy, template requirement**
- [ ] **Decide archival vs non-archival**
- [ ] Obtain `acl.sty` and `acl_natbib.bst` if rebuilding elsewhere

## Recommendation

Submit **non-archival**. It costs nothing, preserves the paper for a later
archival venue, and returns reviews by 9 January — in time to inform an ACL
2027 ARR submission (deadline 4 January 2027).
