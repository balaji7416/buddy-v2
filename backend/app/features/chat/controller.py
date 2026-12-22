from app.features.chat.schema import ChatRequest, ChatResponse


class ChatController:
    def __init__(self, provider_manager, agent, device_manager):
        self.provider_manager = provider_manager
        self.agent = agent
        self.device_manager = device_manager

    async def handle_chat(self, request: ChatRequest, user_id: str) -> ChatResponse:
        provider = self.provider_manager.get_active_provider()
        tool_definitions = self.device_manager.get_tool_definitions(user_id)

        response = await self.agent.run(
            message=request.text,
            provider=provider,
            user_id=user_id,
            tool_definitions=tool_definitions,
        )
        return ChatResponse(text=response)


# chat_controller = ChatController()
