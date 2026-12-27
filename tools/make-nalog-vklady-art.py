#!/usr/bin/env python3
"""Собирает обложку, карточку и схему статьи о налоге с процентов по вкладам.

Запуск:
    python tools/make-nalog-vklady-art.py

Оформление — серия «Blue Plate»: тёмный градиент, синие плашки,
крупные подписи и контрастный светлый текст. Цифры — на 27.12.2026:
необлагаемый доход за 2026 год 160 000 ₽ (1 млн ₽ × 16%), ставки 13% и 15%.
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
    dm_chars.update("0123456789 .,₽·—%×−/=kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1180" cy="650" rx="500" ry="340" fill="url(#cglow)"/>

<rect x="90" y="64" width="300" height="48" rx="24" fill="{ACCENT}"/>
<text x="240" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ВКЛАДЫ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<text x="90" y="268" class="serif" font-size="144" letter-spacing="-4" fill="{ACCENT}">Налог</text>
<text x="90" y="400" class="serif" font-size="118" letter-spacing="-3" fill="{WHITE}">на вклады</text>
<text x="96" y="484" class="m" font-size="29" font-weight="500" fill="{LIGHT}">с процентов по всем банкам: лимит 160 000 ₽,</text>
<text x="96" y="524" class="m" font-size="29" font-weight="500" fill="{LIGHT}">ставка 13–15% и срок уплаты до 1 декабря 2027 года.</text>

<rect x="96" y="580" width="720" height="144" rx="18" fill="{ACCENT}"/>
<text x="124" y="620" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">СРОК УПЛАТЫ ЗА 2026 ГОД</text>
<text x="124" y="662" class="m" font-size="29" font-weight="800" fill="{INK}">ФНС пришлёт уведомление —</text>
<text x="124" y="700" class="m" font-size="29" font-weight="800" fill="{INK}">заплатить до 1 декабря 2027 года</text>

<text x="1504" y="160" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.4" fill="{ACCENT}">НЕОБЛАГАЕМЫЙ ДОХОД ЗА 2026 ГОД</text>
<text x="1504" y="308" text-anchor="end" class="m" font-size="112" font-weight="800" letter-spacing="-3" fill="{WHITE}">160 000 ₽</text>
<text x="1504" y="392" text-anchor="end" class="m" font-size="50" font-weight="800" letter-spacing="-1" fill="{ACCENT}">1 млн ₽ × 16%</text>
<text x="1504" y="442" text-anchor="end" class="m" font-size="26" font-weight="500" fill="{LIGHT}">максимальная ключевая ставка ЦБ</text>
<text x="1504" y="478" text-anchor="end" class="m" font-size="26" font-weight="500" fill="{LIGHT}">на 1-е число месяца 2026 года</text>

<text x="1504" y="574" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.4" fill="{ACCENT}">СТАВКА С ПРЕВЫШЕНИЯ</text>
<text x="1504" y="668" text-anchor="end" class="m" font-size="76" font-weight="800" letter-spacing="-2" fill="{WHITE}">13% / 15%</text>
<text x="1504" y="712" text-anchor="end" class="m" font-size="22" font-weight="500" fill="{LIGHT}">13% — пока база не больше 2,4 млн ₽,</text>
<text x="1504" y="744" text-anchor="end" class="m" font-size="22" font-weight="500" fill="{LIGHT}">15% — с части базы свыше 2,4 млн ₽</text>

<text x="96" y="792" class="m" font-size="20" font-weight="500" fill="{DIM}">Для налоговых резидентов. Данные на 27.12.2026</text>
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
<title id="ctitle">Налог с процентов по вкладам: лимит 160 000 ₽ и срок уплаты до 1 декабря 2027 года</title>
<desc id="cdesc">Обложка статьи о налоге на вклады. Необлагаемый доход за 2026 год — 160 000 ₽: это 1 млн ₽, умноженный на максимальную ключевую ставку ЦБ 16% на 1-е число месяца 2026 года. Ставка с превышения — 13%, а с части налоговой базы свыше 2,4 млн ₽ — 15%. Налог за 2026 год нужно заплатить по уведомлению ФНС до 1 декабря 2027 года.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_card(dm_chars):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—%×−/=kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#kbg)"/>
<ellipse cx="1090" cy="590" rx="540" ry="360" fill="url(#kglow)"/>

<rect x="298" y="222" width="290" height="48" rx="24" fill="{ACCENT}"/>
<text x="443" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ВКЛАДЫ · РАЗБОР</text>

<text x="296" y="392" class="serif" font-size="104" letter-spacing="-2.6" fill="{ACCENT}">Налог</text>
<text x="296" y="486" class="serif" font-size="82" letter-spacing="-2.2" fill="{WHITE}">на вклады</text>
<text x="300" y="560" class="m" font-size="28" font-weight="500" fill="{LIGHT}">с процентов по всем банкам</text>
<text x="300" y="600" class="m" font-size="28" font-weight="500" fill="{LIGHT}">лимит <tspan font-weight="800" fill="{WHITE}">160 000 ₽</tspan> за 2026 год</text>
<text x="300" y="644" class="m" font-size="24" font-weight="500" fill="{LIGHT}">заплатить до 1 декабря 2027 года</text>

<text x="1300" y="264" text-anchor="end" class="m" font-size="26" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">НЕОБЛАГАЕМЫЙ ДОХОД</text>
<text x="1300" y="358" text-anchor="end" class="m" font-size="88" font-weight="800" letter-spacing="-2.5" fill="{WHITE}">160 000 ₽</text>
<text x="1300" y="404" text-anchor="end" class="m" font-size="27" font-weight="500" fill="{LIGHT}">за 2026 год: 1 млн ₽ × 16%</text>

<rect x="880" y="452" width="420" height="150" rx="18" fill="{ACCENT}"/>
<text x="1090" y="494" text-anchor="middle" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{INK}">СТАВКА С ПРЕВЫШЕНИЯ</text>
<text x="1090" y="556" text-anchor="middle" class="m" font-size="58" font-weight="800" letter-spacing="-1" fill="{INK}">13% / 15%</text>
<text x="1090" y="588" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}">база до 2,4 млн ₽ / свыше</text>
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
<title id="ktitle">Налог с процентов по вкладам — главное за 2026 год</title>
<desc id="kdesc">Необлагаемый доход по вкладам за 2026 год — 160 000 ₽ (1 млн ₽ × 16%). Ставка с превышения — 13%, а с части налоговой базы свыше 2,4 млн ₽ — 15%. Заплатить налог за 2026 год нужно до 1 декабря 2027 года.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def build_figure(dm_chars):
    W, H = 1200, 640
    dm_chars.update("0123456789 .,₽·—%×−/=kuzyainvest.ru")
    boxes = [
        (56, "ПРОЦЕНТЫ ЗА 2026 ГОД", "проценты", ["по всем вкладам", "и счетам во всех банках"]),
        (336, "НЕОБЛАГАЕМЫЙ ЛИМИТ", "160 000 ₽", ["= 1 млн ₽ × 16%"]),
        (616, "НАЛОГОВАЯ БАЗА", "проценты −", ["160 000 ₽", "если разница больше 0"]),
        (896, "СТАВКА НДФЛ", "13% / 15%", ["13% — до 2,4 млн ₽ базы", "15% — свыше 2,4 млн ₽"]),
    ]
    examples = [
        (56, "140 000 ₽", "база 0 ₽", "0 ₽"),
        (336, "200 000 ₽", "база 40 000 ₽", "5 200 ₽"),
        (616, "1 000 000 ₽", "база 840 000 ₽", "109 200 ₽"),
        (896, "3 000 000 ₽", "база 2 840 000 ₽", "378 000 ₽"),
    ]

    boxes_svg = []
    for x, label, main, subs in boxes:
        accent_box = label == "НЕОБЛАГАЕМЫЙ ЛИМИТ"
        fill = ACCENT if accent_box else "#1c2028"
        stroke = ACCENT if accent_box else "#2e3440"
        ink = INK if accent_box else WHITE
        label_fill = INK if accent_box else ACCENT
        sub_fill = INK if accent_box else LIGHT
        boxes_svg.append(f'<rect x="{x}" y="190" width="248" height="142" rx="16" fill="{fill}" stroke="{stroke}"/>')
        boxes_svg.append(f'<text x="{x + 24}" y="219" class="m" font-size="15" font-weight="800" letter-spacing="1" fill="{label_fill}">{label}</text>')
        if label == "НЕОБЛАГАЕМЫЙ ЛИМИТ":
            boxes_svg.append(f'<text x="{x + 24}" y="270" class="m" font-size="34" font-weight="800" letter-spacing="-1" fill="{ink}">{main}</text>')
            boxes_svg.append(f'<text x="{x + 24}" y="308" class="m" font-size="21" font-weight="800" fill="{ink}">{subs[0]}</text>')
        elif label == "НАЛОГОВАЯ БАЗА":
            boxes_svg.append(f'<text x="{x + 24}" y="256" class="m" font-size="22" font-weight="600" fill="{LIGHT}">{main}</text>')
            boxes_svg.append(f'<text x="{x + 24}" y="291" class="m" font-size="30" font-weight="800" letter-spacing="-.6" fill="{ink}">{subs[0]}</text>')
            boxes_svg.append(f'<text x="{x + 24}" y="318" class="m" font-size="16.5" font-weight="500" fill="{sub_fill}">{subs[1]}</text>')
        elif label == "СТАВКА НДФЛ":
            boxes_svg.append(f'<text x="{x + 24}" y="266" class="m" font-size="36" font-weight="800" letter-spacing="-1" fill="{ACCENT}">{main}</text>')
            boxes_svg.append(f'<text x="{x + 24}" y="296" class="m" font-size="16.5" font-weight="500" fill="{LIGHT}">{subs[0]}</text>')
            boxes_svg.append(f'<text x="{x + 24}" y="318" class="m" font-size="16.5" font-weight="500" fill="{LIGHT}">{subs[1]}</text>')
        else:
            boxes_svg.append(f'<text x="{x + 24}" y="266" class="m" font-size="31" font-weight="800" letter-spacing="-.6" fill="{ink}">{main}</text>')
            boxes_svg.append(f'<text x="{x + 24}" y="296" class="m" font-size="17" font-weight="500" fill="{sub_fill}">{subs[0]}</text>')
            boxes_svg.append(f'<text x="{x + 24}" y="320" class="m" font-size="17" font-weight="500" fill="{sub_fill}">{subs[1]}</text>')
    boxes_svg = "\n".join(boxes_svg)

    examples_svg = []
    for x, gross, base_text, tax in examples:
        examples_svg.append(f'<rect x="{x}" y="384" width="248" height="172" rx="16" fill="#1c2028" stroke="#2e3440"/>')
        examples_svg.append(f'<text x="{x + 24}" y="414" class="m" font-size="15" font-weight="800" letter-spacing="1.1" fill="{ACCENT}">ПРОЦЕНТЫ ЗА ГОД</text>')
        examples_svg.append(f'<text x="{x + 24}" y="452" class="m" font-size="28" font-weight="800" letter-spacing="-.6" fill="{WHITE}">{gross}</text>')
        examples_svg.append(f'<text x="{x + 24}" y="479" class="m" font-size="17.5" font-weight="500" fill="{LIGHT}">{base_text}</text>')
        examples_svg.append(f'<line x1="{x + 24}" y1="494" x2="{x + 224}" y2="494" stroke="#2e3440"/>')
        examples_svg.append(f'<text x="{x + 24}" y="516" class="m" font-size="14.5" font-weight="800" letter-spacing="1.1" fill="{LIGHT}">НАЛОГ</text>')
        examples_svg.append(f'<text x="{x + 24}" y="544" class="m" font-size="28" font-weight="800" letter-spacing="-.6" fill="{ACCENT}">{tax}</text>')
    examples_svg = "\n".join(examples_svg)

    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="540" rx="420" ry="240" fill="url(#fglow)"/>

<rect x="56" y="34" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">НАЛОГ НА ВКЛАДЫ · 2026</text>
<text x="54" y="112" class="serif" font-size="50" letter-spacing="-1" fill="{WHITE}">Формула налога за 2026 год</text>
<line x1="56" y1="140" x2="1144" y2="140" stroke="#2a2e37"/>

<text x="56" y="174" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{ACCENT}">ФОРМУЛА</text>
{boxes_svg}
<text x="320" y="270" text-anchor="middle" class="m" font-size="34" font-weight="800" fill="{ACCENT}">−</text>
<text x="600" y="270" text-anchor="middle" class="m" font-size="34" font-weight="800" fill="{ACCENT}">=</text>
<text x="880" y="270" text-anchor="middle" class="m" font-size="34" font-weight="800" fill="{ACCENT}">×</text>

<text x="56" y="372" class="m" font-size="19" font-weight="800" letter-spacing="1.2" fill="{ACCENT}">ПРИМЕРЫ ЗА 2026 ГОД</text>
{examples_svg}

<text x="56" y="592" class="m" font-size="18" font-weight="500" fill="{LIGHT}">Пример с 3 млн ₽: 312 000 ₽ (13% с 2,4 млн ₽ базы) + 66 000 ₽ (15% с 440 000 ₽) = 378 000 ₽.</text>
<text x="56" y="618" class="m" font-size="18" font-weight="500" fill="{DIM}">Ставки — для налоговых резидентов. Данные на 27.12.2026. Суммы в примерах условные.</text>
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
<title id="title">Налог с процентов по вкладам за 2026 год: формула и примеры</title>
<desc id="desc">Формула: проценты по всем вкладам и счетам во всех банках минус необлагаемый лимит 160 000 ₽ (1 млн ₽ × 16%), затем налоговая база умножается на ставку 13% или 15%. Примеры за 2026 год: при процентах 140 000 ₽ налог 0 ₽; при 200 000 ₽ база 40 000 ₽ и налог 5 200 ₽; при 1 000 000 ₽ база 840 000 ₽ и налог 109 200 ₽; при 3 000 000 ₽ база 2 840 000 ₽ и налог 378 000 ₽.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    dm_chars = set()
    outputs = {
        "cover-nalog-vklady.svg": build_cover(dm_chars),
        "cover-nalog-vklady-card.svg": build_card(dm_chars),
        "fig-nalog-vklady.svg": build_figure(dm_chars),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
