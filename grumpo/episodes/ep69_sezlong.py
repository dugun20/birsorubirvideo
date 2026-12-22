"""Grumpo & Nibbo — Episode 69: 6 AM Hotel Pool: The Last Sunbed! (resort pool deck at sunrise, 60 fps).

Side view of a hotel pool deck at sunrise: hotel wall + sliding door on the left, glass railing and the sea behind,
a pool in cross-section on the right (duck ring floating), ONE striped sunbed under a red/white parasol.
A small yellow tag (wrench icon + red X) hangs under the sunbed's frame from the first frame. '1 thing, 2 people'.
Structure E (one escalating chain: every 'reservation' is bigger than the last). Ending: the prize is worthless.
  Grumpo charges in from the left, Nibbo leaps over the pool from the right: both throw rolled towels. Nibbo's
  lands on the sunbed, Grumpo's drapes over the parasol. Grumpo pinches Nibbo's towel with two fingers and flicks it
  into the pool, yanks his own towel down and snaps it flat on the sunbed. Nibbo fishes the duck ring out of the pool,
  plops onto the sunbed sitting in it, sunglasses on. Grumpo lifts ring + Nibbo overhead, hammer-throw spin, into the
  pool. Grumpo lies down himself (the biggest reservation): glasses down, bliss. Nibbo sneaks the deflated giant
  flamingo under the sunbed and stomps the foot pump faster and faster: the flamingo inflates and lifts the sunbed
  (and the sleeping Grumpo) high into the air; the flamingo head pops up beside him; he peeks, gulps, the flamingo
  tips and he slides off into the pool: SPLASH. POP: the flamingo bursts, the sunbed clacks back down. Nibbo lies down
  happily... Grumpo erupts from the pool like a whale and belly-flops onto the foot end: the broken sunbed SNAPS shut
  like a clam with both inside. Only their eyes peek out; the 'broken' tag swings and glints. They fight inside, the
  clam hops three times across the deck and plops into the pool, floating next to the duck ring.
Hook: "6 AM at the hotel pool" / "LAST SUNBED!". Counter: none.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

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




# ---------------------------------------------------------------- extra faces
def g_face2(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """extra Grumpo faces for this episode (peek = one eye open)."""
    if kind not in ("peek", "squash"):
        return g_face(x, y, s, rot, sx, sy, kind, t, look)
    ink = INK
    base = "#9466e0"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    if kind == "peek":
        o.append(f'<ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<circle cx="{-34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/>'
                 f'<path d="M-74 -42 Q -44 -58 -14 -40 M70 -26 Q 44 -18 18 -14" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-26 70 q26 10 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    else:  # squash: eyes squeezed, wavy mouth
        o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M-58 8 l26 10 l-26 10 M58 8 l-26 10 l26 10" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-72 -34 Q -44 -26 -18 -16 M72 -34 Q 44 -26 18 -16" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-34 74 q8.5 -12 17 0 t17 0 t17 0 t17 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face2(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    if kind not in ("sly", "deadpan", "grin"):
        return n_face(x, y, r, rot, sx, sy, kind, t, look)
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    if kind == "sly":
        o.append(eyes + f'<path d="M-22 -10 h16 M6 -10 h16" stroke="#ffd23c" stroke-width="7"/>'
                 f'<path d="M-22 -8 h16 M6 -8 h16" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-10 12 q12 8 20 -4" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "deadpan":
        o.append(f'<path d="M-21 -4 h14 M7 -4 h14" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-8 14 h16" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    else:  # grin: nervous wide toothy grin
        o.append(eyes + cheeks + f'<path d="M-16 8 h32 q-2 12 -16 12 q-14 0 -16 -12z" fill="#ffffff" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 f'<path d="M-8 9 v9 M0 9 v11 M8 9 v9" stroke="{d}" stroke-width="2"/>'
                 '<path d="M26 -26 q8 13 0 18 q-8 -5 0 -18z" fill="#bfefff" stroke="#3a6a8a" stroke-width="2.5"/>')
    o.append('</g>')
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
        yy = y + (0 if k in (0, n) else rnd.uniform(-30, 30))
        pts.append(f"{x:.1f},{yy:.1f}")
    pl = " ".join(pts)
    return (f'<g opacity="{op:.2f}"><polyline points="{pl}" fill="none" stroke="{OL}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#fff36a" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/></g>')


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


def puff(x, y, p, s=1.0, col="#ffffff"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(7):
        a = math.radians(150 + k * 40)
        d = 30 + 120 * eout(p)
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.5*s - 30*p*s:.1f}" r="{(18 + 22*p)*s:.1f}" fill="{col}" stroke="#c9b9c9" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def droplets(x, y, p, n=16, s=1.0, seed=3, spread=(200, 340), v0=(300, 700)):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = math.radians(rnd.uniform(*spread))
        v = rnd.uniform(*v0) * s
        tt = p * 1.0
        cx = x + v * math.cos(a) * tt
        cy = y + v * math.sin(a) * tt + 1500 * tt * tt
        r = rnd.uniform(8, 18) * s
        o.append(f'<path d="M{cx:.1f} {cy-r*1.6:.1f} q{r:.1f} {r*1.3:.1f} 0 {r*2.4:.1f} q{-r:.1f} {-r*1.1:.1f} 0 {-r*2.4:.1f}z" fill="#8fdcff" stroke="#2b6fa8" stroke-width="3" opacity="{1 - p*0.5:.2f}"/>')
    return "".join(o)

def heart(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = s * min(1, p * 5) * (1 + 0.15 * math.sin(p * 20))
    return (f'<g transform="translate({x:.1f} {y - 60*p:.1f}) scale({sc:.2f})" opacity="{1 if p < 0.75 else (1-p)/0.25:.2f}">'
            f'<path d="M0 22 C -40 -6 -30 -40 0 -22 C 30 -40 40 -6 0 22Z" fill="#ff5a8a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            '<ellipse cx="-12" cy="-16" rx="7" ry="4" fill="#fff" opacity="0.7"/></g>')



# ================================================================ layout
F = 1500.0              # deck top
HY = 1352.0             # sunbed frame line (cushions sit on top of it)
CT = HY - 40            # cushion top
BH = 420.0              # backrest hinge x
FH = 620.0              # foot hinge x
BEND = 810.0            # foot end x
BLEN = 190.0            # backrest length
BC = 615.0              # tilt pivot (flamingo base)
CC = 520.0              # closed-clam centre
FLEN = BEND - FH
PX0, PX1, WL, PB = 1000.0, 1840.0, 1532.0, 1860.0
PARA_X, PARA_TOP = 250.0, 930.0
PUMP = (950.0, F - 14)
NGY = F - NR
GGY = F - GR

# ================================================================ timings
T_NLAND = 0.70
T_THROW = 0.78
T_GTOW_HIT = 1.05
T_NTOW_LAND = 1.18
T_GWALK0, T_GWALK1 = 1.70, 2.20
T_PINCH = 2.30
T_FLICK = 2.78
T_YTOW_POOL = 3.25
T_YANK = 3.42
T_TLAY = 3.80
T_NIDEA = 4.08
T_NGRAB = 4.48
T_NRUN1 = 4.95
T_NSIT = 5.35
T_GMAD = 5.50
T_GLIFT = 5.90
T_SPIN = 6.32
T_HURL = 6.65
T_NSPLASH = 7.20
T_GHOP = 6.85
T_GLIE = 7.30
T_NSEE = 8.00
T_NOUT = 8.30
T_NDECK = 8.65
T_DRAG1 = 9.35
T_NPUMP = 9.75
T_GPEEK = 11.35
T_HEAD = 11.55
T_GSHOCK = 11.70
STROKES = []
_tt = 9.85
for _k in range(12):
    STROKES.append(_tt)
    _tt += 0.34 - 0.21 * _k / 11
T_LAST = STROKES[-1]          # ~12.3
T_TILT0, T_TILT1 = T_LAST + 0.05, T_LAST + 0.40
T_SLIDE0 = T_LAST + 0.22
T_SLIDE1 = T_LAST + 0.40      # leaves the sunbed
T_GSPLASH = T_LAST + 0.95
T_POP = T_LAST + 0.62
T_BEDLAND = T_POP + 0.30
T_NRUN = T_BEDLAND + 0.18
T_NHOP = T_NRUN + 0.50
T_NLIE = T_NHOP + 0.32
T_BUBBLE = T_NLIE + 0.70
T_ERUPT = T_NLIE + 1.20
T_FLOP = T_ERUPT + 0.85
T_SNAP = T_FLOP + 0.03
T_SHUT = T_SNAP + 0.13
T_EYES = T_SHUT + 0.55
T_TAG = T_EYES + 0.45
T_HOPS = [T_TAG + 0.75, T_TAG + 1.20, T_TAG + 1.65]
T_FALL = T_HOPS[-1] + 0.30
T_CSPLASH = T_FALL + 0.25
DUR = round(T_CSPLASH + 1.25, 2)


# ================================================================ helpers
def rot_pt(x, y, cx, cy, ang):
    a = math.radians(ang)
    dx, dy = x - cx, y - cy
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


def inflation(t):
    """0..1 (slightly >1 when overblown)."""
    if t < STROKES[0]:
        return 0.0
    p = 0.0
    for tk in STROKES:
        p += eout(seg(t, tk, tk + 0.14)) / len(STROKES)
    if t >= T_LAST + 0.1:
        p += 0.07 * seg(t, T_LAST + 0.1, T_POP) + 0.02 * math.sin(t * 40) * seg(t, T_LAST + 0.1, T_POP)
    return p


def flam_dims(p):
    ry = 12 + 235 * p
    rx = 120 + 170 * p
    return rx, ry


def bed_state(t):
    b = {"lift": 0.0, "tilt": 0.0, "hx": 0.0, "hy": 0.0, "e": 38.0, "af": 0.0, "closed": False, "pool": False, "brot": 0.0}
    if t < T_POP:
        p = inflation(t)
        rx, ry = flam_dims(p)
        b["lift"] = max(0.0, 2 * ry - (F - HY - 6))
        if t >= T_TILT0:
            b["tilt"] = 26 * eio(seg(t, T_TILT0, T_TILT1)) + 2 * math.sin(t * 20) * seg(t, T_TILT1, T_POP)
    elif t < T_BEDLAND:
        p = seg(t, T_POP, T_BEDLAND)
        rx, ry = flam_dims(inflation(T_POP - 0.001))
        l0 = max(0.0, 2 * ry - (F - HY - 6))
        b["lift"] = l0 * (1 - ein(p))
        b["tilt"] = 27 * (1 - eio(p))
    else:
        b["lift"] = -14 * math.sin(math.pi * seg(t, T_BEDLAND, T_BEDLAND + 0.18)) * 0 + 0
        b["hy"] = -30 * math.sin(math.pi * seg(t, T_BEDLAND, T_BEDLAND + 0.22)) if t < T_BEDLAND + 0.22 else 0.0
        b["brot"] = wob(t, T_BEDLAND, 0.4, 2.5, 30)
    # snap shut
    if t >= T_SNAP:
        p = eout(seg(t, T_SNAP, T_SHUT))
        b["e"] = lerp(38, 180, p)
        b["af"] = lerp(0, 180, p)
        b["closed"] = t >= T_SHUT
        b["hy"] = -28 * math.sin(math.pi * seg(t, T_SHUT, T_SHUT + 0.3)) if t < T_SHUT + 0.3 else 0.0
        # inside scuffle
        if T_SHUT + 0.3 <= t < T_HOPS[0]:
            b["brot"] = 3 * math.sin(t * 31) * (0.4 + 0.6 * abs(math.sin(t * 5)))
            b["hy"] = -6 * abs(math.sin(t * 17))
        # hops toward the pool
        for k, th in enumerate(T_HOPS):
            if t >= th:
                q = seg(t, th, th + 0.34)
                b["hx"] = 170 * k + 170 * eio(q)
                if q < 1:
                    b["hy"] = -90 * 4 * q * (1 - q)
                    b["brot"] = 9 * math.sin(q * math.pi)
        if t >= T_FALL:
            q = seg(t, T_FALL, T_CSPLASH)
            b["hx"] = 510 + 190 * q
            b["hy"] = lerp(0, WL - HY + 12, ein(q)) - 70 * math.sin(math.pi * min(1, q * 1.4)) * (1 - q)
            b["brot"] = 18 * q
            if t >= T_CSPLASH:
                k = t - T_CSPLASH
                b["hy"] = WL - HY + 12 + 26 * math.exp(-k * 4) * math.sin(k * 14) + 3 * math.sin(t * 3)
                b["brot"] = 18 * math.exp(-k * 3) * math.cos(k * 8) + 2 * math.sin(t * 2.4)
                b["hx"] = 700 + 30 * eout(cl(k / 1.2))
                b["pool"] = True
    return b


def bxf(b, x, y):
    """sunbed-local point -> world."""
    y = y - b["lift"]
    x, y = rot_pt(x, y, BC, F, b["tilt"])
    x, y = rot_pt(x, y, CC, F, b["brot"])
    return x + b["hx"], y + b["hy"]


def bed_tr(b):
    return (f'translate({b["hx"]:.1f} {b["hy"]:.1f}) rotate({b["brot"]:.2f} {CC} {F}) '
            f'rotate({b["tilt"]:.2f} {BC} {F}) translate(0 {-b["lift"]:.1f})')


# ================================================================ world
EXTRA_DEFS = (
    '<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d3b8e"/><stop offset="0.35" stop-color="#8f5aa8"/>'
    '<stop offset="0.62" stop-color="#ff8a7a"/><stop offset="0.8" stop-color="#ffc48a"/><stop offset="1" stop-color="#ffe2a8"/></linearGradient>'
    '<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7d86c8"/><stop offset="1" stop-color="#4f7fc4"/></linearGradient>'
    '<radialGradient id="dsun" cx="0.5" cy="0.5" r="0.5"><stop offset="0.25" stop-color="#fff6d0" stop-opacity="0.95"/><stop offset="0.6" stop-color="#ffcf8a" stop-opacity="0.45"/><stop offset="1" stop-color="#ffb07a" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="hotel" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f3c9a8"/><stop offset="1" stop-color="#ffdcc0"/></linearGradient>'
    '<linearGradient id="pw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fd2f2" stop-opacity="0.95"/><stop offset="1" stop-color="#1f7fc8" stop-opacity="0.98"/></linearGradient>'
    '<linearGradient id="pwf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fd2f2" stop-opacity="0.5"/><stop offset="1" stop-color="#1f7fc8" stop-opacity="0.75"/></linearGradient>'
    '<linearGradient id="plank" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9a066"/><stop offset="1" stop-color="#b67a46"/></linearGradient>'
    '<linearGradient id="stonew" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8c7b4"/><stop offset="1" stop-color="#b9a48f"/></linearGradient>'
    '<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#b8c2d0"/></linearGradient>'
    '<linearGradient id="flam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffa8cc"/><stop offset="1" stop-color="#f06aa0"/></linearGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#2a1030" stop-opacity="0"/><stop offset="1" stop-color="#2a1030" stop-opacity="0.28"/></radialGradient>'
)


def palm(x, base, h, lean, t, s=1.0):
    tx, ty = x + lean, base - h
    o = [f'<path d="M{x} {base} Q {x + lean*0.2:.0f} {base - h*0.55:.0f} {tx:.0f} {ty:.0f}" fill="none" stroke="{OL}" stroke-width="{34*s:.0f}" stroke-linecap="round"/>',
         f'<path d="M{x} {base} Q {x + lean*0.2:.0f} {base - h*0.55:.0f} {tx:.0f} {ty:.0f}" fill="none" stroke="#9a6a44" stroke-width="{24*s:.0f}" stroke-linecap="round"/>']
    for k in range(6):
        yy = base - h * (0.15 + k * 0.13)
        xx = x + lean * ((0.15 + k * 0.13) ** 2)
        o.append(f'<path d="M{xx-11*s:.0f} {yy:.0f} q{11*s:.0f} 8 {22*s:.0f} 0" fill="none" stroke="#6e4628" stroke-width="4"/>')
    for k, ang in enumerate((-160, -120, -70, -20, 20, 60, 200)):
        a = math.radians(ang + 3 * math.sin(t * 1.3 + k))
        L = 190 * s
        ex, ey = tx + L * math.cos(a), ty + L * math.sin(a) * 0.6 + 40 * s
        mx, my = tx + L * 0.5 * math.cos(a), ty + L * 0.5 * math.sin(a) * 0.6 - 30 * s
        o.append(f'<path d="M{tx:.0f} {ty:.0f} Q {mx:.0f} {my:.0f} {ex:.0f} {ey:.0f} Q {mx+10:.0f} {my+40*s:.0f} {tx:.0f} {ty+10:.0f}Z" fill="#3e9a52" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
        o.append(f'<path d="M{tx:.0f} {ty:.0f} Q {mx:.0f} {my+6:.0f} {ex:.0f} {ey:.0f}" fill="none" stroke="#7fd07a" stroke-width="4"/>')
    o.append(f'<circle cx="{tx-10:.0f}" cy="{ty+18:.0f}" r="{14*s:.0f}" fill="#7a4a2a" stroke="{OL}" stroke-width="4"/><circle cx="{tx+14:.0f}" cy="{ty+22:.0f}" r="{13*s:.0f}" fill="#7a4a2a" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def world_back(t):
    o = [f'<rect x="-800" y="-600" width="3400" height="1800" fill="url(#dawn)"/>']
    # rising sun over the sea
    o.append(f'<circle cx="1240" cy="1140" r="300" fill="url(#dsun)"/><circle cx="1240" cy="1150" r="92" fill="#fff1c4"/><circle cx="1240" cy="1150" r="74" fill="#fffbe6"/>')
    for (x, y, s) in ((240, 820, 0.8), (1500, 760, 1.0), (820, 700, 0.6)):
        o.append(f'<g opacity="0.85"><ellipse cx="{x}" cy="{y}" rx="{150*s:.0f}" ry="{26*s:.0f}" fill="#ffb3a0"/><ellipse cx="{x+60*s:.0f}" cy="{y-16*s:.0f}" rx="{90*s:.0f}" ry="{24*s:.0f}" fill="#ffc8b0"/></g>')
    # far island
    o.append('<path d="M560 1160 q90 -70 180 -40 q60 -40 130 10 q40 10 60 30z" fill="#6a5a9a" opacity="0.8"/>')
    # sea
    o.append(f'<rect x="-800" y="1150" width="3400" height="400" fill="url(#sea)"/>')
    o.append('<path d="M-800 1150 H2600" stroke="#ffd6a8" stroke-width="4" opacity="0.8"/>')
    for k in range(9):
        y = 1170 + k * 16
        w = 60 + k * 26
        sh = 12 * math.sin(t * 2 + k)
        o.append(f'<path d="M{1240 - w/2 + sh:.0f} {y} h{w:.0f}" stroke="#fff1c4" stroke-width="5" stroke-linecap="round" opacity="{0.8 - k*0.07:.2f}"/>')
    for k in range(6):
        x = -200 + k * 330 + 40 * math.sin(t * 0.8 + k)
        o.append(f'<path d="M{x:.0f} {1200 + (k%3)*30} q20 -8 40 0" stroke="#a8c4f0" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.7"/>')
    # palms behind the railing
    o.append(palm(1560, 1300, 520, 90, t, 1.0))
    o.append(palm(820, 1300, 430, -70, t + 2, 0.85))
    # hotel (left)
    o.append(f'<rect x="-700" y="300" width="880" height="{F-300+4}" fill="url(#hotel)" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<rect x="150" y="300" width="30" height="{F-300}" fill="#e8b48e"/>')
    for yy in (420, 640, 860, 1080):
        o.append(f'<rect x="-660" y="{yy}" width="800" height="120" fill="#a8d8f0" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M-600 {yy+10} l60 0 l-70 100 h-50z M-200 {yy+10} l50 0 l-70 100 h-40z" fill="#ffffff" opacity="0.35"/>'
                 f'<rect x="-680" y="{yy+118}" width="860" height="18" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
        for bx in range(-660, 150, 40):
            o.append(f'<path d="M{bx} {yy+136} v50" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<rect x="-680" y="{yy+180}" width="860" height="12" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    # sliding door
    o.append(f'<rect x="10" y="1240" width="160" height="{F-1240}" fill="#bfe6f5" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M90 1240 v{F-1240}" stroke="{OL}" stroke-width="5"/><path d="M30 1260 l40 0 l-50 120 h-10z" fill="#fff" opacity="0.4"/>')
    # glass railing along the back
    o.append(f'<rect x="180" y="1296" width="2400" height="{F-1296}" fill="#d8f2ff" opacity="0.35"/>')
    for x in range(180, 2600, 190):
        o.append(f'<rect x="{x}" y="1292" width="14" height="{F-1292}" fill="#e9eef4" stroke="{OL}" stroke-width="4"/>')
        o.append(f'<path d="M{x+40} 1310 l40 0 l-60 120 h-20z" fill="#ffffff" opacity="0.35"/>')
    o.append(f'<rect x="180" y="1284" width="2420" height="16" rx="8" fill="#f2f4f8" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def deck_front():
    """deck surface + cut-away stone with the pool hole."""
    o = []
    # stone cross-section (left of pool, right of pool)
    o.append(f'<path d="M-800 {F} H{PX0} V{PB+30} H{PX1} V{F} H2600 V2600 H-800Z" fill="url(#stonew)" stroke="{OL}" stroke-width="6"/>')
    for yy in range(int(F) + 70, 2500, 70):
        o.append(f'<path d="M-800 {yy} H{PX0 if yy < PB + 30 else 2600}" stroke="#a8927c" stroke-width="3"/>')
        if yy < PB + 30:
            o.append(f'<path d="M{PX1} {yy} H2600" stroke="#a8927c" stroke-width="3"/>')
        off = 60 if (yy // 70) % 2 else 0
        for x in range(-800 + off, 2600, 140):
            if PX0 - 4 < x < PX1 + 4 and yy < PB + 30:
                continue
            o.append(f'<path d="M{x} {yy-70} v70" stroke="#a8927c" stroke-width="3"/>')
    # wooden deck top strip
    o.append(f'<rect x="-800" y="{F}" width="{PX0+800}" height="28" fill="url(#plank)" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{PX1}" y="{F}" width="900" height="28" fill="url(#plank)" stroke="{OL}" stroke-width="5"/>')
    for x in range(-760, int(PX0), 120):
        o.append(f'<path d="M{x} {F+4} v20" stroke="#8a5a30" stroke-width="3"/>')
    # pool tile coping
    o.append(f'<rect x="{PX0-26}" y="{F-8}" width="38" height="40" rx="6" fill="#f4f6fa" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{PX1-12}" y="{F-8}" width="38" height="40" rx="6" fill="#f4f6fa" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def pool_back(t):
    o = [f'<rect x="{PX0+12}" y="{F+32}" width="{PX1-PX0-24}" height="{PB-F-32}" fill="#bfe4f2"/>']
    for gx in range(int(PX0) + 12, int(PX1) - 12, 60):
        o.append(f'<path d="M{gx} {F+32} V{PB}" stroke="#9fd0e6" stroke-width="3"/>')
    for gy in range(int(F) + 60, int(PB), 60):
        o.append(f'<path d="M{PX0+12} {gy} H{PX1-12}" stroke="#9fd0e6" stroke-width="3"/>')
    wave = " ".join(f"L{x} {WL + 6*math.sin(x/50 + t*3.2):.1f}" for x in range(int(PX0) + 12, int(PX1) - 11, 16))
    o.append(f'<path d="M{PX0+12} {PB} L{PX0+12} {WL} {wave} L{PX1-12} {PB}Z" fill="url(#pw)"/>')
    for k in range(6):
        x = PX0 + 90 + k * 125 + 20 * math.sin(t + k)
        y = WL + 90 + (k % 3) * 80
        o.append(f'<path d="M{x:.0f} {y:.0f} q30 -10 60 0" fill="none" stroke="#bff0ff" stroke-width="5" stroke-linecap="round" opacity="0.55"/>')
    # ladder (right side)
    lx = PX1 - 90
    o.append(f'<g fill="none" stroke="{OL}" stroke-width="15" stroke-linecap="round"><path d="M{lx-30} {F+10} v-50 q0 -30 30 -30 q30 0 30 30 v220"/></g>'
             f'<g fill="none" stroke="#e6ecf2" stroke-width="8" stroke-linecap="round"><path d="M{lx-30} {F+10} v-50 q0 -30 30 -30 q30 0 30 30 v220"/></g>')
    return "".join(o)


def pool_front(t):
    wave = " ".join(f"L{x} {WL + 6*math.sin(x/50 + t*3.2):.1f}" for x in range(int(PX0) + 12, int(PX1) - 11, 16))
    return (f'<path d="M{PX0+12} {PB} L{PX0+12} {WL+8} ' + wave.replace(f"{WL}", f"{WL}") + f' L{PX1-12} {PB}Z" fill="url(#pwf)"/>'
            f'<path d="M{PX0+12} {WL} {wave}" fill="none" stroke="#e9fbff" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="{PX0+12}" y="{PB-12}" width="{PX1-PX0-24}" height="12" fill="#1f5f9a" opacity="0.35"/>')


# ================================================================ props
def parasol(t, wobble=0.0):
    a = wobble
    o = [f'<ellipse cx="{PARA_X}" cy="{F-4}" rx="60" ry="14" fill="#5a5a6a" stroke="{OL}" stroke-width="5"/>']
    o.append(f'<g transform="rotate({a:.2f} {PARA_X} {F})">')
    o.append(f'<path d="M{PARA_X} {F-6} V{PARA_TOP-20}" stroke="{OL}" stroke-width="18" stroke-linecap="round"/><path d="M{PARA_X} {F-6} V{PARA_TOP-20}" stroke="#f2f2f2" stroke-width="9" stroke-linecap="round"/>')
    cx, cy = PARA_X, PARA_TOP
    # dome canopy with stripes
    o.append(f'<path d="M{cx-280} {cy+30} Q {cx} {cy-150} {cx+280} {cy+30}Z" fill="#ffffff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    for k in (-2, 0, 2):
        x0 = cx + k * 56
        o.append(f'<path d="M{cx} {cy-58} L{x0-56} {cy+30} L{x0+56} {cy+30}Z" fill="#ef4a4a" opacity="0.92"/>')
    o.append(f'<path d="M{cx-280} {cy+30} Q {cx} {cy-150} {cx+280} {cy+30}" fill="none" stroke="{OL}" stroke-width="7"/>')
    sc = "".join(f'<path d="M{cx-280+k*56} {cy+30} q28 26 56 0" fill="{"#ef4a4a" if k % 2 else "#ffffff"}" stroke="{OL}" stroke-width="5"/>' for k in range(10))
    o.append(sc)
    o.append(f'<circle cx="{cx}" cy="{cy-62}" r="12" fill="#ef4a4a" stroke="{OL}" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def towel_flat(x0, x1, y, col, stripe):
    return (f'<rect x="{x0:.1f}" y="{y-18:.1f}" width="{x1-x0:.1f}" height="22" rx="7" fill="{col}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x0+24:.1f} {y-18:.1f} v22 M{x1-24:.1f} {y-18:.1f} v22" stroke="{stripe}" stroke-width="8"/>'
            f'<path d="M{x0:.1f} {y-2:.1f} l-8 14 M{x0+8:.1f} {y:.1f} l-4 14 M{x1:.1f} {y-2:.1f} l8 14 M{x1-8:.1f} {y:.1f} l4 14" stroke="{OL}" stroke-width="3"/>')


def towel_roll(x, y, col, stripe, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-46" y="-22" width="92" height="44" rx="20" fill="{col}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-24 -22 v44 M24 -22 v44" stroke="{stripe}" stroke-width="7"/>'
            f'<ellipse cx="46" cy="0" rx="10" ry="22" fill="{col}" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M46 0 m-4 0 a4 6 0 1 1 8 0 a8 12 0 1 1 -16 0" fill="none" stroke="{stripe}" stroke-width="3"/></g>')


def towel_hang(x, y, col, stripe, L=170, sway=0.0, wdt=110):
    """towel hanging down from (x,y) (draped over an edge)."""
    sw = sway
    return (f'<path d="M{x-wdt/2:.1f} {y:.1f} L{x+wdt/2:.1f} {y:.1f} Q {x+wdt/2+sw*0.5:.1f} {y+L*0.5:.1f} {x+wdt/2+sw:.1f} {y+L:.1f} '
            f'L{x-wdt/2+sw:.1f} {y+L:.1f} Q {x-wdt/2+sw*0.5:.1f} {y+L*0.5:.1f} {x-wdt/2:.1f} {y:.1f}Z" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-wdt/2+sw*0.9:.1f} {y+L-24:.1f} h{wdt:.0f}" stroke="{stripe}" stroke-width="8"/>'
            f'<path d="M{x-wdt/2+sw:.1f} {y+L:.1f} l-2 12 M{x-wdt/2+sw+20:.1f} {y+L:.1f} v12 M{x+wdt/2+sw-20:.1f} {y+L:.1f} v12 M{x+wdt/2+sw:.1f} {y+L:.1f} l2 12" stroke="{OL}" stroke-width="3"/>')


def towel_float(x, y, t, col, stripe):
    b = 4 * math.sin(t * 3 + x)
    return (f'<path d="M{x-80:.1f} {y+b:.1f} q40 -10 80 0 t80 0 v14 q-40 10 -80 0 t-80 0z" fill="{col}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x-56:.1f} {y+b-4:.1f} v16 M{x+56:.1f} {y+b-2:.1f} v16" stroke="{stripe}" stroke-width="7"/>')


def ring_back(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<ellipse rx="112" ry="40" fill="#ffd23a" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cy="-4" rx="62" ry="15" fill="#3b8fd0" stroke="{OL}" stroke-width="4"/></g>')


def ring_front(x, y, rot=0.0, s=1.0, hole=True):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">']
    o.append(f'<path d="M-112 0 A112 40 0 0 0 112 0 L 62 -2 A62 15 0 0 1 -62 -2Z" fill="#ffd23a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M-90 14 q30 18 70 20" stroke="#fff6b0" stroke-width="8" fill="none" stroke-linecap="round"/>'
             '<path d="M30 30 q30 -4 56 -18" stroke="#ff7a3a" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.8"/>')
    # duck head on the right
    o.append(f'<path d="M86 -6 q4 -46 24 -60" stroke="{OL}" stroke-width="30" fill="none" stroke-linecap="round"/>'
             '<path d="M86 -6 q4 -46 24 -60" stroke="#ffd23a" stroke-width="20" fill="none" stroke-linecap="round"/>'
             f'<circle cx="112" cy="-80" r="30" fill="#ffd23a" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M136 -82 q26 -2 30 8 q-14 10 -30 4z" fill="#ff8a2a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<circle cx="118" cy="-88" r="5" fill="{OL}"/><circle cx="120" cy="-90" r="1.6" fill="#fff"/>')
    o.append('</g>')
    return "".join(o)


def ring_full(x, y, rot=0.0, s=1.0):
    return ring_back(x, y, rot, s) + ring_front(x, y, rot, s)


def pump_svg(press=0.0):
    x, y = PUMP
    o = [f'<g transform="translate({x} {y})">']
    o.append(f'<ellipse cx="0" cy="6" rx="62" ry="14" fill="url(#shadow)"/>')
    o.append(f'<path d="M-56 10 h112 l-10 -26 h-92z" fill="#3fa0e0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    py = -16 + 14 * press
    o.append(f'<g transform="rotate({-14 + 12*press:.1f} -50 -14)"><rect x="-50" y="{-30:.1f}" width="104" height="18" rx="8" fill="#ffd23a" stroke="{OL}" stroke-width="5"/>'
             '<path d="M-36 -24 h70" stroke="#fff6b0" stroke-width="4" stroke-linecap="round"/></g>')
    o.append(f'<circle cx="-56" cy="0" r="9" fill="#e8ecf2" stroke="{OL}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def hose(p1, t, slack=40):
    x0, y0 = PUMP[0] - 60, PUMP[1]
    x1, y1 = p1
    mx, my = (x0 + x1) / 2, max(y0, y1) + slack
    return (f'<path d="M{x0} {y0} Q {mx:.0f} {my:.0f} {x1:.0f} {y1:.0f}" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{x0} {y0} Q {mx:.0f} {my:.0f} {x1:.0f} {y1:.0f}" fill="none" stroke="#3a3650" stroke-width="6" stroke-linecap="round"/>')


def flamingo(t, p, cx, look_up=0.0):
    """giant inflatable flamingo; p=0 flat on the deck, 1 = huge. drawn in its own (tilt) frame, base at (cx, F)."""
    rx, ry = flam_dims(p)
    o = []
    by = F - ry
    if p < 0.05:
        # flat crumpled vinyl puddle + flat neck/head
        o.append(f'<path d="M{cx-130} {F-2} q20 -26 70 -18 q40 -14 80 -2 q50 -10 70 12 q6 10 -20 10 h-196 q-14 0 -4 -2z" fill="url(#flam)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M{cx-80} {F-14} q30 6 60 -4 M{cx+10} {F-16} q24 8 50 0" stroke="#ffd0e2" stroke-width="5" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{cx+92} {F-6} q50 -2 80 -12" stroke="{OL}" stroke-width="22" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{cx+92} {F-6} q50 -2 80 -12" stroke="#ff9cc4" stroke-width="13" fill="none" stroke-linecap="round"/>'
                 f'<ellipse cx="{cx+186}" cy="{F-20}" rx="24" ry="14" fill="#ff9cc4" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{cx+206} {F-24} l26 8 l-24 8z" fill="#2a2a30" stroke="{OL}" stroke-width="3"/>'
                 f'<path d="M{cx+180} {F-22} l8 0" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>')
        return "".join(o)
    # tail
    o.append(f'<path d="M{cx-rx*0.92:.1f} {by-ry*0.25:.1f} l{-rx*0.28:.1f} {-ry*0.45:.1f} l{rx*0.12:.1f} {ry*0.55:.1f}z" fill="#ff8fb8" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    # body
    o.append(f'<ellipse cx="{cx}" cy="{by:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="url(#flam)" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<path d="M{cx-rx*0.6:.1f} {by-ry*0.05:.1f} q{rx*0.4:.1f} {ry*0.4:.1f} {rx*0.85:.1f} {-ry*0.05:.1f}" fill="none" stroke="#e05890" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{cx-rx*0.42:.1f}" cy="{by-ry*0.55:.1f}" rx="{rx*0.22:.1f}" ry="{ry*0.12:.1f}" fill="#ffffff" opacity="0.55" transform="rotate(-20 {cx-rx*0.42:.1f} {by-ry*0.55:.1f})"/>')
    # neck + head
    nx0, ny0 = cx + rx * 0.72, by - ry * 0.55
    hx = cx + rx * 0.86 + 40 * p
    hy = F - 2 * ry - 70 * p - 40 * look_up
    ctrl = (nx0 + 120 * p, ny0 - (ny0 - hy) * 0.3)
    nw = 16 + 26 * p
    o.append(f'<path d="M{nx0:.1f} {ny0:.1f} Q {ctrl[0]:.1f} {ctrl[1]:.1f} {hx:.1f} {hy:.1f}" fill="none" stroke="{OL}" stroke-width="{nw+12:.1f}" stroke-linecap="round"/>'
             f'<path d="M{nx0:.1f} {ny0:.1f} Q {ctrl[0]:.1f} {ctrl[1]:.1f} {hx:.1f} {hy:.1f}" fill="none" stroke="#ff9cc4" stroke-width="{nw:.1f}" stroke-linecap="round"/>')
    hr = 20 + 34 * p
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{hr:.1f}" fill="#ff9cc4" stroke="{OL}" stroke-width="6"/>')
    # beak (points left, toward the sunbed)
    o.append(f'<path d="M{hx-hr*0.7:.1f} {hy-hr*0.1:.1f} q{-hr*0.9:.1f} {hr*0.1:.1f} {-hr*1.2:.1f} {hr*0.9:.1f} q{hr*0.5:.1f} {-hr*0.2:.1f} {hr*1.0:.1f} {-hr*0.25:.1f}z" fill="#ffffff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{hx-hr*1.75:.1f} {hy+hr*0.6:.1f} q{hr*0.15:.1f} {hr*0.35:.1f} {hr*0.35:.1f} {hr*0.2:.1f} l{-hr*0.05:.1f} {-hr*0.4:.1f}z" fill="#2a2a30"/>')
    o.append(f'<circle cx="{hx-hr*0.15:.1f}" cy="{hy-hr*0.25:.1f}" r="{hr*0.16:.1f}" fill="{OL}"/><circle cx="{hx-hr*0.1:.1f}" cy="{hy-hr*0.32:.1f}" r="{hr*0.06:.1f}" fill="#fff"/>')
    o.append(f'<path d="M{hx-hr*0.4:.1f} {hy-hr*0.5:.1f} l{hr*0.5:.1f} {hr*0.08:.1f}" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    # valve on the body
    o.append(f'<rect x="{cx+rx*0.55:.1f}" y="{F-26:.1f}" width="16" height="14" rx="3" fill="#ffffff" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def flam_valve(p, cx, tilt):
    rx, ry = flam_dims(p)
    if p < 0.05:
        return rot_pt(cx + 120, F - 8, BC, F, tilt)
    return rot_pt(cx + rx * 0.55 + 8, F - 18, BC, F, tilt)


def scraps(t):
    if t < T_POP:
        return ""
    p = seg(t, T_POP, T_POP + 1.1)
    rnd = random.Random(21)
    o = []
    for k in range(12):
        a = math.radians(rnd.uniform(190, 350))
        v = rnd.uniform(500, 1000)
        tt = p * 1.1
        x = 600 + v * math.cos(a) * tt
        y = 1150 + v * math.sin(a) * tt + 1300 * tt * tt
        if y > F - 6:
            y = F - 6
        r = rnd.uniform(-180, 180) + 600 * p
        o.append(f'<path transform="translate({x:.0f} {y:.0f}) rotate({r:.0f})" d="M-22 -8 q10 -10 26 -4 q14 6 18 14 q-20 8 -44 -10z" fill="#ff8fb8" stroke="{OL}" stroke-width="4"/>')
    # the deflated rag left under the bed
    if t > T_BEDLAND:
        o.append(f'<path d="M470 {F-2} q30 -16 80 -10 q40 -16 90 0 q40 -6 60 8 z" fill="url(#flam)" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M700 {F-4} q40 -4 70 -14" stroke="{OL}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M700 {F-4} q40 -4 70 -14" stroke="#ff9cc4" stroke-width="8" fill="none" stroke-linecap="round"/>'
                 f'<circle cx="780" cy="{F-20}" r="16" fill="#ff9cc4" stroke="{OL}" stroke-width="4"/><path d="M776 {F-26} l8 4" stroke="{OL}" stroke-width="3"/><path d="M788 {F-20} l-6 -4 m0 8 l6 -4" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def tag_svg(x, y, rot, s=1.0, glow=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">']
    o.append(f'<path d="M0 0 v26" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<path d="M-26 26 h52 v54 l-10 12 h-32 l-10 -12z" fill="#ffd23a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<circle cx="0" cy="34" r="4" fill="{OL}"/>')
    # wrench icon
    o.append(f'<g transform="translate(0 60) rotate(-40)"><rect x="-4" y="-18" width="8" height="30" rx="3" fill="#6a7080" stroke="{OL}" stroke-width="2.5"/>'
             f'<path d="M-10 -22 a10 10 0 1 0 20 0 l-5 0 l0 6 l-10 0 l0 -6z" fill="#6a7080" stroke="{OL}" stroke-width="2.5" stroke-linejoin="round"/></g>')
    o.append('<path d="M-17 44 l34 32 M17 44 l-34 32" stroke="#e8302a" stroke-width="7" stroke-linecap="round"/>')
    if glow > 0:
        o.append(f'<circle cx="0" cy="58" r="50" fill="#fff6a8" opacity="{0.35*glow:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def cushion(x0, x1, y0=-40, y1=0):
    """striped cushion slab in local coords (x along the panel)."""
    w = x1 - x0
    o = [f'<rect x="{x0:.1f}" y="{y0}" width="{w:.1f}" height="{y1-y0}" rx="12" fill="#ffffff" stroke="{OL}" stroke-width="6"/>']
    k = 0
    xs = x0 + 10
    while xs < x1 - 20:
        o.append(f'<rect x="{xs:.1f}" y="{y0+3}" width="{min(22, x1-12-xs):.1f}" height="{y1-y0-6}" fill="#2fb3a8"/>')
        xs += 44
        k += 1
    o.append(f'<rect x="{x0:.1f}" y="{y0}" width="{w:.1f}" height="{y1-y0}" rx="12" fill="none" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M{x0+14:.1f} {y0+8} h{w-28:.1f}" stroke="#ffffff" stroke-width="4" opacity="0.6"/>')
    return "".join(o)


def sunbed(t, b, ptow=False, closed_eyes=None):
    """drawn in bed-local coords inside the bed transform."""
    o = [f'<g transform="{bed_tr(b)}">']
    # legs + frame (fixed part)
    for lx in (BH + 22, FH - 16):
        o.append(f'<path d="M{lx} {HY} L{lx + (8 if lx > 500 else -8)} {F-4}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M{lx} {HY} L{lx + (8 if lx > 500 else -8)} {F-4}" stroke="url(#chrome)" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<rect x="{BH-8}" y="{HY-4}" width="{FH-BH+16}" height="14" rx="7" fill="url(#chrome)" stroke="{OL}" stroke-width="5"/>')
    # tag hanging under the seat frame
    sway = 6 * math.sin(t * 2.3)
    if t >= T_SHUT:
        sway += 34 * math.exp(-(t - T_SHUT) * 2.2) * math.sin((t - T_SHUT) * 9)
    if t >= T_TAG:
        sway += 26 * math.exp(-(t - T_TAG) * 2.5) * math.sin((t - T_TAG) * 11)
    o.append(tag_svg(BH + 14, HY + 10, sway, 1.0, 1 - seg(t, T_TAG, T_TAG + 0.7) if t >= T_TAG else 0.0))
    # seat cushion (fixed)
    o.append(f'<g transform="translate(0 {HY})">{cushion(BH, FH)}</g>')
    if ptow and b["af"] < 30:
        o.append(towel_flat(BH + 10, BEND - 14, CT, "#8a52d0", "#ffd23a"))
    closed = b["closed"]
    e = b["e"]
    af = b["af"]
    lift_b = 140 * seg(e, 110, 180)
    lift_f = 180 * seg(af, 100, 180)
    if closed and closed_eyes is not None:
        o.append(closed_eyes)
    # foot section (rotates about FH)
    o.append(f'<g transform="translate(0 {-lift_f:.1f}) rotate({-af:.2f} {FH} {HY})">'
             f'<rect x="{FH}" y="{HY-4}" width="{FLEN}" height="14" rx="7" fill="url(#chrome)" stroke="{OL}" stroke-width="5"/>'
             f'<g transform="translate(0 {HY})">{cushion(FH + 4, BEND)}</g>'
             + (towel_flat(FH + 4, BEND - 14, CT, "#8a52d0", "#ffd23a") if ptow and 0 < af < 179 and af >= 30 else "") +
             f'<path d="M{BEND-20} {HY+6} l10 40" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M{BEND-20} {HY+6} l10 40" stroke="url(#chrome)" stroke-width="6" stroke-linecap="round"/>'
             '</g>')
    # backrest (rotates about BH): local panel points left (-BLEN..0)
    o.append(f'<g transform="translate(0 {-lift_b:.1f}) rotate({e:.2f} {BH} {HY})">'
             f'<rect x="{BH-BLEN}" y="{HY-4}" width="{BLEN}" height="14" rx="7" fill="url(#chrome)" stroke="{OL}" stroke-width="5"/>'
             f'<g transform="translate(0 {HY})">{cushion(BH - BLEN, BH - 4)}</g></g>')
    if not closed and e < 60:
        # backrest prop strut
        ex, ey = rot_pt(BH - BLEN * 0.7, HY, BH, HY, e)
        o.append(f'<path d="M{ex:.0f} {ey:.0f} L{BH-30} {HY+4}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M{ex:.0f} {ey:.0f} L{BH-30} {HY+4}" stroke="url(#chrome)" stroke-width="6" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def clam_eyes(t):
    """the two squashed bodies between the shut layers, eyes peeking (bed-local coords)."""
    op = seg(t, T_EYES, T_EYES + 0.2)
    y0, y1 = HY - 102, HY - 38
    cy = (y0 + y1) / 2
    jig = 3 * math.sin(t * 23) if t < T_HOPS[0] else 0.0
    o = []
    # bodies bulging out of both ends
    o.append(f'<ellipse cx="{BH - 4 + jig:.1f}" cy="{cy:.1f}" rx="46" ry="34" fill="#9466e0" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{BH - 18 + jig:.1f}" cy="{cy - 12:.1f}" rx="12" ry="6" fill="#ffffff" opacity="0.4"/>')
    o.append(f'<ellipse cx="{FH + 4 - jig:.1f}" cy="{cy:.1f}" rx="44" ry="32" fill="#ffd23c" stroke="{NS}" stroke-width="6"/>'
             f'<ellipse cx="{FH + 14 - jig:.1f}" cy="{cy - 12:.1f}" rx="10" ry="5" fill="#ffffff" opacity="0.5"/>')
    o.append(f'<rect x="{BH}" y="{y0}" width="{FH-BH}" height="{y1-y0}" fill="#9466e0"/>'
             f'<rect x="{CC}" y="{y0}" width="{FH-CC}" height="{y1-y0}" fill="#ffd23c"/>'
             f'<path d="M{BH} {y0} H{FH} M{BH} {y1} H{FH}" stroke="{OL}" stroke-width="5"/>')
    if op > 0:
        blink = 1.0
        for tb in (T_EYES + 0.9, T_EYES + 2.2):
            if 0 <= t - tb < 0.12:
                blink = 0.15
        gy = cy + 2
        o.append(f'<g opacity="{op:.2f}"><ellipse cx="465" cy="{gy:.1f}" rx="15" ry="{14*blink:.1f}" fill="#fff" stroke="{OL}" stroke-width="3"/><ellipse cx="499" cy="{gy:.1f}" rx="15" ry="{14*blink:.1f}" fill="#fff" stroke="{OL}" stroke-width="3"/>'
                 f'<circle cx="471" cy="{gy+3:.1f}" r="{6*blink:.1f}" fill="{INK}"/><circle cx="505" cy="{gy+3:.1f}" r="{6*blink:.1f}" fill="{INK}"/>'
                 f'<path d="M448 {gy-20:.1f} l30 10 M516 {gy-20:.1f} l-30 10" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
                 f'<ellipse cx="552" cy="{gy:.1f}" rx="6" ry="{8*blink:.1f}" fill="#2a1a10"/><ellipse cx="578" cy="{gy:.1f}" rx="6" ry="{8*blink:.1f}" fill="#2a1a10"/>'
                 f'<circle cx="554" cy="{gy-3:.1f}" r="{2.2*blink:.1f}" fill="#fff"/><circle cx="580" cy="{gy-3:.1f}" r="{2.2*blink:.1f}" fill="#fff"/>'
                 f'<ellipse cx="540" cy="{gy+12:.1f}" rx="7" ry="4" fill="#ff7fa0" opacity="0.6"/><ellipse cx="592" cy="{gy+12:.1f}" rx="7" ry="4" fill="#ff7fa0" opacity="0.6"/></g>')
    return "".join(o)


# ================================================================ Grumpo
def g_state(t, b):
    st = {"x": 280.0, "y": GGY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "grumpy", "face": None, "look": (0, 0),
          "red": 0.0, "hl": None, "hr": None, "glasses": "up", "layer": "behind", "vis": True}
    if t < T_THROW + 0.1:
        p = seg(t, 0, T_NLAND)
        x = lerp(305, 330, eout(p))
        bob = 10 * abs(math.sin(t * 20)) * (1 - p)
        st.update(x=x, y=GGY - bob, ex="angry", look=(1, 0), layer="front")
        if t < T_THROW:
            q = seg(t, 0.45, T_THROW)
            st["hr"] = (x + lerp(60, -60, q), st["y"] - lerp(60, 170, q))
            st["hl"] = (x - 120, st["y"] + 30)
        else:
            q = seg(t, T_THROW, T_THROW + 0.1)
            st["hr"] = (x + lerp(-60, 170, q), st["y"] - lerp(170, 140, q))
            st["hl"] = (x - 120, st["y"] + 30)
        return st
    if t < T_GWALK0:
        st.update(x=330, layer="front")
        st["ex"] = "angry" if t < T_GTOW_HIT + 0.1 else "angry"
        st["look"] = (1, -0.5) if t < T_GTOW_HIT + 0.15 else (1, 0)
        if T_NTOW_LAND <= t:
            st["red"] = 0.45 * seg(t, T_NTOW_LAND, T_NTOW_LAND + 0.3)
            st["look"] = (1, 0.2)
        st["hl"] = (160, GGY + 40)
        st["hr"] = (400 - 40 * seg(t, T_THROW + 0.1, T_THROW + 0.4), GGY + 40)
        if T_GTOW_HIT <= t < T_NTOW_LAND + 0.1:
            st["ex"] = "shock"
        return st
    if t < T_PINCH:
        p = eio(seg(t, T_GWALK0, T_GWALK1))
        x = lerp(330, 575, p)
        st.update(x=x, y=GGY - 10 * abs(math.sin((t - T_GWALK0) * 12)) * (1 - seg(t, T_GWALK1 - 0.05, T_GWALK1)), ex="grumpy", look=(1, 0.3),
                  red=0.45 * (1 - p), layer="front" if x < 390 else "behind")
        st["hl"] = (x - 110, st["y"] + 40)
        st["hr"] = (x + 110, st["y"] + 40)
        return st
    st["x"], st["y"] = 575, GGY
    st["layer"] = "behind"
    if t < T_YANK:
        st["ex"] = "smug"
        st["look"] = (1, 0.5)
        if t < T_FLICK:
            p = eout(seg(t, T_PINCH, T_PINCH + 0.25))
            q = eio(seg(t, T_PINCH + 0.3, T_PINCH + 0.45))
            st["hr"] = (lerp(600, 640, p), lerp(GGY + 40, CT - 6, p) - 150 * q)
            st["look"] = (1, 0.6 - 1.0 * q)
        else:
            p = seg(t, T_FLICK, T_FLICK + 0.12)
            st["hr"] = (640 + 30 * p, CT - 156 - 10 * p)
            st["look"] = (1, -0.2)
            st["ex"] = "smug"
        st["hl"] = (460, GGY + 40)
        if t >= T_FLICK + 0.25:
            st["hr"] = (640, GGY + 10)
            st["face"] = "laugh" if t < T_YTOW_POOL + 0.1 else None
        return st
    if t < T_NIDEA:
        # yank own towel off the parasol, snap it onto the sunbed
        st["ex"] = "grumpy"
        st["look"] = (-0.2, -1)
        if t < T_YANK + 0.12:
            p = eout(seg(t, T_YANK - 0.15, T_YANK))
            st["hl"] = (lerp(460, 495, p), lerp(GGY + 40, 1080, p))
        elif t < T_TLAY:
            p = eio(seg(t, T_YANK + 0.05, T_TLAY - 0.05))
            st["hl"] = (lerp(495, 470, p), lerp(1080, 1200, p) + 40 * math.sin(p * math.pi))
            st["hr"] = (lerp(600, 780, p), lerp(1100, 1220, p))
            st["look"] = (1, 0.4)
        else:
            st["ex"] = "smug"
            st["look"] = (1, 0)
            p = seg(t, T_TLAY, T_NIDEA)
            st["hl"] = (505 + 20 * math.sin(p * 40), GGY - 30)
            st["hr"] = (645 - 20 * math.sin(p * 40), GGY - 30)
        return st
    if t < T_GLIFT:
        st["ex"] = "smug"
        st["look"] = (1, 0.2)
        st["hl"] = (475, GGY - 20)
        st["hr"] = (675, GGY - 20)
        if t >= T_NSIT - 0.1:
            st["ex"] = "shock" if t < T_GMAD else "angry"
            st["look"] = (1, 0.2)
            st["red"] = 0.55 * seg(t, T_GMAD, T_GMAD + 0.3)
        return st
    if t < T_GHOP:
        st["ex"] = "angry"
        st["red"] = 0.55
        st["face"] = "strain" if t < T_SPIN else None
        st["look"] = (1, -1)
        st["layer"] = "front"
        return st   # hands set from ring position in frame()
    if t < T_GLIE:
        p = seg(t, T_GHOP, T_GLIE)
        x, y = arc(eio(p), (575, GGY), (540, CT - 100), 170)
        st.update(x=x, y=y, rot=-22 * eio(p), ex="smug", look=(-1, -0.3), red=0.55 * (1 - p), layer="on" if p > 0.45 else "behind")
        st["hl"] = (x - 130, y - 40)
        st["hr"] = (x + 130, y - 40)
        if p > 0.85:
            q = seg(p, 0.85, 1)
            st["sx"], st["sy"] = 1 + 0.12 * math.sin(q * math.pi), 1 - 0.12 * math.sin(q * math.pi)
        return st
    if t < T_SLIDE0:
        x, y = bxf(b, 540, CT - 100)
        st.update(x=x, y=y, rot=-22 + b["tilt"], ex="smug", glasses="down", layer="on")
        st["sx"], st["sy"] = 1.04, 0.96
        breath = 0.02 * math.sin(t * 2.5)
        st["sy"] += breath
        hx1, hy1 = bxf(b, 450, CT - 214)
        hx2, hy2 = bxf(b, 630, CT - 234)
        st["hl"], st["hr"] = (hx1, hy1), (hx2, hy2)
        if t >= T_GPEEK:
            st["glasses"] = "up"
            st["face"] = "peek" if t < T_GSHOCK else None
            st["look"] = (1, 0.8)
            if t >= T_HEAD:
                st["look"] = (1, 0.2)
            if t >= T_GSHOCK:
                st["ex"] = "shock"
                st["look"] = (1, 0.6 + 0.3 * math.sin(t * 6))
                jit = 3 * math.sin(t * 60)
                st["x"] += jit
                hx1, hy1 = bxf(b, 490, CT - 64)
                hx2, hy2 = bxf(b, 660, CT - 64)
                st["hl"], st["hr"] = (hx1, hy1 + 10 * math.sin(t * 40)), (hx2, hy2 - 10 * math.sin(t * 40))
        return st
    if t < T_SLIDE1:
        p = ein(seg(t, T_SLIDE0, T_SLIDE1))
        x, y = bxf(b, lerp(540, 800, p), CT - 100)
        st.update(x=x, y=y, rot=-22 + b["tilt"] + 40 * p, ex="shock", look=(1, 0.8), layer="on")
        st["hl"] = (x - 140, y - 90)
        st["hr"] = (x + 120, y - 110)
        return st
    if t < T_GSPLASH:
        b0 = bed_state(T_SLIDE1)
        x0, y0 = bxf(b0, 800, CT - 100)
        p = seg(t, T_SLIDE1, T_GSPLASH)
        x, y = arc(p, (x0, y0), (1150, WL + 10), 60)
        x = lerp(x0, 1150, p)
        y = y0 + (WL + 10 - y0) * p * p + (-180) * 4 * p * (1 - p) * 0.5
        st.update(x=x, y=y, rot=18 + 300 * p, ex="shock", look=(0, 1), layer="air")
        st["hl"] = (x - 150, y - 60 + 30 * math.sin(t * 30))
        st["hr"] = (x + 150, y - 60 - 30 * math.sin(t * 30))
        return st
    if t < T_ERUPT:
        k = t - T_GSPLASH
        y = WL + 150 - 120 * math.exp(-k * 3)
        st.update(x=1150 + 20 * math.sin(k * 1.5), y=y, rot=8 * math.sin(k * 2), ex="angry", red=0.3 + 0.4 * seg(t, T_BUBBLE, T_ERUPT), look=(-1, -0.6), layer="pool", glasses="none")
        st["hl"] = (st["x"] - 130, y - 30 + 30 * math.sin(t * 5))
        st["hr"] = (st["x"] + 130, y - 30 - 30 * math.sin(t * 5))
        return st
    if t < T_FLOP:
        p = seg(t, T_ERUPT, T_FLOP)
        x = lerp(1150, 690, p)
        y = lerp(WL + 30, CT - 104, p) - 520 * 4 * p * (1 - p)
        st.update(x=x, y=y, rot=-360 * eio(p), ex="angry", red=0.7, look=(-1, 0.6), layer="air", glasses="none")
        st["hl"] = (x - 140, y - 100)
        st["hr"] = (x + 140, y - 100)
        if p > 0.7:
            st["hl"] = (x - 170, y - 20)
            st["hr"] = (x + 170, y - 20)
        return st
    if t < T_SHUT:
        st.update(x=690, y=CT - 84, ex="angry", red=0.7, look=(-1, 0.6), layer="on", glasses="none")
        st["sx"], st["sy"] = 1.25, 0.78
        st["hl"] = (530, CT - 64)
        st["hr"] = (850, CT - 64)
        if t >= T_SNAP:
            st["ex"] = "shock"
        return st
    st["vis"] = False
    return st


# ================================================================ Nibbo
def n_state(t, b):
    st = {"x": 800.0, "y": NGY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "happy", "face": None, "look": (0, 0),
          "hands": [], "layer": "front", "ring": None, "vis": True, "glasses": False}
    if t < T_NLAND:
        p = seg(t, 0, T_NLAND)
        x, y = arc(p, (975, 1230), (880, NGY), 90)
        st.update(x=x, y=y, face="frown", look=(-1, 0), rot=-10 + 10 * p)
        st["hands"] = [(x - 100, y - 120)]
        if p > 0.9:
            q = seg(p, 0.9, 1)
            st["sx"], st["sy"] = 1 + 0.1 * math.sin(q * math.pi), 1 - 0.1 * math.sin(q * math.pi)
        return st
    sx_, sy_ = squash(t, T_NLAND, 0.25, 0.22)
    st["sx"], st["sy"] = sx_, sy_
    if t < T_NIDEA:
        st["face"] = "frown"
        st["look"] = (-1, 0)
        if t < T_THROW + 0.1:
            q = seg(t, T_NLAND, T_THROW)
            st["hands"] = [(lerp(780, 770, q), lerp(NGY - 120, NGY - 60, q))]
        elif t < T_NTOW_LAND + 0.05:
            st["hands"] = [(780, NGY - 20)]
            st["look"] = (-1, 0)
        elif t < T_PINCH:
            # cheer
            st["face"] = "excited"
            hop = abs(math.sin((t - T_NTOW_LAND) * 9))
            st["y"] = NGY - 50 * hop
            st["hands"] = [(880 - 110, st["y"] - 110), (880 + 110, st["y"] - 110)]
            if t > T_NTOW_LAND + 0.7:
                st["face"] = "sly"
                st["y"] = NGY
                st["hands"] = [(780, NGY - 10), (980, NGY - 10)]
                st["look"] = (-1, 0)
        elif t < T_FLICK:
            st["face"] = "gasp"
            st["look"] = (-1, -0.5)
        elif t < T_YTOW_POOL + 0.1:
            p = seg(t, T_FLICK, T_YTOW_POOL)
            st["face"] = "gasp"
            st["look"] = (lerp(-1, 1, p), lerp(-1, 0.8, p))
            st["rot"] = lerp(0, 20, math.sin(p * math.pi))
            st["hands"] = [(880 + 100, NGY - 120 + 60 * p)]
        else:
            st["face"] = "frown"
            st["look"] = (-1, 0)
            if t >= T_TLAY:
                st["face"] = "frown"
                st["sx"], st["sy"] = 1.04, 0.96
        return st
    if t < T_NGRAB:
        p = eio(seg(t, T_NIDEA + 0.15, T_NGRAB - 0.05))
        x = lerp(880, 950, p)
        st.update(x=x, y=NGY - 40 * math.sin(p * math.pi), face="sly" if t < T_NIDEA + 0.2 else "excited", look=(1, 0.5))
        st["hands"] = [(x + 110, NGY + 20 * p)]
        return st
    if t < T_NRUN1:
        p = eio(seg(t, T_NGRAB, T_NRUN1))
        x = lerp(950, 760, p)
        st.update(x=x, y=NGY - 18 * abs(math.sin((t - T_NGRAB) * 14)), face="excited", look=(-1, 0))
        rx, ry = x, st["y"] - NR - 60
        st["ring"] = ("over", rx, ry, -10 * math.sin(t * 14))
        st["hands"] = [(x - 90, ry + 10), (x + 90, ry + 10)]
        return st
    if t < T_NSIT:
        p = seg(t, T_NRUN1, T_NSIT)
        x, y = arc(eout(p), (760, NGY), (650, CT - 66), 150)
        st.update(x=x, y=y, face="excited", look=(-1, 0), layer="on", rot=-12 * math.sin(p * math.pi))
        st["ring"] = ("waist", x, y + 52 * p + (-NR - 60) * (1 - p) * (1 - p), 0)
        st["hands"] = [(x - 120, y - 60), (x + 120, y - 60)]
        return st
    if t < T_GLIFT:
        st.update(x=650, y=CT - 66, layer="on", ex="cool", face=None, glasses=True)
        sx_, sy_ = squash(t, T_NSIT, 0.25, 0.2)
        st["sx"], st["sy"] = sx_, sy_
        st["ring"] = ("waist", 650, CT - 14, 0)
        st["hands"] = [(565, CT - 160), (735, CT - 160)]
        if t >= T_GMAD + 0.1:
            st["rot"] = 4 * math.sin(t * 3)
        return st
    if t < T_HURL:
        if t < T_SPIN:
            p = eio(seg(t, T_GLIFT, T_SPIN))
            x, y = lerp(650, 510, p), lerp(CT - 66, 990, p)
        else:
            p = seg(t, T_SPIN, T_HURL)
            a = math.radians(-90 + 360 * eio(p) + 40 * p)
            x, y = 500 + 250 * math.cos(a), 1120 + 170 * math.sin(a)
        st.update(x=x, y=y, layer="air", ex="happy", face="gasp", look=(0, 1), rot=-200 * seg(t, T_SPIN, T_HURL))
        st["ring"] = ("waist", x, y + 52, 0)
        st["hands"] = [(x - 120, y - 90), (x + 120, y - 90)]
        return st
    if t < T_NSPLASH:
        p = seg(t, T_HURL, T_NSPLASH)
        a = math.radians(-90 + 400)
        x0, y0 = 500 + 250 * math.cos(a), 1120 + 170 * math.sin(a)
        x, y = arc(p, (x0, y0), (1170, WL - 62), 200)
        st.update(x=x, y=y, layer="air", ex="dizzy", face=None, rot=-200 - 540 * p)
        st["ring"] = ("waist", x, y + 52, 0)
        st["hands"] = [(x - 120, y - 90 + 20 * math.sin(t * 30)), (x + 120, y - 90 - 20 * math.sin(t * 30))]
        return st
    if t < T_NOUT:
        k = t - T_NSPLASH
        x = 1170 - 100 * eio(seg(t, T_NSPLASH + 0.2, T_NSEE))
        y = WL - 62 + 20 * math.exp(-k * 4) * math.sin(k * 16) + 4 * math.sin(t * 3)
        st.update(x=x, y=y, layer="pool", ex="dizzy", face=None, rot=8 * math.sin(t * 2))
        st["ring"] = ("waist", x, y + 52, 0)
        if t >= T_NSPLASH + 0.55:
            st["ex"] = "happy"
            st["face"] = "frown"
            st["look"] = (-1, 0)
        if t >= T_NSEE:
            st["face"] = "sly"
            st["look"] = (-1, 0.6)
        st["hands"] = [(x - 110, y + 40), (x + 110, y + 40)]
        return st
    if t < T_NDECK:
        p = seg(t, T_NOUT, T_NDECK)
        x, y = arc(p, (1070, WL - 62), (920, NGY), 160)
        st.update(x=x, y=y, face="sly", look=(-1, 0.3), layer="front")
        st["hands"] = [(x - 110, y - 60)]
        return st
    if t < T_DRAG1:
        p = eio(seg(t, T_NDECK + 0.05, T_DRAG1))
        x = lerp(920, 760, p)
        hop = abs(math.sin((t - T_NDECK) * 11))
        st.update(x=x, y=NGY - 18 * hop, face="sly", look=(-1, 0.4), layer="front")
        st["hands"] = [(x - 100, NGY + 60), (x - 70, NGY + 70)]
        return st
    if t < T_NPUMP:
        p = seg(t, T_DRAG1, T_NPUMP)
        x, y = arc(eio(p), (760, NGY), (PUMP[0] - 6, PUMP[1] - 30 - NR), 110)
        st.update(x=x, y=y, face="sly", look=(-1, 0), layer="front")
        st["hands"] = [(x - 100, y - 30), (x + 100, y - 30)]
        return st
    if t < T_POP + 0.05:
        base = PUMP[1] - 30 - NR
        hop = 0.0
        for tk in STROKES:
            if tk - 0.18 <= t < tk:
                q = seg(t, tk - 0.18, tk)
                hop = math.sin(q * math.pi) * min(1, (STROKES[1] - STROKES[0]) / 0.3)
        y = base - 70 * hop
        st.update(x=PUMP[0] - 6, y=y, face="sly", look=(-1, -0.4), layer="front")
        for tk in STROKES:
            if 0 <= t - tk < 0.12:
                st["sx"], st["sy"] = 1.12, 0.88
        if t > STROKES[5]:
            st["face"] = "excited"
            st["look"] = (-1, -0.8)
        st["hands"] = [(st["x"] - 110, y - 70 - 30 * hop), (st["x"] + 110, y - 70 - 30 * hop)]
        if t >= T_SLIDE0:
            st["face"] = "laugh"
            st["y"] = base - 10 * abs(math.sin(t * 20))
            st["hands"] = [(st["x"] - 70, st["y"] + 60), (st["x"] + 70, st["y"] + 60)]
        if t >= T_POP:
            st["face"] = "squish"
        return st
    if t < T_NRUN:
        st.update(x=PUMP[0] - 6, y=PUMP[1] - 30 - NR, face="squish" if t < T_POP + 0.3 else "gasp", look=(-1, -0.3), layer="front")
        if t >= T_BEDLAND:
            st["face"] = "excited"
        return st
    if t < T_NHOP:
        p = eio(seg(t, T_NRUN, T_NHOP))
        x = lerp(PUMP[0] - 6, 800, p)
        st.update(x=x, y=lerp(PUMP[1] - 30 - NR, NGY, p) - 20 * abs(math.sin((t - T_NRUN) * 14)), face="excited", look=(-1, 0), layer="front")
        st["hands"] = [(x - 100, st["y"] - 90), (x + 100, st["y"] - 90)]
        return st
    if t < T_NLIE:
        p = seg(t, T_NHOP, T_NLIE)
        x, y = arc(eio(p), (800, NGY), (540, CT - 90), 160)
        st.update(x=x, y=y, face="excited", rot=-24 * p, layer="on")
        st["hands"] = [(x - 110, y - 100), (x + 110, y - 100)]
        return st
    if t < T_SHUT:
        x, y = bxf(b, 540, CT - 90)
        st.update(x=x, y=y, rot=-24, ex="cool", face=None, layer="on", glasses=True)
        st["sx"], st["sy"] = squash(t, T_NLIE, 0.25, 0.2)
        st["sy"] += 0.02 * math.sin(t * 3)
        st["hands"] = [(x - 85, y - 120), (x + 70, y - 130)]
        if t >= T_FLOP - 0.35:
            st["ex"] = "happy"
            st["face"] = "gasp"
            st["look"] = (1, -1)
            st["glasses"] = False
        if t >= T_FLOP:
            st["face"] = "squish"
            st["sx"], st["sy"] = 1.3, 0.7
            st["y"] += 30
        return st
    st["vis"] = False
    return st


# ================================================================ character drawing
def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    ex = g["ex"] if g["face"] is None else "none"
    o = [grumpo(ctx, x, y, GS, ex, g.get("red", 0.0), g["glasses"], g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)]
    if g["face"]:
        o.append(g_face2(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    return "".join(o)


def g_arms(g):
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
    x, y, rot = n["x"], n["y"], n["rot"]
    o = []
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face2(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    return "".join(o)


def n_arms(n):
    if not n["hands"]:
        return ""
    o = []
    for (hx, hy) in n["hands"]:
        side = -1 if hx < n["x"] else 1
        o.append(arm(n["x"] + side * NR * 0.8, n["y"] + 10, hx, hy, NS, 9, -6 if hy < n["y"] else 10))
    for (hx, hy) in n["hands"]:
        o.append(hand(hx, hy, NB, 13))
    return "".join(o)


def nibbo_full(ctx, n, t):
    """Nibbo with his duck ring (back half behind, front half in front)."""
    o = []
    r = n.get("ring")
    if r and r[0] == "waist":
        o.append(ring_back(r[1], r[2], r[3]))
    o.append(draw_nibbo(ctx, n, t))
    if r and r[0] == "waist":
        o.append(ring_front(r[1], r[2], r[3]))
    o.append(n_arms(n))
    if r and r[0] == "over":
        o.append(ring_full(r[1], r[2], r[3]))
    return "".join(o)


# ================================================================ towels
def ytow(t, g, b):
    """Nibbo's yellow towel."""
    col, st = "#ffd23a", "#2fb3a8"
    if t < T_THROW:
        p = seg(t, T_NLAND - 0.1, T_THROW)
        x, y = lerp(780, 770, p), lerp(NGY - 150, NGY - 90, p)
        if t < T_NLAND:
            x, y = arc(seg(t, 0, T_NLAND), (1090 - 100, 1150 - 150), (780, NGY - 150), 120)
        return towel_roll(x, y, col, st, 20, 0.9)
    if t < T_NTOW_LAND:
        p = seg(t, T_THROW, T_NTOW_LAND)
        x, y = arc(p, (770, NGY - 90), (630, CT - 10), 140)
        if p < 0.7:
            return towel_roll(x, y, col, st, -400 * p, 0.9)
        q = seg(p, 0.7, 1)
        w = lerp(90, 200, q)
        return f'<g transform="rotate({-10*(1-q):.1f} {x:.0f} {y:.0f})">' + towel_flat(x - w / 2, x + w / 2, y + 12 * (1 - q), col, st) + '</g>'
    if t < T_PINCH + 0.25:
        return towel_flat(530, 730, CT, col, st)
    if t < T_FLICK:
        hx, hy = g["hr"]
        return towel_hang(hx, hy + 8, col, st, 150, 12 * math.sin(t * 10), 80)
    if t < T_YTOW_POOL:
        p = seg(t, T_FLICK, T_YTOW_POOL)
        x, y = arc(p, (670, CT - 170), (1160, WL - 4), 320)
        return f'<g transform="rotate({720*p:.0f} {x:.0f} {y:.0f})">' + towel_hang(x, y - 60, col, st, 120, 0, 80) + '</g>'
    k = t - T_YTOW_POOL
    x = 1160 + 70 * eout(cl(k / 6))
    return towel_float(x, WL - 4 + 10 * math.exp(-k * 4) * math.sin(k * 14), t, col, st)


