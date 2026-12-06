"""render.py — v6 layout part 1+2. Run: python3 render.py -> entry.png"""
import os
from stories import HEROES, MEDIUMS, BRIEFS, STRIP, UTC, PINS, DATE_CHECK
from base import W, H, PAPER, INK, NAVY, NAVY_DK, RED, GOLD, SEA, LINE, WHITE, MUTED, GREEN, SLATE, TAG_FILL, font, serif, sans, wrap, draw_lines, tag_bar, draw_scene, draw_map
from map_data import CONTINENTS, PIN_OFFSETS
from PIL import Image, ImageDraw

def draw_masthead(d):
    d.rectangle([0, 0, W - 1, 63], fill=NAVY)
    t1 = "Saturday 5 December 2026"
    d.text((W / 2, 24), t1, font=font("serif", 44), fill=WHITE, anchor="mm")
    t2 = "THE WORLD IN ONE DAY \u00b7 29 SOURCED STORIES \u00b7 TIMES UTC"
    d.text((W / 2, 53), t2, font=font("sans", 13), fill=GOLD, anchor="mm")
    return 64


def draw_strip(d, y):
    cols = [GOLD, (92, 16, 36), (60, 140, 60), (10, 82, 82), (70, 130, 200), NAVY]
    f_num = font("serif_bold", 40)
    f_lab = font("sans_bold", 11)
    cw = W / 6.0
    n = min(6, len(STRIP))
    for i in range(n):
        item = STRIP[i]
        if isinstance(item, dict):
            num = str(item.get("num") or item.get("value") or item.get("n") or "")
            label = item.get("label") or item.get("text") or ""
        else:
            num, label = str(item[0]), str(item[1])
        cx = (i + 0.5) * cw
        d.text((cx, y + 26), num, font=f_num, fill=cols[i], anchor="mm")
        d.text((cx, y + 62), label, font=f_lab, fill=INK, anchor="mm")
    return y + 80


def draw_utc(d, y):
    f_lab = font("sans_bold", 13)
    f_itm = font("sans", 15)
    label = "5 DEC UTC"
    d.text((8, y + 9), label, font=f_lab, fill=NAVY)
    x0 = 8 + d.textlength(label, font=f_lab) + 24
    items = list(UTC)[:4]
    if items:
        span = (W - 8 - x0) / float(len(items))
        for i, it in enumerate(items):
            if isinstance(it, dict):
                t = it.get("time") or it.get("t") or ""
                txt = it.get("text") or it.get("txt") or it.get("label") or ""
            elif isinstance(it, str):
                t, txt = "", it
            else:
                t, txt = str(it[0]), str(it[1])
            line = ("%s %s" % (t, txt)).strip()
            d.text((x0 + i * span, y + 8), line, font=f_itm, fill=INK)
    return y + 32


def draw_heroes(d, y):
    kinds = ("siege", "orbit", "execution")
    cw = (W - 32) // 3
    PAD = 12
    TAG_H = 14
    HL_LH = 26
    DK_LH = 15
    f_h = font("serif_bold", 26)
    f_dk = font("sans", 14)
    f_b = font("sans_bold", 12)
    f_s = font("sans", 11)
    for i in range(3):
        h = HEROES[i]
        x = 8 + i * (cw + 8)
        kind = h.get("kind") or kinds[i]
        tag = h.get("tag") or h.get("label") or ""
        headline = h.get("headline") or h.get("title") or ""
        deck = h.get("deck") or h.get("summary") or ""
        badge = h.get("badge") or ""
        source = h.get("src") or ""
        col = h.get("color") or TAG_FILL
        d.rectangle([x, y, x + cw - 1, y + 247], fill=WHITE)
        draw_scene(d, kind, x, y, cw, 106)
        tag_bar(d, x, y + 106, cw, tag, col)
        hy = y + 106 + TAG_H + 2
        for line in wrap(headline, f_h, cw - 2 * PAD)[:2]:
            d.text((x + PAD, hy), line, font=f_h, fill=INK)
            hy += HL_LH
        dy = hy + 2
        for line in wrap(deck, f_dk, cw - 2 * PAD)[:3]:
            d.text((x + PAD, dy), line, font=f_dk, fill=INK)
            dy += DK_LH
        by = dy + 1
        d.text((x + PAD, by), badge, font=f_b, fill=RED)
        d.text((x + PAD, by + 13), source, font=f_s, fill=MUTED)
    return y + 248

