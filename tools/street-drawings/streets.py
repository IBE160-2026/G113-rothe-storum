"""Writes the 8 street line drawings (issue #106) to public/assets/streets/,
or to the directory given as argv[1].

Plain line art: strokes in currentColor, fills only none/currentColor, no text,
no people, no landmarks. Ground line at G; the sky above is left empty.
"""
import sys
from pathlib import Path

THEME = "<style>:root{color:#0a1826}@media (prefers-color-scheme:dark){:root{color:#f4efe1}}</style>"
G = 250  # ground / pavement line


def f(n):
    return f"{n:g}"


def box(x, y, w, h):
    return f"M{f(x)} {f(y)}h{f(w)}v{f(h)}h{f(-w)}Z"


def line(*pts):
    head, *rest = pts
    return f"M{f(head[0])} {f(head[1])}" + "".join(f"L{f(a)} {f(b)}" for a, b in rest)


def p(d, w=1.5, extra=""):
    return f'<path d="{d}" stroke-width="{w}"{extra}/>'


def window(x, y, w, h, bars=True, sill=True):
    d = box(x, y, w, h)
    if bars:
        d += f"M{f(x + w / 2)} {f(y)}v{f(h)}M{f(x)} {f(y + h / 2)}h{f(w)}"
    out = [p(d, 1)]
    if sill:
        out.append(p(f"M{f(x - 2)} {f(y + h + 1.5)}h{f(w + 4)}", 1.2))
    return out


def grid(x0, y0, cols, rows, w, h, dx, dy, **kw):
    out = []
    for r in range(rows):
        for c in range(cols):
            out += window(x0 + c * dx, y0 + r * dy, w, h, **kw)
    return out


def door(x, w, h, arch=False):
    if arch:
        r = w / 2
        d = f"M{f(x)} {G}v{f(-(h - r))}a{f(r)} {f(r)} 0 0 1 {f(w)} 0v{f(h - r)}"
    else:
        d = f"M{f(x)} {G}v{f(-h)}h{f(w)}v{f(h)}"
    return [p(d, 1.3), p(f"M{f(x + w - 4)} {f(G - h / 2)}h0.1", 2.2)]


def bike(x, y=G + 12, r=8):
    """A parked bicycle; y is the wheel centre line."""
    a, b = x, x + 2.6 * r
    d = (
        f"M{f(a)} {f(y)}L{f(a + r)} {f(y - r)}L{f(b - r * .6)} {f(y - r)}L{f(b)} {f(y)}"
        f"M{f(a + r)} {f(y - r)}L{f(a + 1.3 * r)} {f(y)}L{f(b - r * .6)} {f(y - r)}"
        f"M{f(a + r * .8)} {f(y - r - 3)}h5M{f(b - r * .6)} {f(y - r)}l-1 -4h4"
    )
    return [
        f'<circle cx="{f(a)}" cy="{f(y)}" r="{f(r)}" stroke-width="1.2"/>',
        f'<circle cx="{f(b)}" cy="{f(y)}" r="{f(r)}" stroke-width="1.2"/>',
        p(d, 1.2),
    ]


def ground(cobbles=True, kerb=G + 22):
    out = [p(f"M0 {G}H375", 1.6), p(f"M0 {kerb}H375", 1.2)]
    if cobbles:
        d = ""
        for row, yy in enumerate(range(kerb + 10, kerb + 46, 10)):
            off = 6 if row % 2 else 0
            for xx in range(off, 375, 16):
                d += f"M{xx} {yy}h9"
        out.append(p(d, 0.7))
    return out


def lamp(x, top=G - 110):
    return [
        p(f"M{f(x)} {G}V{f(top)}M{f(x - 5)} {G}h10", 1.4),
        p(f"M{f(x - 7)} {f(top)}h14l-3 -10h-8Z", 1.2),
        p(f"M{f(x)} {f(top - 10)}v-4", 1.2),
    ]


def svg(parts):
    body = "\n".join(parts)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 375 520" width="375" height="520">'
        f"{THEME}\n"
        '<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">\n'
        f"{body}\n</g>\n</svg>\n"
    )


