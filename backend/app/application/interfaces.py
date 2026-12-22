import uuid
from typing import Protocol


class PasswordHasher(Protocol):
    """Хеширует и проверяет пароли; конкретный алгоритм выбирается в infrastructure."""

    def hash(self, password: str) -> str: ...

    def verify(self, password: str, password_hash: str) -> bool: ...


class TokenIssuer(Protocol):
    """Выпускает и декодирует токены доступа клиента; формат токена - деталь infrastructure."""

    def issue(self, client_id: uuid.UUID) -> str: ...

    def decode(self, token: str) -> uuid.UUID: ...
