"""Install the restricted-path guard for pytest runs.

unittest discovery picks the guard up via ``tests/test_000_restricted_guard.py``,
which sorts first. pytest honours this conftest instead, so both runners fail
closed. See tests/_restricted_guard.py for scope and opt-out flags.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import _restricted_guard  # noqa: E402

_restricted_guard.install()


def pytest_report_header(config):  # noqa: ARG001
    status = _restricted_guard.status()
    return (
        "restricted-path guard: installed={installed} "
        "restricted_reads_allowed={restricted_reads_allowed} "
        "repo_writes_allowed={repo_writes_allowed}".format(**status)
    )
