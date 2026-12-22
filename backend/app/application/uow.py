from abc import ABC, abstractmethod

from app.domain.account.repository import AccountRepository
from app.domain.card.repository import CardRepository
from app.domain.client.repository import ClientRepository
from app.domain.transaction.repository import TransactionRepository


class UnitOfWork(ABC):
    """Граница одной бизнес-транзакции: даёт репозитории и фиксирует/откатывает изменения."""

    clients: ClientRepository
    accounts: AccountRepository
    cards: CardRepository
    transactions: TransactionRepository

    @abstractmethod
    async def commit(self) -> None: ...

    @abstractmethod
    async def rollback(self) -> None: ...
