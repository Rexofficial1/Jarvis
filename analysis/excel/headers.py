"""
Excel header detection.
"""

from __future__ import annotations

from openpyxl.worksheet.worksheet import Worksheet


def detect_headers(sheet: Worksheet) -> list[str]:
    """
    Return the first non-empty row as headers.
    """

    for row in sheet.iter_rows(values_only=True):

        headers = [
            str(cell).strip()
            for cell in row
            if cell is not None and str(cell).strip()
        ]

        if headers:
            return headers

    return []
