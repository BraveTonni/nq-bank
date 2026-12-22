import uuid
from abc import ABC, abstractmethod

from app.domain.client.entity import Client


class ClientRepository(ABC):
    """Интерфейс хранения клиентов; реализация живёт в infrastructure."""

    @abstractmethod
    async def add(self, client: Client) -> None: ...

    @abstractmethod
    async def get_by_id(self, client_id: uuid.UUID) -> Client | None: ...

    @abstractmethod
    async def get_by_email(self, email: str) -> Client | None: ...
