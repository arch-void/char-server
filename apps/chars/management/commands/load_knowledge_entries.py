import re

from django.conf import settings
from django.core.management.base import BaseCommand

from apps.chars.models import Char
from apps.conversations.prompts.constants import CHAR_BASIC_FIELDS
from apps.embeddings.models import KnowledgeEntry
from apps.embeddings.utils import get_embedding
from settings.settings import USERNAME


class Command(BaseCommand):
    help = "Create knowledge entries"

    def add_arguments(self, parser):
        parser.add_argument(
            "-s", "--scenario", action="store_true", help="Load Scenario"
        )
        parser.add_argument("-b", "--bio", action="store_true", help="Load Bio")
        parser.add_argument(
            "-l", "--l-scenario", action="store_true", help="Load L Scenario"
        )

    def handle(self, *args, **options):
        scenario = options["scenario"]
        bio = options["bio"]
        l_scenario = options["l_scenario"]

        print(f"{scenario=} {bio=} {l_scenario=}")

        def call_scenario():
            self.load_scenario("scenario.txt")
            self.stdout.write(self.style.SUCCESS(f"Finished creating scenario entries"))

        def call_char_info():
            self.load_char_info()
            self.stdout.write(
                self.style.SUCCESS(f"Finished creating char info entries")
            )

        def call_l_scenario():
            self.load_scenario("l_scenario.txt")
            self.stdout.write(
                self.style.SUCCESS(f"Finished creating l-scenario entries")
            )

        if scenario:
            call_scenario()

        if bio:
            call_char_info()

        if l_scenario:
            call_l_scenario()

        if not scenario and not bio and not l_scenario:
            call_scenario()
            call_char_info()
            call_l_scenario()

    def load_char_info(self):
        import os
        import json

          # Path to the static directory containing JSON files
        json_dir = os.path.join(settings.BASE_DIR, "static", "chars")

        chars = []
        # Loop through each JSON file in the directory
        for filename in os.listdir(json_dir):
            if filename.endswith(".json"):
                with open(os.path.join(json_dir, filename), "r") as file:
                    data = json.load(file)
                    chars.append(Char(
                        name=data["name"],
                        display_name=data["display_name"],
                        age=data["age"],
                        branch=data["branch"],
                        biography=data["biography"],
                        appearance=data["appearance"],
                        attire=data["attire"],
                        personality=data["personality"],
                        role=data["role"],
                        voice=data["voice"],
                        eye_color=data["eye_color"],
                        hair_color=data["hair_color"],
                        hair_description=data["hair_description"],
                    ))

        entries = []
        for char in chars:
            entries.extend(self.generate_char_info_entries(char))
            entries.extend(self.generate_char_bio_entries(char))
            self.stdout.write(
                self.style.SUCCESS(f"Created {char.display_name} bio entries")
            )

        KnowledgeEntry.objects.bulk_create(entries)

    def generate_char_info_entries(self, char):
        entries = []
        for field_name in CHAR_BASIC_FIELDS:
            value = getattr(char, field_name)

            verb, suffix = "", ""

            match field_name:
                case "age":
                    verb = "is"
                    suffix = "years old"
                case "appearance":
                    verb = "is"
                case "attire":
                    verb = "wears"
                case "eye_color":
                    verb = "has"
                    suffix = "eyes"
                case "hair_color":
                    verb = "has"
                    suffix = "hair"
                case "role":
                    verb = "is the"
                case "location":
                    verb = "is usually at"

            entry_value = f"{char.display_name} {verb} {value} {suffix}"

            if not self.entry_exists(entry_value):
                embedding = get_embedding(entry_value)
                entry = KnowledgeEntry(embedding=embedding, text=entry_value)
                entries.append(entry)

        return entries

    def generate_char_bio_entries(self, char):
        entries = []

        data = char.biography
        lines = re.split(r"\n{1,2}", data)
        for line in lines:
            text = line.replace("{{user}}", USERNAME).replace(
                "{{char}}", char.display_name
            )

            if not self.entry_exists(text):
                embedding = get_embedding(text)
                entry = KnowledgeEntry(embedding=embedding, text=text)
                entries.append(entry)

        return entries

    def load_scenario(self, scenario_filename):
        import os

        file_dir = "static/"

        entries = []

        # Iterate through each file in the directory
        for filename in os.listdir(file_dir):
            if filename == scenario_filename:
                with open(os.path.join(file_dir, filename)) as file:
                    data = file.read()
                    lines = re.split(r"\n{1,2}", data)

                    entries.extend(self.generate_scenario_entries(lines))

        KnowledgeEntry.objects.bulk_create(entries)

    def generate_scenario_entries(self, lines):
        entries = []

        for line in lines:
            text = line.replace("{{user}}", USERNAME)

            if not self.entry_exists(line):
                embedding = get_embedding(text)
                entry = KnowledgeEntry(embedding=embedding, text=text)
                entries.append(entry)
                self.stdout.write(self.style.SUCCESS(f"Created {line[:6]} entries"))

        return entries

    def entry_exists(self, text):
        return KnowledgeEntry.objects.filter(text=text).exists()
