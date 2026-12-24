#!/usr/bin/env python3
"""Собирает обложку, иллюстрацию и карточку статьи о милях карты All Airlines.

Запуск:
    python tools/make-all-airlines-art.py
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


def build_cover(dm_chars):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1180" cy="660" rx="480" ry="330" fill="url(#cglow)"/>

<!-- верхняя строка -->
<rect x="96" y="92" width="8" height="8" fill="{ACCENT}"/>
<text x="116" y="103" class="m" font-size="14" font-weight="700" letter-spacing="2.1" fill="#b9b6af">БАНКОВСКИЕ КАРТЫ · РАЗБОР</text>
<text x="1504" y="103" text-anchor="end" class="dm" font-size="14" fill="{MUTED_2}">kuzyainvest.ru</text>

<!-- заголовок -->
<text x="90" y="300" class="serif" font-size="150" letter-spacing="-4" fill="{ACCENT}">Мили —</text>
<text x="90" y="438" class="serif" font-size="100" letter-spacing="-3" fill="{WHITE}">не километры</text>
<text x="96" y="520" class="m" font-size="21" fill="#aaa7a0">Как дебетовая карта All Airlines</text>
<text x="96" y="552" class="m" font-size="21" fill="#aaa7a0">начисляет мили за покупки и сколько их нужно на билет.</text>

<!-- пример -->
<text x="96" y="700" class="m" font-size="14" font-weight="700" letter-spacing="1.6" fill="{MUTED_2}">ПРИМЕР</text>
<text x="96" y="736" class="m" font-size="20" fill="{MUTED}">3 560 ₽ в магазине →</text>
<text x="96" y="768" class="m" font-size="20" fill="{MUTED}"><tspan font-weight="700" fill="{WHITE}">53 мили</tspan> при кэшбэке 1,5%</text>

<!-- главная цифра -->
<text x="1504" y="160" text-anchor="end" class="m" font-size="14" font-weight="700" letter-spacing="1.9" fill="{MUTED}">КУРС В ПУТЕШЕСТВИЯХ</text>
<text x="1504" y="318" text-anchor="end" class="m" font-size="140" font-weight="800" letter-spacing="-5" fill="{WHITE}">1 к 1</text>
<text x="1504" y="390" text-anchor="end" class="m" font-size="20" fill="{MUTED}">1 миля = 1 ₽ за билет в Т-Банк Путешествиях</text>

<!-- шкала -->
<text x="820" y="578" class="m" font-size="14" font-weight="700" letter-spacing="1.5" fill="{MUTED_2}">ПОРОГ КОМПЕНСАЦИИ</text>
<text x="1504" y="578" text-anchor="end" class="m" font-size="15" fill="{MUTED}">6 000 миль — минимум</text>
<rect x="820" y="606" width="684" height="28" rx="14" fill="#1a1a1a" stroke="#2b2b2b"/>
<rect x="820" y="606" width="228" height="28" rx="14" fill="url(#cbar)"/>
<line x1="1048" y1="600" x2="1048" y2="640" stroke="#0a0a0a" stroke-width="2" opacity=".65"/>
<line x1="1276" y1="596" x2="1276" y2="644" stroke="{WHITE}" stroke-width="1.4" stroke-dasharray="3 5" opacity=".55"/>
<circle cx="1048" cy="620" r="6" fill="{WHITE}" stroke="#0a0a0a" stroke-width="2.5"/>
<line x1="1276" y1="620" x2="1276" y2="620"/>
<g class="m" font-size="16" font-weight="500" fill="#8a8882">
  <text x="820" y="680" class="dm" font-weight="400">0</text>
  <text x="1048" y="680" text-anchor="middle"><tspan class="dm" font-weight="400">6</tspan> тыс.</text>
  <text x="1276" y="680" text-anchor="middle"><tspan class="dm" font-weight="400">12</tspan> тыс.</text>
  <text x="1504" y="680" text-anchor="end"><tspan class="dm" font-weight="400">18</tspan> тыс.</text>
</g>
<text x="820" y="728" class="m" font-size="15" fill="{MUTED_2}">меньше 6 000 миль компенсировать нельзя</text>
<text x="1504" y="728" text-anchor="end" class="m" font-size="15" fill="{MUTED_2}">билет должен стоить от 4 000 ₽</text>
"""
    defs = f"""
<defs>
  <linearGradient id="cbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#121212"/><stop offset=".55" stop-color="#0b0b0b"/><stop offset="1" stop-color="#080808"/></linearGradient>
  <radialGradient id="cglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".17"/><stop offset=".55" stop-color="{ACCENT}" stop-opacity=".05"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
  <linearGradient id="cbar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1668D8"/><stop offset="1" stop-color="{ACCENT}"/></linearGradient>
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ctitle cdesc">
<title id="ctitle">Мили карты All Airlines — это не километры</title>
<desc id="cdesc">Обложка статьи. Мили — бонус за покупки: за 3 560 ₽ в магазине при кэшбэке 1,5% начисляют 53 мили. В Т-Банк Путешествиях курс компенсации 1 миля = 1 ₽ за авиабилеты. Минимальная компенсация — 6 000 миль, билет должен стоить от 4 000 ₽.</desc>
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
<text x="320" y="250" class="m" font-size="15" font-weight="700" letter-spacing="2.1" fill="#b9b6af">БАНКОВСКИЕ КАРТЫ · РАЗБОР</text>

<text x="298" y="398" class="serif" font-size="120" letter-spacing="-3" fill="{ACCENT}">Мили</text>
<text x="298" y="506" class="serif" font-size="72" letter-spacing="-2.2" fill="{WHITE}">не километры</text>
<text x="300" y="562" class="m" font-size="19" fill="#aaa7a0">Как дебетовая карта All Airlines</text>
<text x="300" y="592" class="m" font-size="19" fill="#aaa7a0">начисляет мили за покупки</text>

<text x="1300" y="246" text-anchor="end" class="m" font-size="14" font-weight="700" letter-spacing="1.8" fill="{MUTED}">КУРС В ПУТЕШЕСТВИЯХ</text>
<text x="1300" y="368" text-anchor="end" class="m" font-size="108" font-weight="800" letter-spacing="-4" fill="{WHITE}">1 к 1</text>
<text x="1300" y="430" text-anchor="end" class="m" font-size="16" fill="{MUTED}">1 миля = 1 ₽ за билет</text>

<text x="850" y="486" class="m" font-size="14" font-weight="700" letter-spacing="1.4" fill="{MUTED_2}">ПОРОГ КОМПЕНСАЦИИ</text>
<text x="1300" y="486" text-anchor="end" class="m" font-size="14" fill="{MUTED}">6 000 миль — минимум</text>
<rect x="850" y="512" width="450" height="24" rx="12" fill="#1a1a1a" stroke="#2b2b2b"/>
<rect x="850" y="512" width="150" height="24" rx="12" fill="url(#kbar)"/>
<line x1="1000" y1="506" x2="1000" y2="542" stroke="#0a0a0a" stroke-width="2" opacity=".65"/>
<line x1="1150" y1="502" x2="1150" y2="546" stroke="{WHITE}" stroke-width="1.4" stroke-dasharray="3 5" opacity=".55"/>
<circle cx="1000" cy="524" r="5.5" fill="{WHITE}" stroke="#0a0a0a" stroke-width="2.5"/>
<g class="m" font-size="14" font-weight="500" fill="#8a8882">
  <text x="850" y="574" class="dm" font-weight="400">0</text>
  <text x="1000" y="574" text-anchor="middle"><tspan class="dm" font-weight="400">6</tspan> тыс.</text>
  <text x="1150" y="574" text-anchor="middle"><tspan class="dm" font-weight="400">12</tspan> тыс.</text>
  <text x="1300" y="574" text-anchor="end"><tspan class="dm" font-weight="400">18</tspan> тыс.</text>
</g>
<text x="300" y="664" class="m" font-size="16" fill="{MUTED_2}">1 миля — бонус, а не единица расстояния</text>
"""
    defs = f"""
<defs>
  <linearGradient id="kbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#121212"/><stop offset=".55" stop-color="#0b0b0b"/><stop offset="1" stop-color="#080808"/></linearGradient>
  <radialGradient id="kglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".16"/><stop offset=".55" stop-color="{ACCENT}" stop-opacity=".05"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
  <linearGradient id="kbar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1668D8"/><stop offset="1" stop-color="{ACCENT}"/></linearGradient>
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ktitle kdesc">
<title id="ktitle">Мили карты All Airlines — не километры</title>
<desc id="kdesc">Мили — бонус за покупки, а не единица расстояния. Курс в Т-Банк Путешествиях 1 миля = 1 ₽ за билет, минимальная компенсация 6 000 миль.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_figure(dm_chars):
    W, H = 1200, 640
    dm_chars.update("0123456789 .,₽·—")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="520" rx="380" ry="220" fill="url(#fglow)"/>
<text x="56" y="60" class="m" font-size="15.5" font-weight="700" letter-spacing="1.7" fill="{ACCENT}">МИЛИ ALL AIRLINES · ПРИМЕР</text>
<text x="54" y="118" class="serif" font-size="48" letter-spacing="-1" fill="{WHITE}">Сколько миль начислят за траты</text>

<text x="56" y="176" class="m" font-size="17" fill="{MUTED}">Формула: сумма покупки ÷ 100 × ставка кэшбэка</text>
<text x="56" y="216" class="m" font-size="20" font-weight="700" fill="{WHITE}">3 560 ₽ в магазине · 1,5% милями</text>
<text x="56" y="252" class="m" font-size="18" fill="#b9b6af">3 560 ÷ 100 × 1,5 = 53,4 → <tspan font-weight="700" fill="{WHITE}">53 мили</tspan></text>

<line x1="56" y1="300" x2="1144" y2="300" stroke="#242424"/>
<text x="56" y="344" class="m" font-size="15" fill="{MUTED_2}">144 000 ₽ покупок в месяц по ставке 1,5%</text>
<text x="56" y="392" class="m" font-size="20" font-weight="700" fill="{WHITE}">2 160 миль за месяц</text>
<text x="56" y="432" class="m" font-size="18" fill="#b9b6af">За 3 месяца — <tspan font-weight="700" fill="{WHITE}">6 480 миль</tspan>: хватит на минимальную компенсацию</text>

<line x1="56" y1="480" x2="1144" y2="480" stroke="#242424"/>
<text x="56" y="520" class="m" font-size="17" fill="{MUTED}">Компенсация билета от 4 000 ₽: нужно минимум 6 000 миль</text>
<text x="56" y="556" class="m" font-size="20" font-weight="700" fill="{WHITE}">В Т-Банк Путешествиях 1 миля = 1 ₽</text>
<text x="56" y="592" class="m" font-size="15" fill="{MUTED_2}">На сторонних сайтах курс зависит от цены билета: 6 000 миль за билет 4 000–6 000 ₽.</text>
"""
    defs = f"""
<defs>
  <linearGradient id="fbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#111111"/><stop offset=".6" stop-color="#0b0b0b"/><stop offset="1" stop-color="#090909"/></linearGradient>
  <radialGradient id="fglow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".10"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></radialGradient>
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">
<title id="title">Сколько миль начислят за траты по карте All Airlines</title>
<desc id="desc">Пример расчёта миль: покупка 3 560 ₽ в магазине при ставке 1,5% даёт 53 мили. При тратах 144 000 ₽ в месяц это 2 160 миль за месяц и 6 480 миль за 3 месяца — этого хватит на минимальную компенсацию 6 000 миль. Билет от 4 000 ₽, а на сторонних сайтах курс зависит от цены: 6 000 миль за билет 4 000–6 000 ₽.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-all-airlines.svg": build_cover(dm_chars),
        "cover-all-airlines-card.svg": build_card(dm_chars),
        "fig-all-airlines.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
