#!/usr/bin/env python3
"""Собирает обложку, иллюстрацию и карточку статьи о финансовой подушке.

Запуск:
    python tools/make-emergency-fund-art.py

Оформление — серия «Blue Plate»: крупные подписи (от 20–22 px), светлый текст
вместо серого, синие плашки для ключевых мыслей.
"""
from __future__ import annotations

import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("artbase", os.path.join(ROOT, "tools", "make-early-repayment-art.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

ACCENT, WHITE, LIGHT, DIM, INK = base.ACCENT, base.WHITE, base.LIGHT, base.DIM, base.INK
num = base.num


def build_cover(dm_chars):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1180" cy="650" rx="500" ry="340" fill="url(#cglow)"/>

<!-- верхняя строка -->
<rect x="90" y="64" width="456" height="48" rx="24" fill="{ACCENT}"/>
<text x="318" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ЛИЧНЫЕ ФИНАНСЫ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<!-- заголовок -->
<text x="90" y="300" class="serif" font-size="154" letter-spacing="-4" fill="{ACCENT}">Подушка</text>
<text x="90" y="438" class="serif" font-size="106" letter-spacing="-3" fill="{WHITE}">безопасности</text>
<text x="96" y="530" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Сколько месяцев расходов держать в запасе,</text>
<text x="96" y="574" class="m" font-size="30" font-weight="500" fill="{LIGHT}">как посчитать сумму и собрать её без рывков.</text>

<!-- плашка с примером -->
<rect x="96" y="672" width="664" height="144" rx="18" fill="{ACCENT}"/>
<text x="124" y="712" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ПРИМЕР</text>
<text x="124" y="752" class="m" font-size="27" font-weight="600" fill="{INK}">90 000 ₽ обязательных расходов в месяц →</text>
<text x="124" y="794" class="m" font-size="31" font-weight="800" fill="{INK}">270 000–540 000 ₽ на 3–6 месяцев</text>

<!-- главная цифра -->
<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">БАЗОВЫЙ ОРИЕНТИР</text>
<text x="1504" y="318" text-anchor="end" class="m" font-size="150" font-weight="800" letter-spacing="-5" fill="{WHITE}">3–6<tspan font-size="48" font-weight="600" letter-spacing="0" fill="{LIGHT}"> месяцев</tspan></text>
<text x="1504" y="378" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">обязательных расходов, а не зарплат</text>

<!-- шкала запаса -->
<text x="820" y="566" class="m" font-size="22" font-weight="800" letter-spacing=".4" fill="{WHITE}">УРОВЕНЬ ЗАПАСА, МЕСЯЦЕВ</text>
<rect x="820" y="588" width="684" height="32" rx="16" fill="#1c2028" stroke="#2e3440"/>
<rect x="820" y="588" width="342" height="32" rx="16" fill="url(#cbar)"/>
<line x1="991" y1="580" x2="991" y2="628" stroke="#0a0d14" stroke-width="2" opacity=".55"/>
<line x1="1162" y1="576" x2="1162" y2="632" stroke="{WHITE}" stroke-width="2" opacity=".7"/>
<circle cx="991" cy="604" r="5.5" fill="#0a0d14" stroke="{WHITE}" stroke-width="2"/>
<circle cx="1162" cy="604" r="8" fill="{WHITE}" stroke="#0a0d14" stroke-width="3"/>
<g class="m" font-size="22" font-weight="500" fill="{LIGHT}">
  <text x="820" y="664" class="dm" font-weight="400">0</text>
  <text x="991" y="664" text-anchor="middle"><tspan class="dm" font-weight="400">3</tspan> месяца</text>
  <text x="1162" y="664" text-anchor="middle"><tspan class="dm" font-weight="400">6</tspan> месяцев</text>
  <text x="1504" y="664" text-anchor="end"><tspan class="dm" font-weight="400">12</tspan> месяцев</text>
</g>
<text x="820" y="710" class="m" font-size="22" font-weight="500" fill="{LIGHT}">меньше 3 месяцев — запас ниже нормы</text>
<text x="820" y="746" class="m" font-size="22" font-weight="500" fill="{LIGHT}">6–12 месяцев — при нестабильном доходе</text>
"""
    defs = f"""
<defs>
  <linearGradient id="cbg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#14161b"/>
    <stop offset=".55" stop-color="#0c0d11"/>
    <stop offset="1" stop-color="#08090c"/>
  </linearGradient>
  <radialGradient id="cglow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".2"/>
    <stop offset=".55" stop-color="{ACCENT}" stop-opacity=".06"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="cbar" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#1668D8"/>
    <stop offset="1" stop-color="{ACCENT}"/>
  </linearGradient>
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
<ellipse cx="1090" cy="590" rx="540" ry="360" fill="url(#kglow)"/>

<!-- плашка-рубрика -->
<rect x="298" y="222" width="452" height="48" rx="24" fill="{ACCENT}"/>
<text x="524" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ЛИЧНЫЕ ФИНАНСЫ · РАЗБОР</text>

<!-- заголовок -->
<text x="296" y="404" class="serif" font-size="134" letter-spacing="-3" fill="{ACCENT}">Подушка</text>
<text x="296" y="510" class="serif" font-size="88" letter-spacing="-2.4" fill="{WHITE}">безопасности</text>
<text x="300" y="590" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Сколько месяцев расходов</text>
<text x="300" y="634" class="m" font-size="30" font-weight="500" fill="{LIGHT}">держать в запасе</text>

<!-- главная цифра -->
<text x="1300" y="264" text-anchor="end" class="m" font-size="28" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">БАЗОВЫЙ ОРИЕНТИР</text>
<text x="1300" y="372" text-anchor="end" class="m" font-size="132" font-weight="800" letter-spacing="-4" fill="{WHITE}">3–6<tspan font-size="44" font-weight="600" letter-spacing="0" fill="{LIGHT}"> месяцев</tspan></text>
<text x="1300" y="426" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">обязательных расходов,</text>
<text x="1300" y="464" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">а не зарплат</text>

<!-- синяя плашка-дополнение -->
<rect x="880" y="486" width="420" height="156" rx="18" fill="{ACCENT}"/>
<text x="1090" y="542" text-anchor="middle" class="m" font-size="36" font-weight="800" fill="{INK}">6–12 месяцев —</text>
<text x="1090" y="588" text-anchor="middle" class="m" font-size="28" font-weight="700" fill="{INK}">если доход нестабилен</text>

<text x="300" y="678" class="m" font-size="24" font-weight="500" fill="{LIGHT}">3–6 месяцев — ориентир, а не норма</text>
"""
    defs = f"""
<defs>
  <linearGradient id="kbg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#14161b"/>
    <stop offset=".55" stop-color="#0c0d11"/>
    <stop offset="1" stop-color="#08090c"/>
  </linearGradient>
  <radialGradient id="kglow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".18"/>
    <stop offset=".55" stop-color="{ACCENT}" stop-opacity=".05"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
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
    x0, x1 = 510, 1010
    max_val = 1_728_000
    scale = (x1 - x0) / max_val
    groups = [
        ("Семья с ипотекой", "144 000 ₽ обязательных расходов в месяц", 196, [432000, 864000, 1728000]),
        ("Фрилансер", "88 000 ₽ обязательных расходов в месяц", 316, [264000, 528000, 1056000]),
        ("Один со съёмным жильём", "72 000 ₽ обязательных расходов в месяц", 436, [216000, 432000, 864000]),
    ]
    colors = ["#1B4F8F", ACCENT, "#9AC7FF"]
    bars_svg = []
    for title, sub, top, values in groups:
        bars_svg.append(f'<text x="56" y="{top + 24}" class="m" font-size="23" font-weight="700" fill="{WHITE}">{title}</text>')
        bars_svg.append(f'<text x="56" y="{top + 52}" class="m" font-size="20" font-weight="500" fill="{LIGHT}">{sub}</text>')
        for i, value in enumerate(values):
            y = top + i * 31
            width = value * scale
            bars_svg.append(f'<rect x="{x0}" y="{y}" width="{width:.1f}" height="22" rx="5" fill="{colors[i]}"/>')
            bars_svg.append(f'<text x="{x0 + width + 12:.1f}" y="{y + 17}" class="m" font-size="20" font-weight="700" fill="{WHITE}">{value:,} ₽</text>'.replace(",", " "))
    bars = "\n".join(bars_svg)
    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="540" rx="420" ry="240" fill="url(#fglow)"/>

<!-- шапка -->
<rect x="56" y="34" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ПОДУШКА БЕЗОПАСНОСТИ · ПРИМЕРЫ</text>
<text x="54" y="118" class="serif" font-size="52" letter-spacing="-1" fill="{WHITE}">Три примера: сколько нужно на подушку</text>

<!-- легенда -->
<g class="m" font-size="20" font-weight="500">
  <rect x="56" y="148" width="24" height="12" rx="3" fill="#1B4F8F"/>
  <text x="90" y="160" fill="{LIGHT}">3 месяца</text>
  <rect x="222" y="148" width="24" height="12" rx="3" fill="{ACCENT}"/>
  <text x="256" y="160" fill="{WHITE}">6 месяцев</text>
  <rect x="388" y="148" width="24" height="12" rx="3" fill="#9AC7FF"/>
  <text x="422" y="160" fill="{LIGHT}">12 месяцев</text>
  <text x="1144" y="160" text-anchor="end" fill="{LIGHT}">суммы — условный пример</text>
</g>

<!-- сетка -->
<g stroke="#1d2129" stroke-width="1">
  <line x1="{x0}" y1="186" x2="{x0}" y2="530"/>
  <line x1="{x0 + (x1-x0)*0.25:.1f}" y1="186" x2="{x0 + (x1-x0)*0.25:.1f}" y2="530"/>
  <line x1="{x0 + (x1-x0)*0.5:.1f}" y1="186" x2="{x0 + (x1-x0)*0.5:.1f}" y2="530"/>
  <line x1="{x0 + (x1-x0)*0.75:.1f}" y1="186" x2="{x0 + (x1-x0)*0.75:.1f}" y2="530"/>
</g>
<line x1="56" y1="178" x2="1144" y2="178" stroke="#2a2e37"/>

{bars}

<!-- нижняя подпись -->
<line x1="56" y1="542" x2="1144" y2="542" stroke="#2a2e37"/>
<text x="56" y="578" class="m" font-size="22" font-weight="500" fill="{LIGHT}">Ориентир — <tspan font-weight="800" fill="{WHITE}">3–6 месяцев</tspan> обязательных расходов; <tspan font-weight="800" fill="{WHITE}">6–12 месяцев</tspan> — при нестабильном доходе.</text>
<text x="56" y="614" class="m" font-size="20" font-weight="500" fill="{LIGHT}">Суммы условные, не статистика. Точную сумму считайте от своих обязательных расходов.</text>
"""
    defs = f"""
<defs>
  <linearGradient id="fbg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#14161b"/>
    <stop offset=".6" stop-color="#0c0d11"/>
    <stop offset="1" stop-color="#090a0d"/>
  </linearGradient>
  <radialGradient id="fglow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".14"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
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
