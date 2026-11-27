#!/usr/bin/env python3
"""Compose the entry image for make.fun news-image-20261126.

Draws a 1024x1024 newspaper front page entirely in code with PIL:
masthead, lead story (US Thanksgiving storm), three secondary stories
(Kyiv, UK migration, Red Sea), an "Also today" strip and a footer.
Every headline and fact was verified against reports dated 26 Nov 2026.
No external images, photographs or copied artwork are used.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 230)
INK = (25, 23, 19)
RED = (164, 30, 34)
BLUE = (31, 78, 121)
GREY = (90, 88, 82)
LIGHT_GREY = (210, 205, 192)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF = "DejaVuSerif.ttf"
SERIF_B = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def center_para(draw, cx, y, text, fnt, max_w, leading, fill=INK):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((cx, y), ln, font=fnt, fill=fill, anchor="ma")
        y += leading
    return y


def rule(draw, x0, x1, y, width=1, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_lead_scene(d, x, y, w, h):
    """Flat storm scene: dark sky, rain, skyline, sagging parade balloon."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 74, 96))
    for cx, cy, cw, ch in [(x + 20, y + 8, 150, 34), (x + 150, y + 2, 190, 40),
                           (x + 300, y + 12, 150, 30)]:
        d.ellipse([cx, cy, cx + cw, cy + ch], fill=(44, 56, 76))
        d.ellipse([cx + 30, cy - 8, cx + cw - 20, cy + ch - 10], fill=(52, 66, 88))
    d.polygon([(x + 400, y + 18), (x + 378, y + 66), (x + 392, y + 66),
               (x + 374, y + 108), (x + 402, y + 58), (x + 388, y + 58)],
              fill=(250, 214, 90))
    for i in range(46):
        rx = x + 12 + (i * 37) % (w - 24)
        ry = y + 40 + (i * 53) % (h - 80)
        d.line([(rx, ry), (rx - 6, ry + 16)], fill=(150, 168, 196), width=2)
    base = y + h
    for bx, bw, bh in [(0, 52, 52), (58, 40, 74), (104, 64, 46), (174, 44, 80),
                       (224, 58, 58), (288, 46, 88), (340, 60, 56), (406, 58, 70)]:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(24, 30, 44))
        for wy in range(base - bh + 8, base - 8, 14):
            for wx in range(x + bx + 7, x + bx + bw - 6, 13):
                if (wx + wy) % 3 == 0:
                    d.rectangle([wx, wy, wx + 4, wy + 6], fill=(250, 214, 120))
    bx, by = x + 150, y + 52
    d.ellipse([bx, by, bx + 170, by + 80], fill=(178, 52, 48))
    d.ellipse([bx + 18, by + 10, bx + 90, by + 40], fill=(198, 84, 72))
    d.pieslice([bx + 58, by - 22, bx + 118, by + 22], 0, 180, fill=(58, 74, 96))
    d.polygon([(bx + 22, by + 76), (bx + 150, by + 76), (bx + 138, by + 104),
               (bx + 34, by + 104)], fill=(140, 40, 38))
    for rx in (bx + 30, bx + 86, bx + 142):
        d.line([(rx, by + 80), (rx - 8, by + 112)], fill=(240, 235, 220), width=2)
    d.rectangle([x, base - 6, x + w, base], fill=(18, 22, 34))


