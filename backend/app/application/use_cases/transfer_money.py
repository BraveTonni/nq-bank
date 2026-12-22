import uuid
from datetime import UTC, datetime

from app.application.dto import TransactionDto
from app.application.uow import UnitOfWork
from app.application.use_cases.account_access import require_own_account
from app.domain.exceptions import CurrencyMismatch, SameAccountTransfer
from app.domain.shared.money import Money
from app.domain.transaction.entity import Transaction, TransactionType


class TransferMoney:
    """Переводит деньги между своими счетами одной валюты; идемпотентен по ключу перевода."""

    def __init__(self, uow: UnitOfWork) -> None:
        self._uow = uow

    async def execute(
        self,
        client_id: uuid.UUID,
        from_account_id: uuid.UUID,
        to_account_id: uuid.UUID,
        amount_minor: int,
        idempotency_key: str,
        description: str | None = None,
    ) -> TransactionDto:
        existing = await self._uow.transactions.get_by_idempotency_key(idempotency_key)

        if existing is not None:
            return TransactionDto.from_entity(existing)

        source = await require_own_account(self._uow, client_id, from_account_id)
        target = await require_own_account(self._uow, client_id, to_account_id)

        if source.id == target.id:
            raise SameAccountTransfer

        if source.currency.code != target.currency.code:
            raise CurrencyMismatch

        amount = Money(amount_minor, source.currency)
        source.withdraw(amount)
        target.deposit(amount)
        await self._uow.accounts.update(source)
        await self._uow.accounts.update(target)

        now = datetime.now(UTC)
        transfer_out = Transaction(
            account_id=source.id,
            type=TransactionType.TRANSFER_OUT,
            amount=amount,
            counterparty_account_id=target.id,
            description=description,
            idempotency_key=idempotency_key,
            created_at=now,
        )
        transfer_in = Transaction(
            account_id=target.id,
            type=TransactionType.TRANSFER_IN,
            amount=amount,
            counterparty_account_id=source.id,
            description=description,
            created_at=now,
        )
        await self._uow.transactions.add(transfer_out)
        await self._uow.transactions.add(transfer_in)
        await self._uow.commit()

        return TransactionDto.from_entity(transfer_out)
