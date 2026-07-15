"""
Database schema for the memory subsystem.
"""

from __future__ import annotations

from database.sqlite import SQLiteDatabase


class MemorySchema:
    """
    Creates and validates the database schema used by the
    memory subsystem.
    """

    def __init__(self, database: SQLiteDatabase) -> None:
        self._database = database

    def create(self) -> None:
        """
        Create all required tables if they do not already exist.
        """

        self._database.execute(
            """
            CREATE TABLE IF NOT EXISTS conversations (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )

        self._database.execute(
            """
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY(conversation_id)
                    REFERENCES conversations(id)
                    ON DELETE CASCADE
            )
            """
        )
