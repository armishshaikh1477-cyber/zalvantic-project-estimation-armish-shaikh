
"""Tests for conformal prediction intervals."""

import pytest

from src.prediction_intervals import conformal_quantile


def test_conformal_quantile_basic():
    residuals = [1, 2, 3, 4, 5]

    result = conformal_quantile(residuals, coverage=0.50)

    assert result == 3


def test_conformal_quantile_80_percent():
    residuals = list(range(1, 11))

    result = conformal_quantile(residuals, coverage=0.80)

    assert result == 9


def test_invalid_coverage_zero():
    with pytest.raises(ValueError):
        conformal_quantile([1, 2, 3], coverage=0)


def test_invalid_coverage_one():
    with pytest.raises(ValueError):
        conformal_quantile([1, 2, 3], coverage=1)


def test_empty_calibration_residuals():
    with pytest.raises(ValueError):
        conformal_quantile([], coverage=0.80)


def test_non_finite_residuals():
    with pytest.raises(ValueError):
        conformal_quantile([1, float("nan"), 3], coverage=0.80)
