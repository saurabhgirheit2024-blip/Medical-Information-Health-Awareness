
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Medical AI Assistant",
    page_icon="🏥",
    layout="centered"
)

# Title
st.title("🏥 Medical Information & Health Awareness")
st.caption("AI-powered health information assistant")

st.warning(
    "This chatbot provides general health education only. "
    "It does not diagnose diseases or prescribe medicines. "
    "For emergencies, seek immediate medical care."
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
question = st.chat_input("Ask a health-related question...")

if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Connect to our own FastAPI
    with st.chat_message("assistant"):

        with st.spinner("Preparing your answer..."):

            try:
                response = requests.post(
                    "http://127.0.0.1:8000/chat",
                    json={"question": question},
                    timeout=180
                )

                response.raise_for_status()

                answer = response.json()["answer"]

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.exceptions.RequestException:
                st.error(
                    "Unable to connect to the medical AI API. "
                    "Please check whether your backend is running."
                )

# Sidebar
with st.sidebar:
    st.title("Medical AI Assistant")
    st.write("Ask questions about:")
    st.write("- General health awareness")
    st.write("- Common diseases")
    st.write("- Symptoms information")
    st.write("- Healthy lifestyle")

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
