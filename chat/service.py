"""
High-level chat service for Jarvis.
"""

from __future__ import annotations

from pathlib import Path
from uuid import uuid4

from chat.engine import ChatEngine
from chat.prompt_builder import PromptBuilder
from chat.session import ConversationSession
from memory.manager import MemoryManager
from memory.retrieval import MemoryRetriever
from prompts.loader import PromptLoader


class ChatService:
    """
    Public conversation interface for Jarvis.
    """

    def __init__(
        self,
        engine: ChatEngine,
        memory: MemoryManager,
        retriever: MemoryRetriever | None = None,
        max_messages: int = 20,
    ) -> None:

        self._engine = engine
        self._memory = memory
        self._retriever = retriever

        self._session = ConversationSession(max_messages)
        self._conversation_id = str(uuid4())

        self._prompts = PromptLoader(Path("prompts"))
        self._prompt_builder = PromptBuilder()

    def ask(
        self,
        prompt: str,
    ) -> str:
        """
        Send a prompt to the assistant.
        """

        if self._session.message_count() == 0:
            self._session.add_system(
                self._prompts.load("system")
            )

        self._session.add_user(prompt)

        retrieved_messages = []

        if self._retriever is not None:
            retrieved_messages = self._retriever.search_context(
                prompt,
                limit=5,
            )

        prompt_messages = self._prompt_builder.build(
            self._session,
            retrieved_messages=retrieved_messages,
        )

        reply = self._engine.chat(
            prompt_messages
        )

        self._session.add_assistant(reply)

        self._memory.save_session(
            conversation_id=self._conversation_id,
            session=self._session,
        )

        return reply

    def new_conversation(
        self,
        title: str = "New Conversation",
    ) -> None:

        self._session.clear()
        self._conversation_id = str(uuid4())

        self._memory.create_conversation(
            self._conversation_id,
            title,
        )

    def load_conversation(
        self,
        conversation_id: str,
    ) -> None:

        self._session = self._memory.load_session(
            conversation_id
        )

        self._conversation_id = conversation_id

    def history(self) -> list[dict[str, str]]:
        return self._memory.list_sessions()

    def clear(self) -> None:
        self._session.clear()

    def message_count(self) -> int:
        return self._session.message_count()

    @property
    def session(self) -> ConversationSession:
        return self._session
