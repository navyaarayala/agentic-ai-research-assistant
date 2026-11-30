from src.agents.writer import writer_agent
from src.state import Evidence


def make_evidence(title, page_id, score=0.9):
    return Evidence(
        title=title,
        url=f"https://example.com/{page_id}",
        content=f"Research findings about {title}.",
        relevance_score=score,
    )


def test_writer_generates_report():
    state = {
        "question": "What is Agentic AI?",
        "evidence": [make_evidence("Agentic AI", 1)],
        "sufficient_evidence": True,
    }

    report = writer_agent(state)["final_report"]

    assert "# Research Report" in report
    assert "What is Agentic AI?" in report
    assert "## Key Findings" in report
    assert "## References" in report


def test_writer_includes_citations():
    state = {
        "question": "Artificial Intelligence",
        "evidence": [
            make_evidence("AI", 1),
            make_evidence("Machine Learning", 2),
        ],
    }

    report = writer_agent(state)["final_report"]

    assert "Research findings about AI. [1]" in report
    assert "Research findings about Machine Learning. [2]" in report
    assert "[1] AI — https://example.com/1" in report
    assert "[2] Machine Learning — https://example.com/2" in report


def test_writer_filters_irrelevant_evidence():
    state = {
        "question": "Machine Learning",
        "evidence": [
            make_evidence("Machine Learning", 1, 0.9),
            make_evidence("Unrelated Topic", 2, 0.1),
        ],
    }

    report = writer_agent(state)["final_report"]

    assert "Machine Learning" in report
    assert "Unrelated Topic" not in report


def test_writer_handles_empty_evidence():
    state = {
        "question": "Artificial Intelligence",
        "evidence": [],
    }

    report = writer_agent(state)["final_report"]

    assert "No relevant evidence was found." in report


def test_writer_reports_insufficient_evidence():
    state = {
        "question": "Agentic AI",
        "evidence": [make_evidence("AI Agents", 1)],
        "sufficient_evidence": False,
    }

    report = writer_agent(state)["final_report"]

    assert "Evidence is insufficient" in report
