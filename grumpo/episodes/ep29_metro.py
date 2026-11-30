"""Grumpo & Nibbo — Episode 29: 1 empty seat on the METRO (metro car cross-section, inertia loop, 60 fps).

Cut-away side view of a metro car running through a tunnel: one shiny orange seat on the back wall, two doors' worth
of platform seen through the windows when the train stops, bogies + rails below the floor.
Every stop the train BRAKES (everyone slides forward / right) and every departure it ACCELERATES (everyone slides back / left).
  LOOP 1: both lunge at the seat, bonk heads; brake -> both slide into the front wall (Nibbo pancaked by Grumpo);
          departure -> both slide to the back wall (Nibbo slaps onto Grumpo's face). Seat still empty.
  LOOP 2: Grumpo hops off Nibbo's head to the seat and crouches to sit... Nibbo waits BEHIND the seat (idea !),
          the brake sends Grumpo flying away and slides Nibbo straight into the seat. Grumpo tries to pull him out;
          the departure jerk rips Grumpo away. Nibbo keeps the seat.
  LOOP 3: Grumpo copies the trick: surf pose behind the seat; the brake surfs him in, Nibbo pops out like a cork.
          Grumpo wins the seat, crosses his arms, rides in bliss with his eyes closed.
  STOP 4: the platform sign is a purple house with Grumpo's face (= his stop). Nibbo points and taps him;
          Grumpo shoos him away without opening his eyes. Nibbo shrugs, hops out and waves. Grumpo finally looks,
          panics, hops to the door -> it shuts in his face (BONK). Departure slides him to the back wall while his
          stop (and Nibbo, waving) slides away. He climbs back into the seat at last... next brake: off he slides.
Structure: M loop (every stop = brake/departure, one detail changes per loop) + stop counter.
Ending: prize worthless (the seat cost him his stop).
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 20.8
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

LW, RW = 100, 1000          # inner faces of the end walls
TOPC = 770                  # ceiling cut
WALL_TOP = 850
BACK = 1640                 # back wall meets floor
FLOOR = 1690                # ball bottoms
SEATX, SEAT_TOP = 540, 1546
GSEAT_Y = SEAT_TOP - GR
NSEAT_Y = SEAT_TOP - NR
WIN_A = (130, 975, 390, 1250)
WIN_B = (440, 975, 640, 1195)
WIN_C = (905, 975, 978, 1250)
DOOR = (690, 960, 870, 1640)
DOOR_MID = 780
STRAPS = [420, 540, 660, 780, 900]
BAR_Y, STRAP_L = 1080, 140


def gy(sy=1.0):
    return FLOOR - GR * sy


def ny(sy=1.0):
    return FLOOR - NR * sy


# ---------------------------------------------------------------- timeline
BR = [(1.30, 2.05), (4.85, 5.65), (8.95, 9.60), (12.90, 13.50), (19.45, 20.35)]
AC = [(2.95, 3.90), (7.20, 8.10), (11.10, 12.00), (17.55, 18.45)]
STOPS = [b[1] for b in BR]
DOORS = [(2.15, 2.60), (5.75, 6.90), (9.70, 10.75), (13.60, 16.62)]
V = 2800.0

T_LUNGE, T_COLL = 0.55, 0.95
T_NIDEA = 4.4
T_GSTEP = 4.1
T_NSEAT = 5.25
T_TUG0, T_TUG1 = 6.35, 7.2
T_GIDEA = 8.25
T_NSWEAT = 8.6
T_POP = 9.17
T_GSEAT = 9.25
T_NWALL = 9.5
T_NFLOOR = 9.85
T_ARMS = 9.9
T_BLISS = 11.6
T_NSEE = 13.85
T_TAP0, T_TAP1 = 14.1, 14.6
T_SHOO0, T_SHOO1 = 14.3, 14.85
T_SHRUG = 14.85
T_NHOP0, T_NHOP1 = 15.2, 15.55
T_GLOOK = 15.75
T_GPANIC = 16.25
T_GHOP0, T_GBONK = 16.45, 16.95
T_GLAND = 17.35
T_GSEAT2 = 19.25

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
    """keys: (t, (x, y, sx, sy, rot), ease, hop). Returns interpolated tuple (hop added to y)."""
    if t <= keys[0][0]:
        return keys[0][1]
    for k0, k1 in zip(keys, keys[1:]):
        if t <= k1[0]:
            p = seg(t, k0[0], k1[0])
            e = EASE[k1[2]](p)
            a, b = k0[1], k1[1]
            v = [lerp(x, y, e) for x, y in zip(a, b)]
            v[1] -= k1[3] * math.sin(math.pi * p)
            return tuple(v)
    return keys[-1][1]


def rnd(i, k=0):
    v = math.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return v - math.floor(v)


# ---------------------------------------------------------------- train motion
def vel(t):
    if t < BR[0][0]:
        return V
    for i, (b0, b1) in enumerate(BR):
        a = AC[i] if i < len(AC) else None
        nb = BR[i + 1][0] if i + 1 < len(BR) else 1e9
        if b0 <= t < b1:
            return V * (1 - seg(t, b0, b1)) ** 1.3
        if t >= b1 and (a is None or t < a[0]):
            return 0.0
        if a and a[0] <= t < a[1]:
            return V * eio(seg(t, a[0], a[1]))
        if a and a[1] <= t < nb:
            return V
    return 0.0


_DT = 1 / 600
_POS = [0.0]
for _i in range(int((DUR + 1.5) / _DT)):
    _POS.append(_POS[-1] + vel(_i * _DT) * _DT)


def pos(t):
    i = int(cl(t, 0, DUR + 1.4) / _DT)
    return _POS[i]


STA = [pos(s) for s in STOPS]


def door_open(t):
    for o0, c0 in DOORS:
        if o0 <= t < c0 + 0.32:
            return eio(seg(t, o0, o0 + 0.35)) * (1 - eio(seg(t, c0, c0 + 0.3)))
    return 0.0


def strap_ang(t):
    a = 0.06 * math.sin(t * 4.5) * vel(t) / V
    for b0, _ in BR:
        if t >= b0:
            d = t - b0
            a += 0.55 * math.exp(-2.0 * d) * math.sin(6.5 * d)
    for a0, _ in AC:
        if t >= a0:
            d = t - a0
            a -= 0.5 * math.exp(-2.0 * d) * math.sin(6.5 * d)
    return a


def strap_handle(i, t):
    x = STRAPS[i]
    a = strap_ang(t) * (1 + 0.08 * ((i * 37) % 5 - 2))
    return x + STRAP_L * math.sin(a), BAR_Y + STRAP_L * math.cos(a), a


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


def puffs(x, y, t, t0, t1, dirx=-1, sc=1.0):
    if not (t0 <= t < t1):
        return ""
    o = []
    for k in range(3):
        q = ((t - t0) * 2.0 + k / 3) % 1
        xx = x + dirx * (20 + 80 * q) * sc
        yy = y - (10 + 60 * q) * sc
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{(10+12*q)*sc:.1f}" fill="#ffffff" stroke="#c8c2d8" stroke-width="{3*sc:.1f}" opacity="{0.9*(1-q):.2f}"/>')
    return "".join(o)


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


def sweat(x, y, t, op):
    if op <= 0:
        return ""
    q = (t * 1.6) % 1
    return (f'<g transform="translate({x:.1f} {y + 30*q:.1f})" opacity="{op*(1-q*0.6):.2f}">'
            '<path d="M0 -26 Q 16 0 0 12 Q -16 0 0 -26Z" fill="#8fd8ff" stroke="#2a6a9a" stroke-width="4"/>'
            '<ellipse cx="-4" cy="0" rx="3" ry="5" fill="#fff"/></g>')


def sparkle(x, y, t, period=0.9, ph=0.0, sc=1.0):
    p = ((t + ph) % period) / period
    s = star_twinkle(0, 0, p)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f})">{s}</g>' if s else ""


# ---------------------------------------------------------------- outside (tunnel + stations)
SCOL = ["#4fb85e", "#3d8fe0", "#ff9a2a", "#8a5ad6", "#ff6fa8"]


def sign_icon(k, ctx):
    if k == 0:   # tree
        return ('<rect x="-7" y="6" width="14" height="26" rx="3" fill="#8a5a3a" stroke="#221c2e" stroke-width="4"/>'
                '<circle cx="0" cy="-10" r="26" fill="#5aa957" stroke="#221c2e" stroke-width="5"/><circle cx="-8" cy="-18" r="8" fill="#79c46d"/>')
    if k == 1:   # fish
        return ('<path d="M-30 0 Q -6 -26 22 0 Q -6 26 -30 0Z" fill="#3d8fe0" stroke="#221c2e" stroke-width="5" stroke-linejoin="round"/>'
                '<path d="M20 0 L36 -16 L36 16Z" fill="#3d8fe0" stroke="#221c2e" stroke-width="5" stroke-linejoin="round"/><circle cx="-14" cy="-4" r="4" fill="#221c2e"/>')
    if k == 2:   # sun
        rays = "".join(f'<line x1="{30*math.cos(a):.1f}" y1="{30*math.sin(a):.1f}" x2="{40*math.cos(a):.1f}" y2="{40*math.sin(a):.1f}" stroke="#ff9a2a" stroke-width="6" stroke-linecap="round"/>'
                       for a in [i * math.pi / 4 for i in range(8)])
        return rays + '<circle r="22" fill="#ffd23a" stroke="#221c2e" stroke-width="5"/>'
    if k == 3:   # Grumpo's home: purple house with a tiny grumpy face
        return ('<path d="M-40 -6 L0 -42 L40 -6Z" fill="#5b2fa6" stroke="#221c2e" stroke-width="5" stroke-linejoin="round"/>'
                '<rect x="-30" y="-8" width="60" height="46" fill="#b48cf0" stroke="#221c2e" stroke-width="5"/>'
                '<circle cx="0" cy="14" r="17" fill="#9466e0" stroke="#221c2e" stroke-width="4"/>'
                '<path d="M-12 7 l8 4 M12 7 l-8 4" stroke="#1a0a2e" stroke-width="4" stroke-linecap="round"/>'
                '<circle cx="-6" cy="15" r="3" fill="#1a0a2e"/><circle cx="6" cy="15" r="3" fill="#1a0a2e"/>'
                '<path d="M-6 25 q6 -4 12 0" fill="none" stroke="#1a0a2e" stroke-width="3" stroke-linecap="round"/>')
    return ('<g>' + "".join(f'<circle cx="{16*math.cos(i*1.2566):.1f}" cy="{16*math.sin(i*1.2566):.1f}" r="14" fill="#ff8fc0" stroke="#221c2e" stroke-width="4"/>' for i in range(5))
            + '<circle r="10" fill="#ffd23a" stroke="#221c2e" stroke-width="4"/></g>')


def station(k, sh, ctx):
    col = SCOL[k]
    x0, x1 = sh - 900, sh + 1900
    o = [f'<rect x="{x0}" y="900" width="{x1-x0}" height="760" fill="#f1e9d4"/>']
    # tiles
    for gx in range(int(x0) - int(x0) % 60, int(x1), 60):
        o.append(f'<line x1="{gx}" y1="900" x2="{gx}" y2="1560" stroke="#ddd2b6" stroke-width="3"/>')
    for gy_ in range(930, 1560, 50):
        o.append(f'<line x1="{x0}" y1="{gy_}" x2="{x1}" y2="{gy_}" stroke="#ddd2b6" stroke-width="3"/>')
    o.append(f'<rect x="{x0}" y="1010" width="{x1-x0}" height="34" fill="{col}" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="{x0}" y="1500" width="{x1-x0}" height="60" fill="#d8ccad"/>')
    # pillars
    for px in (-420, 1180, 1700):
        X = sh + px
        o.append(f'<rect x="{X-40}" y="900" width="80" height="660" fill="#c9bfa8" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{X-40}" y="900" width="22" height="660" fill="#e2d9c2"/>')
    # station sign (seen through window A)
    for sx_ in (260, 1460, -640):
        X = sh + sx_
        o.append(f'<g transform="translate({X:.1f} 1180) scale(1.12)"><rect x="-96" y="-50" width="192" height="100" rx="18" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="-86" y="-40" width="172" height="80" rx="12" fill="none" stroke="{col}" stroke-width="7"/>'
                 f'<g transform="scale(0.95)">{sign_icon(k, ctx)}</g></g>')
    # wall lamps
    for lx in (-200, 560, 980, 1320):
        X = sh + lx
        o.append(f'<rect x="{X-50}" y="920" width="100" height="22" rx="10" fill="#fffbe0" stroke="{OL}" stroke-width="4"/>')
    # platform floor + yellow safety line
    o.append(f'<rect x="{x0}" y="1556" width="{x1-x0}" height="100" fill="#b7b2a6" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{x0}" y="1612" width="{x1-x0}" height="14" fill="#ffd23a"/>')
    for dx in range(int(x0) - int(x0) % 30, int(x1), 30):
        o.append(f'<circle cx="{dx+15}" cy="1619" r="3" fill="#d9a800"/>')
    return "".join(o)


def outside(t, ctx, extra=""):
    p = pos(t)
    v = vel(t)
    o = [f'<rect x="-600" y="850" width="2300" height="900" fill="#262a3a"/>']
    # tunnel wall: ribs + cables + passing lamps (streak with speed)
    for j in range(-2, 7):
        x = (-p) % 300 + j * 300
        o.append(f'<rect x="{x:.1f}" y="850" width="34" height="900" fill="#20232f"/>')
    o.append('<path d="M-600 1040 H1700 M-600 1062 H1700 M-600 1400 H1700" stroke="#1a1c26" stroke-width="9" fill="none"/>')
    streak = 20 + v * 0.07
    for j in range(-2, 5):
        x = (-p) % 640 + j * 640
        o.append(f'<rect x="{x:.1f}" y="1106" width="{streak:.1f}" height="22" rx="11" fill="#ffe9a8" opacity="0.95"/>'
                 f'<rect x="{x-10:.1f}" y="1096" width="{streak+20:.1f}" height="42" rx="21" fill="#ffe9a8" opacity="0.25"/>')
    for k in range(len(STA)):
        sh = STA[k] - p
        if -2800 < sh < 2600:
            o.append(station(k, sh, ctx))
    o.append(extra)
    cid = ctx.uid("op")
    ctx.defs.append(f'<clipPath id="{cid}">'
                    f'<path d="{rrp(*WIN_A, 26)}"/><path d="{rrp(*WIN_B, 26)}"/><path d="{rrp(*WIN_C, 18)}"/>'
                    f'<rect x="{DOOR[0]}" y="{DOOR[1]}" width="{DOOR[2]-DOOR[0]}" height="{DOOR[3]-DOOR[1]}"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{"".join(o)}</g>'


# ---------------------------------------------------------------- interior
def door_panels(t, ctx):
    d = door_open(t)
    w = (DOOR[2] - DOOR[0]) / 2
    o = []
    for side in (-1, 1):
        x0 = DOOR[0] if side < 0 else DOOR_MID
        x0 += side * w * d
        x1 = x0 + w
        gx0, gx1 = x0 + 16, x1 - 16
        frame = (f"M{x0:.1f} {DOOR[1]} H{x1:.1f} V{DOOR[3]} H{x0:.1f}Z "
                 f"M{gx0:.1f} 995 H{gx1:.1f} V1545 H{gx0:.1f}Z")
        o.append(f'<path d="{frame}" fill="#c3cdd4" fill-rule="evenodd" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<rect x="{gx0:.1f}" y="995" width="{gx1-gx0:.1f}" height="550" fill="#cfe8f5" opacity="0.22"/>')
        o.append(f'<path d="M{gx0+10:.1f} 1090 l40 -60 M{gx0+12:.1f} 1150 l50 -76" stroke="#ffffff" stroke-width="7" opacity="0.35" stroke-linecap="round"/>')
        ex = x1 if side < 0 else x0
        o.append(f'<rect x="{ex-5:.1f}" y="{DOOR[1]}" width="10" height="{DOOR[3]-DOOR[1]}" fill="#2a2d38"/>')
        o.append(f'<rect x="{x0+6:.1f}" y="1585" width="{w-12:.1f}" height="44" rx="6" fill="#9aa6b0" stroke="{OL}" stroke-width="3"/>')
    cid = ctx.uid("dc")
    ctx.defs.append(f'<clipPath id="{cid}"><rect x="{DOOR[0]}" y="{DOOR[1]}" width="{DOOR[2]-DOOR[0]}" height="{DOOR[3]-DOOR[1]}"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{"".join(o)}</g>'


def back_wall(t, ctx):
    mid = ctx.uid("wm")
    ctx.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-500" y="0" width="2200" height="2400">'
                    f'<rect x="-500" y="0" width="2200" height="2400" fill="#fff"/>'
                    f'<path d="{rrp(*WIN_A, 26)}" fill="#000"/><path d="{rrp(*WIN_B, 26)}" fill="#000"/><path d="{rrp(*WIN_C, 18)}" fill="#000"/>'
                    f'<rect x="{DOOR[0]}" y="{DOOR[1]}" width="{DOOR[2]-DOOR[0]}" height="{DOOR[3]-DOOR[1]}" fill="#000"/></mask>')
    o = [f'<rect x="{LW}" y="{WALL_TOP}" width="{RW-LW}" height="{BACK-WALL_TOP}" fill="#e6eeea"/>',
         f'<rect x="{LW}" y="1290" width="{RW-LW}" height="{BACK-1290}" fill="#5fb0aa"/>',
         f'<rect x="{LW}" y="1290" width="{RW-LW}" height="14" fill="#ffcc3a"/>',
         f'<rect x="{LW}" y="1580" width="{RW-LW}" height="{BACK-1580}" fill="#4a948f"/>',
         f'<path d="M{LW} 1290 H{RW} M{LW} 1304 H{RW}" stroke="{OL}" stroke-width="4"/>']
    for x in range(160, 1000, 120):
        o.append(f'<circle cx="{x}" cy="1440" r="4" fill="#4a948f"/>')
    o.append(f'<rect x="{LW}" y="{WALL_TOP}" width="{RW-LW}" height="60" fill="#d4dfda"/>')
    # ads strip above windows (picture-only posters)
    for (ax, c) in ((150, "#ffb3c7"), (470, "#bfe3ff")):
        o.append(f'<rect x="{ax}" y="{WALL_TOP+12}" width="200" height="40" rx="6" fill="{c}" stroke="{OL}" stroke-width="3"/>'
                 f'<circle cx="{ax+30}" cy="{WALL_TOP+32}" r="12" fill="#fff"/><rect x="{ax+55}" y="{WALL_TOP+24}" width="120" height="8" rx="4" fill="#ffffff"/><rect x="{ax+55}" y="{WALL_TOP+38}" width="80" height="6" rx="3" fill="#ffffff" opacity="0.7"/>')
    svg = f'<g mask="url(#{mid})">{"".join(o)}</g>'
    # window frames + glare
    f = []
    for wd, r in ((WIN_A, 26), (WIN_B, 26), (WIN_C, 18)):
        f.append(f'<path d="{rrp(*wd, r)}" fill="none" stroke="#c6d1cf" stroke-width="16"/>'
                 f'<path d="{rrp(wd[0]-8, wd[1]-8, wd[2]+8, wd[3]+8, r+8)}" fill="none" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="{rrp(wd[0]+8, wd[1]+8, wd[2]-8, wd[3]-8, max(4, r-8))}" fill="none" stroke="{OL}" stroke-width="4"/>')
        gx = wd[0] + 40
        f.append(f'<path d="M{gx} {wd[3]-30} l{min(90, wd[2]-wd[0]-50)} -110" stroke="#ffffff" stroke-width="10" opacity="0.18" stroke-linecap="round"/>')
    # door frame + lamp
    f.append(f'<rect x="{DOOR[0]-14}" y="{DOOR[1]-14}" width="{DOOR[2]-DOOR[0]+28}" height="{DOOR[3]-DOOR[1]+14}" fill="none" stroke="#c6d1cf" stroke-width="16"/>'
             f'<rect x="{DOOR[0]-22}" y="{DOOR[1]-22}" width="{DOOR[2]-DOOR[0]+44}" height="{DOOR[3]-DOOR[1]+22}" fill="none" stroke="{OL}" stroke-width="5"/>')
    blink = any(c0 - 0.45 <= t < c0 + 0.3 for _, c0 in DOORS)
    lamp = "#ff5040" if blink and (t * 6) % 1 < 0.6 else ("#6de07a" if door_open(t) > 0.5 else "#8a8f9c")
    f.append(f'<rect x="{DOOR_MID-34}" y="{DOOR[1]-58}" width="68" height="26" rx="12" fill="{lamp}" stroke="{OL}" stroke-width="5"/>')
    if lamp == "#ff5040":
        f.append(f'<circle cx="{DOOR_MID}" cy="{DOOR[1]-45}" r="48" fill="#ff5040" opacity="0.25"/>')
    return svg + "".join(f)


def car_shell(t):
    o = []
    # ceiling
    o.append(f'<rect x="{LW-60}" y="{TOPC}" width="{RW-LW+120}" height="{WALL_TOP-TOPC}" fill="#f1f2ee" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{LW+40}" y="{WALL_TOP-26}" width="{RW-LW-80}" height="16" rx="8" fill="#fffde8" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<rect x="{LW+40}" y="{WALL_TOP-12}" width="{RW-LW-80}" height="40" fill="#fffde8" opacity="0.25"/>')
    # end walls (cut section)
    for x0, x1 in ((LW - 60, LW), (RW, RW + 60)):
        o.append(f'<rect x="{x0}" y="{TOPC}" width="{x1-x0}" height="{1800-TOPC}" fill="#cdd5df" stroke="{OL}" stroke-width="6"/>')
        o.append(f'<rect x="{x0+12}" y="{TOPC+20}" width="{x1-x0-24}" height="{1760-TOPC-20}" fill="#b8c2ce"/>')
    # grab bar + hangers
    for hx in (200, 540, 880):
        o.append(f'<line x1="{hx}" y1="{WALL_TOP}" x2="{hx}" y2="{BAR_Y}" stroke="{OL}" stroke-width="12"/><line x1="{hx}" y1="{WALL_TOP}" x2="{hx}" y2="{BAR_Y}" stroke="#dfe5ec" stroke-width="5"/>')
    o.append(f'<line x1="{LW+10}" y1="{BAR_Y}" x2="{RW-10}" y2="{BAR_Y}" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
             f'<line x1="{LW+10}" y1="{BAR_Y}" x2="{RW-10}" y2="{BAR_Y}" stroke="#dfe5ec" stroke-width="10" stroke-linecap="round"/>'
             f'<line x1="{LW+10}" y1="{BAR_Y-3}" x2="{RW-10}" y2="{BAR_Y-3}" stroke="#ffffff" stroke-width="3"/>')
    # vertical poles near the end walls
    for px in (140, 960):
        o.append(f'<line x1="{px}" y1="{BAR_Y}" x2="{px}" y2="{BACK+20}" stroke="{OL}" stroke-width="18"/><line x1="{px}" y1="{BAR_Y}" x2="{px}" y2="{BACK+20}" stroke="#ffc93a" stroke-width="9"/>')
    return "".join(o)


def seat(t):
    return (f'<rect x="{SEATX-22}" y="1568" width="44" height="{BACK-1568+6}" fill="#9aa6b0" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{SEATX-80} {BACK} L{SEATX} 1572 L{SEATX+80} {BACK}" fill="none" stroke="#7b8792" stroke-width="10"/>'
            f'<rect x="{SEATX-85}" y="1392" width="170" height="160" rx="34" fill="#e0621a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{SEATX-70}" y="1404" width="140" height="132" rx="26" fill="#ff8a3a"/>'
            f'<path d="M{SEATX-50} 1420 q-4 50 0 96" stroke="#ffb27a" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<rect x="{SEATX-98}" y="1536" width="196" height="36" rx="16" fill="#ff8a3a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{SEATX-84}" y="1541" width="150" height="9" rx="4" fill="#ffb27a"/>')


def floor_and_bogies(t):
    p = pos(t)
    o = [f'<rect x="-600" y="{BACK}" width="2300" height="600" fill="#1d1f29"/>',
         f'<rect x="{LW-60}" y="{BACK}" width="{RW-LW+120}" height="95" fill="#8f98ab"/>']
    for k in range(40):
        x = LW + rnd(k) * (RW - LW)
        y = BACK + 10 + rnd(k, 2) * 75
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{2+rnd(k,3)*3:.1f}" fill="#7c859a"/>')
    o.append(f'<path d="M{LW-60} {BACK} H{RW+60}" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{LW-60}" y="1735" width="{RW-LW+120}" height="22" fill="#5a6070" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{LW-60}" y="1757" width="{RW-LW+120}" height="44" fill="#3a3e4e" stroke="{OL}" stroke-width="5"/>')
    for x in range(LW - 50, RW + 60, 26):
        o.append(f'<line x1="{x}" y1="1795" x2="{x+30}" y2="1763" stroke="#4d5266" stroke-width="4"/>')
    # rails + sleepers
    for j in range(-1, 16):
        x = (-p) % 110 + j * 110 - 100
        o.append(f'<rect x="{x:.1f}" y="1946" width="70" height="20" rx="4" fill="#4a3a30"/>')
    o.append('<rect x="-600" y="1932" width="2300" height="16" fill="#9aa3b0" stroke="#111" stroke-width="4"/>')
    # bogies
    ang = p / 46 * 57.2958
    for bx in (265, 835):
        o.append(f'<rect x="{bx-150}" y="1805" width="300" height="70" rx="20" fill="#3c4050" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="{bx-30}" y="1800" width="60" height="30" fill="#2a2d38"/>'
                 f'<path d="M{bx-20} 1830 q20 18 40 0" fill="none" stroke="#e8c040" stroke-width="8"/>')
        for wx in (bx - 75, bx + 75):
            o.append(f'<g transform="translate({wx} 1888) rotate({ang:.1f})"><circle r="44" fill="#6d7484" stroke="{OL}" stroke-width="6"/>'
                     f'<circle r="30" fill="#8c94a4"/><path d="M-28 0 H28 M0 -28 V28" stroke="#5a6070" stroke-width="7"/><circle r="9" fill="#3c4050"/></g>')
    return "".join(o)


def straps(t, held=()):
    o = []
    for i, sx_ in enumerate(STRAPS):
        hx, hy, a = strap_handle(i, t)
        o.append(f'<line x1="{sx_}" y1="{BAR_Y}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
                 f'<line x1="{sx_}" y1="{BAR_Y}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#3a8fd0" stroke-width="7" stroke-linecap="round"/>')
        o.append(f'<g transform="translate({hx:.1f} {hy:.1f}) rotate({-math.degrees(a):.1f})">'
                 f'<path d="M-24 6 Q -26 40 0 42 Q 26 40 24 6 Z" fill="none" stroke="{OL}" stroke-width="13" stroke-linejoin="round"/>'
                 f'<path d="M-24 6 Q -26 40 0 42 Q 26 40 24 6 Z" fill="none" stroke="#f4f4f4" stroke-width="6" stroke-linejoin="round"/></g>')
    return "".join(o)


def strap_grip(i, t):
    hx, hy, a = strap_handle(i, t)
    return hx - 40 * math.sin(a), hy + 40 * math.cos(a)


# ---------------------------------------------------------------- faces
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
    elif kind == "bliss":   # eyes closed, lazy content smile
        o.append(cover + f'<path d="M-58 16 q20 12 40 0 M18 16 q20 12 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -26 Q -44 -32 -16 -22 M72 -26 Q 44 -32 16 -22" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 66 q30 22 60 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 '<ellipse cx="-70" cy="50" rx="16" ry="9" fill="#ff8ab0" opacity="0.55"/><ellipse cx="70" cy="50" rx="16" ry="9" fill="#ff8ab0" opacity="0.55"/>')
    elif kind == "dizzy":
        sp = t * 600
        o.append(cover + f'<g transform="translate(-38 16) rotate({sp:.0f})"><path d="M0 0 m-14 0 a14 14 0 1 1 14 14 a8 8 0 1 1 -8 -8" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>'
                 f'<g transform="translate(38 16) rotate({-sp:.0f})"><path d="M0 0 m-14 0 a14 14 0 1 1 14 14 a8 8 0 1 1 -8 -8" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>'
                 f'<path d="M-72 -34 Q -44 -24 -16 -24 M16 -24 Q 44 -24 72 -34" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 72 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "strain":  # squeezed eyes, gritted teeth
        o.append(cover + f'<path d="M-58 6 l18 10 l-18 10 M58 6 l-18 10 l18 10" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-76 -36 L -18 -8 M76 -36 L 18 -8" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "oneeye":  # one eye opens a crack
        o.append(cover + f'<path d="M-58 16 q20 12 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<ellipse cx="38" cy="18" rx="16" ry="12" fill="#fff" stroke="#221c2e" stroke-width="3"/><circle cx="30" cy="20" r="8" fill="{ink}"/>'
                 f'<path d="M-72 -26 Q -44 -32 -16 -22 M16 -18 Q 44 -38 74 -32" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-24 76 q24 -6 48 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def nib_face(x, y, r, rot, sx, sy, kind, look=(0, 0), t=0.0):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    cheeks = '<ellipse cx="-26" cy="10" rx="8" ry="5" fill="#ff8a6a" opacity="0.6"/><ellipse cx="26" cy="10" rx="8" ry="5" fill="#ff8a6a" opacity="0.6"/>'
    if kind == "frown":
        o.append(eyes + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-8 16 q8 -6 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks)
    elif kind == "focus":
        o.append(eyes + f'<path d="M-23 -18 l13 3 M23 -18 l-13 3" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-6 15 q6 4 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks)
    elif kind == "sly":     # one eye narrowed, sneaky grin
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="{-12+lx*4:.1f}" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -4 h14" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-12 10 q14 12 26 -4" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>' + cheeks)
    elif kind == "grip":    # determined, cheeks puffed
        o.append(eyes + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-9 15 h18" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 '<ellipse cx="-24" cy="10" rx="11" ry="8" fill="#ffb07a" opacity="0.75"/><ellipse cx="24" cy="10" rx="11" ry="8" fill="#ffb07a" opacity="0.75"/>')
    elif kind == "shrug":
        o.append(f'<path d="M-21 -3 q7 5 14 0 M7 -3 q7 5 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-8 14 q8 -4 16 2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-24 -18 l12 -4 M24 -18 l-12 -4" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks)
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- GRUMPO state
SL = 0.75   # wall squash
GKEYS = [
    (0.00, (300, gy(), 1, 1, 0), "lin", 0),
    (T_LUNGE, (300, gy(), 1, 1, 0), "lin", 0),
    (0.65, (296, gy(0.9), 1.06, 0.9, -3), "out", 0),
    (T_COLL, (430, gy(), 1, 1, 8), "out", 40),
    (1.02, (424, gy(), 0.86, 1.1, 0), "out", 0),
    (1.30, (380, gy(), 1, 1, -4), "out", 0),
    (1.70, (RW - 2 * NR * 0.45 - GR * 0.8, gy(1.12), 0.8, 1.12, 0), "in", 0),
    (2.25, (RW - 2 * NR * 0.45 - GR * 0.8, gy(1.12), 0.8, 1.12, 0), "lin", 0),
    (2.50, (650, gy(), 1, 1, 0), "out", 30),
    (2.85, (650, gy(), 1, 1, 0), "lin", 0),
    (2.95, (630, gy(0.95), 1.03, 0.95, -6), "lin", 0),
    (3.45, (LW + GR * 0.8, gy(1.12), 0.8, 1.12, 0), "in", 0),
    (3.85, (LW + GR * 0.8, gy(1.12), 0.8, 1.12, 0), "lin", 0),
    (3.92, (LW + GR, gy(0.94), 1.04, 0.94, 0), "out", 0),
    (T_GSTEP, (345, ny(0.6) - NR * 0.6 - GR * 0.92, 1.06, 0.92, 6), "out", 80),
    (4.50, (540, gy(), 1, 1, 0), "out", 110),
    (4.58, (540, gy(0.9), 1.06, 0.9, 0), "out", 0),
    (4.70, (540, gy(), 1, 1, 0), "out", 0),
    (4.85, (540, gy(0.86), 1.08, 0.86, 0), "io", 0),
    (5.30, (RW - GR * SL, gy(1.15), SL, 1.15, 0), "in", 0),
    (5.85, (RW - GR * SL, gy(1.15), SL, 1.15, 0), "lin", 0),
    (6.05, (850, gy(), 1, 1, 0), "out", 0),
    (T_TUG0, (772, gy(), 1, 1, 0), "out", 50),
    (T_TUG1, (772, gy(), 1, 1, 10), "lin", 0),
    (7.65, (LW + GR * SL, gy(1.15), SL, 1.15, 0), "in", 0),
    (7.90, (LW + GR * SL, gy(1.15), SL, 1.15, 0), "lin", 0),
    (8.20, (250, gy(), 1, 1, 0), "out", 0),
    (8.50, (250, gy(), 1, 1, 0), "lin", 0),
    (8.75, (250, gy(0.88), 1.08, 0.88, 4), "io", 0),
    (8.95, (250, gy(0.88), 1.08, 0.88, 4), "lin", 0),
    (9.10, (400, gy(0.88), 1.08, 0.88, 8), "in", 0),
    (T_GSEAT, (540, GSEAT_Y, 1, 1, 0), "out", 60),
    (9.32, (540, GSEAT_Y + 9, 1.08, 0.9, 0), "out", 0),
    (9.50, (540, GSEAT_Y, 1, 1, 0), "out", 0),
    (T_GHOP0, (540, GSEAT_Y, 1, 1, 0), "lin", 0),
    (T_GBONK, (782, 1556, 1, 1, 0), "io", 80),
    (17.00, (776, 1560, 0.84, 1.06, 0), "lin", 0),
    (T_GLAND, (655, gy(0.6), 1.3, 0.6, 0), "in", 110),
    (17.55, (655, gy(), 1, 1, 0), "out", 0),
    (18.00, (LW + GR * SL, gy(1.15), SL, 1.15, 0), "in", 0),
    (18.35, (LW + GR * SL, gy(1.15), SL, 1.15, 0), "lin", 0),
    (18.70, (265, gy(), 1, 1, 0), "out", 0),
    (18.90, (265, gy(), 1, 1, 0), "lin", 0),
    (T_GSEAT2, (540, GSEAT_Y, 1, 1, 0), "out", 90),
    (19.32, (540, GSEAT_Y + 9, 1.08, 0.9, 0), "out", 0),
    (19.45, (540, GSEAT_Y, 1, 1, 0), "out", 0),
    (19.85, (RW - GR * SL, gy(1.15), SL, 1.15, 0), "in", 0),
    (DUR, (RW - GR * SL, gy(1.15), SL, 1.15, 0), "lin", 0),
]


def gface(t):
    """(ex, kind, look, red)"""
    if t < 0.3:
        return "suspicious", None, (1, 0), 0
    if t < T_COLL:
        return "angry", None, (1, 0), 0
    if t < 2.25:
        return "shock", None, (1, 0), 0
    if t < 2.6:
        return "grumpy", None, (-0.3, 0), 0
    if t < 2.95:
        return "suspicious", None, (-1, 0), 0
    if t < 3.85:
        return "shock", None, (-1, 0), 0
    if t < 4.85:
        return "smug", None, (1, 0), 0
    if t < 5.85:
        return "shock", None, (1, 0), 0
    if t < T_TUG0:
        return "angry", None, (-1, 0), 0.6 * seg(t, 5.85, 6.3)
    if t < T_TUG1:
        return "none", "strain", (0, 0), 0.85
    if t < 7.9:
        return "shock", None, (1, 0), 0.85 * (1 - seg(t, 7.2, 7.9))
    if t < T_GIDEA:
        return "grumpy", None, (1, 0), 0
    if t < 8.95:
        return "smug", None, (1, 0), 0
    if t < T_GSEAT:
        return "angry", None, (1, 0), 0
    if t < 11.1:
        return "smug", None, (1 if t > 10.2 else 0, 0), 0
    if t < 11.6:
        return "shock", None, (0, 0), 0
    if t < 12.9:
        return "none", "bliss", (0, 0), 0
    if t < 13.3:
        return "shock", None, (0, 0), 0
    if t < T_GLOOK:
        return "none", "bliss", (0, 0), 0
    if t < 16.0:
        return "none", "oneeye", (0, 0), 0
    if t < T_GPANIC:
        return "grumpy", None, (-1, -0.4), 0
    if t < T_GBONK:
        return "shock", None, (-1 if t < 16.5 else 1, -0.3), 0
    if t < 17.55:
        return "none", "dizzy", (0, 0), 0
    if t < 18.35:
        return "shock", None, (-1, 0), 0
    if t < 18.9:
        return "angry", None, (1, 0), 0.6
    if t < 19.45:
        return "smug", None, (0, 0), 0.6 * (1 - seg(t, 18.9, 19.2))
    if t < 19.95:
        return "shock", None, (1, 0), 0
    return "angry", None, (-1, 0), 0.9 * seg(t, 19.95, 20.4)


def grumpo_state(t):
    x, y, sx, sy, rot = track(t, GKEYS)
    m = 1.0
    if T_GHOP0 <= t < T_GLAND:
        m = 1 - 0.08 * math.sin(math.pi * seg(t, T_GHOP0, T_GLAND))
    # idle sway while standing on the moving train
    seated = (T_GSEAT <= t < T_GHOP0) or (T_GSEAT2 <= t < 19.5)
    if t < T_LUNGE:
        rot += 3 * math.sin(t * 4)
    # tug shake
    if T_TUG0 + 0.1 <= t < T_TUG1:
        x += 5 * math.sin(t * 55)
        rot += 3 * math.sin(t * 23)
    # seated wobble on departure / braking (grips the seat)
    for t0, sgn in ((11.1, -1), (12.9, 1), (BR[2][0] + 0.32, 1)):
        if seated and t0 <= t < t0 + 0.7:
            d = t - t0
            k = math.exp(-4 * d) * math.sin(9 * d)
            x += sgn * 26 * k
            rot += sgn * 12 * k
    # comfy wiggle
    if seated and T_ARMS <= t < 11.1:
        sy *= 1 + 0.025 * math.sin(t * 9)
        y = GSEAT_Y + GR * (1 - sy)
    ex, kind, look, red = gface(t)
    arms = []
    if t < T_LUNGE:
        arms.append(("up", strap_grip(0, t)))
    elif 6.0 <= t < 6.35:
        arms.append(("L", (x - 150, y - 40)))
        arms.append(("L2", (x - 140, y + 30)))
    elif T_TUG0 <= t < T_TUG1:
        arms.append(("L", (652 + 4 * math.sin(t * 55), NSEAT_Y - 40)))
        arms.append(("L2", (656 + 4 * math.sin(t * 55), NSEAT_Y + 40)))
    elif T_TUG1 <= t < 7.6:
        q = t * 20
        arms.append(("L", (x - 110 + 20 * math.sin(q), y - 120)))
        arms.append(("R", (x + 110 + 20 * math.cos(q), y - 130)))
    elif 8.5 <= t < T_GSEAT:
        arms.append(("R", (x + 160, y - 50)))
        arms.append(("L", (x - 150, y - 80)))
    elif seated and ((11.1 <= t < 11.6) or (12.9 <= t < 13.35)):
        arms.append(("L", (SEATX - 104, SEAT_TOP + 8)))
        arms.append(("R", (SEATX + 104, SEAT_TOP + 8)))
    elif seated and T_SHOO0 <= t < T_SHOO1:
        arms.append(("H", (x - 92, y - 96)))
        q = seg(t, T_SHOO0, T_SHOO1)
        arms.append(("R", (x + 150 + 30 * math.sin(q * 6 * math.pi), y - 30 - 20 * math.cos(q * 6 * math.pi))))
    elif seated and T_ARMS <= t < T_GHOP0:
        k = eout(seg(t, T_ARMS, T_ARMS + 0.3))
        arms.append(("H", (lerp(x - 125, x - 92, k), lerp(y + 60, y - 96, k))))
        arms.append(("H2", (lerp(x + 125, x + 92, k), lerp(y + 60, y - 96, k))))
    elif T_GHOP0 <= t < T_GBONK:
        arms.append(("R", (x + 130, y - 40)))
        arms.append(("L", (x - 130, y - 50)))
    elif seated and T_GSEAT2 <= t < 19.45:
        arms.append(("H", (x - 92, y - 96)))
        arms.append(("H2", (x + 92, y - 96)))
    return dict(x=x, y=y, sx=sx, sy=sy, rot=rot, m=m, ex=ex, kind=kind, look=look, red=red, arms=arms,
                seated=seated, stars=1.0 if T_GBONK + 0.05 <= t < 17.6 else 0.0)


# ---------------------------------------------------------------- NIBBO state
NKEYS = [
    (0.00, (780, ny(), 1, 1, 0), "lin", 0),
    (T_LUNGE, (780, ny(), 1, 1, 0), "lin", 0),
    (0.65, (784, ny(0.9), 1.06, 0.9, 3), "out", 0),
    (T_COLL, (662, ny(), 1, 1, -8), "out", 40),
    (1.02, (668, ny(), 0.86, 1.1, 0), "out", 0),
    (1.30, (725, ny(), 1, 1, 4), "out", 0),
    (1.60, (RW - NR * 0.62, ny(1.22), 0.62, 1.22, 0), "in", 0),
    (1.70, (RW - NR * 0.45, ny(1.35), 0.45, 1.35, 0), "lin", 0),
    (2.30, (RW - NR * 0.45, ny(1.35), 0.45, 1.35, 0), "lin", 0),
    (2.48, (888, ny(), 1, 1, 0), "back", 0),
    (2.85, (888, ny(), 1, 1, 0), "lin", 0),
    (2.95, (870, ny(0.95), 1.03, 0.95, -6), "lin", 0),
    (3.50, (LW + GR * 0.8 * 2 + NR * 0.45, 1548, 0.45, 1.3, 0), "in", 0),
    (3.72, (LW + GR * 0.8 * 2 + NR * 0.45, 1548, 0.45, 1.3, 0), "lin", 0),
    (3.95, (350, ny(), 1, 1, 0), "in", 0),
    (4.02, (350, ny(0.85), 1.1, 0.85, 0), "out", 0),
    (T_GSTEP - 0.02, (348, ny(), 1, 1, 0), "out", 0),
    (T_GSTEP + 0.06, (345, ny(0.6), 1.3, 0.6, 0), "out", 0),
    (4.32, (345, ny(), 1, 1, 0), "back", 0),
    (4.55, (345, ny(), 1, 1, 0), "lin", 0),
    (4.85, (345, ny(0.88), 1.08, 0.88, 0), "io", 0),
    (5.05, (470, ny(0.9), 1.06, 0.9, 6), "in", 0),
    (T_NSEAT, (540, NSEAT_Y, 1, 1, 0), "out", 70),
    (5.32, (540, NSEAT_Y + 8, 1.08, 0.9, 0), "out", 0),
    (5.50, (540, NSEAT_Y, 1, 1, 0), "out", 0),
    (T_POP, (540, NSEAT_Y, 1, 1, 0), "lin", 0),
    (9.21, (548, NSEAT_Y + 6, 1.15, 0.85, 0), "lin", 0),
    (T_NWALL, (RW - NR * 0.6, 1300, 0.6, 1.2, 0), "out", 170),
    (T_NFLOOR, (880, ny(), 1, 1, 0), "in", 0),
    (9.92, (880, ny(0.8), 1.15, 0.8, 0), "out", 0),
    (10.05, (880, ny(), 1, 1, 0), "out", 0),
    (10.40, (880, ny(), 1, 1, 0), "lin", 0),
    (10.90, (780, ny(), 1, 1, 0), "io", 40),
    (T_NHOP0, (780, ny(), 1, 1, 0), "lin", 0),
    (T_NHOP1, (780, 1640 - NR * 0.82, 1, 1, 0), "out", 70),
    (DUR, (780, 1640 - NR * 0.82, 1, 1, 0), "lin", 0),
]


def nface(t):
    """(ex, kind, look)"""
    if t < 0.3:
        return "none", "focus", (-1, 0)
    if t < T_COLL:
        return "none", "focus", (-1, 0)
    if t < 2.3:
        return "wow", None, (0, 0)
    if t < 2.5:
        return "happy", None, (0, 0)
    if t < 2.95:
        return "none", "focus", (-1, 0)
    if t < 3.72:
        return "wow", None, (0, 0)
    if t < T_GSTEP:
        return "dizzy", None, (0, 0)
    if t < 4.32:
        return "wow", None, (0, 0)
    if t < T_NIDEA:
        return "none", "frown", (1, 0)
    if t < 4.85:
        return "none", "sly", (1, 0)
    if t < T_NSEAT:
        return "none", "focus", (1, 0)
    if t < T_TUG0:
        return "joy", None, (0, 0)
    if t < 7.2:
        return "none", "grip", (1, 0)
    if t < 7.7:
        return "nervous", None, (0, 0)
    if t < T_NSWEAT:
        return "happy", None, (0, 0)
    if t < T_POP:
        return "nervous", None, (0, 0)
    if t < T_NFLOOR:
        return "wow", None, (0, 0)
    if t < 10.4:
        return "dizzy", None, (0, 0)
    if t < 13.6:
        return "uhoh", None, (0, 0)
    if t < T_NSEE:
        return "happy", None, (0, 0)
    if t < T_TAP0:
        return "wow", None, (0, 0)
    if t < T_SHRUG:
        return "none", "focus", (-1, 0)
    if t < T_NHOP0:
        return "none", "shrug", (0, 0)
    return "joy", None, (0, 0)


def nibbo_state(t):
    x, y, sx, sy, rot = track(t, NKEYS)
    m = 1.0
    out = False
    if t >= T_NHOP0:
        m = lerp(1, 0.82, eout(seg(t, T_NHOP0, T_NHOP1)))
        if t >= T_NHOP1 - 0.04:
            out = True
            x += STA[3] - pos(t)
    if t < T_LUNGE:
        rot += 3 * math.sin(t * 4 + 1)
    if T_POP <= t < T_NWALL:
        rot += 360 * eout(seg(t, T_POP, T_NWALL))
    if T_TUG0 + 0.1 <= t < T_TUG1:
        x += 4 * math.sin(t * 61)
    seated = T_NSEAT <= t < T_POP
    for t0, sgn in ((7.2, -1),):
        if seated and t0 <= t < t0 + 0.7:
            d = t - t0
            k = math.exp(-4 * d) * math.sin(9 * d)
            x += sgn * 22 * k
            rot += sgn * 12 * k
    holding = (t < T_LUNGE) or (10.85 <= t < T_NSEE)
    if 10.85 <= t < T_NSEE:
        for t0, sgn in ((11.1, -1), (12.9, 1)):
            if t0 <= t < t0 + 1.0:
                d = t - t0
                k = math.exp(-3 * d) * math.sin(7 * d)
                x += sgn * 55 * k
                rot += sgn * 14 * k
    if seated and T_NSEAT + 0.3 <= t < T_TUG0:
        sy *= 1 + 0.03 * math.sin(t * 11)
        y = NSEAT_Y + NR * (1 - sy)
    ex, kind, look = nface(t)
    arms = []
    if holding:
        arms.append(("up", strap_grip(3, t)))
    elif seated and ((T_TUG0 <= t < 7.75) or (T_NSWEAT <= t < T_POP)):
        arms.append(("L", (SEATX - 104, SEAT_TOP + 8)))
        arms.append(("R", (SEATX + 104, SEAT_TOP + 8)))
    elif T_NSEE <= t < T_TAP0:
        arms.append(("L", (x - 170, y - 90)))
    elif T_TAP0 <= t < T_TAP1:
        q = seg(t, T_TAP0, T_TAP1)
        tap = abs(math.sin(q * 2 * math.pi))
        arms.append(("L", (x - NR - 20 - 22 * tap, y - 40)))
    elif T_SHRUG <= t < T_NHOP0:
        k = eout(seg(t, T_SHRUG, T_SHRUG + 0.15))
        arms.append(("L", (x - 80 - 50 * k, y - 20 - 60 * k)))
        arms.append(("R", (x + 80 + 50 * k, y - 20 - 60 * k)))
    elif t >= T_NHOP1 + 0.1:
        q = (t - T_NHOP1) * 9
        arms.append(("R", (x + 70 * m + 22 * math.sin(q) * m, y - 140 * m)))
    return dict(x=x, y=y, sx=sx, sy=sy, rot=rot, m=m, ex=ex, kind=kind, look=look, arms=arms, seated=seated, out=out,
                stars=1.0 if T_NFLOOR <= t < 10.4 else 0.0, sweat=1.0 if T_NSWEAT <= t < T_POP else 0.0)


# ---------------------------------------------------------------- draw actors
def draw_grumpo(ctx, g, t, vx=0.0):
    o = []
    m = g["m"]
    if not g["seated"]:
        o.append(shadow(g["x"], FLOOR + 4, 115 * m, cl(1 - (gy() - g["y"]) / 500, 0.2, 1)))
    o.append(speed(g["x"], g["y"], GR * g["sx"], vx))
    o.append(grumpo(ctx, g["x"], g["y"], GS * m, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["kind"]:
        o.append(grumpo_extra(g["x"], g["y"], GS * m, g["rot"], g["sx"], g["sy"], g["kind"], t, g["red"]))
    ink = mix_hex(INK, "#3a0505", g["red"])
    gf = mix_hex(GFILL, "#ff6a52", g["red"])
    for side, (tx, ty) in g["arms"]:
        if side in ("H", "H2"):
            sg = -1 if side == "H" else 1
            x0, y0 = g["x"] + sg * 108 * GS * m, g["y"] + 10 * m
            cx_, cy_ = g["x"] + sg * 185 * m, g["y"] - 40 * m
            o.append(f'<path d="M{x0:.1f} {y0:.1f} Q {cx_:.1f} {cy_:.1f} {tx:.1f} {ty:.1f}" fill="none" stroke="{ink}" stroke-width="{13*m:.1f}" stroke-linecap="round"/>'
                     + hand(tx, ty, gf, OL, 16 * m, 5 * m))
            continue
        if side == "up":
            sx_, sy_ = g["x"] - 70 * m, g["y"] - 70 * m
            o.append(arm(sx_, sy_, tx, ty, ink, 13 * m, -10) + hand(tx, ty, gf, OL, 16 * m, 5 * m))
            continue
        left = side in ("L", "L2", "X2")
        sx_ = g["x"] + (-1 if left else 1) * 100 * GS * m * g["sx"]
        sy_ = g["y"] + (28 if side != "L2" else 60) * GS * m * g["sy"]
        sag = 16 if ty > sy_ - 40 else -16
        if side in ("X", "X2"):
            sx_ = g["x"] + (-1 if side == "X" else 1) * 112 * GS * m * g["sx"]
            sy_ = g["y"] + 62 * GS * m
            sag = 18
        o.append(arm(sx_, sy_, tx, ty, ink, 13 * m, sag) + hand(tx, ty, gf, OL, 16 * m, 5 * m))
    o.append(dizzy_stars(g["x"], g["y"], GR * m, t, g["stars"]))
    return "".join(o)


def draw_nibbo(ctx, n, t, vx=0.0):
    o = []
    m = n["m"]
    r = NR * m
    if not n["seated"] and not n["out"]:
        o.append(shadow(n["x"], FLOOR + 4, 100 * m, cl(1 - (ny() - n["y"]) / 500, 0.2, 1)))
    if n["out"]:
        o.append(shadow(n["x"], 1640, 90 * m, 1))
    o.append(speed(n["x"], n["y"], NR * n["sx"], vx))
    o.append(nibbo(ctx, n["x"], n["y"], r, n["ex"], rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["kind"]:
        o.append(nib_face(n["x"], n["y"], r, n["rot"], n["sx"], n["sy"], n["kind"], n["look"], t))
    for side, (tx, ty) in n["arms"]:
        if side == "up":
            sx_, sy_ = n["x"] + 60 * m, n["y"] - 60 * m
            o.append(arm(sx_, sy_, tx, ty, NS, 10 * m, -8) + hand(tx, ty, NB, NS, 13 * m, 5 * m))
            continue
        sx_ = n["x"] + (-1 if side == "L" else 1) * 86 * m * n["sx"]
        sy_ = n["y"] + 10 * m
        sag = 12 if ty > sy_ - 30 else -12
        o.append(arm(sx_, sy_, tx, ty, NS, 10 * m, sag * m) + hand(tx, ty, NB, NS, 13 * m, 5 * m))
    o.append(dizzy_stars(n["x"], n["y"], r, t + 1, n["stars"]))
    o.append(sweat(n["x"] + 70, n["y"] - 80, t, n["sweat"]))
    return "".join(o)


def speed(x, y, r, vx):
    if abs(vx) < 700:
        return ""
    op = cl((abs(vx) - 700) / 1200) * 0.9
    d = -1 if vx > 0 else 1
    o = []
    for k in range(4):
        yy = y + (k - 1.5) * r * 0.42
        x0 = x + d * (r + 10)
        L = 90 + 40 * (k % 2)
        o.append(f'<line x1="{x0:.1f}" y1="{yy:.1f}" x2="{x0 + d*L:.1f}" y2="{yy:.1f}" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{op:.2f}"/>')
    return "".join(o)


def impact_at(x, y, t, t0, d=0.25, sc=1.0):
    p = seg(t, t0, t0 + d)
    if not (t0 <= t < t0 + d):
        return ""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})">{impact(0, 0, p)}</g>'


def cork_ring(x, y, t, t0):
    if not (t0 <= t < t0 + 0.35):
        return ""
    q = seg(t, t0, t0 + 0.35)
    o = []
    for k in range(8):
        a = math.radians(k * 45)
        r0, r1 = 60 + 60 * q, 100 + 90 * q
        o.append(f'<line x1="{x + r0*math.cos(a):.1f}" y1="{y + r0*math.sin(a):.1f}" x2="{x + r1*math.cos(a):.1f}" y2="{y + r1*math.sin(a):.1f}" stroke="#fff6a8" stroke-width="9" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (550, 1235, 1.45)), (T_COLL, (545, 1245, 1.5)), (1.35, (560, 1235, 1.42)), (1.75, (640, 1235, 1.42)),
      (2.6, (630, 1235, 1.42)), (3.0, (600, 1230, 1.38)), (3.5, (430, 1235, 1.42)), (3.9, (430, 1235, 1.42)),
      (4.5, (520, 1225, 1.4)), (4.85, (550, 1220, 1.36)), (5.4, (650, 1225, 1.4)), (5.85, (650, 1230, 1.42)),
      (6.35, (640, 1270, 1.62)), (7.15, (640, 1270, 1.64)), (7.65, (430, 1235, 1.4)), (8.1, (420, 1250, 1.5)),
      (8.9, (420, 1250, 1.52)), (9.3, (610, 1225, 1.36)), (9.9, (650, 1240, 1.42)), (10.5, (640, 1260, 1.52)),
      (13.5, (630, 1260, 1.52)), (13.75, (520, 1220, 1.34)), (14.05, (610, 1260, 1.52)), (15.75, (650, 1250, 1.48)),
      (16.0, (400, 1280, 1.8)), (16.35, (400, 1280, 1.85)), (16.6, (630, 1250, 1.46)), (17.5, (630, 1250, 1.44)),
      (18.0, (430, 1235, 1.42)), (18.6, (440, 1235, 1.42)), (19.2, (540, 1235, 1.4)), (19.5, (570, 1235, 1.4)),
      (19.95, (700, 1255, 1.52)), (DUR, (700, 1265, 1.58))]
SHAKES = [(T_COLL, 6, 0.25), (1.70, 10, 0.3), (3.45, 10, 0.3), (5.30, 9, 0.3), (7.65, 9, 0.3), (T_POP, 5, 0.2),
          (T_NWALL, 6, 0.25), (T_GBONK, 12, 0.3), (T_GLAND, 6, 0.2), (18.0, 9, 0.3), (19.85, 10, 0.3)]


def kf(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


def camera(t):
    cx, cy, z = kf(t, CK)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    rum = 2.2 * vel(t) / V
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79) + rum * math.sin(t * 47), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g = grumpo_state(t)
    n = nibbo_state(t)
    gvx = (track(t + 0.01, GKEYS)[0] - track(t - 0.01, GKEYS)[0]) / 0.02
    nvx = (track(t + 0.01, NKEYS)[0] - track(t - 0.01, NKEYS)[0]) / 0.02 if not n["out"] else 0.0
    L = [f'<rect x="-800" y="-200" width="2700" height="2600" fill="#1d1f29"/>']
    out_extra = draw_nibbo(ctx, n, t) if n["out"] else ""
    L.append(outside(t, ctx, out_extra))
    L.append(door_panels(t, ctx))
    L.append(back_wall(t, ctx))
    L.append(car_shell(t))
    L.append(floor_and_bogies(t))
    L.append(seat(t))
    L.append(straps(t))
    # seat sparkle while empty
    if t < T_NSEAT - 0.05 or 19.6 <= t:
        L.append(sparkle(SEATX + 60, 1420, t, 0.9, 0.0, 0.8))
        L.append(sparkle(SEATX - 55, 1470, t, 0.9, 0.45, 0.55))
    if 19.9 <= t:
        L.append(f'<circle cx="{SEATX}" cy="1470" r="{110 + 8*math.sin(t*6):.1f}" fill="#fff6a8" opacity="0.18"/>')
    gs = draw_grumpo(ctx, g, t, gvx)
    ns = "" if n["out"] else draw_nibbo(ctx, n, t, nvx)
    nib_front = True
    if n["seated"] and not g["seated"]:
        nib_front = False
    if T_POP <= t < T_NWALL:
        nib_front = True
    L.extend([gs, ns] if nib_front else [ns, gs])

    # ---- effects
    L.append(impact_at(546, 1520, t, T_COLL, 0.25, 0.9))
    L.append(impact_at(RW - 10, 1560, t, 1.62, 0.25, 0.8))
    L.append(impact_at(LW + 10, 1550, t, 3.45, 0.25, 0.8))
    L.append(impact_at(RW - 10, 1560, t, 5.30, 0.25, 0.8))
    L.append(impact_at(LW + 10, 1550, t, 7.65, 0.25, 0.8))
    L.append(impact_at(RW - 10, 1300, t, T_NWALL, 0.25, 0.7))
    L.append(impact_at(782, 1450, t, T_GBONK, 0.3, 1.1))
    L.append(impact_at(LW + 10, 1550, t, 18.0, 0.25, 0.8))
    L.append(impact_at(RW - 10, 1560, t, 19.85, 0.25, 0.8))
    L.append(cork_ring(548, NSEAT_Y, t, T_POP))
    L.append(dust(SEATX, SEAT_TOP + 20, t, T_NSEAT, 0.8))
    L.append(dust(SEATX, SEAT_TOP + 20, t, T_GSEAT, 1.0))
    L.append(dust(SEATX, SEAT_TOP + 20, t, T_GSEAT2, 1.0))
    L.append(dust(655, FLOOR, t, T_GLAND, 1.0))
    L.append(dust(880, FLOOR, t, T_NFLOOR, 0.8))
    L.append(sym(n["x"] if not n["out"] else 345, ny() - 190, "!", seg(t, T_NIDEA, T_NIDEA + 0.55), "#ffb020"))
    L.append(sym(g["x"] + 20, g["y"] - 200, "!", seg(t, T_GIDEA, T_GIDEA + 0.6), "#ffb020"))
    L.append(sym(n["x"], n["y"] - 175, "!", seg(t, T_NSEE, T_NSEE + 0.5), "#d62d20"))
    L.append(sym(g["x"] - 30, g["y"] - 200, "!", seg(t, T_GPANIC, T_GPANIC + 0.55), "#d62d20", 1.15))
    L.append(sym(g["x"] + 40, g["y"] - 200, "?", seg(t, 2.6, 2.95), "#3a7ad6", 0.8))
    L.append(sym(n["x"], n["y"] - 170, "!", seg(t, 2.65, 2.95), "#d62d20", 0.8))
    # bliss sigh puffs
    L.append(puffs(SEATX - 20, GSEAT_Y + 60, t, 11.9, 12.8, -1, 0.9))
    L.append(puffs(SEATX - 20, GSEAT_Y + 60, t, 13.8, 14.25, -1, 0.8))
    # tap marks
    if T_TAP0 <= t < T_TAP1:
        q = seg(t, T_TAP0, T_TAP1)
        if abs(math.sin(q * 2 * math.pi)) < 0.35:
            L.append(f'<path d="M{SEATX+GR+4} {GSEAT_Y-70} l18 -14 M{SEATX+GR+10} {GSEAT_Y-40} l24 0 M{SEATX+GR+4} {GSEAT_Y-10} l18 14" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>')

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#10121a" stop-opacity="0"/><stop offset="1" stop-color="#10121a" stop-opacity="0.35"/></radialGradient>'
           f'{"".join(ctx.defs)}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    layers = [hook_title(t + 0.12, "1 empty seat, 2 riders:", "WHO SITS?")]
    arrived = sum(1 for s in STOPS if t >= s)
    if arrived:
        last = max(s for s in STOPS if t >= s)
        layers.append(counter(t, arrived, "STOP", bump_t=last))
    return overlay(svg, *layers)


# ---------------------------------------------------------------- sound
def build_sfx():
    # train running (overlapping loops while moving)
    tt = 0.0
    while tt < DUR:
        v = vel(tt + 0.5) / V
        if v > 0.15:
            sfx(tt, "train_run", 0.55 * v + 0.15, 0.9 + 0.15 * v)
        tt += 1.0
    sfx(0.0, "shine", 0.35, 1.3)
    sfx(0.3, "grumble", 0.6, 0.9)
    sfx(0.35, "sneak", 0.3, 1.5)
    sfx(T_LUNGE, "whoosh", 0.6, 1.0)
    sfx(T_LUNGE + 0.05, "whoosh", 0.5, 1.5)
    sfx(T_COLL, "bonk", 1.0, 0.9)
    sfx(T_COLL + 0.02, "boing", 0.5, 1.3)
    for k, (b0, b1) in enumerate(BR):
        sfx(b0, "brake_squeal", 0.75, 1.0 - 0.04 * k)
    for a0, _ in AC:
        sfx(a0, "rumble", 0.5, 1.2)
        sfx(a0 + 0.05, "whoosh", 0.4, 0.8)
    for o0, c0 in DOORS:
        sfx(o0, "metro_door", 0.8, 1.0)
        sfx(c0 - 0.45, "metro_chime", 0.55, 1.0)
        sfx(c0, "metro_door", 0.8, 0.95)
    sfx(1.32, "squeak_slide", 0.6, 1.0)
    sfx(1.60, "squish", 0.8, 1.4)
    sfx(1.70, "thud", 0.9, 0.9)
    sfx(1.72, "squish", 0.7, 1.0)
    sfx(2.32, "boing", 0.6, 1.6)
    sfx(2.6, "sneak", 0.3, 1.2)
    sfx(2.97, "squeak_slide", 0.6, 0.9)
    sfx(3.45, "thud", 0.9, 0.85)
    sfx(3.50, "splat", 0.8, 1.3)
    sfx(3.75, "slide_down", 0.5, 1.4)
    sfx(3.95, "plop", 0.6, 1.4)
    sfx(3.92, "hop", 0.5, 0.8)
    sfx(T_GSTEP, "squish", 0.8, 1.5)
    sfx(T_GSTEP + 0.02, "boing", 0.6, 0.9)
    sfx(4.5, "thud", 0.6, 1.0)
    sfx(T_NIDEA, "ding", 0.6, 1.5)
    sfx(4.5, "innocent_whistle", 0.3, 1.4)
    sfx(4.87, "squeak_slide", 0.6, 0.9)
    sfx(5.05, "hop", 0.5, 1.5)
    sfx(T_NSEAT, "plop", 0.8, 1.2)
    sfx(5.30, "thud", 0.9, 0.85)
    sfx(5.30, "squish", 0.6, 0.9)
    sfx(5.5, "cheer", 0.35, 1.7)
    sfx(5.9, "grumble", 0.9, 0.8)
    sfx(6.1, "hop", 0.4, 0.8)
    sfx(T_TUG0 + 0.05, "strain", 0.8, 0.9)
    sfx(T_TUG0 + 0.4, "squeak", 0.4, 1.6)
    sfx(7.22, "gasp", 0.6, 0.85)
    sfx(7.25, "squeak_slide", 0.6, 0.85)
    sfx(7.65, "thud", 0.9, 0.85)
    sfx(7.65, "squish", 0.5, 0.9)
    sfx(T_GIDEA, "ding", 0.6, 1.1)
    sfx(8.5, "stretch", 0.4, 1.1)
    sfx(T_NSWEAT, "gulp", 0.5, 1.6)
    sfx(8.97, "surf", 0.6, 1.1)
    sfx(T_POP, "cork_pop", 1.0, 1.0)
    sfx(T_POP + 0.02, "whoosh", 0.5, 1.6)
    sfx(T_GSEAT, "plop", 0.8, 0.8)
    sfx(T_NWALL, "bonk", 0.7, 1.5)
    sfx(T_NFLOOR, "squish", 0.6, 1.5)
    sfx(T_NFLOOR + 0.05, "tweet", 0.35, 1.4)
    sfx(T_ARMS, "cool", 0.4, 1.0)
    sfx(10.5, "deflate", 0.3, 1.5)
    sfx(11.12, "strain", 0.4, 1.0)
    sfx(11.9, "deflate", 0.4, 0.8)
    sfx(12.92, "strain", 0.4, 1.0)
    sfx(13.8, "deflate", 0.35, 0.85)
    sfx(T_NSEE, "gasp", 0.5, 1.6)
    sfx(T_TAP0 + 0.0, "tap", 0.7, 1.2)
    sfx(T_TAP0 + 0.25, "tap", 0.7, 1.3)
    sfx(T_SHOO0, "whoosh", 0.3, 1.8)
    sfx(T_SHOO0 + 0.2, "whoosh", 0.3, 1.9)
    sfx(T_SHRUG, "blip_down", 0.4, 1.0)
    sfx(T_NHOP0, "boing", 0.5, 1.5)
    sfx(T_NHOP1 + 0.1, "cheer", 0.3, 1.8)
    sfx(T_GLOOK, "blip", 0.3, 0.8)
    sfx(15.9, "suspense", 0.35, 1.2)
    sfx(T_GPANIC, "gasp", 0.9, 0.8)
    sfx(T_GHOP0, "boing", 0.6, 0.8)
    sfx(T_GBONK, "bonk", 1.0, 0.8)
    sfx(T_GBONK + 0.02, "metal_crash", 0.3, 1.4)
    sfx(T_GLAND, "thud", 0.8, 0.9)
    sfx(T_GLAND + 0.05, "tweet", 0.35, 1.1)
    sfx(17.57, "squeak_slide", 0.6, 0.85)
    sfx(18.0, "thud", 0.9, 0.85)
    sfx(18.0, "splat", 0.5, 0.8)
    sfx(18.4, "grumble", 0.9, 0.75)
    sfx(18.92, "hop", 0.5, 0.8)
    sfx(T_GSEAT2, "plop", 0.8, 0.8)
    sfx(19.3, "cool", 0.4, 0.9)
    sfx(19.47, "gasp", 0.6, 0.85)
    sfx(19.5, "squeak_slide", 0.6, 0.85)
    sfx(19.85, "thud", 1.0, 0.85)
    sfx(19.87, "squish", 0.6, 0.9)
    sfx(20.1, "shine", 0.5, 1.2)
    sfx(20.15, "grumble", 0.7, 0.7)
