"""
Base class for every Jarvis agent.
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod


class Agent(ABC):
    """
    Base class for all Jarvis agents.

    Every specialized agent inherits from this class.
    """

    name: str = ""
    description: str = ""

    @abstractmethod
    def can_handle(
        self,
        prompt: str,
    ) -> bool:
        """
        Return True if this agent can handle the prompt.
        """
        raise NotImplementedError

    @abstractmethod
    def handle(
        self,
        prompt: str,
    ) -> str:
        """
        Process the request and return a response.
        """
        raise NotImplementedError
