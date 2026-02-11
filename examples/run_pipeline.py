#!/usr/bin/env python3
"""Run the data pipeline graph example.

Demonstrates a linear processing pipeline with an append-only log,
built using `add_sequence()` for concise definition.

Usage:
    python examples/run_pipeline.py
    python examples/run_pipeline.py --stream
    python examples/run_pipeline.py --name "  John Doe  " --value "hello"
"""

import argparse
import json
import logging

from src.graphs.pipeline_graph import build_pipeline_graph

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run a data pipeline graph (validate -> clean -> enrich).",
    )
    parser.add_argument(
        "--name",
        type=str,
        default="  Example Item  ",
        help="Name field in the data payload",
    )
    parser.add_argument(
        "--value",
        type=str,
        default="42",
        help="Value field in the data payload",
    )
    parser.add_argument(
        "--stream",
        action="store_true",
        help="Use stream() instead of invoke()",
    )
    args = parser.parse_args()

    graph = build_pipeline_graph()
    initial_state = {
        "data": {"name": args.name, "value": args.value},
        "log": [],
    }

    if args.stream:
        logger.info("Streaming pipeline graph...")
        for step in graph.stream(initial_state, stream_mode="updates"):
            print(f"  Update: {json.dumps(step, indent=2, default=str)}")
    else:
        logger.info("Invoking pipeline graph...")
        result = graph.invoke(initial_state)
        print(f"Final data: {json.dumps(result['data'], indent=2)}")
        print(f"Log: {result['log']}")


if __name__ == "__main__":
    main()
