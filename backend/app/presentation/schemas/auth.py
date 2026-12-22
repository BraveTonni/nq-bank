import uuid

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    """Тело запроса регистрации клиента."""

    email: EmailStr
    full_name: str = Field(min_length=1, max_length=255)
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(BaseModel):
    """Тело запроса аутентификации по email и паролю."""

    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """JWT-токен доступа и его тип."""

    access_token: str
    token_type: str = "bearer"


class ClientResponse(BaseModel):
    """Публичные данные клиента: без хеша пароля."""

    id: uuid.UUID
    email: str
    full_name: str
