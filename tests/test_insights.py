"""
Tests for InsightEngine.
"""

from __future__ import annotations

import unittest

from analysis.excel.engines.insights import InsightEngine


class TestInsightEngine(unittest.TestCase):

    def test_empty_analysis(self):

        insights = InsightEngine.sales_insights({})

        self.assertEqual(insights, [])

    def test_top_and_bottom_outlet(self):

        analysis = {
            "ranking": [
                ("WTC", 300),
                ("ATRIUM", 200),
                ("FPS", 50),
            ],
            "contribution": {
                "WTC": 54.55,
                "ATRIUM": 36.36,
                "FPS": 9.09,
            },
            "alerts": [],
        }

        insights = InsightEngine.sales_insights(analysis)

        self.assertGreaterEqual(len(insights), 3)

        messages = [i["message"] for i in insights]

        self.assertTrue(
            any("WTC" in message for message in messages)
        )

        self.assertTrue(
            any("FPS" in message for message in messages)
        )

    def test_zero_sales_summary(self):

        analysis = {
            "ranking": [],
            "contribution": {},
            "alerts": [
                {
                    "type": "zero_sales",
                    "message": "No sales",
                },
                {
                    "type": "zero_sales",
                    "message": "No sales",
                },
            ],
        }

        insights = InsightEngine.sales_insights(analysis)

        self.assertTrue(
            any(
                "2 day(s)" in item["message"]
                for item in insights
            )
        )


if __name__ == "__main__":
    unittest.main()
