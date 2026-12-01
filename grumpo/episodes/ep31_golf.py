"""Grumpo & Nibbo — Episode 31: one hole, one pond, one very grumpy golfer (golf course, 60 fps).

Side view of a par-3 hole: tee box on the left, a pond (cross-section, lily pads, reeds) in the middle, the green with
the cup (cross-section) and flag on the right. A duck sleeps on the pond.
  - Nibbo's tiny swing: the ball sails over the pond, rolls… and stops RIGHT on the lip of the cup.
  - Grumpo hip-bumps Nibbo off the tee. Try 1: huge swing, ball goes straight UP… lands on the sleeping duck's head.
    The duck wakes, quacks at him, shakes the ball into the pond (it sinks to the bottom).
  - Try 2: wind test, careful aim… the club HEAD snaps off and flies over the pond (the duck dives); the ball just
    tips off the tee. Nibbo kindly offers his tiny club; Grumpo snatches it, tosses the shaft.
  - Try 3: crouched over the tiny club — a good shot! The duck leaps and catches it in its beak, then drops it in the pond.
  - Final: boiling-mad low whip shot: the ball SKIPS across the water, bonks the duck (dizzy), skips on, rolls over the
    green, hops over Nibbo's ball and drops into the cup. Grumpo: disbelief → victory jump; Nibbo claps; club tossed back.
Structure: A 3 tries + final. Ending: Grumpo wins.
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud, sun, hills, tree
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 21.9
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FLOOR = 1720
WS = FLOOR + 16                  # water surface
P0, P1 = 700, 1420               # pond edges at the surface
POND_B = FLOOR + 200
CUP0, CUP1 = 1784, 1824
CUP_B = FLOOR + 58
CUPX = 1801
POLE_X = 1817
TEE_X = 600
BR = 14                          # ball radius
TEE_BY = FLOOR - 16 - BR         # ball centre on the tee peg
DX = 880                         # duck
GX = 410                         # Grumpo golf stance
GX0 = 225                        # Grumpo waiting spot
NXG = 440                        # Nibbo golf stance
NX0 = 192                        # Nibbo waiting spot
GH = (TEE_X - 22, FLOOR - 30 - 140)   # Grumpo hands with big club
TH = (TEE_X - 22, FLOOR - 30 - 112)   # hands with tiny club
L_BIG, L_TINY = 140, 112

# ---------------------------------------------------------------- timeline
N_B0, N_TOP, N_IMP = 0.10, 0.44, 0.60
NB_LAND, NB_STOP = 1.72, 2.55
NB_XL, NB_XS = 1640, 1770
T_BUMP0, T_BUMP1 = 3.35, 3.80
T_PLACE1 = 4.05
T_WAG0, T_WAG1 = 4.15, 4.85
G1 = (4.85, 5.42, 5.62, 5.76)      # back0, top, hold end, impact
T_B1LAND = 6.90
T_QUACK1, T_QUACK2 = 7.18, 7.52
T_SHAKE0, T_SHAKE1 = 7.85, 8.05
T_B1WATER = 8.22
T_PLACE2 = 8.38
T_LICK0, T_LICK1 = 8.50, 9.15
T_AIM0, T_AIM1 = 9.15, 9.60
G2 = (9.60, 9.95, 9.98, 10.12)
T_HEAD_LAND = 11.10
T_DIVE0, T_DIVE1, T_UP0, T_UP1 = 10.26, 10.40, 10.80, 11.00
T_TIP = 10.68
T_OFFER0, T_OFFER1, T_SNATCH = 10.95, 11.18, 11.48
T_TOSS0, T_TOSS1 = 11.58, 12.10
T_PICK0, T_PICK1 = 11.70, 11.95
T_CROUCH0, T_CROUCH1 = 12.00, 12.28
G3 = (12.32, 12.60, 12.62, 12.80)
T_CATCH = 13.20
T_DLEAP0, T_DLAND = 12.98, 13.46
T_DROP3, T_B3WATER = 14.00, 14.12
T_PLACE4 = 14.62
T_LOW0, T_LOW1 = 14.72, 15.02
G4 = (15.04, 15.24, 15.26, 15.40)
SKIPS = [  # (t, x, y) key points of the final ball (contact points)
    (15.40, TEE_X, TEE_BY),
    (15.55, 770, WS - 6),
    (15.72, DX - 40, None),          # duck head (filled at runtime)
    (15.97, 1050, WS - 6),
    (16.15, 1200, WS - 6),
    (16.29, 1322, WS - 6),
    (16.47, 1455, FLOOR - BR),
]
SKIP_H = [70, 46, 120, 60, 34, 46]
T_ROLL_END = 17.18
T_HOP_END = 17.40
T_CUP = 17.50
T_BACK0, T_BACK1 = 18.20, 18.62
T_JUMP0, T_JUMP1 = 19.05, 19.70
T_TWIRL0, T_TWIRL1 = 19.85, 20.40
T_THROW0, T_THROW1 = 20.45, 20.85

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


def kf(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


def arc(q, p0, p1, h):
    return lerp(p0[0], p1[0], q), lerp(p0[1], p1[1], q) - h * 4 * q * (1 - q)


def hand(x, y, fill, stroke, r=15, sw=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.1f}"/>'


def sym(x, y, ch, p, color, sc=1.0):
    s = symbol(0, 0, ch, p, color)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f})">{s}</g>' if s else ""


def dizzy_stars(x, y, r, t, op, n=3):
    if op <= 0:
        return ""
    o = []
    for k in range(n):
        a = t * 5 + k * 2 * math.pi / n
        xx = x + r * 0.9 * math.cos(a)
        yy = y + r * 0.25 * math.sin(a)
        sc = r / 120
        o.append(f'<g transform="translate({xx:.1f} {yy:.1f}) scale({sc:.3f})" opacity="{op:.2f}">'
                 '<polygon points="0,-26 7,-8 26,-8 11,4 16,22 0,11 -16,22 -11,4 -26,-8 -7,-8" fill="#fff27a" stroke="#e8a400" stroke-width="5" stroke-linejoin="round"/></g>')
    return "".join(o)


def impact_at(x, y, t, t0, d=0.25, sc=1.0, color="#fff6a8"):
    if not (t0 <= t < t0 + d):
        return ""
    p = seg(t, t0, t0 + d)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})">{impact(0, 0, p, color)}</g>'


def dust(x, y, t, t0, sc=1.0, d=0.5, col="#eef0f4", st="#b9bfcc"):
    if not (t0 <= t < t0 + d):
        return ""
    q = seg(t, t0, t0 + d)
    o = []
    for k in range(6):
        a = math.radians(-170 + k * 32)
        r = (22 + 70 * eout(q)) * sc
        o.append(f'<circle cx="{x + r*math.cos(a):.1f}" cy="{y + r*math.sin(a)*0.5:.1f}" r="{(12+9*q)*sc:.1f}" fill="{col}" stroke="{st}" stroke-width="{3*sc:.1f}" opacity="{0.9*(1-q):.2f}"/>')
    return "".join(o)


def splash(x, t, t0, sc=1.0, d=0.6):
    """water crown + droplets at the surface."""
    if not (t0 <= t < t0 + d):
        return ""
    q = seg(t, t0, t0 + d)
    o = []
    # column
    hgt = 120 * sc * math.sin(math.pi * min(1, q * 1.4))
    if hgt > 2:
        o.append(f'<path d="M{x-26*sc:.1f} {WS} Q {x-14*sc:.1f} {WS-hgt*0.6:.1f} {x:.1f} {WS-hgt:.1f} Q {x+14*sc:.1f} {WS-hgt*0.6:.1f} {x+26*sc:.1f} {WS}Z" '
                 f'fill="#9fe0ff" stroke="{OL}" stroke-width="4" opacity="{1-q*0.6:.2f}"/>')
    for k in range(8):
        a = math.radians(-160 + k * 20)
        sp = (80 + 40 * (k % 3)) * sc
        xx = x + math.cos(a) * sp * q * 1.3
        yy = WS + math.sin(a) * sp * q * 1.6 + 260 * sc * q * q
        r = (10 - 5 * q) * sc
        if yy < WS + 4:
            o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="#bfeaff" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def ripple(x, t, t0, sc=1.0, d=1.0):
    if not (t0 <= t < t0 + d):
        return ""
    q = seg(t, t0, t0 + d)
    o = []
    for k in range(2):
        qq = q - k * 0.25
        if qq <= 0:
            continue
        o.append(f'<ellipse cx="{x:.1f}" cy="{WS+2}" rx="{(20+110*qq)*sc:.1f}" ry="{(4+8*qq)*sc:.1f}" fill="none" stroke="#e8f8ff" stroke-width="4" opacity="{0.8*(1-qq):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- props
def golf_ball(x, y, rot=0.0, s=1.0, op=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})" opacity="{op:.2f}">'
            f'<circle r="{BR}" fill="#fbfbfb" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M{-BR+3} 4 A{BR-2} {BR-2} 0 0 0 {BR-3} 4 A{BR} {BR*0.7:.0f} 0 0 1 {-BR+3} 4Z" fill="#d7dde8"/>'
            '<circle cx="-4" cy="-3" r="1.6" fill="#c3c9d6"/><circle cx="3" cy="-6" r="1.6" fill="#c3c9d6"/><circle cx="5" cy="2" r="1.6" fill="#c3c9d6"/>'
            '<circle cx="-2" cy="5" r="1.6" fill="#c3c9d6"/><ellipse cx="-5" cy="-7" rx="4" ry="2.5" fill="#fff"/></g>')


def ball_trail(pts, op=0.7):
    o = []
    for k, (x, y) in enumerate(pts):
        a = op * (1 - k / len(pts))
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{BR*(1-k/len(pts)*0.5):.1f}" fill="#ffffff" opacity="{a*0.55:.2f}"/>')
    return "".join(reversed(o))


def tee_peg(x):
    return (f'<path d="M{x-11} {FLOOR-16} H{x+11} L{x+4} {FLOOR-8} L{x+2} {FLOOR+6} H{x-2} L{x-4} {FLOOR-8}Z" fill="#ff8a3a" stroke="{OL}" stroke-width="3.5" stroke-linejoin="round"/>')


def club(hx, hy, th, L, kind="big", headless=False):
    a = math.radians(th)
    ex, ey = hx + L * math.cos(a), hy + L * math.sin(a)
    gx, gy = hx + 46 * math.cos(a), hy + 46 * math.sin(a)
    bx, by = hx - 14 * math.cos(a), hy - 14 * math.sin(a)
    if kind == "big":
        shaft, grip, headc, heads = "#d9dee6", "#3a2a5a", "#5b5f70", "#2f3240"
    else:
        shaft, grip, headc, heads = "#ffd23c", "#ff7fae", "#c8cede", "#8b96a4"
    o = [f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>',
         f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{shaft}" stroke-width="6" stroke-linecap="round"/>',
         f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{gx:.1f}" y2="{gy:.1f}" stroke="{OL}" stroke-width="17" stroke-linecap="round"/>',
         f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{gx:.1f}" y2="{gy:.1f}" stroke="{grip}" stroke-width="10" stroke-linecap="round"/>']
    if headless:
        o.append(f'<g transform="translate({ex:.1f} {ey:.1f}) rotate({th-90:.1f})"><path d="M-6 -2 l4 6 l3 -5 l4 5" stroke="{OL}" stroke-width="3" fill="none"/></g>')
    else:
        o.append(club_head(ex, ey, th - 90, kind))
    return "".join(o)


def club_head(x, y, rot, kind="big", s=1.0):
    if kind == "big":
        return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
                f'<path d="M8 -12 Q 12 8 2 14 L-44 14 Q -58 6 -50 -8 Q -40 -16 -20 -14Z" fill="#5b5f70" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                '<path d="M-42 -6 Q -30 -12 -8 -10" stroke="#9aa3b0" stroke-width="4" fill="none" stroke-linecap="round"/>'
                f'<path d="M2 -10 V12" stroke="#2f3240" stroke-width="4"/></g>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M7 -10 L6 10 L-30 10 Q -36 4 -30 -2 L-2 -10Z" fill="#c8cede" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>'
            '<path d="M-24 2 H0" stroke="#ffffff" stroke-width="3" opacity="0.7"/></g>')


def golf_bag(x):
    y0 = FLOOR - 230
    return (f'<g transform="rotate(-8 {x} {FLOOR})">'
            f'<rect x="{x-14}" y="{y0-70}" width="10" height="90" fill="#d9dee6" stroke="{OL}" stroke-width="4" transform="rotate(-10 {x} {y0})"/>'
            f'<rect x="{x+6}" y="{y0-56}" width="10" height="80" fill="#d9dee6" stroke="{OL}" stroke-width="4" transform="rotate(8 {x} {y0})"/>'
            f'<path d="M{x-30} {y0-82} q-14 -4 -10 12 h26 z" fill="#5b5f70" stroke="{OL}" stroke-width="4" transform="rotate(-10 {x} {y0})"/>'
            f'<circle cx="{x+18}" cy="{y0-70}" r="16" fill="#ff7fae" stroke="{OL}" stroke-width="4" transform="rotate(8 {x} {y0})"/>'
            f'<path d="M{x-44} {y0} H{x+44} L{x+38} {FLOOR-4} Q {x} {FLOOR+6} {x-38} {FLOOR-4}Z" fill="#7a4fc8" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="{x-50}" y="{y0-12}" width="100" height="26" rx="10" fill="#5b2fa6" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-34}" y="{y0+70}" width="40" height="80" rx="10" fill="#5b2fa6" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M{x-30} {y0+40} v150" stroke="#b39ae8" stroke-width="6" opacity="0.6" stroke-linecap="round"/></g>')


# ---------------------------------------------------------------- duck
def duck_state(t):
    """dict(x, y, rot, sx, sy, eyes, beak, under, op)"""
    x, y, rot, sx, sy = DX, WS - 10, 0.0, 1.0, 1.0
    eyes, beak = "sleep", 0.0
    y += 4 * math.sin(t * 2.4)
    rot = 3 * math.sin(t * 1.7)
    if t >= T_B1LAND:
        eyes = "angry"
        d = t - T_B1LAND
        if d < 0.5:
            sy *= 1 - 0.22 * math.exp(-8 * d) * math.cos(20 * d)
            sx *= 1 + 0.1 * math.exp(-8 * d) * math.cos(20 * d)
    for tq in (T_QUACK1, T_QUACK2):
        if tq <= t < tq + 0.24:
            beak = math.sin(math.pi * (t - tq) / 0.24)
            rot -= 8 * beak
    if T_SHAKE0 <= t < T_SHAKE1:
        rot += 16 * math.sin((t - T_SHAKE0) * 60)
    # dive under the flying club head
    if T_DIVE0 <= t < T_UP1:
        k = eio(seg(t, T_DIVE0, T_DIVE1)) * (1 - eio(seg(t, T_UP0, T_UP1)))
        y += 120 * k
        rot -= 30 * k
    if T_UP1 <= t < 12.9:
        eyes = "angry"
    # leap & catch
    if T_DLEAP0 <= t < T_DLAND:
        q = seg(t, T_DLEAP0, T_DLAND)
        y = WS - 10 - 175 * math.sin(math.pi * q)
        rot = lerp(-30, 25, q)
        sy *= 1.1 if q < 0.5 else 1.0
    if T_CATCH <= t < T_DROP3 + 0.15:
        eyes = "smug" if t >= T_DLAND + 0.1 else "angry"
    if T_DROP3 <= t < T_DROP3 + 0.18:
        beak = math.sin(math.pi * seg(t, T_DROP3, T_DROP3 + 0.18)) * 0.9
    if T_DROP3 + 0.15 <= t:
        eyes = "angry"
    # bonked
    bonk = SKIPS[2][0]
    if t >= bonk:
        eyes = "dizzy"
        d = t - bonk
        sy *= 1 - 0.3 * math.exp(-7 * d) * math.cos(18 * d)
        rot = 12 * math.sin(t * 6) - 10
        y += 26 * eout(seg(t, bonk, bonk + 0.5))
    return dict(x=x, y=y, rot=rot, sx=sx, sy=sy, eyes=eyes, beak=beak)


def duck_head_pt(d, dx=-40, dy=-58):
    a = math.radians(d["rot"])
    lx, ly = dx * d["sx"], dy * d["sy"]
    return d["x"] + lx * math.cos(a) - ly * math.sin(a), d["y"] + lx * math.sin(a) + ly * math.cos(a)


def draw_duck(d, t, ball=None):
    o = [f'<g transform="translate({d["x"]:.1f} {d["y"]:.1f}) rotate({d["rot"]:.1f}) scale({d["sx"]:.3f} {d["sy"]:.3f})">']
    # tail
    o.append(f'<path d="M50 -18 Q 78 -40 84 -46 Q 80 -14 56 6Z" fill="#ffffff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # body
    o.append(f'<ellipse cx="0" cy="0" rx="64" ry="36" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M-58 10 Q 0 44 60 8 Q 40 34 0 36 Q -40 34 -58 10Z" fill="#dfe6ee"/>')
    o.append(f'<path d="M-18 -10 Q 14 -22 44 -8 Q 30 16 -6 12 Q -24 4 -18 -10Z" fill="#e9eef4" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M4 -6 Q 20 -10 34 -4 M2 2 Q 18 0 30 4" stroke="#b9c3cf" stroke-width="3" fill="none" stroke-linecap="round"/>')
    # neck + head
    o.append(f'<path d="M-52 -14 Q -60 -40 -50 -66 L-26 -60 Q -32 -36 -24 -18Z" fill="#ffffff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M-50 -20 Q -44 -40 -40 -50" stroke="#ffffff" stroke-width="16"/>')
    o.append(f'<circle cx="-40" cy="-60" r="30" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    o.append('<ellipse cx="-48" cy="-74" rx="9" ry="5" fill="#ffffff" opacity="0.9"/>')
    # beak (upper fixed, lower hinged)
    ob = d["beak"]
    o.append(f'<g transform="rotate({ob*28:.1f} -62 -50)"><path d="M-62 -50 L-100 -46 Q -98 -38 -64 -40Z" fill="#ff8a1a" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/></g>')
    if ball is not None:
        o.append(golf_ball(-88, -52, 0, 1.0))
    o.append(f'<path d="M-62 -62 L-104 -54 Q -104 -46 -62 -48Z" fill="#ffa63a" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>'
             '<circle cx="-92" cy="-55" r="2" fill="#a8520a"/>')
    # eyes
    e = d["eyes"]
    if e == "sleep":
        o.append(f'<path d="M-58 -66 q8 6 16 0" stroke="{OL}" stroke-width="4.5" fill="none" stroke-linecap="round"/>')
    elif e == "dizzy":
        sp = t * 700
        o.append(f'<g transform="translate(-50 -66) rotate({sp:.0f})"><path d="M0 0 m-9 0 a9 9 0 1 1 9 9 a5 5 0 1 1 -5 -5" fill="none" stroke="{OL}" stroke-width="4" stroke-linecap="round"/></g>')
    else:
        o.append(f'<ellipse cx="-50" cy="-64" rx="8" ry="10" fill="#ffffff" stroke="{OL}" stroke-width="3"/><circle cx="-53" cy="-62" r="5" fill="{OL}"/>')
        if e == "angry":
            o.append(f'<path d="M-66 -82 L-36 -72" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>')
        elif e == "smug":
            o.append(f'<path d="M-60 -70 h18 v-10 h-18z" fill="#ffffff"/><path d="M-60 -70 h18" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>'
                     f'<path d="M-64 -84 Q -50 -88 -36 -80" stroke="{OL}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- balls
def nb_ball(t):
    """Nibbo's ball: (x, y, rot, layer)"""
    if t < N_IMP:
        return TEE_X, TEE_BY, 0, "top"
    if t < NB_LAND:
        q = seg(t, N_IMP, NB_LAND)
        x, y = arc(q, (TEE_X, TEE_BY), (NB_XL, FLOOR - BR), 560)
        return x, y, 900 * q, "top"
    if t < NB_STOP:
        q = seg(t, NB_LAND, NB_STOP)
        k = 1 - (1 - q) ** 2.2
        x = lerp(NB_XL, NB_XS, k)
        b = 26 * abs(math.sin(q * math.pi * 2.5)) * (1 - q) ** 2
        return x, FLOOR - BR - b, (x - NB_XL) * 4, "top"
    x = NB_XS
    rot = (NB_XS - NB_XL) * 4
    # teeter on the lip
    if NB_STOP <= t < NB_STOP + 0.5:
        x += 3 * math.sin((t - NB_STOP) * 30) * (1 - seg(t, NB_STOP, NB_STOP + 0.5))
    if T_ROLL_END <= t < T_CUP + 0.6:
        x += 3.5 * math.sin((t - T_ROLL_END) * 34) * (1 - seg(t, T_ROLL_END, T_CUP + 0.6))
    return x, FLOOR - BR, rot, "top"


