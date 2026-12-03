"""Grumpo & Nibbo — Episode 37: Hot Water for Only 1 Shower (winter-morning bathroom, 60 fps).

Front cut-away of a small bathroom: low shower tray with showerhead + mixer (left), toilet with a flush lever
(centre) under a wall water heater whose big gauge shows the hot water left (red bar + % LCD + pilot flame),
a sink with a mirror and a frosty window (right). '1 thing, 2 people': there is hot water for ONE shower.
Structure A (3 attempts + final). Ending: Grumpo wins.
  0. Both dash for the shower; Nibbo leaps, Grumpo swats him onto the toilet lid and takes the shower. The
     gauge starts draining. Nibbo shivers and sees it.
  1. Try 1 – please: Nibbo taps Grumpo, begs with big eyes, points at the gauge. Grumpo squirts a mountain of
     shampoo foam on his head -> blind, slips on the foam, skids and lands stuck in the sink.
  2. Try 2 – flush: Nibbo pulls the toilet lever -> the shower turns ICE cold. Grumpo yelps, then grabs Nibbo
     and holds him over his own head as a cold-water umbrella. Water warms again, frozen Nibbo is tossed out.
  3. Try 3 – plunger: Nibbo sticks a plunger on Grumpo's face and pulls with everything... Grumpo keeps
     scrubbing, pops it off and plunges it onto Nibbo's face. THWOP -> Nibbo flies back, red ring on his face.
  4. Final: the gauge hits 0 exactly as Grumpo finishes. Pink and fresh, towel turban, he politely gestures
     'all yours'. Nibbo rushes in: the shower coughs, one icy drop, an icicle grows. Nibbo looks at the empty
     gauge, shivers. Grumpo blow-dries himself, winks.
Hook: "Hot water for" / "ONLY 1 SHOWER!". No counter (in-scene % gauge).
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 24.2
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FB = 1600.0          # back wall base
FY = 1690.0          # floor contact line
TRAY_X0, TRAY_X1, TRAY_TOP, TRAY_IN = 70, 470, 1600, 1640
HEAD = (300.0, 938.0)          # shower head spray origin
KNOB = (440.0, 1290.0)         # mixer
TOILET_X = 650.0
LID_Y = 1458.0
LEVER = (590.0, 1328.0)
GAUGE = (650.0, 925.0, 1105.0)  # x, top, bottom of the gauge bar
SINK_X, SINK_RIM = 930.0, 1400.0
HOOK = (822.0, 1300.0)         # hair dryer hook
SHELF2 = (424.0, 1398.0)       # shampoo shelf (right wall of the shower)

G_START = (600.0, FY - GR)
G_SH = (270.0, TRAY_IN - GR)
G_DRY = (640.0, FY - GR)
N_START = (820.0, FY - NR)
N_LID = (TOILET_X, LID_Y - NR + 4)
N_SINK = (SINK_X, 1346.0)
N_HELD = (270.0, G_SH[1] - GR - NR + 14)
N_SH = (270.0, TRAY_IN - NR)

# ---------------------------------------------------------------- times
T_SWAT, T_LANDG, T_KNOB, T_WATER, T_LID = 0.45, 0.75, 0.95, 1.0, 0.95
T_SEEG = 1.85
T_HOP1, T_TAP1, T_TAP2, T_PLEASE, T_POINT = 2.4, 2.95, 3.15, 3.4, 3.65
T_EYE1, T_GRAB_SH, T_SWING, T_SQ0, T_SQ1, T_BACK_SH = 3.9, 4.0, 4.22, 4.5, 4.8, 5.05
T_BLIND0, T_SLIP, T_FLIP, T_SINK = 4.9, 5.6, 6.05, 6.45
T_OUT_SINK, T_SHAKE, T_BULB, T_HOP_LID, T_REACH, T_FLUSH = 7.2, 7.6, 7.95, 8.35, 8.8, 9.1
T_COLD0, T_YELP, T_GRABN, T_LIFT, T_HELD, T_WARM, T_TOSS, T_TOSSL = 9.15, 9.2, 9.6, 9.95, 10.3, 11.3, 11.45, 11.95
T_SEEP, T_FETCH, T_PGRAB, T_CHARGE, T_STICK, T_POP, T_REST, T_YANK, T_BONK = 12.75, 12.9, 13.25, 13.45, 13.8, 15.0, 15.3, 16.2, 16.5
T_EMPTY, T_KNOBOFF, T_EXIT, T_TOWEL, T_EXL, T_MOVE, T_GEST, T_JOY = 17.6, 17.65, 17.85, 18.1, 18.3, 18.35, 18.9, 19.0
T_DASH, T_NIN, T_NKNOB, T_SPUT, T_DROP, T_ICE0, T_ICE1, T_LOOKUP, T_TURN = 19.25, 19.85, 19.95, 20.15, 20.6, 20.7, 21.25, 21.35, 22.0
T_DRYER, T_DRYON, T_WINK = 19.6, 20.0, 23.3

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


def track(t, p0, segs):
    """segs: (t0, t1, target, arc_h, ease)."""
    pos = p0
    for a, b, q, h, e in segs:
        if t < a:
            return pos
        if t < b:
            p = seg(t, a, b)
            p = {"eio": eio, "out": eout, "in": ein, "lin": lambda x: x}[e](p)
            return arc(p, pos, q, h)
        pos = q
    return pos


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


# ---------------------------------------------------------------- defs
EXTRA_DEFS = (
    '<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef2f6"/><stop offset="1" stop-color="#a9b4c1"/></linearGradient>'
    '<linearGradient id="chrome" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9aa6b4"/><stop offset="0.45" stop-color="#f4f7fa"/><stop offset="1" stop-color="#8f9bab"/></linearGradient>'
    '<linearGradient id="porc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#dfe7f0"/><stop offset="0.35" stop-color="#ffffff"/><stop offset="1" stop-color="#cfd9e4"/></linearGradient>'
    '<linearGradient id="boiler" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d9e0e8"/><stop offset="0.35" stop-color="#ffffff"/><stop offset="1" stop-color="#c2ccd8"/></linearGradient>'
    '<linearGradient id="winsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fc4e8"/><stop offset="1" stop-color="#dcecf8"/></linearGradient>'
    '<radialGradient id="steamg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffffff" stop-opacity="0.9"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="pinkglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0.55" stop-color="#ff9ac8" stop-opacity="0.45"/><stop offset="1" stop-color="#ff9ac8" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.65" stop-color="#0c1a28" stop-opacity="0"/><stop offset="1" stop-color="#0c1a28" stop-opacity="0.3"/></radialGradient>'
)


# ---------------------------------------------------------------- small FX
def bulb(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    sc = eback(min(1, p * 4)) * (1 if p < 0.8 else (1 - p) / 0.2)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})"><circle cx="0" cy="-10" r="30" fill="#fff6a0" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-14" y="16" width="28" height="22" rx="5" fill="#b8b8c8" stroke="{OL}" stroke-width="5"/>'
            '<path d="M-44 -40 l-14 -10 M44 -40 l14 -10 M0 -58 v-16" stroke="#ffd23a" stroke-width="6" stroke-linecap="round"/></g>')


def sweat(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    return f'<path d="M{x:.1f} {y+10*p:.1f} q10 16 0 24 q-10 -8 0 -24z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p*0.6:.2f}"/>'


def dust(x, y, p, s=1.0, col="#ffffff", st="#b8c8d8"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(22 + 26*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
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
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#8fd0ff" stroke-width="4" stroke-linejoin="round"/></g>')


def shiver_lines(x, y, r, t, op):
    if op <= 0:
        return ""
    o = []
    for side in (-1, 1):
        for k in range(3):
            yy = y - 40 + k * 40
            j = 6 * math.sin(t * 70 + k)
            xx = x + side * (r + 22) + j
            o.append(f'<path d="M{xx:.0f} {yy-14:.0f} l{side*8} 7 l{-side*8} 7 l{side*8} 7" fill="none" stroke="#5ab8ff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity="{op:.2f}"/>')
    return "".join(o)


def snow_bits(x, y, p, n=8):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.radians(-160 + k * (140 / max(1, n - 1)))
        d = 30 + 170 * p
        xx = x + d * math.cos(a)
        yy = y + d * math.sin(a) + 220 * p * p
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{9-(k%3)*2}" fill="#ffffff" stroke="#a8c8e8" stroke-width="3" opacity="{1-p:.2f}"/>')
    return "".join(o)


def drops_fx(x, y, p, n=7, col="#bfe8ff"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.radians(-150 + k * (120 / max(1, n - 1)))
        d = 20 + 120 * p
        xx = x + d * math.cos(a)
        yy = y + d * math.sin(a) + 200 * p * p
        o.append(f'<path d="M{xx:.1f} {yy-9:.1f} q7 11 0 16 q-7 -5 0 -16z" fill="{col}" stroke="#3a7ab0" stroke-width="2.5" opacity="{1-p*0.7:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = "#9466e0"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    grump_b = f'<path d="M-72 -30 Q -44 -20 -16 -8 M72 -30 Q 44 -20 16 -8" fill="none" stroke="{ink}" stroke-width="17" stroke-linecap="round"/>'
    lx, ly = look
    if kind == "cozy":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -22 Q -44 -14 -18 -10 M70 -22 Q 44 -14 18 -10" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-26 62 q26 18 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "oneeye":
        o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M-56 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="{OL}" stroke-width="3"/>'
                 f'<circle cx="{34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/>'
                 f'<path d="M16 16 h44 v-24 h-44z" fill="{base}"/><path d="M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-70 -22 Q -44 -14 -18 -10 M72 -36 Q 44 -26 16 -14" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-24 70 q24 10 48 -4" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M-58 20 q20 -16 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -24 Q -44 -18 -16 -10 M72 -36 Q 44 -30 16 -18" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 62 q34 26 64 -8" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "sing":
        oy = 8 + 6 * abs(math.sin(t * 9))
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -26 Q -44 -20 -18 -14 M70 -26 Q 44 -20 18 -14" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="70" rx="14" ry="{oy:.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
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
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "please":
        wob = 1.2 * math.sin(t * 24)
        o.append(f'<ellipse cx="-14" cy="-3" rx="9" ry="11" fill="{d}"/><ellipse cx="14" cy="-3" rx="9" ry="11" fill="{d}"/>'
                 '<circle cx="-10" cy="-8" r="4" fill="#fff"/><circle cx="18" cy="-8" r="4" fill="#fff"/>'
                 '<circle cx="-17" cy="2" r="2" fill="#fff"/><circle cx="11" cy="2" r="2" fill="#fff"/>'
                 + cheeks + f'<path d="M-24 -20 l12 -4 M24 -20 l-12 -4" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-6 {16+wob:.1f} q6 -4 12 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "strain":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<rect x="-12" y="8" width="24" height="10" rx="3" fill="#fff" stroke="{d}" stroke-width="2.5"/><path d="M-12 13 h24 M0 8 v10" stroke="{d}" stroke-width="1.8"/>')
    elif kind == "frozen":
        j = 1.6 * math.sin(t * 80)
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><ellipse cx="14" cy="-4" rx="6" ry="8" fill="{d}"/>'
                 '<circle cx="-12" cy="-7" r="2.2" fill="#fff"/><circle cx="16" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M-24 -18 l12 -3 M24 -18 l-12 -3" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<rect x="-13" y="{9+j:.1f}" width="26" height="6" rx="2" fill="#fff" stroke="{d}" stroke-width="2.2"/>'
                 f'<rect x="-13" y="{15-j:.1f}" width="26" height="6" rx="2" fill="#fff" stroke="{d}" stroke-width="2.2"/>')
    elif kind == "sadcold":
        wob = 1.5 * math.sin(t * 20)
        o.append(f'<ellipse cx="-14" cy="-3" rx="8" ry="10" fill="{d}"/><ellipse cx="14" cy="-3" rx="8" ry="10" fill="{d}"/>'
                 '<circle cx="-11" cy="-7" r="3" fill="#fff"/><circle cx="17" cy="-7" r="3" fill="#fff"/>'
                 f'<path d="M-24 -18 l12 -4 M24 -18 l-12 -4" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-9 {17+wob:.1f} q4 -4 8 0 t8 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-20 6 q-3 {10+((t*2)%1)*6:.1f} 1 {14+((t*2)%1)*14:.1f}" stroke="#7fd0ff" stroke-width="4" fill="none" stroke-linecap="round"/>')
    elif kind == "sad":
        wob = 1.5 * math.sin(t * 20)
        o.append(f'<ellipse cx="-14" cy="-3" rx="8" ry="10" fill="{d}"/><ellipse cx="14" cy="-3" rx="8" ry="10" fill="{d}"/>'
                 '<circle cx="-11" cy="-7" r="3" fill="#fff"/><circle cx="17" cy="-7" r="3" fill="#fff"/>'
                 + cheeks + f'<path d="M-24 -18 l12 -4 M24 -18 l-12 -4" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-9 {17+wob:.1f} q4 -4 8 0 t8 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "cozy":
        o.append(cheeks + closed + f'<path d="M-9 10 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- character states
def G0():
    return dict(x=G_START[0], y=G_START[1], ex="angry", face=None, sx=1.0, sy=1.0, rot=0.0, look=(-0.6, 0),
                hl=None, hr=None, blue=0.0, pink=0.0, towel=0.0, inside=False)


def N0():
    return dict(x=N_START[0], y=N_START[1], ex="none", face="frown", sx=1.0, sy=1.0, rot=0.0, look=(-0.8, 0),
                hl=None, hr=None, blue=0.0, foam=0.0, cover=0.0, ring=0.0, shiver=0.0, where="floor")


def scrub(g, t, ph=0.0):
    k = math.sin(t * 16 + ph)
    g["hl"] = (g["x"] - 112 + 10 * k, g["y"] - 62 - 14 * abs(k))
    g["hr"] = (g["x"] + 112 - 10 * k, g["y"] - 62 - 14 * abs(math.cos(t * 16 + ph)))


def grumpo_state(t):
    g = G0()
    segs = [(0.0, 0.5, (340.0, G_START[1]), 0, "out"), (0.5, T_LANDG, G_SH, 70, "lin"),
            (T_YELP, T_YELP + 0.18, (270.0, G_SH[1] - 150), 0, "out"), (T_YELP + 0.18, T_GRABN - 0.02, G_SH, 0, "in"),
            (T_EXIT, T_EXL, (420.0, G_START[1]), 110, "lin"), (T_MOVE, T_GEST - 0.05, G_DRY, 0, "eio")]
    g["x"], g["y"] = track(t, G_START, segs)
    g["inside"] = T_LANDG - 0.15 <= t < T_EXIT + 0.12
    # squash
    for t0, a in ((T_LANDG, 0.22), (T_GRABN - 0.02, 0.2), (T_EXL, 0.2), (T_GEST - 0.05, 0.1)):
        q = squash(t, t0, 0.28, a)
        if q != (1.0, 1.0):
            g["sx"], g["sy"] = q
    if t < 0.5:
        g["rot"] = -10 * math.sin(math.pi * seg(t, 0, 0.5))
    # expressions
    if t < T_SWAT:
        g["ex"], g["look"] = "angry", (-0.6, -0.3)
    elif t < T_WATER + 0.05:
        g["ex"], g["look"] = "smug", (0.6, -0.4)
    elif t < T_EYE1:
        g["face"] = "sing" if (1.6 < t < 2.4) else "cozy"
    elif t < T_BLIND0:
        g["face"], g["look"] = "oneeye", (0.8, 0.2)
    elif t < T_COLD0:
        g["face"] = "sing" if (6.4 < t < 7.3) else "cozy"
    elif t < T_GRABN:
        g["ex"] = "shock"
        g["blue"] = 0.75 * seg(t, T_COLD0, T_COLD0 + 0.08)
    elif t < T_HELD:
        g["ex"], g["look"] = "angry", (0.8, -0.4)
        g["blue"] = 0.75 * (1 - seg(t, T_GRABN, T_HELD))
    elif t < T_TOSS:
        g["ex"], g["look"] = "smug", (0, -1)
    elif t < T_POP:
        g["face"] = "cozy"
    elif t < T_REST + 0.3:
        g["face"], g["look"] = "oneeye", (0.8, 0.1)
    elif t < T_GEST:
        g["face"] = "sing" if (16.6 < t < 17.4) else "cozy"
    elif t < T_DRYON:
        g["ex"], g["look"] = "smug", (-0.8, 0.0)
    elif t < 22.4:
        g["face"] = "cozy"
    elif t < T_WINK:
        g["ex"], g["look"] = "smug", (-0.9, 0.1)
    else:
        g["face"] = "wink"
    if t >= T_EXIT:
        g["pink"] = 0.8 * seg(t, T_EXIT, T_EXIT + 0.3) * (0.85 + 0.15 * math.sin(t * 4))
    g["towel"] = eback(seg(t, T_TOWEL, T_TOWEL + 0.3)) if t >= T_TOWEL else 0.0

    # ---- arms
    gx, gy = g["x"], g["y"]
    if 0.28 <= t < 0.66:
        p = seg(t, 0.28, T_SWAT)
        q = seg(t, T_SWAT, 0.66)
        if t < T_SWAT:
            g["hr"] = lerp2((gx + 110, gy + 30), (gx + 150, gy - 250), eout(p))
        else:
            g["hr"] = lerp2((gx + 150, gy - 250), (gx + 120, gy + 10), q)
    elif 0.78 <= t < 1.18:
        p = eio(seg(t, 0.78, T_KNOB))
        q = seg(t, 1.0, 1.18)
        h = lerp2((gx + 110, gy + 20), (KNOB[0] - 6, KNOB[1] + 4), p)
        g["hr"] = lerp2(h, (gx + 112, gy + 20), eio(q))
    elif 1.25 <= t < 3.85 or 5.15 <= t < 9.1 or 11.6 <= t < T_POP or 15.55 <= t < 17.55:
        scrub(g, t)
    if T_GRAB_SH <= t < T_BACK_SH + 0.15:
        shelf = SHELF2
        over = (N_HOP1()[0] - 10, 1318.0)
        if t < T_SWING:
            g["hr"] = lerp2((gx + 100, gy + 10), shelf, eio(seg(t, T_GRAB_SH, T_SWING)))
        elif t < T_SQ0:
            p = eio(seg(t, T_SWING, T_SQ0))
            g["hr"] = arc(p, shelf, over, 70)
        elif t < T_SQ1:
            g["hr"] = (over[0] + 6 * math.sin(t * 60), over[1])
        elif t < T_BACK_SH:
            g["hr"] = arc(eio(seg(t, T_SQ1, T_BACK_SH)), over, shelf, 70)
        else:
            g["hr"] = lerp2(shelf, (gx + 100, gy + 10), seg(t, T_BACK_SH, T_BACK_SH + 0.15))
        g["hl"] = None
    if T_GRABN <= t < T_TOSS + 0.35:
        n = nibbo_core(t)
        if t < T_LIFT:
            p = eout(seg(t, T_GRABN, T_LIFT - 0.05))
            g["hr"] = lerp2((gx + 110, gy + 20), (n[0] - 60, n[1] + 40), p)
        elif t < T_TOSS + 0.12:
            g["hl"] = (n[0] - 92, n[1] + 34)
            g["hr"] = (n[0] + 92, n[1] + 34)
        else:
            q = seg(t, T_TOSS + 0.12, T_TOSS + 0.35)
            g["hl"] = lerp2((gx - 70, gy - 140), (gx - 110, gy + 10), q)
            g["hr"] = lerp2((gx + 120, gy - 170), (gx + 110, gy + 10), q)
    if T_STICK <= t < T_POP:
        # lazy scrubbing continues (already set)
        pass
    if T_POP <= t < T_REST + 0.35:
        pl = plunger_state(t)
        if t < T_REST + 0.08:
            g["hr"] = (pl[2][0], pl[2][1])
        else:
            g["hr"] = lerp2((pl[2][0], pl[2][1]), (gx + 110, gy + 20), seg(t, T_REST + 0.08, T_REST + 0.35))
        g["hl"] = None
    if 17.5 <= t < 17.82:
        p = eio(seg(t, 17.5, T_KNOBOFF))
        q = seg(t, T_KNOBOFF, 17.82)
        h = lerp2((gx + 110, gy + 20), (KNOB[0] - 6, KNOB[1] + 4), p)
        g["hr"] = lerp2(h, (gx + 112, gy + 20), eio(q))
    if T_GEST <= t < 19.55:
        p = eout(seg(t, T_GEST, T_GEST + 0.2))
        q = seg(t, 19.35, 19.55)
        wave = 8 * math.sin(t * 14)
        h = lerp2((gx - 110, gy + 20), (gx - 200, gy - 20 + wave), p)
        g["hl"] = lerp2(h, (gx - 110, gy + 20), q)
    if t >= T_DRYER:
        p = eio(seg(t, T_DRYER, T_DRYER + 0.25))
        q = eio(seg(t, T_DRYER + 0.25, T_DRYON))
        dry = (gx + 158 + 6 * math.sin(t * 5), gy - 40 + 8 * math.sin(t * 3.3))
        if t < T_DRYER + 0.25:
            g["hr"] = lerp2((gx + 110, gy + 20), (HOOK[0], HOOK[1] + 30), p)
        else:
            g["hr"] = lerp2((HOOK[0], HOOK[1] + 30), dry, q)
    return g


def N_HOP1():
    return (520.0, FY - NR)


def nibbo_core(t):
    segs = [(0.0, T_SWAT, (430.0, 1250.0), 260, "lin"), (T_SWAT, T_LID, N_LID, 120, "lin"),
            (T_HOP1, 2.8, N_HOP1(), 90, "lin"),
            (T_BLIND0, T_SLIP, (590.0, FY - NR), 0, "eio"), (T_SLIP, T_FLIP, (842.0, FY - NR), 0, "lin"),
            (T_FLIP, T_SINK, N_SINK, 200, "lin"),
            (T_OUT_SINK, T_SHAKE, (800.0, FY - NR), 150, "lin"),
            (T_HOP_LID, T_HOP_LID + 0.4, N_LID, 170, "lin"),
            (T_LIFT, T_HELD, N_HELD, 120, "lin"),
            (T_TOSS, T_TOSSL, (560.0, FY - NR), 190, "lin"),
            (T_FETCH, T_PGRAB, (720.0, FY - NR), 0, "eio"),
            (T_CHARGE, T_STICK - 0.04, (560.0, FY - NR), 0, "out"),
            (T_STICK + 0.1, T_POP, (592.0, FY - NR), 0, "eio"),
            (T_REST, 15.95, (700.0, FY - NR), 0, "out"),
            (T_YANK + 0.02, T_BONK, (872.0, FY - NR), 80, "lin"),
            (T_DASH, T_NIN, N_SH, 280, "lin")]
    x, y = track(t, N_START, segs)
    return x, y


def nibbo_state(t):
    n = N0()
    n["x"], n["y"] = nibbo_core(t)
    if T_SINK <= t < T_OUT_SINK:
        n["where"] = "sink"
    if T_NIN - 0.2 <= t:
        n["where"] = "shower"
    for t0, a in ((T_LID, 0.25), (2.8, 0.2), (T_SINK, 0.25), (T_SHAKE, 0.2), (T_HOP_LID + 0.4, 0.2), (T_TOSSL, 0.3),
                  (T_BONK, 0.3), (T_NIN, 0.12), (T_DROP + 0.05, 0.12)):
        q = squash(t, t0, 0.3, a)
        if q != (1.0, 1.0):
            n["sx"], n["sy"] = q
    if n["where"] == "sink":
        n["sx"], n["sy"] = n["sx"] * 0.86, n["sy"] * 1.04
    # rotations
    if T_SWAT <= t < T_LID:
        n["rot"] = -720 * seg(t, T_SWAT, T_LID)
    if T_SLIP <= t < T_SINK:
        n["rot"] = 540 * seg(t, T_SLIP, T_SINK)
    if T_SHAKE <= t < T_SHAKE + 0.3:
        n["rot"] = 18 * math.sin(t * 60) * (1 - seg(t, T_SHAKE, T_SHAKE + 0.3))
    if T_TOSS <= t < T_TOSSL:
        n["rot"] = 360 * seg(t, T_TOSS, T_TOSSL)
    if T_BLIND0 <= t < T_SLIP:
        n["rot"] = 14 * math.sin(t * 9)
    if T_REST <= t < 15.95:
        n["rot"] = 16 * math.sin(t * 11)
    if T_STICK <= t < T_POP:
        n["rot"] = 10 + 3 * math.sin(t * 50)
    if T_YANK <= t < T_BONK:
        n["rot"] = 180 * seg(t, T_YANK, T_BONK)
    # expressions
    k, look = "frown", (-0.8, 0)
    ex = "none"
    if t < T_SWAT:
        k, look = "frown", (-1, -0.2)
    elif t < 1.5:
        k, ex = None, "dizzy"
    elif t < T_SEEG:
        k, look = "frown", (-1, 0)
    elif t < 2.35:
        k, look = "gasp", (-0.2, -1)
    elif t < T_PLEASE:
        k, look = "frown", (-1, 0)
    elif t < T_EYE1 + 0.05:
        k = "please"
    elif t < T_SQ1:
        k, look = "gasp", (-0.3, -1)
    elif t < T_SLIP:
        k, look = "gasp", (0, 0)
    elif t < T_SINK:
        k, ex = None, "dizzy"
    elif t < T_OUT_SINK:
        k = "sad"
    elif t < T_BULB:
        k, look = "frown", (-1, 0)
    elif t < T_GRABN:
        k, look = "sly", (-1, 0)
    elif t < T_LIFT + 0.1:
        k, look = "gasp", (-1, -0.2)
    elif t < 12.75:
        k = "frozen"
    elif t < T_CHARGE:
        k, look = "frown", (1, 0.3)
    elif t < T_STICK:
        k, look = "frown", (-1, 0)
    elif t < T_POP:
        k = "strain"
    elif t < T_YANK + 0.3:
        k, look = "gasp", (-0.5, 0)
    elif t < 18.4:
        k, ex = None, "dizzy"
    elif t < T_JOY:
        k, look = "frown", (-1, 0)
    elif t < 19.9:
        k, ex = None, "joy"
    elif t < T_SPUT:
        k = "cozy"
    elif t < T_DROP:
        k, look = "gasp", (0, -1)
    elif t < T_LOOKUP:
        k = "frozen"
    elif t < T_TURN:
        k, look = "gasp", (1, -1)
    else:
        k = "sadcold"
    n["face"], n["ex"], n["look"] = k, ex if k is None else "none", look
    # blue tint / shiver
    b = 0.0
    if T_LIFT <= t < 12.9:
        b = 0.75 * seg(t, T_LIFT + 0.05, T_HELD + 0.3) * (1 - seg(t, 12.3, 12.9))
    if 1.3 <= t < 2.4:
        n["shiver"] = 0.8
    if T_HELD <= t < 12.6:
        n["shiver"] = 1.0
    if t >= T_DROP:
        b = 0.6 * seg(t, T_DROP, T_DROP + 0.6)
        n["shiver"] = 0.9
    n["blue"] = b
    if n["shiver"] > 0 and n["where"] != "sink" and not (T_LIFT <= t < T_TOSSL):
        n["x"] += 3.5 * math.sin(t * 75)
    elif T_HELD <= t < T_TOSS:
        n["x"] += 3.0 * math.sin(t * 75)
    # foam
    if T_SQ0 <= t < 7.9:
        n["foam"] = eout(seg(t, T_SQ0, T_SQ1)) * (1 - seg(t, T_SHAKE, 7.9))
        n["cover"] = eio(seg(t, T_SQ1, T_BLIND0 + 0.2)) * (1 - seg(t, T_SLIP + 0.3, T_SINK))
    if t >= T_BONK - 0.02:
        n["ring"] = 1.0 * (1 - seg(t, 18.2, 18.8))
    # ---- arms
    nx, ny = n["x"], n["y"]
    gs = (G_SH[0] + GR * 0.85, G_SH[1] + 10)
    if 2.85 <= t < T_PLEASE:
        tap = max(math.sin(math.pi * seg(t, T_TAP1 - 0.08, T_TAP1 + 0.1)), math.sin(math.pi * seg(t, T_TAP2 - 0.08, T_TAP2 + 0.1)))
        n["hl"] = lerp2((nx - 90, ny + 30), (gs[0] + 8, gs[1]), 0.55 + 0.45 * tap)
    elif T_PLEASE <= t < T_EYE1:
        if t < T_POINT:
            j = 3 * math.sin(t * 30)
            n["hl"] = (nx - 15, ny + 84 + j)
            n["hr"] = (nx + 15, ny + 84 + j)
        else:
            p = eout(seg(t, T_POINT, T_POINT + 0.15))
            n["hl"] = (nx - 15, ny + 84)
            n["hr"] = lerp2((nx + 15, ny + 84), (nx + 125, ny - 215), p)
    elif T_BLIND0 <= t < T_SLIP:
        w = math.sin(t * 13)
        n["hl"] = (nx - 120, ny - 20 + 30 * w)
        n["hr"] = (nx + 120, ny - 20 - 30 * w)
    elif T_REACH <= t < 9.5:
        p = eio(seg(t, T_REACH, T_FLUSH - 0.08))
        pull = eout(seg(t, T_FLUSH - 0.05, T_FLUSH + 0.1))
        lev = lever_tip(t)
        n["hl"] = lerp2((nx - 86, ny + 30), lev, p) if t < T_FLUSH - 0.05 else lev
        if t > 9.3:
            n["hl"] = lerp2(lev, (nx - 86, ny + 30), seg(t, 9.3, 9.5))
    elif T_LIFT <= t < T_TOSS:
        w = math.sin(t * 18)
        n["hl"] = (nx - 115, ny - 30 + 22 * w)
        n["hr"] = (nx + 115, ny - 30 - 22 * w)
    elif T_PGRAB - 0.15 <= t < T_POP:
        pl = plunger_state(t)
        hx, hy = pl[2]
        if t < T_PGRAB:
            n["hr"] = lerp2((nx + 86, ny + 30), (hx, hy), eio(seg(t, T_PGRAB - 0.15, T_PGRAB)))
        else:
            n["hl"] = (hx, hy)
            n["hr"] = (hx + 34, hy + 6)
    elif T_REST <= t < T_YANK + 0.15:
        pl = plunger_state(t)
        if t < T_YANK - 0.15:
            w = math.sin(t * 15)
            n["hl"] = (nx - 110, ny - 10 + 26 * w)
            n["hr"] = (nx + 110, ny - 10 - 26 * w)
        else:
            n["hl"] = (pl[2][0], pl[2][1])
            n["hr"] = (pl[2][0] + 10, pl[2][1] + 26)
    elif 19.92 <= t < 20.25:
        p = eio(seg(t, 19.92, T_NKNOB + 0.1))
        q = seg(t, T_NKNOB + 0.12, 20.25)
        h = lerp2((nx + 86, ny + 30), (KNOB[0] - 6, KNOB[1] + 4), p)
        n["hr"] = lerp2(h, (nx + 86, ny + 30), q)
    elif t >= T_TURN:
        j = 3 * math.sin(t * 70)
        p = eio(seg(t, T_TURN, T_TURN + 0.3))
        n["hl"] = lerp2((nx - 86, ny + 30), (nx + 40 + j, ny + 44), p)
        n["hr"] = lerp2((nx + 86, ny + 30), (nx - 40 - j, ny + 50), p)
    return n


# ---------------------------------------------------------------- props state
def lever_tip(t):
    a = -8 + 50 * math.sin(math.pi * seg(t, T_FLUSH - 0.05, T_FLUSH + 0.45)) if t < T_FLUSH + 0.45 else -8
    a = math.radians(180 + a)
    return LEVER[0] + 64 * math.cos(a), LEVER[1] - 64 * math.sin(a)


def plunger_state(t):
    """returns (cup_x, cup_y, handle_end, cup_angle_deg) ; cup_angle = direction the cup mouth faces."""
    lean_end = (812.0, 1488.0)
    if t < T_PGRAB:
        return (782.0, 1676.0, lean_end, 90.0)
    n = nibbo_core(t)
    nx, ny = n
    g = (G_SH[0], G_SH[1])
    if t < T_STICK:
        p = eio(seg(t, T_PGRAB, T_PGRAB + 0.2))
        cup = lerp2((782.0, 1676.0), (nx - 170, ny + 10), p)
        ang = lerp(90, 180, p)
        hd = lerp2(lean_end, (nx - 40, ny + 20), p)
        return (cup[0], cup[1], hd, ang)
    if t < T_POP:
        cup = (g[0] + 46, g[1] + 54)
        return (cup[0], cup[1], (nx - 60 + 2 * math.sin(t * 50), ny + 22), 180.0)
    if t < T_REST:
        p = seg(t, T_POP, T_REST)
        a = (g[0] + 46, g[1] + 54)
        b = (nx - 40, ny + 6)
        cup = arc(eio(p), a, b, 60)
        ang = lerp(180, 0, eio(p))
        hd = (cup[0] - 150, cup[1] + 6)
        return (cup[0], cup[1], hd, ang)
    if t < T_YANK:
        cup = (nx - 40, ny + 6)
        return (cup[0], cup[1], (cup[0] - 150, cup[1] + 8 * math.sin(t * 11)), 0.0)
    # yanked off and dropped
    p = seg(t, T_YANK, T_YANK + 0.5)
    a = (nx - 160, ny + 6)
    cup = arc(p, (700 - 40, FY - NR + 6), (640.0, 1672.0), 160)
    ang = lerp(0, 270 + 360, p)
    hd = (cup[0] + 150 * math.cos(math.radians(ang + 180)), cup[1] + 150 * math.sin(math.radians(ang + 180)))
    if p >= 1:
        return (640.0, 1672.0, (790.0, 1680.0), 270.0)
    return (cup[0], cup[1], hd, ang)


def plunger_svg(cx, cy, hd, ang):
    """cup centred at (cx, cy) with its mouth facing ang; stick to hd."""
    o = [f'<path d="M{cx:.1f} {cy:.1f} L{hd[0]:.1f} {hd[1]:.1f}" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
         f'<path d="M{cx:.1f} {cy:.1f} L{hd[0]:.1f} {hd[1]:.1f}" stroke="#c98a4a" stroke-width="11" stroke-linecap="round"/>']
    o.append(f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({ang-90:.1f})">'
             f'<path d="M-44 6 Q -44 -40 0 -40 Q 44 -40 44 6 Q 0 18 -44 6Z" fill="#e2453a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M-28 -20 Q -20 -32 -4 -32" stroke="#ff8a7a" stroke-width="6" fill="none" stroke-linecap="round"/>'
             f'<ellipse cx="0" cy="8" rx="46" ry="9" fill="#b8242a" stroke="{OL}" stroke-width="5"/></g>')
    return "".join(o)


def bottle_svg(x, y, rot, squeeze=0.0):
    sx = 1 - 0.25 * squeeze
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.2f} 1)">'
            f'<rect x="-20" y="-40" width="40" height="72" rx="12" fill="#ff7ab8" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-10" y="-56" width="20" height="18" rx="4" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
            '<circle cx="0" cy="-4" r="9" fill="#ffffff" opacity="0.8"/><circle cx="-4" cy="-8" r="3" fill="#bfe8ff"/>'
            '<rect x="-14" y="-32" width="6" height="40" rx="3" fill="#ffc0dc" opacity="0.8"/></g>')


def bottle_state(g, t):
    if T_GRAB_SH <= t < T_BACK_SH + 0.02 and g["hr"] is not None and t >= T_SWING - 0.02:
        hx, hy = g["hr"]
        rot = 0.0
        if t >= T_SWING:
            rot = 160 * eio(seg(t, T_SWING, T_SQ0)) * (1 - eio(seg(t, T_SQ1, T_BACK_SH)))
        sq = math.sin(math.pi * seg(t, T_SQ0, T_SQ1))
        return hx, hy - 10, rot, sq
    return SHELF2[0], SHELF2[1] - 18, 0.0, 0.0


def foam_svg(x, y, r, amt, cover, t, sx=1.0, sy=1.0):
    if amt <= 0:
        return ""
    k = r / 112
    dy = -r * 0.78 + cover * r * 0.62
    puffs = [(-60, 0, 46), (-20, -26, 54), (30, -22, 52), (66, 4, 42), (0, 10, 50), (-40, 26, 34), (44, 28, 34), (6, -60, 38)]
    o = [f'<g transform="translate({x:.1f} {y + dy*k*sy:.1f}) scale({amt*k*sx:.3f} {amt*k*sy:.3f})">']
    o.append('<g stroke="#9ab8d0" stroke-width="7">' + "".join(f'<circle cx="{dx}" cy="{dy_}" r="{rr}" fill="#ffffff"/>' for dx, dy_, rr in puffs) + '</g>')
    o.append("".join(f'<circle cx="{dx}" cy="{dy_}" r="{rr-3}" fill="#ffffff"/>' for dx, dy_, rr in puffs))
    o.append('<circle cx="-30" cy="-30" r="10" fill="#e6f4ff"/><circle cx="34" cy="-10" r="8" fill="#e6f4ff"/>'
             '<circle cx="-50" cy="-6" r="7" fill="#ffd0e8"/><circle cx="18" cy="-54" r="6" fill="#ffd0e8"/><circle cx="56" cy="20" r="5" fill="#cfe8ff"/>')
    if cover > 0.3:
        for kk, dx in enumerate((-44, 10, 52)):
            ph = (t * 1.6 + kk * 0.37) % 1
            o.append(f'<path d="M{dx} {40+ph*60:.0f} q8 12 0 18 q-8 -6 0 -18z" fill="#ffffff" stroke="#9ab8d0" stroke-width="3" opacity="{1-ph:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def towel_svg(x, y, s, p, rot=0.0):
    if p <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*p:.3f})">'
            f'<path d="M-112 -78 Q -120 -150 -40 -168 Q 10 -196 64 -166 Q 124 -150 114 -80 Q 60 -96 0 -94 Q -60 -96 -112 -78Z" fill="#ff8fc0" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-60 -150 Q 0 -180 70 -140 M-90 -112 Q 0 -140 96 -104" fill="none" stroke="#e0609a" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M40 -170 Q 84 -214 60 -236 Q 30 -222 34 -176Z" fill="#ff8fc0" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M-80 -130 Q -60 -150 -30 -156" stroke="#ffd0e6" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def dryer_svg(x, y, rot, on):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    o.append(f'<rect x="-14" y="-6" width="28" height="70" rx="10" fill="#4fb6e8" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-40 -40 h66 a28 28 0 0 1 0 56 h-66z" fill="#4fb6e8" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="-66" y="-30" width="30" height="36" rx="6" fill="#2f86b8" stroke="{OL}" stroke-width="5"/>'
             '<circle cx="24" cy="-12" r="14" fill="#2f86b8"/><path d="M-30 -30 h44" stroke="#bfe8ff" stroke-width="6" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def air_lines(x, y, ang, t, op):
    if op <= 0:
        return ""
    o = []
    a = math.radians(ang)
    for k in range(4):
        ph = (t * 3 + k / 4) % 1
        d = 30 + ph * 110
        off = (k - 1.5) * 16
        px = x + d * math.cos(a) - off * math.sin(a)
        py = y + d * math.sin(a) + off * math.cos(a)
        o.append(f'<path d="M{px:.1f} {py:.1f} q{12*math.cos(a)-8*math.sin(a):.1f} {12*math.sin(a)+8*math.cos(a):.1f} {24*math.cos(a):.1f} {24*math.sin(a):.1f}" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="{op*(1-ph):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- water
def water_state(t):
    """amount 0..1, cold 0..1"""
    amt = 0.0
    if T_WATER <= t < T_EMPTY + 0.1:
        amt = seg(t, T_WATER, T_WATER + 0.12) * (1 - seg(t, T_EMPTY - 0.35, T_EMPTY + 0.1) * 0.85)
        if t > T_EMPTY - 0.35:
            amt *= 0.7 + 0.3 * abs(math.sin(t * 30))
    cold = seg(t, T_COLD0 - 0.04, T_COLD0 + 0.06) * (1 - seg(t, T_WARM, T_WARM + 0.2))
    return amt, cold


def level(t):
    return 1 - seg(t, T_WATER, T_EMPTY)


def spray_svg(t, tx, ty, amt, cold):
    if amt <= 0.01:
        return ""
    o = []
    col = mix_hex("#eaf8ff", "#3c9cf0", cold)
    edge = mix_hex("#8cc8ec", "#1c5ca8", cold)
    off = (-t * 1500) % 44
    for k in range(9):
        u = (k - 4) / 4
        x0 = HEAD[0] + u * 44
        x1 = tx + u * 100
        w = 7 if k % 2 else 5
        o.append(f'<path d="M{x0:.1f} {HEAD[1]:.1f} L{x1:.1f} {ty:.1f}" stroke="{edge}" stroke-width="{w+4}" stroke-dasharray="26 18" stroke-dashoffset="{off + k*7:.1f}" stroke-linecap="round" opacity="{0.55*amt:.2f}"/>'
                 f'<path d="M{x0:.1f} {HEAD[1]:.1f} L{x1:.1f} {ty:.1f}" stroke="{col}" stroke-width="{w}" stroke-dasharray="26 18" stroke-dashoffset="{off + k*7:.1f}" stroke-linecap="round" opacity="{0.95*amt:.2f}"/>')
    # splash crown on the target
    for k in range(8):
        ph = (t * 3.2 + k * 0.125) % 1
        a = math.radians(-170 + k * 22.5)
        d = 30 + 70 * ph
        xx = tx + math.cos(a) * (90 + d * 0.6)
        yy = ty + 10 + math.sin(a) * d * 0.6 + 120 * ph * ph
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{7-4*ph:.1f}" fill="{col}" stroke="{edge}" stroke-width="2.5" opacity="{amt*(1-ph):.2f}"/>')
    if cold > 0.3:
        for k in range(5):
            ph = (t * 2 + k * 0.2) % 1
            xx = lerp(HEAD[0], tx, ph) + (k - 2) * 40
            yy = lerp(HEAD[1], ty, ph)
            o.append(glint(xx, yy, ph, 0.35 * cold))
    return "".join(o)


def steam_svg(t, x, y, amt):
    if amt <= 0.01:
        return ""
    o = []
    for k in range(7):
        ph = (t * 0.45 + k / 7) % 1
        xx = x + (k - 3) * 55 + 30 * math.sin(t * 1.3 + k)
        yy = y - ph * 420
        r = 40 + 50 * ph
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="url(#steamg)" opacity="{amt*0.85*math.sin(math.pi*ph):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- world
def world_back(t, fog):
    o = [f'<rect x="-800" y="-900" width="2700" height="{FB+900:.0f}" fill="#eaf3f0"/>']
    # upper wall paint + tiles below
    o.append(f'<rect x="-800" y="1040" width="2700" height="{FB-1040:.0f}" fill="#bfe3dc"/>')
    tiles = []
    for r in range(0, 10):
        y = 1040 + r * 56
        for c in range(-14, 34):
            x = c * 56 + (28 if r % 2 else 0)
            tiles.append(f'M{x} {y} h56 v56 h-56z')
    o.append(f'<path d="{" ".join(tiles)}" fill="none" stroke="#9ccfc6" stroke-width="4"/>')
    o.append(f'<rect x="-800" y="1030" width="2700" height="16" fill="#7fc0b4" stroke="{OL}" stroke-width="4"/>')
    # shower alcove: darker blue tiles
    o.append(f'<rect x="{TRAY_X0}" y="850" width="{TRAY_X1-TRAY_X0}" height="{FB-850:.0f}" fill="#8fc8e8"/>')
    st = []
    for r in range(0, 14):
        y = 850 + r * 54
        for c in range(0, 8):
            x = TRAY_X0 + c * 54 + (27 if r % 2 else 0)
            st.append(f'M{x} {y} h54 v54 h-54z')
    o.append(f'<clipPath id="alc"><rect x="{TRAY_X0}" y="850" width="{TRAY_X1-TRAY_X0}" height="{FB-850:.0f}"/></clipPath>')
    o.append(f'<g clip-path="url(#alc)"><path d="{" ".join(st)}" fill="none" stroke="#6fb0d8" stroke-width="4"/></g>')
    o.append(f'<rect x="{TRAY_X0}" y="850" width="{TRAY_X1-TRAY_X0}" height="{FB-850:.0f}" fill="none" stroke="{OL}" stroke-width="6"/>')
    # floor in perspective (small white/blue checker)
    VP = (540.0, 700.0)
    ys = [FB]
    while ys[-1] < 2500:
        ys.append(VP[1] + (ys[-1] - VP[1]) * 1.075)
    o.append(f'<rect x="-800" y="{FB}" width="2700" height="1400" fill="#f4f7fb"/>')
    tl = []
    xs = list(range(-1100, 2300, 90))
    for i in range(len(ys) - 1):
        y0, y1 = ys[i], ys[i + 1]
        k0 = (y0 - VP[1]) / (FB - VP[1])
        k1 = (y1 - VP[1]) / (FB - VP[1])
        for j in range(len(xs) - 1):
            if (i + j) % 2:
                continue
            a, b = xs[j], xs[j + 1]
            p = [(VP[0] + (a - VP[0]) * k0, y0), (VP[0] + (b - VP[0]) * k0, y0), (VP[0] + (b - VP[0]) * k1, y1), (VP[0] + (a - VP[0]) * k1, y1)]
            tl.append("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in p) + "Z")
    o.append(f'<path d="{" ".join(tl)}" fill="#a9cde6"/>')
    o.append(f'<rect x="-800" y="{FB-14:.0f}" width="2700" height="18" fill="#6aa8c8" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="-800" y="{FB+4}" width="2700" height="40" fill="#0c1a28" opacity="0.08"/>')
    # window (frosty, snow outside) + mirror
    wx, wy, ww, wh = SINK_X - 72, 866, 144, 130
    o.append(f'<rect x="{wx-12}" y="{wy-12}" width="{ww+24}" height="{wh+24}" rx="10" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="url(#winsky)" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<clipPath id="winc"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}"/></clipPath><g clip-path="url(#winc)">')
    o.append(f'<path d="M{wx} {wy+wh-20} Q {wx+50} {wy+wh-44} {wx+90} {wy+wh-26} T {wx+ww} {wy+wh-34} V{wy+wh} H{wx}Z" fill="#ffffff"/>')
    for k in range(14):
        ph = (t * 0.25 + k * 0.071) % 1
        xx = wx + (k * 37) % ww + 8 * math.sin(t * 2 + k)
        yy = wy - 10 + ph * (wh + 20)
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{3+(k%3)}" fill="#ffffff"/>')
    o.append('</g>')
    o.append(f'<path d="M{wx+ww/2} {wy} V{wy+wh} M{wx} {wy+wh/2} H{wx+ww}" stroke="#ffffff" stroke-width="8"/>'
             f'<path d="M{wx} {wy+24} Q {wx+18} {wy+18} {wx+20} {wy} M{wx+ww} {wy+30} Q {wx+ww-24} {wy+22} {wx+ww-26} {wy} M{wx} {wy+wh-30} Q {wx+22} {wy+wh-20} {wx+30} {wy+wh}" fill="none" stroke="#ffffff" stroke-width="8" opacity="0.9"/>')
    mx, my, mw, mh = SINK_X - 70, 1110, 140, 176
    o.append(f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="60" fill="#d8eef8" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M{mx+30} {my+50} l40 -30 M{mx+30} {my+90} l70 -56" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.8"/>'
             f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="60" fill="#ffffff" opacity="{0.45*fog:.2f}"/>')
    # towel hook (between shower and toilet) + hair dryer hook
    o.append(f'<circle cx="{HOOK[0]}" cy="{HOOK[1]}" r="9" fill="#c8d0da" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<circle cx="520" cy="1300" r="9" fill="#c8d0da" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def shower_back(t, g_inside):
    o = []
    # curtain rail + bunched curtain
    o.append(f'<path d="M{TRAY_X0-14} 852 H{TRAY_X1+14}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/><path d="M{TRAY_X0-14} 852 H{TRAY_X1+14}" stroke="#c8d0da" stroke-width="8" stroke-linecap="round"/>')
    cx0, cx1 = TRAY_X0 - 6, TRAY_X0 + 66
    folds = " ".join(f"Q {cx0 + (k+0.5)*(cx1-cx0)/4:.0f} {1580 + (18 if k%2 else -6)} {cx0 + (k+1)*(cx1-cx0)/4:.0f} 1574" for k in range(4))
    o.append(f'<path d="M{cx0} 856 L{cx0} 1574 {folds} L{cx1} 856Z" fill="#ffb3d1" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append("".join(f'<path d="M{cx0 + k*18:.0f} 870 V1560" stroke="#e88ab0" stroke-width="5"/>' for k in range(1, 4)))
    o.append("".join(f'<circle cx="{cx0 + 14 + (k%2)*30}" cy="{900 + k*70}" r="7" fill="#ffffff" opacity="0.8"/>' for k in range(10)))
    for k in range(5):
        o.append(f'<circle cx="{cx0 + 6 + k*15}" cy="852" r="8" fill="none" stroke="{OL}" stroke-width="4"/>')
    # corner shelf (left) with duck
    o.append(f'<path d="M{TRAY_X0+60} 1336 H{TRAY_X0+150} l-12 14 H{TRAY_X0+60}Z" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<g transform="translate({TRAY_X0+124} 1312)"><ellipse cx="0" cy="8" rx="22" ry="16" fill="#ffd23c" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="10" cy="-12" r="12" fill="#ffd23c" stroke="{OL}" stroke-width="4"/><path d="M20 -12 l12 4 l-12 4z" fill="#ff8a2a" stroke="{OL}" stroke-width="3"/>'
             '<circle cx="12" cy="-15" r="2.5" fill="#2a1a10"/></g>')
    o.append(f'<path d="M{SHELF2[0]-34} {SHELF2[1]} H{TRAY_X1-4} v14 H{SHELF2[0]-22}Z" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    # hot pipe from boiler to mixer + riser to the head
    pipe = f"M600 1205 V1236 H{KNOB[0]} V{KNOB[1]-36}"
    o.append(f'<path d="{pipe}" fill="none" stroke="{OL}" stroke-width="22" stroke-linejoin="round"/><path d="{pipe}" fill="none" stroke="#e06a4a" stroke-width="12" stroke-linejoin="round"/>')
    riser = f"M{KNOB[0]} {KNOB[1]-30} V900 H{HEAD[0]+10}"
    o.append(f'<path d="{riser}" fill="none" stroke="{OL}" stroke-width="20" stroke-linejoin="round"/><path d="{riser}" fill="none" stroke="url(#chrome)" stroke-width="11" stroke-linejoin="round"/>'
             f'<path d="M{KNOB[0]-3} 1200 V912" stroke="#ffffff" stroke-width="3" opacity="0.7"/>')
    # shower head (fan)
    hx, hy = HEAD
    o.append(f'<path d="M{hx-10} 900 V914" stroke="{OL}" stroke-width="18"/><path d="M{hx-10} 900 V914" stroke="#c8d0da" stroke-width="10"/>'
             f'<path d="M{hx-48} {hy} L{hx-26} {hy-26} H{hx+26} L{hx+48} {hy}Z" fill="url(#chrome)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<rect x="{hx-52}" y="{hy-4}" width="104" height="12" rx="6" fill="#c8d0da" stroke="{OL}" stroke-width="5"/>'
             + "".join(f'<circle cx="{hx-36+k*12}" cy="{hy+2}" r="2.5" fill="#5a6a7a"/>' for k in range(7)))
    return "".join(o)


def mixer_svg(t):
    """lever angle: hot (pointing up-left) when on, down when off."""
    on = 0.0
    if 0.85 <= t < T_KNOBOFF:
        on = seg(t, 0.85, T_KNOB + 0.05)
    elif T_NKNOB - 0.02 <= t:
        on = seg(t, T_NKNOB - 0.02, T_NKNOB + 0.12)
    ang = lerp(90, -40, on)
    x, y = KNOB
    a = math.radians(ang)
    ex, ey = x + 46 * math.cos(a) * -1, y - 46 * math.sin(a)
    return (f'<circle cx="{x}" cy="{y}" r="34" fill="url(#chrome)" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x-24} {y} A24 24 0 0 1 {x} {y-24}" stroke="#e8432e" stroke-width="7" fill="none"/>'
            f'<path d="M{x} {y-24} A24 24 0 0 1 {x+24} {y}" stroke="#3c9cf0" stroke-width="7" fill="none"/>'
            f'<path d="M{x} {y} L{ex:.1f} {ey:.1f}" stroke="{OL}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M{x} {y} L{ex:.1f} {ey:.1f}" stroke="#eef2f6" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y}" r="12" fill="#c8d0da" stroke="{OL}" stroke-width="4"/>')


def tray_front():
    return (f'<rect x="{TRAY_X0-10}" y="{TRAY_TOP}" width="{TRAY_X1-TRAY_X0+20}" height="{FY-TRAY_TOP+4:.0f}" rx="10" fill="url(#porc)" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M{TRAY_X0+10} {TRAY_TOP+16} H{TRAY_X1-10}" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M{TRAY_X0+4} {FY-10:.0f} H{TRAY_X1-4}" stroke="#b8c6d6" stroke-width="5"/>')


def boiler_svg(t):
    x0, x1, y0, y1 = 578, 722, 852, 1208
    lv = level(t)
    o = [f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="38" fill="url(#boiler)" stroke="{OL}" stroke-width="7"/>',
         f'<rect x="{x0+14}" y="{y0+18}" width="10" height="{y1-y0-60}" rx="5" fill="#ffffff" opacity="0.8"/>']
    gx, gt, gb = GAUGE
    # icons above the gauge: droplet + flame
    o.append(f'<path d="M{gx-26} {gt-34} q10 14 0 22 q-10 -8 0 -22z" fill="#e8432e" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<path d="M{gx+24} {gt-36} q12 12 4 24 q-4 4 -8 0 q-8 -10 4 -24z" fill="#ff9a2a" stroke="{OL}" stroke-width="3"/>')
    # gauge tube
    o.append(f'<rect x="{gx-24}" y="{gt}" width="48" height="{gb-gt}" rx="22" fill="#2b3346" stroke="{OL}" stroke-width="6"/>')
    hgt = (gb - gt - 12) * lv
    low = lv < 0.25
    blink = 1.0 if not low or (t % 0.4) < 0.25 else 0.45
    fill = mix_hex("#3c9cf0", "#f2432e", min(1.0, lv * 4)) if lv > 0.005 else "#3c9cf0"
    if hgt > 2:
        o.append(f'<rect x="{gx-17}" y="{gb-6-hgt:.1f}" width="34" height="{hgt:.1f}" rx="15" fill="{fill}" opacity="{blink:.2f}"/>'
                 f'<rect x="{gx-10}" y="{gb-2-hgt:.1f}" width="7" height="{max(0,hgt-16):.1f}" rx="3" fill="#ffffff" opacity="0.45"/>')
    for k in range(1, 4):
        yy = gb - (gb - gt) * k / 4
        o.append(f'<path d="M{gx+24} {yy:.0f} h12" stroke="{OL}" stroke-width="4"/>')
    # LCD %
    pct = int(math.ceil(lv * 100 - 1e-6)) if lv > 0 else 0
    o.append(f'<rect x="{gx-46}" y="{gb+14}" width="92" height="44" rx="8" fill="#1c2a24" stroke="{OL}" stroke-width="5"/>')
    lcd = "#ff6a4a" if pct > 0 else "#7fc8ff"
    if pct > 0 or (t % 0.5) < 0.3:
        o.append(f'<text x="{gx}" y="{gb+47}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="30" text-anchor="middle" fill="{lcd}">{pct}%</text>')
    # pilot flame window
    o.append(f'<circle cx="{gx}" cy="{y1-28}" r="18" fill="#2b1a14" stroke="{OL}" stroke-width="5"/>')
    if lv > 0.0:
        fl = 1 + 0.15 * math.sin(t * 25)
        o.append(f'<g transform="translate({gx} {y1-20}) scale(1 {fl:.2f})"><path d="M0 -20 Q 10 -6 6 0 Q 0 4 -6 0 Q -10 -6 0 -20Z" fill="#4fa8ff"/><path d="M0 -12 Q 4 -4 2 -1 Q 0 1 -2 -1 Q -4 -4 0 -12Z" fill="#ffffff"/></g>')
    else:
        ph = seg(t, T_EMPTY, T_EMPTY + 1.2)
        if ph < 1:
            o.append(f'<circle cx="{gx+8*ph:.1f}" cy="{y1-40-60*ph:.1f}" r="{6+10*ph:.1f}" fill="#9aa6b4" opacity="{0.8*(1-ph):.2f}"/>')
    # pipe stubs
    o.append(f'<rect x="{gx-60}" y="{y1-4}" width="16" height="30" fill="#c8d0da" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def toilet_svg(t):
    o = []
    x = TOILET_X
    # tank
    o.append(f'<rect x="{x-70}" y="1300" width="140" height="138" rx="16" fill="url(#porc)" stroke="{OL}" stroke-width="7"/>'
             f'<rect x="{x-80}" y="1288" width="160" height="26" rx="10" fill="url(#porc)" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{x-54} 1330 V1414" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>')
    # lever
    lx, ly = lever_tip(t)
    o.append(f'<path d="M{LEVER[0]} {LEVER[1]} L{lx:.1f} {ly:.1f}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M{LEVER[0]} {LEVER[1]} L{lx:.1f} {ly:.1f}" stroke="url(#chrome)" stroke-width="8" stroke-linecap="round"/>'
             f'<circle cx="{LEVER[0]}" cy="{LEVER[1]}" r="11" fill="#c8d0da" stroke="{OL}" stroke-width="4"/>')
    # bowl (front view)
    o.append(f'<path d="M{x-92} {LID_Y+6} Q {x-96} 1600 {x-40} 1630 L{x-46} {FY} H{x+46} L{x+40} 1630 Q {x+96} 1600 {x+92} {LID_Y+6}Z" fill="url(#porc)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M{x-60} {LID_Y+40} Q {x-62} 1570 {x-24} 1600" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round"/>')
    # seat + lid (closed)
    o.append(f'<ellipse cx="{x}" cy="{LID_Y+8}" rx="104" ry="20" fill="#e8eef4" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{x}" cy="{LID_Y}" rx="100" ry="18" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    # flush swirl lines on the bowl while flushing
    if T_FLUSH <= t < T_FLUSH + 1.4:
        for k in range(3):
            ph = (t * 2.5 + k / 3) % 1
            op = (1 - seg(t, T_FLUSH + 1.0, T_FLUSH + 1.4))
            o.append(f'<path d="M{x-50+ph*40:.0f} {1520+k*26} q30 -16 60 0" fill="none" stroke="#3c9cf0" stroke-width="6" stroke-linecap="round" opacity="{op*(1-ph):.2f}"/>')
    return "".join(o)


def sink_back():
    x = SINK_X
    return (f'<rect x="{x-24}" y="{SINK_RIM+40}" width="48" height="{FY-SINK_RIM-40:.0f}" rx="12" fill="url(#porc)" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x-8} {FY-8:.0f} h-30 q-6 0 -6 8 h88 q0 -8 -6 -8 h-30z" fill="#dfe7f0" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x} {SINK_RIM-6} V{SINK_RIM-50} q0 -14 -14 -14 h-32" fill="none" stroke="{OL}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M{x} {SINK_RIM-6} V{SINK_RIM-50} q0 -14 -14 -14 h-32" fill="none" stroke="url(#chrome)" stroke-width="9" stroke-linecap="round"/>'
            f'<ellipse cx="{x}" cy="{SINK_RIM}" rx="96" ry="16" fill="#9fb4c8" stroke="{OL}" stroke-width="6"/>')


def sink_front():
    x = SINK_X
    return (f'<path d="M{x-100} {SINK_RIM} Q {x-96} {SINK_RIM+80} {x} {SINK_RIM+84} Q {x+96} {SINK_RIM+80} {x+100} {SINK_RIM}Z" fill="url(#porc)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M{x-70} {SINK_RIM+18} Q {x-60} {SINK_RIM+56} {x-20} {SINK_RIM+62}" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round"/>'
            f'<rect x="{x-104}" y="{SINK_RIM-8}" width="208" height="16" rx="8" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')


def icicle_svg(t):
    if t < T_ICE0:
        return ""
    p = eout(seg(t, T_ICE0, T_ICE1))
    hx, hy = HEAD
    o = []
    for dx, L in ((-28, 46), (0, 78), (24, 36), (40, 22)):
        ll = L * p
        o.append(f'<path d="M{hx+dx-9} {hy+6} L{hx+dx} {hy+6+ll:.1f} L{hx+dx+9} {hy+6}Z" fill="#d6f2ff" stroke="#3a7ab0" stroke-width="3.5" stroke-linejoin="round"/>')
    o.append(f'<path d="M{hx-48} {hy+4} h96" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{0.9*p:.2f}"/>')
    return "".join(o)


def sputter_svg(t):
    """last spits of water + single icy drop."""
    o = []
    hx, hy = HEAD
    if T_SPUT <= t < T_SPUT + 0.5:
        for k, t0 in enumerate((T_SPUT, T_SPUT + 0.18, T_SPUT + 0.31)):
            p = seg(t, t0, t0 + 0.25)
            if 0 < p < 1:
                xx = hx + (k - 1) * 30
                o.append(f'<path d="M{xx:.0f} {hy+10+180*p*p:.0f} q7 11 0 16 q-7 -5 0 -16z" fill="#bfe8ff" stroke="#3a7ab0" stroke-width="3" opacity="{1-p:.2f}"/>')
        ph = seg(t, T_SPUT, T_SPUT + 0.5)
        o.append(f'<circle cx="{hx+20}" cy="{hy+10}" r="{8+20*ph:.1f}" fill="#e8eef4" opacity="{0.7*(1-ph):.2f}"/>')
    if T_DROP - 0.3 <= t < T_DROP + 0.05:
        p = seg(t, T_DROP - 0.3, T_DROP)
        y = lerp(hy + 14, N_SH[1] - NR, ein(p))
        o.append(f'<path d="M{hx} {y-18:.1f} q12 18 0 26 q-12 -8 0 -26z" fill="#9fdcff" stroke="#2a6aa0" stroke-width="3.5"/>')
    return "".join(o)


# ---------------------------------------------------------------- drawing characters
def draw_grumpo(ctx, g, t):
    o = []
    gx, gy = g["x"], g["y"]
    if not g["inside"]:
        o.append(shadow(gx, FY + 4, 140, max(0.3, 1 - (FY - GR - gy) / 500)))
    if g["pink"] > 0:
        o.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="190" fill="url(#pinkglow)" opacity="{g["pink"]:.2f}"/>')
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, gx, gy, GS, ex, 0.0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(gx, gy, GS, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"]))
    tint = []
    if g["blue"] > 0:
        tint.append(f'<circle r="127" fill="#6ab8ff" opacity="{0.45*g["blue"]:.2f}"/>')
    if g["pink"] > 0:
        tint.append(f'<circle r="127" fill="#ff8fc0" opacity="{0.22*g["pink"]:.2f}"/>'
                    '<ellipse cx="-60" cy="40" rx="20" ry="11" fill="#ff5a8a" opacity="0.5"/><ellipse cx="60" cy="40" rx="20" ry="11" fill="#ff5a8a" opacity="0.5"/>')
    if tint:
        o.append(f'<g transform="translate({gx:.1f} {gy:.1f}) rotate({g["rot"]:.1f}) scale({GS*g["sx"]:.3f} {GS*g["sy"]:.3f})">{"".join(tint)}</g>')
    if g["towel"] > 0:
        o.append(towel_svg(gx, gy + 6, GS * g["sx"], g["towel"]))
    return "".join(o)


def draw_g_arms(g, held=""):
    o = []
    gx, gy = g["x"], g["y"]
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        o.append(arm(gx + side * GR * 0.8, gy + 34, hp[0], hp[1], INK, 12, 16))
    o.append(held)
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is not None:
            o.append(hand(hp[0], hp[1], GFILL, 16))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    o = []
    nx, ny = n["x"], n["y"]
    if n["where"] == "floor":
        o.append(shadow(nx, FY + 4, 118, max(0.3, 1 - (FY - NR - ny) / 500)))
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, nx, ny, NR, ex, rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["blue"] > 0:
        o.append(f'<g transform="translate({nx:.1f} {ny:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})" opacity="{min(1.0, 1.3*n["blue"]):.2f}">'
                 f'<circle r="{NR}" fill="#8fcfff" stroke="#2a5a8a" stroke-width="6"/><circle cx="{-NR*0.14:.1f}" cy="{-NR*0.16:.1f}" r="{NR*0.86:.1f}" fill="#bfe6ff"/>'
                 f'<ellipse cx="{-NR*0.42:.1f}" cy="{-NR*0.52:.1f}" rx="{NR*0.2:.1f}" ry="{NR*0.1:.1f}" fill="#fff" opacity="0.8" transform="rotate(-35 {-NR*0.42:.1f} {-NR*0.52:.1f})"/></g>')
    if n["face"]:
        o.append(n_face(nx, ny, NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["ring"] > 0:
        o.append(f'<g transform="translate({nx:.1f} {ny:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">'
                 f'<circle cx="-4" cy="18" r="42" fill="none" stroke="#e2453a" stroke-width="10" opacity="{0.75*n["ring"]:.2f}"/></g>')
    if n["blue"] > 0:
        b = n["blue"]
        o.append(f'<g transform="translate({nx:.1f} {ny:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">'
                 f'<path d="M-70 -78 Q -40 -104 0 -108 Q 40 -104 70 -78 Q 50 -70 36 -86 Q 20 -66 0 -88 Q -20 -66 -36 -86 Q -50 -70 -70 -78Z" fill="#eaf8ff" stroke="#7ab8e0" stroke-width="4" opacity="{b:.2f}"/>'
                 f'<path d="M-8 {NR-6} l8 {30*b:.1f} l8 {-30*b:.1f}z" fill="#d6f2ff" stroke="#3a7ab0" stroke-width="3" opacity="{b:.2f}"/></g>')
    o.append(foam_svg(nx, ny, NR, n["foam"], n["cover"], t, n["sx"], n["sy"]))
    return "".join(o)


def draw_n_arms(n, held=""):
    o = []
    nx, ny = n["x"], n["y"]
    for side, hp in ((-1, n["hl"]), (1, n["hr"])):
        if hp is None:
            continue
        o.append(arm(nx + side * NR * 0.78, ny + 30, hp[0], hp[1], NS, 9, 14))
    o.append(held)
    for side, hp in ((-1, n["hl"]), (1, n["hr"])):
        if hp is not None:
            o.append(hand(hp[0], hp[1], NB, 13))
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (500, 1250, 1.30)), (1.45, (480, 1255, 1.32)), (1.85, (560, 1140, 1.40)), (2.3, (560, 1140, 1.40)),
      (2.75, (420, 1260, 1.38)), (4.9, (430, 1260, 1.36)), (5.7, (690, 1250, 1.30)), (7.1, (690, 1250, 1.30)),
      (8.0, (560, 1255, 1.30)), (8.9, (470, 1245, 1.32)), (9.9, (430, 1220, 1.32)), (11.3, (420, 1225, 1.36)),
      (12.2, (520, 1260, 1.30)), (13.0, (560, 1265, 1.30)), (13.85, (430, 1300, 1.46)), (14.95, (430, 1300, 1.50)),
      (15.6, (600, 1270, 1.32)), (16.9, (610, 1265, 1.30)), (17.35, (540, 1150, 1.38)), (17.8, (540, 1160, 1.36)),
      (18.4, (560, 1260, 1.30)), (19.3, (560, 1260, 1.30)), (19.8, (480, 1260, 1.30)), (20.5, (440, 1200, 1.38)), (21.3, (440, 1200, 1.40)),
      (21.6, (560, 1110, 1.42)), (22.0, (560, 1110, 1.42)), (22.6, (460, 1290, 1.36)), (24.2, (460, 1300, 1.40))]
SHAKES = [(T_LID, 6, 0.2), (T_LANDG, 6, 0.2), (T_SINK, 10, 0.3), (T_COLD0, 12, 0.35), (T_TOSSL, 12, 0.3),
          (T_STICK, 8, 0.2), (T_POP, 6, 0.15), (T_REST, 8, 0.2), (T_YANK, 10, 0.2), (T_BONK, 14, 0.3), (T_DROP, 5, 0.15)]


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
    amt, cold = water_state(t)
    hot_time = seg(t, 1.2, 4.0) * (1 - seg(t, T_EMPTY, T_EMPTY + 2.5))
    L = [world_back(t, hot_time), shower_back(t, g["inside"]), mixer_svg(t), boiler_svg(t)]

    # spray target
    if T_LIFT <= t < T_TOSS + 0.05:
        tx, ty = n["x"], n["y"] - NR * n["sy"]
        if t < T_HELD:
            p = seg(t, T_LIFT, T_HELD)
            ty = lerp(g["y"] - GR, ty, p)
            tx = lerp(g["x"], tx, p)
    elif g["inside"]:
        tx, ty = g["x"], g["y"] - GR * g["sy"] + 6
    else:
        tx, ty = N_SH[0], N_SH[1] - NR
    steam_amt = amt * (1 - cold) * seg(t, T_WATER, T_WATER + 0.8)

    # characters inside the shower are drawn before the tray front
    if g["inside"]:
        L.append(draw_grumpo(ctx, g, t))
    if n["where"] == "shower":
        L.append(draw_nibbo(ctx, n, t))
    L.append(tray_front())
    L.append(spray_svg(t, tx, ty, amt, cold))
    L.append(sputter_svg(t))
    L.append(icicle_svg(t))
    L.append(steam_svg(t, 270, 1380, steam_amt))
    # towel on its hook until Grumpo takes it
    if t < T_TOWEL:
        L.append('<g transform="translate(520 1300)"><path d="M-30 4 h60 l6 150 q-36 12 -72 0z" fill="#ff8fc0" stroke="#221c2e" stroke-width="6" stroke-linejoin="round"/>'
                 '<path d="M-28 120 h56 M-27 136 h54" stroke="#e0609a" stroke-width="6"/><path d="M-14 20 v90" stroke="#ffd0e6" stroke-width="7" stroke-linecap="round"/></g>')
    elif t < T_TOWEL + 0.2:
        p = seg(t, T_TOWEL - 0.0, T_TOWEL + 0.2)
        x, y = arc(p, (520, 1380), (g["x"], g["y"] - 120), 80)
        L.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*300:.0f})"><path d="M-40 -30 q40 -30 80 0 q-10 50 -40 60 q-30 -10 -40 -60z" fill="#ff8fc0" stroke="#221c2e" stroke-width="6"/></g>')
    L.append(toilet_svg(t))
    L.append(sink_back())
    if n["where"] == "sink":
        L.append(draw_nibbo(ctx, n, t))
    L.append(sink_front())
    # hair dryer on its hook
    if t < T_DRYER + 0.25:
        L.append(f'<path d="M{HOOK[0]} {HOOK[1]} v18" stroke="{OL}" stroke-width="6"/>' + dryer_svg(HOOK[0] + 14, HOOK[1] + 40, 0, False))
    # plunger (when lying/leaning: behind characters)
    pl = plunger_state(t)
    pl_front = T_PGRAB <= t < T_YANK + 0.35
    if not pl_front:
        L.append(plunger_svg(*pl))

    # characters outside
    if not g["inside"]:
        L.append(draw_grumpo(ctx, g, t))
    if n["where"] == "floor":
        L.append(draw_nibbo(ctx, n, t))

    # held items
    bx, by, brot, bsq = bottle_state(g, t)
    g_held = ""
    if T_SWING - 0.02 <= t < T_BACK_SH + 0.02:
        g_held = bottle_svg(bx, by, brot, bsq)
    if t >= T_DRYER + 0.25:
        hx, hy = g["hr"]
        on = t >= T_DRYON
        g_held = dryer_svg(hx + 6, hy - 58, -12 + 3 * math.sin(t * 20) if on else -12, on)
    n_held = ""
    if pl_front:
        n_held = plunger_svg(*pl)
    L.append(draw_n_arms(n, n_held))
    L.append(draw_g_arms(g, g_held))
    if t < T_SWING - 0.02 or t >= T_BACK_SH + 0.02:
        L.append(bottle_svg(SHELF2[0], SHELF2[1] - 18, 0, 0))
    # held Nibbo goes over Grumpo's hands -> redraw on top while held
    # (he is drawn as a floor character, after Grumpo)

    # ---------------- effects
    FX = []
    FX.append(speed_lines(g["x"] + 120, g["y"] - 20, 180, 0.8 * (1 - seg(t, 0.35, 0.5))))
    FX.append(speed_lines(n["x"] + 90, n["y"], 160, 0.8 * (1 - seg(t, 0.3, 0.45))))
    FX.append(impact(n["x"] - 10, n["y"] + 60, seg(t, T_SWAT, T_SWAT + 0.22)))
    if T_LID <= t < 1.5:
        FX.append(stars_ring(N_LID[0], N_LID[1] - 100, t))
    FX.append(symbol(N_LID[0] - 120, N_LID[1] - 120, "!", seg(t, T_SEEG, T_SEEG + 0.5), "#ffb020"))
    if 1.85 <= t < 2.35:
        p = seg(t, 1.85, 2.35)
        FX.append(f'<path d="M{GAUGE[0]-70} {GAUGE[2]-40:.0f} l-26 -16 m26 16 l-26 16" fill="none" stroke="#ff3a2a" stroke-width="8" stroke-linecap="round" opacity="{math.sin(math.pi*p):.2f}"/>')
    FX.append(shiver_lines(n["x"], n["y"], NR, t, n["shiver"] * (0.6 if n["blue"] < 0.1 else 1.0)))
    for tt in (T_TAP1, T_TAP2):
        FX.append(impact(G_SH[0] + GR * 0.9, G_SH[1] + 10, seg(t, tt, tt + 0.14), "#ffffff"))
    if T_PLEASE <= t < T_EYE1:
        for k in range(3):
            FX.append(glint(n["x"] - 40 + k * 40, n["y"] - 70 - 20 * (k % 2), seg(t, T_PLEASE + k * 0.12, T_PLEASE + 0.35 + k * 0.12), 0.45))
    if T_SQ0 <= t < T_SQ1 + 0.1:
        for k in range(4):
            ph = (t * 4 + k / 4) % 1
            FX.append(f'<circle cx="{n["x"] - 30 + k*20 + 10*math.sin(t*9+k):.1f}" cy="{n["y"] - 130 - ph*80:.1f}" r="{8+6*ph:.1f}" fill="none" stroke="#bfe8ff" stroke-width="4" opacity="{1-ph:.2f}"/>')
    FX.append(dust(842, FY - 6, seg(t, T_FLIP, T_FLIP + 0.35), 0.6))
    FX.append(drops_fx(SINK_X, SINK_RIM - 10, seg(t, T_SINK, T_SINK + 0.5), 9))
    if T_SLIP - 0.1 <= t < T_FLIP:
        FX.append(speed_lines(n["x"] - 100, n["y"] + 20, 0, 0.8))
    if T_SINK + 0.3 <= t < T_OUT_SINK:
        for k in range(2):
            ph = (t * 1.2 + k * 0.5) % 1
            FX.append(f'<circle cx="{SINK_X - 40 + k*70 + 10*math.sin(t*3+k):.1f}" cy="{SINK_RIM - 40 - ph*90:.1f}" r="{7+8*ph:.1f}" fill="none" stroke="#bfe8ff" stroke-width="4" opacity="{1-ph:.2f}"/>')
    FX.append(snow_bits(n["x"], n["y"] - 80, seg(t, T_SHAKE, T_SHAKE + 0.45), 10))
    FX.append(bulb(n["x"] + 10, n["y"] - 190, seg(t, T_BULB, T_BULB + 0.6)))
    FX.append(impact(LEVER[0] - 60, LEVER[1] + 30, seg(t, T_FLUSH, T_FLUSH + 0.2), "#bfe8ff"))
    FX.append(symbol(G_SH[0], G_SH[1] - 330, "!", seg(t, T_YELP, T_YELP + 0.45)))
    if T_COLD0 <= t < T_GRABN:
        FX.append(shiver_lines(g["x"], g["y"], GR, t, 1.0))
    if T_GRABN <= t < T_LIFT:
        FX.append(speed_lines(n["x"] + 60, n["y"], 180, 0.8))
    FX.append(dust(560, FY - 6, seg(t, T_TOSSL, T_TOSSL + 0.45), 0.7, "#eaf8ff"))
    FX.append(snow_bits(n["x"], n["y"] - 40, seg(t, T_TOSSL, T_TOSSL + 0.5), 8))
    FX.append(symbol(n["x"], n["y"] - 175, "!", seg(t, T_SEEP, T_SEEP + 0.45), "#ffb020"))
    FX.append(impact(G_SH[0] + 46, G_SH[1] + 54, seg(t, T_STICK, T_STICK + 0.2), "#ffffff"))
    if T_STICK + 0.1 <= t < T_POP:
        FX.append(sweat(n["x"] + 70, n["y"] - 90, (t * 2.4) % 1))
        FX.append(sweat(n["x"] - 30, n["y"] - 110, (t * 2.4 + 0.5) % 1))
        FX.append(speed_lines(n["x"] + 120, n["y"] - 10, 180, 0.35 + 0.25 * math.sin(t * 20)))
    FX.append(impact(G_SH[0] + 46, G_SH[1] + 54, seg(t, T_POP, T_POP + 0.18), "#ffffff"))
    FX.append(impact(n["x"] - 40, n["y"] + 6, seg(t, T_REST, T_REST + 0.2), "#ffffff"))
    FX.append(impact(n["x"] - 40, n["y"] + 6, seg(t, T_YANK, T_YANK + 0.2), "#fff6a8"))
    FX.append(impact(n["x"] + 70, n["y"], seg(t, T_BONK, T_BONK + 0.25)))
    if T_BONK <= t < 18.4:
        FX.append(stars_ring(n["x"], n["y"] - 100, t))
    if T_EMPTY - 0.1 <= t < T_EMPTY + 0.6:
        FX.append(glint(GAUGE[0] + 50, GAUGE[2] - 10, seg(t, T_EMPTY, T_EMPTY + 0.5), 0.6))
    if T_EXIT <= t < 19.2:
        for k in range(4):
            FX.append(glint(g["x"] - 100 + k * 66, g["y"] - 60 + 40 * (k % 2), seg(t, T_EXL + k * 0.12, T_EXL + 0.45 + k * 0.12), 0.6))
    FX.append(dust(420, FY - 6, seg(t, T_EXL, T_EXL + 0.4), 0.7))
    if T_DASH <= t < T_NIN:
        FX.append(speed_lines(n["x"] + 100, n["y"] + 20, 200, 0.8))
    FX.append(symbol(N_SH[0], N_SH[1] - 180, "?", seg(t, T_SPUT + 0.2, T_SPUT + 0.75), "#3c9cf0"))
    FX.append(drops_fx(N_SH[0], N_SH[1] - NR, seg(t, T_DROP, T_DROP + 0.35), 6, "#9fdcff"))
    FX.append(symbol(N_SH[0] + 20, N_SH[1] - 180, "!", seg(t, T_LOOKUP, T_LOOKUP + 0.5), "#ffb020"))
    if t >= T_DRYON:
        hx, hy = g["hr"]
        FX.append(air_lines(hx - 70, hy - 90, 196, t, 0.9))
    if t >= T_WINK:
        FX.append(glint(g["x"] - 40, g["y"] - 20, seg(t, T_WINK, T_WINK + 0.4), 0.7))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Hot water for", "ONLY 1 SHOWER!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.8, 1.0); sfx(0.02, "whoosh", 0.6, 1.4)
    sfx(0.05, "chatter", 0.35, 1.0)
    sfx(0.1, "hop", 0.6, 1.3)
    sfx(T_SWAT, "slap", 1.0, 1.0); sfx(T_SWAT + 0.02, "squeak", 0.5, 1.4)
    sfx(T_SWAT + 0.05, "slide_up", 0.4, 1.4)
    sfx(T_LANDG, "thud", 0.6, 1.0)
    sfx(T_LID, "boing", 0.7, 1.2); sfx(T_LID, "clack", 0.6, 1.1)
    sfx(T_KNOB, "click", 0.7, 1.0)
    # shower bed while running
    tt = T_WATER
    while tt < T_EMPTY - 0.3:
        sfx(tt, "shower", 0.8, 1.0)
        tt += 1.4
    sfx(T_WATER + 0.3, "cool", 0.4, 1.0)
    sfx(1.6, "hum" if False else "innocent_whistle", 0.35, 1.2)
    sfx(1.35, "chatter", 0.45, 1.1)
    sfx(T_SEEG, "alert", 0.5, 1.1); sfx(T_SEEG + 0.05, "gasp", 0.5, 1.3)
    sfx(T_HOP1, "hop", 0.6, 1.3); sfx(2.8, "tap", 0.4, 1.2)
    sfx(T_TAP1, "tap", 0.8, 1.2); sfx(T_TAP2, "tap", 0.8, 1.3)
    sfx(T_PLEASE, "shine", 0.6, 1.3)
    sfx(T_POINT, "blip", 0.4, 1.3)
    sfx(T_EYE1, "zip", 0.3, 1.6)
    sfx(T_GRAB_SH, "whoosh", 0.4, 1.4)
    sfx(T_SQ0, "squish", 0.9, 0.8); sfx(T_SQ0 + 0.12, "squish", 0.8, 0.7); sfx(T_SQ0 + 0.24, "squish", 0.7, 0.9)
    sfx(T_SQ1 + 0.1, "bubbles", 0.5, 1.2)
    sfx(T_BLIND0 + 0.2, "wobble", 0.5, 1.3)
    sfx(T_SLIP, "squeak_slide", 0.9, 1.1); sfx(T_SLIP + 0.05, "slide_up", 0.6, 1.3)
    sfx(T_FLIP, "bonk", 0.6, 1.4); sfx(T_FLIP + 0.04, "boing", 0.5, 1.4)
    sfx(T_SINK, "splash_small", 1.0, 1.0); sfx(T_SINK + 0.02, "squish", 0.6, 0.9)
    sfx(T_SINK + 0.35, "bubbles", 0.4, 1.1)
    sfx(6.4, "innocent_whistle", 0.35, 1.25)
    sfx(T_OUT_SINK, "cork_pop", 0.7, 1.2)
    sfx(T_SHAKE, "shaker", 0.6, 1.3)
    sfx(T_BULB, "ding", 0.6, 1.4)
    sfx(T_HOP_LID, "hop", 0.6, 1.3)
    sfx(T_HOP_LID + 0.4, "clack", 0.4, 1.2)
    sfx(T_FLUSH - 0.05, "clank", 0.5, 1.4)
    sfx(T_FLUSH, "flush", 1.1, 1.0)
    sfx(T_COLD0, "freeze", 0.6, 1.0)
    sfx(T_YELP, "yelp", 1.0, 0.75)
    sfx(T_YELP + 0.05, "boing", 0.5, 0.9)
    sfx(T_GRABN - 0.02, "thud", 0.5, 1.0)
    sfx(T_GRABN, "whoosh", 0.6, 1.2); sfx(T_GRABN + 0.3, "gasp", 0.6, 1.3)
    sfx(T_HELD - 0.1, "yelp", 0.7, 1.6)
    sfx(T_HELD, "chatter", 0.8, 1.0); sfx(T_HELD + 0.85, "chatter", 0.7, 1.05)
    sfx(T_HELD + 0.4, "freeze", 0.4, 1.3)
    sfx(T_WARM, "cool", 0.4, 1.0)
    sfx(T_TOSS, "whoosh", 0.7, 1.0)
    sfx(T_TOSSL, "ice_shatter", 0.6, 1.2); sfx(T_TOSSL, "thud", 0.6, 1.3)
    sfx(T_TOSSL + 0.1, "chatter", 0.6, 1.1)
    sfx(T_SEEP, "alert", 0.5, 1.2)
    sfx(T_FETCH, "tiptoe", 0.5, 1.2)
    sfx(T_PGRAB, "squeak", 0.4, 1.4)
    sfx(T_CHARGE, "whoosh", 0.6, 1.2)
    sfx(T_STICK, "plunger", 1.0, 0.9)
    sfx(T_STICK + 0.15, "strain", 0.8, 1.3)
    sfx(T_STICK + 0.55, "stretch", 0.5, 1.4)
    for k in range(4):
        sfx(T_STICK + 0.2 + k * 0.22, "squeak", 0.25, 1.6 + 0.1 * (k % 2))
    sfx(14.3, "strain", 0.7, 1.45)
    sfx(13.95, "innocent_whistle", 0.35, 1.1)
    sfx(T_POP, "plunger", 1.0, 1.2)
    sfx(T_REST, "plunger", 1.1, 0.85); sfx(T_REST + 0.05, "gasp", 0.5, 1.4)
    sfx(T_REST + 0.2, "mff", 0.6, 1.2)
    sfx(T_YANK, "plunger", 1.3, 0.75); sfx(T_YANK + 0.03, "cork_pop", 0.7, 0.9)
    sfx(T_YANK + 0.05, "slide_up", 0.5, 1.2)
    sfx(T_BONK, "bonk", 1.1, 1.1); sfx(T_BONK + 0.05, "boing", 0.5, 1.2)
    sfx(T_YANK + 0.4, "clatter", 0.5, 1.2)
    sfx(16.6, "innocent_whistle", 0.35, 1.0)
    sfx(T_EMPTY - 0.35, "sputter", 0.6, 1.1)
    sfx(T_EMPTY, "power_off", 0.6, 1.0)
    sfx(T_KNOBOFF, "click", 0.6, 1.0)
    sfx(T_EXIT, "hop", 0.6, 1.0)
    sfx(T_TOWEL, "whoosh", 0.5, 1.4); sfx(T_TOWEL + 0.2, "pop", 0.5, 1.3)
    sfx(T_EXL, "thud", 0.5, 1.1)
    sfx(T_EXL + 0.1, "shine", 0.6, 1.2)
    sfx(T_GEST, "innocent_whistle", 0.4, 1.0)
    sfx(T_JOY, "cheer", 0.5, 1.4)
    sfx(T_DASH, "whoosh", 0.7, 1.4); sfx(T_DASH + 0.05, "hop", 0.6, 1.4)
    sfx(T_NIN, "thud", 0.4, 1.3)
    sfx(T_DRYER + 0.1, "whoosh", 0.3, 1.4)
    sfx(T_NKNOB, "click", 0.7, 1.0)
    sfx(T_SPUT, "sputter", 1.0, 1.0)
    sfx(T_SPUT + 0.15, "gasp", 0.4, 1.4)
    sfx(T_DROP, "drip", 1.0, 0.9); sfx(T_DROP + 0.02, "tink", 0.6, 1.4)
    sfx(T_ICE0, "freeze", 0.8, 1.0)
    sfx(T_ICE0 + 0.4, "chatter", 0.7, 1.0)
    tt = T_DRYON
    while tt < DUR - 0.5:
        sfx(tt, "hairdryer", 0.55, 1.0)
        tt += 1.5
    sfx(T_LOOKUP, "alert", 0.4, 0.9)
    sfx(T_LOOKUP + 0.2, "error_beep", 0.5, 1.0)
    sfx(T_TURN, "deflate", 0.6, 1.0)
    for k in range(3):
        sfx(T_TURN + 0.4 + k * 0.85, "chatter", 0.6, 1.0 + 0.05 * k)
    sfx(T_WINK, "shine", 0.8, 1.3)
    sfx(T_WINK + 0.05, "pop", 0.4, 1.5)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
