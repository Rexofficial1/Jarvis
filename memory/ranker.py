"""
Memory ranking services for Jarvis.
"""

from __future__ import annotations

from datetime import datetime

from core.settings import Settings


class MemoryRanker:
    """
    Post-process retrieved memories before they are sent
    to the prompt builder.
    """

    def __init__(
        self,
        settings: Settings,
    ) -> None:

        self._settings = settings

    def remove_duplicates(
        self,
        messages: list[dict],
    ) -> list[dict]:

        seen: set[tuple[str, str]] = set()
        unique: list[dict] = []

        for message in messages:

            key = (
                message.get("role", ""),
                message.get("content", ""),
            )

            if key in seen:
                continue

            seen.add(key)
            unique.append(message)

        return unique

    def limit(
        self,
        messages: list[dict],
    ) -> list[dict]:

        return messages[
            : self._settings.memory_context_limit
        ]

    def _parse_timestamp(
        self,
        message: dict,
    ) -> datetime | None:

        value = message.get("created_at")

        if not value:
            return None

        if isinstance(value, datetime):
            return value

        try:
            return datetime.fromisoformat(str(value))
        except (TypeError, ValueError):
            return None

    def _score_message(
        self,
        message: dict,
        query: str,
    ) -> float:

        content = message.get(
            "content",
            "",
        ).lower()

        score = 0.0

        for keyword in query.lower().split():

            keyword = keyword.strip()

            if keyword:

                score += (
                    content.count(keyword)
                    * self._settings.memory_keyword_weight
                )

        return score

    def rank(
        self,
        messages: list[dict],
        query: str = "",
    ) -> list[dict]:

        messages = self.remove_duplicates(messages)

        if query:

            messages = sorted(
                messages,
                key=lambda message: self._score_message(
                    message,
                    query,
                ),
                reverse=True,
            )

        return self.limit(messages)
