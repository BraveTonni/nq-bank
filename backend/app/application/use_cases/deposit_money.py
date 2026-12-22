import uuid
from datetime import UTC, datetime

from app.application.dto import AccountDto
from app.application.uow import UnitOfWork
from app.application.use_cases.account_access import require_own_account
from app.domain.shared.money import Money
from app.domain.transaction.entity import Transaction, TransactionType


class DepositMoney:
    """Пополняет счёт клиента и фиксирует операцию пополнения."""

    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow

    async def execute(self, client_id: uuid.UUID, account_id: uuid.UUID, amount_minor: int) -> AccountDto:
        account = await require_own_account(self._uow, client_id, account_id)
        amount = Money(amount_minor, account.currency)
        account.deposit(amount)
        await self._uow.accounts.update(account)
        transaction = Transaction(
            account_id=account.id,
            type=TransactionType.DEPOSIT,
            amount=amount,
            created_at=datetime.now(UTC),
        )
        await self._uow.transactions.add(transaction)
        await self._uow.commit()

        return AccountDto.from_entity(account)
