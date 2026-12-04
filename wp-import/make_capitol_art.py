"""Draws the eight Capitol-season illustrations used on the Community page.

Writes site-deploy/assets/images/capitol/<year>.svg. Flat, site-palette scenes:
original artwork, so no photo rights are needed.
Run: python wp-import/make_capitol_art.py
"""
import math
import os
import random

W, H = 640, 440
OUT = os.path.join(os.path.dirname(__file__), "..", "site-deploy", "assets", "images", "capitol")

NIGHT, PINE, PINE_L, PINE_D = "#0b1f15", "#1b4a32", "#2e5e43", "#0f2e1e"
SNOW, SHADE, GOLD, GOLD_L, RED, RED_D = "#f1e6cf", "#e6d6b6", "#c79a3e", "#e9c46f", "#b3262b", "#7a1f24"
WOOD = "#5a3a22"

# the site's tiered pine, in a 24 x 31 box (x 4..28, y 1..32)
PINE_PTS = [(16, 2), (21.1, 8.5), (18.3, 7.1), (23, 15), (19.2, 13.6), (25, 21.5), (20.1, 20.1), (27, 28),
            (18, 28), (18, 32), (14, 32), (14, 28), (5, 28), (11.9, 20.1), (7, 21.5), (12.8, 13.6), (9, 15),
            (13.7, 7.1), (10.9, 8.5)]


def tree(cx, base, h, fill=PINE_L, narrow=1.0, lights=0, star=False, seed=1, trunk=True):
    s = h / 30.0
    pts = []
    for x, y in PINE_PTS:
        if not trunk and y > 28:
            continue
        pts.append(f"{cx + (x - 16) * s * narrow:.1f},{base + (y - 32) * s:.1f}")
    out = [f'<polygon points="{" ".join(pts)}" fill="{fill}"/>']
    if lights:
        rnd = random.Random(seed)
        cols = [GOLD_L, GOLD_L, SNOW, "#ff7a6b"]
        top, bot = base - 30 * s, base - 5 * s
        for _ in range(lights):
            t = rnd.uniform(0.12, 1.0)
            y = top + (bot - top) * t
            half = 10.5 * s * narrow * t
            x = cx + rnd.uniform(-half, half) * 0.85
            c = rnd.choice(cols)
            r = rnd.uniform(1.6, 2.6) * (h / 160) ** 0.4
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 2.6:.1f}" fill="{c}" opacity=".18"/>'
                       f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}"/>')
    if star:
        out.append(star_shape(cx, base - 30 * s - 4, 9 * (h / 160) ** 0.5))
    return "".join(out)


def star_shape(cx, cy, r):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return (f'<circle cx="{cx}" cy="{cy:.1f}" r="{r * 2.2:.1f}" fill="{GOLD_L}" opacity=".18"/>'
            f'<polygon points="{" ".join(pts)}" fill="{GOLD_L}"/>')


def ribbon_base(cx, base, w):
    """a red-wrapped tree stand with a gold band"""
    return (f'<rect x="{cx - w / 2:.1f}" y="{base - 2:.1f}" width="{w:.1f}" height="22" rx="3" fill="{RED}"/>'
            f'<rect x="{cx - w / 2:.1f}" y="{base + 7:.1f}" width="{w:.1f}" height="4" fill="{GOLD}"/>')


def stars(seed, n=26, ymax=200):
    rnd = random.Random(seed)
    return "".join(f'<circle cx="{rnd.uniform(10, W - 10):.0f}" cy="{rnd.uniform(10, ymax):.0f}" '
                   f'r="{rnd.uniform(.6, 1.5):.1f}" fill="{SNOW}" opacity="{rnd.uniform(.25, .7):.2f}"/>'
                   for _ in range(n))


def sky(top="#123522", bottom=PINE_D):
    return (f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient>'
            f'<radialGradient id="glow" cx=".5" cy=".75" r=".6"><stop offset="0" stop-color="{GOLD_L}" stop-opacity=".28"/>'
            f'<stop offset="1" stop-color="{GOLD_L}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')


