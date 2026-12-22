import uuid
from datetime import datetime

from sqlalchemy import (
    DateTime,
    Enum,
    ForeignKey,
    Index,
    SmallInteger,
    String,
    UniqueConstraint,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.domain.card.entity import Card, CardStatus
from app.infrastructure.models.base import Base, enum_values


class CardModel(Base):
    """Таблица cards: маска PAN и токен вместо полного номера - чувствительные данные не хранятся."""

    __tablename__ = "cards"
    __table_args__ = (
        UniqueConstraint("token", name="uq_cards_token"),
        Index("ix_cards_account_id", "account_id"),
        Index("ix_cards_client_id", "client_id"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True)
    account_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("accounts.id", name="fk_cards_account_id", ondelete="CASCADE")
    )
    client_id: Mapped[uuid.UUID] = mapped_column(
        Uuid, ForeignKey("clients.id", name="fk_cards_client_id", ondelete="CASCADE")
    )
    token: Mapped[str] = mapped_column(String(64))
    masked_number: Mapped[str] = mapped_column(String(19))
    holder_name: Mapped[str] = mapped_column(String(128))
    expiry_month: Mapped[int] = mapped_column(SmallInteger)
    expiry_year: Mapped[int] = mapped_column(SmallInteger)
    status: Mapped[CardStatus] = mapped_column(
        Enum(CardStatus, name="card_status", values_callable=enum_values)
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    @classmethod
    def from_entity(cls, card: Card) -> "CardModel":
        return cls(
            id=card.id,
            account_id=card.account_id,
            client_id=card.client_id,
            token=card.token,
            masked_number=card.masked_number,
            holder_name=card.holder_name,
            expiry_month=card.expiry_month,
            expiry_year=card.expiry_year,
            status=card.status,
            created_at=card.created_at,
        )

    def to_entity(self) -> Card:
        return Card(
            id=self.id,
            account_id=self.account_id,
            client_id=self.client_id,
            token=self.token,
            masked_number=self.masked_number,
            holder_name=self.holder_name,
            expiry_month=self.expiry_month,
            expiry_year=self.expiry_year,
            status=CardStatus(self.status.value),
            created_at=self.created_at,
        )
