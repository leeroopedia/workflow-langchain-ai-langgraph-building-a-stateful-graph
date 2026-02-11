"""Data pipeline nodes demonstrating the operator.add reducer.

These nodes process a shared `data` dict and append entries to an
append-only `log` list, showing how different reducers can coexist
in the same state schema.
"""

import logging
from typing import Any

from src.state.schemas import PipelineState

logger = logging.getLogger(__name__)


def validate_data(state: PipelineState) -> dict[str, Any]:
    """Check that required keys exist in the data payload."""
    data = state["data"]
    missing = [k for k in ("name", "value") if k not in data]
    if missing:
        logger.warning("Missing keys: %s", missing)
        return {"log": [f"validation_failed: missing {missing}"]}
    logger.info("Validation passed for data: %s", data)
    return {"log": ["validation_passed"]}


def clean_data(state: PipelineState) -> dict[str, Any]:
    """Normalize the data by stripping strings and lowering case."""
    data = dict(state["data"])
    for key, val in data.items():
        if isinstance(val, str):
            data[key] = val.strip().lower()
    logger.info("Cleaned data: %s", data)
    return {"data": data, "log": ["data_cleaned"]}


def enrich_data(state: PipelineState) -> dict[str, Any]:
    """Add derived fields to the data payload."""
    data = dict(state["data"])
    if "name" in data:
        data["name_length"] = len(data["name"])
    logger.info("Enriched data: %s", data)
    return {"data": data, "log": ["data_enriched"]}