def ptow(t, g, b):
    """Grumpo's purple towel (before it lies flat on the sunbed)."""
    col, st = "#8a52d0", "#ffd23a"
    if t < T_THROW:
        hx, hy = g["hr"]
        return towel_roll(hx, hy - 24, col, st, -20, 1.0)
    if t < T_GTOW_HIT:
        p = seg(t, T_THROW, T_GTOW_HIT)
        x, y = arc(p, (450, GGY - 140), (505, 940), 220)
        return towel_roll(x, y, col, st, 500 * p, 1.0)
    if t < T_YANK:
        k = t - T_GTOW_HIT
        sw = 20 * math.exp(-k * 3) * math.sin(k * 10) + 3 * math.sin(t * 2)
        return towel_hang(505, 945, col, st, lerp(40, 170, eout(cl(k / 0.3))), sw, 110)
    if t < T_TLAY:
        p = seg(t, T_YANK, T_TLAY)
        # whip: from hanging to a horizontal sheet slapping onto the cushion
        x, y = arc(eio(p), (505, 1080), (620, CT - 2), 140)
        w = lerp(110, 370, eout(p))
        rot = lerp(-70, 0, eout(p)) + 25 * math.sin(p * 18) * (1 - p)
        return f'<g transform="rotate({rot:.1f} {x:.0f} {y:.0f})">' + towel_flat(x - w / 2, x + w / 2, y, col, st) + '</g>'
    return ""