def treeline(y, fill, seed, n=26, hmin=30, hmax=70):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x = -20 + i * (W + 40) / (n - 1) + rnd.uniform(-8, 8)
        out.append(tree(x, y + 6, rnd.uniform(hmin, hmax), fill, narrow=rnd.uniform(.8, 1.1), trunk=False))
    out.append(f'<rect x="0" y="{y}" width="{W}" height="{H - y}" fill="{fill}"/>')
    return "".join(out)


def capitol(cx, base, k=1.0, lit=True, seed=3):
    """the 22-storey tower with its wings, and the historic Capitol in front"""
    out = []
    tw, th = 64 * k, 250 * k
    tx, ty = cx - tw / 2, base - th
    body = "#24503a"
    out.append(f'<rect x="{cx - 170 * k:.1f}" y="{base - 78 * k:.1f}" width="{340 * k:.1f}" height="{78 * k:.1f}" fill="{body}"/>')
    out.append(f'<rect x="{tx:.1f}" y="{ty:.1f}" width="{tw:.1f}" height="{th:.1f}" fill="{body}"/>')
    out.append(f'<rect x="{tx + 6 * k:.1f}" y="{ty - 14 * k:.1f}" width="{tw - 12 * k:.1f}" height="{14 * k:.1f}" fill="{body}"/>')
    out.append(f'<rect x="{cx - 4 * k:.1f}" y="{ty - 30 * k:.1f}" width="{8 * k:.1f}" height="{16 * k:.1f}" fill="{body}"/>')
    if lit:
        rnd = random.Random(seed)
        rows = int(th / (10 * k)) - 2
        for r in range(rows):
            for c in range(5):
                if rnd.random() < 0.38:
                    out.append(f'<rect x="{tx + (7 + c * 11) * k:.1f}" y="{ty + (8 + r * 10) * k:.1f}" '
                               f'width="{5 * k:.1f}" height="{4 * k:.1f}" fill="{GOLD_L}" opacity=".75"/>')
    # historic Capitol: block, portico, pediment, dome
    hw, hh = 190 * k, 62 * k
    hx, hy = cx - hw / 2, base - hh
    out.append(f'<rect x="{hx:.1f}" y="{hy:.1f}" width="{hw:.1f}" height="{hh:.1f}" fill="{SHADE}"/>')
    for side in (-1, 1):  # red-and-white striped awnings on the wing windows
        for j in range(2):
            ax = cx + side * (62 + j * 24) * k - 8 * k
            out.append(f'<rect x="{ax:.1f}" y="{hy + 22 * k:.1f}" width="{16 * k:.1f}" height="{26 * k:.1f}" fill="#3b4a3f"/>')
            for st in range(4):
                out.append(f'<rect x="{ax + st * 4 * k:.1f}" y="{hy + 16 * k:.1f}" width="{2 * k:.1f}" height="{9 * k:.1f}" fill="{RED}"/>')
            out.append(f'<rect x="{ax - 1 * k:.1f}" y="{hy + 15 * k:.1f}" width="{18 * k:.1f}" height="{2 * k:.1f}" fill="{RED}"/>')
    pw = 74 * k
    out.append(f'<polygon points="{cx - pw / 2 - 6 * k:.1f},{hy:.1f} {cx:.1f},{hy - 24 * k:.1f} {cx + pw / 2 + 6 * k:.1f},{hy:.1f}" fill="{SNOW}"/>')
    for c in range(5):
        x = cx - pw / 2 + c * pw / 4
        out.append(f'<rect x="{x - 3 * k:.1f}" y="{hy:.1f}" width="{6 * k:.1f}" height="{hh:.1f}" fill="{SNOW}"/>')
    out.append(f'<rect x="{cx - 40 * k:.1f}" y="{hy - 46 * k:.1f}" width="{80 * k:.1f}" height="{22 * k:.1f}" fill="{SHADE}"/>')
    out.append(f'<path d="M{cx - 34 * k:.1f} {hy - 46 * k:.1f} A{34 * k:.1f} {30 * k:.1f} 0 0 1 {cx + 34 * k:.1f} {hy - 46 * k:.1f}Z" fill="{SNOW}"/>')
    out.append(f'<rect x="{cx - 6 * k:.1f}" y="{hy - 90 * k:.1f}" width="{12 * k:.1f}" height="{16 * k:.1f}" fill="{SNOW}"/>')
    out.append(f'<path d="M{cx - 7 * k:.1f} {hy - 90 * k:.1f} Q{cx:.1f} {hy - 102 * k:.1f} {cx + 7 * k:.1f} {hy - 90 * k:.1f}Z" fill="{SNOW}"/>')
    out.append(f'<rect x="{hx - 6 * k:.1f}" y="{base - 4 * k:.1f}" width="{hw + 12 * k:.1f}" height="{6 * k:.1f}" fill="{SNOW}"/>')
    return "".join(out)


