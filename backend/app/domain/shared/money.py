from dataclasses import dataclass

from app.domain.exceptions import CurrencyMismatch, InsufficientFunds, InvalidValueObject
from app.domain.shared.currency import Currency


@dataclass(frozen=True, slots=True)
class Money:
    """Деньги в минорных единицах (копейки) с валютой; арифметика проверяет валюту и остаток."""

    amount_minor: int
    currency: Currency

    def __post_init__(self) -> None:
        if self.amount_minor < 0:
            raise InvalidValueObject("Сумма не может быть отрицательной")

    def add(self, other: "Money") -> "Money":
        self._ensure_same_currency(other)
        return Money(self.amount_minor + other.amount_minor, self.currency)

    def subtract(self, other: "Money") -> "Money":
        self._ensure_same_currency(other)

        if self.amount_minor < other.amount_minor:
            raise InsufficientFunds

        return Money(self.amount_minor - other.amount_minor, self.currency)

    def is_zero(self) -> bool:
        return self.amount_minor == 0

    def _ensure_same_currency(self, other: "Money") -> None:
        if self.currency.code != other.currency.code:
            raise CurrencyMismatch
