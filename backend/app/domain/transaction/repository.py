import uuid
from abc import ABC, abstractmethod

from app.domain.transaction.entity import Transaction


class TransactionRepository(ABC):
    """Интерфейс хранения операций; реализация живёт в infrastructure."""

    @abstractmethod
    async def add(self, transaction: Transaction) -> None: ...

    @abstractmethod
    async def get_by_idempotency_key(self, key: str) -> Transaction | None: ...

    @abstractmethod
    async def list_by_account(self, account_id: uuid.UUID, limit: int = 50) -> list[Transaction]: ...
