"""Grumpo & Nibbo — Episode 36: Pizza Race — Last Slice Wins (pizzeria with a conveyor oven, 60 fps).

Front view of a small pizzeria: brick wall with a stainless conveyor oven whose belt drops pizzas down a metal
chute onto a raised tray on a checkered-tablecloth table. Grumpo (left stool) and Nibbo (right stool).
'1 thing, 2 people' (the LAST slice). Structure G (speed-eating race) + climbing/dropping counter (SLICES 8→0→8).
Ending: unexpected twist (they wreck the last slice... DING, the oven just drops a brand-new pizza).
  0. DING: an 8-slice pizza slides down the chute. Both "!".
  1. Race round 1: Grumpo eats his slice in 3 big chomps; Nibbo eats his like a typewriter (tick-tick-DING).
  2. Round 2: Grumpo sweeps 3 slices, stacks them and stuffs them in (giant mouth, cheeks bulge, gulp);
     Nibbo slaps 2 slices together, rolls them into a tube and slurps it like spaghetti. SLICES 1.
  3. The last slice glints. They lock eyes. Grumpo LICKS it to claim it and puts it back, smug.
     Nibbo calmly licks it too (3 licks) and puts it back. Grumpo: green-faced 'bleh'.
  4. Both lunge: heads BONK, Grumpo's hand flips the tray, the slice spins up; both leap and CHOMP both ends
     mid-air, fall to the floor, teeth tug-of-war... both slip, the slice flies up and lands face-down: SPLAT.
     SLICES 0. Sad stare.
  5. DING! A brand-new pizza slides down the chute. SLICES 8. They look at it, at each other, lunge onto the
     table and both lick the whole pizza from both sides at once. Freeze, tongues out, glaring.
Hook: "Pizza race:" / "LAST SLICE WINS!". Counter: SLICES.
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 15.3
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FB = 1440.0          # back wall base
FY = 1690.0          # floor contact line (front floor)
STOOL = 1392.0       # stool seat top
GX0, GY0 = 285.0, STOOL - GR + 2
NX0, NY0 = 800.0, STOOL - NR + 2
PZ = (540.0, 1203.0)  # pizza centre on the tray
PRX, PRY = 150.0, 50.0
TOP = (540.0, 1262.0)  # table top centre

# ---------------------------------------------------------------- times
T_PIZ0, T_PIZ1 = 0.0, 0.3
T_SEE = 0.3
T_R1 = 0.5
G1_GRAB, G1_MOUTH = 0.7, 0.92
G1_CH = (1.05, 1.3, 1.55)
N1_GRAB, N1_MOUTH = 0.72, 0.92
N1_T0, N1_T1, N1_DING = 1.0, 1.7, 1.74
G2_0, G2_W, G2_BACK = 1.95, (2.08, 2.15, 2.22), 2.42
G2_OPEN, G2_STUFF0, G2_STUFF1, G2_GULP = 2.4, 2.6, 2.76, 3.52
N2_0, N2_G1, N2_GRAB, N2_BACK, N2_CLAP, N2_ROLL1 = 2.02, 2.12, 2.2, 2.38, 2.4, 2.62
N2_SL0, N2_SL1, N2_BURP = 2.68, 3.32, 3.42
T_LAST, T_EYE, T_NARROW = 3.62, 3.95, 4.12
GL_R0, GL_GRAB, GL_UP, GL_L0, GL_L1, GL_DOWN, GL_BACK = 4.3, 4.45, 4.62, 4.65, 4.98, 5.15, 5.3
NL_R0, NL_GRAB, NL_UP, NL_L0, NL_L1, NL_DOWN, NL_BACK = 5.45, 5.6, 5.76, 5.8, 6.34, 6.52, 6.65
T_BLEH, T_BLEH1 = 6.62, 7.12
T_ANG, T_CROUCH, T_LUNGE, T_BONK, T_REB = 7.15, 7.2, 7.45, 7.7, 8.05
T_UP, T_LEAP, T_CHOMP, T_FLOOR = 8.15, 8.33, 8.62, 9.0
T_SLIP, T_SPLAT, T_SIT0, T_SIT1 = 10.3, 11.15, 11.22, 11.45
T_DING2, T_SLIDE2, T_PIZ2 = 12.2, 12.3, 12.6
T_LOOK2, T_EYE2, T_NARROW2 = 12.6, 12.95, 13.1
T_LUNGE2, T_LAND2, T_LK0, T_LK1 = 13.35, 13.6, 13.65, 14.15

SL_APEX = 8.25
SL2_APEX = 10.75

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
    return p * p * p


def eback(p, s=1.7):
    p -= 1
    return p * p * ((s + 1) * p + s) + 1


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def arc(p, a, b, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - h * 4 * p * (1 - p)


def lerp2(a, b, p):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p)


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


# ---------------------------------------------------------------- defs
EXTRA_DEFS = (
    '<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef2f6"/><stop offset="1" stop-color="#a9b4c1"/></linearGradient>'
    '<linearGradient id="steel2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b8c2ce"/><stop offset="0.5" stop-color="#e8edf2"/><stop offset="1" stop-color="#b8c2ce"/></linearGradient>'
    '<linearGradient id="fire" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe27a"/><stop offset="0.6" stop-color="#ff9a2a"/><stop offset="1" stop-color="#d4421a"/></linearGradient>'
    '<radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffb84a" stop-opacity="0.55"/><stop offset="1" stop-color="#ffb84a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="lampglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff2c0" stop-opacity="0.5"/><stop offset="1" stop-color="#fff2c0" stop-opacity="0"/></radialGradient>'
    '<pattern id="check" width="56" height="56" patternUnits="userSpaceOnUse">'
    '<rect width="56" height="56" fill="#fff6ec"/><rect width="28" height="28" fill="#e2453a"/><rect x="28" y="28" width="28" height="28" fill="#e2453a"/>'
    '<rect x="28" width="28" height="28" fill="#f2b0a6"/><rect y="28" width="28" height="28" fill="#f2b0a6"/></pattern>'
    '<pattern id="check2" width="56" height="20" patternUnits="userSpaceOnUse">'
    '<rect width="56" height="20" fill="#fff6ec"/><rect width="28" height="10" fill="#e2453a"/><rect x="28" y="10" width="28" height="10" fill="#e2453a"/>'
    '<rect x="28" width="28" height="10" fill="#f2b0a6"/><rect y="10" width="28" height="10" fill="#f2b0a6"/></pattern>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.65" stop-color="#1a0c10" stop-opacity="0"/><stop offset="1" stop-color="#1a0c10" stop-opacity="0.3"/></radialGradient>'
)


# ---------------------------------------------------------------- pizza pieces
def slice_svg(ctx, x, y, rot, sl=1.0, bite=0.0, shine=0.0, fy=1.0, op=1.0):
    """single slice. local: tip at +70, crust arc at -60..-80. fy = world vertical squash (lying flat)."""
    if bite >= 0.999:
        return ""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale(1 {fy:.3f}) rotate({rot:.1f}) scale({sl:.3f})" opacity="{op:.2f}">']
    inner = []
    inner.append(f'<path d="M70 0 L-60 -48 Q-70 0 -60 48 Z" fill="#ffcf4a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    inner.append('<path d="M60 -2 L-40 -38" stroke="#ffe48a" stroke-width="6" stroke-linecap="round" opacity="0.8"/>')
    inner.append('<path d="M-56 -42 Q-64 0 -56 42" fill="none" stroke="#e8502a" stroke-width="9" stroke-linecap="round"/>')
    for (px, py, r) in ((-30, -17, 11), (-30, 20, 10), (6, 3, 9), (34, -3, 6)):
        inner.append(f'<circle cx="{px}" cy="{py}" r="{r}" fill="#c8322a" stroke="#7a1a12" stroke-width="3"/>'
                     f'<circle cx="{px-r*0.3:.1f}" cy="{py-r*0.3:.1f}" r="{r*0.28:.1f}" fill="#ff7a5a"/>')
    inner.append('<path d="M-12 -24 q8 -8 14 2 q-8 6 -14 -2z" fill="#3fa45a" stroke="#1f6a34" stroke-width="2"/>')
    inner.append(f'<path d="M66 3 q2 14 -4 18 q-6 -4 -2 -16z" fill="#ffcf4a" stroke="{OL}" stroke-width="3"/>')
    inner.append(f'<path d="M-60 -50 Q-82 0 -60 50" fill="none" stroke="{OL}" stroke-width="26" stroke-linecap="round"/>'
                 '<path d="M-60 -50 Q-82 0 -60 50" fill="none" stroke="#e0a050" stroke-width="17" stroke-linecap="round"/>'
                 '<path d="M-66 -34 Q-76 0 -66 30" fill="none" stroke="#f6cd88" stroke-width="5" stroke-linecap="round"/>')
    if shine > 0:
        inner.append(f'<g opacity="{shine:.2f}"><path d="M40 -4 Q 0 -14 -30 -28" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.8"/>'
                     '<path d="M30 8 Q -4 10 -36 14" stroke="#ffffff" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.6"/>'
                     '<circle cx="-6" cy="-14" r="4" fill="#fff"/><circle cx="18" cy="6" r="3" fill="#fff"/></g>')
    body = "".join(inner)
    if bite > 0:
        cut = 70 - 140 * bite
        mid = ctx.uid("bm")
        scal = "".join(f'<circle cx="{cut:.1f}" cy="{yy}" r="15" fill="#000"/>' for yy in range(-66, 67, 22))
        ctx.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-200" y="-200" width="400" height="400">'
                        f'<rect x="-200" y="-200" width="{cut+200:.1f}" height="400" fill="#fff"/>{scal}</mask>')
        body = f'<g mask="url(#{mid})">{body}</g>'
    o.append(body)
    o.append('</g>')
    return "".join(o)


def slice_between(ctx, pc, pt, shine=0.0, extra_rot=0.0):
    """slice with crust at pc and tip at pt."""
    dx, dy = pt[0] - pc[0], pt[1] - pc[1]
    L = math.hypot(dx, dy)
    sl = L / 140.0
    rot = math.degrees(math.atan2(dy, dx))
    cx, cy = (pc[0] + pt[0]) / 2, (pc[1] + pt[1]) / 2
    return slice_svg(ctx, cx, cy, rot + extra_rot, sl, 0, shine)


def stack_svg(ctx, x, y, n, sl=1.0, rot=180.0):
    o = []
    for k in range(n):
        o.append(slice_svg(ctx, x, y - k * 16 * sl, rot + (k - 1) * 4, sl))
    return "".join(o)


def tube_svg(x0, y, x1, t, spin=0.0):
    """rolled pizza tube from x0 (mouth end) to x1 (far end, with swirl)."""
    if abs(x1 - x0) < 4:
        return ""
    a, b = min(x0, x1), max(x0, x1)
    r = 30
    o = [f'<rect x="{a:.1f}" y="{y-r:.1f}" width="{b-a:.1f}" height="{2*r}" rx="{r}" fill="#e0a050" stroke="{OL}" stroke-width="6"/>']
    # spiral stripes along tube (sauce + cheese showing)
    k0 = int(a // 26)
    for k in range(k0, int(b // 26) + 1):
        xx = k * 26 + (spin % 26)
        if a + 14 < xx < b - 14:
            o.append(f'<path d="M{xx:.1f} {y-r+5:.1f} q10 {r:.0f} 0 {2*r-10:.0f}" fill="none" stroke="#e8502a" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<path d="M{a+16:.1f} {y-r+10:.1f} H{b-16:.1f}" stroke="#f6cd88" stroke-width="6" stroke-linecap="round"/>')
    ex = x1
    o.append(f'<ellipse cx="{ex:.1f}" cy="{y:.1f}" rx="16" ry="{r}" fill="#ffcf4a" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{ex:.1f} {y:.1f} m0 -4 a4 4 0 1 1 0 8 a9 12 0 1 1 0 -20 a13 18 0 1 1 0 30" fill="none" stroke="#e8502a" stroke-width="4"/>')
    return "".join(o)


WEDGES = [270, 315, 0, 45, 90, 135, 180, 225]


def wedge_pos(c, r=0.55):
    a = math.radians(c)
    return PZ[0] + r * PRX * math.cos(a), PZ[1] + r * PRY * math.sin(a)


def pizza_top(cx, cy, present, shine=0.0, s=1.0):
    rx, ry = PRX * s, PRY * s
    o = []
    ws = sorted(present, key=lambda c: math.sin(math.radians(c)))
    # thickness for front wedges
    for c in ws:
        a0, a1 = c - 22.5, c + 22.5
        pts = [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * u / 10)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * u / 10))) for u in range(11)]
        if any(math.sin(math.radians(a0 + (a1 - a0) * u / 10)) > 0 for u in range(11)):
            d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " " + " ".join(f"L{x:.1f} {y+12*s:.1f}" for x, y in reversed(pts)) + "Z"
            o.append(f'<path d="{d}" fill="#c98a3e" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    for c in ws:
        a0, a1 = c - 22.5, c + 22.5
        pts = [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * u / 10)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * u / 10))) for u in range(11)]
        d = f"M{cx:.1f} {cy:.1f} " + " ".join(f"L{x:.1f} {y:.1f}" for x, y in pts) + "Z"
        o.append(f'<path d="{d}" fill="#ffcf4a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
        inner = [(cx + (x - cx) * 0.86, cy + (y - cy) * 0.86) for x, y in pts]
        o.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in inner) + '" fill="none" stroke="#e8502a" stroke-width="5" stroke-linecap="round"/>')
        o.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'" fill="none" stroke="{OL}" stroke-width="{18*s:.1f}" stroke-linecap="round"/>')
        o.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'" fill="none" stroke="#e0a050" stroke-width="{11*s:.1f}" stroke-linecap="round"/>')
        for (rr, da) in ((0.45, -7), (0.72, 8)):
            a = math.radians(c + da)
            px, py = cx + rr * rx * math.cos(a), cy + rr * ry * math.sin(a)
            o.append(f'<ellipse cx="{px:.1f}" cy="{py:.1f}" rx="{13*s:.1f}" ry="{5.5*s:.1f}" fill="#c8322a" stroke="#7a1a12" stroke-width="2.5"/>')
    if shine > 0 and present:
        o.append(f'<g opacity="{shine:.2f}"><path d="M{cx-100*s:.0f} {cy-8:.0f} Q {cx-40*s:.0f} {cy-22:.0f} {cx-10:.0f} {cy-4:.0f}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.8"/>'
                 f'<path d="M{cx+100*s:.0f} {cy+6:.0f} Q {cx+40*s:.0f} {cy-14:.0f} {cx+10:.0f} {cy+4:.0f}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.8"/>'
                 f'<circle cx="{cx-60*s:.0f}" cy="{cy+12:.0f}" r="5" fill="#fff"/><circle cx="{cx+70*s:.0f}" cy="{cy-14:.0f}" r="4" fill="#fff"/></g>')
    return "".join(o)


def tray_svg(cx, cy, rot=0.0, s=1.0):
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<ellipse cx="0" cy="10" rx="170" ry="58" fill="#8c96a4" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="4" rx="170" ry="56" fill="url(#steel2)" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="4" rx="154" ry="48" fill="#dfe4ea" stroke="#9aa5b2" stroke-width="3"/></g>')


def stand_svg():
    x, y = PZ[0], PZ[1] + 18
    o = []
    for dx in (-95, 95):
        o.append(f'<path d="M{x+dx*0.9:.0f} {y} L{x+dx:.0f} {TOP[1]+6:.0f}" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M{x+dx*0.9:.0f} {y} L{x+dx:.0f} {TOP[1]+6:.0f}" stroke="#c8d0da" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<path d="M{x-60} {y+6} Q {x} {y+30} {x+60} {y+6}" fill="none" stroke="{OL}" stroke-width="12"/><path d="M{x-60} {y+6} Q {x} {y+30} {x+60} {y+6}" fill="none" stroke="#c8d0da" stroke-width="6"/>')
    return "".join(o)


def splat_svg(x, y, p):
    """last slice lying face-down on the floor + sauce splatter."""
    if p <= 0:
        return ""
    sc = eback(min(1, p * 3)) if p < 0.34 else 1.0
    sq = 1.0 + 0.25 * math.sin(math.pi * min(1, p * 4)) if p < 0.25 else 1.0
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({sc*sq:.3f} {sc:.3f})">']
    for k in range(9):
        a = math.radians(k * 40 + 10)
        d = 110 + 30 * (k % 3)
        o.append(f'<ellipse cx="{d*math.cos(a):.0f}" cy="{d*0.33*math.sin(a):.0f}" rx="{14+6*(k%2)}" ry="{6+2*(k%2)}" fill="#d8321e" stroke="#7a1a12" stroke-width="3"/>')
    o.append('<ellipse cx="0" cy="4" rx="118" ry="30" fill="#d8321e" stroke="#7a1a12" stroke-width="4"/>')
    o.append('<g transform="scale(1 0.36) rotate(-8)">'
             f'<path d="M78 0 L-60 -52 Q-74 0 -60 52 Z" fill="#f0c27a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             '<circle cx="-20" cy="-14" r="7" fill="#b87a3a"/><circle cx="14" cy="10" r="6" fill="#b87a3a"/><circle cx="-36" cy="18" r="5" fill="#b87a3a"/>'
             f'<path d="M-60 -54 Q-86 0 -60 54" fill="none" stroke="{OL}" stroke-width="28" stroke-linecap="round"/>'
             '<path d="M-60 -54 Q-86 0 -60 54" fill="none" stroke="#e0a050" stroke-width="19" stroke-linecap="round"/></g>')
    o.append('<path d="M60 4 q10 10 4 22" stroke="#d8321e" stroke-width="7" fill="none" stroke-linecap="round"/>'
             '<path d="M-40 10 q-4 14 4 20" stroke="#ffcf4a" stroke-width="7" fill="none" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def tongue(x0, y0, x1, y1, w=34):
    if math.hypot(x1 - x0, y1 - y0) < 2:
        return ""
    mx, my = lerp(x0, x1, 0.8), lerp(y0, y1, 0.8)
    return (f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{OL}" stroke-width="{w+9}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="#ff7a9a" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} L{mx:.1f} {my:.1f}" stroke="#e0507a" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M{lerp(x0,x1,0.3)+w*0.22:.1f} {lerp(y0,y1,0.3)-w*0.22:.1f} L{lerp(x0,x1,0.7)+w*0.22:.1f} {lerp(y0,y1,0.7)-w*0.22:.1f}" stroke="#ffc0d0" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')


# ---------------------------------------------------------------- small FX
def bulb(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    sc = eback(min(1, p * 4)) * (1 if p < 0.8 else (1 - p) / 0.2)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})"><circle cx="0" cy="-10" r="30" fill="#fff6a0" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-14" y="16" width="28" height="22" rx="5" fill="#b8b8c8" stroke="{OL}" stroke-width="5"/></g>')


def sweat(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    return f'<path d="M{x:.1f} {y+10*p:.1f} q10 16 0 24 q-10 -8 0 -24z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p*0.6:.2f}"/>'


def dust(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(22 + 26*p)*s:.1f}" fill="#fff4e4" stroke="#d8c0a0" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def crumbs(x, y, p, dirn=1, n=7):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.radians(-60 - k * 22) if dirn > 0 else math.radians(-120 + k * 22)
        d = 30 + 150 * p * (0.6 + 0.4 * ((k * 7) % 3) / 2)
        xx = x + d * math.cos(a)
        yy = y + d * math.sin(a) + 260 * p * p
        col = "#e0a050" if k % 3 else "#c8322a"
        o.append(f'<rect x="{xx-5:.1f}" y="{yy-4:.1f}" width="{9-(k%2)*3}" height="7" rx="2" fill="{col}" stroke="{OL}" stroke-width="2" opacity="{1-p*0.7:.2f}" transform="rotate({k*40+p*300:.0f} {xx:.1f} {yy:.1f})"/>')
    return "".join(o)


def stars_ring(x, y, t, r=70):
    o = []
    for k in range(3):
        a = t * 6 + k * 2.1
        o.append(star_twinkle(x + r * math.cos(a), y + 16 * math.sin(a), 0.5))
    return "".join(o)


def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffd23a" stroke-width="4" stroke-linejoin="round"/></g>')


def disgust_lines(x, y, t, op):
    if op <= 0:
        return ""
    o = []
    for k in range(3):
        ph = (t * 2 + k / 3) % 1
        xx = x + (k - 1) * 46
        o.append(f'<path d="M{xx:.0f} {y - ph*70:.0f} q10 -10 0 -20 q-10 -10 0 -20" fill="none" stroke="#5fbf4a" stroke-width="6" stroke-linecap="round" opacity="{op*(1-ph):.2f}"/>')
    return "".join(o)


def bubble_ring(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    return f'<circle cx="{x:.1f}" cy="{y - 60*p:.1f}" r="{10+30*p:.1f}" fill="none" stroke="#ffffff" stroke-width="{6*(1-p)+1:.1f}" opacity="{1-p:.2f}"/>'


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, red=0.0, green=0.0, bulge=0.0):
    ink = mix_hex(INK, "#3a0505", red)
    base = mix_hex(mix_hex("#9466e0", "#ff6a52", red), "#7fcf6a", green * 0.55)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    squeeze = (f'<path d="M-58 8 l20 10 l-20 10 M58 8 l-20 10 l20 10" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
    angry_b = f'<path d="M-78 -40 L -20 -6 M78 -40 L 20 -6" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
    grump_b = f'<path d="M-72 -30 Q -44 -20 -16 -8 M72 -30 Q 44 -20 16 -8" fill="none" stroke="{ink}" stroke-width="17" stroke-linecap="round"/>'
    if kind == "chomp":
        o.append(angry_b + f'<ellipse cx="24" cy="74" rx="30" ry="27" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>'
                 '<path d="M4 56 h40 v9 h-40z" fill="#fff"/><path d="M14 88 q10 -8 20 0" fill="#ff7a9a"/>')
    elif kind == "chew":
        ph = math.sin(t * 28)
        o.append(grump_b)
        if bulge > 0:
            r = 16 + 34 * bulge
            rx_, ry_ = 22 + 20 * bulge, 18 + 16 * bulge
            hl = mix_hex(base, "#ffffff", 0.18)
            o.append(f'<ellipse cx="-30" cy="{70+3*ph:.1f}" rx="{rx_:.1f}" ry="{ry_:.1f}" fill="{hl}" stroke="{ink}" stroke-width="5"/>'
                     f'<ellipse cx="78" cy="{70-3*ph:.1f}" rx="{rx_:.1f}" ry="{ry_:.1f}" fill="{hl}" stroke="{ink}" stroke-width="5"/>'
                     f'<ellipse cx="-36" cy="{60+3*ph:.1f}" rx="{rx_*0.4:.1f}" ry="{ry_*0.22:.1f}" fill="#fff" opacity="0.5"/>'
                     f'<ellipse cx="72" cy="{60-3*ph:.1f}" rx="{rx_*0.4:.1f}" ry="{ry_*0.22:.1f}" fill="#fff" opacity="0.5"/>')
        o.append(f'<path d="M0 {74+3*ph:.1f} q12 {-8-4*ph:.1f} 24 0 t24 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "mega":
        o.append(cover + squeeze + f'<path d="M-74 -52 Q -44 -70 -14 -54 M74 -52 Q 44 -70 14 -54" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<ellipse cx="18" cy="74" rx="58" ry="52" fill="#4a0a14" stroke="{ink}" stroke-width="9"/>'
                 '<path d="M-26 40 h88 v12 h-88z" fill="#fff"/><ellipse cx="18" cy="108" rx="30" ry="12" fill="#ff7a9a"/>')
    elif kind == "lick":
        o.append(f'<path d="M-60 16 h44 v-24 h-44z M16 16 h44 v-24 h-44z" fill="{base}"/>'
                 f'<path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 + grump_b + f'<ellipse cx="24" cy="74" rx="24" ry="20" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif kind == "lickglare":
        o.append(angry_b + f'<ellipse cx="24" cy="74" rx="24" ry="20" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif kind == "bleh":
        o.append(cover + squeeze + f'<path d="M-74 -26 L -22 -12 M74 -26 L 22 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-16 70 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M6 72 Q 4 {118+6*math.sin(t*30):.1f} 26 {122+6*math.sin(t*30):.1f} Q 46 118 42 72Z" fill="#ff7a9a" stroke="{ink}" stroke-width="6"/>'
                 '<path d="M24 78 v28" stroke="#e0507a" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "bite":
        o.append(angry_b + f'<rect x="-8" y="58" width="64" height="32" rx="10" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-6 74 h60 M12 60 v28 M32 60 v28" stroke="{ink}" stroke-width="4"/>')
    elif kind == "sad":
        o.append(f'<path d="M-72 -10 Q -44 -26 -16 -40 M72 -10 Q 44 -26 16 -40" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-26 86 q26 -20 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "dizzy":
        sp = t * 600
        for ex_ in (-38, 38):
            o.append(f'<ellipse cx="{ex_}" cy="16" rx="21" ry="23" fill="#ffffff" stroke="{OL}" stroke-width="3"/>'
                     f'<g transform="translate({ex_} 16) rotate({sp:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a7 7 0 1 1 -14 0 a11 11 0 1 1 22 0" fill="none" stroke="{ink}" stroke-width="4.5" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-72 -30 Q -44 -38 -16 -28 M72 -30 Q 44 -38 16 -28" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-24 72 q8 -8 16 0 t16 0 t16 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "cozy":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -22 Q -44 -14 -18 -10 M70 -22 Q 44 -14 18 -10" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-26 62 q26 18 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="-3" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="-3" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q-8 7 -16 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "nibble":
        oy = 2 + 4 * abs(math.sin(t * 55))
        o.append(cheeks + closed + f'<ellipse cx="-6" cy="13" rx="6" ry="{oy:.1f}" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>'
                 '<rect x="-10" y="8" width="4" height="5" fill="#fff"/><rect x="-5" y="8" width="4" height="5" fill="#fff"/>')
    elif kind == "slurp":
        o.append(cheeks + closed + f'<circle cx="-6" cy="13" r="6" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 '<ellipse cx="-30" cy="10" rx="9" ry="7" fill="#ff7fa0" opacity="0.7"/><ellipse cx="22" cy="10" rx="9" ry="7" fill="#ff7fa0" opacity="0.7"/>')
    elif kind == "chomp":
        o.append(eyes + cheeks + det_b + f'<ellipse cx="-6" cy="14" rx="10" ry="11" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 '<rect x="-12" y="4" width="12" height="4" fill="#fff"/>')
    elif kind == "lick":
        o.append(cheeks + closed + f'<ellipse cx="-6" cy="13" rx="8" ry="7" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "licksly":
        o.append(cheeks + f'<ellipse cx="{-14+lx*4:.1f}" cy="-3" rx="6" ry="5" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="-3" rx="6" ry="5" fill="{d}"/>'
                 + det_b + f'<ellipse cx="-6" cy="13" rx="8" ry="7" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "bite":
        o.append(eyes + cheeks + det_b + f'<rect x="-15" y="8" width="18" height="10" rx="3" fill="#fff" stroke="{d}" stroke-width="2.5"/><path d="M-15 13 h18 M-6 8 v10" stroke="{d}" stroke-width="1.8"/>')
    elif kind == "sad":
        wob = 1.5 * math.sin(t * 20)
        o.append(f'<ellipse cx="-14" cy="-3" rx="8" ry="10" fill="{d}"/><ellipse cx="14" cy="-3" rx="8" ry="10" fill="{d}"/>'
                 '<circle cx="-11" cy="-7" r="3" fill="#fff"/><circle cx="17" cy="-7" r="3" fill="#fff"/><circle cx="-16" cy="1" r="1.6" fill="#fff"/><circle cx="12" cy="1" r="1.6" fill="#fff"/>'
                 + cheeks + f'<path d="M-24 -18 l12 -4 M24 -18 l-12 -4" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-9 {17+wob:.1f} q4 -4 8 0 t8 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-20 6 q-3 {10+4*((t*2)%1)*6:.1f} 1 {14+((t*2)%1)*14:.1f}" stroke="#7fd0ff" stroke-width="4" fill="none" stroke-linecap="round"/>'
                 f'<path d="M20 6 q3 {10+4*((t*2+0.5)%1)*6:.1f} -1 {14+((t*2+0.5)%1)*14:.1f}" stroke="#7fd0ff" stroke-width="4" fill="none" stroke-linecap="round"/>')
    elif kind == "cozy":
        o.append(cheeks + closed + f'<path d="M-9 10 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="-5" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="-5" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="-9" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="-9" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "strain":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<rect x="-15" y="8" width="18" height="10" rx="3" fill="#fff" stroke="{d}" stroke-width="2.5"/><path d="M-15 13 h18 M-6 8 v10" stroke="{d}" stroke-width="1.8"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- character states
def G0():
    return dict(x=GX0, y=GY0, ex="grumpy", face=None, sx=1.0, sy=1.0, rot=0.0, look=(0.8, 0.3), red=0.0, green=0.0,
                bulge=0.0, hl=None, hr=None, behind=False, tongue=None, floor=False)


def N0():
    return dict(x=NX0, y=NY0, ex="happy", face=None, sx=1.0, sy=1.0, rot=0.0, look=(-0.8, 0.3),
                hl=None, hr=None, behind=False, tongue=None, floor=False)


def g_mouth(g):
    return g["x"] + 22 * g["sx"], g["y"] + 68 * g["sy"]


def n_mouth(n):
    return n["x"] - 15 * n["sx"], n["y"] + 32 * n["sy"]


G_REST = (GX0 + 96, GY0 + 60)
N_REST = (NX0 - 96, NY0 + 55)
G_FLOOR = (395.0, FY - GR)
N_FLOOR = (690.0, FY - NR)
G_AIR = (395.0, 1000.0)
N_AIR = (690.0, 1032.0)


def tug_off(t):
    k = t - T_FLOOR
    return 34 * math.sin(2 * math.pi * 1.4 * k) * seg(t, T_FLOOR, T_FLOOR + 0.2), 18 * seg(t, T_FLOOR, T_SLIP)


def g1_bite(t):
    b = 0.0
    for c in G1_CH:
        b += eout(seg(t, c, c + 0.06)) / 3
    return b


def n1_bite(t):
    if t < N1_T0:
        return 0.0
    k = (t - N1_T0) / (N1_T1 - N1_T0)
    steps = 9
    i = math.floor(k * steps)
    fr = k * steps - i
    return cl((i + eout(cl(fr * 3))) / steps)


def grumpo_state(t):
    g = G0()
    if t < T_R1:
        g["look"] = (0.9, -0.3) if t < T_PIZ1 else (0.9, 0.2)
        if t >= T_SEE:
            g["ex"] = "shock"
            g["sx"], g["sy"] = squash(t, T_SEE, 0.25, 0.14)
        g["y"] = GY0 + GR * (1 - g["sy"])
        return g
    # ---- round 1
    if t < 1.95:
        g["ex"] = "angry"
        g["look"] = (1, 0.4)
        m = g_mouth(g)
        if t < G1_GRAB:
            p = eio(seg(t, T_R1, G1_GRAB))
            g["hr"] = lerp2(G_REST, wedge_pos(180), p)
            g["x"] += 14 * p
            return g
        if t < 1.62:
            b = g1_bite(t)
            sl = 0.95
            cx = m[0] + (70 - 140 * b) * sl
            p = eio(seg(t, G1_GRAB, G1_MOUTH))
            hold = (cx + 64 * sl, m[1] + 4)
            g["hr"] = lerp2(wedge_pos(180), hold, p)
            g["x"] += 14 * (1 - p)
            g["face"] = "chew"
            for c in G1_CH:
                if c - 0.14 <= t < c:
                    g["face"] = "chomp"
            if t < G1_MOUTH:
                g["face"] = "chomp"
            return g
        p = seg(t, 1.62, 1.8)
        g["face"] = "chew" if t < 1.8 else None
        g["hr"] = lerp2((m[0] + 64, m[1]), G_REST, eio(p)) if p < 1 else None
        return g
    # ---- round 2
    if t < T_LAST:
        g["ex"] = "angry"
        g["look"] = (1, 0.3)
        m = g_mouth(g)
        if t < G2_W[0]:
            g["hr"] = lerp2(G_REST, (470, 1226), eio(seg(t, G2_0, G2_W[0])))
            g["x"] += 18 * seg(t, G2_0, G2_W[0])
            return g
        if t < G2_W[2]:
            if t < G2_W[1]:
                g["hr"] = lerp2((470, 1226), (462, 1172), eio(seg(t, G2_W[0], G2_W[1])))
            else:
                g["hr"] = lerp2((462, 1172), (530, 1240), eio(seg(t, G2_W[1], G2_W[2])))
            g["x"] += 18
            return g
        if t < G2_STUFF0:
            p = eio(seg(t, G2_W[2], G2_BACK))
            g["hr"] = lerp2((530, 1240), (m[0] + 120, m[1] + 4), p)
            g["x"] += 18 * (1 - p)
            if t >= G2_OPEN:
                g["face"] = "mega"
            return g
        if t < G2_STUFF1:
            p = eio(seg(t, G2_STUFF0, G2_STUFF1))
            g["hr"] = lerp2((m[0] + 120, m[1] + 4), (m[0] + 60, m[1] + 6), p)
            g["face"] = "mega"
            return g
        if t < G2_GULP:
            k = t - G2_STUFF1
            g["face"] = "chew"
            g["bulge"] = eback(seg(t, G2_STUFF1, G2_STUFF1 + 0.15)) * (1 - 0.15 * seg(t, 3.3, G2_GULP))
            g["sy"] = 1 + 0.04 * math.sin(k * 28)
            g["sx"] = 1 + 0.06 + 0.03 * math.sin(k * 28 + 1)
            g["y"] = GY0 + GR * (1 - g["sy"])
            if t < G2_STUFF1 + 0.15:
                p = seg(t, G2_STUFF1, G2_STUFF1 + 0.15)
                g["hr"] = lerp2((m[0] + 60, m[1] + 6), G_REST, p)
            return g
        g["sx"], g["sy"] = squash(t, G2_GULP, 0.25, 0.2)
        g["y"] = GY0 + GR * (1 - g["sy"])
        g["face"] = "cozy"
        return g
    # ---- the last slice / licks
    if t < T_ANG:
        g["look"] = (1, 0.2)
        if t < T_EYE:
            g["ex"] = "shock"
            g["look"] = (1, -0.1)
            g["sx"], g["sy"] = squash(t, T_LAST, 0.25, 0.14)
            g["y"] = GY0 + GR * (1 - g["sy"])
            return g
        if t < GL_R0:
            g["ex"] = "suspicious" if t >= T_NARROW else "grumpy"
            g["look"] = (1, 0)
            return g
        m = g_mouth(g)
        if t < GL_GRAB:
            g["ex"] = "smug"
            g["hr"] = lerp2(G_REST, wedge_pos(270), eio(seg(t, GL_R0, GL_GRAB)))
            g["x"] += 30 * eio(seg(t, GL_R0, GL_GRAB))
            return g
        if t < GL_DOWN:
            g["ex"] = "smug"
            hold = (g["x"] + 98, g["y"] + 52)
            if t < GL_UP:
                p = eio(seg(t, GL_GRAB, GL_UP))
                g["x"] += 30 * (1 - p)
                g["hr"] = lerp2(wedge_pos(270), (GX0 + 98, GY0 + 52), p)
            elif t < GL_L1 + 0.06:
                g["hr"] = hold
                g["face"] = "lick"
                p = seg(t, GL_L0, GL_L1)
                r = 1 - seg(t, GL_L1, GL_L1 + 0.06)
                k = math.sin(math.pi * cl(p * 1.05)) if p < 1 else 0
                tip = (lerp(m[0] + 20, GX0 + 80, cl(p * 3)), m[1] - 10 - 140 * eio(p) * r)
                g["tongue"] = (m[0] + 4, m[1] + 4, tip[0], tip[1], 40)
            else:
                p = eio(seg(t, GL_L1 + 0.06, GL_DOWN))
                g["hr"] = lerp2((GX0 + 98, GY0 + 52), wedge_pos(270), p)
                g["x"] += 30 * p
            return g
        if t < GL_BACK:
            p = eio(seg(t, GL_DOWN, GL_BACK))
            g["hr"] = lerp2(wedge_pos(270), G_REST, p)
            g["x"] += 30 * (1 - p)
            g["ex"] = "smug"
            return g
        if t < NL_L0:
            g["ex"] = "smug" if t < 5.55 else "suspicious"
            g["look"] = (1, 0)
            return g
        if t < T_BLEH:
            g["ex"] = "shock"
            g["look"] = (1, -0.2)
            g["sx"], g["sy"] = squash(t, NL_L0, 0.25, 0.12)
            return g
        g["face"] = "bleh"
        g["green"] = 1 - seg(t, T_BLEH1 - 0.1, T_ANG)
        g["x"] += 6 * math.sin(t * 70) * (1 - seg(t, T_BLEH + 0.3, T_BLEH1))
        g["rot"] = 4 * math.sin(t * 50) * (1 - seg(t, T_BLEH + 0.3, T_BLEH1))
        return g
    # ---- attack
    if t < T_LUNGE:
        g["ex"] = "angry"
        g["red"] = 0.55 * seg(t, T_ANG, T_ANG + 0.15)
        g["look"] = (1, 0)
        c = eio(seg(t, T_CROUCH, T_LUNGE))
        g["sx"], g["sy"] = 1 + 0.1 * c, 1 - 0.12 * c
        g["y"] = GY0 + GR * (1 - g["sy"])
        return g
    if t < T_BONK:
        p = seg(t, T_LUNGE, T_BONK)
        g["x"], g["y"] = arc(eout(p), (GX0, GY0), (452, 1105), 60)
        g["rot"] = 18 * p
        g["ex"] = "angry"
        g["red"] = 0.55
        g["look"] = (1, 0)
        g["hr"] = (g["x"] + 40 + 30 * p, lerp(g["y"] + 80, 1214, p))
        return g
    if t < T_UP:
        if t < T_REB:
            p = seg(t, T_BONK, T_REB)
            g["x"], g["y"] = arc(p, (452, 1105), (GX0, GY0), 120)
            g["rot"] = lerp(18, -360, eout(p))
        else:
            g["sx"], g["sy"] = squash(t, T_REB, 0.25, 0.2)
            g["y"] = GY0 + GR * (1 - g["sy"])
        g["face"] = "dizzy"
        return g
    if t < T_LEAP:
        g["ex"] = "shock"
        g["look"] = (0.6, -1)
        g["sx"], g["sy"] = squash(t, T_UP, 0.18, 0.15)
        g["y"] = GY0 + GR * (1 - g["sy"])
        return g
    if t < T_CHOMP:
        p = seg(t, T_LEAP, T_CHOMP)
        g["x"], g["y"] = arc(eout(p), (GX0, GY0), G_AIR, 90)
        g["face"] = "chomp"
        g["rot"] = -10 * math.sin(math.pi * p)
        return g
    if t < T_FLOOR:
        p = ein(seg(t, T_CHOMP, T_FLOOR))
        g["x"], g["y"] = lerp2(G_AIR, G_FLOOR, p)
        g["face"] = "bite"
        g["sy"] = 1 + 0.08 * p
        g["sx"] = 1 - 0.05 * p
        g["floor"] = True
        return g
    if t < T_SLIP:
        off, sep = tug_off(t)
        g["x"] = G_FLOOR[0] + off - sep
        g["rot"] = -10 - 4 * math.sin(t * 40)
        sx, sy = squash(t, T_FLOOR, 0.3, 0.25)
        g["sx"], g["sy"] = sx, sy
        g["y"] = G_FLOOR[1] + GR * (1 - sy)
        g["face"] = "bite"
        g["red"] = 0.75 * seg(t, T_FLOOR, T_SLIP)
        g["floor"] = True
        return g
    if t < T_SIT1:
        g["floor"] = True
        x1 = 330.0
        if t < T_SIT0:
            p = eout(seg(t, T_SLIP, T_SLIP + 0.25))
            off, sep = tug_off(T_SLIP)
            g["x"] = lerp(G_FLOOR[0] + off - sep, x1, p)
            g["rot"] = lerp(-12, -78, p)
            g["sy"] = 1 - 0.1 * p
            g["y"] = G_FLOOR[1] + GR * 0.1 * p
            g["ex"] = "shock"
            fall = seg(t, T_SLIP + 0.3, T_SPLAT)
            g["look"] = (0.6, -1) if t < SL2_APEX else (0.8, 1)
        else:
            p = eback(seg(t, T_SIT0, T_SIT1))
            g["x"] = x1
            g["rot"] = lerp(-78, 0, p)
            g["y"] = G_FLOOR[1] + GR * 0.1 * (1 - p)
            g["ex"] = "shock"
            g["look"] = (1, 1)
        return g
    if t < T_LUNGE2:
        g["floor"] = True
        g["x"] = 330.0
        g["y"] = G_FLOOR[1]
        if t < T_DING2:
            g["face"] = "sad"
            g["look"] = (1, 1)
            g["sy"] = 1 - 0.04 * seg(t, T_SIT1, 12.0)
            g["y"] = G_FLOOR[1] + GR * (1 - g["sy"])
            return g
        if t < T_EYE2:
            g["ex"] = "shock"
            g["look"] = (1, -1)
            g["sx"], g["sy"] = squash(t, T_DING2 + 0.05, 0.25, 0.16)
            g["y"] = G_FLOOR[1] + GR * (1 - g["sy"])
            return g
        g["ex"] = "suspicious" if t >= T_NARROW2 else "grumpy"
        g["look"] = (1, 0)
        c = eio(seg(t, T_LUNGE2 - 0.15, T_LUNGE2))
        g["sx"], g["sy"] = 1 + 0.08 * c, 1 - 0.1 * c
        g["y"] = G_FLOOR[1] + GR * (1 - g["sy"])
        return g
    # final lunge + lick
    g["behind"] = True
    gfin = (360.0, 1110.0)
    if t < T_LAND2:
        p = seg(t, T_LUNGE2, T_LAND2)
        g["x"], g["y"] = arc(eout(p), (330.0, G_FLOOR[1]), gfin, 160)
        g["ex"] = "angry"
        g["look"] = (1, 0.4)
        return g
    g["x"], g["y"] = gfin
    sx, sy = squash(t, T_LAND2, 0.25, 0.15)
    g["sx"], g["sy"] = sx, sy
    g["y"] = gfin[1] + GR * (1 - sy)
    m = g_mouth(g)
    p = seg(t, T_LK0, T_LK1)
    reach = math.sin(math.pi * 0.5 * cl(p * 1.6)) if p < 0.62 else lerp(1, 0.72, eio(seg(p, 0.62, 1)))
    tipx = lerp(m[0] + 10, 528, reach)
    tipy = lerp(m[1] + 6, 1206, reach)
    g["tongue"] = (m[0] + 2, m[1] + 4, tipx, tipy, 40) if t >= T_LK0 else None
    g["face"] = "lick" if t < T_LK1 else "lickglare"
    g["look"] = (1, 0)
    return g


def nibbo_state(t):
    n = N0()
    if t < T_R1:
        n["look"] = (-0.9, -0.3) if t < T_PIZ1 else (-0.9, 0.3)
        if t >= T_SEE:
            n["ex"] = "wow"
            n["sx"], n["sy"] = squash(t, T_SEE, 0.25, 0.14)
        n["y"] = NY0 + NR * (1 - n["sy"])
        return n
    if t < 1.95:
        m = n_mouth(n)
        n["face"] = "sly"
        n["look"] = (-1, 0.4)
        if t < N1_GRAB:
            p = eio(seg(t, T_R1, N1_GRAB))
            n["hl"] = lerp2(N_REST, wedge_pos(0), p)
            n["x"] -= 14 * p
            return n
        if t < N1_DING:
            b = n1_bite(t)
            sl = 0.85
            cx = m[0] - (70 - 140 * b) * sl
            p = eio(seg(t, N1_GRAB, N1_MOUTH))
            hold = (cx - 62 * sl, m[1] + 4)
            n["hl"] = lerp2(wedge_pos(0), hold, p)
            n["x"] -= 14 * (1 - p)
            n["face"] = "nibble" if t >= N1_T0 else "sly"
            return n
        p = seg(t, N1_DING, N1_DING + 0.16)
        n["face"] = None
        n["ex"] = "joy"
        n["hl"] = lerp2((m[0] - 30, m[1]), N_REST, eio(p)) if p < 1 else None
        n["sx"], n["sy"] = squash(t, N1_DING, 0.25, 0.12)
        n["y"] = NY0 + NR * (1 - n["sy"])
        return n
    if t < T_LAST:
        m = n_mouth(n)
        n["face"] = "sly"
        n["look"] = (-1, 0.3)
        front_l = (n["x"] - 150, n["y"] + 52)
        front_r = (n["x"] + 0, n["y"] + 56)
        if t < N2_0:
            return n
        if t < N2_GRAB:
            if t < N2_G1:
                n["hl"] = lerp2(N_REST, wedge_pos(45), eio(seg(t, N2_0, N2_G1)))
            else:
                n["hl"] = lerp2(wedge_pos(45), wedge_pos(315), eio(seg(t, N2_G1, N2_GRAB)))
            n["x"] -= 16 * seg(t, N2_0, N2_G1)
            return n
        if t < N2_CLAP:
            p = eio(seg(t, N2_GRAB, N2_BACK))
            n["x"] -= 16 * (1 - p)
            n["hl"] = lerp2(wedge_pos(315), front_l, p)
            n["hr"] = lerp2((n["x"] + 90, n["y"] + 60), front_r, p)
            return n
        if t < N2_SL0:
            n["face"] = "cozy"
            # rolling: hands roll back and forth
            k = math.sin((t - N2_CLAP) * 40) * 8
            n["hl"] = (front_l[0], front_l[1] + k)
            n["hr"] = (front_r[0], front_r[1] - k)
            return n
        if t < N2_SL1 + 0.05:
            p = seg(t, N2_SL0, N2_SL1)
            far = m[0] - 175 * (1 - eio(p))
            n["face"] = "slurp"
            n["hl"] = (far, m[1] + 4) if p < 0.85 else None
            n["sy"] = 1 + 0.03 * math.sin(t * 40)
            return n
        n["face"] = "cozy"
        n["sx"], n["sy"] = squash(t, N2_BURP, 0.25, 0.15)
        n["y"] = NY0 + NR * (1 - n["sy"])
        return n
    if t < T_ANG:
        n["look"] = (-1, 0.2)
        if t < T_EYE:
            n["ex"] = "wow"
            n["sx"], n["sy"] = squash(t, T_LAST, 0.25, 0.14)
            n["y"] = NY0 + NR * (1 - n["sy"])
            return n
        if t < GL_L0:
            n["face"] = "sly" if t >= T_NARROW else "frown"
            n["look"] = (-1, 0)
            return n
        if t < GL_DOWN + 0.15:
            n["face"] = "gasp"
            n["look"] = (-1, -0.3)
            return n
        if t < NL_R0:
            n["face"] = "frown"
            n["look"] = (-1, 0.2)
            return n
        m = n_mouth(n)
        if t < NL_GRAB:
            p = eio(seg(t, NL_R0, NL_GRAB))
            n["hl"] = lerp2(N_REST, wedge_pos(270), p)
            n["x"] -= 30 * p
            n["face"] = "sly"
            return n
        if t < NL_DOWN:
            hold = (NX0 - 92, NY0 + 44)
            n["face"] = "sly"
            if t < NL_UP:
                p = eio(seg(t, NL_GRAB, NL_UP))
                n["x"] -= 30 * (1 - p)
                n["hl"] = lerp2(wedge_pos(270), hold, p)
            elif t < NL_L1 + 0.05:
                n["hl"] = hold
                n["face"] = "lick"
                p = seg(t, NL_L0, NL_L1)
                ph = (p * 3) % 1
                up = math.sin(math.pi * ph) if p < 1 else 0
                tip = (lerp(m[0] - 10, NX0 - 72, cl(p * 4)) - 6 * math.sin(p * 20), m[1] - 10 - 110 * up)
                n["tongue"] = (m[0], m[1] + 3, tip[0], tip[1], 26)
            else:
                p = eio(seg(t, NL_L1 + 0.05, NL_DOWN))
                n["hl"] = lerp2(hold, wedge_pos(270), p)
                n["x"] -= 30 * p
            return n
        if t < NL_BACK:
            p = eio(seg(t, NL_DOWN, NL_BACK))
            n["hl"] = lerp2(wedge_pos(270), N_REST, p)
            n["x"] -= 30 * (1 - p)
            n["face"] = "cozy"
            return n
        n["face"] = "cozy"
        return n
    if t < T_LUNGE:
        n["face"] = "frown"
        n["look"] = (-1, 0)
        c = eio(seg(t, T_CROUCH, T_LUNGE))
        n["sx"], n["sy"] = 1 + 0.1 * c, 1 - 0.12 * c
        n["y"] = NY0 + NR * (1 - n["sy"])
        return n
    if t < T_BONK:
        p = seg(t, T_LUNGE, T_BONK)
        n["x"], n["y"] = arc(eout(p), (NX0, NY0), (634, 1110), 60)
        n["rot"] = -18 * p
        n["face"] = "frown"
        n["look"] = (-1, 0)
        return n
    if t < T_UP:
        if t < T_REB:
            p = seg(t, T_BONK, T_REB)
            n["x"], n["y"] = arc(p, (634, 1110), (NX0, NY0), 120)
            n["rot"] = lerp(-18, 360, eout(p))
        else:
            n["sx"], n["sy"] = squash(t, T_REB, 0.25, 0.2)
            n["y"] = NY0 + NR * (1 - n["sy"])
        n["ex"] = "dizzy"
        return n
    if t < T_LEAP:
        n["ex"] = "wow"
        n["look"] = (-0.6, -1)
        n["sx"], n["sy"] = squash(t, T_UP, 0.18, 0.15)
        n["y"] = NY0 + NR * (1 - n["sy"])
        return n
    if t < T_CHOMP:
        p = seg(t, T_LEAP, T_CHOMP)
        n["x"], n["y"] = arc(eout(p), (NX0, NY0), N_AIR, 90)
        n["face"] = "chomp"
        n["look"] = (-1, -0.5)
        n["rot"] = 10 * math.sin(math.pi * p)
        return n
    if t < T_FLOOR:
        p = ein(seg(t, T_CHOMP, T_FLOOR))
        n["x"], n["y"] = lerp2(N_AIR, N_FLOOR, p)
        n["face"] = "bite"
        n["look"] = (-1, 0)
        n["floor"] = True
        return n
    if t < T_SLIP:
        off, sep = tug_off(t)
        n["x"] = N_FLOOR[0] + off + sep
        n["rot"] = 10 + 4 * math.sin(t * 43)
        sx, sy = squash(t, T_FLOOR, 0.3, 0.25)
        n["sx"], n["sy"] = sx, sy
        n["y"] = N_FLOOR[1] + NR * (1 - sy)
        n["face"] = "bite" if seg(t, T_FLOOR, T_SLIP) < 0.5 else "strain"
        n["look"] = (-1, 0)
        n["floor"] = True
        return n
    if t < T_SIT1:
        n["floor"] = True
        x1 = 760.0
        if t < T_SIT0:
            p = eout(seg(t, T_SLIP, T_SLIP + 0.25))
            off, sep = tug_off(T_SLIP)
            n["x"] = lerp(N_FLOOR[0] + off + sep, x1, p)
            n["rot"] = lerp(12, 78, p)
            n["y"] = N_FLOOR[1] + 8 * p
            n["face"] = "gasp"
            n["look"] = (-0.5, -1) if t < SL2_APEX else (-0.8, 1)
        else:
            p = eback(seg(t, T_SIT0, T_SIT1))
            n["x"] = x1
            n["rot"] = lerp(78, 0, p)
            n["y"] = N_FLOOR[1] + 8 * (1 - p)
            n["face"] = "gasp"
            n["look"] = (-1, 1)
        return n
    if t < T_LUNGE2:
        n["floor"] = True
        n["x"] = 760.0
        n["y"] = N_FLOOR[1]
        if t < T_DING2:
            n["face"] = "sad"
            return n
        if t < T_EYE2:
            n["ex"] = "wow"
            n["look"] = (-1, -1)
            n["sx"], n["sy"] = squash(t, T_DING2 + 0.05, 0.25, 0.16)
            n["y"] = N_FLOOR[1] + NR * (1 - n["sy"])
            return n
        n["face"] = "sly" if t >= T_NARROW2 else "frown"
        n["look"] = (-1, 0)
        c = eio(seg(t, T_LUNGE2 - 0.15, T_LUNGE2))
        n["sx"], n["sy"] = 1 + 0.08 * c, 1 - 0.1 * c
        n["y"] = N_FLOOR[1] + NR * (1 - n["sy"])
        return n
    n["behind"] = True
    nfin = (720.0, 1122.0)
    if t < T_LAND2:
        p = seg(t, T_LUNGE2, T_LAND2)
        n["x"], n["y"] = arc(eout(p), (760.0, N_FLOOR[1]), nfin, 160)
        n["face"] = "frown"
        n["look"] = (-1, 0.4)
        return n
    sx, sy = squash(t, T_LAND2 + 0.02, 0.25, 0.15)
    n["x"] = nfin[0]
    n["sx"], n["sy"] = sx, sy
    n["y"] = nfin[1] + NR * (1 - sy)
    m = n_mouth(n)
    p = seg(t, T_LK0 + 0.03, T_LK1)
    reach = math.sin(math.pi * 0.5 * cl(p * 1.6)) if p < 0.62 else lerp(1, 0.72, eio(seg(p, 0.62, 1)))
    tipx = lerp(m[0] - 8, 556, reach)
    tipy = lerp(m[1] + 6, 1206, reach)
    n["tongue"] = (m[0], m[1] + 3, tipx, tipy, 30) if t >= T_LK0 + 0.03 else None
    n["face"] = "lick" if t < T_LK1 else "licksly"
    n["look"] = (-1, 0)
    return n


# ---------------------------------------------------------------- the last slice
def last_slice(t, g, n):
    """returns ('pizza'|'free'|'between'|'splat'|None, params)."""
    if t < GL_GRAB:
        return "pizza", None
    lying = (wedge_pos(270)[0], wedge_pos(270)[1] - 2, 90.0, 0.95, 0.38)
    if t < GL_DOWN:
        gh = (GX0 + 80, GY0 - 8, -90.0, 0.9, 1.0)
        if t < GL_UP:
            p = eio(seg(t, GL_GRAB, GL_UP))
            return "free", (lerp(lying[0], gh[0], p), lerp(lying[1], gh[1], p), lerp(90, 270, p), lerp(0.95, 0.9, p), lerp(0.38, 1, p), 0.0)
        if t < GL_L1 + 0.06:
            return "free", gh[:5] + (seg(t, GL_L0 + 0.1, GL_L1),)
        p = eio(seg(t, GL_L1 + 0.06, GL_DOWN))
        return "free", (lerp(gh[0], lying[0], p), lerp(gh[1], lying[1], p), lerp(270, 90, p), lerp(0.9, 0.95, p), lerp(1, 0.38, p), 1.0)
    if t < NL_GRAB:
        return "free", lying + (1.0,)
    if t < NL_DOWN:
        nh = (NX0 - 72, NY0 - 32, -90.0, 0.85, 1.0)
        if t < NL_UP:
            p = eio(seg(t, NL_GRAB, NL_UP))
            return "free", (lerp(lying[0], nh[0], p), lerp(lying[1], nh[1], p), lerp(90, -90, p), lerp(0.95, 0.85, p), lerp(0.38, 1, p), 1.0)
        if t < NL_L1 + 0.05:
            return "free", nh + (1.0,)
        p = eio(seg(t, NL_L1 + 0.05, NL_DOWN))
        return "free", (lerp(nh[0], lying[0], p), lerp(nh[1], lying[1], p), lerp(-90, 90, p), lerp(0.85, 0.95, p), lerp(1, 0.38, p), 1.0)
    if t < T_BONK + 0.02:
        return "free", lying + (1.0,)
    if t < T_CHOMP:
        st = (lying[0], lying[1])
        p = seg(t, T_BONK + 0.02, T_CHOMP)
        mid = (543.0, 1066.0)
        k = (SL_APEX - T_BONK) / (T_CHOMP - T_BONK)
        if p < k:
            q = eout(p / k)
            x, y = lerp(st[0], 540, q), lerp(st[1], 930, q)
        else:
            q = ein((p - k) / (1 - k))
            x, y = lerp(540, mid[0], q), lerp(930, mid[1], q)
        fy = lerp(0.38, 1.0, cl(p * 4))
        return "free", (x, y, 90 + 630 * eout(p), lerp(0.95, 1.3, p), fy, 1.0)
    if t < T_SLIP:
        return "between", (g_mouth(g), n_mouth(n))
    if t < T_SPLAT:
        p = seg(t, T_SLIP, T_SPLAT)
        k = (SL2_APEX - T_SLIP) / (T_SPLAT - T_SLIP)
        gm, nm = (G_FLOOR[0] + 22, G_FLOOR[1] + 68), (N_FLOOR[0] - 15, N_FLOOR[1] + 32)
        sx0, sy0 = (gm[0] + nm[0]) / 2, (gm[1] + nm[1]) / 2
        if p < k:
            q = eout(p / k)
            x, y = lerp(sx0, 540, q), lerp(sy0, 1230, q)
        else:
            q = ein((p - k) / (1 - k))
            x, y = 540, lerp(1230, 1700, q)
        return "free", (x, y, 0 + 900 * p, 1.35, 1.0, 1.0)
    return "splat", None


# ---------------------------------------------------------------- world
def world_back(t):
    o = [f'<rect x="-800" y="-900" width="2700" height="{FB+900:.0f}" fill="#f3dcb0"/>']
    # soft vertical wallpaper stripes
    for k in range(-8, 26):
        x = k * 80
        o.append(f'<rect x="{x}" y="-900" width="34" height="{FB+900-280:.0f}" fill="#efd3a2" opacity="0.7"/>')
    # brick arch area behind the oven
    bx0, bx1, by0, by1 = 250, 830, 720, 1160
    o.append(f'<path d="M{bx0} {by1} V{by0+120} Q {bx0} {by0} {(bx0+bx1)/2} {by0} Q {bx1} {by0} {bx1} {by0+120} V{by1}Z" fill="#b8553a" stroke="{OL}" stroke-width="7"/>')
    cid = "brk"
    o.append(f'<clipPath id="{cid}"><path d="M{bx0} {by1} V{by0+120} Q {bx0} {by0} {(bx0+bx1)/2} {by0} Q {bx1} {by0} {bx1} {by0+120} V{by1}Z"/></clipPath>')
    br = []
    for r in range(0, 16):
        y = by0 + r * 30
        off = 0 if r % 2 == 0 else 40
        for c in range(-1, 9):
            x = bx0 + off + c * 80
            col = ("#c8643c", "#b5523a", "#d07048")[(r * 3 + c) % 3]
            br.append(f'<rect x="{x+3}" y="{y+3}" width="74" height="24" rx="4" fill="{col}"/>')
    o.append(f'<g clip-path="url(#{cid})">{"".join(br)}</g>')
    # wainscot + rail
    o.append(f'<rect x="-800" y="1160" width="2700" height="{FB-1160:.0f}" fill="#2f6e57"/>')
    for k in range(-8, 24):
        o.append(f'<rect x="{k*110+12}" y="1186" width="86" height="{FB-1214:.0f}" rx="6" fill="none" stroke="#4a8a70" stroke-width="5"/>')
    o.append(f'<rect x="-800" y="1150" width="2700" height="20" fill="#8a5a34" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-800" y="{FB-18:.0f}" width="2700" height="22" fill="#5a3a22" stroke="{OL}" stroke-width="5"/>')
    # menu board (icons only) left
    o.append(f'<g transform="translate(60 930)"><rect x="-10" y="-10" width="200" height="200" rx="12" fill="#8a5a34" stroke="{OL}" stroke-width="6"/>'
             '<rect x="4" y="4" width="172" height="172" rx="6" fill="#2b3a35"/>'
             '<g transform="translate(52 52) rotate(-90) scale(0.42)"><path d="M70 0 L-60 -48 Q-70 0 -60 48 Z" fill="#ffcf4a" stroke="#fff" stroke-width="6"/>'
             '<circle cx="-24" cy="-12" r="10" fill="#e8502a"/><circle cx="-20" cy="18" r="9" fill="#e8502a"/><path d="M-60 -50 Q-82 0 -60 50" fill="none" stroke="#e0a050" stroke-width="16" stroke-linecap="round"/></g>'
             '<circle cx="110" cy="40" r="5" fill="#fff" opacity="0.7"/><circle cx="130" cy="40" r="5" fill="#fff" opacity="0.7"/><circle cx="150" cy="40" r="5" fill="#fff" opacity="0.7"/>'
             '<g transform="translate(52 128)"><path d="M-22 -26 h44 l-6 52 h-32z" fill="#7fd0ff" stroke="#fff" stroke-width="4"/><path d="M6 -26 l10 -16" stroke="#ff5a6e" stroke-width="5"/></g>'
             '<circle cx="110" cy="128" r="5" fill="#fff" opacity="0.7"/><circle cx="130" cy="128" r="5" fill="#fff" opacity="0.7"/><circle cx="150" cy="128" r="5" fill="#fff" opacity="0.7"/></g>')
    # shelf with cans + bottle + basil right
    o.append(f'<rect x="850" y="1060" width="230" height="16" rx="4" fill="#8a5a34" stroke="{OL}" stroke-width="5"/>')
    for k, x in enumerate((878, 930)):
        o.append(f'<rect x="{x}" y="986" width="44" height="74" rx="6" fill="#e2453a" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{x}" y="1006" width="44" height="30" fill="#fff6ec"/><circle cx="{x+22}" cy="1021" r="10" fill="#e2453a" stroke="#7a1a12" stroke-width="2"/>'
                 f'<path d="M{x+22} 1011 l-4 -5 M{x+22} 1011 l4 -5" stroke="#3fa45a" stroke-width="3"/>')
    o.append(f'<path d="M996 1060 V1004 q0 -14 10 -22 V954 h14 v28 q10 8 10 22 V1060Z" fill="#6aa53a" stroke="{OL}" stroke-width="5"/>'
             '<rect x="1004" y="1016" width="22" height="26" fill="#fff6c0"/>')
    o.append(f'<path d="M1040 1060 l6 -40 h40 l6 40z" fill="#d07048" stroke="{OL}" stroke-width="5"/>'
             f'<g stroke="{OL}" stroke-width="3">' + "".join(f'<ellipse cx="{1066+dx}" cy="{1004+dy}" rx="14" ry="9" fill="#4fae5a" transform="rotate({rr} {1066+dx} {1004+dy})"/>' for dx, dy, rr in ((-14, 0, -30), (14, -4, 30), (0, -16, 0))) + '</g>')
    # floor (checker in perspective)
    VP = (540.0, 600.0)
    ys = [FB]
    while ys[-1] < 2500:
        ys.append(VP[1] + (ys[-1] - VP[1]) * 1.09)
    o.append(f'<rect x="-800" y="{FB}" width="2700" height="1400" fill="#efe6d6"/>')
    tiles = []
    xs = list(range(-1100, 2300, 110))
    for i in range(len(ys) - 1):
        y0, y1 = ys[i], ys[i + 1]
        k0 = (y0 - VP[1]) / (FB - VP[1])
        k1 = (y1 - VP[1]) / (FB - VP[1])
        for j in range(len(xs) - 1):
            if (i + j) % 2:
                continue
            a, b = xs[j], xs[j + 1]
            p = [(VP[0] + (a - VP[0]) * k0, y0), (VP[0] + (b - VP[0]) * k0, y0), (VP[0] + (b - VP[0]) * k1, y1), (VP[0] + (a - VP[0]) * k1, y1)]
            tiles.append("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in p) + "Z")
    o.append(f'<path d="{" ".join(tiles)}" fill="#3b3348"/>')
    o.append(f'<rect x="-800" y="{FB}" width="2700" height="60" fill="#1a1028" opacity="0.12"/>')
    return "".join(o)


def oven(t):
    o = []
    x0, x1, y0, y1 = 340, 740, 868, 1048
    o.append(f'<rect x="{x0-30}" y="{y0+30}" width="{x1-x0+60}" height="{y1-y0+10}" fill="url(#glow)" opacity="0.6"/>')
    o.append(f'<path d="M{x0+30} {y0} L{x0+60} {y0-36} H{x1-60} L{x1-30} {y0}Z" fill="#c4ccd6" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="16" fill="url(#steel)" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<path d="M{x0+18} {y0+16} H{x1-18}" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.7"/>')
    # control panel
    for k, cx in enumerate((410, 470)):
        o.append(f'<circle cx="{cx}" cy="{y0+52}" r="20" fill="#3a3346" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{cx} {y0+52} l{12*math.cos(1.2+k):.1f} {-12*math.sin(1.2+k):.1f}" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
    blink = 1.0 if (t % 0.8) < 0.5 else 0.35
    o.append(f'<circle cx="530" cy="{y0+52}" r="10" fill="#ff3a2a" stroke="{OL}" stroke-width="4" opacity="{blink:.2f}"/>')
    # vent slots
    for k in range(5):
        o.append(f'<rect x="{588+k*26}" y="{y0+36}" width="14" height="34" rx="6" fill="#7f8a98"/>')
    # mouth with fire glow
    mx0, mx1, my0, my1 = 375, 705, 960, 1022
    fl = 0.85 + 0.15 * math.sin(t * 17) * math.sin(t * 7.3)
    o.append(f'<rect x="{mx0}" y="{my0}" width="{mx1-mx0}" height="{my1-my0}" rx="10" fill="#2a1410" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{mx0+8}" y="{my0+8}" width="{mx1-mx0-16}" height="{my1-my0-12}" rx="6" fill="url(#fire)" opacity="{fl:.2f}"/>')
    for k in range(7):
        xx = mx0 + 30 + k * 46
        hh = 20 + 10 * math.sin(t * 13 + k * 1.7)
        o.append(f'<path d="M{xx-12} {my1-4} Q {xx} {my1-4-hh*2:.0f} {xx+12} {my1-4}Z" fill="#fff2a0" opacity="0.6"/>')
    # conveyor belt lip
    o.append(f'<rect x="{mx0-20}" y="{my1-6}" width="{mx1-mx0+40}" height="20" rx="6" fill="#6a7482" stroke="{OL}" stroke-width="5"/>')
    sh = (t * 60) % 18
    o.append(f'<clipPath id="beltc"><rect x="{mx0-16}" y="{my1-4}" width="{mx1-mx0+32}" height="16"/></clipPath>'
             f'<g clip-path="url(#beltc)">' + "".join(f'<path d="M{mx0-20+k*18+sh:.1f} {my1-4} v16" stroke="#a9b4c1" stroke-width="4"/>' for k in range(int((mx1 - mx0 + 40) / 18) + 1)) + '</g>')
    return "".join(o)


def chute():
    a = (405, 1030)
    b = (675, 1030)
    c = (705, 1160)
    d = (375, 1160)
    return (f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]} L{c[0]} {c[1]} L{d[0]} {d[1]}Z" fill="#d6dde5" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{a[0]+30} {a[1]+14} L{d[0]+40} {d[1]-8}" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.6"/>'
            f'<path d="M{a[0]} {a[1]} L{d[0]} {d[1]} M{b[0]} {b[1]} L{c[0]} {c[1]}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M{a[0]} {a[1]} L{d[0]} {d[1]} M{b[0]} {b[1]} L{c[0]} {c[1]}" stroke="#b8c2ce" stroke-width="8" stroke-linecap="round"/>')


def table():
    cx, cy = TOP
    rx, ry = 200, 66
    o = []
    # pedestal + foot
    o.append(f'<rect x="{cx-22}" y="{cy+40}" width="44" height="{1508-cy-40:.0f}" fill="#3a3346" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<ellipse cx="{cx}" cy="1510" rx="120" ry="22" fill="#3a3346" stroke="{OL}" stroke-width="6"/>')
    # tablecloth skirt with wavy hem
    hem = " ".join(f"Q {cx-rx-8 + (i+0.5)*(2*rx+16)/9:.0f} {cy+118 + (14 if i%2 else -4)} {cx-rx-8 + (i+1)*(2*rx+16)/9:.0f} {cy+108}" for i in range(9))
    o.append(f'<path d="M{cx-rx-8} {cy} L{cx-rx-8} {cy+108} {hem} L{cx+rx+8} {cy}Z" fill="url(#check2)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M{cx-rx-8} {cy+108} {hem}" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.5"/>')
    o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx+8}" ry="{ry}" fill="url(#check)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<ellipse cx="{cx-60}" cy="{cy-24}" rx="90" ry="18" fill="#ffffff" opacity="0.18"/>')
    # salt shaker + chili flakes shaker on the table (right back)
    o.append(f'<g transform="translate({cx+168} {cy-18})"><rect x="-14" y="-40" width="28" height="44" rx="8" fill="#e8f4ff" stroke="{OL}" stroke-width="4"/><rect x="-14" y="-50" width="28" height="14" rx="5" fill="#c8d0da" stroke="{OL}" stroke-width="4"/>'
             '<circle cx="-4" cy="-16" r="3" fill="#e2453a"/><circle cx="5" cy="-8" r="3" fill="#e2453a"/><circle cx="2" cy="-24" r="2.5" fill="#e2453a"/></g>')
    return "".join(o)


def stool(x):
    o = []
    for dx in (-56, 56):
        o.append(f'<path d="M{x+dx*0.7:.0f} {STOOL+10} L{x+dx:.0f} 1528" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M{x+dx*0.7:.0f} {STOOL+10} L{x+dx:.0f} 1528" stroke="#c8d0da" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<path d="M{x-46} 1470 H{x+46}" stroke="{OL}" stroke-width="14" stroke-linecap="round"/><path d="M{x-46} 1470 H{x+46}" stroke="#c8d0da" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{x}" cy="{STOOL+16}" rx="88" ry="22" fill="#a8242a" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{x}" cy="{STOOL+6}" rx="88" ry="22" fill="#e2453a" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{x-24}" cy="{STOOL}" rx="30" ry="7" fill="#ff8a7a" opacity="0.7"/>')
    return "".join(o)


# ---------------------------------------------------------------- pizza 1 / 2 state
REMOVE = {180: G1_GRAB, 0: N1_GRAB, 135: G2_W[0], 225: G2_W[1], 90: G2_W[2], 45: N2_G1, 315: N2_GRAB, 270: GL_GRAB}


def pizza1_present(t):
    return [c for c in WEDGES if t < REMOVE[c]]


def pizza_slide(t, t0, t1):
    p = seg(t, t0, t1)
    q = p * p
    x = PZ[0]
    y = lerp(1012, PZ[1], q)
    s = lerp(0.82, 1.0, q)
    sq = 1.0
    if t1 <= t < t1 + 0.2:
        sq = 1 - 0.12 * math.sin(math.pi * seg(t, t1, t1 + 0.2))
    return x, y, s, sq


def tray_state(t):
    """tray 1 (flies away at the bonk)."""
    if t < T_BONK + 0.02:
        return PZ[0], PZ[1], 0.0
    p = seg(t, T_BONK + 0.02, 8.35)
    x, y = arc(p, (PZ[0], PZ[1]), (1400, 1250), 420)
    return x, y, 640 * p


# ---------------------------------------------------------------- drawing characters
def draw_grumpo(ctx, g, t):
    o = []
    gx, gy = g["x"], g["y"]
    if g["floor"]:
        o.append(shadow(gx, FY + 4, 140, max(0.3, 1 - (FY - GR - gy) / 500)))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, gx, gy, GS, ex, g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["green"] > 0:
        o.append(f'<g transform="translate({gx:.1f} {gy:.1f}) rotate({g["rot"]:.1f}) scale({GS*g["sx"]:.3f} {GS*g["sy"]:.3f})">'
                 f'<circle r="126" fill="#7fcf6a" opacity="{0.55*g["green"]:.2f}"/></g>')
    if g["face"]:
        o.append(g_face(gx, gy, GS, g["rot"], g["sx"], g["sy"], g["face"], t, g["red"], g["green"], g["bulge"]))
    return "".join(o)


def draw_g_arms(g, held=""):
    o = []
    gx, gy = g["x"], g["y"]
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        sx_ = gx + side * GR * 0.8
        sy_ = gy + 34
        o.append(arm(sx_, sy_, hp[0], hp[1], INK, 12, 16))
    o.append(held)
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is not None:
            o.append(hand(hp[0], hp[1], GFILL, 16))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    o = []
    nx, ny = n["x"], n["y"]
    if n["floor"]:
        o.append(shadow(nx, FY + 4, 118, max(0.3, 1 - (FY - NR - ny) / 500)))
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, nx, ny, NR, ex, rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(nx, ny, NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"]))
    return "".join(o)


def draw_n_arms(n, held=""):
    o = []
    nx, ny = n["x"], n["y"]
    for side, hp in ((-1, n["hl"]), (1, n["hr"])):
        if hp is None:
            continue
        sx_ = nx + side * NR * 0.78
        sy_ = ny + 30
        o.append(arm(sx_, sy_, hp[0], hp[1], NS, 9, 14))
    o.append(held)
    for side, hp in ((-1, n["hl"]), (1, n["hr"])):
        if hp is not None:
            o.append(hand(hp[0], hp[1], NB, 13))
    return "".join(o)


def g_held(ctx, g, t):
    """slices Grumpo is holding (rounds 1-2)."""
    if G1_GRAB <= t < 1.62:
        m = g_mouth(g)
        b = g1_bite(t)
        sl = 0.95
        if t < G1_MOUTH:
            p = eio(seg(t, G1_GRAB, G1_MOUTH))
            hx, hy = g["hr"]
            return slice_svg(ctx, hx - 64 * sl, hy, lerp(160, 180, p), sl, 0, 0, lerp(0.5, 1, p))
        cx = m[0] + (70 - 140 * b) * sl
        return slice_svg(ctx, cx, m[1], 180, sl, b)
    if G2_W[0] <= t < G2_STUFF1:
        nst = 1 + (t >= G2_W[1]) + (t >= G2_W[2])
        hx, hy = g["hr"]
        if t < G2_STUFF0:
            fy = lerp(0.5, 1, seg(t, G2_W[2], G2_BACK))
            return f'<g transform="translate({hx-60:.1f} {hy:.1f}) scale(1 {fy:.2f})">' + stack_svg(ctx, 0, 0, nst, 0.92) + '</g>'
        p = eio(seg(t, G2_STUFF0, G2_STUFF1))
        m = g_mouth(g)
        x = lerp(hx - 60, m[0] + 4, p)
        y = lerp(hy, m[1], p)
        s = lerp(0.92, 0.3, p)
        return stack_svg(ctx, x, y + 12, 3, s)
    return ""


def n_held(ctx, n, t):
    if N1_GRAB <= t < N1_DING:
        m = n_mouth(n)
        sl = 0.85
        if t < N1_MOUTH:
            p = eio(seg(t, N1_GRAB, N1_MOUTH))
            hx, hy = n["hl"]
            return slice_svg(ctx, hx + 62 * sl, hy, lerp(20, 0, p), sl, 0, 0, lerp(0.5, 1, p))
        b = n1_bite(t)
        cx = m[0] - (70 - 140 * b) * sl
        return slice_svg(ctx, cx, m[1], 0, sl, b)
    if N2_G1 <= t < N2_SL1 + 0.05:
        m = n_mouth(n)
        if t < N2_CLAP:
            hx, hy = n["hl"]
            k = 1 + (t >= N2_GRAB)
            fy = lerp(0.5, 1, seg(t, N2_GRAB, N2_BACK))
            return f'<g transform="translate({hx+50:.1f} {hy:.1f}) scale(1 {fy:.2f})">' + stack_svg(ctx, 0, 0, k, 0.8, 0) + '</g>'
        if t < N2_ROLL1:
            p = eio(seg(t, N2_CLAP + 0.02, N2_ROLL1))
            cx, cy = (n["hl"][0] + n["hr"][0]) / 2, (n["hl"][1] + n["hr"][1]) / 2
            o = []
            if p < 1:
                o.append(f'<g opacity="{1-p:.2f}">' + stack_svg(ctx, cx, cy, 2, 0.8, 0) + '</g>')
            o.append(f'<g opacity="{p:.2f}">' + tube_svg(cx + 80, cy, cx - 80, t, t * 300) + '</g>')
            return "".join(o)
        if t < N2_SL0:
            cx, cy = (n["hl"][0] + n["hr"][0]) / 2, (n["hl"][1] + n["hr"][1]) / 2
            p = eio(seg(t, N2_ROLL1, N2_SL0))
            return tube_svg(lerp(cx + 80, m[0], p), lerp(cy, m[1], p), lerp(cx - 80, m[0] - 175, p), t, t * 300)
        p = eio(seg(t, N2_SL0, N2_SL1))
        far = m[0] - 175 * (1 - p)
        return tube_svg(m[0], m[1], far, t, -t * 900)
    return ""


# ---------------------------------------------------------------- camera
CK = [(0.0, (540, 1140, 1.42)), (3.5, (540, 1145, 1.42)), (4.1, (540, 1160, 1.46)), (7.35, (540, 1160, 1.46)),
      (7.7, (540, 1130, 1.42)), (8.5, (540, 1090, 1.4)), (9.05, (540, 1440, 1.4)), (10.3, (540, 1450, 1.42)),
      (10.75, (540, 1400, 1.4)), (11.3, (540, 1480, 1.45)), (12.05, (540, 1480, 1.47)), (12.35, (540, 1240, 1.3)),
      (13.3, (540, 1250, 1.35)), (14.2, (540, 1170, 1.48)), (15.3, (540, 1165, 1.52))]
SHAKES = [(T_PIZ1, 5, 0.15), (T_BONK, 14, 0.3), (T_CHOMP, 8, 0.2), (T_FLOOR, 16, 0.3), (T_SPLAT, 12, 0.3),
          (T_PIZ2, 6, 0.2), (T_LAND2, 10, 0.3), (G2_STUFF1, 6, 0.2)]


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


# ---------------------------------------------------------------- counter
def slices_left(t):
    if t < 1.55:
        return 8, None
    if t < N1_DING:
        return 7, 1.55
    if t < G2_STUFF1:
        return 6, N1_DING
    if t < N2_SL1:
        return 3, G2_STUFF1
    if t < T_SPLAT:
        return 1, N2_SL1
    if t < T_PIZ2:
        return 0, T_SPLAT
    return 8, T_PIZ2


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    L = [world_back(t), oven(t), chute()]
    g = grumpo_state(t)
    n = nibbo_state(t)
    mode, par = last_slice(t, g, n)

    # pizza sliding down the chute (behind the tray rim while sliding)
    L.append(stand_svg())
    L.append(table())
    L.append(stool(GX0))
    L.append(stool(NX0))

    # characters drawn behind the tray (final lick)
    if g["behind"]:
        L.append(draw_grumpo(ctx, g, t))
    if n["behind"]:
        L.append(draw_nibbo(ctx, n, t))

    # tray + pizza 1
    if t < 8.35:
        tx, ty, tr = tray_state(t)
        if t < T_PIZ1 + 0.2:
            x, y, s, sq = pizza_slide(t, T_PIZ0, T_PIZ1)
            L.append(tray_svg(x, y, 0, s))
            L.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f} {s*sq:.3f}) translate({-PZ[0]:.1f} {-PZ[1]:.1f})">'
                     + pizza_top(PZ[0], PZ[1], WEDGES) + '</g>')
        else:
            L.append(tray_svg(tx, ty, tr))
            if t < T_BONK:
                L.append(pizza_top(PZ[0], PZ[1], pizza1_present(t)))
    # pizza 2
    if t >= T_DING2:
        x, y, s, sq = pizza_slide(t, T_SLIDE2, T_PIZ2)
        L.append(tray_svg(x, y, 0, s))
        shine = seg(t, T_LK0 + 0.2, T_LK1)
        L.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f} {s*sq:.3f}) translate({-PZ[0]:.1f} {-PZ[1]:.1f})">'
                 + pizza_top(PZ[0], PZ[1], WEDGES, shine) + '</g>')

    # last slice lying on the tray
    if mode == "free" and t < T_BONK + 0.02 and par[4] < 0.5:
        L.append(slice_svg(ctx, par[0], par[1], par[2], par[3], 0, par[5], par[4]))
    if mode == "splat":
        L.append(splat_svg(540, 1712, seg(t, T_SPLAT, T_SPLAT + 0.6)))

    # characters (front)
    if not g["behind"]:
        L.append(draw_grumpo(ctx, g, t))
    if not n["behind"]:
        L.append(draw_nibbo(ctx, n, t))

    # held items + arms
    L.append(draw_g_arms(g, g_held(ctx, g, t)))
    L.append(draw_n_arms(n, n_held(ctx, n, t)))
    if mode == "free" and not (t < T_BONK + 0.02 and par[4] < 0.5):
        L.append(slice_svg(ctx, par[0], par[1], par[2], par[3], 0, par[5], par[4]))
        # re-draw the holding hand on top of the slice while licking
        if GL_GRAB <= t < GL_DOWN and g["hr"]:
            L.append(hand(g["hr"][0], g["hr"][1], GFILL, 16))
        if NL_GRAB <= t < NL_DOWN and n["hl"]:
            L.append(hand(n["hl"][0], n["hl"][1], NB, 13))
    if mode == "between":
        L.append(slice_between(ctx, par[0], par[1], 1.0))
    for st in (g, n):
        if st["tongue"]:
            L.append(tongue(*st["tongue"]))

    # ---------------- effects
    FX = []
    FX.append(symbol(GX0, GY0 - 190, "!", seg(t, T_SEE + 0.02, T_SEE + 0.55)))
    FX.append(symbol(NX0, NY0 - 175, "!", seg(t, T_SEE + 0.05, T_SEE + 0.6), "#ffb020"))
    FX.append(dust(PZ[0], PZ[1] + 20, seg(t, T_PIZ1, T_PIZ1 + 0.4), 0.8))
    # round 1 crumbs
    m = g_mouth(g)
    for c in G1_CH:
        FX.append(crumbs(m[0] + 20, m[1], seg(t, c, c + 0.5), 1))
    if N1_T0 <= t < N1_T1:
        nm = n_mouth(n)
        ph = (t * 9) % 1
        FX.append(crumbs(nm[0] - 10, nm[1] + 6, ph, -1, 3))
    FX.append(glint(n_mouth(n)[0] - 40, n_mouth(n)[1] - 30, seg(t, N1_DING, N1_DING + 0.35), 0.8))
    FX.append(impact(NX0 - 75, NY0 + 54, seg(t, N2_CLAP, N2_CLAP + 0.2), "#fff6a8"))
    FX.append(bubble_ring(n_mouth(n)[0], n_mouth(n)[1] - 10, seg(t, N2_BURP, N2_BURP + 0.5)))
    if G2_STUFF1 <= t < G2_GULP:
        FX.append(crumbs(m[0] + 30, m[1] - 10, seg(t, G2_STUFF1, G2_STUFF1 + 0.5), 1, 9))
    # speed lines while racing
    if 0.55 <= t < 3.4:
        FX.append(speed_lines(GX0 + 40, GY0 - 60, 0, 0.5 * math.sin(math.pi * seg(t, 0.55, 3.4))))
        FX.append(speed_lines(NX0 - 40, NY0 - 60, 180, 0.5 * math.sin(math.pi * seg(t, 0.55, 3.4))))
    # last slice glint + "!"
    wp = wedge_pos(270)
    FX.append(glint(wp[0] + 10, wp[1] - 16, seg(t, T_LAST - 0.05, T_LAST + 0.5), 1.1))
    FX.append(symbol(GX0, GY0 - 190, "!", seg(t, T_LAST + 0.03, T_LAST + 0.5)))
    FX.append(symbol(NX0, NY0 - 175, "!", seg(t, T_LAST + 0.06, T_LAST + 0.55), "#ffb020"))
    # eye contact zap line (short) at narrow
    if T_NARROW <= t < T_NARROW + 0.3:
        p = seg(t, T_NARROW, T_NARROW + 0.3)
        FX.append(f'<path d="M{GX0+70} {GY0+12} L{lerp(GX0+70, NX0-60, eout(p)):.0f} {GY0+16}" stroke="#ff3a2a" stroke-width="6" stroke-dasharray="18 12" opacity="{1-p:.2f}"/>')
    # lick sparkles on slice
    if GL_DOWN <= t < NL_GRAB:
        FX.append(glint(wp[0] - 20, wp[1] - 10, seg(t, GL_DOWN, GL_DOWN + 0.4), 0.6))
    if NL_DOWN <= t < T_BONK:
        FX.append(glint(wp[0] + 24, wp[1] - 12, seg(t, NL_DOWN, NL_DOWN + 0.4), 0.6))
    FX.append(disgust_lines(GX0, GY0 - 150, t, seg(t, T_BLEH, T_BLEH + 0.1) * (1 - seg(t, T_BLEH1 - 0.1, T_BLEH1))))
    # bonk
    FX.append(impact(543, 1108, seg(t, T_BONK, T_BONK + 0.28)))
    FX.append(impact(PZ[0] - 110, PZ[1] + 12, seg(t, T_BONK, T_BONK + 0.22), "#ffffff"))
    if T_LUNGE <= t < T_BONK:
        FX.append(speed_lines(g["x"] - 60, g["y"], 0, 0.9))
        FX.append(speed_lines(n["x"] + 60, n["y"], 180, 0.9))
    if T_REB <= t < T_UP:
        FX.append(stars_ring(GX0, GY0 - 110, t))
        FX.append(stars_ring(NX0, NY0 - 100, t + 0.5))
    FX.append(symbol(GX0 + 10, GY0 - 190, "!", seg(t, T_UP, T_UP + 0.5)))
    FX.append(symbol(NX0 - 10, NY0 - 175, "!", seg(t, T_UP + 0.03, T_UP + 0.5), "#ffb020"))
    FX.append(impact(543, 1066, seg(t, T_CHOMP, T_CHOMP + 0.22), "#ffffff"))
    FX.append(dust(G_FLOOR[0], FY - 10, seg(t, T_FLOOR, T_FLOOR + 0.6), 1.1))
    FX.append(dust(N_FLOOR[0], FY - 10, seg(t, T_FLOOR + 0.02, T_FLOOR + 0.6), 1.0))
    if T_FLOOR + 0.2 <= t < T_SLIP:
        off, sep = tug_off(t)
        FX.append(dust(G_FLOOR[0] + off - sep - 80, FY - 6, (t * 3) % 1, 0.45))
        FX.append(dust(N_FLOOR[0] + off + sep + 70, FY - 6, (t * 3 + 0.5) % 1, 0.4))
        FX.append(sweat(n["x"] + 60, n["y"] - 90, (t * 2.2) % 1))
        FX.append(sweat(g["x"] - 80, g["y"] - 100, (t * 2.2 + 0.5) % 1))
    FX.append(impact(543, 1625, seg(t, T_SLIP, T_SLIP + 0.22), "#ffffff"))
    FX.append(dust(540, 1700, seg(t, T_SPLAT, T_SPLAT + 0.5), 1.0))
    # ding 2
    FX.append(glint(700, 980, seg(t, T_DING2, T_DING2 + 0.4), 1.0))
    FX.append(dust(PZ[0], PZ[1] + 20, seg(t, T_PIZ2, T_PIZ2 + 0.4), 0.8))
    FX.append(symbol(330, G_FLOOR[1] - 190, "!", seg(t, T_LOOK2, T_LOOK2 + 0.5)))
    FX.append(symbol(760, N_FLOOR[1] - 175, "!", seg(t, T_LOOK2 + 0.04, T_LOOK2 + 0.55), "#ffb020"))
    if T_LUNGE2 <= t < T_LAND2:
        FX.append(speed_lines(g["x"] - 40, g["y"] + 60, -60, 0.8))
        FX.append(speed_lines(n["x"] + 40, n["y"] + 60, -120, 0.8))
    FX.append(impact(540, 1200, seg(t, T_LK0 + 0.25, T_LK0 + 0.5), "#ffe0f0"))
    if t >= T_LK1:
        p = seg(t, T_LK1, T_LK1 + 0.3)
        FX.append(f'<path d="M{g["x"]+70:.0f} {g["y"]+10:.0f} L{lerp(g["x"]+70, n["x"]-60, eout(p)):.0f} {n["y"]+4:.0f}" stroke="#ff3a2a" stroke-width="6" stroke-dasharray="18 12" opacity="0.8"/>')

    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    v, bt = slices_left(t)
    return overlay(svg, hook_title(t + 0.12, "Pizza race:", "LAST SLICE WINS!"), counter(t, v, "SLICES", bump_t=bt))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "oven_bell", 0.9)
    sfx(0.02, "chute", 0.8)
    sfx(T_PIZ1, "plop", 0.7, 0.8); sfx(T_PIZ1 + 0.01, "tink", 0.4, 0.9)
    sfx(T_SEE, "alert", 0.5, 1.1); sfx(T_SEE + 0.03, "squeak", 0.5, 1.2)
    sfx(T_R1, "whoosh", 0.6, 1.2); sfx(T_R1 + 0.03, "whoosh", 0.5, 1.5)
    sfx(G1_GRAB, "squish", 0.4, 1.2); sfx(N1_GRAB, "squish", 0.4, 1.5)
    for c in G1_CH:
        sfx(c, "chomp", 0.9, 0.85)
        sfx(c + 0.05, "munch", 0.25, 0.9)
    for k in range(9):
        sfx(N1_T0 + k * (N1_T1 - N1_T0) / 9, "typing", 0.6, 1.3)
    sfx(N1_DING, "ding", 0.9, 1.5)
    sfx(G2_0, "whoosh", 0.6, 0.9)
    for k, tt in enumerate(G2_W):
        sfx(tt, "pancake", 0.6, 1.0 + 0.1 * k)
    sfx(G2_OPEN, "slide_down", 0.5, 1.3)
    sfx(G2_STUFF1 - 0.04, "suck", 0.8, 0.9); sfx(G2_STUFF1, "chomp", 1.0, 0.7)
    sfx(G2_STUFF1 + 0.1, "munch", 0.7, 0.8)
    sfx(G2_GULP, "gulp", 1.0, 0.8)
    sfx(N2_0, "whoosh", 0.5, 1.4)
    sfx(N2_G1, "squish", 0.4, 1.5); sfx(N2_GRAB, "squish", 0.4, 1.6)
    sfx(N2_CLAP, "slap", 0.8, 1.3)
    sfx(N2_CLAP + 0.05, "drag", 0.5, 1.5)
    sfx(N2_SL0, "slurp", 1.0, 1.2); sfx(N2_SL0 + 0.32, "slurp", 0.8, 1.35)
    sfx(N2_SL1, "pop", 0.8, 1.2)
    sfx(N2_BURP, "burp", 0.5, 1.8)
    sfx(T_LAST - 0.03, "shine", 0.7, 1.1)
    sfx(T_LAST + 0.05, "alert", 0.5, 1.0); sfx(T_LAST + 0.07, "ding", 0.5, 1.2)
    sfx(T_EYE, "suspense", 0.6)
    sfx(T_NARROW, "zip", 0.4, 1.6)
    sfx(GL_R0, "whoosh", 0.5, 1.1)
    sfx(GL_L0, "lick", 1.0, 0.85)
    sfx(GL_DOWN, "pancake", 0.4, 1.3)
    sfx(GL_DOWN + 0.1, "innocent_whistle", 0.5, 0.9)
    sfx(NL_R0, "whoosh", 0.4, 1.4)
    for k in range(3):
        sfx(NL_L0 + k * (NL_L1 - NL_L0) / 3, "lick", 0.8, 1.25 + 0.05 * k)
    sfx(NL_DOWN, "pancake", 0.4, 1.5)
    sfx(NL_L0 + 0.02, "gasp", 0.5, 0.9)
    sfx(T_BLEH, "bleh", 1.0, 0.9)
    sfx(T_ANG, "grumble", 0.7, 0.9)
    sfx(T_CROUCH, "stretch", 0.5, 1.2)
    sfx(T_LUNGE, "whoosh", 0.8, 0.9); sfx(T_LUNGE + 0.02, "whoosh", 0.6, 1.3)
    sfx(T_BONK, "bonk", 1.3, 0.8); sfx(T_BONK + 0.02, "bonk", 0.9, 1.3)
    sfx(T_BONK + 0.03, "pan_bong", 0.8, 1.2)
    sfx(T_BONK + 0.08, "boing", 0.7, 1.0)
    sfx(T_BONK + 0.1, "slide_up", 0.6, 1.1)
    sfx(T_REB, "thud", 0.8, 1.0); sfx(T_REB + 0.03, "thud", 0.6, 1.4)
    sfx(8.38, "clatter", 0.6, 1.0)
    sfx(T_UP, "alert", 0.5, 1.2)
    sfx(T_LEAP, "hop", 0.7, 0.9); sfx(T_LEAP + 0.02, "hop", 0.6, 1.3)
    sfx(T_CHOMP, "chomp", 1.2, 0.8); sfx(T_CHOMP + 0.02, "chomp", 0.9, 1.2)
    sfx(T_CHOMP + 0.05, "slide_down", 0.6, 0.9)
    sfx(T_FLOOR, "thud", 1.2, 0.8); sfx(T_FLOOR + 0.03, "thud", 0.8, 1.3)
    sfx(T_FLOOR + 0.15, "strain", 0.8, 1.0)
    sfx(T_FLOOR + 0.2, "grumble", 0.8, 0.85)
    sfx(T_FLOOR + 0.55, "stretch", 0.7, 0.9)
    for k in range(6):
        sfx(T_FLOOR + 0.25 + k * 0.17, "squeak_slide", 0.35, 1.0 + 0.1 * (k % 3))
    sfx(T_FLOOR + 0.8, "strain", 0.7, 1.3)
    sfx(T_SLIP, "clack", 1.0, 0.9); sfx(T_SLIP + 0.02, "boing", 0.8, 0.9)
    sfx(T_SLIP + 0.05, "slide_up", 0.7, 1.0)
    sfx(T_SLIP + 0.2, "thud", 0.7, 1.0); sfx(T_SLIP + 0.24, "thud", 0.5, 1.4)
    sfx(SL2_APEX, "slide_down", 0.6, 1.1)
    sfx(T_SPLAT, "splat", 1.3, 0.85)
    sfx(T_SIT0, "hop", 0.4, 1.2)
    sfx(11.55, "deflate", 0.7, 0.8)
    sfx(T_DING2, "oven_bell", 1.0)
    sfx(T_SLIDE2, "chute", 0.8)
    sfx(T_PIZ2, "plop", 0.7, 0.8)
    sfx(T_DING2 + 0.05, "gasp", 0.6, 1.1)
    sfx(T_LOOK2, "alert", 0.5, 1.1)
    sfx(T_EYE2, "suspense", 0.6, 1.05)
    sfx(T_NARROW2, "zip", 0.4, 1.6)
    sfx(T_LUNGE2, "whoosh", 0.8, 0.9); sfx(T_LUNGE2 + 0.02, "whoosh", 0.6, 1.3)
    sfx(T_LAND2, "thud", 0.9, 1.0)
    sfx(T_LK0, "lick", 1.1, 0.8); sfx(T_LK0 + 0.03, "lick", 0.9, 1.3)
    sfx(T_LK1 + 0.05, "squish", 0.5, 1.0)
    sfx(T_LK1 + 0.15, "grumble", 0.6, 1.0)
    sfx(14.8, "pop", 0.4, 1.4)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
