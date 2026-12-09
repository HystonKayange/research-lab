# CLAUDE.md — working rules for this repository

This is a **research record**, not a product. It documents one finished empirical
question: whether subword tokenization aligns with Chichewa morphology, and
whether improving that alignment helps a language model. The artifacts *are* the
deliverable. Treat every number, annotation, and report as evidence under a
freeze, not as code to refactor.

Full context: `README.md`, then
`docs/research/MTHANDIZI_TOKENIZER_DECISION_LOG.md` (D-0001 → D-0022).

---

## 1. Hard locks — do not cross these without explicit owner approval

These are research-protocol locks, not code style. Breaking one invalidates
results and requires a disclosure entry in the decision log.

| Lock | Rule |
|---|---|
| **Morphology holdout** | `data/research/morphology_benchmark_*/locked/` is sealed. Do not read it — including the manifest, checksums, or `RELEASE_BLOCKED` marker. Metadata counts as access. |
| **LM test split** | `data/splits/*/test/`, `metadata/test_documents.jsonl`, and `evaluation/test_metrics.json` are locked. The paper reports **validation** BPC only. |
| **StatBound V1** | Closed as a negative result (D-0013–D-0015). Do **not** retune λ, adjust RelBound, or otherwise try to rescue it. |
| **No V2** | No successor tokenizer is authorized (D-0016). Do not propose or start one. |
| **Success criteria** | SC1–SC9 were frozen before implementation. Never rewrite a criterion after seeing a number. |
| **λ/α selection** | Morphology selection must never consult LM BPC. |
| **Frozen artifacts** | Files under `data/reports/`, `data/research/`, `configs/` are frozen outputs. Do not regenerate them to "refresh" a timestamp. |

Negative results are kept. If something failed, the record says it failed.

## 2. Running tests

The suite guards the protocol, so *how* you run it matters. Two incidents came
from getting this wrong — see §5.

```bash
# Safe default. The guard is installed automatically.
python3 -m unittest discover -s tests

# A single module.
python3 -m unittest discover -s tests -p test_morphology_boundaries_v0_1.py

# Tests needing the scientific environment (sentencepiece, torch):
.venv/bin/python -m unittest discover -s tests -p test_statbound_unigram_v1.py

# Tests needing the security scanner:
.venv-security/bin/python -m unittest discover -s tests -p test_repository_security.py
```

Expected results as of 2026-12-09 — any other failure is a regression:

| Interpreter | Tests | Expected failures |
|---|---:|---|
| `.venv` | 406 | 2 — both need `detect-secrets` |
| `.venv-security` (that module) | 4 | none |
| base `python3` | 390 | 7 — 5 need `sentencepiece`, 2 need `detect-secrets` |

Every remaining failure is a missing dependency. There are no stale assertions
and no guard blocks: a `RestrictedPathError` from the suite means a test is
reaching for locked material or the working tree, and is a bug in that test.

### "Not evaluated" is not "never read"

`lm_common.verify_frozen_split` and `scripts/tokenizers/common.verify_frozen_split`
both hash **every** entry in the split's `checksums.json`, and that file lists
`test/*`. So any code path that verifies the freeze reads the locked LM test
split. That check is deliberate and stays (D-0024): verifying the complete
manifest is the point of a freeze.

Keep these two claims apart, and never write the second:

- **True, and what the protocol requires** — the test split is not used as a
  training, evaluation, analysis, audit, or item-source input. Field names say
  so explicitly: `test_split_used_as_analysis_input`,
  `test_split_used_for_training_or_evaluation`, and similar.
- **False** — the test split was "not accessed", is "inaccessible", or is
  "UNTOUCHED". Integrity hashing reads it. Do not reintroduce this wording, and
  do not add a field whose name implies it.

`lm_test_accessed` in the evaluator audit is a protocol tripwire with a narrow
documented meaning (evaluation input or LM-test metric, excluding integrity
hashing). Do not flip it to silence a wording problem.

Tests drive freeze-verifying scripts against a temporary root from
`tests/_tmp_repo.py`, which mirrors the frozen inputs but omits the test split
and fails loudly if `checksums.json` ever stops listing locked entries. Never
pass the real repository root to a script's `main()`.

### The restricted-path guard

`tests/_restricted_guard.py` makes the §1 locks executable. It is installed at
import time by `tests/test_000_restricted_guard.py` (which sorts first under both
unittest and pytest collection) and by `tests/conftest.py`. It refuses:

