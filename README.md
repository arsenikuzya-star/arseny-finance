# Kuzyainvest — сайт о личных финансах

Рабочий проект финансового медиа для жителей России: понятные статьи, разборы и интерактивные инструменты о личных финансах, банковских продуктах, налогах и инвестициях.

- Сайт: https://kuzyainvest.ru
- Бренд: Kuzyainvest
- Владелец и автор: Арсений Кузнецов
- Хостинг: GitHub Pages
- Репозиторий: `arsenikuzya-star/arseny-finance`

## Цель

Создать полезное и вызывающее доверие финансовое медиа, которое:

- привлекает поисковый трафик за счёт глубоких ответов на реальные вопросы;
- помогает принимать финансовые решения с помощью примеров, расчётов и инструментов;
- открыто сообщает о партнёрских ссылках;
- постепенно становится устойчивым источником дохода.

## Текущее состояние (15 декабря 2026)

- Чистые URL без `.html`: 10 публичных страниц — главная `/`, `about/`, `contacts/`, `disclosure/`, `privacy/`, `404.html`, каталог `tools/`, `tools/credit-calculator/`, `articles/dosrochnoe-pogashenie-kredita/`, `articles/finansovaya-podushka/`. Старые `.html`-адреса сохранены как 6 редирект-заглушек.
- Инструменты: калькулятор кредита и досрочного погашения (`tools/credit-calculator/`); каталог — `tools/index.html`. Симулятор подушки снят с публикации.
- Статьи: «Досрочное погашение кредита: что выгоднее — срок или платёж» — `articles/dosrochnoe-pogashenie-kredita/index.html`; «Финансовая подушка: сколько денег держать на чёрный день и где хранить» — `articles/finansovaya-podushka/index.html`.
- Визуальный шаблон статьи: `templates/article.html` и разделы 13–14 документа `03 — Визуальный стиль и UX`; в статье есть оглавление `.article-toc`.
- На главной — интерактивный 3D-герой с частицами рыночного графика (`hero-3d.js`).
- Тёмный визуальный стиль с синим акцентом `#2589FF`, адаптивная вёрстка, поддержка `prefers-reduced-motion`.
- Метатеги, canonical, полный Open Graph с PNG-превью 1200×630, JSON-LD, `sitemap.xml` (9 URL), `robots.txt`, иконки сайта и `site.webmanifest`.
- Яндекс Метрика `114938252` на всех 10 публичных страницах; события `partner_click`, `tool_open`, `tool_calculate` отправляются из кода.
- Права подтверждены в Яндекс Вебмастере, Google Search Console и Яндекс Дистрибуции; после перехода на чистые URL нужно заново отправить sitemap, индексация ожидается.
- Связь с автором — только Telegram @kuzyainv (`https://t.me/kuzyainv`); почта и форма подписки удалены.
- Партнёрские ссылки не подключены.
- Запущен аудит сайта на соответствие законодательству РФ (результаты ожидаются).

## Документация

Полная база знаний — в `Kuzyainvest_Docs/`. Начните с `00 — Главный документ проекта.md` и `07 — Текущий статус и следующие задачи.md`.

Краткие правила и чек-листы для работы — в `AGENTS.md`.

Старые документы, скрипты и ассеты — в `archive/` (не руководство, см. `archive/README.md`).

## Структура

- `index.html` — главная страница.
- `about/`, `contacts/`, `disclosure/`, `privacy/` — служебные страницы (папки с `index.html`).
- `tools/index.html` — каталог инструментов.
- `tools/credit-calculator/` — калькулятор кредита (HTML + JS рядом).
- `articles/<slug>/index.html` — статьи; `templates/article.html` — каркас статьи.
- `assets/img/` — SVG-обложки, иллюстрации, карточка, PNG-превью 1200×630 для Open Graph.
- `styles.css`, `app.js`, `hero-3d.js` — стили и интерактив.
- `favicon.svg`, `favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `site.webmanifest` — иконки и manifest.
- `sitemap.xml`, `robots.txt`, `404.html`, `CNAME`, `.nojekyll` — техническая база.
- `tools/qa.js` — автоматическая проверка (`node tools/qa.js`).
- `tools/make-early-repayment-art.py`, `tools/make-emergency-fund-art.py`, `tools/make-brand-icons.py` — генераторы графики и иконок.
- `*.html` в корне и в подпапках (`about.html`, `tools/credit-calculator.html` и т. п.) — редирект-заглушки старых адресов, не удалять до завершения переобхода.
- `Kuzyainvest_Docs/` — проектная документация; `archive/` — архив.

## Деплой

Изменения вносятся в ветку `main`, проверяются (`node tools/qa.js`, `node --check` для JS) и отправляются в `origin`. GitHub Pages публикует обновление автоматически. После отправки проверяется живой URL.
