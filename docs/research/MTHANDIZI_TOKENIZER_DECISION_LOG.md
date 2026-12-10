# Mthandizi tokenizer — decision log

Every material research decision is recorded here.  
**Do not silently change decisions.** If a decision is revised, add a new dated entry that references the old one and state whether the registered evaluation protocol changes.

| Field | Meaning |
|-------|---------|
| date | UTC date |
| evidence considered | What was looked at |
| decision | What was chosen |
| rejected alternatives | What was not chosen |
| unresolved questions | Open issues |
| approval status | draft / proposed / approved / superseded |
| changes_registered_eval_protocol | yes / no |

---

## D-0001 — Open research design without implementation

- **date:** 2026-08-06
- **evidence considered:**
  - LM baselines v0.1 r2 validation: Unigram-8000 provisional leader in all four groups; test not evaluated
  - Tokenizer baselines v0.1 fertility/coverage on validation
  - Automatic disagreement audit on train+validation word samples
- **decision:**
  - Treat Unigram-8000 as primary LM baseline to beat
  - Defer MthandiziTokenizer implementation until Phase A–B review and pre-registration approval
  - Keep LM test and morphology holdout locked
- **rejected alternatives:**
  - Implement hybrid tokenizer immediately from linguistic intuition
  - Use LM test metrics for design
  - Claim morphological superiority of Unigram from BPC alone
- **unresolved questions:**
  - What fraction of BPE/Unigram disagreements are genuinely morphological?
  - Which design family (Phase C) is justified after annotation?
- **approval status:** proposed
- **changes_registered_eval_protocol:** no (protocol defined in parallel; not yet frozen)

---

## D-0002 — Morphology benchmark structure

- **date:** 2026-08-06
- **evidence considered:** need for human labels without overfitting method design
- **decision:**
  - Development annotation set ~160–240 items, train-primary, multi-label candidate strata
  - Locked holdout ~80 items, validation-derived unseen/low-frequency preference, sealed payload
  - Release only via `release_morphology_holdout.py` with dual method-freeze flags
- **rejected alternatives:**
  - Single pooled annotation set used for both design and final morphology metrics
  - Auto-generated gold morpheme labels
- **unresolved questions:**
  - Annotator recruitment and IAA targets
  - Exact phenomenon tag inventory for human_phenomenon_tags
- **approval status:** proposed
- **changes_registered_eval_protocol:** yes (introduces locked morphology holdout metrics)

---

## D-0003 — Success criteria remain unapproved until human sign-off

- **date:** 2026-08-06
- **evidence considered:** risk of post-hoc threshold fishing
- **decision:**
  - Document candidate success thresholds in config and blueprint as `proposed_pending_human_approval`
  - Forbidden: choosing thresholds after observing proposed-method results
- **rejected alternatives:**
  - Silent adoption of arbitrary BPC deltas without review
- **unresolved questions:**
  - Exact fertility regression cap (candidate 10%)
  - Exact source-specific BPC regression cap (candidate 0.02)
- **approval status:** draft (requires human approval)
- **changes_registered_eval_protocol:** yes (when approved)

---

## D-0004 — Language scope

- **date:** 2026-08-06
- **evidence considered:** single-language corpus; no second Bantu corpus prepared
- **decision:**
  - Chichewa is the only case study for v0.1 claims
  - Design machinery should separate language-independent code from Chichewa config for later replication
  - Do not claim Bantu-general results
- **rejected alternatives:**
  - Marketing the method as Bantu-general without multi-language evidence
- **unresolved questions:**
  - Which second language for a later replication study?
- **approval status:** proposed
- **changes_registered_eval_protocol:** no

---

## D-0005 — Freeze proposed success criteria (pending human approval)

- **date:** 2026-08-06
- **evidence considered:**
  - LM baselines v0.1 r2 validation hierarchy
  - Need to prevent post-hoc threshold fishing
  - Annotation workflow readiness (pilot 40 + dual annotators)
- **decision:**
  - Register primary comparison as parameter_matched × fixed_characters (30 epochs), seeds 42/1337/2026, metric validation BPC, baseline Unigram-8000
  - Record SC1–SC9 numerical candidates as `proposed_pending_human_approval` in `docs/research/MTHANDIZI_TOKENIZER_SUCCESS_CRITERIA_v0_1.md` and matching JSON config
  - Do not auto-approve thresholds
- **rejected alternatives:**
  - Approving thresholds automatically in software
  - Making architecture_matched the sole primary comparison without human sign-off
- **unresolved questions:**
  - Exact absolute values for SC3/SC4/SC5 after stakeholder review
- **approval status:** proposed (criteria text frozen as proposal; numeric approval still pending)
- **changes_registered_eval_protocol:** yes

---

## D-0006 — Annotation pilot and dual-annotator workflow

- **date:** 2026-08-06
- **evidence considered:** 200-item development set; need IAA before full annotation
- **decision:**
  - Create deterministic 40-item pilot stratified across disagreement, length, rarity, prefixes/suffixes, noun/verb-like patterns, ŵ, mixed language, uncertain automatic candidates
  - Require independent annotator_a and annotator_b worksheets
  - Measure exact segmentation agreement, boundary F1, tag Jaccard, uncertainty agreement, adjudication rate; do not default to Cohen’s kappa without justification
- **rejected alternatives:**
  - Single-annotator gold
  - Auto-filling human labels from BPE/Unigram
  - Using locked holdout in the pilot
- **unresolved questions:**
  - Annotator recruitment; target IAA levels for proceeding to full 200
- **approval status:** proposed
- **changes_registered_eval_protocol:** no

---

## D-0007 — Single native annotator for development benchmark (this phase)

- **date:** 2026-08-06
- **evidence considered:**
  - Completed 40-item pilot with annotator_a (native Chichewa)
  - No second human annotator available this phase
  - AI/Claude co-pilot labels must not become gold
- **decision:**
  - Development benchmark uses **one** native annotator: `annotator_id=annotator_a`
  - Do **not** require dual human annotation or human–human IAA this phase
  - Preserve Claude/AI pilot material as **exploratory only**; exclude from final development gold
  - Prepare remaining **160** items for Annotator A; merge to full **200** when complete
  - Quality control via **delayed self-review** of 25 blinded items (self-consistency), not second annotator
  - Morphology holdout remains locked; multi-annotator validation is future work
- **rejected alternatives:**
  - Treating Claude annotations as gold
  - Requiring Annotator B for this phase
  - Releasing morphology holdout for development labeling
- **unresolved questions:**
  - Self-consistency thresholds for accepting full 200 after re-review
  - Timeline for multi-annotator upgrade
- **approval status:** proposed
- **changes_registered_eval_protocol:** yes (annotator design for morphology metrics)

---

## D-0008 — Freeze success criteria before MthandiziTokenizer implementation

- **date:** 2026-08-11
- **evidence considered:**
  - LM baselines v0.1: Unigram-8000 strongest validation LM baseline under the registered matrix
  - Morphology development preparation complete: canonical 200; active **195**; excluded **5**; reconstruction failures 0 on active set
  - Single native annotator (`annotator_a`); self-consistency planned (not human–human IAA)
  - Prior draft criteria (`D-0003`, `D-0005`) were `proposed_pending_human_approval` with risk of post-hoc threshold fishing
  - Active gold path: `data/research/morphology_benchmark_v0.1/development/annotations/annotator_a_active_195_v0_1.jsonl`
- **decision:**
  - **Freeze** success criteria SC1–SC9 as `frozen_pre_implementation` **before** method selection, MthandiziTokenizer implementation, training, or hyperparameter search
  - Authoritative documents:
    - `docs/research/MTHANDIZI_TOKENIZER_SUCCESS_CRITERIA_v0_1.md`
    - `configs/tokenizers/mthandizi_success_criteria_v0_1.json`
  - **SC1 (primary):** parameter_matched × fixed_characters; metric validation BPC; baseline Unigram-8000; 3 seeds (42, 1337, 2026); pass = lower mean BPC **and** ≥2/3 seeds improve; no LM test for selection
  - **SC2:** architecture_matched × fixed_characters — secondary robustness only (does not replace SC1)
  - **SC3:** fixed-updates tracks — diagnostic only
  - **SC4:** morphology on **active 195**; boundary F1 ≥ strongest of {BPE-8000, Unigram-8000} **+ 0.03** absolute; labeled DEVELOPMENT-set evidence; holdout not used
  - **SC5:** tokens-per-character ≤ **+10%** relative vs Unigram-8000 (or pre-logged justified exception if SC1 improves enough); do not retune the 10% after results
  - **SC6:** no Bible/Wikipedia source regression > **0.02** BPC vs Unigram under primary condition
  - **SC7:** multi-mechanism designs require ablations after method selection (do not invent ablations early)
  - **SC8:** morphology holdout remains locked until algorithm + hyperparameters frozen; one confirmatory unlock with decision-log entry
  - **SC9:** LM test untouched until design, HPs, ablations, and development conclusions are complete; one final test pass; no method selection on test
  - Outcome labels frozen: **STRONG SUCCESS** / **PARTIAL RESULT** / **NEGATIVE RESULT**; negative results must be reported without criteria revision
  - Supersedes the “pending human approval” status of draft thresholds in **D-0003** and **D-0005** for protocol freezes (those entries remain historical)
- **rejected alternatives:**
  - Implementing or training MthandiziTokenizer before criteria freeze
  - Using morphology holdout or LM test during development/selection
  - Making architecture_matched or fixed-updates the primary success gate
  - Treating character tokenization as an equivalent morphology baseline for SC4 pass/fail
  - Silent post-hoc threshold changes after seeing proposed-method results
  - Including the 5 excluded items in morphology scores
- **unresolved questions:**
  - Which design family (Phase C) will be selected under these frozen criteria
  - Exact ablation list (depends on selected method; SC7 forbids inventing it early)
  - Self-consistency pass-2 timing relative to method work (does not alter SC1–SC9)
- **approval status:** **approved / frozen_pre_implementation**
- **changes_registered_eval_protocol:** **yes** (evaluation success protocol frozen pre-implementation)

---

## D-0009 — Prior-art review and Prototype V1 method selection (pre-implementation)

- **date:** 2026-08-11
- **evidence considered:**
  - Verified ACL primary sources (must-include 8 + additional 3): MorphBPE (Asgari et al. 2026), Latin morph-guided tokenization (Hudspeth et al. 2026), MoVoC (Teklehaymanot et al. 2025), Saleva & Lignos 2021, Richburg et al. 2020 (Swahili), Kudo 2018, Mager et al. 2022, Lundin et al. 2026 (token tax), Bostrom & Durrett 2020, Meyer & Buys 2022 (Nguni SSLM), García et al. 2025
  - Frozen success criteria SC1–SC9 (D-0008)
  - Active morph development set n=195; no large Chichewa analyzer
