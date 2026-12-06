#!/usr/bin/env python3
"""News-image Dec 5 v5 — "Saturday 5 December 2026" one-page broadsheet.

Fresh Muse-authored render. Pillow only, no network, no randomness,
deterministic output. Writes entry.png (1024x1024) beside this file.
Input comes only from the data tables in this file; nothing is read
from argv or the working directory.
"""

import hashlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"

W, H = 1024, 1024

PAPER = "#F5F0E6"
INK = "#2B2B26"
NAVY = "#1F2A44"
SEA = "#DCE8EC"
CRIMSON = "#7C1A1A"
TEAL = "#0A5252"
BLUE = "#4682C8"
GREEN = "#3C8C3C"
GOLD = "#9A6B1F"
PLUM = "#5C1024"
BRICK = "#70181C"
SLATE = "#3A3F4A"
OLIVE = "#5A7046"
RUST = "#441E16"
INDIGO = "#232E45"
GREY = "#6B6558"
CARD_LINE = "#D8D2C4"
LIGHT_GREY = "#C9C2B2"
PILL_GREEN = "#3C8C3C"
PILL_RED = "#7C1A1A"

SERIF = str(FONTS / "PlayfairDisplay-Bold.ttf")
SANS = str(FONTS / "Inter-Regular.ttf")


