#!/usr/bin/env python3
"""Собирает обложку, иллюстрацию и карточку статьи о досрочном погашении.

Запуск:
    python tools/make-early-repayment-art.py

Скрипт пересчитывает графики по той же аннуитетной модели, что и калькулятор,
и встраивает в SVG сабсеты Manrope и DM Mono (OFL), чтобы типографика
не зависела от шрифтов на устройстве читателя.

Оформление — серия «Blue Plate»: крупные подписи (от 22 px), светлый текст
вместо серого, акцентные синие плашки для ключевых мыслей.
"""

from __future__ import annotations

import base64
import io
import os
import re
import sys
import urllib.request
from html import unescape

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.environ.get("KUZYA_FONT_CACHE", os.path.join(ROOT, ".font-cache"))

FONT_URLS = {
    "manrope-cyr.woff2": "https://fonts.gstatic.com/s/manrope/v23/xn7gYHE41ni1AdIRggOxSuXd.woff2",
    "manrope-lat.woff2": "https://fonts.gstatic.com/s/manrope/v23/xn7gYHE41ni1AdIRggexSg.woff2",
    "dmmono-400-lat.woff2": "https://fonts.gstatic.com/s/dmmono/v16/aFTU7PB1QTsUX8KYthqQBA.woff2",
    "dmmono-400-latext.woff2": "https://fonts.gstatic.com/s/dmmono/v16/aFTU7PB1QTsUX8KYthSQBLyM.woff2",
    "dmmono-500-lat.woff2": "https://fonts.gstatic.com/s/dmmono/v16/aFTR7PB1QTsUX8KYvumzEYOtbQ.woff2",
    "dmmono-500-latext.woff2": "https://fonts.gstatic.com/s/dmmono/v16/aFTR7PB1QTsUX8KYvumzEY2tbZX9.woff2",
}

ACCENT = "#2589FF"
WHITE = "#f4f2ec"
LIGHT = "#d5d9e2"      # читаемый вторичный текст
DIM = "#aeb4c0"        # только для домена и служебных подписей
INK = "#06101E"        # тёмный текст на синей плашке
MUTED = "#96948e"      # оставлено для совместимости импортов
MUTED_2 = "#6f6d68"    # оставлено для совместимости импортов


# --------------------------------------------------------------------------
# Финансовая модель (совпадает с tools/credit-calculator.js)
# --------------------------------------------------------------------------

def simulate(principal, annual_rate, months, extra_at=None, mode="term"):
    monthly_rate = annual_rate / 1200
    payment = principal / months if monthly_rate == 0 else principal * monthly_rate / (1 - (1 + monthly_rate) ** -months)
    balance = principal
    interest_total = 0.0
    count = 0
    balances = [balance]
    while balance > 0.005 and count < 600:
        count += 1
        interest = balance * monthly_rate
        pay = payment
        if extra_at and count == extra_at[0]:
            pay += extra_at[1]
        pay = min(balance + interest, pay)
        principal_paid = pay - interest
        balance = max(0.0, balance - principal_paid)
        interest_total += interest
        balances.append(balance)
        if extra_at and count == extra_at[0] and mode == "payment":
            left = months - count
            payment = balance * monthly_rate / (1 - (1 + monthly_rate) ** -left) if left > 0 else balance
    return {
        "payment": principal / months if monthly_rate == 0 else principal * monthly_rate / (1 - (1 + monthly_rate) ** -months),
        "interest": interest_total,
        "months": count,
        "balances": balances,
    }


def num(value, digits=1):
    text = f"{value:.{digits}f}"
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text


def money_mln(value):
    return num(value / 1_000_000, 2).replace(".", ",")


# --------------------------------------------------------------------------
# Шрифты: сабсеты в data:URI
# --------------------------------------------------------------------------

def ensure_font(name):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name)
    if not os.path.exists(path):
        print(f"Скачиваю {name}…")
        urllib.request.urlretrieve(FONT_URLS[name], path)
    return path


