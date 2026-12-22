# nq-bank

Монорепо банка **nq-bank**: счета и карты.

> Скоуп продукта - только карты и счета. Инвестиции и вклады не входят.

## Структура монорепо

| Каталог    | Что это                                                              | Стек                                            |
|------------|----------------------------------------------------------------------|-------------------------------------------------|
| `backend/` | API банка - DDD: domain (по агрегатам) / application / infrastructure / presentation | Python 3.13, FastAPI, SQLAlchemy 2.0 (async), Alembic, PostgreSQL |
| `frontend/`| Лендинг + кабинет - слоистая: app → sections / pages → ui / lib      | Next.js 15 (App Router, static export), TypeScript, Tailwind CSS v4, AOS; десктоп-обёртка - Tauri 2 |

Конвенции кода и правила для агентов/разработчиков:

- [backend/AGENTS.md](backend/AGENTS.md) - слои DDD, доменная модель, деньги, API, БД, тесты.
- [frontend/AGENTS.md](frontend/AGENTS.md) - слои, компоненты, темы (light/dark), Tailwind-токены, AOS.

## Домен (текущий скоуп)

- **Client** - клиент банка (email + пароль);
- **Account** - счёт (валюта RUB/USD/EUR, баланс в минорных единицах, номер с проверкой Луна);
- **Card** - виртуальная карта счёта (хранится только маска PAN и токен);
- **Transaction** - операции: пополнение, списание, переводы (идемпотентные по ключу).

## Быстрый старт

Нужен Docker (db + api) и Node.js (frontend).

```bash
docker compose up -d --build   # db + api, миграции применяются при старте api
```

- Swagger API: http://localhost:8000/docs
- Лендинг и кабинет - desktop-приложение (Tauri): `npm install` в `frontend/`, затем `npm run tauri:dev`

Локальная разработка без Docker - через `just` ([justfile](justfile)):

```bash
just up         # PostgreSQL + venv + зависимости + миграции
just api        # терминал 1: API на http://localhost:8000 (docs: /docs)
just tauri-dev  # терминал 2: desktop-приложение (next dev :3000 + окно Tauri)
```

Разовые команды: `just db-up`, `just migrate`, `just revision "init"`, `just test`, `just lint`, `just build-web`, `just check-web`, `just tauri-build`.

> Веб-режим никуда не делся: `just web` поднимет next dev на http://localhost:3000 как раньше.

### Переменные окружения

Бэкенд читает `backend/.env` (pydantic-settings, см. `backend/.env.example`):
`DATABASE_URL`, `SECRET_KEY`, `ACCESS_TOKEN_EXPIRE_MINUTES`.
Фронтенд: `NEXT_PUBLIC_API_BASE_URL` (по умолчанию `http://localhost:8000`).

## API (v1)

| Метод и путь                          | Что делает                          |
|---------------------------------------|-------------------------------------|
| `POST /api/v1/auth/register`          | регистрация клиента                 |
| `POST /api/v1/auth/login`             | выдача JWT                          |
| `GET /api/v1/accounts`                | счета текущего клиента              |
| `POST /api/v1/accounts`               | открыть счёт (валюта в теле)        |
| `POST /api/v1/accounts/{id}/deposit`  | пополнение (`amount_minor`)         |
| `POST /api/v1/accounts/{id}/transfers`| перевод между своими счетами (идемпотентный) |
| `GET /api/v1/accounts/{id}/transactions` | история операций                 |
| `POST /api/v1/accounts/{id}/cards`    | выпуск карты (полный номер - один раз) |
| `GET /api/v1/accounts/{id}/cards`     | карты счёта (маскированные)         |

Формат ошибок единый: `{"code": "...", "message": "...", "details": {...}}`.

## Инфраструктура

`compose.yaml` в корне поднимает инфраструктуру:

- `db` - PostgreSQL 16 (порт 5432, база/юзер/пароль по умолчанию `nq_bank` - только для локальной разработки; для staging/prod значения задаются через `.env`);
- `api` - backend (FastAPI + uvicorn, при старте применяет `alembic upgrade head`).

Frontend в compose не входит: это desktop-приложение на Tauri 2 (`frontend/src-tauri`). Прод-сборка Next.js - статический экспорт в `out/`, Tauri раздаёт его из webview и обращается к API на `http://localhost:8000` (CORS бэкенда разрешает origin `http://tauri.localhost`).

## Git

- Ветка `main`, feature-ветки `feat/<тема>`.
- Conventional Commits со scope по части монорепо: `feat(backend)`, `feat(frontend)`, `chore`, `docs`, `infra`.
- Типографика текстов: дефис `-`, длинное тире `—` не используем.
