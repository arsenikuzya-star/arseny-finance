#!/usr/bin/env python3
"""Собирает обложку, карточку и схему статьи о налоговом вычете за лечение, обучение и спорт.

Запуск:
    python tools/make-nalogovyy-vychet-art.py

Оформление — серия «Blue Plate»: тёмный градиент, синие плашки,
крупные подписи и контрастный светлый текст. Цифры — на 28.12.2026:
общий лимит 150 000 ₽ (возврат до 19 500 ₽), обучение детей — 110 000 ₽
на ребёнка (до 14 300 ₽), дорогостоящее лечение — без лимита.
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
    dm_chars.update("0123456789 .,₽·—%×−/kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1180" cy="650" rx="500" ry="340" fill="url(#cglow)"/>

<rect x="90" y="64" width="270" height="48" rx="24" fill="{ACCENT}"/>
<text x="225" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">НАЛОГИ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<text x="90" y="264" class="serif" font-size="138" letter-spacing="-4" fill="{ACCENT}">Налоговый</text>
<text x="90" y="398" class="serif" font-size="126" letter-spacing="-3" fill="{WHITE}">вычет</text>
<text x="96" y="472" class="m" font-size="30" font-weight="500" fill="{LIGHT}">за лечение, обучение и спорт:</text>
<text x="96" y="514" class="m" font-size="30" font-weight="500" fill="{LIGHT}">как вернуть <tspan font-weight="800" fill="{WHITE}">13% расходов</tspan></text>

<rect x="96" y="580" width="716" height="152" rx="18" fill="{ACCENT}"/>
<text x="124" y="620" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ОБЩИЙ ЛИМИТ РАСХОДОВ ЗА ГОД</text>
<text x="124" y="672" class="m" font-size="46" font-weight="800" letter-spacing="-1" fill="{INK}">150 000 ₽</text>
<text x="124" y="708" class="m" font-size="24" font-weight="800" fill="{INK}">возврат — до 19 500 ₽ при ставке 13%</text>

<text x="1504" y="160" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.4" fill="{ACCENT}">СКОЛЬКО ВЕРНУТ</text>
<text x="1504" y="300" text-anchor="end" class="m" font-size="132" font-weight="800" letter-spacing="-4" fill="{WHITE}">13%</text>
<text x="1504" y="352" text-anchor="end" class="m" font-size="26" font-weight="500" fill="{LIGHT}">от расходов в пределах лимита,</text>
<text x="1504" y="388" text-anchor="end" class="m" font-size="26" font-weight="500" fill="{LIGHT}">но не больше уплаченного НДФЛ</text>

<text x="1504" y="482" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.4" fill="{ACCENT}">ОБУЧЕНИЕ ДЕТЕЙ</text>
<text x="1504" y="572" text-anchor="end" class="m" font-size="84" font-weight="800" letter-spacing="-2" fill="{WHITE}">110 000 ₽</text>
<text x="1504" y="612" text-anchor="end" class="m" font-size="24" font-weight="500" fill="{LIGHT}">на каждого ребёнка в год — до 14 300 ₽</text>

<text x="96" y="800" class="m" font-size="20" font-weight="500" fill="{DIM}">Дорогостоящее лечение — без лимита. Данные на 28.12.2026</text>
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
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ctitle cdesc">
<title id="ctitle">Налоговый вычет за лечение, обучение и спорт — как вернуть 13% расходов</title>
<desc id="cdesc">Обложка статьи о социальном налоговом вычете. Общий лимит расходов — 150 000 ₽ в год, возврат до 19 500 ₽ при ставке 13%. Обучение детей — 110 000 ₽ на каждого ребёнка в год, возврат до 14 300 ₽. Дорогостоящее лечение — без лимита. Вернуть можно не больше уплаченного НДФЛ.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_card(dm_chars):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—%×−/kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#kbg)"/>
<ellipse cx="1090" cy="590" rx="540" ry="360" fill="url(#kglow)"/>

<rect x="298" y="222" width="270" height="48" rx="24" fill="{ACCENT}"/>
<text x="433" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">НАЛОГИ · РАЗБОР</text>

<text x="296" y="386" class="serif" font-size="98" letter-spacing="-2.4" fill="{ACCENT}">Налоговый</text>
<text x="296" y="468" class="serif" font-size="82" letter-spacing="-2" fill="{WHITE}">вычет</text>
<text x="300" y="532" class="m" font-size="28" font-weight="500" fill="{LIGHT}">за лечение, обучение и спорт</text>
<text x="300" y="572" class="m" font-size="28" font-weight="500" fill="{LIGHT}">верните <tspan font-weight="800" fill="{WHITE}">13% расходов</tspan></text>
<text x="300" y="656" class="m" font-size="24" font-weight="500" fill="{LIGHT}">3 года — срок, за который можно заявить вычет</text>

<text x="1300" y="264" text-anchor="end" class="m" font-size="26" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ОБЩИЙ ЛИМИТ</text>
<text x="1300" y="360" text-anchor="end" class="m" font-size="84" font-weight="800" letter-spacing="-2.5" fill="{WHITE}">150 000 ₽</text>
<text x="1300" y="404" text-anchor="end" class="m" font-size="26" font-weight="500" fill="{LIGHT}">в год — возврат до 19 500 ₽</text>

<rect x="880" y="456" width="420" height="144" rx="18" fill="{ACCENT}"/>
<text x="1090" y="496" text-anchor="middle" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ОБУЧЕНИЕ ДЕТЕЙ</text>
<text x="1090" y="556" text-anchor="middle" class="m" font-size="52" font-weight="800" letter-spacing="-1" fill="{INK}">110 000 ₽</text>
<text x="1090" y="588" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}">на ребёнка — до 14 300 ₽</text>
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
<title id="ktitle">Налоговый вычет за лечение, обучение и спорт — главное</title>
<desc id="kdesc">Общий лимит 150 000 ₽ расходов в год и возврат до 19 500 ₽ при ставке 13%. Обучение детей — 110 000 ₽ на ребёнка, возврат до 14 300 ₽. Заявить вычет можно за три предыдущих года.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_figure(dm_chars):
    W, H = 1200, 640
    dm_chars.update("0123456789 .,₽·—%×−/=kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="540" rx="420" ry="240" fill="url(#fglow)"/>

<rect x="56" y="34" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">СОЦИАЛЬНЫЙ ВЫЧЕТ · ЛИМИТЫ И ВОЗВРАТ</text>
<text x="54" y="112" class="serif" font-size="50" letter-spacing="-1" fill="{WHITE}">Сколько вернут с расходов за год</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

<!-- карточка 1: общий лимит -->
<rect x="56" y="168" width="340" height="200" rx="16" fill="{ACCENT}" stroke="{ACCENT}"/>
<text x="80" y="200" class="m" font-size="15" font-weight="800" letter-spacing="1.1" fill="{INK}">ОБЩИЙ ЛИМИТ</text>
<text x="80" y="254" class="m" font-size="40" font-weight="800" letter-spacing="-1" fill="{INK}">150 000 ₽</text>
<text x="80" y="290" class="m" font-size="18" font-weight="600" fill="{INK}">лечение, своё обучение, спорт,</text>
<text x="80" y="314" class="m" font-size="18" font-weight="600" fill="{INK}">ДМС и пенсионные взносы</text>
<text x="80" y="348" class="m" font-size="18" font-weight="800" fill="{INK}">возврат — до 19 500 ₽</text>

<!-- карточка 2: обучение детей -->
<rect x="430" y="168" width="340" height="200" rx="16" fill="#1c2028" stroke="#2e3440"/>
<text x="454" y="200" class="m" font-size="15" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ОБУЧЕНИЕ ДЕТЕЙ</text>
<text x="454" y="254" class="m" font-size="40" font-weight="800" letter-spacing="-1" fill="{WHITE}">110 000 ₽</text>
<text x="454" y="290" class="m" font-size="18" font-weight="500" fill="{LIGHT}">на каждого ребёнка в год,</text>
<text x="454" y="314" class="m" font-size="18" font-weight="500" fill="{LIGHT}">в сумме на обоих родителей</text>
<text x="454" y="348" class="m" font-size="17" font-weight="800" fill="{ACCENT}">до 14 300 ₽ на ребёнка</text>

<!-- карточка 3: дорогостоящее лечение -->
<rect x="804" y="168" width="340" height="200" rx="16" fill="#1c2028" stroke="#2e3440"/>
<text x="828" y="200" class="m" font-size="15" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ДОРОГОСТОЯЩЕЕ ЛЕЧЕНИЕ</text>
<text x="828" y="254" class="m" font-size="40" font-weight="800" letter-spacing="-1" fill="{WHITE}">Без лимита</text>
<text x="828" y="290" class="m" font-size="18" font-weight="500" fill="{LIGHT}">13% от всей суммы расходов</text>
<text x="828" y="314" class="m" font-size="18" font-weight="500" fill="{LIGHT}">по перечню Правительства РФ</text>
<text x="828" y="348" class="m" font-size="17" font-weight="800" fill="{ACCENT}">не больше уплаченного НДФЛ</text>

<!-- формула -->
<rect x="56" y="390" width="1088" height="66" rx="16" fill="#1c2028" stroke="#2e3440"/>
<text x="84" y="431" class="m" font-size="24" font-weight="800" fill="{WHITE}">Возврат = расходы в пределах лимита <tspan fill="{ACCENT}">× 13%</tspan>, но не больше уплаченного НДФЛ</text>

<!-- примеры -->
<rect x="56" y="478" width="260" height="108" rx="14" fill="#1c2028" stroke="#2e3440"/>
<text x="80" y="506" class="m" font-size="14" font-weight="800" letter-spacing="1" fill="{ACCENT}">РАСХОДЫ 100 000 ₽</text>
<text x="80" y="548" class="m" font-size="28" font-weight="800" letter-spacing="-.6" fill="{WHITE}">13 000 ₽</text>
<text x="80" y="572" class="m" font-size="15.5" font-weight="500" fill="{LIGHT}">возврат 13%</text>

<rect x="332" y="478" width="260" height="108" rx="14" fill="#1c2028" stroke="#2e3440"/>
<text x="356" y="506" class="m" font-size="14" font-weight="800" letter-spacing="1" fill="{ACCENT}">РАСХОДЫ 150 000 ₽</text>
<text x="356" y="548" class="m" font-size="28" font-weight="800" letter-spacing="-.6" fill="{WHITE}">19 500 ₽</text>
<text x="356" y="572" class="m" font-size="15.5" font-weight="500" fill="{LIGHT}">лимит выбран полностью</text>

<rect x="608" y="478" width="260" height="108" rx="14" fill="#1c2028" stroke="#2e3440"/>
<text x="632" y="506" class="m" font-size="14" font-weight="800" letter-spacing="1" fill="{ACCENT}">РАСХОДЫ 200 000 ₽</text>
<text x="632" y="548" class="m" font-size="28" font-weight="800" letter-spacing="-.6" fill="{WHITE}">19 500 ₽</text>
<text x="632" y="572" class="m" font-size="15.5" font-weight="500" fill="{LIGHT}">сверх лимита не считается</text>

<rect x="884" y="478" width="260" height="108" rx="14" fill="#1c2028" stroke="#2e3440"/>
<text x="908" y="506" class="m" font-size="14" font-weight="800" letter-spacing="1" fill="{ACCENT}">РЕБЁНОК 110 000 ₽</text>
<text x="908" y="548" class="m" font-size="28" font-weight="800" letter-spacing="-.6" fill="{WHITE}">14 300 ₽</text>
<text x="908" y="572" class="m" font-size="15.5" font-weight="500" fill="{LIGHT}">отдельный лимит</text>

<text x="56" y="622" class="m" font-size="17" font-weight="500" fill="{LIGHT}">Ставка 13% и уплаченный НДФЛ не меньше возврата. Суммы в примерах условные. Данные на 28.12.2026.</text>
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
<title id="title">Социальный налоговый вычет: лимиты и расчёт возврата</title>
<desc id="desc">Схема: общий лимит расходов 150 000 ₽ в год даёт возврат до 19 500 ₽ при ставке 13%. Обучение детей — отдельный лимит 110 000 ₽ на каждого ребёнка и до 14 300 ₽ возврата. Дорогостоящее лечение — без лимита. Возврат равен расходам в пределах лимита, умноженным на 13%, но не больше уплаченного НДФЛ. Примеры: расходы 100 000 ₽ — возврат 13 000 ₽; 150 000 ₽ — 19 500 ₽; 200 000 ₽ — 19 500 ₽; обучение ребёнка 110 000 ₽ — 14 300 ₽.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-nalogovyy-vychet.svg": build_cover(dm_chars),
        "cover-nalogovyy-vychet-card.svg": build_card(dm_chars),
        "fig-nalogovyy-vychet.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
