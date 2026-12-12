
from django.core.exceptions import ValidationError
from django.test import TestCase

from projects.models import Project, Actual


class ProjectModelTests(TestCase):

    def test_project_creation(self):
        project = Project.objects.create(
            name="Test E-Commerce Project",
            features={"pages": 10, "payments": True},
            estimated_low=4.00,
            estimated_high=8.00,
            model_version="baseline-v1",
        )

        self.assertEqual(project.name, "Test E-Commerce Project")
        self.assertEqual(project.estimated_low, 4.00)
        self.assertEqual(project.estimated_high, 8.00)

    def test_project_string_representation(self):
        project = Project.objects.create(name="Website Project")

        self.assertEqual(str(project), "Website Project")

    def test_estimated_high_cannot_be_lower_than_low(self):
        project = Project(
            name="Invalid Estimate",
            estimated_low=8.00,
            estimated_high=4.00,
        )

        with self.assertRaises(ValidationError):
            project.full_clean()

    def test_actual_is_linked_to_project(self):
        project = Project.objects.create(name="Mobile App")

        actual = Actual.objects.create(
            project=project,
            effort_weeks=6.00,
        )

        self.assertEqual(actual.project, project)
        self.assertEqual(project.actuals.count(), 1)

    def test_actual_string_representation(self):
        project = Project.objects.create(name="Payment System")

        actual = Actual.objects.create(
            project=project,
            effort_weeks=5.00,
        )

        self.assertEqual(
            str(actual),
            "Payment System - 5.00 weeks"
        )
