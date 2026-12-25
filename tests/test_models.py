
"""Tests for feature preprocessing and regression models."""

import numpy as np
import pandas as pd
import pytest

from src.models import build_preprocessor, build_models


@pytest.fixture
def sample_data():
    X = pd.DataFrame({
        "pages": [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
        "user_roles": [1, 2, 2, 3, 3, 4, 4, 5, 5, 6],
        "dev_mode": [
            "organic", "embedded", "organic", "embedded",
            "organic", "embedded", "organic", "embedded",
            "organic", "embedded"
        ],
        "Language": [
            "Python", "Java", "Python", "Java", "Python",
            "Java", "Python", "Java", "Python", "Java"
        ]
    })

    y = pd.Series([5, 8, 10, 12, 15, 18, 20, 22, 25, 28])

    return X, y


def test_preprocessor_detects_numeric_and_categorical(sample_data):
    X, y = sample_data

    preprocessor = build_preprocessor(X)

    transformed = preprocessor.fit_transform(X)

    assert transformed.shape[0] == len(X)
    assert transformed.shape[1] > 0


def test_preprocessor_handles_missing_values(sample_data):
    X, y = sample_data

    X = X.copy()
    X.loc[0, "pages"] = np.nan
    X.loc[1, "dev_mode"] = None

    preprocessor = build_preprocessor(X)

    transformed = preprocessor.fit_transform(X)

    assert np.isfinite(transformed).all()


def test_preprocessor_handles_unknown_categories(sample_data):
    X, y = sample_data

    preprocessor = build_preprocessor(X)

    preprocessor.fit(X)

    new_data = X.iloc[[0]].copy()
    new_data["dev_mode"] = "new_category"

    transformed = preprocessor.transform(new_data)

    assert transformed.shape[0] == 1


def test_build_models_returns_three_models(sample_data):
    X, y = sample_data

    models = build_models(X)

    assert len(models) == 3
    assert "Ridge Regression" in models
    assert "Random Forest" in models
    assert "Gradient Boosting" in models


@pytest.mark.parametrize(
    "model_name",
    [
        "Ridge Regression",
        "Random Forest",
        "Gradient Boosting",
    ]
)
def test_models_can_fit_and_predict(sample_data, model_name):
    X, y = sample_data

    models = build_models(X)
    model = models[model_name]

    model.fit(X, y)

    predictions = model.predict(X)

    assert len(predictions) == len(y)
    assert np.isfinite(predictions).all()
