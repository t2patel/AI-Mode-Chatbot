from dotenv import load_dotenv

load_dotenv()

import streamlit as st

from langchain.chat_models import init_chat_model
from langchain_core.messages import (
    AIMessage,
    SystemMessage,
    HumanMessage
)


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="AI Mode Chatbot",
    page_icon="🤖"
)


# -----------------------------
# Model
# -----------------------------

model = init_chat_model(
    "gemini-3-flash-preview",
    model_provider="google_genai"
)


# -----------------------------
# AI Mode Selection
# -----------------------------

st.title("🤖 AI Mode Chatbot")

st.subheader("Choose your AI mode")

choice = st.radio(
    "Select a mode:",
    [
        "Angry Mode 😡",
        "Funny Mode 😂",
        "Sad Mode 😢"
    ]
)


# -----------------------------
# System Prompt
# -----------------------------

if choice == "Angry Mode 😡":

    mode = "You are an angry AI agent"

elif choice == "Funny Mode 😂":

    mode = "You are a funny AI agent"

else:

    mode = "You are a sad AI agent"


# -----------------------------
# Chat History
# -----------------------------

if "messages" not in st.session_state:

    st.session_state.messages = [
        SystemMessage(content=mode)
    ]


# -----------------------------
# Display Chat History
# -----------------------------

for message in st.session_state.messages:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):
            st.write(message.content)


# -----------------------------
# Chat Input
# -----------------------------

prompt = st.chat_input("You:")


if prompt:

    if prompt == "0":
        st.stop()

    # Add user message
    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):
        st.write(prompt)

    # Get AI response
    response = model.invoke(
        st.session_state.messages
    )

    # Add AI response
    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    with st.chat_message("assistant"):
        st.write(response.content)