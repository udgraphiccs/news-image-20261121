#!/usr/bin/env python3
"""Draw the 21 November 2026 world-news image (1024x1024 PNG).

Original artwork for the news-image-20261121 competition, drawn with PIL.
Every story was first reported in the morning editions of Saturday
21 November 2026 (Dawn, The Hindu, Reuters, NHK):
  1. Russia's overnight missile/drone assault on Kyiv; missiles land in Poland
  2. Trump, Xi and Putin meet at the APEC summit in Shenzhen
  3. Houthi missiles fired at Riyadh; Saudi coalition strikes Hodeidah
  4. Young protesters rally across Europe over prices and arms spending
  5. Fresh arson attacks in Bangladesh amid political unrest
  6. EU pays Ukraine its largest-ever reforms tranche, near EUR 8bn
  7. Pentagon puts the cost of the US war with Iran above $48bn
Run: python3 gen_image.py  ->  writes entry.png beside this file.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)


INK = (20, 26, 40)
PAPER = (252, 248, 238)
NAVY = (18, 46, 96)
GOLD = (198, 148, 32)
RED = (176, 32, 32)
TEAL = (12, 108, 108)
SKY = (66, 128, 178)
GREEN = (44, 122, 48)
ORANGE = (210, 102, 22)
PURPLE = (92, 58, 138)
GREY = (110, 116, 128)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, lines, fnt, color, gap=4):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=color)
        y += fnt.size + gap
    return y


def panel(x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10,
                        fill=(255, 255, 255), outline=accent, width=3)
    d.rectangle([x, y, x + w, y + 8], fill=accent)


# ---------- masthead ----------
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((32, 22), "THE WORLD IN ONE DAY", font=font(58), fill=(255, 255, 255))
d.text((32, 96), "SATURDAY 21 NOVEMBER 2026", font=font(34), fill=GOLD)
d.ellipse([W - 118, 34, W - 34, 118], outline=GOLD, width=4)
d.text((W - 96, 46), "21", font=font(36), fill=(255, 255, 255))
d.text((W - 100, 88), "NOV", font=font(15), fill=GOLD)
d.rectangle([0, 148, W, 154], fill=GOLD)

# ---------- lead story: Kyiv under fire ----------
LX, LY, LW, LH = 24, 168, 976, 268
panel(LX, LY, LW, LH, RED)
d.text((44, 184), "KYIV UNDER FIRE", font=font(40), fill=RED)
lead_lines = wrap(d, "Russia fires 110+ missiles and 400 drones overnight. "
                  "Three Kyiv bridges are hit, at least eight people are "
                  "killed and power fails across ten regions.", font(22, False), 560)
text_block(44, 236, lead_lines, font(22, False), INK, gap=2)
red_lines = wrap(d, "Russian missiles also land in Poland \u2014 NATO calls it a grave violation.",
                 font(21), 560)
text_block(44, 388, red_lines, font(21), RED, gap=2)

# illustration: night skyline, bridges, missile trails (right side)
IX, IY = 660, 180
d.rectangle([IX, IY, IX + 316, IY + 244], fill=(16, 22, 44))
# stars
for sx, sy in [(680, 200), (730, 215), (800, 195), (880, 210), (940, 200), (760, 240)]:
    d.ellipse([sx, sy, sx + 4, sy + 4], fill=(255, 255, 255))
# buildings
for bx, bw, bh in [(672, 46, 120), (724, 60, 160), (790, 40, 100), (836, 70, 180), (912, 52, 130)]:
    d.rectangle([bx, IY + 244 - bh, bx + bw, IY + 244], fill=(40, 52, 84))
    for wy in range(IY + 244 - bh + 12, IY + 232, 26):
        for wx in range(bx + 8, bx + bw - 8, 18):
            d.rectangle([wx, wy, wx + 8, wy + 10], fill=GOLD)
# bridge arc + river
d.arc([700, 340, 940, 470], start=200, end=340, fill=(150, 160, 190), width=6)
d.rectangle([672, 400, 964, 424], fill=SKY)
# missile trails and bursts
d.line([(700, 200), (820, 300)], fill=ORANGE, width=4)
d.line([(940, 190), (860, 290)], fill=ORANGE, width=4)
for cx, cy, r in [(820, 300, 16), (860, 290, 12)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ORANGE)
    d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=(255, 220, 120))

# ---------- six story panels ----------
COLS = [24, 348, 672]
ROWS = [452, 724]
PW, PH = 304, 256
ILL_H = 104


def story(col, row, accent, headline, body, draw_art):
    x = COLS[col]
    y = ROWS[row]
    panel(x, y, PW, PH, accent)
    draw_art(x + 12, y + 14, PW - 24, ILL_H)
    ty = y + 14 + ILL_H + 8
    d.text((x + 14, ty), headline, font=font(19), fill=accent)
    lines = wrap(d, body, font(16, False), PW - 28)
    text_block(x + 14, ty + 30, lines[:3], font(16, False), INK, gap=1)


def art_flags(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 246))
    # US flag
    d.rectangle([x + 8, y + 14, x + 76, y + 70], fill=(178, 34, 52))
    for i in range(7):
        d.rectangle([x + 8, y + 14 + i * 8, x + 76, y + 18 + i * 8], fill=(255, 255, 255))
    d.rectangle([x + 8, y + 14, x + 34, y + 42], fill=NAVY)
    # China flag
    d.rectangle([x + 100, y + 14, x + 168, y + 70], fill=(222, 41, 16))
    d.ellipse([x + 106, y + 20, x + 118, y + 32], fill=(255, 222, 0))
    # Russia flag
    d.rectangle([x + 192, y + 14, x + 260, y + 70], fill=(255, 255, 255))
    d.rectangle([x + 192, y + 32, x + 260, y + 51], fill=(0, 57, 166))
    d.rectangle([x + 192, y + 51, x + 260, y + 70], fill=(213, 0, 0))
    d.line([(x + 8, y + 88), (x + w - 8, y + 88)], fill=(120, 90, 60), width=8)


def art_riyadh(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 52))
    for sx, sy in [(x + 20, y + 12), (x + 90, y + 20), (x + 200, y + 10), (x + 250, y + 26)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.rectangle([x + 30, y + 44, x + 70, y + h], fill=(52, 64, 100))
    d.rectangle([x + 120, y + 20, x + 140, y + h], fill=(52, 64, 100))
    d.polygon([(x + 120, y + 20), (x + 140, y + 20), (x + 130, y + 4)], fill=GOLD)
    d.rectangle([x + 180, y + 56, x + 230, y + h], fill=(52, 64, 100))
    d.arc([x + 150, y + 6, x + 250, y + 70], start=300, end=60, fill=ORANGE, width=5)
    d.ellipse([x + 228, y + 8, x + 244, y + 24], fill=ORANGE)


def art_protest(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 244, 238))
    for px, pc in [(x + 30, TEAL), (x + 80, RED), (x + 130, NAVY), (x + 180, ORANGE), (x + 230, PURPLE)]:
        d.ellipse([px, y + 46, px + 26, y + 72], fill=pc)
        d.rectangle([px - 4, y + 74, px + 30, y + h], fill=pc)
    d.rectangle([x + 14, y + 6, x + 104, y + 34], fill=(255, 255, 255), outline=INK, width=2)
    d.text((x + 20, y + 11), "FAIR PAY", font=font(14), fill=INK)
    d.rectangle([x + 150, y + 6, x + 272, y + 34], fill=(255, 255, 255), outline=INK, width=2)
    d.text((x + 156, y + 12), "NO MORE ARMS", font=font(13), fill=INK)


def art_fire(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 32, 32))
    d.rectangle([x + 40, y + 46, x + 120, y + h], fill=(90, 70, 60))
    d.rectangle([x + 150, y + 60, x + 230, y + h], fill=(90, 70, 60))
    for fx, fy, fr in [(x + 70, y + 30, 26), (x + 110, y + 18, 20), (x + 190, y + 40, 22)]:
        d.polygon([(fx, fy - fr), (fx - fr, fy + fr // 2), (fx + fr, fy + fr // 2)], fill=ORANGE)
        d.polygon([(fx, fy - fr // 2), (fx - fr // 2, fy + fr // 2), (fx + fr // 2, fy + fr // 2)], fill=(255, 210, 60))


def art_eu(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx, cy = x + w // 2 - 60, y + h // 2
    for k in range(12):
        import math
        a = 2 * math.pi * k / 12 - math.pi / 2
        sx, sy = cx + 52 * math.cos(a), cy + 38 * math.sin(a)
        d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=GOLD)
    d.ellipse([cx + 96, cy - 30, cx + 176, cy + 50], fill=GOLD, outline=(160, 110, 10), width=3)
    euro = "\u20ac"
    ef = font(44)
    d.text((cx + 136 - d.textlength(euro, font=ef) / 2, cy - 16), euro, font=ef, fill=NAVY)


def art_tanker(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(176, 216, 232))
    d.rectangle([x, y + 66, x + w, y + h], fill=(36, 90, 140))
    d.rectangle([x + 30, y + 44, x + 220, y + 76], fill=(120, 30, 30))
    d.rectangle([x + 180, y + 22, x + 220, y + 44], fill=(200, 200, 200))
    d.rectangle([x + 196, y + 8, x + 202, y + 22], fill=(60, 60, 60))
    d.text((x + 60, y + 50), "$48bn", font=font(24), fill=(255, 255, 255))


story(0, 0, NAVY, "SHENZHEN SUMMIT",
      "Trump, Xi and Putin meet at the APEC summit. Their joint peace pledge is called \u201chollow\u201d.",
      art_flags)
story(1, 0, ORANGE, "MISSILES OVER RIYADH",
      "Houthis fire on Saudi Arabia\u2019s capital; the Saudi coalition strikes Hodeidah in reply.",
      art_riyadh)
story(2, 0, TEAL, "EUROPE PROTESTS",
      "Young protesters rally across Europe against rising prices and arms spending.",
      art_protest)
story(0, 1, RED, "BANGLADESH ARSON",
      "Fresh arson attacks rock Bangladesh amid political unrest before Hasina\u2019s return.",
      art_fire)
story(1, 1, NAVY, "\u20ac8BN FOR UKRAINE",
      "The EU pays Kyiv its largest-ever reforms tranche, plus \u20ac1bn more for weapons.",
      art_eu)
story(2, 1, PURPLE, "THE $48BN WAR BILL",
      "The Pentagon puts the cost of the US war with Iran above $48 billion.",
      art_tanker)

# ---------- footer ----------
d.rectangle([24, 992, 1000, 994], fill=GOLD)
d.text((24, 998), "Reported 21 November 2026  \u2022  Sources: Dawn, The Hindu, Reuters, NHK",
       font=font(15, False), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png")
