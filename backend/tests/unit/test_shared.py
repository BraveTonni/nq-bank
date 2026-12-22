import pytest

from app.domain.exceptions import CurrencyMismatch, InsufficientFunds, InvalidValueObject
from app.domain.shared.currency import Currency
from app.domain.shared.luhn import luhn_check_digit, luhn_valid
from app.domain.shared.money import Money


def test_luhn_known_valid_numbers() -> None:
    assert luhn_valid("4242424242424242")
    assert luhn_valid("4539578763621486")
    assert not luhn_valid("4242424242424241")


def test_luhn_check_digit_completes_number() -> None:
    payload = "424242424242424"
    assert luhn_valid(payload + str(luhn_check_digit(payload)))


def test_money_arithmetic() -> None:
    rub = Currency("RUB")
    total = Money(1000, rub).add(Money(500, rub)).subtract(Money(200, rub))
    assert total.amount_minor == 1300


def test_money_rejects_negative() -> None:
    with pytest.raises(InvalidValueObject):
        Money(-1, Currency("RUB"))


def test_money_currency_mismatch() -> None:
    with pytest.raises(CurrencyMismatch):
        Money(100, Currency("RUB")).add(Money(100, Currency("USD")))


def test_money_insufficient_funds() -> None:
    with pytest.raises(InsufficientFunds):
        Money(100, Currency("RUB")).subtract(Money(200, Currency("RUB")))


def test_currency_normalizes_case_and_validates() -> None:
    assert Currency("rub") == Currency("RUB")

    with pytest.raises(InvalidValueObject):
        Currency("GBP")

    with pytest.raises(InvalidValueObject):
        Currency("R2B")
