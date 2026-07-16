"""
Request router for Jarvis.
"""

from __future__ import annotations

from pathlib import Path

from agents.chat import ChatAgent
from agents.document import DocumentAgent


class Router:
    """
    Routes user requests to the appropriate agent.
    """

    def __init__(
        self,
        chat_agent: ChatAgent,
        document_agent: DocumentAgent,
    ) -> None:
        self._chat_agent = chat_agent
        self._document_agent = document_agent

    def _is_document_request(
        self,
        prompt: str,
    ) -> bool:

        suffix = Path(prompt.strip()).suffix.lower()

        return suffix in (
            ".txt",
            ".md",
        )

    def ask(
        self,
        prompt: str,
    ) -> str:

        if self._is_document_request(prompt):
            return self._document_agent.handle(prompt)

        return self._chat_agent.handle(prompt)

    def clear(self) -> None:
        self._chat_agent.clear()

    def new_conversation(self) -> None:
        self._chat_agent.new_conversation()

    def history(self):
        return self._chat_agent.history()

    def load_conversation(
        self,
        conversation_id: str,
    ) -> None:
        self._chat_agent.load_conversation(
            conversation_id
        )
