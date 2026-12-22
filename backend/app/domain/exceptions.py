class DomainError(Exception):
    """Базовое доменное исключение: код и сообщение для единого формата ошибки."""

    code: str = "domain_error"
    message: str = "Доменная ошибка"

    def __init__(self, message: str | None = None) -> None:
        self.message = message or self.message
        super().__init__(self.message)


class EntityNotFound(DomainError):
    """Запрошенный объект не найден или не принадлежит клиенту."""

    code = "entity_not_found"
    message = "Объект не найден"


class ClientAlreadyExists(DomainError):
    """Попытка регистрации с email, который уже занят."""

    code = "client_already_exists"
    message = "Клиент с таким email уже существует"


class InvalidCredentials(DomainError):
    """Неудачная аутентификация или недействительный токен."""

    code = "invalid_credentials"
    message = "Неверный email или пароль"


class InsufficientFunds(DomainError):
    """Недостаточно средств для списания или перевода."""

    code = "insufficient_funds"
    message = "Недостаточно средств"


class AccountNotActive(DomainError):
    """Операция по счёту в статусе, не допускающем операций."""

    code = "account_not_active"
    message = "Счёт неактивен"


class CardNotActive(DomainError):
    """Операция по карте в статусе, не допускающем операций."""

    code = "card_not_active"
    message = "Карта неактивна"


class CurrencyMismatch(DomainError):
    """Операция между деньгами или счётом в разных валютах."""

    code = "currency_mismatch"
    message = "Валюты не совпадают"


class SameAccountTransfer(DomainError):
    """Перевод с счёта на тот же счёт."""

    code = "same_account_transfer"
    message = "Нельзя перевести деньги на тот же счёт"


class InvalidValueObject(DomainError):
    """Значение не прошло валидацию value object."""

    code = "invalid_value"
    message = "Некорректное значение"
