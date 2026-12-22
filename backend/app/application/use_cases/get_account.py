import uuid

from app.application.dto import AccountDto
from app.application.uow import UnitOfWork
from app.application.use_cases.account_access import require_own_account


class GetAccount:
    """Возвращает один счёт клиента либо EntityNotFound для чужого или несуществующего."""

    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow

    async def execute(self, client_id: uuid.UUID, account_id: uuid.UUID) -> AccountDto:
        account = await require_own_account(self._uow, client_id, account_id)
        return AccountDto.from_entity(account)
