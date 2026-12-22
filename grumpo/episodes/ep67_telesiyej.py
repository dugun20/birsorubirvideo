"""Grumpo & Nibbo — Episode 67: The Lift Closes at 5… Only 1 Chair Left! (sunset ski-lift station, 60 fps).

Front view of a chairlift bottom station at sunset: a big bullwheel on a post, two cables (back = coming down,
front = going up the mountain), a red LOAD line on the snow platform, a snow pile in the dip below the platform.
The lift has ONE single chair that keeps coming around; every lap the clock ticks a minute (4:57 → 5:00 PM).
'1 thing, 2 people'. Structure M (loop: the same chair comes back each lap, each lap a new trick). Ending: they share.
  Lap 1 (4:57): they ski in from both sides, skis cross into an X and LOCK; tug of war; SPROING — Nibbo shoots back
     into the arriving chair, Grumpo tumbles head-first into the snow pile. Nibbo waves bye; Grumpo pops out, jumps
     and grabs Nibbo's dangling skis; his weight tips the seat, Nibbo slides off, both drop into the pile. The empty
     chair springs away. Two snowy heads pop out.
  Lap 2 (4:58): Grumpo body-bumps Nibbo aside and rides off smug, waving. His knitted beanie has a loose thread:
     Nibbo grabs it, the hat unravels row by row, Nibbo ties the yarn round the bullwheel post. TWANG — the yarn
     yanks Grumpo off the chair and he swings round the post like a tetherball, ends tied to it. The chair leaves empty.
  Lap 3 (4:59): side by side on the line, elbows ready… Nibbo points: the chair, you, me? Grumpo huffs, nods, scoots.
     They squeeze onto the single seat together and ride up. 5:00 — the lift STOPS with a jolt, Nibbo slips off,
     Grumpo catches his hand and pulls him back. Stuck high above the slope, they watch the sunset together.
Hook: "The lift closes at 5," / "1 CHAIR LEFT!". Counter: clock 4:57 PM → 5:00 PM.
"""
import math, sys, os, random, bisect
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS = 1080, 1920, 60
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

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


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def arc(p, a, b, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - h * 4 * p * (1 - p)


def wob(t, t0, d, amp, freq=30):
    k = t - t0
    if 0 <= k < d:
        return amp * math.sin(k * freq) * (1 - k / d)
    return 0.0


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'

# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = "#9466e0"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    if kind == "glare":
        o.append(f'<path d="M-60 14 h44 v-16 h-44z M16 14 h44 v-16 h-44z" fill="{base}"/>'
                 f'<path d="M-78 -36 L -20 -4 M78 -36 L 20 -4" fill="none" stroke="{ink}" stroke-width="19" stroke-linecap="round"/>'
                 f'<path d="M-30 80 q30 -16 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-76 -40 L -20 -10 M76 -40 L 20 -10" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "dizzy":
        o.append(cover)
        for cx in (-38, 38):
            sp = t * 400
            o.append(f'<g transform="translate({cx} 16) rotate({sp:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a7 7 0 1 1 -14 0 a11 11 0 1 1 22 0 a15 15 0 1 1 -30 0" fill="none" stroke="{ink}" stroke-width="5" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-30 74 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "bliss":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -26 Q -44 -18 -18 -14 M70 -26 Q 44 -18 18 -14" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-30 64 q30 24 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(cover + f'<path d="M-58 20 q20 -22 40 0 M18 20 q20 -22 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -34 Q -44 -48 -18 -32 M72 -34 Q 44 -48 18 -32" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-44 52 Q 0 58 44 52 Q 36 110 0 110 Q -36 110 -44 52Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-20 92 q20 -14 40 0 q-6 14 -20 14 q-14 0 -20 -14z" fill="#ff7a8a"/>'
                 '<path d="M-36 56 h72 v10 q-36 6 -72 0z" fill="#ffffff"/>')
    elif kind == "sulk":
        o.append(cover + f'<ellipse cx="-38" cy="22" rx="16" ry="14" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="22" rx="16" ry="14" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-36" cy="28" r="8" fill="{ink}"/><circle cx="36" cy="28" r="8" fill="{ink}"/>'
                 f'<path d="M-60 12 h44 v-14 h-44z M16 12 h44 v-14 h-44z" fill="{base}"/><path d="M-58 10 h40 M18 10 h40" stroke="{ink}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-70 -20 Q -44 -34 -18 -40 M70 -20 Q 44 -34 18 -40" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-24 84 q12 -14 24 -6 q12 -8 24 6" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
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
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "squish":
        o.append(f'<path d="M-22 -4 l12 -4 M22 -4 l-12 -4" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(cheeks + closed + f'<path d="M-12 8 q12 20 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 '<path d="M-6 15 q6 -5 12 0 q-2 5 -6 5 q-4 0 -6 -5z" fill="#ff7a8a"/>')
    elif kind == "excited":
        o.append(eyes + cheeks + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>')
    elif kind == "happy":
        o.append(eyes + cheeks + f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "whistle":
        o.append(f'<ellipse cx="-12" cy="-9" rx="6" ry="8" fill="{d}"/><ellipse cx="16" cy="-9" rx="6" ry="8" fill="{d}"/>'
                 '<circle cx="-10" cy="-12" r="2.2" fill="#fff"/><circle cx="18" cy="-12" r="2.2" fill="#fff"/>'
                 + cheeks + f'<circle cx="6" cy="15" r="5" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "soft":
        o.append(eyes + cheeks + f'<path d="M-24 -16 l12 -6 M24 -16 l-12 -6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-7 16 q7 -5 14 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def snowpuff(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(8):
        a = math.radians(160 + k * 30)
        d = 30 + 150 * eout(p)
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.5*s - 40*p*s:.1f}" r="{(22 + 26*p)*s:.1f}" fill="#ffffff" stroke="#b8c8e2" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def chunks(x, y, p, n=12, s=1.0, seed=3, spread=(190, 350)):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = math.radians(rnd.uniform(*spread))
        v = rnd.uniform(260, 520) * s
        tt = p * 0.9
        cx = x + v * math.cos(a) * tt
        cy = y + v * math.sin(a) * tt + 900 * tt * tt
        r = rnd.uniform(12, 26) * s
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="#9fb3d4" stroke-width="4" opacity="{1 - p*0.6:.2f}"/>')
    return "".join(o)


def blocks(x, y, p, n=9, s=1.0, seed=5):
    """angular snow-slab chunks."""
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = math.radians(rnd.uniform(200, 340))
        v = rnd.uniform(300, 620) * s
        tt = p * 1.1
        cx = x + v * math.cos(a) * tt + 500 * tt
        cy = y + v * math.sin(a) * tt + 1100 * tt * tt
        w = rnd.uniform(40, 80) * s
        rot = rnd.uniform(-1, 1) * 500 * tt
        o.append(f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.1f})" opacity="{1 - p*0.5:.2f}"><path d="M{-w/2:.1f} {-w*0.35:.1f} L{w*0.3:.1f} {-w*0.5:.1f} L{w/2:.1f} {w*0.2:.1f} L{-w*0.1:.1f} {w*0.45:.1f}Z" fill="url(#snowside)" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')
    return "".join(o)


def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def zap(x0, x1, y, t, op):
    if op <= 0:
        return ""
    rnd = random.Random(int(t * 30))
    pts = []
    n = 9
    for k in range(n + 1):
        x = lerp(x0, x1, k / n)
        yy = y + (0 if k in (0, n) else rnd.uniform(-34, 34))
        pts.append(f"{x:.1f},{yy:.1f}")
    pl = " ".join(pts)
    return (f'<g opacity="{op:.2f}"><polyline points="{pl}" fill="none" stroke="{OL}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#fff36a" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/></g>')


def spray(x, y, t, op, d=1, s=1.0):
    if op <= 0:
        return ""
    o = []
    for k in range(9):
        p = (t * 3.4 + k / 9) % 1
        o.append(f'<circle cx="{x - d*(20 + 160*p)*s:.1f}" cy="{y - 90*p*s + 120*p*p*s:.1f}" r="{(14 - 7*p)*s:.1f}" fill="#ffffff" stroke="#9fb3d4" stroke-width="3" opacity="{op*(1-p):.2f}"/>')
    return "".join(o)


def stars_ring(x, y, t, r=70):
    o = []
    for k in range(3):
        a = t * 6 + k * 2.1
        o.append(star_twinkle(x + r * math.cos(a), y + 16 * math.sin(a), 0.5))
    return "".join(o)


def sweat(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    yy = y + 40 * p
    return f'<path d="M{x:.1f} {yy-26:.1f} q12 20 0 28 q-12 -8 0 -28z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1 - p*0.6:.2f}"/>'


def snow_cap(x, y, rot, s=1.0, k=1.0):
    if k <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*k:.3f})">'
            '<path d="M-96 -86 Q -104 -150 -40 -150 Q -20 -186 20 -166 Q 70 -176 84 -136 Q 112 -120 96 -86 Q 60 -100 30 -92 Q 10 -80 -16 -94 Q -50 -76 -96 -86Z" fill="url(#snowg)" stroke="#9fb3d4" stroke-width="6" stroke-linejoin="round"/>'
            '<ellipse cx="-30" cy="-140" rx="22" ry="8" fill="#ffffff"/></g>')


def snow_face(x, y, rot, k, s=GS):
    if k <= 0:
        return ""
    spots = [(-60, 60, 30), (-20, 92, 34), (30, 86, 36), (70, 54, 28), (-84, 20, 22), (88, 10, 20), (0, 116, 26), (-42, 30, 24), (40, 24, 22), (0, 44, 26)]
    n = int(math.ceil(len(spots) * k))
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    for (dx, dy, r) in spots[:n]:
        o.append(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def lip(x, y, rx, top):
    """small snow mound (rim) standing on surface y, rising to top."""
    return (f'<path d="M{x-rx:.1f} {y+2:.1f} Q {x-rx*0.8:.1f} {top:.1f} {x:.1f} {top:.1f} Q {x+rx*0.8:.1f} {top:.1f} {x+rx:.1f} {y+2:.1f}Z" fill="url(#snowg)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-rx*0.45:.1f} {top+10:.1f} Q {x:.1f} {top+2:.1f} {x+rx*0.4:.1f} {top+10:.1f}" fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>')



# ================================================================ geometry
G = 1500.0          # chair-lane feet (platform snow)
FRONT = 1600.0      # front-lane feet (closer to camera, the chair passes behind)
EDGE = 760.0        # platform edge
VAL = 1700.0        # valley floor (back line)
PILE_X, PILE_TOP, PILE_BASE = 960.0, 1640.0, 1770.0
WX, WY, WRX, WRY = 120.0, 1114.0, 150.0, 46.0
UPY = WY + WRY      # front (uphill) cable height at the station
RETY = WY - WRY     # back (return) cable
BEND = 640.0
SL = 0.62
SLK = math.hypot(1, SL)
HANG = 300.0        # grip -> seat surface
LINE_X = 520.0
KNOT = (WX, 1330.0)
TOWER_X = 1650.0
YG = G - GR         # standing grumpo centre (no skis)
YN = G - NR
YG_SKI = G - 14 - GR
YN_SKI = G - 14 - NR
YNF = FRONT - NR    # nibbo front lane
G_SEAT = HANG - GR * 0.95
N_SEAT = HANG - NR * 0.92


def up_y(x):
    return UPY if x <= BEND else UPY - (x - BEND) * SL


def ret_y(x):
    return RETY if x <= BEND else RETY - (x - BEND) * SL


def ground_back(x):
    if x < 1150:
        return VAL
    return VAL - (x - 1150) * 0.5


# ---- one loop path (return cable -> around bullwheel -> uphill cable)
def _build_path():
    pts = []
    for k in range(0, 701):
        x = 3600 - (3600 - BEND) * k / 700
        pts.append((x, ret_y(x)))
    for k in range(1, 131):
        x = BEND - (BEND - WX) * k / 130
        pts.append((x, RETY))
    i_wt = len(pts) - 1
    for k in range(1, 121):
        a = math.radians(270 - 180 * k / 120)
        pts.append((WX + WRX * math.cos(a), WY + WRY * math.sin(a)))
    i_wb = len(pts) - 1
    for k in range(1, 131):
        x = WX + (BEND - WX) * k / 130
        pts.append((x, UPY))
    for k in range(1, 701):
        x = BEND + (3600 - BEND) * k / 700
        pts.append((x, up_y(x)))
    us = [0.0]
    for i in range(1, len(pts)):
        us.append(us[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    return pts, us, us[i_wt], us[i_wb]


PATH, PU, U_WT, U_WB = _build_path()


def P(u):
    i = bisect.bisect_left(PU, u)
    i = max(1, min(len(PU) - 1, i))
    u0, u1 = PU[i - 1], PU[i]
    k = (u - u0) / (u1 - u0) if u1 != u0 else 0
    k = cl(k, -50, 50) if i in (1, len(PU) - 1) else k
    (x0, y0), (x1, y1) = PATH[i - 1], PATH[i]
    return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k


def u_up(x):
    if x <= BEND:
        return U_WB + (x - WX)
    return U_WB + (BEND - WX) + (x - BEND) * SLK


def u_ret(x):
    if x >= BEND:
        return (3600 - x) * SLK
    return (3600 - BEND) * SLK + (BEND - x)


# ================================================================ times
T_X = 0.35                     # skis cross & lock
T_GL0, T_GL1 = 0.45, 1.05
T_TUG0, T_TUG1 = 1.05, 2.25
T_SPR = 2.25                   # SPROING
T_SC1 = 2.55                   # chair scoops Nibbo (x=260)
V1 = 380.0
T_GRAB = round(T_SC1 + (u_up(880) - u_up(260)) / V1, 3)
T_GLAND = 2.75                 # grumpo head-first into pile
T_GPOP1 = 3.05
T_GJ0 = T_GRAB - 0.34
T_NOFF = T_GRAB + 0.55         # nibbo slides off the tipped seat
T_DROP = T_NOFF + 0.35         # whump into the pile
T_GHEAD = T_DROP + 0.42
T_NHEAD = T_DROP + 0.56
T_UPLOOK0, T_UPLOOK1 = T_DROP + 0.66, T_DROP + 1.02
T_GL2_0, T_GL2_1 = T_DROP + 1.06, T_DROP + 1.42
T_TICK2 = round(T_DROP + 1.45, 2)
T_GHOP0, T_GHOP1 = T_TICK2 + 0.05, T_TICK2 + 0.6
T_NHOP0, T_NHOP1 = T_TICK2 + 0.15, T_TICK2 + 0.65
T_BUMP = T_TICK2 + 0.72
T_NSIT = T_BUMP + 0.3
T_L2 = T_TICK2 + 1.65          # chair scoops Grumpo
V2 = 160.0
T_NGRAB = round(T_L2 + (u_up(720) - u_up(LINE_X)) / V2, 3)
T_NOTICE = T_NGRAB - 0.27
T_GSEE = T_NGRAB + 0.28
T_RUN0, T_RUN1 = T_NGRAB + 0.08, T_NGRAB + 0.55
T_TIE0, T_TIE1 = T_RUN1, T_RUN1 + 0.38
T_BACK1 = T_TIE1 + 0.25
T_YANK = round(T_BACK1 + 0.18, 3)
T_ORB0 = T_YANK + 0.3
T_SMACK = T_ORB0 + 0.95
T_NLAUGH0, T_NLAUGH1 = T_SMACK + 0.1, T_SMACK + 0.62
T_NGONE = T_SMACK + 0.66
T_TICK3 = round(T_SMACK + 1.1, 2)
T_UNW1 = T_TICK3 + 0.42
T_WALK1 = T_UNW1 + 0.7
T_SIDE0, T_SIDE1 = T_WALK1, T_WALK1 + 0.5
T_NLOOK = T_SIDE1
T_POINT0 = T_NLOOK + 0.22
T_POINT1 = T_POINT0 + 0.55
T_HMPH0, T_HMPH1 = T_POINT0 + 0.25, T_POINT0 + 0.6
T_GLANCE = T_HMPH1 + 0.05
T_NOD = T_GLANCE + 0.12
T_SHIFT0, T_SHIFT1 = T_NOD + 0.05, T_NOD + 0.25
T_L3 = round(T_SHIFT1 + 0.15, 3)
V3 = 300.0
T_STOP = T_L3 + 2.5
T_SLIP0, T_CATCH = T_STOP + 0.15, T_STOP + 0.45
T_PULL0, T_PULL1 = T_CATCH + 0.75, T_CATCH + 1.2
T_RELIEF = T_PULL1 + 0.05
T_VIEW = T_RELIEF + 0.4
T_HEART = T_VIEW + 0.9
T_LEAN = T_VIEW + 1.2
DUR = round(T_VIEW + 2.8, 2)


# ================================================================ chair
def _keys(t, keys):
    if t <= keys[0][0]:
        t0, u0 = keys[0]
        t1, u1 = keys[1]
        return u0 + (u1 - u0) / (t1 - t0) * (t - t0)
    for (t0, u0), (t1, u1) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(u0, u1, (t - t0) / (t1 - t0))
    return keys[-1][1]


U_GRAB = u_up(880)
U_OFF = u_up(950)


def chair_u(t):
    if t < T_TICK2 - 0.9:
        if t <= T_GRAB:
            return 1, u_up(260) + V1 * (t - T_SC1)
        if t <= T_NOFF:
            return 1, lerp(U_GRAB, U_OFF, eout(seg(t, T_GRAB, T_NOFF)))
        d = t - T_NOFF
        return 1, U_OFF + 700 * d + 900 * d * d
    if t < T_TICK3 - 1.0:
        u_l = u_up(LINE_X)
        u_y = u_l + V2 * (T_YANK - T_L2)
        if t <= T_YANK:
            return 2, _keys(t, [(T_TICK2 - 0.9, u_ret(1500)), (T_TICK2 - 0.05, U_WT), (T_TICK2 + 0.75, U_WB), (T_L2, u_l), (T_YANK, u_y)])
        d = t - T_YANK
        return 2, u_y + 500 * d + 1100 * d * d
    u_l = u_up(LINE_X)
    if t <= T_L3:
        return 3, _keys(t, [(T_TICK3 - 1.0, u_ret(1700)), (T_TICK3 + 0.3, u_ret(640)), (T_TICK3 + 1.1, U_WT), (T_TICK3 + 2.0, U_WB), (T_L3, u_l)])
    return 3, u_l + V3 * (min(t, T_STOP) - T_L3)


def damp(t, t0, amp, w, k):
    d = t - t0
    if d < 0:
        return 0.0
    return amp * math.sin(w * d) * math.exp(-k * d)


def chair_phi(t, u, ps):
    ph = 0.0
    if U_WT < u < U_WB:
        ph += 13 * math.sin(math.pi * (u - U_WT) / (U_WB - U_WT))
    if U_WB <= u < U_WB + 260:
        ph += 13 * math.sin(math.pi * (U_WB - u) / 520) * 0  # settle handled by damping below
    if ps == 1:
        ph += damp(t, T_SC1, 12, 9, 2.2)
        if t >= T_GRAB:
            ph += 26 * eio(seg(t, T_GRAB, T_GRAB + 0.35)) if t < T_NOFF else 26 * math.cos(9 * (t - T_NOFF)) * math.exp(-2.4 * (t - T_NOFF))
        ph += damp(t, T_GRAB, 6, 14, 3)
    elif ps == 2:
        ph += damp(t, T_TICK2 + 0.75, -9, 6, 2.5)
        ph += damp(t, T_L2, 11, 9, 2.4)
        ph += damp(t, T_YANK, -22, 10, 2.2)
    else:
        ph += damp(t, T_TICK3 + 2.0, -9, 6, 2.5)
        ph += damp(t, T_L3, 10, 9, 2.6)
        ph += damp(t, T_STOP, -30, 6.2, 1.1)
        ph += damp(t, T_CATCH, 7, 6.2, 1.5)
        ph += damp(t, T_PULL1, -4, 6.2, 1.5)
    return ph


def chair(t):
    ps, u = chair_u(t)
    x, y = P(u)
    phi = chair_phi(t, u, ps)
    back = u < (U_WT + U_WB) / 2
    return dict(x=x, y=y, phi=phi, u=u, ps=ps, back=back)


def to_w(c, lx, ly):
    a = math.radians(c["phi"])
    return c["x"] + lx * math.cos(a) - ly * math.sin(a), c["y"] + lx * math.sin(a) + ly * math.cos(a)


def chair_back(c):
    s = 0.94 if c["back"] else 1.0
    o = [f'<g transform="translate({c["x"]:.1f} {c["y"]:.1f}) rotate({c["phi"]:.2f}) scale({s})">']
    o.append(f'<path d="M-6 8 V146" stroke="{OL}" stroke-width="22" stroke-linecap="round"/><path d="M-6 8 V146" stroke="#6d7385" stroke-width="12" stroke-linecap="round"/>'
             '<path d="M-10 14 V140" stroke="#a9afc0" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'<rect x="-30" y="-16" width="48" height="30" rx="8" fill="#3c4150" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="-6" cy="-1" r="7" fill="#8b91a3" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<rect x="-150" y="138" width="300" height="152" rx="22" fill="#c93a33" stroke="{OL}" stroke-width="6"/>'
             '<rect x="-136" y="150" width="272" height="26" rx="10" fill="#e65a4c"/>'
             '<path d="M-140 206 H140 M-140 246 H140" stroke="#a52a26" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def chair_front(c):
    s = 0.94 if c["back"] else 1.0
    o = [f'<g transform="translate({c["x"]:.1f} {c["y"]:.1f}) rotate({c["phi"]:.2f}) scale({s})">']
    for sx_ in (-1, 1):
        o.append(f'<path d="M{sx_*166} 222 V318" stroke="{OL}" stroke-width="20" stroke-linecap="round"/><path d="M{sx_*166} 222 V318" stroke="#6d7385" stroke-width="10" stroke-linecap="round"/>'
                 f'<path d="M{sx_*166} 222 H{sx_*120}" stroke="{OL}" stroke-width="20" stroke-linecap="round"/><path d="M{sx_*166} 222 H{sx_*122}" stroke="#6d7385" stroke-width="10" stroke-linecap="round"/>')
    o.append(f'<rect x="-176" y="294" width="352" height="40" rx="14" fill="#a92f2a" stroke="{OL}" stroke-width="6"/>'
             '<rect x="-166" y="296" width="332" height="14" rx="7" fill="#f0705e"/>')
    o.append('</g>')
    return "".join(o)


# ================================================================ props
def ski(x, y, rot, col="#2f8fe0", L=270, tipdir=1):
    """ski plank centred (x,y); tip curls up on the tipdir side."""
    h = L / 2
    d = f"M{-tipdir*h:.0f} 0 H{tipdir*h:.0f} q{tipdir*30} -2 {tipdir*34} -30"
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{-tipdir*(h-20):.0f} -2 H{tipdir*(h-60):.0f}" stroke="#ffffff" stroke-width="3" opacity="0.6" stroke-linecap="round"/>'
            f'<rect x="-22" y="-14" width="44" height="12" rx="4" fill="#2b2935" stroke="{OL}" stroke-width="3"/></g>')


def skis_pair(x, y, rot, col, tipdir):
    return ski(x - 8 * tipdir, y + 4, rot, mix_hex(col, "#1a1a30", 0.25), 270, tipdir) + ski(x + 6 * tipdir, y - 2, rot, col, 270, tipdir)


HAT_R = 140.0


def hat_yb(k):
    """bottom edge (grumpo unscaled local y) of the beanie for remaining fraction k."""
    return lerp(-120, -60, k)


def beanie(k, t, roll=0.0):
    """knitted beanie in grumpo-unscaled local coords; k = rows remaining."""
    yb = hat_yb(k)
    hw = math.sqrt(max(10.0, HAT_R ** 2 - yb ** 2))
    o = []
    cid = f"hatc{int(k*1000)}_{int(t*600)}"
    o.append(f'<defs><clipPath id="{cid}"><path d="M{-hw:.1f} {yb:.1f} A{HAT_R} {HAT_R} 0 0 1 {hw:.1f} {yb:.1f}Z"/></clipPath></defs>')
    o.append(f'<path d="M{-hw:.1f} {yb:.1f} A{HAT_R} {HAT_R} 0 0 1 {hw:.1f} {yb:.1f}Z" fill="#e2423a"/>')
    g = [f'<g clip-path="url(#{cid})">']
    for j in range(8):
        y0 = -140 + j * 18
        if j % 2 == 1:
            g.append(f'<rect x="-150" y="{y0}" width="300" height="18" fill="#fff4ea"/>')
        sh = (roll * 40) % 18
        for xk in range(-8, 9):
            xx = xk * 18 + sh
            g.append(f'<path d="M{xx-6:.1f} {y0+5} l6 7 l6 -7" fill="none" stroke="{"#b52a24" if j % 2 == 0 else "#d9c8c0"}" stroke-width="2.5" stroke-linecap="round"/>')
    g.append(f'<rect x="-150" y="{yb-22:.1f}" width="300" height="22" fill="#b8312b"/>')
    for xk in range(-8, 9):
        g.append(f'<path d="M{xk*16:.0f} {yb-20:.1f} V{yb-3:.1f}" stroke="#8e221e" stroke-width="3"/>')
    g.append(f'<path d="M-120 -96 Q -60 -150 20 -138" fill="none" stroke="#ffffff" stroke-width="10" opacity="0.25" stroke-linecap="round"/>')
    g.append('</g>')
    o.append("".join(g))
    o.append(f'<path d="M{-hw:.1f} {yb:.1f} A{HAT_R} {HAT_R} 0 0 1 {hw:.1f} {yb:.1f}Z" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    # pompom
    pts = []
    for q in range(14):
        a = math.radians(q * 360 / 14)
        rr = 34 if q % 2 == 0 else 27
        pts.append(f"{rr*math.cos(a):.1f},{-150 + rr*math.sin(a):.1f}")
    o.append(f'<polygon points="{" ".join(pts)}" fill="#fff4ea" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             '<circle cx="-8" cy="-158" r="9" fill="#ffffff"/>')
    return "".join(o), (hw - 6, yb - 4)


def g_l2w(g, lx, ly):
    """grumpo unscaled local -> world."""
    a = math.radians(g["rot"])
    sx, sy = GS * g["sx"], GS * g["sy"]
    px, py = lx * sx, ly * sy
    return g["x"] + px * math.cos(a) - py * math.sin(a), g["y"] + px * math.sin(a) + py * math.cos(a)


def yarn(p0, p1, sag=0.0, wig=0.0, t=0.0):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + sag
    if wig:
        mx += wig * math.sin(t * 23)
    d = f"M{p0[0]:.1f} {p0[1]:.1f} Q {mx:.1f} {my:.1f} {p1[0]:.1f} {p1[1]:.1f}"
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#e2423a" stroke-width="5" stroke-linecap="round"/>')


def yarn_tail(p, t):
    x, y = p
    w = 6 * math.sin(t * 7)
    d = f"M{x:.1f} {y:.1f} q{14+w:.1f} 20 {4:.1f} 40 q{-10-w:.1f} 18 {6:.1f} 38"
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#e2423a" stroke-width="5" stroke-linecap="round"/>')


def heart(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = s * min(1, p * 5) * (1 + 0.15 * math.sin(p * 20))
    return (f'<g transform="translate({x:.1f} {y - 60*p:.1f}) scale({sc:.2f})" opacity="{1 if p < 0.75 else (1-p)/0.25:.2f}">'
            f'<path d="M0 22 C -40 -6 -30 -40 0 -22 C 30 -40 40 -6 0 22Z" fill="#ff5a8a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            '<ellipse cx="-12" cy="-16" rx="7" ry="4" fill="#fff" opacity="0.7"/></g>')


def pine(x, y, s=1.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">']
    o.append(f'<rect x="-13" y="-60" width="26" height="64" rx="4" fill="#6a4030" stroke="{OL}" stroke-width="5"/>')
    for (yy, w, h) in [(-50, 120, 110), (-120, 96, 100), (-185, 70, 90)]:
        o.append(f'<path d="M0 {yy-h} L{w} {yy} Q 0 {yy+16} {-w} {yy}Z" fill="#2f6b5a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
        o.append(f'<path d="M0 {yy-h} L{w} {yy} Q 0 {yy+16} 0 {yy+8}Z" fill="#245448"/>')
        o.append(f'<path d="M0 {yy-h+4} L{w*0.45:.0f} {yy-h*0.52:.0f} Q {w*0.25:.0f} {yy-h*0.42:.0f} {w*0.1:.0f} {yy-h*0.5:.0f} Q {-w*0.1:.0f} {yy-h*0.38:.0f} {-w*0.25:.0f} {yy-h*0.48:.0f} Q {-w*0.35:.0f} {yy-h*0.4:.0f} {-w*0.45:.0f} {yy-h*0.52:.0f}Z" fill="#fff1ea" stroke="#c9b3cf" stroke-width="3" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


# ================================================================ world
EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#1a0c30" stop-opacity="0"/><stop offset="1" stop-color="#1a0c30" stop-opacity="0.32"/></radialGradient>'
    '<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2e2a6a"/><stop offset="0.38" stop-color="#7a4a9a"/><stop offset="0.62" stop-color="#e2729a"/><stop offset="0.82" stop-color="#ffa66a"/><stop offset="1" stop-color="#ffd08a"/></linearGradient>'
    '<radialGradient id="dsun"><stop offset="0.2" stop-color="#fff4c8" stop-opacity="1"/><stop offset="0.45" stop-color="#ffc06a" stop-opacity="0.55"/><stop offset="1" stop-color="#ff8a5a" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff4ee"/><stop offset="1" stop-color="#ecd6dc"/></linearGradient>'
    '<linearGradient id="snowside" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3dfe3"/><stop offset="1" stop-color="#b9a3c9"/></linearGradient>'
    '<linearGradient id="platop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6e2e4"/><stop offset="1" stop-color="#fff6f0"/></linearGradient>'
    '<linearGradient id="farpk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b78ab8"/><stop offset="1" stop-color="#e7a6b4"/></linearGradient>'
    '<linearGradient id="midpk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8e6aa6"/><stop offset="1" stop-color="#c58cb0"/></linearGradient>'
)


def backdrop(cx, cy, t):
    o = [f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#dusk)"/>']
    px, py = -(cx - 600) * 0.04, -(cy - 1150) * 0.05
    sy_ = 990 + 2 * t + py
    o.append(f'<circle cx="{780+px:.1f}" cy="{sy_:.1f}" r="300" fill="url(#dsun)"/><circle cx="{780+px:.1f}" cy="{sy_:.1f}" r="78" fill="#ffe7a8"/><circle cx="{780+px:.1f}" cy="{sy_:.1f}" r="62" fill="#fff4cf"/>')
    o.append(f'<g transform="translate({px*0.6:.1f} {py*0.6:.1f})" opacity="0.85">')
    for (x, y, s) in [(160, 560, 1.0), (880, 470, 0.8), (520, 720, 0.6)]:
        o.append(f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="150" ry="22" fill="#ffb2b8"/><ellipse cx="-40" cy="-12" rx="80" ry="20" fill="#ffc8c4"/><ellipse cx="60" cy="6" rx="90" ry="14" fill="#f08aa4"/></g>')
    o.append('</g>')
    o.append(f'<g transform="translate({px:.1f} {py:.1f})">')
    pk = [(-700, 1500), (-560, 1140), (-430, 1240), (-250, 1030), (-60, 1210), (140, 1080), (330, 1230), (520, 990), (700, 1180),
          (880, 1080), (1060, 1240), (1240, 1040), (1420, 1220), (1600, 1110), (1800, 1290), (1950, 1500)]
    d = "M" + " L".join(f"{x} {y}" for x, y in pk) + " L1950 2600 L-700 2600Z"
    o.append(f'<path d="{d}" fill="url(#farpk)"/>')
    for i in range(1, len(pk) - 1):
        x, y = pk[i]
        if y < pk[i - 1][1] and y < pk[i + 1][1]:
            o.append(f'<path d="M{x} {y} L{x+64} {y+74} L{x+32} {y+62} L{x+8} {y+88} L{x-22} {y+62} L{x-48} {y+78}Z" fill="#ffe6e0"/>')
    o.append('</g>')
    px2, py2 = -(cx - 600) * 0.12, -(cy - 1150) * 0.14
    o.append(f'<g transform="translate({px2:.1f} {py2:.1f})">')
    o.append('<path d="M-900 1360 Q -600 1240 -300 1310 Q 0 1380 300 1270 Q 600 1180 900 1300 Q 1200 1400 1500 1270 Q 1800 1190 2300 1310 L2300 3000 L-900 3000Z" fill="url(#midpk)"/>')
    for k, x in enumerate(range(-800, 2300, 90)):
        yy = 1330 + 50 * math.sin(x / 300.0) + 25 * math.cos(k * 1.3)
        s = 0.5 + 0.12 * ((k * 7) % 3)
        o.append(f'<path d="M{x} {yy-150*s:.0f} L{x+48*s:.0f} {yy-30*s:.0f} L{x-48*s:.0f} {yy-30*s:.0f}Z M{x} {yy-105*s:.0f} L{x+62*s:.0f} {yy+10:.0f} L{x-62*s:.0f} {yy+10:.0f}Z" fill="#6d4f8a"/>')
    o.append('</g>')
    return "".join(o)


def world_back(t):
    o = []
    # mountain slope + valley (behind the platform)
    xs = list(range(500, 4200, 40))
    d = "M" + " L".join(f"{x} {ground_back(x):.0f}" for x in xs) + " L4200 3200 L500 3200Z"
    o.append(f'<path d="{d}" fill="url(#snowside)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    d2 = "M" + " L".join(f"{x} {ground_back(x)+10:.0f}" for x in xs[::2])
    o.append(f'<path d="{d2}" fill="none" stroke="#fff6f2" stroke-width="12" stroke-linecap="round"/>')
    for (x0, L) in [(1350, 170), (1900, 150), (2500, 180)]:
        o.append(f'<path d="M{x0} {ground_back(x0)+40:.0f} L{x0+L} {ground_back(x0+L)+40:.0f}" stroke="#d6bfd2" stroke-width="6" stroke-linecap="round"/>')
    for (x, s) in [(1240, 0.9), (1480, 1.05), (2050, 1.0), (2280, 0.85), (2700, 1.1), (3100, 0.95)]:
        o.append(pine(x, ground_back(x) + 30, s))
    # tower
    tx = TOWER_X
    gy0 = ground_back(tx) + 20
    top = ret_y(tx) - 40
    o.append(f'<path d="M{tx-34} {gy0} L{tx-14} {top} H{tx+14} L{tx+34} {gy0}Z" fill="#5d6274" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    for k in range(9):
        y0 = lerp(gy0, top, k / 9)
        y1 = lerp(gy0, top, (k + 1) / 9)
        o.append(f'<path d="M{tx-30+16*k/9:.0f} {y0:.0f} L{tx+28-16*(k+1)/9:.0f} {y1:.0f}" stroke="#3a3e4c" stroke-width="4"/>')
    o.append(f'<rect x="{tx-120}" y="{top-6}" width="240" height="22" rx="6" fill="#4b5061" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{tx-110}" y="{up_y(tx)-30:.0f}" width="220" height="18" rx="6" fill="#4b5061" stroke="{OL}" stroke-width="5"/>')
    for yy in (ret_y(tx) - 4, up_y(tx) - 4):
        for dx in (-60, 60):
            o.append(f'<circle cx="{tx+dx}" cy="{yy:.0f}" r="13" fill="#9aa0b2" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def platform():
    o = []
    e = EDGE
    o.append(f'<path d="M-2200 1620 H{e+30} Q {e+70} 1700 {e+50} 2700 H-2200Z" fill="url(#snowside)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    rnd = random.Random(11)
    for k in range(26):
        x = rnd.uniform(-1600, e - 40)
        y = rnd.uniform(1700, 2500)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(20,46):.0f}" ry="{rnd.uniform(6,12):.0f}" fill="#a993bf" opacity="0.55"/>')
    for (x, y, rx, ry) in [(-300, 1840, 60, 34), (420, 1980, 54, 30), (640, 1760, 40, 24)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#7d7488" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#b4abbf"/>')
    o.append(f'<path d="M-2200 1440 H{e-50} Q {e+6} 1440 {e+16} 1500 L{e+30} 1620 H-2200Z" fill="url(#platop)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M-2200 1452 H{e-60}" stroke="#e5ccd4" stroke-width="6" opacity="0.8"/>')
    o.append(f'<path d="M-2200 1612 H{e+20}" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>')
    # footprints / ski tracks
    for x0 in (-300, 0, 260):
        o.append(f'<path d="M{x0} 1560 l120 6" stroke="#e8d2da" stroke-width="5" stroke-linecap="round"/><path d="M{x0+10} 1574 l120 6" stroke="#e8d2da" stroke-width="5" stroke-linecap="round"/>')
    # LOAD line + chevrons
    lx = LINE_X
    o.append(f'<path d="M{lx-12} 1446 L{lx+12} 1446 L{lx+22} 1614 L{lx-6} 1614Z" fill="#e8302a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    for k, yy in enumerate((1470, 1530, 1590)):
        o.append(f'<path d="M{lx-64-k*3} {yy-10} l18 10 l-18 10" fill="none" stroke="#ffb428" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(o)


def wheel(t, wind_k=0.0, coils=0.0, coil_op=1.0):
    """bullwheel post + rim. coils: red yarn turns on the post at KNOT."""
    o = []
    x = WX
    o.append(f'<path d="M{x-30} {WY+30} L{x-38} {G+12} H{x+38} L{x+30} {WY+30}Z" fill="#545a6c" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{x-14} {WY+40} L{x-18} {G}" stroke="#7d8496" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{x}" cy="{G+10}" rx="70" ry="14" fill="#3d3850" opacity="0.35"/>')
    if coils > 0:
        n = int(1 + coils * 4)
        for k in range(n):
            yy = KNOT[1] - 22 + k * 11
            o.append(f'<g opacity="{coil_op:.2f}"><path d="M{x-36} {yy} q36 14 72 0" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/><path d="M{x-36} {yy} q36 14 72 0" fill="none" stroke="#e2423a" stroke-width="5" stroke-linecap="round"/></g>')
    # rim (cylinder)
    o.append(f'<ellipse cx="{x}" cy="{WY+24}" rx="{WRX}" ry="{WRY}" fill="#3e4352" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{x-WRX}" y="{WY}" width="{2*WRX}" height="24" fill="#3e4352"/>'
             f'<path d="M{x-WRX} {WY} V{WY+24} M{x+WRX} {WY} V{WY+24}" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{x}" cy="{WY}" rx="{WRX}" ry="{WRY}" fill="#8a90a2" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{x}" cy="{WY}" rx="{WRX-26}" ry="{WRY-10}" fill="#6a7083" stroke="{OL}" stroke-width="4"/>'
             f'<ellipse cx="{x}" cy="{WY}" rx="28" ry="10" fill="#4a4f60" stroke="{OL}" stroke-width="4"/>')
    ang = wheel_angle(t)
    for k in range(6):
        a = ang + k * math.pi / 3
        ex, ey = x + (WRX - 26) * math.cos(a), WY + (WRY - 10) * math.sin(a)
        o.append(f'<path d="M{x} {WY} L{ex:.1f} {ey:.1f}" stroke="#4a4f60" stroke-width="7" stroke-linecap="round"/>')
    for k in range(10):
        a = ang + k * math.pi / 5
        if math.sin(a) > 0.05:
            bx, by = x + WRX * math.cos(a), WY + 12 + WRY * math.sin(a)
            o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="5" fill="#b8bdca"/>')
    o.append(f'<path d="M{x-WRX+20} {WY-20} Q {x-60} {WY-40} {x+10} {WY-42}" fill="none" stroke="#c7ccd8" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')
    return "".join(o)


def wheel_angle(t):
    w = 2.4
    if t < T_STOP:
        return -w * t
    return -w * T_STOP - w * 0.25 * (1 - math.exp(-6 * (t - T_STOP)))


def cables(t):
    o = []
    for f in (ret_y, up_y):
        pts = [(WX, f(WX)), (BEND, f(BEND)), (4200, f(4200))]
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="10" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#5e5470" stroke-width="5" stroke-linecap="round"/>')
    return "".join(o)


def pile(t):
    x, top, base = PILE_X, PILE_TOP, PILE_BASE
    sq = 1.0
    for t0 in (T_GLAND, T_DROP):
        if t0 <= t < t0 + 0.35:
            sq = min(sq, 1 - 0.08 * math.sin(math.pi * seg(t, t0, t0 + 0.35)))
    h = (base - top) * sq
    return (f'<path d="M{x-300} {base} Q {x-230} {base-h*0.6:.0f} {x-120} {base-h*0.95:.0f} Q {x} {base-h*1.06:.0f} {x+120} {base-h*0.96:.0f} Q {x+240} {base-h*0.7:.0f} {x+320} {base}Z" '
            f'fill="url(#snowg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x-160} {base-h*0.86:.0f} Q {x} {base-h*1.0:.0f} {x+130} {base-h*0.9:.0f}" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{x+170} {base-h*0.5:.0f} q40 26 90 16" fill="none" stroke="#dcc4d2" stroke-width="7" stroke-linecap="round"/>')


def pile_y(x):
    """approx pile surface height at x."""
    d = (x - PILE_X) / 300.0
    return PILE_BASE - (PILE_BASE - PILE_TOP) * max(0.0, 1 - d * d)


def yarn_heap(op):
    if op <= 0:
        return ""
    x, y = WX + 40, G + 4
    d = f"M{x-40} {y} q20 -30 40 -6 q20 -34 44 -4 q-30 -18 -52 -10 q-26 -14 -40 10"
    return (f'<g opacity="{op:.2f}"><path d="{d}" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#e2423a" stroke-width="5" stroke-linecap="round"/></g>')


# ================================================================ characters
def tug_d(t):
    if t < T_TUG0:
        return 0.0
    tt = min(t, T_TUG1) - T_TUG0
    return 24 * math.sin(2 * math.pi * 1.9 * tt) * min(1, tt * 4)


D_SPR = tug_d(T_TUG1)
R0 = 640.0


def n_ride_local(t):
    """nibbo seat-local position during lap 1 (slides off the tipped seat)."""
    k = ein(seg(t, T_GRAB + 0.12, T_NOFF))
    return lerp(0, 175, k), lerp(N_SEAT, N_SEAT + 40, k)


def n_skis_world(t, c):
    lx, ly = n_ride_local(t)
    return to_w(c, lx + 10, ly + NR + 16)


def g_hang(t, c):
    sx_, sy_ = n_skis_world(t, c)
    sw = 5 * math.sin(t * 9)
    return dict(hands=((sx_ - 46, sy_ + 4), (sx_ + 50, sy_ + 2)), x=sx_ + 2 + sw, y=sy_ + GR * 0.95 + 14)


def g_base():
    return dict(x=0.0, y=YG, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), hl=None, hr=None, red=0.0,
                skis=None, hat=1.0, roll=0.0, tail=True, snow=0.0, cap=0.0, buried=False, layer="w", ds=1.0, hidden=False,
                tied=0.0, sweat=False)


def g_state(t, c):
    g = g_base()
    # hat unravel
    if t >= T_NGRAB:
        g["hat"] = lerp(1.0, 0.2, seg(t, T_NGRAB, T_YANK))
        g["roll"] = 8 * seg(t, T_NGRAB, T_YANK)
        g["tail"] = False
    SK = (-40, GR + 8, 14.0, -1)
    if t < T_X:
        p = eout(seg(t, 0, T_X))
        g.update(x=lerp(980, 650, p), y=YG_SKI, rot=-10 * math.sin(math.pi * p), ex="angry", look=(-1, 0), skis=(-40, GR + 8, 0.0, -1))
        return g
    if t < T_TUG0:
        g.update(x=650, y=YG_SKI, look=(-1, 0), skis=(-40, GR + 8, 14 * eout(seg(t, T_X, T_X + 0.12)), -1))
        g["sx"], g["sy"] = squash(t, T_X, 0.25, 0.14)
        if t >= T_GL0:
            g["face"] = "glare"
        else:
            g["ex"] = "shock"
        g["hl"] = (g["x"] - 124, g["y"] + 30)
        g["hr"] = (g["x"] + 124, g["y"] + 30)
        return g
    if t < T_SPR:
        d = tug_d(t)
        g.update(x=650 + d, y=YG_SKI, rot=9 + 3 * math.sin(t * 17), face="strain", skis=SK, sweat=True)
        g["hl"] = (g["x"] - 70, g["y"] + 112 + 8 * math.sin(t * 21))
        g["hr"] = (g["x"] + 120, g["y"] - 40 + 10 * math.sin(t * 19))
        return g
    if t < T_GLAND:
        p = seg(t, T_SPR, T_GLAND)
        x, y = arc(eio(p), (650 + D_SPR, YG_SKI), (PILE_X - 30, 1600), 210)
        g.update(x=x, y=y, rot=lerp(0, 172, eio(p)), ex="shock", skis=SK)
        g["hl"] = (x - 130, y - 50)
        g["hr"] = (x + 130, y - 60)
        return g
    if t < T_GPOP1:
        g.update(x=PILE_X - 30, y=1600, rot=172 + 6 * math.sin(t * 32), ex="shock", skis=SK, buried=True)
        return g
    if t < T_GJ0:
        p = eout(seg(t, T_GPOP1, T_GPOP1 + 0.2))
        y = lerp(1600, PILE_TOP - GR + 14, p) - 40 * math.sin(math.pi * p)
        g.update(x=PILE_X - 30, y=y, rot=lerp(172, 360, p), ex="angry", cap=1.0, snow=0.8 * (1 - seg(t, T_GPOP1 + 0.45, T_GPOP1 + 0.7)))
        g["red"] = 0.6 * seg(t, T_GPOP1 + 0.3, T_GPOP1 + 0.6)
        g["look"] = (-0.8, -0.8)
        g["rot"] += wob(t, T_GPOP1 + 0.45, 0.3, 10, 40)
        if t > T_GPOP1 + 0.2:
            g["hl"] = (g["x"] - 118, g["y"] + 36)
            g["hr"] = (g["x"] + 118, g["y"] + 36)
        return g
    if t < T_GRAB:
        y0 = PILE_TOP - GR + 14
        hg = g_hang(T_GRAB, chair(T_GRAB))
        if t < T_GJ0 + 0.1:
            g.update(x=PILE_X - 30, y=y0 + 14 * seg(t, T_GJ0, T_GJ0 + 0.1), sx=1.1, sy=0.88, ex="angry", red=0.6, cap=1.0, look=(-0.6, -1))
            return g
        p = seg(t, T_GJ0 + 0.1, T_GRAB)
        x, y = arc(eout(p), (PILE_X - 30, y0), (hg["x"], hg["y"]), 70)
        g.update(x=x, y=y, ex="angry", red=0.6, cap=1.0, look=(0, -1), sy=1 + 0.1 * math.sin(math.pi * p))
        g["hl"] = (lerp(x - 110, hg["hands"][0][0], p), lerp(y - 40, hg["hands"][0][1], p))
        g["hr"] = (lerp(x + 110, hg["hands"][1][0], p), lerp(y - 40, hg["hands"][1][1], p))
        return g
    if t < T_NOFF:
        hg = g_hang(t, c)
        g.update(x=hg["x"], y=hg["y"], face="strain", red=0.45, cap=1.0, sweat=True)
        g["hl"], g["hr"] = hg["hands"]
        return g
    if t < T_DROP:
        hg = g_hang(T_NOFF, chair(T_NOFF))
        p = ein(seg(t, T_NOFF, T_DROP))
        x, y = lerp(hg["x"], PILE_X - 40, p), lerp(hg["y"], 1790, p)
        g.update(x=x, y=y, ex="shock", cap=1.0, rot=-12 * p)
        g["hl"], g["hr"] = (hg["hands"][0][0] + (x - hg["x"]), hg["hands"][0][1] + (y - hg["y"])), (hg["hands"][1][0] + (x - hg["x"]), hg["hands"][1][1] + (y - hg["y"]))
        g["buried"] = p > 0.7
        return g
    if t < T_GHEAD:
        g.update(x=PILE_X - 40, y=1800, buried=True, hidden=True)
        return g
    if t < T_GHOP0:
        p = eback(seg(t, T_GHEAD, T_GHEAD + 0.18))
        g.update(x=PILE_X - 40, y=lerp(1800, 1585, p), buried=True, cap=1.0, snow=0.5 * (1 - seg(t, T_GHEAD + 0.3, T_GHEAD + 0.6)))
        g["look"] = (0, 0)
        if T_UPLOOK0 <= t < T_UPLOOK1:
            g["look"] = (0.8, -1)
            g["ex"] = "shock"
        elif T_GL2_0 <= t < T_GL2_1 + 0.1:
            g["face"] = "glare"
            g["look"] = (1, 0)
        return g
    if t < T_GHOP1:
        p = seg(t, T_GHOP0, T_GHOP1)
        x, y = arc(eio(p), (PILE_X - 40, 1585), (LINE_X, YG), 290)
        g.update(x=x, y=y, rot=-22 * math.sin(math.pi * p), ex="angry", cap=1 - seg(t, T_GHOP0, T_GHOP0 + 0.12), look=(-1, 0.2))
        g["buried"] = p < 0.15
        g["hl"] = (x - 120, y - 40)
        g["hr"] = (x + 120, y - 40)
        return g
    if t < T_L2:
        g.update(x=LINE_X, y=YG, ex="smug", look=(1, 0.3))
        g["sx"], g["sy"] = squash(t, T_GHOP1, 0.25, 0.16)
        if T_BUMP - 0.06 <= t < T_BUMP + 0.2:
            k = math.sin(math.pi * seg(t, T_BUMP - 0.06, T_BUMP + 0.2))
            g["x"] += 40 * k
            g["rot"] = 10 * k
            g["ex"] = "angry"
        g["y"] += -4 * abs(math.sin(t * 5)) if t > T_BUMP + 0.3 else 0
        g["hl"] = (g["x"] - 34, g["y"] + 66)
        g["hr"] = (g["x"] + 40, g["y"] + 60)
        return g
    if t < T_YANK:
        cc = c
        x, y = to_w(cc, 0, G_SEAT)
        g.update(x=x, y=y, rot=cc["phi"], layer="ride")
        g["sx"], g["sy"] = squash(t, T_L2, 0.3, 0.16)
        if t < T_GSEE:
            g["ex"] = "smug"
            g["look"] = (1, 0.4)
            g["hr"] = (x + 128 + 14 * math.sin(t * 15), y - 74)
            g["hl"] = to_w(cc, -130, G_SEAT + 70)
        elif t < T_GSEE + 0.14:
            g["ex"] = "shock"
            g["look"] = (1, 1)
            g["hr"] = (x + 120, y - 40)
            g["hl"] = to_w(cc, -130, G_SEAT + 70)
        else:
            g["ex"] = "shock"
            g["look"] = (0.6, 0.8)
            g["red"] = 0.25
            g["hl"] = g_l2w(g, -132, -84)
            g["hr"] = g_l2w(g, 132, -84)
            g["sweat"] = True
        return g
    if t < T_ORB0:
        cy = chair(T_YANK)
        x0, y0 = to_w(cy, 0, G_SEAT)
        p = seg(t, T_YANK, T_ORB0)
        x, y = arc(eio(p), (x0, y0), (KNOT[0] + R0, KNOT[1] - 40), -60)
        g.update(x=x, y=y, rot=-260 * eio(p), ex="shock", red=0.2)
        g["hl"] = g_l2w(g, -132, -84)
        g["hr"] = g_l2w(g, 132, -84)
        return g
    if t < T_SMACK:
        p = seg(t, T_ORB0, T_SMACK)
        th = 4 * math.pi * p ** 1.3
        r = lerp(R0, 70, p)
        g.update(x=KNOT[0] + r * math.cos(th), y=KNOT[1] - 40 + 0.14 * r * math.sin(th), rot=-260 - math.degrees(th) * 0.5,
                 ex="shock", ds=1 + 0.07 * math.sin(th), layer="front" if math.sin(th) > 0 else "back")
        g["hl"] = g_l2w(g, -132, -84)
        g["hr"] = g_l2w(g, 132, -84)
        return g
    if t < T_TICK3:
        g.update(x=KNOT[0] + 14, y=KNOT[1] - 40, layer="front", tied=1.0)
        g["sx"], g["sy"] = squash(t, T_SMACK, 0.4, 0.3)
        if t < T_SMACK + 0.85:
            g["face"] = "dizzy"
        else:
            g["face"] = "sulk"
        return g
    if t < T_UNW1:
        p = seg(t, T_TICK3, T_UNW1)
        g.update(x=lerp(KNOT[0] + 14, WX + 175, eio(p)), y=lerp(KNOT[1] - 40, YG, eio(p)) - 60 * math.sin(math.pi * p),
                 rot=720 * eio(p), face="dizzy" if p < 0.6 else None, ex="grumpy", layer="front", tied=1 - seg(t, T_TICK3, T_TICK3 + 0.25))
        return g
    if t < T_WALK1:
        p = seg(t, T_UNW1, T_WALK1)
        g.update(x=lerp(WX + 175, 640, p), y=YG - 46 * abs(math.sin(3 * math.pi * p)), ex="grumpy", look=(1, 0))
        g["rot"] = 6 * math.sin(3 * math.pi * p)
        return g
    if t < T_L3:
        g.update(x=640, y=YG, ex="grumpy", look=(-1, 0))
        g["sx"], g["sy"] = squash(t, T_WALK1, 0.22, 0.12)
        if t < T_SIDE1:
            g["face"] = "glare"
            g["hl"] = (g["x"] - 134, g["y"] + 4)
            g["hr"] = (g["x"] + 110, g["y"] + 50)
        elif t < T_HMPH0:
            g["ex"] = "suspicious"
            g["look"] = (-1, 0)
        elif t < T_HMPH1:
            g["ex"] = "grumpy"
            g["look"] = (1, -0.5)
            g["rot"] = -7 * math.sin(math.pi * seg(t, T_HMPH0, T_HMPH0 + 0.2)) - 4
            g["hl"] = (g["x"] - 34, g["y"] + 66)
            g["hr"] = (g["x"] + 40, g["y"] + 60)
        elif t < T_NOD:
            g["ex"] = "shock"
            g["look"] = (-1, -0.7)
        else:
            g["ex"] = "grumpy"
            g["look"] = (-0.5, 0)
            g["sx"], g["sy"] = squash(t, T_NOD, 0.2, 0.12)
            g["x"] = lerp(640, LINE_X + 60, eio(seg(t, T_SHIFT0, T_SHIFT1)))
        return g
    # ---- lap 3 ride
    x, y = to_w(c, 60, G_SEAT)
    g.update(x=x, y=y, rot=c["phi"], layer="ride", ex="grumpy", look=(-0.4, 0))
    g["sx"], g["sy"] = squash(t, T_L3, 0.35, 0.14)
    if t < T_L3 + 0.7:
        g["sx"] *= 0.94
    elif t < T_STOP:
        g["face"] = "bliss"
        g["look"] = (0, -0.3)
    elif t < T_CATCH:
        g["ex"] = "shock"
        g["look"] = (-1, 0.6)
    elif t < T_PULL1:
        g["face"] = "strain"
        g["red"] = 0.3
        g["sweat"] = True
    elif t < T_VIEW:
        g["ex"] = "grumpy"
        g["look"] = (-0.6, 0.2)
        g["sweat"] = True
    else:
        g["face"] = "bliss"
    g["hat"] = 0.2
    g["tail"] = False
    if t < T_STOP:
        g["hl"] = to_w(c, -60, G_SEAT + 80)
        g["hr"] = to_w(c, 175, G_SEAT + 70)
    elif t < T_SLIP0 + 0.2:
        g["hl"] = to_w(c, -40, G_SEAT + 60)
        g["hr"] = to_w(c, 175, G_SEAT + 70)
    else:
        g["hr"] = to_w(c, 175, G_SEAT + 70)
    return g


def n_base():
    return dict(x=0.0, y=YN, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0), hands=[], skis=None,
                snow=0.0, cap=0.0, buried=False, layer="w", hidden=False, ds=1.0, sweat=False)


def n_state(t, c, g):
    n = n_base()
    SK = (40, NR + 10, -14.0, 1)
    if t < T_X:
        p = eout(seg(t, 0, T_X))
        n.update(x=lerp(60, 400, p), y=YN_SKI, rot=10 * math.sin(math.pi * p), face="frown", look=(1, 0), skis=(40, NR + 10, 0.0, 1))
        return n
    if t < T_TUG0:
        n.update(x=400, y=YN_SKI, look=(1, 0), skis=(40, NR + 10, -14 * eout(seg(t, T_X, T_X + 0.12)), 1))
        n["sx"], n["sy"] = squash(t, T_X, 0.25, 0.16)
        n["face"] = "frown" if t >= T_GL0 else "gasp"
        n["hands"] = [(n["x"] - 112, n["y"] + 30), (n["x"] + 112, n["y"] + 30)]
        return n
    if t < T_SPR:
        d = tug_d(t)
        n.update(x=400 + d, y=YN_SKI, rot=-9 + 3 * math.sin(t * 19), face="squish", skis=SK, sweat=True)
        n["hands"] = [(n["x"] - 110, n["y"] - 30 + 12 * math.sin(t * 22)), (n["x"] + 50, n["y"] + 104)]
        return n
    if t < T_SC1:
        p = eout(seg(t, T_SPR, T_SC1))
        n.update(x=lerp(400 + D_SPR, 260, p), y=YN_SKI, rot=16 * math.sin(math.pi * p), face="gasp", skis=SK)
        n["hands"] = [(n["x"] - 100, n["y"] - 90), (n["x"] + 100, n["y"] - 96)]
        return n
    if t < T_NOFF:
        lx, ly = n_ride_local(t)
        x, y = to_w(c, lx, ly)
        n.update(x=x, y=y, rot=c["phi"], layer="ride", skis=(10, NR + 16, 0.0, 1))
        n["sx"], n["sy"] = squash(t, T_SC1, 0.3, 0.2)
        if t < T_SC1 + 0.22:
            n["face"] = "gasp"
        elif t < T_GRAB - 0.32:
            n["ex"] = "joy"
            n["hands"] = [to_w(c, lx - 100, ly + 60), (x + 104 + 14 * math.sin(t * 16), y - 70)]
        elif t < T_GRAB + 0.12:
            n["face"] = "gasp"
            n["look"] = (1, 1)
            n["hands"] = [to_w(c, lx - 100, ly + 60), to_w(c, lx + 100, ly + 60)]
        else:
            n["ex"] = "nervous"
            n["hands"] = [to_w(c, lx - 96, ly + 70), to_w(c, lx + 96, ly + 70)]
            n["sweat"] = True
        return n
    if t < T_DROP:
        c0 = chair(T_NOFF)
        lx, ly = n_ride_local(T_NOFF)
        x0, y0 = to_w(c0, lx, ly)
        p = ein(seg(t, T_NOFF, T_DROP))
        x, y = lerp(x0, PILE_X + 90, p), lerp(y0, 1790, p)
        n.update(x=x, y=y, rot=c0["phi"] + 60 * p, face="gasp")
        n["hands"] = [(x - 90, y - 90), (x + 90, y - 90)]
        n["buried"] = p > 0.7
        return n
    if t < T_NHEAD:
        n.update(x=PILE_X + 90, y=1800, hidden=True, buried=True)
        return n
    if t < T_NHOP0:
        p = eback(seg(t, T_NHEAD, T_NHEAD + 0.18))
        n.update(x=PILE_X + 90, y=lerp(1800, 1596, p), buried=True, cap=1.0, snow=0.5 * (1 - seg(t, T_NHEAD + 0.3, T_NHEAD + 0.6)), face="frown")
        if T_UPLOOK0 <= t < T_UPLOOK1:
            n["face"] = "gasp"
            n["look"] = (0.8, -1)
        elif T_GL2_0 <= t:
            n["face"] = "frown"
            n["look"] = (-1, 0)
        return n
    if t < T_NHOP1:
        p = seg(t, T_NHOP0, T_NHOP1)
        x, y = arc(eio(p), (PILE_X + 90, 1596), (690, YN), 250)
        n.update(x=x, y=y, rot=20 * math.sin(math.pi * p), face="frown", cap=1 - seg(t, T_NHOP0, T_NHOP0 + 0.12), look=(-1, 0))
        n["buried"] = p < 0.15
        n["hands"] = [(x - 104, y - 40), (x + 104, y - 40)]
        return n
    if t < T_BUMP:
        n.update(x=690, y=YN, face="frown", look=(-1, 0))
        n["sx"], n["sy"] = squash(t, T_NHOP1, 0.25, 0.2)
        return n
    if t < T_NSIT:
        p = seg(t, T_BUMP, T_NSIT)
        x, y = arc(eout(p), (690, YN), (750, YNF + 8), 60)
        n.update(x=x, y=y, rot=-200 * eout(p), face="gasp", layer="front")
        return n
    if t < T_RUN0:
        n.update(x=750, y=YNF + 8, layer="front", sy=0.92, sx=1.06)
        sxq, syq = squash(t, T_NSIT, 0.25, 0.2)
        n["sx"] *= sxq
        n["sy"] *= syq
        tl = g_l2w(g, *hat_tail_local(g)) if g["layer"] == "ride" or t < T_L2 else None
        if t < T_NOTICE:
            n["face"] = "frown"
            n["look"] = (-1, -0.6) if t < T_L2 + 0.4 else (-0.2, -1)
        elif t < T_NGRAB:
            n["face"] = "excited"
            n["look"] = (0, -1)
            if tl:
                hx, hy = tl[0] + 6, tl[1] + 76
                k = eout(seg(t, T_NOTICE + 0.05, T_NGRAB))
                n["hands"] = [(lerp(n["x"] + 60, hx, k), lerp(n["y"] - 20, hy, k))]
        else:
            n["face"] = "excited"
            n["look"] = (0.4, -1)
            hx, hy = tl[0] + 6, tl[1] + 76
            n["hands"] = [(hx, hy)]
        return n
    if t < T_RUN1:
        p = eio(seg(t, T_RUN0, T_RUN1))
        x = lerp(750, WX + 130, p)
        y = YNF + 8 - 30 * abs(math.sin(4 * math.pi * p))
        n.update(x=x, y=y, layer="front", face="excited", look=(-1, 0), rot=-8)
        n["hands"] = [(x + 96, y - 84)]
        return n
    if t < T_TIE1:
        p = seg(t, T_TIE0, T_TIE1)
        th = 2 * math.pi * p
        x = WX + 130 * math.cos(th)
        y = lerp(YNF + 8, YN, math.sin(math.pi * p) * 0.5 + 0.5 * p) + 40 * math.sin(th)
        n.update(x=x, y=y, layer="front" if math.sin(th) >= 0 else "back", face="excited", look=(-1, 0))
        n["hands"] = [(WX + 36 * math.cos(th), KNOT[1] + 8 * math.sin(th))]
        return n
    if t < T_ORB0:
        p = eio(seg(t, T_TIE1, T_BACK1))
        x, y = lerp(WX + 130, 360, p), lerp(YN, YNF + 8, p)
        n.update(x=x, y=y, layer="front", face="whistle" if t < T_BACK1 + 0.05 else "excited", look=(1, -0.8))
        return n
    if t < T_SMACK + 0.05:
        n.update(x=360, y=YNF + 8, layer="front", face="gasp", look=(1, -0.3))
        if g["layer"] == "front" and abs(g["x"] - 360) < 240:
            n["sy"] = 0.5
            n["sx"] = 1.3
            n["y"] = YNF + 8 + NR * 0.5
            n["face"] = "squish"
        return n
    if t < T_TICK3:
        n.update(x=360, y=YNF + 8, layer="front")
        if t < T_NLAUGH1:
            n["face"] = "laugh"
            n["rot"] = 6 * math.sin(t * 30)
            n["y"] -= 6 * abs(math.sin(t * 30))
            n["hands"] = [(n["x"] - 110, n["y"] - 30), (n["x"] + 30, n["y"] + 80)]
        elif t < T_NGONE + 0.25:
            n["face"] = "gasp"
            n["look"] = (1, -1)
        else:
            n["face"] = "soft"
            n["look"] = (1, -0.6)
            n["sy"] = 0.95
        return n
    if t < T_UNW1:
        n.update(x=360, y=YNF + 8, layer="front", face="frown", look=(-1, -0.3))
        return n
    if t < T_UNW1 + 0.5:
        p = seg(t, T_UNW1, T_UNW1 + 0.5)
        x, y = arc(eio(p), (360, YNF + 8), (410, YN), 90)
        n.update(x=x, y=y, face="frown", look=(1, 0), layer="front" if p < 0.5 else "w")
        return n
    if t < T_L3:
        n.update(x=410, y=YN, face="frown", look=(1, 0))
        n["sx"], n["sy"] = squash(t, T_UNW1 + 0.5, 0.22, 0.14)
        if T_SIDE0 <= t < T_SIDE1:
            n["hands"] = [(n["x"] - 100, n["y"] + 50), (n["x"] + 122, n["y"] + 6)]
        elif t < T_NLOOK + 0.15:
            n["face"] = "gasp"
            n["look"] = (-1, -0.8)
        elif t < T_POINT0:
            n["face"] = "soft"
            n["look"] = (1, -0.2)
        elif t < T_POINT1:
            n["face"] = "soft"
            q = seg(t, T_POINT0, T_POINT1)
            if q < 0.4:
                n["hands"] = [(n["x"] - 124, n["y"] - 96)]
                n["look"] = (-1, -0.8)
            elif q < 0.7:
                n["hands"] = [(n["x"] + 128, n["y"] - 20)]
                n["look"] = (1, 0)
            else:
                n["hands"] = [(n["x"] + 30, n["y"] + 40)]
                n["look"] = (1, -0.3)
        elif t < T_NOD:
            n["face"] = "soft"
            n["look"] = (1, -0.3)
        else:
            n["face"] = "excited"
            n["look"] = (1, -0.3)
            n["x"] = lerp(410, LINE_X - 130, eio(seg(t, T_SHIFT0 + 0.03, T_SHIFT1)))
        return n
    # ---- lap 3 ride
    if t < T_SLIP0:
        x, y = to_w(c, -130, N_SEAT)
        n.update(x=x, y=y, rot=c["phi"] + 5, layer="ride")
        n["sx"], n["sy"] = squash(t, T_L3, 0.35, 0.2)
        if t < T_L3 + 0.5:
            n["ex"] = "joy"
            n["sx"] *= 0.94
        elif t < T_STOP:
            n["face"] = "happy"
            n["look"] = (1, -0.3)
            n["hands"] = [to_w(c, -230, N_SEAT + 60)]
        else:
            n["face"] = "gasp"
        return n
    if t < T_CATCH:
        p = ein(seg(t, T_SLIP0, T_CATCH))
        x, y = to_w(c, lerp(-130, -250, p), lerp(N_SEAT, N_SEAT + 200, p))
        n.update(x=x, y=y, rot=c["phi"] - 40 * p, face="gasp", layer="ride")
        n["hands"] = [(x + 60, y - 110)]
        return n
    if t < T_PULL1:
        hx, hy = dangle_hand(t, c)
        L = NR + 34
        psi = math.radians(22 * math.sin(6 * (t - T_CATCH)) * math.exp(-1.0 * (t - T_CATCH)))
        x, y = hx - L * math.sin(psi), hy + L * math.cos(psi)
        if t >= T_PULL0:
            k = eio(seg(t, T_PULL0, T_PULL1))
            sx_, sy_ = to_w(c, -125, N_SEAT)
            x, y = lerp(x, sx_, k), lerp(y, sy_, k)
        n.update(x=x, y=y, rot=math.degrees(psi) * 0.6, ex="nervous" if t < T_PULL0 else None, face=None if t < T_PULL0 else "squish",
                 layer="ride", sweat=True)
        n["hands"] = [(hx, hy)]
        return n
    x, y = to_w(c, -125, N_SEAT)
    n.update(x=x, y=y, rot=c["phi"] + 4, layer="ride")
    if t < T_VIEW:
        n["face"] = "soft"
        n["sweat"] = True
        n["look"] = (1, -0.2)
    elif t < T_LEAN:
        n["face"] = "happy"
        n["look"] = (0.3, -0.6)
    else:
        n["ex"] = "joy"
        k = eio(seg(t, T_LEAN, T_LEAN + 0.4))
        n["rot"] += 10 * k
        n["x"] += 14 * k
    return n


def dangle_hand(t, c):
    """grumpo's left hand holding nibbo (world)."""
    return to_w(c, -150, G_SEAT + 150)


def hat_tail_local(g):
    yb = hat_yb(g["hat"])
    hw = math.sqrt(max(10.0, HAT_R ** 2 - yb ** 2))
    return hw - 8, yb - 4


# ================================================================ drawing
def draw_grumpo(ctx, g, t):
    if g.get("hidden"):
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    s = GS * g.get("ds", 1.0)
    o = []
    if g.get("skis"):
        lx, ly, lr, td = g["skis"]
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">{skis_pair(lx, ly, lr, "#ff8a2a", td)}</g>')
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, s, ex, g.get("red", 0.0), "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, s, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    hat_svg, _ = beanie(g["hat"], t, g.get("roll", 0))
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*g["sx"]:.3f} {s*g["sy"]:.3f})">{hat_svg}</g>')
    if g.get("tail") and g["hat"] > 0.99:
        o.append(yarn_tail(g_l2w(g, *hat_tail_local(g)), t))
    o.append(snow_face(x, y, rot, g.get("snow", 0), s))
    o.append(snow_cap(x, y - 30, rot, s, g.get("cap", 0)))
    if g.get("sweat"):
        o.append(sweat(x + 118, y - 60, (t * 1.7) % 1))
        o.append(sweat(x - 120, y - 40, (t * 1.7 + 0.5) % 1))
    if g.get("tied", 0) > 0:
        op = g["tied"]
        for k, (yy, b) in enumerate([(-70, 18), (-10, 24), (50, 22), (96, 14)]):
            w = math.sqrt(max(0, (GR + 4) ** 2 - yy ** 2))
            o.append(f'<g opacity="{op:.2f}" transform="translate({x:.1f} {y:.1f})"><path d="M{-w:.1f} {yy-6} Q 0 {yy+b} {w:.1f} {yy-6}" fill="none" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
                     f'<path d="M{-w:.1f} {yy-6} Q 0 {yy+b} {w:.1f} {yy-6}" fill="none" stroke="#e2423a" stroke-width="6" stroke-linecap="round"/></g>')
    return "".join(o)


def g_arms(g):
    if g.get("hidden"):
        return ""
    o = []
    gx, gy_ = g["x"], g["y"]
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        if hp[1] < gy_ - 60:
            o.append(arm(gx + side * GR * 0.72, gy_ - 46, hp[0], hp[1], INK, 12, -10))
        else:
            o.append(arm(gx + side * GR * 0.86, gy_ + 30, hp[0], hp[1], INK, 12, 14))
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is not None:
            o.append(hand(hp[0], hp[1], GFILL, 16))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if n.get("hidden"):
        return ""
    x, y, rot = n["x"], n["y"], n["rot"]
    o = []
    if n.get("skis"):
        lx, ly, lr, td = n["skis"]
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">{skis_pair(lx, ly, lr, "#2f8fe0", td)}</g>')
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex or "none", rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n.get("snow", 0) > 0:
        k = n["snow"]
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})" opacity="{cl(k*1.4):.2f}">'
                 '<circle cx="-30" cy="0" r="30" fill="#ffffff" stroke="#c9b3cf" stroke-width="4"/><circle cx="20" cy="18" r="34" fill="#ffffff" stroke="#c9b3cf" stroke-width="4"/>'
                 '<circle cx="34" cy="-22" r="24" fill="#ffffff" stroke="#c9b3cf" stroke-width="4"/></g>')
    if n.get("cap", 0) > 0:
        o.append(snow_cap(x, y + 30, rot, 0.78, n["cap"]))
    if n.get("sweat"):
        o.append(sweat(x + 100, y - 70, (t * 1.9) % 1))
    return "".join(o)


def n_arms(n):
    if n.get("hidden") or not n["hands"]:
        return ""
    o = []
    for (hx, hy) in n["hands"]:
        side = -1 if hx < n["x"] else 1
        o.append(arm(n["x"] + side * NR * 0.8, n["y"] + 10, hx, hy, NS, 9, -6 if hy < n["y"] else 10))
    for (hx, hy) in n["hands"]:
        o.append(hand(hx, hy, NB, 13))
    return "".join(o)


def static_skis(t):
    o = []
    if t >= T_GPOP1 + 0.05:
        bx, by = PILE_X - 150, PILE_TOP - 40
        o.append(ski(bx - 22, by, -96, "#ff8a2a", 270, 1) + ski(bx + 24, by - 6, -82, mix_hex("#ff8a2a", "#1a1a30", 0.25), 270, 1))
    if t >= T_DROP + 0.08:
        p = eback(seg(t, T_DROP + 0.08, T_DROP + 0.3))
        bx, by = PILE_X + 210, PILE_TOP - 50 + 60 * (1 - p)
        o.append(f'<g opacity="{cl(p*3):.2f}">' + ski(bx - 10, by, -66, "#2f8fe0", 260, 1) + ski(bx + 10, by, -114, mix_hex("#2f8fe0", "#1a1a30", 0.25), 260, 1) + '</g>')
    return "".join(o)


def yarn_layer(t, g, n):
    """the unravelled yarn: hat -> nibbo hand / knot."""
    if t < T_NGRAB or t >= T_TICK3 + 0.2:
        return ""
    if g.get("hidden"):
        return ""
    hp = g_l2w(g, *hat_tail_local(g)) if t < T_YANK else g_l2w(g, 0, -150)
    if t < T_TIE0:
        h = n["hands"][0] if n["hands"] else (n["x"], n["y"])
        return yarn(hp, h, 90, 10, t)
    if t < T_TIE1:
        h = n["hands"][0] if n["hands"] else KNOT
        return yarn(hp, h, 80, 8, t)
    if t < T_YANK:
        slack = 90 * (1 - seg(t, T_TIE1, T_YANK))
        return yarn(hp, KNOT, slack, 6 * (1 - seg(t, T_TIE1, T_YANK)), t)
    if t < T_SMACK:
        return yarn(hp, (KNOT[0] + (14 if g["layer"] == "front" else -14), KNOT[1]), 0, 0, t)
    return ""


# ================================================================ camera
CK = [(0.0, (500, 1160, 1.34)), (1.0, (500, 1165, 1.38)), (2.2, (490, 1168, 1.36)), (2.6, (600, 1215, 1.28)),
      (3.2, (720, 1250, 1.28)), (T_GRAB - 0.2, (800, 1255, 1.30)), (T_NOFF, (860, 1280, 1.30)), (T_DROP + 0.3, (930, 1360, 1.38)),
      (T_GL2_1, (950, 1380, 1.42)), (T_GHOP1, (640, 1240, 1.32)), (T_L2, (590, 1220, 1.34)), (T_NOTICE, (680, 1215, 1.28)),
      (T_RUN1, (440, 1235, 1.24)), (T_YANK - 0.05, (575, 1215, 1.12)), (T_ORB0 + 0.2, (380, 1240, 1.22)), (T_SMACK, (270, 1255, 1.3)),
      (T_NGONE + 0.3, (300, 1255, 1.32)), (T_UNW1, (330, 1240, 1.30)), (T_WALK1, (520, 1235, 1.36)), (T_POINT1, (520, 1240, 1.42)),
      (T_L3 - 0.2, (520, 1225, 1.36)), (T_L3 + 0.3, (540, 1200, 1.34))]
SHAKES = [(T_X, 8, 0.25), (T_SPR, 10, 0.3), (T_GLAND, 10, 0.3), (T_SC1, 5, 0.2), (T_GRAB, 6, 0.2), (T_DROP, 22, 0.5),
          (T_GHOP1, 6, 0.2), (T_BUMP, 6, 0.2), (T_YANK, 12, 0.3), (T_SMACK, 18, 0.45), (T_L3, 6, 0.2), (T_STOP, 16, 0.5)]


def key_cam(t):
    k0 = CK[0]
    cx, cy, z = CK[-1][1]
    for k1 in CK[1:]:
        if t <= k1[0]:
            p = eio(seg(t, k0[0], k1[0]))
            a, b = k0[1], k1[1]
            cx, cy, z = lerp(a[0], b[0], p), lerp(a[1], b[1], p), lerp(a[2], b[2], p)
            break
        k0 = k1
    return cx, cy, z


def ride_cam(t):
    c = chair(t)
    gx, gy = to_w(c, 0, 220)
    if t < T_STOP:
        z = lerp(1.34, 1.3, seg(t, T_L3, T_STOP))
        return gx + 20, gy - (1230 - 960) / z, z
    if t < T_VIEW:
        z = lerp(1.3, 1.42, eio(seg(t, T_STOP, T_STOP + 0.5)))
        return gx - 20, gy + 40 - (1200 - 960) / z, z
    k = eio(seg(t, T_VIEW, T_VIEW + 2.2))
    z = lerp(1.42, 1.14, k)
    return gx - 20 + 160 * k, gy + 40 * (1 - k) - lerp(1200, 1230, k) / z + 960 / z, z


def camera(t):
    if t < T_L3 + 0.3:
        cx, cy, z = key_cam(t)
        cy -= 95
    else:
        a = list(key_cam(T_L3 + 0.3))
        a[1] -= 95
        b = ride_cam(t)
        k = eio(seg(t, T_L3 + 0.3, T_L3 + 1.3))
        cx, cy, z = (lerp(a[i], b[i], k) for i in range(3))
    amp = 0
    for t0, a_, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a_ * (1 - (t - t0) / d))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


def clock_label(t):
    if t < T_TICK2:
        return "4:57 PM", 0.0
    if t < T_TICK3:
        return "4:58 PM", T_TICK2
    if t < T_STOP:
        return "4:59 PM", T_TICK3
    return "5:00 PM", T_STOP


# ================================================================ frame
def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    c = chair(t)
    g = g_state(t, c)
    n = n_state(t, c, g)

    L = [world_back(t)]
    backs, ws, fronts, rides, buried = [], [], [], [], []
    for who, st in (("g", g), ("n", n)):
        svg = (draw_grumpo(ctx, st, t) + g_arms(st)) if who == "g" else (draw_nibbo(ctx, st, t) + n_arms(st))
        if st["layer"] == "ride":
            rides.append(svg)
        elif st.get("buried"):
            buried.append(svg)
        elif st["layer"] == "back":
            backs.append(svg)
        elif st["layer"] == "front":
            fronts.append(svg)
        else:
            ws.append(svg)

    chair_svg = chair_back(c) + "".join(rides) + chair_front(c)
    if c["back"]:
        L.append(chair_svg)
    L += backs
    coils = 0.0
    coil_op = 1.0
    if t >= T_TIE0:
        coils = seg(t, T_TIE0, T_TIE1)
    if t >= T_ORB0:
        coils = 1 + seg(t, T_ORB0, T_SMACK)
    if t >= T_TICK3:
        coil_op = 1 - seg(t, T_TICK3, T_TICK3 + 0.3)
    L.append(cables(t))
    L.append(wheel(t, 0, coils if coil_op > 0 else 0, coil_op))
    L.append(platform())
    L.append(yarn_heap(seg(t, T_TICK3 + 0.15, T_TICK3 + 0.35)))
    L.append(shadow(LINE_X + 10, G + 6, 150, 0.4))
    L += buried
    L.append(pile(t))
    L.append(static_skis(t))
    for st, R in ((g, GR), (n, NR)):
        if st["layer"] == "w" and not st.get("buried") and not st.get("hidden") and abs(st["y"] - (G - R)) < 70 and st["x"] < EDGE:
            L.append(shadow(st["x"], G + 6, R * 1.05, 1.0))
    if not c["back"]:
        L.append(chair_svg)
    L += ws
    for st, R in ((g, GR), (n, NR)):
        if st["layer"] == "front" and abs(st["y"] - (FRONT - R)) < 80 and st["x"] < EDGE:
            L.append(shadow(st["x"], FRONT + 8, R * 1.05, 1.0))
    L += fronts
    L.append(yarn_layer(t, g, n))

    # ---------------- FX
    FX = []
    FX.append(impact(530, 1470, seg(t, T_X, T_X + 0.25)))
    if T_GL0 + 0.05 <= t < T_GL1:
        FX.append(zap(430, 610, 1330, t, 1 - seg(t, T_GL1 - 0.15, T_GL1)))
    if T_TUG0 <= t < T_SPR:
        FX.append(sweat(525, 1400, ((t - T_TUG0) * 2.2) % 1))
    FX.append(impact(525, 1470, seg(t, T_SPR, T_SPR + 0.25), "#ffffff"))
    if T_SPR <= t < T_SC1:
        FX.append(speed_lines(n["x"] + 130, n["y"], 180, 0.9))
    if T_SPR <= t < T_GLAND:
        FX.append(speed_lines(g["x"] - 150, g["y"], 20, 0.8))
    FX.append(snowpuff(PILE_X - 30, PILE_TOP - 10, seg(t, T_GLAND, T_GLAND + 0.5), 1.2))
    FX.append(chunks(PILE_X - 30, PILE_TOP - 20, seg(t, T_GLAND, T_GLAND + 0.6), 12, 0.9, 4))
    FX.append(impact(260, 1400, seg(t, T_SC1, T_SC1 + 0.22), "#fff6a8"))
    FX.append(chunks(PILE_X - 30, PILE_TOP - 20, seg(t, T_GPOP1, T_GPOP1 + 0.5), 8, 0.7, 7))
    FX.append(symbol(PILE_X - 30, 1300, "!", seg(t, T_GPOP1 + 0.25, T_GPOP1 + 0.85)))
    FX.append(chunks(PILE_X - 20, 1500, seg(t, T_GPOP1 + 0.45, T_GPOP1 + 0.9), 8, 0.6, 9))
    FX.append(impact(g["x"], g["y"] - 130, seg(t, T_GRAB, T_GRAB + 0.2), "#ffffff") if T_GRAB <= t < T_GRAB + 0.2 else "")
    FX.append(symbol(n["x"] + 30, n["y"] - 190, "!", seg(t, T_GRAB - 0.3, T_GRAB + 0.3)) if T_GRAB - 0.3 <= t < T_GRAB + 0.3 else "")
    if T_NOFF <= t < T_DROP:
        FX.append(speed_lines(g["x"], g["y"] - 160, -90, 0.8))
        FX.append(speed_lines(n["x"], n["y"] - 150, -90, 0.8))
    FX.append(impact(PILE_X + 20, PILE_TOP - 10, seg(t, T_DROP, T_DROP + 0.35), "#ffffff"))
    FX.append(snowpuff(PILE_X + 20, PILE_TOP - 10, seg(t, T_DROP, T_DROP + 0.7), 1.8))
    FX.append(chunks(PILE_X + 20, PILE_TOP - 30, seg(t, T_DROP, T_DROP + 0.9), 22, 1.3, 14))
    FX.append(chunks(PILE_X - 40, PILE_TOP - 10, seg(t, T_GHEAD, T_GHEAD + 0.45), 7, 0.6, 21))
    FX.append(chunks(PILE_X + 90, PILE_TOP - 10, seg(t, T_NHEAD, T_NHEAD + 0.45), 7, 0.6, 23))
    if T_GL2_0 + 0.04 <= t < T_GL2_1:
        FX.append(zap(PILE_X + 20, PILE_X + 40, 1560, t, 0) )
        FX.append(zap(PILE_X - 0, PILE_X + 60, 1575, t, 1 - seg(t, T_GL2_1 - 0.12, T_GL2_1)))
    # lap 2
    FX.append(snowpuff(PILE_X - 40, PILE_TOP - 10, seg(t, T_GHOP0, T_GHOP0 + 0.4), 0.8))
    FX.append(snowpuff(PILE_X + 90, PILE_TOP - 10, seg(t, T_NHOP0, T_NHOP0 + 0.4), 0.7))
    FX.append(impact(605, 1380, seg(t, T_BUMP, T_BUMP + 0.22)))
    if T_BUMP <= t < T_NSIT:
        FX.append(speed_lines(n["x"] - 120, n["y"], 10, 0.8))
    FX.append(snowpuff(750, FRONT, seg(t, T_NSIT, T_NSIT + 0.4), 0.6))
    FX.append(impact(LINE_X, 1360, seg(t, T_L2, T_L2 + 0.2), "#fff6a8"))
    if T_NOTICE <= t < T_NOTICE + 0.6:
        FX.append(symbol(n["x"], n["y"] - 170, "!", seg(t, T_NOTICE, T_NOTICE + 0.6)))
    if T_GSEE <= t < T_GSEE + 0.6:
        FX.append(symbol(g["x"] + 40, g["y"] - 220, "!", seg(t, T_GSEE, T_GSEE + 0.6)))
    if T_RUN0 <= t < T_RUN1:
        FX.append(speed_lines(n["x"] + 130, n["y"], 180, 0.8))
    if T_TIE0 <= t < T_TIE1 + 0.1:
        FX.append(glint(WX + 40, KNOT[1] - 10, seg(t, T_TIE1 - 0.1, T_TIE1 + 0.3), 0.8))
    if T_YANK <= t < T_YANK + 0.3:
        FX.append(impact(g["x"], g["y"] - 140, seg(t, T_YANK, T_YANK + 0.3), "#ffffff"))
    if T_YANK <= t < T_SMACK:
        ang = math.degrees(math.atan2(g["y"] - KNOT[1], g["x"] - KNOT[0])) + 90
        FX.append(speed_lines(g["x"] + 60 * math.cos(math.radians(ang)), g["y"], ang, 0.7))
    FX.append(impact(KNOT[0] + 20, KNOT[1] - 40, seg(t, T_SMACK, T_SMACK + 0.35)))
    if T_SMACK + 0.05 <= t < T_SMACK + 0.9:
        FX.append(stars_ring(KNOT[0] + 14, KNOT[1] - 220, t, 80))
    if T_NGONE <= t < T_NGONE + 0.7:
        FX.append(symbol(n["x"] + 10, n["y"] - 170, "!", seg(t, T_NGONE, T_NGONE + 0.7)))
    # lap 3
    if T_SIDE0 + 0.05 <= t < T_SIDE1:
        FX.append(zap(470, 560, 1330, t, 1 - seg(t, T_SIDE1 - 0.12, T_SIDE1)))
    if T_POINT0 <= t < T_POINT1 + 0.4:
        FX.append(symbol(n["x"], n["y"] - 175, "?", seg(t, T_POINT0, T_POINT1 + 0.4), "#ffffff"))
    if T_HMPH0 <= t < T_HMPH1:
        FX.append(f'<g opacity="{1 - seg(t, T_HMPH0, T_HMPH1):.2f}"><circle cx="{g["x"]+140 + 60*seg(t, T_HMPH0, T_HMPH1):.0f}" cy="{g["y"]+30:.0f}" r="{18 + 20*seg(t, T_HMPH0, T_HMPH1):.0f}" fill="#ffffff" stroke="#c9b3cf" stroke-width="4"/></g>')
    FX.append(impact(LINE_X, 1360, seg(t, T_L3, T_L3 + 0.2), "#fff6a8"))
    if T_L3 + 0.5 <= t < T_STOP:
        FX.append(heart(c["x"] - 40, c["y"] + 20, ((t - T_L3 - 0.5) / 1.4) % 1, 0.6))
    if T_STOP <= t < T_STOP + 0.5:
        FX.append(impact(c["x"], c["y"], seg(t, T_STOP, T_STOP + 0.35), "#ffffff"))
        FX.append(symbol(g["x"] + 30, g["y"] - 220, "!", seg(t, T_STOP, T_STOP + 0.6)))
    if T_CATCH <= t < T_CATCH + 0.25:
        hx, hy = dangle_hand(t, c)
        FX.append(impact(hx, hy, seg(t, T_CATCH, T_CATCH + 0.25), "#fff6a8"))
    if T_RELIEF <= t < T_RELIEF + 0.6:
        p = seg(t, T_RELIEF, T_RELIEF + 0.6)
        FX.append(f'<g opacity="{1-p:.2f}"><circle cx="{g["x"]+20+70*p:.0f}" cy="{g["y"]+80:.0f}" r="{16+22*p:.0f}" fill="#ffffff" stroke="#c9b3cf" stroke-width="4"/>'
                  f'<circle cx="{n["x"]-30-60*p:.0f}" cy="{n["y"]+70:.0f}" r="{12+18*p:.0f}" fill="#ffffff" stroke="#c9b3cf" stroke-width="4"/></g>')
    FX.append(heart((g["x"] + n["x"]) / 2, g["y"] - 230, seg(t, T_HEART, T_HEART + 1.3), 1.1))
    if t >= T_STOP:
        k = seg(t, T_STOP + 0.4, T_STOP + 1.4)
        for q in range(7):
            ph = (t * 0.35 + q / 7) % 1
            sx_ = c["x"] - 600 + q * 190 + 40 * math.sin(t + q)
            sy_ = c["y"] - 300 + ph * 1100
            FX.append(f'<circle cx="{sx_:.0f}" cy="{sy_:.0f}" r="{5 + q%3*2}" fill="#ffffff" opacity="{0.8*k:.2f}"/>')
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'{backdrop(cx, cy, t)}'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    lab, bt = clock_label(t)
    return overlay(svg, hook_title(t + 0.12, "The lift closes at 5,", "1 CHAIR LEFT!"),
                   counter(t, lab, "", bump_t=bt if bt > 0 else None))


# ================================================================ sound
def build_sfx():
    # ambience: cable hum + wind, lift clatter each time the chair passes the wheel
    sfx(0.0, "whoosh", 0.7, 1.1)
    sfx(0.0, "lift_hum", 0.25, 0.8)
    for k in range(int(T_STOP / 2.4) + 1):
        sfx(0.05 + k * 2.4, "lift_hum", 0.22, 0.8)
    for tt in (0.0, 5.0, 10.0, 15.0, 20.0):
        sfx(tt + 0.3, "wind", 0.3, 1.0)
    # --- lap 1
    sfx(0.02, "skate_glide", 0.6, 1.1); sfx(0.05, "skate_glide", 0.5, 0.9)
    sfx(T_X, "clack", 1.0, 0.9); sfx(T_X + 0.02, "blade_clack", 0.8, 1.1); sfx(T_X + 0.03, "bonk", 0.5, 1.2)
    sfx(T_GL0, "zap", 0.5, 1.2); sfx(T_GL0 + 0.05, "grumble", 0.6, 0.9)
    sfx(T_TUG0, "strain", 0.8, 0.9); sfx(T_TUG0 + 0.05, "strain", 0.6, 1.5)
    for k in range(5):
        sfx(T_TUG0 + 0.12 + k * 0.25, "creak", 0.6, 0.9 + 0.05 * k)
        sfx(T_TUG0 + 0.2 + k * 0.25, "rub_squeak", 0.4, 1.2)
    sfx(T_TUG0 + 0.6, "strain", 0.7, 0.95); sfx(T_TUG0 + 0.65, "strain", 0.5, 1.6)
    sfx(1.3, "seat_clack", 0.4, 1.0)  # chair rounding the wheel
    sfx(T_SPR, "sproing", 1.1, 1.0); sfx(T_SPR + 0.02, "twang", 0.7, 1.2); sfx(T_SPR + 0.04, "whoosh", 0.7, 1.2)
    sfx(T_SPR + 0.06, "yelp", 0.6, 1.6); sfx(T_SPR + 0.1, "gasp", 0.5, 0.85)
    sfx(T_SC1, "seat_clack", 1.0, 0.9); sfx(T_SC1 + 0.02, "thunk", 0.7, 1.1); sfx(T_SC1 + 0.05, "plop", 0.5, 1.3)
    sfx(T_GLAND, "snow_thump", 1.1, 0.8); sfx(T_GLAND + 0.03, "mff", 0.7, 0.8)
    sfx(T_SC1 + 0.3, "laugh", 0.7, 1.6); sfx(T_SC1 + 0.7, "laugh", 0.5, 1.75)
    sfx(T_GPOP1, "cork_pop", 0.8, 0.9); sfx(T_GPOP1 + 0.02, "poof", 0.6, 1.0)
    sfx(T_GPOP1 + 0.3, "growl", 0.7, 0.9); sfx(T_GPOP1 + 0.45, "rustle", 0.5, 1.2)
    sfx(T_GJ0, "hop", 0.8, 0.8); sfx(T_GJ0 + 0.1, "whoosh", 0.5, 1.0)
    sfx(T_GRAB - 0.3, "gasp", 0.6, 1.6)
    sfx(T_GRAB, "slap", 0.8, 1.0); sfx(T_GRAB + 0.02, "clank", 0.6, 0.8); sfx(T_GRAB + 0.05, "creak", 0.8, 0.7)
    sfx(T_GRAB + 0.15, "strain", 0.8, 0.85); sfx(T_GRAB + 0.3, "creak", 0.7, 0.8)
    sfx(T_GRAB + 0.35, "squeak_slide", 0.7, 1.2)
    sfx(T_NOFF - 0.05, "yelp", 0.6, 1.7); sfx(T_NOFF, "fall_whistle", 0.6, 1.2)
    sfx(T_NOFF + 0.08, "boing", 0.5, 1.1)
    sfx(T_DROP, "snow_thump", 1.3, 0.6); sfx(T_DROP + 0.02, "goo_boom", 0.5, 0.9); sfx(T_DROP + 0.05, "snow_thump", 0.9, 1.1)
    sfx(T_DROP + 0.12, "thunk", 0.5, 1.4); sfx(T_DROP + 0.2, "thunk", 0.5, 1.2)
    sfx(T_GHEAD, "pop", 0.7, 0.9); sfx(T_NHEAD, "pop", 0.7, 1.4)
    sfx(T_UPLOOK0, "blip_down", 0.4, 1.0)
    sfx(T_GL2_0, "zap", 0.4, 1.3); sfx(T_GL2_0 + 0.04, "grumble", 0.5, 1.0)
    # --- lap 2 (4:58)
    sfx(T_TICK2, "tick", 0.9, 1.0); sfx(T_TICK2 + 0.02, "ding", 0.5, 1.4)
    sfx(T_TICK2 - 0.5, "zoom", 0.5, 1.1); sfx(T_TICK2 + 0.3, "seat_clack", 0.4, 1.0)
    sfx(T_GHOP0, "hop", 0.8, 0.9); sfx(T_GHOP0 + 0.02, "poof", 0.5, 1.0)
    sfx(T_NHOP0, "hop", 0.7, 1.5); sfx(T_NHOP0 + 0.02, "poof", 0.4, 1.3)
    sfx(T_GHOP1, "snow_crunch", 0.8, 0.9); sfx(T_NHOP1, "snow_crunch", 0.7, 1.3)
    sfx(T_BUMP, "rubber_bump", 1.0, 0.9); sfx(T_BUMP + 0.02, "boing", 0.6, 1.2); sfx(T_BUMP + 0.04, "yelp", 0.5, 1.7)
    sfx(T_NSIT, "snow_thump", 0.6, 1.4); sfx(T_NSIT + 0.04, "squish", 0.5, 1.2)
    sfx(T_NSIT + 0.25, "grumble", 0.4, 1.6)
    sfx(T_L2, "seat_clack", 1.0, 0.85); sfx(T_L2 + 0.03, "plop", 0.6, 0.9)
    sfx(T_L2 + 0.25, "cool", 0.5, 0.9)
    sfx(T_L2 + 0.4, "innocent_whistle", 0.5, 0.8)
    sfx(T_NOTICE, "alert", 0.5, 1.3)
    sfx(T_NGRAB, "pop", 0.5, 1.6)
    for k in range(int((T_YANK - T_NGRAB) / 0.22)):
        sfx(T_NGRAB + 0.05 + k * 0.22, "unravel", 0.55, 1.0 + 0.03 * (k % 3))
    sfx(T_GSEE, "gasp", 0.7, 0.85); sfx(T_GSEE + 0.1, "shock", 0.5, 1.0)
    for k in range(5):
        sfx(T_RUN0 + k * 0.1, "footstep", 0.5, 1.5)
    sfx(T_TIE0, "whoosh", 0.4, 1.6); sfx(T_TIE0 + 0.15, "rub_squeak", 0.5, 1.3); sfx(T_TIE1 - 0.05, "knit", 0.6, 1.0)
    sfx(T_TIE1, "tap", 0.5, 1.4)
    sfx(T_BACK1 - 0.2, "innocent_whistle", 0.6, 1.2)
    sfx(T_YANK - 0.3, "stretch", 0.6, 1.0)
    sfx(T_YANK, "twang", 1.2, 0.8); sfx(T_YANK + 0.02, "twang", 0.7, 1.3); sfx(T_YANK + 0.03, "gasp", 0.6, 0.8)
    sfx(T_YANK + 0.05, "seat_clack", 0.6, 1.1); sfx(T_YANK + 0.08, "zoom", 0.8, 1.0)
    for k in range(4):
        sfx(T_ORB0 + k * 0.24 * (1 - 0.18 * k), "whoosh", 0.7, 0.9 + 0.18 * k)
    sfx(T_ORB0 + 0.25, "squish", 0.5, 1.4); sfx(T_ORB0 + 0.6, "squish", 0.4, 1.5)
    sfx(T_SMACK, "bonk", 1.1, 0.8); sfx(T_SMACK + 0.02, "clank", 0.8, 0.7); sfx(T_SMACK + 0.05, "boing", 0.5, 0.9)
    sfx(T_SMACK + 0.15, "tweet", 0.4, 1.3)
    sfx(T_NLAUGH0, "laugh", 0.8, 1.6); sfx(T_NLAUGH0 + 0.35, "laugh", 0.6, 1.75)
    sfx(T_NGONE, "gasp", 0.6, 1.6); sfx(T_NGONE + 0.25, "blip_down", 0.5, 1.0)
    # --- lap 3 (4:59)
    sfx(T_TICK3, "tick", 1.0, 0.95); sfx(T_TICK3 + 0.02, "ding", 0.5, 1.3); sfx(T_TICK3 + 0.1, "suspense", 0.35, 1.0)
    sfx(T_TICK3 + 0.05, "spin_up", 0.6, 1.0); sfx(T_TICK3 + 0.3, "plop", 0.6, 0.9)
    for k in range(3):
        sfx(T_UNW1 + 0.1 + k * 0.23, "snow_crunch", 0.6, 0.9)
    sfx(T_UNW1 + 0.1, "hop", 0.5, 1.5); sfx(T_UNW1 + 0.5, "snow_crunch", 0.5, 1.3)
    sfx(T_SIDE0 + 0.05, "zap", 0.5, 1.2)
    sfx(T_NLOOK, "blip", 0.4, 1.3)
    sfx(T_POINT0, "tap", 0.4, 1.5); sfx(T_POINT0 + 0.22, "tap", 0.4, 1.6); sfx(T_POINT0 + 0.4, "tap", 0.4, 1.7)
    sfx(T_HMPH0, "grumble", 0.7, 0.85); sfx(T_HMPH0 + 0.05, "blow", 0.4, 0.9)
    sfx(T_GLANCE, "gasp", 0.5, 0.85)
    sfx(T_NOD, "blip", 0.5, 0.9)
    sfx(T_SHIFT0, "rub_squeak", 0.5, 1.0); sfx(T_SHIFT0 + 0.08, "hop", 0.4, 1.6)
    sfx(T_L3, "seat_clack", 1.0, 0.8); sfx(T_L3 + 0.02, "squish", 0.7, 1.1); sfx(T_L3 + 0.05, "creak", 0.6, 0.8)
    sfx(T_L3 + 0.4, "cheer", 0.4, 1.4)
    sfx(T_L3 + 1.0, "creak", 0.4, 0.8); sfx(T_L3 + 1.9, "creak", 0.4, 0.9)
    # 5:00 - the lift stops
    sfx(T_STOP, "power_off", 1.0, 0.9); sfx(T_STOP + 0.02, "clank", 1.0, 0.7); sfx(T_STOP + 0.05, "metal_crash", 0.4, 1.2)
    sfx(T_STOP + 0.05, "clock_dong", 0.6, 1.0)
    sfx(T_STOP + 0.1, "creak", 0.8, 0.7); sfx(T_STOP + 0.45, "creak", 0.7, 0.8)
    sfx(T_STOP + 0.12, "gasp", 0.6, 0.85)
    sfx(T_SLIP0, "squeak_slide", 0.8, 1.3); sfx(T_SLIP0 + 0.1, "yelp", 0.7, 1.7)
    sfx(T_CATCH, "slap", 0.9, 1.1); sfx(T_CATCH + 0.03, "gasp", 0.5, 1.6)
    sfx(T_CATCH + 0.2, "wind", 0.5, 1.2); sfx(T_CATCH + 0.3, "creak", 0.5, 0.9)
    sfx(T_PULL0, "strain", 0.9, 0.85); sfx(T_PULL0 + 0.25, "strain", 0.6, 1.5)
    sfx(T_PULL1, "plop", 0.6, 1.2); sfx(T_PULL1 + 0.03, "seat_clack", 0.4, 1.2)
    sfx(T_RELIEF, "blow", 0.6, 0.9); sfx(T_RELIEF + 0.06, "blow", 0.5, 1.4)
    sfx(T_VIEW, "shine", 0.5, 1.0); sfx(T_VIEW + 0.2, "wind", 0.45, 0.9)
    sfx(T_HEART, "pop", 0.4, 1.5); sfx(T_HEART + 0.05, "shine", 0.4, 1.4)
    sfx(T_LEAN, "purr", 0.3, 1.4); sfx(T_LEAN + 0.2, "laugh", 0.4, 1.5); sfx(T_LEAN + 0.25, "laugh", 0.35, 0.95)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events", "DUR", DUR)
    for k in ["T_GRAB", "T_NOFF", "T_DROP", "T_TICK2", "T_L2", "T_NGRAB", "T_YANK", "T_SMACK", "T_TICK3", "T_L3", "T_STOP", "T_VIEW"]:
        print(k, round(globals()[k], 2))
