#!/usr/bin/env python3
"""Remake mock for the ZooNote example.

Reuses the animal thumbnails cropped from before.png (the public
screenshot in nomuman/zoonote) and redraws the layout applying the
non-designer-design process. Requires Pillow and a Japanese font;
set FONT_REGULAR / FONT_BOLD to override.
"""
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
REG = os.environ.get(
    "FONT_REGULAR", str(Path.home() / ".local/share/fonts/LINESeedJP-Regular.ttf")
)
BOLD = os.environ.get(
    "FONT_BOLD", str(Path.home() / ".local/share/fonts/LINESeedJP-Bold.ttf")
)
W, H = 1350, 941
INK, SUB, GREEN, PAPER, LINE = "#17352B", "#5C6B64", "#14532D", "#FAF7EF", "#DDD8C8"


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


def text(d, xy, s, size, fill=INK, bold=False, anchor="la"):
    d.text(xy, s, font=font(size, bold), fill=fill, anchor=anchor)


def thumb(src, cx, cy, r=56, size=104):
    crop = src.crop((cx - r, cy - r, cx + r, cy + r)).resize((size, size)).convert("RGBA")
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, size, size], fill=255)
    crop.putalpha(mask)
    return crop


def main():
    src = Image.open(HERE / "before.png").convert("RGB")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # header: unambiguous date + progress as the one-line status
    text(d, (64, 44), "動物の記録", 40, bold=True)
    text(d, (64, 104), "2026年4月12日（日）・見た 1 / 6", 26, SUB)
    d.rounded_rectangle([1020, 48, 1286, 112], 32, fill=GREEN)
    text(d, (1153, 80), "＋ 動物を追加", 26, "white", bold=True, anchor="mm")
    d.line([(64, 152), (1286, 152)], fill=LINE, width=2)

    animals = [
        ("レッサーパンダ", "アジアの森", "10:28に見た", True, (170, 375)),
        ("アミメキリン", "サバンナ", "見た", False, (170, 505)),
        ("フンボルトペンギン", "ペンギンの海", "見た", False, (170, 635)),
        ("ボルネオオランウータン", "熱帯雨林", "見た", False, (170, 765)),
    ]
    y = 196
    for name, area, status, seen, (cx, cy) in animals:
        if seen:
            d.rounded_rectangle([48, y - 16, 812, y + 128], 20, fill="#EFF3E4")
        th = thumb(src, cx, cy)
        img.paste(th, (64, y), th)
        text(d, (196, y + 8), name, 32, bold=True)
        text(d, (196, y + 56), area, 24, SUB)
        if seen:
            d.rounded_rectangle([612, y + 18, 788, y + 82], 32, fill=GREEN)
            text(d, (700, y + 50), status, 24, "white", bold=True, anchor="mm")
        else:
            d.rounded_rectangle([648, y + 18, 788, y + 82], 32, outline=GREEN, width=2)
            text(d, (718, y + 50), status, 24, GREEN, bold=True, anchor="mm")
        y += 160
        if name != animals[-1][0]:
            d.line([(64, y - 24), (788, y - 24)], fill=LINE, width=2)

    # memo panel: target animal stated once, save is the only primary
    d.rounded_rectangle([852, 196, 1286, 836], 24, fill="#F3EDD8")
    text(d, (892, 232), "観察メモ", 34, bold=True)
    text(d, (892, 288), "レッサーパンダ（アジアの森）", 26, bold=True)
    text(d, (892, 330), "木の上では、しっぽを", 25, SUB)
    text(d, (892, 366), "どこに置いている？", 25, SUB)
    d.rounded_rectangle([892, 412, 1246, 584], 16, fill="white", outline=GREEN, width=3)
    text(d, (920, 440), "しっぽを枕に、", 28)
    text(d, (920, 488), "木の上でひと休み。", 28)
    d.rounded_rectangle([892, 616, 1246, 692], 16, fill=GREEN)
    text(d, (1069, 654), "メモを残す", 28, "white", bold=True, anchor="mm")
    text(d, (892, 724), "この端末のブラウザにだけ保存されます", 21, SUB)
    text(d, (1246, 776), "下書きを破棄", 22, SUB, anchor="ra")

    img.save(HERE / "after.png")
    print("wrote after.png")


if __name__ == "__main__":
    main()
