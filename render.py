#!/usr/bin/env python3
"""News-image Dec 5 v7 — jakadul #1 template + our data.

Built from scratch from the prose layout spec only. No code was read to
produce this file. 1024x1024, flat-vector drawn scenes, serif headlines.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

NAVY = (19, 33, 58)
CREAM = (244, 241, 233)
GOLD = (229, 169, 61)
RED = (176, 34, 25)
INK = (26, 26, 26)
GREY = (107, 107, 102)
GREEN = (30, 122, 52)
BLUE = (31, 78, 156)
OCHRE = (183, 121, 31)
PURPLE = (107, 63, 160)
SEA = (207, 226, 235)
LANDDOT = (203, 182, 132)
PALE = (247, 241, 223)
WHITE = (255, 255, 255)
BORDER = (208, 206, 196)
DARKBLUE = (16, 28, 52)

SERIF = os.path.join(HERE, "fonts", "PlayfairDisplay-Bold.ttf")
SANS = os.path.join(HERE, "fonts", "Inter-Regular.ttf")

_cache = {}


def F(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, size)
    return _cache[key]


def serif(size):
    return F(SERIF, size)


def sans(size):
    return F(SANS, size)


def tw(d, s, font, sw=0):
    box = d.textbbox((0, 0), s, font=font, stroke_width=sw)
    return box[2] - box[0]


def wrap(d, s, font, width, sw=0):
    lines = []
    cur = ""
    for w in s.split(" "):
        t = (cur + " " + w).strip()
        if tw(d, t, font, sw) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_text(d, s, path, start, width, max_lines, sw=0, floor=10):
    """Largest size <= start whose wrap fits in max_lines and in width;
    returns (font, lines, size). Single tokens are checked too."""
    size = start
    while size > floor:
        f = F(path, size)
        ls = wrap(d, s, f, width, sw)
        if len(ls) <= max_lines and all(tw(d, ln, f, sw) <= width
                                        for ln in ls):
            return f, ls, size
        size -= 1
    f = F(path, floor)
    return f, wrap(d, s, f, width, sw), floor


def card(d, x, y, w, h, fill=WHITE, outline=BORDER, radius=6):
    d.rounded_rectangle([x, y, x + w, y + h], radius=radius, fill=fill,
                        outline=outline, width=1)


def pill(d, x, y, text, fill, size=14, fg=WHITE, pad_x=8, h=None, sw=1):
    f = sans(size)
    w = int(tw(d, text, f, sw)) + 2 * pad_x
    hh = h if h is not None else size + 8
    d.rounded_rectangle([x, y, x + w, y + hh], radius=hh // 2, fill=fill)
    d.text((x + pad_x, y + hh / 2), text, font=f, fill=fg, anchor="lm",
           stroke_width=sw, stroke_fill=fg)
    return w


def pill_w(d, text, size=14, pad_x=8, sw=1):
    return int(tw(d, text, sans(size), sw)) + 2 * pad_x


def num_badge(d, cx, cy, n, fill, r=17, size=18):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill,
              outline=WHITE, width=2)
    f = sans(size if len(str(n)) < 2 else size - 3)
    d.text((cx, cy + 1), str(n), font=f, fill=WHITE, anchor="mm",
           stroke_width=1, stroke_fill=WHITE)


def data_badge(d, x_right, y, text, size=15):
    f = sans(size)
    w = int(tw(d, text, f, 1)) + 14
    hh = size + 9
    x = x_right - w
    d.rounded_rectangle([x, y, x + w, y + hh], radius=4, fill=RED)
    d.text((x + w / 2, y + hh / 2 + 1), text, font=f, fill=WHITE, anchor="mm",
           stroke_width=1, stroke_fill=WHITE)
    return x


# ---------------------------------------------------------------- data
MASTHEAD_TOP = ("The world in one day \u00b7 every story happened or was first "
                "reported on Sat 5 Dec 2026 \u00b7 times UTC")
MASTHEAD_SUB = ("Reko Diq siege ends \u00b7 Admiral: China fired a weapon from "
                "orbit \u00b7 Fort Hood gunman executed")

STRIP = [
    ("$40,833", GOLD, ["Bitcoin", "low, Sat"]),
    ("12", RED, ["killed in", "Ukraine strikes"]),
    ("12,515", GREEN, ["Ebola", "cases"]),
    ("3:52.23", BLUE, ["Marchand", "400m IM"]),
    ("1:23.956", PURPLE, ["Hadjar", "F1 pole"]),
]

TIMELINE = [
    ("03:59", "Tianwen-2 touches asteroid", True, (31, 78, 156)),
    ("04:56", "Tanker hit off Fujairah", False, (176, 34, 25)),
    ("08:00", "Gambia polls open", True, (30, 122, 52)),
    ("13:09", "Bitcoin low $40,833", False, (107, 63, 160)),
    ("17:00", "Gambia polls close", True, (183, 121, 31)),
    ("19:14", "Hasan executed", False, (176, 34, 25)),
]

HEROES = [
    dict(num=1, badge="8 HOSTAGES DEAD", kicker="Pakistan \u00b7 Attack",
         headline="Pakistan mine siege ends: 8 hostages dead",
         deck=("All 7 gunmen killed; the 8 dead include 1 Australian, "
               "2 South Africans and 5 Pakistanis."),
         why="Barrick halts work at a giant copper mine.",
         source="CNN \u00b7 Al Jazeera"),
    dict(num=2, badge="FIRED FROM ORBIT", kicker="China \u00b7 Space",
         headline="Admiral says China fired weapon from satellite",
         deck="Paparo told the Reagan Forum of a late-October test on a missile.",
         why="First known satellite weapon fired at a missile.",
         source="Reuters \u00b7 AP"),
    dict(num=3, badge="FIRST SINCE 1961", kicker="United States \u00b7 Justice",
         headline="Firing squad executes Fort Hood gunman",
         deck=("Nidal Hasan executed Sat 5 Dec, 19:14 UTC. Supreme Court "
               "rejected a final stay less than an hour before."),
         why="Army's first since 1961.",
         source="WSJ \u00b7 CNN"),
]

MEDIUMS = [
    dict(num=4, badge="PILOT RESCUED", pill="CONFIRMED", pfill=GREEN,
         kicker="Middle East \u00b7 War",
         headline="F-16 down: was it friendly fire?",
         deck=("Friday crash off Oman; pilot rescued by drone boat. "
               "US probes a US-jet hit.")),
    dict(num=5, badge="LOW $40,833", pill="CONFIRMED", pfill=GREEN,
         kicker="Markets \u00b7 Crypto",
         headline="Bitcoin crashes to $40,833",
         deck="Lowest since Jan 2024; close $43,078.71."),
    dict(num=6, badge="12 KILLED", pill="CONFIRMED", pfill=GREEN,
         kicker="Ukraine \u00b7 War",
         headline="Russian strikes kill at least 12 across Ukraine",
         deck="Missiles hit Kyiv; Kaniv dam on the Dnipro shut to traffic."),
    dict(num=7, badge="TANKERS HIT", pill="CONFIRMED", pfill=GREEN,
         kicker="UAE \u00b7 Gulf",
         headline="Tankers hit off Fujairah",
         deck="Three struck in 24 hours; a fourth logged Saturday."),
    dict(num=8, badge="FIRST SAMPLES", pill="OFFICIAL", pfill=BLUE,
         kicker="China \u00b7 Space",
         headline="Tianwen-2 collects asteroid samples",
         deck="Probe touched Kamo'oalewa, 03:59 UTC."),
    dict(num=9, badge="26 DEAD", pill="CONFIRMED", pfill=GREEN,
         kicker="China \u00b7 Disaster",
         headline="Fujian tunnel fire kills 26",
         deck="Friday-night truck fire; most died from smoke."),
    dict(num=10, badge="AI HACK", pill="CLAIM", pfill=PURPLE,
         kicker="United States \u00b7 Tech",
         headline="US officials link China to AI hack",
         deck="Artex tool used in CIA, FBI, USDA breaches, officials say."),
    dict(num=11, badge="AI WARNING", pill="CONFIRMED", pfill=GREEN,
         kicker="Doha \u00b7 Tech",
         headline="Spy chief warns of AI catastrophe",
         deck="MI6 chief wants crisis hotlines with China."),
    dict(num=12, badge="MARBLE VOTE", pill="CONFIRMED", pfill=GREEN,
         kicker="The Gambia \u00b7 Vote",
         headline="Gambia votes with marbles",
         deck="Barrow seeks third term vs six rivals. 1.15M voters."),
    dict(num=13, badge="50+ DEAD", pill="CONFIRMED", pfill=GREEN,
         kicker="Nigeria \u00b7 Attack",
         headline="Nigeria raids: 50+ dead",
         deck="Raids on five Plateau villages; toll reported Sat."),
]

ALSO_LEFT = [
    (14, "US", "Bolton gets 6 months, $2.25M fine", "WSJ"),
    (15, "Tunisia", "Boat sinks off Chebba, 23 dead (Fri)", "Reuters"),
    (16, "India", "Central bank hikes repo to 6.00% (Fri)", "WSJ"),
    (17, "US", "Nvidia misses SEC filing", "TechCrunch"),
    (18, "Sport", "Two swimming world records in a day", "Reuters"),
    (19, "Abu Dhabi", "Hadjar takes maiden F1 pole", "Formula1.com"),
    (20, "Africa", "Ebola at 12,515 cases", "Africa CDC"),
    (21, "US", "Trump pardons Billie Holiday", "Le Monde"),
    (22, "Iran", "\u201cWe target US bases\u201d", "Al Jazeera"),
    (23, "Saudi", "Houthi missile hits port pier", "Wisdom"),
    (24, "Lebanon", "Hezbollah protests continue", "horizonapp"),
]
ALSO_RIGHT = [
    (25, "France", "Halves Russian tourist visas", "vocemundi"),
    (26, "EU", "Urges Russia to set talks date", "horizonapp"),
    (27, "Estonia", "Shuts 3 Russia border crossings", "France 24"),
    (28, "UK", "Celine Dion: two London shows", "BBC"),
    (29, "US", "NYC subway attack: chef dies", "AP"),
    (30, "Gaza", "Meningitis warning, 4\u00d7 bigger than expected", "WHO"),
    (31, "Italy", "Inter recover 3\u20130 down to draw 4\u20134", "vocemundi"),
    (32, "England", "Man Utd kick-off delayed 95 min", "vocemundi"),
    (33, "Venezuela", "Machado convoy attacked", "G1"),
    (34, "Mercosur", "Splits over solo trade deals", "Reuters"),
]

# story number, lat, lon, is_hero
PINS = [
    (1, 29.1, 62.0, True),
    (2, 34.3, -118.8, True),
    (3, 31.1, -97.8, True),
    (4, 23.6, 58.5, False),
    (6, 50.45, 30.52, False),
    (7, 25.1, 56.3, False),
    (8, 39.9, 116.4, False),
    (9, 26.08, 119.30, False),
    (11, 25.29, 51.53, False),
    (12, 13.45, -16.58, False),
    (13, 9.93, 8.89, False),
]
# small nudges so clustered pins stay readable (map is stylised)
# 6 nudged away from 1 (were 17px apart, circles overlap); 3 nudged
# away from 2 (were 22.6px apart, outlines nearly touching)
PIN_NUDGE = {1: (-18, -12), 3: (6, 4), 4: (10, -18), 6: (-10, -8),
             7: (16, 14), 8: (-7, -7), 9: (9, 10), 11: (-20, 8)}

DATE_ITEMS = [
    "Fujian fire 4 Dec", "US F-16 crash 4 Dec", "Nigeria raids 3\u20134 Dec",
    "Bolton sentenced 4 Dec", "Tunisia boat 4 Dec",
    "India rate decision 4 Dec", "Palmeiras final 29 Nov",
    "Sarov fire 3 Dec", "Saudi response 6 Dec",
]
CARRIED = ("Carried over for their 5 Dec angle: F-16 probe, Paparo remarks, "
           "Artex FBI warning.")


# ---------------------------------------------------------------- masthead
def draw_masthead(d):
    d.rectangle([0, 0, W, 128], fill=NAVY)
    # gold box top-right
    bx0, by0, bx1, by1 = 800, 10, 1008, 118
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=8, fill=NAVY,
                        outline=GOLD, width=2)
    f = sans(38)
    d.text(((bx0 + bx1) / 2, by0 + 34), "34 stories", font=f, fill=GOLD,
           anchor="mm", stroke_width=1, stroke_fill=GOLD)
    _, _, bsize = fit_text(d, "5 continents + space", SANS, 18,
                           (bx1 - bx0) - 12, 1, floor=12)
    d.text(((bx0 + bx1) / 2, by0 + 66), "5 continents + space",
           font=sans(bsize), fill=GOLD, anchor="mm")
    _, _, csize = fit_text(d, "12 fields \u00b7 all dated 5 Dec", SANS, 18,
                           (bx1 - bx0) - 12, 1, floor=12)
    d.text(((bx0 + bx1) / 2, by0 + 92), "12 fields \u00b7 all dated 5 Dec",
           font=sans(csize), fill=GOLD, anchor="mm")
    # top line, fit to the space left of the gold box
    _, top_lines, top_size = fit_text(d, MASTHEAD_TOP, SANS, 17, 776, 1,
                                      sw=1, floor=13)
    d.text((16, 26), top_lines[0], font=sans(top_size), fill=GOLD,
           anchor="lm", stroke_width=1, stroke_fill=GOLD)
    # title: Saturday (white) 5 December (gold) 2026 (white), serif bold
    _, tlines, tsize = fit_text(d, "Saturday 5 December 2026", SERIF, 62,
                                776, 1, floor=44)
    title = tlines[0]
    x = 16
    ymid = 68
    for part, col in (("Saturday ", WHITE), ("5 December", GOLD),
                      (" 2026", WHITE)):
        if part.strip() == "":
            continue
        # only draw the parts present in the fitted single line
        f = serif(tsize)
        d.text((x, ymid), part, font=f, fill=col, anchor="lm")
        x += tw(d, part, f)
    # subline, fit to the space left of the gold box
    _, sub_lines, sub_size = fit_text(d, MASTHEAD_SUB, SANS, 20, 776, 1,
                                      sw=0, floor=15)
    d.text((16, 112), sub_lines[0], font=sans(sub_size), fill=WHITE,
           anchor="lm")


# ---------------------------------------------------------------- strip
def draw_strip(d):
    y0, y1 = 128, 188
    # label cell
    f = sans(17)
    d.text((16, (y0 + y1) / 2 - 10), "Saturday", font=f, fill=RED,
           anchor="lm", stroke_width=1, stroke_fill=RED)
    d.text((16, (y0 + y1) / 2 + 10), "in numbers", font=f, fill=RED,
           anchor="lm", stroke_width=1, stroke_fill=RED)
    x = 138
    cell_w = (1008 - x) / 5
    for i, (num, col, labels) in enumerate(STRIP):
        cx = x + i * cell_w
        d.line([cx, y0 + 8, cx, y1 - 8], fill=(200, 198, 188), width=1)
        # numeral, fit to the left part of the cell
        lab_w = 0
        lf = sans(13)
        for lab in labels:
            lab_w = max(lab_w, tw(d, lab, lf))
        num_w = cell_w - lab_w - 22
        _, _, nsize = fit_text(d, num, SANS, 36, num_w, 1, sw=1, floor=24)
        nf = sans(nsize)
        nx = cx + 10
        d.text((nx, (y0 + y1) / 2), num, font=nf, fill=col, anchor="lm",
               stroke_width=1, stroke_fill=col)
        lx = nx + tw(d, num, nf, 1) + 8
        ly = (y0 + y1) / 2
        shown = [t for t in labels if t]
        if len(shown) == 2:
            d.text((lx, ly - 9), shown[0], font=lf, fill=GREY, anchor="lm")
            d.text((lx, ly + 9), shown[1], font=lf, fill=GREY, anchor="lm")
        elif shown:
            d.text((lx, ly), shown[0], font=lf, fill=GREY, anchor="lm")


# ---------------------------------------------------------------- timeline
def draw_timeline(d):
    y0, y1 = 188, 252
    f = sans(17)
    d.text((16, y0 + 22), "The day", font=f, fill=RED, anchor="lm",
           stroke_width=1, stroke_fill=RED)
    d.text((16, y0 + 42), "in UTC", font=f, fill=RED, anchor="lm",
           stroke_width=1, stroke_fill=RED)
    line_y = 220
    x0, x1 = 150, 1000
    d.line([x0, line_y, x1, line_y], fill=NAVY, width=2)
    n = len(TIMELINE)
    for i, (t, label, above, col) in enumerate(TIMELINE):
        cx = x0 + i * (x1 - x0) / (n - 1)
        d.ellipse([cx - 5, line_y - 5, cx + 5, line_y + 5], fill=col,
                  outline=WHITE, width=2)
        # bold time at 16px + regular event at 14px, centred on the dot
        tf = sans(16)
        ef = sans(14)
        w = tw(d, t + "  ", tf, 1) + tw(d, label, ef)
        lx = min(max(cx - w / 2, 118), 1016 - w)
        ly = line_y - 16 if above else line_y + 16
        d.text((lx, ly), t, font=tf, fill=INK, anchor="lm",
               stroke_width=1, stroke_fill=INK)
        d.text((lx + tw(d, t + "  ", tf, 1), ly), label, font=ef, fill=INK,
               anchor="lm")


# ---------------------------------------------------------------- scenes
def hero_scene(d, x, y, w, h, kind):
    d.rectangle([x, y, x + w, y + h], fill=DARKBLUE)
    if kind == 1:
        # floodlit copper-mine camp at night, desert hills
        d.rectangle([x, y, x + w, y + h], fill=(24, 38, 66))
        for sx, sy in ((x + 20, y + 12), (x + 90, y + 8), (x + 180, y + 16),
                       (x + 260, y + 10), (x + 300, y + 20)):
            d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 240, 180))
        d.polygon([(x, y + h), (x, y + 62), (x + 90, y + 48),
                   (x + 170, y + 64), (x + 250, y + 52), (x + w, y + 66),
                   (x + w, y + h)], fill=(122, 74, 42))
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(176, 120, 62))
        # camp buildings with warm windows
        for bx, bw, bh in ((x + 18, 64, 26), (x + 96, 52, 20),
                           (x + 210, 70, 28)):
            d.rectangle([bx, y + h - 26 - bh, bx + bw, y + h - 26],
                        fill=(52, 56, 66))
            for wx in range(bx + 6, bx + bw - 6, 12):
                d.rectangle([wx, y + h - 26 - bh + 6, wx + 6,
                             y + h - 26 - bh + 12], fill=(255, 214, 90))
        # watchtower
        d.rectangle([x + 168, y + 30, x + 176, y + h - 26], fill=(40, 44, 54))
        d.polygon([(x + 160, y + 32), (x + 184, y + 32), (x + 172, y + 20)],
                  fill=(40, 44, 54))
        d.rectangle([x + 163, y + 24, x + 181, y + 32], fill=(255, 214, 90))
        # evacuation buses
        for bx in (x + 230, x + 272):
            d.rounded_rectangle([bx, y + h - 24, bx + 40, y + h - 8],
                                radius=4, fill=(232, 196, 90))
            d.rectangle([bx + 5, y + h - 21, bx + 35, y + h - 15],
                        fill=(24, 38, 66))
    elif kind == 2:
        # black space, curved Earth, satellite firing a beam at a missile
        d.rectangle([x, y, x + w, y + h], fill=(4, 6, 14))
        for sx, sy in ((x + 24, y + 14), (x + 120, y + 8), (x + 210, y + 18),
                       (x + 290, y + 10), (x + 60, y + 30)):
            d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=WHITE)
        d.ellipse([x - 60, y + h - 26, x + w + 60, y + h + 150],
                  fill=(38, 92, 150))
        d.ellipse([x - 60, y + h - 26, x + w + 60, y + h + 150],
                  outline=(120, 180, 220), width=2)
        d.arc([x - 60, y + h - 26, x + w + 60, y + h + 150], 180, 360,
              fill=(150, 200, 235), width=2)
        # satellite top-left
        d.rectangle([x + 52, y + 26, x + 92, y + 40], fill=(150, 155, 165))
        d.rectangle([x + 30, y + 30, x + 52, y + 36], fill=(90, 120, 170))
        d.rectangle([x + 92, y + 30, x + 114, y + 36], fill=(90, 120, 170))
        # bright beam down to the missile
        d.polygon([(x + 78, y + 36), (x + 86, y + 36), (x + 196, y + 78),
                   (x + 188, y + 82)], fill=(255, 236, 140))
        # missile
        d.polygon([(x + 196, y + 72), (x + 212, y + 80), (x + 196, y + 88)],
                  fill=(220, 220, 225))
        d.rectangle([x + 176, y + 76, x + 196, y + 84], fill=(180, 185, 195))
        # faint masking launch trail below
        d.line([x + 250, y + h, x + 262, y + 56], fill=(200, 200, 210),
               width=2)
        d.ellipse([x + 258, y + 52, x + 266, y + 60], fill=(255, 200, 120))
    else:
        # low beige base building under a pale sky, flag at right edge
        d.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
        d.rectangle([x, y + 58, x + w, y + h], fill=(150, 148, 108))
        d.rectangle([x + 30, y + 34, x + 250, y + 66], fill=(196, 182, 150))
        d.polygon([(x + 22, y + 36), (x + 258, y + 36), (x + 240, y + 22),
                   (x + 40, y + 22)], fill=(120, 110, 84))
        for wx in range(x + 44, x + 244, 26):
            d.rectangle([wx, y + 44, wx + 12, y + 58], fill=(70, 74, 80))
        # flag stripes at the right edge, clear of the data badge above
        # (badge covers scene y+8..y+32; flag starts at y+48)
        fx = x + w - 34
        for i, col in enumerate(((176, 34, 25), WHITE, (176, 34, 25), WHITE,
                                 (176, 34, 25))):
            d.rectangle([fx, y + 48 + i * 6, fx + 26, y + 54 + i * 6], fill=col)
        d.rectangle([fx, y + 48, fx + 12, y + 60], fill=NAVY)
        f = sans(16)
        d.text((x + w / 2, y + h - 12), "FORT HOOD \u00b7 TEXAS", font=f,
               fill=(40, 40, 36), anchor="mm", stroke_width=1,
               stroke_fill=(40, 40, 36))


def med_scene(d, x, y, w, h, kind):
    d.rectangle([x, y, x + w, y + h], fill=DARKBLUE)
    if kind == 4:
        # big grey jet, nose right, over a dark sea; white rescue boat below
        # visible band: badge covers x>=82 at y<25, pill x>=101 at y>=25
        d.rectangle([x, y, x + w, y + h], fill=(52, 58, 76))
        d.rectangle([x, y + 27, x + w, y + h], fill=(16, 32, 54))
        # tail fin
        d.polygon([(x + 36, y + 13), (x + 44, y + 4), (x + 50, y + 13)],
                  fill=(150, 155, 165))
        # swept main wing, down-back from the fuselage
        d.polygon([(x + 56, y + 14), (x + 70, y + 14), (x + 58, y + 25),
                   (x + 50, y + 25)], fill=(160, 165, 175))
        # fuselage, nose right (badge starts x+79: keep the nose clear)
        d.polygon([(x + 34, y + 13), (x + 70, y + 12), (x + 77, y + 15),
                   (x + 70, y + 18), (x + 34, y + 18)],
                  fill=(195, 200, 210))
        # cockpit window
        d.polygon([(x + 64, y + 13), (x + 72, y + 14), (x + 68, y + 16),
                   (x + 62, y + 16)], fill=(30, 40, 60))
        # tailplane
        d.polygon([(x + 36, y + 16), (x + 46, y + 16), (x + 40, y + 23),
                   (x + 35, y + 23)], fill=(150, 155, 165))
        # rescue boat, bottom-centre
        d.polygon([(x + 52, y + 32), (x + 86, y + 32), (x + 82, y + 38),
                   (x + 56, y + 38)], fill=(235, 235, 235))
        d.rectangle([x + 64, y + 28, x + 74, y + 32], fill=(200, 60, 50))
        d.line([x + 46, y + 35, x + 52, y + 35], fill=(200, 210, 220), width=1)
        d.line([x + 86, y + 35, x + 92, y + 35], fill=(200, 210, 220), width=1)
    elif kind == 5:
        # one LARGE gold coin + steep red falling line behind it
        d.rectangle([x, y, x + w, y + h], fill=(20, 22, 30))
        # falling line; the coin is drawn over its middle
        d.line([x + 34, y + 3, x + 96, y + 38], fill=(220, 60, 45), width=3)
        d.polygon([(x + 96, y + 38), (x + 86, y + 34), (x + 90, y + 40)],
                  fill=(220, 60, 45))
        # coin
        d.ellipse([x + 46, y + 4, x + 78, y + 36], fill=(232, 178, 60),
                  outline=(150, 110, 40), width=2)
        d.ellipse([x + 50, y + 8, x + 74, y + 32], outline=(180, 135, 50),
                  width=1)
        bf = sans(20)
        d.text((x + 62, y + 21), "B", font=bf, fill=(120, 80, 20),
               anchor="mm", stroke_width=1, stroke_fill=(120, 80, 20))
    elif kind == 6:
        # night skyline, lit windows, one missile trail, dam at the bottom
        d.rectangle([x, y, x + w, y + h], fill=(14, 20, 40))
        for sx, sy in ((x + 38, y + 5), (x + 78, y + 4), (x + 94, y + 9)):
            d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=WHITE)
        # missile trail with a bright head
        d.line([x + 40, y + 3, x + 66, y + 22], fill=(255, 200, 120), width=2)
        d.ellipse([x + 62, y + 18, x + 70, y + 26], fill=(255, 220, 140))
        # smoke puff at the trail's top
        d.ellipse([x + 72, y + 2, x + 80, y + 10], fill=(150, 150, 150))
        # buildings with lit windows
        for bx, bw, bh in ((x + 34, 18, 20), (x + 54, 16, 26),
                           (x + 72, 22, 18)):
            d.rectangle([bx, y + 30 - bh, bx + bw, y + 30], fill=(42, 48, 68))
            for wy in range(y + 32 - bh, y + 28, 6):
                d.rectangle([bx + 4, wy, bx + 8, wy + 3], fill=(255, 214, 90))
                d.rectangle([bx + 11, wy, bx + 15, wy + 3],
                            fill=(255, 214, 90))
        # river + dam at the bottom
        d.rectangle([x, y + 30, x + w, y + h], fill=(38, 70, 110))
        d.rectangle([x + 40, y + 31, x + 92, y + 37], fill=(120, 125, 135))
        for dx in (x + 52, x + 64, x + 76):
            d.line([dx, y + 31, dx, y + 37], fill=(90, 95, 105), width=1)
    elif kind == 7:
        # one LARGE red tanker on blue sea, flame + smoke at the funnel
        d.rectangle([x, y, x + w, y + h], fill=(196, 214, 226))
        d.rectangle([x, y + 26, x + w, y + h], fill=(36, 92, 130))
        # smoke above the funnel
        for sx, sy, r in ((x + 82, y + 4, 4), (x + 90, y + 7, 3)):
            d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(180, 180, 180))
        # flame at the funnel top
        d.polygon([(x + 82, y + 13), (x + 87, y + 5), (x + 92, y + 13)],
                  fill=(255, 150, 50))
        d.polygon([(x + 85, y + 13), (x + 87, y + 9), (x + 89, y + 13)],
                  fill=(255, 210, 90))
        # funnel
        d.rectangle([x + 80, y + 13, x + 94, y + 22], fill=(70, 70, 78))
        # hull, bow right
        d.polygon([(x + 36, y + 22), (x + 96, y + 22), (x + 90, y + 34),
                   (x + 40, y + 34)], fill=(150, 42, 34))
        d.rectangle([x + 36, y + 22, x + 96, y + 25], fill=(120, 32, 26))
        # deck containers
        d.rectangle([x + 44, y + 17, x + 60, y + 22], fill=(200, 170, 90))
        d.rectangle([x + 62, y + 18, x + 76, y + 22], fill=(90, 120, 140))
        # wake
        d.line([x + 92, y + 36, x + 98, y + 36], fill=(200, 220, 235), width=1)
    elif kind == 8:
        # one LARGE cratered asteroid, small probe above, blue planet edge
        d.rectangle([x, y, x + w, y + h], fill=(4, 6, 14))
        for sx, sy in ((x + 38, y + 6), (x + 90, y + 5), (x + 100, y + 12)):
            d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=WHITE)
        # planet edge, bottom-right of the visible band
        d.ellipse([x + 84, y + 30, x + 112, y + 58], fill=(70, 120, 180))
        d.ellipse([x + 84, y + 30, x + 112, y + 58], outline=(140, 190, 240),
                  width=1)
        # probe, top-left of the rock
        d.rectangle([x + 38, y + 4, x + 50, y + 11], fill=(200, 200, 205))
        d.rectangle([x + 34, y + 6, x + 38, y + 9], fill=(90, 120, 170))
        d.line([x + 44, y + 11, x + 48, y + 15], fill=(200, 200, 205), width=2)
        # asteroid
        d.ellipse([x + 46, y + 6, x + 80, y + 38], fill=(150, 148, 140))
        for cx, cy, r in ((x + 56, y + 15, 4), (x + 68, y + 26, 4),
                          (x + 70, y + 14, 3), (x + 58, y + 30, 3)):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(118, 116, 108))
    elif kind == 9:
        # dark tunnel mouth (arch) with bright flames inside, smoke above
        d.rectangle([x, y, x + w, y + h], fill=(22, 22, 28))
        # outer arch: semicircle top + straight sides
        d.pieslice([x + 38, y + 2, x + 94, y + 40], 180, 360,
                   fill=(62, 60, 62))
        d.rectangle([x + 38, y + 21, x + 94, y + 40], fill=(62, 60, 62))
        # inner opening, bright orange
        d.pieslice([x + 46, y + 10, x + 86, y + 40], 180, 360,
                   fill=(255, 140, 40))
        d.rectangle([x + 46, y + 25, x + 86, y + 40], fill=(255, 140, 40))
        # flame core
        d.pieslice([x + 54, y + 18, x + 78, y + 40], 180, 360,
                   fill=(255, 205, 80))
        d.rectangle([x + 54, y + 29, x + 78, y + 40], fill=(255, 205, 80))
        # flame tongues
        d.polygon([(x + 58, y + 30), (x + 64, y + 16), (x + 70, y + 30)],
                  fill=(255, 220, 120))
        d.polygon([(x + 68, y + 32), (x + 73, y + 20), (x + 78, y + 32)],
                  fill=(255, 190, 60))
        # smoke above the arch
        for sx, sy, r in ((x + 58, y + 3, 5), (x + 72, y + 2, 6),
                          (x + 84, y + 5, 4)):
            d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(150, 150, 150))
    elif kind == 10:
        # one LARGE laptop, green code on screen, red warning triangle
        d.rectangle([x, y, x + w, y + h], fill=(12, 16, 26))
        # screen
        d.rectangle([x + 38, y + 5, x + 90, y + 30], fill=(24, 34, 52))
        d.rectangle([x + 41, y + 8, x + 87, y + 27], fill=(10, 26, 18))
        # green code lines
        for ly, lw in ((y + 11, 30), (y + 15, 40), (y + 19, 24),
                       (y + 23, 36)):
            d.line([x + 44, ly, x + 44 + lw, ly], fill=(60, 200, 120),
                   width=2)
        # base
        d.polygon([(x + 34, y + 30), (x + 94, y + 30), (x + 98, y + 36),
                   (x + 30, y + 36)], fill=(70, 76, 88))
        # red warning triangle, overlapping the screen's lower right
        d.polygon([(x + 76, y + 14), (x + 92, y + 32), (x + 60, y + 32)],
                  fill=(200, 40, 30))
        d.rectangle([x + 75, y + 21, x + 77, y + 27], fill=WHITE)
        d.ellipse([x + 75, y + 29, x + 77, y + 31], fill=WHITE)
    elif kind == 11:
        # big magnifier over circuit lines
        d.rectangle([x, y, x + w, y + h], fill=(18, 24, 44))
        # faint circuit traces across the band
        for ty in (y + 6, y + 34):
            d.line([x + 34, ty, x + 96, ty], fill=(50, 70, 110), width=1)
        d.line([x + 88, y + 6, x + 88, y + 34], fill=(50, 70, 110), width=1)
        for cx, cy in ((x + 40, y + 6), (x + 88, y + 34), (x + 60, y + 34)):
            d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(90, 140, 200))
        # lens
        d.ellipse([x + 44, y + 4, x + 74, y + 34], fill=(150, 200, 235),
                  outline=(230, 200, 90), width=3)
        # circuit inside the lens
        d.line([x + 50, y + 12, x + 68, y + 12], fill=(20, 60, 120), width=2)
        d.line([x + 50, y + 12, x + 50, y + 26], fill=(20, 60, 120), width=2)
        d.line([x + 68, y + 12, x + 68, y + 26], fill=(20, 60, 120), width=2)
        d.line([x + 50, y + 26, x + 68, y + 26], fill=(20, 60, 120), width=2)
        for cx, cy in ((x + 50, y + 12), (x + 68, y + 12), (x + 59, y + 19)):
            d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(20, 60, 120))
        # handle, down-right
        d.line([x + 72, y + 30, x + 92, y + 40], fill=(230, 200, 90), width=5)
    elif kind == 12:
        # ballot box + three large glossy marbles
        d.rectangle([x, y, x + w, y + h], fill=(232, 226, 210))
        # yellow marble above the box
        d.ellipse([x + 56, y + 1, x + 70, y + 15], fill=(230, 190, 60),
                  outline=WHITE, width=1)
        d.ellipse([x + 59, y + 4, x + 62, y + 7], fill=WHITE)
        # box lid + slot
        d.polygon([(x + 46, y + 15), (x + 80, y + 15), (x + 76, y + 8),
                   (x + 50, y + 8)], fill=(90, 60, 36))
        d.rectangle([x + 58, y + 10, x + 68, y + 13], fill=(30, 30, 30))
        # box body
        d.rectangle([x + 46, y + 15, x + 80, y + 38], fill=(120, 84, 52))
        d.rectangle([x + 46, y + 15, x + 80, y + 18], fill=(140, 100, 62))
        # red + blue marbles flanking the box (pill starts x+98: keep clear)
        d.ellipse([x + 30, y + 23, x + 44, y + 37], fill=(200, 50, 40),
                  outline=WHITE, width=1)
        d.ellipse([x + 33, y + 26, x + 36, y + 29], fill=WHITE)
        d.ellipse([x + 82, y + 23, x + 96, y + 37], fill=(40, 90, 180),
                  outline=WHITE, width=1)
        d.ellipse([x + 85, y + 26, x + 88, y + 29], fill=WHITE)
    else:
        # village huts at dusk, lit doors, one small memorial flame
        d.rectangle([x, y, x + w, y + h], fill=(24, 26, 48))
        for sx, sy in ((x + 40, y + 5), (x + 90, y + 7)):
            d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=WHITE)
        # ground
        d.rectangle([x, y + 34, x + w, y + h], fill=(16, 18, 32))
        # hut 1
        d.rectangle([x + 36, y + 24, x + 62, y + 36], fill=(92, 74, 58))
        d.polygon([(x + 33, y + 25), (x + 65, y + 25), (x + 49, y + 14)],
                  fill=(52, 40, 32))
        d.rectangle([x + 45, y + 28, x + 52, y + 36], fill=(255, 180, 80))
        # hut 2
        d.rectangle([x + 68, y + 26, x + 94, y + 36], fill=(82, 66, 52))
        d.polygon([(x + 65, y + 27), (x + 97, y + 27), (x + 81, y + 17)],
                  fill=(46, 36, 30))
        d.rectangle([x + 77, y + 30, x + 84, y + 36], fill=(255, 180, 80))
        # memorial candle between the huts, flame above it
        d.polygon([(x + 62, y + 28), (x + 65, y + 22), (x + 68, y + 28)],
                  fill=(255, 170, 60))
        d.rectangle([x + 62, y + 28, x + 68, y + 36], fill=(235, 235, 230))


def _scene_img(w, h, kind, hero=True):
    """Draw a scene on its own canvas so nothing can spill past its box."""
    im = Image.new("RGB", (w, h), DARKBLUE)
    dd = ImageDraw.Draw(im)
    if hero:
        hero_scene(dd, 0, 0, w, h, kind)
    else:
        med_scene(dd, 0, 0, w, h, kind)
    return im


# ---------------------------------------------------------------- heroes
def draw_heroes(d, img):
    y0 = 252
    hgt = 296
    cw = 330
    xs = [8, 347, 686]
    for hero, x in zip(HEROES, xs):
        card(d, x, y0, cw, hgt)
        sx, sy, sw, sh = x + 1, y0 + 1, cw - 2, 90
        img.paste(_scene_img(sw, sh, hero["num"], True), (sx, sy))
        num_badge(d, x + 22, y0 + 20, hero["num"], RED, r=17, size=18)
        data_badge(d, x + cw - 9, y0 + 9, hero["badge"], size=15)
        # kicker
        kf = sans(19)
        d.text((x + 12, y0 + 100), hero["kicker"], font=kf, fill=RED,
               anchor="lm", stroke_width=1, stroke_fill=RED)
        # headline, fit to 2 lines
        _, hlines, hsize = fit_text(d, hero["headline"], SERIF, 30, cw - 24,
                                    2, floor=23)
        hf = serif(hsize)
        lh = hsize + 4
        hy = y0 + 120
        for i, ln in enumerate(hlines):
            d.text((x + 12, hy + i * lh + lh / 2), ln, font=hf, fill=INK,
                   anchor="lm")
        # deck, up to 3 lines at 16px
        df = sans(16)
        dlines = wrap(d, hero["deck"], df, cw - 24)[:3]
        dy = hy + len(hlines) * lh + 6
        for i, ln in enumerate(dlines):
            d.text((x + 12, dy + i * 18 + 9), ln, font=df, fill=(64, 64, 60),
                   anchor="lm")
        # why-it-matters band, one line: shrink until lead + reason fit
        # (+2 gap: band must end clear of the CONFIRMED pill at y0+hgt-23)
        wy = dy + len(dlines) * 18 + 2
        d.rectangle([x + 1, wy, x + cw - 1, wy + 22], fill=PALE)
        d.rectangle([x + 1, wy, x + 5, wy + 22], fill=RED)
        wsize = 15
        while wsize > 9:
            lw = tw(d, "Why it matters ", sans(wsize), 1)
            rw = tw(d, hero["why"], sans(wsize))
            if lw + rw <= cw - 24:
                break
            wsize -= 1
        lead_w = tw(d, "Why it matters ", sans(wsize), 1)
        d.text((x + 12, wy + 11), "Why it matters", font=sans(wsize),
               fill=RED, anchor="lm", stroke_width=1, stroke_fill=RED)
        d.text((x + 12 + lead_w, wy + 11), hero["why"], font=sans(wsize),
               fill=INK, anchor="lm")
        # bottom line: source left, pill right
        sf = sans(14)
        d.text((x + 12, y0 + hgt - 12), hero["source"], font=sf, fill=GREY,
               anchor="lm")
        pw = pill_w(d, "CONFIRMED", size=14)
        pill(d, x + cw - 12 - pw, y0 + hgt - 23, "CONFIRMED", GREEN, size=14)


# ---------------------------------------------------------------- mediums
def draw_mediums(d, img):
    cw = 195
    xs = [8, 211, 414, 617, 820]
    ys = [548, 680]
    for row, y0 in enumerate(ys):
        for col, x in enumerate(xs):
            m = MEDIUMS[row * 5 + col]
            card(d, x, y0, cw, 132)
            sx, sy, sw, sh = x + 1, y0 + 1, cw - 2, 40
            img.paste(_scene_img(sw, sh, m["num"], False), (sx, sy))
            num_badge(d, x + 18, y0 + 16, m["num"], NAVY, r=14, size=14)
            # badge at y0+3 (ends y0+24) so it clears the pill at y0+25
            data_badge(d, x + cw - 7, y0 + 3, m["badge"], size=12)
            pw = pill_w(d, m["pill"], size=12)
            pill(d, x + cw - 7 - pw, y0 + 41 - 16, m["pill"], m["pfill"],
                 size=12)
            # kicker
            kf = sans(13)
            d.text((x + 8, y0 + 52), m["kicker"], font=kf, fill=RED,
                   anchor="lm", stroke_width=1, stroke_fill=RED)
            # headline, fit to 2 lines
            _, hlines, hsize = fit_text(d, m["headline"], SERIF, 19, cw - 16,
                                        2, floor=14)
            hf = serif(hsize)
            lh = hsize + 2
            hy = y0 + 62
            for i, ln in enumerate(hlines):
                d.text((x + 8, hy + i * lh + lh / 2), ln, font=hf, fill=INK,
                       anchor="lm")
            # deck, fit to 2 lines; uniform 2px gap + leading, and it must
            # end >=4px above the card bottom (y0+128) — shrink if needed
            _, dlines, dsize = fit_text(d, m["deck"], SANS, 11, cw - 16, 2,
                                        floor=8)
            df = sans(dsize)
            dlh = dsize + 1
            dy = hy + len(hlines) * lh + 2
            while dsize > 8 and dy + len(dlines) * dlh > y0 + 128:
                dsize -= 1
                df = sans(dsize)
                dlh = dsize + 1
            for i, ln in enumerate(dlines):
                d.text((x + 8, dy + i * dlh + dlh / 2), ln, font=df,
                       fill=(64, 64, 60), anchor="lm")


# ---------------------------------------------------------------- map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-80, 73), (-75, 72), (-70, 62), (-65, 60), (-55, 52), (-60, 47),
     (-70, 42), (-75, 35), (-80, 32), (-81, 26), (-84, 30), (-90, 29),
     (-97, 26), (-97, 16), (-94, 16), (-90, 14), (-86, 12), (-83, 9),
     (-79, 9), (-92, 15), (-105, 20), (-110, 23), (-114, 28), (-120, 34),
     (-125, 40), (-124, 48), (-130, 55), (-145, 60), (-158, 58), (-165, 60)],
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54),
     (-66, -55), (-65, -45), (-62, -41), (-57, -38), (-52, -33), (-48, -28),
     (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2),
     (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-77, 8)],
    [(-17, 15), (-16, 20), (-15, 27), (-10, 31), (-5, 35), (0, 36),
     (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (35, 28), (37, 22),
     (39, 18), (43, 12), (48, 11), (51, 12), (44, 5), (41, 0), (40, -5),
     (40, -12), (36, -18), (33, -26), (28, -33), (20, -35), (17, -32),
     (15, -27), (12, -18), (13, -12), (9, -1), (9, 4), (-8, 4), (-13, 8),
     (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 49), (0, 51),
     (3, 53), (8, 57), (10, 59), (5, 60), (5, 62), (12, 65), (18, 69),
     (25, 71), (30, 70), (32, 68), (35, 66), (40, 64), (45, 66), (50, 68),
     (55, 68), (60, 69), (65, 69), (68, 66), (60, 62), (55, 58), (50, 55),
     (45, 52), (40, 50), (35, 48), (30, 46), (28, 44), (23, 40), (22, 37),
     (20, 39), (15, 38), (12, 42), (8, 44), (3, 42), (0, 38), (-2, 37),
     (-6, 36)],
    [(32, 68), (40, 68), (50, 69), (60, 69), (68, 66), (75, 72), (85, 74),
     (95, 76), (105, 77), (115, 76), (125, 74), (135, 72), (145, 71),
     (155, 70), (162, 66), (170, 66), (178, 65), (178, 62), (170, 60),
     (162, 60), (158, 55), (150, 60), (142, 55), (140, 50), (135, 45),
     (130, 40), (127, 35), (122, 32), (120, 28), (115, 22), (110, 20),
     (108, 15), (105, 10), (103, 8), (100, 7), (98, 10), (95, 15), (92, 20),
     (89, 22), (86, 20), (82, 17), (80, 13), (77, 8), (75, 10), (72, 20),
     (68, 22), (65, 25), (60, 25), (57, 26), (54, 27), (52, 29), (50, 30),
     (48, 30), (44, 29), (42, 28), (40, 30), (38, 32), (36, 36), (33, 36),
     (30, 36), (28, 38), (26, 40), (23, 40), (26, 44), (28, 46), (30, 48),
     (32, 50), (35, 52), (38, 55), (40, 58), (42, 62), (45, 65), (40, 68)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
]


def _inside(px, py, poly):
    ins = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > py) != (yj > py)) and \
                (px < (xj - xi) * (py - yi) / (yj - yi) + xi):
            ins = not ins
        j = i
    return ins


def draw_map(d):
    x0, y0, w, h = 8, 812, 400, 160
    card(d, x0, y0, w, h)
    tf = sans(18)
    d.text((x0 + 12, y0 + 14), "Where it happened", font=tf, fill=NAVY,
           anchor="lm", stroke_width=1, stroke_fill=NAVY)
    sf = sans(13)
    sub = "pins = story numbers \u00b7 red = lead"
    d.text((x0 + 12 + tw(d, "Where it happened  ", tf, 1), y0 + 15), sub,
           font=sf, fill=GREY, anchor="lm")
    mx, my, mw, mh = x0 + 8, y0 + 30, w - 16, h - 38
    d.rectangle([mx, my, mx + mw, my + mh], fill=SEA)
    # dotted continents (lon -180..180, lat -55..83)
    polys = []
    for poly in CONTINENTS:
        pts = [(mx + (lon + 180) / 360 * mw, my + (83 - lat) / 138 * mh)
               for lon, lat in poly]
        polys.append(pts)
    step = 6
    yy = my + 3
    while yy < my + mh:
        xx = mx + 3
        while xx < mx + mw:
            lon = (xx - mx) / mw * 360 - 180
            lat = 83 - (yy - my) / mh * 138
            if any(_inside(lon, lat, poly) for poly in CONTINENTS):
                d.ellipse([xx - 1, yy - 1, xx + 1, yy + 1], fill=LANDDOT)
            xx += step
        yy += step
    # pins
    for num, lat, lon, hero in PINS:
        px = mx + (lon + 180) / 360 * mw
        py = my + (83 - lat) / 138 * mh
        dx, dy = PIN_NUDGE.get(num, (0, 0))
        px += dx
        py += dy
        px = min(max(px, mx + 11), mx + mw - 11)
        py = min(max(py, my + 11), my + mh - 11)
        r = 10
        d.ellipse([px - r, py - r, px + r, py + r],
                  fill=RED if hero else NAVY, outline=WHITE, width=2)
        pf = sans(10 if num < 10 else 9)
        d.text((px, py + 1), str(num), font=pf, fill=WHITE, anchor="mm",
               stroke_width=1, stroke_fill=WHITE)


# ---------------------------------------------------------------- also
def draw_also(d):
    x0, y0, w, h = 416, 812, 600, 160
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=6, fill=NAVY)
    tf = sans(20)
    d.text((x0 + 12, y0 + 16), "Also on Saturday 5 December", font=tf,
           fill=GOLD, anchor="lm", stroke_width=1, stroke_fill=GOLD)
    cols = [(x0 + 12, ALSO_LEFT), (x0 + 310, ALSO_RIGHT)]
    top = y0 + 32
    for cx, items in cols:
        col_w = 282
        # uniform column size: largest that fits the longest line
        size = 12
        while size > 9:
            f = sans(size)
            ok = True
            for num, place, head, src in items:
                line = "%d  %s  %s  %s" % (num, place, head, src)
                if tw(d, line, f, 1) > col_w:
                    ok = False
                    break
            if ok:
                break
            size -= 1
        f = sans(size)
        lh = 11.2
        for i, (num, place, head, src) in enumerate(items):
            cy = top + i * lh + lh / 2
            x = cx
            d.text((x, cy), str(num), font=f, fill=GOLD, anchor="lm",
                   stroke_width=1, stroke_fill=GOLD)
            x += tw(d, str(num) + "  ", f, 1)
            d.text((x, cy), place, font=f, fill=GOLD, anchor="lm",
                   stroke_width=1, stroke_fill=GOLD)
            x += tw(d, place + "  ", f, 1)
            d.text((x, cy), head, font=f, fill=WHITE, anchor="lm")
            x += tw(d, head + "  ", f)
            d.text((x, cy), src, font=f, fill=(150, 150, 150), anchor="lm")


# ---------------------------------------------------------------- footer
def draw_footer(d):
    # date-check line, two lines at 13px
    y0 = 972
    d.rectangle([8, y0 + 2, 12, y0 + 26], fill=RED)
    lead = "Date check \u00b7 not 5 Dec: "
    lf = sans(13)
    bf = sans(12)
    items = " \u00b7 ".join(DATE_ITEMS)
    full = items + "  \u00b7  " + CARRIED
    # line 1: lead + as much of full as fits; line 2: the rest
    w1 = 1008 - 18 - tw(d, lead, lf, 1) - 20
    l1 = wrap(d, full, bf, w1)
    # wrap returns lines for the whole text; take first line for row 1
    first = l1[0]
    rest = full[len(first):].strip(" \u00b7")
    d.text((18, y0 + 8), lead, font=lf, fill=RED, anchor="lm",
           stroke_width=1, stroke_fill=RED)
    lx = 18 + tw(d, lead, lf, 1)
    d.text((lx, y0 + 8), first, font=bf, fill=INK, anchor="lm")
    if rest:
        d.text((18, y0 + 21), rest, font=bf, fill=INK, anchor="lm")
    # legend line
    y1 = 998
    x = 18
    lf2 = sans(12)
    for text, fill, defin in (("CONFIRMED", GREEN, "2+ outlets"),
                              ("OFFICIAL", BLUE, "gov't / army"),
                              ("REPORTED", OCHRE, "one outlet"),
                              ("CLAIM", PURPLE, "unverified")):
        pw = pill(d, x, y1 + 3, text, fill, size=11, h=16)
        x += pw + 5
        d.text((x, y1 + 11), defin, font=lf2, fill=INK, anchor="lm")
        x += tw(d, defin, lf2) + 14
    close = "A record, not a forecast: compiled 6 Dec from 5 Dec reports"
    cf = sans(12)
    d.text((1008, y1 + 11), close, font=cf, fill=RED, anchor="rm",
           stroke_width=1, stroke_fill=RED)


# ---------------------------------------------------------------- main
def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_strip(d)
    draw_timeline(d)
    draw_heroes(d, img)
    draw_mediums(d, img)
    draw_map(d)
    draw_also(d)
    draw_footer(d)
    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
