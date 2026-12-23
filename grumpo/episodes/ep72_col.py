"""Grumpo & Nibbo — Episode 72: 100 Miles of Sand, 1 Sip of Water (desert, 60 fps).

Side view of a scorching desert (buttes, dunes, heat shimmer, round barrel cactus, sand cross-section with a
fossil fish). 1 thing, 2 people: a half-buried water bottle with ONE sip left.
Structure B' (mirage + chase): mirage hint -> chase loop around the cactus -> blind grab.
  - Both crawl in parched, see the bottle, leap, bonk heads mid-air; the bottle pops up into Grumpo's hands.
  - Grumpo uncaps it, eyes closed, about to sip. Nibbo spots a shimmering oasis MIRAGE behind him and points.
  - Grumpo drools, tosses the bottle over his shoulder (Nibbo catches it) and dives into the "lake" ->
    the mirage pops and he plunges head-first into a sand dune, bottom wiggling.
  - Nibbo hugs the bottle, about to drink - Grumpo bursts out of the dune, fuming. Chase: two loops around the
    barrel cactus (front/back depth). Nibbo hides behind the cactus; Grumpo charges eyes-shut and bear-hugs
    the CACTUS -> pincushion, yelps, rockets up and crash-lands.
  - The landing quake bounces the bottle out of Nibbo's hands: it lands upside down in the sand, glug-glug,
    the water vanishes into the sand and dries with a hiss. Both lick the wet sand -> sandy tongues, bleh.
  - Tumbleweed rolls by. Grumpo shakes the bottle over his mouth: ONE last drop... evaporates before it lands.
    Both faint flat. Ending: both lose.
Hook: "100 miles of sand," / "1 SIP OF WATER". No counter.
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



# ================================================================ episode 72: extra faces
SANDC = "#e0b36a"


def g_face4(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """desert faces: parched, drool, ouch, lick, gbleh, gdead. Falls back to earlier sets."""
    if kind not in ("parched", "drool", "gwant", "ouch", "lick", "gbleh", "gdead"):
        if kind in ("puff", "blow"):
            return g_face3(x, y, s, rot, sx, sy, kind, t, look)
        return g_face2(x, y, s, rot, sx, sy, kind, t, look)
    ink, base = INK, "#9466e0"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    tongue = lambda y0, L, w=15: (f'<path d="M{-w} {y0} Q {-w-2} {y0+L} 0 {y0+L+4} Q {w+2} {y0+L} {w} {y0}Z" fill="#ff7a8a" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/>'
                                  f'<path d="M0 {y0+4} v{L*0.6:.0f}" stroke="#d94a64" stroke-width="3" stroke-linecap="round"/>')
    if kind == "parched":
        wav = 3 * math.sin(t * 9)
        o.append(f'<ellipse cx="-38" cy="18" rx="17" ry="18" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="18" rx="17" ry="18" fill="#fff" stroke="#221c2e" stroke-width="3"/>' if False else "")
        o.append(f'<circle cx="{-34+lx*6:.1f}" cy="{26+ly*4:.1f}" r="9" fill="{ink}"/><circle cx="{34+lx*6:.1f}" cy="{26+ly*4:.1f}" r="9" fill="{ink}"/>' if False else "")
        o.append(f'<path d="M-62 18 h48 v-26 h-48z M14 18 h48 v-26 h-48z" fill="{base}"/>'
                 f'<path d="M-58 16 q20 6 40 0 M18 16 q20 6 40 0" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-72 -16 Q -46 -30 -18 -26 M72 -16 Q 46 -30 18 -26" fill="none" stroke="{ink}" stroke-width="13" stroke-linecap="round"/>'
                 f'<path d="M-32 60 Q 0 52 32 60 Q 28 90 0 90 Q -28 90 -32 60Z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 + f'<g transform="rotate({wav:.1f} 0 70)">' + tongue(70, 48) + '</g>')
    elif kind in ("drool", "gwant"):
        o.append(cover)
        for cx in (-38, 38):
            o.append(f'<ellipse cx="{cx}" cy="14" rx="22" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                     f'<circle cx="{cx+lx*8:.1f}" cy="{16+ly*9:.1f}" r="14" fill="{ink}"/>'
                     f'<circle cx="{cx+lx*8-5:.1f}" cy="{16+ly*9-6:.1f}" r="5" fill="#fff"/><circle cx="{cx+lx*8+5:.1f}" cy="{16+ly*9+5:.1f}" r="2.5" fill="#fff"/>')
        o.append(f'<path d="M-74 -40 Q -46 -62 -16 -44 M16 -44 Q 46 -62 74 -40" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-40 58 Q 0 66 40 58 Q 34 96 0 96 Q -34 96 -40 58Z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 '<path d="M-34 60 h68 v8 q-34 5 -68 0z" fill="#fff"/>'
                 + tongue(80, 36, 16))
        dp = (t * 2.2) % 1
        if kind == "drool": o.append(f'<path d="M30 92 q4 {20+40*dp:.0f} 0 {34+60*dp:.0f}" stroke="#bfefff" stroke-width="7" fill="none" stroke-linecap="round"/>'
                 f'<circle cx="30" cy="{128+60*dp:.0f}" r="7" fill="#bfefff" stroke="#3a6a8a" stroke-width="2"/>')
    elif kind == "ouch":
        o.append(cover)
        for cx in (-38, 38):
            o.append(f'<ellipse cx="{cx}" cy="8" rx="28" ry="33" fill="#fff" stroke="#221c2e" stroke-width="4"/>'
                     f'<circle cx="{cx + 2*math.sin(t*50):.1f}" cy="10" r="6" fill="{ink}"/>')
        o.append(f'<path d="M-78 -52 Q -46 -76 -14 -54 M14 -54 Q 46 -76 78 -52" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-44 52 Q 0 44 44 52 Q 40 116 0 116 Q -40 116 -44 52Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-24 102 q24 -18 48 0 q-8 12 -24 12 q-16 0 -24 -12z" fill="#ff7a8a"/>'
                 f'<path d="M0 54 v{14 + 4*math.sin(t*60):.1f}" stroke="#ff7a8a" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "lick":
        o.append(cover + f'<path d="M-58 20 q20 -16 40 0 M18 20 q20 -16 40 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -26 Q -44 -16 -18 -10 M72 -26 Q 44 -16 18 -10" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-26 62 Q 0 56 26 62 Q 22 80 0 80 Q -22 80 -26 62Z" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
        L = 46 + 16 * math.sin(t * 22)
        o.append(tongue(66, L, 18))
    elif kind == "gbleh":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-74 -30 Q -44 -20 -18 -12 M74 -30 Q 44 -20 18 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-34 58 Q 0 50 34 58 Q 30 88 0 88 Q -30 88 -34 58Z" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>'
                 + tongue(70, 42 + 6 * math.sin(t * 30), 17))
        rnd = random.Random(7)
        for k in range(9):
            o.append(f'<circle cx="{rnd.uniform(-12, 12):.0f}" cy="{rnd.uniform(80, 112):.0f}" r="{rnd.uniform(2.5, 4.5):.1f}" fill="{SANDC}" stroke="#a87a3a" stroke-width="1"/>')
    else:  # gdead: flat half-lids, flat mouth
        o.append(cover + f'<ellipse cx="-38" cy="20" rx="18" ry="15" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="20" rx="18" ry="15" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*7:.1f}" cy="{25+ly*4:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*7:.1f}" cy="{25+ly*4:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M-60 18 h44 v-16 h-44z M16 18 h44 v-16 h-44z" fill="{base}"/><path d="M-58 17 h40 M18 17 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-70 -18 Q -44 -24 -18 -22 M70 -18 Q 44 -24 18 -22" fill="none" stroke="{ink}" stroke-width="13" stroke-linecap="round"/>'
                 f'<path d="M-26 76 h52" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face4(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    if kind not in ("nparched", "nlick", "nbleh", "ndrool"):
        return n_face3(x, y, r, rot, sx, sy, kind, t, look)
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    tongue = lambda y0, L, w=6: (f'<path d="M{-w} {y0} Q {-w-1} {y0+L} 0 {y0+L+2} Q {w+1} {y0+L} {w} {y0}Z" fill="#ff7a8a" stroke="{d}" stroke-width="2.5" stroke-linejoin="round"/>')
    if kind == "nparched":
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="{-1+ly*2:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="{-1+ly*2:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -5 h16 M6 -5 h16" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-9 10 q9 -4 18 0 q-2 9 -9 9 q-7 0 -9 -9z" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 + f'<g transform="rotate({4*math.sin(t*10):.1f} 0 14)">' + tongue(14, 15) + '</g>')
    elif kind == "ndrool":
        for cx in (-14, 14):
            o.append(f'<ellipse cx="{cx+lx*3:.1f}" cy="{-5+ly*3:.1f}" rx="8" ry="10" fill="{d}"/>'
                     f'<circle cx="{cx+lx*3-3:.1f}" cy="{-9+ly*3:.1f}" r="3" fill="#fff"/><circle cx="{cx+lx*3+3:.1f}" cy="{-2+ly*3:.1f}" r="1.5" fill="#fff"/>')
        o.append(cheeks + f'<path d="M-11 9 q11 3 22 0 q-2 12 -11 12 q-9 0 -11 -12z" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>' + tongue(15, 12))
    elif kind == "nlick":
        o.append(f'<path d="M-21 -2 q7 -8 14 0 M7 -2 q7 -8 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 + cheeks + f'<ellipse cx="0" cy="12" rx="7" ry="5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 + tongue(13, 16 + 6 * math.sin(t * 22), 7))
    else:  # nbleh
        o.append(f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 + cheeks + f'<ellipse cx="0" cy="12" rx="8" ry="6" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 + tongue(14, 15 + 3 * math.sin(t * 30), 7))
        rnd = random.Random(9)
        for k in range(7):
            o.append(f'<circle cx="{rnd.uniform(-5, 5):.1f}" cy="{rnd.uniform(20, 31):.1f}" r="{rnd.uniform(1, 1.8):.1f}" fill="{SANDC}" stroke="#a87a3a" stroke-width="0.5"/>')
    o.append('</g>')
    return "".join(o)


def sand_face(x, y, rot, s, who):
    """sand speckles stuck around the mouth/chin after licking the sand."""
    rnd = random.Random(11 if who == "g" else 12)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    if who == "g":
        box_ = (-70, 70, 40, 108)
        n = 26
    else:
        box_ = (-50, 50, 22, 80)
        n = 18
    for k in range(n):
        o.append(f'<circle cx="{rnd.uniform(box_[0], box_[1]):.0f}" cy="{rnd.uniform(box_[2], box_[3]):.0f}" r="{rnd.uniform(3, 6):.1f}" fill="{SANDC}" stroke="#a87a3a" stroke-width="1.5"/>')
    o.append('</g>')
    return "".join(o)


SPINES = []
_r = random.Random(72)
for _k in range(22):
    _a = math.radians(_r.uniform(115, 245))   # left half of the body (contact side)
    _rr = _r.uniform(40, 124)
    SPINES.append((_rr * math.cos(_a), _rr * math.sin(_a), math.degrees(_a) + _r.uniform(-25, 25)))


def spines_svg(b, s, sc=1.0):
    o = [f'<g transform="translate({b["x"]:.1f} {b["y"]:.1f}) rotate({b["rot"]:.1f}) scale({s*sc*b["sx"]:.3f} {s*sc*b["sy"]:.3f})">']
    for (px, py, a) in SPINES:
        ar = math.radians(a)
        ex, ey = px + 30 * math.cos(ar), py + 30 * math.sin(ar)
        o.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
                 f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#fff3c0" stroke-width="3.5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def g_body(ctx, x, y, s, rot, sx, sy):
    """faceless Grumpo body (for when his face is buried in the dune)."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cid = ctx.uid("gb")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="130"/></clipPath>')
    o.append(f'<g clip-path="url(#{cid})"><rect x="-140" y="-140" width="280" height="280" fill="#6a41ba"/><circle cx="-16" cy="-18" r="130" fill="#9466e0"/></g>')
    o.append('<circle r="130" fill="none" stroke="#221c2e" stroke-width="8"/>')
    o.append('<ellipse cx="-60" cy="-66" rx="28" ry="13" fill="#fff" opacity="0.42" transform="rotate(-38 -60 -66)"/>')
    o.append('</g>')
    return "".join(o)


