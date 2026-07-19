"""
Jarvis Chat Engine.

Stateless transport engine responsible only for sending
prepared prompts to the configured language model.
"""

from __future__ import annotations


from models.ollama import OllamaClient


class ChatEngine:
    """
    Stateless chat engine.

    Receives a fully prepared prompt and forwards it
    to the language model.
    """

    def __init__(self, ollama: OllamaClient) -> None:
        self._ollama = ollama

    def chat(
        self,
        messages: list[dict[str, str]],
    ) -> str:
        """
        Send a prepared prompt to the language model.
        """

        response = self._ollama.chat(messages)

        message = response.get("message", {})

        return message.get("content", "")
