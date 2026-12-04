"""Grumpo & Nibbo — Episode 38: Who Gets the TOP BUNK? (camp-cabin bunk bed, evening, 60 fps).

Side cut-away of a log cabin: a wooden bunk bed (two decks, posts, ladder on the right), a hanging lamp with a
pull cord, a night window (moon, pines), rug, backpack. '1 thing, 2 people': there is ONE top bunk.
Structure E (one chain that keeps growing: every grab for the top bunk is bigger than the last -> the bed breaks).
Ending: they make peace / share — the broken bunk has become TWO beds.
  0. Both dash in; Grumpo belly-flops straight onto the top bunk, smugly points Nibbo to the bottom one.
  1. Nibbo bonks the underside twice (Grumpo peeks, Nibbo fakes sleep), then coils into his mattress and
     launches -> Grumpo is catapulted into the ceiling and tumbles to the floor. Nibbo climbs up and tucks in.
  2. Grumpo jumps, grabs the overhanging mattress corner and yanks it out (tablecloth trick). Sleeping Nibbo
     hangs in the air, wakes, drops onto the bare slats -> xylophone notes -> off the end, down the ladder.
     Grumpo flings the mattress back up and leaps after it.
  3. Nibbo climbs the ladder with his pillow: WHUMP. Pillow fight speeds up, feathers fly. Grumpo's giant
     overhead swing misses (Nibbo ducks) and smashes the post: pillow bursts, pins pop, the top deck tilts and
     slides off with Grumpo onto the floor. Nibbo is shaken off the ladder onto the bottom bunk.
  4. Feathers settle: two beds, side by side. They look at each other, grin, high five, tuck in; Grumpo pulls
     the lamp cord, moonlight, both snore in sync; their snore bubbles meet as a heart.
Hook: "Grumpo vs Nibbo:" / "TOP BUNK!". No counter.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 21.2
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FY = 1690.0           # floor
CEIL = 900.0          # ceiling underside
PL, PR = 330.0, 730.0  # bunk post centres
DCX, DHW = 530.0, 215.0
TOP_RAIL = 1255.0     # top deck rail top (world, untilted)
BOT_RAIL = 1585.0
MATT = 43.0
LAD_X = 807.0
RUNGS = (1620.0, 1510.0, 1400.0, 1290.0)
LAMP = (200.0, 1062.0)
CORD_END = 1372.0
WIN = (-70.0, 1000.0, 160.0, 1240.0)

G_TOP = (585.0, TOP_RAIL - MATT - 106)       # 1106
N_BOT = (540.0, BOT_RAIL - MATT - 102)       # 1440
N_TOP = (585.0, TOP_RAIL - MATT - 100)       # 1112
N_LMID = (LAD_X, 1400.0 - 106)
N_LHI = (LAD_X, 1290.0 - 106)
G_FLOOR = (170.0, FY - GR)
G_FMAT = (130.0, FY - MATT - 106)            # sitting on the mattress lying on the floor
N_FLOOR = (LAD_X, FY - NR)
G_END = (95.0, FY - 30 - MATT - 106)         # on the fallen deck (now a floor bed)
BOT_PILLOW = (690.0, BOT_RAIL - MATT - 18)

# ---------------------------------------------------------------- times
T_GLAND = 0.55
T_NLAD0, T_NLAD1 = 0.05, 0.35
T_POINT0, T_POINT1 = 0.85, 1.5
T_NDOWN0, T_NDOWN1 = 1.55, 1.95
T_GTUCK = 2.0
T_B1, T_B2 = 2.65, 2.95
T_FAKE0, T_FAKE1 = 3.1, 3.7
T_COIL, T_LAUNCH, T_HIT = 3.85, 4.2, 4.28
T_CEIL, T_GFLOOR = 4.42, 5.0
T_NUP0, T_NUP1, T_NUP2, T_NUP3 = 4.6, 4.9, 4.95, 5.25
T_NTUCK = 5.3
T_SPOT, T_JUMP, T_HANG, T_YANK, T_YANK1, T_MLAND, T_GSIT = 6.25, 6.5, 6.78, 6.95, 7.12, 7.35, 7.38
T_NWAKE, T_NLOOK, T_NCAM, T_NDROP = 7.25, 7.35, 7.45, 7.6
SLAT_HITS = ((7.72, 585.0), (7.95, 640.0), (8.15, 700.0))
T_FLIPOFF, T_LADDER, T_NFLOOR = 8.15, 8.4, 8.85
T_GOFF, T_GRABM, T_FLING0, T_FLING1, T_GLEAP0, T_GLEAP1 = 8.55, 8.75, 8.8, 9.1, 9.15, 9.55
T_GTUCK2 = 9.6
T_NANGRY, T_NPIL0, T_NPIL1 = 9.8, 10.05, 10.2
T_NCL0, T_NCL1, T_NCL2, T_NCL3 = 10.4, 10.6, 10.65, 10.9
T_WHUMP = 11.05
T_GSIT2, T_GPIL0, T_GPIL1 = 11.3, 11.35, 11.5
G_HITS = (11.7, 12.15, 12.48)
N_HITS = (11.95, 12.32, 12.62)
T_WIND, T_DUCK, T_MISS = 12.8, 13.05, 13.2
T_TILT0, T_TILT1, T_CRASH = 13.35, 13.65, 14.1
T_NOFF1 = 14.5
T_LOOK, T_REAL, T_SMILE, T_FIVE0, T_FIVE, T_FLOP = 15.3, 15.55, 15.7, 16.0, 16.3, 16.6
T_TUCK3 = 16.7
T_CORD0, T_PULL, T_OFF = 17.3, 17.55, 17.6
T_SNORE = 17.9
T_HEART = 19.7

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


def rot_pt(x, y, cx, cy, a):
    r = math.radians(a)
    dx, dy = x - cx, y - cy
    return cx + dx * math.cos(r) - dy * math.sin(r), cy + dx * math.sin(r) + dy * math.cos(r)


# ---------------------------------------------------------------- defs
EXTRA_DEFS = (
    '<linearGradient id="nightsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d2a5c"/><stop offset="0.7" stop-color="#3b4f8f"/><stop offset="1" stop-color="#6a6fa8"/></linearGradient>'
    '<radialGradient id="lampglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe9a8" stop-opacity="0.55"/><stop offset="0.5" stop-color="#ffd27a" stop-opacity="0.18"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="moonglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0.3" stop-color="#fffbe0" stop-opacity="0.8"/><stop offset="1" stop-color="#fffbe0" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="beam" x1="0" y1="0" x2="0.6" y2="1"><stop offset="0" stop-color="#d8e6ff" stop-opacity="0.28"/><stop offset="1" stop-color="#d8e6ff" stop-opacity="0.04"/></linearGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.65" stop-color="#1a0c06" stop-opacity="0"/><stop offset="1" stop-color="#1a0c06" stop-opacity="0.32"/></radialGradient>'
    '<pattern id="tick" width="26" height="60" patternUnits="userSpaceOnUse"><rect width="26" height="60" fill="#f6efe0"/><rect x="0" width="7" height="60" fill="#9cc3e6"/></pattern>'
    '<pattern id="plaidR" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="44" height="44" fill="#e2483a"/>'
    '<rect y="16" width="44" height="12" fill="#b92e26" opacity="0.8"/><rect x="16" width="12" height="44" fill="#b92e26" opacity="0.6"/>'
    '<rect y="20" width="44" height="3" fill="#ffd9a0" opacity="0.8"/><rect x="20" width="3" height="44" fill="#ffd9a0" opacity="0.7"/></pattern>'
    '<pattern id="plaidT" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="44" height="44" fill="#2fae9e"/>'
    '<rect y="16" width="44" height="12" fill="#1f8478" opacity="0.8"/><rect x="16" width="12" height="44" fill="#1f8478" opacity="0.6"/>'
    '<rect y="20" width="44" height="3" fill="#fff3c4" opacity="0.8"/><rect x="20" width="3" height="44" fill="#fff3c4" opacity="0.7"/></pattern>'
)


# ---------------------------------------------------------------- small FX
def sweat(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    return f'<path d="M{x:.1f} {y+10*p:.1f} q10 16 0 24 q-10 -8 0 -24z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p*0.6:.2f}"/>'


def dust(x, y, p, s=1.0, col="#efe2cc", st="#b49a78"):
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
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def note(x, y, p, col="#ff6fa8"):
    """musical-note icon popping up."""
    if p <= 0 or p >= 1:
        return ""
    sc = eback(min(1, p * 4)) * 0.9
    op = 1 if p < 0.7 else (1 - p) / 0.3
    yy = y - 70 * p
    return (f'<g transform="translate({x + 10*math.sin(p*9):.1f} {yy:.1f}) scale({sc:.2f}) rotate({-12 + 20*math.sin(p*7):.1f})" opacity="{op:.2f}">'
            f'<path d="M6 -48 V8" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M6 -48 q22 6 26 28 q-10 -12 -26 -12" fill="{col}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M6 -48 V8" stroke="{col}" stroke-width="5" stroke-linecap="round"/>'
            f'<ellipse cx="-6" cy="10" rx="17" ry="13" transform="rotate(-22 -6 10)" fill="{col}" stroke="{OL}" stroke-width="6"/></g>')


def heart(x, y, s, op=1.0, col="#ff5a8a"):
    if s <= 0 or op <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            f'<path d="M0 26 C -40 -2 -34 -34 -12 -34 C -2 -34 0 -24 0 -20 C 0 -24 2 -34 12 -34 C 34 -34 40 -2 0 26Z" fill="{col}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            '<ellipse cx="-14" cy="-20" rx="7" ry="4" fill="#fff" opacity="0.6" transform="rotate(-30 -14 -20)"/></g>')


def zz(x, y, t, ph=0.0, s=1.0, op=1.0):
    """little rising Z icons (snoring), drawn as shapes."""
    o = []
    for k in range(3):
        p = ((t * 0.55 + ph + k / 3) % 1)
        sc = (0.45 + 0.6 * p) * s
        a = op * (min(1, p * 4)) * (1 - p)
        if a <= 0.01:
            continue
        xx = x + 50 * p + 12 * math.sin(p * 8 + k)
        yy = y - 130 * p
        o.append(f'<g transform="translate({xx:.1f} {yy:.1f}) scale({sc:.2f})" opacity="{a:.2f}">'
                 f'<path d="M-16 -18 H16 L-16 18 H16" fill="none" stroke="{OL}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"/>'
                 f'<path d="M-16 -18 H16 L-16 18 H16" fill="none" stroke="#bfe0ff" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/></g>')
    return "".join(o)


def bubble(x, y, r, op):
    if r <= 0 or op <= 0:
        return ""
    return (f'<g opacity="{op:.2f}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#d8ecff" fill-opacity="0.55" stroke="#7aa8d8" stroke-width="4"/>'
            f'<ellipse cx="{x - r*0.35:.1f}" cy="{y - r*0.4:.1f}" rx="{r*0.22:.1f}" ry="{r*0.12:.1f}" fill="#fff" opacity="0.9" transform="rotate(-35 {x - r*0.35:.1f} {y - r*0.4:.1f})"/></g>')


def plaster(x, y, p):
    """ceiling plaster crumbs falling."""
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(7):
        xx = x - 70 + k * 23 + 6 * math.sin(k * 2.3)
        yy = y + 20 + 260 * p * p * (0.7 + 0.3 * (k % 3)) + 30 * p
        o.append(f'<rect x="{xx:.1f}" y="{yy:.1f}" width="{10 - k%3*2}" height="{8 - k%2*2}" fill="#d9c7a8" stroke="#8a6a48" stroke-width="2" opacity="{1-p:.2f}" transform="rotate({k*40 + p*300:.0f} {xx:.1f} {yy:.1f})"/>')
    return "".join(o)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = "#9466e0"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed = f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    if kind == "cozy":
        o.append(cover + closed +
                 f'<path d="M-70 -22 Q -44 -14 -18 -10 M70 -22 Q 44 -14 18 -10" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-26 62 q26 18 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "smugcozy":
        o.append(cover + f'<path d="M-58 18 h38 M18 18 h38" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -26 Q -44 -18 -16 -8 M72 -26 Q 44 -18 16 -8" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 62 q34 22 64 -10" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(cover + f'<path d="M-58 24 q18 -22 38 0 M20 24 q18 -22 38 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -30 Q -44 -20 -16 -12 M72 -30 Q 44 -20 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-40 52 Q 0 52 40 52 Q 34 104 0 104 Q -34 104 -40 52Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-22 88 q22 -14 44 0 q-6 14 -22 14 q-16 0 -22 -14z" fill="#ff7a8a"/>')
    elif kind == "dizzy":
        o.append(cover)
        for cx in (-38, 38):
            sp = t * 400
            o.append(f'<g transform="translate({cx} 16) rotate({sp:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a7 7 0 1 1 -14 0 a11 11 0 1 1 22 0 a15 15 0 1 1 -30 0" fill="none" stroke="{ink}" stroke-width="5" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-30 74 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-76 -40 L -20 -10 M76 -40 L 20 -10" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "grin":
        o.append(cover + closed +
                 f'<path d="M-70 -30 Q -44 -24 -18 -16 M70 -30 Q 44 -24 18 -16" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-36 54 Q 0 60 36 54 Q 30 92 0 92 Q -30 92 -36 54Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-28 58 h56 v8 h-56z" fill="#fff"/>'
                 '<ellipse cx="-62" cy="46" rx="18" ry="9" fill="#ff7fa0" opacity="0.6"/><ellipse cx="62" cy="46" rx="18" ry="9" fill="#ff7fa0" opacity="0.6"/>')
    elif kind == "squashed":
        o.append(cover + f'<path d="M-58 14 l30 6 M58 14 l-30 6" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -30 Q -44 -20 -16 -8 M72 -30 Q 44 -20 16 -8" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-24 72 q12 -8 24 0 t24 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "snore":
        oy = 8 + 6 * abs(math.sin(t * 2.0))
        o.append(cover + closed +
                 f'<path d="M-70 -22 Q -44 -14 -18 -10 M70 -22 Q 44 -14 18 -10" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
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
    elif kind == "hmph":
        o.append(cheeks + closed + det_b + f'<path d="M-8 15 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<ellipse cx="-30" cy="6" rx="9" ry="5" fill="#ff5a7a" opacity="0.6"/><ellipse cx="30" cy="6" rx="9" ry="5" fill="#ff5a7a" opacity="0.6"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "strain":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<rect x="-12" y="8" width="24" height="10" rx="3" fill="#fff" stroke="{d}" stroke-width="2.5"/><path d="M-12 13 h24 M0 8 v10" stroke="{d}" stroke-width="1.8"/>')
    elif kind == "cozy":
        o.append(cheeks + closed + f'<path d="M-9 10 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "whistle":
        o.append(cheeks + closed + f'<circle cx="6" cy="14" r="4.5" fill="none" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "snore":
        oy = 4 + 3 * abs(math.sin(t * 2.0))
        o.append(cheeks + closed + f'<ellipse cx="0" cy="14" rx="5" ry="{oy:.1f}" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "squashed":
        o.append(cheeks + f'<path d="M-22 -6 l12 3 M22 -6 l-12 3" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-9 14 q4 -4 8 0 t8 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- deck / mattress state
def deck_pose(t):
    """top deck: (pivot_x, pivot_y, angle). Pivot = local right end (DHW, 15)."""
    px, py, a = 745.0, 1270.0, 0.0
    # bumps from below / landing jolts
    for t0, amp in ((T_B1, 8), (T_B2, 8), (T_HIT, 22), (T_GLAND, -6), (T_NUP3, -5), (T_GLEAP1, -7)):
        k = t - t0
        if 0 <= k < 0.3:
            py -= amp * math.sin(math.pi * k / 0.3) * (1 - k / 0.3)
    # pillow-fight wobble
    if G_HITS[0] - 0.4 <= t < T_TILT0:
        k = seg(t, G_HITS[0] - 0.4, T_MISS)
        a += (1.0 + 2.5 * k) * math.sin(t * 26)
    if t >= T_TILT0:
        p = ein(seg(t, T_TILT0, T_TILT1))
        a = -28 * p
        if t >= T_TILT1:
            q = seg(t, T_TILT1, T_CRASH)
            e = ein(q)
            a = lerp(-28, 0, eout(q))
            px = lerp(745, 310, e)
            py = lerp(1270, FY - 15, e) - 60 * math.sin(math.pi * q) * (1 - q)
        if t >= T_CRASH:
            k = t - T_CRASH
            a = 3 * math.sin(k * 30) * math.exp(-k * 9)
            px, py = 310.0, FY - 15 - 8 * math.sin(k * 25) * math.exp(-k * 10)
    return px, py, a


def deck_world(t, lx, ly):
    px, py, a = deck_pose(t)
    x0, y0 = px - DHW, py - 15     # local origin (deck centre, rail top)
    wx, wy = x0 + lx, y0 + ly
    return rot_pt(wx, wy, px, py, a)


def mattress_mode(t):
    """('deck', local_dx) or ('world', x, ytop, rot)."""
    if t < T_YANK:
        return ("deck", 0.0)
    if t < T_YANK1:
        return ("deck", -470 * eio(seg(t, T_YANK, T_YANK1)))
    if t < T_MLAND:
        p = ein(seg(t, T_YANK1, T_MLAND))
        sx, sy = deck_world(t, -470, -MATT)
        return ("world", lerp(sx, 60, p), lerp(sy, FY - MATT, p), -8 * p)
    if t < T_FLING0:
        return ("world", 60.0, FY - MATT, 0.0)
    if t < T_FLING1:
        p = seg(t, T_FLING0, T_FLING1)
        x, y = arc(eio(p), (60, FY - MATT), (DCX, TOP_RAIL - MATT), 230)
        return ("world", x, y, -25 * math.sin(math.pi * p))
    return ("deck", 0.0)


def mattress_shape(cx, ytop, w=430.0, th=MATT, sag=0.0):
    x0 = cx - w / 2
    return (f'<rect x="{x0:.1f}" y="{ytop:.1f}" width="{w:.1f}" height="{th:.1f}" rx="16" fill="url(#tick)" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x0+6:.1f}" y="{ytop+th-14:.1f}" width="{w-12:.1f}" height="10" rx="5" fill="#c9b99a" opacity="0.55"/>'
            f'<path d="M{x0+10:.1f} {ytop+8+sag:.1f} H{x0+w-10:.1f}" stroke="#ffffff" stroke-width="5" opacity="0.6" stroke-linecap="round"/>')


def pillow_svg(x, y, rot=0.0, s=1.0, squish=0.0):
    sx = 1 + 0.25 * squish
    sy = 1 - 0.3 * squish
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">'
            '<path d="M-58 -20 Q -66 -30 -52 -30 Q 0 -40 52 -30 Q 66 -30 58 -20 Q 66 0 58 20 Q 66 30 52 30 Q 0 40 -52 30 Q -66 30 -58 20 Q -66 0 -58 -20Z" '
            f'fill="#ffffff" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M-48 18 Q 0 28 48 18" fill="none" stroke="#d6dbe8" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M-40 -18 q16 -6 30 -4" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.8"/>'
            '<path d="M-52 -26 l-8 -6 M52 -26 l8 -6 M-52 26 l-8 6 M52 26 l8 6" stroke="{OL}" stroke-width="4" stroke-linecap="round"/></g>').replace("{OL}", OL)


def quilt(x0, x1, ytop, ybot, rr, pat):
    w = x1 - x0
    h = ybot - ytop
    rr = min(rr, w / 2, h)
    return (f'<path d="M{x0:.1f} {ybot:.1f} V{ytop+rr:.1f} Q {x0:.1f} {ytop:.1f} {x0+rr:.1f} {ytop:.1f} H{x1-rr:.1f} Q {x1:.1f} {ytop:.1f} {x1:.1f} {ytop+rr:.1f} V{ybot:.1f}Z" '
            f'fill="url(#{pat})" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x0+8:.1f} {ytop+14:.1f} H{x1-8:.1f}" stroke="#ffffff" stroke-width="10" opacity="0.55" stroke-linecap="round"/>'
            f'<rect x="{x0+4:.1f}" y="{ybot-14:.1f}" width="{w-8:.1f}" height="10" fill="#000" opacity="0.12"/>')


def quilt_drape(cx, cy, r, mtop, amt, pat, flat=(None, None)):
    """amt 0 = flat on mattress (flat x-range), 1 = pulled up over the character's lower half."""
    fx0, fx1 = flat
    if fx0 is None:
        fx0, fx1 = cx - 60, cx + 200
    x0 = lerp(fx0, cx - r * 1.08, amt)
    x1 = lerp(fx1, cx + r * 1.08, amt)
    ytop = lerp(mtop - 14, cy + r * 0.28, amt)
    return quilt(x0, x1, ytop, mtop + 6, lerp(8, 50, amt), pat)


