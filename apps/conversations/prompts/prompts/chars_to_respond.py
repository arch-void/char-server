from apps.chars.models import Char
from apps.conversations.prompts.utils import format_conversation
from settings.settings import USERNAME


def get_chars_to_respond_prompt(chars):
    char_names = [char.display_name for char in chars]
    chars_string = ", ".join(char_names)
    prompt = f"""<|start_header_id|>
Answer as a valid JSON like below:
"char" is the char best suited to reply, in lowercase
"confidence" is your confidence in the char being addressed 0-100 
"commentary" is why you think this "char" should answer

Answer with the char being adressed:

{{
    "char": "angela",
    "confidence": 100
    "commentary": "User addressed doctor, which is Angela's role, she should answer to tell what she thinks"
}}
{{
    "char": "meiko",
    "confidence": 10
    "commentary": "Meiko was not addressed since her role is commander, not doctor"
}}

Another example below:

{{
    "char": "meiko",
    "confidence": 100
    "commentary": "User adressed all the staff in the facility, Meiko should answer"
}}
{{
    "char": "beatrice",
    "confidence": 100
    "commentary": "User adressed all the staff in the facility, Beatrice should answer"
}}

<|end_header_id|>

Given the messages above and chars info, answer who is User's last message addressing among: {chars_string}?
If the user is not addressing anyone, pick the char best suited based on their info, conversation context and User's last message.

List the possibilities and answer as a valid JSON below, use double quotes:

"""

    return prompt
