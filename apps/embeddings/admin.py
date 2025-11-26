from django.contrib import admin

# from apps.conversations.admin import MessageInline
from apps.embeddings.models import KnowledgeEntry


class KnowledgeEntryAdmin(admin.ModelAdmin):
    model = KnowledgeEntry
    list_display = ("__str__",)
    # inlines = [MessageInline]


# Register your models here.
admin.site.register(KnowledgeEntry, KnowledgeEntryAdmin)
