import uuid

from pydantic import BaseModel, Field


class OpenAccountRequest(BaseModel):
    """Тело запроса открытия счёта: код валюты ISO 4217."""

    currency: str = Field(pattern=r"^[A-Z]{3}$")


class DepositRequest(BaseModel):
    """Тело запроса пополнения: сумма в минорных единицах."""

    amount_minor: int = Field(gt=0)


class AccountResponse(BaseModel):
    """Счёт в HTTP-ответе: номер, валюта, баланс в минорных единицах и статус."""

    id: uuid.UUID
    number: str
    currency: str
    balance_minor: int
    status: str
