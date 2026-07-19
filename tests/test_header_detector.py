"""
Tests for HeaderDetector.
"""

from __future__ import annotations

import unittest

from openpyxl import Workbook

from analysis.excel.core.header_detector import HeaderDetector


class TestHeaderDetector(unittest.TestCase):

    def test_detect_simple_header(self):

        wb = Workbook()
        ws = wb.active

        ws.append(["Title"])
        ws.append(["Generated"])
        ws.append([
            "Barcode",
            "Article",
            "Category",
            "Current Qty",
            "Sale",
        ])

        detector = HeaderDetector()

        result = detector.detect(ws)

        self.assertEqual(result.row, 3)

    def test_detect_sales_header(self):

        wb = Workbook()
        ws = wb.active

        ws.append(["Report"])
        ws.append([
            "DATE",
            "MOSMIAT",
            "ATRIUM",
            "FPS",
            "NET AMOUNT",
        ])

        detector = HeaderDetector()

        result = detector.detect(ws)

        self.assertEqual(result.row, 2)

    def test_detect_empty_sheet(self):

        wb = Workbook()
        ws = wb.active

        detector = HeaderDetector()

        result = detector.detect(ws)

        self.assertEqual(result.row, 1)

    def test_score_prefers_keyword_row(self):

        wb = Workbook()
        ws = wb.active

        ws.append([
            "Hello",
            "World",
            "Example",
            "Text",
        ])

        ws.append([
            "Barcode",
            "Article",
            "Category",
            "Sale",
        ])

        detector = HeaderDetector()

        result = detector.detect(ws)

        self.assertEqual(result.row, 2)

    def test_numeric_row_not_selected(self):

        wb = Workbook()
        ws = wb.active

        ws.append([
            10,
            20,
            30,
            40,
        ])

        ws.append([
            "Barcode",
            "Article",
            "Current Qty",
            "Sale",
        ])

        detector = HeaderDetector()

        result = detector.detect(ws)

        self.assertEqual(result.row, 2)


if __name__ == "__main__":
    unittest.main()
