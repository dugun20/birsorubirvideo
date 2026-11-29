"""Grumpo & Nibbo — Episode 26: 30 Days to Grow the Biggest Pumpkin (garden plots, time-skip, 60 fps).

Two soil plots side by side in a garden, a contest board with a blue rosette between them. A small rabbit lives in a
burrow right in the middle; the ground is shown in cross-section, so the audience can see what grows underground.
DAY 1: both slam their seeds in. Grumpo floods his with a giant watering can, Nibbo gives three drops from a tiny can,
Grumpo laughs. The rabbit pops up, plants its own tiny seed in the middle, pats it and hides.
DAY 7: Nibbo kisses his sprout (a heart, a new leaf). Grumpo dumps a whole sack of lightning fertilizer: his sprout
shoots into a curly vine and a green pumpkin pops out.
DAY 14: Nibbo's pumpkin is a bit BIGGER. Grumpo sneaks in a bike pump and pumps his pumpkin up — 4 strokes, it
pushes him back. Nibbo: jaw drop. The rabbit pops out and shakes its head. (Underground the carrot keeps growing.)
DAY 30: a gigantic pumpkin with the rosette, Grumpo posing on top. One more pump to show off... another... Nibbo
hides behind his pumpkin... BOOM. Orange goo everywhere, Grumpo drops into the puddle, the rosette flutters high.
The ground rumbles: the rabbit pulls its carrot out — a GIANT carrot towers over everything, the rosette lands on
it. The rabbit takes a crunchy bite and winks. Nibbo licks goo off his cheek; a seed slides off Grumpo's face.
Ending: a third party wins (the rabbit). Structure: L time-skip in one place + DAY counter.
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud, sun, hills, ground_strip, tree
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 23.6
GS = 0.92
GR = 130 * GS
NR = 112
PY = 1560                       # surface where characters stand
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"
GX, GP, CX, HX, NPX, NX = 270, 425, 545, 605, 718, 852
GY0, NY0 = PY - GR, PY - NR
CHAMBER = (868, 1868)
SKIPS = [4.2, 8.4, 14.6]
DAYS = [1, 7, 14, 30]

# DAY 1
T_SLAM = 0.25
T_CAN0, T_POUR0, T_POUR1, T_CAN1 = 0.75, 1.0, 1.7, 1.82
T_TINY0, T_TILT0, T_TILT1 = 1.1, 1.25, 1.85
DRIPS = [1.35, 1.55, 1.75]
T_LAUGH0, T_LAUGH1 = 1.88, 2.32
T_R1_UP, T_R1_PLANT, T_R1_DOWN, T_R1_GONE = 2.35, 2.72, 3.2, 3.42
T_Q1 = 2.95
T_CROSS = 3.48
# DAY 7
T_KISS = 4.58
T_PERK = 4.82
T_ANGRY7 = 4.98
T_IDEA7 = 5.2
T_SACK0, T_SACK1 = 5.3, 5.75
T_FERT0, T_FERT1 = 5.82, 6.6
T_TOSS = 6.6
T_VINE0, T_VINE1 = 6.66, 7.25
T_POPK = 7.02
# DAY 14
T_ANGRY14 = 9.45
T_IDEA14 = 9.9
T_PUMPIN0, T_PUMPIN1 = 10.3, 10.6
T_PLUG = 10.8
PUMPS14 = [10.98, 11.38, 11.78, 12.18]
T_UNPLUG = 12.68
T_PAT = [13.0, 13.25]
T_R2_UP, T_R2_DOWN = 13.2, 13.95
# DAY 30
PUMPS30 = [15.45, 16.2, 17.0]
T_BOOM = 17.2
T_LAND = 17.95
T_RUMBLE = 18.6
T_R3_UP = 19.0
T_GRAB = 19.3
T_POP = 20.15
T_CARROT1 = 20.45
T_ROS_LAND = 20.9
T_BITE = 21.35
T_LICK = 21.8
T_SEED = 22.1
T_WINK = 22.6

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
    return p ** 3


def eback(p):
    p = cl(p)
    c = 1.70158
    return 1 + (c + 1) * (p - 1) ** 3 + c * (p - 1) ** 2


def arc(p, a, b, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - h * 4 * p * (1 - p)


def bez3(p, a, c1, c2, b):
    q = 1 - p
    return (q ** 3 * a[0] + 3 * q * q * p * c1[0] + 3 * q * p * p * c2[0] + p ** 3 * b[0],
            q ** 3 * a[1] + 3 * q * q * p * c1[1] + 3 * q * p * p * c2[1] + p ** 3 * b[1])


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def h01(i, k=0):
    v = math.sin(i * 127.1 + k * 311.7) * 43758.5453
    return v - math.floor(v)


def day(t):
    d = 0
    for s in SKIPS:
        if t >= s:
            d += 1
    return d


def lerp2(a, b, p):
    return (lerp(a[0], b[0], p), lerp(a[1], b[1], p))


def keys(t, ks):
    """piecewise smooth interpolation of tuples; ks = [(t, value_tuple), ...]"""
    if t <= ks[0][0]:
        return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(a, b, p) for a, b in zip(v0, v1))
    return ks[-1][1]


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


def hand(x, y, fill, stroke, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="5"/>'


# ---------------------------------------------------------------- props
def seed(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<ellipse rx="11" ry="16" fill="#f6ecc8" stroke="{OL}" stroke-width="4"/><path d="M-3 -9 q4 9 0 18" fill="none" stroke="#d8c89a" stroke-width="3"/></g>')


def mound(x, w=78):
    o = [f'<path d="M{x-w-20} {PY+2} Q {x-w} {PY-30} {x} {PY-32} Q {x+w} {PY-30} {x+w+20} {PY+2}Z" fill="#7a4a2a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>',
         f'<path d="M{x-w+10} {PY-14} Q {x} {PY-24} {x+w-10} {PY-14}" fill="none" stroke="#5e381e" stroke-width="5" stroke-linecap="round"/>',
         f'<path d="M{x-w+40} {PY-4} Q {x} {PY-12} {x+w-40} {PY-4}" fill="none" stroke="#5e381e" stroke-width="4" stroke-linecap="round" opacity="0.7"/>',
         f'<ellipse cx="{x-40}" cy="{PY-24}" rx="12" ry="4" fill="#9a6a42" opacity="0.8"/><ellipse cx="{x+50}" cy="{PY-20}" rx="9" ry="3" fill="#9a6a42" opacity="0.8"/>']
    return "".join(o)


def wet(x, p):
    if p <= 0:
        return ""
    return f'<ellipse cx="{x}" cy="{PY-20}" rx="{90*p:.0f}" ry="{12*p:.0f}" fill="#4a2a18" opacity="0.65"/>'


def leaf(x, y, ang, s=1.0, col="#5fb84a", dark="#3f8a32"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({s:.3f})">'
            f'<path d="M0 0 Q 18 -26 46 -18 Q 30 6 0 0Z" fill="{col}" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>'
            f'<path d="M4 -3 Q 22 -12 38 -16" fill="none" stroke="{dark}" stroke-width="3" stroke-linecap="round"/></g>')


def sprout(x, h, n=2, sway=0.0, perk=1.0):
    base = PY - 28
    top = base - h
    tx = x + sway
    o = [f'<path d="M{x} {base} Q {x+sway*0.2:.1f} {base-h*0.5:.1f} {tx:.1f} {top:.1f}" fill="none" stroke="{OL}" stroke-width="11" stroke-linecap="round"/>',
         f'<path d="M{x} {base} Q {x+sway*0.2:.1f} {base-h*0.5:.1f} {tx:.1f} {top:.1f}" fill="none" stroke="#6cc24f" stroke-width="5" stroke-linecap="round"/>']
    droop = (1 - perk) * 40
    o.append(leaf(tx, top, -20 + droop, 1.15))
    o.append(f'<g transform="translate({tx:.1f} {top:.1f}) scale(-1 1)">{leaf(0, 0, -20 + droop, 1.15)}</g>')
    if n >= 3:
        o.append(leaf(x + sway * 0.4, base - h * 0.45, -45, 0.85 * perk))
    return "".join(o)


def vine_tall(x, h, t):
    """curly vine that shot up from fertilizer."""
    if h <= 1:
        return ""
    base = PY - 28
    pts = []
    n = 24
    for k in range(n + 1):
        q = k / n
        yy = base - h * q
        xx = x + 26 * math.sin(q * 9 + 0.5) * q + 4 * math.sin(t * 3 + q * 4)
        pts.append((xx, yy))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    o = [f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="19" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<path d="{d}" fill="none" stroke="#6cc24f" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>']
    for k, q in enumerate((0.25, 0.45, 0.65, 0.85)):
        i = int(q * n)
        if i < len(pts) and h > 40:
            a, b = pts[i]
            o.append(leaf(a, b, -30 if k % 2 == 0 else 210, 1.7))
    tx, ty = pts[-1]
    o.append(f'<path d="M{tx:.1f} {ty:.1f} q 14 -18 0 -26 q -12 -6 -8 8" fill="none" stroke="#4f9e3a" stroke-width="5" stroke-linecap="round"/>')
    return "".join(o)


def ground_vines(x, s=1.0, t=0.0, wilt=0.0):
    o = []
    for k, (dx, ang, sc) in enumerate([(-150, 200, 1.5), (-110, 230, 1.2), (150, -20, 1.5), (110, -50, 1.2), (-60, 250, 1.0), (70, -70, 1.0)]):
        a = ang + wilt * (40 if dx < 0 else -40)
        o.append(leaf(x + dx * s, PY - 14, a, sc * s * (1 - 0.3 * wilt),
                      mix_hex("#5fb84a", "#9a9a4a", wilt), mix_hex("#3f8a32", "#6a6a2a", wilt)))
    o.append(f'<path d="M{x-170*s:.0f} {PY-8} Q {x-90*s:.0f} {PY-30} {x} {PY-14} Q {x+90*s:.0f} {PY-30} {x+170*s:.0f} {PY-8}" fill="none" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
             f'<path d="M{x-170*s:.0f} {PY-8} Q {x-90*s:.0f} {PY-30} {x} {PY-14} Q {x+90*s:.0f} {PY-30} {x+170*s:.0f} {PY-8}" fill="none" stroke="#6cc24f" stroke-width="4" stroke-linecap="round"/>')
    return "".join(o)


def pumpkin(cx, by, rx, ry, green=0.0, wob=0.0, crack=0.0, stem=True, shine=True):
    """ribbed pumpkin, (cx, by) bottom centre."""
    cy = by - ry
    light = mix_hex("#ffab3d", "#a6d65a", green)
    mid = mix_hex("#f58a1f", "#7cbc44", green)
    dark = mix_hex("#cf621a", "#4f9a34", green)
    sw = max(4, min(7, rx * 0.05))
    o = [f'<g transform="translate({cx:.1f} {by:.1f}) scale({1+wob:.3f} {1-wob*0.8:.3f}) translate({-cx:.1f} {-by:.1f})">']
    lobes = [(-0.6, 0.42, 0.9, dark), (0.6, 0.42, 0.9, dark), (-0.32, 0.5, 0.97, mid), (0.32, 0.5, 0.97, mid), (0, 0.52, 1.0, light)]
    for off, w, h, col in lobes:
        o.append(f'<ellipse cx="{cx+off*rx:.1f}" cy="{by-ry*h:.1f}" rx="{w*rx:.1f}" ry="{ry*h:.1f}" fill="{col}" stroke="{OL}" stroke-width="{sw:.1f}"/>')
    if shine:
        o.append(f'<ellipse cx="{cx-rx*0.16:.1f}" cy="{cy-ry*0.45:.1f}" rx="{rx*0.12:.1f}" ry="{ry*0.22:.1f}" fill="#fff" opacity="0.35" transform="rotate(-18 {cx-rx*0.16:.1f} {cy-ry*0.45:.1f})"/>')
    if crack > 0:
        k = rx / 100
        o.append(f'<g opacity="{crack:.2f}"><path d="M{cx-60*k:.1f} {cy-50*k:.1f} l{14*k:.1f} {18*k:.1f} l{-10*k:.1f} {16*k:.1f} l{16*k:.1f} {20*k:.1f}" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M{cx+50*k:.1f} {cy+10*k:.1f} l{-12*k:.1f} {16*k:.1f} l{12*k:.1f} {14*k:.1f} l{-14*k:.1f} {18*k:.1f}" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M{cx+10*k:.1f} {cy-80*k:.1f} l{10*k:.1f} {14*k:.1f} l{-8*k:.1f} {12*k:.1f}" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>')
    if stem:
        top = by - 2 * ry
        sk = max(0.5, min(1.6, rx / 90))
        o.append(f'<g transform="translate({cx:.1f} {top+8*sk:.1f}) scale({sk:.2f})">'
                 f'<path d="M-11 0 Q -14 -26 -2 -40 L12 -36 Q 4 -22 11 0Z" fill="#7a8a32" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M12 -32 q 22 -6 22 -24 q -4 -10 -12 -4" fill="none" stroke="#4f9e3a" stroke-width="4" stroke-linecap="round"/></g>')
    o.append('</g>')
    return "".join(o)


def big_can(x, y, rot=0.0):
    """green watering can, (x,y) = handle grip; spout to the right."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<path d="M48 40 L120 -10 L128 -2 L58 58Z" fill="#4fbf7a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<ellipse cx="126" cy="-8" rx="14" ry="9" fill="#3a9a5f" stroke="{OL}" stroke-width="5" transform="rotate(-35 126 -8)"/>'
            f'<rect x="-60" y="10" width="120" height="96" rx="16" fill="#4fbf7a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-60" y="30" width="120" height="14" fill="#3a9a5f"/>'
            f'<path d="M-40 12 Q -40 -26 0 -26 Q 40 -26 40 12" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M-40 12 Q -40 -26 0 -26 Q 40 -26 40 12" fill="none" stroke="#4fbf7a" stroke-width="8" stroke-linecap="round"/>'
            f'<ellipse cx="-34" cy="64" rx="10" ry="22" fill="#fff" opacity="0.3"/></g>')


