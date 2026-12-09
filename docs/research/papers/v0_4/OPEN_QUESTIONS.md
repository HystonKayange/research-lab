# Open questions requiring the author's decision

Nothing below is blocked on further analysis. Each needs a judgment that is not
mine to make.

## 1. Scientific framing

**1a. Is the withdrawn vocabulary claim fully retracted, or noted as corrected?**
v0.4 simply states the corrected finding. An alternative is an explicit note
that an earlier draft claimed a vocabulary limitation and that wider search
refuted it. Since v0.3 was never submitted or circulated, I did not add one —
but the project's disclosure culture would support it.

**1b. Should the n-best depth result be pre-registered as a confirmatory test?**
It is currently exploratory. Making it confirmatory would require a separate
pre-registration and a fresh evaluation, which is a new experiment under
D-0016's "no V2" constraint. Not started.

**1c. How far should the oracle conclusion be narrowed?**
v0.4 says unconstrained distillation is not a remedy, evidenced by the 31
introducing paths. It does not claim that *no* constrained use of oracle
signal could work. If you want the stronger claim, it needs evidence we do not
have.

## 2. Evidence that could be strengthened but was not

**2a. Only 5 of 14 references were verified against authoritative sources.**
Verified: Msaka & Biberauer 2024, MorphBPE, MoVoC, Hudspeth et al., Richburg et
al. The other nine are long-established works I judged low-risk and did **not**
individually re-verify. If you want full coverage, say so.

**2b. BPE per-item paths are reconstructed, not archived.**
The controls are strong (162/162 Unigram reproduction; F1 and recall to 16
d.p.). Archiving the reconstructed per-item predictions as a frozen artifact
would make future audits cheaper. Not done, because it adds a new artifact to a
frozen tree.

**2c. No inter-annotator agreement exists and none was manufactured.**
The single-annotator limitation is stated plainly. Obtaining a second annotator
is the single highest-value improvement available to this project, and it is
outside what I can do.

## 3. Venue and process

**3a. Archival or non-archival?** Recommended: non-archival.

**3b. The full AfricaNLP CFP was never reachable.** Submission URL, anonymity
policy, template requirement and supplementary-material rules are unconfirmed.
Email the organisers.

**3c. Should the repository be cited in the camera-ready?** The anonymous copy
promises a code release on acceptance. That commits you to publishing it under
a citable identifier.

## 4. Repository hygiene, unrelated to the paper

**4a.** The `morphology_evaluator_audit_v0_1` console line still says "LM test
untouched" in its runner-scope sense; D-0024 qualified the global claim but the
stored report retains the older phrasing.

**4b.** Decision-log entries for this round of work (the BPE reconstruction and
the depth diagnostic) have **not** been drafted. Both are new analyses touching
published claims and arguably need a D-entry with your approval status.
