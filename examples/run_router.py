#!/usr/bin/env python3
"""Run the router graph example.

Demonstrates conditional edges: input is classified and then routed to
different handler nodes depending on whether it is a greeting or a question.

Usage:
    python examples/run_router.py
    python examples/run_router.py --input "Hello there!"
    python examples/run_router.py --input "What is LangGraph?" --stream
"""

import argparse
import json
import logging

from src.graphs.router_graph import build_router_graph

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run a graph with conditional routing.",
    )
    parser.add_argument(
        "--input",
        type=str,
        default="How does LangGraph work?",
        help="Input text to classify and route",
    )
    parser.add_argument(
        "--stream",
        action="store_true",
        help="Use stream() instead of invoke()",
    )
    args = parser.parse_args()

    graph = build_router_graph()
    initial_state = {
        "input_text": args.input,
        "route": "",
        "result": "",
        "log": [],
    }

    if args.stream:
        logger.info("Streaming router graph with input='%s'", args.input)
        for step in graph.stream(initial_state, stream_mode="updates"):
            print(f"  Update: {json.dumps(step, indent=2, default=str)}")
    else:
        logger.info("Invoking router graph with input='%s'", args.input)
        result = graph.invoke(initial_state)
        print(f"Route taken: {result['route']}")
        print(f"Result: {result['result']}")
        print(f"Log: {result['log']}")


if __name__ == "__main__":
    main()
