"""Router nodes demonstrating conditional edges.

The `classify_input` node sets a `route` field in the state, which a
routing function reads to decide which downstream node to execute.
"""

import logging

from src.state.schemas import RouterState

logger = logging.getLogger(__name__)


def classify_input(state: RouterState) -> dict:
    """Classify input text as a greeting or a question.

    Simple heuristic: if the text ends with '?' it is a question,
    otherwise treat it as a greeting.
    """
    text = state["input_text"].strip()
    if text.endswith("?"):
        route = "question"
    else:
        route = "greeting"
    logger.info("Classified '%s' as '%s'", text, route)
    return {"route": route, "log": [f"classified_as:{route}"]}


def handle_greeting(state: RouterState) -> dict:
    """Respond to a greeting."""
    name = state["input_text"].strip().rstrip("!")
    result = f"Hello! You said: '{name}'. Nice to meet you!"
    logger.info("Handled greeting: %s", result)
    return {"result": result, "log": ["handled_greeting"]}


def handle_question(state: RouterState) -> dict:
    """Respond to a question."""
    question = state["input_text"].strip()
    result = f"That's a great question: '{question}'. Let me think about it."
    logger.info("Handled question: %s", result)
    return {"result": result, "log": ["handled_question"]}
