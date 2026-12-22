from dataclasses import asdict

from fastapi import APIRouter, status

from app.application.use_cases.authenticate_client import AuthenticateClient
from app.application.use_cases.register_client import RegisterClient
from app.presentation.dependencies import hasher_dependency, tokens_dependency, uow_dependency
from app.presentation.schemas.auth import ClientResponse, LoginRequest, RegisterRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=ClientResponse)
async def register(
    payload: RegisterRequest,
    uow: uow_dependency,
    hasher: hasher_dependency,
) -> ClientResponse:
    client = await RegisterClient(uow, hasher).execute(payload.email, payload.password, payload.full_name)
    return ClientResponse.model_validate(asdict(client))


@router.post("/login", response_model=TokenResponse)
async def login(
    payload: LoginRequest,
    uow: uow_dependency,
    hasher: hasher_dependency,
    tokens: tokens_dependency,
) -> TokenResponse:
    token = await AuthenticateClient(uow, hasher, tokens).execute(payload.email, payload.password)
    return TokenResponse.model_validate(asdict(token))
