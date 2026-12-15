#!/usr/bin/env python3
"""Собирает обложку и иллюстрацию статьи о досрочном погашении.

Запуск:
    python tools/make-early-repayment-art.py

Скрипт пересчитывает графики по той же аннуитетной модели, что и калькулятор,
и встраивает в SVG сабсеты Manrope и DM Mono (OFL), чтобы типографика
не зависела от шрифтов на устройстве читателя.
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
MUTED = "#96948e"
MUTED_2 = "#6f6d68"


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
    x0, x1 = 676, 1504
    y_top, y_bot = 420, 780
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
    payoff_label_x = payoff_x + 17

    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")

    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1175" cy="672" rx="480" ry="330" fill="url(#cglow)"/>

<!-- сетка графика -->
<g stroke="#1b1b1b" stroke-width="1">
  <line x1="{x0}" y1="420" x2="{x1}" y2="420"/>
  <line x1="{x0}" y1="510" x2="{x1}" y2="510"/>
  <line x1="{x0}" y1="600" x2="{x1}" y2="600"/>
  <line x1="{x0}" y1="690" x2="{x1}" y2="690"/>
  <line x1="{num(px(60))}" y1="{y_top}" x2="{num(px(60))}" y2="{y_bot}"/>
  <line x1="{num(px(120))}" y1="{y_top}" x2="{num(px(120))}" y2="{y_bot}"/>
  <line x1="{num(px(180))}" y1="{y_top}" x2="{num(px(180))}" y2="{y_bot}"/>
</g>
<line x1="{x0}" y1="{y_bot}" x2="{x1}" y2="{y_bot}" stroke="#343434" stroke-width="1"/>

<!-- график -->
<path d="{area_path}" fill="url(#cfill)"/>
<path d="{pay_path}" fill="none" stroke="#e8e5de" stroke-width="2.6" stroke-dasharray="9 8" stroke-linecap="round" stroke-linejoin="round" opacity=".82"/>
<path d="{term_path}" fill="none" stroke="{ACCENT}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" opacity=".13"/>
<path d="{term_path}" fill="none" stroke="{ACCENT}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>

<!-- маркеры -->
<circle cx="{x0}" cy="{y_top}" r="4" fill="#e8e5de"/>
<circle cx="{num(fork_x)}" cy="{num(fork_y)}" r="6.5" fill="{ACCENT}" stroke="#0a0a0a" stroke-width="3"/>
<line x1="{num(payoff_x)}" y1="{y_bot}" x2="{num(payoff_x)}" y2="734" stroke="{ACCENT}" stroke-width="1.4" stroke-dasharray="2 5" opacity=".55"/>
<circle cx="{num(payoff_x)}" cy="{y_bot}" r="15" fill="none" stroke="{ACCENT}" stroke-width="1.2" opacity=".3"/>
<circle cx="{num(payoff_x)}" cy="{y_bot}" r="5.2" fill="{ACCENT}" stroke="#0a0a0a" stroke-width="2.5"/>
<circle cx="{x1}" cy="{y_bot}" r="4.5" fill="#e8e5de" stroke="#0a0a0a" stroke-width="2"/>

<!-- ось X -->
<g stroke="#3a3a3a" stroke-width="1">
  <line x1="{x0}" y1="{y_bot}" x2="{x0}" y2="{y_bot + 7}"/>
  <line x1="{num(px(60))}" y1="{y_bot}" x2="{num(px(60))}" y2="{y_bot + 7}"/>
  <line x1="{num(px(120))}" y1="{y_bot}" x2="{num(px(120))}" y2="{y_bot + 7}"/>
  <line x1="{num(px(180))}" y1="{y_bot}" x2="{num(px(180))}" y2="{y_bot + 7}"/>
  <line x1="{x1}" y1="{y_bot}" x2="{x1}" y2="{y_bot + 7}"/>
</g>
<line x1="{num(payoff_x)}" y1="{y_bot}" x2="{num(payoff_x)}" y2="{y_bot + 9}" stroke="{ACCENT}" stroke-width="2"/>
<g class="m" font-size="15" font-weight="500" fill="#8a8882">
  <text x="{x0}" y="814" class="dm" font-weight="400">0</text>
  <text x="{num(px(60))}" y="814" text-anchor="middle"><tspan class="dm" font-weight="400">5</tspan> лет</text>
  <text x="{num(px(120))}" y="814" text-anchor="middle"><tspan class="dm" font-weight="400">10</tspan> лет</text>
  <text x="{num(px(180))}" y="814" text-anchor="middle"><tspan class="dm" font-weight="400">15</tspan> лет</text>
  <text x="{x1}" y="814" text-anchor="end"><tspan class="dm" font-weight="400">20</tspan> лет</text>
</g>

<!-- подпись точки закрытия -->
<text x="{num(payoff_label_x)}" y="726" class="m" font-size="20" font-weight="800" fill="{WHITE}" letter-spacing="-.3">12 лет 5 мес</text>
<text x="{num(payoff_label_x)}" y="748" class="m" font-size="12" font-weight="700" fill="{ACCENT}" letter-spacing="1.3">ДОЛГ ЗАКРЫТ</text>

<!-- шапка -->
<rect x="96" y="92" width="8" height="8" fill="{ACCENT}"/>
<text x="116" y="103" class="m" font-size="14" font-weight="700" letter-spacing="2.1" fill="#b9b6af">КРЕДИТЫ · РАЗБОР</text>
<text x="{x1}" y="103" text-anchor="end" class="dm" font-size="14" fill="{MUTED_2}">kuzyainvest.ru</text>

<!-- заголовок -->
<text x="92" y="282" class="serif" font-size="130" letter-spacing="-3" fill="{ACCENT}">Срок</text>
<text x="98" y="350" class="m" font-size="28" font-weight="500" fill="{MUTED_2}">или</text>
<text x="92" y="492" class="serif" font-size="130" letter-spacing="-3" fill="{WHITE}">платёж?</text>
<text x="96" y="574" class="m" font-size="22" fill="#aaa7a0">Один досрочный взнос <tspan font-weight="700" fill="{WHITE}">500 000 ₽</tspan> через год —</text>
<text x="96" y="604" class="m" font-size="22" fill="#aaa7a0">и две разные даты закрытия кредита.</text>

<!-- главная цифра -->
<text x="{x1}" y="160" text-anchor="end" class="m" font-size="13.5" font-weight="700" letter-spacing="1.9" fill="{MUTED}">ЭКОНОМИЯ НА ПРОЦЕНТАХ</text>
<text x="{x1}" y="246" text-anchor="end" class="m" font-size="72" font-weight="800" letter-spacing="-2.6" fill="{WHITE}">6,55<tspan font-size="40" font-weight="600" letter-spacing="0" fill="{MUTED}"> млн ₽</tspan></text>
<text x="{x1}" y="294" text-anchor="end" class="m" font-size="17" fill="{MUTED}">если сокращать срок кредита</text>

<!-- легенда и выноска -->
<circle cx="{x0}" cy="389" r="4.5" fill="{ACCENT}"/>
<text x="{x0 + 15}" y="394" class="m" font-size="15" fill="#b9b6af">взнос <tspan class="dm" font-weight="500" fill="{WHITE}">500 000 ₽</tspan> через 12 месяцев</text>
<g>
  <line x1="1157" y1="389" x2="1189" y2="389" stroke="{ACCENT}" stroke-width="3.5" stroke-linecap="round"/>
  <text x="1199" y="394" class="m" font-size="14.5" font-weight="500" fill="#c3c0ba">сократить срок</text>
  <line x1="1329" y1="389" x2="1361" y2="389" stroke="#e8e5de" stroke-width="2.4" stroke-dasharray="7 5" stroke-linecap="round"/>
  <text x="1371" y="394" class="m" font-size="14.5" font-weight="500" fill="#c3c0ba">уменьшить платёж</text>
</g>
"""

    defs = f"""
<defs>
  <linearGradient id="cbg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#121212"/>
    <stop offset=".55" stop-color="#0b0b0b"/>
    <stop offset="1" stop-color="#080808"/>
  </linearGradient>
  <radialGradient id="cglow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".17"/>
    <stop offset=".55" stop-color="{ACCENT}" stop-opacity=".05"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="cfill" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".24"/>
    <stop offset=".6" stop-color="{ACCENT}" stop-opacity=".07"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity=".01"/>
  </linearGradient>
</defs>"""

    font_css = build_font_css(body, dm_chars)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ctitle cdesc">
