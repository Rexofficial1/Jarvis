"""
Tests for KPIEngine.
"""

from __future__ import annotations

import unittest

from analysis.excel.engines.kpi import KPIEngine


class TestKPIEngine(unittest.TestCase):

    def test_total(self):
        self.assertEqual(KPIEngine.total([1, 2, 3]), 6)

    def test_average(self):
        self.assertEqual(KPIEngine.average([10, 20, 30]), 20)

    def test_average_empty(self):
        self.assertEqual(KPIEngine.average([]), 0)

    def test_growth(self):
        self.assertEqual(KPIEngine.growth(100, 120), 20)

    def test_growth_zero_base(self):
        self.assertEqual(KPIEngine.growth(0, 100), 0)

    def test_percentage(self):
        self.assertEqual(KPIEngine.percentage(25, 100), 25)

    def test_percentage_zero_total(self):
        self.assertEqual(KPIEngine.percentage(10, 0), 0)

    def test_running_total(self):
        self.assertEqual(
            KPIEngine.running_total([1, 2, 3]),
            [1, 3, 6],
        )

    def test_rank(self):
        ranked = KPIEngine.rank(
            {
                "B": 20,
                "A": 10,
                "C": 30,
            }
        )

        self.assertEqual(
            ranked,
            [
                ("C", 30),
                ("B", 20),
                ("A", 10),
            ],
        )


if __name__ == "__main__":
    unittest.main()
