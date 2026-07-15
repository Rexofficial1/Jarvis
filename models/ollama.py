from __future__ import annotations

from typing import Any

import httpx

from core.logger import get_logger
from core.settings import settings


class OllamaClient:
    """
    Transport layer for communicating with the local Ollama server.
    """

    def __init__(self) -> None:
        self.base_url = settings.ollama_host.rstrip("/")
        self.timeout = settings.ollama_timeout
        self.logger = get_logger(__name__)

        self._client = httpx.Client(
            base_url=self.base_url,
            timeout=self.timeout,
        )

    def close(self) -> None:
        """Release HTTP resources."""
        self._client.close()

    def _request(
        self,
        method: str,
        endpoint: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        """
        Execute an HTTP request against the Ollama API.
        """
        response = self._client.request(
            method,
            endpoint,
            **kwargs,
        )
        response.raise_for_status()
        return response.json()

    def is_running(self) -> bool:
        """
        Return True if the Ollama server is reachable.
        """
        try:
            self._client.get("/api/tags")
            return True
        except httpx.HTTPError:
            return False

    def list_models(self) -> dict[str, Any]:
        """
        Return installed models.
        """
        return self._request(
            "GET",
            "/api/tags",
        )

    def generate(
        self,
        prompt: str,
        model: str | None = None,
        system: str | None = None,
        stream: bool = False,
        **options: Any,
    ) -> dict[str, Any]:
        """
        Call Ollama's Generate API.
        """
        payload: dict[str, Any] = {
            "model": model or settings.chat_model,
            "prompt": prompt,
            "stream": stream,
        }

        if system:
            payload["system"] = system

        if options:
            payload["options"] = options

        return self._request(
            "POST",
            "/api/generate",
            json=payload,
        )

    def chat(
        self,
        messages: list[dict[str, str]],
        model: str | None = None,
        stream: bool = False,
        **options: Any,
    ) -> dict[str, Any]:
        """
        Call Ollama's Chat API.
        """
        payload: dict[str, Any] = {
            "model": model or settings.chat_model,
            "messages": messages,
            "stream": stream,
        }

        if options:
            payload["options"] = options

        return self._request(
            "POST",
            "/api/chat",
            json=payload,
        )

    def health_check(self) -> dict[str, Any]:
        """
        Return transport health information.
        """
        return {
            "server_running": self.is_running(),
            "base_url": self.base_url,
            "default_model": settings.chat_model,
        }


ollama = OllamaClient()