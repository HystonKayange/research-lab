"""Fail-closed guard against restricted reads and in-tree writes during tests.

Context
-------
Two incidents motivate this module:

* 2026-11-11 (D-0021): broad ``unittest discover -s tests -p 'test_morphology*py'``
  imported legacy tests that read ``locked/holdout_manifest.json`` and
  ``locked/RELEASE_BLOCKED``.
* 2026-12-09 (D-0022, pending): broad ``unittest discover -s tests`` repeated that
  metadata read and additionally rewrote three tracked frozen reports in
  ``data/reports/`` (timestamps and a plan re-enumeration).

Both were possible because the locks lived only in prose. This module makes them
executable: restricted paths raise on read, and the repository working tree
raises on write, unless the caller opts in explicitly.

Scope and honest limits
-----------------------
This is a safety net, not a sandbox. It patches the ``open`` family, the
``pathlib`` convenience readers/writers, rename/replace, and deletion
(``unlink``/``remove``/``rmdir``/``rmtree``). Deletion coverage matters: a
test that deletes a tracked file and restores it in a ``finally`` block will
lose that file if the delete is permitted but the restore is blocked, so a
guard that covers writes but not deletes is worse than no guard at all. A
determined caller can bypass it (C extensions, ``os.openat``, subprocesses).
It is designed to stop *accidental* protocol violations of the kind already
observed, and it does not weaken any existing ``refuse_*`` check in
``scripts/`` or ``src/`` -- those remain the primary, production-side locks.

Activation
----------
``install()`` is called at import time by ``tests/test_000_restricted_guard.py``
(which sorts first under unittest's and pytest's collection order, so it is
imported before any other test module) and by ``tests/conftest.py`` for pytest.

Opt out, per concern, only with a documented reason:

* ``MTHANDIZI_ALLOW_RESTRICTED=1`` -- permit reads of locked/LM-test material.
* ``MTHANDIZI_ALLOW_REPO_WRITES=1`` -- permit writes inside the working tree.
"""

from __future__ import annotations

import builtins
import os
import pathlib
import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

ALLOW_RESTRICTED_ENV = "MTHANDIZI_ALLOW_RESTRICTED"
ALLOW_REPO_WRITES_ENV = "MTHANDIZI_ALLOW_REPO_WRITES"

# Directories inside the tree that tooling must stay free to write.
_WRITABLE_TREE_PREFIXES = (
    ".git",
    ".venv",
    ".venv-security",
    ".venv-publication",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
)
_WRITABLE_DIR_NAMES = frozenset({"__pycache__"})


class RestrictedPathError(RuntimeError):
    """Raised when a test touches locked material or writes into the tree."""


def _restricted_message(kind: str, path: str, env_var: str, why: str) -> str:
    return (
        f"{kind} blocked by tests/_restricted_guard.py: {path}\n"
        f"  reason: {why}\n"
        f"  If this access is genuinely required, run the restricted tier\n"
        f"  explicitly and record why:  {env_var}=1 <command>\n"
        f"  See CLAUDE.md and docs/research/MTHANDIZI_TOKENIZER_DECISION_LOG.md"
        f" (D-0021, D-0022)."
    )


def _relative_to_repo(path: str) -> Path | None:
    """Return the repo-relative path, or None when the path is outside the tree."""
    try:
        resolved = Path(os.fspath(path)).resolve()
    except (OSError, ValueError, TypeError):
        return None
    try:
        return resolved.relative_to(REPO_ROOT)
    except ValueError:
        return None


def is_restricted_read(path) -> tuple[bool, str]:
    """Is this path locked morphology-holdout or LM-test material?"""
    rel = _relative_to_repo(path)
    if rel is None:
        return (False, "")
    parts = rel.parts
    posix = rel.as_posix()

    if (
        len(parts) >= 3
        and parts[0] == "data"
        and parts[1] == "research"
        and parts[2].startswith("morphology_benchmark_")
        and "locked" in parts
    ):
        return (True, "sealed morphology holdout (metadata included) is locked")

    if len(parts) >= 2 and parts[0] == "data" and parts[1] == "splits":
        if "test" in parts:
            return (True, "LM test split is procedurally locked")
        if rel.name == "test_documents.jsonl":
            return (True, "LM test split metadata is procedurally locked")

    if parts and parts[0] == "data" and rel.name == "test_metrics.json":
        return (True, "tokenizer LM-test metrics are procedurally locked")

    if posix.endswith("/holdout_payload.sealed.json"):
        return (True, "sealed holdout payload is locked")

    return (False, "")


