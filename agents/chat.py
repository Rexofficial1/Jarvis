"""
Chat agent for Jarvis.
"""

from __future__ import annotations

from agents.base import Agent
from chat.service import ChatService


class ChatAgent(Agent):
    """
    Default conversational agent.
    """

    name = "chat"
    description = "Handles general conversation."

    def __init__(
        self,
        chat: ChatService,
    ) -> None:
        self._chat = chat

    def can_handle(
        self,
        prompt: str,
    ) -> bool:
        return True

    def handle(
        self,
        prompt: str,
    ) -> str:
        return self._chat.ask(prompt)

    def clear(self) -> None:
        self._chat.clear()

    def new_conversation(self) -> None:
        self._chat.new_conversation()

    def history(self):
        return self._chat.history()

    def load_conversation(
        self,
        conversation_id: str,
    ) -> None:
        self._chat.load_conversation(
            conversation_id
        )
