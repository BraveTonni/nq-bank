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

from app.domain.account.entity import Account, AccountStatus
from app.domain.account.number import AccountNumber
from app.domain.shared.currency import Currency
from app.domain.shared.money import Money
from app.infrastructure.models.base import Base, enum_values


class AccountModel(Base):
    """Таблица accounts: уникальный номер и индекс по клиенту; деньги - balance_minor (BIGINT)."""

    __tablename__ = "accounts"
    __table_args__ = (
        UniqueConstraint("number", name="uq_accounts_number"),
        Index("ix_accounts_client_id", "client_id"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True)
    client_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("clients.id", name="fk_accounts_client_id", ondelete="CASCADE")
    )
    number: Mapped[str] = mapped_column(String(16))
    currency: Mapped[str] = mapped_column(String(3))
    balance_minor: Mapped[int] = mapped_column(BigInteger)
    status: Mapped[AccountStatus] = mapped_column(
        Enum(AccountStatus, name="account_status", values_callable=enum_values)
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    @classmethod
    def from_entity(cls, account: Account) -> "AccountModel":
        return cls(
            id=account.id,
            client_id=account.client_id,
            number=account.number.value,
            currency=account.currency.code,
            balance_minor=account.balance.amount_minor,
            status=account.status,
            created_at=account.created_at,
        )

    def sync_from_entity(self, account: Account) -> None:
        self.balance_minor = account.balance.amount_minor
        self.status = account.status

    def to_entity(self) -> Account:
        currency = Currency(self.currency)
        return Account(
            id=self.id,
            client_id=self.client_id,
            number=AccountNumber(self.number),
            currency=currency,
            balance=Money(self.balance_minor, currency),
            status=AccountStatus(self.status.value),
            created_at=self.created_at,
            updated_at=self.updated_at,
        )
