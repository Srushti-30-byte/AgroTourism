from rest_framework import serializers
from .models import Media


class MediaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Media
        fields = "__all__"

    def validate_file(self, value):
        if value.content_type.startswith("image/") or value.content_type.startswith(
            "video/"
        ):
            return value
        raise serializers.ValidationError("Only image and video files are allowed.")
