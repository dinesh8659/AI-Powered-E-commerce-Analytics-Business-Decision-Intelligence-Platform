import os
from dotenv import load_dotenv
from groq import Groq



load_dotenv(override=True)

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ask_gemini(prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content

