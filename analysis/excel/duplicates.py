"""
Duplicate detection utilities.
"""

from __future__ import annotations

from collections import Counter
from openpyxl.worksheet.worksheet import Worksheet


class DuplicateDetector:

    def analyze(
        self,
        sheet: Worksheet,
        mapping: dict[str, str],
    ) -> dict:

        headers = {
            str(cell.value).strip(): index + 1
            for index, cell in enumerate(sheet[1])
            if cell.value
        }

        barcode_header = mapping.get("barcode")

        if barcode_header is None:
            return {
                "duplicate_count": 0,
                "duplicates": [],
            }

        barcode_col = headers.get(barcode_header)

        values = []

        for row in range(2, sheet.max_row + 1):

            value = sheet.cell(row, barcode_col).value

            if value is None:
                continue

            value = str(value).strip()

            if value:
                values.append(value)

        counts = Counter(values)

        duplicates = sorted(
            [
                barcode
                for barcode, count in counts.items()
                if count > 1
            ]
        )

        return {
            "duplicate_count": len(duplicates),
            "duplicates": duplicates,
        }
