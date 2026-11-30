from src.agents.evaluator import evaluator_agent, tokenize
from src.state import Evidence


def make_evidence(title, page_id, content=""):
    return Evidence(
        title=title,
        url=f"https://example.com/{page_id}",
        content=content,
    )


def test_tokenize_removes_stop_words():
    assert tokenize("What is Machine Learning?") == {
        "machine", "learning"
    }


def test_evaluator_scores_relevance():
    state = {
        "question": "What is machine learning?",
        "evidence": [
            make_evidence("Machine Learning", 1),
            make_evidence("Computer Hardware", 2),
        ],
    }

    result = evaluator_agent(state)

    assert result["evidence"][0].relevance_score == 1.0
    assert result["evidence"][1].relevance_score == 0.0


def test_evaluator_ranks_evidence():
    state = {
        "question": "Machine learning",
        "evidence": [
            make_evidence("Computer Hardware", 1),
            make_evidence("Machine Learning", 2),
        ],
    }

    result = evaluator_agent(state)

    assert result["evidence"][0].title == "Machine Learning"


def test_evaluator_sufficient_evidence():
    state = {
        "question": "Machine learning",
        "evidence": [
            make_evidence("Machine Learning Basics", 1),
            make_evidence("Machine Learning Models", 2),
            make_evidence("Machine Learning Applications", 3),
        ],
    }

    result = evaluator_agent(state)

    assert result["sufficient_evidence"] is True


def test_evaluator_insufficient_evidence():
    state = {
        "question": "Machine learning",
        "evidence": [
            make_evidence("Machine Learning", 1),
        ],
    }

    result = evaluator_agent(state)

    assert result["sufficient_evidence"] is False


def test_evaluator_handles_empty_evidence():
    result = evaluator_agent({
        "question": "Machine learning",
        "evidence": [],
    })

    assert result["evidence"] == []
    assert result["sufficient_evidence"] is False
