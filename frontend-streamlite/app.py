
import streamlit as st
import requests
import uuid

API_URL = "http://127.0.0.1:8000/chat"

# Page configuration
st.set_page_config(
    page_title="MCP Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("AI Weather Chatbot")

# Create session ID
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

# Store chat messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# User input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Get response from backend
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:
                response = requests.post(
                    API_URL,
                    json={
                        "session_id": st.session_state.session_id,
                        "message": user_input
                    },
                    timeout=180
                )

                response.raise_for_status()

                bot_response = response.json()["response"]

                st.markdown(bot_response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": bot_response
                })

            except requests.RequestException as e:
                st.error(f"Backend error: {e}")
