"""
High-level assistant orchestrator for Jarvis.
"""

from __future__ import annotations

from commands.dispatcher import CommandDispatcher
from commands.executor import CommandExecutor
from core.router import Router


class Assistant:
    """
    Central AI orchestrator.
    """

    def __init__(
        self,
        router: Router,
        dispatcher: CommandDispatcher,
        executor: CommandExecutor,
    ) -> None:

        self._router = router
        self._dispatcher = dispatcher
        self._executor = executor

    def ask(
        self,
        prompt: str,
    ) -> str:

        command = self._dispatcher.dispatch(prompt)

        if command is not None:
            return self._executor.execute(command)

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
