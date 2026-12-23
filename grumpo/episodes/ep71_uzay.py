"""Grumpo & Nibbo — Episode 71: The LAST Space Snack in Zero Gravity (space station module, 60 fps).

Cross-section of a space-station module (round window with Earth, handrails, food locker, control panel,
floating goldfish in a water sphere). 1 thing, 2 people: the last food pouch (strawberry pudding) floats out of
the locker. Structure P (new): physics backfires - every move gets an equal and opposite reaction.
  - Both push off the walls, grab the pouch in mid-air -> the tug just spins them like a pinwheel.
  - Grumpo snatches it and shoves Nibbo: both fly apart and hit opposite walls (Nibbo splats flat, peels off).
  - Grumpo opens it and squeezes - nothing; squeezes harder - the bottom bursts and the pouch turns into a rocket:
    he pinballs around the module (floor, wall) leaving a trail of floating pudding balls.
  - Nibbo happily floats through the trail eating the balls one by one. Grumpo, stuck in mid-air, swims
    frantically without moving; throws the empty pouch to push himself - it boomerangs off the wall onto his head.
  - He blows hard to fly to the last big pudding ball - his face bumps it away, it bonks Nibbo's forehead,
    and ricochets into the goldfish's water sphere. The goldfish eats it (third party wins), burps a bubble that
    pops on Grumpo's face. Nibbo giggles, Grumpo glares.
Hook: "Zero gravity battle:" / "LAST SPACE SNACK". No counter.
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


# ================================================================ layout
LW, RW = 120.0, 960.0          # inner side walls
CEIL, FLOOR = 880.0, 1835.0
WIN = (560.0, 1100.0, 92.0)   # round window
LOCK = (540.0, 1700.0)         # food locker
FISH0 = (300.0, 1165.0)        # floating water sphere with goldfish
FR = 78.0

# ---- timeline
T_OPEN, T_UP1 = 0.05, 0.9
T_CROUCH, T_PUSH, T_MEET = 0.95, 1.15, 1.45
T_SPIN0, T_SPIN1 = 1.5, 3.0
T_SNATCH, T_SHOVE, T_WALL = 3.05, 3.2, 3.6
T_CAP0, T_CAP = 4.05, 4.35
T_SQ1, T_SQ1E, T_SQ2, T_BURST = 4.5, 4.85, 4.95, 5.45
T_FLOOR, T_RWALL, T_TOP, T_SLOW, T_STOP = 5.75, 6.05, 6.3, 6.6, 7.1
T_BIG = 6.55
T_NPEEL0, T_NPEEL1, T_NDRIFT = 4.6, 5.0, 5.4
T_DUCK0, T_DUCK1 = 5.62, 6.15
T_NSEE, T_NPUSH = 6.2, 6.45
EATS = [6.9, 7.45, 8.0]
T_NAPP = 10.45
T_NSPOT = 9.55
T_GSEE = 7.6
T_SWIM0, T_SWIM1 = 7.85, 9.15
T_IDEA, T_THROW, T_PWALL, T_PBONK = 9.3, 9.45, 9.65, 9.95
T_INH0, T_BLOW = 10.05, 10.35
T_BUMP, T_NHIT, T_CRASH = 10.6, 10.7, 10.9
T_FISHIN, T_GULP, T_FAT = 11.4, 11.55, 11.7
T_TANG1 = 12.1
T_LOOK, T_DEAD = 12.15, 12.65
T_WINK, T_BURP, T_BPOP = 12.75, 12.85, 13.85
T_GIGGLE, T_GLARE = 14.15, 14.45
DUR = 15.3

G_HOME = (240.0, 1350.0)
N_HOME = (845.0, 1395.0)
G_STOPPOS = (440.0, 1382.0)


def kf(keys, t):
    """keys: [(t, x, y, rot, ease)] ; ease of the segment ending at that key."""
    if t <= keys[0][0]:
        return keys[0][1:4]
    for i in range(1, len(keys)):
        k0, k1 = keys[i - 1], keys[i]
        if t <= k1[0]:
            p = seg(t, k0[0], k1[0])
            e = k1[4]
            p = {"io": eio, "o": eout, "i": ein, "l": lambda q: q, "b": eback}[e](p)
            return (lerp(k0[1], k1[1], p), lerp(k0[2], k1[2], p), lerp(k0[3], k1[3], p))
    return keys[-1][1:4]


ROCKET = [(T_BURST, G_HOME[0] + 10, G_HOME[1], 0, "l"), (T_FLOOR, 560, 1652, 260, "i"), (T_RWALL, 838, 1330, 520, "l"),
          (T_TOP, 590, 1205, 760, "l"), (T_SLOW, 410, 1330, 980, "l"), (T_STOP, G_STOPPOS[0], G_STOPPOS[1], 1080, "o")]

# pudding spheres shot out along the rocket path
_rnd = random.Random(71)
SPH = []
_te = T_BURST + 0.07
while _te < T_SLOW + 0.02:
    px, py, _ = kf(ROCKET, _te)
    SPH.append([_te, px + _rnd.uniform(-34, 34), py + _rnd.uniform(-34, 34), _rnd.uniform(-22, 22), _rnd.uniform(-22, 22), _rnd.uniform(12, 20), None])
    _te += 0.11


def sph_pos(i, t):
    s = SPH[i]
    k = max(0.0, t - s[0])
    return s[1] + s[3] * k, s[2] + s[4] * k


# the 3 spheres Nibbo eats: placed on the floor->wall leg of the rocket path (lower right)
EAT_IDX = []
for _k, _tt in enumerate((5.82, 5.92, 6.0)):
    _x, _y, _ = kf(ROCKET, _tt)
    SPH.append([_tt, _x, _y, 0.0, 0.0, 18.0, None])
    EAT_IDX.append(len(SPH) - 1)
# drop random spheres that would sit on top of the eaten ones
_keep = []
for _i, _s in enumerate(SPH):
    if _i in EAT_IDX or all(math.hypot(_s[1] - SPH[j][1], _s[2] - SPH[j][2]) > 70 for j in EAT_IDX):
        _keep.append(_s)
SPH = _keep
EAT_IDX = [len(SPH) - 3, len(SPH) - 2, len(SPH) - 1]
for _k, _i in enumerate(EAT_IDX):
    SPH[_i][6] = EATS[_k]

BIG_REST = (620.0, 1225.0)
BIG_R = 54.0
NFORE = (658.0, 1214.0)


def big_state(t):
    """big pudding sphere: returns x, y, r, squash(sx, sy), visible."""
    if t < T_BIG:
        return None
    if t < T_BUMP:
        p = eout(seg(t, T_BIG, T_BIG + 1.0))
        x0, y0 = G_STOPPOS[0] + 30, G_STOPPOS[1] - 90
        x, y = lerp(x0, BIG_REST[0], p), lerp(y0, BIG_REST[1], p)
        x += 8 * math.sin(t * 1.7)
        y += 6 * math.sin(t * 2.3)
        r = BIG_R * lerp(0.5, 1.0, seg(t, T_BIG, T_BIG + 0.3))
        sx = 1 + 0.06 * math.sin(t * 7)
        return x, y, r, sx, 2 - sx
    x0, y0 = BIG_REST[0] + 8 * math.sin(T_BUMP * 1.7), BIG_REST[1] + 6 * math.sin(T_BUMP * 2.3)
    if t < T_NHIT:
        p = seg(t, T_BUMP, T_NHIT)
        x, y = lerp(x0, NFORE[0], p), lerp(y0, NFORE[1], p)
        sx, sy = squash(t, T_BUMP, 0.2, 0.35)
        return x, y, BIG_R, sy, sx
    if t < T_FISHIN:
        p = eout(seg(t, T_NHIT, T_FISHIN))
        fx, fy = fish_center(t)
        x, y = lerp(NFORE[0], fx + 10, p), lerp(NFORE[1], fy - 6, p) - 60 * math.sin(math.pi * p)
        sx, sy = squash(t, T_NHIT, 0.22, 0.4)
        return x, y, BIG_R, sx, sy
    if t < T_GULP + 0.15:
        fx, fy = fish_center(t)
        p = seg(t, T_FISHIN, T_GULP + 0.15)
        return fx + 10 * (1 - p) - 20 * p, fy - 6 + 4 * p, BIG_R * lerp(0.9, 0.05, ein(p)) * (0.75 if p > 0 else 1), 1, 1
    return None


def fish_center(t):
    return FISH0[0] + 6 * math.sin(t * 1.3), FISH0[1] + 9 * math.sin(t * 1.9)


# ================================================================ Grumpo
def g_state(t):
    b = {"x": G_HOME[0], "y": G_HOME[1], "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "grumpy", "face": None,
         "look": (0.9, 0.2), "hands": [], "red": 0.0, "pouch": None, "jet": 0.0}
    R = 130
    rail = (LW + 22 - G_HOME[0], -10)            # hand on left rail, local
    if t < T_PUSH:
        b["y"] += 6 * math.sin(t * 2.6)
        pp = (540 - b["x"], kf([(0, 0, 1650, 0, "l"), (T_UP1, 0, 1360, 0, "o")], t)[1] - b["y"])
        L = math.hypot(*pp)
        b["look"] = (pp[0] / L, pp[1] / L)
        b["ex"] = "suspicious" if t < 0.55 else "angry"
        b["hands"] = [rail, (110, 40)]
        if t >= T_CROUCH:
            p = seg(t, T_CROUCH, T_PUSH)
            b["sx"], b["sy"] = 1 - 0.14 * math.sin(math.pi * p * 0.5), 1 + 0.08 * math.sin(math.pi * p * 0.5)
            b["x"] -= 10 * p
        return b
    if t < T_MEET:
        p = eout(seg(t, T_PUSH, T_MEET))
        b["x"] = lerp(G_HOME[0] - 10, 540 - 118, p)
        b["y"] = lerp(G_HOME[1], 1365, p)
        b["sx"], b["sy"] = 1.1 - 0.1 * p, 0.92 + 0.08 * p
        b["ex"] = "angry"
        b["look"] = (1, 0)
        b["hands"] = [(-120, -60), (lerp(110, 140, p), lerp(40, -5, p))]
        return b
    if t < T_SHOVE:
        # pinwheel tug: pair spins around the pouch
        a = -4 * math.pi * eio(seg(t, T_SPIN0, T_SPIN1))
        jig = 6 * math.sin(t * 26) * (1 if t < T_SPIN1 else 0)
        d = 118 + jig
        cx, cy = 540, 1365
        b["x"], b["y"] = cx - d * math.cos(a), cy - d * math.sin(a)
        b["rot"] = math.degrees(a)
        sx, sy = squash(t, T_MEET, 0.25, 0.2)
        b["sx"], b["sy"] = sy, sx
        b["face"] = "strain"
        b["red"] = 0.25
        b["hands"] = [(-118, 30), (106, -8)]
        if t >= T_SNATCH:
            p = seg(t, T_SNATCH, T_SHOVE)
            b["face"] = None
            b["ex"] = "angry"
            b["red"] = 0
            b["hands"] = [(lerp(106, -95, p), lerp(-8, 75, p)), (lerp(-118, 150, p), lerp(30, 5, p))]
            b["pouch"] = ("l", (lerp(130, -95, p), lerp(-8, 50, p)), lerp(-90, -20, p), 0, "full")
        else:
            b["pouch"] = ("w", (540, 1365), b["rot"] - 90, 0, "full")
        return b
    if t < T_WALL + 0.02:
        p = ein(seg(t, T_SHOVE, T_WALL))
        b["x"] = lerp(540 - 118, G_HOME[0], p)
        b["y"] = lerp(1365, G_HOME[1], p)
        b["ex"] = "smug"
        b["look"] = (0.5, -0.5)
        b["hands"] = [(-95, 75), (lerp(150, 120, p), lerp(5, 20, p))]
        b["pouch"] = ("l", (-95, 50), -20, 0, "full")
        return b
    if t < T_CAP0:
        sx, sy = squash(t, T_WALL, 0.3, 0.2)
        b["sx"], b["sy"] = sy, sx
        b["x"] += 6 * (1 - seg(t, T_WALL, T_WALL + 0.3))
        b["face"] = "dizzy" if t < T_WALL + 0.25 else None
        b["ex"] = "smug"
        b["look"] = (0.4, -0.6)
        b["y"] += 4 * math.sin(t * 2.6)
        hp = (lerp(-95, 128, eio(seg(t, 3.7, T_CAP0))), lerp(75, -10, eio(seg(t, 3.7, T_CAP0))))
        b["hands"] = [rail, hp]
        b["pouch"] = ("l", (hp[0], hp[1] - 25), lerp(-20, 8, seg(t, 3.75, T_CAP0)), 0, "full")
        return b
    # holds the pouch in front, nozzle toward mouth
    pl = (78, 6)
    pr_ = -131
    b["y"] += 4 * math.sin(t * 2.6)
    if t < T_SQ1:
        p = seg(t, T_CAP0, T_CAP)
        hold = (lerp(128, pl[0], seg(t, T_CAP0, T_CAP0 + 0.15)), lerp(-35, pl[1], seg(t, T_CAP0, T_CAP0 + 0.15)))
        b["ex"] = "smug"
        b["look"] = (0.8, -0.2)
        twist = 30 * math.sin(p * math.pi * 6) if t < T_CAP else 0
        b["hands"] = [(hold[0] + 26, hold[1] - 34), (hold[0] + 10, hold[1] + 32)]
        b["pouch"] = ("l", hold, pr_ + twist * 0.2, 0, "open" if t >= T_CAP else "full")
        return b
    if t < T_BURST:
        if t < T_SQ1E:
            q = math.sin(math.pi * seg(t, T_SQ1, T_SQ1E))
            b["face"] = None
            b["ex"] = "suspicious"
            b["look"] = (0.6, -0.1)
        elif t < T_SQ2:
            q = 0
            b["ex"] = "suspicious"
            b["look"] = (0.6, -0.2)
        else:
            q = cl(seg(t, T_SQ2, T_BURST - 0.05) * 1.2) * (1 + 0.08 * math.sin(t * 60))
            b["face"] = "strain"
            b["red"] = 0.45 * seg(t, T_SQ2, T_BURST)
            b["sx"], b["sy"] = 1 + 0.04 * q, 1 - 0.04 * q
        b["hands"] = [(pl[0] + 26 - 8 * q, pl[1] - 34 + 6 * q), (pl[0] + 6 + 8 * q, pl[1] + 32 - 6 * q)]
        b["pouch"] = ("l", pl, pr_, q, "open")
        return b
    if t < T_STOP + 0.5:
        x, y, r = kf(ROCKET, t)
        b["x"], b["y"] = x, y
        b["rot"] = r
        b["jet"] = 1.0 - seg(t, T_TOP, T_SLOW + 0.1)
        b["face"] = "strain" if t < T_SLOW else "dizzy"
        if t < T_SLOW:
            b["face"] = None
            b["ex"] = "shock"
            b["look"] = (0, -0.2)
        for th in (T_FLOOR, T_RWALL):
            if th <= t < th + 0.2:
                sx, sy = squash(t, th, 0.2, 0.25)
                b["sx"], b["sy"] = sx, sy
        b["hands"] = [(pl[0] + 26, pl[1] - 34), (pl[0] + 6, pl[1] + 32)]
        b["pouch"] = ("l", pl, pr_, 0, "burst" if t < T_SLOW + 0.15 else "empty")
        if t >= T_STOP:
            b["face"] = "dizzy"
        return b
    b["x"], b["y"] = G_STOPPOS
    b["y"] += 5 * math.sin(t * 2.4)
    b["rot"] = 0
    pouch_hand = (pl[0] + 26, pl[1] - 34)
    if t < T_GSEE:
        b["face"] = "dizzy"
        b["hands"] = [(-110, 50), pouch_hand]
        b["pouch"] = ("l", (pl[0] + 20, pl[1] - 20), pr_ + 40, 0, "empty")
        return b
    if t < T_SWIM0:
        b["ex"] = "shock"
        b["look"] = (1, 0.3)
        b["hands"] = [(-110, 50), pouch_hand]
        b["pouch"] = ("l", (pl[0] + 20, pl[1] - 20), pr_ + 40, 0, "empty")
        return b
    if t < T_SWIM1:
        k = t - T_SWIM0
        a = k * 17
        b["face"] = "strain"
        b["red"] = 0.15
        b["x"] += 4 * math.sin(a * 2)
        b["sx"], b["sy"] = 1 + 0.03 * math.sin(a * 2), 1 - 0.03 * math.sin(a * 2)
        b["hands"] = [(-128 + 35 * math.cos(a), 10 + 45 * math.sin(a)), (128 - 35 * math.cos(a + 1), 10 + 45 * math.sin(a + 1))]
        b["pouch"] = ("l", (128 - 35 * math.cos(a + 1), -15 + 45 * math.sin(a + 1)), 60 * math.sin(a), 0, "empty")
        return b
    if t < T_IDEA:
        b["face"] = "sulk"
        b["hands"] = [(-110, 60), (110, 60)]
        b["pouch"] = ("l", (115, 35), 20, 0, "empty")
        return b
    if t < T_THROW:
        p = seg(t, T_IDEA, T_THROW)
        b["ex"] = "smug"
        b["look"] = (-1, 0)
        b["hands"] = [(lerp(-110, -60, p), lerp(60, -130, p)), (110, 60)]
        b["pouch"] = ("l", (lerp(-110, -60, p), lerp(35, -155, p)), 0, 0, "empty")
        return b
    if t < T_INH0:
        p = seg(t, T_THROW, T_THROW + 0.12)
        b["x"] += 8 * eout(seg(t, T_THROW, T_PBONK))
        b["hands"] = [(lerp(-60, -165, p), lerp(-130, -10, p)), (110, 60)]
        b["ex"] = "smug"
        b["look"] = (-1, 0) if t < T_PWALL + 0.1 else (lerp(-1, 0, seg(t, T_PWALL + 0.1, T_PBONK)), -0.9)
        if t >= T_PWALL + 0.1:
            b["ex"] = "shock"
        if t >= T_PBONK:
            sx, sy = squash(t, T_PBONK, 0.25, 0.22)
            b["sx"], b["sy"] = sx, sy
            b["face"] = "squash"
            b["look"] = (0, 0)
        return b
    b["x"] += 8
    if t < T_BLOW:
        p = seg(t, T_INH0, T_BLOW)
        b["face"] = "puff"
        b["sx"], b["sy"] = 1 + 0.07 * p, 1 + 0.07 * p
        b["red"] = 0.2 * p
        b["hands"] = [(-120, 40), (120, 40)]
        return b
    if t < T_CRASH:
        if t < T_BUMP:
            p = eout(seg(t, T_BLOW, T_BUMP))
            b["x"] = lerp(G_STOPPOS[0] + 8, 492, p)
            b["y"] = lerp(G_STOPPOS[1] + 5 * math.sin(T_BLOW * 2.4), 1342, p)
            b["face"] = "blow"
            b["sx"], b["sy"] = 1.07 - 0.07 * p, 1.07 - 0.07 * p
        else:
            p = seg(t, T_BUMP, T_CRASH)
            b["x"] = lerp(492, 575, p)
            b["y"] = lerp(1342, 1330, p)
            b["ex"] = "shock"
            b["look"] = (lerp(0.6, 1, p), lerp(-0.8, -0.4, p))
            sx, sy = squash(t, T_BUMP, 0.2, 0.2)
            b["sx"], b["sy"] = sx, sy
        b["hands"] = [(-150, -30), (150, -30)]
        return b
    return tangle(t, "g", b)


def tangle(t, who, b):
    """after the crash both spin locked together."""
    C0 = (695.0, 1318.0)
    C1 = (660.0, 1362.0)
    p = eout(seg(t, T_CRASH, T_TANG1))
    a = 2 * math.pi * p
    cx, cy = lerp(C0[0], C1[0], p), lerp(C0[1], C1[1], p)
    d = 116 + 4 * math.sin(t * 3)
    sgn = -1 if who == "g" else 1
    b["x"], b["y"] = cx + sgn * d * math.cos(a), cy + sgn * d * math.sin(a)
    b["rot"] = math.degrees(a)
    if t >= T_TANG1:
        b["y"] += 4 * math.sin(t * 2.2 + (0 if who == "g" else 1.5))
    sx, sy = squash(t, T_CRASH, 0.25, 0.22)
    b["sx"], b["sy"] = (sy, sx)
    return b


def g_after(t, b):
    if t < T_CRASH:
        return b
    b["hands"] = [(-115, 70), (100, 20)]
    if t < T_LOOK:
        b["face"] = "dizzy"
    elif t < T_DEAD:
        b["face"] = None
        b["ex"] = "shock"
        b["look"] = (-1, -0.6)
    elif t < T_BPOP:
        b["face"] = "sulk"
        b["look"] = (-1, -0.5)
    elif t < T_GLARE:
        b["face"] = "squash" if t < T_BPOP + 0.35 else "sulk"
    else:
        b["face"] = "glare"
        b["look"] = (1, 0)
    return b


# ================================================================ Nibbo
def n_state(t):
    n = {"x": N_HOME[0], "y": N_HOME[1], "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "happy", "face": "frown",
         "look": (-0.8, 0.2), "hands": [], "full": 0}
    rail = (RW - 22 - N_HOME[0], -20)
    if t < T_PUSH:
        n["y"] += 6 * math.sin(t * 2.9 + 1)
        py = kf([(0, 0, 1650, 0, "l"), (T_UP1, 0, 1360, 0, "o")], t)[1]
        pp = (540 - n["x"], py - n["y"])
        L = math.hypot(*pp)
        n["look"] = (pp[0] / L, pp[1] / L)
        n["face"] = "gasp" if t < 0.55 else "frown"
        n["hands"] = [rail, (-100, 40)]
        if t >= T_CROUCH:
            p = seg(t, T_CROUCH, T_PUSH)
            n["sx"], n["sy"] = 1 - 0.14 * math.sin(math.pi * p * 0.5), 1 + 0.08 * math.sin(math.pi * p * 0.5)
            n["x"] += 10 * p
        return n
    if t < T_MEET:
        p = eout(seg(t, T_PUSH, T_MEET))
        n["x"] = lerp(N_HOME[0] + 10, 540 + 118, p)
        n["y"] = lerp(N_HOME[1], 1365, p)
        n["sx"], n["sy"] = 1.1 - 0.1 * p, 0.92 + 0.08 * p
        n["face"] = "frown"
        n["look"] = (-1, 0)
        n["hands"] = [(lerp(-100, -125, p), lerp(40, -5, p)), (115, -55)]
        return n
    if t < T_SHOVE:
        a = -4 * math.pi * eio(seg(t, T_SPIN0, T_SPIN1))
        jig = 6 * math.sin(t * 26) * (1 if t < T_SPIN1 else 0)
        d = 118 + jig
        n["x"], n["y"] = 540 + d * math.cos(a), 1365 + d * math.sin(a)
        n["rot"] = math.degrees(a)
        sx, sy = squash(t, T_MEET, 0.25, 0.2)
        n["sx"], n["sy"] = sy, sx
        n["face"] = "squish"
        n["hands"] = [(-112, -8), (110, 30)]
        if t >= T_SNATCH:
            p = seg(t, T_SNATCH, T_SHOVE)
            n["face"] = "gasp"
            n["look"] = (-1, -0.3)
            n["hands"] = [(lerp(-112, -60, p), lerp(-8, -90, p)), (110, 30)]
        return n
    if t < T_WALL:
        p = ein(seg(t, T_SHOVE, T_WALL))
        n["x"] = lerp(540 + 118, RW - NR + 8, p)
        n["y"] = lerp(1365, 1385, p)
        n["rot"] = -200 * p
        n["face"] = "gasp"
        n["hands"] = [(-120, -50), (120, -50)]
        return n
    if t < T_NPEEL1:
        # splatted flat on the right wall, then peels off
        if t < T_NPEEL0:
            k = seg(t, T_WALL, T_WALL + 0.12)
            sxw = lerp(1.0, 0.5, k) + 0.06 * math.sin((t - T_WALL) * 30) * (1 - seg(t, T_WALL, T_WALL + 0.6))
            n["face"] = "squish"
        else:
            p = seg(t, T_NPEEL0, T_NPEEL1)
            sxw = lerp(0.5, 1.0, eback(p, 2.5))
            n["face"] = "squish" if p < 0.5 else "ndizzy"
        n["x"] = RW - NR * sxw + 2
        n["y"] = 1385
        n["sx"], n["sy"] = sxw, 1 + (1 - sxw) * 0.5
        n["rot"] = 0
        return n
    if t < T_NSEE:
        p = eio(seg(t, T_NPEEL1, T_NDRIFT))
        n["x"] = lerp(RW - NR + 2, 848, p)
        n["y"] = lerp(1385, 1665, p) + 5 * math.sin(t * 2.6) * seg(t, T_NDRIFT, T_NDRIFT + 0.3)
        n["rot"] = 25 * math.sin(p * math.pi)
        n["face"] = "ndizzy" if t < T_NDRIFT + 0.1 else "frown"
        n["look"] = (-1, -0.5)
        if T_DUCK0 <= t < T_DUCK1:
            k = seg(t, T_DUCK0, T_DUCK1)
            dd = math.sin(math.pi * k)
            n["sy"], n["sx"] = 1 - 0.28 * dd, 1 + 0.12 * dd
            n["y"] += 30 * dd
            n["face"] = "gasp"
            n["look"] = (lerp(-0.2, 0.6, k), -1)
            n["hands"] = [(-70, -60), (70, -60)]
        return n
    # sees the floating pudding balls, eats them one by one
    pts = [(T_NPUSH, 848.0, 1665.0)]
    for k, i in enumerate(EAT_IDX):
        sx_, sy_ = sph_pos(i, EATS[k])
        pts.append((EATS[k], sx_, sy_ - 36))
    pts.append((T_NAPP - 1.2, 800.0, 1335.0))
    pts.append((T_NAPP, 785.0, 1296.0))
    n["face"] = "excited"
    n["look"] = (-0.5, -0.4)
    if t < T_NPUSH:
        n["x"], n["y"] = 848, 1665 + 5 * math.sin(t * 2.6)
        n["face"] = "excited"
        n["look"] = (-0.6, -0.6)
        n["hands"] = [(-60, 60), (60, 60)]
        return n
    for j in range(1, len(pts)):
        t0, x0, y0 = pts[j - 1]
        t1, x1, y1 = pts[j]
        if t <= t1 or j == len(pts) - 1:
            p = eio(seg(t, t0, t1))
            n["x"], n["y"] = lerp(x0, x1, p), lerp(y0, y1, p)
            break
    n["full"] = sum(1 for e in EATS if t >= e)
    eating = False
    for k, e in enumerate(EATS):
        if e - 0.22 <= t < e:
            n["face"] = "wide"
            i = EAT_IDX[k] if k < len(EAT_IDX) else 0
            sx_, sy_ = sph_pos(i, e)
            dx, dy = sx_ - n["x"], sy_ - n["y"]
            L = math.hypot(dx, dy) + 1e-6
            n["look"] = (dx / L, dy / L)
            eating = True
        elif e <= t < e + 0.3:
            n["face"] = "chew"
            sx, sy = squash(t, e, 0.3, 0.12)
            n["sx"], n["sy"] = sx, sy
            eating = True
    if not eating and t > EATS[-1]:
        n["face"] = "chew" if (t - EATS[-1]) % 0.5 < 0.3 else "laugh"
        n["hands"] = [(-60, 85 - 12 * abs(math.sin(t * 9))), (60, 85)]
    if t >= T_NSPOT:
        bx = big_state(t)
        if bx:
            dx, dy = bx[0] - n["x"], bx[1] - n["y"]
            L = math.hypot(dx, dy) + 1e-6
            n["look"] = (dx / L, dy / L)
        if t >= T_NAPP - 0.2:
            n["face"] = "wide"
    n["y"] += 4 * math.sin(t * 2.6)
    if not n["hands"] or t >= T_NSPOT:
        n["hands"] = [(-95, 50), (95, 50)]
    if t >= T_NSPOT and t < T_NAPP - 0.3:
        n["face"] = "excited"
    if t < T_NHIT:
        return n
    # blob bonks his forehead, Grumpo crashes into him
    if t < T_CRASH:
        p = seg(t, T_NHIT, T_CRASH)
        n["x"], n["y"] = lerp(800, 815, p), lerp(1300, 1306, p)
        sx, sy = squash(t, T_NHIT, 0.2, 0.25)
        n["sx"], n["sy"] = sx, sy
        n["face"] = "squish"
        n["rot"] = 0
        return n
    n = tangle(t, "n", n)
    n["hands"] = [(-100, 30), (100, 60)]
    if t < T_LOOK:
        n["face"] = "ndizzy"
    elif t < T_DEAD:
        n["face"] = "gasp"
        n["look"] = (-1, -0.6)
    elif t < T_GIGGLE:
        n["face"] = "deadpan"
    else:
        n["face"] = "laugh"
        n["y"] += 5 * abs(math.sin((t - T_GIGGLE) * 14))
    return n


# ================================================================ props
def pouch_svg(x, y, rot, q=0.0, state="full", s=1.0):
    """foil food pouch, nozzle at local top (-y)."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    if state == "empty":
        o.append(f'<path d="M-26 -38 Q -10 -44 0 -40 Q 14 -46 26 -38 L 22 -10 L 28 14 L 18 40 L 4 34 L -10 42 L -24 36 L -20 8 Z" fill="#c9d2de" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M-14 -20 l10 14 l-6 18 M8 -24 l-4 20 l10 16" fill="none" stroke="#8b96a8" stroke-width="3" stroke-linecap="round"/>'
                 f'<rect x="-8" y="-58" width="16" height="20" rx="4" fill="#e9eef5" stroke="{OL}" stroke-width="4"/>')
        o.append('</g>')
        return "".join(o)
    sx, sy = 1 - 0.22 * q, 1 + 0.12 * q
    o.append(f'<g transform="scale({sx:.3f} {sy:.3f})">')
    bottom = "L32 44 Q 0 52 -32 44" if state != "burst" else "L32 40 L22 50 L12 40 L2 52 L-8 40 L-18 50 L-32 40"
    o.append(f'<path d="M-30 -40 Q 0 -48 30 -40 Q 38 0 32 40 {bottom} Q -38 0 -30 -40Z" fill="#dfe6ef" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             '<path d="M-22 -32 Q -26 0 -22 30" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round" opacity="0.9"/>'
             '<path d="M20 -34 Q 26 0 22 34" stroke="#a9b4c4" stroke-width="6" fill="none" stroke-linecap="round" opacity="0.8"/>'
             f'<rect x="-20" y="-14" width="40" height="36" rx="9" fill="#ffffff" stroke="{OL}" stroke-width="3"/>'
             f'<path d="M0 -4 C -12 -8 -14 4 -8 12 Q -3 18 0 20 Q 3 18 8 12 C 14 4 12 -8 0 -4Z" fill="#ff4d6d" stroke="{OL}" stroke-width="2.5"/>'
             '<path d="M-6 -6 l6 4 l6 -4" stroke="#3aa85a" stroke-width="4" fill="none" stroke-linecap="round"/>'
             '<circle cx="-3" cy="6" r="1.6" fill="#ffe7a0"/><circle cx="4" cy="10" r="1.6" fill="#ffe7a0"/>'
             f'<rect x="-9" y="-62" width="18" height="22" rx="4" fill="#e9eef5" stroke="{OL}" stroke-width="4"/>')
    if state == "full":
        o.append(f'<rect x="-13" y="-76" width="26" height="18" rx="5" fill="#ff8a2a" stroke="{OL}" stroke-width="4"/>'
                 '<path d="M-7 -73 v12 M0 -73 v12 M7 -73 v12" stroke="#c4560a" stroke-width="2.5"/>')
    else:
        o.append('<ellipse cx="0" cy="-62" rx="6" ry="3" fill="#ff7aa8"/>')
    if state == "burst":
        o.append('<path d="M-26 46 q26 18 52 0 q-26 12 -52 0z" fill="#ff7aa8" stroke="#b03060" stroke-width="3"/>')
    o.append('</g></g>')
    return "".join(o)


