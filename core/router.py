"""
Request router for Jarvis.
"""

from __future__ import annotations

from chat.service import ChatService


class Router:
    """
    Routes user requests to the appropriate service.

    Future routing targets:

    - Chat
    - Coder
    - Vision
    - Documents
    - Browser
    - Automation
    """

    def __init__(
        self,
        chat: ChatService,
    ) -> None:
        self._chat = chat

    def ask(
        self,
        prompt: str,
    ) -> str:
        """
        Route a user request.

        Router v1 sends every request to ChatService.
        """

        return self._chat.ask(prompt)