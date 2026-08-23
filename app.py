import streamlit as st
from chatbot import get_response

# Page configuration
st.set_page_config(
    page_title="Rule-Based AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Page title
st.title("🤖 Rule-Based AI Chatbot")
st.caption("A simple AI chatbot powered by rule-based logic.")

# Create chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:

    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Get bot response
    response = get_response(user_input)

    # Add bot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    # Display bot response
    with st.chat_message("assistant"):
        st.write(response)