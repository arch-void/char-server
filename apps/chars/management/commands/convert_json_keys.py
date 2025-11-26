# myapp/management/commands/convert_json_keys.py

import json
import os
import re

from django.conf import settings
from django.core.management.base import BaseCommand


def is_camel_case(s):
    # Check if the string contains any uppercase letters
    if re.search("[A-Z]", s):
        # Check if the string contains any whitespace
        if re.search(r"\s", s):
            return False  # If it has whitespace, it's not camelCase
        else:
            # Check if the string has consecutive uppercase letters
            if re.search(r"[A-Z]{2,}", s):
                return (
                    False  # If it has consecutive uppercase letters, it's not camelCase
                )
            else:
                return True  # If it passes all checks, it's camelCase
    else:
        return False  # If it doesn't have any uppercase letters, it's not camelCase


def camel_to_snake(name):
    """
    Convert camelCase to snake_case.
    """
    s1 = re.sub("(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub("([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def convert_keys(obj):
    """
    Recursively convert keys of a dictionary from camelCase to snake_case if they are in camelCase format.
    """
    if isinstance(obj, dict):
        new_dict = {}
        for key, value in obj.items():
            if isinstance(value, dict):
                new_dict[
                    camel_to_snake(key) if is_camel_case(key) else key
                ] = convert_keys(value)
            elif isinstance(value, list):
                new_list = []
                for item in value:
                    new_list.append(convert_keys(item))
                new_dict[camel_to_snake(key) if is_camel_case(key) else key] = new_list
            else:
                new_dict[camel_to_snake(key) if is_camel_case(key) else key] = value
        return new_dict
    elif isinstance(obj, list):
        return [convert_keys(item) for item in obj]
    else:
        return obj


class Command(BaseCommand):
    help = "Convert camelCase keys to snake_case in JSON files within static/chars directory."

    def handle(self, *args, **options):
        directory = os.path.join(settings.BASE_DIR, "static/chars")
        self.process_directory(directory)

    def process_directory(self, directory):
        for filename in os.listdir(directory):
            if filename.endswith(".json"):
                filepath = os.path.join(directory, filename)
                self.stdout.write(f"Processing file: {filepath}")
                self.convert_json_file(filepath)

    def convert_json_file(self, filepath):
        try:
            with open(filepath, "r") as f:
                data = f.read()

                # wrap value with double quotes
                data = re.sub(r"(\w+)\s?:", r'"\1":', data)

                # wrap value with double quotes
                # but not for integer or boolean
                data = re.sub(r":\s?(?!(\d+|true|false))(\w+)", r':"\2"', data)

                # remove trailing comma at the last element
                data = re.sub(r",\s*}", r"\n}", data)

                data = json.loads(data)

            if any(is_camel_case(key) for key in data.keys()):
                data_snake_case = convert_keys(data)

                with open(filepath, "w") as f:
                    f.write(json.dumps(data_snake_case, indent=2))
                self.stdout.write(self.style.SUCCESS(f"Converted keys in {filepath}"))
            else:
                self.stdout.write(
                    f"No camelCase keys found in {filepath}. Skipping conversion."
                )

        except FileNotFoundError:
            self.stderr.write(self.style.ERROR(f"File not found: {filepath}"))
        except json.JSONDecodeError as e:
            self.stderr.write(
                self.style.ERROR(f"Error decoding JSON file {filepath}: {str(e)}")
            )
        except Exception as e:
            self.stderr.write(
                self.style.ERROR(f"Error processing file {filepath}: {str(e)}")
            )
