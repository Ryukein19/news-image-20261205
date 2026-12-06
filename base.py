import os

from PIL import ImageFont

W = H = 1024

PAPER = (245, 240, 230)
INK = (43, 43, 38)
NAVY = (31, 42, 68)
NAVY_DK = (20, 28, 48)
RED = (124, 26, 26)
GOLD = (196, 141, 44)
SEA = (220, 232, 236)
LINE = (180, 172, 154)
WHITE = (255, 255, 255)
MUTED = (110, 104, 90)
GREEN = (60, 140, 60)
SLATE = (58, 63, 74)

TAG_FILL = {
    "CONFIRMED": (46, 110, 46),
    "CLAIM": (124, 26, 26),
    "REPORTED": (58, 63, 74),
    "OFFICIAL": (31, 42, 68),
}

_FONT_CACHE = {}


def _font_path(name, bold):
    if name == "serif":
        return "./fonts/PlayfairDisplay-Bold.ttf"
    if bold:
        for cand in ("./fonts/Inter-Bold.ttf", "./fonts/Inter-Regular.ttf"):
            if os.path.exists(cand):
                return cand
    return "./fonts/Inter-Regular.ttf"


def font(name, size, bold=False):
    if name.endswith("_bold"):
        name, bold = name[:-5], True
    key = (str(name), int(size), bool(bold))
    if key not in _FONT_CACHE:
        _FONT_CACHE[key] = ImageFont.truetype(_font_path(name, bold), int(size))
    return _FONT_CACHE[key]


def wrap(text, fnt, width, max_lines=None):
    def text_w(s):
        try:
            return fnt.getlength(s)
        except AttributeError:
            b = fnt.getbbox(s)
            return b[2] - b[0]

    lines = []
    for raw in str(text).split("\n"):
        cur = ""
        for word in raw.split():
            trial = word if not cur else cur + " " + word
            if text_w(trial) <= width:
                cur = trial
                continue
            if cur:
                lines.append(cur)
                cur = ""
            if text_w(word) <= width:
                cur = word
                continue
            while len(word) > 1 and text_w(word) > width:
                lo, hi, fit = 1, len(word), 1
                while lo <= hi:
                    mid = (lo + hi) // 2
                    if text_w(word[:mid]) <= width:
                        fit = mid
                        lo = mid + 1
                    else:
                        hi = mid - 1
                lines.append(word[:fit])
                word = word[fit:]
            cur = word
        lines.append(cur)
    return lines[:max_lines] if max_lines else lines


def draw_lines(d, lines, x, y, fnt, color, lh):
    yy = y
    for line in lines:
        d.text((x, yy), line, font=fnt, fill=color)
        yy += lh
    return yy - y


def tag_bar(d, x, y, w, tag, color=None):
    fill = color if isinstance(color, tuple) else TAG_FILL[tag]
    d.rectangle([x, y, x + w - 1, y + 11], fill=fill)
    d.text(
        (x + 8, y + 5),
        str(tag).upper(),
        font=font("sans", 12, True),
        fill=WHITE,
        anchor="lm",
        stroke_width=1,
        stroke_fill=WHITE,
    )
    return y + 10
def scene_siege(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=PAPER)
    d.ellipse([x+int(w*0.68), y+int(h*0.1), x+int(w*0.86), y+int(h*0.28)], fill=RED)
    d.rectangle([x+int(w*0.08), y+int(h*0.42), x+int(w*0.38), y+int(h*0.72)], fill=NAVY_DK)
    d.rectangle([x+int(w*0.44), y+int(h*0.32), x+int(w*0.78), y+int(h*0.72)], fill=NAVY)
    d.polygon([(x+int(w*0.55), y+int(h*0.14)), (x+int(w*0.67), y+int(h*0.32)), (x+int(w*0.43), y+int(h*0.32))], fill=NAVY_DK)
    d.line([x+int(w*0.61), y+int(h*0.14), x+int(w*0.61), y+int(h*0.04)], fill=INK, width=4)
    d.rectangle([x, y+int(h*0.72), x+w, y+h], fill=MUTED)
    for i in range(8): d.line([x+int(w*(i+0.5)/8), y+int(h*0.72), x+int(w*(i+0.5)/8), y+int(h*0.88)], fill=INK, width=3)

