#!/usr/bin/env python3
"""Собирает обложку, мобильную карточку и схему статьи об ОСАГО и КАСКО.

Запуск:
    python tools/make-osago-kasko-art.py

Оформление — серия «Blue Plate»: тёмный градиент, синие плашки,
крупные подписи и встроенные сабсеты Manrope и DM Mono из базового модуля.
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

<rect x="90" y="64" width="350" height="48" rx="24" fill="{ACCENT}"/>
<text x="265" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">СТРАХОВАНИЕ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<text x="90" y="280" class="serif" font-size="150" letter-spacing="-4" fill="{ACCENT}">ОСАГО</text>
<text x="90" y="410" class="serif" font-size="112" letter-spacing="-3" fill="{WHITE}">и КАСКО</text>
<text x="96" y="490" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Чем отличаются, что входит в полис</text>
<text x="96" y="530" class="m" font-size="30" font-weight="500" fill="{LIGHT}">и как сэкономить без мифов.</text>

<rect x="96" y="606" width="660" height="166" rx="18" fill="{ACCENT}"/>
<text x="124" y="648" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ГЛАВНОЕ ОТЛИЧИЕ</text>
<text x="124" y="694" class="m" font-size="28" font-weight="800" fill="{INK}">ОСАГО — ответственность перед другими</text>
<text x="124" y="734" class="m" font-size="28" font-weight="800" fill="{INK}">КАСКО — защита вашего автомобиля</text>

<text x="1504" y="190" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">ЛИМИТЫ ОСАГО</text>
<text x="1504" y="292" text-anchor="end" class="m" font-size="88" font-weight="800" letter-spacing="-2.5" fill="{WHITE}">400 000 ₽</text>
<text x="1504" y="332" text-anchor="end" class="m" font-size="25" font-weight="500" fill="{LIGHT}">за вред имуществу каждого потерпевшего</text>
<text x="1504" y="438" text-anchor="end" class="m" font-size="88" font-weight="800" letter-spacing="-2.5" fill="{WHITE}">500 000 ₽</text>
<text x="1504" y="478" text-anchor="end" class="m" font-size="25" font-weight="500" fill="{LIGHT}">за вред жизни или здоровью каждого потерпевшего</text>

<rect x="916" y="524" width="588" height="92" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="940" y="562" class="m" font-size="24" font-weight="800" fill="{ACCENT}">ОСАГО</text>
<text x="1480" y="562" text-anchor="end" class="m" font-size="22" font-weight="600" fill="{LIGHT}">обязательно</text>
<text x="940" y="596" class="m" font-size="23" font-weight="600" fill="{WHITE}">защищает других участников</text>

<rect x="916" y="634" width="588" height="92" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="940" y="672" class="m" font-size="24" font-weight="800" fill="{ACCENT}">КАСКО</text>
<text x="1480" y="672" text-anchor="end" class="m" font-size="22" font-weight="600" fill="{LIGHT}">добровольно</text>
<text x="940" y="706" class="m" font-size="23" font-weight="600" fill="{WHITE}">защищает ваш автомобиль</text>

<text x="96" y="840" class="m" font-size="20" font-weight="500" fill="{DIM}">Суммы — по ст. 7 40-ФЗ. Состав КАСКО — по договору. Проверено 28.12.2026</text>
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
<title id="ctitle">ОСАГО и КАСКО — чем отличаются и что входит в полис</title>
<desc id="cdesc">Обложка статьи об ОСАГО и КАСКО. Главное отличие: ОСАГО — ответственность перед другими участниками, КАСКО — защита вашего автомобиля. Лимиты ОСАГО: 400 000 ₽ за вред имуществу каждого потерпевшего и 500 000 ₽ за вред жизни или здоровью каждого потерпевшего.</desc>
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

<rect x="298" y="208" width="350" height="48" rx="24" fill="{ACCENT}"/>
<text x="473" y="240" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">СТРАХОВАНИЕ · РАЗБОР</text>
<text x="1304" y="156" text-anchor="end" class="dm" font-size="19" fill="{DIM}">kuzyainvest.ru</text>

<text x="296" y="392" class="serif" font-size="118" letter-spacing="-3" fill="{ACCENT}">ОСАГО</text>
<text x="296" y="486" class="serif" font-size="86" letter-spacing="-2.4" fill="{WHITE}">и КАСКО</text>
<text x="300" y="556" class="m" font-size="30" font-weight="500" fill="{LIGHT}">чем отличаются и что входит в полис</text>
<text x="300" y="598" class="m" font-size="30" font-weight="500" fill="{LIGHT}">и как сэкономить</text>
<text x="300" y="700" class="m" font-size="20" font-weight="500" fill="{DIM}">Суммы — по ст. 7 40-ФЗ · проверено 28.12.2026</text>

<text x="1304" y="256" text-anchor="end" class="m" font-size="24" font-weight="800" letter-spacing="1.4" fill="{ACCENT}">ЛИМИТЫ ОСАГО</text>
<text x="1304" y="340" text-anchor="end" class="m" font-size="66" font-weight="800" letter-spacing="-2" fill="{WHITE}">400 000 ₽</text>
<text x="1304" y="376" text-anchor="end" class="m" font-size="23" font-weight="500" fill="{LIGHT}">имущество каждого потерпевшего</text>
<text x="1304" y="462" text-anchor="end" class="m" font-size="66" font-weight="800" letter-spacing="-2" fill="{WHITE}">500 000 ₽</text>
<text x="1304" y="498" text-anchor="end" class="m" font-size="23" font-weight="500" fill="{LIGHT}">жизнь и здоровье каждого потерпевшего</text>

<rect x="880" y="540" width="424" height="140" rx="18" fill="{ACCENT}"/>
<text x="1092" y="580" text-anchor="middle" class="m" font-size="18" font-weight="800" letter-spacing="1.2" fill="{INK}">КОРОТКО</text>
<text x="1092" y="618" text-anchor="middle" class="m" font-size="27" font-weight="800" fill="{INK}">ОСАГО — другим,</text>
<text x="1092" y="652" text-anchor="middle" class="m" font-size="27" font-weight="800" fill="{INK}">КАСКО — вам</text>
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
<title id="ktitle">ОСАГО и КАСКО — главное</title>
<desc id="kdesc">ОСАГО защищает других участников и обязательно по закону, КАСКО защищает ваш автомобиль и оформляется добровольно. Лимиты ОСАГО: 400 000 ₽ по имуществу и 500 000 ₽ по жизни и здоровью каждого потерпевшего.</desc>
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
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ОСАГО И КАСКО · КОГО ЗАЩИЩАЕТ ПОЛИС</text>
<text x="54" y="114" class="serif" font-size="52" letter-spacing="-1" fill="{WHITE}">Два полиса — два разных риска</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

<!-- ОСАГО -->
<rect x="56" y="168" width="520" height="326" rx="18" fill="#1c2028" stroke="#2e3440"/>
<rect x="80" y="190" width="132" height="38" rx="19" fill="{ACCENT}"/>
<text x="146" y="217" text-anchor="middle" class="m" font-size="20" font-weight="800" fill="{INK}" letter-spacing="1">ОСАГО</text>
<text x="552" y="216" text-anchor="end" class="m" font-size="19" font-weight="600" fill="{LIGHT}">обязательно</text>
<text x="80" y="276" class="m" font-size="27" font-weight="800" fill="{WHITE}">Отвечает за вред другим</text>
<line x1="80" y1="296" x2="552" y2="296" stroke="#2e3440"/>

<circle cx="86" cy="331" r="4" fill="{ACCENT}"/>
<text x="102" y="338" class="m" font-size="21" font-weight="500" fill="{LIGHT}">жизнь и здоровье — <tspan font-weight="800" fill="{WHITE}">до 500 000 ₽</tspan></text>
<circle cx="86" cy="371" r="4" fill="{ACCENT}"/>
<text x="102" y="378" class="m" font-size="21" font-weight="500" fill="{LIGHT}">имущество — <tspan font-weight="800" fill="{WHITE}">до 400 000 ₽</tspan></text>
<circle cx="86" cy="411" r="4" fill="{ACCENT}"/>
<text x="102" y="418" class="m" font-size="21" font-weight="500" fill="{LIGHT}">лимит — на каждого потерпевшего</text>
<text x="80" y="458" class="m" font-size="18" font-weight="500" fill="{DIM}">Не покрывает: свой автомобиль,</text>
<text x="80" y="482" class="m" font-size="18" font-weight="500" fill="{DIM}">моральный вред, упущенную выгоду</text>

<!-- КАСКО -->
<rect x="624" y="168" width="520" height="326" rx="18" fill="#1c2028" stroke="#2e3440"/>
<rect x="648" y="190" width="132" height="38" rx="19" fill="{ACCENT}"/>
<text x="714" y="217" text-anchor="middle" class="m" font-size="20" font-weight="800" fill="{INK}" letter-spacing="1">КАСКО</text>
<text x="1120" y="216" text-anchor="end" class="m" font-size="19" font-weight="600" fill="{LIGHT}">добровольно</text>
<text x="648" y="276" class="m" font-size="27" font-weight="800" fill="{WHITE}">Защищает ваш автомобиль</text>
<line x1="648" y1="296" x2="1120" y2="296" stroke="#2e3440"/>

<circle cx="654" cy="331" r="4" fill="{ACCENT}"/>
<text x="670" y="338" class="m" font-size="21" font-weight="500" fill="{LIGHT}">ущерб: ДТП, парковка, град, хулиганы</text>
<circle cx="654" cy="371" r="4" fill="{ACCENT}"/>
<text x="670" y="378" class="m" font-size="21" font-weight="500" fill="{LIGHT}">угон и полная гибель («тотал»)</text>
<circle cx="654" cy="411" r="4" fill="{ACCENT}"/>
<text x="670" y="418" class="m" font-size="21" font-weight="500" fill="{LIGHT}">риски и франшиза — по договору</text>
<text x="648" y="458" class="m" font-size="18" font-weight="500" fill="{DIM}">Полное КАСКО — ущерб и угон;</text>
<text x="648" y="482" class="m" font-size="18" font-weight="500" fill="{DIM}">частичное — только выбранные риски</text>

<!-- плашка -->
<rect x="56" y="510" width="1088" height="90" rx="18" fill="{ACCENT}"/>
<text x="84" y="540" class="m" font-size="18" font-weight="800" letter-spacing="1.2" fill="{INK}">ЗАПОМНИТЬ</text>
<text x="84" y="576" class="m" font-size="27" font-weight="800" fill="{INK}">ОСАГО — другим, КАСКО — вам: одно не заменяет другое</text>

<text x="56" y="628" class="m" font-size="20" font-weight="500" fill="{LIGHT}">Лимиты ОСАГО — ст. 7 40-ФЗ. Состав КАСКО и франшиза — по договору и правилам страхования.</text>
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
<title id="title">ОСАГО и КАСКО: кого защищает каждый полис</title>
<desc id="desc">Сравнение: ОСАГО обязательно, отвечает за вред жизни и здоровью (до 500 000 ₽) и имуществу (до 400 000 ₽) каждого потерпевшего и не покрывает свой автомобиль, моральный вред и упущенную выгоду. КАСКО добровольно, защищает ваш автомобиль от ущерба, угона и полной гибели; риски и франшиза определяются договором.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-osago-kasko.svg": build_cover(dm_chars),
        "cover-osago-kasko-card.svg": build_card(dm_chars),
        "fig-osago-kasko.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