def tiny_can(x, y, rot=0.0):
    """tiny pink watering can, (x,y) = grip; spout to the left."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<path d="M-18 16 L-46 -2 L-49 3 L-22 24Z" fill="#ff8fb4" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<rect x="-22" y="4" width="44" height="34" rx="8" fill="#ff8fb4" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M-12 6 Q -12 -10 0 -10 Q 12 -10 12 6" fill="none" stroke="{OL}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M-12 6 Q -12 -10 0 -10 Q 12 -10 12 6" fill="none" stroke="#ff8fb4" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="0" cy="22" r="5" fill="#fff" opacity="0.7"/></g>')


def water_stream(x0, y0, x1, y1, t, w=1.0):
    o = [f'<path d="M{x0:.1f} {y0:.1f} Q {x0+30:.1f} {y0+10:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="#2a7fc4" stroke-width="{22*w:.1f}" stroke-linecap="round" opacity="0.9"/>',
         f'<path d="M{x0:.1f} {y0:.1f} Q {x0+30:.1f} {y0+10:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="#8fd6ff" stroke-width="{12*w:.1f}" stroke-linecap="round"/>']
    for k in range(6):
        q = (t * 3 + k / 6) % 1
        o.append(f'<circle cx="{x1 - 50 + 100*h01(k,3):.1f}" cy="{y1 - 30*q:.1f}" r="{7*(1-q):.1f}" fill="#8fd6ff" stroke="#2a7fc4" stroke-width="2"/>')
    return "".join(o)


def drop(x, y, s=1.0):
    return (f'<path transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" d="M0 -12 Q 9 0 0 7 Q -9 0 0 -12Z" fill="#8fd6ff" stroke="#2a7fc4" stroke-width="3"/>')


def sack(x, y, rot=0.0, s=1.0, open_=0.0):
    """fertilizer sack, (x,y) centre."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<path d="M-62 -60 Q -76 10 -64 74 Q 0 92 64 74 Q 76 10 62 -60 Q 0 -48 -62 -60Z" fill="#d9b57a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-62 -60 Q -40 {-92-20*open_:.0f} -20 -74 Q 0 {-100-30*open_:.0f} 20 -74 Q 40 {-92-20*open_:.0f} 62 -60" fill="#e6c88e" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle r="36" cy="10" fill="#2f9a4a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M6 -16 L-14 14 H2 L-6 38 L18 4 H2 Z" fill="#ffe14a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-50 -30 Q -56 20 -48 60" fill="none" stroke="#b8935a" stroke-width="5" stroke-linecap="round"/></g>')


def granules(x0, y0, x1, y1, t, amt):
    if amt <= 0:
        return ""
    o = []
    for k in range(18):
        q = (t * 2.2 + k / 18) % 1
        xx = lerp(x0, x1, q) + 24 * (h01(k, 1) - 0.5) * (1 + q)
        yy = lerp(y0, y1, q * q)
        c = "#7cf06a" if k % 3 else "#ffe14a"
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{5+3*h01(k,2):.1f}" fill="{c}" stroke="#2a6a2a" stroke-width="2" opacity="{amt:.2f}"/>')
    return "".join(o)


def pump(x, by, hdown=0.0, s=1.0):
    """bike floor pump, (x,by) bottom centre. hdown 0..1 handle travel. returns svg, handle centre."""
    hy = by - 190 * s + 70 * s * hdown
    o = [f'<rect x="{x-42*s:.1f}" y="{by-14*s:.1f}" width="{84*s:.1f}" height="14" rx="6" fill="#3a3f4a" stroke="{OL}" stroke-width="5"/>',
         f'<line x1="{x:.1f}" y1="{by-14*s:.1f}" x2="{x:.1f}" y2="{hy:.1f}" stroke="{OL}" stroke-width="12"/>',
         f'<line x1="{x:.1f}" y1="{by-14*s:.1f}" x2="{x:.1f}" y2="{hy:.1f}" stroke="#c8ced8" stroke-width="5"/>',
         f'<rect x="{x-17*s:.1f}" y="{by-130*s:.1f}" width="{34*s:.1f}" height="{118*s:.1f}" rx="8" fill="#e8343a" stroke="{OL}" stroke-width="6"/>',
         f'<path d="M{x-9*s:.1f} {by-120*s:.1f} V{by-24*s:.1f}" stroke="#ff8a8a" stroke-width="5" stroke-linecap="round"/>',
         f'<circle cx="{x:.1f}" cy="{by-70*s:.1f}" r="{12*s:.1f}" fill="#fff" stroke="{OL}" stroke-width="4"/>',
         f'<path d="M{x:.1f} {by-70*s:.1f} l{6*s:.1f} {-6*s:.1f}" stroke="#e8343a" stroke-width="3"/>',
         f'<rect x="{x-48*s:.1f}" y="{hy-10*s:.1f}" width="{96*s:.1f}" height="{20*s:.1f}" rx="9" fill="#2a2d36" stroke="{OL}" stroke-width="5"/>']
    return "".join(o), (x, hy)


def hose(x0, y0, x1, y1, sag=60):
    d = f"M{x0:.1f} {y0:.1f} C {x0+20:.1f} {y0+sag:.1f}, {x1-40:.1f} {y1+sag:.1f}, {x1:.1f} {y1:.1f}"
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#3a3f4a" stroke-width="6" stroke-linecap="round"/>')


def rosette(x, y, s=1.0, rot=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">',
         f'<path d="M-14 20 L-30 84 L-16 74 L-6 90 L4 26Z" fill="#2a6ad6" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>',
         f'<path d="M14 20 L30 84 L16 74 L6 90 L-4 26Z" fill="#3a82f0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>']
    pts = []
    for k in range(24):
        a = math.radians(k * 15)
        rr = 50 if k % 2 == 0 else 42
        pts.append(f"{rr*math.cos(a):.1f},{rr*math.sin(a):.1f}")
    o.append(f'<polygon points="{" ".join(pts)}" fill="#3a82f0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<circle r="30" fill="#ffd23a" stroke="{OL}" stroke-width="5"/>')
    sp = []
    for k in range(10):
        a = math.radians(k * 36 - 90)
        rr = 20 if k % 2 == 0 else 8
        sp.append(f"{rr*math.cos(a):.1f},{rr*math.sin(a):.1f}")
    o.append(f'<polygon points="{" ".join(sp)}" fill="#fff6c8" stroke="#c88a10" stroke-width="3" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def heart(x, y, p, col="#ff4f7a"):
    if p <= 0 or p >= 1:
        return ""
    sc = eback(min(1, p * 4)) * 1.0
    op = 1 if p < 0.7 else (1 - p) / 0.3
    yy = y - 50 * p
    return (f'<g transform="translate({x:.1f} {yy:.1f}) scale({sc:.2f})" opacity="{op:.2f}">'
            f'<path d="M0 18 C -40 -8 -26 -40 0 -22 C 26 -40 40 -8 0 18Z" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="-12" cy="-16" rx="6" ry="4" fill="#fff" opacity="0.6"/></g>')


def carrot(x, top, L, w, rot=0.0, leaves=1.0, bite=False, hole_only=False):
    """carrot with shoulder at (x, top), tip pointing down, length L."""
    o = [f'<g transform="translate({x:.1f} {top:.1f}) rotate({rot:.1f})">']
    if leaves > 0:
        for k, (a, s) in enumerate([(-28, 1.0), (-8, 1.2), (12, 1.1), (32, 0.95)]):
            ln = 70 * leaves * s
            ang = math.radians(a - 90)
            ex, ey = ln * math.cos(ang), ln * math.sin(ang)
            o.append(f'<path d="M{(k-1.5)*8:.1f} 4 Q {ex*0.4:.1f} {ey*0.6:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="{OL}" stroke-width="{9*leaves+3:.1f}" stroke-linecap="round"/>'
                     f'<path d="M{(k-1.5)*8:.1f} 4 Q {ex*0.4:.1f} {ey*0.6:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="#5fb84a" stroke-width="{9*leaves-2:.1f}" stroke-linecap="round"/>')
            for j in range(3):
                q = 0.45 + j * 0.22
                lx, ly = ex * q, ey * q
                o.append(f'<ellipse cx="{lx:.1f}" cy="{ly:.1f}" rx="{14*leaves:.1f}" ry="{7*leaves:.1f}" fill="#6cc24f" stroke="{OL}" stroke-width="3" transform="rotate({a-90+(40 if j%2 else -40):.0f} {lx:.1f} {ly:.1f})"/>')
    if L > 4:
        hw = w / 2
        body = f"M{-hw:.1f} 0 Q {-hw:.1f} -{hw*0.5:.1f} 0 -{hw*0.5:.1f} Q {hw:.1f} -{hw*0.5:.1f} {hw:.1f} 0 Q {hw*0.9:.1f} {L*0.5:.1f} 0 {L:.1f} Q {-hw*0.9:.1f} {L*0.5:.1f} {-hw:.1f} 0Z"
        if hole_only:
            o.append(f'<path d="{body}" fill="#3e2414" stroke="#2a1608" stroke-width="5"/>')
        else:
            o.append(f'<path d="{body}" fill="#ff8a24" stroke="{OL}" stroke-width="{max(4, min(7, w*0.05)):.1f}" stroke-linejoin="round"/>')
            o.append(f'<path d="M{-hw*0.45:.1f} {L*0.05:.1f} Q {-hw*0.5:.1f} {L*0.4:.1f} {-hw*0.1:.1f} {L*0.8:.1f}" fill="none" stroke="#ffc07a" stroke-width="{max(3, w*0.08):.1f}" stroke-linecap="round"/>')
            for k in range(4):
                yy = L * (0.2 + k * 0.17)
                ww = hw * (1 - yy / L) * 0.9
                o.append(f'<path d="M{(ww*0.2 if k%2 else -ww*0.9):.1f} {yy:.1f} h{ww*0.7:.1f}" stroke="#d0601a" stroke-width="{max(3, w*0.04):.1f}" stroke-linecap="round"/>')
            if bite:
                o.append(f'<path d="M{hw*0.35:.1f} {-hw*0.45:.1f} q 12 16 26 6 q 6 16 {hw*0.5:.1f} 14 L{hw+2:.1f} -8 Q {hw:.1f} -{hw*0.5:.1f} {hw*0.3:.1f} -{hw*0.5:.1f}Z" fill="#fff3d0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def splat(x, y, r, seed_=0, drip=0.0, col="#ff8a1f"):
    pts = []
    n = 14
    for k in range(n):
        a = 2 * math.pi * k / n
        rr = r * (0.75 + 0.45 * h01(k, seed_)) if k % 2 == 0 else r * (0.6 + 0.2 * h01(k, seed_ + 3))
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a) * 0.8))
    mid = lambda i: ((pts[i % n][0] + pts[(i + 1) % n][0]) / 2, (pts[i % n][1] + pts[(i + 1) % n][1]) / 2)
    m0 = mid(0)
    d = f"M{m0[0]:.1f} {m0[1]:.1f} " + " ".join(
        f"Q {pts[k % n][0]:.1f} {pts[k % n][1]:.1f} {mid(k)[0]:.1f} {mid(k)[1]:.1f}" for k in range(1, n + 1)) + "Z"
    o = [f'<path d="{d}" fill="{col}" stroke="#a84a0a" stroke-width="4" stroke-linejoin="round"/>']
    if drip > 0:
        o.append(f'<path d="M{x-r*0.2:.1f} {y+r*0.4:.1f} q 6 {r*drip:.1f} 12 0" fill="{col}" stroke="#a84a0a" stroke-width="3"/>')
    o.append(f'<ellipse cx="{x-r*0.3:.1f}" cy="{y-r*0.3:.1f}" rx="{r*0.22:.1f}" ry="{r*0.12:.1f}" fill="#ffd08a" opacity="0.8"/>')
    return "".join(o)


def pseed(x, y, rot=0, s=1.0):
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{8*s:.1f}" ry="{13*s:.1f}" fill="#fff6dc" stroke="#a87a2a" stroke-width="3" '
            f'transform="rotate({rot:.0f} {x:.1f} {y:.1f})"/>')


