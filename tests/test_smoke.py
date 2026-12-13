"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import contextrim


def test_version_is_set() -> None:
    assert contextrim.__version__
