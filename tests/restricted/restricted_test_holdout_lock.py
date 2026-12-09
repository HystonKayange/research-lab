#!/usr/bin/env python3
"""Holdout-lock tests that necessarily touch sealed morphology metadata.

These three tests were moved out of ``tests/test_morphology_benchmark.py``
because they read ``data/research/morphology_benchmark_v0.1/locked/``. Their
intent is legitimate -- they verify that the seal hides surface forms and that
release refuses without flags -- but running them reads holdout metadata, which
the research protocol restricts. Running them under broad test discovery caused
the incidents recorded as D-0021 (2026-11-11) and D-0022 (2026-12-09, pending).

Two independent mechanisms keep them out of ordinary runs:

1. This directory has no ``__init__.py`` and the filename matches neither
   unittest's ``test*.py`` nor pytest's ``test_*.py`` / ``*_test.py`` patterns,
   so default discovery never collects it.
2. Every test below skips unless ``MTHANDIZI_ALLOW_RESTRICTED=1`` is set.

Run deliberately, and only with a recorded reason:

    MTHANDIZI_ALLOW_RESTRICTED=1 python3 tests/restricted/restricted_test_holdout_lock.py

Reading holdout metadata is a protocol event. Note it in the decision log if it
happens outside a sanctioned lock-verification run.
"""

from __future__ import annotations

import json
import os
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "tokenizers"))

import release_morphology_holdout as rel  # noqa: E402

ALLOW_ENV = "MTHANDIZI_ALLOW_RESTRICTED"
LOCKED = REPO / "data/research/morphology_benchmark_v0.1/locked"

# The only locked files this tier is permitted to open. Both are metadata about
# the seal. The sealed payload and its checksums are deliberately absent: no
# test may decode or hash the holdout items themselves.
MANIFEST_NAME = "holdout_manifest.json"
MARKER_NAME = "RELEASE_BLOCKED"
TOUCHED_LOCKED_FILES = (MANIFEST_NAME, MARKER_NAME)


def _opt_in() -> bool:
    return os.environ.get(ALLOW_ENV, "") == "1"


@unittest.skipUnless(
    _opt_in(), f"restricted tier: set {ALLOW_ENV}=1 to verify the holdout lock"
)
class TestHoldoutLock(unittest.TestCase):
    """Verifies the lock itself. Reads sealed metadata; never decodes payload."""

    def test_release_refused_without_flags(self) -> None:
        rc = rel.main(["--repo-root", str(REPO), "--status-only"])
        # status-only ok even if missing
        self.assertIn(rc, (0, 1))
        rc2 = rel.main(["--repo-root", str(REPO)])
        self.assertEqual(rc2, 2)

    def test_locked_manifest_hides_surfaces_if_present(self) -> None:
        man = LOCKED / MANIFEST_NAME
        if not man.is_file():
            self.skipTest("benchmark not built")
        m = json.loads(man.read_text(encoding="utf-8"))
        self.assertTrue(m.get("release_blocked"))
        self.assertIn("n_items", m)
        self.assertIn("category_distribution_candidate_strata", m)
        # no surface_form list
        self.assertNotIn("surface_forms", m)
        for ref in m.get("line_refs_only") or []:
            self.assertIn("surface_sha256", ref)
            self.assertNotIn("surface_form", ref)

    def test_release_blocked_file(self) -> None:
        p = LOCKED / MARKER_NAME
        if not p.is_file():
            self.skipTest("not built")
        text = p.read_text(encoding="utf-8")
        self.assertIn("LOCKED", text.upper())


class TestRestrictedTierIsOptIn(unittest.TestCase):
    """Always runs: proves the tier is gated and scoped to seal metadata."""

    def test_gate_matches_environment(self) -> None:
        self.assertEqual(_opt_in(), os.environ.get(ALLOW_ENV, "") == "1")

    def test_allowlist_excludes_payload_and_checksums(self) -> None:
        for name in TOUCHED_LOCKED_FILES:
            self.assertFalse(name.endswith(".sealed.json"), name)
            self.assertNotIn("checksum", name.lower(), name)
        self.assertEqual(len(TOUCHED_LOCKED_FILES), 2)


if __name__ == "__main__":
    unittest.main()
