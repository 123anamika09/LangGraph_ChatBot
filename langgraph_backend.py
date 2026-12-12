
from langgraph.graph import StateGraph, START, END
from langchain_groq import ChatGroq
from langchain_core.messages import BaseMessage
from typing import TypedDict, Annotated, List
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq LLM
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# Define chatbot state
class ChatState(TypedDict):
    message: Annotated[List[BaseMessage], add_messages]

# Define chatbot node
def chat_node(state: ChatState):

    # Get existing messages
    messages = state['message']

    # Generate response
    response = model.invoke(messages)

    return {
        'message': [response]
    }

# Initialize checkpointer
checkpointer = MemorySaver()

# Create StateGraph
graph = StateGraph(ChatState)

# Add nodes
graph.add_node('chat_node', chat_node)

# Define edges
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)

# Compile graph with memory
chatbot = graph.compile(
    checkpointer=checkpointer
)
