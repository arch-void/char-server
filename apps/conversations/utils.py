from apps.chars.models import Char
from apps.conversations.models import Message
from apps.conversations.prompts.inference import (
    get_called_char_names,
    get_inferenced_chars,
    get_random_chars_in_same_location,
)
from apps.conversations.prompts.prompts.conversation import get_action_message_instruction
from apps.conversations.prompts.utils import get_messages, parse_json
from apps.embeddings.models import MessageKnowledgeEntry
from settings.settings import USERNAME

# def get_char_messages(
#     char_message, inferenced_chars, called_char_names, location, override_protocol
# ):
#     message_objects = []
#     user = Char.objects.filter(display_name=USERNAME).first()
#
#     for char in inferenced_chars:
#         text = None
#
#         while not text:
#             knowledge_entries = search(char_message)
#             prompt = get_action_message_prompt(
#                 user,
#                 char.display_name,
#                 called_char_names,
#                 knowledge_entries,
#                 override_protocol,
#             )
#
#             print("=====prompt", prompt)
#             llm_message = generate(prompt)
#
#             response_json = parse_json(llm_message)
#
#             text = response_json.get("message", "") if response_json else ""
#
#         message_objects.append(Message(text=text, char=char, location=location))
#     return message_objects

def get_user_char():
    return Char.objects.filter(display_name=USERNAME).first()


def generate_char_response(char_message, char, called_char_names, override_protocol):
    """Generate a character response.
    
    This is a wrapper that delegates to the service layer to avoid circular imports.
    """
    from apps.conversations.services import generate_char_response_with_graph
    
    user = get_user_char()
    return generate_char_response_with_graph(
        user.display_name,
        char.display_name,
        called_char_names,
        override_protocol
    )


# def generate_char_response(char_message, char, called_char_names, override_protocol):
#     print("=========================called", called_char_names)
#     user = get_user_char()
#     text = None

#     while not text:
#         last_messages = Message.objects.order_by("created")[:5]
#         char_message_offset = [char_message] * 10

#         last_messages_strings = [message.text for message in last_messages]

#         knowledge_entries = search(
#             "\n".join(last_messages_strings + char_message_offset)
#         )

#         prompt = get_conversation_prompt(
#             user,
#             char.display_name,
#             called_char_names,
#             knowledge_entries,
#             override_protocol,
#         )

        

#         print("=====char response prompt", prompt)
#         messages = get_messages()

#         from pprint import pprint
#         pprint(f"==========messages {messages}")

#         messages.append({"role": "system", "content": prompt})
#         llm_message = generate(messages)
#         print("=====char response llm message", llm_message)

#         # final_message = generate(messages)
#         response_json = parse_json(llm_message)

#         # from pprint import pprint
#         # pprint(f"==========messages {messages}")
#         # messages.append({"role": "system", "content": prompt})
#         # llm_message = generate(messages)

#         # print("=====char response llm message", llm_message)

#         # messages = [{"role": "assistant", "content": llm_message}]
#         # messages.append({"role": "system", "content": get_formatting_prompt(char.display_name)})
#         # final_message = generate(messages)

#         # print("=====json message", final_message)
#         # response_json = parse_json(final_message)

#         text = response_json.get("message", "") if response_json else ""

#     return text


def get_message_objects(chars, messages, knowledge_entries, location):
    message_objects = []

    for i in range(len(chars)):
        message_objects.append(
            Message(
                char=chars[i],
                text=messages[i],
                location=location,
                knowledge_entry=knowledge_entries[i],
            )
        )


def create_message_knowledge_entries(chars, messages):
    for char, message in zip(chars, messages):
        raw_text = message.text
        char_name = char.display_name

        create_message_knowledge_entry(raw_text, char_name, message)


def create_message_knowledge_entry(raw_text, char, message):
    text = get_knowledge_entry_text(raw_text, char.display_name)
    # embedding = get_embedding(raw_text)
    MessageKnowledgeEntry.objects.create(char=char, text=text, message=message)


def get_knowledge_entry_text(raw_text, char_name):
    return f"{char_name}: {raw_text}"


def get_chars_to_respond(message):
    called_chars = get_called_char_names(message)
    print("called", called_chars)

    if called_chars:
        return called_chars

    inferenced_chars = get_inferenced_chars()
    print("inferenced", inferenced_chars)
    if inferenced_chars:
        return inferenced_chars

    random_chars = get_random_chars_in_same_location()
    print("random", random_chars)
    return random_chars


def get_last_user_message():
    queryset = Message.objects.filter(char__name=USERNAME)
    message = get_last_message(queryset)
    return message.text if message else ""


def get_last_char_message():
    queryset = Message.objects.all()
    message = get_last_message(queryset)
    return message.text if message else ""


def get_last_message(queryset):
    message = queryset.order_by("created").last()
    return message
