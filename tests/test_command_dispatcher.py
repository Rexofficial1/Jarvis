"""
Tests for CommandDispatcher.
"""

from commands.dispatcher import CommandDispatcher


def test_analyze_dispatch():
    result = CommandDispatcher().dispatch("analyze sales.xlsx")

    assert result["intent"] == "analyze_document"
    assert result["target"] == "sales.xlsx"


def test_open_dispatch():
    result = CommandDispatcher().dispatch("open report.pdf")

    assert result["intent"] == "open_document"


def test_summarize_dispatch():
    result = CommandDispatcher().dispatch("summarize report.pdf")

    assert result["intent"] == "summarize_document"


def test_unknown_dispatch():
    result = CommandDispatcher().dispatch("delete report.pdf")

    assert result["intent"] == "unknown"


def test_empty():
    assert CommandDispatcher().dispatch("") is None
