const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, '..', 'assets', 'img');
fs.mkdirSync(dir, { recursive: true });

const PAPER = '#e8e5de', ELECTRIC_BLUE = '#2589FF', GRAY = '#8b8880', LINE = '#2a2a2a', DIM = '#5c5a55';

const head = (id) => `<defs>
<linearGradient id="b${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#161616"/><stop offset="1" stop-color="#0b0b0b"/></linearGradient>
<pattern id="g${id}" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke="#1c1c1c"/></pattern>
<filter id="n${id}"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".05"/></feComponentTransfer></filter>
</defs>`;

const wrap = (id, body, label) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 640" width="1200" height="640" role="img" aria-label="${label}">
${head(id)}<rect width="1200" height="640" fill="url(#b${id})"/><rect width="1200" height="640" fill="url(#g${id})" opacity=".7"/>${body}<rect width="1200" height="640" filter="url(#n${id})" opacity=".5"/></svg>`;

const figs = {};

figs['fig-inflyaciya'] = wrap('fi1', `
<g stroke="${LINE}" stroke-width="1">
  <line x1="110" y1="80" x2="110" y2="520"/><line x1="110" y1="520" x2="1100" y2="520"/>
  <line x1="110" y1="400" x2="1100" y2="400" stroke-dasharray="2 10"/>
  <line x1="110" y1="280" x2="1100" y2="280" stroke-dasharray="2 10"/>
  <line x1="110" y1="160" x2="1100" y2="160" stroke-dasharray="2 10"/>
</g>
<path d="M140 150 C 380 210, 620 330, 900 470 L 1080 500" fill="none" stroke="${PAPER}" stroke-width="4"/>
<path d="M140 150 C 380 210, 620 330, 900 470 L 1080 500 L1080 520 L140 520 Z" fill="${PAPER}" opacity=".05"/>
<circle cx="1080" cy="500" r="9" fill="${ELECTRIC_BLUE}"/>
<g font-family="monospace" font-size="20" fill="${GRAY}">
  <text x="150" y="120">100%</text><text x="1080" y="470" text-anchor="end" fill="${ELECTRIC_BLUE}">меньше</text>
</g>
<text x="110" y="580" font-family="monospace" font-size="19" fill="${DIM}">СЕГОДНЯ</text>
<text x="1090" y="580" text-anchor="end" font-family="monospace" font-size="19" fill="${DIM}">ЧЕРЕЗ 10 ЛЕТ</text>
`, 'График снижения покупательной способности денег при инфляции');

figs['fig-ipoteka'] = wrap('fi2', `
<text x="110" y="120" font-family="monospace" font-size="20" fill="${GRAY}">ИЗ ЧЕГО СОСТОИТ ПЛАТЁЖ</text>
<g>
  <rect x="110" y="180" width="640" height="74" fill="${PAPER}" opacity=".85"/>
  <rect x="750" y="180" width="340" height="74" fill="${ELECTRIC_BLUE}"/>
  <text x="130" y="226" font-family="monospace" font-size="19" fill="#0b0b0b">ТЕЛО КРЕДИТА</text>
  <text x="770" y="226" font-family="monospace" font-size="19" fill="#0b0b0b">ПРОЦЕНТЫ</text>
</g>
<g font-family="monospace" fill="${GRAY}" font-size="18">
  <text x="110" y="310">Чем короче срок и больше взнос —</text>
  <text x="110" y="340">тем меньше переплата.</text>
  <text x="110" y="400" fill="${ELECTRIC_BLUE}">Досрочные платежи сначала гасят проценты,</text>
  <text x="110" y="430">поэтому уточняйте схему в договоре.</text>