def b1_ball(t):
    """Grumpo try 1 (also visible on the pond bottom later)."""
    if t < T_PLACE1:
        return None
    if t < G1[3]:
        return TEE_X, TEE_BY, 0, "top"
    d = duck_state(T_B1LAND)
    hx, hy = duck_head_pt(d)
    if t < T_B1LAND:
        q = seg(t, G1[3], T_B1LAND)
        x = lerp(TEE_X, hx, q)
        y = lerp(TEE_BY, hy - 30 - BR, q) - 1500 * 4 * q * (1 - q) * 0.95
        return x, y, 1200 * q, "top"
    if t < T_SHAKE0 + 0.08:
        d = duck_state(t)
        hx, hy = duck_head_pt(d, -40, -58 - 30 - BR)
        return hx, hy, 0, "top"
    if t < T_B1WATER:
        d = duck_state(T_SHAKE0 + 0.08)
        hx, hy = duck_head_pt(d, -40, -58 - 30 - BR)
        q = seg(t, T_SHAKE0 + 0.08, T_B1WATER)
        x, y = arc(q, (hx, hy), (960, WS), 60)
        return x, y, 500 * q, "top"
    q = eout(seg(t, T_B1WATER, T_B1WATER + 0.7))
    return 960, lerp(WS, POND_B - BR - 2, q), 0, "under"


