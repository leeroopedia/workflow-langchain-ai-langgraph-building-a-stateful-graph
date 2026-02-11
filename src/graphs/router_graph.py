"""Router graph: conditional edges for dynamic branching.

Demonstrates:
- add_conditional_edges() with a routing function
- Multiple possible execution paths through the graph
- Using state fields to control routing decisions
"""

from langgraph.graph import END, START, StateGraph

from src.nodes.router_nodes import classify_input, handle_greeting, handle_question
from src.state.schemas import RouterState


def _route_by_classification(state: RouterState) -> str:
    """Routing function that reads the `route` field set by classify_input.

    Returns:
        The name of the next node to execute.
    """
    return state["route"]


def build_router_graph() -> "CompiledStateGraph":
    """Build a graph with conditional routing.

    Flow:
        START -> classify_input --(greeting)--> handle_greeting -> END
                                --(question)--> handle_question -> END

    Returns:
        A compiled graph with conditional branching.
    """
    builder = StateGraph(RouterState)

    # Add nodes
    builder.add_node("classify_input", classify_input)
    builder.add_node("greeting", handle_greeting)
    builder.add_node("question", handle_question)

    # Entry edge
    builder.add_edge(START, "classify_input")

    # Conditional edges from classifier to handlers
    builder.add_conditional_edges(
        "classify_input",
        _route_by_classification,
        {"greeting": "greeting", "question": "question"},
    )

    # Both handlers lead to END
    builder.add_edge("greeting", END)
    builder.add_edge("question", END)

    return builder.compile()