# ================================================================ camera
CAMKEYS = [
    (0.0, (620, 1140, 1.26)),
    (1.4, (600, 1160, 1.40)),
    (2.5, (640, 1150, 1.38)),
    (3.2, (760, 1170, 1.34)),
    (3.6, (620, 1150, 1.40)),
    (4.2, (770, 1155, 1.36)),
    (4.8, (750, 1160, 1.36)),
    (5.5, (620, 1160, 1.44)),
    (6.2, (620, 1100, 1.32)),
    (6.9, (820, 1150, 1.32)),
    (7.6, (680, 1160, 1.40)),
    (8.2, (840, 1170, 1.38)),
    (9.4, (760, 1170, 1.38)),
    (10.2, (720, 1110, 1.32)),
    (11.0, (700, 1040, 1.28)),
    (11.9, (740, 1010, 1.34)),
    (T_LAST + 0.3, (780, 1040, 1.28)),
    (T_GSPLASH + 0.1, (880, 1170, 1.32)),
    (T_BEDLAND + 0.3, (720, 1170, 1.38)),
    (T_NLIE + 0.1, (680, 1170, 1.40)),
    (T_ERUPT, (860, 1160, 1.32)),
    (T_ERUPT + 0.5, (800, 1100, 1.28)),
    (T_FLOP, (660, 1170, 1.38)),
    (T_SHUT + 0.4, (560, 1220, 1.52)),
    (T_TAG + 0.6, (530, 1250, 1.60)),
    (T_HOPS[1], (760, 1250, 1.45)),
    (T_CSPLASH, (1120, 1280, 1.40)),
    (DUR, (1190, 1290, 1.44)),
]


