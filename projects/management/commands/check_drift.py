
from django.core.management.base import BaseCommand
from django.db.models import F

from projects.models import Estimate, ModelVersion


class Command(BaseCommand):
    help = "Check whether recent project features have drifted."

    def handle(self, *args, **options):
        latest_model = ModelVersion.objects.order_by("-created_at").first()

        if latest_model is None:
            self.stdout.write(
                self.style.WARNING("No trained model version found.")
            )
            return

        recent_estimates = list(
            Estimate.objects.order_by("-created_at")[:20]
        )

        if len(recent_estimates) < 5:
            self.stdout.write(
                self.style.WARNING(
                    f"Not enough estimates for drift detection. "
                    f"Found {len(recent_estimates)}; need at least 5."
                )
            )
            return

        baseline = latest_model.feature_stats
        drift_found = False

        self.stdout.write(
            f"Checking drift against model: {latest_model.version}"
        )

        for feature, stats in baseline.items():
            values = [
                estimate.input_features.get(feature)
                for estimate in recent_estimates
                if feature in estimate.input_features
                and estimate.input_features.get(feature) is not None
            ]

            if not values:
                continue

            if "mean" in stats:
                try:
                    numeric_values = [float(value) for value in values]
                except (TypeError, ValueError):
                    continue

                recent_mean = sum(numeric_values) / len(numeric_values)
                baseline_mean = stats["mean"]
                baseline_std = stats["std"]

                difference = abs(recent_mean - baseline_mean)

                if baseline_std > 0:
                    drift = difference > (2 * baseline_std)
                else:
                    drift = difference > 0

                self.stdout.write(
                    f"{feature}: training mean={baseline_mean:.2f}, "
                    f"recent mean={recent_mean:.2f}"
                )

            elif "frequencies" in stats:
                recent_frequencies = {}
                total = len(values)

                for value in values:
                    category = str(value)
                    recent_frequencies[category] = (
                        recent_frequencies.get(category, 0) + 1
                    ) / total

                categories = (
                    set(stats["frequencies"])
                    | set(recent_frequencies)
                )

                difference = max(
                    abs(
                        stats["frequencies"].get(category, 0)
                        - recent_frequencies.get(category, 0)
                    )
                    for category in categories
                )

                drift = difference > 0.20

                self.stdout.write(
                    f"{feature}: largest frequency difference="
                    f"{difference:.2f}"
                )

            else:
                continue

            if drift:
                drift_found = True
                self.stdout.write(
                    self.style.WARNING(f"Possible drift detected: {feature}")
                )

        if drift_found:
            self.stdout.write(
                self.style.WARNING("Drift check completed: possible drift found.")
            )
        else:
            self.stdout.write(
                self.style.SUCCESS("Drift check completed: no drift detected.")
            )
