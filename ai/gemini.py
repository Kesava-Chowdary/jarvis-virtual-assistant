from google import genai
from config import GEMINI_API
from ai.memory import add_user, add_jarvis, get_context

# Create Gemini client
client = genai.Client(api_key=GEMINI_API)


def ask_ai(question):
    try:

        add_user(question)

        context = get_context()

        prompt = f"""
You are Jarvis, an intelligent AI desktop assistant.

Previous Conversation:
{context}

Instructions:
- Continue the conversation naturally.
- Remember previous messages.
- Answer accurately.
- If the user asks for code, provide complete working code.
- Do not mention that you were given conversation history.

Current User Message:
{question}
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        answer = response.text.strip()

        add_jarvis(answer)

        return answer

    except Exception as e:
        print("Gemini Error:", e)
        return "Sorry, I couldn't connect to Gemini."