import uuid

from app.application.dto import AccountDto
from app.application.uow import UnitOfWork
from app.domain.account.entity import Account
from app.domain.account.number import AccountNumber
from app.domain.exceptions import EntityNotFound, InvalidValueObject
from app.domain.services.account_number_generator import AccountNumberGenerator
from app.domain.shared.currency import Currency
from app.domain.shared.money import Money


class OpenAccount:
    """Открывает активный счёт в заданной валюте с нулевым балансом и уникальным номером."""

    def __init__(self, uow: UnitOfWork, numbers: AccountNumberGenerator) -> None:
        self._uow = uow
        self._numbers = numbers

    async def execute(self, client_id: uuid.UUID, currency_code: str) -> AccountDto:
        if await self._uow.clients.get_by_id(client_id) is None:
            raise EntityNotFound("Клиент не найден")

        currency = Currency(currency_code)
        account = Account(
            client_id=client_id,
            number=await self._generate_unique_number(),
            currency=currency,
            balance=Money(0, currency),
        )
        await self._uow.accounts.add(account)
        await self._uow.commit()

        return AccountDto.from_entity(account)

    async def _generate_unique_number(self) -> AccountNumber:
        for _ in range(5):
            number = self._numbers.generate()

            if await self._uow.accounts.get_by_number(number.value) is None:
                return number

        raise InvalidValueObject("Не удалось сгенерировать уникальный номер счёта")
