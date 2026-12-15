const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, '..', 'assets', 'img');
const PAPER = '#e8e5de', ELECTRIC_BLUE = '#2589FF', GRAY = '#8b8880', LINE = '#2a2a2a', DIM = '#5c5a55';
const head = (id) => `<defs>
<linearGradient id="b${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#161616"/><stop offset="1" stop-color="#0b0b0b"/></linearGradient>
<pattern id="g${id}" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke="#1c1c1c"/></pattern>
<filter id="n${id}"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".05"/></feComponentTransfer></filter>
</defs>`;
const wrap = (id, body, label) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 640" width="1200" height="640" role="img" aria-label="${label}">
${head(id)}<rect width="1200" height="640" fill="url(#b${id})"/><rect width="1200" height="640" fill="url(#g${id})" opacity=".7"/>${body}<rect width="1200" height="640" filter="url(#n${id})" opacity=".5"/></svg>`;

const figs = {};

figs['fig-budget'] = wrap('fb1', `
<text x="110" y="100" font-family="monospace" font-size="20" fill="${GRAY}">ДОХОД → РАСХОДЫ → РЕЗЕРВ</text>
<g>
  <rect x="110" y="170" width="280" height="250" fill="none" stroke="${PAPER}" stroke-width="2"/>
  <text x="140" y="215" font-family="monospace" font-size="17" fill="${GRAY}">ДОХОД</text>
  <text x="140" y="300" font-family="monospace" font-size="64" fill="${ELECTRIC_BLUE}">100%</text>
  <path d="M410 295 L500 295" stroke="${ELECTRIC_BLUE}" stroke-width="2"/><path d="M490 287 L502 295 L490 303" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="2"/>
  <rect x="520" y="170" width="280" height="250" fill="none" stroke="${PAPER}" stroke-width="2"/>
  <text x="550" y="215" font-family="monospace" font-size="17" fill="${GRAY}">ОБЯЗАТЕЛЬНОЕ</text>
  <rect x="550" y="250" width="220" height="14" fill="${PAPER}" opacity=".8"/><text x="550" y="300" font-family="monospace" font-size="22" fill="${PAPER}">50–60%</text>
  <text x="550" y="345" font-family="monospace" font-size="13" fill="${DIM}">ЖИЛЬЁ, ЕДА, ТРАНСПОРТ</text>
  <rect x="830" y="170" width="280" height="250" fill="none" stroke="${PAPER}" stroke-width="2"/>
  <text x="860" y="215" font-family="monospace" font-size="17" fill="${GRAY}">ГИБКОЕ</text>
  <rect x="860" y="250" width="120" height="14" fill="${PAPER}" opacity=".5"/><text x="860" y="300" font-family="monospace" font-size="22" fill="${PAPER}">20–30%</text>
  <text x="860" y="345" font-family="monospace" font-size="13" fill="${DIM}">ЖЕЛАНИЯ И СВОБОДА</text>
</g>
<rect x="110" y="470" width="1000" height="70" fill="${ELECTRIC_BLUE}" opacity=".9"/>
<text x="140" y="515" font-family="monospace" font-size="18" fill="#0b0b0b">РЕЗЕРВ И НАКОПЛЕНИЯ — ОТДЕЛЬНАЯ СТРОКА, А НЕ ОСТАТОК</text>
`, 'Схема личного бюджета: доход, обязательные расходы, гибкие траты и резерв');

figs['fig-risk'] = wrap('fb2', `
<text x="110" y="100" font-family="monospace" font-size="20" fill="${GRAY}">КРАСНЫЕ ФЛАГИ</text>
<g font-family="monospace" font-size="19" fill="${PAPER}">
  <g><circle cx="140" cy="180" r="8" fill="${ELECTRIC_BLUE}"/><text x="175" y="187">Обещают гарантированную доходность выше рынка</text></g>
  <g><circle cx="140" cy="250" r="8" fill="${ELECTRIC_BLUE}"/><text x="175" y="257">Торопят и не дают времени подумать</text></g>
  <g><circle cx="140" cy="320" r="8" fill="${ELECTRIC_BLUE}"/><text x="175" y="327">Просят перевести деньги на «безопасный счёт»</text></g>
  <g><circle cx="140" cy="390" r="8" fill="${ELECTRIC_BLUE}"/><text x="175" y="397">Требуют код из СМС или доступ к приложению</text></g>
  <g><circle cx="140" cy="460" r="8" fill="${ELECTRIC_BLUE}"/><text x="175" y="467">Присылают ссылку на «официальный» сайт</text></g>