- **decision:**
  - Record prior-art review in `docs/research/MTHANDIZI_TOKENIZER_PRIOR_ART_v0_1.md` and matrix `data/reports/mthandizi_tokenizer_prior_art_matrix_v0_1.json`
  - Reject morphology-constrained BPE as flagship (**MorphBPE overlap**; Candidate 3 HIGH novelty risk)
  - Reject pure stochastic segmentation, pure char fallback, and supervised 195-gold vocab injection for V1
  - Shortlist: (S1) StatBound-Unigram; (S2) unsupervised pre-seg + Unigram control; (S3) plain Unigram baseline
  - **Select Prototype V1 = StatBound-Unigram** (statistical boundary/affix discovery + boundary-biased Unigram + character residual) — design only
  - Novelty claim status: **provisional** (composition under Unigram + weak stats + fixed Chichewa protocol; not a new primitive)
  - Do **not** implement or train until a later implementation phase
- **rejected alternatives:**
  - MorphBPE-style constrained BPE as primary method claim
  - MoVoC-style supervised morph vocabulary requiring large labeled morph data
  - Joint segmental LM (Meyer & Buys) as drop-in V1 under current fixed-tokenizer protocol
  - Claiming novelty solely from “first for Chichewa”
- **unresolved questions:**
  - Exact statistical boundary estimator and soft-bias formulation at implementation time
  - Whether S1 can clear SC1 and SC4 jointly (PARTIAL outcome remains likely a priori)
- **approval status:** proposed (method selected for V1; implementation not started)
- **changes_registered_eval_protocol:** no (criteria unchanged; method choice recorded)

---

## D-0010 — Freeze StatBound-Unigram V1 executable algorithm (pre-scientific evaluation)

- **date:** 2026-08-11
- **evidence considered:**
  - Method selection D-0009 (StatBound-Unigram Prototype V1)
  - Existing Unigram-8000 baseline artifacts and SentencePiece 0.2.0 API (n-best + piece scores)
  - Leakage rules: train-only boundary learning; no morph gold; holdout/test locked
- **decision:**
  - Freeze executable V1 in `docs/research/MTHANDIZI_TOKENIZER_V1_SPEC.md` and `configs/tokenizers/statbound_unigram_v1.json`
  - Foundation: frozen SentencePiece Unigram-8000 model (no MorphBPE; no vocab expansion)
  - Boundary discovery: train-only statistical prefix/suffix productivity + branching scores; length-1 affix downweight; gates \(S_{\min}=5\), \(P_{\min}=3\), \(L_{\max}=6\)
  - Re-ranking: \(\mathrm{score}=\mathrm{unigram\_score}+\lambda\cdot\mathrm{compat}\) over n-best (\(N=16\)); deterministic tie-break
  - Hyperparameter search space frozen: \(\lambda \in \{0.0, 0.25, 0.5, 1.0, 2.0\}\) with mandatory \(\lambda=0\) Unigram equivalence control
  - Implement tokenizer + unit/sanity tests only; **no** SC1–SC4 scientific eval in this step
- **rejected alternatives:**
  - Hard pre-segmentation before Unigram
  - Morphology-constrained BPE
  - Learning boundaries from morphology development labels or validation text
  - Expanding \(\lambda\) grid after seeing Mthandizi results
  - Enlarging vocabulary beyond base 8000
- **unresolved questions:**
  - Which \(\lambda\) will pass SC1/SC4 after scientific evaluation (not answered here)
- **approval status:** frozen_pre_evaluation
- **changes_registered_eval_protocol:** no (SC1–SC9 unchanged; V1 algorithm frozen)

---

## D-0011 — Freeze StatBound-Unigram V1 scientific evaluation & λ-selection protocol (pre-results)

- **date:** 2026-08-11
- **evidence considered:**
  - Frozen success criteria SC1–SC9 (D-0008)
  - Frozen StatBound-Unigram V1 algorithm + implementation (D-0010); λ=0 equivalence tests pass
  - Existing LM baseline matrix seeds/config (`configs/models/lm_baselines_v0_1_final_matrix.json`)
  - Active morphology development file exists (n=195) but self-review gate not yet completed
  - Reproducibility snapshot hashes of train/val corpora, Unigram-8000 model, V1 config, boundary_stats, specs
- **decision:**
  - Freeze evaluation protocol in `docs/research/MTHANDIZI_TOKENIZER_EVALUATION_PROTOCOL_v0_1.md` and `configs/tokenizers/statbound_unigram_v1_eval_protocol.json`
  - λ candidates remain `{0.0, 0.25, 0.5, 1.0, 2.0}`; λ=0 is mandatory control and **cannot** be selected as the proposed method
  - Select nonzero λ* **without LM BPC**: efficiency gate `tpc ≤ 1.10 × Unigram` → max development boundary F1 → lower tpc → smaller λ
  - If no nonzero λ passes efficiency: record SC5 failed; still pick max development F1 for diagnostics; **do not** retune 1.10
  - Development morph F1 is **tuning evidence only**; confirmatory morph = holdout (Phase I)
  - Scientific morph eval / λ selection blocked until delayed self-review 25 completes and final morph dev file is frozen
  - LM matrix trains **only** selected nonzero λ* after λ* freeze (no multi-λ BPC shopping)
  - Phase order A→J frozen (self-review → morph freeze → morph/efficiency → λ* → tok freeze → LM → analysis → conclusions → holdout once → LM test once)
  - **No scientific results computed in this decision**
- **rejected alternatives:**
  - Choosing λ by validation BPC
  - Training all λ LMs then picking the best BPC
  - Using morphology holdout or LM test for λ selection
  - Expanding λ grid after seeing StatBound results
  - Treating development morph F1 as confirmatory SC4
  - Starting Phase C before self-review
- **unresolved questions:**
  - Final post–self-review morphology development path, n, and hash (set in Phase B)
  - Which λ* will be selected (unknown until Phase D)
- **approval status:** frozen_pre_results
- **changes_registered_eval_protocol:** **yes** (selection and phase order for V1 scientific evaluation frozen pre-results)

---

## D-0012 — Freeze Chichewa Level-B morphology development benchmark v0.2 after native-speaker adjudication

- **date:** 2026-08-14
- **evidence considered:**
  - Frozen Level-B policy v0.1 and policy application v0.1
  - Native-speaker adjudication of all 11 previously unresolved HUMAN_REVIEW cases
  - Source-grounded Level-B re-audit of the active 195-item development set
- **decision:**
  - Version the policy clarification as `docs/research/CHICHEWA_LEVEL_B_ADJUDICATION_POLICY_v0_2.md`
  - Freeze the native-speaker adjudicated Chichewa morphology development benchmark v0.2 with 162 active items and 33 excluded items
  - Record the completed human exceptions and hashes in the v0.2 freeze manifest
  - Preserve exact agreement 0.52 and boundary F1 0.841 as historical measurements of the original underspecified annotation protocol
  - Keep the morphology holdout locked/untouched, keep the LM test locked/untouched, and leave Phase C not started
- **rejected alternatives:**
  - Reinterpreting historical self-review measurements after adjudication
  - Using tokenizer outputs, tokenizer metrics, LM results, or holdout behavior to resolve morphology
  - Creating benchmark gold changes beyond this adjudicated development benchmark
- **unresolved questions:**
  - None among the 11 HUMAN_REVIEW cases; future scientific evaluation remains outside this decision
- **approval status:** frozen_pre_evaluation
- **changes_registered_eval_protocol:** no (the morphology instrument was frozen before Phase C; no tokenizer evaluation was accessed)

---

## D-0013 — Freeze Phase-C negative morphology result and StatBound V1 λ*=0.25 before Phase F

- **date:** 2026-08-14
- **evidence considered:**
  - Frozen Phase-C results in `data/reports/phase_c_morphology_v0_2_results.json`
  - Frozen λ-selection record in `data/reports/phase_c_lambda_selection_v0_2.json`
  - Post-Phase-C failure diagnostic in `data/reports/phase_c_statbound_failure_diagnostic_v0_1.json`
  - Frozen Level-B development benchmark v0.2 and its SHA-256 provenance
- **decision:**
  - Preserve the Phase-C result, λ-selection, provenance, and failure-diagnostic artifacts as the scientific record
  - Record Unigram8k as the strongest standard morphology comparator (development boundary F1 `0.5551`)
  - Record all StatBound candidates at development boundary F1 `0.5551`; SC4 development criterion **NOT MET**
  - Freeze StatBound V1 `lambda_star = 0.25`, selected by the pre-registered nonzero-candidate tie-break rule
  - Enter LM evaluation despite failing SC4 because the pre-registered protocol evaluates the selected λ* on the remaining independent criteria; Phase-C morphology failure was not used to modify the method
  - Proceed to Phase F using only λ*=0.25 under the four frozen LM regimes; keep the morphology holdout and LM test locked/untouched
- **rejected alternatives:**
  - Changing λ after the morphology result
  - Rescaling the StatBound score, changing n-best, changing boundary statistics, or modifying the tokenizer algorithm
  - Altering the benchmark or success criteria
  - Running V2 fixes, post-hoc λ values, holdout evaluation, LM-test evaluation, or LM-BPC-based method changes
- **unresolved questions:**
  - Whether StatBound λ*=0.25 improves validation BPC under the pre-registered primary and secondary LM regimes
- **approval status:** frozen_pre_lm_evaluation
- **changes_registered_eval_protocol:** no (Phase-C result and λ* are recorded under the frozen protocol; no criteria or method changes)

---

---

## D-0014 — Complete Phase-F validation of StatBound V1 λ*=0.25

- **date:** 2026-08-14
- **evidence considered:**
  - Frozen Phase-C λ-selection and morphology result
  - Existing audited Unigram8k baseline matrix `lm_baselines_v0_1_final_matrix_r2`
  - Twelve validation-only StatBound V1 λ*=0.25 runs across the four preregistered LM regimes
  - Phase-F result, success-criteria, provenance, and integrity artifacts
