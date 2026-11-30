"""Grumpo & Nibbo — Episode 27: Ticket #7 vs Ticket #8 (fast-food queue, misunderstanding, 60 fps).

A fast-food counter: self-order kiosk on the left (two big buttons: BURGER and LEMON SLUSHIE, ticket printer),
a steel counter with a roll-up kitchen hatch, and a 'now serving' LED display (bell icon + number) above it.
Every printed ticket shows its NUMBER and the ICON of what was ordered — the viewer can read that, Grumpo can't be bothered.
  - Grumpo orders a burger: ticket #8 (burger icon). Nibbo is ahead in line holding #7 (lemon slushie icon). Display: 6.
  - Grumpo openly offers to swap — Nibbo shakes his head and hugs #7.
  - Grumpo flicks a shiny coin past Nibbo: Nibbo jumps for joy, #7 flies out of his hand, Grumpo snatches it mid-air,
    juggles the tickets between his hands and 'kindly' hands #8 back to Nibbo, who is too busy admiring the coin.
  - DING 7: Grumpo cuts ahead, proudly shows #7... the hatch opens: a giant LEMON SLUSHIE. He checks his ticket: lemon icon.
    Angry, he sips anyway: SOUR PUCKER (shrinks, squeezes, shivers, turns greenish).
  - DING 8: Nibbo hops over the frozen Grumpo — out slides a big burger + fries. Nibbo bites happily.
  - Grumpo zooms back to the kiosk and jabs BURGER: big red X (sold out — that was the last one). Only lemon is left.
  - Ending: Nibbo kindly brings him the slushie; Grumpo sighs, sips on reflex -> MEGA pucker. Nibbo giggles, bites, winks.
Structure: I misunderstanding (viewer knows the tickets carry the orders, Grumpo doesn't). Ending: Nibbo wins. No counter.
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 26.8
GS = 0.92
GR = 130 * GS
NR = 112
FLOOR = 1700
GY = FLOOR - GR
NY = FLOOR - NR
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

KX = 170                 # kiosk centre
BTN_B = (170, 1232)      # burger button
BTN_L = (170, 1318)      # lemon button
SLOT = (170, 1410)       # printer slot
GQ = 380                 # grumpo's queue / kiosk spot
NQ = 670                 # nibbo's spot (front of the line)
GC = 830                 # counter spot
CX0, CX1 = 740, 1240     # counter
CT = 1440                # counter top
HX0, HX1 = 860, 1100     # hatch
HTOP = 1220
DISP = (980, 1140)
TRAY_OUT = 1010
TRAY_IN = 900
NB2 = 470                # nibbo after being bumped
NF = 620                 # nibbo's final spot (next to grumpo at the kiosk)
NC = 1070                # nibbo at the counter (after hopping over grumpo)

# ---------------- timeline
T_JAB = 0.12
T_PR0, T_PR1 = 0.22, 0.62
T_RIP = 0.72
T_CMP0, T_CMP1 = 1.15, 2.85
T_GROWL = 2.35
T_IDEA = 3.0
T_TAP = 3.55
T_OFF0, T_OFF1 = 3.8, 5.0
T_SHAKE0, T_SHAKE1 = 5.0, 5.6
T_HUG = 5.6
T_HIDE8 = 6.1
T_COIN = 6.55
T_FLICK = 7.05
T_CLAND = 7.5
T_CSTOP = 8.1
T_NJUMP = 7.12
T_SNATCH = 7.58
T_NRUN0, T_NRUN1 = 7.55, 8.05
T_NPICK = 8.2
T_JUG0, T_JUG1 = 8.45, 8.75
T_NBACK0, T_NBACK1 = 9.05, 9.55
T_GIVE0, T_GIVE = 9.6, 10.0
T_NOD = 10.1
T_D7 = 11.0
T_CUT0, T_CUT1 = 11.2, 11.55
T_BUMP = 11.55
T_NLOOK0, T_NLOOK1 = 11.95, 12.95
T_HATCH0, T_HATCH1 = 12.25, 12.6
T_TR1_0, T_TR1_1 = 12.6, 12.95
T_SEE = 13.05
T_G7_0, T_G7_1 = 13.45, 14.55
T_DROP = 14.6
T_GRAB = 14.85
T_LIFT = 15.05
T_SIP0, T_SIP1 = 15.2, 15.6
T_PUCK0, T_PUCK1 = 15.6, 18.55
T_TR1_BACK0, T_TR1_BACK1 = 15.9, 16.2
T_D8 = 16.45
T_NHOP0, T_NHOP1 = 16.75, 17.25
T_TR2_0, T_TR2_1 = 17.3, 17.65
T_NJOY = 17.75
T_NBUR0, T_NBUR1 = 18.25, 18.65
T_BITE1 = 18.9
T_UNP = 18.55
T_DROOL0 = 18.85
T_CUPDOWN = 19.45
T_RUN0, T_RUN1 = 19.75, 20.1
T_JABS = [20.3, 20.7, 21.05]
T_SLUMP = 21.45
T_NCUP0 = 21.85
T_NCUPGRAB = 22.1
T_NGO0, T_NGO1 = 22.25, 22.7
T_SIGH = 23.0
T_TAKE = 23.3
T_SIP2_0, T_SIP2_1 = 23.55, 23.9
T_MEGA = 23.9
T_LAUGH = 24.25
T_BITE2 = 25.3
T_WINK = 25.95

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


def arc(p, a, b, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - h * 4 * p * (1 - p)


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
    return f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


def hand(x, y, fill, stroke, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="5"/>'


def kf(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


def hop(t, t0, t1, a, b, h=110):
    p = seg(t, t0, t1)
    x, y = arc(eio(p), a, b, h)
    sx, sy = 1, 1
    if p < 0.15:
        q = p / 0.15
        sx, sy = lerp(1.15, 1, q), lerp(0.85, 1, q)
    return x, y, sx, sy


# ---------------------------------------------------------------- icons / props
def burger_icon(s=1.0):
    """~100 wide, centred."""
    return (f'<g transform="scale({s:.3f})">'
            f'<path d="M-48 -6 Q -48 -44 0 -46 Q 48 -44 48 -6Z" fill="#f2a43a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            '<circle cx="-18" cy="-28" r="3.5" fill="#fff4d0"/><circle cx="4" cy="-36" r="3.5" fill="#fff4d0"/><circle cx="22" cy="-24" r="3.5" fill="#fff4d0"/>'
            f'<path d="M-52 -4 q10 10 20 0 q10 10 20 0 q10 10 20 0 q10 10 20 0 q10 10 20 0 v6 h-100z" fill="#6cc04a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="-50" y="4" width="100" height="18" rx="9" fill="#8a4422" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-46 22 h92 l-10 14 l-10 -10 l-10 12 l-10 -10 l-10 12 l-10 -10 l-10 12 l-10 -10 l-10 12z" fill="#ffd23a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-46 28 h92 Q 46 48 0 48 Q -46 48 -46 28Z" fill="#e8963a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/></g>')


def lemon_icon(s=1.0):
    """slushie cup icon, ~100 tall, centred."""
    return (f'<g transform="scale({s:.3f})">'
            f'<path d="M6 -40 L22 -66" stroke="{OL}" stroke-width="13" stroke-linecap="round"/><path d="M6 -40 L22 -66" stroke="#ff5a6e" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M-30 -30 Q 0 -60 30 -30Z" fill="#fff6a0" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-34 -30 h68 l-10 76 h-48z" fill="#ffd62a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-30 -8 h60" stroke="#fff3a0" stroke-width="6" opacity="0.8"/>'
            f'<circle cx="0" cy="14" r="15" fill="#fff8c0" stroke="#d8a400" stroke-width="4"/><path d="M0 0 v28 M-14 14 h28 M-10 4 l20 20 M10 4 l-20 20" stroke="#e8c020" stroke-width="2.5"/>'
            f'<circle cx="30" cy="-30" r="14" fill="#fff26a" stroke="{OL}" stroke-width="5"/><circle cx="30" cy="-30" r="8" fill="#fff9c4"/></g>')


def ticket(x, y, num, s=1.0, rot=0.0, sx=1.0):
    icon = burger_icon(0.36) if num == 8 else lemon_icon(0.42)
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s:.3f})">'
            f'<path d="M-34 -52 H34 V48 l-8.5 7 l-8.5 -7 l-8.5 7 l-8.5 -7 l-8.5 7 l-8.5 -7 l-8.5 7 l-8.5 -7Z" fill="#fffdf4" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-26 -42 h52" stroke="#e8a0a0" stroke-width="4" stroke-dasharray="6 5"/>'
            f'<text x="0" y="0" font-family="Fredoka" font-weight="700" font-size="50" text-anchor="middle" fill="#221c2e">{num}</text>'
            f'<g transform="translate(0 26)">{icon}</g></g>')


def slushie(x, y, s=1.0, level=1.0, rot=0.0):
    """bottom centre at (x,y). ~220 tall at s=1."""
    lv = cl(level)
    top = -150 + 150 * (1 - lv) * 0.85
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M14 -180 L40 -238" stroke="{OL}" stroke-width="16" stroke-linecap="round"/><path d="M14 -180 L40 -238" stroke="#ff5a6e" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M23 -200 l9 -20" stroke="#ffffff" stroke-width="4" opacity="0.8"/>'
            f'<path d="M-58 -150 Q -56 -206 0 -208 Q 56 -206 58 -150Z" fill="#fffbe0" fill-opacity="0.75" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-30 -160 q14 -26 34 -30 q-10 20 6 28" fill="#fff26a" stroke="#e8c020" stroke-width="3"/>'
            f'<path d="M-62 -150 H62 L48 0 H-48Z" fill="#fffbe8" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M{-62+14*(1-lv*0.85):.1f} {top:.1f} H{62-14*(1-lv*0.85):.1f} L48 -4 H-48Z" fill="#ffd62a"/>'
            f'<path d="M-40 -130 L-30 -14" stroke="#ffffff" stroke-width="9" opacity="0.55" stroke-linecap="round"/>'
            f'<circle cx="8" cy="-70" r="30" fill="#fff8c0" stroke="#d8a400" stroke-width="5"/>'
            f'<path d="M8 -98 v56 M-20 -70 h56 M-12 -90 l40 40 M28 -90 l-40 40" stroke="#e8c020" stroke-width="3.5"/>'
            f'<path d="M-62 -150 H62 L48 0 H-48Z" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<g transform="translate(58 -168) rotate(20)"><path d="M-30 0 A30 30 0 0 1 30 0Z" fill="#fff26a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-22 -2 A22 22 0 0 1 22 -2Z" fill="#fff9c4"/><path d="M0 -2 v-18 M0 -2 l-14 -12 M0 -2 l14 -12" stroke="#e8c020" stroke-width="3"/></g></g>')


def burger_prop(x, y, s=1.0, bites=0, rot=0.0):
    """bottom centre at (x,y). ~120 tall at s=1."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    o.append(f'<g transform="translate(0 -52) scale(1.25)">{burger_icon(1.0)}</g>')
    if bites:
        # bite marks cut out of the right side (painted with bg-neutral counter colour is wrong -> use clip-like scallops in OL)
        for k in range(bites):
            cx = 62 - k * 30
            o.append(f'<path d="M{cx} -118 a22 22 0 0 0 0 40 a22 22 0 0 0 0 40 a22 22 0 0 0 0 36 h30 v-116z" fill="#f3dcb0" stroke="none"/>'
                     f'<path d="M{cx} -118 a22 22 0 0 0 0 40 a22 22 0 0 0 0 40 a22 22 0 0 0 0 36" fill="none" stroke="{OL}" stroke-width="6"/>')
    o.append('</g>')
    return "".join(o)


