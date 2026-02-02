from __future__ import annotations

__all__ = ["FakeUserAgentError", "UserAgentError"]


class FakeUserAgentError(Exception):
    """Raised when fake-useragent cannot load or parse browser data."""


# common alias
UserAgentError = FakeUserAgentError
