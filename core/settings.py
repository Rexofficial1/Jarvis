from pathlib import Path
import os

from dotenv import load_dotenv
from pydantic import BaseModel

ROOT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(ROOT_DIR / ".env")


class Settings(BaseModel):
    app_name: str = os.getenv("APP_NAME", "Jarvis")
    app_version: str = os.getenv("APP_VERSION", "0.1.0")

    ollama_host: str = os.getenv(
        "OLLAMA_HOST",
        "http://127.0.0.1:11434",
    )

    chat_model: str = os.getenv(
        "CHAT_MODEL",
        "qwen3:4b",
    )

    coder_model: str = os.getenv(
        "CODER_MODEL",
        "qwen-local:latest",
    )

    vision_model: str = os.getenv(
        "VISION_MODEL",
        "qwen2.5vl:3b",
    )

    ollama_timeout: int = int(
        os.getenv("OLLAMA_TIMEOUT", "300")
    )

    ollama_retry_count: int = int(
        os.getenv("OLLAMA_RETRY_COUNT", "3")
    )

    ollama_retry_delay: float = float(
        os.getenv("OLLAMA_RETRY_DELAY", "1.0")
    )

    # -----------------------------
    # Memory Ranking
    # -----------------------------

    memory_context_limit: int = int(
        os.getenv("MEMORY_CONTEXT_LIMIT", "5")
    )

    memory_keyword_weight: float = float(
        os.getenv("MEMORY_KEYWORD_WEIGHT", "1.0")
    )

    memory_recency_weight: float = float(
        os.getenv("MEMORY_RECENCY_WEIGHT", "0.5")
    )

    log_level: str = os.getenv(
        "LOG_LEVEL",
        "INFO",
    )


settings = Settings()