def burger_hand(x, y, s, bites):
    """burger held in a hand; bites = scalloped notches cut from the right side (evenodd clipPath)."""
    body = f'<g transform="scale(1.25)">{burger_icon(1.0)}</g>'
    if not bites:
        return f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">{body}</g>'
    holes = []
    rims = []
    for k in range(bites):
        cx, cy, r = 62 - k * 18, -22 + k * 34, 30
        holes.append(f"M{cx+r} {cy} a{r} {r} 0 1 0 {-2*r} 0 a{r} {r} 0 1 0 {2*r} 0Z")
        rims.append(f'<path d="M{cx-r*0.94:.1f} {cy-r*0.34:.1f} a{r} {r} 0 0 0 {r*0.3:.1f} {r*0.95:.1f}" fill="none" stroke="#fff0c8" stroke-width="5" stroke-linecap="round"/>')
    cid = f"bite{bites}"
    clip = f'<clipPath id="{cid}"><path clip-rule="evenodd" d="M-90 -90 H90 V90 H-90Z {" ".join(holes)}"/></clipPath>'
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})"><defs>{clip}</defs>'
            f'<g clip-path="url(#{cid})">{body}</g>{"".join(rims)}</g>')


def fries(x, y, s=1.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">']
    for k, (dx, h, r) in enumerate([(-26, 86, -10), (-12, 98, -4), (2, 92, 3), (16, 100, 8), (28, 84, 14), (-4, 80, 0)]):
        o.append(f'<rect x="{dx-7}" y="{-h}" width="14" height="{h}" rx="4" fill="#ffd23a" stroke="{OL}" stroke-width="4" transform="rotate({r} {dx} -40)"/>')
    o.append(f'<path d="M-44 -62 H44 L36 0 H-36Z" fill="#e8243a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M-44 -62 Q 0 -38 44 -62" fill="#c01a2e" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="0" cy="-26" r="12" fill="#ffd23a" stroke="{OL}" stroke-width="3"/></g>')
    return "".join(o)


def tray(x, y, content=""):
    return (f'<g transform="translate({x:.1f} {y:.1f})">{content}'
            f'<rect x="-110" y="-10" width="220" height="16" rx="6" fill="#c0703a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-100 -4 h200" stroke="#e0965a" stroke-width="4"/></g>')


def coin(x, y, r=16, spin=0.0):
    sx = max(0.15, abs(math.cos(spin)))
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sx:.2f} 1)"><circle r="{r}" fill="#ffcf2a" stroke="{OL}" stroke-width="4"/>'
            f'<circle r="{r*0.62:.1f}" fill="none" stroke="#e8a400" stroke-width="3"/><path d="M{-r*0.4:.1f} {-r*0.4:.1f} l{r*0.3:.1f} {-r*0.2:.1f}" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>')


# ---------------------------------------------------------------- room
def room():
    o = [f'<rect x="-1200" y="-900" width="4400" height="{FLOOR+900}" fill="#f3dcb0"/>']
    for x in range(-1200, 3200, 140):
        o.append(f'<rect x="{x}" y="-900" width="70" height="{FLOOR+900-260}" fill="#f7e5c2"/>')
    # red tile wainscot
    o.append(f'<rect x="-1200" y="{FLOOR-260}" width="4400" height="260" fill="#d9483b"/>')
    for y in range(FLOOR - 260, FLOOR, 52):
        o.append(f'<path d="M-1200 {y} H3200" stroke="#b8352b" stroke-width="4"/>')
    for k, y in enumerate(range(FLOOR - 260, FLOOR, 52)):
        for x in range(-1200 + (k % 2) * 40, 3200, 80):
            o.append(f'<path d="M{x} {y} v52" stroke="#b8352b" stroke-width="3"/>')
    o.append(f'<rect x="-1200" y="{FLOOR-272}" width="4400" height="16" fill="#ffd23a" stroke="{OL}" stroke-width="4"/>')
    # checker floor
    o.append(f'<rect x="-1200" y="{FLOOR}" width="4400" height="1200" fill="#ece4d6"/>')
    for r, y in enumerate(range(FLOOR, FLOOR + 1200, 70)):
        for x in range(-1200 + (r % 2) * 70, 3200, 140):
            o.append(f'<rect x="{x}" y="{y}" width="70" height="70" fill="#4a4266"/>')
    o.append(f'<path d="M-1200 {FLOOR} H3200" stroke="{OL}" stroke-width="7"/>')
    # menu board (decor, high)
    o.append(f'<rect x="560" y="860" width="700" height="210" rx="16" fill="#2e2a3c" stroke="{OL}" stroke-width="8"/>')
    for k, cx in enumerate((680, 910, 1140)):
        o.append(f'<rect x="{cx-95}" y="880" width="190" height="170" rx="12" fill="#3c3752"/>')
        if k == 0:
            o.append(f'<g transform="translate({cx} 955)">{burger_icon(1.05)}</g>')
        elif k == 1:
            o.append(fries(cx, 1030, 0.85))
        else:
            o.append(f'<g transform="translate({cx} 960)">{lemon_icon(1.0)}</g>')
        for j in range(3):
            o.append(f'<circle cx="{cx-20+j*20}" cy="1040" r="5" fill="#ffd23a"/>')
    # wall poster left (decor)
    o.append(f'<g transform="translate(470 1180) rotate(-3)"><rect x="-70" y="-90" width="140" height="180" rx="8" fill="#ffd23a" stroke="{OL}" stroke-width="6"/>'
             f'<circle cx="0" cy="-10" r="52" fill="#ff8a3a"/><g transform="translate(0 -6)">{burger_icon(0.75)}</g>'
             f'<path d="M-46 60 h92" stroke="{OL}" stroke-width="6" stroke-linecap="round" opacity="0.4"/></g>')
    return "".join(o)


