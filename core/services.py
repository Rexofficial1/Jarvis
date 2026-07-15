"""
Service registry for Jarvis.

Provides a central place to register and retrieve shared
application services.
"""

from __future__ import annotations

from typing import Any


class ServiceRegistry:
    """
    Stores shared application services.

    Each service is registered exactly once and retrieved
    by a unique name.
    """

    def __init__(self) -> None:
        self._services: dict[str, Any] = {}

    def register(self, name: str, service: Any) -> None:
        """
        Register a shared service.

        Raises:
            ValueError: if the service name already exists.
        """
        if name in self._services:
            raise ValueError(f"Service '{name}' is already registered.")

        self._services[name] = service

    def get(self, name: str) -> Any:
        """
        Retrieve a registered service.

        Raises:
            KeyError: if the service does not exist.
        """
        if name not in self._services:
            raise KeyError(f"Unknown service '{name}'.")

        return self._services[name]

    def registered_services(self) -> tuple[str, ...]:
        """
        Return the names of all registered services.
        """
        return tuple(sorted(self._services))
