#!/usr/bin/env python3
"""Собирает обложку, карточку и иллюстрацию статьи об аннуитетном и дифференцированном платеже.

Запуск:
    python tools/make-annuitet-platezh-art.py

Оформление — серия «Blue Plate»: тёмный градиент, синие акценты #2589FF,
крупные подписи, светлый текст, встроенные сабсеты Manrope и DM Mono.
Все числа на графике считаются по формулам и сверяются с контрольными значениями.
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

PRINCIPAL = 5_000_000
RATE = 18
MONTHS = 240
MAX_PAYMENT = 100_000


# --------------------------------------------------------------------------
# Финансовая модель
# --------------------------------------------------------------------------

def annuity_payment(principal, annual_rate, months):
    monthly_rate = annual_rate / 1200
    if monthly_rate == 0:
        return principal / months
    return principal * monthly_rate / (1 - (1 + monthly_rate) ** -months)


def simulate_differentiated(principal, annual_rate, months, extra_at=None):
    """Дифференцированный график: тело долга равными долями, проценты на остаток."""
    monthly_rate = annual_rate / 1200
    body_part = principal / months
    balance = principal
    interest_total = 0.0
    payments = []
    balances = [balance]
    extra_month, extra_amount = extra_at if extra_at else (None, 0)
    for month in range(1, months + 1):
        if balance <= 0.005:
            break
        interest = balance * monthly_rate
        principal_part = min(body_part, balance)
        if extra_at and month == extra_month:
            principal_part = min(balance, principal_part + extra_amount)
        payments.append(principal_part + interest)
        balance = max(0.0, balance - principal_part)
        interest_total += interest
        balances.append(balance)
    return {
        "first": payments[0],
        "last": payments[-1],
        "interest": interest_total,
        "months": len(payments),
        "payments": payments,
        "balances": balances,
        "body_part": body_part,
    }


def monthly_differentiated_payment(month):
    """Платёж за месяц month (1..MONTHS) без досрочных погашений."""
    body = PRINCIPAL / MONTHS
    balance = PRINCIPAL - (month - 1) * body
    return body + balance * RATE / 1200


def thousands(value):
    return f"{round(value):,}".replace(",", " ")


def mln(value):
    return base.num(value / 1_000_000, 2).replace(".", ",")


# --------------------------------------------------------------------------
# Обложка 1600×900
# --------------------------------------------------------------------------

def build_cover(dm_chars, figures):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")

    x0, x1 = 800, 1504
    y_top, y_bot = 428, 760

    def px(month):
        return x0 + (x1 - x0) * (month - 1) / (MONTHS - 1)

    def py(value):
        return y_bot - (y_bot - y_top) * value / MAX_PAYMENT

    diff_points = [(px(m), py(monthly_differentiated_payment(m))) for m in range(1, MONTHS + 1)]
    diff_path = "M" + " L".join(f"{base.num(x, 1)},{base.num(y, 1)}" for x, y in diff_points)
    diff_area = f"{diff_path} L{x1},{y_bot} L{x0},{y_bot} Z"
    ann_y = py(figures["ann_payment"])
    diff_start_y = py(figures["diff_first"])
    diff_end_y = py(figures["diff_last"])

    grid = []
    for month in (60, 120, 180):
        x = base.num(px(month), 1)
        grid.append(f'  <line x1="{x}" y1="{y_top}" x2="{x}" y2="{y_bot}"/>')
    grid_h = [f'  <line x1="{x0}" y1="{base.num(y_top + (y_bot - y_top) / 2, 1)}" x2="{x1}" y2="{base.num(y_top + (y_bot - y_top) / 2, 1)}"/>']

    body = f"""
<rect width="{W}" height="{H}" fill="url(#cbg)"/>
<ellipse cx="1180" cy="640" rx="520" ry="350" fill="url(#cglow)"/>

<rect x="90" y="64" width="300" height="48" rx="24" fill="{ACCENT}"/>
<text x="240" y="96" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">КРЕДИТЫ · РАЗБОР</text>
<text x="1504" y="98" text-anchor="end" class="dm" font-size="20" fill="{DIM}">kuzyainvest.ru</text>

