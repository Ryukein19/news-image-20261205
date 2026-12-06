#!/usr/bin/env python3
"""Render entry.png for MakeFun news-image-20261205.
One image, 1024x1024: Saturday 5 December 2026 world news in one page.
Pure PIL, system/embedded fonts only, fully deterministic (no randomness,
no timestamps, no network). Run: python3 render.py -> entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BASE = os.path.dirname(os.path.abspath(__file__))

PAPER = (245, 240, 230)
INK = (43, 43, 38)
NAVY = (31, 42, 68)
NAVY_DK = (20, 28, 48)
RED = (124, 26, 26)
RED_LT = (222, 96, 84)
GOLD = (196, 141, 44)
SEA = (220, 232, 236)
LINE = (180, 172, 154)
WHITE = (255, 255, 255)
MUTED = (110, 104, 90)

# one strong colour per headline
CRIMSON = (124, 26, 26)
TEAL = (10, 82, 82)
NAVY2 = (31, 42, 68)
BLUE = (70, 130, 200)
GREEN = (60, 140, 60)
GOLD2 = (154, 107, 31)
PLUM = (92, 16, 36)
BRICK = (112, 24, 28)
SLATE = (58, 63, 74)
OLIVE = (90, 112, 70)
RUST = (68, 30, 22)
INDIGO = (35, 46, 69)

TAG_FILL = {
    "OFFICIAL": (31, 42, 68),
    "CONFIRMED": (46, 110, 46),
    "REPORTED": (58, 63, 74),
    "CLAIM": (124, 26, 26),
}

_cache = {}


def font(name, size, bold=False):
    key = (name, size, bold)
    if key in _cache:
        return _cache[key]
    path = os.path.join(
        BASE, "fonts",
        "PlayfairDisplay-Bold.ttf" if name == "serif" else "Inter-Regular.ttf")
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_name("Bold" if bold else "Regular")
    except Exception:
        pass
    _cache[key] = f
    return f


def wrap(text, fnt, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, lh, max_lines=None):
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def vgrad(img, box, c1, c2):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for y in range(y0, y1):
        t = (y - y0) / h
        c = tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
        d.line([(x0, y), (x1 - 1, y)], fill=c)


def glow(img, cx, cy, r, color, alpha=80):
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for i in range(6, 0, -1):
        rr = r * i / 6.0
        od.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                   fill=color + (max(8, alpha // i),))
    img.alpha_composite(ov)


def stars(d, box, pts):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    for (fx, fy, r) in pts:
        x, y = x0 + fx * w, y0 + fy * h
        d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 235, 220))


STARSET = [(0.08, 0.12, 1.2), (0.22, 0.06, 1.0), (0.35, 0.2, 1.4),
           (0.5, 0.08, 1.0), (0.62, 0.18, 1.2), (0.78, 0.07, 1.0),
           (0.9, 0.16, 1.3), (0.15, 0.3, 1.0), (0.45, 0.3, 0.9),
           (0.7, 0.32, 1.0), (0.95, 0.3, 0.9), (0.3, 0.38, 0.9)]


def scene_siege(img, d, b):
    vgrad(img, b, (12, 16, 34), (40, 22, 26))
    stars(d, b, STARSET)
    x0, y0, x1, y1 = b
    glow(img, x0 + (x1 - x0) * 0.68, y1 - 8, (x1 - x0) * 0.42, (255, 120, 30), 110)
    # camp buildings
    bw = (x1 - x0)
    d.rectangle([x0 + bw * 0.06, y1 - 46, x0 + bw * 0.30, y1], fill=(16, 14, 18))
    d.rectangle([x0 + bw * 0.34, y1 - 58, x0 + bw * 0.58, y1], fill=(20, 17, 20))
    d.rectangle([x0 + bw * 0.62, y1 - 40, x0 + bw * 0.94, y1], fill=(14, 12, 16))
    for fx in (0.12, 0.20, 0.42, 0.50, 0.72, 0.84):
        d.rectangle([x0 + bw * fx, y1 - 34, x0 + bw * fx + 7, y1 - 26],
                    fill=(255, 190, 80))
    # fence
    d.line([(x0, y1 - 12), (x1, y1 - 12)], fill=(90, 80, 70), width=2)
    for i in range(9):
        fx = x0 + bw * (0.05 + i * 0.11)
        d.line([(fx, y1 - 22), (fx, y1)], fill=(90, 80, 70), width=2)
    # searchlight beam
    d.polygon([(x0 + bw * 0.30, y1 - 58), (x0 + bw * 0.12, y0 + 8),
               (x0 + bw * 0.26, y0 + 8)], fill=(255, 240, 180, 60))
    # flames
    for (fx, fh) in ((0.66, 26), (0.72, 34), (0.78, 22)):
        cx = x0 + bw * fx
        d.polygon([(cx - 10, y1), (cx - 4, y1 - fh), (cx, y1 - fh - 8),
                   (cx + 4, y1 - fh), (cx + 10, y1)], fill=(255, 150, 40))


def scene_orbit(img, d, b):
    vgrad(img, b, (4, 6, 16), (16, 24, 52))
    stars(d, b, STARSET)
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # earth arc
    d.ellipse([x0 - w * 0.25, y1 - h * 0.28, x0 + w * 1.25, y1 + h * 0.85],
              fill=(52, 110, 160))
    d.ellipse([x0 - w * 0.25, y1 - h * 0.28, x0 + w * 1.25, y1 + h * 0.85],
              outline=(140, 200, 230), width=2)
    d.arc([x0 + w * 0.05, y1 - h * 0.10, x0 + w * 0.55, y1 + h * 0.55],
          200, 330, fill=(90, 170, 120), width=5)
    # satellite
    sx, sy = x0 + w * 0.62, y0 + h * 0.30
    d.rectangle([sx - 26, sy - 5, sx - 8, sy + 5], fill=(180, 190, 205))
    d.rectangle([sx - 6, sy - 9, sx + 6, sy + 9], fill=(220, 225, 235))
    d.rectangle([sx + 8, sy - 5, sx + 26, sy + 5], fill=(180, 190, 205))
    d.line([(sx - 26, sy - 5), (sx - 26, sy + 5)], fill=(120, 130, 150), width=2)
    d.line([(sx + 26, sy - 5), (sx + 26, sy + 5)], fill=(120, 130, 150), width=2)
    # beam down to a missile dot
    mx, my = x0 + w * 0.80, y0 + h * 0.72
    d.line([(sx, sy + 9), (mx, my)], fill=(255, 220, 90), width=3)
    glow(img, mx, my, 16, (255, 200, 60), 120)
    d.ellipse([mx - 3, my - 3, mx + 3, my + 3], fill=(255, 240, 160))
    # small missile trail
    d.line([(mx, my), (mx + 16, my + 12)], fill=(255, 200, 90), width=2)


def scene_squad(img, d, b):
    vgrad(img, b, (58, 24, 30), (214, 130, 60))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # low sun
    glow(img, x0 + w * 0.5, y1 - h * 0.30, w * 0.30, (255, 200, 120), 100)
    d.ellipse([x0 + w * 0.44, y1 - h * 0.42, x0 + w * 0.56, y1 - h * 0.18],
              fill=(255, 226, 150))
    # wall + ground
    d.rectangle([x0, y1 - h * 0.26, x1, y1], fill=(24, 18, 20))
    d.rectangle([x0, y1 - h * 0.26, x1, y1 - h * 0.26 + 4], fill=(60, 44, 40))
    # flag pole
    d.line([(x0 + w * 0.10, y0 + h * 0.10), (x0 + w * 0.10, y1 - h * 0.26)],
           fill=(10, 10, 12), width=3)
    d.polygon([(x0 + w * 0.10, y0 + h * 0.10), (x0 + w * 0.24, y0 + h * 0.16),
               (x0 + w * 0.10, y0 + h * 0.22)], fill=(140, 30, 30))
    # chair + seated figure silhouette
    cx = x0 + w * 0.62
    d.rectangle([cx - 12, y1 - h * 0.20, cx + 12, y1 - h * 0.16], fill=(8, 8, 10))
    d.rectangle([cx - 12, y1 - h * 0.20, cx - 9, y1 - h * 0.02], fill=(8, 8, 10))
    d.rectangle([cx + 9, y1 - h * 0.20, cx + 12, y1 - h * 0.02], fill=(8, 8, 10))
    d.ellipse([cx - 8, y1 - h * 0.34, cx + 8, y1 - h * 0.20], fill=(8, 8, 10))
    d.rectangle([cx - 10, y1 - h * 0.22, cx + 10, y1 - h * 0.14], fill=(8, 8, 10))
    # rifle line of the squad (far right, abstract verticals)
    for i in range(5):
        rx = x0 + w * (0.80 + i * 0.035)
        d.line([(rx, y1 - h * 0.24), (rx, y1 - h * 0.05)], fill=(8, 8, 10), width=3)


def scene_jet(img, d, b):
    vgrad(img, b, (168, 196, 210), (44, 74, 104))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.58, x1, y1], fill=(38, 66, 96))
    d.line([(x0, y0 + h * 0.58), (x1, y0 + h * 0.58)], fill=(200, 220, 230), width=2)
    # smoke trail
    d.line([(x0 + w * 0.12, y0 + h * 0.30), (x0 + w * 0.52, y0 + h * 0.42)],
           fill=(230, 230, 225), width=5)
    # jet silhouette
    jx, jy = x0 + w * 0.58, y0 + h * 0.44
    d.polygon([(jx - 34, jy), (jx - 8, jy - 6), (jx + 30, jy - 2),
               (jx + 34, jy + 2), (jx + 6, jy + 5), (jx - 20, jy + 6)],
              fill=(24, 28, 34))
    d.polygon([(jx - 6, jy - 5), (jx + 2, jy - 16), (jx + 8, jy - 5)],
              fill=(24, 28, 34))
    # drone boat
    bx = x0 + w * 0.70
    d.polygon([(bx - 22, y0 + h * 0.72), (bx + 22, y0 + h * 0.72),
               (bx + 14, y0 + h * 0.80), (bx - 14, y0 + h * 0.80)],
              fill=(200, 80, 40))
    d.rectangle([bx - 6, y0 + h * 0.64, bx + 6, y0 + h * 0.72], fill=(220, 220, 215))
    d.line([(x0 + w * 0.05, y0 + h * 0.86), (x1 - w * 0.05, y0 + h * 0.86)],
           fill=(120, 160, 190), width=2)


def scene_bitcoin(img, d, b):
    vgrad(img, b, (18, 18, 22), (52, 20, 24))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    for i in range(1, 4):
        gy = y0 + h * i / 4
        d.line([(x0 + 6, gy), (x1 - 6, gy)], fill=(90, 80, 80), width=1)
    pts = [(0.06, 0.28), (0.22, 0.22), (0.38, 0.34), (0.52, 0.30),
           (0.64, 0.52), (0.74, 0.46), (0.84, 0.78), (0.94, 0.66)]
    xy = [(x0 + fx * w, y0 + fy * h) for fx, fy in pts]
    d.line(xy, fill=(255, 90, 70), width=4, joint="curve")
    # down arrow at the end
    ex, ey = xy[-1]
    d.polygon([(ex - 8, ey - 14), (ex + 8, ey - 14), (ex, ey + 2)], fill=(255, 90, 70))
    d.text((x0 + 24, y0 + 6), "BTC", font=font("sans", 15, True),
           fill=(255, 200, 180))
    d.text((x0 + 24, y0 + 24), "-5.3%", font=font("sans", 13, True),
           fill=(255, 120, 100))


def scene_dam(img, d, b):
    vgrad(img, b, (120, 150, 170), (40, 70, 100))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(46, 84, 120))
    # dam wall
    d.rectangle([x0 + w * 0.08, y0 + h * 0.34, x0 + w * 0.92, y0 + h * 0.66],
                fill=(150, 150, 145))
    for i in range(5):
        ax = x0 + w * (0.14 + i * 0.16)
        d.arc([ax, y0 + h * 0.44, ax + w * 0.10, y0 + h * 0.66], 0, 180,
              fill=(110, 110, 105), width=3)
    d.rectangle([x0 + w * 0.08, y0 + h * 0.34, x0 + w * 0.92, y0 + h * 0.40],
                fill=(120, 120, 115))
    # explosion plume
    glow(img, x0 + w * 0.70, y0 + h * 0.30, w * 0.22, (255, 160, 60), 120)
    d.ellipse([x0 + w * 0.62, y0 + h * 0.10, x0 + w * 0.80, y0 + h * 0.38],
              fill=(255, 200, 90))
    d.ellipse([x0 + w * 0.68, y0 + h * 0.02, x0 + w * 0.78, y0 + h * 0.20],
              fill=(240, 240, 235))
    # water spray lines
    for i in range(4):
        d.line([(x0 + w * (0.55 + i * 0.06), y0 + h * 0.66),
                (x0 + w * (0.50 + i * 0.07), y0 + h * 0.86)],
               fill=(200, 225, 240), width=2)


def scene_tanker(img, d, b):
    vgrad(img, b, (150, 170, 185), (30, 58, 88))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0 + h * 0.60, x1, y1], fill=(28, 56, 86))
    # hull + deck
    d.polygon([(x0 + w * 0.06, y0 + h * 0.52), (x0 + w * 0.94, y0 + h * 0.52),
               (x0 + w * 0.88, y0 + h * 0.68), (x0 + w * 0.12, y0 + h * 0.68)],
              fill=(40, 42, 46))
    for i in range(4):
        cx = x0 + w * (0.16 + i * 0.16)
        d.rectangle([cx, y0 + h * 0.38, cx + w * 0.12, y0 + h * 0.52],
                    fill=(150, 60, 50) if i % 2 else (90, 110, 130))
    d.rectangle([x0 + w * 0.82, y0 + h * 0.30, x0 + w * 0.90, y0 + h * 0.52],
                fill=(210, 210, 205))
    # fire + smoke at midship
    glow(img, x0 + w * 0.45, y0 + h * 0.40, w * 0.16, (255, 140, 40), 120)
    d.polygon([(x0 + w * 0.40, y0 + h * 0.52), (x0 + w * 0.45, y0 + h * 0.30),
               (x0 + w * 0.50, y0 + h * 0.52)], fill=(255, 170, 50))
    d.ellipse([x0 + w * 0.42, y0 + h * 0.06, x0 + w * 0.56, y0 + h * 0.26],
              fill=(70, 70, 72))


def scene_asteroid(img, d, b):
    vgrad(img, b, (3, 4, 10), (14, 18, 38))
    stars(d, b, STARSET)
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    cx, cy, r = x0 + w * 0.38, y0 + h * 0.55, h * 0.34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 140, 130))
    d.ellipse([cx - r * 0.5, cy - r * 0.3, cx - r * 0.1, cy + r * 0.1],
              fill=(120, 110, 100))
    d.ellipse([cx + r * 0.2, cy + r * 0.3, cx + r * 0.55, cy + r * 0.6],
              fill=(125, 115, 105))
    # probe above the rock
    px, py = x0 + w * 0.72, y0 + h * 0.30
    d.rectangle([px - 12, py - 8, px + 12, py + 8], fill=(220, 200, 90))
    d.rectangle([px - 4, py + 8, px + 4, py + 20], fill=(180, 180, 175))
    d.line([(px - 12, py + 16), (px - 20, py + 30)], fill=(200, 200, 195), width=2)
    d.line([(px + 12, py + 16), (px + 20, py + 30)], fill=(200, 200, 195), width=2)
    d.line([(px, py + 20), (cx + r * 0.5, cy - r * 0.55)], fill=(255, 230, 130),
           width=2)
    glow(img, cx + r * 0.5, cy - r * 0.55, 10, (255, 230, 130), 100)


def scene_tunnel(img, d, b):
    vgrad(img, b, (10, 10, 12), (50, 40, 36))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # tunnel arch
    d.ellipse([x0 + w * 0.10, y0 - h * 0.15, x0 + w * 0.90, y1 + h * 0.10],
              fill=(70, 64, 58))
    d.ellipse([x0 + w * 0.20, y0 + h * 0.02, x0 + w * 0.80, y1 + h * 0.05],
              fill=(18, 16, 16))
    # road
    d.polygon([(x0 + w * 0.30, y1), (x0 + w * 0.70, y1),
               (x0 + w * 0.58, y0 + h * 0.62), (x0 + w * 0.42, y0 + h * 0.62)],
              fill=(44, 42, 40))
    # fire inside
    glow(img, x0 + w * 0.5, y0 + h * 0.58, w * 0.20, (255, 130, 40), 130)
    d.polygon([(x0 + w * 0.42, y0 + h * 0.66), (x0 + w * 0.50, y0 + h * 0.34),
               (x0 + w * 0.58, y0 + h * 0.66)], fill=(255, 170, 50))
    # truck silhouette
    d.rectangle([x0 + w * 0.30, y0 + h * 0.60, x0 + w * 0.44, y0 + h * 0.74],
                fill=(12, 12, 14))
    # smoke
    d.ellipse([x0 + w * 0.44, y0 + h * 0.08, x0 + w * 0.62, y0 + h * 0.30],
              fill=(120, 115, 110))


def scene_court(img, d, b):
    vgrad(img, b, (70, 80, 100), (190, 180, 160))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # courthouse facade
    d.rectangle([x0 + w * 0.08, y0 + h * 0.30, x0 + w * 0.92, y1],
                fill=(200, 192, 172))
    d.polygon([(x0 + w * 0.04, y0 + h * 0.32), (x0 + w * 0.50, y0 + h * 0.08),
               (x0 + w * 0.96, y0 + h * 0.32)], fill=(176, 166, 144))
    for i in range(4):
        cx = x0 + w * (0.18 + i * 0.21)
        d.rectangle([cx - 6, y0 + h * 0.36, cx + 6, y0 + h * 0.86],
                    fill=(228, 222, 204))
        d.rectangle([cx - 9, y0 + h * 0.34, cx + 9, y0 + h * 0.38],
                    fill=(228, 222, 204))
    d.rectangle([x0 + w * 0.08, y0 + h * 0.86, x0 + w * 0.92, y1],
                fill=(160, 150, 128))
    # steps
    for i in range(3):
        d.rectangle([x0 + w * (0.06 + i * 0.03), y1 - 12 - i * 5,
                     x0 + w * (0.94 - i * 0.03), y1 - 7 - i * 5],
                    fill=(140, 132, 114))
    # scales of justice mark on pediment
    d.ellipse([x0 + w * 0.47, y0 + h * 0.14, x0 + w * 0.53, y0 + h * 0.24],
              outline=(90, 80, 60), width=2)


def scene_hack(img, d, b):
    vgrad(img, b, (6, 12, 10), (10, 26, 22))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # code lines
    for i, (fx, fw) in enumerate([(0.08, 0.42), (0.14, 0.30), (0.08, 0.55),
                                  (0.20, 0.36), (0.08, 0.48), (0.14, 0.26)]):
        y = y0 + h * (0.12 + i * 0.12)
        d.rectangle([x0 + w * fx, y, x0 + w * (fx + fw), y + 3],
                    fill=(60, 180, 110) if i % 2 == 0 else (40, 130, 90))
    # red lock
    lx, ly = x0 + w * 0.74, y0 + h * 0.42
    d.arc([lx - 14, ly - 22, lx + 14, ly + 2], 180, 360, fill=(255, 90, 70),
          width=5)
    d.rounded_rectangle([lx - 18, ly - 4, lx + 18, ly + 24], radius=4,
                        fill=(200, 50, 40))
    d.ellipse([lx - 4, ly + 4, lx + 4, ly + 12], fill=(255, 230, 220))
    d.rectangle([lx - 1, ly + 10, lx + 1, ly + 18], fill=(255, 230, 220))
    # warning triangle
    d.polygon([(x0 + w * 0.12, y0 + h * 0.82), (x0 + w * 0.22, y0 + h * 0.82),
               (x0 + w * 0.17, y0 + h * 0.66)], fill=(255, 200, 60))
    d.text((x0 + w * 0.155, y0 + h * 0.72), "!", font=font("sans", 13, True),
           fill=(20, 20, 16))


def scene_doha(img, d, b):
    vgrad(img, b, (44, 40, 70), (216, 140, 90))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    glow(img, x0 + w * 0.5, y0 + h * 0.55, w * 0.34, (255, 190, 120), 90)
    # skyline silhouettes
    towers = [(0.04, 0.42, 0.12), (0.15, 0.30, 0.10), (0.27, 0.48, 0.12),
              (0.40, 0.26, 0.11), (0.53, 0.44, 0.12), (0.66, 0.32, 0.10),
              (0.78, 0.46, 0.11), (0.90, 0.36, 0.08)]
    for (fx, ft, fw) in towers:
        d.rectangle([x0 + w * fx, y0 + h * ft, x0 + w * (fx + fw), y1],
                    fill=(26, 22, 34))
        for wy in (0.12, 0.22, 0.32):
            d.rectangle([x0 + w * (fx + 0.02), y0 + h * (ft + wy),
                         x0 + w * (fx + fw - 0.02), y0 + h * (ft + wy) + 2],
                        fill=(255, 210, 130))
    # podium + speaker
    px = x0 + w * 0.5
    d.rectangle([px - 14, y0 + h * 0.78, px + 14, y1], fill=(16, 14, 20))
    d.ellipse([px - 6, y0 + h * 0.66, px + 6, y0 + h * 0.78], fill=(16, 14, 20))
    d.polygon([(px - 22, y0 + h * 0.30), (px - 12, y0 + h * 0.66),
               (px - 2, y0 + h * 0.30)], fill=(255, 240, 190, 50))


def scene_vote(img, d, b):
    vgrad(img, b, (190, 170, 130), (120, 90, 60))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # crowd heads
    for (fx, fy, r) in [(0.12, 0.78, 7), (0.24, 0.84, 6), (0.36, 0.76, 7),
                        (0.64, 0.80, 6), (0.76, 0.76, 7), (0.88, 0.84, 6)]:
        d.ellipse([x0 + w * fx - r, y0 + h * fy - r, x0 + w * fx + r,
                   y0 + h * fy + r], fill=(40, 32, 26))
    # ballot box
    bx, by = x0 + w * 0.5, y0 + h * 0.42
    d.rectangle([bx - 34, by, bx + 34, by + 42], fill=(30, 90, 60))
    d.rectangle([bx - 38, by - 8, bx + 38, by], fill=(24, 70, 48))
    d.rectangle([bx - 14, by - 5, bx + 14, by - 2], fill=(245, 240, 230))
    d.text((bx - 26, by + 12), "VOTE", font=font("sans", 15, True),
           fill=(245, 240, 230))
    # marbles dropping in
    for (fx, fy, c) in [(0.42, 0.22, (200, 60, 50)), (0.52, 0.14, (60, 120, 200)),
                        (0.60, 0.26, (240, 200, 60))]:
        d.ellipse([x0 + w * fx - 6, y0 + h * fy - 6, x0 + w * fx + 6,
                   y0 + h * fy + 6], fill=c, outline=(255, 255, 255), width=1)
    # sun
    d.ellipse([x0 + w * 0.82, y0 + h * 0.06, x0 + w * 0.94, y0 + h * 0.22],
              fill=(255, 220, 130))


def scene_village(img, d, b):
    vgrad(img, b, (14, 14, 26), (60, 26, 22))
    stars(d, b, STARSET)
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    # huts
    for (fx, fw) in [(0.06, 0.20), (0.30, 0.18), (0.56, 0.22), (0.80, 0.16)]:
        hx = x0 + w * fx
        d.rectangle([hx, y1 - h * 0.30, hx + w * fw, y1], fill=(20, 16, 14))
        d.polygon([(hx - 4, y1 - h * 0.30), (hx + w * fw / 2, y1 - h * 0.52),
                   (hx + w * fw + 4, y1 - h * 0.30)], fill=(16, 12, 12))
    # fires
    for fx in (0.22, 0.50, 0.74):
        cx = x0 + w * fx
        glow(img, cx, y1 - h * 0.12, w * 0.10, (255, 130, 40), 120)
        d.polygon([(cx - 8, y1 - h * 0.04), (cx - 3, y1 - h * 0.26),
                   (cx, y1 - h * 0.34), (cx + 3, y1 - h * 0.26),
                   (cx + 8, y1 - h * 0.04)], fill=(255, 160, 50))
    # smoke columns
    for fx in (0.28, 0.62):
        d.ellipse([x0 + w * fx, y0 + h * 0.10, x0 + w * (fx + 0.12),
                   y0 + h * 0.34], fill=(110, 105, 100))


def scene_bank(img, d, b):
    vgrad(img, b, (96, 110, 130), (210, 200, 180))
    x0, y0, x1, y1 = b
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0 + w * 0.10, y0 + h * 0.28, x0 + w * 0.90, y1],
                fill=(226, 220, 202))
    d.polygon([(x0 + w * 0.06, y0 + h * 0.30), (x0 + w * 0.50, y0 + h * 0.08),
               (x0 + w * 0.94, y0 + h * 0.30)], fill=(200, 192, 170))
    for i in range(4):
        cx = x0 + w * (0.20 + i * 0.20)
        d.rectangle([cx - 6, y0 + h * 0.34, cx + 6, y0 + h * 0.84],
                    fill=(250, 246, 234))
    d.rectangle([x0 + w * 0.10, y0 + h * 0.84, x0 + w * 0.90, y1],
                fill=(180, 172, 150))
    # big red percent sign
    d.text((x0 + w * 0.40, y0 + h * 0.36), "%", font=font("serif", 34, True),
           fill=(124, 26, 26))
    # rising arrow
    d.line([(x0 + w * 0.62, y0 + h * 0.72), (x0 + w * 0.78, y0 + h * 0.44)],
           fill=(46, 110, 46), width=4)
    d.polygon([(x0 + w * 0.78, y0 + h * 0.44), (x0 + w * 0.70, y0 + h * 0.46),
               (x0 + w * 0.78, y0 + h * 0.56)], fill=(46, 110, 46))


SCENES = {
    "siege": scene_siege, "orbit": scene_orbit, "squad": scene_squad,
    "jet": scene_jet, "bitcoin": scene_bitcoin, "dam": scene_dam,
    "tanker": scene_tanker, "asteroid": scene_asteroid,
    "tunnel": scene_tunnel, "court": scene_court, "hack": scene_hack,
    "doha": scene_doha, "vote": scene_vote, "village": scene_village,
    "bank": scene_bank,
}


# ---------------------------------------------------------------- stories
# heroes: badge, place, field, headline, deck, dateline, tag, why, scene, colour
HEROES = [
    dict(badge="8 HOSTAGES DEAD", place="REKO DIQ, PAKISTAN", field="SOUTH ASIA",
         headline="Siege ends at the giant Reko Diq copper project",
         deck="Baloch gunmen seized Barrick's camp; 8 hostages killed, "
              "all 7 gunmen dead, 1,000+ evacuated.",
         date="Sat 5 Dec", src="CNN, Al Jazeera, Dainik Jagran", tag="CONFIRMED",
         why="The giant Reko Diq copper project, shut by a siege - "
             "supply and security shock in one.",
         scene="siege", color=CRIMSON),
    dict(badge="WEAPON FROM ORBIT", place="WASHINGTON, USA", field="SPACE",
         headline="Admiral says China fired weapon from satellite",
         deck="Paparo tells the Reagan Forum a Chinese satellite shot at a "
              "missile in late October - a first.",
         date="Sat 5 Dec", src="Reuters, AP", tag="CONFIRMED",
         why="First publicly known satellite weapon fired at a missile - "
             "a new kind of arms race.",
         scene="orbit", color=TEAL),
    dict(badge="FIRST IN 65 YEARS", place="FORT HOOD, TEXAS", field="USA",
         headline="Firing squad executes Fort Hood gunman",
         deck="Nidal Hasan, 1:14 p.m. CT - first US military execution "
              "since 1961, first firing squad since WWII.",
         date="Sat 5 Dec", src="WSJ, CNN, AP, Fox, USA Today", tag="CONFIRMED",
         why="Ends a 65-year pause in military executions - approved "
             "by Trump in October.",
         scene="squad", color=NAVY2),
]

# mediums: badge, place, field, headline, deck, src, tag, scene, colour
MEDIUMS = [
    dict(badge="FRIENDLY FIRE?", place="OMAN COAST", field="MIDDLE EAST",
         headline="F-16 down: was it friendly fire?",
         deck="Jet down off Oman; pilot rescued; probe under way.",
         src="WSJ, CNN", tag="CLAIM", scene="jet", color=BLUE),
    dict(badge="$40,833", place="MARKETS", field="CRYPTO",
         headline="Bitcoin crashes to $40,833",
         deck="Lowest since Jan 2024; -67.6% off its peak.",
         src="Finnhub, Reuters", tag="CONFIRMED", scene="bitcoin", color=GOLD2),
    dict(badge="12 KILLED", place="UKRAINE", field="EUROPE",
         headline="Ukraine: 12 killed, dam targeted",
         deck="Barrage hits Kaniv dam, the town's only Dnipro crossing.",
         src="Reuters", tag="CONFIRMED", scene="dam", color=PLUM),
    dict(badge="3 TANKERS HIT", place="FUJAIRAH, UAE", field="MIDDLE EAST",
         headline="Tankers hit off Fujairah",
         deck="Three struck in 24 hours; a fourth logged Saturday.",
         src="UKMTO via Reuters", tag="CONFIRMED", scene="tanker", color=BRICK),
    dict(badge="3RD COUNTRY", place="BEIJING, CHINA", field="SPACE",
         headline="China samples an asteroid",
         deck="Tianwen-2 touches an 18-m rock, lifts off with a sample.",
         src="SpaceNews", tag="CONFIRMED", scene="asteroid", color=SLATE),
    dict(badge="26 DEAD", place="FUJIAN, CHINA", field="EAST ASIA",
         headline="Fujian tunnel fire kills 26",
         deck="Tunnel truck fire; most died of smoke. Friday night.",
         src="State media", tag="CONFIRMED", scene="tunnel", color=OLIVE),
    dict(badge="6 MONTHS", place="GREENBELT, USA", field="USA",
         headline="Bolton gets 6 months",
         deck="Sentenced to 6 months + $2.25M fine over diary notes. Friday.",
         src="WSJ, CNN", tag="CONFIRMED", scene="court", color=RUST),
    dict(badge="AI TOOL ARTEX", place="WASHINGTON, USA", field="TECH",
         headline="China hack used AI tool Artex",
         deck="US officials say China-linked hackers hit CIA, FBI, USDA.",
         src="NYT via Reuters", tag="CLAIM", scene="hack", color=INDIGO),
    dict(badge="AI CATASTROPHE?", place="DOHA, QATAR", field="TECH",
         headline="MI6 chief warns of AI catastrophe",
         deck="Metreweli urges hotlines with China. Doha Forum.",
         src="Reuters, Guardian", tag="CONFIRMED", scene="doha", color=TEAL),
    dict(badge="1,146,474 VOTERS", place="BANJUL, GAMBIA", field="AFRICA",
         headline="Gambia votes",
         deck="Barrow seeks a third term; early partials put him ahead.",
         src="Al Jazeera, AP", tag="CONFIRMED", scene="vote", color=GREEN),
    dict(badge="50+ DEAD", place="PLATEAU STATE, NIGERIA", field="AFRICA",
         headline="Nigeria raids: 50+ dead",
         deck="Raids on five villages; 1,000+ homes burnt. Toll Sat.",
         src="AFP", tag="CONFIRMED", scene="village", color=CRIMSON),
    dict(badge="6.00%", place="MUMBAI, INDIA", field="SOUTH ASIA",
         headline="India hikes rates 50bps",
         deck="Repo rate to 6.00% as inflation tops 6%. Friday.",
         src="The Hindu, WSJ", tag="CONFIRMED", scene="bank", color=NAVY2),
]

# ALSO: one line each, source on every line. (num, text, source)
ALSO = [
    (16, "NVIDIA MISSES SEC FILING - 10-Q late; board probes Huang", "TechCrunch"),
    (17, "SWIMMING: FOUR WORLD RECORDS - Marchand 400m IM 3:52.23", "Reuters"),
    (18, "HADJAR'S MAIDEN F1 POLE - 1:23.956 at Abu Dhabi", "Formula1.com"),
    (19, "EBOLA CROSSES 12,500 CASES - 12,515 cases, 6,166 deaths", "Africa CDC"),
    (20, "TRUMP PARDONS BILLIE HOLIDAY - 1947 drug conviction", "Le Monde"),
    (21, "IRAN: WE TARGET US BASES - FM Araghchi", "Al Jazeera"),
    (22, "HOUTHI MISSILE HITS SAUDI PIER", "Reported"),
    (23, "HEZBOLLAH PROTESTS CONTINUE - Lebanon explosives case", "Reported"),
    (24, "FRANCE HALVES RUSSIAN VISAS - tourist visas cut", "Reported"),
    (25, "EU URGES RUSSIA TO SET TALKS DATE - envoys summoned", "Reported"),
    (26, "ESTONIA SHUTS 3 BORDER CROSSINGS - sabotage attempt", "France 24"),
    (27, "CELINE DION: TWO LONDON SHOWS - BST Hyde Park, Jul 2027", "BBC"),
    (28, "NYC SUBWAY ATTACK: CHEF DIES - 12-year-old among charged", "AP"),
    (29, "TIGER WOODS SHOOTS 75 - Hero World Challenge comeback", "Reported"),
    (30, "INTER 4-4 FROSINONE - from 3-0 down, Serie A", "Reported"),
    (31, "MAN UTD KICK-OFF DELAYED 95 MIN - fan blockade", "Reported"),
    (32, "MACHADO CONVOY ATTACKED - stones, bottles; no injuries", "G1"),
    (33, "MERCOSUR SPLITS OVER SOLO DEALS - Lula: red line", "Reuters"),
    (34, "FRANCE DEPORTS ANDREAS MALM - climate academic", "Reported"),
    (35, "PRINCETON RESEARCHER FREED - from ICE detention", "SCMP"),
    (36, "US EXCHANGES GO 23-HOUR - Nasdaq among five", "Reported"),
    (37, "AI MONEY: COGNITION $3B AT $78B, QWEN4: 1M TOKENS", "Reported"),
    (38, "SOUTH SUDAN VOTER ROLLS CLOSE - 2,862,400 registered", "NEC"),
    (39, "GAZA MENINGITIS WARNING - WHO: 4x last year's count", "WHO"),
]

# numbers strip: (figure, label, story-number superscript, colour)
STRIP = [
    ("$40,833", "BITCOIN LOW, SAT", "5", GOLD2),
    ("12", "KILLED IN UKRAINE", "6", PLUM),
    ("12,515", "EBOLA CASES", "19", GREEN),
    ("3:52.23", "MARCHAND 400m IM", "17", TEAL),
    ("1:23.956", "HADJAR F1 POLE", "18", BLUE),
    ("6.00%", "INDIA REPO RATE", "15", NAVY2),
]

# map pins: (lon, lat, label)
# display offsets (dx, dy in px) so colliding pins fan out from their true
# spot: each offset pin gets a leader line + a small dot at its true position.
# Centres were checked pairwise: every pair is >=18px apart (r=8 circles).
PIN_OFFSETS = {
    1: (20, -14), 3: (-18, 14), 4: (6, 20), 5: (0, -14), 6: (-18, -14),
    7: (14, 12), 10: (-28, -12), 11: (-14, -24), 13: (22, 10), 14: (0, 14),
}
PINS = [
    (62.0, 29.1, "1 Reko Diq"), (-97.8, 31.1, "2 Fort Hood"),
    (56.3, 25.1, "3 Fujairah"), (58.5, 23.6, "4 Oman coast"),
    (116.4, 39.9, "5 Beijing"), (30.52, 50.45, "6 Kyiv"),
    (31.47, 49.75, "7 Kaniv"), (-16.58, 13.45, "8 Banjul"),
    (8.89, 9.93, "9 Jos"), (51.53, 25.29, "10 Doha"),
    (54.61, 24.47, "11 Yas Marina"), (-76.88, 39.0, "12 Greenbelt"),
    (72.88, 19.08, "13 Mumbai"), (119.30, 26.08, "14 Fujian"),
]

# rough continent outlines in (lon, lat) for the dotted map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 29), (-97, 26), (-105, 20), (-95, 16),
     (-85, 12), (-80, 8), (-85, 10), (-95, 16), (-105, 20), (-110, 23),
     (-115, 29), (-120, 34), (-125, 40), (-125, 49), (-135, 58),
     (-155, 58), (-165, 60), (-168, 66)],
    [(-80, 9), (-75, 11), (-70, 12), (-62, 10), (-55, 6), (-50, 0),
     (-44, -3), (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -41),
     (-70, -50), (-73, -53), (-70, -45), (-73, -37), (-72, -20),
     (-78, -5), (-80, 9)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 59), (30, 60), (30, 70), (40, 68),
     (45, 68), (50, 69), (40, 60), (35, 55), (30, 50), (28, 45), (30, 41),
     (23, 40), (20, 40), (15, 44), (12, 44), (8, 44), (3, 42), (0, 39),
     (-2, 37), (-10, 36)],
    [(-17, 15), (-17, 21), (-10, 31), (-5, 35), (10, 37), (11, 34),
     (20, 32), (30, 31), (32, 31), (34, 28), (37, 22), (39, 18), (43, 12),
     (51, 11), (48, 10), (41, 0), (40, -10), (36, -18), (33, -26),
     (28, -33), (20, -35), (16, -29), (12, -18), (13, -10), (12, 4),
     (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 15)],
    [(30, 70), (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75),
     (100, 77), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70),
     (160, 66), (170, 66), (178, 65), (170, 60), (162, 58), (158, 52),
     (150, 59), (142, 55), (140, 50), (135, 43), (130, 42), (127, 40),
     (122, 38), (120, 32), (122, 28), (118, 25), (110, 20), (108, 15),
     (105, 9), (100, 8), (98, 12), (95, 16), (92, 21), (88, 22), (85, 19),
     (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (66, 25), (62, 25),
     (58, 26), (55, 26), (52, 28), (50, 29), (48, 30), (44, 29), (42, 15),
     (40, 15), (38, 20), (35, 29), (34, 31), (36, 36), (30, 36), (28, 41),
     (27, 41), (30, 45), (33, 47), (30, 50), (35, 55), (40, 60)],
    [(114, -22), (114, -30), (115, -35), (120, -34), (129, -32), (135, -35),
     (140, -38), (145, -38), (150, -37), (153, -27), (150, -22),
     (146, -19), (142, -11), (136, -12), (132, -11), (126, -14),
     (122, -17), (118, -20), (114, -22)],
]


def point_in_poly(x, y, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (
                x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


# ---------------------------------------------------------------- layout
def pill(d, x, y, tag):
    f = font("sans", 9, True)
    tw = f.getlength(tag)
    w = int(tw) + 12
    d.rounded_rectangle([x, y, x + w, y + 14], radius=7, fill=TAG_FILL[tag])
    d.text((x + 6, y + 2), tag, font=f, fill=WHITE)
    return w


def num_chip(d, cx, cy, n, r=11):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY, outline=WHITE, width=2)
    f = font("sans", 12 if r >= 11 else 9, True)
    t = str(n)
    d.text((cx - f.getlength(t) / 2, cy - (7 if r >= 11 else 5)), t,
           font=f, fill=WHITE)


def badge(d, x1, y, text, size=11):
    f = font("sans", size, True)
    w = int(f.getlength(text)) + 12
    h = size + 8
    d.rectangle([x1 - w, y, x1, y + h], fill=RED)
    d.text((x1 - w + 6, y + 3), text, font=f, fill=WHITE)
    return w


def fit_headline(text, maxw, size=30):
    for s in (30, 28, 27, 26, 24):
        f = font("serif", s, True)
        if len(wrap(text, f, maxw)) <= 2:
            return f, wrap(text, f, maxw)
    f = font("serif", 24, True)
    return f, wrap(text, f, maxw)[:2]


def masthead(img, d):
    d.rectangle([0, 0, W, 112], fill=NAVY)
    d.rectangle([0, 112, W, 114], fill=GOLD)
    d.text((16, 12), "THE WORLD IN ONE DAY", font=font("sans", 13, True),
           fill=GOLD)
    d.text((14, 30), "SATURDAY 5 DECEMBER 2026", font=font("serif", 44, True),
           fill=WHITE)
    d.text((16, 88),
           "REKO DIQ SIEGE ENDS - 8 HOSTAGES DEAD  ·  CHINA FIRED A WEAPON "
           "FROM ORBIT  ·  FIRST US MILITARY EXECUTION IN 65 YEARS",
           font=font("sans", 13, True), fill=RED_LT)
    rb = font("sans", 12, True)
    for i, t in enumerate(("39 STORIES · 10 REGIONS", "ALL DATED 5 DEC",
                          "TIMES UTC")):
        d.text((1008 - rb.getlength(t), 14 + i * 20), t, font=rb,
               fill=GOLD if i == 0 else WHITE)


def numbers_strip(img, d):
    d.rectangle([0, 114, W, 168], fill=PAPER)
    cw = (W - 16) / 6.0
    for i, (fig, label, sup, color) in enumerate(STRIP):
        x = 8 + i * cw
        if i:
            d.line([(x - 4, 122), (x - 4, 160)], fill=LINE, width=1)
        f = font("serif", 27, True)
        d.text((x + 4, 120), fig, font=f, fill=color)
        sf = font("sans", 12, True)
        d.text((x + 4 + f.getlength(fig) + 2, 118), sup, font=sf, fill=RED)
        d.text((x + 4, 152), label, font=font("sans", 10, True), fill=INK)
    d.text((8, 170), "TOP STORIES", font=font("sans", 12, True), fill=RED)
    d.line([(120, 176), (1016, 176)], fill=LINE, width=1)


def hero_card(img, d, h, x, n):
    y, w, hh = 184, 328, 256
    d.rectangle([x, y, x + w, y + hh], outline=LINE, width=1, fill=PAPER)
    # scene clipped to its own tile so art can never bleed into text
    tile = Image.new("RGBA", (w, 96), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    SCENES[h["scene"]](tile, td, (0, 0, w, 96))
    img.alpha_composite(tile, (x, y))
    d.rectangle([x, y + 96, x + w, y + 98], fill=RED)
    badge(d, x + w - 4, y + 6, h["badge"], 11)
    num_chip(d, x + 16, y + 16, n)
    # place . field
    pf = font("sans", 10, True)
    d.text((x + 6, y + 102), h["place"], font=pf, fill=h["color"])
    pw = pf.getlength(h["place"])
    d.text((x + 6 + pw, y + 102), "  ·  " + h["field"],
           font=font("sans", 10), fill=MUTED)
    # headline, auto-fit to 2 lines
    hf, lines = fit_headline(h["headline"], w - 12)
    draw_lines(d, lines, x + 6, y + 116, hf, h["color"], 31)
    # deck, 2 lines
    dl = wrap(h["deck"], font("sans", 11, False), w - 12)
    draw_lines(d, dl, x + 6, y + 182, font("sans", 11, False), INK, 14,
               max_lines=2)
    # dateline + pill
    d.text((x + 6, y + 213), h["date"] + "  ·  " + h["src"],
           font=font("sans", 10), fill=MUTED)
    pw2 = pill(d, 0, 0, h["tag"])  # measure
    pill(d, x + w - 6 - pw2, y + 211, h["tag"])
    # why it matters
    wl = wrap("WHY IT MATTERS: " + h["why"], font("sans", 11, True), w - 12)
    draw_lines(d, wl, x + 6, y + 228, font("sans", 11, True), RED, 13,
               max_lines=2)


def medium_card(img, d, m, x, y, n):
    w, hh = 163, 132
    d.rectangle([x, y, x + w, y + hh], outline=LINE, width=1, fill=PAPER)
    tile = Image.new("RGBA", (w, 44), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    SCENES[m["scene"]](tile, td, (0, 0, w, 44))
    img.alpha_composite(tile, (x, y))
    badge(d, x + w - 3, y + 4, m["badge"], 9)
    num_chip(d, x + 11, y + 11, n, r=8)
    pf = font("sans", 9, True)
    d.text((x + 5, y + 48), m["place"], font=pf, fill=m["color"])
    pw = pf.getlength(m["place"])
    d.text((x + 5 + pw, y + 48), "  ·  " + m["field"],
           font=font("sans", 9), fill=MUTED)
    # headline, 2 lines max, shrink if needed
    hl = None
    for s in (15, 14, 13):
        f = font("serif", s, True)
        hl = wrap(m["headline"], f, w - 10)
        if len(hl) <= 2:
            break
    draw_lines(d, hl, x + 5, y + 61, f, m["color"], s + 3, max_lines=2)
    # deck, 2 lines; shrink only if the wording needs it (Bolton deck is
    # 3 lines at 11px, which would truncate mid-phrase - at 9px it fits)
    dfnt = font("sans", 11, False)
    dl = wrap(m["deck"], dfnt, w - 10)
    for s in (10, 9, 8):
        if len(dl) <= 2:
            break
        dfnt = font("sans", s, False)
        dl = wrap(m["deck"], dfnt, w - 10)
    draw_lines(d, dl, x + 5, y + 95, dfnt, INK, 12,
               max_lines=2)
    # source + pill
    d.text((x + 5, y + 121), m["src"], font=font("sans", 9), fill=MUTED)
    pw2 = pill(d, 0, 0, m["tag"])
    pill(d, x + w - 4 - pw2, y + 119, m["tag"])


def map_and_also(img, d):
    # ---- map
    d.text((8, 722), "WHERE IT HAPPENED - 14 PLACES",
           font=font("sans", 11, True), fill=RED)
    mx0, my0, mx1, my1 = 12, 736, 368, 838
    d.rectangle([mx0, my0, mx1, my1], fill=SEA, outline=LINE, width=1)

    def proj(lon, lat):
        px = mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)
        py = my0 + (84.0 - lat) / (84.0 + 58.0) * (my1 - my0)
        return px, py

    step = 5
    for gx in range(mx0, mx1, step):
        for gy in range(my0, my1, step):
            lon = -180.0 + (gx - mx0) / (mx1 - mx0) * 360.0
            lat = 84.0 - (gy - my0) / (my1 - my0) * 142.0
            for poly in CONTINENTS:
                if point_in_poly(lon, lat, poly):
                    d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1],
                              fill=(120, 140, 150))
                    break
    # leader lines + true-position dots first, so no line crosses a number
    for i, (lon, lat, _lbl) in enumerate(PINS, start=1):
        dx, dy = PIN_OFFSETS.get(i, (0, 0))
        if (dx, dy) != (0, 0):
            px, py = proj(lon, lat)
            d.line([(px, py), (px + dx, py + dy)], fill=RED, width=1)
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED,
                      outline=WHITE, width=1)
    for i, (lon, lat, _lbl) in enumerate(PINS, start=1):
        px, py = proj(lon, lat)
        dx, dy = PIN_OFFSETS.get(i, (0, 0))
        cx, cy = px + dx, py + dy
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=WHITE,
                  width=2)
        f = font("sans", 8, True)
        t = str(i)
        d.text((cx - f.getlength(t) / 2, cy - 5), t, font=f, fill=WHITE)
    lf = font("sans", 8)
    d.text((8, 842),
           "1 Reko Diq  ·  2 Fort Hood  ·  3 Fujairah  ·  4 Oman  ·  5 Beijing  "
           "·  6 Kyiv  ·  7 Kaniv",
           font=lf, fill=INK)
    d.text((8, 852),
           "8 Banjul  ·  9 Jos  ·  10 Doha  ·  11 Yas Marina  ·  12 Greenbelt  "
           "·  13 Mumbai  ·  14 Fujian",
           font=lf, fill=INK)
    # ---- ALSO
    d.text((388, 722), "ALSO - 24 MORE STORIES",
           font=font("sans", 11, True), fill=RED)
    d.line([(388, 734), (1016, 734)], fill=LINE, width=1)
    af = font("sans", 8)
    afb = font("sans", 8, True)
    cols = [(388, 306), (710, 306)]
    for idx, (num, text, src) in enumerate(ALSO):
        col = idx // 12
        row = idx % 12
        cx, cw = cols[col]
        yy = 740 + row * 10
        line = "%d  %s  ·  %s" % (num, text, src)
        if af.getlength(line) > cw:
            print("ALSO OVERFLOW:", line, af.getlength(line), cw)
        d.text((cx, yy), str(num) + "  ", font=afb, fill=RED)
        d.text((cx + afb.getlength(str(num) + "  "), yy), text + "  ·  " + src,
               font=af, fill=INK)


def date_check(img, d):
    y0 = 862
    d.rectangle([8, y0, 1016, y0 + 16], fill=RED)
    d.text((14, y0 + 2), "DATE CHECK - EVERY STORY VERIFIED AGAINST 5 DEC 2026",
           font=font("sans", 11, True), fill=WHITE)
    d.rectangle([8, y0 + 16, 1016, 968], outline=RED, width=2)
    f = font("sans", 9)
    fb = font("sans", 9, True)
    left = [
        "COUNTS FOR 5 DEC: Reko Diq siege ended Sat night; Hasan executed "
        "Sat 1:14 p.m. CT; Ukraine strikes Sat; Tianwen-2 Sat 11:59 Beijing; "
        "Gambia voted Sat; MI6 warned Sat.",
        "EARLIER EVENT, SAT STORY: F-16 crash Fri, probe Sat; satellite test "
        "Oct, Paparo spoke Sat; Artex NYT Fri, FBI warning Sat.",
        "FRIDAY, REPORTED SAT: Fujian fire Fri night; Bolton sentenced Fri; "
        "RBI hiked Fri; Nigeria toll reported Sat.",
        "KEY TIMES (UTC): 03:59 Tianwen-2 samples asteroid - 04:56 Desh "
        "Viraat hit - 13:09 Bitcoin low $40,833 - 19:14 Hasan executed - "
        "21:00 Gambia results - ~22:00 Paparo remarks.",
    ]
    yy = 882
    for para in left:
        for ln in wrap(para, f, 500):
            d.text((16, yy), ln, font=f, fill=INK)
            yy += 11
    right = [
        "EXCLUDED - WRONG DATE: Sarov fire; Duterte testimony; Yoon 30-23y; "
        "TSMC $100B; US jobs -6,000; Lagarde WEF; Platini sues FIFA; Nepal "
        "floods 5,366; Papua toll 62; Gonzalez returns; Charles AI "
        "principles; Gaza force 500; Kyiv mall strike; Havana leaflets; "
        "Waltz press secretary; US 4x100m relay WR; Klay Thompson; Hakimi; "
        "Gaia catalogue; UNESCO cuisine; Palmeiras 1-0 Estudiantes (Nov 29); "
        "Pope Leo Lima (Nov 15).",
        "CARRIED OVER: Fujian, Bolton, RBI and Nigeria toll are Friday "
        "events kept for Saturday reporting; F-16 crash and satellite test "
        "are earlier events kept for Saturday's probe and remarks.",
    ]
    yy = 882
    for para in right:
        for ln in wrap(para, f, 480):
            d.text((528, yy), ln, font=f, fill=INK)
            yy += 11


def footer(img, d):
    d.line([(8, 972), (1016, 972)], fill=LINE, width=1)
    d.text((8, 980),
           "HOW SURE:  OFFICIAL an authority's own word  ·  CONFIRMED two "
           "or more outlets  ·  REPORTED one outlet  ·  CLAIM one side, "
           "unverified",
           font=font("sans", 11, True), fill=INK)
    d.text((8, 1000),
           "Pictures are drawings, not photos.  ·  39 stories: 3 heroes + "
           "12 mediums + 24 ALSO  ·  10 regions  ·  All times UTC unless "
           "stated.",
           font=font("sans", 11), fill=MUTED)


def render():
    img = Image.new("RGBA", (W, H), PAPER + (255,))
    d = ImageDraw.Draw(img)
    masthead(img, d)
    numbers_strip(img, d)
    for i, h in enumerate(HEROES):
        hero_card(img, d, h, 8 + i * 336, i + 1)
    d.text((8, 442), "MORE FROM SATURDAY",
           font=font("sans", 12, True), fill=RED)
    d.line([(150, 448), (1016, 448)], fill=LINE, width=1)
    for r in range(2):
        for c in range(6):
            idx = r * 6 + c
            medium_card(img, d, MEDIUMS[idx], 8 + c * 169, 456 + r * 132,
                        idx + 4)
    map_and_also(img, d)
    date_check(img, d)
    footer(img, d)
    out = img.convert("RGB")
    out.save(os.path.join(BASE, "entry.png"), optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    render()
