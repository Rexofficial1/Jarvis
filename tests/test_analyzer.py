"""
Tests for ExcelAnalyzer.
"""

from __future__ import annotations

import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from analysis.excel.analyzer import ExcelAnalyzer


class TestExcelAnalyzer(unittest.TestCase):

    @patch("analysis.excel.analyzer.RecommendationEngine")
    @patch("analysis.excel.analyzer.SupplyChainAnalyzer")
    @patch("analysis.excel.analyzer.DuplicateDetector")
    @patch("analysis.excel.analyzer.QualityScanner")
    @patch("analysis.excel.analyzer.AnalyzerDispatcher")
    @patch("analysis.excel.analyzer.detect_schema")
    @patch("analysis.excel.analyzer.WorkbookClassifier")
    @patch("analysis.excel.analyzer.load_workbook")
    def test_analyze_inventory_workbook(
        self,
        mock_load_workbook,
        mock_classifier,
        mock_detect_schema,
        mock_dispatcher,
        mock_quality,
        mock_duplicates,
        mock_supply_chain,
        mock_recommendations,
    ):

        workbook = MagicMock()
        sheet = MagicMock()
        sheet.title = "Inventory"

        workbook.active = sheet
        mock_load_workbook.return_value = workbook

        profile = SimpleNamespace(
            workbook_type="inventory",
            sheet=sheet,
            header_row=3,
            headers=["Barcode", "Article"],
            confidence=95,
        )

        mock_classifier.return_value.classify.return_value = profile

        mapping = {"barcode": 1}
        mock_detect_schema.return_value = mapping

        analyzer = MagicMock()
        analyzer.summarize.return_value = {"rows": 100}
        mock_dispatcher.return_value.dispatch.return_value = analyzer

        mock_quality.return_value.analyze.return_value = {"quality": "ok"}
        mock_duplicates.return_value.analyze.return_value = {"duplicates": 0}
        mock_supply_chain.return_value.analyze.return_value = {"stock": "healthy"}
        mock_recommendations.return_value.generate.return_value = ["Looks good"]

        result = ExcelAnalyzer().analyze("sample.xlsx")

        self.assertEqual(result["workbook"], "sample.xlsx")
        self.assertEqual(result["workbook_type"], "inventory")
        self.assertEqual(result["confidence"], 95)
        self.assertEqual(result["sheet"], "Inventory")
        self.assertEqual(result["header_row"], 3)
        self.assertEqual(result["analysis"], {"rows": 100})
        self.assertEqual(result["quality"], {"quality": "ok"})
        self.assertEqual(result["duplicates"], {"duplicates": 0})
        self.assertEqual(result["supply_chain"], {"stock": "healthy"})
        self.assertEqual(result["recommendations"], ["Looks good"])

        mock_load_workbook.assert_called_once_with(
            "sample.xlsx",
            data_only=True,
        )


if __name__ == "__main__":
    unittest.main()
