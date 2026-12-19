
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY"),
    http_options=types.HttpOptions(timeout=30000)
)

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Reply only: Gemini is working!"
    )
    print(response.text)
except Exception as e:
    print("ERROR:", type(e).__name__, e)
