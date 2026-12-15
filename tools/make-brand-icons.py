#!/usr/bin/env python3
"""Собирает иконки сайта Kuzyainvest: favicon.svg, favicon.ico, apple-touch-icon.png,
icon-192.png, icon-512.png.

Запуск:
    python tools/make-brand-icons.py

Иконка — синяя плитка Electric Blue с тёмной монограммой «АК» (Manrope 800).
Глифы для SVG переводятся в контуры, поэтому favicon.svg не зависит от шрифтов.
"""

from __future__ import annotations

import io
import os
import sys
import urllib.request

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.environ.get("KUZYA_FONT_CACHE", os.path.join(ROOT, ".font-cache"))
FONT_URL = "https://fonts.gstatic.com/s/manrope/v23/xn7gYHE41ni1AdIRggOxSuXd.woff2"
FONT_NAME = "manrope-cyr.woff2"

TILE = 64.0
GLYPH_HEIGHT = 25.0
TRACKING_UNITS = -40
COLOR_TOP = (62, 155, 255)
COLOR_BOTTOM = (20, 114, 236)
LETTER_COLOR = (7, 17, 30)


def ensure_font() -> str:
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, FONT_NAME)
    if not os.path.exists(path):
        print("Скачиваю Manrope…")
        urllib.request.urlretrieve(FONT_URL, path)
    return path


def load_font(weight: int = 800) -> TTFont:
    font = TTFont(ensure_font())
    instantiateVariableFont(font, {"wght": weight}, inplace=True)
    return font


def layout(font: TTFont):
    """Возвращает позиции глифов и габариты монограммы в единицах шрифта."""
    cmap = font.getBestCmap()
    glyph_set = font.getGlyphSet()
    upm = font["head"].unitsPerEm
    glyphs = []
    pen_x = 0
    for index, char in enumerate("АК"):
        name = cmap[ord(char)]
        if index:
            pen_x += TRACKING_UNITS
        bounds_pen = BoundsPen(glyph_set)
        glyph_set[name].draw(bounds_pen)
        x_min, y_min, x_max, y_max = bounds_pen.bounds
        glyphs.append({"name": name, "x": pen_x, "bounds": (x_min, y_min, x_max, y_max)})
        pen_x += font["hmtx"][name][0]
    left = min(g["x"] + g["bounds"][0] for g in glyphs)
    right = max(g["x"] + g["bounds"][2] for g in glyphs)
    top = max(g["bounds"][3] for g in glyphs)
    bottom = min(g["bounds"][1] for g in glyphs)
    return glyphs, (left, bottom, right, top), upm