# ================================================================ layout
GROUND = 1640.0
GY = GROUND - 116
NY = GROUND - 108
CX = 1040.0             # barrel cactus
CR = (105.0, 118.0)
EA = 230.0              # chase ellipse half-width
OMEGA = 2 * math.pi / 1.2
BOT0 = (565.0, GROUND - 26)
BOT_LAND = (509.0, GROUND - 44)
BS = 1.15               # bottle scale
DUNE = 90.0             # dune peak x
BURY = (118.0, 1500.0)
MIR_X = 110.0

# timeline
T_SEE, T_CROUCH, T_LEAP, T_BONK, T_LAND1 = 0.42, 0.55, 0.65, 1.15, 1.6
T_CATCH = 1.95
T_TWIST, T_CAPOFF = 2.2, 2.42
T_RAISE0, T_RAISE1 = 2.55, 2.9
T_MIR0, T_NSEE, T_POINT = 2.75, 2.95, 3.05
T_PEEK, T_TURN, T_DROOL, T_TOSS = 3.25, 3.42, 3.58, 3.78
T_NCATCH = 4.28
T_DIVE0, T_DIVE1 = 3.95, 4.55
T_BURST = 6.05
T_NRAISE0, T_NRAISE1 = 5.55, 6.0
T_BLAND = 6.4
T_NRUN = 6.62
T_NJOIN = 6.75
T_GJOIN = 7.15
T_STRAIN = 8.2
T_NHIDE = 6.75 + (2.12 + 2.5 * math.pi) / OMEGA      # back-center after ~1.5 laps
T_GRIGHT = 7.15 + 3 * math.pi / OMEGA                 # Grumpo at the right side after 1.5 laps
T_HUG = T_GRIGHT + 0.25
T_OUCH = T_HUG + 0.5
T_FLY0, T_FLY1 = T_OUCH + 0.2, T_OUCH + 1.3
T_NOUT0, T_NOUT1 = T_OUCH + 0.15, T_OUCH + 0.65
T_NDRINK0, T_NDRINK1 = T_NOUT1, T_NOUT1 + 0.45
T_BOOM = T_FLY1
T_BLAND2 = T_BOOM + 1.15
T_GLUG0, T_GLUG1, T_DRY = T_BLAND2 + 0.05, T_BLAND2 + 1.0, T_BLAND2 + 1.45
T_ALARM = T_GLUG1 + 0.3
T_DIVE2, T_LICK, T_UP = T_ALARM + 0.1, T_ALARM + 0.35, T_ALARM + 0.95
T_BLEH0, T_BLEH1 = T_UP + 0.25, T_UP + 0.7
T_TW0, T_TW1 = T_BLEH1 - 0.05, T_BLEH1 + 1.85
T_GRAB0, T_GRAB1 = T_TW1 - 0.4, T_TW1 - 0.1
T_HOLD, T_SHAKE1 = T_GRAB1 + 0.3, T_GRAB1 + 0.7
T_DROP0, T_DROPF, T_HISS = T_SHAKE1, T_SHAKE1 + 0.15, T_SHAKE1 + 0.42
T_DEAD = T_HISS + 0.2
T_FAINT0, T_FAINT1 = T_HISS + 0.6, T_HISS + 0.92
DUR = round(T_FAINT1 + 1.0, 2)

G_LAND = 350.0
N_SPOT = 660.0


def kf(keys, t):
    if t <= keys[0][0]:
        return keys[0][1:4]
    for i in range(1, len(keys)):
        k0, k1 = keys[i - 1], keys[i]
        if t <= k1[0]:
            p = seg(t, k0[0], k1[0])
            p = {"io": eio, "o": eout, "i": ein, "l": lambda q: q, "b": eback}[k1[4]](p)
            return (lerp(k0[1], k1[1], p), lerp(k0[2], k1[2], p), lerp(k0[3], k1[3], p))
    return keys[-1][1:4]


def chase_pt(th):
    d = math.sin(th)
    x = CX + EA * math.cos(th)
    if d >= 0:
        return x, 20 * d, 1 + 0.03 * d, False
    return x, 30 * d, 1 + 0.14 * d, True


def run_dir(th):
    return 1 if math.sin(th) > 0 else -1


def th_g(t):
    return math.pi - OMEGA * (t - T_GJOIN)


def th_n(t):
    return 2.12 - OMEGA * (t - T_NJOIN)


# ================================================================ Grumpo
def g_base():
    return {"x": 250.0, "y": GY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "grumpy", "face": None, "look": (1, 0),
            "hands": [], "red": 0.0, "sc": 1.0, "behind": False, "bottle": None, "spines": False, "sand": False,
            "buried": False, "sandcap": 0.0}


def g_state(t):
    b = g_base()
    if t >= T_OUCH - 0.02:
        b["spines"] = True
    if t >= T_UP:
        b["sand"] = True
    if t < T_LEAP:
        p = eout(seg(t, 0, 0.6))
        b["x"] = lerp(245, 268, p)
        b["sx"], b["sy"] = 1.06, 0.9 + 0.025 * math.sin(t * 7)
        b["y"] = GY + 12
        b["face"] = "parched"
        b["look"] = (1, 0.5)
        b["hands"] = [(-112, 92), (lerp(120, 150, p), 88)]
        if t >= T_SEE:
            b["face"] = "drool"
            b["look"] = (1, 0.4)
        if t >= T_CROUCH:
            k = seg(t, T_CROUCH, T_LEAP)
            b["sx"], b["sy"] = 1.06 + 0.06 * k, 0.9 - 0.06 * k
            b["y"] = GY + 12 + 8 * k
        return b
    if t < T_BONK:
        p = seg(t, T_LEAP, T_BONK)
        b["x"], b["y"] = arc(eout(p), (268, GY), (452, 1335), 120)
        b["rot"] = 18 * p
        b["sx"], b["sy"] = 0.94, 1.08
        b["ex"] = "angry"
        b["look"] = (1, -0.2)
        b["hands"] = [(-120, -40), (140, -60)]
        return b
    if t < T_LAND1:
        p = seg(t, T_BONK, T_LAND1)
        b["x"], b["y"] = arc(p, (452, 1335), (300, GY), -60)
        b["y"] = lerp(1335, GY, ein(p)) - 70 * math.sin(math.pi * p)
        b["rot"] = lerp(18, -25, p)
        sx, sy = squash(t, T_BONK, 0.2, 0.25)
        b["sx"], b["sy"] = sy, sx
        b["face"] = "dizzy"
        b["hands"] = [(-130, -30), (130, -40)]
        return b
    if t < T_CATCH:
        p = eio(seg(t, T_LAND1 + 0.05, T_CATCH))
        b["x"] = lerp(300, 360, p)
        b["rot"] = lerp(-25, 0, eout(seg(t, T_LAND1, T_LAND1 + 0.25)))
        sx, sy = squash(t, T_LAND1, 0.25, 0.28)
        b["sx"], b["sy"] = sx, sy
        b["face"] = "dizzy" if t < T_LAND1 + 0.12 else None
        b["ex"] = "shock"
        bp = bottle_path(t)
        b["look"] = ((bp[0] - b["x"]) / 300, cl((bp[1] - b["y"]) / 200, -1, 1))
        up = seg(t, T_LAND1 + 0.15, T_CATCH - 0.05)
        b["hands"] = [(lerp(-120, -45, up), lerp(60, -150, up)), (lerp(120, 45, up), lerp(60, -150, up))]
        return b
    # holds the bottle
    b["x"] = 360.0
    if t < T_TWIST:
        p = eio(seg(t, T_CATCH, T_TWIST))
        sx, sy = squash(t, T_CATCH, 0.25, 0.18)
        b["sx"], b["sy"] = sx, sy
        b["ex"] = "smug"
        b["look"] = (0.6, -0.3)
        bl = (lerp(0, 92, p), lerp(-175, -10, p))
        b["hands"] = [(bl[0] - 34, bl[1] + 25), (bl[0] + 30, bl[1] + 30)]
        b["bottle"] = ("l", bl, lerp(0, 8, p), 0.35, True)
        return b
    if t < T_RAISE0:
        bl = (92, -10)
        tw = math.sin(seg(t, T_TWIST, T_CAPOFF) * math.pi * 4) * 14 if t < T_CAPOFF else 0
        b["ex"] = "smug"
        b["look"] = (0.8, -0.6)
        b["hands"] = [(bl[0] + tw * 0.3, bl[1] - 62 + (8 if t < T_CAPOFF else -10)), (bl[0] - 6, bl[1] + 34)]
        b["bottle"] = ("l", bl, 8, 0.35, t < T_CAPOFF)
        return b
    if t < T_PEEK:
        p = eio(seg(t, T_RAISE0, T_RAISE1))
        bl = (lerp(92, 72, p), lerp(-10, 16, p))
        br = lerp(8, -122, p)
        b["face"] = "bliss" if t > T_RAISE0 + 0.15 else None
        b["ex"] = "smug"
        b["hands"] = [(bl[0] + 18, bl[1] - 30), (bl[0] + 10, bl[1] + 36)]
        b["bottle"] = ("l", bl, br, 0.35, False)
        b["y"] += -6 * math.sin(math.pi * p)
        return b
    if t < T_TOSS:
        bl = (72, 16)
        b["bottle"] = ("l", bl, -122, 0.35, False)
        b["hands"] = [(bl[0] + 18, bl[1] - 30), (bl[0] + 10, bl[1] + 36)]
        if t < T_TURN:
            b["face"] = "peek"
            b["look"] = (1, -0.1)
        elif t < T_DROOL:
            b["ex"] = "shock"
            b["look"] = (-1, -0.4)
            k = seg(t, T_TURN, T_TURN + 0.1)
            b["x"] -= 8 * k
        else:
            b["face"] = "drool"
            b["look"] = (-1, -0.5)
            b["x"] -= 8
            b["sx"], b["sy"] = 1 + 0.03 * math.sin(t * 30), 1 - 0.03 * math.sin(t * 30)
        return b
    if t < T_DIVE0:
        p = seg(t, T_TOSS, T_TOSS + 0.12)
        b["x"] -= 8
        b["face"] = "drool"
        b["look"] = (-1, -0.5)
        b["hands"] = [(lerp(90, 60, p), lerp(-14, -150, p)), (lerp(82, 120, p), lerp(52, -110, p))]
        k = seg(t, T_TOSS + 0.08, T_DIVE0)
        b["sx"], b["sy"] = 1 + 0.08 * k, 1 - 0.1 * k
        b["y"] += 10 * k
        return b
    if t < T_DIVE1:
        p = seg(t, T_DIVE0, T_DIVE1)
        b["x"], b["y"] = arc(eio(p), (352, GY + 10), BURY, 210)
        b["rot"] = lerp(0, 100, eio(p))
        b["sx"], b["sy"] = 1.0, 1.04
        b["face"] = "drool"
        b["look"] = (-1, 0)
        b["hands"] = [(-150, -40), (-140, 40)]
        return b
    if t < T_BURST:
        k = t - T_DIVE1
        b["x"], b["y"] = BURY[0] + 4 * math.sin(k * 23) * (k > 0.5), BURY[1]
        b["rot"] = 100 + 9 * math.sin(k * 17) * (k > 0.45)
        sx, sy = squash(t, T_DIVE1, 0.25, 0.25)
        b["sx"], b["sy"] = sx * (1 + 0.03 * math.sin(k * 25)), sy
        b["buried"] = True
        return b
    if t < T_BLAND:
        p = seg(t, T_BURST, T_BLAND)
        b["x"], b["y"] = arc(eout(p), BURY, (260, GY), 170)
        b["rot"] = lerp(100, 0, eout(p))
        b["ex"] = "angry"
        b["red"] = 0.6
        b["look"] = (1, 0)
        b["hands"] = [(-150, -60), (150, -60)]
        b["sandcap"] = 1.0
        return b
    if t < T_GJOIN:
        b["ex"] = "angry"
        b["red"] = 0.6 * (1 - seg(t, T_BLAND + 0.3, T_GJOIN))
        b["look"] = (1, 0)
        b["sandcap"] = 1.0 - seg(t, T_BLAND + 0.1, T_BLAND + 0.6)
        if t < 6.7:
            sx, sy = squash(t, T_BLAND, 0.25, 0.25)
            b["sx"], b["sy"] = sx, sy
            b["x"] = 260
            b["hands"] = [(-120, 70), (120, 70)]
            b["x"] += 4 * math.sin(t * 60) * (t > 6.5)
        else:
            p = eio(seg(t, 6.7, T_GJOIN))
            b["x"] = lerp(260, CX - EA, p)
            b["y"] = GY - abs(math.sin(t * 18)) * 14
            b["rot"] = 10
            b["hands"] = [(150, -20 + 20 * math.sin(t * 18)), (-140, 30 - 20 * math.sin(t * 18))]
        return b
    if t < T_GRIGHT:
        th = th_g(t)
        x, yo, sc, beh = chase_pt(th)
        dr = run_dir(th)
        b["x"], b["y"] = x, GY + yo - abs(math.sin(t * 18)) * 14 * sc
        b["sc"], b["behind"] = sc, beh
        b["yo"] = yo
        b["rot"] = 10 * dr
        b["look"] = (dr, 0)
        b["ex"] = "angry"
        if t >= T_STRAIN:
            b["face"] = "strain"
            b["red"] = 0.3
        b["hands"] = [(150 * dr, -20 + 20 * math.sin(t * 18)), (-140 * dr, 30 - 20 * math.sin(t * 18))]
        return b
    if t < T_OUCH:
        b["face"] = "strain" if t < T_HUG else "bliss"
        b["red"] = 0.3 if t < T_HUG else 0.0
        if t < T_HUG:
            p = eio(seg(t, T_GRIGHT, T_HUG))
            b["x"] = lerp(CX + EA, CX + CR[0] + 82, p)
            b["rot"] = lerp(-10, -14, p)
            b["hands"] = [(lerp(-150, -170, p), lerp(-60, -70, p)), (lerp(-140, -170, p), lerp(40, 60, p))]
        else:
            k = t - T_HUG
            b["x"] = CX + CR[0] + 82
            b["rot"] = -6
            sq = 0.05 * abs(math.sin(k * 12))
            b["sx"], b["sy"] = 1 - sq, 1 + sq * 0.5
            b["hands"] = [(-170 + 8 * math.sin(k * 12), -60), (-172 + 8 * math.sin(k * 12), 62)]
        return b
    if t < T_FLY0:
        p = eout(seg(t, T_OUCH, T_OUCH + 0.12))
        b["x"] = CX + CR[0] + 82 + 26 * p
        b["face"] = "ouch"
        b["red"] = 0.55
        b["sx"], b["sy"] = 1 + 0.05 * math.sin(t * 70), 1 - 0.05 * math.sin(t * 70)
        b["hands"] = [(-120, -110), (120, -110)]
        return b
    if t < T_FLY1:
        p = seg(t, T_FLY0, T_FLY1)
        x0 = CX + CR[0] + 108
        b["x"] = lerp(x0, G_LAND, p)
        b["y"] = lerp(GY, GY, p) - 530 * 4 * p * (1 - p)
        b["rot"] = -360 * eio(p)
        b["face"] = "ouch"
        b["red"] = 0.55 * (1 - p * 0.5)
        b["hands"] = [(-140 + 20 * math.sin(t * 40), -100), (140, -100 + 20 * math.sin(t * 40))]
        return b
    b["x"] = G_LAND
    if t < T_BOOM + 0.3:
        sx, sy = squash(t, T_BOOM, 0.32, 0.32)
        b["sx"], b["sy"] = sx, sy
        b["face"] = "dizzy"
        b["hands"] = [(-130, 70), (130, 70)]
        return b
    if t < T_BLAND2:
        bp = bottle_path(t)
        b["face"] = "drool"
        b["look"] = (cl((bp[0] - b["x"]) / 200, -1, 1), cl((bp[1] - b["y"] + 40) / 260, -1, 1))
        b["hands"] = [(-120, 60), (110, 40)]
        return b
    if t < T_ALARM:
        b["ex"] = "shock"
        b["look"] = (1, 0.8)
        b["hands"] = [(-120, 60), (120, 50)]
        if t >= T_DRY - 0.1:
            b["face"] = "drool"
            b["look"] = (1, 1)
        return b
    if t < T_DIVE2:
        b["ex"] = "shock"
        b["look"] = (1, 0.8)
        b["hands"] = [(-120, -40), (120, -40)]
        return b
    if t < T_UP:
        p = eout(seg(t, T_DIVE2, T_LICK))
        b["x"] = lerp(G_LAND, G_LAND + 55, p)
        b["y"] = GY + 20 * p
        b["rot"] = 48 * p
        b["face"] = "lick" if t >= T_LICK - 0.05 else "drool"
        b["look"] = (1, 1)
        b["hands"] = [(-110, 80), (120, 100)]
        if t >= T_LICK:
            b["rot"] += 4 * math.sin((t - T_LICK) * 22)
        return b
    if t < T_BLEH1:
        p = eout(seg(t, T_UP, T_UP + 0.2))
        b["x"] = lerp(G_LAND + 55, G_LAND, p)
        b["y"] = lerp(GY + 20, GY, p)
        b["rot"] = lerp(48, 0, p)
        b["face"] = "gdead" if t < T_BLEH0 else "gbleh"
        b["look"] = (0, 0.3)
        if t >= T_BLEH0:
            b["sx"], b["sy"] = 1 + 0.04 * math.sin(t * 40), 1 - 0.04 * math.sin(t * 40)
        b["hands"] = [(-120, 70), (120, 70)]
        return b
    if t < T_GRAB0:
        tw = tumble_pos(t)
        b["face"] = "gdead"
        b["look"] = (cl((tw[0] - b["x"]) / 250, -1, 1), 0.3) if tw else (0.3, 0.3)
        b["hands"] = [(-120, 70), (120, 70)]
        return b
    if t < T_GRAB1:
        p = eio(seg(t, T_GRAB0, T_GRAB1))
        b["face"] = "gdead"
        b["look"] = (1, 0.8)
        b["rot"] = 14 * p
        b["hands"] = [(-120, 70), (lerp(120, BOT_LAND[0] - G_LAND - 8, p), lerp(70, BOT_LAND[1] - GY - 20, p))]
        return b
    if t < T_HOLD:
        p = eio(seg(t, T_GRAB1, T_HOLD))
        bl = (lerp(BOT_LAND[0] - G_LAND, 28, p), lerp(BOT_LAND[1] - GY, -178, p))
        b["rot"] = lerp(14, -4, p)
        b["face"] = "gwant"
        b["look"] = (0, -1)
        b["hands"] = [(bl[0] - 32, bl[1] + 22), (bl[0] + 30, bl[1] + 30)]
        b["bottle"] = ("l", bl, 180, 0.0, False)
        return b
    bl = [28, -178]
    if t < T_SHAKE1:
        bl[0] += 14 * math.sin((t - T_HOLD) * 50)
        bl[1] += 6 * math.cos((t - T_HOLD) * 50)
    b["rot"] = -4
    b["look"] = (0, -1)
    b["face"] = "gwant" if t < T_DEAD else "gdead"
    if t >= T_DEAD:
        b["look"] = (0.2, 0.2)
    b["hands"] = [(bl[0] - 32, bl[1] + 22), (bl[0] + 30, bl[1] + 30)]
    b["bottle"] = ("l", tuple(bl), 180, 0.0, False)
    if t >= T_FAINT0:
        p = eout(seg(t, T_FAINT0, T_FAINT1))
        b["rot"] = lerp(-4, -28, p)
        b["sx"], b["sy"] = 1 + 0.08 * p, 1 - 0.2 * p
        b["y"] = GY + 20 * p
        b["x"] = G_LAND - 20 * p
        b["face"] = "dizzy"
        b["hands"] = [(-130, 80), (130, 70)]
        b["bottle"] = None
        sx, sy = squash(t, T_FAINT1, 0.25, 0.15)
        b["sx"] *= sx
        b["sy"] *= sy
    return b