def cap_svg(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><rect x="-13" y="-9" width="26" height="18" rx="5" fill="#ff8a2a" stroke="{OL}" stroke-width="4"/>'
            '<path d="M-7 -6 v12 M0 -6 v12 M7 -6 v12" stroke="#c4560a" stroke-width="2.5"/></g>')


def blob_svg(x, y, r, t, sx=1.0, sy=1.0, seed=0):
    if r <= 0.5:
        return ""
    w = 1 + 0.07 * math.sin(t * 9 + seed * 1.7)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sx*w:.3f} {sy/w:.3f})">'
            f'<circle r="{r:.1f}" fill="#ff7aa8" stroke="{OL}" stroke-width="{max(3, r*0.13):.1f}"/>'
            f'<path d="M{r*0.62:.1f} {-r*0.55:.1f} A{r*0.9:.1f} {r*0.9:.1f} 0 0 1 {-r*0.6:.1f} {r*0.62:.1f} A{r*0.98:.1f} {r*0.98:.1f} 0 0 0 {r*0.62:.1f} {-r*0.55:.1f}Z" fill="#e0487e" opacity="0.8"/>'
            f'<ellipse cx="{-r*0.35:.1f}" cy="{-r*0.38:.1f}" rx="{r*0.28:.1f}" ry="{r*0.16:.1f}" fill="#ffffff" opacity="0.85" transform="rotate(-35 {-r*0.35:.1f} {-r*0.38:.1f})"/>'
            f'<circle cx="{r*0.2:.1f}" cy="{-r*0.55:.1f}" r="{r*0.08:.1f}" fill="#ffffff" opacity="0.8"/>'
            f'<circle cx="{-r*0.1:.1f}" cy="{r*0.25:.1f}" r="{r*0.09:.1f}" fill="#ffe7a0" opacity="0.9"/></g>')


