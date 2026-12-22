import secrets
import string
from dataclasses import dataclass

from app.domain.exceptions import InvalidValueObject
from app.domain.shared.luhn import luhn_check_digit, luhn_valid

DIGITS = 16
PREFIX = "40817"


@dataclass(frozen=True, slots=True)
class AccountNumber:
    """Номер счёта: 16 цифр с контрольным разрядом Луна, валидируется при создании."""

    value: str

    def __post_init__(self) -> None:
        if len(self.value) != DIGITS or not self.value.isdigit():
            raise InvalidValueObject(f"Номер счёта должен быть {DIGITS} цифр")

        if not luhn_valid(self.value):
            raise InvalidValueObject("Номер счёта не проходит проверку Луна")


def generate_account_number() -> AccountNumber:
    payload = PREFIX + "".join(secrets.choice(string.digits) for _ in range(10))
    return AccountNumber(payload + str(luhn_check_digit(payload)))
