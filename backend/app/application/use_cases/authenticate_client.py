from app.application.dto import TokenDto
from app.application.interfaces import PasswordHasher, TokenIssuer
from app.application.uow import UnitOfWork
from app.domain.exceptions import InvalidCredentials


class AuthenticateClient:
    """Аутентифицирует клиента по email и паролю, выпуская токен доступа."""

    def __init__(self, uow: UnitOfWork, hasher: PasswordHasher, tokens: TokenIssuer) -> None:
        self._uow = uow
        self._hasher = hasher
        self._tokens = tokens

    async def execute(self, email: str, password: str) -> TokenDto:
        client = await self._uow.clients.get_by_email(email.strip().lower())

        if client is None or not self._hasher.verify(password, client.password_hash):
            raise InvalidCredentials

        return TokenDto(access_token=self._tokens.issue(client.id), token_type="bearer")
