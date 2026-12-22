import uuid
from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum

from app.domain.account.number import AccountNumber
from app.domain.exceptions import AccountNotActive, CurrencyMismatch
from app.domain.shared.currency import Currency
from app.domain.shared.money import Money


class AccountStatus(StrEnum):
    """Жизненный цикл счёта: только ACTIVE допускает операции."""

    ACTIVE = "active"
    BLOCKED = "blocked"
    CLOSED = "closed"


@dataclass
class Account:
    """Счёт клиента - агрегат: баланс меняется только через deposit/withdraw с проверкой инвариантов."""

    client_id: uuid.UUID
    number: AccountNumber
    currency: Currency
    balance: Money
    status: AccountStatus = AccountStatus.ACTIVE
    id: uuid.UUID = field(default_factory=uuid.uuid4)
    created_at: datetime | None = None
    updated_at: datetime | None = None

    def deposit(self, amount: Money) -> None:
        self._ensure_active()
        self._ensure_same_currency(amount)
        self.balance = self.balance.add(amount)

    def withdraw(self, amount: Money) -> None:
        self._ensure_active()
        self._ensure_same_currency(amount)
        self.balance = self.balance.subtract(amount)

    def block(self) -> None:
        self.status = AccountStatus.BLOCKED

    def close(self) -> None:
        if not self.balance.is_zero():
            raise AccountNotActive("Закрыть можно только счёт с нулевым балансом")

        self.status = AccountStatus.CLOSED

    def _ensure_active(self) -> None:
        if self.status is not AccountStatus.ACTIVE:
            raise AccountNotActive

    def _ensure_same_currency(self, amount: Money) -> None:
        if amount.currency.code != self.currency.code:
            raise CurrencyMismatch
