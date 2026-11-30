import pytest
from pydantic import ValidationError
from src.state import Evidence


def test_valid_evidence():
    evidence = Evidence(
        title="AI Research",
        url="https://example.com",
        content="Research findings about AI.",
        relevance_score=0.85,
    )
    assert evidence.title == "AI Research"
    assert evidence.relevance_score == 0.85


def test_default_relevance_score():
    evidence = Evidence(
        title="AI Research",
        url="https://example.com",
        content="Research findings.",
    )
    assert evidence.relevance_score == 0.0


@pytest.mark.parametrize("score", [-0.1, 1.5])
def test_invalid_relevance_score(score):
    with pytest.raises(ValidationError):
        Evidence(
            title="AI Research",
            url="https://example.com",
            content="Research findings.",
            relevance_score=score,
        )
