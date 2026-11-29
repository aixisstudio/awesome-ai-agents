"""LangGraph hello-agent skeleton that runs WITHOUT an API key.

Install: pip install langgraph
Run:     python langgraph_hello.py

It shows the core idea: explicit state, nodes that update it, and a
conditional edge that loops until a condition is met. Swap `draft` for an
LLM call when you are ready.
"""
from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    topic: str
    draft: str
    attempts: int


def draft(state: State) -> dict:
    n = state["attempts"] + 1
    return {"draft": f"Attempt {n}: notes about {state['topic']}", "attempts": n}


def route(state: State) -> str:
    return END if state["attempts"] >= 2 else "draft"


graph = StateGraph(State)
graph.add_node("draft", draft)
graph.add_edge(START, "draft")
graph.add_conditional_edges("draft", route)
app = graph.compile()

if __name__ == "__main__":
    print(app.invoke({"topic": "network privacy", "draft": "", "attempts": 0}))
