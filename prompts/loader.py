"""
Prompt loading utilities for Jarvis.
"""

from __future__ import annotations

from pathlib import Path


class PromptLoader:
    """
    Loads prompt files from disk and caches them in memory.
    """

    def __init__(self, prompt_directory: Path) -> None:
        self._directory = prompt_directory
        self._cache: dict[str, str] = {}

    def load(self, name: str, *, reload: bool = False) -> str:
        """
        Load a prompt by name (without .txt).
        """

        if not reload and name in self._cache:
            return self._cache[name]

        path = self._directory / f"{name}.txt"

        if not path.is_file():
            raise FileNotFoundError(
                f"Prompt not found: {path}"
            )

        text = path.read_text(
            encoding="utf-8-sig"
        ).strip()

        self._cache[name] = text

        return text

    def clear_cache(self) -> None:
        """Clear all cached prompts."""
        self._cache.clear()


