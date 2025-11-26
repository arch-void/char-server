from django.contrib import admin

from apps.chars.models import Char


class CharAdmin(admin.ModelAdmin):
    model = Char
    list_display = ("__str__",)


admin.site.register(Char, CharAdmin)
