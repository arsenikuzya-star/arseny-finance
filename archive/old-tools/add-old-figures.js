const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, '..', 'articles');

const items = {
  'lichnyj-byudzhet.html': {
    fig: 'fig-budget', alt: 'Схема личного бюджета: доход, обязательные расходы, гибкие траты и резерв',
    cap: 'Бюджет — это структура, а не запрет на траты', index: 1,
  },
  'finansovaya-podushka.html': {
    fig: 'fig-nakopit', alt: 'График роста накоплений',
    cap: 'Резерв растёт постепенно: важна регулярность, а не идеальная сумма', index: 1,
  },
  'debetovaya-ili-kreditnaya-karta.html': {
    fig: 'fig-karta', alt: 'Схема льготного периода кредитной карты',
    cap: 'У кредитки есть отчётная дата и дата платежа — их нельзя путать', index: 1,
  },
  'pervaya-investiciya.html': {
    fig: 'fig-portfel', alt: 'Пример распределения инвестиционного портфеля',
    cap: 'Портфель начинается с распределения, а не с выбора одной бумаги', index: 1,
  },
  'finansovaya-bezopasnost.html': {
    fig: 'fig-risk', alt: 'Красные флаги финансового мошенничества',
    cap: 'Пять сигналов, при которых разговор лучше прекратить', index: 1,
  },
  'kak-vybrat-vklad.html': {
    fig: 'fig-vklad', alt: 'Сравнение простого процента и капитализации',
    cap: 'Капитализация увеличивает доход, но важна и ставка, и срок', index: 1,
  },
  'kreditnaya-istoriya.html': {
    fig: 'fig-history', alt: 'История платежей и просрочка',
    cap: 'Одна просрочка остаётся в отчёте и влияет на решение банка', index: 1,
  },
  'pravilo-50-30-20.html': {
    fig: 'fig-503020', alt: 'Правило 50/30/20: распределение дохода',
    cap: 'Пропорция — ориентир; её можно адаптировать под реальные расходы', index: 1,
  },
};

const byline = '<div class="article-byline"><span>Автор: <b>Арсений Кузнецов</b></span><span>Обновлено: декабрь 2026</span><span>Проверено по официальным источникам</span></div>';

for (const [file, item] of Object.entries(items)) {
  const p = path.join(dir, file);
  let html = fs.readFileSync(p, 'utf8');
  let changed = false;

  if (!html.includes('article-byline')) {
    html = html.replace(/(<p class="article-lead">[\s\S]*?<\/p>)/, '$1' + byline);
    changed = true;
  }

  if (!html.includes(item.fig)) {
    const matches = [...html.matchAll(/<h2>/g)];
    const target = matches[item.index] || matches[0];
    if (target) {
      const figure = `<figure class="article-figure"><img src="../assets/img/${item.fig}.svg" alt="${item.alt}" width="1200" height="640" loading="lazy"><figcaption>${item.cap}</figcaption></figure>`;
      html = html.slice(0, target.index) + figure + html.slice(target.index);
      changed = true;
    }
  }

  if (changed) {
    fs.writeFileSync(p, html, 'utf8');
    console.log('updated', file);
  } else {
    console.log('skip', file);
  }
}