def subset_font(name, chars, flavor="woff2"):
    path = ensure_font(name)
    font = TTFont(path)
    cmap = font.getBestCmap()
    unicodes = sorted({ord(ch) for ch in chars if ord(ch) in cmap})
    if not unicodes:
        return None
    options = Options()
    options.flavor = flavor
    options.hinting = False
    options.layout_features = ["kern", "liga", "calt"]
    options.name_IDs = [1, 2, 4, 6]
    options.notdef_outline = True
    subsetter = Subsetter(options=options)
    subsetter.populate(unicodes=unicodes)
    subsetter.subset(font)
    font.flavor = flavor
    buffer = io.BytesIO()
    font.save(buffer)
    data = base64.b64encode(buffer.getvalue()).decode("ascii")
    return data, unicodes


def unicode_range(codepoints):
    return ",".join(f"U+{code:04X}" for code in codepoints)


def visible_text(svg_body):
    chunks = re.findall(r"<text\b[^>]*>(.*?)</text>", svg_body, flags=re.S)
    text = " ".join(re.sub(r"<[^>]+>", "", chunk) for chunk in chunks)
    return unescape(text)


def build_font_css(svg_body, dm_chars):
    all_text = visible_text(svg_body)
    rules = []

    for source in ("manrope-cyr.woff2", "manrope-lat.woff2"):
        result = subset_font(source, all_text)
        if not result:
            continue
        data, codepoints = result
        rules.append(
            "@font-face{font-family:'Manrope';font-style:normal;font-weight:200 800;"
            f"src:url(data:font/woff2;base64,{data}) format('woff2');unicode-range:{unicode_range(codepoints)}}}"
        )

    for weight in ("400", "500"):
        for source in (f"dmmono-{weight}-lat.woff2", f"dmmono-{weight}-latext.woff2"):
            result = subset_font(source, dm_chars)
            if not result:
                continue
            data, codepoints = result
            rules.append(
                f"@font-face{{font-family:'DM Mono';font-style:normal;font-weight:{weight};"
                f"src:url(data:font/woff2;base64,{data}) format('woff2');unicode-range:{unicode_range(codepoints)}}}"
            )

    return "\n".join(rules)


BASE_CSS = """
.m{font-family:'Manrope',Arial,sans-serif}
.serif{font-family:Georgia,'Times New Roman',serif;font-style:italic}
.dm{font-family:'DM Mono',ui-monospace,monospace}
text{font-kerning:normal}
"""


# --------------------------------------------------------------------------
# Обложка 1600×900
# --------------------------------------------------------------------------