def build_svg(font: TTFont, glyphs, box, upm: int) -> str:
    left, bottom, right, top = box
    scale = GLYPH_HEIGHT / (top - bottom)
    offset_x = (TILE - (right - left) * scale) / 2 - left * scale
    baseline = (TILE - (top - bottom) * scale) / 2 + top * scale
    glyph_set = font.getGlyphSet()
    paths = []
    for glyph in glyphs:
        pen = SVGPathPen(glyph_set, ntos=lambda value: f"{value:.2f}".rstrip("0").rstrip("."))
        transform_pen = TransformPen(
            pen,
            (scale, 0, 0, -scale, offset_x + glyph["x"] * scale, baseline),
        )
        glyph_set[glyph["name"]].draw(transform_pen)
        paths.append(pen.getCommands())
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-labelledby="t d">
<title id="t">Kuzyainvest</title>
<desc id="d">Синяя иконка с монограммой АК</desc>
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3E9BFF"/><stop offset="1" stop-color="#1472EC"/></linearGradient></defs>
<rect width="64" height="64" rx="15" fill="url(#g)"/>
<path fill="#07111E" d="{paths[0]}"/>
<path fill="#07111E" d="{paths[1]}"/>
</svg>
"""


def gradient_image(size: int) -> Image.Image:
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    t = np.clip((xx + yy) / (2 * (size - 1)), 0, 1)
    top = np.array(COLOR_TOP, dtype=np.float32)
    bottom = np.array(COLOR_BOTTOM, dtype=np.float32)
    rgb = top[None, None, :] * (1 - t[..., None]) + bottom[None, None, :] * t[..., None]
    return Image.fromarray(np.round(rgb).astype(np.uint8), "RGB")


def rounded_mask(size: int, radius_ratio: float) -> Image.Image:
    scale = 4
    mask = Image.new("L", (size * scale, size * scale), 0)
    draw = ImageDraw.Draw(mask)
    radius = int(round(size * radius_ratio * scale))
    draw.rounded_rectangle((0, 0, size * scale - 1, size * scale - 1), radius=radius, fill=255)
    return mask.resize((size, size), Image.LANCZOS)


def render_master(font: TTFont, glyphs, box, upm: int, size: int = 1024) -> Image.Image:
    left, bottom, right, top = box
    scale = GLYPH_HEIGHT / (top - bottom)
    offset_x = (TILE - (right - left) * scale) / 2 - left * scale
    baseline = (TILE - (top - bottom) * scale) / 2 + top * scale
    factor = size / TILE

    ttf_path = os.path.join(CACHE, "manrope-800.ttf")
    if not os.path.exists(ttf_path):
        static_font = load_font(800)
        static_font.flavor = None
        static_font.save(ttf_path)

    pixel_size = int(round(upm * scale * factor))
    pil_font = ImageFont.truetype(ttf_path, pixel_size)

    image = gradient_image(size).convert("RGBA")
    draw = ImageDraw.Draw(image)
    for glyph in glyphs:
        x = (offset_x + glyph["x"] * scale) * factor
        y = baseline * factor
        draw.text((x, y), chr_from_glyph(font, glyph["name"]), font=pil_font, fill=LETTER_COLOR + (255,), anchor="ls")
    return image


def chr_from_glyph(font: TTFont, name: str) -> str:
    for char in "АК":
        if font.getBestCmap().get(ord(char)) == name:
            return char
    raise KeyError(name)


def main() -> int:
    font = load_font(800)
    glyphs, box, upm = layout(font)

    svg = build_svg(font, glyphs, box, upm)
    svg_path = os.path.join(ROOT, "favicon.svg")
    with open(svg_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(svg)

    master = render_master(font, glyphs, box, upm, 1024)

    # apple-touch-icon и PNG для manifest — на всю площадь, без скругления (маску применяет система)
    square = master.convert("RGB")
    square.resize((512, 512), Image.LANCZOS).save(os.path.join(ROOT, "icon-512.png"), optimize=True)
    square.resize((192, 192), Image.LANCZOS).save(os.path.join(ROOT, "icon-192.png"), optimize=True)
    square.resize((180, 180), Image.LANCZOS).save(os.path.join(ROOT, "apple-touch-icon.png"), optimize=True)

    # favicon.ico — со скруглёнными углами и прозрачностью
    rounded = master.copy()
    rounded.putalpha(rounded_mask(1024, 15 / 64))
    ico_source = rounded.resize((256, 256), Image.LANCZOS)
    ico_source.save(
        os.path.join(ROOT, "favicon.ico"),
        format="ICO",
        sizes=[(16, 16), (32, 32), (48, 48)],
    )

    manifest = """{
  "name": "Kuzyainvest",
  "short_name": "Kuzyainvest",
  "description": "Финансовое медиа Арсения Кузнецова: статьи, разборы и калькуляторы.",
  "start_url": "./",
  "scope": "./",
  "display": "standalone",
  "background_color": "#0a0a0a",
  "theme_color": "#0a0a0a",
  "icons": [
    { "src": "icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "icon-512.png", "sizes": "512x512", "type": "image/png" }
  ]
}
"""
    with open(os.path.join(ROOT, "site.webmanifest"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(manifest)

    print(f"favicon.svg: {len(svg.encode('utf-8')) / 1024:.1f} KB")
    for name in ("favicon.ico", "apple-touch-icon.png", "icon-192.png", "icon-512.png", "site.webmanifest"):
        print(f"{name}: {os.path.getsize(os.path.join(ROOT, name)) / 1024:.1f} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