- **decision:**
  - Preserve StatBound V1 λ*=0.25 as the evaluated frozen V1 method; no λ, algorithm, benchmark, n-best, score scaling, or success criterion was changed
  - Record SC1 primary parameter-matched × fixed-character as **FAIL**: StatBound mean validation BPC `1.4374023267` versus Unigram8k `1.4370611408` (Δ `+0.0003411859`), with `1/3` seeds beating Unigram
  - Record SC2 architecture-matched × fixed-character as **PASS** secondary evidence (mean Δ `-0.0005362697`), without replacing SC1
  - Record fixed-update regimes as diagnostic only; no additional criterion or method decision was made from them
  - Record SC4 as the frozen Phase-C morphology-development **FAIL**; it was not rerun or reinterpreted
  - Record SC5 efficiency as **PASS** and SC6 source-specific validation as **PASS** under the frozen thresholds
  - Stop after Phase-F validation; do not proceed automatically to later experiments
  - StatBound V1 entered LM evaluation despite failing SC4 because the pre-registered protocol evaluates the selected λ* on the remaining independent criteria; Phase-C morphology failure was not used to modify the method
- **rejected alternatives:**
  - Changing λ, rescaling the StatBound score, changing n-best or boundary statistics, modifying the algorithm, changing the benchmark, or altering success criteria
  - Using SC2 or fixed-update diagnostics to replace the failed primary SC1 gate
  - Accessing the morphology holdout or LM test, running post-hoc λ values, V2 fixes, or ablations
  - Recomputing or overwriting historical exact agreement `0.52` and boundary F1 `0.841`
- **unresolved questions:**
  - None within the completed preregistered Phase-F validation; any method improvement is outside this frozen V1 record and requires a separately authorized experiment
- **approval status:** frozen_phase_f_validation_complete
- **changes_registered_eval_protocol:** no (evaluation followed the frozen protocol; no outcome-driven method or criterion changes)

---

## D-0015 — Close StatBound-Unigram V1 as a completed negative method

- **date:** 2026-08-18
- **evidence considered:**
  - Frozen Phase-C negative morphology result and λ*=0.25 (D-0013)
  - Frozen Phase-F validation: SC1 fail, SC4 fail (D-0014)
  - Analysis-only Unigram n-best oracle and compat-alignment on the frozen 162-item development set (`data/reports/unigram_nbest_oracle_v0_1.md`)
  - Independent review that V1 must not be silently retuned
- **decision:**
  - Close **StatBound-Unigram V1** as a completed **negative** experiment. The method is finished. Do not revise λ, n-best, the compatibility formula, or the V1 score after seeing results
  - Record the oracle as analysis-only, not as a tokenizer and not as V2: Unigram n-best=16 has large unused Level-B room (macro F1 0.5551 → 0.7913, Δ **+0.2362**), but V1 `compat` does not select it
  - Record that a compat-oracle is **worse** than Unigram (macro F1 0.5169). Recalibrating `u + λb` or any RelBound-style use of the **same** `b` is therefore not an authorized next method
  - Pre-declared family decision from the oracle stands: `do_not_calibrate_wrong_signal`
  - Do **not** start RelBound, MorphCand, TrainBias, Morfessor, or any other successor in this decision
  - Do **not** unlock morphology holdout or LM test
  - Any later method must be a **separately named, separately pre-registered** experiment, and only after the research question is restated (see `docs/research/STATBOUND_V1_CLOSEOUT_AND_RETHINK_v0_1.md`)
- **rejected alternatives:**
  - Increasing λ or introducing α and calling that V1 or V1b
  - Implementing RelBound-Unigram V2 with V1 compatibility
  - Treating SC2/SC5/SC6 as a morphological or LM success
  - Using oracle choices or ΔF1 to set hyperparameters
  - Unlocking holdout or LM test to look for a positive story
  - Immediately starting a new tokenizer implementation
- **unresolved questions:**
  - What single claim the research program should make next (LM BPC vs Level-B morphology vs benchmark/resource)
  - Whether Level-B granularity is the right target construct for a tokenizer, as opposed to an evaluation instrument
  - What unsupervised or lightly linguistic signal, if any, actually prefers the unused n-best alternatives
- **approval status:** approved
- **changes_registered_eval_protocol:** no (closes a finished method; does not change SC1–SC9, locks, or V1)

---

## D-0016 — Pivot from method-hunting to empirical consolidation

- **date:** 2026-08-18
- **evidence considered:**
  - Closed StatBound-Unigram V1 negative result (D-0015)
  - Frozen Phase C/F numbers and Unigram n-best oracle / error anatomy
  - Decision to produce a small empirical paper / technical report rather than a successor tokenizer
- **decision:**
  - The active project goal is now **consolidation of existing evidence** into a reproducible Git research record and an eventual 6–8 page empirical paper / technical report
  - **No new tokenizer or V2** is authorized in this phase
  - Prefix-stack recovery is **future work only**, not required for the current project to be finished
  - Morphology holdout and LM test remain **locked** while the repository and paper draft are developed
  - The central story is Unigram vs BPE on Level-B morphology, undersegmentation anatomy, n-best availability vs selection, and the StatBound V1 negative result — not “does a proposed method win?”
  - Charter: `docs/research/EMPIRICAL_PAPER_CHARTER_v0_1.md`
- **rejected alternatives:**
  - Implementing RelBound, Morfessor-as-V2, or any other successor before consolidation
  - Treating prefix recovery as necessary for the current paper
  - Unlocking holdout or LM test during drafting
  - Reframing V1 as a partial success
- **unresolved questions:**
  - Venue (technical report vs AfricaNLP / Findings-style short paper) after the draft exists
  - Whether a later, separately registered prefix-recovery probe is ever run
- **approval status:** approved
- **changes_registered_eval_protocol:** no

## D-0017 — Restrict public research artifacts and preserve provenance through the approved history rewrite

- **date:** 2026-11-10
- **evidence considered:**
  - Owner approval to purge eight protected research artifacts and replace historical author/committer email fields
  - Remote ref inventory: only `main` was published; the morphology freeze tag existed locally only
  - Private original-history and uncommitted-work backups; complete old-to-new commit mapping
  - Rewrite validation: 10 commits, 4,940 unchanged retained file versions, unchanged development benchmark SHA-256, and zero credential findings in 446 scanned historical text versions
- **decision:**
  - Remove the exact eight LM-test/morphology-holdout/test-metrics paths listed in `data/reports/public_history_rewrite_2026_11_10.json` from the published history
  - Preserve every local private file and all pre-existing uncommitted work; do not open either locked set for analysis or evaluation
  - Replace historical author/committer email fields with the owner's GitHub noreply address; preserve names, dates, messages, and all retained file bytes
  - Publish rewritten `main` using an explicit force-with-lease; remap the local freeze tag without publishing a new tag
  - Keep original Git IDs inside scientific reports as historical evidence and provide the commit mapping separately
  - Preserve exact agreement `0.52` and boundary F1 `0.841` as historical measurements of the original annotation protocol; do not recompute or reinterpret them
  - Keep development benchmark gold, algorithms, configurations, policies, evaluation results, and morphology/LM-test research locks unchanged
  - Maintain credential ignore rules, the local publication hook, CI publication checks, GitHub secret scanning, and push protection
- **rejected alternatives:**
  - Rewriting scientific report bodies or changing data/content hashes to conceal the publication cleanup
  - Opening or evaluating a locked set, rerunning experiments, or starting a successor tokenizer
  - Claiming that previously downloaded/cloned data or cached GitHub views can be recalled by rewriting branch history
- **unresolved questions:**
  - Copies retained in older clones, forks, downloads, or server-side caches require separate handling outside the published branch refs
- **approval status:** approved_by_repository_owner
- **changes_registered_eval_protocol:** no (publication/privacy maintenance only; scientific rules and historical measurements are unchanged)

## D-0018 — Prepare publication v0.2 with corrected interpretation and preserved experiment records

- **date:** 2026-11-10
- **evidence considered:**
  - Frozen Phase-C, Phase-F, failure-diagnostic, adjudication, and stored oracle reports
  - Existing local policy/review/self-consistency records; their original bytes and historical measurements
  - The owner-authorized publication-readiness review and primary publisher/ACL bibliographic records
- **decision:**
  - Preserve V1, λ*=0.25, gold, scoring rules, selection criteria, scientific results, and all historical measurements
  - Correct current presentation to distinguish selected-oracle misses 2/71/41 from candidate-union absence 0/27/22; union coverage is not proof of joint path recoverability
  - Report metric-specific undefined-value handling, recorded empty normalized-piece warnings, and the difference between 125 changed paths and 115 strict defined-F1 improvements
  - State the actual label provenance: original native-speaker annotations, 133 accepted policy revisions, and explicit native-speaker decisions on 11 exceptions
  - Produce a seven-page v0.2 working draft from one Markdown source, checked tables, corrected figures, verified reference links, and a public artifact-build guide
  - Archive 26 pre-existing policy/review/self-review files without editing their contents or rerunning their analyses; do not interpret recommendations as a new gold file
  - Preserve the original v0.1 draft and append dated qualifications to the historical charter/close-out instead of silently rewriting their earlier rationale
  - Document prior public test-artifact exposure and separate presentation reproducibility from full training/source-acquisition reproducibility
  - Keep code licensing, annotation redistribution permission, and author approval explicit as pending formal-release decisions
- **rejected alternatives:**
  - Silently fixing the scorer, altering annotations, rerunning scientific evaluations, or treating the document revision as a successor tokenizer experiment
  - Using oracle paths as training labels or treating positional bins as independently adjudicated morpheme categories
  - Imposing a code/dataset license without the owner's choice or describing a previously public set as restored to historical secrecy
- **unresolved questions:**
  - Owner licensing and annotation-permission decisions; author acceptance of the revised claims before submission
  - Whether a future separately versioned methodology should change undefined-value or empty-piece handling (outside this revision)
- **approval status:** editorial_improvements_authorized_by_owner; formal_submission_pending_author_review
- **changes_registered_eval_protocol:** no (new summaries use stored outputs only; original scoring and outcomes are unchanged)

## D-0019 — License original software code under MIT

- **date:** 2026-11-11
- **decision:** Apply MIT to owner-controlled original software code under the paths listed in `LICENSE`. Corpus text, benchmark annotations and contexts, trained artifacts, figures, research reports, and the paper remain outside the grant.
- **unresolved questions:** Annotation and context redistribution permissions, and author approval of the paper for submission.
- **approval status:** approved_by_repository_owner
- **changes_registered_eval_protocol:** no

## D-0020 — Separate internal-boundary evaluator and archived-prediction measurement audit

