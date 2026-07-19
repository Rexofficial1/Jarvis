"""
Memory retrieval services for Jarvis.
"""

from __future__ import annotations

from core.settings import settings
from database.sqlite import SQLiteDatabase
from memory.ranker import MemoryRanker


class MemoryRetriever:
    """
    Read-only access to persisted conversations.
    """

    def __init__(
        self,
        database: SQLiteDatabase,
    ) -> None:

        self._database = database
        self._ranker = MemoryRanker(settings)

    def conversation_exists(
        self,
        conversation_id: str,
    ) -> bool:

        row = self._database.fetchone(
            """
            SELECT id
            FROM conversations
            WHERE id = ?
            """,
            (conversation_id,),
        )

        return row is not None

    def list_recent_conversations(
        self,
        limit: int = 10,
    ) -> list[dict]:

        rows = self._database.fetchall(
            """
            SELECT
                id,
                title,
                created_at,
                updated_at
            FROM conversations
            ORDER BY updated_at DESC
            LIMIT ?
            """,
            (limit,),
        )

        return [dict(row) for row in rows]

    def last_messages(
        self,
        conversation_id: str,
        limit: int = 20,
    ) -> list[dict]:

        rows = self._database.fetchall(
            """
            SELECT
                role,
                content,
                created_at
            FROM messages
            WHERE conversation_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (
                conversation_id,
                limit,
            ),
        )

        messages = [dict(row) for row in rows]
        messages.reverse()

        return messages

    def search_messages(
        self,
        keyword: str,
        limit: int = 25,
    ) -> list[dict]:

        rows = self._database.fetchall(
            """
            SELECT
                conversation_id,
                role,
                content,
                created_at
            FROM messages
            WHERE content LIKE ?
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (
                f"%{keyword}%",
                limit,
            ),
        )

        return [dict(row) for row in rows]

    def search_context(
        self,
        query: str,
    ) -> list[dict]:
        """
        Retrieve contextual memory.
        """

        messages = self.search_messages(
            keyword=query,
            limit=25,
        )

        return self._ranker.rank(
            messages=messages,
            query=query,
        )
