import uuid

import pytest

from app.domain.account.entity import Account, AccountStatus
from app.domain.account.number import generate_account_number
from app.domain.exceptions import AccountNotActive, CurrencyMismatch, InsufficientFunds
from app.domain.shared.currency import Currency
from app.domain.shared.luhn import luhn_valid
from app.domain.shared.money import Money


def make_account() -> Account:
    rub = Currency("RUB")
    return Account(
        client_id=uuid.uuid4(),
        number=generate_account_number(),
        currency=rub,
        balance=Money(100_000, rub),
    )


def test_generated_account_number_is_valid() -> None:
    number = generate_account_number()
    assert len(number.value) == 16
    assert number.value.startswith("40817")
    assert luhn_valid(number.value)


def test_generated_account_number_is_unique_enough() -> None:
    numbers = {generate_account_number().value for _ in range(50)}
    assert len(numbers) == 50


def test_deposit_and_withdraw() -> None:
    account = make_account()
    account.deposit(Money(50_000, account.currency))
    account.withdraw(Money(20_000, account.currency))
    assert account.balance.amount_minor == 130_000


def test_withdraw_insufficient_funds() -> None:
    account = make_account()

    with pytest.raises(InsufficientFunds):
        account.withdraw(Money(10_000_000, account.currency))


def test_operations_on_closed_account_rejected() -> None:
    account = make_account()
    account.withdraw(Money(100_000, account.currency))
    account.close()
    assert account.status is AccountStatus.CLOSED

    with pytest.raises(AccountNotActive):
        account.deposit(Money(1, account.currency))


def test_close_with_balance_rejected() -> None:
    account = make_account()

    with pytest.raises(AccountNotActive):
        account.close()


def test_wrong_currency_operation_rejected() -> None:
    account = make_account()

    with pytest.raises(CurrencyMismatch):
        account.deposit(Money(100, Currency("USD")))