def shakes():
    return [(T_NLAND, 8, 0.2), (T_TLAY, 6, 0.2), (T_NSIT, 6, 0.2), (T_NSPLASH, 10, 0.3), (T_GSPLASH, 18, 0.4),
            (T_POP, 14, 0.3), (T_BEDLAND, 12, 0.3), (T_ERUPT, 12, 0.3), (T_FLOP, 18, 0.35), (T_SHUT, 12, 0.3),
            (T_HOPS[0] + 0.34, 6, 0.15), (T_HOPS[1] + 0.34, 6, 0.15), (T_HOPS[2] + 0.34, 6, 0.15), (T_CSPLASH, 12, 0.3)]


def camera(t):
    k0 = CAMKEYS[0]
    cx, cy, z = CAMKEYS[-1][1]
    for i in range(1, len(CAMKEYS)):
        k1 = CAMKEYS[i]
        if t <= k1[0]:
            p = eio(seg(t, k0[0], k1[0]))
            a, bb = k0[1], k1[1]
            cx, cy, z = lerp(a[0], bb[0], p), lerp(a[1], bb[1], p), lerp(a[2], bb[2], p)
            break
        k0 = k1
    amp = 0
    for t0, a_, d in shakes():
        if t0 <= t < t0 + d:
            amp = max(amp, a_ * (1 - (t - t0) / d))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ================================================================ frame
