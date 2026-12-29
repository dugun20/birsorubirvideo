"""Grumpo & Nibbo — Episode 90: The last tube at the water slide (slide tower + pool, 60 fps).

1 thing, 2 people: one inflatable tube left on the rack at the top of a tube-slide tower.
Structure E (one gag that keeps growing): the rubber tube stretches more every move -
  1. tug of war -> Nibbo lets go -> tube snaps into Grumpo's face, bounces and drops around Nibbo.
  2. Nibbo pushes off into the pipe, Grumpo holds the tube -> slingshot: Nibbo is yanked back out
     and lands hooked on the empty rack peg.
  3. Grumpo wears the tube, but he is too wide: stuck in the pipe mouth like a cork. Nibbo charges -
     POP: Grumpo shoots down the pipe WITHOUT the tube, the tube pops back out onto the deck.
End (third party wins): the frog that sat on the pipe all along hops in first and slides away.
Pool: Grumpo skims and plunges, the frog in the tube sails out and floats, Nibbo shoots out into
Grumpo's head. The frog eats a fly and winks.
Hook: "Grumpo vs Nibbo:" / "THE LAST TUBE"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, hills, cloud, sun, ground_strip, tree, bush_big, tufts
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


def hop(t, t0, t1, h):
    p = seg(t, t0, t1)
    return 4 * h * p * (1 - p)


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def rv(dx, dy, ang):
    a = math.radians(ang)
    return dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


def arms_only(cx, cy, r, hands, col, w=12, sag=14):
    o = []
    for hp in hands:
        if hp is None:
            continue
        dx, dy = hp[0] - cx, hp[1] - cy
        d = math.hypot(dx, dy) + 1e-6
        sx, sy = cx + dx / d * r * 0.8, cy + dy / d * r * 0.8
        o.append(arm(sx, sy, hp[0], hp[1], col, w, sag if hp[1] > cy - 40 else -sag))
    return "".join(o)


def hands_only(hands, fill, hr=15):
    return "".join(hand(h[0], h[1], fill, hr) for h in hands if h is not None)


def path_pts(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return lerp(a[0], b[0], p), lerp(a[1], b[1], p)
    return keys[-1][1]


def arc_pt(a, b, p, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - 4 * h * p * (1 - p)

def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), chew=0.0):
    ink = INK
    base = "#9466e0"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    squeeze = f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_angry = f'<path d="M-74 -36 L -18 -10 M74 -36 L 18 -10" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
    brows_susp = f'<path d="M-76 -20 Q -44 -10 -14 -12 M12 -38 Q 42 -54 74 -36" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'

    def eyes(rx=21, ry=25, pr=8, dy=0):
        return (f'<ellipse cx="-38" cy="16" rx="{rx}" ry="{ry}" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="{rx}" ry="{ry}" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                f'<circle cx="{-36+lx*8:.1f}" cy="{18+dy+ly*9:.1f}" r="{pr}" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{18+dy+ly*9:.1f}" r="{pr}" fill="{ink}"/>')

    lids = f'<path d="M-62 16 h48 v-26 h-48z M14 16 h48 v-26 h-48z" fill="{base}"/><path d="M-60 14 h44 M16 14 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
    if kind == "watch":
        c = chew
        o.append(eyes() + brows_flat + f'<path d="M-28 {70+c*4:.1f} q28 {-12+c*14:.1f} 56 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
        if c > 0.05:
            o.append(f'<ellipse cx="-62" cy="62" rx="{14+6*c:.1f}" ry="{10+4*c:.1f}" fill="#a67ef0" opacity="0.8"/>')
    elif kind == "glare":
        o.append(eyes(pr=9) + lids + brows_angry + f'<path d="M-34 78 q34 -26 68 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "susp":
        o.append(eyes(pr=9) + f'<path d="M-62 16 h48 v-22 h-48z" fill="{base}"/><path d="M-60 12 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 + brows_susp + f'<path d="M-26 74 h52" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "smug":
        o.append(eyes(pr=9) + lids + brows_flat + f'<path d="M-30 66 q34 22 64 -10" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "taunt":
        o.append(eyes(pr=9) + lids + brows_angry + f'<path d="M-40 58 q40 34 80 0z" fill="#fff" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M-30 64 v14 M-10 66 v20 M10 66 v20 M30 64 v14" stroke="{ink}" stroke-width="3"/>')
    elif kind == "scared":
        w = 3 * math.sin(t * 40)
        o.append(eyes(24, 29, 6) + brows_up + f'<path d="M-34 {74+w:.1f} q8 -8 17 0 t17 0 t17 0 t17 0" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>')
    elif kind == "yelp":
        o.append(eyes(25, 30, 6) + f'<path d="M-72 -46 Q -44 -66 -16 -50 M72 -46 Q 44 -66 16 -50" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="80" rx="30" ry="36" fill="#4a0a14" stroke="{ink}" stroke-width="8"/><ellipse cx="0" cy="96" rx="16" ry="10" fill="#ff7a9a"/>')
    elif kind == "dazed":
        o.append(eyes(22, 27, 7) + brows_up + f'<ellipse cx="0" cy="76" rx="12" ry="14" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "blind":
        o.append(cover + f'<path d="M-34 80 q34 -26 68 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "brace":
        o.append(cover + squeeze + brows_angry + f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "oneeye":
        o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M-58 4 l30 12 l-30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<circle cx="{36+lx*8:.1f}" cy="{20+ly*8:.1f}" r="9" fill="{ink}"/>'
                 f'<path d="M14 16 h48 v-18 h-48z" fill="{base}"/><path d="M16 4 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-74 -36 L -18 -10 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 66 q34 22 64 -10" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "open":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>' + brows_flat +
                 f'<ellipse cx="0" cy="78" rx="26" ry="{18+10*chew:.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>')
    elif kind == "shiver":
        j = 4 * math.sin(t * 90)
        o.append(eyes(24, 29, 5) + brows_up + f'<rect x="-40" y="{58+j:.1f}" width="80" height="30" rx="10" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 {73+j:.1f} h72 M-12 {60+j:.1f} v26 M12 {60+j:.1f} v26" stroke="{ink}" stroke-width="4"/>')
    elif kind == "flat":
        o.append(eyes(pr=8, dy=2) + lids + brows_flat + f'<path d="M-24 74 h48" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0), cheek=0.0):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    big = (f'<ellipse cx="{-14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/>'
           f'<circle cx="{-12+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/>')
    half = (f'<ellipse cx="{-14+lx*3:.1f}" cy="-2" rx="6" ry="6" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="-2" rx="6" ry="6" fill="{d}"/>'
            f'<path d="M-22 -5 h16 M6 -5 h16" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    calm = f'<path d="M-21 -5 q7 7 14 0 M7 -5 q7 7 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    squeeze = f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    up_b = f'<path d="M-24 -20 q7 -5 14 -2 M24 -20 q-7 -5 -14 -2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'

    def puff(k):
        rr = 9 + 10 * k
        return (f'<circle cx="-27" cy="12" r="{rr:.1f}" fill="#ffd23c" stroke="#3d2a12" stroke-width="2.5"/><circle cx="27" cy="12" r="{rr:.1f}" fill="#ffd23c" stroke="#3d2a12" stroke-width="2.5"/>'
                f'<ellipse cx="-27" cy="14" rx="{rr*0.6:.1f}" ry="{rr*0.35:.1f}" fill="#ff7fa0" opacity="0.6"/><ellipse cx="27" cy="14" rx="{rr*0.6:.1f}" ry="{rr*0.35:.1f}" fill="#ff7fa0" opacity="0.6"/>')
    if kind == "happy":
        o.append(eyes + cheeks + f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "watch":
        o.append(eyes + cheeks + f'<path d="M-6 13 q6 4 12 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(half + det_b + cheeks + f'<path d="M-10 10 q12 10 22 -2" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "pain":
        o.append(squeeze + cheeks + up_b + f'<path d="M-10 15 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "blow":
        o.append(calm + cheeks + up_b + f'<ellipse cx="8" cy="14" rx="5" ry="5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "innocent":
        o.append(calm + cheeks + up_b + f'<ellipse cx="6" cy="14" rx="5" ry="5.5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "careful":
        o.append(squeeze + up_b + puff(cheek) + f'<path d="M-4 16 h8" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "frozen":
        o.append(big + up_b + puff(cheek) + f'<path d="M-4 18 h8" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sulk":
        o.append(eyes + det_b + cheeks + f'<path d="M-8 18 q8 -6 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wow":
        o.append(big + cheeks + f'<ellipse cx="0" cy="20" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "gape":
        o.append(big + up_b + cheeks + f'<ellipse cx="0" cy="18" rx="15" ry="17" fill="#7a2a1a" stroke="{d}" stroke-width="4"/><ellipse cx="0" cy="26" rx="8" ry="5" fill="#ff7a9a"/>')
    elif kind == "chomp":
        o.append(closed + puff(cheek) + f'<path d="M-6 18 q6 4 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(closed + cheeks + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="{-12+lx*3:.1f}" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>' + cheeks +
                 f'<path d="M-10 10 q12 12 22 -2" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "slurp":
        o.append(calm + cheeks + f'<ellipse cx="2" cy="14" rx="4" ry="4" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def sweat(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    yy = y + 40 * p
    return (f'<g transform="translate({x:.1f} {yy:.1f}) scale({s:.2f})" opacity="{1 - max(0, p-0.7)/0.3:.2f}">'
            '<path d="M0 -22 Q 14 0 0 10 Q -14 0 0 -22Z" fill="#bfefff" stroke="#3a6a8a" stroke-width="4"/>'
            '<ellipse cx="-3" cy="0" rx="3" ry="5" fill="#fff"/></g>')


def bolt(x0, y0, x1, y1, p, t):
    if p <= 0 or p >= 1:
        return ""
    pts = []
    n = 7
    for k in range(n + 1):
        q = k / n
        x = lerp(x0, x1, q)
        y = lerp(y0, y1, q) + (0 if k in (0, n) else (18 if k % 2 else -18) * (1 + 0.3 * math.sin(t * 50 + k)))
        pts.append(f"{x:.1f},{y:.1f}")
    op = 1 if p < 0.8 else (1 - p) / 0.2
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="{OL}" stroke-width="16" stroke-linejoin="round" opacity="{op:.2f}"/>'
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="#fff27a" stroke-width="8" stroke-linejoin="round" opacity="{op:.2f}"/>')


def burst_lines(x, y, p, r0=60, r1=150, n=10, col="#ffffff", w=8):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.radians(k * 360 / n + 9)
        ra = r0 + (r1 - r0) * eout(p) * 0.4
        rb = r0 + (r1 - r0) * eout(p)
        o.append(f'<line x1="{x+ra*math.cos(a):.1f}" y1="{y+ra*math.sin(a):.1f}" x2="{x+rb*math.cos(a):.1f}" y2="{y+rb*math.sin(a):.1f}" '
                 f'stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round" opacity="{1-p:.2f}"/>'
                 f'<line x1="{x+ra*math.cos(a):.1f}" y1="{y+ra*math.sin(a):.1f}" x2="{x+rb*math.cos(a):.1f}" y2="{y+rb*math.sin(a):.1f}" '
                 f'stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


def puff_lines(x, y, p, ang=200):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(3):
        a = math.radians(ang + (k - 1) * 22)
        d0 = 10 + 50 * p
        o.append(f'<path d="M{x+d0*math.cos(a):.1f} {y+d0*math.sin(a):.1f} l{24*math.cos(a):.1f} {24*math.sin(a):.1f}" stroke="#dff6ff" stroke-width="6" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


def stars_ring(x, y, t, r=70):
    return "".join(star_twinkle(x + r * math.cos(t * 6 + k * 2.1), y + 16 * math.sin(t * 6 + k * 2.1), 0.5) for k in range(3))


def burp_cloud(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k, (dx, dy, r) in enumerate([(0, 0, 20), (22, -14, 16), (40, -34, 12)]):
        q = cl(p * 1.4 - k * 0.15)
        if q <= 0:
            continue
        o.append(f'<circle cx="{x+dx*(0.5+q):.1f}" cy="{y+dy*(0.5+q)-30*p:.1f}" r="{r*(0.6+0.6*q):.1f}" fill="#e8f0c8" stroke="#8a9a5a" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- extra faces
def g_face2(x, y, s, rot, sx, sy, kind, t, look=(0, 0), chew=0.0):
    ink = INK
    base = "#9466e0"
    if kind not in ("laugh", "brush", "grin", "squash"):
        return g_face(x, y, s, rot, sx, sy, kind, t, look, chew)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    happy_eyes = f'<path d="M-58 22 q20 -22 40 0 M18 22 q20 -22 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    if kind == "laugh":
        j = 4 * math.sin(t * 34)
        o.append(cover + f'<path d="M-58 16 l26 8 l-26 8 M58 16 l-26 8 l26 8" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' + brows_up +
                 f'<path d="M-46 {56+j:.1f} q46 {52:.1f} 92 0z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<ellipse cx="0" cy="{86+j:.1f}" rx="20" ry="9" fill="#ff7a9a"/>')
    elif kind == "squash":
        o.append(cover + f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' + brows_up +
                 f'<ellipse cx="0" cy="74" rx="26" ry="14" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif kind == "brush":
        o.append(cover + happy_eyes + brows_flat +
                 f'<ellipse cx="0" cy="72" rx="34" ry="22" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>'
                 f'<rect x="-28" y="54" width="56" height="12" rx="4" fill="#fff"/>')
    elif kind == "grin":
        o.append(cover + happy_eyes + brows_flat +
                 f'<path d="M-62 48 Q 0 120 62 48 Z" fill="#ffffff" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-52 58 Q 0 74 52 58" fill="none" stroke="{ink}" stroke-width="4"/>'
                 f'<path d="M-30 52 v16 M-10 56 v18 M10 56 v18 M30 52 v16" stroke="{ink}" stroke-width="3.5"/>')
    o.append('</g>')
    return "".join(o)


def n_face2(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0), cheek=0.0):
    if kind not in ("tongue", "angry", "dizzy", "giggle"):
        return n_face(x, y, r, rot, sx, sy, kind, t, look, cheek)
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    if kind == "tongue":
        o.append(eyes + cheeks + f'<path d="M-24 -20 l14 5 M24 -20 l-14 5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-8 13 q8 3 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M4 14 q2 10 8 9 q5 -1 2 -10" fill="#ff7a9a" stroke="{d}" stroke-width="3"/>')
    elif kind == "angry":
        o.append(eyes + cheeks + f'<path d="M-25 -22 l16 8 M25 -22 l-16 8" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-10 18 q10 -8 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>' + cheeks +
                 f'<path d="M-10 16 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "giggle":
        o.append(f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>' + cheeks +
                 f'<path d="M-9 9 q9 12 18 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- extra faces (ep83)
def g_face3(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """extra Grumpo faces: careful, cross (cross-eyed at egg), upcross, fluster, soft."""
    ink = INK
    base = "#9466e0"
    if kind not in ("careful", "cross", "upcross", "fluster", "soft", "pain"):
        return g_face2(x, y, s, rot, sx, sy, kind, t, look)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    blush = ('<ellipse cx="-62" cy="56" rx="22" ry="11" fill="#ff6f9a" opacity="0.75"/><ellipse cx="62" cy="56" rx="22" ry="11" fill="#ff6f9a" opacity="0.75"/>'
             '<path d="M-74 52 l8 -8 M-62 54 l8 -8 M54 54 l8 -8 M66 52 l8 -8" stroke="#d8406a" stroke-width="3" stroke-linecap="round"/>')

    def eyes(rx=22, ry=26, pr=8, pl=(0, 0), pr2=(0, 0)):
        return (f'<ellipse cx="-38" cy="16" rx="{rx}" ry="{ry}" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="{rx}" ry="{ry}" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                f'<circle cx="{-36+pl[0]*9:.1f}" cy="{18+pl[1]*10:.1f}" r="{pr}" fill="{ink}"/><circle cx="{36+pr2[0]*9:.1f}" cy="{18+pr2[1]*10:.1f}" r="{pr}" fill="{ink}"/>')
    if kind == "careful":
        w = 2.5 * math.sin(t * 50)
        o.append(cover + eyes(24, 29, 6, look, look) + brows_up +
                 f'<path d="M-24 {76+w:.1f} q6 -6 12 0 t12 0 t12 0 t12 0" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>')
    elif kind == "cross":
        # both pupils toward the nose (egg between foreheads on the left side)
        o.append(cover + eyes(24, 29, 9, (1.0, -0.6), (-1.0, -0.6)) + brows_up +
                 f'<ellipse cx="0" cy="78" rx="12" ry="9" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "upcross":
        o.append(cover + eyes(22, 26, 8, (0.8, -1.0), (-0.8, -1.0)) +
                 f'<path d="M-62 16 h48 v-12 h-48z M14 16 h48 v-12 h-48z" fill="{base}"/><path d="M-60 4 h44 M16 4 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-72 -36 Q -44 -44 -16 -36 M72 -36 Q 44 -44 16 -36" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>' +
                 f'<path d="M-26 76 q26 -8 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "fluster":
        w = 3 * math.sin(t * 40)
        o.append(cover + eyes(25, 30, 7, look, look) + brows_up + blush +
                 f'<path d="M-30 {74+w:.1f} q7.5 -8 15 0 t15 0 t15 0 t15 0" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>')
    elif kind == "soft":
        o.append(cover + eyes(21, 24, 8, look, look) +
                 f'<path d="M-62 16 h48 v-14 h-48z M14 16 h48 v-14 h-48z" fill="{base}"/><path d="M-60 4 h44 M16 4 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-72 -34 Q -44 -26 -16 -14 M72 -46 Q 44 -58 16 -44" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 + blush + f'<path d="M-22 70 q24 14 44 -4" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "pain":
        o.append(cover + f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' + brows_up +
                 f'<ellipse cx="0" cy="80" rx="28" ry="32" fill="#4a0a14" stroke="{ink}" stroke-width="8"/><ellipse cx="0" cy="96" rx="15" ry="9" fill="#ff7a9a"/>')
    o.append('</g>')
    return "".join(o)


def n_face3(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0), cheek=0.0):
    if kind not in ("crossn", "hearts"):
        return n_face2(x, y, r, rot, sx, sy, kind, t, look, cheek)
    f = r / 48 * 1.05
    d = "#2a1a10"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    if kind == "crossn":
        o.append(f'<ellipse cx="-11" cy="-5" rx="7" ry="10" fill="{d}"/><ellipse cx="11" cy="-5" rx="7" ry="10" fill="{d}"/>'
                 '<circle cx="-9" cy="-9" r="2.4" fill="#fff"/><circle cx="13" cy="-9" r="2.4" fill="#fff"/>'
                 f'<path d="M-24 -21 q7 -5 14 -2 M24 -21 q-7 -5 -14 -2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks +
                 f'<ellipse cx="0" cy="18" rx="6" ry="5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- extra faces (ep84)
def g_face4(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """extra Grumpo faces: dizzy (spiral eyes), squish (pressed on glass), wet."""
    ink = INK
    base = "#9466e0"
    if kind not in ("dizzy", "squish", "wet", "push"):
        return g_face3(x, y, s, rot, sx, sy, kind, t, look)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_angry = f'<path d="M-74 -36 L -18 -10 M74 -36 L 18 -10" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
    if kind == "dizzy":
        sp = []
        for ex in (-38, 38):
            pts = []
            for k in range(28):
                a = k * 0.55 + t * 14 * (1 if ex < 0 else -1)
                rr = 2 + k * 0.75
                pts.append(f"{ex + rr*math.cos(a):.1f},{16 + rr*math.sin(a):.1f}")
            sp.append(f'<ellipse cx="{ex}" cy="16" rx="23" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                      f'<polyline points="{" ".join(pts)}" fill="none" stroke="{ink}" stroke-width="4.5" stroke-linecap="round"/>')
        w = 6 * math.sin(t * 9)
        o.append(cover + "".join(sp) + brows_up +
                 f'<path d="M-30 {76+w:.1f} q15 -14 30 0 t30 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "squish":
        # face mashed flat against glass: wide eyes, flattened mouth, pale pressed patch
        o.append(f'<ellipse cx="0" cy="30" rx="96" ry="84" fill="#b79af0" opacity="0.55"/>' + cover +
                 f'<ellipse cx="-40" cy="14" rx="26" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="40" cy="14" rx="26" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-38" cy="16" r="8" fill="{ink}"/><circle cx="38" cy="16" r="8" fill="{ink}"/>' + brows_angry +
                 f'<ellipse cx="0" cy="78" rx="44" ry="12" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>'
                 f'<ellipse cx="0" cy="40" rx="16" ry="11" fill="#7c55c8" opacity="0.7"/>')
    elif kind == "wet":
        o.append(cover + f'<ellipse cx="-38" cy="18" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="18" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-36" cy="24" r="8" fill="{ink}"/><circle cx="36" cy="24" r="8" fill="{ink}"/>'
                 f'<path d="M-62 18 h48 v-22 h-48z M14 18 h48 v-22 h-48z" fill="{base}"/><path d="M-60 16 h44 M16 16 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 + brows_angry + f'<path d="M-34 80 q34 -24 68 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "push":
        o.append(cover + f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' + brows_angry +
                 f'<rect x="-42" y="56" width="84" height="36" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-38 74 h76 M-14 58 v32 M14 58 v32" stroke="{ink}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def n_face4(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0), cheek=0.0):
    if kind not in ("squeezed", "wet", "spinny"):
        return n_face3(x, y, r, rot, sx, sy, kind, t, look, cheek)
    f = r / 48 * 1.05
    d = "#2a1a10"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    if kind == "squeezed":
        o.append(f'<ellipse cx="-9" cy="-6" rx="5" ry="10" fill="{d}"/><ellipse cx="9" cy="-6" rx="5" ry="10" fill="{d}"/>'
                 '<circle cx="-8" cy="-10" r="2" fill="#fff"/><circle cx="10" cy="-10" r="2" fill="#fff"/>'
                 f'<path d="M-18 -22 q6 -6 12 -2 M18 -22 q-6 -6 -12 -2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="16" rx="5" ry="10" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 '<ellipse cx="-20" cy="10" rx="5" ry="6" fill="#ff7fa0" opacity="0.7"/><ellipse cx="20" cy="10" rx="5" ry="6" fill="#ff7fa0" opacity="0.7"/>')
    elif kind == "wet":
        o.append(f'<ellipse cx="-14" cy="-2" rx="6" ry="7" fill="{d}"/><ellipse cx="14" cy="-2" rx="6" ry="7" fill="{d}"/>'
                 f'<path d="M-22 -6 h16 M6 -6 h16" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-24 -22 l14 6 M24 -22 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks +
                 f'<path d="M-9 18 q9 -7 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "spinny":
        sp = []
        for ex in (-14, 14):
            pts = []
            for k in range(18):
                a = k * 0.7 + t * 14
                rr = 1 + k * 0.5
                pts.append(f"{ex + rr*math.cos(a):.1f},{-4 + rr*math.sin(a):.1f}")
            sp.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round"/>')
        o.append("".join(sp) + cheeks + f'<path d="M-10 16 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)



def eback(p, s=1.7):
    p -= 1
    return p * p * ((s + 1) * p + s) + 1


# ---------------------------------------------------------------- extra faces (ep85)
def g_face5(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """extra Grumpo faces: bliss (sniffing flowers), lick (tongue licking frosting), track (eyes follow)."""
    ink = INK
    base = "#9466e0"
    if kind not in ("bliss", "lick", "track"):
        return g_face4(x, y, s, rot, sx, sy, kind, t, look)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_angry = f'<path d="M-74 -36 L -18 -10 M74 -36 L 18 -10" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
    if kind == "bliss":
        o.append(cover + f'<path d="M-58 20 q20 14 40 0 M18 20 q20 14 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>' + brows_up +
                 '<ellipse cx="-62" cy="56" rx="20" ry="10" fill="#ff6f9a" opacity="0.6"/><ellipse cx="62" cy="56" rx="20" ry="10" fill="#ff6f9a" opacity="0.6"/>'
                 f'<path d="M-22 70 q22 16 44 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "lick":
        w = 10 * math.sin(t * 9)
        o.append(cover + f'<ellipse cx="-38" cy="16" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-30" cy="22" r="8" fill="{ink}"/><circle cx="44" cy="22" r="8" fill="{ink}"/>'
                 f'<path d="M-62 16 h48 v-20 h-48z M14 16 h48 v-20 h-48z" fill="{base}"/><path d="M-60 14 h44 M16 14 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 + brows_flat + f'<path d="M-30 70 q30 14 60 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M14 74 q{26+w:.1f} 4 {34+w:.1f} -18 q4 -14 -10 -10 q-8 14 -24 20z" fill="#ff7a9a" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/>')
    elif kind == "track":
        o.append(cover + f'<ellipse cx="-38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-38+lx*11:.1f}" cy="{16+ly*12:.1f}" r="9" fill="{ink}"/><circle cx="{38+lx*11:.1f}" cy="{16+ly*12:.1f}" r="9" fill="{ink}"/>'
                 f'<path d="M-62 16 h48 v-24 h-48z M14 16 h48 v-24 h-48z" fill="{base}"/><path d="M-60 -6 h44 M16 -6 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 + brows_angry + f'<path d="M-26 76 h52" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face5(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0), cheek=0.0):
    if kind not in ("love", "reach"):
        return n_face4(x, y, r, rot, sx, sy, kind, t, look, cheek)
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    cheeks = ('<ellipse cx="-28" cy="10" rx="9" ry="5" fill="#ff7fa0" opacity="0.75"/>'
              '<ellipse cx="28" cy="10" rx="9" ry="5" fill="#ff7fa0" opacity="0.75"/>')
    if kind == "love":
        pul = 1 + 0.12 * math.sin(t * 14)
        for ex in (-14, 14):
            o.append(f'<g transform="translate({ex} -4) scale({pul:.2f})"><path d="M0 7 C -12 -2 -10 -12 -4 -12 C -1 -12 0 -9 0 -8 C 0 -9 1 -12 4 -12 C 10 -12 12 -2 0 7Z" fill="#e8304a" stroke="{d}" stroke-width="2"/></g>')
        o.append(cheeks + f'<path d="M-10 9 q10 13 20 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>')
    elif kind == "reach":
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*3:.1f}" cy="{-9+ly*3:.1f}" r="2.4" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="{-9+ly*3:.1f}" r="2.4" fill="#fff"/>'
                 f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks +
                 f'<ellipse cx="0" cy="16" rx="7" ry="6" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    o.append('</g>')
    return "".join(o)





def bulb(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    sc = min(1, p * 5) * (1 + 0.2 * math.sin(min(1, p * 5) * math.pi))
    op = 1 if p < 0.85 else (1 - p) / 0.15
    rays = "".join(f'<line x1="{52*math.cos(math.radians(a)):.1f}" y1="{-10+52*math.sin(math.radians(a)):.1f}" x2="{72*math.cos(math.radians(a)):.1f}" y2="{-10+72*math.sin(math.radians(a)):.1f}" stroke="#ffd23a" stroke-width="7" stroke-linecap="round"/>'
                   for a in range(-160, 0, 32))
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})" opacity="{op:.2f}">{rays}'
            f'<circle cx="0" cy="-10" r="36" fill="#fff27a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-16" y="22" width="32" height="24" rx="5" fill="#b8bcc8" stroke="{OL}" stroke-width="5"/>'
            '<path d="M-8 -6 q8 -14 16 0" fill="none" stroke="#ff9a20" stroke-width="5"/>'
            '<ellipse cx="-12" cy="-24" rx="8" ry="5" fill="#fff" opacity="0.8"/></g>')







# ================================================================ EPISODE 90
rnd = random.Random(90)

ORG, ORG_D, ORG_W = "#ff8a2a", "#d2581a", "#fff3e2"
PIPE, PIPE_D, PIPE_L = "#2f9be8", "#1f6fb8", "#8fd4ff"
FROG, FROG_D, FROG_B = "#5fc04a", "#3b8a2e", "#c8ef9a"

FLOOR = 1360.0                 # slide-tower deck top
GY = FLOOR - GR
NY = FLOOR - NR
XO = 880.0                     # pipe mouth (opening plane)
PR = 112.0                     # pipe radius
YO = FLOOR - PR + 4
RACK_Y = 1060.0
PEG = 505.0
FROG_TOP = (938.0, YO - PR - 30)
WL = 2990.0                    # pool water level
DECK2 = 2960.0                 # pool deck (left)
XE, YE = 360.0, 2850.0         # pipe exit (faces right)

# ---- timeline
T_GO = 0.40
T_GRAB = 0.80
T_LET = 2.20
T_BONK = 2.32
T_LANDT = 3.02                 # tube drops around Nibbo
T_SIT = 3.55
T_WAVE = 3.75
T_GUP = 3.45
T_GRUN = 3.95
T_GHOLD = 4.32
T_PUSH = 4.38
T_PULL = 4.72
T_SPR = 5.28                   # slingshot release
T_HANG = 5.85
T_WEAR0 = 5.75
T_WEAR1 = 6.30
T_WALK = 6.45
T_ENTER = 7.10
T_STUCK = 7.38
T_NDROP = 7.15
T_NLAND = 7.45
T_NSEE = 7.75
T_BACK0 = 8.25
T_BACK1 = 8.85
T_CHG0 = 9.10
T_HIT = 9.50
T_TLAND = 10.0
T_NUP = 10.15
T_NRUN = 10.25
T_NJUMP = 10.55
T_FJUMP = 10.42
T_FIN = 10.72
T_NSPLAT = 11.12
T_TGONE = 11.02
T_PAN0 = 11.95
T_PAN1 = 13.15
T_GOUT = 13.25
T_GPLUNGE = 13.78
T_GSURF = 14.20
T_FOUT = 14.55
T_FLAND = 15.05
T_NOUT = 15.55
T_NBONK = 15.90
T_TONGUE = 16.75
T_WINK = 17.35
DUR = 18.3


def kv(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            if isinstance(a, tuple):
                return tuple(lerp(a[i], b[i], p) for i in range(len(a)))
            return lerp(a, b, p)
    return keys[-1][1]


def wob(t, t0, d, amp, f=40):
    k = t - t0
    if 0 <= k < d:
        return amp * math.sin(k * f) * (1 - k / d)
    return 0.0


# ---------------------------------------------------------------- pipe geometry
def _bez(p0, p1, p2, p3, n=40):
    out = []
    for k in range(1, n + 1):
        u = k / n
        a = (1 - u) ** 3
        b = 3 * (1 - u) ** 2 * u
        c = 3 * (1 - u) * u * u
        d = u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def _line(p0, p1, n=30):
    return [(lerp(p0[0], p1[0], k / n), lerp(p0[1], p1[1], k / n)) for k in range(1, n + 1)]


def _build_pipe():
    pts = [(XO, YO)]
    pts += _line((XO, YO), (1090, YO), 10)
    pts += _bez((1090, YO), (1330, YO), (1340, 1700), (1040, 1730))
    pts += _line((1040, 1730), (40, 1990), 40)
    pts += _bez((40, 1990), (-260, 2070), (-250, 2420), (40, 2440))
    pts += _line((40, 2440), (520, 2560), 20)
    pts += _bez((520, 2560), (760, 2620), (720, 2850), (500, 2850))
    pts += _line((500, 2850), (XE + 0, YE), 6)
    # the last bit actually has to arrive FROM the left: reroute end so exit faces right
    return pts


def _build_pipe2():
    pts = [(XO, YO)]
    pts += _line((XO, YO), (1090, YO), 10)
    pts += _bez((1090, YO), (1330, YO), (1340, 1700), (1040, 1730))
    pts += _line((1040, 1730), (60, 1960), 40)
    pts += _bez((60, 1960), (-250, 2030), (-250, 2380), (60, 2400))
    pts += _line((60, 2400), (1000, 2520), 36)
    pts += _bez((1000, 2520), (1320, 2560), (1320, 2700), (1000, 2700))
    pts += _line((1000, 2700), (40, 2700), 30)
    pts += _bez((40, 2700), (-220, 2700), (-220, 2850), (20, 2850))
    pts += _line((20, 2850), (XE, YE), 10)
    return pts


PIPE_PTS = _build_pipe2()
_cum = [0.0]
for (a, b) in zip(PIPE_PTS, PIPE_PTS[1:]):
    _cum.append(_cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
PIPE_LEN = _cum[-1]


def pipe_at(s):
    """s 0..1 along the pipe -> (x, y, angle)"""
    d = cl(s) * PIPE_LEN
    for k in range(1, len(_cum)):
        if _cum[k] >= d:
            a, b = PIPE_PTS[k - 1], PIPE_PTS[k]
            q = (d - _cum[k - 1]) / max(1e-6, _cum[k] - _cum[k - 1])
            return lerp(a[0], b[0], q), lerp(a[1], b[1], q), math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    a, b = PIPE_PTS[-2], PIPE_PTS[-1]
    return b[0], b[1], math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


PIPE_D_STR = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in PIPE_PTS)
SEAMS = []
_d = 120.0
while _d < PIPE_LEN - 40:
    x, y, a = pipe_at(_d / PIPE_LEN)
    SEAMS.append((x, y, a))
    _d += 150.0


def pipe_svg(bulges):
    o = [f'<path d="{PIPE_D_STR}" fill="none" stroke="{OL}" stroke-width="{2*PR+12:.0f}" stroke-linejoin="round"/>',
         f'<path d="{PIPE_D_STR}" fill="none" stroke="{PIPE_D}" stroke-width="{2*PR:.0f}" stroke-linejoin="round"/>',
         f'<path d="{PIPE_D_STR}" fill="none" stroke="{PIPE}" stroke-width="{2*PR*0.72:.0f}" stroke-linejoin="round" transform="translate(0 -14)"/>']
    # bulges (rider inside)
    for (x, y, a, r) in bulges:
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})">'
                 f'<ellipse rx="{r*1.25:.1f}" ry="{r:.1f}" fill="{PIPE_D}" stroke="{OL}" stroke-width="6"/>'
                 f'<ellipse cx="-6" cy="-12" rx="{r*1.05:.1f}" ry="{r*0.78:.1f}" fill="{PIPE}"/>'
                 f'<ellipse cx="-20" cy="{-r*0.55:.1f}" rx="{r*0.45:.1f}" ry="{r*0.12:.1f}" fill="#fff" opacity="0.55"/></g>')
    o.append(f'<path d="{PIPE_D_STR}" fill="none" stroke="{PIPE_L}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round" opacity="0.55" transform="translate(0 -{PR*0.62:.0f})"/>')
    for (x, y, a) in SEAMS:
        nx, ny = -math.sin(math.radians(a)), math.cos(math.radians(a))
        o.append(f'<line x1="{x-nx*PR:.1f}" y1="{y-ny*PR:.1f}" x2="{x+nx*PR:.1f}" y2="{y+ny*PR:.1f}" stroke="{PIPE_D}" stroke-width="9" opacity="0.8"/>'
                 f'<circle cx="{x-nx*PR*0.7:.1f}" cy="{y-ny*PR*0.7:.1f}" r="5" fill="{PIPE_L}" opacity="0.8"/>')
    return "".join(o)


def mouth_hole():
    return (f'<ellipse cx="{XO:.0f}" cy="{YO:.0f}" rx="40" ry="{PR:.0f}" fill="#0f2a48" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{XO-30:.0f} {YO+70:.0f} Q {XO:.0f} {YO+PR+8:.0f} {XO+30:.0f} {YO+70:.0f}" fill="none" stroke="#7fd8ff" stroke-width="12" opacity="0.8"/>')


def mouth_rim(t, bulge=0.0):
    s = 1 + bulge
    return (f'<g transform="translate({XO:.0f} {YO:.0f}) scale({1+bulge*0.5:.3f} {s:.3f})">'
            f'<ellipse rx="40" ry="{PR:.0f}" fill="none" stroke="{OL}" stroke-width="30"/>'
            f'<ellipse rx="40" ry="{PR:.0f}" fill="none" stroke="#ffcf3a" stroke-width="18"/>'
            f'<path d="M-30 -{PR*0.75:.0f} q20 -26 50 -26" fill="none" stroke="#fff6c8" stroke-width="6" stroke-linecap="round"/></g>')


def exit_face():
    return (f'<ellipse cx="{XE:.0f}" cy="{YE:.0f}" rx="40" ry="{PR:.0f}" fill="#0f2a48" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="{XE:.0f}" cy="{YE:.0f}" rx="40" ry="{PR:.0f}" fill="none" stroke="{OL}" stroke-width="30"/>'
            f'<ellipse cx="{XE:.0f}" cy="{YE:.0f}" rx="40" ry="{PR:.0f}" fill="none" stroke="#ffcf3a" stroke-width="18"/>')


def exit_water(t):
    # water sheet pouring out of the exit
    w = 6 * math.sin(t * 20)
    return (f'<path d="M{XE+10:.0f} {YE+PR-20:.0f} Q {XE+90:.0f} {YE+PR-10+w:.0f} {XE+130:.0f} {WL:.0f} L {XE+80:.0f} {WL:.0f} Q {XE+50:.0f} {YE+PR+10:.0f} {XE:.0f} {YE+PR-6:.0f}Z" '
            f'fill="#9fe2ff" stroke="#3a8fd0" stroke-width="5" opacity="0.9"/>')


# ---------------------------------------------------------------- tube (inflatable ring)
def _ring_poly(cx, cy, rx, ry, irx, iry, a0, a1, n=28):
    pts = []
    for k in range(n + 1):
        a = math.radians(lerp(a0, a1, k / n))
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    for k in range(n + 1):
        a = math.radians(lerp(a1, a0, k / n))
        pts.append((cx + irx * math.cos(a), cy + iry * math.sin(a)))
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def _arc(cx, cy, rx, ry, a0, a1, n=28):
    pts = []
    for k in range(n + 1):
        a = math.radians(lerp(a0, a1, k / n))
        pts.append(f"{cx + rx * math.cos(a):.1f},{cy + ry * math.sin(a):.1f}")
    return " ".join(pts)


def tube_svg(cx, cy, rx, ry, irx, iry, part="full", spin=0.0, h=0.0, rot=0.0):
    rng_ = {"full": (0, 360), "back": (180, 360), "front": (0, 180)}[part]
    o = [f'<g transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})">']
    if h > 0 and part != "back":
        o.append(f'<polygon points="{_ring_poly(cx, cy + h, rx, ry, irx, iry, max(0, rng_[0]), min(180, rng_[1]))}" fill="{ORG_D}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<polygon points="{_ring_poly(cx, cy, rx, ry, irx, iry, *rng_)}" fill="{ORG}"/>')
    # stripes
    for k in range(4):
        c = (spin + 22 + k * 90) % 360
        for base in (0, 360, -360):
            s0, s1 = c - 13 + base, c + 13 + base
            lo, hi = max(s0, rng_[0]), min(s1, rng_[1])
            if hi > lo:
                o.append(f'<polygon points="{_ring_poly(cx, cy, rx, ry, irx, iry, lo, hi, 6)}" fill="{ORG_W}"/>')
    # shading: lower inner + outer highlight
    mx, my = (rx + irx) / 2, (ry + iry) / 2
    hl0, hl1 = max(200, rng_[0]), min(250, rng_[1])
    if hl1 > hl0:
        o.append(f'<polyline points="{_arc(cx, cy, mx, my, hl0, hl1, 10)}" fill="none" stroke="#fff" stroke-width="{max(4,(rx-irx)*0.22):.1f}" stroke-linecap="round" opacity="0.6"/>')
    o.append(f'<polyline points="{_arc(cx, cy, rx, ry, *rng_)}" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<polyline points="{_arc(cx, cy, irx, iry, *rng_)}" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    if part == "full" and ry > 0.6 * rx:   # little valve
        a = math.radians(spin + 300)
        vx, vy = cx + rx * 0.98 * math.cos(a), cy + ry * 0.98 * math.sin(a)
        o.append(f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="7" fill="#fff" stroke="{OL}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- frog
def frog(x, y, s=1.0, look=(0, 0), blink=False, glasses=False, mouth="smile", tongue=None, rot=0.0, sy=1.0, wink=False):
    """little green frog, ~52 px body radius at s=1. tongue = (tx, ty, p) in world coords."""
    o = []
    if tongue is not None:
        tx, ty, p = tongue
        mx, my = x + 0 * s, y + 6 * s
        ex, ey = lerp(mx, tx, p), lerp(my, ty, p)
        o.append(f'<path d="M{mx:.1f} {my:.1f} Q {(mx+ex)/2:.1f} {min(my,ey)-30:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/>'
                 f'<path d="M{mx:.1f} {my:.1f} Q {(mx+ex)/2:.1f} {min(my,ey)-30:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="#ff6f8a" stroke-width="7" stroke-linecap="round"/>'
                 f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="8" fill="#ff6f8a" stroke="{OL}" stroke-width="4"/>')
    lx, ly = look
    g = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f} {s*sy:.3f})">']
    # back legs
    g.append(f'<ellipse cx="-44" cy="30" rx="26" ry="16" fill="{FROG_D}" stroke="{OL}" stroke-width="5"/><ellipse cx="44" cy="30" rx="26" ry="16" fill="{FROG_D}" stroke="{OL}" stroke-width="5"/>')
    # body
    g.append(f'<path d="M-56 26 Q -60 -30 0 -32 Q 60 -30 56 26 Q 0 44 -56 26Z" fill="{FROG}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    g.append(f'<path d="M-30 22 Q 0 34 30 22 Q 26 4 0 2 Q -26 4 -30 22Z" fill="{FROG_B}"/>')
    # front feet
    g.append(f'<path d="M-30 30 l-10 10 M-30 30 l0 13 M-30 30 l10 10 M30 30 l-10 10 M30 30 l0 13 M30 30 l10 10" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    # eye bumps
    for ex in (-24, 24):
        g.append(f'<circle cx="{ex}" cy="-34" r="19" fill="{FROG}" stroke="{OL}" stroke-width="6"/>')
        if glasses:
            continue
        if blink or (wink and ex > 0):
            g.append(f'<path d="M{ex-11} -34 q11 8 22 0" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
        else:
            g.append(f'<circle cx="{ex}" cy="-34" r="12" fill="#fff"/><circle cx="{ex+lx*5:.1f}" cy="{-33+ly*4:.1f}" r="6.5" fill="{OL}"/>'
                     f'<circle cx="{ex+lx*5-2:.1f}" cy="{-36+ly*4:.1f}" r="2.2" fill="#fff"/>')
    if glasses:
        g.append(f'<path d="M-44 -40 h88 v8 q0 18 -18 18 q-14 0 -18 -14 h-16 q-4 14 -18 14 q-18 0 -18 -18z" fill="#1a1a22" stroke="{OL}" stroke-width="3"/>'
                 '<path d="M-34 -34 l8 -4 M18 -34 l8 -4" stroke="#7a7a90" stroke-width="4" stroke-linecap="round"/>')
    # mouth
    if mouth == "smile":
        g.append(f'<path d="M-26 -4 Q 0 14 26 -4" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    elif mouth == "open":
        g.append(f'<path d="M-24 -6 Q 0 22 24 -6Z" fill="#8a2a3a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    elif mouth == "flat":
        g.append(f'<path d="M-20 0 h40" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    elif mouth == "chew":
        g.append(f'<path d="M-24 -4 Q -12 4 0 -2 Q 12 4 24 -4" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>'
                 '<ellipse cx="-30" cy="4" rx="7" ry="4" fill="#ff7fa0" opacity="0.6"/><ellipse cx="30" cy="4" rx="7" ry="4" fill="#ff7fa0" opacity="0.6"/>')
    g.append('<circle cx="-6" cy="-12" r="2" fill="#2a5a20"/><circle cx="6" cy="-12" r="2" fill="#2a5a20"/>')
    g.append('</g>')
    return "".join(o) + "".join(g)


def fly(x, y, t, s=1.0):
    w = 0.6 + 0.4 * math.sin(t * 90)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
            f'<ellipse cx="-7" cy="-9" rx="9" ry="{6*w:.1f}" fill="#e8f6ff" stroke="{OL}" stroke-width="2.5" opacity="0.85"/>'
            f'<ellipse cx="7" cy="-9" rx="9" ry="{6*w:.1f}" fill="#e8f6ff" stroke="{OL}" stroke-width="2.5" opacity="0.85"/>'
            f'<circle r="7" fill="#2a2a34"/><circle cx="4" cy="-2" r="2" fill="#ff5a5a"/></g>')


def fly_pos(t):
    return 590 + 60 * math.sin(t * 3.1) + 18 * math.sin(t * 11), WL - 200 + 30 * math.sin(t * 4.3)


# ---------------------------------------------------------------- frog state
def frog_state(t):
    f = {"x": FROG_TOP[0], "y": FROG_TOP[1], "s": 1.05, "look": (-1, 0.3), "blink": False, "glasses": False,
         "mouth": "smile", "tongue": None, "rot": 0.0, "sy": 1.0, "wink": False, "vis": True, "inside": False}
    bl = (t % 2.7) < 0.12
    f["blink"] = bl
    if t < T_FJUMP:
        # watches the action from the pipe top
        if t < 2.4:
            f["look"] = (-1, 0.4)
        elif t < 5.0:
            f["look"] = (-0.4, 0.6)
        elif t < 7.6:
            f["look"] = (-1, 0.4)
        else:
            f["look"] = (-0.6, 0.9)
        if T_HIT <= t < T_HIT + 0.4:
            f["sy"] = 1 + wob(t, T_HIT, 0.4, 0.15, 30)
        if t >= T_TLAND - 0.1:
            f["look"] = (-1, 1)
            f["mouth"] = "smile"
        sx_, sy_ = squash(t, T_FJUMP - 0.16, 0.16, 0.25)
        f["sy"] *= sy_
        return f
    # hop into the tube
    tcx, tcy = tube_flat_pos(t)
    if t < T_FIN:
        p = seg(t, T_FJUMP, T_FIN)
        x, y = arc_pt(FROG_TOP, (tcx, tcy - 24), p, 150)
        f.update(x=x, y=y, rot=-20 * math.sin(p * math.pi), look=(-1, 0.6))
        return f
    if t < T_TGONE:
        f.update(x=tcx, y=tcy - 24, glasses=True, mouth="smile")
        f["sy"] = squash(t, T_FIN, 0.2, 0.3)[1]
        return f
    if t < T_FOUT:
        f["vis"] = False
        return f
    # pool: tube + frog sail out of the exit, float
    tx, ty = tube_pool_pos(t)
    f.update(x=tx, y=ty - 22, glasses=True)
    if t >= T_NBONK and t < T_NBONK + 0.7:
        f["rot"] = 8 * math.sin((t - T_NBONK) * 10)
    if t >= 16.25:
        f["glasses"] = False
        f["look"] = (0.6, -0.8)
        fx_, fy_ = fly_pos(t)
        if t < T_TONGUE:
            f["look"] = ((fx_ - tx) / 120, (fy_ - ty) / 160)
            f["mouth"] = "flat"
    if T_TONGUE <= t < T_TONGUE + 0.3:
        p = seg(t, T_TONGUE, T_TONGUE + 0.3)
        q = math.sin(p * math.pi)
        fx_, fy_ = fly_pos(T_TONGUE + 0.15)
        f["tongue"] = (fx_, fy_, q)
        f["mouth"] = "open"
    elif t >= T_TONGUE + 0.3:
        f["mouth"] = "chew" if t < T_WINK else "smile"
        f["look"] = (0, 0.2)
        f["sy"] = squash(t, T_TONGUE + 0.3, 0.25, 0.2)[1]
        if t >= T_WINK:
            f["wink"] = True
            f["look"] = (0.2, 0.3)
    return f


# ---------------------------------------------------------------- tube state
def tube_flat_pos(t):
    """tube lying flat on the deck after recoil, then sliding into the pipe (with the frog)."""
    if t < T_TLAND:
        return 700.0, FLOOR - 16
    if t < T_FIN:
        return 700.0, FLOOR - 16 - hop(t, T_TLAND, T_TLAND + 0.28, 26)
    p = ein(seg(t, T_FIN + 0.03, T_TGONE))
    return lerp(700, 1080, p), FLOOR - 16 - 4 * p


def tube_pool_pos(t):
    if t < T_FLAND:
        p = seg(t, T_FOUT, T_FLAND)
        x, y = arc_pt((XE + 40, YE + 20), (530, WL - 8), p, 120)
        return x, y
    x = 530 + 16 * seg(t, T_FLAND, DUR)
    y = WL - 8 + 4 * math.sin(t * 3) - hop(t, T_NBONK + 0.05, T_NBONK + 0.6, 40) + (8 * math.sin((t - T_FLAND) * 14) * math.exp(-(t - T_FLAND) * 4))
    return x, y


def tube_state(t, g, n):
    """returns list of draw parts: (layer, svg) where layer in 'back','front','solo'."""
    FRONT = dict(rx=80, ry=80, irx=44, iry=44)
    if t < T_GRAB:
        return dict(mode="front", cx=PEG, cy=RACK_Y + 44 + wob(t, 0.0, 0.5, 3, 18), rx=80, ry=80, irx=44, iry=44, spin=0, rot=0)
    if t < T_LET:
        # tug of war, stretched between their hands
        st = seg(t, T_GRAB, T_GRAB + 0.4)
        osc = 8 * math.sin((t - T_GRAB) * 9)
        rx = 80 + 42 * st + 6 * abs(math.sin((t - T_GRAB) * 9))
        ry = 80 - 18 * st
        cx = PEG + osc
        return dict(mode="front", cx=cx, cy=1150, rx=rx, ry=ry, irx=rx - 36, iry=ry - 34, spin=0, rot=0)
    if t < T_BONK:
        p = ein(seg(t, T_LET, T_BONK))
        cx = lerp(PEG + 4, g["x"] + 40, p)
        rx = lerp(122, 70, p)
        return dict(mode="front", cx=cx, cy=lerp(1150, g["y"] - 10, p), rx=rx, ry=lerp(62, 92, p), irx=rx - 34, iry=lerp(28, 52, p), spin=0, rot=0)
    if t < T_LANDT - 0.18:
        p = seg(t, T_BONK, T_LANDT - 0.18)
        x, y = arc_pt((g["x"] + 60, GY - 20), (n["x"], NY - 250), p, 260)
        return dict(mode="front", cx=x, cy=y, rx=80, ry=80, irx=44, iry=44, spin=-720 * p, rot=0)
    if t < T_LANDT:
        p = eio(seg(t, T_LANDT - 0.18, T_LANDT))
        return dict(mode="worn", cx=n["x"], cy=lerp(NY - 250, n["y"] + 30, p), rx=lerp(80, 150, p), ry=lerp(80, 46, p),
                    irx=lerp(44, 106, p), iry=lerp(44, 28, p), h=lerp(0, 16, p), who="n")
    if t < T_PUSH:
        return dict(mode="worn", cx=n["x"], cy=n["y"] + 30, rx=150, ry=46, irx=106, iry=28, h=16, who="n")
    if t < T_SPR:
        # held by Grumpo, Nibbo slides into the pipe: rubber stretches
        hx = g["hands"][1][0] if g["hands"][1] else g["x"] + 140
        right = n["x"] + 150
        left = min(hx - 6, n["x"] - 106)
        cx = (left + right) / 2
        rx = (right - left) / 2
        k = cl((rx - 150) / 300)
        return dict(mode="worn", cx=cx, cy=n["y"] + 30, rx=rx, ry=46 - 16 * k, irx=rx - 44 + 20 * k, iry=28 - 12 * k, h=16 - 6 * k, who="n")
    if t < T_SPR + 0.16:
        # snaps back into Grumpo's hands
        p = eout(seg(t, T_SPR, T_SPR + 0.16))
        cx = lerp(640, g["x"] + 150, p)
        rx = lerp(250, 80, p)
        return dict(mode="front", cx=cx, cy=lerp(NY + 30, g["y"] - 10, p), rx=rx, ry=lerp(30, 80, p), irx=rx - lerp(44, 36, p), iry=lerp(18, 44, p), spin=0, rot=0)
    if t < T_WEAR0:
        return dict(mode="front", cx=g["x"] + 150 + wob(t, T_SPR + 0.16, 0.4, 10, 30), cy=g["y"] - 10, rx=80, ry=80, irx=44, iry=44, spin=0, rot=8)
    if t < T_WEAR1:
        p = seg(t, T_WEAR0, T_WEAR1)
        if p < 0.55:
            q = eio(p / 0.55)
            return dict(mode="front", cx=lerp(g["x"] + 150, g["x"], q), cy=lerp(g["y"] - 10, g["y"] - GR - 70, q),
                        rx=lerp(80, 150, q), ry=lerp(80, 40, q), irx=lerp(44, 112, q), iry=lerp(44, 22, q), spin=0, rot=0)
        q = ein((p - 0.55) / 0.45)
        return dict(mode="worn", cx=g["x"], cy=lerp(g["y"] - GR - 70, g["y"] + 40, q), rx=150, ry=lerp(40, 46, q), irx=lerp(112, 108, q), iry=lerp(22, 26, q), h=16, who="g")
    if t < T_HIT:
        sq = 1.0
        if t >= T_STUCK:
            sq = 0.94 + 0.04 * math.sin(t * 30)
        return dict(mode="worn", cx=g["x"], cy=g["y"] + 40, rx=150 * sq, ry=46, irx=108 * sq, iry=26, h=16, who="g")
    if t < T_TLAND:
        # cork-pop recoil: flies up-left and lands flat in front of the mouth
        p = seg(t, T_HIT, T_TLAND)
        x, y = arc_pt((800, GY + 40), (700, FLOOR - 16), p, 330)
        return dict(mode="flat", cx=x, cy=y, rx=150, ry=46, irx=106, iry=28, h=16, rot=360 * eout(p) * 0 + 25 * math.sin(p * 9) * (1 - p))
    if t < T_TGONE:
        x, y = tube_flat_pos(t)
        return dict(mode="flat", cx=x, cy=y, rx=150, ry=46, irx=106, iry=28, h=16, rot=0)
    if t < T_FOUT:
        return None
    x, y = tube_pool_pos(t)
    return dict(mode="flat", cx=x, cy=y, rx=150, ry=40, irx=106, iry=24, h=16, rot=4 * math.sin(t * 2.5), pool=True)


def tube_parts(ts):
    if ts is None:
        return "", ""
    m = ts["mode"]
    if m == "front":
        return "", tube_svg(ts["cx"], ts["cy"], ts["rx"], ts["ry"], ts["irx"], ts["iry"], "full", ts.get("spin", 0), 0, ts.get("rot", 0))
    rot = ts.get("rot", 0)
    back = tube_svg(ts["cx"], ts["cy"], ts["rx"], ts["ry"], ts["irx"], ts["iry"], "back", 0, ts.get("h", 0), rot)
    front = tube_svg(ts["cx"], ts["cy"], ts["rx"], ts["ry"], ts["irx"], ts["iry"], "front", 0, ts.get("h", 0), rot)
    return back, front


# ---------------------------------------------------------------- Grumpo
def g_state(t):
    g = {"x": 215.0, "y": GY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "face": "track", "look": (1, -0.3), "red": 0.0,
         "hands": [None, None], "vis": True, "clip": None}
    if t < T_GO:
        g["y"] = GY - 3 * math.sin(t * 9)
        g["look"] = (1, -0.6)
        g["sy"] = 1 + 0.04 * math.sin(t * 9)
        return g
    if t < T_GRAB:
        p = seg(t, T_GO, T_GRAB)
        g["x"] = lerp(215, 285, eio(p))
        g["y"] = GY - hop(t, T_GO, T_GRAB, 26)
        g["rot"] = 8 * math.sin(p * math.pi)
        g["face"] = "glare"
        g["hands"] = [None, (g["x"] + 120 + 30 * p, g["y"] - 40 - 40 * p)]
        return g
    if t < T_LET:
        st = seg(t, T_GRAB, T_GRAB + 0.4)
        osc = 8 * math.sin((t - T_GRAB) * 9)
        rx = 80 + 42 * st + 6 * abs(math.sin((t - T_GRAB) * 9))
        g["x"] = PEG + osc - rx - 140
        g["rot"] = -10 * st - 3 * math.sin((t - T_GRAB) * 9)
        g["face"] = "brace" if (t - T_GRAB) % 0.6 < 0.4 else "glare"
        g["red"] = 0.25 * st
        hx = PEG + osc - rx - 4
        g["hands"] = [(hx + 2, 1124), (hx, 1176)]
        return g
    if t < T_BONK:
        st = 1.0
        p = seg(t, T_LET, T_BONK)
        g["x"] = PEG - 122 - 140 - 10 * p
        g["rot"] = -12
        g["face"] = "dazed"
        g["hands"] = [(g["x"] + 100, g["y"] - 120), (g["x"] + 130, g["y"] - 60)]
        return g
    if t < T_GUP:
        p = seg(t, T_BONK, T_BONK + 0.4)
        g["x"] = lerp(233, 180, eout(p))
        g["y"] = GY + 18 * eout(p) - hop(t, T_BONK, T_BONK + 0.4, 50)
        g["rot"] = -28 * math.sin(p * math.pi) - 6 * p
        sx_, sy_ = squash(t, T_BONK + 0.4, 0.3, 0.3)
        g["sx"], g["sy"] = sx_, sy_ * (1 - 0.06 * p)
        g["face"] = "dizzy" if t > T_BONK + 0.12 else "yelp"
        g["red"] = 0.15
        g["hands"] = [(g["x"] - 140, g["y"] + 10), (g["x"] + 140, g["y"] + 10)]
        return g
    if t < T_GRUN:
        p = seg(t, T_GUP, T_GUP + 0.2)
        g["x"] = 180
        g["y"] = lerp(GY + 18, GY, p)
        g["rot"] = lerp(-6, 0, p)
        g["face"] = "dazed" if t < T_GUP + 0.25 else "glare"
        g["red"] = 0.15 + 0.35 * seg(t, T_GUP + 0.2, T_GRUN)
        g["look"] = (1, 0)
        return g
    if t < T_GHOLD:
        p = seg(t, T_GRUN, T_GHOLD)
        g["x"] = lerp(180, 470, eio(p))
        g["y"] = GY - hop(t, T_GRUN, T_GRUN + 0.19, 22) - hop(t, T_GRUN + 0.19, T_GHOLD, 22)
        g["rot"] = 10 * math.sin(p * math.pi)
        g["face"] = "glare"
        g["red"] = 0.5
        g["hands"] = [None, (g["x"] + 100 + 40 * p, g["y"] + 10)]
        return g
    if t < T_SPR:
        # holding the tube, gets dragged, then pulls back hard
        if t < T_PULL:
            p = seg(t, T_GHOLD, T_PULL)
            g["x"] = lerp(470, 530, eout(seg(t, T_PUSH, T_PULL)))
            g["rot"] = 12 * seg(t, T_PUSH, T_PULL)
            g["face"] = "dazed" if t > T_PUSH else "glare"
        else:
            p = seg(t, T_PULL, T_SPR)
            g["x"] = lerp(530, 330, eio(p)) + 4 * math.sin(t * 60)
            g["rot"] = lerp(12, -18, eio(seg(t, T_PULL, T_PULL + 0.2)))
            g["face"] = "brace"
            g["red"] = 0.5 + 0.3 * p
        g["hands"] = [(g["x"] + 120, g["y"] + 6), (g["x"] + 142, g["y"] + 30)]
        return g
    if t < T_WEAR0:
        p = seg(t, T_SPR, T_SPR + 0.3)
        g["x"] = 330 - 30 * eout(p)
        g["rot"] = -18 + 18 * eout(p)
        sx_, sy_ = squash(t, T_SPR + 0.15, 0.3, 0.25)
        g["sx"], g["sy"] = sx_, sy_
        g["face"] = "dazed" if t < T_SPR + 0.3 else "smug"
        g["red"] = lerp(0.8, 0.0, p)
        g["hands"] = [(g["x"] + 80, g["y"] - 40), (g["x"] + 80, g["y"] + 30)]
        return g
    if t < T_WALK:
        p = seg(t, T_WEAR0, T_WEAR1)
        g["x"] = 300
        g["face"] = "smug" if p < 0.8 else "squish"
        if p < 0.55:
            q = eio(p / 0.55)
            g["hands"] = [(lerp(380, 300 - 120, q), lerp(g["y"] - 40, g["y"] - GR - 60, q)), (lerp(380, 300 + 120, q), lerp(g["y"] + 30, g["y"] - GR - 60, q))]
        elif t < T_WEAR1:
            q = (p - 0.55) / 0.45
            g["hands"] = [(300 - 140, lerp(g["y"] - GR - 60, g["y"] + 34, q)), (300 + 140, lerp(g["y"] - GR - 60, g["y"] + 34, q))]
        else:
            g["hands"] = [(300 - 140, g["y"] + 34), (300 + 140, g["y"] + 34)]
        sx_, sy_ = squash(t, T_WEAR1 - 0.04, 0.25, 0.25)
        g["sx"], g["sy"] = sx_ * (0.96 if t > T_WEAR1 else 1), sy_
        return g
    if t < T_ENTER:
        p = seg(t, T_WALK, T_ENTER)
        g["x"] = lerp(300, 742, eio(p))
        g["y"] = GY - abs(math.sin(p * math.pi * 3)) * 22
        g["rot"] = 6 * math.sin(p * math.pi * 6)
        g["face"] = "smug"
        g["sx"] = 0.96
        g["hands"] = [(g["x"] - 140, g["y"] + 34), (g["x"] + 140, g["y"] + 34)]
        return g
    if t < T_HIT:
        p = seg(t, T_ENTER, T_STUCK)
        g["x"] = lerp(742, 802, ein(p))
        g["face"] = "smug" if t < T_STUCK else ("yelp" if t < T_STUCK + 0.3 else ("push" if (t - T_STUCK) % 0.5 < 0.32 else "squish"))
        if t >= T_STUCK:
            k = t - T_STUCK
            g["x"] = 802 + 6 * math.sin(k * 26)
            g["rot"] = 7 * math.sin(k * 13)
            g["sx"], g["sy"] = 0.9 + 0.03 * math.sin(k * 26), 1.04
            g["red"] = cl(k / 1.2) * 0.65
            g["look"] = (-1, 0) if t > T_BACK0 else (0, 0)
        else:
            g["sx"] = 0.96
        g["hands"] = [(g["x"] - 150, g["y"] + 30 + 8 * math.sin(t * 20)), None]
        return g
    if t < T_HIT + 0.2:
        # shot into the pipe like a cork
        p = ein(seg(t, T_HIT, T_HIT + 0.2))
        g["x"] = lerp(802, 1200, p)
        g["sx"], g["sy"] = 1.35, 0.72
        g["face"] = "yelp"
        g["red"] = 0.4
        return g
    # inside the pipe / pool
    if t < T_GOUT:
        g["vis"] = False
        return g
    if t < T_GPLUNGE:
        if t < T_GOUT + 0.22:
            p = seg(t, T_GOUT, T_GOUT + 0.22)
            g["x"], g["y"] = lerp(XE - 60, 600, p), lerp(YE, WL - 70, p) - hop(t, T_GOUT, T_GOUT + 0.22, 30)
        elif t < T_GOUT + 0.38:
            p = seg(t, T_GOUT + 0.22, T_GOUT + 0.38)
            g["x"], g["y"] = lerp(600, 720, p), WL - 70 - hop(t, T_GOUT + 0.22, T_GOUT + 0.38, 60)
        else:
            p = seg(t, T_GOUT + 0.38, T_GPLUNGE)
            g["x"], g["y"] = lerp(720, 810, p), WL - 70 - hop(t, T_GOUT + 0.38, T_GPLUNGE, 34)
        g["sx"], g["sy"] = 1.2, 0.84
        g["rot"] = 20 * math.sin(t * 25)
        g["face"] = "yelp"
        g["clip"] = "exit"
        return g
    if t < T_GSURF:
        p = seg(t, T_GPLUNGE, T_GSURF)
        g["x"], g["y"] = 810 - 10 * p, WL + 60 - 60 * math.sin(p * math.pi) - 40 * p
        g["face"] = "squish"
        return g
    k = t - T_GSURF
    g["x"] = 800
    g["y"] = WL - 48 + 6 * math.sin(t * 3)
    g["face"] = "wet" if t < 15.0 else ("track" if t < T_NBONK else "dizzy")
    g["look"] = (-1, 0.2)
    if t >= T_NBONK:
        p = seg(t, T_NBONK, T_NBONK + 0.4)
        g["y"] = WL - 48 + 24 * eout(p) + 5 * math.sin(t * 3)
        sx_, sy_ = squash(t, T_NBONK, 0.35, 0.35)
        g["sx"], g["sy"] = sx_, sy_
        if t > 16.6:
            g["face"] = "track"
            g["look"] = (-1, -0.2)
    return g


# ---------------------------------------------------------------- Nibbo
def n_state(t):
    n = {"x": 772.0, "y": NY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "face": "wow", "look": (-1, -0.5), "hands": [None, None],
         "vis": True, "cheek": 0.0, "clip": None}
    if t < T_GO:
        n["y"] = NY - 3 * math.sin(t * 9 + 1)
        return n
    if t < T_GRAB:
        p = seg(t, T_GO, T_GRAB)
        n["x"] = lerp(772, 712, eio(p))
        n["y"] = NY - hop(t, T_GO, T_GRAB, 30)
        n["rot"] = -8 * math.sin(p * math.pi)
        n["face"] = "angry"
        n["hands"] = [(n["x"] - 105 - 20 * p, n["y"] - 30 - 30 * p), None]
        return n
    if t < T_LET:
        st = seg(t, T_GRAB, T_GRAB + 0.4)
        osc = 8 * math.sin((t - T_GRAB) * 9)
        rx = 80 + 42 * st + 6 * abs(math.sin((t - T_GRAB) * 9))
        n["x"] = PEG + osc + rx + 128
        n["rot"] = 10 * st - 3 * math.sin((t - T_GRAB) * 9)
        n["face"] = "squeezed" if t < 1.85 else "sly"
        hx = PEG + osc + rx + 4
        n["hands"] = [(hx, 1130), (hx - 2, 1172)]
        if t > 1.85:
            n["look"] = (0.3, 0.5)
        return n
    if t < T_LANDT:
        p = seg(t, T_LET, T_LET + 0.3)
        n["x"] = 757 + 14 * eout(p) - 14 * seg(t, T_LET + 0.3, T_LANDT)
        n["rot"] = 10 + 10 * math.sin(p * math.pi) - 10 * seg(t, T_LET + 0.3, T_LANDT)
        n["face"] = "sly" if t < T_BONK else ("laugh" if t < T_BONK + 0.4 else "wow")
        n["look"] = (0, -1) if t > T_BONK + 0.4 else (-1, 0)
        if t < T_LET + 0.15:
            n["hands"] = [(n["x"] - 110, 1120 - 40 * p), None]
        return n
    if t < T_SIT:
        p = seg(t, T_LANDT, T_SIT)
        n["x"] = lerp(757, 762, p)
        n["y"] = NY - hop(t, T_LANDT + 0.1, T_SIT, 40)
        sx_, sy_ = squash(t, T_LANDT, 0.25, 0.25)
        n["sx"], n["sy"] = sx_, sy_
        n["face"] = "joy" if t < T_LANDT + 0.3 else "happy"
        n["hands"] = [(n["x"] - 150, n["y"] + 20), (n["x"] + 150, n["y"] + 20)]
        return n
    if t < T_PUSH:
        n["x"] = 762
        n["face"] = "wink" if t > T_WAVE else "happy"
        n["look"] = (0, 0)
        wv = math.sin((t - T_WAVE) * 18) if t > T_WAVE else 0
        n["hands"] = [(n["x"] - 150 + 20 * wv, n["y"] - 140 - 10 * abs(wv)) if t > T_WAVE else (n["x"] - 150, n["y"] + 20), (n["x"] + 150, n["y"] + 20)]
        return n
    if t < T_SPR:
        p = seg(t, T_PUSH, T_PULL)
        x = lerp(762, 1010, eio(p))
        if t >= T_PULL:
            x = 1010 - 60 * seg(t, T_PULL, T_SPR)
        n["x"] = x
        n["face"] = "joy" if t < T_PULL else "pain"
        return n
    if t < T_HANG:
        # slingshot back out of the pipe, flies over to the rack and hooks on a peg
        p = seg(t, T_SPR, T_HANG)
        x, y = arc_pt((900, NY - 20), (585, RACK_Y + 100), eout(p) if p < 0.0 else p, 330)
        n["x"], n["y"] = x, y
        n["rot"] = -360 * eout(p)
        n["face"] = "gape"
        n["sx"], n["sy"] = 0.9, 1.1
        return n
    if t < T_NDROP:
        n["x"], n["y"] = 585, RACK_Y + 100 + wob(t, T_HANG, 0.6, 10, 18)
        n["rot"] = 16 * math.sin((t - T_HANG) * 7) * math.exp(-(t - T_HANG) * 2)
        n["face"] = "dizzy"
        return n
    if t < T_NLAND:
        p = ein(seg(t, T_NDROP, T_NLAND))
        n["x"], n["y"] = 585, lerp(RACK_Y + 100, NY, p)
        n["face"] = "gape"
        n["sx"], n["sy"] = 0.94, 1.06
        return n
    if t < T_BACK0:
        sx_, sy_ = squash(t, T_NLAND, 0.3, 0.3)
        n["x"], n["sx"], n["sy"] = 585, sx_, sy_
        n["face"] = "dizzy" if t < T_NSEE else ("laugh" if t < 8.12 else "sly")
        n["look"] = (1, 0)
        if T_NSEE <= t < 8.12:
            n["y"] = NY - 6 * abs(math.sin(t * 20))
            n["hands"] = [None, (n["x"] + 90, n["y"] + 70)]
        return n
    if t < T_BACK1:
        p = seg(t, T_BACK0, T_BACK1)
        n["x"] = lerp(585, 175, eio(p))
        n["y"] = NY - abs(math.sin(p * math.pi * 4)) * 10
        n["face"] = "sly"
        n["look"] = (1, 0)
        return n
    if t < T_CHG0:
        n["x"] = 175
        k = seg(t, T_BACK1, T_CHG0)
        n["sx"], n["sy"] = 1 + 0.12 * k, 1 - 0.12 * k
        n["y"] = NY + 13 * k
        n["face"] = "angry"
        n["look"] = (1, 0)
        n["x"] = 175 + 3 * math.sin(t * 70) * k
        return n
    if t < T_HIT:
        p = ein(seg(t, T_CHG0, T_HIT))
        n["x"] = lerp(175, 566, p)
        n["y"] = NY - hop(t, T_CHG0, T_HIT, 14)
        n["rot"] = 12
        n["face"] = "angry"
        n["sx"], n["sy"] = 1.08, 0.94
        return n
    if t < T_NUP:
        p = seg(t, T_HIT, T_NUP)
        n["x"] = lerp(566, 420, eout(p))
        n["y"] = NY - hop(t, T_HIT, T_HIT + 0.45, 120)
        n["rot"] = -400 * eout(seg(t, T_HIT, T_HIT + 0.45))
        n["face"] = "dizzy"
        sx_, sy_ = squash(t, T_HIT + 0.45, 0.25, 0.3)
        n["sx"], n["sy"] = sx_, sy_
        return n
    if t < T_NJUMP:
        p = seg(t, T_NRUN, T_NJUMP)
        n["x"] = lerp(420, 520, eio(p))
        n["y"] = NY - abs(math.sin(p * math.pi * 2)) * 14
        n["face"] = "joy" if t < T_NRUN + 0.1 else "happy"
        n["look"] = (1, 0)
        return n
    if t < T_NSPLAT:
        p = seg(t, T_NJUMP, T_NSPLAT)
        x, y = arc_pt((520, NY), (700, NY + 30), p, 220)
        n["x"], n["y"] = x, y
        n["rot"] = 15 * math.sin(p * math.pi)
        n["face"] = "joy" if p < 0.7 else "gape"
        n["hands"] = [(x - 120, y - 110), (x + 120, y - 110)]
        return n
    if t < T_PAN0 + 0.4:
        k = t - T_NSPLAT
        n["x"] = 700
        n["sx"], n["sy"] = 1 + 0.35 * math.exp(-k * 6), 1 - 0.4 * math.exp(-k * 6)
        n["y"] = NY + 40 * math.exp(-k * 6)
        n["face"] = "squeezed" if k < 0.3 else "gape"
        n["look"] = (1, -0.2)
        return n
    if t < T_NOUT:
        n["vis"] = False
        return n
    if t < T_NBONK:
        p = seg(t, T_NOUT, T_NBONK)
        n["x"], n["y"] = lerp(XE - 40, 790, p), lerp(YE, WL - 262, p) - hop(t, T_NOUT, T_NBONK, 60)
        n["sx"], n["sy"] = 1.15, 0.88
        n["face"] = "gape"
        n["rot"] = 360 * p
        n["clip"] = "exit"
        return n
    p = seg(t, T_NBONK, T_NBONK + 0.5)
    gy = WL - 48 + 24 * eout(seg(t, T_NBONK, T_NBONK + 0.4)) + 5 * math.sin(t * 3)
    n["x"] = lerp(790, 800, p)
    n["y"] = gy - GR - NR + 14 - hop(t, T_NBONK, T_NBONK + 0.5, 90)
    n["rot"] = 25 * math.sin(p * math.pi * 2) * (1 - p)
    sx_, sy_ = squash(t, T_NBONK + 0.5, 0.3, 0.3)
    n["sx"], n["sy"] = sx_, sy_
    n["face"] = "dizzy" if t < 16.9 else "sulk"
    n["look"] = (-1, 0.4)
    return n


# ---------------------------------------------------------------- scenery
CLOUDS = [(150, 560, 0.9), (720, 470, 1.15), (1050, 760, 0.8), (-80, 1500, 1.0), (900, 1900, 1.1), (250, 2250, 0.85)]


def world_back(t):
    o = [f'<rect x="-900" y="-600" width="2900" height="4500" fill="url(#skyT)"/>']
    o.append(sun(860, 640))
    for (x, y, s) in CLOUDS:
        o.append(cloud(x + 12 * math.sin(t * 0.3 + x), y, s))
    o.append(hills(-200, 1300, DECK2 - 10))
    # far palm trees behind pool
    for (x, s) in ((1000, 1.0), (120, 0.85)):
        o.append(palm(x, DECK2 - 6, s, t))
    return o


def palm(x, y, s, t):
    sw = 3 * math.sin(t * 1.4 + x)
    o = [f'<g transform="translate({x} {y}) scale({s})">',
         f'<path d="M-14 0 Q -26 -160 {10+sw:.1f} -330 L {30+sw:.1f} -326 Q 0 -160 14 0Z" fill="#a06c43" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>']
    for k in range(5):
        o.append(f'<path d="M{10+sw:.1f} {-330+k*55:.0f} l20 6" stroke="#7a4d2e" stroke-width="5"/>')
    for a in (-160, -120, -60, -20, 20, -90):
        r = math.radians(a + sw * 2)
        ex, ey = 10 + sw + 170 * math.cos(r), -330 + 120 * math.sin(r) + 40
        o.append(f'<path d="M{10+sw:.1f} -330 Q {10+sw+90*math.cos(r):.1f} {-380+70*math.sin(r):.1f} {ex:.1f} {ey:.1f} Q {10+sw+70*math.cos(r):.1f} {-330+40*math.sin(r):.1f} {10+sw:.1f} -326Z" '
                 f'fill="#4fae50" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<circle cx="{4+sw:.1f}" cy="-318" r="13" fill="#7a4d2e" stroke="{OL}" stroke-width="4"/><circle cx="{22+sw:.1f}" cy="-314" r="13" fill="#7a4d2e" stroke="{OL}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def tower_svg(t):
    o = []
    # legs + cross braces (behind the pipe)
    for lx in (110, 360):
        o.append(f'<rect x="{lx-16}" y="{FLOOR+20}" width="32" height="{DECK2-FLOOR-20:.0f}" fill="#e2e8f0" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="{lx-6}" y="{FLOOR+20}" width="8" height="{DECK2-FLOOR-20:.0f}" fill="#ffffff" opacity="0.7"/>')
    y = FLOOR + 60
    while y < DECK2 - 200:
        o.append(f'<path d="M110 {y:.0f} L360 {y+260:.0f} M360 {y:.0f} L110 {y+260:.0f}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M110 {y:.0f} L360 {y+260:.0f} M360 {y:.0f} L110 {y+260:.0f}" stroke="#ff5a4a" stroke-width="8" stroke-linecap="round"/>'
                 f'<rect x="96" y="{y-8:.0f}" width="278" height="16" rx="6" fill="#e2e8f0" stroke="{OL}" stroke-width="5"/>')
        y += 260
    # diagonal cantilever braces under the deck
    o.append(f'<path d="M360 {FLOOR+330:.0f} L800 {FLOOR+30:.0f}" stroke="{OL}" stroke-width="30" stroke-linecap="round"/>'
             f'<path d="M360 {FLOOR+330:.0f} L800 {FLOOR+30:.0f}" stroke="#e2e8f0" stroke-width="18" stroke-linecap="round"/>')
    return "".join(o)


def railing_svg():
    o = []
    top = FLOOR - 175
    for px in range(60, 860, 100):
        o.append(f'<rect x="{px-7}" y="{top}" width="14" height="{FLOOR-top:.0f}" fill="#5a8fd8" stroke="{OL}" stroke-width="5"/>')
    for yy in (top, top + 80):
        o.append(f'<rect x="40" y="{yy-9:.0f}" width="830" height="18" rx="9" fill="#5a8fd8" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="50" y="{yy-5:.0f}" width="810" height="5" rx="2" fill="#a8d0ff"/>')
    return "".join(o)


def deck_svg():
    o = [f'<rect x="30" y="{FLOOR:.0f}" width="{XO-20:.0f}" height="40" fill="#cfd8e3" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="30" y="{FLOOR+26:.0f}" width="{XO-20:.0f}" height="14" fill="#ffcf3a" stroke="{OL}" stroke-width="5"/>']
    for k in range(9):
        o.append(f'<path d="M{50+k*96} {FLOOR+26:.0f} l40 14" stroke="{OL}" stroke-width="9"/>')
    # wet puddle near the mouth
    o.append(f'<ellipse cx="{XO-120:.0f}" cy="{FLOOR+4:.0f}" rx="110" ry="9" fill="#9fe2ff" opacity="0.8"/>')
    return "".join(o)


def rack_svg(t, n_hang):
    o = []
    for px in (378, 632):
        o.append(f'<rect x="{px-10}" y="{RACK_Y-20:.0f}" width="20" height="{FLOOR-RACK_Y+20:.0f}" fill="#e8a24a" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="360" y="{RACK_Y-14:.0f}" width="290" height="28" rx="10" fill="#e8a24a" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="372" y="{RACK_Y-8:.0f}" width="266" height="6" rx="3" fill="#ffd08a"/>')
    # empty peg icons on the bar (tube-shaped markers), only one is filled
    for px in (425, 465, PEG, 545, 585):
        o.append(f'<circle cx="{px}" cy="{RACK_Y:.0f}" r="10" fill="#bfc6d2" stroke="{OL}" stroke-width="4"/><circle cx="{px-3}" cy="{RACK_Y-3:.0f}" r="3" fill="#fff"/>')
    return "".join(o)


def pool_svg(t):
    o = []
    # pool deck (left)
    o.append(f'<rect x="-400" y="{DECK2:.0f}" width="{780+400:.0f}" height="700" fill="#e9dcc4" stroke="{OL}" stroke-width="6"/>')
    for k in range(-4, 4):
        o.append(f'<path d="M{k*100:.0f} {DECK2:.0f} v700" stroke="#cdbb9c" stroke-width="4"/>')
    o.append(f'<rect x="-400" y="{DECK2:.0f}" width="{780+400:.0f}" height="18" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    # pool body
    o.append(f'<rect x="380" y="{WL-40:.0f}" width="1300" height="620" fill="#7ad4f5"/>')
    # pool floor (cross-section) + lane line + ladder + little sunken things
    o.append(f'<rect x="380" y="3330" width="1300" height="320" fill="#5bb7e0" stroke="{OL}" stroke-width="6"/>')
    for k in range(13):
        o.append(f'<path d="M{380+k*100} 3330 v320" stroke="#3a96c4" stroke-width="4"/>')
    o.append('<rect x="560" y="3300" width="520" height="22" rx="8" fill="#1f5f9a" opacity="0.7"/>')
    o.append(f'<path d="M400 {DECK2-70:.0f} V3200 M450 {DECK2-70:.0f} V3200" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M400 {DECK2-70:.0f} V3200 M450 {DECK2-70:.0f} V3200" stroke="#e2e8f0" stroke-width="8" stroke-linecap="round"/>')
    for yy in (3050, 3110, 3170):
        o.append(f'<path d="M400 {yy} H450" stroke="{OL}" stroke-width="12"/><path d="M400 {yy} H450" stroke="#e2e8f0" stroke-width="6"/>')
    o.append(f'<ellipse cx="900" cy="3318" rx="34" ry="10" fill="#c9a23a" stroke="{OL}" stroke-width="4"/><circle cx="740" cy="3316" r="12" fill="#ffd23c" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M380 {DECK2:.0f} V3650" stroke="{OL}" stroke-width="8"/>')
    return "".join(o)


def water_front(t):
    pts = []
    for k in range(0, 57):
        x = 380 + k * 22
        y = WL + 6 * math.sin(x / 50 + t * 4) + 3 * math.sin(x / 23 - t * 6)
        pts.append(f"{x:.0f},{y:.1f}")
    surf = " ".join(pts)
    return (f'<polygon points="380,3330 {surf} 1640,3330" fill="url(#poolG)" opacity="0.5"/>'
            f'<polyline points="{surf}" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity="0.85"/>'
            f'<polyline points="{surf}" fill="none" stroke="#2b86cf" stroke-width="3" opacity="0.6" transform="translate(0 10)"/>'
            + "".join(f'<path d="M{480+k*170+20*math.sin(t+k):.0f} {3080+k*37%160:.0f} q40 -14 80 0" fill="none" stroke="#c8f2ff" stroke-width="6" opacity="0.5"/>' for k in range(6)))


def splash(x, y, t0, t, n=12, spread=200, up=260, s=1.0):
    k = t - t0
    if k < 0 or k > 0.9:
        return ""
    o = []
    rr = random.Random(int(x * 7 + t0 * 13))
    for i in range(n):
        a = math.radians(rr.uniform(-160, -20))
        v = rr.uniform(0.5, 1.0)
        dx = math.cos(a) * spread * v * k / 0.9
        dy = -up * v * (k / 0.45) + up * v * (k / 0.45) ** 2 * 0.9
        r = rr.uniform(9, 18) * s * (1 - 0.6 * k / 0.9)
        o.append(f'<circle cx="{x+dx:.1f}" cy="{y+dy:.1f}" r="{r:.1f}" fill="#bff0ff" stroke="#2b86cf" stroke-width="4"/>')
    # crown
    q = k / 0.9
    if q < 0.7:
        w = 80 * s * (0.5 + q)
        hgt = 110 * s * math.sin(q / 0.7 * math.pi)
        o.append(f'<path d="M{x-w:.1f} {y:.1f} Q {x-w*0.7:.1f} {y-hgt:.1f} {x-w*0.4:.1f} {y-hgt*0.5:.1f} Q {x-w*0.2:.1f} {y-hgt*1.2:.1f} {x:.1f} {y-hgt*0.6:.1f} '
                 f'Q {x+w*0.2:.1f} {y-hgt*1.2:.1f} {x+w*0.4:.1f} {y-hgt*0.5:.1f} Q {x+w*0.7:.1f} {y-hgt:.1f} {x+w:.1f} {y:.1f}Z" fill="#bff0ff" stroke="#2b86cf" stroke-width="5" opacity="0.95"/>')
    return "".join(o)


def fountain(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    h = 160 * math.sin(p * math.pi)
    return (f'<path d="M{x-8:.0f} {y:.0f} Q {x-30:.0f} {y-h:.0f} {x-70:.0f} {y-h*0.6:.0f} M{x+8:.0f} {y:.0f} Q {x+30:.0f} {y-h:.0f} {x+70:.0f} {y-h*0.6:.0f} M{x:.0f} {y:.0f} V{y-h*1.1:.0f}" '
            f'fill="none" stroke="#2b86cf" stroke-width="18" stroke-linecap="round" opacity="{1-p*0.5:.2f}"/>'
            f'<path d="M{x-8:.0f} {y:.0f} Q {x-30:.0f} {y-h:.0f} {x-70:.0f} {y-h*0.6:.0f} M{x+8:.0f} {y:.0f} Q {x+30:.0f} {y-h:.0f} {x+70:.0f} {y-h*0.6:.0f} M{x:.0f} {y:.0f} V{y-h*1.1:.0f}" '
            f'fill="none" stroke="#bff0ff" stroke-width="10" stroke-linecap="round" opacity="{1-p*0.5:.2f}"/>')


def bubbles(x, y, t, n=3):
    o = []
    for k in range(n):
        p = (t * 0.9 + k / n) % 1
        o.append(f'<circle cx="{x + 14*math.sin(p*8+k):.1f}" cy="{y - 60*p:.1f}" r="{5+4*k:.0f}" fill="none" stroke="#e8fbff" stroke-width="3" opacity="{1-p:.2f}"/>')
    return "".join(o)


def squeak_marks(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k, a in enumerate((-60, -20, 20)):
        r = math.radians(a)
        d0 = 20 + 30 * p
        o.append(f'<line x1="{x+d0*math.cos(r):.1f}" y1="{y+d0*math.sin(r):.1f}" x2="{x+(d0+30)*math.cos(r):.1f}" y2="{y+(d0+30)*math.sin(r):.1f}" '
                 f'stroke="#fff" stroke-width="7" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


def x_peg_hint():
    return ""


# ---------------------------------------------------------------- camera
CAM = [(0.0, (515, 1045, 1.28)), (0.8, (515, 1050, 1.40)), (2.15, (515, 1050, 1.44)), (2.35, (470, 1055, 1.40)),
       (2.8, (480, 1050, 1.34)), (3.3, (500, 1052, 1.30)), (3.75, (510, 1055, 1.30)), (4.3, (600, 1055, 1.34)), (4.75, (640, 1055, 1.36)),
       (5.3, (600, 1005, 1.30)), (5.9, (480, 1045, 1.34)), (6.4, (440, 1050, 1.36)), (7.1, (640, 1055, 1.40)),
       (7.5, (690, 1065, 1.52)), (8.2, (690, 1065, 1.55)), (8.45, (510, 1050, 1.26)), (9.45, (560, 1050, 1.30)),
       (9.7, (640, 1050, 1.36)), (10.5, (620, 1050, 1.34)), (11.3, (690, 1055, 1.42)), (T_PAN0, (690, 1057, 1.44)),
       (T_PAN1, (600, 2860, 1.40)), (14.4, (620, 2865, 1.46)), (15.5, (620, 2850, 1.42)), (16.6, (640, 2845, 1.48)),
       (DUR, (640, 2845, 1.52))]
SHAKES = [(T_BONK, 9, 0.3), (T_SPR, 8, 0.25), (T_HANG, 6, 0.2), (T_STUCK, 9, 0.3), (T_HIT, 15, 0.4),
          (T_TLAND, 5, 0.2), (T_NSPLAT, 9, 0.3), (T_GPLUNGE, 10, 0.3), (T_NBONK, 10, 0.3)]


def camera(t):
    c = kv(t, CAM)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return c[0] + amp * math.sin(t * 93), c[1] + amp * math.cos(t * 79), c[2]


EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.28"/></radialGradient>'
              '<linearGradient id="skyT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f93ea"/><stop offset="0.45" stop-color="#78bdf5"/><stop offset="0.75" stop-color="#cdeeff"/><stop offset="1" stop-color="#e8f8ff"/></linearGradient>'
              '<linearGradient id="poolG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3fb2ea"/><stop offset="1" stop-color="#1f6fb8"/></linearGradient>')


# ---------------------------------------------------------------- draw
def draw_g(ctx, g, t):
    s = GS
    o = grumpo(ctx, g["x"], g["y"], s, "none", g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    o += g_face5(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    return o


def draw_n(ctx, n, t):
    face = n["face"]
    o = nibbo(ctx, n["x"], n["y"], NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
    if face == "joy":
        o += bloop_face_at(n, "joy")
    else:
        o += n_face5(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], face, t, n["look"], n.get("cheek", 0.0))
    return o


def bloop_face_at(n, expr):
    s = NR / 48
    return (f'<g transform="translate({n["x"]:.1f} {n["y"]:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">'
            + bloop_face(expr, s * 1.05) +
            '<g transform="scale(2.45)"><ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/><ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/></g></g>')


def gfull(ctx, g, t):
    gh = g["hands"]
    return arms_only(g["x"], g["y"], GR * min(g["sx"], g["sy"]), gh, "#7a4ccc", 13) + draw_g(ctx, g, t) + hands_only([h for h in gh if h], GFILL, 16)


def nfull(ctx, n, t):
    nh = n["hands"]
    return arms_only(n["x"], n["y"], NR * min(n["sx"], n["sy"]), nh, "#f0a21c", 10) + draw_n(ctx, n, t) + hands_only([h for h in nh if h], NB, 13)


def clip_exit(ctx, svg):
    cid = ctx.uid("ce")
    ctx.defs.append(f'<clipPath id="{cid}"><rect x="{XE-6:.0f}" y="2000" width="2000" height="2000"/></clipPath>')
    return f'<g clip-path="url(#{cid})">{svg}</g>'


def bulges(t):
    b = []
    if T_HIT + 0.15 <= t < T_GOUT:
        s = cl((t - (T_HIT + 0.15)) / (T_GOUT - T_HIT - 0.15))
        s = 0.2 * s + 0.8 * s ** 1.6
        x, y, a = pipe_at(s)
        b.append((x, y, a, PR * 1.18))
    if T_PAN0 + 0.5 <= t < T_NOUT:
        s = cl((t - (T_PAN0 + 0.5)) / (T_NOUT - T_PAN0 - 0.5)) ** 1.3
        x, y, a = pipe_at(s)
        b.append((x, y, a, PR * 1.04))
    return b


def frame(t):
    ctx = Ctx()
    cxx, cyy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    ts = tube_state(t, g, n)
    fr = frog_state(t)
    tb, tf = tube_parts(ts)
    top_phase = t < T_PAN0 + 0.6

    L = world_back(t)
    L.append(tower_svg(t))
    L.append(pool_svg(t))
    if top_phase:
        L.append(railing_svg())
        L.append(rack_svg(t, False))
        L.append(deck_svg())
        L.append(mouth_hole())
        # shadows on the deck
        if g["vis"]:
            L.append(shadow(g["x"], FLOOR - 2, 125 * cl(1 - (GY - g["y"]) / 500), 1.0))
        if n["vis"] and n["y"] > RACK_Y + 140:
            L.append(shadow(n["x"], FLOOR - 2, 110 * cl(1 - (NY - n["y"]) / 500), 1.0))
        hold_n = ts is not None and ts["mode"] == "worn" and ts.get("who") == "n"
        hold_g = ts is not None and ts["mode"] == "worn" and ts.get("who") == "g"
        flat = ts is not None and ts["mode"] == "flat"
        # Nibbo hangs in front of the rack bar
        if flat:
            L.append(tb)
            if fr["vis"] and t >= T_FIN:
                L.append(frog(fr["x"], fr["y"], fr["s"], fr["look"], fr["blink"], fr["glasses"], fr["mouth"], fr["tongue"], fr["rot"], fr["sy"], fr["wink"]))
            L.append(tf)
        n_behind = T_HANG - 0.1 <= t < T_NLAND
        if n_behind and n["vis"]:
            L.append(nfull(ctx, n, t))
            L.append('<circle cx="585" cy="1060" r="10" fill="#bfc6d2" stroke="#221c2e" stroke-width="4"/>')
        if hold_g:
            L.append(tb)
        if g["vis"]:
            L.append(gfull(ctx, g, t))
        if hold_g:
            L.append(tf)
        if hold_n:
            L.append(tb)
        if n["vis"] and not n_behind:
            L.append(nfull(ctx, n, t))
        if hold_n:
            L.append(tf)
        if ts is not None and ts["mode"] == "front":
            L.append(tf)
            # hands over the tube while gripping
            if T_GRAB <= t < T_LET:
                L.append(hands_only([h for h in g["hands"] if h], GFILL, 16) + hands_only([h for h in n["hands"] if h], NB, 13))
            if T_SPR + 0.1 <= t < T_WEAR0 + 0.3:
                L.append(hands_only([h for h in g["hands"] if h], GFILL, 16))
    L.append(pipe_svg(bulges(t)))
    if top_phase:
        stuck = 0.0
        if T_STUCK <= t < T_HIT:
            stuck = 0.05 + 0.02 * math.sin(t * 26)
        if T_HIT <= t < T_HIT + 0.3:
            stuck = 0.08 * (1 - seg(t, T_HIT, T_HIT + 0.3))
        L.append(mouth_rim(t, stuck))
        if fr["vis"] and t < T_FIN:
            L.append(frog(fr["x"], fr["y"], fr["s"], fr["look"], fr["blink"], fr["glasses"], fr["mouth"], fr["tongue"], fr["rot"], fr["sy"], fr["wink"]))
    # ---------------- pool phase
    if t >= T_PAN0:
        L.append(exit_face())
        L.append(exit_water(t))
        if ts is not None and ts.get("pool"):
            L.append(clip_exit(ctx, tb))
            if fr["vis"]:
                L.append(clip_exit(ctx, frog(fr["x"], fr["y"], fr["s"], fr["look"], fr["blink"], fr["glasses"], fr["mouth"], fr["tongue"], fr["rot"], fr["sy"], fr["wink"])))
            L.append(clip_exit(ctx, tf))
        if g["vis"] and t >= T_GOUT:
            L.append(clip_exit(ctx, gfull(ctx, g, t)))
        if n["vis"] and t >= T_NOUT:
            L.append(clip_exit(ctx, nfull(ctx, n, t)))
        L.append(water_front(t))
        if T_TONGUE - 1.0 <= t < T_TONGUE + 0.15:
            fx_, fy_ = fly_pos(t)
            L.append(fly(fx_, fy_, t))
        elif T_TONGUE + 0.15 <= t < T_TONGUE + 0.3:
            p = seg(t, T_TONGUE + 0.15, T_TONGUE + 0.3)
            fx_, fy_ = fly_pos(T_TONGUE + 0.15)
            L.append(fly(lerp(fx_, fr["x"], p), lerp(fy_, fr["y"], p), t, 1 - 0.5 * p))

    # ---------------- FX
    FX = []
    if t < 0.6:
        FX.append(symbol(215, GY - GR - 50, "!", seg(t, 0.03, 0.6), "#ff5a3a"))
        FX.append(symbol(772, NY - NR - 50, "!", seg(t, 0.06, 0.6), "#ff5a3a"))
        FX.append(glint(PEG + 50, RACK_Y + 10, seg(t, 0.0, 0.5), 1.0))
    if T_GO <= t < T_GRAB:
        FX.append(speed_lines(g["x"] - 120, g["y"], 0, 0.8))
        FX.append(speed_lines(n["x"] + 110, n["y"], 180, 0.8))
    if T_GRAB + 0.2 <= t < T_LET:
        FX.append(sweat(g["x"] - 100, g["y"] - 80, ((t - T_GRAB) * 2.1) % 1, 0.9))
        FX.append(sweat(n["x"] + 80, n["y"] - 70, ((t - T_GRAB) * 2.3 + 0.4) % 1, 0.8))
        FX.append(squeak_marks(PEG, 1150 - 70, ((t - T_GRAB) * 2.5) % 1))
    FX.append(glint(n["x"] + 40, n["y"] - 60, seg(t, 1.9, 2.3), 0.7))
    FX.append(impact(g["x"] + 50, g["y"] - 10, seg(t, T_BONK, T_BONK + 0.3), "#fff6a8"))
    if T_BONK + 0.15 <= t < T_GUP:
        FX.append(stars_ring(g["x"], g["y"] - GR - 30, t, 80))
    FX.append(impact(n["x"], n["y"] - 60, seg(t, T_LANDT - 0.02, T_LANDT + 0.2), "#ffffff"))
    FX.append(symbol(g["x"], GY - GR - 50, "!", seg(t, T_GUP + 0.1, T_GRUN + 0.1), "#ff5a3a"))
    FX.append(heart_pop(n["x"] - 30, n["y"] - NR - 40, seg(t, T_LANDT + 0.1, T_LANDT + 0.9), 0.9))
    if T_GRUN <= t < T_GHOLD:
        FX.append(speed_lines(g["x"] - 120, g["y"], 0, 0.8))
    if T_PULL <= t < T_SPR:
        FX.append(sweat(g["x"] - 100, g["y"] - 80, ((t - T_PULL) * 2.6) % 1, 0.9))
        FX.append(squeak_marks(XO - 60, YO - 40, ((t - T_PULL) * 3) % 1))
    FX.append(impact(XO - 40, YO, seg(t, T_SPR, T_SPR + 0.25), "#ffffff"))
    if T_SPR <= t < T_SPR + 0.4:
        FX.append(speed_lines(n["x"] + 60, n["y"] + 40, -150, 0.8))
    FX.append(impact(585, RACK_Y + 10, seg(t, T_HANG - 0.02, T_HANG + 0.22), "#fff6a8"))
    if T_HANG + 0.1 <= t < T_NDROP:
        FX.append(stars_ring(585, RACK_Y + 100 - NR - 15, t, 55))
    FX.append(squeak_marks(g["x"], g["y"] + 30, seg(t, T_WEAR1 - 0.05, T_WEAR1 + 0.35)))
    FX.append(impact(XO - 10, YO - 60, seg(t, T_STUCK, T_STUCK + 0.25), "#ffffff"))
    if T_STUCK + 0.2 <= t < T_HIT:
        k = t - T_STUCK
        FX.append(sweat(g["x"] - 110, g["y"] - 80, (k * 2.2) % 1, 0.9))
        FX.append(sweat(g["x"] - 60, g["y"] - 120, (k * 2.0 + 0.5) % 1, 0.75))
        FX.append(squeak_marks(XO - 40, YO - 90, (k * 2.0) % 1))
    FX.append(symbol(n["x"] + 20, n["y"] - NR - 50, "!", seg(t, T_NSEE - 0.15, T_NSEE + 0.4), "#ff5a3a"))
    FX.append(bulb(n["x"] + 10, n["y"] - NR - 70, seg(t, 8.0, 8.6)))
    if T_CHG0 <= t < T_HIT:
        FX.append(speed_lines(n["x"] - 120, n["y"], 0, 1.0))
    FX.append(impact(n["x"] + 112, n["y"], seg(t, T_HIT, T_HIT + 0.3), "#ffffff"))
    FX.append(burst_lines(XO - 30, YO, seg(t, T_HIT, T_HIT + 0.45), 70, 220, 12, "#fff6a8", 8))
    if T_HIT <= t < T_HIT + 0.3:
        FX.append(speed_lines(XO - 30, YO, 0, 1.0 - seg(t, T_HIT, T_HIT + 0.3)))
    if T_HIT + 0.3 <= t < T_NUP:
        FX.append(stars_ring(n["x"], n["y"] - NR - 15, t, 55))
    FX.append(impact(700, FLOOR - 16, seg(t, T_TLAND - 0.02, T_TLAND + 0.2), "#ffffff"))
    FX.append(symbol(fr["x"], fr["y"] - 90, "!", seg(t, T_TLAND + 0.05, T_FJUMP + 0.1), "#5fc04a") if t < T_FJUMP else "")
    FX.append(impact(700, FLOOR - 20, seg(t, T_NSPLAT, T_NSPLAT + 0.25), "#fff6a8"))
    FX.append(symbol(n["x"], NY - NR - 40, "?", seg(t, T_NSPLAT + 0.4, T_PAN0 + 0.3), "#3a8fe0"))
    # pipe pan: speed lines along the pipe
    if T_PAN0 <= t < T_PAN1:
        p = seg(t, T_PAN0, T_PAN1)
        for k in range(6):
            yy = cyy - 500 + k * 200
            FX.append(f'<line x1="{80+k*150}" y1="{yy:.0f}" x2="{80+k*150}" y2="{yy+160:.0f}" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity="{0.5*math.sin(p*math.pi):.2f}"/>')
    FX.append(splash(600, WL, T_GOUT + 0.21, t, 8, 120, 140, 0.7))
    FX.append(splash(720, WL, T_GOUT + 0.37, t, 8, 120, 140, 0.7))
    FX.append(splash(810, WL, T_GPLUNGE, t, 16, 260, 360, 1.3))
    FX.append(fountain(800, WL - 120, seg(t, T_GSURF + 0.15, T_GSURF + 0.75)))
    FX.append(splash(530, WL, T_FLAND - 0.02, t, 6, 90, 90, 0.5))
    FX.append(impact(795, WL - 170, seg(t, T_NBONK, T_NBONK + 0.3), "#fff6a8"))
    FX.append(splash(800, WL, T_NBONK + 0.03, t, 12, 220, 200, 1.0))
    if T_NBONK + 0.2 <= t < 16.9:
        FX.append(stars_ring(n["x"], n["y"] - NR - 15, t, 60))
    if t >= T_GSURF:
        FX.append(bubbles(700, WL - 6, t, 3))
    if t >= T_NBONK + 0.6:
        FX.append(bubbles(915, WL - 6, t + 0.4, 2))
    FX.append(heart_pop(fr["x"] + 40, fr["y"] - 70, seg(t, T_WINK, T_WINK + 0.8), 0.7))
    if T_FOUT <= t < T_FLAND:
        FX.append(speed_lines(fr["x"] - 80, fr["y"], 20, 0.7))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#78bdf5"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Grumpo vs Nibbo:", "THE LAST TUBE"))


def heart_pop(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = min(1, p * 5) * s
    yy = y - 50 * p
    return (f'<g transform="translate({x:.1f} {yy:.1f}) scale({sc:.2f})" opacity="{1 - max(0, p - 0.7) / 0.3:.2f}">'
            '<path d="M0 22 C -34 0 -30 -26 -12 -26 C -4 -26 0 -18 0 -14 C 0 -18 4 -26 12 -26 C 30 -26 34 0 0 22Z" fill="#ff4a6a" stroke="#221c2e" stroke-width="5"/></g>')


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "splash_small", 0.15, 0.8)
    for tt in (0.0, 4.5, 9.0):
        sfx(tt, "stream", 0.12, 0.7)
    sfx(0.03, "alert", 0.5, 1.0); sfx(0.06, "alert", 0.4, 1.4)
    sfx(0.05, "shine", 0.4, 1.3)
    sfx(T_GO, "whoosh", 0.6, 1.0); sfx(T_GO + 0.02, "zoom", 0.3, 1.4)
    sfx(T_GO + 0.1, "footstep", 0.4, 0.8); sfx(T_GO + 0.25, "footstep", 0.35, 1.4)
    sfx(T_GRAB, "rubber_bump", 0.8, 1.0); sfx(T_GRAB + 0.02, "squeak", 0.5, 1.0)
    sfx(T_GRAB + 0.15, "stretch", 0.7, 1.0)
    sfx(T_GRAB + 0.2, "strain", 0.6, 0.9); sfx(T_GRAB + 0.25, "strain", 0.5, 1.8)
    for k in range(4):
        sfx(T_GRAB + 0.35 + k * 0.33, "squeak", 0.35, 0.8 + 0.15 * k)
    sfx(1.9, "blip", 0.35, 1.6)
    sfx(T_LET, "twang", 0.9, 1.0); sfx(T_LET + 0.02, "whoosh", 0.5, 1.3)
    sfx(T_BONK, "boing", 1.0, 0.9); sfx(T_BONK, "bonk", 0.8, 1.0)
    sfx(T_BONK + 0.03, "yelp", 0.5, 0.85)
    sfx(T_BONK + 0.4, "thud", 0.7, 0.9); sfx(T_BONK + 0.45, "tweet", 0.35, 1.5)
    sfx(T_BONK + 0.1, "laugh", 0.45, 1.9)
    sfx(T_BONK + 0.15, "rubber_bump", 0.5, 1.4); sfx(T_BONK + 0.2, "whoosh", 0.4, 1.6)
    sfx(T_LANDT, "rubber_bump", 0.7, 1.2); sfx(T_LANDT + 0.02, "squeak", 0.5, 1.4)
    sfx(T_LANDT + 0.1, "cheer", 0.3, 1.5)
    sfx(T_LANDT + 0.15, "hop", 0.4, 1.5); sfx(T_SIT - 0.05, "plop", 0.4, 1.2)
    sfx(T_GUP + 0.1, "gasp", 0.6, 0.8)
    sfx(T_GUP + 0.3, "grumble", 0.7, 0.9)
    sfx(T_WAVE + 0.05, "kiss", 0.3, 1.6)
    sfx(T_GRUN, "whoosh", 0.5, 1.0); sfx(T_GRUN + 0.1, "footstep", 0.4, 0.8); sfx(T_GRUN + 0.28, "footstep", 0.4, 0.85)
    sfx(T_GHOLD, "glove_catch", 0.5, 0.9)
    sfx(T_PUSH, "squeak_slide", 0.6, 1.2); sfx(T_PUSH + 0.05, "pipe_rush", 0.6, 1.2)
    sfx(T_PUSH + 0.1, "stretch", 0.8, 0.8)
    sfx(T_PULL, "strain", 0.8, 0.85); sfx(T_PULL + 0.2, "creak", 0.5, 1.6); sfx(T_PULL + 0.35, "stretch", 0.6, 0.7)
    sfx(T_SPR, "twang", 1.0, 0.8); sfx(T_SPR + 0.01, "sproing", 0.8, 1.0)
    sfx(T_SPR + 0.03, "yelp", 0.6, 1.8); sfx(T_SPR + 0.05, "zoom", 0.5, 1.2)
    sfx(T_SPR + 0.16, "rubber_bump", 0.7, 1.0)
    sfx(T_HANG, "clank", 0.6, 1.3); sfx(T_HANG + 0.02, "boing", 0.5, 1.5); sfx(T_HANG + 0.2, "tweet", 0.3, 1.6)
    sfx(T_SPR + 0.4, "laugh", 0.5, 0.85)
    sfx(T_WEAR0 + 0.1, "whoosh", 0.4, 1.0)
    sfx(T_WEAR1 - 0.04, "squeak", 0.8, 0.7); sfx(T_WEAR1, "rubber_bump", 0.6, 0.8)
    for k in range(3):
        sfx(T_WALK + 0.1 + k * 0.22, "squeak", 0.35, 0.9 + 0.1 * k)
        sfx(T_WALK + 0.12 + k * 0.22, "footstep", 0.35, 0.8)
    sfx(T_NDROP + 0.25, "thud", 0.6, 1.5)
    sfx(T_ENTER, "squeak_slide", 0.5, 0.8)
    sfx(T_STUCK, "thunk", 1.0, 0.8); sfx(T_STUCK + 0.01, "rubber_bump", 0.8, 0.8); sfx(T_STUCK + 0.05, "yelp", 0.5, 0.8)
    for k in range(5):
        sfx(T_STUCK + 0.35 + k * 0.24, "squeak", 0.55, 0.75 + 0.08 * (k % 3))
        sfx(T_STUCK + 0.4 + k * 0.24, "strain", 0.3, 0.9)
    sfx(T_NSEE - 0.1, "gasp", 0.4, 1.8); sfx(T_NSEE + 0.05, "laugh", 0.7, 1.9); sfx(T_NSEE + 0.3, "laugh", 0.5, 2.0)
    sfx(8.0, "ding", 0.4, 1.6)
    sfx(T_BACK0, "sneak", 0.5, 1.2)
    sfx(T_BACK1, "rev", 0.5, 1.6)
    sfx(T_CHG0, "zoom", 0.7, 1.4); sfx(T_CHG0 + 0.05, "whoosh", 0.5, 1.1)
    sfx(T_HIT, "bonk", 0.9, 1.1); sfx(T_HIT + 0.01, "cork_pop", 1.0, 0.9)
    sfx(T_HIT + 0.03, "yelp", 0.8, 0.8); sfx(T_HIT + 0.06, "pipe_rush", 0.9, 1.0)
    sfx(T_HIT + 0.1, "fall_whistle", 0.4, 1.0)
    sfx(T_HIT + 0.08, "rubber_bump", 0.6, 1.2); sfx(T_HIT + 0.12, "whoosh", 0.5, 1.4)
    sfx(T_HIT + 0.45, "thud", 0.5, 1.6); sfx(T_HIT + 0.5, "tweet", 0.3, 1.6)
    sfx(T_HIT + 0.9, "yelp", 0.25, 0.75); sfx(T_HIT + 1.6, "yelp", 0.15, 0.7)
    sfx(T_TLAND, "rubber_bump", 0.7, 1.0); sfx(T_TLAND + 0.03, "boing", 0.35, 1.3)
    sfx(T_NUP, "cheer", 0.4, 1.6)
    sfx(T_NRUN, "footstep", 0.35, 1.4); sfx(T_NRUN + 0.15, "footstep", 0.35, 1.5)
    sfx(T_NJUMP, "hop", 0.6, 1.4); sfx(T_NJUMP + 0.03, "whoosh", 0.4, 1.4)
    sfx(T_FJUMP, "ribbit", 0.7, 1.0); sfx(T_FJUMP + 0.05, "hop", 0.5, 2.0)
    sfx(T_FIN, "plop", 0.6, 1.6); sfx(T_FIN + 0.05, "cool", 0.5, 1.2)
    sfx(T_FIN + 0.08, "squeak_slide", 0.5, 1.5); sfx(T_FIN + 0.12, "pipe_rush", 0.5, 1.5)
    sfx(T_NSPLAT, "splat", 1.0, 1.0); sfx(T_NSPLAT + 0.02, "thud", 0.7, 1.3)
    sfx(T_NSPLAT + 0.45, "blip_down", 0.4, 1.0)
    # the pan down the pipe
    sfx(T_PAN0, "rumble", 0.5, 1.2); sfx(T_PAN0 + 0.05, "pipe_rush", 0.7, 0.9)
    sfx(T_PAN0 + 0.2, "yelp", 0.35, 0.8)
    sfx(T_GOUT - 0.05, "whoosh", 0.7, 0.9)
    sfx(T_GOUT + 0.2, "skip", 0.7, 0.9); sfx(T_GOUT + 0.37, "skip", 0.6, 1.0)
    sfx(T_GPLUNGE, "splash", 1.0, 0.85)
    sfx(T_GPLUNGE + 0.2, "bubbles", 0.5, 0.8)
    sfx(T_GSURF + 0.15, "spit", 0.8, 0.9); sfx(T_GSURF + 0.2, "squirt", 0.5, 0.9)
    sfx(T_FOUT, "squeak_slide", 0.5, 1.6); sfx(T_FOUT + 0.05, "whoosh", 0.4, 1.6)
    sfx(T_FLAND, "splash_small", 0.6, 1.3); sfx(T_FLAND + 0.1, "ribbit", 0.5, 1.15)
    sfx(15.2, "grumble", 0.6, 0.9)
    sfx(T_NOUT - 0.1, "yelp", 0.7, 1.8); sfx(T_NOUT, "whoosh", 0.6, 1.3)
    sfx(T_NBONK, "bonk", 1.0, 1.0); sfx(T_NBONK + 0.02, "boing", 0.6, 1.2)
    sfx(T_NBONK + 0.5, "splash", 0.8, 1.2)
    sfx(T_NBONK + 0.25, "tweet", 0.35, 1.5)
    sfx(T_TONGUE - 1.0, "buzz", 0.35, 1.3)
    sfx(T_TONGUE, "zip", 0.6, 1.6); sfx(T_TONGUE + 0.3, "gulp", 0.7, 1.4)
    sfx(T_TONGUE + 0.4, "munch", 0.4, 1.6)
    sfx(T_WINK, "blip", 0.4, 1.6); sfx(T_WINK + 0.1, "ribbit", 0.8, 1.0)
    sfx(17.6, "bubbles", 0.4, 1.0)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
