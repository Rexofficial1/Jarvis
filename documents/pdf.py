"""
PDF document reader for Jarvis.
"""

from __future__ import annotations

from pathlib import Path

from pypdf import PdfReader

from documents.document import Document


def load(path: str | Path) -> Document:
    """
    Load a PDF document.
    """

    file_path = Path(path)

    reader = PdfReader(file_path)

    pages = []

    for page in reader.pages:
        pages.append(page.extract_text() or "")

    text = "\n".join(pages)

    return Document(
        path=str(file_path),
        file_type=".pdf",
        title=file_path.stem,
        text=text,
        page_count=len(reader.pages),
    )
