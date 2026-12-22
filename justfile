default:
    @just --list

alias help := default

db-up:
    docker compose up -d db

db-down:
    docker compose down

[working-directory: 'backend']
install:
    python -m venv .venv
    .venv\Scripts\python -m pip install -e ".[dev]"

[working-directory: 'backend']
migrate:
    .venv\Scripts\python -m alembic upgrade head

[working-directory: 'backend']
revision msg:
    .venv\Scripts\python -m alembic revision --autogenerate -m "{{msg}}"

[working-directory: 'backend']
api:
    .venv\Scripts\python -m uvicorn app.main:app --reload --port 8000

[working-directory: 'backend']
test:
    .venv\Scripts\python -m pytest

[working-directory: 'backend']
lint:
    .venv\Scripts\python -m ruff check --fix .
    .venv\Scripts\python -m ruff format .
    .venv\Scripts\spacify .
    .venv\Scripts\python -m mypy app

[working-directory: 'frontend']
install-web:
    npm install

[working-directory: 'frontend']
web:
    npm run dev

[working-directory: 'frontend']
build-web:
    npm run build

[working-directory: 'frontend']
check-web:
    npx tsc --noEmit

[working-directory: 'frontend']
tauri-dev:
    npm run tauri:dev

[working-directory: 'frontend']
tauri-build:
    npm run tauri:build

up: db-up install migrate
