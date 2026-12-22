# AGENTS.md - Backend (nq-bank)

Конвенции бэкенда nq-bank. Перед началом работы прочитай файл целиком и следуй ему.

## Стек

| Область        | Технология                                                          |
|----------------|----------------------------------------------------------------------|
| Язык           | Python 3.13                                                          |
| Фреймворк      | FastAPI (полностью async)                                            |
| ORM            | SQLAlchemy 2.0 (async), драйвер asyncpg                              |
| Миграции       | Alembic                                                              |
| Валидация      | Pydantic v2 (email), pydantic-settings                               |
| БД             | PostgreSQL 16 (compose.yaml в корне монорепо)                        |
| Тесты          | pytest + pytest-asyncio, httpx                                       |
| Качество кода  | ruff (lint + format), spacify (вертикальный ритм), mypy (strict)     |

## Архитектура - DDD

Слоистая архитектура с dependency rule: зависимости направлены строго внутрь, к домену.

```
presentation  →  application  →  domain  ←  infrastructure
```

- **domain** - ядро: не знает ни FastAPI, ни SQLAlchemy, ни pydantic.
- **application** - use cases: знает только домен и свои интерфейсы (UoW, PasswordHasher, TokenIssuer - Protocol в `application/interfaces.py`).
- **infrastructure** - реализации: SQLAlchemy-модели, репозитории, JWT, хеширование, конфиг.
- **presentation** - HTTP: тонкие роутеры, pydantic-схемы, DI через Depends, маппинг доменных исключений в HTTP.

### Группировка домена по агрегатам

Домен сгруппирован по агрегатам, а не по типам артефактов: всё про агрегат живёт вместе,
value objects - рядом со своим агрегатом; `shared/` - только то, что нужно нескольким агрегатам.

```
backend/
├── app/
│   ├── domain/
│   │   ├── account/         # entity.py (Account, AccountStatus), number.py (AccountNumber + генерация), repository.py (ABC)
│   │   ├── card/            # entity.py (Card, CardStatus), number.py (CardNumber: маска/pretty), repository.py
│   │   ├── client/          # entity.py (Client), repository.py
│   │   ├── transaction/     # entity.py (Transaction, TransactionType), repository.py
│   │   ├── shared/          # money.py (Money), currency.py (Currency), luhn.py
│   │   ├── services/        # card_issuer.py (CardIssuer: выпуск, полный номер только в CardDraft), account_number_generator.py
│   │   └── exceptions.py    # доменные исключения (code + message)
│   ├── application/
│   │   ├── use_cases/       # один сценарий = один класс: register_client, authenticate_client, open_account, deposit_money, transfer_money, issue_card, ...
│   │   ├── dto.py           # DTO между слоями (из простых типов)
│   │   ├── interfaces.py    # Protocol: PasswordHasher, TokenIssuer
│   │   └── uow.py           # UnitOfWork (ABC): репозитории + commit/rollback
│   ├── infrastructure/
│   │   ├── database/        # engine, session factory, get_session
│   │   ├── models/          # SQLAlchemy-модели. Только здесь! from_entity/to_entity/sync_from_entity
│   │   ├── repositories/    # реализации ABC домена
│   │   ├── security/        # Pbkdf2PasswordHasher, JwtTokenService
│   │   ├── config.py        # pydantic-settings (.env)
│   │   └── uow.py           # SqlAlchemyUnitOfWork
│   ├── presentation/
│   │   ├── app.py           # create_app(): сборка приложения (CORS, роутеры, ошибки, /healthz)
│   │   ├── api/             # роутеры: auth.py, accounts.py, cards.py, transactions.py
│   │   ├── schemas/         # pydantic-схемы запросов/ответов
│   │   ├── dependencies/    # DI: db.py (uow), auth.py (hasher/tokens/client_id), __init__.py (re-export)
│   │   └── errors/          # mapping.py (DomainError → статус/код/детали), handlers.py (регистрация в FastAPI)
│   └── main.py              # точка входа: только app = create_app()
├── alembic/                 # env.py async + versions
├── tests/
│   ├── unit/                # домен без БД
│   └── integration/
├── alembic.ini
├── pyproject.toml           # deps + ruff + mypy strict + pytest
└── .env.example
```

## Доменная модель (скоуп)

Только счета и карты. Инвестиции, вклады, кредиты - вне скоупа.

| Агрегат       | Суть                                                            |
|---------------|------------------------------------------------------------------|
| Client        | клиент банка: email (уникальный, нормализуется), пароль (хеш)    |
| Account       | счёт: валюта RUB/USD/EUR, баланс, номер с контрольным разрядом Луна |
| Card          | карта счёта: маска PAN + токен; полный PAN/CVV не хранятся       |
| Transaction   | операция: deposit / withdrawal / transfer_in / transfer_out      |

