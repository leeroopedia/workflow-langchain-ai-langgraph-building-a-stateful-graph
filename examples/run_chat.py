#!/usr/bin/env python3
"""Run the chat graph example with an LLM.

Demonstrates using the ChatState schema with `add_messages` reducer and
an OpenAI model node. Requires the `OPENAI_API_KEY` environment variable.

Usage:
    export OPENAI_API_KEY="sk-..."
    python examples/run_chat.py
    python examples/run_chat.py --message "Explain stateful graphs"
    python examples/run_chat.py --model gpt-4o --stream
"""

import argparse
import logging
import os

from langchain_core.messages import HumanMessage
from langgraph.graph import END, START, StateGraph

from src.state.schemas import ChatState

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def build_chat_graph(model_name: str = "gpt-4o-mini") -> "CompiledStateGraph":
    """Build a simple single-node chat graph backed by an LLM.

    Args:
        model_name: The OpenAI model identifier.

    Returns:
        A compiled graph that sends messages to the LLM and appends the response.
    """
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(model=model_name)

    def call_model(state: ChatState) -> dict:
        response = llm.invoke(state["messages"])
        return {"messages": [response]}

    builder = StateGraph(ChatState)
    builder.add_node("model", call_model)
    builder.add_edge(START, "model")
    builder.add_edge("model", END)

    return builder.compile()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run a chat graph backed by an OpenAI model.",
    )
    parser.add_argument(
        "--message",
        type=str,
        default="What is LangGraph and how does it use stateful graphs?",
        help="The user message to send",
    )
    parser.add_argument(
        "--model",
        type=str,
        default="gpt-4o-mini",
        help="OpenAI model name (default: gpt-4o-mini)",
    )
    parser.add_argument(
        "--user-name",
        type=str,
        default="User",
        help="User name stored in state",
    )
    parser.add_argument(
        "--stream",
        action="store_true",
        help="Use stream() instead of invoke()",
    )
    args = parser.parse_args()

    if not os.environ.get("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY environment variable is required.")
        print("  export OPENAI_API_KEY='sk-...'")
        raise SystemExit(1)

    graph = build_chat_graph(args.model)
    initial_state = {
        "messages": [HumanMessage(content=args.message)],
        "user_name": args.user_name,
    }

    if args.stream:
        logger.info("Streaming chat graph...")
        for step in graph.stream(initial_state, stream_mode="values"):
            if "messages" in step:
                last_msg = step["messages"][-1]
                print(f"  [{last_msg.type}] {last_msg.content[:200]}")
    else:
        logger.info("Invoking chat graph...")
        result = graph.invoke(initial_state)
        assistant_msg = result["messages"][-1]
        print(f"\nAssistant: {assistant_msg.content}")


if __name__ == "__main__":
    main()
