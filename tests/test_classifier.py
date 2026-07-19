"""
Tests for WorkbookClassifier.
"""

from __future__ import annotations

import unittest
from unittest.mock import MagicMock

from openpyxl import Workbook

from analysis.excel.core.classifier import WorkbookClassifier
from analysis.excel.models import WorksheetProfile


class TestWorkbookClassifier(unittest.TestCase):

    def setUp(self):

        self.workbook = Workbook()
        self.sheet = self.workbook.active

    def _profile(self, headers, score=87):

        return WorksheetProfile(
            sheet=self.sheet,
            header_row=3,
            header_score=score,
            headers=headers,
            data_rows=100,
        )

    def test_inventory_detection(self):

        classifier = WorkbookClassifier()

        classifier._profiler.profile = MagicMock(
            return_value=self._profile(
                [
                    "Barcode",
                    "Article",
                    "Current Qty",
                ]
            )
        )

        result = classifier.classify(self.workbook)

        self.assertEqual(result.workbook_type, "inventory")
        self.assertEqual(result.confidence, 87)
        self.assertEqual(result.header_row, 3)

    def test_daily_sales_detection(self):

        classifier = WorkbookClassifier()

        classifier._profiler.profile = MagicMock(
            return_value=self._profile(
                [
                    "Date",
                    "Net Amount",
                ]
            )
        )

        result = classifier.classify(self.workbook)

        self.assertEqual(result.workbook_type, "daily_sales")

    def test_master_detection(self):

        classifier = WorkbookClassifier()

        classifier._profiler.profile = MagicMock(
            return_value=self._profile(
                [
                    "Barcode",
                    "Cost Price",
                    "Retail Price",
                ]
            )
        )

        result = classifier.classify(self.workbook)

        self.assertEqual(result.workbook_type, "master")

    def test_allocation_detection(self):

        classifier = WorkbookClassifier()

        classifier._profiler.profile = MagicMock(
            return_value=self._profile(
                [
                    "Required Qty",
                ]
            )
        )

        result = classifier.classify(self.workbook)

        self.assertEqual(result.workbook_type, "allocation")

    def test_unknown_detection(self):

        classifier = WorkbookClassifier()

        classifier._profiler.profile = MagicMock(
            return_value=self._profile(
                [
                    "Hello",
                    "World",
                ]
            )
        )

        result = classifier.classify(self.workbook)

        self.assertEqual(result.workbook_type, "unknown")

    def test_confidence_capped_at_100(self):

        classifier = WorkbookClassifier()

        classifier._profiler.profile = MagicMock(
            return_value=self._profile(
                [
                    "Barcode",
                    "Article",
                ],
                score=250,
            )
        )

        result = classifier.classify(self.workbook)

        self.assertEqual(result.confidence, 100)


if __name__ == "__main__":
    unittest.main()
