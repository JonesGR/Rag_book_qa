import requests

LM_STUDIO_URL = "http://localhost:1234/v1/chat/completions"

def ask_llm(context: str, question: str):
    prompt = f"""
Odpowiadaj wyłącznie na podstawie kontekstu.

KONTEKST:
{context}

PYTANIE:
{question}
"""

    response = requests.post(
        LM_STUDIO_URL,
        json={
            "model": "llama-3.1-8b-instruct",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.2
        }
    )

    return response.json()["choices"][0]["message"]["content"]