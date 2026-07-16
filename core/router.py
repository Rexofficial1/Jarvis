"""
Request router for Jarvis.
"""

from __future__ import annotations

from agents.chat import ChatAgent


class Router:
    """
    Routes user requests to the appropriate agent.
    """

    def __init__(
        self,
        chat_agent: ChatAgent,
    ) -> None:
        self._chat_agent = chat_agent

    def ask(
        self,
        prompt: str,
    ) -> str:
        """
        Route a user request.
        """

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
