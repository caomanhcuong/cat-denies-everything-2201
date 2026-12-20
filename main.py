#!/usr/bin/env python3
"""The Cat Denies Everything: paw still on the mug.

A press-conference denial scene drawn with PIL: a smug orange cat sits
upright at a table, one paw still resting on the knocked-over coffee
mug, a coffee spill and paw-print trail leading straight to it, and a
mouse witness holding an EXHIBIT A sign.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor, downscaled at the end for smooth edges
W = H = 1024 * S
random.seed(7)

FONT_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]


def font(size):
    for p in FONT_PATHS:
        if os.path.exists(p):
            return ImageFont.truetype(p, size * S)
    return ImageFont.load_default()


img = Image.new("RGB", (W, H), (38, 44, 78))
d = ImageDraw.Draw(img, "RGBA")


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(y0, y1, top, bottom, x0=0, x1=None):
    x1 = W if x1 is None else x1
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        d.line([(x0, y), (x1, y)], fill=lerp(top, bottom, t))


def ellipse(cx, cy, rx, ry, **kw):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **kw)


def shadow(cx, cy, rx, ry, alpha=90):
    ellipse(cx, cy, rx, ry, fill=(10, 8, 20, alpha))


def text_center(cx, cy, s, fnt, fill, stroke=0, stroke_fill=(20, 16, 30)):
    d.text((cx, cy), s, font=fnt, fill=fill, anchor="mm",
           stroke_width=stroke * S, stroke_fill=stroke_fill)


# ---------- backdrop: press wall with repeating paw logos ----------
vgrad(0, H, (52, 62, 112), (26, 30, 58))
for row in range(6):
    for col in range(6):
        cx = (90 + col * 175 + (60 if row % 2 else 0)) * S
        cy = (120 + row * 150) * S
        ellipse(cx, cy, 20 * S, 16 * S, fill=(255, 255, 255, 26))
        for dx, dy in [(-26, -20), (-9, -30), (9, -30), (26, -20)]:
            ellipse(cx + dx * S, cy + dy * S, 8 * S, 10 * S,
                    fill=(255, 255, 255, 26))
# spotlight from top-left (single light source)
for i in range(46, 0, -1):
    r = i * 26 * S
    d.ellipse([-r // 3, -r // 3, r, r], fill=(255, 240, 200, 3))

# ---------- banner ----------
d.rounded_rectangle([70 * S, 34 * S, 954 * S, 128 * S], 18 * S,
                    fill=(178, 34, 52), outline=(255, 220, 160), width=5 * S)
text_center(512 * S, 82 * S, "NO FURTHER QUESTIONS", font(58),
            (255, 244, 214), stroke=1)

# ---------- floor ----------
vgrad(880 * S, H, (74, 54, 66), (44, 32, 44), )
d.line([(0, 880 * S), (W, 880 * S)], fill=(20, 16, 28), width=4 * S)

# ---------- table ----------
shadow(512 * S, 892 * S, 470 * S, 30 * S, 110)
vgrad(700 * S, 884 * S, (96, 58, 40), (58, 34, 24), 60 * S, 964 * S)
d.rectangle([60 * S, 700 * S, 964 * S, 884 * S], outline=(30, 18, 12),
            width=4 * S)
vgrad(668 * S, 704 * S, (150, 96, 58), (112, 68, 40), 44 * S, 980 * S)
d.rectangle([44 * S, 668 * S, 980 * S, 704 * S], outline=(30, 18, 12),
            width=4 * S)
for gx in range(120, 960, 90):  # wood grain accents
    d.arc([gx * S, 716 * S, (gx + 70) * S, 748 * S], 10, 170,
          fill=(70, 42, 28, 160), width=3 * S)
# name plate
d.rounded_rectangle([330 * S, 776 * S, 694 * S, 848 * S], 10 * S,
                    fill=(240, 226, 190), outline=(90, 64, 30), width=4 * S)
text_center(512 * S, 800 * S, "MR. WHISKERS", font(40), (70, 44, 20))
text_center(512 * S, 832 * S, "definitely innocent", font(24), (140, 96, 52))

# ---------- cat body (seated upright, silhouette first) ----------
ORANGE = (238, 140, 52)
ORANGE_D = (196, 100, 34)
CREAM = (252, 226, 188)
INK = (34, 22, 18)
shadow(430 * S, 688 * S, 210 * S, 26 * S, 100)
# tail curling around, tip twitching up at the side
d.line([(300 * S, 650 * S), (196 * S, 640 * S), (150 * S, 560 * S),
        (168 * S, 470 * S)], fill=ORANGE, width=52 * S, joint="curve")
for tx, ty in [(196, 640), (158, 580), (160, 510)]:
    ellipse(tx * S, ty * S, 30 * S, 22 * S, fill=ORANGE_D)
ellipse(168 * S, 462 * S, 28 * S, 30 * S, fill=CREAM)
# torso: suit jacket over cream belly (dressed for the cameras)
ellipse(430 * S, 560 * S, 168 * S, 170 * S, fill=(44, 48, 72),
        outline=INK, width=5 * S)
d.polygon([(430 * S, 452 * S), (352 * S, 700 * S), (508 * S, 700 * S)],
          fill=(248, 246, 240))
d.polygon([(430 * S, 500 * S), (404 * S, 452 * S), (456 * S, 452 * S)],
          fill=(178, 34, 52))  # tie knot
d.polygon([(430 * S, 500 * S), (412 * S, 610 * S), (430 * S, 648 * S),
           (448 * S, 610 * S)], fill=(178, 34, 52))
for bx, by in [(352, 560), (508, 560), (346, 640), (514, 640)]:
    ellipse(bx * S, by * S, 9 * S, 9 * S, fill=(240, 200, 90))
# left arm raised in a "stop, please" gesture
d.line([(300 * S, 540 * S), (214 * S, 470 * S), (196 * S, 386 * S)],
       fill=(44, 48, 72), width=64 * S, joint="curve")
ellipse(196 * S, 372 * S, 40 * S, 44 * S, fill=ORANGE, outline=INK,
        width=4 * S)
for dx in (-24, -8, 8, 24):
    d.line([(196 + dx) * S, 344 * S, (196 + dx) * S, 322 * S],
           fill=ORANGE, width=13 * S)
    ellipse((196 + dx) * S, 338 * S, 8 * S, 11 * S, fill=(244, 160, 170))
ellipse(196 * S, 380 * S, 17 * S, 14 * S, fill=(244, 160, 170))

# ---------- cat head: smug, half-lidded, performing innocence ----------
HX, HY = 430 * S, 322 * S
# ears, one flattened sideways (the guilty tell)
d.polygon([(318 * S, 252 * S), (300 * S, 128 * S), (402 * S, 196 * S)],
          fill=ORANGE, outline=INK, width=5 * S)
d.polygon([(330 * S, 232 * S), (320 * S, 162 * S), (380 * S, 202 * S)],
          fill=(244, 160, 170))
d.polygon([(540 * S, 252 * S), (648 * S, 196 * S), (560 * S, 300 * S)],
          fill=ORANGE, outline=INK, width=5 * S)
d.polygon([(544 * S, 250 * S), (612 * S, 220 * S), (552 * S, 282 * S)],
          fill=(244, 160, 170))
ellipse(HX, HY, 152 * S, 134 * S, fill=ORANGE, outline=INK, width=5 * S)
# forehead + cheek stripes
for sx, ln in [(-52, 44), (-18, 56), (18, 56), (52, 44)]:
    d.line([(HX + sx * S, HY - 128 * S), (HX + sx * S, HY - (128 - ln) * S)],
           fill=ORANGE_D, width=13 * S)
for side in (-1, 1):
    for i, dy in enumerate((-6, 26, 58)):
        x0 = HX + side * 146 * S
        d.line([(x0, HY + dy * S), (x0 - side * (44 - i * 8) * S,
                HY + (dy + 10) * S)], fill=ORANGE_D, width=11 * S)
# cream muzzle
ellipse(HX, HY + 62 * S, 86 * S, 62 * S, fill=CREAM)
# half-lidded eyes looking away from the mug (to the left)
for side in (-1, 1):
    ex = HX + side * 62 * S
    ellipse(ex, HY - 18 * S, 34 * S, 30 * S, fill=(255, 252, 244),
            outline=INK, width=4 * S)
    ellipse(ex - 16 * S, HY - 12 * S, 13 * S, 17 * S, fill=(46, 120, 70))
    ellipse(ex - 16 * S, HY - 12 * S, 5 * S, 14 * S, fill=INK)
    ellipse(ex - 20 * S, HY - 20 * S, 4 * S, 4 * S, fill=(255, 255, 255))
    # heavy smug eyelid covering the top half
    d.pieslice([ex - 36 * S, HY - 52 * S, ex + 36 * S, HY + 16 * S],
               180, 360, fill=ORANGE)
    d.arc([ex - 36 * S, HY - 52 * S, ex + 36 * S, HY + 16 * S],
          180, 360, fill=INK, width=5 * S)
    d.line([(ex - 34 * S, HY - 18 * S), (ex + 34 * S, HY - 18 * S)],
           fill=INK, width=5 * S)
# one eyebrow raised in outrage, the other flat
d.arc([HX - 104 * S, HY - 92 * S, HX - 24 * S, HY - 44 * S], 200, 330,
      fill=INK, width=8 * S)
d.line([(HX + 26 * S, HY - 62 * S), (HX + 100 * S, HY - 56 * S)],
       fill=INK, width=8 * S)
# nose + smug flat mouth with one fang, coffee drop on chin
d.polygon([(HX - 16 * S, HY + 34 * S), (HX + 16 * S, HY + 34 * S),
           (HX, HY + 52 * S)], fill=(220, 90, 110), outline=INK, width=3 * S)
d.line([(HX, HY + 52 * S), (HX, HY + 66 * S)], fill=INK, width=4 * S)
d.arc([HX - 52 * S, HY + 44 * S, HX + 4 * S, HY + 92 * S], 20, 130,
      fill=INK, width=5 * S)
d.line([(HX + 2 * S, HY + 76 * S), (HX + 58 * S, HY + 70 * S)],
       fill=INK, width=5 * S)
d.polygon([(HX + 40 * S, HY + 72 * S), (HX + 54 * S, HY + 71 * S),
           (HX + 47 * S, HY + 92 * S)], fill=(255, 255, 255), outline=INK,
          width=3 * S)
ellipse(HX - 30 * S, HY + 104 * S, 9 * S, 13 * S, fill=(92, 52, 26))
# whiskers, one bent from the incident
for side in (-1, 1):
    for i, dy in enumerate((-8, 12, 32)):
        x0, y0 = HX + side * 70 * S, HY + (44 + dy) * S
        x1, y1 = HX + side * 196 * S, HY + (30 + dy * 2) * S
        if side == 1 and i == 0:
            d.line([(x0, y0), (HX + 150 * S, HY + 10 * S),
                    (HX + 188 * S, HY + 44 * S)], fill=(250, 248, 240),
                   width=4 * S)
        else:
            d.line([(x0, y0), (x1, y1)], fill=(250, 248, 240), width=4 * S)
# sweat drop of pure innocence
d.polygon([(HX + 138 * S, HY - 96 * S), (HX + 122 * S, HY - 58 * S),
           (HX + 154 * S, HY - 58 * S)], fill=(150, 210, 250))
ellipse(HX + 138 * S, HY - 56 * S, 16 * S, 14 * S, fill=(150, 210, 250))

# ---------- coffee spill + paw-print trail on the table ----------
COFFEE = (92, 52, 26)
shadow(748 * S, 682 * S, 196 * S, 20 * S, 80)
for cx, cy, rx, ry in [(760, 672, 168, 24), (640, 680, 90, 16),
                       (884, 664, 70, 14), (700, 656, 60, 12)]:
    ellipse(cx * S, cy * S, rx * S, ry * S, fill=COFFEE)
ellipse(740 * S, 664 * S, 110 * S, 13 * S, fill=(124, 76, 40))
for cx, cy, r in [(596, 688, 10), (932, 684, 8), (812, 690, 7), (660, 646, 6)]:
    ellipse(cx * S, cy * S, r * S, (r * 2 // 3) * S, fill=COFFEE)


def pawprint(cx, cy, scale, color, angle=0):
    ca, sa = math.cos(angle), math.sin(angle)
    for dx, dy, rx, ry in [(0, 6, 15, 11), (-17, -8, 6, 8), (-6, -14, 6, 8),
                           (6, -14, 6, 8), (17, -8, 6, 8)]:
        px = cx + (dx * ca - dy * sa) * scale
        py = cy + (dx * sa + dy * ca) * scale
        ellipse(px * S, py * S, rx * scale * S, ry * scale * S, fill=color)


# the trail leads straight from the spill to the cat
pawprint(628, 652, 0.85, COFFEE, -0.4)
pawprint(566, 668, 0.9, COFFEE, 0.3)
pawprint(512, 650, 0.85, COFFEE, -0.3)

# ---------- knocked-over mug, paw STILL on it ----------
shadow(796 * S, 676 * S, 110 * S, 16 * S, 90)
# mug body lying on its side, mouth facing right, coffee pouring out
d.rounded_rectangle([700 * S, 556 * S, 852 * S, 664 * S], 26 * S,
                    fill=(36, 130, 160), outline=INK, width=5 * S)
ellipse(852 * S, 610 * S, 26 * S, 54 * S, fill=(22, 92, 116),
        outline=INK, width=5 * S)
ellipse(852 * S, 610 * S, 16 * S, 42 * S, fill=COFFEE)
d.arc([726 * S, 492 * S, 812 * S, 580 * S], 200, 340, fill=INK, width=16 * S)
d.arc([726 * S, 492 * S, 812 * S, 580 * S], 200, 340,
      fill=(36, 130, 160), width=9 * S)
text_center(772 * S, 600 * S, "WORLD'S", font(25), (255, 244, 214))
text_center(772 * S, 630 * S, "BEST CAT", font(25), (255, 244, 214))
# steam still rising: it was JUST knocked over
for sx in (716, 762, 808):
    pts = [(sx + 14 * math.sin((y - 430) / 26), y) for y in range(528, 428, -8)]
    d.line([(x * S, y * S) for x, y in pts], fill=(255, 255, 255, 170),
           width=7 * S)
# right arm reaching out, paw resting casually on top of the mug
d.line([(548 * S, 560 * S), (640 * S, 540 * S), (706 * S, 556 * S)],
       fill=(44, 48, 72), width=62 * S, joint="curve")
ellipse(724 * S, 560 * S, 44 * S, 34 * S, fill=ORANGE, outline=INK,
        width=4 * S)
for dx in (-26, -9, 9, 26):
    d.line([(724 + dx) * S, 538 * S, (724 + dx) * S, 580 * S],
           fill=ORANGE_D, width=5 * S)
pawprint(724, 560, 0.55, (244, 160, 170))

# ---------- microphone ----------
d.line([(618 * S, 690 * S), (586 * S, 520 * S)], fill=(30, 30, 38),
       width=10 * S)
ellipse(582 * S, 496 * S, 30 * S, 38 * S, fill=(52, 54, 66), outline=INK,
        width=4 * S)
for dy in (-18, -6, 6, 18):
    d.line([(558 * S, (496 + dy) * S), (606 * S, (496 + dy) * S)],
           fill=(140, 146, 164), width=4 * S)
d.rounded_rectangle([552 * S, 540 * S, 612 * S, 584 * S], 6 * S,
                    fill=(178, 34, 52), outline=INK, width=3 * S)
text_center(582 * S, 562 * S, "MEOW TV", font(19), (255, 244, 214))

# ---------- mouse witness with EXHIBIT A sign ----------
MX, MY = 916 * S, 596 * S
shadow(916 * S, 692 * S, 62 * S, 12 * S, 90)
d.line([(952 * S, 668 * S), (996 * S, 640 * S), (1002 * S, 596 * S)],
       fill=(244, 160, 170), width=8 * S, joint="curve")
ellipse(MX, MY + 44 * S, 46 * S, 52 * S, fill=(150, 152, 168),
        outline=INK, width=4 * S)
ellipse(MX, MY + 58 * S, 28 * S, 36 * S, fill=(226, 226, 236))
for side in (-1, 1):
    ellipse(MX + side * 34 * S, MY - 44 * S, 24 * S, 24 * S,
            fill=(150, 152, 168), outline=INK, width=4 * S)
    ellipse(MX + side * 34 * S, MY - 44 * S, 13 * S, 13 * S,
            fill=(244, 160, 170))
ellipse(MX, MY - 16 * S, 42 * S, 38 * S, fill=(150, 152, 168),
        outline=INK, width=4 * S)
for side in (-1, 1):  # wide shocked eyes, staring at the cat
    ellipse(MX + side * 16 * S - 4 * S, MY - 24 * S, 10 * S, 12 * S,
            fill=(255, 255, 255), outline=INK, width=3 * S)
    ellipse(MX + side * 16 * S - 8 * S, MY - 24 * S, 4 * S, 5 * S, fill=INK)
ellipse(MX - 38 * S, MY - 2 * S, 9 * S, 7 * S, fill=(220, 90, 110))
ellipse(MX - 6 * S, MY + 8 * S, 9 * S, 11 * S, fill=(120, 40, 50))
# sign held overhead
d.line([(MX - 30 * S, MY + 30 * S), (MX - 58 * S, MY - 66 * S)],
       fill=(150, 152, 168), width=14 * S)
d.line([(MX + 30 * S, MY + 30 * S), (MX + 44 * S, MY - 66 * S)],
       fill=(150, 152, 168), width=14 * S)
d.rounded_rectangle([MX - 98 * S, MY - 140 * S, MX + 80 * S, MY - 64 * S],
                    8 * S, fill=(252, 248, 232), outline=INK, width=4 * S)
text_center(MX - 9 * S, MY - 118 * S, "EXHIBIT A", font(25), (178, 34, 52))
text_center(MX - 9 * S, MY - 86 * S, "I saw everything", font(17),
            (70, 60, 60))

# ---------- speech bubble ----------
d.polygon([(252 * S, 300 * S), (150 * S, 236 * S), (268 * S, 252 * S)],
          fill=(255, 252, 244), outline=INK, width=4 * S)
d.rounded_rectangle([22 * S, 150 * S, 344 * S, 262 * S], 34 * S,
                    fill=(255, 252, 244), outline=INK, width=5 * S)
text_center(183 * S, 188 * S, '"I was asleep', font(33), INK)
text_center(183 * S, 230 * S, 'the whole time."', font(33), INK)

# ---------- camera flashes + reporter silhouettes ----------
for fx, fy, r in [(96, 806, 30), (940, 812, 36), (856, 760, 20)]:
    for a in range(0, 360, 45):
        x1 = fx + r * math.cos(math.radians(a))
        y1 = fy + r * math.sin(math.radians(a))
        d.line([(fx * S, fy * S), (x1 * S, y1 * S)],
               fill=(255, 240, 180, 220), width=5 * S)
    ellipse(fx * S, fy * S, 12 * S, 12 * S, fill=(255, 252, 230))
for cx, cy, rx, ry in [(70, 1010, 92, 78), (238, 1030, 78, 66),
                       (800, 1032, 84, 68), (962, 1006, 96, 82)]:
    ellipse(cx * S, cy * S, rx * S, ry * S, fill=(16, 14, 26, 235))
for ex, ey in [(70, 928), (962, 920)]:  # cat-ear silhouettes in the press
    d.polygon([((ex - 52) * S, ey * S), ((ex - 40) * S, (ey - 62) * S),
               ((ex - 6) * S, ey * S)], fill=(16, 14, 26, 235))
    d.polygon([((ex + 52) * S, ey * S), ((ex + 40) * S, (ey - 62) * S),
               ((ex + 6) * S, ey * S)], fill=(16, 14, 26, 235))

# ---------- save ----------
out = img.resize((1024, 1024), Image.LANCZOS)
saved = []
try:
    os.makedirs("/output", exist_ok=True)
    out.save("/output/entry.png", optimize=True)
    saved.append("/output/entry.png")
except OSError:
    pass
try:
    out.save("entry.png", optimize=True)
    saved.append("entry.png")
except OSError:
    pass
print("saved", saved, out.size)
