"""Tests for the counter graph."""

from src.graphs.counter_graph import build_counter_graph


def test_counter_graph_increment_then_decrement():
    """The counter should return to its starting value after inc + dec."""
    graph = build_counter_graph()
    result = graph.invoke({"value": 5, "step_name": "init"})
    assert result["value"] == 5
    assert result["step_name"] == "decrement"


def test_counter_graph_zero():
    """Counter starting at zero should go 0 -> 1 -> 0."""
    graph = build_counter_graph()
    result = graph.invoke({"value": 0, "step_name": "init"})
    assert result["value"] == 0
