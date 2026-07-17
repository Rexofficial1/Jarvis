"""
Jarvis launcher.
"""

from __future__ import annotations

from core.application import JarvisApplication


def _normalize(command: str) -> str:
    command = command.strip()

    if command.startswith("/"):
        command = command[1:]

    return command


def _handle_command(
    app: JarvisApplication,
    command: str,
) -> bool | None:

    command = _normalize(command)

    if command in {"exit", "quit"}:
        return None

    if command == "help":
        print(
            """
Available commands

help                 Show this help
new                  Start a new conversation
history              List saved conversations
load <id>            Load a saved conversation
clear                Clear current conversation
exit                 Exit Jarvis
"""
        )
        return True

    if command == "clear":
        app.assistant.clear()
        print("Jarvis > Current conversation cleared.\n")
        return True

    if command == "new":
        app.assistant.new_conversation()
        print("Jarvis > New conversation started.\n")
        return True

    if command == "history":
        history = app.assistant.history()

        if not history:
            print("Jarvis > No saved conversations.\n")
            return True

        print()

        for item in history:
            print(
                f"{item['id']} | "
                f"{item['title']} | "
                f"{item['updated_at']}"
            )

        print()
        return True

    if command.startswith("load "):
        conversation_id = command[5:].strip()

        if not conversation_id:
            print("Jarvis > Usage: load <conversation_id>\n")
            return True

        try:
            app.assistant.load_conversation(conversation_id)
            print("Jarvis > Conversation loaded.\n")
        except Exception as error:
            print(
                f"Jarvis > Unable to load conversation: {error}\n"
            )

        return True

    intent = app.command_dispatcher.dispatch(command)

    if intent is not None:
        try:
            result = app.assistant.ask(command)
            print(f"Jarvis > {result}\n")
        except Exception as error:
            print(f"Jarvis > Error: {error}\n")

        return True

    return False


def main() -> None:

    app = JarvisApplication()

    print(f"{app.settings.app_name} {app.settings.app_version}")

    status = app.health_check()

    print(f"Ollama Server : {status['ollama_server']}")
    print("Type 'help' for commands.\n")

    try:

        while True:

            try:
                prompt = input("You > ").strip()
            except KeyboardInterrupt:
                print("\nJarvis > Shutting down...")
                break

            if not prompt:
                continue

            handled = _handle_command(app, prompt)

            if handled is None:
                print("Jarvis > Goodbye!")
                break

            if handled:
                continue

            if status["ollama_server"] != "OK":
                print(
                    "Jarvis > Ollama server is unavailable on this machine.\n"
                )
                continue

            try:
                reply = app.assistant.ask(prompt)
                print(f"Jarvis > {reply}\n")

            except Exception as error:
                print(f"Jarvis > Error: {error}\n")

    finally:
        app.shutdown()


if __name__ == "__main__":
    main()
