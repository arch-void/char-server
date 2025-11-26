import re

from django.utils.text import slugify

from apps.chars.models import Char
from apps.conversations.llm_api import generate
from apps.conversations.prompts.prompts.chars_to_respond import (
    get_chars_to_respond_prompt,
)
from apps.conversations.prompts.utils import get_messages, get_random_subset, parse_jsons
from settings.settings import USERNAME



def get_called_char_names(message):
    called = []
    for char in Char.objects.all():
        name = char.display_name
        if re.search(r"\b{}\b".format(re.escape(name)), message, re.IGNORECASE):
            called.append(name)

    return called


def get_inferenced_chars():
    chars = [
        char
        for char in Char.objects.exclude(name=USERNAME)
    ]

    if len(chars) == 1:
        return [chars[0]]




    prompt = get_chars_to_respond_prompt(chars)
    messages = get_messages()
    print("=====inferenced prompt", prompt)
    messages.append({"role": "system", "content": prompt})

    response = generate(messages)

    print("========response", response)

    json_objects = parse_jsons(response)

    print("============json objs", json_objects)

    if not json_objects:
        return []

    print("============parsed", json_objects)

    high_confidence_jsons = filter_jsons(json_objects)
    print("========high confidence", high_confidence_jsons)

    high_confidence_slugs = [
        slugify(json_obj.get("char", "")) for json_obj in high_confidence_jsons
    ]

    present_chars = Char.objects.exclude(name=USERNAME)

    chars_present = [
        char
        for char in present_chars
        if slugify(char.display_name) in high_confidence_slugs
    ]

    print("========chars_present", chars_present)

    deduplicated = list(set(chars_present))

    # Although specified in prompt, the answer is not always in lowercase
    return deduplicated


def filter_jsons(json_objects):
    high_confidence = [obj for obj in json_objects if obj["confidence"] >= 40]
    return high_confidence


def get_random_chars_in_same_location(location):
    import random

    number = random.randint(1, 3)
    chars = (
        Char.objects.filter(location=location)
        .exclude(name=USERNAME)
        .order_by("?")[:number]
    )
    return chars


def format_entry(text, char_name):
    return text.replace("{{user}}", USERNAME).replace(
                "{{char}}", char_name)