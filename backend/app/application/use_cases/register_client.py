from app.application.dto import ClientDto
from app.application.interfaces import PasswordHasher
from app.application.uow import UnitOfWork
from app.domain.client.entity import Client
from app.domain.exceptions import ClientAlreadyExists


class RegisterClient:
    """Регистрирует клиента: проверяет уникальность email и сохраняет хеш пароля."""

    def __init__(self, uow: UnitOfWork, hasher: PasswordHasher) -> None:
        self._uow = uow
        self._hasher = hasher

    async def execute(self, email: str, password: str, full_name: str) -> ClientDto:
        normalized = email.strip().lower()

        if await self._uow.clients.get_by_email(normalized) is not None:
            raise ClientAlreadyExists

        client = Client(
            email=normalized, full_name=full_name.strip(), password_hash=self._hasher.hash(password)
        )
        await self._uow.clients.add(client)
        await self._uow.commit()

        return ClientDto.from_entity(client)
