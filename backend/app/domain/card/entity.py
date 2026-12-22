import uuid
from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum


class CardStatus(StrEnum):
    """Жизненный цикл карты: только ACTIVE допускает операции."""

    ACTIVE = "active"
    BLOCKED = "blocked"


@dataclass
class Card:
    """Виртуальная карта счёта: хранит только маску PAN, токен и срок действия - без полного номера и CVV."""

    account_id: uuid.UUID
    client_id: uuid.UUID
    token: str
    masked_number: str
    holder_name: str
    expiry_month: int
    expiry_year: int
    status: CardStatus = CardStatus.ACTIVE
    id: uuid.UUID = field(default_factory=uuid.uuid4)
    created_at: datetime | None = None
