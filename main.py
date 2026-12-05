#!/usr/bin/env python3
"""news-image-20261205 — "Saturday 5 December 2026" front page.

Program/v1 entry: draws a 1024x1024 newspaper front page summarising
5 December 2026 world news in one image. Pure stdlib + Pillow, no network,
no randomness, no timestamps in the image; all paths from the script location.
Output: entry.png in MAKEFUN_OUTPUT_DIR (or <script_dir>/out).
"""
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

NAVY = (18, 40, 77)
NAVY_D = (10, 26, 52)
RED = (176, 30, 36)
RED_L = (214, 48, 49)
CREAM = (247, 242, 231)
PAPER = (251, 248, 240)
INK = (26, 26, 26)
GREY = (107, 107, 107)
GOLD = (200, 162, 75)
BLUE_L = (214, 228, 240)
TAN = (222, 205, 165)
GREEN = (31, 110, 61)
ORANGE = (196, 90, 20)

FDIR = "/usr/share/fonts/truetype/noto"


def F(name, size):
    try:
        return ImageFont.truetype(os.path.join(FDIR, name), size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: F("NotoSerif-Bold.ttf", s)
SERIF = lambda s: F("NotoSerif-Regular.ttf", s)
SERIF_I = lambda s: F("NotoSerif-Italic.ttf", s)
SANS_B = lambda s: F("NotoSans-Bold.ttf", s)
SANS = lambda s: F("NotoSans-Regular.ttf", s)


def wrap(text, font, width, draw):
    """Greedy word wrap to a list of lines fitting width px."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def trunc(text, font, width, draw, ell="..."):
    if draw.textlength(text, font=font) <= width:
        return text
    while text and draw.textlength(text + ell, font=font) > width:
        text = text[:-1]
    return text + ell


def box(d, x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=fill, outline=outline, width=width)


def chip(d, x, y, text, font, fg, bg):
    """Small proof-tag chip; returns width used."""
    tw = d.textlength(text, font=font)
    w = int(tw) + 10
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=bg)
    d.text((x + 5, y + 2), text, font=font, fill=fg)
    return w


def masthead(d):
    box(d, 0, 0, W, 112, fill=NAVY)
    d.text((32, 10), "THE WORLD IN ONE DAY", font=SANS_B(13), fill=(255, 255, 255))
    d.text((W - 32, 10), "29 SOURCED STORIES  •  7 REGIONS  •  ALL TIMES UTC UNLESS MARKED",
           font=SANS_B(12), fill=(200, 205, 220), anchor="ra")
    d.text((32, 30), "Saturday 5 December 2026", font=SERIF_B(56), fill=(255, 255, 255))
    d.text((32, 92), "Hostages in the desert  •  Leaflets over Havana  •  A firing squad at dawn",
           font=SERIF_I(16), fill=(255, 190, 150))


def numbers_band(d):
    y0, y1 = 112, 160
    box(d, 0, y0, W, y1 - y0, fill=CREAM)
    d.line([(0, y1 - 1), (W, y1 - 1)], fill=NAVY, width=2)
    nums = [
        ("20+", "HOSTAGES CLAIMED, REKO DIQ"),
        ("$48,688", "BITCOIN, 2-YEAR LOW"),
        ("-6,000", "US JOBS, NOV PAYROLLS"),
        ("62", "KILLED, PAPUA RIOTS"),
        ("5", "KILLED, SAROV BLAST"),
        ("5.5-3.5", "CHESS, SINDAROV LEADS"),
    ]
    cw = W // 6
    for i, (n, lab) in enumerate(nums):
        x = i * cw
        if i:
            d.line([(x, y0 + 8), (x, y1 - 8)], fill=(190, 180, 160), width=1)
        d.text((x + cw // 2, y0 + 5), n, font=SERIF_B(27), fill=RED, anchor="ma")
        d.text((x + cw // 2, y0 + 34), lab, font=SANS_B(9), fill=INK, anchor="ma")


def timeline(d):
    y0, y1 = 160, 186
    box(d, 0, y0, W, y1 - y0, fill=NAVY_D)
    beats = [
        ("04:54 UTC", "RBI to 6.00%"),
        ("06:46 Havana", "Leaflets over Capitol"),
        ("08:30 ET", "Jobs -6,000"),
        ("10:55 Havana", "Jet scrambles"),
        ("13:00 CST", "Firing squad TODAY"),
        ("15:25 UTC", "Reuters: Cuba"),
        ("21:27 UTC", "Zelenskyy: interceptors"),
    ]
    f_b, f_r = SANS_B(9), SANS(9)
    sep = "   •   "
    sep_w = d.textlength(sep, font=f_r)
    total = sum(d.textlength(t, font=f_b) + 4 + d.textlength(lab, font=f_r)
                for t, lab in beats) + 6 * sep_w
    x = (W - total) // 2
    y = y0 + 8
    for i, (t, lab) in enumerate(beats):
        if i:
            d.text((x, y), sep, font=f_r, fill=(150, 160, 180))
            x += sep_w
        d.text((x, y), t, font=f_b, fill=(255, 210, 120))
        x += d.textlength(t, font=f_b) + 4
        d.text((x, y), lab, font=f_r, fill=(235, 238, 245))
        x += d.textlength(lab, font=f_r)


# ---------------------------------------------------------------- scenes
def scene_reko(d, x, y, w, h):
    """Desert mine terraces, camp, helicopters, dust."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 225, 170))
    d.ellipse([x + w - 56, y + 44, x + w - 26, y + 74], fill=(245, 190, 90))
    # distant mountains
    d.polygon([(x, y + h - 60), (x + 70, y + h - 120), (x + 150, y + h - 60)],
              fill=(205, 170, 120))
    d.polygon([(x + 110, y + h - 60), (x + 200, y + h - 130), (x + 300, y + h - 60)],
              fill=(190, 155, 105))
    d.polygon([(x + 260, y + h - 60), (x + 340, y + h - 110), (x + 430, y + h - 60)],
              fill=(205, 170, 120))
    # terraced pit (stepped, with sky gaps between ledges)
    for i, (tw, th) in enumerate(((0.80, 12), (0.62, 12), (0.44, 12), (0.26, 12))):
        yy = y + int(h * 0.52) + i * 16
        ww = int(w * tw)
        d.rectangle([x + (w - ww) // 2, yy, x + (w + ww) // 2, yy + th],
                    fill=(176, 128, 74) if i % 2 == 0 else (150, 104, 58))
    # camp buildings (bottom left)
    for bx, bw, bh in ((10, 44, 22), (60, 34, 16), (100, 52, 26)):
        d.rectangle([x + bx, y + h - 30 - bh, x + bx + bw, y + h - 30],
                    fill=(120, 96, 66))
        d.rectangle([x + bx, y + h - 30 - bh, x + bx + bw, y + h - 30 - bh + 5],
                    fill=(90, 70, 46))
        for wx in range(2):
            d.rectangle([x + bx + 6 + wx * 16, y + h - 30 - bh + 10,
                         x + bx + 12 + wx * 16, y + h - 30 - bh + 16],
                        fill=(250, 220, 130))
    d.rectangle([x, y + h - 30, x + w, y + h - 24], fill=(120, 96, 66))
    # helicopters (bigger, with rotor blur)
    for hx, hy, s in ((w - 110, 26, 1.4), (w - 210, 52, 1.0)):
        d.ellipse([x + hx, y + hy, x + hx + int(30 * s), y + hy + int(12 * s)],
                  fill=(60, 60, 60))
        d.line([(x + hx - 14, y + hy + 4), (x + hx + 46, y + hy + 4)],
               fill=(60, 60, 60), width=3)
        d.line([(x + hx + 28, y + hy + 6), (x + hx + 44, y + hy + 2)],
               fill=(60, 60, 60), width=3)
        d.line([(x + hx + 8, y + hy + 12), (x + hx + 8, y + hy + 20)],
               fill=(60, 60, 60), width=2)
    # dust puffs
    for cx, cy, r in ((200, h - 42, 9), (230, h - 36, 12), (w - 40, h - 44, 10)):
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(215, 190, 145))


def scene_cuba(d, x, y, w, h):
    """Capitol dome, seaplane, falling leaflets, sea."""
    d.rectangle([x, y, x + w, y + h], fill=(178, 208, 230))
    d.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=(52, 110, 150))
    # capitol dome (fits inside h)
    cx = x + w // 2
    d.pieslice([cx - 32, y + h - 44, cx + 32, y + h - 8], 180, 360,
               fill=(238, 228, 205))
    d.rectangle([cx - 38, y + h - 20, cx + 38, y + h - 8], fill=(220, 208, 180))
    for i in range(-3, 4):
        d.line([(cx + i * 11, y + h - 20), (cx + i * 11, y + h - 8)],
               fill=(150, 138, 110), width=2)
    d.line([(cx, y + h - 50), (cx, y + h - 44)], fill=(120, 100, 70), width=3)
    # seaplane
    px, py = x + w - 62, y + 12
    d.ellipse([px, py, px + 30, py + 9], fill=(250, 250, 245))
    d.polygon([(px + 6, py + 2), (px + 24, py - 6), (px + 26, py - 2), (px + 8, py + 6)],
              fill=(250, 250, 245))
    d.polygon([(px + 2, py + 4), (px + 12, py + 12), (px + 16, py + 8)],
              fill=(200, 60, 60))
    # falling leaflets
    for lx, ly in ((x + 30, y + 22), (x + 52, y + 34), (x + 74, y + 18),
                   (x + 96, y + 30), (x + 118, y + 24)):
        d.rectangle([lx, ly, lx + 7, ly + 9], fill=(255, 255, 255),
                    outline=(180, 180, 180))
    # sun
    d.ellipse([x + 10, y + 8, x + 30, y + 28], fill=(245, 200, 90))


