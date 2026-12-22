import uuid

from pydantic import BaseModel, Field


class IssueCardRequest(BaseModel):
    """Тело запроса выпуска карты: необязательное имя держателя (по умолчанию - из профиля)."""

    holder_name: str | None = Field(default=None, max_length=128)


class CardResponse(BaseModel):
    """Карта без чувствительных данных: маска номера, держатель, срок действия, токен."""

    id: uuid.UUID
    account_id: uuid.UUID
    masked_number: str
    holder_name: str
    expiry_month: int
    expiry_year: int
    status: str
    token: str


class CardIssuedResponse(BaseModel):
    """Ответ на выпуск карты: карта плюс полный номер и CVV - показываются один раз."""

    card: CardResponse
    number: str
    cvv: str
