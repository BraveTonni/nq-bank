# AGENTS.md - nq-bank (монорепо)

Монорепо банка nq-bank. Продуктовый скоуп: счета и карты.
Инвестиции, вклады, кредиты - вне скоупа, без явного указания не реализовывать.

## Общие правила для агентов

- Комментарии и докстринги не пишем "для красоты": только там, где нужно объяснить, **почему** реализовано так, а не иначе.
- Типографика во всех текстах (код, доки, UI): дефис `-`; длинное тире `—` не используем.
- Форматирование и сортировка импортов - инструментами (`just lint`, `just check-web`), не руками.

## Структура

| Каталог     | Что это                        | Конвенции               |
|-------------|--------------------------------|-------------------------|
| `backend/`  | API банка, DDD-архитектура     | [backend/AGENTS.md](backend/AGENTS.md) |
| `frontend/` | лендинг + кабинет, слоистая    | [frontend/AGENTS.md](frontend/AGENTS.md) |

Перед работой в подкаталоге прочитай его AGENTS.md - он главный для этого слоя.

## Команды (justfile)

```bash
just up        # db + venv + зависимости + миграции (первичный запуск)
just api       # uvicorn на :8000
just web       # next dev на :3000 (веб-режим)
just tauri-dev # desktop-приложение: next dev :3000 + окно Tauri
just test      # pytest backend
just lint      # ruff + mypy backend
just check-web # tsc --noEmit frontend
```

## Инфраструктура

- `compose.yaml` в корне поднимает `db` (PostgreSQL 16) и `api` (backend, миграции при старте). Полный запуск: `docker compose up -d --build`.
- Frontend - desktop-приложение на Tauri 2 (`frontend/src-tauri`), в compose не входит. Прод-сборка Next.js - static export в `out/` (`just build-web`), Tauri раздаёт её из webview; API-вызовы идут на `http://localhost:8000`.
- Dockerfile один: `backend/Dockerfile` (исходники монтируются volume'ами, зависимости - внутри образа, анон-волюм для `.venv`).

## Git

- Основная ветка `main`, feature-ветки `feat/<тема>`.
- Conventional Commits, scope = часть монорепо: `feat(backend):`, `feat(frontend):`, `fix(...)`, `docs`, `chore`, `infra`.
- Не смешивать изменения бэкенда и фронтенда в одном коммите (кроме `chore` уровня репо).
- Push в `main` - только из проверенного состояния (тесты/сборка зелёные).

## Стек вкратце

- **Backend**: Python 3.13, FastAPI (async), SQLAlchemy 2.0, Alembic, PostgreSQL. DDD: домен сгруппирован по агрегатам (`domain/account/`, `domain/card/`, `domain/client/`, `domain/transaction/`, `domain/shared/`).
- **Frontend**: Next.js 15 (App Router, static export), TypeScript strict, Tailwind CSS v4, AOS; десктоп-обёртка Tauri 2 (`frontend/src-tauri`, Rust). Слои: `app/ → sections → ui + hooks → lib`. Темы: light по умолчанию, dark через класс `.dark`.
