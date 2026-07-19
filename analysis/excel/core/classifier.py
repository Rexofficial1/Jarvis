"""
Workbook classifier.

Uses the worksheet profiler to identify the best
worksheet and workbook type.
"""

from __future__ import annotations

from openpyxl.workbook.workbook import Workbook

from ..models import WorkbookProfile
from .profiler import WorksheetProfiler


class WorkbookClassifier:

    def __init__(self) -> None:
        self._profiler = WorksheetProfiler()

    def classify(
        self,
        workbook: Workbook,
    ) -> WorkbookProfile:

        profile = self._profiler.profile(workbook)

        workbook_type = self._detect_type(
            profile.headers,
        )

        confidence = min(
            100,
            int(profile.header_score),
        )

        return WorkbookProfile(
            workbook_type=workbook_type,
            sheet=profile.sheet,
            header_row=profile.header_row,
            headers=profile.headers,
            confidence=confidence,
        )

    def _detect_type(
        self,
        headers: list[str],
    ) -> str:

        normalized = {
            h.lower().strip()
            for h in headers
        }

        inventory = {
            "barcode",
            "article",
        }

        sales = {
            "date",
            "net amount",
        }

        master = {
            "barcode",
            "cost price",
            "retail price",
        }

        allocation = {
            "required qty",
        }

        if inventory.issubset(normalized):
            return "inventory"

        if sales.issubset(normalized):
            return "daily_sales"

        if master.issubset(normalized):
            return "master"

        if allocation.issubset(normalized):
            return "allocation"

        return "unknown"
