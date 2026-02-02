from __future__ import annotations

from importlib import metadata
from typing import Dict, List

__version__: str = metadata.version("fake-useragent")

REPLACEMENTS: Dict[str, str] = {
    " ": "",
    "_": "",
}

OS_REPLACEMENTS: Dict[str, List[str]] = {
    "windows": ["win10", "win7"],
}

SHORTCUTS: Dict[str, str] = {
    "microsoft edge": "edge",
    "google": "chrome",
    "googlechrome": "chrome",
    "ff": "firefox",
}
