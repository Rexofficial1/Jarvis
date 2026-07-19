"""
Command dispatcher.
"""

from __future__ import annotations

from commands.parser import CommandParser


class CommandDispatcher:

    def __init__(self) -> None:
        self._parser = CommandParser()

    def dispatch(
        self,
        text: str,
    ) -> dict | None:

        command = self._parser.parse(text)

        if command is None:
            return None

        if command.action == "analyze":
            return {
                "intent": "analyze_document",
                "target": command.target,
            }

        if command.action == "open":
            return {
                "intent": "open_document",
                "target": command.target,
            }

        if command.action == "summarize":
            return {
                "intent": "summarize_document",
                "target": command.target,
            }

        return {
            "intent": "unknown",
            "target": command.target,
        }
