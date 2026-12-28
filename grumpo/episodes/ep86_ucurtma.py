"""Grumpo & Nibbo — Episode 86: 1 kite, 2 flyers vs a 99 MPH wind (windy hilltop, 60 fps).

1 thing, 2 people: a single kite. Structure R (outside trigger: wind gusts come again and again, each one bigger,
and whoever has the upper hand uses the gust against the other) + climbing counter WIND 0 -> 10 -> 40 -> 99 MPH.
Ending: both lose (the kite ties them to the windsock pole, snaps loose, flies off, then lands just out of reach).
  0. Tug-of-war on the kite. Grumpo yanks it away, Nibbo tumbles backwards.
  1. Gust 1 (10 MPH): the kite rises for Grumpo. Nibbo hops up and hangs on the line to pull it down.
  2. Gust 2 (40 MPH): light Nibbo is lifted up with the line. Grumpo grins and yo-yos him 3 times.
     The wind dies: Nibbo drops onto Grumpo's head, the spool pops out, Nibbo bounces off and catches it.
  3. The windsock twitches: Nibbo (prepared this time) hugs the windsock pole.
     Gust 3 (99 MPH): Nibbo flaps like a flag but holds on; heavy Grumpo plods into the gale and grabs the spool.
     The wind swirls: the kite circles the pole like a tetherball and ties them both to it. SNAP, the kite flies away.
  4. Calm. The kite glides back down and lands right in front of them, just out of reach. Both strain. Sigh.
Hook: "1 kite, 2 flyers," / "99 MPH WIND!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, hills, cloud, sun, ground_strip, tree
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




# ================================================================ EPISODE 86
FLOOR = 1780.0
GY = FLOOR - GR
NY = FLOOR - NR
POLE_X = 175.0
POLE_TOP = 1150.0
BX = 360.0                      # centre of the tied-up bundle (pole + Nibbo + Grumpo)
BANDS = (1592.0, 1652.0, 1712.0)

# ---------------------------------------------------------------- timings
T_YANK = 1.35
T_NLAND0 = 1.85
T_CARRY0, T_CARRY1 = 1.6, 2.1
T_G1 = 2.2                      # gust 1: 10 MPH
T_KUP1 = 3.2
T_NUP = 2.55
T_NSEE = 3.25
T_NHOP0, T_NGRAB = 3.6, 3.9
T_TUG0, T_TUG1 = 4.0, 4.5
T_G2 = 4.6                      # gust 2: 40 MPH
T_NTOP = 5.3
T_SMUG = 5.35
T_YO = (5.7, 6.15, 6.6)
T_CALM1 = 7.2
T_FALL = 7.32
T_BONK = 7.75
T_CATCH = 8.05
T_NLAND = 8.3
T_TW = 8.7                      # windsock twitch (warning)
T_POLE0, T_POLE1 = 8.95, 9.2
T_G3 = 9.35                     # gust 3: 99 MPH
T_GPUSH = 9.7
T_GREACH = 11.0
T_SW = 11.4                     # swirl: tetherball wrap
T_SNAP = 12.6
T_CALM2 = 13.0
T_SAG = 13.3
T_SEE = 13.85
T_KB0, T_KB1 = 13.85, 14.6      # kite glides back down
T_STR0, T_STR1 = 14.65, 15.3
T_SIGH = 15.4
DUR = 16.1

LAPS = 2.25

EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#10203a" stop-opacity="0"/><stop offset="1" stop-color="#10203a" stop-opacity="0.28"/></radialGradient>'
    '<linearGradient id="poleg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e9eef4"/><stop offset="0.6" stop-color="#c3ccd8"/><stop offset="1" stop-color="#8e99a8"/></linearGradient>'
    '<linearGradient id="concr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9b6ae"/><stop offset="1" stop-color="#8f8b82"/></linearGradient>'
)


def heart(x, y, s=1.0, op=1.0, c="#ff4a6e"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}"><path d="M0 18 C -26 0 -22 -22 -9 -22 C -3 -22 0 -16 0 -13 '
            f'C 0 -16 3 -22 9 -22 C 22 -22 26 0 0 18Z" fill="{c}" stroke="{OL}" stroke-width="4"/></g>')


def bump(t, a, b):
    p = seg(t, a, b)
    return math.sin(math.pi * p)


def kv(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(a, b, eio(seg(t, t0, t1)))
    return keys[-1][1]


def kv2(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return lerp(a[0], b[0], p), lerp(a[1], b[1], p)
    return keys[-1][1]


# ---------------------------------------------------------------- wind
def wind(t):
    """wind strength 0..1 (1 = 99 MPH)."""
    if t < T_G1:
        v = 0.0
    elif t < T_G2:
        v = 0.25 * eout(seg(t, T_G1, T_G1 + 0.25))
    elif t < T_CALM1:
        v = lerp(0.25, 0.55, eout(seg(t, T_G2, T_G2 + 0.3)))
    elif t < T_G3:
        v = 0.55 * (1 - seg(t, T_CALM1, T_CALM1 + 0.2)) + 0.16 * bump(t, T_TW, T_TW + 0.4)
    elif t < T_CALM2:
        v = eout(seg(t, T_G3, T_G3 + 0.22))
    else:
        v = 1 - eio(seg(t, T_CALM2, T_CALM2 + 0.3))
    return v * (1 + 0.07 * math.sin(t * 13) + 0.05 * math.sin(t * 29))


_WI = []
_acc = 0.0
for _k in range(int(DUR * 50) + 60):
    _WI.append(_acc)
    _acc += wind(_k / 50) / 50


def wind_int(t):
    k = max(0, min(len(_WI) - 1, int(t * 50)))
    return _WI[k]


def mph(t):
    if t < T_G1:
        return 0, 0, None
    if t < T_G2:
        return 10, 1, T_G1
    if t < T_CALM1:
        return 40, 2, T_G2
    if t < T_G3:
        return 0, 2, T_CALM1
    if t < T_CALM2:
        return 99, 3, T_G3
    return 0, 3, T_CALM2


def counter_layer(t):
    v, st, bt = mph(t)
    return counter(t, f"{v} MPH", "WIND", st, 3, y=1770, bump_t=bt)


# ---------------------------------------------------------------- motion helpers
def tugD(t):
    """kite displacement during the opening tug-of-war (+ = toward Grumpo, left)."""
    if t >= T_YANK:
        return 90 * eout(seg(t, T_YANK, T_YANK + 0.15)) - 30 * (1 - seg(t, T_YANK, T_YANK + 0.08))
    d = 18 * math.sin(t * 15) * seg(t, 0.05, 0.3)
    d -= 30 * eio(seg(t, 1.0, T_YANK))
    return d


def yo(t):
    """Nibbo yo-yo offset (0..1 down) from Grumpo's 3 yanks."""
    v = 0.0
    for t0 in T_YO:
        k = t - t0
        if 0 <= k < 0.12:
            v += k / 0.12
        elif 0.12 <= k < 0.62:
            q = k - 0.12
            v += math.exp(-q * 6) * math.cos(q * 13)
    return v


def g_yank(t):
    v = 0.0
    for t0 in T_YO:
        k = t - t0
        v += seg(k, 0, 0.09) - seg(k, 0.12, 0.34)
    return v


def orbit(t):
    """swirl: phi (rad), kite x, y, depth z (+ front)."""
    p = seg(t, T_SW, T_SNAP)
    phi = LAPS * 2 * math.pi * p ** 1.25
    R = lerp(430, 250, p)
    yc = lerp(1150, 1480, eio(p))
    return phi, BX + R * math.cos(phi), yc + 70 * math.sin(phi), math.sin(phi)


def band_times():
    out = []
    for k in range(3):
        ph = math.pi / 2 + 2 * math.pi * k
        p = (ph / (LAPS * 2 * math.pi)) ** (1 / 1.25)
        out.append(T_SW + p * (T_SNAP - T_SW))
    return out


BAND_T = band_times()


