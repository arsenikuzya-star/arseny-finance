const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, '..', 'assets', 'img');
fs.mkdirSync(dir, { recursive: true });

const INK = '#0d0d0d';
const PAPER = '#e8e5de';
const ELECTRIC_BLUE = '#2589FF';
const GRAY = '#8b8880';
const LINE = '#2a2a2a';

const defs = (id) => `
<defs>
  <linearGradient id="bg${id}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#171717"/><stop offset=".55" stop-color="#0e0e0e"/><stop offset="1" stop-color="#080808"/>
  </linearGradient>
  <radialGradient id="glow${id}" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#3a3a3a" stop-opacity=".55"/><stop offset="1" stop-color="#3a3a3a" stop-opacity="0"/>
  </radialGradient>
  <pattern id="grid${id}" width="80" height="80" patternUnits="userSpaceOnUse">
    <path d="M80 0H0V80" fill="none" stroke="#1c1c1c" stroke-width="1"/>
  </pattern>
  <filter id="grain${id}">
    <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" stitchTiles="stitch"/>
    <feColorMatrix type="saturate" values="0"/>
    <feComponentTransfer><feFuncA type="linear" slope=".09"/></feComponentTransfer>
  </filter>
  <filter id="blur${id}"><feGaussianBlur stdDeviation="26"/></filter>
</defs>`;

