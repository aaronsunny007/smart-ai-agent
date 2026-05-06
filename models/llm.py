import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")


def get_llm_response(prompt: str):
    system = """
You are a precise assistant.

Rules:
- Be direct
- No guessing
- No generic answers
- If unsure say: I don't know
- Keep answers short
"""

    full_prompt = system + "\n\n" + prompt

    try:
        response = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-4o-mini",
                "messages": [
                    {"role": "user", "content": full_prompt}
                ],
                "temperature": 0.3
            }
        )

        data = response.json()

        # 🔥 DEBUG SAFE CHECK
        if "choices" not in data:
            return f"LLM API error: {data}"

        return data["choices"][0]["message"]["content"]

    except Exception as e:
        return f"LLM error: {str(e)}"