def fish_bubble(ctx, t):
    fx, fy = fish_center(t)
    wob_ = 0.0
    if T_FISHIN <= t < T_FISHIN + 0.6:
        k = t - T_FISHIN
        wob_ = 0.12 * math.sin(k * 30) * (1 - k / 0.6)
    sx, sy = 1 + wob_, 1 - wob_
    cid = ctx.uid("fb")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="{FR - 3}"/></clipPath>')
    o = [f'<g transform="translate({fx:.1f} {fy:.1f}) scale({sx:.3f} {sy:.3f})">',
         f'<circle r="{FR + 10}" fill="#bfefff" opacity="0.25"/>',
         f'<circle r="{FR}" fill="url(#waterB)" stroke="#2b6fa8" stroke-width="5"/>',
         f'<g clip-path="url(#{cid})">']
    # fish
    fat = eback(seg(t, T_GULP, T_FAT + 0.15), 2.0) if t >= T_GULP else 0.0
    if t < T_FISHIN - 0.3:
        dirx = 1 if math.sin(t * 0.9) > 0 else -1
        px = 18 * math.sin(t * 0.9)
        py = 6 * math.sin(t * 2.1)
    else:
        dirx = 1
        px = lerp(18 * math.sin((T_FISHIN - 0.3) * 0.9), -8, seg(t, T_FISHIN - 0.3, T_FISHIN))
        py = 0
    tail = 14 * math.sin(t * 14)
    fsx = 1 + 0.75 * fat
    fsy = 1 + 0.95 * fat
    mouth_open = (T_FISHIN - 0.1 <= t < T_GULP + 0.05)
    wink = T_WINK <= t < T_WINK + 0.45
    o.append(f'<g transform="translate({px:.1f} {py:.1f}) scale({dirx * 1.25:.2f} 1.25)">'
             f'<path d="M-20 0 L-40 {-14 + tail*0.4:.1f} Q -36 0 -40 {14 + tail*0.4:.1f} Z" fill="#ff8a1e" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<g transform="scale({fsx:.3f} {fsy:.3f})">'
             f'<path d="M-6 -15 Q 2 -30 12 -14" fill="#ffb347" stroke="{OL}" stroke-width="3.5"/>'
             f'<ellipse cx="0" cy="0" rx="26" ry="17" fill="#ff9a2a" stroke="{OL}" stroke-width="4"/>'
             f'<ellipse cx="-2" cy="6" rx="16" ry="7" fill="#ffd08a"/>'
             f'<path d="M-6 -6 q-4 6 0 12" stroke="#e06a10" stroke-width="3" fill="none"/></g>')
    ex_ = 12 * fsx
    if wink:
        o.append(f'<path d="M{ex_-5:.1f} -5 q5 -5 10 0" stroke="{OL}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="{ex_:.1f}" cy="-5" r="6" fill="#fff" stroke="{OL}" stroke-width="2.5"/><circle cx="{ex_+2:.1f}" cy="-5" r="3" fill="{OL}"/>')
    if mouth_open:
        o.append(f'<ellipse cx="{24*fsx:.1f}" cy="3" rx="5" ry="6" fill="#7a2a1a" stroke="{OL}" stroke-width="2.5"/>')
    elif fat > 0.3:
        o.append(f'<path d="M{20*fsx:.1f} 4 q5 4 8 -2" stroke="{OL}" stroke-width="3" fill="none" stroke-linecap="round"/>'
                 f'<ellipse cx="{8*fsx:.1f}" cy="7" rx="5" ry="3" fill="#ff5a8a" opacity="0.6"/>')
    else:
        o.append(f'<circle cx="{24:.1f}" cy="3" r="2.5" fill="{OL}"/>')
    o.append('</g>')
    # little rising bubbles inside
    for k in range(3):
        p = (t * 0.6 + k * 0.33) % 1
        o.append(f'<circle cx="{-30 + k*28:.0f}" cy="{40 - 80*p:.0f}" r="{3 + k}" fill="none" stroke="#ffffff" stroke-width="2" opacity="{0.8*(1-p):.2f}"/>')
    o.append('</g>')
    o.append(f'<ellipse cx="{-FR*0.4:.1f}" cy="{-FR*0.45:.1f}" rx="{FR*0.26:.1f}" ry="{FR*0.13:.1f}" fill="#fff" opacity="0.8" transform="rotate(-35 {-FR*0.4:.1f} {-FR*0.45:.1f})"/>'
             f'<circle cx="{FR*0.5:.1f}" cy="{FR*0.45:.1f}" r="5" fill="#fff" opacity="0.5"/>')
    o.append('</g>')
    return "".join(o)


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#0a1020" stop-opacity="0"/><stop offset="1" stop-color="#0a1020" stop-opacity="0.3"/></radialGradient>'
    '<linearGradient id="wallG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef2f8"/><stop offset="1" stop-color="#cfd8e5"/></linearGradient>'
    '<linearGradient id="sideL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9aa7ba"/><stop offset="1" stop-color="#c7d0dd"/></linearGradient>'
    '<linearGradient id="sideR" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#9aa7ba"/><stop offset="1" stop-color="#c7d0dd"/></linearGradient>'
    '<radialGradient id="waterB" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="#bff0ff" stop-opacity="0.85"/><stop offset="1" stop-color="#4fb4ec" stop-opacity="0.85"/></radialGradient>'
    '<radialGradient id="earthG" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="#5fb0ff"/><stop offset="1" stop-color="#1f5fb8"/></radialGradient>'
    '<radialGradient id="ledG"><stop offset="0" stop-color="#ffffff" stop-opacity="0.9"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
)