<title id="ctitle">Досрочное погашение кредита: что выгоднее — срок или платёж</title>
<desc id="cdesc">Обложка статьи. Синяя линия — остаток долга, если сокращать срок: после взноса 500 000 ₽ через 12 месяцев долг закрывается через 12 лет 5 месяцев. Светлый пунктир — если уменьшать платёж: долг тянется все 20 лет. Экономия на процентах при сокращении срока — 6,55 млн ₽.</desc>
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
    x0, x1 = 92, 1144
    y_top, y_bot = 176, 532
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
    payoff_label_x = payoff_x + 17

    dm_chars.update("0123456789 .,₽·—")

    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="520" rx="360" ry="210" fill="url(#fglow)"/>

<!-- сетка -->
<g stroke="#191919" stroke-width="1">
  <line x1="{num(px(60))}" y1="{y_top}" x2="{num(px(60))}" y2="{y_bot}"/>
  <line x1="{num(px(120))}" y1="{y_top}" x2="{num(px(120))}" y2="{y_bot}"/>
  <line x1="{num(px(180))}" y1="{y_top}" x2="{num(px(180))}" y2="{y_bot}"/>
  <line x1="{x0}" y1="265" x2="{x1}" y2="265"/>
  <line x1="{x0}" y1="443" x2="{x1}" y2="443"/>
