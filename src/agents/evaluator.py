import re

from src.state import ResearchState


STOP_WORDS = {
    "what", "is", "the", "a", "an", "of", "in",
    "and", "to", "for", "how", "are", "does",
    "with", "on", "about", "why", "can", "it",
}


def tokenize(text: str) -> set[str]:
    """Extract meaningful words from text."""

    return {
        word
        for word in re.findall(r"\b\w+\b", text.lower())
        if word not in STOP_WORDS
    }


def evaluator_agent(state: ResearchState) -> dict:
    """Evaluate evidence relevance and sufficiency."""

    question_words = tokenize(state["question"])
    evaluated_evidence = []

    for item in state.get("evidence", []):
        evidence_words = tokenize(
            f"{item.title} {item.content}"
        )

        overlap = question_words & evidence_words

        score = len(overlap) / max(len(question_words), 1)

        evaluated_evidence.append(
            item.model_copy(
                update={"relevance_score": score}
            )
        )

    evaluated_evidence.sort(
        key=lambda item: item.relevance_score,
        reverse=True,
    )

    relevant_evidence = [
        item for item in evaluated_evidence
        if item.relevance_score >= 0.3
    ]

    sufficient = len(relevant_evidence) >= 3

    feedback = (
        "Sufficient relevant evidence collected."
        if sufficient
        else "Additional relevant evidence is required."
    )

    return {
        "evidence": evaluated_evidence,
        "sufficient_evidence": sufficient,
        "evaluation_feedback": feedback,
    }
