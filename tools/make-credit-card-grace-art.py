#!/usr/bin/env python3
"""Собирает обложку, иллюстрацию и карточку статьи о льготном периоде кредитной карты.

Запуск:
    python tools/make-credit-card-grace-art.py

Оформление — серия «Blue Plate»: крупные подписи, светлый текст вместо серого,
синие плашки для ключевых мыслей.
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
<rect x="90" y="64" width="386" height="48" rx="24" fill="{ACCENT}"/>
<text x="283" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">БАНКОВСКИЕ КАРТЫ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<!-- заголовок -->
<text x="90" y="270" class="serif" font-size="146" letter-spacing="-4" fill="{ACCENT}">Льготный</text>
<text x="90" y="410" class="serif" font-size="124" letter-spacing="-3" fill="{WHITE}">период</text>
<text x="96" y="512" class="m" font-size="30" font-weight="500" fill="{LIGHT}">кредитной карты: как не платить проценты</text>
<text x="96" y="554" class="m" font-size="30" font-weight="500" fill="{LIGHT}">и не путать его с минимальным платежом.</text>

<!-- синяя плашка -->
<rect x="96" y="640" width="672" height="146" rx="18" fill="{ACCENT}"/>
<text x="124" y="682" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ГЛАВНОЕ ПРАВИЛО</text>
<text x="124" y="726" class="m" font-size="29" font-weight="800" fill="{INK}">Весь долг до даты платежа —</text>
<text x="124" y="764" class="m" font-size="29" font-weight="800" fill="{INK}">проценты 0 ₽</text>

<!-- правая часть -->
<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">КАК ЭТО РАБОТАЕТ</text>
<text x="1504" y="318" text-anchor="end" class="m" font-size="128" font-weight="800" letter-spacing="-4" fill="{WHITE}">до 55 дней</text>
<text x="1504" y="378" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">максимум на покупки: срок зависит</text>
<text x="1504" y="418" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">от даты покупки и тарифа</text>

<!-- шкала -->
<text x="820" y="566" class="m" font-size="22" font-weight="800" fill="{WHITE}">РАСЧЁТНЫЙ ПЕРИОД</text>
<text x="1504" y="566" text-anchor="end" class="m" font-size="22" font-weight="500" fill="{LIGHT}">ПЛАТЁЖНЫЙ ПЕРИОД</text>
<rect x="820" y="588" width="684" height="32" rx="16" fill="#1c2028" stroke="#2e3440"/>
<rect x="820" y="588" width="410" height="32" rx="16" fill="url(#cbar)"/>
<line x1="1230" y1="578" x2="1230" y2="630" stroke="{WHITE}" stroke-width="2"/>
<circle cx="1230" cy="604" r="8" fill="{WHITE}" stroke="#0a0d14" stroke-width="3"/>
<circle cx="820" cy="604" r="8" fill="{ACCENT}" stroke="#0a0d14" stroke-width="3"/>
<text x="820" y="666" class="m" font-size="22" font-weight="500" fill="{LIGHT}">покупка</text>
<text x="1230" y="666" text-anchor="middle" class="m" font-size="22" font-weight="500" fill="{LIGHT}">дата выписки</text>
<text x="1504" y="666" text-anchor="end" class="m" font-size="22" font-weight="500" fill="{LIGHT}">дата платежа</text>
<text x="820" y="712" class="m" font-size="22" font-weight="500" fill="{LIGHT}">до выписки — расчётный период,</text>
<text x="820" y="748" class="m" font-size="22" font-weight="500" fill="{LIGHT}">после неё — время на погашение долга</text>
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
<title id="ctitle">Льготный период кредитной карты — как не платить проценты</title>
<desc id="cdesc">Обложка статьи. Льготный период кредитной карты позволяет не платить проценты, если полностью погасить долг до даты платежа. Срок зависит от даты покупки и тарифа; у некоторых карт он достигает 55 дней на покупки.</desc>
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

<rect x="298" y="222" width="386" height="48" rx="24" fill="{ACCENT}"/>
<text x="491" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">БАНКОВСКИЕ КАРТЫ · РАЗБОР</text>

<text x="296" y="398" class="serif" font-size="128" letter-spacing="-3" fill="{ACCENT}">Льготный</text>
<text x="296" y="496" class="serif" font-size="86" letter-spacing="-2.4" fill="{WHITE}">период</text>
<text x="300" y="574" class="m" font-size="30" font-weight="500" fill="{LIGHT}">кредитной карты:</text>
<text x="300" y="616" class="m" font-size="30" font-weight="500" fill="{LIGHT}">как не платить проценты</text>
<text x="300" y="678" class="m" font-size="24" font-weight="500" fill="{LIGHT}">Весь долг вовремя — 0 ₽ процентов</text>

<text x="1300" y="264" text-anchor="end" class="m" font-size="28" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ГЛАВНОЕ ПРАВИЛО</text>
<text x="1300" y="372" text-anchor="end" class="m" font-size="132" font-weight="800" letter-spacing="-4" fill="{WHITE}">0 ₽</text>
<text x="1300" y="426" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">процентов за покупки,</text>
<text x="1300" y="464" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">если закрыть долг вовремя</text>

<rect x="880" y="486" width="420" height="170" rx="18" fill="{ACCENT}"/>
<text x="1090" y="526" text-anchor="middle" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">МИНИМАЛЬНЫЙ ПЛАТЁЖ</text>
<text x="1090" y="570" text-anchor="middle" class="m" font-size="30" font-weight="800" fill="{INK}">не продлевает</text>
<text x="1090" y="610" text-anchor="middle" class="m" font-size="30" font-weight="800" fill="{INK}">льготный период</text>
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
<title id="ktitle">Льготный период кредитной карты — главное правило</title>
<desc id="kdesc">Проценты 0 ₽, если погасить весь долг до даты платежа. Минимальный платёж не продлевает льготный период.</desc>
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
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ЛЬГОТНЫЙ ПЕРИОД · ПРИМЕР</text>
<text x="54" y="114" class="serif" font-size="52" letter-spacing="-1" fill="{WHITE}">Как считается льготный период</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

<!-- шкала: расчётный и платёжный периоды -->
<text x="56" y="198" class="m" font-size="20" font-weight="800" letter-spacing="1.1" fill="#b9c9e2">РАСЧЁТНЫЙ ПЕРИОД · ОКОЛО 30 ДНЕЙ</text>
<text x="1144" y="198" text-anchor="end" class="m" font-size="20" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ПЛАТЁЖНЫЙ ПЕРИОД · ДО 25 ДНЕЙ</text>
<rect x="56" y="222" width="1088" height="26" rx="13" fill="#1c2028" stroke="#2e3440"/>
<rect x="56" y="222" width="640" height="26" rx="13" fill="url(#fbar)"/>
<rect x="696" y="222" width="448" height="26" rx="13" fill="{ACCENT}"/>
<line x1="696" y1="196" x2="696" y2="280" stroke="{WHITE}" stroke-width="2"/>
<circle cx="56" cy="235" r="8" fill="{ACCENT}" stroke="#0a0d14" stroke-width="3"/>
<circle cx="696" cy="235" r="8" fill="{WHITE}" stroke="#0a0d14" stroke-width="3"/>
<circle cx="1144" cy="235" r="8" fill="{WHITE}" stroke="#0a0d14" stroke-width="3"/>
<text x="56" y="300" class="m" font-size="22" font-weight="600" fill="{WHITE}">покупка</text>
<text x="696" y="300" text-anchor="middle" class="m" font-size="22" font-weight="600" fill="{WHITE}">дата выписки</text>
<text x="1144" y="300" text-anchor="end" class="m" font-size="22" font-weight="600" fill="{WHITE}">дата платежа</text>

<!-- пояснение -->
<text x="56" y="356" class="m" font-size="24" font-weight="500" fill="{LIGHT}">Покупка в начале расчётного периода даёт больше дней на погашение,</text>
<text x="56" y="392" class="m" font-size="24" font-weight="500" fill="{LIGHT}">в конце периода — меньше. Всё решают дата выписки и дата платежа.</text>

<!-- плашка -->
<rect x="56" y="432" width="1088" height="104" rx="18" fill="{ACCENT}"/>
<text x="84" y="472" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ГЛАВНОЕ УСЛОВИЕ</text>
<text x="84" y="514" class="m" font-size="29" font-weight="800" fill="{INK}">Полное погашение до даты платежа — проценты 0 ₽</text>
<text x="56" y="596" class="m" font-size="21" font-weight="500" fill="{LIGHT}">Цифры на схеме — пример. Точные сроки, даты и операции смотрите в тарифе и приложении банка.</text>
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
  <linearGradient id="fbar" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#1668D8"/>
    <stop offset="1" stop-color="#2f8cff"/>
  </linearGradient>
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">
<title id="title">Как считается льготный период кредитной карты</title>
<desc id="desc">Схема: расчётный период около 30 дней заканчивается датой выписки, затем идёт платёжный период до 25 дней до даты платежа. Если полностью погасить долг до даты платежа, проценты не начисляются. Покупка в начале расчётного периода даёт больше дней на погашение, в конце — меньше.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-credit-card-grace.svg": build_cover(dm_chars),
        "cover-credit-card-grace-card.svg": build_card(dm_chars),
        "fig-credit-card-grace.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