# ================================================================ Nibbo
def n_base():
    return {"x": 900.0, "y": NY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "happy", "face": "frown", "look": (-1, 0),
            "hands": [], "sc": 1.0, "behind": False, "bottle": None, "sand": False}


def n_state(t):
    n = n_base()
    if t >= T_UP:
        n["sand"] = True
    if t < T_LEAP:
        p = eout(seg(t, 0, 0.6))
        n["x"] = lerp(815, 800, p)
        n["y"] = NY + 10
        n["sx"], n["sy"] = 1.06, 0.9 + 0.025 * math.sin(t * 7 + 1)
        n["face"] = "nparched"
        n["look"] = (-1, 0.5)
        n["hands"] = [(lerp(-110, -140, p), 86), (105, 88)]
        if t >= T_SEE:
            n["face"] = "ndrool"
            n["look"] = (-1, 0.5)
        if t >= T_CROUCH:
            k = seg(t, T_CROUCH, T_LEAP)
            n["sx"], n["sy"] = 1.06 + 0.06 * k, 0.9 - 0.06 * k
        return n
    if t < T_BONK:
        p = seg(t, T_LEAP, T_BONK)
        n["x"], n["y"] = arc(eout(p), (800, NY), (680, 1338), 110)
        n["rot"] = -18 * p
        n["face"] = "frown"
        n["look"] = (-1, -0.2)
        n["hands"] = [(-130, -50), (110, -30)]
        return n
    if t < T_LAND1:
        p = seg(t, T_BONK, T_LAND1)
        n["x"] = lerp(680, 800, p)
        n["y"] = lerp(1338, NY + 8, ein(p)) - 70 * math.sin(math.pi * p)
        n["rot"] = lerp(-18, 30, p)
        sx, sy = squash(t, T_BONK, 0.2, 0.25)
        n["sx"], n["sy"] = sy, sx
        n["face"] = "ndizzy"
        n["hands"] = [(-120, -40), (120, -30)]
        return n
    n["x"] = 800.0
    if t < T_NSEE:
        sx, sy = squash(t, T_LAND1, 0.25, 0.3)
        n["sx"], n["sy"] = sx * 1.04, sy * 0.92
        n["y"] = NY + 8
        n["rot"] = lerp(30, 0, eout(seg(t, T_LAND1, T_LAND1 + 0.3)))
        if t < 2.25:
            n["face"] = "ndizzy"
        else:
            n["face"] = "gasp"
            n["look"] = (-1, -0.2)
            if t > 2.55:
                n["face"] = "frown"
        n["hands"] = [(-110, 80), (110, 80)]
        return n
    if t < T_POINT + 0.95:
        n["face"] = "gasp" if t < T_POINT else "excited"
        n["look"] = (-1, -0.6)
        if t >= T_POINT:
            k = t - T_POINT
            n["y"] = NY - abs(math.sin(k * 13)) * 28
            n["hands"] = [(-160, -75 + 10 * math.sin(k * 26)), (lerp(90, 110, k), lerp(40, -120, cl(k * 3)))]
        else:
            n["hands"] = [(-100, 70), (100, 70)]
        if t >= T_TOSS:
            bp = bottle_path(t)
            n["look"] = (cl((bp[0] - n["x"]) / 200, -1, 1), cl((bp[1] - n["y"]) / 200, -1, 1))
            n["face"] = "ndrool"
        return n
    if t < T_NCATCH:
        p = eio(seg(t, T_POINT + 0.95, T_NCATCH))
        n["x"] = lerp(800, 765, p)
        bp = bottle_path(t)
        n["look"] = (cl((bp[0] - n["x"]) / 200, -1, 1), cl((bp[1] - n["y"]) / 200, -1, 1))
        n["face"] = "ndrool"
        n["hands"] = [(lerp(-100, -38, p), lerp(40, -138, p)), (lerp(100, 38, p), lerp(40, -138, p))]
        return n
    n["x"] = 765.0
    if t < T_NRAISE0:
        k = t - T_NCATCH
        sx, sy = squash(t, T_NCATCH, 0.25, 0.25)
        p = eio(seg(t, T_NCATCH, T_NCATCH + 0.3))
        bl = (0, lerp(-170, 62, p))
        n["sx"], n["sy"] = sx, sy
        n["face"] = "excited" if k < 0.35 else "laugh"
        n["y"] = NY - abs(math.sin(k * 7)) * 18 * (k > 0.35)
        n["rot"] = 8 * math.sin(k * 7) * (k > 0.35)
        n["hands"] = [(-48, bl[1] - 10), (48, bl[1] + 6)]
        n["bottle"] = ("l", bl, -10 * math.sin(k * 7), 0.35, False)
        return n
    if t < T_BURST + 0.1:
        p = eio(seg(t, T_NRAISE0, T_NRAISE1))
        bl = (lerp(0, 44, p), lerp(62, -14, p))
        n["face"] = "happy" if p < 0.5 else "wide"
        n["look"] = (0.4, -0.5)
        n["hands"] = [(bl[0] - 34, bl[1] + 8), (bl[0] + 34, bl[1] + 18)]
        n["bottle"] = ("l", bl, lerp(0, -138, p), 0.35, False)
        return n
    if t < T_NRUN:
        p = eio(seg(t, T_BURST + 0.1, T_BURST + 0.3))
        bl = (lerp(44, 0, p), lerp(-14, 60, p))
        n["face"] = "gasp" if t < T_BLAND else "grin"
        n["look"] = (-1, 0)
        n["hands"] = [(bl[0] - 40, bl[1] - 8), (bl[0] + 40, bl[1] + 6)]
        n["bottle"] = ("l", bl, lerp(-138, 0, p), 0.35, False)
        if t >= T_BLAND:
            n["x"] += 3 * math.sin(t * 60)
        return n
    if t < T_NJOIN:
        p = seg(t, T_NRUN, T_NJOIN)
        n["x"] = lerp(765, CX + EA * math.cos(2.12), p)
        n["y"] = NY + 20 * math.sin(2.12) * p
        n["face"] = "gasp"
        n["look"] = (1, 0)
        n["hands"] = [(-28, -128), (28, -128)]
        n["bottle"] = ("l", (0, -168), 0, 0.35, False)
        return n
    if t < T_NHIDE:
        th = th_n(t)
        x, yo, sc, beh = chase_pt(th)
        dr = run_dir(th)
        n["x"], n["y"] = x, NY + yo - abs(math.sin(t * 19 + 1)) * 14 * sc
        n["sc"], n["behind"] = sc, beh
        n["yo"] = yo
        n["rot"] = 10 * dr
        n["face"] = "gasp"
        n["look"] = (dr, 0)
        n["hands"] = [(-28, -128), (28, -128)]
        n["bottle"] = ("l", (0, -168), 6 * math.sin(t * 19), 0.35, False)
        return n
    if t < T_NOUT0:
        k = t - T_NHIDE
        _, yo, sc, _ = chase_pt(-math.pi / 2)
        n["x"], n["y"] = CX, NY + yo + 18 * eout(seg(t, T_NHIDE, T_NHIDE + 0.2))
        n["sc"], n["behind"] = sc, True
        n["yo"] = yo
        n["sy"], n["sx"] = 0.86, 1.06
        n["face"] = "sly"
        n["look"] = (1, 0)
        n["hands"] = [(-40, 40), (40, 52)]
        n["bottle"] = ("l", (0, 40), 0, 0.35, False)
        if t > T_OUCH - 0.1:
            n["y"] -= 40 * eout(seg(t, T_OUCH - 0.1, T_OUCH + 0.05))
            n["face"] = "laugh"
        return n
    if t < T_NDRINK0:
        p = eio(seg(t, T_NOUT0, T_NOUT1))
        _, yo, sc, _ = chase_pt(-math.pi / 2)
        if p < 0.55:
            q = p / 0.55
            n["x"] = lerp(CX, CX - CR[0] - 100, q)
            n["y"] = NY + yo - 22 * (1 - q) + 0
            n["sc"] = lerp(sc, 0.93, q)
            n["behind"] = True
            n["yo"] = yo
        else:
            q = (p - 0.55) / 0.45
            n["x"] = lerp(CX - CR[0] - 100, N_SPOT, q)
            n["y"] = lerp(NY + yo, NY, q)
            n["sc"] = lerp(0.93, 1.0, q)
            n["yo"] = lerp(yo, 0, q)
        n["y"] -= abs(math.sin(t * 16)) * 12
        n["face"] = "sly"
        n["look"] = (-1, 0)
        n["hands"] = [(-40, 40), (40, 52)]
        n["bottle"] = ("l", (0, 40), 0, 0.35, False)
        return n
    if t < T_BOOM:
        p = eio(seg(t, T_NDRINK0, T_NDRINK1))
        n["x"] = N_SPOT
        bl = (lerp(0, 44, p), lerp(40, -14, p))
        n["face"] = "happy" if p < 0.5 else "wide"
        n["look"] = (0.4, -0.5)
        n["hands"] = [(bl[0] - 34, bl[1] + 8), (bl[0] + 34, bl[1] + 18)]
        n["bottle"] = ("l", bl, lerp(0, -138, p), 0.35, False)
        return n
    n["x"] = N_SPOT
    if t < T_BOOM + 0.42:
        p = seg(t, T_BOOM, T_BOOM + 0.42)
        n["y"] = NY - 95 * math.sin(math.pi * p)
        n["rot"] = -12 * math.sin(math.pi * p)
        n["face"] = "gasp"
        n["look"] = (0, -1)
        n["hands"] = [(-130, -70), (130, -90)]
        if p > 0.9:
            sx, sy = squash(t, T_BOOM + 0.38, 0.2, 0.2)
        return n
    if t < T_BLAND2:
        bp = bottle_path(t)
        n["face"] = "ndrool"
        n["look"] = (cl((bp[0] - n["x"]) / 200, -1, 1), cl((bp[1] - n["y"] + 40) / 260, -1, 1))
        n["hands"] = [(-110, 40), (110, 60)]
        sx, sy = squash(t, T_BOOM + 0.42, 0.22, 0.18)
        n["sx"], n["sy"] = sx, sy
        return n
    if t < T_DIVE2:
        n["face"] = "gasp"
        n["look"] = (-1, 0.8)
        n["hands"] = [(-110, 60), (110, 60)]
        if t >= T_ALARM:
            n["hands"] = [(-110, -40), (110, -40)]
        return n
    if t < T_UP:
        p = eout(seg(t, T_DIVE2, T_LICK))
        n["x"] = lerp(N_SPOT, N_SPOT - 55, p)
        n["y"] = NY + 22 * p
        n["rot"] = -48 * p
        n["face"] = "nlick" if t >= T_LICK - 0.05 else "ndrool"
        n["look"] = (-1, 1)
        if t >= T_LICK:
            n["rot"] += 4 * math.sin((t - T_LICK) * 22 + 1)
        n["hands"] = [(-110, 100), (110, 80)]
        return n
    if t < T_BLEH1:
        p = eout(seg(t, T_UP, T_UP + 0.2))
        n["x"] = lerp(N_SPOT - 55, N_SPOT, p)
        n["y"] = lerp(NY + 22, NY, p)
        n["rot"] = lerp(-48, 0, p)
        n["face"] = "deadpan" if t < T_BLEH0 + 0.05 else "nbleh"
        if t >= T_BLEH0 + 0.05:
            n["sx"], n["sy"] = 1 + 0.04 * math.sin(t * 40), 1 - 0.04 * math.sin(t * 40)
        n["hands"] = [(-100, 70), (100, 70)]
        return n
    if t < T_HOLD:
        n["face"] = "deadpan"
        tw = tumble_pos(t)
        n["hands"] = [(-100, 70), (100, 70)]
        if t >= T_GRAB1:
            n["face"] = "gasp"
            n["look"] = (-1, -0.6)
        return n
    if t < T_DEAD:
        p = eio(seg(t, T_HOLD - 0.2, T_HOLD + 0.1))
        n["x"] = lerp(N_SPOT, N_SPOT - 60, p)
        n["rot"] = -14 * p
        n["face"] = "ndrool"
        n["look"] = (-1, -1)
        n["hands"] = [(-110, 40), (100, 60)]
        return n
    n["x"] = N_SPOT - 60
    n["rot"] = -14
    n["face"] = "deadpan"
    n["hands"] = [(-100, 70), (100, 70)]
    if t >= T_FAINT0 + 0.06:
        p = eout(seg(t, T_FAINT0 + 0.06, T_FAINT1 + 0.06))
        n["rot"] = lerp(-14, 30, p)
        n["sx"], n["sy"] = 1 + 0.08 * p, 1 - 0.2 * p
        n["y"] = NY + 18 * p
        n["x"] = N_SPOT - 60 + 30 * p
        n["face"] = "ndizzy"
        sx, sy = squash(t, T_FAINT1 + 0.06, 0.25, 0.15)
        n["sx"] *= sx
        n["sy"] *= sy
    return n


