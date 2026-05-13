# Vellum Construction — Premium Landing Page

## Стек
- **Vite + React 18** (JavaScript, без TS)
- **Tailwind CSS v3**
- **Framer Motion** (анимации скролла, hover)
- **Lucide React** (общие иконки: phone, mail, map-pin, arrow-right)
- **Google Fonts** через `<link>` в index.html: Playfair Display, Lora, Inter

Папка: `c:\Users\Asmodeus\claude\port\vellum-construction\`

## Структура проекта
```
vellum-construction/
├── public/
│   └── images/
│       ├── README.md            ← инструкция Сенпаю какие фото нужны
│       ├── hero.jpg             ← главная картинка (плейсхолдер пока)
│       └── portfolio/
│           ├── 01-serra.jpg
│           ├── 02-lake.jpg
│           ├── 03-oka.jpg
│           ├── 04-bruta.jpg
│           ├── 05-pavilion.jpg
│           └── 06-forest.jpg
├── src/
│   ├── components/
│   │   ├── Layout.jsx
│   │   ├── Navbar.jsx
│   │   ├── Hero.jsx
│   │   ├── Philosophy.jsx
│   │   ├── Portfolio.jsx
│   │   ├── Services.jsx
│   │   ├── Footer.jsx
│   │   ├── GhostButton.jsx
│   │   └── icons/
│   │       ├── VkIcon.jsx
│   │       ├── OkIcon.jsx
│   │       └── MaxIcon.jsx
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css                ← @tailwind base/components/utilities
├── tailwind.config.js
├── postcss.config.js
├── vite.config.js
├── index.html
├── package.json
└── .gitignore
```

## Дизайн-токены (tailwind.config.js)
```js
colors: {
  bg:     '#FAF9F6',  // off-white
  beige:  '#F5F5DC',  // accents/sections
  umber:  '#4A4238',  // text/borders
}
fontFamily: {
  display: ['"Playfair Display"', 'serif'],   // H1/H2
  serif:   ['Lora', 'serif'],                 // body
  sans:    ['Inter', 'sans-serif'],           // UI
}
```
Тонкие линии: `border-[0.5px] border-umber/20` (через произвольные значения Tailwind).

## Контент (русский)

**Бренд** — `Vellum Construction` (латиницей, оставляем).

**Навигация:** Философия · Проекты · Услуги · Контакты

**Hero:**
- H1: «Архитектура тишины»
- Sub: «Проектируем и строим частные резиденции с фокусом на свет и структуру.»
- CTA: «Наши проекты» (ghost-кнопка)
- Лейаут: full-screen (h-screen min-h-[700px]). На десктопе — текст слева 40%, картинка справа 60%. На мобиле — стек.

**Philosophy:**
- Eyebrow: «ФИЛОСОФИЯ»
- H2: «Холст для вашей жизни»
- Текст: «Мы не просто заливаем фундаменты. Мы создаём холст для вашей жизни. В мире шума мы выбираем эстетику пустоты и честность материалов.»

**Portfolio — 6 проектов** (асимметричная сетка, разные aspect ratios, широкие margin'ы):
1. **Villa Serra** — Комо, Италия, 2024 (aspect-[4/5], col-span-7)
2. **Дом у озера** — Карелия, 2023 (aspect-[3/4], col-span-5, offset top)
3. **Резиденция Ока** — Подмосковье, 2024 (aspect-[16/10], col-span-8)
4. **Casa Bruta** — Лиссабон, 2023 (aspect-[1/1], col-span-4)
5. **Павильон** — Светлогорск, 2024 (aspect-[3/2], col-span-6)
6. **Лесной дом** — Истра, 2025 (aspect-[4/5], col-span-6)

При hover: масштаб картинки 1.03 + появление подписи снизу.

**Services** — минималистичный список, разделители 0.5px:
- 01 — Проектирование
- 02 — Реализация
- 03 — Ландшафт

**Footer (2 колонки):**
- Контакты: `Vellum@Construction.com` · `+7 (919) 777-22-21` · `улица Разведчика Абеля, 9к2`
- Соцсети: Max · ВК · Одноклассники (кастомные SVG, т.к. в Lucide их нет)
- Внизу: © 2026 Vellum Construction

## Анимации (Framer Motion)
- `fade-in-up` (opacity 0→1, y 24→0, duration 0.8) на каждой секции при попадании в viewport (`whileInView`, `viewport={{ once: true, margin: '-100px' }}`)
- Hero — staggered: H1 → Sub → CTA с задержкой 0.15s между ними
- Portfolio — каждая карточка с задержкой по индексу
- Smooth scroll для якорей `#philosophy`, `#projects`, `#services`, `#contact` через `scroll-behavior: smooth` в CSS

