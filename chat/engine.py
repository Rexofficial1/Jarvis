"""
Jarvis Chat Engine.

Stateless conversation engine responsible only for sending
conversation history to the configured language model.
"""

from __future__ import annotations

from chat.session import ConversationSession
from models.ollama import OllamaClient


class ChatEngine:
    """
    Stateless chat engine.

    Conversation history is managed by ConversationSession.
    This class only communicates with the model.
    """

    def __init__(self, ollama: OllamaClient) -> None:
        self._ollama = ollama

    def chat(self, session: ConversationSession) -> str:
        """
        Send the supplied conversation session to the language model.

        Args:
            session:
                Conversation to send.

        Returns:
            Assistant response text.
        """

        response = self._ollama.chat(
            session.ollama_messages()
        )

        message = response.get("message", {})

        return message.get("content", "")
