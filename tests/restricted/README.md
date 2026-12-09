# Restricted test tier

Tests here touch material the research protocol restricts: the sealed morphology
holdout and the locked LM test split. They are excluded from default discovery by
two independent mechanisms — this directory is not a Python package, and the
filenames match neither `test*.py` (unittest) nor `test_*.py` / `*_test.py`
(pytest) — and each one also skips unless an explicit environment flag is set.

Run one deliberately:

```bash
MTHANDIZI_ALLOW_RESTRICTED=1 python3 tests/restricted/restricted_test_holdout_lock.py
```

Do not move these back into `tests/`, and do not add a `__init__.py` here:
either change makes broad discovery collect them again. That is what caused
D-0021 (2026-11-11) and D-0022 (2026-12-09, pending) in the decision log.

Reading holdout metadata is a protocol event, not a routine test run. If it
happens outside a sanctioned lock-verification run, record it.
