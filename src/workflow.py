from langgraph.graph import StateGraph, START, END

from src.state import ResearchState
from src.agents.planner import planner_agent
from src.agents.researcher import research_agent
from src.agents.evaluator import evaluator_agent
from src.agents.writer import writer_agent


def route_after_evaluation(state: ResearchState) -> str:
    """Decide whether to continue research or write."""

    if state["sufficient_evidence"]:
        return "writer"

    if state["iteration"] >= state["max_iterations"]:
        return "writer"

    return "researcher"


def build_workflow():
    """Build and compile the research workflow."""

    graph = StateGraph(ResearchState)

    graph.add_node("planner", planner_agent)
    graph.add_node("researcher", research_agent)
    graph.add_node("evaluator", evaluator_agent)
    graph.add_node("writer", writer_agent)

    graph.add_edge(START, "planner")
    graph.add_edge("planner", "researcher")
    graph.add_edge("researcher", "evaluator")

    graph.add_conditional_edges(
        "evaluator",
        route_after_evaluation,
        {
            "researcher": "researcher",
            "writer": "writer",
        },
    )

    graph.add_edge("writer", END)

    return graph.compile()
