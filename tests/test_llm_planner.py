"""Tests for LLM-powered research planning."""

import json
from unittest.mock import patch

import pytest

from src.agents.planner import planner_agent


@pytest.fixture
def state():
    return {"question": "What is machine learning?"}


@pytest.fixture
def mock_llm(monkeypatch):
    monkeypatch.setenv("USE_LLM", "true")

    with patch("src.agents.planner.LLMClient") as client:
        yield client.return_value


def test_llm_generates_plan(state, mock_llm):
    queries = [
        "Machine learning fundamentals",
        "Supervised learning algorithms",
        "Machine learning limitations",
        "Machine learning applications",
    ]

    mock_llm.generate.return_value = json.dumps(queries)

    result = planner_agent(state)

    assert result["research_plan"] == queries
    mock_llm.generate.assert_called_once()


def test_invalid_json_fallback(state, mock_llm):
    mock_llm.generate.return_value = "Invalid JSON"

    result = planner_agent(state)

    assert len(result["research_plan"]) == 4
    assert result["research_plan"][0].startswith(
        "Identify key concepts"
    )


def test_duplicate_queries_fallback(state, mock_llm):
    mock_llm.generate.return_value = json.dumps(
        ["Machine learning"] * 4
    )

    result = planner_agent(state)

    assert len(set(result["research_plan"])) == 4
    assert result["research_plan"][0].startswith(
        "Identify key concepts"
    )


def test_llm_unavailable_fallback(state, mock_llm):
    mock_llm.generate.side_effect = RuntimeError(
        "Service unavailable"
    )

    result = planner_agent(state)

    assert len(result["research_plan"]) == 4
    assert result["research_plan"][0].startswith(
        "Identify key concepts"
    )
