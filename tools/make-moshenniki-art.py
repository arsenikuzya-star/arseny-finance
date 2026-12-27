#!/usr/bin/env python3
"""Собирает обложку, мобильную карточку и схему статьи о мошенниках от имени банка.

Запуск:
    python tools/make-moshenniki-art.py

Оформление — серия «Blue Plate»: тёмный градиент, крупная типографика,
синие плашки для ключевых мыслей. Шрифты Manrope и DM Mono (OFL) встраиваются
сабсетами через базовый модуль make-early-repayment-art.py.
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
<text x="265" y="96" text-anchor="middle" class="m" font-size="20" font-weight="800" fill="{INK}" letter-spacing="1.4">БЕЗОПАСНОСТЬ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<text x="90" y="272" class="serif" font-size="150" letter-spacing="-4" fill="{ACCENT}">Звонок</text>
<text x="90" y="406" class="serif" font-size="118" letter-spacing="-3" fill="{WHITE}">«из банка»</text>
<text x="96" y="508" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Как распознать мошенника на телефоне</text>
<text x="96" y="550" class="m" font-size="30" font-weight="500" fill="{LIGHT}">и не потерять деньги.</text>

<rect x="96" y="636" width="830" height="152" rx="18" fill="{ACCENT}"/>
<text x="124" y="678" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ГЛАВНОЕ ПРАВИЛО</text>
<text x="124" y="722" class="m" font-size="28" font-weight="800" fill="{INK}">Банк не спрашивает коды из СМС</text>
<text x="124" y="760" class="m" font-size="28" font-weight="800" fill="{INK}">и не просит переводить на «безопасный счёт»</text>

<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">ЕСЛИ РЕЧЬ О ДЕНЬГАХ</text>
<text x="1504" y="306" text-anchor="end" class="m" font-size="104" font-weight="800" letter-spacing="-3" fill="{WHITE}">Сбросьте</text>
<text x="1504" y="408" text-anchor="end" class="m" font-size="104" font-weight="800" letter-spacing="-3" fill="{WHITE}">трубку</text>
<text x="1504" y="470" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">Перезвоните сами — по номеру</text>
<text x="1504" y="510" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">с карты или с официального сайта.</text>
<text x="1504" y="562" text-anchor="end" class="m" font-size="24" font-weight="500" fill="{DIM}">Номер на экране можно подменить.</text>

<rect x="1120" y="592" width="384" height="58" rx="29" fill="{ACCENT}"/>
<text x="1312" y="629" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ЭТО НЕ БАНК</text>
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
<title id="ctitle">Мошенники звонят от имени банка — как распознать схему</title>
<desc id="cdesc">Обложка статьи о мошенниках, которые звонят от имени банка. Банк не спрашивает коды из СМС и не просит переводить деньги на «безопасный счёт». При сомнении нужно сбросить трубку и перезвонить в банк по номеру с карты или с официального сайта: номер на экране можно подменить.</desc>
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

<rect x="298" y="222" width="370" height="48" rx="24" fill="{ACCENT}"/>
<text x="483" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">БЕЗОПАСНОСТЬ · РАЗБОР</text>

<text x="296" y="392" class="serif" font-size="104" letter-spacing="-2.6" fill="{ACCENT}">Звонят</text>
<text x="296" y="482" class="serif" font-size="78" letter-spacing="-2.2" fill="{WHITE}">«из банка»?</text>
<text x="300" y="556" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Как распознать мошенника</text>
<text x="300" y="598" class="m" font-size="30" font-weight="500" fill="{LIGHT}">и не потерять деньги</text>
<text x="300" y="660" class="m" font-size="24" font-weight="500" fill="{LIGHT}">Коды из СМС банк не спрашивает</text>

<text x="1300" y="264" text-anchor="end" class="m" font-size="28" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ЗАПОМНИТЕ</text>
<text x="1300" y="352" text-anchor="end" class="m" font-size="84" font-weight="800" letter-spacing="-2.5" fill="{WHITE}">Сбросьте</text>
<text x="1300" y="436" text-anchor="end" class="m" font-size="84" font-weight="800" letter-spacing="-2.5" fill="{WHITE}">трубку</text>

<rect x="880" y="478" width="420" height="176" rx="18" fill="{ACCENT}"/>
<text x="1090" y="518" text-anchor="middle" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ЧТО СДЕЛАТЬ</text>
<text x="1090" y="566" text-anchor="middle" class="m" font-size="28" font-weight="800" fill="{INK}">перезвонить в банк</text>
<text x="1090" y="606" text-anchor="middle" class="m" font-size="28" font-weight="800" fill="{INK}">по номеру с карты</text>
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
<title id="ktitle">Мошенники звонят от имени банка — главное</title>
<desc id="kdesc">Если звонят «из банка» и речь идёт о деньгах: сбросьте трубку и перезвоните в банк по номеру с карты. Банк не спрашивает коды из СМС.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_figure(dm_chars):
    W, H = 1200, 640
    dm_chars.update("0123456789 .,₽·—")
    flags = [
        "Просят код из СМС или данные карты",
        "Торопят, пугают и не дают подумать",
        "Предлагают «безопасный счёт» или «ячейку»",
        "Просят установить приложение по ссылке",
        "Просят включить демонстрацию экрана",
    ]
    flag_rows = []
    for i, item in enumerate(flags):
        y = 250 + i * 42
        flag_rows.append(
            f'<rect x="82" y="{y - 15}" width="9" height="9" fill="{ACCENT}"/>'
            f'<text x="104" y="{y}" class="m" font-size="21" font-weight="600" fill="{WHITE}">{item}</text>'
        )
    steps = [
        ("Заблокируйте карту в приложении", "или по горячей линии банка"),
        ("Подайте в банк заявление о несогласии", "с операцией и запросите выписку"),
        ("Обратитесь в полицию: 102", "или заявление в отделение"),
        ("Сохраните переписку, скриншоты,", "чеки и реквизиты переводов"),
    ]
    step_rows = []
    for i, (line1, line2) in enumerate(steps):
        y = 244 + i * 58
        cy = y - 7
        step_rows.append(
            f'<circle cx="664" cy="{cy}" r="15" fill="{ACCENT}"/>'
            f'<text x="664" y="{y - 1}" text-anchor="middle" class="m" font-size="17" font-weight="800" fill="{INK}">{i + 1}</text>'
            f'<text x="690" y="{y}" class="m" font-size="20" font-weight="500" fill="{LIGHT}">{line1}</text>'
            f'<text x="690" y="{y + 24}" class="m" font-size="20" font-weight="500" fill="{LIGHT}">{line2}</text>'
        )
    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="540" rx="420" ry="240" fill="url(#fglow)"/>

<rect x="56" y="34" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">МОШЕННИКИ ОТ ИМЕНИ БАНКА · ПАМЯТКА</text>
<text x="54" y="112" class="serif" font-size="48" letter-spacing="-1" fill="{WHITE}">Красные флаги разговора и план действий</text>
<line x1="56" y1="138" x2="1144" y2="138" stroke="#2a2e37"/>

<rect x="56" y="164" width="540" height="310" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="84" y="204" class="m" font-size="19" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">КРАСНЫЕ ФЛАГИ РАЗГОВОРА</text>
{''.join(flag_rows)}

<rect x="620" y="164" width="524" height="310" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="648" y="204" class="m" font-size="19" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ЕСЛИ ДЕНЬГИ УЖЕ СПИСАЛИ</text>
{''.join(step_rows)}

<rect x="56" y="494" width="1088" height="96" rx="18" fill="{ACCENT}"/>
<text x="84" y="526" class="m" font-size="18" font-weight="800" letter-spacing="1.2" fill="{INK}">ГЛАВНОЕ ПРАВИЛО</text>
<text x="84" y="566" class="m" font-size="22" font-weight="800" fill="{INK}">Банк не спрашивает коды из СМС и не просит переводить деньги на «безопасный счёт»</text>
<text x="56" y="620" class="m" font-size="19" font-weight="500" fill="{LIGHT}">Источники: 161-ФЗ, Банк России, fincult.info, МВД России. Проверено 28.12.2026.</text>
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
<title id="title">Мошенники от имени банка: красные флаги и что делать</title>
<desc id="desc">Схема: красные флаги разговора — просьба назвать код из СМС или данные карты, давление и спешка, предложение «безопасного счёта», установка приложения по ссылке, демонстрация экрана. Если деньги уже списали: заблокировать карту, подать заявление в банк, обратиться в полицию по 102, сохранить переписку и скриншоты.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-moshenniki.svg": build_cover(dm_chars),
        "cover-moshenniki-card.svg": build_card(dm_chars),
        "fig-moshenniki.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
