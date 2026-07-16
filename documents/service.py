"""
Document service for Jarvis.
"""

from __future__ import annotations

from pathlib import Path

from documents.document import Document
from documents.loader import load


class DocumentService:

    def open(
        self,
        path: str | Path,
    ) -> Document:
        return load(path)

    def supported_types(self) -> tuple[str, ...]:
        return (
            ".txt",
            ".md",
        )
