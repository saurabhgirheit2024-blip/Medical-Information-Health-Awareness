import os

import requests
import streamlit as st


st.set_page_config(
    page_title="MediCare AI | Health Assistant",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)

API_URL = os.getenv("MEDICAL_API_URL", "http://127.0.0.1:8000").rstrip("/")
REQUEST_TIMEOUT = 180

st.markdown(
    """
    <style>
        .stApp { background-color: #101820; color: #F4F7FA; }
        [data-testid="stSidebar"] { background-color: #17232D; }
        .hero {
            padding: 28px;
            border-radius: 18px;
            background: linear-gradient(120deg, #123B46, #176B70);
            margin-bottom: 20px;
        }
        .hero h1 { color: white; font-size: 36px; margin-bottom: 8px; }
        .hero p { color: #D8F0EE; font-size: 16px; }
        .safety {
            background-color: #493A1B;
            padding: 14px;
            border-radius: 10px;
            color: #FFE7A3;
            margin-bottom: 18px;
        }
        .section-title {
            font-size: 22px;
            font-weight: 600;
            margin-top: 22px;
            margin-bottom: 12px;
        }
        div.stButton > button {
            border-radius: 10px;
            min-height: 48px;
            border: 1px solid #357D82;
        }
        div[data-testid="stChatMessage"] { border-radius: 12px; }
    </style>
    """,
    unsafe_allow_html=True,
)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

with st.sidebar:
    st.title("🏥 MediCare AI")
    st.caption("Your health information companion")
    st.divider()
    st.subheader("What can I help with?")
    st.write("🩺 General health awareness")
    st.write("💊 Medicine information")
    st.write("🦠 Common diseases")
    st.write("🥗 Healthy lifestyle")
    st.write("🧠 Mental wellness")
    st.divider()

    language = st.selectbox("🌐 Response language", ["English", "Marathi"])

    st.divider()
    try:
        requests.get(f"{API_URL}/", timeout=3).raise_for_status()
        st.success("AI backend connected")
    except requests.exceptions.RequestException:
        st.error("AI backend disconnected. Start the FastAPI server and try again.")

    if st.button("🗑️ Clear conversation", width="stretch"):
        st.session_state.messages = []
        st.session_state.pending_question = None
        st.rerun()

    st.divider()
    st.caption("Made by Saurabh")

st.markdown(
    """
    <div class="hero">
        <h1>👋 Welcome to MediCare AI</h1>
        <p>Your friendly assistant for general health information
        and health awareness.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    """
    <div class="safety">
        ⚠️ <b>Medical Safety Notice:</b>
        This assistant provides general educational information only.
        It cannot diagnose diseases or prescribe medicines.
        Always consult a qualified healthcare professional for
        personal medical advice.
    </div>
    """,
    unsafe_allow_html=True,
)
st.info(
    "🚨 Emergency? If someone has severe chest pain, difficulty breathing, "
    "signs of stroke, or another serious emergency, contact local emergency "
    "services immediately. In India, call 112."
)

if not st.session_state.messages:
    st.markdown(
        '<div class="section-title">How can I help you today?</div>',
        unsafe_allow_html=True,
    )
    st.write("Choose a topic or type your own health-related question.")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🩺 Understand blood pressure", width="stretch"):
            st.session_state.pending_question = (
                "What is blood pressure? Explain simply."
            )
            st.rerun()
        if st.button("🦠 Learn about dengue", width="stretch"):
            st.session_state.pending_question = (
                "What is dengue and how can we prevent it?"
            )
            st.rerun()
    with col2:
        if st.button("🍎 Healthy eating habits", width="stretch"):
            st.session_state.pending_question = "What are healthy eating habits?"
            st.rerun()
        if st.button("😴 Improve sleep", width="stretch"):
            st.session_state.pending_question = "How can I improve my sleep quality?"
            st.rerun()

st.markdown(
    '<div class="section-title">💬 Your conversation</div>',
    unsafe_allow_html=True,
)
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

typed_question = st.chat_input("Ask your health-related question...", key="chat_input")
question = st.session_state.pending_question or typed_question
if question:
    st.session_state.pending_question = None
    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("user"):
        st.markdown(question)

    final_question = question
    if language == "Marathi":
        final_question = f"Please answer in simple Marathi language. {question}"

    with st.chat_message("assistant"):
        with st.spinner("Preparing your answer..."):
            try:
                response = requests.post(
                    f"{API_URL}/chat",
                    json={"question": final_question},
                    timeout=REQUEST_TIMEOUT,
                )
                response.raise_for_status()
                payload = response.json()
                answer = payload.get("answer") if isinstance(payload, dict) else None
                if not isinstance(answer, str) or not answer.strip():
                    raise ValueError("The backend returned an empty answer.")
                st.markdown(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )
            except requests.exceptions.Timeout:
                st.error("The AI model took too long to respond. Please try again.")
            except requests.exceptions.RequestException as error:
                st.error("Unable to reach the AI backend. Check the server and Ollama.")
                st.caption(str(error))
            except ValueError:
                st.error("The backend returned an unexpected or empty response.")
