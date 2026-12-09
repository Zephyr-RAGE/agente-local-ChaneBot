
import ollama
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

MODEL = os.getenv("OLLAMA_MODEL")
HOST = os.getenv("OLLAMA_HOST")

if not MODEL:
    raise ValueError("No se encontró OLLAMA_MODEL en el archivo .env")

if not HOST:
    raise ValueError("No se encontró OLLAMA_HOST en el archivo .env")

client = ollama.Client(host=HOST)


def ask_model(message: str):
    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": message
            }
        ],
        stream=True
    )

    for chunk in response:
        content = chunk["message"]["content"]

        if content:
            print(content, end="", flush=True)

    print()