function frame(id, body, label) {
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900" role="img" aria-label="${label}">
${defs(id)}
<rect width="1600" height="900" fill="url(#bg${id})"/>
<rect width="1600" height="900" fill="url(#grid${id})" opacity=".7"/>
${body}
<rect width="1600" height="900" filter="url(#grain${id})" opacity=".55"/>
</svg>`;
}

const art = {};

art['hero-inflyaciya'] = frame('inf', `
<circle cx="1180" cy="330" r="420" fill="url(#glowinf)"/>
<g opacity=".5" stroke="${GRAY}" fill="none">
  <circle cx="1180" cy="330" r="300" stroke-width="1"/>
  <circle cx="1180" cy="330" r="220" stroke-width="1" stroke-dasharray="3 9"/>
</g>
<g>
  <rect x="290" y="230" width="720" height="26" fill="${PAPER}" opacity=".9"/>
  <rect x="330" y="296" width="640" height="26" fill="${PAPER}" opacity=".72"/>
  <rect x="372" y="362" width="556" height="26" fill="${PAPER}" opacity=".55"/>
  <rect x="414" y="428" width="472" height="26" fill="${PAPER}" opacity=".4"/>
  <rect x="456" y="494" width="388" height="26" fill="${PAPER}" opacity=".28"/>
</g>
<g fill="${PAPER}" opacity=".55">
  <circle cx="470" cy="610" r="7"/><circle cx="540" cy="650" r="5"/><circle cx="620" cy="618" r="6"/>
  <circle cx="700" cy="668" r="4"/><circle cx="760" cy="640" r="7"/><circle cx="840" cy="690" r="4"/>
  <circle cx="900" cy="650" r="5"/><circle cx="960" cy="712" r="3"/><circle cx="1020" cy="676" r="4"/>
  <circle cx="1080" cy="730" r="3"/><circle cx="1130" cy="700" r="2.5"/>
</g>
<circle cx="1180" cy="330" r="128" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="2"/>
<circle cx="1180" cy="330" r="100" fill="${ELECTRIC_BLUE}" opacity=".08"/>
<text x="1180" y="352" text-anchor="middle" font-family="monospace" font-size="58" fill="${ELECTRIC_BLUE}">−15%</text>
<text x="304" y="190" font-family="monospace" font-size="22" letter-spacing="6" fill="${GRAY}">ПОКУПАТЕЛЬНАЯ СПОСОБНОСТЬ</text>
<line x1="290" y1="742" x2="1310" y2="742" stroke="${LINE}" stroke-width="2"/>
`, 'Инфляция: покупательная способность денег снижается');

art['hero-ipoteka'] = frame('ipo', `
<circle cx="520" cy="430" r="360" fill="url(#glowipo)"/>
<g transform="translate(560 190)">
  <path d="M0 300 L330 110 L660 300" fill="none" stroke="${PAPER}" stroke-width="3" stroke-linejoin="round"/>
  <path d="M60 300 L60 620 L600 620 L600 300" fill="#121212" stroke="${PAPER}" stroke-width="3"/>
  <path d="M0 300 L330 110 L660 300 L600 350 L330 190 L60 350 Z" fill="#1c1c1c" opacity=".8"/>
  <rect x="430" y="420" width="120" height="200" fill="${ELECTRIC_BLUE}" opacity=".85"/>
  <rect x="110" y="400" width="120" height="100" fill="none" stroke="${GRAY}" stroke-width="2"/>
  <line x1="170" y1="400" x2="170" y2="500" stroke="${GRAY}" stroke-width="2"/>
  <line x1="110" y1="450" x2="230" y2="450" stroke="${GRAY}" stroke-width="2"/>
  <rect x="330" y="0" width="1" height="120" stroke="${GRAY}"/>
</g>
<g font-family="monospace" fill="${GRAY}" font-size="20" letter-spacing="4">
  <text x="130" y="170">ИПОТЕКА</text><text x="130" y="202" fill="${ELECTRIC_BLUE}">2026</text>
</g>
<g stroke="${LINE}" stroke-width="2">
  <line x1="120" y1="760" x2="1480" y2="760"/>
  <line x1="120" y1="700" x2="1480" y2="700" stroke-dasharray="2 12"/>
</g>
`, 'Ипотека: дом и финансовая нагрузка');

art['hero-kreditnaya-karta'] = frame('krd', `
<circle cx="1090" cy="430" r="380" fill="url(#glowkrd)"/>
<g transform="translate(800 450) rotate(-13)">
  <rect x="-360" y="-215" width="720" height="430" rx="34" fill="#141414" stroke="${PAPER}" stroke-width="2"/>
  <rect x="-360" y="-215" width="720" height="430" rx="34" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="1" opacity=".35"/>
  <rect x="-310" y="-120" width="96" height="72" rx="10" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="2"/>
  <g stroke="${GRAY}" stroke-width="2" opacity=".8">
    <line x1="210" y1="-150" x2="290" y2="-150"/>
    <line x1="210" y1="-130" x2="290" y2="-130"/>
    <line x1="210" y1="-110" x2="290" y2="-110"/>
  </g>
  <g fill="${PAPER}" opacity=".75">
    <circle cx="-280" cy="60" r="8"/><circle cx="-240" cy="60" r="8"/><circle cx="-200" cy="60" r="8"/><circle cx="-160" cy="60" r="8"/>
    <circle cx="-110" cy="60" r="8"/><circle cx="-70" cy="60" r="8"/><circle cx="-30" cy="60" r="8"/><circle cx="10" cy="60" r="8"/>
  </g>
  <text x="-280" y="150" font-family="monospace" font-size="26" letter-spacing="5" fill="${GRAY}">•••• 2026</text>
  <rect x="-360" y="190" width="720" height="25" fill="${ELECTRIC_BLUE}" opacity=".9"/>
</g>
<g stroke="${PAPER}" opacity=".18" fill="none" stroke-width="1">
  <path d="M120 640 C 380 520, 520 700, 760 600"/>
  <path d="M120 700 C 400 600, 560 760, 800 660"/>
</g>
<text x="120" y="170" font-family="monospace" font-size="20" letter-spacing="5" fill="${GRAY}">КРЕДИТНАЯ КАРТА / ЛЬГОТНЫЙ ПЕРИОД</text>
`, 'Кредитная карта с льготным периодом');

art['hero-nalogovyj-vychet'] = frame('nal', `
<circle cx="430" cy="380" r="320" fill="url(#glownal)"/>
<g transform="translate(300 170) rotate(-5)">
  <rect x="0" y="0" width="620" height="470" fill="#151515" stroke="${PAPER}" stroke-width="2"/>
  <rect x="60" y="70" width="300" height="14" fill="${PAPER}" opacity=".7"/>
  <rect x="60" y="112" width="420" height="10" fill="${GRAY}" opacity=".5"/>
  <rect x="60" y="140" width="360" height="10" fill="${GRAY}" opacity=".4"/>
  <rect x="60" y="168" width="390" height="10" fill="${GRAY}" opacity=".35"/>
  <rect x="60" y="228" width="220" height="10" fill="${GRAY}" opacity=".45"/>
  <rect x="60" y="256" width="300" height="10" fill="${GRAY}" opacity=".35"/>
  <rect x="60" y="316" width="180" height="10" fill="${GRAY}" opacity=".4"/>
  <rect x="60" y="352" width="480" height="1" fill="${LINE}"/>
  <rect x="60" y="392" width="260" height="16" fill="${ELECTRIC_BLUE}" opacity=".85"/>
</g>
<g transform="translate(1010 250)">
  <circle cx="0" cy="0" r="170" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="3"/>
  <circle cx="0" cy="0" r="140" fill="${ELECTRIC_BLUE}" opacity=".07"/>
  <text x="0" y="26" text-anchor="middle" font-family="monospace" font-size="86" fill="${ELECTRIC_BLUE}">13%</text>
  <text x="0" y="78" text-anchor="middle" font-family="monospace" font-size="18" letter-spacing="4" fill="${GRAY}">ВОЗВРАТ</text>
</g>
<text x="120" y="790" font-family="monospace" font-size="20" letter-spacing="5" fill="${GRAY}">НАЛОГОВЫЙ ВЫЧЕТ / ДОКУМЕНТЫ</text>
`, 'Налоговый вычет: документы и возврат 13 процентов');

art['hero-samozanyatost'] = frame('smz', `
<circle cx="1180" cy="470" r="400" fill="url(#glowsmz)"/>
<g transform="translate(1010 150)">
  <rect x="-170" y="0" width="340" height="620" rx="46" fill="#111" stroke="${PAPER}" stroke-width="2"/>
  <rect x="-140" y="50" width="280" height="500" rx="6" fill="#0b0b0b" stroke="${LINE}"/>
  <line x1="-60" y1="22" x2="60" y2="22" stroke="${GRAY}" stroke-width="3"/>
  <g stroke="${LINE}" stroke-width="1">
    <line x1="-120" y1="150" x2="120" y2="150"/><line x1="-120" y1="230" x2="120" y2="230"/>
    <line x1="-120" y1="310" x2="120" y2="310"/><line x1="-120" y1="390" x2="120" y2="390"/>
  </g>
  <path d="M-120 470 L-40 420 L30 440 L120 330" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="4"/>
  <circle cx="120" cy="330" r="9" fill="${ELECTRIC_BLUE}"/>
  <rect x="-120" y="500" width="120" height="12" fill="${GRAY}" opacity=".5"/>
</g>
<g transform="translate(260 330)">
  <rect x="0" y="270" width="520" height="24" fill="#1b1b1b" stroke="${LINE}"/>
  <rect x="40" y="0" width="250" height="270" fill="#141414" stroke="${PAPER}" stroke-width="2"/>
  <rect x="70" y="40" width="120" height="10" fill="${ELECTRIC_BLUE}" opacity=".8"/>
  <g fill="${GRAY}" opacity=".5">
    <rect x="70" y="80" width="190" height="8"/><rect x="70" y="104" width="150" height="8"/>
    <rect x="70" y="128" width="180" height="8"/><rect x="70" y="152" width="130" height="8"/>
  </g>
  <circle cx="420" cy="210" r="42" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="2"/>
  <text x="420" y="220" text-anchor="middle" font-family="monospace" font-size="24" fill="${ELECTRIC_BLUE}">6%</text>
</g>
<text x="120" y="170" font-family="monospace" font-size="20" letter-spacing="5" fill="${GRAY}">САМОЗАНЯТОСТЬ / СВОЁ ДЕЛО</text>
`, 'Самозанятость: телефон, график дохода и налог 6 процентов');

art['hero-strahovanie'] = frame('str', `
<circle cx="800" cy="430" r="400" fill="url(#glowstr)"/>
<g transform="translate(800 250)">
  <path d="M-360 170 A360 360 0 0 1 360 170 Z" fill="#171717" stroke="${PAPER}" stroke-width="3"/>
  <path d="M-300 170 A300 300 0 0 1 300 170" fill="none" stroke="${GRAY}" stroke-width="1" opacity=".5"/>
  <g stroke="${ELECTRIC_BLUE}" stroke-width="3">
    <line x1="0" y1="-190" x2="0" y2="170"/>
    <line x1="-360" y1="170" x2="360" y2="170"/>
  </g>
  <path d="M0 170 q0 130 90 130 q70 0 70 -80" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="5" stroke-linecap="round"/>
  <path d="M-220 230 l-14 60" stroke="${GRAY}" stroke-width="2"/>
  <path d="M180 250 l-12 54" stroke="${GRAY}" stroke-width="2"/>
  <path d="M-90 300 l-8 40" stroke="${GRAY}" stroke-width="2"/>
</g>
<g stroke="${GRAY}" opacity=".45" stroke-width="2">
  <line x1="300" y1="620" x2="300" y2="690"/><line x1="380" y1="660" x2="380" y2="730"/>
  <line x1="1180" y1="640" x2="1180" y2="710"/><line x1="1260" y1="600" x2="1260" y2="670"/>
</g>
<text x="120" y="800" font-family="monospace" font-size="20" letter-spacing="5" fill="${GRAY}">СТРАХОВАНИЕ / ЗАЩИТА ОТ РИСКА</text>
`, 'Страхование как защита от риска: зонт');

art['hero-nakopit'] = frame('nak', `
<circle cx="1210" cy="320" r="320" fill="url(#glownak)"/>
<g>
  <rect x="190" y="600" width="150" height="140" fill="#1a1a1a" stroke="${PAPER}" stroke-width="2"/>
  <rect x="370" y="520" width="150" height="220" fill="#1a1a1a" stroke="${PAPER}" stroke-width="2"/>
  <rect x="550" y="430" width="150" height="310" fill="#1a1a1a" stroke="${PAPER}" stroke-width="2"/>
  <rect x="730" y="330" width="150" height="410" fill="#1a1a1a" stroke="${PAPER}" stroke-width="2"/>
  <rect x="910" y="210" width="150" height="530" fill="${ELECTRIC_BLUE}" opacity=".9"/>
  <line x1="190" y1="300" x2="1060" y2="300" stroke="${GRAY}" stroke-width="2" stroke-dasharray="4 12"/>
</g>
<g transform="translate(985 210)">
  <line x1="0" y1="0" x2="0" y2="-120" stroke="${PAPER}" stroke-width="4"/>
  <path d="M0 -120 L90 -95 L0 -70 Z" fill="${ELECTRIC_BLUE}"/>
</g>
<g font-family="monospace" font-size="17" fill="${GRAY}">
  <text x="205" y="672">1</text><text x="385" y="592">2</text><text x="565" y="502">3</text><text x="745" y="402">4</text><text x="925" y="282">5</text>
</g>
<text x="120" y="800" font-family="monospace" font-size="20" letter-spacing="5" fill="${GRAY}">НАКОПЛЕНИЯ / ЦЕЛЬ</text>
`, 'Накопления: ступени роста и флаг цели');

art['hero-vklad'] = frame('vkl', `
<circle cx="800" cy="420" r="430" fill="url(#glowvkl)"/>
<g transform="translate(470 180)">
  <ellipse cx="180" cy="0" rx="180" ry="44" fill="#161616" stroke="${PAPER}" stroke-width="2"/>
  <path d="M0 0 V420 A180 44 0 0 0 360 420 V0" fill="#0f0f0f" stroke="${PAPER}" stroke-width="2"/>
  <ellipse cx="180" cy="420" rx="180" ry="44" fill="#0d0d0d" stroke="${PAPER}" stroke-width="1.5"/>
  <g fill="${GRAY}" opacity=".8">
    <circle cx="90" cy="350" r="26"/><circle cx="160" cy="380" r="26"/><circle cx="235" cy="352" r="26"/>
    <circle cx="120" cy="290" r="26"/><circle cx="200" cy="300" r="26"/><circle cx="270" cy="320" r="26"/>
  </g>
</g>
<g transform="translate(930 180)">
  <ellipse cx="180" cy="0" rx="180" ry="44" fill="#161616" stroke="${PAPER}" stroke-width="2"/>
  <path d="M0 0 V420 A180 44 0 0 0 360 420 V0" fill="#0f0f0f" stroke="${PAPER}" stroke-width="2"/>
  <path d="M0 210 Q90 180 180 210 T360 210 V420 A180 44 0 0 1 0 420 Z" fill="${ELECTRIC_BLUE}" opacity=".82"/>
  <ellipse cx="180" cy="210" rx="180" ry="44" fill="${ELECTRIC_BLUE}" opacity=".95"/>
  <ellipse cx="180" cy="0" rx="180" ry="44" fill="none" stroke="${PAPER}" stroke-width="1.5"/>
</g>
<text x="120" y="160" font-family="monospace" font-size="20" letter-spacing="5" fill="${GRAY}">ВКЛАД ИЛИ НАКОПИТЕЛЬНЫЙ СЧЁТ</text>
`, 'Вклад и накопительный счёт: два сосуда с разным наполнением');

art['hero-dolgi'] = frame('dlg', `
<circle cx="500" cy="450" r="380" fill="url(#glowdlg)"/>
<g fill="none" stroke-width="26" opacity=".95">
  <g stroke="${PAPER}" transform="translate(230 260) rotate(-8)">
    <rect x="0" y="0" width="230" height="150" rx="75"/>
  </g>
  <g stroke="${PAPER}" opacity=".8" transform="translate(380 330) rotate(12)">
    <rect x="0" y="0" width="230" height="150" rx="75"/>
  </g>
  <g stroke="${PAPER}" opacity=".6" transform="translate(530 410) rotate(-10)">
    <rect x="0" y="0" width="230" height="150" rx="75"/>
  </g>
  <g stroke="${ELECTRIC_BLUE}" transform="translate(680 490) rotate(14)">
    <rect x="0" y="0" width="230" height="150" rx="75"/>
  </g>
</g>
<g transform="translate(1000 590)" opacity=".9">
  <path d="M0 120 L110 40 L220 90 L360 -30" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="4"/>
  <circle cx="360" cy="-30" r="10" fill="${ELECTRIC_BLUE}"/>
  <path d="M0 120 L0 0" stroke="${LINE}"/>
  <path d="M0 120 L360 120" stroke="${LINE}"/>
</g>
<text x="120" y="170" font-family="monospace" font-size="20" letter-spacing="5" fill="${GRAY}">ВЫХОД ИЗ ДОЛГОВ / ПЛАН</text>
`, 'Выход из долгов: цепь и график восстановления');

art['hero-portfel'] = frame('prt', `
<circle cx="1140" cy="380" r="400" fill="url(#glowprt)"/>
<g stroke="${LINE}" stroke-width="1">
  <line x1="200" y1="200" x2="200" y2="700"/><line x1="200" y1="700" x2="1400" y2="700"/>
  <line x1="200" y1="580" x2="1400" y2="580"/><line x1="200" y1="460" x2="1400" y2="460"/>
  <line x1="200" y1="340" x2="1400" y2="340"/><line x1="200" y1="220" x2="1400" y2="220"/>
</g>
<g>
  <rect x="300" y="560" width="90" height="140" fill="#1c1c1c" stroke="${PAPER}" stroke-width="2"/>
  <rect x="450" y="500" width="90" height="200" fill="#1c1c1c" stroke="${PAPER}" stroke-width="2"/>
  <rect x="600" y="520" width="90" height="180" fill="#1c1c1c" stroke="${PAPER}" stroke-width="2"/>
  <rect x="750" y="420" width="90" height="280" fill="#1c1c1c" stroke="${PAPER}" stroke-width="2"/>
  <rect x="900" y="360" width="90" height="340" fill="#1c1c1c" stroke="${PAPER}" stroke-width="2"/>
  <rect x="1050" y="280" width="90" height="420" fill="${ELECTRIC_BLUE}" opacity=".9"/>
</g>
<path d="M310 540 L470 470 L620 500 L790 390 L940 330 L1120 240" fill="none" stroke="${ELECTRIC_BLUE}" stroke-width="4" stroke-dasharray="1 0"/>
<g fill="${ELECTRIC_BLUE}"><circle cx="310" cy="540" r="7"/><circle cx="470" cy="470" r="7"/><circle cx="620" cy="500" r="7"/><circle cx="790" cy="390" r="7"/><circle cx="940" cy="330" r="7"/><circle cx="1120" cy="240" r="11"/></g>
<text x="120" y="150" font-family="monospace" font-size="20" letter-spacing="5" fill="${GRAY}">ПОРТФЕЛЬ / РИСК И ДОХОДНОСТЬ</text>
`, 'Инвестиционный портфель: рост капитала');

for (const [name, svg] of Object.entries(art)) {
  fs.writeFileSync(path.join(dir, name + '.svg'), svg, 'utf8');
  console.log('wrote', name + '.svg');
}
