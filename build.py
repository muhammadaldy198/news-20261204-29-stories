#!/usr/bin/env python3
"""Draw Friday 4 December 2026 as one broadsheet image (1024x1024).

29 dated stories: 13 drawn scene cards + 16 one-line briefs.
Every story happened, or was first reported, on Friday 4 Dec 2026.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (247, 241, 227)
PAPER = (255, 252, 244)
NAVY = (13, 33, 55)
INK = (26, 26, 26)
RED = (193, 39, 45)
TEAL = (14, 124, 123)
GOLD = (217, 164, 65)
GREY = (96, 92, 84)
LINE = (216, 206, 186)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill, leading):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------- scenes (each drawn inside box x, y, w, h) ----------

def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 38, 64))
    for i, bw in enumerate([46, 30, 58, 36, 50, 28, 44, 34]):
        bx = x + 14 + i * (w - 28) // 8
        bh = 26 + (i * 13) % 30
        d.rectangle([bx, y + h - bh, bx + bw * w // 420, y + h], fill=(10, 18, 34))
        for wy in range(y + h - bh + 6, y + h - 6, 11):
            d.rectangle([bx + 5, wy, bx + 10, wy + 5], fill=(240, 205, 120))
    for fx in (x + w // 3, x + 2 * w // 3):
        d.line([fx, y + 8, fx, y + h - 4], fill=(200, 200, 205), width=3)
        d.rectangle([fx, y + 26, fx + 52, y + 38], fill=(0, 91, 187))
        d.rectangle([fx, y + 38, fx + 52, y + 50], fill=(255, 213, 0))
    for cx in range(x + 30, x + w - 20, 34):
        d.ellipse([cx, y + h - 13, cx + 7, y + h - 4], fill=(255, 176, 66))


def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 158))
    d.polygon([(x, y + h), (x + w * 0.42, y + h * 0.34), (x + w, y + h * 0.52),
               (x + w, y + h)], fill=(38, 110, 140))
    d.polygon([(x, y), (x + w, y), (x + w, y + h * 0.30), (x + w * 0.42, y + h * 0.34),
               (x, y + h * 0.62)], fill=(226, 205, 168))
    d.text((x + 10, y + 6), "IRAN", font=font(SANS_B, 15), fill=NAVY)
    d.text((x + 10, y + h - 22), "OMAN", font=font(SANS_B, 15), fill=(255, 255, 255))
    tx, ty = x + w // 2 - 46, y + h // 2 + 4
    d.polygon([(tx, ty + 16), (tx + 92, ty + 16), (tx + 78, ty + 30), (tx + 12, ty + 30)],
              fill=(40, 40, 46))
    d.rectangle([tx + 14, ty, tx + 62, ty + 16], fill=(178, 52, 44))
    d.rectangle([tx + 66, ty - 8, tx + 80, ty + 16], fill=(235, 235, 230))
    for mx, my in [(tx - 26, ty + 22), (tx + 108, ty + 10), (tx + 60, ty + 38)]:
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(30, 30, 34))
        for dx, dy in [(-11, 0), (11, 0), (0, -11), (0, 11)]:
            d.line([mx, my, mx + dx, my + dy], fill=(30, 30, 34), width=3)
    d.rounded_rectangle([x + w - 96, y + 6, x + w - 8, y + 30], 6, fill=RED)
    d.text((x + w - 86, y + 10), "CLAIM ?", font=font(SANS_B, 15), fill=(255, 255, 255))


def scene_kim(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 205, 150))
    d.ellipse([x + w - 92, y + 8, x + w - 34, y + 66], fill=(245, 150, 60))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(70, 74, 60))
    ty = y + h - 62
    d.rounded_rectangle([x + 18, ty, x + w - 18, ty + 34], 8, fill=(34, 64, 44))
    d.rectangle([x + 18, ty + 24, x + w - 18, ty + 29], fill=GOLD)
    for wx in range(x + 34, x + w - 44, 30):
        d.rectangle([wx, ty + 8, wx + 18, ty + 20], fill=(255, 226, 160))
    for wx in range(x + 40, x + w - 30, 44):
        d.ellipse([wx, ty + 32, wx + 14, ty + 44], fill=(20, 20, 22))
    d.rounded_rectangle([x + w - 128, y + 8, x + w - 10, y + 32], 5, fill=NAVY)
    d.text((x + w - 118, y + 12), "PYONGYANG", font=font(SANS_B, 14), fill=(255, 255, 255))


def scene_papua(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 216, 205))
    d.polygon([(x, y + h), (x + w * 0.30, y + 8), (x + w * 0.58, y + h)], fill=(74, 110, 84))
    d.polygon([(x + w * 0.36, y + h), (x + w * 0.68, y + 4), (x + w, y + h)], fill=(52, 88, 66))
    d.polygon([(x + w * 0.60, y + 22), (x + w * 0.68, y + 4), (x + w * 0.77, y + 24),
               (x + w * 0.68, y + 30)], fill=(90, 90, 92))
    for tx in range(x + 22, x + w - 30, 52):
        d.polygon([(tx, y + h - 6), (tx + 17, y + h - 28), (tx + 34, y + h - 6)],
                  fill=(242, 238, 226), outline=(120, 116, 104))


def scene_kospi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 28, 44))
    pts = [(x + 16, y + h - 18), (x + w * 0.30, y + 14), (x + w * 0.46, y + 10),
           (x + w * 0.62, y + h * 0.48), (x + w - 18, y + h - 12)]
    d.line(pts, fill=(255, 92, 82), width=5)
    for px, py in pts:
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(255, 210, 90))
    d.rectangle([x + 8, y + 5, x + 138, y + 27], fill=(20, 28, 44))
    d.text((x + 12, y + 8), "KOSPI 5,241.55", font=font(SANS_B, 15), fill=(255, 255, 255))
    d.rectangle([x + w - 96, y + h - 30, x + w - 8, y + h - 4], fill=(20, 28, 44))
    d.text((x + w - 90, y + h - 26), "-5.01%", font=font(SANS_B, 19), fill=(255, 92, 82))


def scene_woolworths(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 66, 52))
    cx, cy = x + w // 2 - 26, y + 5
    d.polygon([(cx, cy), (cx + 52, cy), (cx + 52, cy + h * 0.48),
               (cx + 26, cy + h - 8), (cx, cy + h * 0.48)], fill=(240, 234, 214))
    d.ellipse([cx + 15, cy + 9, cx + 37, cy + 31], outline=RED, width=5)
    d.rectangle([cx + 17, cy + 24, cx + 35, cy + 42], fill=RED)
    d.ellipse([cx + 23, cy + 29, cx + 29, cy + 35], fill=(255, 255, 255))
    d.text((x + 14, y + h - 26), "14M", font=font(SERIF_B, 26), fill=(255, 255, 255))
    d.text((x + w - 118, y + h - 24), "RECORDS", font=font(SANS_B, 15), fill=(255, 255, 255))


def scene_payrolls(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 246))
    base = y + h - 12
    for i, bh in enumerate([30, 24, 34, 20, 12]):
        bx = x + 26 + i * (w - 52) // 5
        d.rectangle([bx, base - bh, bx + 26, base], fill=(70, 110, 170) if i < 4 else RED)
    d.line([x + 14, base, x + w - 14, base], fill=NAVY, width=3)
    d.rectangle([x + w - 82, y + 4, x + w - 10, y + 28], fill=(232, 238, 246))
    d.text((x + w - 74, y + 6), "-6,000", font=font(SANS_B, 17), fill=RED)


def scene_rbi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(244, 231, 205))
    d.polygon([(x + 22, y + 20), (x + w // 2, y + 4), (x + w - 22, y + 20)], fill=(146, 104, 52))
    for cx in range(x + 36, x + w - 30, 34):
        d.rectangle([cx, y + 24, cx + 12, y + h - 12], fill=(196, 158, 96))
    d.rectangle([x + 22, y + h - 12, x + w - 22, y + h - 5], fill=(146, 104, 52))
    d.ellipse([x + w // 2 - 21, y + 14, x + w // 2 + 21, y + 50], fill=NAVY)
    d.text((x + w // 2 - 11, y + 20), "%", font=font(SERIF_B, 24), fill=(255, 255, 255))


def scene_sydney(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(252, 196, 120))
    d.ellipse([x + 16, y + 6, x + 62, y + 52], fill=(245, 120, 40))
    for i, bh in enumerate([20, 30, 24, 34, 22]):
        bx = x + w // 2 + i * 22
        d.rectangle([bx, y + h - bh, bx + 17, y + h], fill=(120, 70, 50))
    d.rectangle([x + 70, y + 5, x + 142, y + 36], fill=(252, 196, 120))
    d.text((x + 74, y + 8), "40°C+", font=font(SERIF_B, 24), fill=RED)


def scene_sudan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 222, 190))
    for i in range(3):
        bx = x + 26 + i * (w - 52) // 3
        d.pieslice([bx, y + h - 30, bx + 48, y + h + 2], 0, 180, fill=(150, 96, 44))
        d.line([bx + 24, y + h - 28, bx + 24, y + 8], fill=(180, 140, 60), width=3)
        for dy in (0, 8, 16):
            d.ellipse([bx + 15, y + 6 + dy, bx + 24, y + 15 + dy], fill=GOLD)
            d.ellipse([bx + 24, y + 6 + dy, bx + 33, y + 15 + dy], fill=GOLD)
    d.rectangle([x + w - 68, y + 4, x + w - 8, y + 32], fill=(240, 222, 190))
    d.text((x + w - 62, y + 6), "19m", font=font(SERIF_B, 22), fill=RED)


def scene_venezuela(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(198, 224, 238))
    px, py = x + 26, y + h // 2
    d.polygon([(px, py), (px + w - 70, py - 12), (px + w - 44, py + 2),
               (px + 30, py + 12)], fill=(250, 250, 248), outline=(120, 130, 140))
    d.polygon([(px + 8, py), (px - 6, py - 24), (px + 22, py - 4)], fill=(30, 80, 160))
    for wx in range(px + 44, px + w - 90, 20):
        d.ellipse([wx, py - 4, wx + 7, py + 3], fill=(60, 110, 160))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(90, 96, 104))


def scene_france(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(36, 84, 120))
    tx, ty = x + 24, y + h - 30
    d.polygon([(tx, ty + 12), (tx + w - 60, ty + 12), (tx + w - 84, ty + 26),
               (tx + 20, ty + 26)], fill=(34, 36, 42))
    for i in range(4):
        d.ellipse([tx + 36 + i * 52, ty, tx + 72 + i * 52, ty + 14], fill=(170, 60, 44))
    d.rectangle([tx + w - 108, ty - 12, tx + w - 88, ty + 12], fill=(235, 235, 230))
    d.text((x + 12, y + 7), "40 NATIONS", font=font(SANS_B, 16), fill=(255, 255, 255))
    d.rectangle([x + w - 78, y + 5, x + w - 10, y + 29], fill=(36, 84, 120))
    d.text((x + w - 70, y + 8), "PARIS", font=font(SANS_B, 16), fill=(255, 220, 130))


def scene_gaza_fuel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 208))
    d.rounded_rectangle([x + 26, y + 12, x + 96, y + h - 10], 6, fill=(196, 52, 44))
    d.rectangle([x + 44, y + 24, x + 78, y + 34], fill=(255, 255, 255))
    d.rectangle([x + 56, y + 18, x + 66, y + 40], fill=(255, 255, 255))
    d.line([x + 96, y + 24, x + w - 120, y + h - 8], fill=(70, 70, 76), width=6)
    d.rounded_rectangle([x + w - 112, y + 8, x + w - 12, y + 32], 6, fill=NAVY)
    d.text((x + w - 100, y + 12), "26 SITES", font=font(SANS_B, 15),
           fill=(255, 255, 255))


# ---------- cards ----------

def card(d, x, y, w, h, scene, kicker, kicker_color, headline, dek, source,
         head_size=21, dek_size=13.5, scene_h=62, why=None):
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=PAPER, outline=LINE, width=2)
    scene(d, x + 3, y + 3, w - 6, scene_h)
    ty = y + scene_h + 9
    d.text((x + 12, ty), kicker, font=font(SANS_B, 12), fill=kicker_color)
    sf = font(SANS_B, 10)
    d.text((x + w - 12 - d.textlength(source, font=sf), ty + 1), source, font=sf,
           fill=GREY)
    ty += 17
    ty = text_block(d, x + 12, ty, headline, font(SERIF_B, head_size), w - 24, INK,
                    head_size + 2)
    ty += 2
    ty = text_block(d, x + 12, ty, dek, font(SANS, int(dek_size)), w - 24, (52, 50, 46),
                    int(dek_size) + 3)
    if why:
        ty += 4
        d.rectangle([x + 12, ty + 1, x + 17, ty + 15], fill=GOLD)
        d.text((x + 23, ty), why, font=font(SANS_B, 13), fill=NAVY)
        ty += 19
    return ty


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    margin, gutter = 24, 12
    inner = W - 2 * margin

    # Masthead
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((margin, 12), "THE WORLD IN ONE DAY  •  29 DATED STORIES  •  13 DRAWN SCENES  •  16 BRIEFS",
           font=font(SANS_B, 15), fill=GOLD)
    d.text((margin, 34), "FRIDAY 4 DECEMBER 2026", font=font(SERIF_B, 52),
           fill=(255, 255, 255))
    d.rounded_rectangle([W - 252, 14, W - margin, 46], 8, fill=RED)
    d.text((W - 238, 21), "DATE-CHECKED", font=font(SANS_B, 17), fill=(255, 255, 255))
    d.text((W - 238, 54), "FRI 4 DEC ONLY", font=font(SANS_B, 16), fill=(255, 220, 130))

    # Stat strip
    stats = [("14", "KYIV DEAD"), ("62", "PAPUA DEAD"), ("-5.01%", "KOSPI"),
             ("-6,000", "US JOBS"), ("6.00%", "RBI REPO"), ("14M", "RECORDS BREACHED"),
             ("19m", "SUDAN HUNGRY")]
    sw = inner // len(stats)
    for i, (num, label) in enumerate(stats):
        sx = margin + i * sw
        if i:
            d.line([sx, 108, sx, 140], fill=LINE, width=2)
        nf = font(SERIF_B, 30)
        d.text((sx + (sw - d.textlength(num, font=nf)) / 2, 102), num, font=nf,
               fill=RED if i % 2 == 0 else NAVY)
        lf = font(SANS_B, 11)
        d.text((sx + (sw - d.textlength(label, font=lf)) / 2, 136), label, font=lf,
               fill=GREY)
    d.line([margin, 150, W - margin, 150], fill=GOLD, width=3)

    # Lead row
    y = 156
    lw = [396, 286, 286]
    xs = [margin, margin + lw[0] + gutter, margin + lw[0] + lw[1] + 2 * gutter]
    card(d, xs[0], y, lw[0], 214, scene_kyiv, "UKRAINE • DAY OF MOURNING", RED,
         "Kyiv mourns as toll rises to 14",
         "88+ hurt in 2–3 Dec strikes; Odesa hit again Friday, 5 hurt. "
         "Flags at half-mast, events banned.",
         "PROSECUTOR/AP • FRI", head_size=28, dek_size=15, scene_h=68,
         why="WHY: a capital mourns while strikes continue")
    card(d, xs[1], y, lw[1], 214, scene_hormuz, "IRAN • CLAIM", RED,
         "Iran claims Hormuz mines hit 3 tankers",
         "Ships unnamed; Tehran says 2 turned back.",
         "IRGC/REUTERS", head_size=25, dek_size=14, scene_h=68,
         why="WHY: key oil route at risk")
    card(d, xs[2], y, lw[2], 214, scene_kim, "NORTH KOREA • DAWN", TEAL,
         "Kim home by armoured train at dawn",
         "Beijing to Pyongyang after state visit.",
         "STATE MEDIA • FRI", head_size=25, dek_size=14, scene_h=68,
         why="WHY: eyes on his next move")

    # Second row
    y = 378
    cw = (inner - 2 * gutter) // 3
    xs = [margin + i * (cw + gutter) for i in range(3)]
    card(d, xs[0], y, cw, 154, scene_papua, "PAPUA • VIOLENCE", RED,
         "Papua toll rises to 62 dead",
         "39 in Wamena; 69 hurt, 11,111 displaced, police said Friday.",
         "POLICE • FRI", head_size=22, scene_h=52)
    card(d, xs[1], y, cw, 154, scene_kospi, "SOUTH KOREA • MARKETS", RED,
         "KOSPI sinks 5.01% in AI rout",
         "Sidecar halt; OpenAI revenue report hits chip shares.",
         "KRX/YONHAP • FRI", head_size=22, scene_h=52)
    card(d, xs[2], y, cw, 154, scene_woolworths, "AUSTRALIA • CYBER", TEAL,
         "Woolworths breach: 14M records",
         "Names, birth dates, addresses accessed; bank cards safe.",
         "WOOLWORTHS • FRI", head_size=22, scene_h=52)

    # Third row, four cards
    y = 540
    cw4 = (inner - 3 * gutter) // 4
    xs = [margin + i * (cw4 + gutter) for i in range(4)]
    card(d, xs[0], y, cw4, 122, scene_payrolls, "US • PAYROLLS", NAVY,
         "US payrolls fall 6,000", "Expected +86k; jobless 4.0%.",
         "BLS • FRI", head_size=19, dek_size=13, scene_h=40)
    card(d, xs[1], y, cw4, 122, scene_rbi, "INDIA • RATE RISE", (160, 104, 20),
         "RBI hikes 50bp to 6.00%", "Half-point rise reprices loans.",
         "RBI • FRI", head_size=19, dek_size=13, scene_h=40)
    card(d, xs[2], y, cw4, 122, scene_sydney, "AUSTRALIA • HEAT", RED,
         "Sydney bakes near 40°C", "Total fire ban; west past 40°.",
         "REUTERS • FRI", head_size=19, dek_size=13, scene_h=40)
    card(d, xs[3], y, cw4, 122, scene_sudan, "SUDAN • HUNGER", (160, 104, 20),
         "Sudan: 19m face hunger", "Crisis deepens around Nyala.",
         "UN • FRI", head_size=19, dek_size=13, scene_h=40)

    # Fourth row, three cards
    y = 670
    xs = [margin + i * (cw + gutter) for i in range(3)]
    card(d, xs[0], y, cw, 122, scene_venezuela, "VENEZUELA • RETURN", TEAL,
         "González flies home to Caracas",
         "Exile ends after 27 months; Machado greets him.",
         "NPR/AP • FRI", head_size=20, dek_size=13, scene_h=40)
    card(d, xs[1], y, cw, 122, scene_france, "FRANCE • SHADOW FLEET", NAVY,
         "40 nations target shadow fleet",
         "Paris talks weigh boarding tankers, fuel sanctions.",
         "AP/REUTERS • FRI", head_size=20, dek_size=13, scene_h=40)
    card(d, xs[2], y, cw, 122, scene_gaza_fuel, "GAZA • FUEL", RED,
         "Fuel reaches 26 health facilities",
         "Deliveries resume as winter storms flood tents.",
         "UN • FRI", head_size=20, dek_size=13, scene_h=40)

    # Briefs
    y = 800
    d.text((margin, y), "16 BRIEFS — ALL FRI 4 DEC", font=font(SANS_B, 16), fill=NAVY)
    right = "EUROPE • MIDDLE EAST • ASIA • AMERICAS • AFRICA • MARKETS • SPORT"
    rf = font(SANS_B, 12)
    d.text((W - margin - d.textlength(right, font=rf), y + 3), right, font=rf, fill=GREY)
    d.line([margin, y + 24, W - margin, y + 24], fill=GOLD, width=2)
    briefs = [
        ("ITALY", "24h general strike halts trains, flights"),
        ("US", "Bolton gets 6 months over classified notes"),
        ("SPACE", "Falcon 9 launches CHORUS radar pair"),
        ("MARKETS", "Bitcoin $50,001 — weakest since 2024"),
        ("FINLAND", "Russia builds at 5 sites near border"),
        ("GAZA", "Meningitis: 570 cases, 70% infants"),
        ("ISRAEL", "Eisenkot sets Sunday deadline"),
        ("GAMBIA", "Silent eve before Saturday marble vote"),
        ("GAZA", "Storm floods tents; UN urges aid entry"),
        ("CANADA", "Jobs +23,900; jobless falls to 6.4%"),
        ("CHESS", "Sindarov leads Gukesh 5.5–3.5; Game 9 drawn"),
        ("FAITH", "Hanukkah first candle lit at sundown"),
        ("VENEZUELA", "Delcy Rodríguez acting president"),
        ("US", "NSA pushes post-quantum crypto shift"),
        ("PAPUA", "Amnesty seeks independent inquiry"),
        ("EU", "EPPO: 180+ searches in fuel-fraud probe"),
    ]
    col_w = (inner - gutter) // 2
    for i, (place, line) in enumerate(briefs):
        bx = margin + (i // 8) * (col_w + gutter)
        by = y + 30 + (i % 8) * 18
        d.ellipse([bx, by + 5, bx + 8, by + 13], fill=RED if i % 3 == 0 else TEAL)
        d.text((bx + 15, by + 1), place, font=font(SANS_B, 12), fill=GREY)
        d.text((bx + 98, by), line, font=font(SANS_B, 14), fill=INK)
        d.text((bx + col_w - 32, by + 1), "4 Dec", font=font(SANS, 12), fill=GREY)

    # Date-check footer
    d.rectangle([0, 982, W, H], fill=NAVY)
    d.text((margin, 988), "DATE-CHECK:  Every story above happened or was first reported Fri 4 Dec 2026.",
           font=font(SANS_B, 15), fill=(255, 220, 130))
    d.text((margin, 1008),
           "Left out as NOT 4 Dec: Sarov blast (Thu) • Canada climate plan (3 Dec) • Bitcoin ETF outflows (3 Dec).  Hormuz = Iran CLAIM, unverified.",
           font=font(SANS, 13), fill=(230, 232, 238))

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
