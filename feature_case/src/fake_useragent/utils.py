from __future__ import annotations

import json
import sys
from typing import List, TypedDict, cast

# We need files() from Python 3.10 or higher
if sys.version_info >= (3, 10):
    import importlib.resources as ilr
else:
    import importlib_resources as ilr

from fake_useragent.errors import FakeUserAgentError
from fake_useragent.log import logger


class BrowserUserAgentData(TypedDict):
    """Typed representation of a single row in ``browsers.json``."""

    useragent: str
    percent: float
    type: str
    system: str
    browser: str
    version: float
    os: str


BrowserUserAgentList = List[BrowserUserAgentData]

# Tuple of acceptable string-like types used in isinstance checks
str_types: tuple[type[str], ...] = (str,)


# Load all lines from browser.json file
# Returns array of objects
def load() -> BrowserUserAgentList:
    data: BrowserUserAgentList = []
    ret: BrowserUserAgentList | None = None
    try:
        json_lines = (
            ilr.files("fake_useragent.data").joinpath("browsers.json").read_text()
        )
        for line in json_lines.splitlines():
            data.append(cast(BrowserUserAgentData, json.loads(line)))
        ret = data
    except Exception as exc:  # pragma: no cover - fallback path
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
                    data.append(cast(BrowserUserAgentData, json.loads(line)))
            ret = data
        except Exception as exc2:  # pragma: no cover - fallback path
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
