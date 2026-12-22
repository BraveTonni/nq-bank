from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.infrastructure.config import get_settings
from app.presentation.api import API_V1_PREFIX, build_api_router
from app.presentation.errors import register_error_handlers


def create_app() -> FastAPI:
    """Собирает FastAPI-приложение: CORS, версионированные роутеры, обработчики ошибок и healthcheck."""
    settings = get_settings()
    application = FastAPI(title=settings.app_name, version="0.1.0")
    application.add_middleware(
        CORSMiddleware,
        # tauri.localhost/tauri://localhost - origin webview десктоп-приложения в прод-сборке,
        # localhost:3000 - next dev (веб-режим и dev-режим Tauri)
        allow_origins=[
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "http://tauri.localhost",
            "tauri://localhost",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    register_error_handlers(application)
    application.include_router(build_api_router(), prefix=API_V1_PREFIX)

    @application.get("/healthz")
    async def healthz() -> dict[str, str]:
        return {"status": "ok"}

    return application