</g>
<g stroke="${LINE}"><line x1="110" y1="480" x2="1090" y2="480"/></g>
<text x="110" y="530" font-family="monospace" font-size="16" fill="${DIM}">ПРИМЕР УСЛОВНЫЙ, НЕ РАСЧЁТ БАНКА</text>
`, 'Структура ипотечного платежа: тело кредита и проценты');

figs['fig-karta'] = wrap('fi3', `
<text x="110" y="110" font-family="monospace" font-size="20" fill="${GRAY}">ЛЬГОТНЫЙ ПЕРИОД</text>
<line x1="130" y1="300" x2="1090" y2="300" stroke="${LINE}" stroke-width="3"/>
<g fill="${PAPER}"><circle cx="200" cy="300" r="14"/><circle cx="560" cy="300" r="14"/><circle cx="860" cy="300" r="14"/><circle cx="1060" cy="300" r="14" fill="${ELECTRIC_BLUE}"/></g>
<g font-family="monospace" font-size="18" fill="${GRAY}">
  <text x="200" y="250" text-anchor="middle">ПОКУПКА</text>
  <text x="560" y="250" text-anchor="middle">ОТЧЁТНАЯ ДАТА</text>
  <text x="860" y="250" text-anchor="middle">ПЛАТЁЖ</text>
  <text x="1060" y="250" text-anchor="middle" fill="${ELECTRIC_BLUE}">ЛЬГОТА КОНЧАЕТСЯ</text>
  <text x="380" y="360" text-anchor="middle" fill="${ELECTRIC_BLUE}">0%</text>
</g>
<g font-family="monospace" font-size="17" fill="${DIM}">
  <text x="110" y="450">Если не вернуть долг до конца льготного периода,</text>
  <text x="110" y="480">проценты могут начислить за весь срок.</text>
</g>
`, 'Схема льготного периода кредитной карты');

figs['fig-vychet'] = wrap('fi4', `
<text x="110" y="100" font-family="monospace" font-size="20" fill="${GRAY}">ЛИМИТЫ ВЫЧЕТОВ</text>
<g font-family="monospace" font-size="18" fill="${PAPER}">
  <text x="110" y="190">Имущественный</text><text x="1090" y="190" text-anchor="end" fill="${ELECTRIC_BLUE}">до 2 млн ₽</text>
  <rect x="110" y="205" width="900" height="10" fill="${LINE}"/><rect x="110" y="205" width="760" height="10" fill="${PAPER}" opacity=".8"/>
  <text x="110" y="270">Проценты по ипотеке</text><text x="1090" y="270" text-anchor="end" fill="${ELECTRIC_BLUE}">до 3 млн ₽</text>
  <rect x="110" y="285" width="900" height="10" fill="${LINE}"/><rect x="110" y="285" width="880" height="10" fill="${PAPER}" opacity=".8"/>
  <text x="110" y="350">Социальный</text><text x="1090" y="350" text-anchor="end" fill="${ELECTRIC_BLUE}">до 150 тыс ₽</text>
  <rect x="110" y="365" width="900" height="10" fill="${LINE}"/><rect x="110" y="365" width="420" height="10" fill="${PAPER}" opacity=".8"/>
  <text x="110" y="430">ИИС</text><text x="1090" y="430" text-anchor="end" fill="${ELECTRIC_BLUE}">до 400 тыс ₽</text>
  <rect x="110" y="445" width="900" height="10" fill="${LINE}"/><rect x="110" y="445" width="520" height="10" fill="${PAPER}" opacity=".8"/>
</g>
<text x="110" y="530" font-family="monospace" font-size="16" fill="${DIM}">СУММЫ МОГУТ МЕНЯТЬСЯ — ПРОВЕРЯЙТЕ НК РФ И ФНС</text>
`, 'Лимиты основных налоговых вычетов');

figs['fig-samozanyatost'] = wrap('fi5', `
<g>
  <rect x="110" y="140" width="460" height="330" fill="none" stroke="${LINE}"/>
  <text x="140" y="215" font-family="monospace" font-size="18" fill="${GRAY}">ДОХОД ОТ ФИЗЛИЦ</text>
  <text x="140" y="320" font-family="monospace" font-size="96" fill="${ELECTRIC_BLUE}">6%</text>
  <text x="140" y="390" font-family="monospace" font-size="16" fill="${DIM}">налог с поступлений</text>
  <rect x="630" y="140" width="460" height="330" fill="none" stroke="${LINE}"/>
  <text x="660" y="215" font-family="monospace" font-size="18" fill="${GRAY}">ДОХОД ОТ ЮРЛИЦ</text>
  <text x="660" y="320" font-family="monospace" font-size="96" fill="${PAPER}">4%</text>
  <text x="660" y="390" font-family="monospace" font-size="16" fill="${DIM}">налог с поступлений</text>