# ---------------------------------------------------------------- character states
def G0():
    return dict(x=980.0, y=FY - GR, ex="angry", face=None, sx=1.0, sy=1.0, rot=0.0, look=(-0.6, -0.4),
                hl=None, hr=None, layer="front", quilt=0.0, sit=None, pillow=None)


def N0():
    return dict(x=1010.0, y=FY - NR, ex="none", face="frown", sx=1.0, sy=1.0, rot=0.0, look=(-0.8, -0.3),
                hl=None, hr=None, layer="front", quilt=0.0, sit=None, pillow=None)


def swing_hand(cx, cy, p, side=1, r=150):
    """overhead pillow swing to the right: p 0 = cocked behind, 1 = follow-through in front."""
    a = math.radians(lerp(-160, 10, p))
    return cx + r * math.cos(a), cy - 40 + r * 0.9 * math.sin(a)


def grumpo_state(t):
    g = G0()
    segs = [(0.0, T_GLAND, G_TOP, 170, "lin"),
            (T_HIT, T_CEIL, (470.0, CEIL + GR * 0.86), 0, "out"),
            (T_CEIL, T_GFLOOR, G_FLOOR, -40, "in"),
            (T_JUMP, T_HANG, (232.0, 1340.0), 0, "out"),
            (T_YANK, T_GSIT, G_FMAT, 40, "in"),
            (T_GOFF, T_GOFF + 0.2, (262.0, FY - GR), 50, "eio"),
            (T_GLEAP0, T_GLEAP1, G_TOP, 220, "lin")]
    g["x"], g["y"] = track(t, (955.0, 1335.0), segs)
    on_top = (T_GLAND - 0.05 <= t < T_HIT) or (T_GLEAP1 - 0.05 <= t < T_TILT0)
    # small hops while on top (bonks from below)
    if on_top:
        for t0, amp in ((T_B1, 26), (T_B2, 26)):
            k = t - t0
            if 0 <= k < 0.3:
                g["y"] -= amp * math.sin(math.pi * k / 0.3)
        if t >= T_GLEAP1:
            for t0 in N_HITS + (T_WHUMP,):
                k = t - t0
                if 0 <= k < 0.25:
                    g["rot"] = -14 * math.sin(math.pi * k / 0.25)
                    g["x"] -= 12 * math.sin(math.pi * k / 0.25)
            if t >= T_GSIT2:
                g["y"] -= 8
    # riding the collapsing deck
    if t >= T_TILT0:
        lx = lerp(55, 0, eio(seg(t, T_TILT0, T_CRASH)))
        g["x"], g["y"] = deck_world(t, lx, -MATT - 106)
        g["rot"] = deck_pose(t)[2]
    # squash
    for t0, a in ((T_GLAND, 0.26), (T_GFLOOR, 0.3), (T_GSIT, 0.25), (T_GLEAP1, 0.24), (T_CRASH, 0.3), (T_FLOP, 0.12)):
        q = squash(t, t0, 0.3, a)
        if q != (1.0, 1.0):
            g["sx"], g["sy"] = q
    if t < T_GLAND:
        g["rot"] = lerp(-35, 0, seg(t, 0.1, T_GLAND))
        g["sx"], g["sy"] = 1.08, 0.94
    if T_CEIL <= t < T_GFLOOR:
        g["rot"] = -360 * eio(seg(t, T_CEIL, T_GFLOOR))
    # ---- expressions / hands
    gx, gy = g["x"], g["y"]
    if t < T_GLAND:
        g["ex"], g["look"] = "angry", (-0.8, -0.2)
    elif t < T_GTUCK:
        g["ex"], g["face"], g["look"] = "smug", None, (0.7, 0.6)
        if t < T_POINT0:
            g["ex"] = "smug"
        if T_POINT0 <= t < T_POINT1:
            p = seg(t, T_POINT0, T_POINT0 + 0.15)
            g["hl"] = (gx - lerp(100, 150, p), gy + lerp(40, 125, p) + 8 * math.sin(t * 18))
        if t >= 0.75:
            k = seg(t, 0.75, 1.0) * (1 - seg(t, 1.7, 2.0))
            g["sx"], g["sy"] = 1 + 0.1 * k, 1 - 0.06 * k
    elif t < T_HIT:
        g["face"] = "cozy"
        if T_B1 <= t < T_FAKE1 + 0.05:
            g["face"], g["ex"], g["look"] = None, "suspicious", (0.2, 1.0)
        if t >= T_COIL:
            g["face"] = "smugcozy"
    elif t < T_CEIL:
        g["ex"], g["look"] = "shock", (0, -1)
    elif t < 5.75:
        g["face"] = "dizzy"
    elif t < T_SPOT:
        g["ex"], g["look"] = "angry", (0.8, -0.8)
        k = t - 5.75
        if k < 0.25:
            g["rot"] = 12 * math.sin(k * 50)
    elif t < T_JUMP:
        g["ex"], g["look"] = "smug", (0.8, -0.8)
    elif t < T_YANK:
        g["ex"], g["look"] = "angry", (0.6, -1)
        cx, cy = deck_world(t, -DHW - 10, -MATT + 18)
        hx, hy = (gx + 90, gy - 80)
        p = seg(t, T_JUMP, T_HANG - 0.05)
        g["hr"] = (lerp(hx, cx, p), lerp(hy, cy, p))
        g["hl"] = (lerp(gx - 80, cx - 22, p), lerp(gy - 40, cy + 6, p))
    elif t < T_GSIT:
        g["face"] = "strain"
        if t < T_YANK1 + 0.04:
            mm = mattress_mode(t)
            cx, cy = deck_world(t, mm[1] - DHW + 12, -MATT + 18)
            g["hr"] = (cx, cy)
            g["hl"] = (cx - 22, cy + 6)
    elif t < 7.75:
        g["ex"], g["look"] = "shock", (0.8, -1)
    elif t < T_GOFF:
        g["face"] = "laugh"
        k = t - 7.75
        g["sy"] = 1 - 0.05 * abs(math.sin(k * 16))
        g["y"] += 4 * abs(math.sin(k * 16))
    elif t < T_GLEAP0:
        g["ex"], g["look"] = "smug", (-0.5, 0.4)
        if T_GRABM <= t < T_FLING0 + 0.1:
            mm = mattress_mode(t)
            if mm[0] == "world":
                g["hl"] = (mm[1] + 200, mm[2] + 20)
            else:
                g["hl"] = (gx - 120, gy - 60)
    elif t < T_WHUMP:
        g["face"] = "smugcozy"
    elif t < T_GSIT2:
        g["face"] = "squashed"
        k = t - T_WHUMP
        if k < 0.25:
            g["sx"], g["sy"] = 1 + 0.2 * math.sin(math.pi * k / 0.25), 1 - 0.18 * math.sin(math.pi * k / 0.25)
    elif t < T_TILT0:
        g["ex"], g["look"] = "angry", (1, -0.2)
        # pillow in left hand
        if t < T_GPIL1:
            px, py = deck_world(t, -165, -MATT - 20)
            p = seg(t, T_GPIL0, T_GPIL1)
            g["hl"] = (lerp(gx - 110, px + 30, p), lerp(gy, py, p))
        else:
            hp = None
            for th in G_HITS:
                if th - 0.18 <= t < th + 0.12:
                    p = seg(t, th - 0.18, th)
                    hp = swing_hand(gx, gy, eio(p), 1, 125)
            if hp is None:
                hp = swing_hand(gx, gy, 0.05, 1, 125)
            if T_WIND <= t:
                if t < T_MISS - 0.08:
                    g["face"] = "strain"
                    p = eout(seg(t, T_WIND, T_WIND + 0.25))
                    hp = (lerp(hp[0], gx - 50, p), lerp(hp[1], gy - 175, p) + 4 * math.sin(t * 50))
                else:
                    p = eio(seg(t, T_MISS - 0.08, T_MISS))
                    hp = (lerp(gx - 50, 715, p), lerp(gy - 175, 1188, p))
                    g["ex"] = "shock"
            g["hl"] = hp
            g["pillow"] = hp if t < T_MISS else None
            if t >= T_MISS:
                g["hl"] = (715, 1188)
        for th in G_HITS:
            if th - 0.05 <= t < th + 0.15:
                g["rot"] = 8 * math.sin(math.pi * seg(t, th - 0.05, th + 0.15))
    elif t < T_CRASH + 0.05:
        g["ex"], g["look"] = "shock", (-1, 0.4)
    elif t < 14.95:
        g["face"] = "dizzy"
    elif t < T_LOOK:
        g["ex"], g["look"] = "grumpy", (0, 0)
        k = t - 14.95
        g["rot"] = 10 * math.sin(k * 40) * (1 - seg(t, 14.95, T_LOOK))
    elif t < T_SMILE:
        g["ex"], g["look"] = "suspicious" if t < T_REAL else "shock", (1, 0)
    elif t < T_FLOP:
        g["face"] = "grin"
        if t >= T_FIVE0:
            p = eout(seg(t, T_FIVE0, T_FIVE))
            g["hr"] = (lerp(gx + 120, 330, p), lerp(gy + 30, 1452, p))
            g["rot"] = 6 * p
    else:
        g["face"] = "cozy"
        if T_CORD0 <= t < T_OFF + 0.2:
            cyp = CORD_END + (36 if t >= T_PULL else 0) * (1 - seg(t, T_PULL + 0.05, T_OFF + 0.2))
            p = eout(seg(t, T_CORD0, T_PULL))
            g["hr"] = (lerp(gx + 110, LAMP[0], p), lerp(gy + 30, cyp, p))
            g["face"] = "cozy"
        if t >= T_SNORE:
            g["face"] = "snore"
            g["sy"] = 1 + 0.035 * math.sin((t - T_SNORE) * 2 * math.pi / 1.6)
            g["sx"] = 1 - 0.02 * math.sin((t - T_SNORE) * 2 * math.pi / 1.6)
    # quilt
    if T_GTUCK <= t < T_HIT:
        g["quilt"] = eout(seg(t, T_GTUCK, T_GTUCK + 0.2))
        if T_B1 <= t < T_FAKE1:
            g["quilt"] = 0.85
    elif T_GTUCK2 <= t < T_WHUMP + 0.2:
        g["quilt"] = eout(seg(t, T_GTUCK2, T_GTUCK2 + 0.2)) * (1 - seg(t, T_WHUMP, T_WHUMP + 0.2))
    elif t >= T_TUCK3:
        g["quilt"] = eout(seg(t, T_TUCK3, T_TUCK3 + 0.25))
    g["on_top"] = on_top
    return g


