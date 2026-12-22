"""Обработчики ошибок: чистые функции, регистрируются в FastAPI без декораторов."""

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.domain.exceptions import DomainError
from app.presentation.errors.mapping import error_payload, status_for, validation_payload


async def handle_domain_error(request: Request, error: DomainError) -> JSONResponse:
    return JSONResponse(status_code=status_for(error), content=error_payload(error))


async def handle_validation_error(request: Request, error: RequestValidationError) -> JSONResponse:
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content=validation_payload(error.errors()),
    )


def register_error_handlers(app: FastAPI) -> None:
    # starlette типизирует обработчик шире (Exception), FastAPI вызывает с точным классом по ключу регистрации
    app.add_exception_handler(DomainError, handle_domain_error)  # type: ignore[arg-type]
    app.add_exception_handler(RequestValidationError, handle_validation_error)  # type: ignore[arg-type]