# --- Copenhagen: gabled town houses on a cobbled street, parked bikes ------------
def copenhagen():
    out = []
    houses = [(0, 70, 120, "step"), (70, 62, 140, "point"), (132, 76, 110, "step"),
              (208, 58, 150, "point"), (266, 66, 124, "step"), (332, 60, 136, "point")]
    for x, w, h, kind in houses:
        top = G - h
        out.append(p(f"M{f(x)} {G}V{f(top)}M{f(x + w)} {f(top)}V{G}", 1.5))
        if kind == "point":
            out.append(p(line((x, top), (x + w / 2, top - 34), (x + w, top)), 1.5))
            out += window(x + w / 2 - 6, top - 20, 12, 12, sill=False)
        else:
            s = w / 6
            pts = [(x, top), (x, top - 10), (x + s, top - 10), (x + s, top - 20),
                   (x + 2 * s, top - 20), (x + 2 * s, top - 30), (x + 4 * s, top - 30),
                   (x + 4 * s, top - 20), (x + 5 * s, top - 20), (x + 5 * s, top - 10),
                   (x + w, top - 10), (x + w, top)]
            out.append(p(line(*pts), 1.5))
            out.append(p(f"M{f(x + w / 2)} {f(top - 30)}v-6", 1.2))
        out.append(p(f"M{f(x)} {f(top)}h{f(w)}", 1))
        rows = int((h - 44) // 30)
        out += grid(x + 10, top + 12, 3, rows, 11, 16, (w - 31) / 2, 30)
        out += door(x + w / 2 - 8, 16, 30)
    out += bike(30) + bike(150) + bike(185) + bike(300)
    out.append(p(f"M20 {G + 21}h50M140 {G + 21}h80M290 {G + 21}h40", 1))  # stand rails
    out += ground()
    return out


# --- Paris: mansard roofs, wrought balconies and a cafe awning --------------------
def paris():
    out = []
    for x, w in ((0, 180), (186, 189)):
        top = G - 170
        out.append(p(f"M{f(x)} {G}V{f(top)}H{f(x + w)}V{G}", 1.5))
        out.append(p(line((x, top), (x + 10, top - 28), (x + w - 10, top - 28), (x + w, top)), 1.5))
        out.append(p(f"M{f(x + 30)} {f(top - 28)}v-12h10v12M{f(x + w - 50)} {f(top - 28)}v-14h10v14", 1.2))
        for i in range(4):
            dx = x + 22 + i * (w - 44) / 3 - 7
            out.append(p(f"M{f(dx)} {f(top - 4)}v-14l7 -6l7 6v14", 1))
        for row, yy in enumerate((top + 14, top + 60)):
            out += grid(x + 16, yy, 4, 1, 18, 28, (w - 50) / 3, 0, sill=False)
            # balcony railing
            d = f"M{f(x + 8)} {f(yy + 30)}h{f(w - 16)}M{f(x + 8)} {f(yy + 40)}h{f(w - 16)}"
            for k in range(int((w - 16) // 6) + 1):
                d += f"M{f(x + 8 + k * 6)} {f(yy + 30)}v10"
            out.append(p(d, 0.8))
        out.append(p(f"M{f(x)} {f(top + 104)}h{f(w)}", 1.1))
    # cafe awning with scallops on the left house
    out.append(p(f"M6 {G - 58}H174L182 {G - 42}H-2", 1.4))
    sc = "".join(f"Q{f(-2 + 8 * k + 4)} {G - 35} {f(-2 + 8 * (k + 1))} {G - 42}" for k in range(23))
    out.append(p(f"M-2 {G - 42}{sc}", 1.1))
    d = "".join(f"M{f(14 + 24 * k)} {G - 58}l-3 16" for k in range(7))
    out.append(p(d, 0.7))
    out.append(p(f"M14 {G}v-14h38v14M60 {G}v-14h38v14M106 {G}v-14h38v14", 0.9))  # window bays
    for cx in (40, 120):
        out.append(f'<ellipse cx="{cx}" cy="{G + 8}" rx="11" ry="2.5" stroke-width="1.2"/>')
        out.append(p(f"M{cx} {G + 10}v12M{cx - 6} {G + 22}h12", 1.2))
        out.append(p(f"M{cx - 22} {G + 22}v-18h4M{cx + 22} {G + 22}v-18h-4M{cx - 22} {G + 12}h6M{cx + 22} {G + 12}h-6", 1.1))
    out += door(250, 22, 46, arch=True)
    out += lamp(345)
    out += ground(kerb=G + 28)
    return out


# --- London: brick terrace with sash windows, area railings and steps --------------
def london():
    out = []
    for i in range(4):
        x, w = i * 94, 94
        top = G - 176
        out.append(p(f"M{f(x)} {G}V{f(top)}H{f(x + w)}V{G}", 1.5))
        out.append(p(f"M{f(x)} {f(top + 8)}h{f(w)}", 1))  # parapet
        out.append(p(f"M{f(x + w - 26)} {f(top)}v-16h18v16M{f(x + w - 22)} {f(top - 16)}v-6h4v6M{f(x + w - 14)} {f(top - 16)}v-6h4v6", 1.2))
        out += grid(x + 16, top + 22, 2, 3, 20, 30, 42, 42, sill=True)
        # front door with fanlight and steps
        dx = x + 34
        out.append(p(f"M{f(dx)} {G - 8}v-38a13 13 0 0 1 26 0v38", 1.3))
        out.append(p(f"M{f(dx)} {G - 46}h26", 0.9))
        out.append(p(f"M{f(dx - 6)} {G - 8}h38v4h4v4", 1.1))
        # brick courses
        d = "".join(f"M{f(x + 4)} {f(top + 26 + 14 * k)}h8" for k in range(0, 10, 3))
        out.append(p(d, 0.6))
    # area railings along the pavement
    d = f"M0 {G + 4}H375M0 {G + 30}H375"
    for k in range(0, 376, 7):
        d += f"M{k} {G + 30}V{G - 2}"
    out.append(p(d, 0.9))
    out.append(p("".join(f"M{k} {G - 2}l-2 -4l2 -3l2 3l-2 4" for k in range(0, 376, 21)), 0.8))
    # a wheelie bin and a plane-tree trunk
    out.append(p(f"M300 {G + 62}v-24h22v24ZM298 {G + 38}h26", 1.1))
    out += ground(cobbles=False, kerb=G + 64)
    return out


# --- Rome: narrow lane of shuttered houses, washing line, plants, a scooter --------
def rome():
    out = []
    left = [(0, 150, G - 190), (150, 40, G - 160)]
    for x, w, top in left:
        out.append(p(f"M{f(x)} {G}V{f(top)}H{f(x + w)}V{G}", 1.5))
        out.append(p(f"M{f(x - 2)} {f(top)}h{f(w + 4)}l-3 -8h{f(-w + 2)}Z", 1.1))  # tiled eave
    out.append(p(f"M200 {G}V{G - 200}H375", 1.5))
    out.append(p(f"M198 {G - 200}h179l-3 -8H201Z", 1.1))
    for x, y in [(24, G - 168), (92, G - 168), (24, G - 106), (92, G - 106), (236, G - 176),
                 (306, G - 176), (236, G - 112), (306, G - 112)]:
        out += window(x, y, 18, 30, bars=False)
        # open shutters with slats
        for sx in (x - 13, x + 19):
            d = box(sx, y, 12, 30) + "".join(f"M{f(sx + 2)} {f(y + 4 + 4 * k)}h8" for k in range(6))
            out.append(p(d, 0.8))
    # flower boxes
    for x, y in [(22, G - 136), (234, G - 144)]:
        out.append(p(box(x, y, 22, 6), 1))
        out.append(p("".join(f"M{f(x + 3 + 5 * k)} {f(y)}q-2 -6 2 -9" for k in range(4)), 0.8))
    # washing line across the lane
    out.append(p(f"M150 {G - 120}Q178 {G - 106} 200 {G - 120}", 1))
    out.append(p(f"M160 {G - 116}v14h10v-12M180 {G - 112}v10l4 6 4 -6v-11", 1))
    out += door(52, 26, 48, arch=True) + door(262, 24, 46)
    # plant pots by the door
    for x in (36, 90, 296):
        out.append(p(f"M{f(x)} {G}l-3 -14h14l-3 14Z", 1))
        out.append(p(f"M{f(x + 4)} {G - 14}q-6 -12 -2 -20M{f(x + 4)} {G - 14}q6 -10 4 -18", 0.9))
    # a scooter parked at the kerb
    out.append(f'<circle cx="214" cy="{G + 14}" r="8" stroke-width="1.2"/>')
    out.append(f'<circle cx="256" cy="{G + 14}" r="8" stroke-width="1.2"/>')
    out.append(p(f"M214 {G + 14}l8 -22h-6M222 {G - 8}l6 14h22q8 0 8 8M232 {G + 2}h18", 1.2))
    out += ground()
    return out


# --- Istanbul: wooden houses with bay windows stepping up a sloping street -------
def istanbul():
    out = []

    def gy(x):  # the street climbs from left to right
        return G + 12 - x * 0.1

    xs = [(0, 92), (92, 92), (184, 96), (280, 95)]
    for i, (x, w) in enumerate(xs):
        base_l, base_r = gy(x), gy(x + w)
        top = min(base_l, base_r) - 170
        out.append(p(f"M{f(x)} {f(base_l)}V{f(top)}M{f(x + w)} {f(top)}V{f(base_r)}", 1.5))
        out.append(p(line((x - 6, top), (x + w / 2, top - 22), (x + w + 6, top)), 1.5))
        out.append(p(f"M{f(x)} {f(top)}h{f(w)}", 1))
        # projecting bay (cumba) on the upper floor
        bx, by, bw, bh = x + 14, top + 22, w - 28, 66
        out.append(p(f"M{f(bx - 6)} {f(by)}h{f(bw + 12)}v{f(bh)}h{f(-bw - 12)}Z", 1.3))
        out.append(p(f"M{f(bx - 6)} {f(by + bh)}l6 12h{f(bw)}l6 -12", 1.1))  # corbels
        out += grid(bx, by + 10, 3, 1, (bw - 12) / 3, 30, bw / 3 + 2, 0, sill=False)
        # clapboard lines on the lower floor
        d = "".join(f"M{f(x + 2)} {f(top + 112 + 9 * k)}h{f(w - 4)}" for k in range(int((min(base_l, base_r) - top - 116) // 9)))
        out.append(p(d, 0.6))
        out += window(x + 12, top + 116, 16, 22, sill=True)
        dx = x + w - 34
        out.append(p(f"M{f(dx)} {f(gy(dx))}v-42h20v{f(42 + gy(dx + 20) - gy(dx))}", 1.3))
    # the sloping pavement, kerb and steps of the stepped lane
    out.append(p(line((0, gy(0)), (375, gy(375))), 1.6))
    out.append(p(line((0, gy(0) + 22), (375, gy(375) + 22)), 1.2))
    d = "".join(f"M{k} {f(gy(k) + 34)}h10" for k in range(0, 375, 18))
    d += "".join(f"M{k + 8} {f(gy(k + 8) + 44)}h10" for k in range(0, 360, 18))
    out.append(p(d, 0.7))
    # a street cat sleeping on a step (no people)
    out.append(p(f"M150 {f(gy(150) - 1)}q2 -10 14 -10q10 0 12 8l4 -5v8q-2 6 -12 7z", 1))
    return out


# --- New York: brownstones with stoops and fire escapes, a hydrant and a tree ------
def new_york():
    out = []
    for i in range(3):
        x, w = i * 125, 125
        top = G - 196
        out.append(p(f"M{f(x)} {G}V{f(top)}H{f(x + w)}V{G}", 1.5))
        out.append(p(f"M{f(x - 2)} {f(top)}h{f(w + 4)}v8h{f(-w - 4)}Z", 1.2))  # cornice
        out.append(p("".join(f"M{f(x + 6 + 10 * k)} {f(top + 8)}v4" for k in range(12)), 0.8))
        out += grid(x + 14, top + 26, 3, 3, 18, 30, 36, 46, sill=True)
        # fire escape: platforms, rails and a zigzag ladder
        fx, fw = x + 8, 74
        for k in range(3):
            y = top + 62 + 46 * k
            d = f"M{f(fx)} {f(y)}h{f(fw)}M{f(fx)} {f(y - 12)}h{f(fw)}"
            d += "".join(f"M{f(fx + 6 * j)} {f(y)}v-12" for j in range(13))
            out.append(p(d, 0.8))
            if k < 2:
                out.append(p(f"M{f(fx + 10)} {f(y)}L{f(fx + fw - 12)} {f(y + 46 - 12)}", 1))
        # stoop: stairs up to the parlour door, with a railing
        sx = x + 66
        d = f"M{f(sx)} {G}"
        for k in range(6):
            d += f"v-6h{6}"
        out.append(p(d + f"h22v{36}", 1.2))
        out.append(p(f"M{f(sx - 2)} {G - 4}L{f(sx + 34)} {G - 44}v-12", 1))
        out.append(p(f"M{f(sx + 38)} {G - 36}v-40a12 12 0 0 1 24 0v40", 1.3))
        out += window(x + 14, G - 34, 26, 20, sill=False)  # garden level
    # hydrant and street tree in a pit
    out.append(p(f"M60 {G + 30}v-20a8 8 0 0 1 16 0v20ZM56 {G + 30}h24M56 {G + 18}h4M76 {G + 18}h4M68 {G + 2}v-4", 1.2))
    out.append(p(f"M300 {G + 30}V{G - 80}M300 {G - 40}l-18 -26M300 {G - 56}l16 -24M300 {G - 70}l-8 -20", 1.3))
    out.append(p(f"M288 {G + 30}h24", 1))
    out += ground(cobbles=False, kerb=G + 30)
    return out


# --- Tokyo: a residential lane with overhead wires and a vending machine --------
def tokyo():
    out = []
    houses = [(0, 110, G - 150), (110, 96, G - 130), (206, 104, G - 160), (310, 65, G - 140)]
    for x, w, top in houses:
        out.append(p(f"M{f(x)} {G}V{f(top)}H{f(x + w)}V{G}", 1.5))
        out.append(p(f"M{f(x - 6)} {f(top)}l10 -18h{f(w - 8)}l10 18", 1.4))  # tiled roof
        out.append(p("".join(f"M{f(x + 6 + 9 * k)} {f(top - 2)}l3 -13" for k in range(int(w // 9))), 0.6))
        out.append(p(f"M{f(x - 4)} {f(top + 66)}h{f(w + 8)}l-6 -10h{f(-w + 4)}Z", 1.1))  # first-floor eave
        out += grid(x + 12, top + 14, 2, 1, 26, 22, w / 2 - 4, 0, sill=False)
        # sliding entrance door with vertical slats
        dx = x + w - 38
        d = box(dx, G - 46, 28, 46) + "".join(f"M{f(dx + 4 * k)} {G - 46}v46" for k in range(1, 7))
        out.append(p(d, 0.8))
        # balcony rail with a futon pole
        out.append(p(f"M{f(x + 8)} {f(top + 44)}h{f(w - 50)}M{f(x + 8)} {f(top + 54)}h{f(w - 50)}" +
                     "".join(f"M{f(x + 8 + 8 * k)} {f(top + 44)}v10" for k in range(int((w - 50) // 8) + 1)), 0.8))
    # utility poles and sagging wires
    for px in (60, 300):
        out.append(p(f"M{px} {G + 4}V{G - 210}M{px - 14} {G - 198}h28M{px - 10} {G - 186}h20", 1.5))
        out.append(p(f"M{px - 8} {G - 198}v-5M{px + 8} {G - 198}v-5M{px} {G - 150}h6v-14h-6", 1))
    out.append(p(f"M-10 {G - 188}Q30 {G - 170} 46 {G - 198}Q180 {G - 160} 314 {G - 198}Q350 {G - 174} 385 {G - 186}", 1))
    out.append(p(f"M-10 {G - 176}Q30 {G - 158} 50 {G - 186}Q180 {G - 148} 310 {G - 186}Q350 {G - 162} 385 {G - 174}", 1))
    out.append(p(f"M0 {G - 160}Q100 {G - 130} 225 {G - 165}Q300 {G - 145} 375 {G - 156}", 0.8))
    # vending machine with buttons and a coin slot
    vx = 116
    out.append(p(box(vx, G - 80, 44, 80), 1.4))
    d = "".join(box(vx + 6 + 9 * c, G - 72 + 16 * r, 6, 10) for r in range(2) for c in range(4))
    out.append(p(d, 0.8))
    out.append(p(box(vx + 6, G - 30, 32, 10) + f"M{vx + 36} {G - 44}v6", 1))
    out.append(p("".join(f"M{vx + 8 + 9 * c} {G - 58 + 16 * r}h2" for r in range(2) for c in range(4)), 1.4))
    # potted plants and a bicycle
    for x in (98, 200):
        out.append(p(f"M{f(x)} {G}l-2 -12h14l-2 12Z", 1))
        out.append(p(f"M{f(x + 5)} {G - 12}q-8 -10 -4 -22M{f(x + 5)} {G - 12}q8 -8 6 -18", 0.9))
    out += bike(250)
    # lane without kerbs: painted edge line
    out.append(p(f"M0 {G}H375", 1.6))
    out.append(p(f"M0 {G + 30}H375", 1, ' stroke-dasharray="14 10"'))
    return out


# --- Sydney: terrace houses with iron-lace verandas -------------------------------
def sydney():
    out = []
    for i in range(3):
        x, w = i * 125, 125
        top = G - 190
        out.append(p(f"M{f(x)} {G}V{f(top)}H{f(x + w)}V{G}", 1.5))
        out.append(p(f"M{f(x)} {f(top)}l8 -16h{f(w - 16)}l8 16M{f(x + w / 2)} {f(top - 16)}l-6 -10h12z", 1.3))  # parapet
        # upper veranda with corrugated roof, lace frieze and balustrade
        vy = top + 30
        out.append(p(f"M{f(x)} {f(vy)}h{f(w)}", 1.3))
        out.append(p("".join(f"M{f(x + 4 + 6 * k)} {f(vy)}v5" for k in range(int((w - 8) // 6) + 1)), 0.6))
        lace = "".join(f"M{f(x + 10 * k)} {f(vy + 10)}q5 -8 10 0" for k in range(int(w // 10)))
        out.append(p(f"M{f(x)} {f(vy + 10)}h{f(w)}" + lace, 0.8))
        out += grid(x + 24, vy + 18, 2, 1, 22, 34, 56, 0, sill=False)
        by = vy + 60
        bal = f"M{f(x)} {f(by)}h{f(w)}M{f(x)} {f(by + 16)}h{f(w)}"
        bal += "".join(f"M{f(x + 4 + 5 * k)} {f(by)}v16" for k in range(int((w - 8) // 5) + 1))
        out.append(p(bal, 0.7))
        # cast-iron posts and the ground-floor veranda
        out.append(p(f"M{f(x + 4)} {f(vy)}V{G}M{f(x + w - 4)} {f(vy)}V{G}", 1.2))
        lace2 = "".join(f"M{f(x + 10 * k)} {f(by + 26)}q5 -8 10 0" for k in range(int(w // 10)))
        out.append(p(f"M{f(x)} {f(by + 26)}h{f(w)}" + lace2, 0.8))
        out += window(x + 20, by + 40, 30, 38, sill=False)
        out.append(p(f"M{f(x + 72)} {G}v-50h24v50M{f(x + 72)} {G - 62}h24v8h-24z", 1.3))
        # low front fence
        out.append(p(f"M{f(x)} {G + 4}h{f(w)}" + "".join(f"M{f(x + 6 + 8 * k)} {G + 18}v-18" for k in range(int(w // 8))), 0.9))
    # a street tree
    out.append(p(f"M340 {G + 46}V{G - 30}M340 {G}l-14 -20M340 {G - 14}l12 -18", 1.3))
    out += ground(cobbles=False, kerb=G + 46)
    return out


CITIES = {
    "copenhagen": copenhagen, "paris": paris, "london": london, "rome": rome,
    "istanbul": istanbul, "new-york": new_york, "tokyo": tokyo, "sydney": sydney,
}

if __name__ == "__main__":
    default = Path(__file__).resolve().parent / "../../public/assets/streets"
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    out.mkdir(parents=True, exist_ok=True)
    for name, fn in CITIES.items():
        (out / f"{name}.svg").write_text(svg(fn()))
        print(name)
