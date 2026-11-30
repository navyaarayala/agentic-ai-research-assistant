from src.state import ResearchState
from src.tools.search import search_wikipedia


def research_agent(state: ResearchState) -> dict:
    """Collect evidence for the research plan."""

    evidence = list(state.get("evidence", []))
    errors = list(state.get("errors", []))
    seen_urls = {item.url for item in evidence}

    for task in state["research_plan"]:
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
        "evidence": evidence,
        "errors": errors,
        "iteration": state.get("iteration", 0) + 1,
    }
