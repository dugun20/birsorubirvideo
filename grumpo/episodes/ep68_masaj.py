"""Grumpo & Nibbo — Episode 68: Only 1 Massage Chair… Who Gets to Relax? (shopping-mall corridor, 60 fps).

Side view of a coin-operated massage chair in a quiet mall corridor (shop windows with icon signs, glossy tiles,
a big potted plant on the left, a low wishing fountain on the right). The chair has a corded remote clipped under
the seat and a console on the armrest: coin slot + 5 level bars. '1 thing, 2 people'.
Structure I (the viewer knows): Nibbo secretly drives the chair from behind the plant; Grumpo thinks it's the chair.
Ending: Grumpo wins.
  Both leap for the chair, bonk mid-air: Grumpo plops into the seat, Nibbo bounces off. Grumpo flicks in a coin:
  LEVEL 1, pure bliss. Nibbo spots the corded remote, sneaks it behind the plant. LEVEL 2: Grumpo jiggles like jelly,
  peeks, nobody there. LEVEL 3: popcorn bounces. Grumpo eyes the plant suspiciously: two eyes blink inside the leaves
  and vanish. LEVEL 4: the chair kneads and rocks him like dough. MAX: the chair hops across the tiles, his glasses
  fly off. Grumpo follows the curly cord, YANKS it: Nibbo shoots out of the plant onto the footrest, hiding the
  remote. Palm out... Nibbo hands it over. Grumpo presses the footrest button: catapult, Nibbo splashes into the
  wishing fountain. LEVEL 1 again, bliss... coin time runs out. Grumpo stretches his arm, plucks the coin stuck on
  Nibbo's head, drops it in the slot: bliss resumes. The fountain jet switches back on under Nibbo and lifts him up.
Hook: "Only 1 massage chair," / "WHO RELAXES?". Counter: none (in-scene level bars).
"""
import math, sys, os, random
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


def leaf_shape(x, y, ang, L, wdt, c1="#3fae5e", c2="#2a8a48", holes=True):
    """monstera-ish leaf from base (x,y) pointing at ang (deg, 0 = up), length L."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})">']
    o.append(f'<path d="M0 0 Q {-wdt:.1f} {-L*0.35:.1f} {-wdt*0.55:.1f} {-L*0.8:.1f} Q 0 {-L*1.05:.1f} {wdt*0.55:.1f} {-L*0.8:.1f} Q {wdt:.1f} {-L*0.35:.1f} 0 0Z" fill="{c1}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M0 0 Q {wdt*0.9:.1f} {-L*0.35:.1f} {wdt*0.5:.1f} {-L*0.8:.1f} Q {wdt*0.2:.1f} {-L*0.95:.1f} 0 {-L*0.98:.1f}Z" fill="{c2}"/>')
    o.append(f'<path d="M0 -6 Q 4 {-L*0.5:.1f} 0 {-L*0.92:.1f}" fill="none" stroke="#8fd89a" stroke-width="4" stroke-linecap="round"/>')
    if holes:
        for k in (0.3, 0.52, 0.72):
            o.append(f'<ellipse cx="{-wdt*0.45:.1f}" cy="{-L*k:.1f}" rx="{wdt*0.14:.1f}" ry="{L*0.035:.1f}" fill="{OL}" opacity="0.55" transform="rotate(-25 {-wdt*0.45:.1f} {-L*k:.1f})"/>')
    o.append('</g>')
    return "".join(o)


def coin(x, y, s=1.0, rot=0.0, edge=1.0):
    """gold coin; edge (0..1) = squash for spinning."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*max(0.12, abs(edge)):.3f} {s:.3f})">'
            f'<circle r="20" fill="#ffc42a" stroke="{OL}" stroke-width="5"/><circle r="12" fill="none" stroke="#e08a10" stroke-width="3"/>'
            '<path d="M-8 -10 q-4 6 0 10" stroke="#fff4b0" stroke-width="4" fill="none" stroke-linecap="round"/></g>')


# ================================================================ timings
GS = 0.92
F = 1500.0                 # floor contact line
WALL_Y = 1345.0            # wall / floor seam
GSX, GSY = 568.0, 1192.0   # Grumpo seated centre
NGY = F - NR               # nibbo standing centre
BP = (440.0, 1318.0)       # backrest pivot
FP = (708.0, 1336.0)       # footrest pivot
ANCHOR = (452.0, 1372.0)   # remote cord clip under the seat
SLOT = (742.0, 1290.0)     # coin slot on the console
PLANT_X = 200.0
FOUNT_X, FOUNT_Y = 1040.0, 1400.0

T_JUMP = 0.40
T_BONK = 0.78
T_GSIT = 1.12
T_NLAND = 1.36
T_COIN0 = 1.62
T_FLICK = 1.98
T_CLINK = 2.30            # LEVEL 1
T_NUP = 2.55
T_NSEE = 3.00
T_SNEAK0 = 3.30
T_GRABR = 4.02            # Nibbo unclips the remote
T_SNEAK1 = 4.55           # behind the plant
T_L2 = 4.85
T_NDUCK = 5.45
T_GPEEK = 5.55
T_GSHRUG = 6.05
T_GSHUT = 6.40
T_NUP2 = 6.45
T_L3 = 6.70
T_L3E = 8.05
T_GSUS0 = 8.20
T_NBLINK = 8.80
T_GSUS1 = 9.15
T_L4 = 9.35
T_L5 = 10.60
T_GLASS = 10.78
T_GSEE = 11.55
T_GGRAB = 11.95
T_YANK = 12.20
T_NLAP = 12.75
T_PALM = 13.25
T_GIVE = 13.70
T_PRESS = 14.15
T_SPLASH = 15.00
T_SET1 = 15.50
T_TIMEUP = 16.20
T_GLOOK = 16.75
T_REACH0 = 17.00
T_PLUCK = 17.42
T_REACH1 = 17.80
T_FLICK2 = 17.92
T_CLINK2 = 18.20
T_JET = 18.50
DUR = 19.90

N_ARC0 = (835.0, 1302.0)   # nibbo on the footrest
N_FOUNT = (FOUNT_X, 1402.0)

EV = []


def sfx(t, name, gain=1.0, pitch=1.0):
    EV.append({"t": round(t, 3), "name": name, "gain": gain, "pitch": pitch})


# ================================================================ chair state
def level(t):
    """massage level shown on the console (0 = off)."""
    if t < T_CLINK:
        return 0
    if t < T_L2:
        return 1
    if t < T_L3:
        return 2
    if t < T_L4:
        return 3
    if t < T_L5:
        return 4
    if t < T_YANK:
        return 5
    if t < T_SET1:
        return 0
    if t < T_TIMEUP:
        return 1
    if t < T_CLINK2:
        return 0
    return 1


def chair_state(t):
    """dx, dy, rot (whole chair), back angle (deg from vertical, + = reclined), foot angle (deg from down, + = forward/up)."""
    dx = dy = rot = 0.0
    ab = 22.0
    af = 48.0
    lv = level(t)
    if lv == 1:
        dx = 1.5 * math.sin(t * 90)
    elif lv == 2:
        dx = 5 * math.sin(t * 110)
        dy = 3 * math.cos(t * 97)
    elif lv == 3:
        dx = 3 * math.sin(t * 80)
    elif lv == 4:
        k = seg(t, T_L4, T_L4 + 0.2)
        ab = 22 + k * (14 + 14 * math.sin((t - T_L4) * 2 * math.pi * 1.7))
        af = 48 + k * 22 * math.sin((t - T_L4) * 2 * math.pi * 1.7 + 1.2)
        dx = 2 * math.sin(t * 70)
    elif lv == 5:
        ph = (t - T_L5) * 7.0
        dy = -26 * abs(math.sin(ph * math.pi))
        dx = 9 * math.sin(t * 61) + 30 * seg(t, T_L5, T_YANK)
        rot = 3.5 * math.sin(t * 37)
        ab = 22 + 10 * math.sin(t * 23)
        af = 48 + 25 * abs(math.sin(t * 19))
    if T_YANK <= t:
        # chair settles where it hopped to
        dx += 30 * (1 - eout(seg(t, T_YANK, T_YANK + 0.5))) * 0 + 30
    if T_PRESS <= t:
        p = seg(t, T_PRESS, T_PRESS + 0.12)
        back = eio(seg(t, T_PRESS + 0.35, T_PRESS + 0.8))
        af = lerp(lerp(48, 168, eout(p)), 48, back) + wob(t, T_PRESS + 0.8, 0.5, 8, 26)
    return {"dx": dx, "dy": dy, "rot": rot, "ab": ab, "af": af}


def cw(c, x, y):
    """chair-local point -> world (applies hop/shake/rot about the base)."""
    ox, oy = 568.0, F
    a = math.radians(c["rot"])
    rx, ry = x - ox, y - oy
    return (ox + rx * math.cos(a) - ry * math.sin(a) + c["dx"], oy + rx * math.sin(a) + ry * math.cos(a) + c["dy"])


def foot_end(c, L=200.0):
    a = math.radians(c["af"])
    return cw(c, FP[0] + L * math.sin(a), FP[1] + L * math.cos(a))


# ================================================================ drawing: world
EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#1a0c30" stop-opacity="0"/><stop offset="1" stop-color="#1a0c30" stop-opacity="0.30"/></radialGradient>'
    '<linearGradient id="mwall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3dcc0"/><stop offset="1" stop-color="#f9e9d4"/></linearGradient>'
    '<linearGradient id="mfloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9c3ae"/><stop offset="1" stop-color="#ead9c6"/></linearGradient>'
    '<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bfe6f5"/><stop offset="1" stop-color="#8cc6e2"/></linearGradient>'
    '<linearGradient id="uph" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0475e"/><stop offset="1" stop-color="#b42a44"/></linearGradient>'
    '<linearGradient id="chrome" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7d8796"/><stop offset="0.45" stop-color="#e6ebf1"/><stop offset="1" stop-color="#8a94a3"/></linearGradient>'
    '<linearGradient id="potg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e8794a"/><stop offset="1" stop-color="#c4542e"/></linearGradient>'
    '<linearGradient id="stone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e4f0"/><stop offset="1" stop-color="#b9b1c9"/></linearGradient>'
    '<linearGradient id="fwater" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd6f7"/><stop offset="1" stop-color="#3aa2dc"/></linearGradient>'
)


