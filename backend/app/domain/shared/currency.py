from dataclasses import dataclass

from app.domain.exceptions import InvalidValueObject

SUPPORTED_CURRENCIES = ("RUB", "USD", "EUR")


@dataclass(frozen=True, slots=True)
class Currency:
    """Валюта счёта или суммы: код ISO 4217, нормализуется к верхнему регистру."""

    code: str

    def __post_init__(self) -> None:
        code = self.code.upper()

        if len(code) != 3 or not code.isalpha():
            raise InvalidValueObject(f"Некорректный код валюты: {self.code!r}")

        object.__setattr__(self, "code", code)

        if code not in SUPPORTED_CURRENCIES:
            raise InvalidValueObject(f"Валюта {code} не поддерживается")