# ================================================================ bottle (free flight)
def bottle_path(t):
    """world (x, y, rot, level, inverted) of the bottle when nobody holds it."""
    if t < T_BONK:
        return BOT0[0], BOT0[1], 22.0, 0.35
    if t < T_CATCH:
        p = seg(t, T_BONK, T_CATCH)
        x = lerp(BOT0[0], 360, p)
        y = lerp(BOT0[1], GY - 175, p) - 400 * 4 * p * (1 - p)
        return x, y, 22 + 698 * eout(p), 0.35
    if t < T_NCATCH:
        p = seg(t, T_TOSS, T_NCATCH)
        x = lerp(352 + 72, 765, p)
        y = lerp(GY + 16, NY - 170, p) - 260 * 4 * p * (1 - p)
        return x, y, -122 + 482 * p, 0.35
    if t < T_BLAND2:
        p = seg(t, T_BOOM, T_BLAND2)
        x = lerp(N_SPOT + 44, BOT_LAND[0], p)
        y = lerp(NY - 14, BOT_LAND[1], ein(p) * 0.4 + p * 0.6) - 470 * 4 * p * (1 - p)
        return x, y, -138 + 678 * eio(p), 0.35
    if t < T_GRAB1:
        lv = 0.35 * (1 - seg(t, T_GLUG0, T_GLUG1))
        return BOT_LAND[0], BOT_LAND[1], 180.0, lv
    if t < T_FAINT0:
        return None
    p = seg(t, T_FAINT0, T_FAINT0 + 0.3)
    x0, y0 = G_LAND + 28, GY - 178
    return lerp(x0, 300, p), lerp(y0, GROUND - 34, ein(p)), lerp(180, 270, p), 0.0


def bottle_svg(ctx, x, y, rot, level=0.35, s=BS, cap=True, t=0.0, bubbles=0.0):
    """clear water bottle. local origin = centre; neck/cap at -y. level = fill fraction measured from the BOTTOM
    of the bottle when upright, from the NECK side when inverted (rot ~ 180), so water always sits low."""
    inv = math.cos(math.radians(rot)) < -0.3
    cid = ctx.uid("bt")
    body = "M-24 -16 Q -24 -32 -11 -38 L-10 -50 L10 -50 L11 -38 Q 24 -32 24 -16 L 24 50 Q 24 58 16 58 L -16 58 Q -24 58 -24 50 Z"
    ctx.defs.append(f'<clipPath id="{cid}"><path d="{body}"/></clipPath>')
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">',
         f'<path d="{body}" fill="#e6f7ff" fill-opacity="0.75"/>']
    if level > 0.005:
        H = 108 * level
        if not inv:
            o.append(f'<g clip-path="url(#{cid})"><rect x="-30" y="{58 - H:.1f}" width="60" height="{H+4:.1f}" fill="#3fb4ee"/>'
                     f'<rect x="-30" y="{58 - H:.1f}" width="60" height="5" fill="#a8e6ff"/></g>')
        else:
            o.append(f'<g clip-path="url(#{cid})"><rect x="-30" y="-54" width="60" height="{H+4:.1f}" fill="#3fb4ee"/>'
                     f'<rect x="-30" y="{-54 + H - 1:.1f}" width="60" height="5" fill="#a8e6ff"/></g>')
    if bubbles > 0:
        for k in range(4):
            q = (t * 2.6 + k * 0.27) % 1
            o.append(f'<circle cx="{-8 + (k % 2) * 14:.0f}" cy="{-44 + 96*q:.0f}" r="{4 + 2*(k % 3)}" fill="#ffffff" fill-opacity="0.6" stroke="#2b86cf" stroke-width="1.5" opacity="{bubbles*(1-q*0.6):.2f}"/>')
    o.append(f'<path d="M-16 -8 h32 M-16 38 h32" stroke="#9fd8f2" stroke-width="3"/>'
             f'<rect x="-24" y="2" width="48" height="26" rx="3" fill="#ffffff" stroke="{OL}" stroke-width="3"/>'
             '<path d="M0 6 Q 8 16 8 20 A8 8 0 0 1 -8 20 Q -8 16 0 6Z" fill="#2a8de8"/>'
             f'<path d="{body}" fill="none" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             '<path d="M-15 -20 V 48" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.85"/>'
             f'<rect x="-12" y="-55" width="24" height="7" rx="2" fill="#cfe9f7" stroke="{OL}" stroke-width="3"/>')
    if cap:
        o.append(f'<rect x="-12" y="-68" width="24" height="15" rx="4" fill="#2a7de8" stroke="{OL}" stroke-width="4"/>'
                 '<path d="M-6 -65 v9 M0 -65 v9 M6 -65 v9" stroke="#1a5ab0" stroke-width="2"/>')
    o.append('</g>')
    return "".join(o)


