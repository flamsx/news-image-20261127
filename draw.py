#!/usr/bin/env python3
"""Render the news-image-20261127 front page (1024x1024).

Friday 27 November 2026 in 35 stories across 10 regions. Every story
was first reported on 27 November 2026 (verified against the original
outlet's own date, not aggregator republication dates). Verification
tags on every card: OFFICIAL = on the record, CONFIRMED = 2+ outlets,
REPORTED = 1 outlet/wire, CLAIM = one side only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (251, 248, 241)
INK = (20, 20, 20)
MUTED = (110, 108, 100)
RED = (180, 35, 24)
RED_DK = (140, 24, 16)
GREEN = (31, 122, 63)
NAVY = (27, 58, 92)
CARD = (255, 255, 255)
LINE = (216, 210, 196)
OCEAN = (214, 229, 238)
LAND = (233, 223, 200)
LAND_EDGE = (185, 167, 127)

FONTS = {}


def load_fonts():
    for name, fn in (("reg", "GoogleSans-Regular.ttf"),
                     ("med", "GoogleSans-Medium.ttf"),
                     ("semi", "GoogleSans-SemiBold.ttf"),
                     ("bold", "GoogleSans-Bold.ttf")):
        FONTS[name] = os.path.join(HERE, "fonts", fn)


def F(size, weight="reg"):
    return ImageFont.truetype(FONTS[weight], size)


def wrap(d, text, font, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, font, fill=INK, anchor="la"):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)


def para(d, x, y, lines, font, leading, fill=INK):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- stories
# (num, region, tag, source, headline, deck, callout)
# Heroes carry a data visual instead of a plain callout.
HEROES = [
    dict(num=1, region="GLOBAL", tag="REPORTED", source="REUTERS",
         head="Markets steady after a bruising month",
         deck="Brent slipped Friday but is up for the week; the "
              "dollar heads for a third monthly gain.",
         visual="bars_month"),
    dict(num=2, region="EAST ASIA", tag="REPORTED", source="REUTERS",
         head="Korea exports seen up 96.8% on AI chip surge",
         deck="A Reuters poll sees November exports growing at the "
              "fastest pace in over 50 years.",
         visual="bars_korea"),
    dict(num=3, region="EAST ASIA", tag="REPORTED", source="REUTERS",
         head="Japan eyes a $353bn five-year defence plan",
         deck="Tokyo weighs 56.3 trillion yen of defence spending "
              "from fiscal 2027, below military wishes.",
         visual="big_number"),
]

MEDIUM = [
    dict(num=4, region="GLOBAL", tag="OFFICIAL", source="UN",
         head="UN warns famine risks rising in 16 hotspots",
         call="16 hotspots"),
    dict(num=5, region="SE ASIA", tag="REPORTED", source="REUTERS",
         head="Duterte trial nears as families seek justice",
         call="85 murders alleged"),
    dict(num=6, region="EUROPE", tag="REPORTED", source="BLOOMBERG",
         head="SAP to cut at least 10,000 jobs in AI shift",
         call="10,000 jobs"),
    dict(num=7, region="EAST ASIA", tag="REPORTED", source="REUTERS",
         head="China stages Taiwan landing drills",
         call="800 m bridge"),
    dict(num=8, region="MIDDLE EAST", tag="OFFICIAL", source="REUTERS",
         head="Erdogan completes Mecca defence pact",
         call="3 nations"),
    dict(num=9, region="OCEANIA", tag="OFFICIAL", source="REUTERS",
         head="Australia sanctions two over Iran-linked attacks",
         call="2 sanctioned"),
    dict(num=10, region="OCEANIA", tag="OFFICIAL", source="REUTERS",
         head="NZ coalition falls one seat short of majority",
         call="65 of 130 seats"),
    dict(num=11, region="SOUTH ASIA", tag="REPORTED", source="REUTERS",
         head="Hetero nears approval for generic HIV drug",
         call="300,000 vials"),
    dict(num=12, region="LATIN AMERICA", tag="REPORTED", source="BLOOMBERG",
         head="Brazil to name Bradesco chief finance minister",
         call="New minister"),
    dict(num=13, region="GLOBAL", tag="REPORTED", source="REUTERS",
         head="US pushed Venezuela, Iraq to quit OPEC",
         call="2 nations"),
]

# (num, region, tag, source, headline) -- one line each
BRIEFS = [
    (14, "GLOBAL", "REPORTED", "BLOOMBERG",
     "Asia stocks to gain; oil climbs"),
    (15, "EAST ASIA", "REPORTED", "BLOOMBERG",
     "Huawei readies chip to rival Samsung"),
    (16, "EUROPE", "REPORTED", "BLOOMBERG",
     "Imperial Brands +13% on takeover talk"),
    (17, "EUROPE", "OFFICIAL", "REUTERS",
     "UK car output +4.8% in October"),
    (18, "EAST ASIA", "OFFICIAL", "REUTERS",
     "Seoul sends six North Koreans home"),
    (19, "SE ASIA", "OFFICIAL", "REUTERS",
     "Cambodia, Thailand agree site visit"),
    (20, "SE ASIA", "REPORTED", "REUTERS",
     "Indonesia daycare chief jailed"),
    (21, "OCEANIA", "OFFICIAL", "REUTERS",
     "New Zealand 246-5 at stumps v India"),
    (22, "N. AMERICA", "OFFICIAL", "REUTERS",
     "Michigan State edges Arkansas 70-67"),
    (23, "N. AMERICA", "REPORTED", "REUTERS",
     "Black Friday shoppers stay cautious"),
    (24, "OCEANIA", "OFFICIAL", "REUTERS",
     "Sandpapergate forum will not blame"),
    (25, "GLOBAL", "OFFICIAL", "REUTERS",
     "Gavi restores malaria vaccine funds"),
    (26, "SUB-SAHARAN AFRICA", "REPORTED", "REUTERS",
     "Rand +1% as metals rally lifts stocks"),
    (27, "SOUTH ASIA", "REPORTED", "REUTERS",
     "Brands shift $254m orders to India"),
    (28, "EUROPE", "OFFICIAL", "REUTERS",
     "Norse Atlantic loses all 12 jets"),
    (29, "EUROPE", "OFFICIAL", "REUTERS",
     "SAP hit by cyber incident; data safe"),
    (30, "EUROPE", "REPORTED", "WSJ",
     "Europe stocks extend Friday rally"),
    (31, "MIDDLE EAST", "REPORTED", "GULF NEWS",
     "Coalition hits 50 Houthi targets"),
    (32, "OCEANIA", "CONFIRMED", "BMKG / USGS",
     "Magnitude 5.3 quake off Solomons"),
    (33, "MIDDLE EAST", "OFFICIAL", "GPTODAY",
     "Piastri fastest in Qatar practice"),
    (34, "GLOBAL", "OFFICIAL", "REUTERS",
     "CPTPP opens talks with UAE, others"),
    (35, "SOUTH ASIA", "REPORTED", "REUTERS",
     "India says US trade deal is near"),
]

STATS = [
    ("+96.8%", "Korea exports, YoY (Reuters poll)", "REUTERS"),
    ("$353bn", "Japan 5-year defence plan", "REUTERS"),
    ("$96.14", "Brent crude, a barrel", "REUTERS"),
    ("16", "Hunger hotspots, UN warning", "UN"),
    ("10,000", "SAP jobs to be cut", "BLOOMBERG"),
    ("300,000", "HIV drug vials bound for Africa", "REUTERS"),
]

REGION_STRIP = [
    ("EAST ASIA", 5), ("SE ASIA", 3), ("SOUTH ASIA", 3),
    ("EUROPE", 6), ("MIDDLE EAST", 3), ("N. AMERICA", 2),
    ("LATIN AMERICA", 1), ("OCEANIA", 5),
    ("SUB-SAHARAN AFRICA", 1), ("GLOBAL", 6),
]

LEFT_OUT = [
    ("Macy's parade postponed", "26 Nov"),
    ("Thanksgiving storm, US East", "26 Nov"),
    ("Zelenskyy warns of Russian attack", "26 Nov"),
    ("Trump calls GDP figures 'fake'", "26 Nov"),
    ("Myanmar defies World Court ruling", "26 Nov"),
    ("Indonesia mine toll reaches 13", "26 Nov"),
    ("EU split over $49bn Ukraine loan", "26 Nov"),
    ("Irbil protests over oil takeover", "26 Nov"),
    ("UK train attacker guilty, 14 counts", "26 Nov"),
    ("Macron calls Le Pen 'arrogant'", "26 Nov"),
    ("Pope reshapes prison ministry", "25 Nov"),
    ("UK youth sex study published", "24 Nov"),
]

PINS = [  # (num, lon, lat, label)
    (1, -74, 41, "New York"), (2, 127, 37.5, "Seoul"),
    (3, 139.7, 35.7, "Tokyo"), (4, 6.1, 46.2, "Geneva"),
    (5, 121, 14.6, "Manila"), (6, 8.6, 49.3, "Walldorf"),
    (7, 119.6, 26, "Fujian"), (8, 32.9, 39.9, "Ankara"),
    (9, 149.1, -35.3, "Canberra"), (10, 174.8, -41.3, "Wellington"),
    (11, 78.5, 17.4, "Hyderabad"), (12, -47.9, -15.8, "Brasilia"),
    (13, -66.9, 10.5, "Caracas"),
]


# ------------------------------------------------------------------- map
# Rough continent outlines (lon, lat). Stylised, not survey-grade.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-80, 32), (-90, 21), (-97, 16), (-105, 20),
     (-115, 30), (-125, 40), (-125, 49), (-145, 60), (-168, 66)],
    [(-80, 10), (-60, 10), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -41), (-70, -52), (-73, -37), (-77, -20),
     (-81, -5), (-80, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (32, 68),
     (40, 68), (44, 64), (40, 58), (35, 55), (30, 50), (28, 46),
     (23, 40), (19, 42), (12, 44), (3, 43), (-2, 37), (-10, 36)],
    [(-6, 35), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28), (37, 22),
     (40, 15), (43, 11), (48, 11), (51, 10), (46, 0), (40, -10),
     (36, -18), (32, -26), (28, -33), (20, -35), (15, -27), (12, -18),
     (13, -10), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 15), (-16, 25),
     (-10, 30), (-6, 35)],
    [(32, 36), (36, 36), (40, 38), (44, 39), (48, 30), (52, 26), (57, 26),
     (60, 25), (66, 25), (70, 20), (76, 10), (80, 8), (80, 13), (85, 19),
     (88, 22), (92, 21), (95, 16), (98, 10), (100, 8), (103, 2), (105, 9),
     (108, 12), (110, 20), (115, 23), (120, 25), (122, 30), (120, 35),
     (122, 40), (127, 40), (130, 42), (135, 44), (140, 45), (142, 50),
     (140, 55), (135, 60), (130, 62), (125, 68), (120, 70), (115, 72),
     (110, 74), (105, 76), (100, 76), (95, 75), (90, 75), (85, 74),
     (80, 73), (75, 72), (70, 72), (68, 70), (65, 68), (60, 68),
     (55, 68), (50, 66), (48, 60), (45, 55), (42, 50), (40, 45),
     (38, 42), (36, 38), (32, 36)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33),
     (129, -32), (132, -32), (135, -35), (137, -35), (140, -38),
     (142, -39), (145, -38), (147, -39), (150, -37), (153, -32),
     (153, -27), (150, -23), (146, -19), (142, -11), (137, -12),
     (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (113, -22)],
    [(-5, 50), (-3, 53), (-5, 56), (-2, 58), (0, 53), (1, 51), (-5, 50)],
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38), (141, 41),
     (142, 44), (140, 42), (138, 37), (135, 34), (132, 33), (130, 31)],
    [(167, -45), (169, -43), (172, -41), (174, -39), (176, -38),
     (174, -41), (171, -44), (167, -45)],
]


def project(lon, lat, bx, by, bw, bh):
    """Equirectangular into box; lon -170..190, lat 78..-58."""
    x = bx + (lon + 170.0) / 360.0 * bw
    y = by + (78.0 - lat) / 136.0 * bh
    return x, y


def draw_map(d, bx, by, bw, bh):
    d.rectangle([bx, by, bx + bw, by + bh], fill=OCEAN)
    for poly in CONTINENTS:
        pts = [project(lon, lat, bx, by, bw, bh) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    d.rectangle([bx, by, bx + bw, by + bh], outline=LINE)
    for num, lon, lat, _label in PINS:
        x, y = project(lon, lat, bx, by, bw, bh)
        r = 8
        d.ellipse([x - r, y - r, x + r, y + r], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((x, y - 0.5), str(num), font=F(10, "bold"),
               fill=(255, 255, 255), anchor="mm")


# ------------------------------------------------------------------ sections
def draw_masthead(d):
    d.text((22, 12), "THE WORLD IN ONE DAY", font=F(26, "bold"), fill=INK)
    d.text((1002, 20), "35 STORIES  ·  10 REGIONS",
           font=F(13, "semi"), fill=RED, anchor="ra")
    d.text((512, 42), "Friday 27 November 2026", font=F(58, "bold"),
           fill=INK, anchor="ma")
    d.text((512, 106), "EVERY STORY FIRST REPORTED TODAY",
           font=F(13, "semi"), fill=MUTED, anchor="ma")
    d.text((512, 126),
           "Korea's exports surge, Japan plans a $353bn build-up, "
           "and markets steady after a bruising month",
           font=F(15, "semi"), fill=RED, anchor="ma")
    d.line([(22, 152), (1002, 152)], fill=INK, width=2)
    d.line([(22, 156), (1002, 156)], fill=INK, width=1)


def draw_stats(d):
    y0, h = 164, 52
    bw, gap = 159, 5
    x = 22
    for value, label, src in STATS:
        d.rectangle([x, y0, x + bw, y0 + h], fill=CARD, outline=LINE)
        d.rectangle([x, y0, x + bw, y0 + 3], fill=RED)
        d.text((x + 8, y0 + 8), value, font=F(24, "bold"), fill=INK)
        d.text((x + 8, y0 + 34), label, font=F(10, "reg"), fill=MUTED)
        x += bw + gap


def draw_hero(d, s, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE)
    d.rectangle([x, y, x + w, y + 22], fill=RED)
    d.text((x + 8, y + 4), s["region"], font=F(10, "bold"),
           fill=(255, 255, 255))
    d.text((x + w - 8, y + 4), s["tag"], font=F(10, "bold"),
           fill=(255, 220, 210), anchor="ra")
    ty = y + 28
    lines = wrap(d, s["head"], F(18, "bold"), w - 16)
    ty = para(d, x + 8, ty, lines[:2], F(18, "bold"), 21)
    ty += 2
    lines = wrap(d, s["deck"], F(11, "reg"), w - 16)
    ty = para(d, x + 8, ty, lines[:3], F(11, "reg"), 14, fill=(60, 58, 52))
    vy = y + h - 100
    if s["visual"] == "bars_month":
        rows = [("Brent, month", -18.0, RED), ("Nikkei, month", -8.4, RED),
                ("MSCI Asia, month", -8.2, RED), ("Dollar, month", 1.8, GREEN)]
        ry = vy + 2
        for label, val, col in rows:
            d.text((x + 8, ry), label, font=F(10, "reg"), fill=MUTED)
            bx0 = x + 132
            bw_max = 150
            bw = abs(val) / 18.0 * bw_max
            d.rectangle([bx0, ry + 2, bx0 + bw, ry + 11], fill=col)
            d.text((bx0 + bw_max + 6, ry), "%+.1f%%" % val,
                   font=F(10, "bold"), fill=INK)
            ry += 18
    elif s["visual"] == "bars_korea":
        base = vy + 58
        vals = [("+294.4%", 294.4, "Chip sales"), ("+96.8%", 96.8, "Exports")]
        bx = x + 52
        for lab, val, name in vals:
            bh = val / 294.4 * 40
            d.rectangle([bx, base - bh, bx + 74, base], fill=NAVY)
            d.text((bx + 37, base - bh - 15), lab, font=F(12, "bold"),
                   fill=RED, anchor="ma")
            d.text((bx + 37, base + 4), name, font=F(10, "reg"),
                   fill=MUTED, anchor="ma")
            bx += 130
        d.text((x + w - 8, vy + 2), "YoY, first 20 days",
               font=F(9, "reg"), fill=MUTED, anchor="ra")
    else:  # big_number
        d.text((x + 8, vy), "$353bn", font=F(42, "bold"), fill=RED)
        d.text((x + 8, vy + 46), "over 5 years  ·  56.3 trillion yen",
               font=F(11, "semi"), fill=INK)
        d.text((x + 8, vy + 62), "below the 2% of GDP target",
               font=F(10, "reg"), fill=MUTED)
    d.text((x + 8, y + h - 15), s["source"] + "  ·  27 NOV",
           font=F(9, "reg"), fill=MUTED)
    d.text((x + w - 8, y + h - 15), "No. %d" % s["num"],
           font=F(9, "bold"), fill=RED, anchor="ra")


def draw_medium(d):
    x0, y0 = 22, 462
    cw, ch, gap = 191, 96, 6
    for i, s in enumerate(MEDIUM):
        col, row = i % 5, i // 5
        x = x0 + col * (cw + gap)
        y = y0 + row * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=LINE)
        d.text((x + 7, y + 5), str(s["num"]), font=F(14, "bold"), fill=RED)
        d.text((x + 26, y + 8), s["region"], font=F(9, "bold"), fill=MUTED)
        lines = wrap(d, s["head"], F(12, "bold"), cw - 14)
        para(d, x + 7, y + 24, lines[:2], F(12, "bold"), 15)
        d.text((x + 7, y + ch - 26), s["call"], font=F(13, "bold"),
               fill=RED)
        d.text((x + 7, y + ch - 12),
               s["source"] + "  ·  " + s["tag"], font=F(9, "reg"),
               fill=MUTED)


def draw_briefs(d):
    y0 = 666
    d.text((22, y0), "ALSO ON 27 NOVEMBER  —  22 MORE STORIES",
           font=F(14, "bold"), fill=INK)
    d.line([(22, y0 + 20), (1002, y0 + 20)], fill=RED, width=2)
    cols = [22, 356, 690]
    cw = 312
    per_col = 8
    for i, (num, _reg, tag, src, head) in enumerate(BRIEFS):
        col, row = i // per_col, i % per_col
        x = cols[col]
        y = y0 + 26 + row * 18
        line = "%d. %s" % (num, head)
        d.text((x, y), line, font=F(10, "reg"), fill=INK)
        lw = d.textlength(line, font=F(10, "reg"))
        tag_s = src + " · " + tag
        tw = d.textlength(tag_s, font=F(9, "bold"))
        d.text((x + cw, y), tag_s, font=F(9, "bold"),
               fill=RED, anchor="ra")
        # overflow guard: headline must not run into the source tag
        if lw + 8 + tw > cw:
            raise ValueError("brief %d overflows: %r" % (num, line))


def draw_bottom(d):
    y0 = 834
    # --- map (left)
    d.text((22, y0), "WHERE IT HAPPENED", font=F(13, "bold"), fill=INK)
    d.text((512, y0 + 2), "Pins 1-13: the lead and medium stories",
           font=F(10, "reg"), fill=MUTED, anchor="ra")
    draw_map(d, 22, y0 + 22, 490, 106)
    # --- date check (right)
    bx, bw = 524, 478
    d.rectangle([bx, y0, bx + bw, y0 + 128], fill=(255, 252, 244),
                outline=LINE)
    d.text((bx + 8, y0 + 5), "DATE CHECK  —  LEFT OUT, NOT TODAY'S NEWS",
           font=F(12, "bold"), fill=RED_DK)
    col_w = (bw - 16) // 2
    for i, (item, when) in enumerate(LEFT_OUT):
        col, row = i // 6, i % 6
        x = bx + 8 + col * col_w
        y = y0 + 26 + row * 14
        d.text((x, y), "·  %s  (%s)" % (item, when), font=F(10, "reg"),
               fill=(60, 58, 52))
    d.text((bx + 8, y0 + 112),
           "+ 15 more first reported 24-26 Nov  —  not today's news.",
           font=F(10, "semi"), fill=MUTED)
    d.text((22, y0 + 134),
           "NOT YET:  Duterte trial opens Mon 30 Nov  ·  Korea export "
           "data due 1 Dec  ·  EU budget summit 17 Dec",
           font=F(11, "semi"), fill=NAVY)
    d.text((22, y0 + 148),
           "Every story here happened, or was first reported, on "
           "Friday 27 November 2026.",
           font=F(11, "bold"), fill=INK)


def draw_footer(d):
    y = 998
    d.line([(22, y), (1002, y)], fill=LINE, width=1)
    d.text((22, y + 5),
           "HOW SURE:  OFFICIAL = on the record  ·  CONFIRMED = 2+ "
           "outlets  ·  REPORTED = 1 outlet  ·  CLAIM = one side only",
           font=F(10, "semi"), fill=INK)
    d.text((22, y + 16),
           "Sources named beside each story  ·  Original drawings  ·  "
           "All figures from the cited sources",
           font=F(9, "reg"), fill=MUTED)


def render(out_path):
    load_fonts()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_stats(d)
    hx, hy, hw, hh = 22, 224, 320, 208
    for i, s in enumerate(HEROES):
        draw_hero(d, s, hx + i * (hw + 8), hy, hw, hh)
    d.text((22, 440), "WHY IT MATTERS:  ", font=F(12, "bold"), fill=RED)
    w0 = d.textlength("WHY IT MATTERS:  ", font=F(12, "bold"))
    d.text((22 + w0, 440),
           "Asia's chip boom is redrawing trade and defence — exports "
           "at a 50-year pace as Tokyo plans its biggest military "
           "build-up in decades.",
           font=F(12, "reg"), fill=INK)
    draw_medium(d)
    draw_briefs(d)
    draw_bottom(d)
    draw_footer(d)
    img.save(out_path, "PNG", optimize=True)
    return out_path


if __name__ == "__main__":
    out = os.path.join(HERE, "entry.png")
    render(out)
    print("wrote", out)
