"""Analysis functions for detecting patterns in session transcripts."""

from collections import Counter


def detect_repeated_reads(messages: list[dict]) -> dict[str, int]:
    """Detect repeated file reads from a list of messages.

    Args:
        messages: List of message dicts, each potentially containing tool calls
                  with file read operations.

    Returns:
        Dictionary mapping file paths to their read count (only files read > 1 time).
    """
    file_reads = Counter()

    for message in messages:
        # Look for tool calls in the message
        tool_calls = message.get("tool_calls", [])
        for tool_call in tool_calls:
            # Check if this is a file read operation
            if tool_call.get("name") in ("read", "Read", "read_file", "ReadFile"):
                args = tool_call.get("arguments", {})
                file_path = args.get("path") or args.get("file_path") or args.get("file")
                if file_path:
                    file_reads[file_path] += 1

    # Return only files read more than once
    return {path: count for path, count in file_reads.items() if count > 1}