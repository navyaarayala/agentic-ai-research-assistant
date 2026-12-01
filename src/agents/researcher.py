"""Research agent with adaptive query refinement."""

import json
import logging
import os

from src.state import ResearchState
from src.tools.search import search_wikipedia
from src.llm_client import LLMClient

logger = logging.getLogger(__name__)


def refine_queries(state: ResearchState) -> list[str]:
    """Generate alternative queries for subsequent iterations."""

    original_queries = state["research_plan"]
    iteration = state.get("iteration", 0)
    question = state.get("question", "").strip()

    if iteration == 0 or not question:
        return original_queries

    topics = [
        ["fundamentals", "methods", "examples", "challenges"],
        ["history", "algorithms", "case studies", "limitations"],
        ["applications", "evaluation", "techniques", "benefits"],
        ["architecture", "implementation", "research", "risks"],
    ]

    fallback_queries = [
        f"{question} {topic}"
        for topic in topics[(iteration - 1) % len(topics)]
    ]

    if os.getenv("USE_LLM", "false").lower() != "true":
        return fallback_queries

    prompt = f"""
    Generate four new Wikipedia search queries.

    Research question: {question}
    Previous queries: {original_queries}
    Evaluation feedback: {state.get("evaluation_feedback", "")}
    Existing sources: {[item.title for item in state.get("evidence", [])]}

    Address missing evidence and avoid previous queries.
    Return only a JSON array of four distinct strings.
    """

    try:
        response = LLMClient().generate(prompt)
        queries = json.loads(response)

        if (
            isinstance(queries, list)
            and len(queries) == 4
            and all(
                isinstance(q, str) and q.strip()
                for q in queries
            )
            and len({q.strip().lower() for q in queries}) == 4
            and not (
                {q.strip().lower() for q in queries}
                & {q.strip().lower() for q in original_queries}
            )
        ):
            return [q.strip() for q in queries]

        raise ValueError("Invalid refined queries.")

    except Exception as exc:
        logger.warning(
            "Query refinement failed (%s). Using fallback.",
            type(exc).__name__,
        )

        return fallback_queries


def research_agent(state: ResearchState) -> dict:
    """Collect evidence using adaptive research queries."""

    evidence = list(state.get("evidence", []))
    errors = list(state.get("errors", []))
    seen_urls = {item.url for item in evidence}

    queries = refine_queries(state)

    for task in queries:
        try:
            results = search_wikipedia(task, limit=3)

            for item in results:
                if item.url not in seen_urls:
                    evidence.append(item)
                    seen_urls.add(item.url)

        except Exception as exc:
            errors.append(
                f"Research failed for '{task}': {exc}"
            )

    return {
        "research_plan": queries,
        "evidence": evidence,
        "errors": errors,
        "iteration": state.get("iteration", 0) + 1,
    }