def scene_forthood(d, x, y, w, h):
    """Flag, base gate, dawn sky."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 214, 150))
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(120, 110, 90))
    # flag pole + flag
    fx = x + 26
    d.line([(fx, y + 8), (fx, y + h - 6)], fill=(70, 70, 70), width=3)
    for i in range(7):
        d.rectangle([fx + 3, y + 10 + i * 5, fx + 58, y + 14 + i * 5],
                    fill=(176, 30, 36) if i % 2 == 0 else (250, 250, 250))
    d.rectangle([fx + 3, y + 10, fx + 26, y + 28], fill=(18, 40, 77))
    # gate
    gx = x + w - 110
    d.rectangle([gx, y + h - 34, gx + 96, y + h - 6], fill=(90, 84, 70))
    d.rectangle([gx + 8, y + h - 30, gx + 88, y + h - 16], fill=(200, 190, 160))
    d.text((gx + 48, y + h - 26), "FORT HOOD", font=SANS_B(10), fill=INK, anchor="ma")
    # 12 rifle marks (small vertical ticks) along the bottom
    for i in range(12):
        rx = x + 130 + i * 12
        d.line([(rx, y + h - 14), (rx, y + h - 6)], fill=(60, 60, 60), width=2)


def scene_bitcoin(d, x, y, w, h):
    """Falling candlesticks + coin."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 32))
    # candlesticks, falling left to right
    tops = [0.18, 0.24, 0.34, 0.30, 0.44, 0.52, 0.60]
    for i, t in enumerate(tops):
        cx = x + 12 + i * 24
        top = y + int(h * t)
        bot = top + 16
        col = (220, 60, 50) if i >= 3 else (90, 180, 110)
        d.line([(cx + 6, top - 6), (cx + 6, bot + 6)], fill=col, width=2)
        d.rectangle([cx, top, cx + 12, bot], fill=col)
    d.ellipse([x + w - 46, y + 8, x + w - 8, y + 46], fill=(240, 175, 50))
    d.text((x + w - 27, y + 12), "B", font=SERIF_B(26), fill=(255, 255, 255), anchor="ma")
    d.text((x + 8, y + h - 18), "-18.5% WK", font=SANS_B(10), fill=(255, 120, 100))


