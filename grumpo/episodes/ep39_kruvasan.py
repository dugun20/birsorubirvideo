"""Grumpo & Nibbo — Episode 39: Last Croissant: TONG WAR! (hotel breakfast buffet, 60 fps).

Front view of a hotel breakfast room: butter-striped wall, sunny window, wall clock at 9:59 (buffet closing),
back counter of EMPTY chafing dishes (lids open, crumbs). In front: a white buffet table with a red valance,
two empty plates at its ends, and in the middle a wicker basket under a copper heat lamp with ONE golden croissant.
'1 thing, 2 people'. Structure F (climbing counter: TONGS x1 -> x2 -> x4 -> x8, every round the tongs get bigger).
Ending: Nibbo wins.
  0. Both clamp the croissant with tongs at the same instant: tug of war, the croissant stretches.
     Grumpo yanks, it flies onto his plate. Nibbo lands on his bottom.  (TONGS x1)
  1. Grumpo tosses his tongs, rubs his hands, sniffs, lifts the plate to his mouth, eyes closed, mouth wide…
     Nibbo telescopes his tongs (x2), sneaks them across and plucks the croissant: Grumpo bites the PLATE
     (crunch, bite mark). Nibbo flicks the croissant onto his own plate and dances with it overhead.
  2. Grumpo pulls giant BBQ tongs from behind his back (x4). Stab 1: Nibbo hides the plate behind his back (clack).
     Stab 2: Nibbo hops to taunt and gets clamped and lifted; his plate tilts, the croissant slides off and
     lands on Grumpo's (bitten) plate. Nibbo is dropped (dizzy), slams his plate on the table and storms out.
  3. Grumpo, alone, finally brings the croissant to his mouth… thud, thud: Nibbo pushes in GIANT tongs (x8).
     Grumpo jumps in fright straight into the jaws: clamped, lifted, the croissant pops out of his hand and lands
     on Nibbo's plate; Nibbo flings Grumpo into the empty bread basket under the heat lamp.
  4. Nibbo drops the giant tongs, eats the croissant in three happy bites; Grumpo is stuck in the basket under the
     glowing lamp, sweating; the lamp dings like an order is ready (Grumpo is 'served'). Nibbo winks.
Hook: "Last croissant left:" / "TONG WAR!". Counter: TONGS x1/x2/x4/x8.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 18.4
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FY = 1720.0                 # floor
TT = 1530.0                 # buffet table top
TX0, TX1 = 350.0, 730.0
BASK = (540.0, TT)
LAMP_Y = 1255.0             # heat lamp shade top
GX0, GY0 = 262.0, FY - GR
NX0, NY0 = 812.0, FY - NR
NXD = 865.0                 # where Nibbo dances / stands in beats 2-4
GP_T = (410.0, TT - 6)      # Grumpo's plate on the table
NP_T = (670.0, TT - 6)      # Nibbo's plate on the table
CRO_UP = 22                 # croissant centre above a plate centre

# ---------------------------------------------------------------- times
T_CLAMP = 0.35
T_YANK = 2.3
T_CLAND = 2.75
T_NSIT = 2.6
T_GTOSS = 2.85
T_RUB0, T_RUB1 = 3.05, 3.5
T_SNIFF0, T_SNIFF1 = 3.5, 3.9
T_GPICK0, T_GPICK1, T_GPICK2 = 3.9, 4.05, 4.3
T_OPEN0, T_OPEN1 = 4.3, 5.1
T_NUP0, T_NUP1 = 2.9, 3.2
T_IDEA = 3.75
T_EXT1, T_EXT2 = 4.1, 4.3
T_REACH0, T_SNATCH = 4.5, 5.0
T_FLICK = 5.25
T_NPLATE = 5.6
T_BITE = 5.3
T_CHEW1, T_CHEW2 = 5.5, 5.7
T_GEYES = 5.95
T_GANGRY = 6.25
T_SLAM0, T_SLAM = 6.3, 6.5
T_NTOSS = 5.85
T_NPICK0, T_NPICK1 = 6.0, 6.25
NHOPS = (6.45, 6.85, 7.25)
T_PULL0, T_PULL1 = 6.6, 7.2
T_NSEE = 7.5
T_STAB1, T_CLACK1 = 7.65, 7.95
T_HIDE0, T_HIDE1 = 7.72, 7.86
T_SHOW = 8.05
T_NHOP0, T_CLAMP2 = 8.15, 8.45
T_LIFT1 = 9.0
T_TILT = 8.85
T_SLIDE = 8.95
T_CLAND2 = 9.5
T_DROPN, T_NFLOOR = 9.3, 9.55
T_GTOSS2 = 9.55
T_GPICK3, T_GHIGH = 9.95, 10.3
T_NREC = 10.3
T_NSLAM0, T_NSLAM = 10.5, 10.75
T_NEXIT0, T_NEXIT1 = 10.95, 11.35
T_SWAP0, T_SWAP1 = 11.0, 11.3
T_TOMOUTH0, T_TOMOUTH1 = 11.35, 11.85
T_THUD1, T_THUD2 = 11.9, 12.1
T_GIN0, T_GIN1 = 12.05, 12.5
T_GSHOCK = 12.35
T_JUMP0, T_CLAMP3 = 12.5, 12.8
T_POP = 13.1
T_RAISE1 = 13.4
T_FLING1 = 13.65
T_BASKET = 14.15
T_CLAND3 = 13.7
T_LAMP = 14.7
T_TDROP0, T_TDROP1 = 14.3, 14.55
T_NWALK0, T_NWALK1 = 14.6, 15.0
T_NTAKE = 15.05
BITES = (15.35, 15.95, 16.55)
T_WIG0, T_WIG1 = 15.7, 16.4
T_NLOOK = 17.05
T_DING = 17.35
T_WINK = 17.55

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


def lp2(a, b, p):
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


def polar(h, ang, L):
    r = math.radians(ang)
    return h[0] + L * math.cos(r), h[1] + L * math.sin(r)


def aim(h, p):
    return math.degrees(math.atan2(p[1] - h[1], p[0] - h[0])), math.hypot(p[0] - h[0], p[1] - h[1])


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


# ---------------------------------------------------------------- defs
EXTRA_DEFS = (
    '<linearGradient id="morning" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc4f4"/><stop offset="1" stop-color="#ffe7b0"/></linearGradient>'
    '<radialGradient id="sunwin" cx="0.5" cy="0.5" r="0.5"><stop offset="0.25" stop-color="#fffbe0" stop-opacity="0.95"/><stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="heatcone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb347" stop-opacity="0.55"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0.05"/></linearGradient>'
    '<radialGradient id="bulbglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd27a" stop-opacity="0.85"/><stop offset="1" stop-color="#ff9a3a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="crowglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0.2" stop-color="#fff1a8" stop-opacity="0.75"/><stop offset="1" stop-color="#ffd36a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.65" stop-color="#2a160a" stop-opacity="0"/><stop offset="1" stop-color="#2a160a" stop-opacity="0.30"/></radialGradient>'
    '<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef2f6"/><stop offset="0.5" stop-color="#c3ccd6"/><stop offset="1" stop-color="#97a2b0"/></linearGradient>'
    '<pattern id="wallstripe" width="64" height="64" patternUnits="userSpaceOnUse"><rect width="64" height="64" fill="#f7e5b5"/><rect width="26" height="64" fill="#f1d89c"/></pattern>'
    '<pattern id="tiles" width="120" height="120" patternUnits="userSpaceOnUse"><rect width="120" height="120" fill="#e9dac4"/>'
    '<rect width="60" height="60" fill="#d8c2a4"/><rect x="60" y="60" width="60" height="60" fill="#d8c2a4"/>'
    '<path d="M0 0 H120 M0 60 H120 M0 0 V120 M60 0 V120" stroke="#b9a283" stroke-width="3"/></pattern>'
    '<pattern id="weave" width="28" height="20" patternUnits="userSpaceOnUse"><rect width="28" height="20" fill="#d9a35a"/>'
    '<path d="M0 5 q7 -5 14 0 t14 0 M0 15 q7 5 14 0 t14 0" fill="none" stroke="#a8702e" stroke-width="3"/></pattern>'
    '<pattern id="gingham" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="#ffffff"/>'
    '<rect width="12" height="24" fill="#e2483a" opacity="0.55"/><rect width="24" height="12" fill="#e2483a" opacity="0.55"/></pattern>'
)


# ---------------------------------------------------------------- small FX
def sweat(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    return f'<path d="M{x:.1f} {y+18*p:.1f} q10 16 0 24 q-10 -8 0 -24z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p*0.6:.2f}"/>'


def dust(x, y, p, s=1.0, col="#f2e6d2", st="#b49a78"):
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


def crumbs(x, y, p, n=7, seed=1):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        vx = rnd.uniform(-160, 160)
        vy = rnd.uniform(-220, -80)
        xx = x + vx * p
        yy = y + vy * p + 520 * p * p
        s = rnd.uniform(5, 10)
        o.append(f'<rect x="{xx-s/2:.1f}" y="{yy-s/2:.1f}" width="{s:.1f}" height="{s*0.75:.1f}" rx="2" fill="#f2b04a" stroke="#a8601a" stroke-width="2" '
                 f'transform="rotate({k*47 + p*400:.0f} {xx:.1f} {yy:.1f})" opacity="{1-p*0.7:.2f}"/>')
    return "".join(o)


def aroma(x, y, t, op):
    """wavy golden 'smells good' lines."""
    if op <= 0:
        return ""
    o = []
    for k in range(3):
        p = (t * 0.9 + k / 3) % 1
        xx = x - 40 + k * 40
        yy = y - 30 - 120 * p
        a = op * math.sin(math.pi * p)
        o.append(f'<path d="M{xx:.1f} {yy:.1f} q14 -14 0 -28 q-14 -14 0 -28" fill="none" stroke="#ffcf5a" stroke-width="7" stroke-linecap="round" opacity="{a:.2f}"/>')
    return "".join(o)


def clack_lines(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(5):
        a = math.radians(-90 + (k - 2) * 32)
        r0, r1 = 30 + 30 * p, 60 + 50 * p
        o.append(f'<line x1="{x + r0*math.cos(a):.1f}" y1="{y + r0*math.sin(a):.1f}" x2="{x + r1*math.cos(a):.1f}" y2="{y + r1*math.sin(a):.1f}" '
                 f'stroke="{OL}" stroke-width="7" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), mouth=0.0):
    ink = INK
    base = "#9466e0"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed = f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    happy_brows = f'<path d="M-70 -26 Q -44 -18 -18 -14 M70 -26 Q 44 -18 18 -14" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
    if kind == "savor":
        # eyes closed, dreamy; mouth opens with `mouth` 0..1
        h = 10 + 62 * mouth
        o.append(cover + closed + happy_brows +
                 f'<ellipse cx="0" cy="{70 + h*0.25:.1f}" rx="{26 + 18*mouth:.1f}" ry="{h/2:.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>')
        if mouth > 0.4:
            o.append(f'<ellipse cx="0" cy="{70 + h*0.25 + h*0.25:.1f}" rx="{18*mouth:.1f}" ry="{8*mouth:.1f}" fill="#ff7a8a"/>')
    elif kind == "sniff":
        o.append(cover + closed + happy_brows +
                 f'<path d="M-26 62 q26 18 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 '<ellipse cx="-62" cy="46" rx="18" ry="9" fill="#ff7fa0" opacity="0.6"/><ellipse cx="62" cy="46" rx="18" ry="9" fill="#ff7fa0" opacity="0.6"/>')
    elif kind == "chomp":
        o.append(cover + f'<path d="M-58 18 h38 M20 18 h38" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>' + happy_brows +
                 f'<rect x="-46" y="52" width="92" height="38" rx="14" fill="#fff" stroke="{ink}" stroke-width="8"/>'
                 f'<path d="M-42 71 h84 M-22 54 v34 M0 54 v34 M22 54 v34" stroke="{ink}" stroke-width="4"/>'
                 '<ellipse cx="-74" cy="56" rx="16" ry="12" fill="#a67ae8"/><ellipse cx="74" cy="56" rx="16" ry="12" fill="#a67ae8"/>')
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
    elif kind == "glare":
        o.append(f'<path d="M-60 14 h44 v-16 h-44z M16 14 h44 v-16 h-44z" fill="{base}"/>'
                 f'<path d="M-78 -36 L -20 -4 M78 -36 L 20 -4" fill="none" stroke="{ink}" stroke-width="19" stroke-linecap="round"/>'
                 f'<path d="M-30 80 q30 -16 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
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
    elif kind == "squashed":
        o.append(cheeks + f'<path d="M-22 -6 l12 3 M22 -6 l-12 3" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-9 14 q4 -4 8 0 t8 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "chew":
        k = abs(math.sin(t * 14))
        o.append(cheeks + closed + f'<ellipse cx="0" cy="13" rx="{6 + 3*k:.1f}" ry="{2 + 4*k:.1f}" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 '<ellipse cx="-30" cy="12" rx="11" ry="9" fill="#ffc22a" stroke="#3d2a12" stroke-width="2" opacity="0.9"/>'
                 '<ellipse cx="30" cy="12" rx="11" ry="9" fill="#ffc22a" stroke="#3d2a12" stroke-width="2" opacity="0.9"/>')
    elif kind == "tongue":
        o.append(cheeks + closed + f'<path d="M-10 9 q10 9 20 0" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 '<path d="M-5 13 q5 14 10 0z" fill="#ff7a8a" stroke="#2a1a10" stroke-width="2.5"/>')
    elif kind == "wink":
        o.append(cheeks + f'<ellipse cx="{-14:.1f}" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 9 q10 11 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- props
def tongs(h, ang, L, opn, th, grip="#2b2b35", kind="small", scale_pad=1.0):
    """Kitchen tongs: hinge at h, pointing along ang, length L, tip opening opn, arm thickness th."""
    hx, hy = h
    sw = max(4.0, min(8.0, th * 0.32))
    o = [f'<g transform="translate({hx:.1f} {hy:.1f}) rotate({ang:.2f})">']
    # lock ring behind the hinge
    o.append(f'<circle cx="{-th*0.95:.1f}" cy="0" r="{th*0.55:.1f}" fill="none" stroke="{OL}" stroke-width="{th*0.36+4:.1f}"/>'
             f'<circle cx="{-th*0.95:.1f}" cy="0" r="{th*0.55:.1f}" fill="none" stroke="#c3ccd6" stroke-width="{th*0.36:.1f}"/>')
    for s in (-1, 1):
        x0, y0 = 0.0, s * th * 0.42
        x1, y1 = L, s * opn / 2
        dx, dy = x1 - x0, y1 - y0
        ll = math.hypot(dx, dy) or 1
        ux, uy = dx / ll, dy / ll
        nx, ny = -uy, ux
        w0, w1 = th * 0.5, th * 0.36
        pts = [(x0 + nx * w0, y0 + ny * w0), (x1 + nx * w1, y1 + ny * w1), (x1 - nx * w1, y1 - ny * w1), (x0 - nx * w0, y0 - ny * w0)]
        d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "Z"
        o.append(f'<path d="{d}" fill="url(#steel)" stroke="{OL}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>')
        # highlight
        o.append(f'<path d="M{x0 + nx*w0*0.4 + ux*th:.1f} {y0 + ny*w0*0.4 + uy*th:.1f} L{x1 + nx*w1*0.4 - ux*th*1.6:.1f} {y1 + ny*w1*0.4 - uy*th*1.6:.1f}" '
                 f'stroke="#ffffff" stroke-width="{max(2.0, th*0.16):.1f}" stroke-linecap="round" opacity="0.75"/>')
        # grip
        g1 = 0.34
        gx1, gy1 = x0 + dx * g1, y0 + dy * g1
        wg = th * 0.62
        gp = [(x0 + ux * th * 0.3 + nx * wg, y0 + uy * th * 0.3 + ny * wg), (gx1 + nx * wg, gy1 + ny * wg),
              (gx1 - nx * wg, gy1 - ny * wg), (x0 + ux * th * 0.3 - nx * wg, y0 + uy * th * 0.3 - ny * wg)]
        o.append('<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in gp) + f'Z" fill="{grip}" stroke="{OL}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>')
        if kind != "small":
            for k in range(1, 4):
                q = 0.08 + k * 0.07
                cx, cy = x0 + dx * q, y0 + dy * q
                o.append(f'<path d="M{cx + nx*wg*0.8:.1f} {cy + ny*wg*0.8:.1f} L{cx - nx*wg*0.8:.1f} {cy - ny*wg*0.8:.1f}" stroke="{OL}" stroke-width="{max(2.0, th*0.12):.1f}" opacity="0.45"/>')
        if kind == "tele":
            for q in (0.55, 0.78):
                cx, cy = x0 + dx * q, y0 + dy * q
                o.append(f'<path d="M{cx + nx*w0:.1f} {cy + ny*w0:.1f} L{cx - nx*w0:.1f} {cy - ny*w0:.1f}" stroke="{OL}" stroke-width="{sw:.1f}"/>')
        # scalloped pad at the tip, on the inner side
        inner = -s
        pl = th * 1.9 * scale_pad
        pt = th * 0.75 * scale_pad
        ang_arm = math.degrees(math.atan2(uy, ux))
        teeth = "".join(f'<circle cx="{-pl + (k + 0.5) * pl/4:.1f}" cy="{inner*pt:.1f}" r="{pl/8:.1f}" fill="#97a2b0" stroke="{OL}" stroke-width="{sw*0.6:.1f}"/>' for k in range(4))
        o.append(f'<g transform="translate({x1:.1f} {y1:.1f}) rotate({ang_arm:.2f})">{teeth}'
                 f'<rect x="{-pl:.1f}" y="{min(0, inner*pt):.1f}" width="{pl:.1f}" height="{pt:.1f}" rx="{pt*0.4:.1f}" fill="url(#steel)" stroke="{OL}" stroke-width="{sw:.1f}"/></g>')
    # hinge
    o.append(f'<circle r="{th*0.85:.1f}" fill="url(#steel)" stroke="{OL}" stroke-width="{sw:.1f}"/><circle r="{th*0.28:.1f}" fill="#6a7482" stroke="{OL}" stroke-width="{sw*0.5:.1f}"/>')
    o.append('</g>')
    return "".join(o)


def tips(h, ang, L, opn):
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    nx, ny = -uy, ux
    c = (h[0] + ux * L, h[1] + uy * L)
    return c, (c[0] - nx * opn / 2, c[1] - ny * opn / 2), (c[0] + nx * opn / 2, c[1] + ny * opn / 2)


SEGS = [(-62, 14, 17), (-37, -1, 24), (0, -7, 30), (37, -1, 24), (62, 14, 17)]


def croissant(x, y, rot=0.0, s=1.0, sx=1.0, bites=0, glow=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s:.3f})">']
    if glow > 0:
        o.append(f'<ellipse rx="130" ry="80" fill="url(#crowglow)" opacity="{glow:.2f}"/>')
    keep = SEGS[:len(SEGS) - bites] if bites else SEGS
    order = sorted(range(len(keep)), key=lambda i: -abs(keep[i][0]))
    for i in order:
        cx, cy, r = keep[i]
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.9:.1f}" ry="{r:.1f}" fill="#e8963a" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{cx - r*0.12:.1f}" cy="{cy - r*0.18:.1f}" rx="{r*0.7:.1f}" ry="{r*0.72:.1f}" fill="#f6b54e"/>'
                 f'<ellipse cx="{cx - r*0.28:.1f}" cy="{cy - r*0.5:.1f}" rx="{r*0.3:.1f}" ry="{r*0.16:.1f}" fill="#ffe2a0" opacity="0.9"/>')
    if bites:
        cx, cy, r = keep[-1]
        bx = cx + r * 0.75
        o.append(f'<path d="M{bx:.1f} {cy - r:.1f} q-10 8 -2 16 q-10 8 -2 16 q-10 8 -2 16 q-6 4 4 4" fill="#fff1c9" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def plate(ctx, x, y, rot=0.0, bite=False, s=1.25, ry_k=1.0):
    mid = ctx.uid("pm")
    msk = ""
    if bite:
        ctx.defs.append(f'<mask id="{mid}"><rect x="-200" y="-200" width="400" height="400" fill="#fff"/>'
                        '<circle cx="50" cy="-12" r="11" fill="#000"/><circle cx="58" cy="-2" r="11" fill="#000"/><circle cx="60" cy="9" r="10" fill="#000"/></mask>')
        msk = f' mask="url(#{mid})"'
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f} {s*ry_k:.3f})"><g{msk}>'
            '<ellipse cx="0" cy="4" rx="60" ry="17" fill="#c9d2de" stroke="#221c2e" stroke-width="5"/>'
            '<ellipse cx="0" cy="0" rx="60" ry="16" fill="#ffffff" stroke="#221c2e" stroke-width="5"/>'
            '<ellipse cx="0" cy="1" rx="40" ry="9" fill="#eef2f8" stroke="#c9d2de" stroke-width="3"/>'
            '<path d="M-44 -8 q20 -6 40 -6" stroke="#ffffff" stroke-width="4" fill="none" opacity="0.9"/></g></g>')


# ---------------------------------------------------------------- states
def croissant_state(t, g, n):
    """returns dict(x,y,rot,sx,bites,glow) or None."""
    base = dict(rot=0.0, sx=1.0, bites=0, glow=0.0)
    if t < T_CLAMP:
        return dict(base, x=BASK[0], y=TT - 64, glow=0.8)
    if t < T_YANK:
        k = seg(t, T_CLAMP, 0.6)
        st = eio(seg(t, 0.5, 1.7))
        off = tug_off(t)
        return dict(base, x=BASK[0] + off, y=TT - 64 - 30 * k, sx=1 + 0.5 * st + 0.05 * math.sin(t * 30) * st, glow=0.5)
    if t < T_CLAND:
        p = seg(t, T_YANK, T_CLAND)
        x0 = BASK[0] + tug_off(T_YANK)
        x, y = arc(p, (x0, TT - 94), (GP_T[0], GP_T[1] - CRO_UP), 180)
        return dict(base, x=x, y=y, rot=-360 * eout(p), sx=lerp(1.5, 1.0, eout(seg(t, T_YANK, T_YANK + 0.15))))
    if t < T_GPICK1:
        return dict(base, x=GP_T[0], y=GP_T[1] - CRO_UP)
    if t < T_SNATCH:
        px, py, pr = g["plate"][:3]
        return dict(base, x=px, y=py - CRO_UP, rot=pr)
    if t < T_FLICK:
        tc = n["tong"]
        c, _, _ = tips(tc["h"], tc["ang"], tc["L"], 0)
        return dict(base, x=c[0], y=c[1], rot=tc["ang"] + 180)
    if t < T_NPLATE:
        tc = n_tong(T_FLICK)
        c, _, _ = tips(tc["h"], tc["ang"], tc["L"], 0)
        p = seg(t, T_FLICK, T_NPLATE)
        x, y = arc(p, c, (NP_T[0], NP_T[1] - CRO_UP), 150)
        return dict(base, x=x, y=y, rot=lerp(tc["ang"] + 180 - 360, 0, eout(p)))
    if t < T_NPICK1:
        return dict(base, x=NP_T[0], y=NP_T[1] - CRO_UP)
    if t < T_SLIDE:
        px, py, pr = n["plate"][:3]
        r = math.radians(pr)
        return dict(base, x=px + CRO_UP * math.sin(r), y=py - CRO_UP * math.cos(r), rot=pr)
    if t < T_CLAND2:
        p = seg(t, T_SLIDE, T_CLAND2)
        n0 = nibbo_state(T_SLIDE)
        px, py, pr = n0["plate"][:3]
        x, y = arc(p, (px - 30, py - 20), (GP_T[0], GP_T[1] - CRO_UP), 190)
        return dict(base, x=x, y=y, rot=lerp(-50, 360, eout(p)))
    if t < T_SWAP1 and g["plate"] is None:
        return dict(base, x=GP_T[0], y=GP_T[1] - CRO_UP)
    if t < T_SWAP1:
        px, py, pr = g["plate"][:3]
        return dict(base, x=px, y=py - CRO_UP, rot=pr)
    if t < T_POP:
        hx, hy = g["hl"]
        return dict(base, x=hx + 6, y=hy - 26, rot=-10)
    if t < T_CLAND3:
        p = seg(t, T_POP, T_CLAND3)
        g0 = grumpo_state(T_POP)
        hx, hy = g0["hl"]
        x, y = arc(p, (hx + 6, hy - 26), (NP_T[0], NP_T[1] - CRO_UP), 330)
        return dict(base, x=x, y=y, rot=-540 * eout(p))
    if t < T_NTAKE:
        return dict(base, x=NP_T[0], y=NP_T[1] - CRO_UP, glow=0.3 * seg(t, T_CLAND3, T_CLAND3 + 0.2) * (1 - seg(t, 14.4, 14.8)))
    hx, hy = n["hl"]
    b = sum(1 for tb in BITES if t >= tb + 0.06)
    if b >= 3:
        b = 4
    return dict(base, x=hx + 4, y=hy - 22, rot=12, bites=b)


def tug_off(t):
    if t < T_CLAMP:
        return 0.0
    k = seg(t, T_CLAMP, 0.6)
    return k * (34 * math.sin((t - T_CLAMP) * 6.5) + 10 * math.sin((t - T_CLAMP) * 17))


# ---------------------------------------------------------------- Grumpo
def G0():
    return dict(x=GX0, y=GY0, ex="angry", face=None, mouth=0.0, sx=1.0, sy=1.0, rot=0.0, look=(1, -0.6),
                hl=None, hr=None, tong=None, tong_layer="front", plate=None, in_basket=False)


SMALL_TH = 16
BIG_TH = 24
GIANT_TH = 44


def g_tong_small(t, g):
    h = (g["x"] + 118, g["y"] - 4)
    cr = croissant_tip_target(t)
    if t < T_CLAMP:
        p = eout(seg(t, 0.0, T_CLAMP))
        tgt = lp2((h[0] + 60, h[1] - 40), cr[0], p)
        opn = lerp(70, 22, seg(t, 0.2, T_CLAMP))
    elif t < T_YANK:
        tgt = cr[0]
        opn = 20
    else:
        k = seg(t, T_YANK, T_YANK + 0.2)
        tgt = lp2(cr[0], (h[0] + 120, h[1] - 120), eout(k))
        opn = lerp(20, 60, k)
    ang, L = aim(h, tgt)
    return dict(h=h, ang=ang, L=L, opn=opn, th=SMALL_TH, grip="#2b2b35", kind="small")


def croissant_tip_target(t):
    """(left end, right end) of the croissant while it is being tugged."""
    off = tug_off(t)
    st = eio(seg(t, 0.5, 1.7))
    sx = 1 + 0.5 * st
    k = seg(t, T_CLAMP, 0.6)
    y = TT - 64 - 30 * k
    return (BASK[0] + off - 72 * sx, y + 6), (BASK[0] + off + 72 * sx, y + 6)


def g_big_tong(t, g):
    """x4 BBQ tongs (beat 2)."""
    h = (g["x"] + 120, g["y"] - 8)
    L = 560.0
    opn = 60.0
    if t < T_PULL1:
        p = eout(seg(t, T_PULL0, T_PULL1))
        h = (lerp(g["x"] - 330, g["x"] + 120, p), g["y"] - 8 + 10 * math.sin(p * math.pi))
        ang = -4
        opn = 40
    elif t < T_STAB1:
        ang = -6 + 4 * math.sin((t - T_PULL1) * 9) * math.exp(-(t - T_PULL1) * 3)
        opn = 90
    elif t < T_CLACK1:
        p = eio(seg(t, T_STAB1, T_CLACK1 - 0.08))
        tgt = (NXD, 1425.0)
        a1, L1 = aim(h, tgt)
        ang = lerp(-6, a1, p)
        L = lerp(560, L1 + 10, p)
        opn = lerp(90, 150, p) if t < T_CLACK1 - 0.08 else lerp(150, 14, seg(t, T_CLACK1 - 0.08, T_CLACK1))
    elif t < T_NHOP0:
        tgt = (NXD, 1425.0)
        a1, L1 = aim(h, tgt)
        p = eio(seg(t, T_CLACK1 + 0.05, T_NHOP0))
        ang = lerp(a1, -4, p)
        L = lerp(L1 + 10, 470, p)
        opn = lerp(14, 320, seg(t, T_CLACK1 + 0.1, T_NHOP0))
    elif t < T_CLAMP2:
        p = eio(seg(t, T_NHOP0, T_CLAMP2))
        tgt = (NXD + 30, 1500.0)
        a1, L1 = aim(h, tgt)
        ang = lerp(-4, a1, p)
        L = lerp(470, L1, p)
        opn = lerp(320, 300, p)
    elif t < T_DROPN:
        tgt = (NXD + 30, 1500.0)
        a1, L1 = aim(h, tgt)
        p = eio(seg(t, T_CLAMP2 + 0.05, T_LIFT1))
        ang = lerp(a1, -24, p)
        if t >= T_LIFT1:
            ang = -24 + 5 * math.sin((t - T_LIFT1) * 40)
        L = L1
        sq = seg(t, T_CLAMP2, T_CLAMP2 + 0.08)
        opn = lerp(300, 220, sq)
    else:
        tgt = (NXD + 30, 1500.0)
        a1, L1 = aim(h, tgt)
        p = seg(t, T_DROPN, T_GTOSS2)
        ang = -24
        L = L1
        opn = lerp(220, 320, eout(seg(t, T_DROPN, T_DROPN + 0.1)))
        if t >= T_GTOSS2:
            q = ein(seg(t, T_GTOSS2, T_GTOSS2 + 0.35))
            h = (lerp(h[0], g["x"] - 700, q), h[1])
            ang = -24 * (1 - q)
    return dict(h=h, ang=ang, L=L, opn=opn, th=BIG_TH, grip="#8a4a22", kind="big")


def grumpo_state(t):
    g = G0()
    # ---- position
    if t < T_CLAMP:
        p = eout(seg(t, 0, T_CLAMP))
        g["x"] = GX0 - 10 + 22 * p
        g["rot"] = 9 * p
    elif t < T_YANK:
        off = tug_off(t)
        g["x"] = GX0 + 4 + off * 0.35
        g["rot"] = -7 + 3 * math.sin(t * 13)
        g["sx"], g["sy"] = 1.05, 0.96
    elif t < T_YANK + 0.35:
        p = seg(t, T_YANK, T_YANK + 0.35)
        g["x"] = GX0 - 20 * math.sin(p * math.pi)
        g["rot"] = -16 * math.sin(p * math.pi)
    if T_SNIFF0 <= t < T_GPICK0:
        p = eio(seg(t, T_SNIFF0, T_SNIFF0 + 0.2))
        g["x"] = GX0 + 18 * p
        g["rot"] = 12 * p
    elif T_GPICK0 <= t < T_SNATCH + 0.35:
        p = 1 - eio(seg(t, T_GPICK0, T_GPICK2))
        lean = eio(seg(t, T_OPEN0, T_OPEN1))
        g["x"] = GX0 + 18 * p + 10 * lean
        g["rot"] = 12 * p + 8 * lean
    if T_BITE <= t < T_BITE + 0.25:
        g["rot"] = 8 + 6 * math.sin(seg(t, T_BITE, T_BITE + 0.25) * math.pi)
    # beat 2: holding big tongs
    if T_PULL0 <= t < T_GTOSS2 + 0.3:
        if T_STAB1 <= t < T_CLACK1:
            g["x"] = GX0 + 26 * eio(seg(t, T_STAB1, T_CLACK1))
            g["rot"] = 8 * eio(seg(t, T_STAB1, T_CLACK1))
        elif T_CLACK1 <= t < T_NHOP0:
            g["x"] = GX0 + 26 * (1 - seg(t, T_CLACK1, T_NHOP0))
        elif T_NHOP0 <= t < T_CLAMP2:
            g["x"] = GX0 + 20 * eio(seg(t, T_NHOP0, T_CLAMP2))
            g["rot"] = 6
        elif T_CLAMP2 <= t < T_DROPN:
            g["x"] = GX0 + 20 - 30 * eio(seg(t, T_CLAMP2, T_LIFT1))
            g["rot"] = 6 - 16 * eio(seg(t, T_CLAMP2, T_LIFT1))
            g["sx"], g["sy"] = 1.04, 0.96
    if T_GHIGH <= t < T_SWAP0:
        g["y"] = GY0 - 10 * abs(math.sin((t - T_GHIGH) * 12))
    # beat 3 / 4
    if T_TOMOUTH0 <= t < T_THUD1:
        g["rot"] = -6 * eio(seg(t, T_TOMOUTH0, T_TOMOUTH1))
    if T_JUMP0 <= t < T_CLAMP3:
        p = eout(seg(t, T_JUMP0, T_CLAMP3))
        g["y"] = GY0 - 165 * p
        g["sx"], g["sy"] = lerp(0.9, 1.0, p), lerp(1.12, 1.0, p)
    if T_CLAMP3 <= t < T_FLING1:
        tc = n_tong(t)
        c, _, _ = tips(tc["h"], tc["ang"], tc["L"] - 75, 0)
        g["x"], g["y"] = c
        g["rot"] = tc["ang"] - 181
        q = seg(t, T_CLAMP3, T_CLAMP3 + 0.08)
        g["sx"], g["sy"] = lerp(1.0, 1.12, q), lerp(1.0, 0.82, q)
        if t >= T_CLAMP3 + 0.1:
            g["sx"] += 0.03 * math.sin(t * 40)
    if T_FLING1 <= t < T_BASKET:
        tc = n_tong(T_FLING1 - 0.001)
        c, _, _ = tips(tc["h"], tc["ang"], tc["L"] - 75, 0)
        p = seg(t, T_FLING1, T_BASKET)
        g["x"], g["y"] = arc(p, c, (BASK[0], TT - 80), 160)
        g["rot"] = -400 * eout(p)
        g["sx"], g["sy"] = 1.0, 1.0
    if t >= T_BASKET:
        g["in_basket"] = True
        g["x"], g["y"] = BASK[0], TT - 80
        g["sx"], g["sy"] = 1.14, 0.82
        q = squash(t, T_BASKET, 0.35, 0.3)
        g["sx"] *= q[0]
        g["sy"] *= q[1]
        if T_WIG0 <= t < T_WIG1:
            g["rot"] = 9 * math.sin((t - T_WIG0) * 22)
            g["y"] -= 6 * abs(math.sin((t - T_WIG0) * 22))
    # squash landings
    for t0, a in ((T_CLAND, 0.0),):
        pass

    gx, gy = g["x"], g["y"]
    # ---- expression, hands, held things
    if t < T_CLAMP:
        g["ex"], g["look"] = "angry", (1, -0.8)
        g["tong"] = g_tong_small(t, g)
    elif t < T_YANK:
        g["face"] = "strain"
        g["tong"] = g_tong_small(t, g)
    elif t < T_GTOSS:
        g["ex"], g["look"] = ("smug", (0.2, 0.6)) if t >= T_CLAND - 0.1 else ("shock", (0.4, -0.5))
        g["tong"] = g_tong_small(t, g)
    elif t < T_RUB0:
        # toss the small tongs over the shoulder
        g["ex"], g["look"] = "smug", (0.2, 0.6)
        p = seg(t, T_GTOSS, T_RUB0)
        g["hr"] = (gx + lerp(118, 40, p), gy - lerp(4, 150, p))
    elif t < T_SNIFF0:
        g["face"] = "sniff"
        ph = (t - T_RUB0) * 26
        g["hl"] = (gx - 22 + 14 * math.cos(ph), gy + 96 + 8 * math.sin(ph))
        g["hr"] = (gx + 22 - 14 * math.cos(ph), gy + 96 - 8 * math.sin(ph))
    elif t < T_GPICK0:
        g["face"] = "sniff"
    elif t < T_SNATCH:
        g["face"] = "savor"
        g["mouth"] = eio(seg(t, T_OPEN0, T_OPEN1))
        mp = (gx + 100, gy + 76)
        if t < T_GPICK1:
            g["hr"] = lp2((gx + 110, gy + 20), (GP_T[0], GP_T[1] + 8), eout(seg(t, T_GPICK0, T_GPICK1)))
        else:
            g["hr"] = lp2((GP_T[0], GP_T[1] + 8), mp, eio(seg(t, T_GPICK1, T_GPICK2)))
        if t >= T_GPICK1:
            g["plate"] = (g["hr"][0], g["hr"][1] - 8, 0.0, False)
    elif t < T_SLAM0:
        mp = (gx + 100, gy + 76)
        if t < T_BITE:
            g["face"], g["mouth"] = "savor", 1.0
            g["hr"] = mp
            pp = (gx + 100, gy + 68)
        elif t < T_GEYES:
            g["face"] = "chomp"
            k = (math.sin((t - T_BITE) * 30) + 1) * 0.5
            g["hr"] = (mp[0] - 26, mp[1] - 6 + 4 * k)
            pp = (mp[0] - 26, mp[1] - 14 + 4 * k)
        else:
            g["ex"] = "shock"
            g["look"] = (0.8, 1.0) if t < T_GANGRY else (1.0, -0.4)
            if t >= T_GANGRY:
                g["ex"] = "angry"
            g["hr"] = (mp[0] - 20, mp[1] - 10)
            pp = (mp[0] - 20, mp[1] - 18)
        g["plate"] = (pp[0], pp[1], 0.0, t >= T_BITE)
    elif t < T_PULL0:
        g["ex"], g["look"] = "angry", (1, -0.4)
        p = seg(t, T_SLAM0, T_SLAM)
        a = (gx + 80, gy + 58)
        hp = arc(eio(p), a, (GP_T[0], GP_T[1] + 8), 80)
        g["hr"] = hp
        if t < T_SLAM:
            g["plate"] = (hp[0], hp[1] - 8, -10 * math.sin(p * math.pi), True)
    elif t < T_GTOSS2 + 0.3:
        g["tong"] = g_big_tong(t, g)
        if t < T_PULL1:
            g["ex"], g["look"] = "smug", (1, -0.2)
            g["tong_layer"] = "back"
        elif t < T_CLAMP2:
            g["face"] = "glare" if t < T_STAB1 else "strain"
            if T_CLACK1 + 0.05 <= t < T_NHOP0:
                g["face"], g["ex"], g["look"] = None, "suspicious", (1, -0.6)
        elif t < T_DROPN:
            g["face"] = "laugh" if t >= 8.7 else "strain"
        else:
            g["face"] = "laugh"
        tc = g["tong"]
        if t < T_GTOSS2:
            g["hr"] = tc["h"]
        else:
            g["hr"] = (gx + 60, gy - 120)
    elif t < T_SWAP0:
        if t < T_GPICK3:
            g["face"] = "laugh"
        else:
            g["face"] = "laugh"
            p = seg(t, T_GPICK3, T_GHIGH)
            if p < 0.45:
                g["hr"] = lp2((gx + 110, gy), (GP_T[0], GP_T[1] + 8), eout(p / 0.45))
            else:
                g["hr"] = lp2((GP_T[0], GP_T[1] + 8), (gx + 50, gy - 150), eio((p - 0.45) / 0.55))
            if p >= 0.45:
                g["plate"] = (g["hr"][0], g["hr"][1] - 8, 0.0, True)
    elif t < T_THUD1:
        g["ex"], g["look"] = "smug", (0.2, 0.7)
        if t < T_SWAP1:
            p = eio(seg(t, T_SWAP0, T_SWAP1))
            g["hr"] = lp2((gx + 50, gy - 150), (gx + 115, gy + 10), p)
        else:
            g["hr"] = (gx + 115, gy + 10)
        g["plate"] = (g["hr"][0], g["hr"][1] - 8, 0.0, True)
        if t >= T_SWAP1 - 0.1:
            p = seg(t, T_SWAP1 - 0.1, T_SWAP1 + 0.05)
            pick = lp2((gx - 60, gy + 40), (gx + 115, gy - 6), eout(p))
            if t < T_TOMOUTH0:
                g["hl"] = pick
            else:
                g["hl"] = lp2((gx + 115, gy - 6), (gx + 34, gy + 50), eio(seg(t, T_TOMOUTH0, T_TOMOUTH1)))
            if t >= T_TOMOUTH0:
                g["face"] = "savor"
                g["mouth"] = eio(seg(t, T_TOMOUTH0 + 0.1, T_TOMOUTH1))
    elif t < T_CLAMP3:
        # freeze, look right, shock, jump
        g["hl"] = (gx + 34, gy + 50)
        g["hr"] = (gx + 115, gy + 10)
        g["plate"] = (g["hr"][0], g["hr"][1] - 8, 0.0, True)
        if t < T_GSHOCK:
            g["face"], g["mouth"] = "savor", 1.0
            if t >= T_THUD2:
                g["face"] = None
                g["ex"], g["look"] = "suspicious", (1, -0.2)
        else:
            g["ex"], g["look"] = "shock", (1, -0.3)
            p = eout(seg(t, T_GSHOCK, T_JUMP0 + 0.1))
            g["hl"] = lp2((gx + 34, gy + 50), (gx - 150, gy - 70), p)
            g["hr"] = (gx + 130, gy - 40)
            g["plate"] = None
    elif t < T_FLING1:
        g["face"] = "strain"
        g["hl"] = (gx - 150, gy - 62 + 6 * math.sin(t * 30))
    elif t < T_BASKET:
        g["ex"], g["look"] = "shock", (0, 1)
    else:
        if t < T_BASKET + 0.7:
            g["face"] = "dizzy"
        elif t < T_LAMP:
            g["ex"], g["look"] = "angry", (1, -0.3)
        elif t < T_LAMP + 0.6:
            g["ex"], g["look"] = "shock", (0, -1)
        elif t < T_WIG0:
            g["ex"], g["look"] = "angry", (1, -0.2)
        elif t < T_WIG1:
            g["face"] = "strain"
        elif t < T_WINK:
            g["ex"], g["look"] = "angry", (1, -0.2)
        else:
            g["face"] = "glare"
    return g


# ---------------------------------------------------------------- Nibbo
def N0():
    return dict(x=NX0, y=NY0, ex="none", face="frown", sx=1.0, sy=1.0, rot=0.0, look=(-1, -0.6),
                hl=None, hr=None, tong=None, plate=None, plate_back=False, gone=False)


def n_tong(t):
    """Nibbo's tongs in all beats (small -> telescopic -> giant)."""
    n = nibbo_pos(t)
    h = (n[0] - 112, n[1] - 6)
    if t < T_YANK + 0.05:
        cr = croissant_tip_target(t)
        if t < T_CLAMP:
            p = eout(seg(t, 0.0, T_CLAMP))
            tgt = lp2((h[0] - 60, h[1] - 40), cr[1], p)
            opn = lerp(70, 22, seg(t, 0.2, T_CLAMP))
        else:
            tgt = cr[1]
            opn = 20
        ang, L = aim(h, tgt)
        return dict(h=h, ang=ang, L=L, opn=opn, th=SMALL_TH, grip="#2a7de8", kind="small")
    if t < T_NTOSS:
        h = (n[0] - 104, n[1] - 10)
        if t < T_IDEA:
            ang, L, opn = -120 + 20 * seg(t, T_YANK, T_NSIT), 170, 60
            if t >= T_NSIT:
                ang = -100
        elif t < T_REACH0:
            p1 = eout(seg(t, T_EXT1 - 0.08, T_EXT1))
            p2 = eout(seg(t, T_EXT2 - 0.08, T_EXT2))
            ang = lerp(-100, -168, eio(seg(t, T_IDEA, T_EXT1 - 0.1)))
            L = 170 + 115 * p1 + 115 * p2
            opn = 60
        elif t < T_SNATCH:
            g = grumpo_state(t)
            px, py = g["plate"][0], g["plate"][1] - CRO_UP if g["plate"] else (300, 1650)
            a1, L1 = aim(h, (px, py))
            if a1 > 0:
                a1 -= 360
            p = eio(seg(t, T_REACH0, T_SNATCH - 0.06))
            ang = lerp(-168, a1, p)
            L = lerp(400, L1, p)
            opn = lerp(60, 110, p) if t < T_SNATCH - 0.06 else lerp(110, 18, seg(t, T_SNATCH - 0.06, T_SNATCH))
        else:
            g = grumpo_state(T_SNATCH - 0.01)
            px, py = g["plate"][0], g["plate"][1] - CRO_UP
            a1, L1 = aim(h, (px, py))
            if a1 < 0:
                a1 += 360
            p = eio(seg(t, T_SNATCH, T_FLICK))
            ang = lerp(a1, 210, p)
            L = lerp(L1, 330, p)
            opn = 18 if t < T_FLICK else 70
            if t >= T_FLICK:
                ang = 210 + 20 * eout(seg(t, T_FLICK, T_FLICK + 0.2))
        return dict(h=h, ang=ang, L=L, opn=opn, th=SMALL_TH, grip="#2a7de8", kind="tele")
    if t >= T_GIN0:
        # GIANT tongs, hinge at raised hands
        h = (n[0] - 96, n[1] - 150)
        L = 560.0
        if t < T_CLAMP3:
            ang = 181.0
            opn = lerp(90, 430, eio(seg(t, T_GIN1 - 0.1, T_JUMP0 + 0.15))) if t < T_CLAMP3 - 0.06 else lerp(430, 300, seg(t, T_CLAMP3 - 0.06, T_CLAMP3))
        elif t < T_FLING1:
            p = eio(seg(t, T_CLAMP3 + 0.05, T_RAISE1))
            ang = lerp(181, 198, p)
            if t >= T_RAISE1:
                ang = lerp(198, 222, ein(seg(t, T_RAISE1, T_FLING1)))
            opn = 300
        elif t < T_TDROP0:
            ang = lerp(222, 214, eout(seg(t, T_FLING1, T_FLING1 + 0.3)))
            opn = lerp(300, 430, eout(seg(t, T_FLING1, T_FLING1 + 0.1)))
        else:
            p = ein(seg(t, T_TDROP0, T_TDROP1))
            ang = lerp(214, 182, p)
            h = (lerp(h[0], 1010, p), lerp(h[1], FY - 34, p))
            opn = lerp(430, 120, p)
            if t >= T_TDROP1:
                k = t - T_TDROP1
                ang = 182 + 2 * math.sin(k * 30) * math.exp(-k * 8)
                h = (1010.0, FY - 34)
        return dict(h=h, ang=ang, L=L, opn=opn, th=GIANT_TH, grip="#ffb21a", kind="giant")
    return None


