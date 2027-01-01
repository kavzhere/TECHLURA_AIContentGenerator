
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

# Check API key
if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=api_key)


def generate_content(prompt, temperature=0.2):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "temperature": temperature
        }
    )

    return response.text
if __name__ == "__main__":
    prompt = "Write a short description for a vitamin C face serum."
    result = generate_content(prompt)
    print(result)
