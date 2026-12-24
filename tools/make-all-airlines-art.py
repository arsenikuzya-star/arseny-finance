#!/usr/bin/env python3
"""Собирает обложку, иллюстрацию и карточку статьи о милях карты All Airlines.

Запуск:
    python tools/make-all-airlines-art.py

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


def build_cover(dm_chars):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1180" cy="650" rx="500" ry="340" fill="url(#cglow)"/>

<!-- верхняя строка -->
<rect x="90" y="64" width="500" height="48" rx="24" fill="{ACCENT}"/>
<text x="340" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">БАНКОВСКИЕ КАРТЫ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<!-- заголовок -->
<text x="90" y="278" class="serif" font-size="150" letter-spacing="-4" fill="{ACCENT}">Мили —</text>
<text x="90" y="420" class="serif" font-size="96" letter-spacing="-3" fill="{WHITE}">не километры</text>
<text x="96" y="524" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Как дебетовая карта All Airlines</text>
<text x="96" y="566" class="m" font-size="30" font-weight="500" fill="{LIGHT}">начисляет мили за покупки</text>
<text x="96" y="608" class="m" font-size="30" font-weight="500" fill="{LIGHT}">и сколько их нужно на билет.</text>

<!-- плашка с примером -->
<rect x="96" y="666" width="672" height="146" rx="18" fill="{ACCENT}"/>
<text x="124" y="708" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ПРИМЕР</text>
<text x="124" y="750" class="m" font-size="29" font-weight="800" fill="{INK}">3 560 ₽ в магазине → 53 мили</text>
<text x="124" y="790" class="m" font-size="26" font-weight="600" fill="{INK}">при кэшбэке 1,5% в категории</text>

<!-- главная цифра -->
<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">КУРС В ПУТЕШЕСТВИЯХ</text>
<text x="1504" y="318" text-anchor="end" class="m" font-size="150" font-weight="800" letter-spacing="-5" fill="{WHITE}">1 к 1</text>
<text x="1504" y="378" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">1 миля = 1 ₽ за билет в Т-Банк Путешествиях</text>

<!-- шкала -->
<text x="820" y="566" class="m" font-size="22" font-weight="800" fill="{WHITE}">ПОРОГ КОМПЕНСАЦИИ</text>
<text x="1504" y="566" text-anchor="end" class="m" font-size="22" font-weight="500" fill="{LIGHT}">6 000 миль — минимум</text>
<rect x="820" y="588" width="684" height="32" rx="16" fill="#1c2028" stroke="#2e3440"/>
<rect x="820" y="588" width="228" height="32" rx="16" fill="url(#cbar)"/>
<line x1="1048" y1="580" x2="1048" y2="628" stroke="#0a0d14" stroke-width="2" opacity=".55"/>
<line x1="1276" y1="576" x2="1276" y2="632" stroke="{WHITE}" stroke-width="2" opacity=".7"/>
<circle cx="1048" cy="604" r="5.5" fill="#0a0d14" stroke="{WHITE}" stroke-width="2"/>
<circle cx="1276" cy="604" r="8" fill="{WHITE}" stroke="#0a0d14" stroke-width="3"/>
<g class="m" font-size="22" font-weight="500" fill="{LIGHT}">
  <text x="820" y="664" class="dm" font-weight="400">0</text>
  <text x="1048" y="664" text-anchor="middle"><tspan class="dm" font-weight="400">6</tspan> тыс.</text>
  <text x="1276" y="664" text-anchor="middle"><tspan class="dm" font-weight="400">12</tspan> тыс.</text>
  <text x="1504" y="664" text-anchor="end"><tspan class="dm" font-weight="400">18</tspan> тыс.</text>
</g>
<text x="820" y="710" class="m" font-size="22" font-weight="500" fill="{LIGHT}">меньше 6 000 миль компенсировать нельзя</text>
<text x="820" y="746" class="m" font-size="22" font-weight="500" fill="{LIGHT}">билет должен стоить от 4 000 ₽</text>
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
<ellipse cx="1090" cy="590" rx="540" ry="360" fill="url(#kglow)"/>

<!-- плашка-рубрика -->
<rect x="298" y="222" width="500" height="48" rx="24" fill="{ACCENT}"/>
<text x="548" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">БАНКОВСКИЕ КАРТЫ · РАЗБОР</text>

<!-- заголовок -->
<text x="296" y="404" class="serif" font-size="134" letter-spacing="-3" fill="{ACCENT}">Мили</text>
<text x="296" y="510" class="serif" font-size="88" letter-spacing="-2.4" fill="{WHITE}">не километры</text>
<text x="300" y="590" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Как дебетовая карта All Airlines</text>
<text x="300" y="634" class="m" font-size="30" font-weight="500" fill="{LIGHT}">начисляет мили за покупки</text>
<text x="300" y="678" class="m" font-size="24" font-weight="500" fill="{LIGHT}">3 560 ₽ в магазине → 53 мили</text>

<!-- главная цифра -->
<text x="1300" y="264" text-anchor="end" class="m" font-size="28" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">КУРС В ПУТЕШЕСТВИЯХ</text>
<text x="1300" y="372" text-anchor="end" class="m" font-size="132" font-weight="800" letter-spacing="-4" fill="{WHITE}">1 к 1</text>
<text x="1300" y="426" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">1 миля = 1 ₽ за билет</text>
<text x="1300" y="464" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">в Т-Банк Путешествиях</text>

<!-- синяя плашка-дополнение -->
<rect x="880" y="486" width="420" height="170" rx="18" fill="{ACCENT}"/>
<text x="1090" y="536" text-anchor="middle" class="m" font-size="36" font-weight="800" fill="{INK}">6 000 миль —</text>
<text x="1090" y="580" text-anchor="middle" class="m" font-size="28" font-weight="700" fill="{INK}">минимум для билета</text>
<text x="1090" y="622" text-anchor="middle" class="m" font-size="28" font-weight="700" fill="{INK}">от 4 000 ₽</text>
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
<title id="ktitle">Мили карты All Airlines — не километры</title>
<desc id="kdesc">Мили — бонус за покупки, а не единица расстояния. Курс в Т-Банк Путешествиях 1 миля = 1 ₽ за билет, минимальная компенсация 6 000 миль при цене билета от 4 000 ₽.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_figure(dm_chars):
    W, H = 1200, 640
    dm_chars.update("0123456789 .,₽·—")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="540" rx="420" ry="240" fill="url(#fglow)"/>

<!-- шапка -->
<rect x="56" y="34" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">МИЛИ ALL AIRLINES · ПРИМЕР</text>
<text x="54" y="114" class="serif" font-size="52" letter-spacing="-1" fill="{WHITE}">Сколько миль начислят за траты</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

<!-- формула -->
<text x="56" y="180" class="m" font-size="20" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ФОРМУЛА</text>
<text x="196" y="180" class="m" font-size="24" font-weight="500" fill="{LIGHT}">Мили = сумма покупки ÷ 100 × ставка кэшбэка</text>

<!-- пример -->
<text x="56" y="226" class="m" font-size="20" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ПРИМЕР</text>
<text x="196" y="226" class="m" font-size="24" font-weight="700" fill="{WHITE}">3 560 ₽ в магазине · ставка 1,5%</text>
<text x="196" y="264" class="m" font-size="24" font-weight="500" fill="{LIGHT}">3 560 ÷ 100 × 1,5 = 53,4 → <tspan font-weight="800" fill="{WHITE}">53 мили</tspan></text>
<line x1="56" y1="296" x2="1144" y2="296" stroke="#2a2e37"/>

<!-- траты за месяц -->
<text x="56" y="338" class="m" font-size="24" font-weight="500" fill="{LIGHT}">При тратах <tspan font-weight="800" fill="{WHITE}">144 000 ₽ в месяц</tspan> по ставке 1,5%</text>
<text x="56" y="392" class="m" font-size="20" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ЗА МЕСЯЦ</text>
<text x="56" y="448" class="m" font-size="58" font-weight="800" letter-spacing="-2" fill="{WHITE}">2 160<tspan font-size="30" font-weight="600" letter-spacing="0" fill="{LIGHT}"> миль</tspan></text>
<text x="560" y="392" class="m" font-size="20" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ЗА 3 МЕСЯЦА</text>
<text x="560" y="448" class="m" font-size="58" font-weight="800" letter-spacing="-2" fill="{WHITE}">6 480<tspan font-size="30" font-weight="600" letter-spacing="0" fill="{LIGHT}"> миль</tspan></text>

<!-- плашка -->
<rect x="56" y="480" width="1088" height="94" rx="18" fill="{ACCENT}"/>
<text x="84" y="518" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ХВАТИТ НА МИНИМАЛЬНУЮ КОМПЕНСАЦИЮ</text>
<text x="84" y="556" class="m" font-size="29" font-weight="800" fill="{INK}">6 480 миль за 3 месяца — больше порога 6 000 миль</text>

<!-- нижние подписи -->
<text x="56" y="602" class="m" font-size="21" font-weight="500" fill="{LIGHT}">В Т-Банк Путешествиях 1 миля = 1 ₽ · билет должен стоить от 4 000 ₽</text>
<text x="56" y="628" class="m" font-size="19" font-weight="500" fill="{LIGHT}">На сторонних сайтах курс зависит от цены билета: 6 000 миль за билет 4 000–6 000 ₽</text>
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
<title id="title">Сколько миль начислят за траты по карте All Airlines</title>
<desc id="desc">Пример расчёта миль: покупка 3 560 ₽ в магазине при ставке 1,5% даёт 53 мили. При тратах 144 000 ₽ в месяц это 2 160 миль за месяц и 6 480 миль за 3 месяца — больше порога компенсации 6 000 миль. Билет от 4 000 ₽, в Т-Банк Путешествиях 1 миля = 1 ₽; на сторонних сайтах 6 000 миль за билет 4 000–6 000 ₽.</desc>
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