def is_protected_write(path) -> tuple[bool, str]:
    """Would writing here mutate the tracked working tree?"""
    rel = _relative_to_repo(path)
    if rel is None:
        return (False, "")
    parts = rel.parts
    if not parts:
        return (False, "")
    if parts[0] in _WRITABLE_TREE_PREFIXES:
        return (False, "")
    if _WRITABLE_DIR_NAMES.intersection(parts):
        return (False, "")
    return (
        True,
        "tests must write to a temporary directory, never the frozen tree "
        "(a broad test run silently rewrote tracked reports on 2026-12-09)",
    )


def _allowed(env_var: str) -> bool:
    return os.environ.get(env_var, "") == "1"


def _check_read(path) -> None:
    if _allowed(ALLOW_RESTRICTED_ENV):
        return
    restricted, why = is_restricted_read(path)
    if restricted:
        raise RestrictedPathError(
            _restricted_message("Read", str(path), ALLOW_RESTRICTED_ENV, why)
        )


def _check_write(path) -> None:
    if _allowed(ALLOW_REPO_WRITES_ENV):
        return
    protected, why = is_protected_write(path)
    if protected:
        raise RestrictedPathError(
            _restricted_message("Write", str(path), ALLOW_REPO_WRITES_ENV, why)
        )


def _mode_writes(mode: str) -> bool:
    return any(ch in mode for ch in ("w", "a", "x", "+"))


_WRITE_FLAGS = (
    os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
)

_installed = False
_originals: dict[str, object] = {}


