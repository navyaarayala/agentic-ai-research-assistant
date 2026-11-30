import pytest
from src.agents.planner import planner_agent


def test_planner_generates_tasks():
    state = {"question": "What is Retrieval-Augmented Generation?"}

    result = planner_agent(state)

    assert "research_plan" in result
    assert len(result["research_plan"]) == 4


def test_planner_preserves_question():
    question = "What is Agentic AI?"
    result = planner_agent({"question": question})

    assert all(
        question in task
        for task in result["research_plan"]
    )


@pytest.mark.parametrize("question", ["", "   "])
def test_planner_rejects_empty_question(question):
    with pytest.raises(ValueError):
        planner_agent({"question": question})
