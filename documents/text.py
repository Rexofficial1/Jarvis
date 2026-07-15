"""
Plain text document reader.
"""

from __future__ import annotations

from pathlib import Path

from documents.document import Document


def load(path: str | Path) -> Document:
    """
    Load a text or markdown document.
    """

    file_path = Path(path)

    text = file_path.read_text(
        encoding="utf-8"
    )

    return Document(
        path=str(file_path),
        file_type=file_path.suffix.lower(),
        title=file_path.stem,
        text=text,
    )
