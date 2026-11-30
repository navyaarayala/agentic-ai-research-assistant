from src.state import ResearchState


def planner_agent(state: ResearchState) -> dict:
    """Generate an initial research plan."""

    question = state["question"].strip()

    if not question:
        raise ValueError("Research question cannot be empty.")

    research_plan = [
        f"Identify key concepts related to: {question}",
        f"Find relevant evidence and research about: {question}",
        f"Investigate limitations and challenges of: {question}",
        f"Explore practical applications of: {question}",
    ]

    return {"research_plan": research_plan}
