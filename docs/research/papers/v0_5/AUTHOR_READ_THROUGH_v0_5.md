# Author read-through — the thirteen judgments drafted on your behalf

**Purpose.** `BLOCKERS.md` §2 has been open since v0.4: §2 Related work, the
Discussion and the Ethics statement contain editorial judgments made for you by
an assistant. Reading 8 pages to find them is the reason it has stayed open.
Every such judgment is below, quoted from the submitted PDF, with what backs it
and what changes if you disagree.

**Deadline.** The OpenReview Submission invitation closes **2026-12-16 12:00 UTC**
(expiry 12:30). While it is open the PDF on the submission can normally be
replaced. After that, changes depend on the chairs or on a camera-ready stage.

**How to use this.** Each item is a yes/no. If an item is right, skip it. If one
is wrong, name its number and say what it should say instead; the rebuild and
the anonymity re-check take about ten minutes.

---

## Part 1 — What the paper says about other researchers

The misrepresentation risk sits here. These are characterisations of other
people's findings, and three of them are critical.

### 1. We state in print that another group's results were withdrawn (page 2)

> the translation results of Teklehaymanot et al. (2025) were withdrawn in
> Teklehaymanot et al. (2026), which states that whether morphology-aware
> tokenization improves translation for those languages remains open.

and, in the footnote:

> Every MoVoC number here is from the corrected version, which rescores on words
> held out from the morpheme resource constraining the tokenizer, reports values
> far below the published ones (boundary precision 0.24--0.56 against a published
> 0.74--0.88, which that version states on a percentage scale), and withdraws the
> translation table. We use neither the withdrawn extrinsic nor the superseded
> intrinsic results.

**The judgment.** To cite the corrected version (arXiv 2509.08812v2) in place of
the archival one, to say so explicitly, and to quote the size of the correction.
The softer option was to cite the original silently.

**What backs it.** Read from v2 itself, not from metadata: the corrected version
states the rescoring change, reports the lower figures in its Table 4, and
withdraws the translation results. Both versions are in the bibliography.

**If you disagree.** Dropping the footnote's numbers and keeping only "the
results were revised" is one step softer. Removing the correction entirely is
not available: the paper's downstream-evidence claim would then rest on withdrawn
numbers.

### 2. We disagree in print with a cited author's conclusion (page 3)

> Their unsupervised segmenter ran at an estimated 90--95% recall against 40--50%
> precision, and they conclude that recall should be weighted above precision for
> an unsupervised morphological model feeding a supervised classifier [...]
> Their asymmetry concerns *explicit segmentation*, though, and does not transfer
> unchanged to language modelling: a subword model can learn the distribution of
> a fused multi-morpheme token without ever decomposing it, so a missed boundary
> withholds the explicit unit rather than the information, at the cost of the
> parameter sharing a shared morpheme would permit across words.

**The judgment.** Munro & Manning (2010) identify low recall as the direction
that cannot be undone downstream. Unigram's profile on your instrument is exactly
that direction — precision 0.80, recall 0.45. Rather than concede the implication
or omit the paper, the text scopes their claim to explicit segmentation and
argues the inference does not carry to language modelling.

**What backs it.** Their figures and their conclusion are read from the paper
(N10-1075); the scoping to a supervised classifier is their own framing. The
qualification about fused tokens is our argument, not theirs, and is written as
such.

**If you disagree.** This is the one item where a reviewer could reasonably push
back on *us*. Two alternatives: state their asymmetry and leave it unqualified
(costs us the defence), or cut the paragraph (costs the only prior computational
Chichewa citation).

### 3. A negative coverage claim about a paper that does not list its languages (page 2)

> Neither examines a Bantu language, and neither asks whether a missed boundary
> was reachable

**The judgment.** Haslett & Cai (2025) cover 41 languages but never enumerate
them. "Neither covers Bantu" was not verifiable, so the claim was narrowed to
what the text supports.

