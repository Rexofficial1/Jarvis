"""
Prompt builder for Jarvis.

Combines the active conversation with optional retrieved memory
to produce the message list sent to the language model.
"""

from __future__ import annotations

from chat.session import ConversationSession


class PromptBuilder:
    """
    Builds the prompt sent to the language model.
    """

    def build(
        self,
        session: ConversationSession,
        retrieved_messages: list[dict[str, str]] | None = None,
    ) -> list[dict[str, str]]:
        """
        Build the final prompt.

        Current implementation simply returns the active
        conversation. Retrieved memory integration will be
        added in the next milestone.
        """

        prompt = list(session.ollama_messages())

        if not retrieved_messages:
            return prompt

        system_messages = [
            message
            for message in prompt
            if message["role"] == "system"
        ]

        conversation_messages = [
            message
            for message in prompt
            if message["role"] != "system"
        ]

        return (
            system_messages
            + retrieved_messages
            + conversation_messages
        )