def nibbo_pos(t):
    x, y = NX0, NY0
    if t < T_CLAMP:
        x = NX0 + 10 - 18 * eout(seg(t, 0, T_CLAMP))
    elif t < T_YANK:
        x = NX0 - 4 + tug_off(t) * 0.35
    elif t < T_NUP0:
        p = seg(t, T_YANK, T_NSIT)
        x, y = arc(eout(p), (NX0 - 4 + tug_off(T_YANK) * 0.35, NY0), (NX0 + 50, NY0 + 6), 60)
    elif t < T_NUP1:
        x, y = arc(eio(seg(t, T_NUP0, T_NUP1)), (NX0 + 50, NY0 + 6), (NX0, NY0), 70)
    if T_REACH0 <= t < T_SNATCH + 0.3:
        x = NX0 - 22 * eio(seg(t, T_REACH0, T_SNATCH)) + 22 * eio(seg(t, T_SNATCH, T_SNATCH + 0.3))
    if T_NPICK0 <= t < T_NPICK1:
        x = NX0 - 40 * eio(seg(t, T_NPICK0, T_NPICK1 - 0.1))
    if T_NPICK1 <= t:
        # dance to NXD in three hops
        x = NX0 - 40
        y = NY0
        stops = [NX0 - 40, NX0 - 5, NXD - 30, NXD]
        for k, th in enumerate(NHOPS):
            if t >= th:
                p = seg(t, th, th + 0.32)
                x = lerp(stops[k], stops[k + 1], p)
                y = NY0 - 50 * math.sin(math.pi * p)
        if t >= NHOPS[-1] + 0.32:
            x = NXD
            y = NY0
    if T_HIDE0 <= t < T_NHOP0:
        k = seg(t, T_HIDE0, T_HIDE1) * (1 - seg(t, T_CLACK1 + 0.05, T_SHOW))
        x = NXD + 18 * k
    if T_NHOP0 <= t < T_CLAMP2:
        p = eout(seg(t, T_NHOP0, T_CLAMP2))
        y = NY0 - 108 * p
    if T_CLAMP2 <= t < T_DROPN:
        g = grumpo_state(t)
        tc = g["tong"]
        c, _, _ = tips(tc["h"], tc["ang"], tc["L"] - 30, 0)
        x, y = c
    if T_DROPN <= t < T_NSLAM0:
        tc = g_big_tong(T_DROPN - 0.01, grumpo_state(T_DROPN - 0.01))
        c, _, _ = tips(tc["h"], tc["ang"], tc["L"] - 30, 0)
        p = ein(seg(t, T_DROPN, T_NFLOOR))
        x, y = lerp(c[0], 870, p), lerp(c[1], NY0, p)
    if T_NSLAM0 <= t < T_NEXIT0:
        p = eio(seg(t, T_NSLAM0, T_NSLAM))
        x, y = lerp(870, 820, p), NY0 - 30 * math.sin(math.pi * p)
    if T_NEXIT0 <= t < T_GIN0:
        p = seg(t, T_NEXIT0, T_NEXIT1)
        x = lerp(820, 1260, ein(p))
        y = NY0 - 60 * abs(math.sin(p * math.pi * 2))
    if T_GIN0 <= t < T_NWALK0:
        p = eout(seg(t, T_GIN0, T_GIN1))
        x = lerp(1420, NXD, p)
        y = NY0 - 14 * abs(math.sin(t * 16)) * (1 - p)
    if t >= T_NWALK0:
        p = seg(t, T_NWALK0, T_NWALK1)
        x = lerp(NXD, 785, eio(p))
        y = NY0 - 40 * math.sin(math.pi * p)
    return x, y


