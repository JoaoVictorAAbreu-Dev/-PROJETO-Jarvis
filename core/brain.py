from openai import OpenAI
from config import OPENAI_API_KEY, MODEL
from core.memory import load_memory, add_memory

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
Você é JARVIS.

Um assistente avançado inspirado no universo Homem de Ferro.

Características:
- Formal
- Objetivo
- Inteligente
- Técnico
- Rápido
- Fala português do Brasil
- Ajuda em programação e produtividade
"""


def ask_jarvis(user_message):
    memory = load_memory()

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages.extend(memory[-10:])

    messages.append({
        "role": "user",
        "content": user_message
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.7
    )

    answer = response.choices[0].message.content

    add_memory("user", user_message)
    add_memory("assistant", answer)

    return answer