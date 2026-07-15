"""
Persistent conversation storage for Jarvis.
"""

from __future__ import annotations

from datetime import UTC, datetime

from chat.message import ChatMessage
from chat.session import ConversationSession
from database.sqlite import SQLiteDatabase


class MemoryManager:
    """
    Persists ConversationSession objects.
    """

    def __init__(self, database: SQLiteDatabase) -> None:
        self._database = database

    def create_conversation(
        self,
        conversation_id: str,
        title: str = "New Conversation",
    ) -> None:
        """
        Create a new conversation record.
        """

        timestamp = datetime.now(UTC).isoformat()

        self._database.execute(
            """
            INSERT INTO conversations
            (
                id,
                title,
                created_at,
                updated_at
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                conversation_id,
                title,
                timestamp,
                timestamp,
            ),
        )

    def save_session(
        self,
        conversation_id: str,
        session: ConversationSession,
        title: str | None = None,
    ) -> None:
        """
        Persist the supplied session.

        Existing messages are replaced with the current
        in-memory conversation.
        """

        timestamp = datetime.now(UTC).isoformat()

        conversation = self._database.fetchone(
            """
            SELECT id
            FROM conversations
            WHERE id = ?
            """,
            (conversation_id,),
        )

        if conversation is None:
            self.create_conversation(
                conversation_id,
                title or "New Conversation",
            )
        else:
            self._database.execute(
                """
                UPDATE conversations
                SET
                    updated_at = ?,
                    title = COALESCE(?, title)
                WHERE id = ?
                """,
                (
                    timestamp,
                    title,
                    conversation_id,
                ),
            )

            self._database.execute(
                """
                DELETE FROM messages
                WHERE conversation_id = ?
                """,
                (conversation_id,),
            )

        for message in session.messages():
            self._database.execute(
                """
                INSERT INTO messages
                (
                    conversation_id,
                    role,
                    content,
                    created_at
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    conversation_id,
                    message.role,
                    message.content,
                    timestamp,
                ),
            )

    def load_session(
        self,
        conversation_id: str,
    ) -> ConversationSession:
        """
        Load a conversation session.
        """

        session = ConversationSession()

        rows = self._database.fetchall(
            """
            SELECT
                role,
                content
            FROM messages
            WHERE conversation_id = ?
            ORDER BY id
            """,
            (conversation_id,),
        )

        for row in rows:
            session.add_message(
                ChatMessage(
                    role=row["role"],
                    content=row["content"],
                )
            )

        return session

    def list_sessions(self) -> list[dict[str, str]]:
        """
        Return all saved conversations.
        """

        rows = self._database.fetchall(
            """
            SELECT
                id,
                title,
                created_at,
                updated_at
            FROM conversations
            ORDER BY updated_at DESC
            """
        )

        return [dict(row) for row in rows]

    def delete_session(
        self,
        conversation_id: str,
    ) -> None:
        """
        Delete a conversation.
        """

        self._database.execute(
            """
            DELETE FROM messages
            WHERE conversation_id = ?
            """,
            (conversation_id,),
        )

        self._database.execute(
            """
            DELETE FROM conversations
            WHERE id = ?
            """,
            (conversation_id,),
        )
