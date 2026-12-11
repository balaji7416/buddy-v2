from app.core.exceptions import (
    AgentError,
    ProviderError,
    ProviderTimeoutError,
    ProviderUnavailableError,
)

ERROR_MAP = {
    ProviderUnavailableError: (
        503,
        "PROVIDER_UNAVAILABLE",
        "AI provider is temporarily unavailable.",
    ),
    ProviderTimeoutError: (
        504,
        "PROVIDER_TIMEOUT",
        "AI provider request timed out.",
    ),
    ProviderError: (
        502,
        "PROVIDER_ERROR",
        "An error occurred while communicating with the AI provider.",
    ),
    AgentError: (
        502,
        "AGENT_ERROR",
        "An erorr occured while agent performing it's task",
    ),
}
