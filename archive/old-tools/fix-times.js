const fs = require('fs');
const p = 'index.html';
let s = fs.readFileSync(p, 'utf8');
const map = {
  'lichnyj-byudzhet.html': '2 мин',
  'finansovaya-podushka.html': '2 мин',
  'debetovaya-ili-kreditnaya-karta.html': '2 мин',
  'pervaya-investiciya.html': '2 мин',
  'finansovaya-bezopasnost.html': '2 мин',
  'kak-vybrat-vklad.html': '3 мин',
  'kreditnaya-istoriya.html': '3 мин',
  'pravilo-50-30-20.html': '3 мин',
};
for (const [f, t] of Object.entries(map)) {
  const marker = `articles/${f}"`;
  const i = s.indexOf(marker);
  if (i < 0) { console.log('MISS', f); continue; }
  const ts = s.lastIndexOf('<time>', i);
  const te = s.indexOf('</time>', ts);
  s = s.slice(0, ts + 6) + t + s.slice(te);
  console.log(f, 'ok');
}
fs.writeFileSync(p, s, 'utf8');