def b2_ball(t):
    """try 2 ball = try 3 ball (picked up again)."""
    if t < T_PLACE2:
        return None
    if t < T_TIP:
        return TEE_X, TEE_BY, 0, "top"
    if t < T_PICK0 + 0.15:
        q = seg(t, T_TIP, T_TIP + 0.4)
        x = lerp(TEE_X, TEE_X + 34, eout(q))
        y = FLOOR - BR - (16 * (1 - q) ** 2 if q > 0.25 else 16 * (1 - q * 4) * 1.0)
        if q < 0.25:
            y = lerp(TEE_BY, FLOOR - BR, ein(q / 0.25))
        else:
            y = FLOOR - BR - 10 * abs(math.sin((q - 0.25) * 8)) * (1 - q)
        return x, y, 360 * eout(q), "top"
    if t < T_PICK1:
        q = seg(t, T_PICK0 + 0.15, T_PICK1)
        x, y = arc(q, (TEE_X + 34, FLOOR - BR), (TEE_X, TEE_BY), 50)
        return x, y, 0, "top"
    if t < G3[3]:
        return TEE_X, TEE_BY, 0, "top"
    d = duck_state(T_CATCH)
    bx, by = duck_head_pt(d, -88, -52)
    if t < T_CATCH:
        q = seg(t, G3[3], T_CATCH)
        x, y = arc(q, (TEE_X, TEE_BY), (bx, by), 260)
        return x, y, 900 * q, "top"
    if t < T_DROP3 + 0.04:
        return None   # in the beak (drawn by the duck)
    d = duck_state(T_DROP3 + 0.04)
    bx, by = duck_head_pt(d, -88, -52)
    if t < T_B3WATER:
        q = ein(seg(t, T_DROP3 + 0.04, T_B3WATER))
        return bx, lerp(by, WS, q), 0, "top"
    q = eout(seg(t, T_B3WATER, T_B3WATER + 0.7))
    return bx, lerp(WS, POND_B - BR - 2, q), 0, "under"


def skip_pts():
    pts = []
    for tt, x, y in SKIPS:
        if y is None:
            d = duck_state(tt)
            hx, hy = duck_head_pt(d)
            x, y = hx, hy - 30 - BR + 4
        pts.append((tt, x, y))
    return pts


_SK = None


def b4_ball(t):
    global _SK
    if _SK is None:
        _SK = skip_pts()
    if t < T_PLACE4:
        return None
    if t < G4[3]:
        if t < T_PLACE4 + 0.1:
            q = seg(t, T_PLACE4, T_PLACE4 + 0.1)
            return TEE_X, lerp(TEE_BY - 60, TEE_BY, ein(q)), 0, "top"
        return TEE_X, TEE_BY, 0, "top"
    for (t0, x0, y0), (t1, x1, y1), h in zip(_SK, _SK[1:], SKIP_H):
        if t < t1:
            q = seg(t, t0, t1)
            x, y = arc(q, (x0, y0), (x1, y1), h)
            return x, y, 1400 * t, "top"
    t0, x0, y0 = _SK[-1]
    if t < T_ROLL_END:
        q = seg(t, t0, T_ROLL_END)
        k = 1 - (1 - q) ** 1.6
        x = lerp(x0, NB_XS - 2 * BR, k)
        return x, FLOOR - BR, x * 4, "top"
    if t < T_HOP_END:
        q = seg(t, T_ROLL_END, T_HOP_END)
        x, y = arc(q, (NB_XS - 2 * BR, FLOOR - BR), (CUPX, FLOOR - BR + 4), 34)
        return x, y, x * 4, "top"
    q = ein(seg(t, T_HOP_END, T_CUP))
    y = lerp(FLOOR - BR + 4, CUP_B - BR, q)
    if t >= T_CUP:
        d = t - T_CUP
        y = CUP_B - BR - 10 * abs(math.sin(d * 16)) * math.exp(-6 * d)
    return CUPX, y, 0, "cup"


def club_head_fly(t):
    """broken big-club head: None / (x, y, rot)"""
    if t < G2[3]:
        return None
    if t < T_HEAD_LAND:
        q = seg(t, G2[3], T_HEAD_LAND)
        x, y = arc(q, (GH[0], GH[1] + L_BIG), (1975, FLOOR - 4), 520)
        return x, y, -900 * q
    return 1975, FLOOR - 4, -62


# ---------------------------------------------------------------- swing helper
def swing(t, ph, top=235.0, fol=-45.0):
    """club angle for a swing (back0, top_t, hold_end, impact)."""
    b0, tt, he, imp = ph
    if t < b0:
        return 90.0, 0.0
    if t < tt:
        q = eio(seg(t, b0, tt))
        return lerp(90, top, q), q
    if t < he:
        return top + 2 * math.sin(t * 60), 1.0
    if t < imp:
        q = ein(seg(t, he, imp))
        return lerp(top, 90, q), 1 - q
    q = eout(seg(t, imp, imp + 0.24))
    return lerp(90, fol, q), -q


