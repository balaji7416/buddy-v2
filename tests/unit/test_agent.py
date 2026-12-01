from unittest.mock import AsyncMock, Mock

import pytest

from app.agent.agent import Agent


@pytest.mark.anyio
async def test_agent_run_response():
    # arrange
    provider = Mock()
    provider.generate = AsyncMock(return_value="Hello")
    agent = Agent()

    # act
    response = await agent.run("Hi", provider)

    # assert
    assert response == "Hello"
    provider.generate.assert_awaited_once_with("Hi")
