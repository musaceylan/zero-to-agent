"""Pause a real LangGraph run and resume the same thread with a decision."""
from typing import TypedDict
import argparse
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt


class State(TypedDict, total=False):
    ticket: int
    proposal: str
    approved: bool
    outcome: str


def draft(state):
    return {"proposal": f"Review the release notes for ticket {state['ticket']}"}


def gate(state):
    decision = interrupt(state["proposal"])
    return {"approved": decision is True}


def make_graph():
    builder = StateGraph(State)
    builder.add_node("draft", draft)
    builder.add_node("gate", gate)
    builder.add_node("accept", lambda state: {"outcome": "approved"})
    builder.add_node("cancel", lambda state: {"outcome": "cancelled"})
    builder.add_edge(START, "draft")
    builder.add_edge("draft", "gate")
    builder.add_conditional_edges("gate", lambda s: "accept" if s["approved"] else "cancel",
                                  ["accept", "cancel"])
    builder.add_edge("accept", END)
    builder.add_edge("cancel", END)
    return builder.compile(checkpointer=InMemorySaver())


def run(approve):
    graph = make_graph()
    config = {"configurable": {"thread_id": "demo87"}}
    pause = graph.invoke({"ticket": 87}, config=config)
    print("Paused:", pause["__interrupt__"][0].value)
    result = graph.invoke(Command(resume=approve), config=config)
    return result["outcome"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--approve", action="store_true")
    print(run(parser.parse_args().approve))
