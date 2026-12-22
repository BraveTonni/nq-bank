import uuid
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.application.interfaces import PasswordHasher, TokenIssuer
from app.domain.exceptions import InvalidCredentials
from app.infrastructure.config import Settings, get_settings
from app.infrastructure.security.password_hasher import Pbkdf2PasswordHasher
from app.infrastructure.security.token_service import JwtTokenService

_bearer = HTTPBearer(auto_error=False)


def get_hasher() -> PasswordHasher:
    return Pbkdf2PasswordHasher()


def get_tokens(settings: Annotated[Settings, Depends(get_settings)]) -> TokenIssuer:
    return JwtTokenService(settings.secret_key, settings.access_token_expire_minutes, settings.jwt_algorithm)


async def get_client_id(
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(_bearer)],
    tokens: Annotated[TokenIssuer, Depends(get_tokens)],
) -> uuid.UUID:
    if credentials is None:
        raise _unauthorized()

    try:
        return tokens.decode(credentials.credentials)
    except InvalidCredentials as error:
        raise _unauthorized() from error


def _unauthorized() -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Требуется авторизация",
        headers={"WWW-Authenticate": "Bearer"},
    )


hasher_dependency = Annotated[PasswordHasher, Depends(get_hasher)]
tokens_dependency = Annotated[TokenIssuer, Depends(get_tokens)]
client_id_dependency = Annotated[uuid.UUID, Depends(get_client_id)]
