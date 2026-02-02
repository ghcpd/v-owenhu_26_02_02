from __future__ import annotations

from typing import Any


class FakeUserAgentError(Exception):
    """Base exception for fake-useragent package."""

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)


# common alias
UserAgentError = FakeUserAgentError

__all__ = ["FakeUserAgentError", "UserAgentError"]
