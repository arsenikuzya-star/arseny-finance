#!/usr/bin/env python3
"""Собирает обложку, иллюстрацию и карточку статьи о досрочном погашении ипотеки.

Запуск:
    python tools/make-mortgage-early-repayment-art.py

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

<rect x="90" y="64" width="290" height="48" rx="24" fill="{ACCENT}"/>
<text x="235" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ИПОТЕКА · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<text x="90" y="270" class="serif" font-size="146" letter-spacing="-4" fill="{ACCENT}">Досрочное</text>
<text x="90" y="404" class="serif" font-size="118" letter-spacing="-3" fill="{WHITE}">погашение</text>
<text x="96" y="508" class="m" font-size="30" font-weight="500" fill="{LIGHT}">ипотеки: как уведомить банк и выбрать —</text>
<text x="96" y="550" class="m" font-size="30" font-weight="500" fill="{LIGHT}">сократить срок или уменьшить платёж.</text>

<rect x="96" y="636" width="672" height="150" rx="18" fill="{ACCENT}"/>
<text x="124" y="678" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ГЛАВНОЕ ПРАВИЛО</text>
<text x="124" y="722" class="m" font-size="29" font-weight="800" fill="{INK}">Уведомить банк — не менее чем</text>
<text x="124" y="760" class="m" font-size="29" font-weight="800" fill="{INK}">за 30 календарных дней</text>

<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">ПОРЯДОК</text>
<text x="1504" y="318" text-anchor="end" class="m" font-size="128" font-weight="800" letter-spacing="-4" fill="{WHITE}">30 дней</text>
<text x="1504" y="378" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">минимальный срок уведомления,</text>
<text x="1504" y="418" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">если договор не короче</text>

<text x="820" y="566" class="m" font-size="22" font-weight="800" fill="{WHITE}">УВЕДОМЛЕНИЕ</text>
<text x="1504" y="566" text-anchor="end" class="m" font-size="22" font-weight="500" fill="{LIGHT}">ПЛАТЁЖ</text>
<rect x="820" y="588" width="684" height="32" rx="16" fill="#1c2028" stroke="#2e3440"/>
<rect x="820" y="588" width="410" height="32" rx="16" fill="url(#cbar)"/>
<line x1="1230" y1="578" x2="1230" y2="630" stroke="{WHITE}" stroke-width="2"/>
<circle cx="1230" cy="604" r="8" fill="{WHITE}" stroke="#0a0d14" stroke-width="3"/>
<circle cx="820" cy="604" r="8" fill="{ACCENT}" stroke="#0a0d14" stroke-width="3"/>
<text x="820" y="666" class="m" font-size="22" font-weight="500" fill="{LIGHT}">заявление в банк</text>
<text x="1230" y="666" text-anchor="middle" class="m" font-size="22" font-weight="500" fill="{LIGHT}">расчёт банка</text>
<text x="1504" y="666" text-anchor="end" class="m" font-size="22" font-weight="500" fill="{LIGHT}">день платежа</text>
<text x="820" y="712" class="m" font-size="22" font-weight="500" fill="{LIGHT}">Если договор не устанавливает</text>
<text x="820" y="748" class="m" font-size="22" font-weight="500" fill="{LIGHT}">более короткий срок — ч. 4 ст. 11 353-ФЗ</text>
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
<title id="ctitle">Досрочное погашение ипотеки — как уведомить банк и что выбрать</title>
<desc id="cdesc">Обложка статьи о досрочном погашении ипотеки. Уведомить банк нужно не менее чем за 30 календарных дней до платежа, если договор не устанавливает более короткий срок. После уведомления банк рассчитывает сумму, заёмщик вносит платёж и получает новый график.</desc>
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

<rect x="298" y="222" width="290" height="48" rx="24" fill="{ACCENT}"/>
<text x="443" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ИПОТЕКА · РАЗБОР</text>

<text x="296" y="392" class="serif" font-size="104" letter-spacing="-2.6" fill="{ACCENT}">Досрочное</text>
<text x="296" y="480" class="serif" font-size="76" letter-spacing="-2.2" fill="{WHITE}">погашение</text>
<text x="300" y="556" class="m" font-size="30" font-weight="500" fill="{LIGHT}">ипотеки: как уведомить банк</text>
<text x="300" y="598" class="m" font-size="30" font-weight="500" fill="{LIGHT}">и выбрать срок или платёж</text>
<text x="300" y="662" class="m" font-size="24" font-weight="500" fill="{LIGHT}">30 дней на уведомление банка</text>

<text x="1300" y="264" text-anchor="end" class="m" font-size="28" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ГЛАВНОЕ</text>
<text x="1300" y="360" text-anchor="end" class="m" font-size="104" font-weight="800" letter-spacing="-3" fill="{WHITE}">30 дней</text>
<text x="1300" y="414" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">минимум на уведомление,</text>
<text x="1300" y="452" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">если договор не короче</text>

<rect x="880" y="486" width="420" height="170" rx="18" fill="{ACCENT}"/>
<text x="1090" y="526" text-anchor="middle" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ЧТО ВЫБРАТЬ</text>
<text x="1090" y="570" text-anchor="middle" class="m" font-size="30" font-weight="800" fill="{INK}">срок или платёж —</text>
<text x="1090" y="610" text-anchor="middle" class="m" font-size="30" font-weight="800" fill="{INK}">решает ваш бюджет</text>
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
<title id="ktitle">Досрочное погашение ипотеки — главное</title>
<desc id="kdesc">30 дней на уведомление банка, если договор не устанавливает более короткий срок. При частичном погашении выбирают: сократить срок или уменьшить платёж.</desc>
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
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ДОСРОЧНОЕ ПОГАШЕНИЕ ИПОТЕКИ · ПОРЯДОК</text>
<text x="54" y="114" class="serif" font-size="52" letter-spacing="-1" fill="{WHITE}">Четыре шага до нового графика</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

<!-- шаг 1 -->
<rect x="56" y="176" width="250" height="210" rx="18" fill="#1c2028" stroke="#2e3440"/>
<rect x="80" y="198" width="40" height="40" rx="20" fill="{ACCENT}"/>
<text x="100" y="226" text-anchor="middle" class="m" font-size="22" font-weight="800" fill="{INK}">1</text>
<text x="80" y="278" class="m" font-size="23" font-weight="800" fill="{WHITE}">Уведомить</text>
<text x="80" y="306" class="m" font-size="23" font-weight="800" fill="{WHITE}">банк</text>
<text x="80" y="342" class="m" font-size="19" font-weight="500" fill="{LIGHT}">не менее чем за 30</text>
<text x="80" y="368" class="m" font-size="19" font-weight="500" fill="{LIGHT}">календарных дней</text>

<!-- шаг 2 -->
<rect x="326" y="176" width="250" height="210" rx="18" fill="#1c2028" stroke="#2e3440"/>
<rect x="350" y="198" width="40" height="40" rx="20" fill="{ACCENT}"/>
<text x="370" y="226" text-anchor="middle" class="m" font-size="22" font-weight="800" fill="{INK}">2</text>
<text x="350" y="278" class="m" font-size="23" font-weight="800" fill="{WHITE}">Дождаться</text>
<text x="350" y="306" class="m" font-size="23" font-weight="800" fill="{WHITE}">расчёта</text>
<text x="350" y="342" class="m" font-size="20" font-weight="500" fill="{LIGHT}">банк считает сумму</text>
<text x="350" y="368" class="m" font-size="20" font-weight="500" fill="{LIGHT}">до 5 календарных дней</text>

<!-- шаг 3 -->
<rect x="596" y="176" width="250" height="210" rx="18" fill="#1c2028" stroke="#2e3440"/>
<rect x="620" y="198" width="40" height="40" rx="20" fill="{ACCENT}"/>
<text x="640" y="226" text-anchor="middle" class="m" font-size="22" font-weight="800" fill="{INK}">3</text>
<text x="620" y="278" class="m" font-size="23" font-weight="800" fill="{WHITE}">Внести</text>
<text x="620" y="306" class="m" font-size="23" font-weight="800" fill="{WHITE}">платёж</text>
<text x="620" y="342" class="m" font-size="20" font-weight="500" fill="{LIGHT}">на счёте — не меньше</text>
<text x="620" y="368" class="m" font-size="20" font-weight="500" fill="{LIGHT}">заявленной суммы</text>

<!-- шаг 4 -->
<rect x="866" y="176" width="278" height="210" rx="18" fill="#1c2028" stroke="#2e3440"/>
<rect x="890" y="198" width="40" height="40" rx="20" fill="{ACCENT}"/>
<text x="910" y="226" text-anchor="middle" class="m" font-size="22" font-weight="800" fill="{INK}">4</text>
<text x="890" y="278" class="m" font-size="23" font-weight="800" fill="{WHITE}">Получить</text>
<text x="890" y="306" class="m" font-size="23" font-weight="800" fill="{WHITE}">новый график</text>
<text x="890" y="342" class="m" font-size="20" font-weight="500" fill="{LIGHT}">его присылают после</text>
<text x="890" y="368" class="m" font-size="20" font-weight="500" fill="{LIGHT}">частичного погашения</text>

<!-- стрелки -->
<text x="316" y="290" text-anchor="middle" class="m" font-size="26" font-weight="800" fill="{ACCENT}">→</text>
<text x="586" y="290" text-anchor="middle" class="m" font-size="26" font-weight="800" fill="{ACCENT}">→</text>
<text x="856" y="290" text-anchor="middle" class="m" font-size="26" font-weight="800" fill="{ACCENT}">→</text>

<!-- плашка -->
<rect x="56" y="432" width="1088" height="104" rx="18" fill="{ACCENT}"/>
<text x="84" y="472" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ПОСЛЕ ПОЛНОГО ПОГАШЕНИЯ</text>
<text x="84" y="514" class="m" font-size="29" font-weight="800" fill="{INK}">Запись об ипотеке погашается в течение 3 рабочих дней</text>
<text x="56" y="596" class="m" font-size="21" font-weight="500" fill="{LIGHT}">Сроки — по ч. 4, 7, 7.1, 8 ст. 11 353-ФЗ и ст. 25 102-ФЗ. Точный порядок — в договоре и приложении банка.</text>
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
<title id="title">Досрочное погашение ипотеки: четыре шага</title>
<desc id="desc">Схема: уведомить банк не менее чем за 30 календарных дней, дождаться расчёта (до 5 календарных дней), внести платёж, получить новый график. После полного погашения запись об ипотеке погашается в течение 3 рабочих дней.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-mortgage-early-repayment.svg": build_cover(dm_chars),
        "cover-mortgage-early-repayment-card.svg": build_card(dm_chars),
        "fig-mortgage-early-repayment.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
