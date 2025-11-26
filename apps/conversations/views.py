# Create your views here.
import logging

from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Message
from .prompts.inference import get_called_char_names
from .serializers import MessageReadSerializer, MessageWriteSerializer
from .utils import (
    create_message_knowledge_entry,
    generate_char_response,
    get_last_char_message,
    get_last_user_message,
    get_user_char
)

# Get an instance of a logger
logger = logging.getLogger(__name__)


class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all().order_by("created")

    def get_serializer_class(self):
        if self.action in ["list", "retrieve"]:
            return MessageReadSerializer
        return MessageWriteSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()

        # Retrieve and delete the related object (RelatedModel)
        related_instance = instance.knowledge_entry
        if related_instance:
            related_instance.delete()

        # Delete the MainModel instance
        instance.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        char = get_user_char()
        raw_text = serializer.validated_data.get("text")

        message_instance = serializer.save()

        create_message_knowledge_entry(raw_text, char, message_instance)

        # Custom response or additional logic after creating
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # Example of an additional action to handle receiving location, creating prompts, etc.
    @action(detail=False, methods=["post"])
    def generate(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        char = serializer.validated_data.get("char")
        text = (
            serializer.validated_data.get("text")
            or get_last_user_message()
            or get_last_char_message()
        )
        override_protocol = serializer.validated_data.get("override_protocol")

        called_char_names = get_called_char_names(text)

        print("================ tesxt", text)
        generated_text = generate_char_response(
            text, char, called_char_names, override_protocol
        )

        message_instance = Message.objects.create(
            char=char, text=generated_text
        )

        create_message_knowledge_entry(
            generated_text, char, message_instance
        )

        return Response(MessageReadSerializer(message_instance).data)
    
    @action(detail=False, methods=["delete"], url_path="delete-all")
    def delete_all(self, request, *args, **kwargs):
        messages = Message.objects.all().delete()

        return Response(status=status.HTTP_204_NO_CONTENT)
