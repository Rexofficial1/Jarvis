"""
Tests for AlertEngine.
"""

from __future__ import annotations

import unittest

from analysis.excel.engines.alerts import AlertEngine


class TestAlertEngine(unittest.TestCase):

    def test_empty_sales(self):
        alerts = AlertEngine.sales_alerts([])
        self.assertEqual(alerts, [])

    def test_zero_sales_alert(self):
        alerts = AlertEngine.sales_alerts([
            {"date": "2025-01-01", "sales": 0},
            {"date": "2025-01-02", "sales": 100},
        ])

        self.assertTrue(
            any(a["type"] == "zero_sales" for a in alerts)
        )

    def test_sales_spike(self):
        alerts = AlertEngine.sales_alerts([
            {"date": "1", "sales": 100},
            {"date": "2", "sales": 100},
            {"date": "3", "sales": 500},
        ])

        self.assertTrue(
            any(a["type"] == "sales_spike" for a in alerts)
        )

    def test_sales_drop(self):
        alerts = AlertEngine.sales_alerts([
            {"date": "1", "sales": 400},
            {"date": "2", "sales": 50},
            {"date": "3", "sales": 400},
        ])

        self.assertTrue(
            any(a["type"] == "sales_drop" for a in alerts)
        )


if __name__ == "__main__":
    unittest.main()
