from app.providers.base import LLMProvider


class ProviderManager:
    def __init__(self, default_provider: LLMProvider):
        self.active_provider = default_provider

    def get_active_provider(self) -> LLMProvider:
        return self.active_provider

    def set_active_provider(self, provider: LLMProvider, model):
        self.active_provider = provider