def dust(x, y, t, t0, col="#9a6a42"):
    if not (t0 <= t < t0 + 0.5):
        return ""
    q = (t - t0) / 0.5
    o = []
    for k in range(5):
        dx = (k - 2) * 26 * (0.4 + q)
        o.append(f'<circle cx="{x+dx:.1f}" cy="{y-8-24*q*(1-abs(k-2)/3):.1f}" r="{12+20*q:.1f}" fill="{col}" opacity="{0.6*(1-q):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- rabbit
def rabbit(x, y, s=1.0, expr="happy", ears=0.0, rot=0.0, paws=None, sx=1.0, sy=1.0, look=(0, 0), headrot=0.0):
    """small grey bunny; (x,y) = bottom centre."""
    fur, furd, pink = "#ece8f4", "#c7bfd8", "#ffb0c8"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    o.append(f'<ellipse cx="-22" cy="-6" rx="20" ry="10" fill="{fur}" stroke="{OL}" stroke-width="5"/><ellipse cx="22" cy="-6" rx="20" ry="10" fill="{fur}" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<ellipse cx="0" cy="-46" rx="36" ry="40" fill="{fur}" stroke="{OL}" stroke-width="5"/>'
             f'<ellipse cx="0" cy="-36" rx="22" ry="24" fill="#ffffff"/>')
    o.append(f'<g transform="translate(0 -100) rotate({headrot:.1f})">')
    for side in (-1, 1):
        a = side * (12 + 10 * ears)
        o.append(f'<g transform="translate({side*13} -22) rotate({a:.1f})"><ellipse cx="0" cy="-38" rx="12" ry="40" fill="{fur}" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="0" cy="-36" rx="6" ry="30" fill="{pink}"/></g>')
    o.append(f'<circle r="34" fill="{fur}" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M-30 6 Q -34 26 -14 28" fill="none" stroke="{furd}" stroke-width="5" stroke-linecap="round" opacity="0.7"/>')
    lx, ly = look
    d = "#1a1626"
    if expr in ("happy", "look", "shake"):
        o.append(f'<ellipse cx="{-13+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{13+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
                 f'<circle cx="{-11+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.4" fill="#fff"/><circle cx="{15+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.4" fill="#fff"/>')
        if expr == "shake":
            o.append(f'<path d="M-22 -16 l14 4 M22 -16 l-14 4" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif expr == "strain":
        o.append(f'<path d="M-20 -10 l11 5 l-11 5 M20 -10 l-11 5 l11 5" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    elif expr == "joy":
        o.append(f'<path d="M-20 -2 q7 -10 14 0 M6 -2 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif expr == "wink":
        o.append(f'<ellipse cx="-13" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-11" cy="-7" r="2.4" fill="#fff"/>'
                 f'<path d="M6 -4 q7 6 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    o.append(f'<path d="M-5 8 h10 l-5 6z" fill="{pink}" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>')
    if expr == "shake":
        o.append(f'<path d="M-9 22 q9 -6 18 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif expr == "strain":
        o.append(f'<rect x="-8" y="16" width="16" height="11" rx="2" fill="#fff" stroke="{d}" stroke-width="3"/>')
    else:
        o.append(f'<path d="M0 14 q-6 8 -12 4 M0 14 q6 8 12 4" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<rect x="-6" y="17" width="12" height="11" rx="2" fill="#fff" stroke="{d}" stroke-width="3"/><path d="M0 17 v11" stroke="{d}" stroke-width="2"/>')
    o.append(f'<ellipse cx="-22" cy="10" rx="7" ry="4" fill="#ff7fa0" opacity="0.55"/><ellipse cx="22" cy="10" rx="7" ry="4" fill="#ff7fa0" opacity="0.55"/>')
    o.append('</g>')
    pw = paws or [(-24, -60), (24, -60)]
    for px, py in pw:
        o.append(f'<path d="M{px*0.6:.1f} -66 L{px:.1f} {py:.1f}" stroke="{OL}" stroke-width="13" stroke-linecap="round"/>'
                 f'<path d="M{px*0.6:.1f} -66 L{px:.1f} {py:.1f}" stroke="{fur}" stroke-width="6" stroke-linecap="round"/>'
                 f'<circle cx="{px:.1f}" cy="{py:.1f}" r="10" fill="{fur}" stroke="{OL}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


TUN = [(HX, PY + 30), (HX + 20, PY + 150), (CHAMBER[0] - 140, CHAMBER[1] - 40), (CHAMBER[0] - 30, CHAMBER[1] + 20)]


def rabbit_state(t):
    """returns dict(mode, x, y, ...)."""
    r = {"mode": "chamber", "x": CHAMBER[0] - 20, "y": CHAMBER[1] + 44, "expr": "happy", "ears": 0.0, "rot": 0.0,
         "paws": None, "sx": 1.0, "sy": 1.0, "look": (0, 0), "headrot": 0.0, "item": None, "clip": False, "s": 0.95}
    r["ears"] = 0.3 * math.sin(t * 3)
    # tunnel trips: (start, end, direction up?)
    trips = [(T_R1_UP - 0.35, T_R1_UP, True), (T_R1_GONE, T_R1_GONE + 0.4, False), (T_R2_UP - 0.35, T_R2_UP, True), (T_R2_DOWN + 0.22, T_R2_DOWN + 0.6, False),
             (T_R3_UP - 0.4, T_R3_UP, True)]
    for a, b, up in trips:
        if a <= t < b:
            q = seg(t, a, b)
            q = 1 - q if up else q
            px, py = bez3(q, *TUN)
            r.update(mode="tunnel", x=px, y=py + 40, rot=-30 + 50 * q, s=0.8)
            return r
    surface = (T_R1_UP <= t < T_R1_GONE) or (T_R2_UP <= t < T_R2_DOWN + 0.22) or (t >= T_R3_UP)
    if not surface:
        if t < T_R1_UP - 0.35 or (T_R1_GONE + 0.4 <= t < T_R2_UP - 0.35) or (T_R2_DOWN + 0.6 <= t < T_R3_UP - 0.4):
            r["look"] = (-0.6, -0.6)
            if day(t) >= 1:
                r["expr"] = "joy" if (t % 3) < 1.6 else "happy"
            return r
    r["mode"] = "surface"
    r["clip"] = True
    r["s"] = 1.0
    if t < T_R1_GONE:                                   # DAY 1: plant own seed
        up = eback(seg(t, T_R1_UP, T_R1_UP + 0.22))
        down = ein(seg(t, T_R1_DOWN, T_R1_GONE))
        r["x"] = HX
        r["y"] = PY + 150 * (1 - up) + 170 * down
        lean = eio(seg(t, T_R1_PLANT - 0.15, T_R1_PLANT)) * (1 - eio(seg(t, T_R1_PLANT + 0.35, T_R1_PLANT + 0.5)))
        r["rot"] = -24 * lean
        r["x"] -= 26 * lean
        if t < T_R1_PLANT:
            r["item"] = "seed"
            r["paws"] = [(-30, -76), (-14, -70)]
        else:
            pat = abs(math.sin((t - T_R1_PLANT) * 14)) if t < T_R1_PLANT + 0.42 else 0
            r["paws"] = [(-40, -40 - 20 * pat), (16, -62)]
        r["look"] = (-0.8, 0.6) if t < T_R1_PLANT + 0.45 else (0, 0.2)
        r["expr"] = "joy" if T_R1_PLANT + 0.45 <= t < T_R1_DOWN else "happy"
        r["ears"] = 0.5 * math.sin(t * 12) * (1 - lean)
        return r
    if t < T_R3_UP - 0.4:                               # DAY 14: shake head at the pumped pumpkin
        up = eback(seg(t, T_R2_UP, T_R2_UP + 0.22))
        down = ein(seg(t, T_R2_DOWN, T_R2_DOWN + 0.22))
        r["x"] = HX
        r["y"] = PY + 150 * (1 - up) + 170 * down
        r["look"] = (-1, -0.3)
        if T_R2_UP + 0.2 <= t < T_R2_DOWN:
            r["expr"] = "shake"
            r["headrot"] = 14 * math.sin((t - T_R2_UP) * 22) * seg(t, T_R2_UP + 0.2, T_R2_UP + 0.3)
            r["paws"] = [(-40, -40), (40, -40)]
        return r
    # DAY 30: pull the carrot
    up = eback(seg(t, T_R3_UP, T_R3_UP + 0.2))
    if t < T_POP:
        r["y"] = PY + 150 * (1 - up)
        mv = eio(seg(t, T_R3_UP + 0.18, T_GRAB))
        r["x"] = lerp(HX, CX + 46, mv)
        r["look"] = (-0.8, 0.5)
        if t >= T_GRAB:
            k = seg(t, T_GRAB, T_POP)
            r["expr"] = "strain"
            r["rot"] = 22 * eout(seg(t, T_GRAB, T_GRAB + 0.25)) + 3 * math.sin(t * 50) * k
            r["x"] += 8 * k
            r["sy"] = 1 + 0.12 * k
            r["sx"] = 1 - 0.06 * k
            r["paws"] = [(-44, -84), (-30, -92)]
            r["ears"] = 0.8 * math.sin(t * 30)
        else:
            r["paws"] = [(-30, -70), (30, -70)]
        return r
    # flying up with the carrot, then perched on top
    r["clip"] = False
    q = seg(t, T_POP, T_CARROT1)
    top = carrot_top(t)
    px, py = CX + 8, top - 26
    if t < T_CARROT1 + 0.25:
        r["x"] = lerp(CX + 50, px, eout(q))
        r["y"] = lerp(PY, py, eout(q)) - 40 * math.sin(math.pi * seg(t, T_CARROT1 - 0.05, T_CARROT1 + 0.25))
        r["rot"] = lerp(22, -12, q)
        r["expr"] = "strain" if q < 0.4 else "joy"
        r["paws"] = [(-44, -84), (-30, -92)]
    else:
        r["x"], r["y"] = px, py
        r["rot"] = -12
        r["expr"] = "joy"
        r["paws"] = [(-40, -70), (-20, -78)]
        if T_BITE - 0.25 <= t < T_BITE + 0.5:
            b = math.sin(math.pi * seg(t, T_BITE - 0.25, T_BITE + 0.5))
            r["rot"] = -12 - 24 * b
            r["x"] += 14 * b
            r["y"] += 22 * b
            r["expr"] = "happy" if t < T_BITE else "joy"
        if t >= T_BITE + 0.5:
            r["paws"] = [(-40, -70), (40, -64)]
            r["look"] = (0, 0)
            r["expr"] = "wink" if t >= T_WINK else "joy"
        r["ears"] = 0.4 * math.sin(t * 5)
    return r


def draw_rabbit(ctx, r):
    if r["mode"] == "surface" and r["clip"]:
        cid = ctx.uid("rc")
        ctx.defs.append(f'<clipPath id="{cid}"><rect x="-1000" y="-1000" width="4000" height="{PY+6+1000}"/></clipPath>')
        body = rabbit(r["x"], r["y"], r["s"], r["expr"], r["ears"], r["rot"], r["paws"], r["sx"], r["sy"], r["look"], r["headrot"])
        extra = ""
        if r["item"] == "seed":
            extra = seed(r["x"] - 22, r["y"] - 92, 20, 0.8)
        return f'<g clip-path="url(#{cid})">{body}{extra}</g>'
    return rabbit(r["x"], r["y"], r["s"], r["expr"], r["ears"], r["rot"], r["paws"], r["sx"], r["sy"], r["look"], r["headrot"])


# ---------------------------------------------------------------- carrot state
CL = [0, 110, 230, 400]
CW = [0, 40, 70, 128]


def carrot_top(t):
    """y of the carrot shoulder (rises when pulled)."""
    if t < T_POP:
        return PY - 4
    q = seg(t, T_POP, T_CARROT1)
    rise = 300 * eback(q)
    return PY - 4 - rise


def draw_carrot(t, layer):
    d = day(t)
    if d == 0:
        if layer == "under" and t >= T_R1_PLANT + 0.05:
            return seed(CX, PY + 34, 80, 0.7)
        return ""
    L, w = CL[d], CW[d]
    o = []
    if d == 3 and t >= T_POP:
        if layer == "under":
            o.append(carrot(CX, PY - 4, L, w, 0, 0, hole_only=True))
            return "".join(o)
        top = carrot_top(t)
        lv = lerp(0.75, 1.9, eout(seg(t, T_POP, T_CARROT1)))
        o.append(carrot(CX, top, L, w, 0, lv, bite=t >= T_BITE))
        return "".join(o)
    if layer != "under":
        return ""
    rot = 0.0
    dx = 0.0
    if d == 3 and t >= T_RUMBLE:
        k = seg(t, T_RUMBLE, T_RUMBLE + 0.3)
        rot = 3 * math.sin(t * 40) * k
        dx = 4 * math.sin(t * 55) * k
    lv = [0.35, 0.5, 0.7, 0.75][d]
    if d == 3 and t >= T_GRAB:
        lv = 0.75 + 0.15 * seg(t, T_GRAB, T_POP)
    o.append(carrot(CX + dx, PY - 4 - (10 * seg(t, T_GRAB, T_POP) if d == 3 else 0), L, w, rot, lv))
    return "".join(o)


# ---------------------------------------------------------------- pumpkin state (Grumpo's)
def g_pump_size(t):
    """(rx, ry, green, wob, crack) or None"""
    d = day(t)
    if d == 0:
        return None
    if d == 1:
        if t < T_POPK:
            return None
        k = eback(seg(t, T_POPK, T_POPK + 0.3))
        return (48 * k, 44 * k, 1.0, 0.0, 0.0)
    if d == 2:
        r = 62.0
        wob = 0.0
        for k, tp in enumerate(PUMPS14):
            if t >= tp:
                r += 18 * eback(seg(t, tp, tp + 0.2))
                wob = max(wob, 0.08 * math.exp(-(t - tp) * 8) * math.sin((t - tp) * 30))
        if t >= T_PAT[0]:
            for tp in T_PAT:
                if t >= tp:
                    wob += 0.05 * math.exp(-(t - tp) * 7) * math.sin((t - tp) * 28)
        return (r, r * 0.9, 0.0, wob, 0.0)
    if t >= T_BOOM:
        return None
    rx, ry = 200.0, 156.0
    crack = 0.0
    wob = 0.0
    for k, tp in enumerate(PUMPS30):
        if t >= tp:
            q = eback(seg(t, tp, tp + 0.22))
            rx += 9 * q
            ry += 5 * q
            wob = 0.06 * math.exp(-(t - tp) * 6) * math.sin((t - tp) * 26)
            if k >= 1:
                crack = max(crack, seg(t, tp, tp + 0.2) * (0.6 if k == 1 else 1.0))
    if t >= PUMPS30[2]:
        wob += 0.04 * seg(t, PUMPS30[2], T_BOOM) * math.sin(t * 90)
    return (rx, ry, 0.0, wob, crack)


def g_pump_top(t):
    s = g_pump_size(t)
    if not s:
        return PY - 28
    return PY - 2 * s[1] * (1 - s[3] * 0.8)


# ---------------------------------------------------------------- characters
def g_state(t):
    d = day(t)
    g = {"x": GX, "y": GY0, "ex": "grumpy", "look": (0.6, 0.3), "rot": 0.0, "sx": 1.0, "sy": 1.0, "red": 0.0,
         "rh": None, "lh": None, "kind": None, "hold": None, "goo": 0.0, "sit": False}
    x, y = GX, GY0
    def rest():
        g["rh"] = (g["x"] + 108, g["y"] + 78)
        g["lh"] = (g["x"] - 108, g["y"] + 78)
    if d == 0:
        if t < T_SLAM:
            g["sy"], g["sx"] = 0.93, 1.04
            g["y"] = GY0 + 6
            g["rh"] = (GP - 60, PY - 210 + 6 * math.sin(t * 20))
            g["lh"] = (x - 108, GY0 + 80)
            g["hold"] = ("seed", g["rh"])
            g["look"] = (0.8, 0.5)
        elif t < T_CAN0:
            g["sx"], g["sy"] = squash(t, T_SLAM, 0.3, 0.18)
            pat = abs(math.sin((t - T_SLAM) * 24)) if t > T_SLAM + 0.05 else 0
            g["rh"] = (GP - 40 + 10 * math.sin(t * 30), PY - 34 - 18 * pat)
            g["lh"] = (x - 108, GY0 + 80)
            g["look"] = (0.8, 0.6)
        elif t < T_CAN1 + 0.05:
            # lift big can, pour
            lift = eio(seg(t, T_CAN0, T_POUR0))
            down = eio(seg(t, T_POUR1, T_CAN1))
            p0 = (GP - 120, PY - 120)
            p1 = (GP - 70, PY - 230)
            hx, hy = lerp2(lerp2(p0, p1, lift), p0, down)
            g["rh"] = (hx, hy)
            tilt = 38 * eio(seg(t, T_POUR0 - 0.05, T_POUR0 + 0.12)) * (1 - eio(seg(t, T_POUR1 - 0.05, T_POUR1 + 0.08)))
            g["hold"] = ("bigcan", (hx, hy, tilt))
            g["lh"] = (x - 108, GY0 + 80)
            g["look"] = (0.8, 0.4) if t < 1.3 else (1, 0)
            g["ex"] = "grumpy" if t < 1.3 else "smug"
            g["y"] = GY0 - 6 * lift * (1 - down)
        elif t < T_LAUGH1 + 0.05:
            q = seg(t, T_LAUGH0, T_LAUGH1)
            g["kind"] = "laugh"
            g["y"] = GY0 - 10 * abs(math.sin(t * 22)) * (1 if t >= T_LAUGH0 else 0)
            g["rh"] = (x + 165, g["y"] - 20 + 6 * math.sin(t * 22))
            g["lh"] = (x - 70, g["y"] + 96)
            g["look"] = (1, 0)
            g["rot"] = 4 * math.sin(t * 22) if t >= T_LAUGH0 else 0
        elif t < T_CROSS:
            rest()
            g["look"] = (1, 0.6)
            g["ex"] = "suspicious" if t > T_Q1 else "grumpy"
        else:
            tap = abs(math.sin((t - T_CROSS) * 9))
            g["y"] = GY0 - 4 * tap
            g["rh"] = (x - 34, GY0 + 62)
            g["lh"] = (x + 34, GY0 + 56)
            g["look"] = (0.6, 0.5)
            g["rot"] = 2 * math.sin((t - T_CROSS) * 9)
        return g
    if d == 1:
        if t < T_ANGRY7:
            rest()
            g["look"] = (1, 0.2)
            g["ex"] = "suspicious" if t > 4.6 else "grumpy"
        elif t < T_SACK0:
            rest()
            g["look"] = (1, 0.2)
            g["ex"] = "angry" if t < T_IDEA7 else "smug"
            g["red"] = 0.35 * seg(t, T_ANGRY7, T_ANGRY7 + 0.15) * (1 - seg(t, T_IDEA7, T_IDEA7 + 0.1))
        elif t < T_TOSS + 0.3:
            # drag sack from the left, heave it up, pour
            g["ex"] = "smug"
            g["look"] = (-1, 0) if t < T_SACK0 + 0.18 else (0.8, 0.2)
            g["x"] = GX + 30 * eio(seg(t, T_SACK0 + 0.2, T_SACK1))
            sx_, sy_ = sack_pos(t)
            g["rh"] = (sx_ + 50, sy_ + 30)
            g["lh"] = (sx_ - 50, sy_ + 30)
            if t >= T_TOSS:
                rest()
            g["y"] = GY0 - 8 * math.sin(math.pi * seg(t, T_SACK0 + 0.15, T_SACK1))
        elif t < T_VINE1 + 0.1:
            j = math.sin(math.pi * seg(t, T_VINE0, T_VINE0 + 0.35))
            g["x"] = GX + 30 - 30 * eio(seg(t, T_VINE0, T_VINE0 + 0.3))
            g["y"] = GY0 - 50 * j
            g["ex"] = "shock"
            g["look"] = (0.7, -0.6)
            g["rh"] = (g["x"] + 140, g["y"] - 60)
            g["lh"] = (g["x"] - 140, g["y"] - 60)
        else:
            g["ex"] = "smug"
            g["rh"] = (x + 118, GY0 + 34)
            g["lh"] = (x - 118, GY0 + 34)
            g["look"] = (1, 0)
            if 7.6 < t < 8.0:
                g["kind"] = "laugh"
                g["y"] = GY0 - 6 * abs(math.sin(t * 20))
        return g
    if d == 2:
        rx = g_pump_size(t)[0]
        push = max(0.0, rx - 72) * 1.0
        g["x"] = GX - push
        x = g["x"]
        if t < T_ANGRY14:
            rest()
            lk = [(8.4, 0.6), (8.72, 1.0), (9.02, 0.6), (9.28, 1.0)]
            lx = 0.6
            for tk, v in lk:
                if t >= tk:
                    lx = v
            g["look"] = (lx, 0.5 if lx < 0.9 else 0.1)
        elif t < T_PUMPIN0:
            rest()
            g["ex"] = "angry" if t < T_IDEA14 else "suspicious"
            g["red"] = 0.4 * seg(t, T_ANGRY14, T_ANGRY14 + 0.15) * (1 - seg(t, T_IDEA14, T_IDEA14 + 0.1))
            if t >= T_IDEA14 + 0.05:
                g["look"] = (-1, 0) if (t - T_IDEA14) % 0.3 < 0.15 else (1, 0)
            else:
                g["look"] = (1, 0.1)
            if t < T_IDEA14:
                g["y"] = GY0 - 3 * abs(math.sin(t * 30))
        elif t < T_UNPLUG + 0.15:
            g["ex"] = "smug"
            g["look"] = (0.6, 0.3)
            px, hy = pump_state14(t)
            hd = handle_down(t, PUMPS14)
            g["y"] = GY0 + 18 * hd
            g["sy"] = 1 - 0.06 * hd
            g["sx"] = 1 + 0.04 * hd
            if t < T_PUMPIN1:
                g["lh"] = (px - 20, hy + 6)
                g["rh"] = (x + 108, GY0 + 78)
            elif t < PUMPS14[0] - 0.1:
                g["lh"] = (px - 40, hy)
                pl = seg(t, T_PUMPIN1, T_PLUG)
                g["rh"] = lerp2((x + 108, GY0 + 60), (GP - 20, g_pump_top(t) + 10), eio(pl)) if t < T_PLUG + 0.05 else (px + 40, hy)
            else:
                g["lh"] = (px - 40, hy)
                g["rh"] = (px + 40, hy)
                g["ex"] = "angry" if hd > 0.5 else "smug"
            if t >= T_UNPLUG - 0.05:
                g["rh"] = (GP - rx + 30, PY - rx * 1.2)
        else:
            g["ex"] = "smug"
            g["look"] = (1, 0)
            g["lh"] = (x - 108, GY0 + 78)
            pt = 0
            for tp in T_PAT:
                if tp <= t < tp + 0.2:
                    pt = math.sin(math.pi * (t - tp) / 0.2)
            g["rh"] = (GP - rx * 0.75 + 8, PY - rx * 1.25 - 16 * pt)
        return g
    # DAY 30
    if t < T_BOOM:
        top = g_pump_top(t)
        g["x"] = GP - 40
        g["y"] = top - GR * 0.93
        x, y = g["x"], g["y"]
        hd = handle_down(t, PUMPS30)
        g["y"] += 12 * hd
        g["sy"] = 1 - 0.05 * hd
        _, hy = pump30(t)
        hx = GP + 95
        if t < 15.15:
            g["ex"] = "smug"
            g["look"] = (0, 0)
            fl = math.sin(t * 9) * 8
            g["rh"] = (x + 150, y - 100 + fl)
            g["lh"] = (x - 150, y - 100 - fl)
            g["kind"] = "laugh" if 14.75 < t < 15.1 else None
        elif t < PUMPS30[1] + 0.25 or (PUMPS30[2] - 0.15 <= t):
            g["ex"] = "smug" if hd < 0.4 else "angry"
            g["look"] = (1, 0.3)
            g["rh"] = (hx + 40, hy)
            g["lh"] = (hx - 40, hy)
        else:
            sh = eio(seg(t, PUMPS30[1] + 0.25, PUMPS30[1] + 0.45)) * (1 - eio(seg(t, PUMPS30[2] - 0.35, PUMPS30[2] - 0.15)))
            g["ex"] = "smug"
            g["look"] = (1, 0)
            g["rh"] = lerp2((hx + 40, hy), (x + 150, y - 50), sh)
            g["lh"] = lerp2((hx - 40, hy), (x - 150, y - 50), sh)
            g["rot"] = -6 * sh
        return g
    # boom -> fly -> land in the goo
    g["goo"] = 1.0
    if t < T_LAND:
        q = seg(t, T_BOOM, T_LAND)
        top0 = PY - 2 * 171 - GR * 0.93
        gx, gy = arc(q, (GP - 40, top0), (GP - 20, PY - GR * 0.6), 120)
        g["x"], g["y"] = gx, gy
        g["rot"] = -400 * q
        g["ex"] = "shock"
        g["rh"] = (gx + 140, gy - 70)
        g["lh"] = (gx - 140, gy - 70)
        return g
    g["sit"] = True
    sq = seg(t, T_LAND, T_LAND + 0.35)
    g["sy"] = lerp(0.55, 0.88, eback(sq))
    g["sx"] = lerp(1.45, 1.08, eback(sq))
    g["x"] = GP - 20
    g["y"] = PY - GR * g["sy"]
    g["rh"] = (g["x"] + 120, PY - 20)
    g["lh"] = (g["x"] - 120, PY - 20)
    g["look"] = (0, 0.4)
    g["ex"] = "grumpy"
    if t >= T_RUMBLE:
        g["look"] = (1, 0.1)
        g["ex"] = "suspicious"
    if t >= T_POP + 0.05:
        g["ex"] = "shock"
        g["look"] = (0.8, -0.8)
    if t >= T_SEED - 0.2:
        g["ex"] = "grumpy"
        g["look"] = (0, 0.2) if t > T_SEED + 0.5 else (-0.2, 0.8)
    return g


def handle_down(t, pumps):
    hd = 0.0
    for tp in pumps:
        if tp - 0.14 <= t < tp + 0.28:
            if t < tp:
                hd = max(hd, eio(seg(t, tp - 0.14, tp)))
            else:
                hd = max(hd, 1 - eio(seg(t, tp, tp + 0.28)))
    return hd


def pump_state14(t):
    """(x, handle_y) of the DAY-14 pump."""
    rx = g_pump_size(t)[0]
    push = max(0.0, rx - 72) * 1.0
    gx = GX - push
    slide = eout(seg(t, T_PUMPIN0, T_PUMPIN1))
    px = lerp(gx - 160, gx + 100, slide)
    _, (hx, hy) = pump(px, PY, handle_down(t, PUMPS14))
    return px, hy


def pump30(t):
    s = g_pump_size(t)
    rx, ry = (s[0], s[1]) if s else (227, 171)
    cy = PY - ry
    dx = 95
    by = cy - ry * math.sqrt(max(0.0, 1 - (dx / rx) ** 2)) + 10
    _, (hx, hy) = pump(GP + dx, by, handle_down(t, PUMPS30), 0.85)
    return by, hy


def sack_pos(t):
    if t < T_SACK0 + 0.18:
        return (GX - 220, PY - 70)
    if t < T_SACK1:
        q = eio(seg(t, T_SACK0 + 0.18, T_SACK1))
        return arc(q, (GX - 220, PY - 70), (GP - 30, PY - 270), 120)
    if t < T_TOSS:
        return (GP - 30 + 4 * math.sin(t * 30), PY - 270)
    q = seg(t, T_TOSS, T_TOSS + 0.35)
    return arc(q, (GP - 30, PY - 270), (GX - 420, PY - 300), 280)


def n_state(t):
    d = day(t)
    n = {"x": NX, "y": NY0, "ex": "happy", "face": None, "look": (-0.6, 0.3), "rot": 0.0, "sx": 1.0, "sy": 1.0,
         "lh": None, "rh": None, "hold": None, "goo": 0.0, "behind": False}
    def rest():
        n["lh"] = (n["x"] - 92, n["y"] + 66)
        n["rh"] = (n["x"] + 92, n["y"] + 66)
    if d == 0:
        if t < T_SLAM:
            n["sy"], n["sx"] = 0.93, 1.04
            n["y"] = NY0 + 6
            n["lh"] = (NPX + 60, PY - 200 + 6 * math.sin(t * 20 + 1))
            n["rh"] = (NX + 92, NY0 + 66)
            n["hold"] = ("seed", n["lh"])
            n["look"] = (-0.8, 0.5)
        elif t < T_TINY0:
            n["sx"], n["sy"] = squash(t, T_SLAM, 0.3, 0.18)
            pat = abs(math.sin((t - T_SLAM) * 24 + 0.6)) if T_SLAM + 0.05 < t < T_CAN0 else 0
            n["lh"] = (NPX + 40 + 8 * math.sin(t * 30), PY - 34 - 16 * pat)
            n["rh"] = (NX + 92, NY0 + 66)
            n["look"] = (-0.8, 0.6) if t < T_CAN0 else (-1, -0.2)
        elif t < T_LAUGH0:
            lift = eio(seg(t, T_TINY0, T_TILT0))
            hx, hy = lerp2((NX - 60, NY0 + 80), (NPX + 70, PY - 150), lift)
            tilt = -40 * eio(seg(t, T_TILT0, T_TILT0 + 0.12))
            n["lh"] = (hx, hy)
            n["hold"] = ("tinycan", (hx, hy, tilt))
            n["rh"] = (NX + 92, NY0 + 66)
            n["look"] = (-0.8, 0.5)
            n["face"] = "focus"
        elif t < T_R1_UP:
            down = eio(seg(t, T_LAUGH0, T_LAUGH0 + 0.2))
            hx, hy = lerp2((NPX + 70, PY - 150), (NX - 70, NY0 + 80), down)
            n["lh"] = (hx, hy)
            n["hold"] = ("tinycan", (hx, hy, -40 * (1 - down)))
            n["rh"] = (NX + 92, NY0 + 66)
            n["look"] = (-1, 0)
            n["face"] = "frown"
        elif t < T_CROSS:
            rest()
            n["hold"] = ("tinycan", (n["lh"][0], n["lh"][1], 0))
            n["look"] = (-1, 0.6)
            n["ex"] = "wow" if t < T_R1_UP + 0.35 else "happy"
        else:
            n["rot"] = 7 * math.sin((t - T_CROSS) * 7)
            n["ex"] = "joy"
            n["lh"] = (NX - 40, NY0 + 74)
            n["rh"] = (NX + 40, NY0 + 74)
        return n
    if d == 1:
        if t < 5.4:
            lean = eio(seg(t, 4.2, 4.45)) * (1 - eio(seg(t, 4.95, 5.25)))
            n["x"] = NX - 40 * lean
            n["rot"] = -18 * lean
            n["y"] = NY0 + 8 * lean
            if t < T_KISS - 0.12:
                n["face"] = "look"
                n["look"] = (-0.8, 0.6)
                rest()
            elif t < T_KISS + 0.3:
                n["face"] = "kiss"
                n["lh"] = (n["x"] - 80, n["y"] + 40)
                n["rh"] = (n["x"] + 60, n["y"] + 80)
            else:
                n["ex"] = "joy"
                rest()
        elif t < T_VINE0:
            rest()
            n["face"] = "look"
            n["look"] = (-1, -0.1)
            if t > 6.0:
                n["face"] = None
                n["ex"] = "uhoh"
        elif t < 7.55:
            rest()
            n["ex"] = "wow"
            n["look"] = (-1, -0.5)
            n["y"] = NY0 - 30 * math.sin(math.pi * seg(t, T_VINE0 + 0.05, T_VINE0 + 0.35))
        else:
            n["face"] = "determined"
            n["look"] = (-0.8, 0.6)
            p = abs(math.sin((t - 7.55) * 10)) if t < 8.1 else 0
            n["lh"] = (NPX + 50, PY - 60 - 14 * p)
            n["rh"] = (NX + 92, NY0 + 66)
        return n
    if d == 2:
        if t < 9.3:
            n["x"] = NX - 30
            n["rot"] = -12
            n["ex"] = "joy"
            n["lh"] = (NPX + 10, PY - 120)
            n["rh"] = (NPX + 60, PY - 40)
            n["y"] = NY0 + 4
        elif t < PUMPS14[0] + 0.25:
            n["x"] = NX - 10
            n["face"] = "look"
            n["look"] = (-0.8, 0.5)
            a = (t - 9.3) * 9
            n["lh"] = (NPX + 50 + 22 * math.cos(a), PY - 90 + 18 * math.sin(a))
            n["rh"] = (n["x"] + 92, n["y"] + 66)
            if t >= PUMPS14[0] - 0.05:
                n["face"] = None
                n["look"] = (-1, 0)
        elif t < PUMPS14[2] - 0.1:
            rest()
            n["look"] = (-1, -0.1)
            n["ex"] = "happy"
            n["face"] = "look"
        elif t < T_UNPLUG + 0.1:
            rest()
            n["ex"] = "wow"
            n["look"] = (-1, -0.4)
            n["lh"] = (n["x"] - 80, n["y"] - 70)
            n["rh"] = (n["x"] + 80, n["y"] - 70)
        else:
            n["face"] = "frown"
            n["look"] = (-1, 0)
            n["lh"] = (n["x"] - 30, n["y"] + 60)
            n["rh"] = (n["x"] + 30, n["y"] + 58)
        return n
    # DAY 30
    if t < PUMPS30[0] + 0.15:
        rest()
        n["face"] = "look"
        n["look"] = (-1, -0.6)
        if 14.95 < t < 15.45:
            c = abs(math.sin((t - 14.95) * 16))
            n["lh"] = (n["x"] - 20 - 20 * c, n["y"] + 30)
            n["rh"] = (n["x"] + 20 + 20 * c, n["y"] + 30)
            n["ex"] = "joy"
            n["face"] = None
    elif t < PUMPS30[1] + 0.15:
        n["face"] = "uhoh"
        n["look"] = (-1, -0.5)
        w = math.sin((t - PUMPS30[0]) * 24)
        n["lh"] = (n["x"] - 100 + 20 * w, n["y"] - 60)
        n["rh"] = (n["x"] + 100 + 20 * w, n["y"] - 60)
        n["rot"] = 6 * math.sin((t - PUMPS30[0]) * 12)
    elif t < 18.25:
        q = eio(seg(t, PUMPS30[1] + 0.15, PUMPS30[1] + 0.45))
        n["behind"] = q > 0.5
        n["x"] = lerp(NX, NPX + 25, q)
        hide = PY - 196
        if t >= T_BOOM:
            hide = PY - 196 + 90 * math.sin(math.pi * seg(t, T_BOOM, 18.2))
        n["y"] = lerp(NY0, hide, q) - 50 * math.sin(math.pi * q)
        n["face"] = "peek"
        n["look"] = (-1, 0.3)
        if t >= T_BOOM:
            n["goo"] = seg(t, T_BOOM, T_BOOM + 0.2)
    else:
        n["goo"] = 1.0
        q = eio(seg(t, 18.25, 18.6))
        n["behind"] = q < 0.5
        n["x"] = lerp(NPX + 25, NX, q)
        n["y"] = lerp(PY - 196, NY0, q) - 60 * math.sin(math.pi * q)
        rest()
        n["face"] = "uhoh"
        n["look"] = (-1, 0)
        if t >= T_RUMBLE:
            n["face"] = "look"
            n["look"] = (-1, 0.4)
        if t >= T_POP:
            n["face"] = None
            n["ex"] = "wow"
            n["look"] = (-1, -0.8)
        if t >= T_LICK:
            n["face"] = "lick" if t < T_LICK + 0.7 else None
            n["ex"] = "joy"
            n["lh"] = (n["x"] - 40, n["y"] + 70)
            n["rh"] = (n["x"] + 40, n["y"] + 70)
    return n


# ---------------------------------------------------------------- face extras
def g_extra(x, y, s, rot, sx, sy, kind, t, red=0.0):
    ink = mix_hex(INK, "#3a0505", red)
    base = mix_hex("#9466e0", "#ff6a52", red)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    if kind == "laugh":
        o.append(cover + f'<path d="M-56 22 q18 -16 36 0 M20 22 q18 -16 36 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -28 Q -44 -20 -16 -8 M72 -28 Q 44 -20 16 -8" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-40 56 Q 0 64 40 56 Q 34 100 0 102 Q -34 100 -40 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-34 60 Q 0 68 34 60 L30 72 Q 0 78 -30 72Z" fill="#fff"/>')
    o.append('</g>')
    return "".join(o)


def goo_on(x, y, r, rot, sx, sy, amt, seed_=0, t=0.0, seed_slide=None):
    if amt <= 0:
        return ""
    k = r / 120
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})" opacity="{min(1, amt*1.5):.2f}">']
    spots = [(-10, -112, 46, 0.9), (60, -84, 26, 0.6), (-84, -50, 22, 0.5), (-50, 52, 18, 0.4), (88, 30, 20, 0.0), (20, 100, 16, 0.0)]
    for i, (dx, dy, rr, dr) in enumerate(spots):
        o.append(splat(dx * k, dy * k, rr * k * amt, seed_ + i, dr * (0.6 + 0.4 * math.sin(t * 2 + i))))
    o.append(pseed(-30 * k, -120 * k, 30, 0.9 * k / 0.9))
    o.append(pseed(70 * k, -70 * k, -40, 0.8))
    if seed_slide is not None:
        sx_, sy_, ang = seed_slide
        o.append(pseed(sx_ * k, sy_ * k, ang, 1.0))
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    blush = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
             '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    if kind == "frown":
        o.append(eyes + blush + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "uhoh":
        o.append(eyes + blush + f'<path d="M-24 -18 l12 -5 M24 -18 l-12 -5" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="15" rx="6" ry="8" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "look":
        o.append(eyes + blush + f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "focus":
        o.append(eyes + blush + f'<path d="M-6 14 q6 3 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M14 18 q6 4 10 -2" fill="#ff6a8a" stroke="{d}" stroke-width="3"/>')
    elif kind == "determined":
        o.append(eyes + blush + f'<path d="M-24 -18 l14 4 M24 -18 l-14 4" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-9 12 q9 7 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "kiss":
        o.append(f'<path d="M-21 -2 q7 -10 14 0 M7 -2 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 '<ellipse cx="-28" cy="10" rx="10" ry="6" fill="#ff7fa0" opacity="0.8"/><ellipse cx="28" cy="10" rx="10" ry="6" fill="#ff7fa0" opacity="0.8"/>'
                 f'<ellipse cx="-4" cy="14" rx="7" ry="6" fill="#e8506a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "peek":
        o.append(eyes + f'<path d="M-24 -18 l12 -5 M24 -18 l-12 -5" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "lick":
        o.append(f'<path d="M-21 -2 q7 -10 14 0 M7 -2 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>' + blush +
                 f'<path d="M-10 12 q10 8 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M6 14 q14 2 18 -10 q4 -6 -4 -8 q-8 6 -16 12Z" fill="#ff6a8a" stroke="{d}" stroke-width="3" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- drawing characters
def draw_grumpo(ctx, g, t, split=False):
    o = []
    hands = []
    gx, gy = g["x"], g["y"]
    d = day(t)
    if not (d == 3 and t < T_BOOM):
        o.append(shadow(gx, PY + 2, 115 * cl(1 - (GY0 - gy) / 500, 0.3, 1.2)))
    o.append(grumpo(ctx, gx, gy, GS, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["kind"]:
        o.append(g_extra(gx, gy, GS, g["rot"], g["sx"], g["sy"], g["kind"], t, g["red"]))
    if g["goo"] > 0:
        ss = None
        if t >= T_SEED - 0.6:
            q = seg(t, T_SEED, T_SEED + 0.5)
            ss = (-38 + 10 * q, 4 + 150 * ein(q), 20 + 140 * q) if q < 1 else None
            if t < T_SEED:
                ss = (-38, 4, 20)
        o.append(goo_on(gx, gy, GR, g["rot"], g["sx"], g["sy"], g["goo"], 3, t, ss))
    ink = mix_hex(INK, "#3a0505", g["red"])
    gfill = mix_hex(GFILL, "#ff6a52", g["red"])
    for key, side in (("rh", 1), ("lh", -1)):
        if g[key] is not None:
            hx, hy = g[key]
            a = math.radians(g["rot"])
            ox, oy = side * 92 * g["sx"], 20 * g["sy"]
            sh = (gx + ox * math.cos(a) - oy * math.sin(a), gy + ox * math.sin(a) + oy * math.cos(a))
            o.append(arm(sh[0], sh[1], hx, hy, ink, 13, 8))
            hands.append(hand(hx, hy, gfill, OL, 16))
    if split:
        return "".join(o), "".join(hands)
    o.extend(hands)
    if g["hold"]:
        kind, p = g["hold"]
        if kind == "seed":
            o.append(seed(p[0], p[1] - 22, 15, 1.1))
        elif kind == "bigcan":
            hx, hy, tilt = p
            o.append(big_can(hx, hy, tilt))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    o = []
    nx, ny = n["x"], n["y"]
    if not n["behind"]:
        o.append(shadow(nx, PY + 2, 95 * cl(1 - (NY0 - ny) / 400, 0.3, 1.2)))
    o.append(nibbo(ctx, nx, ny, NR, n["ex"], rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(nx, ny, NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"]))
    elif n["ex"] in ("happy", "wow", "uhoh", "cool", "nervous") and n["look"] != (0, 0):
        pass
    if n["goo"] > 0:
        k = NR / 120
        a = n["goo"]
        o.append(f'<g transform="translate({nx:.1f} {ny:.1f}) rotate({n["rot"]:.1f})" opacity="{min(1, a*1.5):.2f}">'
                 + splat(14 * k, -104 * k, 40 * k * a, 21, 0.5 + 0.3 * math.sin(t * 2)) + splat(-70 * k, -60 * k, 18 * k * a, 22)
                 + (splat(52 * k, 26 * k, 14 * k * a, 23, 0.4) if not (t >= T_LICK and t < T_LICK + 0.5) else "")
                 + pseed(-6 * k, -118 * k, 50, 0.8) + '</g>')
    for key in ("lh", "rh"):
        if n[key] is not None and not n["behind"]:
            hx, hy = n[key]
            sh = (nx + (70 if key == "rh" else -70) * n["sx"], ny + 10)
            o.append(arm(sh[0], sh[1], hx, hy, NS, 10, 6))
            o.append(hand(hx, hy, NB, NS, 13))
    if n["hold"] and not n["behind"]:
        kind, p = n["hold"]
        if kind == "seed":
            o.append(seed(p[0], p[1] - 20, -15, 1.0))
        elif kind == "tinycan":
            o.append(tiny_can(p[0], p[1], p[2]))
    return "".join(o)


# ---------------------------------------------------------------- environment
def scene_back(t):
    o = ['<rect x="-600" y="-400" width="2400" height="2000" fill="url(#sky2)"/>']
    o.append(sun(920, 980))
    drift = t * 10
    o.append(cloud(260 + drift, 1000, 0.85))
    o.append(cloud(1000 - drift * 0.6, 1100, 0.6))
    o.append(hills(-200, 1300, PY - 120))
    # shed
    o.append(f'<g transform="translate(-60 {PY-150})"><rect x="-90" y="-150" width="180" height="150" fill="#c46a4a" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M-110 -150 L0 -230 L110 -150Z" fill="#7a4a8a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<rect x="-34" y="-100" width="68" height="100" fill="#8a4a32" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="20" cy="-50" r="5" fill="#ffd23a"/><path d="M-80 -130 V-10 M80 -130 V-10" stroke="#a8573a" stroke-width="4"/></g>')
    # sunflowers behind the fence
    for k, (x, h) in enumerate([(1000, 330), (1090, 290), (1170, 350), (-170, 300)]):
        sway = 4 * math.sin(t * 1.5 + k)
        o.append(f'<path d="M{x} {PY-120} Q {x+sway} {PY-120-h/2} {x+sway*2:.1f} {PY-120-h}" fill="none" stroke="{OL}" stroke-width="12"/>'
                 f'<path d="M{x} {PY-120} Q {x+sway} {PY-120-h/2} {x+sway*2:.1f} {PY-120-h}" fill="none" stroke="#5aa947" stroke-width="6"/>')
        cx, cy = x + sway * 2, PY - 120 - h
        petals = "".join(f'<ellipse cx="{cx+30*math.cos(math.radians(a)):.1f}" cy="{cy+30*math.sin(math.radians(a)):.1f}" rx="18" ry="9" fill="#ffd23a" stroke="{OL}" stroke-width="3.5" transform="rotate({a} {cx+30*math.cos(math.radians(a)):.1f} {cy+30*math.sin(math.radians(a)):.1f})"/>' for a in range(0, 360, 30))
        o.append(petals + f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="22" fill="#7a4a1a" stroke="{OL}" stroke-width="4"/>')
    # picket fence
    for x in range(-500, 1700, 70):
        o.append(f'<path d="M{x-24} {PY-10} V{PY-170} L{x} {PY-196} L{x+24} {PY-170} V{PY-10}Z" fill="#fbf4e6" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<rect x="-520" y="{PY-150}" width="2300" height="18" fill="#e9dcc4" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="-520" y="{PY-70}" width="2300" height="18" fill="#e9dcc4" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def contest_board(t):
    x = CX
    top = PY - 360
    fall = 0.0
    if t >= T_BOOM:
        q = seg(t, T_BOOM + 0.05, T_BOOM + 0.55)
        fall = 84 * ein(q) - 8 * math.sin(math.pi * seg(t, T_BOOM + 0.55, T_BOOM + 0.8))
    o = [f'<g transform="rotate({fall:.1f} {x} {PY})">', f'<rect x="{x-11}" y="{top}" width="22" height="{PY-top}" rx="4" fill="#a8703f" stroke="{OL}" stroke-width="5"/>',
         f'<rect x="{x-92}" y="{top-90}" width="184" height="120" rx="14" fill="#f6e2b8" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x-80}" y="{top-78}" width="160" height="96" rx="10" fill="none" stroke="#c99a5b" stroke-width="4"/>']
    # pumpkin icon + crown
    o.append(pumpkin(x - 22, top + 6, 40, 34, shine=False))
    o.append(f'<path d="M{x-48} {top-76} l8 -26 l12 14 l10 -22 l10 22 l12 -14 l8 26z" fill="#ffd23a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    o.append(f'<path d="M{x+40} {top-10} v-56 M{x+26} {top-50} l14 -16 l14 16" fill="none" stroke="#3a7a2a" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<circle cx="{x}" cy="{top+44}" r="5" fill="#5a5f6a"/>')
    if day(t) < 3:
        o.append(rosette(x, top + 64, 0.85, 4 * math.sin(t * 2)))
    o.append('</g>')
    return "".join(o)


def underground(t):
    o = []
    # burrow tunnel + chamber
    d = f"M{TUN[0][0]} {TUN[0][1]} C {TUN[1][0]} {TUN[1][1]}, {TUN[2][0]} {TUN[2][1]}, {TUN[3][0]} {TUN[3][1]}"
    o.append(f'<path d="M{HX} {PY-4} V{PY+40}" stroke="#2a1608" stroke-width="80" stroke-linecap="round"/>')
    o.append(f'<path d="{d}" fill="none" stroke="#2a1608" stroke-width="84" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{CHAMBER[0]}" cy="{CHAMBER[1]}" rx="130" ry="82" fill="#3e2414" stroke="#2a1608" stroke-width="8"/>')
    o.append(f'<path d="{d}" fill="none" stroke="#4a2c18" stroke-width="66" stroke-linecap="round"/>')
    o.append(f'<path d="M{HX} {PY+4} V{PY+40}" stroke="#4a2c18" stroke-width="62" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{CHAMBER[0]}" cy="{CHAMBER[1]}" rx="122" ry="74" fill="#4a2c18"/>')
    # straw bed + tiny lamp
    o.append(f'<path d="M{CHAMBER[0]-90} {CHAMBER[1]+60} Q {CHAMBER[0]-20} {CHAMBER[1]+30} {CHAMBER[0]+70} {CHAMBER[1]+58} Q {CHAMBER[0]} {CHAMBER[1]+78} {CHAMBER[0]-90} {CHAMBER[1]+60}Z" fill="#e8c46a" stroke="{OL}" stroke-width="4"/>')
    o.append(''.join(f'<path d="M{CHAMBER[0]-70+k*18} {CHAMBER[1]+56} l{6-k%3*6} -12" stroke="#c89a3a" stroke-width="3"/>' for k in range(8)))
    o.append(f'<circle cx="{CHAMBER[0]+86}" cy="{CHAMBER[1]-20}" r="26" fill="#fff3a0" opacity="0.35"/><circle cx="{CHAMBER[0]+86}" cy="{CHAMBER[1]-20}" r="10" fill="#ffe36a" stroke="{OL}" stroke-width="3"/>')
    # rocks + worm
    for (x, y, rx, ry) in [(140, 1760, 40, 24), (380, 1960, 52, 30), (1000, 1700, 36, 22), (60, 2040, 30, 18)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    wx = 300 + 20 * math.sin(t * 1.3)
    o.append(f'<path d="M{wx:.0f} 1700 q 14 -12 28 0 q 14 12 28 0 q 14 -12 28 0" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M{wx:.0f} 1700 q 14 -12 28 0 q 14 12 28 0 q 14 -12 28 0" fill="none" stroke="#ff9ab4" stroke-width="9" stroke-linecap="round"/>'
             f'<circle cx="{wx+80:.0f}" cy="1698" r="2.5" fill="{OL}"/>')
    # roots under the plots
    for x0 in (GP, NPX):
        o.append(f'<path d="M{x0} {PY+40} q -10 40 -30 70 M{x0} {PY+40} q 14 50 34 80 M{x0} {PY+40} v60" fill="none" stroke="#e8d8b0" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
    return "".join(o)


def hole_front():
    return (f'<ellipse cx="{HX}" cy="{PY+2}" rx="52" ry="14" fill="#2a1608" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{HX-60} {PY+4} Q {HX} {PY+26} {HX+60} {PY+4}" fill="#7a4a2a" stroke="{OL}" stroke-width="5"/>')


# ---------------------------------------------------------------- boom chunks
CHUNKS = [((60, 1240), 160, 0), ((240, 1460), 120, 1), ((700, 1330), 200, 2), ((900, 1430), 140, 3), ((-80, PY - 10), 90, 4),
          ((1050, PY - 10), 160, 5), ((520, PY - 6), 120, 6), ((330, 1330), 260, 7), ((820, 1250), 220, 8)]


def chunks(t):
    if t < T_BOOM:
        return "", ""
    o, s = [], []
    for k, (tgt, h, sd) in enumerate(CHUNKS):
        q = seg(t, T_BOOM, T_BOOM + 0.35 + 0.05 * (k % 3))
        src = (GP + 40 * math.cos(k), PY - 170 + 40 * math.sin(k * 2))
        if q < 1:
            x, y = arc(eout(q), src, tgt, h)
            o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({500*q*(1 if k%2 else -1):.0f})">'
                     f'<path d="M-26 -14 Q 0 -30 28 -12 Q 20 18 -20 16Z" fill="#ff9a2a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                     f'<path d="M-20 10 Q 0 4 20 8" fill="none" stroke="#ffd08a" stroke-width="5"/></g>')
        else:
            s.append(splat(tgt[0], tgt[1], 30 + 10 * (k % 3), sd, 0.5 if k % 2 else 0.0))
    return "".join(o), "".join(s)


def flying_pump(t):
    if t < T_BOOM or t > T_BOOM + 0.8:
        return ""
    q = seg(t, T_BOOM, T_BOOM + 0.8)
    x, y = arc(q, (GP + 95, PY - 330), (-300, 900), 300)
    sv, _ = pump(0, 95, 0, 0.85)
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({-720*q:.0f})">{sv}</g>'


def rosette_pos(t):
    """(x, y, rot, scale)"""
    if day(t) < 3:
        return None
    if t < T_BOOM:
        s = g_pump_size(t)
        rx, ry = s[0], s[1]
        return (GP + rx * 0.42, PY - ry * 1.05, -8, 1.0)
    if t < T_BOOM + 0.4:
        q = eout(seg(t, T_BOOM, T_BOOM + 0.4))
        return (lerp(GP + 80, 520, q), lerp(PY - 150, 1080, q), 360 * q, 1.0)
    if t < T_ROS_LAND:
        q = seg(t, T_BOOM + 0.4, T_ROS_LAND)
        y = lerp(1080, carrot_top(t) + 120 if t >= T_POP else 1240, eio(q))
        x = lerp(520, CX - 8, eio(q)) + 60 * math.sin(q * 9) * (1 - q)
        return (x, y, 28 * math.sin(q * 9) * (1 - q), 1.0)
    return (CX - 8, carrot_top(t) + 120, -6 + 4 * math.sin(t * 3), 1.0)


# ---------------------------------------------------------------- camera
CK = [(0.0, (561, 1282, 1.33)), (1.0, (561, 1282, 1.33)), (2.25, (570, 1282, 1.36)),
      (2.55, (600, 1300, 1.6)), (3.3, (600, 1300, 1.6)), (3.75, (561, 1282, 1.33)), (4.2, (561, 1282, 1.33)),
      (4.3, (690, 1290, 1.5)), (4.95, (690, 1290, 1.5)), (5.35, (470, 1280, 1.45)), (6.55, (455, 1270, 1.45)),
      (7.2, (480, 1275, 1.4)), (7.7, (561, 1282, 1.33)), (8.4, (561, 1282, 1.33)),
      (8.95, (561, 1282, 1.33)), (9.5, (430, 1290, 1.5)), (10.3, (410, 1285, 1.48)), (10.9, (510, 1282, 1.36)),
      (12.6, (510, 1282, 1.34)), (13.1, (600, 1300, 1.55)), (13.9, (600, 1300, 1.55)), (14.4, (561, 1282, 1.33)),
      (14.6, (561, 1250, 1.3)), (15.3, (561, 1250, 1.32)), (17.1, (545, 1248, 1.34)), (17.6, (561, 1265, 1.3)),
      (18.6, (575, 1280, 1.32)), (20.0, (580, 1278, 1.33)), (20.6, (575, 1275, 1.32)), (21.6, (585, 1285, 1.36)),
      (DUR, (585, 1290, 1.4))]
SHAKES = [(T_SLAM, 5, 0.2), (T_VINE0, 6, 0.3), (T_POPK, 4, 0.2), (T_BOOM, 26, 0.7), (T_LAND, 8, 0.3),
          (T_RUMBLE, 4, T_POP - T_RUMBLE), (T_POP, 12, 0.4), (T_CARROT1, 6, 0.3)] + [(p, 3, 0.15) for p in PUMPS30]


def camera(t):
    # hard cuts at time skips
    ks = CK
    k0 = ks[0]
    cx, cy, z = ks[-1][1]
    for k1 in ks[1:]:
        if t <= k1[0]:
            p = eio(seg(t, k0[0], k1[0]))
            a, b = k0[1], k1[1]
            cx, cy, z = lerp(a[0], b[0], p), lerp(a[1], b[1], p), lerp(a[2], b[2], p)
            break
        k0 = k1
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


def skip_fx(t):
    o = []
    for s in SKIPS:
        if s - 0.32 <= t < s + 0.28:
            q = seg(t, s - 0.32, s + 0.28)
            a = 0.85 * math.sin(math.pi * q)
            o.append(f'<rect width="{W}" height="{H}" fill="#151a3e" opacity="{a:.2f}"/>')
            for k in range(14):
                x = 80 + 920 * h01(k, int(s * 10))
                y = 700 + 1100 * h01(k, int(s * 10) + 1)
                o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3+4*h01(k,5):.1f}" fill="#fff6c8" opacity="{a:.2f}"/>')
            # moon sweeping across
            mx = lerp(-100, W + 100, q)
            my = 860 - 160 * math.sin(math.pi * q)
            o.append(f'<g opacity="{min(1, a*1.4):.2f}"><circle cx="{mx:.0f}" cy="{my:.0f}" r="60" fill="#fff6c8"/>'
                     f'<circle cx="{mx+26:.0f}" cy="{my-14:.0f}" r="52" fill="#151a3e"/></g>')
    return "".join(o)


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    d = day(t)
    g = g_state(t)
    n = n_state(t)
    r = rabbit_state(t)
    L = [scene_back(t), contest_board(t)]
    L.append(ground_strip(-200, 1300, PY + 24))
    L.append(underground(t))
    L.append(draw_carrot(t, "under"))
    if r["mode"] in ("chamber", "tunnel"):
        L.append(draw_rabbit(ctx, r))
    # plots
    L.append(mound(GP))
    L.append(mound(NPX))
    if d == 0:
        L.append(wet(GP, seg(t, T_POUR0 + 0.2, T_POUR1)))
        for k, dt in enumerate(DRIPS):
            L.append(f'<ellipse cx="{NPX + 6*k - 6}" cy="{PY-24}" rx="{8*seg(t, dt+0.18, dt+0.3):.1f}" ry="3" fill="#4a2a18" opacity="0.7"/>' if t > dt + 0.18 else "")
    else:
        L.append(wet(GP, 0.5))
    # Grumpo's plant
    gs = g_pump_size(t)
    if d == 1:
        if t < T_VINE0:
            L.append(sprout(GP, 46, 2, 4 * math.sin(t * 2)))
        else:
            h = 240 * eback(seg(t, T_VINE0, T_VINE1))
            L.append(vine_tall(GP + 30, h, t))
            if gs:
                L.append(pumpkin(GP - 30, PY - 22, gs[0], gs[1], green=gs[2]))
        L.append(granules(GP - 20, PY - 290, GP, PY - 40, t, seg(t, T_FERT0, T_FERT0 + 0.1) * (1 - seg(t, T_FERT1 - 0.1, T_FERT1))))
    elif d == 2:
        L.append(ground_vines(GP, 1.0, t))
        L.append(pumpkin(GP, PY - 18, gs[0], gs[1], wob=gs[3]))
    elif d == 3:
        L.append(ground_vines(GP, 1.4, t, wilt=seg(t, T_BOOM, T_BOOM + 0.5)))
        if gs:
            L.append(pumpkin(GP, PY - 10, gs[0], gs[1], wob=gs[3], crack=gs[4]))
        else:
            # goo puddle + broken stem
            pq = eout(seg(t, T_BOOM, T_BOOM + 0.3))
            L.append(f'<ellipse cx="{GP}" cy="{PY-4}" rx="{250*pq:.0f}" ry="{34*pq:.0f}" fill="#ff8a1f" stroke="#a84a0a" stroke-width="5"/>'
                     f'<ellipse cx="{GP-60}" cy="{PY-12}" rx="{90*pq:.0f}" ry="{9*pq:.0f}" fill="#ffc07a" opacity="0.7"/>')
            for k in range(7):
                L.append(pseed(GP - 200 + k * 64, PY - 8 + 6 * (k % 2), 70 + k * 30, 0.9) if pq > 0.5 else "")
            if t >= T_BOOM + 0.75:
                L.append(f'<g transform="translate({GP+150} {PY-14}) rotate(80)"><path d="M-11 0 Q -14 -26 -2 -40 L12 -36 Q 4 -22 11 0Z" fill="#7a8a32" stroke="{OL}" stroke-width="5" stroke-linejoin="round" transform="scale(1.5)"/></g>')
    # Nibbo's plant
    if d == 1:
        perk = 0.6 + 0.4 * eback(seg(t, T_PERK, T_PERK + 0.3))
        hh = 46 + 12 * eback(seg(t, T_PERK, T_PERK + 0.3))
        L.append(sprout(NPX, hh, 3 if t >= T_PERK else 2, 5 * math.sin(t * 2.4), perk))
    elif d >= 2:
        L.append(ground_vines(NPX, 0.75, t))
    # carrot tuft (above ground) / erupted carrot
    L.append(draw_carrot(t, "over") if d == 3 and t >= T_POP else "")
    if 1 <= d and not (d == 3 and t >= T_POP):
        lv = [0, 0.5, 0.7, 0.75][d]
        if d == 3 and t >= T_RUMBLE:
            lv += 0.05 * math.sin(t * 40)
        L.append(carrot(CX, PY - 4, 0, 0, 3 * math.sin(t * 2) + (6 * math.sin(t * 45) if d == 3 and t >= T_RUMBLE else 0), lv))
    L.append(hole_front())
    if r["mode"] == "surface":
        L.append(draw_rabbit(ctx, r))
    # Nibbo behind his pumpkin?
    nib = draw_nibbo(ctx, n, t)
    if n["behind"]:
        L.append(nib)
    if d >= 2:
        nr = 72 if d == 2 else 84
        wob = 0.0
        if d == 3 and T_BOOM <= t < T_BOOM + 0.6:
            wob = 0.06 * math.sin((t - T_BOOM) * 30) * (1 - seg(t, T_BOOM, T_BOOM + 0.6))
        L.append(pumpkin(NPX, PY - 18, nr * 1.05, nr * 0.95, wob=wob))
        if d == 3 and t >= T_BOOM + 0.3:
            L.append(splat(NPX - 30, PY - 150, 34, 11, 0.6) + splat(NPX + 40, PY - 90, 22, 12))
    # pump (behind Grumpo on day 14; on the pumpkin on day 30)
    pump14 = []
    if d == 2 and T_PUMPIN0 <= t:
        L0 = L
        L = pump14
        px, hy = pump_state14(t)
        sv, _ = pump(px, PY, handle_down(t, PUMPS14))
        if t < T_UNPLUG:
            stem_y = g_pump_top(t) + 6
            if t >= T_PLUG:
                L.append(hose(px + 10, PY - 30, GP - 6, stem_y, 30))
            elif t >= T_PUMPIN1:
                gg = g
                L.append(hose(px + 10, PY - 30, gg["rh"][0], gg["rh"][1], 30))
        if t < T_UNPLUG + 0.3:
            L.append(sv)
        else:
            L.append(f'<g transform="translate({px-40:.1f} {PY}) rotate(-80)">{pump(0, 0, 0)[0]}</g>')
        L = L0
    if d == 3 and t < T_BOOM:
        by, hy = pump30(t)
        sv, _ = pump(GP + 95, by, handle_down(t, PUMPS30), 0.85)
        L.append(hose(GP + 105, by - 20, GP + 4, g_pump_top(t) + 4, -10))
        L.append(sv)
    # sack (behind Grumpo until heaved up)
    sack_svg = ""
    if d == 1 and T_SACK0 - 0.1 <= t < T_TOSS + 0.35:
        sx_, sy_ = sack_pos(t)
        tilt = 0.0
        if t >= T_FERT0 - 0.15:
            tilt = 120 * eio(seg(t, T_FERT0 - 0.15, T_FERT0 + 0.05))
        if t >= T_TOSS:
            tilt = 120 + 600 * seg(t, T_TOSS, T_TOSS + 0.35)
        sack_svg = sack(sx_, sy_, tilt, 0.9, 1.0 if t >= T_FERT0 else 0.0)
    # rosette
    rp = rosette_pos(t)
    ros = rosette(*rp[:2], rp[3], rp[2]) if rp else ""
    if t < T_BOOM:
        L.append(ros)
    L.append(sack_svg if (d == 1 and t < T_SACK0 + 0.25) else "")
    L.append(nib if not n["behind"] else "")
    if pump14:
        gb, gh = draw_grumpo(ctx, g, t, split=True)
        L.append(gb + "".join(pump14) + gh)
    else:
        L.append(draw_grumpo(ctx, g, t))
    L.append(sack_svg if not (d == 1 and t < T_SACK0 + 0.25) else "")
    # water / drips
    if d == 0:
        if T_POUR0 + 0.05 <= t < T_POUR1:
            hx, hy, tilt = g["hold"][1]
            a = math.radians(tilt)
            sx_, sy_ = hx + 126 * math.cos(a) + 8 * math.sin(a), hy + 126 * math.sin(a) - 8 * math.cos(a)
            L.append(water_stream(sx_, sy_, GP + 20, PY - 30, t, 1.0 - 0.3 * seg(t, T_POUR1 - 0.2, T_POUR1)))
        for k, dt in enumerate(DRIPS):
            if dt <= t < dt + 0.2:
                q = seg(t, dt, dt + 0.2)
                L.append(drop(NPX + 18 + 6 * k - 6, lerp(PY - 172, PY - 30, q * q), 0.9))
    # boom
    ch, sp = chunks(t)
    if t >= T_BOOM:
        L.append(sp)
        L.append(ch)
        L.append(flying_pump(t))
        L.append(ros)
    # effects
    L.append(impact(GP - 40, PY - 30, seg(t, T_SLAM, T_SLAM + 0.18), "#fff6a8"))
    L.append(impact(NPX + 40, PY - 30, seg(t, T_SLAM, T_SLAM + 0.18), "#fff6a8"))
    L.append(dust(GP - 40, PY - 20, t, T_SLAM))
    L.append(dust(NPX + 40, PY - 20, t, T_SLAM))
    L.append(heart(NPX + 4, PY - 140, seg(t, T_KISS, T_KISS + 0.8)))
    L.append(star_twinkle(NPX + 30, PY - 130, seg(t, T_PERK, T_PERK + 0.5)))
    L.append(impact(GP, PY - 120, seg(t, T_VINE0, T_VINE0 + 0.25), "#b8ff8a"))
    L.append(impact(GP - 30, PY - 70, seg(t, T_POPK, T_POPK + 0.2), "#ffffff"))
    for tp in PUMPS14:
        rx = g_pump_size(tp + 0.2)[0]
        L.append(impact(GP - rx * 0.5, PY - rx * 1.6, seg(t, tp, tp + 0.18), "#ffffff"))
    L.append(impact(GP - 6, g_pump_top(T_PLUG) + 6, seg(t, T_PLUG, T_PLUG + 0.15), "#ffffff"))
    for tp in PUMPS30:
        L.append(impact(GP - 100, PY - 300, seg(t, tp, tp + 0.18), "#ffffff"))
    L.append(impact(GP, PY - 170, seg(t, T_BOOM, T_BOOM + 0.45), "#ffb040"))
    L.append(impact(GP - 20, PY - 20, seg(t, T_LAND, T_LAND + 0.22), "#ffd08a"))
    L.append(dust(CX, PY - 4, t, T_POP, "#7a4a2a"))
    L.append(dust(CX + 30, PY - 4, t, T_POP + 0.12, "#7a4a2a"))
    if T_POP <= t < T_POP + 0.6:
        q = seg(t, T_POP, T_POP + 0.6)
        for k in range(8):
            ang = math.radians(-160 + k * 20)
            dd = 60 + 260 * q
            L.append(f'<circle cx="{CX + dd*math.cos(ang):.1f}" cy="{PY - 10 + dd*math.sin(ang) + 400*q*q:.1f}" r="{14-6*q:.1f}" fill="#7a4a2a" stroke="{OL}" stroke-width="3"/>')
    L.append(impact(CX, carrot_top(t) + 160, seg(t, T_ROS_LAND, T_ROS_LAND + 0.25), "#fff6a8"))
    L.append(star_twinkle(CX - 60, carrot_top(t) + 100, seg(t, T_ROS_LAND, T_ROS_LAND + 0.6)))
    L.append(impact(CX + 60, carrot_top(t) - 10, seg(t, T_BITE, T_BITE + 0.18), "#ffffff"))
    if T_BITE <= t < T_BITE + 0.5:
        q = seg(t, T_BITE, T_BITE + 0.5)
        for k in range(4):
            L.append(f'<circle cx="{CX + 70 + 40*k*q:.1f}" cy="{carrot_top(t) - 10 + 160*q*q + k*8:.1f}" r="{7:.1f}" fill="#ff8a24" stroke="{OL}" stroke-width="3"/>')
    rr = rabbit_state(T_WINK + 0.1)
    L.append(star_twinkle(rr["x"] + 50, rr["y"] - 140, seg(t, T_WINK, T_WINK + 0.6)))
    # symbols
    L.append(symbol(GX + 30, GY0 - 175, "?", seg(t, T_Q1, T_Q1 + 0.45), "#3a7ad6"))
    L.append(symbol(GX + 10, GY0 - 175, "!", seg(t, T_IDEA7, T_IDEA7 + 0.4), "#3a7ad6"))
    L.append(symbol(GX - 60, GY0 - 175, "!", seg(t, T_IDEA14, T_IDEA14 + 0.4), "#3a7ad6"))
    L.append(symbol(NX, NY0 - 165, "?", seg(t, PUMPS14[0] + 0.1, PUMPS14[0] + 0.55), "#3a7ad6"))
    L.append(symbol(NX - 10, NY0 - 165, "!", seg(t, PUMPS30[0] + 0.12, PUMPS30[0] + 0.5)))
    L.append(symbol(GP + 40, PY - 300, "?", seg(t, T_RUMBLE + 0.1, T_RUMBLE + 0.5), "#3a7ad6"))
    L.append(symbol(NX + 10, NY0 - 165, "?", seg(t, T_RUMBLE + 0.15, T_RUMBLE + 0.55), "#3a7ad6"))
    L.append(symbol(NX - 20, NY0 - 165, "!", seg(t, T_POP + 0.05, T_POP + 0.45)))

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    defs = (DEFS2 + "".join(ctx.defs)
            + '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#1a0f20" stop-opacity="0"/><stop offset="1" stop-color="#1a0f20" stop-opacity="0.32"/></radialGradient>')
    flash = ""
    if T_BOOM <= t < T_BOOM + 0.14:
        flash = f'<rect width="{W}" height="{H}" fill="#fff6dc" opacity="{0.85*(1-seg(t, T_BOOM, T_BOOM+0.14)):.2f}"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{defs}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/>{flash}</svg>')
    di = d
    return overlay(svg, skip_fx(t), hook_title(t + 0.12, "30 days to grow the", "BIGGEST PUMPKIN"),
                   counter(t, f"{DAYS[di]}", "DAY", di + 1, 4, y=468, bump_t=SKIPS[di - 1] if di > 0 else 0.0))


# ---------------------------------------------------------------- sound
def build_sfx():
    tt = 0.0
    while tt < DUR:
        sfx(tt, "tweet", 0.25, 1.0 + 0.1 * (int(tt) % 3))
        tt += 3.1
    # DAY 1
    sfx(0.02, "whoosh", 0.5, 1.3)
    sfx(T_SLAM, "thud", 1.0, 0.9)
    sfx(T_SLAM + 0.01, "thud", 0.7, 1.3)
    sfx(T_SLAM + 0.08, "dig", 0.7, 1.2)
    sfx(T_CAN0 + 0.05, "clank", 0.4, 1.2)
    sfx(T_CAN0 + 0.1, "strain", 0.4, 1.1)
    sfx(T_POUR0 + 0.05, "pour", 0.9, 0.9)
    sfx(T_POUR0 + 0.3, "splash_small", 0.5, 0.9)
    sfx(T_CAN1, "clank", 0.4, 1.0)
    for dt in DRIPS:
        sfx(dt + 0.18, "drip", 0.9, 1.2)
    sfx(T_TINY0 + 0.05, "squeak", 0.3, 1.6)
    sfx(T_LAUGH0, "laugh", 0.9, 0.8)
    sfx(T_LAUGH0 + 0.1, "grumble", 0.3, 0.9)
    sfx(T_R1_UP, "pop", 0.8, 1.4)
    sfx(T_R1_UP + 0.05, "boing", 0.4, 1.8)
    sfx(T_R1_PLANT, "plop", 0.6, 1.6)
    sfx(T_R1_PLANT + 0.1, "tap", 0.6, 1.4)
    sfx(T_R1_PLANT + 0.24, "tap", 0.6, 1.5)
    sfx(T_R1_PLANT + 0.5, "squeak", 0.4, 1.9)
    sfx(T_Q1, "blip", 0.5, 1.0)
    sfx(T_R1_DOWN, "zip", 0.6, 1.4)
    sfx(T_R1_GONE, "tiptoe", 0.4, 1.6)
    sfx(T_CROSS, "tap", 0.4, 0.8)
    sfx(T_CROSS + 0.35, "tap", 0.4, 0.8)
    for s in SKIPS:
        sfx(s - 0.35, "ffwd", 0.8, 1.0)
        sfx(s, "ding", 0.6, 1.5)
    # DAY 7
    sfx(4.3, "rustle", 0.4, 1.4)
    sfx(T_KISS, "kiss", 1.0, 1.0)
    sfx(T_KISS + 0.08, "shine", 0.4, 1.3)
    sfx(T_PERK, "pop", 0.7, 1.6)
    sfx(T_PERK + 0.05, "ding", 0.5, 1.8)
    sfx(T_ANGRY7, "grumble", 0.8, 0.85)
    sfx(T_IDEA7, "ding", 0.6, 1.1)
    sfx(T_SACK0, "drag", 0.7, 0.9)
    sfx(T_SACK0 + 0.25, "strain", 0.6, 0.9)
    sfx(T_SACK1 - 0.05, "thud", 0.5, 1.2)
    sfx(T_FERT0, "pour", 0.9, 1.4)
    sfx(T_FERT0 + 0.1, "shaker", 0.6, 1.0)
    sfx(T_FERT0 + 0.3, "shine", 0.5, 1.0)
    sfx(T_TOSS, "whoosh", 0.7, 1.0)
    sfx(T_TOSS + 0.45, "thud", 0.3, 0.9)
    sfx(T_VINE0, "rise", 0.9, 1.0)
    sfx(T_VINE0 + 0.05, "zoom", 0.6, 1.2)
    sfx(T_VINE0 + 0.1, "rustle", 0.7, 1.0)
    sfx(T_VINE0 + 0.05, "gasp", 0.7, 0.85)
    sfx(T_POPK, "boing", 0.9, 0.8)
    sfx(T_POPK + 0.02, "cork_pop", 0.6, 1.0)
    sfx(6.75, "gasp", 0.5, 1.5)
    sfx(7.62, "laugh", 0.6, 0.8)
    sfx(7.6, "tap", 0.4, 1.4)
    sfx(7.8, "tap", 0.4, 1.5)
    # DAY 14
    sfx(8.5, "squeak", 0.5, 1.8)
    sfx(8.55, "cheer", 0.3, 1.5)
    for tk in (8.72, 9.02, 9.28):
        sfx(tk, "tick", 0.35, 1.2)
    sfx(T_ANGRY14, "grumble", 0.9, 0.8)
    for k in range(5):
        sfx(9.35 + k * 0.28, "squeak", 0.25, 1.9)
    sfx(T_IDEA14, "ding", 0.6, 1.0)
    sfx(T_IDEA14 + 0.1, "sneak", 0.5, 1.0)
    sfx(T_PUMPIN0, "drag", 0.5, 1.2)
    sfx(T_PLUG, "click", 0.9, 1.0)
    for k, tp in enumerate(PUMPS14):
        sfx(tp - 0.12, "pump", 0.9, 1.0 + 0.05 * k)
        sfx(tp + 0.02, "balloon", 0.7, 0.8 + 0.12 * k)
        sfx(tp + 0.05, "creak", 0.35, 1.2 + 0.1 * k)
    sfx(PUMPS14[0] + 0.12, "blip", 0.5, 1.2)
    sfx(PUMPS14[2], "gasp", 0.8, 1.5)
    sfx(T_UNPLUG, "cork_pop", 0.7, 1.4)
    for tp in T_PAT:
        sfx(tp, "tap", 0.8, 0.9)
        sfx(tp + 0.02, "wobble", 0.4, 1.3)
    sfx(T_R2_UP, "pop", 0.7, 1.5)
    sfx(T_R2_UP + 0.25, "whoosh", 0.3, 2.0)
    sfx(T_R2_UP + 0.45, "whoosh", 0.3, 2.0)
    sfx(T_R2_DOWN, "zip", 0.6, 1.4)
    # DAY 30
    sfx(14.7, "cheer", 0.5, 1.0)
    sfx(14.78, "laugh", 0.6, 0.85)
    for k in range(4):
        sfx(14.98 + k * 0.19, "slap", 0.3, 1.6)
    for k, tp in enumerate(PUMPS30):
        sfx(tp - 0.12, "pump", 1.0, 0.95 - 0.05 * k)
        sfx(tp + 0.02, "balloon", 0.8, 0.7 - 0.08 * k)
        sfx(tp + 0.06, "creak", 0.6 + 0.2 * k, 0.9 - 0.1 * k)
    sfx(PUMPS30[0] + 0.12, "alert", 0.5, 1.2)
    sfx(PUMPS30[0] + 0.2, "gasp", 0.6, 1.5)
    sfx(PUMPS30[1] + 0.08, "steam", 0.5, 1.3)
    sfx(PUMPS30[1] + 0.2, "zip", 0.6, 1.5)
    sfx(PUMPS30[1] + 0.45, "innocent_whistle", 0.5, 1.0)
    sfx(PUMPS30[2] + 0.05, "steam", 0.7, 1.0)
    sfx(PUMPS30[2] + 0.08, "strain", 0.5, 0.8)
    sfx(T_BOOM, "goo_boom", 1.0, 1.0)
    sfx(T_BOOM + 0.02, "splat", 0.9, 0.8)
    sfx(T_BOOM + 0.1, "whoosh", 0.6, 0.9)
    sfx(T_BOOM + 0.55, "thud", 0.6, 1.1)
    sfx(T_BOOM + 0.57, "creak", 0.4, 0.9)
    for k in range(6):
        sfx(T_BOOM + 0.32 + k * 0.06, "splat", 0.5, 1.1 + 0.1 * k)
    sfx(T_BOOM + 0.75, "clatter", 0.4, 1.2)
    sfx(T_LAND, "splat", 1.0, 0.7)
    sfx(T_LAND + 0.02, "squish", 0.8, 0.8)
    sfx(T_BOOM + 0.75, "thunk", 0.4, 1.5)
    sfx(18.2, "pop", 0.4, 1.6)
    sfx(18.3, "squish", 0.4, 1.4)
    sfx(T_RUMBLE, "rumble", 1.0, 1.0)
    sfx(T_RUMBLE + 0.1, "blip", 0.4, 1.0)
    sfx(T_RUMBLE + 0.6, "rumble", 0.8, 1.1)
    sfx(T_R3_UP, "pop", 0.8, 1.5)
    sfx(T_GRAB, "rustle", 0.6, 1.4)
    sfx(T_GRAB + 0.05, "strain", 0.8, 1.6)
    sfx(T_GRAB + 0.45, "stretch", 0.6, 1.0)
    sfx(T_POP, "cork_pop", 1.0, 0.6)
    sfx(T_POP + 0.02, "rise", 0.8, 0.8)
    sfx(T_POP + 0.05, "crash_bush", 0.6, 0.8)
    sfx(T_POP + 0.1, "gasp", 0.8, 0.85)
    sfx(T_POP + 0.12, "gasp", 0.6, 1.5)
    sfx(T_CARROT1, "thunk", 0.9, 0.7)
    sfx(T_CARROT1 + 0.02, "boing", 0.5, 0.6)
    sfx(T_ROS_LAND, "ding", 0.9, 1.2)
    sfx(T_ROS_LAND + 0.03, "shine", 0.6, 1.1)
    sfx(T_ROS_LAND + 0.05, "cheer", 0.4, 1.6)
    sfx(T_BITE, "crunch", 1.0, 1.1)
    sfx(T_BITE + 0.3, "munch", 0.6, 1.3)
    sfx(T_LICK, "slurp", 0.9, 1.2)
    sfx(T_SEED, "squish", 0.4, 1.8)
    sfx(T_SEED + 0.5, "tink", 0.5, 1.4)
    sfx(T_SEED + 0.55, "grumble", 0.7, 0.8)
    sfx(T_WINK, "ding", 0.8, 1.3)
    sfx(T_WINK + 0.05, "shine", 0.5, 1.3)
