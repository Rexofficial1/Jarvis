"""
Common document model for Jarvis.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Document:
    """
    Represents a document loaded into Jarvis.

    All document readers (PDF, Word, Excel, Text)
    return this object.
    """

    path: str
    file_type: str
    text: str

    title: str = ""
    author: str = ""

    page_count: int = 0

    metadata: dict[str, str] = field(
        default_factory=dict
    )

    def word_count(self) -> int:
        """
        Return the number of words.
        """
        return len(self.text.split())

    def character_count(self) -> int:
        """
        Return the number of characters.
        """
        return len(self.text)

    def is_empty(self) -> bool:
        """
        Return True if the document contains no text.
        """
        return not self.text.strip()
