"""Tests for LLM-powered report generation."""

from unittest.mock import patch

import pytest

from src.state import Evidence
from src.agents.writer import writer_agent


@pytest.fixture
def state():
    return {
        "question": "What is machine learning?",
        "evidence": [
            Evidence(
                title="Machine Learning",
                url="https://example.com/ml",
                content="Machine learning learns from data.",
                relevance_score=0.9,
            )
        ],
        "sufficient_evidence": True,
        "evaluation_feedback": "Relevant evidence found.",
    }


@pytest.fixture
def mock_llm(monkeypatch):
    monkeypatch.setenv("USE_LLM", "true")

    with patch("src.agents.writer.LLMClient") as client:
        yield client.return_value


def test_llm_synthesis(state, mock_llm):
    mock_llm.generate.return_value = (
        "Machine learning identifies patterns in data [1]."
    )

    report = writer_agent(state)["final_report"]

    assert "identifies patterns" in report
    assert "https://example.com/ml" in report


def test_invalid_citation_fallback(state, mock_llm):
    mock_llm.generate.return_value = "Unsupported claim [99]."

    report = writer_agent(state)["final_report"]

    assert "[99]" not in report
    assert "Machine learning learns from data." in report


def test_missing_citation_fallback(state, mock_llm):
    mock_llm.generate.return_value = "Uncited claim."

    report = writer_agent(state)["final_report"]

    assert "Uncited claim." not in report
    assert "Machine learning learns from data." in report


def test_api_failure_fallback(state, mock_llm):
    mock_llm.generate.side_effect = RuntimeError(
        "Service unavailable"
    )

    report = writer_agent(state)["final_report"]

    assert "Machine learning learns from data." in report


def test_no_evidence(state, mock_llm):
    state["evidence"] = []

    report = writer_agent(state)["final_report"]

    assert "No relevant evidence was found." in report
    mock_llm.generate.assert_not_called()