# ---------------------------------------------------------------- characters
def g_state(t):
    st = {"x": 330.0, "y": GY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "face": "push", "look": (1, -0.3), "hands": None}
    x, y = 330.0, GY
    if t < T_YANK:
        D = tugD(t)
        x = 330 - 0.55 * D
        st["rot"] = -6 - 0.25 * D
        st["face"] = "push"
        k = kite_state(t)
        st["hands"] = [kite_pt(k, -90, -24), kite_pt(k, -52, 60)]
    elif t < T_G1:
        if t < T_CARRY0:
            p = eout(seg(t, T_YANK, T_YANK + 0.22))
            x = 330 - 40 * p
            st["rot"] = -14 * bump(t, T_YANK, T_YANK + 0.3)
            st["face"] = "yelp" if t < T_YANK + 0.18 else "smug"
        else:
            x = kv(t, [(T_CARRY0, 290), (T_CARRY1, 480)])
            y = GY - hop(t, T_CARRY0, T_CARRY0 + 0.25, 16) - hop(t, T_CARRY0 + 0.25, T_CARRY1, 16)
            st["face"] = "smug"
            st["rot"] = 4 * math.sin(t * 10) * seg(t, T_CARRY0, T_CARRY1)
        st["look"] = (0.2, -1)
        k = kite_state(t)
        st["hands"] = [kite_pt(k, -48, 62), kite_pt(k, 48, 62)]
    elif t < T_G2:
        x = 480 + 5 * math.sin(t * 3)
        st["rot"] = 4 * math.sin(t * 3)
        if t < T_G1 + 0.3:
            st["face"], st["look"] = "yelp", (0.6, -1)
        elif t < T_NGRAB + 0.05:
            st["face"], st["look"] = "bliss", (1, -1)
        else:
            st["face"], st["look"] = "glare", (1, -0.4)
            st["rot"] = 8 * bump(t, T_TUG0, T_TUG1)
        st["hands"] = [(x - 112, y + 40), spool_pos(t)]
    elif t < T_CALM1:
        x = 480 + 55 * eout(seg(t, T_G2, T_G2 + 0.3))
        st["rot"] = 10 * bump(t, T_G2, T_G2 + 0.5)
        if t < T_G2 + 0.4:
            st["face"], st["look"] = "yelp", (1, -1)
        elif t < T_SMUG:
            st["face"], st["look"] = "track", (0.8, -1)
        elif t < T_YO[0] + 0.05:
            st["face"], st["look"] = "smug", (1, -1)
        else:
            st["face"] = "laugh"
            jig = g_yank(t)
            st["sy"] = 1 - 0.06 * jig
            st["sx"] = 1 + 0.04 * jig
        st["hands"] = [(x - 112, y + 40), spool_pos(t)]
    elif t < T_G3:
        x = 535
        if t < T_BONK:
            st["face"], st["look"] = "yelp", (0.6, -1)
            st["hands"] = [(x - 112, y + 40), spool_pos(t)]
        else:
            k = t - T_BONK
            sq = math.exp(-k * 5) * math.cos(k * 15)
            st["sy"] = 1 - 0.32 * sq
            st["sx"] = 1 + 0.24 * sq
            st["y"] = GY + 50 * (1 - st["sy"])
            y = st["y"]
            if t < T_BONK + 0.25:
                st["face"] = "squash"
            elif t < 8.6:
                st["face"] = "dizzy"
            else:
                st["face"], st["look"] = "glare", (-1, -0.2)
            st["hands"] = [(x - 120, y + 30 - 40 * bump(t, T_BONK, T_BONK + 0.3)), (x + 120, y + 30 - 40 * bump(t, T_BONK, T_BONK + 0.3))]
    elif t < T_SW:
        if t < T_GPUSH:
            p = eout(seg(t, T_G3, T_GPUSH))
            x = lerp(535, 600, p)
            st["rot"] = 18 * p
            y = GY - hop(t, T_G3, T_G3 + 0.3, 20)
            st["face"], st["look"] = "yelp", (-1, 0)
            st["hands"] = [(x - 110 + 20 * p, y - 70), (x + 100, y - 100)]
        else:
            p = eio(seg(t, T_GPUSH, T_GREACH))
            x = lerp(595, 545, p) + 5 * math.sin(t * 13)
            st["rot"] = -18 + 4 * math.sin(t * 12)
            y = GY - 6 * abs(math.sin(t * 6.5))
            st["face"], st["look"] = "push", (-1, 0)
            sp = n_spool_hand(t)
            if t < T_GREACH:
                q = eio(seg(t, T_GPUSH + 0.4, T_GREACH))
                h = (lerp(x - 125, sp[0] + 14, q), lerp(y - 10, sp[1] + 10, q))
            else:
                h = (sp[0] + 14, sp[1] + 10)
                st["rot"] = -10 + 6 * math.sin(t * 20)
            st["hands"] = [h, (x + 115, y + 30)]
    elif t < T_SNAP:
        p = eout(seg(t, T_SW, T_SW + 0.7))
        x = lerp(545, 452, p)
        st["sx"] = lerp(1, 0.9, p)
        st["sy"] = lerp(1, 1.04, p)
        phi = orbit(t)[0]
        st["rot"] = 6 * math.sin(phi * 2) * (1 - p * 0.5)
        st["face"] = "yelp" if t < T_SW + 0.5 else "pain"
        st["look"] = (-0.5, -0.5)
        st["hands"] = [(x - 95, y + 10)] if t < T_SW + 0.5 else None
    else:
        x = 452
        st["sx"], st["sy"] = 0.9, 1.04
        sag = 16 * eout(seg(t, T_SAG, T_SAG + 0.3))
        y = GY + sag
        st["sy"] -= 0.04 * seg(t, T_SAG, T_SAG + 0.3)
        st["sx"] += 0.03 * seg(t, T_SAG, T_SAG + 0.3)
        if t < T_SAG:
            st["face"], st["look"] = "yelp", (1, -1)
        elif t < T_SEE:
            st["face"], st["look"] = "glare", (-1, -0.2)
        elif t < T_STR0:
            k = kite_state(t)
            st["face"] = "track"
            st["look"] = (cl((k["x"] - x) / 250, -1, 1), cl((k["y"] - y) / 300, -1, 1))
        elif t < T_SIGH:
            st["face"], st["look"] = "push", (1, 0.3)
            st["rot"] = 7 * seg(t, T_STR0, T_STR0 + 0.2) + 2 * math.sin(t * 40)
        else:
            st["face"], st["look"] = "flat", (0.6, 0.3)
        if t >= T_STR0:
            q = eout(seg(t, T_STR0, T_STR0 + 0.35))
            hx = lerp(x + 118, 625, q) + 3 * math.sin(t * 45) * seg(t, T_STR0, T_STR0 + 0.3)
            hy = lerp(y + 40, 1690, q)
            if t >= T_SIGH:
                p2 = eio(seg(t, T_SIGH, T_SIGH + 0.4))
                hx, hy = lerp(hx, x + 118, p2), lerp(hy, y + 50, p2)
            st["hands"] = [(hx, hy)]
    st["x"], st["y"] = x, y
    return st


def n_center(t):
    """Nibbo's centre during the airborne parts."""
    return n_state(t)["x"], n_state(t)["y"]


def line_point(S, K, u):
    return lerp(S[0], K[0], u), lerp(S[1], K[1], u)


def n_grab_hand():
    S = spool_pos(T_NGRAB)
    K = kite_state(T_NGRAB, pulled=False)
    return line_point(S, (K["x"], K["y"] + 30), 0.6)


NGH = None


def n_hang_hand(t):
    """Nibbo's hand on the line from T_NGRAB to T_CALM1 (+ the frozen moment)."""
    global NGH
    if NGH is None:
        NGH = n_grab_hand()
    h0 = NGH
    htop = (772.0, 1168.0)
    if t < T_G2:
        jig = 14 * math.sin(t * 30) * bump(t, T_TUG0, T_TUG1)
        return h0[0], h0[1] + 30 * seg(t, T_NGRAB, T_NGRAB + 0.25) + jig
    hb = (h0[0], h0[1] + 30)
    p = eout(seg(t, T_G2, T_NTOP))
    x, y = lerp(hb[0], htop[0], p), lerp(hb[1], htop[1], p)
    x += 10 * math.sin(t * 7) * p
    y += 150 * yo(min(t, T_CALM1))
    return x, y


def n_spool_hand(t):
    """Nibbo's right hand (holding the spool) during the pole/gale phase."""
    n = n_state(t)
    return n["x"] + 92, n["y"] - 52


