%%writefile streamlit_frontend.py
import streamlit as st
from langchain_core.messages import HumanMessage
from langgraph_backend import chatbot

st.set_page_config(page_title="LangGraph + Gemini Chatbot", page_icon="🤖")
st.title("LangGraph Chatbot with Gemini")

CONFIG = {"configurable": {"thread_id": "thread-1"}}

# Initialize UI message history in session_state
if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

# Render past messages on every rerun
for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.text(message["content"])

# Capture new user prompt
user_input = st.chat_input("Type your message here...")

if user_input:
    # 1. Display & save user message
    st.session_state["message_history"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.text(user_input)

    # 2. Invoke LangGraph backend
    response = chatbot.invoke(
        {"messages": [HumanMessage(content=user_input)]},
        config=CONFIG
    )
    ai_message = response["messages"][-1].text

    # 3. Display & save assistant response
    st.session_state["message_history"].append({"role": "assistant", "content": ai_message})
    with st.chat_message("assistant"):
        st.text(ai_message)
