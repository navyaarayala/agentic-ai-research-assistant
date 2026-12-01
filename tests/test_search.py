import json
from unittest.mock import patch, MagicMock

import pytest

from src.tools.search import search_wikipedia


def mock_api_response(data):
    response = MagicMock()
    response.read.return_value = json.dumps(
        data
    ).encode("utf-8")
    return response


def test_search_returns_evidence():
    mock_data = {
        "query": {
            "pages": [
                {
                    "title": "Artificial Intelligence",
                    "pageid": 12345,
                    "index": 1,
                    "extract": "AI research & applications",
                }
            ]
        }
    }

    with patch("src.tools.search.urlopen") as mock_urlopen:
        mock_urlopen.return_value.__enter__.return_value = (
            mock_api_response(mock_data)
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
    with patch("src.tools.search.urlopen") as mock_urlopen:
        mock_urlopen.return_value.__enter__.return_value = (
            mock_api_response({"query": {"pages": []}})
        )

        results = search_wikipedia("Unknown topic")

    assert results == []


def test_search_skips_empty_extracts():
    mock_data = {
        "query": {
            "pages": [
                {
                    "title": "Empty article",
                    "pageid": 123,
                    "extract": "",
                }
            ]
        }
    }

    with patch("src.tools.search.urlopen") as mock_urlopen:
        mock_urlopen.return_value.__enter__.return_value = (
            mock_api_response(mock_data)
        )

        results = search_wikipedia("Unknown topic")

    assert results == []


def test_search_handles_api_error():
    mock_data = {
        "error": {
            "info": "Wikipedia API error."
        }
    }

    with patch("src.tools.search.urlopen") as mock_urlopen:
        mock_urlopen.return_value.__enter__.return_value = (
            mock_api_response(mock_data)
        )

        with pytest.raises(RuntimeError):
            search_wikipedia("Artificial Intelligence")