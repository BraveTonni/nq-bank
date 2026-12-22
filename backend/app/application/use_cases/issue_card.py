import uuid
from datetime import UTC, datetime

from app.application.dto import CardDto, CardIssuedDto
from app.application.uow import UnitOfWork
from app.application.use_cases.account_access import require_own_account
from app.domain.card.entity import Card, CardStatus
from app.domain.exceptions import EntityNotFound
from app.domain.services.card_issuer import CardIssuer


class IssueCard:
    """Выпускает виртуальную карту к счёту клиента; полный номер и CVV возвращаются только здесь."""

    def __init__(self, uow: UnitOfWork, issuer: CardIssuer) -> None:
        self._uow = uow
        self._issuer = issuer

    async def execute(
        self, client_id: uuid.UUID, account_id: uuid.UUID, holder_name: str | None = None
    ) -> CardIssuedDto:
        account = await require_own_account(self._uow, client_id, account_id)
        client = await self._uow.clients.get_by_id(client_id)

        if client is None:
            raise EntityNotFound("Клиент не найден")

        draft = self._issuer.issue()
        card = Card(
            account_id=account.id,
            client_id=client_id,
            token=draft.token,
            masked_number=draft.number.masked,
            holder_name=(holder_name or client.full_name).strip().upper(),
            expiry_month=draft.expiry_month,
            expiry_year=draft.expiry_year,
            status=CardStatus.ACTIVE,
            created_at=datetime.now(UTC),
        )
        await self._uow.cards.add(card)
        await self._uow.commit()

        return CardIssuedDto(card=CardDto.from_entity(card), number=draft.number.pretty, cvv=draft.cvv)
