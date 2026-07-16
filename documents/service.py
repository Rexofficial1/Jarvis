"""
Document service for Jarvis.
"""

from __future__ import annotations

from pathlib import Path

from documents.document import Document
from documents.loader import SUPPORTED_TYPES, load


class DocumentService:

    def open(
        self,
        path: str | Path,
    ) -> Document:
        return load(path)

    def can_open(
        self,
        path: str | Path,
    ) -> bool:

        suffix = Path(path).suffix.lower()

        return suffix in SUPPORTED_TYPES

    def supported_types(self) -> tuple[str, ...]:

        return tuple(
            sorted(SUPPORTED_TYPES.keys())
        )