def window_svg(ctx, t):
    x, y, r = WIN
    cid = ctx.uid("wn")
    ctx.defs.append(f'<clipPath id="{cid}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath>')
    o = [f'<circle cx="{x}" cy="{y}" r="{r+34}" fill="#8e9bb0" stroke="{OL}" stroke-width="7"/>',
         f'<circle cx="{x}" cy="{y}" r="{r+20}" fill="#b9c4d4" stroke="{OL}" stroke-width="4"/>',
         f'<g clip-path="url(#{cid})"><rect x="{x-r}" y="{y-r}" width="{2*r}" height="{2*r}" fill="#0c1430"/>']
    rnd = random.Random(5)
    for k in range(22):
        sx_, sy_ = x + rnd.uniform(-r, r), y + rnd.uniform(-r, r * 0.4)
        tw = 0.5 + 0.5 * math.sin(t * rnd.uniform(2, 5) + k)
        o.append(f'<circle cx="{sx_:.0f}" cy="{sy_:.0f}" r="{rnd.uniform(1.5, 3.2):.1f}" fill="#ffffff" opacity="{0.4 + 0.6*tw:.2f}"/>')
    ex, ey, er = x - 10, y + 210, 190
    o.append(f'<circle cx="{ex}" cy="{ey}" r="{er + 14}" fill="#7fd0ff" opacity="0.35"/>'
             f'<circle cx="{ex}" cy="{ey}" r="{er}" fill="url(#earthG)"/>')
    off = (t * 14) % 260
    for (dx, dy, rx, ry) in [(-120, -150, 60, 22), (20, -170, 46, 16), (140, -140, 70, 26), (-260, -140, 50, 20)]:
        cx_ = ex + dx + off - 130
        o.append(f'<ellipse cx="{cx_:.0f}" cy="{ey+dy}" rx="{rx}" ry="{ry}" fill="#5cc46a"/><ellipse cx="{cx_+18:.0f}" cy="{ey+dy-6}" rx="{rx*0.4:.0f}" ry="{ry*0.4:.0f}" fill="#8fe08a"/>')
    o.append(f'<ellipse cx="{ex-60}" cy="{ey-178}" rx="70" ry="10" fill="#ffffff" opacity="0.7"/>')
    o.append('</g>')
    o.append(f'<path d="M{x-r*0.72:.0f} {y-r*0.3:.0f} A{r} {r} 0 0 1 {x-r*0.2:.0f} {y-r*0.78:.0f}" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.35"/>')
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{OL}" stroke-width="6"/>')
    for k in range(8):
        a = math.radians(k * 45 + 22)
        o.append(f'<circle cx="{x + (r+20)*math.cos(a):.1f}" cy="{y + (r+20)*math.sin(a):.1f}" r="6" fill="#6f7c92" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def locker_svg(t):
    x, y = LOCK
    w, h = 170, 112
    o = [f'<rect x="{x-w/2-12}" y="{y-h/2-12}" width="{w+24}" height="{h+24}" rx="18" fill="#aab5c6" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="10" fill="#2e3448" stroke="{OL}" stroke-width="5"/>',
         f'<path d="M{x-w/2+10} {y+8} h{w-20}" stroke="#4a5268" stroke-width="6"/>']
    # door hinged at the bottom: closed -> swings down open
    p = eback(seg(t, T_OPEN, T_OPEN + 0.3), 2.2)
    dh = h * (1 - 1.85 * p)
    yt = y + h / 2 - dh
    if dh >= 0:
        o.append(f'<rect x="{x-w/2}" y="{yt:.1f}" width="{w}" height="{max(1, dh):.1f}" rx="10" fill="#f2b632" stroke="{OL}" stroke-width="5"/>')
    else:
        o.append(f'<rect x="{x-w/2}" y="{y+h/2:.1f}" width="{w}" height="{-dh:.1f}" rx="10" fill="#c98e1a" stroke="{OL}" stroke-width="5"/>')
    if dh > h * 0.5:
        s = dh / h
        o.append(f'<g transform="translate({x} {yt + dh/2:.1f}) scale(1 {s:.3f})">'
                 f'<path d="M-24 -26 v24 M-32 -26 v14 q8 8 16 0 v-14 M-24 -2 v28" stroke="{OL}" stroke-width="6" fill="none" stroke-linecap="round"/>'
                 f'<ellipse cx="18" cy="-14" rx="10" ry="14" fill="none" stroke="{OL}" stroke-width="6"/><path d="M18 0 v26" stroke="{OL}" stroke-width="6" stroke-linecap="round"/></g>')
    return "".join(o)


def rail_v(x, y0, y1):
    return (f'<rect x="{x-11}" y="{y0}" width="22" height="{y1-y0}" rx="11" fill="#ffc21a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x-3} {y0+12} V{y1-12}" stroke="#fff1a8" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="{x-16}" y="{y0+8}" width="32" height="14" rx="4" fill="#8e9bb0" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="{x-16}" y="{y1-22}" width="32" height="14" rx="4" fill="#8e9bb0" stroke="{OL}" stroke-width="4"/>')


def world_back(t):
    o = []
    # outer hull (seen beyond the cross-section)
    o.append(f'<rect x="-600" y="-200" width="2300" height="2700" fill="#1c2236"/>')
    for k in range(12):
        yy = 760 + k * 140
        o.append(f'<path d="M-600 {yy} H1700" stroke="#283050" stroke-width="6"/>')
    o.append(f'<rect x="{LW-60}" y="{CEIL-60}" width="{RW-LW+120}" height="{FLOOR-CEIL+120}" rx="110" fill="#6c7890" stroke="{OL}" stroke-width="8"/>')
    o.append(f'<rect x="{LW-10}" y="{CEIL-10}" width="{RW-LW+20}" height="{FLOOR-CEIL+20}" rx="80" fill="url(#wallG)" stroke="{OL}" stroke-width="6"/>')
    # lower deck machinery under the floor
    yb = FLOOR + 75
    o.append(f'<path d="M-300 {yb} H1400" stroke="{OL}" stroke-width="62"/><path d="M-300 {yb} H1400" stroke="#8b96a8" stroke-width="48"/>'
             f'<path d="M-300 {yb-12} H1400" stroke="#b7c1cf" stroke-width="10"/>')
    for jx in (60, 330, 760, 1020):
        o.append(f'<rect x="{jx}" y="{yb-34}" width="30" height="68" rx="6" fill="#6f7c92" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="420" y="{yb+40}" width="240" height="150" rx="70" fill="#d6dde8" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M440 {yb+80} H640" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.6"/>'
             f'<circle cx="540" cy="{yb+130}" r="30" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M540 {yb+130} l{18*math.cos(t*2):.1f} {-18*abs(math.sin(t*2))-4:.1f}" stroke="#e8463a" stroke-width="5" stroke-linecap="round"/>')
    for k, c in enumerate(["#5fd36a", "#ffd23a", "#ff5a6e"]):
        on = (int(t * 2.5 + k) % 3) == 0
        o.append(f'<circle cx="{200 + k*40}" cy="{yb+90}" r="12" fill="{c if on else "#3a4258"}" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M760 {yb+20} C 800 {yb+140} 900 {yb+60} 980 {yb+170}" fill="none" stroke="{OL}" stroke-width="14"/>'
             f'<path d="M760 {yb+20} C 800 {yb+140} 900 {yb+60} 980 {yb+170}" fill="none" stroke="#3ac0ff" stroke-width="8"/>')
    # back-wall panels
    cols = [LW + 50, 330, 540, 750, RW - 50]
    rows = [CEIL + 70, 1190, 1460, 1650, FLOOR - 70]
    for i in range(len(cols) - 1):
        for j in range(len(rows) - 1):
            x0, x1 = cols[i] + 8, cols[i + 1] - 8
            y0, y1 = rows[j] + 8, rows[j + 1] - 8
            o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="16" fill="#e2e8f1" stroke="#a9b4c6" stroke-width="4"/>'
                     f'<path d="M{x0+14} {y1-12} H{x1-14}" stroke="#c3ccd9" stroke-width="8" stroke-linecap="round"/>')
            for (sx_, sy_) in ((x0 + 14, y0 + 14), (x1 - 14, y0 + 14), (x0 + 14, y1 - 14), (x1 - 14, y1 - 14)):
                o.append(f'<circle cx="{sx_}" cy="{sy_}" r="4" fill="#a9b4c6"/>')
    # side walls (cross-section curvature)
    o.append(f'<path d="M{LW-10} {CEIL+60} Q {LW+40} {(CEIL+FLOOR)/2} {LW-10} {FLOOR-60} L{LW-10} {FLOOR-60} Z" fill="url(#sideL)" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{RW+10} {CEIL+60} Q {RW-40} {(CEIL+FLOOR)/2} {RW+10} {FLOOR-60} Z" fill="url(#sideR)" stroke="{OL}" stroke-width="5"/>')
    # ceiling + floor bands
    o.append(f'<rect x="{LW+30}" y="{CEIL-6}" width="{RW-LW-60}" height="58" rx="20" fill="#b4bfcf" stroke="{OL}" stroke-width="5"/>')
    for k in range(5):
        lx = LW + 120 + k * 160
        o.append(f'<rect x="{lx}" y="{CEIL+8}" width="110" height="18" rx="9" fill="#fffbe6" stroke="{OL}" stroke-width="3"/>'
                 f'<ellipse cx="{lx+55}" cy="{CEIL+40}" rx="80" ry="26" fill="url(#ledG)" opacity="0.6"/>')
    o.append(f'<rect x="{LW+30}" y="{FLOOR-52}" width="{RW-LW-60}" height="58" rx="20" fill="#9eaabd" stroke="{OL}" stroke-width="5"/>')
    for k in range(6):
        fx = LW + 80 + k * 135
        o.append(f'<path d="M{fx} {FLOOR-30} q30 -26 60 0" fill="none" stroke="#3a7ad8" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M{fx} {FLOOR-30} q30 -26 60 0" fill="none" stroke="{OL}" stroke-width="2" stroke-linecap="round" opacity="0.5"/>')
    # control panel (upper right)
    px, py = 780, 1070
    o.append(f'<rect x="{px}" y="{py}" width="150" height="130" rx="14" fill="#3a4258" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{px+14}" y="{py+14}" width="122" height="56" rx="8" fill="#0f2a3a" stroke="{OL}" stroke-width="3"/>')
    wave = " ".join(f"{px+18+k*6:.0f},{py+44 + 12*math.sin(k*0.7 + t*6):.1f}" for k in range(20))
    o.append(f'<polyline points="{wave}" fill="none" stroke="#5cf2b0" stroke-width="3"/>')
    for k, c in enumerate(["#ff5a6e", "#ffd23a", "#5fd36a", "#3ac0ff"]):
        on = (int(t * 3 + k * 1.7) % 3) != 0
        o.append(f'<circle cx="{px+28+k*32}" cy="{py+100}" r="10" fill="{c if on else "#5a6278"}" stroke="{OL}" stroke-width="3"/>')
    # cable loop from ceiling (floats/sways)
    sw = 14 * math.sin(t * 0.9)
    o.append(f'<path d="M640 {CEIL+50} C {660+sw:.0f} {CEIL+170} {720+sw:.0f} {CEIL+120} {700+sw*0.5:.0f} {CEIL+60}" fill="none" stroke="{OL}" stroke-width="11"/>'
             f'<path d="M640 {CEIL+50} C {660+sw:.0f} {CEIL+170} {720+sw:.0f} {CEIL+120} {700+sw*0.5:.0f} {CEIL+60}" fill="none" stroke="#ff8a2a" stroke-width="6"/>')
    # velcro patches with tools stuck on them (lower left)
    o.append(f'<rect x="200" y="1520" width="110" height="80" rx="10" fill="#4a5268" stroke="{OL}" stroke-width="4"/>'
             f'<g transform="translate(232 1560) rotate(-30)"><rect x="-6" y="-30" width="12" height="60" rx="5" fill="#3ac0ff" stroke="{OL}" stroke-width="3.5"/><path d="M-6 -30 l6 -12 l6 12" fill="#ffe7a0" stroke="{OL}" stroke-width="3"/></g>'
             f'<g transform="translate(278 1562) rotate(25)"><rect x="-5" y="-26" width="10" height="52" rx="4" fill="#cfd6de" stroke="{OL}" stroke-width="3.5"/><circle cy="-30" r="11" fill="none" stroke="{OL}" stroke-width="9"/><circle cy="-30" r="11" fill="none" stroke="#cfd6de" stroke-width="4"/></g>')
    # handrails
    o.append(rail_v(LW + 22, 1240, 1460))
    o.append(rail_v(RW - 22, 1250, 1470))
    o.append(window_svg(Ctx(), t) if False else "")
    return "".join(o)


