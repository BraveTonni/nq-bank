# AGENTS.md - Frontend (nq-bank)

Лендинг и кабинет nq-bank. Перед началом работы прочитай файл целиком и следуй ему.

## Стек

| Область       | Технология                                           |
|---------------|------------------------------------------------------|
| Фреймворк     | Next.js 15 (App Router, static export), React 19     |
| Язык          | TypeScript, `strict: true`                           |
| Стили         | Tailwind CSS v4 (@theme-токены)                      |
| Анимации      | AOS (Animate On Scroll), пакет `aos`                 |
| Десктоп       | Tauri 2 (`src-tauri/`: Rust-крейт `nq-bank`, окно webview) |
| Проверки      | `npx tsc --noEmit`, `npm run build` (eslint пока не подключён) |

## Архитектура - слоистая

Зависимости сверху вниз; снизу вверх и через слой не ходим:

```
app/ (маршруты)  →  sections/pages  →  ui + hooks  →  lib
```

- `app/` - маршруты: композиция секций и клиентские страницы (login, dashboard).
- `components/sections/` - секции лендинга (Header, Hero, Features, CardsSection, AccountsSection, Faq, Footer).
- `components/ui/` - примитивы (Container, Button/ButtonLink) без запросов и без знаний о секциях.
- `lib/` - api.ts (единственная точка запросов), format.ts (деньги/номера), content.ts (тексты).
- `types/` - контракты API бэкенда (синхронизируем с OpenAPI http://localhost:8000/docs).
- `src-tauri/` - Tauri 2: `tauri.conf.json` (devUrl :3000, frontendDist `../out`), Rust-крейт. Прод-режим - static export `out/` из webview, origin `http://tauri.localhost`; API-вызовы идут на `http://localhost:8000`, поэтому CORS бэкенда должен пускать этот origin.

```
frontend/
├── app/
│   ├── layout.tsx          # metadata, inline-скрипт анти-FOUC, ThemeProvider > AosProvider
│   ├── page.tsx            # лендинг = композиция секций
│   ├── login/page.tsx      # вход/регистрация ('use client')
│   ├── dashboard/page.tsx  # кабинет: счета, карты, пополнение ('use client')
│   └── globals.css         # Tailwind v4: @custom-variant dark + @theme токены
├── components/
│   ├── ThemeProvider.tsx   # контекст темы (light по умолчанию)
│   ├── ThemeToggle.tsx     # переключатель темы
│   ├── AosProvider.tsx     # единственная инициализация AOS
│   ├── ui/                 # Container, Button
│   └── sections/           # секции лендинга
├── lib/                    # api.ts, format.ts, content.ts
├── types/                  # api.ts - контракты бэкенда
└── public/
```

## Темы (light/dark)

- По умолчанию всегда **светлая**.
- Dark через класс `.dark` на `<html>`: в `globals.css` объявлен `@custom-variant dark (&:where(.dark, .dark *))`.
- `ThemeProvider`: чтение `localStorage["nq-theme"]` после монтирования, запись при переключении; по умолчанию light.
- Анти-FOUC: инлайн-скрипт в `layout.tsx` ставит класс до первой отрисовки.
- Переключатель - `ThemeToggle`; на сервере рендерится светлая версия, расхождение гасится `suppressHydrationWarning` на `<html>`.
- Цвета тёмной темы подбираются классами `dark:*` поверх тех же токенов - новых палитр не заводить.

## Конвенции

### React / Next.js
- Серверные компоненты по умолчанию; `'use client'` только для интерактивности (login, dashboard, ThemeToggle, AosProvider).
- AOS инициализируется ровно один раз в `AosProvider` (динамический import, `once: true`, disable по `prefers-reduced-motion`). В секциях - только декларативные `data-aos` атрибуты.
- Метаданные - через Metadata API в `layout.tsx`/`page.tsx`.
- Шрифты - системный стек через `--font-sans` токен (next/font не подключён сознательно: без сетевой зависимости на сборке).
- Списки - стабильный `key` из данных.

### Стили
- Только Tailwind-классы; inline `style` - исключение с обоснованием.
- Брендовые цвета - токены `--color-brand-*` из `@theme`; поверхности - палитра zinc. Hex в классах не пишем.
- Mobile-first: базовые стили мобильные, `sm:/md:/lg:` - расширения.
- Ширина контента - через `components/ui/Container.tsx`, секции сами max-width не задают.
- Интерактивные элементы - `hover:`/`focus-visible:` состояния и aria-атрибуты.

### Код
- Компоненты `PascalCase.tsx` (один файл - один компонент); модули `lib/`, `types/` - `camelCase.ts`.
- Комментарии - только чтобы объяснить "почему", очевидное не описываем.
- Тексты лендинга - в `lib/content.ts`, не размазываем строки по JSX.
- Запросы к бэку - только через `lib/api.ts` (`NEXT_PUBLIC_API_BASE_URL`, по умолчанию http://localhost:8000); fetch в компонентах запрещён. Ошибки - `ApiError` (status, code, message).
- Токен - `localStorage["nq-token"]` (saveToken/clearToken); 401 в кабинете = очистка и redirect на /login.
- Деньги - только отображение: `formatMoney(minor, currency)` из `lib/format.ts` (вход в минорных единицах, как хранит бэкенд). Денежной арифметики на фронте нет.
- Путь/алиас: `@/` → корень frontend.
- Типографика текстов: дефис `-`, длинное тире `—` не используем.

### Команды

```bash
just web        # next dev на http://localhost:3000 (веб-режим)
just check-web  # tsc --noEmit
just build-web  # production-сборка (static export в out/)
just tauri-dev  # desktop-приложение: next dev + окно Tauri
just tauri-build # NSIS-установщик (npm run tauri:build)
```

## Definition of Done

1. `just check-web` и `just build-web` - зелёные; при изменениях `src-tauri/` (Rust, конфиг, иконки) - ещё и `npm run tauri:build`.
2. Проверено в светлой и тёмной теме, на мобильной ширине и на десктопе.
3. Новые цвета/шрифты - через токены, не хардкодом.
4. Коммит: `feat(frontend): ...` / `fix(frontend): ...`.