def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    b = bed_state(t)
    g = g_state(t, b)
    n = n_state(t, b)

    # ring position when it is not on Nibbo
    ring_free = None
    if t < T_NGRAB:
        ring_free = (1080 + 10 * math.sin(t * 1.3), WL - 8 + 4 * math.sin(t * 3), 3 * math.sin(t * 2))
        if t >= T_NGRAB - 0.15:
            q = seg(t, T_NGRAB - 0.15, T_NGRAB)
            ring_free = (lerp(1080, 1040, q), lerp(WL - 8, WL - 60, q), 10 * q)
    elif t >= T_NOUT:
        k = t - T_NOUT
        ring_free = (1070 - 20 * eout(cl(k / 5)), WL - 8 + 4 * math.sin(t * 3) + 10 * math.exp(-k * 5) * math.sin(k * 15), 3 * math.sin(t * 2))

    # Grumpo's hands on the ring during the lift / spin
    if T_GLIFT <= t < T_HURL and n.get("ring"):
        r = n["ring"]
        g["hl"] = (r[1] - 110, r[2])
        g["hr"] = (r[1] + 110, r[2])
        if t >= T_SPIN:
            g["hl"] = (lerp(g["x"], r[1], 0.7) - 20, lerp(g["y"], r[2], 0.7))
            g["hr"] = (lerp(g["x"], r[1], 0.7) + 20, lerp(g["y"], r[2], 0.7))
            g["x"] += 8 * math.sin(t * 30)
    if T_HURL <= t < T_GHOP:
        p = seg(t, T_HURL, T_GHOP)
        g["hl"] = (g["x"] - 110, g["y"] - 120 * (1 - p) + 40 * p)
        g["hr"] = (g["x"] + 160 * (1 - p) + 110 * p, g["y"] - 140 * (1 - p) + 40 * p)
        g["face"] = None
        g["ex"] = "smug"

    p_inf = inflation(t)
    L = [world_back(t)]
    # parasol (wobbles when the towel is yanked / on big hits)
    pw = wob(t, T_YANK, 0.7, 6, 22) + wob(t, T_GTOW_HIT, 0.5, 3, 25) + wob(t, T_FLOP, 0.6, 4, 24)
    L.append(parasol(t, pw))
    if T_GTOW_HIT <= t < T_YANK:
        L.append(ptow(t, g, b))
    # pool
    L.append(pool_back(t))
    if t >= T_YTOW_POOL:
        L.append(ytow(t, g, b))
    if ring_free:
        L.append(ring_full(*ring_free))
    if g["vis"] and g["layer"] == "pool":
        L.append(draw_grumpo(ctx, g, t) + g_arms(g))
    if n["vis"] and n["layer"] == "pool":
        L.append(nibbo_full(ctx, n, t))
    if b["pool"]:
        L.append(sunbed(t, b, False, clam_eyes(t)))
    L.append(pool_front(t))
    L.append(deck_front())
    # pump + hose
    press = 0.0
    for tk in STROKES:
        if tk - 0.04 <= t < tk + 0.1:
            press = 1 - abs(t - tk - 0.02) / 0.08
    L.append(pump_svg(cl(press)))
    # flamingo (flat on the deck, dragged under the sunbed, inflating)
    fx = 800.0
    if t >= T_NDECK + 0.05:
        fx = lerp(800, BC, eio(seg(t, T_NDECK + 0.05, T_DRAG1)))
    if t < T_POP:
        tilt = b["tilt"]
        L.append(f'<g transform="rotate({tilt:.2f} {BC} {F})">' + flamingo(t, p_inf, fx, seg(t, T_HEAD - 0.1, T_HEAD + 0.15)) + '</g>')
        if t >= T_DRAG1 - 0.2:
            vx, vy = flam_valve(p_inf, fx, tilt)
            L.append(hose((vx, vy), t, 30))
    # shadows
    if g["vis"] and g["layer"] in ("front", "behind"):
        L.append(shadow(g["x"], F + 2, GR * 1.0, 1.0))
    if n["vis"] and n["layer"] == "front" and n["y"] > NGY - 200:
        L.append(shadow(n["x"], F + 2, NR * 1.0, 1.0 - min(0.6, (NGY - n["y"]) / 300)))
    if not b["pool"]:
        L.append(shadow(BC - 40 + b["hx"], F + 4, 300 * (1 - min(0.7, b["lift"] / 500)), 1.0))
    # behind-the-bed characters
    if g["vis"] and g["layer"] == "behind":
        L.append(draw_grumpo(ctx, g, t))
    if n["vis"] and n["layer"] == "behind":
        L.append(nibbo_full(ctx, n, t))
    # the sunbed
    on_ptow = t >= T_TLAY and t < T_SHUT
    if not b["pool"]:
        L.append(sunbed(t, b, on_ptow, clam_eyes(t) if b["closed"] else None))
    if T_THROW <= t < T_PINCH + 0.25 or (t < T_THROW):
        pass
    if t < T_YTOW_POOL:
        L.append(ytow(t, g, b))
    if t < T_GTOW_HIT or T_YANK <= t < T_TLAY:
        L.append(ptow(t, g, b))
    if g["vis"] and g["layer"] == "behind":
        L.append(g_arms(g))
    # on-the-bed / front characters
    if g["vis"] and g["layer"] in ("on", "front"):
        L.append(draw_grumpo(ctx, g, t) + g_arms(g))
    if n["vis"] and n["layer"] in ("on", "front"):
        L.append(nibbo_full(ctx, n, t))
    if n["vis"] and n.get("glasses") and n["layer"] in ("on", "air"):
        pass
    # air layer
    if n["vis"] and n["layer"] == "air":
        L.append(nibbo_full(ctx, n, t))
    if g["vis"] and g["layer"] == "air":
        L.append(draw_grumpo(ctx, g, t) + g_arms(g))
    L.append(scraps(t))

    # ---------------- FX
    FX = []
    if t < 0.55:
        FX.append(speed_lines(g["x"] - 140, g["y"], 0, 0.8 * (1 - t / 0.55)))
        FX.append(speed_lines(n["x"] + 140, n["y"], 180, 0.8 * (1 - t / 0.55)))
    FX.append(puff(880, F - 10, seg(t, T_NLAND, T_NLAND + 0.35), 0.6))
    if T_NTOW_LAND <= t < T_NTOW_LAND + 0.6:
        FX.append(puff(630, CT - 10, seg(t, T_NTOW_LAND, T_NTOW_LAND + 0.4), 0.45))
    if T_GTOW_HIT + 0.1 <= t < T_GWALK0 - 0.05:
        FX.append(zap(g["x"] + 100, n["x"] - 100, g["y"] - 20, t, 1.0))
    FX.append(symbol(n["x"], n["y"] - 170, "?", seg(t, T_PINCH + 0.05, T_PINCH + 0.6), "#ffffff") if T_PINCH + 0.05 <= t < T_PINCH + 0.6 else "")
    if T_YTOW_POOL <= t < T_YTOW_POOL + 0.7:
        FX.append(droplets(1160, WL - 10, seg(t, T_YTOW_POOL, T_YTOW_POOL + 0.6), 10, 0.7, 4))
    if T_YANK <= t < T_YANK + 0.25:
        FX.append(impact(505, 1000, seg(t, T_YANK, T_YANK + 0.25), "#ffffff"))
    if T_TLAY <= t < T_TLAY + 0.35:
        FX.append(impact(620, CT - 10, seg(t, T_TLAY, T_TLAY + 0.3), "#fff6a8"))
    FX.append(symbol(n["x"], n["y"] - 170, "!", seg(t, T_NIDEA, T_NIDEA + 0.55)) if T_NIDEA <= t < T_NIDEA + 0.55 else "")
    if T_NGRAB - 0.05 <= t < T_NGRAB + 0.5:
        FX.append(droplets(1060, WL - 30, seg(t, T_NGRAB - 0.05, T_NGRAB + 0.45), 9, 0.6, 7))
    if T_NSIT <= t < T_NSIT + 0.3:
        FX.append(impact(650, CT - 20, seg(t, T_NSIT, T_NSIT + 0.3), "#fff6a8"))
    if n.get("glasses") and n["vis"] and t < T_HURL:
        FX.append(glint(n["x"] - 30, n["y"] - 20, seg(t, T_NSIT + 0.2, T_NSIT + 0.6), 0.6))
    if T_GMAD <= t < T_GLIFT:
        FX.append(symbol(g["x"], g["y"] - 200, "!", seg(t, T_GMAD - 0.05, T_GMAD + 0.45)) if t < T_GMAD + 0.45 else "")
    if T_SPIN <= t < T_HURL:
        for k in range(3):
            a = t * 16 + k * 2.1
            FX.append(f'<path d="M{500 + 300*math.cos(a):.0f} {1120 + 200*math.sin(a):.0f} A300 200 0 0 1 {500 + 300*math.cos(a+0.6):.0f} {1120 + 200*math.sin(a+0.6):.0f}" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.7"/>')
    if T_HURL <= t < T_NSPLASH:
        FX.append(speed_lines(n["x"] - 120, n["y"] - 20, -20, 0.8))
    if T_NSPLASH <= t < T_NSPLASH + 0.9:
        p = seg(t, T_NSPLASH, T_NSPLASH + 0.9)
        FX.append(splash_crown(1170, WL, p, 0.9))
        FX.append(droplets(1170, WL - 30, p, 16, 1.0, 9))
    if T_NSPLASH + 0.1 <= t < T_NSPLASH + 0.6:
        FX.append(stars_ring(n["x"], n["y"] - 140, t, 60))
    if T_GLIE <= t < T_GPEEK:
        FX.append(heart(g["x"] - 40, g["y"] - 170, ((t - T_GLIE) / 1.4) % 1, 0.5))
        for k in range(2):
            pp = ((t - T_GLIE) * 0.7 + k * 0.5) % 1
            FX.append(f'<text x="{g["x"] + 90 + 40*pp:.0f}" y="{g["y"] - 120 - 110*pp:.0f}" font-family="DejaVu Sans" font-weight="bold" font-size="{44 + 30*pp:.0f}" fill="#ffffff" stroke="{OL}" stroke-width="5" paint-order="stroke" opacity="{1-pp:.2f}">z</text>')
    FX.append(symbol(n["x"], n["y"] - 170, "!", seg(t, T_NSEE, T_NSEE + 0.5)) if T_NSEE <= t < T_NSEE + 0.5 else "")
    if T_NSEE <= t < T_NSEE + 0.5:
        FX.append(glint(800, F - 20, seg(t, T_NSEE, T_NSEE + 0.5), 0.8))
    if T_NOUT <= t < T_NOUT + 0.4:
        FX.append(droplets(1070, WL - 40, seg(t, T_NOUT, T_NOUT + 0.4), 8, 0.6, 12))
    # pump puffs
    for tk in STROKES:
        if tk <= t < tk + 0.3 and t < T_POP:
            vx, vy = flam_valve(p_inf, BC, b["tilt"])
            FX.append(f'<circle cx="{vx + 20:.0f}" cy="{vy - 20 - 60*seg(t, tk, tk+0.3):.0f}" r="{10 + 20*seg(t, tk, tk+0.3):.0f}" fill="#ffffff" opacity="{0.8*(1-seg(t, tk, tk+0.3)):.2f}"/>')
    if T_GPEEK <= t < T_SLIDE0:
        FX.append(symbol(g["x"] + 20, g["y"] - 200, "!", seg(t, T_GSHOCK, T_GSHOCK + 0.5), "#d62d20") if T_GSHOCK <= t < T_GSHOCK + 0.5 else "")
        if t >= T_GSHOCK:
            FX.append(sweat(g["x"] + 100, g["y"] - 90, ((t - T_GSHOCK) * 2.5) % 1))
            FX.append(sweat(g["x"] - 100, g["y"] - 80, ((t - T_GSHOCK) * 2.5 + 0.5) % 1))
    if T_SLIDE1 <= t < T_GSPLASH:
        FX.append(speed_lines(g["x"] - 100, g["y"] - 100, 50, 0.8))
    if T_GSPLASH <= t < T_GSPLASH + 1.0:
        p = seg(t, T_GSPLASH, T_GSPLASH + 1.0)
        FX.append(splash_crown(1150, WL, p, 1.5))
        FX.append(droplets(1150, WL - 40, p, 24, 1.4, 13))
    if T_POP <= t < T_POP + 0.3:
        FX.append(impact(600, 1180, seg(t, T_POP, T_POP + 0.3), "#ffd0e2"))
    if T_BEDLAND <= t < T_BEDLAND + 0.35:
        FX.append(puff(BC, F - 20, seg(t, T_BEDLAND, T_BEDLAND + 0.35), 0.9))
    if T_GSPLASH + 0.4 <= t < T_ERUPT:
        for k in range(4):
            pp = ((t - T_GSPLASH) * (1.2 + 1.5 * seg(t, T_BUBBLE, T_ERUPT)) + k * 0.25) % 1
            FX.append(f'<circle cx="{1150 + 50*math.sin(k*2 + t*4):.0f}" cy="{WL + 100 - 120*pp:.0f}" r="{8 + 8*pp + 6*seg(t, T_BUBBLE, T_ERUPT):.0f}" fill="#e8faff" stroke="#3a8ac4" stroke-width="3" opacity="{1-pp*0.6:.2f}"/>')
    if T_NLIE + 0.1 <= t < T_FLOP - 0.4:
        FX.append(heart(n["x"] + 20, n["y"] - 150, ((t - T_NLIE) / 1.3) % 1, 0.45))
    if T_ERUPT <= t < T_ERUPT + 0.8:
        p = seg(t, T_ERUPT, T_ERUPT + 0.8)
        FX.append(geyser(1150, WL, g["y"] + 60 if t < T_ERUPT + 0.35 else None, p))
        FX.append(droplets(1150, WL - 60, p, 22, 1.3, 19, (230, 310), (500, 900)))
    if T_ERUPT <= t < T_FLOP:
        FX.append(f'<g opacity="0.8">' + droplets(g["x"], g["y"] + 100, ((t - T_ERUPT) * 2) % 1, 6, 0.6, 23, (60, 120), (100, 300)) + '</g>')
    if T_FLOP <= t < T_FLOP + 0.35:
        FX.append(impact(690, CT - 30, seg(t, T_FLOP, T_FLOP + 0.35), "#ffffff"))
    if T_SHUT <= t < T_SHUT + 0.45:
        FX.append(puff(CC, HY - 30, seg(t, T_SHUT, T_SHUT + 0.45), 1.0))
    if T_SHUT + 0.3 <= t < T_HOPS[0]:
        # muffled scuffle: tiny dust + motion ticks
        for k in range(3):
            a = t * 5 + k * 2.1
            FX.append(f'<path d="M{CC + 220*math.cos(a):.0f} {HY - 80 + 50*math.sin(a):.0f} l{22*math.cos(a):.0f} {12*math.sin(a):.0f}" stroke="{OL}" stroke-width="6" stroke-linecap="round" opacity="0.6"/>')
    for th in T_HOPS:
        if th + 0.34 <= t < th + 0.6:
            FX.append(puff(CC + 170 * (T_HOPS.index(th) + 1), F - 10, seg(t, th + 0.34, th + 0.6), 0.6))
    if T_CSPLASH <= t < T_CSPLASH + 1.0:
        p = seg(t, T_CSPLASH, T_CSPLASH + 1.0)
        FX.append(splash_crown(1230, WL, p, 1.3))
        FX.append(droplets(1230, WL - 40, p, 18, 1.2, 29))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#8f5aa8"/>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "6 AM at the hotel pool", "LAST SUNBED!"))