**What backs it.** No Bantu language name appears anywhere in their text;
Afrikaans is the only African language they discuss, and they classify it as
Germanic. That supports "neither examines" and not a claim about their full list.

**If you disagree.** It can be weakened to "neither reports a Bantu language",
which claims only what is printed in their paper.

### 4. Another group's metric used as support for our framing (page 2)

> The alignment metric of Stephen & Libovický (2026), motivated by the
> inconsistency of gold segmentation across languages, tracks boundary *recall*
> closely -- mean Spearman 0.86 over ten languages -- while correlating weakly or
> negatively with *precision*.

**The judgment.** Their result is read as independent evidence that a boundary
metric's components behave differently — which is the premise of your
availability/selection split.

**What backs it.** The 0.86 figure and the precision correlations are from their
tables. Separately verified, and material to your novelty claim: their paper
contains no n-best, lattice, enumeration-depth or joint-representability
analysis, so it does not pre-empt your contribution.

**If you disagree.** Nothing structural depends on the sentence; it can be cut.

### 5. We deny that the linguistic authorities endorse your policy (page 3)

> Neither work addresses subword tokenization and neither endorses the Level B
> policy: they are sources for the morphological facts the rubric relies on,
> while its granularity choices and the 11 adjudicated exceptions are the
> author's.

**The judgment.** Mchombo (2004) and Msaka & Biberauer (2024) are cited for
morphological facts only. The sentence exists so that no reviewer can read the
citations as independent validation of Level B — and it places the rubric's
choices on you by name.

**What backs it.** Neither work concerns tokenization. The attribution split
(verb stem and extensions to Mchombo, noun class and nominalisation to Msaka)
was corrected in an earlier pass after Mchombo was found not to treat noun class
in a dedicated chapter.

**If you disagree.** The disclaimer protects you more than it costs you; I would
keep it. It can be shortened but not safely removed.

---

## Part 2 — What the paper says about you and your own process

The integrity risk sits here. Only you can confirm these are accurate and
complete.

### 6. The AI-assistance declaration — confirm it is complete (page 9)

> **AI assistance.** Declared in this section so that it is visible under
> anonymous review. Computational assistants supported literature search,
> analysis and verification code, and manuscript drafting and editing, under the
> author's direction. Two archived AI-assisted linguistic reviews informed the
> granularity of the annotation policy before it was frozen. No assistant
> produced a benchmark label, none is counted as a second annotator, no model is
> listed as an author, and the author is responsible for every claim.

**The judgment.** Four uses are declared, in that order, plus four explicit
negatives. The CFP requires declaring AI assistance and its uses. Until this
pass the declaration sat in the Acknowledgments, which the anonymiser strips —
so no anonymous build before 2026-12-10 declared anything.

**What backs it.** The repository's own record: D-0025 for the two archived
linguistic reviews, and the assistant-authored commits for code and drafting.

**This is the item to read most carefully.** An incomplete declaration is an
integrity problem in a way that a debatable characterisation of a cited paper is
not. If an assistant did anything not in that list, it belongs there.

### 7. Non-independence of instrument and labels (pages 4 and 8)

> This is a *single-annotator development instrument*, and the annotator is the
> author -- a native Chichewa speaker -- who supplied the original labels and
> resolved the 11 adjudicated exceptions. There is therefore no independence
> between the party that designed the instrument and the party that labelled it.
> [...] the record does not establish an independent reannotation of all 133
> policy revisions.

and in the Limitations:

> The instrument has **one annotator, who is the author** [...] because the
> annotator designed the instrument the labels carry no independence from the
> analysis they support [...] a second, independent annotator is the single most
> valuable addition this benchmark could receive.

**The judgment.** Your answer — that you are the annotator — closed an ethics
question and opened a methodological one. The paper states the weakness in the
body, not only in the Limitations, where a reviewer will certainly see it.

