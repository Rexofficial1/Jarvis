"""
Tests for the natural language command parser.
"""

from commands.parser import CommandParser


def test_empty_returns_none():
    assert CommandParser().parse("") is None


def test_simple_analyze():
    cmd = CommandParser().parse("analyze sales.xlsx")
    assert cmd.action == "analyze"


def test_case_insensitive():
    cmd = CommandParser().parse("Analyze Sales.xlsx")
    assert cmd.action == "analyze"


def test_review_alias():
    cmd = CommandParser().parse("review sales.xlsx")
    assert cmd.action == "analyze"


def test_inspect_alias():
    cmd = CommandParser().parse("inspect stock.xlsx")
    assert cmd.action == "analyze"


def test_load_alias():
    cmd = CommandParser().parse("load master.xlsx")
    assert cmd.action == "open"


def test_open():
    cmd = CommandParser().parse("open report.pdf")
    assert cmd.action == "open"


def test_summarize():
    cmd = CommandParser().parse("summarize report.pdf")
    assert cmd.action == "summarize"


def test_missing_target():
    assert CommandParser().parse("analyze") is None


def test_whitespace():
    cmd = CommandParser().parse("   analyze    abc.xlsx   ")
    assert cmd.target == "abc.xlsx"
