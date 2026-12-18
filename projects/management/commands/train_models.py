
import os
import joblib
import numpy as np
import pandas as pd

from datetime import datetime
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.conf import settings

from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

from projects.estimation_service import (
    build_training_data,
    build_estimator,
    NUMERIC_FEATURES,
    CATEGORICAL_FEATURES,
)

from projects.models import ModelVersion


class Command(BaseCommand):
    help = "Train, evaluate, and save a new model version."

    def handle(self, *args, **options):
        try:
            X, y, projects = build_training_data()

            X_train, X_test, y_train, y_test = train_test_split(
                X,
                y,
                test_size=0.20,
                random_state=42
            )

            model = build_estimator()
            model.fit(X_train, y_train)

            predictions = model.predict(X_test)

            actual = np.array(y_test, dtype=float)
            predicted = np.array(predictions, dtype=float)

            errors = np.abs(actual - predicted)

            mae = mean_absolute_error(actual, predicted)

            nonzero = actual != 0

            if nonzero.any():
                mmre = np.mean(
                    errors[nonzero] / actual[nonzero]
                )
            else:
                mmre = 0.0

            pred25 = np.mean(
                errors <= 0.25 * actual
            )

            radius = float(np.quantile(errors, 0.80))

            lower = np.maximum(0, predicted - radius)
            upper = predicted + radius

            coverage = np.mean(
                (actual >= lower) & (actual <= upper)
            )

            mean_error = float(
                np.mean(predicted - actual)
            )

            feature_stats = {}

            for feature in NUMERIC_FEATURES:
                values = pd.to_numeric(
                    X[feature],
                    errors="coerce"
                ).dropna()

                feature_stats[feature] = {
                    "mean": float(values.mean()) if len(values) else 0.0,
                    "std": float(values.std()) if len(values) > 1 else 0.0,
                }

            for feature in CATEGORICAL_FEATURES:
                values = X[feature].fillna("Unknown").astype(str)

                feature_stats[feature] = {
                    "frequencies": values.value_counts(
                        normalize=True
                    ).to_dict()
                }

            version = datetime.now().strftime(
                "random-forest-%Y%m%d-%H%M%S"
            )

            artifact_dir = Path(settings.BASE_DIR) / "artifacts"
            artifact_dir.mkdir(parents=True, exist_ok=True)

            artifact_path = artifact_dir / f"{version}.joblib"

            joblib.dump(
                {
                    "model": model,
                    "version": version,
                    "features": list(X.columns),
                    "interval_radius": radius,
                },
                artifact_path
            )

            ModelVersion.objects.create(
                version=version,
                mae=float(mae),
                mmre=float(mmre),
                pred25=float(pred25),
                coverage=float(coverage),
                mean_error=mean_error,
                training_samples=len(X_train),
                test_samples=len(X_test),
                feature_stats=feature_stats,
                artifact_path=str(artifact_path),
            )

            self.stdout.write(
                self.style.SUCCESS(
                    f"Model trained successfully: {version}"
                )
            )

            self.stdout.write(f"Training samples: {len(X_train)}")
            self.stdout.write(f"Test samples: {len(X_test)}")
            self.stdout.write(f"MAE: {mae:.4f}")
            self.stdout.write(f"MMRE: {mmre:.4f}")
            self.stdout.write(f"Pred(25): {pred25:.4f}")
            self.stdout.write(f"Coverage: {coverage:.4f}")
            self.stdout.write(f"Saved model: {artifact_path}")

        except Exception as error:
            raise CommandError(
                f"Model training failed: {error}"
            )
