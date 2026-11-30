"""Grumpo & Nibbo — Episode 28: Bowling night with a COPYCAT (bowling alley, imitation, 60 fps).

Two lanes seen from the approach, receding in perspective toward the pin decks and the pinsetter.
Grumpo (left lane) does his serious pro bowling ritual; Nibbo (right lane) copies EVERY move a beat later.
  - blow on fingers / hip wiggle / side-eye / ball overhead / little hop / angry glare -> all copied.
  - Grumpo throws a fast power ball: STRIKE. Victory pose -> Nibbo copies the victory pose before even throwing.
  - Nibbo's tiny pink ball crawls up the lane forever (Grumpo laughs, then gets bored)... it barely taps the
    head pin and all 10 pins topple like slow dominoes: STRIKE too. Grumpo's jaw drops.
  - Grumpo's 'uncopyable' move: he launches HIMSELF down the lane (he's a ball!) -> STRIKE, into the pit (clonk).
  - He climbs out onto the deck, the pinsetter lowers fresh pins around him; the head pin lands on his head.
  - Nibbo copies: hops to Grumpo's spot, launches himself down the same lane -> strikes Grumpo + all pins.
  - Ending: both pop up dizzy in the pit, the head pin drops back on Grumpo's head, the pinsetter rack comes down
    and squashes them both back into the pit like pins. Nibbo pops up once more, blows on his fingers (still copying),
    a purple hand yanks him down; the head pin wobbles and falls. Both embarrassed.
Structure: H imitation. Ending: both lose / embarrassed. No counter.
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 27.0
GS = 0.92
GR = 130 * GS
NR = 112
FLOOR = 1700
GX, NX = 330, 750
GY = FLOOR - GR
NY = FLOOR - NR
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

# ---------------- lane perspective
YV = 460.0          # vanishing line
FOUL = 1560.0       # near end of the lanes (v = 0)
XL, XR = 325.0, 755.0   # lane centres (near units)
LW = 175.0          # lane half width (near units)
GW = 34.0           # gutter width
VB = 1.12           # back edge of pin deck
PIT_V = 1.2


def S(v):
    return 1.0 / (1.0 + 1.5 * v)


def LY(v):
    return YV + (FOUL - YV) * S(v)


def LX(X, v):
    return 540 + (X - 540) * S(v)


Y_BACK = LY(VB)
OPEN_TOP = 790.0
RB_UP, RB_DN = 786.0, 836.0

# ---------------- timeline
T_BLOW_G, T_BLOW_N = (0.15, 1.0), (0.5, 1.35)
T_WIG_G, T_WIG_N = (1.25, 2.2), (1.6, 2.55)
T_SUS_G, T_SUS_N = 2.6, 2.9
T_UP_G, T_UP_N = 3.25, 3.55
T_HOP_G, T_HOP_N = 4.15, 4.45
T_GLARE, T_GLARE_N = 4.85, 5.1
T_WIND = 5.45
T_GREL = 5.95
T_GHIT = 7.25
T_GWIN, T_NWIN = 7.75, 8.15
T_LOOK2 = 8.75
T_NWIND = 9.05
T_NREL = 9.55
T_LAUGH = 9.85
T_BORED = 10.75
T_NHIT = 11.9
T_SHOCK = 13.2
T_ANGRY = 13.8
T_IDEA = 14.45
T_CROUCH = 14.85
T_GLEAP = 15.35
T_GROLL = 15.7
T_GSTRIKE = 17.0
T_GPIT = 17.3
T_NHOPX0, T_NHOPX1 = 16.3, 16.8
T_GPOP = 17.7
T_GDECK0, T_GDECK1 = 18.15, 18.45
T_SET2 = 18.55
T_HEADPIN = T_SET2 + 0.3
T_NCROUCH = 19.25
T_NLEAP = 19.85
T_NROLL = 20.2
T_NSTRIKE = 21.4
T_POP2 = 22.3
T_PINFALL = 22.9
T_GLARE3 = 23.15
T_SET3 = 23.6
T_NPOP3 = 24.7
T_NBLOW3 = 25.0
T_GRAB = 25.6
T_YANK0, T_YANK1 = 25.7, 25.88
T_WOBBLE = 25.95
T_TOPPLE = 26.35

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


def eback(p, s=1.7):
    p -= 1
    return p * p * ((s + 1) * p + s) + 1


def squash(t, t0, d=0.28, a=0.2):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d) * (1 - k / d)
        return 1 + a * 0.7 * s, 1 - a * s
    return 1.0, 1.0


def lp(a, b, p):
    return (lerp(a[0], b[0], p), lerp(a[1], b[1], p))


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w:.1f}" stroke-linecap="round"/>'


def hand(x, y, fill, stroke, r=15, sw=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.1f}"/>'


def kf(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


def rnd(i, k=0):
    v = math.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return v - math.floor(v)


# ---------------------------------------------------------------- props
def bowl_ball(x, y, r, kind="g", rot=0.0):
    if kind == "g":
        c1, c2, sw_ = "#2f8fb0", "#1c5a7a", "#6fd0e8"
    else:
        c1, c2, sw_ = "#ff86b8", "#d8508a", "#ffd0e4"
    sw = max(1.5, r * 0.12)
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<circle r="{r:.1f}" fill="{c2}"/><circle cx="{-r*0.12:.1f}" cy="{-r*0.12:.1f}" r="{r*0.88:.1f}" fill="{c1}"/>'
            f'<path d="M{-r*0.7:.1f} {r*0.2:.1f} q{r*0.4:.1f} {-r*0.5:.1f} {r*0.9:.1f} {-r*0.2:.1f} q{r*0.3:.1f} {r*0.2:.1f} {r*0.6:.1f} {-r*0.3:.1f}" fill="none" stroke="{sw_}" stroke-width="{r*0.1:.1f}" stroke-linecap="round" opacity="0.7"/>'
            f'<circle cx="{-r*0.18:.1f}" cy="{-r*0.38:.1f}" r="{r*0.12:.1f}" fill="#141020"/><circle cx="{r*0.2:.1f}" cy="{-r*0.38:.1f}" r="{r*0.12:.1f}" fill="#141020"/>'
            f'<circle cx="{r*0.02:.1f}" cy="{-r*0.02:.1f}" r="{r*0.14:.1f}" fill="#141020"/>'
            f'<ellipse cx="{-r*0.45:.1f}" cy="{-r*0.5:.1f}" rx="{r*0.22:.1f}" ry="{r*0.1:.1f}" fill="#fff" opacity="0.6" transform="rotate(-35 {-r*0.45:.1f} {-r*0.5:.1f})"/>'
            f'<circle r="{r:.1f}" fill="none" stroke="{OL}" stroke-width="{sw:.1f}"/></g>')


PIN_D = ('M-14 0 C-32 -28 -32 -62 -17 -86 C-11 -95 -10 -103 -12 -112 C-15 -130 -9 -150 0 -150 '
         'C9 -150 15 -130 12 -112 C10 -103 11 -95 17 -86 C32 -62 32 -28 14 0 Z')


def pin(x, y, s, rot=0.0, op=1.0):
    if op <= 0.01:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})" opacity="{op:.2f}">'
            f'<path d="{PIN_D}" fill="#fbf7ee"/>'
            f'<path d="M4 -4 C24 -30 22 -64 10 -84" fill="none" stroke="#d9d2c4" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-11.5 -104 h23 M-12.5 -94 h25" stroke="#e8243a" stroke-width="6"/>'
            f'<ellipse cx="-6" cy="-128" rx="4" ry="9" fill="#fff"/>'
            f'<path d="{PIN_D}" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/></g>')


PINS = []
for _r in range(4):
    for _j in range(_r + 1):
        PINS.append((_r, (_j - _r / 2) * 70.0, 1.0 + _r * 0.035))


def pin_base(lane_x, i):
    r, off, v = PINS[i]
    return LX(lane_x + off, v), LY(v), S(v) * 0.95


# ---------------------------------------------------------------- environment
def back_and_lanes(t):
    o = [f'<rect x="-1400" y="-1200" width="4000" height="4400" fill="#251c3c"/>']
    # back wall + neon strip
    o.append(f'<rect x="-1400" y="420" width="4000" height="{OPEN_TOP-420+10}" fill="#2f2450"/>')
    for k in range(-12, 24):
        o.append(f'<rect x="{k*90}" y="420" width="44" height="{OPEN_TOP-420}" fill="#352a5a"/>')
    # pit / pin-deck opening (dark), per lane, + kickback walls
    for lx in (XL, XR):
        x0, x1 = LX(lx - LW - GW - 30, VB), LX(lx + LW + GW + 30, VB)
        o.append(f'<rect x="{x0:.1f}" y="{OPEN_TOP}" width="{x1-x0:.1f}" height="{Y_BACK-OPEN_TOP+2:.1f}" fill="#0d0a16"/>')
        o.append(f'<rect x="{x0:.1f}" y="{OPEN_TOP}" width="{x1-x0:.1f}" height="18" fill="#1a1428"/>')
    # floor beside the lanes (capping)
    o.append(f'<path d="M{LX(-600,0):.1f} {FOUL} L{LX(-600,VB):.1f} {Y_BACK:.1f} L{LX(1700,VB):.1f} {Y_BACK:.1f} L{LX(1700,0):.1f} {FOUL}Z" fill="#3b2d5e"/>')
    for k in range(-8, 18):
        X = -600 + k * 140
        o.append(f'<path d="M{LX(X,0):.1f} {FOUL} L{LX(X,VB):.1f} {Y_BACK:.1f}" stroke="#46386c" stroke-width="5"/>')
    for lx in (XL, XR):
        # kickback side walls (dark wood panels at the deck)
        for sd in (-1, 1):
            Xo = lx + sd * (LW + GW)
            Xw = lx + sd * (LW + GW + 26)
            o.append(f'<path d="M{LX(Xo,0.85):.1f} {LY(0.85):.1f} L{LX(Xo,VB):.1f} {Y_BACK:.1f} L{LX(Xo,VB):.1f} {Y_BACK-70*S(VB):.1f} '
                     f'L{LX(Xw,0.85):.1f} {LY(0.85)-70*S(0.85):.1f}Z" fill="#5a3a2a" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>')
        # gutters
        for sd in (-1, 1):
            a, b = lx + sd * LW, lx + sd * (LW + GW)
            o.append(f'<path d="M{LX(a,0):.1f} {FOUL} L{LX(a,VB):.1f} {Y_BACK:.1f} L{LX(b,VB):.1f} {Y_BACK:.1f} L{LX(b,0):.1f} {FOUL}Z" fill="#8c90a6" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
            m = lx + sd * (LW + GW * 0.5)
            o.append(f'<path d="M{LX(m,0):.1f} {FOUL} L{LX(m,VB):.1f} {Y_BACK:.1f}" stroke="#b9bccb" stroke-width="5"/>')
        # wood lane
        a, b = lx - LW, lx + LW
        o.append(f'<path d="M{LX(a,0):.1f} {FOUL} L{LX(a,1.0):.1f} {LY(1.0):.1f} L{LX(b,1.0):.1f} {LY(1.0):.1f} L{LX(b,0):.1f} {FOUL}Z" fill="#eebd7c"/>')
        for k in range(1, 12):
            X = a + k * (2 * LW) / 12
            o.append(f'<path d="M{LX(X,0):.1f} {FOUL} L{LX(X,1.0):.1f} {LY(1.0):.1f}" stroke="#d9a462" stroke-width="{3 if k % 2 else 4}"/>')
        # glossy reflections
        o.append(f'<path d="M{LX(lx-60,0.05):.1f} {LY(0.05):.1f} L{LX(lx-30,0.95):.1f} {LY(0.95):.1f} L{LX(lx+10,0.95):.1f} {LY(0.95):.1f} L{LX(lx-10,0.05):.1f} {LY(0.05):.1f}Z" fill="#fff6dc" opacity="0.35"/>')
        # target arrows + dots
        for k in range(-3, 4):
            X = lx + k * 42
            vv = 0.32 + abs(k) * 0.03
            s = S(vv)
            xx, yy = LX(X, vv), LY(vv)
            o.append(f'<path d="M{xx:.1f} {yy-14*s:.1f} l{-8*s:.1f} {22*s:.1f} h{16*s:.1f}Z" fill="#7a3a2a"/>')
        for k in range(-2, 3):
            xx, yy = LX(lx + k * 52, 0.1), LY(0.1)
            o.append(f'<ellipse cx="{xx:.1f}" cy="{yy:.1f}" rx="5" ry="2.5" fill="#7a3a2a"/>')
        # pin deck (lighter) + back edge
        o.append(f'<path d="M{LX(a,1.0):.1f} {LY(1.0):.1f} L{LX(a,VB):.1f} {Y_BACK:.1f} L{LX(b,VB):.1f} {Y_BACK:.1f} L{LX(b,1.0):.1f} {LY(1.0):.1f}Z" fill="#f6d9a8"/>')
        for i in range(10):
            px, py, ps = pin_base(lx, i)
            o.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{14*ps:.1f}" ry="{4*ps:.1f}" fill="#d8b47c"/>')
        o.append(f'<path d="M{LX(a,0):.1f} {FOUL} L{LX(a,VB):.1f} {Y_BACK:.1f} M{LX(b,0):.1f} {FOUL} L{LX(b,VB):.1f} {Y_BACK:.1f}" stroke="{OL}" stroke-width="4"/>')
        o.append(f'<path d="M{LX(a-GW,VB):.1f} {Y_BACK:.1f} H{LX(b+GW,VB):.1f}" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def masking_panel(t):
    x0, x1 = LX(XL - LW - GW - 60, VB) - 30, LX(XR + LW + GW + 60, VB) + 30
    o = [f'<rect x="{x0-400:.1f}" y="560" width="{x1-x0+800:.1f}" height="{OPEN_TOP-560}" fill="#3a2d66"/>',
         f'<rect x="{x0:.1f}" y="640" width="{x1-x0:.1f}" height="{OPEN_TOP-640}" rx="10" fill="#4b3a86" stroke="{OL}" stroke-width="5"/>']
    # neon stripes + pin icons + stars per lane
    for k, lx in enumerate((XL, XR)):
        cx = LX(lx, VB)
        o.append(f'<path d="M{cx-80:.1f} 760 q40 -30 80 0 t80 0" fill="none" stroke="#3ae0ff" stroke-width="7" opacity="0.85"/>')
        o.append(pin(cx - 22, 742, 0.36, -12))
        o.append(pin(cx + 22, 742, 0.36, 12))
        o.append(bowl_ball(cx, 728, 16, "g" if k == 0 else "n"))
        for j, (dx, dy) in enumerate([(-70, 680), (70, 676), (0, 662)]):
            on = math.sin(t * 6 + j * 2 + k) > -0.3
            o.append(f'<circle cx="{cx+dx:.1f}" cy="{dy}" r="6" fill="{"#fff27a" if on else "#7a6a40"}"/>')
    o.append(f'<path d="M{x0:.1f} {OPEN_TOP-4} H{x1:.1f}" stroke="#ff5aa8" stroke-width="6"/>')
    return "".join(o)


def approach():
    o = [f'<rect x="-1400" y="{FOUL}" width="4000" height="1400" fill="#f2cf95"/>']
    for k in range(-14, 26):
        X = -600 + k * 60
        y1 = 2400
        s1 = (y1 - YV) / (FOUL - YV)
        o.append(f'<path d="M{LX(X,0):.1f} {FOUL} L{540+(X-540)*s1:.1f} {y1}" stroke="#e2b877" stroke-width="3"/>')
    o.append(f'<rect x="-1400" y="{FOUL-4}" width="4000" height="12" fill="#7a3a2a"/>')
    # approach dots
    for lx in (XL, XR):
        for k in range(-2, 3):
            o.append(f'<circle cx="{lx + k*55 + (lx-540)*0.06:.1f}" cy="1630" r="5" fill="#b9814a"/>')
    return "".join(o)


def ball_return():
    x = 540
    return (shadow(x, FLOOR + 4, 80) +
            f'<path d="M{x-62} {FLOOR} V1560 Q {x-62} 1500 {x} 1500 Q {x+62} 1500 {x+62} 1560 V{FLOOR}Z" fill="#3f6fd0" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x-44} 1570 Q {x-44} 1520 {x} 1520" fill="none" stroke="#7aa6ff" stroke-width="7" stroke-linecap="round"/>'
            + bowl_ball(x - 6, 1492, 30, "g", 30) +
            f'<path d="M{x-62} 1515 Q {x} 1478 {x+62} 1515" fill="none" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-50}" y="1630" width="100" height="18" rx="9" fill="#ffd23a" stroke="{OL}" stroke-width="4"/>')


def rack(lx, bottom):
    if bottom <= OPEN_TOP - 6:
        return ""
    s = S(1.05)
    x0, x1 = LX(lx - LW - 10, 1.05), LX(lx + LW + 10, 1.05)
    hgt = 80
    o = [f'<rect x="{x0:.1f}" y="{bottom-hgt:.1f}" width="{x1-x0:.1f}" height="{hgt}" fill="#8d93a8" stroke="{OL}" stroke-width="4"/>',
         f'<rect x="{x0:.1f}" y="{bottom-12:.1f}" width="{x1-x0:.1f}" height="12" fill="#ffd23a" stroke="{OL}" stroke-width="3"/>']
    for k in range(7):
        xx = x0 + 6 + k * (x1 - x0 - 12) / 7
        o.append(f'<path d="M{xx:.1f} {bottom:.1f} l8 -12 h6 l-8 12z" fill="{OL}"/>')
    o.append(f'<rect x="{x0+8:.1f}" y="{bottom-hgt+10:.1f}" width="{x1-x0-16:.1f}" height="8" fill="#b9bfd2"/>')
    del s
    return "".join(o)


def rack_bottom(t, lane):
    sets = SETS_L if lane == 0 else []
    b = RB_UP
    for t0 in sets:
        if t0 <= t < t0 + 0.7:
            k = t - t0
            if k < 0.25:
                b = lerp(RB_UP, RB_DN, eio(k / 0.25))
            elif k < 0.38:
                b = RB_DN
            else:
                b = lerp(RB_DN, RB_UP, eio((k - 0.38) / 0.32))
    return b


SETS_L = [9.75, T_SET2, T_SET3]


# ---------------------------------------------------------------- pins
def fly_pin(i, x, y, s, dt, power=1.0):
    r, off, v = PINS[i]
    sd = 1 if off > 0 else (-1 if off < 0 else (1 if rnd(i, 3) > 0.5 else -1))
    vx = sd * (40 + 90 * rnd(i, 1)) * power * s * 2.2
    vy = (180 + 160 * rnd(i, 2)) * power * s * 2.2
    xx = x + vx * dt
    yy = y - vy * dt + 900 * s * dt * dt
    rot = sd * (400 + 500 * rnd(i, 4)) * dt
    op = 1 - seg(dt, 0.45, 0.65)
    return pin(xx, yy - 75 * s, s, rot, op) if op > 0 else ""


def pin_layer(t, lane, front_of=None):
    """returns svg of the pins of a lane."""
    lx = XL if lane == 0 else XR
    o = []
    if lane == 0:
        events = [("stand", -99), ("fly", T_GHIT), ("set", SETS_L[0]), ("fly", T_GSTRIKE), ("set", T_SET2),
                  ("fly", T_NSTRIKE), ("set", T_SET3)]
    else:
        events = [("stand", -99), ("domino", T_NHIT), ("set_hidden", 13.4)]
    cur = events[0]
    for e in events:
        if t >= e[1]:
            cur = e
    kind, t0 = cur
    dt = t - t0
    for i in range(10):
        px, py, ps = pin_base(lx, i)
        if kind in ("stand", "set_hidden"):
            rot = 0
            if lane == 0 and t >= T_WOBBLE and kind == "stand":
                pass
            o.append(pin(px, py, ps, rot))
        elif kind == "fly":
            if i == 0 and t0 == T_NSTRIKE:
                continue        # head pin rides on Grumpo's head
            o.append(fly_pin(i, px, py, ps, dt, 1.25 if t0 != T_GHIT else 1.0))
        elif kind == "set":
            b = rack_bottom(t, 0)
            if i == 0 and t0 == T_SET2:
                # head pin comes down with the rack and lands on Grumpo's head
                if 0.04 <= dt < T_HEADPIN - T_SET2:
                    g = grumpo_state(T_HEADPIN + 0.4)
                    top = g["y"] - GR * g["m"] + 6 * g["m"]
                    o.append(pin(g["x"] + 4 * g["m"], top + min(0.0, b - RB_DN - 4) * 1.0 - (1 - seg(dt, 0, 0.25)) * 10, ps))
                continue
            off = 0.0
            if dt < 0.25:
                off = b - RB_DN - 4
            if dt < 0.04:
                continue
            rot = 0.0
            if t0 == T_SET3 and t >= T_WOBBLE:
                w = seg(t, T_WOBBLE, T_WOBBLE + 0.4)
                rot = 7 * math.sin(w * 18) * (1 - w) * (1.6 if i == 0 else 0.6)
                if i == 0 and t >= T_TOPPLE:
                    rot = -86 * eout(seg(t, T_TOPPLE, T_TOPPLE + 0.3))
                    q = seg(t, T_TOPPLE + 0.3, T_TOPPLE + 0.45)
                    rot += 6 * math.sin(q * math.pi * 2) * (1 - q)
            o.append(pin(px, py + off, ps, rot))
        elif kind == "domino":
            r, offx, v = PINS[i]
            if offx > 0:
                sd = 1
            elif offx < 0:
                sd = -1
            else:
                sd = 1 if i == 0 else -1
            d = 0.0 if i == 0 else 0.15 + r * 0.14 + abs(offx) / 70 * 0.06
            k = seg(t, t0 + d, t0 + d + 0.38)
            rot = sd * 84 * ein(k)
            if k <= 0 and t >= t0 + d - 0.18:
                rot = sd * 5 * math.sin((t - t0 - d + 0.18) * 40)
            if k >= 1:
                q = seg(t, t0 + d + 0.38, t0 + d + 0.55)
                rot = sd * (84 + 6 * math.sin(q * math.pi * 2) * (1 - q))
            o.append(pin(px, py, ps, rot))
    return "".join(o)


def headpin_free(t):
    """the head pin flying off Grumpo's head at the second strike and dropping back on him later."""
    if not (T_NSTRIKE <= t < T_PINFALL):
        return ""
    s = S(1.0) * 0.95
    if t < T_NSTRIKE + 0.6:
        dt = t - T_NSTRIKE
        x = LX(XL, 0.97) - 60 * dt
        y = LY(0.97) - 2 * GR * S(0.97) - 900 * dt
        return pin(x, y, s, -900 * dt)
    if t >= T_PINFALL - 0.35:
        p = seg(t, T_PINFALL - 0.35, T_PINFALL)
        g = grumpo_state(T_PINFALL)
        x = g["x"]
        y = lerp(560, g["y"] - GR * g["m"] * g["sy"], ein(p))
        return pin(x, y, s, 720 * (1 - p))
    return ""


