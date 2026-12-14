
from rest_framework import serializers


class EstimateRequestSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=200, required=True)
    features = serializers.JSONField(required=True)

    def validate_name(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Project name cannot be empty."
            )

        return value

    def validate_features(self, value):
        if not isinstance(value, dict):
            raise serializers.ValidationError(
                "Features must be a JSON object."
            )

        required_features = {
            "pages",
            "user_roles",
            "payments",
            "integrations",
            "platforms",
            "ai_features",
        }

        missing = required_features - value.keys()

        if missing:
            raise serializers.ValidationError(
                f"Missing required features: {', '.join(sorted(missing))}"
            )

        # Numeric features
        for feature in ["pages", "user_roles", "integrations"]:
            item = value[feature]

            if (
                isinstance(item, bool)
                or not isinstance(item, (int, float))
                or item < 0
            ):
                raise serializers.ValidationError(
                    f"{feature} must be a non-negative number."
                )

        # Boolean features
        for feature in ["payments", "ai_features"]:
            if not isinstance(value[feature], bool):
                raise serializers.ValidationError(
                    f"{feature} must be true or false."
                )

        # Platform validation
        if value["platforms"] not in ["web", "mobile", "both"]:
            raise serializers.ValidationError(
                "platforms must be web, mobile, or both."
            )

        return value