def plaque(cx, y, text, w=None):
    w = w or max(70, len(text) * 7.4 + 22)
    return (f'<rect x="{cx - w / 2:.1f}" y="{y}" width="{w:.1f}" height="22" rx="2" fill="{GOLD}"/>'
            f'<rect x="{cx - w / 2 + 3:.1f}" y="{y + 3}" width="{w - 6:.1f}" height="16" rx="1" fill="none" stroke="#8a6420" stroke-width="1"/>'
            f'<text x="{cx:.1f}" y="{y + 15}" text-anchor="middle" font-family="Georgia,serif" font-size="10.5" '
            f'letter-spacing="1.2" fill="{NIGHT}">{text}</text>')


def hall(arches=3, floor=360):
    """a cream hall of arches with a dark floor"""
    out = [f'<rect width="{W}" height="{H}" fill="{SHADE}"/>']
    aw = W / arches
    for i in range(arches):
        x0 = i * aw + 22
        w = aw - 44
        out.append(f'<path d="M{x0:.1f} {floor} V140 A{w / 2:.1f} {w / 2:.1f} 0 0 1 {x0 + w:.1f} 140 V{floor}Z" fill="#d6c39d"/>')
        out.append(f'<path d="M{x0 + 12:.1f} {floor} V148 A{w / 2 - 12:.1f} {w / 2 - 12:.1f} 0 0 1 {x0 + w - 12:.1f} 148 V{floor}Z" fill="{PINE_D}" opacity=".9"/>')
    out.append(f'<rect x="0" y="40" width="{W}" height="10" fill="#d6c39d"/>')
    out.append(f'<rect x="0" y="{floor}" width="{W}" height="{H - floor}" fill="#3a2a1c"/>')
    out.append(f'<rect x="0" y="{floor}" width="{W}" height="6" fill="#6b4f33"/>')
    return "".join(out)


