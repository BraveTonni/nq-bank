import uuid
from abc import ABC, abstractmethod

from app.domain.account.entity import Account


class AccountRepository(ABC):
    """Интерфейс хранения счетов; реализация живёт в infrastructure."""

    @abstractmethod
    async def add(self, account: Account) -> None: ...

    @abstractmethod
    async def get_by_id(self, account_id: uuid.UUID) -> Account | None: ...

    @abstractmethod
    async def get_by_number(self, number: str) -> Account | None: ...

    @abstractmethod
    async def list_by_client(self, client_id: uuid.UUID) -> list[Account]: ...

    @abstractmethod
    async def update(self, account: Account) -> None: ...
