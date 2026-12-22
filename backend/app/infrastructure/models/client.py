import uuid
from datetime import datetime

from sqlalchemy import DateTime, String, UniqueConstraint, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column

from app.domain.client.entity import Client
from app.infrastructure.models.base import Base


class ClientModel(Base):
    """Таблица clients: уникальный email; конвертируется в доменный Client через from_entity/to_entity."""

    __tablename__ = "clients"
    __table_args__ = (UniqueConstraint("email", name="uq_clients_email"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True)
    email: Mapped[str] = mapped_column(String(255))
    full_name: Mapped[str] = mapped_column(String(255))
    password_hash: Mapped[str] = mapped_column(String(512))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    @classmethod
    def from_entity(cls, client: Client) -> "ClientModel":
        return cls(
            id=client.id,
            email=client.email,
            full_name=client.full_name,
            password_hash=client.password_hash,
            created_at=client.created_at,
        )

    def to_entity(self) -> Client:
        return Client(
            id=self.id,
            email=self.email,
            full_name=self.full_name,
            password_hash=self.password_hash,
            created_at=self.created_at,
        )
