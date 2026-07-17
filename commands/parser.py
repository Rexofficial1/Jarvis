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

        return Command(
            action=action.lower(),
            target=target,
        )
