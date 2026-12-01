"""Unit tests for adaptive research query refinement."""

import json
from unittest.mock import patch

import pytest

from src.agents.researcher import refine_queries


@pytest.fixture
def state():
    return {
        "question": "What is machine learning?",
        "research_plan": [
            "Machine learning basics",
            "Machine learning algorithms",
            "Machine learning applications",
            "Machine learning limitations",
        ],
        "iteration": 1,
        "evidence": [],
        "evaluation_feedback": "More evidence needed.",
    }


def test_first_iteration_preserves_queries(state):
    state["iteration"] = 0

    assert refine_queries(state) == state["research_plan"]


def test_rule_based_refinement(state, monkeypatch):
    monkeypatch.setenv("USE_LLM", "false")

    queries = refine_queries(state)

    assert len(queries) == 4
    assert len(set(queries)) == 4
    assert queries != state["research_plan"]


@pytest.fixture
def mock_llm(monkeypatch):
    monkeypatch.setenv("USE_LLM", "true")

    with patch("src.agents.researcher.LLMClient") as client:
        yield client.return_value


def test_llm_refinement(state, mock_llm):
    queries = [
        "Supervised learning methods",
        "Unsupervised learning techniques",
        "Model evaluation metrics",
        "Machine learning case studies",
    ]

    mock_llm.generate.return_value = json.dumps(queries)

    assert refine_queries(state) == queries


def test_invalid_json_fallback(state, mock_llm):
    mock_llm.generate.return_value = "Invalid JSON"

    queries = refine_queries(state)

    assert len(queries) == 4
    assert queries != state["research_plan"]


def test_repeated_queries_fallback(state, mock_llm):
    mock_llm.generate.return_value = json.dumps(
        state["research_plan"]
    )

    queries = refine_queries(state)

    assert queries != state["research_plan"]


def test_api_failure_fallback(state, mock_llm):
    mock_llm.generate.side_effect = RuntimeError(
        "Service unavailable"
    )

    queries = refine_queries(state)

    assert len(queries) == 4
    assert queries != state["research_plan"]