def nibbo_state(t):
    n = N0()
    segs = [(T_NLAD0, T_NLAD1, N_LMID, 70, "out"),
            (T_NDOWN0, T_NDOWN1, N_BOT, 80, "lin"),
            (T_NUP0, T_NUP1, N_LMID, 90, "out"),
            (T_NUP2, T_NUP3, N_TOP, 90, "lin")]
    n["x"], n["y"] = track(t, (880.0, FY - NR), segs)
    # bonks from the bottom bunk
    for t0 in (T_B1, T_B2):
        if t0 - 0.1 <= t < t0 + 0.15:
            if t < t0:
                n["y"] = lerp(N_BOT[1], N_BOT[1] - 41, eout(seg(t, t0 - 0.1, t0)))
            else:
                n["y"] = lerp(N_BOT[1] - 41, N_BOT[1], ein(seg(t, t0, t0 + 0.15)))
            n["sy"], n["sx"] = 1.06, 0.95
    if T_COIL <= t < T_NUP0:
        if t < T_LAUNCH:
            p = eout(seg(t, T_COIL, T_LAUNCH))
            n["sy"], n["sx"] = 1 - 0.38 * p, 1 + 0.22 * p
            n["y"] = N_BOT[1] + NR * 0.38 * p + 14 * p + 2 * math.sin(t * 70) * p
        elif t < T_HIT:
            p = seg(t, T_LAUNCH, T_HIT)
            n["y"] = lerp(N_BOT[1] + 56, N_BOT[1] - 41, eout(p))
            n["sy"], n["sx"] = 1.2, 0.86
        else:
            p = seg(t, T_HIT, T_NUP0)
            n["y"] = N_BOT[1] - 41 * abs(math.cos(p * math.pi * 1.5)) * (1 - p)
    # top bunk -> floating -> slats -> ladder -> floor
    if t >= T_YANK and t < T_NDROP:
        n["x"], n["y"] = N_TOP
        n["y"] += -6 * math.sin((t - T_YANK) * 6)
    if T_NDROP <= t < T_FLIPOFF:
        pts = [(T_NDROP, (N_TOP[0], N_TOP[1]))] + [(tt, (x, TOP_RAIL - 14 - 98)) for tt, x in SLAT_HITS]
        for (ta, pa), (tb, pb) in zip(pts, pts[1:]):
            if ta <= t < tb:
                p = seg(t, ta, tb)
                if ta == T_NDROP:
                    n["x"], n["y"] = lerp(pa[0], pb[0], p), lerp(pa[1], pb[1], ein(p))
                else:
                    n["x"], n["y"] = arc(p, pa, pb, 70)
        if t >= SLAT_HITS[-1][0]:
            n["x"], n["y"] = SLAT_HITS[-1][1], TOP_RAIL - 112
    if T_FLIPOFF <= t < T_LADDER:
        n["x"], n["y"] = arc(seg(t, T_FLIPOFF, T_LADDER), (700.0, TOP_RAIL - 112), N_LHI, 140)
        n["rot"] = 360 * seg(t, T_FLIPOFF, T_LADDER)
    if T_LADDER <= t < T_NFLOOR:
        p = seg(t, T_LADDER, T_NFLOOR)
        steps = 3
        q = p * steps
        k = min(steps - 1, int(q))
        f = q - k
        ys = [N_LHI[1], N_LMID[1], 1510 - 106, N_FLOOR[1]]
        n["x"] = LAD_X
        n["y"] = lerp(ys[k], ys[k + 1], ein(f))
    if T_NFLOOR <= t < T_NCL0:
        n["x"], n["y"] = N_FLOOR
        if T_NPIL0 <= t:
            n["x"] = lerp(N_FLOOR[0], 790, seg(t, T_NPIL0, T_NPIL1))
    if T_NCL0 <= t < T_TILT0 + 0.75:
        n["x"], n["y"] = track(t, (790.0, FY - NR), [(T_NCL0, T_NCL1, N_LMID, 70, "out"), (T_NCL2, T_NCL3, N_LHI, 70, "out")])
        for t0 in G_HITS:
            k = t - t0
            if 0 <= k < 0.3:
                n["rot"] = 18 * math.sin(math.pi * k / 0.3)
                n["x"] += 14 * math.sin(math.pi * k / 0.3)
        if T_DUCK <= t < T_MISS + 0.2:
            p = eout(seg(t, T_DUCK, T_DUCK + 0.1)) * (1 - seg(t, T_MISS + 0.05, T_MISS + 0.2))
            n["sy"], n["sx"] = 1 - 0.3 * p, 1 + 0.12 * p
            n["y"] += 40 * p
    if t >= T_CRASH:
        n["x"], n["y"] = track(t, N_LHI, [(T_CRASH, T_NOFF1, N_BOT, 90, "lin")])
        if t < T_NOFF1:
            n["rot"] = -360 * seg(t, T_CRASH, T_NOFF1)
    if T_TILT0 + 0.0 <= t < T_CRASH:
        # clinging to the shaking ladder
        n["x"], n["y"] = N_LHI
        n["x"] += 4 * math.sin(t * 60)
    # squash
    for t0, a in ((T_NLAD1, 0.15), (T_NDOWN1, 0.22), (T_NUP3, 0.2), (SLAT_HITS[0][0], 0.25), (SLAT_HITS[1][0], 0.2),
                  (SLAT_HITS[2][0], 0.2), (T_NFLOOR, 0.3), (T_NCL3, 0.12), (T_NOFF1, 0.28), (T_FLOP, 0.12)):
        q = squash(t, t0, 0.28, a)
        if q != (1.0, 1.0):
            n["sx"], n["sy"] = q
    # ---- expressions / hands
    nx, ny = n["x"], n["y"]
    if t < T_NLAD1:
        n["face"], n["look"] = "frown", (-1, -0.4)
    elif t < T_NDOWN0:
        n["face"], n["look"] = ("gasp", (-0.6, -1)) if t < 1.05 else ("frown", (-0.6, -1))
        if t >= 1.25:
            n["face"] = "hmph"
    elif t < 2.3:
        n["face"], n["look"] = "frown", (0, 0)
        if t >= T_NDOWN1:
            n["hl"] = (nx + 34, ny + 52)
            n["hr"] = (nx - 34, ny + 56)
    elif t < T_FAKE0:
        n["face"], n["look"] = "sly", (0, -1)
        if T_B1 - 0.12 <= t:
            n["face"] = "strain" if any(abs(t - b) < 0.08 for b in (T_B1, T_B2)) else "sly"
    elif t < T_FAKE1:
        n["face"] = "whistle"
    elif t < T_COIL:
        n["face"], n["look"] = "sly", (0, -1)
    elif t < T_LAUNCH:
        n["face"] = "strain"
    elif t < T_NUP0:
        n["ex"], n["face"] = "joy", None
    elif t < T_NTUCK:
        n["ex"], n["face"] = "happy", None
    elif t < T_YANK:
        n["face"] = "cozy"
    elif t < T_NWAKE:
        n["face"] = "cozy"
    elif t < T_NLOOK:
        n["ex"], n["face"], n["look"] = "wow", None, (0, 0)
    elif t < T_NCAM:
        n["face"], n["look"] = "gasp", (0, 1)
    elif t < T_NDROP:
        n["ex"], n["face"] = "uhoh", None
    elif t < T_LADDER:
        n["face"], n["look"] = "gasp", (0, 1)
    elif t < T_NFLOOR:
        n["ex"], n["face"] = "uhoh", None
    elif t < 9.6:
        n["ex"], n["face"] = "dizzy", None
    elif t < T_NANGRY:
        n["face"], n["look"] = "gasp", (-0.6, -1)
    elif t < T_NCL0:
        n["face"], n["look"] = "frown", (-0.6, -1)
        if t >= T_NPIL0:
            n["face"] = "sly"
            p = seg(t, T_NPIL0, T_NPIL1)
            n["hl"] = (lerp(nx - 100, BOT_PILLOW[0] + 30, p), lerp(ny, BOT_PILLOW[1], p))
            if t >= T_NPIL1:
                q = eout(seg(t, T_NPIL1, T_NCL0))
                n["hl"] = (lerp(BOT_PILLOW[0] + 30, nx - 10, q), lerp(BOT_PILLOW[1], ny - 150, q))
                n["pillow"] = n["hl"]
    elif t < T_TILT0:
        n["face"], n["look"] = "sly", (-1, 0)
        hp = (nx + 50, ny - 140)
        for th in (T_WHUMP,) + N_HITS:
            if th - 0.16 <= t < th + 0.12:
                p = eio(seg(t, th - 0.16, th))
                a = math.radians(lerp(-40, -190, p))
                hp = (nx + 120 * math.cos(a), ny - 40 + 110 * math.sin(a))
                n["face"] = "strain"
        for th in G_HITS:
            if th <= t < th + 0.25:
                n["face"] = "squashed"
        if t >= 12.85:
            n["ex"], n["face"] = "wow", None
        if T_DUCK <= t < T_MISS + 0.15:
            n["ex"], n["face"] = "uhoh", None
            hp = (nx - 30, ny - 110)
        n["hl"] = hp
        n["pillow"] = hp
    elif t < T_CRASH:
        n["face"], n["look"] = "gasp", (-1, 0.4)
        n["hl"] = (nx - 40, ny - 110)
        n["pillow"] = n["hl"]
        n["hr"] = (LAD_X + 34, ny + 20)
    elif t < T_NOFF1:
        n["face"] = "gasp"
    elif t < 15.1:
        n["ex"], n["face"] = "dizzy", None
    elif t < T_LOOK:
        n["face"], n["look"] = "frown", (0, 0)
    elif t < T_SMILE:
        n["face"], n["look"] = ("frown" if t < T_REAL else "gasp"), (-1, 0)
    elif t < T_FLOP:
        n["ex"], n["face"] = "joy", None
        if t >= T_FIVE0:
            p = eout(seg(t, T_FIVE0, T_FIVE))
            n["hl"] = (lerp(nx - 100, 338, p), lerp(ny + 30, 1452, p))
            n["rot"] = -6 * p
    else:
        n["face"] = "cozy"
        if t >= T_SNORE:
            n["face"] = "snore"
            n["sy"] = 1 + 0.035 * math.sin((t - T_SNORE) * 2 * math.pi / 1.6)
            n["sx"] = 1 - 0.02 * math.sin((t - T_SNORE) * 2 * math.pi / 1.6)
    # where to draw
    on_bot = (T_NDOWN1 - 0.05 <= t < T_NUP0 + 0.05) or (t >= T_NOFF1 - 0.05)
    on_top = (T_NUP3 - 0.05 <= t < T_YANK)
    n["layer"] = "bot" if on_bot else ("top" if on_top else "front")
    # quilt
    if T_NTUCK <= t < T_YANK:
        n["quilt"] = eout(seg(t, T_NTUCK, T_NTUCK + 0.2))
    elif t >= T_TUCK3:
        n["quilt"] = eout(seg(t, T_TUCK3, T_TUCK3 + 0.25))
    return n


