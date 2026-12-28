import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        api_key = None

if not api_key:
    raise RuntimeError("GROQ_API_KEY is missing. Configure it in your environment or Streamlit secrets.")

client = Groq(api_key=api_key)


def ask_gemini(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_completion_tokens=600,
    )

    return response.choices[0].message.content