def shop(x0, x1, fascia, icon, items):
    o = []
    o.append(f'<rect x="{x0}" y="700" width="{x1-x0}" height="{WALL_Y-700+4}" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{x0}" y="700" width="{x1-x0}" height="96" fill="{fascia}" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{x0}" y="784" width="{x1-x0}" height="12" fill="{OL}" opacity="0.25"/>')
    cx = (x0 + x1) / 2
    o.append(f'<circle cx="{cx}" cy="748" r="38" fill="#ffffff" stroke="{OL}" stroke-width="5"/>{icon(cx, 748)}')
    o.append(f'<rect x="{x0+22}" y="818" width="{x1-x0-44}" height="{WALL_Y-818-6}" fill="url(#glass)" stroke="{OL}" stroke-width="5"/>')
    o.append(items)
    for k in range(3):
        gx = x0 + 60 + k * 70
        o.append(f'<path d="M{gx} 840 l60 -0 l-160 330 h-60z" fill="#ffffff" opacity="0.22"/>')
    o.append(f'<rect x="{x0+22}" y="{WALL_Y-40}" width="{x1-x0-44}" height="34" fill="#efe3d6" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def icon_shoe(x, y):
    return (f'<path d="M{x-24} {y-8} q2 -10 12 -10 q4 10 14 10 l20 6 q8 3 8 10 v4 h-54z" fill="#e84a5f" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M{x-24} {y+10} h54" stroke="#ffffff" stroke-width="3"/>')


def icon_cup(x, y):
    return (f'<path d="M{x-20} {y-12} h34 l-4 30 h-26z" fill="#a0603a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M{x+14} {y-6} q14 0 10 12 q-3 8 -12 6" fill="none" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M{x-8} {y-18} q-6 -8 0 -14 M{x+4} {y-18} q-6 -8 0 -14" fill="none" stroke="#c9a088" stroke-width="3" stroke-linecap="round"/>')


def shoes_items(x0, x1):
    o = []
    for yy in (980, 1150):
        o.append(f'<rect x="{x0+40}" y="{yy}" width="{x1-x0-80}" height="14" fill="#d8c2a8" stroke="{OL}" stroke-width="4"/>')
        for k, c in enumerate(("#3ac0ff", "#ffd23a", "#7be08a")):
            sx = x0 + 80 + k * 120
            if sx > x1 - 90:
                continue
            o.append(f'<path d="M{sx} {yy-4} v-30 q8 -10 20 -6 q6 16 24 18 l30 8 q12 4 12 10 z" fill="{c}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                     f'<path d="M{sx} {yy-8} h86" stroke="#ffffff" stroke-width="5"/>')
    return "".join(o)


def cafe_items(x0, x1):
    o = []
    o.append(f'<rect x="{x0+40}" y="1120" width="{x1-x0-80}" height="16" fill="#c79a74" stroke="{OL}" stroke-width="4"/>')
    for k in range(4):
        cx = x0 + 100 + k * 110
        if cx > x1 - 70:
            continue
        o.append(f'<path d="M{cx-26} 1068 h52 l-6 52 h-40z" fill="#ffffff" stroke="{OL}" stroke-width="4"/><path d="M{cx-24} 1080 h48" stroke="#a0603a" stroke-width="10"/>')
    for k in range(3):
        cx = x0 + 120 + k * 150
        if cx > x1 - 90:
            continue
        o.append(f'<path d="M{cx-50} 1240 h100 v-36 q-50 -30 -100 0z" fill="#ffb6c8" stroke="{OL}" stroke-width="4"/><circle cx="{cx}" cy="1192" r="12" fill="#e8243a" stroke="{OL}" stroke-width="3"/>'
                 f'<rect x="{cx-60}" y="1240" width="120" height="10" fill="#ffffff" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def world_back(t):
    o = []
    o.append(f'<rect x="-800" y="-800" width="3200" height="{WALL_Y+800}" fill="url(#mwall)"/>')
    # upper walkway slab + glass rail (mostly under the hook)
    o.append(f'<rect x="-800" y="520" width="3200" height="70" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="-800" y="590" width="3200" height="18" fill="{OL}" opacity="0.12"/>'
             f'<rect x="-800" y="400" width="3200" height="120" fill="#cdeefa" opacity="0.55"/>')
    for x in range(-760, 2400, 260):
        o.append(f'<rect x="{x}" y="396" width="14" height="128" fill="#b8c4d2" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M-800 396 H2400" stroke="{OL}" stroke-width="10"/><path d="M-800 396 H2400" stroke="#e8eef4" stroke-width="4"/>')
    # hanging light pendants
    for x in (300, 820, 1340):
        o.append(f'<path d="M{x} 608 v40" stroke="{OL}" stroke-width="4"/><path d="M{x-36} 676 q36 -40 72 0z" fill="#ffd96a" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{x}" cy="678" rx="20" ry="6" fill="#fff8d0"/>')
    o.append(shop(-380, 330, "#ff8a5a", icon_shoe, shoes_items(-380, 330)))
    # wall section with pillar
    o.append(f'<rect x="420" y="640" width="90" height="{WALL_Y-640}" fill="#efd2b0" stroke="{OL}" stroke-width="6"/><rect x="436" y="640" width="18" height="{WALL_Y-640}" fill="#fff1df"/>')
    o.append(shop(880, 1560, "#3fb7a0", icon_cup, cafe_items(880, 1560)))
    # floor
    o.append(f'<rect x="-800" y="{WALL_Y}" width="3200" height="1400" fill="url(#mfloor)"/>')
    o.append(f'<path d="M-800 {WALL_Y} H2400" stroke="{OL}" stroke-width="7"/><rect x="-800" y="{WALL_Y+3}" width="3200" height="14" fill="#c4a98f"/>')
    vx, vy = 600.0, 700.0
    for k in range(-14, 22):
        xb = vx + k * 150
        xt = lerp(vx, xb, (WALL_Y + 17 - vy) / (2700 - vy))
        o.append(f'<path d="M{xt:.0f} {WALL_Y+17} L{xb:.0f} 2700" stroke="#c9b29c" stroke-width="3"/>')
    for yy in (1385, 1440, 1515, 1615, 1745, 1915):
        o.append(f'<path d="M-800 {yy} H2400" stroke="#c9b29c" stroke-width="3"/>')
    o.append('<path d="M-200 1560 L1400 1470 L1500 1500 L-100 1600Z" fill="#ffffff" opacity="0.18"/>')
    return "".join(o)


def plant_pot():
    x = PLANT_X
    return (f'<path d="M{x-92} 1326 h184 l-22 172 h-140z" fill="url(#potg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="{x-104}" y="1306" width="208" height="34" rx="10" fill="#f08a5a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x-70} 1360 l-10 120" stroke="#ffb08a" stroke-width="8" stroke-linecap="round" opacity="0.7"/>'
            f'<ellipse cx="{x}" cy="1312" rx="88" ry="10" fill="#5a3a26"/>')


LEAVES_BACK = [(-70, -24, 300, 70), (-30, -6, 360, 80), (18, 8, 380, 82), (60, 22, 320, 72), (95, 34, 250, 60)]
LEAVES_FRONT = [(-60, -58, 230, 66), (-30, -86, 190, 56), (40, 70, 220, 64), (12, 92, 170, 52), (-50, -40, 330, 76), (55, 46, 300, 74)]


def plant_back(t, rustle):
    o = []
    x, y = PLANT_X, 1310
    for k, (dx, ang, L, w) in enumerate(LEAVES_BACK):
        a = ang + rustle * 7 * math.sin(t * 40 + k)
        o.append(f'<path d="M{x+dx*0.3:.0f} {y} Q {x+dx*0.6:.0f} {y-L*0.4:.0f} {x+dx + L*math.sin(math.radians(a))*0.6:.0f} {y - L*0.75:.0f}" fill="none" stroke="#2a7a40" stroke-width="8"/>')
        o.append(leaf_shape(x + dx * 0.3, y - 10, a, L, w, "#36a058", "#27804a"))
    return "".join(o)


def plant_front(t, rustle, burst=0.0):
    o = []
    x, y = PLANT_X, 1312
    for k, (dx, ang, L, w) in enumerate(LEAVES_FRONT):
        a = ang + rustle * 9 * math.sin(t * 46 + k * 1.7) + burst * (22 if ang > 0 else -22)
        o.append(leaf_shape(x + dx * 0.2, y, a, L * (1 - 0.1 * burst), w, "#4cc26c", "#34a055"))
    return "".join(o)


def leaf_burst(t):
    if not (T_YANK <= t < T_YANK + 0.9):
        return ""
    p = seg(t, T_YANK, T_YANK + 0.9)
    rnd = random.Random(8)
    o = []
    for k in range(7):
        a = math.radians(rnd.uniform(200, 340))
        v = rnd.uniform(400, 800)
        cx = PLANT_X + v * math.cos(a) * p
        cy = 1240 + v * math.sin(a) * p + 900 * p * p
        o.append(f'<g opacity="{1-p*0.7:.2f}">' + leaf_shape(cx, cy, rnd.uniform(-180, 180) + 400 * p, 70, 26, "#4cc26c", "#34a055", False) + '</g>')
    return "".join(o)


def fountain_back(t, jet):
    x, y = FOUNT_X, FOUNT_Y
    o = []
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="205" ry="48" fill="url(#stone)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<ellipse cx="{x}" cy="{y+4}" rx="180" ry="36" fill="url(#fwater)" stroke="#2b6fa8" stroke-width="3"/>')
    for (cx, cy) in [(-110, 8), (-60, 18), (40, 14), (96, 4), (130, 14), (-20, 22), (70, 22)]:
        o.append(f'<ellipse cx="{x+cx}" cy="{y+cy}" rx="11" ry="5" fill="#ffc42a" stroke="#b07a10" stroke-width="2" opacity="0.85"/>')
    o.append(f'<path d="M{x-150} {y-4} q30 -8 60 0 M{x+40} {y+12} q30 -8 60 0" stroke="#d6f4ff" stroke-width="4" fill="none" stroke-linecap="round"/>')
    o.append(f'<rect x="{x-14}" y="{y-10}" width="28" height="18" rx="5" fill="url(#chrome)" stroke="{OL}" stroke-width="4"/>')
    if jet > 0:
        h = 200 * jet
        for side in (-1, 1):
            o.append(f'<path d="M{x} {y-h:.0f} Q {x+side*70} {y-h-30:.0f} {x+side*120} {y-10}" fill="none" stroke="#bfefff" stroke-width="{10*jet:.1f}" stroke-linecap="round" opacity="0.85"/>')
        o.append(f'<path d="M{x-9} {y-6} L{x-6} {y-h:.0f} L{x+6} {y-h:.0f} L{x+9} {y-6}Z" fill="#cff2ff" stroke="#5ab0dc" stroke-width="3"/>')
        o.append(f'<ellipse cx="{x}" cy="{y-h:.0f}" rx="{16*jet:.1f}" ry="{10*jet:.1f}" fill="#e8faff"/>')
    return "".join(o)


def fountain_front(t, ripple=0.0):
    x, y = FOUNT_X, FOUNT_Y
    o = []
    rr = 1 + 0.1 * ripple * math.sin(t * 20)
    o.append(f'<path d="M{x-180} {y+4} A180 36 0 0 0 {x+180} {y+4}" fill="none" stroke="#5cc4f2" stroke-width="10" opacity="0.8"/>')
    if ripple > 0:
        o.append(f'<ellipse cx="{x}" cy="{y+6}" rx="{120*rr:.1f}" ry="{22*rr:.1f}" fill="none" stroke="#e8faff" stroke-width="5" opacity="{0.8*ripple:.2f}"/>')
    o.append(f'<path d="M{x-205} {y} A205 48 0 0 0 {x+205} {y} L{x+196} {y+86} A196 30 0 0 1 {x-196} {y+86}Z" fill="url(#stone)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M{x-205} {y} A205 48 0 0 0 {x+205} {y}" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.6"/>')
    for k in range(-3, 4):
        o.append(f'<path d="M{x + k*58} {y+48 - abs(k)*4} v{40 - abs(k)*2}" stroke="#a49cb6" stroke-width="3"/>')
    return "".join(o)


# ================================================================ drawing: chair
def bars_svg(x, y, lv, t, timeup=0.0):
    """console face: 5 level bars (bottom up) + coin slot."""
    cols = ["#5fd36a", "#a8e05a", "#ffd23a", "#ff9a2a", "#ff3a3a"]
    o = [f'<rect x="{x-44}" y="{y-112}" width="88" height="136" rx="14" fill="#2c2840" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x-34}" y="{y-102}" width="68" height="84" rx="6" fill="#141224"/>']
    for k in range(5):
        on = k < lv
        if lv == 5 and on:
            on = (int(t * 12) % 2 == 0) or k < 4
        w = 26 + k * 7
        yy = y - 30 - k * 15
        o.append(f'<rect x="{x-w/2:.0f}" y="{yy}" width="{w}" height="11" rx="4" fill="{cols[k] if on else "#3a3654"}"/>')
    # coin slot + coin icon
    blink = timeup > 0 and int(timeup * 8) % 2 == 0
    o.append(f'<rect x="{x-20}" y="{y-6}" width="40" height="10" rx="5" fill="#0a0814" stroke="{"#ff3a3a" if blink else "#8a86a6"}" stroke-width="3"/>')
    o.append(coin(x + 0, y + 16, 0.32) if not blink else f'<circle cx="{x}" cy="{y+16}" r="8" fill="#ff3a3a"/>')
    return "".join(o)


def chair_back(c, t):
    """backrest, base, seat cushion, footrest (drawn behind Grumpo)."""
    o = []
    # base pedestal
    bx0, by0 = cw(c, 568, 1350)
    o.append(f'<ellipse cx="{568 + c["dx"]:.1f}" cy="{F - 4:.1f}" rx="{170 - abs(c["dy"])*1.5:.1f}" ry="22" fill="url(#shadow)"/>')
    o.append(f'<g transform="translate({c["dx"]:.1f} {c["dy"]:.1f}) rotate({c["rot"]:.2f} 568 {F})">')
    o.append(f'<path d="M520 1350 L500 1478 h136 L616 1350Z" fill="url(#chrome)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<rect x="430" y="1470" width="276" height="28" rx="14" fill="#3a3650" stroke="{OL}" stroke-width="6"/>')
    # backrest
    a = c["ab"]
    o.append(f'<g transform="translate({BP[0]} {BP[1]}) rotate({-a:.2f})">'
             f'<rect x="-66" y="-430" width="128" height="450" rx="56" fill="url(#uph)" stroke="{OL}" stroke-width="7"/>'
             f'<rect x="-48" y="-404" width="30" height="390" rx="15" fill="#f07186" opacity="0.6"/>'
             f'<path d="M-60 -300 h116 M-60 -180 h116" stroke="#8a1c32" stroke-width="5" opacity="0.7"/>'
             f'<rect x="-58" y="-470" width="112" height="76" rx="34" fill="#ef6278" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M-36 -452 q30 -10 62 0" stroke="#ffb3c0" stroke-width="7" fill="none" stroke-linecap="round"/>'
             '</g>')
    # seat cushion
    o.append(f'<rect x="418" y="1290" width="304" height="70" rx="30" fill="url(#uph)" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M444 1304 h240" stroke="#f58a9c" stroke-width="8" stroke-linecap="round" opacity="0.8"/>')
    # footrest
    af = c["af"]
    o.append(f'<g transform="translate({FP[0]} {FP[1]}) rotate({-af:.2f})">'
             f'<rect x="-44" y="-12" width="88" height="226" rx="38" fill="url(#uph)" stroke="{OL}" stroke-width="7"/>'
             f'<rect x="-28" y="6" width="20" height="186" rx="10" fill="#f07186" opacity="0.6"/>'
             f'<circle cx="0" cy="0" r="16" fill="url(#chrome)" stroke="{OL}" stroke-width="5"/>'
             '</g>')
    # remote clip
    o.append(f'<rect x="{ANCHOR[0]-14}" y="{ANCHOR[1]-12}" width="28" height="20" rx="6" fill="#3a3650" stroke="{OL}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def chair_front(c, t, lv, timeup=0.0):
    o = [f'<g transform="translate({c["dx"]:.1f} {c["dy"]:.1f}) rotate({c["rot"]:.2f} 568 {F})">']
    # side panel + armrest
    o.append(f'<path d="M452 1300 L470 1362 h236 L722 1300Z" fill="#9c2238" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M480 1318 h214" stroke="#c63a52" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<rect x="440" y="1262" width="300" height="48" rx="24" fill="url(#uph)" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M466 1275 h230" stroke="#f58a9c" stroke-width="7" stroke-linecap="round"/>')
    o.append(bars_svg(SLOT[0], SLOT[1], lv, t, timeup))
    # glow when running
    if lv > 0:
        o.append(f'<circle cx="{SLOT[0]}" cy="{SLOT[1]-60}" r="{60 + 6*math.sin(t*9):.1f}" fill="#fff3a0" opacity="0.10"/>')
    o.append('</g>')
    return "".join(o)


def remote(x, y, rot=0.0, s=1.0, glow=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-20" y="-40" width="40" height="80" rx="12" fill="#e8ecf2" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="0" cy="-20" r="9" fill="#ff3a3a" stroke="{OL}" stroke-width="3"/>'
            f'<path d="M-8 2 l8 -9 l8 9z M-8 14 l8 9 l8 -9z" fill="#5fd36a" stroke="{OL}" stroke-width="2.5" stroke-linejoin="round"/>'
            + (f'<circle cx="0" cy="-20" r="18" fill="#ff8a8a" opacity="{0.5*glow:.2f}"/>' if glow > 0 else "") +
            '</g>')


def cord(p0, p1, t, slack=60.0, tight=0.0):
    """curly phone-style cord from p0 to p1."""
    n = 34
    pts = []
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]) + 1e-6
    nx, ny = -(p1[1] - p0[1]) / L, (p1[0] - p0[0]) / L
    for k in range(n + 1):
        u = k / n
        x = lerp(p0[0], p1[0], u)
        y = lerp(p0[1], p1[1], u) + slack * (1 - tight) * 4 * u * (1 - u)
        curl = 9 * (1 - tight * 0.7) * math.sin(u * 2 * math.pi * 11)
        pts.append(f"{x + nx*curl:.1f},{y + ny*curl:.1f}")
    pl = " ".join(pts)
    return (f'<polyline points="{pl}" fill="none" stroke="{OL}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#5a5670" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')


def glasses_sprite(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})"><rect x="-80" y="-18" width="66" height="38" rx="14" fill="#1a1a22"/><rect x="14" y="-18" width="66" height="38" rx="14" fill="#1a1a22"/>'
            '<path d="M-14 -2 h28" stroke="#1a1a22" stroke-width="8"/><path d="M-66 -10 h20 M28 -10 h20" stroke="#5a5a70" stroke-width="5" stroke-linecap="round"/></g>')


GL_START = (GSX, GSY - 84 * GS)
GL_END = (300.0, 1488.0)


def glasses_pos(t):
    if t < T_GLASS:
        return None
    p = seg(t, T_GLASS, T_GLASS + 0.7)
    x = lerp(GL_START[0] + 30, GL_END[0], p)
    y = lerp(GL_START[1], GL_END[1], p) - 420 * 4 * p * (1 - p) * 0.9
    rot = -720 * eout(p)
    if p >= 1:
        y += -18 * abs(math.sin((t - T_GLASS - 0.7) * 14)) * max(0, 1 - (t - T_GLASS - 0.7) * 3)
    return x, y, rot


# ================================================================ Grumpo
def g_state(t, c):
    st = {"x": GSX, "y": GSY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "grumpy", "face": None, "look": (0, 0),
          "red": 0.0, "hl": None, "hr": None, "glasses": "up", "arm_long": None}
    seat = (GSX + c["dx"], GSY + c["dy"])
    lv = level(t)
    rest_l = (476.0 + c["dx"], 1270.0 + c["dy"])
    rest_r = (656.0 + c["dx"], 1268.0 + c["dy"])
    if t < T_GSIT:
        # run in from the left, leap, bonk, drop into the seat
        if t < T_JUMP:
            p = t / T_JUMP
            x = lerp(250, 330, p)
            y = F - GR * GS / 0.92 - 8 * abs(math.sin(t * 22))
            st.update(x=x, y=F - GR - 6 * abs(math.sin(t * 22)), ex="angry", look=(1, 0))
            st["hl"] = (x - 120, st["y"] + 40 - 30 * math.sin(t * 22))
            st["hr"] = (x + 110, st["y"] + 30 + 30 * math.sin(t * 22))
        elif t < T_BONK:
            p = seg(t, T_JUMP, T_BONK)
            x, y = arc(eout(p), (330, F - GR), (470, 1050), 140)
            st.update(x=x, y=y, ex="angry", look=(1, -0.3), rot=10 * p)
            st["hl"] = (x - 90, y - 100)
            st["hr"] = (x + 120, y - 60)
        else:
            p = seg(t, T_BONK, T_GSIT)
            x, y = arc(p, (470, 1050), seat, -20)
            y = lerp(1050, seat[1], ein(p) * 0.4 + p * 0.6)
            st.update(x=x, y=y, face="dizzy", rot=lerp(10, 0, p))
        if T_BONK <= t < T_BONK + 0.08:
            st["sx"], st["sy"] = 1.18, 0.84
        return st
    st["x"], st["y"] = seat
    sx_, sy_ = squash(t, T_GSIT, 0.3, 0.25)
    st["sx"], st["sy"] = sx_, sy_
    st["hl"], st["hr"] = rest_l, rest_r
    if t < T_COIN0:
        st["ex"] = "smug"
        st["look"] = (1, 0)
        if t < T_GSIT + 0.25:
            st["face"] = "dizzy"
        return st
    if t < T_CLINK:
        st["ex"] = "smug"
        st["look"] = (1, 0.3)
        # pull a coin, flick it into the slot
        p = seg(t, T_COIN0, T_FLICK)
        st["hr"] = (lerp(rest_r[0], 690, eio(p)), lerp(rest_r[1], 1120, eio(p)))
        if t >= T_FLICK:
            q = seg(t, T_FLICK, T_FLICK + 0.15)
            st["hr"] = (690 + 20 * q, 1120 - 20 * q)
        return st
    # ---------------- massage phases
    jx = jy = 0.0
    if lv == 1:
        st["face"] = "bliss"
        jy = 2 * math.sin(t * 50)
        st["sx"], st["sy"] = 1 + 0.02 * math.sin(t * 50), 1 - 0.02 * math.sin(t * 50)
        if t < T_CLINK + 0.3:
            st["face"] = None
            st["ex"] = "smug"
    if T_L2 <= t < T_L3:
        f = math.sin(t * 95)
        st["sx"], st["sy"] = 1 + 0.07 * f, 1 - 0.07 * f
        jx = 6 * math.sin(t * 83)
        st["face"] = "bliss"
        if T_GPEEK <= t < T_GSHRUG:
            st["face"] = "peek"
            st["look"] = (-1, 0) if t < T_GPEEK + 0.25 else (1, 0)
        elif T_GSHRUG <= t < T_GSHUT:
            st["face"] = None
            st["ex"] = "grumpy"
            st["look"] = (0, 0)
            p = seg(t, T_GSHRUG, T_GSHUT)
            sh = math.sin(p * math.pi)
            st["hl"] = (rest_l[0] - 30 * sh, rest_l[1] - 110 * sh)
            st["hr"] = (rest_r[0] + 30 * sh, rest_r[1] - 110 * sh)
            jy -= 12 * sh
    if T_L3 <= t < T_L4:
        if t < T_L3E:
            per = 0.335
            k = (t - T_L3) % per
            p = k / per
            jy = -110 * 4 * p * (1 - p)
            st["face"] = None
            st["ex"] = "shock"
            st["rot"] = 8 * math.sin((t - T_L3) * 9)
            st["hl"] = (st["x"] - 160, st["y"] + jy - 120 - 30 * math.sin(t * 30))
            st["hr"] = (st["x"] + 160, st["y"] + jy - 110 + 30 * math.sin(t * 30))
            if p < 0.12 or p > 0.88:
                st["sx"], st["sy"] = 1.14, 0.88
        else:
            st["ex"] = "suspicious"
            st["look"] = (-1, 0.2)
            if t < T_GSUS0:
                st["ex"] = "grumpy"
                st["look"] = (0, 0)
            if t >= T_GSUS1:
                st["ex"] = "grumpy"
                st["look"] = (0, 0)
                st["face"] = "bliss" if t > T_GSUS1 + 0.12 else None
            jx = 2 * math.sin(t * 60)
    if T_L4 <= t < T_L5:
        ph = (t - T_L4) * 2 * math.pi * 1.7
        st["sx"], st["sy"] = 1 + 0.2 * math.sin(ph), 1 - 0.2 * math.sin(ph)
        st["rot"] = 10 * math.sin(ph + 1.0)
        jx = -14 * math.sin(ph + 0.5)
        jy = 8 * math.sin(ph)
        st["face"] = "squash"
        st["hl"] = (rest_l[0] - 20 * math.sin(ph), rest_l[1])
        st["hr"] = (rest_r[0] + 20 * math.sin(ph), rest_r[1])
    if T_L5 <= t < T_YANK:
        jx = 12 * math.sin(t * 71)
        jy = -20 * abs(math.sin((t - T_L5) * 7.0 * math.pi + 0.6))
        st["rot"] = 6 * math.sin(t * 43)
        st["face"] = "dizzy" if t < T_GSEE else None
        st["glasses"] = "up" if t < T_GLASS else "none"
        st["hl"] = (rest_l[0] + 8 * math.sin(t * 50), rest_l[1] + jy)
        st["hr"] = (rest_r[0] + 8 * math.sin(t * 47), rest_r[1] + jy)
        if t >= T_GSEE:
            st["ex"] = "suspicious" if t < T_GSEE + 0.22 else "angry"
            st["look"] = (-1, 0.8)
            st["red"] = 0.4 * seg(t, T_GSEE + 0.2, T_GGRAB)
        if t >= T_GGRAB - 0.2:
            p = eout(seg(t, T_GGRAB - 0.2, T_GGRAB))
            st["hl"] = (lerp(rest_l[0], 360, p), lerp(rest_l[1], 1420, p))
    if t >= T_GLASS:
        st["glasses"] = "none"
    if T_YANK <= t:
        st["ex"] = "angry"
        st["red"] = 0.45
        st["look"] = (-1, 0.6)
        if t < T_YANK + 0.25:
            p = eout(seg(t, T_YANK, T_YANK + 0.12))
            st["hl"] = (lerp(360, 470, p), lerp(1420, 1180, p))
            jx = -10 * p
        elif t < T_NLAP + 0.1:
            st["hl"] = (480 + c["dx"], 1190)
            st["look"] = (1, -0.4)
        else:
            st["look"] = (1, 0)
            st["hl"] = rest_l
    if T_NLAP <= t < T_PRESS:
        st["look"] = (1, 0)
        st["ex"] = "angry"
        st["red"] = 0.5 + 0.1 * math.sin(t * 8)
        if t >= T_PALM:
            p = eback(seg(t, T_PALM, T_PALM + 0.25))
            st["hr"] = (lerp(rest_r[0], 720, p), lerp(rest_r[1], 1180, p))
        if t >= T_GIVE + 0.1:
            st["ex"] = "smug"
            st["red"] = 0.5 * (1 - seg(t, T_GIVE + 0.1, T_GIVE + 0.4))
            p = eio(seg(t, T_GIVE + 0.1, T_GIVE + 0.35))
            st["hr"] = (lerp(720, 650, p), lerp(1180, 1150, p))
    if T_PRESS <= t < T_SET1:
        st["hr"] = (650 + c["dx"], 1150)
        st["face"] = "laugh" if t > T_PRESS + 0.15 else None
        st["ex"] = "smug"
        st["red"] = 0
        st["look"] = (1, -0.3)
        if st["face"] == "laugh":
            jy = -6 * abs(math.sin(t * 18))
    if t >= T_SET1:
        st["red"] = 0
        st["hr"] = (650 + c["dx"], 1150) if t < T_SET1 + 0.3 else rest_r
        st["face"] = "bliss"
        if lv == 1:
            jy = 2 * math.sin(t * 50)
    if T_TIMEUP <= t < T_CLINK2:
        jy = 0
        st["face"] = "peek" if t < T_GLOOK else None
        st["look"] = (1, 0.4)
        st["ex"] = "suspicious" if t < T_REACH0 else "smug"
        if t >= T_GLOOK:
            st["look"] = (1, 0.3)
        # long rubbery arm to Nibbo's head
        if T_REACH0 <= t < T_REACH1:
            if t < T_PLUCK:
                p = eout(seg(t, T_REACH0, T_PLUCK))
            else:
                p = 1 - eio(seg(t, T_PLUCK, T_REACH1))
            hx = lerp(rest_r[0], N_FOUNT[0] + 2, p)
            hy = lerp(rest_r[1], N_FOUNT[1] - NR - 22, p) - 90 * math.sin(p * math.pi)
            st["hr"] = (hx, hy)
            st["arm_long"] = True
        elif t >= T_REACH1:
            p = seg(t, T_REACH1, T_FLICK2)
            st["hr"] = (lerp(rest_r[0], 700, p), lerp(rest_r[1], 1170, p))
            if t >= T_FLICK2:
                q = seg(t, T_FLICK2, T_FLICK2 + 0.12)
                st["hr"] = (700 + 14 * q, 1170 - 16 * q)
    if t >= T_CLINK2:
        st["face"] = "bliss"
        st["ex"] = "smug"
        jy = 2 * math.sin(t * 50)
        st["hr"] = rest_r
        if t > T_CLINK2 + 0.7:
            st["sx"], st["sy"] = 1 + 0.03 * math.sin(t * 3), 1 - 0.03 * math.sin(t * 3)
    st["x"] += jx
    st["y"] += jy
    return st


def coin_pos(t, g):
    """the first coin (Grumpo -> slot)."""
    if T_COIN0 + 0.05 <= t < T_FLICK:
        return g["hr"][0], g["hr"][1] - 22, 0, math.cos(t * 3)
    if T_FLICK <= t < T_CLINK:
        p = seg(t, T_FLICK, T_CLINK)
        x, y = arc(p, (700, 1100), (SLOT[0] + 30, SLOT[1] - 10), 160)
        return x, y, 0, math.cos(p * 30)
    return None


def coin2_pos(t, g, n):
    if T_SPLASH + 0.35 <= t < T_PLUCK:
        return n["x"] + 4, n["y"] - NR - 10, -12, 1.0
    if T_PLUCK <= t < T_FLICK2:
        return g["hr"][0], g["hr"][1] - 20, 0, math.cos(t * 4)
    if T_FLICK2 <= t < T_CLINK2:
        p = seg(t, T_FLICK2, T_CLINK2)
        x, y = arc(p, (712, 1150), (SLOT[0] + 30, SLOT[1] - 10), 130)
        return x, y, 0, math.cos(p * 30)
    return None


# ================================================================ Nibbo
def n_state(t, c, g):
    st = {"x": 900.0, "y": NGY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "ex": "happy", "face": None, "look": (0, 0),
          "hands": [], "layer": "w", "remote": None, "hb": None}
    if t < T_NLAND:
        if t < T_JUMP:
            x = lerp(860, 800, t / T_JUMP)
            st.update(x=x, y=NGY - 10 * abs(math.sin(t * 24)), ex="happy", face="frown", look=(-1, 0))
            st["hands"] = [(x - 110, st["y"] + 20 + 25 * math.sin(t * 24)), (x + 100, st["y"] + 20 - 25 * math.sin(t * 24))]
        elif t < T_BONK:
            p = seg(t, T_JUMP, T_BONK)
            x, y = arc(eout(p), (800, NGY), (690, 1040), 150)
            st.update(x=x, y=y, face="frown", look=(-1, -0.3), rot=-10 * p)
            st["hands"] = [(x - 110, y - 70), (x + 90, y - 90)]
        else:
            p = seg(t, T_BONK, T_NLAND)
            x, y = arc(p, (690, 1040), (905, NGY + 30), 180)
            st.update(x=x, y=y, ex="dizzy", rot=-540 * p)
        if T_BONK <= t < T_BONK + 0.08:
            st["sx"], st["sy"] = 0.84, 1.16
        return st
    st["x"], st["y"] = 905.0, NGY + 30
    sx_, sy_ = squash(t, T_NLAND, 0.3, 0.3)
    st["sx"], st["sy"] = sx_ * 1.06, sy_ * 0.94
    if t < T_NUP:
        st["ex"] = "dizzy"
        return st
    if t < T_SNEAK0:
        st["y"] = NGY + 30 * (1 - eout(seg(t, T_NUP, T_NUP + 0.25)))
        st["sx"] = st["sy"] = 1
        st["face"] = "frown"
        st["look"] = (-1, 0)
        if t >= T_NSEE:
            st["face"] = "gasp"
            st["look"] = (-1, 0.6)
        return st
    # ---------------- sneak behind the chair to the plant
    if t < T_SNEAK1:
        p = seg(t, T_SNEAK0, T_SNEAK1)
        x = lerp(905, PLANT_X + 10, eio(p))
        hop = abs(math.sin((t - T_SNEAK0) * 9.5))
        st.update(x=x, y=NGY - 34 * hop, face="sly", look=(-1, 0), layer="w" if x > PLANT_X + 120 else "back")
        st["sx"], st["sy"] = 1 + 0.06 * (1 - hop), 1 - 0.06 * (1 - hop)
        st["hands"] = [(x - 100, st["y"] - 40 - 10 * hop), (x + 90, st["y"] - 50)]
        if t >= T_GRABR:
            st["remote"] = (st["hands"][0][0], st["hands"][0][1] - 20)
        return st
    # ---------------- behind the plant (back layer)
    st["layer"] = "back"
    st["x"] = PLANT_X + 10
    st["face"] = "sly"
    st["look"] = (1, 0)
    peek_y = 1282.0
    hide_y = 1392.0
    y = peek_y
    if t < T_SNEAK1 + 0.25:
        y = lerp(NGY - 30, peek_y, eio(seg(t, T_SNEAK1, T_SNEAK1 + 0.25)))
    if T_NDUCK <= t < T_NUP2 + 0.25:
        p = eout(seg(t, T_NDUCK, T_NDUCK + 0.12)) * (1 - eio(seg(t, T_NUP2, T_NUP2 + 0.25)))
        y = lerp(peek_y, hide_y, p)
    if T_GSUS0 <= t < T_GSUS1 + 0.2:
        st["face"] = "gasp"
        st["look"] = (1, 0)
        if t >= T_NBLINK:
            p = eio(seg(t, T_NBLINK, T_NBLINK + 0.18)) * (1 - eio(seg(t, T_GSUS1, T_GSUS1 + 0.2)))
            y = lerp(peek_y, hide_y, p)
            st["face"] = "squish" if t < T_NBLINK + 0.1 else "gasp"
    if T_L5 - 0.1 <= t < T_YANK:
        # leans out to laugh while the chair goes wild
        p = eio(seg(t, T_L5 - 0.1, T_L5 + 0.2)) * (1 - eio(seg(t, T_GSEE, T_GSEE + 0.2)))
        st["x"] = PLANT_X + 10 + 130 * p
        y = lerp(peek_y, NGY - 20, p)
        st["rot"] = 14 * p
        st["face"] = "laugh" if p > 0.5 else "sly"
        if t >= T_GSEE:
            st["face"] = "gasp"
        st["layer"] = "back" if p < 0.5 else "mid"
    st["y"] = y
    # the remote in his hand while hidden (thumb on buttons)
    hx, hy = st["x"] + 100, st["y"] + 10
    if st["layer"] == "mid":
        hx, hy = st["x"] + 95, st["y"] - 10
    press = 0.0
    for tb in (T_L2, T_L3 - 0.12, T_L3, T_L4 - 0.2, T_L4 - 0.1, T_L4, T_L5):
        if 0 <= t - tb < 0.12:
            press = 1 - (t - tb) / 0.12
    st["remote"] = (hx, hy)
    st["press"] = press
    st["hands"] = [(hx + 2, hy + 18), (hx - 16, hy - 26 + 10 * press)]
    if t < T_YANK:
        return st
    # ---------------- yanked out onto the footrest
    st["layer"] = "w"
    fe = foot_end(c, 150)
    if t < T_NLAP:
        p = seg(t, T_YANK, T_NLAP)
        x, y = arc(eout(p), (PLANT_X + 10, peek_y), N_ARC0, 330)
        st.update(x=x, y=y, face="gasp", look=(1, 0), rot=380 * eio(p))
        st["remote"] = (x - 90, y + 20)
        st["hands"] = [(x - 90, y + 30)]
        return st
    st["x"], st["y"] = N_ARC0
    st["rot"] = 0
    sx_, sy_ = squash(t, T_NLAP, 0.3, 0.25)
    st["sx"], st["sy"] = sx_, sy_
    if t < T_PRESS:
        st["face"] = "grin"
        st["look"] = (-1, -0.2)
        st["remote"] = None
        st["hb"] = (N_ARC0[0] + 70, N_ARC0[1] + 30)   # remote hidden behind his back
        st["hands"] = [(N_ARC0[0] + 96, N_ARC0[1] + 40)]
        if t >= T_PALM + 0.2:
            st["face"] = "nervous" if t < T_GIVE else "grin"
            st["ex"] = "nervous"
            if t < T_GIVE:
                st["face"] = None
        if t >= T_GIVE - 0.25:
            p = eio(seg(t, T_GIVE - 0.25, T_GIVE))
            hx = lerp(N_ARC0[0] + 96, 728, p)
            hy = lerp(N_ARC0[1] + 40, 1176, p)
            st["hands"] = [(hx, hy)]
            st["hb"] = None
            st["remote"] = (hx - 6, hy - 22) if t < T_GIVE else None
            if t >= T_GIVE:
                q = seg(t, T_GIVE, T_GIVE + 0.25)
                st["hands"] = [(lerp(728, N_ARC0[0] + 70, q), lerp(1176, N_ARC0[1] + 50, q))]
        if t >= T_GIVE + 0.2:
            st["face"] = "grin"
            st["ex"] = "happy"
        return st
    # ---------------- catapulted into the fountain
    if t < T_SPLASH:
        p = seg(t, T_PRESS + 0.06, T_SPLASH)
        x, y = arc(p, N_ARC0, N_FOUNT, 360)
        st.update(x=x, y=y, face="gasp", look=(0, -1), rot=-500 * p, layer="air")
        st["hands"] = [(x - 120, y - 60 + 20 * math.sin(t * 30)), (x + 120, y - 60 - 20 * math.sin(t * 30))]
        return st
    st["layer"] = "fount"
    st["x"], st["y"] = N_FOUNT
    st["ex"] = "dizzy"
    st["face"] = None
    sx_, sy_ = squash(t, T_SPLASH, 0.35, 0.3)
    st["sx"], st["sy"] = sx_, sy_
    if t >= T_SPLASH + 0.6:
        st["ex"] = "happy"
        st["face"] = "deadpan"
        st["look"] = (-1, 0)
    if T_PLUCK <= t < T_PLUCK + 0.2:
        st["face"] = "squish"
    if t >= T_JET:
        p = eout(seg(t, T_JET, T_JET + 0.5))
        st["y"] = N_FOUNT[1] - 230 * p + 10 * math.sin((t - T_JET) * 9) * p
        st["face"] = "deadpan"
        st["look"] = (-1, 0.2)
        st["layer"] = "fountup"
    return st


# ================================================================ character drawing
def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    s = GS
    ex = g["ex"] if g["face"] is None else "none"
    o = [grumpo(ctx, x, y, s, ex, g.get("red", 0.0), g["glasses"], g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)]
    if g["face"]:
        o.append(g_face2(x, y, s, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    return "".join(o)


def g_arms(g, long=False):
    o = []
    gx, gy_ = g["x"], g["y"]
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        if long and side == 1:
            o.append(arm(gx + GR * 0.8, gy_ - 10, hp[0], hp[1], INK, 13, -60))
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


# ================================================================ camera
CAMKEYS = [
    (0.0, (560, 1100, 1.40)),
    (1.5, (600, 1100, 1.42)),
    (2.6, (640, 1095, 1.38)),
    (3.3, (600, 1095, 1.38)),
    (4.6, (480, 1107, 1.45)),
    (8.1, (480, 1107, 1.45)),
    (8.4, (420, 1125, 1.55)),
    (9.2, (420, 1125, 1.55)),
    (9.5, (480, 1107, 1.45)),
    (11.4, (480, 1107, 1.45)),
    (12.0, (480, 1115, 1.50)),
    (12.5, (600, 1107, 1.45)),
    (12.9, (690, 1144, 1.60)),
    (14.05, (690, 1144, 1.60)),
    (14.5, (800, 1050, 1.28)),
    (15.2, (815, 1061, 1.30)),
    (18.4, (815, 1061, 1.30)),
    (19.9, (812, 1072, 1.33)),
]
SHAKES = [(T_BONK, 12, 0.25), (T_GSIT, 8, 0.2), (T_L5, 10, T_YANK - T_L5), (T_YANK, 10, 0.25), (T_NLAP, 8, 0.2),
          (T_PRESS, 10, 0.25), (T_SPLASH, 16, 0.35)]


def camera(t):
    k0 = CAMKEYS[0]
    cx, cy, z = CAMKEYS[-1][1]
    for i in range(1, len(CAMKEYS)):
        k1 = CAMKEYS[i]
        if t <= k1[0]:
            p = eio(seg(t, k0[0], k1[0]))
            a, b = k0[1], k1[1]
            cx, cy, z = lerp(a[0], b[0], p), lerp(a[1], b[1], p), lerp(a[2], b[2], p)
            break
        k0 = k1
    amp = 0
    for t0, a_, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a_ * (1 - (t - t0) / d) if d < 1 else a_ * 0.6)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ================================================================ frame
def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    c = chair_state(t)
    lv = level(t)
    g = g_state(t, c)
    n = n_state(t, c, g)

    rustle = 0.0
    for t0, d in ((T_SNEAK1, 0.4), (T_NDUCK, 0.3), (T_NUP2, 0.3), (T_NBLINK, 0.3), (T_GSUS1, 0.3), (T_L5 - 0.1, 0.4), (T_GSEE, 0.3)):
        if t0 <= t < t0 + d:
            rustle = 1 - (t - t0) / d
    if T_L2 <= t < T_YANK and n["layer"] == "back":
        rustle = max(rustle, 0.15)
    burst = math.sin(math.pi * seg(t, T_YANK, T_YANK + 0.5)) if T_YANK <= t < T_YANK + 0.5 else 0.0

    jet = 1.0 if t < T_SPLASH else 0.0
    if t >= T_JET:
        jet = eout(seg(t, T_JET, T_JET + 0.3)) * (1.15 + 0.05 * math.sin(t * 20))
    L = [world_back(t)]
    # fountain (with Nibbo inside when he lands)
    L.append(fountain_back(t, jet if t < T_SPLASH else 0.0))
    if n["layer"] == "fount":
        L.append(draw_nibbo(ctx, n, t))
    L.append(fountain_front(t, 1 - seg(t, T_SPLASH, T_SPLASH + 1.5) if t >= T_SPLASH else 0.0))
    if n["layer"] == "fountup":
        h = N_FOUNT[1] - n["y"]
        x = FOUNT_X
        L.append(f'<path d="M{x-16} {FOUNT_Y-4} L{x-30} {n["y"]+NR*0.6:.0f} L{x+30} {n["y"]+NR*0.6:.0f} L{x+16} {FOUNT_Y-4}Z" fill="#cff2ff" stroke="#5ab0dc" stroke-width="4"/>')
        for side in (-1, 1):
            L.append(f'<path d="M{x+side*40} {n["y"]+NR*0.7:.0f} Q {x+side*170} {n["y"]-20:.0f} {x+side*190} {FOUNT_Y-6}" fill="none" stroke="#bfefff" stroke-width="12" stroke-linecap="round" opacity="0.9"/>')
        L.append(draw_nibbo(ctx, n, t))
    # plant: back leaves, Nibbo hiding, pot + front leaves
    L.append(plant_back(t, rustle))
    if n["layer"] == "back":
        L.append(draw_nibbo(ctx, n, t))
        if n["hands"] and t >= T_SNEAK1:
            L.append(n_arms(n))
            if n.get("remote") and t < T_YANK:
                L.append(remote(n["remote"][0], n["remote"][1], -10, 0.9, n.get("press", 0)))
    L.append(plant_pot())
    L.append(plant_front(t, rustle, burst))
    if n["layer"] == "mid":
        L.append(draw_nibbo(ctx, n, t) + n_arms(n))
    # remote cord + remote
    rem = None
    if t < T_GRABR:
        rem = (ANCHOR[0] + c["dx"] - 4, ANCHOR[1] + c["dy"] + 44)
    elif T_GRABR <= t < T_GIVE:
        rem = n.get("remote") or n.get("hb")
    elif t >= T_GIVE:
        rem = (g["hr"][0] - 4, g["hr"][1] - 26) if t < T_SET1 + 0.35 else (ANCHOR[0] + c["dx"] - 4, ANCHOR[1] + 40)
    anc = (ANCHOR[0] + c["dx"], ANCHOR[1] + c["dy"])
    # chair
    L.append(chair_back(c, t))
    if rem is not None and n["layer"] in ("back",):
        tight = 0.0
        L.append(cord(anc, rem, t, 50, tight))
    for st, R in ((n, NR),):
        if st["layer"] == "w" and abs(st["y"] - NGY) < 60:
            L.append(shadow(st["x"], F + 4, R * 1.0, 1.0))
    if n["layer"] == "back" and n["hands"] and t < T_SNEAK1:
        L.append(n_arms(n))
        if n.get("remote") and t < T_YANK:
            L.append(remote(n["remote"][0], n["remote"][1], -10, 0.9, n.get("press", 0)))
    # Nibbo in the world layer (on the floor / footrest) goes in front of the chair base, behind grumpo's arm
    gl = glasses_pos(t)
    L.append(draw_grumpo(ctx, g, t))
    L.append(chair_front(c, t, lv, (t - T_TIMEUP) if T_TIMEUP <= t < T_CLINK2 else 0.0))
    if gl:
        L.append(glasses_sprite(gl[0], gl[1], gl[2], GS * 0.95))
    if n["layer"] == "w":
        if n.get("hb"):
            L.append(remote(n["hb"][0], n["hb"][1], 20, 0.85))
        L.append(draw_nibbo(ctx, n, t) + n_arms(n))
    if rem is not None and n["layer"] not in ("back",):
        tight = 0.85 if T_GGRAB <= t < T_YANK + 0.3 else 0.0
        L.append(cord(anc, rem, t, 70 if t >= T_GIVE else 40, tight))
        rr = 0 if t < T_NLAP else 0
        if not n.get("hb") or t >= T_GIVE:
            L.append(remote(rem[0], rem[1], rr, 0.9, 1.0 if 0 <= t - T_PRESS < 0.15 or 0 <= t - T_SET1 < 0.15 else 0))
    L.append(g_arms(g, bool(g.get("arm_long"))))
    if n["layer"] == "air":
        L.append(draw_nibbo(ctx, n, t) + n_arms(n))
    # coins
    cp = coin_pos(t, g)
    if cp:
        L.append(coin(cp[0], cp[1], 1.0, cp[2], cp[3]))
    cp2 = coin2_pos(t, g, n)
    if cp2:
        L.append(coin(cp2[0], cp2[1], 1.0, cp2[2], cp2[3]))

    # ---------------- FX
    FX = []
    FX.append(impact(580, 1040, seg(t, T_BONK, T_BONK + 0.3)))
    if T_BONK <= t < T_BONK + 0.8:
        FX.append(stars_ring(g["x"], g["y"] - 150, t, 70))
    FX.append(puff(GSX, 1350, seg(t, T_GSIT, T_GSIT + 0.4), 0.6))
    FX.append(puff(905, F - 10, seg(t, T_NLAND, T_NLAND + 0.4), 0.7))
    if T_NLAND <= t < T_NUP:
        FX.append(stars_ring(905, NGY - 120, t, 60))
    FX.append(glint(SLOT[0], SLOT[1] - 6, seg(t, T_CLINK, T_CLINK + 0.4), 0.8))
    if T_CLINK + 0.1 <= t < T_L2 or T_SET1 + 0.1 <= t < T_TIMEUP or t >= T_CLINK2 + 0.1:
        # contentment bubbles: little hearts floating up from Grumpo
        tt = t - (T_CLINK if t < T_L2 else (T_SET1 if t < T_TIMEUP else T_CLINK2))
        FX.append(heart(g["x"] - 60, g["y"] - 170, (tt / 1.3) % 1, 0.55))
        if tt > 0.6:
            FX.append(heart(g["x"] + 70, g["y"] - 160, ((tt - 0.6) / 1.3) % 1, 0.45))
    FX.append(glint(ANCHOR[0] - 4, ANCHOR[1], seg(t, T_NSEE - 0.1, T_NSEE + 0.4), 0.9))
    FX.append(symbol(n["x"], n["y"] - 175, "!", seg(t, T_NSEE, T_NSEE + 0.6)) if T_NSEE <= t < T_NSEE + 0.6 else "")
    if T_L2 <= t < T_L3:
        for k in range(3):
            FX.append(f'<path d="M{g["x"] + (k-1)*110 - 20} {g["y"] - 150 - 10*k} q10 -8 20 0 t20 0" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round" opacity="0.6"/>')
    FX.append(symbol(g["x"] - 30, g["y"] - 200, "?", seg(t, T_GPEEK, T_GPEEK + 0.7), "#ffffff") if T_GPEEK <= t < T_GPEEK + 0.7 else "")
    if T_L3 <= t < T_L3E:
        k = (t - T_L3) % 0.335
        if k < 0.08:
            FX.append(impact(GSX + c["dx"], 1290, k / 0.08, "#ffffff"))
    if T_GSUS0 + 0.1 <= t < T_NBLINK:
        FX.append(f'<g opacity="{seg(t, T_GSUS0 + 0.1, T_GSUS0 + 0.3):.2f}"><path d="M{g["x"]-150} {g["y"]-10} L{PLANT_X+90} 1282" stroke="#ffffff" stroke-width="6" stroke-dasharray="14 14" opacity="0.7"/></g>')
    if T_L4 <= t < T_L5:
        for k in range(2):
            p = ((t - T_L4) * 1.7 + k * 0.5) % 1
            FX.append(f'<circle cx="{g["x"] + (60 if k else -70):.0f}" cy="{g["y"] - 60 - 120*p:.0f}" r="{10 + 14*p:.0f}" fill="#ffffff" stroke="#c9b3cf" stroke-width="3" opacity="{0.8*(1-p):.2f}"/>')
    if T_L5 <= t < T_YANK:
        FX.append(f'<circle cx="{SLOT[0] + c["dx"]:.0f}" cy="{SLOT[1]-60:.0f}" r="{90 + 20*math.sin(t*30):.0f}" fill="#ff3a3a" opacity="{0.18 + 0.12*math.sin(t*30):.2f}"/>')
        for k in range(4):
            a = t * 3 + k * 1.57
            FX.append(f'<path d="M{g["x"] + 170*math.cos(a):.0f} {g["y"] + 60*math.sin(a):.0f} l{20*math.cos(a):.0f} {10*math.sin(a):.0f}" stroke="{OL}" stroke-width="6" stroke-linecap="round" opacity="0.5"/>')
        if T_L5 + 0.3 <= t < T_GSEE:
            FX.append(f'<path d="M{n["x"]+60} {n["y"]-140} l14 -24 M{n["x"]+90} {n["y"]-120} l22 -18" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    FX.append(symbol(g["x"] - 20, g["y"] - 210, "!", seg(t, T_GSEE + 0.15, T_GSEE + 0.7)) if T_GSEE + 0.15 <= t < T_GSEE + 0.7 else "")
    if T_YANK <= t < T_YANK + 0.25:
        FX.append(impact(PLANT_X + 30, 1250, seg(t, T_YANK, T_YANK + 0.25), "#ffffff"))
    FX.append(leaf_burst(t))
    if T_YANK <= t < T_NLAP:
        FX.append(speed_lines(n["x"] - 120, n["y"], -20, 0.8))
    FX.append(impact(N_ARC0[0], N_ARC0[1] + 90, seg(t, T_NLAP, T_NLAP + 0.25), "#fff6a8"))
    if T_NLAP + 0.15 <= t < T_GIVE:
        FX.append(zap(g["x"] + 40, n["x"] - 40, g["y"] - 10, t, 1 - seg(t, T_PALM + 0.1, T_PALM + 0.3)))
    if T_PALM + 0.3 <= t < T_GIVE:
        FX.append(sweat(n["x"] + 90, n["y"] - 80, ((t - T_PALM) * 2.4) % 1))
    if T_PRESS <= t < T_PRESS + 0.2:
        fe = foot_end(c)
        FX.append(impact(fe[0], fe[1] - 30, seg(t, T_PRESS, T_PRESS + 0.2), "#ffffff"))
    if T_PRESS + 0.06 <= t < T_SPLASH:
        FX.append(speed_lines(n["x"] - 100, n["y"] + 60, -40 + 80 * seg(t, T_PRESS, T_SPLASH), 0.8))
    if t >= T_SPLASH:
        p = seg(t, T_SPLASH, T_SPLASH + 0.9)
        if p < 1:
            FX.append(f'<g opacity="{1-p:.2f}"><path d="M{FOUNT_X-150} {FOUNT_Y} Q {FOUNT_X-120} {FOUNT_Y-320*eout(p):.0f} {FOUNT_X-40} {FOUNT_Y-380*eout(p):.0f} Q {FOUNT_X} {FOUNT_Y-200*eout(p):.0f} {FOUNT_X+40} {FOUNT_Y-380*eout(p):.0f} Q {FOUNT_X+120} {FOUNT_Y-320*eout(p):.0f} {FOUNT_X+150} {FOUNT_Y}Z" fill="#bfefff" stroke="#3a8ac4" stroke-width="5" opacity="0.9"/></g>')
        FX.append(droplets(FOUNT_X, FOUNT_Y - 40, seg(t, T_SPLASH, T_SPLASH + 0.8), 22, 1.2, 11))
        rnd = random.Random(5)
        q = seg(t, T_SPLASH, T_SPLASH + 0.8)
        if 0 < q < 1:
            for k in range(6):
                a = math.radians(rnd.uniform(210, 330))
                v = rnd.uniform(400, 700)
                FX.append(coin(FOUNT_X + v * math.cos(a) * q, FOUNT_Y - 40 + v * math.sin(a) * q + 1300 * q * q, 0.7, 0, math.cos(q * 20 + k)))
    FX.append(glint(N_FOUNT[0] + 4, N_FOUNT[1] - NR - 10, seg(t, T_GLOOK - 0.05, T_GLOOK + 0.4), 0.8))
    FX.append(symbol(g["x"] + 10, g["y"] - 210, "?", seg(t, T_TIMEUP + 0.2, T_TIMEUP + 0.8), "#ffffff") if T_TIMEUP + 0.2 <= t < T_TIMEUP + 0.8 else "")
    FX.append(impact(N_FOUNT[0], N_FOUNT[1] - NR - 10, seg(t, T_PLUCK, T_PLUCK + 0.2), "#fff6a8") if T_PLUCK <= t < T_PLUCK + 0.2 else "")
    FX.append(glint(SLOT[0], SLOT[1] - 6, seg(t, T_CLINK2, T_CLINK2 + 0.4), 0.8))
    if t >= T_JET:
        FX.append(droplets(FOUNT_X, n["y"] + NR + 20, (((t - T_JET) * 1.6) % 1) * 0.45, 10, 0.8, 17, (220, 320), (200, 420)))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#f3dcc0"/>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Only 1 massage chair,", "WHO RELAXES?"))


def heart(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = s * min(1, p * 5) * (1 + 0.15 * math.sin(p * 20))
    return (f'<g transform="translate({x:.1f} {y - 60*p:.1f}) scale({sc:.2f})" opacity="{1 if p < 0.75 else (1-p)/0.25:.2f}">'
            f'<path d="M0 22 C -40 -6 -30 -40 0 -22 C 30 -40 40 -6 0 22Z" fill="#ff5a8a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            '<ellipse cx="-12" cy="-16" rx="7" ry="4" fill="#fff" opacity="0.7"/></g>')


# ================================================================ sound
def build_sfx():
    sfx(0.0, "whoosh", 0.7, 1.0)
    for k in range(5):
        sfx(0.02 + k * 0.13, "footstep", 0.5, 0.8)
        sfx(0.08 + k * 0.12, "footstep", 0.45, 1.5)
    sfx(T_JUMP, "hop", 0.8, 0.85); sfx(T_JUMP + 0.02, "hop", 0.7, 1.5); sfx(T_JUMP + 0.05, "whoosh", 0.6, 1.2)
    sfx(T_BONK, "bonk", 1.2, 0.9); sfx(T_BONK + 0.02, "boing", 0.7, 1.1); sfx(T_BONK + 0.05, "tweet", 0.5, 1.3)
    sfx(T_BONK + 0.1, "yelp", 0.6, 1.7)
    sfx(T_GSIT, "pillow", 1.0, 0.8); sfx(T_GSIT + 0.02, "sofa_spring", 0.7, 1.0)
    sfx(T_NLAND, "thud", 0.8, 1.3); sfx(T_NLAND + 0.03, "squish", 0.5, 1.4)
    sfx(T_GSIT + 0.35, "cool", 0.5, 0.9)
    sfx(T_COIN0 + 0.05, "tink", 0.5, 1.2)
    sfx(T_FLICK, "flick", 0.7, 1.0); sfx(T_FLICK + 0.05, "coin_roll", 0.35, 1.4)
    sfx(T_CLINK, "coin", 1.0, 1.0); sfx(T_CLINK + 0.08, "power_up", 0.6, 1.1); sfx(T_CLINK + 0.12, "beep", 0.5, 1.0)
    # massage motor beds
    for t0, t1, pitch, gain in ((T_CLINK + 0.1, T_L2, 0.8, 0.45), (T_L2, T_L3, 1.0, 0.6), (T_L3, T_L4, 1.1, 0.55),
                                (T_L4, T_L5, 0.9, 0.65), (T_L5, T_YANK, 1.35, 0.8), (T_SET1, T_TIMEUP, 0.8, 0.45),
                                (T_CLINK2, DUR, 0.8, 0.45)):
        tt = t0
        while tt < t1 - 0.05:
            sfx(tt, "massage", gain, pitch)
            tt += 0.9
    sfx(T_CLINK + 0.4, "ahh", 0.8, 0.9)
    sfx(T_NUP, "pop", 0.4, 1.5); sfx(T_NUP + 0.1, "grumble", 0.5, 1.6)
    sfx(T_NSEE - 0.1, "shine", 0.5, 1.2); sfx(T_NSEE, "alert", 0.5, 1.4)
    for k in range(9):
        sfx(T_SNEAK0 + k * 0.135, "tiptoe", 0.45, 1.3 + 0.05 * (k % 2))
    sfx(T_GRABR, "lock_click", 0.6, 1.3); sfx(T_GRABR + 0.05, "sneak", 0.4, 1.2)
    sfx(T_SNEAK1, "rustle", 0.6, 1.1)
    # level 2: jelly
    sfx(T_L2 - 0.02, "beep", 0.7, 1.1)
    sfx(T_L2 + 0.02, "vibrate", 0.7, 0.8); sfx(T_L2 + 0.95, "vibrate", 0.6, 0.8)
    sfx(T_L2 + 0.15, "wobble", 0.6, 1.0)
    sfx(T_L2 + 0.3, "ahh", 0.7, 0.85)
    sfx(T_NDUCK, "rustle", 0.6, 1.3)
    sfx(T_GPEEK, "blip", 0.5, 0.9); sfx(T_GPEEK + 0.25, "blip", 0.5, 1.1)
    sfx(T_GSHRUG, "grumble", 0.5, 1.0)
    sfx(T_NUP2, "rustle", 0.4, 1.4)
    # level 3: popcorn
    sfx(T_L3 - 0.12, "beep", 0.7, 1.2); sfx(T_L3, "beep", 0.7, 1.3)
    k = 0
    tt = T_L3
    while tt < T_L3E - 0.02:
        sfx(tt + 0.01, "boing", 0.7, 0.9 + 0.08 * k); sfx(tt + 0.02, "thud", 0.5, 1.4)
        sfx(tt + 0.05, "yelp", 0.4, 0.9 + 0.1 * k)
        tt += 0.335
        k += 1
    sfx(T_L3E, "pillow", 0.6, 1.0)
    sfx(T_GSUS0, "suspense", 0.4, 1.0); sfx(T_GSUS0 + 0.05, "squeak", 0.4, 0.8)
    sfx(T_NBLINK, "blip_down", 0.5, 1.4); sfx(T_NBLINK + 0.05, "rustle", 0.5, 1.2)
    sfx(T_GSUS1, "grumble", 0.6, 0.9)
    # level 4: knead
    sfx(T_L4 - 0.2, "beep", 0.6, 1.3); sfx(T_L4 - 0.1, "beep", 0.6, 1.4); sfx(T_L4, "beep", 0.6, 1.5)
    tt = T_L4 + 0.05
    while tt < T_L5 - 0.1:
        sfx(tt, "squish", 0.6, 0.8); sfx(tt + 0.29, "creak", 0.5, 1.0); sfx(tt + 0.1, "roller", 0.35, 0.8)
        tt += 0.59
    sfx(T_L4 + 0.25, "strain", 0.5, 0.9)
    # level 5: MAX
    sfx(T_L5 - 0.05, "beep", 0.9, 0.8); sfx(T_L5, "alarm_ring", 0.35, 1.3); sfx(T_L5 + 0.02, "siren", 0.35, 1.2)
    tt = T_L5
    while tt < T_YANK - 0.05:
        sfx(tt, "clack", 0.7, 0.9); sfx(tt + 0.02, "thud", 0.5, 1.2)
        tt += 1 / 7.0
    sfx(T_L5 + 0.1, "yelp", 0.6, 0.8); sfx(T_L5 + 0.4, "laugh", 0.7, 1.6); sfx(T_L5 + 0.75, "laugh", 0.5, 1.75)
    sfx(T_GLASS, "whoosh", 0.5, 1.5); sfx(T_GLASS + 0.7, "tink", 0.6, 1.0); sfx(T_GLASS + 0.72, "clatter", 0.4, 1.4)
    sfx(T_GSEE + 0.15, "alert", 0.5, 0.9); sfx(T_GSEE + 0.25, "growl", 0.6, 0.9)
    sfx(T_GGRAB, "slap", 0.6, 1.0); sfx(T_GGRAB + 0.1, "stretch", 0.5, 1.0)
    sfx(T_YANK, "twang", 1.0, 0.9); sfx(T_YANK + 0.02, "crash_bush", 0.8, 1.1); sfx(T_YANK + 0.04, "power_off", 0.6, 1.0)
    sfx(T_YANK + 0.06, "yelp", 0.6, 1.7); sfx(T_YANK + 0.1, "whoosh", 0.7, 1.2)
    sfx(T_NLAP, "thud", 0.9, 1.1); sfx(T_NLAP + 0.02, "pillow", 0.6, 1.3)
    sfx(T_NLAP + 0.2, "zap", 0.4, 1.2); sfx(T_NLAP + 0.25, "growl", 0.6, 0.85)
    sfx(T_NLAP + 0.45, "innocent_whistle", 0.5, 1.2)
    sfx(T_PALM, "tap", 0.5, 0.9); sfx(T_PALM + 0.05, "grumble", 0.5, 0.8)
    sfx(T_PALM + 0.3, "gulp", 0.6, 1.4)
    sfx(T_GIVE, "click", 0.5, 1.2)
    sfx(T_GIVE + 0.2, "cool", 0.5, 0.85)
    sfx(T_PRESS - 0.03, "beep", 0.8, 0.9)
    sfx(T_PRESS, "launch", 1.1, 1.0); sfx(T_PRESS + 0.01, "sproing", 0.9, 1.0); sfx(T_PRESS + 0.03, "yelp", 0.7, 1.6)
    sfx(T_PRESS + 0.06, "fall_whistle", 0.5, 1.4)
    sfx(T_PRESS + 0.2, "laugh", 0.8, 0.85); sfx(T_PRESS + 0.6, "laugh", 0.6, 0.8)
    sfx(T_SPLASH, "splash", 1.2, 0.9); sfx(T_SPLASH + 0.03, "splash_small", 0.8, 1.2)
    for k in range(5):
        sfx(T_SPLASH + 0.25 + k * 0.08, "coin", 0.3, 1.1 + 0.1 * k)
    sfx(T_SPLASH + 0.7, "drip", 0.5, 1.0)
    sfx(T_SET1 - 0.03, "beep", 0.6, 1.0); sfx(T_SET1 + 0.05, "power_up", 0.4, 1.2)
    sfx(T_SET1 + 0.2, "ahh", 0.8, 0.9)
    sfx(T_TIMEUP, "power_off", 0.8, 0.9); sfx(T_TIMEUP + 0.05, "error_beep", 0.5, 1.0)
    sfx(T_TIMEUP + 0.45, "error_beep", 0.4, 1.0)
    sfx(T_TIMEUP + 0.25, "blip", 0.5, 0.9)
    sfx(T_GLOOK - 0.05, "shine", 0.5, 1.4)
    sfx(T_REACH0, "stretch", 0.8, 1.0)
    sfx(T_PLUCK, "pop", 0.8, 1.2); sfx(T_PLUCK + 0.02, "tink", 0.5, 1.3)
    sfx(T_REACH1 - 0.3, "slide_up", 0.4, 1.4)
    sfx(T_FLICK2, "flick", 0.6, 1.1)
    sfx(T_CLINK2, "coin", 1.0, 1.05); sfx(T_CLINK2 + 0.08, "power_up", 0.5, 1.1)
    sfx(T_CLINK2 + 0.3, "ahh", 0.8, 0.88)
    sfx(T_JET, "squirt", 0.6, 0.9); sfx(T_JET + 0.05, "stream", 0.5, 1.0); sfx(T_JET + 0.3, "bubbles", 0.5, 1.0)
    sfx(T_JET + 0.8, "stream", 0.4, 1.0)
    sfx(T_JET + 0.6, "blip_down", 0.4, 0.9)
