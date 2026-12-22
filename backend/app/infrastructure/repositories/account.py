import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.account.entity import Account
from app.domain.account.repository import AccountRepository
from app.domain.exceptions import EntityNotFound
from app.infrastructure.models.account import AccountModel


class SqlAlchemyAccountRepository(AccountRepository):
    """Хранит счета в PostgreSQL; update синхронизирует баланс и статус после мутаций агрегата."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, account: Account) -> None:
        self._session.add(AccountModel.from_entity(account))

    async def get_by_id(self, account_id: uuid.UUID) -> Account | None:
        model = await self._session.get(AccountModel, account_id)
        return model.to_entity() if model else None

    async def get_by_number(self, number: str) -> Account | None:
        model = await self._session.scalar(select(AccountModel).where(AccountModel.number == number))
        return model.to_entity() if model else None

    async def list_by_client(self, client_id: uuid.UUID) -> list[Account]:
        models = await self._session.scalars(
            select(AccountModel).where(AccountModel.client_id == client_id).order_by(AccountModel.created_at)
        )
        return [model.to_entity() for model in models]

    async def update(self, account: Account) -> None:
        model = await self._session.get(AccountModel, account.id)

        if model is None:
            raise EntityNotFound("Счёт не найден")

        model.sync_from_entity(account)
