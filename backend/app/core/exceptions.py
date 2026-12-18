class AppError(Exception):
    """Base exception for application level errors"""

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


# Provider Errors
class ProviderError(AppError):
    pass


class ProviderUnavailableError(ProviderError):
    pass


class ProviderTimeoutError(ProviderError):
    pass


# Agent Errors
class AgentError(AppError):
    pass


class AgentExecutionError(AgentError):
    pass


# Authentication Errors
class AuthError(AppError):
    pass


class InvalidCredentialsError(AuthError):
    pass


class EmailAlreadyRegisteredError(AuthError):
    pass


class UserNotFoundError(AuthError):
    pass


# Device Errors
class DeviceError:
    pass


class InvalidDeviceCredentialsError(DeviceError):
    pass
