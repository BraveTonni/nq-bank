# AGENTS.md — Frontend (nq-bank)

Лендинг банка nq-bank. Конвенции для агентов и разработчиков.
Перед началом работы прочитай этот файл целиком и следуй ему.

## Стек

| Область       | Технология                                          |
|---------------|-----------------------------------------------------|
| Фреймворк     | Next.js 15 (App Router), React 19                   |
| Язык          | TypeScript, `strict: true`                          |
| Стили         | Tailwind CSS v4                                     |
| Анимации      | AOS — Animate On Scroll (пакет `aos`, `@types/aos`) |
| Качество кода | eslint (next/core-web-vitals), prettier             |

## Архитектура — слоистая

Зависимости направлены сверху вниз; снизу вверх и «через слой» не ходим:

```
app/ (маршруты)  →  components/sections  →  components/ui + hooks  →  lib
```

- **`app/`** — слой маршрутов: композиция секций + метаданные. Бизнес-логики и вёрстки секций здесь нет.
- **`components/sections/`** — секции лендинга: Hero, Features, Cards, Accounts, FAQ, Footer…
- **`components/ui/`** — презентационные примитивы: Button, Container, SectionTitle, Logo… Без запросов к API и без знаний о секциях.
- **`hooks/`** — переиспользуемые хуки.
- **`lib/`** — логика: API-клиент, форматтеры (денег, дат), константы, контент лендинга.
- **`types/`** — типы, включая контракты API бэкенда (синхронизируем вручную с OpenAPI-схемой FastAPI).

### Структура каталогов

```
frontend/
├── app/
│   ├── layout.tsx          # корневой layout: шрифты, AosProvider, metadata
│   ├── page.tsx            # лендинг = композиция секций
│   └── globals.css         # Tailwind + @theme — токены дизайн-системы
├── components/
│   ├── ui/                 # Button, Container, SectionTitle, ...
│   ├── sections/           # Hero, Features, Cards, Accounts, FAQ, Footer
│   └── AosProvider.tsx     # единственная инициализация AOS ('use client')
├── hooks/                  # useScrolled, useMediaQuery, ...
├── lib/
│   ├── api.ts              # единственная точка запросов к бэку
│   ├── format.ts           # форматтеры денег/дат
│   ├── constants.ts        # ссылки, контакты, конфиг AOS
│   └── content.ts          # тексты лендинга
├── types/
│   └── api.ts              # контракты API бэкенда
├── public/                 # изображения, иконки
└── next.config.ts
```

## Конвенции

### React / Next.js
- По умолчанию — серверные компоненты. `'use client'` только там, где есть интерактивность, хуки или инициализация AOS.
- AOS инициализируется **ровно один раз** — в `components/AosProvider.tsx` (`AOS.init()` на mount, `AOS.refresh()` после монтирования контента). В секциях `AOS.init` не вызывать.
- Анимации появления — декларативно через `data-aos="fade-up"` и т.п. на секциях/элементах, не императивным JS.
- Уважаем `prefers-reduced-motion`: AOS с `disable` по media query.
- Метаданные — через Metadata API в `layout.tsx` / `page.tsx`, руками `<head>` не собирать.
- Изображения — `next/image`; шрифты — `next/font` (переменная шрифта → CSS-переменная → токен Tailwind).
- Списки — по стабильному `key` (id из данных, не индекс массива).

### Стили
- Только Tailwind-классы. Inline `style` — исключение для реально динамических значений, с комментарием.
- Цвета/радиусы/шрифты — только дизайн-токены из `@theme` в `globals.css` (`brand-*`, `surface-*`, `font-*`). Новый цвет = новая запись в токенах, а не hex в классах.
- Mobile-first: базовые стили — мобильные, `sm:` / `md:` / `lg:` — расширения под большие экраны.
- Переиспользуемая обёртка контента — `components/ui/Container.tsx`; секции не задают max-width сами.
- Интерактивные элементы — с явными `hover:`/`focus-visible:` состояниями и доступными `aria`-атрибутами.

### Код
- Компоненты — `PascalCase.tsx`, один компонент — один файл. Хуки — `useXxx.ts`. Остальные модули `lib/` и `types/` — `camelCase.ts`.
- Props — `type XxxProps = { ... }` рядом с компонентом; типы не «any», `strict` проходит без подавлений.
- Тексты лендинга — в `lib/content.ts` (или константах секции), не размазывать строки по JSX.
- Запросы к бэку — только через `lib/api.ts` с базовым URL из `NEXT_PUBLIC_API_BASE_URL`. `fetch` напрямую в компонентах запрещён.
- Деньги на фронте — только отображение: через форматтер из `lib/format.ts` (на входе минорные единицы + валюта — как хранит бэкенд). Никакой денежной арифметики на фронте.
- Относительные импорты — `@/components/...` (алиас `@` → корень проекта).

### Команды разработчика
```bash
npm run dev         # запуск: http://localhost:3000
npm run lint        # eslint
npm run build       # production-сборка — обязательна перед пушем
npx tsc --noEmit    # проверка типов
```

## Definition of Done для задачи

1. `lint`, `tsc --noEmit`, `build` — зелёные.
2. Проверено на мобильной ширине и на десктопе.
3. Новые цвета/шрифты — через токены, не хардкодом.
4. Коммит по Conventional Commits: `feat(frontend): ...` / `fix(frontend): ...`.
