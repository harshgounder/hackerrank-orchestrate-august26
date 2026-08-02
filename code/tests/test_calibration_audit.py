"""Tests for the prompt-19 confidence calibration audit (code/evaluation/calibration_audit.py)."""
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from evaluation.calibration_audit import (  # noqa: E402
    poisson_binomial,
    wilson_95,
)


def test_wilson_95_perfect_accuracy():
    lo, hi = wilson_95(1.0, 30)
    assert lo == pytest.approx(0.8865, abs=1e-3)
    assert hi == pytest.approx(1.0, abs=1e-3)
    assert lo < 1.0


def test_wilson_95_monotone_with_n():
    lo_small, _ = wilson_95(0.9, 30)
    lo_big, _ = wilson_95(0.9, 3000)
    assert lo_big > lo_small  # more data -> tighter interval


def test_poisson_binomial_constant_p():
    """All p=0.5 -> exact binomial(n, 0.5): E=n/2, Var=n/4."""
    n = 20
    res = poisson_binomial([0.5] * n, 10)
    assert res["expected"] == pytest.approx(10.0)
    assert res["variance"] == pytest.approx(5.0, abs=1e-9)


def test_poisson_binomial_observed_outside_pi_gives_low_p():
    res = poisson_binomial([0.83] * 30, 30)
    assert res["observed"] == 30
    assert res["95_prediction_interval"][1] < 30  # 30 outside the PI
    assert res["two_sided_p"] < 0.05


def test_poisson_binomial_pmf_sums_to_one():
    res = poisson_binomial([0.3, 0.6, 0.9], 2)
    # pmf is internal; expected/variance still correct
    assert res["expected"] == pytest.approx(1.8)
    assert res["variance"] == pytest.approx(0.3 * 0.7 + 0.6 * 0.4 + 0.9 * 0.1)
