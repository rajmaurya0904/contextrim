"""Tests for analysis module."""

from contextrim.analysis import detect_repeated_reads


def test_detect_repeated_reads_basic() -> None:
    """Test basic detection of repeated file reads."""
    messages = [
        {
            "tool_calls": [
                {"name": "read", "arguments": {"path": "/home/user/file1.py"}},
                {"name": "read", "arguments": {"path": "/home/user/file2.py"}},
            ]
        },
        {
            "tool_calls": [
                {"name": "read", "arguments": {"path": "/home/user/file1.py"}},
            ]
        },
    ]
    result = detect_repeated_reads(messages)
    assert result == {"/home/user/file1.py": 2}


def test_detect_repeated_reads_multiple_files() -> None:
    """Test detection with multiple files read multiple times."""
    messages = [
        {"tool_calls": [{"name": "read", "arguments": {"path": "a.py"}}]},
        {"tool_calls": [{"name": "read", "arguments": {"path": "b.py"}}]},
        {"tool_calls": [{"name": "read", "arguments": {"path": "a.py"}}]},
        {"tool_calls": [{"name": "read", "arguments": {"path": "b.py"}}]},
        {"tool_calls": [{"name": "read", "arguments": {"path": "a.py"}}]},
    ]
    result = detect_repeated_reads(messages)
    assert result == {"a.py": 3, "b.py": 2}


def test_detect_repeated_reads_no_repeats() -> None:
    """Test that files read only once are not in the result."""
    messages = [
        {"tool_calls": [{"name": "read", "arguments": {"path": "a.py"}}]},
        {"tool_calls": [{"name": "read", "arguments": {"path": "b.py"}}]},
    ]
    result = detect_repeated_reads(messages)
    assert result == {}


def test_detect_repeated_reads_empty_messages() -> None:
    """Test with empty message list."""
    result = detect_repeated_reads([])
    assert result == {}


def test_detect_repeated_reads_no_tool_calls() -> None:
    """Test with messages that have no tool calls."""
    messages = [
        {"content": "Hello"},
        {"content": "World"},
    ]
    result = detect_repeated_reads(messages)
    assert result == {}


def test_detect_repeated_reads_different_tool_names() -> None:
    """Test that different read tool names are recognized."""
    messages = [
        {"tool_calls": [{"name": "Read", "arguments": {"path": "file.py"}}]},
        {"tool_calls": [{"name": "read_file", "arguments": {"file_path": "file.py"}}]},
        {"tool_calls": [{"name": "ReadFile", "arguments": {"file": "file.py"}}]},
    ]
    result = detect_repeated_reads(messages)
    assert result == {"file.py": 3}


def test_detect_repeated_reads_mixed_tools() -> None:
    """Test that non-read tools are ignored."""
    messages = [
        {"tool_calls": [{"name": "read", "arguments": {"path": "file.py"}}]},
        {"tool_calls": [{"name": "write", "arguments": {"path": "file.py", "content": "x"}}]},
        {"tool_calls": [{"name": "read", "arguments": {"path": "file.py"}}]},
        {"tool_calls": [{"name": "edit", "arguments": {"path": "file.py"}}]},
    ]
    result = detect_repeated_reads(messages)
    assert result == {"file.py": 2}