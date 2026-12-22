from collections.abc import Sequence
from typing import Any

from fastapi import status

from app.domain.exceptions import (
    AccountNotActive,
    CardNotActive,
    ClientAlreadyExists,
    CurrencyMismatch,
    DomainError,
    EntityNotFound,
    InsufficientFunds,
    InvalidCredentials,
    InvalidValueObject,
    SameAccountTransfer,
)

_STATUS_BY_ERROR: tuple[tuple[type[DomainError], int], ...] = (
    (EntityNotFound, status.HTTP_404_NOT_FOUND),
    (ClientAlreadyExists, status.HTTP_409_CONFLICT),
    (InvalidCredentials, status.HTTP_401_UNAUTHORIZED),
    (InsufficientFunds, status.HTTP_402_PAYMENT_REQUIRED),
    (AccountNotActive, status.HTTP_409_CONFLICT),
    (CardNotActive, status.HTTP_409_CONFLICT),
    (CurrencyMismatch, status.HTTP_422_UNPROCESSABLE_CONTENT),
    (SameAccountTransfer, status.HTTP_422_UNPROCESSABLE_CONTENT),
    (InvalidValueObject, status.HTTP_422_UNPROCESSABLE_CONTENT),
)


def status_for(error: DomainError) -> int:
    for error_type, error_status in _STATUS_BY_ERROR:
        if isinstance(error, error_type):
            return error_status

    return status.HTTP_400_BAD_REQUEST


def error_payload(error: DomainError) -> dict[str, object]:
    return {"code": error.code, "message": error.message, "details": {}}


def validation_payload(errors: Sequence[dict[str, Any]]) -> dict[str, object]:
    details = [{"loc": ".".join(str(part) for part in item["loc"]), "msg": item["msg"]} for item in errors]
    return {
        "code": "validation_error",
        "message": "Ошибка валидации запроса",
        "details": details,
    }
