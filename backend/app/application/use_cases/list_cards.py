import uuid

from app.application.dto import CardDto
from app.application.uow import UnitOfWork
from app.application.use_cases.account_access import require_own_account


class ListCards:
    """Возвращает карты счёта клиента в маскированном виде."""

    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow

    async def execute(self, client_id: uuid.UUID, account_id: uuid.UUID) -> list[CardDto]:
        await require_own_account(self._uow, client_id, account_id)
        cards = await self._uow.cards.list_by_account(account_id)

        return [CardDto.from_entity(card) for card in cards]