def install() -> bool:
    """Patch the file-access surface. Idempotent; returns True when it patched."""
    global _installed
    if _installed:
        return False

    _originals["open"] = builtins.open
    _originals["os_open"] = os.open
    _originals["path_open"] = pathlib.Path.open
    _originals["read_text"] = pathlib.Path.read_text
    _originals["read_bytes"] = pathlib.Path.read_bytes
    _originals["write_text"] = pathlib.Path.write_text
    _originals["write_bytes"] = pathlib.Path.write_bytes
    _originals["os_rename"] = os.rename
    _originals["os_replace"] = os.replace
    _originals["path_rename"] = pathlib.Path.rename
    _originals["path_replace"] = pathlib.Path.replace
    _originals["os_remove"] = os.remove
    _originals["os_unlink"] = os.unlink
    _originals["os_rmdir"] = os.rmdir
    _originals["path_unlink"] = pathlib.Path.unlink
    _originals["path_rmdir"] = pathlib.Path.rmdir
    _originals["rmtree"] = shutil.rmtree

    real_open = _originals["open"]
    real_os_open = _originals["os_open"]
    real_path_open = _originals["path_open"]
    real_read_text = _originals["read_text"]
    real_read_bytes = _originals["read_bytes"]
    real_write_text = _originals["write_text"]
    real_write_bytes = _originals["write_bytes"]
    real_os_rename = _originals["os_rename"]
    real_os_replace = _originals["os_replace"]
    real_path_rename = _originals["path_rename"]
    real_path_replace = _originals["path_replace"]
    real_os_remove = _originals["os_remove"]
    real_os_unlink = _originals["os_unlink"]
    real_os_rmdir = _originals["os_rmdir"]
    real_path_unlink = _originals["path_unlink"]
    real_path_rmdir = _originals["path_rmdir"]
    real_rmtree = _originals["rmtree"]

    def guarded_open(file, mode="r", *args, **kwargs):
        if isinstance(file, (str, bytes, os.PathLike)):
            if _mode_writes(mode):
                _check_write(file)
            else:
                _check_read(file)
        return real_open(file, mode, *args, **kwargs)

    def guarded_os_open(path, flags, *args, **kwargs):
        if isinstance(path, (str, bytes, os.PathLike)):
            if flags & _WRITE_FLAGS:
                _check_write(path)
            else:
                _check_read(path)
        return real_os_open(path, flags, *args, **kwargs)

    def guarded_path_open(self, mode="r", *args, **kwargs):
        if _mode_writes(mode):
            _check_write(self)
        else:
            _check_read(self)
        return real_path_open(self, mode, *args, **kwargs)

    def guarded_read_text(self, *args, **kwargs):
        _check_read(self)
        return real_read_text(self, *args, **kwargs)

    def guarded_read_bytes(self, *args, **kwargs):
        _check_read(self)
        return real_read_bytes(self, *args, **kwargs)

    def guarded_write_text(self, *args, **kwargs):
        _check_write(self)
        return real_write_text(self, *args, **kwargs)

    def guarded_write_bytes(self, *args, **kwargs):
        _check_write(self)
        return real_write_bytes(self, *args, **kwargs)

    def guarded_os_rename(src, dst, *args, **kwargs):
        _check_write(dst)
        return real_os_rename(src, dst, *args, **kwargs)

    def guarded_os_replace(src, dst, *args, **kwargs):
        _check_write(dst)
        return real_os_replace(src, dst, *args, **kwargs)

    def guarded_path_rename(self, target):
        _check_write(target)
        return real_path_rename(self, target)

    def guarded_path_replace(self, target):
        _check_write(target)
        return real_path_replace(self, target)

    def _check_delete(path, dir_fd) -> None:
        # With dir_fd the path is relative to a directory descriptor and cannot
        # be resolved here. shutil.rmtree is guarded at its root instead, so
        # fd-relative deletions occur only inside an already-approved tree.
        if dir_fd is None:
            _check_write(path)

    def guarded_os_remove(path, *, dir_fd=None):
        _check_delete(path, dir_fd)
        return real_os_remove(path, dir_fd=dir_fd)

    def guarded_os_unlink(path, *, dir_fd=None):
        _check_delete(path, dir_fd)
        return real_os_unlink(path, dir_fd=dir_fd)

    def guarded_os_rmdir(path, *, dir_fd=None):
        _check_delete(path, dir_fd)
        return real_os_rmdir(path, dir_fd=dir_fd)

    def guarded_path_unlink(self, missing_ok=False):
        _check_write(self)
        return real_path_unlink(self, missing_ok=missing_ok)

    def guarded_path_rmdir(self):
        _check_write(self)
        return real_path_rmdir(self)

    def guarded_rmtree(path, *args, **kwargs):
        _check_write(path)
        return real_rmtree(path, *args, **kwargs)

    builtins.open = guarded_open
    os.open = guarded_os_open
    pathlib.Path.open = guarded_path_open
    pathlib.Path.read_text = guarded_read_text
    pathlib.Path.read_bytes = guarded_read_bytes
    pathlib.Path.write_text = guarded_write_text
    pathlib.Path.write_bytes = guarded_write_bytes
    os.rename = guarded_os_rename
    os.replace = guarded_os_replace
    pathlib.Path.rename = guarded_path_rename
    pathlib.Path.replace = guarded_path_replace
    os.remove = guarded_os_remove
    os.unlink = guarded_os_unlink
    os.rmdir = guarded_os_rmdir
    pathlib.Path.unlink = guarded_path_unlink
    pathlib.Path.rmdir = guarded_path_rmdir
    shutil.rmtree = guarded_rmtree

    _installed = True
    return True


def uninstall() -> None:
    """Restore the real file-access surface (used by the guard's own tests)."""
    global _installed
    if not _installed:
        return
    builtins.open = _originals["open"]
    os.open = _originals["os_open"]
    pathlib.Path.open = _originals["path_open"]
    pathlib.Path.read_text = _originals["read_text"]
    pathlib.Path.read_bytes = _originals["read_bytes"]
    pathlib.Path.write_text = _originals["write_text"]
    pathlib.Path.write_bytes = _originals["write_bytes"]
    os.rename = _originals["os_rename"]
    os.replace = _originals["os_replace"]
    pathlib.Path.rename = _originals["path_rename"]
    pathlib.Path.replace = _originals["path_replace"]
    os.remove = _originals["os_remove"]
    os.unlink = _originals["os_unlink"]
    os.rmdir = _originals["os_rmdir"]
    pathlib.Path.unlink = _originals["path_unlink"]
    pathlib.Path.rmdir = _originals["path_rmdir"]
    shutil.rmtree = _originals["rmtree"]
    _installed = False


def status() -> dict[str, object]:
    return {
        "installed": _installed,
        "repo_root": str(REPO_ROOT),
        "restricted_reads_allowed": _allowed(ALLOW_RESTRICTED_ENV),
        "repo_writes_allowed": _allowed(ALLOW_REPO_WRITES_ENV),
    }
