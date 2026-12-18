from app.core.exceptions import (
    AgentError,
    AuthError,
    EmailAlreadyRegisteredError,
    InvalidCredentialsError,
    ProviderError,
    ProviderTimeoutError,
    ProviderUnavailableError,
    UserNotFoundError,
    InvalidDeviceCredentialsError,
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
    InvalidCredentialsError: (
        401,
        "INVALID_CREDENTIALS",
        "Invalid email or password.",
    ),
    EmailAlreadyRegisteredError: (
        409,
        "EMAIL_ALREADY_REGISTERED",
        "An account with this email already exists.",
    ),
    UserNotFoundError: (
        404,
        "USER_NOT_FOUND",
        "there's no user registered with provided credentials.",
    ),
    InvalidDeviceCredentialsError: (
        401,
        "INVALID_DEVICE_CREDENTIALS",
        "Invalid device credentials.",
    ),
}
