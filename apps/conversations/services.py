"""Service layer for conversation operations to avoid circular imports."""

from apps.conversations.langgraph import create_graph
from apps.conversations.prompts.prompts.conversation import get_action_message_instruction
from apps.conversations.prompts.utils import get_messages, parse_json


def generate_char_response_with_graph(user_display_name, char_display_name, called_char_names, override_protocol):
    """Generate a character response using LangGraph.
    
    Args:
        user_display_name: Display name of the user character
        char_display_name: Display name of the responding character
        called_char_names: List of character names that were called
        override_protocol: Protocol override settings
        
    Returns:
        str: The generated message text
    """
    print("=========================called", called_char_names)
    text = None

    while not text:
        prompt = get_action_message_instruction(user_display_name, char_display_name)
        
        print("=====char response prompt", prompt)
        messages = get_messages()

        from pprint import pprint
        pprint(f"==========messages {messages}")

        messages.append({"role": "system", "content": prompt})
        
        app = create_graph()

        # Run the graph
        result = app.invoke({"messages": messages})

        llm_message = result["response"]
        print(f"Response: {result['response']}")
        print("=====char response llm message", llm_message)

        response_json = parse_json(llm_message)
        text = response_json.get("message", "") if response_json else ""

    return text