def cap_state(t):
    if t < T_CAPOFF:
        return None
    p = seg(t, T_CAPOFF, T_CAPOFF + 0.6)
    x0, y0 = 360 + 92, GY - 10 - 70
    x = lerp(x0, 640, eout(p) * 0.7 + p * 0.3)
    y = lerp(y0, GROUND - 6, p) - 220 * 4 * p * (1 - p)
    if p >= 1:
        k = t - (T_CAPOFF + 0.6)
        y -= 14 * abs(math.sin(min(k, 0.3) * 10)) * (k < 0.3)
    return x, y, 900 * p


def cap_svg(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({BS})"><rect x="-12" y="-8" width="24" height="15" rx="4" fill="#2a7de8" stroke="{OL}" stroke-width="4"/>'
            '<path d="M-6 -5 v9 M0 -5 v9 M6 -5 v9" stroke="#1a5ab0" stroke-width="2"/></g>')


# ================================================================ scenery
EXTRA_DEFS = (
    '<linearGradient id="hotsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a3c"/><stop offset="0.45" stop-color="#ffc46a"/><stop offset="1" stop-color="#fff0c4"/></linearGradient>'
    '<linearGradient id="sandG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4cd86"/><stop offset="1" stop-color="#d9a058"/></linearGradient>'
    '<linearGradient id="hazeD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff0c4" stop-opacity="0"/><stop offset="1" stop-color="#fff0c4" stop-opacity="0.7"/></linearGradient>'
    '<radialGradient id="hotglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0.25" stop-color="#ffffff" stop-opacity="0.95"/><stop offset="0.5" stop-color="#fff6c0" stop-opacity="0.45"/><stop offset="1" stop-color="#ffe08a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#5a2a00" stop-opacity="0"/><stop offset="1" stop-color="#5a2a00" stop-opacity="0.28"/></radialGradient>'
    '<linearGradient id="lakeG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fe0ff"/><stop offset="1" stop-color="#2a9ae0"/></linearGradient>'
)

HORIZON = 1560.0


def butte(x, w, h, c1="#e2945a", c2="#c47440"):
    y = HORIZON
    top = y - h
    return (f'<path d="M{x-w/2-40:.0f} {y} L{x-w/2:.0f} {top+30:.0f} Q {x-w/2+6:.0f} {top:.0f} {x-w/2+30:.0f} {top:.0f} L{x+w/2-30:.0f} {top:.0f} Q {x+w/2-6:.0f} {top:.0f} {x+w/2:.0f} {top+30:.0f} L{x+w/2+40:.0f} {y}Z" fill="{c1}"/>'
            f'<path d="M{x+w*0.1:.0f} {top:.0f} L{x+w/2-30:.0f} {top:.0f} Q {x+w/2-6:.0f} {top:.0f} {x+w/2:.0f} {top+30:.0f} L{x+w/2+40:.0f} {y} L{x+w*0.2:.0f} {y}Z" fill="{c2}" opacity="0.55"/>'
            f'<path d="M{x-w/2+4:.0f} {top+h*0.35:.0f} H{x+w/2+12:.0f} M{x-w/2+14:.0f} {top+h*0.62:.0f} H{x+w/2+24:.0f}" stroke="#b8683a" stroke-width="5" opacity="0.45"/>')


def saguaro(x, y, s=1.0, col="#5c9e52", far=True):
    sw = 0 if far else 5
    st = f' stroke="{OL}" stroke-width="{sw}"' if not far else ""
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.2f})"{st} fill="{col}">'
            '<rect x="-22" y="-260" width="44" height="262" rx="22"/>'
            '<path d="M-22 -120 h-30 a14 14 0 0 1 -14 -14 v-70 a14 14 0 0 1 28 0 v56 h16z"/>'
            '<path d="M22 -160 h30 a14 14 0 0 0 14 -14 v-50 a14 14 0 0 0 -28 0 v36 h-16z"/></g>')


def dune_path():
    return (f'M-700 {GROUND+2} L-700 {GROUND-60} Q -300 {GROUND-70} {DUNE-150:.0f} {GROUND-112} Q {DUNE:.0f} {GROUND-150} {DUNE+110:.0f} {GROUND-80} '
            f'Q {DUNE+170:.0f} {GROUND-36} {DUNE+250:.0f} {GROUND+2} Z')


def dune_svg(front=False):
    d = dune_path()
    o = [f'<path d="{d}" fill="#ecb96c" stroke="{OL}" stroke-width="6"/>',
         f'<path d="M{DUNE-150:.0f} {GROUND-112} Q {DUNE:.0f} {GROUND-150} {DUNE+110:.0f} {GROUND-80}" fill="none" stroke="#ffe2a8" stroke-width="9" stroke-linecap="round"/>',
         f'<path d="M{DUNE+20:.0f} {GROUND-120} Q {DUNE+120:.0f} {GROUND-60} {DUNE+200:.0f} {GROUND-14} L{DUNE+250:.0f} {GROUND+2} L{DUNE+40:.0f} {GROUND+2}Z" fill="#cf9550" opacity="0.6"/>']
    for k in range(4):
        xx = DUNE - 240 + k * 70
        o.append(f'<path d="M{xx} {GROUND-70 - k*8} q20 -8 40 0" fill="none" stroke="#d6a25c" stroke-width="4" stroke-linecap="round"/>')
    return "".join(o)


def cactus_svg(ctx, t, squeeze=0.0):
    rx, ry = CR
    cy = GROUND - ry + 6
    sx = 1 - 0.05 * squeeze
    o = [shadow(CX, GROUND + 4, 120, 1.0), f'<g transform="translate({CX:.0f} {cy:.0f}) scale({sx:.3f} {1 + 0.02*squeeze:.3f})">']
    cid = ctx.uid("ca")
    ctx.defs.append(f'<clipPath id="{cid}"><ellipse rx="{rx}" ry="{ry}"/></clipPath>')
    o.append(f'<g clip-path="url(#{cid})"><rect x="{-rx-4}" y="{-ry-4}" width="{2*rx+8}" height="{2*ry+8}" fill="#3f8a46"/>'
             f'<ellipse cx="-14" cy="-10" rx="{rx}" ry="{ry}" fill="#5aae58"/></g>')
    for k in (-0.66, -0.33, 0.0, 0.33, 0.66):
        xx = rx * k
        o.append(f'<path d="M{xx:.0f} {-ry*math.sqrt(max(0.0, 1 - k*k)) + 6:.0f} Q {xx*1.18:.0f} 0 {xx:.0f} {ry*math.sqrt(max(0.0, 1 - k*k)) - 6:.0f}" fill="none" stroke="#2f6e38" stroke-width="5" opacity="0.7"/>')
    o.append(f'<ellipse rx="{rx}" ry="{ry}" fill="none" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<ellipse cx="-44" cy="-56" rx="20" ry="10" fill="#ffffff" opacity="0.35" transform="rotate(-38 -44 -56)"/>')
    # spines (little 3-star tufts along the ribs)
    for k in (-0.66, -0.33, 0.0, 0.33, 0.66):
        for j in (-0.6, -0.2, 0.2, 0.6):
            xx = rx * k * 1.08
            yy = ry * j
            if (xx / rx) ** 2 + (yy / ry) ** 2 > 0.92:
                continue
            o.append(f'<path d="M{xx:.0f} {yy:.0f} l-9 -8 M{xx:.0f} {yy:.0f} l9 -8 M{xx:.0f} {yy:.0f} l0 -12" stroke="#fff6c8" stroke-width="3" stroke-linecap="round"/>')
    for (xx, yy, a) in ((-rx, -10, 180), (rx, -10, 0), (-rx*0.8, -ry*0.6, 215), (rx*0.8, -ry*0.6, -35), (-rx*0.85, ry*0.5, 150), (rx*0.85, ry*0.5, 30)):
        ar = math.radians(a)
        o.append(f'<line x1="{xx:.0f}" y1="{yy:.0f}" x2="{xx + 18*math.cos(ar):.0f}" y2="{yy + 18*math.sin(ar):.0f}" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
                 f'<line x1="{xx:.0f}" y1="{yy:.0f}" x2="{xx + 18*math.cos(ar):.0f}" y2="{yy + 18*math.sin(ar):.0f}" stroke="#fff6c8" stroke-width="3" stroke-linecap="round"/>')
    # pink flower on top
    fl = 1 + 0.06 * math.sin(t * 3)
    o.append(f'<g transform="translate(0 {-ry+4}) scale({fl:.3f})">')
    for k in range(5):
        a = k * 72 - 90
        o.append(f'<ellipse cx="{14*math.cos(math.radians(a)):.1f}" cy="{14*math.sin(math.radians(a)) - 6:.1f}" rx="13" ry="9" transform="rotate({a:.0f} {14*math.cos(math.radians(a)):.1f} {14*math.sin(math.radians(a)) - 6:.1f})" fill="#ff6fa8" stroke="{OL}" stroke-width="3.5"/>')
    o.append(f'<circle cy="-6" r="7" fill="#ffd23a" stroke="{OL}" stroke-width="3"/></g>')
    o.append('</g>')
    return "".join(o)


