"""Grumpo & Nibbo — Episode 23: Treadmill Race to SPEED 99 (gym, race + climbing counter, 60 fps).

A gym, side view: two treadmills in a row (Nibbo's on the left, Grumpo's on the right). Grumpo (red sweatband)
is already jogging at 3. Nibbo flies in, lands on the free treadmill, beeps it to 6 and gives Grumpo a smug look.
Every speed-up is answered: Grumpo jabs 12, Nibbo casually taps 25 without even looking, Grumpo mashes to 50 and is
dragged back hanging on to the handlebar. Nibbo slaps the big MAX button -> 99 and is blown out flat like a flag;
Grumpo won't lose and slaps his MAX too -> 99. Both flap horizontally, belts glowing and smoking.
Nibbo's grip slips (one hand... then the other) and he is shot off the back into the exercise-ball rack
(balls boing everywhere) and drops into the towel bin. Grumpo, still flapping, gives a smug look... lets go ON
PURPOSE, backflips over Nibbo's treadmill and lands sitting perfectly on a big fitness ball, arms crossed.
Both treadmills die in a puff of smoke; Nibbo pops out of the bin with a towel on his head, dizzy. Grumpo winks.
Ending: Grumpo wins. Structure: G race (parallel lanes) + climbing counter SPEED 3 -> 99.
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 15.0
GS = 0.92
GR = 130 * GS
NR = 112
FLOOR = 1700
BT = 1614                      # belt top
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"
TL = 350                       # treadmill length
NX0, GX0 = 110, 560            # treadmill rear x
HB = 1452                      # handlebar y
NHOME = NX0 + 180              # nibbo running x
GHOME = GX0 + 175              # grumpo running x
NY = BT - NR
GY = BT - GR
BALL = (0, FLOOR - 96, 96)     # big fitness ball
BIN = (-250, FLOOR)            # towel bin (centre x, floor)
RACK_X = -250

# ---- times
T_LAND = 0.45
T_NB = [0.75, 0.95]            # nibbo beeps 3, 6
T_NSMUG = 1.0
T_GSEE = 1.35
T_GJ = [1.85, 2.05]            # grumpo jabs 9, 12
T_NWOW = 2.2
T_NC = [2.72, 2.81, 2.90, 3.0]   # nibbo casual taps -> 25
T_GSHOCK = 3.25
T_MASH0, T_MASH1 = 3.7, 4.3
T_NSEE50 = 4.5
T_NREACH0, T_NMAX = 5.05, 5.4
T_GSEE99 = 5.7
T_GREACH0, T_GMAX = 5.85, 6.15
T_SLIP1 = 8.0
T_SLIP2 = 8.7
T_RACK = 9.05
T_TOP = 9.45
T_BIN = 9.8
T_GSMUG = 10.35
T_LETGO = 10.9
T_GLAND = 11.9
T_CROSS = 12.45
T_OFF = 12.7
T_NPOP = 13.05
T_WINK = 13.85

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


def arc(p, a, b, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - h * 4 * p * (1 - p)


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def h01(i, k=0):
    v = math.sin(i * 127.1 + k * 311.7) * 43758.5453
    return v - math.floor(v)


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


def hand(x, y, fill, stroke, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="5"/>'


# ---------------------------------------------------------------- speeds
def n_speed(t):
    if t >= T_OFF:
        return 0
    if t >= T_NMAX:
        return 99
    if t >= T_NC[0]:
        return [6, 12, 18, 25][sum(1 for x in T_NC if t >= x) - 1]
    if t >= T_NB[1]:
        return 6
    if t >= T_NB[0]:
        return 3
    return 0


def g_speed(t):
    if t >= T_OFF:
        return 0
    if t >= T_GMAX:
        return 99
    if t >= T_MASH1:
        return 50
    if t >= T_MASH0:
        return 12 + int(38 * seg(t, T_MASH0, T_MASH1))
    if t >= T_GJ[1]:
        return 12
    if t >= T_GJ[0]:
        return 9
    return 3


def _changes():
    ch = []
    prev = None
    for i in range(int(DUR * 120)):
        tt = i / 120
        v = max(n_speed(tt), g_speed(tt)) if tt < T_OFF else 99
        if v != prev:
            ch.append((tt, v))
            prev = v
    return ch


CHANGES = _changes()
STEPS = [3, 6, 12, 25, 50, 99]


def counter_val(t):
    v, b = 3, 0.0
    for tt, vv in CHANGES:
        if tt <= t:
            v, b = vv, tt
    return v, b


def _belt_pos():
    dt = 1 / 240
    n = int(DUR / dt) + 2
    pn, pg = [0.0], [0.0]
    for i in range(1, n):
        tt = i * dt
        pn.append(pn[-1] + dt * (60 + 14 * n_speed(tt)) * (n_speed(tt) > 0))
        pg.append(pg[-1] + dt * (60 + 14 * g_speed(tt)) * (g_speed(tt) > 0))
    return pn, pg


BPN, BPG = _belt_pos()


def belt_off(t, who):
    arr = BPN if who == "n" else BPG
    i = min(len(arr) - 1, int(t * 240))
    return arr[i]


def heat(t, who):
    s = n_speed(t) if who == "n" else g_speed(t)
    t0 = T_NMAX if who == "n" else T_GMAX
    if s >= 99:
        return eio(seg(t, t0, t0 + 1.2))
    if t >= T_OFF:
        return 1 - seg(t, T_OFF, T_OFF + 1.5)
    return 0.0


# ---------------------------------------------------------------- environment
def gym(t):
    o = []
    o.append('<rect x="-1200" y="-400" width="3400" height="2100" fill="#dbe8ee"/>')
    o.append('<rect x="-1200" y="1500" width="3400" height="200" fill="#b8ceda"/>')
    o.append(f'<rect x="-1200" y="1468" width="3400" height="32" fill="#ff8a3a" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-1200" y="1500" width="3400" height="10" fill="#e0682a"/>')
    for x in range(-1200, 2200, 300):
        o.append(f'<rect x="{x}" y="900" width="6" height="568" fill="#c9dbe4"/>')
    # windows with city
    for wx in (180, 820, -560):
        o.append(f'<rect x="{wx-150}" y="1000" width="300" height="300" rx="12" fill="#eef6fa" stroke="{OL}" stroke-width="7"/>'
                 f'<rect x="{wx-136}" y="1014" width="272" height="272" fill="#8fd0f5"/>'
                 f'<path d="M{wx-136} 1286 V1190 h50 v-60 h46 v90 h40 v-120 h56 v80 h44 v110z" fill="#b9e2f8"/>'
                 f'<circle cx="{wx+80}" cy="1060" r="22" fill="#fff6c8"/>'
                 f'<path d="M{wx} 1014 V1286 M{wx-136} 1150 H{wx+136}" stroke="#eef6fa" stroke-width="10"/>')
    # poster: dumbbell icon
    o.append(f'<g transform="translate(500 1150)"><rect x="-80" y="-100" width="160" height="200" rx="10" fill="#ffd23c" stroke="{OL}" stroke-width="6"/>'
             f'<g transform="rotate(-20)"><rect x="-50" y="-8" width="100" height="16" rx="6" fill="#4a4f5a" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="-70" y="-36" width="24" height="72" rx="8" fill="#e8434a" stroke="{OL}" stroke-width="4"/><rect x="46" y="-36" width="24" height="72" rx="8" fill="#e8434a" stroke="{OL}" stroke-width="4"/></g>'
             f'<path d="M-50 62 h100 M-36 80 h72" stroke="{OL}" stroke-width="8" stroke-linecap="round" opacity="0.5"/></g>')
    # poster: heart icon (left)
    o.append(f'<g transform="translate(-180 1170)"><rect x="-70" y="-90" width="140" height="180" rx="10" fill="#6fd0ff" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M0 30 C -60 -10 -50 -60 -18 -56 C -6 -54 0 -44 0 -38 C 0 -44 6 -54 18 -56 C 50 -60 60 -10 0 30Z" fill="#ff5a6e" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-46 0 h22 l10 -20 l12 36 l10 -16 h38" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/></g>')
    # wall clock
    o.append(f'<g transform="translate(1090 1160)"><circle r="62" fill="#fff" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M0 0 L0 -40 M0 0 L28 10" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M0 0 L{38*math.sin(t*6):.1f} {-38*math.cos(t*6):.1f}" stroke="#e8434a" stroke-width="3"/><circle r="6" fill="{OL}"/></g>')
    # floor (rubber mats)
    o.append(f'<rect x="-1200" y="{FLOOR-30}" width="3400" height="34" fill="#eef2f5" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-1200" y="{FLOOR}" width="3400" height="900" fill="#4c5260"/>')
    for r, y in enumerate(range(FLOOR, FLOOR + 900, 120)):
        o.append(f'<path d="M-1200 {y} H2200" stroke="#3c414c" stroke-width="6"/>')
        off = (r * 60) % 240
        for x in range(-1200 + off, 2200, 240):
            o.append(f'<path d="M{x} {y} v120" stroke="#3c414c" stroke-width="6"/>')
            o.append(f'<circle cx="{x+60}" cy="{y+40}" r="4" fill="#5c6370"/><circle cx="{x+150}" cy="{y+80}" r="4" fill="#5c6370"/>')
    o.append(f'<path d="M-1200 {FLOOR} H2200" stroke="{OL}" stroke-width="7"/>')
    # dumbbell rack (far right)
    o.append(f'<g transform="translate(1180 {FLOOR})"><rect x="-120" y="-150" width="240" height="20" rx="6" fill="#8a929e" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-110" y="-130" width="16" height="130" fill="#8a929e" stroke="{OL}" stroke-width="5"/><rect x="94" y="-130" width="16" height="130" fill="#8a929e" stroke="{OL}" stroke-width="5"/>'
             + "".join(f'<g transform="translate({-80+k*55} -168)"><rect x="-22" y="-4" width="44" height="8" fill="#4a4f5a"/><rect x="-26" y="-16" width="12" height="32" rx="4" fill="#3a3f4a" stroke="{OL}" stroke-width="3"/><rect x="14" y="-16" width="12" height="32" rx="4" fill="#3a3f4a" stroke="{OL}" stroke-width="3"/></g>' for k in range(4))
             + '</g>')
    return "".join(o)


def rack(t):
    """wall rack with exercise balls (balls scatter when Nibbo hits)."""
    o = [f'<g><rect x="{RACK_X-150}" y="1330" width="300" height="16" rx="6" fill="#8a929e" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="{RACK_X-150}" y="1450" width="300" height="16" rx="6" fill="#8a929e" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="{RACK_X-160}" y="1250" width="16" height="{FLOOR-1250}" fill="#8a929e" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="{RACK_X+144}" y="1250" width="16" height="{FLOOR-1250}" fill="#8a929e" stroke="{OL}" stroke-width="5"/></g>']
    balls = [(RACK_X - 95, 1284, 46, "#e8434a"), (RACK_X, 1284, 46, "#3ac0a0"), (RACK_X + 95, 1284, 46, "#3a8fe8"),
             (RACK_X - 95, 1404, 46, "#ffb02a"), (RACK_X + 95, 1404, 46, "#e85aa8")]
    for k, (bx, by, br, col) in enumerate(balls):
        if t >= T_RACK:
            q = t - T_RACK
            vx = (-420 + 840 * h01(k, 3)) * (1 if k != 1 else 0.4)
            vy = -700 - 500 * h01(k, 4)
            x = bx + vx * q
            y = by + vy * q + 1600 * q * q
            # bounce on floor
            if y > FLOOR - br:
                tb = None
                # solve first floor hit time
                a, b, c = 1600, vy, by - (FLOOR - br)
                disc = b * b - 4 * a * c
                if disc > 0:
                    tb = (-b + math.sqrt(disc)) / (2 * a)
                if tb is not None:
                    q2 = q - tb
                    v2 = -(vy + 3200 * tb) * 0.6
                    y = FLOOR - br - (v2 * q2 - 1600 * q2 * q2)
                    if y > FLOOR - br:
                        y = FLOOR - br
            rot = q * 400 * (1 if vx > 0 else -1)
        else:
            x, y, rot = bx, by, 0
            if T_RACK - 0.05 < t < T_RACK:
                y += 2
        o.append(fit_ball(x, y, br, col, rot))
    return "".join(o)


def fit_ball(x, y, r, col, rot=0, sx=1.0, sy=1.0):
    dark = mix_hex(col, "#221c2e", 0.3)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sx:.3f} {sy:.3f}) rotate({rot:.1f})">'
            f'<circle r="{r}" fill="{dark}"/><circle cx="{-r*0.1:.1f}" cy="{-r*0.1:.1f}" r="{r*0.9:.1f}" fill="{col}"/>'
            f'<path d="M{-r*0.95:.1f} 0 Q 0 {-r*0.35:.1f} {r*0.95:.1f} 0" fill="none" stroke="{dark}" stroke-width="{max(3, r*0.06):.1f}"/>'
            f'<ellipse cx="{-r*0.4:.1f}" cy="{-r*0.45:.1f}" rx="{r*0.25:.1f}" ry="{r*0.12:.1f}" fill="#fff" opacity="0.55" transform="rotate(-35 {-r*0.4:.1f} {-r*0.45:.1f})"/>'
            f'<circle r="{r}" fill="none" stroke="{OL}" stroke-width="6"/></g>')


def bin_back():
    x, f = BIN
    return f'<ellipse cx="{x}" cy="{f-170}" rx="108" ry="20" fill="#2a5a8a" stroke="{OL}" stroke-width="5"/>'


def bin_front(t):
    x, f = BIN
    o = [f'<path d="M{x-108} {f-170} L{x-90} {f} H{x+90} L{x+108} {f-170}Z" fill="#3a8fe8" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>']
    for k in range(5):
        yy = f - 140 + k * 30
        o.append(f'<path d="M{x-100+k*3} {yy} H{x+100-k*3}" stroke="#2a6ab8" stroke-width="6"/>')
    o.append(f'<rect x="{x-115}" y="{f-182}" width="230" height="24" rx="10" fill="#5aa8f0" stroke="{OL}" stroke-width="6"/>')
    return "".join(o)


def towels_in_bin(t):
    x, f = BIN
    o = []
    for k, (dx, col) in enumerate([(-55, "#ffffff"), (10, "#ff9ab0"), (60, "#ffffff")]):
        o.append(f'<path d="M{x+dx-40} {f-168} q 40 -40 80 0" fill="{col}" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def treadmill(x0, t, who, acc):
    sp = n_speed(t) if who == "n" else g_speed(t)
    hh = heat(t, who)
    off = belt_off(t, who)
    o = []
    cx = x0 + TL + 15            # console centre
    # upright post (behind)
    o.append(f'<path d="M{x0+TL-30} {BT-10} L{cx-10} 1380" stroke="{OL}" stroke-width="30" stroke-linecap="round"/>'
             f'<path d="M{x0+TL-30} {BT-10} L{cx-10} 1380" stroke="#9aa3ae" stroke-width="18" stroke-linecap="round"/>')
    # handlebar (behind runner)
    o.append(f'<path d="M{cx-20} {HB} H{x0+TL-200}" stroke="{OL}" stroke-width="26" stroke-linecap="round"/>'
             f'<path d="M{cx-20} {HB} H{x0+TL-200}" stroke="#c3cad3" stroke-width="14" stroke-linecap="round"/>'
             f'<path d="M{x0+TL-110} {HB} H{x0+TL-200}" stroke="#3a3f4a" stroke-width="16" stroke-linecap="round"/>')
    # deck
    o.append(f'<rect x="{x0-10}" y="{BT-6}" width="{TL+20}" height="{FLOOR-BT-14}" rx="22" fill="#3a3f4a" stroke="{OL}" stroke-width="6"/>')
    bc = mix_hex("#23262e", "#ff5a1a", 0.75 * hh)
    o.append(f'<rect x="{x0}" y="{BT-4}" width="{TL-40}" height="22" rx="10" fill="{bc}"/>')
    # moving belt stripes
    cid = f"belt{who}"
    o.append(f'<clipPath id="{cid}"><rect x="{x0}" y="{BT-4}" width="{TL-40}" height="22" rx="10"/></clipPath><g clip-path="url(#{cid})">')
    gap = 46
    sh = off % gap
    streak = cl((sp - 20) / 60)
    for k in range(-1, int(TL / gap) + 2):
        xx = x0 + TL - k * gap - sh
        L = 10 + 60 * streak
        o.append(f'<rect x="{xx:.1f}" y="{BT}" width="{L:.1f}" height="12" rx="5" fill="{mix_hex("#5a6070", "#ffd27a", hh)}" opacity="{0.9-0.4*streak:.2f}"/>')
    o.append('</g>')
    # rollers
    for rx in (x0 + 12, x0 + TL - 50):
        a = off * 3
        o.append(f'<g transform="translate({rx} {BT+30})"><circle r="16" fill="#8a929e" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M0 0 L{12*math.cos(math.radians(-a)):.1f} {12*math.sin(math.radians(-a)):.1f}" stroke="{OL}" stroke-width="4"/></g>')
    # side rail stripe (accent)
    acc_c = "#9466e0" if who == "g" else "#ffc21a"
    o.append(f'<rect x="{x0+20}" y="{BT+46}" width="{TL-120}" height="12" rx="6" fill="{acc_c}" stroke="{OL}" stroke-width="3"/>')
    # motor hood
    o.append(f'<path d="M{x0+TL-70} {FLOOR-12} V{BT-30} Q {x0+TL-70} {BT-60} {x0+TL-30} {BT-60} H{x0+TL-5} Q {x0+TL+22} {BT-60} {x0+TL+22} {BT-30} V{FLOOR-12}Z" '
             f'fill="#e6eaef" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{x0+TL-60} {BT-20} H{x0+TL+12}" stroke="{acc_c}" stroke-width="10"/>'
             f'<path d="M{x0+TL-55} {BT+20} h50 M{x0+TL-55} {BT+36} h50 M{x0+TL-55} {BT+52} h50" stroke="#aab3be" stroke-width="5" stroke-linecap="round"/>')
    if hh > 0.05:
        o.append(f'<circle cx="{x0+TL-25}" cy="{BT+10}" r="{60+20*math.sin(t*20):.0f}" fill="#ff6a2a" opacity="{0.25*hh:.2f}"/>')
    # feet
    o.append(f'<rect x="{x0}" y="{FLOOR-14}" width="40" height="14" rx="5" fill="#2a2d35"/><rect x="{x0+TL-40}" y="{FLOOR-14}" width="40" height="14" rx="5" fill="#2a2d35"/>')
    # console (tilted toward the runner)
    shake = (3 * hh) * math.sin(t * 80)
    o.append(f'<g transform="translate({cx+shake:.1f} 1350) rotate(-14)">'
             f'<rect x="-78" y="-46" width="156" height="92" rx="18" fill="#e6eaef" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="-62" y="-34" width="96" height="44" rx="8" fill="#1d2a24" stroke="{OL}" stroke-width="4"/>')
    if sp > 0 or t < T_OFF:
        col = "#7dff8a" if sp < 99 else ("#ff6a4a" if int(t * 8) % 2 else "#ffd23a")
        o.append(f'<text x="-14" y="2" font-family="DejaVu Sans Mono" font-weight="bold" font-size="38" text-anchor="middle" fill="{col}">{sp:02d}</text>')
    # + button (green, top right) and MAX button (red bolt, bottom)
    o.append(f'<circle cx="52" cy="-14" r="15" fill="#5fd36a" stroke="{OL}" stroke-width="4"/><path d="M44 -14 h16 M52 -22 v16" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
             f'<circle cx="52" cy="24" r="16" fill="#e8434a" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M55 12 l-10 14 h9 l-4 12 l12 -16 h-9z" fill="#ffd23a" stroke="{OL}" stroke-width="2" stroke-linejoin="round"/>'
             f'<path d="M-62 30 h96" stroke="#c3cad3" stroke-width="6" stroke-linecap="round"/></g>')
    return "".join(o)


def btn_pos(x0, which):
    """world coords of the + / MAX button on console."""
    cx, cy = x0 + TL + 15, 1350
    lx, ly = (52, -14) if which == "+" else (52, 24)
    a = math.radians(-14)
    return cx + lx * math.cos(a) - ly * math.sin(a), cy + lx * math.sin(a) + ly * math.cos(a)


def smoke(x, y, t, amt, seed=0):
    if amt <= 0.02:
        return ""
    o = []
    for k in range(5):
        p = (t * 0.9 + k / 5 + seed * 0.13) % 1
        xx = x - 40 * p + 20 * math.sin(p * 6 + k)
        yy = y - 260 * p
        r = 18 + 50 * p
        o.append(f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{r:.0f}" fill="#8a8f99" stroke="#5a5f6a" stroke-width="3" opacity="{amt*(1-p)*0.8:.2f}"/>')
    return "".join(o)


def sparks(x, y, t, amt):
    if amt <= 0.1:
        return ""
    o = []
    for k in range(6):
        p = (t * 3 + k / 6) % 1
        a = math.radians(200 + 50 * h01(k, int(t * 3)))
        L = 40 + 120 * p
        o.append(f'<path d="M{x+L*math.cos(a):.0f} {y+L*math.sin(a)+60*p*p:.0f} l{-14*math.cos(a):.0f} {-14*math.sin(a):.0f}" stroke="#ffd23a" stroke-width="6" stroke-linecap="round" opacity="{amt*(1-p):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- character extras
def g_extra(x, y, s, rot, sx, sy, kind, t, red=0.0, look=(0, 0)):
    ink = mix_hex(INK, "#3a0505", red)
    base = mix_hex("#9466e0", "#ff6a52", red)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    if kind == "strain":
        o.append(f'<path d="M-78 -36 L -20 -10 M78 -36 L 20 -10" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<path d="M-44 56 h88 v34 h-88z" fill="#fff" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/><path d="M-44 73 h88 M-14 56 v34 M14 56 v34" stroke="{ink}" stroke-width="4"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M-58 18 q20 14 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -18 Q -46 -10 -18 -4" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>')
    elif kind == "flap":   # cheeks flapping in the wind (drawn over strain face)
        w = 10 * math.sin(t * 70)
        o.append(f'<path d="M100 40 q20 {w:.0f} 40 0 M100 70 q22 {-w:.0f} 44 0" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round" opacity="0.8"/>')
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
    if kind == "smug":
        o.append(blush + f'<path d="M-21 -4 h14 M7 -4 h14" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-21 -10 q7 -4 14 0 M7 -10 q7 -4 14 0" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-8 12 q10 6 18 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "frown":
        o.append(eyes + blush + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(f'<path d="M-21 -8 l12 5 l-12 5 M21 -8 l-12 5 l12 5" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<rect x="-14" y="8" width="28" height="12" rx="3" fill="#fff" stroke="{d}" stroke-width="3.5"/><path d="M-14 14 h28" stroke="{d}" stroke-width="2.5"/>' + blush)
    elif kind == "uhoh":
        o.append(eyes + blush + f'<path d="M-24 -18 l12 -5 M24 -18 l-12 -5" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="15" rx="6" ry="8" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "look":
        o.append(eyes + blush + f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def headband(x, y, r, rot, sx, sy, col, stripe, y0, y1, uid):
    return (f'<clipPath id="{uid}"><circle r="{r-2:.1f}"/></clipPath>'
            f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})"><g clip-path="url(#{uid})">'
            f'<path d="M{-r} {y0+8} Q 0 {y0-14} {r} {y0+8} L{r} {y1+8} Q 0 {y1-14} {-r} {y1+8}Z" fill="{col}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{-r} {(y0+y1)/2+8:.0f} Q 0 {(y0+y1)/2-14:.0f} {r} {(y0+y1)/2+8:.0f}" fill="none" stroke="{stripe}" stroke-width="{(y1-y0)*0.22:.1f}"/></g>'
            f'<circle r="{r}" fill="none" stroke="{OL}" stroke-width="{6 if r > 115 else 5}"/></g>')


def sweat(x, y, s, t, amt, wind=0.0):
    if amt <= 0.02:
        return ""
    o = []
    n = int(2 + 4 * amt)
    for k in range(n):
        ph = (t * (1.3 + 0.2 * k + 2 * wind) + k * 0.37) % 1
        side = -1 if k % 2 == 0 else 1
        a = math.radians(-90 + side * (35 + 12 * k))
        r0 = 130 * s
        dist = r0 + 90 * ph * amt
        px = x + dist * math.cos(a) - wind * 260 * ph
        py = y + dist * math.sin(a) + 120 * ph * ph * (1 - wind)
        o.append(f'<path d="M{px:.0f} {py-16:.0f} q12 18 0 26 q-12 -8 0 -26z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{(1-ph)*min(1,amt*1.5):.2f}"/>')
    return "".join(o)


def wind_lines(x, y, t, amt, w=300):
    if amt <= 0.02:
        return ""
    o = []
    for k in range(5):
        p = (t * 3.2 + k * 0.23) % 1
        yy = y - 120 + k * 55
        xx = x + w * 0.5 - p * w * 1.6
        o.append(f'<path d="M{xx:.0f} {yy:.0f} h{-90-40*(k%2)}" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{amt*0.8*math.sin(p*math.pi):.2f}"/>')
    return "".join(o)


def run_bounce(t, sp, ph=0.0):
    """y offset + squash for jogging bounce at speed sp (<50)."""
    if sp <= 0:
        return 0.0, 1.0, 1.0, 0.0
    f = 1.8 + 0.18 * sp
    A = max(6, 26 - 0.75 * sp)
    p = (t * f + ph) % 1
    y = -A * math.sin(math.pi * p)
    c = max(0.0, 1 - min(p, 1 - p) / 0.12)   # contact squash
    sq = 0.07 * c
    return y, 1 + sq, 1 - sq, p


# ---------------------------------------------------------------- states
def flag_pose(t, home, r, t0, ph=0.0):
    """character blown back flat like a flag, holding the bar."""
    q = eout(seg(t, t0, t0 + 0.3))
    x = home - 120 * q
    y = lerp(BT - r, HB + 10, q) + 10 * math.sin(t * 31 + ph) * q
    sx = 1 + 0.32 * q + 0.05 * math.sin(t * 47 + ph)
    sy = 1 - 0.26 * q - 0.04 * math.sin(t * 47 + ph)
    rot = -4 * q + 4 * math.sin(t * 23 + ph) * q
    return x, y, sx, sy, rot


def drag_pose(t, home, r, t0):
    q = eout(seg(t, t0, t0 + 0.35))
    j = 3 * math.sin(t * 60)
    return home - 60 * q, BT - r + j * q - 6 * q, 1 + 0.08 * q, 1 - 0.06 * q, -12 * q + j * 0.5 * q


def grumpo_state(t):
    g = dict(x=GHOME, y=GY, sx=1.0, sy=1.0, rot=0.0, ex="grumpy", kind=None, kind2=None, red=0.0, look=(1, -0.2),
             rh=None, lh=None, crossed=False, sweat=0.5, wind=0.0, band=True, on="belt")
    sp = g_speed(t)
    if t < T_LETGO:
        if sp < 50:
            yb, sx, sy, _ = run_bounce(t, sp, 0.3)
            g["y"] = GY + yb
            g["sx"], g["sy"] = sx, sy
        elif t < T_GMAX:
            g["x"], g["y"], g["sx"], g["sy"], g["rot"] = drag_pose(t, GHOME, GR, T_MASH1)
        else:
            g["x"], g["y"], g["sx"], g["sy"], g["rot"] = flag_pose(t, GHOME, GR, T_GMAX, 1.3)
    # expressions / hands
    grip = (GX0 + TL - 130, HB)
    grip2 = (GX0 + TL - 175, HB + 4)
    if t < T_GSEE:
        g["look"] = (1, -0.2)
    elif t < T_GJ[0] - 0.25:
        g["ex"] = "shock" if t < T_GSEE + 0.25 else "angry"
        g["look"] = (-1, 0)
        g["red"] = 0.15 * seg(t, T_GSEE + 0.2, T_GSEE + 0.4)
    elif t < T_GJ[1] + 0.2:
        g["ex"], g["red"], g["look"] = "angry", 0.2, (1, -0.5)
        bp = btn_pos(GX0, "+")
        k = max(math.exp(-((t - x) / 0.07) ** 2) for x in T_GJ)
        reach = eout(seg(t, T_GJ[0] - 0.25, T_GJ[0] - 0.08)) * (1 - seg(t, T_GJ[1] + 0.08, T_GJ[1] + 0.2))
        g["rh"] = (lerp(g["x"] + 120, bp[0] - 18 + 14 * k, reach), lerp(g["y"] + 40, bp[1] + 4, reach))
    elif t < T_NC[-1] + 0.25:
        g["ex"], g["look"] = "smug", (-1, 0)
        g["crossed"] = True
    elif t < T_MASH0 - 0.1:
        g["ex"] = "shock" if t < T_GSHOCK + 0.2 else "angry"
        g["look"] = (-1, 0)
        g["red"] = 0.3 * seg(t, T_GSHOCK + 0.1, T_GSHOCK + 0.35)
    elif t < T_MASH1 + 0.05:
        g["ex"], g["red"], g["look"] = "angry", 0.35, (1, -0.5)
        bp = btn_pos(GX0, "+")
        m = abs(math.sin((t - T_MASH0) * math.pi * 17))
        g["rh"] = (bp[0] - 22 + 14 * m, bp[1] + 6 + 4 * m)
        g["rot"] += 3 * math.sin(t * 60)
    elif t < T_GMAX - 0.35:
        g["ex"], g["kind"] = "none", "strain"
        g["rh"], g["lh"] = grip, grip2
        g["sweat"], g["wind"] = 0.8, 0.5
        if t > T_NSEE50 + 0.6:
            g["ex"], g["kind"], g["look"] = "smug", None, (-1, 0.2)
        if t > T_GSEE99:
            g["ex"], g["kind"], g["look"] = "shock", None, (-1, 0)
    elif t < T_GMAX + 0.1:
        g["ex"], g["red"], g["look"] = "angry", 0.3, (1, -0.4)
        g["lh"] = grip2
        bp = btn_pos(GX0, "max")
        reach = eout(seg(t, T_GMAX - 0.35, T_GMAX - 0.05))
        g["rh"] = (lerp(grip[0], bp[0] - 14, reach), lerp(grip[1], bp[1] + 4, reach))
    elif t < T_LETGO:
        g["ex"], g["kind"], g["kind2"] = "none", "strain", "flap"
        g["rh"], g["lh"] = (grip[0] + 30, HB), (grip[0] - 10, HB + 4)
        g["sweat"], g["wind"] = 0.9, 1.0
        if T_SLIP2 - 0.2 < t < T_SLIP2 + 0.9:
            g["ex"], g["kind"], g["look"] = "shock", "flap", (-1, 0.2)
        if t >= T_GSMUG:
            g["ex"], g["kind"], g["look"] = "smug", "flap", (0, 0.2)
            g["red"] = 0.0
            if t >= T_LETGO - 0.15:
                g["rh"] = None
    else:
        # flight: backflip over nibbo's treadmill to the fitness ball
        a = (g["x"], g["y"])
        start = (GHOME - 120, HB + 10)
        land = (BALL[0], BALL[1] - BALL[2] - GR + 22)
        q = seg(t, T_LETGO, T_GLAND)
        g["on"] = "air"
        if t < T_GLAND:
            p = eio(q) * 0.3 + q * 0.7
            g["x"], g["y"] = arc(p, start, land, 260)
            g["rot"] = -360 * eio(q)
            g["sx"] = g["sy"] = 1.0
            g["ex"] = "smug" if q < 0.15 or q > 0.8 else "shock"
            g["look"] = (0, 0)
            g["sweat"] = 0
        else:
            g["on"] = "ball"
            g["x"], g["y"] = land
            k = t - T_GLAND
            b = abs(math.sin(k * math.pi / 0.28)) * 40 * math.exp(-k * 5) if k < 0.6 else 0
            g["y"] -= b
            sx, sy = squash(t, T_GLAND, 0.25, 0.2)
            g["sx"], g["sy"] = sx, sy
            g["ex"], g["look"], g["sweat"] = "smug", (-0.6, 0.1), 0
            if t >= T_CROSS - 0.1:
                g["crossed"] = True
            if t >= T_WINK and t < T_WINK + 0.5:
                g["kind"] = "wink"
            if t >= T_WINK - 0.6:
                g["look"] = (0, 0)
    return g


def nibbo_state(t):
    n = dict(x=NHOME, y=NY, sx=1.0, sy=1.0, rot=0.0, ex="happy", face=None, look=(1, 0), rh=None, lh=None,
             sweat=0.0, wind=0.0, band=True, vis=1.0, towel=0.0)
    sp = n_speed(t)
    grip = (NX0 + TL - 130, HB)
    grip2 = (NX0 + TL - 165, HB + 4)
    if t < T_LAND:
        q = seg(t, 0, T_LAND)
        n["x"], n["y"] = arc(eout(q), (-120, 1180), (NHOME, NY), 180)
        n["rot"] = 360 * eout(q)
        n["ex"] = "joy"
        return n
    if t < T_NMAX:
        yb, sx, sy, _ = run_bounce(t, sp, 0.0)
        n["y"] = NY + yb
        n["sx"], n["sy"] = sx, sy
        s2x, s2y = squash(t, T_LAND, 0.3, 0.3)
        n["sx"] *= s2x
        n["sy"] *= s2y
    if t < T_NB[1] + 0.12:
        bp = btn_pos(NX0, "+")
        k = max(math.exp(-((t - x) / 0.06) ** 2) for x in T_NB)
        reach = eout(seg(t, 0.55, 0.7))
        n["rh"] = (lerp(n["x"] + 90, bp[0] - 14 + 10 * k, reach), lerp(n["y"] + 20, bp[1] + 4, reach))
        n["look"] = (1, -0.6)
    elif t < T_GSEE + 0.2:
        n["ex"], n["face"] = "none", "smug"
    elif t < T_NWOW:
        n["look"] = (1, 0)
    elif t < 2.55:
        n["ex"], n["look"] = "wow", (1, 0)
    elif t < T_NC[-1] + 0.12:
        n["ex"], n["face"] = "none", "smug"
        bp = btn_pos(NX0, "+")
        k = max(math.exp(-((t - x) / 0.035) ** 2) for x in T_NC)
        reach = eout(seg(t, 2.55, 2.7))
        n["rh"] = (lerp(n["x"] + 90, bp[0] - 14 + 8 * k, reach), lerp(n["y"] + 20, bp[1] + 4, reach))
    elif t < T_NSEE50:
        n["ex"] = "happy"
        n["look"] = (0, 0)
        n["sweat"] = 0.3
    elif t < T_NREACH0:
        n["ex"], n["face"] = ("wow", None) if t < T_NSEE50 + 0.25 else ("none", "frown")
        n["look"] = (1, 0)
        n["sweat"] = 0.4
    elif t < T_NMAX + 0.08:
        n["ex"], n["face"] = "none", "frown"
        bp = btn_pos(NX0, "max")
        reach = eout(seg(t, T_NREACH0, T_NMAX - 0.04))
        n["rh"] = (lerp(n["x"] + 90, bp[0] - 12, reach), lerp(n["y"] + 20, bp[1] + 4, reach))
    elif t < T_SLIP2:
        n["x"], n["y"], n["sx"], n["sy"], n["rot"] = flag_pose(t, NHOME, NR, T_NMAX, 0.0)
        n["ex"], n["face"] = "none", "strain" if t < T_NMAX + 1.0 or t > T_SLIP1 + 0.25 else "uhoh"
        n["wind"], n["sweat"] = 1.0, 0.6
        n["rh"] = (grip[0] + 30, HB)
        if t < T_SLIP1:
            n["lh"] = (grip[0] - 8, HB + 4)
        else:
            # one hand off, whipping
            n["face"] = "uhoh"
            n["look"] = (0.5, 0.2)
            q = seg(t, T_SLIP1, T_SLIP1 + 0.2)
            n["y"] += 14 * math.sin(t * 25)
            n["rot"] += 8 * math.sin(t * 19)
            lhx = n["x"] - 60 + 20 * math.sin(t * 30)
            n["lh"] = (lerp(grip[0] - 8, lhx, q), lerp(HB + 4, n["y"] - 40 + 30 * math.sin(t * 22), q))
            if t > T_SLIP2 - 0.25:
                # fingers sliding off the bar
                n["rh"] = (grip[0] + 30 - 140 * seg(t, T_SLIP2 - 0.25, T_SLIP2), HB)
    elif t < T_RACK:
        q = seg(t, T_SLIP2, T_RACK)
        x0, y0 = NHOME - 120, HB + 10
        n["x"], n["y"] = arc(q, (x0, y0), (RACK_X + 20, 1360), 60)
        n["rot"] = -540 * q
        n["sx"], n["sy"] = 1.25, 0.82
        n["ex"] = "uhoh"
        n["look"] = (0, 0)
    elif t < T_TOP:
        q = seg(t, T_RACK, T_TOP)
        n["x"], n["y"] = lerp(RACK_X + 20, BIN[0], q), lerp(1360, 1250, eout(q))
        n["rot"] = -540 - 300 * q
        sx, sy = squash(t, T_RACK, 0.2, 0.35)
        n["sx"], n["sy"] = sy, sx
        n["ex"] = "dizzy"
    elif t < T_NPOP:
        q = seg(t, T_TOP, T_BIN)
        n["x"], n["y"] = BIN[0], lerp(1250, BIN[1] - 40, ein(q))
        n["rot"] = -840 - 200 * q
        n["ex"] = "dizzy"
        if t > T_BIN:
            n["vis"] = 0.0
    else:
        q = eout(seg(t, T_NPOP, T_NPOP + 0.3))
        n["x"] = BIN[0]
        n["y"] = lerp(BIN[1] - 40, BIN[1] - 230, q)
        n["rot"] = 6 * math.sin((t - T_NPOP) * 7)
        n["ex"] = "dizzy"
        n["towel"] = 1.0
    return n


# ---------------------------------------------------------------- drawing
def draw_grumpo(ctx, g, t):
    o = []
    gx, gy = g["x"], g["y"]
    if g["on"] == "belt":
        o.append(shadow(gx, BT + 4, 110 * (1 - (GY - gy) / 500)))
    o.append(grumpo(ctx, gx, gy, GS, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    for kind in (g["kind"], g["kind2"]):
        if kind:
            o.append(g_extra(gx, gy, GS, g["rot"], g["sx"], g["sy"], kind, t, g["red"], g["look"]))
    if g["band"]:
        o.append(headband(gx, gy, GR, g["rot"], g["sx"], g["sy"], "#e8434a", "#ffffff", -112, -82, ctx.uid("hb")))
    ink = mix_hex(INK, "#3a0505", g["red"])
    gfill = mix_hex(GFILL, "#ff6a52", g["red"])
    if g["crossed"]:
        o.append(f'<g transform="translate({gx:.1f} {gy:.1f}) rotate({g["rot"]:.1f}) scale({g["sx"]*GS:.3f} {g["sy"]*GS:.3f})">'
                 f'<path d="M-104 50 Q -30 108 50 72" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M104 50 Q 30 108 -50 72" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<circle cx="50" cy="72" r="16" fill="{gfill}" stroke="{OL}" stroke-width="5"/><circle cx="-50" cy="72" r="16" fill="{gfill}" stroke="{OL}" stroke-width="5"/></g>')
    shR = (gx + 98 * GS * g["sx"], gy + 20 * GS * g["sy"])
    shL = (gx + 60 * GS * g["sx"], gy + 50 * GS * g["sy"])
    if g["lh"] is not None:
        hx, hy = g["lh"]
        o.append(arm(shL[0], shL[1], hx, hy, ink, 13, 8) + hand(hx, hy, gfill, OL, 16))
    if g["rh"] is not None:
        hx, hy = g["rh"]
        o.append(arm(shR[0], shR[1], hx, hy, ink, 13, 8) + hand(hx, hy, gfill, OL, 16))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if n["vis"] <= 0:
        return ""
    o = []
    nx, ny = n["x"], n["y"]
    if abs(nx - NHOME) < 200 and ny > NY - 200 and t > T_LAND - 0.2:
        o.append(shadow(nx, BT + 4, 95 * (1 - (NY - ny) / 400)))
    o.append(nibbo(ctx, nx, ny, NR, n["ex"], rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(nx, ny, NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"]))
    elif n["ex"] in ("happy", "wow") and n["look"] != (1, 0):
        pass
    if n["band"] and not n["towel"]:
        o.append(headband(nx, ny, NR, n["rot"], n["sx"], n["sy"], "#3a9cf0", "#ffffff", -96, -72, ctx.uid("nb")))
    if n["towel"]:
        o.append(f'<g transform="translate({nx:.1f} {ny:.1f}) rotate({n["rot"]:.1f})">'
                 f'<path d="M-122 -10 Q -130 -120 0 -126 Q 130 -120 122 -10 L 130 70 Q 110 80 96 60 L 90 -30 Q 0 -56 -90 -30 L -96 60 Q -110 80 -130 70Z" fill="#ffffff" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M-112 30 L-104 -40 M112 30 L104 -40" stroke="#ff9ab0" stroke-width="10"/></g>')
        # dizzy stars orbiting
        for k in range(3):
            a = t * 5 + k * 2.09
            o.append(star_small(nx + 120 * math.cos(a), ny - 140 + 26 * math.sin(a)))
    for key in ("lh", "rh"):
        if n[key] is not None:
            hx, hy = n[key]
            sh = (nx + 70 * n["sx"], ny + 10)
            o.append(arm(sh[0], sh[1], hx, hy, NS, 10, 6) + hand(hx, hy, NB, NS, 13))
    return "".join(o)


def star_small(x, y):
    pts = []
    for k in range(10):
        a = math.radians(k * 36 - 90)
        rr = 20 if k % 2 == 0 else 8
        pts.append(f"{x+rr*math.cos(a):.1f},{y+rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="#fff36a" stroke="#d89a10" stroke-width="3" stroke-linejoin="round"/>'


# ---------------------------------------------------------------- camera
CK = [(0.0, (470, 1355, 1.46)), (0.5, (430, 1355, 1.52)), (1.05, (430, 1355, 1.60)), (1.45, (560, 1345, 1.48)),
      (1.95, (680, 1345, 1.65)), (2.25, (690, 1345, 1.65)), (2.6, (450, 1355, 1.60)), (3.1, (430, 1355, 1.65)),
      (3.45, (640, 1345, 1.55)), (3.8, (690, 1345, 1.68)), (4.4, (560, 1335, 1.46)), (4.9, (480, 1340, 1.55)),
      (5.45, (430, 1335, 1.65)), (5.75, (640, 1335, 1.60)), (6.2, (640, 1335, 1.65)), (6.6, (470, 1325, 1.42)),
      (7.9, (460, 1325, 1.46)), (8.2, (360, 1335, 1.68)), (8.75, (330, 1335, 1.65)), (9.1, (-150, 1300, 1.55)),
      (9.95, (-200, 1375, 1.55)), (10.35, (540, 1335, 1.60)), (10.85, (560, 1335, 1.65)), (11.4, (300, 1230, 1.32)),
      (11.95, (40, 1355, 1.55)), (12.5, (20, 1365, 1.65)), (13.0, (-110, 1365, 1.52)), (14.2, (-100, 1365, 1.58)),
      (DUR, (-95, 1365, 1.62))]
SHAKES = [(T_LAND, 5, 0.2), (T_MASH0, 4, 0.6), (T_NMAX, 9, 0.35), (T_GMAX, 9, 0.35), (T_GMAX + 0.4, 3, 2.3),
          (T_RACK, 10, 0.35), (T_BIN, 7, 0.3), (T_GLAND, 9, 0.3), (T_OFF, 4, 0.3)]


def camera(t):
    k0 = CK[0]
    cx, cy, z = CK[-1][1]
    for k1 in CK[1:]:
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


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g = grumpo_state(t)
    n = nibbo_state(t)
    L = [gym(t), rack(t) if t < T_RACK else "", bin_back(), towels_in_bin(t)]
    # nibbo inside the bin (pop up) drawn before bin front
    in_bin = n["vis"] > 0 and (t >= T_NPOP or (T_TOP < t <= T_BIN))
    if in_bin:
        L.append(draw_nibbo(ctx, n, t))
    L.append(bin_front(t))
    # fitness ball
    bsx, bsy = 1.0, 1.0
    if t >= T_GLAND:
        bsx, bsy = squash(t, T_GLAND, 0.3, 0.18)
    L.append(shadow(BALL[0], FLOOR + 4, 100))
    L.append(fit_ball(BALL[0], BALL[1] + BALL[2] * (1 - bsy), BALL[2], "#ff8a3a", 0, bsx, bsy))
    L.append(treadmill(NX0, t, "n", "#ffc21a"))
    L.append(treadmill(GX0, t, "g", "#9466e0"))
    if t >= T_RACK:
        L.append(rack(t))
    if not in_bin:
        L.append(draw_nibbo(ctx, n, t))
    L.append(sweat(n["x"], n["y"], 0.85, t, n["sweat"], n["wind"]))
    L.append(draw_grumpo(ctx, g, t))
    L.append(sweat(g["x"], g["y"], GS, t, g["sweat"], g["wind"]))

    # ---- effects
    for who, x0 in (("n", NX0), ("g", GX0)):
        hh = heat(t, who)
        L.append(smoke(x0 + TL - 20, BT - 70, t, hh, 1 if who == "g" else 0))
        L.append(sparks(x0 + 10, BT + 6, t, hh))
    L.append(wind_lines(n["x"], n["y"], t, n["wind"] if t < T_SLIP2 else 0, 260))
    L.append(wind_lines(g["x"], g["y"], t, g["wind"] if t < T_LETGO else 0, 300))
    # speed lines while jogging fast
    if T_NC[-1] < t < T_NMAX:
        L.append(speed_lines(n["x"] - 140, n["y"] + 40, 0, 0.7))
    if g_speed(t) >= 12 and t < T_MASH1:
        L.append(speed_lines(g["x"] - 150, g["y"] + 50, 0, 0.5))
    # button impacts
    for x in T_NB + T_NC:
        bp = btn_pos(NX0, "+")
        L.append(impact(bp[0], bp[1], seg(t, x, x + 0.15), "#c8ffd0"))
    for x in T_GJ:
        bp = btn_pos(GX0, "+")
        L.append(impact(bp[0], bp[1], seg(t, x, x + 0.18), "#c8ffd0"))
    if T_MASH0 <= t < T_MASH1:
        bp = btn_pos(GX0, "+")
        L.append(impact(bp[0], bp[1], ((t - T_MASH0) * 8.5) % 1, "#c8ffd0"))
    for tt, who in ((T_NMAX, NX0), (T_GMAX, GX0)):
        bp = btn_pos(who, "max")
        L.append(impact(bp[0], bp[1], seg(t, tt, tt + 0.3), "#ffd0a0"))
    # symbols
    L.append(symbol(GHOME + 20, GY - 190, "!", seg(t, T_GSEE, T_GSEE + 0.5)))
    L.append(symbol(NHOME, NY - 170, "?", seg(t, T_NWOW, T_NWOW + 0.4), "#3a7ad6"))
    L.append(symbol(GHOME + 20, GY - 190, "!", seg(t, T_GSHOCK, T_GSHOCK + 0.45)))
    L.append(symbol(NHOME, NY - 170, "!", seg(t, T_NSEE50, T_NSEE50 + 0.45), "#3a7ad6"))
    L.append(symbol(GHOME - 110, HB - 170, "!", seg(t, T_GSEE99, T_GSEE99 + 0.4)))
    # slipping hand pop
    L.append(impact(NX0 + TL - 140, HB, seg(t, T_SLIP2, T_SLIP2 + 0.2), "#ffffff"))
    if T_SLIP2 < t < T_RACK:
        L.append(speed_lines(n["x"] + 140, n["y"], 180, 1.0))
    L.append(impact(RACK_X + 20, 1360, seg(t, T_RACK, T_RACK + 0.3), "#fff6a8"))
    # towels poof out of the bin
    if T_BIN <= t < T_BIN + 0.8:
        q = seg(t, T_BIN, T_BIN + 0.8)
        for k in range(4):
            a = math.radians(-150 + k * 40)
            v = 260 + 80 * h01(k, 2)
            x = BIN[0] + v * q * math.cos(a)
            y = BIN[1] - 180 + v * q * math.sin(a) + 700 * q * q
            col = "#ff9ab0" if k % 2 else "#ffffff"
            L.append(f'<g transform="translate({x:.0f} {y:.0f}) rotate({q*400*(k-1.5):.0f})" opacity="{1-q*q:.2f}"><path d="M-36 -18 h72 q-6 18 0 36 h-72 q6 -18 0 -36z" fill="{col}" stroke="{OL}" stroke-width="4"/></g>')
    if T_GLAND - 0.5 < t < T_GLAND:
        L.append(speed_lines(g["x"] + 140, g["y"] - 40, 200, 0.9))
    L.append(impact(BALL[0], BALL[1] - BALL[2] - 10, seg(t, T_GLAND, T_GLAND + 0.25), "#ffffff"))
    # power off puffs
    if T_OFF <= t < T_OFF + 1.0:
        q = seg(t, T_OFF, T_OFF + 1.0)
        for x0 in (NX0, GX0):
            L.append(f'<circle cx="{x0+TL-30}" cy="{BT-80-120*q:.0f}" r="{40+80*q:.0f}" fill="#6a6f79" stroke="#4a4f5a" stroke-width="4" opacity="{0.85*(1-q):.2f}"/>')
    L.append(star_twinkle(BALL[0] + 150, BALL[1] - 330, seg(t, T_WINK, T_WINK + 0.6)))

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    defs = (DEFS2 + "".join(ctx.defs)
            + '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#1a0f20" stop-opacity="0"/><stop offset="1" stop-color="#1a0f20" stop-opacity="0.35"/></radialGradient>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{defs}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    v, b = counter_val(t)
    step = sum(1 for s in STEPS if v >= s)
    return overlay(svg, hook_title(t + 0.12, "Treadmill race to", "SPEED 99!"),
                   counter(t, v, "SPEED", step, 6, bump_t=b if b > 0 else None))


# ---------------------------------------------------------------- sound
def build_sfx():
    # treadmill motor beds (repitched by speed)
    tt = 0.0
    while tt < T_OFF:
        for who in ("n", "g"):
            sp = n_speed(tt + 0.1) if who == "n" else g_speed(tt + 0.1)
            if sp > 0:
                sfx(tt, "treadmill", 0.45 + 0.004 * sp, 0.8 + 0.012 * sp)
        tt += 0.5
    # footfalls while jogging
    for who, ph, rng_end in (("g", 0.3, T_MASH1), ("n", 0.0, T_NMAX)):
        tt = 0.0 if who == "g" else T_LAND + 0.1
        while tt < rng_end:
            sp = g_speed(tt) if who == "g" else n_speed(tt)
            if sp > 0:
                f = 1.8 + 0.18 * sp
                k = math.floor(tt * f + ph) + 1
                nt = (k - ph) / f
                if nt < rng_end:
                    sfx(nt, "footfall", 0.5 if who == "g" else 0.35, 0.8 if who == "g" else 1.3)
                tt = nt + 0.001
            else:
                tt += 0.05
    # nibbo arrives
    sfx(0.0, "whoosh", 0.6, 1.1)
    sfx(T_LAND, "boing", 0.8, 1.2)
    sfx(T_LAND + 0.02, "thud", 0.4, 1.3)
    for x in T_NB:
        sfx(x, "beep", 0.9, 1.2)
    sfx(T_NB[1] + 0.05, "spin_up", 0.3, 1.4)
    sfx(T_NSMUG + 0.05, "laugh", 0.3, 1.6)
    sfx(T_GSEE, "gasp", 0.6, 0.9)
    sfx(T_GSEE + 0.25, "grumble", 0.6, 0.9)
    for x in T_GJ:
        sfx(x, "beep", 1.0, 0.9)
        sfx(x, "tap", 0.6, 0.9)
    sfx(T_GJ[1] + 0.05, "spin_up", 0.4, 1.0)
    sfx(T_GJ[1] + 0.35, "cool", 0.4, 0.9)
    sfx(T_NWOW, "pop", 0.5, 1.3)
    for x in T_NC:
        sfx(x, "beep", 0.7, 1.3)
    sfx(T_NC[-1] + 0.05, "spin_up", 0.45, 1.25)
    sfx(T_NC[-1] + 0.2, "zoom", 0.4, 1.4)
    sfx(T_GSHOCK, "gasp", 0.7, 0.85)
    # mash
    tt = T_MASH0
    k = 0
    while tt < T_MASH1:
        sfx(tt, "beep", 0.55, 0.85 + 0.012 * k)
        sfx(tt, "tap", 0.3, 1.1)
        tt += 1 / 17
        k += 1
    sfx(T_MASH1, "spin_up", 0.7, 0.85)
    sfx(T_MASH1 + 0.05, "whoosh", 0.6, 0.8)
    sfx(T_MASH1 + 0.3, "strain", 0.6, 0.9)
    sfx(T_NSEE50, "gasp", 0.5, 1.4)
    sfx(T_NREACH0 + 0.05, "stretch", 0.5, 1.4)
    # nibbo MAX
    sfx(T_NMAX, "slap", 0.9, 1.2)
    sfx(T_NMAX, "beep", 0.9, 1.6)
    sfx(T_NMAX + 0.02, "zap", 0.8, 1.0)
    sfx(T_NMAX + 0.05, "spin_up", 1.0, 1.1)
    sfx(T_NMAX + 0.1, "wind", 0.9, 1.1)
    sfx(T_GSEE99, "gasp", 0.7, 0.85)
    # grumpo MAX
    sfx(T_GMAX, "slap", 0.9, 1.0)
    sfx(T_GMAX, "beep", 0.9, 1.4)
    sfx(T_GMAX + 0.02, "zap", 0.8, 0.9)
    sfx(T_GMAX + 0.05, "spin_up", 1.0, 0.85)
    sfx(T_GMAX + 0.1, "wind", 1.0, 0.9)
    sfx(T_GMAX + 0.2, "rumble", 0.7, 1.0)
    for x in (6.9, 7.7, 8.5, 9.3, 10.1):
        sfx(x, "wind", 0.6, 0.95 + 0.05 * math.sin(x))
    for x in (6.5, 7.0, 7.45, 7.9, 8.6, 9.6, 10.4):
        sfx(x, "zap", 0.45, 1.0 + 0.2 * h01(int(x * 10)))
    for x in (6.6, 7.6, 8.6, 9.6):
        sfx(x, "steam", 0.35, 0.9)
    sfx(6.7, "flutter", 0.5, 0.8)
    sfx(7.5, "flutter", 0.5, 0.75)
    # slip
    sfx(T_SLIP1, "squeak", 0.8, 1.2)
    sfx(T_SLIP1 + 0.05, "gasp", 0.6, 1.4)
    sfx(T_SLIP2 - 0.25, "squeak_slide", 0.7, 1.4)
    sfx(T_SLIP2, "pop", 0.9, 1.0)
    sfx(T_SLIP2 + 0.02, "zoom", 0.9, 1.1)
    # rack crash
    sfx(T_RACK, "bonk", 1.0, 1.0)
    for k in range(6):
        sfx(T_RACK + 0.04 + k * 0.11, "boing", 0.6, 0.8 + 0.15 * k)
    sfx(T_RACK + 0.05, "clank", 0.5, 1.2)
    sfx(T_BIN, "thud", 0.9, 0.9)
    sfx(T_BIN + 0.02, "poof", 0.8, 1.0)
    sfx(T_BIN + 0.3, "boing", 0.4, 1.6)
    sfx(T_BIN + 0.5, "boing", 0.3, 1.9)
    # grumpo smug + let go
    sfx(T_GSMUG, "cool", 0.6, 1.0)
    sfx(T_LETGO, "whoosh", 0.9, 0.9)
    sfx(T_LETGO + 0.3, "zip", 0.6, 0.9)
    sfx(T_LETGO + 0.55, "whoosh", 0.6, 1.2)
    sfx(T_GLAND, "boing", 1.0, 0.65)
    sfx(T_GLAND + 0.02, "squish", 0.7, 0.8)
    sfx(T_GLAND + 0.3, "boing", 0.5, 0.8)
    sfx(T_CROSS, "cool", 0.7, 0.9)
    # power off
    sfx(T_OFF, "power_off", 0.8, 0.6)
    sfx(T_OFF + 0.08, "power_off", 0.6, 0.5)
    sfx(T_OFF + 0.1, "steam", 0.6, 0.8)
    # nibbo pops up
    sfx(T_NPOP, "pop", 0.9, 1.1)
    sfx(T_NPOP + 0.2, "tweet", 0.6, 1.0)
    sfx(T_NPOP + 0.7, "tweet", 0.5, 1.15)
    sfx(T_WINK, "ding", 0.8, 1.2)
    sfx(T_WINK + 0.05, "shine", 0.5, 1.3)
