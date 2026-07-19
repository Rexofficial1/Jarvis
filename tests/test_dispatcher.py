"""
Tests for AnalyzerDispatcher.
"""

from __future__ import annotations

import unittest

from analysis.excel.core.dispatcher import AnalyzerDispatcher
from analysis.excel.inventory import InventoryAnalyzer
from analysis.excel.daily_sales import DailySalesAnalyzer


class TestAnalyzerDispatcher(unittest.TestCase):

    def setUp(self):

        self.dispatcher = AnalyzerDispatcher()

    def test_inventory_dispatch(self):

        analyzer = self.dispatcher.dispatch("inventory")

        self.assertIsInstance(
            analyzer,
            InventoryAnalyzer,
        )

    def test_daily_sales_dispatch(self):

        analyzer = self.dispatcher.dispatch("daily_sales")

        self.assertIsInstance(
            analyzer,
            DailySalesAnalyzer,
        )

    def test_master_dispatch(self):

        analyzer = self.dispatcher.dispatch("master")

        self.assertIsInstance(
            analyzer,
            InventoryAnalyzer,
        )

    def test_allocation_dispatch(self):

        analyzer = self.dispatcher.dispatch("allocation")

        self.assertIsInstance(
            analyzer,
            InventoryAnalyzer,
        )

    def test_unknown_dispatch(self):

        analyzer = self.dispatcher.dispatch("unknown")

        self.assertIsInstance(
            analyzer,
            InventoryAnalyzer,
        )

    def test_case_insensitive_dispatch(self):

        analyzer = self.dispatcher.dispatch("InVeNtOrY")

        self.assertIsInstance(
            analyzer,
            InventoryAnalyzer,
        )


if __name__ == "__main__":
    unittest.main()
