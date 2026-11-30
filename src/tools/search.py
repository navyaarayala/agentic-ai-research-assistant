import json
import re
from html import unescape
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from src.state import Evidence


def search_wikipedia(
    query: str, limit: int = 5
) -> list[Evidence]:
    """Retrieve research evidence from Wikipedia."""

    if not query.strip():
        raise ValueError("Search query cannot be empty.")

    if not 1 <= limit <= 20:
        raise ValueError("Limit must be between 1 and 20.")

    params = urlencode({
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srlimit": limit,
        "format": "json",
    })

    url = f"https://en.wikipedia.org/w/api.php?{params}"

    request = Request(
        url,
        headers={
            "User-Agent": (
                "AgenticResearchAssistant/0.1 "
                "(https://github.com/navyaarayala/"
                "agentic-ai-research-assistant)"
            )
        },
    )

    with urlopen(request, timeout=15) as response:
        data = json.load(response)

    evidence = []

    for result in data.get("query", {}).get("search", []):
        content = unescape(
            re.sub(r"<[^>]+>", "", result["snippet"])
        )

        evidence.append(
            Evidence(
                title=result["title"],
                url=(
                    "https://en.wikipedia.org/"
                    f"?curid={result['pageid']}"
                ),
                content=content,
            )
        )

    return evidence
