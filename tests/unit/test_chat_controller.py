from unittest.mock import AsyncMock, Mock

import pytest

from app.api.schema.chat import ChatRequest, ChatResponse
from app.controllers.chat_controller import ChatController

"""
    Controller flow: 
    1. obtain active provider 
    2. execute the agent
    3. return the response 
"""


@pytest.mark.anyio
async def test_handle_chat_returns_response():

    # arrange
    provider = Mock()

    provider_manager = Mock()
    provider_manager.get_active_provider.return_value = provider

    agent = Mock()
    agent.run = AsyncMock(return_value="Hello")

    controller = ChatController(provider_manager, agent)
    request = ChatRequest(text="Hi")

    # act
    response = await controller.handle_chat(request)

    # assert

    # response matches
    assert response == ChatResponse(text="Hello")

    # get_active_provider called only once on provider manger
    provider_manager.get_active_provider.assert_called_once_with()

    # run is called on agent with tho=ese exact arguments once
    agent.run.assert_awaited_once_with("Hi", provider)
