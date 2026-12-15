const fs = require('fs');
const path = require('path');
const root = path.join(__dirname, '..', 'articles');
const links = {
  'lichnyj-byudzhet.html': [
    ['finansovaya-podushka.html', 'Финансовая подушка: сколько нужно'],
    ['pravilo-50-30-20.html', 'Правило 50/30/20: работает ли оно'],
  ],
  'finansovaya-podushka.html': [
    ['kak-vybrat-vklad.html', 'Как выбрать вклад: что важно кроме ставки'],
    ['lichnyj-byudzhet.html', 'Как начать вести личный бюджет'],
  ],
  'debetovaya-ili-kreditnaya-karta.html': [
    ['kreditnaya-istoriya.html', 'Кредитная история: что её портит'],
    ['finansovaya-bezopasnost.html', 'Как распознать финансовое мошенничество'],
  ],
  'pervaya-investiciya.html': [
    ['finansovaya-podushka.html', 'Финансовая подушка: сколько нужно'],
    ['finansovaya-bezopasnost.html', 'Финансовая безопасность'],
  ],
  'finansovaya-bezopasnost.html': [
    ['kreditnaya-istoriya.html', 'Кредитная история: что её портит'],
    ['debetovaya-ili-kreditnaya-karta.html', 'Дебетовая или кредитная карта'],
  ],
};
for (const [file, items] of Object.entries(links)) {
  const p = path.join(root, file);
  let html = fs.readFileSync(p, 'utf8');
  if (html.includes('article-related')) { console.log('skip:', file); continue; }
  const anchors = items.map(([f, t]) => `<a href="${f}">${t} ↗</a>`).join('');
  const nav = `<nav class="article-related"><p class="eyebrow">Читайте также</p>${anchors}</nav>`;
  html = html.replace('</main>', nav + '</main>');
  fs.writeFileSync(p, html, 'utf8');
  console.log('linked:', file);
}
