#!/usr/bin/env python3
"""Собирает обложку, карточку и иллюстрацию статьи «Вклад или накопительный счёт».

Запуск:
    python tools/make-vklad-schet-art.py

Оформление — серия «Blue Plate»: тёмный градиент, синие плашки,
крупная типографика и светлый вторичный текст.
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

<rect x="90" y="64" width="280" height="48" rx="24" fill="{ACCENT}"/>
<text x="230" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ВКЛАДЫ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<text x="90" y="268" class="serif" font-size="136" letter-spacing="-4" fill="{ACCENT}">Вклад или</text>
<text x="90" y="392" class="serif" font-size="104" letter-spacing="-3" fill="{WHITE}">накопительный</text>
<text x="90" y="492" class="serif" font-size="104" letter-spacing="-3" fill="{WHITE}">счёт?</text>
<text x="96" y="560" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Что выбрать, если деньги могут</text>
<text x="96" y="600" class="m" font-size="30" font-weight="500" fill="{LIGHT}">понадобиться в любой день.</text>

<rect x="96" y="650" width="640" height="150" rx="18" fill="{ACCENT}"/>
<text x="124" y="690" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">КОРОТКО</text>
<text x="124" y="734" class="m" font-size="28" font-weight="800" fill="{INK}">Подушка — накопительный счёт</text>
<text x="124" y="772" class="m" font-size="28" font-weight="800" fill="{INK}">Цель на срок — срочный вклад</text>

<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">СТРАХОВОЕ ВОЗМЕЩЕНИЕ</text>
<text x="1504" y="282" text-anchor="end" class="m" font-size="108" font-weight="800" letter-spacing="-3" fill="{WHITE}">1,4 млн ₽</text>
<text x="1504" y="338" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">на одного вкладчика в одном банке —</text>
<text x="1504" y="376" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">и для вклада, и для накопительного счёта</text>

<text x="820" y="456" class="m" font-size="22" font-weight="800" fill="{WHITE}">ВКЛАД</text>
<text x="1504" y="456" text-anchor="end" class="m" font-size="22" font-weight="800" fill="{ACCENT}">НАКОПИТЕЛЬНЫЙ СЧЁТ</text>
<rect x="820" y="474" width="684" height="32" rx="16" fill="#1c2028" stroke="#2e3440"/>
<rect x="820" y="474" width="300" height="32" rx="16" fill="url(#cbar)"/>
<line x1="1120" y1="464" x2="1120" y2="516" stroke="{WHITE}" stroke-width="2"/>
<circle cx="1120" cy="490" r="8" fill="{WHITE}" stroke="#0a0d14" stroke-width="3"/>
<circle cx="820" cy="490" r="8" fill="{ACCENT}" stroke="#0a0d14" stroke-width="3"/>
<text x="820" y="544" class="m" font-size="22" font-weight="500" fill="{LIGHT}">фиксированная ставка</text>
<text x="1504" y="544" text-anchor="end" class="m" font-size="22" font-weight="500" fill="{LIGHT}">переменная ставка</text>
<text x="820" y="578" class="m" font-size="22" font-weight="500" fill="{LIGHT}">досрочно — потеря процентов</text>
<text x="1504" y="578" text-anchor="end" class="m" font-size="22" font-weight="500" fill="{LIGHT}">снять можно в любой день</text>
<text x="820" y="638" class="m" font-size="22" font-weight="500" fill="{LIGHT}">Вклад фиксирует ставку на срок.</text>
<text x="820" y="674" class="m" font-size="22" font-weight="500" fill="{LIGHT}">Накопительный счёт — снять можно в любой день.</text>
<text x="820" y="710" class="m" font-size="22" font-weight="500" fill="{LIGHT}">Оба продукта застрахованы на 1,4 млн ₽.</text>
<text x="90" y="858" class="m" font-size="20" font-weight="500" fill="{DIM}">Условия банков меняются — проверяйте договор. Данные на 27.12.2026</text>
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
<title id="ctitle">Вклад или накопительный счёт — что выбрать</title>
<desc id="cdesc">Обложка статьи: вклад фиксирует ставку на срок, накопительный счёт позволяет снять деньги в любой день и имеет переменную ставку. Оба продукта застрахованы на 1,4 млн рублей на вкладчика в одном банке.</desc>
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

<rect x="298" y="222" width="280" height="48" rx="24" fill="{ACCENT}"/>
<text x="438" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ВКЛАДЫ · РАЗБОР</text>

<text x="296" y="388" class="serif" font-size="108" letter-spacing="-2.8" fill="{ACCENT}">Вклад или</text>
<text x="296" y="470" class="serif" font-size="76" letter-spacing="-2.2" fill="{WHITE}">накопительный</text>
<text x="296" y="546" class="serif" font-size="76" letter-spacing="-2.2" fill="{WHITE}">счёт?</text>
<text x="300" y="606" class="m" font-size="29" font-weight="500" fill="{LIGHT}">что выбрать для денег,</text>
<text x="300" y="644" class="m" font-size="29" font-weight="500" fill="{LIGHT}">которые могут понадобиться</text>

<text x="1300" y="262" text-anchor="end" class="m" font-size="26" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">СТРАХОВОЕ ВОЗМЕЩЕНИЕ</text>
<text x="1300" y="346" text-anchor="end" class="m" font-size="92" font-weight="800" letter-spacing="-3" fill="{WHITE}">1,4 млн ₽</text>
<text x="1300" y="394" text-anchor="end" class="m" font-size="27" font-weight="500" fill="{LIGHT}">на вкладчика в одном банке —</text>
<text x="1300" y="430" text-anchor="end" class="m" font-size="27" font-weight="500" fill="{LIGHT}">и для вклада, и для счёта</text>

<rect x="880" y="474" width="420" height="176" rx="18" fill="{ACCENT}"/>
<text x="1090" y="512" text-anchor="middle" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ЧТО ВЫБРАТЬ</text>
<text x="1090" y="558" text-anchor="middle" class="m" font-size="28" font-weight="800" fill="{INK}">нужна свобода — счёт,</text>
<text x="1090" y="598" text-anchor="middle" class="m" font-size="28" font-weight="800" fill="{INK}">цель на срок — вклад</text>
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
<title id="ktitle">Вклад или накопительный счёт — главное</title>
<desc id="kdesc">Оба продукта застрахованы на 1,4 млн рублей на вкладчика в одном банке. Если нужна свобода — подходит накопительный счёт, если важна сумма к сроку — срочный вклад.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_figure(dm_chars):
    W, H = 1200, 640
    dm_chars.update("0123456789 .,₽·—" + "%")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="540" rx="420" ry="240" fill="url(#fglow)"/>

<rect x="56" y="34" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ВКЛАД И НАКОПИТЕЛЬНЫЙ СЧЁТ · СРАВНЕНИЕ</text>
<text x="54" y="114" class="serif" font-size="52" letter-spacing="-1" fill="{WHITE}">Доступность или ставка: что важнее?</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

<!-- вклад -->
<rect x="56" y="166" width="530" height="312" rx="18" fill="#1c2028" stroke="#2e3440"/>
<rect x="80" y="186" width="150" height="34" rx="17" fill="{ACCENT}"/>
<text x="155" y="210" text-anchor="middle" class="m" font-size="18" font-weight="800" fill="{INK}" letter-spacing="1.2">ВКЛАД</text>
<text x="80" y="260" class="m" font-size="24" font-weight="800" fill="{WHITE}">Ставка фиксируется на срок</text>
<line x1="80" y1="276" x2="562" y2="276" stroke="#2e3440"/>
<circle cx="88" cy="303" r="4" fill="{ACCENT}"/>
<text x="104" y="310" class="m" font-size="20" font-weight="500" fill="{LIGHT}">ставка известна заранее и не меняется</text>
<circle cx="88" cy="335" r="4" fill="{ACCENT}"/>
<text x="104" y="342" class="m" font-size="20" font-weight="500" fill="{LIGHT}">срок и условия — в договоре вклада</text>
<circle cx="88" cy="367" r="4" fill="{ACCENT}"/>
<text x="104" y="374" class="m" font-size="20" font-weight="500" fill="{LIGHT}">частичное снятие — по условиям договора</text>
<circle cx="88" cy="399" r="4" fill="{ACCENT}"/>
<text x="104" y="406" class="m" font-size="20" font-weight="500" fill="{LIGHT}">досрочное закрытие — проценты обычно</text>
<text x="104" y="434" class="m" font-size="20" font-weight="500" fill="{LIGHT}">пересчитывают по ставке до востребования</text>

<!-- накопительный счёт -->
<rect x="614" y="166" width="530" height="312" rx="18" fill="#101318" stroke="{ACCENT}" stroke-opacity=".55"/>
<rect x="638" y="186" width="276" height="34" rx="17" fill="{ACCENT}"/>
<text x="776" y="210" text-anchor="middle" class="m" font-size="17" font-weight="800" fill="{INK}" letter-spacing="1.1">НАКОПИТЕЛЬНЫЙ СЧЁТ</text>
<text x="638" y="260" class="m" font-size="24" font-weight="800" fill="{WHITE}">Снять можно в любой день</text>
<line x1="638" y1="276" x2="1120" y2="276" stroke="#2e3440"/>
<circle cx="646" cy="303" r="4" fill="{ACCENT}"/>
<text x="662" y="310" class="m" font-size="20" font-weight="500" fill="{LIGHT}">ставка переменная — банк может её менять</text>
<circle cx="646" cy="335" r="4" fill="{ACCENT}"/>
<text x="662" y="342" class="m" font-size="20" font-weight="500" fill="{LIGHT}">пополнение и снятие — в любой день</text>
<circle cx="646" cy="367" r="4" fill="{ACCENT}"/>
<text x="662" y="374" class="m" font-size="20" font-weight="500" fill="{LIGHT}">проценты начисляют на фактический остаток</text>
<circle cx="646" cy="399" r="4" fill="{ACCENT}"/>
<text x="662" y="406" class="m" font-size="20" font-weight="500" fill="{LIGHT}">приветственная ставка может быть выше,</text>
<text x="662" y="434" class="m" font-size="20" font-weight="500" fill="{LIGHT}">но действует ограниченный срок</text>

<!-- плашка -->
<rect x="56" y="496" width="1088" height="88" rx="18" fill="{ACCENT}"/>
<text x="84" y="528" class="m" font-size="18" font-weight="800" letter-spacing="1.2" fill="{INK}">ЧТО ЗАПОМНИТЬ</text>
<text x="84" y="562" class="m" font-size="23" font-weight="800" fill="{INK}">Оба продукта застрахованы: до 1,4 млн ₽ на вкладчика в одном банке</text>
<text x="56" y="614" class="m" font-size="19" font-weight="500" fill="{LIGHT}">Условия — в договоре и тарифах банка. Страхование — 177-ФЗ, ст. 11. Данные на 27.12.2026.</text>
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
<title id="title">Вклад или накопительный счёт: сравнение</title>
<desc id="desc">Схема: у срочного вклада ставка фиксируется на срок, частичное снятие зависит от договора, а при досрочном закрытии проценты обычно пересчитывают по ставке до востребования. У накопительного счёта ставка переменная, пополнение и снятие доступны в любой день, проценты начисляются на фактический остаток. Оба продукта застрахованы до 1,4 млн рублей на вкладчика в одном банке.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-vklad-schet.svg": build_cover(dm_chars),
        "cover-vklad-schet-card.svg": build_card(dm_chars),
        "fig-vklad-schet.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
