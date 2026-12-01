"""Research planner with optional LLM-powered query generation."""

import json
import logging
import os

from src.state import ResearchState
from src.llm_client import LLMClient

logger = logging.getLogger(__name__)


def planner_agent(state: ResearchState) -> dict:
    question = state["question"].strip()

    if not question:
        raise ValueError("Research question cannot be empty.")

    fallback_plan = [
        f"Identify key concepts related to: {question}",
        f"Find relevant evidence and research about: {question}",
        f"Investigate limitations and challenges of: {question}",
        f"Explore practical applications of: {question}",
    ]

    if os.getenv("USE_LLM", "false").lower() != "true":
        return {"research_plan": fallback_plan}

    prompt = f"""
    You are an expert research planner.

    Research question: {question}

    Generate exactly four distinct, focused search queries
    suitable for searching Wikipedia.

    Cover key concepts, supporting evidence, limitations,
    and practical applications.

    Return only a JSON array of four strings.
    Do not include markdown or explanations.
    """

    try:
        client = LLMClient()
        response = client.generate(prompt)
        queries = json.loads(response)

        if (
            isinstance(queries, list)
            and len(queries) == 4
            and all(
                isinstance(q, str) and q.strip()
                for q in queries
            )
            and len({q.strip().lower() for q in queries}) == 4
        ):
            return {
                "research_plan": [q.strip() for q in queries]
            }

        raise ValueError("Invalid research plan.")

    except Exception as exc:
        logger.warning(
            "LLM planning failed (%s). Using fallback.",
            type(exc).__name__,
        )

        return {"research_plan": fallback_plan}
