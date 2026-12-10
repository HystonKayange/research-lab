# Remaining blockers requiring your approval

**Status 2026-12-10: the paper has been submitted.** See `SUBMITTED.md` for the
artifact that was sent, its hash and its as-submitted verification. Three of the
four original blockers are closed; only §2 below remains — your read-through of
the sections drafted on your behalf. That read-through is not moot: while the
OpenReview Submission invitation is open (still `expdate` 2026-12-16 12:30 UTC
as re-read on 2026-12-10), an author can normally replace the PDF on the
submission, so disagreement with the drafted wording can still be corrected.

## 1. Annotator authorship — RESOLVED 2026-12-10

The owner states that they are the annotator. No third-party authorship offer,
compensation, or consent question arises.

The manuscript's third-person wording was corrected in consequence: §3, the
Limitations, the Ethics statement and the Acknowledgments now state that the
annotator is the author, and that the instrument's designer and its labeller
are the same person. See D-0027. The ethics question is closed; the
methodological limitation that replaces it is disclosed in the paper.

## 2. Author review of three sections — STILL OPEN after submission

**§2 Related work**, the **Discussion**, and the **Ethics statement** contain
editorial judgments made on your behalf — in particular how other researchers'
findings are characterised. §2 changed materially across v0.4 and v0.5, and all
three sections changed again in the final corrections pass (D-0029), the Ethics
statement most of all: it now carries the AI-assistance declaration.

**The read-through is prepared.** `AUTHOR_READ_THROUGH_v0_5.md` lists all
thirteen judgments drafted on your behalf, quoted from the submitted PDF with
the page, the evidence behind each and what changes if you disagree. Reading it
is the whole of this blocker.

## 3. Venue facts — CONFIRMED 2026-12-10, no longer a blocker

Read from the live OpenReview API, not the CFP text. Full detail and
copy-paste field values in `OPENREVIEW_SUBMISSION_FIELDS.md`.

- Submission page: `openreview.net/group?id=eacl.org/EACL/2027/Workshop/AfricaNLP`
- Submissions **opened** 2026-11-17; due **2026-12-16 12:00 UTC**
  (= 2026-12-16 21:00 KST), hard expiry 30 minutes later. This is the
  15 December AoE deadline expressed in UTC.
- The form collects eight fields and nothing else. There is no Responsible NLP
  checklist stage and no ARR commitment invitation deployed.
- Submissions are readable by the workshop group and the authors only; the
  author field is hidden from reviewers, so anonymity rests on the PDF.
- `submission_type` is a radio with exactly three options, including
  `Paper (4-8 pages), non-archival`.
- Only licence offered: CC BY 4.0.

Still unverified because no public source states it: whether the ACL template
is mandatory and the supplementary-material rules. Neither affects this
submission — we use the official ACL style files and submit no supplement.

## 4. Archival or non-archival — DECIDED 2026-12-10

**Non-archival.** Owner's decision. Select
`Paper (4-8 pages), non-archival` on the OpenReview form. Keeps the work
eligible for an archival venue, still returns reviews by 9 January, and those
can inform an ACL 2027 ARR submission. See D-0027.

---

## Not blocking, but open

- **Decision-log entries are undrafted** for the BPE reconstruction, the depth
  diagnostic and the joint-realizability diagnostic. All three touch published
  claims and arguably need D-entries with your approval status.
- ~~**9 of 14 references remain unverified** against authoritative sources.~~
  **Superseded 2026-12-10.** The bibliography is now 18 entries and every one was
  verified against the original publication, as were all fifteen claim
  attributions (D-0028, D-0029). Two verification limitations remain and are
  recorded in `REFERENCE_AUDIT_v0_5.md`: Richburg et al. has no PDF anywhere, and
  Mchombo is a print monograph corroborated rather than read.
- **No inter-annotator agreement exists** and none was manufactured. A second
  annotator remains the single highest-value improvement available to this
  project.
