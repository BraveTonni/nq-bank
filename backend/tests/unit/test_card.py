import pytest

from app.domain.card.number import CardNumber
from app.domain.exceptions import InvalidValueObject
from app.domain.services.card_issuer import CardIssuer
from app.domain.shared.luhn import luhn_check_digit, luhn_valid


def test_issuer_produces_valid_draft() -> None:
    draft = CardIssuer().issue()
    assert luhn_valid(draft.number.value)
    assert draft.number.value.startswith("4276")
    assert len(draft.cvv) == 3 and draft.cvv.isdigit()
    assert len(draft.token) == 32
    assert 1 <= draft.expiry_month <= 12


def test_mask_and_pretty() -> None:
    payload = "427612345678123"
    card_number = CardNumber(payload + str(luhn_check_digit(payload)))
    assert card_number.masked == f"**** {card_number.value[-4:]}"
    assert card_number.pretty == "4276 1234 5678 " + card_number.value[-4:]


def test_invalid_card_number_rejected() -> None:
    with pytest.raises(InvalidValueObject):
        CardNumber("4276123456781234")
