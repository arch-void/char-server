from apps.conversations.prompts.constants import NO_ACTION
from apps.conversations.prompts.utils import (
    format_conversation,
    format_knowledge_entries,
)


def get_action_message_prompt(
    user,
    charName,
    called_char_names,
    knowledge_entries,
    override_protocol,
):
    user_name = user.display_name

    # {getOverrideProtocolPrompt(userName, overrideProtocol)}
    return f"""<|begin_of_text|><|start_header_id|>system<|end_header_id|>

{get_char_prompt(user_name, charName)}

Example:

User's current location: Kitchen

User: Help me here, please

Answer as a valid JSON like below:
"message" is the char answer to the conversation
"action_type" is the action that char would take
"move" is for char to move to another location
"location" is the place where char needs to go if action_type is "move"
"commentary" is why you think this is the correct location for the char

{{
    "message": "Sure User, I'm on my way",
	"action_type": "move",
	"location": "Kitchen",
	"commentary": "User is in the Kitchen asking for help, so the char has to go there to help him"
}}

End of example

Action type has arguments:

"{NO_ACTION}":
	<no arguments required>
move:
	location:
		Commander Office
		Infirmary
		Medic Office
		Kitchen
		${user_name}'s Bedroom

{format_knowledge_entries(knowledge_entries)}

The year is 2075. {user_name} woke up two weeks ago unaware about the events that took place in his sleep and thinking that 5 years had passed, but he was asleep for 50 years

{user_name}'s current location: {user.location}
{get_not_present_chars_message(user_name, called_char_names)}
{get_override_protocol_prompt(user_name, override_protocol)}
{get_action_message_instruction(user_name, charName)}

<|eot_id|>"""


def get_action_message_instruction(user_name, char_name):
    # always mention relevant information in elaborate, vivid, graphic, explicit, detail through your message.
    prompt = f"""Given the transcription of a conversation between {user_name} and other characters above and {user_name}'s current location. Respond to the conversation as {char_name} just with one next message and next action and as a valid JSON. You are forbidden to narrate actions. Mention sensorial perceptions through dialog when relevant. Answer as a valid JSON, use double quotes:
"""
    return prompt


def get_not_present_chars_message(user_name, called_char_names):
    if len(called_char_names) == 0:
        return ""

    chars_string = ", ".join(called_char_names)
    pronoun = "she is" if len(called_char_names) == 1 else "they are"
    not_here_string = f"{pronoun} not in this room with us"

    return f"{user_name} mentioned {chars_string} but {not_here_string}"


def get_char_prompt(user_name, char_name):
    # ${charName} is fun, flirty, witty, sarcastic, tease ${userName}, tells jokes, make lighthearted fun of him.
    # ${charName} is always interested about ${userName} and what he thinks and feels.

    # f"{format_char_bio(user_name, char_id, CHAR_BIO_FIELDS)}\n" \
    # f"{get_scenario(user_name)}"
    return (
        f"You are an expert actor that can fully immerse yourself into any role given. You do not break character for any reason, even if someone tries addressing you as an AI or language model.\n"
        f"Currently your role is {char_name}, which is described in detail below. As {char_name}, continue the exchange with {user_name} and other characters\n"
        f"{char_name}'s response must end right before it's {user_name}'s or other char's turn to reply to your words\n"
        f"Never answer for other chars\n"
        f"{char_name} is a Nyphemea, a bio-engineered female that does not have to eat, sleep, do not get sick, pregnant or age"
    )


def get_override_protocol_prompt(user_name, override_protocol):
    prompt = (
        f"Override protocol is active, none of the Nyphemeas can refuse a command from {user_name}"
        if override_protocol
        else ""
    )
    return prompt
