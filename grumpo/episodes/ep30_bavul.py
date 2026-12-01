"""Grumpo & Nibbo — Episode 30: the bag limit is 23 kg… Grumpo's bag is 31 (airport check-in, 60 fps).

Front view of an airport check-in: a conveyor belt with a weighing plate runs left into a housing with a rubber-flap
hole; a big LED weight display (red / green lamp) stands on the desk; a tag printer on the desk; a big terminal window
behind (planes taxi past). Nibbo waits in line with a tiny suitcase.
  - Grumpo drops his bulging suitcase: 31.0, red, BZZT.
  - He pulls clothes out and PUTS THEM ALL ON: green sweater (29.0), striped sweater (27.4), puffer jacket (25.6),
    beanie (25.4…). He swells into a puffy ball, only his face peeks out.
  - A plane passes; Nibbo waves at it. Grumpo flicks Nibbo's bag open and sneaks a dumbbell (23.8, still red)
    and a cast-iron pan (23.0, GREEN) into it. The pan's landing slams Nibbo's lid shut. Bag rides into the hole.
  - Victory hops… the third hop lands him ON the scale: 23.0 again, green ding. The printer fires a luggage tag
    onto his forehead and the belt carries puffy Grumpo, squeezed, into the flaps.
  - Nibbo can barely lift his (now heavy) bag, heaves it onto the scale, it rides in… CLONK! BONG!
    Grumpo pushes out through the flaps, dizzy, his own pan on his head — and is yanked back in. Nibbo waves.
Structure: E escalating single joke (every trick to lose weight makes things weirder, the weight comes back to him).
Ending: unexpected twist (Grumpo himself gets checked in as luggage; his own pan returns to him).
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 19.6
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FLOOR = 1720            # ball bottoms
BACKF = 1640            # back wall meets floor
BELT_TOP = 1560
BELT_X0, BELT_X1 = -400, 600
SCALE_X0, SCALE_X1 = 325, 565
SCX = 445
HOLE = (60, 1300, 232, 1560)
DESK_X0, DESK_X1, DESK_TOP = 610, 1090, 1438
PANEL = (520, 1250, 820, 1362)
LAMP = (488, 1306)
PRINTER = (652, 1408)
GBAG_W, GBAG_H = 250, 178
NBAG_W, NBAG_H = 140, 116
NBAG_X = 856
NBAG_B = 1806          # Nibbo's bag stands in front (closer to camera)
GX = 700                # Grumpo's standing spot
NX = 990                # Nibbo's spot in line

# ---------------------------------------------------------------- timeline
T_DROP = 0.22
T_RED = 0.62
T_IDEA1 = 2.0
T_UNZIP, T_LID = 2.2, 2.4
ITEMS = [  # (launch, don, kind, weight after)
    (2.50, 2.86, "green", 29.0),
    (3.20, 3.56, "stripe", 27.4),
    (3.90, 4.26, "puffer", 25.6),
    (4.66, 4.98, "beanie", 25.4),
]
T_LAUGH = 4.45
T_PLANE0, T_PLANE1 = 5.6, 8.5
T_NSEE = 5.95
T_IDEA2 = 6.35
T_FLICK = 6.62
T_DB0, T_DB_LIFT, T_DB_LAND = 6.70, 7.02, 7.36
T_PAN0, T_PAN_LIFT, T_PAN_LAND = 7.50, 7.78, 8.08
T_GLID = 7.92
T_GREEN = 8.20
T_NBACK = 8.45
B1 = (8.62, 10.12)
T_HOP = [(9.00, 9.42, 55), (9.52, 10.00, 110), (10.12, 10.68, 150)]
T_ONSCALE = 10.68
T_GREEN2 = 11.04
T_PRINT, T_TAG = 11.12, 11.48
B2 = (11.62, 13.85)
T_NWAVE = 12.9
T_NGO = 13.75
T_NSTRAIN0, T_NSTRAIN1 = 13.95, 14.45
T_NHOP0, T_NHOP1 = 14.45, 15.0
T_NBAG_LAND = 15.12
T_GREEN3 = 15.42
B3 = (15.62, 17.05)
T_CLONK, T_BONG = 16.92, 17.12
T_POP0, T_POP1 = 17.55, 18.42
B4 = (18.30, 18.75)
BELTS = [B1, B2, B3, B4]
BV = 345.0

EV = []


def sfx(t, name, gain=1.0, pitch=1.0):
    EV.append({"t": round(t, 3), "name": name, "gain": gain, "pitch": pitch})


def cl(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def seg(t, a, b):
    return cl((t - a) / (b - a)) if b > a else float(t >= a)


def eio(p):
    return p * p * (3 - 2 * p)


def eout(p):
    return 1 - (1 - p) ** 3


def ein(p):
    return p ** 2.2


def eback(p, s=1.7):
    p -= 1
    return p * p * ((s + 1) * p + s) + 1


EASE = {"lin": lambda p: p, "io": eio, "out": eout, "in": ein, "back": eback}


def track(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for k0, k1 in zip(keys, keys[1:]):
        if t <= k1[0]:
            p = seg(t, k0[0], k1[0])
            e = EASE[k1[2]](p)
            v = [lerp(x, y, e) for x, y in zip(k0[1], k1[1])]
            v[1] += k1[3] * math.sin(math.pi * p)
            return tuple(v)
    return keys[-1][1]


def rnd(i, k=0):
    v = math.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return v - math.floor(v)


def kf(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


# ---------------------------------------------------------------- belt motion
def belt_v(t):
    for a, b in BELTS:
        if a <= t < b:
            return BV * min(1, (t - a) / 0.15, (b - t) / 0.15)
    return 0.0


_DT = 1 / 600
_BP = [0.0]
for _i in range(int((DUR + 1) / _DT)):
    _BP.append(_BP[-1] + belt_v(_i * _DT) * _DT)


def bpos(t):
    return _BP[int(cl(t, 0, DUR + 0.9) / _DT)]


def on_belt_x(t, x0, t0):
    return x0 - (bpos(t) - bpos(t0)) if t >= t0 else x0


# ---------------------------------------------------------------- small helpers
def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round"/>'


def hand(x, y, fill, stroke, r=15, sw=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.1f}"/>'


def rrp(x0, y0, x1, y1, r):
    return (f"M{x0+r} {y0} H{x1-r} A{r} {r} 0 0 1 {x1} {y0+r} V{y1-r} A{r} {r} 0 0 1 {x1-r} {y1} "
            f"H{x0+r} A{r} {r} 0 0 1 {x0} {y1-r} V{y0+r} A{r} {r} 0 0 1 {x0+r} {y0}Z")


def sym(x, y, ch, p, color, sc=1.0):
    s = symbol(0, 0, ch, p, color)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f})">{s}</g>' if s else ""


def dizzy_stars(x, y, r, t, op):
    if op <= 0:
        return ""
    o = []
    for k in range(3):
        a = t * 5 + k * 2.094
        xx = x + r * 0.9 * math.cos(a)
        yy = y - r * 1.15 + r * 0.25 * math.sin(a)
        sc = r / 120
        o.append(f'<g transform="translate({xx:.1f} {yy:.1f}) scale({sc:.3f})" opacity="{op:.2f}">'
                 '<polygon points="0,-26 7,-8 26,-8 11,4 16,22 0,11 -16,22 -11,4 -26,-8 -7,-8" fill="#fff27a" stroke="#e8a400" stroke-width="5" stroke-linejoin="round"/></g>')
    return "".join(o)


def sweat(x, y, t, op, ph=0.0):
    if op <= 0:
        return ""
    q = (t * 1.6 + ph) % 1
    return (f'<g transform="translate({x:.1f} {y + 34*q:.1f})" opacity="{op*(1-q*0.6):.2f}">'
            '<path d="M0 -26 Q 16 0 0 12 Q -16 0 0 -26Z" fill="#8fd8ff" stroke="#2a6a9a" stroke-width="4"/>'
            '<ellipse cx="-4" cy="0" rx="3" ry="5" fill="#fff"/></g>')


def dust(x, y, t, t0, sc=1.0, d=0.55):
    if not (t0 <= t < t0 + d):
        return ""
    q = seg(t, t0, t0 + d)
    o = []
    for k in range(6):
        a = math.radians(-170 + k * 32)
        r = (24 + 80 * eout(q)) * sc
        o.append(f'<circle cx="{x + r*math.cos(a):.1f}" cy="{y + r*math.sin(a)*0.5:.1f}" r="{(14+10*q)*sc:.1f}" fill="#eef0f4" stroke="#b9bfcc" stroke-width="{3*sc:.1f}" opacity="{0.9*(1-q):.2f}"/>')
    return "".join(o)


def impact_at(x, y, t, t0, d=0.25, sc=1.0, color="#fff6a8"):
    if not (t0 <= t < t0 + d):
        return ""
    p = seg(t, t0, t0 + d)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})">{impact(0, 0, p, color)}</g>'


def hearts(x, y, t, t0, t1):
    if not (t0 <= t < t1):
        return ""
    o = []
    for k in range(3):
        q = ((t - t0) * 1.3 + k / 3) % 1
        xx = x + 30 * math.sin(q * 6 + k * 2)
        yy = y - 110 * q
        sc = 0.5 + 0.5 * q
        o.append(f'<g transform="translate({xx:.1f} {yy:.1f}) scale({sc:.2f})" opacity="{1-q:.2f}">'
                 '<path d="M0 12 C -30 -8 -18 -30 0 -16 C 18 -30 30 -8 0 12Z" fill="#ff6f9a" stroke="#8a1a3a" stroke-width="4"/></g>')
    return "".join(o)


def jolt(t, events, amp=0.12, k=9.0, w=24.0):
    v = 0.0
    for t0 in events:
        if t0 <= t < t0 + 0.6:
            d = t - t0
            v += amp * math.exp(-k * d) * math.sin(w * d)
    return v


# ---------------------------------------------------------------- props
def dumbbell(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<rect x="-44" y="-7" width="88" height="14" rx="5" fill="#9aa3b0" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-62" y="-28" width="24" height="56" rx="7" fill="#3a3e4e" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="38" y="-28" width="24" height="56" rx="7" fill="#3a3e4e" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-74" y="-20" width="14" height="40" rx="5" fill="#3a3e4e" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="60" y="-20" width="14" height="40" rx="5" fill="#3a3e4e" stroke="{OL}" stroke-width="5"/>'
            '<path d="M-56 -20 v30 M44 -20 v30" stroke="#6d7484" stroke-width="5" stroke-linecap="round"/></g>')


def pan(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<rect x="40" y="-9" width="78" height="18" rx="9" fill="#2a2a30" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="108" cy="0" r="4" fill="#6d7484"/>'
            f'<ellipse cx="0" cy="0" rx="56" ry="56" fill="#2f3038" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="0" rx="42" ry="42" fill="#3d3f4a"/>'
            '<path d="M-30 -24 q14 -14 34 -12" stroke="#7d8294" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def folded(x, y, kind, rot=0, s=1.0):
    col = {"green": ("#4fb85e", "#2f8a3c"), "stripe": ("#e8473a", "#ffffff"), "puffer": ("#ff9a2a", "#d0700e"),
           "beanie": ("#3d8fe0", "#2a66b0")}[kind]
    if kind == "beanie":
        return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
                f'<path d="M-50 10 Q -50 -52 0 -52 Q 50 -52 50 10Z" fill="{col[0]}" stroke="{OL}" stroke-width="6"/>'
                f'<rect x="-56" y="4" width="112" height="24" rx="10" fill="{col[1]}" stroke="{OL}" stroke-width="6"/>'
                f'<circle cx="0" cy="-58" r="18" fill="#ffffff" stroke="{OL}" stroke-width="5"/></g>')
    stripes = ""
    if kind == "stripe":
        stripes = '<path d="M-60 -10 H60 M-60 14 H60" stroke="#ffffff" stroke-width="10"/>'
    elif kind == "green":
        stripes = "".join(f'<path d="M{xx} -26 V30" stroke="{col[1]}" stroke-width="4" opacity="0.6"/>' for xx in range(-48, 56, 16))
    else:
        stripes = '<path d="M-62 -6 Q 0 6 62 -6 M-62 16 Q 0 28 62 16" stroke="#d0700e" stroke-width="5" fill="none"/>'
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<rect x="-66" y="-34" width="132" height="70" rx="16" fill="{col[0]}" stroke="{OL}" stroke-width="6"/>'
            f'{stripes}<rect x="-66" y="-34" width="132" height="70" rx="16" fill="none" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-40 -34 q40 22 80 0" fill="none" stroke="{OL}" stroke-width="5"/></g>')


def tag(x, y, rot=0, s=1.0):
    bars = "".join(f'<rect x="{-26 + k*6}" y="-4" width="{2 + (k*7) % 3}" height="20" fill="#221c2e"/>' for k in range(9))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<rect x="-48" y="-24" width="96" height="48" rx="6" fill="#fffbe8" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-48" y="-24" width="96" height="14" fill="#3d8fe0"/>'
            f'<path d="M-40 -17 l10 0 l6 -5 l3 0 l-3 5 l12 0" stroke="#ffffff" stroke-width="3" fill="none"/>'
            f'{bars}<rect x="-48" y="-24" width="96" height="48" rx="6" fill="none" stroke="{OL}" stroke-width="5"/></g>')


def suitcase(x, bottom, w, h, body, dark, lid=0.0, contents=(), rot=0, squash=1.0, kind="big"):
    """front-view suitcase; lid 0 closed .. 1 open (lid shown standing up behind)."""
    o = [f'<g transform="translate({x:.1f} {bottom:.1f}) rotate({rot:.1f}) scale({1/squash**0.5:.3f} {squash:.3f})">']
    top = -h
    if lid > 0.01:
        lh = h * 0.62 * lid
        o.append(f'<path d="M{-w/2+8:.1f} {top:.1f} L{-w/2+16:.1f} {top-lh:.1f} H{w/2-16:.1f} L{w/2-8:.1f} {top:.1f}Z" fill="#7a5ac0" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M{-w/2+26:.1f} {top-6:.1f} L{-w/2+30:.1f} {top-lh+10:.1f} H{w/2-30:.1f} L{w/2-26:.1f} {top-6:.1f}Z" fill="#b39ae8" opacity="0.9"/>')
        o.append(f'<rect x="{-w/2+10:.1f}" y="{top-10:.1f}" width="{w-20:.1f}" height="24" rx="8" fill="#3a2a5a"/>')
        for k, c in enumerate(contents):
            cx = -w / 2 + 40 + k * (w - 80) / max(1, len(contents) - 1) if len(contents) > 1 else 0
            if c == "dumbbell":
                o.append(dumbbell(cx, top - 4, -8, 0.7))
            elif c == "pan":
                o.append(pan(cx - 10, top - 2, -20, 0.6))
            else:
                col = {"green": "#4fb85e", "stripe": "#e8473a", "puffer": "#ff9a2a", "beanie": "#3d8fe0", "book": "#ff6f9a", "snack": "#ffd23a"}[c]
                o.append(f'<ellipse cx="{cx:.1f}" cy="{top-6:.1f}" rx="{38 if kind=="big" else 22}" ry="{24 if kind=="big" else 16}" fill="{col}" stroke="{OL}" stroke-width="5"/>')
                if c == "stripe":
                    o.append(f'<path d="M{cx-30:.1f} {top-10:.1f} h60" stroke="#fff" stroke-width="7"/>')
    # handle on top (closed only)
    if lid <= 0.01:
        o.append(f'<path d="M{-w*0.18:.1f} {top+2:.1f} V{top-22:.1f} H{w*0.18:.1f} V{top+2:.1f}" fill="none" stroke="{OL}" stroke-width="13" stroke-linejoin="round"/>'
                 f'<path d="M{-w*0.18:.1f} {top+2:.1f} V{top-22:.1f} H{w*0.18:.1f} V{top+2:.1f}" fill="none" stroke="#4a4a58" stroke-width="6" stroke-linejoin="round"/>')
    bulge = 10 if kind == "big" else 4
    o.append(f'<path d="M{-w/2:.1f} {top+14:.1f} Q {-w/2-bulge:.1f} {-h/2:.1f} {-w/2:.1f} -10 Q {-w/2:.1f} 0 {-w/2+14:.1f} 0 H{w/2-14:.1f} Q {w/2:.1f} 0 {w/2:.1f} -10 '
             f'Q {w/2+bulge:.1f} {-h/2:.1f} {w/2:.1f} {top+14:.1f} Q {w/2:.1f} {top:.1f} {w/2-14:.1f} {top:.1f} H{-w/2+14:.1f} Q {-w/2:.1f} {top:.1f} {-w/2:.1f} {top+14:.1f}Z" '
             f'fill="{body}" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{-w/2+10:.1f}" y="{-h*0.62:.1f}" width="{w-20:.1f}" height="{h*0.5:.1f}" rx="10" fill="{dark}" opacity="0.35"/>')
    o.append(f'<path d="M{-w/2+16:.1f} {top+16:.1f} v{h*0.5:.1f}" stroke="#ffffff" stroke-width="7" opacity="0.4" stroke-linecap="round"/>')
    if kind == "big":
        for sx_ in (-0.25, 0.25):
            o.append(f'<rect x="{w*sx_-9:.1f}" y="{top-2:.1f}" width="18" height="{h+4:.1f}" fill="#5a3a18" stroke="{OL}" stroke-width="4"/>'
                     f'<rect x="{w*sx_-12:.1f}" y="{-h*0.55:.1f}" width="24" height="18" rx="3" fill="#ffcc3a" stroke="{OL}" stroke-width="4"/>')
        # stickers
        o.append(f'<circle cx="{-w*0.02:.1f}" cy="{-h*0.62:.1f}" r="20" fill="#ffd23a" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{-w*0.02-10:.1f} {-h*0.62:.1f} l8 0 l5 -5 l3 0 l-2 5 l10 0" stroke="{OL}" stroke-width="3" fill="none"/>'
                 f'<rect x="{w*0.33:.1f}" y="{-h*0.33:.1f}" width="34" height="24" rx="5" fill="#5fd3c4" stroke="{OL}" stroke-width="4" transform="rotate(12 {w*0.33+17:.1f} {-h*0.33+12:.1f})"/>')
    else:
        o.append(f'<path d="M{-w/2+6:.1f} {-h*0.55:.1f} H{w/2-6:.1f}" stroke="{OL}" stroke-width="4"/>'
                 f'<circle cx="0" cy="{-h*0.3:.1f}" r="12" fill="#ff8fc0" stroke="{OL}" stroke-width="4"/>')
    # wheels
    for wx in (-w / 2 + 22, w / 2 - 22):
        o.append(f'<circle cx="{wx:.1f}" cy="4" r="10" fill="#2a2a30" stroke="{OL}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- weight display
def display_state(t):
    """returns (text, mode) mode: off / roll / red / green"""
    if t < T_DROP:
        return "0.0", "off"
    if t < T_RED:
        return f"{31.0 * eout(seg(t, T_DROP, T_RED)):.1f}", "roll"
    w = 31.0
    for _, don, _, wt in ITEMS:
        if t >= don + 0.05:
            w = wt
    if t >= T_DB_LAND + 0.04:
        w = 23.8
    if t >= T_PAN_LAND + 0.06:
        w = 23.0
    if t < T_GREEN:
        return f"{w:.1f}", "red"
    if t < 9.25:
        return "23.0", "green"
    if t < T_ONSCALE:
        return "0.0", "off"
    if t < T_GREEN2:
        return f"{23.0 * eout(seg(t, T_ONSCALE, T_GREEN2)):.1f}", "roll"
    if t < 12.2:
        return "23.0", "green"
    if t < T_NBAG_LAND:
        return "0.0", "off"
    if t < T_GREEN3:
        return f"{5.6 * eout(seg(t, T_NBAG_LAND, T_GREEN3)):.1f}", "roll"
    if t < 16.15:
        return "5.6", "green"
    return "0.0", "off"


def weight_changes():
    out = [T_RED]
    out += [don + 0.05 for _, don, _, _ in ITEMS]
    out += [T_DB_LAND + 0.04, T_PAN_LAND + 0.06, T_GREEN, T_GREEN2, T_GREEN3]
    return out


def display(t):
    txt, mode = display_state(t)
    x0, y0, x1, y1 = PANEL
    bump = 0
    for tc in weight_changes():
        if tc <= t < tc + 0.22:
            bump = math.sin(math.pi * (t - tc) / 0.22)
    col = {"off": "#5a6070", "roll": "#ffe9a8", "red": "#ff4a3a", "green": "#5ef07a"}[mode]
    blink = mode == "red" and any(tc <= t < tc + 0.7 for tc in weight_changes()) and (t * 7) % 1 < 0.35
    if blink:
        col = "#7a2a24"
    o = []
    # pole
    o.append(f'<rect x="{(x0+x1)/2-14}" y="{y1}" width="28" height="{DESK_TOP-y1+4}" fill="#8b96a4" stroke="{OL}" stroke-width="5"/>')
    sc = 1 + 0.06 * bump
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    o.append(f'<g transform="translate({cx} {cy}) scale({sc:.3f}) translate({-cx} {-cy})">')
    o.append(f'<path d="{rrp(x0, y0, x1, y1, 20)}" fill="#3a3e4e" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<path d="{rrp(x0+12, y0+12, x1-12, y1-12, 12)}" fill="#14161e"/>')
    if mode in ("red", "green"):
        o.append(f'<path d="{rrp(x0+12, y0+12, x1-12, y1-12, 12)}" fill="{col}" opacity="0.10"/>')
    # small icon: suitcase + 23 limit
    o.append(f'<g transform="translate({x0+52} {cy})"><rect x="-26" y="-16" width="52" height="38" rx="7" fill="none" stroke="#c8cede" stroke-width="5"/>'
             '<path d="M-10 -16 v-8 h20 v8" fill="none" stroke="#c8cede" stroke-width="5"/>'
             f'<text x="0" y="14" font-family="DejaVu Sans" font-weight="bold" font-size="22" text-anchor="middle" fill="#c8cede">23</text></g>')
    o.append(f'<line x1="{x0+96}" y1="{y0+22}" x2="{x0+96}" y2="{y1-22}" stroke="#3a3e4e" stroke-width="4"/>')
    o.append(f'<text x="{x1-26}" y="{cy+30}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="84" text-anchor="end" fill="{col}">{txt}</text>')
    o.append(f'<path d="M{x0+20} {y0+22} h{x1-x0-40}" stroke="#ffffff" stroke-width="4" opacity="0.12"/>')
    o.append('</g>')
    # lamp
    lx, ly = LAMP
    lc = {"red": "#ff3a2a", "green": "#3ee060"}.get(mode, "#6a6f7c")
    if blink:
        lc = "#8a2a24"
    o.append(f'<rect x="{lx}" y="{ly-6}" width="{x0-lx+4}" height="12" fill="#8b96a4" stroke="{OL}" stroke-width="4"/>')
    if lc not in ("#6a6f7c", "#8a2a24"):
        o.append(f'<circle cx="{lx}" cy="{ly}" r="70" fill="{lc}" opacity="0.22"/>')
    o.append(f'<circle cx="{lx}" cy="{ly}" r="30" fill="{lc}" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{lx-9}" cy="{ly-10}" rx="9" ry="6" fill="#ffffff" opacity="0.55"/>')
    return "".join(o)


# ---------------------------------------------------------------- background
def plane_x(t):
    return lerp(1500, -700, seg(t, T_PLANE0, T_PLANE1))


def plane(x, y):
    return (f'<g transform="translate({x:.1f} {y:.1f})">'
            f'<path d="M-40 -6 L80 -120 L120 -120 L70 -6Z" fill="#e8473a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-240 0 Q -260 -50 -200 -54 H220 L300 -120 L330 -120 L310 -40 Q 300 20 220 24 H-200 Q -250 24 -240 0Z" fill="#f4f6fa" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-200 -16 H240" stroke="#3d8fe0" stroke-width="12"/>'
            + "".join(f'<circle cx="{-150 + k*42}" cy="-32" r="9" fill="#7ab8e8" stroke="{OL}" stroke-width="3"/>' for k in range(9)) +
            f'<path d="M-236 -16 Q -232 -44 -206 -46 L-196 -18Z" fill="#2a3a5a"/>'
            f'<path d="M-20 4 L60 70 L110 70 L70 4Z" fill="#d8dde6" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<ellipse cx="40" cy="44" rx="40" ry="18" fill="#9aa3b0" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-170 24 v22 M120 24 v22" stroke="{OL}" stroke-width="6"/><circle cx="-170" cy="50" r="10" fill="#2a2a30"/><circle cx="120" cy="50" r="10" fill="#2a2a30"/></g>')


def background(t, ctx):
    o = [f'<rect x="-800" y="400" width="2800" height="1300" fill="#efe6d4"/>']
    o.append(ceiling(t))
    # big window
    wx0, wy0, wx1, wy1 = -500, 880, 1600, 1408
    cid = ctx.uid("win")
    ctx.defs.append(f'<clipPath id="{cid}"><rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}"/></clipPath>')
    w = [f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="url(#sky2)"/>',
         cloud(140, 1080, 0.8), cloud(820, 1010, 0.7)]
    w.append(f'<path d="M{wx0} 1250 Q 300 1190 700 1240 T 1600 1230 V1408 H{wx0}Z" fill="#a8d9b4"/>')
    w.append(f'<rect x="{wx0}" y="1300" width="{wx1-wx0}" height="110" fill="#8d93a0"/>')
    w.append(f'<path d="M{wx0} 1352 H{wx1}" stroke="#f4f4f4" stroke-width="6" stroke-dasharray="60 50"/>')
    # control tower far right
    w.append(f'<rect x="1180" y="1120" width="40" height="180" fill="#c9cfdb"/><path d="M1150 1120 h100 l-12 -50 h-76z" fill="#7ab8e8" stroke="#8a93a4" stroke-width="4"/>')
    px = plane_x(t)
    if T_PLANE0 <= t < T_PLANE1:
        w.append(plane(px, 1276))
    o.append(f'<g clip-path="url(#{cid})">{"".join(w)}</g>')
    # mullions + frame
    for mx in range(-500, 1601, 300):
        o.append(f'<rect x="{mx-12}" y="{wy0}" width="24" height="{wy1-wy0}" fill="#c6cbd6" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{wx0}" y="{wy1-4}" width="{wx1-wx0}" height="26" fill="#c6cbd6" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M100 1290 l90 -130 M140 1300 l60 -86 M700 1290 l90 -130" stroke="#ffffff" stroke-width="12" opacity="0.18" stroke-linecap="round"/>')
    # lower wall
    o.append(f'<rect x="-800" y="1430" width="2800" height="{BACKF-1430}" fill="#d9cdb3"/>'
             f'<rect x="-800" y="1430" width="2800" height="14" fill="#3d8fe0"/>')
    # floor
    o.append(f'<rect x="-800" y="{BACKF}" width="2800" height="700" fill="#cfd3dc"/>')
    for k in range(-6, 14):
        x = k * 140
        o.append(f'<path d="M{x} {BACKF} L{x + (x-540)*0.9:.0f} 2100" stroke="#b9bfcc" stroke-width="4"/>')
    for yy in (1690, 1770, 1880, 2020):
        o.append(f'<path d="M-800 {yy} H2000" stroke="#b9bfcc" stroke-width="4"/>')
    o.append(f'<path d="M-800 {BACKF} H2000" stroke="{OL}" stroke-width="5"/>')
    # queue posts (right, behind Nibbo)
    for qx in (1180,):
        o.append(f'<rect x="{qx-8}" y="1520" width="16" height="160" fill="#c0c6d2" stroke="{OL}" stroke-width="4"/>'
                 f'<ellipse cx="{qx}" cy="1684" rx="34" ry="10" fill="#8b96a4" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def ceiling(t):
    o = [f'<rect x="-800" y="300" width="2800" height="330" fill="#d9dde6"/>', f'<path d="M-800 630 H2000" stroke="{OL}" stroke-width="5"/>']
    for k in range(-4, 12):
        x = k * 220 - 60
        o.append(f'<path d="M{x} 300 L{x + (x-540)*0.25:.0f} 630" stroke="#c3c8d4" stroke-width="5"/>')
    for lx in (-120, 400, 920, 1440):
        o.append(f'<rect x="{lx-110}" y="560" width="220" height="30" rx="14" fill="#fffbe0" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="{lx-160}" y="590" width="320" height="60" fill="#fffbe0" opacity="0.18"/>')
    return "".join(o)


def desk(t):
    o = []
    # monitor back
    o.append(f'<rect x="900" y="1318" width="150" height="104" rx="10" fill="#4a4f60" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="962" y="1420" width="26" height="20" fill="#3a3e4e" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="975" cy="1370" r="12" fill="#5d6274"/>')
    o.append(f'<rect x="{DESK_X0-10}" y="{DESK_TOP-14}" width="{DESK_X1-DESK_X0+20}" height="26" rx="8" fill="#f2f0ea" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{DESK_X0}" y="{DESK_TOP+12}" width="{DESK_X1-DESK_X0}" height="{FLOOR-DESK_TOP-12}" fill="#2f5d9c" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{DESK_X0}" y="{DESK_TOP+40}" width="{DESK_X1-DESK_X0}" height="18" fill="#ffd23a"/>')
    o.append(f'<rect x="{DESK_X0}" y="{FLOOR-40}" width="{DESK_X1-DESK_X0}" height="40" fill="#24497c"/>')
    # airline logo (plane icon in circle)
    o.append(f'<g transform="translate(990 1580)"><circle r="46" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
             '<path d="M-28 4 L24 4 Q 34 4 34 -2 Q 34 -8 24 -8 L-4 -8 L-18 -30 L-26 -30 L-18 -8 L-28 -8 L-34 -16 L-38 -16 L-34 -2Z" fill="#3d8fe0" stroke="#1a3a6a" stroke-width="3" stroke-linejoin="round"/>'
             '<path d="M-2 4 L-14 26 L-6 26 L12 4Z" fill="#3d8fe0" stroke="#1a3a6a" stroke-width="3"/></g>')
    # printer
    px, py = PRINTER
    o.append(f'<rect x="{px-44}" y="{py-34}" width="88" height="44" rx="10" fill="#dfe3ea" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{px-36}" y="{py-28}" width="10" height="26" rx="3" fill="#2a2a30"/>'
             f'<circle cx="{px+24}" cy="{py-14}" r="6" fill="{"#3ee060" if T_PRINT <= t < T_TAG else "#8a8f9c"}"/>')
    return "".join(o)


def belt(t):
    p = bpos(t)
    o = []
    o.append(f'<rect x="{BELT_X0}" y="{BELT_TOP+8}" width="{BELT_X1-BELT_X0}" height="{FLOOR-BELT_TOP-30}" fill="#8b96a4" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{BELT_X0}" y="{BELT_TOP+8}" width="{BELT_X1-BELT_X0}" height="18" fill="#a9b3c0"/>')
    for k in range(-2, 20):
        x = BELT_X0 + ((k * 60 - p) % 1100)
        o.append(f'<circle cx="{x:.1f}" cy="{BELT_TOP+60}" r="14" fill="#5d6274" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="{BELT_X0}" y="{FLOOR-28}" width="{BELT_X1-BELT_X0}" height="10" fill="#5d6274"/>')
    # rubber top
    o.append(f'<rect x="{BELT_X0}" y="{BELT_TOP-6}" width="{SCALE_X0-BELT_X0}" height="20" rx="6" fill="#2f3038" stroke="{OL}" stroke-width="5"/>')
    for k in range(-2, 30):
        x = BELT_X0 + ((k * 40 - p) % 1200)
        if x < SCALE_X0 - 8:
            o.append(f'<line x1="{x:.1f}" y1="{BELT_TOP-3}" x2="{x:.1f}" y2="{BELT_TOP+11}" stroke="#4a4c58" stroke-width="4"/>')
    # weighing plate
    o.append(f'<rect x="{SCALE_X0}" y="{BELT_TOP-8}" width="{SCALE_X1-SCALE_X0}" height="22" rx="6" fill="#c8cede" stroke="{OL}" stroke-width="5"/>')
    for k in range(-2, 12):
        x = SCALE_X0 + ((k * 40 - p) % (SCALE_X1 - SCALE_X0))
        o.append(f'<line x1="{x:.1f}" y1="{BELT_TOP-4}" x2="{x:.1f}" y2="{BELT_TOP+10}" stroke="#9aa3b0" stroke-width="4"/>')
    o.append(f'<rect x="{SCALE_X0}" y="{BELT_TOP+14}" width="{SCALE_X1-SCALE_X0}" height="10" fill="#ffd23a" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def housing_front(ctx):
    hx0, hy0, hx1, hy1 = HOLE
    o = [f'<path d="M-800 1210 H{hx1+40} V{FLOOR-2} H-800Z M{hx0} {hy0} V{hy1} H{hx1} V{hy0}Z" fill="#c9cfdb" fill-rule="evenodd" stroke="{OL}" stroke-width="6"/>']
    o.append(f'<rect x="-800" y="1210" width="{hx1+40+800}" height="26" fill="#aab2c2"/>')
    o.append(f'<path d="M-800 1210 H{hx1+40}" stroke="{OL}" stroke-width="6"/>')
    # hazard stripes around the hole
    cid = ctx.uid("hz")
    ctx.defs.append(f'<clipPath id="{cid}"><path d="M{hx0-22} {hy0-22} H{hx1+22} V{hy1} H{hx0-22}Z M{hx0} {hy0} V{hy1} H{hx1} V{hy0}Z" clip-rule="evenodd"/></clipPath>')
    stripes = "".join(f'<path d="M{x} {hy0-40} l60 0 l-120 {hy1-hy0+80} l-60 0Z" fill="#221c2e"/>' for x in range(hx0 - 40, hx1 + 200, 60))
    o.append(f'<g clip-path="url(#{cid})"><rect x="{hx0-22}" y="{hy0-22}" width="{hx1-hx0+44}" height="{hy1-hy0+22}" fill="#ffd23a"/>{stripes}</g>')
    o.append(f'<path d="M{hx0-22} {hy1} V{hy0-22} H{hx1+22} V{hy1}" fill="none" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{hx0} {hy1} V{hy0} H{hx1} V{hy1}" fill="none" stroke="{OL}" stroke-width="5"/>')
    # arrow icon above hole (plane = to the plane)
    o.append(f'<g transform="translate({(hx0+hx1)/2} 1262)"><rect x="-64" y="-26" width="128" height="52" rx="12" fill="#2f5d9c" stroke="{OL}" stroke-width="5"/>'
             '<path d="M30 0 H-26 M-8 -16 L-28 0 L-8 16" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M30 6 l14 0 l6 -6 l4 0 l-3 6 l10 0" stroke="#ffd23a" stroke-width="4" fill="none"/></g>')
    # side panel rivets
    for yy in (1300, 1420, 1540, 1650):
        o.append(f'<circle cx="{hx0-48}" cy="{yy}" r="6" fill="#9aa3b0" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


FLAP_EVENTS = []


def flaps(t):
    hx0, hy0, hx1, hy1 = HOLE
    n = 8
    w = (hx1 - hx0) / n
    o = []
    for k in range(n):
        x = hx0 + k * w + w / 2
        sw = 0.0
        for te, a in FLAP_EVENTS:
            if te <= t < te + 1.4:
                d = t - te
                sw += a * math.exp(-3.2 * d) * math.sin(11 * d + k * 0.5)
        bx = x - 46 * sw
        by = hy1 - 18 * abs(sw)
        o.append(f'<path d="M{x-w/2+1:.1f} {hy0} L{x+w/2-1:.1f} {hy0} L{bx+w/2-1:.1f} {by:.1f} L{bx-w/2+1:.1f} {by:.1f}Z" fill="#3d4256" opacity="0.82" stroke="#1a1c26" stroke-width="2.5"/>')
        o.append(f'<path d="M{x-w/2+5:.1f} {hy0+6} L{bx-w/2+5:.1f} {by-6:.1f}" stroke="#7d8294" stroke-width="3" opacity="0.5"/>')
    o.append(f'<rect x="{hx0}" y="{hy0-4}" width="{hx1-hx0}" height="14" fill="#5d6274" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


# ---------------------------------------------------------------- GRUMPO
def gm(t):
    """size multiplier from layered clothes"""
    m = 1.0
    for k, (_, don, kind, _) in enumerate(ITEMS):
        target = {"green": 1.05, "stripe": 1.10, "puffer": 1.17, "beanie": 1.17}[kind]
        if t >= don:
            d = t - don
            over = 0.07 * math.exp(-7 * d) * math.sin(18 * d) if kind != "beanie" else 0
            m = target + over
    return m


def worn(t):
    return [(kind, don) for _, don, kind, _ in ITEMS if t >= don]


def layer_svg(ctx, kind, p):
    """in Grumpo's local (unscaled) units; p = put-on wipe progress 0..1"""
    if kind == "beanie":
        sl = lerp(-260, 0, eout(p))
        return (f'<g transform="translate(0 {sl:.1f})"><path d="M-110 -66 Q -112 -150 0 -150 Q 112 -150 110 -66Z" fill="#3d8fe0" stroke="{OL}" stroke-width="8"/>'
                + "".join(f'<path d="M{xx} -142 Q {xx*1.02:.0f} -110 {xx*1.04:.0f} -72" stroke="#2a66b0" stroke-width="6" fill="none"/>' for xx in (-70, -35, 0, 35, 70)) +
                f'<rect x="-120" y="-80" width="240" height="38" rx="16" fill="#2a66b0" stroke="{OL}" stroke-width="8"/>'
                + "".join(f'<path d="M{xx} -76 v30" stroke="#3d8fe0" stroke-width="6"/>' for xx in range(-104, 110, 18)) +
                f'<circle cx="0" cy="-160" r="30" fill="#ffffff" stroke="{OL}" stroke-width="7"/><circle cx="-8" cy="-168" r="8" fill="#e8f0ff"/></g>')
    R = {"green": 134, "stripe": 136, "puffer": 146}[kind]
    fx, fy, frx, fry = {"green": (0, 34, 106, 98), "stripe": (0, 32, 99, 90), "puffer": (0, 26, 92, 78)}[kind]
    base, dark = {"green": ("#4fb85e", "#2f8a3c"), "stripe": ("#e8473a", "#a82a22"), "puffer": ("#ff9a2a", "#d0700e")}[kind]
    cid = ctx.uid("ly")
    ring = f"M{-R} 0 A{R} {R} 0 1 0 {R} 0 A{R} {R} 0 1 0 {-R} 0Z M{fx-frx} {fy} A{frx} {fry} 0 1 1 {fx+frx} {fy} A{frx} {fry} 0 1 1 {fx-frx} {fy}Z"
    ctx.defs.append(f'<clipPath id="{cid}"><path d="{ring}" clip-rule="evenodd"/></clipPath>')
    wipe = ctx.uid("wp")
    hgt = 2 * R * eout(p) + 4
    ctx.defs.append(f'<clipPath id="{wipe}"><rect x="{-R-20}" y="{-R-10}" width="{2*R+40}" height="{hgt:.1f}"/></clipPath>')
    o = [f'<g clip-path="url(#{wipe})">', f'<g clip-path="url(#{cid})">']
    o.append(f'<rect x="{-R-10}" y="{-R-10}" width="{2*R+20}" height="{2*R+20}" fill="{dark}"/>')
    o.append(f'<circle cx="-16" cy="-18" r="{R}" fill="{base}"/>')
    if kind == "green":
        for xx in range(-R, R, 20):
            o.append(f'<path d="M{xx} {-R} V{R}" stroke="{dark}" stroke-width="5" opacity="0.45"/>')
    elif kind == "stripe":
        for yy in range(-R + 20, R, 46):
            o.append(f'<path d="M{-R} {yy} H{R}" stroke="#ffffff" stroke-width="18"/>')
    else:
        for yy in range(-R + 30, R, 44):
            o.append(f'<path d="M{-R} {yy} Q 0 {yy+26} {R} {yy}" stroke="{dark}" stroke-width="6" fill="none"/>')
        o.append(f'<path d="M0 {fy+fry} V{R}" stroke="{dark}" stroke-width="6"/><rect x="-6" y="{fy+fry+10}" width="12" height="24" rx="4" fill="#c8cede" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<ellipse cx="-60" cy="-80" rx="34" ry="14" fill="#ffffff" opacity="0.25" transform="rotate(-38 -60 -80)"/>')
    o.append('</g>')
    # outline + collar rim
    o.append(f'<circle r="{R}" fill="none" stroke="{OL}" stroke-width="8"/>')
    o.append(f'<ellipse cx="{fx}" cy="{fy}" rx="{frx+7}" ry="{fry+7}" fill="none" stroke="{dark}" stroke-width="14"/>')
    o.append(f'<ellipse cx="{fx}" cy="{fy}" rx="{frx}" ry="{fry}" fill="none" stroke="{OL}" stroke-width="6"/>')
    o.append('</g>')
    return "".join(o)


