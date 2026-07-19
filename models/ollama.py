from __future__ import annotations

import time
from typing import Any

import httpx

from core.exceptions import (
    ModelUnavailableError,
    OllamaTimeoutError,
    TransportError,
)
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
        self._client.close()

    def _request(
        self,
        method: str,
        endpoint: str,
        **kwargs: Any,
    ) -> dict[str, Any]:

        last_exception = None

        for attempt in range(
            1,
            settings.ollama_retry_count + 1,
        ):

            try:

                self.logger.info(
                    "HTTP %s %s (attempt %s/%s)",
                    method,
                    endpoint,
                    attempt,
                    settings.ollama_retry_count,
                )

                response = self._client.request(
                    method,
                    endpoint,
                    **kwargs,
                )

                response.raise_for_status()

                return response.json()

            except httpx.TimeoutException as exc:

                last_exception = exc

                self.logger.warning(
                    "Timeout contacting Ollama (attempt %s).",
                    attempt,
                )

            except httpx.HTTPStatusError as exc:

                status = exc.response.status_code

                if status == 404:
                    raise ModelUnavailableError(
                        "Requested model was not found."
                    ) from exc

                last_exception = exc

                self.logger.warning(
                    "HTTP %s from Ollama (attempt %s).",
                    status,
                    attempt,
                )

            except httpx.HTTPError as exc:

                last_exception = exc

                self.logger.warning(
                    "Transport error (attempt %s).",
                    attempt,
                )

            if attempt < settings.ollama_retry_count:
                time.sleep(settings.ollama_retry_delay)

        if isinstance(last_exception, httpx.TimeoutException):
            raise OllamaTimeoutError(
                "Ollama server timed out."
            ) from last_exception

        raise TransportError(
            "Unable to communicate with the Ollama server."
        ) from last_exception

    def is_running(self) -> bool:

        try:
            self._client.get("/api/tags")
            return True
        except httpx.HTTPError:
            return False

    def list_models(self) -> dict[str, Any]:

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

        payload = {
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

        payload = {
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

        return {
            "server_running": self.is_running(),
            "base_url": self.base_url,
            "default_model": settings.chat_model,
        }


ollama = OllamaClient()
