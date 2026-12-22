import uuid
from dataclasses import asdict

from fastapi import APIRouter, status

from app.application.use_cases.deposit_money import DepositMoney
from app.application.use_cases.get_account import GetAccount
from app.application.use_cases.list_accounts import ListAccounts
from app.application.use_cases.open_account import OpenAccount
from app.domain.services.account_number_generator import AccountNumberGenerator
from app.presentation.dependencies import client_id_dependency, uow_dependency
from app.presentation.schemas.accounts import AccountResponse, DepositRequest, OpenAccountRequest

router = APIRouter(prefix="/accounts", tags=["accounts"])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=AccountResponse)
async def open_account(
    payload: OpenAccountRequest,
    client_id: client_id_dependency,
    uow: uow_dependency,
) -> AccountResponse:
    account = await OpenAccount(uow, AccountNumberGenerator()).execute(client_id, payload.currency)
    return AccountResponse.model_validate(asdict(account))


@router.get("", response_model=list[AccountResponse])
async def list_accounts(client_id: client_id_dependency, uow: uow_dependency) -> list[AccountResponse]:
    accounts = await ListAccounts(uow).execute(client_id)
    return [AccountResponse.model_validate(asdict(account)) for account in accounts]


@router.get("/{account_id}", response_model=AccountResponse)
async def get_account(
    account_id: uuid.UUID,
    client_id: client_id_dependency,
    uow: uow_dependency,
) -> AccountResponse:
    account = await GetAccount(uow).execute(client_id, account_id)
    return AccountResponse.model_validate(asdict(account))


@router.post("/{account_id}/deposit", response_model=AccountResponse)
async def deposit(
    account_id: uuid.UUID,
    payload: DepositRequest,
    client_id: client_id_dependency,
    uow: uow_dependency,
) -> AccountResponse:
    account = await DepositMoney(uow).execute(client_id, account_id, payload.amount_minor)
    return AccountResponse.model_validate(asdict(account))
