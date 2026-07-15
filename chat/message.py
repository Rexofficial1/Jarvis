"""
Chat message models for Jarvis.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class ChatMessage:
    """
    Represents a single chat message exchanged with the language model.
    """

    role: str
    content: str

    def to_dict(self) -> dict[str, str]:
        """
        Convert the message to the format expected by the Ollama Chat API.
        """
        return {
            "role": self.role,
            "content": self.content,
        }