def draw_kyiv_scene(d, x, y, w, h):
    """Kyiv skyline with smoke columns kept inside the frame, plus flame glow."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 208, 190))
    d.ellipse([x + w - 52, y + 6, x + w - 14, y + 44], fill=(240, 214, 130))
    base = y + h
    for bx, bw, bh in [(0, 46, 40), (50, 38, 54), (92, 58, 34), (154, 42, 60),
                       (200, 50, 44), (254, 44, 52)]:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(74, 78, 88))
        for wy in range(base - bh + 7, base - 6, 12):
            for wx in range(x + bx + 6, x + bx + bw - 5, 11):
                if (wx * 7 + wy) % 4 == 0:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=(250, 214, 120))
    # smoke columns, all puffs inside the frame
    for sx, sy in [(x + 108, y + 56), (x + 196, y + 60)]:
        for k, (ox, oy, r) in enumerate([(0, 0, 13), (8, -10, 15), (-5, -20, 16),
                                         (4, -30, 13)]):
            d.ellipse([sx + ox - r, sy + oy - r, sx + ox + r, sy + oy + r],
                      fill=(96, 96, 96) if k % 2 == 0 else (120, 118, 112))
    d.polygon([(x + 96, base - 10), (x + 108, base - 28), (x + 116, base - 14),
               (x + 124, base - 26), (x + 132, base - 10)], fill=(224, 122, 44))


def draw_migration_chart(d, x, y, w, h):
    """Bar chart: UK net migration 204,000 (year to June 2025) vs 77,000 (2026)."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 233, 220))
    base = y + h - 22
    rule(d, x + 14, x + w - 14, base, 2)
    bw = 74
    b1x, b2x = x + 52, x + 176
    b1h, b2h = 44, 17
    d.rectangle([b1x, base - b1h, b1x + bw, base], fill=BLUE)
    d.rectangle([b2x, base - b2h, b2x + bw, base], fill=RED)
    f_num = font(SANS_B, 17)
    f_lab = font(SANS, 13)
    d.text((b1x + bw // 2, base - b1h - 21), "204,000", font=f_num, fill=INK,
           anchor="ma")
    d.text((b2x + bw // 2, base - b2h - 21), "77,000", font=f_num, fill=INK,
           anchor="ma")
    d.text((b1x + bw // 2, base + 4), "2025", font=f_lab, fill=GREY, anchor="ma")
    d.text((b2x + bw // 2, base + 4), "2026", font=f_lab, fill=GREY, anchor="ma")


def draw_redsea_scene(d, x, y, w, h):
    """Sea, tanker, port cranes and a blast burst over the port."""
    d.rectangle([x, y, x + w, y + h], fill=(186, 205, 214))
    d.rectangle([x, y, x + w, y + 30], fill=(232, 226, 204))
    d.ellipse([x + w - 48, y + 4, x + w - 18, y + 34], fill=(240, 214, 130))
    for cx in (x + 18, x + 62, x + 106):
        d.line([(cx, y + 30), (cx, y + 52)], fill=(70, 70, 70), width=3)
        d.line([(cx - 12, y + 34), (cx + 22, y + 34)], fill=(70, 70, 70), width=3)
    bx, by = x + 150, y + 40
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        d.line([(bx + 8 * math.cos(a), by + 8 * math.sin(a)),
                (bx + 24 * math.cos(a), by + 24 * math.sin(a))],
               fill=(224, 122, 44), width=4)
    d.ellipse([bx - 11, by - 11, bx + 11, by + 11], fill=(250, 190, 80))
    d.rectangle([x, y + 54, x + w, y + h], fill=(52, 96, 128))
    for wy in (y + 66, y + 80):
        for wx in range(x + 8, x + w - 20, 34):
            d.line([(wx, wy), (wx + 18, wy)], fill=(140, 180, 200), width=2)
    d.rectangle([x + 150, y + 64, x + 286, y + 86], fill=(30, 34, 40))
    d.rectangle([x + 258, y + 52, x + 282, y + 64], fill=(30, 34, 40))
    for cx in range(x + 158, x + 250, 22):
        d.rectangle([cx, y + 58, cx + 14, y + 64], fill=(178, 52, 48))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # side margin

    # outer double border
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
    d.rectangle([17, 17, W - 18, H - 18], outline=INK, width=1)

    # masthead
    f_mast = font(SERIF_B, 62)
    d.text((W // 2, 30), "THE WORLD TODAY", font=f_mast, fill=INK, anchor="ma")
    rule(d, M, W - M, 104, 1)
    f_date = font(SANS_B, 23)
    d.text((W // 2, 112), "THURSDAY, 26 NOVEMBER 2026", font=f_date,
           fill=INK, anchor="ma")
    f_sub = font(SANS, 14)
    d.text((W // 2, 142), "ONE DAY'S NEWS  •  IN ONE IMAGE",
           font=f_sub, fill=GREY, anchor="ma")
    rule(d, M, W - M, 168, 3)

    # ---- lead story ----
    y = 180
    f_kick = font(SANS_B, 17)
    d.text((M, y), "UNITED STATES  •  WEATHER", font=f_kick, fill=RED)
    f_head = font(SERIF_B, 56)
    d.text((W // 2, 206), "STORM STOPS", font=f_head, fill=INK, anchor="ma")
    d.text((W // 2, 264), "THANKSGIVING", font=f_head, fill=INK, anchor="ma")
    f_deck = font(SERIF, 19)
    deck = ("Macy's 100th parade is put off for the first time ever as a "
            "nor'easter lashes the East Coast.")
    center_para(d, W // 2, 330, deck, f_deck, W - 120, 24)
    # lead illustration (left) + body (right)
    ill_x, ill_y, ill_w, ill_h = M, 362, 470, 190
    draw_lead_scene(d, ill_x, ill_y, ill_w, ill_h)
    bx = 522
    f_body = font(SANS, 17)
    body = ("More than 900,000 homes and businesses lost power on Thursday "
            "evening, most of them on the East Coast. New Jersey and parts "
            "of New York were under a state of emergency. Nearly 400 flights "
            "were cancelled and more than 2,000 delayed.")
    para(d, bx, ill_y, body, f_body, W - M - bx, 23)
    fy = ill_y + 146
    rule(d, bx, W - M, fy, 1, fill=LIGHT_GREY)
    f_fig = font(SANS_B, 15)
    f_figlab = font(SANS, 13)
    for fx, num, lab in [(bx, "900,000+", "WITHOUT POWER"),
                         (bx + 160, "400", "CANCELLED"),
                         (bx + 320, "SAT 28 NOV", "NEW PARADE DAY")]:
        d.text((fx, fy + 8), num, font=f_fig, fill=RED)
        d.text((fx, fy + 30), lab, font=f_figlab, fill=GREY)

    rule(d, M, W - M, 566, 2)

    # ---- three secondary stories ----
    cols = [(M, "KYIV  •  UKRAINE", "MISSILES HIT", "KYIV MALL"),
            (360, "LONDON  •  BRITAIN", "UK MIGRATION", "AT 29-YEAR LOW"),
            (692, "RED SEA  •  MIDDLE EAST", "HOUTHIS STRIKE", "SAUDI PORTS")]
    col_w = 304
    sy = 580
    f_col_kick = font(SANS_B, 14)
    f_col_head = font(SERIF_B, 25)
    f_col_body = font(SANS, 15)
    bodies = [
        ("Russian ballistic missiles hit a shopping centre and two other "
         "buildings in Kyiv overnight. Seven people were wounded, two "
         "seriously."),
        ("Net migration to Britain fell to 77,000 in the year to June 2026, "
         "the lowest since 1997 outside the pandemic, official figures "
         "showed."),
        ("Yemen's Houthis said they hit the Saudi ports of Jazan and "
         "Jeddah. The coalition confirmed a strike at Jazan port."),
    ]
    for i, (cx, kick, h1, h2) in enumerate(cols):
        d.text((cx, sy), kick, font=f_col_kick, fill=RED)
        d.text((cx, sy + 20), h1, font=f_col_head, fill=INK)
        d.text((cx, sy + 50), h2, font=f_col_head, fill=INK)
        iy = sy + 84
        if i == 0:
            draw_kyiv_scene(d, cx, iy, col_w, 90)
        elif i == 1:
            draw_migration_chart(d, cx, iy, col_w, 90)
        else:
            draw_redsea_scene(d, cx, iy, col_w, 90)
        para(d, cx, iy + 100, bodies[i], f_col_body, col_w, 20)

    rule(d, M, W - M, 848, 2)

    # ---- also today ----
    ay = 860
    f_also = font(SANS_B, 18)
    d.text((M, ay), "ALSO TODAY", font=f_also, fill=INK)
    rule(d, M + 130, W - M, ay + 12, 1, fill=LIGHT_GREY)
    f_item = font(SANS, 15)
    f_item_b = font(SANS_B, 15)
    items = [
        ("CAIRO — ", "Driver detained over the fuel-tanker fire that killed 31 people."),
        ("BANGKOK — ", "Blast at an oil depot injures seven, four critically."),
        ("SPACE — ", "US regulators approve SpaceX plan for a million satellites."),
        ("TRADE — ", "World reacts to new US tariffs of up to 20% on 14 partners."),
    ]
    col2_x = 522
    for k, (tag, txt) in enumerate(items):
        x0 = M if k % 2 == 0 else col2_x
        y0 = ay + 30 + (k // 2) * 40
        d.text((x0, y0), tag, font=f_item_b, fill=RED)
        tw = d.textlength(tag, font=f_item_b)
        col_end = (col2_x - 10) if k % 2 == 0 else (W - M)
        ly = y0
        for ln in wrap(d, txt, f_item, col_end - x0 - tw):
            d.text((x0 + tw, ly), ln, font=f_item, fill=INK)
            ly += 19

    # ---- footer ----
    rule(d, M, W - M, 962, 1)
    f_foot = font(SANS, 13)
    d.text((W // 2, 972),
           "THE WORLD TODAY  •  THURSDAY, 26 NOVEMBER 2026  •  STORIES AS REPORTED ON 26 NOVEMBER 2026",
           font=f_foot, fill=GREY, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
