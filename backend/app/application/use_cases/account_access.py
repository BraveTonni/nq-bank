import uuid

from app.application.uow import UnitOfWork
from app.domain.account.entity import Account
from app.domain.exceptions import EntityNotFound


async def require_own_account(uow: UnitOfWork, client_id: uuid.UUID, account_id: uuid.UUID) -> Account:
    if (account := await uow.accounts.get_by_id(account_id)) is None or account.client_id != client_id:
        raise EntityNotFound("Счёт не найден")

    return account
