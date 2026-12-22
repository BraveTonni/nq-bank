import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.card.entity import Card
from app.domain.card.repository import CardRepository
from app.infrastructure.models.card import CardModel


class SqlAlchemyCardRepository(CardRepository):
    """Хранит карты в PostgreSQL (маска + токен, без полного PAN)."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, card: Card) -> None:
        self._session.add(CardModel.from_entity(card))

    async def list_by_account(self, account_id: uuid.UUID) -> list[Card]:
        models = await self._session.scalars(
            select(CardModel).where(CardModel.account_id == account_id).order_by(CardModel.created_at)
        )
        return [model.to_entity() for model in models]
