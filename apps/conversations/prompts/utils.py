import json
import re

from apps.conversations.models import Message
from apps.conversations.prompts.FormatterFactory import FormatterFactory
from apps.conversations.prompts.constants import CHAR_BASIC_FIELDS
from settings.settings import USERNAME, MODEL_FAMILY
from abc import ABC, abstractmethod


def format_conversation():
    messages = Message.objects.all().order_by('created')
    return "\n".join([f"{m.char.display_name}: {m.text}" for m in messages])


def get_messages():
    messages = Message.objects.all().order_by('created')
    formatter = FormatterFactory.create_formatter(MODEL_FAMILY)

    return [{"role": "user" if m.char.name == USERNAME else "assistant", "content": formatter.format_message("user" if m.char.name == USERNAME else "assistant", m.char.display_name, m.text)} for m in messages]



def format_knowledge_entries(knowledge_entries):
    res = []
    for ke in knowledge_entries:
        res.append(ke.text)

    return "\n".join(res)


def get_random_subset(arr, min_n, max_n):
    import random

    min_n = max(0, min(min_n, len(arr)))
    max_n = min(max_n, len(arr))

    # Determine the number of elements to select
    num_elements = random.randint(min_n, max_n)

    # Randomly select 'num_elements' elements from the array
    random_elements = random.sample(arr, num_elements)

    return random_elements


def parse_jsons(text):
    json_pattern = r"\{[^}]*}"

    # Find all occurrences of JSON objects using re.finditer
    matches = re.finditer(json_pattern, text)

    jsons = []

    # Iterate over matches and parse each JSON object
    for match in matches:
        json_str = match.group(0)
        try:
            parsed_json = json.loads(json_str)
            print(f"========= parsed_json {parsed_json}")
            jsons.append(parsed_json)
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON: {e}")

    return jsons


def parse_json(text):
    json_pattern = r"\{[^}]*}"

    # Find all occurrences of JSON objects using re.finditer
    matches = re.finditer(json_pattern, text)

    last_valid_json = None
    for match in matches:
        json_str = match.group(0)
        try:
            parsed_json = json.loads(json_str)
            last_valid_json = parsed_json  # Keep overwriting with each valid match
        except json.JSONDecodeError as e:
            print(f"Error parsing JSON: {e}")
    
    return last_valid_json
