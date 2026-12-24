"""Grumpo & Nibbo — Episode 73: Tiny Iceberg, Room for ONLY 1 (polar sea, 60 fps).

Side view of a freezing polar sea with an underwater cross-section (pale sky, low sun, distant icebergs,
light snowfall, sea band with drifting ice chunks; below the surface light rays, fish, seaweed, seabed).
1 thing, 2 people: ONE tiny ice floe, room for only one.
Structure Q (king of the hill: one keeps the tiny spot, the other keeps getting back on — and the spot itself
changes with every move: it tilts like a seesaw, cracks, splits, sinks).
  - Both are already swimming, teeth chattering, toward the floe; they slap the edges at the same time, glare.
  - Both climb on; Grumpo belly-bumps Nibbo into the sea, overshoots, the floe tips, he windmills on the edge,
    steps back and sits down smugly (his weight keeps the floe tilted).
  - Nibbo surfaces, spits a fountain, climbs onto the far edge and jumps: the floe works like a SEESAW and
    catapults Grumpo into the sky. Nibbo dances in the middle — a growing shadow, a whistle...
  - Grumpo crashes down; the floe cracks and SPLITS in two. Both are delighted: one half each!
  - ...but Grumpo is heavy: his half slowly sinks until only his eyes are above water, then he's gone.
  - Underwater, cheeks full of air, he gets an idea, swims under Nibbo's half and pushes it up: now the floe
    sits on his head. He rocks it to throw Nibbo off — Nibbo surfs it happily.
Ending: Nibbo wins — sunglasses on, he leans back and points ahead; sulking Grumpo paddles him along like a boat.
Hook: "Tiny iceberg," / "ROOM FOR ONLY 1". No counter.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud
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



# ================================================================ episode 71 extras
def n_face3(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    """extra Nibbo faces: wide (huge open mouth), chew (full cheeks), dizzy."""
    if kind not in ("wide", "chew", "ndizzy"):
        return n_face2(x, y, r, rot, sx, sy, kind, t, look)
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.2" fill="#fff"/>')
    if kind == "wide":
        o.append(eyes + cheeks + f'<ellipse cx="0" cy="17" rx="14" ry="15" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>'
                 '<path d="M-8 24 q8 -7 16 0 q-2 6 -8 6 q-6 0 -8 -6z" fill="#ff7a8a"/>')
    elif kind == "chew":
        o.append(f'<path d="M-21 -4 q7 -9 14 0 M7 -4 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 '<circle cx="-27" cy="13" r="13" fill="#ffe06a" stroke="#c98a14" stroke-width="2.5"/><circle cx="27" cy="13" r="13" fill="#ffe06a" stroke="#c98a14" stroke-width="2.5"/>'
                 '<ellipse cx="-27" cy="14" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.6"/><ellipse cx="27" cy="14" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.6"/>'
                 f'<path d="M-6 16 q3 -4 6 0 t6 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    else:
        for cx in (-14, 14):
            o.append(f'<g transform="translate({cx} -5) rotate({t*500:.0f})"><path d="M0 0 m-2 0 a2 2 0 1 1 4 0 a5 5 0 1 1 -10 0 a8 8 0 1 1 16 0" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round"/></g>')
        o.append(cheeks + f'<path d="M-9 15 q4.5 -5 9 0 t9 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def draw_nibbo3(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    ex = "none" if n["face"] else n["ex"]
    o = [nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"])]
    if n["face"]:
        o.append(n_face3(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    return "".join(o)


def l2w(b, lx, ly, R=1.0):
    """body-local offset -> world (body rotation applied)."""
    a = math.radians(b["rot"])
    return (b["x"] + (lx * math.cos(a) - ly * math.sin(a)) * R,
            b["y"] + (lx * math.sin(a) + ly * math.cos(a)) * R)


def arms_local(b, hands, R, col, hfill, hr, w):
    """hands given in body-local coords; arms drawn in the body's rotated frame."""
    if not hands:
        return ""
    o = [f'<g transform="translate({b["x"]:.1f} {b["y"]:.1f}) rotate({b["rot"]:.1f})">']
    for (hx, hy) in hands:
        side = -1 if hx < 0 else 1
        if hy < -0.45 * R:
            o.append(arm(side * R * 0.72, -0.38 * R, hx, hy, col, w, -10))
        else:
            o.append(arm(side * R * 0.86, 0.25 * R, hx, hy, col, w, 14 if hy > 0.3 * R else 4))
    for (hx, hy) in hands:
        o.append(hand(hx, hy, hfill, hr))
    o.append('</g>')
    return "".join(o)


