from django.db import models
from model_utils.models import TimeStampedModel
from pgvector.django import VectorField

from apps.conversations.models import Message
from apps.embeddings.constants import VECTOR_DIMENSION
from apps.chars.models import Char


# Create your models here.
class KnowledgeEntry(TimeStampedModel):
    embedding = VectorField(dimensions=VECTOR_DIMENSION, null=True)
    text = models.TextField()
    char = models.ForeignKey(
        Char, related_name="knowledge_entries", on_delete=models.CASCADE
    )

    def __str__(self):
        return self.text


class MessageKnowledgeEntry(KnowledgeEntry):
    message = models.OneToOneField(
        Message, related_name="knowledge_entry", on_delete=models.CASCADE
    )

    def __str__(self):
        return self.text
