#!/usr/bin/env python3
"""Собирает обложку, иллюстрацию и карточку статьи о финансовой подушке.

Запуск:
    python tools/make-emergency-fund-art.py
"""
from __future__ import annotations

import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("artbase", os.path.join(ROOT, "tools", "make-early-repayment-art.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

ACCENT, WHITE, MUTED, MUTED_2 = base.ACCENT, base.WHITE, base.MUTED, base.MUTED_2
num = base.num


def build_cover(dm_chars):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1180" cy="660" rx="480" ry="330" fill="url(#cglow)"/>

<!-- верхняя строка -->
<rect x="96" y="92" width="8" height="8" fill="{ACCENT}"/>
<text x="116" y="103" class="m" font-size="14" font-weight="700" letter-spacing="2.1" fill="#b9b6af">ЛИЧНЫЕ ФИНАНСЫ · РАЗБОР</text>
<text x="1504" y="103" text-anchor="end" class="dm" font-size="14" fill="{MUTED_2}">kuzyainvest.ru</text>

<!-- заголовок -->
<text x="90" y="300" class="serif" font-size="154" letter-spacing="-4" fill="{ACCENT}">Подушка</text>
<text x="90" y="438" class="serif" font-size="106" letter-spacing="-3" fill="{WHITE}">безопасности</text>
<text x="96" y="520" class="m" font-size="21" fill="#aaa7a0">Сколько месяцев расходов держать в запасе,</text>
<text x="96" y="552" class="m" font-size="21" fill="#aaa7a0">как посчитать сумму и собрать её без рывков.</text>

<!-- пример -->
<text x="96" y="700" class="m" font-size="14" font-weight="700" letter-spacing="1.6" fill="{MUTED_2}">ПРИМЕР</text>
<text x="96" y="736" class="m" font-size="20" fill="{MUTED}">90 000 ₽ обязательных расходов в месяц →</text>
<text x="96" y="768" class="m" font-size="20" fill="{MUTED}"><tspan font-weight="700" fill="{WHITE}">270 000–540 000 ₽</tspan> на 3–6 месяцев</text>

<!-- главная цифра -->
<text x="1504" y="160" text-anchor="end" class="m" font-size="14" font-weight="700" letter-spacing="1.9" fill="{MUTED}">БАЗОВЫЙ ОРИЕНТИР</text>
<text x="1504" y="318" text-anchor="end" class="m" font-size="140" font-weight="800" letter-spacing="-5" fill="{WHITE}">3–6<tspan font-size="40" font-weight="600" letter-spacing="0" fill="{MUTED}"> месяцев</tspan></text>
<text x="1504" y="390" text-anchor="end" class="m" font-size="20" fill="{MUTED}">обязательных расходов, а не зарплат</text>

<!-- шкала запаса -->
<text x="820" y="578" class="m" font-size="14" font-weight="700" letter-spacing="1.5" fill="{MUTED_2}">УРОВЕНЬ ЗАПАСА, МЕСЯЦЕВ</text>
<text x="1504" y="578" text-anchor="end" class="m" font-size="15" fill="{MUTED}">6–12 — при нестабильном доходе</text>
<rect x="820" y="606" width="684" height="28" rx="14" fill="#1a1a1a" stroke="#2b2b2b"/>
<rect x="820" y="606" width="342" height="28" rx="14" fill="url(#cbar)"/>
<line x1="991" y1="600" x2="991" y2="640" stroke="#0a0a0a" stroke-width="2" opacity=".65"/>
<line x1="1162" y1="596" x2="1162" y2="644" stroke="{WHITE}" stroke-width="1.4" stroke-dasharray="3 5" opacity=".55"/>
<circle cx="991" cy="620" r="5" fill="#0a0a0a" stroke="{WHITE}" stroke-width="2"/>
<circle cx="1162" cy="620" r="6" fill="{WHITE}" stroke="#0a0a0a" stroke-width="2.5"/>
<g class="m" font-size="16" font-weight="500" fill="#8a8882">
  <text x="820" y="680" class="dm" font-weight="400">0</text>
  <text x="991" y="680" text-anchor="middle"><tspan class="dm" font-weight="400">3</tspan> месяца</text>
  <text x="1162" y="680" text-anchor="middle"><tspan class="dm" font-weight="400">6</tspan> месяцев</text>
  <text x="1504" y="680" text-anchor="end"><tspan class="dm" font-weight="400">12</tspan> месяцев</text>
</g>
<text x="820" y="728" class="m" font-size="15" fill="{MUTED_2}">запас ниже 3 месяцев</text>
<text x="1504" y="728" text-anchor="end" class="m" font-size="15" fill="{MUTED_2}">цель для стабильного дохода — 3–6 месяцев</text>
"""
    defs = f"""
<defs>
  <linearGradient id="cbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#121212"/><stop offset=".55" stop-color="#0b0b0b"/><stop offset="1" stop-color="#080808"/></linearGradient>
  <radialGradient id="cglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".17"/><stop offset=".55" stop-color="{ACCENT}" stop-opacity=".05"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
  <linearGradient id="cbar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1668D8"/><stop offset="1" stop-color="{ACCENT}"/></linearGradient>
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ctitle cdesc">
<title id="ctitle">Финансовая подушка: сколько денег держать на чёрный день</title>
<desc id="cdesc">Обложка статьи. Базовый ориентир — 3–6 месяцев обязательных расходов. Шкала запаса: 3 месяца, 6 месяцев и 12 месяцев; 6–12 месяцев рекомендуют при нестабильном доходе. Пример: при расходах 90 000 ₽ в месяц на 3–6 месяцев нужно 270 000–540 000 ₽.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_card(dm_chars):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#kbg)"/>
<ellipse cx="1080" cy="610" rx="520" ry="340" fill="url(#kglow)"/>
<rect x="300" y="240" width="8" height="8" fill="{ACCENT}"/>
<text x="320" y="250" class="m" font-size="15" font-weight="700" letter-spacing="2.1" fill="#b9b6af">ЛИЧНЫЕ ФИНАНСЫ · РАЗБОР</text>

<text x="298" y="398" class="serif" font-size="122" letter-spacing="-3" fill="{ACCENT}">Подушка</text>
<text x="298" y="506" class="serif" font-size="82" letter-spacing="-2.2" fill="{WHITE}">безопасности</text>
<text x="300" y="562" class="m" font-size="19" fill="#aaa7a0">Сколько месяцев расходов держать в запасе</text>
<text x="300" y="592" class="m" font-size="19" fill="#aaa7a0">и как собрать её без рывков</text>

<text x="1300" y="246" text-anchor="end" class="m" font-size="14" font-weight="700" letter-spacing="1.8" fill="{MUTED}">БАЗОВЫЙ ОРИЕНТИР</text>
<text x="1300" y="368" text-anchor="end" class="m" font-size="108" font-weight="800" letter-spacing="-4" fill="{WHITE}">3–6<tspan font-size="32" font-weight="600" letter-spacing="0" fill="{MUTED}"> месяцев</tspan></text>
<text x="1300" y="430" text-anchor="end" class="m" font-size="16" fill="{MUTED}">обязательных расходов, а не зарплат</text>

<text x="850" y="486" class="m" font-size="14" font-weight="700" letter-spacing="1.4" fill="{MUTED_2}">УРОВЕНЬ ЗАПАСА</text>
<text x="1300" y="486" text-anchor="end" class="m" font-size="14" fill="{MUTED}">6–12 — при нестабильном доходе</text>
<rect x="850" y="512" width="450" height="24" rx="12" fill="#1a1a1a" stroke="#2b2b2b"/>
<rect x="850" y="512" width="225" height="24" rx="12" fill="url(#kbar)"/>
<line x1="962.5" y1="506" x2="962.5" y2="542" stroke="#0a0a0a" stroke-width="2" opacity=".65"/>
<line x1="1075" y1="502" x2="1075" y2="546" stroke="{WHITE}" stroke-width="1.4" stroke-dasharray="3 5" opacity=".55"/>
<circle cx="962.5" cy="524" r="4.5" fill="#0a0a0a" stroke="{WHITE}" stroke-width="2"/>
<circle cx="1075" cy="524" r="5.5" fill="{WHITE}" stroke="#0a0a0a" stroke-width="2.5"/>
<g class="m" font-size="14" font-weight="500" fill="#8a8882">
  <text x="850" y="574" class="dm" font-weight="400">0</text>
  <text x="962.5" y="574" text-anchor="middle"><tspan class="dm" font-weight="400">3</tspan> мес.</text>
  <text x="1075" y="574" text-anchor="middle"><tspan class="dm" font-weight="400">6</tspan> мес.</text>
  <text x="1300" y="574" text-anchor="end"><tspan class="dm" font-weight="400">12</tspan> мес.</text>
</g>
<text x="300" y="664" class="m" font-size="16" fill="{MUTED_2}">3–6 месяцев — ориентир, а не норма</text>
"""
    defs = f"""
<defs>
  <linearGradient id="kbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#121212"/><stop offset=".55" stop-color="#0b0b0b"/><stop offset="1" stop-color="#080808"/></linearGradient>
  <radialGradient id="kglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".16"/><stop offset=".55" stop-color="{ACCENT}" stop-opacity=".05"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
  <linearGradient id="kbar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1668D8"/><stop offset="1" stop-color="{ACCENT}"/></linearGradient>
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ktitle kdesc">
<title id="ktitle">Финансовая подушка: сколько денег держать на чёрный день</title>
<desc id="kdesc">Базовый ориентир — 3–6 месяцев обязательных расходов; 6–12 месяцев — при нестабильном доходе. 3–6 месяцев — ориентир, а не норма.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_figure(dm_chars):
    W, H = 1200, 640
    dm_chars.update("0123456789 .,₽·—")
    x0, x1 = 320, 1060
    max_val = 1_728_000
    scale = (x1 - x0) / max_val
    groups = [
        ("Семья с ипотекой", "144 000 ₽ обязательных расходов в месяц", 210, [432000, 864000, 1728000]),
        ("Фрилансер", "88 000 ₽ обязательных расходов в месяц", 330, [264000, 528000, 1056000]),
        ("Один со съёмным жильём", "72 000 ₽ обязательных расходов в месяц", 450, [216000, 432000, 864000]),
    ]
    colors = ["#6f6d68", ACCENT, "#e8e5de"]
    bars_svg = []
    for title, sub, top, values in groups:
        bars_svg.append(f'<text x="56" y="{top + 24}" class="m" font-size="19" font-weight="700" fill="{WHITE}">{title}</text>')
        bars_svg.append(f'<text x="56" y="{top + 47}" class="m" font-size="14" fill="{MUTED_2}">{sub}</text>')
        for i, value in enumerate(values):
            y = top + i * 28
            width = value * scale
            bars_svg.append(f'<rect x="{x0}" y="{y}" width="{width:.1f}" height="19" rx="4" fill="{colors[i]}"/>')
            bars_svg.append(f'<text x="{x0 + width + 12:.1f}" y="{y + 15}" class="m" font-size="15" font-weight="600" fill="{WHITE}">{value:,} ₽</text>'.replace(",", " "))
    bars = "\n".join(bars_svg)
    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="520" rx="380" ry="220" fill="url(#fglow)"/>
<text x="56" y="60" class="m" font-size="15.5" font-weight="700" letter-spacing="1.7" fill="{ACCENT}">ПОДУШКА БЕЗОПАСНОСТИ · ПРИМЕРЫ</text>
<text x="54" y="118" class="serif" font-size="50" letter-spacing="-1" fill="{WHITE}">Три примера: сколько нужно на подушку</text>

<!-- легенда -->
<g class="m" font-size="16" font-weight="500">
  <rect x="56" y="146" width="20" height="10" rx="3" fill="#6f6d68"/>
  <text x="86" y="157" fill="#b9b6af">3 месяца</text>
  <rect x="196" y="146" width="20" height="10" rx="3" fill="{ACCENT}"/>
  <text x="226" y="157" fill="{WHITE}">6 месяцев</text>
  <rect x="356" y="146" width="20" height="10" rx="3" fill="#e8e5de"/>
  <text x="386" y="157" fill="#b9b6af">12 месяцев</text>
  <text x="1144" y="157" text-anchor="end" fill="{MUTED_2}">суммы — условный пример</text>
</g>

<!-- сетка -->
<g stroke="#1c1c1c" stroke-width="1">
  <line x1="{x0}" y1="196" x2="{x0}" y2="556"/>
  <line x1="{x0 + (x1-x0)*0.25:.1f}" y1="196" x2="{x0 + (x1-x0)*0.25:.1f}" y2="556"/>
  <line x1="{x0 + (x1-x0)*0.5:.1f}" y1="196" x2="{x0 + (x1-x0)*0.5:.1f}" y2="556"/>
  <line x1="{x0 + (x1-x0)*0.75:.1f}" y1="196" x2="{x0 + (x1-x0)*0.75:.1f}" y2="556"/>
</g>
<line x1="56" y1="186" x2="1144" y2="186" stroke="#242424"/>

{bars}

<!-- нижняя подпись -->
<line x1="56" y1="576" x2="1144" y2="576" stroke="#222"/>
<text x="56" y="606" class="m" font-size="16" fill="{MUTED}">Ориентир — <tspan font-weight="700" fill="{WHITE}">3–6 месяцев</tspan> обязательных расходов; <tspan font-weight="700" fill="{WHITE}">6–12 месяцев</tspan> — при нестабильном доходе.</text>
<text x="56" y="628" class="m" font-size="14" fill="{MUTED_2}">Суммы условные, не статистика. Точную сумму считайте от своих обязательных расходов.</text>
"""
    defs = f"""
<defs>
  <linearGradient id="fbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#111111"/><stop offset=".6" stop-color="#0b0b0b"/><stop offset="1" stop-color="#090909"/></linearGradient>
  <radialGradient id="fglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".10"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">
<title id="title">Три примера: сколько нужно на финансовую подушку</title>
<desc id="desc">Горизонтальные диаграммы для трёх примеров. Семья с ипотекой при расходах 144 000 ₽ в месяц: на 3 месяца — 432 000 ₽, на 6 месяцев — 864 000 ₽, на 12 месяцев — 1 728 000 ₽. Фрилансер при расходах 88 000 ₽: 264 000, 528 000 и 1 056 000 ₽. Один человек со съёмным жильём при расходах 72 000 ₽: 216 000, 432 000 и 864 000 ₽.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-emergency-fund.svg": build_cover(dm_chars),
        "cover-emergency-fund-card.svg": build_card(dm_chars),
        "fig-emergency-fund.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
