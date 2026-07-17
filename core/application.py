from __future__ import annotations

from pathlib import Path

from agents.chat import ChatAgent
from agents.document import DocumentAgent
from chat.engine import ChatEngine
from chat.service import ChatService
from core.assistant import Assistant
from core.logger import get_logger
from core.router import Router
from core.services import ServiceRegistry
from core.settings import settings
from database.sqlite import SQLiteDatabase
from documents.service import DocumentService
from analysis.excel.analyzer import ExcelAnalyzer
from commands.dispatcher import CommandDispatcher
from commands.executor import CommandExecutor
from memory.manager import MemoryManager
from models.ollama import OllamaClient


class JarvisApplication:

    def __init__(self) -> None:

        self.settings = settings
        self.logger = get_logger(__name__)

        self.services = ServiceRegistry()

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

        self.document_service = DocumentService()

        self.excel_analyzer = ExcelAnalyzer()

        self.command_dispatcher = CommandDispatcher()

        self.command_executor = CommandExecutor(
            
            self.excel_analyzer,
        )

        self.chat_agent = ChatAgent(
            self.chat
        )

        self.document_agent = DocumentAgent(
            self.document_service
        )

        self.router = Router(
    self.chat_agent,
    self.document_agent,
    self.document_service,
)

        self.assistant = Assistant(
            self.router,
            self.command_dispatcher,
            self.command_executor,
        )

        self.services.register(
            "database",
            self.database,
        )

        self.services.register(
            "memory",
            self.memory,
        )

        self.services.register(
            "ollama",
            self.ollama,
        )

        self.services.register(
            "chat",
            self.chat,
        )

        self.services.register(
    "document_service",
    self.document_service,
)

        self.services.register(
            "excel_analyzer",
            self.excel_analyzer,
        )

        self.services.register(
            "command_dispatcher",
            self.command_dispatcher,
        )

        self.services.register(
            "command_executor",
            self.command_executor,
        )

        self.services.register(
            "chat_agent",
            self.chat_agent,
        )

        self.services.register(
            "document_agent",
            self.document_agent,
        )

        self.services.register(
            "router",
            self.router,
        )

        self.services.register(
            "assistant",
            self.assistant,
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

