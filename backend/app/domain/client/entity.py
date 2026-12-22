import uuid
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Client:
    """Клиент банка - агрегат: email (нормализуется к нижнему регистру) и хеш пароля."""

    email: str
    full_name: str
    password_hash: str
    id: uuid.UUID = field(default_factory=uuid.uuid4)
    created_at: datetime | None = None

    def __post_init__(self) -> None:
        self.email = self.email.strip().lower()
