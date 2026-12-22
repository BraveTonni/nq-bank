"""Версионированный API: v1 живёт под /api/v1, новая версия = новый префикс и свой набор роутеров."""

from fastapi import APIRouter

from app.presentation.api.routers import (
    accounts_router,
    auth_router,
    cards_router,
    transactions_router,
)

API_V1_PREFIX = "/api/v1"


def build_api_router() -> APIRouter:
    router = APIRouter()

    for router_v1 in (auth_router, accounts_router, cards_router, transactions_router):
        router.include_router(router_v1)

    return router
