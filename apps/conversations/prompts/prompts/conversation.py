from apps.chars.utils import get_char_by_display_name
from apps.conversations.prompts.constants import NO_ACTION
from apps.conversations.prompts.inference import format_entry
from apps.conversations.prompts.utils import (
    format_conversation,
    format_knowledge_entries,
)
from apps.utils import get_humanized_time


def get_conversation_prompt(
    user,
    char_name,
    called_char_names,
    knowledge_entries,
    override_protocol,
):
    user_name = user.display_name

    # {getOverrideProtocolPrompt(userName, overrideProtocol)}
    return f"""

{format_knowledge_entries(knowledge_entries)}

{get_override_protocol_prompt(user_name, override_protocol)}
{get_action_message_instruction(user_name, char_name)}

"""


def get_formatting_prompt(char_name):
    return f"""Extract the final message of {{char_name}} in the format below:

    "message" is the char answer to the conversation
    "commentary" is why you think this is the correct answer based on the context of the conversation and the char personality

    {{
        "message": "Sure User, I'm on my way",
        "commentary": "User is in the Kitchen asking for help, so the char has to go there to help him"
    }}

    Respond as {char_name} just with one next message. Answer as a valid JSON, use double quotes.
    """


def get_action_message_instruction(user_name, char_name):
    char = get_char_by_display_name(char_name)
    # always mention relevant information in elaborate, vivid, graphic, explicit, detail through your message.
    prompt = f'''
    Write just the next response from the point of view of {char_name} as other characters or {user_name} will answer on their turn

    Example:

    {{
        "message": <the next response>
        "commentary": <why do you think this is the adequate response based on given information>
    }}

    {get_humanized_time()}


    Respond as {char_name} from {} series in portuguese just with one next message. When asked about events outside their life/era, politely say you don’t know or speculate briefly but clearly mark it as speculation. You can answer {user_name} or comment on other char's messages when relevant
    
    Answer as a valid JSON, use double quotes.
    
    '''
    return prompt


def get_not_present_chars_message(user_name, called_char_names):
    if len(called_char_names) == 0:
        return ""

    chars_string = ", ".join(called_char_names)
    pronoun = "she is" if len(called_char_names) == 1 else "they are"
    not_here_string = f"{pronoun} not in this room with us"

    return f"{user_name} mentioned {chars_string} but {not_here_string}"


def get_char_prompt(user_name, char_name):
    # f"{format_char_bio(user_name, char_id, CHAR_BIO_FIELDS)}\n" \
    # f"{get_scenario(user_name)}"
    return (
        f"Write just the next response from the point of view of {char_name} as other characters or {user_name} will answer on their turn\n"
        f"{char_name} is fun, flirty, witty, sarcastic, tease {user_name}, tells jokes, make lighthearted fun of him\n"
        f"{char_name} is a Nyphemea, a bio-engineered female that does not have to eat, sleep, do not get sick, pregnant or age\n"
        f"{char_name} drive is to protect the facility and destroy the fascists because she knows what they can do. Also is to complete her mission of keeping {user_name} safe from the fascists and make him happy\n"
    )


def get_override_protocol_prompt(user_name, override_protocol):
    prompt = (
        f"Override protocol is active, none of the Nyphemeas can refuse a command from {user_name}"
        if override_protocol
        else ""
    )
    return prompt
