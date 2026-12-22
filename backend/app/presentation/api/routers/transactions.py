import uuid
from dataclasses import asdict

from fastapi import APIRouter, status

from app.application.use_cases.list_transactions import ListTransactions
from app.application.use_cases.transfer_money import TransferMoney
from app.presentation.dependencies import client_id_dependency, uow_dependency
from app.presentation.schemas.transactions import TransactionResponse, TransferRequest

router = APIRouter(tags=["transactions"])


@router.post(
    "/accounts/{account_id}/transfers",
    status_code=status.HTTP_201_CREATED,
    response_model=TransactionResponse,
)
async def transfer(
    account_id: uuid.UUID,
    payload: TransferRequest,
    client_id: client_id_dependency,
    uow: uow_dependency,
) -> TransactionResponse:
    transaction = await TransferMoney(uow).execute(
        client_id,
        account_id,
        payload.to_account_id,
        payload.amount_minor,
        payload.idempotency_key,
        payload.description,
    )
    return TransactionResponse.model_validate(asdict(transaction))


@router.get("/accounts/{account_id}/transactions", response_model=list[TransactionResponse])
async def list_transactions(
    account_id: uuid.UUID,
    client_id: client_id_dependency,
    uow: uow_dependency,
) -> list[TransactionResponse]:
    transactions = await ListTransactions(uow).execute(client_id, account_id)
    return [TransactionResponse.model_validate(asdict(transaction)) for transaction in transactions]