def draw_grumpo3(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    ex = "none" if g["face"] else g["ex"]
    o = [grumpo(ctx, x, y, GS, ex, g.get("red", 0.0), "up", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)]
    if g["face"]:
        f = g_face3 if g["face"] in ("puff", "blow") else g_face2
        o.append(f(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    return "".join(o)



# ================================================================ episode 72: extra faces


# ================================================================ episode 73: extra faces
def g_face5(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """polar faces: chatter (teeth chattering). Falls back to earlier sets."""
    if kind != "chatter":
        if kind in ("puff", "blow"):
            return g_face3(x, y, s, rot, sx, sy, kind, t, look)
        return g_face2(x, y, s, rot, sx, sy, kind, t, look)
    ink, base = INK, "#9466e0"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>')
    for cx in (-38, 38):
        o.append(f'<ellipse cx="{cx}" cy="16" rx="19" ry="21" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{cx+lx*7:.1f}" cy="{18+ly*7:.1f}" r="8" fill="{ink}"/>')
    o.append(f'<path d="M-72 -26 Q -44 -44 -16 -36 M16 -36 Q 44 -44 72 -26" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>')
    jit = 5 * math.sin(t * 70)
    o.append(f'<rect x="-40" y="{60+jit*0.3:.1f}" width="80" height="{30+jit:.1f}" rx="10" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>'
             f'<path d="M-36 {66+jit*0.3:.1f} h72" stroke="#fff" stroke-width="9"/>'
             f'<path d="M-36 {84+jit*1.2:.1f} h72" stroke="#fff" stroke-width="9"/>'
             f'<path d="M-12 {62:.1f} v8 M12 62 v8 M-12 {80+jit:.1f} v8 M12 {80+jit:.1f} v8" stroke="{ink}" stroke-width="3"/>')
    o.append('</g>')
    return "".join(o)


def n_face5(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    if kind not in ("nchatter", "wink"):
        return n_face3(x, y, r, rot, sx, sy, kind, t, look)
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    if kind == "nchatter":
        jit = 2 * math.sin(t * 70)
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-8+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-8+ly*3:.1f}" r="2.2" fill="#fff"/>'
                 f'<path d="M-24 -18 l12 -5 M24 -18 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 + cheeks +
                 f'<rect x="-13" y="{9+jit*0.3:.1f}" width="26" height="{13+jit:.1f}" rx="4" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 f'<path d="M-11 {12:.1f} h22 M-11 {19+jit:.1f} h22" stroke="#fff" stroke-width="3.5"/>')
    else:  # wink at camera
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -3 q7 -8 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-11 9 q12 14 22 -2" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ================================================================ timing
WL = 1500.0           # near water surface
HOR = 1385.0          # horizon
FX0 = 540.0           # floe center
V_G = -46 - 116.0     # Grumpo center above the floe origin (standing)
V_N = -46 - 107.0

T_SEE = 0.30
T_GRAB = 1.00
T_ZAP0, T_ZAP1 = 1.25, 1.85
T_CLIMB0, T_CLIMB1 = 1.85, 2.30
T_LUNGE = 2.42
T_BUMP = 2.62
T_OVER = 2.85
T_TEET1 = 3.45
T_BACK = 3.70
T_SIT = 3.88
T_NSPL = 3.15
T_NUP = 3.45
T_SPIT = 3.62
T_IDEA = 4.00
T_NSWIM = 4.15
T_NCLIMB0, T_NCLIMB1 = 4.45, 4.80
T_PEEK = 4.85
T_CROUCH = 5.00
T_NJUMP = 5.12
T_SLAM = 5.60
T_LAUNCH = 5.62
T_NHOP0, T_NHOP1 = 5.95, 6.25
T_WHISTLE = 6.75
T_GCRASH = 7.25
T_NLAND = 7.62
T_CRACK0, T_CRACK1 = 7.35, 8.30
T_SPLIT = 8.50
T_HAPPY = 8.95
T_SINK0 = 9.70
T_NOTICE = 10.35
T_EYES = 11.30
T_UNDER = 11.90
T_UWIDEA = 12.45
T_SWIM0, T_SWIM1 = 12.62, 13.30
T_LIFT0, T_LIFT1 = 13.35, 13.62
T_ROCK0, T_ROCK1 = 14.10, 15.25
T_COOL = 15.40
T_POINT = 15.85
T_PADDLE = 16.05
T_WINK = 16.55
DUR = 17.4


def kf1(keys, t):
    """keys: (t, value, ease) -> scalar."""
    if t <= keys[0][0]:
        return keys[0][1]
    for i in range(1, len(keys)):
        k0, k1 = keys[i - 1], keys[i]
        if t <= k1[0]:
            p = seg(t, k0[0], k1[0])
            p = {"io": eio, "o": eout, "i": ein, "l": lambda q: q, "b": eback}[k1[2]](p)
            return lerp(k0[1], k1[1], p)
    return keys[-1][1]


def ring_osc(t, t0, amp, f=14.0, dmp=5.0, dur=1.4):
    k = t - t0
    if k < 0 or k > dur:
        return 0.0
    return amp * math.exp(-k * dmp) * math.sin(k * f)


FR_KEYS = [(0, 0, "l"), (1.0, 0, "l"), (1.15, -2, "o"), (1.85, -2, "l"), (2.3, -5, "io"), (T_LUNGE, -5, "l"),
           (T_BUMP, -2, "io"), (T_OVER, 13, "o"), (T_TEET1, 11, "l"), (T_BACK, -6, "io"), (T_NCLIMB0, -6, "l"),
           (T_NCLIMB1, -1, "io"), (T_NJUMP, -1, "l"), (5.40, -6, "io"), (T_SLAM, -6, "l"), (T_SLAM + 0.08, 24, "o"),
           (5.95, 8, "io"), (T_NHOP1, 0, "io"), (T_GCRASH, 0, "l"), (T_GCRASH + 0.08, -16, "o"), (7.9, -4, "io"),
           (T_SPLIT, -4, "l")]


def floe_full(t):
    fr = kf1(FR_KEYS, t) + 1.2 * math.sin(t * 1.7)
    if T_OVER <= t < T_TEET1 + 0.2:
        fr += 4 * math.sin((t - T_OVER) * 14) * seg(t, T_OVER, T_OVER + 0.1)
    fr += ring_osc(t, T_SLAM + 0.08, 7, 16, 5)
    fr += ring_osc(t, T_GCRASH + 0.08, 7, 15, 4.5)
    fy = WL + 5 * math.sin(t * 2.2)
    fy += ring_osc(t, T_GRAB, 16, 12, 5) + 18 * eio(seg(t, T_CLIMB0, T_CLIMB1)) * (1 - seg(t, T_BUMP, T_BUMP + 0.4))
    fy += 10 * ring_osc(t, T_SLAM, 1.6, 13, 5) + 60 * math.exp(-max(0, t - T_GCRASH) * 4) * (t >= T_GCRASH) * math.cos(max(0, t - T_GCRASH) * 9)
    return FX0, fy, fr


SINK_KEYS = [(T_SINK0, 0, "l"), (10.6, 90, "i"), (T_EYES, 146, "io"), (11.6, 158, "l"), (12.1, 360, "i"), (14.0, 1100, "i")]


def floe_L(t):
    fx, fy, fr = floe_full(min(t, T_SPLIT))
    if t < T_SPLIT:
        return fx, fy, fr
    p = eout(seg(t, T_SPLIT, T_SPLIT + 0.8))
    k = t - T_SPLIT
    sink = kf1(SINK_KEYS, t) if t >= T_SINK0 else 0.0
    return (fx - 85 * p - 20 * seg(t, T_SINK0, 12.5), WL + 5 * math.sin(t * 2.2) + 8 * math.exp(-k * 3) + sink,
            lerp(fr, -7, p) - 6 * seg(t, T_SINK0, T_EYES) + 1.5 * math.sin(t * 1.9) + 10 * seg(t, 11.6, 12.4))


def g_head_top(t):
    g = g_state(t)
    return g["x"], g["y"] - GR * g["sy"]


def floe_R(t):
    fx, fy, fr = floe_full(min(t, T_SPLIT))
    if t < T_SPLIT:
        return fx, fy, fr
    p = eout(seg(t, T_SPLIT, T_SPLIT + 0.8))
    k = t - T_SPLIT
    flo = (fx + 85 * p, WL + 5 * math.sin(t * 2.2 + 1) + 6 * math.exp(-k * 3), lerp(fr, 3, p) + 1.3 * math.sin(t * 1.6))
    if t < T_LIFT0:
        return flo
    # riding on Grumpo's head: half's bottom contact (u=112, v=124) sits on his head top
    g = g_state(t)
    fr2 = g["rot"] * 1.25 + 2
    a = math.radians(fr2)
    hx, hy = g["x"] - math.sin(math.radians(g["rot"])) * -GR, g["y"] - GR * math.cos(math.radians(g["rot"]))
    hx = g["x"] + GR * math.sin(math.radians(g["rot"]))
    u, v = 112, 124
    fx2 = hx - (u * math.cos(a) - v * math.sin(a))
    fy2 = hy - (u * math.sin(a) + v * math.cos(a))
    w = eio(seg(t, T_LIFT0, T_LIFT0 + 0.12))
    return lerp(flo[0], fx2, w), lerp(flo[1], fy2, w), lerp(flo[2], fr2, w)


def onF(F, u, v):
    fx, fy, fr = F
    a = math.radians(fr)
    return fx + u * math.cos(a) - v * math.sin(a), fy + u * math.sin(a) + v * math.cos(a), fr


# ================================================================ characters
def swim_hands(t, R, dirx, ph0=0.0):
    a = t * 11 + ph0
    return [(dirx * (R * 0.55 + 60 * math.cos(a)), 10 + 26 * math.sin(a)),
            (dirx * (R * 0.55 + 60 * math.cos(a + math.pi)), 10 + 26 * math.sin(a + math.pi))]


def to_local(b, wx, wy):
    a = math.radians(-b["rot"])
    dx, dy = wx - b["x"], wy - b["y"]
    return dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)


def g_base():
    return {"x": 230.0, "y": WL + 16, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "grumpy", "face": None, "look": (1, 0),
            "hands": [], "cold": 0.0, "shiver": 0.0, "wet": False}


def g_state(t):
    b = g_base()
    F = floe_full(t) if t < T_SPLIT else floe_L(t)
    if t < T_GRAB:
        p = eout(seg(t, 0, T_GRAB))
        b["x"] = lerp(200, 245, p)
        b["y"] = WL + 18 + 5 * math.sin(t * 9)
        b["rot"] = 6 * math.sin(t * 9)
        b["cold"], b["shiver"] = 1.0, 1.0
        b["face"] = "chatter"
        b["look"] = (1, 0)
        if t >= T_SEE:
            b["face"], b["ex"] = None, "shock"
        if t >= T_SEE + 0.3:
            b["ex"] = "angry"
        b["hands"] = swim_hands(t, GR, 1)
        if t > T_GRAB - 0.15:
            k = seg(t, T_GRAB - 0.15, T_GRAB)
            e1 = to_local(b, *onF(F, -196, -44)[:2])
            e2 = to_local(b, *onF(F, -214, -12)[:2])
            b["hands"] = [(lerp(b["hands"][0][0], e1[0], k), lerp(b["hands"][0][1], e1[1], k)),
                          (lerp(b["hands"][1][0], e2[0], k), lerp(b["hands"][1][1], e2[1], k))]
        return b
    if t < T_CLIMB0:
        b["x"] = 245
        b["y"] = WL + 14 + (F[1] - WL) * 0.8 + 3 * math.sin(t * 9)
        b["cold"], b["shiver"] = 1.0, 0.6
        b["hands"] = [to_local(b, *onF(F, -196, -44)[:2]), to_local(b, *onF(F, -214, -12)[:2])]
        b["ex"] = "shock" if t < T_ZAP0 else "angry"
        b["look"] = (1, -0.3)
        if t >= T_ZAP0:
            b["face"] = "glare"
        return b
    gx0, gy0 = 245, WL + 14
    if t < T_CLIMB1:
        p = seg(t, T_CLIMB0, T_CLIMB1)
        ex_, ey_, er = onF(F, -110, V_G)
        b["x"], b["y"] = arc(eio(p), (gx0, gy0), (ex_, ey_), 90)
        b["rot"] = er * p
        b["cold"], b["shiver"] = 1.0, 0.3
        b["ex"] = "angry"
        b["look"] = (1, -0.2)
        b["hands"] = [(-70, -110 + 40 * p), (90, -90 + 120 * p)]
        b["sx"], b["sy"] = 0.95, 1.06
        return b
    b["cold"] = 0.7 - 0.4 * seg(t, T_CLIMB1, T_SIT)
    if t < T_LUNGE:
        x, y, r = onF(F, -110, V_G)
        b["x"], b["y"], b["rot"] = x, y, r
        sx, sy = squash(t, T_CLIMB1, 0.22, 0.2)
        b["sx"], b["sy"] = sx, sy
        b["face"] = "glare"
        b["look"] = (1, 0)
        b["hands"] = [(-118, 40), (118, 40)]
        return b
    if t < T_OVER:
        if t < T_BUMP:
            p = ein(seg(t, T_LUNGE, T_BUMP))
            u = lerp(-110, 10, p)
            lean = 16 * p
            b["sx"], b["sy"] = 1.0 + 0.1 * p, 1.0 - 0.06 * p
        else:
            p = eout(seg(t, T_BUMP, T_OVER))
            u = lerp(10, 95, p)
            lean = lerp(16, 4, p)
            sx, sy = squash(t, T_BUMP, 0.2, 0.25)
            b["sx"], b["sy"] = sy, sx
        x, y, r = onF(F, u, V_G)
        b["x"], b["y"], b["rot"] = x, y, r + lean
        b["ex"] = "angry"
        if t > T_BUMP + 0.08:
            b["ex"] = "shock"
            b["look"] = (1, 0.6)
        b["hands"] = [(-100, 60), (60, 90)]
        return b
    if t < T_TEET1:
        x, y, r = onF(F, 95, V_G)
        k = t - T_OVER
        b["x"], b["y"] = x, y
        b["rot"] = r + 12 * math.sin(k * 13)
        b["ex"] = "shock"
        b["look"] = (1, 0.8)
        a = k * 20
        b["hands"] = [(-110 + 50 * math.cos(a), -60 + 70 * math.sin(a)), (110 + 50 * math.cos(a + 2), -60 + 70 * math.sin(a + 2))]
        return b
    if t < T_SIT:
        p = eio(seg(t, T_TEET1, T_BACK))
        x, y, r = onF(F, lerp(95, -95, p), V_G)
        b["x"], b["y"], b["rot"] = x, y - 40 * math.sin(math.pi * p), r
        b["ex"] = "grumpy"
        b["look"] = (-0.5, 0.4)
        b["hands"] = [(-120, 20), (120, 20)]
        if t >= T_BACK:
            k = seg(t, T_BACK, T_SIT)
            b["face"] = "strain" if k < 0.5 else None
            b["hands"] = [(-120, 30), (lerp(110, 40, k), lerp(20, -110, k))]
        return b
    # sitting smugly at u=-95 until launch
    if t < T_LAUNCH:
        x, y, r = onF(F, -95, V_G + 10)
        b["x"], b["y"], b["rot"] = x, y, r
        sx, sy = squash(t, T_SIT, 0.25, 0.2)
        b["sx"], b["sy"] = 1.05 * sx, 0.93 * sy
        b["face"] = "bliss"
        b["hands"] = [(52, 62), (-48, 70)]
        if t >= T_PEEK:
            b["face"] = "peek"
            b["look"] = (1, -0.2)
        if t >= T_NJUMP + 0.08:
            b["face"], b["ex"] = None, "shock"
            b["look"] = (0.7, -1)
        return b
    if t < T_GCRASH:
        F0 = floe_full(T_LAUNCH)
        x0, y0, _ = onF(F0, -95, V_G + 10)
        Fc = floe_full(T_GCRASH)
        xc, yc, rc = onF(Fc, -112, V_G + 14)
        p = seg(t, T_LAUNCH, T_GCRASH)
        b["x"] = lerp(x0, xc, p) - 160 * math.sin(math.pi * p)
        b["y"] = lerp(y0, yc, p) - 2300 * 4 * p * (1 - p)
        b["rot"] = -720 * eio(p) + rc * p
        b["ex"] = "shock"
        b["look"] = (0, -1 if p < 0.5 else 1)
        b["hands"] = [(-110, -120 + 30 * math.sin(t * 25)), (110, -120 + 30 * math.cos(t * 25))]
        b["sx"], b["sy"] = 0.95, 1.08
        return b
    if t < T_SPLIT + 0.4:
        x, y, r = onF(F, -112, V_G + 14)
        b["x"], b["y"], b["rot"] = x, y, r
        sx, sy = squash(t, T_GCRASH, 0.35, 0.35)
        b["sx"], b["sy"] = sx, sy
        b["face"] = "dizzy" if t < 7.9 else None
        b["ex"] = "shock"
        b["look"] = (0.4, 1)
        b["hands"] = [(-125, 50), (125, 50)]
        if t >= T_SPLIT:
            b["look"] = (1, 0)
        return b
    if t < T_UNDER:
        x, y, r = onF(F, -112, V_G + 10)
        b["x"], b["y"], b["rot"] = x, y, r
        b["ex"] = "smug"
        b["look"] = (1, 0)
        b["hands"] = [(52, 62), (-48, 70)]
        if t >= T_HAPPY:
            b["face"] = "laugh" if t < T_HAPPY + 0.55 else "bliss"
            b["rot"] = r - 8 * seg(t, T_HAPPY, T_HAPPY + 0.3)
        if t >= T_NOTICE:
            b["face"] = None
            b["ex"] = "shock"
            b["look"] = (0, 1) if t < T_NOTICE + 0.35 else (0.3, -1)
            k = t - T_NOTICE
            b["hands"] = [(-120 + 30 * math.sin(k * 22), -130 + 40 * math.cos(k * 22)), (120 + 30 * math.cos(k * 22), -130 + 40 * math.sin(k * 22))]
            b["rot"] = r + 6 * math.sin(k * 10)
        if t >= T_EYES:
            b["face"] = "sulk"
            b["look"] = (1, -0.3)
            b["hands"] = [(-130, -150 + 20 * math.sin(t * 20)), (130, -150 + 20 * math.cos(t * 20))]
        return b
    # underwater
    xu, yu, ru = onF(floe_L(T_UNDER), -112, V_G + 10)
    if t < T_SWIM0:
        p = eout(seg(t, T_UNDER, T_UNDER + 0.45))
        b["x"], b["y"] = lerp(xu, 420, p), lerp(yu, 1765, p) + 6 * math.sin(t * 5)
        b["rot"] = lerp(ru, -4, p)
        b["face"] = "puff"
        b["hands"] = [(-130, -40 + 30 * math.sin(t * 7)), (130, -40 + 30 * math.cos(t * 7))]
        if t >= T_UWIDEA - 0.2:
            b["face"] = "puff"
            b["look"] = (1, -1)
        return b
    if t < T_LIFT0:
        p = eio(seg(t, T_SWIM0, T_SWIM1))
        b["x"], b["y"] = lerp(420, 730, p), lerp(1765, 1745, p) + 10 * math.sin(p * math.pi * 2)
        b["rot"] = 14 * math.sin(math.pi * p)
        b["face"] = "puff"
        b["hands"] = swim_hands(t, GR, 1)
        b["sx"], b["sy"] = 1.06, 0.95
        return b
    if t < T_ROCK0:
        p = eout(seg(t, T_LIFT0, T_LIFT1))
        b["x"], b["y"] = 730, lerp(1745, WL - 25, p) + 4 * math.sin(t * 6)
        b["face"] = "strain" if t < T_LIFT1 + 0.05 else ("puff" if t < 13.95 else None)
        b["ex"] = "smug"
        b["look"] = (0.2, -1)
        b["hands"] = [(-92, -100), (92, -100)]
        return b
    b["x"] = 730
    b["y"] = WL - 25 + 4 * math.sin(t * 6)
    b["hands"] = [(-92, -100), (92, -100)]
    b["look"] = (0, -1)
    if t < T_ROCK1:
        k = t - T_ROCK0
        env = math.sin(math.pi * seg(t, T_ROCK0, T_ROCK1))
        b["rot"] = 15 * env * math.sin(k * 2 * math.pi * 1.4)
        b["x"] = 730 + 30 * env * math.sin(k * 2 * math.pi * 1.4)
        b["face"] = "strain"
        return b
    b["face"] = "sulk"
    b["look"] = (0.3, -1)
    if t >= T_PADDLE:
        p = seg(t, T_PADDLE, DUR)
        b["x"] = 730 + 150 * p
        b["rot"] = 4 * math.sin(t * 8)
    return b


def n_base():
    return {"x": 850.0, "y": WL + 10, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "happy", "face": None, "look": (-1, 0),
            "hands": [], "cold": 0.0, "shiver": 0.0}


def n_state(t):
    b = n_base()
    F = floe_full(t) if t < T_SPLIT else floe_R(t)
    if t < T_GRAB:
        p = eout(seg(t, 0, T_GRAB))
        b["x"] = lerp(885, 835, p)
        b["y"] = WL + 12 + 5 * math.sin(t * 9 + 1)
        b["rot"] = 6 * math.sin(t * 9 + 1)
        b["cold"], b["shiver"] = 1.0, 1.0
        b["face"] = "nchatter"
        if t >= T_SEE + 0.03:
            b["face"] = "gasp"
        if t >= T_SEE + 0.33:
            b["face"] = "frown"
        b["hands"] = swim_hands(t, NR, -1, 1.0)
        if t > T_GRAB - 0.15:
            k = seg(t, T_GRAB - 0.15, T_GRAB)
            e1 = to_local(b, *onF(F, 198, -44)[:2])
            e2 = to_local(b, *onF(F, 216, -12)[:2])
            b["hands"] = [(lerp(b["hands"][0][0], e1[0], k), lerp(b["hands"][0][1], e1[1], k)),
                          (lerp(b["hands"][1][0], e2[0], k), lerp(b["hands"][1][1], e2[1], k))]
        return b
    if t < T_CLIMB0:
        b["x"] = 835
        b["y"] = WL + 8 + (F[1] - WL) * 0.8 + 3 * math.sin(t * 9)
        b["cold"], b["shiver"] = 1.0, 0.6
        b["hands"] = [to_local(b, *onF(F, 198, -44)[:2]), to_local(b, *onF(F, 216, -12)[:2])]
        b["face"] = "gasp" if t < T_ZAP0 else "frown"
        b["look"] = (-1, -0.3)
        return b
    if t < T_CLIMB1:
        p = seg(t, T_CLIMB0, T_CLIMB1)
        ex_, ey_, er = onF(F, 125, V_N)
        b["x"], b["y"] = arc(eio(p), (835, WL + 8), (ex_, ey_), 110)
        b["rot"] = er * p
        b["cold"], b["shiver"] = 1.0, 0.3
        b["face"] = "frown"
        b["hands"] = [(-60, -90 + 100 * p), (60, -100 + 110 * p)]
        return b
    if t < T_BUMP:
        x, y, r = onF(F, 125, V_N)
        b["x"], b["y"], b["rot"] = x, y, r
        sx, sy = squash(t, T_CLIMB1, 0.2, 0.2)
        b["sx"], b["sy"] = sx, sy
        b["cold"] = 0.6
        b["face"] = "frown" if t < T_LUNGE + 0.06 else "gasp"
        b["look"] = (-1, 0)
        b["hands"] = [(-100, 40), (100, 40)]
        return b
    if t < T_NSPL:
        p = seg(t, T_BUMP, T_NSPL)
        x0, y0, _ = onF(floe_full(T_BUMP), 125, V_N)
        b["x"], b["y"] = arc(p, (x0, y0), (885, WL + 30), 170)
        b["rot"] = 540 * eout(p)
        b["face"] = "squish" if p < 0.4 else "gasp"
        b["hands"] = [(-110, -60), (110, -60)]
        sx, sy = squash(t, T_BUMP, 0.25, 0.4)
        b["sx"], b["sy"] = sy, sx
        return b
    if t < T_NUP:
        p = seg(t, T_NSPL, T_NUP)
        b["x"] = 885
        b["y"] = WL + 30 + 190 * math.sin(math.pi * p)
        b["rot"] = 540
        b["face"] = "squish"
        b["cold"] = 1
        return b
    if t < T_NSWIM:
        b["x"] = 880
        b["y"] = WL + 14 + 4 * math.sin(t * 8) + 30 * math.exp(-(t - T_NUP) * 9)
        b["cold"], b["shiver"] = 1.0, 0.8
        b["face"] = "deadpan" if t < T_SPIT + 0.3 else "nchatter"
        if T_SPIT <= t < T_SPIT + 0.3:
            b["face"] = "whistle"
        if t >= T_IDEA:
            b["face"] = "sly"
            b["shiver"] = 0.2
        b["look"] = (-1, -0.4)
        b["hands"] = [(-90, 40 + 8 * math.sin(t * 10)), (90, 40 + 8 * math.cos(t * 10))]
        return b
    if t < T_NCLIMB0:
        p = eio(seg(t, T_NSWIM, T_NCLIMB0))
        b["x"] = lerp(880, 842, p)
        b["y"] = WL + 12 + 4 * math.sin(t * 9)
        b["cold"] = 1.0
        b["face"] = "sly"
        b["hands"] = swim_hands(t, NR, -1)
        return b
    if t < T_NCLIMB1:
        p = seg(t, T_NCLIMB0, T_NCLIMB1)
        ex_, ey_, er = onF(F, 185, V_N)
        b["x"], b["y"] = arc(eio(p), (842, WL + 12), (ex_, ey_), 100)
        b["rot"] = er * p
        b["cold"] = 0.9
        b["face"] = "sly"
        b["hands"] = [(-60, -90 + 100 * p), (60, -100 + 110 * p)]
        return b
    b["cold"] = 0.7 * (1 - seg(t, T_NCLIMB1, 6.5))
    if t < T_NJUMP:
        x, y, r = onF(F, 185, V_N)
        b["x"], b["y"], b["rot"] = x, y, r
        b["face"] = "sly"
        b["look"] = (-1, 0)
        b["hands"] = [(-100, 30), (100, 30)]
        if t >= T_CROUCH:
            k = seg(t, T_CROUCH, T_NJUMP)
            b["sx"], b["sy"] = 1 + 0.18 * k, 1 - 0.2 * k
            b["y"] += 22 * k
            b["hands"] = [(-120, -40 * k), (120, -40 * k)]
        return b
    if t < T_SLAM:
        p = seg(t, T_NJUMP, T_SLAM)
        x0, y0, _ = onF(floe_full(T_NJUMP), 185, V_N)
        x1, y1, r1 = onF(floe_full(T_SLAM), 185, V_N)
        b["x"] = lerp(x0, x1, p)
        b["y"] = lerp(y0, y1, p) - 300 * 4 * p * (1 - p)
        b["rot"] = -360 * eio(p)
        b["face"] = "excited"
        b["hands"] = [(-100, -110), (100, -110)]
        b["sx"], b["sy"] = 0.92, 1.1
        return b
    if t < T_NHOP0:
        x, y, r = onF(F, 185, V_N)
        b["x"], b["y"], b["rot"] = x, y, r
        sx, sy = squash(t, T_SLAM, 0.3, 0.4)
        b["sx"], b["sy"] = sx, sy
        b["face"] = "squish" if t < T_SLAM + 0.12 else "laugh"
        b["look"] = (-1, -1)
        b["hands"] = [(-110, 20), (110, 20)]
        return b
    if t < T_NHOP1:
        p = seg(t, T_NHOP0, T_NHOP1)
        x, y, r = onF(F, lerp(185, 0, eio(p)), V_N)
        b["x"], b["y"], b["rot"] = x, y - 70 * math.sin(math.pi * p), r
        b["face"] = "excited"
        b["hands"] = [(-100, -60), (100, -60)]
        return b
    if t < T_GCRASH:
        x, y, r = onF(F, 0, V_N)
        k = t - T_NHOP1
        b["x"], b["y"] = x, y
        b["rot"] = r + 12 * math.sin(k * 16)
        sx, sy = squash(t, T_NHOP1, 0.2, 0.2)
        b["sx"], b["sy"] = sx, sy
        b["face"] = "excited"
        b["hands"] = [(-120, -120 + 30 * math.sin(k * 16)), (120, -120 - 30 * math.sin(k * 16))]
        if t >= T_WHISTLE:
            b["rot"] = r
            b["face"] = "gasp"
            b["look"] = (-0.5, -1)
            b["hands"] = [(-110, -30), (110, -30)]
        return b
    if t < T_NLAND:
        p = seg(t, T_GCRASH, T_NLAND)
        Fn = floe_full(T_NLAND)
        x0, y0, _ = onF(floe_full(T_GCRASH), 0, V_N)
        x1, y1, r1 = onF(Fn, 118, V_N)
        b["x"], b["y"] = arc(p, (x0, y0), (x1, y1), 150)
        b["rot"] = 30 * math.sin(math.pi * p)
        b["face"] = "gasp"
        b["hands"] = [(-110, -90), (110, -90)]
        return b
    if t < T_SPLIT:
        x, y, r = onF(F, 118, V_N)
        b["x"], b["y"], b["rot"] = x, y, r
        sx, sy = squash(t, T_NLAND, 0.25, 0.3)
        b["sx"], b["sy"] = sx, sy
        b["face"] = "grin" if t > T_CRACK0 + 0.6 else "gasp"
        b["look"] = (-0.6, 1)
        b["hands"] = [(-100, 40), (100, 40)]
        return b
    if t < T_LIFT0:
        if t < T_HAPPY:
            x, y, r = onF(F, 118, V_N)
            b["face"] = "gasp"
            b["look"] = (-1, 0) if t > T_SPLIT + 0.2 else (-0.5, 1)
            b["hands"] = [(-100, 40), (100, 40)]
        elif t < T_HAPPY + 0.35:
            p = seg(t, T_HAPPY, T_HAPPY + 0.35)
            x, y, r = onF(F, lerp(118, 112, p), V_N)
            y -= 60 * math.sin(math.pi * p)
            b["face"] = "excited"
            b["hands"] = [(-110, -100), (110, -100)]
        else:
            x, y, r = onF(F, 112, V_N)
            b["face"] = "happy"
            b["hands"] = [(-104, 34), (104, 34)]
            if t >= T_NOTICE + 0.1:
                b["face"] = "gasp"
                b["look"] = (-1, 0.4)
                b["hands"] = [(-60, -10), (60, -10)]
            if t >= T_EYES - 0.3:
                b["face"] = "grin"
            if t >= T_UNDER:
                b["face"] = "gasp"
                b["look"] = (-0.7, 1)
            if t >= 12.7:
                b["face"] = "whistle"
                b["look"] = (1, -0.4)
                b["hands"] = [(-80, -70), (80, -70)]
        b["x"], b["y"], b["rot"] = x, y, r
        if T_HAPPY <= t < T_HAPPY + 0.55:
            sx, sy = squash(t, T_HAPPY + 0.35, 0.2, 0.25)
            b["sx"], b["sy"] = sx, sy
        return b
    x, y, r = onF(F, 112, V_N)
    b["x"], b["y"], b["rot"] = x, y, r
    if t < T_ROCK0:
        sx, sy = squash(t, T_LIFT0 + 0.05, 0.3, 0.35)
        b["sx"], b["sy"] = sx, sy
        b["face"] = "gasp" if t < 13.85 else "frown"
        b["look"] = (-0.3, 1)
        b["hands"] = [(-120, -40), (120, -40)]
        return b
    if t < T_COOL:
        fr_rel = r
        b["rot"] = r - fr_rel * 1.3
        b["x"] = x - 10 * math.sin(math.radians(fr_rel)) * 4
        b["face"] = "excited"
        b["hands"] = [(-150, -20 - fr_rel * 3), (150, -20 + fr_rel * 3)]
        return b
    b["rot"] = r - 14 * eout(seg(t, T_COOL, T_COOL + 0.3))
    b["ex"] = "cool"
    b["hands"] = [(-82, -72), (82, -72)]
    if t >= T_POINT:
        k = eback(seg(t, T_POINT, T_POINT + 0.25))
        b["hands"] = [(-82, -72), (lerp(82, 160, k), lerp(-72, -30, k))]
    if t >= T_WINK:
        b["ex"] = "none"
        b["face"] = "wink"
        b["look"] = (0, 0)
    return b


# ================================================================ drawing
def cold_tint(x, y, r, rot, sx, sy, k, ctx):
    if k <= 0.02:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">'
            f'<circle r="{r-3:.1f}" fill="#e2f6ff" opacity="{0.34*k:.2f}"/>'
            f'<path d="M{-r*0.5:.0f} {-r*0.86:.0f} q{r*0.5:.0f} {-r*0.22:.0f} {r:.0f} 0" fill="none" stroke="#ffffff" stroke-width="{r*0.09:.1f}" stroke-linecap="round" opacity="{0.8*k:.2f}"/></g>')


def icicle_brows(g, k):
    if k <= 0.05:
        return ""
    o = [f'<g transform="translate({g["x"]:.1f} {g["y"]:.1f}) rotate({g["rot"]:.1f}) scale({GS*g["sx"]:.3f} {GS*g["sy"]:.3f})" opacity="{k:.2f}">']
    for cx in (-62, -34, 36, 64):
        o.append(f'<path d="M{cx-7} -30 l7 {22 + (cx % 3) * 4} l7 -24z" fill="#dff6ff" stroke="#5aa8d0" stroke-width="2.5" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def draw_g(ctx, g, t):
    x, y, rot = g["x"] + g["shiver"] * 3 * math.sin(t * 60), g["y"], g["rot"]
    ex = "none" if g["face"] else g["ex"]
    o = [grumpo(ctx, x, y, GS, ex, 0.0, "up", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)]
    if g["face"]:
        o.append(g_face5(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    o.append(cold_tint(x, y, GR, rot, g["sx"], g["sy"], g["cold"], ctx))
    o.append(icicle_brows(dict(g, x=x), g["cold"] * 0.9))
    return "".join(o)


def draw_n(ctx, n, t):
    x, y, rot = n["x"] + n["shiver"] * 3 * math.sin(t * 60 + 1), n["y"], n["rot"]
    ex = "none" if n["face"] else n["ex"]
    o = [nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"])]
    if n["face"]:
        o.append(n_face5(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    o.append(cold_tint(x, y, NR, rot, n["sx"], n["sy"], n["cold"], ctx))
    return "".join(o)


def char_layer(ctx, b, t, who):
    if who == "g":
        bb = dict(b, x=b["x"] + b["shiver"] * 3 * math.sin(t * 60))
        return draw_g(ctx, b, t) + arms_local(bb, b["hands"], GR, INK, GFILL, 16, 12)
    bb = dict(b, x=b["x"] + b["shiver"] * 3 * math.sin(t * 60 + 1))
    return draw_n(ctx, b, t) + arms_local(bb, b["hands"], NR, NS, NB, 13, 9)


# ---------------------------------------------------------------- floe
TOP_L = [(-216, -28), (-202, -42), (-160, -48), (-112, -44), (-64, -49), (-24, -46), (0, -47)]
CRACK = [(0, -47), (12, -12), (-9, 24), (11, 58), (-6, 94), (4, 124)]
BOT_L = [(4, 124), (-62, 130), (-140, 120), (-192, 92), (-212, 44), (-220, 4)]
TOP_R = [(0, -47), (40, -45), (88, -49), (138, -44), (182, -47), (208, -38), (219, -22)]
BOT_R = [(223, 14), (208, 62), (182, 100), (122, 126), (60, 131), (4, 124)]
HALF_L = TOP_L + CRACK[1:] + BOT_L[1:]
HALF_R = TOP_R + BOT_R + list(reversed(CRACK))[1:-1]
FULL = TOP_L + TOP_R[1:] + BOT_R + BOT_L[1:]


def pts(P):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in P)


def ice_shape(ctx, P, top, F, crack_p=0.0, half=None):
    fx, fy, fr = F
    cid = ctx.uid("ic")
    ctx.defs.append(f'<clipPath id="{cid}"><polygon points="{pts(P)}"/></clipPath>')
    cap = top + [(x, y + 22) for x, y in reversed(top)]
    o = [f'<g transform="translate({fx:.1f} {fy:.1f}) rotate({fr:.2f})">',
         f'<g clip-path="url(#{cid})"><rect x="-240" y="-70" width="480" height="230" fill="#9ad3ef"/>'
         '<rect x="-240" y="-70" width="480" height="100" fill="#c6ebfa"/>'
         '<path d="M-240 60 Q -120 40 0 70 T 240 60 V160 H-240Z" fill="#7cbfe3"/>'
         f'<polygon points="{pts(cap)}" fill="#f8fdff"/>'
         '<path d="M-180 6 l40 26 M-120 -6 l30 40 M60 0 l34 30 M130 -10 l26 44 M-60 70 l50 10 M90 80 l60 -6" stroke="#e8f8ff" stroke-width="7" stroke-linecap="round" opacity="0.9"/>'
         '<ellipse cx="-120" cy="-38" rx="44" ry="6" fill="#ffffff"/><ellipse cx="120" cy="-38" rx="36" ry="5" fill="#ffffff"/>'
         '</g>',
         f'<polygon points="{pts(P)}" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>']
    if crack_p > 0:
        n = len(CRACK) - 1
        L = crack_p * n
        seg_pts = [CRACK[0]]
        for i in range(n):
            if L >= i + 1:
                seg_pts.append(CRACK[i + 1])
            elif L > i:
                q = L - i
                seg_pts.append((lerp(CRACK[i][0], CRACK[i + 1][0], q), lerp(CRACK[i][1], CRACK[i + 1][1], q)))
                break
        sp = " ".join(f"{x:.1f},{y:.1f}" for x, y in seg_pts)
        o.append(f'<polyline points="{sp}" fill="none" stroke="{OL}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>'
                 f'<polyline points="{sp}" fill="none" stroke="#5aa0c8" stroke-width="3" stroke-linejoin="round" transform="translate(3 0)"/>')
        # small side branches
        if crack_p > 0.4:
            o.append(f'<path d="M12 -12 l26 -10 M-9 24 l-30 6" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def floe_svg(ctx, t):
    if t < T_SPLIT:
        cp = eio(seg(t, T_CRACK0, T_CRACK1))
        return ice_shape(ctx, FULL, TOP_L + TOP_R[1:], floe_full(t), cp)
    return ice_shape(ctx, HALF_L, TOP_L, floe_L(t)) + ice_shape(ctx, HALF_R, TOP_R, floe_R(t))


# ---------------------------------------------------------------- world
EXTRA_DEFS = (
    '<linearGradient id="psky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fb4ea"/><stop offset="0.6" stop-color="#bfe2fb"/><stop offset="1" stop-color="#ffe9e0"/></linearGradient>'
    '<linearGradient id="seab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fd8f2"/><stop offset="1" stop-color="#4aa6db"/></linearGradient>'
    '<linearGradient id="deep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5cbbe8"/><stop offset="0.5" stop-color="#3487c6"/><stop offset="1" stop-color="#1e5a98"/></linearGradient>'
    '<linearGradient id="front" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3aa0dc" stop-opacity="0.40"/><stop offset="1" stop-color="#1a4f8e" stop-opacity="0.55"/></linearGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#0a2a5a" stop-opacity="0"/><stop offset="1" stop-color="#0a2a5a" stop-opacity="0.26"/></radialGradient>'
    '<radialGradient id="psun" cx="0.5" cy="0.5" r="0.5"><stop offset="0.25" stop-color="#fff8ea" stop-opacity="1"/><stop offset="0.5" stop-color="#ffe4c8" stop-opacity="0.45"/><stop offset="1" stop-color="#ffe4c8" stop-opacity="0"/></radialGradient>'
)


def berg(x, y, w, h, s=1.0, far=True):
    c1, c2 = ("#eaf6fd", "#b9dcef") if far else ("#f6fcff", "#a8d6ee")
    ow = 3 if far else 5
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M{-w} 0 L{-w*0.7:.0f} {-h*0.55:.0f} L{-w*0.35:.0f} {-h*0.7:.0f} L{-w*0.05:.0f} {-h} L{w*0.3:.0f} {-h*0.62:.0f} L{w*0.62:.0f} {-h*0.5:.0f} L{w} 0Z" fill="{c1}" stroke="{OL}" stroke-width="{ow}" stroke-linejoin="round" stroke-opacity="0.55"/>'
            f'<path d="M{-w*0.05:.0f} {-h} L{w*0.3:.0f} {-h*0.62:.0f} L{w*0.62:.0f} {-h*0.5:.0f} L{w} 0 L{w*0.1:.0f} 0Z" fill="{c2}"/>'
            f'<path d="M{-w} 0 L{-w*0.7:.0f} {-h*0.55:.0f} L{-w*0.35:.0f} {-h*0.7:.0f} L{-w*0.05:.0f} {-h} L{w*0.3:.0f} {-h*0.62:.0f} L{w*0.62:.0f} {-h*0.5:.0f} L{w} 0" fill="none" stroke="{OL}" stroke-width="{ow}" stroke-linejoin="round" stroke-opacity="0.55"/></g>')


def chunk(x, y, w, t, ph):
    yy = y + 3 * math.sin(t * 2 + ph)
    return (f'<g transform="translate({x:.1f} {yy:.1f}) rotate({2*math.sin(t*1.5+ph):.1f})">'
            f'<path d="M{-w} 0 L{-w*0.8:.0f} -14 L{-w*0.2:.0f} -18 L{w*0.6:.0f} -15 L{w} 0 L{w*0.8:.0f} 8 L{-w*0.7:.0f} 8Z" fill="#f4fbff" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M{-w*0.7:.0f} 2 H{w*0.8:.0f}" stroke="#a9d8ef" stroke-width="5"/></g>')


def fish(x, y, s, col, flip=1, t=0.0):
    w = 6 * math.sin(t * 12)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s*flip:.2f} {s:.2f})">'
            f'<path d="M-30 0 Q 0 -22 26 0 Q 0 22 -30 0Z" fill="{col}" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M-28 0 L-50 {-14+w:.1f} L-48 {14+w:.1f}Z" fill="{col}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<circle cx="12" cy="-4" r="4" fill="{OL}"/><circle cx="13" cy="-5" r="1.4" fill="#fff"/></g>')


def seaweed(x, y, h, t, ph):
    pts_ = []
    for k in range(9):
        q = k / 8
        pts_.append(f"{x + 16*math.sin(t*1.6 + ph + q*4)*q:.1f},{y - h*q:.1f}")
    pl = " ".join(pts_)
    return (f'<polyline points="{pl}" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#3aa46a" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')


def world_back(ctx, t):
    o = [f'<rect x="-700" y="-1400" width="2500" height="{HOR+1400}" fill="url(#psky)"/>',
         f'<circle cx="840" cy="{HOR-150}" r="230" fill="url(#psun)"/><circle cx="840" cy="{HOR-150}" r="62" fill="#fffaf0"/>',
         cloud(220 + 6 * t, 700, 1.0), cloud(980 - 4 * t, 880, 0.75), cloud(-200 + 5 * t, 980, 0.7), cloud(560, 320, 0.9)]
    # distant snowy range + bergs on the horizon
    o.append(f'<path d="M-700 {HOR} L-300 {HOR-120} L-120 {HOR-60} L80 {HOR-150} L260 {HOR-70} L430 {HOR-110} L620 {HOR-40} '
             f'L1260 {HOR-40} L1420 {HOR-130} L1600 {HOR-60} L1800 {HOR} Z" fill="#d7ecf8" opacity="0.9"/>')
    o.append(berg(180, HOR + 4, 110, 120, 1.0))
    o.append(berg(990, HOR + 4, 150, 170, 1.0))
    o.append(berg(1300, HOR + 4, 80, 90, 1.0))
    o.append(berg(-180, HOR + 4, 130, 100, 1.0))
    o.append(f'<rect x="-700" y="{HOR}" width="2500" height="{WL-HOR+40}" fill="url(#seab)"/>')
    for k in range(5):
        yy = HOR + 22 + k * 22
        o.append(f'<path d="M{-600 + (k*130 + t*20) % 260} {yy} ' + " ".join(f"q 40 -6 80 0" for _ in range(30)) + '" fill="none" stroke="#e8f7ff" stroke-width="3" opacity="0.5"/>')
    o.append(chunk(60, HOR + 60, 40, t, 0.3))
    o.append(chunk(1010, HOR + 80, 52, t, 1.1))
    o.append(chunk(-120, HOR + 95, 36, t, 2.2))
    o.append(chunk(1240, HOR + 50, 30, t, 0.8))
    # underwater cross-section
    o.append(f'<rect x="-700" y="{WL}" width="2500" height="1400" fill="url(#deep)"/>')
    for k, x in enumerate((60, 330, 640, 930, 1200)):
        sw = 18 * math.sin(t * 0.8 + k)
        o.append(f'<path d="M{x-40:.0f} {WL} L{x+40:.0f} {WL} L{x+170+sw:.0f} {WL+700} L{x+60+sw:.0f} {WL+700}Z" fill="#ffffff" opacity="0.07"/>')
    # seabed
    SB = 2035
    o.append(f'<path d="M-700 {SB} Q -300 {SB-40} 100 {SB-10} T 900 {SB-20} T 1800 {SB} V {SB+800} H -700Z" fill="#c9b48a" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M-700 {SB+40} Q -300 {SB+10} 100 {SB+30} T 900 {SB+20} T 1800 {SB+40} V {SB+800} H -700Z" fill="#b29c74"/>')
    for (x, y, rx, ry) in [(130, SB + 2, 46, 24), (820, SB - 6, 60, 30), (1120, SB + 4, 34, 18), (470, SB + 10, 28, 14)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d97a8" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#b9c2cf"/>')
    for k, (x, h) in enumerate([(70, 150), (100, 110), (880, 170), (910, 120), (600, 90), (1180, 140)]):
        o.append(seaweed(x, SB + 4, h, t, k * 1.3))
    o.append(f'<g transform="translate(350 {SB+6}) rotate(12)"><path d="M0 -26 L8 -8 L27 -8 L12 4 L18 23 L0 12 L-18 23 L-12 4 L-27 -8 L-8 -8Z" fill="#ff8a5a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')
    # background fish
    fx1 = -100 + ((t * 70) % 1400)
    o.append(fish(fx1, 1870 + 10 * math.sin(t * 2), 0.9, "#ffb84a", 1, t))
    o.append(fish(fx1 - 70, 1905 + 10 * math.sin(t * 2 + 1), 0.7, "#ffb84a", 1, t + 0.3))
    fx2 = 1250 - ((t * 55) % 1500)
    o.append(fish(fx2, 1690 + 12 * math.sin(t * 1.7), 0.8, "#ff7aa8", -1, t))
    # ambient bubbles
    rnd = random.Random(73)
    for k in range(14):
        bx = rnd.uniform(-100, 1200)
        sp = rnd.uniform(60, 120)
        ph = rnd.uniform(0, 10)
        by = 2050 - ((t * sp + ph * 50) % 520)
        o.append(f'<circle cx="{bx + 6*math.sin(t*3+k):.0f}" cy="{by:.0f}" r="{rnd.uniform(4, 9):.1f}" fill="none" stroke="#dff6ff" stroke-width="3" opacity="0.5"/>')
    return "".join(o)


def water_front(t):
    wave = " ".join(f"L{x} {WL + 6*math.sin(x/55 + t*3.2):.1f}" for x in range(-700, 1801, 20))
    return (f'<path d="M-700 2800 L-700 {WL} {wave} L1800 2800Z" fill="url(#front)"/>'
            f'<path d="M-700 {WL} {wave}" fill="none" stroke="#f2fbff" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M-700 {WL+18} ' + " ".join(f"L{x} {WL + 18 + 4*math.sin(x/55 + t*3.2 + 1):.1f}" for x in range(-700, 1801, 20)) +
            '" fill="none" stroke="#8fdcfa" stroke-width="4" opacity="0.6"/>')


def ripple(x, p, w=1.0):
    if p <= 0 or p >= 1:
        return ""
    r = 40 + 200 * eout(p) * w
    return (f'<ellipse cx="{x:.1f}" cy="{WL+4}" rx="{r:.1f}" ry="{r*0.14:.1f}" fill="none" stroke="#ffffff" stroke-width="{6*(1-p)+1:.1f}" opacity="{0.9*(1-p):.2f}"/>')


def crown(x, p, s=1.0):
    """water splash crown at the surface."""
    if p <= 0 or p >= 1:
        return ""
    h = 170 * s * math.sin(math.pi * min(1, p * 1.3))
    w = 90 * s * (0.6 + p)
    o = [f'<g opacity="{1 - p*0.7:.2f}">']
    for k, (dx, hh) in enumerate([(-1, 0.7), (-0.5, 1.0), (0, 0.85), (0.5, 1.0), (1, 0.7)]):
        tx = x + dx * w
        o.append(f'<path d="M{x + dx*w*0.4:.1f} {WL} Q {tx:.1f} {WL - h*hh*0.6:.1f} {tx + dx*20:.1f} {WL - h*hh:.1f} Q {tx + dx*6 + 14:.1f} {WL - h*hh*0.5:.1f} {x + dx*w*0.4 + 22:.1f} {WL}Z" fill="#bfeaff" stroke="#2b6fa8" stroke-width="4" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def bubbles_from(x, y, p, n=6, seed=1, rise=260):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        q = cl(p * 1.4 - k * 0.07)
        if q <= 0 or q >= 1:
            continue
        bx = x + rnd.uniform(-30, 30) + 10 * math.sin(q * 12 + k)
        by = y - rise * q
        r = rnd.uniform(6, 14)
        o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{r:.1f}" fill="#e8f9ff" fill-opacity="0.35" stroke="#ffffff" stroke-width="3" opacity="{1-q*0.6:.2f}"/>')
    return "".join(o)


def snow(t):
    rnd = random.Random(31)
    o = []
    for k in range(46):
        x0 = rnd.uniform(-200, 1300)
        sp = rnd.uniform(50, 110)
        y = -300 + ((t * sp + rnd.uniform(0, 1700)) % 1800)
        x = x0 + 30 * math.sin(t * 0.9 + k)
        if y > WL - 4:
            continue
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(4, 8):.1f}" fill="#ffffff" opacity="0.85"/>')
    return "".join(o)


def spout(x, y, p, ang=-90, L=220):
    """water stream from a mouth."""
    if p <= 0 or p >= 1:
        return ""
    o = []
    a = math.radians(ang)
    for k in range(10):
        q = cl(p * 1.6 - k * 0.06)
        if q <= 0 or q >= 1:
            continue
        d = L * q
        px = x + d * math.cos(a)
        py = y + d * math.sin(a) + 500 * q * q
        o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{12 - 6*q:.1f}" fill="#9fe2ff" stroke="#2b6fa8" stroke-width="3" opacity="{1-q*0.5:.2f}"/>')
    return "".join(o)


def drop_shadow_on_floe(t):
    if not (6.6 <= t < T_GCRASH):
        return ""
    p = seg(t, 6.6, T_GCRASH)
    x, y, r = onF(floe_full(t), -112, -46)
    return f'<ellipse cx="{x:.1f}" cy="{y+4:.1f}" rx="{30 + 100*p:.1f}" ry="{6 + 12*p:.1f}" fill="#1a1028" opacity="{0.15 + 0.3*p:.2f}"/>'


# ================================================================ camera
CAMKEYS = [
    (0.0, (540, 1220, 1.30)),
    (1.0, (540, 1215, 1.34)),
    (1.85, (540, 1200, 1.42)),
    (2.35, (560, 1190, 1.40)),
    (3.2, (600, 1200, 1.30)),
    (3.9, (600, 1200, 1.32)),
    (4.9, (590, 1190, 1.40)),
    (5.55, (580, 1180, 1.36)),
    (5.9, (520, 1110, 1.26)),
    (6.4, (560, 1170, 1.42)),
    (7.0, (540, 1140, 1.30)),
    (7.4, (540, 1180, 1.34)),
    (8.1, (540, 1210, 1.50)),
    (8.7, (545, 1190, 1.36)),
    (9.7, (530, 1190, 1.38)),
    (11.3, (460, 1270, 1.42)),
    (12.1, (520, 1420, 1.30)),
    (13.25, (650, 1420, 1.30)),
    (13.7, (710, 1200, 1.32)),
    (14.3, (720, 1180, 1.36)),
    (15.4, (725, 1170, 1.42)),
    (DUR, (830, 1180, 1.36)),
]


def shakes():
    return [(T_GRAB, 5, 0.2), (T_BUMP, 8, 0.25), (T_NSPL, 7, 0.25), (T_SLAM, 12, 0.3), (T_GCRASH, 18, 0.45),
            (T_SPLIT, 9, 0.3), (T_LIFT1, 6, 0.2)]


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
    g = g_state(t)
    n = n_state(t)
    L = [world_back(ctx, t)]
    # characters that are fully under the surface go behind the floe
    chars = [("g", g), ("n", n)]
    L.append(floe_svg(ctx, t))
    L.append(drop_shadow_on_floe(t))
    # draw order: the one higher on screen first; flying Grumpo last
    order = sorted(chars, key=lambda wb: (0 if wb[0] == "n" else 1) if T_LAUNCH <= t < T_GCRASH else wb[1]["y"])
    if t >= T_LIFT0:
        order = [("n", n), ("g", g)]
    for who, b in order:
        L.append(char_layer(ctx, b, t, who))
    # Grumpo holding the floe above his head: floe in front of his hands looks wrong; redraw half over head
    L.append(water_front(t))

    FX = []
    # ripples around swimmers / floe
    if t < T_CLIMB1:
        FX.append(ripple(g["x"], (t * 1.6) % 1, 0.7))
        FX.append(ripple(n["x"], (t * 1.6 + 0.5) % 1, 0.6))
    FX.append(ripple(FX0 if t < T_SPLIT else floe_R(t)[0] + 110, (t * 0.7) % 1, 1.4))
    if t < T_GRAB:
        FX.append(droplets(g["x"] + 80, WL - 10, (t * 3) % 1, 6, 0.6, 2, (200, 330), (200, 400)))
        FX.append(droplets(n["x"] - 80, WL - 10, (t * 3 + 0.5) % 1, 6, 0.6, 4, (210, 340), (200, 400)))
    if T_SEE <= t < T_SEE + 0.45:
        FX.append(symbol(g["x"], g["y"] - 175, "!", seg(t, T_SEE, T_SEE + 0.45)))
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, T_SEE + 0.03, T_SEE + 0.48)))
    if T_GRAB <= t < T_GRAB + 0.4:
        FX.append(droplets(325, WL - 30, seg(t, T_GRAB, T_GRAB + 0.4), 8, 0.7, 5, (200, 300), (250, 500)))
        FX.append(droplets(755, WL - 30, seg(t, T_GRAB, T_GRAB + 0.4), 8, 0.7, 6, (240, 340), (250, 500)))
    if T_ZAP0 <= t < T_ZAP1:
        op = seg(t, T_ZAP0, T_ZAP0 + 0.1) * (1 - seg(t, T_ZAP1 - 0.1, T_ZAP1))
        FX.append(zap(g["x"] + 70, n["x"] - 60, (g["y"] + n["y"]) / 2 - 10, t, op))
    if T_CLIMB1 - 0.1 <= t < T_CLIMB1 + 0.6:
        FX.append(droplets(g["x"], g["y"] + 90, seg(t, T_CLIMB1 - 0.1, T_CLIMB1 + 0.6), 8, 0.6, 9, (60, 120), (60, 160)))
        FX.append(droplets(n["x"], n["y"] + 80, seg(t, T_CLIMB1 - 0.1, T_CLIMB1 + 0.6), 6, 0.5, 10, (60, 120), (60, 160)))
    if T_BUMP <= t < T_BUMP + 0.35:
        FX.append(impact((g["x"] + n["x"]) / 2 + 40, g["y"], seg(t, T_BUMP, T_BUMP + 0.35)))
    if T_OVER <= t < T_TEET1:
        FX.append(sweat(g["x"] - 110, g["y"] - 90, ((t - T_OVER) * 2.5) % 1))
    if T_NSPL <= t < T_NSPL + 0.8:
        p = seg(t, T_NSPL, T_NSPL + 0.8)
        FX.append(crown(885, p, 1.1))
        FX.append(droplets(885, WL - 20, p, 18, 1.0, 12))
        FX.append(ripple(885, p, 1.2))
    if T_NSPL <= t < T_NUP + 0.2:
        FX.append(bubbles_from(885, WL + 150, seg(t, T_NSPL, T_NUP + 0.2), 7, 13, 180))
    if T_SPIT <= t < T_SPIT + 0.6:
        FX.append(spout(n["x"] - 10, n["y"] - 2, seg(t, T_SPIT, T_SPIT + 0.6), -100, 260))
    if T_IDEA <= t < T_IDEA + 0.45:
        FX.append(symbol(n["x"], n["y"] - 160, "!", seg(t, T_IDEA, T_IDEA + 0.45)))
    if T_PEEK <= t < T_PEEK + 0.4:
        FX.append(symbol(g["x"] + 40, g["y"] - 170, "?", seg(t, T_PEEK, T_PEEK + 0.4), "#2a6ad6"))
    if T_SLAM <= t < T_SLAM + 0.4:
        FX.append(impact(n["x"], n["y"] + 100, seg(t, T_SLAM, T_SLAM + 0.4)))
        fe = onF(floe_full(T_SLAM), 215, 0)
        FX.append(crown(fe[0], seg(t, T_SLAM, T_SLAM + 0.6), 0.7))
    if T_LAUNCH <= t < T_LAUNCH + 0.5:
        FX.append(speed_lines(g["x"], g["y"] + 60, -95, 1 - seg(t, T_LAUNCH, T_LAUNCH + 0.5)))
    if T_NHOP1 <= t < T_WHISTLE:
        FX.append(heart(n["x"] + 90, n["y"] - 120, seg(t, T_NHOP1, T_NHOP1 + 0.6), 1.0))
    if T_WHISTLE <= t < T_WHISTLE + 0.45:
        FX.append(symbol(n["x"], n["y"] - 160, "?", seg(t, T_WHISTLE, T_WHISTLE + 0.45), "#2a6ad6"))
    if T_WHISTLE + 0.2 <= t < T_GCRASH:
        FX.append(sweat(n["x"] + 85, n["y"] - 70, ((t - T_WHISTLE) * 3) % 1))
    if 6.85 <= t < T_GCRASH:
        FX.append(speed_lines(g["x"], g["y"] - 120, 85, 1.0))
    if T_GCRASH <= t < T_GCRASH + 1.0:
        p = seg(t, T_GCRASH, T_GCRASH + 1.0)
        FX.append(impact(g["x"], g["y"] + 90, seg(t, T_GCRASH, T_GCRASH + 0.4)))
        FX.append(crown(FX0 - 235, p, 1.0))
        FX.append(crown(FX0 + 235, p, 0.9))
        FX.append(droplets(FX0 - 200, WL - 30, p, 14, 1.0, 21, (190, 300)))
        FX.append(droplets(FX0 + 200, WL - 30, p, 14, 1.0, 22, (240, 350)))
        FX.append(ripple(FX0, p, 2.0))
    if T_GCRASH + 0.1 <= t < 7.9:
        FX.append(stars_ring(g["x"], g["y"] - 130, t, 80))
    if T_SPLIT <= t < T_SPLIT + 0.6:
        p = seg(t, T_SPLIT, T_SPLIT + 0.6)
        FX.append(impact(FX0, WL - 30, seg(t, T_SPLIT, T_SPLIT + 0.3), "#e8f8ff"))
        FX.append(droplets(FX0, WL - 20, p, 12, 0.8, 31, (230, 310), (300, 600)))
        FX.append(symbol(g["x"], g["y"] - 175, "!", p))
        FX.append(symbol(n["x"], n["y"] - 165, "!", cl(p + 0.03)))
    if T_HAPPY <= t < T_HAPPY + 0.9:
        FX.append(heart(n["x"] + 80, n["y"] - 130, seg(t, T_HAPPY, T_HAPPY + 0.9), 1.1))
    if T_SINK0 + 0.3 <= t < T_UNDER:
        FX.append(bubbles_from(g["x"] - 140, WL + 20, ((t - T_SINK0) * 1.3) % 1, 4, int(t * 1.3), 60))
    if T_NOTICE <= t < T_NOTICE + 0.45:
        FX.append(symbol(g["x"], g["y"] - 175, "!", seg(t, T_NOTICE, T_NOTICE + 0.45)))
    if T_NOTICE <= t < T_EYES:
        FX.append(sweat(g["x"] + 120, g["y"] - 90, ((t - T_NOTICE) * 2.5) % 1))
    if T_EYES <= t < T_UNDER + 0.5:
        FX.append(bubbles_from(g["x"], WL + 10, seg(t, T_EYES, T_UNDER + 0.5), 9, 41, 80))
    if T_UNDER <= t < T_LIFT0:
        FX.append(bubbles_from(g["x"] + 20, g["y"] + 40, ((t - T_UNDER) * 1.5) % 1, 3, 50 + int((t - T_UNDER) * 1.5), 240))
    if T_UWIDEA <= t < T_UWIDEA + 0.45:
        FX.append(symbol(g["x"], g["y"] - 175, "!", seg(t, T_UWIDEA, T_UWIDEA + 0.45)))
    if T_LIFT1 - 0.1 <= t < T_LIFT1 + 0.6:
        p = seg(t, T_LIFT1 - 0.1, T_LIFT1 + 0.6)
        FX.append(crown(g["x"], p, 1.0))
        FX.append(droplets(g["x"], WL - 30, p, 16, 1.0, 61))
    if T_LIFT0 + 0.15 <= t < T_LIFT0 + 0.6:
        FX.append(symbol(n["x"], n["y"] - 160, "!", seg(t, T_LIFT0 + 0.15, T_LIFT0 + 0.6)))
    if T_LIFT1 + 0.05 <= t < 14.0:
        FX.append(droplets(g["x"] - 30, g["y"] + 70, seg(t, T_LIFT1 + 0.05, 14.0), 8, 0.7, 63, (180, 260), (200, 380)))
        FX.append(droplets(g["x"] + 30, g["y"] + 70, seg(t, T_LIFT1 + 0.05, 14.0), 8, 0.7, 64, (280, 360), (200, 380)))
    if T_LIFT1 <= t < 14.3:
        FX.append(bubbles_from(g["x"], g["y"] + 60, ((t - T_LIFT1) * 2.2) % 1, 4, 70 + int((t - T_LIFT1) * 2.2), 90))
    if T_ROCK0 <= t < T_ROCK1:
        FX.append(ripple(g["x"], ((t - T_ROCK0) * 1.4) % 1, 0.9))
    if T_COOL <= t < T_COOL + 0.3:
        FX.append(glint(n["x"] + 30, n["y"] - 20, seg(t, T_COOL, T_COOL + 0.3), 1.0))
    if T_COOL + 0.2 <= t < T_COOL + 1.1:
        FX.append(heart(n["x"] - 90, n["y"] - 120, seg(t, T_COOL + 0.2, T_COOL + 1.1), 1.0))
    if t >= T_PADDLE:
        k = t - T_PADDLE
        FX.append(ripple(g["x"] - 60, (k * 1.8) % 1, 0.8))
        FX.append(ripple(g["x"] - 160, (k * 1.8 + 0.5) % 1, 0.6))
    if T_WINK <= t < T_WINK + 0.35:
        FX.append(glint(n["x"] + 40, n["y"] - 30, seg(t, T_WINK, T_WINK + 0.35), 0.8))
    L.extend(FX)
    L.append(snow(t))
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#bfe2fb"/>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Tiny iceberg,", "ROOM FOR ONLY 1"))


# ================================================================ sound
def build_sfx():
    for k in range(int(DUR / 1.2) + 1):
        sfx(k * 1.2, "wind", 0.12, 0.7 + 0.05 * (k % 3))
    for k in range(int(DUR / 2.6) + 1):
        sfx(k * 2.6, "surf", 0.10, 1.1)
    sfx(0.0, "chatter", 0.7, 1.0); sfx(0.05, "chatter", 0.6, 1.5)
    for k in range(6):
        sfx(0.02 + k * 0.17, "splash_small", 0.35, 1.3 + 0.1 * (k % 2))
        sfx(0.1 + k * 0.17, "splash_small", 0.3, 1.7)
    sfx(T_SEE, "gasp", 0.55, 0.9); sfx(T_SEE + 0.03, "gasp", 0.45, 1.7)
    sfx(T_SEE + 0.2, "zoom", 0.4, 1.3)
    sfx(T_GRAB, "thunk", 0.8, 0.9); sfx(T_GRAB + 0.02, "thunk", 0.6, 1.4); sfx(T_GRAB, "splash_small", 0.6, 1.0)
    sfx(T_ZAP0, "zap", 0.6, 1.0); sfx(T_ZAP0 + 0.3, "growl", 0.5, 1.0)
    sfx(T_CLIMB0, "strain", 0.5, 1.0); sfx(T_CLIMB0 + 0.05, "strain", 0.4, 1.7)
    sfx(T_CLIMB1, "thud", 0.6, 1.1); sfx(T_CLIMB1 + 0.03, "squish", 0.4, 1.5); sfx(T_CLIMB1 + 0.1, "drip", 0.4, 1.2)
    sfx(T_CLIMB1 + 0.2, "creak", 0.35, 1.4)
    sfx(T_LUNGE, "whoosh", 0.6, 0.9)
    sfx(T_BUMP, "boing", 0.9, 0.85); sfx(T_BUMP + 0.02, "rubber_bump", 0.7, 0.9)
    sfx(T_BUMP + 0.05, "yelp", 0.5, 1.8)
    sfx(T_BUMP + 0.1, "slide_up", 0.4, 1.5)
    sfx(T_OVER, "creak", 0.6, 1.0); sfx(T_OVER + 0.05, "gasp", 0.5, 0.9)
    for k in range(4):
        sfx(T_OVER + 0.1 + k * 0.14, "whoosh", 0.3, 1.6 + 0.1 * k)
    sfx(T_NSPL, "splash", 0.9, 1.1); sfx(T_NSPL + 0.05, "bubbles", 0.4, 1.3)
    sfx(T_TEET1 + 0.05, "hop", 0.4, 0.9); sfx(T_BACK, "thud", 0.4, 1.2)
    sfx(T_BACK + 0.05, "creak", 0.4, 1.2)
    sfx(T_SIT, "thud", 0.6, 0.9); sfx(T_SIT + 0.1, "ahh", 0.45, 0.8)
    sfx(T_NUP, "splash_small", 0.6, 1.2); sfx(T_NUP + 0.02, "gasp", 0.5, 1.7)
    sfx(T_SPIT, "squirt", 0.7, 1.2); sfx(T_SPIT + 0.1, "pour", 0.3, 1.6)
    sfx(T_SPIT + 0.35, "chatter", 0.5, 1.6)
    sfx(T_IDEA, "alert", 0.5, 1.6)
    for k in range(4):
        sfx(T_NSWIM + k * 0.08, "splash_small", 0.3, 1.8)
    sfx(T_NCLIMB0, "strain", 0.4, 1.8); sfx(T_NCLIMB1, "thud", 0.4, 1.5); sfx(T_NCLIMB1 + 0.05, "creak", 0.3, 1.6)
    sfx(T_PEEK, "blip", 0.4, 0.9)
    sfx(T_CROUCH, "stretch", 0.4, 1.6)
    sfx(T_NJUMP, "sproing", 0.6, 1.5); sfx(T_NJUMP + 0.02, "whoosh", 0.5, 1.3)
    sfx(T_NJUMP + 0.1, "gasp", 0.5, 0.85)
    sfx(T_SLAM, "thunk", 1.0, 0.9); sfx(T_SLAM + 0.01, "boing", 0.8, 0.7); sfx(T_SLAM + 0.02, "splash_small", 0.6, 0.9)
    sfx(T_LAUNCH, "launch", 0.8, 0.9); sfx(T_LAUNCH + 0.05, "yelp", 0.8, 0.85)
    sfx(T_LAUNCH + 0.1, "slide_up", 0.6, 0.8)
    sfx(T_SLAM + 0.2, "laugh", 0.5, 1.7)
    sfx(T_NHOP0, "hop", 0.4, 1.5); sfx(T_NHOP1, "hop", 0.4, 1.6)
    for k in range(3):
        sfx(T_NHOP1 + 0.05 + k * 0.17, "squeak", 0.35, 1.6 + 0.1 * k)
    sfx(T_NHOP1 + 0.1, "cheer", 0.25, 1.6)
    sfx(T_WHISTLE - 0.2, "fall_whistle", 0.8, 1.0)
    sfx(T_WHISTLE + 0.05, "blip", 0.4, 1.6); sfx(T_WHISTLE + 0.2, "gasp", 0.55, 1.7)
    sfx(T_GCRASH, "thud", 1.0, 0.6); sfx(T_GCRASH, "blast", 0.45, 0.7); sfx(T_GCRASH + 0.02, "splash", 0.9, 0.85)
    sfx(T_GCRASH + 0.04, "wave", 0.35, 1.2)
    sfx(T_GCRASH + 0.06, "pop", 0.6, 1.4); sfx(T_GCRASH + 0.08, "yelp", 0.5, 1.9)
    sfx(T_GCRASH + 0.15, "tweet", 0.35, 1.2)
    sfx(T_NLAND, "thud", 0.5, 1.5)
    sfx(T_CRACK0, "ice_crack", 0.8, 1.2)
    sfx(T_CRACK0 + 0.4, "creak", 0.6, 0.8); sfx(T_CRACK0 + 0.7, "creak", 0.5, 0.95)
    sfx(7.95, "gulp", 0.5, 0.9); sfx(8.05, "gulp", 0.4, 1.6)
    sfx(T_SPLIT, "slab_crack", 1.0, 1.1); sfx(T_SPLIT + 0.02, "ice_crack", 0.7, 0.8); sfx(T_SPLIT + 0.05, "splash_small", 0.6, 1.0)
    sfx(T_SPLIT + 0.08, "gasp", 0.5, 0.9); sfx(T_SPLIT + 0.1, "gasp", 0.4, 1.7)
    sfx(T_HAPPY, "laugh", 0.6, 0.9); sfx(T_HAPPY + 0.05, "hop", 0.4, 1.6); sfx(T_HAPPY + 0.1, "ding", 0.3, 1.4)
    sfx(T_HAPPY + 0.35, "thud", 0.3, 1.6)
    sfx(T_SINK0 + 0.1, "creak", 0.4, 0.7)
    for k in range(5):
        sfx(T_SINK0 + 0.4 + k * 0.33, "bubbles", 0.25 + 0.05 * k, 0.9 - 0.04 * k)
    sfx(T_NOTICE, "alert", 0.5, 0.9); sfx(T_NOTICE + 0.03, "gasp", 0.6, 0.85)
    for k in range(6):
        sfx(T_NOTICE + 0.15 + k * 0.15, "splash_small", 0.4, 1.1 + 0.1 * (k % 2))
    sfx(T_NOTICE + 0.15, "gasp", 0.45, 1.7)
    sfx(T_EYES, "blip_down", 0.4, 0.8); sfx(T_EYES + 0.3, "glug", 0.7, 0.9); sfx(T_UNDER - 0.1, "glug", 0.6, 1.1)
    sfx(T_UNDER, "bubbles", 0.6, 0.8)
    sfx(T_UNDER + 0.3, "mff", 0.45, 0.8)
    sfx(T_UWIDEA, "alert", 0.4, 1.0)
    sfx(12.8, "glug", 0.3, 1.4)
    for k in range(5):
        sfx(T_SWIM0 + k * 0.14, "bubbles", 0.2, 1.4 + 0.1 * (k % 2))
    sfx(12.7, "innocent_whistle", 0.4, 1.0)
    sfx(T_LIFT0, "strain", 0.6, 0.9); sfx(T_LIFT0 + 0.05, "whoosh", 0.4, 0.9)
    sfx(T_LIFT1, "splash", 0.8, 1.0); sfx(T_LIFT0 + 0.15, "gasp", 0.5, 1.8)
    sfx(T_LIFT1 + 0.05, "blow", 0.6, 0.9); sfx(T_LIFT1 + 0.1, "inhale", 0.5, 0.8)
    sfx(13.95, "grumble", 0.5, 1.0)
    for k in range(6):
        tk = T_ROCK0 + 0.05 + k * (1 / 2.8)
        sfx(tk, "splash_small", 0.4, 1.0 + 0.08 * (k % 2))
        sfx(tk + 0.02, "creak", 0.25, 1.3)
    sfx(T_ROCK0 + 0.1, "strain", 0.5, 0.9); sfx(T_ROCK0 + 0.7, "strain", 0.4, 0.95)
    sfx(T_ROCK0 + 0.2, "laugh", 0.45, 1.75); sfx(T_ROCK0 + 0.75, "cheer", 0.3, 1.7)
    sfx(T_ROCK1 - 0.05, "mff", 0.5, 0.8)
    sfx(T_COOL, "cool", 0.8, 1.0); sfx(T_COOL + 0.05, "ahh", 0.4, 1.8)
    sfx(T_POINT, "whoosh", 0.4, 1.5); sfx(T_POINT + 0.05, "squeak", 0.4, 1.5)
    sfx(T_PADDLE - 0.05, "grumble", 0.6, 0.85)
    for k in range(int((DUR - T_PADDLE) / 0.32) + 1):
        sfx(T_PADDLE + k * 0.32, "splash_small", 0.3, 1.2 + 0.1 * (k % 2))
    sfx(T_WINK, "ding", 0.5, 1.5); sfx(T_WINK + 0.05, "kiss", 0.3, 1.4)
