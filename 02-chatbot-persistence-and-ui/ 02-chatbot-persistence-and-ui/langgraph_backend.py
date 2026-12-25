%%writefile langgraph_backend.py
import os
from typing import TypedDict, Annotated
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import BaseMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import InMemorySaver

# Initialize Gemini 3.5 Flash-Lite
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

# 1. Define State
class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# 2. Define Chat Node
def chat_node(state: ChatState) -> dict:
    messages = state["messages"]
    response = llm.invoke(messages)
    return {"messages": [response]}

# 3. Build & Compile Graph with Checkpointer
checkpointer = InMemorySaver()
graph = StateGraph(ChatState)

graph.add_node("chat_node", chat_node)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

chatbot = graph.compile(checkpointer=checkpointer)