def font(path, size):
    return ImageFont.truetype(path, int(round(size)))


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = s.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, s, path, size, max_w, max_lines, min_size=8.0):
    """Shrink font until text fits max_w and max_lines; returns (font, lines)."""
    size = float(size)
    while size > min_size:
        f = font(path, size)
        lines = wrap(draw, s, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
        size -= 0.5
    f = font(path, size)
    return f, wrap(draw, s, f, max_w)[:max_lines]


def draw_lines(draw, x, y, lines, f, fill, leading):
    for i, line in enumerate(lines):
        draw.text((x, y + i * leading), line, font=f, fill=fill)
    return y + len(lines) * leading


def pill(draw, x, y, s, f, bg, fg, pad_x=7, height=16):
    w = int(text_w(draw, s, f)) + pad_x * 2
    draw.rounded_rectangle([x, y, x + w, y + height], radius=height // 2,
                           fill=bg)
    draw.text((x + pad_x, y + (height - f.size) // 2 - 1), s, font=f, fill=fg)
    return w


def bold_sans(draw, x, y, s, f, fill):
    draw.text((x, y), s, font=f, fill=fill, stroke_width=1,
              stroke_fill=fill)


# ---------------------------------------------------------------- scenes
def _stars(draw, x, y, w, h, n, seed):
    pts = []
    a, b = 1234567, 7654321
    v = seed
    for _ in range(n):
        v = (v * a + b) % 2147483647
        px = x + (v % max(w - 4, 1)) + 2
        v = (v * a + b) % 2147483647
        py = y + (v % max(h - 4, 1)) + 2
        pts.append((px, py))
    for px, py in pts:
        draw.ellipse([px - 1, py - 1, px + 1, py + 1], fill="white")


def scene_camp(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill="#14161F")
    _stars(draw, x, y, w, h // 2, 14, 11)
    draw.rectangle([x, y + h - 26, x + w, y + h], fill="#1E1A16")
    # tents
    for tx, tw, th in [(x + 8, 52, 26), (x + 92, 66, 32), (x + 196, 58, 28)]:
        draw.polygon([(tx, y + h - 26), (tx + tw // 2, y + h - 26 - th),
                      (tx + tw, y + h - 26)], fill="#2E2A24")
        draw.rectangle([tx + tw // 2 - 5, y + h - 26 - 12,
                        tx + tw // 2 + 5, y + h - 26], fill="#E8A33D")
    # flames
    for fx, fh in [(x + 66, 30), (x + 168, 24), (x + 262, 34)]:
        draw.polygon([(fx - 9, y + h - 26), (fx, y + h - 26 - fh),
                      (fx + 9, y + h - 26)], fill="#E8641B")
        draw.polygon([(fx - 5, y + h - 26), (fx, y + h - 26 - fh + 10),
                      (fx + 5, y + h - 26)], fill="#F5C542")


def scene_satellite(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill="#0E1626")
    _stars(draw, x, y, w, h, 18, 23)
    # earth arc at bottom
    draw.ellipse([x - 40, y + h - 26, x + w + 40, y + h + 150], fill="#2E6B8A")
    draw.ellipse([x - 40, y + h - 26, x + w + 40, y + h + 150],
                 outline="#7FB3D5", width=2)
    draw.arc([x - 20, y + h - 18, x + w + 20, y + h + 120], 200, 340,
             fill="#9CC8E0", width=3)
    # satellite
    sx, sy = x + w - 108, y + 16
    draw.rectangle([sx, sy, sx + 34, sy + 16], fill="#C9CDD3")
    draw.rectangle([sx - 26, sy + 3, sx - 2, sy + 13], fill="#3A5A8C")
    draw.rectangle([sx + 36, sy + 3, sx + 60, sy + 13], fill="#3A5A8C")
    draw.ellipse([sx + 12, sy - 6, sx + 22, sy + 4], fill="#E8E8E8")
    # beam to missile
    draw.line([sx + 6, sy + 16, x + 70, y + h - 34], fill="#F5D90A", width=3)
    draw.ellipse([x + 62, y + h - 42, x + 78, y + h - 26], fill="#F5D90A")
    draw.polygon([(x + 78, y + h - 34), (x + 96, y + h - 30),
                  (x + 78, y + h - 26)], fill="#E8E8E8")


def scene_sunset(draw, x, y, w, h):
    bands = ["#F2A65A", "#E8833A", "#C85A28", "#7C2E1E"]
    bh = h // 4 + 1
    for i, c in enumerate(bands):
        draw.rectangle([x, y + i * bh, x + w, y + (i + 1) * bh], fill=c)
    draw.ellipse([x + w // 2 - 26, y + h - 58, x + w // 2 + 26, y + h - 6],
                 fill="#FBE3A7")
    # base silhouette
    draw.rectangle([x, y + h - 22, x + w, y + h], fill="#1E1A16")
    for bx, bw, bh2 in [(x + 10, 40, 14), (x + 120, 26, 20), (x + 220, 52, 12)]:
        draw.rectangle([bx, y + h - 22 - bh2, bx + bw, y + h - 22],
                       fill="#1E1A16")
    draw.rectangle([x + 280, y + h - 52, x + 282, y + h - 22], fill="#1E1A16")
    draw.polygon([(x + 282, y + h - 52), (x + 298, y + h - 47),
                  (x + 282, y + h - 42)], fill="#8C1F1F")


def _paint_scene(img, scene_fn, x, y, w, h):
    """Render a scene onto a temp layer so nothing can spill past its box."""
    layer = Image.new("RGB", (w, h), PAPER)
    d = ImageDraw.Draw(layer)
    scene_fn(d, 0, 0, w, h)
    img.paste(layer, (x, y))


def scene_jet(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill="#BFD3E0")
    draw.ellipse([x + w - 22, y + 3, x + w - 8, y + 17], fill="#FBE3A7")
    draw.ellipse([x + 6, y + 5, x + 40, y + 13], fill="white")
    draw.ellipse([x + 56, y + 30, x + 96, y + 37], fill="white")
    # sea
    draw.rectangle([x, y + h - 10, x + w, y + h], fill="#2E6B8A")
    # jet silhouette, nose right, slightly climbing
    jet = "#232E45"
    # fuselage
    draw.polygon([(x + 10, y + 22), (x + 100, y + 14), (x + 140, y + 15),
                  (x + 158, y + 18), (x + 140, y + 21), (x + 100, y + 24),
                  (x + 10, y + 26)], fill=jet)
    # tail fin
    draw.polygon([(x + 20, y + 22), (x + 30, y + 6), (x + 38, y + 6),
                  (x + 36, y + 20)], fill=jet)
    # main wing, swept down-back
    draw.polygon([(x + 70, y + 22), (x + 92, y + 36), (x + 102, y + 36),
                  (x + 86, y + 21)], fill=jet)
    # tailplane
    draw.polygon([(x + 30, y + 23), (x + 44, y + 32), (x + 51, y + 32),
                  (x + 40, y + 22)], fill=jet)
    # cockpit window
    draw.polygon([(x + 128, y + 16), (x + 142, y + 16), (x + 138, y + 19),
                  (x + 128, y + 19)], fill="#BFD3E0")


def scene_chart(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill="#14161F")
    for gy in range(y + 8, y + h - 4, 10):
        draw.line([x + 4, gy, x + w - 4, gy], fill="#26262E", width=1)
    pts = [(x + 6, y + 8), (x + 34, y + 12), (x + 62, y + 10),
           (x + 90, y + 18), (x + 118, y + 16), (x + 146, y + 26),
           (x + 172, y + 34)]
    draw.line(pts, fill="#D43D2A", width=3, joint="curve")
    draw.ellipse([pts[-1][0] - 4, pts[-1][1] - 4, pts[-1][0] + 4,
                  pts[-1][1] + 4], fill="#D43D2A")


def scene_dam(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill="#CFE0E8")
    draw.ellipse([x + 120, y + 2, x + 150, y + 18], fill="#FBE3A7")
    draw.polygon([(x, y + 20), (x + 60, y + 4), (x + 120, y + 20)],
                 fill="#8FA98F")
    draw.polygon([(x + 110, y + 20), (x + 170, y + 2), (x + w, y + 20)],
                 fill="#7A9A7A")
    # dam wall
    draw.polygon([(x + 14, y + 20), (x + w - 14, y + 20),
                  (x + w - 26, y + h - 12), (x + 26, y + h - 12)],
                 fill="#8C8C8C")
    for i in range(5):
        gx = x + 34 + i * 28
        draw.line([gx, y + 22, gx - 4, y + h - 12], fill="#6E6E6E", width=2)
    # water
    draw.rectangle([x, y + h - 12, x + w, y + h], fill="#2E6B8A")
    draw.line([x + 10, y + h - 6, x + 60, y + h - 6], fill="white", width=1)
    draw.line([x + 90, y + h - 8, x + 150, y + h - 8], fill="white", width=1)


def scene_tankers(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill="#D7E4EA")
    draw.ellipse([x + 140, y + 2, x + 168, y + 18], fill="#FBE3A7")
    draw.rectangle([x, y + h - 18, x + w, y + h], fill="#2E6B8A")
    draw.line([x, y + h - 14, x + w, y + h - 14], fill="#7FB3D5", width=1)
    for tx, tw in [(x + 8, 52), (x + 72, 62), (x + 142, 44)]:
        draw.rectangle([tx, y + h - 30, tx + tw, y + h - 18], fill="#3A3F4A")
        draw.rectangle([tx + 6, y + h - 38, tx + 18, y + h - 30],
                       fill="#3A3F4A")
        draw.ellipse([tx + tw - 16, y + h - 44, tx + tw - 4, y + h - 34],
                     fill="#9AA0A8")
    draw.polygon([(x + 96, y + h - 44), (x + 104, y + h - 52),
                  (x + 112, y + h - 44)], fill="#E8641B")


def scene_rocket(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill="#0E1626")
    _stars(draw, x, y, w, h, 16, 47)
    rx = x + w // 2
    draw.polygon([(rx - 8, y + 8), (rx, y - 2), (rx + 8, y + 8)],
                 fill="#C0392B")
    draw.rectangle([rx - 8, y + 8, rx + 8, y + 30], fill="#E8E8E8")
    draw.polygon([(rx - 8, y + 22), (rx - 16, y + 32), (rx - 8, y + 30)],
                 fill="#C0392B")
    draw.polygon([(rx + 8, y + 22), (rx + 16, y + 32), (rx + 8, y + 30)],
                 fill="#C0392B")
    draw.polygon([(rx - 5, y + 30), (rx, y + 44), (rx + 5, y + 30)],
                 fill="#E8641B")
    draw.polygon([(rx - 2, y + 30), (rx, y + 38), (rx + 2, y + 30)],
                 fill="#F5C542")
    draw.ellipse([x - 30, y + h - 8, x + w + 30, y + h + 60], fill="#2E6B8A")


def scene_tunnel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill="#1A1A1A")
    draw.ellipse([x + 18, y + 4, x + w - 18, y + h + 10], fill="#2E2E2E")
    draw.ellipse([x + 34, y + 12, x + w - 34, y + h + 6], fill="#0A0A0A")
    draw.rectangle([x, y + h - 10, x + w, y + h], fill="#3A3A3A")
    for fx, fh in [(x + w // 2 - 22, 22), (x + w // 2 + 8, 16)]:
        draw.polygon([(fx - 10, y + h - 10), (fx, y + h - 10 - fh),
                      (fx + 10, y + h - 10)], fill="#E8641B")
        draw.polygon([(fx - 5, y + h - 10), (fx, y + h - 10 - fh + 8),
                      (fx + 5, y + h - 10)], fill="#F5C542")
    draw.ellipse([x + w // 2 - 6, y + 8, x + w // 2 + 14, y + 20],
                 fill="#5A5A5A")


def scene_hack(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill="#0E1A14")
    draw.rounded_rectangle([x + 10, y + 6, x + w - 10, y + h - 6], radius=3,
                           fill="#12261B", outline="#2E6B4A")
    draw.rectangle([x + 10, y + 6, x + w - 10, y + 14], fill="#1E3D2C")
    for dot, cx in [("#D43D2A", 18), ("#F5C542", 28), ("#3C8C3C", 38)]:
        draw.ellipse([x + cx, y + 9, x + cx + 4, y + 13], fill=dot)
    yy = y + 19
    for lw in [0.62, 0.45, 0.72, 0.38, 0.55]:
        draw.rectangle([x + 16, yy, x + 16 + int((w - 40) * lw), yy + 3],
                       fill="#4CAF7D")
        yy += 6
    draw.rectangle([x + 16, yy, x + 24, yy + 3], fill="#F5D90A")


def scene_skyline(draw, x, y, w, h):
    bands = ["#E8A33D", "#D97B2E", "#8C4A2E"]
    bh = h // 3 + 1
    for i, c in enumerate(bands):
        draw.rectangle([x, y + i * bh, x + w, y + (i + 1) * bh], fill=c)
    draw.ellipse([x + w - 52, y + 4, x + w - 28, y + 28], fill="#FBE3A7")
    base = y + h
    for bx, bw, bh2 in [(x + 4, 22, 22), (x + 30, 18, 30), (x + 52, 26, 18),
                        (x + 82, 20, 34), (x + 106, 24, 24), (x + 134, 20, 28),
                        (x + 158, 24, 20)]:
        draw.rectangle([bx, base - bh2, bx + bw, base], fill="#232E45")
        for wy in range(base - bh2 + 4, base - 4, 7):
            draw.rectangle([bx + 4, wy, bx + 8, wy + 3], fill="#F5C542")
    draw.pieslice([x + 84, base - 46, x + 104, base - 26], 180, 360,
                  fill="#232E45")


def scene_ballot(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill="#DCE8D8")
    # ballot paper above box
    draw.rectangle([x + w // 2 - 16, y + 4, x + w // 2 + 16, y + 20],
                   fill="white", outline="#8C8C8C")
    draw.line([x + w // 2 - 8, y + 12, x + w // 2 + 2, y + 18], fill=GREEN,
              width=2)
    draw.line([x + w // 2 + 2, y + 18, x + w // 2 + 12, y + 7], fill=GREEN,
              width=2)
    # box
    bx = x + w // 2 - 34
    draw.rectangle([bx, y + 22, bx + 68, y + h - 4], fill="#3C8C3C")
    draw.rectangle([bx + 18, y + 22, bx + 50, y + 25], fill="#1E4A1E")
    draw.rectangle([bx + 26, y + 30, bx + 42, y + 34], fill="#7BC47F")
    for cx, cy, c in [(x + 12, y + 8, "#C0392B"), (x + w - 16, y + 10, GOLD),
                      (x + 20, y + h - 8, BLUE), (x + w - 24, y + h - 10, CRIMSON)]:
        draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=c)


def scene_village(draw, x, y, w, h):
    bands = ["#E8A33D", "#D97B2E", "#8C4A2E"]
    bh = h // 3 + 1
    for i, c in enumerate(bands):
        draw.rectangle([x, y + i * bh, x + w, y + (i + 1) * bh], fill=c)
    draw.rectangle([x, y + h - 12, x + w, y + h], fill="#3A2A1E")
    for hx, hw in [(x + 8, 34), (x + 56, 40), (x + 112, 36), (x + 158, 28)]:
        draw.polygon([(hx, y + h - 12), (hx + hw // 2, y + h - 26),
                      (hx + hw, y + h - 12)], fill="#1E1A16")
        draw.rectangle([hx + 4, y + h - 12, hx + hw - 4, y + h - 4],
                       fill="#2E2A24")
    draw.ellipse([x + 60, y + 4, x + 78, y + 14], fill="#9AA0A8")
    draw.ellipse([x + 74, y + 2, x + 92, y + 12], fill="#9AA0A8")
    draw.polygon([(x + 130, y + 6), (x + 136, y + 16), (x + 142, y + 6)],
                 fill="#E8641B")


SCENES = {
    "camp": scene_camp, "satellite": scene_satellite, "sunset": scene_sunset,
    "jet": scene_jet, "chart": scene_chart, "dam": scene_dam,
    "tankers": scene_tankers, "rocket": scene_rocket, "tunnel": scene_tunnel,
    "hack": scene_hack, "skyline": scene_skyline, "ballot": scene_ballot,
    "village": scene_village,
}

# ---------------------------------------------------------------- data
HEROES = [
    dict(num="1", scene="camp", badge="8 HOSTAGES DEAD",
         dateline="REKO DIQ, PAKISTAN", color=CRIMSON,
         headline="Reko Diq siege ends: 8 dead",
         deck="Baloch gunmen seized Barrick's camp; 8 hostages killed, "
              "all 7 gunmen dead, 1,000+ evacuated.",
         src="5 Dec \u00b7 CNN, Al Jazeera, Dainik Jagran",
         tag="CONFIRMED", why="WHY: Mine operations suspended"),
    dict(num="2", scene="satellite", badge="WEAPON FROM ORBIT",
         dateline="WASHINGTON, USA", color=TEAL,
         headline="Admiral: China fired from orbit",
         deck="Paparo tells the Reagan Forum a Chinese satellite shot at "
              "a missile in late October - a first.",
         src="5 Dec \u00b7 Reuters, AP",
         tag="CONFIRMED", why="WHY: October test; Saturday remarks"),
    dict(num="3", scene="sunset", badge="FIRST IN 65 YEARS",
         dateline="FORT HOOD, TEXAS", color=INK,
         headline="Fort Hood gunman executed",
         deck="Nidal Hasan executed Sat 5 Dec, 19:14 UTC. Supreme Court "
              "rejected a final stay less than an hour before.",
         src="5 Dec \u00b7 WSJ, CNN, AP, Fox, USA Today",
         tag="CONFIRMED", why="WHY: First military execution since 1961"),
]

MEDIUMS = [
    dict(scene="jet", badge="FRIENDLY FIRE?",
         headline="F-16 down: was it friendly fire?", color=BLUE,
         deck="Friday crash; pilot rescued. Saturday probe into possible "
              "friendly fire.",
         src="WSJ, CNN", tag="CLAIM"),
    dict(scene="chart", badge="BTC -5.3%",
         headline="Bitcoin crashes to $40,833", color=GOLD,
         deck="Saturday low; lowest since Jan 2024. UTC-day close $43,078.71.",
         src="Finnhub, Reuters", tag="CONFIRMED"),
    dict(scene="dam", badge="12 KILLED",
         headline="Ukraine: 12 killed, dam targeted", color=CRIMSON,
         deck="Barrage hits Kaniv dam, the town's only Dnipro crossing.",
         src="Reuters", tag="CONFIRMED"),
    dict(scene="tankers", badge="3 TANKERS HIT",
         headline="Tankers hit off Fujairah", color=INK,
         deck="Three struck in 24 hours; a fourth logged Saturday.",
         src="UKMTO / Reuters", tag="CONFIRMED"),
    dict(scene="rocket", badge="3RD COUNTRY",
         headline="China samples an asteroid", color=INK,
         deck="Chinese probe touches an 18-m rock, lifts off with a sample.",
         src="SpaceNews", tag="CONFIRMED"),
    dict(scene="tunnel", badge="26 DEAD",
         headline="Fujian tunnel fire kills 26", color=INK,
         deck="Tunnel truck fire; most died of smoke. Friday night.",
         src="State media", tag="CONFIRMED"),
    dict(scene="hack", badge="AI-POWERED HACK",
         headline="US officials link China to AI hack", color=INK,
         deck="FBI Saturday warning: Artex attacks; attribution disputed.",
         src="NYT via Reuters", tag="CLAIM"),
    dict(scene="skyline", badge="AI CATASTROPHE?",
         headline="Spy chief warns of AI catastrophe", color=INK,
         deck="Metreweli urges hotlines with China. Doha Forum.",
         src="Reuters, Guardian", tag="CONFIRMED"),
    dict(scene="ballot", badge="1,146,474 VOTERS",
         headline="Gambia votes", color=GREEN,
         deck="Barrow seeks a third term; early partials put him ahead.",
         src="Al Jazeera, AP", tag="CONFIRMED"),
    dict(scene="village", badge="50+ DEAD",
         headline="Nigeria raids: 50+ dead", color=CRIMSON,
         deck="Raids on five villages; 1,000+ homes burnt. Toll Sat.",
         src="AFP", tag="CONFIRMED"),
]

STATS = [
    ("$40,833", "BITCOIN LOW, SAT", GOLD),
    ("12", "KILLED IN UKRAINE", CRIMSON),
    ("12,515", "EBOLA CASES", GREEN),
    ("3:52.23", "MARCHAND 400M IM", BLUE),
    ("1:23.956", "HADJAR F1 POLE", BLUE),
    ("6.00%", "INDIA REPO RATE", INK),
]

UTC_ITEMS = [
    ("03:59", "asteroid samples"),
    ("08:00", "Gambia polls open"),
    ("13:09", "Bitcoin low"),
    ("19:14", "Hasan execution"),
]

BRIEFS = [
    "Bolton: 6 months + $2.25M fine (Friday) \u00b7 WSJ / CNN \u00b7 C",
    "India: repo rises 50bps to 6.00% (Friday) \u00b7 BusinessLine / WSJ \u00b7 C",
    "NVIDIA misses SEC filing (Friday) \u00b7 TechCrunch \u00b7 C",
    "Swimming: four world records \u00b7 Reuters \u00b7 C",
    "Hadjar's maiden Formula 1 pole \u00b7 Formula1.com \u00b7 C",
    "Ebola crosses 12,500 cases \u00b7 Africa CDC \u00b7 C",
    "Trump pardons Billie Holiday \u00b7 Le Monde \u00b7 C",
    "Iran: we target US bases \u00b7 FM Araghchi \u00b7 Al Jazeera \u00b7 R",
    "Estonia shuts 3 border crossings \u00b7 France 24 \u00b7 R",
    "Celine Dion: two London shows \u00b7 BBC \u00b7 R",
    "NYC subway attack: chef dies \u00b7 AP \u00b7 R",
    "Machado convoy attacked \u00b7 G1 \u00b7 C",
    "Mercosur splits over solo deals (Friday summit) \u00b7 Reuters \u00b7 C",
    "Cognition $78B; Qwen4 1M-token context \u00b7 News Observatory \u00b7 R",
    "South Sudan voter rolls close \u00b7 2,862,400 \u00b7 Wisdom / NEC \u00b7 R",
    "Gaza meningitis warning; camps flood \u00b7 Wisdom / WHO \u00b7 R",
]

PINS = [  # (lon, lat)
    (62.0, 29.1), (-97.8, 31.1), (56.3, 25.1), (58.5, 23.6),
    (116.4, 39.9), (30.52, 50.45), (31.47, 49.75), (-16.58, 13.45),
    (8.89, 9.93), (51.53, 25.29), (54.61, 24.47), (-76.88, 39.0),
    (72.88, 19.08), (119.30, 26.08),
]

PIN_NAMES = ["Reko Diq", "Fort Hood", "Fujairah", "Oman", "Beijing",
             "Kyiv", "Kaniv", "Banjul", "Jos", "Doha", "Yas Marina",
             "Greenbelt", "Mumbai", "Fujian"]

DATE_LINES = [
    "Hasan: Sat 19:14 UTC; final stay rejected <1h before [WSJ / CNN / AP]. "
    "Paparo: Saturday remarks, October test [Reuters / AP].",
    "Friday carryovers: Fujian fire, Bolton sentence, F-16 crash - Saturday "
    "probe. Nigeria: Thu-Fri raids; Saturday toll 50+ [AFP].",
    "Nigeria community count: 62. Not yet: Saudi response, Hegseth budget "
    "pitch (6 Dec). Excluded: Palmeiras final (29 Nov).",
]

# ---------------------------------------------------------------- layout
def draw_masthead(draw):
    draw.rectangle([0, 0, W, 96], fill=NAVY)
    f_small = font(SANS, 11)
    bold_sans(draw, 14, 12, "THE WORLD IN ONE DAY \u00b7 A RECORD OF "
              "SATURDAY'S REPORTING", f_small, GOLD)
    draw.text((14, 26), "Saturday 5 December 2026",
              font=font(SERIF, 46), fill="white")
    f_sub = font(SANS, 11)
    bold_sans(draw, 14, 78, "29 SOURCED STORIES  |  3 LEADS  |  "
              "TIMES UTC  |  DRAWN ILLUSTRATIONS", f_sub, "#C9C2B2")


def draw_stats(draw):
    y0, y1 = 103, 150
    col_w = (W - 24) / 6
    for i, (fig, label, color) in enumerate(STATS):
        cx = 12 + i * col_w
        f_fig = font(SERIF, 24)
        draw.text((cx + 4, y0), fig, font=f_fig, fill=color)
        f_lab = font(SANS, 9)
        bold_sans(draw, cx + 4, y0 + 33, label, f_lab, INK)
    draw.line([12, y1, W - 12, y1], fill=LIGHT_GREY, width=1)


def draw_utc(draw):
    y = 159
    f_lab = font(SANS, 11)
    bold_sans(draw, 12, y + 3, "5 DEC UTC", f_lab, NAVY)
    x = 12 + int(text_w(draw, "5 DEC UTC  ", f_lab)) + 8
    f_time = font(SANS, 11)
    f_txt = font(SANS, 11)
    for i, (t, label) in enumerate(UTC_ITEMS):
        bold_sans(draw, x, y + 3, t, f_time, NAVY)
        x += int(text_w(draw, t + " ", f_time)) + 2
        draw.text((x, y + 3), label, font=f_txt, fill=INK)
        x += int(text_w(draw, label, f_txt))
        if i < len(UTC_ITEMS) - 1:
            draw.text((x, y + 3), "  \u00b7  ", font=f_txt, fill=GREY)
            x += int(text_w(draw, "  \u00b7  ", f_txt))


def draw_hero(draw, img, x, y, w, h, hero):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=4, fill="white",
                           outline=CARD_LINE, width=1)
    scene_h = 90
    _paint_scene(img, SCENES[hero["scene"]], x + 1, y + 1, w - 2, scene_h)
    # number badge
    cx, cy, r = x + 18, y + 18, 13
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill="white",
                 outline=NAVY, width=2)
    f_num = font(SERIF, 15)
    nw = text_w(draw, hero["num"], f_num)
    draw.text((cx - nw / 2, cy - 10), hero["num"], font=f_num, fill=NAVY)
    # red badge top-right
    f_badge = font(SANS, 10)
    bw = int(text_w(draw, hero["badge"], f_badge)) + 14
    bx = x + w - bw - 8
    draw.rounded_rectangle([bx, y + 8, bx + bw, y + 26], radius=3,
                           fill=PILL_RED)
    bold_sans(draw, bx + 7, y + 10, hero["badge"], f_badge, "white")
    # dateline
    f_date = font(SANS, 11)
    bold_sans(draw, x + 12, y + scene_h + 10, hero["dateline"], f_date,
              hero["color"])
    # headline
    f_head, lines = fit_text(draw, hero["headline"], SERIF, 32, w - 24, 2,
                             min_size=26)
    draw_lines(draw, x + 12, y + scene_h + 28, lines, f_head,
               hero["color"], 35)
    # deck
    f_deck, dlines = fit_text(draw, hero["deck"], SANS, 13, w - 24, 3,
                              min_size=11)
    dy = y + scene_h + 28 + 2 * 35 + 4
    draw_lines(draw, x + 12, dy, dlines, f_deck, INK, 16)
    # source
    f_src = font(SANS, 10)
    draw.text((x + 12, y + h - 34), hero["src"], font=f_src, fill=GREY)
    # pill + WHY
    f_pill = font(SANS, 10)
    pw = pill(draw, x + 12, y + h - 20, hero["tag"], f_pill,
              PILL_GREEN if hero["tag"] == "CONFIRMED" else PILL_RED, "white")
    f_why = font(SANS, 10)
    draw.text((x + 12 + pw + 7, y + h - 18), hero["why"], font=f_why,
              fill=CRIMSON)


def draw_medium(draw, img, x, y, w, h, med):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=4, fill="white",
                           outline=CARD_LINE, width=1)
    scene_h = 40
    _paint_scene(img, SCENES[med["scene"]], x + 1, y + 1, w - 2, scene_h)
    # red badge top-right of scene
    f_badge = font(SANS, 9)
    bw = int(text_w(draw, med["badge"], f_badge)) + 12
    bx = x + w - bw - 6
    draw.rounded_rectangle([bx, y + 5, bx + bw, y + 20], radius=3,
                           fill=PILL_RED)
    bold_sans(draw, bx + 6, y + 7, med["badge"], f_badge, "white")
    # headline
    f_head, lines = fit_text(draw, med["headline"], SERIF, 20, w - 16, 2,
                             min_size=16)
    draw_lines(draw, x + 8, y + scene_h + 3, lines, f_head, med["color"], 21)
    # deck (fixed 2-line headline advance keeps deck row unchanged)
    f_deck, dlines = fit_text(draw, med["deck"], SANS, 11, w - 16, 2,
                              min_size=9)
    dy = y + scene_h + 3 + 2 * 22 + 2
    draw_lines(draw, x + 8, dy, dlines, f_deck, INK, 12)
    # source + tag pill on one baseline
    f_src = font(SANS, 9)
    draw.text((x + 8, y + h - 18), med["src"], font=f_src, fill=GREY)
    f_pill = font(SANS, 9)
    pw = int(text_w(draw, med["tag"], f_pill)) + 12
    px = x + w - pw - 6
    draw.rounded_rectangle([px, y + h - 20, px + pw, y + h - 4], radius=7,
                           fill=PILL_GREEN if med["tag"] == "CONFIRMED"
                           else PILL_RED)
    bold_sans(draw, px + 6, y + h - 18, med["tag"], f_pill, "white")


def _in_land(lon, lat):
    blobs = [
        (-100, 45, 55, 25), (-95, 20, 20, 8), (-60, -15, 22, 30),
        (15, 52, 25, 16), (17, 2, 32, 32), (100, 45, 75, 28),
        (115, 0, 25, 12), (134, -25, 20, 13), (-42, 74, 12, 6),
        (-2, 54, 4, 5),
    ]
    for clon, clat, rlon, rlat in blobs:
        if ((lon - clon) / rlon) ** 2 + ((lat - clat) / rlat) ** 2 <= 1:
            return True
    return False


def draw_map(draw, x, y, w, h):
    f_title = font(SANS, 11)
    bold_sans(draw, x, y, "WHERE IT HAPPENED \u00b7 14 PLACES", f_title,
              CRIMSON)
    mx, my, mw, mh = x, y + 20, w, 86
    draw.rectangle([mx, my, mx + mw, my + mh], fill=SEA)
    # dotted land
    lon = -180.0
    while lon <= 180:
        lat = -55.0
        while lat <= 82:
            if _in_land(lon, lat):
                px = mx + (lon + 180) / 360 * mw
                py = my + (82 - lat) / 137 * mh
                draw.ellipse([px - 1.2, py - 1.2, px + 1.2, py + 1.2],
                             fill="#8FA9B5")
            lat += 3.2
        lon += 3.6
    # pins
    f_pin = font(SANS, 7)
    for i, (plon, plat) in enumerate(PINS, start=1):
        px = mx + (plon + 180) / 360 * mw
        py = my + (82 - plat) / 137 * mh
        draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=CRIMSON,
                     outline="white", width=1)
        s = str(i)
        sw = text_w(draw, s, f_pin)
        draw.text((px - sw / 2, py - 5), s, font=f_pin, fill="white")
    # legend, two lines
    legend = "  \u00b7  ".join(
        "%d %s" % (i + 1, name) for i, name in enumerate(PIN_NAMES))
    f_leg = font(SANS, 9)
    lines = wrap(draw, legend, f_leg, w)
    draw_lines(draw, x, my + mh + 6, lines, f_leg, INK, 12)


def draw_briefs(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    f_title = font(SANS, 11)
    bold_sans(draw, x + 10, y + 7,
              "ALSO ON 5 DECEMBER \u00b7 C = CONFIRMED / R = REPORTED",
              f_title, GOLD)
    col_w = (w - 20 - 12) // 2
    f_item = font(SANS, 10)
    for idx, brief in enumerate(BRIEFS):
        col = idx // 8
        row = idx % 8
        bx = x + 10 + col * (col_w + 12)
        by = y + 28 + row * 14
        # shrink to fit one line
        size = 10.0
        f = font(SANS, size)
        while text_w(draw, brief, f) > col_w and size > 8.0:
            size -= 0.5
            f = font(SANS, size)
        draw.text((bx, by), brief, font=f, fill="white")


def draw_date_check(draw):
    y = 922
    draw.rectangle([12, y, W - 12, y + 22], fill=CRIMSON)
    f_head = font(SANS, 11)
    bold_sans(draw, 20, y + 5,
              "DATE CHECK \u00b7 5 DECEMBER 2026 \u00b7 EVENTS AND REPORTING "
              "DATES KEPT DISTINCT", f_head, "white")
    f_line = font(SANS, 11)
    ly = y + 27
    for line in DATE_LINES:
        draw.text((14, ly), line, font=f_line, fill=INK)
        ly += 13
    f_foot = font(SANS, 10)
    bold_sans(draw, 14, ly + 1,
              "HOW SURE: CONFIRMED = 2+ outlets \u00b7 CLAIM = disputed "
              "attribution \u00b7 REPORTED = one outlet / roundup",
              f_foot, INK)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_stats(draw)
    draw_utc(draw)
    # heroes
    for i, hero in enumerate(HEROES):
        draw_hero(draw, img, 12 + i * 336, 184, 328, 282, hero)
    # mediums: two rows of five
    xs = []
    xx = 12
    for i in range(5):
        xs.append(xx)
        xx += 201
    widths = [201 - 8] * 4 + [1012 - xs[4]]
    for row in range(2):
        yy = 477 + row * 145
        for col in range(5):
            draw_medium(draw, img, xs[col], yy, widths[col], 138,
                        MEDIUMS[row * 5 + col])
    # map + briefs
    draw_map(draw, 12, 771, 412, 146)
    draw_briefs(draw, 432, 771, 580, 146)
    draw_date_check(draw)
    return img


def main():
    img = build()
    out = HERE / "entry.png"
    img.save(out, "PNG")
    data = out.read_bytes()
    print("entry.png", len(data), "bytes, sha256",
          hashlib.sha256(data).hexdigest())
    print("size", img.size)


if __name__ == "__main__":
    main()