def svg(body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>\n')


def scene_2012():
    b = [f'<rect width="{W}" height="{H}" fill="{SHADE}"/>']
    for i in range(0, W, 40):
        b.append(f'<rect x="{i}" y="0" width="2" height="{H}" fill="#d9c7a2"/>')
    dx, dw = 150, 220  # classical doorway
    b.append(f'<rect x="{dx - 30}" y="96" width="{dw + 60}" height="18" fill="{SNOW}"/>')
    b.append(f'<polygon points="{dx - 36},96 {dx + dw / 2},52 {dx + dw + 36},96" fill="{SNOW}"/>')
    b.append(f'<polygon points="{dx - 16},92 {dx + dw / 2},64 {dx + dw + 16},92" fill="#e2d1ae"/>')
    for x in (dx - 24, dx + dw + 4):
        b.append(f'<rect x="{x}" y="114" width="20" height="252" fill="{SNOW}"/>'
                 f'<rect x="{x - 4}" y="114" width="28" height="8" fill="#e2d1ae"/>')
    b.append(f'<rect x="{dx + 10}" y="134" width="{dw - 20}" height="232" fill="{WOOD}"/>')
    b.append(f'<rect x="{dx + dw / 2 - 1}" y="134" width="2" height="232" fill="#3a2414"/>')
    for x in (dx + 24, dx + dw / 2 + 12):
        for y in (150, 262):
            b.append(f'<rect x="{x}" y="{y}" width="{dw / 2 - 36}" height="92" fill="none" stroke="#3a2414" stroke-width="3"/>')
    b.append(f'<circle cx="{dx + dw / 2 - 12}" cy="258" r="5" fill="{GOLD_L}"/><circle cx="{dx + dw / 2 + 12}" cy="258" r="5" fill="{GOLD_L}"/>')
    b.append(plaque(dx + dw / 2, 104, "OFFICE OF THE GOVERNOR", 196))
    b.append(f'<rect x="0" y="366" width="{W}" height="{H - 366}" fill="#7a1f24"/><rect x="0" y="366" width="{W}" height="5" fill="#5e171c"/>')
    b.append(f'<ellipse cx="500" cy="372" rx="60" ry="8" fill="#000" opacity=".25"/>')
    b.append(tree(500, 360, 250, "#355e3f", narrow=.62, lights=0, seed=12))
    b.append(ribbon_base(500, 352, 64))
    b.append(f'<path d="M500 356 l-14 -10 v20z M500 356 l14 -10 v20z" fill="{GOLD_L}"/>')
    return svg("".join(b), "A Florida red cedar beside the governor's office doors")


def scene_2017():
    b = [sky("#163a27", PINE_D), stars(17), capitol(400, 330, 1.12, seed=17),
         f'<rect x="0" y="330" width="{W}" height="{H - 330}" fill="#14301f"/>',
         f'<ellipse cx="150" cy="350" rx="200" ry="110" fill="url(#glow)"/>',
         tree(150, 356, 230, PINE_L, lights=44, star=True, seed=7)]
    rnd = random.Random(5)
    for row, (y, col) in enumerate(((396, "#0e2619"), (420, NIGHT))):
        for i in range(17):
            x = 20 + i * 38 + rnd.uniform(-6, 6) + row * 18
            if 90 < x < 210 and row == 0:
                continue
            s = rnd.uniform(.9, 1.1)
            b.append(f'<circle cx="{x:.0f}" cy="{y - 26 * s:.0f}" r="{10 * s:.1f}" fill="{col}"/>'
                     f'<path d="M{x - 18 * s:.0f} {y + 30} Q{x - 18 * s:.0f} {y - 12 * s:.0f} {x:.0f} {y - 12 * s:.0f} Q{x + 18 * s:.0f} {y - 12 * s:.0f} {x + 18 * s:.0f} {y + 30}Z" fill="{col}"/>')
    return svg("".join(b), "A lit Christmas tree in front of the Florida Capitol, with a crowd at the ceremony")


def scene_2018():
    b = [sky("#26372f", "#14261c")]
    for x, y, r in ((90, 70, 60), (170, 60, 70), (250, 82, 50), (420, 64, 74), (520, 80, 60), (600, 66, 50)):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.5}" ry="{r * .6}" fill="#3c4c44" opacity=".9"/>')
    for i in range(46):
        x = (i * 37) % (W + 120) - 60
        b.append(f'<line x1="{x}" y1="{110 + (i * 53) % 120}" x2="{x - 34}" y2="{190 + (i * 53) % 120}" stroke="{SNOW}" stroke-width="1.4" opacity=".22"/>')
    b.append(f'<rect x="0" y="330" width="{W}" height="{H - 330}" fill="#1d3a28"/>')
    rnd = random.Random(18)
    for i in range(9):  # wind-bent rows
        x = 30 + i * 72
        if 260 < x < 380:
            continue
        h = rnd.uniform(90, 140)
        b.append(f'<g transform="translate({x} 340) skewX(-14) translate({-x} -340)">{tree(x, 340, h, "#24503a", seed=i)}</g>')
    b.append(f'<ellipse cx="320" cy="344" rx="140" ry="50" fill="url(#glow)"/>')
    b.append(tree(320, 346, 210, PINE_L, star=False, seed=4))
    b.append(f'<path d="M0 352 Q160 336 320 348 T{W} 344 V{H} H0Z" fill="#163020"/>')
    return svg("".join(b), "One tall tree standing in a wind-bent field after a hurricane")


