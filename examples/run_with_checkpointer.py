#!/usr/bin/env python3
"""Run a graph with checkpointing enabled.

Demonstrates compiling a graph with an InMemorySaver checkpointer,
allowing state to persist across multiple invocations on the same thread.

Usage:
    python examples/run_with_checkpointer.py
"""

import logging

from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph

from src.nodes.counter_nodes import increment
from src.state.schemas import CounterState

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    # Build a simple graph: START -> increment -> END
    builder = StateGraph(CounterState)
    builder.add_node("increment", increment)
    builder.add_edge(START, "increment")
    builder.add_edge("increment", END)

    # Compile with a checkpointer for state persistence
    checkpointer = MemorySaver()
    graph = builder.compile(checkpointer=checkpointer)

    # Use a thread_id to maintain state across calls
    config = {"configurable": {"thread_id": "thread-1"}}

    # First invocation
    result = graph.invoke({"value": 0, "step_name": "init"}, config=config)
    print(f"After 1st call: value={result['value']}")

    # Second invocation on the same thread resumes from saved state
    result = graph.invoke({"value": result["value"], "step_name": "continue"}, config=config)
    print(f"After 2nd call: value={result['value']}")

    # Third invocation
    result = graph.invoke({"value": result["value"], "step_name": "continue"}, config=config)
    print(f"After 3rd call: value={result['value']}")


if __name__ == "__main__":
    main()
