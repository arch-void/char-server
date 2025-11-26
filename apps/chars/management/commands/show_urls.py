from django.core.management.base import BaseCommand
from django.urls import get_resolver


class Command(BaseCommand):
    help = "List all URLs in the project"

    def handle(self, *args, **options):
        resolver = get_resolver()
        url_patterns = resolver.url_patterns
        self._print_urls(url_patterns)

    def _print_urls(self, patterns, prefix=""):
        for pattern in patterns:
            if hasattr(pattern, "url_patterns"):
                self._print_urls(
                    pattern.url_patterns, prefix + pattern.pattern.regex.pattern
                )
            else:
                self.stdout.write(
                    f"{prefix}{pattern.pattern.regex.pattern} -> {pattern.callback.__module__}.{pattern.callback.__name__}"
                )