def scene_jobs(d, x, y, w, h):
    """Payrolls bar chart, red negative bar."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 232))
    base = y + h - 20
    vals = [("SEP", 0.55, (90, 140, 90)), ("OCT", 0.72, (90, 140, 90)),
            ("NOV", -0.30, (196, 40, 40))]
    for i, (lab, v, col) in enumerate(vals):
        bx = x + 18 + i * 56
        bh = int(abs(v) * 40)
        if v >= 0:
            d.rectangle([bx, base - bh, bx + 34, base], fill=col)
        else:
            d.rectangle([bx, base, bx + 34, base + bh], fill=col)
        d.text((bx + 17, base + bh + 2 if v < 0 else base + 2),
               lab, font=SANS_B(9), fill=INK, anchor="ma")
    d.line([(x + 8, base), (x + w - 8, base)], fill=INK, width=1)
    d.text((x + w - 8, y + 4), "-6K", font=SERIF_B(20), fill=RED, anchor="ra")


def scene_sarov(d, x, y, w, h):
    """Research centre, flame, fence."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 200, 185))
    d.rectangle([x, y, x + w, y + int(h * 0.45)], fill=(120, 130, 145))
    # institute blocks (sit on the ground band at y+h-8)
    for bx, bw, bh in ((10, 52, 18), (70, 40, 24), (118, 46, 16)):
        d.rectangle([x + bx, y + h - 8 - bh, x + bx + bw, y + h - 8],
                    fill=(150, 140, 120))
        for wy in range(max(1, bh // 10)):
            d.rectangle([x + bx + 6, y + h - 8 - bh + 5 + wy * 9,
                         x + bx + bw - 6, y + h - 8 - bh + 10 + wy * 9],
                        fill=(240, 220, 120))
    # flame
    fx, fy = x + w - 44, y + 12
    d.polygon([(fx, fy + 22), (fx + 8, fy + 6), (fx + 14, fy + 15), (fx + 20, fy),
               (fx + 28, fy + 22)], fill=(230, 110, 20))
    d.polygon([(fx + 8, fy + 22), (fx + 14, fy + 12), (fx + 20, fy + 22)],
              fill=(245, 200, 60))
    # smoke
    for sx, sy, r in ((x + 30, y + 10, 7), (x + 52, y + 6, 8), (x + 76, y + 12, 6)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(140, 140, 140))
    d.rectangle([x, y + h - 8, x + w, y + h - 4], fill=(90, 84, 70))


def scene_papua(d, x, y, w, h):
    """Hills, crowd silhouettes, smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 190))
    d.polygon([(x, y + h), (x + 50, y + 18), (x + 110, y + h)], fill=(90, 140, 80))
    d.polygon([(x + 70, y + h), (x + 140, y + 8), (x + w, y + h)], fill=(70, 120, 66))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(120, 96, 66))
    # crowd silhouettes
    for i, cx in enumerate((18, 44, 70, 96, 122, 148, 170)):
        d.ellipse([x + cx, y + h - 34, x + cx + 8, y + h - 26], fill=(40, 40, 40))
        d.rectangle([x + cx - 1, y + h - 27, x + cx + 9, y + h - 16], fill=(40, 40, 40))
    # smoke column
    for sx, sy, r in ((x + w - 30, y + 12, 7), (x + w - 44, y + 22, 9)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 120, 120))


def scene_kyiv(d, x, y, w, h):
    """Embassy facade, opera house, dusk sky."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 68, 96))
    d.ellipse([x + w - 34, y + 6, x + w - 12, y + 28], fill=(240, 220, 160))
    # embassy block
    d.rectangle([x + 10, y + h - 30, x + 92, y + h - 8], fill=(214, 200, 170))
    for i in range(5):
        d.rectangle([x + 16 + i * 15, y + h - 26, x + 26 + i * 15, y + h - 14],
                    fill=(60, 60, 80))
    # crack / damage
    d.line([(x + 40, y + h - 30), (x + 48, y + h - 20), (x + 38, y + h - 12)],
           fill=(60, 40, 30), width=2)
    # opera house dome
    d.pieslice([x + 112, y + h - 34, x + 152, y + h - 8], 180, 360, fill=(180, 160, 120))
    d.rectangle([x + 108, y + h - 16, x + 156, y + h - 8], fill=(160, 140, 100))
    # flags
    d.line([(x + 168, y + 10), (x + 168, y + h - 8)], fill=(200, 200, 200), width=2)
    d.rectangle([x + 168, y + 10, x + 186, y + 22], fill=(0, 90, 180))
    d.rectangle([x + 168, y + 22, x + 186, y + 34], fill=(240, 210, 60))


def scene_gaza(d, x, y, w, h):
    """Tents in rain, puddle, sandbags."""
    d.rectangle([x, y, x + w, y + h], fill=(150, 170, 190))
    d.rectangle([x, y + int(h * 0.66), x + w, y + h], fill=(140, 120, 90))
    # tents
    for tx in (12, 66, 120):
        d.polygon([(x + tx, y + h - 8), (x + tx + 22, y + h - 32),
                   (x + tx + 44, y + h - 8)], fill=(232, 222, 200))
        d.line([(x + tx + 22, y + h - 32), (x + tx + 22, y + h - 8)],
               fill=(150, 140, 110), width=1)
    # rain
    for rx, ry in ((30, 8), (58, 18), (86, 6), (114, 16), (142, 10), (168, 20)):
        d.line([(x + rx, y + ry), (x + rx - 3, y + ry + 12)], fill=(220, 230, 240), width=2)
    # puddle
    d.ellipse([x + 100, y + h - 12, x + 180, y + h - 2], fill=(90, 120, 150))


def scene_rbi(d, x, y, w, h):
    """Bank columns + 6.00%."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    # pediment + columns
    d.polygon([(x + 8, y + 14), (x + w // 2, y + 2), (x + w - 8, y + 14)],
              fill=(120, 100, 70))
    for i in range(4):
        cx = x + 22 + i * 44
        d.rectangle([cx, y + 16, cx + 14, y + h - 14], fill=(200, 188, 150))
        d.rectangle([cx - 3, y + h - 14, cx + 17, y + h - 10], fill=(120, 100, 70))
    d.rectangle([x + w - 66, y + 4, x + w - 4, y + 26], fill=(255, 255, 255),
                outline=RED, width=1)
    d.text((x + w - 35, y + 8), "6.00%", font=SERIF_B(15), fill=RED, anchor="ma")


def scene_chess(d, x, y, w, h):
    """Two-rank board strip with pieces."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 230, 210))
    sq = 20
    ox, oy = x + (w - 8 * sq) // 2, y + (h - 2 * sq) // 2
    for r in range(2):
        for c in range(8):
            col = (250, 244, 230) if (r + c) % 2 == 0 else (90, 70, 50)
            d.rectangle([ox + c * sq, oy + r * sq, ox + (c + 1) * sq, oy + (r + 1) * sq],
                        fill=col)
    # pieces as filled circles with letters
    pieces = [(0, 4, "K", (20, 20, 20)), (0, 3, "Q", (20, 20, 20)),
              (1, 4, "k", (240, 240, 240)), (1, 0, "R", (240, 240, 240))]
    for r, c, ch, col in pieces:
        cx, cy = ox + c * sq + sq // 2, oy + r * sq + sq // 2
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=col,
                  outline=(60, 60, 60))
        d.text((cx, cy - 7), ch, font=SANS_B(11), fill=(180, 40, 40) if col[0] > 200 else (240, 240, 240),
               anchor="ma")
    d.text((x + w - 6, y + 2), "5.5-3.5", font=SANS_B(11), fill=INK, anchor="ra")


def scene_huang(d, x, y, w, h):
    """AI chip + falling arrow."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 38, 52))
    # chip
    cx, cy = x + w // 2 - 4, y + h // 2
    d.rectangle([cx - 28, cy - 16, cx + 28, cy + 16], fill=(70, 160, 110))
    d.rectangle([cx - 16, cy - 10, cx + 16, cy + 10], fill=(40, 100, 70))
    d.text((cx, cy - 8), "AI", font=SERIF_B(15), fill=(255, 255, 255), anchor="ma")
    for i in range(5):
        px = cx - 22 + i * 11
        d.line([(px, cy - 16), (px, cy - 22)], fill=(200, 200, 200), width=2)
        d.line([(px, cy + 16), (px, cy + 22)], fill=(200, 200, 200), width=2)
    # falling arrow
    d.line([(x + w - 26, y + 8), (x + w - 8, y + 34)], fill=(255, 90, 70), width=3)
    d.polygon([(x + w - 8, y + 34), (x + w - 16, y + 30), (x + w - 8, y + 24)],
              fill=(255, 90, 70))
    d.text((x + 8, y + 4), "-8.3%", font=SANS_B(12), fill=(255, 120, 100))


def scene_space(d, x, y, w, h):
    """Satellite, Earth curve, missile trail."""
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 34))
    # stars
    for sx, sy in ((12, 10), (40, 22), (70, 8), (120, 16), (160, 10), (96, 30)):
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # Earth curve
    d.pieslice([x - 60, y + h - 40, x + 120, y + h + 90], 270, 360, fill=(40, 90, 160))
    d.pieslice([x - 40, y + h - 30, x + 90, y + h + 60], 270, 360, fill=(70, 140, 90))
    # satellite
    sx, sy = x + w - 70, y + 14
    d.rectangle([sx, sy, sx + 26, sy + 12], fill=(200, 200, 210))
    d.rectangle([sx - 16, sy + 3, sx, sy + 9], fill=(60, 90, 200))
    d.rectangle([sx + 26, sy + 3, sx + 42, sy + 9], fill=(60, 90, 200))
    # missile trail from Earth to satellite
    d.line([(x + 30, y + h - 8), (sx + 8, sy + 16)], fill=(255, 180, 60), width=2)
    d.ellipse([sx + 2, sy + 10, sx + 14, sy + 22], fill=(255, 200, 80))


# ---------------------------------------------------------------- layout
def hero(d):
    y0, y1 = 186, 408
    box(d, 16, y0, 992, y1 - y0, fill=(255, 255, 255), outline=NAVY, width=2)
    # scene left
    scene_reko(d, 18, y0 + 2, 540, y1 - y0 - 4)
    d.rectangle([18, y0 + 2, 18 + 540, y0 + 26], fill=(0, 0, 0))
    d.text((26, y0 + 7), "HOSTAGES AT REKO DIQ", font=SANS_B(11), fill=(255, 210, 120))
    # text right
    tx, tw = 576, 416
    d.text((tx, y0 + 10), "1  •  PAKISTAN  •  SECURITY", font=SANS_B(12), fill=RED)
    head = wrap("Militants seize hostages at Barrick's Reko Diq mine",
                SERIF_B(29), tw, d)
    yy = y0 + 30
    for ln in head:
        d.text((tx, yy), ln, font=SERIF_B(29), fill=INK)
        yy += 33
    deck = wrap("Gunmen hit the copper-gold camp in Balochistan and took workers "
                "— including foreign nationals, the chief minister says. Troops "
                "are moving in; the count is disputed.", SERIF(13), tw, d)
    yy += 4
    for ln in deck:
        d.text((tx, yy), ln, font=SERIF(13), fill=(50, 50, 50))
        yy += 17
    yy += 2
    d.text((tx, yy), "WHY IT MATTERS  A giant copper-gold deposit, slowed by insecurity.",
           font=SERIF_I(12), fill=(80, 60, 40))
    yy += 22
    d.text((tx, yy), "REUTERS  •  AP", font=SANS_B(10), fill=GREY)
    chip(d, tx + 92, yy - 2, "CONFIRMED", SANS_B(9), (255, 255, 255), GREEN)
    d.text((tx, yy + 20), "3-4 HELD (OFFICIAL)  •  20+ CLAIMED (BLF)",
           font=SANS_B(11), fill=RED)


def secondary(d):
    y0, y1 = 408, 536
    cards = [
        (16, scene_cuba, "2  •  CUBA  •  DIPLOMACY",
         "Leaflets rain on Havana",
         "A Canadian seaplane circled the Capitol for five minutes, dropping "
         "independence leaflets and beef jerky. Cuba scrambled a jet.",
         "REUTERS  •  CNN", "CONFIRMED", GREEN),
        (512, scene_forthood, "3  •  UNITED STATES  •  JUSTICE",
         "Firing squad at 1 p.m. today",
         "The Supreme Court cleared the way Friday. Hasan, 56, dies by firing "
         "squad — the military's first execution since 1961.",
         "REUTERS  •  AP", "TODAY", RED),
    ]
    for x, scene, kick, head, deck, src, tag, tagcol in cards:
        box(d, x, y0, 496, y1 - y0, fill=(255, 255, 255), outline=NAVY, width=2)
        scene(d, x + 2, y0 + 2, 492, 48)
        yy = y0 + 54
        d.text((x + 10, yy), kick, font=SANS_B(10), fill=RED)
        yy += 13
        d.text((x + 10, yy), head, font=SERIF_B(16), fill=INK)
        yy += 19
        for ln in wrap(deck, SERIF(11), 476, d)[:2]:
            d.text((x + 10, yy), ln, font=SERIF(11), fill=(60, 60, 60))
            yy += 13
        d.text((x + 10, y1 - 15), src, font=SANS_B(9), fill=GREY)
        chip(d, x + 496 - 78, y1 - 17, tag, SANS_B(9), (255, 255, 255), tagcol)


TIER2 = [
    (scene_bitcoin, "4  •  MARKETS", "Bitcoin sinks below $50,000",
     "Worst week since Nov 2022; NSA warning spooks holders.",
     "WSJ  •  BARRON'S", "CONFIRMED", GREEN),
    (scene_jobs, "5  •  UNITED STATES  •  ECONOMY", "US jobs shock: payrolls fall",
     "November sheds 6,000 jobs; Nasdaq -2.37%.",
     "BLS  •  AP", "OFFICIAL", (30, 90, 160)),
    (scene_sarov, "6  •  RUSSIA  •  SCIENCE", "Blast kills 5 at Sarov nuclear centre",
     "Gunpowder charge self-detonates; no radiation leak.",
     "AP  •  REUTERS", "CONFIRMED", GREEN),
    (scene_papua, "7  •  INDONESIA  •  ASIA", "Papua riots kill at least 62",
     "Unrest tied to independence protests; thousands displaced.",
     "AL JAZEERA", "REPORTED", (140, 110, 20)),
    (scene_kyiv, "8  •  UKRAINE  •  WAR", "Berlin answers Kyiv with missiles",
     "Germany summons Russia's envoy; IRIS-T promised.",
     "BBC  •  AFP", "CONFIRMED", GREEN),
    (scene_gaza, "9  •  GAZA  •  HUMANITARIAN", "Floods drown camps a second time",
     "67 sites hit, 20,000 tents ruined; a boy drowns.",
     "AL JAZEERA  •  UN", "REPORTED", (140, 110, 20)),
    (scene_rbi, "10  •  INDIA  •  BANKS", "RBI hikes repo to 6.00%",
     "Jumbo +50bp, biggest since Sep 2022, as inflation tops 6%.",
     "RBI  •  WSJ", "OFFICIAL", (30, 90, 160)),
    (scene_chess, "11  •  SWITZERLAND  •  CHESS", "Sindarov lets a win slip, still leads",
     "Game 9 drawn in 41 moves; 5.5-3.5 with five to play.",
     "CHESS.COM  •  FIDE", "OFFICIAL", (30, 90, 160)),
    (scene_huang, "12  •  UNITED STATES  •  TECH", "Trump: 'nothing criminal' in Huang",
     "A day after the Senate grilling, Nvidia falls 8.3%.",
     "TOI  •  WIRES", "REPORTED", (140, 110, 20)),
    (scene_space, "13  •  SPACE", "China's space shot, new detail",
     "October test 'fired at a missile from orbit'.",
     "REUTERS  •  TOI", "CLAIM", (120, 40, 140)),
]


def tier2(d):
    for row in range(2):
        y0 = 536 + row * 136
        for col in range(5):
            idx = row * 5 + col
            scene, kick, head, deck, src, tag, tagcol = TIER2[idx]
            x = 16 + col * 200
            box(d, x, y0, 192, 132, fill=(255, 255, 255), outline=(150, 150, 150), width=1)
            scene(d, x + 1, y0 + 1, 190, 44)
            yy = y0 + 47
            d.text((x + 7, yy), kick, font=SANS_B(9), fill=RED)
            yy += 11
            for ln in wrap(head, SERIF_B(14), 178, d)[:2]:
                d.text((x + 7, yy), ln, font=SERIF_B(14), fill=INK)
                yy += 15
            for ln in wrap(deck, SERIF(10), 178, d)[:2]:
                d.text((x + 7, yy), ln, font=SERIF(10), fill=(60, 60, 60))
                yy += 11
            d.text((x + 7, y0 + 118), src, font=SANS_B(8), fill=GREY)
            chip(d, x + 192 - 66, y0 + 116, tag, SANS_B(8), (255, 255, 255), tagcol)


BRIEFS = [
    ("LEBANON", "Grenade attack injures 3 soldiers (AJ)"),
    ("IRAN / US", "Vance meets Qatar, UAE on Iran outreach"),
    ("AFRICA / UN", "UN appeals $2.8bn as famine grips Horn"),
    ("SYRIA", "Damascus won't pay Assad-era debts"),
    ("CHINA / US", "China jails US researcher Min Zin"),
    ("HONG KONG", "Joshua Wong appeals 10-year sentence"),
    ("INDIA", "Parliament passes women's quota bills"),
    ("INDIA / SPORT", "Gagan Narang unopposed as IOA president"),
    ("INDIA / NATURE", "Cheetah has 4 cubs at Kuno; total 66"),
    ("INDIA / POLITICS", "Amarinder Singh back in Congress"),
    ("INDIA / TRAVEL", "SpiceJet suspends flights Dec 5-10"),
    ("PHILIPPINES", "Duterte blasts 'persecution' at trial"),
    ("UNITED KINGDOM", "Chancellor: £1.2bn miners' pension move"),
    ("UNITED STATES", "Trump loses bid to sell seized tanker"),
    ("INDIA / CRICKET", "Baroda, Andhra reach Mushtaq Ali final"),
    ("FRANCE", "Macron: firms must keep hiring the young"),
]


def map_briefs(d):
    y0, y1 = 808, 936
    # --- map (left) ---
    box(d, 16, y0, 314, y1 - y0, fill=(232, 240, 246), outline=(150, 150, 150), width=1)
    d.text((26, y0 + 4), "WHERE IT HAPPENED", font=SANS_B(11), fill=NAVY)
    d.text((26, y0 + 18), "Pins match stories 1-13", font=SANS(9), fill=GREY)
    mx, my, mw, mh = 26, y0 + 32, 294, 88
    # simplified continents
    d.polygon([(mx + 8, my + 20), (mx + 30, my + 6), (mx + 62, my + 10),
               (mx + 58, my + 34), (mx + 40, my + 52), (mx + 16, my + 44)], fill=TAN)
    d.polygon([(mx + 44, my + 56), (mx + 58, my + 54), (mx + 62, my + 72),
               (mx + 50, my + 84), (mx + 40, my + 70)], fill=TAN)
    d.polygon([(mx + 128, my + 8), (mx + 150, my + 4), (mx + 158, my + 22),
               (mx + 146, my + 34), (mx + 130, my + 26)], fill=TAN)
    d.polygon([(mx + 138, my + 36), (mx + 168, my + 30), (mx + 178, my + 52),
               (mx + 162, my + 74), (mx + 140, my + 62)], fill=TAN)
    d.polygon([(mx + 182, my + 10), (mx + 230, my + 4), (mx + 262, my + 16),
               (mx + 258, my + 40), (mx + 220, my + 48), (mx + 190, my + 30)], fill=TAN)
    d.polygon([(mx + 190, my + 52), (mx + 218, my + 48), (mx + 228, my + 62),
               (mx + 210, my + 76), (mx + 188, my + 68)], fill=TAN)
    d.polygon([(mx + 252, my + 66), (mx + 276, my + 62), (mx + 284, my + 76),
               (mx + 266, my + 84), (mx + 250, my + 78)], fill=TAN)
    pins = {1: (230, 30), 2: (56, 38), 3: (26, 34), 4: (64, 14), 5: (38, 30),
            6: (182, 8), 7: (254, 58), 8: (152, 12), 9: (172, 42),
            10: (224, 42), 11: (130, 30), 12: (50, 22), 13: (246, 20)}
    for n, (px, py) in pins.items():
        cx, cy = mx + px, my + py
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx, cy - 5), str(n), font=SANS_B(8), fill=(255, 255, 255), anchor="ma")
    # --- briefs (right) ---
    bx = 346
    d.text((bx, y0 + 4), "ALSO ON SATURDAY 5 DECEMBER", font=SANS_B(11), fill=NAVY)
    d.text((bx + 330, y0 + 4), "16 MORE SOURCED BRIEFS", font=SANS_B(11), fill=RED)
    colw = 326
    for i, (city, text) in enumerate(BRIEFS):
        col = i // 8
        row = i % 8
        x = bx + col * (colw + 10)
        yy = y0 + 22 + row * 13
        line = trunc(f"• {city} — {text}", SANS(9), colw, d)
        d.text((x, yy), line, font=SANS(9), fill=INK)


def date_check(d):
    y0, y1 = 936, 968
    box(d, 16, y0, 992, y1 - y0, fill=(255, 240, 240), outline=RED, width=1)
    txt = ("DATE CHECK — NOT 5 DECEMBER, LEFT OUT:  Kim returns home (4 Dec)  •  "
           "Hormuz tanker claim (4 Dec)  •  Gaza floods first wave (3 Dec)  •  "
           "Kyiv Wed toll 25 (2 Dec)  •  Nepal toll 5,366 (3 Dec)  •  Buffett dies (1 Dec)  •  "
           "Epstein bill (2 Dec)  •  China space test confirmed (1 Dec)")
    for i, ln in enumerate(wrap(txt, SANS(10), 972, d)):
        d.text((26, y0 + 4 + i * 13), ln, font=SANS(10), fill=(120, 20, 20))


def footer(d):
    y0 = 972
    d.text((32, y0), "Every story above happened or was first reported on Saturday 5 December 2026 "
           "(any time zone). Scenes are drawn, not photographs.",
           font=SERIF_I(11), fill=(70, 70, 70))
    d.text((32, y0 + 16), "Sources: Reuters, AP, BBC, WSJ, Al Jazeera, BLS, Chess.com, FIDE, RBI, TOI, "
           "CoinDesk, CNN, AFP, Cricbuzz, JagranJosh, Newsmriti, studmentor.",
           font=SANS(9), fill=GREY)
    d.text((32, y0 + 30), "HOW SURE:  CONFIRMED 2+ outlets  •  OFFICIAL on the record  •  "
           "REPORTED one outlet  •  CLAIM one side  •  TODAY scheduled",
           font=SANS_B(9), fill=GREY)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    numbers_band(d)
    timeline(d)
    hero(d)
    secondary(d)
    tier2(d)
    map_briefs(d)
    date_check(d)
    footer(d)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(out_dir) if out_dir else Path(__file__).resolve().parent / "out"
    base.mkdir(parents=True, exist_ok=True)
    img = build()
    path = base / "entry.png"
    img.save(path, format="PNG")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({path.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