</g>
<text x="110" y="540" font-family="monospace" font-size="17" fill="${DIM}">ЛИМИТ ДОХОДА — 2,4 МЛН ₽ В ГОД. СТАВКИ И ПРАВИЛА УТОЧНЯЙТЕ В ПРИЛОЖЕНИИ «МОЙ НАЛОГ».</text>
`, 'Ставки налога на профессиональный доход 6 и 4 процента');

figs['fig-strahovanie'] = wrap('fi6', `
<text x="110" y="100" font-family="monospace" font-size="20" fill="${GRAY}">РИСК И СТРАХОВАНИЕ</text>
<g font-family="monospace" font-size="17">
  <text x="110" y="175" fill="${DIM}">РЕДКИЙ, НО ДОРОГОЙ РИСК</text>
  <rect x="110" y="195" width="800" height="14" fill="${LINE}"/>
  <rect x="110" y="195" width="620" height="14" fill="${ELECTRIC_BLUE}" opacity=".9"/>
  <text x="930" y="207" fill="${ELECTRIC_BLUE}">СТРАХОВАТЬ</text>
  <text x="110" y="275" fill="${DIM}">ЧАСТЫЙ, НО МЕЛКИЙ РИСК</text>
  <rect x="110" y="295" width="800" height="14" fill="${LINE}"/>
  <rect x="110" y="295" width="120" height="14" fill="${PAPER}" opacity=".7"/>
  <text x="930" y="307" fill="${GRAY}">НЕ СТРАХОВАТЬ</text>
  <text x="110" y="375" fill="${DIM}">КАТАСТРОФИЧЕСКИЙ РИСК</text>
  <rect x="110" y="395" width="800" height="14" fill="${LINE}"/>
  <rect x="110" y="395" width="760" height="14" fill="${PAPER}" opacity=".75"/>
  <text x="930" y="407" fill="${PAPER}">ОБЯЗАТЕЛЬНО</text>
</g>
<text x="110" y="530" font-family="monospace" font-size="17" fill="${DIM}">СМЫСЛ СТРАХОВАНИЯ — ЗАЩИТИТЬ ОТ ТОГО, ЧТО ВЫ НЕ ПЕРЕЖИВЁТЕ ФИНАНСОВО.</text>
`, 'Матрица рисков: что стоит страховать');

figs['fig-nakopit'] = wrap('fi7', `
<text x="110" y="100" font-family="monospace" font-size="20" fill="${GRAY}">РЕГУЛЯРНЫЕ ВЗНОСЫ ПРОТИВ ОЖИДАНИЯ</text>
<g stroke="${LINE}"><line x1="110" y1="510" x2="1100" y2="510"/><line x1="110" y1="120" x2="110" y2="510"/></g>
<path d="M130 500 C 400 470, 700 330, 1080 150" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="4"/>
<path d="M130 500 C 500 480, 800 420, 1080 330" fill="none" stroke="${GRAY}" stroke-width="3" stroke-dasharray="6 8"/>
<g font-family="monospace" font-size="17">
  <text x="900" y="130" fill="${ELECTRIC_BLUE}">КАЖДЫЙ МЕСЯЦ</text>
  <text x="880" y="390" fill="${GRAY}">ЖДАТЬ «УДОБНОГО МОМЕНТА»</text>
  <text x="130" y="560" fill="${DIM}">ВРЕМЯ</text>
  <text x="110" y="80" fill="${DIM}">СУММА</text>
</g>
`, 'Рост накоплений при регулярных взносах');

figs['fig-vklad'] = wrap('fi8', `
<text x="110" y="100" font-family="monospace" font-size="20" fill="${GRAY}">ПРОСТОЙ ПРОЦЕНТ И КАПИТАЛИЗАЦИЯ</text>
<g font-family="monospace" font-size="17">
  <rect x="180" y="420" width="100" height="100" fill="${PAPER}" opacity=".55"/>
  <rect x="300" y="390" width="100" height="130" fill="${PAPER}" opacity=".6"/>
  <rect x="420" y="340" width="100" height="180" fill="${PAPER}" opacity=".7"/>
  <rect x="540" y="270" width="100" height="250" fill="${PAPER}" opacity=".8"/>
  <rect x="660" y="420" width="100" height="100" fill="${ELECTRIC_BLUE}" opacity=".55"/>
  <rect x="780" y="380" width="100" height="140" fill="${ELECTRIC_BLUE}" opacity=".7"/>
  <rect x="900" y="320" width="100" height="200" fill="${ELECTRIC_BLUE}" opacity=".85"/>
  <rect x="1020" y="240" width="100" height="280" fill="${ELECTRIC_BLUE}"/>
  <text x="180" y="560" fill="${GRAY}">БЕЗ КАПИТАЛИЗАЦИИ</text>
  <text x="660" y="560" fill="${ELECTRIC_BLUE}">С КАПИТАЛИЗАЦИЕЙ</text>
  <text x="110" y="80" fill="${DIM}">ДОХОД ПО ГОДАМ</text>
