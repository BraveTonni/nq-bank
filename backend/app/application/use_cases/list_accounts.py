import uuid

from app.application.dto import AccountDto
from app.application.uow import UnitOfWork


class ListAccounts:
    """Возвращает все счета текущего клиента."""

    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow

    async def execute(self, client_id: uuid.UUID) -> list[AccountDto]:
        accounts = await self._uow.accounts.list_by_client(client_id)
        return [AccountDto.from_entity(account) for account in accounts]