- **date:** 2026-11-11
- **evidence considered:** Known empty-piece artifacts and metric-specific missing-value denominators in archived development scoring; owner approval for a separately versioned evaluator.
- **decision:** Freeze `MORPHOLOGY_EVALUATOR_SPEC_v0_1.md`, its implementation, and synthetic tests before applying it to stored predictions. Remove only empty prediction pieces; require exact reconstruction and strictly internal offsets; explicitly score whole-word and one-sided-empty cases; report all-item macro and pooled micro metrics with denominators and strata.
- **scope:** A post-hoc measurement audit of fixed archived paths, not preregistration of the original experiment, a new oracle selection, or replacement V1 results. Original scorer, gold, algorithms, λ selection, success criteria, reports, and historical self-review measurements remain unchanged. BPE new-version scores are unavailable without archived per-item predictions. StatBound path equality must be distinguished from independent rescoring.
- **rejected alternatives:** Silently replacing historical scores, selecting new candidate paths, invoking tokenizers/models, or opening morphology holdout/LM test.
- **unresolved questions:** Interpretation of separately labelled audit measurements after implementation; no new success threshold is introduced.
- **approval status:** approved_by_repository_owner
- **changes_registered_eval_protocol:** no (separate evaluator version; original registered rules and outcomes preserved)

## D-0021 — Disclose validation metadata-access incident and complete the separate evaluator audit

- **date:** 2026-11-12
- **incident:** On 2026-11-11, broad `test_morphology*py` unittest discovery included older tests that read `locked/holdout_manifest.json` and `locked/RELEASE_BLOCKED`. A status-only call printed lock/count metadata. The sealed payload was not decoded, no holdout evaluation/release occurred, and LM test was not accessed. An older tokenizer dry-run failed on missing SentencePiece before encoding. Work stopped and the owner was notified; audit implementation/reports remained uncommitted.
- **decision:** Following the owner's explicit authorization, record the incident in `data/reports/morphology_evaluator_validation_incident_v0_1.json`, correct the provisional audit's whole-session access statements, and use only the exact two new synthetic-test filenames in instructions and CI. Do not reopen or hash restricted metadata to document the incident. The fixed-input audit runner's narrower access scope must not be used to claim the broader session was untouched.
- **measurement scope:** Post-hoc application of the separately committed strict evaluator to fixed archived development predictions only. No candidate reselection, algorithm/benchmark change, new success criterion, or replacement V1 score. BPE strict scores remain unavailable without stored per-item predictions. All StatBound paths remain identical to Unigram.
- **preservation:** Original scorer, annotations, policy versions, Phase-C/F outputs, λ*=0.25, success criteria, and historical self-review measurements are unchanged. Morphology holdout remains locked, with the metadata-access exception explicitly recorded; LM test remains locked/untouched.
- **approval status:** incident_disclosed; remediation_and_validation_authorized_by_repository_owner
- **changes_registered_eval_protocol:** no (separate measurement audit and access-incident disclosure)
- **partially superseded (added 2026-12-09, D-0026):** This entry's statement that "LM test was not accessed" is withdrawn as written. Its `test_morphology*py` discovery collected `tests/test_morphology_failure_analysis.test_dry_run`, and in that path `verify_frozen_split` runs *before* the SentencePiece import, hashing every `checksums.json` entry including `test/*`. The session's SentencePiece failure, recorded above, therefore happened after the split was already hashed. The original text is preserved; what changed is the claim's scope, not the facts of the incident. **Nothing was evaluated on the LM test split and no LM-test metric exists** — read for integrity is not used for measurement. See D-0024 for the mechanism and `data/reports/TEST_SPLIT_WORDING_NOTICE_v0_1.md` for the affected artifacts.

## D-0022 — Disclose a repeat broad-discovery access incident and make the locks executable