<text x="90" y="262" class="serif" font-size="128" letter-spacing="-3.5" fill="{ACCENT}">Аннуитет</text>
<text x="98" y="310" class="m" font-size="32" font-weight="600" fill="{WHITE}">или</text>
<text x="90" y="398" class="serif" font-size="66" letter-spacing="-1.6" fill="{WHITE}">дифференцированный</text>
<text x="90" y="526" class="serif" font-size="126" letter-spacing="-3.5" fill="{WHITE}">платёж?</text>
<text x="96" y="582" class="m" font-size="28" font-weight="500" fill="{LIGHT}">Что выгоднее и как считать —</text>
<text x="96" y="622" class="m" font-size="28" font-weight="500" fill="{LIGHT}">на примере <tspan font-weight="800" fill="{WHITE}">{thousands(PRINCIPAL)} ₽</tspan> под 18% на 20 лет.</text>

<rect x="96" y="664" width="620" height="106" rx="18" fill="{ACCENT}"/>
<text x="124" y="700" class="m" font-size="20" font-weight="800" fill="{INK}" letter-spacing="1.3">ПЕРЕПЛАТА ПО ПРОЦЕНТАМ</text>
<text x="124" y="744" class="m" font-size="28" font-weight="800" fill="{INK}">{mln(figures["diff_interest"])} млн ₽ вместо {mln(figures["ann_interest"])} млн ₽</text>

<text x="1504" y="154" text-anchor="end" class="m" font-size="22" font-weight="800" letter-spacing="1.5" fill="{ACCENT}">ЭКОНОМИЯ ДИФФЕРЕНЦИРОВАННОГО</text>
<text x="1504" y="260" text-anchor="end" class="m" font-size="104" font-weight="800" letter-spacing="-3" fill="{WHITE}">{mln(figures["saving"])}<tspan font-size="44" font-weight="600" letter-spacing="0" fill="{LIGHT}"> млн ₽</tspan></text>
<text x="1504" y="304" text-anchor="end" class="m" font-size="28" font-weight="500" fill="{LIGHT}">на процентах за 20 лет</text>

<text x="{x0}" y="346" class="m" font-size="20" font-weight="700" letter-spacing=".4" fill="{LIGHT}">ПЛАТЁЖ В МЕСЯЦ, ₽</text>
<line x1="{x0}" y1="380" x2="{x0 + 42}" y2="380" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>
<text x="{x0 + 54}" y="388" class="m" font-size="21" font-weight="600" fill="{WHITE}">дифференцированный</text>
<line x1="1132" y1="380" x2="1174" y2="380" stroke="{WHITE}" stroke-width="3" stroke-dasharray="9 7" stroke-linecap="round"/>
<text x="1186" y="388" class="m" font-size="21" font-weight="600" fill="{WHITE}">аннуитет</text>

<g stroke="#1c2028" stroke-width="1">
{chr(10).join(grid)}
{chr(10).join(grid_h)}
</g>
<line x1="{x0}" y1="{y_bot}" x2="{x1}" y2="{y_bot}" stroke="#3b404b" stroke-width="1"/>
<g stroke="#4a505c" stroke-width="1">
  <line x1="{base.num(px(60), 1)}" y1="{y_bot}" x2="{base.num(px(60), 1)}" y2="{y_bot + 8}"/>
  <line x1="{base.num(px(120), 1)}" y1="{y_bot}" x2="{base.num(px(120), 1)}" y2="{y_bot + 8}"/>
  <line x1="{base.num(px(180), 1)}" y1="{y_bot}" x2="{base.num(px(180), 1)}" y2="{y_bot + 8}"/>
</g>
<g class="m" font-size="23" font-weight="500" fill="{LIGHT}">
  <text x="{x0}" y="800">0</text>
  <text x="{base.num(px(60), 1)}" y="800" text-anchor="middle"><tspan class="dm" font-weight="400">5</tspan> лет</text>
  <text x="{base.num(px(120), 1)}" y="800" text-anchor="middle"><tspan class="dm" font-weight="400">10</tspan> лет</text>
  <text x="{base.num(px(180), 1)}" y="800" text-anchor="middle"><tspan class="dm" font-weight="400">15</tspan> лет</text>
  <text x="{x1}" y="800" text-anchor="end"><tspan class="dm" font-weight="400">20</tspan> лет</text>
</g>

<path d="{diff_area}" fill="url(#cfill)"/>
<line x1="{x0}" y1="{base.num(ann_y, 1)}" x2="{x1}" y2="{base.num(ann_y, 1)}" stroke="#e8e5de" stroke-width="3" stroke-dasharray="10 8" stroke-linecap="round" opacity=".9"/>
<path d="{diff_path}" fill="none" stroke="{ACCENT}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" opacity=".16"/>
<path d="{diff_path}" fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>

