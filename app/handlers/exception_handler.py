import logging

from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.error_map import ERROR_MAP
from app.core.exceptions import AppError

logger = logging.getLogger(__name__)


async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:

    error_config = None
    for error_class, config in ERROR_MAP.items():
        if isinstance(exc, error_class):
            error_config = config
            break

    if error_config is None:
        logger.error(
            "Unhandled application error",
            exc_info=(type(exc), exc, exc.__traceback__),
        )
        return JSONResponse(
            status_code=500,
            content={
                "code": "INTERNAL_ERROR",
                "message": "an unexpected error occurred.",
            },
        )

    status_code, code, message = error_config

    original_error = exc.__cause__

    if original_error:
        logger.error(
            "%s | Cause: %s | Type:  %s",
            code,
            original_error,
            type(original_error).__name__,
            # vars(original_error),
        )
    else:
        logger.error("%s: %s", code, exc)

    return JSONResponse(
        status_code=status_code,
        content={
            "code": code,
            "message": message,
        },
    )


async def unexpected_error_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:

    logger.error(
        "Unexpected server error",
        exc_info=(type(exc), exc, exc.__traceback__),
    )

    return JSONResponse(
        status_code=500,
        content={"code": "INTERNAL_ERROR", "message": "an unexpected error occurred."},
    )
