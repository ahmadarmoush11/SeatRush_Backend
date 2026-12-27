from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse


class AppException(Exception):

    status_code = status.HTTP_400_BAD_REQUEST
    code = "bad_request"
    message = "Something is wrong with this request"


class NotFoundException(AppException):
    status_code = status.HTTP_404_NOT_FOUND
    code = "not_found"
    message = "Not found"


class ConflictException(AppException):
    status_code = status.HTTP_409_CONFLICT
    code = "conflict"
    message = "This conflicts with existing data"


async def handle_app_exception(request: Request, exc: AppException) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"code": exc.code, "detail": exc.message},
    )


async def handle_unexpected_exception(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"code": "internal_error", "detail": "Something went wrong on our side"},
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(AppException, handle_app_exception)
    app.add_exception_handler(Exception, handle_unexpected_exception)
