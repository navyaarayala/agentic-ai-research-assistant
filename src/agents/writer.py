from src.state import ResearchState


def writer_agent(state: ResearchState) -> dict:
    """Generate a structured research report with citations."""

    question = state["question"]

    evidence = [
        item for item in state.get("evidence", [])
        if item.relevance_score >= 0.3
    ]

    if not evidence:
        return {
            "final_report": (
                f"# Research Report\n\n"
                f"## Research Question\n{question}\n\n"
                "No relevant evidence was found."
            )
        }

    sections = [
        "# Research Report",
        f"## Research Question\n{question}",
        "## Key Findings",
    ]

    for index, item in enumerate(evidence, start=1):
        sections.append(
            f"### {item.title}\n"
            f"{item.content} [{index}]"
        )

    sections.append("## Evidence Assessment")

    sections.append(
        state.get("evaluation_feedback", "Not evaluated.")
    )

    if not state.get("sufficient_evidence", False):
        sections.append(
            "Note: Evidence is insufficient. "
            "Further research is recommended."
        )

    sections.append("## References")

    for index, item in enumerate(evidence, start=1):
        sections.append(
            f"[{index}] {item.title} — {item.url}"
        )

    return {"final_report": "\n\n".join(sections)}
