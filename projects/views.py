
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render

from projects.serializers import EstimateRequestSerializer
from projects.estimation_service import estimate_project
from projects.models import Project, Estimate, ModelVersion


@api_view(["POST"])
def estimate_api(request):
    """Accept project details and return an effort estimate."""

    serializer = EstimateRequestSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    name = serializer.validated_data["name"]
    features = serializer.validated_data["features"]

    try:
        result = estimate_project(features)

        project, _ = Project.objects.update_or_create(
            name=name,
            defaults={
                "features": features,
                "estimated_low": result["low"],
                "estimated_high": result["high"],
                "model_version": result["model_version"],
            }
        )

        Estimate.objects.create(
            project=project,
            input_features=features,
            estimated_low=result["low"],
            estimated_expected=result["expected"],
            estimated_high=result["high"],
            top_drivers=result["top_drivers"],
            similar_projects=result["similar_projects"],
            model_version=result["model_version"],
        )

        return Response(result, status=status.HTTP_200_OK)

    except ValueError as error:
        return Response(
            {"error": str(error)},
            status=status.HTTP_400_BAD_REQUEST
        )


def calibration_dashboard(request):
    """Display model performance across training versions."""

    versions = list(
        ModelVersion.objects.order_by("created_at").values(
            "version",
            "mae",
            "mmre",
            "pred25",
            "coverage",
            "training_samples",
            "test_samples",
        )
    )

    context = {"versions": versions}

    return render(
        request,
        "projects/calibration.html",
        context
    )