## Кнопки
`<GhostButton>` — компонент:
- `border-[0.5px] border-umber`, `bg-transparent`, `text-umber`, `font-sans`
- `px-8 py-4`, uppercase, `tracking-[0.15em]`, `text-sm`
- hover: `bg-beige`, transition 400ms ease

## Адаптив
- Desktop ≥1024: вся щедрость, py-32, gap-24
- Tablet 768–1024: py-24, gap-16
- Mobile <768: py-20, gap-12, hero — стек, портфолио — одна колонка

## Иконки соцсетей
В Lucide нет ВК/ОК/Max. Делаю кастомные SVG-компоненты:
- `VkIcon` — стилизованная буква "В" в круге (минималистично, под стилистику)
- `OkIcon` — буква "О"
- `MaxIcon` — буква "М"

Все 24×24, `currentColor`, чтобы наследовали цвет текста.

## Что Сенпай скидывает (public/images/README.md)
Опишу подробно:
- `hero.jpg` — горизонтальная архитектура, минимализм, 1920×1280, лучше холодные/нейтральные тона, бетон/дерево/стекло
- `portfolio/01-serra.jpg` — портретное (4:5), 1200×1500, фасад виллы
- … и т.д. для каждого, с указанием аспекта и предпочтений по сюжету

Пока картинок нет — в коде ставлю CSS-плейсхолдеры (`bg-umber/10` с тонкой рамкой и подписью имени файла), чтобы вёрстка не ломалась.

## Шаги выполнения
1. `npm create vite@latest vellum-construction -- --template react` (JS)
2. `cd vellum-construction && npm install`
3. `npm install -D tailwindcss postcss autoprefixer && npx tailwindcss init -p`
4. `npm install framer-motion lucide-react`
5. Настроить `tailwind.config.js` (цвета, шрифты, content)
6. Подключить шрифты в `index.html` через `<link>` (preconnect + display=swap)
7. Очистить дефолтный CSS, прописать `@tailwind` директивы + базовые стили
8. Написать все компоненты по списку выше
9. Написать `public/images/README.md` с инструкциями
10. `npm run build` — проверить что билд проходит
11. (опционально) `npm run dev` в фоне — Сенпай открывает `localhost:5173` и смотрит глазами

## Self-check после сборки
- [ ] `npm run build` без ошибок
- [ ] Никакого хардкода секретов
- [ ] Цвета строго из палитры (#FAF9F6, #F5F5DC, #4A4238)
- [ ] Шрифты подключены и применяются (Playfair на H1/H2, Lora body, Inter UI)
- [ ] Тонкие 0.5px разделители на месте
- [ ] Никаких клише: жёлтого, касок, кранов
- [ ] Адаптив: проверить через `npm run dev` на breakpoints
- [ ] ESLint без ошибок

## Что НЕ делаю
- Не настраиваю CI/CD
- Не пишу тесты (бриф их не просит)
- Не делаю формы с реальной отправкой (если нужна форма — добавлю как маркап без бэка)
- Не интегрирую CMS/i18n