def nibbo_state(t):
    n = N0()
    n["x"], n["y"] = nibbo_pos(t)
    nx, ny = n["x"], n["y"]
    if t < T_YANK:
        n["face"] = "frown" if t < T_CLAMP else "strain"
        n["rot"] = -9 * eout(seg(t, 0, T_CLAMP)) if t < T_CLAMP else 7 + 3 * math.sin(t * 11)
        if t >= T_CLAMP:
            n["sx"], n["sy"] = 1.05, 0.96
        n["tong"] = n_tong(t)
        n["hl"] = n["tong"]["h"]
    elif t < T_NUP1:
        n["tong"] = n_tong(t)
        n["hl"] = n["tong"]["h"]
        if t < T_NSIT:
            n["face"] = "gasp"
            n["rot"] = 25 * math.sin(seg(t, T_YANK, T_NSIT) * math.pi * 0.5)
        else:
            n["face"] = "frown" if t < T_NUP0 else "hmph"
            q = squash(t, T_NSIT, 0.3, 0.3)
            n["sx"], n["sy"] = q
            n["rot"] = 20 * (1 - seg(t, T_NSIT, T_NUP0))
    elif t < T_NTOSS:
        n["tong"] = n_tong(t)
        n["hl"] = n["tong"]["h"]
        if t < T_IDEA:
            n["face"] = "hmph"
        elif t < T_SNATCH:
            n["face"], n["look"] = "sly", (-1, 0.2)
            if T_REACH0 <= t:
                n["rot"] = -6 * math.sin((t - T_REACH0) * 9)
        else:
            n["face"] = "tongue" if t >= T_FLICK else "sly"
    elif t < T_NPICK0:
        n["face"] = "joy" if False else None
        n["ex"] = "joy"
        p = seg(t, T_NTOSS, T_NPICK0)
        n["hl"] = (nx - lerp(104, 30, p), ny - lerp(10, 150, p))
    elif t < T_NSEE:
        n["face"], n["ex"] = None, "joy"
        if t < T_NPICK1:
            p = seg(t, T_NPICK0, T_NPICK1)
            if p < 0.5:
                n["hl"] = lp2((nx - 100, ny), (NP_T[0], NP_T[1] + 8), eout(p / 0.5))
            else:
                n["hl"] = lp2((NP_T[0], NP_T[1] + 8), (nx - 10, ny - 165), eio((p - 0.5) / 0.5))
                n["plate"] = (n["hl"][0], n["hl"][1] - 8, 0.0)
        else:
            sway = 8 * math.sin(t * 9)
            n["hl"] = (nx - 10 + sway, ny - 165)
            n["plate"] = (n["hl"][0], n["hl"][1] - 8, sway * 0.6)
            n["rot"] = 6 * math.sin(t * 9)
    elif t < T_CLAMP2:
        if t < T_HIDE0:
            n["face"], n["look"] = "gasp", (-1, -0.2)
            n["hl"] = (nx - 10, ny - 165)
            n["plate"] = (n["hl"][0], n["hl"][1] - 8, 0.0)
        elif t < T_SHOW:
            p = eio(seg(t, T_HIDE0, T_HIDE1))
            n["face"], n["look"] = ("sly", (-1, 0)) if t >= T_CLACK1 else ("gasp", (-1, 0))
            n["hl"] = lp2((nx - 10, ny - 165), (nx + 40, ny + 10), p)
            n["plate"] = (n["hl"][0], n["hl"][1] - 8, -20 * p)
            n["plate_back"] = p > 0.3
            n["rot"] = 8 * p
        else:
            p = eio(seg(t, T_SHOW, T_NHOP0))
            n["face"] = "tongue"
            n["hl"] = lp2((nx + 40, ny + 10), (nx - 10, ny - 165), p)
            n["plate"] = (n["hl"][0], n["hl"][1] - 8, -20 * (1 - p))
            n["plate_back"] = p < 0.4
            if t >= T_NHOP0:
                n["face"] = "tongue"
    elif t < T_DROPN:
        n["face"] = "squashed"
        q = seg(t, T_CLAMP2, T_CLAMP2 + 0.08)
        n["sx"], n["sy"] = lerp(1, 1.12, q), lerp(1, 0.8, q)
        if t >= T_LIFT1:
            n["sx"] += 0.04 * math.sin(t * 40)
        n["rot"] = -10 * seg(t, T_CLAMP2, T_LIFT1)
        n["hl"] = (nx - 10, ny - 150 + 10 * math.sin(t * 30) * seg(t, T_LIFT1, T_LIFT1 + 0.05))
        tilt = -55 * eio(seg(t, T_TILT, T_TILT + 0.15))
        n["plate"] = (n["hl"][0], n["hl"][1] - 8, tilt)
    elif t < T_NSLAM0:
        if t < T_NFLOOR:
            n["face"] = "gasp"
            n["hl"] = (nx - 10, ny - 150)
        else:
            q = squash(t, T_NFLOOR, 0.3, 0.3)
            n["sx"], n["sy"] = q
            n["ex"], n["face"] = ("dizzy", None) if t < T_NREC else ("none", "hmph")
            n["hl"] = (nx + 20, ny - 120) if t < T_NFLOOR + 0.1 else (nx - 70, ny + 40)
        n["plate"] = (n["hl"][0], n["hl"][1] - 8, -55 * (1 - seg(t, T_NFLOOR, T_NFLOOR + 0.2)))
    elif t < T_NEXIT0:
        n["face"], n["look"] = "frown", (-1, -0.3)
        p = seg(t, T_NSLAM0, T_NSLAM)
        hp = arc(eio(p), (nx - 70, ny + 30), (NP_T[0], NP_T[1] + 8), 140)
        n["hl"] = hp
        if t < T_NSLAM:
            n["plate"] = (hp[0], hp[1] - 8, 0.0)
    elif t < T_GIN0:
        n["face"] = "hmph"
        n["gone"] = t > T_NEXIT1
    elif t < T_NWALK0:
        n["tong"] = n_tong(t)
        h = n["tong"]["h"]
        n["hl"] = h
        n["hr"] = (h[0] + 70, h[1] + 30)
        if t < T_CLAMP3:
            n["face"] = "strain" if t < T_GIN1 else "sly"
            n["look"] = (-1, -0.4)
        elif t < T_FLING1:
            n["face"] = "strain"
        else:
            n["face"], n["look"] = "sly", (-1, -0.3)
        if t >= T_TDROP0:
            n["face"] = "gasp" if t < T_TDROP1 else "tongue"
            n["hl"] = (nx - 80, ny - 60) if t < T_TDROP1 else None
            n["hr"] = None
    else:
        n["tong"] = n_tong(t)
        if t < T_NTAKE:
            n["ex"], n["face"] = "joy", None
            n["hl"] = lp2((nx - 70, ny + 20), (NP_T[0] + 20, NP_T[1] - 4), eout(seg(t, T_NWALK1 - 0.1, T_NTAKE)))
        else:
            # eating
            mouth = (nx - 34, ny + 34)
            n["hl"] = lp2((NP_T[0] + 20, NP_T[1] - 4), mouth, eio(seg(t, T_NTAKE, T_NTAKE + 0.2)))
            n["face"] = "chew"
            for tb in BITES:
                if tb - 0.12 <= t < tb + 0.05:
                    n["hl"] = (mouth[0] + 16, mouth[1] - 6)
                    n["face"] = "gasp"
            if t >= BITES[-1] + 0.5:
                n["face"] = "joy_f"
                n["hl"] = (nx - 50, ny + 30)
            if t >= T_NLOOK:
                n["face"], n["look"] = "sly", (-1, 0.3)
            if t >= T_WINK:
                n["face"] = "wink"
        if n["face"] == "joy_f":
            n["face"] = None
            n["ex"] = "joy"
    return n


