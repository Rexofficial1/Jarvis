"""
Universal document loader.
"""

from __future__ import annotations

from pathlib import Path

from documents.document import Document
from documents import excel
from documents import pdf
from documents import text


SUPPORTED_TYPES = {
    ".txt": text.load,
    ".md": text.load,
    ".pdf": pdf.load,
    ".xlsx": excel.load,
    ".xlsm": excel.load,
}


def load(path: str | Path) -> Document:
    """
    Load any supported document.
    """

    file_path = Path(path)

    suffix = file_path.suffix.lower()

    loader = SUPPORTED_TYPES.get(suffix)

    if loader is None:
        raise ValueError(
            f"Unsupported document type: {suffix}"
        )

    return loader(file_path)
