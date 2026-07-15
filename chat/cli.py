"""
Console interface for Jarvis.
"""

from __future__ import annotations

from chat.service import ChatService


class ChatCLI:
    """
    Interactive command-line interface.
    """

    def __init__(self, chat: ChatService) -> None:
        self._chat = chat

    def run(self) -> None:
        """
        Start the interactive console.
        """

        print("Type 'exit' to quit.")
        print("Type '/clear' to start a new conversation.\n")

        while True:
            prompt = input("You > ").strip()

            if not prompt:
                continue

            command = prompt.lower()

            if command in {"exit", "quit"}:
                break

            if command == "/clear":
                self._chat.clear()
                print("Jarvis > Conversation cleared.\n")
                continue

            try:
                reply = self._chat.ask(prompt)
                print(f"Jarvis > {reply}\n")

            except Exception as error:
                print(f"Jarvis > {error}\n")
