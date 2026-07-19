"""
Natural language command parser.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class Command:
    action: str
    target: str


class CommandParser:

    ACTION_ALIASES = {
        "analyze": "analyze",
        "analyse": "analyze",
        "open": "open",
        "load": "open",
        "review": "analyze",
        "inspect": "analyze",
        "summarize": "summarize",
        "summary": "summarize",
    }

    def parse(
        self,
        text: str,
    ) -> Command | None:

        text = text.strip()

        if not text:
            return None

        parts = text.split(maxsplit=1)

        if len(parts) != 2:
            return None

        action, target = parts

        action = self.ACTION_ALIASES.get(
            action.lower(),
            action.lower(),
        )

        return Command(
            action=action,
            target=target.strip(),
        )
