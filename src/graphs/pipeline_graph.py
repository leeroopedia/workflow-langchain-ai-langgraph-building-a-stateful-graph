"""Pipeline graph: a linear data processing pipeline.

Demonstrates:
- State with operator.add reducer for append-only log
- add_sequence() for convenient linear chains
- Streaming execution to observe per-node updates
"""

from langgraph.graph import StateGraph

from src.nodes.pipeline_nodes import clean_data, enrich_data, validate_data
from src.state.schemas import PipelineState


def build_pipeline_graph() -> "CompiledStateGraph":
    """Build a data pipeline: validate -> clean -> enrich.

    Uses `add_sequence()` for a concise linear pipeline definition.

    Returns:
        A compiled graph that validates, cleans, and enriches data.
    """
    builder = StateGraph(PipelineState)

    # add_sequence connects nodes in order: START -> validate -> clean -> enrich -> END
    builder.add_sequence([validate_data, clean_data, enrich_data])

    return builder.compile()