def scene_2019():
    b = [f'<defs><radialGradient id="glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{GOLD_L}" stop-opacity=".45"/><stop offset="1" stop-color="{GOLD_L}" stop-opacity="0"/></radialGradient></defs>',
         hall(3, 372), f'<ellipse cx="320" cy="300" rx="260" ry="200" fill="url(#glow)"/>']
    for x in range(-20, W + 40, 64):  # garland swags along the cornice
        b.append(f'<path d="M{x} 50 Q{x + 32} 78 {x + 64} 50" fill="none" stroke="{PINE}" stroke-width="9" stroke-linecap="round"/>'
                 f'<circle cx="{x + 32}" cy="70" r="4" fill="{RED}"/>')
    b.append(f'<ellipse cx="320" cy="384" rx="110" ry="12" fill="#000" opacity=".3"/>')
    b.append(tree(320, 376, 290, PINE_L, lights=70, star=True, seed=19))
    b.append(ribbon_base(320, 368, 70))
    for i, (x, c) in enumerate(((262, RED), (370, GOLD), (300, SNOW))):
        b.append(f'<rect x="{x}" y="{386 + (i % 2) * 6}" width="34" height="26" fill="{c}"/><rect x="{x + 15}" y="{386 + (i % 2) * 6}" width="4" height="26" fill="{RED_D if c != RED else GOLD_L}"/>')
    return svg("".join(b), "A decorated Carolina Sapphire lit inside the Capitol")


def scene_2020():
    b = [f'<rect width="{W}" height="{H}" fill="{SHADE}"/>']
    b.append(f'<rect x="64" y="60" width="200" height="230" fill="#13321f"/>')
    rnd = random.Random(20)
    for _ in range(14):
        b.append(f'<circle cx="{rnd.uniform(74, 254):.0f}" cy="{rnd.uniform(70, 280):.0f}" r="{rnd.uniform(.8, 1.6):.1f}" fill="{SNOW}" opacity=".6"/>')
    b.append(f'<rect x="64" y="60" width="200" height="230" fill="none" stroke="{SNOW}" stroke-width="10"/>'
             f'<rect x="161" y="60" width="6" height="230" fill="{SNOW}"/><rect x="64" y="172" width="200" height="6" fill="{SNOW}"/>')
    b.append(f'<rect x="0" y="352" width="{W}" height="{H - 352}" fill="#3a2a1c"/><rect x="0" y="352" width="{W}" height="5" fill="#6b4f33"/>')
    b.append(f'<ellipse cx="470" cy="362" rx="70" ry="9" fill="#000" opacity=".25"/>')
    b.append(tree(470, 352, 230, PINE_L, lights=36, star=True, seed=21))
    b.append(ribbon_base(470, 344, 56))
    for i in range(4):  # an empty row of chairs
        x = 92 + i * 62
        b.append(f'<g fill="{WOOD}"><rect x="{x}" y="330" width="36" height="7"/><rect x="{x + 30}" y="290" width="6" height="47"/>'
                 f'<rect x="{x}" y="337" width="5" height="34"/><rect x="{x + 31}" y="337" width="5" height="34"/></g>')
    for x in (60, 330):  # rope stanchions
        b.append(f'<rect x="{x}" y="318" width="6" height="56" fill="{GOLD}"/><circle cx="{x + 3}" cy="316" r="6" fill="{GOLD_L}"/>'
                 f'<rect x="{x - 10}" y="370" width="26" height="6" fill="{GOLD}"/>')
    b.append(f'<path d="M66 322 Q198 360 330 322" fill="none" stroke="{RED}" stroke-width="7"/>')
    return svg("".join(b), "A decorated tree in a state office beside an empty row of chairs")


