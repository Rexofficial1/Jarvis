"""
Document agent for Jarvis.
"""

from __future__ import annotations

from pathlib import Path

from agents.base import Agent
from documents.service import DocumentService


class DocumentAgent(Agent):
    """
    Handles document-related requests.
    """

    name = "document"
    description = "Loads and analyzes documents."

    def __init__(
        self,
        documents: DocumentService,
    ) -> None:
        self._documents = documents

    def can_handle(
        self,
        prompt: str,
    ) -> bool:
        """
        Temporary implementation.

        Intelligent routing will replace this later.
        """
        return False

    def handle(
        self,
        prompt: str,
    ) -> str:
        """
        Load a document from a file path.
        """

        document = self._documents.open(
            Path(prompt)
        )

        return (
            f"Loaded '{document.title}' "
            f"({document.word_count()} words)"
        )
