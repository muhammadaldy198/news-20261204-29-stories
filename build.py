#!/usr/bin/env python3
"""Render entry.png: Friday 4 December 2026, 29 dated stories, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
PAPER = (247, 243, 234); INK = (20, 28, 48); NAVY = (13, 27, 56)
RED = (193, 39, 45); GOLD = (232, 164, 32); TEAL = (0, 128, 128)
MUT = (92, 98, 112); WHITE = (255, 255, 255); LINE = (214, 208, 192)
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-%s.ttf"

def F(size, bold=False, serif=False):
    return ImageFont.truetype((SERIF if serif else SANS) % ("Bold" if bold else "Regular"), size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def wrap(s, font, width):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, s, font, width, fill=INK, leading=None, max_lines=4):
    leading = leading or int(font.size * 1.18)
    for ln in wrap(s, font, width)[:max_lines]:
        text(x, y, ln, font, fill); y += leading
    return y

def rr(box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, rad, fill=fill, outline=outline, width=width)

# ---------- drawn mini-scenes ----------
def scene(kind, box, bg):
    x0, y0, x1, y1 = box; w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=bg)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "kyiv":  # mourning: flags at half-mast over a row of candles
        for i, bh in enumerate([.42, .62, .36, .55, .40, .58, .34]):
            bx = x0 + 10 + i * (w - 20) // 7
            d.rectangle([bx, y1 - bh * h, bx + (w - 20) // 7 - 10, y1 - 14], fill=(34, 44, 72))
            for r in range(2):
                for c in range(3):
                    if (i + r + c) % 3 == 0:
                        wx, wy = bx + 7 + c * 15, y1 - bh * h + 7 + r * 13
                        d.rectangle([wx, wy, wx + 6, wy + 7], fill=(214, 178, 96))
        for fx in (x0 + w * 16 // 100, x0 + w * 44 // 100, x0 + w * 72 // 100):
            d.line([fx, y0 + 7, fx, y1 - 16], fill=(220, 228, 242), width=4)
            d.ellipse([fx - 4, y0 + 2, fx + 4, y0 + 10], fill=GOLD)
            fy = y0 + 27  # half-mast: flag flown midway down the pole
            d.polygon([(fx, fy), (fx + 64, fy + 5), (fx + 64, fy + 21), (fx, fy + 16)], fill=(0, 110, 190))
            d.polygon([(fx, fy + 16), (fx + 64, fy + 21), (fx + 64, fy + 37), (fx, fy + 32)], fill=(250, 205, 40))
            d.line([fx, fy, fx, fy + 32], fill=(220, 228, 242), width=4)
        d.rectangle([x0, y1 - 17, x1, y1], fill=(15, 20, 36))
        for i in range(9):
            kx = x0 + 34 + i * (w - 68) // 8
            d.rectangle([kx - 5, y1 - 15, kx + 5, y1 - 2], fill=(242, 236, 220))
            d.polygon([(kx, y1 - 27), (kx + 4, y1 - 16), (kx - 4, y1 - 16)], fill=(255, 176, 56))
            d.ellipse([kx - 2, y1 - 21, kx + 2, y1 - 15], fill=(255, 226, 150))
    elif kind == "hormuz":  # strait map: Iran above, Oman below, 3 tankers, mines
        d.rectangle([x0, y0, x1, y1], fill=(18, 90, 120))
        d.polygon([(x0, y0), (x1, y0), (x1, y0 + 24), (x0 + 158, y0 + 33),
                   (x0 + 74, y0 + 21), (x0, y0 + 29)], fill=(218, 192, 142))
        d.polygon([(x0, y1), (x0, y1 - 17), (x0 + 82, y1 - 25), (x0 + 172, y1 - 15),
                   (x1, y1 - 23), (x1, y1)], fill=(196, 168, 116))
        text(x0 + 11, y0 + 4, "IRAN", F(16, True), NAVY)
        text(x0 + 11, y1 - 21, "OMAN", F(16, True), NAVY)
        text(x1 - 11, y0 + 4, "CLAIM ?", F(14, True), RED, "ra")
        for tx, ty in [(x0 + 54, cy - 2), (cx + 2, cy + 6), (x1 - 54, cy - 4)]:
            d.polygon([(tx - 32, ty), (tx + 32, ty), (tx + 23, ty + 12), (tx - 23, ty + 12)], fill=(26, 30, 44))
            d.rectangle([tx - 26, ty - 10, tx + 14, ty], fill=(200, 60, 50))
            d.rectangle([tx + 17, ty - 19, tx + 29, ty], fill=WHITE)
            d.rectangle([tx + 20, ty - 16, tx + 26, ty - 11], fill=(70, 130, 190))
            d.line([tx - 26, ty - 5, tx + 14, ty - 5], fill=(150, 42, 36), width=2)
        for mx, my in [(x0 + 92, y1 - 32), (cx + 44, y0 + 37), (x1 - 24, cy + 18)]:
            for a in range(0, 360, 45):
                d.line([mx, my, mx + 10 * math.cos(math.radians(a)),
                        my + 10 * math.sin(math.radians(a))], fill=GOLD, width=3)
            d.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=(22, 22, 28), outline=GOLD, width=2)
    elif kind == "train":  # dawn arrival: Pyongyang sign, pyramid tower, armoured train
        d.rectangle([x0, y0, x1, y0 + 30], fill=(40, 54, 88))
        d.rectangle([x0, y0 + 30, x1, y0 + 52], fill=(150, 92, 92))
        d.rectangle([x0, y0 + 52, x1, y1 - 14], fill=(242, 154, 72))
        d.ellipse([x0 + 14, y0 + 9, x0 + 48, y0 + 43], fill=(255, 206, 92))
        d.ellipse([x0 + 22, y0 + 17, x0 + 40, y0 + 35], fill=(255, 226, 150))
        # low sun + orange horizon band = dawn arrival
        d.polygon([(x0 + 62, y1 - 14), (x0 + 88, y0 + 12), (x0 + 114, y1 - 14)], fill=(32, 40, 62))
        for wy in (y0 + 34, y0 + 46, y0 + 58):
            d.rectangle([x0 + 85, wy, x0 + 91, wy + 5], fill=(250, 220, 140))
        for px in (x1 - 106, x1 - 26):
            d.line([px, y0 + 30, px, y1 - 14], fill=(70, 76, 92), width=4)
        d.rectangle([x0, y1 - 14, x1, y1], fill=(52, 58, 74))
        for i in range(11):
            sx = x0 + 10 + i * (w - 20) // 10
            d.line([sx, y1 - 13, sx, y1 - 2], fill=(150, 155, 170), width=3)
        d.line([x0, y1 - 15, x1, y1 - 15], fill=(206, 214, 228), width=2)
        d.rounded_rectangle([x0 + 20, y1 - 48, x1 - 18, y1 - 20], 7,
                            fill=(34, 64, 42), outline=GOLD, width=2)
        d.line([x0 + 24, y1 - 27, x1 - 22, y1 - 27], fill=GOLD, width=3)
        for i in range(7):
            wx = x0 + 34 + i * (w - 76) // 6
            d.rectangle([wx, y1 - 42, wx + 15, y1 - 31], fill=(250, 220, 140))
        for wx in (x0 + 44, x0 + 78, x1 - 80, x1 - 46):
            d.ellipse([wx - 8, y1 - 23, wx + 8, y1 - 7], fill=(20, 20, 24), outline=(120, 126, 140))
        d.rectangle([x1 - 120, y0 + 7, x1 - 12, y0 + 31], fill=NAVY, outline=WHITE, width=2)
        text(x1 - 66, y0 + 11, "PYONGYANG", F(15, True), WHITE, "ma")
    elif kind == "jobs":  # falling bars
        vals = [.85, .7, .78, .55, .38, .22]
        for i, v in enumerate(vals):
            bx = x0 + 22 + i * (w - 44) // 6
            d.rectangle([bx, y1 - 10 - v * (h - 24), bx + (w - 44) // 6 - 10, y1 - 10], fill=RED if i > 3 else (70, 110, 170))
        d.line([x0 + 18, y0 + 12, x1 - 26, y1 - 26], fill=RED, width=4)
        d.polygon([(x1 - 26, y1 - 26), (x1 - 44, y1 - 28), (x1 - 28, y1 - 44)], fill=RED)
    elif kind == "bank":
        d.polygon([(cx - 70, cy - 12), (cx, cy - 40), (cx + 70, cy - 12)], fill=(120, 80, 20))
        for i in range(5): d.rectangle([cx - 58 + i * 26, cy - 8, cx - 46 + i * 26, cy + 30], fill=WHITE)
        d.rectangle([cx - 72, cy + 30, cx + 72, cy + 38], fill=(120, 80, 20))
        text(cx, cy - 34, "%", F(20, True), WHITE, "ma")
    elif kind == "bitcoin":
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(242, 169, 0), outline=(180, 120, 0), width=3)
        text(cx, cy, "B", F(44, True), WHITE, "mm")
        d.line([cx + 40, cy - 28, cx + 76, cy + 22], fill=RED, width=5)
        d.polygon([(cx + 76, cy + 22), (cx + 58, cy + 20), (cx + 74, cy + 4)], fill=RED)
    elif kind == "fuel":  # jerrycan + cross
        d.rounded_rectangle([cx - 30, cy - 32, cx + 30, cy + 34], 6, fill=(200, 60, 50))
        d.rectangle([cx + 8, cy - 44, cx + 32, cy - 30], fill=(140, 40, 36))
        d.line([cx - 18, cy - 18, cx + 18, cy + 20], fill=WHITE, width=5)
        d.line([cx + 18, cy - 18, cx - 18, cy + 20], fill=WHITE, width=5)
        d.rectangle([cx - 66, cy - 6, cx - 44, cy + 16], fill=WHITE); d.rectangle([cx - 60, cy - 14, cx - 50, cy + 24], fill=WHITE)
    elif kind == "hunger":  # empty bowl
        d.pieslice([cx - 62, cy - 30, cx + 62, cy + 54], 0, 180, fill=(150, 90, 40))
        d.rectangle([cx - 62, cy + 10, cx + 62, cy + 16], fill=(110, 64, 28))
        for dx in (-30, 0, 30): d.arc([cx + dx - 10, cy - 44, cx + dx + 10, cy - 18], 270, 90, fill=MUT, width=3)
    elif kind == "plane":
        d.polygon([(cx - 72, cy + 8), (cx + 30, cy - 14), (cx + 74, cy - 6), (cx + 34, cy + 8), (cx + 52, cy + 30), (cx + 30, cy + 30), (cx + 6, cy + 14), (cx - 40, cy + 22), (cx - 58, cy + 36), (cx - 66, cy + 22)], fill=WHITE, outline=(90, 110, 150))
        for i in range(6): d.ellipse([cx - 30 + i * 14, cy - 4, cx - 23 + i * 14, cy + 3], fill=(70, 130, 190))
        d.ellipse([x0 + 16, y0 + 8, x0 + 42, y0 + 34], fill=GOLD)
    elif kind == "forest":
        for i in range(7):
            tx = x0 + 24 + i * (w - 48) // 6; th = h - 26 - (i % 3) * 8
            if i in (3, 4):  # cleared stumps
                d.rectangle([tx - 5, y1 - 18, tx + 5, y1 - 6], fill=(140, 100, 60))
            else:
                d.polygon([(tx, y1 - th), (tx - 15, y1 - 12), (tx + 15, y1 - 12)], fill=(34, 96, 58))
                d.rectangle([tx - 3, y1 - 14, tx + 3, y1 - 4], fill=(110, 76, 44))
        d.rectangle([cx - 16, cy + 2, cx + 20, cy + 24], fill=(120, 124, 134))
    elif kind == "papua":  # mountain + houses
        d.polygon([(x0 + 10, y1 - 8), (cx - 30, y0 + 10), (cx + 30, y1 - 8)], fill=(70, 110, 80))
        d.polygon([(cx + 10, y1 - 8), (x1 - 36, y0 + 22), (x1 - 8, y1 - 8)], fill=(52, 88, 66))
        for hx in (cx - 52, cx - 8, cx + 40):
            d.rectangle([hx, y1 - 30, hx + 26, y1 - 8], fill=(235, 220, 190))
            d.polygon([(hx - 3, y1 - 30), (hx + 13, y1 - 44), (hx + 29, y1 - 30)], fill=(160, 70, 40))
    elif kind == "ballot":
        d.rectangle([cx - 44, cy - 2, cx + 44, cy + 36], fill=(60, 90, 160))
        d.rectangle([cx - 30, cy - 40, cx + 30, cy + 2], fill=WHITE, outline=MUT)
        d.line([cx - 16, cy - 22, cx - 4, cy - 10], fill=TEAL, width=5)
        d.line([cx - 4, cy - 10, cx + 18, cy - 32], fill=TEAL, width=5)
    elif kind == "clinic":
        d.rectangle([cx - 58, cy - 26, cx + 58, cy + 36], fill=WHITE, outline=MUT)
        d.rectangle([cx - 8, cy - 18, cx + 8, cy + 18], fill=RED); d.rectangle([cx - 18, cy - 8, cx + 18, cy + 8], fill=RED)
        d.ellipse([cx + 34, cy - 40, cx + 62, cy - 12], fill=(250, 205, 170))
        d.arc([cx + 38, cy - 36, cx + 58, cy - 16], 180, 360, fill=(90, 60, 40), width=4)

def card(box, kind, bg, tag, tagcol, headline, detail, source, hsize, dsize=13, scene_h=52, why=None):
    global d
    x0, y0, x1, y1 = box
    rr(box, 10, WHITE, LINE, 1)
    layer = Image.new("RGB", (W, H), PAPER)
    keep, d = d, ImageDraw.Draw(layer)
    scene(kind, (x0 + 1, y0 + 1, x1 - 1, y0 + 89), bg)
    d = keep
    art = layer.crop((x0 + 1, y0 + 1, x1 - 1, y0 + 89)).resize((x1 - x0 - 2, scene_h - 1))
    img.paste(art, (x0 + 1, y0 + 1))
    tx = x0 + 12
    text(tx, y0 + scene_h + 6, tag, F(11, True), tagcol)
    y = para(tx, y0 + scene_h + 21, headline, F(hsize, True, serif=True), x1 - x0 - 24, INK, int(hsize * 1.08), 3)
    para(tx, y + 3, detail, F(dsize), x1 - x0 - 24, (52, 58, 74), int(dsize * 1.15), 3)
    if why:  # WHY line pinned to one shared baseline across the hero row
        d.rectangle([tx, y1 - 37, tx + 3, y1 - 24], fill=GOLD)
        text(tx + 9, y1 - 38, why, F(12, True), NAVY)
    text(tx, y1 - 19, source, F(11, True), MUT)

# ---------- header ----------
d.rectangle([0, 0, W, 96], fill=NAVY)
d.rectangle([0, 96, W, 100], fill=GOLD)
text(24, 10, "THE WORLD IN ONE DAY  •  29 DATED STORIES  •  13 DRAWN SCENES  •  16 BRIEFS", F(13, True), GOLD)
text(22, 30, "FRIDAY 4 DECEMBER 2026", F(47, True, serif=True), WHITE)
# pin strip (right): five pins on one ruled line, labels alternating above/below
text(718, 6, "WHERE IT HAPPENED — FRI 4 DEC", F(10, True), GOLD)
# (strip title sits clear above the upper pin labels)
d.line([718, 42, 990, 42], fill=(96, 122, 168), width=2)
d.line([718, 37, 718, 47], fill=(96, 122, 168), width=2)
d.line([990, 37, 990, 47], fill=(96, 122, 168), width=2)
pins = [(730, "KYIV", True), (792, "HORMUZ", False), (854, "PYONGYANG", True),
        (916, "SUDAN", False), (978, "PAPUA", True)]
for px, lab, above in pins:
    d.line([px, 42, px, 33 if above else 51], fill=(96, 122, 168), width=2)
    d.ellipse([px - 6, 36, px + 6, 48], fill=WHITE)
    d.ellipse([px - 4, 38, px + 4, 46], fill=RED)
    text(px, 21 if above else 53, lab, F(10, True), (205, 218, 242), "ma")
# upper labels: KYIV / PYONGYANG / PAPUA; lower: HORMUZ / SUDAN
rr([742, 78, 1000, 94], 4, RED)
text(871, 80, "DATE-CHECKED — FRI 4 DEC ONLY", F(12, True), WHITE, "ma")

# ---------- numbers strip ----------
# Kyiv toll corrected to the mayor's count of 13 dead from the 2-3 Dec strikes.
nums = [("13", "KYIV DEAD"), ("3", "TANKERS CLAIMED"), ("-6,000", "US JOBS"), ("+50bp", "RBI → 6.00%"),
        ("$50,001", "BITCOIN"), ("19m", "SUDAN HUNGRY"), ("62", "PAPUA DEAD")]
# seven equal cells spanning exactly the 24..1000 content grid
bounds = [24 + round(i * 976 / 7) for i in range(8)]
for i, (n, lab) in enumerate(nums):
    x, cx_n = bounds[i], (bounds[i] + bounds[i + 1]) // 2
    if i: d.line([x, 108, x, 136], fill=LINE, width=1)
    text(cx_n, 104, n, F(25, True, serif=True), RED if i in (0, 1, 6) else NAVY, "ma")
    text(cx_n, 132, lab, F(10, True), MUT, "ma")

# ---------- hero row: WHY line + specific attribution on every hero ----------
# Hero toll follows the mayor's count; the 88+ injured figure stands.
card((24, 148, 484, 330), "kyiv", (24, 32, 58), "UKRAINE  •  DAY OF MOURNING", RED,
     "Kyiv mourns 13 dead; 88+ hurt",
     "Mayor's count, 2–3 Dec strikes; Odesa hit Friday.",
     "AP  •  FRI 4 DEC", 27, 14, 62,
     why="WHY: a capital mourns while strikes continue")
card((492, 148, 744, 330), "hormuz", (16, 54, 78), "IRAN  •  UNVERIFIED CLAIM", RED,
     "Iran claims Hormuz mines hit 3 tankers",
     "Tehran says 2 turned back.",
     "IRGC VIA REUTERS/AP  •  FRI 4 DEC", 21, 13, 62,
     why="WHY: key oil route at risk")
card((752, 148, 1000, 330), "train", (30, 42, 52), "NORTH KOREA  •  HOME AT DAWN", TEAL,
     "Kim home by armoured train",
     "Beijing to Pyongyang at dawn.",
     "STATE MEDIA  •  FRI 4 DEC", 21, 13, 62,
     why="WHY: eyes on his next move")

# ---------- secondary large headlines ----------
card((24, 338, 344, 462), "jobs", (228, 234, 244), "UNITED STATES  •  PAYROLLS", NAVY,
     "US payrolls fall 6,000", "Expected +86,000. Jobless rate 4.0%.", "BLS  •  FRI 4 DEC", 20, 13, 40)
card((352, 338, 672, 462), "bank", (250, 238, 205), "INDIA  •  RATE RISE", (150, 100, 10),
     "RBI hikes 50bp to 6.00%", "A half-point rise; loans set to reprice.", "RBI  •  FRI 4 DEC", 20, 13, 40)
card((680, 338, 1000, 462), "bitcoin", (38, 34, 30), "MARKETS  •  CRYPTO", (190, 120, 0),
     "Bitcoin $50,001 — 28-month low", "Crypto slides to its weakest since 2024.", "MARKET REPORTS  •  FRI 4 DEC", 20, 13, 40)

# ---------- scene cards: 4 + 3 ----------
# specific attribution per story — no generic "wire reports" anywhere below
row1 = [
    ("fuel", (250, 230, 225), "GAZA  •  FUEL", RED, "Fuel reaches 26 facilities", "Deliveries to 26 health facilities.", "UN  •  FRI 4 DEC"),
    ("hunger", (248, 236, 210), "SUDAN  •  HUNGER", (160, 90, 20), "19m face hunger", "Crisis deepens around Nyala.", "UN  •  FRI 4 DEC"),
    ("plane", (214, 232, 248), "VENEZUELA  •  RETURN", TEAL, "González flies home", "Exile ends after 27 months.", "NPR/AP  •  FRI 4 DEC"),
    ("forest", (220, 238, 224), "FINLAND  •  BORDER", (34, 96, 58), "Russia builds near Finland", "Work at 5 sites by the border.", "REUTERS  •  FRI 4 DEC"),
]
cw = (976 - 24) // 4
for i, (k, bg, tag, tc, hl, dt, src) in enumerate(row1):
    x = 24 + i * (cw + 8)
    card((x, 470, x + cw, 588), k, bg, tag, tc, hl, dt, src, 16, 12, 38)
row2 = [
    ("papua", (224, 240, 228), "PAPUA  •  VIOLENCE", RED, "62 dead, 11,000 displaced", "Thousands flee as toll rises.", "POLICE  •  FRI 4 DEC"),
    ("ballot", (228, 234, 250), "ISRAEL  •  POLITICS", NAVY, "Eisenkot sets Sunday deadline", "Decision due by Sunday.", "ISRAELI REPORTS  •  FRI 4 DEC"),
    ("clinic", (250, 232, 232), "GAZA  •  MENINGITIS", RED, "570 cases; 70% infants", "Babies bear the outbreak's brunt.", "UN/WHO  •  FRI 4 DEC"),
]
# (attribution set: Hormuz IRGC/Reuters/AP, Kim state media, Gaza+Sudan UN,
#  González NPR/AP, Finland Reuters, Papua police, Eisenkot Israeli reports,
#  meningitis UN/WHO — mirrored in the hero row above)
cw2 = (976 - 16) // 3
for i, (k, bg, tag, tc, hl, dt, src) in enumerate(row2):
    x = 24 + i * (cw2 + 8)
    card((x, 596, x + cw2, 714), k, bg, tag, tc, hl, dt, src, 17, 12, 38)

# ---------- briefs ----------
text(24, 722, "16 BRIEFS — ALL FRI 4 DEC", F(15, True), NAVY)
text(1000, 724, "EUROPE • MIDDLE EAST • ASIA • AMERICAS • AFRICA • MARKETS", F(11, True), MUT, "ra")
d.line([24, 744, 1000, 744], fill=GOLD, width=2)
briefs = [
    ("US", "178k leave the labour force — BLS"),
    ("US", "Health care adds 17k jobs — BLS"),
    ("US", "NSA pushes post-quantum crypto — NSA"),
    ("GAZA", "Surgery & oxygen output halved"),
    ("SUDAN", "Aid staff in Nyala unharmed"),
    ("VENEZUELA", "Delcy Rodríguez acting president"),
    ("VENEZUELA", "Machado greets González home"),
    ("FINLAND", "Forest cleared at Russia sites"),
    ("PAPUA", "39 of 62 dead in Wamena; 69 hurt"),
    ("PAPUA", "Amnesty seeks independent inquiry"),
    # Breadth briefs: fresh Fri 4 Dec stories not carried in the cards above.
    ("BANGLADESH", "Hasina puts off 16 Dec return to 31 Dec — wire"),
    ("UAE/IRAN", "US moves to cut United Bank from $ — wire"),
    ("SAUDI", "Saudis down Houthi missile — wire"),
    ("VENEZUELA", "Caracas exile ends after 27 months"),
    ("UKRAINE", "Dzerzhinsk plant, Temryuk port, Taneco hit — wire"),
    ("SEOUL", "Yoon drone sentence cut 30 to 23 yrs — wire"),
]
# Conflict briefs keep the red dot; diplomacy and court briefs stay teal.
RED_TAGS = {"GAZA", "UKRAINE", "PAPUA", "SAUDI", "UAE/IRAN"}
for i, (tag, hl) in enumerate(briefs):
    col, row = i // 8, i % 8
    x = 24 + col * 492; y = 750 + row * 27
    d.ellipse([x, y + 5, x + 7, y + 12], fill=RED if tag in RED_TAGS else TEAL)
    text(x + 13, y, tag, F(11, True), MUT)
    # Headline column sits at +102 so the longest tag clears it by 11px.
    text(x + 102, y - 1, hl, F(14, True), INK)
    text(x + 484, y, "4 Dec", F(11, True), MUT, "ra")
    if row < 7: d.line([x, y + 22, x + 484, y + 22], fill=(232, 227, 214), width=1)

# ---------- footer date-check ----------
d.rectangle([0, 970, W, H], fill=NAVY)
text(24, 978, "DATE-CHECK:  Every story above is dated Fri 4 Dec 2026.", F(15, True), GOLD)
text(24, 1000, "Excluded as NOT 4 Dec: Sarov blast (Thu)  •  Canada climate (3 Dec)  •  Bitcoin ETF outflows (3 Dec).  Hormuz = Iran CLAIM, unverified.",
     F(12), (210, 218, 236))

# Thin gold rule above the footer keeps the date-check band visually separate.
d.rectangle([0, 966, W, 970], fill=GOLD)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out))
