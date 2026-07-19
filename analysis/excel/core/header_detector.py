"""
Header row detection.

Scans the first rows of a worksheet and finds the
most probable table header.
"""

from __future__ import annotations

from openpyxl.worksheet.worksheet import Worksheet

from ..models import HeaderCandidate


HEADER_KEYWORDS = {
    "barcode",
    "article",
    "article code",
    "category",
    "main category",
    "sub category",
    "brand",
    "brand code",
    "sale",
    "sales",
    "sale qty",
    "current qty",
    "current quantity",
    "stock",
    "qty",
    "quantity",
    "balance",
    "cost",
    "cost price",
    "retail",
    "retail price",
    "date",
    "online",
    "net amount",
    "target",
    "required qty",
    "opening",
    "shop qty",
    "production qty",
    "h/o qty",
    "laam",
}


class HeaderDetector:

    def detect(
        self,
        sheet: Worksheet,
        max_scan_rows: int = 30,
    ) -> HeaderCandidate:

        best = HeaderCandidate(
            row=1,
            score=-1,
            headers=[],
        )

        scan_limit = min(
            max_scan_rows,
            sheet.max_row,
        )

        for row in range(1, scan_limit + 1):

            candidate = self._score_row(
                sheet,
                row,
            )

            if candidate.score > best.score:
                best = candidate

        return best

    def _score_row(
        self,
        sheet: Worksheet,
        row: int,
    ) -> HeaderCandidate:

        headers: list[str] = []

        score = 0.0

        text_cells = 0
        numeric_cells = 0

        for cell in sheet[row]:

            value = cell.value

            if value is None:
                continue

            text = str(value).strip()

            if not text:
                continue

            headers.append(text)

            lower = text.lower()

            if lower in HEADER_KEYWORDS:
                score += 10

            if any(keyword in lower for keyword in HEADER_KEYWORDS):
                score += 3

            if isinstance(value, (int, float)):
                numeric_cells += 1
            else:
                text_cells += 1

        score += text_cells * 0.5
        score -= numeric_cells * 0.5

        if len(headers) >= 4:
            score += 5

        return HeaderCandidate(
            row=row,
            score=score,
            headers=headers,
        )