def scene_orbit(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=NAVY)
    for i in range(5): d.ellipse([x+int(w*(0.04+i*0.05)), y+int(h*(0.07+(i%3)*0.05)), x+int(w*(0.06+i*0.05)), y+int(h*(0.11+(i%3)*0.05))], fill=WHITE)
    bx, by = x+int(w*0.28), y+int(h*0.28)
    d.rectangle([bx-int(w*0.16), by-int(h*0.03), bx+int(w*0.16), by+int(h*0.03)], fill=GOLD)
    d.rectangle([bx-int(w*0.07), by-int(h*0.055), bx+int(w*0.07), by+int(h*0.055)], fill=WHITE)
    d.polygon([(bx+int(w*0.07), by+int(h*0.04)), (x+int(w*0.6), y+int(h*0.7)), (x+int(w*0.5), y+int(h*0.67))], fill=RED)
    d.rectangle([x+int(w*0.55), y+int(h*0.69), x+int(w*0.595), y+int(h*0.85)], fill=GOLD)
    d.polygon([(x+int(w*0.545), y+int(h*0.85)), (x+int(w*0.6), y+int(h*0.85)), (x+int(w*0.5725), y+int(h*0.91))], fill=RED)

def scene_execution(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=MUTED)
    d.rectangle([x, y+int(h*0.78), x+w, y+h], fill=INK)
    d.polygon([(x+int(w*0.38), y), (x+int(w*0.6), y), (x+int(w*0.8), y+int(h*0.78)), (x+int(w*0.2), y+int(h*0.78))], fill=GOLD)
    cx, cy = x+int(w*0.49), y+int(h*0.78)
    d.rectangle([cx-int(w*0.08), cy-int(h*0.34), cx+int(w*0.08), cy], fill=NAVY_DK)
    d.rectangle([cx-int(w*0.12), cy-int(h*0.14), cx+int(w*0.12), cy-int(h*0.09)], fill=INK)
    d.line([x+int(w*0.49), y, x+int(w*0.49), y+int(h*0.13)], fill=INK, width=4)
    d.ellipse([x+int(w*0.45), y+int(h*0.13), x+int(w*0.53), y+int(h*0.23)], fill=GOLD)

def scene_jet(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=SEA)
    d.rectangle([x, y+int(h*0.62), x+w, y+h], fill=NAVY)
    d.polygon([(x+int(w*0.15), y+int(h*0.45)), (x+int(w*0.7), y+int(h*0.38)), (x+int(w*0.82), y+int(h*0.45)), (x+int(w*0.7), y+int(h*0.5))], fill=MUTED)
    d.polygon([(x+int(w*0.15), y+int(h*0.43)), (x+int(w*0.05), y+int(h*0.46)), (x+int(w*0.15), y+int(h*0.49))], fill=GOLD)
    d.polygon([(x+int(w*0.4), y+int(h*0.44)), (x+int(w*0.55), y+int(h*0.3)), (x+int(w*0.58), y+int(h*0.44))], fill=MUTED)
    d.polygon([(x+int(w*0.35), y+int(h*0.46)), (x+int(w*0.45), y+int(h*0.62)), (x+int(w*0.5), y+int(h*0.46))], fill=MUTED)
    d.ellipse([x+int(w*0.72), y+int(h*0.43), x+int(w*0.8), y+int(h*0.47)], fill=NAVY_DK)

def scene_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=NAVY)
    cx, cy, r = x+w//2, y+h//2, int(min(w, h)*0.36)
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=GOLD)
    d.ellipse([cx-int(r*0.72), cy-int(r*0.72), cx+int(r*0.72), cy+int(r*0.72)], fill=PAPER)
    d.ellipse([cx-int(r*0.62), cy-int(r*0.62), cx+int(r*0.62), cy+int(r*0.62)], fill=GOLD)
    ax0, ax1 = cx-int(r*0.3), cx+int(r*0.3)
    d.rectangle([ax0-int(r*0.06), cy-int(r*0.55), ax1+int(r*0.06), cy-int(r*0.25)], fill=RED)
    d.polygon([(ax0, cy-int(r*0.3)), (ax1, cy-int(r*0.3)), (cx, cy+int(r*0.5))], fill=RED)

def scene_dam(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=SEA)
    d.rectangle([x, y+int(h*0.55), x+w, y+h], fill=NAVY)
    d.polygon([(x+int(w*0.6), y+int(h*0.25)), (x+w, y+int(h*0.45)), (x+w, y+h), (x+int(w*0.6), y+h)], fill=MUTED)
    bx, by = x+int(w*0.78), y+int(h*0.5)
    d.ellipse([bx-int(w*0.055), by-int(w*0.055), bx+int(w*0.055), by+int(w*0.055)], fill=GOLD)
    d.ellipse([bx-int(w*0.03), by-int(w*0.03), bx+int(w*0.03), by+int(w*0.03)], fill=RED)
    for i in range(6): d.line([bx, by, x+int(w*(0.62+0.07*i)), y+int(h*(0.3+0.07*i))], fill=GOLD, width=3)

