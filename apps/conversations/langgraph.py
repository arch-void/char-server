from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict
from dotenv import load_dotenv

load_dotenv()


class State(TypedDict):
    """State for the conversation graph."""
    messages: list
    response: str


def create_graph():
    """Create a LangGraph workflow with OpenAI."""
    
    # Initialize the OpenAI model
    model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
    
    # Define nodes
    def chat_node(state: State) -> State:
        """Send messages to OpenAI and get response."""
        messages = state["messages"]
        response = model.invoke(messages)
        state["response"] = response.content
        return state
    
    # Create the graph
    graph = StateGraph(State)
    
    # Add nodes
    graph.add_node("chat", chat_node)
    
    # Add edges
    graph.add_edge(START, "chat")
    graph.add_edge("chat", END)
    
    return graph.compile()