def splash_crown(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    h = 320 * eout(p) * s * (1 - 0.6 * p)
    w = 170 * s
    return (f'<g opacity="{1-p:.2f}"><path d="M{x-w:.0f} {y} Q {x-w*0.8:.0f} {y-h:.0f} {x-w*0.25:.0f} {y-h*1.15:.0f} Q {x:.0f} {y-h*0.55:.0f} {x+w*0.25:.0f} {y-h*1.15:.0f} '
            f'Q {x+w*0.8:.0f} {y-h:.0f} {x+w:.0f} {y}Z" fill="#bfefff" stroke="#3a8ac4" stroke-width="5" opacity="0.92"/></g>')


def geyser(x, y, top, p):
    if top is None:
        top = y - 500 * (1 - p)
    if top >= y:
        return ""
    w = 70 * (1 - 0.5 * p)
    return (f'<g opacity="{1 - p*0.8:.2f}"><path d="M{x-w:.0f} {y} Q {x-w*0.6:.0f} {(y+top)/2:.0f} {x-w*1.2:.0f} {top:.0f} Q {x:.0f} {top-40:.0f} {x+w*1.2:.0f} {top:.0f} Q {x+w*0.6:.0f} {(y+top)/2:.0f} {x+w:.0f} {y}Z" '
            f'fill="#cff2ff" stroke="#3a8ac4" stroke-width="5"/>'
            f'<path d="M{x-10:.0f} {y-20} V{top+30:.0f}" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.7"/></g>')


# ================================================================ sound
def build_sfx():
    sfx(0.0, "whoosh", 0.8, 1.0)
    for k in range(5):
        sfx(0.02 + k * 0.13, "footstep", 0.5, 0.8)
    sfx(0.05, "wind", 0.3, 1.4)
    sfx(T_NLAND, "thud", 0.7, 1.3); sfx(T_NLAND + 0.02, "squish", 0.4, 1.4)
    sfx(T_THROW, "whoosh", 0.7, 1.3); sfx(T_THROW + 0.03, "whoosh", 0.6, 0.9)
    sfx(T_GTOW_HIT, "flutter", 0.7, 1.0); sfx(T_GTOW_HIT + 0.02, "umbrella", 0.5, 1.2)
    sfx(T_NTOW_LAND, "plop", 0.7, 1.2); sfx(T_NTOW_LAND + 0.05, "pillow", 0.5, 1.3)
    sfx(T_NTOW_LAND + 0.15, "cheer", 0.4, 1.6)
    for k in range(3):
        sfx(T_NTOW_LAND + 0.05 + k * 0.35, "hop", 0.45, 1.5)
    sfx(T_GTOW_HIT + 0.15, "zap", 0.4, 1.1); sfx(T_GTOW_HIT + 0.2, "growl", 0.6, 0.9)
    for k in range(4):
        sfx(T_GWALK0 + k * 0.13, "footstep", 0.45, 0.75)
    sfx(T_PINCH, "tap", 0.5, 1.3); sfx(T_PINCH + 0.3, "slide_up", 0.4, 1.3)
    sfx(T_PINCH + 0.1, "gasp", 0.5, 1.5)
    sfx(T_FLICK, "flick", 0.8, 1.0); sfx(T_FLICK + 0.03, "whoosh", 0.5, 1.4)
    sfx(T_YTOW_POOL, "splash_small", 0.8, 1.1)
    sfx(T_FLICK + 0.3, "laugh", 0.5, 0.85)
    sfx(T_YANK, "stretch", 0.4, 1.3); sfx(T_YANK + 0.02, "rustle", 0.6, 1.0); sfx(T_YANK + 0.05, "umbrella", 0.5, 0.9)
    sfx(T_TLAY - 0.08, "towel_whip", 1.0, 1.0)
    sfx(T_TLAY + 0.25, "cool", 0.4, 0.9)
    sfx(T_NIDEA, "alert", 0.5, 1.4); sfx(T_NIDEA + 0.05, "shine", 0.4, 1.2)
    sfx(T_NIDEA + 0.2, "hop", 0.5, 1.5)
    sfx(T_NGRAB - 0.05, "splash_small", 0.6, 1.4); sfx(T_NGRAB, "quack", 0.6, 1.1)
    for k in range(4):
        sfx(T_NGRAB + 0.05 + k * 0.11, "footstep", 0.35, 1.6)
    sfx(T_NRUN1, "hop", 0.7, 1.3); sfx(T_NRUN1 + 0.05, "whoosh", 0.4, 1.4)
    sfx(T_NSIT, "rubber_bump", 0.8, 1.2); sfx(T_NSIT + 0.02, "quack", 0.5, 1.3)
    sfx(T_NSIT + 0.25, "cool", 0.6, 1.1)
    sfx(T_GMAD, "alert", 0.5, 0.9); sfx(T_GMAD + 0.1, "growl", 0.7, 0.85)
    sfx(T_GLIFT, "strain", 0.8, 0.9); sfx(T_GLIFT + 0.1, "gasp", 0.5, 1.6)
    sfx(T_SPIN, "whoosh", 0.7, 0.8); sfx(T_SPIN + 0.12, "whoosh", 0.7, 1.0); sfx(T_SPIN + 0.24, "whoosh", 0.7, 1.2)
    sfx(T_SPIN + 0.05, "yelp", 0.6, 1.7)
    sfx(T_HURL, "launch", 0.8, 1.1); sfx(T_HURL + 0.05, "fall_whistle", 0.4, 1.5)
    sfx(T_NSPLASH, "splash", 1.0, 1.1); sfx(T_NSPLASH + 0.05, "quack", 0.5, 0.9)
    sfx(T_NSPLASH + 0.2, "tweet", 0.4, 1.3)
    sfx(T_GHOP, "hop", 0.6, 0.85); sfx(T_GLIE - 0.05, "sofa_spring", 0.8, 0.9); sfx(T_GLIE, "pillow", 0.7, 0.8)
    sfx(T_GLIE + 0.25, "ahh", 0.8, 0.9)
    sfx(T_GLIE + 0.9, "snore", 0.45, 0.9); sfx(T_GLIE + 2.3, "snore", 0.45, 0.9)
    sfx(T_NSEE, "alert", 0.5, 1.4); sfx(T_NSEE + 0.05, "shine", 0.5, 1.1)
    sfx(T_NOUT, "splash_small", 0.6, 1.3); sfx(T_NDECK, "thud", 0.5, 1.4)
    for k in range(6):
        sfx(T_NDECK + 0.05 + k * 0.12, "tiptoe", 0.4, 1.3 + 0.05 * (k % 2))
    sfx(T_NDECK + 0.1, "drag", 0.5, 1.4)
    sfx(T_DRAG1 + 0.1, "hop", 0.5, 1.4); sfx(T_NPUMP - 0.05, "click", 0.4, 1.2)
    for k, tk in enumerate(STROKES):
        sfx(tk - 0.01, "pump", 0.8, 1.0 + 0.04 * k)
        sfx(tk + 0.02, "inflate", 0.5, 0.8 + 0.07 * k)
    sfx(STROKES[4], "creak", 0.4, 0.8); sfx(STROKES[7], "creak", 0.5, 0.7)
    sfx(T_GPEEK, "blip", 0.5, 0.9)
    sfx(T_HEAD, "squeak", 0.7, 0.8); sfx(T_HEAD + 0.05, "rub_squeak", 0.5, 1.0)
    sfx(T_GSHOCK, "gulp", 0.8, 0.9); sfx(T_GSHOCK + 0.05, "alert", 0.5, 0.8)
    sfx(T_TILT0, "wobble", 0.8, 0.8); sfx(T_TILT0 + 0.05, "rub_squeak", 0.7, 0.7)
    sfx(T_SLIDE0, "squeak_slide", 0.9, 0.9); sfx(T_SLIDE1, "yelp", 0.7, 0.8); sfx(T_SLIDE1 + 0.05, "fall_whistle", 0.6, 0.9)
    sfx(T_SLIDE0 + 0.1, "laugh", 0.6, 1.6)
    sfx(T_POP, "balloon_pop", 1.1, 1.0); sfx(T_POP + 0.03, "deflate", 0.6, 1.3)
    sfx(T_GSPLASH, "splash", 1.3, 0.75); sfx(T_GSPLASH + 0.05, "splash_small", 0.8, 0.9)
    sfx(T_BEDLAND, "clack", 0.9, 0.9); sfx(T_BEDLAND + 0.03, "clatter", 0.6, 1.1)
    sfx(T_NRUN - 0.05, "cheer", 0.4, 1.7)
    for k in range(4):
        sfx(T_NRUN + k * 0.12, "footstep", 0.35, 1.6)
    sfx(T_NHOP, "hop", 0.6, 1.4); sfx(T_NLIE, "pillow", 0.7, 1.2); sfx(T_NLIE + 0.25, "ahh", 0.6, 1.5)
    sfx(T_BUBBLE, "bubbles", 0.7, 0.9); sfx(T_BUBBLE + 0.35, "bubbles", 0.7, 0.8)
    sfx(T_ERUPT, "splash", 1.2, 0.85); sfx(T_ERUPT + 0.02, "rise", 0.6, 1.0); sfx(T_ERUPT + 0.1, "growl", 0.6, 0.8)
    sfx(T_FLOP - 0.35, "gasp", 0.6, 1.5); sfx(T_FLOP - 0.3, "fall_whistle", 0.6, 1.1)
    sfx(T_FLOP, "pancake", 1.0, 0.8)
    sfx(T_SNAP, "clam_snap", 1.2, 1.0)
    sfx(T_SHUT + 0.3, "scuffle", 0.6, 0.9); sfx(T_SHUT + 0.35, "mff", 0.5, 0.8); sfx(T_SHUT + 0.6, "mff", 0.5, 1.5)
    sfx(T_EYES, "blip", 0.4, 0.8); sfx(T_EYES + 0.9, "blip", 0.3, 1.2)
    sfx(T_TAG, "shine", 0.6, 1.0); sfx(T_TAG + 0.05, "tink", 0.4, 1.3)
    sfx(T_TAG + 0.3, "error_beep", 0.35, 0.9)
    for th in T_HOPS:
        sfx(th, "mff", 0.4, 1.0 + 0.2 * T_HOPS.index(th)); sfx(th + 0.02, "boing", 0.5, 1.0)
        sfx(th + 0.34, "clack", 0.6, 1.0)
    sfx(T_FALL + 0.05, "fall_whistle", 0.5, 1.2)
    sfx(T_CSPLASH, "splash", 1.1, 1.0); sfx(T_CSPLASH + 0.4, "bubbles", 0.5, 1.2); sfx(T_CSPLASH + 0.6, "quack", 0.5, 1.0)
