# AGENTS.md — nq-bank (монорепо)

Монорепо банка nq-bank. Продуктовый скоуп: **счета и карты**.
Инвестиции, вклады, кредиты — вне скоупа, без явного указания не реализовывать.

## Структура

| Каталог     | Что это                        | Конвенции               |
|-------------|--------------------------------|-------------------------|
| `backend/`  | API банка, DDD-архитектура     | [backend/AGENTS.md](backend/AGENTS.md) |
| `frontend/` | лендинг, слоистая архитектура  | [frontend/AGENTS.md](frontend/AGENTS.md) |

Перед работой в подкаталоге прочитай его AGENTS.md — он главный для этого слоя.

## Инфраструктура

- `compose.yaml` в корне — локальная инфраструктура (PostgreSQL 16 и сервисы по мере появления).
- Данные Postgres живут в named volume `pgdata`.

## Git

- Основная ветка — `main`, работа через feature-ветки `feat/<тема>`.
- Conventional Commits, scope = часть монорепо: `feat(backend):`, `feat(frontend):`, `fix(...)`, `docs`, `chore`, `infra`.
- Не смешивать изменения бэкенда и фронтенда в одном коммите (кроме `chore` на уровне репо).
- Push в `main` — только из проверенного состояния (тесты/сборка зелёные).

## Стек вкратце

- **Backend**: Python 3.12+, FastAPI (async), SQLAlchemy 2.0, Alembic, PostgreSQL. DDD: `domain → application ← infrastructure`, `presentation` сверху.
- **Frontend**: Next.js 15 (App Router), TypeScript strict, Tailwind CSS v4, AOS. Слои: `app/ → sections → ui + hooks → lib`.