# ---------------------------------------------------------------- world
def log_wall(x0, x1):
    o = [f'<rect x="{x0}" y="{CEIL}" width="{x1-x0}" height="{FY-CEIL}" fill="#a86a38"/>']
    y = CEIL
    k = 0
    while y < FY:
        h = 56
        col = "#bf8048" if k % 2 == 0 else "#b07440"
        o.append(f'<rect x="{x0}" y="{y:.0f}" width="{x1-x0}" height="{h}" rx="26" fill="{col}" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<rect x="{x0}" y="{y+6:.0f}" width="{x1-x0}" height="10" fill="#d89a5e" opacity="0.55"/>')
        o.append(f'<rect x="{x0}" y="{y+h-16:.0f}" width="{x1-x0}" height="12" fill="#8a5428" opacity="0.45"/>')
        # wood grain + knots
        rnd = random.Random(k * 7 + 3)
        for j in range(int((x1 - x0) / 260) + 1):
            gx = x0 + j * 260 + rnd.uniform(0, 160)
            o.append(f'<path d="M{gx:.0f} {y+24:.0f} q40 -8 90 0" fill="none" stroke="#8a5428" stroke-width="3" opacity="0.6"/>')
            if rnd.random() < 0.35:
                o.append(f'<ellipse cx="{gx+140:.0f}" cy="{y+30:.0f}" rx="9" ry="6" fill="#8a5428" opacity="0.7"/>')
        y += h - 4
        k += 1
    return "".join(o)


