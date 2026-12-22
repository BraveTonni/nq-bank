# nq-bank

Монорепо банка **nq-bank**: счета и карты.

> Скоуп продукта — **только карты и счета**. Инвестиции и вклады не входят.

## Структура монорепо

| Каталог    | Что это                                        | Стек                                            |
|------------|------------------------------------------------|-------------------------------------------------|
| `backend/` | API банка — DDD: domain / application / infrastructure / presentation | Python 3.12+, FastAPI, SQLAlchemy 2.0 (async), Alembic, PostgreSQL |
| `frontend/`| Лендинг — слоистая: app → sections → ui/lib    | Next.js 15 (App Router), TypeScript, Tailwind CSS v4, AOS |

Конвенции кода и правила для агентов/разработчиков:

- [backend/AGENTS.md](backend/AGENTS.md) — слои DDD, доменная модель, работа с деньгами, API, БД, тесты.
- [frontend/AGENTS.md](frontend/AGENTS.md) — слои лендинга, компоненты, Tailwind-токены, AOS.

## Домен (текущий скоуп)

- **Client** — клиент банка;
- **Account** — счёт (валюта, баланс, статус);
- **Card** — карта, привязанная к счёту (хранится только маска PAN);
- **Transaction** — операции по счёту: пополнение, списание, переводы (идемпотентные).

## Быстрый старт

Нужен Docker.

```bash
# 1. Поднять PostgreSQL
docker compose up -d db

# 2. Бэкенд — см. backend/AGENTS.md («Команды разработчика»)
cd backend
python -m venv .venv && source .venv/Scripts/activate   # Windows / Git Bash
pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload        # Swagger: http://localhost:8000/docs

# 3. Фронтенд
cd ../frontend
npm install
npm run dev                          # http://localhost:3000
```

### Переменные окружения

Бэкенд читает `.env` рядом с `backend/` (pydantic-settings): `DATABASE_URL`, `SECRET_KEY` и др.
Фронтенд: `NEXT_PUBLIC_API_BASE_URL` — базовый URL API.

## Инфраструктура

`compose.yaml` в корне поднимает:

- `db` — PostgreSQL 16, порт `5432`, база/пользователь/пароль: `nq_bank` / `nq_bank` / `nq_bank`.
  ⚠️ Данные по умолчанию — только для локальной разработки; для staging/prod значения задаются через `.env`.

## Git

- Ветка `main`; feature-ветки `feat/<тема>`.
- Conventional Commits со scope по части монорепо: `feat(backend): …`, `feat(frontend): …`, `chore`, `docs`, `infra`.
- Детали — в корневом [AGENTS.md](AGENTS.md).
