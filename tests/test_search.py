import json
from unittest.mock import patch, MagicMock

import pytest

from src.tools.search import search_wikipedia


def test_search_returns_evidence():
    mock_data = {
        "query": {
            "search": [
                {
                    "title": "Artificial Intelligence",
                    "pageid": 12345,
                    "snippet": "<span>AI</span> research &amp; applications",
                }
            ]
        }
    }

    mock_response = MagicMock()
    mock_response.read.return_value = json.dumps(
        mock_data
    ).encode("utf-8")

    with patch("src.tools.search.urlopen") as mock_urlopen:
        mock_urlopen.return_value.__enter__.return_value = (
            mock_response
        )

        results = search_wikipedia("Artificial Intelligence")

    assert len(results) == 1
    assert results[0].title == "Artificial Intelligence"
    assert results[0].content == "AI research & applications"
    assert results[0].url == "https://en.wikipedia.org/?curid=12345"


@pytest.mark.parametrize("query", ["", "   "])
def test_search_rejects_empty_query(query):
    with pytest.raises(ValueError):
        search_wikipedia(query)


@pytest.mark.parametrize("limit", [0, 21])
def test_search_rejects_invalid_limit(limit):
    with pytest.raises(ValueError):
        search_wikipedia("Artificial Intelligence", limit)


def test_search_returns_empty_results():
    mock_response = MagicMock()
    mock_response.read.return_value = json.dumps(
        {"query": {"search": []}}
    ).encode("utf-8")

    with patch("src.tools.search.urlopen") as mock_urlopen:
        mock_urlopen.return_value.__enter__.return_value = (
            mock_response
        )

        results = search_wikipedia("Unknown topic")

    assert results == []
