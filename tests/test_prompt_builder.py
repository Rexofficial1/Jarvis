from chat.prompt_builder import PromptBuilder
from chat.session import ConversationSession


def test_build_returns_current_session_messages():
    session = ConversationSession()

    session.add_system("system")
    session.add_user("hello")
    session.add_assistant("hi")

    builder = PromptBuilder()

    prompt = builder.build(session)

    assert prompt == session.ollama_messages()


def test_build_inserts_memory_after_system_prompt():
    session = ConversationSession()

    session.add_system("system")
    session.add_user("current")
    session.add_assistant("response")

    retrieved = [
        {
            "role": "assistant",
            "content": "memory",
        }
    ]

    builder = PromptBuilder()

    prompt = builder.build(
        session,
        retrieved_messages=retrieved,
    )

    assert prompt == [
        {
            "role": "system",
            "content": "system",
        },
        {
            "role": "assistant",
            "content": "memory",
        },
        {
            "role": "user",
            "content": "current",
        },
        {
            "role": "assistant",
            "content": "response",
        },
    ]


def test_build_without_system_message():
    session = ConversationSession()

    session.add_user("hello")

    retrieved = [
        {
            "role": "assistant",
            "content": "memory",
        }
    ]

    builder = PromptBuilder()

    prompt = builder.build(
        session,
        retrieved_messages=retrieved,
    )

    assert prompt == [
        {
            "role": "assistant",
            "content": "memory",
        },
        {
            "role": "user",
            "content": "hello",
        },
    ]
