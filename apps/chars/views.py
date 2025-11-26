from rest_framework import mixins, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from ..conversations.utils import (
    get_chars_to_respond,
    get_last_char_message,
    get_last_user_message,
)
from .models import Char
from .serializers import (
    CharReadSerializer,
    CharToRespondSerializer,
    CharWriteSerializer,
)


class CharViewSet(viewsets.ModelViewSet):
    queryset = Char.objects.all()

    def get_serializer_class(self):
        if self.action in ["list", "retrieve"]:
            return CharReadSerializer
        return CharWriteSerializer

    @action(
        detail=False,
        methods=["post"],
        serializer_class=CharToRespondSerializer,
        url_path="chars-to-respond",
    )
    def chars_to_respond(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        text = (
            serializer.validated_data.get("text")
            or get_last_user_message()
            or get_last_char_message()
        )

        inferenced_chars = get_chars_to_respond(text)

        return Response(CharReadSerializer(inferenced_chars, many=True).data)
