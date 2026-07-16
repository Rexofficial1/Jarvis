"""
Excel document reader for Jarvis.
"""

from __future__ import annotations

from pathlib import Path

from openpyxl import load_workbook

from documents.document import Document


def load(path: str | Path) -> Document:
    """
    Load an Excel workbook.
    """

    file_path = Path(path)

    workbook = load_workbook(
        file_path,
        data_only=True,
    )

    lines = []

    for sheet in workbook.worksheets:

        lines.append(
            f"{sheet.title} | Rows: {sheet.max_row} | Columns: {sheet.max_column}"
        )

    return Document(
        path=str(file_path),
        file_type=file_path.suffix.lower(),
        title=file_path.stem,
        text="\n".join(lines),
        metadata={
            "sheet_count": str(len(workbook.sheetnames)),
            "sheet_names": ", ".join(workbook.sheetnames),
        },
    )