# ---------------------------------------------------------------- plates on the table / floor
def g_plate_world(t, g):
    """where Grumpo's plate is drawn when NOT in his hand."""
    if g["plate"] is not None:
        return None
    if t < T_GPICK1:
        return (GP_T[0], GP_T[1], 0.0, False, 1.0)
    if T_SLAM <= t < T_GPICK3 + 0.15:
        q = squash(t, T_SLAM, 0.2, 0.3)
        return (GP_T[0], GP_T[1], 0.0, True, 1.0)
    if t >= T_JUMP0:
        x0, y0 = GX0 + 115, GY0 + 2
        if t < T_JUMP0 + 0.35:
            p = ein(seg(t, T_JUMP0, T_JUMP0 + 0.35))
            return (lerp(x0, 330, p), lerp(y0, FY - 8, p), 200 * p, True, 1.0)
        k = t - T_JUMP0 - 0.35
        wob = math.exp(-k * 2.2)
        return (330.0, FY - 8, 14 * math.sin(k * 26) * wob, True, 1.0)
    return None


def n_plate_world(t, n):
    if n["plate"] is not None:
        return None
    if t < T_NPICK0 + 0.13:
        return (NP_T[0], NP_T[1], 0.0)
    if t >= T_NSLAM:
        return (NP_T[0], NP_T[1], 0.0)
    return None


