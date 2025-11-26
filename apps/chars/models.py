from django.db import models
from model_utils.models import TimeStampedModel


class Char(TimeStampedModel):
    name = models.CharField(max_length=100)
    display_name = models.CharField(max_length=50)
    era = models.CharField(max_length=50)
    skills = models.TextField()
    key_events = models.TextField()  # Store as a JSON string or delimited text
    primary_goals_and_fears = models.TextField()
    dominant_traits = models.TextField()  # Store as a JSON string or delimited text
    voice_profile = models.TextField()
    knowledge_and_gaps = models.TextField()
    secrets_and_contradictions = models.TextField()
    metaphors_and_references = models.TextField()
    boundaries = models.TextField()

    def __str__(self):
        return self.name