def window_svg(t, night):
    x0, y0, x1, y1 = WIN
    w, h = x1 - x0, y1 - y0
    o = [f'<rect x="{x0-22}" y="{y0-22}" width="{w+44}" height="{h+44}" rx="10" fill="#7a4a24" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#nightsky)" stroke="{OL}" stroke-width="5"/>']
    # stars
    for k, (sx, sy) in enumerate([(-40, 1030), (20, 1060), (80, 1025), (130, 1080), (-20, 1110), (110, 1140)]):
        tw = 0.6 + 0.4 * math.sin(t * 3 + k * 1.7)
        o.append(f'<circle cx="{sx}" cy="{sy}" r="{3 + (k % 2)}" fill="#fff8d0" opacity="{tw:.2f}"/>')
    # moon
    o.append(f'<circle cx="95" cy="1062" r="70" fill="url(#moonglow)"/><circle cx="95" cy="1062" r="30" fill="#fff6c8" stroke="#e8d89a" stroke-width="3"/>'
             '<circle cx="86" cy="1056" r="6" fill="#efe0a8"/><circle cx="104" cy="1074" r="4" fill="#efe0a8"/>')
    # snowy hills + pines
    o.append(f'<path d="M{x0} {y1-60} Q {x0+70} {y1-100} {x0+140} {y1-70} T {x1} {y1-80} V{y1} H{x0}Z" fill="#c9d6f0"/>')
    for px, ps in ((-30, 1.0), (50, 0.8), (120, 1.1)):
        by = y1 - 40
        o.append(f'<path d="M{px} {by-110*ps:.0f} L{px+36*ps:.0f} {by:.0f} H{px-36*ps:.0f}Z" fill="#2a3a5e"/>'
                 f'<path d="M{px} {by-110*ps:.0f} L{px+16*ps:.0f} {by-60*ps:.0f} H{px-16*ps:.0f}Z" fill="#e8eefc"/>')
    o.append(f'<path d="M{x0} {y1-22} H{x1} V{y1} H{x0}Z" fill="#e8eefc"/>')
    # frame cross
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    o.append(f'<path d="M{mx} {y0} V{y1} M{x0} {my} H{x1}" stroke="#7a4a24" stroke-width="16"/>'
             f'<path d="M{mx} {y0} V{y1} M{x0} {my} H{x1}" stroke="{OL}" stroke-width="3" opacity="0.4"/>')
    o.append(f'<path d="M{x0+14} {y0+30} l40 -26 M{x0+14} {y0+60} l70 -48" stroke="#ffffff" stroke-width="6" opacity="0.25" stroke-linecap="round"/>')
    # sill + curtain
    o.append(f'<rect x="{x0-34}" y="{y1+14}" width="{w+68}" height="22" rx="6" fill="#8a5428" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{x1+10} {y0-30} Q {x1+70} {y0+80} {x1+30} {y1+10} L{x1+70} {y1+10} Q {x1+90} {y0+80} {x1+60} {y0-30}Z" fill="#e8b040" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{x1+40} {y0-20} Q {x1+80} {y0+80} {x1+52} {y1}" fill="none" stroke="#c88a20" stroke-width="5"/>')
    o.append(f'<rect x="{x0-60}" y="{y0-44}" width="{w+180}" height="14" rx="7" fill="#5a3418" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def lamp_svg(t, on):
    x, y = LAMP
    # sway after Grumpo tumbles past / after the crash
    sw = 0.0
    for t0, a in ((4.8, 9), (T_CRASH, 6), (T_HANG, 6)):
        k = t - t0
        if k >= 0:
            sw += a * math.sin(k * 7) * math.exp(-k * 2.2)
    o = [f'<path d="M{x} {CEIL} V{y-40}" stroke="{OL}" stroke-width="6"/>',
         f'<g transform="rotate({sw:.2f} {x} {CEIL})">']
    if on > 0:
        o.append(f'<circle cx="{x}" cy="{y+10}" r="420" fill="url(#lampglow)" opacity="{on:.2f}"/>')
    o.append(f'<path d="M{x-60} {y+6} Q {x-56} {y-44} {x} {y-48} Q {x+56} {y-44} {x+60} {y+6}Z" fill="#2f8a6a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{x-40} {y-20} q30 -18 60 -12" fill="none" stroke="#6fd0a8" stroke-width="6" stroke-linecap="round" opacity="0.7"/>'
             f'<ellipse cx="{x}" cy="{y+8}" rx="26" ry="16" fill="{mix_hex("#8a8aa0", "#fff4b0", on)}" stroke="{OL}" stroke-width="4"/>')
    # pull cord
    cy = CORD_END
    if T_PULL <= t < T_OFF + 0.25:
        cy += 36 * (1 - seg(t, T_PULL + 0.05, T_OFF + 0.25))
    o.append(f'<path d="M{x+30} {y+4} V{cy:.1f}" stroke="#6a4a2a" stroke-width="4"/>'
             f'<circle cx="{x+30}" cy="{cy+8:.1f}" r="9" fill="#e8b040" stroke="{OL}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def world_back(t, lamp_on):
    o = [f'<rect x="-900" y="-400" width="3000" height="3200" fill="#3a2414"/>']
    o.append(log_wall(-900, 2100))
    o.append(window_svg(t, 1 - lamp_on))
    # shelf + lantern + framed pine picture on the right
    o.append(f'<rect x="900" y="1170" width="220" height="18" rx="5" fill="#8a5428" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M920 1188 l14 28 M1100 1188 l-14 28" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<g transform="translate(960 1110)"><rect x="-26" y="-6" width="52" height="66" rx="8" fill="#d8402e" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-16" y="4" width="32" height="44" rx="5" fill="#ffe6a0"/><path d="M-20 -6 q20 -26 40 0" fill="none" stroke="{OL}" stroke-width="5"/></g>')
    o.append(f'<g transform="translate(1060 1130)"><rect x="-22" y="0" width="44" height="40" rx="4" fill="#4a7ac0" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-14 -16 h28 v16 h-28z" fill="#e8e0c8" stroke="{OL}" stroke-width="4"/></g>')
    o.append(f'<g transform="translate(980 1010)"><rect x="-70" y="-58" width="140" height="104" rx="6" fill="#7a4a24" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-56" y="-44" width="112" height="76" fill="#bfe3f2"/><path d="M-56 32 L-20 -20 L10 18 L30 -6 L56 32Z" fill="#4f9e6c" stroke="{OL}" stroke-width="3"/>'
             f'<circle cx="34" cy="-28" r="9" fill="#ffd23a"/></g>')
    # ceiling beam
    o.append(f'<rect x="-900" y="{CEIL-90}" width="3000" height="90" fill="#6a3e1e" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="-900" y="{CEIL-24}" width="3000" height="14" fill="#4e2c14" opacity="0.6"/>')
    for bx in range(-800, 2100, 320):
        o.append(f'<rect x="{bx}" y="{CEIL-90}" width="60" height="96" fill="#7a4824" stroke="{OL}" stroke-width="5"/>')
    # floor (planks) + cross-section foundation
    o.append(f'<rect x="-900" y="{FY}" width="3000" height="40" fill="#c4874c" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-900" y="{FY+4}" width="3000" height="8" fill="#e0a868" opacity="0.7"/>')
    for k, px in enumerate(range(-880, 2100, 170)):
        o.append(f'<path d="M{px + (k%2)*40} {FY+2} v36" stroke="{OL}" stroke-width="3" opacity="0.5"/>')
    o.append(f'<rect x="-900" y="{FY+40}" width="3000" height="800" fill="#4a3424"/>')
    for k, jx in enumerate(range(-860, 2100, 300)):
        o.append(f'<rect x="{jx}" y="{FY+40}" width="70" height="56" fill="#7a5030" stroke="{OL}" stroke-width="5"/>')
    rnd = random.Random(9)
    for k in range(40):
        sx = rnd.uniform(-850, 2050)
        sy = rnd.uniform(FY + 120, FY + 460)
        rx, ry = rnd.uniform(18, 46), rnd.uniform(12, 26)
        o.append(f'<ellipse cx="{sx:.0f}" cy="{sy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="#7d7a86" stroke="{OL}" stroke-width="4"/>'
                 f'<ellipse cx="{sx-rx*0.3:.0f}" cy="{sy-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#a6a3ae"/>')
    o.append(f'<rect x="-900" y="{FY+96}" width="3000" height="26" fill="#2e1e12" opacity="0.6"/>')
    # rug
    o.append(f'<ellipse cx="950" cy="{FY-2}" rx="150" ry="16" fill="#3a8fc0" stroke="{OL}" stroke-width="5"/>'
             f'<ellipse cx="950" cy="{FY-3}" rx="110" ry="10" fill="none" stroke="#ffd23a" stroke-width="5"/>')
    # backpack + boots
    o.append(f'<g transform="translate(1030 {FY-74})"><rect x="-52" y="-50" width="104" height="124" rx="34" fill="#e8743a" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="-36" y="10" width="72" height="44" rx="12" fill="#c85a26" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-36 -50 q36 -46 72 0" fill="none" stroke="{OL}" stroke-width="8"/><path d="M-30 -20 h60" stroke="#ffd08a" stroke-width="5" opacity="0.7"/></g>')
    for bx in (880, 930):
        o.append(f'<path d="M{bx-14} {FY-60} h28 v44 h22 q8 0 8 10 v6 h-58z" fill="#6a3e1e" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    return "".join(o)


def post_svg(x, top, bot):
    return (f'<rect x="{x-17}" y="{top:.0f}" width="34" height="{bot-top:.0f}" rx="6" fill="#b5763f" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-9}" y="{top+10:.0f}" width="8" height="{bot-top-20:.0f}" fill="#d89a5e" opacity="0.7"/>'
            f'<circle cx="{x}" cy="{top-6:.0f}" r="20" fill="#c98a50" stroke="{OL}" stroke-width="6"/><circle cx="{x-6}" cy="{top-12:.0f}" r="6" fill="#e8b47a"/>')


def rail_svg(x0, x1, y):
    return (f'<rect x="{x0:.1f}" y="{y:.1f}" width="{x1-x0:.1f}" height="30" rx="8" fill="#c4874c" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x0+8:.1f}" y="{y+6:.1f}" width="{x1-x0-16:.1f}" height="7" rx="3" fill="#e8b47a" opacity="0.8"/>'
            f'<rect x="{x0+6:.1f}" y="{y+19:.1f}" width="{x1-x0-12:.1f}" height="6" rx="3" fill="#8a5428" opacity="0.5"/>')


def slats_local(t):
    o = []
    for k in range(11):
        lx = -200 + k * 40
        dip = 0.0
        for th, x in SLAT_HITS:
            wx = lx + DCX
            if abs(wx - x) < 22:
                kk = t - th
                if 0 <= kk < 0.25:
                    dip = 9 * math.sin(math.pi * kk / 0.25)
        o.append(f'<rect x="{lx-9}" y="{-16+dip:.1f}" width="18" height="20" rx="3" fill="#d89a5e" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def top_deck_svg(t, g, n):
    px, py, a = deck_pose(t)
    x0, y0 = px - DHW, py - 15
    o = [f'<g transform="rotate({a:.2f} {px:.1f} {py:.1f}) translate({x0:.1f} {y0:.1f})">']
    mm = mattress_mode(t)
    if mm[0] != "deck" or mm[1] < -5:
        o.append(slats_local(t))
    if mm[0] == "deck":
        dx = mm[1]
        o.append(mattress_shape(dx - 12, -MATT, w=450))
        if t < T_GPIL0 + 0.15 or t >= 99:
            o.append(pillow_svg(dx - 160, -MATT - 20))
        # flat quilt when nobody is tucked under it
        if g["quilt"] <= 0.01 and not (n["layer"] == "top" and n["quilt"] > 0.01):
            o.append(quilt(dx - 20, dx + 205, -MATT - 14, 6, 8, "plaidR"))
    o.append(rail_svg(-DHW, DHW, 0))
    o.append('</g>')
    return "".join(o)


def mattress_world_svg(t):
    mm = mattress_mode(t)
    if mm[0] != "world":
        return ""
    _, x, y, r = mm
    return (f'<g transform="rotate({r:.1f} {x:.1f} {y + MATT/2:.1f})">' + mattress_shape(x - 12, y, w=450) +
            pillow_svg(x - 160, y - 20) + quilt(x - 20, x + 205, y - 14, y + 6, 8, "plaidR") + '</g>')


def bottom_deck_svg(t, n):
    o = []
    comp = 0.0
    if T_COIL <= t < T_HIT:
        comp = 16 * eout(seg(t, T_COIL, T_LAUNCH)) * (1 - seg(t, T_LAUNCH, T_LAUNCH + 0.06))
    for t0 in (T_NDOWN1, T_NOFF1):
        k = t - t0
        if 0 <= k < 0.3:
            comp = max(comp, 10 * math.sin(math.pi * k / 0.3))
    o.append(mattress_shape(DCX, BOT_RAIL - MATT + comp, th=MATT - comp, sag=0))
    if not (T_NPIL0 + 0.15 <= t < T_NOFF1):
        o.append(pillow_svg(BOT_PILLOW[0], BOT_PILLOW[1] + comp))
    if n["quilt"] <= 0.01 or n["layer"] != "bot":
        o.append(quilt(330, 560, BOT_RAIL - MATT - 14 + comp, BOT_RAIL + 6, 8, "plaidT"))
    o.append(rail_svg(DCX - DHW, DCX + DHW, BOT_RAIL))
    # legs below the bottom rail are the posts
    return "".join(o)


def ladder_svg(t):
    sh = 0.0
    if T_TILT0 <= t < T_CRASH + 0.5:
        sh = 3 * math.sin(t * 60) * (1 if t < T_CRASH else math.exp(-(t - T_CRASH) * 6))
    x0, x1 = LAD_X - 38 + sh, LAD_X + 38 + sh
    o = []
    for x in (x0, x1):
        o.append(f'<rect x="{x-9:.1f}" y="1180" width="18" height="{FY-1180+2}" rx="5" fill="#c4874c" stroke="{OL}" stroke-width="5"/>')
    for ry in RUNGS:
        bounce = 0.0
        for k, th in enumerate([T_LADDER + (T_NFLOOR - T_LADDER) * j / 3 for j in (1, 2, 3)]):
            kk = t - th
            if 0 <= kk < 0.2 and abs(ry - [1400, 1510, 1620][k]) < 1:
                bounce = 5 * math.sin(math.pi * kk / 0.2)
        o.append(f'<rect x="{x0:.1f}" y="{ry-8+bounce:.1f}" width="{x1-x0:.1f}" height="16" rx="5" fill="#d89a5e" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{x1+9:.1f} 1186 q14 -2 18 -18" fill="none" stroke="#c4874c" stroke-width="10" stroke-linecap="round"/>')
    return "".join(o)


# ---------------------------------------------------------------- feathers
BURSTS = [(T_WHUMP, 640.0, 1140.0, 6, 0.55), (G_HITS[0], 770.0, 1120.0, 5, 0.55), (N_HITS[0], 640.0, 1130.0, 6, 0.6),
          (G_HITS[1], 770.0, 1120.0, 7, 0.65), (N_HITS[1], 640.0, 1130.0, 7, 0.7), (G_HITS[2], 770.0, 1120.0, 8, 0.75),
          (N_HITS[2], 640.0, 1130.0, 8, 0.8), (T_MISS, 715.0, 1188.0, 30, 1.5), (T_CRASH, 120.0, 1600.0, 10, 0.9)]
FEATHERS = []
_r = random.Random(38)
for (t0, x0, y0, n, pw) in BURSTS:
    for k in range(n):
        FEATHERS.append(dict(t0=t0, x0=x0, y0=y0, vx=pw * _r.uniform(-900, 900), vy=pw * _r.uniform(-1100, -150),
                             ph=_r.uniform(0, 6.28), s=_r.uniform(0.75, 1.15), fall=_r.uniform(110, 170),
                             floor=FY - 6 - _r.uniform(0, 10)))


def feather_svg(x, y, rot, s, op):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            f'<path d="M0 -22 Q 14 -8 9 10 Q 4 22 0 24 Q -4 22 -9 10 Q -14 -8 0 -22Z" fill="#ffffff" stroke="#9aa6c0" stroke-width="3"/>'
            f'<path d="M0 -16 V30" stroke="#9aa6c0" stroke-width="2.5" stroke-linecap="round"/></g>')


def feathers_svg(t):
    o = []
    kd = 4.0
    for f in FEATHERS:
        tau = t - f["t0"]
        if tau < 0:
            continue
        e = (1 - math.exp(-kd * tau)) / kd
        x = f["x0"] + f["vx"] * e + 22 * math.sin(tau * 2.6 + f["ph"]) * min(1, tau * 2)
        y = f["y0"] + f["vy"] * e + f["fall"] * tau
        rot = 40 * math.sin(tau * 2.4 + f["ph"])
        if y >= f["floor"]:
            y = f["floor"]
            rot = 80 + 10 * math.sin(f["ph"])
        o.append(feather_svg(x, y, rot, f["s"], 1.0))
    return "".join(o)


# ---------------------------------------------------------------- drawing characters
def draw_grumpo(ctx, g, t):
    o = []
    gx, gy = g["x"], g["y"]
    if not g["on_top"] and t < T_TILT0 and abs(gy - (FY - GR)) < 200:
        o.append(shadow(gx, FY + 4, 140, max(0.3, 1 - (FY - GR - gy) / 500)))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, gx, gy, GS, ex, 0.0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(gx, gy, GS, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"]))
    return "".join(o)


def draw_g_arms(g, held=""):
    o = []
    gx, gy = g["x"], g["y"]
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        if hp[1] < gy - 60:
            o.append(arm(gx + side * GR * 0.72, gy - 46, hp[0], hp[1], INK, 12, -10))
        else:
            o.append(arm(gx + side * GR * 0.8, gy + 34, hp[0], hp[1], INK, 12, 16))
    o.append(held)
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is not None:
            o.append(hand(hp[0], hp[1], GFILL, 16))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    o = []
    nx, ny = n["x"], n["y"]
    if n["layer"] == "front" and abs(ny - (FY - NR)) < 220:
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
        if hp[1] < ny - 60:
            o.append(arm(nx + side * NR * 0.72, ny - 40, hp[0], hp[1], NS, 9, -8))
        else:
            o.append(arm(nx + side * NR * 0.78, ny + 30, hp[0], hp[1], NS, 9, 14))
    o.append(held)
    for side, hp in ((-1, n["hl"]), (1, n["hr"])):
        if hp is not None:
            o.append(hand(hp[0], hp[1], NB, 13))
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (670, 1180, 1.42)), (0.6, (600, 1170, 1.48)), (1.6, (570, 1170, 1.50)), (2.4, (560, 1175, 1.52)),
      (3.8, (560, 1185, 1.56)), (4.2, (550, 1170, 1.52)), (4.4, (460, 1150, 1.45)), (5.05, (370, 1240, 1.45)),
      (5.7, (380, 1235, 1.45)), (6.1, (450, 1220, 1.45)), (6.5, (400, 1230, 1.45)), (7.0, (470, 1170, 1.48)),
      (7.5, (560, 1150, 1.52)), (8.1, (640, 1170, 1.50)), (8.6, (680, 1280, 1.45)), (8.9, (520, 1260, 1.42)),
      (9.6, (570, 1190, 1.48)), (10.0, (690, 1250, 1.50)), (10.8, (690, 1170, 1.55)), (11.3, (690, 1150, 1.60)),
      (12.7, (690, 1150, 1.62)), (13.2, (650, 1170, 1.52)), (13.7, (450, 1260, 1.42)), (14.4, (330, 1300, 1.40)),
      (15.2, (318, 1310, 1.43)), (16.3, (314, 1320, 1.46)), (17.2, (312, 1310, 1.44)), (17.8, (312, 1310, 1.44)),
      (21.2, (318, 1300, 1.48))]
SHAKES = [(T_GLAND, 6, 0.2), (T_B1, 4, 0.15), (T_B2, 4, 0.15), (T_HIT, 10, 0.25), (T_CEIL, 14, 0.3), (T_GFLOOR, 12, 0.3),
          (T_YANK, 8, 0.2), (T_MLAND, 8, 0.2), (T_NFLOOR, 8, 0.2), (T_FLING1, 6, 0.2), (T_GLEAP1, 6, 0.2),
          (T_WHUMP, 6, 0.15), (T_MISS, 14, 0.3), (T_TILT0, 6, 0.3), (T_CRASH, 20, 0.45), (T_FIVE, 5, 0.15)]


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
    lamp_on = 1 - seg(t, T_OFF, T_OFF + 0.12)
    L = [world_back(t, lamp_on)]
    # posts (behind everything on the bed)
    top_post = 1180.0
    L.append(post_svg(PL, top_post, FY))
    L.append(post_svg(PR, top_post, FY))
    # pins popping out of the posts when the deck breaks
    if T_MISS <= t < T_MISS + 0.8:
        p = seg(t, T_MISS, T_MISS + 0.8)
        for k, (x0, dirx) in enumerate(((PR, 1), (PL, -1))):
            x, y = arc(p, (x0, 1270), (x0 + dirx * 260, FY - 8), 160)
            L.append(f'<rect x="{x-14:.1f}" y="{y-5:.1f}" width="28" height="10" rx="4" fill="#cfd6de" stroke="{OL}" stroke-width="4" transform="rotate({p*900*dirx:.0f} {x:.1f} {y:.1f})"/>')
    elif t >= T_MISS + 0.8:
        for x0, dirx in ((PR, 1), (PL, -1)):
            x = x0 + dirx * 260
            L.append(f'<rect x="{x-14:.1f}" y="{FY-13:.1f}" width="28" height="10" rx="4" fill="#cfd6de" stroke="{OL}" stroke-width="4"/>')
    L.append(bottom_deck_svg(t, n))
    # bottom-bunk occupant (Nibbo)
    if n["layer"] == "bot":
        L.append(draw_nibbo(ctx, n, t))
        if n["quilt"] > 0.01:
            L.append(quilt_drape(n["x"], n["y"], NR, BOT_RAIL - MATT, n["quilt"], "plaidT", (330, 560)))
        L.append(draw_n_arms(n, pillow_svg(*n["pillow"]) if n["pillow"] else ""))
    L.append(top_deck_svg(t, g, n))
    L.append(mattress_world_svg(t))
    L.append(feathers_svg(t))
    # top occupants
    gq = None
    if g["on_top"] or t >= T_TILT0:
        L.append(draw_grumpo(ctx, g, t))
        if g["quilt"] > 0.01:
            mt = deck_world(t, 0, -MATT)[1]
            fx0, _ = deck_world(t, -20, 0)
            fx1, _ = deck_world(t, 205, 0)
            L.append(quilt_drape(g["x"], g["y"], GR, mt, g["quilt"], "plaidR", (fx0, fx1)))
        gq = True
    if n["layer"] == "top":
        L.append(draw_nibbo(ctx, n, t))
        if n["quilt"] > 0.01:
            L.append(quilt_drape(n["x"], n["y"], NR, TOP_RAIL - MATT, n["quilt"], "plaidR", (DCX - 20, DCX + 205)))
    L.append(ladder_svg(t))
    L.append(lamp_svg(t, lamp_on))
    # characters in front
    if not gq:
        L.append(draw_grumpo(ctx, g, t))
    if n["layer"] == "front":
        L.append(draw_nibbo(ctx, n, t))
    held_g = ""
    if g["pillow"]:
        hx, hy = g["pillow"]
        held_g = pillow_svg(hx, hy - 34, 20 * math.sin(t * 9), 1.45)
    if T_GPIL0 + 0.15 <= t < T_GPIL1 and g["hl"]:
        held_g = pillow_svg(g["hl"][0], g["hl"][1] - 20)
    if n["layer"] != "bot":
        npil = ""
        if n["pillow"]:
            hx, hy = n["pillow"]
            sq = 0.0
            for th in (T_WHUMP,) + N_HITS:
                if 0 <= t - th < 0.15:
                    sq = math.sin(math.pi * (t - th) / 0.15)
            npil = pillow_svg(hx, hy - 34, -20 * math.sin(t * 9), 1.4, sq)
        L.append(draw_n_arms(n, npil))
    L.append(draw_g_arms(g, held_g))
    # Nibbo's pillow flying back to the bottom bunk after the crash
    if T_CRASH <= t < T_NOFF1:
        p = seg(t, T_CRASH, T_NOFF1)
        x, y = arc(p, (LAD_X - 40, 1050), BOT_PILLOW, 120)
        L.append(pillow_svg(x, y, 400 * p))

    # ---------------- effects
    FX = []
    FX.append(speed_lines(g["x"] + 120, g["y"] + 20, 200, 0.8 * (1 - seg(t, 0.3, 0.5))))
    FX.append(speed_lines(n["x"] + 90, n["y"], 180, 0.7 * (1 - seg(t, 0.25, 0.45))))
    FX.append(dust(G_TOP[0], TOP_RAIL - MATT, seg(t, T_GLAND, T_GLAND + 0.35), 0.6, "#ffffff", "#c8c8d8"))
    FX.append(symbol(N_LMID[0] - 10, N_LMID[1] - 175, "!", seg(t, T_NLAD1, T_NLAD1 + 0.5), "#ffb020"))
    if T_NDOWN1 <= t < 2.4:
        FX.append(f'<path d="M{n["x"]+70:.0f} {n["y"]-120:.0f} q16 -10 30 0 q-14 10 -30 0" fill="#ffffff" stroke="#c8c8d8" stroke-width="3" opacity="{1-seg(t, 2.1, 2.4):.2f}"/>')
    for tb in (T_B1, T_B2):
        FX.append(impact(N_BOT[0], 1290, seg(t, tb, tb + 0.18), "#fff6a8"))
    FX.append(symbol(G_TOP[0] + 40, G_TOP[1] - 175, "?", seg(t, T_B2 + 0.05, T_B2 + 0.65), "#3c9cf0"))
    if T_FAKE0 <= t < T_FAKE1:
        FX.append(zz(N_BOT[0] + 60, N_BOT[1] - 90, t, 0.0, 0.7))
    if T_GTUCK + 0.3 <= t < T_B1:
        FX.append(zz(G_TOP[0] + 90, G_TOP[1] - 110, t, 0.2, 0.9))
    if T_COIL <= t < T_LAUNCH:
        FX.append(sweat(N_BOT[0] + 80, N_BOT[1] - 40, (t * 3) % 1))
    FX.append(impact(N_BOT[0], 1290, seg(t, T_HIT, T_HIT + 0.25)))
    FX.append(impact(470, CEIL + 10, seg(t, T_CEIL, T_CEIL + 0.25)))
    FX.append(plaster(470, CEIL, seg(t, T_CEIL, T_CEIL + 0.9)))
    if T_HIT <= t < T_CEIL:
        FX.append(speed_lines(g["x"], g["y"] + 110, 270 + 50, 0.9))
    FX.append(dust(G_FLOOR[0], FY - 6, seg(t, T_GFLOOR, T_GFLOOR + 0.4), 0.8))
    if T_GFLOOR <= t < 5.75:
        FX.append(stars_ring(G_FLOOR[0], G_FLOOR[1] - 120, t))
    FX.append(dust(N_TOP[0], TOP_RAIL - MATT, seg(t, T_NUP3, T_NUP3 + 0.35), 0.5, "#ffffff", "#c8c8d8"))
    if T_NTUCK + 0.3 <= t < T_YANK:
        FX.append(zz(N_TOP[0] + 70, N_TOP[1] - 100, t, 0.5, 0.8))
    FX.append(symbol(G_FLOOR[0] + 10, G_FLOOR[1] - 180, "!", seg(t, T_SPOT, T_SPOT + 0.5), "#ffb020"))
    if T_YANK - 0.02 <= t < T_YANK1 + 0.05:
        FX.append(speed_lines(DCX - 120, TOP_RAIL - 20, 180, 0.9))
        FX.append(speed_lines(DCX + 40, TOP_RAIL - 30, 180, 0.7))
    if T_YANK <= t < T_NWAKE:
        FX.append(zz(N_TOP[0] + 70, N_TOP[1] - 100, t, 0.5, 0.8))
    FX.append(symbol(N_TOP[0] + 20, N_TOP[1] - 180, "!", seg(t, T_NWAKE, T_NWAKE + 0.4), "#ffb020"))
    FX.append(dust(60, FY - 6, seg(t, T_MLAND, T_MLAND + 0.4), 0.8))
    cols = ("#ff6fa8", "#3cb4f0", "#7be06a")
    for k, (th, x) in enumerate(SLAT_HITS):
        FX.append(note(x + 40, TOP_RAIL - 230, seg(t, th, th + 0.8), cols[k]))
    FX.append(dust(LAD_X, FY - 6, seg(t, T_NFLOOR, T_NFLOOR + 0.35), 0.6))
    if T_NFLOOR <= t < 9.6:
        FX.append(stars_ring(N_FLOOR[0], N_FLOOR[1] - 110, t, 56))
    if T_FLING0 <= t < T_FLING1:
        mm = mattress_mode(t)
        if mm[0] == "world":
            FX.append(speed_lines(mm[1] - 120, mm[2] + 20, -40, 0.7))
    FX.append(dust(G_TOP[0], TOP_RAIL - MATT, seg(t, T_GLEAP1, T_GLEAP1 + 0.35), 0.6, "#ffffff", "#c8c8d8"))
    if T_GTUCK2 + 0.3 <= t < T_WHUMP:
        FX.append(zz(G_TOP[0] + 90, G_TOP[1] - 110, t, 0.2, 0.9))
    FX.append(symbol(N_FLOOR[0], N_FLOOR[1] - 170, "!", seg(t, 9.6, 10.0), "#d62d20"))
    FX.append(impact(G_TOP[0] + 60, G_TOP[1] - 10, seg(t, T_WHUMP, T_WHUMP + 0.2), "#ffffff"))
    for th in G_HITS:
        FX.append(impact(LAD_X - 30, N_LHI[1] - 20, seg(t, th, th + 0.18), "#ffffff"))
    for th in N_HITS:
        FX.append(impact(G_TOP[0] + 60, G_TOP[1] - 20, seg(t, th, th + 0.18), "#ffffff"))
    if G_HITS[0] - 0.2 <= t < T_WIND:
        FX.append(speed_lines(g["x"] + 40, g["y"] - 200, 30, 0.5))
        FX.append(speed_lines(n["x"] - 30, n["y"] - 170, 150, 0.5))
    if T_WIND <= t < T_MISS:
        FX.append(sweat(g["x"] + 100, g["y"] - 100, (t * 3) % 1))
    FX.append(impact(PR, 1190, seg(t, T_MISS, T_MISS + 0.3)))
    FX.append(dust(DCX - 300, FY - 6, seg(t, T_CRASH, T_CRASH + 0.5), 1.1))
    if T_TILT0 <= t < T_CRASH:
        FX.append(speed_lines(g["x"] + 100, g["y"] - 40, 200, 0.8))
    if T_CRASH <= t < 14.95:
        FX.append(stars_ring(G_END[0], G_END[1] - 120, t))
    if T_NOFF1 <= t < 15.1:
        FX.append(stars_ring(N_BOT[0], N_BOT[1] - 110, t, 56))
    FX.append(symbol(G_END[0] + 30, G_END[1] - 175, "!", seg(t, T_REAL, T_REAL + 0.45), "#ffb020"))
    FX.append(symbol(N_BOT[0] - 10, N_BOT[1] - 170, "!", seg(t, T_REAL + 0.05, T_REAL + 0.5), "#ffb020"))
    FX.append(impact(334, 1452, seg(t, T_FIVE, T_FIVE + 0.2), "#fff6a8"))
    FX.append(glint(334, 1430, seg(t, T_FIVE, T_FIVE + 0.45), 0.8))
    if T_FIVE <= t < T_FIVE + 0.8:
        for k in range(3):
            FX.append(glint(300 + k * 40, 1380 - 40 * (k % 2), seg(t, T_FIVE + 0.05 + k * 0.1, T_FIVE + 0.45 + k * 0.1), 0.45))
    L += FX

    # ---------------- lighting (lamp off -> moonlight)
    night = seg(t, T_OFF, T_OFF + 0.12)
    if night > 0:
        L.append(f'<rect x="-900" y="-400" width="3000" height="3200" fill="#0c1438" opacity="{0.5*night:.2f}"/>')
        L.append(f'<path d="M{WIN[0]+10} {WIN[1]+20} L{WIN[2]} {WIN[1]+20} L640 {FY} L230 {FY}Z" fill="url(#beam)" opacity="{night:.2f}"/>')
        L.append(f'<rect x="{WIN[0]}" y="{WIN[1]}" width="{WIN[2]-WIN[0]}" height="{WIN[3]-WIN[1]}" fill="#9ab0ff" opacity="{0.12*night:.2f}"/>')
    # snore Zs + bubbles + heart (after the light goes off)
    if t >= T_SNORE:
        ph = (t - T_SNORE) * 2 * math.pi / 1.6
        b = max(0.0, math.sin(ph))
        k = seg(t, T_HEART - 0.4, T_HEART)
        L.append(zz(G_END[0] + 80, G_END[1] - 120, t, 0.0, 0.9, 1 - k))
        L.append(zz(N_BOT[0] + 60, N_BOT[1] - 100, t, 0.0, 0.8, 1 - k))
        if t < T_HEART:
            L.append(bubble(G_END[0] + 40, G_END[1] + 20, 26 * b, 1 - k))
            L.append(bubble(N_BOT[0] - 50, N_BOT[1] + 20, 22 * b, 1 - k))
        hp = seg(t, T_HEART, T_HEART + 0.5)
        if hp > 0:
            hx, hy = (G_END[0] + N_BOT[0]) / 2, 1240 - 30 * seg(t, T_HEART, DUR)
            for side, (sx0, sy0) in ((-1, (G_END[0] + 80, G_END[1] - 140)), (1, (N_BOT[0] + 40, N_BOT[1] - 120))):
                q = eio(seg(t, T_HEART - 0.6, T_HEART))
                L.append(bubble(lerp(sx0, hx + side * 26, q), lerp(sy0, hy, q), 18 * (1 - hp), 1 - hp))
            L.append(heart(hx, hy + 4 * math.sin(t * 3), 1.4 * eback(hp), 1.0))

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Grumpo vs Nibbo:", "TOP BUNK!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.8, 1.0); sfx(0.03, "whoosh", 0.6, 1.4)
    sfx(0.08, "hop", 0.6, 0.9)
    sfx(0.12, "tiptoe", 0.4, 1.4)
    sfx(T_GLAND, "boing", 0.9, 0.8); sfx(T_GLAND, "squeak", 0.5, 1.0); sfx(T_GLAND + 0.05, "creak", 0.4, 1.1)
    sfx(T_NLAD0, "hop", 0.5, 1.4); sfx(T_NLAD1, "tap", 0.5, 1.2)
    sfx(T_NLAD1, "gasp", 0.5, 1.4)
    sfx(T_POINT0, "innocent_whistle", 0.35, 0.9)
    sfx(1.0, "boing", 0.3, 1.4)
    sfx(1.3, "grumble", 0.35, 1.6)
    sfx(T_NDOWN0, "hop", 0.5, 1.3); sfx(T_NDOWN1, "boing", 0.6, 1.3); sfx(T_NDOWN1 + 0.02, "squeak", 0.4, 1.3)
    sfx(T_GTUCK, "rustle", 0.6, 1.0)
    sfx(T_GTUCK + 0.35, "snore", 0.45, 0.9)
    sfx(T_B1, "thud", 0.8, 1.2); sfx(T_B1, "squeak", 0.5, 1.2)
    sfx(T_B2, "thud", 0.8, 1.3); sfx(T_B2, "squeak", 0.5, 1.3)
    sfx(T_B2 + 0.1, "blip", 0.4, 1.0)
    sfx(T_FAKE0, "innocent_whistle", 0.6, 1.3)
    sfx(T_FAKE1, "snore", 0.4, 0.9)
    sfx(T_COIL, "strain", 0.7, 1.4); sfx(T_COIL + 0.05, "creak", 0.6, 0.8)
    sfx(T_LAUNCH, "boing", 1.1, 0.7); sfx(T_LAUNCH + 0.02, "whoosh", 0.6, 1.2)
    sfx(T_HIT, "thud", 1.0, 0.9); sfx(T_HIT, "bonk", 0.8, 1.0)
    sfx(T_HIT + 0.02, "yelp", 0.8, 0.8)
    sfx(T_CEIL, "bonk", 1.2, 0.8); sfx(T_CEIL + 0.02, "crunch", 0.5, 1.2)
    sfx(T_CEIL + 0.1, "slide_down", 0.6, 1.0)
    sfx(T_GFLOOR, "thud", 1.0, 0.85); sfx(T_GFLOOR + 0.05, "boing", 0.4, 1.0)
    sfx(T_GFLOOR + 0.15, "tweet", 0.45, 1.2)
    sfx(T_NUP0, "laugh", 0.45, 1.5)
    sfx(T_NUP0 + 0.05, "hop", 0.5, 1.3); sfx(T_NUP2, "hop", 0.5, 1.4)
    sfx(T_NUP3, "boing", 0.6, 1.3)
    sfx(T_NTUCK, "rustle", 0.6, 1.2)
    sfx(T_NTUCK + 0.4, "snore", 0.35, 1.4)
    sfx(5.75, "shaker", 0.4, 1.2)
    sfx(5.95, "grumble", 0.6, 1.0)
    sfx(T_SPOT, "alert", 0.5, 1.1)
    sfx(T_JUMP, "hop", 0.6, 0.9)
    sfx(T_HANG - 0.02, "tap", 0.5, 1.0)
    sfx(T_YANK, "rip", 0.4, 1.4); sfx(T_YANK, "whoosh", 1.0, 0.9); sfx(T_YANK + 0.02, "zip", 0.6, 0.8)
    sfx(T_MLAND, "thud", 0.8, 0.8)
    sfx(T_GSIT, "squish", 0.5, 0.9)
    sfx(T_NWAKE, "gasp", 0.6, 1.4)
    sfx(T_NCAM, "blip_down", 0.5, 1.0)
    sfx(T_NDROP - 0.02, "slide_down", 0.6, 1.4)
    for k, (th, x) in enumerate(SLAT_HITS):
        sfx(th, "xylo", 1.0, (1.0, 1.26, 1.5)[k])
        sfx(th, "hop", 0.3, 1.5)
    sfx(T_FLIPOFF, "boing", 0.6, 1.5)
    sfx(7.75, "laugh", 0.7, 0.9); sfx(8.2, "laugh", 0.5, 0.95)
    for k in range(3):
        sfx(T_LADDER + (T_NFLOOR - T_LADDER) * (k + 1) / 3 - 0.01, "tap", 0.8, 1.0 + 0.1 * k)
    sfx(T_NFLOOR, "thud", 0.8, 1.2)
    sfx(T_NFLOOR + 0.1, "tweet", 0.4, 1.5)
    sfx(T_GOFF, "hop", 0.5, 1.0)
    sfx(T_GRABM, "squish", 0.4, 1.0)
    sfx(T_FLING0, "whoosh", 0.9, 0.8)
    sfx(T_FLING1, "thud", 0.8, 0.9); sfx(T_FLING1 + 0.02, "squeak", 0.3, 1.0)
    sfx(T_GLEAP0, "hop", 0.6, 0.9); sfx(T_GLEAP1, "boing", 0.8, 0.8)
    sfx(T_GTUCK2, "rustle", 0.6, 1.0)
    sfx(T_GTUCK2 + 0.4, "snore", 0.45, 0.9)
    sfx(9.6, "alert", 0.4, 1.0)
    sfx(T_NANGRY, "grumble", 0.4, 1.7)
    sfx(T_NPIL1, "squish", 0.4, 1.3)
    sfx(T_NCL0, "hop", 0.5, 1.3); sfx(T_NCL1, "tap", 0.4, 1.3)
    sfx(T_NCL2, "hop", 0.5, 1.4); sfx(T_NCL3, "tap", 0.4, 1.4)
    sfx(T_WHUMP - 0.12, "whoosh", 0.6, 1.3); sfx(T_WHUMP, "pillow", 1.1, 1.0); sfx(T_WHUMP + 0.03, "flutter", 0.4, 1.2)
    sfx(T_GSIT2, "grumble", 0.6, 1.0)
    for k, th in enumerate(G_HITS):
        sfx(th - 0.12, "whoosh", 0.6, 1.0 + 0.1 * k)
        sfx(th, "pillow", 1.0, 0.95 + 0.05 * k)
        sfx(th + 0.03, "flutter", 0.4, 1.3)
    for k, th in enumerate(N_HITS):
        sfx(th - 0.12, "whoosh", 0.5, 1.3 + 0.1 * k)
        sfx(th, "pillow", 0.9, 1.15 + 0.05 * k)
    sfx(G_HITS[1] + 0.05, "squeak", 0.3, 1.5)
    sfx(T_WIND, "strain", 0.9, 1.0)
    sfx(T_WIND + 0.1, "creak", 0.5, 1.0)
    sfx(T_DUCK, "zip", 0.4, 1.6)
    sfx(T_MISS - 0.1, "whoosh", 0.9, 0.8)
    sfx(T_MISS, "bonk", 1.0, 0.8); sfx(T_MISS, "poof", 1.0, 0.8); sfx(T_MISS + 0.02, "flutter", 0.9, 1.0)
    sfx(T_MISS + 0.05, "twang", 0.6, 1.4); sfx(T_MISS + 0.12, "tink", 0.6, 1.2); sfx(T_MISS + 0.2, "tink", 0.5, 1.4)
    sfx(T_TILT0, "creak", 1.0, 0.8)
    sfx(T_TILT0 + 0.1, "gasp", 0.6, 1.0)
    sfx(T_TILT1, "slide_down", 0.8, 0.9)
    sfx(T_TILT1 + 0.05, "yelp", 0.7, 0.9)
    sfx(T_CRASH, "thud", 1.2, 0.7); sfx(T_CRASH, "clatter", 0.8, 0.8); sfx(T_CRASH + 0.02, "poof", 0.7, 0.9)
    sfx(T_CRASH + 0.05, "flutter", 0.5, 0.9)
    sfx(T_CRASH + 0.1, "slide_up", 0.4, 1.4)
    sfx(T_NOFF1, "boing", 0.6, 1.3); sfx(T_NOFF1 + 0.05, "squish", 0.3, 1.4)
    sfx(T_NOFF1 + 0.2, "tweet", 0.35, 1.5)
    sfx(14.95, "shaker", 0.4, 1.1)
    sfx(T_REAL, "alert", 0.4, 1.2); sfx(T_REAL + 0.05, "ding", 0.5, 1.3)
    sfx(T_SMILE, "laugh", 0.45, 1.3)
    sfx(T_FIVE - 0.12, "whoosh", 0.5, 1.4)
    sfx(T_FIVE, "clap", 1.0, 1.0); sfx(T_FIVE + 0.03, "shine", 0.6, 1.3)
    sfx(T_FLOP, "boing", 0.4, 1.0); sfx(T_FLOP + 0.05, "boing", 0.35, 1.3)
    sfx(T_TUCK3, "rustle", 0.6, 1.0); sfx(T_TUCK3 + 0.1, "rustle", 0.5, 1.2)
    sfx(T_PULL, "click", 0.9, 0.8); sfx(T_OFF, "click", 0.5, 1.2)
    tt = T_SNORE
    while tt < DUR - 0.6:
        sfx(tt, "snore", 0.55, 0.9)
        sfx(tt + 0.02, "snore", 0.4, 1.35)
        tt += 1.6
    sfx(T_HEART, "pop", 0.6, 1.3); sfx(T_HEART + 0.02, "shine", 0.6, 1.1)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