- **reads** of locked holdout and LM-test material;
- **writes** anywhere in the working tree — tests must use `tempfile`;
- **deletions** in the working tree.

Deletion coverage is not optional: a test that removes a tracked file and
restores it in a `finally` block will *lose* that file if removal is permitted
but the restoring write is blocked. That happened on 2026-12-09.

Opt out only with a recorded reason:

```bash
MTHANDIZI_ALLOW_RESTRICTED=1 ...   # permits locked reads — a protocol event
MTHANDIZI_ALLOW_REPO_WRITES=1 ...  # permits in-tree writes
```

The guard is a safety net, not a sandbox: subprocesses and C extensions bypass
it. The primary locks remain the `refuse_*` / `assert_train_only_path` checks in
`scripts/` and `src/`. Never weaken those to make a test pass.

Do not move `tests/restricted/` back into `tests/`, do not add an `__init__.py`
there, and do not rename its files to match `test_*.py`. Each of those changes
makes broad discovery collect the locked tier again.

## 3. Writing tests

- Write to `tempfile.TemporaryDirectory()`, never into the repository. Use the
  fixtures in `tests/_tmp_repo.py` — `lm_repo_without_test_split()` for anything
  driving the LM or tokenizer scripts, `morphology_repo_without_pass2()` for the
  self-consistency branch.
- Never pass the real repo root to a script's `main()` as `--repo-root`.
- A `--dry-run` flag is not a guarantee of read-only behaviour: the LM launcher
  writes its execution plan even under `--dry-run`.
- Construct the condition a test asserts rather than relying on repository
  state. `test_self_consistency_awaits_pass2` asserted a pre-pass-2 status and
  went stale the moment pass 2 landed; it now builds a root where pass 2 is
  genuinely absent.
- To assert that production code refuses a locked path, pass the path *string* to
  the `refuse_*` function inside `assertRaises`. Do not open the file.
  `tests/test_repository_security.py` is the model: it injects a `forbidden_read`
  callback that fails the test if it is ever called.

## 4. Changing the research record

- Any decision affecting scope, locks, criteria, or published claims needs a
  dated `D-XXXX` entry in the decision log.
- You cannot grant `approval_status`. Draft entries as
  `pending_owner_approval` and let the owner decide.
- Do not edit a frozen policy, annotation file, or result to make it consistent
  with a newer belief. Add a new version and disclose the difference. This is
  how `MORPHOLOGY_EVALUATOR_SPEC_v0_1.md` relates to the original scorer.
- Historical measurements (self-review exact 0.52, boundary F1 0.841) are
  preserved as measurements of an older protocol. Never recompute them in place.
- The benchmark SHA-256 is
  `73b948d782b6e979814de051ffad315ca282cbff5fc7f8c5de15b0c864852f67`.
  If it changes, something is wrong.

## 5. Incident precedent

Twice, broad test discovery read locked material:

- **D-0021 (2026-11-11)** — `unittest discover -s tests -p 'test_morphology*py'`
  read `locked/holdout_manifest.json` and `locked/RELEASE_BLOCKED`.
- **D-0022 (2026-12-09)** — `unittest discover -s tests` repeated that
  read, additionally **read the locked LM test split**, rewrote three tracked
  frozen reports, and deleted a tracked metadata file.

The established response is: **stop work, notify the owner, disclose in the
decision log.** Do not quietly clean up and continue. The repository's value
rests on its disclosure record being complete, so an agent-caused violation is
disclosed on the same terms as a human-caused one.

## 6. Environment

- Scientific env: `.venv` — `requirements-tokenizers.txt`, pinned exactly as of
  D-0026: `sentencepiece==0.2.0`, `numpy==2.5.1`, `matplotlib==3.11.1`,
  Python 3.12.3, and `torch==2.11.0+cu128` installed from PyTorch's CUDA 12.8
  index (that wheel is not on PyPI). A CPU-only or different-CUDA host cannot
  install that exact build; substituting one is an environment difference from
  the published runs, not a like-for-like reproduction, and should be recorded
  as such.
- Publication env: `.venv-publication` — `requirements-publication.txt`.
- Security env: `.venv-security` — `requirements-security.txt`.
- `pyproject.toml` configures the test runner only. This repo is not a package;
  do not add a `[project]` table or try to install it.
- Before committing, run the publication check as described in `SECURITY.md`.

## 7. Scope discipline

The project is finished pending write-up. The remaining work is the paper plus
the consistency and hygiene items in that effort — not new experiments. If a
request would start a new method, reopen a lock, or produce a new headline
number, say so and ask before doing it.
