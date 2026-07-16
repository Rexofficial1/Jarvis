"""
High-level assistant orchestrator for Jarvis.
"""

from __future__ import annotations

from core.router import Router


class Assistant:
    """
    Central AI orchestrator.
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
        return self._router.ask(prompt)

    def clear(self) -> None:
        self._router.clear()

    def new_conversation(self) -> None:
        self._router.new_conversation()

    def history(self):
        return self._router.history()

    def load_conversation(
        self,
        conversation_id: str,
    ) -> None:
        self._router.load_conversation(
            conversation_id
        )
