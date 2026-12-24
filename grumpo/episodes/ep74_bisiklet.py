"""Grumpo & Nibbo — Episode 74: 1 Bike Left, So Nibbo Offers to HELP (city bike-share station, 60 fps).

Side view of a sunny city sidewalk: bike-share docks (one bike left, the other dock shows a red X),
a public pump stand, shop fronts with awnings, street lamp, road + underground cross-section.
1 thing, 2 people: the LAST share bike.
Structure N (fake help / backfires): Grumpo grabs the bike; Nibbo keeps "helping" him so he will fail —
every "help" makes Grumpo's ride better instead. Counter: HELP 1/3 -> 3/3.
  - Both slap the bike at once; Grumpo hops on the seat, the bike wheelies, the handlebar flings Nibbo into
    the pump stand. Grumpo is too heavy: PSSSH, the rear tyre goes flat.
  - HELP 1: Nibbo brings a floor pump (sly grin to camera) and over-pumps the tyre to make it burst. It just
    becomes a giant balloon tyre; Nibbo covers his ears... no pop. Grumpo bounces on it happily.
  - HELP 2: Nibbo "oils the chain" with half a can so Grumpo slips. Instead the pedals spin like crazy: burnout
    sprays oil all over Nibbo and the bike rockets off — and loops back from the other side, Grumpo laughing.
  - HELP 3: Nibbo builds a ramp (crate + plank) to make him crash and waits at the landing spot to grab the
    bike. Grumpo does a flip, the giant tyre lands on Nibbo — BOING — Nibbo squirts out into the empty dock,
    which clamps him like a parked bike (light turns green). Grumpo rings the bell and rides away.
Ending: Grumpo wins. Hook: "1 bike left, so Nibbo" / "OFFERS TO HELP". Counter: HELP 1/3..3/3.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud, tree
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




# ================================================================ episode 74 constants
GY = 1580.0            # sidewalk top (wheels + feet)
WB = 290.0             # wheelbase
RF = 78.0              # front tyre radius
RIM = 56.0
RFAT = 150.0           # giant balloon rear tyre
DOCK_A, DOCK_B = 830.0, 550.0
RX0 = DOCK_B - WB      # bike rear axle while docked (260)
PUMP_STAND = 960.0
FPUMP = 700.0          # floor pump base x (help 1)
CRATE_X, CRATE_H = 610.0, 80.0
PL_L, PL_R, PL_H = 430.0, 790.0, 160.0
PARK_X = 40.0         # bike rear axle after the loop
NL_X = 1000.0          # where Nibbo waits to "catch" the bike
G_SEAT = (78.0, -168.0 - GR * 0.86)
BIKE_C, BIKE_D = "#22b3a1", "#16806f"

# ---------------------------------------------------------------- timing
T_SLAP = 0.30
T_ZAP0, T_ZAP1 = 0.42, 1.05
T_GHOP0, T_GLAND = 1.10, 1.42
T_WHEEL1 = 1.75
T_NREL = 1.55
T_NBONK = 1.88
T_NDOWN = 2.18
T_HISS0, T_HISS1 = 1.48, 2.05
T_TEST = (2.50, 2.72)
T_NIDEA = 2.58
T_NGRAB = 2.72
T_NCARRY0, T_NCARRY1 = 2.80, 3.30
T_HELP1 = 3.05
T_SHRUG0, T_SHRUG1 = 3.55, 3.90
T_SLY1 = 3.95
T_NHOP = 4.35
T_PUMP0 = 4.55
PUMP_T = []
_t = T_PUMP0
_iv = 0.30
while _t < 6.05:
    PUMP_T.append(_t)
    _t += _iv
    _iv = max(0.11, _iv * 0.86)
T_PUMP1 = PUMP_T[-1] + 0.12
T_EARS = T_PUMP1 + 0.05
T_PEEK = 6.95
T_B = [7.15, 7.55, 8.0]          # bounce take-offs
T_BD = [0.36, 0.42, 0.50]
T_HELP2 = 8.62
T_CAN = 8.62
T_NOD = 8.85
T_OIL0, T_OIL1 = 9.20, 9.80
T_NBACK0, T_NBACK1 = 9.85, 10.12
T_SLY2 = 10.15
T_PEDAL = 10.40
T_GO = 10.68
T_GONE = 11.02
T_BACK0, T_BACK1 = 11.55, 12.10
T_THUMB0, T_THUMB1 = 12.25, 12.85
T_WIPE0, T_WIPE1 = 12.35, 12.80
T_HELP3 = 13.00
T_DASH0, T_DASH1 = 13.05, 13.25
T_PUSH0, T_PUSH1 = 13.35, 13.75
T_TIP = 13.85
T_POINT0, T_POINT1 = 13.95, 14.40
T_GNOD = 14.20
T_RUN0, T_RUN1 = 14.40, 14.72
T_RIDE0, T_LAUNCH = 14.75, 15.22
T_LAND = 16.20
T_SQ1 = 16.34
T_SQUIRT1 = 16.70
T_REB1 = 16.88
T_STOP = 17.25
T_COOL = 17.00
T_LOOKB = 17.55
T_BELL = 18.05
T_WAVE0, T_WAVE1 = 18.30, 18.80
T_LEAVE = 18.75
T_WIGGLE0, T_WIGGLE1 = 19.30, 20.00
T_SIGH = 20.10
DUR = 20.9

LAND_P = (NL_X, GY - 2 * NR - RFAT)        # rear axle touching Nibbo's head
REB_P = (1180.0, GY - RFAT)

# ================================================================ small helpers
def ease_seq(t, pts):
    """piecewise smooth through (t, value) list."""
    if t <= pts[0][0]:
        return pts[0][1]
    for i in range(1, len(pts)):
        if t <= pts[i][0]:
            p = eio(seg(t, pts[i - 1][0], pts[i][0]))
            return lerp(pts[i - 1][1], pts[i][1], p)
    return pts[-1][1]


def bounce_off(t):
    """vertical lift of the whole bike during the happy balloon-tyre bounces (+ tyre squash)."""
    lift, sq = 0.0, 1.0
    hs = [55, 95, 140]
    for t0, d, h in zip(T_B, T_BD, hs):
        if t0 <= t < t0 + d:
            p = (t - t0) / d
            lift = h * 4 * p * (1 - p)
        if t0 - 0.12 <= t < t0:
            sq = 1 - 0.22 * math.sin(math.pi * (t - t0 + 0.12) / 0.12)
    tl = T_B[-1] + T_BD[-1]
    if tl <= t < tl + 0.25:
        sq = 1 - 0.18 * math.sin(math.pi * (t - tl) / 0.25)
    return lift, sq


def rear_r(t):
    """rear tyre effective radius (height of axle when resting)."""
    if t < T_GLAND + 0.06:
        return RF
    if t < T_HISS1:
        return lerp(RF, 54, eout(seg(t, T_GLAND + 0.06, T_HISS1)))
    if t < PUMP_T[0]:
        return 54.0
    n = len(PUMP_T)
    done = 0.0
    for i, pt in enumerate(PUMP_T):
        if t >= pt:
            done = i + eout(seg(t, pt, pt + 0.12))
    return lerp(54, RFAT, done / n)


def plank_angle(t):
    """degrees; plank rests on the crate with left end on the ground."""
    return math.degrees(math.atan2(PL_H, PL_R - PL_L))


def surf(x):
    if PL_L <= x <= PL_R:
        return (x - PL_L) * PL_H / (PL_R - PL_L) + 18
    return 0.0


def axle_height(x, R):
    best = R
    for k in range(25):
        xs = x - R + 2 * R * k / 24
        dx = xs - x
        v = surf(xs) + math.sqrt(max(0.0, R * R - dx * dx))
        best = max(best, v)
    return best


# ================================================================ bike drawing (local: rear axle origin)
def wheel(cx, cy, rx, ry, ang, blur=0.0, balloon=0.0):
    o = []
    o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#2c2a38" stroke="{OL}" stroke-width="6"/>')
    if balloon > 0.02:
        o.append(f'<ellipse cx="{cx - rx*0.42:.1f}" cy="{cy - ry*0.5:.1f}" rx="{rx*0.22:.1f}" ry="{ry*0.1:.1f}" fill="#ffffff" opacity="{0.35*balloon:.2f}" transform="rotate(-38 {cx - rx*0.42:.1f} {cy - ry*0.5:.1f})"/>')
    # tread
    for k in range(12):
        a = math.radians(ang + k * 30)
        x1, y1 = cx + (rx - 4) * math.cos(a), cy + (ry - 4) * math.sin(a)
        x2, y2 = cx + (rx - 12) * math.cos(a), cy + (ry - 12) * math.sin(a)
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#4a4858" stroke-width="5" stroke-linecap="round"/>')
    rr = min(RIM, ry - 8)
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="#eef3f8" fill-opacity="0.18" stroke="{OL}" stroke-width="12"/>'
             f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="none" stroke="#c9d3de" stroke-width="6"/>')
    if blur < 0.5:
        for k in range(8):
            a = math.radians(ang * 1.0 + k * 22.5)
            o.append(f'<line x1="{cx - rr*math.cos(a):.1f}" y1="{cy - rr*math.sin(a):.1f}" x2="{cx + rr*math.cos(a):.1f}" y2="{cy + rr*math.sin(a):.1f}" stroke="#9aa6b4" stroke-width="2.5"/>')
    else:
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr-6:.1f}" fill="#b8c2ce" opacity="0.45"/>')
        for k in range(3):
            a0 = ang * 2 + k * 120
            a1 = a0 + 70
            x0, y0 = cx + (rr - 14) * math.cos(math.radians(a0)), cy + (rr - 14) * math.sin(math.radians(a0))
            x1, y1 = cx + (rr - 14) * math.cos(math.radians(a1)), cy + (rr - 14) * math.sin(math.radians(a1))
            o.append(f'<path d="M{x0:.1f} {y0:.1f} A{rr-14:.1f} {rr-14:.1f} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.8"/>')
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="11" fill="#dfe6ee" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def tube(x0, y0, x1, y1, w=13, col=BIKE_C):
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{OL}" stroke-width="{w+8}" stroke-linecap="round"/>'
            f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


BB = (118.0, 22.0)
SC = (92.0, -118.0)
HT = (250.0, -126.0)
HB = (262.0, -86.0)
FA = (WB, 0.0)
GRIP = (214.0, -178.0)


def bike_back(rr, rsq, flat, ang, blur, oil):
    """rear wheel, front wheel, chain, frame (everything behind the rider)."""
    o = []
    ry = rr * rsq
    rx = max(rr, RF * (1 + 0.28 * flat)) / (rsq ** 0.5)
    o.append(wheel(0, (1 - rsq) * rr, rx, ry, ang, blur, cl((rr - 90) / 50)))
    o.append(wheel(FA[0], FA[1], RF, RF, ang * rr / RF, blur))
    # fork + head
    o.append(tube(HB[0], HB[1], FA[0], FA[1], 10, "#c9d3de"))
    # chain
    ch = "#1a1620" if oil > 0.3 else "#6b6878"
    o.append(f'<path d="M{BB[0]} {BB[1]-24} L0 -13 M{BB[0]} {BB[1]+24} L0 13" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
             f'<path d="M{BB[0]} {BB[1]-24} L0 -13 M{BB[0]} {BB[1]+24} L0 13" stroke="{ch}" stroke-width="5" stroke-dasharray="6 4" stroke-linecap="round"/>')
    if oil > 0.3:
        for k in range(4):
            q = ((k * 0.27 + ang * 0.004) % 1)
            o.append(f'<circle cx="{lerp(BB[0], 0, q):.1f}" cy="{lerp(BB[1]-24, -13, q)-3:.1f}" r="3" fill="#ffffff" opacity="0.8"/>')
    o.append(f'<circle cx="0" cy="0" r="16" fill="#9aa6b4" stroke="{OL}" stroke-width="5"/>')
    # stays
    o.append(tube(0, 0, BB[0], BB[1], 10))
    o.append(tube(0, 0, SC[0], SC[1], 9))
    # seat post + saddle
    o.append(tube(SC[0], SC[1], 84, -158, 10, "#c9d3de"))
    o.append(f'<path d="M40 -168 Q 80 -186 124 -170 Q 126 -158 112 -156 L52 -156 Q 38 -158 40 -168Z" fill="#2c2a38" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M52 -170 Q 78 -180 104 -172" fill="none" stroke="#5a5868" stroke-width="4" stroke-linecap="round"/>')
    # main frame (step-through share bike)
    o.append(f'<path d="M{SC[0]} {SC[1]} L{BB[0]} {BB[1]} Q 170 -10 {HB[0]-4} {HB[1]-14}" fill="none" stroke="{OL}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M{SC[0]} {SC[1]} L{BB[0]} {BB[1]} Q 170 -10 {HB[0]-4} {HB[1]-14}" fill="none" stroke="{BIKE_C}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M{SC[0]+4} {SC[1]+18} L{BB[0]-2} {BB[1]-8}" stroke="#7fe3d4" stroke-width="4" stroke-linecap="round"/>')
    o.append(tube(HT[0], HT[1], HB[0], HB[1], 16, BIKE_D))
    # chain guard
    o.append(f'<path d="M{BB[0]+28} {BB[1]-6} Q {BB[0]} {BB[1]-40} 20 -22 L14 -6 Q {BB[0]-6} {BB[1]-22} {BB[0]+28} {BB[1]+8}Z" fill="{BIKE_D}" stroke="{OL}" stroke-width="5" stroke-linejoin="round" opacity="0.92"/>')
    return "".join(o)


def bike_front(crank, bell=0.0):
    """crank/pedals, stem, handlebar, bell, basket (in front of the rider's body)."""
    o = []
    a = math.radians(crank)
    for s_ in (1, -1):
        px, py = BB[0] + 40 * math.cos(a) * s_, BB[1] + 40 * math.sin(a) * s_
        o.append(f'<line x1="{BB[0]}" y1="{BB[1]}" x2="{px:.1f}" y2="{py:.1f}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
                 f'<line x1="{BB[0]}" y1="{BB[1]}" x2="{px:.1f}" y2="{py:.1f}" stroke="#9aa6b4" stroke-width="6" stroke-linecap="round"/>'
                 f'<rect x="{px-16:.1f}" y="{py-6:.1f}" width="32" height="12" rx="4" fill="#3a3848" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<circle cx="{BB[0]}" cy="{BB[1]}" r="24" fill="#c9d3de" stroke="{OL}" stroke-width="6"/><circle cx="{BB[0]}" cy="{BB[1]}" r="8" fill="#5a5868"/>')
    # stem + bar
    o.append(tube(HT[0], HT[1], 246, -166, 9, "#c9d3de"))
    o.append(f'<path d="M248 -166 Q 236 -186 {GRIP[0]} {GRIP[1]}" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M248 -166 Q 236 -186 {GRIP[0]} {GRIP[1]}" fill="none" stroke="#c9d3de" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<rect x="{GRIP[0]-20}" y="{GRIP[1]-9}" width="28" height="18" rx="8" fill="#2c2a38" stroke="{OL}" stroke-width="4"/>')
    # bell
    bj = 3 * math.sin(bell * 90) if bell > 0 else 0
    o.append(f'<g transform="translate({236 + bj:.1f} -186)"><path d="M-11 4 Q -11 -12 0 -12 Q 11 -12 11 4Z" fill="#ffd23a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             '<circle cx="-3" cy="-6" r="3" fill="#fff" opacity="0.8"/></g>')
    # basket
    o.append(f'<path d="M262 -150 L352 -150 L344 -92 L270 -92Z" fill="#3a3848" fill-opacity="0.25" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    for k in range(1, 6):
        x = lerp(262, 352, k / 6)
        o.append(f'<line x1="{x:.1f}" y1="-150" x2="{lerp(270, 344, k/6):.1f}" y2="-92" stroke="#3a3848" stroke-width="3"/>')
    o.append('<path d="M266 -121 L348 -121" stroke="#3a3848" stroke-width="3"/>')
    o.append(f'<path d="M258 -152 L356 -152" stroke="{OL}" stroke-width="10" stroke-linecap="round"/><path d="M258 -152 L356 -152" stroke="#5a5868" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<line x1="{HB[0]}" y1="{HB[1]-10}" x2="272" y2="-118" stroke="{OL}" stroke-width="8"/>')
    # front light
    o.append(f'<circle cx="358" cy="-112" r="9" fill="#fff6c8" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


# ================================================================ characters
def g_face7(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """ep74: 'wind' (laughing, face pushed by wind), falls back to earlier sets."""
    if kind != "wind":
        return g_face5(x, y, s, rot, sx, sy, kind, t, look)
    ink, base = INK, "#9466e0"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">',
         f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>',
         f'<path d="M-60 14 q20 -16 40 0 M20 14 q20 -16 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>',
         f'<path d="M-76 -44 Q -50 -36 -22 -40 M22 -40 Q 50 -36 76 -44" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>',
         f'<path d="M-50 50 Q 0 44 50 50 Q 44 112 0 112 Q -44 112 -50 50Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>',
         '<path d="M-44 52 h88 v10 q-44 6 -88 0z" fill="#ffffff"/>',
         '<path d="M-22 94 q22 -14 44 0 q-8 14 -22 14 q-14 0 -22 -14z" fill="#ff7a8a"/>',
         '</g>']
    return "".join(o)


def grumpo_body(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    ex = "none" if g["face"] else g["ex"]
    o = [grumpo(ctx, x, y, GS, ex, 0.0, g.get("gl", "up"), g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)]
    if g["face"]:
        o.append(g_face7(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    return "".join(o)


def thumb(x, y, fill, r=16):
    return (f'<rect x="{x-6:.1f}" y="{y-r-22:.1f}" width="12" height="26" rx="6" fill="{fill}" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>')


def g_arms(g):
    """hands are body-local."""
    if not g["hands"]:
        return ""
    o = [arms_local(g, g["hands"], GR, INK, GFILL, 16, 12)]
    if g.get("thumb"):
        hx, hy = g["hands"][g["thumb"] - 1]
        wx, wy = l2w(g, hx, hy)
        o.append(thumb(wx, wy, GFILL, 16))
    return "".join(o)


def oil_coat(ctx, x, y, r, rot, sx, sy, coat, blink):
    if coat <= 0.01:
        return ""
    cid = ctx.uid("oc")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="{r-3}"/></clipPath>')
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">']
    if coat > 0.6:
        op = cl((coat - 0.6) / 0.4)
        o.append(f'<g clip-path="url(#{cid})" opacity="{op:.2f}"><rect x="{-r}" y="{-r}" width="{2*r}" height="{2*r}" fill="#231d2c"/>'
                 f'<ellipse cx="{-r*0.4:.1f}" cy="{-r*0.5:.1f}" rx="{r*0.2:.1f}" ry="{r*0.1:.1f}" fill="#ffffff" opacity="0.35" transform="rotate(-35 {-r*0.4:.1f} {-r*0.5:.1f})"/></g>')
        ey = 1 if blink else 16
        o.append(f'<g opacity="{op:.2f}"><ellipse cx="-30" cy="-8" rx="15" ry="{ey}" fill="#ffffff"/><ellipse cx="30" cy="-8" rx="15" ry="{ey}" fill="#ffffff"/>'
                 + ('' if blink else '<circle cx="-27" cy="-6" r="6" fill="#231d2c"/><circle cx="33" cy="-6" r="6" fill="#231d2c"/>') + '</g>')
    # leftover splotches
    sp = cl(coat / 0.6) if coat <= 0.6 else 1.0
    if coat <= 0.6 or True:
        for (dx, dy, rr) in [(-64, 44, 15), (62, -56, 11), (-24, 78, 9)]:
            o.append(f'<circle cx="{dx}" cy="{dy}" r="{rr}" fill="#231d2c" opacity="{0.9*sp:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def n_face7(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    """ep74: 'sad' (worried brows, wobbly down mouth)."""
    if kind != "sad":
        return n_face5(x, y, r, rot, sx, sy, kind, t, look)
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">'
            f'<ellipse cx="{-14+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="7.5" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="7.5" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-6+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-6+ly*3:.1f}" r="2.2" fill="#fff"/>'
            f'<path d="M-24 -14 l13 -6 M24 -14 l-13 -6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
            '<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/><ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
            f'<path d="M-9 19 q9 -9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/></g>')


def nibbo_body(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    ex = "none" if n["face"] else n["ex"]
    o = [nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"])]
    if n["face"] and n.get("coat", 0) <= 0.8:
        o.append(n_face7(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    o.append(oil_coat(ctx, x, y, NR, rot, n["sx"], n["sy"], n.get("coat", 0.0), n.get("blink", False)))
    return "".join(o)


def n_arms(n):
    if not n["hands"]:
        return ""
    return arms_local(n, n["hands"], NR, NS, NB, 13, 9)


# ================================================================ bike state
TH_FAT = math.degrees(math.asin((RFAT - RF) / WB))


def pose_on_ground(rx, rr):
    """rear axle x -> (ry, th) resting on sidewalk/plank profile."""
    ry = GY - axle_height(rx, rr)
    th = 0.0
    for _ in range(3):
        fx = rx + WB * math.cos(math.radians(th))
        fy = GY - axle_height(fx, RF)
        th = math.degrees(math.atan2(fy - ry, fx - rx))
    return ry, th


def ride_x(t):
    p = seg(t, T_RIDE0, T_LAUNCH)
    return lerp(PARK_X, X_LAUNCH, p ** 1.7)


X_LAUNCH = PL_R - WB * math.cos(math.radians(14))


def launch_state():
    rx = X_LAUNCH
    ry, th = pose_on_ground(rx, RFAT)
    return rx, ry, th


def b_state(t):
    b = {"rx": RX0, "ry": GY - RF, "th": 0.0, "rr": RF, "rsq": 1.0, "flat": 0.0, "ang": 0.0, "blur": 0.0,
         "crank": 20.0, "oil": 0.0, "present": True, "lift": 0.0, "bell": 0.0}
    if t >= T_OIL0 + 0.3:
        b["oil"] = 1.0
    if t < T_PEDAL:
        rr = rear_r(t)
        b["rr"] = rr
        if rr < RF and t < PUMP_T[0] + 0.4:
            b["flat"] = cl((RF - rr) / 24)
        th = math.degrees(math.asin((rr - RF) / WB))
        if T_GLAND <= t < T_WHEEL1:
            p = seg(t, T_GLAND, T_WHEEL1)
            th -= 26 * math.sin(math.pi * p) * (1 - 0.3 * p)
        if T_GLAND <= t < T_GLAND + 0.12:
            b["rsq"] = 1 - 0.25 * math.sin(math.pi * seg(t, T_GLAND, T_GLAND + 0.12))
        for t0 in T_TEST:
            if t0 <= t < t0 + 0.18:
                b["rsq"] = 1 - 0.22 * math.sin(math.pi * (t - t0) / 0.18)
        lift, sq = bounce_off(t)
        b["lift"] = lift
        if sq < 1:
            b["rsq"] = sq
        # wobble of the giant tyre while Nibbo waits for the pop
        if T_EARS <= t < T_PEEK:
            b["rsq"] = 1 + 0.03 * math.sin((t - T_EARS) * 26)
        b["ry"] = GY - rr * (1 if b["rsq"] >= 1 else 1) - lift + (1 - b["rsq"]) * rr * 0.0
        b["th"] = th
        return b
    b["rr"] = RFAT
    b["th"] = TH_FAT
    b["ry"] = GY - RFAT
    if t < T_GO:
        k = t - T_PEDAL
        b["rx"] = RX0 + 4 * math.sin(t * 80)
        b["blur"] = 1.0
        b["ang"] = 2600 * k * k + 900 * k
        b["crank"] = 20 + 3000 * k
        b["rsq"] = 0.96 + 0.03 * math.sin(t * 70)
        return b
    if t < T_GONE:
        p = seg(t, T_GO, T_GONE)
        b["rx"] = RX0 + 1800 * p ** 2.2
        b["blur"] = 1.0
        b["ang"] = 3000 + 4000 * p
        b["crank"] = 3000 * p
        return b
    if t < T_BACK0:
        b["present"] = False
        return b
    if t < T_RIDE0:
        p = eout(seg(t, T_BACK0, T_BACK1))
        b["rx"] = lerp(-1100, PARK_X, p)
        b["blur"] = 1.0 if p < 0.75 else 0.0
        b["ang"] = 57.3 * (b["rx"] - PARK_X) / RFAT
        b["crank"] = b["ang"] * 0.6
        if T_BACK1 - 0.12 <= t < T_BACK1 + 0.25:
            k = seg(t, T_BACK1 - 0.12, T_BACK1 + 0.25)
            b["th"] = TH_FAT - 9 * math.sin(math.pi * k)
        return b
    if t < T_LAUNCH:
        rx = ride_x(t)
        ry, th = pose_on_ground(rx, RFAT)
        b["rx"], b["ry"], b["th"] = rx, ry, th
        b["ang"] = 57.3 * (rx - PARK_X) / RFAT
        b["crank"] = b["ang"] * 0.7
        b["blur"] = 1.0 if t > T_RIDE0 + 0.2 else 0.0
        return b
    x0, y0, th0 = launch_state()
    if t < T_LAND:
        p = seg(t, T_LAUNCH, T_LAND)
        b["rx"] = lerp(x0, LAND_P[0], p)
        b["ry"] = lerp(y0, LAND_P[1], p) - 230 * 4 * p * (1 - p)
        b["th"] = lerp(th0, -8 - 360, eio(p))
        b["ang"] = 900 + 600 * p
        b["crank"] = 400 * p
        b["blur"] = 0.6
        return b
    if t < T_SQ1:
        p = eout(seg(t, T_LAND, T_SQ1))
        nsy = lerp(1.0, 0.38, p)
        b["rsq"] = lerp(1.0, 0.82, p)
        b["rx"] = NL_X
        b["ry"] = GY - 2 * NR * nsy - RFAT
        b["th"] = lerp(-8, -2, p)
        return b
    ysq = GY - 2 * NR * 0.38 - RFAT
    if t < T_REB1:
        p = seg(t, T_SQ1, T_REB1)
        b["rx"] = lerp(NL_X, REB_P[0], p)
        b["ry"] = lerp(ysq, REB_P[1], p) - 330 * 4 * p * (1 - p)
        b["th"] = lerp(-2, TH_FAT, eio(p)) - 20 * math.sin(math.pi * p)
        b["rsq"] = 1.0 if p > 0.12 else lerp(0.82, 1.08, p / 0.12)
        b["ang"] = 57.3 * (b["rx"] - NL_X) / RFAT
        return b
    if t < T_LEAVE:
        p = seg(t, T_REB1, T_STOP)
        b["rx"] = lerp(REB_P[0], REB_P[0] + 50, eout(p))
        lift = 0.0
        if p < 1:
            q = seg(t, T_REB1 + 0.05, T_STOP)
            lift = 40 * 4 * q * (1 - q)
        b["ry"] = GY - RFAT - lift
        b["rsq"] = 1 - 0.2 * math.sin(math.pi * seg(t, T_REB1, T_REB1 + 0.12)) if t < T_REB1 + 0.12 else 1.0
        b["th"] = TH_FAT + 5 * math.sin((t - T_REB1) * 14) * math.exp(-(t - T_REB1) * 5)
        b["ang"] = 57.3 * (b["rx"] - NL_X) / RFAT
        if T_BELL <= t < T_BELL + 0.6:
            b["bell"] = t - T_BELL
        return b
    p = seg(t, T_LEAVE, DUR - 0.6)
    b["rx"] = REB_P[0] + 50 + 1400 * p ** 1.6
    hop = abs(math.sin((t - T_LEAVE) * 9)) * 26
    b["ry"] = GY - RFAT - hop
    b["th"] = TH_FAT
    b["ang"] = 57.3 * (b["rx"] - NL_X) / RFAT
    b["crank"] = b["ang"]
    return b


def to_world(b, lx, ly):
    a = math.radians(b["th"])
    return b["rx"] + lx * math.cos(a) - ly * math.sin(a), b["ry"] + lx * math.sin(a) + ly * math.cos(a)


GRIP_H = [(GRIP[0] - G_SEAT[0] - 14, GRIP[1] - G_SEAT[1] - 4), (GRIP[0] - G_SEAT[0] + 4, GRIP[1] - G_SEAT[1] + 2)]


# ================================================================ Grumpo state
def g_state(t, b):
    """returns dict; 'local' True -> coordinates in bike frame."""
    g = {"x": 0.0, "y": 0.0, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "grumpy", "face": None, "look": (1, 0),
         "hands": [], "local": False, "gl": "up", "thumb": 0}
    if t < T_GLAND:
        if t < T_SLAP:
            p = eout(seg(t, 0, T_SLAP))
            g["x"], g["y"] = lerp(100, 150, p), GY - GR
            g["rot"] = 10 * p
            g["face"] = "glare"
        elif t < T_GHOP0:
            g["x"], g["y"] = 150, GY - GR
            g["rot"] = 10 * (1 - seg(t, T_SLAP, T_SLAP + 0.3))
            g["face"] = "glare"
            g["look"] = (1, -0.2)
        else:
            p = seg(t, T_GHOP0, T_GLAND)
            sw = to_world(b, *G_SEAT)
            g["x"] = lerp(150, sw[0], p)
            g["y"] = lerp(GY - GR, sw[1], p) - 230 * 4 * p * (1 - p)
            g["rot"] = 20 * math.sin(math.pi * p)
            g["ex"] = "smug"
        sx_, sy_ = squash(t, T_SLAP, 0.25, 0.12)
        g["sx"], g["sy"] = sx_, sy_
        if t < T_GHOP0:
            sw = to_world(b, 80, -166)
            g["hands"] = [(sw[0] - g["x"] - 4, sw[1] - g["y"])] if t >= T_SLAP - 0.08 else [(70 + 60 * seg(t, 0, T_SLAP), -20)]
            # rotate into body frame
            a = math.radians(-g["rot"])
            g["hands"] = [(hx * math.cos(a) - hy * math.sin(a), hx * math.sin(a) + hy * math.cos(a)) for hx, hy in g["hands"]]
        return g
    # seated (bike-local)
    g["local"] = True
    g["x"], g["y"] = G_SEAT
    g["hands"] = list(GRIP_H)
    sx_, sy_ = squash(t, T_GLAND, 0.3, 0.2)
    g["sx"], g["sy"] = sx_, sy_
    for t0 in T_TEST:
        s2 = squash(t, t0, 0.2, 0.15)
        if s2[1] < 1:
            g["sx"], g["sy"] = s2
    lift, sq = bounce_off(t)
    # expressions
    if t < T_HISS0 + 0.25:
        g["ex"] = "smug"; g["look"] = (1, 0.2)
    elif t < 2.25:
        g["ex"] = "shock"; g["look"] = (-1, 1)
    elif t < 2.95:
        g["ex"] = "angry"; g["look"] = (-1, 1)
    elif t < T_SHRUG0:
        g["ex"] = "suspicious"; g["look"] = (1, 0.4)
    elif t < T_SHRUG1 + 0.1:
        g["ex"] = "grumpy"; g["look"] = (1, 0.3)
        p = math.sin(math.pi * seg(t, T_SHRUG0, T_SHRUG1))
        g["hands"] = [(lerp(GRIP_H[0][0], -150, p), lerp(GRIP_H[0][1], -40, p)), (lerp(GRIP_H[1][0], 150, p), lerp(GRIP_H[1][1], -40, p))]
        g["y"] += -10 * p
    elif t < T_PUMP0 + 0.5:
        g["ex"] = "grumpy"; g["look"] = (1, 0.5)
    elif t < 5.45:
        g["ex"] = "smug"; g["look"] = (-1, 1)
    elif t < T_PEEK:
        g["ex"] = "shock"; g["look"] = (0, 1)
        g["y"] += 2 * math.sin(t * 50)
    elif t < T_HELP2:
        g["face"] = "laugh"
        if lift > 30:
            g["face"] = "bliss"
        g["sx"], g["sy"] = (1.05, 0.95) if sq < 0.95 else (g["sx"], g["sy"])
    elif t < T_OIL0:
        g["face"] = "bliss" if t < T_NOD else None
        g["ex"] = "smug"; g["look"] = (1, 0.6)
        if T_NOD <= t < T_NOD + 0.36:
            g["y"] += 14 * abs(math.sin((t - T_NOD) * math.pi / 0.18))
    elif t < T_PEDAL:
        g["ex"] = "smug"; g["look"] = (0.2, 1)
        if t > T_OIL1 + 0.15:
            g["ex"] = "angry"; g["look"] = (1, 0)
    elif t < T_GO:
        g["ex"] = "shock"; g["look"] = (1, 0)
        g["y"] += 4 * math.sin(t * 90)
    elif t < T_THUMB0:
        g["face"] = "wind"
        if t >= T_BACK1:
            g["face"] = "laugh"
    elif t < T_THUMB1:
        g["ex"] = "smug"; g["look"] = (1, 0.2)
        p = math.sin(math.pi * seg(t, T_THUMB0, T_THUMB1))
        g["hands"] = [GRIP_H[0], (lerp(GRIP_H[1][0], 150, p), lerp(GRIP_H[1][1], -70, p))]
        g["thumb"] = 2 if p > 0.3 else 0
    elif t < T_RIDE0:
        g["ex"] = "suspicious" if t < T_GNOD else "smug"
        g["look"] = (1, 0.3)
        if T_GNOD <= t < T_GNOD + 0.36:
            g["y"] += 12 * abs(math.sin((t - T_GNOD) * math.pi / 0.18))
    elif t < T_LAUNCH:
        g["ex"] = "angry"; g["look"] = (1, -0.3)
    elif t < T_LAND - 0.25:
        g["face"] = "laugh"
    elif t < T_REB1:
        g["ex"] = "shock"; g["look"] = (0, 1)
    elif t < T_LOOKB:
        g["ex"] = "smug"; g["gl"] = "down" if t >= T_COOL + 0.25 else "up"
        if T_COOL <= t < T_COOL + 0.3:
            p = math.sin(math.pi * seg(t, T_COOL, T_COOL + 0.3))
            g["hands"] = [GRIP_H[0], (lerp(GRIP_H[1][0], 40, p), lerp(GRIP_H[1][1], -150, p))]
    elif t < T_BELL:
        g["face"] = "laugh"; g["gl"] = "down"; g["look"] = (-1, 0)
        g["rot"] = -6
    elif t < T_LEAVE:
        g["ex"] = "smug"; g["gl"] = "down"; g["look"] = (-1, 0.2)
        if T_WAVE0 <= t < T_WAVE1 + 0.1:
            p = seg(t, T_WAVE0, T_WAVE1)
            g["hands"] = [GRIP_H[0], (60 + 30 * math.sin(p * math.pi * 4), -150 + 10 * math.cos(p * math.pi * 4))]
    else:
        g["ex"] = "smug"; g["gl"] = "down"; g["look"] = (1, 0)
    return g


# ================================================================ Nibbo state
def n_state(t, b):
    n = {"x": 760.0, "y": GY - NR, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "happy", "face": None, "look": (-1, 0),
         "hands": [], "coat": 0.0, "blink": False, "carry": None, "can": None, "docked": False}
    grip_w = to_world(b, GRIP[0] + 4, GRIP[1] - 2)
    if t < T_NREL:
        if t < T_SLAP:
            p = eout(seg(t, 0, T_SLAP))
            n["x"] = lerp(770, 690, p)
            n["rot"] = -12 * p
        else:
            n["x"] = 690
            n["rot"] = -12 * (1 - seg(t, T_SLAP, T_SLAP + 0.3))
        n["face"] = "frown"
        n["look"] = (-1, -0.3)
        if t >= T_GLAND:
            p = seg(t, T_GLAND, T_NREL)
            n["x"] = lerp(690, grip_w[0] + 95, p)
            n["y"] = lerp(GY - NR, grip_w[1] + 20, p)
            n["face"] = "gasp"
            n["rot"] = -30 * p
        hx, hy = grip_w[0] - n["x"], grip_w[1] - n["y"]
        if t < T_SLAP - 0.06:
            hx, hy = lerp(-60, hx, seg(t, 0, T_SLAP)), lerp(-10, hy, seg(t, 0, T_SLAP))
        a = math.radians(-n["rot"])
        n["hands"] = [(hx * math.cos(a) - hy * math.sin(a), hx * math.sin(a) + hy * math.cos(a))]
        sx_, sy_ = squash(t, T_SLAP, 0.25, 0.14)
        n["sx"], n["sy"] = sx_, sy_
        return n
    if t < T_NBONK:
        p = seg(t, T_NREL, T_NBONK)
        g0 = to_world(b_state(T_NREL), GRIP[0] + 4, GRIP[1] - 2)
        n["x"] = lerp(g0[0] + 95, PUMP_STAND - 40 - NR, p)
        n["y"] = lerp(g0[1] + 20, 1330, p) - 160 * 4 * p * (1 - p)
        n["rot"] = 600 * p
        n["face"] = "gasp"
        return n
    if t < T_NDOWN:
        p = ein(seg(t, T_NBONK + 0.08, T_NDOWN))
        n["x"] = PUMP_STAND - 40 - NR + 6
        n["y"] = lerp(1330, GY - NR, p)
        sq = max(0.0, 1 - (t - T_NBONK) / 0.12)
        n["sx"], n["sy"] = 1 - 0.3 * sq, 1 + 0.1 * sq
        n["ex"] = "dizzy"
        return n
    if t < T_NCARRY0:
        n["x"] = PUMP_STAND - 40 - NR + 6
        n["ex"] = "dizzy" if t < T_NIDEA else "wow"
        sx_, sy_ = squash(t, T_NDOWN, 0.25, 0.25)
        n["sx"], n["sy"] = sx_, sy_
        if t >= T_NGRAB:
            n["carry"] = "pump"
            n["hands"] = [(70, 10)]
        return n
    if t < T_NHOP:
        p = seg(t, T_NCARRY0, T_NCARRY1)
        n["x"] = lerp(PUMP_STAND - 40 - NR + 6, FPUMP - 120, eio(p))
        hop = abs(math.sin(p * math.pi * 3)) * 40 * (p < 1)
        n["y"] = GY - NR - hop
        n["face"] = "soft" if t < T_SLY1 else "sly"
        n["look"] = (-1, -0.5)
        n["carry"] = "pump"
        n["hands"] = [(70, 10)]
        if T_NCARRY1 <= t < T_SLY1:
            n["face"] = "soft"
            p2 = math.sin(math.pi * seg(t, T_NCARRY1, T_NCARRY1 + 0.4))
            n["carry"] = "pump_up"
            n["hands"] = [(lerp(70, 60, p2), lerp(10, -60, p2))]
        if t >= T_SLY1:
            n["carry"] = None
            n["look"] = (0, 0.3)
            n["face"] = "sly"
            rub = 8 * math.sin(t * 40)
            n["hands"] = [(-30 + rub, 60), (30 - rub, 60)]
        return n
    if t < 7.45:
        # on top of the pump handle
        hy = pump_handle_y(t)
        if t < T_PUMP0:
            p = seg(t, T_NHOP, T_PUMP0)
            n["x"] = lerp(FPUMP - 120, FPUMP, p)
            n["y"] = lerp(GY - NR, hy - NR * 0.92, p) - 120 * 4 * p * (1 - p)
            n["ex"] = "joy"
        else:
            n["x"] = FPUMP
            n["y"] = hy - NR * 0.92 - pump_hop(t)
            n["ex"] = "joy"
            n["face"] = "excited" if t < 5.6 else "sly"
            n["look"] = (-1, 0.6)
            if t >= T_EARS:
                n["face"] = "squish"
                n["hands"] = [(-NR * 0.98, -20), (NR * 0.98, -20)]
                n["y"] += 2 * math.sin(t * 60)
            if t >= T_PEEK:
                n["face"] = "deadpan"
                n["look"] = (-1, -0.5)
                n["hands"] = [(-NR * 0.98, -20), (NR * 0.98, -20)] if t < T_PEEK + 0.25 else []
        return n
    if t < T_NBACK0:
        # down beside the pump, then oil
        p = seg(t, 7.45, 7.75)
        n["x"] = lerp(FPUMP, FPUMP + 90, p)
        n["y"] = lerp(pump_handle_y(7.45) - NR * 0.92, GY - NR, p) - 90 * 4 * p * (1 - p)
        n["face"] = "frown"
        n["look"] = (-1, -0.5)
        if t >= 7.75:
            n["y"] = GY - NR
            n["hands"] = [(-70, 40), (70, 40)]  # arms crossed-ish
        if t >= T_CAN:
            n["face"] = "soft"
            n["look"] = (-1, -0.4)
            p2 = eback(seg(t, T_CAN, T_CAN + 0.25))
            n["can"] = ("hold", p2)
            n["hands"] = [(-90 * p2, -10)]
        if t >= T_NOD + 0.3:
            p3 = seg(t, T_NOD + 0.3, T_OIL0)
            n["x"] = lerp(FPUMP + 90, 470, eio(p3))
            n["y"] = GY - NR - abs(math.sin(p3 * math.pi * 2)) * 40
            n["can"] = ("hold", 1.0)
            n["face"] = "happy"
        if t >= T_OIL0:
            n["x"] = 470
            n["y"] = GY - NR
            n["face"] = "excited"
            n["look"] = (-1, 0.3)
            n["can"] = ("pour", seg(t, T_OIL0, T_OIL0 + 0.15) * (1 - seg(t, T_OIL1 - 0.1, T_OIL1)))
        return n
    if t < T_PEDAL:
        p = seg(t, T_NBACK0, T_NBACK1)
        n["x"] = lerp(470, 0, eio(p))
        n["y"] = GY - NR - 150 * 4 * p * (1 - p)
        n["ex"] = "joy"
        if t >= T_SLY2:
            n["face"] = "sly"
            n["look"] = (0.3, 0.3)
            rub = 8 * math.sin(t * 40)
            n["hands"] = [(-30 + rub, 60), (30 - rub, 60)]
        return n
    if t < T_BACK0:
        # oil spray + wind spin, black face, cough, stagger right
        n["x"] = 0
        n["coat"] = cl((t - T_PEDAL - 0.05) / 0.2)
        n["ex"] = "wow"
        if t < T_GONE:
            n["rot"] = -40 * math.sin((t - T_PEDAL) * 30) * (t < T_GO) + (-720 * seg(t, T_GO, T_GONE) if t >= T_GO else 0)
            n["x"] = -30 * seg(t, T_PEDAL, T_GO)
        else:
            n["x"] = -30
            n["blink"] = (int((t - T_GONE) * 4) % 3 == 1)
            if t >= 11.25:
                p = seg(t, 11.25, T_BACK0 - 0.02)
                n["x"] = lerp(-30, 560, eio(p))
                n["y"] = GY - NR - abs(math.sin(p * math.pi * 3)) * 30
        return n
    # ---------------- after the loop
    n["coat"] = 1.0
    if t < T_HELP3:
        n["x"] = 560
        n["rot"] = 10 * math.sin((t - T_BACK0) * 20) * math.exp(-(t - T_BACK0) * 4)
        n["blink"] = (int((t - T_BACK0) * 4) % 4 == 2)
        if t >= T_WIPE0:
            p = seg(t, T_WIPE0, T_WIPE1)
            n["coat"] = lerp(1.0, 0.45, p)
            n["face"] = "deadpan"
            n["look"] = (-1, 0)
            n["hands"] = [(-40 + 60 * math.sin(p * math.pi * 3), -10)] if p < 1 else []
        return n
    n["coat"] = 0.45
    if t < T_PUSH0:
        p = seg(t, T_DASH0, T_DASH1)
        n["x"] = lerp(560, 1350, ein(p))
        n["face"] = "sly" if t < T_DASH0 else None
        n["ex"] = "joy"
        return n
    if t < T_TIP + 0.1:
        p = seg(t, T_PUSH0, T_PUSH1)
        cx = crate_x(t)
        n["x"] = cx + 65 + NR + 4
        n["rot"] = -12
        n["ex"] = "joy"
        n["face"] = "excited"
        n["look"] = (-1, 0)
        n["hands"] = [(-NR - 8, 0), (-NR - 6, 30)]
        if t >= T_PUSH1:
            n["rot"] = 0
            n["hands"] = [(-NR - 10, -60)]
        return n
    if t < T_RUN0:
        n["x"] = CRATE_X + 65 + NR + 4
        n["face"] = "excited"
        n["look"] = (-1, -0.4)
        p = eback(seg(t, T_POINT0, T_POINT0 + 0.2))
        n["hands"] = [(-NR - 80 * p, -70 * p)]
        return n
    if t < T_LAND:
        p = seg(t, T_RUN0, T_RUN1)
        n["x"] = lerp(CRATE_X + 65 + NR + 4, NL_X, eio(p))
        n["y"] = GY - NR - abs(math.sin(p * math.pi * 2)) * 36
        n["face"] = "excited"
        n["look"] = (-1, -0.6)
        if t >= T_RUN1:
            n["face"] = "sly" if t < 15.0 else "excited"
            n["look"] = (-1, -0.8) if t >= 15.0 else (0.2, 0.2)
            p2 = eback(seg(t, T_RUN1 + 0.05, T_RUN1 + 0.3))
            n["hands"] = [(-NR - 40 * p2, -90 * p2), (NR + 40 * p2, -90 * p2)]
            if t >= 15.75:
                n["face"] = "gasp"
                n["look"] = (0, -1)
        return n
    # squashed under the tyre, squirts out to the dock
    if t < T_SQ1:
        p = eout(seg(t, T_LAND, T_SQ1))
        n["x"] = NL_X
        n["sy"] = lerp(1.0, 0.38, p)
        n["sx"] = lerp(1.0, 1.55, p)
        n["y"] = GY - NR * n["sy"]
        n["face"] = "squish"
        return n
    if t < T_SQUIRT1:
        p = seg(t, T_SQ1, T_SQUIRT1)
        n["x"] = lerp(NL_X, DOCK_A, eout(p))
        n["sx"] = lerp(1.35, 1.0, p)
        n["sy"] = lerp(0.6, 1.0, p)
        n["y"] = GY - NR * n["sy"] - 60 * math.sin(math.pi * p)
        n["rot"] = -540 * eout(p)
        n["ex"] = "wow"
        return n
    n["x"] = DOCK_A
    n["docked"] = True
    sx_, sy_ = squash(t, T_SQUIRT1, 0.3, 0.2)
    n["sx"], n["sy"] = sx_, sy_
    n["y"] = GY - NR * n["sy"]
    n["ex"] = "dizzy" if t < 17.6 else "happy"
    if t >= 17.6:
        n["face"] = "gasp" if t < T_BELL + 0.3 else "sad"
        n["look"] = (1, -0.2)
    if T_WIGGLE0 <= t < T_WIGGLE1:
        k = t - T_WIGGLE0
        n["rot"] = 12 * math.sin(k * 22)
        n["x"] += 6 * math.sin(k * 22)
        n["face"] = "squish"
        n["hands"] = [(-NR - 10, 30 + 10 * math.sin(k * 22)), (NR + 10, 30 - 10 * math.sin(k * 22))]
    if t >= T_WIGGLE1:
        n["face"] = "deadpan"
        n["look"] = (0, 0)
    if t >= T_SIGH:
        n["face"] = "sad"
        n["look"] = (0, 0.3)
        n["sy"] = 1 - 0.06 * math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.5))
    return n


def stroke_iv(i):
    if i + 1 < len(PUMP_T):
        return PUMP_T[i + 1] - PUMP_T[i]
    return 0.2


def pump_press(t):
    """0..1 how far the pump handle is pushed down."""
    for i, pt in enumerate(PUMP_T):
        iv = stroke_iv(i)
        if pt <= t < pt + iv:
            k = t - pt
            return math.sin(math.pi * min(1, k / min(0.14, iv * 0.8)))
    return 0.0


def pump_hop(t):
    for i, pt in enumerate(PUMP_T):
        iv = stroke_iv(i)
        if pt <= t < pt + iv:
            k = t - pt - min(0.14, iv * 0.8) * 0.5
            rest = iv - min(0.14, iv * 0.8) * 0.5
            if 0 < k < rest:
                return 70 * (iv / 0.3) * math.sin(math.pi * k / rest)
    if PUMP_T[0] - 0.25 <= t < PUMP_T[0]:
        return 0.0
    return 0.0


def pump_handle_y(t):
    return GY - 215 + 55 * pump_press(t)


def crate_x(t):
    if t < T_PUSH0:
        return 1350.0
    return lerp(1450, CRATE_X, eout(seg(t, T_PUSH0, T_PUSH1)))


# ================================================================ world
EXTRA_DEFS = (
    '<linearGradient id="csky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f93ea"/><stop offset="0.6" stop-color="#86c6f5"/><stop offset="1" stop-color="#d6f0ff"/></linearGradient>'
    '<linearGradient id="asph" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#55536a"/><stop offset="1" stop-color="#3e3c50"/></linearGradient>'
    '<linearGradient id="walk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9d4cc"/><stop offset="1" stop-color="#c4beb4"/></linearGradient>'
    '<linearGradient id="dirt74" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a06c43"/><stop offset="1" stop-color="#6e4429"/></linearGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#0a2a5a" stop-opacity="0"/><stop offset="1" stop-color="#0a2a5a" stop-opacity="0.24"/></radialGradient>'
)

SHOPS = [(-900, 360, 640, "#f4b6a2", "#d98a74", "red"), (-540, 330, 760, "#a8dccf", "#6fb8a6", "blue"),
         (-210, 400, 600, "#f6d98e", "#d8b25a", "green"), (190, 380, 820, "#c3b0ea", "#9a84cc", "yellow"),
         (570, 360, 640, "#f7b3c4", "#d98aa0", "teal"), (930, 420, 760, "#b6d9f2", "#82b4d8", "red"),
         (1350, 360, 620, "#f4c9a0", "#d8a274", "blue"), (1710, 400, 780, "#a8dccf", "#6fb8a6", "yellow"),
         (2110, 380, 640, "#f6d98e", "#d8b25a", "red")]
AWN = {"red": ("#e8463a", "#ffffff"), "blue": ("#3a7de8", "#ffffff"), "green": ("#3ab06a", "#ffffff"),
       "yellow": ("#ffc93a", "#ffffff"), "teal": ("#22b3a1", "#ffffff")}
BACK_Y = GY - 70     # where shop fronts meet the sidewalk


def shop(x, w, h, c1, c2, awn, k):
    top = BACK_Y - h
    o = [f'<rect x="{x}" y="{top}" width="{w}" height="{h+4}" fill="{c1}" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x}" y="{top}" width="{w*0.18:.0f}" height="{h+4}" fill="{c2}" opacity="0.45"/>',
         f'<rect x="{x-10}" y="{top-26}" width="{w+20}" height="30" rx="6" fill="{c2}" stroke="{OL}" stroke-width="6"/>']
    # upper windows
    for r in range(int((h - 320) / 150)):
        for c in range(3):
            wx = x + 40 + c * (w - 80) / 3 + 6
            wy = top + 40 + r * 150
            o.append(f'<rect x="{wx:.0f}" y="{wy}" width="{(w-80)/3-24:.0f}" height="96" rx="10" fill="#e9f6ff" stroke="{OL}" stroke-width="5"/>'
                     f'<path d="M{wx+10:.0f} {wy+80} l30 -60" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="0.8"/>'
                     f'<rect x="{wx-6:.0f}" y="{wy+92}" width="{(w-80)/3-12:.0f}" height="12" rx="4" fill="{c2}" stroke="{OL}" stroke-width="4"/>')
    # shop window + door at street level
    sw_y = BACK_Y - 230
    o.append(f'<rect x="{x+28}" y="{sw_y}" width="{w*0.55:.0f}" height="170" rx="8" fill="#cfe9fb" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{x+50} {sw_y+150} l60 -120 M{x+90} {sw_y+150} l30 -60" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity="0.75"/>')
    dx = x + w * 0.55 + 48
    o.append(f'<rect x="{dx:.0f}" y="{BACK_Y-210}" width="{w*0.45-76:.0f}" height="214" rx="6" fill="{c2}" stroke="{OL}" stroke-width="6"/>'
             f'<circle cx="{dx + 18:.0f}" cy="{BACK_Y-100}" r="7" fill="#ffd23a" stroke="{OL}" stroke-width="3"/>')
    # striped awning
    a1, a2 = AWN[awn]
    ay = sw_y - 70
    n = 7
    seg_w = (w * 0.55 + 40) / n
    for i in range(n):
        col = a1 if i % 2 == 0 else a2
        xx = x + 10 + i * seg_w
        o.append(f'<path d="M{xx:.1f} {ay} h{seg_w:.1f} l{seg_w*0.1:.1f} 56 q{-seg_w*0.6:.1f} 22 {-seg_w*1.1:.1f} 0z" fill="{col}"/>')
    o.append(f'<path d="M{x+10} {ay} h{w*0.55+40:.1f} l{seg_w*0.1:.1f} 56 ' +
             " ".join(f"q{-seg_w*0.55:.1f} 22 {-seg_w:.1f} 0" for _ in range(n)) + 'z" fill="none" stroke="' + OL + '" stroke-width="6" stroke-linejoin="round"/>')
    # icon sign above the window (no words)
    ic = ["coffee", "flower", "bread", "shirt", "cake", "book", "coffee", "flower", "bread"][k % 9]
    o.append(f'<g transform="translate({x + w*0.3:.0f} {ay - 52})">{shop_icon(ic)}</g>')
    return "".join(o)


def shop_icon(kind):
    base = f'<circle r="34" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
    if kind == "coffee":
        return base + f'<path d="M-16 -8 h28 v14 q0 12 -14 12 q-14 0 -14 -12z" fill="#b0703a" stroke="{OL}" stroke-width="4"/><path d="M12 -2 q10 0 10 8 q0 8 -10 8" fill="none" stroke="{OL}" stroke-width="4"/><path d="M-6 -16 q4 -6 0 -10 M4 -16 q4 -6 0 -10" stroke="#9a9aa8" stroke-width="3" fill="none"/>'
    if kind == "flower":
        return base + "".join(f'<circle cx="{12*math.cos(math.radians(a)):.1f}" cy="{12*math.sin(math.radians(a))-4:.1f}" r="8" fill="#ff7aa8" stroke="{OL}" stroke-width="3"/>' for a in range(0, 360, 72)) + f'<circle cx="0" cy="-4" r="6" fill="#ffd23a" stroke="{OL}" stroke-width="3"/><path d="M0 8 v16" stroke="#3a9a4a" stroke-width="4"/>'
    if kind == "bread":
        return base + f'<path d="M-22 10 q-2 -26 22 -26 q24 0 22 26z" fill="#e8a75a" stroke="{OL}" stroke-width="4"/><path d="M-10 -6 l6 10 M2 -10 l6 10 M14 -6 l4 8" stroke="#b0703a" stroke-width="3"/>'
    if kind == "shirt":
        return base + f'<path d="M-20 -14 l12 -6 q8 6 16 0 l12 6 l6 12 l-10 4 v18 h-32 v-18 l-10 -4z" fill="#3a7de8" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
    if kind == "cake":
        return base + f'<rect x="-18" y="-4" width="36" height="20" rx="4" fill="#ff9ac0" stroke="{OL}" stroke-width="4"/><path d="M-18 2 h36" stroke="#fff" stroke-width="4"/><circle cx="0" cy="-12" r="6" fill="#e8243a" stroke="{OL}" stroke-width="3"/>'
    return base + f'<rect x="-18" y="-16" width="36" height="30" rx="3" fill="#3ab06a" stroke="{OL}" stroke-width="4"/><path d="M0 -16 v30" stroke="{OL}" stroke-width="3"/>'


def lamp(x):
    y0 = BACK_Y + 20
    return (f'<rect x="{x-9}" y="{y0-560}" width="18" height="560" rx="6" fill="#4a5a72" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x} {y0-560} q0 -40 50 -40 h30" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M{x} {y0-560} q0 -40 50 -40 h30" fill="none" stroke="#4a5a72" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{x+60} {y0-604} h50 l-10 30 h-30z" fill="#fff3b0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="{x-18}" y="{y0-30}" width="36" height="34" rx="6" fill="#4a5a72" stroke="{OL}" stroke-width="5"/>')


def planter_tree(x):
    y0 = BACK_Y + 12
    return (tree(x, y0 - 50, 1.7) +
            f'<rect x="{x-60}" y="{y0-56}" width="120" height="62" rx="8" fill="#b0703a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x-60} {y0-40} h120" stroke="#8a5a3a" stroke-width="5"/>')


def bike_sign(x):
    y0 = BACK_Y + 10
    return (f'<rect x="{x-8}" y="{y0-420}" width="16" height="420" rx="5" fill="#8a96a8" stroke="{OL}" stroke-width="5"/>'
            f'<g transform="translate({x} {y0-450})"><rect x="-62" y="-62" width="124" height="124" rx="22" fill="#2a7de0" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="-26" cy="16" r="20" fill="none" stroke="#fff" stroke-width="7"/><circle cx="28" cy="16" r="20" fill="none" stroke="#fff" stroke-width="7"/>'
            f'<path d="M-26 16 L-6 -14 L18 -14 L28 16 M-6 -14 L4 16 L18 -14 M-12 -24 h14 M18 -14 l-4 -12 h10" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>')


def world_back(ctx, t):
    o = [f'<rect x="-1400" y="-600" width="4400" height="{BACK_Y+700}" fill="url(#csky)"/>',
         f'<circle cx="1180" cy="430" r="200" fill="url(#sunglow)"/><circle cx="1180" cy="430" r="64" fill="#fffbe6"/>',
         cloud(-300 + 12 * t, 520, 1.0), cloud(500 + 8 * t, 380, 0.8), cloud(1400 + 10 * t, 600, 0.9), cloud(2100 + 9 * t, 420, 1.0)]
    # far skyline
    sk = []
    for k, x in enumerate(range(-1300, 2900, 170)):
        h = 380 + 160 * math.sin(k * 1.7) + 90 * math.cos(k * 0.9)
        sk.append(f'<rect x="{x}" y="{BACK_Y-200-h:.0f}" width="150" height="{h+200:.0f}" fill="#a9cbe6"/>')
        if k % 3 == 0:
            sk.append(f'<rect x="{x+40}" y="{BACK_Y-240-h:.0f}" width="60" height="40" fill="#a9cbe6"/>')
    o.append("".join(sk))
    o.append(f'<rect x="-1400" y="{BACK_Y-700}" width="4400" height="700" fill="url(#haze)"/>')
    for k, (x, w, h, c1, c2, awn) in enumerate(SHOPS):
        o.append(shop(x, w, h, c1, c2, awn, k))
    o.append(planter_tree(-330))
    o.append(planter_tree(1270))
    o.append(lamp(-110))
    o.append(lamp(1530))
    o.append(bike_sign(40))
    # sidewalk + curb + road + cross-section
    o.append(f'<rect x="-1400" y="{BACK_Y}" width="4400" height="{GY-BACK_Y+14}" fill="url(#walk)" stroke="{OL}" stroke-width="5"/>')
    for x in range(-1400, 3000, 120):
        o.append(f'<path d="M{x} {BACK_Y+4} l-26 {GY-BACK_Y+8}" stroke="#b3ada3" stroke-width="4"/>')
    o.append(f'<path d="M-1400 {BACK_Y + 34} H3000" stroke="#b3ada3" stroke-width="3"/>')
    o.append(f'<rect x="-1400" y="{GY+12}" width="4400" height="36" fill="#a6a2ae" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-1400" y="{GY+48}" width="4400" height="200" fill="url(#asph)" stroke="{OL}" stroke-width="5"/>')
    for x in range(-1400, 3000, 260):
        o.append(f'<rect x="{x}" y="{GY+136}" width="140" height="16" rx="6" fill="#f3f0e8"/>')
    o.append(f'<rect x="-1400" y="{GY+248}" width="4400" height="1400" fill="url(#dirt74)"/>')
    rnd = random.Random(74)
    for k in range(70):
        x = rnd.uniform(-1300, 2800)
        y = rnd.uniform(GY + 300, GY + 1100)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(8,18):.0f}" ry="{rnd.uniform(4,9):.0f}" fill="#5e3a22" opacity="0.55"/>')
    # pipe + cable + rocks under the street
    py = GY + 420
    o.append(f'<path d="M-1400 {py} H3000" stroke="{OL}" stroke-width="74"/><path d="M-1400 {py} H3000" stroke="#aab4c0" stroke-width="60"/>'
             f'<path d="M-1400 {py-16} H3000" stroke="#dbe2ea" stroke-width="8"/>')
    for x in range(-1300, 3000, 420):
        o.append(f'<rect x="{x}" y="{py-40}" width="22" height="80" rx="4" fill="#8b96a4" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M-1400 {GY+330} Q 300 {GY+300} 900 {GY+360} T 3000 {GY+330}" fill="none" stroke="{OL}" stroke-width="20"/>'
             f'<path d="M-1400 {GY+330} Q 300 {GY+300} 900 {GY+360} T 3000 {GY+330}" fill="none" stroke="#e8a63a" stroke-width="10"/>')
    for (x, y, rx, ry) in [(120, GY + 560, 52, 32), (760, GY + 620, 64, 38), (1300, GY + 540, 40, 26), (-420, GY + 600, 46, 30)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    return "".join(o)


# ================================================================ props
def dock(x, state, t, clamp=0.0):
    """state: 'bike' (green + bike icon), 'empty' (red X), 'nibbo' (green, blinking)."""
    y0 = GY
    o = [f'<ellipse cx="{x}" cy="{y0-4}" rx="70" ry="12" fill="#8a8fa0" stroke="{OL}" stroke-width="5"/>',
         f'<path d="M{x-28} {y0-6} V{y0-296} Q {x-28} {y0-326} {x} {y0-326} Q {x+28} {y0-326} {x+28} {y0-296} V{y0-6}Z" fill="#5b6478" stroke="{OL}" stroke-width="6"/>',
         f'<path d="M{x-18} {y0-10} V{y0-290}" stroke="#7d879c" stroke-width="7" stroke-linecap="round"/>',
         f'<rect x="{x-20}" y="{y0-250}" width="40" height="36" rx="6" fill="#2c2f3e" stroke="{OL}" stroke-width="4"/>']
    if state == "empty":
        col = "#ff4a3a"
        icon = f'<path d="M{x-7} {y0-239} l14 14 M{x+7} {y0-239} l-14 14" stroke="#ff4a3a" stroke-width="5" stroke-linecap="round"/>'
    else:
        col = "#4ae06a"
        if state == "nibbo" and int(t * 3) % 2 == 1:
            col = "#2a8a3a"
        icon = f'<circle cx="{x-7}" cy="{y0-227}" r="5" fill="none" stroke="#4ae06a" stroke-width="3"/><circle cx="{x+8}" cy="{y0-227}" r="5" fill="none" stroke="#4ae06a" stroke-width="3"/><path d="M{x-7} {y0-227} l5 -8 h7 l3 8" fill="none" stroke="#4ae06a" stroke-width="3"/>'
    o.append(icon)
    o.append(f'<circle cx="{x}" cy="{y0-294}" r="17" fill="{col}" stroke="{OL}" stroke-width="5"/><circle cx="{x-5}" cy="{y0-299}" r="5" fill="#fff" opacity="0.7"/>')
    if col.startswith("#4a") or col.startswith("#ff"):
        o.append(f'<circle cx="{x}" cy="{y0-294}" r="34" fill="{col}" opacity="0.2"/>')
    return "".join(o)


def dock_clamp(x, p):
    """lap bar locking whatever sits in the dock (drawn in front)."""
    if p <= 0:
        return ""
    y = GY - 70 - 140 * (1 - eout(p))
    return (f'<rect x="{x-132}" y="{y-20:.1f}" width="264" height="40" rx="20" fill="#8a93a8" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="{x-118}" y="{y-12:.1f}" width="236" height="9" rx="4" fill="#c6ccda"/>'
            f'<rect x="{x-24}" y="{y-26:.1f}" width="48" height="52" rx="10" fill="#5b6478" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="{x}" cy="{y:.1f}" r="8" fill="#ffd23a" stroke="{OL}" stroke-width="3"/>')


def pump_stand(x):
    y0 = GY
    return (f'<rect x="{x-26}" y="{y0-250}" width="52" height="250" rx="10" fill="#2fa65a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-14}" y="{y0-240}" width="10" height="230" rx="4" fill="#5fd38a"/>'
            f'<circle cx="{x}" cy="{y0-280}" r="40" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-20}" y="{y0-300}" width="10" height="38" rx="3" fill="#2fa65a" stroke="{OL}" stroke-width="3"/><path d="M{x-28} {y0-302} h26" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M{x-15} {y0-262} q4 10 16 4" fill="none" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="{x+14}" cy="{y0-270}" r="14" fill="none" stroke="{OL}" stroke-width="6"/><circle cx="{x+14}" cy="{y0-270}" r="4" fill="{OL}"/>'
            f'<path d="M{x+26} {y0-200} q40 10 30 60 q-10 40 -40 30" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{x+26} {y0-200} q40 10 30 60 q-10 40 -40 30" fill="none" stroke="#3a3848" stroke-width="6" stroke-linecap="round"/>'
            f'<rect x="{x-50}" y="{y0-12}" width="100" height="14" rx="5" fill="#5b6478" stroke="{OL}" stroke-width="5"/>')


def floor_pump(x, yoff=0.0, handle_y=None, rot=0.0):
    y0 = GY + yoff
    hy = handle_y if handle_y is not None else y0 - 215
    return (f'<g transform="rotate({rot:.1f} {x:.1f} {y0:.1f})">'
            f'<rect x="{x-40}" y="{y0-14:.1f}" width="80" height="14" rx="6" fill="#3a3848" stroke="{OL}" stroke-width="5"/>'
            f'<line x1="{x}" y1="{y0-10:.1f}" x2="{x}" y2="{hy:.1f}" stroke="{OL}" stroke-width="12"/><line x1="{x}" y1="{y0-10:.1f}" x2="{x}" y2="{hy:.1f}" stroke="#c9d3de" stroke-width="5"/>'
            f'<rect x="{x-17}" y="{y0-160:.1f}" width="34" height="148" rx="10" fill="#e8463a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-9}" y="{y0-150:.1f}" width="7" height="128" rx="3" fill="#ff8a7a"/>'
            f'<circle cx="{x+20}" cy="{y0-60:.1f}" r="14" fill="#ffffff" stroke="{OL}" stroke-width="4"/><path d="M{x+20} {y0-60:.1f} l6 -8" stroke="#e8463a" stroke-width="3"/>'
            f'<rect x="{x-46}" y="{hy-12:.1f}" width="92" height="22" rx="11" fill="#2c2a38" stroke="{OL}" stroke-width="5"/></g>')


def hose(x0, y0, x1, y1, t, shake=0.0):
    mx = (x0 + x1) / 2
    j = 6 * shake * math.sin(t * 60)
    d = f"M{x0:.1f} {y0:.1f} C {x0-40:.1f} {GY-4+j:.1f}, {mx:.1f} {GY+6-j:.1f}, {x1+30:.1f} {GY-30:.1f} S {x1+6:.1f} {y1+30:.1f} {x1:.1f} {y1:.1f}"
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#3a3848" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="{x1-9:.1f}" y="{y1-9:.1f}" width="18" height="18" rx="4" fill="#c9d3de" stroke="{OL}" stroke-width="4"/>')


def oilcan(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<path d="M-26 -22 h40 v44 h-40z" fill="#e8463a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-6 -22 l-4 -14 h16 l-4 14z" fill="#c9d3de" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M14 -10 L58 -38" stroke="{OL}" stroke-width="11" stroke-linecap="round"/><path d="M14 -10 L58 -38" stroke="#c9d3de" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="-6" cy="2" r="9" fill="#ffd23a" stroke="{OL}" stroke-width="3"/><path d="M-10 4 q4 -12 8 0" fill="#231d2c"/>'
            f'<path d="M-30 -10 q-18 6 -4 26" fill="none" stroke="{OL}" stroke-width="6"/></g>')


def crate(x):
    y0 = GY
    return (f'<rect x="{x-65:.1f}" y="{y0-CRATE_H}" width="130" height="{CRATE_H}" rx="4" fill="#d29a5a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x-65:.1f} {y0-CRATE_H+8} L{x+65:.1f} {y0-8} M{x-65:.1f} {y0-8} L{x+65:.1f} {y0-CRATE_H+8}" stroke="#a8743a" stroke-width="7"/>'
            f'<rect x="{x-65:.1f}" y="{y0-CRATE_H}" width="130" height="{CRATE_H}" rx="4" fill="none" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x-58:.1f} {y0-CRATE_H+6} h116" stroke="#f0c48a" stroke-width="4"/>')


PL_HALF = math.hypot(PL_R - CRATE_X, PL_H - CRATE_H)


def plank(cx, ang, wob=0.0):
    py = GY - CRATE_H
    return (f'<g transform="translate({cx:.1f} {py:.1f}) rotate({ang + wob:.2f})">'
            f'<rect x="{-PL_HALF:.1f}" y="-20" width="{2*PL_HALF:.1f}" height="22" rx="5" fill="#c98a4a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{-PL_HALF+12:.1f} -13 h{2*PL_HALF-24:.1f}" stroke="#e8b07a" stroke-width="4"/>'
            f'<circle cx="{-PL_HALF+20:.1f}" cy="-9" r="3" fill="{OL}"/><circle cx="{PL_HALF-20:.1f}" cy="-9" r="3" fill="{OL}"/></g>')


def puddle(x, p):
    if p <= 0:
        return ""
    return (f'<ellipse cx="{x:.1f}" cy="{GY-2}" rx="{110*p:.1f}" ry="{16*p:.1f}" fill="#231d2c" stroke="{OL}" stroke-width="3"/>'
            f'<ellipse cx="{x-30*p:.1f}" cy="{GY-6}" rx="{30*p:.1f}" ry="{4*p:.1f}" fill="#8a7aa8" opacity="0.7"/>')


def skid(x0, x1, op):
    if op <= 0:
        return ""
    return f'<path d="M{x0:.1f} {GY+2} H{x1:.1f}" stroke="#2c2a38" stroke-width="10" stroke-linecap="round" opacity="{op*0.7:.2f}"/>'


def oil_spray(x, y, p, seed=7):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(18):
        a = math.radians(rnd.uniform(160, 215))
        v = rnd.uniform(500, 1100)
        tt = (p * 0.5 + rnd.uniform(0, 0.5)) % 1 * 0.35
        cx_ = x + v * math.cos(a) * tt
        cy_ = y + v * math.sin(a) * tt + 900 * tt * tt
        r = rnd.uniform(7, 15)
        o.append(f'<circle cx="{cx_:.1f}" cy="{cy_:.1f}" r="{r:.1f}" fill="#231d2c" opacity="{0.9:.2f}"/>')
    return "".join(o)


def dust_cloud(x, y, p, s=1.0, dirx=-1):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        d = (40 + 180 * eout(p)) * (0.5 + 0.12 * k)
        o.append(f'<circle cx="{x + dirx * d * s:.1f}" cy="{y - 20 - 40*p*k/6:.1f}" r="{(20 + 34*p)*s*(1-0.08*k):.1f}" fill="#efe8dc" stroke="#c8bca8" stroke-width="4" opacity="{(1-p)*0.95:.2f}"/>')
    return "".join(o)


# ================================================================ camera
CAMK = [  # (t, cx, zoom, ground line on screen)
    (0.0, 450, 1.38, 1480), (1.40, 450, 1.38, 1480), (1.80, 590, 1.28, 1480), (2.60, 590, 1.28, 1480),
    (3.30, 520, 1.40, 1480), (4.40, 520, 1.40, 1480), (5.40, 500, 1.35, 1500), (8.30, 500, 1.33, 1500),
    (8.70, 520, 1.38, 1480), (9.40, 420, 1.42, 1480), (9.95, 360, 1.36, 1480), (10.50, 360, 1.34, 1480),
    (10.85, 330, 1.30, 1480), (11.50, 330, 1.25, 1480), (12.15, 360, 1.30, 1480), (12.95, 360, 1.30, 1480),
    (13.40, 520, 1.12, 1480), (14.55, 540, 1.10, 1460), (15.15, 740, 0.98, 1390), (16.30, 840, 1.0, 1420),
    (17.10, 1040, 1.12, 1480), (18.60, 1040, 1.14, 1480), (19.40, 840, 1.45, 1500), (DUR, 830, 1.50, 1500),
]
CAMKEYS = [(k[0], (k[1], GY - (k[3] - 960) / k[2], k[2])) for k in CAMK]


def shakes():
    return [(T_SLAP, 6, 0.2), (T_GLAND, 8, 0.25), (T_NBONK, 10, 0.25), (T_B[1] + T_BD[1], 5, 0.2), (T_B[2] + T_BD[2], 8, 0.25),
            (T_GO, 9, 0.3), (T_BACK1, 7, 0.25), (T_TIP, 5, 0.2), (T_LAND, 16, 0.4), (T_SQUIRT1, 10, 0.3), (T_REB1, 8, 0.25)]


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
def rider(ctx, b, g, t):
    o = [f'<g transform="translate({b["rx"]:.1f} {b["ry"]:.1f}) rotate({b["th"]:.2f})">']
    o.append(bike_back(b["rr"], b["rsq"], b["flat"], b["ang"], b["blur"], b["oil"]))
    if g["local"]:
        o.append(grumpo_body(ctx, g, t))
    o.append(bike_front(b["crank"], b["bell"]))
    if g["local"]:
        o.append(g_arms(g))
    o.append('</g>')
    return "".join(o)


def counter_layer(t):
    if t < T_HELP1:
        return ""
    if t < T_HELP2:
        return counter(t, "1/3", "HELP", 1, 3, bump_t=T_HELP1)
    if t < T_HELP3:
        return counter(t, "2/3", "HELP", 2, 3, bump_t=T_HELP2)
    return counter(t, "3/3", "HELP", 3, 3, bump_t=T_HELP3)


def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    b = b_state(t)
    g = g_state(t, b)
    n = n_state(t, b)
    L = [world_back(ctx, t)]
    # docks + pump stand (behind everything on the sidewalk)
    L.append(dock(DOCK_B, "bike" if t < T_GO + 0.05 else "empty", t))
    L.append(dock(DOCK_A, "nibbo" if t >= T_SQUIRT1 + 0.08 else "empty", t))
    L.append(pump_stand(PUMP_STAND))
    # ground marks
    if t >= T_OIL0 + 0.1:
        L.append(puddle(RX0 + 118, eout(seg(t, T_OIL0 + 0.1, T_OIL1 + 0.3))))
    if t >= T_BACK0 + 0.2:
        L.append(skid(-700, PARK_X + 80, 1 - seg(t, 13.5, 14.5)))
    if t >= T_GO and t < 12.2:
        L.append(skid(RX0 - 100, RX0 + 120, 1 - seg(t, 11.0, 12.2)))
    # shadows
    if b["present"]:
        L.append(shadow(b["rx"], GY - 4 + (surf(b["rx"]) * -1 if t < T_LAUNCH else 0), b["rr"] * 1.0, cl(1 - b["lift"] / 300)))
        L.append(shadow(to_world(b, WB, 0)[0], GY - 4, 80, 0.8))
    if not g["local"]:
        L.append(shadow(g["x"], GY - 4, 120, cl(1 - (GY - GR - g["y"]) / 400)))
    if not n["docked"]:
        L.append(shadow(n["x"], GY - 4, 105 * n["sx"], cl(1 - (GY - NR - n["y"]) / 400)))
    # crate + plank
    if t >= T_PUSH0:
        cxr = crate_x(t)
        L.append(crate(cxr))
        ang = 0.0
        wob_ = 0.0
        if t >= T_TIP:
            ang = -math.degrees(math.atan2(CRATE_H, CRATE_X - PL_L)) * eio(seg(t, T_TIP, T_TIP + 0.14))
            wob_ = wob(t, T_TIP + 0.14, 0.4, 2.0, 40) + wob(t, T_LAUNCH, 0.6, 4.0, 45)
        L.append(plank(cxr, ang, wob_))
    # floor pump (part 1: behind/beside)
    pump_svg = ""
    hose_svg = ""
    if t < T_NGRAB:
        pump_svg = floor_pump(PUMP_STAND + 80)
    elif t < T_NHOP:
        hop = (GY - NR) - n["y"]
        up = 0.0
        if T_NCARRY1 <= t < T_SLY1:
            up = 70 * math.sin(math.pi * seg(t, T_NCARRY1, T_NCARRY1 + 0.4))
        pump_svg = floor_pump(n["x"] + 120 if t < T_SLY1 else FPUMP, -hop - up)
    else:
        rot = 0.0
        if t >= 7.45:
            rot = 90 * ein(seg(t, 7.45, 7.8))
            if t >= 7.8:
                rot = 90 + wob(t, 7.8, 0.3, 4, 40)
        pump_svg = floor_pump(FPUMP, 0, pump_handle_y(t) if t < 7.45 else None, rot)
        if T_PUMP0 - 0.2 <= t < 7.45:
            vw = to_world(b, -RIM * 0.6, -RIM * 0.75)
            hose_svg = hose(FPUMP - 20, GY - 30, vw[0], vw[1], t, pump_press(t))
    # characters: order
    chars = []
    if n["docked"]:
        chars = [("bike",), ("n",), ("g",)]
    elif T_LAND <= t < T_SQ1:
        chars = [("n",), ("bike",), ("g",)]
    elif t < T_GLAND:
        chars = [("bike",), ("g",), ("n",)]
    else:
        chars = [("bike",), ("g",), ("n",)]
    L.append(pump_svg if t >= 7.45 else "")
    for c in chars:
        if c[0] == "bike":
            if b["present"]:
                L.append(rider(ctx, b, g, t))
        elif c[0] == "g":
            if not g["local"]:
                L.append(grumpo_body(ctx, g, t) + g_arms(g))
        else:
            L.append(nibbo_body(ctx, n, t) + n_arms(n))
            if n["can"]:
                kind, pp = n["can"]
                hx, hy = l2w(n, *n["hands"][0]) if n["hands"] else (n["x"] - 90, n["y"])
                if kind == "hold":
                    L.append(f'<g transform="translate({hx:.1f} {hy:.1f}) scale(-1.5 1.5) scale({min(1, pp):.2f})">{oilcan(0, -6, -10)}</g>')
                else:
                    L.append(f'<g transform="translate({hx:.1f} {hy:.1f}) scale(-1.5 1.5)">{oilcan(0, -6, -10 + 70 * pp)}</g>')
            if n["docked"]:
                L.append(dock_clamp(DOCK_A, seg(t, T_SQUIRT1 - 0.03, T_SQUIRT1 + 0.12)))
    if t < 7.45:
        L.append(pump_svg)
    L.append(hose_svg)

    FX = []
    # oil stream
    if n["can"] and n["can"][0] == "pour" and n["can"][1] > 0.5:
        hx, hy = l2w(n, *n["hands"][0]) if n["hands"] else (n["x"] - 90, n["y"])
        a = math.radians(-10 + 70 * n["can"][1])
        tipx, tipy = hx - 1.5 * (58 * math.cos(a) + 38 * math.sin(a)), hy - 9 + 1.5 * (58 * math.sin(a) - 38 * math.cos(a))
        cwx, cwy = to_world(b, 70, -4)
        wv = 6 * math.sin(t * 30)
        FX.append(f'<path d="M{tipx:.1f} {tipy:.1f} Q {tipx - 20 + wv:.1f} {tipy + 30:.1f} {cwx:.1f} {cwy:.1f}" fill="none" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
                  f'<path d="M{tipx:.1f} {tipy:.1f} Q {tipx - 20 + wv:.1f} {tipy + 30:.1f} {cwx:.1f} {cwy:.1f}" fill="none" stroke="#231d2c" stroke-width="9" stroke-linecap="round"/>')
        for k in range(4):
            q = ((t * 2.5 + k / 4) % 1)
            FX.append(f'<circle cx="{cwx + 10 - 30*q:.1f}" cy="{cwy + 10 + 60*q*q*3:.1f}" r="{8-4*q:.1f}" fill="#231d2c"/>')
    if T_SLAP <= t < T_SLAP + 0.3:
        p = seg(t, T_SLAP, T_SLAP + 0.3)
        sw = to_world(b, 80, -166)
        FX.append(impact(sw[0], sw[1], p))
        FX.append(impact(grip_w(b)[0], grip_w(b)[1], p))
    if T_SLAP <= t < T_SLAP + 0.5:
        FX.append(symbol(g["x"], g["y"] - 170, "!", seg(t, T_SLAP, T_SLAP + 0.5)))
        FX.append(symbol(n["x"], n["y"] - 160, "!", seg(t, T_SLAP + 0.03, T_SLAP + 0.53)))
    if T_ZAP0 <= t < T_ZAP1:
        op = seg(t, T_ZAP0, T_ZAP0 + 0.1) * (1 - seg(t, T_ZAP1 - 0.1, T_ZAP1))
        FX.append(zap(g["x"] + 70, n["x"] - 60, (g["y"] + n["y"]) / 2 - 30, t, op))
    if T_GLAND <= t < T_GLAND + 0.3:
        sw = to_world(b, 80, -160)
        FX.append(impact(sw[0], sw[1], seg(t, T_GLAND, T_GLAND + 0.3)))
    if T_NREL <= t < T_NBONK:
        FX.append(speed_lines(n["x"], n["y"], 10, 0.9))
    if T_HISS0 <= t < T_HISS1 + 0.4:
        vw = to_world(b, -RIM * 0.6, -RIM * 0.75)
        for k in range(3):
            FX.append(puff(vw[0] - 20, vw[1] - 10, cl((t - T_HISS0 - k * 0.15) / 0.55), 0.55))
    if T_NBONK <= t < T_NBONK + 0.3:
        FX.append(impact(PUMP_STAND - 30, 1330, seg(t, T_NBONK, T_NBONK + 0.3)))
    if T_NBONK + 0.1 <= t < T_NIDEA:
        FX.append(stars_ring(n["x"], n["y"] - 120, t, 70))
    if T_NIDEA <= t < T_NIDEA + 0.45:
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, T_NIDEA, T_NIDEA + 0.45)))
    if 2.95 <= t < 3.45:
        gw = to_world(b, *G_SEAT)
        FX.append(symbol(gw[0] + 20, gw[1] - 175, "?", seg(t, 2.95, 3.45), "#2a6ad6"))
    if T_SLY1 <= t < T_SLY1 + 0.35:
        FX.append(glint(n["x"] + 50, n["y"] - 40, seg(t, T_SLY1, T_SLY1 + 0.35), 0.9))
    if T_PUMP0 <= t < T_PUMP1:
        for i, pt in enumerate(PUMP_T):
            if pt <= t < pt + 0.3:
                vw = to_world(b, 0, -b["rr"])
                FX.append(f'<path d="M{vw[0]-b["rr"]*0.7:.1f} {vw[1]+20:.1f} a{b["rr"]*0.8:.1f} {b["rr"]*0.8:.1f} 0 0 1 {b["rr"]*1.4:.1f} 0" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{1-seg(t, pt, pt+0.3):.2f}"/>')
    if T_EARS <= t < T_PEEK:
        FX.append(sweat(n["x"] + 80, n["y"] - 80, ((t - T_EARS) * 2.4) % 1))
        vw = to_world(b, 0, 0)
        for k in range(3):
            a = math.radians(-60 + k * 60)
            r = b["rr"] + 30 + 8 * math.sin(t * 30 + k)
            FX.append(f'<path d="M{vw[0] + r*math.cos(a+3.6):.1f} {vw[1] + r*math.sin(a+3.6):.1f} l{-14*math.cos(a+3.6):.1f} {-14*math.sin(a+3.6):.1f}" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>')
    for t0, d in zip(T_B, T_BD):
        if t0 + d * 0.3 <= t < t0 + d * 0.3 + 0.7:
            gw = to_world(b, *G_SEAT)
            FX.append(heart(gw[0] + 120, gw[1] - 90, seg(t, t0 + d * 0.3, t0 + d * 0.3 + 0.7), 1.0))
    if T_CAN + 0.15 <= t < T_CAN + 0.5 and n["hands"]:
        hx, hy = l2w(n, *n["hands"][0])
        FX.append(glint(hx - 20, hy - 30, seg(t, T_CAN + 0.15, T_CAN + 0.5), 0.8))
    if T_SLY2 <= t < T_SLY2 + 0.3:
        FX.append(glint(n["x"] + 50, n["y"] - 40, seg(t, T_SLY2, T_SLY2 + 0.3), 0.9))
    if T_PEDAL <= t < T_GO + 0.1:
        rw = to_world(b, 0, 0)
        FX.append(oil_spray(rw[0] - 60, GY - 60, (t * 3) % 1, int(t * 20)))
        FX.append(smoke(rw[0] - 40, GY - 20, (t * 2.5) % 1))
        FX.append(spin_arcs(rw[0], rw[1], b["rr"] + 20, t, 0.8))
    if T_GO <= t < T_GO + 0.6:
        FX.append(dust_cloud(RX0 - 40, GY - 10, seg(t, T_GO, T_GO + 0.6), 1.3, -1))
    if T_GO <= t < T_GONE:
        FX.append(speed_lines(b["rx"] - 120, b["ry"] - 120, 0, 1.0))
        FX.append(speed_lines(b["rx"] - 160, b["ry"] + 20, 0, 1.0))
    if 10.95 <= t < 11.5:
        FX.append(smoke(n["x"], n["y"] - 20, seg(t, 10.95, 11.5)))
    if T_BACK0 <= t < T_BACK1:
        FX.append(speed_lines(b["rx"] - 140, b["ry"] - 140, 0, 1 - seg(t, T_BACK1 - 0.2, T_BACK1)))
        FX.append(speed_lines(b["rx"] - 180, b["ry"] + 10, 0, 1 - seg(t, T_BACK1 - 0.2, T_BACK1)))
    if T_BACK1 - 0.2 <= t < T_BACK1 + 0.5:
        FX.append(dust_cloud(PARK_X + 60, GY - 10, seg(t, T_BACK1 - 0.2, T_BACK1 + 0.5), 1.1, -1))
    if T_THUMB0 + 0.15 <= t < T_THUMB0 + 0.5:
        bb_ = dict(g)
        gw = to_world(b, G_SEAT[0] + 150, G_SEAT[1] - 110)
        FX.append(glint(gw[0] + 10, gw[1] - 10, seg(t, T_THUMB0 + 0.15, T_THUMB0 + 0.5), 0.8))
    if T_HELP3 - 0.1 <= t < T_HELP3 + 0.3:
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, T_HELP3 - 0.1, T_HELP3 + 0.3)))
    if T_DASH0 <= t < T_DASH1 + 0.1:
        FX.append(speed_lines(n["x"] - 120, n["y"], 0, 1.0))
    if T_TIP + 0.12 <= t < T_TIP + 0.5:
        FX.append(dust_cloud(PL_L + 20, GY - 6, seg(t, T_TIP + 0.12, T_TIP + 0.5), 0.6, -1))
    if T_RUN1 + 0.3 <= t < T_RUN1 + 0.65:
        FX.append(glint(n["x"] + 50, n["y"] - 40, seg(t, T_RUN1 + 0.3, T_RUN1 + 0.65), 0.9))
    if T_RIDE0 + 0.15 <= t < T_LAUNCH:
        FX.append(speed_lines(b["rx"] - 130, b["ry"] - 60, b["th"], 0.9))
    if T_LAUNCH <= t < T_LAND:
        FX.append(spin_arcs(b["rx"] + 100, b["ry"] - 100, 260, t, 0.5))
    if 15.6 <= t < T_LAND:
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, 15.6, T_LAND)))
    if T_LAND <= t < T_LAND + 0.4:
        FX.append(impact(NL_X, GY - 2 * NR * 0.6, seg(t, T_LAND, T_LAND + 0.4)))
    if T_SQ1 <= t < T_SQUIRT1:
        FX.append(speed_lines(n["x"] + 120, n["y"], 180, 1.0))
        FX.append(dust_cloud(n["x"] + 60, GY - 6, seg(t, T_SQ1, T_SQUIRT1 + 0.3), 0.6, 1))
    if T_SQUIRT1 <= t < T_SQUIRT1 + 0.35:
        FX.append(impact(DOCK_A, GY - 120, seg(t, T_SQUIRT1, T_SQUIRT1 + 0.35), "#c8ffd0"))
    if T_SQUIRT1 + 0.1 <= t < 17.6:
        FX.append(stars_ring(n["x"], n["y"] - 125, t, 72))
    if T_REB1 <= t < T_REB1 + 0.5:
        FX.append(dust_cloud(REB_P[0], GY - 6, seg(t, T_REB1, T_REB1 + 0.5), 1.0, -1))
    if T_COOL + 0.25 <= t < T_COOL + 0.6:
        gw = to_world(b, G_SEAT[0] + 30, G_SEAT[1] + 10)
        FX.append(glint(gw[0], gw[1], seg(t, T_COOL + 0.25, T_COOL + 0.6), 1.0))
    if T_BELL <= t < T_BELL + 0.65:
        bw = to_world(b, 236, -190)
        p = seg(t, T_BELL, T_BELL + 0.65)
        for k in range(2):
            r = 30 + 60 * ((p * 2 + k * 0.5) % 1)
            FX.append(f'<path d="M{bw[0] - r*0.7:.1f} {bw[1] - r*0.7:.1f} a{r:.1f} {r:.1f} 0 0 1 {r*1.4:.1f} 0" fill="none" stroke="#ffd23a" stroke-width="7" stroke-linecap="round" opacity="{1 - ((p*2 + k*0.5) % 1):.2f}"/>')
    if T_LEAVE <= t < T_LEAVE + 0.6:
        FX.append(dust_cloud(REB_P[0] + 40, GY - 6, seg(t, T_LEAVE, T_LEAVE + 0.6), 1.0, -1))
    if T_WIGGLE0 <= t < T_WIGGLE1:
        FX.append(sweat(n["x"] - 90, n["y"] - 80, ((t - T_WIGGLE0) * 2.4) % 1))
    if T_SIGH <= t < T_SIGH + 0.6:
        FX.append(puff(n["x"] + 10, n["y"] + 30, seg(t, T_SIGH, T_SIGH + 0.6), 0.35))
    L.extend(FX)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#bfe2fb"/>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "1 bike left, so Nibbo", "OFFERS TO HELP"), counter_layer(t))