<circle cx="{x0}" cy="{base.num(ann_y, 1)}" r="4.5" fill="#e8e5de" stroke="#0a0d14" stroke-width="2"/>
<circle cx="{x1}" cy="{base.num(ann_y, 1)}" r="4.5" fill="#e8e5de" stroke="#0a0d14" stroke-width="2"/>
<circle cx="{x0}" cy="{base.num(diff_start_y, 1)}" r="7.5" fill="{ACCENT}" stroke="#0a0d14" stroke-width="3"/>
<circle cx="{x1}" cy="{base.num(diff_end_y, 1)}" r="15" fill="none" stroke="{ACCENT}" stroke-width="1.5" opacity=".45"/>
<circle cx="{x1}" cy="{base.num(diff_end_y, 1)}" r="7" fill="{ACCENT}" stroke="#0a0d14" stroke-width="2.5"/>

<text x="{x0 + 18}" y="474" class="m" font-size="21" font-weight="800" fill="{WHITE}">{thousands(figures["diff_first"])} ₽</text>
<text x="{x1}" y="490" text-anchor="end" class="m" font-size="21" font-weight="600" fill="{WHITE}">{thousands(figures["ann_payment"])} ₽ каждый месяц</text>
<text x="{x1}" y="726" text-anchor="end" class="m" font-size="19" font-weight="600" fill="{LIGHT}">последний: {thousands(figures["diff_last"])} ₽</text>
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
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".26"/>
    <stop offset=".65" stop-color="{ACCENT}" stop-opacity=".07"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity=".01"/>
  </linearGradient>
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ctitle cdesc">
<title id="ctitle">Аннуитетный или дифференцированный платёж: что выгоднее и как считать</title>
<desc id="cdesc">Обложка статьи. Кредит 5 000 000 ₽ под 18% годовых на 20 лет. Аннуитетный платёж — 77 166 ₽ каждый месяц, проценты — 13,52 млн ₽. Дифференцированный платёж снижается с 95 833 ₽ до 21 146 ₽, проценты — 9,04 млн ₽. Экономия на процентах — 4,48 млн ₽.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


# --------------------------------------------------------------------------
# Карточка для главной: композиция в безопасной зоне x 290–1310, y 215–690
# --------------------------------------------------------------------------

