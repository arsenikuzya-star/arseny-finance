#!/usr/bin/env python3
"""Собирает обложку, карточку и иллюстрацию-схему статьи о ПСК и страховке при кредите.

Запуск:
    python tools/make-psk-strahovka-art.py

Оформление — серия «Blue Plate»: тёмный градиент, крупная типографика,
синие плашки для ключевых мыслей. Цифры — условный пример из статьи:
кредит 1 000 000 ₽ на 36 месяцев под 18% годовых, страховка 30 000 ₽ в год.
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
    dm_chars.update("0123456789 .,₽·—%→kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1180" cy="650" rx="500" ry="340" fill="url(#cglow)"/>

<!-- шапка -->
<rect x="90" y="64" width="290" height="48" rx="24" fill="{ACCENT}"/>
<text x="235" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">КРЕДИТЫ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<!-- заголовок -->
<text x="90" y="270" class="serif" font-size="146" letter-spacing="-4" fill="{ACCENT}">ПСК</text>
<text x="90" y="404" class="serif" font-size="118" letter-spacing="-3" fill="{WHITE}">и страховка</text>
<text x="96" y="500" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Что проверить перед подписанием</text>
<text x="96" y="542" class="m" font-size="30" font-weight="500" fill="{LIGHT}">кредитного договора: ставка, ПСК, полис.</text>

<!-- синяя плашка -->
<rect x="96" y="620" width="690" height="160" rx="18" fill="{ACCENT}"/>
<text x="124" y="662" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">УСЛОВНЫЙ ПРИМЕР</text>
<text x="124" y="706" class="m" font-size="29" font-weight="800" fill="{INK}">кредит 1 000 000 ₽ на 3 года</text>
<text x="124" y="744" class="m" font-size="29" font-weight="800" fill="{INK}">ставка 18% → ПСК 23,52% со страховкой</text>

<!-- сноска слева -->
<text x="96" y="836" class="m" font-size="20" font-weight="500" fill="{DIM}">Цифры — условный пример; 353-ФЗ, ст. 6, 7 и 11</text>

<!-- правая часть: главная цифра -->
<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">ПСК С УЧЁТОМ СТРАХОВКИ</text>
<text x="1504" y="318" text-anchor="end" class="m" font-size="132" font-weight="800" letter-spacing="-4" fill="{WHITE}">23,52%</text>
<text x="1504" y="374" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">если к ставке 18% добавить</text>
<text x="1504" y="412" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">страховку 30 000 ₽ в год</text>

<!-- шкала: ставка против ПСК -->
<text x="820" y="566" class="m" font-size="22" font-weight="800" fill="{WHITE}">СТАВКА 18%</text>
<text x="1504" y="566" text-anchor="end" class="m" font-size="22" font-weight="800" fill="{LIGHT}">ПСК 23,52%</text>
<rect x="820" y="588" width="684" height="32" rx="16" fill="#1c2028" stroke="#2e3440"/>
<rect x="820" y="588" width="524" height="32" rx="16" fill="url(#cbar)"/>
<line x1="1344" y1="578" x2="1344" y2="630" stroke="{WHITE}" stroke-width="2"/>
<circle cx="1344" cy="604" r="8" fill="{WHITE}" stroke="#0a0d14" stroke-width="3"/>
<circle cx="820" cy="604" r="8" fill="{ACCENT}" stroke="#0a0d14" stroke-width="3"/>
<text x="820" y="666" class="m" font-size="22" font-weight="500" fill="{LIGHT}">проценты</text>
<text x="1344" y="666" text-anchor="middle" class="m" font-size="22" font-weight="500" fill="{LIGHT}">страховка</text>
<text x="1504" y="666" text-anchor="end" class="m" font-size="22" font-weight="500" fill="{LIGHT}">итого</text>
<text x="820" y="712" class="m" font-size="22" font-weight="500" fill="{LIGHT}">ПСК 23,52% — в условном примере</text>
<text x="820" y="748" class="m" font-size="22" font-weight="500" fill="{LIGHT}">со страховкой 30 000 ₽ в год</text>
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
<title id="ctitle">ПСК и страховка при кредите — что проверить перед подписанием</title>
<desc id="cdesc">Обложка статьи. В условном примере кредит 1 000 000 ₽ на 3 года под 18% годовых со страховкой 30 000 ₽ в год даёт ПСК 23,52%. ПСК размещается в квадратных рамках в правом верхнем углу первой страницы договора.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_card(dm_chars):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—%→kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#kbg)"/>
<ellipse cx="1090" cy="590" rx="540" ry="360" fill="url(#kglow)"/>

<!-- плашка-рубрика -->
<rect x="298" y="222" width="290" height="48" rx="24" fill="{ACCENT}"/>
<text x="443" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">КРЕДИТЫ · РАЗБОР</text>

<!-- заголовок -->
<text x="296" y="404" class="serif" font-size="132" letter-spacing="-3" fill="{ACCENT}">ПСК</text>
<text x="300" y="486" class="serif" font-size="86" letter-spacing="-2.4" fill="{WHITE}">и страховка</text>
<text x="300" y="566" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Что проверить перед подписанием</text>
<text x="300" y="608" class="m" font-size="30" font-weight="500" fill="{LIGHT}">кредитного договора</text>
<text x="300" y="668" class="m" font-size="24" font-weight="500" fill="{LIGHT}">Ставка, ПСК, страховка и возврат премии</text>
<text x="300" y="740" class="m" font-size="22" font-weight="500" fill="{DIM}">Условный пример: 1 000 000 ₽ на 36 месяцев</text>

<!-- правая колонка -->
<text x="1300" y="264" text-anchor="end" class="m" font-size="28" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ПСК В ПРИМЕРЕ</text>
<text x="1300" y="362" text-anchor="end" class="m" font-size="100" font-weight="800" letter-spacing="-3" fill="{WHITE}">23,52%</text>
<text x="1300" y="416" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">ставка 18% + страховка</text>
<text x="1300" y="454" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">30 000 ₽ в год за 3 года</text>

<!-- синяя плашка -->
<rect x="880" y="486" width="420" height="176" rx="18" fill="{ACCENT}"/>
<text x="1090" y="522" text-anchor="middle" class="m" font-size="18" font-weight="800" letter-spacing="1.2" fill="{INK}">ПЕРИОД ОХЛАЖДЕНИЯ</text>
<text x="1090" y="566" text-anchor="middle" class="m" font-size="38" font-weight="800" fill="{INK}">30 дней</text>
<text x="1090" y="600" text-anchor="middle" class="m" font-size="22" font-weight="700" fill="{INK}">на отказ от страховки</text>
<text x="1090" y="632" text-anchor="middle" class="m" font-size="19" font-weight="700" fill="{INK}">премию вернут за 7 рабочих дней</text>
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
<title id="ktitle">ПСК и страховка при кредите — главное</title>
<desc id="kdesc">В условном примере ставка 18% со страховкой 30 000 ₽ в год даёт ПСК 23,52%. В течение 30 календарных дней можно отказаться от страховки, премию возвращают за 7 рабочих дней.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_figure(dm_chars):
    W, H = 1200, 640
    dm_chars.update("0123456789 .,₽·—%")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="540" rx="420" ry="240" fill="url(#fglow)"/>

<!-- шапка -->
<rect x="56" y="34" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ПСК И СТРАХОВКА ПРИ КРЕДИТЕ · СХЕМА</text>
<text x="54" y="114" class="serif" font-size="52" letter-spacing="-1" fill="{WHITE}">Что входит в ПСК и что проверить</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

<!-- левая карточка: состав ПСК -->
<rect x="56" y="164" width="520" height="372" rx="18" fill="#1c2028" stroke="#2e3440"/>
<text x="84" y="202" class="m" font-size="20" font-weight="800" letter-spacing="1.2" fill="{ACCENT}">В ПСК ВХОДЯТ</text>

<circle cx="92" cy="240" r="5" fill="{ACCENT}"/>
<text x="110" y="247" class="m" font-size="22" font-weight="700" fill="{WHITE}">Основной долг и проценты</text>
<text x="110" y="273" class="m" font-size="18" font-weight="500" fill="{LIGHT}">в процентах годовых — все платежи графика</text>

<circle cx="92" cy="305" r="5" fill="{ACCENT}"/>
<text x="110" y="312" class="m" font-size="22" font-weight="700" fill="{WHITE}">Страховка и другие услуги</text>
<text x="110" y="338" class="m" font-size="18" font-weight="500" fill="{LIGHT}">если без них не выдают кредит или от них</text>
<text x="110" y="362" class="m" font-size="18" font-weight="500" fill="{LIGHT}">зависят ставка, срок или сумма</text>

<circle cx="92" cy="394" r="5" fill="{ACCENT}"/>
<text x="110" y="401" class="m" font-size="22" font-weight="700" fill="{WHITE}">Платежи по договору</text>
<text x="110" y="427" class="m" font-size="18" font-weight="500" fill="{LIGHT}">комиссии, платные услуги, взносы</text>

<line x1="84" y1="452" x2="548" y2="452" stroke="#2e3440"/>
<text x="84" y="482" class="m" font-size="18" font-weight="500" fill="{LIGHT}">Не входят: штрафы и пени, а также платежи,</text>
<text x="84" y="506" class="m" font-size="18" font-weight="500" fill="{LIGHT}">не влияющие на условия кредита.</text>

<!-- правая карточка: что проверить -->
<rect x="600" y="164" width="544" height="372" rx="18" fill="{ACCENT}"/>
<text x="628" y="202" class="m" font-size="20" font-weight="800" letter-spacing="1.2" fill="{INK}">ПРОВЕРЬТЕ В ДОГОВОРЕ</text>

<circle cx="642" cy="234" r="13" fill="{INK}"/>
<text x="642" y="240" text-anchor="middle" class="m" font-size="16" font-weight="800" fill="{ACCENT}">1</text>
<text x="666" y="240" class="m" font-size="19" font-weight="700" fill="{INK}">ПСК в квадратных рамках —</text>
<text x="666" y="264" class="m" font-size="18" font-weight="500" fill="{INK}">правый верхний угол первой страницы</text>

<circle cx="642" cy="298" r="13" fill="{INK}"/>
<text x="642" y="304" text-anchor="middle" class="m" font-size="16" font-weight="800" fill="{ACCENT}">2</text>
<text x="666" y="304" class="m" font-size="19" font-weight="700" fill="{INK}">Таблица условий и график платежей</text>
<text x="666" y="328" class="m" font-size="18" font-weight="500" fill="{INK}">сумма страховки и других услуг</text>

<circle cx="642" cy="362" r="13" fill="{INK}"/>
<text x="642" y="368" text-anchor="middle" class="m" font-size="16" font-weight="800" fill="{ACCENT}">3</text>
<text x="666" y="368" class="m" font-size="19" font-weight="700" fill="{INK}">Согласие на страховку — отдельно</text>
<text x="666" y="392" class="m" font-size="18" font-weight="500" fill="{INK}">и право отказаться от неё</text>

<circle cx="642" cy="426" r="13" fill="{INK}"/>
<text x="642" y="432" text-anchor="middle" class="m" font-size="16" font-weight="800" fill="{ACCENT}">4</text>
<text x="666" y="432" class="m" font-size="19" font-weight="700" fill="{INK}">30 календарных дней на отказ</text>
<text x="666" y="456" class="m" font-size="18" font-weight="500" fill="{INK}">от страховки — период охлаждения</text>

<circle cx="642" cy="490" r="13" fill="{INK}"/>
<text x="642" y="496" text-anchor="middle" class="m" font-size="16" font-weight="800" fill="{ACCENT}">5</text>
<text x="666" y="496" class="m" font-size="19" font-weight="700" fill="{INK}">7 рабочих дней на возврат премии</text>
<text x="666" y="520" class="m" font-size="18" font-weight="500" fill="{INK}">при полном досрочном погашении</text>

<!-- сноска -->
<text x="56" y="580" class="m" font-size="20" font-weight="600" fill="{LIGHT}">Условный пример: 1 000 000 ₽ на 3 года, ставка 18%, страховка 30 000 ₽ в год — ПСК 23,52%.</text>
<text x="56" y="610" class="m" font-size="18" font-weight="500" fill="{DIM}">Источники: 353-ФЗ (ст. 6, 7, 11), 102-ФЗ (ст. 31). Схема не заменяет договор.</text>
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
<title id="title">Что входит в ПСК и что проверить в договоре</title>
<desc id="desc">Схема: в ПСК входят основной долг и проценты, а также страховка и услуги, если от них зависят условия кредита. В договоре проверьте ПСК в квадратных рамках на первой странице, таблицу условий, отдельное согласие на страховку, 30 календарных дней на отказ и 7 рабочих дней на возврат премии при полном досрочном погашении.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-psk-strahovka.svg": build_cover(dm_chars),
        "cover-psk-strahovka-card.svg": build_card(dm_chars),
        "fig-psk-strahovka.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
