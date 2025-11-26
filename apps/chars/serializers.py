from rest_framework import serializers

from .models import Char


class CharReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Char
        fields = ("id", "name", "display_name")


class CharWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Char
        fields = ("id",)


class CharToRespondSerializer(serializers.Serializer):
    text = serializers.CharField(allow_blank=True)