def scene_2021():
    b = [f'<rect width="{W}" height="{H}" fill="{SHADE}"/>']
    for i, (x, label) in enumerate(((40, "GOVERNOR"), (240, "CABINET"), (440, "CABINET"))):
        b.append(f'<rect x="{x}" y="96" width="160" height="268" fill="#d6c39d"/>'
                 f'<rect x="{x + 22}" y="134" width="116" height="230" fill="{WOOD}"/>'
                 f'<rect x="{x + 79}" y="134" width="2" height="230" fill="#3a2414"/>'
                 f'<circle cx="{x + 70}" cy="252" r="4" fill="{GOLD_L}"/><circle cx="{x + 90}" cy="252" r="4" fill="{GOLD_L}"/>')
        b.append(plaque(x + 80, 104, label, 112))
    b.append(f'<rect x="0" y="364" width="{W}" height="{H - 364}" fill="#3a2a1c"/><rect x="0" y="364" width="{W}" height="5" fill="#6b4f33"/>')
    for x, seed in ((120, 31), (320, 32), (520, 33)):
        b.append(f'<ellipse cx="{x}" cy="372" rx="54" ry="8" fill="#000" opacity=".25"/>')
        b.append(tree(x, 362, 300, PINE_L, lights=34, star=True, seed=seed))
        b.append(ribbon_base(x, 354, 48))
    b.append(f'<g fill="{NIGHT}" opacity=".75"><rect x="604" y="58" width="3" height="302"/>')
    for k in range(9):
        b.append(f'<rect x="{596 if k % 2 == 0 else 600}" y="{58 + k * 37.75:.1f}" width="{11 if k % 2 == 0 else 7}" height="2"/>')
    b.append(f'</g><text x="598" y="48" text-anchor="middle" font-family="Georgia,serif" font-size="15" fill="{NIGHT}">8 ft</text>')
    return svg("".join(b), "Eight-foot Carolina Sapphires outside the governor's and Cabinet office doors")


def offices(labels, title, seed):
    n = len(labels)
    b = [hall(n, 350)]
    step = W / n
    for i, label in enumerate(labels):
        x = step * (i + .5)
        b.append(f'<ellipse cx="{x:.0f}" cy="358" rx="{step * .28:.0f}" ry="7" fill="#000" opacity=".3"/>')
        b.append(tree(x, 344, 230 if n == 3 else 200, PINE_L, lights=26, star=True, seed=seed + i))
        b.append(ribbon_base(x, 336, 44))
        b.append(plaque(x, 378, label, min(step - 16, max(80, len(label) * 7.4 + 22))))
    return svg("".join(b), title)


SCENES = {
    "2012": scene_2012,
    "2017": scene_2017,
    "2018": scene_2018,
    "2019": scene_2019,
    "2020": scene_2020,
    "2021": scene_2021,
    "2022": lambda: offices(["GOVERNOR", "ATTORNEY GENERAL", "CFO"],
                            "Three trees for the governor, attorney general and CFO", 40),
    "2024": lambda: offices(["GOVERNOR", "CFO", "SENATE PRESIDENT", "HOUSE SPEAKER"],
                            "Four trees for the governor, CFO, Senate president and House speaker", 50),
}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for year, fn in SCENES.items():
        with open(os.path.join(OUT, f"{year}.svg"), "w", encoding="utf-8") as f:
            f.write(fn())
    print("wrote", len(SCENES), "scenes to", os.path.abspath(OUT))
