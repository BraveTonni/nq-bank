from dataclasses import dataclass

from app.domain.exceptions import InvalidValueObject
from app.domain.shared.luhn import luhn_valid

DIGITS = 16


@dataclass(frozen=True, slots=True)
class CardNumber:
    """Полный номер карты (16 цифр, Луна); наружу отдаётся только маска или форматированный номер."""

    value: str

    def __post_init__(self) -> None:
        if len(self.value) != DIGITS or not self.value.isdigit():
            raise InvalidValueObject(f"Номер карты должен быть {DIGITS} цифр")

        if not luhn_valid(self.value):
            raise InvalidValueObject("Номер карты не проходит проверку Луна")

    @property
    def masked(self) -> str:
        return f"**** {self.value[-4:]}"

    @property
    def pretty(self) -> str:
        return " ".join(self.value[i : i + 4] for i in range(0, DIGITS, 4))
