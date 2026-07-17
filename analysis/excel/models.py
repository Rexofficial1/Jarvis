"""
Shared models for Excel workbook intelligence.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from openpyxl.worksheet.worksheet import Worksheet


@dataclass(slots=True)
class HeaderCandidate:
    """
    Represents one possible header row.
    """

    row: int
    score: float
    headers: list[str] = field(default_factory=list)


@dataclass(slots=True)
class WorksheetProfile:
    """
    Profile describing one worksheet.
    """

    sheet: Worksheet
    header_row: int
    header_score: float
    headers: list[str]
    data_rows: int
    workbook_type: str = "unknown"


@dataclass(slots=True)
class WorkbookProfile:
    """
    Final workbook profile returned by the classifier.
    """

    workbook_type: str
    sheet: Worksheet
    header_row: int
    headers: list[str]
    confidence: int
