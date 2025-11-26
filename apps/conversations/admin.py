from django.contrib import admin

from apps.conversations.models import Message


class MessageAdmin(admin.ModelAdmin):
    model = Message
    list_display = ("__str__",)


# class MessageInline(admin.StackedInline):
#     model = Message
#     fk_name = 'knowledge_entry'


admin.site.register(Message, MessageAdmin)
