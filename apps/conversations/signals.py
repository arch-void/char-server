import logging

from django.db.models.signals import post_delete, post_save, pre_save
from django.dispatch import receiver

from apps.conversations.models import Message
from apps.conversations.utils import get_knowledge_entry_text
from apps.embeddings.utils import get_embedding

logger = logging.getLogger(__name__)


@receiver(pre_save, sender=Message)
def pre_save_message(sender, instance: Message, **kwargs):
    # if hasattr(instance, "_dirty"):
    #     return

    raw_text = instance.text
    char = instance.char

    if hasattr(instance, "knowledge_entry"):
        knowledge_entry = instance.knowledge_entry
        formatted_text = get_knowledge_entry_text(raw_text, char.display_name)
        knowledge_entry.text = formatted_text
        knowledge_entry.embedding = get_embedding(raw_text)
        knowledge_entry.save()

    # try:
    #     instance._dirty = True
    #     instance.save()
    # finally:
    #     del instance._dirty
