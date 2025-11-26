from django.core.management.base import BaseCommand

from apps.embeddings.models import KnowledgeEntry


class Command(BaseCommand):
    help = "Delete knowledge entries"

    def handle(self, *args, **options):
        KnowledgeEntry.objects.all().delete()
