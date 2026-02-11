"""State schema definitions for different graph patterns.

Each schema demonstrates a different approach to defining state in LangGraph:
- Simple last-write-wins fields (CounterState)
- Append-only lists with operator.add reducer (PipelineState)
- Chat messages with add_messages reducer (ChatState)
- Mixed fields for conditional routing (RouterState)
"""

import operator
from typing import Annotated, Any

from langchain_core.messages import AnyMessage
from langgraph.graph import add_messages
from typing_extensions import TypedDict


class CounterState(TypedDict):
    """Simple state with last-write-wins semantics.

    Each node that writes to a field replaces the previous value entirely.
    This is the default behavior for unannotated TypedDict fields.
    """

    value: int
    step_name: str


class PipelineState(TypedDict):
    """State with an append-only log using operator.add reducer.

    The `log` field uses `operator.add` so each node's update is appended
    to the existing list rather than replacing it.
    """

    data: dict[str, Any]
    log: Annotated[list[str], operator.add]


class ChatState(TypedDict):
    """State for chat-based graphs using the add_messages reducer.

    The `add_messages` reducer handles message deduplication by ID,
    appending new messages and updating existing ones.
    """

    messages: Annotated[list[AnyMessage], add_messages]
    user_name: str


class RouterState(TypedDict):
    """State for graphs with conditional routing.

    Includes a `route` field that routing functions can inspect to decide
    which node to execute next.
    """

    input_text: str
    route: str
    result: str
    log: Annotated[list[str], operator.add]
