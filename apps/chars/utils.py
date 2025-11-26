from apps.chars.models import Char


def get_char_by_display_name(display_name):
    return Char.objects.filter(display_name=display_name).first()