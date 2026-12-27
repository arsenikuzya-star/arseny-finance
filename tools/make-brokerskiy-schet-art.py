#!/usr/bin/env python3
"""Собирает обложку, мобильную карточку и схему статьи о брокерском счёте.

Запуск:
    python tools/make-brokerskiy-schet-art.py

Оформление — серия «Blue Plate»: тёмный градиент, крупная типографика,
синие плашки для ключевых мыслей, светлый вторичный текст.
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

DM_CHARS = "0123456789 .,₽·—–-kuzyainvest.ru"


def build_cover(dm_chars):
    W, H = 1600, 900
    dm_chars.update(DM_CHARS)
    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1180" cy="650" rx="500" ry="340" fill="url(#cglow)"/>

<rect x="90" y="64" width="320" height="48" rx="24" fill="{ACCENT}"/>
<text x="250" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ИНВЕСТИЦИИ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<text x="90" y="284" class="serif" font-size="126" letter-spacing="-3" fill="{ACCENT}">Брокерский</text>
<text x="90" y="420" class="serif" font-size="126" letter-spacing="-3" fill="{WHITE}">счёт</text>
<text x="96" y="492" class="m" font-size="30" font-weight="500" fill="{LIGHT}">для начинающих: как выбрать брокера</text>
<text x="96" y="534" class="m" font-size="30" font-weight="500" fill="{LIGHT}">и не переплатить комиссии.</text>

<rect x="96" y="606" width="640" height="140" rx="18" fill="{ACCENT}"/>
<text x="124" y="646" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ЧТО СДЕЛАТЬ ПЕРВЫМ</text>
<text x="124" y="688" class="m" font-size="29" font-weight="800" fill="{INK}">Проверить лицензию в реестре</text>
<text x="124" y="726" class="m" font-size="29" font-weight="800" fill="{INK}">Банка России</text>

<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">ЧТО ВАЖНО</text>
<text x="1504" y="300" text-anchor="end" class="m" font-size="112" font-weight="800" letter-spacing="-3" fill="{WHITE}">13–15%</text>
<text x="1504" y="350" text-anchor="end" class="m" font-size="27" font-weight="500" fill="{LIGHT}">НДФЛ с дохода от ценных бумаг</text>
<text x="1504" y="388" text-anchor="end" class="m" font-size="27" font-weight="500" fill="{LIGHT}">в 2026 году: 13% — до 2,4 млн ₽,</text>
<text x="1504" y="426" text-anchor="end" class="m" font-size="27" font-weight="500" fill="{LIGHT}">15% — с превышения</text>

<line x1="1004" y1="468" x2="1504" y2="468" stroke="#2a2e37"/>

<text x="1004" y="520" class="m" font-size="24" font-weight="800" fill="{ACCENT}">01</text>
<text x="1056" y="520" class="m" font-size="26" font-weight="700" fill="{WHITE}">Лицензия брокера</text>
<text x="1056" y="552" class="m" font-size="21" font-weight="500" fill="{LIGHT}">реестр Банка России — cbr.ru/finorg</text>

<text x="1004" y="592" class="m" font-size="24" font-weight="800" fill="{ACCENT}">02</text>
<text x="1056" y="592" class="m" font-size="26" font-weight="700" fill="{WHITE}">Тариф без сюрпризов</text>
<text x="1056" y="624" class="m" font-size="21" font-weight="500" fill="{LIGHT}">абонплата, минимум и вывод</text>

<text x="1004" y="664" class="m" font-size="24" font-weight="800" fill="{ACCENT}">03</text>
<text x="1056" y="664" class="m" font-size="26" font-weight="700" fill="{WHITE}">Налог удерживает брокер</text>
<text x="1056" y="696" class="m" font-size="21" font-weight="500" fill="{LIGHT}">НДФЛ с финансового результата</text>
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
<title id="ctitle">Брокерский счёт для начинающих: как выбрать брокера и не переплатить комиссии</title>
<desc id="cdesc">Обложка статьи о брокерском счёте. Сначала проверьте лицензию брокера в реестре Банка России, затем сравните тариф и комиссии. НДФЛ с дохода от ценных бумаг в 2026 году: 13% до 2,4 млн ₽ и 15% с превышения. Налог удерживает брокер как налоговый агент.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_card(dm_chars):
    W, H = 1600, 900
    dm_chars.update(DM_CHARS)
    body = f"""
<rect width="{W}" height="{H}" fill="url(#kbg)"/>
<ellipse cx="1090" cy="590" rx="540" ry="360" fill="url(#kglow)"/>

<rect x="298" y="222" width="320" height="48" rx="24" fill="{ACCENT}"/>
<text x="458" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ИНВЕСТИЦИИ · РАЗБОР</text>

