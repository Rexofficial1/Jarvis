"""
Tests for MemoryRanker.
"""

from __future__ import annotations

import unittest
from datetime import datetime

from core.settings import settings
from memory.ranker import MemoryRanker


class TestMemoryRanker(unittest.TestCase):

    def setUp(self):

        self.ranker = MemoryRanker(settings)

    def test_remove_duplicates(self):

        messages = [
            {"role": "user", "content": "Excel"},
            {"role": "user", "content": "Excel"},
            {"role": "assistant", "content": "Dashboard"},
        ]

        result = self.ranker.remove_duplicates(messages)

        self.assertEqual(len(result), 2)

    def test_limit(self):

        messages = [
            {"content": str(i)}
            for i in range(10)
        ]

        result = self.ranker.limit(messages)

        self.assertEqual(
            len(result),
            settings.memory_context_limit,
        )

    def test_parse_timestamp_iso_string(self):

        result = self.ranker._parse_timestamp(
            {
                "created_at": "2026-07-19T12:00:00"
            }
        )

        self.assertIsInstance(
            result,
            datetime,
        )

    def test_parse_timestamp_invalid(self):

        result = self.ranker._parse_timestamp(
            {
                "created_at": "invalid"
            }
        )

        self.assertIsNone(result)

    def test_parse_timestamp_missing(self):

        self.assertIsNone(
            self.ranker._parse_timestamp({})
        )

    def test_rank(self):

        messages = [
            {
                "role": "user",
                "content": "Excel",
            },
            {
                "role": "user",
                "content": "Excel",
            },
            {
                "role": "assistant",
                "content": "Dashboard",
            },
        ]

        result = self.ranker.rank(
            messages,
            query="Excel Dashboard",
        )

        self.assertEqual(len(result), 2)

    def test_rank_orders_by_relevance(self):

        messages = [
            {
                "role": "user",
                "content": "Excel",
            },
            {
                "role": "user",
                "content": "Excel Dashboard Excel",
            },
            {
                "role": "user",
                "content": "PowerShell",
            },
        ]

        result = self.ranker.rank(
            messages,
            query="Excel Dashboard",
        )

        self.assertEqual(
            result[0]["content"],
            "Excel Dashboard Excel",
        )


if __name__ == "__main__":
    unittest.main()
