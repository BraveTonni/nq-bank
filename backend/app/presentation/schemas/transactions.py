import uuid
from datetime import datetime

from pydantic import BaseModel, Field


class TransferRequest(BaseModel):
    """Тело запроса перевода: счёт-получатель, сумма в минорных единицах и ключ идемпотентности."""

    to_account_id: uuid.UUID
    amount_minor: int = Field(gt=0)
    idempotency_key: str = Field(min_length=8, max_length=64)
    description: str | None = Field(default=None, max_length=255)


class TransactionResponse(BaseModel):
    """Операция по счёту: тип, сумма в минорных единицах, контрагент и время."""

    id: uuid.UUID
    account_id: uuid.UUID
    type: str
    amount_minor: int
    currency: str
    counterparty_account_id: uuid.UUID | None
    description: str | None
    created_at: datetime
