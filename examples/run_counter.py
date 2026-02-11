#!/usr/bin/env python3
"""Run the counter graph example.

Demonstrates the simplest possible StateGraph: a linear chain of two nodes
that increment and then decrement a counter.

Usage:
    python examples/run_counter.py
    python examples/run_counter.py --initial-value 10
    python examples/run_counter.py --stream
"""

import argparse
import logging

from src.graphs.counter_graph import build_counter_graph

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run a simple counter graph (increment then decrement).",
    )
    parser.add_argument(
        "--initial-value",
        type=int,
        default=0,
        help="Starting counter value (default: 0)",
    )
    parser.add_argument(
        "--stream",
        action="store_true",
        help="Use stream() instead of invoke() to see per-node updates",
    )
    args = parser.parse_args()

    graph = build_counter_graph()
    initial_state = {"value": args.initial_value, "step_name": "init"}

    if args.stream:
        logger.info("Streaming counter graph with initial value=%d", args.initial_value)
        for step in graph.stream(initial_state, stream_mode="updates"):
            print(f"  Update: {step}")
    else:
        logger.info("Invoking counter graph with initial value=%d", args.initial_value)
        result = graph.invoke(initial_state)
        print(f"Final state: {result}")


if __name__ == "__main__":
    main()