- **date:** 2026-12-09
- **status:** APPROVED by the repository owner on 2026-12-09. Written by an AI assistant (Claude Opus 5) that caused the incident described below; the owner reviewed and accepted the entry. An assistant must not set this field on its own.
- **incident:** During a repository review, an assistant intended to run a throwaway experiment in a scratch directory. Its shell command chained `cd <scratchpad> && … && cat > tests/__init__.py`; the scratch directory did not exist, the `&&` chain short-circuited, and the newline-separated commands that followed executed in the repository root. One of them was `python3 -m unittest discover -s tests` — broad discovery, the same class of command as D-0021. A stray `tests/test_alpha.py` was also written and has been removed.
- **access:** Holdout **metadata** was read again: `locked/holdout_manifest.json` and `locked/RELEASE_BLOCKED`, plus a `--status-only` call that parses the manifest. Subsequent instrumented runs additionally established that four tests read the **locked LM test split** (`data/splits/chichewa_corpus_v0.1/test/bible.txt`) via `test_lm_baseline_matrix.test_dry_run_plan_no_train`, `test_lm_visualizations.test_calibration_dry_run_plan`, `test_morphology_failure_analysis.test_dry_run`, and `test_tokenizer_failure_audit.test_dry_run_exits_zero`. **This corrects D-0021's "LM test not accessed" statement as applied to broad discovery:** any broad run reads the LM test split. Whether the 2026-11-11 session did so depends on which tests its narrower `test_morphology*py` pattern collected and is not re-derived here. No sealed payload was decoded; no holdout evaluation or release occurred; `locked/` modification times are unchanged. The assistant truncated its own console output at the time and cannot certify from direct observation what was printed.
- **integrity:** The run rewrote three tracked frozen reports — `morphology_single_annotator_quality_v0_1.json` and `.md` (`generated_at` only) and `lm_baselines_v0_1_execution_plan.md` (regenerated `canary` → `full`, matrix `…_r2`, 36 runs) — and **deleted** `data/metadata/lm_baselines_v0_1_canary_acceptance.json`. The deletion occurred because `test_lm_baseline_matrix.test_full_blocked_without_acceptance` unlinks that tracked file and restores it in a `finally` block; an interim guard that blocked the restoring write but not the unlink turned a self-restoring test into data loss. All four files were restored byte-exact from Git. No measured scientific value was altered; the audit integrity chain re-verifies (3 artifacts, 162 items, seven stored paths, zero reconstruction failures) and the benchmark SHA-256 is unchanged.
- **decision:** Replace prose-only locks with executable ones. (1) Add `tests/_restricted_guard.py`, which refuses reads of locked holdout/LM-test material, writes anywhere in the working tree, and deletions in the working tree, with per-concern opt-in via `MTHANDIZI_ALLOW_RESTRICTED=1` and `MTHANDIZI_ALLOW_REPO_WRITES=1`. (2) Install it before any other test module via `tests/test_000_restricted_guard.py` (sorts first in both unittest and pytest collection) and `tests/conftest.py`, so the naive `unittest discover -s tests` is safe by default. (3) Move the three locked-reading holdout tests to `tests/restricted/restricted_test_holdout_lock.py`, excluded by directory layout, filename pattern, and a per-class skip gate. (4) Add a CI job asserting the guard refuses, the tier stays gated, and broad discovery leaves the working tree unchanged. (5) Record the operative rules in `CLAUDE.md`.
- **root cause of the LM-test reads:** Both `scripts/models/lm_common.verify_frozen_split` and `scripts/tokenizers/common.verify_frozen_split` hash **every** entry in the split's `metadata/checksums.json`, and that file lists `test/bible.txt`, `test/wikipedia.txt`, `test/combined.txt`, and `metadata/test_documents.jsonl`. Freeze verification therefore reads the locked LM test split by design, in production code, on any code path that verifies the split — not only under test. Substantively this is hashing for integrity, with no content exposure, no evaluation, and no influence on any reported number. But it means the literal phrase "LM test untouched" was never accurate for a training or planning run. **This is separately material:** `scripts/tokenizers/analyze_baseline_morphology_failures.py` records `"test_split_accessed": false` in its JSON and writes "- LM test split: **not accessed**" into its Markdown report, while the same script's own integrity check hashes those files. Stored reports carrying that line overstate the isolation.
- **tests repaired:** All eight guard-caught tests were fixed rather than left blocked, via `tests/_tmp_repo.py`, which builds temporary roots mirroring the frozen inputs. `lm_repo_without_test_split()` symlinks `configs/`, `data/tokenizers/`, and the train and validation split directories, then writes a `checksums.json` with locked entries filtered out, so freeze verification still passes while the test split is absent; it raises if filtering ever removes nothing, so a future `checksums.json` layout change cannot silently reintroduce the read. `morphology_repo_without_pass2()` constructs the pass-2-absent condition that `test_self_consistency_awaits_pass2` previously assumed of the live repository. These tests are now stronger than the originals: they prove the scripts work in the configuration a reproducer without the sealed data would actually have. The stale `test_success_criteria_pending` was split into two tests that assert the supersession (`configs/research/…` → `configs/tokenizers/…`) and the frozen primary comparison, resolving the "obsolete approval-status expectation" noted in D-0021.
- **verification:** `python3 -m unittest discover -s tests` now runs 390 tests in base Python with **zero guard blocks** and leaves the working tree byte-identical; under `.venv` it runs 406 tests with two failures, both needing `detect-secrets`, which pass under `.venv-security`. Every remaining failure is a missing dependency. The audit integrity chain and the publication scanner (545 files, 0 findings) both pass.
- **scope:** Test-infrastructure and documentation only. No scorer, gold, annotation, policy, algorithm, λ selection, success criterion, report, or published number is changed. No production script was modified, so freeze verification still reads the locked test split outside the test suite; whether to change that, and how to correct the "not accessed" lines in stored reports, is left to the owner. The guard is a safety net, not a sandbox: subprocesses and C extensions bypass it, and the `refuse_*` checks in `scripts/` and `src/` remain the primary locks.
- **preservation:** Morphology holdout remains LOCKED, with this second metadata-access exception recorded and payload not decoded. LM test remains procedurally locked, now with the disclosed qualification that the test suite reads it under broad discovery. Original scorer, annotations, policy versions, Phase-C/F outputs, λ*=0.25, success criteria, and historical self-review measurements (exact 0.52, boundary F1 0.841) are unchanged.
- **rejected alternatives:** Narrowing only the CI glob again (D-0021's remediation, which left the hazard live); deleting the holdout-lock tests, which would lose a genuine seal check; relying on documentation alone; treating an assistant-caused violation as not warranting disclosure.
- **unresolved questions:** Whether the owner accepts this entry and its `approval_status`. Whether `verify_frozen_split` should stop hashing locked entries, or whether freeze integrity justifies the read and the wording should change instead. Whether the `"test_split_accessed": false` field and the "LM test split: **not accessed**" report line should be corrected, superseded, or annotated where they are already stored. Whether the paper's lock statements need a qualification distinguishing "not evaluated on" from "not read."
- **approval status:** approved_by_repository_owner (2026-12-09)
- **changes_registered_eval_protocol:** no (test infrastructure and access-incident disclosure)

## D-0023 — Keep the registered morphology result and disclose the strict audit alongside it

- **date:** 2026-12-09
- **status:** APPROVED by the repository owner on 2026-12-09. The decision below was directed by the owner; the entry was drafted by an AI assistant and accepted by the owner.
- **problem:** The v0.2 working draft was written on 10 November 2026 and stated that a strict internal-boundary implementation "would require a separately versioned protocol; it is not silently substituted here." That protocol was specified and applied on 11–12 November (D-0020, D-0021), so the sentence described as hypothetical something that had since happened. Meanwhile the strict audit's lower figure for the same stored Unigram paths (0.5222 versus the registered 0.5551 macro F1) appeared only in `data/reports/morphology_evaluator_audit_v0_1.md`; neither the README nor the paper referenced it, so a reader of either front door would not learn it existed.
- **decision:** Retain **0.5551** as the registered result everywhere it is reported, and disclose the strict audit as a secondary post-hoc measurement rather than promoting it. Specifically: correct the stale sentence in §4.1; add §4.4 "Post-hoc strict-evaluator audit" reporting strict macro/micro P, R, F1 and exact match for the three distinct archived path sets; state in the abstract, §7, and §8 that fixed denominators place Unigram at 0.5222; and add the same disclosure to the README's finding block, Table T1, and limitations, each linking the audit report, its specification, and the validation access-incident record.
- **framing constraints carried into the text:** the registered values remain the registered result and must not be substituted into V1's gates or compared against numbers scored by the original implementation; the two legacy-selected path sets are rescored while held fixed and are **not** new-version oracle ceilings; BPE strict scores are unavailable for want of stored per-item predictions; the four StatBound weights rescoring identically to Unigram is an equality fact about stored paths, not independent evidence; and the audit's own validation session read sealed holdout metadata.
- **artifact consequences:** The paper's byline now reads "revised 9 December 2026". The rebuilt PDF is **eight** pages rather than seven, so that wording was updated in `README.md`, `PUBLICATION_REVIEW_v0_2.md`, and `PUBLIC_REPRODUCIBILITY_v0_2.md`. D-0018's "seven-page" wording is left unchanged as a record of what that decision produced at the time. `publication_release_manifest_v0_2.json` was regenerated; its hardcoded `prepared_on` remains 2026-11-10, which the owner may wish to revisit.
- **preservation:** No scientific value changed. `build_publication_snapshot.py` rebuilt `publication_snapshot_v0_2.json` **byte-identically**, and the manifest's `frozen_input_sha256` still matches the snapshot's `input_sha256`, so every frozen input is untouched. The scorer, gold, annotations, policies, Phase-C/F outputs, λ*=0.25, and success criteria are unchanged. No tokenizer, model, or evaluation was run; morphology holdout and LM test were not opened for this change.
- **verification:** `check_publication_release.py` passes with `presentation_checks_passed: true`, `table_values_match_frozen_sources: true`, `scientific_evaluation_run: false`, and `paper_pages: 8`. Its table assertions re-derive T1, the per-seed LM rows, and the positional-bin counts from the frozen snapshot, so the registered numbers in the paper are machine-checked against their sources. New §4.4 rows use distinct labels so they cannot shadow the checked tables. All document links resolve to tracked files. `formal_release_ready` remains false: this is still a working draft requiring author review.
- **rejected alternatives:** Promoting 0.5222 to the headline (rejected by the owner: it was not the registered measurement); leaving the stale sentence and disclosing only in the README (incoherent, since the claim lives in the paper); publishing a v0.3 (v0.2 is a pre-submission working draft, so revising it in place with a visible revision date is the lighter and more honest route); silently substituting the strict numbers into the existing tables.
- **unresolved questions:** Whether the author accepts the §4.4 wording; whether `prepared_on` in the manifest generator should track the revision date.
- **approval status:** decision_directed_by_repository_owner; entry approved_by_repository_owner (2026-12-09)
- **changes_registered_eval_protocol:** no (presentation and disclosure only; registered values retained)

## D-0024 — Keep frozen-split verification; correct the test-split access wording

- **date:** 2026-12-09
- **status:** APPROVED by the repository owner on 2026-12-09. The decision below was directed by the owner; the entry was drafted by an AI assistant and accepted by the owner.
- **problem:** `scripts/models/lm_common.verify_frozen_split` and `scripts/tokenizers/common.verify_frozen_split` both hash **every** entry in `data/splits/<corpus>/metadata/checksums.json`. That file lists `test/bible.txt`, `test/wikipedia.txt`, `test/combined.txt`, and `metadata/test_documents.jsonl`. Fourteen scripts call one of those functions, so every freeze-verifying code path reads the locked LM test split. Several generators nevertheless emitted absolute claims — `"test_split_accessed": false`, `"test_set_inaccessible_during_training": true`, `"- LM test split: **not accessed**"`, `"LOCKED / UNTOUCHED"` — which were inaccurate as written.
- **decision:** **Keep the freeze check unchanged.** Verifying the complete checksum manifest is the point of a freeze; hashing a subset would weaken the integrity guarantee to avoid a wording problem. Correct the wording instead, distinguishing two claims that had been conflated: the test split is **not used as a training, evaluation, analysis, audit, or item-source input** (true, and the property the protocol actually requires), and the test split is **never read** (false, because integrity hashing reads it).
- **wording corrected in generators (exhaustive):** `scripts/models/train_lm_baseline.py` (`test_set_inaccessible_during_training` → `test_split_used_for_training_or_evaluation` plus `test_split_files_hashed_by_freeze_verification`, in the plan, the dry-run print list, and the run manifest; the accurate `test_evaluated_during_training: false` is retained); `scripts/tokenizers/analyze_baseline_morphology_failures.py` (→ `test_split_used_as_analysis_input`, and the Safety section prose); `scripts/tokenizers/audit_tokenizer_failures.py` (→ `test_split_used_as_audit_input` in both the aggregate and the manifest, and the Scope prose); `scripts/tokenizers/build_morphology_benchmark.py` (→ `test_split_used_as_item_source`); `scripts/evaluation/audit_morphology_evaluator_v0_1.py` (`lm_test_status` and the report/console prose). Scripts that do **not** verify the freeze — `run_phase_c_v0_2.py`, `diagnose_phase_c_statbound_v0_1.py`, `report_phase_f_statbound_v0_1.py`, `run_unigram_nbest_oracle_v0_1.py`, `render_paper_artifacts_v0_1.py`, `check_publication_release.py` — make accurate claims and were left unchanged.
- **gate deliberately not disarmed:** `audit_morphology_evaluator_v0_1.research_boundaries` *requires* `lm_test_accessed is False` in the incident record and halts with "stop for review" otherwise. That tripwire is kept and its boolean is **not** flipped. Instead the output now carries `lm_test_access_definition`, stating that the field means "used as an evaluation input or to obtain an LM-test metric" and explicitly excludes integrity hashing. Flipping the boolean would stop the audit runner and change the meaning of a protocol gate; that is the owner's decision, not a wording fix.
- **probable correction to D-0021:** D-0021 records "LM test was not accessed" for the 2026-11-11 session. That is likely wrong. `tests/test_morphology_failure_analysis.test_dry_run` matches that session's `test_morphology*py` discovery pattern, and in that code path `verify_frozen_split` runs **before** the SentencePiece import — demonstrated on 2026-12-09, where the guard intercepted the test-split read while the same test later failed on the missing module once a temporary root was supplied. D-0021 itself notes an older tokenizer dry-run that failed on missing SentencePiece, which is consistent with the split having been hashed first. This is inference about a session that was not directly observed, not a new measurement; the owner should decide whether to amend D-0021.
- **stored artifacts:** Reports generated before this change retain the superseded wording. They were **not** rewritten, following the rule that frozen outputs are superseded rather than edited. Only `data/reports/morphology_evaluator_audit_v0_1.{json,md}` were regenerated, because that runner rebuilds from a fixed input allowlist without invoking models; the regeneration changed wording and the runner's own provenance hash and **no metric**. A complete inventory of the remaining affected stored artifacts has not been produced: two read-only searches for the old field names were refused by the assistant's sandbox, so exhaustiveness here is unverified. The known-affected families are the `tokenizer_failure_audit_v0_1` outputs, `tokenizer_morphology_failure_*`, `morphology_benchmark_v0_1.json`, and the untracked per-run LM manifests under `data/models/`.
- **preservation:** No scorer, gold, annotation, policy, algorithm, λ selection, success criterion, or reported metric changed. The freeze check is byte-for-byte the same. The publication gate still reports `table_values_match_frozen_sources: true` and `scientific_evaluation_run: false`; the full suite runs 406 tests under `.venv` with only the two `detect-secrets` dependency failures.
- **rejected alternatives:** Narrowing `verify_frozen_split` to skip locked entries (rejected by the owner: weakens the freeze); flipping `lm_test_accessed` to true (halts the audit gate; owner's call); rewriting stored frozen reports to match the new wording; leaving the claims as they were.
- **unresolved questions:** Whether `morphology_evaluator_validation_incident_v0_1.json`'s `lm_test_accessed: false` and D-0021's statement should be amended; whether stored artifacts should carry correction notices or be superseded by regenerated versions; whether the paper's lock statements need the same "not evaluated" versus "never read" distinction.
- **approval status:** decision_directed_by_repository_owner; entry approved_by_repository_owner (2026-12-09)
- **changes_registered_eval_protocol:** no (wording and field naming; the verification behaviour and all registered values are unchanged)

## D-0025 — Archive the untracked linguistic reviews, adjudication script, and Phase-C card

- **date:** 2026-12-09
- **status:** APPROVED by the repository owner on 2026-12-09. Drafted by an AI assistant and accepted by the owner.
- **problem:** Four files sat untracked in the working tree since 2026-08-14. Two were linguistic reviews that turn out to be the **origin of the Level-B standard** — review B's section 8 is "Independent recommendation: Level B (Medium)", and the A/B/C granularity framing both use is what the frozen policy adopted — yet nothing in the repository cited them, so the central annotation standard had no recorded provenance. One was a completed adjudication script, and one a social card.
- **decision — reviews:** Archive both at `docs/research/linguistic_reviews/` with a README recording what they are, their relation to the frozen policy, and their limits. They are **provenance, not authority**: where a review and the policy differ, the policy governs. Filenames are preserved rather than normalised, so the artefacts keep their identity.
- **decision — authorship:** Record them as **unattributed AI-assisted linguistic review**. The working hypothesis during review was Codex, and the evidence does not support it: neither document names an author; review B states it did not use "Claude labels", so it is not Claude's; the `grok` suffix is a filename, not a statement by the document; and the sibling `ai_annotator_b_bundle/outputs/codex_AI/` directory was created and left **empty**. A guessed attribution in a provenance record is worse than none. The paper's existing wording — computational linguistic assistance, not a second independent human annotator — already covers their role and needs no change.
- **citation check, resolved in the reviews' favour:** The reviews cited Msaka & Biberauer with different years (2024 versus 2017) and different titles, while review B reported that work's designated URL as **404** and review A supplied a precise page range for it. That pattern looks like fabrication, which `MTHANDIZI_TOKENIZER_PRIOR_ART_PLAN.md` forbids, so it was checked rather than merely flagged. Both citations are real and describe the same work at two stages: Peter Msaka and Theresa Biberauer, "Noun class prefixes aren't nominalisers: Insights from deverbal nominalisation in Chichewa", *Cambridge Occasional Papers in Linguistics* 16 (2024), article 10, pp. 229–262, live at <https://www.copil.mmll.cam.ac.uk/files/v16_Msaka_Biberauer.pdf>; and Msaka & Biberauer (2017), "Some aspects of the grammar of deverbal nominalisation in Chichewa" (SAMWOP-6), its earlier version. Review A's year, author order and page range are all correct. Review B's link was dead because the volume is served from `copil.mmll.cam.ac.uk`, not `mmll.cam.ac.uk`. **Nothing was fabricated.** The reference never entered the paper, whose only Chichewa grammar citation is Mchombo (2004). The verified entry is recorded in `data/research/prior_art/verified_references.csv`, which until now was an empty template; `verified_by` is marked as an assistant lookup pending owner confirmation, and only the contradictory reference was checked — the reviews' remaining citations stay unverified.
- **decision — adjudication script:** Commit `scripts/tokenizers/apply_self_review_adjudication.py` as archived tooling, **not run**. Its inputs are complete and tracked and `--dry-run` reports 13/13 decisions and 9 changed records, but the thread was superseded: Level-B v0.2 was frozen on 2026-08-14 (9818d27) by the re-audit route, and these decisions were committed on 2026-11-10 (be86566) under "archive existing morphology audit and self-review provenance". Running it would write `annotator_a_full_200_canonical_v0_2.jsonl` and `annotator_a_active_v0_2.jsonl` **inside `morphology_benchmark_v0.1`** — names that read as "v0.2" but are a different lineage from the frozen benchmark (`73b948d7…`). It would not overwrite the frozen gold, but it would leave two plausible "v0.2" annotation sets. The script now refuses to write unless `--apply-superseded-thread` is passed; `--dry-run` stays open so the thread remains inspectable. Archiving also exposed a defect in it: `--dry-run` wrote `data/reports/morphology_self_review_adjudication_v0_1.json`, so inspecting the thread left a stray artifact in the tree and the open dry-run path would have bypassed the new guard. It now prints that payload instead of writing it. The underlying logic is unchanged and remains careful: it refuses locked paths, refuses partial application, requires a human reason per decision, checks surface reconstruction, and preserves the blinded self-consistency metrics rather than relabelling them.
- **decision — Phase-C card:** Archive `data/reports/chichewa_phase_c_experiment_twitter.png` with a sidecar note. Its figures match the registered Phase-C values exactly and it reports the negative result honestly, but its footer reads "No holdout or LM test accessed" — the wording D-0024 corrected — and it quotes 0.5551 with no pointer to the post-hoc audit. The note supplies replacement caption text. Nothing indicates the card was ever posted.
- **preservation:** No scorer, gold, annotation, policy, algorithm, λ selection, success criterion, or reported metric changed. The frozen benchmark SHA-256 is unchanged and no benchmark file was written. The reviews are archived as received, apart from relocation.
- **rejected alternatives:** Deleting the reviews, which would discard the Level-B standard's only provenance; recording "Codex" as the author on an unsupported hypothesis; committing the reviews without checking the citation discrepancy; marking the citation "unverified" when twenty minutes of lookup could resolve it; running the adjudication script to "finish" it; leaving the script runnable by default.
- **unresolved questions:** Whether the owner can attribute the reviews from their own session records; whether the remaining citations in the reviews should be verified or left marked unverified; whether the card should be reissued with the corrected footer or retired.
- **approval status:** approved_by_repository_owner (2026-12-09)
- **changes_registered_eval_protocol:** no (archival, provenance, and an execution guard on an unrun script)

## D-0026 — Close the five questions left open by D-0022 to D-0025, and pin the scientific environment

- **date:** 2026-12-09
- **status:** APPROVED by the repository owner on 2026-12-09, who directed that the open questions be closed and the requirements pinned. Drafted by an AI assistant.
- **context:** Approving D-0022 to D-0025 settled those entries but not the questions inside them. All five are resolved here. None required a new measurement, and none changes a reported number.

**Q1 — Should D-0021's "LM test was not accessed" be amended?** Yes, and it is, by annotation rather than rewriting. A `partially superseded` line was appended to D-0021 withdrawing that statement as written, with the mechanism: its `test_morphology*py` discovery collected `test_morphology_failure_analysis.test_dry_run`, and `verify_frozen_split` runs before the SentencePiece import in that path, so the split was hashed before the failure D-0021 records. The original text is preserved. The withdrawal is of scope, not of the incident's facts, and nothing was ever evaluated on the test split.

**Q2 — Should `lm_test_accessed: false` be flipped and the audit gate widened?** No, and the question dissolves rather than being deferred. The field was ambiguous, not wrong. Its meaning is now published with the evaluator audit: used as an evaluation input, or to obtain an LM-test metric, **excluding** integrity hashing. Under that definition `false` is accurate, in the incident record and in the gate. `audit_morphology_evaluator_v0_1.research_boundaries` keeps its `require(... is False)` tripwire unmodified, and the stored incident record is not edited. Had the field been flipped, the audit runner would halt and a genuine protocol gate would have been weakened to fix a vocabulary problem.

**Q3 — Should stored artifacts carrying the superseded wording be annotated or regenerated?** Annotated, by supersession, in the new `data/reports/TEST_SPLIT_WORDING_NOTICE_v0_1.md`. Frozen outputs are superseded rather than edited, and regenerating them would require running tokenizers and models to restate wording. The notice inventories thirteen artifacts and **classifies them**, which matters because they are not equally wrong: in Group A (eight artifacts) the generating script verifies the freeze, so "not accessed" is inaccurate; in Group B (five artifacts) the generator does not, so the claim holds for that step while "UNTOUCHED" still overstates it for the experiment around it. The inventory was built by checking files named from the generators' source, because two repository-wide searches were refused in the assistant's sandbox; that limit is stated in the notice, and a file whose wording came from elsewhere could have been missed.

**Q4 — Can the archived linguistic reviews be attributed?** No, and the question is closed rather than left open. Nothing in the repository can attribute them, the Codex hypothesis is contradicted by an empty `codex_AI/` output directory, and the attribution affects no result: the reviews informed a policy that was frozen and then applied by a named human annotator, and no benchmark label derives from them directly. Recorded permanently as unattributed AI-assisted linguistic review, amendable by a dated note if session records later identify the author.

**Q5 — Should the Phase-C card be reissued?** No. It is retired: archived, not to be posted in its current form, and not regenerated. The image has no committed source, so reissuing means rebuilding it by hand for an asset with no established use, and the project is in write-up rather than promotion. Its sidecar records that any future card should be generated from `publication_snapshot_v0_2.json` rather than transcribed, with the corrected footer.

- **pinning:** `requirements-tokenizers.txt` now pins the scientific environment exactly: `sentencepiece==0.2.0`, `numpy==2.5.1`, `matplotlib==3.11.1`, Python 3.12.3, and `torch==2.11.0+cu128`. All four were verified against the live `.venv` rather than copied from prose. Previously numpy and matplotlib floated and torch appeared in no requirements file at all despite the README naming a version — so the environment that mattered scientifically was the least reproducible of the three, while the presentation and security environments were exactly pinned. The torch wheel is not on PyPI and is therefore documented as a separate install from PyTorch's CUDA 12.8 index, with an explicit statement that a CPU-only or different-CUDA host cannot install that exact build and that substituting one is an environment difference from the published runs, not a like-for-like reproduction.
- **preservation:** No scorer, gold, annotation, policy, algorithm, λ selection, success criterion, or reported metric changed. No stored report, incident record, or frozen artifact was edited; D-0021 gained an appended annotation with its original text intact. No tokenizer, model, or evaluation was run. The morphology holdout and LM test were not opened.
- **rejected alternatives:** Flipping `lm_test_accessed` and widening the audit gate; rewriting the thirteen stored artifacts in place; regenerating them by rerunning models; leaving the inventory unproduced because a search tool was refused; leaving attribution open indefinitely as a standing question; reissuing the card by hand-editing an image with no source; pinning torch loosely or omitting it again because its wheel is awkward to distribute.
- **unresolved questions:** None from D-0022 to D-0025. Remaining project work is the paper itself, under D-0016.
- **approval status:** approved_by_repository_owner (2026-12-09)
- **changes_registered_eval_protocol:** no (closure, supersession notice, and environment pinning)

## D-0027 — Record that the sole annotator is the author, and submit non-archival

- **date:** 2026-12-10
- **status:** Both decisions were made by the repository owner on 2026-12-10. The manuscript wording implementing the first was drafted by an AI assistant and awaits the owner's read-through.
- **context:** `docs/research/papers/v0_5/BLOCKERS.md` listed four author decisions outstanding before submission to AfricaNLP 2027. Two are settled here; the remaining one is the owner's review of §2, the Discussion and the Ethics statement.

**Decision 1 — the sole annotator is the author.** The repository recorded only "one native Chichewa speaker" and left open whether that person had been offered authorship, had approved the manuscript, was compensated, or consented to the acknowledgment wording. The owner states that they performed the annotation themselves. The compensation and consent questions therefore do not arise, and no third-party authorship offer was owed.

That closes an ethics question and opens a methodological one, because the manuscript described the annotator in the third person throughout — "one native Chichewa-speaking annotator supplied the original labels", "performed by a native speaker and credited". Each sentence was literally true and collectively implied an annotator independent of the authors. The instrument is the paper's central contribution, so an implied independence that does not exist is a material misdescription, not a stylistic one. Four passages were corrected:

- **§3** now states that the annotator is the author, that the author resolved the 11 adjudicated exceptions, and that there is therefore no independence between the party that designed the instrument and the party that labelled it.
- **Limitations** now reads "one annotator, who is the author", states that the labels carry no independence from the analysis they support, notes that tokenizer outputs were not consulted in writing the gold — which excludes the most direct contamination but not the general concern — and names a second independent annotator as the most valuable addition the benchmark could receive.
- **Ethics statement** now attributes the annotation to the author and states plainly that no third-party annotator labour was engaged.
- **Acknowledgments** now credits the author rather than an unnamed annotator. This section is stripped from the anonymous copy, so it affects the camera-ready only.

The first three carry into the anonymous review copy, so reviewers see the disclosure. Self-reference as "the author" does not breach ACL anonymity. No number, scorer, gold label, policy, criterion, or table changed; the correction is to the description of who produced the labels, not to the labels.

**Decision 2 — submit non-archival.** `Paper (4-8 pages), non-archival` on the OpenReview form. This keeps the work eligible for a later archival venue, still returns reviews by 9 January 2027, and those reviews can inform an ACL 2027 ARR submission. Rejected: archival, which would publish in the ACL Anthology and grant one extra page, but would close the option of submitting the work as new elsewhere — premature for a benchmark with one annotator and no agreement estimate.

- **venue facts:** Confirmed on 2026-12-10 from the live OpenReview API rather than CFP prose, and recorded in `docs/research/papers/v0_5/OPENREVIEW_SUBMISSION_FIELDS.md`. Submissions opened 2026-11-17 and are due 2026-12-16 12:00 UTC with a 30-minute hard expiry. The form collects eight fields; there is **no** Responsible NLP checklist stage and no ARR commitment invitation deployed, contradicting the CFP's statement that the checklist is required on OpenReview. `RESPONSIBLE_RESEARCH.md` retains the drafted content for whenever it is requested.
- **verification:** Both copies rebuilt: 31/31 paper checks each, 0 LaTeX errors, 0 undefined references, 0 overfull boxes, 7 content pages of 4–8, 9 pages total. Anonymous PDF re-probed: all metadata fields empty, 0 hits across 9 identifying-string probes including the benchmark SHA-256, acknowledgments absent. All five corrected phrases confirmed present in the review PDF's text layer.
- **preservation:** v0.3 and v0.4 unchanged. No frozen report, annotation file, incident record, or registered result was edited. No tokenizer, model, or evaluation was run. The morphology holdout and LM test split were not opened.
- **rejected alternatives:** Leaving the third-person wording, on the grounds that each sentence was individually true; disclosing the non-independence only in the camera-ready, where reviewers would never see it; adding the fact to §3 without also strengthening the Limitations entry; retrofitting an inter-annotator agreement number, which does not exist and was not manufactured.
- **unresolved questions:** The owner's review of §2, the Discussion and the Ethics statement — the sections drafted on their behalf — remains outstanding, and the Ethics statement is now among the passages changed. Three diagnostics (BPE reconstruction, n-best depth, joint realizability) still have no decision-log entries.
- **approval status:** approved_by_repository_owner for both decisions (2026-12-10); **entry approved by the repository owner on 2026-12-10**. The manuscript wording drafted to implement decision 1 remains **pending_owner_review**: that approval was given for this entry and is not a read-through of §3, the Limitations, the Ethics statement or the Acknowledgments as they now stand.
- **changes_registered_eval_protocol:** no (disclosure wording and venue selection only)

## D-0028 — Final related-work revision: four references added, one excluded, a silent BibTeX fault and a checker fault corrected

- **date:** 2026-12-10
- **status:** Directed by the repository owner on 2026-12-10 as the final literature pass before submission, with the scope fixed as related work only. Executed by an AI assistant; the §2 prose awaits the owner's read-through, which was already outstanding.
- **context:** The owner cross-checked the related work independently and specified eight items. Full record in `docs/research/papers/v0_5/REFERENCE_AUDIT_v0_5.md`. Every source was read in full from the publisher PDF, not from an abstract or a summary.

**Added.** `munro2010subword` (NAACL 2010, 510--518) is the earliest computational work on Chichewa we located. It matters beyond provenance: their unsupervised segmenter ran at roughly 90--95% recall against 40--50% precision, and they conclude that recall should be weighted above precision downstream, because a spurious cut can be undone by a model that re-sequences tokens whereas a missed boundary leaves morphemes fused. Unigram's profile on our instrument is the inverse — precision 0.80 against recall 0.45 — so a 2010 Chichewa result names our failure mode as the unrecoverable one. They also build their parser from the affix inventory in Mchombo (2004), the same descriptive source our rubric uses.

`stephen2026plausibility` (Findings EACL 2026, 3783--3791) corroborates the Unigram-over-BPE ordering through an unrelated instrument, and reports that their alignment metric tracks boundary recall (mean Spearman 0.86) while correlating weakly or negatively with precision. It was also the most serious threat to our positioning, so it was checked specifically: they score the single segmentation each tokenizer emits, and the paper contains no n-best list, lattice, enumeration-depth or joint-representability analysis. The availability-versus-selection distinction is not made there.

`haslett2025tokens` (TACL 13:408--423) questions the yardstick: tokens match morpheme surface forms in only 21--42% of word pairs sharing both, and pairs sharing a token but no morpheme remain more semantically similar than length-matched controls.

**MoVoC corrected.** `teklehaymanot2026movoccorrected` is cited alongside the published version, which is retained. The correction was issued on the advice of the EMNLP 2025 programme chairs because the evaluation artifacts were not recovered and the published figures could not be reproduced. Published evaluation sets included words whose boundaries had constrained the scoring tokenizer's training, which the baselines never saw. Rescored on held-out words: highest MorphScore in three of four languages, highest boundary precision in two of four, with all values far below the published ones (precision 0.24--0.56 against 73.9--88.3). The translation table and the qualitative examples are withdrawn. Our §2 now states the 3-of-4 / 2-of-4 result and takes every MoVoC number from the correction.

**Claim corrected.** §2 described our study as a further instance of the dissociation between morphological and downstream gains. It is not one, and now says so: those studies changed segmentation and then measured the effect, whereas our intervention left all 162 development segmentations unchanged at its registered weight, so the antecedent never obtained. What we report is an inert intervention, which is evidence about that intervention and no evidence either way about a successful one.

**Chichewa sources constrained.** §2 now states that Mchombo (2004) and Msaka and Biberauer (2024) address neither subword tokenization nor the Level~B policy: they are sources for the morphological facts the rubric relies on, while its granularity choices and the 11 adjudicated exceptions are the author's.

**Excluded.** Ndebvu et al., "Hybrid Approach for Automatic Stemming of Chichewa Words Using Clustering with 4-grams and Affix Stripping", ICCTA 2024, IEEE. Existence and venue confirmed via Crossref (DOI 10.1109/ICCTA64612.2024.10974784), but IEEE Xplore returned an empty body, no open copy was found, and the Crossref author field is itself malformed. Any sentence about it would rest on its title, so it is not cited. Recorded as a known gap rather than a judgement of irrelevance: it is prior computational morphology on Chichewa and is the likeliest omission a reviewer with IEEE access would notice.

**Two faults found while verifying, both pre-existing.**

1. *Three page ranges were never reaching the PDF.* `bostrom2020bpe`, `kudo2018regularization` and `kudo2018sentencepiece` carried `pages` fields added by the previous pass with no comma after the preceding `url` field. BibTeX dropped them silently. The rendered bibliography had carried no page numbers for any of the three since that pass, so its claim to have added them was true of the file and false of the paper. Repaired, and confirmed in the rendered text layer: 4617--4624, 66--75, 66--71. `asgari2026morphbpe` had no page range at all; 41610--41621 added. DOIs added to twelve entries from the Anthology records, and not invented for the two that have none there.

2. *The citation check was reading the wrong bibliography.* `check_paper_v0_3.py` held a hardcoded v0.3 bibliography path while taking the paper from the command line, so v0.4 and v0.5 were checked against v0.3's references. It passed only because all three key sets were identical, and would have missed any key added to one version alone. It now resolves the bibliography from the `\bibliography{...}` directive of the paper under check and fails if that file is absent. The fix is what caught the four new keys, which is the class of error it had been blind to. No check was weakened and none was removed.

**One departure from an authoritative record, deliberate.** The Anthology BibTeX, landing page and PDF metadata all give "Saleva, Jonne" without diacritics. The printed byline on page 1 of the paper reads "Jonne Sälevä", and the Anthology's own author page is headed that way with "Also published as: Jonne Saleva". We keep the diacritics and treat the database record as the error.

- **novelty:** No first-ever or priority claim was added, and none was present. The new positioning paragraph ends by disclaiming any tokenizer, metric, algorithm or component priority. Munro and Manning is cited as the earliest work we located, and their own 2010 priority claim is reported as theirs.
- **page limit:** The paper moves from 7 to 8 content pages, within the 4--8 range AfricaNLP allows, with the bibliography beginning partway down page 8. Prose was compressed once to recover space; returning to 7 would mean removing substance rather than wording. The slack against the limit is now zero, which is recorded as a risk: a build with different style files could tip to 9.
- **verification:** 31/31 paper checks on both copies, 0 LaTeX errors, 0 undefined references, 0 overfull boxes. v0.3 (21 checks) and v0.4 (27 checks) still pass and were not edited. Anonymous PDF metadata empty, 0 hits across 8 identifying-string probes. All four new entries confirmed rendered in the bibliography text layer with correct diacritics. Test suite 406 tests with the 2 expected `detect-secrets` failures; security scan 0 findings.
- **preservation:** No experimental result, registered criterion, scorer, gold label, annotation policy, table value or reported metric changed. No tokenizer, model or evaluation was run. The morphology holdout and the LM test split were not opened. v0.3 and v0.4 are untouched.
- **rejected alternatives:** Citing the IEEE stemming paper from its title and Crossref metadata alone; keeping the "further instance of the dissociation" wording because it reads well; leaving the MoVoC claim at "most of the languages it evaluates" when the correction gives exact counts; accepting the Anthology's undiacriticised spelling because it is the canonical database; leaving the hardcoded bibliography path and simply adding the four keys to the v0.3 file to make the check pass; trimming substantive content to return to 7 pages.
- **unresolved questions:** The owner's read-through of §2, the Discussion and the Ethics statement, now more material since §2 changed substantially. The IEEE stemming paper remains unread. Three diagnostics (BPE reconstruction, n-best depth, joint realizability) still have no decision-log entries.
- **approval status:** approved_by_repository_owner (2026-12-10). The owner's read-through of §2 Related work recorded above under unresolved questions is **not** closed by this approval.
- **changes_registered_eval_protocol:** no (related work, bibliography metadata, and a verification-script fix)

## D-0029 — Final corrections before submission: four claim fixes, all 18 references re-confirmed, and an AI declaration that reached no reviewer

- **date:** 2026-12-10
- **status:** Directed by the repository owner on 2026-12-10, scope fixed as corrections only, with no new experiments, references or substantive research changes except to fix a verified factual error. Executed by an AI assistant. Full record appended to `docs/research/papers/v0_5/REFERENCE_AUDIT_v0_5.md`.

**Correction 1 — "unrecoverable" was overstated.** §2 said Unigram's low-recall profile is "the direction they identify as unrecoverable", citing Munro and Manning. Two problems. Their conclusion is scoped to unsupervised morphological models feeding a *supervised classifier*, which the paper did not say; and "unrecoverable" conflated explicit segmentation with information. A subword language model can learn the distribution of a fused multi-morpheme token without ever decomposing it. The text now scopes their claim correctly and distinguishes the two: a missed boundary "withholds the explicit unit rather than the information, at the cost of the parameter sharing a shared morpheme would permit across words", and their result is read as a reason to report recall and precision separately rather than as evidence that our recall figure is fatal downstream.

**Correction 2 — F1 is not a sum.** Two passages said an aggregate F1 "reports their sum" of the availability and selection failures. F1 is a harmonic mean of precision and recall and is not additively decomposable, so the wording was mathematically false. The Introduction now says it "identifies neither: as a harmonic mean of precision and recall it maps both failures onto one scalar, and distinct mixtures of them yield the same value." §2 now says "no single boundary score recovers them, because F1 does not decompose into an availability term and a selection term." The Discussion and abstract already used correct conflation language and were not touched.

**Correction 3 — MoVoC precision was on two scales.** The footnote read "0.24--0.56 against 73.9--88.3", mixing fractions with percentages. The inconsistency is in the correction itself; Table 4 of that version reports fractions (0.2385--0.5642). Restated as "0.24--0.56 against a published 0.74--0.88, which that version states on a percentage scale".

**Correction 4 — the AI-assistance declaration reached no reviewer.** The CFP requires declaring AI assistance and its uses. The declaration sat in the Acknowledgments, which `make_anonymous_submission.py` strips in full because it names the annotator and the author. So **every anonymous build before today carried no AI declaration at all**, including the one that was ready to submit. It is now an `AI assistance` paragraph inside the Ethics statement, which survives anonymisation and does not de-anonymise, and the Acknowledgments point to it. Confirmed present in the review PDF's text layer. The page counter stops where Limitations begins, so this cost nothing against the limit.

**All 18 references re-confirmed against the originals.** Eleven Anthology PDFs were downloaded and read in full this pass rather than trusted from the previous one, and every attributed claim was checked against the source's own words. All fifteen claim attributions are supported; none required correction. Two bibliographic additions: the author of `msaka2024nounclass` is **Peter K. Msaka** (middle initial, from the retrieved PDF) and the article number is 10; `mchombo2004chichewa` gains DOI 10.1017/CBO9780511486302 from Crossref.

- **verification limitations:** `richburg2020segmentation` has no PDF — WiNLP 2020 was non-archival and the Anthology hosts the abstract only, with `2020.winlp-1.40.pdf` returning 404. The claim we attribute to it appears in that abstract verbatim, so the attribution is sound, but no fuller text exists. `mchombo2004chichewa` is a print monograph behind a publisher challenge page; its metadata is confirmed via Crossref and the attribution is independently corroborated by Munro and Manning, who built their Chichewa parser from "the formal definitions of Chichewa morphology in Mchombo (2004)" — the same material we cite it for. The IEEE Chichewa stemming paper remains unread and uncited.
- **deadline:** The announced extension is to 17 December 2026. The live OpenReview Submission invitation, read today, still carries `duedate` 2026-12-16 12:00 UTC and `expdate` 12:30 UTC. Until the chairs update the invitation the form closes on the **16th** whatever the announcement says, so 2026-12-16 21:00 KST is recorded as operative and the discrepancy is flagged in `OPENREVIEW_SUBMISSION_FIELDS.md`.
- **compliance verified on the final PDF:** 8 content pages of 4--8, Limitations beginning page 8 and Limitations/Ethics/References excluded from the count; 10 total; 0 LaTeX errors, 0 undefined references, 0 overfull boxes; author block renders "Anonymous ACL submission"; Title, Author, Subject and Keywords metadata all empty; 0 hits across 9 identifying-string probes including the benchmark SHA-256; no Acknowledgments section in the review copy in either case; Limitations, Ethics statement and the AI declaration all present; no model listed as an author. 31/31 paper checks on both copies. v0.3 (21) and v0.4 (27) still pass and were not edited.
- **responsible NLP checklist:** Still no checklist stage deployed at the venue, so there is nowhere to submit one. Compliance was instead verified against the checklist's content requirements — Limitations, risks, artifact licensing, compute and parameter reporting, run variance, human-annotation disclosure, AI-assistance declaration — all of which the review copy now satisfies.
- **preservation:** No experimental result, registered criterion, scorer, gold label, annotation policy, table value or reported metric changed. No tokenizer, model or evaluation was run. The morphology holdout and the LM test split were not opened. v0.3 and v0.4 are untouched.
- **rejected alternatives:** Leaving "unrecoverable" because it reads more forcefully; keeping "reports their sum" as loose shorthand; reproducing the correction's own mixed scales because the source states them that way; leaving the AI declaration in the Acknowledgments and relying on a checklist field that does not exist; adding the declaration as a numbered section, which would have consumed page-limited space; accepting the announced 17 December deadline without reading the invitation.
- **unresolved questions:** The owner's read-through of §2, the Discussion and the Ethics statement — all three changed again in this pass, the Ethics statement most of all. The three diagnostics (BPE reconstruction, n-best depth, joint realizability) still have no decision-log entries.
- **approval status:** approved_by_repository_owner (2026-12-10). The owner's read-through of §2, the Discussion and the Ethics statement recorded above under unresolved questions is **not** closed by this approval.
- **changes_registered_eval_protocol:** no (claim wording, bibliographic metadata, and the placement of a required disclosure)

## D-0030 — Submitted to AfricaNLP 2027, and what the repository records about the submitted artifact

- **date:** 2026-12-10
- **status:** The repository owner submitted the paper on 2026-12-10 and reported the submission. This entry registers no research change; it records the identity of the artifact that left the repository, so that it can be compared with the repository later without relying on memory. Full detail in `docs/research/papers/v0_5/SUBMITTED.md`.

**What was submitted.** `AfricaNLP2027_submission.pdf`, 264,011 bytes, SHA-256 `6cdf0472c905df26108b654246671e7d725543aeee995be853f3ef56848cbc6d`, to the AfricaNLP 2027 workshop at EACL 2027 (`eacl.org/EACL/2027/Workshop/AfricaNLP`). The file is byte-identical to `docs/research/papers/v0_5/anonymous/unigram_undersegments_chichewa_v0_5_anon.pdf` as built from commit `9ca55d6`, so the submitted paper is exactly the v0.5 source after the D-0029 corrections — no later edit and no manual change to the PDF.

**Verified on the submitted file, not on a rebuild.** 10 pages; 8 content pages of the permitted 4--8, with `Limitations` beginning on page 8 and Limitations, Ethics statement and References therefore excluded from the count; A4; Title, Author, Subject and Keywords metadata all empty; the author block renders "Anonymous ACL submission"; no Acknowledgments section; Limitations, the Ethics statement and the AI-assistance declaration all present; zero hits for the author's name, surname or the benchmark SHA-256 in the text layer.

**Repository state at the moment of submission.** `main` was at `4b3245e`, which carries the *pre-correction* anonymous build (blob `98d6e7e`). The submitted build exists only on branch `paper-v0-5-final-corrections` (`9ca55d6`, PR #5), unmerged. Until that branch merges, the default branch does not reproduce the submitted paper, which is a defect in the record rather than in the submission. An attempt to merge PR #5 was refused by the assistant's permission layer; the owner approved it the same day and it landed as merge commit `41218b9`. `main` now carries the submitted artifact: the anonymous PDF blob on `main` hashes to `6cdf0472c905df26108b654246671e7d725543aeee995be853f3ef56848cbc6d`, matching the submitted file byte for byte. The feature branch was deleted; the merge commit preserves its history.

- **deadline, re-read today:** The live Submission invitation still carries `duedate` 2026-12-16 12:00 UTC and `expdate` 12:30 UTC. The announced extension to 17 December is still not in the form.
- **still open, and still actionable:** The owner's read-through of §2 Related work, the Discussion and the Ethics statement has not happened. While the Submission invitation is open an author can normally replace the PDF on the submission, so a disagreement with the drafted wording can still be corrected in the submitted file for roughly six more days; after expiry any change depends on the chairs or on a camera-ready stage. The three diagnostics (BPE reconstruction, n-best depth, joint realizability) still have no decision-log entries.
- **not recorded in the repository:** The OpenReview submission number and URL, the exact submission timestamp, which `submission_type` radio was selected (the registered decision is `Paper (4-8 pages), non-archival`, D-0027), and whether the title, abstract and keywords were entered as given in `OPENREVIEW_SUBMISSION_FIELDS.md`. Only the submitter holds these.
- **preservation:** No experimental result, registered criterion, scorer, gold label, annotation policy, table value or reported metric changed. No tokenizer, model or evaluation was run. The morphology holdout and the LM test split were not opened.
- **approval status:** approved_by_repository_owner (2026-12-10).
- **changes_registered_eval_protocol:** no (a record of an event, not a change to the protocol)

## Template for new entries

```markdown
## D-XXXX — title

- **date:** YYYY-MM-DD
- **evidence considered:** …
- **decision:** …
- **rejected alternatives:** …
- **unresolved questions:** …
- **approval status:** draft | proposed | approved | superseded
- **changes_registered_eval_protocol:** yes | no
```