</g>
<line x1="{x0}" y1="176" x2="{x1}" y2="176" stroke="#1e1e1e" stroke-width="1"/>
<line x1="{x0}" y1="354" x2="{x1}" y2="354" stroke="#242424" stroke-width="1" stroke-dasharray="3 7"/>
<line x1="{x0}" y1="{y_bot}" x2="{x1}" y2="{y_bot}" stroke="#363636" stroke-width="1"/>
<line x1="{num(fork_x)}" y1="{y_top}" x2="{num(fork_x)}" y2="{y_bot}" stroke="{ACCENT}" stroke-width="1" stroke-dasharray="2 6" opacity=".28"/>

<!-- подписи оси Y -->
<text x="56" y="158" class="m" font-size="13.5" font-weight="700" letter-spacing="1.5" fill="{MUTED_2}">ОСТАТОК ДОЛГА, МЛН ₽</text>
<g class="dm" font-size="15.5" font-weight="400" fill="#8a8882" text-anchor="end">
  <text x="80" y="181">5,0</text>
  <text x="80" y="359">2,5</text>
  <text x="80" y="537">0</text>
</g>

<!-- подписи оси X -->
<g class="m" font-size="15.5" font-weight="500" fill="#8a8882">
  <text x="{x0}" y="560">0</text>
  <text x="{num(px(60))}" y="560" text-anchor="middle"><tspan class="dm" font-weight="400">5</tspan> лет</text>
  <text x="{num(px(120))}" y="560" text-anchor="middle"><tspan class="dm" font-weight="400">10</tspan> лет</text>
  <text x="{num(px(180))}" y="560" text-anchor="middle"><tspan class="dm" font-weight="400">15</tspan> лет</text>
  <text x="{x1}" y="560" text-anchor="end"><tspan class="dm" font-weight="400">20</tspan> лет</text>
</g>

<!-- график -->
<path d="{term_area}" fill="url(#ffill)"/>
<path d="{std_path}" fill="none" stroke="{MUTED_2}" stroke-width="2.2" stroke-dasharray="2 6" stroke-linecap="round" stroke-linejoin="round"/>
<path d="{pay_path}" fill="none" stroke="{WHITE}" stroke-width="2.2" stroke-dasharray="8 6" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>
<path d="{term_path}" fill="none" stroke="{ACCENT}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" opacity=".12"/>
<path d="{term_path}" fill="none" stroke="{ACCENT}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>

