"""
Base class for every Jarvis tool.
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod


class Tool(ABC):
    """
    Base class for all Jarvis tools.
    """

    name: str = ""
    description: str = ""

    @abstractmethod
    def can_handle(
        self,
        prompt: str,
    ) -> bool:
        """
        Return True if this tool can handle the prompt.
        """
        raise NotImplementedError

    @abstractmethod
    def execute(
        self,
        prompt: str,
    ) -> str:
        """
        Execute the tool.
        """
        raise NotImplementedError
