# AGENTS.md — Backend (nq-bank)

Конвенции бэкенда nq-bank. Цель — чтобы любой агент или разработчик писал код единообразно.
Перед началом работы прочитай этот файл целиком и следуй ему.

## Стек

| Область        | Технология                                        |
|----------------|---------------------------------------------------|
| Язык           | Python 3.12+                                      |
| Фреймворк      | FastAPI (полностью async)                         |
| ORM            | SQLAlchemy 2.0 (async), драйвер asyncpg           |
| Миграции       | Alembic                                           |
| Валидация      | Pydantic v2, pydantic-settings                    |
| БД             | PostgreSQL 16 (поднимается через `compose.yaml` в корне монорепо) |
| Тесты          | pytest + pytest-asyncio, httpx (ASGI-клиент)      |
| Качество кода  | ruff (lint + format), mypy (strict)               |

## Архитектура — DDD

Слоистая архитектура с dependency rule: зависимости направлены **строго внутрь, к домену**.

```
presentation  →  application  →  domain  ←  infrastructure
```

- **domain** — ядро. Не зависит ни от чего: ни от FastAPI, ни от SQLAlchemy, ни от других слоёв. Никаких импортов `fastapi`, `sqlalchemy`, `pydantic` в домене.
- **application** — сценарии использования (use cases). Знает только про домен и свои интерфейсы (UoW).
- **infrastructure** — реализации: SQLAlchemy-модели, репозитории, конфиг, внешний мир. Реализует интерфейсы из `domain`.
- **presentation** — HTTP-слой FastAPI: роутеры, схемы, DI. Вызывает use cases, ничего не знает про БД.

### Структура каталогов

```
backend/
├── app/
│   ├── domain/
│   │   ├── entities/          # агрегаты и сущности: Client, Account, Card, Transaction
│   │   ├── value_objects/     # Money, Currency, AccountNumber, CardMask, ...
│   │   ├── repositories/      # интерфейсы репозиториев (ABC / Protocol)
│   │   ├── services/          # доменные сервисы (логика между агрегатами)
│   │   ├── events/            # доменные события
│   │   └── exceptions.py      # доменные исключения: InsufficientFunds, AccountBlocked, ...
│   ├── application/
│   │   ├── use_cases/         # один сценарий = один класс: OpenAccount, IssueCard, TransferMoney
│   │   ├── dto/               # DTO — данные между слоями
│   │   └── uow.py             # Unit of Work — интерфейс
│   ├── infrastructure/
│   │   ├── database/          # engine, sessionmaker
│   │   ├── models/            # SQLAlchemy-модели. Только здесь!
│   │   ├── repositories/      # реализации доменных интерфейсов
│   │   ├── uow.py             # SQLAlchemy-реализация UoW
│   │   └── config.py          # настройки через pydantic-settings (.env)
│   ├── presentation/
│   │   ├── api/               # роутеры: v1/accounts.py, v1/cards.py, ...
│   │   ├── schemas/           # Pydantic-схемы запросов/ответов
│   │   ├── dependencies.py    # DI через FastAPI Depends
│   │   └── error_handlers.py  # доменные исключения → HTTP-ответы
│   └── main.py                # фабрика create_app()
├── alembic/                   # миграции
├── tests/
│   ├── unit/                  # домен и use cases, без БД (репозитории — in-memory фейки)
│   └── integration/           # API + БД
├── alembic.ini
└── pyproject.toml             # зависимости и конфиги ruff / mypy / pytest
```

## Доменная модель (скоуп)

Продукт — **только счета и карты**. Инвестиции, вклады, кредиты — вне скоупа:
не создавать для них сущности, use cases и API без явного указания.

Агрегаты:

| Агрегат       | Суть                                              |
|---------------|---------------------------------------------------|
| **Client**    | клиент банка (пользователь)                       |
| **Account**   | счёт: принадлежит клиенту, имеет валюту и баланс  |
| **Card**      | карта: привязана к счёту                          |
| **Transaction** | операция по счёту: пополнение, списание, перевод |

Инварианты (нарушение → доменное исключение, не HTTP-ошибка):

- баланс не уходит в минус;
- операции — только по активному счёту и активной карте;
- валюты списания и зачисления согласуются в доменном сервисе (простая конвертация по курсу, без внешних API на старте);
- списание и зачисление пары «списание-зачисление» — всегда одна транзакция БД.