<text x="296" y="392" class="serif" font-size="104" letter-spacing="-2.6" fill="{ACCENT}">Брокерский</text>
<text x="296" y="492" class="serif" font-size="104" letter-spacing="-2.6" fill="{WHITE}">счёт</text>
<text x="300" y="552" class="m" font-size="30" font-weight="500" fill="{LIGHT}">как выбрать брокера</text>
<text x="300" y="594" class="m" font-size="30" font-weight="500" fill="{LIGHT}">и не переплатить комиссии</text>
<text x="300" y="658" class="m" font-size="24" font-weight="500" fill="{LIGHT}">без обещаний доходности</text>

<text x="1300" y="264" text-anchor="end" class="m" font-size="28" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ГЛАВНОЕ</text>
<text x="1300" y="360" text-anchor="end" class="m" font-size="96" font-weight="800" letter-spacing="-3" fill="{WHITE}">13–15%</text>
<text x="1300" y="412" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">НДФЛ с дохода от ценных бумаг</text>
<text x="1300" y="450" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">в 2026 году: 13% — до 2,4 млн ₽</text>

<rect x="880" y="486" width="420" height="170" rx="18" fill="{ACCENT}"/>
<text x="1090" y="526" text-anchor="middle" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ПОРЯДОК ДЕЙСТВИЙ</text>
<text x="1090" y="572" text-anchor="middle" class="m" font-size="30" font-weight="800" fill="{INK}">сначала лицензия —</text>
<text x="1090" y="612" text-anchor="middle" class="m" font-size="30" font-weight="800" fill="{INK}">потом деньги</text>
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
<title id="ktitle">Брокерский счёт для начинающих — главное</title>
<desc id="kdesc">Карточка статьи: как выбрать брокера и не переплатить комиссии. Сначала лицензия в реестре Банка России, потом деньги. НДФЛ с дохода от ценных бумаг в 2026 году: 13% до 2,4 млн ₽ и 15% с превышения.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_figure(dm_chars):
    W, H = 1200, 640
    dm_chars.update("0123456789 .,₽·—–-")
    cards = [
        ("1", ["Комиссия", "за сделку"], ["ставка брокера,", "биржа и клиринг,", "вход и выход"]),
        ("2", ["Минимальная", "комиссия"], ["минимум за день,", "месяц или сделку"]),
        ("3", ["Плата за", "обслуживание"], ["абонплата и плата", "за ведение счёта"]),
        ("4", ["Депозитарий", "и вывод"], ["хранение бумаг,", "выписки, перевод", "денег на карту"]),
        ("5", ["Доп. услуги", "и комиссии"], ["уведомления,", "аналитика, плечо,", "конвертация"]),
    ]
    cards_svg = []
    for i, (number, title_lines, sub_lines) in enumerate(cards):
        x = 56 + i * 220
        inner = x + 20
        lines = [
            f'<rect x="{x}" y="170" width="208" height="232" rx="18" fill="#1c2028" stroke="#2e3440"/>',
            f'<circle cx="{inner + 20}" cy="200" r="20" fill="{ACCENT}"/>',
            f'<text x="{inner + 20}" y="208" text-anchor="middle" class="m" font-size="22" font-weight="800" fill="{INK}">{number}</text>',
            f'<text x="{inner}" y="276" class="m" font-size="22" font-weight="800" fill="{WHITE}">{title_lines[0]}</text>',
            f'<text x="{inner}" y="302" class="m" font-size="22" font-weight="800" fill="{WHITE}">{title_lines[1]}</text>',
        ]
        for j, line in enumerate(sub_lines):
            lines.append(f'<text x="{inner}" y="{340 + j * 26}" class="m" font-size="18" font-weight="500" fill="{LIGHT}">{line}</text>')
        cards_svg.append("\n".join(lines))
    cards_block = "\n\n".join(cards_svg)

    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="540" rx="420" ry="240" fill="url(#fglow)"/>

<rect x="56" y="34" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">БРОКЕРСКИЙ СЧЁТ · ЧТО ПРОВЕРИТЬ В ТАРИФЕ</text>
<text x="54" y="114" class="serif" font-size="52" letter-spacing="-1" fill="{WHITE}">Из чего складываются расходы</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

{cards_block}

<rect x="56" y="432" width="1088" height="104" rx="18" fill="{ACCENT}"/>
<text x="84" y="470" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">ГЛАВНОЕ</text>
<text x="84" y="512" class="m" font-size="27" font-weight="800" fill="{INK}">Считайте не ставку, а сумму всех расходов за год при своём обороте</text>
<text x="56" y="594" class="m" font-size="21" font-weight="500" fill="{LIGHT}">Тарифы индивидуальны: проверяйте условия в договоре и на сайте брокера. Пример условный.</text>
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
<title id="title">Что проверить в тарифе брокера: из чего складываются расходы</title>
<desc id="desc">Схема из пяти блоков: комиссия за сделку, минимальная комиссия, плата за обслуживание, депозитарий и вывод, дополнительные услуги. Главное — считать не ставку, а сумму всех расходов за год при своём обороте.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-brokerskiy-schet.svg": build_cover(dm_chars),
        "cover-brokerskiy-schet-card.svg": build_card(dm_chars),
        "fig-brokerskiy-schet.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