def n_state(t):
    st = {"x": 760.0, "y": NY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "face": "angry", "look": (-1, -0.3), "hands": None}
    x, y = 760.0, NY
    if t < T_YANK + 0.08:
        D = tugD(min(t, T_YANK))
        x = 760 - 0.55 * D
        st["rot"] = 6 - 0.3 * D
        st["face"] = "angry"
        k = kite_state(t)
        st["hands"] = [kite_pt(k, 90, -24), kite_pt(k, 52, 60)]
    elif t < T_NLAND0:
        p = seg(t, T_YANK + 0.08, T_NLAND0)
        x = lerp(760 - 0.55 * tugD(T_YANK), 860, eout(p))
        y = NY - 4 * 90 * p * (1 - p)
        st["rot"] = 300 * eout(p)
        st["face"] = "gape"
        st["hands"] = [(x - 100, y - 60), (x + 90, y - 90)]
    elif t < T_NHOP0:
        x = 860 + 14 * eout(seg(t, T_G1, T_G1 + 0.3))
        if t < T_NUP:
            a, b = squash(t, T_NLAND0, 0.3, 0.25)
            st["sx"], st["sy"] = a, b
            st["rot"] = lerp(300, 360, eout(seg(t, T_NLAND0, T_NLAND0 + 0.3))) + 8 * math.sin(t * 20) * (1 - seg(t, T_NLAND0, T_NUP))
            st["face"] = "dizzy"
        else:
            y = NY - hop(t, T_NUP, T_NUP + 0.25, 40)
            st["rot"] = 0
            if t < T_NSEE:
                st["face"], st["look"] = "angry", (-1, -0.2)
            elif t < T_NSEE + 0.2:
                st["face"], st["look"] = "wow", (-0.6, -1)
            else:
                st["face"], st["look"] = "sly", (-0.6, -1)
            st["hands"] = [(x - 95, y + 40), (x + 95, y + 40)]
    elif t < T_NGRAB:
        h = n_hang_hand(T_NGRAB)
        tgt = (h[0] + 12, h[1] + NR + 22)
        p = seg(t, T_NHOP0, T_NGRAB)
        x, y = arc_pt((874, NY), tgt, eio(p), 120)
        st["face"], st["look"] = "reach", (-0.4, -1)
        st["hands"] = [(x - 30, y - NR - 40), (x + 30, y - NR - 50)]
    elif t < T_FALL:
        h = n_hang_hand(t)
        x, y = h[0] + 12, h[1] + NR + 22
        if t < T_G2:
            st["face"], st["look"] = "angry", (-1, -0.3)
            st["rot"] = 6 * math.sin(t * 30) * bump(t, T_TUG0, T_TUG1)
        elif t < T_G2 + 0.45:
            st["face"], st["look"] = "wow", (0, -1)
        elif t < T_YO[0]:
            st["face"] = "laugh"
            st["rot"] = 8 * math.sin(t * 5)
        elif t < T_YO[2]:
            st["face"] = "pain"
        elif t < T_CALM1:
            st["face"] = "dizzy"
        else:
            st["face"], st["look"] = "gape", (0, 1)
        yy = yo(t)
        st["sy"] = 1 + 0.12 * max(0, -yy) - 0.06 * max(0, yy)
        st["hands"] = [(h[0] - 8, h[1]), (h[0] + 12, h[1] - 4)]
    elif t < T_BONK:
        p0 = n_hang_hand(T_FALL)
        a = (p0[0] + 12, p0[1] + NR + 22)
        p = seg(t, T_FALL, T_BONK)
        b = (535.0, GY - GR * 0.9 - NR + 30)
        x = lerp(a[0], b[0], eio(p))
        y = lerp(a[1], b[1], p * p)
        st["rot"] = -40 * p
        st["face"], st["look"] = "gape", (-0.5, 1)
        st["hands"] = [(x - 90, y - 90), (x + 90, y - 100)]
    elif t < T_NLAND:
        p = seg(t, T_BONK, T_NLAND)
        a = (535.0, GY - GR * 0.9 - NR + 30)
        x, y = arc_pt(a, (285, NY), p, 210)
        y = min(y, NY)
        st["rot"] = -40 - 320 * eout(p)
        if t < T_BONK + 0.1:
            st["sx"], st["sy"] = 1.2, 0.8
        st["face"] = "wow" if t < T_CATCH else "happy"
        st["look"] = (-0.6, -1)
        hy = y - 100
        st["hands"] = [(x - 95, y + 20), (x + 70, hy)] if t >= T_CATCH - 0.1 else [(x - 95, y - 40), (x + 95, y - 60)]
    elif t < T_G3:
        x = 285
        a, b = squash(t, T_NLAND, 0.3, 0.2)
        st["sx"], st["sy"] = a, b
        st["rot"] = 0
        if t < T_TW:
            st["face"], st["look"] = "tongue", (1, 0)
            st["hands"] = [(x - 95, y + 40), (x + 60, y - 115 + 8 * math.sin(t * 14))]
        elif t < T_TW + 0.25:
            st["face"], st["look"] = "wow", (-1, -1)
            st["hands"] = [(x - 95, y + 40), (x + 92, y - 40)]
        else:
            x = kv(t, [(T_POLE0, 285), (T_POLE1, 290)])
            st["face"], st["look"] = "sly", (1, -0.2)
            hl = (POLE_X + 12, 1605) if t >= T_POLE0 else (x - 95, y + 40)
            if T_POLE0 <= t < T_POLE1:
                q = eio(seg(t, T_POLE0, T_POLE1))
                hl = (lerp(x - 95, POLE_X + 12, q), lerp(y + 40, 1605, q))
            st["hands"] = [hl, (x + 92, y - 52)]
    elif t < T_SW:
        p = eout(seg(t, T_G3, T_G3 + 0.4))
        x = lerp(290, 335, p)
        y = lerp(NY, 1545, p) + 10 * math.sin(t * 17) * p
        st["sx"] = 1 + (0.14 + 0.05 * math.sin(t * 23)) * p
        st["sy"] = 1 - (0.12 + 0.04 * math.sin(t * 23 + 1)) * p
        st["rot"] = 8 * math.sin(t * 9) * p
        if t < T_G3 + 0.35:
            st["face"], st["look"] = "wow", (1, 0)
        elif t < T_GREACH:
            st["face"], st["look"] = "wink", (1, 0)
        else:
            st["face"], st["look"] = "angry", (1, 0)
        st["hands"] = [(POLE_X + 12, lerp(1605, 1575, p)), (x + 92, y - 52)]
    elif t < T_SNAP:
        p = eout(seg(t, T_SW, T_SW + 0.55))
        x = lerp(335, 286, p)
        y = lerp(1545, 1655, p)
        st["sx"] = lerp(1.14, 0.92, p)
        st["sy"] = lerp(0.88, 1.03, p)
        st["face"] = "wow" if t < T_SW + 0.4 else "spinny"
        st["rot"] = -6 * math.sin(orbit(t)[0] * 2)
        st["hands"] = [(x + 92, y - 52)] if t < T_SW + 0.4 else None
    else:
        x = 286
        st["sx"], st["sy"] = 0.92, 1.03
        sag = 16 * eout(seg(t, T_SAG, T_SAG + 0.3))
        y = 1655 + sag
        if t < T_SAG:
            st["face"], st["look"] = "gape", (1, -1)
        elif t < T_SEE:
            st["face"], st["look"] = "angry", (1, -0.2)
        elif t < T_STR0:
            k = kite_state(t)
            st["face"] = "watch"
            st["look"] = (cl((k["x"] - x) / 250, -1, 1), cl((k["y"] - y) / 300, -1, 1))
        elif t < T_SIGH:
            st["face"], st["look"] = "reach", (1, 0.4)
            st["rot"] = 6 * seg(t, T_STR0, T_STR0 + 0.2) + 2 * math.sin(t * 43)
        else:
            st["face"], st["look"] = "sulk", (1, 0.3)
    st["x"], st["y"] = x, y
    return st


# ---------------------------------------------------------------- props
def spool_pos(t):
    """where the spool is (x, y)."""
    if t < T_YANK:
        k = kite_state(t)
        bx, by = kite_pt(k, 0, 150)
        return lerp(bx, 540, 0.0), FLOOR - 26 + 0 * by
    if t < T_YANK + 0.2:
        p = seg(t, T_YANK, T_YANK + 0.2)
        k = kite_state(T_YANK + 0.2)
        tx, ty = kite_pt(k, 48, 66)
        return arc_pt((540, FLOOR - 26), (tx, ty), p, 80)
    if t < T_G1:
        k = kite_state(t)
        return kite_pt(k, 48, 66)
    if t < T_BONK:
        g_x = 480 + 5 * math.sin(t * 3) if t < T_G2 else 480 + 55 * eout(seg(t, T_G2, T_G2 + 0.3))
        if t >= T_CALM1:
            g_x = 535
        p = eout(seg(t, T_G1, T_G1 + 0.3))
        hx = lerp(kite_pt(kite_state(T_G1), 48, 66)[0], g_x + 112, p)
        hy = lerp(kite_pt(kite_state(T_G1), 48, 66)[1], GY - 108, p)
        hy += 12 * math.sin(t * 30) * bump(t, T_TUG0, T_TUG1)
        if t >= T_G2:
            hy += 90 * g_yank(t) - 20 * eout(seg(t, T_G2, T_G2 + 0.3))
            hx += 12 * eout(seg(t, T_G2, T_G2 + 0.3))
        return hx, hy
    if t < T_CATCH:
        a = spool_pos(T_BONK - 0.001)
        n = n_state(T_CATCH)
        b = (n["hands"][1][0], n["hands"][1][1])
        return arc_pt(a, b, seg(t, T_BONK, T_CATCH), 160)
    if t < T_SW:
        n = n_state(t)
        h = n["hands"][1]
        return h
    if t < T_SNAP:
        p = eout(seg(t, T_SW, T_SW + 0.5))
        a = spool_pos(T_SW - 0.001)
        return lerp(a[0], 372, p), lerp(a[1], 1742, p)
    return 372, 1742 + 10 * eout(seg(t, T_SAG, T_SAG + 0.3))


