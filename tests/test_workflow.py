from unittest.mock import patch

from src.state import Evidence
from src.workflow import build_workflow


def make_evidence(page_id):
    return Evidence(
        title=f"Machine Learning Research {page_id}",
        url=f"https://example.com/{page_id}",
        content="Machine learning models and applications.",
    )


def initial_state(max_iterations=2):
    return {
        "question": "What is machine learning?",
        "research_plan": [],
        "evidence": [],
        "evaluation_feedback": "",
        "sufficient_evidence": False,
        "iteration": 0,
        "max_iterations": max_iterations,
        "final_report": "",
        "errors": [],
    }


def test_workflow_with_sufficient_evidence():
    workflow = build_workflow()

    with patch("src.agents.researcher.search_wikipedia") as search:
        search.return_value = [
            make_evidence(1),
            make_evidence(2),
            make_evidence(3),
        ]

        result = workflow.invoke(initial_state())

    assert result["sufficient_evidence"] is True
    assert result["iteration"] == 1
    assert "## References" in result["final_report"]


def test_workflow_respects_iteration_limit():
    workflow = build_workflow()

    with patch("src.agents.researcher.search_wikipedia") as search:
        search.return_value = [make_evidence(1)]

        result = workflow.invoke(initial_state(2))

    assert result["iteration"] == 2
    assert result["sufficient_evidence"] is False
    assert "Evidence is insufficient" in result["final_report"]


def test_workflow_handles_no_evidence():
    workflow = build_workflow()

    with patch("src.agents.researcher.search_wikipedia") as search:
        search.return_value = []

        result = workflow.invoke(initial_state())

    assert result["iteration"] == 2
    assert result["evidence"] == []
    assert "No relevant evidence was found" in result["final_report"]


def test_workflow_handles_api_failures():
    workflow = build_workflow()

    with patch("src.agents.researcher.search_wikipedia") as search:
        search.side_effect = TimeoutError("API timeout")

        result = workflow.invoke(initial_state())

    assert result["iteration"] == 2
    assert len(result["errors"]) == 8
    assert result["sufficient_evidence"] is False
    assert "No relevant evidence was found" in result["final_report"]
