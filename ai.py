from google import genai
from config import GEMINI_API

# Create Gemini client
client = genai.Client(api_key=GEMINI_API)


def ask_ai(question):
    try:

        prompt = f"""
You are Jarvis, an intelligent AI desktop assistant.

Instructions:
- Answer naturally and accurately.
- If the user asks for code, provide complete working code.
- If the user asks for a detailed explanation, provide one.
- Otherwise, answer normally.
- Do not use Markdown headings unless the user requests them.

User:
{question}
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text.strip()

    except Exception as e:
        print("Gemini Error:", e)
        return "Sorry, I couldn't connect to Gemini."