"""
Application container for Jarvis.
"""

from __future__ import annotations

from pathlib import Path

from chat.engine import ChatEngine
from chat.service import ChatService
from core.assistant import Assistant
from core.logger import get_logger
from core.router import Router
from core.settings import settings
from database.sqlite import SQLiteDatabase
from memory.manager import MemoryManager
from models.ollama import OllamaClient


class JarvisApplication:
    """
    Owns all long-lived shared application services.
    """

    def __init__(self) -> None:
        self.settings = settings
        self.logger = get_logger(__name__)

        self.database = SQLiteDatabase(
            Path("database") / "jarvis.db"
        )

        self.memory = MemoryManager(
            self.database
        )

        self.ollama = OllamaClient()

        self.chat_engine = ChatEngine(
            self.ollama
        )

        self.chat = ChatService(
            engine=self.chat_engine,
            memory=self.memory,
        )

        self.router = Router(
            self.chat
        )

        self.assistant = Assistant(
            self.router
        )

        self.logger.info(
            "%s %s initialized.",
            self.settings.app_name,
            self.settings.app_version,
        )

    def health_check(self) -> dict[str, str]:
        return {
            "application": "OK",
            "settings": "OK",
            "logger": "OK",
            "database": "OK",
            "memory": "OK",
            "ollama_server": (
                "OK"
                if self.ollama.is_running()
                else "OFFLINE"
            ),
        }

    def shutdown(self) -> None:
        self.ollama.close()
        self.database.close()
