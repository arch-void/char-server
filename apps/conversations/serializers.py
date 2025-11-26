from rest_framework import serializers

from ..chars.models import Char
from ..chars.serializers import CharReadSerializer
from .models import Message


class MessageWriteSerializer(serializers.ModelSerializer):
    char = serializers.PrimaryKeyRelatedField(queryset=Char.objects.all())
    text = serializers.CharField(allow_blank=True)
    override_protocol = serializers.BooleanField(required=False)

    class Meta:
        model = Message
        fields = ("char", "text", "override_protocol")


class MessageReadSerializer(serializers.ModelSerializer):
    char = CharReadSerializer()

    class Meta:
        model = Message
        fields = "__all__"
        depth = 1
