# OpenReview submission — exact field values

> **Used.** The paper was submitted on 2026-12-10 from the values below. What
> was actually sent, and what this repository does not record about the
> submission, is in `SUBMITTED.md`.

Venue facts below were read from the **live OpenReview API** on 2026-12-10,
not from the CFP text. They supersede the "not confirmed" items in
`BLOCKERS.md` §3.

## Venue

| Fact | Value | Source |
|---|---|---|
| Group | `eacl.org/EACL/2027/Workshop/AfricaNLP` | `api2.openreview.net/groups` |
| Submission page | <https://openreview.net/group?id=eacl.org/EACL/2027/Workshop/AfricaNLP> | same |
| Submissions opened | 2026-11-17 00:00 UTC — **open now** | invitation `cdate` |
| Due | **2026-12-16 12:00 UTC** = 2026-12-16 21:00 KST | invitation `duedate` |
| Hard expiry | 2026-12-16 12:30 UTC = 21:30 KST (30 min grace) | invitation `expdate` |

> **The announced extension to 17 December is not in the form.** Re-read on
> 2026-12-10: the Submission invitation still closes 2026-12-16 12:30 UTC. Until
> the chairs update it, the form shuts on the **16th** regardless of the
> announcement. Treat 16 Dec 21:00 KST as operative; re-read the invitation
> before relying on the extra day.
| Contact | `africanlp-2027@googlegroups.com` | group metadata |
| License (only option) | CC BY 4.0 | invitation |
| PDF size cap | 50 MB (ours: 247 KB) | invitation |

The `duedate` corresponds to 15 December 2026 23:59 **Anywhere on Earth**,
which is what the CFP states. The AoE wording and the UTC timestamp agree.

**Who can read the submission:** the workshop group and the listed authors
only. Author names are stored in a field reviewers cannot read, so anonymity
depends on the PDF. Submit the anonymous copy.

## The form has eight fields. That is all.

1. **title** — paste exactly:

```
Unigram Undersegments Chichewa: Candidate Availability Is Not Candidate Selection
```

2. **authors** — **one author: you.** The annotator-authorship question is
   closed; you are the annotator (D-0027), so there is no co-author to add and
   no second profile to wait on. Institution fields (name / domain / country)
   are optional — leaving them blank is fine, and the paper affiliation is a
   separate choice that only arises at camera-ready.

3. **keywords** — comma separated. Suggested:

```
tokenization, subword segmentation, morphology, Chichewa, Bantu languages, low-resource NLP, negative results, pre-registration
```

4. **abstract** — de-TeXed from the PDF (only change: `$n$-best` → `n-best`).
   2,132 characters, under the 5,000 cap. Paste exactly:

```
Agglutinative Bantu languages are often assumed to benefit from morphologically faithful tokenization, but the assumption is rarely tested against a frozen instrument and a pre-registered criterion. We evaluate SentencePiece BPE and Unigram against a conservative Chichewa morphology benchmark of 162 single-annotator development items, and test one pre-registered intervention. Unigram attains higher boundary F1 than BPE (0.5551 versus 0.4622 under the registered scorer; 0.5222 versus 0.4370 under a stricter one) while undersegmenting heavily: precision 0.80 against recall 0.45, with 292 gold boundaries missed. We then ask where those misses live, and find that the answer differs by level. Taken one at a time, no missed boundary is unreachable: 243 of 292 already appear among the 16 candidates the registered experiment stored, and every one of the remaining 49 appears by n-best 256, so their absence reflects how far the candidate list was enumerated. Taken together, the picture inverts. The complete gold boundary set is carried by a single candidate for only 22 of 162 items, enumerating to 512 gains one more, and that plateau of 23 is exactly the number of items whose gold pieces exist in the vocabulary at all. Placing a boundary and representing a morpheme are different achievements: the first is limited by enumeration depth, the second by the vocabulary, and a boundary metric does not separate them. A gold-selected oracle over the stored candidates reaches 0.7913 F1, but 31 of its paths introduce boundaries absent from gold, so a higher score can be bought with a linguistically unsupported cut. A train-only boundary-productivity reranker, StatBound V1, changes none of the 162 development segmentations at its registered weight and does not improve primary validation bits-per-character; the mean difference is smaller than the seed-to-seed standard deviation of either system. We report this as a negative result under locks fixed before implementation, and argue that candidate availability, candidate selection, and downstream objectives are three distinct problems that one F1 number cannot separate.
```

5. **pdf** — upload `C:\Users\CYAI\Downloads\AfricaNLP2027_submission.pdf`.
   SHA-256 begins `6cdf0472c905df26`; byte-identical to
   `docs/research/papers/v0_5/anonymous/unigram_undersegments_chichewa_v0_5_anon.pdf`.
   Final build, 2026-12-10, after D-0027 (annotator), D-0028 (related work) and
   D-0029 (final corrections). Every earlier build — `7d26cd6fa3f4dbc8`,
   `73e20405c8d62af9`, `0cf2b170fa74f512` — is superseded and must not be
   submitted. **8 content pages** of the 4--8 allowed.
   Do **not** upload `unigram_undersegments_chichewa_v0_5.pdf` — that is the
   named author copy.

6. **submission_type** — radio, three options, verbatim:
   - `Paper (4-8 pages), archival`
   - **`Paper (4-8 pages), non-archival`  ← SELECT THIS.** Owner's decision,
     2026-12-10 (D-0027).
   - `Extended abstract (up to 2 pages), non-archival`

   The paper is 7 content pages, so both full-paper options are in range.

7. **email_sharing** — single confirmation: author emails are shared with the
   Program Chairs.

8. **data_release** — single confirmation: accepted submissions and author
   names become public after the conference.

## Responsible NLP checklist — not collected here

The CFP says the checklist is required on OpenReview. The live venue has **only
the Submission invitation**; there is no checklist stage. Probed and absent:
`Responsible_NLP_Research`, `Responsible_NLP_Checklist`, `Checklist`. No
`ARR_Commitment` invitation is deployed either.

So there is nowhere to put it at submission time. `RESPONSIBLE_RESEARCH.md`
holds the drafted content for whenever it is asked for. The CFP's three-day
desk-rejection fix window covers this if the chairs expected it elsewhere.
