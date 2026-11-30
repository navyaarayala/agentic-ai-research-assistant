from typing import TypedDict
from pydantic import BaseModel, Field


class Evidence(BaseModel):
    """A piece of evidence collected during research."""

    title: str
    url: str
    content: str
    relevance_score: float = Field(default=0.0, ge=0.0, le=1.0)


class ResearchState(TypedDict):
    """Shared state passed between research workflow nodes."""

    question: str
    research_plan: list[str]
    evidence: list[Evidence]
    evaluation_feedback: str
    sufficient_evidence: bool
    iteration: int
    max_iterations: int
    final_report: str
    errors: list[str]
