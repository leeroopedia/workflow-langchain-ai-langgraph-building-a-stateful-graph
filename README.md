# Building a Stateful Graph with LangGraph

> Construct, compile, and execute stateful multi-node graphs using LangGraph's StateGraph builder API.

## Overview

### What is this?

This repository demonstrates how to build processing pipelines as directed graphs where nodes share and transform typed state. Each node receives the current state, performs work, and returns updates that are merged back using configurable reducer functions. The result is a flexible orchestration pattern for multi-step workflows.

### Why use this?

When building applications with multiple processing steps that need to share data, you need a structured way to define the flow of execution and how state is managed. LangGraph's StateGraph provides:

- **Typed state** with configurable merge strategies (append, replace, custom reducers)
- **Explicit control flow** through edges and conditional routing
- **Built-in persistence** via checkpointers for durable, resumable execution
- **Streaming support** to observe per-node updates in real time

Without this pattern, you'd manually wire together function calls, manage shared state through global variables or ad-hoc dictionaries, and build custom logic for branching, error handling, and state persistence.

### When to use this?

Use this workflow when you have discrete processing steps that communicate through shared state and you want explicit control over execution order and branching logic.

**Example use cases:**

- Multi-step data processing pipelines (validate, transform, enrich)
- Chatbot conversation flows with branching logic
- Agent systems that route between specialized handlers
- Workflows that need to pause, persist, and resume later

---

## Quick Start

### Prerequisites

- Python 3.10+
- (Optional) An OpenAI API key for the chat example

### Installation

```bash
git clone https://github.com/leeroopedia/workflow-langchain-ai-langgraph-building-a-stateful-graph.git
cd workflow-langchain-ai-langgraph-building-a-stateful-graph
pip install -r requirements.txt
```

### Basic Usage

```bash
# Run the simplest example: a counter that increments then decrements
python examples/run_counter.py

# Run a data processing pipeline
python examples/run_pipeline.py

# Run a graph with conditional routing
python examples/run_router.py

# Run with streaming to see per-node updates
python examples/run_counter.py --stream
```

---

## Project Structure

```
workflow-langchain-ai-langgraph-building-a-stateful-graph/
├── README.md
├── requirements.txt
├── config/
│   └── default.yaml            # Default parameters for all examples
├── src/
│   ├── __init__.py
│   ├── state/
│   │   ├── __init__.py
│   │   └── schemas.py          # TypedDict state schemas with reducers
│   ├── nodes/
│   │   ├── __init__.py
│   │   ├── counter_nodes.py    # Simple increment/decrement nodes
│   │   ├── pipeline_nodes.py   # Data validation/cleaning/enrichment
│   │   └── router_nodes.py     # Classification and handler nodes
│   └── graphs/
│       ├── __init__.py
│       ├── counter_graph.py    # Linear graph with add_edge()
│       ├── pipeline_graph.py   # Sequential graph with add_sequence()
│       └── router_graph.py     # Branching graph with add_conditional_edges()
├── examples/
│   ├── run_counter.py          # Minimal linear graph
│   ├── run_pipeline.py         # Data pipeline with append-only log
│   ├── run_router.py           # Conditional routing
│   ├── run_chat.py             # LLM-backed chat (requires OpenAI key)
│   └── run_with_checkpointer.py # State persistence across calls
└── tests/
    ├── test_counter_graph.py
    ├── test_pipeline_graph.py
    └── test_router_graph.py
```

**Why this structure?** The code is organized by responsibility: `state/` defines the data schemas, `nodes/` contains the processing functions, and `graphs/` wires them together using StateGraph. This mirrors how you'd build a real application -- state definitions are independent of processing logic, and graph topology is defined separately from node implementations.

---

## Configuration

The `config/default.yaml` file contains default parameters for all examples. Each example also accepts command-line flags that override these defaults.

### Key Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--initial-value` | Starting counter value (counter example) | `0` |
| `--name` / `--value` | Data fields for the pipeline example | `"  Example Item  "` / `"42"` |
| `--input` | Text to classify and route (router example) | `"How does LangGraph work?"` |
| `--model` | OpenAI model name (chat example) | `gpt-4o-mini` |
| `--stream` | Use `stream()` instead of `invoke()` | `false` |

---

## Detailed Usage

### The 6-Step Workflow

Building a stateful graph follows six steps, each demonstrated in the source code:

#### Step 1: Define the State Schema (`src/state/schemas.py`)

Create a `TypedDict` with fields representing the shared state. Annotate fields with reducer functions to control how updates from multiple nodes are merged.

```python
import operator
from typing import Annotated
from typing_extensions import TypedDict

class PipelineState(TypedDict):
    data: dict[str, Any]                          # Last-write-wins
    log: Annotated[list[str], operator.add]        # Append-only
```

#### Step 2: Instantiate the StateGraph Builder (`src/graphs/`)

Pass the state schema to `StateGraph()` to create a builder.

```python
from langgraph.graph import StateGraph

builder = StateGraph(PipelineState)
```

#### Step 3: Add Processing Nodes (`src/nodes/`)

Register functions as nodes. Each function receives the state and returns a partial update dict.

```python
def clean_data(state: PipelineState) -> dict:
    data = dict(state["data"])
    for key, val in data.items():
        if isinstance(val, str):
            data[key] = val.strip().lower()
    return {"data": data, "log": ["data_cleaned"]}

builder.add_node("clean", clean_data)
```

#### Step 4: Connect Nodes with Edges

Use `add_edge()` for linear flow or `add_conditional_edges()` for branching.

```python
from langgraph.graph import START, END

# Linear
builder.add_edge(START, "validate")
builder.add_edge("validate", "clean")

# Conditional
builder.add_conditional_edges("classify", route_fn, {"a": "node_a", "b": "node_b"})
```

#### Step 5: Compile the Graph

Call `compile()` to produce an executable graph. Optionally pass a checkpointer.

```python
graph = builder.compile()

# With persistence:
from langgraph.checkpoint.memory import MemorySaver
graph = builder.compile(checkpointer=MemorySaver())
```

#### Step 6: Execute the Graph

Use `invoke()` for a single result or `stream()` for per-node updates.

```python
result = graph.invoke({"data": {"name": "Alice"}, "log": []})

for step in graph.stream(initial_state, stream_mode="updates"):
    print(step)
```

### Advanced: Checkpointing

The `examples/run_with_checkpointer.py` example shows how to persist state across multiple invocations using `MemorySaver` and a `thread_id`:

```bash
python examples/run_with_checkpointer.py
```

### Advanced: LLM Chat Graph

The `examples/run_chat.py` example builds a graph with an OpenAI model node, demonstrating the `add_messages` reducer for chat history:

```bash
export OPENAI_API_KEY="sk-..."
python examples/run_chat.py --message "Explain stateful graphs" --stream
```

---

## Development

### Running Tests

```bash
pip install pytest
pytest tests/ -v
```

### Code Style

The project uses standard Python type hints and follows PEP 8 conventions.

---

## References

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangGraph GitHub Repository](https://github.com/langchain-ai/langgraph)
- [LangGraph Quickstart Guide](https://langchain-ai.github.io/langgraph/tutorials/introduction/)
- [StateGraph API Reference](https://langchain-ai.github.io/langgraph/reference/graphs/#langgraph.graph.state.StateGraph)

---

## License

MIT
