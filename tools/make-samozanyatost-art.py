#!/usr/bin/env python3
"""Собирает обложку, карточку и иллюстрацию-схему статьи о самозанятости.

Запуск:
    python tools/make-samozanyatost-art.py

Оформление — серия «Blue Plate»: тёмный градиент, синие плашки, крупная
типографика. Цифры — по 422-ФЗ (ред. от 04.08.2026): ставки 4% и 6%,
лимит дохода 2,4 млн ₽ в год, налоговый вычет 10 000 ₽.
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

<rect x="90" y="64" width="270" height="48" rx="24" fill="{ACCENT}"/>
<text x="225" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">НАЛОГИ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<text x="90" y="250" class="serif" font-size="96" letter-spacing="-3" fill="{ACCENT}">Самозанятость:</text>
<text x="90" y="346" class="serif" font-size="84" letter-spacing="-2" fill="{WHITE}">кому подходит,</text>
<text x="96" y="418" class="m" font-size="30" font-weight="500" fill="{LIGHT}">сколько платить и какие лимиты</text>
<text x="96" y="460" class="m" font-size="28" font-weight="500" fill="{LIGHT}">Налог на профессиональный доход: разбор</text>

<rect x="90" y="560" width="700" height="204" rx="18" fill="{ACCENT}"/>
<text x="118" y="602" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ГЛАВНОЕ</text>
<text x="118" y="646" class="m" font-size="27" font-weight="800" fill="{INK}">Ставки 4% и 6% · лимит 2,4 млн ₽ в год</text>
<text x="118" y="688" class="m" font-size="27" font-weight="800" fill="{INK}">Вычет 10 000 ₽ · декларации нет</text>
<text x="118" y="730" class="m" font-size="27" font-weight="800" fill="{INK}">Обязательных страховых взносов нет</text>

<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">ЛИМИТ ДОХОДА В ГОД</text>
<text x="1504" y="296" text-anchor="end" class="m" font-size="118" font-weight="800" letter-spacing="-3" fill="{WHITE}">2,4 млн ₽</text>
<text x="1504" y="350" text-anchor="end" class="m" font-size="26" font-weight="500" fill="{LIGHT}">нарастающим итогом с 1 января;</text>
<text x="1504" y="388" text-anchor="end" class="m" font-size="26" font-weight="500" fill="{LIGHT}">зарплата по трудовому договору не в счёт</text>

<text x="856" y="452" class="m" font-size="21" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">СТАВКИ И ВЫЧЕТ</text>
<rect x="856" y="474" width="648" height="196" rx="18" fill="#1c2028" stroke="#2e3440"/>
<line x1="1072" y1="498" x2="1072" y2="646" stroke="#2e3440"/>
<line x1="1288" y1="498" x2="1288" y2="646" stroke="#2e3440"/>

<text x="964" y="514" text-anchor="middle" class="m" font-size="18" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ФИЗЛИЦА</text>
<text x="964" y="586" text-anchor="middle" class="m" font-size="62" font-weight="800" fill="{WHITE}">4%</text>
<text x="964" y="622" text-anchor="middle" class="m" font-size="19" font-weight="500" fill="{LIGHT}">с доходов</text>
<text x="964" y="648" text-anchor="middle" class="m" font-size="19" font-weight="500" fill="{LIGHT}">от физлиц</text>

<text x="1180" y="514" text-anchor="middle" class="m" font-size="18" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ЮРЛИЦА И ИП</text>
<text x="1180" y="586" text-anchor="middle" class="m" font-size="62" font-weight="800" fill="{WHITE}">6%</text>
<text x="1180" y="622" text-anchor="middle" class="m" font-size="19" font-weight="500" fill="{LIGHT}">от организаций</text>
<text x="1180" y="648" text-anchor="middle" class="m" font-size="19" font-weight="500" fill="{LIGHT}">и ИП</text>

<text x="1396" y="514" text-anchor="middle" class="m" font-size="18" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">НАЛОГОВЫЙ ВЫЧЕТ</text>
<text x="1396" y="582" text-anchor="middle" class="m" font-size="40" font-weight="800" fill="{WHITE}">10 000 ₽</text>
<text x="1396" y="622" text-anchor="middle" class="m" font-size="19" font-weight="500" fill="{LIGHT}">уменьшает налог</text>
<text x="1396" y="648" text-anchor="middle" class="m" font-size="19" font-weight="500" fill="{LIGHT}">автоматически</text>

<text x="856" y="708" class="m" font-size="20" font-weight="500" fill="{LIGHT}">С вычетом ставка снижается до 3% и 4%, пока он не израсходован</text>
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
<title id="ctitle">Самозанятость: кому подходит, сколько платить и какие лимиты</title>
<desc id="cdesc">Обложка статьи о самозанятости (налог на профессиональный доход). Ставки 4% с доходов от физлиц и 6% от организаций и ИП, лимит дохода 2,4 млн рублей нарастающим итогом за календарный год, налоговый вычет 10 000 рублей. С вычетом ставки снижаются до 3% и 4%.</desc>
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

<rect x="298" y="196" width="270" height="48" rx="24" fill="{ACCENT}"/>
<text x="433" y="228" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">НАЛОГИ · РАЗБОР</text>

<text x="296" y="370" class="serif" font-size="104" letter-spacing="-2.6" fill="{ACCENT}">Самозанятость</text>
<text x="300" y="438" class="m" font-size="30" font-weight="500" fill="{LIGHT}">кому подходит, сколько платить</text>
<text x="300" y="480" class="m" font-size="30" font-weight="500" fill="{LIGHT}">и какие лимиты</text>

<rect x="296" y="540" width="440" height="190" rx="18" fill="{ACCENT}"/>
<text x="324" y="580" class="m" font-size="19" font-weight="800" letter-spacing="1.3" fill="{INK}">СТАВКИ</text>
<text x="324" y="642" class="m" font-size="58" font-weight="800" letter-spacing="-1.5" fill="{INK}">4% и 6%</text>
<text x="324" y="678" class="m" font-size="19" font-weight="700" fill="{INK}">4% — от физлиц</text>
<text x="324" y="706" class="m" font-size="19" font-weight="700" fill="{INK}">6% — от юрлиц и ИП</text>

<rect x="756" y="540" width="460" height="190" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="784" y="580" class="m" font-size="19" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ЛИМИТ И ВЫЧЕТ</text>
<text x="784" y="644" class="m" font-size="52" font-weight="800" letter-spacing="-1" fill="{WHITE}">2,4 млн ₽</text>
<text x="784" y="678" class="m" font-size="20" font-weight="500" fill="{LIGHT}">доход в год; вычет 10 000 ₽</text>
<text x="784" y="706" class="m" font-size="20" font-weight="500" fill="{LIGHT}">уменьшает налог автоматически</text>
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
<title id="ktitle">Самозанятость: ставки, лимит и вычет</title>
<desc id="kdesc">Карточка статьи о самозанятости: ставки 4% с доходов от физлиц и 6% от юрлиц и ИП, лимит дохода 2,4 млн рублей в год и налоговый вычет 10 000 рублей, который уменьшает налог автоматически.</desc>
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

<rect x="56" y="34" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">САМОЗАНЯТОСТЬ · НПД</text>
<text x="54" y="114" class="serif" font-size="52" letter-spacing="-1" fill="{WHITE}">Ставки, лимит и вычет</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

<!-- ставка для физлиц -->
<rect x="56" y="166" width="346" height="222" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="80" y="202" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{ACCENT}">ФИЗЛИЦА</text>
<text x="80" y="280" class="m" font-size="84" font-weight="800" letter-spacing="-2" fill="{WHITE}">4%</text>
<text x="80" y="320" class="m" font-size="21" font-weight="500" fill="{LIGHT}">с доходов от граждан</text>
<rect x="80" y="336" width="214" height="40" rx="12" fill="{ACCENT}"/>
<text x="187" y="363" text-anchor="middle" class="m" font-size="19" font-weight="800" fill="{INK}">3% с вычетом</text>

<!-- ставка для юрлиц и ИП -->
<rect x="426" y="166" width="346" height="222" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="450" y="202" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{ACCENT}">ЮРЛИЦА И ИП</text>
<text x="450" y="280" class="m" font-size="84" font-weight="800" letter-spacing="-2" fill="{WHITE}">6%</text>
<text x="450" y="320" class="m" font-size="21" font-weight="500" fill="{LIGHT}">с доходов от юрлиц и ИП</text>
<rect x="450" y="336" width="214" height="40" rx="12" fill="{ACCENT}"/>
<text x="557" y="363" text-anchor="middle" class="m" font-size="19" font-weight="800" fill="{INK}">4% с вычетом</text>

<!-- лимит дохода -->
<rect x="796" y="166" width="348" height="222" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="820" y="202" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{ACCENT}">ЛИМИТ ЗА ГОД</text>
<text x="820" y="278" class="m" font-size="58" font-weight="800" letter-spacing="-1.5" fill="{WHITE}">2,4 млн ₽</text>
<text x="820" y="320" class="m" font-size="20" font-weight="500" fill="{LIGHT}">нарастающим итогом за год</text>
<text x="820" y="348" class="m" font-size="20" font-weight="500" fill="{LIGHT}">доход по найму не в счёт</text>

<!-- вычет -->
<rect x="56" y="404" width="1088" height="118" rx="18" fill="{ACCENT}"/>
<text x="84" y="442" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">НАЛОГОВЫЙ ВЫЧЕТ — 10 000 ₽</text>
<text x="84" y="480" class="m" font-size="23" font-weight="800" fill="{INK}">Уменьшает налог: 1% с доходов от физлиц и 2% — от организаций и ИП,</text>
<text x="84" y="510" class="m" font-size="23" font-weight="800" fill="{INK}">пока сумма вычета не израсходована. Применяется автоматически.</text>

<text x="56" y="580" class="m" font-size="19" font-weight="500" fill="{LIGHT}">По ст. 4, 10 и 12 422-ФЗ. Декларация не нужна, взносы — добровольно. Проверено 28.12.2026.</text>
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
<title id="title">Самозанятость: ставки 4% и 6%, лимит 2,4 млн ₽ и вычет 10 000 ₽</title>
<desc id="desc">Схема налога на профессиональный доход: 4% с доходов от физлиц (3% с вычетом), 6% с доходов от юрлиц и ИП (4% с вычетом), лимит дохода 2,4 млн рублей нарастающим итогом за календарный год, зарплата по найму не учитывается. Налоговый вычет 10 000 рублей уменьшает налог на 1% с доходов от физлиц и 2% с доходов от организаций и ИП, пока не израсходован.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-samozanyatost.svg": build_cover(dm_chars),
        "cover-samozanyatost-card.svg": build_card(dm_chars),
        "fig-samozanyatost.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
