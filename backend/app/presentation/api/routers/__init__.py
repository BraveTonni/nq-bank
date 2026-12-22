"""Набор роутеров API v1."""

from app.presentation.api.routers.accounts import router as accounts_router
from app.presentation.api.routers.auth import router as auth_router
from app.presentation.api.routers.cards import router as cards_router
from app.presentation.api.routers.transactions import router as transactions_router

__all__ = ["accounts_router", "auth_router", "cards_router", "transactions_router"]
