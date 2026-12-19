import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)

api_key = os.getenv("GROQ_API_KEY")

print("API key loaded:", bool(api_key))

client = Groq(api_key=api_key)

response = client.chat.completions.create(
model="openai/gpt-oss-120b",
    messages=[
        {"role": "user", "content": "Say Hello"}
    ]
)

print("Groq response:", response.choices[0].message.content)