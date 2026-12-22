import uuid
from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum

from app.domain.shared.money import Money


class TransactionType(StrEnum):
    """Тип операции по счёту: пополнение, списание или сторона перевода."""

    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"
    TRANSFER_IN = "transfer_in"
    TRANSFER_OUT = "transfer_out"


@dataclass
class Transaction:
    """Неизменяемая запись об операции: сумма, контрагент и ключ идемпотентности для переводов."""

    account_id: uuid.UUID
    type: TransactionType
    amount: Money
    counterparty_account_id: uuid.UUID | None = None
    description: str | None = None
    idempotency_key: str | None = None
    id: uuid.UUID = field(default_factory=uuid.uuid4)
    created_at: datetime | None = None
