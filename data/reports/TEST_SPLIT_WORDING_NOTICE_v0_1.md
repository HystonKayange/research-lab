# Notice: superseded test-split access wording in stored reports

D-0024 kept frozen-split verification unchanged and corrected the wording that
described the locked LM test split as "not accessed", "inaccessible", or
"UNTOUCHED". The generators were fixed; the reports below were produced before
that and are **not** rewritten, because frozen outputs are superseded rather
than edited. This notice is the supersession.

The distinction D-0024 draws:

- **True, and what the protocol requires** — the LM test split is not used as a
  training, evaluation, analysis, audit, or item-source input, and no LM-test
  metric is reported anywhere in this project.
- **False** — that its files were never read. `verify_frozen_split` in both
  `scripts/models/lm_common.py` and `scripts/tokenizers/common.py` hashes every
  entry in the split's `checksums.json`, and that file lists `test/*`. Integrity
  hashing reads those files.

Nothing here changes a measurement. No tokenizer, model, or evaluation consumed
the test split, and no reported number derives from it.

## Inventory

Classified by whether the generating script itself verifies the freeze. This
matters: the claim is wrong in the first group and merely imprecise in the
second.

### Group A — generator verifies the freeze, so the claim is inaccurate

| Artifact | Field or line |
|---|---|
| `data/metadata/morphology_benchmark_v0_1.json` | `test_split_accessed: false` |
| `data/metadata/tokenizer_failure_audit_v0_1.json` | `test_split_accessed: false` |
| `data/reports/tokenizer_morphology_failure_summary_v0_1.json` | `test_split_accessed: false` |
| `data/reports/tokenizer_failure_audit_v0_1/audit_manifest.json` | `test_split_accessed: false` |
| `data/reports/tokenizer_failure_audit_v0_1/aggregate_diagnostics.json` | `test_split_accessed: false` |
| `data/reports/tokenizer_morphology_failure_audit_v0_1.md` | "LM test split: **not accessed**" |
| `data/reports/tokenizer_failure_audit_v0_1.md` | "LM **test** split: **not accessed**" |
| `data/reports/tokenizer_failure_audit_v0_1/FAILURE_AUDIT_REPORT.md` | "not accessed" |

Generators: `build_morphology_benchmark.py`, `audit_tokenizer_failures.py`,
`analyze_baseline_morphology_failures.py` — all now corrected.

### Group B — generator does not verify the freeze; the claim holds for that step

| Artifact | Line | Why it still needs care |
|---|---|---|
| `data/reports/phase_c_morphology_v0_2_report.md` | "LOCKED / UNTOUCHED" | `run_phase_c_v0_2.py` does not verify the freeze, so the scoring run itself did not read `test/*`. The tokenizers it scores were trained by scripts that do. |
| `data/reports/phase_c_statbound_failure_diagnostic_v0_1.md` | "not accessed" | Same: `diagnose_phase_c_statbound_v0_1.py` does not verify the freeze. |
| `data/reports/phase_f_lm_report_v0_1.md` | "LOCKED / UNTOUCHED" | Written by `report_phase_f_statbound_v0_1.py`, which does not verify the freeze — but the run it reports, `run_phase_f_statbound_v1.py`, does. |
| `data/reports/phase_f_lm_results_v0_1.json` | `lm_test: "LOCKED / UNTOUCHED"` | As above. |
| `data/reports/phase_f_provenance_v0_1.json` | `lm_test: "LOCKED / UNTOUCHED"` | As above. |

For Group B the accurate phrasing is "not evaluated". "UNTOUCHED" overstates it
for the experiment as a whole even where it holds for the individual step.

### Also superseded

`data/reports/chichewa_phase_c_experiment_twitter.png` carries the same footer;
see its sidecar note. `morphology_evaluator_validation_incident_v0_1.json`
records `lm_test_accessed: false`, which remains **correct** under the definition
now published with the evaluator audit: used as an evaluation input or to obtain
an LM-test metric, excluding integrity hashing.

## Verification method, and its limit

This inventory was built by checking named files rather than searching the
repository, because two repository-wide read-only searches were refused in the
assistant's sandbox (recorded in D-0024). The files checked were those whose
generators emit such claims, enumerated from the source. A file whose wording
came from somewhere else could have been missed.

See decision log D-0024 and D-0026.
