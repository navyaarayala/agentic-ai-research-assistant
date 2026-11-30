from unittest.mock import patch

from src.agents.researcher import research_agent
from src.state import Evidence


def make_evidence(title="AI Research", page_id=123):
    return Evidence(
        title=title,
        url=f"https://en.wikipedia.org/?curid={page_id}",
        content="Research findings about artificial intelligence.",
    )


def test_research_agent_collects_evidence():
    state = {"research_plan": ["Artificial Intelligence"]}

    with patch("src.agents.researcher.search_wikipedia") as search:
        search.return_value = [make_evidence()]
        result = research_agent(state)

    assert len(result["evidence"]) == 1
    assert result["iteration"] == 1
    assert result["errors"] == []


def test_research_agent_removes_duplicates():
    state = {"research_plan": ["AI", "Machine Learning"]}

    with patch("src.agents.researcher.search_wikipedia") as search:
        search.return_value = [make_evidence()]
        result = research_agent(state)

    assert len(result["evidence"]) == 1


def test_research_agent_handles_failures():
    state = {"research_plan": ["AI", "Machine Learning"]}

    with patch("src.agents.researcher.search_wikipedia") as search:
        search.side_effect = [
            TimeoutError("Request timed out"),
            [make_evidence()],
        ]
        result = research_agent(state)

    assert len(result["errors"]) == 1
    assert len(result["evidence"]) == 1
    assert "Request timed out" in result["errors"][0]


def test_research_agent_preserves_existing_evidence():
    existing = make_evidence("Existing source", 100)

    state = {
        "research_plan": ["AI"],
        "evidence": [existing],
        "iteration": 1,
    }

    with patch("src.agents.researcher.search_wikipedia") as search:
        search.return_value = [make_evidence("New source", 200)]
        result = research_agent(state)

    assert len(result["evidence"]) == 2
    assert existing in result["evidence"]
    assert result["iteration"] == 2
