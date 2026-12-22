import uuid
from abc import ABC, abstractmethod

from app.domain.card.entity import Card


class CardRepository(ABC):
    """Интерфейс хранения карт; реализация живёт в infrastructure."""

    @abstractmethod
    async def add(self, card: Card) -> None: ...

    @abstractmethod
    async def list_by_account(self, account_id: uuid.UUID) -> list[Card]: ...