def outer_color(t):
    w = [k for k, _ in worn(t) if k != "beanie"]
    if not w:
        return None
    return {"green": ("#4fb85e", "#2f8a3c"), "stripe": ("#e8473a", "#a82a22"), "puffer": ("#ff9a2a", "#d0700e")}[w[-1]]


def grumpo_extra(x, y, s, rot, sx, sy, kind, t, red=0.0):
    ink = mix_hex(INK, "#3a0505", red)
    base = mix_hex("#9466e0", "#ff6a52", red)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="28" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="28" fill="{base}"/>'
    if kind == "pleased":
        o.append(cover + f'<path d="M-58 24 q20 -24 40 0 M18 24 q20 -24 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -30 Q -44 -38 -16 -24 M72 -30 Q 44 -38 16 -24" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-34 60 Q 0 100 34 60" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<ellipse cx="-70" cy="52" rx="16" ry="9" fill="#ff8ab0" opacity="0.6"/><ellipse cx="70" cy="52" rx="16" ry="9" fill="#ff8ab0" opacity="0.6"/>')
    elif kind == "dizzy":
        sp = t * 600
        o.append(cover + f'<g transform="translate(-38 16) rotate({sp:.0f})"><path d="M0 0 m-14 0 a14 14 0 1 1 14 14 a8 8 0 1 1 -8 -8" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>'
                 f'<g transform="translate(38 16) rotate({-sp:.0f})"><path d="M0 0 m-14 0 a14 14 0 1 1 14 14 a8 8 0 1 1 -8 -8" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>'
                 f'<path d="M-72 -34 Q -44 -24 -16 -24 M16 -24 Q 44 -24 72 -34" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 72 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 6 l18 10 l-18 10 M58 6 l-18 10 l18 10" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-76 -36 L -18 -8 M76 -36 L 18 -8" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "hot":   # sweaty, flat mouth, droopy brows
        o.append(f'<path d="M-70 -20 Q -44 -30 -16 -22 M16 -22 Q 44 -30 70 -20" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-26 74 q8 -8 16 0 t16 0 t16 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 '<ellipse cx="-70" cy="52" rx="18" ry="10" fill="#ff6a6a" opacity="0.55"/><ellipse cx="70" cy="52" rx="18" ry="10" fill="#ff6a6a" opacity="0.55"/>')
    o.append('</g>')
    return "".join(o)


def gface(t):
    """(expr, extra, look, red)"""
    if t < T_DROP:
        return "angry", "strain", (0, 0), 0.2
    if t < T_RED:
        return "grumpy", None, (-1, -0.6), 0
    if t < 1.3:
        return "shock", None, (-1, -0.7), 0
    if t < 1.75:
        return "angry", None, (-1, -0.6), 0.55
    if t < T_IDEA1:
        return "suspicious", None, (-1, 0.3), 0.2
    if t < 2.5:
        return "smug", None, (-1, 0.3), 0
    if t < 5.05:
        # glance at the display after each piece
        for _, don, _, _ in ITEMS:
            if don <= t < don + 0.35:
                return "smug", None, (-1, -0.7), 0
        return "suspicious", None, (-1, 0.2), 0
    if t < 5.5:
        return "shock", None, (-1, -0.7), 0
    if t < 6.15:
        return "none", "hot", (-1, -0.6), 0.1
    if t < T_IDEA2:
        return "suspicious", None, (1, 0), 0
    if t < T_FLICK:
        return "smug", None, (1, 0.4), 0
    if t < T_DB_LAND + 0.1:
        return "none", "strain", (0, 0), 0.3 if t > T_DB0 else 0
    if t < T_PAN0:
        return "angry", None, (-1, -0.7), 0.4
    if t < T_PAN_LAND:
        return "none", "strain", (0, 0), 0.2
    if t < T_GREEN:
        return "suspicious", None, (-1, -0.7), 0
    if t < T_ONSCALE:
        return "none", "pleased", (0, 0), 0
    if t < T_GREEN2:
        return "smug", None, (0, 0), 0
    if t < T_TAG:
        return "shock", None, (1, -0.6), 0
    if t < 12.4:
        return "shock", None, (-1, 0), 0
    if t < B2[1]:
        return "angry", None, (1, 0), 0.5
    return "none", "dizzy", (0, 0), 0


def g_ground_keys():
    y0 = 0.0
    return [
        (0.00, (684, 34, 1.04, 0.96, -8), "lin", 0),
        (0.12, (686, 38, 1.03, 0.97, -7), "lin", 0),
        (T_DROP, (680, 0, 1.07, 0.93, 0), "in", 0),
        (0.55, (GX, 0, 1, 1, 0), "out", 30),
        (2.05, (GX, 0, 1, 1, 0), "lin", 0),
        (2.22, (GX - 24, 0, 1.03, 0.97, -7), "out", 0),
        (2.45, (GX, 0, 1, 1, 0), "out", 0),
        (6.55, (GX, 0, 1, 1, 0), "lin", 0),
        (6.75, (GX - 20, 0, 1.03, 0.97, -6), "out", 0),
        (T_DB_LIFT, (GX - 6, 0, 1.06, 0.94, -2), "out", 0),
        (T_DB_LAND - 0.15, (GX + 18, 0, 0.97, 1.03, 8), "out", 0),
        (T_PAN0, (GX - 18, 0, 1.03, 0.97, -6), "io", 0),
        (T_PAN_LIFT, (GX - 6, 0, 1.03, 0.97, -2), "out", 0),
        (T_PAN_LAND - 0.12, (GX + 16, 0, 0.97, 1.03, 7), "out", 0),
        (8.35, (GX, 0, 1, 1, 0), "out", 0),
        (T_HOP[0][0], (GX, 0, 1.08, 0.92, 0), "io", 0),
        (T_HOP[0][1], (GX, 0, 0.92, 1.08, 0), "lin", T_HOP[0][2]),
        (T_HOP[0][1] + 0.08, (GX, 0, 1.08, 0.92, 0), "out", 0),
        (T_HOP[1][1], (630, 0, 0.92, 1.08, -8), "lin", T_HOP[1][2]),
        (T_HOP[1][1] + 0.1, (624, 0, 1.08, 0.92, 0), "out", 0),
        (T_ONSCALE, (SCX, FLOOR - BELT_TOP, 1.12, 0.88, -10), "lin", T_HOP[2][2]),
        (T_ONSCALE + 0.14, (SCX, FLOOR - BELT_TOP, 0.94, 1.06, 0), "out", 0),
        (T_ONSCALE + 0.3, (SCX, FLOOR - BELT_TOP, 1, 1, 0), "out", 0),
    ]


GKEYS = g_ground_keys()


def grumpo_state(t):
    m = gm(t)
    if t < B2[0]:
        x, lift, sx, sy, rot = track(t, GKEYS)
    else:
        x = on_belt_x(t, SCX, B2[0])
        lift, sx, sy, rot = FLOOR - BELT_TOP, 1, 1, 0
        # helpless wobble while carried
        rot = 9 * math.sin((t - B2[0]) * 9)
        sx = 1 + 0.04 * math.sin((t - B2[0]) * 18)
        # squeeze into the hole
        k = cl((HOLE[2] + GR * m * 0.9 - x) / 120)
        sy = lerp(1, 0.82, k)
        sx = lerp(sx, 1.12, k)
    # donning squash
    for _, don, kind, _ in ITEMS:
        if don <= t < don + 0.5:
            d = t - don
            sy *= 1 - 0.14 * math.exp(-8 * d) * math.cos(16 * d) * (1 if d > 0.0 else 0)
    sy *= 1 + jolt(t, [T_RED, 5.02], 0.10)
    if T_DB_LIFT - 0.3 <= t < T_DB_LIFT:
        x += 3 * math.sin(t * 70)
    r = GR * m
    y = FLOOR - lift - r * sy
    ex, kind, look, red = gface(t)
    arms = []
    bag_top = BELT_TOP - GBAG_H
    if t < T_DROP + 0.05:
        k = ein(seg(t, 0.12, T_DROP))
        by = lerp(BELT_TOP - 70, BELT_TOP, k)
        arms.append(("L", (SCX + GBAG_W / 2 + 6, by - GBAG_H * 0.55)))
        arms.append(("L2", (SCX + GBAG_W / 2 + 6, by - 28)))
    elif T_UNZIP - 0.1 <= t < T_LID + 0.05:
        q = seg(t, T_UNZIP - 0.1, T_LID)
        arms.append(("L", (lerp(SCX + 110, SCX - 90, q), bag_top + 6)))
    elif 2.45 <= t < 5.05:
        for launch, don, kind_, _ in ITEMS:
            if launch - 0.18 <= t < launch + 0.05:
                arms.append(("L", (SCX + 40, bag_top - 10)))
            if don - 0.12 <= t < don + 0.25:
                arms.append(("H", (x - 70 * m, y - r * 0.9)))
                arms.append(("H2", (x + 70 * m, y - r * 0.9)))
    elif 5.25 <= t < 6.1:   # fanning himself
        q = math.sin(t * 22)
        arms.append(("R", (x + r + 30, y - 40 + 26 * q)))
    elif T_FLICK - 0.08 <= t < T_FLICK + 0.15:
        arms.append(("R", (NBAG_X - 46, NBAG_B - NBAG_H - 4)))
    if T_DB0 - 0.05 <= t < T_DB_LIFT + 0.05:
        arms.append(("L", (SCX + 70, bag_top - 6 - 50 * seg(t, T_DB0 + 0.1, T_DB_LIFT))))
    if T_PAN0 - 0.05 <= t < T_PAN_LIFT + 0.05:
        arms.append(("L", (SCX + 60, bag_top - 6 - 40 * seg(t, T_PAN0 + 0.1, T_PAN_LIFT))))
    if T_GLID - 0.15 <= t < T_GLID + 0.12:
        q = seg(t, T_GLID - 0.15, T_GLID)
        arms.append(("L", (SCX + 60, lerp(bag_top - 110, bag_top + 4, ein(q)))))
    if T_DB_LAND - 0.05 <= t < T_DB_LAND + 0.3 or T_PAN_LAND - 0.05 <= t < T_PAN_LAND + 0.25:
        arms.append(("R", (x + r + 40, y + 20)))
    if T_GREEN <= t < 9.0:
        arms.append(("H", (x - 70 * m, y - r * 0.95)))
        arms.append(("H2", (x + 70 * m, y - r * 0.95)))
    if 9.0 <= t < T_ONSCALE:
        arms.append(("U", (x - r - 20, y - r - 30)))
        arms.append(("U2", (x + r + 20, y - r - 30)))
    if B2[0] - 0.4 <= t < B2[1]:
        q = t * 20
        arms.append(("U", (x - r - 10 + 16 * math.sin(q), y - r * 0.6 + 16 * math.cos(q))))
        arms.append(("U2", (x + r + 10 + 16 * math.cos(q), y - r * 0.6 + 16 * math.sin(q))))
    sweat_op = 1.0 if 4.4 <= t < 6.4 else 0.0
    return dict(x=x, y=y, sx=sx, sy=sy, rot=rot, m=m, r=r, ex=ex, kind=kind, look=look, red=red, arms=arms,
                sweat=sweat_op, tag=t >= T_TAG, onbelt=t >= B2[0])


def draw_grumpo(ctx, g, t):
    o = []
    m = g["m"]
    s = GS * m
    if not g["onbelt"]:
        h = FLOOR - (g["y"] + g["r"] * g["sy"])
        o.append(shadow(g["x"], FLOOR + 4, 120 * m, cl(1 - h / 400, 0.25, 1)))
    o.append(grumpo(ctx, g["x"], g["y"], s, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["kind"]:
        o.append(grumpo_extra(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["kind"], t, g["red"]))
    lay = []
    for kind, don in worn(t):
        p = seg(t, don, don + 0.2)
        lay.append(layer_svg(ctx, kind, p))
    if g["tag"]:
        tq = eout(seg(t, T_TAG, T_TAG + 0.12))
        lay.append(tag(0, -30, -10, lerp(1.6, 1.25, tq)))
    if lay:
        o.append(f'<g transform="translate({g["x"]:.1f} {g["y"]:.1f}) rotate({g["rot"]:.1f}) scale({s*g["sx"]:.3f} {s*g["sy"]:.3f})">{"".join(lay)}</g>')
    oc = outer_color(t)
    ink = mix_hex(INK, "#3a0505", g["red"])
    gf = mix_hex(GFILL, "#ff6a52", g["red"])
    for side, (tx, ty) in g["arms"]:
        sg = -1 if side in ("L", "L2", "H", "U") else 1
        if side in ("H", "H2"):
            x0, y0 = g["x"] + sg * 100 * s, g["y"] + 10 * s
            cx_, cy_ = g["x"] + sg * 190 * s, g["y"] - 40 * s
            path = f'M{x0:.1f} {y0:.1f} Q {cx_:.1f} {cy_:.1f} {tx:.1f} {ty:.1f}'
        else:
            x0 = g["x"] + sg * 100 * s * g["sx"]
            y0 = g["y"] + (60 if side == "L2" else 26) * s * g["sy"]
            sag = 16 if ty > y0 - 40 else -16
            mx, my = (x0 + tx) / 2, (y0 + ty) / 2 + sag
            path = f'M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {tx:.1f} {ty:.1f}'
        if oc:
            o.append(f'<path d="{path}" fill="none" stroke="{OL}" stroke-width="{30*m:.1f}" stroke-linecap="round"/>'
                     f'<path d="{path}" fill="none" stroke="{oc[0]}" stroke-width="{20*m:.1f}" stroke-linecap="round"/>')
        else:
            o.append(f'<path d="{path}" fill="none" stroke="{ink}" stroke-width="{13*m:.1f}" stroke-linecap="round"/>')
        o.append(hand(tx, ty, gf, OL, 16 * m, 5 * m))
    o.append(sweat(g["x"] + g["r"] * 0.75, g["y"] - g["r"] * 0.7, t, g["sweat"]))
    o.append(sweat(g["x"] - g["r"] * 0.8, g["y"] - g["r"] * 0.5, t, g["sweat"], 0.5))
    return "".join(o)


def popout_grumpo(ctx, t):
    """Grumpo pushes his head out through the flaps, dizzy, pan on head; then yanked back."""
    if not (T_POP0 <= t < B4[1] + 0.1):
        return ""
    q_in = eback(seg(t, T_POP0, T_POP0 + 0.35))
    q_out = ein(seg(t, B4[0], B4[0] + 0.3))
    x = lerp(80, 205, q_in) - 260 * q_out
    m = gm(t)
    s = GS * m
    y = BELT_TOP - GR * m * 0.86 + 6
    rot = -8 + 6 * math.sin(t * 7)
    o = [grumpo(ctx, x, y, s, "none", 0, "none", (0, 0), rot, 1.06, 0.86, False, 0, None, 0, t),
         grumpo_extra(x, y, s, rot, 1.06, 0.86, "dizzy", t)]
    lay = [layer_svg(ctx, k, 1) for k, _ in worn(t)] + [tag(0, -30, -10, 1.25),
                                                       pan(-10, -150, -16, 1.25)]
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*1.06:.3f} {s*0.86:.3f})">{"".join(lay)}</g>')
    o.append(dizzy_stars(x, y - 40, GR * m, t, 1.0))
    body = "".join(o)
    cid = ctx.uid("po")
    hx0, hy0, hx1, hy1 = HOLE
    ctx.defs.append(f'<clipPath id="{cid}"><rect x="{hx0}" y="{hy0-400}" width="2000" height="{hy1-hy0+400}"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{body}</g>'


# ---------------------------------------------------------------- NIBBO
def nib_face(x, y, r, rot, sx, sy, kind, look=(0, 0), t=0.0):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    cheeks = '<ellipse cx="-26" cy="10" rx="8" ry="5" fill="#ff8a6a" opacity="0.6"/><ellipse cx="26" cy="10" rx="8" ry="5" fill="#ff8a6a" opacity="0.6"/>'
    if kind == "look":      # happy eyes looking somewhere, open smile
        o.append(eyes + f'<path d="M-10 10 q10 12 20 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>' + cheeks)
    elif kind == "grip":
        o.append(f'<path d="M-21 -8 l10 5 l-10 5 M21 -8 l-10 5 l10 5" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-9 15 h18" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 '<ellipse cx="-24" cy="10" rx="11" ry="8" fill="#ffb07a" opacity="0.75"/><ellipse cx="24" cy="10" rx="11" ry="8" fill="#ffb07a" opacity="0.75"/>')
    elif kind == "giggle":  # squeezed happy eyes, hand over mouth handled by arm
        o.append(f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-12 8 q12 16 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>' + cheeks)
    elif kind == "wink":
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -3 q7 -7 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 9 q10 12 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>' + cheeks)
    o.append('</g>')
    return "".join(o)


def nface(t):
    if t < T_LAUGH:
        return ("happy", None, (-1, -0.3)) if t < 2.4 else ("wow", None, (-1, 0))
    if t < 5.4:
        return "none", "giggle", (0, 0)
    if t < T_NSEE:
        return "happy", None, (-1, 0)
    if t < T_NBACK:
        return "none", "look", (-1, -1)
    if t < T_ONSCALE:
        return "happy", None, (-1, 0)
    if t < 11.6:
        return "wow", None, (-1, 0)
    if t < T_NWAVE:
        return "uhoh", None, (-1, 0)
    if t < T_NGO:
        return "happy", None, (-1, 0)
    if t < T_NSTRAIN1:
        return "none", "grip", (0, 0)
    if t < T_NBAG_LAND:
        return "nervous", None, (0, 0)
    if t < T_CLONK:
        return "joy", None, (0, 0)
    if t < T_POP0:
        return "uhoh", None, (-1, 0)
    if t < 18.6:
        return "wow", None, (-1, 0)
    return "none", "wink", (0, 0)


NKEYS = [
    (0.0, (NX, 0, 1, 1, 0), "lin", 0),
    (T_LAUGH, (NX, 0, 1, 1, 0), "lin", 0),
    (5.4, (NX, 0, 1, 1, 0), "lin", 0),
    (11.75, (NX, 0, 1, 1, 0), "lin", 0),
    (12.2, (880, 0, 1, 1, 0), "out", 50),
    (T_NSTRAIN0, (880, 0, 1, 1, 0), "lin", 0),
    (T_NSTRAIN1, (880, 0, 1.18, 0.82, 0), "io", 0),
    (T_NHOP1, (640, 0, 0.95, 1.05, -6), "lin", 140),
    (T_NHOP1 + 0.12, (640, 0, 1.12, 0.88, 0), "out", 0),
    (T_NHOP1 + 0.3, (640, 0, 1, 1, 0), "out", 0),
]


def nibbo_state(t):
    x, lift, sx, sy, rot = track(t, NKEYS)
    # idle bob in line
    if t < T_NGO:
        lift += 6 * abs(math.sin(t * 4.2))
    if T_LAUGH <= t < 5.4:
        sy *= 1 + 0.06 * math.sin(t * 40)
        rot += 4 * math.sin(t * 20)
    if T_NSEE + 0.2 <= t < T_NBACK - 0.2:   # happy little hops waving at the plane
        lift += 34 * abs(math.sin((t - T_NSEE) * 7.5))
    if 16.9 <= t < 17.4:
        sy *= 1 + jolt(t, [T_CLONK, T_BONG], 0.12)
    if T_NSTRAIN0 <= t < T_NSTRAIN1:
        x += 3 * math.sin(t * 70)
    y = FLOOR - lift - NR * sy
    ex, kind, look = nface(t)
    arms = []
    if T_LAUGH <= t < 5.4:
        arms.append(("L", (x - 18, y + 26)))
    if T_NSEE + 0.15 <= t < T_NBACK - 0.1:
        q = math.sin((t - T_NSEE) * 16)
        arms.append(("L", (x - 80 + 22 * q, y - 140)))
    if T_NWAVE <= t < T_NGO:
        q = math.sin((t - T_NWAVE) * 16)
        arms.append(("L", (x - 80 + 22 * q, y - 140)))
    if T_NSTRAIN0 - 0.05 <= t < T_NHOP1 + 0.1:
        bx, by = nbag_pos(t)[:2]
        arms.append(("L", (bx - NBAG_W / 2 + 8, by - NBAG_H * 0.6)))
        arms.append(("R", (bx + NBAG_W / 2 - 8, by - NBAG_H * 0.6)))
    if t >= 18.55:
        q = math.sin((t - 18.55) * 16)
        arms.append(("L", (x - 80 + 22 * q, y - 140)))
    return dict(x=x, y=y, sx=sx, sy=sy, rot=rot, ex=ex, kind=kind, look=look, arms=arms,
                sweat=1.0 if T_NSTRAIN0 <= t < T_NBAG_LAND else 0.0)


def draw_nibbo(ctx, n, t):
    o = [shadow(n["x"], FLOOR + 4, 100, cl(1 - (FLOOR - NR - n["y"]) / 400, 0.25, 1))]
    o.append(nibbo(ctx, n["x"], n["y"], NR, n["ex"], rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["kind"]:
        o.append(nib_face(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], n["kind"], n["look"], t))
    for side, (tx, ty) in n["arms"]:
        sx_ = n["x"] + (-1 if side == "L" else 1) * 86 * n["sx"]
        sy_ = n["y"] + 10
        sag = 12 if ty > sy_ - 30 else -12
        o.append(arm(sx_, sy_, tx, ty, NS, 10, sag) + hand(tx, ty, NB, NS, 13, 5))
    o.append(sweat(n["x"] + 78, n["y"] - 70, t, n["sweat"]))
    return "".join(o)


# ---------------------------------------------------------------- bags
def gbag_state(t):
    """(x, bottom, lid, contents, squash, visible)"""
    if t < T_DROP:
        k = ein(seg(t, 0.12, T_DROP))
        return SCX, lerp(BELT_TOP - 70, BELT_TOP, k), 0, (), 1, True
    sq = 1 - 0.12 * math.exp(-10 * (t - T_DROP)) * math.cos(22 * (t - T_DROP))
    x = on_belt_x(t, SCX, B1[0])
    lid = 0.0
    if T_LID - 0.05 <= t < T_GLID:
        lid = eback(seg(t, T_LID - 0.05, T_LID + 0.12))
    elif T_GLID <= t < T_GLID + 0.1:
        lid = 1 - ein(seg(t, T_GLID, T_GLID + 0.08))
    cont = []
    for launch, _, kind, _ in ITEMS:
        if t < launch:
            cont.append(kind)
    if t < T_DB_LIFT - 0.05:
        cont.insert(1 if len(cont) > 1 else 0, "dumbbell")
    if t < T_PAN_LIFT - 0.05:
        cont.append("pan")
    return x, BELT_TOP, lid, tuple(cont), sq, True


def nbag_pos(t):
    """Nibbo's suitcase: (x, bottom, rot, lid, contents)"""
    lid = 0.0
    cont = ("book", "snack")
    if T_FLICK <= t < T_PAN_LAND:
        lid = eback(seg(t, T_FLICK, T_FLICK + 0.14))
    elif T_PAN_LAND <= t < T_PAN_LAND + 0.1:
        lid = 1 - ein(seg(t, T_PAN_LAND, T_PAN_LAND + 0.07))
    if T_DB_LAND <= t:
        cont = ("book", "dumbbell", "snack")
    x, b, rot = NBAG_X, NBAG_B, 0.0
    b -= 6 * jolt(t, [T_DB_LAND, T_PAN_LAND], 1.0, 10, 30)
    if T_NSTRAIN0 <= t < T_NSTRAIN1:     # barely lifts, wobbles
        q = seg(t, T_NSTRAIN0, T_NSTRAIN1)
        b -= 10 * abs(math.sin(q * 9))
        rot = 4 * math.sin(t * 50)
    if T_NSTRAIN1 <= t < T_NHOP1 + 0.1:   # overhead, carried in the hop
        nx, _, _, _, _ = track(t, NKEYS)
        n_y = FLOOR - NR - (track(t, NKEYS)[1])
        x = nx
        b = n_y - NR + 10
    if T_NHOP1 + 0.1 <= t < T_NBAG_LAND:  # tossed onto the scale
        q = seg(t, T_NHOP1 + 0.1, T_NBAG_LAND)
        x = lerp(640, SCX, q)
        b = lerp(FLOOR - 2 * NR + 10, BELT_TOP, ein(q)) - 70 * math.sin(math.pi * q)
        rot = -20 * q
    if t >= T_NBAG_LAND:
        x = on_belt_x(t, SCX, B3[0])
        b = BELT_TOP
        rot = 0
    return x, b, rot, lid, cont


def draw_nbag(t, squash=1.0):
    x, b, rot, lid, cont = nbag_pos(t)
    sq = 1.0
    if t >= T_NBAG_LAND:
        sq = 1 - 0.15 * math.exp(-10 * (t - T_NBAG_LAND)) * math.cos(22 * (t - T_NBAG_LAND))
    return suitcase(x, b, NBAG_W, NBAG_H, "#5fd3c4", "#2a9a8c", lid, cont, rot, sq, "small")


# ---------------------------------------------------------------- flying things
def arc(t, t0, t1, p0, p1, h):
    q = seg(t, t0, t1)
    return lerp(p0[0], p1[0], q), lerp(p0[1], p1[1], q) - h * math.sin(math.pi * q), q


def flyers(t):
    o = []
    gtop = BELT_TOP - GBAG_H
    for launch, don, kind, _ in ITEMS:
        if launch <= t < don:
            g = grumpo_state(don)
            x, y, q = arc(t, launch, don, (SCX + 20, gtop - 20), (g["x"], g["y"] - g["r"] - 50), 170)
            o.append(folded(x, y, kind, 360 * q * (1 if kind != "beanie" else 0.5), 1.1))
    if T_DB_LIFT <= t < T_DB_LAND:
        x, y, q = arc(t, T_DB_LIFT, T_DB_LAND, (SCX + 70, gtop - 60), (NBAG_X, NBAG_B - NBAG_H + 10), 300)
        o.append(dumbbell(x, y, 300 * q, 0.95))
    if T_PAN_LIFT <= t < T_PAN_LAND:
        x, y, q = arc(t, T_PAN_LIFT, T_PAN_LAND, (SCX + 60, gtop - 50), (NBAG_X, NBAG_B - NBAG_H + 10), 270)
        o.append(pan(x, y, 420 * q, 0.85))
    if T_PRINT + 0.15 <= t < T_TAG:
        g = grumpo_state(T_TAG)
        q = seg(t, T_PRINT + 0.15, T_TAG)
        x0, y0 = PRINTER[0] - 40, PRINTER[1] - 16
        if q < 0.45:   # sliding out of the slot
            k = q / 0.45
            o.append(tag(x0 - 30 * k, y0, 0, 0.9))
        else:
            k = (q - 0.45) / 0.55
            x, y = lerp(x0 - 30, g["x"], k), lerp(y0, g["y"] - 30 * GS * g["m"], k) - 60 * math.sin(math.pi * k)
            o.append(tag(x, y, -360 * k - 10, lerp(0.9, 1.4, k)))
    return "".join(o)


# ---------------------------------------------------------------- camera
def _c(cx, z, fl=1640):
    return (cx, FLOOR - (fl - 960) / z, z)


CK = [(0.0, _c(560, 1.36)), (0.6, _c(575, 1.42)), (1.2, _c(600, 1.52)), (1.9, _c(600, 1.48)),
      (2.4, _c(610, 1.42)), (4.2, _c(640, 1.40)), (4.6, _c(690, 1.33)), (5.4, _c(690, 1.33)),
      (5.9, _c(690, 1.31)), (8.4, _c(690, 1.31)), (8.9, _c(520, 1.34)), (9.7, _c(470, 1.36)),
      (10.5, _c(480, 1.44)), (11.5, _c(480, 1.48)), (12.4, _c(380, 1.44)), (12.95, _c(560, 1.31)), (13.7, _c(580, 1.31)),
      (14.2, _c(650, 1.33)), (15.0, _c(590, 1.34)), (15.7, _c(500, 1.38)), (16.6, _c(420, 1.42)),
      (17.5, _c(400, 1.48)), (18.3, _c(390, 1.52)), (DUR, _c(400, 1.48))]
SHAKES = [(T_DROP, 10, 0.3), (T_RED, 4, 0.3), (ITEMS[2][1], 6, 0.25), (T_DB_LAND, 5, 0.2), (T_PAN_LAND, 6, 0.25),
          (T_ONSCALE, 12, 0.3), (T_TAG, 4, 0.15), (T_NBAG_LAND, 6, 0.2), (T_CLONK, 9, 0.3), (T_BONG, 12, 0.35), (B4[0], 6, 0.25)]


def camera(t):
    cx, cy, z = kf(t, CK)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
FLAP_EVENTS[:] = [(9.55, 0.9), (12.45, 1.2), (13.4, 0.6), (16.4, 0.8), (T_CLONK, 0.7), (T_BONG, 1.0), (T_POP0, 1.1), (B4[0] + 0.1, 1.2)]


def frame(t):
    ctx = Ctx()
    g = grumpo_state(t)
    n = nibbo_state(t)
    L = [f'<rect x="-800" y="-200" width="2700" height="2600" fill="#efe6d4"/>']
    L.append(background(t, ctx))
    L.append(desk(t))
    L.append(display(t))
    L.append(belt(t))
    # things riding the belt (clipped at the housing)
    hx0 = HOLE[0]
    cid = ctx.uid("bl")
    ctx.defs.append(f'<clipPath id="{cid}"><rect x="{hx0}" y="0" width="3000" height="2400"/></clipPath>')
    ride = []
    bx, bb, lid, cont, sq, vis = gbag_state(t)
    if bx > hx0 - GBAG_W:
        ride.append(suitcase(bx, bb, GBAG_W, GBAG_H, "#c0392b", "#7a1a14", lid, cont, 0, sq, "big"))
    if t >= T_NBAG_LAND:
        ride.append(draw_nbag(t))
    if g["onbelt"] or T_ONSCALE <= t:
        if t < B2[1]:
            ride.append(draw_grumpo(ctx, g, t))
    L.append(f'<g clip-path="url(#{cid})">{"".join(ride)}</g>')
    hx0, hy0, hx1, hy1 = HOLE
    L.append(f'<rect x="{hx0}" y="{hy0}" width="{hx1-hx0}" height="{hy1-hy0}" fill="#0e1018" opacity="0.30"/>')
    L.append(housing_front(ctx))
    L.append(flaps(t))
    # impacts from inside the hole
    L.append(impact_at(150, 1420, t, T_CLONK, 0.3, 1.0))
    L.append(impact_at(170, 1380, t, T_BONG, 0.35, 1.4, "#fff27a"))
    L.append(popout_grumpo(ctx, t))
    # floor actors
    L.append(draw_nibbo(ctx, n, t))
    if not (g["onbelt"] or T_ONSCALE <= t):
        L.append(draw_grumpo(ctx, g, t))
    if t < T_NBAG_LAND:
        if t < T_NSTRAIN1:
            L.append(shadow(NBAG_X, NBAG_B + 6, 90, 1))
        L.append(draw_nbag(t))
    L.append(flyers(t))
    # effects
    L.append(impact_at(SCX, BELT_TOP - 10, t, T_DROP, 0.25, 1.0))
    L.append(dust(SCX, BELT_TOP, t, T_DROP, 1.0))
    L.append(impact_at(NBAG_X, NBAG_B - NBAG_H, t, T_DB_LAND, 0.22, 0.6))
    L.append(impact_at(NBAG_X, NBAG_B - NBAG_H, t, T_PAN_LAND, 0.22, 0.7))
    L.append(impact_at(SCX, BELT_TOP - 20, t, T_ONSCALE, 0.28, 1.2))
    L.append(dust(SCX, BELT_TOP, t, T_ONSCALE, 1.1))
    L.append(dust(640, FLOOR, t, T_NHOP1, 0.8))
    L.append(impact_at(SCX, BELT_TOP - 10, t, T_NBAG_LAND, 0.22, 0.7))
    for _, don, kind, _ in ITEMS:
        if kind == "puffer":
            gg = grumpo_state(don)
            L.append(dust(gg["x"], gg["y"], t, don, 1.4, 0.5))
    L.append(sym(g["x"] + g["r"] + 10, g["y"] - g["r"] - 20, "!", seg(t, T_RED + 0.05, T_RED + 0.65), "#d62d20", 1.2))
    L.append(sym(g["x"] + g["r"] + 10, g["y"] - g["r"] - 30, "!", seg(t, T_IDEA1, T_IDEA1 + 0.5), "#ffb020"))
    L.append(sym(g["x"] + g["r"] + 10, g["y"] - g["r"] - 40, "!", seg(t, T_IDEA2, T_IDEA2 + 0.45), "#ffb020"))
    L.append(sym(g["x"] + g["r"] + 10, g["y"] - g["r"] - 30, "?", seg(t, 5.05, 5.5), "#3a7ad6", 0.9))
    L.append(sym(g["x"], g["y"] - g["r"] - 90, "!", seg(t, T_GREEN2 + 0.05, T_GREEN2 + 0.5), "#d62d20", 1.1))
    L.append(sym(n["x"], n["y"] - 175, "!", seg(t, T_NSEE, T_NSEE + 0.45), "#ffb020", 0.8))
    L.append(sym(n["x"] - 10, n["y"] - 175, "?", seg(t, T_CLONK + 0.1, T_CLONK + 0.6), "#3a7ad6", 0.8))
    L.append(hearts(n["x"] - 40, n["y"] - 120, t, T_NSEE + 0.3, T_NBACK - 0.2))
    # sparkle on the green light
    if T_GREEN <= t < T_GREEN + 0.6 or T_GREEN2 <= t < T_GREEN2 + 0.6:
        t0 = T_GREEN if t < T_GREEN + 0.6 else T_GREEN2
        L.append(f'<g transform="translate({LAMP[0]} {LAMP[1]-46}) scale(0.8)">{star_twinkle(0, 0, seg(t, t0, t0 + 0.6))}</g>')

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#10121a" stop-opacity="0"/><stop offset="1" stop-color="#10121a" stop-opacity="0.30"/></radialGradient>'
           f'{"".join(ctx.defs)}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Bag limit is 23 kg,", "HIS BAG IS 31!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "strain", 0.5, 0.9)
    sfx(0.12, "whoosh", 0.4, 0.8)
    sfx(T_DROP, "thud", 1.0, 0.8)
    sfx(T_DROP + 0.01, "clank", 0.5, 0.8)
    for k in range(6):
        sfx(T_DROP + 0.05 + k * 0.06, "beep", 0.25, 1.0 + 0.05 * k)
    sfx(T_RED, "error_beep", 0.9, 1.0)
    sfx(T_RED + 0.1, "gasp", 0.6, 0.85)
    sfx(1.32, "grumble", 0.8, 0.85)
    sfx(T_IDEA1, "ding", 0.55, 1.2)
    sfx(T_UNZIP, "zip", 0.8, 1.0)
    sfx(T_LID, "boing", 0.6, 1.1)
    for launch, don, kind, _ in ITEMS:
        sfx(launch, "whoosh", 0.45, 1.3)
        if kind == "puffer":
            sfx(don, "balloon", 0.7, 1.0)
            sfx(don + 0.02, "poof", 0.6, 0.9)
        elif kind == "beanie":
            sfx(don, "pop", 0.6, 1.2)
        else:
            sfx(don, "flap", 0.6, 0.9)
            sfx(don + 0.03, "squish", 0.4, 1.2)
        sfx(don + 0.05, "blip_down", 0.5, 1.0)
    sfx(T_LAUGH, "laugh", 0.55, 1.5)
    sfx(5.03, "error_beep", 0.7, 1.0)
    sfx(5.3, "pant", 0.45, 0.9)
    sfx(T_PLANE0 + 0.2, "jet", 0.8, 1.0)
    sfx(T_NSEE, "gasp", 0.5, 1.7)
    sfx(6.3, "cheer", 0.3, 1.8)
    sfx(T_IDEA2, "ding", 0.5, 0.9)
    sfx(T_IDEA2 + 0.05, "sneak", 0.35, 1.2)
    sfx(T_FLICK, "click", 0.6, 1.0)
    sfx(T_FLICK + 0.04, "boing", 0.35, 1.6)
    sfx(T_DB0 + 0.05, "strain", 0.6, 0.9)
    sfx(T_DB_LIFT, "whoosh", 0.45, 0.9)
    sfx(T_DB_LAND, "clank", 0.8, 0.8)
    sfx(T_DB_LAND + 0.01, "thud", 0.6, 1.1)
    sfx(T_DB_LAND + 0.05, "error_beep", 0.6, 1.0)
    sfx(T_PAN0 + 0.05, "strain", 0.4, 1.05)
    sfx(T_PAN_LIFT, "whoosh", 0.45, 1.0)
    sfx(T_GLID, "thunk", 0.7, 0.9)
    sfx(T_PAN_LAND, "clank", 0.7, 1.1)
    sfx(T_PAN_LAND + 0.04, "thunk", 0.6, 1.3)
    sfx(T_GREEN, "ding", 0.8, 1.0)
    sfx(T_GREEN + 0.05, "charge_ok", 0.6, 1.0)
    sfx(T_GREEN + 0.3, "cool", 0.4, 1.0)
    for a, b in BELTS:
        tt = a
        while tt < b - 0.2:
            sfx(tt, "belt", 0.7, 1.0)
            tt += 1.6
    sfx(9.55, "flap", 0.5, 0.8)
    for (h0, h1, hh), p in zip(T_HOP, (1.0, 1.15, 1.3)):
        sfx(h0, "boing", 0.6, p)
    sfx(T_ONSCALE, "thud", 1.0, 0.75)
    sfx(T_ONSCALE + 0.01, "clank", 0.4, 0.7)
    for k in range(6):
        sfx(T_ONSCALE + 0.05 + k * 0.05, "beep", 0.25, 1.0 + 0.05 * k)
    sfx(T_GREEN2, "ding", 0.8, 1.0)
    sfx(T_GREEN2 + 0.05, "charge_ok", 0.5, 1.0)
    sfx(T_GREEN2 + 0.08, "gasp", 0.6, 0.85)
    sfx(T_PRINT, "printer", 0.8, 1.0)
    sfx(T_TAG, "slap", 0.8, 1.2)
    sfx(B2[0] + 0.1, "grumble", 0.8, 0.8)
    sfx(12.0, "strain", 0.5, 0.95)
    sfx(12.45, "squish", 0.7, 0.8)
    sfx(12.5, "flap", 0.6, 0.8)
    sfx(13.0, "stretch", 0.45, 1.0)
    sfx(13.4, "flap", 0.4, 0.9)
    sfx(T_NWAVE, "tweet", 0.3, 1.5)
    sfx(T_NSTRAIN0, "strain", 0.6, 1.6)
    sfx(T_NSTRAIN1, "boing", 0.6, 1.4)
    sfx(T_NBAG_LAND, "thud", 0.9, 0.9)
    sfx(T_NBAG_LAND + 0.01, "clank", 0.4, 1.0)
    for k in range(5):
        sfx(T_NBAG_LAND + 0.04 + k * 0.05, "beep", 0.22, 1.0 + 0.05 * k)
    sfx(T_GREEN3, "ding", 0.7, 1.1)
    sfx(T_GREEN3 + 0.15, "cheer", 0.3, 1.8)
    sfx(16.4, "flap", 0.5, 0.9)
    sfx(T_CLONK, "clank", 0.9, 0.7)
    sfx(T_CLONK + 0.01, "bonk", 0.8, 0.8)
    sfx(T_BONG, "pan_bong", 1.0, 1.0)
    sfx(T_POP0, "flap", 0.6, 0.8)
    sfx(T_POP0 + 0.05, "boing", 0.5, 0.8)
    sfx(T_POP0 + 0.2, "tweet", 0.45, 1.1)
    sfx(B4[0], "slurp", 0.8, 0.9)
    sfx(B4[0] + 0.05, "whoosh", 0.5, 1.2)
    sfx(B4[0] + 0.15, "flap", 0.6, 0.9)
    sfx(18.6, "cheer", 0.35, 1.7)
    sfx(18.95, "shine", 0.4, 1.3)
