#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit & Empirical Regression Tests for Zhuque Microscope V6.0.
Run via:
  python3 -m unittest discover -s tests -v
"""

import math
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from engine.zhuque_fusion_audit import analyze_slice, build_atomic_windows, extract_line_paras


def exact_zhuque_softmax_confidence(odd_blocks: list[float]) -> float:
    """Source-code exact closed-form formula verified across 33 multi-window API runs (|err| <= 0.00018)."""
    k = len(odd_blocks)
    if k == 0:
        return 0.0
    if k == 1:
        return odd_blocks[0]
    if all(b < 0.50 for b in odd_blocks):
        return sum(odd_blocks) / k
    denom = sum(math.exp(b) for b in odd_blocks)
    numer = sum(math.exp(b) for b in odd_blocks if b >= 0.50)
    return min(0.9999, numer / denom)


class TestWhiteBoxMathematics(unittest.TestCase):
    def test_k2_paired_deconvolution_identity(self):
        """Verify exact K=2 forward convolution & inverse recurrence b_k = 2*p_k - b_{k-1}."""
        raw_blocks = [0.0305, 0.1419, 0.0429, 0.0912, 0.0877, 0.0285]
        n = len(raw_blocks) + 1
        p = [0.0] * n
        p[0] = raw_blocks[0]
        p[-1] = raw_blocks[-1]
        for i in range(1, n - 1):
            p[i] = 0.5 * (raw_blocks[i - 1] + raw_blocks[i])

        recovered = [p[0]]
        for idx in range(1, n - 1):
            recovered.append(2.0 * p[idx] - recovered[-1])

        for b_true, b_rec in zip(raw_blocks, recovered):
            self.assertAlmostEqual(b_true, b_rec, places=9)
        self.assertAlmostEqual(recovered[-1], p[-1], places=9)

    def test_exact_softmax_confidence_closed_form(self):
        """Verify exact closed-form softmax_confidence against 10 live EdgeOne API ground-truth vectors."""
        live_vectors = [
            ([0.0305, 0.0429, 0.0877, 0.0285, 0.0313], 0.0442),
            ([0.7930, 0.0306], 0.6819),
            ([0.0305, 0.7931], 0.6819),
            ([0.7930, 0.0306, 0.0218], 0.5184),
            ([0.7930, 0.0306, 0.0218, 0.0854], 0.4129),
            ([0.7930, 0.5796], 0.9999),
            ([0.7930, 0.5796, 0.0306], 0.7949),
            ([0.7930, 0.2512], 0.6322),
            ([0.9932, 0.0232], 0.7251),
            ([0.4430, 0.7868, 0.5762, 0.1068, 0.1154], 0.5118),
        ]
        for odd_b, official_sm in live_vectors:
            pred = round(exact_zhuque_softmax_confidence(odd_b), 4)
            self.assertAlmostEqual(pred, official_sm, delta=0.0002)

    def test_clean_orthography_specimen_passes_strict(self):
        """Verify full-length 14,624c clean-orthography novel & modern urban suspense rewrite pass --strict."""
        for fname in ("seizi_v6_clean_orthography.md", "urban_suspense_v6_clean.md"):
            specimen = ROOT / "benchmarks/specimens" / fname
            res = subprocess.run(
                [sys.executable, str(ROOT / "engine/zhuque_fusion_audit.py"), "--strict", str(specimen)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 0, msg=f"Failed on {fname}:\n" + res.stdout + res.stderr)

    def test_legacy_and_raw_ai_specimens_are_blocked(self):
        """Verify Gen-2 anti-humanizer trap excerpt and raw AI urban draft are strictly blocked (Exit Code 1)."""
        for fname in ("v4b_legacy_crash_excerpt.md", "urban_suspense_raw_ai.md"):
            trap = ROOT / "benchmarks/specimens" / fname
            res = subprocess.run(
                [sys.executable, str(ROOT / "engine/zhuque_fusion_audit.py"), "--strict", str(trap)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(res.returncode, 1, msg=f"Expected block on {fname}")


if __name__ == "__main__":
    unittest.main()