def build_card(dm_chars, figures):
    W, H = 1600, 900
    dm_chars.update("0123456789 .,₽·—kuzyainvest.ru")

    body = f"""
<rect width="{W}" height="{H}" fill="url(#kbg)"/>
<ellipse cx="1090" cy="590" rx="540" ry="360" fill="url(#kglow)"/>

<rect x="298" y="222" width="330" height="48" rx="24" fill="{ACCENT}"/>
<text x="463" y="254" text-anchor="middle" class="m" font-size="21" font-weight="800" fill="{INK}" letter-spacing="1.4">КРЕДИТЫ · РАЗБОР</text>

<text x="296" y="388" class="serif" font-size="116" letter-spacing="-3" fill="{ACCENT}">Аннуитет</text>
<text x="296" y="456" class="serif" font-size="48" letter-spacing="-1.2" fill="{WHITE}">или дифференцированный</text>
<text x="296" y="548" class="serif" font-size="108" letter-spacing="-3" fill="{WHITE}">платёж?</text>
<text x="300" y="606" class="m" font-size="24" font-weight="500" fill="{LIGHT}">Первый платёж — {thousands(figures["diff_first"])} ₽,</text>
<text x="300" y="640" class="m" font-size="24" font-weight="500" fill="{LIGHT}">последний — {thousands(figures["diff_last"])} ₽</text>

<text x="1300" y="268" text-anchor="end" class="m" font-size="28" font-weight="800" letter-spacing="1.3" fill="{ACCENT}">ЭКОНОМИЯ НА ПРОЦЕНТАХ</text>
<text x="1300" y="356" text-anchor="end" class="m" font-size="86" font-weight="800" letter-spacing="-2.5" fill="{WHITE}">{mln(figures["saving"])}<tspan font-size="42" font-weight="600" letter-spacing="0" fill="{LIGHT}"> млн ₽</tspan></text>
<text x="1300" y="400" text-anchor="end" class="m" font-size="26" font-weight="500" fill="{LIGHT}">дифференцированный вместо</text>
<text x="1300" y="434" text-anchor="end" class="m" font-size="26" font-weight="500" fill="{LIGHT}">аннуитета за 20 лет</text>

<rect x="890" y="474" width="410" height="146" rx="18" fill="{ACCENT}"/>
<text x="1095" y="508" text-anchor="middle" class="m" font-size="19" font-weight="800" fill="{INK}" letter-spacing="1.2">ПЛАТЁЖ В МЕСЯЦ</text>
<text x="1095" y="550" text-anchor="middle" class="m" font-size="31" font-weight="800" fill="{INK}">{thousands(figures["diff_first"])} — {thousands(figures["diff_last"])} ₽</text>
<text x="1095" y="588" text-anchor="middle" class="m" font-size="23" font-weight="700" fill="{INK}">аннуитет — {thousands(figures["ann_payment"])} ₽</text>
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
<title id="ktitle">Аннуитетный или дифференцированный платёж — главное</title>
<desc id="kdesc">Дифференцированный платёж экономит 4,48 млн ₽ на процентах за 20 лет по сравнению с аннуитетом. Платёж по дифференцированной схеме снижается с 95 833 ₽ до 21 146 ₽, аннуитет — 77 166 ₽ каждый месяц.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


# --------------------------------------------------------------------------
# Иллюстрация 1200×640
# --------------------------------------------------------------------------

def build_figure(dm_chars, figures):
    W, H = 1200, 640
    dm_chars.update("0123456789 .,₽·—")

    x0, x1 = 110, 580
    y_top, y_bot = 246, 438

    def px(month):
        return x0 + (x1 - x0) * (month - 1) / (MONTHS - 1)

    def py(value):
        return y_bot - (y_bot - y_top) * value / MAX_PAYMENT

    diff_points = [(px(m), py(monthly_differentiated_payment(m))) for m in range(1, MONTHS + 1)]
    diff_path = "M" + " L".join(f"{base.num(x, 1)},{base.num(y, 1)}" for x, y in diff_points)
    diff_area = f"{diff_path} L{x1},{y_bot} L{x0},{y_bot} Z"
    ann_y = py(figures["ann_payment"])
    diff_start_y = py(figures["diff_first"])
    diff_end_y = py(figures["diff_last"])

    bar_max = 504
    bar_ann = bar_max
    bar_diff = bar_max * figures["diff_interest"] / figures["ann_interest"]
    bar_x = 640

    body = f"""
<rect width="{W}" height="{H}" fill="url(#fbg)"/>
<ellipse cx="760" cy="540" rx="420" ry="240" fill="url(#fglow)"/>

<rect x="56" y="36" width="10" height="10" fill="{ACCENT}"/>
<text x="76" y="48" class="m" font-size="21" font-weight="800" letter-spacing="1.2" fill="{ACCENT}">АННУИТЕТ VS ДИФФЕРЕНЦИРОВАННЫЙ · 5 МЛН ₽, 18%, 20 ЛЕТ</text>
<text x="54" y="112" class="serif" font-size="50" letter-spacing="-1" fill="{WHITE}">Один кредит — две схемы платежей</text>
<line x1="56" y1="134" x2="1144" y2="134" stroke="#2a2e37"/>

<!-- левая панель: платёж по месяцам -->
<text x="56" y="172" class="m" font-size="19" font-weight="700" letter-spacing=".5" fill="{LIGHT}">ПЛАТЁЖ В МЕСЯЦ, ₽</text>
<line x1="56" y1="198" x2="94" y2="198" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round"/>
<text x="104" y="205" class="m" font-size="19" font-weight="600" fill="{WHITE}">дифференцированный</text>
<line x1="336" y1="198" x2="374" y2="198" stroke="{WHITE}" stroke-width="3" stroke-dasharray="8 6" stroke-linecap="round"/>
<text x="386" y="205" class="m" font-size="19" font-weight="600" fill="{WHITE}">аннуитет</text>

<g stroke="#1d2129" stroke-width="1">
  <line x1="{x0}" y1="{y_top}" x2="{x1}" y2="{y_top}"/>
  <line x1="{x0}" y1="{base.num(y_top + (y_bot - y_top) / 2, 1)}" x2="{x1}" y2="{base.num(y_top + (y_bot - y_top) / 2, 1)}"/>
  <line x1="{base.num(px(60), 1)}" y1="{y_top}" x2="{base.num(px(60), 1)}" y2="{y_bot}"/>
  <line x1="{base.num(px(120), 1)}" y1="{y_top}" x2="{base.num(px(120), 1)}" y2="{y_bot}"/>
  <line x1="{base.num(px(180), 1)}" y1="{y_top}" x2="{base.num(px(180), 1)}" y2="{y_bot}"/>