def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=SEA)
    d.rectangle([x, y+int(h*0.6), x+w, y+h], fill=NAVY)
    d.rectangle([x+int(w*0.1), y+int(h*0.44), x+int(w*0.85), y+int(h*0.62)], fill=NAVY_DK)
    d.rectangle([x+int(w*0.66), y+int(h*0.3), x+int(w*0.8), y+int(h*0.44)], fill=NAVY_DK)
    d.rectangle([x+int(w*0.71), y+int(h*0.2), x+int(w*0.73), y+int(h*0.3)], fill=GOLD)
    d.polygon([(x+int(w*0.22), y+int(h*0.44)), (x+int(w*0.3), y+int(h*0.3)), (x+int(w*0.36), y+int(h*0.44)), (x+int(w*0.42), y+int(h*0.32)), (x+int(w*0.46), y+int(h*0.44))], fill=GOLD)
    d.polygon([(x+int(w*0.26), y+int(h*0.44)), (x+int(w*0.31), y+int(h*0.36)), (x+int(w*0.36), y+int(h*0.44)), (x+int(w*0.41), y+int(h*0.37)), (x+int(w*0.43), y+int(h*0.44))], fill=RED)

def scene_asteroid(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=NAVY_DK)
    for i in range(26):
        sx, sy = x+(i*197) % max(1, w-4), y+(i*131) % max(1, h-4)
        d.rectangle([sx, sy, sx+2, sy+2], fill=WHITE if i % 5 else GOLD)
    d.polygon([(x+w*.34, y+h*.56), (x+w*.54, y+h*.24), (x+w*.8, y+h*.44), (x+w*.73, y+h*.76), (x+w*.44, y+h*.8)], fill=MUTED, outline=INK)
    d.ellipse([x+w*.5, y+h*.44, x+w*.6, y+h*.53], fill=NAVY_DK); d.ellipse([x+w*.4, y+h*.62, x+w*.47, y+h*.7], fill=INK)
    d.line([(x+w*.16, y+h*.24), (x+w*.42, y+h*.42)], fill=GOLD, width=2)
    d.rectangle([x+w*.12, y+h*.16, x+w*.2, y+h*.24], fill=GOLD); d.rectangle([x+w*.09, y+h*.13, x+w*.13, y+h*.17], fill=RED)

def scene_fire(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=INK)
    for i in range(5):
        d.ellipse([x+w*.1*i, y+h*.07*i, x+w*(1-.1*i), y+h*(1-.07*i)], outline=MUTED if i % 2 else NAVY, width=2)
    d.polygon([(x+w*.18, y+h), (x+w*.28, y+h*.55), (x+w*.36, y+h*.8), (x+w*.44, y+h*.42), (x+w*.54, y+h*.82), (x+w*.62, y+h*.5), (x+w*.72, y+h)], fill=RED)
    d.polygon([(x+w*.32, y+h), (x+w*.42, y+h*.6), (x+w*.5, y+h*.76), (x+w*.58, y+h*.6), (x+w*.66, y+h)], fill=GOLD)
    d.rectangle([x+w*.42, y+h*.84, x+w*.58, y+h], fill=GOLD)

def scene_hack(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=INK)
    d.rectangle([x+w*.06, y+h*.07, x+w*.94, y+h*.93], fill=NAVY_DK, outline=MUTED, width=3)
    for i in range(7):
        yy = y+h*(.14+.095*i)
        d.rectangle([x+w*.1, yy, x+w*(.1+.07*(2+(i*5) % 6)), yy+h*.03], fill=(90,220,120))
    d.rectangle([x+w*.06, y+h*.78, x+w*.94, y+h*.88], fill=RED)
    d.rectangle([x+w*.47, y+h*.8, x+w*.53, y+h*.845], fill=WHITE)
    d.rectangle([x+w*.47, y+h*.855, x+w*.53, y+h*.865], fill=WHITE)

def scene_spy(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=SEA)
    d.rectangle([x, y+h*.8, x+w, y+h], fill=NAVY)
    d.polygon([(x+w*.42, y+h*.3), (x+w*.58, y+h*.3), (x+w*.56, y+h*.4), (x+w*.68, y+h*.47), (x+w*.66, y+h*.8), (x+w*.34, y+h*.8), (x+w*.32, y+h*.47), (x+w*.44, y+h*.4)], fill=INK)
    d.polygon([(x+w*.33, y+h*.3), (x+w*.4, y+h*.21), (x+w*.6, y+h*.21), (x+w*.67, y+h*.3)], fill=INK)
    d.line([(x+w*.5, y+h*.21), (x+w*.5, y+h*.1)], fill=INK, width=3)
    for i in range(3):
        r = min(w, h)*(.04+.03*i)
        d.ellipse([x+w*.5-r, y+h*.1-r, x+w*.5+r, y+h*.1+r], outline=GOLD, width=3)