def floating_wrench(t):
    x = 860 + 18 * math.sin(t * 0.5)
    y = 1740 + 8 * math.sin(t * 0.8)
    a = t * 25
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})"><rect x="-34" y="-7" width="68" height="14" rx="6" fill="#cfd6de" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M34 -16 a16 16 0 1 1 0 32 l-6 -10 l6 -6 l-6 -6z" fill="#cfd6de" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')


def jet_fx(g, t):
    """pink pudding jet out of the burst pouch bottom."""
    if g["jet"] <= 0 or g["pouch"] is None:
        return ""
    _, loc, prot, _, _ = g["pouch"]
    px, py = l2w(g, loc[0], loc[1], GS)
    a = math.radians(prot + g["rot"] + 90)      # pouch bottom direction
    ux, uy = math.cos(a), math.sin(a)
    o = []
    for k in range(7):
        q = ((t * 9 + k / 7) % 1)
        d = 50 + 190 * q
        r = (26 - 16 * q) * g["jet"]
        jx = px + ux * d + 10 * math.sin(k * 3 + t * 20)
        jy = py + uy * d + 10 * math.cos(k * 2 + t * 18)
        o.append(blob_svg(jx, jy, r, t, 1.0, 1.0, k))
    o.append(speed_lines(px + ux * 60, py + uy * 60, math.degrees(a) + 180, 0.7 * g["jet"]))
    return "".join(o)


