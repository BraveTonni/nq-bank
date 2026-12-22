import uuid
from datetime import datetime

from sqlalchemy import (
    BigInteger,
    DateTime,
    Enum,
    ForeignKey,
    Index,
    String,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.domain.shared.currency import Currency
from app.domain.shared.money import Money
from app.domain.transaction.entity import Transaction, TransactionType
from app.infrastructure.models.base import Base, enum_values


class TransactionModel(Base):
    """Таблица transactions: история операций; idempotency_key уникален для идемпотентности переводов."""

    __tablename__ = "transactions"
    __table_args__ = (
        UniqueConstraint("idempotency_key", name="uq_transactions_idempotency_key"),
        Index("ix_transactions_account_id", "account_id"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True)
    account_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("accounts.id", name="fk_transactions_account_id", ondelete="CASCADE")
    )
    type: Mapped[TransactionType] = mapped_column(
        Enum(TransactionType, name="transaction_type", values_callable=enum_values)
    )
    amount_minor: Mapped[int] = mapped_column(BigInteger)
    currency: Mapped[str] = mapped_column(String(3))
    counterparty_account_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid, ForeignKey("accounts.id", name="fk_transactions_counterparty_account_id", ondelete="SET NULL")
    )
    description: Mapped[str | None] = mapped_column(String(255))
    idempotency_key: Mapped[str | None] = mapped_column(String(64))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    @classmethod
    def from_entity(cls, transaction: Transaction) -> "TransactionModel":
        return cls(
            id=transaction.id,
            account_id=transaction.account_id,
            type=transaction.type,
            amount_minor=transaction.amount.amount_minor,
            currency=transaction.amount.currency.code,
            counterparty_account_id=transaction.counterparty_account_id,
            description=transaction.description,
            idempotency_key=transaction.idempotency_key,
            created_at=transaction.created_at,
        )

    def to_entity(self) -> Transaction:
        return Transaction(
            id=self.id,
            account_id=self.account_id,
            type=TransactionType(self.type.value),
            amount=Money(self.amount_minor, Currency(self.currency)),
            counterparty_account_id=self.counterparty_account_id,
            description=self.description,
            idempotency_key=self.idempotency_key,
            created_at=self.created_at,
        )
