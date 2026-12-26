"""Grumpo & Nibbo — Episode 79: Scary movie night, 1 popcorn bucket (dark cinema, 60 fps).

We look from the movie screen back at the audience: a dark cinema, the projector beam from the booth window,
stepped rows of red velvet seats. Grumpo sits with ONE huge striped popcorn bucket; Nibbo sits next to him with
a soda and nothing to eat. The movie is a horror film: its light on their faces tells us what is on screen
(calm blue -> ominous red with a heartbeat -> white jump-scare flash).
1 thing, 2 people. Structure R (new): an outside trigger keeps coming back (the movie's jump scares) and one of
them learns to use it against the other.  Ending: Nibbo wins.
  0. Nibbo's hand creeps into the bucket; Grumpo slaps it without looking away from the screen and moves the
     bucket to the far armrest.
  1. Nibbo's arm stretches behind Grumpo's back, steals ONE kernel... and the single crunch is deafening.
     Grumpo glares; Nibbo gulps, whistles. Grumpo puts the bucket on top of his head, out of reach.
  2. The screen turns red, a heartbeat: Grumpo trembles. Nibbo looks at the screen, at Grumpo... grins, stands
     on his seat with his mouth wide open. FLASH! Grumpo jumps out of his seat, the bucket flies, the popcorn
     rains down and Nibbo catches it like a machine gun. The empty bucket lands on Grumpo's head.
  3. Grumpo finds the LAST kernel. The screen turns red again: this time he braces, eyes shut... FLASH - he
     doesn't flinch, opens one eye, smug. But Nibbo has slipped into the row behind him with his soda: one ice
     cube onto Grumpo's head. Brrr - Grumpo jumps, the kernel flies, Nibbo catches it. Wink, slurp.
Hook: "Scary movie night:" / "POPCORN THIEF!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 19.0
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FLOOR = 1772.0
CUSH = 1655.0                  # seat cushion top line
GCX, NCX = 385.0, 715.0
GSY = 1560.0                   # Grumpo seated centre
NSY = 1584.0                   # Nibbo seated centre
NSTAND = (650.0, CUSH - NR + 6)   # Nibbo standing on his seat cushion
BEHIND = (545.0, 1404.0)       # Nibbo in the row behind
ARM_Y = 1590.0                 # armrest pad top
ARMS_X = (228.0, 550.0, 872.0)
BACK_TOP = 1488.0
LAP = (400.0, 1716.0)
LEFTREST = (178.0, 1528.0)
HEAD = (387.0, 1372.0)
INV_HEAD = (387.0, 1508.0)
CUP_REST = (550.0, 1532.0)

# ---------------------------------------------------------------- timeline
T_SLAP = 0.55
T_MOVE0, T_MOVE1 = 0.95, 1.3
T_ARM0, T_ARMR, T_PICK, T_RET1 = 2.0, 2.72, 2.85, 3.35
T_EAT, T_CRUNCH = 3.5, 3.8
T_GULP = 4.25
T_HAT0, T_HAT1 = 4.6, 5.15
T_RED0 = 5.7
T_NLOOK, T_NIDEA = 6.3, 6.6
T_NHOP0, T_NHOP1 = 6.9, 7.3
T_GAPE = 7.45
T_SCARE = 8.0
T_GLAND = 8.75
T_BLAND = 9.55
CATCH = [(8.45, 600), (8.75, 705), (9.05, 615), (9.3, 735), (9.6, 585), (9.85, 690), (10.1, 640)]
T_NBACK0, T_NBACK1 = 10.2, 10.55
T_UNC0, T_UNC1, T_LAPB = 10.6, 10.95, 11.15
T_NGULP, T_BURP = 11.0, 11.45
T_PEEK, T_FIND, T_RAISE = 11.75, 12.1, 12.35
T_RED2 = 12.6
T_CUP = 12.75
T_SNEAK0, T_SNEAK1 = 12.95, 13.55
T_BRACE = 12.95
T_SCARE2 = 14.1
T_ONEEYE, T_SMUG = 14.4, 14.6
T_EAT2 = 15.0
T_ICE0, T_DROP, T_ICEHIT = 14.95, 15.3, 15.58
T_JUMP2, T_KFLY, T_KCATCH, T_GLAND2 = 15.95, 16.0, 16.45, 16.7
T_WINK, T_SLURP0, T_SLURP1 = 17.35, 17.8, 18.6
T_DRIP = (17.55, 18.35)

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


def hop(t, t0, t1, h):
    p = seg(t, t0, t1)
    return 4 * h * p * (1 - p)


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def rv(dx, dy, ang):
    a = math.radians(ang)
    return dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


def arms_only(cx, cy, r, hands, col, w=12, sag=14):
    o = []
    for hp in hands:
        if hp is None:
            continue
        dx, dy = hp[0] - cx, hp[1] - cy
        d = math.hypot(dx, dy) + 1e-6
        sx, sy = cx + dx / d * r * 0.8, cy + dy / d * r * 0.8
        o.append(arm(sx, sy, hp[0], hp[1], col, w, sag if hp[1] > cy - 40 else -sag))
    return "".join(o)


def hands_only(hands, fill, hr=15):
    return "".join(hand(h[0], h[1], fill, hr) for h in hands if h is not None)


def path_pts(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return lerp(a[0], b[0], p), lerp(a[1], b[1], p)
    return keys[-1][1]


def arc_pt(a, b, p, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - 4 * h * p * (1 - p)


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.55" stop-color="#05030c" stop-opacity="0"/><stop offset="1" stop-color="#05030c" stop-opacity="0.62"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140f24"/><stop offset="1" stop-color="#241a36"/></linearGradient>'
    '<linearGradient id="beamg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.34"/><stop offset="0.45" stop-color="#ffffff" stop-opacity="0.1"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'
    '<linearGradient id="velvet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d93a4c"/><stop offset="1" stop-color="#a81c30"/></linearGradient>'
    '<linearGradient id="cushg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c42a3e"/><stop offset="1" stop-color="#8e1426"/></linearGradient>'
    '<linearGradient id="carpet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2140"/><stop offset="1" stop-color="#1c1530"/></linearGradient>'
    '<radialGradient id="screenglow" cx="0.5" cy="0.4" r="0.6"><stop offset="0" stop-color="#ffffff" stop-opacity="0.16"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="exitglow"><stop offset="0" stop-color="#5dff9a" stop-opacity="0.5"/><stop offset="1" stop-color="#5dff9a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="sconce"><stop offset="0" stop-color="#ffb35a" stop-opacity="0.55"/><stop offset="1" stop-color="#ffb35a" stop-opacity="0"/></radialGradient>'
)


# ---------------------------------------------------------------- screen light (what the movie is doing)
def mood(t):
    """(red 0..1, flash 0..1)"""
    red = 0.0
    if T_RED0 <= t < T_SCARE + 0.3:
        red = eio(seg(t, T_RED0, T_RED0 + 0.5)) * (1 - seg(t, T_SCARE + 0.05, T_SCARE + 0.3))
    if T_RED2 <= t < T_SCARE2 + 0.3:
        red = eio(seg(t, T_RED2, T_RED2 + 0.4)) * (1 - seg(t, T_SCARE2 + 0.05, T_SCARE2 + 0.3))
    fl = 0.0
    for ts in (T_SCARE, T_SCARE2):
        if ts <= t < ts + 0.5:
            k = t - ts
            fl = max(fl, (1 - k / 0.5) ** 1.6 * (1.0 if k > 0.04 else 0.7 + 7 * k))
    return red, fl


def beat(t):
    """heartbeat pulse 0..1 while red."""
    red, _ = mood(t)
    if red <= 0:
        return 0.0
    ph = (t * 1.35) % 1
    return red * (math.exp(-ph * 14) + 0.7 * math.exp(-max(0, ph - 0.22) * 14) * (ph > 0.22))


# ---------------------------------------------------------------- props
KERNEL_PTS = [(0, 0, 13), (-11, -5, 10), (10, -6, 10), (-4, -14, 9), (7, 8, 8)]


def kernel(x, y, s=1.0, rot=0.0, op=1.0):
    pts = KERNEL_PTS
    g = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.0f}) scale({s:.2f})" opacity="{op:.2f}">']
    g.append("".join(f'<circle cx="{dx}" cy="{dy}" r="{r+3}" fill="{OL}"/>' for dx, dy, r in pts))
    g.append("".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#fff3d2"/>' for dx, dy, r in pts))
    g.append('<circle cx="3" cy="2" r="5" fill="#ffd25a"/><circle cx="-6" cy="-9" r="3" fill="#ffffff"/></g>')
    return "".join(g)


HEAP = [(-58, -6, 1.0, 10), (-30, -18, 1.1, -20), (0, -24, 1.15, 30), (30, -18, 1.1, 0), (58, -6, 1.0, 40),
        (-44, -36, 1.0, 60), (-14, -44, 1.1, -40), (18, -42, 1.05, 15), (46, -32, 1.0, -10), (0, -60, 1.05, 70),
        (-28, -58, 0.95, 20), (28, -58, 0.95, -30)]


def bucket(x, y, rot=0.0, fill=1.0, s=1.0, tilt_look=False):
    """striped popcorn bucket; (x, y) = centre; top rim at y-75."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    # body (tapered)
    cid = f"bk{int(x*7+y*3) % 100000}"
    body = "M-86 -70 L86 -70 L62 78 Q 0 90 -62 78Z"
    o.append(f'<clipPath id="{cid}"><path d="{body}"/></clipPath>')
    o.append(f'<path d="{body}" fill="#ffffff"/>')
    stripes = "".join(f'<path d="M{-86+k*34.4:.1f} -70 L{-62+k*24.8:.1f} 90 L{-62+(k+0.5)*24.8:.1f} 90 L{-86+(k+0.5)*34.4:.1f} -70Z" fill="#e8243a"/>' for k in range(5))
    o.append(f'<g clip-path="url(#{cid})">{stripes}<rect x="-90" y="20" width="180" height="80" fill="#000" opacity="0.10"/></g>')
    # label: a big popped kernel icon
    o.append(f'<circle cx="0" cy="12" r="30" fill="#ffd23a" stroke="{OL}" stroke-width="5"/>' + kernel(0, 12, 1.25))
    o.append(f'<path d="{body}" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    if fill > 0.05:
        o.append("".join(kernel(dx, dy - 70, sc, r) for dx, dy, sc, r in HEAP[: int(round(len(HEAP) * fill))]))
    else:
        o.append(f'<ellipse cx="0" cy="-70" rx="82" ry="16" fill="#3a1018" stroke="{OL}" stroke-width="6"/>'
                 f'<ellipse cx="0" cy="-64" rx="66" ry="9" fill="#24080e"/>')
    o.append(f'<rect x="-92" y="-80" width="184" height="18" rx="9" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    o.append('</g>')
    return "".join(o)


def cup(x, y, s=1.0, rot=0.0, lid=True):
    """soda cup, centre (x, y), height ~110."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<path d="M-36 -46 L36 -46 L28 56 Q 0 62 -28 56Z" fill="#2f8fe8" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-33 -8 Q -12 -20 6 -8 T 34 -10 L31 14 Q 10 2 -6 14 T -31 12Z" fill="#ffffff" opacity="0.9"/>'
            f'<path d="M-24 -30 L-20 40" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.45"/>'
            + (f'<path d="M-42 -46 Q 0 -74 42 -46Z" fill="#e8eef6" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
               f'<path d="M6 -60 L22 -118 L40 -124" fill="none" stroke="{OL}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
               f'<path d="M6 -60 L22 -118 L40 -124" fill="none" stroke="#ff4a62" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' if lid else
               f'<ellipse cx="0" cy="-46" rx="36" ry="9" fill="#14406e" stroke="{OL}" stroke-width="5"/>')
            + '</g>')


def ice(x, y, s=1.0, rot=0.0, melt=0.0):
    k = s * (1 - 0.35 * melt)
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({k:.2f})">'
            f'<rect x="-22" y="-20" width="44" height="40" rx="10" fill="#c9f1ff" fill-opacity="0.92" stroke="#2a6a9a" stroke-width="5"/>'
            '<path d="M-12 -10 h14" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>'
            '<path d="M10 6 v6" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.7"/></g>')


def drop(x, y, op=1.0, s=1.0):
    if op <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            '<path d="M0 -16 Q 11 0 0 8 Q -11 0 0 -16Z" fill="#bfefff" stroke="#2a6a9a" stroke-width="3.5"/></g>')


# ---------------------------------------------------------------- environment
def back_wall(t):
    red, fl = mood(t)
    o = [f'<rect x="-400" y="300" width="1880" height="1600" fill="url(#wallg)"/>']
    # acoustic panels
    for row in range(3):
        for k in range(-1, 8):
            x = k * 170 - 40 + (row % 2) * 85
            y = 640 + row * 150
            o.append(f'<rect x="{x}" y="{y}" width="150" height="130" rx="18" fill="#2a2040" stroke="#120c1e" stroke-width="5"/>'
                     f'<path d="M{x+18} {y+20} h40" stroke="#3a2e56" stroke-width="7" stroke-linecap="round"/>')
    # projection booth window + lens
    o.append(f'<rect x="452" y="842" width="176" height="104" rx="12" fill="#0c0816" stroke="{OL}" stroke-width="7"/>')
    lens = mix_hex("#e8f4ff", "#ff6a6a", red)
    o.append(f'<rect x="466" y="856" width="148" height="76" rx="8" fill="#1d2440"/>'
             f'<circle cx="540" cy="894" r="26" fill="{lens}" stroke="#6a7aa8" stroke-width="6"/><circle cx="540" cy="894" r="12" fill="#ffffff"/>')
    # sconces + exit icons
    for x in (130, 950):
        o.append(f'<circle cx="{x}" cy="1010" r="90" fill="url(#sconce)"/><path d="M{x-24} 1000 h48 l-10 28 h-28z" fill="#ffb35a" stroke="{OL}" stroke-width="5"/>')
    for x in (40, 1040):
        o.append(f'<circle cx="{x}" cy="760" r="80" fill="url(#exitglow)"/><rect x="{x-46}" y="736" width="92" height="50" rx="8" fill="#16a85a" stroke="{OL}" stroke-width="5"/>'
                 f'<circle cx="{x-8}" cy="748" r="6" fill="#fff"/><path d="M{x-10} 756 l-6 14 M{x-10} 756 l10 8 l8 -4 M{x-8} 764 l-14 8 M{x-6} 764 l6 14 l10 2" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none"/>'
                 f'<path d="M{x+16} 762 h18 m-8 -8 l8 8 l-8 8" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(o)


def beam(t):
    red, fl = mood(t)
    col = mix_hex("#ffffff", "#ff4040", red)
    op = 0.75 + 0.15 * math.sin(t * 31) * math.sin(t * 7.3) + 0.6 * fl
    o = [f'<g opacity="{cl(op, 0, 1):.2f}">'
         f'<path d="M520 900 L560 900 L1500 2200 L-420 2200Z" fill="url(#beamg)"/>'
         f'<path d="M530 900 L550 900 L900 2200 L180 2200Z" fill="url(#beamg)"/>'
         f'<rect x="-420" y="880" width="1920" height="1400" fill="{col}" opacity="{0.04 + 0.08 * red:.2f}"/></g>']
    rnd = random.Random(7)
    for k in range(26):
        q = (t * rnd.uniform(0.03, 0.08) + rnd.random()) % 1
        y = 920 + q * 640
        spread = (y - 900) * 0.55
        x = 540 + rnd.uniform(-1, 1) * spread + 14 * math.sin(t * 0.9 + k)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(1.6, 3.6):.1f}" fill="#ffffff" opacity="{0.35 * (1 - q):.2f}"/>')
    return "".join(o)


def seat_back(x, top, w, col="url(#velvet)", dark=False, s=1.0):
    h = 210 * s
    o = [f'<path d="M{x-w/2:.1f} {top+h:.1f} V{top+34*s:.1f} Q {x-w/2:.1f} {top:.1f} {x-w/2+40*s:.1f} {top:.1f} H{x+w/2-40*s:.1f} Q {x+w/2:.1f} {top:.1f} {x+w/2:.1f} {top+34*s:.1f} V{top+h:.1f}Z" '
         f'fill="{col}" stroke="{OL}" stroke-width="{6 if not dark else 5}"/>']
    if not dark:
        for k in (-1, 0, 1):
            xx = x + k * w * 0.27
            o.append(f'<path d="M{xx:.1f} {top+30:.1f} V{top+h-8:.1f}" stroke="#8e1426" stroke-width="7" stroke-linecap="round" opacity="0.8"/>')
        o.append(f'<path d="M{x-w/2+28:.1f} {top+16:.1f} H{x+w/2-28:.1f}" stroke="#ff8a9a" stroke-width="8" stroke-linecap="round" opacity="0.6"/>')
    return "".join(o)


def back_rows(t):
    o = []
    rows = [(1110, [110, 400, 690, 980], "#2a0d18", 0.8), (1225, [255, 545, 835, -35, 1125], "#3d1020", 0.9),
            (1338, [-30, 255, 545, 835, 1110], "#5a1528", 1.0)]
    for top, xs, col, s in rows:
        for x in xs:
            o.append(seat_back(x, top, 262 * s, col, dark=True, s=s))
            o.append(f'<path d="M{x-262*s/2+26:.1f} {top+14:.1f} H{x+262*s/2-26:.1f}" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.12"/>')
        o.append(f'<rect x="-400" y="{top+150*s:.0f}" width="1880" height="30" fill="#120a1c"/>')
    return "".join(o)


def main_backs():
    o = [seat_back(GCX - 330, BACK_TOP, 290), seat_back(NCX + 330, BACK_TOP, 290),
         seat_back(GCX, BACK_TOP, 290), seat_back(NCX, BACK_TOP, 290)]
    return "".join(o)


def cushions():
    o = []
    for x in (GCX - 330, GCX, NCX, NCX + 330):
        o.append(f'<path d="M{x-142} {CUSH+8} Q {x-142} {CUSH-6} {x-122} {CUSH-6} H{x+122} Q {x+142} {CUSH-6} {x+142} {CUSH+8} V{CUSH+70} Q {x} {CUSH+92} {x-142} {CUSH+70}Z" '
                 f'fill="url(#cushg)" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M{x-120} {CUSH+10} H{x+120}" stroke="#ff8a9a" stroke-width="7" stroke-linecap="round" opacity="0.5"/>')
        o.append(f'<rect x="{x-110}" y="{CUSH+80}" width="220" height="{FLOOR-CUSH-80+4}" fill="#2a1424" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def armrests():
    o = []
    for x in ARMS_X:
        o.append(f'<rect x="{x-20}" y="{ARM_Y+10}" width="40" height="{FLOOR-ARM_Y-6}" fill="#2b2433" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{x-34}" y="{ARM_Y-8}" width="68" height="30" rx="14" fill="#3b3247" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M{x-22} {ARM_Y-1} h30" stroke="#6a5f80" stroke-width="5" stroke-linecap="round"/>')
    # cupholder ring on the middle armrest
    x = ARMS_X[1]
    o.append(f'<ellipse cx="{x}" cy="{ARM_Y-4}" rx="34" ry="10" fill="#141019" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


SPILL0 = [(120, 1830, 0.9, 20), (980, 1860, 0.85, -30), (760, 1905, 0.8, 60)]


def floor(t, spilled):
    o = [f'<rect x="-400" y="{FLOOR}" width="1880" height="700" fill="url(#carpet)"/>']
    rnd = random.Random(3)
    for k in range(60):
        x = rnd.uniform(-200, 1280)
        y = FLOOR + 30 + rnd.uniform(0, 430)
        o.append(f'<path d="M{x:.0f} {y:.0f} l10 -7 l10 7 l-10 7z" fill="#3a2c55" opacity="0.7"/>')
    # step edge with LED dots
    o.append(f'<rect x="-400" y="1955" width="1880" height="22" fill="#3b3247" stroke="{OL}" stroke-width="5"/>')
    for k in range(-4, 30):
        x = k * 52 + 10
        o.append(f'<circle cx="{x}" cy="1966" r="5" fill="#ffcf6a"/><circle cx="{x}" cy="1966" r="12" fill="#ffcf6a" opacity="0.2"/>')
    o.append(f'<rect x="-400" y="1977" width="1880" height="600" fill="#191226"/>')
    for x, y, s, r in SPILL0 + spilled:
        o.append(kernel(x, y, s, r))
    # a dropped ticket stub (no words)
    o.append(f'<g transform="translate(860 1880) rotate(-14)"><rect x="-44" y="-20" width="88" height="40" rx="5" fill="#ffd68a" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M14 -20 v40" stroke="{OL}" stroke-width="3" stroke-dasharray="5 5"/><circle cx="-16" cy="0" r="9" fill="#e8243a"/></g>')
    return "".join(o)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), chew=0.0):
    ink = INK
    base = "#9466e0"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    squeeze = f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_angry = f'<path d="M-74 -36 L -18 -10 M74 -36 L 18 -10" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
    brows_susp = f'<path d="M-76 -20 Q -44 -10 -14 -12 M12 -38 Q 42 -54 74 -36" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'

    def eyes(rx=21, ry=25, pr=8, dy=0):
        return (f'<ellipse cx="-38" cy="16" rx="{rx}" ry="{ry}" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="{rx}" ry="{ry}" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                f'<circle cx="{-36+lx*8:.1f}" cy="{18+dy+ly*9:.1f}" r="{pr}" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{18+dy+ly*9:.1f}" r="{pr}" fill="{ink}"/>')

    lids = f'<path d="M-62 16 h48 v-26 h-48z M14 16 h48 v-26 h-48z" fill="{base}"/><path d="M-60 14 h44 M16 14 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
    if kind == "watch":
        c = chew
        o.append(eyes() + brows_flat + f'<path d="M-28 {70+c*4:.1f} q28 {-12+c*14:.1f} 56 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
        if c > 0.05:
            o.append(f'<ellipse cx="-62" cy="62" rx="{14+6*c:.1f}" ry="{10+4*c:.1f}" fill="#a67ef0" opacity="0.8"/>')
    elif kind == "glare":
        o.append(eyes(pr=9) + lids + brows_angry + f'<path d="M-34 78 q34 -26 68 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "susp":
        o.append(eyes(pr=9) + f'<path d="M-62 16 h48 v-22 h-48z" fill="{base}"/><path d="M-60 12 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 + brows_susp + f'<path d="M-26 74 h52" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "smug":
        o.append(eyes(pr=9) + lids + brows_flat + f'<path d="M-30 66 q34 22 64 -10" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "taunt":
        o.append(eyes(pr=9) + lids + brows_angry + f'<path d="M-40 58 q40 34 80 0z" fill="#fff" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M-30 64 v14 M-10 66 v20 M10 66 v20 M30 64 v14" stroke="{ink}" stroke-width="3"/>')
    elif kind == "scared":
        w = 3 * math.sin(t * 40)
        o.append(eyes(24, 29, 6) + brows_up + f'<path d="M-34 {74+w:.1f} q8 -8 17 0 t17 0 t17 0 t17 0" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>')
    elif kind == "yelp":
        o.append(eyes(25, 30, 6) + f'<path d="M-72 -46 Q -44 -66 -16 -50 M72 -46 Q 44 -66 16 -50" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="80" rx="30" ry="36" fill="#4a0a14" stroke="{ink}" stroke-width="8"/><ellipse cx="0" cy="96" rx="16" ry="10" fill="#ff7a9a"/>')
    elif kind == "dazed":
        o.append(eyes(22, 27, 7) + brows_up + f'<ellipse cx="0" cy="76" rx="12" ry="14" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "blind":
        o.append(cover + f'<path d="M-34 80 q34 -26 68 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "brace":
        o.append(cover + squeeze + brows_angry + f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "oneeye":
        o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M-58 4 l30 12 l-30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<circle cx="{36+lx*8:.1f}" cy="{20+ly*8:.1f}" r="9" fill="{ink}"/>'
                 f'<path d="M14 16 h48 v-18 h-48z" fill="{base}"/><path d="M16 4 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-74 -36 L -18 -10 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 66 q34 22 64 -10" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "open":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>' + brows_flat +
                 f'<ellipse cx="0" cy="78" rx="26" ry="{18+10*chew:.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>')
    elif kind == "shiver":
        j = 4 * math.sin(t * 90)
        o.append(eyes(24, 29, 5) + brows_up + f'<rect x="-40" y="{58+j:.1f}" width="80" height="30" rx="10" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 {73+j:.1f} h72 M-12 {60+j:.1f} v26 M12 {60+j:.1f} v26" stroke="{ink}" stroke-width="4"/>')
    elif kind == "flat":
        o.append(eyes(pr=8, dy=2) + lids + brows_flat + f'<path d="M-24 74 h48" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0), cheek=0.0):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    big = (f'<ellipse cx="{-14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/>'
           f'<circle cx="{-12+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/>')
    half = (f'<ellipse cx="{-14+lx*3:.1f}" cy="-2" rx="6" ry="6" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="-2" rx="6" ry="6" fill="{d}"/>'
            f'<path d="M-22 -5 h16 M6 -5 h16" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    calm = f'<path d="M-21 -5 q7 7 14 0 M7 -5 q7 7 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    squeeze = f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    up_b = f'<path d="M-24 -20 q7 -5 14 -2 M24 -20 q-7 -5 -14 -2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'

    def puff(k):
        rr = 9 + 10 * k
        return (f'<circle cx="-27" cy="12" r="{rr:.1f}" fill="#ffd23c" stroke="#3d2a12" stroke-width="2.5"/><circle cx="27" cy="12" r="{rr:.1f}" fill="#ffd23c" stroke="#3d2a12" stroke-width="2.5"/>'
                f'<ellipse cx="-27" cy="14" rx="{rr*0.6:.1f}" ry="{rr*0.35:.1f}" fill="#ff7fa0" opacity="0.6"/><ellipse cx="27" cy="14" rx="{rr*0.6:.1f}" ry="{rr*0.35:.1f}" fill="#ff7fa0" opacity="0.6"/>')
    if kind == "happy":
        o.append(eyes + cheeks + f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "watch":
        o.append(eyes + cheeks + f'<path d="M-6 13 q6 4 12 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(half + det_b + cheeks + f'<path d="M-10 10 q12 10 22 -2" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "pain":
        o.append(squeeze + cheeks + up_b + f'<path d="M-10 15 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "blow":
        o.append(calm + cheeks + up_b + f'<ellipse cx="8" cy="14" rx="5" ry="5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "innocent":
        o.append(calm + cheeks + up_b + f'<ellipse cx="6" cy="14" rx="5" ry="5.5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "careful":
        o.append(squeeze + up_b + puff(cheek) + f'<path d="M-4 16 h8" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "frozen":
        o.append(big + up_b + puff(cheek) + f'<path d="M-4 18 h8" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sulk":
        o.append(eyes + det_b + cheeks + f'<path d="M-8 18 q8 -6 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wow":
        o.append(big + cheeks + f'<ellipse cx="0" cy="20" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "gape":
        o.append(big + up_b + cheeks + f'<ellipse cx="0" cy="18" rx="15" ry="17" fill="#7a2a1a" stroke="{d}" stroke-width="4"/><ellipse cx="0" cy="26" rx="8" ry="5" fill="#ff7a9a"/>')
    elif kind == "chomp":
        o.append(closed + puff(cheek) + f'<path d="M-6 18 q6 4 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(closed + cheeks + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="{-12+lx*3:.1f}" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>' + cheeks +
                 f'<path d="M-10 10 q12 12 22 -2" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "slurp":
        o.append(calm + cheeks + f'<ellipse cx="2" cy="14" rx="4" ry="4" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def sweat(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    yy = y + 40 * p
    return (f'<g transform="translate({x:.1f} {yy:.1f}) scale({s:.2f})" opacity="{1 - max(0, p-0.7)/0.3:.2f}">'
            '<path d="M0 -22 Q 14 0 0 10 Q -14 0 0 -22Z" fill="#bfefff" stroke="#3a6a8a" stroke-width="4"/>'
            '<ellipse cx="-3" cy="0" rx="3" ry="5" fill="#fff"/></g>')


def bolt(x0, y0, x1, y1, p, t):
    if p <= 0 or p >= 1:
        return ""
    pts = []
    n = 7
    for k in range(n + 1):
        q = k / n
        x = lerp(x0, x1, q)
        y = lerp(y0, y1, q) + (0 if k in (0, n) else (18 if k % 2 else -18) * (1 + 0.3 * math.sin(t * 50 + k)))
        pts.append(f"{x:.1f},{y:.1f}")
    op = 1 if p < 0.8 else (1 - p) / 0.2
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="{OL}" stroke-width="16" stroke-linejoin="round" opacity="{op:.2f}"/>'
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="#fff27a" stroke-width="8" stroke-linejoin="round" opacity="{op:.2f}"/>')


def burst_lines(x, y, p, r0=60, r1=150, n=10, col="#ffffff", w=8):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.radians(k * 360 / n + 9)
        ra = r0 + (r1 - r0) * eout(p) * 0.4
        rb = r0 + (r1 - r0) * eout(p)
        o.append(f'<line x1="{x+ra*math.cos(a):.1f}" y1="{y+ra*math.sin(a):.1f}" x2="{x+rb*math.cos(a):.1f}" y2="{y+rb*math.sin(a):.1f}" '
                 f'stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round" opacity="{1-p:.2f}"/>'
                 f'<line x1="{x+ra*math.cos(a):.1f}" y1="{y+ra*math.sin(a):.1f}" x2="{x+rb*math.cos(a):.1f}" y2="{y+rb*math.sin(a):.1f}" '
                 f'stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


def puff_lines(x, y, p, ang=200):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(3):
        a = math.radians(ang + (k - 1) * 22)
        d0 = 10 + 50 * p
        o.append(f'<path d="M{x+d0*math.cos(a):.1f} {y+d0*math.sin(a):.1f} l{24*math.cos(a):.1f} {24*math.sin(a):.1f}" stroke="#dff6ff" stroke-width="6" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


def stars_ring(x, y, t, r=70):
    return "".join(star_twinkle(x + r * math.cos(t * 6 + k * 2.1), y + 16 * math.sin(t * 6 + k * 2.1), 0.5) for k in range(3))


def burp_cloud(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k, (dx, dy, r) in enumerate([(0, 0, 20), (22, -14, 16), (40, -34, 12)]):
        q = cl(p * 1.4 - k * 0.15)
        if q <= 0:
            continue
        o.append(f'<circle cx="{x+dx*(0.5+q):.1f}" cy="{y+dy*(0.5+q)-30*p:.1f}" r="{r*(0.6+0.6*q):.1f}" fill="#e8f0c8" stroke="#8a9a5a" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- bucket state
def b_state(t, g):
    """dict(x, y, rot, fill, where) where in {lap, rest, head, fly, cap}."""
    st = dict(x=LAP[0], y=LAP[1], rot=0.0, fill=1.0, where="lap")
    if t < T_MOVE0:
        return st
    if t < T_MOVE1:
        p = eio(seg(t, T_MOVE0, T_MOVE1))
        x, y = arc_pt(LAP, LEFTREST, p, 90)
        return dict(x=x, y=y, rot=-14 * math.sin(math.pi * p), fill=1.0, where="lap")
    if t < T_HAT0:
        st.update(x=LEFTREST[0], y=LEFTREST[1], where="rest")
        if T_PICK - 0.1 <= t < T_PICK + 0.15:
            st["rot"] = 3 * math.sin((t - T_PICK) * 60)
        return st
    if t < T_HAT1:
        p = eio(seg(t, T_HAT0, T_HAT1))
        x, y = arc_pt(LEFTREST, HEAD, p, 120)
        return dict(x=x, y=y, rot=10 * math.sin(math.pi * p), fill=1.0, where="head")
    if t < T_SCARE:
        return dict(x=HEAD[0] + (g["x"] - GCX), y=HEAD[1] + (g["y"] - GSY), rot=g["rot"] * 0.5, fill=1.0, where="head")
    if t < T_BLAND:
        p = seg(t, T_SCARE, T_BLAND)
        tp = 0.32                               # apex at 32 %
        if p < tp:
            y = lerp(HEAD[1], 980, eout(p / tp))
        else:
            y = lerp(980, INV_HEAD[1], ein((p - tp) / (1 - tp)) ** 0.75)
        x = HEAD[0] + 58 * math.sin(math.pi * p)
        rot = 540 * eio(p)
        return dict(x=x, y=y, rot=rot, fill=1.0 if t < T_SCARE + 0.1 else 0.0, where="fly")
    if t < T_UNC0:
        b = 18 * math.exp(-(t - T_BLAND) * 9) * abs(math.sin((t - T_BLAND) * 22))
        return dict(x=INV_HEAD[0] + (g["x"] - GCX), y=INV_HEAD[1] + (g["y"] - GSY) - b, rot=180 + 4 * math.sin(t * 3), fill=0.0, where="cap")
    if t < T_UNC1:
        p = eio(seg(t, T_UNC0, T_UNC1))
        return dict(x=INV_HEAD[0], y=lerp(INV_HEAD[1], 1390, p), rot=180, fill=0.0, where="head")
    if t < T_LAPB:
        p = eio(seg(t, T_UNC1, T_LAPB))
        return dict(x=lerp(INV_HEAD[0], LAP[0], p), y=lerp(1390, LAP[1], p), rot=180 + 180 * p, fill=0.0, where="lap")
    if T_PEEK <= t < T_RAISE:
        p = seg(t, T_PEEK, T_PEEK + 0.25) * (1 - seg(t, T_FIND + 0.05, T_RAISE))
        sh = 6 * math.sin((t - T_FIND + 0.15) * 50) if T_FIND - 0.15 <= t < T_FIND else 0
        return dict(x=LAP[0] - 10 * p + sh, y=LAP[1] - 50 * p, rot=-34 * p, fill=0.0, where="lap")
    return dict(x=LAP[0], y=LAP[1], rot=0.0, fill=0.0, where="lap")


# ---------------------------------------------------------------- Grumpo state
def g_munch_hand(t, src, mouth, t0, per=0.8):
    q = ((t - t0) / per) % 1
    if q < 0.45:
        p = eio(q / 0.45)
        return lerp(src[0], mouth[0], p), lerp(src[1], mouth[1], p) - 40 * math.sin(math.pi * p), p > 0.15
    p = eio((q - 0.45) / 0.55)
    return lerp(mouth[0], src[0], p), lerp(mouth[1], src[1], p) - 30 * math.sin(math.pi * p), False


def g_state(t):
    g = dict(x=GCX, y=GSY, rot=0.0, sx=1.0, sy=1.0, face="watch", look=(0, -0.3), chew=0.0,
             hands=[(333, 1664), (467, 1664)], kernel=None, munch=None, ice=None, stars=False, frost=0.0)
    mouth = (GCX + 6, GSY + 60)
    if t < T_SLAP:
        hx, hy, k = g_munch_hand(t, (435, 1628), (407, 1622), -0.2, 0.75)
        g["hands"] = [(333, 1664), (hx, hy)]
        g["munch"] = (hx, hy - 10) if k else None
        g["chew"] = 0.5 + 0.5 * math.sin(t * 22)
    elif t < T_MOVE0:
        p = seg(t, T_SLAP - 0.08, T_SLAP)
        q = seg(t, T_SLAP + 0.1, T_SLAP + 0.35)
        g["hands"] = [(333, 1664), (lerp(lerp(435, 485, p), 467, q), lerp(lerp(1628, 1652, p), 1664, q))]
        g["chew"] = 0.5 + 0.5 * math.sin(t * 22)
    elif t < T_MOVE1:
        b = b_state(t, g)
        g["hands"] = [(b["x"] - 82, b["y"] - 10), (b["x"] + 82, b["y"] - 10)]
        g["look"] = (0.3, -0.2)
    elif t < 1.9:
        g["face"], g["look"] = "glare", (1, 0)
        g["hands"] = [(LEFTREST[0] + 30, LEFTREST[1] + 20), (467, 1664)]
    elif t < T_CRUNCH:
        # munching from the armrest bucket with the left hand (pauses at the mouth while Nibbo steals)
        if 2.45 <= t < 3.05:
            hx, hy, k = mouth[0] - 50, mouth[1] - 2, True
            g["chew"] = 0.5 + 0.5 * math.sin(t * 20)
        else:
            hx, hy, k = g_munch_hand(t, (LEFTREST[0] + 8, LEFTREST[1] - 70), (mouth[0] - 50, mouth[1] - 2), 1.95, 0.5)
            g["chew"] = 0.5 + 0.5 * math.sin(t * 22)
        g["hands"] = [(hx, hy), (467, 1664)]
        g["munch"] = (hx + 8, hy - 12) if k else None
    elif t < T_HAT0:
        p = seg(t, T_CRUNCH + 0.05, T_CRUNCH + 0.35)
        g["face"] = "susp" if t >= T_CRUNCH + 0.12 else "watch"
        g["look"] = (p, -0.3 * (1 - p))
        g["rot"] = 4 * eio(p)
        g["hands"] = [(mouth[0] - 60, mouth[1] + 10), (467, 1664)]
    elif t < T_HAT1 + 0.05:
        b = b_state(t, g)
        g["face"] = "smug"
        g["look"] = (0, -0.6)
        g["hands"] = [(b["x"] - 80, b["y"] + 30), (b["x"] + 80, b["y"] + 30)]
    elif t < T_RED0 + 0.2:
        g["face"], g["look"] = "smug", (0.2, -0.3)
        p = seg(t, T_HAT1 + 0.05, T_HAT1 + 0.3)
        g["hands"] = [(lerp(315, 340, p), lerp(1400, 1652, p)), (lerp(450, 404, p), lerp(1400, 1660, p))]
    elif t < T_SCARE:
        g["face"], g["look"] = "scared", (0, -0.5)
        j = 2.5 * math.sin(t * 75) * seg(t, T_RED0 + 0.2, T_RED0 + 0.6)
        g["x"] += j
        g["rot"] = 1.2 * math.sin(t * 61)
        g["sy"] = 1 - 0.04 * beat(t)
        g["sx"] = 1 + 0.03 * beat(t)
        g["hands"] = [(ARMS_X[0] + 14, ARM_Y + 4), (ARMS_X[1] - 14, ARM_Y + 4)]
    elif t < T_BLAND:
        y = GSY - hop(t, T_SCARE, T_GLAND, 315)
        g["y"] = y
        g["face"] = "yelp" if t < T_GLAND else "dazed"
        g["look"] = (0, -1) if t >= T_GLAND else (0, -0.6)
        if t < T_GLAND:
            w = 30 * math.sin(t * 40)
            g["hands"] = [(GCX - 150, y - 110 + w), (GCX + 150, y - 110 - w)]
            g["sx"], g["sy"] = (0.88, 1.14) if t < T_SCARE + 0.5 else (1.0, 1.0)
        else:
            g["sx"], g["sy"] = squash(t, T_GLAND, 0.3, 0.26)
            g["hands"] = [(273, 1630), (499, 1630)]
    elif t < T_UNC0:
        g["face"] = "blind"
        w = 10 * math.sin(t * 9)
        g["hands"] = [(283, 1540 + w), (491, 1540 - w)]
        g["sx"], g["sy"] = squash(t, T_BLAND, 0.25, 0.12)
    elif t < T_LAPB:
        b = b_state(t, g)
        g["face"] = "glare" if t >= T_UNC1 else "flat"
        g["look"] = (1, 0)
        g["hands"] = [(b["x"] - 84, b["y"] + 20 if b["rot"] > 90 else b["y"] - 10), (b["x"] + 84, b["y"] + 20 if b["rot"] > 90 else b["y"] - 10)]
    elif t < T_PEEK:
        g["face"], g["look"] = "glare", (1, 0)
        g["hands"] = [(321, 1690), (485, 1690)]
    elif t < T_RAISE:
        b = b_state(t, g)
        g["face"] = "susp" if t < T_FIND else "watch"
        g["look"] = (0.2, 1) if t < T_FIND else (0.5, 0.6)
        g["hands"] = [(b["x"] - 80, b["y"] - 6), (lerp(b["x"] + 70, 477, seg(t, T_FIND - 0.15, T_FIND)), lerp(b["y"] + 40, 1640, seg(t, T_FIND - 0.15, T_FIND)))]
        if t >= T_FIND:
            g["kernel"] = (g["hands"][1][0], g["hands"][1][1] - 16)
    elif t < T_RED2 + 0.3:
        p = eio(seg(t, T_RAISE, T_RAISE + 0.25))
        g["face"], g["look"] = "taunt", (1, -0.2)
        g["hands"] = [(321, 1690), (lerp(477, 535, p), lerp(1640, 1470, p))]
        g["kernel"] = (g["hands"][1][0], g["hands"][1][1] - 18)
        if t >= T_RED2 + 0.05:
            g["face"], g["look"] = "scared", (0, -0.5)
    elif t < T_ONEEYE:
        p = eio(seg(t, T_RED2 + 0.3, T_RED2 + 0.5))
        g["face"] = "brace"
        tr = 2.5 * math.sin(t * 80) * (1 if t < T_SCARE2 + 0.1 else 0.3)
        g["x"] += tr
        g["hands"] = [(321, 1690), (lerp(535, 461, p), lerp(1470, 1610, p))]
        g["kernel"] = (g["hands"][1][0], g["hands"][1][1] - 14)
        g["sx"], g["sy"] = squash(t, T_SCARE2, 0.2, 0.08)
    elif t < T_ICEHIT:
        p = eio(seg(t, T_SMUG, T_SMUG + 0.25))
        q = eio(seg(t, T_EAT2, T_ICEHIT - 0.05))
        g["face"] = "oneeye" if t < T_SMUG + 0.1 else ("smug" if t < T_EAT2 + 0.1 else "open")
        g["look"] = (0.5, -0.4)
        g["chew"] = q
        g["rot"] = -5 * p
        hx = lerp(lerp(461, 515, p), GCX + 20, q)
        hy = lerp(lerp(1610, 1490, p), GSY + 40, q)
        g["hands"] = [(321, 1690), (hx, hy)]
        g["kernel"] = (hx, hy - 16)
    elif t < T_GLAND2 + 0.01:
        k = seg(t, T_ICEHIT, T_ICEHIT + 0.12)
        g["frost"] = 1 - seg(t, T_JUMP2 + 0.3, T_GLAND2)
        if t < T_JUMP2:
            g["face"] = "shiver"
            g["x"] += 3.5 * math.sin(t * 95)
            g["sx"], g["sy"] = 1 - 0.05 * k, 1 + 0.03 * k
            g["hands"] = [(315, 1640), (GCX + 40, GSY + 34)]
            g["kernel"] = (GCX + 40, GSY + 18)
        else:
            y = GSY - hop(t, T_JUMP2, T_GLAND2, 210)
            g["y"] = y
            g["face"] = "yelp"
            w = 26 * math.sin(t * 40)
            g["hands"] = [(GCX - 150, y - 100 + w), (GCX + 150, y - 100 - w)]
            g["sx"], g["sy"] = 0.9, 1.12
            if t < T_KFLY:
                g["kernel"] = (GCX + 40, y + 18)
    else:
        g["face"] = "flat"
        g["look"] = (0, -1) if t < 17.9 else (0.4, -0.6)
        g["sx"], g["sy"] = squash(t, T_GLAND2, 0.32, 0.3)
        g["y"] = GSY + 10
        g["hands"] = [(321, 1690), (485, 1690)]
    if T_ICEHIT <= t:
        g["ice"] = True
    return g


# ---------------------------------------------------------------- Nibbo state
def n_catch_x(t):
    keys = [(T_GAPE, NSTAND[0])] + [(tc, xc) for tc, xc in CATCH]
    for (t0, x0), (t1, x1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            p = seg(t, t0, t1)
            return lerp(x0, x1, eio(p)), 46 * 4 * p * (1 - p)
    return keys[-1][1], 0.0


def caught(t):
    return sum(1 for tc, _ in CATCH if t >= tc)


def n_state(t):
    n = dict(x=NCX, y=NSY, rot=0.0, sx=1.0, sy=1.0, face="watch", look=(0, -0.6), cheek=0.0,
             hands=[(647, 1670), (783, 1670)], layer="seat", stretch=None, kern=None, cup=None, ice=None)
    if t < T_SLAP:
        n["face"], n["look"] = "sly", (-1, 0.4)
        n["rot"] = -6
        n["hands"] = [(445, 1622), (785, 1670)]
    elif t < T_MOVE1:
        p = eout(seg(t, T_SLAP, T_SLAP + 0.2))
        q = seg(t, 0.8, 1.25)
        n["face"] = "pain" if t < 0.8 else "blow"
        n["look"] = (-0.5, 0)
        hx, hy = lerp(445, 653, p), lerp(1622, 1572, p)
        if t >= 0.8:
            hx, hy = 675 + 4 * math.sin(t * 30), 1588
        n["hands"] = [(hx, hy), (785, 1670)]
        n["rot"] = -6 * (1 - p)
    elif t < 1.9:
        n["face"], n["look"] = "innocent", (0, 0)
        n["hands"] = [(653, 1668), (781, 1668)]
    elif t < T_RET1 + 0.05:
        n["face"], n["look"] = "sly", (-1, 0.2)
        n["rot"] = -10 * seg(t, 1.9, 2.1)
        if t < T_ARMR:
            p = eio(seg(t, T_ARM0, T_ARMR))
        elif t < T_PICK + 0.1:
            p = 1.0
        else:
            p = 1 - eio(seg(t, T_PICK + 0.1, T_RET1))
        n["stretch"] = p
        n["hands"] = [None, (783, 1668)]
    elif t < T_CRUNCH:
        n["rot"] = -4
        p = eio(seg(t, T_RET1, T_EAT))
        n["hands"] = [(lerp(625, 697, p), lerp(1560, 1606, p)), (783, 1668)]
        n["kern"] = (n["hands"][0][0], n["hands"][0][1] - 12) if t < T_EAT + 0.02 else None
        n["face"] = "sly" if t < T_EAT else "careful"
        n["cheek"] = 0.3
    elif t < T_HAT0:
        n["face"] = "frozen" if t < T_GULP else "innocent"
        n["cheek"] = 0.5 if t < T_GULP else 0
        n["look"] = (-0.6, 0)
        n["sx"], n["sy"] = squash(t, T_GULP, 0.25, 0.1)
        n["hands"] = [(653, 1668), (781, 1668)]
    elif t < T_NLOOK:
        n["face"] = "sulk"
        n["look"] = (-0.8, -0.8) if t < 5.6 else (0, -0.4)
        n["hands"] = [(653, 1668), (781, 1668)]
    elif t < T_NHOP0:
        n["face"] = "watch" if t < T_NIDEA else "sly"
        n["look"] = (-1, 0) if t < T_NIDEA else (-1, -0.3)
        n["hands"] = [(653, 1668), (781, 1668)]
        if t >= T_NIDEA:
            n["hands"] = [(669, 1600), (761, 1600)]       # rubbing hands
            n["hands"][0] = (675 + 8 * math.sin(t * 30), 1602)
            n["hands"][1] = (755 - 8 * math.sin(t * 30), 1602)
    elif t < T_NHOP1:
        p = seg(t, T_NHOP0, T_NHOP1)
        n["x"], n["y"] = lerp(NCX, NSTAND[0], p), lerp(NSY, NSTAND[1], p) - hop(t, T_NHOP0, T_NHOP1, 110)
        n["face"] = "sly"
        n["layer"] = "stand"
        n["hands"] = [(n["x"] - 120, n["y"] - 30), (n["x"] + 120, n["y"] - 30)]
    elif t < T_NBACK0:
        x, h = n_catch_x(t)
        if t < T_GAPE:
            x, h = NSTAND[0], 0
        n["x"], n["y"] = x, NSTAND[1] - h
        k = caught(t)
        n["sx"], n["sy"] = 1 + 0.045 * k, 1 - 0.012 * k
        last = max([tc for tc, _ in CATCH if tc <= t], default=-9)
        n["face"] = "sly" if t < T_GAPE else ("chomp" if t - last < 0.12 else "gape")
        n["cheek"] = 0.25 + 0.1 * k
        n["look"] = (-0.4, -1)
        n["rot"] = -8 if t < 8.3 else 6 * math.sin(t * 9)
        n["layer"] = "stand"
        n["hands"] = [(n["x"] - 128, n["y"] - 10 + 16 * math.sin(t * 14)), (n["x"] + 128, n["y"] - 10 - 16 * math.sin(t * 14))]
        if T_NHOP1 <= t < T_NHOP1 + 0.2:
            n["sx"], n["sy"] = squash(t, T_NHOP1, 0.2, 0.15)
    elif t < T_NGULP:
        p = seg(t, T_NBACK0, T_NBACK1)
        x0 = CATCH[-1][1]
        n["x"], n["y"] = lerp(x0, NCX, p), lerp(NSTAND[1], NSY, p) - hop(t, T_NBACK0, T_NBACK1, 70)
        k = len(CATCH)
        n["sx"], n["sy"] = 1 + 0.045 * k, 1 - 0.012 * k
        n["face"], n["cheek"] = "chomp", 1.0
        n["layer"] = "stand" if p < 0.7 else "seat"
        n["hands"] = [(n["x"] - 126, n["y"] + 40), (n["x"] + 126, n["y"] + 40)]
    elif t < T_SNEAK0:
        k = len(CATCH)
        p = eio(seg(t, T_NGULP, T_NGULP + 0.15))
        n["sx"], n["sy"] = lerp(1 + 0.045 * k, 1.0, p), lerp(1 - 0.012 * k, 1.0, p)
        if T_NGULP + 0.15 <= t < T_NGULP + 0.45:
            n["sx"], n["sy"] = squash(t, T_NGULP + 0.15, 0.3, 0.12)
        n["face"] = "chomp" if t < T_NGULP + 0.1 else ("laugh" if t < T_FIND else ("wow" if t < T_RED2 else "sly"))
        n["cheek"] = 1.0
        n["look"] = (-1, 0.3)
        n["hands"] = [(653, 1668), (781, 1668)]
        if t >= T_BURP - 0.05 and t < T_BURP + 0.4:
            n["hands"] = [(700, 1610), (781, 1668)]
        if t >= T_CUP:
            p2 = eio(seg(t, T_CUP, T_CUP + 0.15))
            n["hands"] = [(lerp(653, CUP_REST[0] + 34, p2), lerp(1668, CUP_REST[1] + 10, p2)), (781, 1668)]
            n["cup"] = (CUP_REST[0], CUP_REST[1] - 12 * p2)
    elif t < T_SNEAK1:
        p = seg(t, T_SNEAK0, T_SNEAK1)
        x, y = lerp(NCX, BEHIND[0], p), lerp(NSY, BEHIND[1], p) - hop(t, T_SNEAK0, T_SNEAK1, 210)
        n["x"], n["y"] = x, y
        n["face"] = "sly"
        n["look"] = (-1, 0.4)
        n["layer"] = "stand" if p < 0.55 else "behind"
        n["hands"] = [(x - 110, y - 40), (x + 112, y - 10)]
        n["cup"] = (x + 128, y - 30)
        n["sx"], n["sy"] = (0.92, 1.08)
    else:
        n["layer"] = "behind"
        bx, by = BEHIND
        lean = eio(seg(t, T_JUMP2, T_KCATCH - 0.05)) * (1 - eio(seg(t, T_KCATCH + 0.2, T_KCATCH + 0.6)))
        n["x"], n["y"] = bx - 26 * lean, by - 18 * lean
        n["rot"] = -10 * lean
        n["face"] = "sly"
        n["look"] = (-1, 0.6)
        n["cup"] = (n["x"] + 128, n["y"] - 70)
        n["hands"] = [(n["x"] - 92, n["y"] + 70), (n["x"] + 112, n["y"] - 52)]
        if T_SNEAK1 <= t < T_SNEAK1 + 0.2:
            n["sx"], n["sy"] = squash(t, T_SNEAK1, 0.2, 0.12)
        if T_ICE0 <= t < T_DROP + 0.2:
            p = eio(seg(t, T_ICE0, T_ICE0 + 0.25))
            q = eio(seg(t, T_ICE0 + 0.25, T_DROP))
            hx = lerp(lerp(n["x"] - 92, n["x"] + 112, p), 467, q)
            hy = lerp(lerp(n["y"] + 70, n["y"] - 118, p), 1352, q)
            n["hands"][0] = (hx, hy)
            if t < T_DROP:
                n["ice"] = (hx, hy + 16)
        if T_JUMP2 <= t < T_KCATCH + 0.12:
            n["face"] = "gape"
            n["look"] = (-1, -0.6)
        elif T_KCATCH + 0.12 <= t < T_WINK:
            n["face"], n["cheek"] = "chomp", 0.35
            n["sy"] = 1 + 0.03 * math.sin((t - T_KCATCH) * 26)
        elif T_WINK <= t < T_SLURP0:
            n["face"], n["look"] = "wink", (0, 0)
        elif t >= T_SLURP0:
            p = eio(seg(t, T_SLURP0, T_SLURP0 + 0.2))
            n["face"] = "slurp" if t < T_SLURP1 else "happy"
            n["look"] = (0, 0)
            n["cup"] = (lerp(n["x"] + 128, n["x"] + 70, p), lerp(n["y"] - 70, n["y"] - 4, p))
            n["hands"][1] = (n["cup"][0] + 30, n["cup"][1] + 18)
    return n


# ---------------------------------------------------------------- flying kernels
def _build_kernels():
    rnd = random.Random(42)
    ks = []
    for i, (tc, xc) in enumerate(CATCH):
        t0 = T_SCARE + 0.12 + i * 0.045
        ks.append(dict(t0=t0, t1=tc, end=(xc, NSTAND[1] - 2), h=rnd.uniform(160, 260), catch=True, rot=rnd.uniform(-200, 200)))
    lands = [(140, 1810), (230, 1850), (300, 1795), (470, 1830), (520, 1905), (890, 1800), (960, 1890), (60, 1900),
             (800, 1850), (420, 1930), (250, 1650), (1010, 1650), (160, 1585), (930, 1585), (700, 1930), (590, 1800),
             (360, 1880), (1050, 1820), (-20, 1840), (650, 1880)]
    for i, (x, y) in enumerate(lands):
        t0 = T_SCARE + 0.1 + rnd.uniform(0, 0.32)
        ks.append(dict(t0=t0, t1=t0 + rnd.uniform(0.9, 1.6), end=(x, y), h=rnd.uniform(200, 380), catch=False, rot=rnd.uniform(-300, 300)))
    return ks


KERNELS = _build_kernels()


def kernel_layer(t, g):
    out, spilled = [], []
    for k in KERNELS:
        if t < k["t0"]:
            continue
        if not k.get("start"):
            b = b_state(k["t0"], g_state(k["t0"]))
            mx, my = rv(0, -80, b["rot"])
            k["start"] = (b["x"] + mx, b["y"] + my)
        if t >= k["t1"]:
            if not k["catch"]:
                spilled.append((k["end"][0], k["end"][1], 0.95, k["rot"]))
            continue
        p = seg(t, k["t0"], k["t1"])
        x = lerp(k["start"][0], k["end"][0], p)
        y = lerp(k["start"][1], k["end"][1], p) - 4 * k["h"] * p * (1 - p)
        out.append(kernel(x, y, 1.0, k["rot"] * p))
    return "".join(out), spilled


# ---------------------------------------------------------------- characters
def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    o = []
    o.append(grumpo(ctx, x, y, GS, "none", 0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["chew"]))
    if g["frost"] > 0:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{GR*1.0:.1f}" fill="#9fdcff" opacity="{0.38*g["frost"]:.2f}"/>')
        for k in range(6):
            a = math.radians(k * 60 + 15)
            cx, cy = x + GR * 0.78 * math.cos(a), y + GR * 0.78 * math.sin(a)
            o.append(f'<path d="M{cx-12:.1f} {cy:.1f} h24 M{cx:.1f} {cy-12:.1f} v24 M{cx-8:.1f} {cy-8:.1f} l16 16 M{cx+8:.1f} {cy-8:.1f} l-16 16" '
                     f'stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="{0.9*g["frost"]:.2f}"/>')
    return "".join(o)


def grumpo_hands(g, t):
    hs = [h for h in g["hands"] if h is not None]
    o = [arms_only(g["x"], g["y"], GR, hs, INK, 12)]
    if g["kernel"]:
        o.append(kernel(g["kernel"][0], g["kernel"][1], 1.0, 20))
    if g["munch"]:
        o.append(kernel(g["munch"][0], g["munch"][1], 0.8, 40))
    o.append(hands_only(hs, GFILL, 16))
    return "".join(o)


def stretch_arm(n, t):
    """Nibbo's rubber arm going behind Grumpo's back to the armrest bucket. Returns (behind, hand_xy)."""
    p = n["stretch"]
    if p is None or p <= 0.01:
        return "", None
    sx, sy = n["x"] - NR * 0.7, n["y"] - 10
    ex, ey = LEFTREST[0] + 20, LEFTREST[1] - 78
    c1 = (520, 1470)
    c2 = (230, 1380)
    pts = []
    N = 40
    for i in range(N + 1):
        u = i / N * p
        x = (1 - u) ** 3 * sx + 3 * (1 - u) ** 2 * u * c1[0] + 3 * (1 - u) * u * u * c2[0] + u ** 3 * ex
        y = (1 - u) ** 3 * sy + 3 * (1 - u) ** 2 * u * c1[1] + 3 * (1 - u) * u * u * c2[1] + u ** 3 * ey
        pts.append(f"{x:.1f},{y:.1f}")
    d = "M" + " L".join(pts)
    hx, hy = map(float, pts[-1].split(","))
    s = (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="{d}" fill="none" stroke="{NS}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    return s, (hx, hy)


def draw_nibbo(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    o = []
    hs = [h for h in n["hands"] if h is not None]
    o.append(arms_only(x, y, NR, hs, NS, 9))
    o.append(nibbo(ctx, x, y, NR, "none", rot=rot, sx=n["sx"], sy=n["sy"]))
    o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"], n["cheek"]))
    if n["kern"]:
        o.append(kernel(n["kern"][0], n["kern"][1], 0.9, 10))
    if n["cup"]:
        o.append(cup(n["cup"][0], n["cup"][1], 0.9, -8 if n["layer"] == "behind" else 0))
    if n["ice"]:
        o.append(ice(n["ice"][0], n["ice"][1], 1.0, 10))
    o.append(hands_only(hs, NB, 13))
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (550, 1420, 1.70)), (0.9, (550, 1420, 1.70)), (1.9, (480, 1425, 1.64)), (2.5, (440, 1430, 1.60)),
      (3.4, (520, 1430, 1.66)), (3.9, (580, 1440, 1.74)), (4.5, (540, 1420, 1.66)), (5.2, (500, 1390, 1.58)),
      (6.2, (520, 1400, 1.62)), (6.8, (580, 1400, 1.64)), (7.6, (550, 1385, 1.55)), (7.95, (540, 1370, 1.48)),
      (8.4, (540, 1320, 1.32)), (10.2, (550, 1380, 1.42)), (10.8, (540, 1420, 1.62)), (11.6, (550, 1420, 1.66)),
      (12.2, (500, 1430, 1.72)), (12.7, (500, 1420, 1.70)), (13.4, (520, 1395, 1.60)), (14.3, (490, 1410, 1.70)),
      (15.0, (490, 1395, 1.68)), (15.6, (500, 1395, 1.64)), (16.1, (510, 1360, 1.48)), (16.8, (520, 1400, 1.60)),
      (17.6, (520, 1405, 1.66)), (DUR, (530, 1410, 1.70))]
SHAKES = [(T_SLAP, 5, 0.2), (T_CRUNCH, 8, 0.3), (T_SCARE, 16, 0.5), (T_GLAND, 10, 0.3), (T_BLAND, 8, 0.25),
          (T_SCARE2, 9, 0.35), (T_ICEHIT, 3, 0.2), (T_JUMP2, 10, 0.3), (T_GLAND2, 10, 0.3)]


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
    g, n = g_state(t), n_state(t)
    b = b_state(t, g)
    kern_svg, spilled = kernel_layer(t, g)
    red, fl = mood(t)
    L = [back_wall(t), back_rows(t), beam(t)]
    if n["layer"] == "behind":
        L.append(draw_nibbo(ctx, n, t))
    L.append(main_backs())
    L.append(floor(t, spilled))
    arm_svg, arm_hand = stretch_arm(n, t)
    L.append(arm_svg)
    L.append(shadow(GCX, FLOOR + 6, 150, 0.6))
    L.append(draw_grumpo(ctx, g, t))
    if n["layer"] == "seat":
        L.append(draw_nibbo(ctx, n, t))
    L.append(cushions())
    L.append(armrests())
    if n["cup"] is None and t < T_CUP + 0.01:
        L.append(cup(CUP_REST[0], CUP_REST[1], 0.9))
    if n["layer"] == "stand":
        L.append(draw_nibbo(ctx, n, t))
    # bucket (on the head it sits in front of Grumpo; flying it goes in front of everything)
    L.append(bucket(b["x"], b["y"], b["rot"], b["fill"]))
    L.append(grumpo_hands(g, t))
    if arm_hand:
        L.append(hand(arm_hand[0], arm_hand[1], NB, 13))
        if T_PICK <= t < T_RET1:
            L.append(kernel(arm_hand[0], arm_hand[1] - 16, 0.9, 10))
    # ice cube on Grumpo's head
    if g["ice"]:
        if t < T_ICEHIT + 0.01:
            pass
    if T_DROP <= t < T_ICEHIT:
        p = seg(t, T_DROP, T_ICEHIT)
        L.append(ice(lerp(467, 427, p), lerp(1368, 1446, p ** 2), 1.0, 10 + 200 * p))
    elif t >= T_ICEHIT:
        melt = seg(t, 16.8, DUR)
        L.append(ice(427 + (g["x"] - GCX), g["y"] - GR - 14 + 8 * melt + 5 * (1 - g["sy"]) * 30, 1.0, 14 * math.sin(min(1, (t - T_ICEHIT) * 3) * 6) * math.exp(-(t - T_ICEHIT) * 3), melt))
    L.append(kern_svg)
    # the last kernel flying from Grumpo's hand into Nibbo's mouth
    if T_KFLY <= t < T_KCATCH:
        p = seg(t, T_KFLY, T_KCATCH)
        y0 = GSY - hop(T_KFLY, T_JUMP2, T_GLAND2, 210) + 18
        nn = n_state(T_KCATCH)
        x = lerp(GCX + 40, nn["x"] - 4, p)
        y = lerp(y0, nn["y"] + 14, p) - 4 * 170 * p * (1 - p)
        L.append(kernel(x, y, 1.1, 400 * p))
    L.append(kernel_bits_on_head(t, g))

    FX = []
    FX.append(burst_lines(465, 1640, seg(t, T_SLAP, T_SLAP + 0.25), 30, 90, 8, "#fff6a8", 6))
    FX.append(puff_lines(675, 1588, seg(t, 0.82, 1.05), 160))
    FX.append(puff_lines(675, 1588, seg(t, 1.05, 1.25), 170))
    FX.append(bolt(GCX + 90, GSY - 60, NCX - 60, NSY - 40, seg(t, 1.35, 1.9), t))
    FX.append(burst_lines(NCX - 10, NSY + 18, seg(t, T_CRUNCH, T_CRUNCH + 0.45), 125, 235, 12, "#ffffff", 9))
    FX.append(symbol(GCX + 30, GSY - GR - 70, "?", seg(t, T_CRUNCH + 0.2, T_CRUNCH + 0.8)))
    if T_CRUNCH <= t < T_GULP:
        FX.append(sweat(NCX + 86, NSY - 60, (t - T_CRUNCH) * 2.2 % 1, 0.9))
    if T_RED0 + 0.3 <= t < T_SCARE:
        FX.append(sweat(GCX + 110, GSY - 60, (t * 1.9) % 1, 0.9))
        FX.append(sweat(GCX - 104, GSY - 40, (t * 1.9 + 0.5) % 1, 0.8))
    FX.append(symbol(NCX, NSY - NR - 70, "!", seg(t, T_NIDEA, T_NIDEA + 0.5), "#ffcf3a"))
    FX.append(burst_lines(GCX, GSY - 40, seg(t, T_SCARE, T_SCARE + 0.4), 150, 300, 14, "#ffffff", 10))
    for tc, xc in CATCH:
        FX.append(glint(xc + 30, NSTAND[1] - 70, seg(t, tc, tc + 0.22), 0.55))
    FX.append(burst_lines(INV_HEAD[0], INV_HEAD[1] - 60, seg(t, T_BLAND, T_BLAND + 0.3), 60, 140, 8, "#fff6a8", 6))
    if T_BLAND <= t < T_UNC0:
        FX.append(stars_ring(GCX + (g["x"] - GCX), 1410, t, 100))
    FX.append(burp_cloud(NCX + 10, NSY + 10, seg(t, T_BURP, T_BURP + 0.7)))
    FX.append(glint(g["kernel"][0] if g["kernel"] else 470, (g["kernel"][1] if g["kernel"] else 1600) - 10, seg(t, T_FIND, T_FIND + 0.35), 0.9))
    FX.append(glint(520, 1440, seg(t, T_RAISE + 0.15, T_RAISE + 0.5), 0.8))
    if T_RED2 + 0.3 <= t < T_SCARE2:
        FX.append(sweat(GCX + 108, GSY - 66, (t * 2.0) % 1, 0.9))
        FX.append(sweat(GCX - 104, GSY - 46, (t * 2.0 + 0.5) % 1, 0.8))
    FX.append(burst_lines(GCX, GSY - 40, seg(t, T_SCARE2, T_SCARE2 + 0.35), 150, 280, 14, "#ffffff", 10))
    FX.append(glint(GCX + 70, GSY - GR - 40, seg(t, T_SMUG, T_SMUG + 0.4), 0.8))
    FX.append(burst_lines(427, 1446, seg(t, T_ICEHIT, T_ICEHIT + 0.3), 30, 90, 8, "#bfefff", 5))
    FX.append(symbol(GCX - 40, GSY - GR - 90, "!", seg(t, T_ICEHIT + 0.05, T_ICEHIT + 0.5), "#3aa8ff"))
    FX.append(glint(BEHIND[0] - 30, BEHIND[1] - 40, seg(t, T_KCATCH, T_KCATCH + 0.3), 0.7))
    FX.append(glint(BEHIND[0] + 20, BEHIND[1] - 40, seg(t, T_WINK, T_WINK + 0.45), 0.9))
    for td in T_DRIP:
        if td <= t < td + 0.55:
            p = seg(t, td, td + 0.55)
            FX.append(drop(435 + 30 * p, g["y"] - GR + 10 + 140 * p * p, 1 - max(0, p - 0.8) / 0.2, 0.9))
    if t >= T_GLAND2 + 0.2:
        FX.append(sweat(GCX - 110, GSY - 50, ((t - T_GLAND2) * 1.2) % 1, 0.8))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    hb = beat(t)
    flick = 0.02 * math.sin(t * 23) * math.sin(t * 5.1)
    light = (f'<rect width="{W}" height="{H}" fill="#06081c" opacity="{cl(0.10 + 0.30 * red - 0.08 * hb + flick):.3f}"/>'
             f'<rect width="{W}" height="{H}" fill="#4f7dff" opacity="{cl(0.09 * (1 - red) + flick):.3f}"/>'
             f'<rect width="{W}" height="{H}" fill="#ff1a2a" opacity="{cl(0.20 * red + 0.08 * hb):.3f}"/>'
             f'<rect width="{W}" height="{H}" fill="url(#screenglow)"/>'
             f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
             f'<rect width="{W}" height="{H}" fill="#ffffff" opacity="{cl(0.88 * fl):.3f}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Scary movie night:", "POPCORN THIEF!"))


def kernel_bits_on_head(t, g):
    """a few kernels left sitting on top of Grumpo after the shower."""
    if t < T_SCARE + 1.3 or T_BLAND - 0.1 <= t < T_UNC1:
        return ""
    o = []
    for dx, dy, r in ((-60, -96, 30), (52, -100, -40)):
        rx, ry = rv(dx, dy, g["rot"])
        o.append(kernel(g["x"] + rx, g["y"] + ry * g["sy"], 0.85, r))
    return "".join(o)


# ---------------------------------------------------------------- sound
def build_sfx():
    tt = 0.0
    while tt < DUR:
        sfx(tt, "projector", 0.25, 1.0)
        tt += 2.0
    # 0: munching, slap
    for k in range(3):
        sfx(0.05 + k * 0.2, "chomp", 0.45, 1.0 + 0.08 * k)
    sfx(0.05, "munch", 0.35, 1.0)
    sfx(0.15, "sneak", 0.4, 1.5)
    sfx(T_SLAP, "slap", 1.0, 1.0); sfx(T_SLAP + 0.05, "yelp", 0.5, 1.8)
    sfx(0.85, "blow", 0.5, 1.6); sfx(1.08, "blow", 0.45, 1.7)
    sfx(T_MOVE0, "whoosh", 0.5, 1.2); sfx(T_MOVE1, "plop", 0.5, 0.9)
    sfx(1.35, "zap", 0.5, 1.0); sfx(1.4, "grumble", 0.6, 1.0)
    sfx(1.45, "innocent_whistle", 0.5, 1.1)
    # 1: the stretchy arm + the deafening crunch
    sfx(2.0, "munch", 0.3, 1.05)
    sfx(T_ARM0, "stretch", 0.6, 1.3)
    sfx(T_ARM0 + 0.1, "tiptoe", 0.45, 1.3)
    sfx(T_PICK, "squeak", 0.4, 1.8)
    sfx(T_PICK + 0.12, "slide_down", 0.4, 1.6)
    sfx(T_EAT, "plop", 0.3, 2.0)
    sfx(3.62, "tick", 0.3, 1.0)
    sfx(T_CRUNCH, "crunch", 1.2, 0.85); sfx(T_CRUNCH, "crunch", 0.9, 0.6); sfx(T_CRUNCH + 0.02, "metal_crash", 0.25, 1.6)
    sfx(T_CRUNCH + 0.25, "blip", 0.5, 0.9)
    sfx(T_GULP, "gulp", 0.8, 1.4)
    sfx(T_GULP + 0.12, "innocent_whistle", 0.6, 1.2)
    # 2: bucket on the head
    sfx(T_HAT0, "whoosh", 0.6, 0.9); sfx(T_HAT1, "plop", 0.6, 0.8)
    sfx(T_HAT1 + 0.1, "popcorn", 0.35, 1.3)
    sfx(5.25, "grumble", 0.4, 0.8)
    # 3: the screen goes red
    sfx(T_RED0, "suspense", 0.7, 0.7)
    sfx(T_RED0 + 0.1, "rumble", 0.45, 0.8)
    t0 = T_RED0 + 0.1
    k = 0
    while t0 < T_SCARE - 0.15:
        sfx(t0, "heartbeat", 0.75, 1.0 + 0.04 * k)
        t0 += 1 / 1.35
        k += 1
    sfx(6.0, "pant", 0.35, 1.4)
    sfx(T_NIDEA, "blip", 0.6, 1.5); sfx(T_NIDEA + 0.1, "laugh", 0.4, 2.0)
    sfx(T_NHOP0, "hop", 0.6, 1.4); sfx(T_NHOP1, "sofa_spring", 0.5, 1.4)
    sfx(7.5, "sneak", 0.4, 1.2)
    sfx(7.75, "tick", 0.4, 0.9)
    # SCARE 1
    sfx(T_SCARE, "scare_sting", 1.1, 1.0)
    sfx(T_SCARE + 0.02, "yelp", 0.9, 0.8); sfx(T_SCARE + 0.03, "boing", 0.7, 0.8)
    sfx(T_SCARE + 0.1, "popcorn", 0.8, 1.0); sfx(T_SCARE + 0.4, "popcorn", 0.7, 0.9)
    sfx(T_SCARE + 0.12, "whoosh", 0.7, 0.9)
    for i, (tc, _) in enumerate(CATCH):
        sfx(tc, "chomp", 0.75, 1.3 + 0.07 * i)
        sfx(tc - 0.12, "hop", 0.35, 1.5 + 0.05 * (i % 3))
    sfx(T_GLAND, "sofa_spring", 0.8, 0.8); sfx(T_GLAND + 0.02, "thud", 0.7, 0.9)
    sfx(9.0, "popcorn", 0.6, 1.1); sfx(9.6, "popcorn", 0.5, 1.2)
    sfx(T_BLAND, "bonk", 0.9, 0.9); sfx(T_BLAND + 0.05, "clank", 0.4, 0.7)
    sfx(T_BLAND + 0.2, "tweet", 0.4, 1.1)
    sfx(T_NBACK0, "hop", 0.5, 1.3); sfx(T_NBACK1, "sofa_spring", 0.5, 1.2)
    sfx(T_UNC0, "squeak", 0.4, 0.9); sfx(T_LAPB, "plop", 0.5, 0.8)
    sfx(T_UNC1, "grumble", 0.7, 0.9)
    sfx(T_NGULP, "gulp", 1.0, 1.0); sfx(T_BURP, "burp", 0.8, 1.6)
    # last kernel
    sfx(T_PEEK, "creak", 0.3, 1.5)
    sfx(T_FIND - 0.15, "shaker", 0.5, 1.4)
    sfx(T_FIND, "plop", 0.4, 1.9); sfx(T_FIND + 0.02, "ding", 0.5, 1.5)
    sfx(T_RAISE + 0.15, "shine", 0.5, 1.2); sfx(T_RAISE + 0.1, "laugh", 0.5, 0.8)
    # SCARE 2: braced
    sfx(T_RED2, "suspense", 0.7, 0.75); sfx(T_RED2 + 0.05, "gasp", 0.6, 0.9)
    sfx(T_CUP, "squeak", 0.3, 1.8)
    sfx(T_SNEAK0, "tiptoe", 0.5, 1.4); sfx(T_SNEAK1, "plop", 0.35, 1.6)
    sfx(T_BRACE + 0.1, "strain", 0.5, 1.2)
    t0 = T_RED2 + 0.1
    k = 0
    while t0 < T_SCARE2 - 0.15:
        sfx(t0, "heartbeat", 0.75, 1.05 + 0.05 * k)
        t0 += 1 / 1.35
        k += 1
    sfx(T_SCARE2, "scare_sting", 1.0, 1.05)
    sfx(T_SCARE2 + 0.05, "thud", 0.3, 1.2)
    sfx(T_ONEEYE, "blip", 0.4, 1.3)
    sfx(T_SMUG, "shine", 0.5, 1.0); sfx(T_SMUG + 0.1, "laugh", 0.45, 0.75)
    sfx(T_ICE0 + 0.05, "tink", 0.5, 1.2)
    sfx(T_DROP, "fall_whistle", 0.35, 1.8)
    sfx(T_EAT2, "inhale", 0.4, 1.0)
    sfx(T_ICEHIT, "tink", 0.9, 0.9); sfx(T_ICEHIT + 0.02, "freeze", 0.6, 1.2)
    sfx(T_ICEHIT + 0.08, "shiver", 0.9, 1.0)
    sfx(T_JUMP2, "yelp", 1.0, 0.75); sfx(T_JUMP2 + 0.02, "boing", 0.7, 0.9)
    sfx(T_KFLY, "whoosh", 0.5, 1.6)
    sfx(T_KCATCH, "chomp", 0.9, 1.3)
    sfx(T_KCATCH + 0.15, "crunch", 0.8, 1.0)
    sfx(T_GLAND2, "sofa_spring", 0.8, 0.8); sfx(T_GLAND2 + 0.02, "thud", 0.6, 1.0)
    sfx(T_GLAND2 + 0.3, "munch", 0.5, 1.3)
    sfx(T_WINK, "ding", 0.6, 1.8)
    sfx(T_SLURP0 + 0.15, "slurp", 0.8, 1.0)
    sfx(T_DRIP[0] + 0.5, "drip", 0.6, 1.0); sfx(T_DRIP[1] + 0.5, "drip", 0.6, 1.1)
    sfx(18.6, "blip_down", 0.4, 0.8)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