<!-- маркер взноса -->
<line x1="{num(fork_x)}" y1="{num(fork_y + 10)}" x2="{num(fork_x)}" y2="296" stroke="{ACCENT}" stroke-width="1.2" stroke-dasharray="2 4" opacity=".6"/>
<circle cx="{num(fork_x)}" cy="{num(py(std['balances'][12]))}" r="3" fill="{WHITE}"/>
<circle cx="{num(fork_x)}" cy="{num(fork_y)}" r="5.5" fill="{ACCENT}" stroke="#0c0c0c" stroke-width="2.5"/>
<text x="160" y="302" class="m" font-size="15.5" font-weight="600" fill="#a9c9ff">досрочный взнос</text>
<text x="160" y="333" class="dm" font-size="23" font-weight="500" fill="{WHITE}">500 000 ₽</text>

<!-- точка закрытия -->
<circle cx="{num(payoff_x)}" cy="{y_bot}" r="13" fill="none" stroke="{ACCENT}" stroke-width="1.2" opacity=".32"/>
<circle cx="{num(payoff_x)}" cy="{y_bot}" r="5.5" fill="{ACCENT}" stroke="#0c0c0c" stroke-width="2.5"/>
<text x="{num(payoff_label_x)}" y="500" class="m" font-size="20" font-weight="800" fill="{WHITE}" letter-spacing="-.2">12 лет 5 мес</text>
<text x="{num(payoff_label_x)}" y="524" class="m" font-size="14" font-weight="700" fill="{ACCENT}" letter-spacing="1.4">ДОЛГ ЗАКРЫТ</text>
<circle cx="{x1}" cy="{y_bot}" r="4" fill="{WHITE}" stroke="#0c0c0c" stroke-width="2"/>

<!-- шапка -->
<text x="56" y="60" class="m" font-size="15.5" font-weight="700" letter-spacing="1.7" fill="{ACCENT}">ВЗНОС <tspan class="dm" font-weight="500" fill="{WHITE}">500 000 ₽</tspan> НА 12-М МЕСЯЦЕ</text>
<text x="54" y="120" class="serif" font-size="50" letter-spacing="-1" fill="{WHITE}">Один платёж — две даты</text>

<!-- легенда -->
<g class="m" font-size="17" font-weight="500">
  <line x1="840" y1="59" x2="876" y2="59" stroke="{ACCENT}" stroke-width="3.5" stroke-linecap="round"/>
  <text x="886" y="64" fill="{WHITE}">сократить срок</text>
  <line x1="840" y1="91" x2="876" y2="91" stroke="{WHITE}" stroke-width="2.2" stroke-dasharray="7 5" stroke-linecap="round"/>
  <text x="886" y="96" fill="#d5d2cb">уменьшить платёж</text>
  <line x1="840" y1="123" x2="876" y2="123" stroke="{MUTED_2}" stroke-width="2.2" stroke-dasharray="2 5" stroke-linecap="round"/>
  <text x="886" y="128" fill="{MUTED}">без досрочного погашения</text>
</g>

<!-- итоги -->
<line x1="56" y1="574" x2="{x1}" y2="574" stroke="#222" stroke-width="1"/>
<g class="m">
  <text x="56" y="591" font-size="15" font-weight="700" letter-spacing="1.1" fill="{MUTED_2}">ПЕРЕПЛАТА БЕЗ ДОСРОЧНЫХ</text>
  <text x="56" y="624" font-size="22" font-weight="800" fill="#c3c0ba">13,52 млн ₽</text>
  <text x="444" y="591" font-size="15" font-weight="700" letter-spacing="1.1" fill="{ACCENT}">ЕСЛИ СОКРАЩАТЬ СРОК</text>
  <text x="444" y="624" font-size="22" font-weight="800" fill="{WHITE}">6,97 млн ₽</text>
  <text x="824" y="591" font-size="15" font-weight="700" letter-spacing="1.1" fill="{MUTED_2}">ЕСЛИ УМЕНЬШАТЬ ПЛАТЁЖ</text>
  <text x="824" y="624" font-size="22" font-weight="800" fill="#c3c0ba">12,25 млн ₽</text>