</g>
<g transform="translate(980 300)">
  <path d="M0 -150 L130 -100 V40 C130 130 60 180 0 210 C-60 180 -130 130 -130 40 V-100 Z" fill="none" stroke="${PAPER}" stroke-width="3"/>
  <path d="M-45 30 L-10 65 L55 -10" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="8"/>
</g>
`, 'Красные флаги финансового мошенничества');

figs['fig-history'] = wrap('fb3', `
<text x="110" y="100" font-family="monospace" font-size="20" fill="${GRAY}">ИСТОРИЯ ПЛАТЕЖЕЙ</text>
<line x1="130" y1="260" x2="1090" y2="260" stroke="${LINE}" stroke-width="3"/>
<g>
  <circle cx="200" cy="260" r="15" fill="${PAPER}"/><circle cx="380" cy="260" r="15" fill="${PAPER}"/><circle cx="560" cy="260" r="15" fill="${PAPER}"/>
  <circle cx="740" cy="260" r="15" fill="${PAPER}"/><circle cx="920" cy="260" r="15" fill="${ELECTRIC_BLUE}"/>
  <text x="200" y="320" text-anchor="middle" font-family="monospace" font-size="15" fill="${GRAY}">ВОВРЕМЯ</text>
  <text x="380" y="320" text-anchor="middle" font-family="monospace" font-size="15" fill="${GRAY}">ВОВРЕМЯ</text>
  <text x="560" y="320" text-anchor="middle" font-family="monospace" font-size="15" fill="${GRAY}">ВОВРЕМЯ</text>
  <text x="740" y="320" text-anchor="middle" font-family="monospace" font-size="15" fill="${GRAY}">ВОВРЕМЯ</text>
  <text x="920" y="320" text-anchor="middle" font-family="monospace" font-size="15" fill="${ELECTRIC_BLUE}">ПРОСРОЧКА</text>
</g>
<text x="110" y="440" font-family="monospace" font-size="18" fill="${PAPER}">Даже одна просрочка остаётся в отчёте и влияет на решение банка.</text>
<text x="110" y="480" font-family="monospace" font-size="16" fill="${DIM}">ПРОВЕРЯЙТЕ ОТЧЁТЫ БКИ И ИСПРАВЛЯЙТЕ ОШИБКИ.</text>
`, 'Кредитная история: платежи и просрочка');

figs['fig-503020'] = wrap('fb4', `
<text x="110" y="100" font-family="monospace" font-size="20" fill="${GRAY}">ПРАВИЛО 50 / 30 / 20</text>
<g>
  <rect x="110" y="170" width="500" height="110" fill="${PAPER}" opacity=".85"/>
  <text x="140" y="235" font-family="monospace" font-size="22" fill="#0b0b0b">50% ОБЯЗАТЕЛЬНОЕ</text>
  <rect x="610" y="170" width="300" height="110" fill="${PAPER}" opacity=".45"/>
  <text x="635" y="235" font-family="monospace" font-size="22" fill="#0b0b0b">30% ЖЕЛАНИЯ</text>
  <rect x="910" y="170" width="200" height="110" fill="${ELECTRIC_BLUE}"/>
  <text x="935" y="235" font-family="monospace" font-size="22" fill="#0b0b0b">20%</text>
</g>
<g font-family="monospace" font-size="17" fill="${GRAY}">
  <text x="110" y="360">Пропорция — ориентир, а не закон.</text>
  <text x="110" y="395">Если обязательные расходы выше 50%,</text>
  <text x="110" y="430">схему адаптируют под реальность.</text>
</g>
<text x="110" y="520" font-family="monospace" font-size="16" fill="${DIM}">ГЛАВНОЕ — КОНТРОЛЬ СТРУКТУРЫ, А НЕ ИДЕАЛЬНЫЕ ПРОЦЕНТЫ.</text>
`, 'Правило 50/30/20: распределение дохода');

for (const [name, svg] of Object.entries(figs)) {
  fs.writeFileSync(path.join(dir, name + '.svg'), svg, 'utf8');
  console.log('wrote', name + '.svg');
}
