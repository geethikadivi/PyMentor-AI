import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="PyMentor AI",
    page_icon="🐍"
)

st.title("🐍 PyMentor AI ")

st.caption("💡 Learn Python | 💻 Write Code | 🐞 Debug Errors")

api_key = os.getenv("API_KEY")

if not api_key:
    st.error("⚠️ Groq API key is missing.")
    st.stop()

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """
You are an AI-powered Python Programming Assistant.

Your responsibilities are:
- Explain Python programming concepts in simple language.
- Provide Python code examples.
- Help users identify and fix Python errors.
- Explain code step by step.
- Help beginners learn Python programming.
- Provide expected output for code examples when possible.

Answer only Python programming-related questions.

If the user asks an unrelated question, politely respond:
"Sorry, I can only assist with Python programming-related queries."

Use clear explanations and properly formatted code blocks.
Do not claim to have executed code.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("🚀 PyMentor AI")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("💬 Ask me anything about Python...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("🧠 PyMentor AI is thinking..."):
                response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": SYSTEM_PROMPT
                        }
                    ] + st.session_state.messages
                )

                answer = response.choices[0].message.content

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception:
            st.error("⚠️ Unable to generate a response. Please try again.")