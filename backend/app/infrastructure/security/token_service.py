import uuid
from datetime import UTC, datetime, timedelta

import jwt

from app.domain.exceptions import InvalidCredentials


class JwtTokenService:
    """Выпускает и декодирует JWT (HS256, sub = client_id); просроченный токен - InvalidCredentials."""

    def __init__(self, secret_key: str, expire_minutes: int, algorithm: str = "HS256") -> None:
        self._secret_key = secret_key
        self._expire_minutes = expire_minutes
        self._algorithm = algorithm

    def issue(self, client_id: uuid.UUID) -> str:
        now = datetime.now(UTC)
        payload = {
            "sub": str(client_id),
            "iat": now,
            "exp": now + timedelta(minutes=self._expire_minutes),
        }

        return jwt.encode(payload, self._secret_key, algorithm=self._algorithm)

    def decode(self, token: str) -> uuid.UUID:
        try:
            payload = jwt.decode(token, self._secret_key, algorithms=[self._algorithm])
            return uuid.UUID(payload["sub"])
        except (jwt.PyJWTError, KeyError, ValueError) as error:
            raise InvalidCredentials from error
