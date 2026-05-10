from __future__ import annotations

import json
from pathlib import Path
from typing import Any

REQUIRED_KEYS = {"player", "score"}


def save(path: str, data: dict[str, Any]) -> str:
    """Save game data to the given path.

    Returns:
        "success" if the file was written,
        "exists" if the path already exists,
        "error" if validation or saving fails.
    """
    if not isinstance(data, dict):
        return "error"

    if not _has_required_fields(data):
        return "error"

    target = Path(path)
    if target.exists():
        return "exists"

    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("w", encoding="utf-8") as handle:
            json.dump(data, handle)
        return "success"
    except (OSError, TypeError, ValueError):
        return "error"


def _has_required_fields(data: dict[str, Any]) -> bool:
    return REQUIRED_KEYS.issubset(data.keys())