def scene_vote(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=PAPER)
    d.rectangle([x+w*.3, y+h*.2, x+w*.5, y+h*.46], fill=WHITE, outline=MUTED, width=2)
    d.rectangle([x+w*.18, y+h*.4, x+w*.82, y+h*.86], fill=WHITE, outline=INK, width=3)
    d.rectangle([x+w*.36, y+h*.46, x+w*.64, y+h*.5], fill=INK)
    d.line([(x+w*.34, y+h*.66), (x+w*.45, y+h*.78), (x+w*.68, y+h*.5)], fill=(40,170,90), width=max(2, int(w*.012)), joint="curve")
    d.ellipse([x+w*.68, y+h*.1, x+w*.86, y+h*.32], fill=(110,60,160), outline=INK, width=2)
    d.ellipse([x+w*.72, y+h*.14, x+w*.77, y+h*.19], fill=WHITE)

def scene_raid(d, x, y, w, h):
    d.rectangle([x, y, x+w, y+h], fill=NAVY_DK)
    d.rectangle([x, y+h*.72, x+w, y+h], fill=INK)
    d.ellipse([x+w*.28, y+h*.5, x+w*.72, y+h*.98], fill=(205,95,20))
    d.polygon([(x+w*.1, y+h*.72), (x+w*.26, y+h*.48), (x+w*.44, y+h*.72)], fill=NAVY, outline=MUTED)
    d.polygon([(x+w*.56, y+h*.72), (x+w*.74, y+h*.46), (x+w*.92, y+h*.72)], fill=NAVY, outline=MUTED)
    d.polygon([(x+w*.42, y+h*.8), (x+w*.5, y+h*.58), (x+w*.58, y+h*.8)], fill=RED)
    d.polygon([(x+w*.46, y+h*.8), (x+w*.5, y+h*.66), (x+w*.54, y+h*.8)], fill=GOLD)
    d.rectangle([x+w*.2, y+h*.6, x+w*.23, y+h*.66], fill=GOLD); d.rectangle([x+w*.68, y+h*.58, x+w*.71, y+h*.64], fill=GOLD)

from map_data import CONTINENTS, PIN_OFFSETS


def point_in_poly(x, y, poly):
    inside = False
    n = len(poly)
    if n < 3:
        return False
    j = n - 1
    for i in range(n):
        xi, yi = poly[i][0], poly[i][1]
        xj, yj = poly[j][0], poly[j][1]
        if (yi > y) != (yj > y):
            xint = (xj - xi) * (y - yi) / float(yj - yi) + xi
            if x < xint:
                inside = not inside
        j = i
    return inside


def draw_map(d, x, y, w, h, pins):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    for py in range(int(y), int(y + h), 6):
        for px in range(int(x), int(x + w), 6):
            lon = -180.0 + (px - x) * 360.0 / float(w)
            lat = 75.0 - (py - y) * 130.0 / float(h)
            for poly in CONTINENTS:
                if point_in_poly(lon, lat, poly):
                    d.rectangle([px, py, px + 1, py + 1], fill=(90, 130, 130))
                    break
    f = font("sans", 10, True)
    for lon, lat, label in pins:
        cx = x + (lon + 180.0) * w / 360.0
        cy = y + (75.0 - lat) * h / 130.0
        parts = str(label).split()
        tok = parts[0] if parts else ""
        try:
            n = int(tok)
        except ValueError:
            n = None
        off = (0, 0)
        if n is not None:
            if n in PIN_OFFSETS:
                off = PIN_OFFSETS[n]
            elif str(n) in PIN_OFFSETS:
                off = PIN_OFFSETS[str(n)]
        ox = cx + off[0]
        oy = cy + off[1]
        if (ox, oy) != (cx, cy):
            d.line([ox, oy, cx, cy], fill=WHITE, width=1)
        d.ellipse([ox - 8, oy - 8, ox + 8, oy + 8], fill=RED)
        if tok:
            bx0, by0, bx1, by1 = d.textbbox((0, 0), tok, font=f)
            d.text((ox - (bx0 + bx1) / 2.0, oy - (by0 + by1) / 2.0), tok,
                   font=f, fill=WHITE)


SCENES = {
    "siege": scene_siege,
    "orbit": scene_orbit,
    "execution": scene_execution,
    "jet": scene_jet,
    "bitcoin": scene_bitcoin,
    "dam": scene_dam,
    "tanker": scene_tanker,
    "asteroid": scene_asteroid,
    "fire": scene_fire,
    "hack": scene_hack,
    "spy": scene_spy,
    "vote": scene_vote,
    "raid": scene_raid,
}


def draw_scene(d, kind, x, y, w, h):
    SCENES[kind](d, x, y, w, h)


def serif(size, bold=True):
    return font("serif", size, bold)


def sans(size, bold=False):
    return font("sans", size, bold)
