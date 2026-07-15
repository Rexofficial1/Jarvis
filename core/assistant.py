"""
High-level assistant orchestrator for Jarvis.
"""

from __future__ import annotations

from core.router import Router


class Assistant:
    """
    Central AI orchestrator.

    The Assistant owns the Router.
    The Router decides which subsystem should
    process each request.
    """

    def __init__(
        self,
        router: Router,
    ) -> None:
        self._router = router

    def ask(
        self,
        prompt: str,
    ) -> str:
        """
        Process a user request.
        """

        return self._router.ask(prompt)

    def clear(self) -> None:
        self._router._chat.clear()

    def new_conversation(self) -> None:
        self._router._chat.new_conversation()

    def history(self):
        return self._router._chat.history()

    def load_conversation(
        self,
        conversation_id: str,
    ) -> None:
        self._router._chat.load_conversation(
            conversation_id
        )