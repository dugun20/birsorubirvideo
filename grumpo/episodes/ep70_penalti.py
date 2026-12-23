"""Grumpo & Nibbo — Episode 70: Can Nibbo Score on Goalie Grumpo? (park football pitch, penalty kick, 60 fps).

Front view of a small football goal on a sunny park pitch (striped grass, white lines, coloured ad boards with icons,
hills behind). Grumpo is the goalkeeper in green gloves and nearly fills the goal; Nibbo takes penalties from the
spot. Structure A (3 tries + final) with a climbing counter TRY 1/4 -> 4/4 -> GOAL!. Ending: twist (own goal).
  Try 1: Nibbo's power shot boings off Grumpo's belly straight back into Nibbo's face (knocked flat, dizzy);
         the ball rolls back onto the spot by itself while Grumpo laughs and pats his belly.
  Try 2: a sneaky chip over his head - Grumpo doesn't even move: the ball lands on top of his head and he balances
         it like a seal, spinning; nods it up into his gloves and bowls it back. Nibbo stomps.
  Try 3: Nibbo stares and points at the LEFT corner, Grumpo dives left, Nibbo just taps the ball right with one
         finger: it crawls toward the empty corner... and stops 1 cm before the line. Nibbo blows at it (a weak puff),
         Grumpo log-rolls across the goal and blows it back with a huge gust that also blows Nibbo backwards.
  Final: huge run-up, rocket shot. Grumpo CATCHES it cleanly (smoking ball). He celebrates: ball overhead, hop,
         spin, and a big backward victory leap... into his own net. Whistle: GOAL! Grumpo realises with the ball in his
         hands behind the line, tangles himself in the net; Nibbo belly-slides across the grass and jumps for joy.
Hook: "Can Nibbo score on" / "GOALIE GRUMPO?". Counter: TRY 1/4 .. 4/4 -> GOAL!.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud, hills, sun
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




# ================================================================ layout
HZ = 1330.0            # far edge of the pitch (grass meets ad boards)
GL = 1480.0            # goal line (Grumpo's ground)
PL, PR = 200.0, 880.0  # posts
CB = 1040.0            # crossbar
BKL, BKR, BKT, BKB = 270.0, 810.0, 1100.0, 1410.0   # back frame of the net
SPOT = (540.0, 1750.0)
NG = 1765.0            # Nibbo's ground
NGY = NG - NR
GGY = GL - GR
BR = 44.0              # ball radius at the spot
NET_GY = 1415.0        # Grumpo's ground once he is inside the net
NET_S = GS * 0.9

# ================================================================ timings
# try 1
T1_BACK0, T1_BACK1 = 0.12, 0.72
T1_RUN0, T1_KICK = 0.92, 1.32
T1_HIT = 1.62
T1_BONK = 1.92
T1_BSPOT = 2.70
T1_UP0, T1_UP1 = 3.05, 3.40
# try 2
T2 = 3.50
T2_IDEA = 3.68
T2_TIP0, T2_TIP1 = 4.15, 4.50
T2_CHIP = 4.55
T2_HEAD = 5.35
T2_NOD = 6.60
T2_CATCH = 6.92
T2_BOWL = 7.05
T2_BSPOT = 7.65
# try 3
T3 = 7.70
T3_POINT0, T3_POINT1 = 8.00, 8.65
T3_RUN0, T3_TAP = 8.65, 9.05
T3_DIVE0, T3_DIVE1 = 9.00, 9.40
T3_STOP = 11.55
T3_INHALE, T3_NBLOW, T3_NBLOW1 = 11.62, 11.95, 12.30
T3_ROLL0, T3_ROLL1 = 12.10, 12.62
T3_UP1 = 12.82
T3_GBLOW, T3_GBLOW1 = 12.95, 13.40
T3_BACK1 = 13.65
T3_GUST = 13.15
# final
T4 = 13.80
T4_HOPS = [13.85, 14.15, 14.45]
T4_BECK0, T4_BECK1 = 14.30, 15.15
T4_RUN0, T4_KICK = 15.20, 15.72
T4_CATCH = 15.95
T4_RAISE0, T4_RAISE1 = 16.60, 16.95
T4_H1 = 17.30
T4_H2 = 17.78
T4_H3, T4_LAND = 18.28, 18.84
T_WHISTLE = 19.00
T_Q, T_REAL = 19.20, 19.55
T_SLIDE0, T_SLIDE1 = 19.30, 20.25
T_POPOUT, T_BREST = 20.40, 21.05
T_SULK = 21.40
NJOY = [20.45, 20.95, 21.45, 21.95]
DUR = 22.90


# ================================================================ small helpers
def hopy(t, t0, d, h):
    """vertical lift of a hop starting at t0 (0 outside)."""
    k = (t - t0) / d
    if 0 <= k <= 1:
        return h * 4 * k * (1 - k)
    return 0.0


def bdepth(gy):
    return cl(1 - 0.2 * (SPOT[1] - gy) / (SPOT[1] - GL), 0.72, 1.0)


def glove(x, y, r=24, rot=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<rect x="{-r*0.55:.1f}" y="{r*0.55:.1f}" width="{r*1.1:.1f}" height="{r*0.55:.1f}" rx="5" fill="#2a2a38" stroke="{OL}" stroke-width="4"/>'
            f'<circle r="{r}" fill="#7be08a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{-r*0.6:.1f} {-r*0.1:.1f} q{r*0.6:.1f} {-r*0.5:.1f} {r*1.2:.1f} 0" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{r*0.75:.1f}" cy="{r*0.15:.1f}" r="{r*0.38:.1f}" fill="#7be08a" stroke="{OL}" stroke-width="4"/>'
            f'<ellipse cx="{-r*0.35:.1f}" cy="{-r*0.45:.1f}" rx="{r*0.25:.1f}" ry="{r*0.12:.1f}" fill="#fff" opacity="0.6"/></g>')


def ball_svg(ctx, x, y, r, rot):
    cid = ctx.uid("bl")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="{r - 1:.1f}"/></clipPath>')
    pts = []
    for k in range(5):
        a = math.radians(k * 72 - 90)
        pts.append(f"{0.36*r*math.cos(a):.1f},{0.36*r*math.sin(a):.1f}")
    patches = [f'<polygon points="{" ".join(pts)}" fill="#22202c"/>']
    for k in range(5):
        a = math.radians(k * 72 - 90)
        cx, cy = 0.98 * r * math.cos(a), 0.98 * r * math.sin(a)
        p2 = []
        for j in range(5):
            b = math.radians(j * 72 + k * 72 + 90)
            p2.append(f"{cx + 0.3*r*math.cos(b):.1f},{cy + 0.3*r*math.sin(b):.1f}")
        patches.append(f'<polygon points="{" ".join(p2)}" fill="#22202c"/>')
        ex, ey = 0.36 * r * math.cos(a), 0.36 * r * math.sin(a)
        patches.append(f'<line x1="{ex:.1f}" y1="{ey:.1f}" x2="{cx*0.72:.1f}" y2="{cy*0.72:.1f}" stroke="#22202c" stroke-width="{r*0.07:.1f}"/>')
    return (f'<g transform="translate({x:.1f} {y:.1f})">'
            f'<circle r="{r:.1f}" fill="#d9dde6"/>'
            f'<g clip-path="url(#{cid})"><circle cx="{-r*0.12:.1f}" cy="{-r*0.14:.1f}" r="{r:.1f}" fill="#ffffff"/>'
            f'<g transform="rotate({rot:.1f})">{"".join(patches)}</g></g>'
            f'<circle r="{r:.1f}" fill="none" stroke="{OL}" stroke-width="{max(3.5, r*0.13):.1f}"/>'
            f'<ellipse cx="{-r*0.38:.1f}" cy="{-r*0.45:.1f}" rx="{r*0.22:.1f}" ry="{r*0.11:.1f}" fill="#fff" opacity="0.8" transform="rotate(-35 {-r*0.38:.1f} {-r*0.45:.1f})"/></g>')


def g_face3(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """extra Grumpo faces: puff (cheeks full of air), blow (blowing hard)."""
    if kind not in ("puff", "blow"):
        return g_face(x, y, s, rot, sx, sy, kind, t, look)
    ink, base = INK, "#9466e0"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">',
         f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>',
         f'<path d="M-58 8 l26 10 l-26 10 M58 8 l-26 10 l26 10" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<path d="M-74 -34 Q -44 -26 -18 -14 M74 -34 Q 44 -26 18 -14" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>']
    if kind == "puff":
        o.append(f'<circle cx="-62" cy="66" r="30" fill="#b48af0" stroke="{ink}" stroke-width="6"/><circle cx="62" cy="66" r="30" fill="#b48af0" stroke="{ink}" stroke-width="6"/>'
                 f'<path d="M-12 78 h24" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="-60" cy="64" r="24" fill="#b48af0" stroke="{ink}" stroke-width="6"/><circle cx="60" cy="64" r="24" fill="#b48af0" stroke="{ink}" stroke-width="6"/>'
                 f'<ellipse cx="0" cy="78" rx="17" ry="20" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    o.append('</g>')
    return "".join(o)


def draw_grumpo(ctx, g, t):
    x, y, rot, s = g["x"], g["y"], g["rot"], g["s"]
    ex = g["ex"] if g["face"] is None else "none"
    o = [grumpo(ctx, x, y, s, ex, 0.0, "up", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)]
    if g["face"]:
        o.append(g_face3(x, y, s, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    return "".join(o)


def g_arms(g):
    o = []
    gx, gy_, s = g["x"], g["y"], g["s"]
    R = 130 * s
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        if hp[1] < gy_ - 60 * s / GS:
            o.append(arm(gx + side * R * 0.72, gy_ - 46 * s / GS, hp[0], hp[1], INK, 12, -10))
        else:
            o.append(arm(gx + side * R * 0.86, gy_ + 30 * s / GS, hp[0], hp[1], INK, 12, 14))
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is not None:
            o.append(glove(hp[0], hp[1], 24 * s / GS, -20 * side))
    return "".join(o)


# ================================================================ world
EXTRA_DEFS = (
    '<linearGradient id="board" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.25"/><stop offset="1" stop-color="#000000" stop-opacity="0.12"/></linearGradient>'
    '<linearGradient id="postg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/><stop offset="0.7" stop-color="#f1f4f8"/><stop offset="1" stop-color="#c9d1dc"/></linearGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#10203a" stop-opacity="0"/><stop offset="1" stop-color="#10203a" stop-opacity="0.26"/></radialGradient>'
)

BOARD_COLS = ["#2a7de8", "#e8463a", "#ffc21a", "#2fb36a", "#8a5ae0"]


def board_icon(k, x, y):
    k %= 4
    if k == 0:   # star
        pts = []
        for j in range(10):
            a = math.radians(j * 36 - 90)
            rr = 24 if j % 2 == 0 else 10
            pts.append(f"{x + rr*math.cos(a):.1f},{y + rr*math.sin(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="#ffffff" stroke="{OL}" stroke-width="3"/>'
    if k == 1:   # ball
        return f'<circle cx="{x}" cy="{y}" r="20" fill="#ffffff" stroke="{OL}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="7" fill="{OL}"/>'
    if k == 2:   # chevrons
        return f'<path d="M{x-30} {y-14} l14 14 l-14 14 M{x-6} {y-14} l14 14 l-14 14 M{x+18} {y-14} l14 14 l-14 14" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<path d="M{x-24} {y} q12 -26 24 0 t24 0" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>'


GRASS_BANDS = [HZ, 1352, 1380, 1414, 1456, 1506, 1566, 1636, 1716, 1806, 1910, 2030, 2200]


def world_back(t):
    o = [f'<rect x="-800" y="-600" width="2700" height="{HZ+600}" fill="url(#sky2)"/>']
    o.append(sun(930, 760))
    for (x, y, s, v) in ((120, 860, 0.9, 6), (760, 960, 0.7, 9), (1180, 880, 1.0, 5), (-300, 980, 0.8, 7)):
        o.append(cloud(x + t * v, y, s))
    o.append(hills(-500, 1600, HZ - 70))
    # ad boards
    o.append(f'<rect x="-800" y="{HZ-92}" width="2700" height="96" fill="#2b2f45" stroke="{OL}" stroke-width="6"/>')
    for k, x in enumerate(range(-520, 1640, 240)):
        c = BOARD_COLS[k % len(BOARD_COLS)]
        o.append(f'<rect x="{x}" y="{HZ-84}" width="228" height="74" rx="8" fill="{c}" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{x}" y="{HZ-84}" width="228" height="74" rx="8" fill="url(#board)"/>')
        o.append(board_icon(k, x + 114, HZ - 47))
    # grass
    o.append(f'<rect x="-800" y="{HZ}" width="2700" height="1200" fill="#6cc25a"/>')
    for i in range(len(GRASS_BANDS) - 1):
        if i % 2 == 0:
            o.append(f'<rect x="-800" y="{GRASS_BANDS[i]}" width="2700" height="{GRASS_BANDS[i+1]-GRASS_BANDS[i]}" fill="#79cc66"/>')
    o.append(f'<path d="M-800 {HZ} H1900" stroke="{OL}" stroke-width="5"/>')
    # lines
    lw = "#f6fbff"
    o.append(f'<path d="M-800 {GL} H1900" stroke="{lw}" stroke-width="9"/>')
    o.append(f'<path d="M{PL-90} {GL} L{PL-150} 1605 L{PR+150} 1605 L{PR+90} {GL}" fill="none" stroke="{lw}" stroke-width="10" stroke-linejoin="round"/>')
    o.append(f'<path d="M{PL-380} {GL} L{PL-560} 2000 M{PR+380} {GL} L{PR+560} 2000" fill="none" stroke="{lw}" stroke-width="11"/>')
    o.append(f'<ellipse cx="{SPOT[0]}" cy="{SPOT[1]+2}" rx="26" ry="9" fill="{lw}"/>')
    # grass tufts along the front
    rnd = random.Random(4)
    for k in range(26):
        x = -300 + k * 70 + rnd.uniform(-20, 20)
        y = 1560 + rnd.uniform(0, 360)
        if abs(x - SPOT[0]) < 60 and abs(y - SPOT[1]) < 40:
            continue
        o.append(f'<path d="M{x:.0f} {y:.0f} l5 -16 l4 13 l5 -19 l4 18" fill="none" stroke="#4fa244" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(o)


def net_back(t, bulge=0.0, shake=0.0, cx=540.0, cy=1300.0):
    """back + side + top panels of the net (behind Grumpo)."""
    def P(x, y):
        if bulge <= 0 and shake <= 0:
            return x, y
        dx, dy = x - cx, y - cy
        gk = math.exp(-(dx * dx + dy * dy) / (2 * 190 ** 2))
        k = 1 + 0.22 * bulge * gk
        x2, y2 = cx + dx * k, cy + dy * k
        y2 += shake * gk * 10 * math.sin(t * 40 + x * 0.03)
        return x2, y2

    st = 'stroke="#ffffff" stroke-width="3" opacity="0.8" fill="none"'
    sh = 'stroke="#1c3a2a" stroke-width="6" opacity="0.13" fill="none"'
    lines = []
    # back panel grid
    n = 18
    for i in range(n + 1):
        x = lerp(BKL, BKR, i / n)
        pts = [P(x, lerp(BKT, BKB, j / 10)) for j in range(11)]
        lines.append("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts))
    m = 10
    for j in range(m + 1):
        y = lerp(BKT, BKB, j / m)
        pts = [P(lerp(BKL, BKR, i / 18), y) for i in range(19)]
        lines.append("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts))
    # side panels (front post -> back post)
    for (fx, bx) in ((PL, BKL), (PR, BKR)):
        for j in range(m + 1):
            q = j / m
            y0, y1 = lerp(CB, GL, q), lerp(BKT, BKB, q)
            lines.append(f"M{fx:.1f} {y0:.1f} L{bx:.1f} {y1:.1f}")
        for i in range(1, 3):
            q = i / 3
            xx = lerp(fx, bx, q)
            lines.append(f"M{xx:.1f} {lerp(CB, BKT, q):.1f} L{xx:.1f} {lerp(GL, BKB, q):.1f}")
    # top panel
    for i in range(n + 1):
        q = i / n
        lines.append(f"M{lerp(PL, PR, q):.1f} {CB:.1f} L{lerp(BKL, BKR, q):.1f} {BKT:.1f}")
    lines.append(f"M{lerp(PL, BKL, 0.5):.1f} {lerp(CB, BKT, 0.5):.1f} L{lerp(PR, BKR, 0.5):.1f} {lerp(CB, BKT, 0.5):.1f}")
    d = " ".join(lines)
    o = [f'<path d="{d}" {sh}/>', f'<path d="{d}" {st}/>']
    # back frame tubes
    o.append(f'<path d="M{BKL} {BKB} V{BKT} H{BKR} V{BKB}" fill="none" stroke="{OL}" stroke-width="10" opacity="0.55"/>'
             f'<path d="M{BKL} {BKB} V{BKT} H{BKR} V{BKB}" fill="none" stroke="#c9d1dc" stroke-width="5"/>')
    o.append(f'<path d="M{PL} {CB} L{BKL} {BKT} M{PR} {CB} L{BKR} {BKT}" stroke="#c9d1dc" stroke-width="5"/>')
    return "".join(o)


def net_wrap(x, y, s, op, t):
    """net draped over Grumpo (in front of him)."""
    if op <= 0:
        return ""
    R = 130 * s
    o = [f'<g opacity="{op:.2f}">']
    d = []
    for k in range(-4, 5, 2):
        yy = y + k * R * 0.24
        w = R * 1.25 * math.sqrt(max(0.05, 1 - (k / 4.8) ** 2))
        d.append(f"M{x-w:.1f} {yy:.1f} Q {x:.1f} {yy + R*0.22:.1f} {x+w:.1f} {yy:.1f}")
    for k in range(-4, 5, 2):
        xx = x + k * R * 0.26
        hh = R * 1.2 * math.sqrt(max(0.05, 1 - (k / 4.8) ** 2))
        d.append(f"M{xx:.1f} {y-hh:.1f} Q {x + (xx-x)*1.3:.1f} {y:.1f} {xx:.1f} {y+hh:.1f}")
    # loose strands to the posts
    d.append(f"M{x-R*1.1:.1f} {y-R*0.6:.1f} Q {lerp(x, PL, 0.5):.1f} {y-R*0.2:.1f} {PL:.1f} {y-R*0.9:.1f}")
    d.append(f"M{x+R*1.1:.1f} {y-R*0.5:.1f} Q {lerp(x, PR, 0.5):.1f} {y:.1f} {PR:.1f} {y-R*0.7:.1f}")
    dd = " ".join(d)
    o.append(f'<path d="{dd}" fill="none" stroke="#1c3a2a" stroke-width="7" opacity="0.18"/>')
    o.append(f'<path d="{dd}" fill="none" stroke="#ffffff" stroke-width="2.5"/>')
    o.append('</g>')
    return "".join(o)


def goal_front(t, wob_=0.0):
    w = 30
    o = []
    # post base shadows
    o.append(shadow(PL, GL + 2, 40, 1.0) + shadow(PR, GL + 2, 40, 1.0))
    y0 = CB - w / 2
    o.append(f'<g transform="translate(0 {wob_:.2f})">')
    o.append(f'<rect x="{PL-w/2}" y="{y0}" width="{w}" height="{GL-y0}" fill="url(#postg)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{PR-w/2}" y="{y0}" width="{w}" height="{GL-y0}" fill="url(#postg)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{PL-w/2}" y="{y0}" width="{PR-PL+w}" height="{w}" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M{PL-w/2+3} {CB+w/2-4} H{PR+w/2-3}" stroke="#c9d1dc" stroke-width="6"/>')
    o.append(f'<path d="M{PL-6} {CB+20} V{GL-6} M{PR-6} {CB+20} V{GL-6}" stroke="#ffffff" stroke-width="5" opacity="0.9"/>')
    o.append('</g>')
    return "".join(o)


# ================================================================ Grumpo
def g_ready(st, t, amp=16):
    """goalie stance: sway side to side, arms wide."""
    x = 540 + amp * math.sin(t * 5.2)
    st["x"] = x
    st["y"] = GGY - 6 * abs(math.sin(t * 5.2))
    st["hl"] = (x - 225, st["y"] - 30 + 8 * math.sin(t * 10))
    st["hr"] = (x + 225, st["y"] - 30 - 8 * math.sin(t * 10))
    return st


def g_state(t):
    st = {"x": 540.0, "y": GGY, "s": GS, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "smug", "face": None,
          "look": (-0.5, 0.8), "hl": None, "hr": None, "layer": "front", "held": False}
    if t < T1_HIT:
        g_ready(st, t)
        st["look"] = (-0.6, 0.8) if t < T1_KICK else (-0.1, 0.9)
        if T1_KICK <= t:
            st["x"] = lerp(st["x"], 540, seg(t, T1_KICK, T1_KICK + 0.15))
        return st
    if t < T1_BONK + 0.05:
        st["x"] = 540
        sx, sy = squash(t, T1_HIT, 0.32, 0.26)
        st.update(sx=sx, sy=sy, ex="smug", look=(-0.6, 0.6))
        st["hl"], st["hr"] = (540 - 225, GGY - 30), (540 + 225, GGY - 30)
        return st
    if t < T2_IDEA:
        # laughs and pats his belly
        bob = 8 * abs(math.sin((t - T1_BONK) * 14)) * (1 - seg(t, 3.2, T2_IDEA))
        st.update(y=GGY - bob, face="laugh" if t < 3.25 else None, ex="smug", look=(-0.6, 0.6))
        pat = abs(math.sin((t - T1_BONK) * 12))
        st["hl"] = (540 - 95, GGY + 62)
        st["hr"] = (540 + 92, GGY + 55 - 18 * pat)
        if t >= 3.25:
            p = seg(t, 3.25, T2_IDEA)
            st["hl"] = (lerp(445, 315, p), lerp(GGY + 62, GGY - 30, p))
            st["hr"] = (lerp(632, 765, p), lerp(GGY + 55, GGY - 30, p))
        return st
    if t < T2_CHIP:
        g_ready(st, t, 10)
        st["look"] = (-0.6, 0.8)
        return st
    if t < T2_HEAD:
        # doesn't move: hands to hips, watches the ball fly up
        p = seg(t, T2_CHIP, T2_CHIP + 0.25)
        st["x"] = 540
        st["hl"] = (lerp(540 - 225, 540 - 128, p), lerp(GGY - 30, GGY + 52, p))
        st["hr"] = (lerp(540 + 225, 540 + 128, p), lerp(GGY - 30, GGY + 52, p))
        st["look"] = (0, lerp(0.5, -1, seg(t, T2_CHIP, T2_CHIP + 0.4)))
        st["ex"] = "suspicious" if t < 5.0 else "smug"
        return st
    if t < T2_NOD:
        st["x"] = 540
        k = t - T2_HEAD
        st["rot"] = 4 * math.sin(k * 4.5) * seg(t, T2_HEAD + 0.4, T2_HEAD + 0.8)
        sx, sy = squash(t, T2_HEAD, 0.22, 0.12)
        sx2, sy2 = squash(t, T2_HEAD + 0.27, 0.18, 0.06)
        st.update(sx=sx * sx2, sy=sy * sy2, ex="smug", look=(0, -1))
        st["hl"], st["hr"] = (540 - 128, GGY + 52), (540 + 128, GGY + 52)
        return st
    if t < T2_BSPOT:
        st["x"] = 540
        if t < T2_CATCH:
            p = seg(t, T2_NOD, T2_CATCH)
            st["sy"] = 1 - 0.08 * math.sin(math.pi * seg(t, T2_NOD, T2_NOD + 0.15))
            st["look"] = (0, -1)
            st["hl"] = (lerp(540 - 128, 540 - 46, p), lerp(GGY + 52, GGY - 40, p))
            st["hr"] = (lerp(540 + 128, 540 + 46, p), lerp(GGY + 52, GGY - 40, p))
        elif t < T2_BOWL + 0.2:
            p = seg(t, T2_CATCH, T2_BOWL + 0.2)
            st["held"] = t < T2_BOWL
            st["look"] = (-0.3, 0.8)
            st["hl"] = (lerp(540 - 46, 540 - 140, p), lerp(GGY - 40, GGY + 40, p))
            st["hr"] = (lerp(540 + 46, 540 + 40, p), lerp(GGY - 40, GGY + 118, p))
        else:
            p = seg(t, T2_BOWL + 0.2, T2_BSPOT)
            st["look"] = (-0.5, 0.8)
            st["hl"] = (lerp(400, 540 - 225, p), lerp(GGY + 40, GGY - 30, p))
            st["hr"] = (lerp(580, 540 + 225, p), lerp(GGY + 118, GGY - 30, p))
        return st
    if t < T3_POINT0:
        g_ready(st, t, 14)
        return st
    if t < T3_DIVE0:
        # follows Nibbo's look to the left corner, leans left
        p = eio(seg(t, T3_POINT0 + 0.15, T3_POINT1))
        x = lerp(540, 505, p)
        st.update(x=x, rot=-7 * p, ex="suspicious", look=(lerp(-0.5, -1, p), lerp(0.8, -0.2, p)))
        st["hl"] = (x - 225, GGY - 40)
        st["hr"] = (x + 200, GGY - 10)
        return st
    if t < T3_ROLL0:
        if t < T3_DIVE1:
            p = seg(t, T3_DIVE0, T3_DIVE1)
            x = lerp(505, 350, eout(p))
            y = GGY - 110 * 4 * p * (1 - p)
            st.update(x=x, y=y, rot=lerp(-7, -90, eio(p)), ex="angry", look=(-1, 0))
            st["hl"] = (x - 235, y - 40)
            st["hr"] = (x - 170, y - 140)
            return st
        sx, sy = squash(t, T3_DIVE1, 0.3, 0.2)
        st.update(x=350, y=GGY, rot=-90, sx=sy, sy=sx, ex="shock", look=(0.2, 1))
        st["hl"] = (350 - 120, GL - 18)
        st["hr"] = (350 + 30, GGY - 150)
        if t > 9.8:
            st["look"] = (0, 1)
        return st
    if t < T3_UP1:
        if t < T3_ROLL1:
            p = eio(seg(t, T3_ROLL0, T3_ROLL1))
            st.update(x=lerp(350, 740, p), rot=lerp(-90, 270, p), ex="angry", look=(0, 0))
            return st
        p = seg(t, T3_ROLL1, T3_UP1)
        st.update(x=740, y=GGY - hopy(t, T3_ROLL1, T3_UP1 - T3_ROLL1, 50), rot=lerp(270, 360, eout(p)), ex="smug", look=(-0.7, 0.8))
        st["hl"], st["hr"] = (740 - 150, GGY + 20), (740 + 150, GGY + 20)
        return st
    if t < T4:
        x = 740
        if t < T3_GBLOW1:
            p = seg(t, T3_UP1, T3_GBLOW)
            st.update(x=x, rot=-12 * eio(p), look=(-0.8, 0.8))
            st["face"] = "puff" if t < T3_GBLOW else "blow"
            if t >= T3_GBLOW:
                st["rot"] = -12 - 4 * math.sin((t - T3_GBLOW) * 40)
                st["sx"] = 1.04
            st["hl"], st["hr"] = (x - 140, GGY + 40), (x + 140, GGY + 40)
            return st
        p = eio(seg(t, T3_BACK1 - 0.1, T4 + 0.4))
        x = lerp(740, 540, p)
        st.update(x=x, y=GGY - 10 * abs(math.sin(t * 12)) * (0 < p < 1), rot=-12 * (1 - seg(t, T3_GBLOW1, T3_GBLOW1 + 0.2)),
                  ex="smug", look=(-0.7, 0.8))
        # dusts off his gloves
        c = math.sin(t * 30) * 12 if t < T3_BACK1 else 0
        st["hl"], st["hr"] = (x - 40 + c, GGY + 30), (x + 40 - c, GGY + 30)
        return st
    if t < T4_RUN0:
        p = eio(seg(t, T4, T4 + 0.4))
        x = lerp(740, 540, p) if t < T4 + 0.4 else 540
        st.update(x=x, ex="smug", look=(-0.8, 0.8))
        st["hl"] = (x - 200, GGY - 20)
        if T4_BECK0 <= t < T4_BECK1:
            w = math.sin((t - T4_BECK0) * 13)
            st["hr"] = (x + 150 + 10 * w, GGY - 80 - 40 * w)
        else:
            st["hr"] = (x + 200, GGY - 20)
        return st
    if t < T4_CATCH:
        g_ready(st, t, 8)
        st["sy"] = 0.96
        st["ex"] = "grumpy"
        st["look"] = (-0.6, 0.8)
        if t > T4_KICK:
            st["x"] = 540
            p = seg(t, T4_KICK, T4_CATCH)
            st["hl"] = (lerp(315, 492, p), lerp(GGY - 30, GGY + 6, p))
            st["hr"] = (lerp(765, 588, p), lerp(GGY - 30, GGY + 6, p))
        return st
    if t < T4_H3:
        st["held"] = True
        if t < T4_RAISE0:
            sx, sy = squash(t, T4_CATCH, 0.3, 0.18)
            j = 10 * math.sin((t - T4_CATCH) * 70) * (1 - seg(t, T4_CATCH, T4_CATCH + 0.4))
            st.update(x=540 + j, sx=sx, sy=sy, ex="shock" if t < T4_CATCH + 0.3 else "smug", look=(0, 0.4))
            st["hl"], st["hr"] = (540 + j - 48, GGY + 6), (540 + j + 48, GGY + 6)
            return st
        p = eback(seg(t, T4_RAISE0, T4_RAISE1))
        y = GGY - hopy(t, T4_H1, 0.42, 70) - hopy(t, T4_H2, 0.45, 100)
        st.update(y=y, face="laugh", look=(0, -1))
        if T4_H2 <= t < T4_H2 + 0.45:
            st["sx"] = math.cos(math.pi * 2 * seg(t, T4_H2, T4_H2 + 0.45))
            if abs(st["sx"]) < 0.08:
                st["sx"] = 0.08
        st["hl"] = (540 - lerp(48, 44, p), lerp(GGY + 6, y - 190, p))
        st["hr"] = (540 + lerp(48, 44, p), lerp(GGY + 6, y - 190, p))
        return st
    if t < T4_LAND + 0.05:
        p = seg(t, T4_H3, T4_LAND)
        s = lerp(GS, NET_S, p)
        gy = lerp(GL, NET_GY, eio(p))
        y = gy - 130 * s - 170 * 4 * p * (1 - p)
        st.update(y=y, s=s, face="laugh", look=(0, -1), held=True, layer="front" if p < 0.55 else "net")
        st["hl"] = (540 - 44, y - 190 * s / GS)
        st["hr"] = (540 + 44, y - 190 * s / GS)
        return st
    # in the net
    s = NET_S
    y0 = NET_GY - 130 * s
    st.update(s=s, y=y0, layer="net", held=t < T_POPOUT)
    sx, sy = squash(t, T4_LAND, 0.35, 0.22)
    st.update(sx=sx, sy=sy)
    hy = y0 - 190 * s / GS
    if t < T_WHISTLE:
        st.update(face="laugh", look=(0, -1))
        st["hl"], st["hr"] = (540 - 44, hy), (540 + 44, hy)
        return st
    if t < T_REAL + 0.05:
        st.update(ex="suspicious", look=(0, -1) if t < T_Q + 0.2 else (0, 1))
        st["hl"], st["hr"] = (540 - 44, hy), (540 + 44, hy)
        return st
    if t < T_SULK:
        k = t - T_REAL
        st.update(ex="shock" if t < T_REAL + 0.5 else "angry", look=(0.4 * math.sin(k * 9), 0.6))
        st["rot"] = 11 * math.sin(k * 13) * seg(t, T_REAL + 0.3, T_REAL + 0.6)
        st["x"] = 540 + 10 * math.sin(k * 17) * seg(t, T_REAL + 0.3, T_REAL + 0.6)
        x = st["x"]
        if t < T_POPOUT:
            st["hl"], st["hr"] = (x - 44 + 8 * math.sin(k * 20), hy), (x + 44 + 8 * math.sin(k * 20), hy)
        else:
            f = math.sin(k * 16)
            st["hl"] = (x - 150 - 20 * f, y0 - 40 + 50 * f)
            st["hr"] = (x + 150 + 20 * f, y0 - 30 - 50 * f)
        return st
    p = seg(t, T_SULK, T_SULK + 0.6)
    st.update(face="sulk", look=(-0.5, 0.6), sy=lerp(1, 0.93, eio(p)), sx=lerp(1, 1.04, eio(p)), y=y0 + 8 * eio(p))
    st["hl"] = (540 - 130, y0 + 40)
    st["hr"] = (540 + 135, y0 + 36)
    return st


# ================================================================ Nibbo
def n_state(t):
    st = {"x": 380.0, "y": NGY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "happy", "face": None, "look": (0.6, -0.8),
          "hands": None}
    if t < T1_BACK0:
        st.update(face="frown", look=(0.6, -0.8))
        return st
    if t < T1_RUN0:
        # two hops back
        if t < T1_BACK1:
            k = 0 if t < T1_BACK0 + 0.3 else 1
            t0 = T1_BACK0 + 0.3 * k
            p = seg(t, t0, t0 + 0.3)
            x = lerp([380, 305][k], [305, 230][k], eio(p))
            st.update(x=x, y=NGY - hopy(t, t0, 0.3, 45), face="frown")
        else:
            sx, sy = squash(t, T1_BACK1, 0.25, 0.14)
            st.update(x=230, sx=sx, sy=sy, face="frown", look=(1, -0.6))
            st["x"] += 3 * math.sin(t * 60) * seg(t, T1_BACK1 + 0.1, T1_RUN0)
        return st
    if t < T1_KICK:
        p = seg(t, T1_RUN0, T1_KICK)
        x = lerp(230, 430, ein(p) * 0.6 + p * 0.4)
        st.update(x=x, y=NGY - 10 * abs(math.sin(t * 22)), rot=14 * seg(t, T1_RUN0, T1_RUN0 + 0.15), face="frown", look=(1, -0.6))
        return st
    if t < T1_HIT + 0.12:
        p = seg(t, T1_KICK, T1_KICK + 0.25)
        st.update(x=430, rot=lerp(14, -4, eout(p)), face="excited", look=(0.4, -1))
        st["hands"] = [(430 - 100, NGY - 90 * p), (430 + 100, NGY - 90 * p)]
        return st
    if t < T1_BONK:
        st.update(x=430, face="gasp", look=(0.4, -0.6))
        return st
    if t < T1_UP0:
        if t < T1_BONK + 0.35:
            p = seg(t, T1_BONK, T1_BONK + 0.35)
            st.update(x=lerp(430, 290, eout(p)), y=NGY - hopy(t, T1_BONK, 0.35, 60), rot=lerp(0, -85, eout(p)), ex="dizzy")
            st["hands"] = [(st["x"] - 120, st["y"] - 60), (st["x"] + 40, st["y"] - 130)]
            return st
        sx, sy = squash(t, T1_BONK + 0.35, 0.25, 0.2)
        st.update(x=290, rot=-85, sx=sy, sy=sx, ex="dizzy")
        return st
    if t < T1_UP1:
        p = seg(t, T1_UP0, T1_UP1)
        st.update(x=290, y=NGY - hopy(t, T1_UP0, T1_UP1 - T1_UP0, 50), rot=lerp(-85, 0, eback(p)), face="frown", look=(0.6, -0.6))
        return st
    if t < T2_TIP0:
        sx, sy = squash(t, T1_UP1, 0.25, 0.15)
        st.update(x=290, sx=sx, sy=sy, face="frown", look=(0.6, -0.6))
        if t >= T2_IDEA - 0.1:
            st.update(face="frown", look=(0.5, -1))
        if t >= T2_IDEA + 0.15:
            st.update(face="sly", look=(0.6, -1))
        return st
    if t < T2_CHIP:
        p = seg(t, T2_TIP0, T2_TIP1)
        x = lerp(290, 450, eio(p))
        st.update(x=x, y=NGY - 14 * abs(math.sin((t - T2_TIP0) * 16)) * (p < 1), face="sly", look=(0.8, -0.6))
        st["hands"] = [(x - 70, NGY - 40), (x + 70, NGY - 40)]
        return st
    if t < T2_HEAD:
        k = t - T2_CHIP
        dip = 14 * math.sin(math.pi * cl(k / 0.15)) if k < 0.15 else 0
        st.update(x=450, y=NGY + dip - hopy(t, T2_CHIP + 0.12, 0.3, 40), face="excited", look=(0.3, -1))
        p = seg(t, T2_CHIP, T2_CHIP + 0.2)
        st["hands"] = [(450 + 70, lerp(NGY + 60, NGY - 120, p)), (450 - 100, NGY - 30)]
        if t > T2_CHIP + 0.4:
            st["hands"] = None
        return st
    if t < T3:
        st.update(x=450)
        if t < 6.0:
            st.update(face="gasp", look=(0.4, -1))
        else:
            st.update(face="frown", look=(0.5, -0.8))
            y = NGY - hopy(t, 6.12, 0.26, 32) - hopy(t, 6.45, 0.26, 32)
            sx, sy = squash(t, 6.38, 0.18, 0.18)
            sx2, sy2 = squash(t, 6.71, 0.18, 0.18)
            st.update(y=y, sx=sx * sx2, sy=sy * sy2)
            if 6.0 <= t < 6.9:
                st["hands"] = [(450 - 110, y + 40), (450 + 110, y + 40)]
            if t > T2_BOWL:
                st["look"] = (0.2, 0.2)
        return st
    if t < T3_POINT0:
        p = seg(t, T3, T3 + 0.3)
        st.update(x=lerp(450, 300, eio(p)), y=NGY - hopy(t, T3, 0.3, 40), face="frown", look=(0.6, -0.7))
        return st
    if t < T3_RUN0:
        # theatrical look + point at the LEFT corner
        p = eback(seg(t, T3_POINT0, T3_POINT0 + 0.25))
        st.update(x=300, face="sly", look=(-1, -0.8), rot=-6 * p)
        st["hands"] = [(300 - 60 - 110 * p, NGY - 40 - 120 * p)]
        return st
    if t < T3_TAP:
        p = seg(t, T3_RUN0, T3_TAP)
        x = lerp(300, 455, eio(p))
        st.update(x=x, y=NGY - 10 * abs(math.sin(t * 22)), face="frown", look=(1, -0.5), rot=8)
        return st
    if t < T3_STOP:
        st.update(x=455, rot=8 * (1 - seg(t, T3_TAP, T3_TAP + 0.3)))
        if t < T3_TAP + 0.25:
            p = math.sin(math.pi * seg(t, T3_TAP, T3_TAP + 0.25))
            st["hands"] = [(lerp(540, 515, p) - 25 * (1 - p), lerp(NGY + 20, 1705, p))]
            st.update(face="sly", look=(1, 0.5))
            return st
        # hopeful: hands clasped, watching the ball crawl
        p = seg(t, T3_TAP + 0.25, T3_STOP)
        st.update(face="soft", look=(lerp(0.6, 1, p), lerp(-0.2, -0.8, p)), rot=lerp(0, 12, p))
        st["hands"] = [(455 - 22, NGY + 32), (455 + 22, NGY + 32)]
        st["x"] += 2 * math.sin(t * 50) * seg(t, 10.8, T3_STOP)
        return st
    if t < T3_GBLOW:
        st.update(x=455, rot=12, look=(1, -0.8))
        if t < T3_INHALE + 0.33:
            p = seg(t, T3_STOP, T3_INHALE + 0.33)
            st.update(face="gasp" if t < T3_INHALE else "whistle", sx=1 + 0.06 * p, sy=1 + 0.08 * p)
        elif t < T3_NBLOW1:
            p = seg(t, T3_NBLOW, T3_NBLOW1)
            st.update(face="whistle", sx=1.06 - 0.1 * p, sy=1.08 - 0.12 * p)
        else:
            st.update(face="gasp", rot=lerp(12, 0, seg(t, T3_NBLOW1, T3_NBLOW1 + 0.2)), look=(1, -0.6))
        st["hands"] = [(455 - 22, NGY + 32), (455 + 22, NGY + 32)]
        return st
    if t < T4:
        if t < T3_GUST:
            st.update(x=455, face="gasp", look=(1, -0.6))
            return st
        p = seg(t, T3_GUST, T3_GUST + 0.4)
        x = lerp(455, 375, eout(p))
        f = 0.08 * math.sin((t - T3_GUST) * 45) * (1 - seg(t, T3_GUST + 0.3, T3_BACK1))
        st.update(x=x, face="squish" if t < T3_BACK1 else "frown", sx=1 + f, sy=1 - f, rot=-10 * (1 - seg(t, T3_GUST + 0.3, T3_BACK1)),
                  look=(0.6, -0.6))
        st["hands"] = [(x - 120, NGY - 60 + 20 * math.sin(t * 40)), (x - 100, NGY + 40)] if t < T3_BACK1 else None
        return st
    if t < T4_RUN0:
        xs = [375, 320, 260, 205]
        x = 205
        y = NGY
        for k, th in enumerate(T4_HOPS):
            if t < th:
                x = xs[k]
                break
            if t < th + 0.28:
                x = lerp(xs[k], xs[k + 1], eio(seg(t, th, th + 0.28)))
                y = NGY - hopy(t, th, 0.28, 40)
                break
        st.update(x=x, y=y, face="frown", look=(1, -0.6))
        if t > T4_HOPS[-1] + 0.3:
            sx, sy = squash(t, T4_HOPS[-1] + 0.28, 0.25, 0.15)
            st.update(sx=sx, sy=sy * (0.95 if t > T4_BECK0 + 0.3 else 1))
            st["x"] += 4 * math.sin(t * 70) * seg(t, 14.8, T4_RUN0)
            st["hands"] = [(st["x"] - 110, NGY + 30), (st["x"] + 110, NGY + 30)]
        return st
    if t < T4_KICK:
        p = seg(t, T4_RUN0, T4_KICK)
        x = lerp(205, 430, ein(p) * 0.5 + p * 0.5)
        st.update(x=x, y=NGY - 12 * abs(math.sin(t * 26)), rot=18 * seg(t, T4_RUN0, T4_RUN0 + 0.12), face="frown", look=(1, -0.6))
        return st
    if t < T4_CATCH:
        p = seg(t, T4_KICK, T4_KICK + 0.2)
        st.update(x=430, rot=lerp(18, -6, eout(p)), face="excited", look=(0.4, -1))
        st["hands"] = [(430 - 100, NGY - 100 * p), (430 + 100, NGY - 100 * p)]
        return st
    if t < T4_LAND:
        st.update(x=430, look=(0.4, -1))
        st["face"] = "gasp" if t < T4_RAISE0 + 0.2 else "deadpan"
        if t >= T4_H3:
            st.update(face="gasp", look=(0.4, -1))
        return st
    if t < T_SLIDE0:
        st.update(x=430, face="gasp", look=(0.5, -1))
        if t >= T_WHISTLE:
            st.update(face="excited", look=(0.5, -1), y=NGY - hopy(t, T_WHISTLE, 0.3, 30))
        return st
    if t < T_SLIDE1:
        p = seg(t, T_SLIDE0, T_SLIDE1)
        x = lerp(430, 820, eout(p))
        st.update(x=x, y=NGY + 10, sx=1.06, sy=0.9, rot=-8, ex="joy", face=None)
        st["hands"] = [(x - 95, NGY - 150), (x + 95, NGY - 150)]
        return st
    y = NGY
    sx, sy = 1.0, 1.0
    for th in NJOY:
        y -= hopy(t, th, 0.38, 95)
        a, b = squash(t, th + 0.38, 0.14, 0.14)
        sx, sy = sx * a, sy * b
    st.update(x=820, y=y, sx=sx, sy=sy, ex="joy", face=None)
    st["hands"] = [(820 - 100, y - 140), (820 + 100, y - 140)]
    return st


# ================================================================ ball
def ball_state(t, g):
    """returns (x, cy, k, rot, gy, h) in world coords; cy = screen centre."""
    def ground(x, gy, h, rot):
        k = bdepth(gy)
        return (x, gy - h - BR * k, k, rot, gy, h)

    sx_, sy_ = SPOT
    if t < T1_KICK:
        return ground(sx_, sy_, 0, 0)
    if t < T1_HIT:
        p = seg(t, T1_KICK, T1_HIT)
        return ground(540, lerp(sy_, 1492, p), lerp(0, 52, p) + 70 * 4 * p * (1 - p), p * 500)
    if t < T1_BONK:
        p = seg(t, T1_HIT, T1_BONK)
        return ground(lerp(540, 452, p), lerp(1492, 1700, p), lerp(52, 30, p) + 80 * 4 * p * (1 - p), 500 - p * 400)
    if t < T1_BSPOT:
        p = seg(t, T1_BONK, T1_BSPOT)
        q = eout(p)
        h = 30 * (1 - p) * 0 + 110 * abs(math.sin(math.pi * min(1, p * 1.6))) * (1 - p) ** 1.5
        return ground(lerp(452, sx_, q), lerp(1700, sy_, q), h, 100 + q * 300)
    if t < T2_CHIP:
        return ground(sx_, sy_, 0, 400)
    if t < T2_HEAD:
        p = seg(t, T2_CHIP, T2_HEAD)
        k = bdepth(1485)
        top_y = GGY - GR
        h_end = 1485 - top_y
        return ground(540, lerp(sy_, 1485, p), lerp(0, h_end, p) + 420 * 4 * p * (1 - p), 400 + p * 360)
    if t < T2_CATCH:
        # on Grumpo's head (or popping up off it)
        k = bdepth(1485)
        a = math.radians(g["rot"])
        topx = g["x"] + math.sin(a) * GR * g["sy"]
        topy = g["y"] - math.cos(a) * GR * g["sy"]
        lift = hopy(t, T2_HEAD, 0.27, 55) + hopy(t, T2_HEAD + 0.27, 0.2, 22)
        rot = 760 + (t - T2_HEAD) * (900 if t < T2_NOD else 300)
        if t >= T2_NOD:
            p = seg(t, T2_NOD, T2_CATCH)
            hx = (g["hl"][0] + g["hr"][0]) / 2
            hy = (g["hl"][1] + g["hr"][1]) / 2
            yy = lerp(topy - BR * k, hy, p) - 120 * 4 * p * (1 - p)
            return (lerp(topx, hx, p), yy, k, rot, 1485, 1485 - yy)
        return (topx, topy - BR * k - lift, k, rot, 1485, 1485 - (topy - BR * k - lift))
    if t < T2_BOWL:
        k = bdepth(1485)
        hx = (g["hl"][0] + g["hr"][0]) / 2
        hy = (g["hl"][1] + g["hr"][1]) / 2
        return (hx, hy, k, 1800, 1485, 1485 - hy)
    if t < T2_BSPOT:
        p = seg(t, T2_BOWL, T2_BSPOT)
        q = eout(p)
        h = 40 * (1 - seg(t, T2_BOWL, T2_BOWL + 0.15))
        return ground(lerp(560, sx_, q), lerp(1495, sy_, q), h, 1800 - q * 500)
    if t < T3_TAP + 0.07:
        return ground(sx_, sy_, 0, 1300)
    if t < T3_STOP:
        p = seg(t, T3_TAP + 0.07, T3_STOP)
        q = 1 - (1 - p) ** 2.4
        return ground(lerp(sx_, 660, q), lerp(sy_, 1503, q), 0, 1300 + q * 520)
    if t < T3_GBLOW + 0.08:
        w = 0
        if T3_NBLOW + 0.15 <= t < T3_NBLOW1 + 0.25:
            w = 6 * math.sin((t - T3_NBLOW - 0.15) * 30)
        return ground(660 + w * 0.3, 1503, 0, 1820 + w)
    if t < T3_BACK1 + 0.1:
        p = seg(t, T3_GBLOW + 0.08, T3_BACK1 + 0.1)
        q = eout(p)
        return ground(lerp(660, sx_, q), lerp(1503, sy_, q), 0, 1820 - q * 700)
    if t < T4_KICK:
        return ground(sx_, sy_, 0, 1120)
    if t < T4_CATCH:
        p = seg(t, T4_KICK, T4_CATCH)
        k = bdepth(lerp(sy_, 1490, p))
        hy = GGY + 6
        x, gy = 540, lerp(sy_, 1490, p)
        cy = lerp(sy_ - BR, hy, p)
        return (x, cy, k, 1120 + p * 900, gy, gy - cy)
    if t < T_POPOUT:
        hx = (g["hl"][0] + g["hr"][0]) / 2
        hy = (g["hl"][1] + g["hr"][1]) / 2 - (14 if g["hl"][1] < g["y"] - 60 else 0)
        gy = 1490 if g["layer"] == "front" else NET_GY
        k = bdepth(gy) if t < T4_H3 else lerp(bdepth(1490), bdepth(NET_GY) * 0.97, seg(t, T4_H3, T4_LAND))
        sp = 2020 + (t - T4_CATCH) * (1400 * math.exp(-(t - T4_CATCH) * 3))
        return (hx, hy, k, sp, gy, gy - hy)
    # pops out of his hands into the net corner
    k = bdepth(1420)
    y0 = NET_GY - 130 * NET_S - 190 * NET_S / GS - 14
    if t < T_BREST:
        p = seg(t, T_POPOUT, T_BREST)
        x = lerp(540, 745, p)
        cy = lerp(y0, 1420 - BR * k, p) - 160 * 4 * p * (1 - p)
        b = 0
        return (x, cy, k, 2400 + p * 400, 1420, 0)
    p = seg(t, T_BREST, T_BREST + 0.4)
    x = lerp(745, 762, eout(p))
    cy = 1420 - BR * k - hopy(t, T_BREST, 0.3, 26)
    return (x, cy, k, 2800 + 80 * eout(p), 1420, 0)


# ================================================================ FX helpers
def breath(x0, y0, x1, y1, p, n=3, w=1.0, op=1.0):
    """wavy air-gust lines travelling from (x0,y0) toward (x1,y1)."""
    if p <= 0 or p >= 1:
        return ""
    o = []
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    for k in range(n):
        off = (k - (n - 1) / 2) * 34 * w
        head = cl(p * 1.25 - k * 0.06)
        tail = cl(head - 0.35)
        if head <= tail:
            continue
        pts = []
        for j in range(9):
            q = lerp(tail, head, j / 8)
            wv = 12 * w * math.sin(q * 18 + k)
            pts.append(f"{x0 + dx*q + nx*(off + wv):.1f} {y0 + dy*q + ny*(off + wv):.1f}")
        o.append(f'<path d="M{" L".join(pts)}" fill="none" stroke="{OL}" stroke-width="{12*w:.1f}" stroke-linecap="round" opacity="{0.25*op:.2f}"/>'
                 f'<path d="M{" L".join(pts)}" fill="none" stroke="#ffffff" stroke-width="{7*w:.1f}" stroke-linecap="round" opacity="{0.9*op*(1-p*0.5):.2f}"/>')
    return "".join(o)


def grass_bits(x, y, p, n=12, seed=3, dirx=-1):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        vx = dirx * rnd.uniform(150, 420)
        vy = -rnd.uniform(250, 520)
        cx = x + vx * p
        cy = y + vy * p + 900 * p * p
        a = rnd.uniform(0, 180) + p * 400
        o.append(f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({a:.0f})" opacity="{1-p:.2f}"><path d="M-9 0 q9 -7 18 0 q-9 7 -18 0z" fill="#5aa947" stroke="{OL}" stroke-width="2.5"/></g>')
    return "".join(o)


def confetti(t, t0):
    if t < t0:
        return ""
    rnd = random.Random(11)
    cols = ["#ff5a6e", "#ffd23a", "#3ac0ff", "#7be08a", "#b48af0", "#ffffff"]
    o = []
    k = t - t0
    for i in range(46):
        x = rnd.uniform(60, 1020)
        v = rnd.uniform(240, 420)
        d = rnd.uniform(0, 0.6)
        if k < d:
            continue
        kk = k - d
        y = 860 + kk * v
        if y > 1900:
            continue
        x += 40 * math.sin(kk * rnd.uniform(2, 4) + i)
        a = kk * rnd.uniform(200, 500)
        c = cols[i % len(cols)]
        sx = abs(math.cos(kk * 6 + i))
        o.append(f'<rect x="-10" y="-6" width="20" height="12" rx="2" fill="{c}" stroke="{OL}" stroke-width="2" transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({max(0.15, sx):.2f} 1)"/>')
    return "".join(o)


def spin_arcs(x, y, r, t, op=0.8):
    o = []
    for k in range(2):
        a = t * 14 + k * math.pi
        o.append(f'<path d="M{x + r*math.cos(a):.0f} {y + r*0.45*math.sin(a):.0f} A{r:.0f} {r*0.45:.0f} 0 0 1 {x + r*math.cos(a+1.1):.0f} {y + r*0.45*math.sin(a+1.1):.0f}" '
                 f'fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{op:.2f}"/>')
    return "".join(o)


def smoke(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(4):
        q = cl(p * 1.3 - k * 0.1)
        if q <= 0 or q >= 1:
            continue
        o.append(f'<circle cx="{x - 20 + k*16 + 10*math.sin(q*6+k):.0f}" cy="{y - 30 - 160*q:.0f}" r="{14 + 26*q:.0f}" fill="#e6e2ea" stroke="#a9a2b4" stroke-width="3" opacity="{0.85*(1-q):.2f}"/>')
    return "".join(o)


# ================================================================ camera
CAMKEYS = [
    (0.0, (540, 1300, 1.43)),
    (1.25, (540, 1305, 1.41)),
    (1.9, (500, 1420, 1.54)),
    (3.2, (500, 1420, 1.54)),
    (3.9, (540, 1300, 1.43)),
    (4.6, (540, 1270, 1.36)),
    (5.5, (540, 1300, 1.65)),
    (6.5, (540, 1300, 1.65)),
    (7.4, (540, 1310, 1.43)),
    (8.6, (520, 1320, 1.43)),
    (9.5, (540, 1340, 1.41)),
    (11.2, (570, 1440, 1.54)),
    (12.1, (580, 1420, 1.50)),
    (12.9, (620, 1380, 1.43)),
    (13.7, (560, 1360, 1.39)),
    (14.6, (430, 1340, 1.39)),
    (15.1, (440, 1330, 1.39)),
    (15.5, (540, 1320, 1.41)),
    (16.2, (540, 1330, 1.63)),
    (17.0, (540, 1270, 1.47)),
    (18.9, (540, 1270, 1.50)),
    (19.4, (560, 1300, 1.50)),
    (20.3, (640, 1330, 1.45)),
    (22.9, (640, 1330, 1.50)),
]


def shakes():
    return [(T1_KICK, 6, 0.15), (T1_HIT, 8, 0.2), (T1_BONK, 10, 0.25), (T3_DIVE1, 12, 0.3), (T3_GBLOW, 6, 0.45),
            (T4_KICK, 14, 0.3), (T4_CATCH, 18, 0.35), (T4_LAND, 12, 0.3), (T_WHISTLE, 4, 0.2)]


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


# ================================================================ counter
def counter_layer(t):
    if t >= T_WHISTLE:
        return counter(t, "GOAL!", "", 4, 4, bump_t=T_WHISTLE)
    if t < T2:
        n, bt = 1, 0.0
    elif t < T3:
        n, bt = 2, T2
    elif t < T4:
        n, bt = 3, T3
    else:
        n, bt = 4, T4
    done = 0
    for th in (T1_BONK, T2_HEAD, T3_GBLOW):
        if t >= th:
            done += 1
            if th > bt:
                bt = th
    return counter(t, f"{n}/4", "TRY", done, 4, bump_t=bt)


# ================================================================ frame
def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    bx, by, bk, brot, bgy, bh = ball_state(t, g)

    L = [world_back(t)]
    bulge = 0.0
    shake_ = 0.0
    if t >= T4_LAND:
        bulge = cl((t - T4_LAND) / 0.12) * (1 + 0.5 * math.exp(-(t - T4_LAND) * 5) * math.sin((t - T4_LAND) * 25))
        shake_ = math.exp(-(t - T4_LAND) * 3)
        if t >= T_REAL + 0.3:
            shake_ += 0.4 * seg(t, T_REAL + 0.3, T_REAL + 0.6) * (1 - seg(t, T_SULK - 0.2, T_SULK))
    L.append(net_back(t, bulge, shake_, 540, NET_GY - 130 * NET_S))

    ball_in_net = t >= T_POPOUT
    ball_svg_ = ball_svg(ctx, bx, by, BR * bk, brot)
    bshadow = shadow(bx, bgy + 2, BR * bk * 1.3, cl(1 - bh / 400) * 0.9) if not g["held"] or ball_in_net else ""

    # grumpo inside the net
    if g["layer"] == "net":
        L.append(shadow(g["x"], NET_GY + 2, 130 * g["s"] * 0.95, 1.0))
        if ball_in_net:
            L.append(bshadow + ball_svg_)
        L.append(draw_grumpo(ctx, g, t))
        if g["held"]:
            L.append(ball_svg_)
        L.append(g_arms(g))
        wrap = seg(t, T4_LAND, T4_LAND + 0.4) * 0.45 + 0.2 * seg(t, T_REAL + 0.3, T_SULK)
        L.append(net_wrap(g["x"], g["y"] + 10, g["s"], wrap, t))
    gw = wob(t, T4_LAND, 0.6, 4, 30) + wob(t, T1_HIT, 0.4, 1.5, 30)
    L.append(goal_front(t, gw))
    # goal-line flash
    if T_WHISTLE <= t < T_WHISTLE + 1.2:
        p = seg(t, T_WHISTLE, T_WHISTLE + 1.2)
        op = (0.5 + 0.5 * math.cos(p * 18)) * (1 - p)
        L.append(f'<path d="M{PL} {GL} H{PR}" stroke="#fff36a" stroke-width="22" stroke-linecap="round" opacity="{op:.2f}"/>')

    if g["layer"] == "front":
        lift = GGY - g["y"]
        L.append(shadow(g["x"], GL + 2, 130 * g["s"] * 0.95, cl(1 - lift / 300)))
        L.append(draw_grumpo(ctx, g, t))
        if g["held"] or (T2_HEAD <= t < T2_BOWL):
            L.append(ball_svg_)
        L.append(g_arms(g))

    ball_free = not g["held"] and not (T2_HEAD <= t < T2_BOWL) and not ball_in_net
    front_of_n = T1_HIT + 0.15 <= t < T1_BONK + 0.25
    if ball_free and not front_of_n:
        L.append(bshadow + ball_svg_)
    # Nibbo
    L.append(shadow(n["x"], NG + 2, NR * 1.0, cl(1 - (NGY - n["y"]) / 300)))
    L.append(draw_nibbo(ctx, n, t) + n_arms(n))
    if ball_free and front_of_n:
        L.append(bshadow + ball_svg_)

    # ---------------- FX
    FX = []
    if T1_RUN0 <= t < T1_KICK:
        FX.append(speed_lines(n["x"] - 130, n["y"], 0, 0.8))
    if T1_KICK <= t < T1_KICK + 0.25:
        FX.append(impact(522, 1712, seg(t, T1_KICK, T1_KICK + 0.25), "#ffffff"))
    if T1_KICK <= t < T1_HIT:
        FX.append(speed_lines(bx, by + 40, -90, 0.7))
    if T1_HIT <= t < T1_HIT + 0.28:
        FX.append(impact(540, GGY + 50, seg(t, T1_HIT, T1_HIT + 0.28), "#fff6a8"))
    if T1_HIT < t < T1_BONK:
        FX.append(speed_lines(bx + 20, by - 40, 115, 0.7))
    if T1_BONK <= t < T1_BONK + 0.3:
        FX.append(impact(440, NGY - 10, seg(t, T1_BONK, T1_BONK + 0.3), "#fff6a8"))
    if T1_BONK + 0.3 <= t < T1_UP0:
        FX.append(stars_ring(290, NGY - 130, t, 70))
    if T1_BONK + 0.4 <= t < T1_UP0 + 0.1:
        for k in range(2):
            pp = ((t - T1_BONK) * 2.2 + k * 0.5) % 1
            FX.append(f'<path d="M{540 + 140 + 30*k:.0f} {GGY - 90 - 70*pp:.0f} q10 -12 20 0" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{1-pp:.2f}"/>')
    FX.append(symbol(n["x"], NGY - 175, "!", seg(t, T2_IDEA, T2_IDEA + 0.5)) if T2_IDEA <= t < T2_IDEA + 0.5 else "")
    if T2_CHIP <= t < T2_CHIP + 0.3:
        FX.append(puff(540, SPOT[1] - 5, seg(t, T2_CHIP, T2_CHIP + 0.3), 0.5))
    if T2_HEAD <= t < T2_HEAD + 0.25:
        FX.append(impact(bx, by + 20, seg(t, T2_HEAD, T2_HEAD + 0.25), "#ffffff"))
    if T2_HEAD + 0.5 <= t < T2_NOD:
        FX.append(spin_arcs(bx, by, BR * bk * 1.5, t))
        FX.append(star_twinkle(bx + 60, by - 40, ((t - T2_HEAD) * 1.2) % 1))
    for tt_ in (6.38, 6.71):
        if tt_ <= t < tt_ + 0.3:
            FX.append(puff(450, NG - 6, seg(t, tt_, tt_ + 0.3), 0.45))
    if T3_POINT0 + 0.2 <= t < T3_RUN0:
        FX.append(symbol(g["x"] - 30, g["y"] - 190, "?", seg(t, T3_POINT0 + 0.2, T3_RUN0), "#ffffff"))
    if T3_RUN0 <= t < T3_TAP:
        FX.append(speed_lines(n["x"] - 130, n["y"], 0, 0.7))
    if T3_DIVE0 <= t < T3_DIVE1:
        FX.append(speed_lines(g["x"] + 150, g["y"], 180, 0.8))
    if T3_DIVE1 <= t < T3_DIVE1 + 0.4:
        FX.append(puff(350, GL - 10, seg(t, T3_DIVE1, T3_DIVE1 + 0.4), 1.0))
    if 9.9 <= t < 10.5:
        FX.append(symbol(380, GGY - 150, "!", seg(t, 9.9, 10.5)))
    if T3_TAP + 0.3 <= t < T3_STOP:
        FX.append(f'<g opacity="0.6">{speed_lines(bx - 50, by + 10, 52, 0.5 * (1 - seg(t, 10.0, T3_STOP)))}</g>')
    if T3_STOP <= t < T3_INHALE + 0.35:
        FX.append(sweat(n["x"] + 85, n["y"] - 80, seg(t, T3_STOP, T3_INHALE + 0.35)))
    if T3_NBLOW <= t < T3_NBLOW1 + 0.25:
        FX.append(breath(n["x"] + 60, n["y"] - 10, 650, 1490, seg(t, T3_NBLOW, T3_NBLOW1 + 0.25) * 0.55, 2, 0.6, 0.9))
    if T3_ROLL0 <= t < T3_ROLL1:
        FX.append(speed_lines(g["x"] - 150, g["y"], 0, 0.8))
        FX.append(puff(g["x"] - 60, GL - 8, seg(t, T3_ROLL0, T3_ROLL1), 0.6))
    if T3_GBLOW <= t < T3_GBLOW1 + 0.4:
        p = seg(t, T3_GBLOW, T3_GBLOW1 + 0.4)
        FX.append(breath(g["x"] - 70, g["y"] + 70, 330, 1720, p, 5, 1.3))
        FX.append(grass_bits(640, 1510, seg(t, T3_GBLOW + 0.1, T3_GBLOW + 0.8), 10, 5))
    if T3_GUST <= t < T3_GUST + 0.6:
        FX.append(grass_bits(n["x"], NG - 20, seg(t, T3_GUST, T3_GUST + 0.6), 8, 9))
    if T4_BECK0 <= t < T4_BECK1:
        pass
    if 14.6 <= t < T4_RUN0:
        FX.append(f'<path d="M{n["x"] - 40:.0f} {NGY - 150:.0f} l20 -30 M{n["x"]:.0f} {NGY - 160:.0f} v-36 M{n["x"] + 40:.0f} {NGY - 150:.0f} l-20 -30" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{0.9*seg(t, 14.6, 14.8):.2f}"/>')
    if T4_RUN0 <= t < T4_KICK:
        FX.append(speed_lines(n["x"] - 130, n["y"], 0, 1.0))
        FX.append(grass_bits(n["x"] - 60, NG - 10, seg(t, T4_RUN0, T4_KICK + 0.2), 6, 21))
    if T4_KICK <= t < T4_KICK + 0.3:
        FX.append(impact(525, 1712, seg(t, T4_KICK, T4_KICK + 0.3), "#fff36a"))
    if T4_KICK <= t < T4_CATCH:
        for k in range(3):
            FX.append(speed_lines(bx + (k - 1) * 18, by + 60, -90, 0.9))
        FX.append(f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{BR*bk*1.6:.0f}" fill="#ffb02a" opacity="0.35"/>')
    if T4_CATCH <= t < T4_CATCH + 0.35:
        FX.append(impact(540, GGY + 6, seg(t, T4_CATCH, T4_CATCH + 0.35), "#ffffff"))
        FX.append(puff(540, GL - 6, seg(t, T4_CATCH, T4_CATCH + 0.35), 1.0))
    if T4_CATCH + 0.05 <= t < T4_CATCH + 1.1:
        FX.append(smoke(bx, by, seg(t, T4_CATCH + 0.05, T4_CATCH + 1.1)))
    if T4_RAISE0 + 0.3 <= t < T4_H3:
        FX.append(star_twinkle(bx + 50, by - 30, ((t - T4_RAISE0) * 1.4) % 1))
    if T4_H2 <= t < T4_H2 + 0.45:
        FX.append(spin_arcs(g["x"], g["y"], 170, t, 0.6))
    if T4_H3 <= t < T4_LAND:
        FX.append(speed_lines(g["x"], g["y"] + 140, 90, 0.6))
    if T4_LAND <= t < T4_LAND + 0.35:
        FX.append(puff(540, NET_GY - 10, seg(t, T4_LAND, T4_LAND + 0.35), 0.9))
    if T_WHISTLE <= t:
        FX.append(confetti(t, T_WHISTLE))
    FX.append(symbol(g["x"] + 20, g["y"] - 190, "?", seg(t, T_Q, T_REAL), "#ffffff") if T_Q <= t < T_REAL else "")
    FX.append(symbol(g["x"] + 20, g["y"] - 190, "!", seg(t, T_REAL, T_REAL + 0.5)) if T_REAL <= t < T_REAL + 0.5 else "")
    if T_REAL <= t < T_SULK:
        FX.append(sweat(g["x"] + 110, g["y"] - 70, ((t - T_REAL) * 2.4) % 1))
        FX.append(sweat(g["x"] - 110, g["y"] - 60, ((t - T_REAL) * 2.4 + 0.5) % 1))
    if T_SLIDE0 <= t < T_SLIDE1:
        FX.append(grass_bits(n["x"] - 80, NG - 10, ((t - T_SLIDE0) * 3) % 1, 7, int((t - T_SLIDE0) * 3) + 30))
        FX.append(speed_lines(n["x"] - 140, n["y"] + 10, 0, 0.8))
    if t >= NJOY[0]:
        for k, th in enumerate(NJOY):
            if th <= t < th + 0.6:
                FX.append(star_twinkle(n["x"] + (-1) ** k * 130, n["y"] - 60, seg(t, th, th + 0.6)))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#78bdf5"/>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Can Nibbo score on", "GOALIE GRUMPO?"), counter_layer(t))


# ================================================================ sound
def build_sfx():
    # try 1
    sfx(0.0, "whoosh", 0.5, 1.2)
    sfx(T1_BACK0, "hop", 0.5, 1.4); sfx(T1_BACK0 + 0.3, "hop", 0.5, 1.5)
    sfx(T1_BACK1, "squish", 0.3, 1.5)
    for k in range(4):
        sfx(T1_RUN0 + k * 0.1, "footstep", 0.45, 1.6)
    sfx(T1_KICK, "kick", 1.0, 1.0); sfx(T1_KICK + 0.02, "whoosh", 0.6, 1.3)
    sfx(T1_HIT, "boing", 1.0, 0.8); sfx(T1_HIT + 0.02, "rubber_bump", 0.6, 0.8)
    sfx(T1_HIT + 0.04, "whoosh", 0.5, 1.5)
    sfx(T1_BONK, "bonk", 1.0, 1.1); sfx(T1_BONK + 0.05, "yelp", 0.5, 1.7)
    sfx(T1_BONK + 0.35, "thud", 0.7, 1.3)
    sfx(T1_BONK + 0.15, "ball_bounce", 0.6, 1.1); sfx(T1_BONK + 0.42, "ball_bounce", 0.4, 1.2)
    sfx(T1_BONK + 0.4, "tweet", 0.4, 1.3)
    sfx(T1_BONK + 0.25, "laugh", 0.75, 0.82); sfx(T1_BONK + 0.9, "laugh", 0.55, 0.8)
    for k in range(4):
        sfx(T1_BONK + 0.35 + k * 0.26, "slap", 0.25, 0.7)
    sfx(T1_UP0, "sproing", 0.5, 1.4)
    # try 2
    sfx(T2, "ding", 0.4, 1.0)
    sfx(T2_IDEA, "alert", 0.5, 1.4); sfx(T2_IDEA + 0.1, "shine", 0.4, 1.2)
    for k in range(4):
        sfx(T2_TIP0 + k * 0.09, "tiptoe", 0.4, 1.4)
    sfx(T2_CHIP, "kick", 0.5, 1.6); sfx(T2_CHIP + 0.05, "slide_up", 0.6, 1.0)
    sfx(T2_HEAD - 0.4, "fall_whistle", 0.4, 1.4)
    sfx(T2_HEAD, "ball_bounce", 0.8, 1.2); sfx(T2_HEAD + 0.27, "ball_bounce", 0.5, 1.35)
    sfx(T2_HEAD + 0.5, "whirr", 0.35, 1.3); sfx(T2_HEAD + 0.6, "gasp", 0.5, 1.6)
    sfx(6.38, "thud", 0.5, 1.5); sfx(6.71, "thud", 0.5, 1.5); sfx(6.2, "grumble", 0.4, 1.6)
    sfx(T2_NOD, "boing", 0.5, 1.6); sfx(T2_CATCH, "glove_catch", 0.6, 1.2)
    sfx(T2_BOWL, "whoosh", 0.4, 1.3); sfx(T2_BOWL + 0.05, "ball_roll", 0.5, 1.2)
    # try 3
    sfx(T3, "ding", 0.4, 1.1); sfx(T3 + 0.28, "hop", 0.4, 1.4)
    sfx(T3_POINT0, "squeak", 0.4, 1.4); sfx(T3_POINT0 + 0.3, "sneak", 0.4, 1.2)
    for k in range(3):
        sfx(T3_RUN0 + k * 0.12, "footstep", 0.4, 1.6)
    sfx(T3_DIVE0, "whoosh", 0.8, 0.8); sfx(T3_DIVE0 + 0.05, "strain", 0.5, 0.9)
    sfx(T3_DIVE1, "thud", 1.0, 0.8); sfx(T3_DIVE1 + 0.02, "squish", 0.5, 0.8)
    sfx(T3_TAP, "tap", 0.6, 1.4)
    sfx(T3_TAP + 0.1, "ball_roll", 0.55, 0.9)
    for k in range(7):
        sfx(9.8 + k * (0.18 + k * 0.035), "tick", 0.35, 1.0)
    sfx(9.9, "alert", 0.4, 0.9)
    sfx(T3_INHALE, "inhale", 0.6, 1.5)
    sfx(T3_NBLOW, "blow", 0.35, 1.8)
    sfx(T3_ROLL0, "whoosh", 0.6, 0.8); sfx(T3_ROLL0 + 0.1, "drag", 0.5, 0.9); sfx(T3_ROLL0 + 0.35, "whoosh", 0.5, 0.9)
    sfx(T3_ROLL1 + 0.15, "thud", 0.5, 1.0)
    sfx(T3_UP1, "inhale", 0.7, 0.8)
    sfx(T3_GBLOW, "fwoosh", 1.0, 0.7); sfx(T3_GBLOW + 0.02, "wind", 0.8, 0.9)
    sfx(T3_GBLOW + 0.12, "ball_roll", 0.5, 1.3)
    sfx(T3_GUST, "yelp", 0.5, 1.8); sfx(T3_GUST + 0.05, "flutter", 0.5, 1.2)
    # final
    sfx(T4, "ding", 0.5, 1.2)
    for th in T4_HOPS:
        sfx(th + 0.26, "thud", 0.5, 1.4)
    sfx(T4_BECK0, "laugh", 0.3, 0.8)
    sfx(14.7, "growl", 0.35, 1.8)
    for k in range(6):
        sfx(T4_RUN0 + k * 0.085, "footstep", 0.5, 1.6 + 0.05 * k)
    sfx(T4_RUN0, "rise", 0.4, 1.2)
    sfx(T4_KICK, "kick", 1.2, 0.85); sfx(T4_KICK + 0.02, "blast", 0.5, 1.3); sfx(T4_KICK + 0.03, "zoom", 0.6, 1.0)
    sfx(T4_CATCH, "glove_catch", 1.2, 0.9); sfx(T4_CATCH + 0.02, "thud", 0.8, 0.7)
    sfx(T4_CATCH + 0.1, "sizzle", 0.4, 1.0); sfx(T4_CATCH + 0.3, "gasp", 0.5, 1.6)
    sfx(T4_RAISE0, "cheer", 0.35, 0.8); sfx(T4_RAISE0 + 0.1, "laugh", 0.7, 0.8)
    sfx(T4_H1, "hop", 0.6, 0.9); sfx(T4_H1 + 0.42, "thud", 0.5, 0.9)
    sfx(T4_H2, "hop", 0.6, 0.95); sfx(T4_H2 + 0.05, "whoosh", 0.5, 1.0); sfx(T4_H2 + 0.45, "thud", 0.5, 0.9)
    sfx(T4_H3, "hop", 0.7, 0.85); sfx(T4_H3 + 0.05, "laugh", 0.5, 0.85)
    sfx(T4_LAND, "net_swish", 1.0, 1.0); sfx(T4_LAND + 0.02, "rubber_bump", 0.5, 0.7)
    sfx(T_WHISTLE, "ref_whistle", 1.0, 1.0)
    sfx(T_WHISTLE + 0.05, "cheer", 0.6, 1.5)
    sfx(T_Q, "blip", 0.4, 0.9); sfx(T_REAL, "gulp", 0.7, 0.9); sfx(T_REAL + 0.05, "alert", 0.5, 0.8)
    sfx(T_SLIDE0, "squeak_slide", 0.6, 1.5); sfx(T_SLIDE0 + 0.1, "rustle", 0.5, 1.2)
    sfx(T_REAL + 0.35, "net_swish", 0.5, 1.3); sfx(T_REAL + 0.9, "net_swish", 0.4, 1.2); sfx(T_REAL + 0.5, "grumble", 0.6, 0.85)
    sfx(T_POPOUT, "boing", 0.5, 1.5); sfx(T_BREST, "ball_bounce", 0.4, 1.3)
    for k, th in enumerate(NJOY):
        sfx(th, "hop", 0.5, 1.5 + 0.05 * k); sfx(th + 0.05, "cheer", 0.4, 1.6 + 0.04 * k)
    sfx(T_SULK, "deflate", 0.5, 0.7)
