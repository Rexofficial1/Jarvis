"""
Conversation session management for Jarvis.
"""

from __future__ import annotations

from collections import deque

from chat.message import ChatMessage


class ConversationSession:
    """
    Maintains the in-memory conversation history.

    This class is intentionally independent of persistent memory.
    """

    def __init__(self, max_messages: int = 20) -> None:
        if max_messages < 1:
            raise ValueError("max_messages must be greater than zero.")

        self._messages: deque[ChatMessage] = deque(maxlen=max_messages)

    def add_message(self, message: ChatMessage) -> None:
        """
        Add an existing ChatMessage.

        Primarily used when restoring a conversation from persistent storage.
        """
        self._messages.append(message)

    def add_user(self, content: str) -> None:
        """Add a user message."""
        self.add_message(ChatMessage("user", content))

    def add_assistant(self, content: str) -> None:
        """Add an assistant message."""
        self.add_message(ChatMessage("assistant", content))

    def add_system(self, content: str) -> None:
        """Add a system message."""
        self.add_message(ChatMessage("system", content))

    def clear(self) -> None:
        """Remove all conversation history."""
        self._messages.clear()

    def message_count(self) -> int:
        """Return the number of stored messages."""
        return len(self._messages)

    def messages(self) -> tuple[ChatMessage, ...]:
        """Return all stored messages."""
        return tuple(self._messages)

    def ollama_messages(self) -> list[dict[str, str]]:
        """
        Return conversation history formatted for the Ollama Chat API.
        """
        return [message.to_dict() for message in self._messages]
