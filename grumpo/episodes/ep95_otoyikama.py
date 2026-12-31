"""Grumpo & Nibbo — Episode 95: Only 1 car wash – who goes first? (self-service car wash bay, 60 fps).

1 thing, 2 people: ONE self-service wash bay / ONE pressure wand. Nibbo's little car is already in the bay;
Grumpo's huge muddy convertible screeches up behind. Structure P (physics backfires: every spray kicks back)
+ I (the audience can see the mud is the only thing holding Grumpo's car together: a bolt pops on arrival,
a mud chunk falls off revealing a rust hole, mirror / hubcap / headlight pop off when he lands on the hood).
  0. Grumpo screeches in, hops out, points: my car, here. Nibbo sticks her tongue out, flicks her coin in
     (LED 60, counting down) and blasts a clean shiny patch on her car.
  1. Grumpo grabs the lance: tug of war, both slip, the wand flails on its hose like a snake: jet in
     Grumpo's face, spins Nibbo, sprays the ceiling (rain). Nibbo catches it and blows the nozzle like a gun.
  2. Grumpo snatches it and aims at her - Nibbo yanks the hose, the wand flips down: the jet rockets
     Grumpo up into the ceiling (BONK) and he drops onto his own car's hood (mirror + hubcap + headlight pop off).
  3. He sneaks up with the foam brush and scrubs Nibbo into a foam blob, takes the wand, aims at his car -
     the LED hits 0: pfft. He shakes it, peeks into the nozzle: one last drop in the eye.
  4. Nibbo pops out of the foam (a foam glob lands on his head), holds up one more coin. Grumpo begs.
     She flicks it in. Grumpo cheers and blasts his car at full power...
End: the prize is worthless - the mud was holding the car together: wheels roll away, the body collapses,
the steering wheel lands on his head, the lost hubcap wobbles to his feet. Nibbo giggles.
Hook: "Only 1 car wash," / "WHO GOES FIRST?" (no counter; in-scene LED timer)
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




def walk_bob(t, t0, t1, n=2, h=16):
    p = seg(t, t0, t1)
    if p <= 0 or p >= 1:
        return 0.0
    q = p * n
    f = q - int(q)
    return h * 4 * f * (1 - f)




# ---------------------------------------------------------------- extra faces (ep95)
def g_face6(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """extra Grumpo faces: beg (sparkly pleading eyes), twitch (frozen, one eye twitching), squint (drop in the eye)."""
    ink = INK
    base = "#9466e0"
    if kind not in ("beg", "twitch", "squint"):
        return g_face5(x, y, s, rot, sx, sy, kind, t, look)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    if kind == "beg":
        w = 2.5 * math.sin(t * 30)
        o.append(cover + f'<ellipse cx="-38" cy="16" rx="25" ry="29" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="25" ry="29" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-36" cy="20" r="17" fill="{ink}"/><circle cx="36" cy="20" r="17" fill="{ink}"/>'
                 '<circle cx="-42" cy="12" r="6" fill="#fff"/><circle cx="30" cy="12" r="6" fill="#fff"/><circle cx="-30" cy="26" r="3" fill="#fff"/><circle cx="42" cy="26" r="3" fill="#fff"/>'
                 f'<path d="M-72 -26 Q -50 -48 -18 -50 M72 -26 Q 50 -48 18 -50" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-16 {78+w:.1f} q16 -14 32 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-50 44 q-4 14 2 22" fill="none" stroke="#9fdcff" stroke-width="6" stroke-linecap="round" opacity="0.9"/>')
    elif kind == "twitch":
        tw = 1 if (math.sin(t * 9) > 0.75) else 0
        ry2 = 6 if tw else 26
        o.append(cover + f'<ellipse cx="-38" cy="16" rx="24" ry="28" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-38" cy="16" r="6" fill="{ink}"/>'
                 f'<ellipse cx="38" cy="16" rx="24" ry="{ry2}" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 + (f'<circle cx="38" cy="16" r="6" fill="{ink}"/>' if not tw else '') +
                 f'<path d="M-72 -40 Q -44 -54 -16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M16 {-36 + (8 if tw else 0)} Q 44 {-50 + (10 if tw else 0)} 72 {-40 + (8 if tw else 0)}" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-28 76 h56" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "squint":
        o.append(cover + f'<path d="M-58 8 l30 10 l-30 10" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<ellipse cx="38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/><circle cx="34" cy="20" r="8" fill="{ink}"/>'
                 f'<path d="M-72 -26 L -18 -14 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 80 q15 -12 30 0 t30 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 '<path d="M-44 30 q-6 16 0 26 q6 -10 0 -26z" fill="#bfefff" stroke="#3a6a8a" stroke-width="2.5"/>')
    o.append('</g>')
    return "".join(o)


# ================================================================ EPISODE 95
DUR = 25.6
STAND = 1470.0
CARY = 1385.0
GY = STAND - GR
NY = STAND - NR
CEIL = 872.0
BAY_L, BAY_R = 290.0, 1160.0
GCX = 200.0
GSC = 1.0
NCX = 890.0
NSC = 1.15
HT = (600.0, CEIL + 6)
BOXX = 740.0
SLOT = (740.0, 1074.0)
HOOK = (322.0, 1112.0)
LANCE = 128.0
PIV = (120.0, 0.0)
GCAR = ("#5a3aa8", "#3f2580", "#7c5fd0")
NCAR = ("#ffb11f", "#e0860a", "#ffd86a")
MUD, MUDD, MUDL = "#7c5434", "#5a3a20", "#9c7046"

# ---------------------------------------------------------------- times
T_ARR = 0.5
T_BOLT = 0.56
T_HOP0, T_HOP1 = 0.62, 1.0
T_CHUNK = 0.74
T_COIN0, T_COIN1 = 1.45, 1.75
T_SPRAY0, T_SPRAY1 = 1.95, 2.5
T_GRAB = 2.65
T_SLIP = 3.6
T_JHIT = 3.95
T_NHIT = 4.5
T_CATCH = 5.9
T_IDEA = 6.25
T_SNATCH = 6.6
T_NGRAB = 7.05
T_YANK = 7.25
T_FIRE = 7.3
T_CEIL = 7.7
T_HOOD = 8.15
T_NCATCH = 8.45
T_SLIDE0, T_SLIDE1 = 9.4, 9.9
T_NSPRAY0, T_NSPRAY1 = 9.0, 10.9
T_BRUSH = 10.05
T_SNEAK0, T_SNEAK1 = 10.15, 10.9
T_SCRUB0, T_SCRUB1 = 10.9, 11.9
T_NDROP = 11.4
T_TAKE = 12.1
T_TRIG = 12.85
T_ZERO = 13.0
T_SHAKE0, T_SHAKE1 = 13.2, 13.7
T_PEEK = 13.75
T_EYE = 14.1
T_POP = 14.5
T_FHAT = 14.85
T_COINUP = 14.95
T_BEG0, T_BEG1 = 15.2, 16.0
T_FLICK0, T_FLICK1 = 16.05, 16.4
T_CHEER = 16.45
T_GRAB2 = 17.05
T_BLAST0, T_BLAST1 = 17.45, 19.9
T_BUMPER = 17.8
T_PROUD = 20.0
T_CREAK = 20.35
T_BOLT2 = 20.55
T_SAG = 20.7
T_RWHEEL = 21.0
T_FWHEEL = 21.15
T_COLL = 21.3
T_WSH = 21.45
T_STEER0, T_STEER1 = 21.5, 22.1
T_HUB0, T_HUB1 = 22.8, 23.6
T_HUBSPIN1 = 24.4
T_GIG = 24.3
T_SIGH = 24.8
RATE = 60.0 / (T_ZERO - T_COIN1)


def led_value(t):
    if t < T_COIN1:
        return None
    if t < T_ZERO:
        return max(0, int(math.ceil(60 - (t - T_COIN1) * RATE)))
    if t < T_FLICK1:
        return 0
    return max(0, int(math.ceil(60 - (t - T_FLICK1) * RATE)))


# ---------------------------------------------------------------- grumpo car
BODY = "M-192 -52 L-196 -112 Q -194 -136 -166 -138 L 96 -138 Q 150 -136 186 -114 Q 202 -100 200 -70 L 198 -54 Q 196 -40 182 -40 L -178 -40 Q -192 -40 -192 -52 Z"
# mud blobs (local x, y, r) - the first one falls off at T_CHUNK
GMUD = [(-168, -106, 26), (-140, -72, 34), (-100, -112, 28), (-92, -64, 30), (-52, -96, 30), (-12, -66, 30),
        (24, -108, 26), (56, -70, 32), (92, -110, 24), (124, -66, 32), (160, -100, 26), (186, -64, 22),
        (-180, -60, 20), (-30, -124, 16), (130, -124, 14)]
GRUST = [(-170, -104, 18), (-96, -70, 20), (-44, -100, 16), (60, -72, 22), (128, -64, 18), (94, -108, 14), (-128, -110, 12)]
GHOLES = [(-168, -106, 13), (-96, -64, 12), (24, -104, 10), (124, -70, 13), (178, -66, 9), (-12, -70, 9)]


def gcar_state(t):
    x, rot, sy, wr = GCX, 0.0, 1.0, 0.0
    if t < T_ARR:
        p = eout(seg(t, 0.0, T_ARR))
        x = lerp(-300, GCX, p)
    wr = (x - GCX) / 42.0 * 57.3
    k = t - T_ARR
    if 0 <= k < 0.6:
        rot += 6 * math.exp(-k * 6) * math.sin(k * 16 + 0.4)
    k = t - T_HOP0 - 0.05
    if 0 <= k < 0.6:
        rot -= 3 * math.exp(-k * 7) * math.sin(k * 22)
    k = t - T_HOOD
    if 0 <= k < 0.8:
        sy -= 0.1 * math.exp(-k * 6) * abs(math.cos(k * 18))
        rot += 3 * math.exp(-k * 5) * math.sin(k * 20)
    if T_HOOD <= t < T_SLIDE0 + 0.3:
        rot += 1.2 * seg(t, T_HOOD, T_HOOD + 0.3) * (1 - seg(t, T_SLIDE0, T_SLIDE0 + 0.3))
    if T_BLAST0 <= t < T_BLAST1:
        rot += 0.6 * math.sin(t * 70)
    return x, rot, sy, wr


def gcar_tr(t):
    x, rot, sy, wr = gcar_state(t)
    return f'translate({x:.1f} {CARY:.1f}) scale({GSC:.3f} {GSC*sy:.3f}) rotate({rot:.2f} {PIV[0]} {PIV[1]})'


def gcar_pt(px, py, t):
    x, rot, sy, wr = gcar_state(t)
    a = math.radians(rot)
    dx, dy = px - PIV[0], py - PIV[1]
    rx = PIV[0] + dx * math.cos(a) - dy * math.sin(a)
    ry = PIV[1] + dx * math.sin(a) + dy * math.cos(a)
    return x + GSC * rx, CARY + GSC * sy * ry


def mud_blob(x, y, r, k=1.0, seed=0):
    if k <= 0.01:
        return ""
    rnd = random.Random(seed)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.3f})">']
    o.append(f'<circle r="{r}" fill="{MUD}"/>')
    for j in range(4):
        a = rnd.uniform(0, 6.28)
        d = r * rnd.uniform(0.6, 0.95)
        o.append(f'<circle cx="{d*math.cos(a):.1f}" cy="{d*math.sin(a):.1f}" r="{r*rnd.uniform(0.35,0.6):.1f}" fill="{MUD}"/>')
    o.append(f'<circle cx="{-r*0.3:.1f}" cy="{-r*0.3:.1f}" r="{r*0.28:.1f}" fill="{MUDL}" opacity="0.8"/>')
    o.append(f'<circle cx="{r*0.35:.1f}" cy="{r*0.2:.1f}" r="{r*0.2:.1f}" fill="{MUDD}" opacity="0.9"/>')
    o.append(f'<path d="M{-r*0.2:.1f} {r*0.8:.1f} v{r*0.5:.1f} a5 5 0 0 0 10 0 v{-r*0.5:.1f}z" fill="{MUD}"/>')
    o.append('</g>')
    return "".join(o)


def mud_k(t, tw):
    if tw is None or t < tw:
        return 1.0
    return 1 - seg(t, tw, tw + 0.12)


def hole_svg(x, y, r):
    pts = []
    for k in range(10):
        a = k * 0.628
        rr = r * (1.0 if k % 2 == 0 else 0.7)
        pts.append(f"{x + rr*math.cos(a):.1f},{y + rr*math.sin(a):.1f}")
    return (f'<polygon points="{" ".join(pts)}" fill="#1a1222" stroke="#b5582a" stroke-width="4" stroke-linejoin="round"/>')


def rust_svg(x, y, r):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{r*1.3:.0f}" ry="{r:.0f}" fill="#c0642c" opacity="0.9"/>'
            f'<ellipse cx="{x-r*0.4:.0f}" cy="{y+r*0.2:.0f}" rx="{r*0.5:.0f}" ry="{r*0.35:.0f}" fill="#8a3e18"/>')


def gbody_inner(ctx, t, clipid):
    col, dark, light = GCAR
    o = [f'<path d="{BODY}" fill="{col}"/>',
         f'<path d="M-188 -78 L 199 -78 L 198 -54 Q 196 -42 182 -42 L -178 -42 Q -190 -42 -190 -54 Z" fill="{dark}" opacity="0.85"/>',
         f'<path d="M-170 -126 L 100 -126" stroke="{light}" stroke-width="9" stroke-linecap="round" opacity="0.9"/>']
    for cx in (-120, 120):
        o.append(f'<path d="M{cx-58} -40 A 58 58 0 0 1 {cx+58} -40 Z" fill="#26222f" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M-12 -132 L-14 -48" stroke="{OL}" stroke-width="5" opacity="0.7"/>'
             f'<rect x="-52" y="-112" width="30" height="9" rx="4" fill="#e6e9f0" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<rect x="-202" y="-112" width="14" height="24" rx="4" fill="#ff5a4a" stroke="{OL}" stroke-width="4"/>')
    under = [rust_svg(*r) for r in GRUST] + [hole_svg(*h) for h in GHOLES]
    # crack lines (visible once washed)
    under.append(f'<path d="M-150 -90 l14 10 l-6 12 l12 8 M40 -120 l-8 14 l10 6 l-6 14 M150 -96 l-12 8 l4 12" fill="none" stroke="#2a1a22" stroke-width="3.5" stroke-linecap="round"/>')
    mud = []
    for i, (mx, my, mr) in enumerate(GMUD):
        mud.append(mud_blob(mx, my, mr, mud_k(t, GMUD_T[i]), 100 + i))
    o.append(f'<g clip-path="url(#{clipid})">{"".join(under)}{"".join(mud)}</g>')
    o.append(f'<path d="{BODY}" fill="none" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>')
    if T_PROUD - 0.1 <= t < T_SAG:
        p = seg(t, T_PROUD - 0.1, T_SAG)
        o.append(glint(60, -120, cl(p * 2.2), 0.8) + glint(-120, -96, cl(p * 2.2 - 0.5), 0.7))
    return "".join(o)


def wheel_svg(cx, wr, hub=True, r=42):
    spokes = "".join(f'<path d="M0 0 L{19*math.cos(math.radians(wr + k*72)):.1f} {19*math.sin(math.radians(wr + k*72)):.1f}" stroke="{OL}" stroke-width="4"/>' for k in range(5))
    centre = (f'<circle r="21" fill="#d9dde6" stroke="{OL}" stroke-width="4"/>{spokes}<circle r="6" fill="#8a8fa0"/>' if hub
              else f'<circle r="16" fill="#4a4656" stroke="{OL}" stroke-width="4"/><circle r="5" fill="#8a8fa0"/>')
    mudw = f'<path d="M{-r*0.9:.0f} -6 a{r*0.9:.0f} {r*0.9:.0f} 0 0 0 {r*1.8:.0f} 0" fill="none" stroke="{MUD}" stroke-width="12" opacity="0.85"/>'
    return (f'<g transform="translate({cx} -44)"><circle r="{r}" fill="#2b2935" stroke="{OL}" stroke-width="6"/>'
            f'<circle r="{r-10}" fill="none" stroke="#3d3a4a" stroke-width="5"/>{centre}{mudw}</g>')


def hubcap_svg(x, y, rot=0.0, sxk=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sxk:.3f} 1) rotate({rot:.1f})"><circle r="19" fill="#d9dde6" stroke="{OL}" stroke-width="4"/>'
            + "".join(f'<path d="M0 0 L{16*math.cos(math.radians(k*72)):.1f} {16*math.sin(math.radians(k*72)):.1f}" stroke="{OL}" stroke-width="3.5"/>' for k in range(5)) +
            '<circle r="5" fill="#8a8fa0"/><ellipse cx="-6" cy="-8" rx="6" ry="3" fill="#fff" opacity="0.7"/></g>')


def steer_svg(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<ellipse rx="34" ry="34" fill="none" stroke="{OL}" stroke-width="14"/><ellipse rx="34" ry="34" fill="none" stroke="#3a3446" stroke-width="7"/>'
            f'<path d="M-30 0 H30 M0 0 V30" stroke="{OL}" stroke-width="7"/><circle r="9" fill="#ff5a4a" stroke="{OL}" stroke-width="3"/></g>')


def headlight_svg(x, y, rot=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><ellipse rx="11" ry="16" fill="#fff6c8" stroke="{OL}" stroke-width="4"/>'
            '<ellipse cx="-2" cy="-5" rx="4" ry="6" fill="#fff"/></g>')


def mirror_svg(x, y, rot=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><path d="M0 0 L-10 -18" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
            f'<ellipse cx="-14" cy="-28" rx="16" ry="12" fill="#5a3aa8" stroke="{OL}" stroke-width="4"/><ellipse cx="-14" cy="-28" rx="10" ry="7" fill="#bfe6ff"/></g>')


def bumper_svg(x, y, rot=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><rect x="-16" y="-10" width="32" height="20" rx="8" fill="#c9ced8" stroke="{OL}" stroke-width="5"/></g>')


def nut_svg(x, y, rot=0.0, s=1.0):
    pts = " ".join(f"{11*math.cos(math.radians(k*60)):.1f},{11*math.sin(math.radians(k*60)):.1f}" for k in range(6))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})"><polygon points="{pts}" fill="#b8c2cf" stroke="{OL}" stroke-width="3.5"/>'
            f'<circle r="4" fill="{OL}"/></g>')


def gcar_svg(ctx, t, inside=""):
    """whole grumpo car (with its falling pieces) in its own transform; `inside` = svg drawn behind the body (driver)."""
    x, rot, sy, wr = gcar_state(t)
    tr = gcar_tr(t)
    cr = ctx.uid("cr")
    cf = ctx.uid("cf")
    cb = ctx.uid("cb")
    ctx.defs.append(f'<clipPath id="{cr}"><rect x="-260" y="-300" width="248" height="400"/></clipPath>'
                    f'<clipPath id="{cf}"><rect x="-12" y="-300" width="280" height="400"/></clipPath>'
                    f'<clipPath id="{cb}"><path d="{BODY}"/></clipPath>')
    # piece transforms
    pr = pf = ""
    if t >= T_SAG:
        p = eio(seg(t, T_SAG, T_COLL))
        pr = f'rotate({-2.5*p:.2f} -12 -40)'
        pf = f'rotate({3*p:.2f} -12 -40)'
    if t >= T_COLL:
        p = ein(seg(t, T_COLL, T_COLL + 0.22))
        b = 0
        k = t - T_COLL - 0.22
        if k > 0:
            b = -10 * math.exp(-k * 7) * abs(math.sin(k * 16))
        pr = f'translate({-34*p:.1f} {44*p + b:.1f}) rotate({-2.5 - 9*p:.2f} -100 -40)'
        pf = f'translate({30*p:.1f} {44*p + b:.1f}) rotate({3 + 12*p:.2f} 100 -40)'
    o = [f'<g transform="{tr}">']
    # seat back (rear half)
    o.append(f'<g transform="{pr}"><path d="M-150 -134 Q -156 -236 -104 -240 Q -56 -240 -52 -190 L -52 -134 Z" fill="{GCAR[1]}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M-136 -150 Q -138 -220 -104 -224" fill="none" stroke="{GCAR[2]}" stroke-width="7" stroke-linecap="round" opacity="0.6"/></g>')
    o.append('</g>')
    o.append(inside)
    o.append(f'<g transform="{tr}">')
    # wheels
    if t < T_RWHEEL:
        o.append(wheel_svg(-120, wr))
    else:
        p = seg(t, T_RWHEEL, T_RWHEEL + 1.1)
        dx = -980 * p
        tilt = 0
        o.append(f'<g transform="translate({dx:.1f} 0)">{wheel_svg(-120, wr + dx/42*57.3)}</g>')
    hub = t < T_HOOD + 0.05
    if t < T_FWHEEL:
        o.append(wheel_svg(120, wr, hub))
    # body halves
    inner = gbody_inner(ctx, t, cb)
    o.append(f'<g transform="{pr}"><g clip-path="url(#{cr})">{inner}</g></g>')
    o.append(f'<g transform="{pf}"><g clip-path="url(#{cf})">{inner}</g>')
    # headlight / bumper on the front half
    if t < T_HOOD + 0.07:
        o.append(headlight_svg(190, -98))
    if t < T_BUMPER:
        o.append(bumper_svg(194, -56))
    o.append(bumper_svg(-194, -56).replace('translate(-194.0', 'translate(-194.0') if False else "")
    o.append('</g>')
    o.append(f'<g transform="{pr}">' + bumper_svg(-194, -56) + '</g>')
    # windshield
    wsr = 0.0
    if t >= T_WSH:
        wsr = 92 * eout(seg(t, T_WSH, T_WSH + 0.3))
    crack = t >= T_WSH + 0.3
    o.append(f'<g transform="{pf} rotate({wsr:.1f} 88 -136)"><path d="M78 -136 L 46 -228 L 62 -228 L 98 -136 Z" fill="url(#glass)" fill-opacity="0.55" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M70 -150 L 52 -206" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.7"/>'
             + (f'<path d="M66 -180 l-8 -14 M66 -180 l12 -8 M66 -180 l4 18 M66 -180 l-10 10" stroke="{OL}" stroke-width="3"/>' if crack else '') + '</g>')
    if t < T_HOOD + 0.02:
        o.append(mirror_svg(70, -140))
    if t < T_STEER0:
        o.append(f'<g transform="{pf}"><ellipse cx="52" cy="-160" rx="9" ry="30" fill="none" stroke="{OL}" stroke-width="8" transform="rotate(-18 52 -160)"/></g>')
    o.append('</g>')
    # front wheel rolling away (world space)
    if t >= T_FWHEEL:
        p = seg(t, T_FWHEEL, T_FWHEEL + 1.35)
        wx0, wy0 = gcar_pt(120, -44, t)
        dx = 1300 * p
        bounce = -40 * abs(math.sin(p * 9)) * (1 - p) if p < 1 else 0
        o.append(f'<g transform="translate({wx0 + dx:.1f} {CARY - 44*GSC + bounce:.1f}) scale({GSC}) translate(-120 44)">{wheel_svg(120, wr + dx/38*57.3, False)}</g>')
    return "".join(o)


# ---------------------------------------------------------------- nibbo car
NBODY = "M-128 -44 Q -136 -128 -70 -146 Q 10 -162 80 -128 Q 126 -104 128 -62 Q 128 -40 110 -40 L -112 -40 Q -128 -40 -128 -44 Z"
NMUD = [(-104, -86, 30), (-76, -126, 24), (-60, -64, 28), (-20, -110, 24), (10, -66, 28), (46, -118, 20), (74, -78, 26), (108, -62, 20)]


def ncar_svg(ctx, t):
    col, dark, light = NCAR
    cb = ctx.uid("nb")
    ctx.defs.append(f'<clipPath id="{cb}"><path d="{NBODY}"/></clipPath>')
    o = [f'<g transform="translate({NCX:.1f} {CARY:.1f}) scale({NSC})">']
    # bubble windshield + seat
    o.append(f'<path d="M-96 -140 Q -104 -196 -70 -200 Q -44 -200 -42 -170 L -42 -140Z" fill="{dark}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M30 -150 Q 40 -210 70 -206 L 80 -206 Q 64 -190 62 -150Z" fill="url(#glass)" fill-opacity="0.6" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    for cx in (-74, 74):
        o.append(f'<g transform="translate({cx} -34)"><circle r="34" fill="#2b2935" stroke="{OL}" stroke-width="6"/><circle r="16" fill="#d9dde6" stroke="{OL}" stroke-width="4"/>'
                 f'<circle r="5" fill="#8a8fa0"/></g>')
    o.append(f'<path d="{NBODY}" fill="{col}"/>')
    o.append(f'<g clip-path="url(#{cb})"><path d="M-130 -72 H130 V-30 H-130Z" fill="{dark}" opacity="0.8"/>'
             f'<path d="M-96 -120 Q -40 -146 40 -136" fill="none" stroke="{light}" stroke-width="10" stroke-linecap="round" opacity="0.9"/>')
    for i, (mx, my, mr) in enumerate(NMUD):
        o.append(mud_blob(mx, my, mr, mud_k(t, NMUD_T[i]), 200 + i))
    o.append('</g>')
    for cx in (-74, 74):
        o.append(f'<path d="M{cx-44} -40 A 44 44 0 0 1 {cx+44} -40" fill="none" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="{NBODY}" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<ellipse cx="122" cy="-84" rx="8" ry="12" fill="#fff6c8" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="-136" y="-92" width="12" height="20" rx="4" fill="#ff5a4a" stroke="{OL}" stroke-width="4"/>')
    # sparkles on clean patches
    for i, (mx, my, mr) in enumerate(NMUD):
        tw = NMUD_T[i]
        if tw is not None and tw + 0.1 <= t < tw + 0.8:
            o.append(glint(mx, my, seg(t, tw + 0.1, tw + 0.8), 0.7))
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- characters
def G(x, y, face="glare", look=(1, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None)):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands), "car": False}


def N(x, y, face="happy", look=(0, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None)):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands), "foam": 0.0}


def sit(x, sy=0.82, sx=1.08):
    return x, GY + (1 - sy) * GR


GX0 = 430.0
GT = 440.0      # tug spot
GS1 = 380.0     # after slip
GHOOD = (345.0, 1127.0)
GFIN = 500.0
GAIM = 470.0
NX0 = 660.0
NS1 = 730.0
NSPR = 680.0
NFIN = 740.0


def g_state(t):
    if t < T_HOP0:
        sx_, sy_ = gcar_pt(-40, -196, t)
        g = G(sx_, sy_, "glare" if t > 0.2 else "track", (1, 0), 0)
        g["car"] = True
        return g
    if t < T_HOP1:
        p = seg(t, T_HOP0, T_HOP1)
        x0, y0 = gcar_pt(-40, -196, T_HOP0)
        x, y = arc_pt((x0, y0), (GX0, GY), eio(p), 230)
        return G(x, y, "glare", (1, 0.3), 20 * math.sin(p * math.pi), 0.95, 1.06)
    if t < 1.05:
        return G(GX0, GY + 8, "glare", (1, 0), 0, *squash(t, T_HOP1, 0.2, 0.15))
    if t < 1.55:
        # point at his car, then stab at the bay floor
        if t < 1.3:
            hp = (GX0 - 150, GY - 30)
            face, look = "glare", (-1, 0)
        else:
            k = abs(math.sin((t - 1.3) * 28))
            hp = (GX0 + 110, GY + 60 + 14 * k)
            face, look = "push", (1, 0.4)
        return G(GX0, GY, face, look, 0, hands=[hp, None])
    if t < 2.5:
        look = (1, -0.6) if t < T_COIN1 + 0.1 else (1, 0)
        face = "track" if t < 2.0 else "glare"
        return G(GX0, GY, face, look, 0)
    if t < T_GRAB:
        p = eio(seg(t, 2.5, T_GRAB))
        return G(lerp(GX0, GT, p), GY - hop(t, 2.5, T_GRAB, 20), "push", (1, 0), 6)
    if t < T_SLIP:
        k = 6 * math.sin(t * 30)
        return G(GT - 4 * math.sin(t * 15), GY, "push", (1, 0), -8, 1.03, 0.97,
                 [(GT + 92 + k, GY - 38), (GT + 60 + k, GY - 30)])
    if t < 3.85:
        p = seg(t, T_SLIP, 3.85)
        x = lerp(GT, GS1, eout(p))
        y = GY - hop(t, T_SLIP, 3.85, 40) + (1 - 0.82) * GR * p
        return G(x, y, "yelp", (0, -1), -30 * math.sin(p * math.pi), lerp(1, 1.08, p), lerp(1, 0.82, p))
    sy0 = 0.82
    yb = GY + (1 - sy0) * GR
    if t < T_JHIT:
        return G(GS1, yb, "scared", (1, -0.3), 0, 1.08, sy0)
    if t < 4.35:
        p = seg(t, T_JHIT, 4.35)
        w = 5 * math.sin(t * 50)
        return G(GS1 - 16 * eout(p) + w, yb, "squish", (0, 0), -6, 1.14, 0.78)
    if t < 5.9:
        x = GS1 - 16
        fl = 0
        if 5.15 <= t < 5.5:
            fl = 4 * math.sin(t * 40)
        return G(x + fl, yb, "wet", (1, -0.6) if t > 5.1 else (1, 0), 0, 1.08, sy0)
    if t < 6.1:
        p = seg(t, 5.9, 6.1)
        return G(GS1 - 16, lerp(yb, GY, eout(p)), "wet", (1, 0), 0, lerp(1.08, 1, p), lerp(sy0, 1, p))
    if t < T_IDEA:
        return G(GS1 - 16, GY, "glare", (1, -0.4), 0)
    if t < 6.38:
        return G(GS1 - 16, GY, "smug", (1, -0.6), 0)
    if t < T_SNATCH:
        p = seg(t, 6.38, T_SNATCH)
        x = lerp(GS1 - 16, 500, eio(p))
        return G(x, GY - hop(t, 6.38, T_SNATCH, 30), "push", (1, -0.5), 10, hands=[None, (x + 130 * p, GY - 70)])
    if t < 6.9:
        p = seg(t, T_SNATCH, 6.9)
        return G(lerp(500, GT, eio(p)), GY - hop(t, T_SNATCH, 6.9, 34), "taunt", (1, 0), -6)
    if t < T_FIRE:
        sh = 0
        return G(GT, GY, "taunt" if t < 7.15 else "smug", (1, -0.3), 0)
    # rocket up
    if t < T_CEIL:
        p = ein(seg(t, T_FIRE, T_CEIL)) * 0.7 + seg(t, T_FIRE, T_CEIL) * 0.3
        x = lerp(GT, 360, p)
        y = lerp(GY, CEIL + GR * 0.86, p)
        return G(x, y, "yelp", (0, 1), -10 * p, 0.9, 1.12)
    if t < 7.78:
        return G(360, CEIL + GR * 0.8, "squash", (0, 0), -10, 1.14, 0.8)
    if t < T_HOOD:
        p = seg(t, 7.78, T_HOOD)
        x = lerp(360, GHOOD[0], p)
        y = lerp(CEIL + GR * 0.8, GHOOD[1], ein(p))
        return G(x, y, "scared", (0, 1), -10 - 340 * p, 0.95, 1.06)
    if t < T_SLIDE0:
        _, cy = gcar_pt(150, -138, t)
        sx, sy = squash(t, T_HOOD, 0.35, 0.28)
        y = cy - GR * sy + 4
        return G(GHOOD[0], y + (1 - sy) * 0, "dizzy", (0, 0), 4 * math.sin(t * 6), sx, sy)
    if t < T_SLIDE1:
        p = seg(t, T_SLIDE0, T_SLIDE1)
        _, cy = gcar_pt(150, -138, t)
        y0 = cy - GR + 4
        x = lerp(GHOOD[0], GX0, eio(p))
        y = lerp(y0, GY, ein(p)) - 4 * 40 * p * (1 - p)
        return G(x, y, "yelp", (1, 0.5), 30 * math.sin(p * math.pi))
    if t < T_BRUSH:
        return G(GX0, GY, "glare", (1, 0), 0, *squash(t, T_SLIDE1, 0.25, 0.2))
    if t < T_SNEAK0:
        return G(GX0, GY, "smug", (-1, 0), -4, hands=[(HOOK[0] + 8, 1205), None])
    if t < T_SNEAK1:
        p = seg(t, T_SNEAK0, T_SNEAK1)
        x = lerp(GX0, 470, p)
        return G(x, GY - walk_bob(t, T_SNEAK0, T_SNEAK1, 3, 14), "susp", (1, 0), 4 * math.sin(t * 9))
    if t < T_SCRUB1:
        b = 6 * abs(math.sin(t * 24))
        return G(470, GY - b, "grin", (1, 0), 5 * math.sin(t * 24))
    if t < T_TAKE:
        p = seg(t, T_SCRUB1, T_TAKE)
        return G(470 + 20 * p, GY, "smug", (1, 0.5), 0)
    if t < 12.5:
        p = seg(t, T_TAKE, 12.5)
        return G(lerp(490, GAIM, eio(p)), GY - hop(t, T_TAKE, 12.5, 16), "smug", (-1, 0), 0)
    if t < T_TRIG:
        return G(GAIM, GY, "bliss", (-1, 0), -3)
    if t < T_ZERO:
        return G(GAIM, GY, "grin", (-1, 0), -3, 1.02, 0.98)
    if t < T_SHAKE0:
        return G(GAIM, GY, "dazed", (-1, -0.3), 0)
    if t < T_SHAKE1:
        return G(GAIM, GY - 4 * abs(math.sin(t * 30)), "glare", (-1, -0.2), 3 * math.sin(t * 30))
    if t < T_EYE:
        return G(GAIM, GY, "track", (-0.6, 0.0), 0)
    if t < 14.9:
        return G(GAIM, GY, "squint", (0, 0), -4 * seg(t, T_EYE, T_EYE + 0.2), *squash(t, T_EYE, 0.25, 0.12))
    if t < T_BEG0:
        sx, sy = squash(t, T_FHAT, 0.2, 0.1)
        return G(GAIM, GY, "dazed" if t < 15.05 else "track", (1, -0.4), 0, sx, sy)
    if t < T_BEG1:
        p = seg(t, T_BEG0, T_BEG1)
        x = lerp(GAIM, 505, eio(seg(t, T_BEG0, T_BEG0 + 0.3)))
        j = 4 * math.sin(t * 40)
        return G(x, GY - 6 * abs(math.sin(t * 12)), "beg", (1, -0.3), j * 0.5, 1.0, 1.0,
                 [(x + 12, GY + 50 + j), (x + 34, GY + 46 - j)])
    if t < T_CHEER:
        return G(505, GY, "track", (1, -1), 0)
    if t < 17.0:
        b = hop(t, T_CHEER, T_CHEER + 0.28, 60) + hop(t, T_CHEER + 0.28, 17.0, 50)
        return G(505, GY - b, "grin", (0, 0), 0, 1, 1, [(505 - 110, GY - 170 - b), (505 + 110, GY - 170 - b)])
    if t < T_BLAST0:
        p = seg(t, 17.0, T_BLAST0)
        return G(lerp(505, GFIN, eio(p)), GY, "smug", (-1, 0), 0)
    if t < T_BLAST1:
        p = seg(t, T_BLAST0, T_BLAST1)
        v = 3 * math.sin(t * 80)
        return G(GFIN + 14 * eout(seg(t, T_BLAST0, T_BLAST0 + 0.3)) + v, GY, "grin", (-1, 0), -4 + v * 0.5, 1.02, 0.98)
    x = GFIN + 14
    if t < T_CREAK:
        return G(x, GY, "bliss", (-1, 0), 0, *squash(t, T_BLAST1, 0.3, 0.08))
    if t < T_RWHEEL:
        return G(x, GY, "track", (-1, 0), 0)
    if t < T_STEER1:
        return G(x, GY, "scared", (-1, 0.2), 0)
    if t < 22.4:
        sx, sy = squash(t, T_STEER1, 0.3, 0.2)
        return G(x, GY + (1 - sy) * GR * 0.5, "dazed", (0, -1), 0, sx, sy)
    if t < T_HUB1:
        return G(x, GY, "twitch", (0, 0), 0)
    if t < T_SIGH:
        return G(x, GY, "twitch", (-0.3, 1), 0)
    p = seg(t, T_SIGH, T_SIGH + 0.5)
    return G(x, GY + 8 * p, "flat", (0, 0.5), 0, 1 + 0.04 * p, 1 - 0.06 * p)


def n_state(t):
    if t < 0.55:
        return N(NX0, NY, "wow" if t > 0.15 else "happy", (-1, 0), 0, hands=[(NX0 - 70, NY - 100), None])
    if t < 1.05:
        return N(NX0, NY, "watch", (-1, 0), 0, hands=[(NX0 - 70, NY - 100), None])
    if t < T_COIN0:
        return N(NX0, NY, "tongue", (-1, 0), 10 * math.sin((t - 1.05) * 24), hands=[(NX0 - 70, NY - 100), None])
    if t < T_COIN1 + 0.2:
        p = seg(t, T_COIN0, T_COIN0 + 0.12)
        return N(NX0, NY, "sly", (0.6, -1), 0, hands=[(lerp(NX0 - 70, NX0 + 40, p), lerp(NY - 100, NY - 150, p)), None])
    if t < T_SPRAY0:
        return N(NX0, NY, "happy", (1, -0.4), 0)
    if t < 2.5:
        return N(NX0, NY - 4 * abs(math.sin(t * 16)), "giggle", (1, 0), 0)
    if t < T_GRAB:
        return N(NX0, NY, "angry", (-1, 0), 0)
    if t < T_SLIP:
        k = 6 * math.sin(t * 30 + 1)
        return N(NX0 + 4 * math.sin(t * 15), NY, "pain", (-1, 0), 8, 1.03, 0.97)
    if t < 3.85:
        p = seg(t, T_SLIP, 3.85)
        return N(lerp(NX0, NS1, eout(p)), NY - hop(t, T_SLIP, 3.85, 40) + 0.18 * NR * p, "gape", (-1, -1), 30 * math.sin(p * math.pi), lerp(1, 1.08, p), lerp(1, 0.82, p))
    yb = NY + 0.18 * NR
    if t < T_NHIT:
        return N(NS1, yb, "gape", (-1, -1), 0, 1.08, 0.82)
    if t < 4.8:
        p = seg(t, T_NHIT, 4.8)
        return N(NS1 + 20 * eout(p), yb, "squeezed", (0, 0), 360 * eout(p), 1.08, 0.82)
    if t < 5.55:
        return N(NS1 + 20, yb, "wet", (-1, -0.5), 0, 1.08, 0.82)
    if t < T_CATCH:
        p = seg(t, 5.55, 5.75)
        return N(NS1, lerp(yb, NY, eout(p)) - hop(t, 5.6, T_CATCH, 30), "reach", (-1, -0.4), 0, lerp(1.08, 1, p), lerp(0.82, 1, p))
    if t < T_SNATCH:
        face = "blow" if 6.05 < t < 6.45 else "sly"
        return N(NS1, NY, face, (-0.6, -0.6), -4)
    if t < T_NGRAB:
        return N(NS1, NY, "gape" if t < 6.9 else "careful", (-1, 0), 0)
    if t < T_YANK:
        p = seg(t, T_NGRAB, T_YANK)
        return N(NS1, NY, "sly", (-1, -1), -6, hands=[(lerp(NS1 - 60, 620, eout(p)), lerp(NY - 60, 1112, eout(p))), None])
    if t < 7.55:
        p = seg(t, T_YANK, T_YANK + 0.1)
        return N(NS1, NY, "angry", (-1, -1), -12 * p, hands=[(lerp(620, 668, eout(p)), lerp(1112, 1050, eout(p))), None])
    if t < T_NCATCH:
        face = "gape" if t < 7.85 else "laugh"
        b = 6 * abs(math.sin(t * 20)) if face == "laugh" else 0
        return N(NS1, NY - b, face, (-1, -1), 0)
    if t < T_NSPRAY0:
        p = seg(t, T_NCATCH, T_NSPRAY0)
        return N(lerp(NS1, NSPR, eio(p)), NY - hop(t, T_NCATCH, T_NSPRAY0, 18), "happy", (1, 0), 0)
    if t < T_SCRUB0:
        return N(NSPR, NY - 4 * abs(math.sin(t * 14)), "giggle", (1, 0), 0)
    if t < T_SCRUB1:
        w = 4 * math.sin(t * 60)
        n = N(NSPR + w, NY, "wow" if t < 11.2 else "squeezed", (-1, 0), w * 0.6)
        n["foam"] = eout(seg(t, T_SCRUB0 + 0.1, T_SCRUB1))
        return n
    if t < T_POP:
        n = N(NSPR, NY, "watch", (-1, 0), 0)
        n["foam"] = 1.0
        if 13.3 < t < 14.0:
            n["jig"] = 1
        return n
    if t < 14.85:
        p = seg(t, T_POP, 14.85)
        n = N(NSPR, NY - hop(t, T_POP, 14.85, 90), "joy", (0, 0), 0, *squash(t, T_POP, 0.15, 0.2))
        n["foam"] = 1.0
        n["popp"] = p
        return n
    if t < 15.3:
        n = N(NSPR, NY, "sly", (-1, 0), 0, hands=[None, (NSPR + 60, NY - 150)])
        n["popp"] = 1.0
        return n
    if t < 15.9:
        n = N(NSPR, NY, "watch", (0.6, -1), 6, hands=[None, (NSPR + 40, NY - 60)])
        n["popp"] = 1.0
        return n
    if t < T_FLICK0:
        n = N(NSPR, NY, "happy", (-1, 0), 0, hands=[None, (NSPR + 50, NY - 110)])
        n["popp"] = 1.0
        return n
    if t < 16.6:
        p = seg(t, T_FLICK0, T_FLICK0 + 0.12)
        n = N(NSPR, NY, "sly", (0.5, -1), 0, hands=[None, (lerp(NSPR + 50, NSPR + 80, p), lerp(NY - 110, NY - 160, p))])
        n["popp"] = 1.0
        return n
    if t < 17.0:
        p = seg(t, 16.6, 17.0)
        n = N(lerp(NSPR, NFIN, eio(p)), NY - hop(t, 16.6, 17.0, 16), "happy", (-1, 0), 0)
        n["popp"] = 1.0
        return n
    if t < T_BLAST0:
        face = "watch"
    elif t < T_SAG:
        face = "wow"
    elif t < T_GIG:
        face = "pain" if t > T_COLL else "gape"
    else:
        face = "giggle"
    n = N(NFIN, NY - 18 - (5 * abs(math.sin(t * 18)) if face == "giggle" else 0), face, (-1, 0.2), 0,
          hands=[(NFIN - 50, NY + 10), None] if face == "giggle" else [None, None])
    n["popp"] = 1.0
    return n


# ---------------------------------------------------------------- wand
FLAIL_GRIP = [(T_SLIP, (568.0, 1312.0)), (3.8, (570.0, 1255.0)), (4.1, (570.0, 1300.0)), (4.4, (610.0, 1322.0)), (4.6, (650.0, 1300.0)),
              (4.85, (620.0, 1265.0)), (5.1, (570.0, 1290.0)), (5.35, (600.0, 1322.0)), (5.6, (640.0, 1312.0)), (T_CATCH, (644.0, 1296.0))]
FLAIL_TGT = [(T_SLIP, (450.0, 1200.0)), (T_JHIT, (GS1, 1340.0)), (4.32, (GS1 - 10, 1350.0)), (4.43, (550.0, STAND)), (T_NHIT, (NS1, 1350.0)),
             (4.75, (NS1 + 10, 1360.0)), (4.88, (680.0, 872.0)), (5.25, (400.0, 872.0)), (5.45, (500.0, 1050.0)), (5.65, (820.0, 1300.0))]
BLAST_TGT = [(T_BLAST0, (385.0, 1310.0)), (17.85, (350.0, 1262.0)), (18.25, (275.0, 1205.0)), (18.65, (200.0, 1300.0)),
             (19.1, (90.0, 1270.0)), (19.45, (10.0, 1310.0)), (19.7, (120.0, 1330.0)), (T_BLAST1, (300.0, 1320.0))]
NSPRAY_A = [(T_SPRAY0, (770.0, 1300.0)), (2.2, (785.0, 1262.0)), (T_SPRAY1, (775.0, 1285.0))]
NSPRAY_C = [(T_NSPRAY0, (790.0, 1270.0)), (9.3, (840.0, 1230.0)), (9.6, (915.0, 1270.0)), (9.9, (975.0, 1310.0)), (10.3, (870.0, 1330.0)), (10.95, (810.0, 1280.0))]


def kvp(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = seg(t, t0, t1)
            return lerp(a[0], b[0], p), lerp(a[1], b[1], p)
    return keys[-1][1]


def aim(grip, tgt):
    return math.degrees(math.atan2(tgt[1] - grip[1], tgt[0] - grip[0]))


REST = (620.0, 1346.0, 85.0)


def wand_state(t, g, n):
    """dict(x, y, ang, holder, fire: 0/1/2, drib)"""
    W_ = {"fire": 0, "drib": 0.0, "holder": None}

    def put(x, y, a, h):
        W_.update(x=x, y=y, ang=a, holder=h)
        return W_
    if t < T_GRAB:
        a = 40.0
        if t >= T_SPRAY0 - 0.15:
            a = lerp(40, -14, eio(seg(t, T_SPRAY0 - 0.15, T_SPRAY0)))
        if T_SPRAY0 <= t < T_SPRAY1:
            W_["fire"] = 1
            tg = kvp(t, NSPRAY_A)
            a = aim((n["x"] + 88, n["y"] - 4), tg)
            W_["tgt"] = (tg[0], tg[1], "ncar")
        if t >= T_SPRAY1:
            a = lerp(-14, 180, eio(seg(t, T_SPRAY1, T_GRAB)))
        return put(n["x"] + 88, n["y"] - 4, a, "n")
    if t < T_SLIP:
        k = 6 * math.sin(t * 30)
        return put(n["x"] - 92 + k, 1312.0, 180.0, "both")
    if t < T_CATCH:
        x, y = kvp(t, FLAIL_GRIP)
        a = aim((x, y), kvp(t, FLAIL_TGT))
        if t < 5.65:
            W_["fire"] = 1
        return put(x, y, a, None)
    if t < T_SNATCH:
        return put(n["x"] - 86, n["y"] - 52, -80.0, "n")
    if t < T_YANK:
        p = seg(t, T_SNATCH, 6.9)
        return put(g["x"] + 84, g["y"] - 26, lerp(-80, -22, eio(p)), "g")
    if t < T_CEIL:
        p = eio(seg(t, T_YANK, T_FIRE))
        if t >= T_FIRE:
            W_["fire"] = 2
        x = lerp(g["x"] + 84, g["x"] + 86, p)
        y = lerp(g["y"] - 26, g["y"] - 16, p)
        return put(x, y, lerp(-22, 80, p), "g")
    if t < T_NCATCH:
        keys = [(T_CEIL, (446.0, CEIL + GR * 0.8 - 16)), (7.95, (500.0, 1280.0)), (8.15, (660.0, 1350.0)), (8.3, (600.0, 1348.0)), (T_NCATCH, (644.0, 1350.0))]
        akeys = [(T_CEIL, (80.0, 0)), (7.95, (200.0, 0)), (8.15, (300.0, 0)), (8.3, (250.0, 0)), (T_NCATCH, (270.0, 0))]
        x, y = kvp(t, keys)
        return put(x, y, kvp(t, akeys)[0], None)
    if t < T_NSPRAY0:
        p = eio(seg(t, T_NCATCH, T_NSPRAY0))
        return put(lerp(n["x"] - 86, n["x"] + 88, p), n["y"] - 4, lerp(270, 346, p), "n")
    if t < T_NDROP:
        tg = kvp(t, NSPRAY_C)
        a = aim((n["x"] + 88, n["y"] - 4), tg)
        if t < T_SCRUB0 + 0.05:
            W_["fire"] = 1
            W_["tgt"] = (tg[0], tg[1], "ncar")
        return put(n["x"] + 88, n["y"] - 4, a, "n")
    if t < T_TAKE:
        keys = [(T_NDROP, (NSPR + 88, NY - 4)), (11.7, (650.0, 1368.0)), (T_TAKE, (610.0, 1352.0))]
        x, y = kvp(t, keys)
        a = lerp(-14, 80, eout(seg(t, T_NDROP, T_TAKE)))
        return put(x, y, a, None)
    if t < 12.5:
        p = eio(seg(t, T_TAKE, 12.5))
        return put(lerp(g["x"] + 90, g["x"] - 84, p), g["y"] - 10 - 16 * p, lerp(80, 200, p), "g")
    if t < T_PEEK:
        a = 200.0
        if T_TRIG <= t < T_ZERO:
            W_["fire"] = 1
        if T_ZERO <= t < 14.2:
            W_["drib"] = 1 - seg(t, T_ZERO, 13.4)
        if T_SHAKE0 <= t < T_SHAKE1:
            a += 28 * math.sin((t - T_SHAKE0) * 34)
        return put(g["x"] - 84, g["y"] - 26, a, "g")
    if t < T_BEG0:
        p = eio(seg(t, T_PEEK, T_PEEK + 0.18))
        if t >= T_EYE:
            p2 = eio(seg(t, T_EYE + 0.1, T_EYE + 0.4))
            return put(lerp(g["x"] + 82, g["x"] + 84, p2), lerp(g["y"] - 40, g["y"] + 30, p2), lerp(150, 110, p2), "g")
        return put(lerp(g["x"] - 84, g["x"] + 82, p), lerp(g["y"] - 26, g["y"] - 40, p), lerp(200, 150, p), "g")
    if t < T_GRAB2:
        keys = [(T_BEG0, (GAIM + 84, GY + 30)), (15.5, (660.0, 1362.0)), (16.0, (590.0, 1348.0)), (16.5, (REST[0], REST[1]))]
        x, y = kvp(t, keys)
        return put(x, y, lerp(110, REST[2], seg(t, T_BEG0, 16.3)), None)
    if t < T_BLAST0:
        p = eio(seg(t, T_GRAB2, T_BLAST0))
        gx = g["x"] - 84
        x, y = lerp(REST[0], gx, p), lerp(REST[1], g["y"] - 26, p)
        return put(x, y, lerp(REST[2], aim((gx, g["y"] - 26), BLAST_TGT[0][1]) % 360, p), "g")
    if t < T_STEER1:
        gx, gy = g["x"] - 84, g["y"] - 26
        if t < T_BLAST1:
            W_["fire"] = 2
            tg = kvp(t, BLAST_TGT)
            a = aim((gx, gy), tg)
            W_["tgt"] = (tg[0], tg[1], "gcar")
            return put(gx, gy, a % 360, "g")
        if t < T_BLAST1 + 0.4:
            W_["drib"] = 1 - seg(t, T_BLAST1, T_BLAST1 + 0.35)
        p = eio(seg(t, T_BLAST1, T_BLAST1 + 0.3))
        return put(lerp(gx, g["x"] - 70, p), lerp(gy, g["y"] + 40, p), lerp(aim((gx, gy), BLAST_TGT[-1][1]) % 360, 150, p), "g")
    keys = [(T_STEER1, (g["x"] - 70, g["y"] + 40)), (22.4, (640.0, 1370.0)), (22.8, (610.0, 1348.0)), (23.3, (REST[0], REST[1]))]
    x, y = kvp(t, keys)
    if 24.9 <= t < 25.4:
        W_["drib"] = 0.4
    return put(x, y, lerp(150, REST[2], seg(t, T_STEER1, 23.0)), None)


def nozzle(w):
    a = math.radians(w["ang"])
    return w["x"] + LANCE * math.cos(a), w["y"] + LANCE * math.sin(a)


def port(w):
    a = math.radians(w["ang"])
    flip = -1 if math.cos(a) < 0 else 1
    px, py = 0, 34 * flip
    return w["x"] + px * math.cos(a) - py * math.sin(a), w["y"] + px * math.sin(a) + py * math.cos(a)


def wand_svg(w):
    a = w["ang"]
    flip = -1 if math.cos(math.radians(a)) < 0 else 1
    return (f'<g transform="translate({w["x"]:.1f} {w["y"]:.1f}) rotate({a:.1f}) scale(1 {flip})">'
            f'<rect x="0" y="-6" width="{LANCE-8:.0f}" height="12" rx="5" fill="#c9ced8" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{LANCE-14:.0f}" y="-10" width="18" height="20" rx="4" fill="#3a3a46" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M-20 -14 H22 Q 30 -14 30 -6 V8 H-12 Q -20 8 -20 0Z" fill="#e8453a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-14 6 L-10 36 Q -9 42 -2 42 L6 42 Q 12 42 10 34 L6 6Z" fill="#2c2a36" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M10 8 q10 4 8 16" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M-12 -9 H18" stroke="#ff8a7a" stroke-width="4" stroke-linecap="round"/></g>')


def hose_svg(w, via=None):
    x0, y0 = HT
    x3, y3 = port(w)
    if via is None:
        d = math.hypot(x3 - x0, y3 - y0)
        sag = cl(560 - d, 40, 300)
        path = f"M{x0:.1f} {y0:.1f} C {x0:.1f} {y0 + 160 + sag*0.3:.1f} {x3:.1f} {y3 + sag:.1f} {x3:.1f} {y3:.1f}"
    else:
        hx, hy = via
        path = (f"M{x0:.1f} {y0:.1f} Q {lerp(x0, hx, 0.5):.1f} {lerp(y0, hy, 0.5) + 30:.1f} {hx:.1f} {hy:.1f} "
                f"Q {hx:.1f} {lerp(hy, y3, 0.5) + 60:.1f} {x3:.1f} {y3:.1f}")
    return (f'<path d="{path}" fill="none" stroke="{OL}" stroke-width="17" stroke-linecap="round"/>'
            f'<path d="{path}" fill="none" stroke="#2f2c3a" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="{path}" fill="none" stroke="#5c586e" stroke-width="3" stroke-linecap="round" transform="translate(-2 -2)"/>')


# ---------------------------------------------------------------- jet
def ray_circle(ox, oy, dx, dy, cx, cy, r):
    fx, fy = ox - cx, oy - cy
    b = fx * dx + fy * dy
    c = fx * fx + fy * fy - r * r
    disc = b * b - c
    if disc < 0:
        return None
    s = -b - math.sqrt(disc)
    if s < 0:
        s = -b + math.sqrt(disc)
        if s < 0 or c < 0:
            return None
    return s


def ray_rect(ox, oy, dx, dy, x0, y0, x1, y1):
    tmin, tmax = 0.0, 1e9
    for o, d, lo, hi in ((ox, dx, x0, x1), (oy, dy, y0, y1)):
        if abs(d) < 1e-9:
            if o < lo or o > hi:
                return None
        else:
            a, b = (lo - o) / d, (hi - o) / d
            if a > b:
                a, b = b, a
            tmin, tmax = max(tmin, a), min(tmax, b)
            if tmin > tmax:
                return None
    return tmin


def jet_end(w, g, n, t):
    ox, oy = nozzle(w)
    if w.get("tgt"):
        return w["tgt"][0], w["tgt"][1], w["tgt"][2]
    if oy >= STAND - 2:
        return ox, STAND, "floor"
    a = math.radians(w["ang"])
    dx, dy = math.cos(a), math.sin(a)
    best, hit = 640.0, "air"
    if dy > 1e-6:
        s = (STAND - oy) / dy
        if 0 < s < best:
            best, hit = s, "floor"
    if dy < -1e-6:
        s = (CEIL - oy) / dy
        if 0 < s < best:
            best, hit = s, "ceil"
    if w["holder"] != "g" and not g["car"]:
        s = ray_circle(ox, oy, dx, dy, g["x"], g["y"], GR * 0.95)
        if s is not None and s < best:
            best, hit = s, "g"
    if w["holder"] != "n":
        s = ray_circle(ox, oy, dx, dy, n["x"], n["y"], NR * 0.95)
        if s is not None and s < best:
            best, hit = s, "n"
    if t < T_COLL:
        x, _, _, _ = gcar_state(t)
        s = ray_rect(ox, oy, dx, dy, x - 190 * GSC, CARY - 132 * GSC, x + 190 * GSC, CARY - 10)
        if s is not None and s < best:
            best, hit = max(s, 60), "gcar"
    s = ray_rect(ox, oy, dx, dy, NCX - 124 * NSC, CARY - 150 * NSC, NCX + 124 * NSC, CARY - 20)
    if s is not None and s < best:
        best, hit = max(s, 60), "ncar"
    return ox + dx * best, oy + dy * best, hit


def jet_svg(w, ex, ey, t, mega=False):
    ox, oy = nozzle(w)
    L = math.hypot(ex - ox, ey - oy) + 1e-6
    ux, uy = (ex - ox) / L, (ey - oy) / L
    nx, ny = -uy, ux
    w0, w1 = (10, 26) if not mega else (18, 54)
    jit = 3 * math.sin(t * 70)
    pts = [(ox + nx * w0 / 2, oy + ny * w0 / 2), (ex + nx * (w1 / 2 + jit), ey + ny * (w1 / 2 + jit)),
           (ex - nx * (w1 / 2 - jit), ey - ny * (w1 / 2 - jit)), (ox - nx * w0 / 2, oy - ny * w0 / 2)]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    o = [f'<polygon points="{poly}" fill="#a8e2ff" stroke="#3f8fc8" stroke-width="4" stroke-linejoin="round" opacity="0.95"/>']
    o.append(f'<line x1="{ox:.1f}" y1="{oy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="#ffffff" stroke-width="{4 if not mega else 9}" stroke-linecap="round" '
             f'stroke-dasharray="26 14" stroke-dashoffset="{-t*900:.0f}" opacity="0.9"/>')
    rnd = random.Random(int(t * 60))
    for k in range(9 if mega else 6):
        a = math.atan2(-uy, -ux) + rnd.uniform(-1.3, 1.3)
        d = rnd.uniform(20, 90 if mega else 60)
        r = rnd.uniform(5, 11 if mega else 8)
        o.append(f'<circle cx="{ex + d*math.cos(a):.1f}" cy="{ey + d*math.sin(a):.1f}" r="{r:.1f}" fill="#d8f3ff" stroke="#3f8fc8" stroke-width="2.5"/>')
    o.append(f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{(30 if not mega else 52) + 6*math.sin(t*50):.1f}" ry="{(20 if not mega else 36):.1f}" fill="#ffffff" opacity="0.85"/>')
    for k in range(3):
        q = ((t * 7 + k / 3) % 1)
        mx, my = lerp(ox, ex, q), lerp(oy, ey, q)
        o.append(f'<circle cx="{mx + nx*rnd.uniform(-18,18):.1f}" cy="{my + ny*rnd.uniform(-18,18):.1f}" r="4" fill="#ffffff" opacity="0.8"/>')
    return "".join(o)


def dribble_svg(w, t, k):
    if k <= 0:
        return ""
    ox, oy = nozzle(w)
    o = []
    for j in range(3):
        q = (t * 2.2 + j / 3) % 1
        o.append(f'<path d="M{ox:.1f} {oy + 4 + q*90:.1f} q7 12 0 16 q-7 -4 0 -16z" fill="#bfe9ff" stroke="#3f8fc8" stroke-width="2.5" opacity="{k*(1-q):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- mud wash times (precomputed)
GMUD_T = [None] * len(GMUD)
NMUD_T = [None] * len(NMUD)
_WASH_DONE = [False]


def _compute_wash():
    if _WASH_DONE[0]:
        return
    _WASH_DONE[0] = True
    GMUD_T[0] = T_CHUNK
    steps = int(DUR * 60)
    for i in range(steps):
        t = i / 60
        g = g_state(t)
        n = n_state(t)
        w = wand_state(t, g, n)
        if not w["fire"]:
            continue
        ex, ey, hit = jet_end(w, g, n, t)
        if hit == "gcar" and T_BLAST0 <= t < T_BLAST1:
            for k, (mx, my, mr) in enumerate(GMUD):
                if GMUD_T[k] is None:
                    wx, wy = gcar_pt(mx, my, t)
                    if math.hypot(wx - ex, wy - ey) < mr * GSC + 46:
                        GMUD_T[k] = t
        if hit == "ncar":
            for k, (mx, my, mr) in enumerate(NMUD):
                if NMUD_T[k] is None and (t < 3.0 or t > 8.5):
                    wx, wy = NCX + mx * NSC, CARY + my * NSC
                    if math.hypot(wx - ex, wy - ey) < mr * NSC + 44:
                        NMUD_T[k] = t
    for k in range(len(GMUD)):
        if GMUD_T[k] is None:
            GMUD_T[k] = T_BLAST1 - 0.2 + 0.03 * k


# ---------------------------------------------------------------- world
def world_back(t):
    o = [f'<rect x="-900" y="-800" width="3200" height="3000" fill="url(#sky2)"/>']
    o.append(sun(140, 640))
    o.append(cloud(-60 + 6 * t, 760, 0.6))
    o.append(cloud(1250 - 5 * t, 700, 0.5))
    o.append(hills(-700, 1800, 1260))
    for x, s in ((-120, 0.9), (60, 0.7), (1300, 0.85)):
        o.append(tree(x, CARY - 40, s, far=True))
    return "".join(o)


def bay_svg(t):
    o = []
    L, R = BAY_L, BAY_R
    # back wall with tiles
    o.append(f'<rect x="{L}" y="{CEIL}" width="{R-L}" height="{CARY-CEIL}" fill="url(#tiles)"/>')
    o.append(f'<rect x="{L}" y="{CARY-90}" width="{R-L}" height="90" fill="#5c90b8" opacity="0.55"/>')
    o.append(f'<rect x="{L}" y="{CEIL}" width="{R-L}" height="30" fill="#1d3a58" opacity="0.35"/>')
    # wet streaks on wall
    for x in (420, 560, 880, 1010):
        o.append(f'<path d="M{x} {CEIL+40} v{140 + (x % 7) * 20}" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.25"/>')
    # ceiling rail + lamps
    o.append(f'<rect x="{L+20}" y="{CEIL-4}" width="{R-L-40}" height="12" rx="4" fill="#9aa3b0" stroke="{OL}" stroke-width="4"/>')
    for x in (430, 980):
        o.append(f'<rect x="{x-70}" y="{CEIL+10}" width="140" height="18" rx="9" fill="#fffbe0" stroke="{OL}" stroke-width="4"/>'
                 f'<ellipse cx="{x}" cy="{CEIL+60}" rx="150" ry="50" fill="#fffbe0" opacity="0.12"/>')
    # pillars
    for x in (L, R):
        o.append(f'<rect x="{x-22}" y="{CEIL-10}" width="44" height="{CARY-CEIL+10}" fill="#e8eef5" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="{x-22}" y="{CEIL-10}" width="12" height="{CARY-CEIL+10}" fill="#ffffff"/>'
                 f'<rect x="{x-22}" y="{CARY-120}" width="44" height="22" fill="#2f7be0" stroke="{OL}" stroke-width="4"/>')
    # roof slab + fascia sign
    o.append(f'<rect x="{L-60}" y="770" width="{R-L+120}" height="{CEIL-770+4}" fill="#2f7be0" stroke="{OL}" stroke-width="7"/>'
             f'<rect x="{L-60}" y="770" width="{R-L+120}" height="22" fill="#5aa2f0"/>'
             f'<path d="M{L-60} {CEIL-18} H{R+60}" stroke="#ffffff" stroke-width="8"/>')
    for x in range(int(L - 40), int(R + 60), 60):
        o.append(f'<circle cx="{x}" cy="{CEIL-18}" r="6" fill="#ffd23a" stroke="{OL}" stroke-width="2.5"/>')
    # icon sign on the fascia: car + droplets
    sx = (L + R) / 2
    o.append(f'<rect x="{sx-120}" y="790" width="240" height="56" rx="14" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
             f'<g transform="translate({sx-20} 832) scale(0.32)"><path d="{BODY}" fill="#e8453a" stroke="{OL}" stroke-width="12"/>'
             f'<circle cx="-120" cy="-40" r="34" fill="{OL}"/><circle cx="120" cy="-40" r="34" fill="{OL}"/></g>'
             f'<path d="M{sx+60} 800 q10 16 0 22 q-10 -6 0 -22z M{sx+86} 812 q8 13 0 18 q-8 -5 0 -18z M{sx+64} 826 q7 11 0 15 q-7 -4 0 -15z" fill="#4ab0ff" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def coin_box(t):
    x = BOXX
    y0, y1 = 990, 1150
    v = led_value(t)
    o = [f'<rect x="{x-62}" y="{y0}" width="124" height="{y1-y0}" rx="12" fill="#c9ced8" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x-56}" y="{y0+6}" width="16" height="{y1-y0-12}" rx="6" fill="#e8eef5"/>',
         f'<rect x="{x-46}" y="{y0+14}" width="92" height="46" rx="7" fill="#151320" stroke="{OL}" stroke-width="4"/>']
    if v is None:
        o.append(f'<text x="{x}" y="{y0+50}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="38" text-anchor="middle" fill="#3a2a30">00</text>')
    else:
        on = True
        col = "#5fff7a" if v > 10 else ("#ffd23a" if v > 0 else "#ff3a3a")
        if v == 0 and math.sin(t * 14) < 0:
            on = False
        if on:
            o.append(f'<text x="{x}" y="{y0+50}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="38" text-anchor="middle" fill="{col}">{v:02d}</text>')
    # slot
    o.append(f'<rect x="{x-20}" y="{SLOT[1]-20}" width="40" height="40" rx="8" fill="#9aa3b0" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{x-4}" y="{SLOT[1]-14}" width="8" height="28" rx="3" fill="{OL}"/>')
    lit = v is not None and v > 0
    o.append(f'<circle cx="{x+36}" cy="{y1-28}" r="11" fill="{"#5fff7a" if lit else "#3a5a40"}" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="{x-34}" cy="{y1-28}" r="11" fill="{"#ff3a3a" if (v == 0) else "#5a2a2a"}" stroke="{OL}" stroke-width="4"/>')
    if lit:
        o.append(f'<circle cx="{x+36}" cy="{y1-28}" r="22" fill="#5fff7a" opacity="0.25"/>')
    return "".join(o)


def swivel():
    x, y = HT
    return (f'<rect x="{x-24}" y="{CEIL-10}" width="48" height="26" rx="6" fill="#6a7484" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="{x}" cy="{y+8}" r="12" fill="#9aa3b0" stroke="{OL}" stroke-width="4"/>')


def floor_svg():
    o = []
    top, bot = CARY, STAND + 80
    hgt = bot - top
    # outside asphalt
    o.append(f'<rect x="-900" y="{top}" width="{BAY_L+900}" height="{hgt}" fill="#5a5d6a" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{BAY_R}" y="{top}" width="1400" height="{hgt}" fill="#5a5d6a" stroke="{OL}" stroke-width="6"/>')
    for x in range(-860, int(BAY_L) - 40, 140):
        o.append(f'<rect x="{x}" y="{STAND+20}" width="70" height="12" rx="3" fill="#ffd23a" opacity="0.85"/>')
    # bay concrete floor (seen in depth: back edge at the wall, front edge below the characters)
    o.append(f'<rect x="{BAY_L-22}" y="{top}" width="{BAY_R-BAY_L+44}" height="{hgt}" fill="#b9c0cc" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{BAY_L-22}" y="{top+4}" width="{BAY_R-BAY_L+44}" height="10" fill="#d8dde6"/>')
    for k in range(1, 4):
        y = top + hgt * k / 4
        o.append(f'<path d="M{BAY_L-22} {y:.0f} H{BAY_R+22}" stroke="#a2a9b6" stroke-width="3"/>')
    for x in range(int(BAY_L) + 60, int(BAY_R), 170):
        o.append(f'<path d="M{x} {top} L{x + (x-700)*0.12:.0f} {bot}" stroke="#a2a9b6" stroke-width="3"/>')
    # wet sheen + puddles
    for x, w_ in ((420, 120), (640, 160), (900, 110), (1060, 90)):
        o.append(f'<ellipse cx="{x}" cy="{STAND+22}" rx="{w_}" ry="11" fill="#e8f6ff" opacity="0.75"/>'
                 f'<ellipse cx="{x-w_*0.3:.0f}" cy="{STAND+20}" rx="{w_*0.3:.0f}" ry="3" fill="#ffffff"/>')
    # drain grate
    o.append(f'<rect x="640" y="{STAND+44}" width="120" height="18" rx="4" fill="#3a3a46" stroke="{OL}" stroke-width="4"/>')
    for k in range(7):
        o.append(f'<path d="M{652+k*16} {STAND+46} v14" stroke="#9aa3b0" stroke-width="4"/>')
    base = STAND + 80
    o.append(f'<rect x="-900" y="{base}" width="3200" height="900" fill="url(#dirt2)" stroke="{OL}" stroke-width="5"/>')
    # drain pipe
    d = f"M700 {base-14} V{base+120} Q 700 {base+170} 650 {base+170} H-900"
    o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="62"/><path d="{d}" fill="none" stroke="#9aa3b0" stroke-width="48"/>'
             f'<path d="M700 {base+40} V{base+120} Q 700 {base+156} 660 {base+156} H-900" fill="none" stroke="#4ab0ff" stroke-width="16" opacity="0.85"/>')
    for x, y, rx, ry in [(120, base + 330, 48, 26), (460, base + 400, 54, 30), (900, base + 260, 40, 24), (1080, base + 470, 36, 22), (300, base + 520, 30, 18)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    o.append(f'<path d="M980 {base+60} q-16 40 8 80 q18 30 -6 60" fill="none" stroke="#6a4027" stroke-width="6" stroke-linecap="round"/>')
    return "".join(o)


# ---------------------------------------------------------------- foam brush
def brush_state(t, g):
    """(base_x, base_y, head_x, head_y, held)"""
    if t < T_BRUSH:
        return HOOK[0], HOOK[1] + 8, HOOK[0], HOOK[1] + 150, False
    if t < T_SNEAK0:
        p = eio(seg(t, T_BRUSH, T_SNEAK0))
        hx, hy = g["hands"][0] if g["hands"][0] else (HOOK[0] + 8, 1205)
        return hx, hy, lerp(HOOK[0], hx + 40, p), lerp(HOOK[1] + 150, hy - 130, p), True
    if t < T_SCRUB0:
        bx, by = g["x"] + 70, g["y"] - 40
        return bx, by, bx + 90, by - 120, True
    if t < T_SCRUB1:
        bx, by = g["x"] + 82, g["y"] - 30
        a = (t - T_SCRUB0) * 26
        hx = NSPR - 10 + 60 * math.cos(a)
        hy = NY - 40 + 50 * math.sin(a * 1.3)
        return bx, by, hx, hy, True
    if t < 12.3:
        p = seg(t, T_SCRUB1, 12.3)
        x0 = lerp(g["x"] + 70, 560, p)
        return x0, lerp(g["y"] - 30, STAND - 14, ein(p)), x0 + lerp(80, 160, p), lerp(NY - 40, STAND - 20, ein(p)), False
    return 560, STAND - 14, 720, STAND - 20, False


def brush_svg(bx, by, hx, hy):
    a = math.degrees(math.atan2(hy - by, hx - bx))
    L = math.hypot(hx - bx, hy - by)
    return (f'<g transform="translate({bx:.1f} {by:.1f}) rotate({a:.1f})">'
            f'<rect x="-6" y="-7" width="{L:.1f}" height="14" rx="6" fill="#9aa3b0" stroke="{OL}" stroke-width="5"/>'
            f'<g transform="translate({L:.1f} 0)"><rect x="-10" y="-34" width="26" height="68" rx="8" fill="#ff6fa8" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M16 -30 h18 M16 -18 h20 M16 -6 h20 M16 6 h20 M16 18 h20 M16 30 h18" stroke="#ffb3d1" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M16 -30 h18 M16 -18 h20 M16 -6 h20 M16 6 h20 M16 18 h20 M16 30 h18" stroke="{OL}" stroke-width="2" stroke-linecap="round" opacity="0.4"/></g></g>')


# ---------------------------------------------------------------- foam
_FOAM = []
_r = random.Random(7)
for _k in range(34):
    ang = _r.uniform(0, math.pi * 2)
    rr = math.sqrt(_r.uniform(0, 1))
    fx, fy = rr * 125 * math.cos(ang), rr * 150 * math.sin(ang) - 20
    _FOAM.append((fx, fy, _r.uniform(32, 56), (fy + 190) / 340))
_FOAM.sort(key=lambda f: -f[1])


def foam_svg(x, y, k, t, jig=0.0, popp=0.0):
    if k <= 0:
        return ""
    o = []
    for i, (fx, fy, r, lvl) in enumerate(_FOAM):
        rank = 1 - lvl
        q = cl((k - rank * 0.8) / 0.25)
        if q <= 0:
            continue
        cx, cy = x + fx, y + fy + 40
        if popp > 0:
            a = math.atan2(fy, fx + 1e-3)
            d = 340 * eout(popp)
            cx += math.cos(a) * d
            cy += math.sin(a) * d * 0.7 + 400 * popp * popp
            q *= 1 - popp
        j = jig * 6 * math.sin(t * 40 + i)
        if q <= 0.02:
            continue
        o.append(f'<circle cx="{cx + j:.1f}" cy="{cy:.1f}" r="{r*q:.1f}" fill="#ffffff" stroke="#bcd8ec" stroke-width="4"/>')
        o.append(f'<circle cx="{cx - r*0.3*q + j:.1f}" cy="{cy - r*0.3*q:.1f}" r="{r*0.22*q:.1f}" fill="#eaf7ff"/>')
    return "".join(o)


def foam_eyes(x, y, t):
    blink = (t % 2.1) < 0.12
    d = "#2a1a10"
    if blink:
        return f'<path d="M{x-22} {y} h14 M{x+8} {y} h14" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
    return (f'<ellipse cx="{x-15}" cy="{y}" rx="7" ry="9" fill="{d}"/><ellipse cx="{x+15}" cy="{y}" rx="7" ry="9" fill="{d}"/>'
            f'<circle cx="{x-13}" cy="{y-3}" r="2.4" fill="#fff"/><circle cx="{x+17}" cy="{y-3}" r="2.4" fill="#fff"/>')


def foam_hat(x, y, rot=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    for fx, fy, r in ((-40, 0, 30), (0, -14, 38), (40, 0, 30), (-14, -40, 26), (20, -46, 22)):
        o.append(f'<circle cx="{fx}" cy="{fy}" r="{r}" fill="#ffffff" stroke="#bcd8ec" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- draw chars
def draw_g(ctx, g, t):
    o = grumpo(ctx, g["x"], g["y"], GS, "none", 0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    o += g_face6(g["x"], g["y"], GS, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    return o


def bloop_face_at(n, expr):
    s = NR / 48
    return (f'<g transform="translate({n["x"]:.1f} {n["y"]:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">'
            + bloop_face(expr, s * 1.05) + '</g>')


def draw_n(ctx, n, t):
    face = n["face"]
    o = nibbo(ctx, n["x"], n["y"], NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
    if face in ("joy", "nervous", "uhoh", "cool"):
        o += bloop_face_at(n, face)
    else:
        o += n_face5(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], face, t, n["look"], 0.0)
    return o


def g_body(ctx, g, t):
    return arms_only(g["x"], g["y"], GR * min(g["sx"], g["sy"]), g["hands"], "#7a4ccc", 13) + draw_g(ctx, g, t)


def n_body(ctx, n, t):
    return arms_only(n["x"], n["y"], NR * min(n["sx"], n["sy"]), n["hands"], "#f0a21c", 10) + draw_n(ctx, n, t)


def g_hands(g):
    return hands_only([h for h in g["hands"] if h], GFILL, 16)


def n_hands(n):
    return hands_only([h for h in n["hands"] if h], NB, 13)


def dust(x, y, p, n=6, spread=160, col="#efe2c8", st="#b8a27a"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.pi * (k / (n - 1))
        d = spread * eout(p)
        cx, cy = x - math.cos(a) * d, y - math.sin(a) * d * 0.35
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{14+22*p:.1f}" fill="{col}" stroke="{st}" stroke-width="3" opacity="{(1-p)*0.75:.2f}"/>')
    return "".join(o)


def drops_fall(x0, x1, y0, t, t0, t1, n=10, seed=3):
    if not (t0 <= t < t1 + 0.6):
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        st = rnd.uniform(t0, t1)
        q = (t - st) / 0.55
        if 0 <= q < 1:
            x = rnd.uniform(x0, x1)
            y = y0 + q * (STAND - y0)
            o.append(f'<path d="M{x:.1f} {y:.1f} q8 14 0 18 q-8 -4 0 -18z" fill="#bfe9ff" stroke="#3f8fc8" stroke-width="2.5"/>')
    return "".join(o)


def wet_drips(x, y, t, n=3):
    o = []
    for k in range(n):
        q = (t * 1.7 + k / n) % 1
        dx = (-70, 10, 80)[k % 3]
        o.append(f'<path d="M{x+dx:.1f} {y - 60 + q*120:.1f} q7 12 0 16 q-7 -4 0 -16z" fill="#bfe9ff" stroke="#3f8fc8" stroke-width="2.5" opacity="{1-q:.2f}"/>')
    return "".join(o)


def coin_svg(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*abs(math.cos(math.radians(rot*3))) + 0.15:.3f} {s:.3f})">'
            f'<circle r="17" fill="#ffd23a" stroke="{OL}" stroke-width="4"/><circle r="10" fill="none" stroke="#e0a010" stroke-width="3"/></g>')


EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.22"/></radialGradient>'
              '<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8f7ff"/><stop offset="1" stop-color="#8fcdf0"/></linearGradient>'
              '<pattern id="tiles" x="0" y="0" width="60" height="60" patternUnits="userSpaceOnUse">'
              '<rect width="60" height="60" fill="#a9d6f2"/><rect x="3" y="3" width="54" height="54" rx="4" fill="#c4e6fa"/>'
              '<rect x="8" y="8" width="18" height="6" rx="3" fill="#e6f6ff"/></pattern>')

CAM = [(0.0, (480, 1150, 1.25)), (0.5, (500, 1150, 1.27)), (1.0, (520, 1150, 1.32)), (1.6, (580, 1130, 1.32)),
       (2.3, (590, 1150, 1.32)), (2.8, (530, 1155, 1.36)), (3.6, (530, 1150, 1.32)), (5.6, (550, 1145, 1.30)),
       (6.4, (530, 1150, 1.34)), (7.25, (500, 1120, 1.32)), (7.7, (440, 1060, 1.28)), (8.2, (420, 1120, 1.30)),
       (9.4, (430, 1130, 1.32)), (10.0, (470, 1150, 1.32)), (10.9, (570, 1150, 1.34)), (12.0, (570, 1150, 1.34)),
       (12.6, (480, 1150, 1.34)), (13.75, (470, 1160, 1.44)), (14.3, (500, 1160, 1.40)), (14.9, (570, 1150, 1.34)),
       (15.6, (570, 1160, 1.38)), (16.4, (600, 1140, 1.32)), (17.2, (420, 1150, 1.28)), (19.9, (400, 1150, 1.28)), (20.4, (300, 1190, 1.40)), (21.3, (280, 1200, 1.42)),
       (21.9, (360, 1190, 1.36)), (22.4, (430, 1180, 1.36)), (23.3, (460, 1190, 1.40)), (24.2, (470, 1170, 1.34)), (DUR, (470, 1170, 1.35))]
SHAKES = [(T_ARR, 8, 0.25), (T_GRAB, 4, 0.15), (T_SLIP, 8, 0.25), (T_FIRE, 10, 0.4), (T_CEIL, 16, 0.35), (T_HOOD, 16, 0.4),
          (T_SLIDE1, 6, 0.2), (T_BLAST0, 7, 2.4), (T_COLL, 20, 0.5), (T_STEER1, 8, 0.25)]


def camera(t):
    c = kv(t, CAM)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d) if d < 1 else a * 0.5)
    return c[0] + amp * math.sin(t * 93), c[1] + amp * math.cos(t * 79), c[2]


# ---------------------------------------------------------------- frame
def frame(t):
    _compute_wash()
    ctx = Ctx()
    cxx, cyy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    w = wand_state(t, g, n)
    # attach hands to the wand
    if w["holder"] == "g":
        if g["face"] not in ("beg",):
            g["hands"][1] = (w["x"], w["y"])
            a = math.radians(w["ang"])
            if T_BLAST0 <= t < T_BLAST1 or (T_FIRE <= t < T_CEIL):
                g["hands"][0] = (w["x"] + 60 * math.cos(a), w["y"] + 60 * math.sin(a))
    elif w["holder"] == "n":
        if math.cos(math.radians(w["ang"])) >= 0 and w["x"] > n["x"]:
            n["hands"][1] = (w["x"], w["y"])
        else:
            n["hands"][0] = (w["x"], w["y"])
    elif w["holder"] == "both":
        n["hands"][0] = (w["x"], w["y"])
        a = math.radians(w["ang"])
        g["hands"][1] = (w["x"] + 92 * math.cos(a), w["y"] + 92 * math.sin(a))
        g["hands"][0] = (w["x"] + 118 * math.cos(a), w["y"] + 118 * math.sin(a) + 4)
    br = brush_state(t, g)
    if br[4] and T_SNEAK0 <= t < 12.0:
        g["hands"][0] = (br[0], br[1])

    L = [world_back(t), bay_svg(t), coin_box(t), swivel(), floor_svg()]
    # foam brush hook + brush hose
    L.append(f'<path d="M{HOOK[0]-14} {HOOK[1]} h18 q8 0 8 -8" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>')
    bx, by, hx, hy, held = br
    L.append(f'<path d="M{HOOK[0]+8} {CEIL+8} C {HOOK[0]+40} {CEIL+200} {hx+40:.1f} {hy+60:.1f} {hx:.1f} {hy:.1f}" fill="none" stroke="{OL}" stroke-width="11"/>'
             f'<path d="M{HOOK[0]+8} {CEIL+8} C {HOOK[0]+40} {CEIL+200} {hx+40:.1f} {hy+60:.1f} {hx:.1f} {hy:.1f}" fill="none" stroke="#5a5868" stroke-width="5"/>')
    if not held:
        L.append(brush_svg(bx, by, hx, hy))
    # shadows
    L.append(shadow(g["x"], STAND - 24, 120 * g["sx"], cl(1 - (GY - g["y"]) / 500) if not g["car"] else 0))
    L.append(shadow(n["x"], STAND - 24, 110 * n["sx"], cl(1 - (NY - n["y"]) / 500)))
    gx_, _, _, _ = gcar_state(t)
    L.append(shadow(gx_, CARY - 6, 220, 1.0 if t < T_COLL else 0.6))
    L.append(shadow(NCX, CARY - 6, 170, 1.0))
    # ground debris
    if t >= T_BOLT:
        p = seg(t, T_BOLT, T_BOLT + 0.45)
        x0, y0 = gcar_pt(190, -60, T_BOLT)
        x = lerp(x0, 440, p)
        y = lerp(y0, CARY - 9, ein(p)) - 4 * 70 * p * (1 - p)
        L.append(nut_svg(x, y, 720 * p))
    if t >= T_BOLT2:
        p = seg(t, T_BOLT2, T_BOLT2 + 0.4)
        x0, y0 = gcar_pt(-20, -90, T_BOLT2)
        L.append(nut_svg(lerp(x0, 470, p), lerp(y0, CARY - 9, ein(p)) - 4 * 60 * p * (1 - p), 540 * p))
    if t >= T_HOOD + 0.07:
        p = seg(t, T_HOOD + 0.07, T_HOOD + 0.45)
        x0, y0 = gcar_pt(190, -98, T_HOOD)
        L.append(headlight_svg(lerp(x0, 440, p), lerp(y0, CARY - 12, ein(p)) - 4 * 40 * p * (1 - p), 200 * p))
    if t >= T_HOOD + 0.02:
        p = seg(t, T_HOOD + 0.02, T_HOOD + 0.7)
        x0, y0 = gcar_pt(70, -140, T_HOOD)
        L.append(mirror_svg(lerp(x0, 90, p), lerp(y0, CARY - 6, ein(p)) - 4 * 170 * p * (1 - p), -40 + 600 * p))
    if t >= T_BUMPER:
        p = seg(t, T_BUMPER, T_BUMPER + 0.35)
        x0, y0 = gcar_pt(194, -56, T_BUMPER)
        L.append(bumper_svg(lerp(x0, 450, p), lerp(y0, CARY - 10, ein(p)) - 4 * 50 * p * (1 - p), 90 * p))
    if t >= T_CHUNK:
        p = seg(t, T_CHUNK, T_CHUNK + 0.4)
        x0, y0 = gcar_pt(GMUD[0][0], GMUD[0][1], T_CHUNK)
        if p < 1:
            L.append(mud_blob(lerp(x0, x0 - 30, p), lerp(y0, CARY - 10, ein(p)), 20, 1.0, 100))
        else:
            L.append(f'<ellipse cx="{x0-30:.1f}" cy="{CARY-6}" rx="30" ry="9" fill="{MUD}"/>')
    # mud splats on the ground after the blast
    if t >= T_BLAST0 + 0.3:
        for k in range(6):
            q = cl((t - T_BLAST0 - 0.3 - k * 0.3) / 0.2)
            if q > 0:
                L.append(f'<ellipse cx="{80 + 60*k:.0f}" cy="{CARY - 4}" rx="{36*q:.1f}" ry="{9*q:.1f}" fill="{MUD}" opacity="0.9"/>')
    # cars
    L.append(ncar_svg(ctx, t))
    inside = ""
    if g["car"]:
        inside = draw_g(ctx, g, t)
    L.append(gcar_svg(ctx, t, inside))
    if g["car"]:
        sx_, sy_ = gcar_pt(52, -160, t)
        L.append(arm(g["x"] + 70, g["y"] + 40, sx_, sy_, "#7a4ccc", 12, 18) + hand(sx_, sy_, GFILL, 15))
    # hubcap (popped, rolling away behind)
    if T_HOOD + 0.05 <= t < T_HUB0:
        x0, y0 = gcar_pt(120, -44, T_HOOD)
        if t < T_HUB0:
            p = seg(t, T_HOOD + 0.05, T_HOOD + 1.1)
            x = lerp(x0, -520, p)
            y = lerp(y0, CARY - 19, cl(p * 3)) - (4 * 90 * cl(p * 3) * (1 - cl(p * 3)))
            L.append(hubcap_svg(x, y, -x * 3))
        else:
            p = seg(t, T_HUB0, T_HUB1)
            x = lerp(-420, g["x"] - 6, eout(p))
            if t < T_HUB1:
                L.append(hubcap_svg(x, STAND - 19, x * 3))
            else:
                k = seg(t, T_HUB1, T_HUBSPIN1)
                wob = math.cos((t - T_HUB1) * (16 + 30 * k))
                L.append(hubcap_svg(x, STAND - 19 + 12 * k, (t - T_HUB1) * 400, (1 - 0.85 * k) * wob if k < 1 else 0.15))
    hub_front = ""
    if t >= T_HUB0:
        p = seg(t, T_HUB0, T_HUB1)
        x = lerp(-420, g["x"] + 10, eout(p))
        if t < T_HUB1:
            hub_front = hubcap_svg(x, STAND + 6, x * 3)
        else:
            k = seg(t, T_HUB1, T_HUBSPIN1)
            wob = math.cos((t - T_HUB1) * (16 + 30 * k))
            hub_front = hubcap_svg(x, STAND + 6 + 10 * k, (t - T_HUB1) * 400, (1 - 0.85 * k) * wob if k < 1 else 0.15)
    # steering wheel flying to grumpo's head
    if t >= T_STEER0:
        p = seg(t, T_STEER0, T_STEER1)
        x0, y0 = gcar_pt(52, -160, T_STEER0)
        x1, y1 = g["x"], g["y"] - GR * g["sy"] - 6
        if p < 1:
            x, y = arc_pt((x0, y0), (x1, y1), p, 300)
            L.append(steer_svg(x, y, 720 * p))
    # hose + wand (behind the characters' hands)
    via = None
    if T_NGRAB + 0.1 <= t < 7.5 and n["hands"][0]:
        via = n["hands"][0]
    L.append(hose_svg(w, via))
    # characters
    g_late = T_SCRUB1 <= t < 15.3 or t >= 17.0
    if not g["car"] and not g_late:
        L.append(g_body(ctx, g, t))
    L.append(n_body(ctx, n, t))
    # foam on nibbo
    if n["foam"] > 0 or n.get("popp", 0) > 0:
        pp = n.get("popp", 0)
        if pp < 1:
            L.append(foam_svg(NSPR, NY, max(n["foam"], 1.0 if pp > 0 else 0), t, n.get("jig", 0), pp))
        if n["foam"] >= 0.98 and pp == 0:
            L.append(foam_eyes(NSPR - 10 + (4 if n.get("jig") else 0) * math.sin(t * 40), NY - 30, t))
    if g_late:
        L.append(g_body(ctx, g, t))
    # foam hat on grumpo
    if t >= T_FHAT:
        hx_, hy_ = g["x"], g["y"] - GR * g["sy"] + 4
        if t < T_FHAT + 0.01:
            pass
        L.append(foam_hat(hx_, hy_, g["rot"]))
    elif T_POP + 0.05 <= t < T_FHAT:
        p = seg(t, T_POP + 0.05, T_FHAT)
        x, y = arc_pt((NSPR - 20, NY - 140), (g["x"], g["y"] - GR + 4), p, 160)
        L.append(foam_hat(x, y, 400 * p))
    # steering wheel on head
    if t >= T_STEER1:
        L.append(steer_svg(g["x"], g["y"] - GR * g["sy"] - 2 + (0 if t < T_FHAT else -6), 8, 1.15))
    # wand
    L.append(wand_svg(w))
    # brush in grumpo's hand
    if held:
        L.append(brush_svg(bx, by, hx, hy))
    L.append(g_hands(g) if not g["car"] else "")
    L.append(n_hands(n))
    L.append(hub_front)
    # coins
    if T_COIN0 <= t < T_COIN1:
        p = seg(t, T_COIN0, T_COIN1)
        x, y = arc_pt((NX0 + 40, NY - 150), SLOT, p, 120)
        L.append(coin_svg(x, y, 900 * p, 1 - 0.3 * p))
    elif t < T_COIN0:
        hp = n["hands"][0]
        if hp:
            L.append(coin_svg(hp[0], hp[1] - 24, 0))
    if T_COINUP - 0.1 <= t < T_FLICK0 + 0.08:
        hp = n["hands"][1]
        if hp:
            L.append(coin_svg(hp[0], hp[1] - 26, 0, 1.1))
    if T_FLICK0 + 0.08 <= t < T_FLICK1:
        p = seg(t, T_FLICK0 + 0.08, T_FLICK1)
        x, y = arc_pt((NSPR + 80, NY - 186), SLOT, p, 110)
        L.append(coin_svg(x, y, 900 * p, 1.1 - 0.4 * p))

    # ---------------- jet
    if w["fire"]:
        ex, ey, hit = jet_end(w, g, n, t)
        L.append(jet_svg(w, ex, ey, t, w["fire"] == 2))
    if w["drib"] > 0:
        L.append(dribble_svg(w, t, w["drib"]))

    # ---------------- effects
    FX = []
    if t < 0.55:
        FX.append(speed_lines(gx_ - 240, CARY - 120, 0, 0.9 * (1 - seg(t, 0.3, 0.55))))
    if T_ARR - 0.1 <= t < T_ARR + 0.4:
        FX.append(dust(gx_ + 170, CARY - 20, seg(t, T_ARR - 0.1, T_ARR + 0.4), 6, 140, "#9c7046", "#5a3a20"))
    if 0.05 <= t < 0.7:
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, 0.05, 0.7)))
    if T_BOLT <= t < T_BOLT + 0.25:
        x0, y0 = gcar_pt(190, -60, T_BOLT)
        FX.append(impact(x0, y0, seg(t, T_BOLT, T_BOLT + 0.25)))
    if T_HOP1 <= t < T_HOP1 + 0.3:
        FX.append(dust(GX0, STAND - 20, seg(t, T_HOP1, T_HOP1 + 0.3), 5, 110))
    if 1.05 <= t < 1.55:
        FX.append(bolt(g["x"] + 120, g["y"] - 40, n["x"] - 110, n["y"] - 40, seg(t, 1.05, 1.55), t))
    if T_COIN1 <= t < T_COIN1 + 0.3:
        FX.append(impact(SLOT[0], SLOT[1], seg(t, T_COIN1, T_COIN1 + 0.3)))
        FX.append(burst_lines(BOXX, 1030, seg(t, T_COIN1, T_COIN1 + 0.3), 70, 120, 8, "#5fff7a", 6))
    if T_GRAB + 0.1 <= t < T_SLIP:
        FX.append(sweat(g["x"] - 100, g["y"] - 100, (t * 3) % 1, 1.0))
        FX.append(sweat(n["x"] + 90, n["y"] - 90, (t * 3 + 0.5) % 1, 0.9))
    if T_SLIP <= t < T_SLIP + 0.3:
        FX.append(impact((GT + NX0) / 2, 1250, seg(t, T_SLIP, T_SLIP + 0.3)))
    if 4.3 <= t < 7.3:
        FX.append(wet_drips(g["x"], g["y"], t))
    if 4.8 <= t < 6.6:
        FX.append(wet_drips(n["x"], n["y"], t + 0.3, 2))
    FX.append(drops_fall(380, 720, CEIL + 20, t, 4.9, 5.3, 16, 4))
    if T_NHIT + 0.2 <= t < 5.4:
        FX.append(stars_ring(n["x"], n["y"] - 140, t, 60))
    if T_IDEA <= t < T_IDEA + 0.6:
        FX.append(symbol(g["x"], g["y"] - 185, "!", seg(t, T_IDEA - 0.05, T_IDEA + 0.6), "#ff8a00"))
    if 6.05 <= t < 6.5:
        nz = nozzle(w)
        FX.append(f'<circle cx="{nz[0]:.1f}" cy="{nz[1] - 30*seg(t,6.05,6.5):.1f}" r="{10 + 16*seg(t,6.05,6.5):.1f}" fill="#f4f4f4" opacity="{0.8*(1-seg(t,6.05,6.5)):.2f}"/>')
    if 6.95 <= t < T_YANK:
        FX.append(symbol(n["x"], n["y"] - 160, "!", seg(t, 6.9, 7.5)))
    if T_FIRE <= t < T_CEIL:
        FX.append(speed_lines(g["x"], g["y"] + 150, 90, 0.85))
    if T_CEIL <= t < T_CEIL + 0.3:
        FX.append(impact(g["x"], CEIL + 4, seg(t, T_CEIL, T_CEIL + 0.3)))
    if T_HOOD <= t < T_HOOD + 0.3:
        FX.append(impact(GHOOD[0], GHOOD[1] + GR, seg(t, T_HOOD, T_HOOD + 0.3)))
    if T_HOOD + 0.15 <= t < T_SLIDE0:
        FX.append(stars_ring(g["x"], g["y"] - 150, t, 75))
    if T_SLIDE1 <= t < T_SLIDE1 + 0.3:
        FX.append(dust(GX0, STAND - 20, seg(t, T_SLIDE1, T_SLIDE1 + 0.3), 5, 110, "#e8f6ff", "#8fbadc"))
    if T_SCRUB0 <= t < 12.2:
        rnd = random.Random(int(t * 30))
        for k in range(4):
            q = ((t * 3 + k / 4) % 1)
            FX.append(f'<circle cx="{hx + rnd.uniform(-60,60):.1f}" cy="{hy - 80*q:.1f}" r="{8 + 10*q:.1f}" fill="#ffffff" stroke="#bcd8ec" stroke-width="3" opacity="{1-q:.2f}"/>')
    if T_ZERO <= t < T_ZERO + 0.6:
        FX.append(symbol(BOXX, 960, "!", seg(t, T_ZERO, T_ZERO + 0.6)))
    if T_ZERO + 0.05 <= t < T_SHAKE0 + 0.2:
        FX.append(symbol(g["x"], g["y"] - 190, "?", seg(t, T_ZERO + 0.05, T_SHAKE0 + 0.2), "#3a7ad8"))
    if T_EYE - 0.3 <= t < T_EYE:
        nz = nozzle(w)
        p = seg(t, T_EYE - 0.3, T_EYE)
        FX.append(f'<path d="M{nz[0]:.1f} {nz[1] + 2 + 6*p:.1f} q{7+5*p:.1f} 12 0 {16+6*p:.1f} q{-7-5*p:.1f} -4 0 {-16-6*p:.1f}z" fill="#bfe9ff" stroke="#3f8fc8" stroke-width="2.5"/>')
    if T_EYE <= t < T_EYE + 0.3:
        FX.append(burst_lines(g["x"] - 34, g["y"] + 16, seg(t, T_EYE, T_EYE + 0.3), 20, 60, 8, "#bfe9ff", 5))
    if T_POP <= t < T_POP + 0.3:
        FX.append(burst_lines(NSPR, NY - 30, seg(t, T_POP, T_POP + 0.3), 120, 200, 10, "#ffffff", 7))
    if T_COINUP <= t < T_COINUP + 0.6:
        hp = n["hands"][1]
        if hp:
            FX.append(glint(hp[0] + 20, hp[1] - 50, seg(t, T_COINUP, T_COINUP + 0.6), 0.9))
    if T_BEG0 <= t < T_BEG1:
        for k in range(2):
            q = ((t * 1.5 + k / 2) % 1)
            FX.append(f'<g transform="translate({g["x"] + 60 + 40*k:.1f} {g["y"] - 150 - 60*q:.1f}) scale({0.6+0.3*q:.2f})" opacity="{1-q:.2f}">'
                      f'<path d="M0 14 C -24 -4 -20 -24 -8 -24 C -2 -24 0 -18 0 -16 C 0 -18 2 -24 8 -24 C 20 -24 24 -4 0 14Z" fill="#ff5a7e" stroke="{OL}" stroke-width="4"/></g>')
    if T_FLICK1 <= t < T_FLICK1 + 0.3:
        FX.append(impact(SLOT[0], SLOT[1], seg(t, T_FLICK1, T_FLICK1 + 0.3)))
        FX.append(burst_lines(BOXX, 1030, seg(t, T_FLICK1, T_FLICK1 + 0.3), 70, 120, 8, "#5fff7a", 6))
    if T_CHEER <= t < 17.0:
        FX.append(star_twinkle(g["x"] - 140, g["y"] - 200, seg(t, T_CHEER, 17.0)))
        FX.append(star_twinkle(g["x"] + 150, g["y"] - 180, seg(t, T_CHEER + 0.1, 17.0)))
    if T_BLAST0 <= t < T_BLAST1:
        # mud chunks flying off
        rnd = random.Random(int(t * 12))
        for k in range(3):
            q = ((t * 4 + k / 3) % 1)
            ex, ey, hit = jet_end(w, g, n, t)
            a = math.radians(rnd.uniform(200, 320))
            FX.append(mud_blob(ex + math.cos(a) * 160 * q - 60 * q, ey + math.sin(a) * 120 * q + 200 * q * q, 12 * (1 - q * 0.5), 1.0, k + int(t * 12)))
    if T_CREAK <= t < T_CREAK + 0.5:
        FX.append(symbol(gx_ + 20, CARY - 330, "?", seg(t, T_CREAK, T_CREAK + 0.6), "#3a7ad8"))
    if T_RWHEEL <= t < T_RWHEEL + 0.6:
        FX.append(symbol(g["x"], g["y"] - 185, "!", seg(t, T_RWHEEL, T_RWHEEL + 0.6)))
    if T_COLL + 0.15 <= t < T_COLL + 0.8:
        FX.append(dust(gx_, CARY - 20, seg(t, T_COLL + 0.15, T_COLL + 0.8), 9, 300, "#d0c0a8", "#8a7a5a"))
    if T_COLL + 0.15 <= t < T_COLL + 0.45:
        FX.append(impact(gx_, CARY - 60, seg(t, T_COLL + 0.15, T_COLL + 0.45)))
    if T_STEER1 <= t < T_STEER1 + 0.3:
        FX.append(impact(g["x"], g["y"] - GR - 20, seg(t, T_STEER1, T_STEER1 + 0.3)))
    if T_STEER1 + 0.1 <= t < 23.0:
        FX.append(stars_ring(g["x"], g["y"] - 175, t, 80))
    if T_SIGH <= t < T_SIGH + 0.7:
        FX.append(puff_lines(g["x"] + 40, g["y"] + 70, seg(t, T_SIGH, T_SIGH + 0.7), 20))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#78bdf5"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Only 1 car wash,", "WHO GOES FIRST?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    _compute_wash()
    sfx(0.0, "tire_screech", 0.9, 1.0); sfx(0.02, "engine", 0.6, 0.9)
    sfx(0.08, "gasp", 0.5, 1.8)
    sfx(T_ARR, "thud", 0.6, 0.9); sfx(T_ARR + 0.02, "squish", 0.5, 0.7)
    sfx(T_BOLT, "tink", 0.8, 1.1); sfx(T_BOLT + 0.3, "tink", 0.4, 1.4); sfx(T_BOLT + 0.42, "clatter", 0.3, 1.6)
    sfx(T_HOP0, "hop", 0.6, 0.9); sfx(T_HOP0 + 0.05, "whoosh", 0.4, 1.2)
    sfx(T_CHUNK, "squish", 0.5, 1.2); sfx(T_CHUNK + 0.4, "plop", 0.4, 1.0)
    sfx(T_HOP1, "thud", 0.6, 1.1)
    sfx(1.08, "grumble", 0.6, 0.9)
    for k in range(4):
        sfx(1.32 + k * 0.06, "tap", 0.4, 1.0)
    sfx(1.1, "zap", 0.35, 1.4)
    sfx(1.12, "raspberry" if False else "pfft", 0.5, 1.8)
    sfx(T_COIN0, "flick", 0.6, 1.2); sfx(T_COIN0 + 0.05, "whoosh", 0.3, 2.0)
    sfx(T_COIN1, "coin", 0.9, 1.0); sfx(T_COIN1 + 0.05, "beep", 0.6, 1.2); sfx(T_COIN1 + 0.1, "pump", 0.6, 1.0)
    sfx(T_SPRAY0, "spray", 0.9, 1.0); sfx(T_SPRAY0 + 0.2, "splash_small", 0.4, 1.3)
    sfx(2.3, "shine", 0.5, 1.4)
    sfx(2.5, "zoom", 0.5, 1.2)
    sfx(T_GRAB, "glove_catch", 0.6, 1.0); sfx(T_GRAB + 0.05, "glove_catch", 0.5, 1.4)
    sfx(2.75, "strain", 0.7, 0.9); sfx(2.95, "strain", 0.6, 1.7)
    for k in range(5):
        sfx(2.8 + k * 0.15, "squeak", 0.25, 1.2 + 0.2 * (k % 2))
    sfx(T_SLIP, "squeak_slide", 0.7, 1.0); sfx(T_SLIP + 0.02, "whoosh", 0.5, 1.1)
    sfx(3.82, "thud", 0.6, 1.1); sfx(3.85, "thud", 0.5, 1.5)
    sfx(T_SLIP + 0.05, "spray", 1.0, 1.05); sfx(4.4, "spray", 0.8, 1.15); sfx(5.0, "spray", 0.7, 1.1)
    sfx(T_JHIT, "splash", 0.9, 1.0); sfx(T_JHIT + 0.05, "yelp", 0.6, 0.9)
    sfx(T_NHIT, "splash", 0.8, 1.3); sfx(T_NHIT + 0.03, "yelp", 0.5, 1.9); sfx(T_NHIT + 0.05, "spin_up", 0.4, 1.5)
    sfx(4.9, "rain", 0.6, 1.0)
    sfx(5.2, "drip", 0.4, 1.0); sfx(5.35, "drip", 0.35, 1.3)
    sfx(5.65, "sputter", 0.4, 1.3)
    sfx(T_CATCH, "glove_catch", 0.6, 1.3); sfx(T_CATCH + 0.05, "cool", 0.4, 1.0)
    sfx(6.1, "blow", 0.5, 1.6)
    sfx(T_IDEA - 0.03, "ding", 0.6, 1.4)
    sfx(6.4, "zoom", 0.6, 1.0); sfx(T_SNATCH, "glove_catch", 0.7, 1.0); sfx(T_SNATCH + 0.03, "gasp", 0.5, 1.8)
    sfx(6.95, "laugh", 0.4, 0.8)
    sfx(T_NGRAB + 0.1, "glove_catch", 0.5, 1.5)
    sfx(T_YANK, "peg_yank", 0.7, 1.0); sfx(T_YANK + 0.02, "whoosh", 0.4, 1.6)
    sfx(T_FIRE, "spray", 1.0, 0.7); sfx(T_FIRE + 0.01, "launch", 0.9, 1.0); sfx(T_FIRE + 0.03, "yelp", 0.7, 0.85)
    sfx(T_CEIL, "bonk", 1.0, 0.8); sfx(T_CEIL + 0.02, "clank", 0.5, 1.2)
    sfx(7.8, "fall_whistle", 0.5, 1.5)
    sfx(7.9, "laugh", 0.6, 1.7)
    sfx(T_HOOD, "metal_crash", 0.8, 1.2); sfx(T_HOOD + 0.01, "thud", 0.9, 0.7); sfx(T_HOOD + 0.02, "sproing", 0.6, 1.0)
    sfx(T_HOOD + 0.05, "cork_pop", 0.6, 1.4); sfx(T_HOOD + 0.08, "tink", 0.6, 1.2)
    sfx(T_HOOD + 0.45, "clatter", 0.5, 1.2); sfx(T_HOOD + 0.6, "coin_roll", 0.6, 0.6)
    sfx(T_HOOD + 0.25, "tweet", 0.45, 1.3); sfx(8.8, "tweet", 0.4, 1.5)
    sfx(T_NCATCH, "glove_catch", 0.5, 1.4)
    sfx(T_NSPRAY0, "spray", 0.8, 1.05); sfx(9.6, "spray", 0.7, 1.1); sfx(10.2, "spray", 0.6, 1.08)
    sfx(9.3, "splash_small", 0.4, 1.3); sfx(9.7, "shine", 0.5, 1.5)
    sfx(T_SLIDE0, "squeak_slide", 0.6, 0.8); sfx(T_SLIDE1, "thud", 0.6, 1.1)
    sfx(T_BRUSH, "clack", 0.5, 1.2)
    for k in range(4):
        sfx(T_SNEAK0 + 0.05 + k * 0.19, "tiptoe", 0.5, 1.0)
    sfx(T_SNEAK0 + 0.1, "sneak", 0.4, 1.2)
    for k in range(5):
        sfx(T_SCRUB0 + k * 0.2, "scrub", 0.8, 1.0 + 0.05 * k)
    sfx(T_SCRUB0 + 0.1, "bubbles", 0.7, 1.0); sfx(T_SCRUB0 + 0.6, "foam_blast", 0.5, 1.4)
    sfx(11.1, "mff", 0.5, 1.6)
    sfx(T_NDROP, "clatter", 0.4, 1.4)
    sfx(T_TAKE, "glove_catch", 0.5, 1.1)
    sfx(12.4, "laugh", 0.5, 0.85)
    sfx(T_TRIG, "spray", 0.6, 1.0)
    sfx(T_ZERO, "power_off", 0.6, 1.0); sfx(T_ZERO + 0.02, "pfft", 0.8, 0.9); sfx(T_ZERO + 0.05, "error_beep", 0.5, 1.0)
    for k in range(4):
        sfx(T_SHAKE0 + k * 0.13, "rub_squeak", 0.35, 1.3)
    sfx(13.4, "sputter", 0.4, 1.0)
    sfx(13.6, "drip", 0.4, 0.9)
    sfx(T_PEEK, "suspense", 0.4, 1.4)
    sfx(T_EYE, "splash_small", 0.9, 1.4); sfx(T_EYE + 0.04, "yelp", 0.6, 1.0)
    sfx(13.45, "laugh", 0.3, 1.9)
    sfx(14.3, "bubbles", 0.5, 1.3)
    sfx(T_POP, "pop", 0.9, 0.9); sfx(T_POP + 0.02, "foam_blast", 0.7, 1.0); sfx(T_POP + 0.05, "boing", 0.4, 1.5)
    sfx(T_FHAT, "squish", 0.6, 1.3)
    sfx(T_COINUP, "ding", 0.7, 1.8); sfx(T_COINUP + 0.02, "shine", 0.5, 1.3)
    sfx(T_BEG0, "gasp", 0.5, 1.0)
    sfx(T_BEG0 + 0.2, "squeak", 0.4, 1.8); sfx(15.6, "squeak", 0.35, 2.0)
    sfx(15.4, "mumble", 0.4, 1.7)
    sfx(15.9, "innocent_whistle", 0.4, 1.3)
    sfx(T_FLICK0 + 0.08, "flick", 0.6, 1.2)
    sfx(T_FLICK1, "coin", 0.9, 1.0); sfx(T_FLICK1 + 0.05, "beep", 0.6, 1.2); sfx(T_FLICK1 + 0.1, "pump", 0.6, 1.0)
    sfx(T_CHEER, "cheer", 0.6, 1.0); sfx(T_CHEER + 0.02, "hop", 0.5, 1.0); sfx(T_CHEER + 0.3, "hop", 0.5, 1.1)
    sfx(T_GRAB2 + 0.1, "glove_catch", 0.5, 1.0)
    sfx(T_BLAST0, "spray", 1.0, 0.75); sfx(T_BLAST0 + 0.6, "spray", 0.9, 0.8); sfx(T_BLAST0 + 1.2, "spray", 0.9, 0.78); sfx(T_BLAST0 + 1.8, "spray", 0.8, 0.82)
    sfx(T_BLAST0 + 0.05, "laugh", 0.6, 0.8)
    for k in range(len(GMUD)):
        tw = GMUD_T[k]
        if tw and tw > T_BLAST0:
            sfx(tw, "splat", 0.35, 1.0 + 0.04 * (k % 5))
    sfx(T_BUMPER, "clank", 0.6, 1.3); sfx(T_BUMPER + 0.35, "clatter", 0.4, 1.3)
    sfx(T_BLAST1, "sputter", 0.5, 1.0)
    sfx(T_PROUD, "shine", 0.6, 1.2); sfx(T_PROUD + 0.05, "ahh", 0.4, 0.9)
    sfx(T_CREAK, "door_creak", 0.7, 0.9)
    sfx(T_BOLT2, "tink", 0.7, 1.0); sfx(T_BOLT2 + 0.35, "tink", 0.4, 1.3)
    sfx(T_SAG, "creak", 0.7, 0.7)
    sfx(T_RWHEEL, "cork_pop", 0.6, 0.8); sfx(T_RWHEEL + 0.05, "ball_roll", 0.6, 0.8)
    sfx(T_FWHEEL, "cork_pop", 0.6, 0.9); sfx(T_FWHEEL + 0.05, "ball_roll", 0.6, 0.9)
    sfx(T_COLL + 0.15, "metal_crash", 1.0, 0.8); sfx(T_COLL + 0.17, "thud", 0.9, 0.6); sfx(T_COLL + 0.25, "clatter", 0.7, 1.0)
    sfx(T_WSH + 0.3, "glass_clang", 0.8, 1.0)
    sfx(T_STEER0, "sproing", 0.7, 1.2); sfx(T_STEER0 + 0.05, "whoosh", 0.4, 1.3)
    sfx(T_STEER1, "bonk", 0.9, 1.0); sfx(T_STEER1 + 0.02, "clack", 0.5, 1.0)
    sfx(T_STEER1 + 0.2, "tweet", 0.4, 1.4)
    sfx(T_HUB0, "coin_roll", 0.6, 0.7)
    sfx(T_HUB1, "plate_spin", 0.8, 0.9)
    sfx(T_GIG, "laugh", 0.4, 1.9)
    sfx(T_SIGH, "sigh", 0.6, 0.9)
    sfx(25.05, "drip", 0.5, 1.0)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
