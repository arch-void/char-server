from django.core.management.base import BaseCommand

from apps.conversations.models import Message


class Command(BaseCommand):
    help = "Delete messages and associated knowledge entries"

    def handle(self, *args, **options):
        Message.objects.all().delete()
