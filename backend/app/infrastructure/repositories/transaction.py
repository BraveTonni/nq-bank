import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.transaction.entity import Transaction
from app.domain.transaction.repository import TransactionRepository
from app.infrastructure.models.transaction import TransactionModel


class SqlAlchemyTransactionRepository(TransactionRepository):
    """Хранит операции в PostgreSQL; поиск по idempotency_key обеспечивает идемпотентность переводов."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, transaction: Transaction) -> None:
        self._session.add(TransactionModel.from_entity(transaction))

    async def get_by_idempotency_key(self, key: str) -> Transaction | None:
        model = await self._session.scalar(
            select(TransactionModel).where(TransactionModel.idempotency_key == key)
        )
        return model.to_entity() if model else None

    async def list_by_account(self, account_id: uuid.UUID, limit: int = 50) -> list[Transaction]:
        models = await self._session.scalars(
            select(TransactionModel)
            .where(TransactionModel.account_id == account_id)
            .order_by(TransactionModel.created_at.desc())
            .limit(limit)
        )
        return [model.to_entity() for model in models]
