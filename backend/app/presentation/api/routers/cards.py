import uuid
from dataclasses import asdict

from fastapi import APIRouter, status

from app.application.use_cases.issue_card import IssueCard
from app.application.use_cases.list_cards import ListCards
from app.domain.services.card_issuer import CardIssuer
from app.presentation.dependencies import client_id_dependency, uow_dependency
from app.presentation.schemas.cards import CardIssuedResponse, CardResponse, IssueCardRequest

router = APIRouter(prefix="/accounts/{account_id}/cards", tags=["cards"])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=CardIssuedResponse)
async def issue_card(
    account_id: uuid.UUID,
    client_id: client_id_dependency,
    uow: uow_dependency,
    payload: IssueCardRequest | None = None,
) -> CardIssuedResponse:
    holder_name = payload.holder_name if payload else None
    issued = await IssueCard(uow, CardIssuer()).execute(client_id, account_id, holder_name)

    return CardIssuedResponse.model_validate(asdict(issued))


@router.get("", response_model=list[CardResponse])
async def list_cards(
    account_id: uuid.UUID,
    client_id: client_id_dependency,
    uow: uow_dependency,
) -> list[CardResponse]:
    cards = await ListCards(uow).execute(client_id, account_id)
    return [CardResponse.model_validate(asdict(card)) for card in cards]
