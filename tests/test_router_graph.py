"""Tests for the router graph."""

from src.graphs.router_graph import build_router_graph


def test_router_routes_questions():
    """Input ending with '?' should be routed to the question handler."""
    graph = build_router_graph()
    result = graph.invoke({
        "input_text": "What is LangGraph?",
        "route": "",
        "result": "",
        "log": [],
    })
    assert result["route"] == "question"
    assert "classified_as:question" in result["log"]
    assert "handled_question" in result["log"]


def test_router_routes_greetings():
    """Input without '?' should be routed to the greeting handler."""
    graph = build_router_graph()
    result = graph.invoke({
        "input_text": "Hello there!",
        "route": "",
        "result": "",
        "log": [],
    })
    assert result["route"] == "greeting"
    assert "classified_as:greeting" in result["log"]
    assert "handled_greeting" in result["log"]