def kite_state(t, pulled=True):
    k = {"x": 540.0, "y": 1540.0, "rot": 0.0, "s": 1.0, "front": False, "tail": 0.0, "gone": False}
    if t < T_YANK:
        k["x"] = 540 - tugD(t)
        k["rot"] = 4 * math.sin(t * 9) - 0.06 * tugD(t)
        return k
    if t < T_G1:
        if t < T_CARRY0:
            p = eout(seg(t, T_YANK, T_YANK + 0.15))
            gx = 330 - 40 * eout(seg(t, T_YANK, T_YANK + 0.22))
            k["x"] = lerp(540 - tugD(T_YANK - 0.001), gx + 40, p)
            k["x"] = lerp(k["x"], gx + 40, 0)
            k["y"] = lerp(1540, 1320, p)
            k["rot"] = -10 * p
        else:
            gx = kv(t, [(T_CARRY0, 290), (T_CARRY1, 480)])
            p = eio(seg(t, T_CARRY0, T_CARRY0 + 0.4))
            k["x"] = lerp(330, gx, p) if p < 1 else gx
            k["x"] = gx + (1 - p) * 40
            k["y"] = lerp(1320, 1335, p) - hop(t, T_CARRY0, T_CARRY0 + 0.25, 16) - hop(t, T_CARRY0 + 0.25, T_CARRY1, 16)
            k["rot"] = lerp(-10, 0, p) + 3 * math.sin(t * 10)
        return k
    if t < T_CALM1:
        if t < T_KUP1:
            p = seg(t, T_G1, T_KUP1)
            k["x"] = lerp(480, 760, eout(p))
            k["y"] = lerp(1335, 1190, eout(p)) - 70 * bump(t, T_G1, T_KUP1)
            k["rot"] = lerp(0, 18, eout(p)) + 25 * bump(t, T_G1, T_G1 + 0.5)
        else:
            k["x"] = 760 + 14 * math.sin(t * 1.9)
            k["y"] = 1190 + 14 * math.sin(t * 2.6)
            k["rot"] = 18 + 6 * math.sin(t * 3.1)
        if pulled and t >= T_NGRAB:
            k["y"] += 45 * eout(seg(t, T_NGRAB, T_NGRAB + 0.3))
            k["x"] -= 15 * eout(seg(t, T_NGRAB, T_NGRAB + 0.3))
        if t >= T_G2:
            p = eout(seg(t, T_G2, T_NTOP))
            k["x"] += 40 * p
            k["y"] -= 150 * p
            k["rot"] += 10 * p + 8 * math.sin(t * 9) * p
            k["y"] += 30 * yo(t)
        k["tail"] = wind(t)
        k["s"] = lerp(1.0, 0.9, seg(t, T_G1, T_KUP1))
        return k
    if t < T_G3:
        a = kite_state(T_CALM1 - 0.001)
        p = seg(t, T_CALM1 + 0.1, 8.3)
        x = lerp(a["x"], 850, p) + 45 * math.sin(p * 3 * math.pi) * (1 - p)
        y = lerp(a["y"], 1700, p ** 1.2)
        rot = a["rot"] + (40 * math.sin(p * 3 * math.pi) * (1 - p)) + (70 - a["rot"]) * p
        if t >= 8.3:
            x, y, rot = 850, 1700, 70
            rot += 6 * bump(t, T_TW, T_TW + 0.4) * math.sin(t * 30)
            y -= 10 * bump(t, T_TW, T_TW + 0.4)
        k.update(x=x, y=y, rot=rot, tail=0.0)
        return k
    if t < T_SW:
        p = eout(seg(t, T_G3, T_G3 + 0.45))
        k["x"] = lerp(850, 790, p) + 18 * math.sin(t * 5) * p
        k["y"] = lerp(1700, 1150, p) + 22 * math.sin(t * 7) * p
        k["s"] = lerp(1.0, 0.9, p)
        k["rot"] = lerp(70, 30, p) + 12 * math.sin(t * 9) * p
        k["tail"] = 1.0 * p
        return k
    if t < T_SNAP:
        phi, x, y, z = orbit(t)
        k.update(x=x, y=y, rot=30 + 25 * math.sin(phi), s=1 + 0.15 * z, front=z > 0, tail=1.0)
        return k
    if t < T_KB0:
        phi, x0, y0, z = orbit(T_SNAP)
        p = seg(t, T_SNAP, 13.75)
        x = lerp(x0, 1260, eio(p))
        y = lerp(y0, 760, eio(p)) - 120 * bump(t, T_SNAP, 13.75)
        k.update(x=x, y=y, rot=30 + 400 * eout(p), s=lerp(1.15, 0.55, p), front=True, tail=1.0, gone=p >= 1)
        return k
    if t < T_KB1:
        p = seg(t, T_KB0, T_KB1)
        x = lerp(870, 800, p) + 70 * math.sin(p * 3 * math.pi) * (1 - p)
        y = lerp(1000, 1700, p ** 1.15)
        rot = 35 * math.sin(p * 3 * math.pi) * (1 - p) + 70 * p
        k.update(x=x, y=y, rot=rot, s=lerp(0.85, 1.0, p), front=True, tail=0.15)
        return k
    k.update(x=800, y=1700, rot=70 + 3 * bump(t, 15.0, 15.3) * math.sin(t * 40), front=True)
    return k


def kite_pt(k, lx, ly):
    a = math.radians(k["rot"])
    s = k["s"]
    return k["x"] + s * (lx * math.cos(a) - ly * math.sin(a)), k["y"] + s * (lx * math.sin(a) + ly * math.cos(a))