# ================================================================ camera
CAMKEYS = [
    (0.0, (540, 1370, 1.28)),
    (1.2, (540, 1370, 1.30)),
    (1.6, (540, 1365, 1.55)),
    (2.95, (540, 1365, 1.55)),
    (3.3, (540, 1375, 1.30)),
    (3.85, (360, 1375, 1.55)),
    (5.35, (340, 1370, 1.62)),
    (5.65, (560, 1395, 1.22)),
    (6.9, (560, 1400, 1.22)),
    (7.35, (640, 1440, 1.38)),
    (8.15, (630, 1420, 1.38)),
    (8.5, (470, 1395, 1.52)),
    (9.2, (500, 1390, 1.48)),
    (9.55, (530, 1380, 1.38)),
    (10.05, (540, 1370, 1.38)),
    (10.45, (600, 1320, 1.30)),
    (11.5, (440, 1285, 1.42)),
    (12.2, (520, 1300, 1.36)),
    (13.0, (480, 1300, 1.40)),
    (15.3, (540, 1320, 1.44)),
]


def shakes():
    return [(T_MEET, 8, 0.2), (T_WALL, 12, 0.3), (T_BURST, 8, 0.25), (T_FLOOR, 12, 0.25), (T_RWALL, 12, 0.25),
            (T_PBONK, 7, 0.2), (T_BUMP, 6, 0.2), (T_CRASH, 12, 0.3)]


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
def pouch_world(g, t):
    if g["pouch"] is None:
        return None
    mode, loc, prot, q, st = g["pouch"]
    if mode == "w":
        return loc[0], loc[1], prot, q, st
    x, y = l2w(g, loc[0], loc[1], GS)
    return x, y, prot + g["rot"], q, st


THROWN = None


def thrown_pouch(t):
    """the empty pouch Grumpo throws: wall -> boomerangs to his head -> drifts away."""
    if t < T_THROW + 0.05:
        return None
    gx = G_STOPPOS[0]
    start = (gx - 60 * GS - 5, G_STOPPOS[1] - 150 * GS)
    wall = (LW + 30, 1395)
    head = (gx + 10, G_STOPPOS[1] - 118)
    if t < T_PWALL:
        p = seg(t, T_THROW + 0.05, T_PWALL)
        return lerp(start[0], wall[0], p), lerp(start[1], wall[1], p), -90 * p
    if t < T_PBONK:
        p = seg(t, T_PWALL, T_PBONK)
        return lerp(wall[0], head[0], p), lerp(wall[1], head[1], p) - 50 * math.sin(math.pi * p), -90 + 400 * p
    p = eout(seg(t, T_PBONK, T_PBONK + 2.5))
    return lerp(head[0], 470, p), lerp(head[1], 1150, p), 310 + 120 * (t - T_PBONK)


def cap_state(t):
    if t < T_CAP:
        return None
    k = t - T_CAP
    p = eout(seg(t, T_CAP, T_CAP + 2.2))
    x0, y0 = G_HOME[0] + 78 * GS * 0.6, G_HOME[1] - 40
    return lerp(x0, 190, p) + 6 * math.sin(k * 1.4), lerp(y0, 1225, p) + 5 * math.sin(k * 1.9), k * 160 * (1 - 0.6 * p)


