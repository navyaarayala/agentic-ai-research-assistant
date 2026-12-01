"""Unit tests for the Gemini LLM client."""

from unittest.mock import patch, MagicMock

import pytest
from google.genai import errors

from src.llm_client import LLMClient


@pytest.fixture
def llm():
    with patch.dict(
        "os.environ", {"GEMINI_API_KEY": "test-key"}
    ):
        with patch("src.llm_client.genai.Client"):
            yield LLMClient()


def make_api_error():
    return errors.ServerError(
        503,
        {
            "error": {
                "code": 503,
                "message": "Service unavailable",
                "status": "UNAVAILABLE",
            }
        },
    )


def test_successful_response(llm):
    llm.client.models.generate_content.return_value = (
        MagicMock(text="Research completed.")
    )

    assert llm.generate("Test prompt") == "Research completed."


def test_missing_api_key():
    with patch.dict("os.environ", {}, clear=True):
        with pytest.raises(ValueError, match="GEMINI_API_KEY"):
            LLMClient()


@patch("src.llm_client.time.sleep")
def test_retry_after_failure(mock_sleep, llm):
    llm.client.models.generate_content.side_effect = [
        make_api_error(),
        MagicMock(text="Retry successful."),
    ]

    assert llm.generate("Test prompt") == "Retry successful."
    assert llm.client.models.generate_content.call_count == 2
    mock_sleep.assert_called_once_with(1)


@patch("src.llm_client.time.sleep")
def test_fallback_model(mock_sleep, llm):
    llm.client.models.generate_content.side_effect = [
        make_api_error(),
        make_api_error(),
        make_api_error(),
        MagicMock(text="Fallback successful."),
    ]

    assert llm.generate("Test prompt") == "Fallback successful."

    calls = llm.client.models.generate_content.call_args_list
    assert calls[-1].kwargs["model"] == llm.models[1]


@patch("src.llm_client.time.sleep")
def test_all_models_fail(mock_sleep, llm):
    llm.client.models.generate_content.side_effect = make_api_error()

    with pytest.raises(RuntimeError, match="All configured"):
        llm.generate("Test prompt")

    assert llm.client.models.generate_content.call_count == (
        len(set(llm.models)) * 3
    )