</g>
`, 'Сравнение простого процента и капитализации вклада');

figs['fig-dolgi'] = wrap('fi9', `
<text x="110" y="100" font-family="monospace" font-size="20" fill="${GRAY}">СНЕЖНЫЙ КОМ: ОТ БОЛЬШОГО ДОЛГА К МАЛОМУ</text>
<g>
  <rect x="120" y="170" width="120" height="320" fill="${PAPER}" opacity=".28"/>
  <rect x="280" y="210" width="120" height="280" fill="${PAPER}" opacity=".38"/>
  <rect x="440" y="260" width="120" height="230" fill="${PAPER}" opacity=".5"/>
  <rect x="600" y="310" width="120" height="180" fill="${PAPER}" opacity=".65"/>
  <rect x="760" y="370" width="120" height="120" fill="${PAPER}" opacity=".8"/>
  <rect x="920" y="430" width="120" height="60" fill="${ELECTRIC_BLUE}"/>
</g>
<g font-family="monospace" font-size="17" fill="${DIM}">
  <text x="120" y="540">ДОЛГ 1</text><text x="280" y="540">ДОЛГ 2</text><text x="440" y="540">ДОЛГ 3</text>
  <text x="600" y="540">ДОЛГ 4</text><text x="760" y="540">ДОЛГ 5</text><text x="920" y="540" fill="${ELECTRIC_BLUE}">СВОБОДА</text>
</g>
`, 'Схема погашения долгов от большего к меньшему');

figs['fig-portfel'] = wrap('fi10', `
<text x="110" y="100" font-family="monospace" font-size="20" fill="${GRAY}">ПРИМЕР РАСПРЕДЕЛЕНИЯ АКТИВОВ</text>
<g transform="translate(330 350)">
  <circle r="170" fill="none" stroke="${LINE}" stroke-width="46"/>
  <circle r="170" fill="none" stroke="${PAPER}" stroke-width="46" stroke-dasharray="640 1068" transform="rotate(-90)"/>
  <circle r="170" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="46" stroke-dasharray="320 1068" transform="rotate(54)"/>
  <circle r="170" fill="none" stroke="${DIM}" stroke-width="46" stroke-dasharray="108 1068" transform="rotate(162)"/>
  <text x="0" y="10" text-anchor="middle" font-family="monospace" font-size="34" fill="${PAPER}">100%</text>
</g>
<g font-family="monospace" font-size="18">
  <rect x="680" y="220" width="16" height="16" fill="${PAPER}"/><text x="715" y="235" fill="${GRAY}">АКЦИИ И ФОНДЫ — 60%</text>
  <rect x="680" y="280" width="16" height="16" fill="${ELECTRIC_BLUE}"/><text x="715" y="295" fill="${GRAY}">ОБЛИГАЦИИ — 30%</text>
  <rect x="680" y="340" width="16" height="16" fill="${DIM}"/><text x="715" y="355" fill="${GRAY}">ДЕНЬГИ — 10%</text>
  <text x="680" y="440" fill="${DIM}">ПРОПОРЦИЯ ЗАВИСИТ ОТ СРОКА</text>
  <text x="680" y="470" fill="${DIM}">И ТОЛЕРАНТНОСТИ К РИСКУ</text>
</g>
`, 'Пример распределения инвестиционного портфеля');

for (const [name, svg] of Object.entries(figs)) {
  fs.writeFileSync(path.join(dir, name + '.svg'), svg, 'utf8');
  console.log('wrote', name + '.svg');
}
