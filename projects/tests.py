from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from unittest.mock import patch

from projects.models import Project, Estimate


class EstimateAPITests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.valid_payload = {
            "name": "Test Project",
            "features": {
                "pages": 10,
                "user_roles": 2,
                "payments": True,
                "integrations": 1,
                "platforms": "web",
                "ai_features": False,
            }
        }

        self.mock_result = {
            "low": 5.0,
            "expected": 7.0,
            "high": 9.0,
            "unit": "weeks",
            "model_version": "test-model-v1",
            "data_note": "Test estimate",
            "top_drivers": [
                {"feature": "pages", "importance": 0.5}
            ],
            "similar_projects": [
                {
                    "name": "Past Project",
                    "distance": 1,
                    "actual_effort_weeks": 6.0
                }
            ]
        }

    @patch("projects.views.estimate_project")
    def test_valid_request_returns_estimate(self, mock_estimate):
        mock_estimate.return_value = self.mock_result

        response = self.client.post(
            "/api/estimate",
            self.valid_payload,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["expected"], 7.0)
        self.assertEqual(response.data["model_version"], "test-model-v1")

    @patch("projects.views.estimate_project")
    def test_estimate_is_saved(self, mock_estimate):
        mock_estimate.return_value = self.mock_result

        self.client.post(
            "/api/estimate",
            self.valid_payload,
            format="json"
        )

        self.assertEqual(Project.objects.count(), 1)
        self.assertEqual(Estimate.objects.count(), 1)

        saved_estimate = Estimate.objects.first()
        self.assertEqual(saved_estimate.estimated_expected, 7.0)

    def test_missing_feature_returns_error(self):
        payload = {
            "name": "Invalid Project",
            "features": {
                "pages": 10
            }
        }

        response = self.client.post(
            "/api/estimate",
            payload,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )
        self.assertIn("features", response.data)

    def test_invalid_platform_returns_error(self):
        payload = self.valid_payload.copy()
        payload["features"] = self.valid_payload["features"].copy()
        payload["features"]["platforms"] = "desktop"

        response = self.client.post(
            "/api/estimate",
            payload,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )
