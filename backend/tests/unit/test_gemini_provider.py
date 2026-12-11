from unittest.mock import AsyncMock, Mock, patch

import pytest
from google.genai import errors

from app.core.exceptions import (
    ProviderError,
    ProviderTimeoutError,
    ProviderUnavailableError,
)
from app.providers.gemini.provider import GeminiProvider


@pytest.mark.anyio
async def test_gemini_generate_returns_text():
    """
    checks the returned text flow
    """
    # arrange
    response = Mock(text="Hello from Gemini")

    sdk_client = Mock()
    sdk_client.models.generate_content = AsyncMock(return_value=response)

    client_instance = Mock()
    client_instance.aio = sdk_client

    # act
    with patch("app.providers.gemini.provider.genai.Client") as mock_client:
        mock_client.return_value = client_instance

        provider = GeminiProvider(api_key="test-key", model="test-model")

        result = await provider.generate("Hi")

    # assert
    assert result == "Hello from Gemini"
    sdk_client.models.generate_content.assert_awaited_once_with(
        model="test-model", contents="Hi"
    )


@pytest.mark.anyio
async def test_gemini_generate_timeout():
    """
    raises ProviderTimeoutError on api request timeout
    """
    # arrage
    sdk_client = Mock()
    sdk_client.models.generate_content = AsyncMock(side_effect=TimeoutError())

    client_instance = Mock()
    client_instance.aio = sdk_client

    # act + assert
    with patch("app.providers.gemini.provider.genai.Client") as mock_client:
        mock_client.return_value = client_instance

        provider = GeminiProvider(api_key="test-key", model="test-model")

        with pytest.raises(ProviderTimeoutError):
            await provider.generate("Hi")


@pytest.mark.anyio
async def test_gemini_generate_empty_response_error():
    """
    raises ProviderError on empty Gemini response
    """
    # arrange
    response = Mock(text="")
    sdk_client = Mock()
    sdk_client.models.generate_content = AsyncMock(return_value=response)

    client_instance = Mock()
    client_instance.aio = sdk_client

    # act + assert
    with patch("app.providers.gemini.provider.genai.Client") as mock_client:
        mock_client.return_value = client_instance

        provider = GeminiProvider(api_key="test-key", model="test-model")

        with pytest.raises(ProviderError):
            await provider.generate("Hi")


@pytest.mark.anyio
async def test_gemini_generate_unavailable_error():
    """
    raises ProviderUnavailableError when Gemini returns HTTP 503
    """

    api_error = errors.APIError(503, {"error": {"message": "Gemini Unavailable"}})

    sdk_client = Mock()
    sdk_client.models.generate_content = AsyncMock(side_effect=api_error)

    client_instance = Mock()
    client_instance.aio = sdk_client

    with patch("app.providers.gemini.provider.genai.Client") as mock_client:
        mock_client.return_value = client_instance

        provider = GeminiProvider(api_key="test-key", model="test-model")

        with pytest.raises(ProviderUnavailableError):
            await provider.generate("Hi")