# ---------------------------------------------------------------- GRUMPO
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
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 6 l18 10 l-18 10 M58 6 l-18 10 l18 10" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-76 -36 L -18 -8 M76 -36 L 18 -8" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "aim":    # left eye shut, right eye open, tongue out a bit
        o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="28" fill="{base}"/>'
                 f'<path d="M-58 18 q20 8 40 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -6 Q -44 4 -16 2 M16 -34 Q 44 -50 72 -36" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-24 70 Q 0 62 26 70" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M6 68 q8 22 18 2" fill="#ff7a8a" stroke="{ink}" stroke-width="5"/>')
    elif kind == "lick":   # tongue licking (finger handled by arm)
        o.append(f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<ellipse cx="4" cy="74" rx="20" ry="16" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-6 76 q10 26 22 2" fill="#ff7a8a" stroke="{ink}" stroke-width="5"/>')
    elif kind == "blank":  # flat mouth, staring
        o.append(f'<path d="M-70 -24 Q -44 -30 -16 -22 M16 -22 Q 44 -30 70 -24" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-22 72 h44" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def g_pos(t):
    """x, lift, sx, sy, rot"""
    x, lift, sx, sy, rot = GX0, 0.0, 1.0, 1.0, 0.0
    if t < T_BUMP0:
        sy *= 1 + 0.015 * math.sin(t * 5)
        if 2.6 <= t < T_BUMP0:      # stomps toward the tee
            x = lerp(GX0, GX0 + 40, seg(t, 2.6, 3.2))
    elif t < T_BUMP1:
        q = seg(t, T_BUMP0, T_BUMP1)
        x = lerp(GX0 + 40, GX, eout(q))
        rot = -14 * math.sin(math.pi * q)
        sx, sy = 1 + 0.08 * math.sin(math.pi * q), 1 - 0.06 * math.sin(math.pi * q)
    else:
        x = GX
        rot = 5
    # waggle
    if T_WAG0 <= t < T_WAG1:
        w = math.sin((t - T_WAG0) * 26)
        rot += 6 * w
        sx *= 1 + 0.04 * w
    # swing body twist
    for ph in (G1, G2, G3, G4):
        if ph[0] <= t < ph[3] + 0.5:
            th, b = swing(t, ph)
            rot += -10 * max(0, b) + 12 * max(0, -b)
            if abs(t - ph[3]) < 0.12:
                sx *= 1.05
    # stomp after duck quack
    if 7.62 <= t < 8.1:
        q = seg(t, 7.62, 8.1)
        lift += 40 * abs(math.sin(q * math.pi * 2))
    # crouch with tiny club
    if t >= T_CROUCH0 and t < T_JUMP0:
        k = eout(seg(t, T_CROUCH0, T_CROUCH1))
        sy *= lerp(1, 0.86, k)
        sx *= lerp(1, 1.08, k)
        if T_LOW0 <= t:
            k2 = eio(seg(t, T_LOW0, T_LOW1))
            sy *= lerp(1, 0.92, k2)
            rot += 8 * k2
    # boiling shake
    if 13.6 <= t < 14.6:
        x += 4 * math.sin(t * 80) * seg(t, 13.6, 13.9)
    # victory
    if T_JUMP0 <= t < T_JUMP1:
        q = seg(t, T_JUMP0, T_JUMP1)
        lift = 230 * math.sin(math.pi * q)
        sy = 1.12 if q < 0.5 else 1.04
        sx = 0.92
        rot = 14 * math.sin(q * math.pi * 3)
    if T_JUMP1 <= t < T_JUMP1 + 0.3:
        d = t - T_JUMP1
        sy = 1 - 0.18 * math.exp(-8 * d) * math.cos(20 * d)
        sx = 1 + 0.12 * math.exp(-8 * d) * math.cos(20 * d)
    if t >= T_JUMP1 + 0.3:
        x = GX
    return x, lift, sx, sy, rot


def gface(t):
    """(expr, extra, look, red)"""
    if t < 0.62:
        return "grumpy", None, (1, 0.3), 0
    if t < 1.9:
        return "suspicious", None, (1, -0.4), 0
    if t < 2.6:
        return "grumpy", None, (1, 0), 0
    if t < 3.2:
        return "angry", None, (1, 0), 0.25
    if t < T_BUMP1:
        return "smug", None, (-1, 0), 0
    if t < T_WAG0:
        return "grumpy", None, (1, 0.6), 0
    if t < T_WAG1:
        return "smug", None, (-1, 0), 0
    if t < G1[0] + 0.1:
        return "suspicious", None, (1, 0.6), 0
    if t < G1[3]:
        return "none", "strain", (0, 0), 0.2
    if t < 6.0:
        return "smug", None, (1, -0.5), 0
    if t < T_B1LAND:
        return "shock", None, (0.6, -1), 0
    if t < 7.25:
        return "shock", None, (1, -0.2), 0
    if t < T_QUACK2 + 0.1:
        return "shock", None, (1, 0), 0
    if t < 8.2:
        return "angry", None, (1, 0), 0.55
    if t < T_LICK0:
        return "grumpy", None, (1, 0.6), 0.2
    if t < T_LICK1:
        return "none", "lick", (0, 0), 0
    if t < T_AIM1:
        return "none", "aim", (0, 0), 0
    if t < G2[3]:
        return "none", "strain", (0, 0), 0.2
    if t < 10.3:
        return "smug", None, (1, -0.3), 0
    if t < T_TIP:
        return "shock", None, (1, 0.6), 0
    if t < 10.95:
        return "none", "blank", (0, 0), 0
    if t < T_SNATCH:
        return "suspicious", None, (-1, 0.2), 0
    if t < T_CROUCH0:
        return "grumpy", None, (1, 0.6), 0.1
    if t < G3[0]:
        return "suspicious", None, (1, 0.6), 0
    if t < G3[3]:
        return "none", "strain", (0, 0), 0.15
    if t < T_CATCH:
        return "none", "pleased", (0, 0), 0
    if t < 13.55:
        return "shock", None, (1, -0.2), 0
    if t < T_PLACE4:
        r = 0.4 + 0.45 * seg(t, 13.55, 14.2)
        return "angry", None, (1, 0), r
    if t < G4[0]:
        return "suspicious", None, (1, 0.4), 0.6
    if t < G4[3] + 0.05:
        return "none", "strain", (0, 0), 0.6
    if t < T_BACK1:
        return "angry", None, (1, -0.2), 0.4
    if t < 19.0:
        return "shock", None, (1, 0), 0
    if t < T_TWIRL0:
        return "none", "pleased", (0, 0), 0
    if t < T_THROW1 + 0.1:
        return "smug", None, (-1, 0), 0
    return "none", "pleased", (0, 0), 0


def g_club(t, x, y, sy):
    """returns (hands list [(x,y),..], club spec or None) for Grumpo."""
    m_big = t < G2[3] + 0.0 or (G2[3] <= t < T_TOSS0)
    # waiting with club as a cane
    if t < T_BUMP0 + 0.2:
        hx, hy = x + 125, y + 40
        L = FLOOR - 16 - hy
        return [("R", (hx, hy))], (hx, hy, 92, L, "big", False)
    if t < T_PLACE1 + 0.05:
        # bending to set the ball on the tee
        q = seg(t, T_BUMP1, T_PLACE1)
        tx, ty = lerp(x + 130, TEE_X, q), lerp(y + 10, TEE_BY - 20, q)
        return [("R", (tx, ty))], (x - 120, y + 20, 100, FLOOR - 14 - (y + 20), "big", False)
    # tiny club phases
    tiny = t >= T_SNATCH
    if T_TOSS0 <= t < T_SNATCH + 0.6 or (T_SNATCH <= t < T_PICK0):
        pass
    if not tiny:
        # lick / aim (try 2)
        if T_LICK0 <= t < T_LICK1:
            q = seg(t, T_LICK0, T_LICK1)
            if q < 0.4:
                fx, fy = lerp(x + 120, x + 20, q / 0.4), lerp(y + 20, y + 70, q / 0.4)
            else:
                k = eout(seg(q, 0.4, 0.6))
                fx, fy = lerp(x + 20, x + 150, k), lerp(y + 70, y - 170, k)
            hands = [("R", (fx, fy))]
            return hands, (x - 130, y + 30, 96, FLOOR - 14 - (y + 30), "big", False)
        if T_PLACE2 - 0.3 <= t < T_PLACE2 + 0.05:
            q = seg(t, T_PLACE2 - 0.3, T_PLACE2)
            return [("R", (lerp(x + 130, TEE_X, q), lerp(y + 10, TEE_BY - 20, q)))], (x - 130, y + 30, 96, FLOOR - 14 - (y + 30), "big", False)
        if t < G2[3] or t < T_TOSS0:
            ph = G1 if t < T_PLACE2 - 0.3 else G2
            th, b = swing(t, ph)
            if (ph is G1 and t >= ph[3] + 0.6) or (ph is G2 and T_TOSS0 > t >= G2[3] + 0.5):
                th = lerp(-45, 60, eio(seg(t, ph[3] + 0.5, ph[3] + 0.9)))
            hx, hy = GH
            if b > 0:
                hx -= 26 * b
                hy -= 46 * b
            elif b < 0:
                hx += 10 * -b
                hy -= 40 * -b
            if ph is G2 and t >= G2[3]:
                # staring at the headless shaft, held up in front of the face
                k = eio(seg(t, 10.25, 10.5))
                hx, hy = lerp(hx, x + 120, k), lerp(hy, y - 40, k)
                th = lerp(th, -70, k)
                if t >= T_OFFER0:
                    k2 = eio(seg(t, T_OFFER0, T_OFFER1))
                    hx, hy, th = lerp(hx, x + 110, k2), lerp(hy, y + 30, k2), lerp(th, 95, k2)
            if 7.6 <= t < T_PLACE2 - 0.3 and ph is G1:
                # club planted while stomping
                hx, hy = x + 125, y + 40
                th = 92
                return [("R", (hx, hy))], (hx, hy, th, FLOOR - 16 - hy, "big", False)
            head_off = ph is G2 and t >= G2[3]
            return [("R", (hx, hy)), ("R2", (hx + 6, hy + 14))], (hx, hy, th, L_BIG, "big", head_off)
        return [], None
    # --- tiny club (after the snatch)
    if t < T_PICK0:
        hx, hy = x - 130, y + 40       # snatched club in left hand… tossing the shaft with the right
        return [("L", (x - 120, y + 30))], (x - 120, y + 30, 95, FLOOR - 14 - (y + 30), "tiny", False)
    if t < T_PICK1 + 0.05:
        q = seg(t, T_PICK0, T_PICK1)
        px, py = b2_ball(t)[:2]
        return [("R", (px, py - BR - 6))], (x - 120, y + 30, 95, FLOOR - 14 - (y + 30), "tiny", False)
    if t < T_PLACE4 - 0.3 or (T_PLACE4 + 0.12 <= t < T_BACK0) or t < 18.95:
        if T_PLACE4 - 0.3 <= t < T_PLACE4 + 0.12:
            q = seg(t, T_PLACE4 - 0.3, T_PLACE4)
            return ([("R", (lerp(x + 130, TEE_X, q), lerp(y, TEE_BY - 70 + 50 * q, q)))],
                    (x - 125, y + 30, 96, FLOOR - 14 - (y + 30), "tiny", False))
        ph = G3 if t < 14.2 else G4
        th, b = swing(t, ph, top=230 if ph is G3 else 200, fol=-40)
        if ph is G3 and t >= G3[3] + 0.5:
            th = lerp(-40, 70, eio(seg(t, G3[3] + 0.5, G3[3] + 0.9)))
        if ph is G3 and t < G3[0]:
            th = 90
        if ph is G4 and t < G4[0]:
            th = 90 + 3 * math.sin(t * 50) * seg(t, T_LOW0, T_LOW1)
        hx, hy = TH
        if b > 0:
            hx -= 22 * b
            hy -= 36 * b
        elif b < 0:
            hx += 10 * -b
            hy -= 34 * -b
        return [("R", (hx, hy)), ("R2", (hx + 6, hy + 12))], (hx, hy, th, L_TINY, "tiny", False)
    # celebration
    if t < T_JUMP1:
        return [("U", (x - GR - 10, y - GR - 20)), ("U2", (x + GR + 10, y - GR - 20))], (x + GR + 10, y - GR - 20, -80, L_TINY, "tiny", False)
    if t < T_TWIRL1:
        q = seg(t, T_TWIRL0, T_TWIRL1)
        hx, hy = x + GR + 20, y - 40
        return [("R", (hx, hy))], (hx, hy, -80 + 720 * eio(q), L_TINY * 0.6 + L_TINY * 0.4, "tiny", False)
    if t < T_THROW0:
        hx, hy = x + GR + 20, y - 40
        return [("R", (hx, hy))], (hx, hy, -80, L_TINY, "tiny", False)
    if t < T_THROW0 + 0.15:
        return [("L", (x - GR - 30, y - 60))], None
    return [], None


def grumpo_state(t):
    x, lift, sx, sy, rot = g_pos(t)
    r = GR
    y = FLOOR - lift - r * sy
    ex, kind, look, red = gface(t)
    arms, cl_ = g_club(t, x, y, sy)
    arms = list(arms)
    if T_LICK0 + 0.3 <= t < T_LICK1:
        pass
    if T_SNATCH - 0.15 <= t < T_SNATCH:
        q = eout(seg(t, T_SNATCH - 0.15, T_SNATCH))
        arms.append(("L", (lerp(x - GR, 282, q), lerp(y + 10, FLOOR - 290, q))))
    if T_TOSS0 - 0.05 <= t < T_TOSS0 + 0.2:
        arms.append(("U2", (x + GR + 20, y - GR)))
    if 13.6 <= t < 14.45:     # fists shaking
        q = math.sin(t * 40)
        arms.append(("L", (x - GR - 20, y + 10 + 8 * q)))
    if T_JUMP1 + 0.3 <= t < T_TWIRL0:
        arms.append(("L", (x - GR - 20, y - 20)))
    if t >= T_THROW1 + 0.1:   # polishing knuckles on chest
        q = math.sin(t * 22)
        arms.append(("L", (x - 40 + 14 * q, y + 60)))
    return dict(x=x, y=y, sx=sx, sy=sy, rot=rot, r=r, ex=ex, kind=kind, look=look, red=red, arms=arms, club=cl_)


def draw_arms(g, s, ink, gf):
    o = []
    for side, (tx, ty) in g["arms"]:
        sg = -1 if side in ("L", "L2", "U") else 1
        x0 = g["x"] + sg * 100 * s * g["sx"]
        y0 = g["y"] + (52 if side == "R2" else 22) * s * g["sy"]
        sag = 16 if ty > y0 - 40 else -16
        mx, my = (x0 + tx) / 2, (y0 + ty) / 2 + sag
        o.append(f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {tx:.1f} {ty:.1f}" fill="none" stroke="{ink}" stroke-width="13" stroke-linecap="round"/>')
    return o


def draw_grumpo(ctx, g, t):
    s = GS
    o = []
    h = FLOOR - (g["y"] + g["r"] * g["sy"])
    o.append(shadow(g["x"], FLOOR + 4, 120, cl(1 - h / 400, 0.25, 1)))
    o.append(grumpo(ctx, g["x"], g["y"], s, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["kind"]:
        o.append(grumpo_extra(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["kind"], t, g["red"]))
    ink = mix_hex(INK, "#3a0505", g["red"])
    gf = mix_hex(GFILL, "#ff6a52", g["red"])
    o += draw_arms(g, s, ink, gf)
    if g["club"]:
        o.append(club(*g["club"]))
    for side, (tx, ty) in g["arms"]:
        o.append(hand(tx, ty, gf, OL, 16, 5))
    return "".join(o)


# ---------------------------------------------------------------- NIBBO
def nib_face(x, y, r, rot, sx, sy, kind, look=(0, 0), t=0.0):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    cheeks = '<ellipse cx="-26" cy="10" rx="8" ry="5" fill="#ff8a6a" opacity="0.6"/><ellipse cx="26" cy="10" rx="8" ry="5" fill="#ff8a6a" opacity="0.6"/>'
    if kind == "look":
        o.append(eyes + f'<path d="M-10 10 q10 12 20 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>' + cheeks)
    elif kind == "focus":
        o.append(eyes + f'<path d="M-6 14 h12" stroke="{d}" stroke-width="4" stroke-linecap="round"/><path d="M8 14 q4 6 8 0" fill="#ff7a8a" stroke="{d}" stroke-width="3"/>' + cheeks)
    elif kind == "giggle":
        o.append(f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-12 8 q12 16 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>' + cheeks)
    elif kind == "wink":
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -3 q7 -7 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 9 q10 12 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>' + cheeks)
    o.append('</g>')
    return "".join(o)


def n_pos(t):
    x, lift, sx, sy, rot = NXG, 0.0, 1.0, 1.0, 0.0
    if t < T_BUMP0:
        th, b = swing(t, (N_B0, N_TOP, N_TOP + 0.02, N_IMP), top=220, fol=-40)
        rot = -8 * max(0, b) + 10 * max(0, -b)
        if 2.62 <= t < T_BUMP0:   # joy hops
            lift = 46 * abs(math.sin((t - 2.62) * 8.5))
    elif t < T_BUMP1 + 0.25:
        q = seg(t, T_BUMP0 + 0.08, T_BUMP1 + 0.25)
        x = lerp(NXG, NX0, eout(q))
        lift = 150 * math.sin(math.pi * q)
        rot = -540 * eout(q)
    else:
        x = NX0
    if T_OFFER0 <= t < T_SNATCH + 0.35:
        k = eio(seg(t, T_OFFER0, T_OFFER0 + 0.2)) * (1 - eio(seg(t, T_SNATCH + 0.1, T_SNATCH + 0.35)))
        x = lerp(NX0, NX0 + 25, k)
        lift += 30 * math.sin(math.pi * seg(t, T_OFFER0, T_OFFER0 + 0.2))
    # giggles
    for a, b in ((7.3, 8.15), (10.3, 10.85), (13.3, 14.4)):
        if a <= t < b:
            sy *= 1 + 0.05 * math.sin(t * 40)
            rot += 4 * math.sin(t * 20)
    # watching the final shot: little hops
    if 18.6 <= t < 21.9 and not (T_THROW1 - 0.1 <= t < T_THROW1 + 0.25):
        if t < 20.4:
            lift += 36 * abs(math.sin((t - 18.6) * 7))
    if T_THROW1 <= t < T_THROW1 + 0.3:
        d = t - T_THROW1
        sy *= 1 - 0.14 * math.exp(-8 * d) * math.cos(20 * d)
    return x, lift, sx, sy, rot


def nface(t):
    if t < N_IMP + 0.1:
        return "none", "focus", (0, 0)
    if t < NB_STOP:
        return "wow", None, (1, -0.5)
    if t < T_BUMP0:
        return "joy", None, (0, 0)
    if t < T_BUMP1 + 0.25:
        return "dizzy", None, (0, 0)
    if t < 5.75:
        return "happy", None, (1, 0)
    if t < T_B1LAND:
        return "wow", None, (1, -1)
    if t < 7.3:
        return "uhoh", None, (1, 0)
    if t < 8.15:
        return "none", "giggle", (0, 0)
    if t < 10.3:
        return "happy", None, (1, 0)
    if t < 10.85:
        return "none", "giggle", (0, 0)
    if t < T_SNATCH + 0.05:
        return "none", "look", (1, 0)
    if t < T_SNATCH + 0.5:
        return "uhoh", None, (1, 0)
    if t < 13.3:
        return "happy", None, (1, 0)
    if t < 14.4:
        return "none", "giggle", (0, 0)
    if t < G4[3]:
        return "nervous", None, (1, 0)
    if t < T_BACK1:
        return "wow", None, (1, -0.3)
    if t < T_THROW1:
        return "joy", None, (0, 0)
    return "none", "wink", (0, 0)


def nibbo_state(t):
    x, lift, sx, sy, rot = n_pos(t)
    y = FLOOR - lift - NR * sy
    ex, kind, look = nface(t)
    arms, cl_ = [], None
    if t < T_BUMP0:
        th, b = swing(t, (N_B0, N_TOP, N_TOP + 0.02, N_IMP), top=220, fol=-40)
        if t >= N_IMP + 0.5:
            th = lerp(-40, -100, eio(seg(t, N_IMP + 0.5, N_IMP + 0.8)))
        hx, hy = TH[0], TH[1] + 6
        if b > 0:
            hx -= 20 * b
            hy -= 34 * b
        elif b < 0:
            hx += 8 * -b
            hy -= 30 * -b
        if t >= 2.62:   # club raised in joy
            hx, hy, th = x + 100, y - 90, -95
        arms = [("R", (hx, hy)), ("R2", (hx + 5, hy + 10))]
        cl_ = (hx, hy, th, L_TINY, "tiny", False)
    elif t < T_BUMP1 + 0.25:
        q = seg(t, T_BUMP0, T_BUMP1 + 0.25)
        a = math.radians(rot)
        hx, hy = x + 96 * math.cos(a), y + 96 * math.sin(a)
        arms = [("R", (hx, hy))]
        cl_ = (hx, hy, rot + 90, L_TINY, "tiny", False)
    elif t < T_OFFER0:
        hx, hy = x + 98, y + 34
        arms = [("R", (hx, hy))]
        cl_ = (hx, hy, 92, FLOOR - 12 - hy, "tiny", False)
    elif t < T_SNATCH:
        k = eio(seg(t, T_OFFER0 + 0.05, T_OFFER1))
        hx, hy = lerp(x + 98, x + 80, k), lerp(y + 34, y - 110, k)
        arms = [("R", (hx, hy))]
        cl_ = (hx, hy, lerp(92, -90, k), lerp(FLOOR - 12 - (y + 34), L_TINY, k), "tiny", False)
    elif T_THROW1 <= t:
        hx, hy = x + 96, y - 70
        arms = [("R", (hx, hy))]
        cl_ = (hx, hy, -95, L_TINY, "tiny", False)
    # clapping
    if T_BACK1 + 0.4 <= t < T_THROW0:
        q = abs(math.sin((t - T_BACK1) * 17))
        arms = [("L", (x - 14 - 46 * q, y - 50)), ("R", (x + 14 + 46 * q, y - 50))]
    if 10.3 <= t < 10.85 or 13.3 <= t < 14.4 or 7.3 <= t < 8.15:
        arms.append(("L", (x - 18, y + 26)))
    if t >= T_THROW1 + 0.4:
        arms.append(("L", (x - 80 + 22 * math.sin((t - T_THROW1) * 16), y - 140)))
    return dict(x=x, y=y, sx=sx, sy=sy, rot=rot, ex=ex, kind=kind, look=look, arms=arms, club=cl_)


def draw_nibbo(ctx, n, t):
    o = [shadow(n["x"], FLOOR + 4, 100, cl(1 - (FLOOR - NR - n["y"]) / 400, 0.25, 1))]
    o.append(nibbo(ctx, n["x"], n["y"], NR, n["ex"], rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["kind"]:
        o.append(nib_face(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], n["kind"], n["look"], t))
    for side, (tx, ty) in n["arms"]:
        sx_ = n["x"] + (-1 if side == "L" else 1) * 86 * n["sx"]
        sy_ = n["y"] + (24 if side == "R2" else 10)
        sag = 12 if ty > sy_ - 30 else -12
        mx, my = (sx_ + tx) / 2, (sy_ + ty) / 2 + sag
        o.append(f'<path d="M{sx_:.1f} {sy_:.1f} Q {mx:.1f} {my:.1f} {tx:.1f} {ty:.1f}" fill="none" stroke="{NS}" stroke-width="10" stroke-linecap="round"/>')
    if n["club"]:
        o.append(club(*n["club"]))
    for side, (tx, ty) in n["arms"]:
        o.append(hand(tx, ty, NB, NS, 13, 5))
    return "".join(o)


# ---------------------------------------------------------------- world
def background(t, ctx):
    o = [f'<rect x="-900" y="-400" width="3800" height="3000" fill="url(#sky2)"/>']
    o.append(sun(1500, 820))
    o.append(cloud(260 + 8 * t, 860, 0.9))
    o.append(cloud(1150 + 6 * t, 760, 1.1))
    o.append(cloud(2000 + 5 * t, 900, 0.8))
    o.append(hills(-500, 2600, FLOOR - 40))
    # lawn band (fairway / green seen at a low angle)
    o.append(f'<rect x="-900" y="{FLOOR-90}" width="3800" height="96" fill="#7cc65c"/>')
    for k in range(-12, 40):
        x = k * 90
        o.append(f'<path d="M{x} {FLOOR-90} l40 0 l-30 96 l-40 0Z" fill="#8fd46c" opacity="0.7"/>')
    # green
    o.append(f'<path d="M1470 {FLOOR} Q 1500 {FLOOR-70} 1620 {FLOOR-74} H2000 Q 2140 {FLOOR-70} 2170 {FLOOR}Z" fill="#a6e486" stroke="{OL}" stroke-width="4"/>')
    for k in range(9):
        x = 1560 + k * 64
        o.append(f'<path d="M{x} {FLOOR-72} l34 0 l-22 72 l-34 0Z" fill="#b8ee98" opacity="0.8"/>')
    # tee box
    o.append(f'<path d="M-120 {FLOOR} Q -100 {FLOOR-54} 0 {FLOOR-56} H640 Q 690 {FLOOR-54} 700 {FLOOR}Z" fill="#94d873" stroke="{OL}" stroke-width="4"/>')
    for mx in (110, 650):
        o.append(f'<circle cx="{mx}" cy="{FLOOR-40}" r="13" fill="#e8473a" stroke="{OL}" stroke-width="4"/><ellipse cx="{mx-4}" cy="{FLOOR-45}" rx="4" ry="3" fill="#fff" opacity="0.7"/>')
    # trees
    o.append(tree(-260, FLOOR - 70, 1.5))
    o.append(tree(2280, FLOOR - 70, 1.6))
    o.append(tree(1180, FLOOR - 92, 0.9))
    return "".join(o)


def flag(t):
    top = FLOOR - 420
    o = [f'<line x1="{POLE_X}" y1="{CUP_B}" x2="{POLE_X}" y2="{top}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>',
         f'<line x1="{POLE_X}" y1="{CUP_B}" x2="{POLE_X}" y2="{top}" stroke="#fff4c8" stroke-width="6" stroke-linecap="round"/>']
    for k in range(6):
        yy = top + 60 + k * 60
        o.append(f'<line x1="{POLE_X}" y1="{yy}" x2="{POLE_X}" y2="{yy+28}" stroke="#e8473a" stroke-width="5"/>')
    wig = 0
    if T_CUP <= t < T_CUP + 1.2:
        wig = 14 * math.sin((t - T_CUP) * 18) * math.exp(-3 * (t - T_CUP))
    w1 = 8 * math.sin(t * 6)
    w2 = 10 * math.sin(t * 6 + 1.4)
    o.append(f'<g transform="rotate({wig:.1f} {POLE_X} {CUP_B})"><path d="M{POLE_X} {top+4} Q {POLE_X-50} {top+10+w1:.1f} {POLE_X-112} {top+44+w2:.1f} Q {POLE_X-56} {top+64+w1:.1f} {POLE_X} {top+86}Z" '
             f'fill="#e8243a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{POLE_X-10} {top+20} Q {POLE_X-46} {top+28+w1:.1f} {POLE_X-80} {top+44+w2*0.7:.1f}" stroke="#ff8a8a" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
    o.append(f'<circle cx="{POLE_X}" cy="{top-4}" r="9" fill="#ffd23a" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def basin_path():
    return (f"M{P0-40} {FLOOR} Q {P0+30} {FLOOR+10} {P0+90} {POND_B-50} Q {P0+150} {POND_B} {P0+260} {POND_B} "
            f"H{P1-240} Q {P1-130} {POND_B} {P1-80} {POND_B-50} Q {P1-30} {FLOOR+10} {P1+40} {FLOOR}Z")


def ground(t, ctx):
    o = [f'<rect x="-900" y="{FLOOR}" width="3800" height="900" fill="url(#dirt2)"/>']
    for k in range(60):
        x = -800 + k * 62 + 25 * math.sin(k * 3.1)
        y = FLOOR + 70 + (k * 137) % 420
        if P0 - 60 < x < P1 + 60 and y < POND_B + 40:
            continue
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{9 + (k*5) % 8}" ry="{5 + (k*3) % 4}" fill="#6e4429" opacity="0.6"/>')
    for (x, y, rx, ry) in [(160, 1980, 46, 28), (520, 2080, 36, 22), (1560, 2040, 52, 30), (2050, 1950, 40, 24), (1080, 2100, 30, 18)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    # roots
    o.append(f'<path d="M-260 {FLOOR+10} q-20 60 10 110 q20 40 -10 80 M2280 {FLOOR+10} q30 50 0 100" fill="none" stroke="#6a4027" stroke-width="7" stroke-linecap="round"/>')
    # pond basin (mud) + bottom
    o.append(f'<path d="{basin_path()}" fill="#5e3a22" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M{P0+140} {POND_B-8} H{P1-150}" stroke="#7a5236" stroke-width="10" stroke-linecap="round"/>')
    for x in (900, 1010, 1230):
        o.append(f'<ellipse cx="{x}" cy="{POND_B-6}" rx="20" ry="9" fill="#7d7f8c" stroke="{OL}" stroke-width="4"/>')
    # cup
    o.append(f'<rect x="{CUP0}" y="{FLOOR-2}" width="{CUP1-CUP0}" height="{CUP_B-FLOOR+8}" fill="#1e1a26"/>')
    o.append(f'<path d="M{CUP0} {FLOOR+4} V{CUP_B+6} H{CUP1} V{FLOOR+4}" fill="none" stroke="#f4f6fa" stroke-width="7"/>')
    o.append(f'<path d="M{CUP0-4} {FLOOR+4} V{CUP_B+10} H{CUP1+4} V{FLOOR+4}" fill="none" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def grass_top():
    o = []
    for a, b in ((-900, P0 - 34), (P1 + 34, CUP0), (CUP1, 2900)):
        o.append(f'<rect x="{a}" y="{FLOOR-4}" width="{b-a}" height="22" fill="#6dbb4f" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<rect x="{a+3}" y="{FLOOR-1}" width="{max(0, b-a-6)}" height="6" fill="#8fd46c"/>')
    # banks: grass curling down into the pond
    o.append(f'<path d="M{P0-36} {FLOOR-4} Q {P0-6} {FLOOR} {P0+18} {FLOOR+26}" stroke="{OL}" stroke-width="22" fill="none" stroke-linecap="round"/>'
             f'<path d="M{P0-36} {FLOOR-4} Q {P0-6} {FLOOR} {P0+18} {FLOOR+26}" stroke="#6dbb4f" stroke-width="12" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M{P1+36} {FLOOR-4} Q {P1+6} {FLOOR} {P1-18} {FLOOR+26}" stroke="{OL}" stroke-width="22" fill="none" stroke-linecap="round"/>'
             f'<path d="M{P1+36} {FLOOR-4} Q {P1+6} {FLOOR} {P1-18} {FLOOR+26}" stroke="#6dbb4f" stroke-width="12" fill="none" stroke-linecap="round"/>')
    return "".join(o)


def water(ctx, t):
    cid = ctx.uid("pw")
    ctx.defs.append(f'<clipPath id="{cid}"><path d="{basin_path()}"/></clipPath>')
    o = [f'<g clip-path="url(#{cid})">',
         f'<rect x="{P0-60}" y="{WS}" width="{P1-P0+120}" height="{POND_B-WS+20}" fill="url(#water2)" opacity="0.82"/>',
         f'<path d="M{P0-60} {WS} ' + " ".join(f"Q {x+30} {WS + 5*math.sin(t*3 + x/40):.1f} {x+60} {WS}" for x in range(P0 - 60, P1 + 60, 60)) + f' V{WS+14} H{P0-60}Z" fill="#9fe0ff" opacity="0.6"/>',
         f'<path d="M{P0} {WS+60} H{P1}" stroke="#ffffff" stroke-width="5" opacity="0.15" stroke-dasharray="60 90"/>',
         '</g>',
         f'<path d="M{P0-20} {WS} H{P1+20}" stroke="#e8f8ff" stroke-width="4" opacity="0.8"/>']
    # lily pads
    for x, s in ((1130, 1.0), (1390, 0.8), (760, 0.7)):
        o.append(f'<ellipse cx="{x}" cy="{WS-1}" rx="{40*s:.0f}" ry="{9*s:.0f}" fill="#4f9e4c" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{x} {WS-1} l{30*s:.0f} -4" stroke="#7cc65c" stroke-width="4"/>')
    o.append(f'<g transform="translate(1130 {WS-10})"><circle r="9" fill="#ff9ac0" stroke="{OL}" stroke-width="3"/><circle r="4" fill="#ffd23a"/></g>')
    return "".join(o)


def reeds(t):
    o = []
    for bx, n in ((P0 - 10, 4), (P1 + 6, 5)):
        for k in range(n):
            x = bx + k * 14 - n * 7
            hgt = 120 + 30 * ((k * 7) % 3)
            sway = 6 * math.sin(t * 2 + k)
            o.append(f'<path d="M{x} {FLOOR+10} Q {x+sway/2:.1f} {FLOOR-hgt/2} {x+sway:.1f} {FLOOR-hgt}" stroke="{OL}" stroke-width="9" fill="none" stroke-linecap="round"/>'
                     f'<path d="M{x} {FLOOR+10} Q {x+sway/2:.1f} {FLOOR-hgt/2} {x+sway:.1f} {FLOOR-hgt}" stroke="#6aa84f" stroke-width="4" fill="none" stroke-linecap="round"/>')
            if k % 2 == 0:
                o.append(f'<rect x="{x+sway-7:.1f}" y="{FLOOR-hgt+6}" width="14" height="40" rx="7" fill="#8a5a2a" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


# ---------------------------------------------------------------- camera
def _c(cx, z, fl=1400):
    return (cx, FLOOR - (fl - 960) / z, z)


CK = [(0.0, _c(480, 1.46)), (0.62, _c(500, 1.44)), (1.65, _c(1700, 1.40)), (2.1, _c(1760, 1.75, 1400)), (2.95, _c(1772, 1.9, 1390)),
      (3.35, _c(470, 1.46)), (4.7, _c(480, 1.50)), (5.7, _c(500, 1.42)), (6.1, _c(560, 1.36, 1560)), (6.75, _c(640, 1.40, 1500)),
      (7.5, _c(620, 1.44)), (8.3, _c(470, 1.50)), (9.2, _c(480, 1.62, 1420)), (9.95, _c(490, 1.52)), (10.25, _c(600, 1.40)),
      (10.9, _c(580, 1.42)), (11.25, _c(400, 1.55)), (12.2, _c(470, 1.50)), (12.85, _c(560, 1.42)), (13.3, _c(650, 1.42)),
      (14.15, _c(620, 1.42)), (14.6, _c(480, 1.56)), (15.36, _c(480, 1.62, 1440)), (15.45, _c(540, 1.48)),
      (17.15, _c(1740, 1.65, 1420)), (17.6, _c(1790, 2.0, 1380)), (18.2, _c(1790, 2.0, 1380)), (T_BACK1, _c(430, 1.48)),
      (19.3, _c(430, 1.42, 1540)), (20.4, _c(410, 1.50)), (DUR, _c(400, 1.54))]
SHAKES = [(N_IMP, 3, 0.15), (T_BUMP0 + 0.15, 7, 0.25), (G1[3], 9, 0.3), (T_B1LAND, 6, 0.25), (7.65, 6, 0.3), (7.95, 6, 0.3),
          (G2[3], 7, 0.25), (G3[3], 4, 0.2), (T_PLACE4 + 0.1, 8, 0.25), (G4[3], 12, 0.35), (SKIPS[2][0], 6, 0.25),
          (T_CUP, 5, 0.25), (T_JUMP1, 10, 0.3)]


def camera(t):
    cx, cy, z = kf(t, CK)
    # follow Nibbo's ball in flight
    if N_IMP < t < 1.9:
        bx = nb_ball(t)[0]
        w = seg(t, N_IMP, N_IMP + 0.25) * (1 - seg(t, 1.6, 1.9))
        cx = lerp(cx, cl(bx + 60, 480, 1760), w)
    if G4[3] < t < 17.3:
        bx = b4_ball(t)[0]
        w = seg(t, G4[3], G4[3] + 0.12) * (1 - seg(t, 17.0, 17.3))
        cx = lerp(cx, cl(bx + 80, 480, 1760), w)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


def ball_list(t):
    out = []
    for fn in (nb_ball, b1_ball, b2_ball, b4_ball):
        r = fn(t)
        if r is not None:
            out.append((fn, r))
    return out


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g = grumpo_state(t)
    n = nibbo_state(t)
    d = duck_state(t)
    balls = ball_list(t)
    L = [background(t, ctx), ground(t, ctx)]
    # under-water things
    for fn, (x, y, rot, layer) in balls:
        if layer in ("under", "cup"):
            L.append(golf_ball(x, y, rot))
    duck_ball = 0 if T_CATCH <= t < T_DROP3 + 0.04 else None
    L.append(draw_duck(d, t, duck_ball))
    L.append(water(ctx, t))
    L.append(grass_top())
    L.append(flag(t))
    L.append(reeds(t))
    # club head stuck in the green
    ch = club_head_fly(t)
    if ch:
        L.append(club_head(ch[0], ch[1] - 14, ch[2], "big", 1.0))
        if T_HEAD_LAND <= t < T_HEAD_LAND + 0.4:
            L.append(dust(1975, FLOOR, t, T_HEAD_LAND, 0.8))
    # tee + bag
    L.append(tee_peg(TEE_X))
    L.append(golf_bag(60))
    # tossed big-club shaft
    if T_TOSS0 <= t < T_TOSS1:
        q = seg(t, T_TOSS0, T_TOSS1)
        sx_, sy_ = arc(q, (GX + 140, FLOOR - 260), (-200, FLOOR - 40), 220)
        L.append(club(sx_, sy_, 900 * q, L_BIG, "big", True))
    L.append(draw_nibbo(ctx, n, t))
    L.append(draw_grumpo(ctx, g, t))
    if T_SNATCH <= t < T_TOSS0:   # headless shaft still in the right hand
        L.append(club(g["x"] + GR + 20, g["y"] - GR, -60, L_BIG, "big", True))
    # top-layer balls + trails
    for fn, (x, y, rot, layer) in balls:
        if layer != "top":
            continue
        moving = (fn is nb_ball and N_IMP < t < NB_LAND) or (fn is b1_ball and G1[3] < t < T_B1LAND) or \
                 (fn is b2_ball and G3[3] < t < T_CATCH) or (fn is b4_ball and G4[3] < t < SKIPS[-1][0])
        if moving:
            L.append(ball_trail([fn(t - 0.012 * k)[:2] for k in range(1, 7)]))
        L.append(golf_ball(x, y, rot))
    # nibbo's thrown-back club
    if T_THROW0 + 0.1 <= t < T_THROW1:
        q = seg(t, T_THROW0 + 0.1, T_THROW1)
        x, y = arc(q, (g["x"] - GR - 20, g["y"] - 60), (n["x"] + 96, n["y"] - 70), 120)
        L.append(club(x, y, -95 + 720 * q, L_TINY, "tiny", False))
    # effects
    L.append(impact_at(TEE_X - 6, TEE_BY, t, N_IMP, 0.18, 0.5))
    L.append(impact_at(TEE_X - 6, TEE_BY, t, G1[3], 0.25, 0.9))
    L.append(dust(TEE_X, FLOOR, t, G1[3], 1.0, 0.5, "#9be07a", "#4f9e4c"))
    L.append(impact_at(TEE_X - 6, TEE_BY, t, G2[3], 0.22, 0.7, "#e8eef8"))
    L.append(impact_at(TEE_X - 6, TEE_BY, t, G3[3], 0.2, 0.6))
    L.append(impact_at(TEE_X - 6, TEE_BY, t, G4[3], 0.3, 1.1))
    L.append(dust(NB_XL, FLOOR, t, NB_LAND, 0.5, 0.4, "#c8f0a8", "#6dbb4f"))
    hx, hy = duck_head_pt(duck_state(T_B1LAND))
    L.append(impact_at(hx, hy - 34, t, T_B1LAND, 0.25, 0.7))
    L.append(splash(960, t, T_B1WATER, 0.5, 0.45))
    L.append(ripple(960, t, T_B1WATER, 1.0))
    L.append(splash(DX - 40, t, T_DIVE1 - 0.05, 0.8, 0.5))
    L.append(ripple(DX, t, T_DIVE1, 1.2))
    L.append(splash(DX, t, T_DLEAP0, 0.7, 0.45))
    L.append(splash(DX, t, T_DLAND, 1.0, 0.5))
    L.append(ripple(DX, t, T_DLAND, 1.3))
    bx3 = duck_head_pt(duck_state(T_DROP3 + 0.04), -88, -52)[0]
    L.append(splash(bx3, t, T_B3WATER, 0.45, 0.4))
    sk = _SK or skip_pts()
    for i in (1, 3, 4, 5):
        L.append(splash(sk[i][1], t, sk[i][0], 0.45 - 0.05 * (i > 3), 0.4))
        L.append(ripple(sk[i][1], t, sk[i][0], 0.8))
    L.append(impact_at(sk[2][1], sk[2][2], t, sk[2][0], 0.25, 0.8))
    L.append(dust(sk[6][1], FLOOR, t, sk[6][0], 0.6, 0.4, "#c8f0a8", "#6dbb4f"))
    L.append(impact_at(CUPX, FLOOR - 10, t, T_CUP, 0.3, 0.9, "#fff27a"))
    if T_CUP <= t < T_CUP + 0.6:
        L.append(f'<g transform="translate({CUPX} {FLOOR-90}) scale(1.1)">{star_twinkle(0, 0, seg(t, T_CUP, T_CUP + 0.6))}</g>')
    # duck dizzy stars
    if t >= SKIPS[2][0]:
        hx, hy = duck_head_pt(d)
        L.append(dizzy_stars(hx, hy - 50, 60, t, 1.0))
    # symbols
    L.append(sym(nb_ball(t)[0], FLOOR - 90, "!", seg(t, NB_STOP + 0.05, NB_STOP + 0.55), "#ffb020", 0.6))
    L.append(sym(g["x"] + 120, g["y"] - 170, "?", seg(t, 6.0, 6.6), "#3a7ad6", 0.8))
    L.append(sym(hx if False else duck_head_pt(d)[0] - 20, duck_head_pt(d)[1] - 70, "!", seg(t, T_B1LAND + 0.05, T_B1LAND + 0.5), "#d62d20", 0.7))
    L.append(sym(g["x"] + 110, g["y"] - 170, "?", seg(t, 10.3, 10.9), "#3a7ad6", 0.9))
    L.append(sym(g["x"] + 110, g["y"] - 170, "!", seg(t, T_CATCH + 0.02, T_CATCH + 0.5), "#d62d20", 0.9))
    L.append(sym(g["x"] + 100, g["y"] - 180, "!", seg(t, T_BACK1 + 0.05, T_BACK1 + 0.5), "#ffb020", 1.1))
    L.append(sym(n["x"], n["y"] - 170, "!", seg(t, T_SNATCH, T_SNATCH + 0.4), "#d62d20", 0.7))

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#10121a" stop-opacity="0"/><stop offset="1" stop-color="#10121a" stop-opacity="0.28"/></radialGradient>'
           f'{"".join(ctx.defs)}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Can Grumpo get it", "OVER THE POND?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "tweet", 0.25, 1.3)
    sfx(0.05, "snore", 0.25, 1.6)
    sfx(N_B0, "whoosh", 0.25, 1.6)
    sfx(N_IMP - 0.04, "whoosh", 0.4, 1.5)
    sfx(N_IMP, "golf_hit", 0.7, 1.25)
    sfx(N_IMP + 0.1, "slide_up", 0.25, 1.4)
    sfx(NB_LAND, "thud", 0.4, 1.6)
    sfx(NB_LAND + 0.25, "tap", 0.3, 0.8)
    sfx(1.9, "ball_roll", 0.35, 1.4)
    sfx(NB_STOP, "suspense", 0.35, 1.3)
    sfx(NB_STOP + 0.4, "gasp", 0.4, 1.4)
    sfx(2.65, "cheer", 0.35, 1.8)
    sfx(2.9, "grumble", 0.6, 0.9)
    sfx(T_BUMP0 + 0.12, "bonk", 0.7, 0.8)
    sfx(T_BUMP0 + 0.14, "boing", 0.6, 1.3)
    sfx(T_BUMP1 + 0.2, "thud", 0.5, 1.4)
    sfx(T_PLACE1, "pop", 0.5, 1.2)
    sfx(T_WAG0, "wobble", 0.5, 1.1)
    sfx(G1[0], "strain", 0.5, 0.9)
    sfx(G1[2] - 0.08, "whoosh", 0.8, 0.7)
    sfx(G1[3], "golf_hit", 1.0, 0.85)
    sfx(G1[3] + 0.01, "squish", 0.4, 0.8)
    sfx(G1[3] + 0.08, "slide_up", 0.5, 1.0)
    sfx(6.2, "slide_down", 0.55, 1.0)
    sfx(T_B1LAND, "bonk", 0.9, 1.0)
    sfx(T_B1LAND + 0.05, "squeak", 0.4, 1.1)
    sfx(T_QUACK1, "quack", 0.9, 1.0)
    sfx(T_QUACK2, "quack", 1.0, 0.9)
    sfx(7.33, "laugh", 0.4, 1.6)
    sfx(7.62, "thud", 0.6, 0.8)
    sfx(7.95, "thud", 0.6, 0.75)
    sfx(7.65, "grumble", 0.6, 0.8)
    sfx(T_SHAKE0, "shaker", 0.4, 1.4)
    sfx(T_B1WATER, "splash_small", 0.7, 1.2)
    sfx(T_B1WATER + 0.2, "bubbles", 0.4, 1.3)
    sfx(T_PLACE2, "pop", 0.5, 1.2)
    sfx(T_LICK0 + 0.15, "slurp", 0.4, 1.4)
    sfx(T_LICK0 + 0.35, "wind", 0.45, 1.2)
    sfx(T_AIM0 + 0.05, "squint" if False else "squeak", 0.3, 0.7)
    sfx(G2[0], "strain", 0.45, 0.95)
    sfx(G2[2], "whoosh", 0.8, 0.75)
    sfx(G2[3], "snap", 0.9, 1.0)
    sfx(G2[3] + 0.04, "zoom", 0.5, 1.2)
    sfx(T_DIVE0 + 0.05, "quack", 0.6, 1.3)
    sfx(T_DIVE1 - 0.05, "splash_small", 0.6, 1.0)
    sfx(T_DIVE1 + 0.1, "bubbles", 0.5, 1.0)
    sfx(10.32, "laugh", 0.3, 1.6)
    sfx(T_TIP, "tink", 0.5, 1.1)
    sfx(T_TIP + 0.12, "tap", 0.35, 1.0)
    sfx(T_HEAD_LAND, "clank", 0.35, 1.2)
    sfx(T_UP0 + 0.05, "bubbles", 0.35, 1.2)
    sfx(T_OFFER0, "hop", 0.5, 1.3)
    sfx(T_OFFER1, "ding", 0.35, 1.5)
    sfx(T_SNATCH, "whoosh", 0.6, 1.3)
    sfx(T_SNATCH + 0.02, "snap", 0.4, 1.5)
    sfx(T_TOSS0, "whoosh", 0.5, 0.9)
    sfx(T_TOSS1, "clatter", 0.4, 1.0)
    sfx(T_PICK1, "pop", 0.5, 1.2)
    sfx(T_CROUCH0 + 0.05, "squish", 0.6, 0.8)
    sfx(G3[1] - 0.05, "whoosh", 0.5, 1.2)
    sfx(G3[3], "golf_hit", 0.9, 1.1)
    sfx(G3[3] + 0.1, "slide_up", 0.35, 1.3)
    sfx(T_DLEAP0, "splash_small", 0.5, 1.2)
    sfx(T_DLEAP0 + 0.04, "wingflap", 0.6, 1.0)
    sfx(T_CATCH, "gulp", 0.6, 1.4)
    sfx(T_CATCH + 0.05, "gasp", 0.5, 0.9)
    sfx(T_DLAND, "splash", 0.6, 1.2)
    sfx(13.4, "laugh", 0.35, 1.6)
    sfx(13.6, "rumble", 0.6, 1.0)
    sfx(13.65, "grumble", 0.8, 0.75)
    sfx(13.8, "quack", 0.5, 1.15)
    sfx(T_DROP3, "plop", 0.7, 1.0)
    sfx(T_B3WATER, "splash_small", 0.5, 1.3)
    sfx(T_B3WATER + 0.2, "bubbles", 0.4, 1.4)
    sfx(T_PLACE4 + 0.1, "thud", 0.8, 0.85)
    sfx(T_LOW0, "squish", 0.4, 0.7)
    sfx(T_LOW0 + 0.05, "suspense", 0.3, 0.9)
    sfx(G4[2] - 0.04, "whoosh", 0.9, 0.65)
    sfx(G4[3], "golf_hit", 1.0, 0.95)
    sfx(G4[3] + 0.02, "zoom", 0.6, 1.0)
    sk = skip_pts()
    for i, p in ((1, 1.0), (3, 1.1), (4, 1.2), (5, 1.3)):
        sfx(sk[i][0], "skip", 0.8, p)
    sfx(sk[2][0], "bonk", 0.9, 1.3)
    sfx(sk[2][0] + 0.03, "quack", 0.7, 0.75)
    sfx(sk[6][0], "thud", 0.35, 1.6)
    sfx(sk[6][0] + 0.1, "ball_roll", 0.45, 1.3)
    sfx(T_ROLL_END, "tink", 0.5, 1.3)
    sfx(T_HOP_END + 0.02, "cup_plunk", 1.0, 1.0)
    sfx(T_CUP + 0.15, "ding", 0.8, 1.0)
    sfx(T_CUP + 0.3, "shine", 0.4, 1.2)
    sfx(T_BACK0, "whoosh", 0.4, 1.0)
    sfx(T_BACK1 + 0.05, "gasp", 0.6, 0.85)
    sfx(T_JUMP0, "boing", 0.7, 0.9)
    sfx(T_JUMP0 + 0.1, "cheer", 0.6, 1.0)
    sfx(T_JUMP1, "thud", 0.8, 0.8)
    k = 0
    tt = T_BACK1 + 0.4 + 0.09
    while tt < T_THROW0:
        sfx(tt, "clap", 0.45, 1.0 + 0.05 * (k % 3))
        tt += math.pi / 17
        k += 1
    sfx(T_TWIRL0, "whirr", 0.5, 1.3)
    sfx(T_THROW0 + 0.1, "whoosh", 0.4, 1.4)
    sfx(T_THROW1, "pop", 0.6, 1.2)
    sfx(T_THROW1 + 0.4, "tweet", 0.35, 1.5)
    sfx(21.2, "quack", 0.4, 0.8)
