"""Wikipedia evidence retrieval using article extracts."""

import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from src.state import Evidence


def search_wikipedia(
    query: str, limit: int = 5
) -> list[Evidence]:
    """Retrieve introductory article extracts from Wikipedia."""

    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    if not 1 <= limit <= 20:
        raise ValueError("Limit must be between 1 and 20.")

    params = urlencode({
        "action": "query",
        "generator": "search",
        "gsrsearch": query,
        "gsrlimit": limit,
        "gsrnamespace": 0,
        "prop": "extracts",
        "exintro": 1,
        "explaintext": 1,
        "exlimit": limit,
        "format": "json",
        "formatversion": 2,
    })

    url = f"https://en.wikipedia.org/w/api.php?{params}"

    request = Request(
        url,
        headers={
            "User-Agent": (
                "AgenticResearchAssistant/0.2 "
                "(https://github.com/navyaarayala/"
                "agentic-ai-research-assistant)"
            )
        },
    )

    with urlopen(request, timeout=15) as response:
        data = json.load(response)

    if "error" in data:
        raise RuntimeError(
            data["error"].get("info", "Wikipedia API error.")
        )

    pages = data.get("query", {}).get("pages", [])

    pages = sorted(
        pages,
        key=lambda page: page.get("index", 999),
    )

    evidence = []

    for page in pages:
        content = page.get("extract", "").strip()

        if not content:
            continue

        evidence.append(
            Evidence(
                title=page["title"],
                url=(
                    "https://en.wikipedia.org/"
                    f"?curid={page['pageid']}"
                ),
                content=content,
            )
        )

    return evidence
