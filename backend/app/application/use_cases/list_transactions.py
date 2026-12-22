import uuid

from app.application.dto import TransactionDto
from app.application.uow import UnitOfWork
from app.application.use_cases.account_access import require_own_account


class ListTransactions:
    """Возвращает историю операций по счёту клиента, свежие первыми."""

    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow

    async def execute(
        self, client_id: uuid.UUID, account_id: uuid.UUID, limit: int = 50
    ) -> list[TransactionDto]:
        await require_own_account(self._uow, client_id, account_id)
        transactions = await self._uow.transactions.list_by_account(account_id, limit)

        return [TransactionDto.from_entity(transaction) for transaction in transactions]