def mirage_svg(t):
    if t < T_MIR0 or t > T_DIVE1 + 0.02:
        return ""
    op = eout(seg(t, T_MIR0, T_MIR0 + 0.45))
    wob_ = 1 + 0.07 * math.sin(t * 9)
    x, y = MIR_X, HORIZON + 4
    o = [f'<g opacity="{0.9*op:.2f}" transform="translate({x:.0f} {y:.0f}) scale({1 + 0.02*math.sin(t*7):.3f} {wob_:.3f})">',
         '<ellipse cx="0" cy="0" rx="260" ry="34" fill="url(#lakeG)" stroke="#1d6fb0" stroke-width="4"/>']
    for k in range(4):
        yy = -18 + k * 11
        ph = t * 6 + k
        o.append(f'<path d="M{-210 + 20*math.sin(ph):.0f} {yy} q30 -8 60 0 t60 0 t60 0 t60 0 t60 0 t60 0" fill="none" stroke="#e6fbff" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
    for (px, s, fl) in ((-150, 1.0, 1), (130, 0.8, -1), (40, 0.62, 1)):
        o.append(f'<g transform="translate({px} -16) scale({s*fl} {s})">'
                 '<path d="M0 0 Q -10 -90 18 -180" fill="none" stroke="#8a5a2a" stroke-width="16" stroke-linecap="round"/>'
                 '<g transform="translate(18 -182)">'
                 + "".join(f'<path d="M0 0 Q {50*math.cos(math.radians(a)):.0f} {50*math.sin(math.radians(a)) - 30:.0f} {100*math.cos(math.radians(a)):.0f} {100*math.sin(math.radians(a)) + 10:.0f}" fill="none" stroke="#3fa34a" stroke-width="18" stroke-linecap="round"/>'
                           for a in (-160, -120, -60, -20, 20, 160))
                 + '<circle r="12" fill="#6a3a1a"/></g></g>')
    o.append('</g>')
    # shimmer veil
    for k in range(5):
        yy = y - 30 - k * 26
        ph = t * 8 + k * 1.7
        o.append(f'<path d="M{x-260:.0f} {yy:.0f} q35 {10*math.sin(ph):.0f} 70 0 t70 0 t70 0 t70 0 t70 0 t70 0 t70 0" fill="none" stroke="#ffffff" stroke-width="5" opacity="{0.35*op:.2f}"/>')
    return "".join(o)


def heat_lines(t, x0, x1, y0, n=7, op=0.32):
    o = []
    for k in range(n):
        q = (t * 0.45 + k / n) % 1
        yy = y0 - q * 260
        xx = lerp(x0, x1, (k * 0.37) % 1)
        ph = t * 7 + k * 2.3
        o.append(f'<path d="M{xx:.0f} {yy:.0f} q10 -14 0 -28 t0 -28 t0 -28" transform="translate({6*math.sin(ph):.1f} 0)" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="{op*math.sin(math.pi*q):.2f}"/>')
    return "".join(o)


def world_back(ctx, t):
    o = [f'<rect x="-900" y="200" width="3000" height="2000" fill="url(#hotsky)"/>']
    o.append(f'<circle cx="905" cy="1235" r="330" fill="url(#hotglow)"/><circle cx="905" cy="1235" r="96" fill="#fffdf0"/><circle cx="905" cy="1235" r="80" fill="#ffffff"/>')
    # far buttes
    for (x, w, h) in ((-420, 300, 190), (-80, 220, 120), (420, 360, 150), (1180, 260, 210), (1560, 300, 120)):
        o.append(butte(x, w, h))
    o.append(f'<rect x="-900" y="{HORIZON-260}" width="3000" height="270" fill="url(#hazeD)"/>')
    o.append(saguaro(-250, HORIZON + 10, 0.42, "#c08a52"))
    o.append(saguaro(1330, HORIZON + 10, 0.5, "#c08a52"))
    # rolling mid dunes
    o.append(f'<path d="M-900 {HORIZON} ' + " ".join(f"Q {x+200} {HORIZON-55-20*math.sin(x/300)} {x+400} {HORIZON}" for x in range(-900, 2100, 400)) + f' V{GROUND} H-900Z" fill="#f6d08e"/>')
    o.append(f'<path d="M-900 {HORIZON+40} ' + " ".join(f"Q {x+260} {HORIZON-6} {x+520} {HORIZON+40}" for x in range(-900, 2100, 520)) + f' V{GROUND} H-900Z" fill="#efc27a"/>')
    o.append(heat_lines(t, -300, 1400, HORIZON - 10, 9, 0.3))
    # ground + cross-section
    o.append(f'<rect x="-900" y="{GROUND}" width="3000" height="900" fill="url(#sandG)"/>')
    for k, (yy, c) in enumerate(((GROUND + 120, "#e2ae66"), (GROUND + 250, "#d49a52"), (GROUND + 400, "#c78945"))):
        o.append(f'<path d="M-900 {yy} ' + " ".join(f"Q {x+150} {yy-18+8*k} {x+300} {yy}" for x in range(-900, 2100, 300)) + f' V{GROUND+900} H-900Z" fill="{c}"/>')
    rnd = random.Random(8)
    for k in range(40):
        x = rnd.uniform(-600, 1700)
        y = rnd.uniform(GROUND + 50, GROUND + 520)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(6,14):.0f}" ry="{rnd.uniform(4,8):.0f}" fill="#b27a3c" opacity="0.55"/>')
    for (x, y, rx, ry) in ((1010, GROUND + 190, 40, 24), (60, GROUND + 330, 34, 20), (760, GROUND + 450, 46, 26)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#a98f74" stroke="{OL}" stroke-width="4"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#cbb79f"/>')
    # fossil fish
    fx, fy = 330, GROUND + 300
    o.append(f'<g transform="translate({fx} {fy}) rotate(-8)" stroke="#f6e7c8" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.9">'
             '<circle cx="-62" cy="0" r="16"/><circle cx="-64" cy="-3" r="4" fill="#f6e7c8"/>'
             '<path d="M-46 0 H46 M-30 -18 v36 M-14 -22 v44 M2 -22 v44 M18 -18 v36 M32 -12 v24 M46 0 l22 -18 v36z"/></g>')
    # sand surface lip + ripples
    o.append(f'<rect x="-900" y="{GROUND-4}" width="3000" height="14" fill="#ffe2a8" stroke="{OL}" stroke-width="5"/>')
    for k in range(22):
        xx = -500 + k * 105
        o.append(f'<path d="M{xx} {GROUND+30} q18 -7 36 0 t36 0" fill="none" stroke="#cf9c58" stroke-width="4" stroke-linecap="round" opacity="0.7"/>')
    # surface pebbles
    for (x, r) in ((1060 + 150, 16), (-60, 14), (720, 10)):
        o.append(f'<ellipse cx="{x}" cy="{GROUND-4}" rx="{r*1.5}" ry="{r}" fill="#b5926c" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def tumble_pos(t):
    if t < T_TW0 or t > T_TW1:
        return None
    p = seg(t, T_TW0, T_TW1)
    x = lerp(-260, 1260, p)
    base = GROUND - 68 - 34
    seglen = 300.0
    u = (x + 200) / seglen
    k = math.floor(u)
    fr = u - k
    H = 230 if k == 2 else 60
    y = base - H * math.sin(math.pi * fr)
    return x, y, x * 1.6


def tumble_svg(t):
    tp = tumble_pos(t)
    if not tp:
        return ""
    x, y, rot = tp
    rnd = random.Random(4)
    o = [shadow(x, GROUND - 30, 60, cl(1 - (GROUND - 102 - y) / 300, 0.2, 1)), f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.0f})">',
         '<circle r="52" fill="#d9b27a" fill-opacity="0.35"/>']
    o[1] = o[1].replace(f'rotate({rot:.0f})', f'rotate({rot:.0f}) scale(1.3)')
    for k in range(14):
        a0 = rnd.uniform(0, 6.28)
        r1 = rnd.uniform(20, 52)
        o.append(f'<path d="M{r1*math.cos(a0):.0f} {r1*math.sin(a0):.0f} Q {rnd.uniform(-40,40):.0f} {rnd.uniform(-40,40):.0f} {r1*math.cos(a0+2.2):.0f} {r1*math.sin(a0+2.2):.0f}" fill="none" stroke="#7a5426" stroke-width="5" stroke-linecap="round"/>')
    for k in range(8):
        a0 = rnd.uniform(0, 6.28)
        o.append(f'<path d="M{48*math.cos(a0):.0f} {48*math.sin(a0):.0f} A48 48 0 0 1 {48*math.cos(a0+0.9):.0f} {48*math.sin(a0+0.9):.0f}" fill="none" stroke="#a8783a" stroke-width="5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def sand_burst(x, y, p, n=18, s=1.0, seed=5, spread=(200, 340), v0=(300, 760)):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = math.radians(rnd.uniform(*spread))
        v = rnd.uniform(*v0) * s
        cx = x + v * math.cos(a) * p
        cy = y + v * math.sin(a) * p + 1600 * p * p
        r = rnd.uniform(6, 15) * s
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#f2c47c" stroke="#a87a3a" stroke-width="2.5" opacity="{1 - p*0.6:.2f}"/>')
    return "".join(o)


def dust(x, y, p, s=1.0):
    return puff(x, y, p, s, "#f0d39c")


def wet_patch(t):
    if t < T_GLUG0 or t > T_DRY + 0.35:
        return ""
    if t < T_GLUG1:
        k = eout(seg(t, T_GLUG0, T_GLUG1))
        op = 0.85
    else:
        k = 1.0
        op = 0.85 * (1 - seg(t, T_GLUG1 + 0.1, T_DRY + 0.3))
    return (f'<ellipse cx="{BOT_LAND[0]:.0f}" cy="{GROUND+6:.0f}" rx="{20 + 95*k:.0f}" ry="{6 + 13*k:.0f}" fill="#a8743a" opacity="{op:.2f}"/>'
            f'<ellipse cx="{BOT_LAND[0]-10:.0f}" cy="{GROUND+3:.0f}" rx="{10 + 40*k:.0f}" ry="{3 + 5*k:.0f}" fill="#9fd0e8" opacity="{op*0.5:.2f}"/>')


def steam_wisps(x, y, p, n=4, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        q = cl(p * 1.4 - k * 0.12)
        if q <= 0 or q >= 1:
            continue
        xx = x + (k - (n - 1) / 2) * 34 * s + 12 * math.sin(q * 8 + k)
        o.append(f'<path d="M{xx:.0f} {y - 80*q*s:.0f} q14 -16 0 -32 t0 -32" fill="none" stroke="#ffffff" stroke-width="{7*s:.1f}" stroke-linecap="round" opacity="{0.9*(1-q):.2f}"/>')
    return "".join(o)


def drop_svg(x, y, s=1.0):
    return (f'<path d="M{x:.1f} {y-22*s:.1f} Q {x+14*s:.1f} {y:.1f} {x+12*s:.1f} {y+6*s:.1f} A13 13 0 0 1 {x-12*s:.1f} {y+6*s:.1f} Q {x-14*s:.1f} {y:.1f} {x:.1f} {y-22*s:.1f}Z" '
            f'fill="#5cc8f6" stroke="#1d6fb0" stroke-width="3.5"/><ellipse cx="{x-4*s:.1f}" cy="{y+2*s:.1f}" rx="{3*s:.1f}" ry="{5*s:.1f}" fill="#fff" opacity="0.8"/>')


def sun_rays(t):
    o = []
    for k in range(12):
        a = math.radians(k * 30 + t * 8)
        r0, r1 = 120, 175 + 12 * math.sin(t * 4 + k)
        o.append(f'<line x1="{905 + r0*math.cos(a):.0f}" y1="{1235 + r0*math.sin(a):.0f}" x2="{905 + r1*math.cos(a):.0f}" y2="{1235 + r1*math.sin(a):.0f}" stroke="#fffbe0" stroke-width="10" stroke-linecap="round" opacity="0.55"/>')
    return "".join(o)


# ================================================================ drawing characters
def sand_cap(b, s):
    if b.get("sandcap", 0) <= 0:
        return ""
    k = b["sandcap"]
    return (f'<g transform="translate({b["x"]:.1f} {b["y"]:.1f}) rotate({b["rot"]:.1f}) scale({s:.3f})" opacity="{min(1, k*2):.2f}">'
            f'<path d="M-80 -100 Q -60 {-150 - 30*k:.0f} 0 {-160 - 40*k:.0f} Q 60 {-150 - 30*k:.0f} 80 -100 Q 0 -126 -80 -100Z" fill="#f2c47c" stroke="{OL}" stroke-width="5"/>'
            '<circle cx="-30" cy="-128" r="5" fill="#d6a25c"/><circle cx="22" cy="-140" r="4" fill="#d6a25c"/></g>')


def draw_g(ctx, g, t):
    s = GS * g["sc"]
    x, y, rot = g["x"], g["y"], g["rot"]
    if g["buried"]:
        return g_body(ctx, x, y, s, rot, g["sx"], g["sy"])
    ex = "none" if g["face"] else g["ex"]
    o = [grumpo(ctx, x, y, s, ex, g.get("red", 0.0), "up", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)]
    if g["face"]:
        o.append(g_face4(x, y, s, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    if g["sand"]:
        o.append(sand_face(x, y, rot, s, "g"))
    if g["spines"]:
        o.append(spines_svg(g, s))
    o.append(sand_cap(g, s))
    return "".join(o)


def draw_n(ctx, n, t):
    sc = n["sc"]
    x, y, rot = n["x"], n["y"], n["rot"]
    ex = "none" if n["face"] else n["ex"]
    o = [nibbo(ctx, x, y, NR * sc, ex, rot=rot, sx=n["sx"], sy=n["sy"])]
    if n["face"]:
        o.append(n_face4(x, y, NR * sc, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["sand"]:
        o.append(sand_face(x, y, rot, sc, "n"))
    return "".join(o)


def held_bottle(ctx, b, t, bubbles=0.0):
    if not b["bottle"]:
        return ""
    mode, loc, br, lv, cap = b["bottle"]
    sc = b["sc"]
    wx, wy = l2w(b, loc[0] * sc, loc[1] * sc)
    return bottle_svg(ctx, wx, wy, br + b["rot"], lv, BS * sc, cap, t, bubbles)


def char_layer(ctx, b, t, who):
    sc = b["sc"]
    hands = [(hx * sc, hy * sc) for (hx, hy) in b["hands"]]
    if who == "g":
        body = draw_g(ctx, b, t)
        arms = "" if b["buried"] else arms_local(b, hands, 130 * GS * sc, INK, GFILL, 16 * sc, 12 * sc)
    else:
        body = draw_n(ctx, b, t)
        arms = arms_local(b, hands, NR * sc, NS, NB, 13 * sc, 9 * sc)
    bt = held_bottle(ctx, b, t)
    # arms behind bottle only when the bottle is held up above the head
    if b["bottle"] and b["bottle"][1][1] < -120:
        return body + arms + bt
    return body + bt + arms


def char_shadow(b, who):
    if b.get("buried"):
        return ""
    base = (GY if who == "g" else NY) + b.get("yo", 0.0)
    k = cl(1 - (base - b["y"]) / 420, 0.25, 1.0)
    return shadow(b["x"], GROUND + 4 + b.get("yo", 0.0), 110 * b["sc"], k)


# ================================================================ camera
CAMKEYS = [
    (0.0, (590, 1450, 1.30)),
    (0.9, (575, 1430, 1.34)),
    (1.25, (560, 1410, 1.42)),
    (1.7, (520, 1430, 1.32)),
    (2.05, (430, 1440, 1.50)),
    (2.75, (440, 1445, 1.55)),
    (3.05, (640, 1440, 1.36)),
    (3.35, (600, 1440, 1.34)),
    (3.55, (330, 1440, 1.34)),
    (3.85, (360, 1440, 1.32)),
    (4.2, (470, 1445, 1.25)),
    (4.5, (420, 1445, 1.27)),
    (4.9, (240, 1470, 1.45)),
    (5.35, (250, 1470, 1.45)),
    (5.65, (600, 1450, 1.40)),
    (5.95, (470, 1450, 1.24)),
    (6.3, (500, 1445, 1.26)),
    (6.75, (720, 1450, 1.26)),
    (7.3, (1010, 1450, 1.25)),
    (8.7, (1020, 1450, 1.26)),
    (T_HUG, (1110, 1450, 1.38)),
    (T_OUCH, (1170, 1440, 1.58)),
    (T_FLY0 + 0.1, (1060, 1420, 1.36)),
    (T_FLY1 - 0.1, (600, 1420, 1.27)),
    (T_BOOM + 0.5, (540, 1420, 1.30)),
    (T_BLAND2, (505, 1450, 1.42)),
    (T_DRY, (505, 1460, 1.48)),
    (T_UP, (505, 1460, 1.48)),
    (T_BLEH1, (505, 1460, 1.40)),
    (T_TW1 - 0.5, (505, 1460, 1.36)),
    (T_HOLD, (430, 1410, 1.52)),
    (T_HISS + 0.1, (430, 1410, 1.55)),
    (T_FAINT0, (505, 1450, 1.40)),
    (DUR, (505, 1460, 1.36)),
]


def shakes():
    return [(T_BONK, 9, 0.25), (T_DIVE1, 10, 0.3), (T_BURST, 9, 0.25), (T_HUG, 5, 0.2), (T_OUCH, 7, 0.25),
            (T_BOOM, 16, 0.4), (T_BLAND2, 6, 0.2), (T_FAINT1, 8, 0.25)]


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
    return cx + amp * math.sin(t * 93), cy + 45 + amp * math.cos(t * 79), z * 1.05


# ================================================================ frame
def free_bottle(t, g, n):
    if g["bottle"] or n["bottle"]:
        return None
    return bottle_path(t)


def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    L = [world_back(ctx, t), sun_rays(t), mirage_svg(t)]
    buried = g["buried"]
    if not buried:
        L.append(dune_svg())
    # behind-the-cactus characters
    for who, b in (("n", n), ("g", g)):
        if b["behind"]:
            L.append(char_shadow(b, who))
            L.append(char_layer(ctx, b, t, who))
    squeeze = 0.0
    if T_HUG <= t < T_OUCH:
        squeeze = 0.6 + 0.4 * abs(math.sin((t - T_HUG) * 12))
    L.append(cactus_svg(ctx, t, squeeze))
    cs = cap_state(t)
    if cs:
        L.append(cap_svg(*cs))
    L.append(tumble_svg(t))
    L.append(wet_patch(t))
    fb = free_bottle(t, g, n)
    if fb:
        bub = 1.0 if T_GLUG0 <= t < T_GLUG1 else 0.0
        L.append(bottle_svg(ctx, fb[0], fb[1], fb[2], fb[3], BS, t < T_CAPOFF, t, bub))
        if t < T_BONK:
            L.append(f'<path d="M{BOT0[0]-70:.0f} {GROUND+2} Q {BOT0[0]-40:.0f} {GROUND-34} {BOT0[0]:.0f} {GROUND-30} Q {BOT0[0]+46:.0f} {GROUND-30} {BOT0[0]+75:.0f} {GROUND+2}Z" fill="#f2c47c" stroke="{OL}" stroke-width="5"/>')
        if T_BLAND2 <= t < T_GRAB1 + 0.02:
            L.append(f'<path d="M{BOT_LAND[0]-48:.0f} {GROUND+2} Q {BOT_LAND[0]-24:.0f} {GROUND-20} {BOT_LAND[0]:.0f} {GROUND-18} Q {BOT_LAND[0]+26:.0f} {GROUND-20} {BOT_LAND[0]+50:.0f} {GROUND+2}Z" fill="#f2c47c" stroke="{OL}" stroke-width="4"/>')
    # front characters (the one standing lower/closer last)
    front = [(who, b) for who, b in (("g", g), ("n", n)) if not b["behind"]]
    for who, b in front:
        L.append(char_shadow(b, who))
    front.sort(key=lambda wb: wb[1]["y"] + (40 if wb[1]["sc"] > 1 else 0))
    for who, b in front:
        L.append(char_layer(ctx, b, t, who))
    if buried:
        L.append(dune_svg())
        k = t - T_DIVE1
        L.append(f'<path d="M{BURY[0]-95:.0f} {GROUND-128:.0f} q30 -26 60 -8 M{BURY[0]+40:.0f} {GROUND-140:.0f} q34 -10 56 14" fill="none" stroke="#dda865" stroke-width="10" stroke-linecap="round"/>')
        if k > 0.2:
            L.append(arms_local(g, [(-150 + 25 * math.sin(k * 19), -30 + 40 * math.sin(k * 13))], 130 * GS, INK, GFILL, 16, 12))

    # ---------------- FX
    FX = []
    if 0.2 <= t < 0.8:
        FX.append(glint(BOT0[0] + 20, BOT0[1] - 50, seg(t, 0.2, 0.8), 1.0))
    if t < T_LEAP:
        FX.append(sweat(g["x"] + 115, g["y"] - 80, (t * 2.2) % 1))
        FX.append(sweat(n["x"] - 100, n["y"] - 70, (t * 2.2 + 0.5) % 1))
        FX.append(heat_lines(t, 150, 980, GY - 120, 5, 0.35))
    if T_SEE <= t < T_SEE + 0.45:
        FX.append(symbol(g["x"], g["y"] - 170, "!", seg(t, T_SEE, T_SEE + 0.45)))
        FX.append(symbol(n["x"], n["y"] - 160, "!", seg(t, T_SEE + 0.03, T_SEE + 0.48)))
    if T_LEAP <= t < T_BONK:
        FX.append(speed_lines(g["x"] - 120, g["y"] + 30, -20, 0.8))
        FX.append(speed_lines(n["x"] + 110, n["y"] + 30, 200, 0.8))
    if T_BONK <= t < T_BONK + 0.3:
        FX.append(impact(566, 1300, seg(t, T_BONK, T_BONK + 0.3)))
        FX.append(sand_burst(BOT0[0], GROUND - 20, seg(t, T_BONK, T_BONK + 0.6), 14, 0.8, 3))
    if T_BONK + 0.1 <= t < T_LAND1 + 0.5:
        FX.append(stars_ring(g["x"], g["y"] - 140, t, 60))
        FX.append(stars_ring(n["x"], n["y"] - 125, t + 1, 50))
    if T_LAND1 <= t < T_LAND1 + 0.4:
        FX.append(dust(g["x"], GROUND - 10, seg(t, T_LAND1, T_LAND1 + 0.4), 0.6))
        FX.append(dust(n["x"], GROUND - 10, seg(t, T_LAND1, T_LAND1 + 0.4), 0.55))
    if T_CATCH <= t < T_CATCH + 0.6:
        FX.append(glint(g["x"] + 120, g["y"] - 80, seg(t, T_CATCH, T_CATCH + 0.6), 0.9))
    if T_CAPOFF <= t < T_CAPOFF + 0.25:
        FX.append(puff(g["x"] + 95, g["y"] - 90, seg(t, T_CAPOFF, T_CAPOFF + 0.25), 0.35))
    if 2.3 <= t < T_NSEE:
        FX.append(sweat(n["x"] - 95, n["y"] - 60, ((t - 2.3) * 2.5) % 1))
    if T_NSEE <= t < T_NSEE + 0.45:
        FX.append(symbol(n["x"] - 10, n["y"] - 165, "!", seg(t, T_NSEE, T_NSEE + 0.45)))
    if T_PEEK <= t < T_TURN:
        FX.append(symbol(g["x"] + 40, g["y"] - 175, "?", seg(t, T_PEEK, T_TURN + 0.1), "#ffffff"))
    if T_DROOL <= t < T_DIVE1:
        FX.append(heart(g["x"] - 90, g["y"] - 130, seg(t, T_DROOL, T_DROOL + 0.7), 0.9))
        FX.append(heart(g["x"] + 80, g["y"] - 150, seg(t, T_DROOL + 0.08, T_DROOL + 0.8), 0.8))
    if T_TOSS <= t < T_NCATCH:
        bp = bottle_path(t)
        FX.append(speed_lines(bp[0] - 40, bp[1], 0, 0.6))
        FX.append(droplets(bp[0], bp[1] - 40, seg(t, T_TOSS, T_TOSS + 0.4), 5, 0.4, 2))
    if T_DIVE0 <= t < T_DIVE1:
        FX.append(speed_lines(g["x"] + 140, g["y"], 180 + 25, 0.9))
    if T_DIVE1 <= t < T_DIVE1 + 0.7:
        p = seg(t, T_DIVE1, T_DIVE1 + 0.7)
        FX.append(sand_burst(BURY[0] + 20, BURY[1] - 40, p, 26, 1.1, 6, (190, 350), (350, 900)))
        FX.append(puff(MIR_X, HORIZON - 30, seg(t, T_DIVE1, T_DIVE1 + 0.4), 1.3, "#e6fbff"))
    if T_DIVE1 + 0.5 <= t < T_BURST:
        k = ((t - T_DIVE1) * 2.0) % 1
        FX.append(dust(BURY[0] + 60, BURY[1] - 30, k, 0.35))
    if T_NCATCH <= t < T_NCATCH + 0.9:
        FX.append(heart(n["x"] - 70, n["y"] - 120, seg(t, T_NCATCH + 0.2, T_NCATCH + 0.9), 0.85))
        FX.append(heart(n["x"] + 70, n["y"] - 130, seg(t, T_NCATCH + 0.3, T_NCATCH + 1.0), 0.75))
    if T_BURST <= t < T_BURST + 0.7:
        p = seg(t, T_BURST, T_BURST + 0.7)
        FX.append(sand_burst(BURY[0] + 30, BURY[1] - 60, p, 30, 1.2, 9, (200, 340), (500, 1000)))
        FX.append(impact(BURY[0] + 60, BURY[1] - 60, seg(t, T_BURST, T_BURST + 0.3), "#ffe2a8"))
    if T_BLAND <= t < T_BLAND + 0.45:
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, T_BLAND, T_BLAND + 0.45)))
        FX.append(dust(g["x"], GROUND - 10, seg(t, T_BLAND, T_BLAND + 0.4), 0.6))
    if 6.7 <= t < T_GRIGHT:
        for b in (g, n):
            if b is n and t < T_NRUN:
                continue
            if b is n and t >= T_NHIDE:
                continue
            k = (t * 3.2 + (0.5 if b is n else 0)) % 1
            dr = 1 if b["rot"] >= 0 else -1
            FX.append(dust(b["x"] - dr * 110 * b["sc"], GROUND - 8 + b.get("yo", 0), k, 0.45 * b["sc"]))
            if not b["behind"]:
                FX.append(speed_lines(b["x"] - dr * 130, b["y"], 0 if dr > 0 else 180, 0.6))
    if T_HUG <= t < T_HUG + 0.25:
        FX.append(impact(CX + CR[0] - 10, GY - 10, seg(t, T_HUG, T_HUG + 0.25)))
    if T_HUG + 0.1 <= t < T_OUCH:
        FX.append(heart(g["x"] + 40, g["y"] - 150, seg(t, T_HUG + 0.1, T_OUCH + 0.1), 0.8))
    if T_OUCH <= t < T_OUCH + 0.35:
        FX.append(impact(g["x"] - 30, g["y"] - 20, seg(t, T_OUCH, T_OUCH + 0.35), "#ff9a7a"))
        FX.append(symbol(g["x"] + 10, g["y"] - 185, "!", seg(t, T_OUCH, T_OUCH + 0.5)))
    if T_FLY0 <= t < T_FLY1:
        FX.append(speed_lines(g["x"] + 90, g["y"] + 100, 135, 0.8))
    if T_NDRINK0 <= t < T_BOOM:
        pass
    if T_BOOM <= t < T_BOOM + 0.4:
        p = seg(t, T_BOOM, T_BOOM + 0.4)
        FX.append(impact(G_LAND, GROUND - 20, seg(t, T_BOOM, T_BOOM + 0.3), "#ffe2a8"))
        FX.append(sand_burst(G_LAND, GROUND - 10, p, 24, 1.0, 12, (190, 350), (300, 800)))
        FX.append(dust(G_LAND - 130, GROUND - 10, p, 0.8))
        FX.append(dust(G_LAND + 130, GROUND - 10, p, 0.8))
    if T_BOOM + 0.05 <= t < T_BOOM + 0.6:
        FX.append(stars_ring(g["x"], g["y"] - 135, t, 62))
    if T_BOOM <= t < T_BLAND2:
        bp = bottle_path(t)
        FX.append(droplets(bp[0], bp[1] - 40, seg(t, T_BOOM, T_BOOM + 0.5), 6, 0.45, 5))
    if T_BLAND2 <= t < T_BLAND2 + 0.4:
        FX.append(sand_burst(BOT_LAND[0], GROUND - 6, seg(t, T_BLAND2, T_BLAND2 + 0.45), 12, 0.6, 14))
    if T_GLUG1 <= t < T_DRY + 0.35:
        FX.append(steam_wisps(BOT_LAND[0], GROUND - 4, seg(t, T_GLUG1, T_DRY + 0.35), 4, 0.9))
    if T_ALARM <= t < T_ALARM + 0.45:
        FX.append(symbol(g["x"], g["y"] - 170, "!", seg(t, T_ALARM, T_ALARM + 0.45)))
        FX.append(symbol(n["x"], n["y"] - 160, "!", seg(t, T_ALARM + 0.03, T_ALARM + 0.48)))
    if T_LICK <= t < T_UP:
        k = ((t - T_LICK) * 3) % 1
        FX.append(sand_burst(BOT_LAND[0], GROUND - 4, k, 6, 0.35, int(t * 3)))
    if T_BLEH0 <= t < T_BLEH0 + 0.5:
        p = seg(t, T_BLEH0, T_BLEH0 + 0.5)
        FX.append(sand_burst(g["x"] + 10, g["y"] + 90, p, 10, 0.5, 21, (-40, 40), (300, 600)))
        FX.append(sand_burst(n["x"] - 10, n["y"] + 40, cl(p * 1.1 - 0.05), 8, 0.45, 22, (140, 220), (300, 600)))
    if T_BLEH1 <= t < T_TW1:
        FX.append(heat_lines(t, 200, 820, GY - 150, 6, 0.3))
    tp = tumble_pos(t)
    if tp and tp[1] > GROUND - 60:
        FX.append(dust(tp[0], GROUND - 8, ((tp[0] + 200) / 300) % 1, 0.3))
    if T_GRAB1 - 0.05 <= t < T_GRAB1 + 0.25:
        FX.append(puff(BOT_LAND[0], GROUND - 20, seg(t, T_GRAB1 - 0.05, T_GRAB1 + 0.25), 0.35, "#f0d39c"))
    if T_DROP0 <= t < T_HISS:
        bx, by = l2w(g, 28, -178)
        neck = (bx, by + 62 * BS)
        if t < T_DROPF:
            s_ = 0.5 + 1.3 * seg(t, T_DROP0, T_DROPF)
            FX.append(glint(neck[0] + 30, neck[1], seg(t, T_DROP0, T_DROPF + 0.1), 0.6))
            FX.append(drop_svg(neck[0], neck[1] + 10 * s_, s_))
        else:
            p = ein(seg(t, T_DROPF, T_HISS))
            mx, my = l2w(g, 0, 22)
            FX.append(drop_svg(lerp(neck[0], mx, p), lerp(neck[1] + 18, my, p), 1.8 - 0.6 * p))
    if T_HISS <= t < T_HISS + 0.55:
        mx, my = l2w(g, 0, 22)
        FX.append(steam_wisps(mx, my + 10, seg(t, T_HISS, T_HISS + 0.55), 3, 1.0))
        FX.append(puff(mx, my, seg(t, T_HISS, T_HISS + 0.35), 0.45))
    if T_FAINT1 <= t < T_FAINT1 + 0.4:
        FX.append(dust(g["x"] - 60, GROUND - 10, seg(t, T_FAINT1, T_FAINT1 + 0.4), 0.7))
        FX.append(dust(n["x"] + 60, GROUND - 10, seg(t, T_FAINT1, T_FAINT1 + 0.4), 0.6))
    if t >= T_FAINT1:
        FX.append(heat_lines(t, 220, 800, GY - 140, 6, 0.38))
        FX.append(stars_ring(g["x"] - 20, g["y"] - 120, t, 55))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#ffc46a"/>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "100 miles of sand,", "1 SIP OF WATER"))


# ================================================================ sound
def build_sfx():
    for k in range(int(DUR / 1.2) + 1):
        sfx(k * 1.2, "wind", 0.10, 0.6 + 0.05 * (k % 3))
    sfx(0.0, "pant", 0.5, 0.85); sfx(0.05, "pant", 0.4, 1.5)
    sfx(0.1, "drag", 0.4, 0.8)
    sfx(0.2, "shine", 0.6, 1.3)
    sfx(T_SEE, "gasp", 0.55, 0.9); sfx(T_SEE + 0.03, "gasp", 0.45, 1.7)
    sfx(T_LEAP, "whoosh", 0.8, 1.0); sfx(T_LEAP + 0.03, "hop", 0.5, 1.1)
    sfx(T_BONK, "bonk", 1.0, 1.0); sfx(T_BONK + 0.02, "rubber_bump", 0.6, 1.0)
    sfx(T_BONK + 0.04, "pop", 0.6, 0.9); sfx(T_BONK + 0.1, "zip", 0.5, 1.3)
    sfx(T_BONK + 0.15, "tweet", 0.35, 1.3)
    sfx(T_LAND1, "thud", 0.7, 1.1); sfx(T_LAND1 + 0.02, "sand_plunge", 0.4, 1.4)
    sfx(T_CATCH, "glove_catch", 0.7, 1.2); sfx(T_CATCH + 0.05, "shine", 0.4, 1.5)
    sfx(T_CATCH + 0.15, "laugh", 0.5, 0.8)
    sfx(T_TWIST, "creak", 0.4, 1.9); sfx(T_CAPOFF, "cork_pop", 0.8, 1.1)
    sfx(T_CAPOFF + 0.6, "tink", 0.4, 1.2)
    sfx(T_RAISE0 + 0.1, "ahh", 0.4, 0.8)
    sfx(T_MIR0, "mirage", 0.7, 1.0); sfx(T_MIR0 + 0.7, "mirage", 0.5, 1.06)
    sfx(T_NSEE, "alert", 0.5, 1.6)
    for k in range(4):
        sfx(T_POINT + 0.05 + k * 0.24, "hop", 0.4, 1.5 + 0.05 * k)
    sfx(T_POINT + 0.1, "squeak", 0.5, 1.6)
    sfx(T_PEEK, "blip", 0.4, 0.9)
    sfx(T_TURN, "whoosh", 0.4, 1.4)
    sfx(T_DROOL, "slurp", 0.6, 0.85); sfx(T_DROOL + 0.05, "ahh", 0.4, 0.75)
    sfx(T_TOSS, "whoosh", 0.7, 1.2); sfx(T_TOSS + 0.1, "slide_up", 0.3, 1.4)
    sfx(T_NCATCH, "glove_catch", 0.6, 1.5); sfx(T_NCATCH + 0.05, "squish", 0.4, 1.4)
    sfx(T_NCATCH + 0.3, "laugh", 0.5, 1.6)
    sfx(T_DIVE0, "boing", 0.6, 0.8); sfx(T_DIVE0 + 0.05, "fall_whistle", 0.5, 1.4)
    sfx(T_DIVE1, "sand_plunge", 1.0, 1.0); sfx(T_DIVE1 + 0.02, "thud", 0.6, 0.8)
    sfx(T_DIVE1, "poof", 0.6, 1.2); sfx(T_DIVE1 + 0.05, "blip_down", 0.4, 0.9)
    for k in range(5):
        sfx(T_DIVE1 + 0.55 + k * 0.28, "mff", 0.4, 0.8 + 0.06 * (k % 2))
        sfx(T_DIVE1 + 0.6 + k * 0.28, "dig", 0.25, 1.2)
    sfx(T_NRAISE0, "ahh", 0.4, 1.7)
    sfx(T_BURST, "sand_plunge", 0.9, 0.75); sfx(T_BURST + 0.02, "blast", 0.4, 1.4); sfx(T_BURST + 0.05, "growl", 0.7, 0.9)
    sfx(T_BLAND, "thud", 0.7, 0.9); sfx(T_BLAND + 0.05, "gasp", 0.5, 1.7)
    sfx(T_BLAND + 0.15, "grumble", 0.6, 0.9)
    sfx(6.7, "zoom", 0.6, 1.0)
    for k in range(int((T_GRIGHT - 6.7) / 0.16)):
        sfx(6.7 + k * 0.16, "footfall", 0.35, 1.0 + 0.2 * (k % 2))
    sfx(7.3, "whoosh", 0.5, 1.0); sfx(7.9, "whoosh", 0.5, 1.1); sfx(8.5, "whoosh", 0.5, 1.2)
    sfx(T_NHIDE, "tiptoe", 0.4, 1.3)
    sfx(T_HUG, "squish", 0.8, 0.9); sfx(T_HUG + 0.02, "thud", 0.5, 1.1)
    sfx(T_HUG + 0.12, "ahh", 0.5, 0.8)
    sfx(T_OUCH - 0.08, "laugh", 0.4, 1.7)
    sfx(T_OUCH, "yelp", 1.0, 0.8); sfx(T_OUCH + 0.02, "zap", 0.4, 1.4)
    sfx(T_FLY0, "launch", 0.7, 1.0); sfx(T_FLY0 + 0.05, "yelp", 0.7, 1.0)
    sfx(T_FLY0 + 0.3, "fall_whistle", 0.45, 1.0)
    sfx(T_NDRINK0 + 0.2, "ahh", 0.35, 1.8)
    sfx(T_BOOM, "metal_crash", 0.25, 0.6); sfx(T_BOOM, "blast", 0.5, 0.7); sfx(T_BOOM, "thud", 1.0, 0.7); sfx(T_BOOM + 0.03, "sand_plunge", 0.7, 0.9)
    sfx(T_BOOM + 0.06, "gasp", 0.5, 1.7); sfx(T_BOOM + 0.1, "zip", 0.5, 1.2)
    sfx(T_BOOM + 0.2, "whoosh", 0.4, 1.3)
    sfx(T_BOOM + 0.4, "suspense", 0.3, 1.2)
    sfx(T_BLAND2, "thunk", 0.9, 1.0); sfx(T_BLAND2 + 0.02, "sand_plunge", 0.4, 1.6)
    for k in range(4):
        sfx(T_GLUG0 + 0.05 + k * 0.23, "glug", 0.6, 1.1 + 0.08 * k)
    sfx(T_GLUG1, "sizzle", 0.8, 1.0); sfx(T_GLUG1 + 0.2, "steam", 0.4, 1.2)
    sfx(T_ALARM, "gasp", 0.6, 0.9); sfx(T_ALARM + 0.03, "gasp", 0.5, 1.7)
    sfx(T_DIVE2, "whoosh", 0.5, 1.1)
    for k in range(3):
        sfx(T_LICK + k * 0.2, "lick", 0.7, 0.9 + 0.1 * k)
        sfx(T_LICK + 0.05 + k * 0.2, "lick", 0.5, 1.5)
    sfx(T_UP, "crunch", 0.5, 1.2)
    sfx(T_BLEH0, "bleh", 0.9, 0.8); sfx(T_BLEH0 + 0.05, "bleh", 0.8, 1.5); sfx(T_BLEH0 + 0.1, "spit", 0.6, 1.0)
    sfx(T_TW0, "wind", 0.5, 1.0); sfx(T_TW0 + 0.6, "wind", 0.4, 1.1)
    for k in range(6):
        sfx(T_TW0 + 0.15 + k * 0.3, "rustle", 0.35, 0.9 + 0.1 * (k % 2))
    sfx(T_GRAB1, "cork_pop", 0.6, 0.8)
    for k in range(5):
        sfx(T_HOLD + k * 0.08, "shaker", 0.35, 1.2)
    sfx(T_DROP0 + 0.05, "drip", 0.6, 1.3)
    sfx(T_DROPF, "fall_whistle", 0.25, 2.2)
    sfx(T_HISS, "sizzle", 0.9, 1.3); sfx(T_HISS + 0.02, "steam", 0.4, 1.6)
    sfx(T_DEAD, "blip_down", 0.4, 0.7)
    sfx(T_FAINT0 + 0.1, "slide_down", 0.4, 0.8)
    sfx(T_FAINT1, "thud", 0.9, 0.8); sfx(T_FAINT1 + 0.04, "thud", 0.7, 1.2); sfx(T_FAINT1 + 0.02, "sand_plunge", 0.4, 1.3)
    sfx(T_FAINT1 + 0.2, "tweet", 0.3, 1.1)
