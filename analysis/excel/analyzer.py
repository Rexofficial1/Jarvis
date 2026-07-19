"""
Unified Excel workbook analyzer.
"""

from __future__ import annotations

from openpyxl import load_workbook

from .core.classifier import WorkbookClassifier
from .core.dispatcher import AnalyzerDispatcher
from .duplicates import DuplicateDetector
from .quality import QualityScanner
from .recommendations import RecommendationEngine
from .schema import detect_schema
from .supply_chain import SupplyChainAnalyzer


class ExcelAnalyzer:

    def analyze(
        self,
        workbook_path: str,
    ) -> dict:

        workbook = load_workbook(
            workbook_path,
            data_only=True,
        )

        profile = WorkbookClassifier().classify(workbook)

        sheet = profile.sheet

        mapping = detect_schema(
            profile.headers,
        )

        analyzer = AnalyzerDispatcher().dispatch(
            profile.workbook_type,
        )

        analysis = analyzer.summarize(
            sheet,
            mapping,
            profile.header_row,
        )

        quality = QualityScanner().analyze(
            sheet,
            mapping,
            profile.header_row,
        )

        duplicates = DuplicateDetector().analyze(
            sheet,
            mapping,
            profile.header_row,
        )

        supply_chain = SupplyChainAnalyzer().analyze(
            sheet,
            mapping,
            profile.header_row,
        )

        recommendations = RecommendationEngine().generate(
            analysis,
            quality,
            supply_chain,
        )

        return {
            "workbook": workbook_path,
            "workbook_type": profile.workbook_type,
            "confidence": profile.confidence,
            "sheet": sheet.title,
            "header_row": profile.header_row,
            "analysis": analysis,
            "quality": quality,
            "duplicates": duplicates,
            "supply_chain": supply_chain,
            "recommendations": recommendations,
        }
