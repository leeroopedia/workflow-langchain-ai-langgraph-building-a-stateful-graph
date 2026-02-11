"""Tests for the pipeline graph."""

from src.graphs.pipeline_graph import build_pipeline_graph


def test_pipeline_cleans_and_enriches():
    """Pipeline should strip/lower strings and add name_length."""
    graph = build_pipeline_graph()
    result = graph.invoke({
        "data": {"name": "  Alice  ", "value": "42"},
        "log": [],
    })
    assert result["data"]["name"] == "alice"
    assert result["data"]["name_length"] == 5
    assert "validation_passed" in result["log"]
    assert "data_cleaned" in result["log"]
    assert "data_enriched" in result["log"]


def test_pipeline_missing_keys():
    """Pipeline should log validation failure when keys are missing."""
    graph = build_pipeline_graph()
    result = graph.invoke({
        "data": {"other": "field"},
        "log": [],
    })
    assert any("validation_failed" in entry for entry in result["log"])
