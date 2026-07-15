"""
Jarvis Preflight Diagnostics.
"""

from __future__ import annotations

from pathlib import Path

from core.application import JarvisApplication
from documents.loader import load


def check(name: str, passed: bool) -> bool:
    status = "OK" if passed else "FAILED"
    print(f"{name:.<25}{status}")
    return passed


def main() -> None:
    print("=" * 40)
    print("JARVIS PREFLIGHT")
    print("=" * 40)

    app = JarvisApplication()

    results = []

    results.append(check("Settings", True))
    results.append(check("Database", app.database is not None))
    results.append(check("Memory", app.memory is not None))
    results.append(check("Chat", app.chat is not None))
    results.append(check("Assistant", app.assistant is not None))
    results.append(check("Router", app.router is not None))
    results.append(check("Ollama", app.ollama.is_running()))

    test_file = Path("test.txt")

    if not test_file.exists():
        test_file.write_text(
            "Jarvis preflight document.",
            encoding="utf-8",
        )

    try:
        document = load(test_file)
        results.append(
            check(
                "Documents",
                document.word_count() > 0,
            )
        )
    except Exception:
        results.append(check("Documents", False))

    app.shutdown()

    print("-" * 40)

    if all(results):
        print("RESULT: PASS")
    else:
        print("RESULT: FAIL")


if __name__ == "__main__":
    main()
