from django.db import models
from model_utils.models import TimeStampedModel

from apps.chars.models import Char


# Create your models here.
class Message(TimeStampedModel):
    char = models.ForeignKey(Char, on_delete=models.CASCADE)
    text = models.TextField()

    def __str__(self):
        return f"{self.char} | {self.text}"
