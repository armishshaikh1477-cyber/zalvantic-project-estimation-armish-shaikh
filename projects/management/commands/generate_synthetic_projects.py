
import random

from django.core.management.base import BaseCommand
from projects.models import Project, Actual


class Command(BaseCommand):
    help = "Generate synthetic Zalvantic-style projects and actual effort records."

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=20,
            help="Number of synthetic projects to generate."
        )
        parser.add_argument(
            "--seed",
            type=int,
            default=42,
            help="Random seed for repeatable synthetic data."
        )

    def handle(self, *args, **options):
        count = options["count"]
        seed = options["seed"]

        if count < 1:
            self.stdout.write(
                self.style.ERROR("Count must be at least 1.")
            )
            return

        rng = random.Random(seed)

        feature_options = {
            "pages": [5, 10, 15, 20, 30],
            "user_roles": [1, 2, 3, 4, 5],
            "payments": [True, False],
            "integrations": [0, 1, 2, 3, 5],
            "platforms": ["web", "mobile", "both"],
            "ai_features": [True, False],
        }

        created_projects = 0
        created_actuals = 0

        for number in range(1, count + 1):
            name = f"Synthetic Project {number:03d}"

            features = {
                key: rng.choice(values)
                for key, values in feature_options.items()
            }

            estimated_low = rng.randint(2, 8)
            estimated_high = estimated_low + rng.randint(2, 8)

            project, created = Project.objects.update_or_create(
                name=name,
                defaults={
                    "features": features,
                    "estimated_low": estimated_low,
                    "estimated_high": estimated_high,
                    "model_version": "synthetic-v1",
                },
            )

            if created:
                created_projects += 1

            # Add one synthetic actual effort record if none exists.
            if not project.actuals.exists():
                effort = rng.randint(
                    estimated_low,
                    estimated_high
                )

                Actual.objects.create(
                    project=project,
                    effort_weeks=effort,
                )
                created_actuals += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Processed {count} synthetic projects."
            )
        )
        self.stdout.write(
            f"New projects created: {created_projects}"
        )
        self.stdout.write(
            f"New actual records created: {created_actuals}"
        )
        self.stdout.write(
            "All generated records are synthetic demonstration data."
        )
