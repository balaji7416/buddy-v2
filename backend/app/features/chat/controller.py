from app.features.chat.schema import ChatRequest, ChatResponse


class ChatController:
    def __init__(self, provider_manager, agent):
        self.provider_manager = provider_manager
        self.agent = agent

    async def handle_chat(self, request: ChatRequest) -> ChatResponse:
        provider = self.provider_manager.get_active_provider()
        response = await self.agent.run(request.text, provider)
        return ChatResponse(text=response)


# chat_controller = ChatController()
