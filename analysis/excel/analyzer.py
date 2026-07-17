"""
Unified Excel workbook analyzer.
"""

from __future__ import annotations

from openpyxl import load_workbook

from .duplicates import DuplicateDetector
from .inventory import InventoryAnalyzer
from .quality import QualityScanner
from .recommendations import RecommendationEngine
from .schema import detect_schema
from .supply_chain import SupplyChainAnalyzer


class ExcelAnalyzer:

    def analyze(self, workbook_path: str) -> dict:

        workbook = load_workbook(
            workbook_path,
            data_only=True,
        )

        sheet = workbook.active

        headers = [
            str(cell.value).strip()
            for cell in sheet[1]
            if cell.value
        ]

        mapping = detect_schema(headers)

        inventory = InventoryAnalyzer().summarize(
            sheet,
            mapping,
        )

        quality = QualityScanner().analyze(
            sheet,
            mapping,
        )

        duplicates = DuplicateDetector().analyze(
            sheet,
            mapping,
        )

        supply_chain = SupplyChainAnalyzer().analyze(
            sheet,
            mapping,
        )

        recommendations = RecommendationEngine().generate(
            inventory,
            quality,
            supply_chain,
        )

        return {
            "workbook": workbook_path,
            "sheet": sheet.title,
            "schema": mapping,
            "inventory": inventory,
            "quality": quality,
            "duplicates": duplicates,
            "supply_chain": supply_chain,
            "recommendations": recommendations,
        }

