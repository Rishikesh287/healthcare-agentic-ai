import streamlit as st
import requests

# ---------------------------------
# Page Config
# ---------------------------------

st.set_page_config(
    page_title="AgentCare AI",
    page_icon="🏥",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000/chat/"


# ---------------------------------
# Session State
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "patient_id" not in st.session_state:
    st.session_state.patient_id = 1


# ---------------------------------
# Sidebar
# ---------------------------------

with st.sidebar:

    st.title("🏥 AgentCare AI")

    st.success("🟢 Connected")

    st.session_state.patient_id = st.number_input(
        "Patient ID",
        min_value=1,
        value=st.session_state.patient_id,
        step=1
    )

    st.divider()

    st.subheader("Suggested Prompts")

    prompt_map = {
        "🔎 Find me a cardiologist": "Find me a cardiologist",
        "📅 Show available slots": "Show available slots",
        "✅ Book the first slot": "Book the first slot",
        "📖 Show my appointments": "Show my appointments",
        "❌ Cancel my appointment": "Cancel my appointment",
        "🔄 Reschedule my appointment": "Reschedule my appointment",
    }

    for button_text, message in prompt_map.items():

        if st.button(button_text, use_container_width=True):

            # Show user message immediately
            st.session_state.messages.append(
                {
                    "role": "user",
                    "content": message
                }
            )

            with st.spinner("🤖 AgentCare AI is thinking..."):

                response = requests.post(
                    API_URL,
                    json={
                        "message": message,
                        "patient_id": st.session_state.patient_id,
                        "thread_id": "user1"
                    }
                )

            if response.status_code == 200:

                answer = response.json()["response"]

            else:

                answer = "❌ Unable to contact backend."

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            st.rerun()

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.caption("Powered by")
    st.caption("⚡ LangGraph • 🚀 FastAPI • 🎨 Streamlit • 🤖 Groq")
# ---------------------------------
# Header
# ---------------------------------

st.title("🏥 Healthcare Agentic AI")

st.caption("AI-powered Appointment Assistant")

st.divider()


# ---------------------------------
# Chat History
# ---------------------------------

for message in st.session_state.messages:

    avatar = "👤" if message["role"] == "user" else "🏥"

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):
        st.markdown(message["content"])


# ---------------------------------
# Chat Input
# ---------------------------------

prompt = st.chat_input(
    "Ask me anything..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message(
        "user",
        avatar="👤"
    ):
        st.markdown(prompt)

    with st.spinner("🤖 AgentCare AI is thinking..."):

        response = requests.post(
            API_URL,
            json={
                "message": prompt,
                "patient_id": st.session_state.patient_id,
                "thread_id": "user1"
            }
        )

    answer = response.json()["response"]

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    st.rerun()