from app.domain.account.number import AccountNumber, generate_account_number


class AccountNumberGenerator:
    """Генерирует уникальные по построению номера счетов (16 цифр, Луна)."""

    def generate(self) -> AccountNumber:
        return generate_account_number()