import stories
import base
import map_data
from PIL import Image, ImageDraw, ImageFont


def draw_mediums(d, y):
    kinds = ["jet", "bitcoin", "dam", "tanker", "asteroid",
             "fire", "hack", "spy", "vote", "raid"]
    gap = 8
    cw = (1024 - 48) / 5          # six 8px gutters: left, 4 inner, right
    pad = 10
    scene_h = 40
    tag_h = 14
    head_lh, deck_lh, src_lh = 19, 13, 12
    f_head = base.serif(17, bold=True)
    f_deck = base.sans(11)
    f_src = base.sans(10)
    ch = 130

    for i, kind in enumerate(kinds):
        m = stories.MEDIUMS[i]
        cx = 8 + (i % 5) * (cw + gap)
        cy = y + (i // 5) * (ch + gap)

        base.draw_scene(d, kind, cx, cy, cw, scene_h)
        base.tag_bar(d, cx, cy + scene_h, cw, m["tag"])

        ty = cy + scene_h + tag_h + 4
        for ln in base.wrap(m["headline"], f_head, cw - 2 * pad, 2):
            d.text((cx + pad, ty), ln, font=f_head, fill=base.INK)
            ty += head_lh

        dy = cy + scene_h + tag_h + 4 + 2 * head_lh + 3
        d.text((cx + pad, dy),
               base.wrap(m["deck"], f_deck, cw - 2 * pad, 1)[0],
               font=f_deck, fill=base.INK)

        sy = cy + ch - 4 - src_lh
        d.text((cx + pad, sy), m["src"], font=f_src, fill=base.MUTED)

    return y + 2 * ch + gap


def draw_briefs(d, y):
    margin, colw, colgap = 24, 472, 32
    pitch = 14
    f_hdr = base.sans(13, bold=True)
    f_brf = base.sans(12)
    f_tag = base.sans(12, bold=True)

    d.text((margin, y), "ALSO ON 5 DECEMBER · C = CONFIRMED / R = REPORTED",
           font=f_hdr, fill=base.NAVY)

    by = y + 18
    for i, b in enumerate(stories.BRIEFS[:16]):
        bx = margin + (i // 8) * (colw + colgap)
        ly = by + (i % 8) * pitch
        _bt, _bs, _btag = b

        tag = str(_btag)[:1].upper()
        tcol = base.GREEN if tag == "C" else base.SLATE
        d.text((bx, ly), tag, font=f_tag, fill=tcol)

        tx = bx + d.textlength(tag, font=f_tag) + 6
        line = f"{i + 1}. {_bt} — {_bs}"
        maxw = colw - (tx - bx) - 8
        while len(line) > 4 and d.textlength(line, font=f_brf) > maxw:
            line = line[:-5] + "…"
        d.text((tx, ly), line, font=f_brf, fill=base.INK)

    return by + 7 * pitch + 10

def draw_map_section(d, y):
    d.text((8, y), "WHERE IT HAPPENED · 14 PLACES", font=sans(13, True), fill=NAVY)
    draw_map(d, 8, y + 22, 560, 96, PINS)
    lx, row_h = 576, 12
    for i, pin in enumerate(PINS):
        n, label = i + 1, pin[2]
        col, row = divmod(i, 7)
        d.text(
            (lx + col * 220, y + 22 + row * row_h),
            f"{label}",
            font=sans(11),
            fill=INK,
        )


def draw_datecheck(d, y):
    d.rectangle((0, y, W, y + 40), fill=NAVY)
    font = sans(11)
    max_w = W - 24
    lines, line = [], ""
    for word in DATE_CHECK.split():
        cand = (line + " " + word).strip()
        if d.textlength(cand, font=font) <= max_w:
            line = cand
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    lh = 13
    ty = y + (40 - len(lines) * lh) // 2
    for ln in lines:
        d.text((12, ty), ln, font=font, fill=WHITE)
        ty += lh


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_strip(d, 72)
    draw_utc(d, 160)
    draw_heroes(d, 200)
    draw_mediums(d, 456)
    draw_briefs(d, 732)
    draw_map_section(d, 860)
    draw_datecheck(d, 984)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out)
    print("wrote entry.png")


def main():
    render()


if __name__ == "__main__":
    main()
