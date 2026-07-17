"""
Request router for Jarvis.
"""

from __future__ import annotations

from agents.chat import ChatAgent
from agents.document import DocumentAgent
from documents.service import DocumentService


class Router:
    """
    Routes user requests to the appropriate agent.
    """

    def __init__(
        self,
        chat_agent: ChatAgent,
        document_agent: DocumentAgent,
        document_service: DocumentService,
    ) -> None:

        self._chat_agent = chat_agent
        self._document_agent = document_agent
        self._document_service = document_service

    def ask(
        self,
        prompt: str,
    ) -> str:

        if self._document_service.can_open(prompt):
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