</g>
<line x1="{x0}" y1="{y_bot}" x2="{x1}" y2="{y_bot}" stroke="#4a505c" stroke-width="1"/>
<g class="dm" font-size="18" font-weight="400" fill="{LIGHT}" text-anchor="end">
  <text x="100" y="{base.num(y_top + 6, 1)}">100</text>
  <text x="100" y="{base.num(y_top + (y_bot - y_top) / 2 + 6, 1)}">50</text>
  <text x="100" y="{y_bot}">0</text>
</g>
<g class="m" font-size="20" font-weight="500" fill="{LIGHT}">
  <text x="{x0}" y="470">0</text>
  <text x="{base.num(px(60), 1)}" y="470" text-anchor="middle"><tspan class="dm" font-weight="400">5</tspan> лет</text>
  <text x="{base.num(px(120), 1)}" y="470" text-anchor="middle"><tspan class="dm" font-weight="400">10</tspan> лет</text>
  <text x="{base.num(px(180), 1)}" y="470" text-anchor="middle"><tspan class="dm" font-weight="400">15</tspan> лет</text>
  <text x="{x1}" y="470" text-anchor="end"><tspan class="dm" font-weight="400">20</tspan> лет</text>
</g>

<path d="{diff_area}" fill="url(#ffill)"/>
<line x1="{x0}" y1="{base.num(ann_y, 1)}" x2="{x1}" y2="{base.num(ann_y, 1)}" stroke="{WHITE}" stroke-width="3" stroke-dasharray="9 7" stroke-linecap="round"/>
<path d="{diff_path}" fill="none" stroke="{ACCENT}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" opacity=".16"/>
<path d="{diff_path}" fill="none" stroke="{ACCENT}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>

<circle cx="{x0}" cy="{base.num(ann_y, 1)}" r="4" fill="{WHITE}" stroke="#0c1016" stroke-width="2"/>
<circle cx="{x1}" cy="{base.num(ann_y, 1)}" r="4" fill="{WHITE}" stroke="#0c1016" stroke-width="2"/>
<circle cx="{x0}" cy="{base.num(diff_start_y, 1)}" r="6.5" fill="{ACCENT}" stroke="#0c1016" stroke-width="2.5"/>
<circle cx="{x1}" cy="{base.num(diff_end_y, 1)}" r="13" fill="none" stroke="{ACCENT}" stroke-width="1.4" opacity=".5"/>
<circle cx="{x1}" cy="{base.num(diff_end_y, 1)}" r="6" fill="{ACCENT}" stroke="#0c1016" stroke-width="2.5"/>

<text x="{x0 + 12}" y="242" class="m" font-size="20" font-weight="800" fill="{WHITE}">{thousands(figures["diff_first"])} ₽</text>
<text x="{x1}" y="280" text-anchor="end" class="m" font-size="20" font-weight="700" fill="{WHITE}">{thousands(figures["ann_payment"])} ₽</text>
<text x="{x1 - 14}" y="424" text-anchor="end" class="m" font-size="20" font-weight="800" fill="{WHITE}">{thousands(figures["diff_last"])} ₽</text>

<!-- правая панель: переплата -->
<text x="{bar_x}" y="172" class="m" font-size="19" font-weight="700" letter-spacing=".5" fill="{LIGHT}">ПЕРЕПЛАТА ЗА 20 ЛЕТ, МЛН ₽</text>

<text x="{bar_x}" y="232" class="m" font-size="23" font-weight="700" fill="{WHITE}">Аннуитет</text>
<rect x="{bar_x}" y="244" width="{bar_ann}" height="48" rx="10" fill="#272c36" stroke="#3a4150"/>
<text x="{bar_x + bar_ann - 16}" y="276" text-anchor="end" class="m" font-size="25" font-weight="800" fill="{WHITE}">{mln(figures["ann_interest"])} млн ₽</text>