</g>
"""

    defs = f"""
<defs>
  <linearGradient id="fbg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#111111"/>
    <stop offset=".6" stop-color="#0b0b0b"/>
    <stop offset="1" stop-color="#090909"/>
  </linearGradient>
  <radialGradient id="fglow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".12"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="ffill" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".22"/>
    <stop offset=".65" stop-color="{ACCENT}" stop-opacity=".06"/>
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
    x0, x1 = 850, 1300
    y_top, y_bot = 404, 652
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
    payoff_label_x = payoff_x + 13

    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")

    body = f"""
<rect width="{W}" height="{H}" fill="url(#kbg)"/>
<ellipse cx="1080" cy="610" rx="520" ry="340" fill="url(#kglow)"/>

<!-- сетка графика -->
<g stroke="#1b1b1b" stroke-width="1">
  <line x1="{x0}" y1="404" x2="{x1}" y2="404"/>
  <line x1="{x0}" y1="466" x2="{x1}" y2="466"/>
  <line x1="{x0}" y1="528" x2="{x1}" y2="528"/>
  <line x1="{x0}" y1="590" x2="{x1}" y2="590"/>
  <line x1="{num(px(60))}" y1="{y_top}" x2="{num(px(60))}" y2="{y_bot}"/>
  <line x1="{num(px(120))}" y1="{y_top}" x2="{num(px(120))}" y2="{y_bot}"/>
  <line x1="{num(px(180))}" y1="{y_top}" x2="{num(px(180))}" y2="{y_bot}"/>
</g>
<line x1="{x0}" y1="{y_bot}" x2="{x1}" y2="{y_bot}" stroke="#343434" stroke-width="1"/>

<!-- график -->
<path d="{area_path}" fill="url(#kfill)"/>
<path d="{pay_path}" fill="none" stroke="#e8e5de" stroke-width="2.4" stroke-dasharray="8 7" stroke-linecap="round" stroke-linejoin="round" opacity=".82"/>
<path d="{term_path}" fill="none" stroke="{ACCENT}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" opacity=".14"/>
<path d="{term_path}" fill="none" stroke="{ACCENT}" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>

<!-- маркеры -->
<circle cx="{x0}" cy="{y_top}" r="3.6" fill="#e8e5de"/>
<circle cx="{num(fork_x)}" cy="{num(fork_y)}" r="5.5" fill="{ACCENT}" stroke="#0a0a0a" stroke-width="2.5"/>
<line x1="{num(payoff_x)}" y1="{y_bot}" x2="{num(payoff_x)}" y2="620" stroke="{ACCENT}" stroke-width="1.3" stroke-dasharray="2 4" opacity=".55"/>
<circle cx="{num(payoff_x)}" cy="{y_bot}" r="12.5" fill="none" stroke="{ACCENT}" stroke-width="1.2" opacity=".3"/>
<circle cx="{num(payoff_x)}" cy="{y_bot}" r="4.6" fill="{ACCENT}" stroke="#0a0a0a" stroke-width="2.3"/>
<circle cx="{x1}" cy="{y_bot}" r="4" fill="#e8e5de" stroke="#0a0a0a" stroke-width="2"/>

<!-- ось X -->
<g stroke="#3a3a3a" stroke-width="1">
  <line x1="{x0}" y1="{y_bot}" x2="{x0}" y2="{y_bot + 6}"/>
  <line x1="{num(px(60))}" y1="{y_bot}" x2="{num(px(60))}" y2="{y_bot + 6}"/>
  <line x1="{num(px(120))}" y1="{y_bot}" x2="{num(px(120))}" y2="{y_bot + 6}"/>
  <line x1="{num(px(180))}" y1="{y_bot}" x2="{num(px(180))}" y2="{y_bot + 6}"/>
  <line x1="{x1}" y1="{y_bot}" x2="{x1}" y2="{y_bot + 6}"/>
</g>
<g class="m" font-size="13.5" font-weight="500" fill="#8a8882">
  <text x="{x0}" y="678" class="dm" font-weight="400">0</text>
  <text x="{num(px(60))}" y="678" text-anchor="middle"><tspan class="dm" font-weight="400">5</tspan> лет</text>
  <text x="{num(px(120))}" y="678" text-anchor="middle"><tspan class="dm" font-weight="400">10</tspan> лет</text>
  <text x="{num(px(180))}" y="678" text-anchor="middle"><tspan class="dm" font-weight="400">15</tspan> лет</text>
  <text x="{x1}" y="678" text-anchor="end"><tspan class="dm" font-weight="400">20</tspan> лет</text>
</g>

<!-- подпись точки закрытия -->
<text x="{num(payoff_label_x)}" y="616" class="m" font-size="16" font-weight="800" fill="{WHITE}" letter-spacing="-.2">12 лет 5 мес</text>
<text x="{num(payoff_label_x)}" y="635" class="m" font-size="11" font-weight="700" fill="{ACCENT}" letter-spacing="1.2">ДОЛГ ЗАКРЫТ</text>

<!-- шапка -->
<rect x="300" y="240" width="8" height="8" fill="{ACCENT}"/>
<text x="320" y="250" class="m" font-size="15" font-weight="700" letter-spacing="2.1" fill="#b9b6af">КРЕДИТЫ · РАЗБОР</text>

<!-- заголовок -->
<text x="298" y="382" class="serif" font-size="120" letter-spacing="-3" fill="{ACCENT}">Срок</text>
<text x="304" y="434" class="m" font-size="26" font-weight="500" fill="{MUTED_2}">или</text>
<text x="298" y="562" class="serif" font-size="120" letter-spacing="-3" fill="{WHITE}">платёж?</text>
<text x="300" y="640" class="m" font-size="19" fill="#aaa7a0">Один взнос — две даты закрытия</text>

<!-- главная цифра -->
<text x="{x1}" y="246" text-anchor="end" class="m" font-size="13" font-weight="700" letter-spacing="1.8" fill="{MUTED}">ЭКОНОМИЯ НА ПРОЦЕНТАХ</text>
<text x="{x1}" y="326" text-anchor="end" class="m" font-size="60" font-weight="800" letter-spacing="-2.2" fill="{WHITE}">6,55<tspan font-size="34" font-weight="600" letter-spacing="0" fill="{MUTED}"> млн ₽</tspan></text>
<text x="{x1}" y="366" text-anchor="end" class="m" font-size="15" fill="{MUTED}">если сокращать срок кредита</text>

<!-- легенда -->
<line x1="{x0}" y1="387" x2="{x0 + 26}" y2="387" stroke="{ACCENT}" stroke-width="3.5" stroke-linecap="round"/>
<text x="{x0 + 34}" y="392" class="m" font-size="14" font-weight="500" fill="#c3c0ba">срок</text>
<line x1="{x0 + 88}" y1="387" x2="{x0 + 114}" y2="387" stroke="#e8e5de" stroke-width="2.2" stroke-dasharray="6 4" stroke-linecap="round"/>
<text x="{x0 + 122}" y="392" class="m" font-size="14" font-weight="500" fill="#c3c0ba">платёж</text>
"""

    defs = f"""
<defs>
  <linearGradient id="kbg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#121212"/>
    <stop offset=".55" stop-color="#0b0b0b"/>
    <stop offset="1" stop-color="#080808"/>
  </linearGradient>
  <radialGradient id="kglow" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".16"/>
    <stop offset=".55" stop-color="{ACCENT}" stop-opacity=".05"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="kfill" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".24"/>
    <stop offset=".6" stop-color="{ACCENT}" stop-opacity=".07"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity=".01"/>
  </linearGradient>
</defs>"""

    font_css = build_font_css(body, dm_chars)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ktitle kdesc">
<title id="ktitle">Досрочное погашение кредита: срок или платёж</title>
<desc id="kdesc">Синяя линия остатка долга при сокращении срока приходит к нулю через 12 лет 5 месяцев, пунктир при уменьшении платежа тянется 20 лет. Экономия на процентах — 6,55 млн ₽.</desc>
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