def kite_svg(k, t):
    if k["gone"]:
        return ""
    x, y, rot, s = k["x"], k["y"], k["rot"], k["s"]
    fl = 1 + 0.05 * math.sin(t * 40) * wind(t)
    o = [tail_svg(k, t)]
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*fl:.3f} {s:.3f})">')
    c = (0, -30)
    T_, R_, B_, L_ = (0, -125), (95, -30), (0, 150), (-95, -30)
    o.append(f'<path d="M0 -125 L95 -30 L0 150 L-95 -30Z" fill="#ffffff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    panels = [((L_, T_), "#e8463a"), ((T_, R_), "#ffc21a"), ((R_, B_), "#e8463a"), ((B_, L_), "#ffc21a")]
    for (p1, p2), col in panels:
        o.append(f'<path d="M{c[0]} {c[1]} L{p1[0]} {p1[1]} L{p2[0]} {p2[1]}Z" fill="{col}"/>')
    # shade on the right half
    o.append('<path d="M0 -30 L95 -30 L0 150Z" fill="#000" opacity="0.10"/>')
    # star emblem in the middle
    pts = []
    for i in range(10):
        a = math.radians(i * 36 - 90)
        rr = 26 if i % 2 == 0 else 11
        pts.append(f"{rr*math.cos(a):.1f},{-30 + rr*math.sin(a):.1f}")
    o.append(f'<polygon points="{" ".join(pts)}" fill="#ffffff" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    # spars
    o.append(f'<path d="M0 -125 L0 150 M-95 -30 L95 -30" stroke="#7a4a22" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M0 -125 L0 150 M-95 -30 L95 -30" stroke="#b97a3e" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'<path d="M0 -125 L95 -30 L0 150 L-95 -30Z" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append('<path d="M-12 -104 L-70 -40" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity="0.55"/>')
    o.append('</g>')
    return "".join(o)


def tail_svg(k, t):
    bx, by = kite_pt(k, 0, 150)
    w = k["tail"]
    ang = math.radians(lerp(92, 22, cl(w)))
    if k["rot"] > 60 and w < 0.1:   # lying on the grass: tail lies along the ground
        ang = math.radians(170 if k["x"] > 600 else 10)
    dx, dy = math.cos(ang), math.sin(ang)
    nx, ny = -dy, dx
    pts = []
    n = 10
    L = 300 * k["s"]
    for i in range(n + 1):
        q = i / n
        amp = (8 + 26 * q) * (0.4 + w) * k["s"]
        wig = amp * math.sin(t * (6 + 10 * w) - q * 7)
        px = bx + dx * L * q + nx * wig
        py = by + dy * L * q + ny * wig
        py = min(py, FLOOR - 8)
        pts.append((px, py))
    d = "M" + " L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in pts)
    o = [f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<path d="{d}" fill="none" stroke="#fff3d8" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>']
    for j, i in enumerate((3, 6, 9)):
        px, py = pts[i]
        col = ("#9466e0", "#ffd23c", "#3a9ae8")[j]
        a = math.degrees(math.atan2(dy, dx)) + 15 * math.sin(t * 9 + j)
        sc = k["s"]
        o.append(f'<g transform="translate({px:.1f} {py:.1f}) rotate({a+90:.1f}) scale({sc:.2f})">'
                 f'<path d="M0 0 L-24 -12 L-24 12Z M0 0 L24 -12 L24 12Z" fill="{col}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<circle r="6" fill="{col}" stroke="{OL}" stroke-width="3"/></g>')
    return "".join(o)


def spool_svg(x, y, rot=0.0, spin=0.0):
    a = spin
    spokes = "".join(f'<path d="M0 0 L{24*math.cos(a + k*2.094):.1f} {24*math.sin(a + k*2.094):.1f}" stroke="#7a4a22" stroke-width="4"/>' for k in range(3))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<rect x="-6" y="18" width="12" height="34" rx="5" fill="#c98a4a" stroke="{OL}" stroke-width="5"/>'
            f'<circle r="30" fill="#c98a4a" stroke="{OL}" stroke-width="6"/>'
            f'<circle r="21" fill="#fff3d8" stroke="#d8c8a8" stroke-width="2"/>'
            f'<path d="M-18 -8 q18 6 36 0 M-19 4 q19 6 38 0" fill="none" stroke="#e2d2b2" stroke-width="2.5"/>'
            + spokes + f'<circle r="6" fill="#7a4a22" stroke="{OL}" stroke-width="3"/></g>')


def string_svg(pts, sag=0.0, op=1.0):
    """kite string through a list of points (with a little sag on each span)."""
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for a, b in zip(pts, pts[1:]):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag
        d += f" Q {mx:.1f} {my:.1f} {b[0]:.1f} {b[1]:.1f}"
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="6.5" stroke-linecap="round" opacity="{op:.2f}"/>'
            f'<path d="{d}" fill="none" stroke="#fff3d8" stroke-width="3" stroke-linecap="round" opacity="{op:.2f}"/>')


def band_svg(y, p, t, slack=0.0):
    """one wrap of string across the front of the bundle; p = draw progress."""
    if p <= 0:
        return ""
    x0, x1 = 150.0, 565.0
    xe = lerp(x0, x1, p)
    dy = 22 + 14 * slack
    d = f"M{x0:.1f} {y-8:.1f} Q {lerp(x0, xe, 0.5):.1f} {y+dy*p:.1f} {xe:.1f} {y-6:.1f}"
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff3d8" stroke-width="3.5" stroke-linecap="round"/>')


# ---------------------------------------------------------------- world
rnd = random.Random(86)
GRASS = [(-200 + k * 58 + rnd.uniform(-14, 14), rnd.uniform(0.8, 1.25)) for k in range(30)]
LEAVES = [(rnd.uniform(0, 1), rnd.uniform(1050, 1760), rnd.uniform(0.7, 1.3), rnd.uniform(0, 6.28)) for _ in range(12)]
STREAKS = [(rnd.uniform(0, 1), rnd.uniform(950, 1780), rnd.uniform(0.7, 1.4)) for _ in range(34)]
SEEDS = [(rnd.uniform(-1, 1), rnd.uniform(0, 1), rnd.uniform(0.6, 1.4)) for _ in range(18)]
DAND = [(640.0, 0.9), (905.0, 1.0), (60.0, 0.85)]


def world_back(t):
    o = [f'<rect x="-800" y="-600" width="2700" height="2600" fill="url(#sky2)"/>']
    o.append(sun(880, 1010))
    off = 12 * t + 700 * wind_int(t)
    for (x, y, s) in ((-80, 1060, 0.9), (420, 940, 0.75), (900, 1110, 1.0), (1350, 980, 0.8)):
        xx = (x + off + 400) % 2000 - 500
        o.append(cloud(xx, y, s))
    o.append(hills(-500, 1600, 1745))
    return "".join(o)


def grass_tufts(t):
    w = wind(t)
    o = []
    for k, (x, s) in enumerate(GRASS):
        bend = 10 * math.sin(t * 2 + k) * 0.3 + 34 * w + 8 * w * math.sin(t * 15 + k)
        o.append(f'<g transform="translate({x:.1f} {FLOOR-26}) skewX({bend:.1f}) scale({s:.2f})">'
                 f'<path d="M-16 4 l6 -26 l5 20 l6 -32 l5 30 l7 -22 l3 30z" fill="#5aa947" stroke="{OL}" stroke-width="3.5" stroke-linejoin="round"/></g>')
    return "".join(o)


def dandelion(x, s, t, k):
    w = wind(t)
    bend = 12 * w + 4 * math.sin(t * 3 + k)
    top_y = FLOOR - 26 - 120 * s
    tx = x + bend * 3
    o = [f'<path d="M{x:.1f} {FLOOR-24:.1f} Q {x+bend:.1f} {FLOOR-26-60*s:.1f} {tx:.1f} {top_y:.1f}" fill="none" stroke="{OL}" stroke-width="7"/>'
         f'<path d="M{x:.1f} {FLOOR-24:.1f} Q {x+bend:.1f} {FLOOR-26-60*s:.1f} {tx:.1f} {top_y:.1f}" fill="none" stroke="#6bb44e" stroke-width="3.5"/>']
    gone = seg(t, T_G3 + 0.1 * k, T_G3 + 0.4 + 0.1 * k)
    if gone < 1:
        o.append(f'<circle cx="{tx:.1f}" cy="{top_y:.1f}" r="{30*s*(1-0.6*gone):.1f}" fill="#ffffff" stroke="#c9d6e2" stroke-width="3" opacity="{0.95*(1-gone):.2f}"/>')
    o.append(f'<circle cx="{tx:.1f}" cy="{top_y:.1f}" r="{7*s:.1f}" fill="#c8b48a" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def pole_svg(t):
    o = []
    # footing in the dirt (cut-away)
    o.append(f'<path d="M{POLE_X-48} {FLOOR+10} h96 l-10 120 h-76z" fill="url(#concr)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{POLE_X-30} {FLOOR+50} h24 M{POLE_X+8} {FLOOR+86} h20" stroke="#7d796f" stroke-width="4" stroke-linecap="round"/>')
    sway = 0.0
    if T_G3 <= t < T_CALM2:
        sway = 6 * math.sin(t * 11) * seg(t, T_G3, T_G3 + 0.4)
    o.append(f'<path d="M{POLE_X-11} {FLOOR+14} L{POLE_X-9+sway:.1f} {POLE_TOP} h18 L{POLE_X+11} {FLOOR+14}z" fill="url(#poleg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    for yy in (1300, 1460, 1620):
        o.append(f'<path d="M{POLE_X-10} {yy} h20" stroke="#8e99a8" stroke-width="3"/>')
    o.append(f'<circle cx="{POLE_X+sway:.1f}" cy="{POLE_TOP-6}" r="15" fill="#ffd23a" stroke="{OL}" stroke-width="5"/>')
    return "".join(o), sway


def windsock_svg(t, sway, part):
    """part: 'back' (when swung behind the pole) or 'front'."""
    inflate = cl(wind(t) / 0.5) ** 0.8
    yaw = 0.0          # 0 = pointing right (downwind)
    if T_SW <= t < T_SNAP + 0.3:
        yaw = orbit(min(t, T_SNAP))[0] + 0.5
    elif T_SNAP + 0.3 <= t < T_CALM2 + 0.3:
        yaw = 0.0
    behind = math.sin(yaw) < 0
    if (part == "back") != behind:
        return ""
    px, py = POLE_X + sway + 10, POLE_TOP + 30
    n = 5
    Lseg = 40
    pts = [(px, py)]
    a_prev = None
    for k in range(n):
        droop = lerp(84, 0, inflate ** (1 + 0.35 * k))
        flut = (4 + 10 * inflate) * math.sin(t * (9 + 6 * inflate) - k * 0.9) * (k + 1) / n
        a = math.radians(droop + flut)
        hx = math.cos(a) * math.cos(yaw)
        x0, y0 = pts[-1]
        pts.append((x0 + Lseg * hx, y0 + Lseg * math.sin(a)))
    o = []
    for k in range(n):
        (x0, y0), (x1, y1) = pts[k], pts[k + 1]
        r0 = lerp(30, 16, k / n) * lerp(0.55, 1, inflate)
        r1 = lerp(30, 16, (k + 1) / n) * lerp(0.55, 1, inflate)
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) + 1e-6
        nx, ny = -dy / L, dx / L
        col = "#ff7a1a" if k % 2 == 0 else "#ffffff"
        o.append(f'<path d="M{x0+nx*r0:.1f} {y0+ny*r0:.1f} L{x1+nx*r1:.1f} {y1+ny*r1:.1f} L{x1-nx*r1:.1f} {y1-ny*r1:.1f} L{x0-nx*r0:.1f} {y0-ny*r0:.1f}Z" '
                 f'fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # ring at the mouth
    (x0, y0), (x1, y1) = pts[0], pts[1]
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) + 1e-6
    r0 = 30 * lerp(0.55, 1, inflate)
    o.append(f'<line x1="{x0-dy/L*r0:.1f}" y1="{y0+dx/L*r0:.1f}" x2="{x0+dy/L*r0:.1f}" y2="{y0-dx/L*r0:.1f}" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>')
    o.append(f'<line x1="{POLE_X+sway:.1f}" y1="{py-2}" x2="{x0:.1f}" y2="{y0:.1f}" stroke="{OL}" stroke-width="6"/>')
    return "".join(o)


def underground(t):
    o = []
    for (x, y, rx, ry) in ((520, 1905, 44, 26), (880, 2010, 56, 32), (40, 2060, 36, 22), (700, 2120, 30, 18)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    # roots of the grass
    for x in (300, 640, 980):
        o.append(f'<path d="M{x} {FLOOR+16} q-14 40 6 80 q14 30 -6 60" fill="none" stroke="#6a4027" stroke-width="6" stroke-linecap="round"/>')
    # worm tunnel + worm
    o.append(f'<path d="M700 1912 q60 -30 130 0 q60 26 120 -4" fill="none" stroke="#5b3a24" stroke-width="40" stroke-linecap="round" opacity="0.55"/>')
    wig = 6 * math.sin(t * 4)
    o.append(f'<path d="M740 {1908+wig:.1f} q24 -14 48 0 q24 14 46 0" fill="none" stroke="{OL}" stroke-width="22" stroke-linecap="round"/>'
             f'<path d="M740 {1908+wig:.1f} q24 -14 48 0 q24 14 46 0" fill="none" stroke="#ff9aa8" stroke-width="14" stroke-linecap="round"/>')
    eye_closed = not (T_G3 <= t < T_CALM2)
    if eye_closed:
        o.append(f'<path d="M826 {1900+wig:.1f} q4 3 8 0" fill="none" stroke="{OL}" stroke-width="3" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="830" cy="{1900+wig:.1f}" r="4" fill="{OL}"/>')
    return "".join(o)


def streaks(t):
    w = wind(t)
    if w < 0.04:
        return ""
    o = []
    n = int(len(STREAKS) * cl(w * 1.1))
    for i, (ph, y, sp) in enumerate(STREAKS[:n]):
        L = (70 + 260 * w) * sp
        x = ((ph * 1700 + t * (900 + 2200 * w) * sp) % 1700) - 300
        yy = y + 8 * math.sin(t * 3 + i)
        if T_SW <= t < T_SNAP and i % 2 == 0:
            continue
        o.append(f'<path d="M{x:.0f} {yy:.0f} h{L:.0f}" stroke="#ffffff" stroke-width="{5 + 3*w:.1f}" stroke-linecap="round" opacity="{0.55*cl(w*1.6):.2f}"/>')
    # swirl arcs during the wrap
    if T_SW <= t < T_SNAP + 0.2:
        op = 0.7 * bump(t, T_SW, T_SNAP + 0.2)
        for k in range(3):
            a0 = t * 7 + k * 2.1
            r = 300 + 60 * k
            x0, y0 = BX + r * math.cos(a0), 1450 + 0.25 * r * math.sin(a0)
            x1, y1 = BX + r * math.cos(a0 + 1.1), 1450 + 0.25 * r * math.sin(a0 + 1.1)
            o.append(f'<path d="M{x0:.0f} {y0:.0f} A{r} {r*0.25:.0f} 0 0 1 {x1:.0f} {y1:.0f}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{op:.2f}"/>')
    return "".join(o)


def flying_leaves(t):
    if not (T_G3 <= t < T_CALM2 + 0.2):
        return ""
    o = []
    for i, (ph, y, sp, r0) in enumerate(LEAVES):
        x = ((ph * 1600 + (t - T_G3) * 1500 * sp) % 1600) - 300
        yy = y + 40 * math.sin(t * 4 + i)
        rot = r0 * 60 + t * 600 * sp
        col = ("#5aa957", "#79c46d", "#e0b040")[i % 3]
        o.append(f'<g transform="translate({x:.0f} {yy:.0f}) rotate({rot:.0f})"><path d="M-16 0 Q 0 -12 16 0 Q 0 12 -16 0Z" fill="{col}" stroke="{OL}" stroke-width="3.5"/>'
                 f'<path d="M-12 0 h22" stroke="{OL}" stroke-width="2"/></g>')
    for i, (ux, uy, sp) in enumerate(SEEDS):
        q = seg(t, T_G3 + 0.05 * (i % 6), T_G3 + 1.6 + 0.05 * (i % 6))
        if 0 < q < 1:
            src = DAND[i % 3]
            sx0, sy0 = src[0], FLOOR - 26 - 120 * src[1]
            x = sx0 + 1400 * q * sp
            yy = sy0 - 200 * q * (0.5 + uy) + 30 * math.sin(q * 20 + i)
            o.append(f'<g transform="translate({x:.0f} {yy:.0f})"><path d="M0 0 v-14 M-8 -18 L0 -14 L8 -18 M0 -14 v-6" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/></g>')
    return "".join(o)


# ---------------------------------------------------------------- character drawing
def draw_g(ctx, g, t):
    s = GS
    o = grumpo(ctx, g["x"], g["y"], s, "none", 0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    o += g_face5(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    return o


def draw_n(ctx, n, t):
    return (nibbo(ctx, n["x"], n["y"], NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
            + n_face5(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"]))


def char_svg(ctx, who, st, t):
    hs = st["hands"] or []
    if who == "g":
        return arms_only(st["x"], st["y"], GR * min(st["sx"], st["sy"]), hs, INK, 12) + draw_g(ctx, st, t) + hands_only(hs, GFILL, 16)
    return arms_only(st["x"], st["y"], NR * min(st["sx"], st["sy"]), hs, NS, 9) + draw_n(ctx, st, t) + hands_only(hs, NB, 13)


# ---------------------------------------------------------------- camera
CK = [(0.0, (545, 1440, 1.34)), (1.3, (545, 1440, 1.36)), (1.9, (520, 1420, 1.3)), (2.5, (590, 1395, 1.25)),
      (3.6, (610, 1395, 1.25)), (4.5, (620, 1380, 1.25)), (5.3, (625, 1335, 1.22)), (7.1, (610, 1340, 1.22)),
      (7.8, (520, 1420, 1.28)), (8.6, (440, 1440, 1.32)), (9.3, (470, 1430, 1.3)), (9.9, (500, 1400, 1.25)),
      (11.0, (480, 1420, 1.3)), (11.45, (470, 1400, 1.25)), (12.6, (470, 1405, 1.25)), (13.4, (430, 1470, 1.4)),
      (14.0, (540, 1440, 1.3)), (14.7, (530, 1470, 1.34)), (15.4, (520, 1480, 1.38)), (DUR, (515, 1490, 1.42))]
SHAKES = [(T_YANK, 6, 0.2), (T_NLAND0, 5, 0.2), (T_G2, 5, 0.25), (T_BONK, 14, 0.35), (T_NLAND, 4, 0.15),
          (T_G3, 12, 0.4), (T_SNAP, 9, 0.3)]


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
    if T_G3 <= t < T_CALM2:
        amp = max(amp, 3.0)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def string_pts(t, k):
    """points of the kite string from the spool to the kite (None = no string drawn here)."""
    kb = kite_pt(k, 0, 10)
    if t < T_SW:
        S = spool_pos(t)
        if T_NGRAB <= t < T_FALL:
            h = n_hang_hand(t)
            return [S, h, kb], 6
        if T_YANK <= t < T_G1:
            return [S, kb], 25
        if T_FALL <= t < 8.4:
            return [S, kb], lerp(40, 120, seg(t, T_FALL, 8.4))
        if 8.4 <= t < T_G3:
            return [S, kb], 0
        tension = wind(t)
        return [S, kb], lerp(60, 8, cl(tension * 2))
    return None, 0


def frame(t):
    ctx = Ctx()
    g = g_state(t)
    n = n_state(t)
    k = kite_state(t)
    L = [world_back(t)]
    L.append(ground_strip(-300, 1400, FLOOR))
    L.append(underground(t))
    # grass mound edge detail
    for (x, s) in DAND:
        L.append(dandelion(x, s, t, DAND.index((x, s))))
    pole, sway = pole_svg(t)
    L.append(windsock_svg(t, sway, "back"))
    L.append(pole)
    L.append(windsock_svg(t, sway, "front"))
    L.append(streaks(t))
    # shadows
    L.append(shadow(g["x"], FLOOR - 4, 125 * cl(1 - (GY - g["y"]) / 500), 1.0))
    L.append(shadow(n["x"], FLOOR - 4, 100 * cl(1 - (NY - n["y"]) / 700), 1.0))
    if k["y"] > 1500:
        L.append(shadow(k["x"], FLOOR - 4, 80, 0.6))

    L.append(grass_tufts(t))
    sp = spool_pos(t)
    pts, sag = string_pts(t, k)
    kite_layer_back = []
    kite_layer_front = []
    # kite: during the tug and while lying / carried it is in front of the characters' bodies only when held
    if t < T_G1:
        kite_layer_front.append(kite_svg(k, t))
    elif T_SW <= t < T_SNAP:
        (kite_layer_front if k["front"] else kite_layer_back).append(kite_svg(k, t))
    else:
        kite_layer_back.append(kite_svg(k, t))
    L += kite_layer_back
    if pts and not (T_SW <= t):
        L.append(string_svg(pts, sag))
    # characters (Grumpo is in front of Nibbo when they are tied together)
    order = [("n", n), ("g", g)]
    if t < T_YANK + 0.1:
        # hands on the kite: draw bodies first, kite over them, hands on top
        L.append(arms_only(g["x"], g["y"], GR, g["hands"], INK, 12) + draw_g(ctx, g, t))
        L.append(arms_only(n["x"], n["y"], NR, n["hands"], NS, 9) + draw_n(ctx, n, t))
        L += kite_layer_front
        L.append(string_svg([kite_pt(k, 0, 150), (sp[0], sp[1] - 22)], 10))
        L.append(spool_svg(sp[0], sp[1], 0, 0))
        L.append(hands_only(g["hands"], GFILL, 16) + hands_only(n["hands"], NB, 13))
        kite_layer_front = []
    else:
        if T_YANK + 0.1 <= t < T_G1:
            for who, st in order:
                L.append(char_svg(ctx, who, st, t))
            L += kite_layer_front
            L.append(hands_only(g["hands"], GFILL, 16))
            kite_layer_front = []
        else:
            # swirl string behind the bundle when the kite is behind
            if T_SW <= t < T_SNAP:
                phi, kx, ky, z = orbit(t)
                nb = sum(1 for bt in BAND_T if t >= bt)
                yb = BANDS[min(nb, 2)]
                ax = BX + 205 * math.cos(phi)
                if z <= 0:
                    L.append(string_svg([(ax, yb), kite_pt(k, 0, 10)], 0))
            for who, st in order:
                L.append(char_svg(ctx, who, st, t))
    # spool (in a hand / flying / squeezed in the bundle)
    if t >= T_YANK + 0.1:
        spin = 0.0
        if T_G1 <= t < T_KUP1 or T_G2 <= t < T_NTOP or T_G3 <= t < T_G3 + 0.5:
            spin = t * 30
        if T_SW <= t:
            L.append(spool_svg(sp[0], sp[1], 20, t * 25 if t < T_SNAP else 0))
        else:
            L.append(spool_svg(sp[0], sp[1], 0, spin))
            # the hand holding it goes on top
            if T_G1 <= t < T_BONK:
                L.append(hand(sp[0] + 2, sp[1] + 6, GFILL, 16))
            elif T_CATCH <= t < T_SW:
                L.append(hand(sp[0] + 2, sp[1] + 6, NB, 13))
                if t >= T_GREACH:
                    L.append(hand(sp[0] + 18, sp[1] + 14, GFILL, 16))
    # wrap bands
    if t >= T_SW:
        slack = seg(t, T_SAG, T_SAG + 0.3)
        for i, bt in enumerate(BAND_T):
            p = eout(seg(t, bt - 0.12, bt + 0.05))
            L.append(band_svg(BANDS[i] + 14 * slack, p, t, slack))
    if T_SW <= t < T_SNAP:
        phi, kx, ky, z = orbit(t)
        nb = sum(1 for bt in BAND_T if t >= bt)
        yb = BANDS[min(nb, 2)]
        ax = BX + 205 * math.cos(phi)
        if z > 0:
            L.append(string_svg([(ax, yb), kite_pt(k, 0, 10)], 0))
    # snapped string end
    if t >= T_SNAP:
        q = seg(t, T_SNAP, T_SNAP + 0.6)
        x0, y0 = 560, BANDS[2] - 6 + 14 * seg(t, T_SAG, T_SAG + 0.3)
        ex = x0 + lerp(120, 26, q) + 12 * math.sin(t * 30) * (1 - q)
        ey = y0 + lerp(-140, 90, eout(q))
        L.append(string_svg([(x0, y0), (ex, ey)], lerp(-20, 30, q)))
    L += kite_layer_front
    # ---- FX
    FX = []
    FX.append(sweat(g["x"] - 100, g["y"] - 90, (t * 1.7) % 1, 0.9) if t < T_YANK else "")
    FX.append(sweat(n["x"] + 80, n["y"] - 70, (t * 1.9 + 0.4) % 1, 0.8) if t < T_YANK else "")
    FX.append(burst_lines(n["x"] - 60, n["y"] - 30, seg(t, T_YANK + 0.05, T_YANK + 0.35), 30, 110, 8, "#ffffff", 6))
    if T_NLAND0 <= t < T_NUP:
        FX.append(stars_ring(n["x"], n["y"] - NR - 30, t, 60))
    FX.append(impact(n["x"], FLOOR - 10, seg(t, T_NLAND0, T_NLAND0 + 0.25), "#ffffff"))
    FX.append(symbol(n["x"], n["y"] - NR - 70, "!", seg(t, T_NSEE, T_NSEE + 0.5), "#ff5a3a"))
    if T_NTOP - 0.3 <= t < T_YO[0]:
        for i in range(3):
            q = ((t - T_NTOP + 0.3) * 1.1 + i / 3) % 1
            FX.append(heart(n["x"] - 60 + 120 * (i / 2) + 20 * math.sin(q * 6), n["y"] - NR - 30 - 120 * q, 0.6, 1 - q))
    for t0 in T_YO:
        FX.append(burst_lines(n_hang_hand(t0 + 0.12)[0], n_hang_hand(t0 + 0.12)[1] + NR, seg(t, t0 + 0.1, t0 + 0.35), 40, 120, 8, "#ffffff", 6))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "!", seg(t, T_CALM1, T_CALM1 + 0.45), "#ff5a3a"))
    FX.append(impact(535, GY - GR, seg(t, T_BONK, T_BONK + 0.3), "#fff6a8"))
    FX.append(burst_lines(535, GY - GR, seg(t, T_BONK, T_BONK + 0.4), 50, 170, 12, "#fff6a8", 8))
    if T_BONK + 0.2 <= t < 8.6:
        FX.append(stars_ring(g["x"], g["y"] - GR - 40, t, 85))
    FX.append(glint(sp[0], sp[1] - 40, seg(t, T_CATCH, T_CATCH + 0.4), 1.0))
    FX.append(symbol(n["x"] - 20, n["y"] - NR - 70, "!", seg(t, T_TW + 0.03, T_TW + 0.5), "#ff5a3a"))
    FX.append(bolt(g["x"] - 90, g["y"] - 10, n["x"] + 70, n["y"] - 10, seg(t, 8.62, 9.25), t))
    if T_GPUSH <= t < T_SW:
        FX.append(sweat(g["x"] + 70 + 60 * ((t * 2) % 1), g["y"] - 80, (t * 2.2) % 1, 1.0))
        FX.append(sweat(g["x"] + 40 + 60 * ((t * 2 + 0.5) % 1), g["y"] - 40, (t * 2.2 + 0.5) % 1, 0.8))
    FX.append(burst_lines(sp[0], sp[1], seg(t, T_GREACH, T_GREACH + 0.3), 30, 100, 8, "#ffffff", 6))
    FX.append(burst_lines(560, BANDS[2], seg(t, T_SNAP, T_SNAP + 0.35), 30, 130, 10, "#fff6a8", 7))
    FX.append(impact(560, BANDS[2] - 10, seg(t, T_SNAP, T_SNAP + 0.25), "#fff6a8"))
    FX.append(symbol(g["x"] + 20, g["y"] - GR - 60, "!", seg(t, T_SEE, T_SEE + 0.5), "#ff5a3a"))
    FX.append(symbol(n["x"] - 10, n["y"] - NR - 60, "!", seg(t, T_SEE + 0.05, T_SEE + 0.55), "#ff5a3a"))
    if T_STR0 + 0.1 <= t < T_SIGH:
        FX.append(sweat(g["x"] + 90, g["y"] - 70, ((t - T_STR0) * 2.4) % 1, 0.9))
        FX.append(sweat(n["x"] - 60, n["y"] - 60, ((t - T_STR0) * 2.6 + 0.3) % 1, 0.75))
    FX.append(puff_lines(g["x"] + 20, g["y"] + 75, seg(t, T_SIGH, T_SIGH + 0.45), 70))
    FX.append(puff_lines(n["x"] + 6, n["y"] + 30, seg(t, T_SIGH + 0.05, T_SIGH + 0.5), 100))
    L += FX
    L.append(flying_leaves(t))

    cxx, cyy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#7a4d2e"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "1 kite, 2 flyers,", "99 MPH WIND!"), counter_layer(t))


# ---------------------------------------------------------------- sound
def build_sfx():
    # hilltop ambience: birds + light breeze
    for tt in (0.4, 3.0, 6.3, 9.0, 14.2):
        sfx(tt, "tweet", 0.18, 1.3)
    # 0: tug-of-war
    sfx(0.0, "strain", 0.6, 1.0); sfx(0.02, "stretch", 0.6, 1.3); sfx(0.05, "grumble", 0.4, 1.0)
    for k in range(4):
        sfx(0.15 + k * 0.21, "rustle", 0.35, 1.2 + 0.1 * (k % 2))
    sfx(0.6, "strain", 0.5, 1.5); sfx(1.05, "stretch", 0.5, 1.1)
    sfx(T_YANK, "whoosh", 0.8, 1.0); sfx(T_YANK + 0.02, "rustle", 0.7, 1.0); sfx(T_YANK + 0.06, "yelp", 0.6, 1.6)
    sfx(T_YANK + 0.1, "zip", 0.4, 1.3)
    sfx(T_NLAND0, "thud", 0.8, 1.3); sfx(T_NLAND0 + 0.05, "tweet", 0.4, 1.5)
    sfx(T_CARRY0, "footfall", 0.4, 1.0); sfx(T_CARRY0 + 0.25, "footfall", 0.4, 1.1); sfx(1.75, "laugh", 0.4, 0.9)
    # 1: gust 1
    sfx(T_G1, "wind", 0.9, 1.0); sfx(T_G1 + 0.05, "flap", 0.7, 0.9); sfx(T_G1 + 0.1, "whoosh", 0.6, 0.8)
    sfx(T_G1 + 0.15, "kite_flutter", 0.5, 1.1); sfx(T_G1 + 0.2, "chain_whir", 0.5, 1.6)
    sfx(T_G1 + 0.6, "ahh", 0.5, 0.9)
    sfx(T_G1 + 1.3, "wind", 0.45, 1.1)
    sfx(T_NUP, "hop", 0.5, 1.5); sfx(T_NUP + 0.25, "thud", 0.3, 1.5); sfx(T_NUP + 0.1, "grumble", 0.3, 1.8)
    sfx(T_NSEE, "ding", 0.5, 1.6)
    sfx(T_NHOP0, "hop", 0.6, 1.5); sfx(T_NGRAB, "twang", 0.8, 1.2); sfx(T_NGRAB + 0.02, "stretch", 0.5, 1.4)
    for k in range(3):
        sfx(T_TUG0 + k * 0.16, "twang", 0.5, 1.3 + 0.08 * k)
    sfx(T_TUG0 + 0.05, "grumble", 0.5, 1.0)
    # 2: gust 2 lifts Nibbo; yo-yo
    sfx(T_G2, "wind", 1.0, 0.85); sfx(T_G2 + 0.05, "whoosh", 0.8, 0.7); sfx(T_G2 + 0.1, "kite_flutter", 0.7, 1.0)
    sfx(T_G2 + 0.08, "slide_up", 0.6, 1.2); sfx(T_G2 + 0.2, "gasp", 0.5, 1.6)
    sfx(T_G2 + 1.2, "wind", 0.7, 0.9); sfx(T_G2 + 1.3, "kite_flutter", 0.5, 1.0)
    sfx(T_G2 + 0.5, "laugh", 0.5, 1.9); sfx(T_NTOP, "cheer", 0.25, 1.6)
    sfx(T_SMUG, "ding", 0.4, 0.8)
    for i, t0 in enumerate(T_YO):
        sfx(t0, "zip", 0.6, 0.8 + 0.1 * i); sfx(t0 + 0.1, "boing", 0.8, 1.0 + 0.1 * i); sfx(t0 + 0.12, "yelp", 0.45, 1.7 + 0.1 * i)
        sfx(t0 + 0.2, "laugh", 0.35, 0.9)
    sfx(T_G2 + 2.4, "wind", 0.6, 0.95)
    sfx(T_CALM1, "wind_down", 0.6, 1.0); sfx(T_CALM1 + 0.05, "gasp", 0.5, 1.7)
    sfx(T_FALL, "fall_whistle", 0.7, 1.3); sfx(T_CALM1 + 0.2, "flutter", 0.5, 1.0)
    sfx(T_BONK, "bonk", 1.0, 0.9); sfx(T_BONK + 0.01, "squish", 0.7, 0.9); sfx(T_BONK + 0.03, "boing", 0.7, 1.2)
    sfx(T_BONK + 0.06, "pop", 0.5, 1.2); sfx(T_BONK + 0.1, "whoosh", 0.4, 1.5)
    sfx(T_BONK + 0.25, "tweet", 0.5, 1.1)
    sfx(T_CATCH, "glove_catch", 0.5, 1.4); sfx(T_CATCH + 0.02, "shine", 0.5, 1.3)
    sfx(T_NLAND, "thud", 0.5, 1.5); sfx(8.3, "plop", 0.4, 1.3)
    sfx(T_NLAND + 0.1, "bleh", 0.6, 1.5)
    # 3: twitch, pole, gust 3
    sfx(T_TW, "wind", 0.35, 1.5); sfx(T_TW + 0.03, "flap", 0.4, 1.3); sfx(T_TW + 0.05, "gasp", 0.4, 1.6)
    sfx(8.62, "zap", 0.4, 1.1)
    sfx(T_POLE0 + 0.05, "footfall", 0.4, 1.5); sfx(T_POLE1, "clank", 0.5, 1.4)
    sfx(T_G3, "gale", 1.0, 1.0); sfx(T_G3 + 0.02, "whoosh", 0.9, 0.6); sfx(T_G3 + 0.1, "kite_flutter", 0.8, 0.9)
    sfx(T_G3 + 0.05, "creak", 0.5, 0.9); sfx(T_G3 + 0.12, "yelp", 0.6, 0.9); sfx(T_G3 + 0.2, "chain_whir", 0.6, 1.4)
    sfx(T_G3 + 0.5, "kite_flutter", 0.7, 0.95); sfx(T_G3 + 1.6, "kite_flutter", 0.7, 1.0)
    sfx(T_G3 + 2.6, "gale", 0.9, 0.95)
    for k in range(5):
        sfx(T_GPUSH + 0.1 + k * 0.26, "footfall", 0.5, 0.85); sfx(T_GPUSH + 0.15 + k * 0.26, "strain", 0.35, 1.0 + 0.05 * k)
    sfx(T_G3 + 0.6, "laugh", 0.35, 1.9)
    sfx(T_GREACH, "slap", 0.6, 1.1); sfx(T_GREACH + 0.05, "grumble", 0.5, 1.0); sfx(T_GREACH + 0.15, "stretch", 0.5, 1.2)
    # swirl + wrap
    sfx(T_SW, "spin_up", 0.8, 1.0); sfx(T_SW + 0.05, "whoosh", 0.6, 1.2)
    for i, bt in enumerate(BAND_T):
        sfx(bt - 0.08, "zip", 0.8, 1.0 + 0.15 * i); sfx(bt, "rub_squeak", 0.6, 1.2 + 0.1 * i); sfx(bt + 0.02, "squish", 0.4, 1.2)
    sfx(T_SW + 0.4, "yelp", 0.4, 1.5); sfx(T_SW + 0.6, "yelp", 0.4, 0.9)
    sfx(T_SNAP, "snap", 1.0, 1.0); sfx(T_SNAP + 0.02, "twang", 0.8, 0.9); sfx(T_SNAP + 0.05, "whoosh", 0.7, 1.4)
    sfx(T_SNAP + 0.2, "gasp", 0.5, 1.2); sfx(T_SNAP + 0.25, "gasp", 0.4, 1.7)
    sfx(T_CALM2, "wind_down", 0.7, 0.9)
    sfx(T_SAG, "stretch", 0.5, 0.8); sfx(T_SAG + 0.1, "squish", 0.4, 0.8)
    sfx(T_SAG + 0.2, "grumble", 0.5, 1.0)
    # 4: the kite comes back, out of reach
    sfx(T_SEE, "ding", 0.5, 1.5); sfx(T_KB0 + 0.1, "flutter", 0.5, 1.1); sfx(T_KB0 + 0.4, "flutter", 0.4, 1.2)
    sfx(T_KB1, "plop", 0.6, 1.2); sfx(T_KB1 + 0.02, "rustle", 0.5, 1.4)
    sfx(T_STR0, "strain", 0.7, 1.0); sfx(T_STR0 + 0.05, "strain", 0.6, 1.6); sfx(T_STR0 + 0.1, "stretch", 0.6, 1.0)
    sfx(T_STR0 + 0.35, "strain", 0.5, 1.2)
    sfx(15.0, "tweet", 0.35, 1.4)
    sfx(T_SIGH, "sigh", 0.9, 0.9); sfx(T_SIGH + 0.05, "sigh", 0.7, 1.4)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
