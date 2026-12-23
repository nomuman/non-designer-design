#!/usr/bin/env python3
"""Generate the fictional before/after slide images for this example.

All numbers and names are fictional. Requires Pillow and a Japanese
font; set FONT_REGULAR / FONT_BOLD env vars to override the defaults.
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
W, H = 1280, 720


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


def text(d, xy, s, size, fill, bold=False, anchor="la"):
    d.text(xy, s, font=font(size, bold), fill=fill, anchor=anchor)


def before():
    img = Image.new("RGB", (W, H), "#FFF8E7")
    d = ImageDraw.Draw(img)
    # gradient-ish header band + topic-only title
    for i in range(96):
        d.line([(0, i), (W, i)], fill=(27 + i // 3, 79, 156 - i // 4))
    text(d, (48, 26), "11月 売上報告について", 40, "white", bold=True)
    text(d, (1010, 34), "SALES REPORT", 20, "#FFD54F", bold=True)
    # three loud cards, misaligned
    cards = [
        (40, 130, 400, 270, "#FFE0B2", "#E65100", "売上", "1,240万円", "前年比 +18%"),
        (452, 142, 812, 282, "#C8E6C9", "#2E7D32", "注文件数", "3,842件", "前年比 +9%"),
        (864, 126, 1240, 266, "#BBDEFB", "#1565C0", "平均単価", "3,700円", "前年比 +8%"),
    ]
    for x0, y0, x1, y1, bg, fg, label, value, sub in cards:
        d.rounded_rectangle([x0, y0, x1, y1], 18, fill=bg, outline=fg, width=4)
        text(d, (x0 + 28, y0 + 20), label, 26, fg, bold=True)
        text(d, (x0 + 28, y0 + 52), value, 44, "#212121", bold=True)
        text(d, (x0 + 28, y0 + 104), sub, 23, "#D32F2F", bold=True)
    # chart with heavy grid, 3D-ish shadows, every bar a different colour
    text(d, (64, 316), "月別売上（万円）", 26, "#424242", bold=True)
    months = ["8月", "9月", "10月", "11月"]
    values = [980, 1050, 1180, 1240]
    colours = ["#FF7043", "#AB47BC", "#26A69A", "#EF5350"]
    base, top = 640, 380
    for gy in range(top, base + 1, 52):
        d.line([(90, gy), (760, gy)], fill="#9E9E9E", width=3)
    for i, (m, v, c) in enumerate(zip(months, values, colours)):
        x = 140 + i * 160
        h = int((v - 700) / 800 * (base - top))
        d.rectangle([x + 10, base - h + 10, x + 100, base + 10], fill="#BDBDBD")
        d.rectangle([x, base - h, x + 90, base], fill=c, outline="#616161", width=2)
        text(d, (x + 45, base - h - 36), f"{v:,}", 24, "#212121", bold=True, anchor="ma")
        text(d, (x + 45, base + 12), m, 24, "#424242", anchor="ma")
    # wall of bullets, everything bold somewhere
    bullets = [
        "・広告経由の売上が伸びています",
        "・キャンペーンの効果が出ています",
        "・来月も継続する予定です",
        "・予算の相談をさせてください",
    ]
    for i, b in enumerate(bullets):
        text(d, (820, 360 + i * 58), b, 27, "#212121", bold=(i % 2 == 0))
    d.rectangle([0, H - 34, W, H], fill="#EEEEEE")
    text(d, (16, H - 28), "※数値は税込。詳細は別紙参照。社外秘", 16, "#9E9E9E")
    img.save(HERE / "before.png")


def after():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    ink, sub, accent, grey = "#1A1A1A", "#5A5A5A", "#1B4F9C", "#C9CDD2"
    # conclusion headline + next action
    text(d, (80, 64), "売上は前年比 +18%。広告費の増額を提案します", 42, ink, bold=True)
    text(d, (80, 132), "11月売上は1,420万円（税込）で、伸びの主因は広告経由の注文です。", 26, sub)
    # hero number, one accent
    text(d, (80, 220), "+18%", 110, accent, bold=True)
    text(d, (84, 356), "前年同月比", 24, sub)
    text(d, (80, 420), "注文件数 3,842件（+9%）", 28, ink)
    text(d, (80, 468), "平均単価 3,700円（+8%）", 28, ink)
    # chart: grey bars, accent only on the conclusion month, direct labels
    months = ["8月", "9月", "10月", "11月"]
    values = [980, 1050, 1180, 1420]
    base, top = 600, 260
    text(d, (560, 212), "月別売上（万円）", 24, sub)
    d.line([(560, base), (1200, base)], fill="#8A8A8A", width=2)
    for i, (m, v) in enumerate(zip(months, values)):
        x = 600 + i * 155
        h = int(v / 1600 * (base - top))
        colour = accent if m == "11月" else grey
        d.rectangle([x, base - h, x + 88, base], fill=colour)
        text(d, (x + 44, base - h - 40), f"{v:,}", 26, ink, bold=(m == "11月"), anchor="ma")
        text(d, (x + 44, base + 14), m, 24, sub, anchor="ma")
    # decision line + source
    d.line([(80, 640), (1200, 640)], fill="#E3E3E3", width=2)
    text(d, (80, 656), "決めてほしいこと：来月の広告費を20万円増やすか", 26, ink, bold=True)
    text(d, (1200, 656), "出典：売上表（架空）", 20, sub, anchor="ra")
    img.save(HERE / "after.png")


if __name__ == "__main__":
    before()
    after()
    print("wrote before.png / after.png")
