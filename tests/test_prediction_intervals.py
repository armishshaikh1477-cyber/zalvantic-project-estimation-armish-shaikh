
"""Tests for conformal prediction intervals."""

import pytest
import pandas as pd

from src.prediction_intervals import (
    conformal_quantile,
    evaluate_prediction_intervals,
)


# Conformal quantile tests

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


# Prediction interval validation tests

def test_mismatched_X_and_y():
    X = pd.DataFrame({"feature": range(10)})
    y = pd.Series(range(9))

    with pytest.raises(ValueError):
        evaluate_prediction_intervals(X, y, "Test Dataset")


def test_too_few_projects():
    X = pd.DataFrame({"feature": range(9)})
    y = pd.Series(range(9))

    with pytest.raises(ValueError):
        evaluate_prediction_intervals(X, y, "Test Dataset")


def test_missing_target_values():
    X = pd.DataFrame({"feature": range(10)})
    y = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, None])

    with pytest.raises(ValueError):
        evaluate_prediction_intervals(X, y, "Test Dataset")
