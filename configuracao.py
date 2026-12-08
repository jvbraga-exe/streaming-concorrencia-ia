import os
from pathlib import Path

from dotenv import load_dotenv

MODELO = "openai/gpt-oss-20b"


def carregar_ambiente() -> None:
    load_dotenv(Path(__file__).with_name(".env"), encoding="utf-8-sig")
    if not os.getenv("GROQ_API_KEY", "").strip():
        raise SystemExit("Preencha GROQ_API_KEY no .env da demonstração ou no ambiente.")