def grip_w(b):
    return to_world(b, GRIP[0] + 4, GRIP[1] - 2)


# ================================================================ sound
def build_sfx():
    for k in range(int(DUR / 2.4) + 1):
        sfx(k * 2.4, "wind", 0.06, 1.3)
    sfx(0.0, "whoosh", 0.5, 1.2); sfx(0.03, "whoosh", 0.45, 1.6)
    sfx(T_SLAP, "slap", 0.9, 1.0); sfx(T_SLAP + 0.02, "slap", 0.8, 1.4)
    sfx(T_SLAP + 0.05, "gasp", 0.45, 0.9); sfx(T_SLAP + 0.08, "gasp", 0.4, 1.7)
    sfx(T_ZAP0, "zap", 0.6, 1.0); sfx(T_ZAP0 + 0.25, "growl", 0.45, 1.0)
    sfx(T_GHOP0, "hop", 0.6, 0.9); sfx(T_GHOP0 + 0.05, "whoosh", 0.4, 1.0)
    sfx(T_GLAND, "thud", 0.9, 0.8); sfx(T_GLAND + 0.01, "creak", 0.6, 1.0)
    sfx(T_GLAND + 0.04, "boing", 0.7, 0.9)
    sfx(T_GLAND + 0.06, "tire_hiss", 1.0, 1.0)
    sfx(T_NREL - 0.04, "yelp", 0.6, 1.8); sfx(T_NREL, "whoosh", 0.6, 1.4)
    sfx(T_NBONK, "bonk", 1.0, 1.1); sfx(T_NBONK + 0.02, "clank", 0.6, 1.2)
    sfx(T_NBONK + 0.1, "squeak_slide", 0.5, 1.4); sfx(T_NDOWN, "thud", 0.5, 1.5)
    sfx(T_NBONK + 0.15, "tweet", 0.3, 1.3)
    sfx(1.95, "gasp", 0.5, 0.85)
    sfx(T_TEST[0], "squish", 0.5, 0.8); sfx(T_TEST[1], "squish", 0.5, 0.75); sfx(T_TEST[0] + 0.1, "grumble", 0.6, 1.0)
    sfx(T_NIDEA, "alert", 0.5, 1.6)
    sfx(T_NGRAB, "clank", 0.4, 1.6)
    for k in range(3):
        sfx(T_NCARRY0 + k * 0.17, "hop", 0.35, 1.5 + 0.1 * k)
    sfx(T_HELP1, "ding", 0.45, 1.3); sfx(T_HELP1 + 0.05, "innocent_whistle", 0.4, 1.1)
    sfx(2.95, "blip", 0.4, 0.8)
    sfx(T_SHRUG0, "grumble", 0.4, 1.2)
    sfx(T_SLY1, "laugh", 0.35, 1.8); sfx(T_SLY1 + 0.05, "shine", 0.3, 1.4)
    sfx(T_NHOP, "hop", 0.45, 1.6)
    sfx(T_PUMP0 - 0.15, "lock_click", 0.5, 1.2)
    for i, pt in enumerate(PUMP_T):
        sfx(pt, "pump", 0.55 + 0.03 * i, 1.0 + 0.05 * i)
        sfx(pt + 0.04, "inflate", 0.25 + 0.02 * i, 0.8 + 0.06 * i)
    sfx(5.2, "stretch", 0.4, 0.9); sfx(5.7, "stretch", 0.45, 0.8)
    sfx(5.6, "gasp", 0.5, 0.85)
    sfx(T_EARS, "creak", 0.6, 0.6); sfx(T_EARS + 0.3, "stretch", 0.5, 0.7); sfx(T_EARS + 0.55, "creak", 0.5, 0.7)
    sfx(T_EARS + 0.1, "suspense", 0.45, 1.0)
    sfx(T_PEEK, "blip_down", 0.4, 0.9)
    for i, (t0, d) in enumerate(zip(T_B, T_BD)):
        sfx(t0 - 0.05, "boing", 0.8, 0.8 - 0.06 * i); sfx(t0, "rubber_bump", 0.4, 0.9)
        sfx(t0 + 0.08, "laugh", 0.45, 0.95 + 0.04 * i)
    sfx(T_B[-1] + T_BD[-1], "boing", 0.6, 0.7)
    sfx(7.45, "hop", 0.4, 1.4); sfx(7.75, "thud", 0.3, 1.6); sfx(7.8, "clank", 0.5, 1.0)
    sfx(T_CAN, "pop", 0.6, 1.2); sfx(T_CAN + 0.05, "shine", 0.4, 1.3)
    sfx(T_NOD, "squeak", 0.4, 0.9); sfx(T_NOD + 0.18, "squeak", 0.4, 0.95)
    for k in range(2):
        sfx(T_NOD + 0.32 + k * 0.2, "hop", 0.3, 1.6)
    for k in range(5):
        sfx(T_OIL0 + 0.05 + k * 0.12, "glug", 0.5, 0.8 + 0.05 * k)
    sfx(T_OIL0 + 0.1, "pour", 0.5, 0.6)
    sfx(T_OIL1 - 0.1, "drip", 0.4, 0.8)
    sfx(T_NBACK0, "hop", 0.45, 1.5)
    sfx(T_SLY2, "laugh", 0.35, 1.85); sfx(T_SLY2 + 0.03, "shine", 0.3, 1.5)
    sfx(T_PEDAL, "chain_whir", 0.8, 1.0); sfx(T_PEDAL + 0.02, "tire_screech", 0.7, 0.9)
    sfx(T_PEDAL + 0.05, "splat", 0.7, 1.4); sfx(T_PEDAL + 0.12, "splat", 0.5, 1.7); sfx(T_PEDAL + 0.2, "squirt", 0.6, 1.0)
    sfx(T_PEDAL + 0.1, "gasp", 0.5, 1.8)
    sfx(T_GO, "launch", 0.8, 1.0); sfx(T_GO + 0.02, "zoom", 0.8, 1.1); sfx(T_GO + 0.05, "whoosh", 0.7, 0.8)
    sfx(T_GO + 0.1, "yelp", 0.5, 0.9)
    sfx(T_GO + 0.15, "whirr", 0.4, 1.6)
    sfx(10.95, "poof", 0.5, 1.4); sfx(11.0, "mff", 0.4, 1.7)
    sfx(11.3, "hop", 0.3, 1.6); sfx(11.42, "hop", 0.3, 1.7)
    sfx(T_BACK0 - 0.1, "zoom", 0.7, 0.9); sfx(T_BACK0, "laugh", 0.6, 0.9)
    sfx(T_BACK1 - 0.15, "tire_screech", 0.8, 1.1); sfx(T_BACK1, "thud", 0.4, 1.2)
    sfx(T_THUMB0, "ding", 0.4, 1.6); sfx(T_THUMB0 + 0.05, "shine", 0.3, 1.2)
    sfx(T_WIPE0, "rub_squeak", 0.4, 1.3); sfx(T_WIPE0 + 0.2, "rub_squeak", 0.4, 1.4)
    sfx(T_HELP3 - 0.1, "alert", 0.45, 1.7); sfx(T_HELP3, "ding", 0.4, 1.4)
    sfx(T_DASH0, "zip", 0.7, 1.2)
    sfx(T_PUSH0, "drag", 0.7, 1.2)
    sfx(T_PUSH1, "thunk", 0.6, 1.1)
    sfx(T_TIP + 0.12, "thunk", 0.8, 0.9); sfx(T_TIP + 0.14, "twang", 0.4, 1.4)
    sfx(T_POINT0, "squeak", 0.4, 1.6)
    sfx(T_GNOD, "grumble", 0.4, 1.1)
    for k in range(3):
        sfx(T_RUN0 + k * 0.12, "hop", 0.3, 1.6 + 0.05 * k)
    sfx(T_RUN1 + 0.3, "laugh", 0.35, 1.9); sfx(T_RUN1 + 0.32, "shine", 0.3, 1.5)
    sfx(T_RIDE0, "chain_whir", 0.7, 1.1); sfx(T_RIDE0 + 0.15, "zoom", 0.5, 1.0)
    sfx(T_RIDE0 + 0.25, "creak", 0.6, 0.8)
    sfx(T_LAUNCH, "sproing", 0.7, 0.9); sfx(T_LAUNCH, "whoosh", 0.6, 0.9); sfx(T_LAUNCH + 0.05, "twang", 0.5, 1.1)
    sfx(T_LAUNCH + 0.1, "laugh", 0.6, 0.85)
    sfx(15.6, "gasp", 0.6, 1.8); sfx(15.65, "fall_whistle", 0.5, 1.2)
    sfx(T_LAND, "boing", 1.1, 0.6); sfx(T_LAND, "squish", 0.8, 1.0); sfx(T_LAND + 0.02, "pancake", 0.7, 1.0)
    sfx(T_LAND + 0.05, "yelp", 0.5, 2.0)
    sfx(T_SQ1, "slide_up", 0.6, 1.5); sfx(T_SQ1 + 0.02, "whoosh", 0.6, 1.4); sfx(T_SQ1 + 0.03, "boing", 0.6, 1.2)
    sfx(T_SQUIRT1, "thud", 0.6, 1.3); sfx(T_SQUIRT1 + 0.05, "clank", 0.8, 0.9); sfx(T_SQUIRT1 + 0.1, "lock_click", 0.9, 0.9)
    sfx(T_SQUIRT1 + 0.25, "beep", 0.6, 1.2); sfx(T_SQUIRT1 + 0.4, "beep", 0.6, 1.5)
    sfx(T_SQUIRT1 + 0.3, "tweet", 0.3, 1.3)
    sfx(T_REB1, "thud", 0.7, 0.9); sfx(T_REB1 + 0.02, "boing", 0.6, 0.85)
    sfx(T_COOL + 0.2, "click", 0.6, 1.0); sfx(T_COOL + 0.22, "cool", 0.6, 1.0)
    sfx(T_LOOKB, "laugh", 0.8, 0.85)
    sfx(T_BELL, "bike_bell", 0.9, 1.0)
    sfx(T_WAVE0, "whoosh", 0.3, 1.6)
    sfx(T_LEAVE, "chain_whir", 0.5, 1.0)
    for k in range(4):
        sfx(T_LEAVE + 0.1 + k * 0.35, "boing", 0.35 - 0.05 * k, 0.9)
    sfx(T_WIGGLE0, "strain", 0.5, 1.7); sfx(T_WIGGLE0 + 0.3, "clank", 0.4, 1.3); sfx(T_WIGGLE0 + 0.55, "clank", 0.4, 1.4)
    sfx(T_WIGGLE0 + 0.2, "beep", 0.4, 1.5)
    sfx(T_SIGH, "deflate", 0.3, 1.8); sfx(T_SIGH + 0.4, "beep", 0.4, 1.2)
