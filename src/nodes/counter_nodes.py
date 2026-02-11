"""Simple counter nodes demonstrating basic state updates.

Each node receives the full state and returns a partial update dictionary.
Only the keys present in the returned dict are updated; other fields are
left unchanged.
"""

import logging

from src.state.schemas import CounterState

logger = logging.getLogger(__name__)


def increment(state: CounterState) -> dict:
    """Increment the counter value by 1."""
    new_value = state["value"] + 1
    logger.info("Incrementing %d -> %d", state["value"], new_value)
    return {"value": new_value, "step_name": "increment"}


def decrement(state: CounterState) -> dict:
    """Decrement the counter value by 1."""
    new_value = state["value"] - 1
    logger.info("Decrementing %d -> %d", state["value"], new_value)
    return {"value": new_value, "step_name": "decrement"}
