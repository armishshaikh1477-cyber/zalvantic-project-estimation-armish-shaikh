from django.db import models
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError


class Project(models.Model):
    name = models.CharField(max_length=200, unique=True)
    features = models.JSONField(default=dict, blank=True)

    estimated_low = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0)]
    )

    estimated_high = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0)]
    )

    model_version = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def clean(self):
        super().clean()

        if (
            self.estimated_low is not None
            and self.estimated_high is not None
            and self.estimated_high < self.estimated_low
        ):
            raise ValidationError(
                "Estimated high effort cannot be lower than estimated low effort."
            )


class Actual(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="actuals"
    )

    effort_weeks = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )

    recorded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.project.name} - {self.effort_weeks:.2f} weeks"


class Estimate(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="estimates"
    )

    input_features = models.JSONField(default=dict)

    estimated_low = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    estimated_expected = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    estimated_high = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    top_drivers = models.JSONField(default=list)
    similar_projects = models.JSONField(default=list)

    model_version = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Estimate for {self.project.name} ({self.model_version})"


class ModelVersion(models.Model):
    version = models.CharField(max_length=100, unique=True)

    # Evaluation metrics
    mae = models.FloatField()
    mmre = models.FloatField()
    pred25 = models.FloatField()

    # Prediction interval performance
    coverage = models.FloatField(default=0.0)
    mean_error = models.FloatField(default=0.0)

    # Training information
    training_samples = models.PositiveIntegerField()
    test_samples = models.PositiveIntegerField()

    # Feature statistics for drift detection
    feature_stats = models.JSONField(default=dict)

    # Saved model location
    artifact_path = models.CharField(max_length=500)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.version