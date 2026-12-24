#!/usr/bin/env python3
"""Собирает брендовую OG-обложку (1200×630, assets/img/og-brand.svg → og-brand.png).

Запуск:
    python tools/make-brand-og-art.py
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


def build():
    W, H = 1200, 630
    dm_chars = set()
    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")
    body = f"""
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<ellipse cx="1000" cy="470" rx="440" ry="300" fill="url(#glow)"/>

<!-- логотип -->
<rect x="56" y="44" width="56" height="56" rx="16" fill="{ACCENT}"/>
<text x="84" y="81" text-anchor="middle" class="m" font-size="23" font-weight="800" fill="{INK}">АК</text>
<text x="128" y="82" class="m" font-size="28" font-weight="700" fill="{WHITE}" letter-spacing="-.4">Kuzyainvest</text>
<text x="1144" y="80" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<!-- рубрика -->
<text x="56" y="186" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">СТАТЬИ · РАСЧЁТЫ · ИНСТРУМЕНТЫ</text>

<!-- заголовок -->
<text x="52" y="296" class="m" font-size="78" font-weight="800" letter-spacing="-2.6" fill="{WHITE}">Деньги становятся</text>
<text x="52" y="404" class="serif" font-size="108" letter-spacing="-2.5" fill="{ACCENT}">понятнее.</text>

<!-- подзаголовок -->
<text x="56" y="464" class="m" font-size="25" font-weight="500" fill="{LIGHT}">Понятные разборы личных финансов, банковских продуктов,</text>
<text x="56" y="502" class="m" font-size="25" font-weight="500" fill="{LIGHT}">налогов и инвестиций — без обещаний лёгких денег.</text>

<!-- синяя плитка -->
<rect x="900" y="250" width="214" height="214" rx="48" fill="{ACCENT}"/>
<text x="1007" y="390" text-anchor="middle" class="m" font-size="92" font-weight="800" fill="{INK}" letter-spacing="-3">АК</text>

<!-- подвал -->
<line x1="56" y1="558" x2="1144" y2="558" stroke="#2a2e37"/>
<text x="56" y="602" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>
<text x="1144" y="602" text-anchor="end" class="m" font-size="20" font-weight="500" fill="{LIGHT}">Арсений Кузнецов · автор</text>
"""
    defs = f"""
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#14161b"/>
    <stop offset=".55" stop-color="#0c0d11"/>
    <stop offset="1" stop-color="#08090c"/>
  </linearGradient>
  <radialGradient id="glow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".2"/>
    <stop offset=".55" stop-color="{ACCENT}" stop-opacity=".06"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">
<title id="title">Kuzyainvest — финансовое медиа Арсения Кузнецова</title>
<desc id="desc">Брендовая карточка: Деньги становятся понятнее. Понятные разборы личных финансов, банковских продуктов, налогов и инвестиций — без обещаний лёгких денег.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    svg = build()
    path = os.path.join(ROOT, "assets", "img", "og-brand.svg")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(svg)
    print(f"og-brand.svg: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