<text x="{bar_x}" y="336" class="m" font-size="23" font-weight="700" fill="{WHITE}">Дифференцированный</text>
<rect x="{bar_x}" y="348" width="{base.num(bar_diff, 1)}" height="48" rx="10" fill="{ACCENT}"/>
<text x="{base.num(bar_x + bar_diff - 16, 1)}" y="380" text-anchor="end" class="m" font-size="25" font-weight="800" fill="{INK}">{mln(figures["diff_interest"])} млн ₽</text>
<text x="{base.num(bar_x + bar_diff + 18, 1)}" y="358" class="m" font-size="17" font-weight="700" fill="{LIGHT}">экономия</text>
<text x="{base.num(bar_x + bar_diff + 18, 1)}" y="388" class="m" font-size="23" font-weight="800" fill="{ACCENT}">{mln(figures["saving"])} млн ₽</text>

<!-- вывод -->
<rect x="56" y="486" width="1088" height="114" rx="18" fill="{ACCENT}"/>
<text x="84" y="517" class="m" font-size="18" font-weight="800" letter-spacing="1.2" fill="{INK}">ВЫВОД</text>
<text x="84" y="550" class="m" font-size="25" font-weight="800" fill="{INK}">Дифференцированный платёж экономит {mln(figures["saving"])} млн ₽ на процентах,</text>
<text x="84" y="583" class="m" font-size="25" font-weight="800" fill="{INK}">но в начале срока платёж выше: {thousands(figures["diff_first"])} ₽ против {thousands(figures["ann_payment"])} ₽.</text>
<text x="56" y="626" class="m" font-size="16" font-weight="500" fill="{LIGHT}">Кредит 5 000 000 ₽ под 18% годовых на 20 лет. Без комиссий и страховок; ставка фиксированная. Расчёт информационный.</text>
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
    <stop offset="0" stop-color="{ACCENT}" stop-opacity=".24"/>
    <stop offset=".65" stop-color="{ACCENT}" stop-opacity=".06"/>
    <stop offset="1" stop-color="{ACCENT}" stop-opacity=".01"/>
  </linearGradient>
</defs>"""
    font_css = base.build_font_css(body, dm_chars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="title desc">
<title id="title">Аннуитетный и дифференцированный платёж: сравнение на примере</title>
<desc id="desc">Кредит 5 000 000 ₽ под 18% годовых на 20 лет. Слева платёж по месяцам: аннуитет — 77 166 ₽ весь срок, дифференцированный снижается с 95 833 ₽ до 21 146 ₽. Справа переплата: аннуитет — 13,52 млн ₽, дифференцированный — 9,04 млн ₽, экономия — 4,48 млн ₽.</desc>
<style>{font_css}
{base.BASE_CSS}</style>{defs}{body}
</svg>
"""


def main():
    ann = base.simulate(PRINCIPAL, RATE, MONTHS)
    dif = simulate_differentiated(PRINCIPAL, RATE, MONTHS)
    dif_extra = simulate_differentiated(PRINCIPAL, RATE, MONTHS, extra_at=(12, 500_000))

    # Контрольные цифры из статьи
    assert round(ann["payment"]) == 77_166, ann["payment"]
    assert round(ann["interest"]) == 13_519_738, ann["interest"]
    assert ann["months"] == 240, ann["months"]
    assert round(dif["first"]) == 95_833, dif["first"]
    assert round(dif["last"]) == 21_146, dif["last"]
    assert round(dif["interest"]) == 9_037_500, dif["interest"]
    assert dif["months"] == 240, dif["months"]
    saving = ann["interest"] - dif["interest"]
    assert round(saving) == 4_482_238, saving
    assert round(ann["interest"] / dif["interest"], 2) == 1.5
    # Досрочный взнос 500 000 ₽ через год при дифференцированном графике
    assert round(dif_extra["interest"]) == 7_413_750, dif_extra["interest"]
    assert dif_extra["months"] == 216, dif_extra["months"]

    figures = {
        "ann_payment": annuity_payment(PRINCIPAL, RATE, MONTHS),
        "ann_interest": ann["interest"],
        "diff_first": dif["first"],
        "diff_last": dif["last"],
        "diff_interest": dif["interest"],
        "saving": saving,
    }

    dm_chars = set()
    outputs = {
        "cover-annuitet-platezh.svg": build_cover(dm_chars, figures),
        "cover-annuitet-platezh-card.svg": build_card(dm_chars, figures),
        "fig-annuitet-platezh.svg": build_figure(dm_chars, figures),
    }
    for name, svg in outputs.items():
        path = os.path.join(ROOT, "assets", "img", name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(svg)
        print(f"{name}: {len(svg.encode('utf-8')) / 1024:.1f} KB -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
