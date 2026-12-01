"""Evidence evaluation with improved relevance scoring."""

import re

from src.state import ResearchState


STOP_WORDS = {
    "what", "is", "the", "a", "an", "of", "in",
    "and", "to", "for", "how", "are", "does",
    "with", "on", "about", "why", "can", "it",
    "explain", "describe", "define", "works",
}

GENERIC_WORDS = {
    "artificial", "intelligence", "ai",
    "technology", "system", "systems",
    "field", "concept",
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

    specific_words = question_words - GENERIC_WORDS
    keywords = specific_words or question_words

    evaluated_evidence = []

    for item in state.get("evidence", []):
        title_words = tokenize(item.title)
        content_words = tokenize(item.content)

        evidence_words = title_words | content_words

        coverage = len(
            keywords & evidence_words
        ) / max(len(keywords), 1)

        title_score = len(
            keywords & title_words
        ) / max(len(keywords), 1)

        if coverage < 0.5:
            score = 0.0
        else:
            score = (
                0.8 * coverage
                + 0.2 * title_score
            )

        evaluated_evidence.append(
            item.model_copy(
                update={"relevance_score": round(score, 3)}
            )
        )

    evaluated_evidence.sort(
        key=lambda item: item.relevance_score,
        reverse=True,
    )

    relevant_evidence = [
        item for item in evaluated_evidence
        if item.relevance_score >= 0.5
    ]

    sufficient = len(relevant_evidence) >= 3

    feedback = (
        "Sufficient relevant evidence collected."
        if sufficient
        else "Additional topic-specific evidence is required."
    )

    return {
        "evidence": evaluated_evidence,
        "sufficient_evidence": sufficient,
        "evaluation_feedback": feedback,
    }
