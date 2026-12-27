#!/usr/bin/env python3
"""Собирает обложку, карточку и схему статьи «Подушка или досрочное погашение».

Запуск:
    python tools/make-podushka-pogashenie-art.py

Оформление — серия «Blue Plate»: тёмный градиент, синие акценты, крупная
типографика, синие плашки для ключевых мыслей. Цифры примера — условные:
кредит 1 000 000 ₽ под 18% на 5 лет, взнос 200 000 ₽ через 12 месяцев,
вклад под 14% на 48 месяцев. Они совпадают с расчётом в статье.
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

<rect x="90" y="64" width="456" height="48" rx="24" fill="{ACCENT}"/>
<text x="318" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ЛИЧНЫЕ ФИНАНСЫ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<text x="90" y="296" class="serif" font-size="150" letter-spacing="-4" fill="{ACCENT}">Подушка</text>
<text x="90" y="400" class="serif" font-size="88" letter-spacing="-2.5" fill="{WHITE}">или досрочное</text>
<text x="90" y="492" class="serif" font-size="88" letter-spacing="-2.5" fill="{WHITE}">погашение?</text>
<text x="96" y="548" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Что важнее и в каком порядке</text>
<text x="96" y="590" class="m" font-size="30" font-weight="500" fill="{LIGHT}">направлять свободные деньги.</text>

<rect x="96" y="640" width="664" height="150" rx="18" fill="{ACCENT}"/>
<text x="124" y="680" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">КОРОТКО</text>
<text x="124" y="724" class="m" font-size="29" font-weight="800" fill="{INK}">Сначала подушка — 3–6 месяцев</text>
<text x="124" y="762" class="m" font-size="29" font-weight="800" fill="{INK}">расходов, потом досрочное погашение</text>

<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">ПОРЯДОК ДЕЙСТВИЙ</text>

<rect x="820" y="186" width="684" height="140" rx="18" fill="{ACCENT}"/>
<text x="848" y="222" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">1 · ПОДУШКА</text>
<text x="848" y="266" class="m" font-size="40" font-weight="800" fill="{INK}">3–6 месяцев расходов</text>
<text x="848" y="302" class="m" font-size="21" font-weight="600" fill="{INK}">базовый ориентир; при ипотеке и детях — от 6 месяцев</text>

<text x="1162" y="362" text-anchor="middle" class="m" font-size="34" font-weight="800" fill="{ACCENT}">↓</text>

<rect x="820" y="374" width="684" height="156" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="848" y="410" class="m" font-size="21" font-weight="800" fill="{ACCENT}" letter-spacing="1.4">2 · ДОСРОЧНОЕ ПОГАШЕНИЕ</text>
<text x="848" y="450" class="m" font-size="30" font-weight="800" fill="{WHITE}">если резерв уже собран</text>
<text x="848" y="486" class="m" font-size="23" font-weight="500" fill="{LIGHT}">в примере: взнос 200 000 ₽ через год</text>
<text x="848" y="516" class="m" font-size="23" font-weight="500" fill="{LIGHT}">экономит 163 884 ₽ на процентах</text>

<rect x="820" y="548" width="684" height="112" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="848" y="584" class="m" font-size="21" font-weight="800" fill="{ACCENT}" letter-spacing="1.4">3 · ВКЛАД</text>
<text x="848" y="622" class="m" font-size="26" font-weight="800" fill="{WHITE}">если доходность выше ставки по кредиту</text>

<text x="820" y="706" class="m" font-size="20" font-weight="500" fill="{DIM}">Ставки и суммы в примере условные</text>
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
<title id="ctitle">Подушка или досрочное погашение: что сначала</title>
<desc id="cdesc">Обложка статьи. Порядок действий: сначала подушка безопасности на 3–6 месяцев обязательных расходов, затем досрочное погашение, если резерв уже собран, и вклад, если его доходность выше ставки по кредиту. В примере взнос 200 000 ₽ через год экономит 163 884 ₽ на процентах.</desc>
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

<rect x="298" y="222" width="456" height="48" rx="24" fill="{ACCENT}"/>
<text x="526" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ЛИЧНЫЕ ФИНАНСЫ · РАЗБОР</text>

<text x="296" y="404" class="serif" font-size="132" letter-spacing="-3" fill="{ACCENT}">Подушка</text>
<text x="296" y="498" class="serif" font-size="80" letter-spacing="-2.4" fill="{WHITE}">или досрочное</text>
<text x="296" y="580" class="serif" font-size="80" letter-spacing="-2.4" fill="{WHITE}">погашение?</text>
<text x="300" y="640" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Что важнее и в каком порядке</text>
<text x="300" y="682" class="m" font-size="30" font-weight="500" fill="{LIGHT}">направлять свободные деньги</text>

<text x="1300" y="264" text-anchor="end" class="m" font-size="28" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">СНАЧАЛА</text>
<text x="1300" y="370" text-anchor="end" class="m" font-size="128" font-weight="800" letter-spacing="-3" fill="{WHITE}">3–6<tspan font-size="44" font-weight="600" letter-spacing="0" fill="{LIGHT}"> месяцев</tspan></text>
<text x="1300" y="424" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">обязательных расходов,</text>
<text x="1300" y="462" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">а не зарплат</text>

<rect x="880" y="496" width="420" height="152" rx="18" fill="{ACCENT}"/>
<text x="1090" y="538" text-anchor="middle" class="m" font-size="19" font-weight="800" fill="{INK}" letter-spacing="1.2">ПОТОМ</text>
<text x="1090" y="584" text-anchor="middle" class="m" font-size="30" font-weight="800" fill="{INK}">досрочное погашение,</text>
<text x="1090" y="624" text-anchor="middle" class="m" font-size="26" font-weight="700" fill="{INK}">если резерв уже собран</text>

<text x="300" y="754" class="m" font-size="24" font-weight="500" fill="{LIGHT}">Сравните ставку по кредиту с доходностью вклада</text>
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
<title id="ktitle">Подушка или досрочное погашение — что сначала</title>
<desc id="kdesc">Сначала подушка безопасности — 3–6 месяцев обязательных расходов, а не зарплат. Потом досрочное погашение, если резерв уже собран. Сравните ставку по кредиту с доходностью вклада.</desc>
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
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ПОДУШКА ИЛИ ДОСРОЧНОЕ ПОГАШЕНИЕ · ПОРЯДОК</text>
<text x="54" y="114" class="serif" font-size="48" letter-spacing="-1" fill="{WHITE}">Сначала резерв, потом досрочное погашение</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

<!-- шаг 1 -->
<rect x="56" y="166" width="330" height="256" rx="18" fill="{ACCENT}"/>
<text x="80" y="202" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ШАГ 1 · ВСЕГДА</text>
<text x="80" y="250" class="m" font-size="34" font-weight="800" fill="{INK}">Подушка</text>
<text x="80" y="304" class="m" font-size="40" font-weight="800" fill="{INK}">3–6 месяцев</text>
<text x="80" y="336" class="m" font-size="22" font-weight="700" fill="{INK}">обязательных расходов</text>
<text x="80" y="372" class="m" font-size="19" font-weight="600" fill="{INK}">при ипотеке и детях —</text>
<text x="80" y="396" class="m" font-size="19" font-weight="600" fill="{INK}">ориентир от 6 месяцев</text>

<!-- шаг 2 -->
<rect x="426" y="166" width="330" height="256" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="450" y="202" class="m" font-size="19" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ШАГ 2 · РЕЗЕРВ ЕСТЬ</text>
<text x="450" y="246" class="m" font-size="29" font-weight="800" fill="{WHITE}">Досрочное</text>
<text x="450" y="278" class="m" font-size="29" font-weight="800" fill="{WHITE}">погашение</text>
<text x="450" y="314" class="m" font-size="19" font-weight="500" fill="{LIGHT}">сокращайте срок —</text>
<text x="450" y="338" class="m" font-size="19" font-weight="500" fill="{LIGHT}">экономия больше</text>
<text x="450" y="382" class="m" font-size="32" font-weight="800" fill="{WHITE}">163 884 ₽</text>
<text x="450" y="406" class="m" font-size="18" font-weight="500" fill="{LIGHT}">экономия в примере</text>

<!-- шаг 3 -->
<rect x="796" y="166" width="348" height="256" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="820" y="202" class="m" font-size="19" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ШАГ 3 · АЛЬТЕРНАТИВА</text>
<text x="820" y="250" class="m" font-size="32" font-weight="800" fill="{WHITE}">Вклад</text>
<text x="820" y="288" class="m" font-size="20" font-weight="500" fill="{LIGHT}">если доходность после</text>
<text x="820" y="314" class="m" font-size="20" font-weight="500" fill="{LIGHT}">налога выше ставки</text>
<text x="820" y="340" class="m" font-size="20" font-weight="500" fill="{LIGHT}">по кредиту</text>
<text x="820" y="386" class="m" font-size="32" font-weight="800" fill="{WHITE}">149 001 ₽</text>
<text x="820" y="410" class="m" font-size="18" font-weight="500" fill="{LIGHT}">доход за 48 месяцев</text>

<!-- стрелки -->
<text x="406" y="304" text-anchor="middle" class="m" font-size="26" font-weight="800" fill="{ACCENT}">→</text>
<text x="776" y="304" text-anchor="middle" class="m" font-size="26" font-weight="800" fill="{ACCENT}">→</text>

<!-- плашка -->
<rect x="56" y="440" width="1088" height="112" rx="18" fill="{ACCENT}"/>
<text x="84" y="474" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ПРАВИЛО</text>
<text x="84" y="508" class="m" font-size="26" font-weight="800" fill="{INK}">Сравнивайте не только доходность, но и ликвидность:</text>
<text x="84" y="538" class="m" font-size="24" font-weight="700" fill="{INK}">досрочное погашение необратимо, вклад оставляет деньги доступными</text>

<text x="56" y="590" class="m" font-size="19" font-weight="500" fill="{LIGHT}">Пример условный: кредит 1 000 000 ₽ под 18% на 5 лет, взнос 200 000 ₽ через год,</text>
<text x="56" y="618" class="m" font-size="19" font-weight="500" fill="{LIGHT}">вклад под 14% на 48 месяцев. Не индивидуальная финансовая рекомендация.</text>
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
<title id="title">Подушка или досрочное погашение: порядок шагов</title>
<desc id="desc">Схема: шаг 1 — подушка 3–6 месяцев обязательных расходов (при ипотеке и детях — от 6 месяцев). Шаг 2 — досрочное погашение, если резерв собран: в примере взнос 200 000 ₽ экономит 163 884 ₽. Шаг 3 — вклад, если доходность после налога выше ставки по кредиту: 149 001 ₽ за 48 месяцев. Сравнивайте доходность и ликвидность.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-podushka-pogashenie.svg": build_cover(dm_chars),
        "cover-podushka-pogashenie-card.svg": build_card(dm_chars),
        "fig-podushka-pogashenie.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
