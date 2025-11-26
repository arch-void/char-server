import json

import requests
from dotenv import load_dotenv

from apps.conversations.prompts.utils import parse_json
from settings.settings import LLM_API_BASE_URL

load_dotenv()


def generate(messages):
    """Generate a response using LangGraph with OpenAI."""
    from apps.conversations.langgraph import create_graph
    
    app = create_graph()
    result = app.invoke({"messages": messages})
    return result["response"]


# def generate(messages):
#     response = requests.post(
#         f"{LLM_API_BASE_URL}/chat/completions",
#         json={
#             "messages": messages,
#             "max_length": 300,
#             # "top_k": 50,
#             "min_p": 0.05,
#             "repetition_penalty": 1.15,
#             "temperature": 1.2,
#         },
#     )
#     response_data = response.json()
#     response_text = response_data["choices"][0]["message"]["content"]
#     return response_text