**What backs it.** Your statement, recorded in D-0027, and the repository's
absence of any agreement estimate.

**If you disagree.** The facts are not negotiable; their prominence is. Keeping
§3's sentence and shortening the Limitations entry is possible. I would not
reduce it: volunteered weaknesses read very differently from discovered ones.

### 8. "No compensation or consent question arises" (page 8)

> The annotation was performed by the author, a native speaker, so no
> third-party annotator labour was engaged and no compensation or consent
> question arises; the project does not present computational assistance as a
> second human annotator.

**The judgment.** A direct consequence of item 7. It is the right claim if and
only if nobody else contributed labels at any stage.

**If anyone else ever labelled an item**, even informally, this sentence is
wrong and must change before the deadline.

---

## Part 3 — Claims the paper makes to the field

### 9. Three normative recommendations (page 7)

> First, **an aggregate boundary F1 conflates two failures with different
> remedies**. [...] Second, **enumeration depth is inexpensive to report and is
> easily mistaken for a vocabulary limit**. [...] Third, **morphological
> faithfulness and efficient language modelling should not be assumed to be one
> objective**. Our intervention was inert on the instrument and indistinguishable
> from noise downstream, so it contributes no evidence that the two co-vary --
> which is itself a reason to stop treating them as interchangeable.

**The judgment.** The Discussion tells the field how to report tokenizer
evaluations. The third point is the strongest: it turns your null result into an
argument. The clause "it contributes no evidence that the two co-vary" is there
so the argument does not overclaim.

**If you disagree.** These are the paper's take-home claims. If the third reads
as stronger than your evidence supports, it is the one to soften.

### 10. The scope disclaimer (page 7)

> We draw these from one conservative instrument for one language, annotated by
> one speaker. They are claims about how to report tokenizer evaluations, not
> about Bantu or African languages in general, and nothing here licenses
> extrapolation beyond Chichewa.

**The judgment.** A deliberate narrowing. At an Africa-focused venue a reviewer
may read it either as commendable restraint or as underselling the work.

---

## Part 4 — What the paper deliberately gives up

Both of these cost you rhetorical ground on purpose. Confirm you want them.

### 11. We refuse a framing that would have helped (page 2)

> Our experiment is *not* a further instance of that dissociation, and we do not
> report it as one. Those studies changed segmentation and then measured the
> downstream effect; our intervention left all 162 development segmentations
> unchanged at its registered weight, so the antecedent never obtained.

**The judgment.** The literature's "better segmentation, worse downstream"
dissociation would have made your null result look like a contribution to a
known pattern. It is not one: StatBound changed no development segmentation, so
the antecedent never held. Claiming the pattern would have been false.

### 12. We renounce novelty on every component (page 3)

> We claim no tokenizer, metric or algorithm, and no priority for any component.

**The judgment.** The contribution is the three-way separation — reachability,
depth, exact joint representability — not any part of it. Log-linear reranking is
explicitly disclaimed as novel. No first-ever claim appears anywhere in the
paper.

### 13. Already in print, worth re-confirming: the exposure disclosure (page 8)

> protected test artifacts were previously present in public version control and
> were removed in an owner-approved history rewrite; caches may retain copies,
> and the source texts are public. "Locked" names a procedural evaluation
> restriction, not a confidentiality guarantee.

**The judgment.** This predates the current pass and was approved earlier, but it
is the most candid sentence in the paper and a reviewer will read it. It is
disclosed because the repository's rule is that a lock event is disclosed on the
same terms whoever caused it.

---

## If you want a change

Name the item number and what it should say. The mechanics are: edit the source,
rebuild both copies, re-run the 31 paper checks and the 9 anonymity probes,
confirm the page count stays within 4--8 — the slack is currently zero, at 8
pages — and replace the PDF on the OpenReview submission before
**2026-12-16 12:00 UTC**.

If every item is right, `BLOCKERS.md` §2 can be closed and the record is
complete.
