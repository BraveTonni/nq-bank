import secrets
import string
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime

from app.domain.card.number import CardNumber
from app.domain.shared.luhn import luhn_check_digit

CARD_BIN = "4276"
EXPIRY_YEARS = 3


@dataclass(frozen=True, slots=True)
class CardDraft:
    """Результат выпуска карты: полный номер и CVV существуют только здесь и нигде не сохраняются."""

    number: CardNumber
    cvv: str
    expiry_month: int
    expiry_year: int
    token: str


class CardIssuer:
    """Генерирует данные новой карты: PAN по алгоритму Луна, CVV, срок действия и токен."""

    def issue(self) -> CardDraft:
        payload = CARD_BIN + "".join(secrets.choice(string.digits) for _ in range(11))
        number = CardNumber(payload + str(luhn_check_digit(payload)))
        now = datetime.now(UTC)

        return CardDraft(
            number=number,
            cvv=f"{secrets.randbelow(1000):03d}",
            # месяц оставляем как сейчас: не через date.replace, чтобы не поймать 31-е в коротком месяце
            expiry_month=now.month,
            expiry_year=now.year + EXPIRY_YEARS,
            token=uuid.uuid4().hex,
        )
