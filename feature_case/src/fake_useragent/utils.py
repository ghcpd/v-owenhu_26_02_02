from __future__ import annotations

import json
import sys
from typing import Any, TypedDict, cast

# We need files() from Python 3.10 or higher
if sys.version_info >= (3, 10):
    import importlib.resources as ilr
else:  # pragma: no cover - py<3.10 fallback
    import importlib_resources as ilr

from fake_useragent.errors import FakeUserAgentError
from fake_useragent.log import logger

__all__ = ["BrowserUserAgentData", "load", "str_types"]


class BrowserUserAgentData(TypedDict):
    """Typed structure for user agent records loaded from browsers.json."""

    useragent: str
    percent: float
    type: str
    system: str
    browser: str
    version: float
    os: str


str_types: tuple[type[str], ...] = (str,)


# Load all lines from browser.json file
# Returns array of objects
def load() -> list[BrowserUserAgentData]:
    data: list[BrowserUserAgentData] = []
    ret: list[BrowserUserAgentData] | None = None
    try:
        json_lines = (
            ilr.files("fake_useragent.data").joinpath("browsers.json").read_text()
        )
        for line in json_lines.splitlines():
            # Each line is a JSON object representing a BrowserUserAgentData entry
            parsed: Any = json.loads(line)
            data.append(cast(BrowserUserAgentData, parsed))
        ret = data
    except Exception as exc:  # noqa: BLE001 - broad by design, logged
        # Empty data just to be sure
        data = []
        logger.warning(
            "Unable to find local data/json file or could not parse the contents using importlib-resources. Try pkg-resource next.",
            exc_info=exc,
        )
        try:
            from pkg_resources import resource_filename

            with open(
                resource_filename("fake_useragent", "data/browsers.json")
            ) as file:
                json_lines = file.read()
                for line in json_lines.splitlines():
                    parsed: Any = json.loads(line)
                    data.append(cast(BrowserUserAgentData, parsed))
            ret = data
        except Exception as exc2:  # noqa: BLE001 - broad by design, logged
            # Empty data just to be sure
            data = []
            logger.warning(
                "Could not find local data/json file or could not parse the contents using pkg-resource.",
                exc_info=exc2,
            )

    if not ret:
        raise FakeUserAgentError("Data list is empty", ret)

    if not isinstance(ret, list):
        raise FakeUserAgentError("Data is not a list ", ret)
    return ret
