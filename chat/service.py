"""
High-level chat service for Jarvis.
"""

from __future__ import annotations

from pathlib import Path
from uuid import uuid4

from chat.engine import ChatEngine
from chat.session import ConversationSession
from memory.manager import MemoryManager
from prompts.loader import PromptLoader


class ChatService:
    """
    Public conversation interface for Jarvis.

    Owns the active conversation session and coordinates
    interaction with the chat engine and persistent storage.
    """

    def __init__(
        self,
        engine: ChatEngine,
        memory: MemoryManager,
        max_messages: int = 20,
    ) -> None:
        self._engine = engine
        self._memory = memory

        self._session = ConversationSession(max_messages)
        self._conversation_id = str(uuid4())

        self._prompts = PromptLoader(Path("prompts"))

    def ask(self, prompt: str) -> str:
        """
        Send a prompt to the assistant and persist the conversation.
        """

        if self._session.message_count() == 0:
            self._session.add_system(
                self._prompts.load("system")
            )

        self._session.add_user(prompt)

        reply = self._engine.chat(self._session)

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
        """
        Start a brand-new conversation.
        """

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
        """
        Load a saved conversation.
        """

        self._session = self._memory.load_session(
            conversation_id
        )

        self._conversation_id = conversation_id

    def history(self) -> list[dict[str, str]]:
        """
        Return saved conversations.
        """

        return self._memory.list_sessions()

    def clear(self) -> None:
        """
        Clear only the in-memory conversation.
        """

        self._session.clear()

    def message_count(self) -> int:
        """
        Return the number of messages in the current session.
        """

        return self._session.message_count()

    @property
    def session(self) -> ConversationSession:
        """
        Return the active conversation session.
        """

        return self._session