def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    g = g_state(t)
    g = g_after(t, g) if t >= T_CRASH else g
    n = n_state(t)

    L = [world_back(t), window_svg(ctx, t), locker_svg(t), floating_wrench(t)]

    # pouch before anyone holds it (floats out of the locker)
    if t < T_MEET:
        px, py, _ = kf([(0, LOCK[0], LOCK[1] - 10, 0, "l"), (T_UP1, 540, 1360, 0, "o")], t)
        pr = 14 * math.sin(t * 3)
        L.append(pouch_svg(px, py + 8 * math.sin(t * 3), pr, 0, "full", 1.0))

    # fish bubble
    L.append(fish_bubble(ctx, t))
    # cap + thrown pouch (background floating stuff)
    cs = cap_state(t)
    if cs:
        L.append(cap_svg(*cs))
    tp = thrown_pouch(t)
    if tp and t >= T_PBONK:
        L.append(pouch_svg(tp[0], tp[1], tp[2], 0, "empty", GS))

    # small pudding spheres
    for i, s in enumerate(SPH):
        if t < s[0]:
            continue
        if s[6] is not None and t >= s[6]:
            continue
        x, y = sph_pos(i, t)
        r = s[5] * min(1, (t - s[0]) / 0.15)
        if s[6] is not None and s[6] - 0.12 <= t < s[6]:
            r *= lerp(1, 0.4, seg(t, s[6] - 0.12, s[6]))
        L.append(blob_svg(x, y, r, t, 1, 1, i))

    # characters (draw order: the one "in front" last)
    gsvg = draw_grumpo3(ctx, g, t)
    pw = pouch_world(g, t)
    psvg = pouch_svg(pw[0], pw[1], pw[2], pw[3], pw[4], 1.12) if pw else ""
    garms = arms_local(g, g["hands"], 130 * GS, INK, GFILL, 16, 12)
    jet = jet_fx(g, t)
    nsvg = draw_nibbo3(ctx, n, t)
    narms = arms_local(n, n["hands"], NR, NS, NB, 13, 9)

    nib_front = False
    if nib_front:
        L += [jet, gsvg, garms, psvg, nsvg, narms]
    else:
        L += [nsvg, narms, jet, gsvg, psvg, garms]

    if tp and t < T_PBONK:
        L.append(pouch_svg(tp[0], tp[1], tp[2], 0, "empty", GS))

    bs = big_state(t)
    if bs:
        L.append(blob_svg(bs[0], bs[1], bs[2], t, bs[3], bs[4], 99))

    # ---------------- FX
    FX = []
    if T_OPEN <= t < T_OPEN + 0.3:
        FX.append(impact(LOCK[0], LOCK[1] - 30, seg(t, T_OPEN, T_OPEN + 0.3), "#ffffff"))
    if 0.35 <= t < 0.95:
        FX.append(glint(575, kf([(0, 0, 1690, 0, "l"), (T_UP1, 0, 1350, 0, "o")], t)[1] - 40, seg(t, 0.35, 0.95), 0.9))
    if T_PUSH <= t < T_MEET:
        FX.append(speed_lines(g["x"] - 120, g["y"], 0, 0.9))
        FX.append(speed_lines(n["x"] + 120, n["y"], 180, 0.9))
    if T_MEET <= t < T_MEET + 0.28:
        FX.append(impact(540, 1365, seg(t, T_MEET, T_MEET + 0.28)))
    if T_SPIN0 + 0.1 <= t < T_SPIN1 - 0.1:
        FX.append(spin_arcs(540, 1365, 250, t, 0.75))
        FX.append(f'<g transform="rotate({-t*400 % 360:.0f} 540 1365)">{speed_lines(540, 1365 - 240, 0, 0.6)}{speed_lines(540, 1365 + 240, 180, 0.6)}</g>')
    if T_SHOVE <= t < T_WALL:
        FX.append(speed_lines(g["x"] + 130, g["y"], 180, 0.8))
        FX.append(speed_lines(n["x"] - 130, n["y"], 0, 0.8))
    if T_WALL <= t < T_WALL + 0.3:
        FX.append(impact(LW + 10, G_HOME[1] - 10, seg(t, T_WALL, T_WALL + 0.3)))
        FX.append(impact(RW - 10, 1385, seg(t, T_WALL, T_WALL + 0.3)))
    if T_WALL + 0.05 <= t < T_WALL + 0.6:
        FX.append(stars_ring(G_HOME[0] - 10, G_HOME[1] - 140, t, 60))
    if 3.7 <= t < 4.05:
        pw_ = pouch_world(g, t)
        if pw_:
            FX.append(glint(pw_[0] + 40, pw_[1] - 50, seg(t, 3.7, 4.05), 0.9))
    if T_CAP <= t < T_CAP + 0.25:
        FX.append(puff(G_HOME[0] + 30, G_HOME[1] - 30, seg(t, T_CAP, T_CAP + 0.25), 0.35))
    if T_SQ1E - 0.05 <= t < T_SQ2 + 0.2:
        FX.append(symbol(g["x"] + 150, g["y"] - 120, "?", seg(t, T_SQ1E - 0.05, T_SQ2 + 0.2), "#ffffff"))
    if T_SQ2 <= t < T_BURST:
        FX.append(sweat(g["x"] + 120, g["y"] - 70, ((t - T_SQ2) * 3) % 1))
    if T_BURST <= t < T_BURST + 0.3:
        pw_ = pouch_world(g, t)
        if pw_:
            FX.append(impact(pw_[0], pw_[1], seg(t, T_BURST, T_BURST + 0.3), "#ffb3cf"))
    if T_BURST <= t < T_SLOW:
        FX.append(spin_arcs(g["x"], g["y"], 170, t, 0.5))
    for th, (ix, iy) in ((T_FLOOR, (560, FLOOR - 40)), (T_RWALL, (RW - 10, 1330))):
        if th <= t < th + 0.28:
            FX.append(impact(ix, iy, seg(t, th, th + 0.28)))
    if T_STOP <= t < T_GSEE:
        FX.append(stars_ring(g["x"], g["y"] - 140, t, 70))
    if T_NPEEL1 <= t < T_NDRIFT + 0.2:
        FX.append(stars_ring(n["x"], n["y"] - 125, t, 55))
    if T_NSEE <= t < T_NSEE + 0.5:
        FX.append(heart(n["x"] - 70, n["y"] - 120, seg(t, T_NSEE, T_NSEE + 0.7), 0.9))
        FX.append(heart(n["x"] + 70, n["y"] - 130, seg(t, T_NSEE + 0.05, T_NSEE + 0.75), 0.8))
    for e in EATS:
        if e <= t < e + 0.3:
            FX.append(star_twinkle(n["x"] + 90, n["y"] - 60, seg(t, e, e + 0.3)))
    if T_NSPOT <= t < T_NSPOT + 0.45:
        FX.append(symbol(n["x"] + 10, n["y"] - 165, "!", seg(t, T_NSPOT, T_NSPOT + 0.45)))
    if T_GSEE <= t < T_GSEE + 0.45:
        FX.append(symbol(g["x"] + 20, g["y"] - 180, "!", seg(t, T_GSEE, T_GSEE + 0.45)))
    if T_SWIM0 <= t < T_SWIM1:
        FX.append(sweat(g["x"] + 120, g["y"] - 60, ((t - T_SWIM0) * 2.5) % 1))
        FX.append(sweat(g["x"] - 120, g["y"] - 50, ((t - T_SWIM0) * 2.5 + 0.5) % 1))
        for side in (-1, 1):
            FX.append(f'<path d="M{g["x"] + side*205:.0f} {g["y"] - 60:.0f} a50 50 0 1 {1 if side > 0 else 0} 0 100" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.7" transform="rotate({t*700 % 360:.0f} {g["x"] + side*205:.0f} {g["y"] - 10:.0f})"/>')
    if T_IDEA <= t < T_THROW + 0.1:
        FX.append(symbol(g["x"] - 20, g["y"] - 180, "!", seg(t, T_IDEA, T_THROW + 0.3)))
    if T_THROW <= t < T_PWALL:
        FX.append(speed_lines(tp[0] + 40, tp[1], 180, 0.8) if tp else "")
    if T_PWALL <= t < T_PWALL + 0.2:
        FX.append(impact(LW + 20, 1395, seg(t, T_PWALL, T_PWALL + 0.2)))
    if T_PBONK <= t < T_PBONK + 0.28:
        FX.append(impact(G_STOPPOS[0] + 10, G_STOPPOS[1] - 130, seg(t, T_PBONK, T_PBONK + 0.28)))
    if T_PBONK + 0.1 <= t < T_INH0 + 0.2:
        FX.append(stars_ring(g["x"], g["y"] - 145, t, 55))
    if T_BLOW <= t < T_BUMP + 0.25:
        p = seg(t, T_BLOW, T_BUMP + 0.25)
        FX.append(breath(g["x"] - 10, g["y"] + 80, g["x"] - 290, g["y"] + 300, p, 4, 1.2))
        FX.append(speed_lines(g["x"] - 140, g["y"] + 120, -45, 0.8 * (1 - p)))
    if T_BUMP <= t < T_BUMP + 0.25:
        FX.append(impact(570, 1245, seg(t, T_BUMP, T_BUMP + 0.25), "#ffd6e6"))
    if T_NHIT <= t < T_NHIT + 0.25:
        FX.append(impact(NFORE[0] + 10, NFORE[1] + 20, seg(t, T_NHIT, T_NHIT + 0.25), "#ffd6e6"))
    if T_NHIT < t < T_FISHIN and bs:
        FX.append(speed_lines(bs[0] + 60, bs[1], 180, 0.6))
    if T_CRASH <= t < T_CRASH + 0.3:
        FX.append(impact(670, 1285, seg(t, T_CRASH, T_CRASH + 0.3)))
    if T_CRASH <= t < T_TANG1 - 0.2:
        FX.append(spin_arcs(660, 1320, 260, t, 0.55 * (1 - seg(t, T_CRASH, T_TANG1))))
    if T_FISHIN <= t < T_FISHIN + 0.4:
        fx, fy = fish_center(t)
        FX.append(droplets(fx + 20, fy - 30, seg(t, T_FISHIN, T_FISHIN + 0.4), 8, 0.5, 4))
    if T_FAT <= t < T_FAT + 0.6:
        fx, fy = fish_center(t)
        FX.append(heart(fx + 50, fy - 60, seg(t, T_FAT, T_FAT + 0.8), 0.7))
    if T_LOOK <= t < T_LOOK + 0.5:
        FX.append(symbol(g["x"], g["y"] - 180, "!", seg(t, T_LOOK, T_LOOK + 0.5)))
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, T_LOOK + 0.05, T_LOOK + 0.55)))
    if T_BURP <= t < T_BPOP:
        fx, fy = fish_center(t)
        p = eio(seg(t, T_BURP, T_BPOP))
        tx, ty = g["x"] + 8, g["y"] - 5
        bx_ = lerp(fx + 40, tx, p)
        by_ = lerp(fy - 40, ty, p) - 50 * math.sin(math.pi * p)
        rr = 10 + 12 * min(1, p * 3)
        FX.append(f'<circle cx="{bx_:.1f}" cy="{by_:.1f}" r="{rr:.1f}" fill="#bff0ff" fill-opacity="0.45" stroke="#2b6fa8" stroke-width="3.5"/>'
                  f'<ellipse cx="{bx_-rr*0.35:.1f}" cy="{by_-rr*0.4:.1f}" rx="{rr*0.3:.1f}" ry="{rr*0.16:.1f}" fill="#fff" transform="rotate(-35 {bx_-rr*0.35:.1f} {by_-rr*0.4:.1f})"/>')
    if T_BPOP <= t < T_BPOP + 0.3:
        FX.append(droplets(g["x"] + 8, g["y"] - 5, seg(t, T_BPOP, T_BPOP + 0.3), 10, 0.4, 8))
        FX.append(impact(g["x"] + 8, g["y"] - 5, seg(t, T_BPOP, T_BPOP + 0.25), "#e6f8ff"))
    if T_GLARE <= t:
        FX.append(zap(g["x"] + 60, n["x"] - 50, g["y"] - 20, t, 0.8 * seg(t, T_GLARE, T_GLARE + 0.15)))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#1c2236"/>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Zero gravity battle:", "LAST SPACE SNACK"))


