"""
Tests for ChatService.
"""

from __future__ import annotations

import unittest
from unittest.mock import MagicMock

from chat.service import ChatService


class TestChatService(unittest.TestCase):

    def test_constructor_without_retriever(self):

        service = ChatService(
            engine=MagicMock(),
            memory=MagicMock(),
        )

        self.assertIsNotNone(service)

    def test_constructor_with_retriever(self):

        service = ChatService(
            engine=MagicMock(),
            memory=MagicMock(),
            retriever=MagicMock(),
        )

        self.assertIsNotNone(service)

    def test_ask_calls_engine_and_saves_session(self):

        engine = MagicMock()
        engine.chat.return_value = "Hello from Jarvis"

        memory = MagicMock()

        service = ChatService(
            engine=engine,
            memory=memory,
        )

        reply = service.ask("Hello")

        self.assertEqual(
            reply,
            "Hello from Jarvis",
        )

        engine.chat.assert_called_once()

        memory.save_session.assert_called_once()

        self.assertEqual(
            service.session.message_count(),
            3,
        )


if __name__ == "__main__":
    unittest.main()
