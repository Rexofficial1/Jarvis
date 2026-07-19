"""
Tests for MemoryRetriever.
"""

from __future__ import annotations

import unittest
from unittest.mock import MagicMock

from memory.retrieval import MemoryRetriever


class TestMemoryRetriever(unittest.TestCase):

    def setUp(self):

        self.database = MagicMock()
        self.retriever = MemoryRetriever(self.database)

    def test_conversation_exists_true(self):

        self.database.fetchone.return_value = {"id": "abc"}

        self.assertTrue(
            self.retriever.conversation_exists("abc")
        )

    def test_conversation_exists_false(self):

        self.database.fetchone.return_value = None

        self.assertFalse(
            self.retriever.conversation_exists("abc")
        )

    def test_recent_conversations(self):

        self.database.fetchall.return_value = [
            {
                "id": "1",
                "title": "Chat",
                "created_at": "today",
                "updated_at": "today",
            }
        ]

        result = self.retriever.list_recent_conversations()

        self.assertEqual(len(result), 1)

    def test_last_messages(self):

        self.database.fetchall.return_value = [
            {
                "role": "assistant",
                "content": "World",
                "created_at": "2",
            },
            {
                "role": "user",
                "content": "Hello",
                "created_at": "1",
            },
        ]

        result = self.retriever.last_messages("abc")

        self.assertEqual(
            result[0]["content"],
            "Hello",
        )

    def test_search_messages(self):

        self.database.fetchall.return_value = [
            {
                "conversation_id": "abc",
                "role": "user",
                "content": "Excel Dashboard",
                "created_at": "today",
            }
        ]

        result = self.retriever.search_messages("Excel")

        self.assertEqual(len(result), 1)

    def test_search_context(self):

        self.database.fetchall.return_value = [
            {
                "conversation_id": "abc",
                "role": "user",
                "content": "Excel Dashboard",
                "created_at": "today",
            }
        ]

        result = self.retriever.search_context("Excel")

        self.assertEqual(len(result), 1)


if __name__ == "__main__":
    unittest.main()