def build_cover(std, term, pay, dm_chars):
    W, H = 1600, 900
    x0, x1 = 700, 1504
    y_top, y_bot = 444, 772
    plot_w = x1 - x0
    plot_h = y_bot - y_top
    months = 240
    principal = 5_000_000

    def px(month):
        return x0 + plot_w * month / months

    def py(balance):
        return y_bot - plot_h * balance / principal

    def path(points):
        return "M" + " L".join(f"{num(x)},{num(y)}" for x, y in points)

    def curve(extra_balances, end_month):
        points = [(px(m), py(std["balances"][m])) for m in range(0, 13)]
        points.append((px(12), py(extra_balances[12])))
        points.extend((px(m), py(extra_balances[m])) for m in range(13, end_month + 1))
        return points

    term_points = curve(term["balances"], term["months"])
    pay_points = curve(pay["balances"], pay["months"])
    term_path = path(term_points)
    pay_path = path(pay_points)
    area_path = f"{term_path} L{num(px(term['months']))},{y_bot} L{x0},{y_bot} Z"

    fork_x, fork_y = px(12), py(term["balances"][12])
    payoff_x = px(term["months"])
    payoff_label_x = payoff_x + 16

    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")

    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1180" cy="650" rx="500" ry="340" fill="url(#cglow)"/>

<!-- сетка графика -->
<g stroke="#1c2028" stroke-width="1">
  <line x1="{x0}" y1="{y_top}" x2="{x1}" y2="{y_top}"/>
  <line x1="{x0}" y1="{num(y_top + plot_h * 0.25)}" x2="{x1}" y2="{num(y_top + plot_h * 0.25)}"/>
  <line x1="{x0}" y1="{num(y_top + plot_h * 0.5)}" x2="{x1}" y2="{num(y_top + plot_h * 0.5)}"/>
  <line x1="{x0}" y1="{num(y_top + plot_h * 0.75)}" x2="{x1}" y2="{num(y_top + plot_h * 0.75)}"/>
  <line x1="{num(px(60))}" y1="{y_top}" x2="{num(px(60))}" y2="{y_bot}"/>
  <line x1="{num(px(120))}" y1="{y_top}" x2="{num(px(120))}" y2="{y_bot}"/>
  <line x1="{num(px(180))}" y1="{y_top}" x2="{num(px(180))}" y2="{y_bot}"/>
</g>
<line x1="{x0}" y1="{y_bot}" x2="{x1}" y2="{y_bot}" stroke="#3b404b" stroke-width="1"/>

<!-- график -->
<path d="{area_path}" fill="url(#cfill)"/>
<path d="{pay_path}" fill="none" stroke="#e8e5de" stroke-width="3" stroke-dasharray="10 8" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>
<path d="{term_path}" fill="none" stroke="{ACCENT}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round" opacity=".16"/>
<path d="{term_path}" fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>

<!-- маркеры -->
<circle cx="{x0}" cy="{y_top}" r="5" fill="#e8e5de"/>
<circle cx="{num(fork_x)}" cy="{num(fork_y)}" r="7.5" fill="{ACCENT}" stroke="#0a0d14" stroke-width="3"/>
<line x1="{num(payoff_x)}" y1="{y_bot}" x2="{num(payoff_x)}" y2="702" stroke="{ACCENT}" stroke-width="1.6" stroke-dasharray="2 5" opacity=".7"/>
<circle cx="{num(payoff_x)}" cy="{y_bot}" r="17" fill="none" stroke="{ACCENT}" stroke-width="1.5" opacity=".45"/>
<circle cx="{num(payoff_x)}" cy="{y_bot}" r="6.5" fill="{ACCENT}" stroke="#0a0d14" stroke-width="2.5"/>
<circle cx="{x1}" cy="{y_bot}" r="5" fill="#e8e5de" stroke="#0a0d14" stroke-width="2"/>

<!-- ось X -->
<g stroke="#4a505c" stroke-width="1">
  <line x1="{x0}" y1="{y_bot}" x2="{x0}" y2="{y_bot + 8}"/>
  <line x1="{num(px(60))}" y1="{y_bot}" x2="{num(px(60))}" y2="{y_bot + 8}"/>
  <line x1="{num(px(120))}" y1="{y_bot}" x2="{num(px(120))}" y2="{y_bot + 8}"/>
  <line x1="{num(px(180))}" y1="{y_bot}" x2="{num(px(180))}" y2="{y_bot + 8}"/>
  <line x1="{x1}" y1="{y_bot}" x2="{x1}" y2="{y_bot + 8}"/>
</g>
<g class="m" font-size="23" font-weight="500" fill="{LIGHT}">
  <text x="{x0}" y="818" class="dm" font-weight="400">0</text>
  <text x="{num(px(60))}" y="818" text-anchor="middle"><tspan class="dm" font-weight="400">5</tspan> лет</text>
  <text x="{num(px(120))}" y="818" text-anchor="middle"><tspan class="dm" font-weight="400">10</tspan> лет</text>
  <text x="{num(px(180))}" y="818" text-anchor="middle"><tspan class="dm" font-weight="400">15</tspan> лет</text>
  <text x="{x1}" y="818" text-anchor="end"><tspan class="dm" font-weight="400">20</tspan> лет</text>
</g>

<!-- подпись точки закрытия -->
<text x="{num(payoff_label_x)}" y="690" class="m" font-size="32" font-weight="800" fill="{WHITE}" letter-spacing="-.4">12 лет 5 мес</text>
<rect x="{num(payoff_label_x)}" y="703" width="224" height="46" rx="12" fill="{ACCENT}"/>
<text x="{num(payoff_label_x + 112)}" y="733" text-anchor="middle" class="m" font-size="20" font-weight="800" fill="{INK}" letter-spacing="1.2">ДОЛГ ЗАКРЫТ</text>

<!-- шапка -->
<rect x="90" y="64" width="330" height="48" rx="24" fill="{ACCENT}"/>
<text x="255" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.5">КРЕДИТЫ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<!-- заголовок -->
<text x="90" y="276" class="serif" font-size="132" letter-spacing="-3" fill="{ACCENT}">Срок</text>
<text x="98" y="330" class="m" font-size="34" font-weight="600" fill="{WHITE}">или</text>
<text x="90" y="466" class="serif" font-size="132" letter-spacing="-3" fill="{WHITE}">платёж?</text>
<text x="96" y="556" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Один досрочный взнос <tspan font-weight="800" fill="{WHITE}">500 000 ₽</tspan></text>
<text x="96" y="598" class="m" font-size="30" font-weight="500" fill="{LIGHT}">через год — и две разные даты</text>
<text x="96" y="640" class="m" font-size="30" font-weight="500" fill="{LIGHT}">закрытия кредита.</text>

<!-- плашка с дополнением -->
<rect x="96" y="690" width="560" height="108" rx="18" fill="{ACCENT}"/>
<text x="124" y="730" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">ПЕРЕПЛАТА ЗА КРЕДИТ</text>
<text x="124" y="774" class="m" font-size="29" font-weight="800" fill="{INK}">6,97 млн ₽ вместо 13,52 млн ₽</text>

<!-- главная цифра -->
<text x="1504" y="158" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">ЭКОНОМИЯ НА ПРОЦЕНТАХ</text>
<text x="1504" y="272" text-anchor="end" class="m" font-size="104" font-weight="800" letter-spacing="-3" fill="{WHITE}">6,55<tspan font-size="46" font-weight="600" letter-spacing="0" fill="{LIGHT}"> млн ₽</tspan></text>
<text x="1504" y="322" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">если сокращать срок кредита</text>

<!-- легенда и пояснение -->
<line x1="{x0}" y1="382" x2="{num(x0 + 42)}" y2="382" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>
<text x="{num(x0 + 54)}" y="391" class="m" font-size="22" font-weight="600" fill="{WHITE}">сократить срок</text>
<line x1="{x0 + 246}" y1="382" x2="{num(x0 + 288)}" y2="382" stroke="#e8e5de" stroke-width="3" stroke-dasharray="8 6" stroke-linecap="round"/>
<text x="{num(x0 + 300)}" y="391" class="m" font-size="22" font-weight="600" fill="{WHITE}">уменьшить платёж</text>
<circle cx="{num(x0 + 5)}" cy="420" r="5.5" fill="{ACCENT}"/>
<text x="{num(x0 + 20)}" y="428" class="m" font-size="22" font-weight="500" fill="{LIGHT}">взнос <tspan font-weight="800" fill="{WHITE}">500 000 ₽</tspan> через 12 месяцев</text>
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
  <linearGradient id="cfill" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".28"/>
    <stop offset=".6" stop-color="{ACCENT}" stop-opacity=".08"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity=".01"/>
  </linearGradient>
</defs>"""

    font_css = build_font_css(body, dm_chars)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ctitle cdesc">
<title id="ctitle">Досрочное погашение кредита: что выгоднее — срок или платёж</title>
<desc id="cdesc">Обложка статьи. Синяя линия — остаток долга, если сокращать срок: после взноса 500 000 ₽ через 12 месяцев долг закрывается через 12 лет 5 месяцев. Светлый пунктир — если уменьшать платёж: долг тянется все 20 лет. Экономия на процентах — 6,55 млн ₽, переплата 6,97 млн ₽ вместо 13,52 млн ₽.</desc>
<style>{font_css}
{BASE_CSS}</style>{defs}{body}
</svg>
"""
    return svg


# --------------------------------------------------------------------------
# Иллюстрация 1200×640
# --------------------------------------------------------------------------

def build_figure(std, term, pay, dm_chars):
    W, H = 1200, 640
    x0, x1 = 96, 1144
    y_top, y_bot = 228, 482
    plot_w = x1 - x0
    plot_h = y_bot - y_top
    months = 240
    principal = 5_000_000

    def px(month):
        return x0 + plot_w * month / months

    def py(balance):
        return y_bot - plot_h * balance / principal

    def path(points):
        return "M" + " L".join(f"{num(x)},{num(y)}" for x, y in points)

    def curve(extra_balances, end_month):
        points = [(px(m), py(std["balances"][m])) for m in range(0, 13)]
        points.append((px(12), py(extra_balances[12])))
        points.extend((px(m), py(extra_balances[m])) for m in range(13, end_month + 1))
        return points

    std_points = [(px(m), py(std["balances"][m])) for m in range(0, months + 1)]
    term_points = curve(term["balances"], term["months"])
    pay_points = curve(pay["balances"], pay["months"])
    std_path = path(std_points)
    term_path = path(term_points)
    pay_path = path(pay_points)
    term_area = f"{term_path} L{num(px(term['months']))},{y_bot} L{x0},{y_bot} Z"

    fork_x, fork_y = px(12), py(term["balances"][12])
    payoff_x = px(term["months"])
    payoff_label_x = payoff_x + 16

    dm_chars.update("0123456789 .,₽·—")

    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="540" rx="420" ry="240" fill="url(#fglow)"/>

<!-- сетка -->
<g stroke="#1d2129" stroke-width="1">
  <line x1="{num(px(60))}" y1="{y_top}" x2="{num(px(60))}" y2="{y_bot}"/>
  <line x1="{num(px(120))}" y1="{y_top}" x2="{num(px(120))}" y2="{y_bot}"/>
  <line x1="{num(px(180))}" y1="{y_top}" x2="{num(px(180))}" y2="{y_bot}"/>
  <line x1="{x0}" y1="{num(y_top + plot_h * 0.5)}" x2="{x1}" y2="{num(y_top + plot_h * 0.5)}"/>
</g>
<line x1="{x0}" y1="{y_top}" x2="{x1}" y2="{y_top}" stroke="#2a2e37" stroke-width="1"/>
<line x1="{x0}" y1="{y_bot}" x2="{x1}" y2="{y_bot}" stroke="#4a505c" stroke-width="1"/>
<line x1="{num(fork_x)}" y1="{y_top}" x2="{num(fork_x)}" y2="{y_bot}" stroke="{ACCENT}" stroke-width="1.2" stroke-dasharray="3 7" opacity=".45"/>

<!-- подпись оси Y -->
<text x="56" y="212" class="m" font-size="20" font-weight="700" letter-spacing=".4" fill="{LIGHT}">ОСТАТОК ДОЛГА, МЛН ₽</text>
<g class="dm" font-size="22" font-weight="400" fill="{LIGHT}" text-anchor="end">
  <text x="80" y="{num(y_top + 8)}">5,0</text>
  <text x="80" y="{num(y_top + plot_h * 0.5 + 8)}">2,5</text>
  <text x="80" y="{y_bot}">0</text>
</g>

<!-- подписи оси X -->
<g class="m" font-size="22" font-weight="500" fill="{LIGHT}">
  <text x="{x0}" y="520">0</text>
  <text x="{num(px(60))}" y="520" text-anchor="middle"><tspan class="dm" font-weight="400">5</tspan> лет</text>
  <text x="{num(px(120))}" y="520" text-anchor="middle"><tspan class="dm" font-weight="400">10</tspan> лет</text>
  <text x="{num(px(180))}" y="520" text-anchor="middle"><tspan class="dm" font-weight="400">15</tspan> лет</text>
  <text x="{x1}" y="520" text-anchor="end"><tspan class="dm" font-weight="400">20</tspan> лет</text>
</g>

<!-- график -->
<path d="{term_area}" fill="url(#ffill)"/>
<path d="{std_path}" fill="none" stroke="#868b96" stroke-width="3" stroke-dasharray="3 8" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{pay_path}" fill="none" stroke="{WHITE}" stroke-width="3.2" stroke-dasharray="10 7" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{term_path}" fill="none" stroke="{ACCENT}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" opacity=".16"/>
<path d="{term_path}" fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>

<!-- маркер взноса и выноска -->
<circle cx="{num(fork_x)}" cy="{num(py(std['balances'][12]))}" r="4" fill="{WHITE}"/>
<circle cx="{num(fork_x)}" cy="{num(fork_y)}" r="7" fill="{ACCENT}" stroke="#0c1016" stroke-width="3"/>
<text x="162" y="326" class="m" font-size="22" font-weight="600" fill="#a9c9ff">досрочный взнос</text>
<text x="162" y="368" class="dm" font-size="34" font-weight="500" fill="{WHITE}">500 000 ₽</text>

<!-- точка закрытия -->
<circle cx="{num(payoff_x)}" cy="{y_bot}" r="14" fill="none" stroke="{ACCENT}" stroke-width="1.5" opacity=".5"/>
<circle cx="{num(payoff_x)}" cy="{y_bot}" r="6.5" fill="{ACCENT}" stroke="#0c1016" stroke-width="2.5"/>
<text x="{num(payoff_label_x)}" y="404" class="m" font-size="32" font-weight="800" fill="{WHITE}" letter-spacing="-.3">12 лет 5 мес</text>
<rect x="{num(payoff_label_x)}" y="418" width="204" height="42" rx="10" fill="{ACCENT}"/>
<text x="{num(payoff_label_x + 102)}" y="446" text-anchor="middle" class="m" font-size="19" font-weight="800" fill="{INK}" letter-spacing="1.1">ДОЛГ ЗАКРЫТ</text>
<circle cx="{x1}" cy="{y_bot}" r="5" fill="{WHITE}" stroke="#0c1016" stroke-width="2"/>

<!-- шапка -->
<rect x="56" y="34" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="46" class="m" font-size="22" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ВЗНОС <tspan class="dm" font-weight="500" fill="{WHITE}">500 000 ₽</tspan> НА 12-М МЕСЯЦЕ</text>
<text x="54" y="118" class="serif" font-size="56" letter-spacing="-1" fill="{WHITE}">Один платёж — две даты</text>

<!-- легенда -->
<g class="m" font-size="22" font-weight="500">
  <line x1="56" y1="164" x2="98" y2="164" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>
  <text x="110" y="172" fill="{WHITE}">сократить срок</text>
  <line x1="292" y1="164" x2="334" y2="164" stroke="{WHITE}" stroke-width="3" stroke-dasharray="9 6" stroke-linecap="round"/>
  <text x="346" y="172" fill="{WHITE}">уменьшить платёж</text>
  <line x1="580" y1="164" x2="622" y2="164" stroke="#868b96" stroke-width="3" stroke-dasharray="3 7" stroke-linecap="round"/>
  <text x="634" y="172" fill="{LIGHT}">без досрочного погашения</text>
</g>

<!-- итоги -->
<line x1="56" y1="544" x2="{x1}" y2="544" stroke="#2a2e37" stroke-width="1"/>
<g class="m">
  <text x="56" y="578" font-size="20" font-weight="700" letter-spacing=".9" fill="{LIGHT}">БЕЗ ДОСРОЧНЫХ</text>
  <text x="56" y="618" font-size="34" font-weight="800" fill="{WHITE}">13,52 млн ₽</text>
  <text x="452" y="578" font-size="20" font-weight="700" letter-spacing=".9" fill="{ACCENT}">ЕСЛИ СОКРАЩАТЬ СРОК</text>
  <text x="452" y="618" font-size="34" font-weight="800" fill="{WHITE}">6,97 млн ₽</text>
  <text x="850" y="578" font-size="20" font-weight="700" letter-spacing=".9" fill="{LIGHT}">ЕСЛИ УМЕНЬШАТЬ ПЛАТЁЖ</text>
  <text x="850" y="618" font-size="34" font-weight="800" fill="{WHITE}">12,25 млн ₽</text>
</g>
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
  <linearGradient id="ffill" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".26"/>
    <stop offset=".65" stop-color="{ACCENT}" stop-opacity=".07"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity=".01"/>
  </linearGradient>
</defs>"""

    font_css = build_font_css(body, dm_chars)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">
<title id="title">Остаток долга при двух стратегиях досрочного погашения</title>
<desc id="desc">После досрочного взноса 500 000 ₽ на 12-м месяце синяя линия при сокращении срока приходит к нулю через 12 лет 5 месяцев. При уменьшении платежа и без досрочных погашений долг тянется 20 лет. Переплата за весь срок: 6,97 млн ₽, 12,25 млн ₽ и 13,52 млн ₽ соответственно.</desc>
<style>{font_css}
{BASE_CSS}</style>{defs}{body}
</svg>
"""
    return svg


# --------------------------------------------------------------------------
# Карточка для главной: композиция, устойчивая к обрезке (1600×900)
# --------------------------------------------------------------------------

def build_card(std, term, pay, dm_chars):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")

    body = f"""
<rect width="{W}" height="{H}" fill="url(#kbg)"/>
<ellipse cx="1090" cy="590" rx="540" ry="360" fill="url(#kglow)"/>

<!-- плашка-рубрика -->
<rect x="298" y="222" width="350" height="48" rx="24" fill="{ACCENT}"/>
<text x="473" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">КРЕДИТЫ · РАЗБОР</text>

<!-- заголовок -->
<text x="296" y="404" class="serif" font-size="134" letter-spacing="-3" fill="{ACCENT}">Срок</text>
<text x="302" y="454" class="m" font-size="34" font-weight="600" fill="{WHITE}">или</text>
<text x="296" y="594" class="serif" font-size="134" letter-spacing="-3" fill="{WHITE}">платёж?</text>
<text x="300" y="654" class="m" font-size="30" font-weight="500" fill="{LIGHT}">Один взнос — две даты закрытия</text>

<!-- главная цифра -->
<text x="1300" y="264" text-anchor="end" class="m" font-size="28" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ЭКОНОМИЯ НА ПРОЦЕНТАХ</text>
<text x="1300" y="356" text-anchor="end" class="m" font-size="84" font-weight="800" letter-spacing="-2.5" fill="{WHITE}">6,55<tspan font-size="42" font-weight="600" letter-spacing="0" fill="{LIGHT}"> млн ₽</tspan></text>
<text x="1300" y="402" text-anchor="end" class="m" font-size="27" font-weight="500" fill="{LIGHT}">если сокращать срок кредита</text>

<!-- синяя плашка-дополнение -->
<rect x="900" y="432" width="400" height="130" rx="18" fill="{ACCENT}"/>
<text x="1100" y="492" text-anchor="middle" class="m" font-size="48" font-weight="800" fill="{INK}" letter-spacing="-1">12 лет 5 мес</text>
<text x="1100" y="536" text-anchor="middle" class="m" font-size="24" font-weight="800" fill="{INK}" letter-spacing="1.3">ДОЛГ ЗАКРЫТ</text>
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

    font_css = build_font_css(body, dm_chars)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ktitle kdesc">
<title id="ktitle">Досрочное погашение кредита: срок или платёж</title>
<desc id="kdesc">Один взнос 500 000 ₽ через год: при сокращении срока долг закрывается через 12 лет 5 месяцев, экономия на процентах — 6,55 млн ₽. Если уменьшать платёж, кредит длится 20 лет.</desc>
<style>{font_css}
{BASE_CSS}</style>{defs}{body}
</svg>
"""
    return svg


def main():
    principal, rate, months = 5_000_000, 18, 240
    std = simulate(principal, rate, months)
    term = simulate(principal, rate, months, extra_at=(12, 500_000), mode="term")
    pay = simulate(principal, rate, months, extra_at=(12, 500_000), mode="payment")

    # Контрольные цифры из статьи
    assert round(std["interest"]) == 13_519_738, std["interest"]
    assert round(term["interest"]) == 6_970_580, term["interest"]
    assert round(pay["interest"]) == 12_250_369, pay["interest"]
    assert term["months"] == 149 and pay["months"] == 240, (term["months"], pay["months"])

    dm_chars = set()
    cover = build_cover(std, term, pay, dm_chars)
    figure = build_figure(std, term, pay, dm_chars)
    card = build_card(std, term, pay, dm_chars)

    outputs = {
        "cover-early-repayment.svg": cover,
        "fig-early-repayment.svg": figure,
        "cover-early-repayment-card.svg": card,
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
