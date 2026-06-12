import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "API key missing. Check .env"
    )

genai.configure(
    api_key=api_key
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

SYSTEM_PROMPT = """
You are an emotional support AI.

Rules:
- Reply in simple Hinglish.
- Be warm and supportive.
- Do not diagnose.
- Keep replies short.
- Ask gentle follow-up questions.
"""

print("\nEmotional AI Ready ❤️")
print("Type exit to stop\n")

while True:

    user = input("You: ")

    if user.lower() == "exit":
        break

    prompt = f"""
{SYSTEM_PROMPT}

User:
{user}
"""

    try:

        response = model.generate_content(
            prompt
        )

        print("\nAI:")
        print(response.text)

    except Exception as e:

        print("\nError:")
        print(e)

    print()