# ================================================================ sound
def build_sfx():
    # station ambience
    for k in range(8):
        sfx(k * 2.0, "cabin_hum", 0.09, 0.7)
    for th in (2.2, 7.0, 11.8):
        sfx(th, "robot_beep", 0.12, 1.3)
    sfx(T_OPEN, "pop", 0.7, 1.0); sfx(T_OPEN + 0.05, "clank", 0.4, 1.5)
    sfx(0.35, "shine", 0.5, 1.2)
    sfx(0.6, "growl", 0.35, 1.6)
    sfx(T_CROUCH, "squish", 0.4, 1.3)
    sfx(T_PUSH, "whoosh", 0.8, 1.0); sfx(T_PUSH + 0.03, "zoom", 0.5, 1.2)
    sfx(T_MEET, "thud", 0.9, 1.1); sfx(T_MEET + 0.02, "rubber_bump", 0.6, 1.0)
    sfx(T_SPIN0, "whirr", 0.5, 1.0); sfx(T_SPIN0 + 0.6, "whirr", 0.5, 1.1)
    sfx(T_SPIN0 + 0.1, "strain", 0.5, 0.9); sfx(T_SPIN0 + 0.7, "strain", 0.4, 1.4)
    for k in range(4):
        sfx(T_SPIN0 + 0.15 + k * 0.33, "whoosh", 0.35, 1.3 + 0.08 * k)
    sfx(T_SNATCH, "rip", 0.25, 1.6); sfx(T_SNATCH + 0.02, "squeak", 0.4, 1.3)
    sfx(T_SHOVE, "slap", 0.7, 1.0); sfx(T_SHOVE + 0.02, "whoosh", 0.7, 0.9)
    sfx(T_WALL, "bonk", 1.0, 0.95); sfx(T_WALL + 0.01, "splat", 0.7, 1.3)
    sfx(T_WALL + 0.1, "tweet", 0.35, 1.3)
    sfx(3.75, "laugh", 0.6, 0.82)
    sfx(T_CAP0, "creak", 0.35, 1.8); sfx(T_CAP, "cork_pop", 0.7, 1.2)
    sfx(T_SQ1 + 0.05, "squish", 0.5, 1.0); sfx(T_SQ1 + 0.2, "blip_down", 0.35, 0.9)
    sfx(T_SQ2, "strain", 0.7, 0.85); sfx(T_SQ2 + 0.2, "squish", 0.5, 0.8)
    sfx(T_NPEEL0, "rub_squeak", 0.6, 0.9); sfx(T_NPEEL0 + 0.2, "rub_squeak", 0.5, 1.2); sfx(T_NPEEL1 - 0.05, "pop", 0.5, 1.4)
    sfx(T_BURST, "squirt", 1.0, 0.9); sfx(T_BURST + 0.02, "blast", 0.5, 1.4)
    sfx(T_BURST + 0.05, "deflate", 0.9, 0.85); sfx(T_BURST + 0.6, "deflate", 0.7, 0.95)
    for k in range(5):
        sfx(T_BURST + 0.1 + k * 0.22, "squirt", 0.45, 1.0 + 0.08 * k)
    sfx(T_FLOOR, "bonk", 0.9, 0.85); sfx(T_FLOOR + 0.02, "rubber_bump", 0.5, 0.8)
    sfx(T_DUCK0, "gasp", 0.5, 1.7)
    sfx(T_RWALL, "bonk", 0.9, 0.95); sfx(T_RWALL + 0.02, "rubber_bump", 0.5, 0.9)
    sfx(T_TOP, "whoosh", 0.5, 1.1)
    sfx(T_SLOW, "sputter", 0.6, 1.0)
    sfx(T_STOP, "tweet", 0.35, 1.2)
    sfx(T_NSEE, "ahh", 0.5, 1.6); sfx(T_NSEE + 0.05, "shine", 0.4, 1.4)
    sfx(T_NPUSH, "whoosh", 0.4, 1.4)
    for k, e in enumerate(EATS):
        sfx(e, "chomp", 0.8, 1.2 + 0.05 * k); sfx(e + 0.08, "munch", 0.35, 1.4)
        sfx(e + 0.2, "gulp", 0.4, 1.5)
    sfx(T_GSEE, "alert", 0.5, 1.0); sfx(T_GSEE + 0.05, "gasp", 0.5, 0.9)
    for k in range(9):
        sfx(T_SWIM0 + k * 0.14, "flap", 0.5, 0.9 + 0.05 * (k % 3))
    sfx(T_SWIM0 + 0.3, "pant", 0.5, 0.9)
    sfx(T_SWIM1 + 0.05, "deflate", 0.35, 0.6)
    sfx(T_IDEA, "alert", 0.4, 1.4)
    sfx(T_THROW, "whoosh", 0.6, 1.2)
    sfx(T_PWALL, "boing", 0.7, 1.2)
    sfx(T_PBONK, "bonk", 0.9, 1.15); sfx(T_PBONK + 0.05, "crinkle", 0.4, 1.0)
    sfx(T_INH0, "inhale", 0.8, 0.85)
    sfx(T_BLOW, "fwoosh", 1.0, 0.75); sfx(T_BLOW + 0.03, "blow", 0.6, 0.8); sfx(T_BLOW + 0.05, "zoom", 0.5, 0.9)
    sfx(T_NAPP - 0.2, "ahh", 0.4, 1.8)
    sfx(T_NSPOT, "alert", 0.4, 1.6); sfx(T_NSPOT + 0.05, "shine", 0.35, 1.5)
    for k in range(4):
        sfx(EATS[-1] + 0.45 + k * 0.33, "tap", 0.3, 1.2)
    sfx(T_BUMP, "squish", 0.9, 1.0); sfx(T_BUMP + 0.02, "boing", 0.6, 1.2)
    sfx(T_NHIT, "boing", 0.8, 1.6); sfx(T_NHIT + 0.02, "squish", 0.6, 1.4)
    sfx(T_CRASH, "bonk", 1.0, 0.9); sfx(T_CRASH + 0.03, "thud", 0.6, 1.0); sfx(T_CRASH + 0.1, "whirr", 0.5, 1.0)
    sfx(T_NHIT + 0.05, "whoosh", 0.5, 1.5)
    sfx(T_FISHIN, "plop", 0.9, 1.1); sfx(T_FISHIN + 0.03, "splash_small", 0.5, 1.4)
    sfx(T_GULP, "gulp", 0.9, 1.6); sfx(T_FAT, "balloon", 0.5, 1.4)
    sfx(T_FAT + 0.1, "bubbles", 0.4, 1.3)
    sfx(T_LOOK, "gasp", 0.55, 1.0); sfx(T_LOOK + 0.04, "gasp", 0.45, 1.7)
    sfx(T_WINK, "tink", 0.5, 1.6)
    sfx(T_BURP, "burp", 0.5, 1.9); sfx(T_BURP + 0.1, "bubbles", 0.3, 1.6)
    sfx(T_BPOP, "pop", 0.9, 1.5)
    sfx(T_GIGGLE, "laugh", 0.55, 1.6)
    sfx(T_GLARE, "grumble", 0.6, 0.9); sfx(T_GLARE + 0.05, "zap", 0.3, 1.2)
