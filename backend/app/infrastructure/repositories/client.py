import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.client.entity import Client
from app.domain.client.repository import ClientRepository
from app.infrastructure.models.client import ClientModel


class SqlAlchemyClientRepository(ClientRepository):
    """Хранит клиентов в PostgreSQL через AsyncSession."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def add(self, client: Client) -> None:
        self._session.add(ClientModel.from_entity(client))

    async def get_by_id(self, client_id: uuid.UUID) -> Client | None:
        model = await self._session.get(ClientModel, client_id)
        return model.to_entity() if model else None

    async def get_by_email(self, email: str) -> Client | None:
        model = await self._session.scalar(select(ClientModel).where(ClientModel.email == email.lower()))
        return model.to_entity() if model else None
