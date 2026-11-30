
"""Split conformal prediction intervals for project effort estimation."""

import math

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from src.models import build_models


def conformal_quantile(calibration_residuals, coverage=0.80):
    """Calculate the finite-sample conformal residual quantile."""

    if not 0 < coverage < 1:
        raise ValueError("Coverage must be between 0 and 1.")

    residuals = np.asarray(calibration_residuals, dtype=float)

    if len(residuals) == 0:
        raise ValueError("Calibration residuals cannot be empty.")

    if not np.isfinite(residuals).all():
        raise ValueError("Calibration residuals must be finite.")

    n = len(residuals)
    rank = math.ceil((n + 1) * coverage)

    if rank > n:
        return float("inf")

    return float(np.sort(residuals)[rank - 1])


def evaluate_prediction_intervals(X, y, dataset_name, coverage=0.80):
    """
    Train a model, calibrate its prediction intervals,
    and evaluate coverage on a separate test set.
    """

    if len(X) != len(y):
        raise ValueError("X and y must contain the same number of rows.")

    if len(X) < 10:
        raise ValueError("At least 10 projects are required.")

    if y.isna().any():
        raise ValueError("Target values cannot contain missing values.")

    if not np.isfinite(np.asarray(y, dtype=float)).all():
        raise ValueError("Target values must be finite.")

    # Split into 60% training, 20% calibration, and 20% testing.
    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y, test_size=0.40, random_state=42
    )

    X_cal, X_test, y_cal, y_test = train_test_split(
        X_temp, y_temp, test_size=0.50, random_state=42
    )

    # Use the Gradient Boosting pipeline from Week 3.
    model = build_models(X_train)["Gradient Boosting"]
    model.fit(X_train, y_train)

    # Calculate absolute errors on the calibration set.
    calibration_predictions = model.predict(X_cal)
    calibration_residuals = np.abs(
        np.asarray(y_cal) - calibration_predictions
    )

    # Calculate the conformal interval radius.
    radius = conformal_quantile(
        calibration_residuals, coverage=coverage
    )

    # Evaluate intervals on unseen test projects.
    test_predictions = model.predict(X_test)

    lower = test_predictions - radius
    upper = test_predictions + radius

    actual = np.asarray(y_test)

    covered = (actual >= lower) & (actual <= upper)

    predictions = pd.DataFrame({
        "actual": actual,
        "predicted": test_predictions,
        "lower": lower,
        "upper": upper,
        "covered": covered,
    }, index=X_test.index)

    summary = {
        "dataset": dataset_name,
        "nominal_coverage": coverage,
        "actual_coverage": float(np.mean(covered)),
        "calibration_projects": len(X_cal),
        "test_projects": len(X_test),
        "interval_radius": radius,
        "average_interval_width": float(np.mean(upper - lower)),
    }

    return summary, predictions, model
