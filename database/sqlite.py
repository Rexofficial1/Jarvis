"""
SQLite database access layer for Jarvis.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any


class SQLiteDatabase:
    """
    Lightweight SQLite wrapper.

    This class is responsible only for database access.
    """

    def __init__(self, database_path: Path) -> None:
        self._database_path = database_path

        self._connection = sqlite3.connect(
            database_path
        )

        self._connection.row_factory = sqlite3.Row

    def execute(
        self,
        sql: str,
        parameters: tuple[Any, ...] = (),
    ) -> sqlite3.Cursor:
        """
        Execute a SQL statement.
        """
        cursor = self._connection.execute(
            sql,
            parameters,
        )

        self._connection.commit()

        return cursor

    def fetchall(
        self,
        sql: str,
        parameters: tuple[Any, ...] = (),
    ) -> list[sqlite3.Row]:
        """
        Execute a query and return all rows.
        """
        cursor = self._connection.execute(
            sql,
            parameters,
        )

        return list(cursor.fetchall())

    def fetchone(
        self,
        sql: str,
        parameters: tuple[Any, ...] = (),
    ) -> sqlite3.Row | None:
        """
        Execute a query and return one row.
        """
        cursor = self._connection.execute(
            sql,
            parameters,
        )

        return cursor.fetchone()

    def close(self) -> None:
        """
        Close the database connection.
        """
        self._connection.close()