## Ключевые правила

### Деньги
- Хранить **только в минорных единицах** (копейки/центы) — `BIGINT`. Никаких `Float` и `Numeric` для денег.
- Валюта — код ISO 4217 (3 буквы: `RUB`, `USD`, `EUR`).
- В коде сумма — только value object `Money(amount_minor: int, currency: Currency)`. Арифметика — методами VO, «сырые» числа не гуляют по слоям.

### Карты и чувствительные данные
- Полный PAN **никогда** не хранится и не возвращается API. Только маска (`**** 1234`) и внутренний токен.
- CVV/CVC и срок действия карты — не хранятся вообще.
- Персональные данные клиента — минимум необходимого.

### Границы слоёв
- SQLAlchemy-модели не покидают `infrastructure`. Наружу — DTO (`application`) и Pydantic-схемы (`presentation`).
- Интерфейс репозитория — в `domain/repositories`, реализация — в `infrastructure/repositories`.
- Роутеры тонкие: распарсить запрос → вызвать use case → вернуть схему. Бизнес-логики в роутерах нет.
- Баланс меняется **только методами агрегата** (`account.withdraw(...)`, `account.deposit(...)`), не прямым присваиванием.
- Новая зависимость слоя — всегда вопрос «внутрь ли она смотрит?»; наружу смотрящих зависимостей не добавлять.

### Транзакционность и идемпотентность
- Use case = одна бизнес-транзакция через Unit of Work (`async with uow:`).
- Переводы идемпотентны: use case принимает `idempotency_key`, повтор с тем же ключом не создаёт вторую операцию, а возвращает первую.

### Стиль кода
- Полные type hints везде; `mypy` strict проходит без подавлений (кроме оправданных, с комментарием `# type: ignore[код]` + почему).
- Всё I/O — async. Синхронные вызовы в request path запрещены.
- Именование: файлы и функции — `snake_case`, классы — `PascalCase`, константы — `UPPER_SNAKE_CASE`.
- Одна сущность / один use case — один файл.
- Docstring у доменных сущностей, VO и use cases: что делает, какие инварианты, какие исключения бросает.
- Форматирование и сортировка импортов — только ruff (`ruff format`, `ruff check --fix`).

### API
- Префикс `/api/v1`, ресурсы во множественном числе: `/api/v1/clients`, `/api/v1/accounts`, `/api/v1/cards`, `/api/v1/transactions`.
- Единый формат ошибки: `{"code": "...", "message": "...", "details": {...}}`.
- Доменные исключения мапятся в HTTP через обработчики в `error_handlers.py`, а не try/except в роутерах.
- HTTP-статусы по семантике (404, 409, 422…), не «всё подряд 400».

### БД
- Изменение схемы — только через Alembic: `alembic revision --autogenerate`, затем ревизия проверяется глазами до применения.
- Таблицы — `snake_case`, множественное число: `clients`, `accounts`, `cards`, `transactions`.
- PK — UUID. У счетов и карт — отдельные бизнес-номера (уникальные, с контрольным разрядом).
- Все таблицы: `created_at` / `updated_at` в UTC, `timestamptz`.
- Именование объектов схемы: `ix_<table>_<col>`, `uq_<table>_<cols>`, `fk_<table>_<ref>`, `ck_<table>_<rule>`.

### Тесты
- Файлы: `tests/unit/domain/test_account.py`, `tests/unit/application/test_transfer_money.py` и т.п.; функции — `test_<поведение>()`.
- Инварианты домена и VO — обязательно покрыты юнит-тестами.
- Use cases тестируются с in-memory фейковыми репозиториями — быстро и без БД.
- Интеграционные — на реальном Postgres из compose (тестовая БД), API — через httpx ASGI-клиент.

### Команды разработчика
```bash
ruff format . && ruff check --fix .   # формат и линт
mypy app                              # типы
pytest                                # тесты
alembic upgrade head                  # миграции
uvicorn app.main:app --reload         # запуск, docs: http://localhost:8000/docs
```

## Definition of Done для задачи

1. ruff, mypy, pytest — зелёные.
2. Изменения схемы — миграцией, не руками.
3. Новая логика — тесты на домен/use case.
4. Коммит по Conventional Commits: `feat(backend): ...` / `fix(backend): ...`.
