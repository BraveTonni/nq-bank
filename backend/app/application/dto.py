import uuid
from dataclasses import dataclass
from datetime import datetime

from app.domain.account.entity import Account
from app.domain.card.entity import Card
from app.domain.client.entity import Client
from app.domain.transaction.entity import Transaction


@dataclass(frozen=True, slots=True)
class ClientDto:
    """Данные клиента для transfer между слоями и HTTP-ответов."""

    id: uuid.UUID
    email: str
    full_name: str

    @classmethod
    def from_entity(cls, client: Client) -> "ClientDto":
        return cls(id=client.id, email=client.email, full_name=client.full_name)


@dataclass(frozen=True, slots=True)
class TokenDto:
    """Ответ аутентификации: токен доступа и его тип."""

    access_token: str
    token_type: str = "bearer"


@dataclass(frozen=True, slots=True)
class AccountDto:
    """Счёт в примитивных типах: статус и валюта уже приведены к строкам."""

    id: uuid.UUID
    number: str
    currency: str
    balance_minor: int
    status: str

    @classmethod
    def from_entity(cls, account: Account) -> "AccountDto":
        return cls(
            id=account.id,
            number=account.number.value,
            currency=account.currency.code,
            balance_minor=account.balance.amount_minor,
            status=account.status.value,
        )


@dataclass(frozen=True, slots=True)
class CardDto:
    """Карта без чувствительных данных: только маска, срок действия и токен."""

    id: uuid.UUID
    account_id: uuid.UUID
    masked_number: str
    holder_name: str
    expiry_month: int
    expiry_year: int
    status: str
    token: str

    @classmethod
    def from_entity(cls, card: Card) -> "CardDto":
        return cls(
            id=card.id,
            account_id=card.account_id,
            masked_number=card.masked_number,
            holder_name=card.holder_name,
            expiry_month=card.expiry_month,
            expiry_year=card.expiry_year,
            status=card.status.value,
            token=card.token,
        )


@dataclass(frozen=True, slots=True)
class CardIssuedDto:
    """Ответ на выпуск карты: сохранённая карта плюс полный номер и CVV, показываемые один раз."""

    card: CardDto
    number: str
    cvv: str


@dataclass(frozen=True, slots=True)
class TransactionDto:
    """Операция по счёту в примитивных типах для HTTP-ответов."""

    id: uuid.UUID
    account_id: uuid.UUID
    type: str
    amount_minor: int
    currency: str
    counterparty_account_id: uuid.UUID | None
    description: str | None
    created_at: datetime

    @classmethod
    def from_entity(cls, transaction: Transaction) -> "TransactionDto":
        return cls(
            id=transaction.id,
            account_id=transaction.account_id,
            type=transaction.type.value,
            amount_minor=transaction.amount.amount_minor,
            currency=transaction.amount.currency.code,
            counterparty_account_id=transaction.counterparty_account_id,
            description=transaction.description,
            created_at=transaction.created_at,  # type: ignore[arg-type]  # use case всегда проставляет created_at
        )