Инварианты (нарушение - доменное исключение из `domain/exceptions.py`, не HTTP):

- баланс не уходит в минус (`InsufficientFunds`);
- операции только по активному счёту (`AccountNotActive`);
- валюты операций совпадают с валютой счёта, переводы - в одной валюте (`CurrencyMismatch`);
- перевод самому себе запрещён (`SameAccountTransfer`);
- счёт можно закрыть только с нулевым балансом.

## Ключевые правила

### Деньги
- Только минорные единицы (копейки), `BIGINT` в БД. Никаких float.
- Валюта - ISO 4217, поддерживаются RUB/USD/EUR (`shared/currency.py`).
- В коде сумма - только `Money(amount_minor, Currency)`; арифметика методами VO.

### Карты
- Полный PAN и CVV не хранятся: `CardIssuer.issue()` возвращает `CardDraft` (полный номер + CVV) один раз - use case отдаёт их в ответе выпуска, дальше в БД живут только маска `**** 1234`, токен (uuid4.hex) и срок действия.
- CVV не возвращается никакими эндпоинтами, кроме ответа на выпуск.

### Границы слоёв
- SQLAlchemy-модели не покидают `infrastructure`: наружу DTO (`application`) и схемы (`presentation`).
- Интерфейс репозитория - ABC в `domain/<aggregate>/repository.py`, реализация - `SqlAlchemy*Repository` в `infrastructure/repositories/`.
- Баланс меняется только методами агрегата (`account.deposit/withdraw`); после мутации use case вызывает `accounts.update(entity)` перед commit.
- Роутер тонкий: схема → use case → `ModelResponse.model_validate(asdict(dto))`.
- Владение ресурсом проверяется в use case: чужой счёт = `EntityNotFound` (не раскрываем существование).

### Идемпотентность и транзакции
- Use case = одна бизнес-транзакция: `await uow.commit()` в конце, откат при исключении - через lifespan/сессию FastAPI.
- Переводы: `idempotency_key` (8-64 символа) уникален в БД (`uq_transactions_idempotency_key`); повтор с тем же ключом возвращает исходную операцию.

### Стиль кода
- Каждому классу - короткий докстринг: что он делает. Комментарии в коде - только чтобы объяснить, почему реализовано так, а не иначе; очевидное не описываем.
- Один файл - одна ответственность: точка входа содержит только точку входа, DI - только DI, маппинг ошибок - только маппинг. Логика не смешивается в одном модуле.
- Вертикальный ритм (пустые строки между логическими блоками) форматирует spacify - руками не расставлять.
- Полные type hints, mypy strict без подавлений (редкие - с комментарием-обоснованием).
- Всё I/O - async. Файлы и функции `snake_case`, классы `PascalCase`, константы `UPPER_SNAKE_CASE`.
- Одна сущность/сценарий - один файл. Форматирование - только ruff.

### API
- Префикс `/api/v1`; ресурсы во множественном числе; карты вложены в счёт (`/accounts/{account_id}/cards`).
- Единый формат ошибки: `{"code": "...", "message": "...", "details": {...}}` - маппинг в `error_handlers.py`: 401 invalid_credentials, 402 insufficient_funds, 404 entity_not_found, 409 already_exists / not_active, 422 value/validation.
- JWT Bearer: `Authorization: Bearer <token>`, sub = client_id.

### БД
- Схема меняется только миграциями: `just revision "message"` → ревизия глазами → `just migrate`.
- Таблицы `snake_case` во множественном числе: clients, accounts, cards, transactions.
- PK - UUID; констрейнты/индексы именуем: `uq_<table>_<cols>`, `fk_<table>_<ref>`, `ix_<table>_<col>`.
- `created_at`/`updated_at` в UTC (`timestamptz`, server_default now()).

### Тесты
- `tests/unit/` - домен и VO без БД; `tests/integration/` - API + Postgres (httpx ASGI).
- Инварианты домена и VO обязательно покрыты юнит-тестами.

### Команды

```bash
just install      # venv + pip install -e ".[dev]"
just api          # uvicorn app.main:app --reload --port 8000
just migrate      # alembic upgrade head
just revision "msg"  # автогенерация миграции
just test         # pytest
just lint         # ruff check --fix + ruff format + spacify + mypy app
```

## Definition of Done

1. `just lint` и `just test` - зелёные.
2. Изменения схемы - миграцией, не руками.
3. Новая логика - тесты на домен/use case.
4. Коммит: `feat(backend): ...` / `fix(backend): ...`.
