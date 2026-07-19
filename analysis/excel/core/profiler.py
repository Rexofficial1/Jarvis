"""
Worksheet profiler.

Scores every worksheet and selects the most likely
data sheet in the workbook.
"""

from __future__ import annotations

from openpyxl.workbook.workbook import Workbook

from .header_detector import HeaderDetector
from ..models import WorksheetProfile


class WorksheetProfiler:

    def __init__(self) -> None:
        self._detector = HeaderDetector()

    def profile(
        self,
        workbook: Workbook,
    ) -> WorksheetProfile:

        best_profile = None
        best_score = float("-inf")

        for sheet in workbook.worksheets:

            # Ignore VBA / macro helper sheets
            if sheet.title.lower() == "vba":
                continue

            header = self._detector.detect(sheet)

            data_rows = max(
                sheet.max_row - header.row,
                0,
            )

            score = header.score

            # Reward sheets with actual data
            score += min(data_rows, 100) * 0.2

            # Penalize almost-empty sheets
            if data_rows < 5:
                score -= 20

            profile = WorksheetProfile(
                sheet=sheet,
                header_row=header.row,
                header_score=score,
                headers=header.headers,
                data_rows=data_rows,
            )

            if best_profile is None or score > best_score:
                best_profile = profile
                best_score = score

        if best_profile is None:
            raise RuntimeError(
                "No suitable worksheet found."
            )

        return best_profile