def kiosk(t, sold_out, lemon_blink, printing):
    x = KX
    o = [shadow(x, FLOOR + 4, 110),
         f'<rect x="{x-80}" y="{FLOOR-18}" width="160" height="22" rx="8" fill="#2a3a66" stroke="{OL}" stroke-width="5"/>',
         f'<rect x="{x-58}" y="1150" width="116" height="{FLOOR-1150-14}" rx="20" fill="#3a7ad6" stroke="{OL}" stroke-width="7"/>',
         f'<rect x="{x-46}" y="1440" width="18" height="{FLOOR-1470}" rx="8" fill="#5a98ea"/>',
         f'<rect x="{x-78}" y="1170" width="156" height="200" rx="16" fill="#26304a" stroke="{OL}" stroke-width="7"/>',
         f'<rect x="{x-66}" y="1182" width="132" height="176" rx="10" fill="#e8f4ff"/>']
    # burger button
    bx, by = BTN_B
    press_b = any(0 <= t - j < 0.12 for j in [T_JAB] + T_JABS)
    o.append(f'<rect x="{bx-58}" y="{by-36}" width="116" height="72" rx="12" fill="{"#c8ccd6" if sold_out else ("#ffe08a" if press_b else "#fff3c4")}" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<g transform="translate({bx} {by+2}) scale({0.92 if press_b else 1})" opacity="{0.45 if sold_out else 1}">{burger_icon(0.56)}</g>')
    if sold_out > 0:
        k = eback(cl(sold_out))
        o.append(f'<g transform="translate({bx} {by}) scale({k:.2f})"><path d="M-40 -28 L40 28 M40 -28 L-40 28" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
                 f'<path d="M-40 -28 L40 28 M40 -28 L-40 28" stroke="#e8243a" stroke-width="11" stroke-linecap="round"/></g>')
    lx, ly = BTN_L
    glow = lemon_blink > 0 and math.sin(t * 14) > 0
    o.append(f'<rect x="{lx-58}" y="{ly-36}" width="116" height="72" rx="12" fill="{"#fff27a" if glow else "#fff3c4"}" stroke="{OL}" stroke-width="5"/>')
    if glow:
        o.append(f'<rect x="{lx-66}" y="{ly-44}" width="132" height="88" rx="16" fill="none" stroke="#ffe24a" stroke-width="8" opacity="0.8"/>')
    o.append(f'<g transform="translate({lx} {ly+4})">{lemon_icon(0.56)}</g>')
    # printer slot
    sx, sy = SLOT
    o.append(f'<rect x="{sx-46}" y="{sy-12}" width="92" height="22" rx="8" fill="#26304a" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{sx-36}" y="{sy-3}" width="72" height="6" rx="3" fill="#0e1220"/>')
    if printing > 0:
        # ticket #8 sliding down out of the slot
        h = 110 * printing
        cid = "prclip"
        o.append(f'<defs><clipPath id="{cid}"><rect x="{sx-50}" y="{sy}" width="100" height="140"/></clipPath></defs>'
                 f'<g clip-path="url(#{cid})">{ticket(sx, sy - 55 + h, 8, 0.9)}</g>')
    o.append(f'<circle cx="{x}" cy="1162" r="6" fill="#7ad0ff" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def counter_back(t, hatch_open, disp_num, disp_flash):
    o = []
    # hatch frame + interior
    o.append(f'<rect x="{HX0-18}" y="{HTOP-18}" width="{HX1-HX0+36}" height="{CT-HTOP+18}" rx="10" fill="#9aa6b4" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<rect x="{HX0}" y="{HTOP}" width="{HX1-HX0}" height="{CT-HTOP}" fill="#4a2e26"/>')
    o.append(f'<ellipse cx="{(HX0+HX1)/2}" cy="{HTOP+40}" rx="90" ry="40" fill="#ffcf7a" opacity="0.35"/>')
    o.append(f'<path d="M{HX0+20} {HTOP+60} h60 M{HX0+120} {HTOP+80} h80" stroke="#6a4436" stroke-width="10" stroke-linecap="round"/>')
    # shutter
    sh = (CT - HTOP) * (1 - hatch_open)
    if sh > 2:
        o.append(f'<rect x="{HX0}" y="{HTOP}" width="{HX1-HX0}" height="{sh:.1f}" fill="#cfd6de" stroke="{OL}" stroke-width="5"/>')
        for y in range(HTOP + 18, int(HTOP + sh), 22):
            o.append(f'<path d="M{HX0+6} {y} H{HX1-6}" stroke="#9aa6b4" stroke-width="5"/>')
        o.append(f'<rect x="{(HX0+HX1)/2-24}" y="{HTOP+sh-18:.1f}" width="48" height="12" rx="5" fill="#6a7686" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<rect x="{HX0-26}" y="{HTOP-30}" width="{HX1-HX0+52}" height="24" rx="8" fill="#6a7686" stroke="{OL}" stroke-width="6"/>')
    # now-serving display
    dx, dy = DISP
    o.append(f'<path d="M{dx-60} {dy+44} v26 M{dx+60} {dy+44} v26" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{dx-120}" y="{dy-50}" width="240" height="100" rx="16" fill="#26223a" stroke="{OL}" stroke-width="8"/>')
    if disp_flash > 0:
        o.append(f'<rect x="{dx-132}" y="{dy-62}" width="264" height="124" rx="22" fill="none" stroke="#ff6a5a" stroke-width="10" opacity="{disp_flash:.2f}"/>')
    # bell icon
    o.append(f'<g transform="translate({dx-62} {dy+4})"><path d="M-26 18 Q -26 -22 0 -24 Q 26 -22 26 18Z" fill="#ffd23a" stroke="#ffb020" stroke-width="3"/>'
             f'<rect x="-32" y="16" width="64" height="9" rx="4" fill="#ffd23a"/><circle cy="-28" r="5" fill="#ffd23a"/></g>')
    sc = 1 + 0.25 * disp_flash
    o.append(f'<g transform="translate({dx+42} {dy}) scale({sc:.2f})"><text x="0" y="26" font-family="Fredoka" font-weight="700" font-size="76" text-anchor="middle" fill="#ff4a3a" '
             f'stroke="#ff8a7a" stroke-width="1.5">{disp_num}</text></g>')
    o.append(f'<circle cx="{dx+42}" cy="{dy}" r="56" fill="#ff4a3a" opacity="{0.12+0.25*disp_flash:.2f}"/>')
    return "".join(o)


def counter_front():
    o = [f'<rect x="{CX0}" y="{CT}" width="{CX1-CX0}" height="{FLOOR-CT}" fill="#c8402f" stroke="{OL}" stroke-width="7"/>',
         f'<rect x="{CX0}" y="{CT+70}" width="{CX1-CX0}" height="26" fill="#ffd23a" stroke="{OL}" stroke-width="4"/>',
         f'<rect x="{CX0}" y="{FLOOR-40}" width="{CX1-CX0}" height="40" fill="#8a2a20" stroke="{OL}" stroke-width="5"/>',
         f'<rect x="{CX0-14}" y="{CT-14}" width="{CX1-CX0+28}" height="30" rx="8" fill="#dfe5ec" stroke="{OL}" stroke-width="7"/>',
         f'<path d="M{CX0} {CT-4} H{CX1}" stroke="#ffffff" stroke-width="5" opacity="0.8"/>']
    # napkin dispenser + straws
    o.append(f'<rect x="1150" y="{CT-90}" width="60" height="78" rx="8" fill="#cfd6de" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M1162 {CT-90} q18 -26 36 0" fill="#ffffff" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="770" y="{CT-70}" width="40" height="58" rx="6" fill="#bfe8ff" fill-opacity="0.6" stroke="{OL}" stroke-width="5"/>')
    for k in range(4):
        o.append(f'<path d="M{778+k*8} {CT-70} l{(k-1.5)*4} -40" stroke="{["#ff5a6e", "#3ac0ff", "#7be08a", "#ffd23a"][k]}" stroke-width="5" stroke-linecap="round"/>')
    return "".join(o)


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
    elif kind == "innocent":   # closed eyes, angelic little smile, raised brows
        o.append(cover + f'<path d="M-58 22 q20 -16 40 0 M18 22 q20 -16 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-70 -44 Q -44 -58 -18 -46 M18 -46 Q 44 -58 70 -44" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-16 70 q16 12 32 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "pucker":
        k = 1.0
        o.append(f'<circle r="128" fill="#c8e04a" opacity="0"/>')
        o.append(cover + f'<path d="M-60 6 L-24 18 L-60 30 M60 6 L24 18 L60 30" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-62 -36 L-22 -16 M62 -36 L22 -16" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<circle cx="0" cy="72" r="{13*k:.0f}" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-16 56 l-8 -8 M16 56 l8 -8 M-18 88 l-8 8 M18 88 l8 8 M0 52 v-10 M0 92 v10" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-74 46 q-8 26 4 46 M74 46 q8 26 -4 46" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round" opacity="0.7"/>')
    elif kind == "soft":
        o.append(f'<path d="M-72 -26 Q -46 -34 -16 -48 M16 -48 Q 46 -34 72 -26" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-22 78 q22 -10 44 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "drool":
        o.append(f'<path d="M-72 -40 Q -40 -64 -8 -44 M8 -44 Q 40 -64 72 -40" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-30 64 Q 0 96 30 64Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M20 74 q4 {20+14*abs(math.sin(t*3)):.0f} 0 {34+20*abs(math.sin(t*3)):.0f}" stroke="#bfefff" stroke-width="9" stroke-linecap="round" fill="none"/>')
    elif kind == "chew":
        o.append(f'<path d="M-72 -30 Q -44 -22 -16 -10 M72 -30 Q 44 -22 16 -10" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 72 q30 {-10+8*math.sin(t*20):.0f} 60 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def nib_face(x, y, r, rot, sx, sy, kind, look=(0, 0), t=0.0):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    if kind == "frown":
        o.append(eyes + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "pout":   # stubborn: closed eyes, tight mouth
        o.append(f'<path d="M-21 -4 h13 M8 -4 h13" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-24 -18 l12 5 M24 -18 l-12 5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-7 14 h14" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "huh":
        o.append(eyes + f'<path d="M-22 -18 q7 -5 14 -2 M8 -24 q7 -4 14 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<ellipse cx="4" cy="15" rx="4" ry="5" fill="{d}"/>')
    elif kind == "munch":
        ch = 1 + 0.15 * math.sin(t * 24)
        o.append(f'<path d="M-21 -2 q7 -10 14 0 M7 -2 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-8 14 q8 {6*ch:.1f} 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="-26" cy="10" rx="{9*ch:.1f}" ry="7" fill="#ff8a6a" opacity="0.7"/><ellipse cx="26" cy="10" rx="{9*ch:.1f}" ry="7" fill="#ff8a6a" opacity="0.7"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -3 q7 -8 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 10 q10 12 20 0" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "giggle":
        o.append(f'<path d="M-21 -2 q7 -10 14 0 M7 -2 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-12 8 q12 {16+4*abs(math.sin(t*20)):.0f} 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>')
    elif kind == "kind":
        o.append(eyes + f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-22 -18 q7 -4 14 -1 M8 -19 q7 -3 14 1" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 '<ellipse cx="-26" cy="10" rx="8" ry="5" fill="#ff8a6a" opacity="0.6"/><ellipse cx="26" cy="10" rx="8" ry="5" fill="#ff8a6a" opacity="0.6"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- state: grumpo
def grumpo_state(t):
    g = dict(x=GQ, y=GY, ex="grumpy", kind=None, rot=0.0, sx=1.0, sy=1.0, red=0.0, look=(0, 0), arms=[],
             puck=0.0, shiver=0.0, zip=False)
    sh = (GQ - 87, GY + 26)   # approx left shoulder
    if t < T_RIP + 0.2:
        g.update(ex="grumpy", look=(-1, -0.6))
        if t < T_JAB + 0.25:
            k = math.sin(math.pi * seg(t, T_JAB - 0.12, T_JAB + 0.12))
            g["arms"] = [("L", (BTN_B[0] + 30 - 0 * k, BTN_B[1] + 20 - 10 * k), None, None)]
            g["rot"] = -6 * k
        else:
            k = eio(seg(t, T_PR1 - 0.1, T_RIP))
            g["arms"] = [("L", lp((300, 1600), (SLOT[0] + 10, SLOT[1] + 70), k), None, None)]
            g["look"] = (-1, 0.4)
        if t >= T_RIP:
            g["arms"] = [("L", lp((SLOT[0] + 10, SLOT[1] + 70), (330, 1520), eout(seg(t, T_RIP, T_RIP + 0.2))), ("t", 8), None)]
    elif t < T_CMP1:
        p = eio(seg(t, T_RIP + 0.2, 1.15))
        g.update(look=(0.3, -0.4))
        g["arms"] = [("R", lp((330, 1520), (500, 1500), p), ("t", 8), None)]
        if t > 1.7:
            g["look"] = (1, 0)          # glance at nibbo's ticket
        if t > 2.15:
            g["look"] = (1, -1)         # up at the display
        if T_GROWL <= t < T_GROWL + 0.5:
            q = math.sin((t - T_GROWL) * 50) * (1 - seg(t, T_GROWL, T_GROWL + 0.5))
            g["sx"], g["sy"] = 1 + 0.03 * q, 1 - 0.03 * q
            g.update(ex="angry", red=0.25)
    elif t < T_TAP:
        g.update(ex="smug", look=(1, 0.2))
        g["arms"] = [("R", (500, 1500), ("t", 8), None)]
        if t < T_IDEA + 0.15:
            g.update(ex="grumpy", look=(1, -1))
    elif t < T_SHAKE1 + 0.05:
        # tap nibbo, then offer the swap
        g.update(ex="smug", look=(1, 0.1))
        if t < T_OFF0:
            k = math.sin(math.pi * seg(t, T_TAP - 0.15, T_TAP + 0.2))
            g["arms"] = [("R", lp((500, 1500), (560, 1520), k), ("t", 8), None)]
            g["rot"] = 6 * k
        else:
            k = eback(seg(t, T_OFF0, T_OFF0 + 0.3))
            wig = math.sin((t - T_OFF0) * 16)
            g["arms"] = [("R", lp((500, 1500), (548, 1450 + 10 * wig), k), ("t", 8), None)]
            g["rot"] = 7 * k
            g["look"] = (1, 0.6) if int((t - T_OFF0) * 3) % 2 == 0 else (1, -0.2)
    elif t < T_COIN:
        g.update(ex="angry", look=(1, 0), red=0.35 * seg(t, T_SHAKE1, T_SHAKE1 + 0.3))
        g["x"] += 3 * math.sin(t * 70) * g["red"]
        k = eio(seg(t, T_HIDE8 - 0.2, T_HIDE8))
        g["arms"] = [("R", lp((548, 1450), (500, 1520), eio(seg(t, T_SHAKE1, T_SHAKE1 + 0.3))), None, None),
                     ]
        # #8 now moves to the L hand behind the back
        g["arms"] = [("L", lp((360, 1560), (300, 1650), k), ("t", 8), "back" if k > 0.5 else None)]
        if t > T_HIDE8:
            g.update(ex="suspicious", look=(-1, 0.3), red=0.2)
    elif t < T_FLICK + 0.15:
        g.update(ex="smug", look=(1, -0.2), red=0.0)
        k = eback(seg(t, T_COIN, T_COIN + 0.25))
        g["arms"] = [("L", (300, 1650), ("t", 8), "back"), ("R", lp((470, 1600), (520, 1470), k), ("coin",), None)]
        if t >= T_FLICK - 0.12:
            q = seg(t, T_FLICK - 0.12, T_FLICK + 0.1)
            g["arms"][1] = ("R", (520 + 10 * q, 1470 - 20 * math.sin(math.pi * q)), ("coin",) if t < T_FLICK else None, None)
    elif t < T_JUG0:
        g.update(ex="smug", look=(1, -0.4))
        if t < T_SNATCH - 0.15:
            g["arms"] = [("L", (300, 1650), ("t", 8), "back"), ("R", (530, 1460), None, None)]
        elif t < T_SNATCH + 0.25:
            k = eout(seg(t, T_SNATCH - 0.15, T_SNATCH))
            g["arms"] = [("L", (300, 1650), ("t", 8), "back"),
                         ("R", lp((530, 1460), (548, 1330), k), ("t", 7) if t >= T_SNATCH else None, None)]
            g["rot"] = 8 * k
            g["y"] = GY - 30 * math.sin(math.pi * seg(t, T_SNATCH - 0.15, T_SNATCH + 0.25))
        else:
            k = eio(seg(t, T_SNATCH + 0.25, T_SNATCH + 0.5))
            g["arms"] = [("L", (300, 1650), ("t", 8), "back"), ("R", lp((548, 1330), (470, 1520), k), ("t", 7), None)]
            g.update(ex="none", kind="pleased" if t < 8.1 else None, look=(1, 0))
            if t >= 8.1:
                g.update(ex="smug")
    elif t < T_GIVE0:
        # juggle: tickets swap hands in front of him
        g.update(ex="smug", look=(0, 0.6))
        k = eio(seg(t, T_JUG0 - 0.2, T_JUG0))
        if t < T_JUG0:
            g["arms"] = [("L", lp((300, 1650), (330, 1530), k), ("t", 8), None), ("R", lp((470, 1520), (470, 1530), k), ("t", 7), None)]
        elif t < T_JUG1:
            g["arms"] = [("L", (330, 1530), None, None), ("R", (470, 1530), None, None)]
        else:
            k2 = eio(seg(t, T_JUG1, T_JUG1 + 0.25))
            g["arms"] = [("L", lp((330, 1530), (300, 1650), k2), ("t", 7), "back" if k2 > 0.5 else None),
                         ("R", lp((470, 1530), (500, 1540), k2), ("t", 8), None)]
            g.update(ex="smug", look=(1, -0.2))
    elif t < T_D7:
        g.update(ex="none", kind="innocent", look=(1, 0))
        k = eback(seg(t, T_GIVE0, T_GIVE0 + 0.25))
        if t < T_GIVE:
            g["arms"] = [("L", (300, 1650), ("t", 7), "back"), ("R", lp((500, 1540), (545, 1520), k), ("t", 8), None)]
            g["rot"] = 5 * k
        else:
            k2 = eio(seg(t, T_GIVE, T_GIVE + 0.3))
            g["arms"] = [("L", (300, 1650), ("t", 7), "back"), ("R", lp((545, 1520), (500, 1600), k2), None, None)]
            g["rot"] = 5 * (1 - k2)
            if t > 10.45:
                g.update(ex="smug", kind=None, look=(-0.6, 0.5))   # sly glance at the hidden ticket
                g["rot"] = -4 * math.sin((t - 10.45) * 9)
    elif t < T_CUT1:
        p = seg(t, T_CUT0, T_CUT1)
        x, y, sx, sy = hop(t, T_CUT0, T_CUT1, (GQ, GY), (GC, GY), 300)
        g.update(x=x, y=y, sx=sx, sy=sy, ex="smug", look=(1, -0.6))
        if t < T_CUT0:
            g.update(ex="shock" if t < T_D7 + 0.15 else "smug", look=(1, -1))
            g["x"], g["y"], g["sx"], g["sy"] = GQ, GY, 1, 1
        g["arms"] = [("R", (x + 110, y - 40 * p), ("t", 7), None)]
    elif t < T_SEE:
        sx, sy = squash(t, T_CUT1)
        g.update(x=GC, sx=sx, sy=sy, ex="smug", look=(0.8, -0.8))
        k = eback(seg(t, T_CUT1, T_CUT1 + 0.25))
        if t < T_HATCH0:
            g["arms"] = [("R", lp((GC + 110, GY - 40), (GC + 130, 1360), k), ("t", 7), None)]
            g["rot"] = -5 * k
        else:
            # rubbing belly, expecting a burger
            w = math.sin((t - T_HATCH0) * 18)
            g.update(ex="none", kind="pleased", look=(1, -0.5))
            g["arms"] = [("R", (GC + 60 + 12 * w, GY + 80), ("t", 7), None), ("L", (GC - 60 - 12 * w, GY + 84), None, None)]
    elif t < T_DROP:
        g.update(x=GC, ex="shock", look=(1, -0.7))
        g["arms"] = [("R", (GC + 60, GY + 80), ("t", 7), None)]
        if t >= T_G7_0 - 0.2:
            k = eio(seg(t, T_G7_0 - 0.2, T_G7_0))
            g["arms"] = [("R", lp((GC + 60, GY + 80), (GC + 40, GY - 40), k), ("t", 7), None)]
            g["look"] = (0.4, -1)
        if t >= T_G7_0 + 0.5:
            g.update(ex="angry", red=0.5 * seg(t, T_G7_0 + 0.5, T_G7_1))
            g["x"] += 3 * math.sin(t * 70) * g["red"]
    elif t < T_PUCK0:
        g.update(x=GC, ex="angry", look=(1, -0.6), red=0.5)
        if t < T_GRAB:
            k = eio(seg(t, T_DROP, T_GRAB))
            g["arms"] = [("R", lp((GC + 40, GY - 40), (TRAY_OUT - 40, 1350), k), None, None)]
        elif t < T_LIFT:
            g["arms"] = [("R", (TRAY_OUT - 40, 1350), ("cup", 1.0), None)]
        elif t < T_SIP0:
            k = eio(seg(t, T_LIFT, T_SIP0))
            g["arms"] = [("R", lp((TRAY_OUT - 40, 1350), (GC + 120, 1690), k), ("cup", 1.0), None)]
            g.update(ex="grumpy", red=0.5 * (1 - k), look=(0.5, -0.5))
        else:
            g["arms"] = [("R", (GC + 120, 1690), ("cup", 1 - 0.25 * seg(t, T_SIP0, T_SIP1), (GC + 12, 1652)), None)]
            g.update(ex="none", kind="chew", red=0.0, look=(0, 0))
            g["sy"], g["sx"] = 1 + 0.03 * math.sin(t * 30), 1 - 0.02 * math.sin(t * 30)
    elif t < T_RUN0:
        # pucker 1, then recover, drool, put cup down
        x = GC
        pk = eback(seg(t, T_PUCK0, T_PUCK0 + 0.25)) * (1 - eio(seg(t, T_UNP, T_UNP + 0.25)))
        g.update(x=x, ex="none", kind="pucker", puck=pk, look=(0, 0))
        g["shiver"] = pk
        if t >= T_UNP + 0.12:
            sx, sy = squash(t, T_UNP + 0.12, 0.35, 0.35)
            g.update(kind=None, ex="shock", look=(1, -0.5), sx=sx, sy=sy)
            if t >= T_DROOL0:
                g.update(ex="none", kind="drool")
        cupy = 1690
        g["arms"] = [("R", (GC + 120, cupy), ("cup", 0.75), None)]
        if t >= T_CUPDOWN - 0.25:
            k = eio(seg(t, T_CUPDOWN - 0.25, T_CUPDOWN))
            if t < T_CUPDOWN:
                g["arms"] = [("R", lp((GC + 120, cupy), (930, CT + 6), k), ("cup", 0.75), None)]
            else:
                g["arms"] = [("R", lp((930, CT + 6), (GC + 60, GY + 70), seg(t, T_CUPDOWN, T_CUPDOWN + 0.2)), None, None)]
    elif t < T_RUN1:
        p = eio(seg(t, T_RUN0, T_RUN1))
        g.update(x=lerp(GC, GQ, p), y=GY - 30 * math.sin(math.pi * p), ex="angry", look=(-1, 0), red=0.3, zip=True)
    elif t < T_SIGH:
        sx, sy = squash(t, T_RUN1)
        g.update(sx=sx, sy=sy, ex="angry", look=(-1, -0.8), red=0.3)
        hits = [j for j in T_JABS if t >= j - 0.15]
        if t < T_SLUMP:
            if hits:
                j = hits[-1]
                k = math.sin(math.pi * seg(t, j - 0.15, j + 0.12))
                g["arms"] = [("L", lp((300, 1520), (BTN_B[0] + 30, BTN_B[1] + 10), k), None, None)]
                g["rot"] = -8 * k
                g["red"] = 0.3 + 0.2 * len(hits)
                if len(hits) >= 2:
                    g["ex"] = "angry"
            g["x"] += 3 * math.sin(t * 70) * g["red"]
        else:
            k = math.sin(math.pi * seg(t, T_SLUMP, T_SLUMP + 0.5))
            g.update(ex="none", kind="soft", look=(-1, -0.5), red=0.6 * (1 - seg(t, T_SLUMP, T_SLUMP + 0.4)))
            g["sy"], g["sx"] = 1 - 0.1 * k, 1 + 0.05 * k
            g["y"] = GY + GR * 0.1 * k
            if t > 22.4:
                g.update(look=(1, 0.2))
    elif t < T_MEGA:
        g.update(ex="none", kind="soft", look=(1, 0.3))
        k = math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.4))
        g["sy"], g["sx"] = 1 - 0.1 * k, 1 + 0.05 * k
        g["y"] = GY + GR * 0.1 * k
        if t >= T_TAKE - 0.2:
            k2 = eio(seg(t, T_TAKE - 0.2, T_TAKE))
            g["arms"] = [("R", lp((GQ + 90, GY + 80), (510, 1560), k2), ("cup", 0.7) if t >= T_TAKE else None, None)]
        if t >= T_TAKE + 0.05:
            k3 = eio(seg(t, T_TAKE + 0.05, T_SIP2_0))
            g["arms"] = [("R", lp((510, 1560), (GQ + 120, 1690), k3), ("cup", 0.7), None)]
            if t >= T_SIP2_0:
                g.update(kind="chew")
                g["arms"] = [("R", (GQ + 120, 1690), ("cup", 0.7 - 0.25 * seg(t, T_SIP2_0, T_SIP2_1), (GQ + 12, 1652)), None)]
    else:
        pk = 1.6 * eback(seg(t, T_MEGA, T_MEGA + 0.3))
        g.update(ex="none", kind="pucker", puck=pk, look=(0, 0))
        g["shiver"] = pk
        g["arms"] = [("R", (GQ + 120, 1690), ("cup", 0.45), None)]
    # puck shrink
    if g["puck"] > 0:
        pk = g["puck"]
        g["sx"] *= 1 - 0.18 * pk
        g["sy"] *= 1 - 0.14 * pk
        g["y"] = GY + GR * (1 - g["sy"])
        g["x"] += 4 * math.sin(t * 80) * g["shiver"]
        g["rot"] += 2 * math.sin(t * 63) * g["shiver"]
    return g


# ---------------------------------------------------------------- state: nibbo
def nibbo_state(t):
    n = dict(x=NQ, y=NY, ex="happy", face=None, rot=0.0, sx=1.0, sy=1.0, look=(0, 0), arms=[], shadow=True)
    sway = math.sin(t * 5)
    if t < T_TAP:
        n.update(ex="none", face="kind", look=(0.5, -1))
        n["y"] = NY - 6 * abs(sway)
        n["rot"] = 4 * sway
        n["arms"] = [("L", (NQ - 70, 1620 + 6 * sway), ("t", 7))]
        if t < 0.3:
            n["ex"] = "happy"
            n["face"] = None
    elif t < T_SHAKE0:
        k = eio(seg(t, T_TAP, T_TAP + 0.2))
        n.update(ex="none", face="huh", look=(-1, 0))
        n["arms"] = [("L", (NQ - 70, 1620), ("t", 7))]
        sx, sy = squash(t, T_TAP, 0.25, 0.2)
        n["sx"], n["sy"] = sx, sy
        if t > 4.3:
            n["look"] = (-1, 0.5) if int((t - 4.3) * 3) % 2 == 0 else (-0.5, -0.2)
        del k
    elif t < T_COIN:
        n.update(ex="none", face="pout", look=(0, 0))
        if t < T_SHAKE1:
            n["rot"] = 12 * math.sin((t - T_SHAKE0) * 22)
        k = eio(seg(t, T_HUG - 0.1, T_HUG + 0.15))
        n["arms"] = [("L", lp((NQ - 70, 1620), (NQ - 6, 1610), k), ("t", 7))]
        if t >= T_HUG:
            sx, sy = squash(t, T_HUG, 0.3, 0.15)
            n["sx"], n["sy"] = sx, sy
    elif t < T_NJUMP:
        n.update(ex="none", face="pout")
        n["arms"] = [("L", (NQ - 6, 1610), ("t", 7))]
        if t > T_FLICK - 0.1:
            n.update(ex="wow", face=None, look=(0, 0))
    elif t < T_NRUN0:
        p = seg(t, T_NJUMP, T_NRUN0)
        n.update(ex="joy", y=NY - 120 * math.sin(math.pi * p))
        n["arms"] = [("L", (NQ - 50 - 30 * p, NY - 60 - 140 * eout(p)), None), ("R", (NQ + 60 + 30 * p, NY - 60 - 140 * eout(p)), None)]
    elif t < T_NPICK:
        p = seg(t, T_NRUN0, T_NRUN1)
        n.update(x=lerp(NQ, 880, eio(p)), y=NY - 50 * abs(math.sin(p * math.pi * 2)), ex="joy", look=(1, 0.5))
        if t >= T_NRUN1:
            k = seg(t, T_NRUN1, T_NPICK)
            n.update(x=880, y=NY + 10 * k, sy=1 - 0.08 * k, ex="happy", look=(1, 1))
            n["arms"] = [("R", (lerp(960, 935, k), lerp(1640, FLOOR - 18, k)), None)]
    elif t < T_NBACK0:
        k = eback(seg(t, T_NPICK, T_NPICK + 0.3))
        n.update(x=880, ex="joy", look=(0.6, -1))
        n["arms"] = [("R", lp((935, FLOOR - 18), (930, 1450), k), ("coin",))]
        n["rot"] = 6 * math.sin(t * 6)
    elif t < T_NBACK1 + 0.05:
        p = seg(t, T_NBACK0, T_NBACK1)
        n.update(x=lerp(880, NQ, eio(p)), y=NY - 40 * abs(math.sin(p * math.pi * 2)), ex="none", face="kind", look=(1, -1))
        n["arms"] = [("R", (n["x"] + 70, 1470), ("coin",))]
    elif t < T_D7:
        n.update(ex="none", face="kind", look=(1, -1))
        n["arms"] = [("R", (NQ + 70, 1470), ("coin",))]
        if T_GIVE0 + 0.1 <= t < T_GIVE + 0.35:
            k = eio(seg(t, T_GIVE0 + 0.1, T_GIVE))
            n["look"] = (-0.6, 0.2)
            if t < T_GIVE:
                n["arms"].append(("L", lp((NQ - 70, 1620), (560, 1525), k), None))
            else:
                k2 = eio(seg(t, T_GIVE, T_GIVE + 0.35))
                n["arms"].append(("L", lp((560, 1525), (NQ - 70, 1620), k2), ("t", 8)))
        elif t >= T_GIVE + 0.35:
            n["arms"].append(("L", (NQ - 70, 1620), ("t", 8)))
            n["look"] = (1, -1)
        if T_NOD <= t < T_NOD + 0.45:
            q = math.sin(math.pi * seg(t, T_NOD, T_NOD + 0.45))
            n["sy"], n["sx"] = 1 - 0.1 * q, 1 + 0.06 * q
            n["y"] = NY + NR * 0.1 * q
            n.update(ex="joy", face=None)
    elif t < T_HATCH0 + 0.4:
        n.update(ex="none", face="kind", look=(-1, -1))
        n["arms"] = [("R", (NQ + 70, 1470), ("coin",)), ("L", (NQ - 70, 1620), ("t", 8))]
        if t >= T_CUT0:
            n.update(ex="wow", face=None, look=(-0.5, -1))
        if t >= T_BUMP:
            p = seg(t, T_BUMP, T_BUMP + 0.45)
            n.update(x=lerp(NQ, NB2, eout(p)), rot=-360 * eout(p), ex="uhoh", face=None)
            n["y"] = NY - 60 * math.sin(math.pi * p)
            n["arms"] = [("R", (n["x"] + 70, n["y"] - 60), ("coin",)), ("L", (n["x"] - 70, n["y"] + 20), ("t", 8))]
            if t >= T_NLOOK0:
                k = eio(seg(t, T_NLOOK0, T_NLOOK0 + 0.25))
                n.update(x=NB2, y=NY, rot=0, ex="none", face="huh", look=(-0.5, -0.4))
                n["arms"] = [("R", (NB2 + 70, 1470), ("coin",)), ("L", lp((NB2 - 70, 1620), (NB2 - 58, 1500), k), ("t", 8))]
    elif t < T_NHOP0:
        n.update(x=NB2, ex="none", face="huh", look=(-0.5, -0.4))
        n["arms"] = [("R", (NB2 + 70, 1470), ("coin",)), ("L", (NB2 - 58, 1500), ("t", 8))]
        if t > T_NLOOK1:
            k = eio(seg(t, T_NLOOK1, T_NLOOK1 + 0.3))
            n.update(ex="happy", face=None, look=(1, -0.5))
            n["arms"] = [("R", (NB2 + 70, 1470), ("coin",)), ("L", lp((NB2 - 58, 1500), (NB2 - 70, 1620), k), ("t", 8))]
            sx, sy = squash(t, T_NLOOK1, 0.3, 0.15)
            n["sx"], n["sy"] = sx, sy
            if t > 13.7:
                n.update(ex="nervous", look=(1, -0.2))
            if t > T_PUCK0:
                n.update(ex="wow", look=(1, -0.2))
    elif t < T_NHOP1:
        x, y, sx, sy = hop(t, T_NHOP0, T_NHOP1, (NB2, NY), (NC, NY), 360)
        n.update(x=x, y=y, sx=sx, sy=sy, ex="joy", rot=360 * eio(seg(t, T_NHOP0, T_NHOP1)), shadow=True)
    elif t < T_NCUP0:
        sx, sy = squash(t, T_NHOP1)
        n.update(x=NC, sx=sx, sy=sy, ex="happy", look=(-0.6, -1))
        n["arms"] = [("L", (NC - 70, 1620), ("t", 8))]
        if t >= T_NJOY:
            n.update(ex="joy")
        if t >= T_NBUR0 - 0.15:
            if t < T_NBUR0:
                n["arms"].append(("R", lp((NC + 70, 1600), (1055, 1405), seg(t, T_NBUR0 - 0.15, T_NBUR0)), None))
            else:
                k = eio(seg(t, T_NBUR0, T_NBUR1))
                n["arms"].append(("R", lp((1055, 1405), (NC + 30, 1540), k), ("burger", 0)))
                n.update(ex="joy", look=(0, -0.5))
        if t >= T_BITE1 - 0.15:
            b = 1 if t >= T_BITE1 else 0
            n["arms"] = [("L", (NC - 70, 1620), ("t", 8)), ("R", (NC + 30, 1540), ("burger", b))]
            n.update(ex="none", face="munch", look=(0, 0))
            if t > 20.3:
                n.update(face="kind", look=(-1, 0.3))
    elif t < T_NGO0:
        n.update(x=NC, ex="none", face="kind", look=(-1, 0.4))
        k = eio(seg(t, T_NCUP0, T_NCUPGRAB))
        n["arms"] = [("R", (NC + 30, 1540), ("burger", 1)), ("L", lp((NC - 70, 1620), (930, CT - 20), k), ("cup", 0.6) if t >= T_NCUPGRAB else None)]
    elif t < T_LAUGH:
        p = seg(t, T_NGO0, T_NGO1)
        x, y, sx, sy = hop(t, T_NGO0, T_NGO1, (NC, NY), (NF, NY), 90)
        n.update(x=x, y=y, sx=sx, sy=sy, ex="none", face="kind", look=(-1, 0.2))
        hx = lerp(930, 510, eio(p))
        hy = lerp(CT - 20, 1560, eio(p))
        if t >= T_NGO1:
            sx2, sy2 = squash(t, T_NGO1)
            n.update(x=NF, y=NY, sx=sx2, sy=sy2)
        n["arms"] = [("R", (n["x"] + 40, 1545), ("burger", 1)),
                     ("L", (hx, hy) if t < T_TAKE else lp((510, 1560), (NF - 70, 1620), seg(t, T_TAKE, T_TAKE + 0.3)),
                      ("cup", 0.7) if t < T_TAKE else None)]
        if t >= T_TAKE + 0.3:
            n.update(look=(-1, -0.2))
    else:
        n.update(x=NF, ex="none", face="giggle")
        q = math.sin((t - T_LAUGH) * 26)
        n["sx"], n["sy"] = 1 + 0.04 * q, 1 - 0.04 * q
        n["arms"] = [("R", (NF + 40, 1545), ("burger", 1 if t < T_BITE2 else 2))]
        if t >= T_BITE2 - 0.25:
            k = math.sin(math.pi * seg(t, T_BITE2 - 0.25, T_BITE2 + 0.2))
            n["arms"] = [("R", lp((NF + 40, 1545), (NF + 20, 1590), k), ("burger", 1 if t < T_BITE2 else 2))]
            n.update(face="munch")
        if t >= T_WINK:
            n.update(face="wink", look=(0, 0))
            n["sx"], n["sy"] = 1, 1
    return n


# ---------------------------------------------------------------- loose items
def ticket7_free(t):
    """ticket #7 flying out of nibbo's hand (T_NJUMP..T_SNATCH)."""
    if T_NJUMP + 0.08 <= t < T_SNATCH:
        p = seg(t, T_NJUMP + 0.08, T_SNATCH)
        x, y = arc(eout(p), (NQ - 40, 1560), (548, 1330), 90)
        return ticket(x, y, 7, 0.8, 540 * p)
    return ""


def ticket7_dropped(t):
    if T_DROP <= t < T_DROP + 0.8:
        p = seg(t, T_DROP, T_DROP + 0.8)
        x = GC + 40 + 50 * math.sin(p * 9)
        y = lerp(GY - 40, FLOOR - 20, ein(p) * 0.6 + p * 0.4)
        return ticket(x, y, 7, 0.8, 30 * math.sin(p * 9))
    if t >= T_DROP + 0.8:
        return ticket(GC + 40 + 50 * math.sin(9), FLOOR - 20, 7, 0.8, 80, 1.0).replace('scale(', 'scale(', 1)
    return ""


def juggle(t):
    """tickets crossing hands during the juggle."""
    if not (T_JUG0 <= t < T_JUG1):
        return ""
    p = seg(t, T_JUG0, T_JUG1)
    x8, y8 = arc(p, (330, 1530), (470, 1530), 160)
    x7, y7 = arc(p, (470, 1530), (330, 1530), 230)
    return ticket(x8, y8 - 30, 8, 0.8, 360 * p) + ticket(x7, y7 - 30, 7, 0.8, -360 * p)


def coin_free(t):
    if T_FLICK <= t < T_CLAND:
        p = seg(t, T_FLICK, T_CLAND)
        x, y = arc(p, (530, 1450), (820, FLOOR - 16), 260)
        return coin(x, y, 16, t * 30)
    if T_CLAND <= t < T_NPICK:
        p = seg(t, T_CLAND, T_CSTOP)
        x = lerp(820, 935, eout(p))
        y = FLOOR - 16 - 40 * abs(math.sin(p * math.pi * 2.5)) * (1 - p)
        return coin(x, y, 16, t * 25 * (1 - p) + 0.3)
    return ""


def tray_items(t):
    """trays on the counter (drawn after counter back, before counter front top)."""
    o = []
    # tray 1 (slushie)
    if T_TR1_0 <= t < T_TR1_BACK1:
        if t < T_TR1_1:
            x = lerp(TRAY_IN, TRAY_OUT, eout(seg(t, T_TR1_0, T_TR1_1)))
            x = lerp(1060, TRAY_OUT - 40, eout(seg(t, T_TR1_0, T_TR1_1)))
        elif t < T_TR1_BACK0:
            x = TRAY_OUT - 40
        else:
            x = lerp(TRAY_OUT - 40, 1080, ein(seg(t, T_TR1_BACK0, T_TR1_BACK1)))
        content = slushie(0, -10, 0.82) if t < T_GRAB else ""
        o.append(tray(x, CT - 8, content))
    # tray 2 (burger + fries)
    if t >= T_TR2_0:
        x = lerp(1080, 1000, eout(seg(t, T_TR2_0, T_TR2_1)))
        content = fries(-55, -10, 0.85)
        if t < T_NBUR0:
            content += burger_prop(50, -10, 0.8)
        o.append(tray(x, CT - 8, content))
    # cup put down on the counter by grumpo
    if T_CUPDOWN <= t < T_NCUPGRAB:
        o.append(slushie(930, CT - 4, 0.6, 0.75))
    return "".join(o)


def hatch_open(t):
    if t < T_HATCH0:
        return 0.0
    return eout(seg(t, T_HATCH0, T_HATCH1))


def display_state(t):
    num, fl = "6", 0.0
    if t >= T_D7:
        num = "7"
        fl = max(0.0, 1 - (t - T_D7) / 0.6) if t < T_D7 + 0.6 else 0.0
    if t >= T_D8:
        num = "8"
        fl = max(0.0, 1 - (t - T_D8) / 0.6)
    # little attention blink for the opening
    return num, fl


# ---------------------------------------------------------------- drawing actors
def held_item(item, x, y, side, who):
    if not item:
        return ""
    if item[0] == "t":
        return ticket(x, y - 34, item[1], 0.8, -8 if side == "L" else 8)
    if item[0] == "coin":
        return coin(x, y - 18, 16, 0.2)
    if item[0] == "cup":
        lv = item[1]
        s = 0.62 if who == "g" else 0.6
        o = slushie(x, y + 12, s, lv)
        if len(item) > 2:
            mx, my = item[2]
            tx, ty = x + 40 * s, y + 12 - 238 * s
            d = f"M{tx:.1f} {ty:.1f} Q {tx - 10:.1f} {my - 40:.1f} {mx:.1f} {my:.1f}"
            o += (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
                  f'<path d="{d}" fill="none" stroke="#ff5a6e" stroke-width="7" stroke-linecap="round"/>')
        return o
    if item[0] == "burger":
        return burger_hand(x, y - 40, 0.8, item[1])
    return ""


def draw_arm_g(g, side, tgt):
    ink = mix_hex(INK, "#3a0505", g["red"])
    gfill = mix_hex(GFILL, "#ff6a52", g["red"])
    sx_ = g["x"] + (95 if side == "R" else -95) * GS * g["sx"]
    sy_ = g["y"] + 28 * GS * g["sy"]
    tx, ty = tgt
    sag = 18 if ty > sy_ - 40 else -16
    return arm(sx_, sy_, tx, ty, ink, 13, sag) + hand(tx, ty, gfill, OL, 16)


def draw_arm_n(n, side, tgt):
    sx_ = n["x"] + (80 if side == "R" else -80) * n["sx"]
    sy_ = n["y"] + 10
    tx, ty = tgt
    sag = 12 if ty > sy_ - 30 else -12
    return arm(sx_, sy_, tx, ty, NS, 10, sag) + hand(tx, ty, NB, NS, 13)


def draw_grumpo(ctx, g, t):
    o = []
    o.append(shadow(g["x"], FLOOR + 6, 120, 1 - cl((GY - g["y"]) / 400)))
    # arms behind the back
    for a in g["arms"]:
        if a[3] == "back":
            o.append(held_item(a[2], a[1][0], a[1][1], a[0], "g"))
            o.append(draw_arm_g(g, a[0], a[1]))
    o.append(grumpo(ctx, g["x"], g["y"], GS, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["kind"] and g["ex"] == "none":
        o.append(grumpo_extra(g["x"], g["y"], GS, g["rot"], g["sx"], g["sy"], g["kind"], t, g["red"]))
    if g["puck"] > 0:
        cid = ctx.uid("pk")
        ctx.defs.append(f'<clipPath id="{cid}"><circle r="126"/></clipPath>')
        op = 0.1 * min(1.0, g["puck"]) + 0.05 * max(0.0, g["puck"] - 1)
        o.append(f'<g transform="translate({g["x"]:.1f} {g["y"]:.1f}) rotate({g["rot"]:.1f}) scale({GS*g["sx"]:.3f} {GS*g["sy"]:.3f})">'
                 f'<circle r="126" fill="#7ee04a" opacity="{op:.2f}"/></g>')
        o.append(grumpo_extra(g["x"], g["y"], GS, g["rot"], g["sx"], g["sy"], "pucker", t, 0))
    if g["zip"]:
        o.append(speed_lines(g["x"] + 170, g["y"], 180, 0.9))
    return "".join(o)


def draw_grumpo_front_arms(g):
    o = []
    for a in g["arms"]:
        if a[3] == "back":
            continue
        o.append(draw_arm_g(g, a[0], a[1]))
        o.append(held_item(a[2], a[1][0], a[1][1], a[0], "g"))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    o = []
    if n["shadow"]:
        o.append(shadow(n["x"], FLOOR + 6, 100, 1 - cl((NY - n["y"]) / 400)))
    o.append(nibbo(ctx, n["x"], n["y"], NR, n["ex"], rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(nib_face(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], n["face"], n["look"], t))
    for a in n["arms"]:
        o.append(draw_arm_n(n, a[0], a[1]))
        o.append(held_item(a[2] if len(a) > 2 else None, a[1][0], a[1][1], a[0], "n"))
    return "".join(o)


def sour_lines(x, y, p, t, big=1.0):
    if p <= 0:
        return ""
    o = []
    for k in range(8):
        a = math.radians(k * 45 + 22)
        r0 = 150 * big + 10 * math.sin(t * 30 + k)
        r1 = r0 + 40 * big
        o.append(f'<path d="M{x+r0*math.cos(a):.0f} {y+r0*math.sin(a):.0f} L{x+r1*math.cos(a):.0f} {y+r1*math.sin(a):.0f}" stroke="#c8e83a" stroke-width="10" stroke-linecap="round" opacity="{min(1,p):.2f}"/>')
    return "".join(o)


def sparkles(x, y, t, t0, d=0.9):
    if not (t0 <= t < t0 + d):
        return ""
    o = []
    for k in range(3):
        q = cl((t - t0 - k * 0.12) / 0.6)
        if 0 < q < 1:
            o.append(star_twinkle(x + (k - 1) * 60, y - 30 * k, q))
    return "".join(o)


# ---------------------------------------------------------------- screen-space bubbles
def world_to_screen(cam, x, y):
    cx, cy, z = cam
    return 540 + (x - cx) * z, 960 + (y - cy) * z


def bubble(t, t0, t1, tickets, src, bx=540, by=850):
    """tickets: list of nums. src: screen point the tail points at."""
    if not (t0 <= t < t1):
        return ""
    p_in = eback(seg(t, t0, t0 + 0.22))
    p_out = 1 - ein(seg(t, t1 - 0.18, t1))
    s = max(0.001, p_in * p_out)
    w = 200 + 190 * (len(tickets) - 1)
    h = 250
    sx, sy = src
    # tail
    tl = (f'<path d="M{bx-30} {by+h/2-10} L{lerp(bx, sx, 0.75):.0f} {lerp(by+h/2, sy - 40, 0.8):.0f} L{bx+30} {by+h/2-10}Z" fill="#ffffff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o = [f'<g transform="translate({bx} {by}) scale({s:.3f}) translate({-bx} {-by})">', tl,
         f'<rect x="{bx-w/2}" y="{by-h/2}" width="{w}" height="{h}" rx="40" fill="#ffffff" stroke="{OL}" stroke-width="8"/>',
         f'<rect x="{bx-w/2+12}" y="{by+h/2-20}" width="{w-24}" height="14" rx="7" fill="#ffffff"/>']
    for i, num in enumerate(tickets):
        tx = bx + (i - (len(tickets) - 1) / 2) * 190
        o.append(ticket(tx, by, num, 1.9, -4 if i == 0 else 4))
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (480, 1300, 1.48)), (1.1, (500, 1300, 1.52)), (2.9, (520, 1295, 1.56)), (3.6, (540, 1300, 1.58)),
      (6.4, (550, 1300, 1.58)), (7.3, (580, 1300, 1.5)), (7.8, (680, 1300, 1.46)), (8.3, (680, 1300, 1.46)), (8.55, (540, 1300, 1.54)),
      (9.2, (560, 1300, 1.56)), (10.6, (540, 1300, 1.62)), (11.1, (660, 1290, 1.42)), (12.0, (660, 1290, 1.42)), (12.9, (700, 1290, 1.44)),
      (13.7, (780, 1290, 1.58)), (14.7, (790, 1290, 1.6)), (15.5, (800, 1300, 1.68)), (16.4, (800, 1300, 1.64)),
      (16.9, (820, 1290, 1.46)), (19.6, (800, 1290, 1.48)), (20.2, (390, 1290, 1.48)), (21.6, (390, 1290, 1.54)),
      (22.2, (640, 1290, 1.42)), (23.5, (520, 1300, 1.56)), (24.3, (510, 1300, 1.64)), (DUR, (510, 1300, 1.7))]
SHAKES = [(T_BUMP, 8, 0.25), (T_PUCK0, 6, 0.3), (T_MEGA, 12, 0.4), (T_JABS[2], 6, 0.2), (T_D7, 3, 0.2)]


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
    L = [room()]
    sold = seg(t, T_JABS[0], T_JABS[0] + 0.2) if t >= T_JABS[0] else 0.0
    printing = 0.0
    if T_PR0 <= t < T_RIP:
        printing = eout(seg(t, T_PR0, T_PR1))
    L.append(kiosk(t, sold, 1.0 if T_SLUMP + 0.2 <= t < 23.2 else 0.0, printing))
    num, fl = display_state(t)
    L.append(counter_back(t, hatch_open(t), num, fl))
    L.append(tray_items(t))
    L.append(counter_front())
    L.append(ticket7_dropped(t))
    L.append(coin_free(t))
    # actors: nibbo behind grumpo only while hopping over him
    nib_behind = T_NHOP0 <= t < T_NHOP1 and False
    if nib_behind:
        L.append(draw_nibbo(ctx, n, t))
    L.append(draw_grumpo(ctx, g, t))
    if not nib_behind:
        L.append(draw_nibbo(ctx, n, t))
    L.append(draw_grumpo_front_arms(g))
    L.append(ticket7_free(t))
    L.append(juggle(t))

    # effects
    L.append(symbol(g["x"] + 30, g["y"] - 200, "!", seg(t, T_IDEA, T_IDEA + 0.6), "#ffb020"))
    L.append(symbol(g["x"] + 30, g["y"] - 200, "?", seg(t, T_SEE, T_SEE + 0.55), "#3a7ad6"))
    L.append(symbol(n["x"] - 10, n["y"] - 170, "?", seg(t, T_TAP + 0.1, T_TAP + 0.6), "#3a7ad6"))
    L.append(symbol(g["x"] - 20, g["y"] - 200, "!", seg(t, T_DROOL0, T_DROOL0 + 0.55)))
    L.append(impact(NQ - 60, NY - 30, seg(t, T_BUMP, T_BUMP + 0.22), "#ffffff"))
    L.append(sparkles(930, 1400, t, T_NPICK + 0.05))
    L.append(sparkles(1020, 1320, t, T_NJOY))
    L.append(sparkles(520, 1430, t, T_COIN, 0.6))
    if T_GROWL <= t < T_GROWL + 0.5:
        q = seg(t, T_GROWL, T_GROWL + 0.5)
        for k in range(3):
            L.append(f'<path d="M{GQ - 40 + k*40} {GY + 70} q-8 {20+10*q:.0f} 0 {34+20*q:.0f}" stroke="#ffffff" stroke-width="6" fill="none" opacity="{1-q:.2f}" stroke-linecap="round"/>')
    if T_PUCK0 <= t < T_UNP + 0.1:
        L.append(sour_lines(g["x"], g["y"], seg(t, T_PUCK0, T_PUCK0 + 0.2) * (1 - seg(t, T_UNP - 0.1, T_UNP + 0.1)), t))
    if t >= T_MEGA:
        L.append(sour_lines(g["x"], g["y"], seg(t, T_MEGA, T_MEGA + 0.2), t, 1.15))
    if T_SIGH <= t < T_SIGH + 0.6:
        q = seg(t, T_SIGH, T_SIGH + 0.6)
        L.append(f'<g opacity="{1-q:.2f}"><circle cx="{GQ+60+40*q:.0f}" cy="{GY+40-30*q:.0f}" r="{16+20*q:.0f}" fill="#ffffff" stroke="#c8c2d8" stroke-width="4"/>'
                 f'<circle cx="{GQ+100+70*q:.0f}" cy="{GY+30-40*q:.0f}" r="{10+14*q:.0f}" fill="#ffffff" stroke="#c8c2d8" stroke-width="4"/></g>')
    for j in T_JABS:
        L.append(impact(BTN_B[0] + 20, BTN_B[1] + 10, seg(t, j, j + 0.18), "#ffffff"))
    L.append(impact(DISP[0] + 42, DISP[1], seg(t, T_D7, T_D7 + 0.3), "#ffe08a"))
    L.append(impact(DISP[0] + 42, DISP[1], seg(t, T_D8, T_D8 + 0.3), "#ffe08a"))
    if t >= T_LAUGH:
        # giggle shake lines + happy tears
        for k in range(2):
            q = ((t - T_LAUGH) * 2.2 + k / 2) % 1
            sd = -1 if k else 1
            L.append(f'<path d="M{NF + sd*(135+20*q):.0f} {NY - 60 - 20*q:.0f} l{sd*26:.0f} -14" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    cx, cy, z = cam
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"

    # screen-space bubbles
    S = []
    S.append(bubble(t, T_CMP0, T_CMP1, [8, 7], world_to_screen(cam, 470, 1420)))
    S.append(bubble(t, T_NLOOK0 + 0.05, T_NLOOK1, [8], world_to_screen(cam, NB2 - 58, 1460)))
    S.append(bubble(t, T_G7_0, T_G7_1, [7], world_to_screen(cam, GC + 40, GY - 80)))

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#1a0f20" stop-opacity="0"/><stop offset="1" stop-color="#1a0f20" stop-opacity="0.3"/></radialGradient>'
           f'{"".join(ctx.defs)}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/>{"".join(S)}</svg>')
    return overlay(svg, hook_title(t + 0.12, "Who eats first:", "#7 OR #8?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "plane_chime", 0.35, 1.3)
    sfx(T_JAB, "tap", 0.8, 1.2)
    sfx(T_JAB + 0.02, "blip", 0.5, 1.0)
    sfx(T_PR0, "printer", 1.0, 1.0)
    sfx(T_RIP, "rip", 0.6, 1.6)
    sfx(T_CMP0, "pop", 0.5, 1.3)
    sfx(T_GROWL, "grumble", 0.8, 0.7)
    sfx(T_IDEA, "ding", 0.6, 1.5)
    sfx(T_TAP, "tap", 0.8, 1.0)
    sfx(T_TAP + 0.12, "tap", 0.7, 1.05)
    sfx(T_OFF0, "slide_up", 0.4, 1.4)
    sfx(T_OFF0 + 0.3, "squeak", 0.25, 1.4)
    sfx(T_SHAKE0, "shaker", 0.5, 1.6)
    sfx(T_HUG, "squish", 0.6, 1.3)
    sfx(T_SHAKE1 + 0.1, "grumble", 0.9, 0.85)
    sfx(T_HIDE8, "whoosh", 0.3, 1.6)
    sfx(T_COIN, "shine", 0.6, 1.4)
    sfx(T_FLICK, "coin", 0.8, 1.2)
    sfx(T_FLICK + 0.02, "whoosh", 0.4, 1.8)
    sfx(T_NJUMP, "gasp", 0.5, 1.6)
    sfx(T_NJUMP + 0.05, "boing", 0.5, 1.6)
    sfx(T_NJUMP + 0.1, "flutter", 0.5, 1.2)
    sfx(T_CLAND, "coin_roll", 0.9, 1.0)
    sfx(T_SNATCH, "snap", 0.4, 2.0)
    sfx(T_SNATCH - 0.05, "whoosh", 0.5, 1.4)
    for k in range(3):
        sfx(T_NRUN0 + k * 0.17, "hop", 0.35, 1.5)
    sfx(T_NPICK, "shine", 0.7, 1.2)
    sfx(T_NPICK + 0.05, "cheer", 0.25, 1.6)
    sfx(T_JUG0, "whoosh", 0.4, 1.5)
    sfx(T_JUG0 + 0.15, "whoosh", 0.35, 1.8)
    sfx(T_JUG1, "pop", 0.4, 1.4)
    for k in range(3):
        sfx(T_NBACK0 + k * 0.17, "hop", 0.35, 1.4)
    sfx(T_GIVE0, "squeak", 0.3, 1.6)
    sfx(T_GIVE, "pop", 0.4, 1.6)
    sfx(T_NOD, "boing", 0.3, 1.9)
    sfx(10.45, "sneak", 0.4, 1.0)
    sfx(T_D7, "plane_chime", 1.0, 1.0)
    sfx(T_CUT0, "hop", 0.5, 0.9)
    sfx(T_BUMP, "bonk", 0.8, 1.1)
    sfx(T_BUMP + 0.02, "boing", 0.5, 1.4)
    sfx(T_CUT1, "squish", 0.5, 1.0)
    sfx(T_NLOOK0 + 0.05, "pop", 0.4, 1.4)
    sfx(T_HATCH0, "lift_door", 0.9, 1.2)
    sfx(T_TR1_0, "tray", 0.9, 1.0)
    sfx(T_HATCH0 + 0.1, "squeak", 0.2, 1.3)
    sfx(T_SEE, "gasp", 0.6, 0.9)
    sfx(T_G7_0 + 0.05, "pop", 0.5, 1.2)
    sfx(T_G7_0 + 0.55, "grumble", 0.9, 0.8)
    sfx(T_DROP, "flutter", 0.4, 1.3)
    sfx(T_GRAB, "clack", 0.5, 1.2)
    sfx(T_SIP0, "slurp", 1.0, 1.0)
    sfx(T_PUCK0, "sour", 1.0, 1.0)
    sfx(T_PUCK0 + 0.02, "squish", 0.6, 1.6)
    sfx(T_PUCK0 + 1.1, "sour", 0.6, 1.15)
    sfx(T_TR1_BACK0, "tray", 0.5, 1.2)
    sfx(T_D8, "plane_chime", 1.0, 1.0)
    sfx(T_NHOP0, "boing", 0.6, 1.4)
    sfx(T_NHOP0 + 0.02, "whoosh", 0.4, 1.3)
    sfx(T_NHOP1, "squish", 0.5, 1.4)
    sfx(T_TR2_0, "tray", 0.9, 0.95)
    sfx(T_NJOY, "shine", 0.6, 1.3)
    sfx(T_NJOY + 0.05, "cheer", 0.3, 1.5)
    sfx(T_BITE1, "munch", 0.8, 1.1)
    sfx(T_UNP + 0.12, "boing", 0.6, 0.9)
    sfx(T_DROOL0, "gasp", 0.5, 0.8)
    sfx(T_CUPDOWN, "clack", 0.4, 1.4)
    sfx(T_RUN0, "zoom", 0.7, 1.1)
    for j in T_JABS:
        sfx(j, "tap", 0.9, 0.9)
        sfx(j + 0.04, "error_beep", 0.7, 1.0)
    sfx(T_SLUMP, "deflate", 0.7, 0.9)
    sfx(T_SLUMP + 0.25, "blip", 0.3, 1.2)
    for k in range(3):
        sfx(T_NGO0 + k * 0.15, "hop", 0.3, 1.5)
    sfx(T_NCUPGRAB, "clack", 0.4, 1.5)
    sfx(T_SIGH, "deflate", 0.6, 1.0)
    sfx(T_TAKE, "pop", 0.3, 1.3)
    sfx(T_SIP2_0, "slurp", 1.0, 0.95)
    sfx(T_MEGA, "sour", 1.2, 0.85)
    sfx(T_MEGA + 0.02, "squish", 0.7, 1.8)
    sfx(T_MEGA + 1.0, "sour", 0.8, 1.25)
    sfx(T_LAUGH, "laugh", 0.6, 1.4)
    sfx(T_BITE2, "munch", 0.6, 1.2)
    sfx(T_WINK, "shine", 0.6, 1.4)
