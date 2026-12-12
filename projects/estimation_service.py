
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from projects.models import Project


MODEL_VERSION = "synthetic-random-forest-v1"

NUMERIC_FEATURES = [
    "pages",
    "user_roles",
    "integrations",
]

CATEGORICAL_FEATURES = [
    "payments",
    "platforms",
    "ai_features",
]

ALL_FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES


def build_training_data():
    """Prepare historical synthetic project data."""

    projects = Project.objects.filter(
        actuals__isnull=False
    ).distinct()

    rows = []
    targets = []

    for project in projects:
        features = project.features or {}

        row = {
            feature: features.get(feature)
            for feature in ALL_FEATURES
        }

        actuals = list(
            project.actuals.values_list(
                "effort_weeks",
                flat=True
            )
        )

        if not actuals:
            continue

        rows.append(row)
        targets.append(float(actuals[-1]))

    if len(rows) < 5:
        raise ValueError(
            "At least five projects with actual effort are required."
        )

    return pd.DataFrame(rows), targets, list(projects)


def build_estimator():
    """Build a Random Forest estimation pipeline."""

    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])

    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipeline, NUMERIC_FEATURES),
        ("categorical", categorical_pipeline, CATEGORICAL_FEATURES),
    ])

    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", RandomForestRegressor(
            n_estimators=200,
            random_state=42,
            min_samples_leaf=2,
        )),
    ])


def estimate_project(features):
    """Estimate project effort and explain the prediction."""

    X, y, projects = build_training_data()

    model = build_estimator()
    model.fit(X, y)

    new_project = pd.DataFrame([features])
    new_project = new_project[ALL_FEATURES]

    expected = float(model.predict(new_project)[0])

    # Use training residuals as a simple demonstration interval.
    training_predictions = model.predict(X)
    residuals = [
        abs(actual - predicted)
        for actual, predicted in zip(y, training_predictions)
    ]

    radius = float(pd.Series(residuals).quantile(0.80))

    low = max(0.0, expected - radius)
    high = expected + radius

    # Extract feature importance from the fitted Random Forest.
    fitted_model = model.named_steps["model"]
    importances = fitted_model.feature_importances_

    transformed_names = (
        model.named_steps["preprocessor"].get_feature_names_out()
    )

    importance_data = sorted(
        zip(transformed_names, importances),
        key=lambda item: item[1],
        reverse=True,
    )

    top_drivers = [
        {
            "feature": str(name),
            "importance": round(float(score), 4),
        }
        for name, score in importance_data[:3]
    ]

    # Find similar projects using simple feature distance.
    similar_projects = []

    for project in projects:
        past_features = project.features or {}

        distance = 0

        for feature in ALL_FEATURES:
            new_value = features.get(feature)
            past_value = past_features.get(feature)

            if new_value != past_value:
                distance += 1

        actual = project.actuals.order_by(
            "-recorded_at"
        ).first()

        if actual:
            similar_projects.append({
                "name": project.name,
                "distance": distance,
                "actual_effort_weeks": float(
                    actual.effort_weeks
                ),
            })

    similar_projects.sort(
        key=lambda item: item["distance"]
    )

    return {
        "low": round(low, 2),
        "expected": round(expected, 2),
        "high": round(high, 2),
        "unit": "weeks",
        "model_version": MODEL_VERSION,
        "data_note": (
            "Experimental estimates trained on synthetic "
            "demonstration records. Not production-validated."
        ),
        "top_drivers": top_drivers,
        "similar_projects": similar_projects[:3],
    }