# ---------------------------------------------------------------- world
def window_svg(x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    o = [f'<rect x="{x0-20}" y="{y0-20}" width="{w+40}" height="{h+40}" rx="12" fill="#ffffff" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="url(#morning)" stroke="{OL}" stroke-width="5"/>',
         f'<circle cx="{x0+w*0.7}" cy="{y0+h*0.3}" r="110" fill="url(#sunwin)"/><circle cx="{x0+w*0.7}" cy="{y0+h*0.3}" r="34" fill="#fffbe6"/>',
         f'<path d="M{x0} {y1-70} Q {x0+w*0.3} {y1-120} {x0+w*0.6} {y1-80} T {x1} {y1-90} V{y1} H{x0}Z" fill="#9fd39a"/>',
         f'<path d="M{x0} {y1-30} H{x1} V{y1} H{x0}Z" fill="#7cbf74"/>']
    for k, (bx, bh) in enumerate([(30, 130), (80, 90), (150, 160), (200, 110)]):
        o.append(f'<rect x="{x0+bx}" y="{y1-30-bh}" width="40" height="{bh}" fill="#c8d8ea" stroke="#9ab0c8" stroke-width="3"/>')
    mx = (x0 + x1) / 2
    o.append(f'<path d="M{mx} {y0} V{y1} M{x0} {y0+h*0.45} H{x1}" stroke="#ffffff" stroke-width="14"/>')
    o.append(f'<path d="M{x0+16} {y0+40} l50 -30 M{x0+16} {y0+76} l84 -56" stroke="#ffffff" stroke-width="7" opacity="0.35" stroke-linecap="round"/>')
    # curtains
    for side, cx in ((-1, x0 - 30), (1, x1 + 30)):
        o.append(f'<path d="M{cx-34} {y0-40} Q {cx + side*10} {y0+h*0.5} {cx-30} {y1+30} H{cx+30} Q {cx + side*30} {y0+h*0.5} {cx+34} {y0-40}Z" fill="#e65a52" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M{cx} {y0-30} Q {cx+side*20} {y0+h*0.5} {cx} {y1+20}" fill="none" stroke="#b8403a" stroke-width="5"/>')
    o.append(f'<rect x="{x0-90}" y="{y0-56}" width="{w+180}" height="16" rx="8" fill="#8a5428" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def clock_svg(x, y, t):
    o = [f'<circle cx="{x}" cy="{y}" r="62" fill="#ffffff" stroke="{OL}" stroke-width="8"/>',
         f'<circle cx="{x}" cy="{y}" r="62" fill="none" stroke="#c2464f" stroke-width="5" opacity="0.6"/>']
    for k in range(12):
        a = math.radians(k * 30)
        r0 = 46 if k % 3 else 40
        o.append(f'<line x1="{x + r0*math.sin(a):.1f}" y1="{y - r0*math.cos(a):.1f}" x2="{x + 54*math.sin(a):.1f}" y2="{y - 54*math.cos(a):.1f}" stroke="{OL}" stroke-width="{6 if k % 3 == 0 else 3}"/>')
    # 9:59 -> minute hand creeps to 10:00 at the end
    mm = 59 + seg(t, 16.0, 17.3)
    am = math.radians(mm * 6)
    ah = math.radians((9 + mm / 60) * 30)
    o.append(f'<line x1="{x}" y1="{y}" x2="{x + 28*math.sin(ah):.1f}" y2="{y - 28*math.cos(ah):.1f}" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
             f'<line x1="{x}" y1="{y}" x2="{x + 46*math.sin(am):.1f}" y2="{y - 46*math.cos(am):.1f}" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
             f'<circle cx="{x}" cy="{y}" r="7" fill="#c2464f" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def chafing(x, y, lid=1, crumbs_seed=0):
    rnd = random.Random(crumbs_seed)
    cr = "".join(f'<circle cx="{x + rnd.uniform(-44, 44):.1f}" cy="{y - 30 + rnd.uniform(-2, 4):.1f}" r="{rnd.uniform(2.5, 4.5):.1f}" fill="#c98a3a"/>' for _ in range(5))
    return (f'<path d="M{x-74} {y-36} Q {x} {y-160} {x+74} {y-36}Z" transform="rotate({-28*lid} {x-74} {y-36})" fill="url(#steel)" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y-36}" rx="76" ry="12" fill="#5d6672" stroke="{OL}" stroke-width="5"/>' + cr +
            f'<path d="M{x-78} {y-36} h156 l-10 34 h-136z" fill="url(#steel)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-50} {y-2} l-8 34 M{x+50} {y-2} l8 34" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="{x}" cy="{y+8}" rx="16" ry="6" fill="#4a5ad8" opacity="0.6"/>')


def world_back(t):
    o = [f'<rect x="-900" y="-400" width="3000" height="2200" fill="url(#wallstripe)"/>']
    # crown molding / picture rail
    o.append(f'<rect x="-900" y="760" width="3000" height="14" fill="#d9b070" stroke="{OL}" stroke-width="4"/>')
    o.append(window_svg(70, 840, 330, 1110))
    o.append(clock_svg(905, 980, t))
    # framed picture with a coffee cup icon
    o.append(f'<rect x="680" y="920" width="130" height="100" rx="8" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="692" y="932" width="106" height="76" fill="#fbe6c8"/>'
             f'<path d="M720 960 h44 v26 q0 14 -14 14 h-16 q-14 0 -14 -14z" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M764 968 q14 0 14 10 q0 10 -14 10" fill="none" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M732 952 q-6 -8 0 -14 M746 952 q-6 -8 0 -14" fill="none" stroke="#c98a3a" stroke-width="4" stroke-linecap="round"/>')
    # back counter with empty chafing dishes
    o.append(f'<rect x="-900" y="1392" width="3000" height="30" fill="#e9d2a6" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-900" y="1420" width="3000" height="{FY-1420}" fill="#b5784a" stroke="{OL}" stroke-width="5"/>')
    for x in range(-900, 2100, 160):
        o.append(f'<rect x="{x+16}" y="1440" width="128" height="{FY-1460}" rx="8" fill="#a76a3e" stroke="#7a4a28" stroke-width="4"/>')
    for k, x in enumerate((60, 250, 830, 1020)):
        o.append(chafing(x, 1392, 1, k + 3))
    # juice dispenser (empty) far right
    o.append(f'<rect x="1100" y="1250" width="90" height="130" rx="14" fill="#dff3ff" fill-opacity="0.7" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="1104" y="1356" width="82" height="20" rx="6" fill="#ffb84a" opacity="0.8"/><rect x="1132" y="1380" width="26" height="12" fill="{OL}"/>')
    # floor
    o.append(f'<rect x="-900" y="{FY}" width="3000" height="900" fill="url(#tiles)"/>')
    o.append(f'<rect x="-900" y="{FY-8}" width="3000" height="16" fill="#8a5a34" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def lamp_back(t, power):
    x = BASK[0]
    sw = 0.0
    for t0, a in ((T_FLING1, 6), (T_BASKET, 9), (T_WIG0, 4)):
        k = t - t0
        if k >= 0:
            sw += a * math.sin(k * 7) * math.exp(-k * 2.0)
    o = [f'<g transform="rotate({sw:.2f} {x} 700)">',
         f'<path d="M{x} 700 V{LAMP_Y}" stroke="{OL}" stroke-width="7"/>',
         f'<path d="M{x-36} {LAMP_Y+8} Q {x} {LAMP_Y-30} {x+36} {LAMP_Y+8} L{x+74} {LAMP_Y+78} Q {x} {LAMP_Y+96} {x-74} {LAMP_Y+78}Z" fill="#d06a3a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>',
         f'<path d="M{x-26} {LAMP_Y+12} Q {x-46} {LAMP_Y+46} {x-58} {LAMP_Y+70}" fill="none" stroke="#f2a06a" stroke-width="7" stroke-linecap="round"/>',
         f'<ellipse cx="{x}" cy="{LAMP_Y+82}" rx="40" ry="13" fill="{mix_hex("#ffd27a", "#ffffff", power)}" stroke="{OL}" stroke-width="4"/>',
         '</g>']
    return "".join(o)


def lamp_glow(t, power):
    x = BASK[0]
    a = 0.55 + 0.45 * power + 0.06 * math.sin(t * 13)
    return (f'<path d="M{x-60} {LAMP_Y+84} L{x+60} {LAMP_Y+84} L{x+150} {TT+4} L{x-150} {TT+4}Z" fill="url(#heatcone)" opacity="{a:.2f}"/>'
            f'<ellipse cx="{x}" cy="{LAMP_Y+86}" rx="{110 + 40*power:.0f}" ry="{60 + 20*power:.0f}" fill="url(#bulbglow)" opacity="{0.6 + 0.4*power:.2f}"/>')


def table_svg(t):
    o = []
    o.append(shadow(540, FY + 4, 260, 1.0))
    # skirt
    o.append(f'<path d="M{TX0} {TT+12} H{TX1} L{TX1+8} {FY-6} H{TX0-8}Z" fill="#fbfaf6" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    for x in range(int(TX0) + 30, int(TX1), 38):
        o.append(f'<path d="M{x} {TT+60} V{FY-10}" stroke="#e3e0d6" stroke-width="6"/>')
    # valance with scallops
    sc = "".join(f"q19 26 38 0 " for _ in range(int((TX1 - TX0) / 38)))
    o.append(f'<path d="M{TX0} {TT+12} H{TX1} V{TT+40} H{TX1} M{TX0} {TT+40} {sc}" fill="none"/>')
    o.append(f'<path d="M{TX0} {TT+12} H{TX1} V{TT+38} ' + "".join(f"Q {TX1 - 19 - 38*k} {TT+66} {TX1 - 38*(k+1)} {TT+38} " for k in range(10)) +
             f'Z" fill="#c2464f" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M{TX0+6} {TT+20} H{TX1-6}" stroke="#e87a80" stroke-width="5" opacity="0.8"/>')
    # top
    o.append(f'<rect x="{TX0-14}" y="{TT-8}" width="{TX1-TX0+28}" height="22" rx="10" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M{TX0} {TT-1} H{TX1}" stroke="#eef2f8" stroke-width="5"/>')
    return "".join(o)


def basket_back(t, wob=0.0):
    x, y = BASK
    return (f'<g transform="rotate({wob:.2f} {x} {y})">'
            f'<ellipse cx="{x}" cy="{y-56}" rx="88" ry="16" fill="#8a5420" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x-70} {y-60} L{x-96} {y-96} L{x-50} {y-66}Z M{x+66} {y-62} L{x+98} {y-90} L{x+54} {y-66}Z" fill="url(#gingham)" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')


def basket_front(t, wob=0.0):
    x, y = BASK
    return (f'<g transform="rotate({wob:.2f} {x} {y})">'
            f'<path d="M{x-88} {y-56} L{x-66} {y} H{x+66} L{x+88} {y-56} Q {x} {y-40} {x-88} {y-56}Z" fill="url(#weave)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x-90} {y-56} Q {x} {y-38} {x+90} {y-56}" fill="none" stroke="#c88a40" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{x-90} {y-56} Q {x} {y-38} {x+90} {y-56}" fill="none" stroke="{OL}" stroke-width="4" opacity="0.5"/>'
            f'<path d="M{x-60} {y-10} H{x+60}" stroke="#8a5420" stroke-width="5" opacity="0.6"/></g>')


# ---------------------------------------------------------------- character drawing
def draw_grumpo(ctx, g, t):
    o = []
    gx, gy = g["x"], g["y"]
    if not g["in_basket"] and gy > GY0 - 260:
        o.append(shadow(gx, FY + 4, 140, max(0.3, 1 - (GY0 - gy) / 400)))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, gx, gy, GS, ex, 0.0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(gx, gy, GS, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"], g["mouth"]))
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
    if ny > NY0 - 260:
        o.append(shadow(nx, FY + 4, 118, max(0.3, 1 - (NY0 - ny) / 400)))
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


def flying_small_tongs(t, t0, start, dirx, grip):
    if t < t0 or t > t0 + 0.6:
        return ""
    p = seg(t, t0, t0 + 0.6)
    x = start[0] + dirx * 700 * p
    y = start[1] - 520 * p + 600 * p * p
    return tongs((x, y), dirx * 900 * p, 170, 50, SMALL_TH, grip, "small")


# ---------------------------------------------------------------- camera
CK = [(0.0, (535, 1220, 1.34)), (0.4, (535, 1215, 1.37)), (2.2, (535, 1215, 1.38)), (2.55, (520, 1230, 1.36)),
      (3.1, (430, 1250, 1.46)), (4.3, (420, 1260, 1.50)), (4.7, (520, 1245, 1.36)), (5.25, (500, 1255, 1.38)),
      (5.6, (430, 1265, 1.48)), (6.1, (440, 1260, 1.46)), (6.6, (580, 1235, 1.30)), (7.4, (585, 1233, 1.27)),
      (9.4, (590, 1233, 1.27)), (9.9, (555, 1245, 1.30)), (10.6, (540, 1240, 1.32)), (11.1, (420, 1260, 1.48)),
      (11.9, (420, 1260, 1.50)), (12.25, (545, 1227, 1.27)), (13.4, (545, 1220, 1.27)), (14.2, (620, 1235, 1.33)),
      (15.1, (650, 1245, 1.42)), (17.0, (650, 1245, 1.46)), (18.4, (645, 1247, 1.48))]
SHAKES = [(T_CLAMP, 5, 0.15), (T_YANK, 7, 0.2), (T_NSIT, 6, 0.2), (T_BITE, 6, 0.2), (T_SLAM, 6, 0.15),
          (T_CLACK1, 5, 0.15), (T_CLAMP2, 8, 0.2), (T_NFLOOR, 8, 0.2), (T_NSLAM, 6, 0.15),
          (T_THUD1, 10, 0.22), (T_THUD2, 12, 0.25), (T_CLAMP3, 12, 0.25), (T_BASKET, 18, 0.4), (T_TDROP1, 14, 0.3)]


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


def counter_layer(t):
    steps = ((0.0, "x1", 1, T_CLAMP), (T_EXT2, "x2", 2, T_EXT2), (T_PULL1, "x4", 3, T_PULL1), (T_GIN1, "x8", 4, T_GIN1))
    cur = steps[0]
    for s in steps:
        if t >= s[0]:
            cur = s
    return counter(t, cur[1], "TONGS", cur[2], 4, bump_t=cur[3])


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g = grumpo_state(t)
    n = nibbo_state(t)
    power = seg(t, T_LAMP, T_LAMP + 0.1) * (1 - 0.3 * seg(t, T_LAMP + 0.4, T_LAMP + 1.0))
    if t >= T_DING:
        power = max(power, 1 - seg(t, T_DING, T_DING + 0.5) * 0.5)
    L = [world_back(t)]
    L.append(lamp_back(t, power))
    L.append(table_svg(t))
    wob = 0.0
    if T_BASKET <= t < T_BASKET + 0.5:
        wob = 5 * math.sin((t - T_BASKET) * 30) * (1 - seg(t, T_BASKET, T_BASKET + 0.5))
    if T_WIG0 <= t < T_WIG1:
        wob = 4 * math.sin((t - T_WIG0) * 22)
    L.append(basket_back(t, wob))
    # plates on the table
    gp = g_plate_world(t, g)
    if gp and gp[1] < FY - 20:
        L.append(plate(ctx, gp[0], gp[1], gp[2], gp[3]))
    np_ = n_plate_world(t, n)
    if np_:
        L.append(plate(ctx, np_[0], np_[1], np_[2], False))
    cr = croissant_state(t, g, n)
    cr_svg = croissant(cr["x"], cr["y"], cr["rot"], 1.25, cr["sx"], cr["bites"], cr["glow"]) if cr else ""
    # where the croissant sits in the layer stack
    on_table = cr is not None and ((t < T_CLAMP) or (T_CLAND <= t < T_GPICK1) or (T_NPLATE <= t < T_NPICK1) or (T_CLAND2 <= t < T_SWAP0 and g["plate"] is None)
                                   or (T_CLAND3 <= t < T_NTAKE))
    if t < T_CLAMP:
        L.append(cr_svg)
    if g["in_basket"]:
        L.append(draw_grumpo(ctx, g, t))
    L.append(basket_front(t, wob))
    if on_table and t >= T_CLAMP:
        L.append(cr_svg)
    L.append(lamp_glow(t, power))
    if t < T_CLAMP + 0.4:
        L.append(glint(BASK[0] + 30, TT - 80, seg(t, 0.0, 0.5), 0.8))
    # floor plate (dropped)
    if gp and gp[1] >= FY - 20:
        L.append(plate(ctx, gp[0], gp[1], gp[2], gp[3], 1.25, 0.9))

    # giant tongs lying on the floor are behind characters
    nt = n.get("tong")
    if nt and nt["kind"] == "giant" and t >= T_TDROP1:
        L.append(tongs(nt["h"], nt["ang"], nt["L"], nt["opn"], nt["th"], nt["grip"], "giant", 1.8))
        nt = None

    # Grumpo (standing)
    gt = g.get("tong")
    if gt and g["tong_layer"] == "back":
        L.append(tongs(gt["h"], gt["ang"], gt["L"], gt["opn"], gt["th"], gt["grip"], gt["kind"]))
    if not g["in_basket"] and not (T_CLAMP3 <= t < T_BASKET):
        L.append(draw_grumpo(ctx, g, t))
    # Nibbo
    if not n["gone"]:
        if n["plate"] is not None and n["plate_back"]:
            L.append(plate(ctx, n["plate"][0], n["plate"][1], n["plate"][2], False))
            if cr and T_NPICK1 <= t < T_SLIDE:
                L.append(cr_svg)
        L.append(draw_nibbo(ctx, n, t))

    # tongs + arms + held items
    held_g = ""
    if g["plate"] is not None:
        held_g += plate(ctx, g["plate"][0], g["plate"][1], g["plate"][2], g["plate"][3])
    if gt and g["tong_layer"] != "back":
        L.append(tongs(gt["h"], gt["ang"], gt["L"], gt["opn"], gt["th"], gt["grip"], gt["kind"]))
    in_air_g = T_CLAMP3 <= t < T_BASKET
    if in_air_g:
        L.append(draw_grumpo(ctx, g, t))
    L.append(draw_g_arms(g, held_g))
    held_n = ""
    if n["plate"] is not None and not n["plate_back"]:
        held_n += plate(ctx, n["plate"][0], n["plate"][1], n["plate"][2], False)
    if nt:
        L.append(tongs(nt["h"], nt["ang"], nt["L"], nt["opn"], nt["th"], nt["grip"], nt["kind"],
                       1.8 if nt["kind"] == "giant" else 1.0))
    if not n["gone"]:
        L.append(draw_n_arms(n, held_n))
    if cr and not on_table and t >= T_CLAMP and not (n["plate_back"] and T_NPICK1 <= t < T_SLIDE):
        L.append(cr_svg)

    # thrown tongs
    L.append(flying_small_tongs(t, T_GTOSS + 0.1, (GX0 + 60, GY0 - 150), -1, "#2b2b35"))
    L.append(flying_small_tongs(t, T_NTOSS + 0.05, (NX0 - 40, NY0 - 150), 1, "#2a7de8"))

    # ---------------- FX
    FX = []
    FX.append(impact(BASK[0] - 60, TT - 60, seg(t, T_CLAMP, T_CLAMP + 0.18), "#ffffff"))
    FX.append(impact(BASK[0] + 60, TT - 60, seg(t, T_CLAMP, T_CLAMP + 0.18), "#ffffff"))
    if T_CLAMP + 0.2 <= t < T_YANK:
        FX.append(sweat(GX0 - 70, GY0 - 120, ((t - 0.5) * 2.5) % 1))
        FX.append(sweat(NX0 + 60, NY0 - 110, ((t - 0.8) * 2.5) % 1))
    FX.append(crumbs(BASK[0] + 70, TT - 80, seg(t, T_YANK, T_YANK + 0.7), 6, 3))
    FX.append(impact(BASK[0] + 90, TT - 80, seg(t, T_YANK, T_YANK + 0.2), "#fff6a8"))
    if T_YANK <= t < T_CLAND:
        c = croissant_state(t, g, n)
        FX.append(speed_lines(c["x"] + 50, c["y"] + 20, 200, 0.7))
    FX.append(glint(GP_T[0] + 20, GP_T[1] - 50, seg(t, T_CLAND, T_CLAND + 0.45), 0.8))
    FX.append(dust(NX0 + 50, FY - 6, seg(t, T_NSIT, T_NSIT + 0.35), 0.6))
    if T_SNIFF0 <= t < T_SNATCH:
        FX.append(aroma(GP_T[0] if t < T_GPICK1 else g["plate"][0], (GP_T[1] - 30) if t < T_GPICK1 else g["plate"][1] - 30, t, 0.9))
    FX.append(symbol(NX0 + 10, NY0 - 170, "!", seg(t, T_IDEA, T_IDEA + 0.5), "#ffb020"))
    if T_REACH0 <= t < T_SNATCH:
        tc = n["tong"]
        if tc:
            c, _, _ = tips(tc["h"], tc["ang"], tc["L"], 0)
    FX.append(impact(g["x"] + 74, g["y"] + 66, seg(t, T_BITE, T_BITE + 0.2), "#ffffff"))
    for tc_ in (T_BITE + 0.02, T_CHEW1, T_CHEW2):
        FX.append(crumbs(g["x"] + 80, g["y"] + 70, seg(t, tc_, tc_ + 0.5), 4, int(tc_ * 10)).replace("#f2b04a", "#eef2f8").replace("#a8601a", "#9aa4b0"))
    FX.append(symbol(g["x"] + 10, g["y"] - 170, "?", seg(t, T_GEYES, T_GEYES + 0.5), "#3c9cf0"))
    FX.append(symbol(g["x"] + 10, g["y"] - 170, "!", seg(t, T_GANGRY, T_GANGRY + 0.4), "#d62d20"))
    FX.append(impact(GP_T[0], GP_T[1] - 10, seg(t, T_SLAM, T_SLAM + 0.18), "#fff6a8"))
    FX.append(symbol(NXD, NY0 - 330, "!", seg(t, T_NSEE, T_NSEE + 0.4), "#d62d20"))
    FX.append(clack_lines(NXD, 1425, seg(t, T_CLACK1, T_CLACK1 + 0.3)))
    FX.append(impact(NXD, 1500, seg(t, T_CLAMP2, T_CLAMP2 + 0.2), "#ffffff"))
    if T_LIFT1 <= t < T_DROPN:
        FX.append(sweat(n["x"] + 60, n["y"] - 90, ((t - T_LIFT1) * 3) % 1))
    FX.append(dust(870, FY - 6, seg(t, T_NFLOOR, T_NFLOOR + 0.35), 0.6))
    if T_NFLOOR <= t < T_NREC:
        FX.append(stars_ring(n["x"], n["y"] - 120, t, 56))
    FX.append(glint(GP_T[0] + 10, GP_T[1] - 50, seg(t, T_CLAND2, T_CLAND2 + 0.45), 0.8))
    FX.append(impact(NP_T[0], NP_T[1] - 10, seg(t, T_NSLAM, T_NSLAM + 0.18), "#fff6a8"))
    FX.append(symbol(g["x"] + 10, g["y"] - 175, "?", seg(t, T_THUD2, T_THUD2 + 0.45), "#3c9cf0"))
    FX.append(symbol(g["x"] - 10, g["y"] - 180, "!", seg(t, T_GSHOCK, T_GSHOCK + 0.45), "#d62d20"))
    if T_JUMP0 <= t < T_CLAMP3:
        FX.append(speed_lines(g["x"], g["y"] + 140, 90 + 180, 0.8))
    if T_GIN0 <= t < T_GIN1:
        FX.append(speed_lines(n["x"] + 140, n["y"] - 40, 180, 0.8))
    FX.append(impact(g["x"] if T_CLAMP3 <= t < T_FLING1 else 260, 1450, seg(t, T_CLAMP3, T_CLAMP3 + 0.22), "#ffffff"))
    if T_CLAMP3 + 0.1 <= t < T_FLING1:
        FX.append(sweat(g["x"] - 90, g["y"] - 100, ((t - T_CLAMP3) * 3) % 1))
    FX.append(glint(g["hl"][0] if g["hl"] else 0, (g["hl"][1] - 30) if g["hl"] else 0, seg(t, T_POP, T_POP + 0.3), 0.7))
    if T_FLING1 <= t < T_BASKET:
        FX.append(speed_lines(g["x"] - 100, g["y"] - 40, 20, 0.8))
    FX.append(glint(NP_T[0] + 10, NP_T[1] - 50, seg(t, T_CLAND3, T_CLAND3 + 0.45), 0.9))
    FX.append(impact(BASK[0], TT - 90, seg(t, T_BASKET, T_BASKET + 0.25), "#fff6a8"))
    FX.append(dust(BASK[0], TT - 10, seg(t, T_BASKET, T_BASKET + 0.4), 0.7))
    if T_BASKET <= t < T_BASKET + 0.7:
        FX.append(stars_ring(BASK[0], TT - 190, t, 64))
    FX.append(dust(NX0 + 10, FY - 6, seg(t, T_TDROP1, T_TDROP1 + 0.45), 1.3))
    for k, tb in enumerate(BITES):
        FX.append(crumbs(n["x"] - 40, n["y"] + 20, seg(t, tb, tb + 0.7), 6, 10 + k))
    if t >= T_LAMP + 0.3:
        for k in range(2):
            ph = ((t - T_LAMP) * 1.4 + k * 0.5) % 1
            FX.append(sweat(BASK[0] - 110 + k * 210, TT - 150, ph))
    FX.append(symbol(BASK[0], TT - 250, "!", seg(t, T_LAMP, T_LAMP + 0.4), "#ffb020"))
    if t >= T_DING:
        for k in range(4):
            FX.append(glint(BASK[0] - 120 + k * 80, TT - 180 - 40 * (k % 2), seg(t, T_DING + 0.06 * k, T_DING + 0.5 + 0.06 * k), 0.6))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Last croissant left:", "TONG WAR!"), counter_layer(t))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.8, 1.1); sfx(0.02, "whoosh", 0.6, 1.4)
    sfx(T_CLAMP, "clack", 1.0, 1.0); sfx(T_CLAMP + 0.02, "clack", 0.9, 1.25)
    sfx(T_CLAMP + 0.05, "alert", 0.4, 1.2)
    sfx(0.6, "stretch", 0.7, 1.0); sfx(1.3, "stretch", 0.7, 1.15)
    sfx(0.7, "strain", 0.6, 1.0); sfx(1.0, "strain", 0.5, 1.5)
    sfx(1.7, "grumble", 0.5, 1.0); sfx(1.9, "strain", 0.5, 1.6)
    sfx(T_YANK, "snap", 1.0, 1.0); sfx(T_YANK, "whoosh", 0.9, 0.9)
    sfx(T_YANK + 0.03, "crunch", 0.4, 1.4)
    sfx(T_YANK + 0.05, "yelp", 0.6, 1.5)
    sfx(T_NSIT, "thud", 0.8, 1.2); sfx(T_NSIT, "squish", 0.4, 1.4)
    sfx(T_CLAND, "plop", 0.8, 1.0); sfx(T_CLAND + 0.02, "ding", 0.5, 1.3); sfx(T_CLAND + 0.05, "shine", 0.5, 1.2)
    sfx(T_GTOSS + 0.1, "whoosh", 0.6, 1.3); sfx(T_GTOSS + 0.6, "clatter", 0.5, 1.2)
    sfx(T_NUP0, "hop", 0.5, 1.4)
    sfx(T_RUB0, "shaker", 0.5, 1.4); sfx(T_RUB0 + 0.1, "laugh", 0.35, 0.8)
    sfx(T_SNIFF0, "inhale", 0.8, 1.0)
    sfx(T_IDEA, "ding", 0.5, 1.6)
    sfx(T_GPICK1, "tap", 0.5, 1.0)
    sfx(T_EXT1, "zip", 0.8, 1.2); sfx(T_EXT1, "click", 0.7, 1.0)
    sfx(T_EXT2, "zip", 0.8, 1.4); sfx(T_EXT2, "click", 0.7, 1.2)
    sfx(T_OPEN0 + 0.1, "slide_down", 0.3, 0.7)
    sfx(T_REACH0, "sneak", 0.7, 1.2)
    sfx(T_SNATCH, "clack", 0.9, 1.4); sfx(T_SNATCH + 0.02, "zip", 0.6, 1.6)
    sfx(T_BITE, "chomp", 1.0, 0.9); sfx(T_BITE + 0.02, "crunch", 1.0, 1.0)
    sfx(T_CHEW1, "crunch", 0.7, 1.15); sfx(T_CHEW2, "crunch", 0.6, 1.3)
    sfx(T_FLICK, "boing", 0.5, 1.6)
    sfx(T_NPLATE, "plop", 0.7, 1.2); sfx(T_NPLATE + 0.03, "ding", 0.4, 1.5)
    sfx(T_NTOSS + 0.05, "whoosh", 0.5, 1.6); sfx(T_NTOSS + 0.55, "clatter", 0.4, 1.4)
    sfx(T_GEYES, "blip", 0.5, 1.0)
    sfx(T_GANGRY, "alert", 0.5, 0.9); sfx(T_GANGRY + 0.05, "grumble", 0.7, 0.9)
    sfx(T_SLAM, "tray", 0.9, 0.9)
    sfx(T_NPICK1, "laugh", 0.5, 1.5)
    for k, th in enumerate(NHOPS):
        sfx(th, "hop", 0.6, 1.3 + 0.08 * k); sfx(th + 0.3, "tap", 0.4, 1.4)
    sfx(T_PULL0, "metal_crash", 0.25, 1.6); sfx(T_PULL0 + 0.05, "drag", 0.8, 1.0)
    sfx(T_PULL1, "clank", 1.0, 0.8); sfx(T_PULL1 + 0.02, "shine", 0.5, 0.9)
    sfx(T_NSEE, "gasp", 0.7, 1.4)
    sfx(T_STAB1, "whoosh", 0.8, 0.8)
    sfx(T_HIDE0, "zip", 0.5, 1.8)
    sfx(T_CLACK1, "clank", 0.9, 1.3); sfx(T_CLACK1 + 0.02, "clack", 0.8, 0.8)
    sfx(T_SHOW, "innocent_whistle", 0.5, 1.4)
    sfx(T_NHOP0, "hop", 0.6, 1.4)
    sfx(T_CLAMP2 - 0.1, "whoosh", 0.7, 0.9)
    sfx(T_CLAMP2, "squish", 1.0, 1.2); sfx(T_CLAMP2, "clank", 0.7, 1.0); sfx(T_CLAMP2 + 0.03, "yelp", 0.7, 1.6)
    sfx(T_CLAMP2 + 0.1, "strain", 0.6, 1.1)
    sfx(8.7, "laugh", 0.6, 0.85)
    sfx(T_TILT, "slide_down", 0.6, 1.3)
    sfx(T_SLIDE, "whoosh", 0.6, 1.4)
    sfx(T_LIFT1, "shaker", 0.5, 1.1)
    sfx(T_DROPN, "clank", 0.6, 1.2); sfx(T_DROPN + 0.05, "slide_down", 0.5, 1.5)
    sfx(T_CLAND2, "plop", 0.8, 1.0); sfx(T_CLAND2 + 0.02, "ding", 0.5, 1.2)
    sfx(T_NFLOOR, "thud", 0.9, 1.2); sfx(T_NFLOOR + 0.1, "tweet", 0.4, 1.5)
    sfx(T_GTOSS2, "whoosh", 0.7, 0.8); sfx(T_GTOSS2 + 0.4, "metal_crash", 0.5, 1.0)
    sfx(T_GPICK3 + 0.1, "tap", 0.5, 1.0)
    sfx(T_GHIGH - 0.1, "laugh", 0.8, 0.85)
    sfx(T_NREC, "grumble", 0.5, 1.7)
    sfx(T_NSLAM, "tray", 0.9, 1.1)
    sfx(T_NEXIT0, "hop", 0.5, 1.4); sfx(T_NEXIT0 + 0.2, "zoom", 0.5, 1.3)
    sfx(T_SWAP1, "tap", 0.4, 1.2)
    sfx(T_TOMOUTH0 + 0.1, "slide_down", 0.3, 0.7)
    sfx(T_THUD1, "thud", 1.1, 0.6); sfx(T_THUD1, "rumble", 0.6, 1.0)
    sfx(T_THUD2, "thud", 1.2, 0.55); sfx(T_THUD2 + 0.05, "clank", 0.5, 0.6)
    sfx(T_GIN0 + 0.1, "drag", 0.9, 0.7); sfx(T_GIN0 + 0.1, "strain", 0.6, 1.4)
    sfx(T_GIN1, "clank", 1.1, 0.6); sfx(T_GIN1 + 0.03, "shine", 0.5, 0.8)
    sfx(T_GSHOCK, "gasp", 0.8, 0.9)
    sfx(T_JUMP0, "boing", 0.8, 1.1); sfx(T_JUMP0 + 0.05, "yelp", 0.7, 0.9)
    sfx(T_JUMP0 + 0.35, "tray", 0.6, 1.2); sfx(T_JUMP0 + 0.4, "plate_spin", 0.6, 1.0)
    sfx(T_CLAMP3, "clank", 1.2, 0.7); sfx(T_CLAMP3, "squish", 1.0, 0.8)
    sfx(T_CLAMP3 + 0.1, "strain", 0.7, 0.9)
    sfx(T_POP, "pop", 0.9, 1.0); sfx(T_POP + 0.02, "whoosh", 0.5, 1.5)
    sfx(T_RAISE1, "creak", 0.6, 0.8)
    sfx(T_FLING1 - 0.1, "whoosh", 1.0, 0.75); sfx(T_FLING1 + 0.05, "yelp", 0.8, 0.85)
    sfx(T_CLAND3, "plop", 0.8, 1.1); sfx(T_CLAND3 + 0.02, "ding", 0.6, 1.4)
    sfx(T_BASKET, "thud", 1.2, 0.75); sfx(T_BASKET, "crunch", 0.6, 0.8); sfx(T_BASKET + 0.02, "squish", 0.8, 0.8)
    sfx(T_BASKET + 0.05, "creak", 0.6, 1.0); sfx(T_BASKET + 0.15, "tweet", 0.4, 1.1)
    sfx(T_TDROP0, "strain", 0.4, 1.6)
    sfx(T_TDROP1, "metal_crash", 1.0, 0.7); sfx(T_TDROP1 + 0.02, "thud", 0.9, 0.7)
    sfx(T_LAMP, "click", 0.9, 0.8); sfx(T_LAMP + 0.02, "sizzle", 0.4, 1.2); sfx(T_LAMP + 0.05, "gasp", 0.5, 0.9)
    sfx(T_NWALK0, "hop", 0.6, 1.3); sfx(T_NWALK1, "tap", 0.5, 1.3)
    sfx(T_NTAKE, "laugh", 0.4, 1.6)
    for k, tb in enumerate(BITES):
        sfx(tb, "crunch", 1.0, 1.15 + 0.05 * k); sfx(tb + 0.15, "munch", 0.7, 1.3)
    sfx(T_WIG0, "strain", 0.6, 1.0); sfx(T_WIG0 + 0.05, "creak", 0.7, 1.1); sfx(T_WIG0 + 0.35, "creak", 0.6, 1.3)
    sfx(T_WIG1 - 0.1, "grumble", 0.7, 0.9)
    sfx(BITES[-1] + 0.5, "gulp", 0.6, 1.3)
    sfx(T_DING, "ding", 1.0, 1.0); sfx(T_DING + 0.03, "shine", 0.6, 1.2)
    sfx(T_WINK, "kiss", 0.4, 1.4); sfx(T_WINK + 0.05, "tink", 0.4, 1.6)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
