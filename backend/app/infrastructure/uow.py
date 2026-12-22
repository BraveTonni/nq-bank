from sqlalchemy.ext.asyncio import AsyncSession

from app.application.uow import UnitOfWork
from app.infrastructure.repositories.account import SqlAlchemyAccountRepository
from app.infrastructure.repositories.card import SqlAlchemyCardRepository
from app.infrastructure.repositories.client import SqlAlchemyClientRepository
from app.infrastructure.repositories.transaction import SqlAlchemyTransactionRepository


class SqlAlchemyUnitOfWork(UnitOfWork):
    """UnitOfWork на AsyncSession: репозитории разделяют сессию, commit/rollback управляют транзакцией."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session
        self.clients = SqlAlchemyClientRepository(session)
        self.accounts = SqlAlchemyAccountRepository(session)
        self.cards = SqlAlchemyCardRepository(session)
        self.transactions = SqlAlchemyTransactionRepository(session)

    async def commit(self) -> None:
        await self._session.commit()

    async def rollback(self) -> None:
        await self._session.rollback()
