from __future__ import annotations

import json
import logging
from pathlib import Path

from guidance import Guidance

logger = logging.getLogger("sporty.repository")


def load_guidance(file_path: str | Path = "nutrition.json") -> list[Guidance]:
    path = Path(file_path)
    logger.info("Loading guidance data from %s", path)

    try:
        raw_items = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        logger.error("Guidance data file not found: %s", path)
        raise
    except json.JSONDecodeError as exc:
        logger.error("Invalid JSON in guidance data file %s: %s", path, exc)
        raise ValueError("Nutrition data file contains invalid JSON.") from exc

    if not isinstance(raw_items, list):
        logger.error("Guidance data in %s is not a list", path)
        raise ValueError("Nutrition data must be a list of guidance objects.")

    logger.info("Loaded %s guidance group(s)", len(raw_items))
    return [Guidance(**item) for item in raw_items]
