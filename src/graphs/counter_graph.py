"""Counter graph: a minimal linear StateGraph.

Demonstrates:
- Step 1: Define a simple TypedDict state (CounterState)
- Step 2: Instantiate StateGraph with the schema
- Step 3: Add two nodes (increment, decrement)
- Step 4: Connect nodes with add_edge in a linear chain
- Step 5: Compile the graph
"""

from langgraph.graph import END, START, StateGraph

from src.nodes.counter_nodes import decrement, increment
from src.state.schemas import CounterState


def build_counter_graph() -> "CompiledStateGraph":
    """Build a linear graph: START -> increment -> decrement -> END.

    Returns:
        A compiled graph that increments then decrements the counter.
    """
    # Step 2: Instantiate the builder with our state schema
    builder = StateGraph(CounterState)

    # Step 3: Add processing nodes
    builder.add_node("increment", increment)
    builder.add_node("decrement", decrement)

    # Step 4: Connect nodes with edges
    builder.add_edge(START, "increment")
    builder.add_edge("increment", "decrement")
    builder.add_edge("decrement", END)

    # Step 5: Compile
    return builder.compile()
