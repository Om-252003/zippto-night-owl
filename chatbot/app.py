from pathlib import Path

import os
import json
import streamlit as st
from google import genai

st.set_page_config(
    page_title="Zippto Night Owl AI",
    page_icon="🌙",
    layout="centered"
)

st.title("🌙 Zippto Night Owl AI")
st.caption("Ask questions about night-delivery business performance")

@st.cache_data
def load_knowledge():
    with open(Path(__file__).resolve().parent / "knowledge_base.json", encoding="utf-8") as f:
        return json.load(f)

kb = load_knowledge()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets.get("GEMINI_API_KEY")
    except (FileNotFoundError, KeyError):
        api_key = None

if not api_key:
    st.error("GEMINI_API_KEY is not configured.")
    st.stop()

client = genai.Client(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask a business question...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Analyzing verified business data..."):
            try:
                prompt = f"""
You are Zippto Night Owl's business analytics assistant.

Answer the question using ONLY the verified data below.

Rules:
1. Never invent numerical values or unsupported facts.
2. Use INR (₹) for monetary values.
3. Explain results in simple business language.
4. Distinguish facts from possible explanations.
5. Do not claim causation without evidence.
6. If evidence is insufficient, say so.
7. Keep answers concise (3-5 sentences).
8. Distinguish contribution margin from net profit.
9. Distinguish worst CM per order from largest total loss.

VERIFIED DATA:
{json.dumps(kb, indent=2)}

QUESTION:
{question}
"""
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                answer = response.text or (
                    "The model returned no answer. Please try again."
                )

            except Exception as error:
                answer = f"Unable to generate an answer: {error}"

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
