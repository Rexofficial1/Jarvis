"""
Custom exception hierarchy for Jarvis.

All project-specific exceptions should inherit from JarvisError.
"""

from __future__ import annotations


class JarvisError(Exception):
    """Base exception for all Jarvis errors."""


class ConfigurationError(JarvisError):
    """Configuration is invalid or incomplete."""


class PromptError(JarvisError):
    """Prompt loading or processing failed."""


class DatabaseError(JarvisError):
    """Database operation failed."""


class MemoryError(JarvisError):
    """Memory storage or retrieval failed."""


class OllamaError(JarvisError):
    """Base exception for Ollama communication."""


class ModelUnavailableError(OllamaError):
    """Requested model is unavailable."""


class TransportError(OllamaError):
    """Network or HTTP communication failed."""


class OllamaTimeoutError(OllamaError):
    """The Ollama server did not respond before the timeout."""