# ---------------------------------------------------------------- balls
def ball_g_state(t):
    if T_GREL <= t < T_GHIT + 0.45:
        if t < T_GHIT:
            p = seg(t, T_GREL, T_GHIT)
            v = lerp(-0.06, 1.0, p ** 0.85)
        else:
            v = lerp(1.0, 1.32, seg(t, T_GHIT, T_GHIT + 0.45))
        curve = 55 * math.sin(math.pi * cl(v)) * (1 if v < 0.75 else (1 - (v - 0.75) / 0.25 * 0.6))
        return v, XL + curve, t * 900
    return None


def ball_n_state(t):
    if T_NREL <= t < T_NHIT + 1.0:
        if t < T_NHIT:
            p = seg(t, T_NREL, T_NHIT)
            v = lerp(-0.06, 0.985, 1 - (1 - p) ** 1.15)
        else:
            v = lerp(0.985, 1.3, seg(t, T_NHIT, T_NHIT + 1.0))
        return v, XR - 20 + 8 * math.sin(t * 5), t * 140
    return None


def draw_ball(st, kind, r0):
    v, X, rot = st
    s = S(v)
    x, y = LX(X, v), LY(v) - r0 * s
    if v > VB:
        drop = (v - VB) * 900
        y = Y_BACK - r0 * s + drop
    return bowl_ball(x, y, r0 * s, kind, rot)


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
    elif kind == "laugh":
        op = 18 + 8 * abs(math.sin(t * 22))
        o.append(cover + f'<path d="M-58 24 q20 -24 40 0 M18 24 q20 -24 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -34 Q -44 -44 -16 -28 M72 -34 Q 44 -44 16 -28" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-38 56 Q 0 {56+op*2.4:.0f} 38 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-24 60 h48" stroke="#fff" stroke-width="8"/>'
                 '<path d="M-70 30 q-6 14 0 24" fill="none" stroke="#bfefff" stroke-width="7" stroke-linecap="round"/>')
    elif kind == "blow":   # puffed cheeks, little 'o' mouth, eyes closed
        o.append(cover + f'<path d="M-58 20 q20 -10 40 0 M18 20 q20 -10 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -30 Q -44 -24 -16 -14 M72 -30 Q 44 -24 16 -14" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<circle cx="-30" cy="70" r="16" fill="{base}"/><circle cx="-30" cy="72" r="9" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>'
                 '<ellipse cx="-66" cy="56" rx="22" ry="16" fill="#b48cf0" opacity="0.7"/><ellipse cx="10" cy="60" rx="22" ry="16" fill="#b48cf0" opacity="0.7"/>')
    elif kind == "soft":   # bored
        o.append(cover + f'<path d="M-60 14 h44 M16 14 h44" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -22 Q -44 -14 -16 -14 M16 -14 Q 44 -14 72 -22" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-24 80 q24 -6 48 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "yawn":
        q = abs(math.sin(t * 2))
        o.append(cover + f'<path d="M-58 18 q20 8 40 0 M18 18 q20 8 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -40 Q -44 -50 -16 -36 M16 -36 Q 44 -50 72 -40" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="74" rx="24" ry="{24+10*q:.0f}" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>')
    elif kind == "dizzy":
        sp = t * 600
        o.append(cover + f'<g transform="translate(-38 16) rotate({sp:.0f})"><path d="M0 0 m-14 0 a14 14 0 1 1 14 14 a8 8 0 1 1 -8 -8" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>'
                 f'<g transform="translate(38 16) rotate({-sp:.0f})"><path d="M0 0 m-14 0 a14 14 0 1 1 14 14 a8 8 0 1 1 -8 -8" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>'
                 f'<path d="M-72 -34 Q -44 -24 -16 -24 M16 -24 Q 44 -24 72 -34" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 72 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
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
    if kind == "frown":      # copying grumpo's glare: cute serious
        o.append(eyes + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-8 16 q8 -6 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks)
    elif kind == "side":     # suspicious side-eye
        o.append(f'<ellipse cx="{-14+lx*5:.1f}" cy="-2" rx="6" ry="5" fill="{d}"/><ellipse cx="{14+lx*5:.1f}" cy="-2" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -8 h14 M8 -8 h14" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-6 15 h12" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks)
    elif kind == "blow":
        o.append(f'<path d="M-21 -3 q7 5 14 0 M7 -3 q7 5 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<circle cx="0" cy="15" r="5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 '<ellipse cx="-24" cy="10" rx="11" ry="8" fill="#ffb07a" opacity="0.75"/><ellipse cx="24" cy="10" rx="11" ry="8" fill="#ffb07a" opacity="0.75"/>')
    elif kind == "giggle":
        o.append(f'<path d="M-21 -2 q7 -10 14 0 M7 -2 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-12 8 q12 {16+4*abs(math.sin(t*20)):.0f} 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>' + cheeks)
    elif kind == "wink":
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -3 q7 -8 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 10 q10 12 20 0" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>' + cheeks)
    elif kind == "proud":    # copying victory: eyes closed, big smile
        o.append(f'<path d="M-21 -2 q7 -10 14 0 M7 -2 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>' + cheeks)
    elif kind == "focus":
        o.append(eyes + f'<path d="M-23 -18 l13 3 M23 -18 l-13 3" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-6 15 q6 4 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks)
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- state: grumpo
def gpos_lane(v, X=XL, r=GR):
    s = S(v)
    return LX(X, v), LY(v) - r * s, s


def grumpo_state(t):
    g = dict(x=GX, y=GY, m=1.0, ex="grumpy", kind=None, rot=0.0, sx=1.0, sy=1.0, red=0.0, look=(0, -0.6), arms=[],
             clip=False, pinhead=False, zip=False, far=False, stars=0.0)
    HOLD = (GX + 78, GY + 64)
    ball = ("ball",)
    if t < T_WIND:
        g["arms"] = [("R", HOLD, ball)]
        if T_BLOW_G[0] <= t < T_BLOW_G[1]:
            k = eio(seg(t, T_BLOW_G[0], T_BLOW_G[0] + 0.15)) * (1 - eio(seg(t, T_BLOW_G[1] - 0.15, T_BLOW_G[1])))
            g["arms"].append(("L", lp((GX - 110, GY + 90), (GX - 52, GY + 64), k), None))
            if k > 0.6:
                g.update(ex="none", kind="blow")
        if T_WIG_G[0] <= t < T_WIG_G[1]:
            q = math.sin((t - T_WIG_G[0]) * 15) * math.sin(math.pi * seg(t, T_WIG_G[0], T_WIG_G[1]))
            g["rot"] = 8 * q
            g["x"] = GX + 10 * q
            g.update(ex="smug", look=(0, 0.2))
        if T_SUS_G <= t < T_UP_G:
            g.update(ex="suspicious", look=(1, 0.1))
        if T_UP_G <= t < T_HOP_G:
            k = eback(seg(t, T_UP_G, T_UP_G + 0.22)) * (1 - eio(seg(t, T_UP_G + 0.55, T_UP_G + 0.8)))
            g["arms"] = [("R", lp(HOLD, (GX + 30, GY - 200), k), ball)]
            g.update(ex="suspicious", look=(1, -0.4))
        if T_HOP_G <= t < T_GLARE:
            p = seg(t, T_HOP_G, T_HOP_G + 0.36)
            g["y"] = GY - 70 * math.sin(math.pi * p)
            if p >= 1:
                sx, sy = squash(t, T_HOP_G + 0.36, 0.25, 0.2)
                g["sx"], g["sy"] = sx, sy
            g.update(ex="suspicious", look=(1, 0))
        if t >= T_GLARE:
            k = seg(t, T_GLARE, T_GLARE + 0.2)
            g.update(ex="angry", look=(1, 0), red=0.4 * k * (1 - seg(t, T_WIND - 0.25, T_WIND)))
            g["x"] = GX + 3 * math.sin(t * 70) * g["red"]
            g["rot"] = 4 * k
    elif t < T_GREL + 0.35:
        # windup: arm out to the side and back, then swing down and forward into the lane
        g.update(ex="angry", look=(0, -1), red=0.0)
        if t < T_GREL - 0.2:
            k = eio(seg(t, T_WIND, T_GREL - 0.2))
            g["arms"] = [("R", lp((GX + 78, GY + 64), (GX + 190, GY - 40), k), ball)]
            g["rot"] = -10 * k
        elif t < T_GREL:
            k = ein(seg(t, T_GREL - 0.2, T_GREL))
            g["arms"] = [("R", lp((GX + 190, GY - 40), (GX + 30, GY + 120), k), ball)]
            g["rot"] = lerp(-10, 12, k)
            g["sy"] = 1 - 0.1 * k
            g["sx"] = 1 + 0.06 * k
            g["y"] = GY + GR * 0.1 * k
        else:
            k = eout(seg(t, T_GREL, T_GREL + 0.35))
            g["arms"] = [("R", lp((GX + 30, GY + 120), (GX + 60, GY - 30), k), None)]
            g["rot"] = 12 * (1 - k)
            g["sy"] = 0.9 + 0.1 * k
            g["sx"] = 1.06 - 0.06 * k
            g["y"] = GY + GR * 0.1 * (1 - k)
    elif t < T_GWIN:
        g.update(ex="smug", look=(0, -1))
        g["arms"] = [("R", (GX + 60, GY - 30), None)]
    elif t < T_LOOK2:
        k = eback(seg(t, T_GWIN, T_GWIN + 0.25))
        w = math.sin((t - T_GWIN) * 12)
        g.update(ex="none", kind="pleased")
        g["arms"] = [("R", lp((GX + 60, GY - 30), (GX + 150, GY - 140 + 10 * w), k), None),
                     ("L", lp((GX - 100, GY + 90), (GX - 150, GY - 140 - 10 * w), k), None)]
        g["y"] = GY - 30 * abs(math.sin((t - T_GWIN) * 7)) * k
        if t >= T_NWIN + 0.25:
            g.update(ex="suspicious", kind=None, look=(1, 0))
            g["y"] = GY
    elif t < T_LAUGH:
        k = eio(seg(t, T_LOOK2, T_LOOK2 + 0.25))
        g.update(ex="smug", look=(1, 0.2))
        g["arms"] = [("R", lp((GX + 150, GY - 140), (GX + 90, GY + 80), k), None),
                     ("L", lp((GX - 150, GY - 140), (GX - 90, GY + 80), k), None)]
        if t >= T_NREL + 0.15:
            g.update(look=(1, -0.6))
    elif t < T_BORED:
        q = math.sin((t - T_LAUGH) * 26)
        g.update(ex="none", kind="laugh")
        g["arms"] = [("L", (GX - 60, GY + 100 + 6 * q), None), ("R", (GX + 70, GY + 96 - 6 * q), None)]
        g["sy"] = 1 + 0.03 * q
        g["rot"] = 3 * q
    elif t < T_SHOCK:
        k = eio(seg(t, T_BORED, T_BORED + 0.3))
        g.update(ex="none", kind="soft" if (t - T_BORED) % 1.3 < 0.85 else "yawn", look=(1, -1))
        g["arms"] = [("L", lp((GX - 60, GY + 100), (GX + 4, GY + 132), k), None)]
        g["rot"] = -6 * k
        g["sy"] = 1 - 0.04 * k
        g["y"] = GY + GR * 0.04 * k
    elif t < T_CROUCH:
        if t < T_ANGRY:
            sx, sy = squash(t, T_SHOCK, 0.35, 0.3)
            g.update(ex="shock", look=(1, 0), sx=sx, sy=sy)
            g["arms"] = [("L", (GX - 150, GY - 60), None), ("R", (GX + 150, GY - 60), None)]
        elif t < T_IDEA:
            r = 0.45 * seg(t, T_ANGRY, T_ANGRY + 0.25)
            g.update(ex="angry", look=(1, 0), red=r)
            g["x"] = GX + 4 * math.sin(t * 70) * r
            g["arms"] = [("L", (GX - 120, GY + 50), None), ("R", (GX + 120, GY + 50), None)]
        else:
            g.update(ex="smug", look=(1, 0.1), red=0.4 * (1 - seg(t, T_IDEA, T_IDEA + 0.3)))
            k = eback(seg(t, T_IDEA, T_IDEA + 0.25))
            g["arms"] = [("R", lp((GX + 120, GY + 50), (GX + 110, GY - 120), k), None)]
            if t > T_IDEA + 0.3:
                g.update(look=(-0.2, -1))
    elif t < T_GLEAP:
        k = eio(seg(t, T_CROUCH, T_CROUCH + 0.2))
        q = math.sin((t - T_CROUCH) * 20) * k
        g.update(ex="smug", look=(0, -1))
        g["sy"] = 1 - 0.2 * k
        g["sx"] = 1 + 0.12 * k
        g["y"] = GY + GR * 0.2 * k
        g["rot"] = 6 * q
        g["arms"] = [("L", (GX - 140, GY + 90 - 20 * k), None), ("R", (GX + 140, GY + 90 - 20 * k), None)]
    elif t < T_GROLL:
        p = seg(t, T_GLEAP, T_GROLL)
        x1, y1, s1 = gpos_lane(0.0)
        g["x"] = lerp(GX, x1, eio(p))
        g["y"] = lerp(GY, y1, eio(p)) - 160 * math.sin(math.pi * p)
        g["m"] = lerp(1.0, s1, p)
        g["rot"] = -40 * p
        g.update(ex="smug", look=(0, -1), zip=False)
        g["sx"], g["sy"] = 0.9 + 0.1 * p, 1.1 - 0.1 * p
    elif t < T_GSTRIKE + 0.4:
        if t < T_GSTRIKE:
            p = seg(t, T_GROLL, T_GSTRIKE)
            v = 1.0 * p ** 1.35
        else:
            v = lerp(1.0, 1.32, seg(t, T_GSTRIKE, T_GSTRIKE + 0.3))
        x, y, s = gpos_lane(v)
        if v > VB:
            y = Y_BACK - GR * s + (v - VB) * 1200
            g["clip"] = True
        g.update(x=x, y=y, m=s, far=v > 0.1, ex="angry", look=(0, -1), zip=True)
        g["rot"] = -40 - (t - T_GROLL) * 720
    elif t < T_GDECK0:
        # pops up out of the pit, dizzy
        x = LX(XL - 120, PIT_V)
        s = S(PIT_V)
        f = 0.8 * eback(seg(t, T_GPOP, T_GPOP + 0.3)) if t >= T_GPOP else 0.0
        g.update(x=x, y=Y_BACK + GR * s * (1 - 2 * f), m=s, clip=True, far=True, ex="none", kind="dizzy", stars=1.0)
    elif t < T_NSTRIKE:
        x1, y1, s1 = gpos_lane(0.97)
        x0 = LX(XL - 120, PIT_V)
        s0 = S(PIT_V)
        y0 = Y_BACK + GR * s0 * (1 - 1.6)
        p = seg(t, T_GDECK0, T_GDECK1)
        g.update(x=lerp(x0, x1, eio(p)), y=lerp(y0, y1, eio(p)) - 40 * math.sin(math.pi * p), m=lerp(s0, s1, p), far=True,
                 ex="grumpy", look=(0, 0.3), clip=p < 0.3)
        if p >= 1:
            sx, sy = squash(t, T_GDECK1, 0.25, 0.2)
            g["sx"], g["sy"] = sx, sy
        if t < T_GDECK1:
            g.update(ex="none", kind="dizzy", stars=1.0)
        if t >= T_HEADPIN:
            g["pinhead"] = True
            sx, sy = squash(t, T_HEADPIN, 0.3, 0.25)
            g["sx"], g["sy"] = sx, sy
            g.update(ex="grumpy", look=(0, -1) if t < T_HEADPIN + 0.6 else (0, 0.4))
        if t >= 20.55:
            g.update(ex="shock", look=(0, 1), kind=None)
            g["x"] += 2.5 * math.sin(t * 80)
    elif t < T_POP2:
        p = seg(t, T_NSTRIKE, T_NSTRIKE + 0.5)
        x1, y1, s1 = gpos_lane(0.97)
        x2 = LX(XL - 120, PIT_V)
        s2 = S(PIT_V)
        y2 = Y_BACK + GR * s2 + 30
        g.update(x=lerp(x1, x2, p), y=lerp(y1, y2, ein(p)) - 160 * math.sin(math.pi * p * 0.9), m=lerp(s1, s2, p), far=True,
                 ex="shock", look=(0, 0), clip=p > 0.55, rot=-500 * p)
    elif t < T_SET3 + 0.4:
        s = S(PIT_V)
        x = LX(XL - 120, PIT_V)
        f = 0.8 * eback(seg(t, T_POP2, T_POP2 + 0.3))
        g.update(x=x, y=Y_BACK + GR * s * (1 - 2 * f), m=s, clip=True, far=True, ex="none", kind="dizzy",
                 stars=1.0 - seg(t, T_PINFALL - 0.2, T_PINFALL))
        if t >= T_PINFALL:
            g["pinhead"] = True
            sx, sy = squash(t, T_PINFALL, 0.3, 0.3)
            g.update(sx=sx, sy=sy, kind=None, ex="grumpy", look=(0, -1))
        if t >= T_GLARE3:
            g.update(ex="angry", look=(1, 0), red=0.35)
        rb = rack_bottom(t, 0)
        top = g["y"] - GR * s - (57 * S(1.0) if g["pinhead"] else 0)
        if top < rb:
            g["y"] += rb - top
    else:
        s = S(PIT_V)
        g.update(x=LX(XL - 120, PIT_V), y=Y_BACK + GR * s + 40, m=s, clip=True, far=True)
    return g


# ---------------------------------------------------------------- state: nibbo
def nibbo_state(t):
    n = dict(x=NX, y=NY, m=1.0, ex="happy", face=None, rot=0.0, sx=1.0, sy=1.0, look=(0, 0), arms=[],
             clip=False, far=False, zip=False, stars=0.0, puff=0.0)
    HOLD = (NX - 66, NY + 56)
    ball = ("pball",)
    if t < T_NWIND:
        n["arms"] = [("L", HOLD, ball)]
        n.update(ex="none", face="focus", look=(0, -0.6))
        if T_BLOW_N[0] <= t < T_BLOW_N[1]:
            k = eio(seg(t, T_BLOW_N[0], T_BLOW_N[0] + 0.15)) * (1 - eio(seg(t, T_BLOW_N[1] - 0.15, T_BLOW_N[1])))
            n["arms"].append(("R", lp((NX + 100, NY + 80), (NX + 26, NY + 34), k), None))
            if k > 0.6:
                n.update(face="blow")
        if T_WIG_N[0] <= t < T_WIG_N[1]:
            q = math.sin((t - T_WIG_N[0]) * 15) * math.sin(math.pi * seg(t, T_WIG_N[0], T_WIG_N[1]))
            n["rot"] = -8 * q
            n["x"] = NX - 10 * q
            n.update(ex="happy", face=None)
        if T_SUS_N <= t < T_UP_N:
            n.update(face="side", look=(-1, 0))
        if T_UP_N <= t < T_HOP_N:
            k = eback(seg(t, T_UP_N, T_UP_N + 0.22)) * (1 - eio(seg(t, T_UP_N + 0.55, T_UP_N + 0.8)))
            n["arms"] = [("L", lp(HOLD, (NX - 26, NY - 190), k), ball)]
            n.update(face="side", look=(-1, -0.3))
        if T_HOP_N <= t < T_GLARE_N:
            p = seg(t, T_HOP_N, T_HOP_N + 0.36)
            n["y"] = NY - 70 * math.sin(math.pi * p)
            if p >= 1:
                sx, sy = squash(t, T_HOP_N + 0.36, 0.25, 0.2)
                n["sx"], n["sy"] = sx, sy
            n.update(face="side", look=(-1, 0))
        if T_GLARE_N <= t < T_WIND + 0.3:
            n.update(face="frown", look=(-1, 0))
            n["rot"] = -4 * seg(t, T_GLARE_N, T_GLARE_N + 0.2)
        if T_WIND + 0.3 <= t < T_GHIT + 0.3:
            n.update(ex="wow", face=None, look=(-0.3, -1))
        if t >= T_GHIT + 0.3:
            n.update(ex="none", face="giggle", look=(-1, 0))
        if T_NWIN <= t < T_NWIND:
            k = eback(seg(t, T_NWIN, T_NWIN + 0.25))
            w = math.sin((t - T_NWIN) * 12)
            n.update(face="proud")
            n["arms"] = [("L", lp(HOLD, (NX - 140, NY - 130 - 10 * w), k), ball), ("R", lp((NX + 90, NY + 70), (NX + 140, NY - 130 + 10 * w), k), None)]
            n["y"] = NY - 30 * abs(math.sin((t - T_NWIN) * 7)) * k
            if t >= T_LOOK2 + 0.05:
                kk = eio(seg(t, T_LOOK2 + 0.05, T_NWIND))
                n["arms"] = [("L", lp((NX - 140, NY - 130), HOLD, kk), ball)]
                n["y"] = NY
                n.update(face="focus", look=(0, -1))
    elif t < T_NREL + 0.35:
        n.update(ex="none", face="focus", look=(0, -1))
        if t < T_NREL - 0.2:
            k = eio(seg(t, T_NWIND, T_NREL - 0.2))
            n["arms"] = [("L", lp(HOLD, (NX - 170, NY - 40), k), ball)]
            n["rot"] = 10 * k
        elif t < T_NREL:
            k = ein(seg(t, T_NREL - 0.2, T_NREL))
            n["arms"] = [("L", lp((NX - 170, NY - 40), (NX - 30, NY + 110), k), ball)]
            n["rot"] = lerp(10, -12, k)
            n["sy"] = 1 - 0.1 * k
            n["y"] = NY + NR * 0.1 * k
        else:
            k = eout(seg(t, T_NREL, T_NREL + 0.35))
            n["arms"] = [("L", lp((NX - 30, NY + 110), (NX - 60, NY - 30), k), None)]
            n["rot"] = -12 * (1 - k)
            n["sy"] = 0.9 + 0.1 * k
            n["y"] = NY + NR * 0.1 * (1 - k)
    elif t < T_SHOCK:
        n.update(ex="none", face="focus", look=(0, -1))
        n["arms"] = [("L", (NX - 70, NY + 40), None), ("R", (NX + 70, NY + 40), None)]
        n["rot"] = 3 * math.sin(t * 4)
        if t >= T_NHIT + 0.9:
            n.update(ex="joy", face=None)
            p = seg(t, T_NHIT + 0.9, T_NHIT + 1.25)
            n["y"] = NY - 60 * math.sin(math.pi * p)
    elif t < T_NHOPX0:
        n.update(ex="joy", face=None, look=(-1, 0))
        p = seg(t, T_SHOCK - 0.1, T_SHOCK + 0.3)
        n["y"] = NY - 50 * math.sin(math.pi * p)
        n["arms"] = [("L", (NX - 120, NY - 110), None), ("R", (NX + 120, NY - 110), None)]
        if t >= T_ANGRY:
            n.update(ex="none", face="giggle", look=(-1, 0))
            n["arms"] = [("L", (NX - 30, NY + 40), None), ("R", (NX + 40, NY + 46), None)]
        if t >= T_CROUCH + 0.1:
            n.update(ex="none", face="side", look=(-1, 0.4))
        if t >= T_GLEAP:
            n.update(ex="wow", face=None, look=(-0.6, -1))
    elif t < T_NHOPX1:
        p = seg(t, T_NHOPX0, T_NHOPX1)
        n.update(x=lerp(NX, GX, eio(p)), y=NY - 220 * math.sin(math.pi * p), ex="joy")
    elif t < T_NLEAP:
        n.update(x=GX, ex="none", face="focus", look=(0, -1))
        if t >= T_NCROUCH:
            k = eio(seg(t, T_NCROUCH, T_NCROUCH + 0.2))
            q = math.sin((t - T_NCROUCH) * 20) * k
            n["sy"] = 1 - 0.2 * k
            n["sx"] = 1 + 0.12 * k
            n["y"] = NY + NR * 0.2 * k
            n["rot"] = 6 * q
            n["arms"] = [("L", (GX - 130, NY + 80 - 20 * k), None), ("R", (GX + 130, NY + 80 - 20 * k), None)]
    elif t < T_NROLL:
        p = seg(t, T_NLEAP, T_NROLL)
        x1, y1, s1 = gpos_lane(0.0, XL, NR)
        n.update(x=lerp(GX, x1, eio(p)), y=lerp(NY, y1, eio(p)) - 160 * math.sin(math.pi * p), m=lerp(1, s1, p),
                 rot=40 * p, ex="joy", face=None)
    elif t < T_NSTRIKE + 0.35:
        if t < T_NSTRIKE:
            v = 0.97 * seg(t, T_NROLL, T_NSTRIKE) ** 1.3
        else:
            v = lerp(0.97, 1.3, seg(t, T_NSTRIKE, T_NSTRIKE + 0.3))
        x, y, s = gpos_lane(v, XL, NR)
        if v > VB:
            y = Y_BACK - NR * s + (v - VB) * 1200
            n["clip"] = True
        n.update(x=x, y=y, m=s, far=v > 0.1, ex="joy", zip=True, rot=40 + (t - T_NROLL) * 760)
    elif t < T_SET3 + 0.4:
        s = S(PIT_V)
        x = LX(XL + 120, PIT_V)
        f = 0.75 * eback(seg(t, T_POP2 + 0.12, T_POP2 + 0.42)) if t >= T_POP2 + 0.12 else 0.0
        n.update(x=x, y=Y_BACK + NR * s * (1 - 2 * f), m=s, clip=True, far=True, ex="dizzy", stars=1.0)
        if t >= T_PINFALL + 0.1:
            n.update(ex="none", face="giggle", look=(-1, 0), stars=0.0)
        rb = rack_bottom(t, 0)
        top = n["y"] - NR * s
        if top < rb:
            n["y"] += rb - top
    else:
        s = S(PIT_V)
        x = LX(XL + 150, PIT_V)
        f = 0.0
        if t >= T_NPOP3:
            f = 1.0 * eback(seg(t, T_NPOP3, T_NPOP3 + 0.3))
        if t >= T_YANK0:
            f = 1.0 * (1 - ein(seg(t, T_YANK0, T_YANK1)))
        n.update(x=x, y=Y_BACK + NR * s * (1 - 2 * f), m=s, clip=True, far=True, ex="happy", look=(0, 0))
        if T_NBLOW3 <= t < T_GRAB:
            k = eio(seg(t, T_NBLOW3, T_NBLOW3 + 0.15))
            n["arms"] = [("R", (x + 26 * s * k + 90 * s * (1 - k), n["y"] + 30 * s), None)]
            n.update(ex="none", face="blow")
            n["puff"] = 1.0
            if t > T_GRAB - 0.25:
                n.update(face="wink")
                n["puff"] = 0.0
        if t >= T_GRAB:
            n.update(ex="uhoh", face=None)
    return n


# ---------------------------------------------------------------- drawing actors
def held_item(item, x, y, m):
    if not item:
        return ""
    if item[0] == "ball":
        return bowl_ball(x, y - 30 * m, 44 * m, "g", 20)
    if item[0] == "pball":
        return bowl_ball(x, y - 24 * m, 34 * m, "n", -20)
    return ""


def draw_arm_g(g, side, tgt):
    m = g["m"]
    ink = mix_hex(INK, "#3a0505", g["red"])
    gfill = mix_hex(GFILL, "#ff6a52", g["red"])
    sx_ = g["x"] + (95 if side == "R" else -95) * GS * m * g["sx"]
    sy_ = g["y"] + 28 * GS * m * g["sy"]
    tx, ty = tgt
    sag = 18 if ty > sy_ - 40 else -16
    return arm(sx_, sy_, tx, ty, ink, 13 * m, sag * m) + hand(tx, ty, gfill, OL, 16 * m, 5 * m)


def draw_arm_n(n, side, tgt):
    m = n["m"]
    sx_ = n["x"] + (80 if side == "R" else -80) * m * n["sx"]
    sy_ = n["y"] + 10 * m
    tx, ty = tgt
    sag = 12 if ty > sy_ - 30 else -12
    return arm(sx_, sy_, tx, ty, NS, 10 * m, sag * m) + hand(tx, ty, NB, NS, 13 * m, 5 * m)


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


def clipwrap(ctx, svg):
    cid = ctx.uid("pit")
    ctx.defs.append(f'<clipPath id="{cid}" clipPathUnits="userSpaceOnUse"><rect x="-2000" y="-2000" width="5000" height="{2000+Y_BACK:.1f}"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{svg}</g>'


def draw_grumpo(ctx, g, t):
    o = []
    m = g["m"]
    if not g["far"] and not g["clip"]:
        ground = FLOOR if m > 0.97 else LY(0.0)
        o.append(shadow(g["x"], ground + 6 * m, 120 * m, 1 - cl((GY - g["y"]) / 400)))
    elif g["far"] and not g["clip"]:
        o.append(shadow(g["x"], g["y"] + GR * m, 110 * m, 0.8))
    o.append(grumpo(ctx, g["x"], g["y"], GS * m, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["kind"] and g["ex"] == "none":
        o.append(grumpo_extra(g["x"], g["y"], GS * m, g["rot"], g["sx"], g["sy"], g["kind"], t, g["red"]))
    if g["pinhead"]:
        o.append(pin(g["x"] + 4 * m, g["y"] - GR * m * g["sy"] + 6 * m, S(1.0) * 0.95, 3 * math.sin(t * 3)))
    o.append(dizzy_stars(g["x"], g["y"], GR * m, t, g["stars"]))
    for a in g["arms"]:
        o.append(draw_arm_g(g, a[0], a[1]))
        o.append(held_item(a[2] if len(a) > 2 else None, a[1][0], a[1][1], m))
    if g["zip"]:
        o.append(f'<g opacity="0.85">' + "".join(
            f'<line x1="{g["x"] + k*28*m - 40*m:.1f}" y1="{g["y"] + GR*m*1.1:.1f}" x2="{g["x"] + k*28*m - 40*m:.1f}" y2="{g["y"] + GR*m*1.1 + 90*m:.1f}" stroke="#fff" stroke-width="{7*m:.1f}" stroke-linecap="round"/>'
            for k in range(4)) + '</g>')
    svg = "".join(o)
    return clipwrap(ctx, svg) if g["clip"] else svg


def draw_nibbo(ctx, n, t):
    o = []
    m = n["m"]
    if not n["far"] and not n["clip"]:
        ground = FLOOR if m > 0.97 else LY(0.0)
        o.append(shadow(n["x"], ground + 6 * m, 100 * m, 1 - cl((NY - n["y"]) / 400)))
    o.append(nibbo(ctx, n["x"], n["y"], NR * m, n["ex"], rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(nib_face(n["x"], n["y"], NR * m, n["rot"], n["sx"], n["sy"], n["face"], n["look"], t))
    o.append(dizzy_stars(n["x"], n["y"], NR * m, t + 1, n["stars"]))
    for a in n["arms"]:
        o.append(draw_arm_n(n, a[0], a[1]))
        o.append(held_item(a[2] if len(a) > 2 else None, a[1][0], a[1][1], m))
    if n["zip"]:
        o.append(f'<g opacity="0.85">' + "".join(
            f'<line x1="{n["x"] + k*26*m - 36*m:.1f}" y1="{n["y"] + NR*m*1.1:.1f}" x2="{n["x"] + k*26*m - 36*m:.1f}" y2="{n["y"] + NR*m*1.1 + 80*m:.1f}" stroke="#fff" stroke-width="{6*m:.1f}" stroke-linecap="round"/>'
            for k in range(4)) + '</g>')
    svg = "".join(o)
    return clipwrap(ctx, svg) if n["clip"] else svg


def puffs(x, y, t, t0, t1, dirx=-1, sc=1.0):
    if not (t0 <= t < t1):
        return ""
    o = []
    for k in range(3):
        q = ((t - t0) * 2.4 + k / 3) % 1
        xx = x + dirx * (20 + 90 * q) * sc
        yy = y - (10 + 50 * q) * sc
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{(10+12*q)*sc:.1f}" fill="#ffffff" stroke="#c8c2d8" stroke-width="{3*sc:.1f}" opacity="{0.9*(1-q):.2f}"/>')
    return "".join(o)


def sym(x, y, ch, p, color, sc=1.0):
    s = symbol(0, 0, ch, p, color)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f})">{s}</g>' if s else ""


def strike_badge(x, y, t, t0, sc=1.0):
    if not (t0 <= t < t0 + 1.3):
        return ""
    k = eback(seg(t, t0, t0 + 0.25))
    op = 1 - seg(t, t0 + 1.05, t0 + 1.3)
    k = max(0.01, k)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sc*k:.3f}) rotate({-8 + 6*math.sin((t-t0)*6):.1f})" opacity="{op:.2f}">'
            f'<rect x="-34" y="-34" width="68" height="68" rx="14" fill="#ffffff" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-18 -18 L18 18 M18 -18 L-18 18" stroke="#e8243a" stroke-width="12" stroke-linecap="round"/>'
            f'<circle r="58" fill="none" stroke="#fff27a" stroke-width="6" opacity="{(1-seg(t,t0,t0+0.5)):.2f}" transform="scale({1+seg(t,t0,t0+0.5):.2f})"/></g>')


def dust(x, y, t, t0, sc=1.0, d=0.6):
    if not (t0 <= t < t0 + d):
        return ""
    q = seg(t, t0, t0 + d)
    o = []
    for k in range(5):
        a = math.radians(-160 + k * 35)
        r = (20 + 70 * eout(q)) * sc
        o.append(f'<circle cx="{x + r*math.cos(a):.1f}" cy="{y + r*math.sin(a)*0.6:.1f}" r="{(14+10*q)*sc:.1f}" fill="#e8dcc8" stroke="#bfae94" stroke-width="{3*sc:.1f}" opacity="{0.9*(1-q):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- camera
FAR_L = (458, 878)
CK = [(0.0, (540, 1340, 1.6)), (2.5, (540, 1338, 1.62)), (4.9, (540, 1336, 1.66)), (5.5, (540, 1330, 1.55)),
      (6.05, (540, 1100, 1.3)), (7.05, (FAR_L[0], 880, 2.25)), (7.65, (FAR_L[0], 880, 2.25)), (8.05, (540, 1336, 1.6)),
      (9.4, (540, 1336, 1.6)), (10.0, (540, 1090, 1.3)), (11.2, (560, 1070, 1.33)), (11.75, (626, 882, 2.2)),
      (13.1, (626, 882, 2.25)), (13.45, (540, 1336, 1.6)), (15.1, (520, 1340, 1.66)), (15.6, (500, 1260, 1.36)),
      (16.85, (FAR_L[0], 880, 2.2)), (17.4, (FAR_L[0], 876, 2.35)), (18.95, (FAR_L[0], 874, 2.4)),
      (19.55, (520, 1090, 1.3)), (20.25, (500, 1100, 1.32)), (21.2, (FAR_L[0], 876, 2.3)), (21.5, (FAR_L[0], 876, 2.3)),
      (23.0, (462, 860, 2.65)), (24.4, (470, 850, 3.0)), (DUR, (472, 848, 3.15))]
SHAKES = [(T_GHIT, 10, 0.35), (T_GSTRIKE, 12, 0.4), (T_GPIT, 6, 0.25), (T_NSTRIKE, 12, 0.4), (T_SET3 + 0.25, 8, 0.3),
          (T_HEADPIN, 3, 0.2), (T_PINFALL, 4, 0.2), (T_YANK1, 4, 0.2)]


def camera(t):
    cx, cy, z = kf(t, CK)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cam = camera(t)
    g = grumpo_state(t)
    n = nibbo_state(t)
    L = [back_and_lanes(t)]
    # pit-level actors (clipped) are drawn before the rack + pins
    far_actors = []
    near_actors = []
    for who, st, fn in (("g", g, draw_grumpo), ("n", n, draw_nibbo)):
        (far_actors if (st["far"] or st["clip"]) else near_actors).append((st, fn))
    # balls behind the pins once past the deck
    bg = ball_g_state(t)
    bn = ball_n_state(t)
    behind_balls = []
    front_balls = []
    for st, kind, r0 in ((bg, "g", 44), (bn, "n", 34)):
        if st is None:
            continue
        svg = draw_ball(st, kind, r0)
        if st[0] > VB:
            svg = clipwrap(ctx, svg)
        if st[0] > 0.96:
            behind_balls.append(svg)
        else:
            front_balls.append((st[0], svg))
    L.extend(behind_balls)
    for st, fn in far_actors:
        if st["clip"]:
            L.append(fn(ctx, st, t))
    L.append(rack(XL, rack_bottom(t, 0)))
    L.append(pin_layer(t, 0))
    L.append(pin_layer(t, 1))
    L.append(masking_panel(t))
    L.append(headpin_free(t))
    for st, fn in far_actors:
        if not st["clip"]:
            L.append(fn(ctx, st, t))
    # rolling balls on the lane (far ones first)
    for v, svg in sorted(front_balls, key=lambda a: -a[0]):
        if v > 0.07:
            L.append(svg)
    # grumpo's purple hand yanking nibbo (from inside the pit)
    if T_GRAB - 0.1 <= t < T_YANK1 + 0.05:
        s = S(PIT_V)
        hx = n["x"] - 40 * s
        hy = n["y"] + 20 * s
        k = eout(seg(t, T_GRAB - 0.1, T_GRAB))
        y0 = Y_BACK + 40
        tx, ty = lerp(hx - 30 * s, hx, k), lerp(y0, hy, k)
        L.append(clipwrap(ctx, arm(hx - 60 * s, y0, tx, ty, INK, 13 * s, -10 * s) + hand(tx, ty, GFILL, OL, 18 * s, 5 * s)))
    L.append(approach())
    L.append(ball_return())
    for st, fn in near_actors:
        L.append(fn(ctx, st, t))
    for v, svg in front_balls:
        if v <= 0.07:
            L.append(svg)

    # ---- effects
    fs = S(1.0)
    L.append(puffs(g["x"] - 70, g["y"] + 50, t, T_BLOW_G[0] + 0.2, T_BLOW_G[1] - 0.1, -1))
    L.append(puffs(n["x"] + 40, n["y"] + 30, t, T_BLOW_N[0] + 0.2, T_BLOW_N[1] - 0.1, 1, 0.8))
    L.append(sym(g["x"] + 40, g["y"] - 190, "?", seg(t, T_SUS_G, T_SUS_G + 0.7), "#3a7ad6"))
    L.append(sym(g["x"] + 20, g["y"] - 200, "!", seg(t, T_IDEA, T_IDEA + 0.6), "#ffb020"))
    L.append(sym(n["x"] - 10, n["y"] - 170, "?", seg(t, T_CROUCH + 0.1, T_CROUCH + 0.6), "#3a7ad6"))
    L.append(sym(g["x"], g["y"] - GR * g["m"] * 1.6, "!", seg(t, 20.55, 21.1), "#d62d20", g["m"]))
    L.append(sym(g["x"] + 30 * g["m"], g["y"] - GR * g["m"] * 1.7, "!", seg(t, T_GLARE3, T_GLARE3 + 0.6), "#d62d20", g["m"] * 0.9))
    # strike impacts + badges
    hx, hy, hs = pin_base(XL, 0)
    L.append(impact(hx, hy - 30 * hs, seg(t, T_GHIT, T_GHIT + 0.25)))
    L.append(impact(hx, hy - 30 * hs, seg(t, T_GSTRIKE, T_GSTRIKE + 0.3)))
    L.append(impact(hx, hy - 50 * hs, seg(t, T_NSTRIKE, T_NSTRIKE + 0.3)))
    L.append(strike_badge(LX(XL, 1.0) + 70, 812, t, T_GHIT + 0.15, 0.62))
    L.append(strike_badge(LX(XR, 1.0) - 70, 812, t, T_NHIT + 1.0, 0.62))
    L.append(strike_badge(LX(XL, 1.0) + 70, 812, t, T_GSTRIKE + 0.15, 0.62))
    L.append(strike_badge(LX(XL, 1.0) + 70, 812, t, T_NSTRIKE + 0.15, 0.62))
    L.append(dust(LX(XL - 40, PIT_V), Y_BACK - 6, t, T_GPIT, fs))
    L.append(dust(LX(XL, PIT_V), Y_BACK - 6, t, T_NSTRIKE + 0.35, fs))
    L.append(dust(LX(XL, PIT_V), Y_BACK - 6, t, T_SET3 + 0.25, fs * 1.2))
    L.append(dust(LX(XL, PIT_V), Y_BACK - 6, t, T_YANK1, fs * 0.8))
    if T_NBLOW3 + 0.15 <= t < T_GRAB - 0.25:
        L.append(puffs(n["x"] + 30 * fs, n["y"] + 10 * fs, t, T_NBLOW3 + 0.15, T_GRAB - 0.25, 1, fs * 0.9))
    L.append(sym(n["x"], n["y"] - NR * n["m"] * 1.5, "!", seg(t, T_GRAB, T_GRAB + 0.5), "#d62d20", n["m"]))
    L.append(sym(g["x"] - 60, g["y"] - 210, "!", seg(t, T_SHOCK, T_SHOCK + 0.6), "#d62d20"))
    if T_LAUGH <= t < T_BORED:
        for k in range(2):
            q = ((t - T_LAUGH) * 2.2 + k / 2) % 1
            sd = -1 if k else 1
            L.append(f'<path d="M{GX + sd*(140+20*q):.0f} {GY - 60 - 20*q:.0f} l{sd*26:.0f} -14" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{1-q:.2f}"/>')

    cx, cy, z = cam
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#1a0f20" stop-opacity="0"/><stop offset="1" stop-color="#1a0f20" stop-opacity="0.32"/></radialGradient>'
           f'{"".join(ctx.defs)}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Bowling night with a", "COPYCAT!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "pin_tok", 0.4, 0.8)
    sfx(T_BLOW_G[0] + 0.2, "blow", 0.7, 0.9)
    sfx(T_BLOW_N[0] + 0.2, "blow", 0.6, 1.5)
    sfx(T_WIG_G[0], "wobble", 0.5, 0.9)
    sfx(T_WIG_N[0], "wobble", 0.45, 1.5)
    sfx(T_SUS_G, "sneak", 0.4, 0.9)
    sfx(T_SUS_N, "sneak", 0.35, 1.4)
    sfx(T_UP_G, "whoosh", 0.4, 1.0)
    sfx(T_UP_G + 0.2, "shine", 0.3, 0.9)
    sfx(T_UP_N, "whoosh", 0.35, 1.5)
    sfx(T_UP_N + 0.2, "shine", 0.3, 1.5)
    sfx(T_HOP_G, "hop", 0.5, 0.8)
    sfx(T_HOP_G + 0.36, "thud", 0.5, 1.2)
    sfx(T_HOP_N, "hop", 0.45, 1.4)
    sfx(T_HOP_N + 0.36, "squish", 0.4, 1.6)
    sfx(T_GLARE, "grumble", 0.9, 0.8)
    sfx(T_GLARE_N, "grumble", 0.45, 1.8)
    sfx(T_WIND, "whoosh", 0.5, 0.8)
    sfx(T_GREL - 0.05, "thud", 0.7, 1.0)
    sfx(T_GREL, "ball_roll", 1.0, 1.0)
    sfx(T_GREL + 0.7, "ball_roll", 0.6, 1.1)
    sfx(T_GHIT, "strike", 1.0, 1.0)
    sfx(T_GHIT + 0.15, "ding", 0.5, 1.2)
    sfx(T_GWIN, "cheer", 0.5, 0.9)
    sfx(T_NWIN, "cheer", 0.4, 1.6)
    sfx(T_LOOK2, "sneak", 0.3, 1.0)
    sfx(T_NWIND, "whoosh", 0.4, 1.6)
    sfx(T_NREL - 0.03, "plop", 0.4, 1.6)
    sfx(T_NREL, "ball_roll", 0.35, 1.7)
    sfx(T_NREL + 1.3, "ball_roll", 0.3, 1.8)
    sfx(T_LAUGH, "laugh", 0.8, 0.8)
    sfx(T_LAUGH + 0.45, "laugh", 0.6, 0.75)
    sfx(T_BORED + 0.85, "inhale", 0.4, 0.8)
    sfx(T_BORED + 1.0, "deflate", 0.35, 0.9)
    # domino pins
    sfx(T_NHIT, "pin_tok", 0.8, 1.0)
    for i in range(1, 10):
        r, offx, v = PINS[i]
        d = 0.15 + r * 0.14 + abs(offx) / 70 * 0.06
        sfx(T_NHIT + d + 0.36, "pin_tok", 0.55 + 0.04 * r, 1.0 + 0.06 * ((i * 7) % 5))
    sfx(T_NHIT + 1.0, "ding", 0.6, 1.5)
    sfx(T_NHIT + 1.0, "cheer", 0.35, 1.7)
    sfx(T_SHOCK, "gasp", 0.8, 0.8)
    sfx(T_ANGRY, "grumble", 1.0, 0.75)
    sfx(T_IDEA, "ding", 0.6, 1.4)
    sfx(T_CROUCH, "stretch", 0.5, 1.0)
    sfx(T_GLEAP, "boing", 0.7, 0.8)
    sfx(T_GROLL - 0.02, "thud", 0.7, 0.9)
    sfx(T_GROLL, "ball_roll", 1.0, 0.85)
    sfx(T_GROLL + 0.6, "zoom", 0.5, 0.9)
    sfx(T_GSTRIKE, "strike", 1.0, 0.9)
    sfx(T_GPIT, "bonk", 0.9, 0.8)
    sfx(T_GPIT + 0.05, "clank", 0.4, 0.8)
    sfx(T_GPOP, "pop", 0.5, 0.9)
    sfx(T_GPOP + 0.1, "tweet", 0.35, 1.2)
    sfx(T_GDECK0, "hop", 0.4, 0.8)
    sfx(T_SET2, "pinsetter", 1.0, 1.0)
    sfx(T_HEADPIN, "pin_tok", 0.9, 0.8)
    sfx(T_HEADPIN + 0.02, "bonk", 0.4, 1.4)
    sfx(T_NHOPX0, "boing", 0.4, 1.6)
    sfx(T_NCROUCH, "stretch", 0.4, 1.6)
    sfx(T_NLEAP, "boing", 0.7, 1.5)
    sfx(T_NROLL - 0.02, "squish", 0.5, 1.5)
    sfx(T_NROLL, "ball_roll", 0.9, 1.25)
    sfx(20.55, "gasp", 0.6, 0.85)
    sfx(T_NSTRIKE, "strike", 1.0, 1.05)
    sfx(T_NSTRIKE + 0.02, "bonk", 0.7, 0.8)
    sfx(T_NSTRIKE + 0.35, "thud", 0.7, 0.9)
    sfx(T_POP2, "pop", 0.5, 0.85)
    sfx(T_POP2 + 0.12, "pop", 0.5, 1.5)
    sfx(T_POP2 + 0.2, "tweet", 0.35, 1.3)
    sfx(T_PINFALL - 0.35, "whoosh", 0.3, 1.8)
    sfx(T_PINFALL, "pin_tok", 1.0, 0.8)
    sfx(T_PINFALL + 0.02, "bonk", 0.6, 1.2)
    sfx(T_GLARE3, "grumble", 0.9, 0.85)
    sfx(T_GLARE3 + 0.25, "laugh", 0.35, 1.7)
    sfx(T_SET3, "pinsetter", 1.0, 0.95)
    sfx(T_SET3 + 0.25, "squish", 0.7, 0.9)
    sfx(T_SET3 + 0.27, "bonk", 0.5, 1.0)
    sfx(T_NPOP3, "pop", 0.45, 1.6)
    sfx(T_NBLOW3 + 0.15, "blow", 0.5, 1.6)
    sfx(T_GRAB - 0.25, "shine", 0.4, 1.6)
    sfx(T_GRAB, "gasp", 0.4, 1.7)
    sfx(T_YANK0, "zip", 0.6, 1.0)
    sfx(T_YANK1, "thud", 0.6, 1.1)
    sfx(T_WOBBLE, "wobble", 0.35, 1.8)
    sfx(T_TOPPLE + 0.28, "pin_tok", 0.8, 1.1)
    sfx(T_TOPPLE + 0.42, "pin_tok", 0.35, 1.3)
