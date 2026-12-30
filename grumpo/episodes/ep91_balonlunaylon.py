"""Grumpo & Nibbo — Episode 91: Bubble wrap war (moving-day living room, 60 fps).

1 thing, 2 people: ONE sheet of bubble wrap (32 bubbles) pulled out of a moving box - who gets to pop it?
Structure S (fragile prize) + counter BUBBLES 32 -> 0: every fight destroys more of the prize -
  1. tug of war -> the stretch rips a chain of pops through the middle (32 -> 24); both freeze.
  2. careful single pops turn into an accelerating pop duel (24 -> 9); they stop and glare.
  3. Grumpo wrings the sheet like a towel, Nibbo holds the other end -> BRRRAP (9 -> 1),
     the twisted sheet recoils and spins them both to the floor.
  The LAST bubble is indestructible for Grumpo: finger press (boing), full-weight sit (it launches him),
  slamming the heaviest moving box (dumbbell icon) on it - box crushed flat, bubble pristine.
End (Nibbo wins): Grumpo flings the sheet away in disgust; it lands at Nibbo's feet, one fingertip: POP.
Grumpo turns, deflates flat on the floor; a packing peanut drops on him; Nibbo raises the sheet, winks.
Hook: "Bubble wrap war:" / "LAST BUBBLE!"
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








# ================================================================ EPISODE 91
rnd = random.Random(91)

FLOOR = 1400.0
STAND = FLOOR - 14
GY = STAND - GR
NY = STAND - NR
SHEET_Y = 1244.0
NC, NRW = 6, 4
NB_ALL = NC * NRW
LAST = 1 * NC + 1          # row 1, col 1
CARD_W = 300.0
FLOOR_CARD_Y = FLOOR - 26
BOX_W, BOX_H = 150.0, 120.0
HBX = 175.0                # heavy box home x


def bid(c, r):
    return r * NC + c


# ---- timeline
T_CHAIN = 1.10
T_FREEZE = 1.65
T_EASE0, T_EASE1 = 1.95, 2.35
T_DUEL = 2.35
T_STOP = 5.05
T_GRAB2 = 5.90
T_TW0, T_TW1 = 6.25, 7.25
T_REC = 7.25
T_LANDC = 8.15
T_FALL = 7.95
T_GLINT = 8.60
T_DIVE = 8.85
T_DLAND = 9.10
T_NBONK = 9.15
T_PRESS0, T_PRESS1, T_PREL = 9.50, 9.72, 9.98
T_SITH = 10.30
T_SIT = 10.65
T_PUSHB = 11.35
T_GLAND2 = 11.70
T_WALK0 = 11.70
T_LIFT0, T_LIFT1 = 12.25, 12.60
T_CARRY1 = 13.00
T_SLAM = 13.10
T_REVEAL = 13.55
T_BOXLAND = 13.95
T_GRABS = 14.30
T_FLING0, T_FLING1 = 14.50, 15.15
T_NREACH = 15.30
T_NPOP = 15.60
T_HEAR = 16.00
T_TURN1 = 16.45
T_COLL0, T_COLL1 = 17.00, 17.40
T_TROPHY = 17.55
T_WINK = 18.10
T_PEANUT = 18.15
DUR = 19.0

# ---- pop schedule
POP = {}
_b1 = [(2, 0), (3, 1), (2, 2), (3, 3), (3, 0), (2, 1), (3, 2), (2, 3)]
for k, (c, r) in enumerate(_b1):
    POP[bid(c, r)] = T_CHAIN + 0.07 + k * 0.055
G_POPS = [(0, 0), (1, 2), (0, 3), (1, 0), (0, 2)]
N_POPS = [(5, 0), (4, 1), (5, 3), (4, 2), (5, 2)]
_duel = []
gi = ni = 0
tt = 2.75
gaps = [0.42, 0.33, 0.28, 0.24, 0.21, 0.19, 0.17, 0.16, 0.15]
for k in range(10):
    if k % 2 == 0:
        c, r = G_POPS[gi]; gi += 1; who = "g"
    else:
        c, r = N_POPS[ni]; ni += 1; who = "n"
    POP[bid(c, r)] = tt
    _duel.append((tt, who, bid(c, r)))
    if k < len(gaps):
        tt += gaps[k]
_rest = [i for i in range(NB_ALL) if i not in POP and i != LAST]
for k, i in enumerate(sorted(_rest, key=lambda i: abs(i % NC - 2.5))):
    POP[i] = 6.45 + k * 0.15
POP[LAST] = T_NPOP
G_DUEL = [(a, i) for a, w, i in _duel if w == "g"]
N_DUEL = [(a, i) for a, w, i in _duel if w == "n"]


def remaining(t):
    return sum(1 for i in range(NB_ALL) if POP[i] > t)


def last_pop_before(t):
    best = None
    for v in POP.values():
        if v <= t and (best is None or v > best):
            best = v
    return best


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


# ---------------------------------------------------------------- Grumpo / Nibbo base x (needed by sheet)
def g_x_base(t):
    if t < T_CHAIN:
        return 300 + 7 * math.sin(t * 9)
    if t < T_FREEZE:
        return 300 - 14 * eout(seg(t, T_CHAIN, T_FREEZE))
    if t < T_EASE1:
        return lerp(286, 312, eio(seg(t, T_EASE0, T_EASE1)))
    if t < T_REC:
        return 312 + (8 * math.sin((t - T_TW0) * 14) if t > T_TW0 else 0)
    return 312


def n_x_base(t):
    if t < T_CHAIN:
        return 800 - 7 * math.sin(t * 9 + 1.2)
    if t < T_FREEZE:
        return 800 + 14 * eout(seg(t, T_CHAIN, T_FREEZE))
    if t < T_EASE1:
        return lerp(814, 790, eio(seg(t, T_EASE0, T_EASE1)))
    if t < T_REC:
        return 790 - 30 * eio(seg(t, T_TW0, T_TW1)) - (6 * math.sin((t - T_TW0) * 14) if t > T_TW0 else 0)
    return 790


# ---------------------------------------------------------------- held sheet geometry
def held_geom(t):
    gx, nx = g_x_base(t), n_x_base(t)
    L = (gx + 114, SHEET_Y - 4)
    R = (nx - 100, SHEET_Y)
    h, sag, tw = 150.0, 0.0, 0.0
    if t < T_CHAIN:
        h = 150 - 14 * seg(t, 0, 0.5) - 4 * abs(math.sin(t * 9))
    elif t < T_FREEZE:
        h = 136 + 6 * seg(t, T_CHAIN, T_FREEZE)
        sag = 22 * eout(seg(t, T_CHAIN, T_CHAIN + 0.4))
    elif t < T_GRAB2:
        h = 146
        sag = lerp(22, 38, seg(t, T_EASE0, T_EASE1))
    else:
        p = eio(seg(t, T_TW0, T_TW1))
        tw = p
        sag = lerp(38, 0, eio(seg(t, T_GRAB2, T_TW0)))
        h = 146
        L = (L[0] + 8 * eio(seg(t, T_GRAB2, T_TW0)), L[1])
    return L, R, h, sag, tw


def held_pt(geom, u, v):
    L, R, h, sag, tw = geom
    x = lerp(L[0], R[0], u)
    y = lerp(L[1], R[1], u) + sag * 4 * u * (1 - u)
    hh = h / 2 * (1 - tw * (0.72 + 0.16 * math.sin(math.pi * u)))
    return x, y + (v - 0.5) * 2 * hh, hh


def bubble_held(geom, i):
    c, r = i % NC, i // NC
    return held_pt(geom, (c + 0.5) / NC, (r + 0.5) / NRW)


def bubble_svg(x, y, rx, ry, popped, dome=0.0, squash=0.0):
    if popped:
        k = min(rx, ry)
        return (f'<path d="M{x-rx*0.8:.1f} {y:.1f} l{rx*0.35:.1f} {-k*0.3:.1f} l{rx*0.3:.1f} {k*0.45:.1f} l{rx*0.3:.1f} {-k*0.5:.1f} l{rx*0.3:.1f} {k*0.4:.1f} l{rx*0.3:.1f} {-k*0.3:.1f}" '
                f'fill="none" stroke="#8cc4e2" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>')
    if dome > 0:
        hgt = dome * (1 - 0.82 * squash)
        wid = rx * (1 + 0.35 * squash)
        return (f'<path d="M{x-wid:.1f} {y:.1f} Q {x-wid:.1f} {y-hgt*1.25:.1f} {x:.1f} {y-hgt*1.25:.1f} Q {x+wid:.1f} {y-hgt*1.25:.1f} {x+wid:.1f} {y:.1f} Z" '
                f'fill="#f2fbff" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                f'<ellipse cx="{x-wid*0.35:.1f}" cy="{y-hgt*0.8:.1f}" rx="{wid*0.22:.1f}" ry="{max(1.5, hgt*0.22):.1f}" fill="#ffffff"/>'
                f'<path d="M{x-wid*0.8:.1f} {y-2:.1f} Q {x:.1f} {y+4:.1f} {x+wid*0.8:.1f} {y-2:.1f}" fill="none" stroke="#8cc4e2" stroke-width="3"/>')
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#f2fbff" stroke="#6aa8cc" stroke-width="2.6"/>'
            f'<ellipse cx="{x+rx*0.18:.1f}" cy="{y+ry*0.22:.1f}" rx="{rx*0.62:.1f}" ry="{ry*0.5:.1f}" fill="#d4eefb"/>'
            f'<ellipse cx="{x-rx*0.32:.1f}" cy="{y-ry*0.35:.1f}" rx="{rx*0.3:.1f}" ry="{ry*0.22:.1f}" fill="#ffffff"/>')


def pop_fx(x, y, t, tp, s=1.0):
    p = (t - tp) / 0.2
    if p <= 0 or p >= 1:
        return ""
    return burst_lines(x, y, p, 6 * s, 34 * s, 8, "#ffffff", 4 * s) + (
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{(4+16*p)*s:.1f}" fill="none" stroke="#bff0ff" stroke-width="{3*s:.1f}" opacity="{1-p:.2f}"/>')


def held_sheet_svg(geom, t):
    L, R, h, sag, tw = geom
    n = 18
    top, bot = [], []
    for k in range(n + 1):
        u = k / n
        x, y, hh = held_pt(geom, u, 0.5)
        top.append((x, y - hh))
        bot.append((x, y + hh))
    pts = top + bot[::-1]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    o = [f'<path d="{d}" fill="#cdeefc" fill-opacity="0.86" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>']
    o.append('<path d="M' + " L".join(f"{x:.1f} {y+5:.1f}" for x, y in top) + '" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.8"/>')
    cw = abs(R[0] - L[0]) / NC
    for i in range(NB_ALL):
        x, y, hh = bubble_held(geom, i)
        ry = hh * 2 / NRW * 0.36
        rx = cw * 0.36
        o.append(bubble_svg(x, y, rx, max(2.0, ry), POP[i] <= t))
    if tw > 0.04:
        m = int(5 + 9 * tw)
        for k in range(m):
            u = (k + 0.5) / m
            x0, y0, hh = held_pt(geom, u, 0.0)
            x1, y1, _ = held_pt(geom, min(1, u + 0.06 * tw), 1.0)
            o.append(f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="#5f97bb" stroke-width="{3+3*tw:.1f}" stroke-linecap="round" opacity="{0.5+0.4*tw:.2f}"/>')
    for i in range(NB_ALL):
        if 0 <= t - POP[i] < 0.2:
            x, y, hh = bubble_held(geom, i)
            o.append(pop_fx(x, y, t, POP[i], 0.9))
    return "".join(o)


def card_bubble_local(i, w, h):
    c, r = i % NC, i // NC
    return -w / 2 + (c + 0.5) * w / NC, -h / 2 + (r + 0.5) * h / NRW


def card_svg(cx, cy, w, h, rot, t, squash=0.0, flap=0.0):
    o = [f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.1f})">']
    f = flap
    d = (f"M{-w/2:.1f} {-h/2 + f*10:.1f} Q 0 {-h/2 - f*18:.1f} {w/2:.1f} {-h/2 + f*10:.1f} "
         f"L{w/2:.1f} {h/2 - f*6:.1f} Q 0 {h/2 + f*14:.1f} {-w/2:.1f} {h/2 - f*6:.1f} Z")
    o.append(f'<path d="{d}" fill="#cdeefc" fill-opacity="0.9" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M{-w/2+8:.1f} {-h/2+6:.1f} H{w/2-8:.1f}" stroke="#ffffff" stroke-width="3.5" opacity="0.8"/>')
    dome_last = ""
    for i in range(NB_ALL):
        x, y = card_bubble_local(i, w, h)
        rx, ry = w / NC * 0.36, max(2.0, h / NRW * 0.36)
        if i == LAST and POP[i] > t:
            dome_last = bubble_svg(x, y + ry * 0.4, rx * 1.2, ry, False, dome=rx * 1.25, squash=squash)
            continue
        o.append(bubble_svg(x, y, rx, ry, POP[i] <= t))
    o.append(dome_last)
    o.append('</g>')
    return "".join(o)


def card_last_world(cx, cy, w, h, rot=0.0):
    x, y = card_bubble_local(LAST, w, h)
    dx, dy = rv(x, y, rot)
    return cx + dx, cy + dy


# ---------------------------------------------------------------- card (loose sheet) state
FL1 = (635.0, FLOOR_CARD_Y)          # floor spot 1 (last bubble at x~560)
FL2 = (735.0, FLOOR_CARD_Y)          # floor spot 2 (in front of Nibbo)


def card_state(t, g):
    """returns (cx, cy, w, h, rot, flap) or None while the sheet is held."""
    if t < T_REC:
        return None
    if t < T_LANDC:
        p = seg(t, T_REC, T_LANDC)
        if p < 0.4:
            q = eout(p / 0.4)
            cx, cy = lerp(550, 575, q), lerp(1240, 990, q)
        else:
            q = eio((p - 0.4) / 0.6)
            cx, cy = lerp(575, FL1[0], q) + 40 * math.sin(q * 5) * (1 - q), lerp(990, FL1[1], q)
        h = 150 if p < 0.82 else lerp(150, 56, eio((p - 0.82) / 0.18))
        rot = 22 * math.sin(p * 9) * (1 - p)
        return cx, cy, CARD_W, h, rot, 0.6 * math.sin(t * 16) * (1 - p)
    if t < T_GRABS + 0.2:
        return FL1[0], FL1[1], CARD_W, 56, 0, 0
    if t < T_FLING1:
        p = seg(t, T_GRABS + 0.2, T_FLING1)
        if t < T_FLING0:
            q = eio(seg(t, T_GRABS + 0.2, T_FLING0))
            return lerp(FL1[0], 600, q), lerp(FL1[1], 1250, q), CARD_W, lerp(56, 110, q), -15 * q, 0.3 * q
        q = seg(t, T_FLING0, T_FLING1)
        cx = lerp(600, FL2[0], q)
        cy = lerp(1250, FL2[1], q) - 260 * 4 * q * (1 - q) * 0.9
        h = 110 if q < 0.85 else lerp(110, 56, eio((q - 0.85) / 0.15))
        rot = -15 + 375 * eout(q) if q < 0.85 else 0
        if q >= 0.85:
            rot = lerp(-15 + 375 * eout(0.85), 360, eio((q - 0.85) / 0.15))
        return cx, cy, CARD_W, h, rot, 0.5 * math.sin(t * 18) * (1 - q)
    if t < T_TROPHY:
        return FL2[0], FL2[1], CARD_W, 56, 0, 0
    p = eio(seg(t, T_TROPHY, T_TROPHY + 0.4))
    cx = lerp(FL2[0], 845, p)
    cy = lerp(FL2[1], NY - NR - 120 - 6 * math.sin((t - T_TROPHY) * 8) * p, p)
    w = lerp(CARD_W, 240, p)
    h = lerp(56, 100, p)
    return cx, cy, w, h, lerp(0, -6, p) + 3 * math.sin(t * 6) * p, 0.25 * p * math.sin(t * 7)


def dome_squash(t, g):
    """how flattened the last bubble is."""
    s = 0.0
    if T_PRESS0 <= t < T_PREL:
        s = 0.75 * eio(seg(t, T_PRESS0, T_PRESS1)) + 0.05 * math.sin(t * 50)
    elif T_PREL <= t < T_PREL + 0.4:
        s = -0.35 * math.sin(seg(t, T_PREL, T_PREL + 0.4) * math.pi * 2) * (1 - seg(t, T_PREL, T_PREL + 0.4))
    if T_SIT - 0.04 <= t < T_PUSHB:
        s = 0.92 * eout(seg(t, T_SIT - 0.04, T_SIT + 0.05)) - 0.05 * abs(math.sin(t * 30))
    elif T_PUSHB <= t < T_PUSHB + 0.45:
        q = seg(t, T_PUSHB, T_PUSHB + 0.45)
        s = 0.9 * (1 - eout(q * 2)) if q < 0.5 else -0.3 * math.sin((q - 0.5) * 2 * math.pi) * (1 - q)
    if T_SLAM - 0.02 <= t < T_REVEAL + 0.05:
        s = 0.96
    elif T_REVEAL + 0.05 <= t < T_REVEAL + 0.5:
        q = seg(t, T_REVEAL + 0.05, T_REVEAL + 0.5)
        s = 0.96 * (1 - eout(q * 2.2)) if q < 0.45 else -0.35 * math.sin((q - 0.45) / 0.55 * 2 * math.pi) * (1 - q)
    if T_NREACH + 0.15 <= t < T_NPOP:
        s = 0.5 * eio(seg(t, T_NREACH + 0.15, T_NPOP))
    return max(-0.4, min(0.98, s))


# ---------------------------------------------------------------- heavy box state
def hbox_state(t, g):
    """returns (cx, bottom_y, sy, rot, crushed)"""
    base = FLOOR - 30
    if t < T_LIFT0:
        return HBX, base, 1.0, 0.0, False
    if t < T_LIFT1:
        p = eio(seg(t, T_LIFT0, T_LIFT1))
        return lerp(HBX, g["x"], p), lerp(base, g["y"] - GR * g["sy"] + 8, p), 1.0, 4 * math.sin(t * 20) * (1 - p), False
    if t < T_CARRY1:
        return g["x"] + 6 * math.sin(t * 13), g["y"] - GR * g["sy"] + 8, 1.0, 3 * math.sin(t * 13), False
    if t < T_SLAM:
        p = ein(seg(t, T_CARRY1, T_SLAM))
        return lerp(g["x"] + 40, 560, p), lerp(GY - GR * 0.93 + 8 - 60 * math.sin(p * math.pi), STAND - 6, p), 1.0, 8 * p, False
    if t < T_REVEAL:
        p = seg(t, T_SLAM, T_SLAM + 0.12)
        sy = lerp(1.0, 0.46, eout(p)) + wob(t, T_SLAM + 0.12, 0.3, 0.04, 40)
        return 560, STAND - 6, sy, 0.0, True
    if t < T_BOXLAND:
        p = seg(t, T_REVEAL, T_BOXLAND)
        cx = lerp(560, 120, eio(p))
        by = lerp(STAND - 6, FLOOR - 30, p) - 200 * 4 * p * (1 - p)
        return cx, by, 0.46, -200 * eio(p), True
    return 120, FLOOR - 30, 0.46, -180.0, True


# ---------------------------------------------------------------- Grumpo
def jab(t, pops, rest, geom, d=0.13):
    best_w, best = 0.0, None
    for tp, i in pops:
        k = t - tp
        if -d <= k <= d * 1.2:
            w = 1 - abs(k) / (d if k < 0 else d * 1.2)
            if w > best_w:
                best_w, best = w, i
    if best is None:
        return rest, 0.0
    x, y, _ = bubble_held(geom, best)
    return (lerp(rest[0], x, eio(best_w)), lerp(rest[1], y, eio(best_w))), best_w


def g_state(t):
    g = {"x": g_x_base(t), "y": GY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "face": "glare", "look": (1, 0), "red": 0.0,
         "hands": [None, None]}
    geom = held_geom(t)
    L = geom[0]
    if t < T_CHAIN:
        g["rot"] = -11 + 3 * math.sin(t * 9)
        g["face"] = "brace" if (t % 0.5) < 0.3 else "glare"
        g["red"] = 0.15 * seg(t, 0, 1)
        g["hands"] = [(L[0] - 2, L[1] - 30), (L[0] + 2, L[1] + 32)]
        return g
    if t < T_FREEZE:
        p = seg(t, T_CHAIN, T_FREEZE)
        g["rot"] = lerp(-11, -4, p)
        g["face"] = "yelp" if p < 0.5 else "scared"
        g["look"] = (1, 0.7)
        g["hands"] = [(L[0] - 2, L[1] - 30), (L[0] + 2, L[1] + 32)]
        return g
    if t < T_DUEL:
        g["face"] = "scared" if t < T_EASE0 + 0.1 else "careful"
        g["look"] = (1, 0.7)
        g["rot"] = lerp(-4, 3, seg(t, T_EASE0, T_EASE1))
        g["y"] = GY - hop(t, T_EASE0, T_EASE0 + 0.2, 6) - hop(t, T_EASE0 + 0.2, T_EASE1, 6)
        g["hands"] = [(L[0] - 2, L[1] - 30), (L[0] + 2, L[1] + 32)]
        return g
    if t < T_STOP:
        rest = (g["x"] + 96, g["y"] + 64)
        hp, w = jab(t, G_DUEL, rest, geom)
        if t < 2.62:
            pre = eio(seg(t, T_DUEL, 2.62))
            fx, fy, _ = bubble_held(geom, G_DUEL[0][1])
            hp = (lerp(rest[0], fx - 6, pre * 0.85), lerp(rest[1], fy + 26, pre * 0.85))
        g["hands"] = [(L[0] - 2, L[1] - 28), hp]
        g["rot"] = 3 + 6 * w
        if t < 2.75:
            g["face"] = "smug"; g["look"] = (1, 0.6)
        elif t < 3.15:
            g["face"] = "bliss"
        elif t < 3.42:
            g["face"] = "glare"; g["look"] = (1, 0)
        else:
            g["face"] = "taunt" if w > 0.2 else "push"
            g["red"] = 0.12 + 0.1 * seg(t, 3.4, 5.0)
        sx_, sy_ = 1.0, 1.0
        for tp, i in G_DUEL:
            a, b = squash(t, tp, 0.18, 0.08)
            sx_, sy_ = sx_ * a, sy_ * b
        g["sx"], g["sy"] = sx_, sy_
        return g
    if t < T_GRAB2:
        g["face"] = "yelp" if t < T_STOP + 0.3 else "glare"
        g["look"] = (1, 0.7) if t < T_STOP + 0.3 else (1, -0.1)
        g["red"] = 0.25
        g["hands"] = [(L[0] - 2, L[1] - 28), (g["x"] + 96, g["y"] + 64)]
        return g
    if t < T_REC:
        p = seg(t, T_GRAB2, T_TW0)
        g["face"] = "smug" if t < T_TW0 else "push"
        g["red"] = 0.25 + 0.15 * seg(t, T_TW0, T_TW1)
        g["rot"] = -6 * p - (4 * math.sin((t - T_TW0) * 14) if t > T_TW0 else 0)
        ang = (t - T_TW0) * 20 if t > T_TW0 else 0
        r = 30
        g["hands"] = [(L[0] + r * math.cos(ang), L[1] + r * math.sin(ang)), (L[0] + r * math.cos(ang + math.pi), L[1] + r * math.sin(ang + math.pi))]
        return g
    if t < T_FALL:
        p = seg(t, T_REC, T_FALL)
        g["x"] = lerp(312, 262, eout(p))
        g["y"] = GY - hop(t, T_REC, T_FALL, 80)
        g["rot"] = -820 * eout(p)
        g["face"] = "yelp"
        g["hands"] = [(g["x"] - 150 * math.cos(t * 20), g["y"] - 60), (g["x"] + 150, g["y"] - 40)]
        return g
    if t < T_DIVE:
        g["x"] = 262
        sx_, sy_ = squash(t, T_FALL, 0.35, 0.3)
        g["sx"], g["sy"] = sx_, sy_
        g["rot"] = -820 + 0 * seg(t, T_FALL, T_FALL + 0.2)
        g["rot"] = 0
        g["face"] = "dizzy" if t < T_GLINT + 0.05 else "yelp"
        g["look"] = (1, 0.6)
        return g
    if t < T_DLAND:
        p = seg(t, T_DIVE, T_DLAND)
        g["x"] = lerp(262, 410, eio(p))
        g["y"] = GY - hop(t, T_DIVE, T_DLAND, 70)
        g["rot"] = 30 * math.sin(p * math.pi)
        g["face"] = "glare"
        g["hands"] = [None, (g["x"] + 140, g["y"] + 20)]
        return g
    if t < T_SITH:
        g["x"] = 410
        sx_, sy_ = squash(t, T_DLAND, 0.3, 0.2)
        g["sx"], g["sy"] = sx_, sy_
        bx, by = card_last_world(FL1[0], FL1[1], CARD_W, 56)
        dsq = dome_squash(t, g)
        top = by - 26 * (1 - 0.82 * max(0, dsq))
        g["rot"] = 14
        g["look"] = (1, 0.8)
        if t < T_PRESS0:
            g["face"] = "glare"
            hp = (lerp(g["x"] + 120, bx, seg(t, T_DLAND, T_PRESS0)), lerp(g["y"] + 40, top - 12, seg(t, T_DLAND, T_PRESS0)))
        elif t < T_PREL:
            g["face"] = "push"
            hp = (bx, top - 12)
            g["red"] = 0.2 * seg(t, T_PRESS0, T_PREL)
        else:
            g["face"] = "susp"
            q = seg(t, T_PREL, T_PREL + 0.2)
            hp = (bx - 10 * q, top - 14 - 30 * eout(q))
        g["hands"] = [None, hp]
        return g
    if t < T_SIT:
        p = seg(t, T_SITH, T_SIT)
        g["x"] = lerp(410, 560, eio(p))
        g["y"] = GY - hop(t, T_SITH, T_SIT, 110)
        g["face"] = "smug"
        g["look"] = (0, 1)
        return g
    if t < T_PUSHB:
        g["x"] = 560 + 2 * math.sin(t * 40)
        g["y"] = GY - 4 - 3 * abs(math.sin(t * 30))
        sx_, sy_ = squash(t, T_SIT, 0.3, 0.25)
        g["sx"], g["sy"] = sx_ * (1 + 0.04 * seg(t, T_SIT, T_PUSHB)), sy_ * (1 - 0.04 * seg(t, T_SIT, T_PUSHB))
        g["face"] = "smug" if t < T_SIT + 0.25 else "push"
        g["red"] = 0.35 * seg(t, T_SIT + 0.2, T_PUSHB)
        g["hands"] = [(g["x"] - 120, g["y"] + 70), (g["x"] + 120, g["y"] + 70)]
        return g
    if t < T_GLAND2:
        p = seg(t, T_PUSHB, T_GLAND2)
        g["x"] = lerp(560, 470, eio(p))
        g["y"] = GY - hop(t, T_PUSHB, T_GLAND2, 140)
        g["rot"] = -25 * math.sin(p * math.pi)
        g["face"] = "yelp"
        g["red"] = 0.2
        g["hands"] = [(g["x"] - 140, g["y"] - 70), (g["x"] + 140, g["y"] - 70)]
        return g
    if t < T_LIFT0:
        # walk to the heavy box
        if t < 12.1:
            p = seg(t, T_GLAND2, 12.1)
            g["x"] = lerp(470, 262, eio(p))
            g["y"] = GY - hop(t, T_GLAND2, T_GLAND2 + 0.2, 16) - hop(t, T_GLAND2 + 0.2, 12.1, 16)
            g["face"] = "susp"
            g["look"] = (-1, 0.3)
        else:
            p = seg(t, 12.1, T_LIFT0)
            g["x"] = lerp(262, 210, eio(p))
            g["face"] = "smug"
            g["look"] = (-1, 0.5)
            g["hands"] = [(g["x"] - 100, g["y"] + 30), None]
        return g
    if t < T_CARRY1:
        if t < T_LIFT1:
            p = seg(t, T_LIFT0, T_LIFT1)
            g["x"] = 210
            g["sy"] = 1 - 0.08 * math.sin(p * math.pi)
            g["sx"] = 1 + 0.06 * math.sin(p * math.pi)
        else:
            p = seg(t, T_LIFT1, T_CARRY1)
            g["x"] = lerp(210, 470, p)
            g["y"] = GY - 10 * abs(math.sin(p * math.pi * 3))
            g["sy"] = 0.93
            g["sx"] = 1.04
        g["face"] = "push"
        g["red"] = 0.3
        bx, by, _, _, _ = hbox_state(t, g)
        g["hands"] = [(bx - BOX_W / 2 + 10, by - BOX_H / 2), (bx + BOX_W / 2 - 10, by - BOX_H / 2)]
        return g
    if t < T_SLAM:
        g["x"] = lerp(470, 420, seg(t, T_CARRY1, T_SLAM))
        g["sy"] = 0.93
        g["face"] = "glare"
        g["red"] = 0.3
        g["hands"] = [(g["x"] + 40, g["y"] - 150), (g["x"] + 150, g["y"] - 120)]
        return g
    if t < T_REVEAL:
        g["x"] = lerp(420, 400, seg(t, T_SLAM, T_SLAM + 0.2))
        sx_, sy_ = squash(t, T_SLAM, 0.25, 0.12)
        g["sx"], g["sy"] = sx_, sy_
        g["face"] = "smug" if t < T_SLAM + 0.15 or t > T_SLAM + 0.25 else "smug"
        g["look"] = (1, 0.6)
        cl_ = math.sin((t - T_SLAM) * 30)
        g["hands"] = [(g["x"] + 60 + 25 * cl_, g["y"] + 10), (g["x"] + 110 - 25 * cl_, g["y"] + 10)] if t > T_SLAM + 0.15 else [None, None]
        if t > T_REVEAL - 0.15:
            g["hands"] = [None, (lerp(g["x"] + 110, 560 - 60, seg(t, T_REVEAL - 0.15, T_REVEAL)), g["y"] + 40)]
        return g
    if t < T_GRABS:
        g["x"] = 400
        if t < T_REVEAL + 0.2:
            g["face"] = "smug"
            g["hands"] = [None, (500 - 120 * seg(t, T_REVEAL, T_REVEAL + 0.2), g["y"] - 60 * seg(t, T_REVEAL, T_REVEAL + 0.2))]
        elif t < 13.95:
            g["face"] = "yelp"
            g["look"] = (1, 0.8)
            g["y"] = GY - hop(t, T_REVEAL + 0.2, T_REVEAL + 0.45, 30)
        else:
            g["face"] = "dazed"
            g["rot"] = wob(t, 13.95, 0.35, 5, 50)
            g["look"] = (1, 0.8)
        return g
    if t < T_FLING1:
        if t < T_FLING0:
            p = seg(t, T_GRABS, T_FLING0)
            g["x"] = lerp(400, 500, eio(p))
            g["face"] = "glare"
            g["red"] = 0.4 * p
            c = card_state(t, g)
            hp = (c[0] - 60, c[1]) if c else (g["x"] + 120, g["y"] + 40)
            g["hands"] = [None, hp]
        else:
            p = seg(t, T_FLING0, T_FLING1)
            g["x"] = 500
            g["face"] = "glare"
            g["red"] = 0.4
            g["rot"] = 18 * math.sin(min(1, p * 2.5) * math.pi)
            a = math.radians(lerp(-160, 20, eout(min(1, p * 2.5))))
            g["hands"] = [None, (g["x"] + 150 * math.cos(a), g["y"] - 40 + 140 * math.sin(a))]
        return g
    if t < T_HEAR:
        p = seg(t, T_FLING1, T_FLING1 + 0.4)
        g["x"] = lerp(500, 470, eio(p))
        g["face"] = "flat"
        g["look"] = (-1, 0)
        g["red"] = 0.4 * (1 - p)
        g["hands"] = [(g["x"] - 30, g["y"] + 50), (g["x"] + 30, g["y"] + 54)]
        return g
    if t < T_COLL0:
        g["x"] = 470
        if t < T_TURN1:
            g["face"] = "track"
            g["look"] = (lerp(-1, 1, eio(seg(t, T_HEAR, T_TURN1))), 0.2)
            g["hands"] = [(g["x"] - 30, g["y"] + 50), (g["x"] + 30, g["y"] + 54)]
        else:
            g["face"] = "yelp"
            g["look"] = (1, 0.4)
            g["y"] = GY - hop(t, T_TURN1, T_TURN1 + 0.25, 40)
            g["rot"] = wob(t, T_TURN1 + 0.25, 0.3, 6, 60)
            g["hands"] = [(g["x"] - 130, g["y"] - 60), (g["x"] + 130, g["y"] - 60)]
        return g
    p = eio(seg(t, T_COLL0, T_COLL1))
    g["x"] = 470
    g["sy"] = lerp(1, 0.56, p) + wob(t, T_COLL1, 0.35, 0.05, 40)
    g["sx"] = lerp(1, 1.32, p)
    g["y"] = STAND - GR * g["sy"]
    g["face"] = "dazed" if t < T_COLL1 else "flat"
    g["look"] = (1, 0.8)
    if t > T_PEANUT + 0.3:
        g["face"] = "flat"
    return g


# ---------------------------------------------------------------- Nibbo
def n_state(t, g):
    n = {"x": n_x_base(t), "y": NY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "face": "angry", "look": (-1, 0), "hands": [None, None], "cheek": 0.0}
    geom = held_geom(t)
    R = geom[1]
    if t < T_CHAIN:
        n["rot"] = 11 - 3 * math.sin(t * 9 + 1.2)
        n["face"] = "angry" if (t % 0.5) < 0.32 else "careful"
        n["cheek"] = 0.5
        n["hands"] = [(R[0] + 2, R[1] + 30), (R[0] - 2, R[1] - 28)]
        return n
    if t < T_DUEL:
        p = seg(t, T_CHAIN, T_FREEZE)
        n["rot"] = lerp(11, 2, p)
        n["face"] = "gape" if t < T_FREEZE else ("frozen" if t < T_EASE0 + 0.1 else "careful")
        n["cheek"] = 0.6
        n["look"] = (-1, 0.8)
        n["y"] = NY - hop(t, T_EASE0, T_EASE0 + 0.2, 6) - hop(t, T_EASE0 + 0.2, T_EASE1, 6)
        n["hands"] = [(R[0] + 2, R[1] + 30), (R[0] - 2, R[1] - 28)]
        return n
    if t < T_STOP:
        rest = (n["x"] - 86, n["y"] + 58)
        hp, w = jab(t, N_DUEL, rest, geom)
        n["hands"] = [(R[0] + 2, R[1] + 28), hp]
        n["rot"] = -6 * w
        if t < 3.12:
            n["face"] = "watch"; n["look"] = (-1, 0.3)
        elif t < 3.45:
            n["face"] = "sly"
        else:
            n["face"] = "angry" if w > 0.2 else "tongue"
        sx_, sy_ = 1.0, 1.0
        for tp, i in N_DUEL:
            a, b = squash(t, tp, 0.18, 0.1)
            sx_, sy_ = sx_ * a, sy_ * b
        n["sx"], n["sy"] = sx_, sy_
        return n
    if t < T_GRAB2:
        n["face"] = "gape" if t < T_STOP + 0.3 else "angry"
        n["look"] = (-1, 0.8) if t < T_STOP + 0.3 else (-1, -0.2)
        n["hands"] = [(R[0] + 2, R[1] + 28), (n["x"] - 86, n["y"] + 58)]
        return n
    if t < T_REC:
        n["face"] = "angry" if t < T_TW0 + 0.3 else "careful"
        n["cheek"] = 0.4
        n["rot"] = 8 * eio(seg(t, T_GRAB2, T_TW0)) + (10 * math.sin((t - T_TW0) * 14) * seg(t, T_TW0, T_TW1) if t > T_TW0 else 0)
        n["y"] = NY - 30 * eio(seg(t, T_TW0, T_TW1)) * abs(math.sin((t - T_TW0) * 7))
        n["hands"] = [(R[0] + 2, R[1] + 28), (R[0] - 2, R[1] - 28)]
        return n
    if t < T_FALL:
        p = seg(t, T_REC, T_FALL)
        n["x"] = lerp(760, 860, eout(p))
        n["y"] = NY - hop(t, T_REC, T_FALL, 90)
        n["rot"] = 900 * eout(p)
        n["face"] = "gape"
        n["hands"] = [(n["x"] - 130, n["y"] - 50), (n["x"] + 130, n["y"] - 50)]
        return n
    if t < T_DIVE:
        n["x"] = 860
        sx_, sy_ = squash(t, T_FALL, 0.35, 0.3)
        n["sx"], n["sy"] = sx_, sy_
        n["face"] = "dizzy" if t < T_GLINT + 0.05 else "wow"
        n["look"] = (-1, 0.6)
        return n
    if t < T_NBONK:
        p = seg(t, T_DIVE, T_NBONK)
        n["x"] = lerp(860, 646, eio(p))
        n["y"] = NY - hop(t, T_DIVE, T_NBONK, 70)
        n["rot"] = -30 * math.sin(p * math.pi)
        n["face"] = "angry"
        n["hands"] = [(n["x"] - 130, n["y"] + 10), None]
        return n
    if t < T_NBONK + 0.42:
        p = seg(t, T_NBONK, T_NBONK + 0.42)
        n["x"] = lerp(646, 840, eout(p))
        n["y"] = NY - hop(t, T_NBONK, T_NBONK + 0.42, 90)
        n["rot"] = 400 * eout(p)
        n["face"] = "pain"
        return n
    if t < T_FLING1:
        n["x"] = 840
        sx_, sy_ = squash(t, T_NBONK + 0.42, 0.3, 0.25)
        n["sx"], n["sy"] = sx_, sy_
        n["look"] = (-1, 0.6)
        if t < 10.05:
            n["face"] = "dizzy"
        elif t < 13.65:
            n["face"] = "watch"
            if T_PUSHB <= t < T_PUSHB + 0.5:
                n["face"] = "wow"
        elif t < 14.35:
            n["face"] = "laugh"
            n["y"] = NY - 8 * abs(math.sin(t * 16))
            n["rot"] = 8 * math.sin(t * 16)
        else:
            n["face"] = "gape"
            n["look"] = (-1, -0.4)
        return n
    if t < T_NPOP:
        n["x"] = 840
        bx, by = card_last_world(FL2[0], FL2[1], CARD_W, 56)
        if t < T_NREACH:
            n["face"] = "watch"
            n["look"] = (-1, 0.8)
            sx_, sy_ = squash(t, T_FLING1, 0.25, 0.1)
            n["sx"], n["sy"] = sx_, sy_
        else:
            n["face"] = "careful"
            n["look"] = (-1, 0.8)
            n["rot"] = -12 * seg(t, T_NREACH, T_NPOP)
            q = eio(seg(t, T_NREACH, T_NPOP - 0.05))
            n["hands"] = [(lerp(n["x"] - 90, bx, q), lerp(n["y"] + 60, by - 26, q)), None]
        return n
    if t < T_TROPHY:
        n["x"] = 840
        bx, by = card_last_world(FL2[0], FL2[1], CARD_W, 56)
        n["face"] = "love" if t > T_NPOP + 0.12 else "wow"
        n["y"] = NY - (hop(t, T_NPOP + 0.25, T_NPOP + 0.6, 40) + hop(t, T_NPOP + 0.6, T_NPOP + 0.95, 30))
        n["rot"] = -12 * (1 - seg(t, T_NPOP, T_NPOP + 0.3))
        if t < T_NPOP + 0.2:
            n["hands"] = [(bx, by - 26), None]
        if t > T_HEAR + 0.6:
            n["face"] = "happy"
            n["look"] = (-1, 0.2)
        return n
    n["x"] = 845
    c = card_state(t, g)
    n["face"] = "happy" if t < T_WINK else "wink"
    n["look"] = (0, 0)
    n["y"] = NY - 4 * math.sin((t - T_TROPHY) * 8) * seg(t, T_TROPHY, T_TROPHY + 0.4)
    if c:
        cx, cy, w, h = c[0], c[1], c[2], c[3]
        n["hands"] = [(cx - w / 2 + 14, cy + h / 2 - 6), (cx + w / 2 - 14, cy + h / 2 - 6)]
    return n


# ---------------------------------------------------------------- scenery
def boxsvg(cx, by, w, h, icon="", rot=0.0, sy=1.0, crushed=False, shade="#c99a5b", top="#dbb07a"):
    hh = h * sy
    o = [f'<g transform="translate({cx:.1f} {by:.1f}) rotate({rot:.1f})">']
    if crushed:
        o.append(f'<path d="M{-w/2-10:.1f} 0 L{-w/2+4:.1f} {-hh*0.5:.1f} L{-w/2-6:.1f} {-hh:.1f} H{w/2+6:.1f} L{w/2-4:.1f} {-hh*0.45:.1f} L{w/2+10:.1f} 0Z" fill="{shade}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M{-w/2+10:.1f} {-hh*0.5:.1f} l20 -6 l18 8 l22 -7 l20 9 l24 -8 l20 6" fill="none" stroke="#8a5a2a" stroke-width="4"/>'
                 f'<rect x="-14" y="{-hh:.1f}" width="28" height="{hh:.1f}" fill="#b98a4a" opacity="0.6"/>')
        if icon:
            o.append(f'<g transform="translate(0 {-hh*0.5:.1f}) scale({w/150*0.62:.3f} {hh/150*0.9:.3f})">{icon}</g>')
    else:
        o.append(f'<rect x="{-w/2:.1f}" y="{-hh:.1f}" width="{w:.1f}" height="{hh:.1f}" rx="4" fill="{shade}" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="{-w/2+5:.1f}" y="{-hh+5:.1f}" width="{w*0.22:.1f}" height="{hh-10:.1f}" fill="#d8ae72" opacity="0.6"/>'
                 f'<rect x="{-w/2:.1f}" y="{-hh:.1f}" width="{w:.1f}" height="{hh*0.16:.1f}" fill="{top}" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="-13" y="{-hh:.1f}" width="26" height="{hh*0.55:.1f}" fill="#b98a4a" opacity="0.75"/>'
                 f'<path d="M{w/2-6:.1f} {-hh+8:.1f} V-8" stroke="#a87a44" stroke-width="5" opacity="0.6"/>')
        if icon:
            o.append(f'<g transform="translate(0 {-hh*0.42:.1f}) scale({min(w,hh)/150:.3f})">{icon}</g>')
    o.append('</g>')
    return "".join(o)


ICON_GLASS = (f'<path d="M-22 -40 h44 q2 34 -22 44 q-24 -10 -22 -44Z" fill="#ffffff" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
              f'<path d="M0 4 v26 M-16 32 h32" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
              f'<path d="M-10 -28 l8 10 l-6 8" fill="none" stroke="#e83a2e" stroke-width="4"/>')
ICON_ARROWS = (f'<path d="M-26 30 v-44 l-12 0 l18 -22 l18 22 l-12 0 v44z M26 30 v-44 l-12 0 l18 -22 l18 22 l-12 0 v44z" fill="#3a2a1a" transform="translate(-6 0)"/>')
ICON_DUMBBELL = (f'<rect x="-46" y="-6" width="92" height="12" rx="5" fill="#4a4a58" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="-58" y="-30" width="22" height="60" rx="6" fill="#2a2a34" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="36" y="-30" width="22" height="60" rx="6" fill="#2a2a34" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="-74" y="-20" width="16" height="40" rx="5" fill="#2a2a34" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="58" y="-20" width="16" height="40" rx="5" fill="#2a2a34" stroke="{OL}" stroke-width="4"/>')


def peanut(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<path d="M-16 -4 q-2 -12 10 -10 q6 2 6 8 q0 6 6 8 q12 2 10 -10" fill="none" stroke="{OL}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="M-16 -4 q-2 -12 10 -10 q6 2 6 8 q0 6 6 8 q12 2 10 -10" fill="none" stroke="#fff6e4" stroke-width="9" stroke-linecap="round"/></g>')


PEANUTS = [(120, FLOOR - 22, 20), (402, FLOOR - 16, -40), (690, FLOOR - 30, 70), (1010, FLOOR - 20, 10), (-40, FLOOR - 18, -20), (300, FLOOR - 36, 100)]


def world_back(t):
    o = []
    # wall
    o.append(f'<rect x="-900" y="-600" width="3000" height="{FLOOR+600:.0f}" fill="url(#wallG)"/>')
    for x in range(-880, 2000, 64):
        o.append(f'<rect x="{x}" y="-600" width="22" height="{FLOOR+540:.0f}" fill="#f3e3c4" opacity="0.55"/>')
    # window (left)
    wx0, wx1, wy0, wy1 = 150, 400, 860, 1150
    o.append(f'<rect x="{wx0-16}" y="{wy0-16}" width="{wx1-wx0+32}" height="{wy1-wy0+32}" rx="8" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="url(#skyW)" stroke="{OL}" stroke-width="5"/>')
    cid = "winclip"
    o.append(f'<clipPath id="{cid}"><rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}"/></clipPath><g clip-path="url(#{cid})">')
    o.append(cloud(230 + 10 * math.sin(t * 0.4), 920, 0.55))
    o.append(f'<path d="M{wx0} 1090 Q 230 1040 300 1070 T {wx1} 1060 V{wy1} H{wx0}Z" fill="#9ccf8c"/>')
    o.append(tree(330, 1110, 0.55, far=True))
    o.append(f'<rect x="{wx0}" y="1100" width="{wx1-wx0}" height="60" fill="#d9c9a8"/>')
    o.append(f'<rect x="185" y="1040" width="70" height="70" fill="#e98a6a" stroke="#b8604a" stroke-width="3"/><path d="M178 1044 l42 -34 l42 34z" fill="#9a4a3a"/>')
    o.append('</g>')
    o.append(f'<path d="M{(wx0+wx1)/2:.0f} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2:.0f} H{wx1}" stroke="#ffffff" stroke-width="12"/>'
             f'<path d="M{(wx0+wx1)/2:.0f} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2:.0f} H{wx1}" stroke="{OL}" stroke-width="3" opacity="0.4"/>')
    o.append(f'<path d="M{wx0+20} {wy0+20} l50 0 l-50 50z" fill="#ffffff" opacity="0.35"/>')
    o.append(f'<rect x="{wx0-30}" y="{wy1+12}" width="{wx1-wx0+60}" height="22" rx="5" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    # unfaded picture outline + nail on the right wall
    o.append(f'<rect x="690" y="905" width="160" height="118" rx="4" fill="#fbf1dc" stroke="#e6cfa6" stroke-width="4"/>'
             f'<circle cx="770" cy="890" r="6" fill="#8a8a96" stroke="{OL}" stroke-width="3"/>'
             f'<path d="M700 915 L770 893 L840 915" fill="none" stroke="#e6cfa6" stroke-width="3" stroke-dasharray="8 7"/>')
    # power socket
    o.append(f'<rect x="1150" y="{FLOOR-170:.0f}" width="46" height="62" rx="8" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="1166" cy="{FLOOR-140:.0f}" r="5" fill="{OL}"/><circle cx="1180" cy="{FLOOR-140:.0f}" r="5" fill="{OL}"/>')
    # hanging bare bulb
    sw = 4 * math.sin(t * 1.3) + wob(t, T_SLAM, 0.9, 10, 18) + wob(t, T_FALL, 0.7, 6, 18)
    o.append(f'<path d="M560 300 L{560+sw:.1f} 852" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{548+sw:.1f}" y="848" width="24" height="22" rx="4" fill="#8a8a96" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="{560+sw:.1f}" cy="890" r="70" fill="url(#bulbglow)"/>'
             f'<path d="M{546+sw:.1f} 870 Q {528+sw:.1f} 904 {560+sw:.1f} 912 Q {592+sw:.1f} 904 {574+sw:.1f} 870Z" fill="#fff6c0" stroke="{OL}" stroke-width="4"/>')
    # baseboard
    o.append(f'<rect x="-900" y="{FLOOR-86:.0f}" width="3000" height="40" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-900" y="{FLOOR-80:.0f}" width="3000" height="6" fill="#efe8dc"/>')
    return o


def floor_svg(t):
    o = []
    top = FLOOR - 48
    o.append(f'<rect x="-900" y="{top:.0f}" width="3000" height="60" fill="#c98f5a" stroke="{OL}" stroke-width="5"/>')
    for k in range(-30, 60):
        x = k * 70
        o.append(f'<path d="M{x} {top:.0f} L{x-24} {FLOOR+12:.0f}" stroke="#a8703f" stroke-width="3"/>')
    o.append(f'<path d="M-900 {top+18:.0f} H2100 M-900 {top+38:.0f} H2100" stroke="#b47a46" stroke-width="2.5" opacity="0.8"/>')
    o.append(f'<rect x="-900" y="{FLOOR+12:.0f}" width="3000" height="26" fill="#8f5a30" stroke="{OL}" stroke-width="5"/>')
    # crawlspace with joists + pipe
    o.append(f'<rect x="-900" y="{FLOOR+38:.0f}" width="3000" height="180" fill="#5a3d2b"/>')
    for k in range(-8, 18):
        x = k * 150 + 40
        o.append(f'<rect x="{x}" y="{FLOOR+38:.0f}" width="52" height="96" fill="#a06c43" stroke="{OL}" stroke-width="5"/>'
                 f'<circle cx="{x+26}" cy="{FLOOR+86:.0f}" r="14" fill="none" stroke="#7a4d2e" stroke-width="3"/>')
    o.append(f'<path d="M-900 {FLOOR+170:.0f} H2100" stroke="{OL}" stroke-width="30"/><path d="M-900 {FLOOR+170:.0f} H2100" stroke="#d07a3a" stroke-width="18"/>'
             f'<path d="M-900 {FLOOR+165:.0f} H2100" stroke="#f0a060" stroke-width="5"/>')
    for k in range(-6, 14):
        o.append(f'<rect x="{k*230+60}" y="{FLOOR+154:.0f}" width="22" height="32" rx="4" fill="#b8bcc8" stroke="{OL}" stroke-width="4"/>')
    # foundation dirt + stones
    o.append(f'<rect x="-900" y="{FLOOR+218:.0f}" width="3000" height="900" fill="url(#dirt2)" stroke="{OL}" stroke-width="5"/>')
    for (x, y, rx, ry) in [(140, 1700, 48, 28), (520, 1790, 36, 22), (860, 1690, 52, 30), (330, 1860, 30, 20), (1000, 1840, 40, 24), (-60, 1790, 40, 26)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    rr = random.Random(7)
    for k in range(40):
        x = rr.uniform(-200, 1300)
        y = rr.uniform(FLOOR + 240, 1900)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr.uniform(6,14):.0f}" ry="{rr.uniform(3,7):.0f}" fill="#6e4429" opacity="0.6"/>')
    # a lost coin + button in the dirt (detail)
    o.append(f'<circle cx="700" cy="1745" r="16" fill="#ffcf3a" stroke="{OL}" stroke-width="4"/><path d="M694 1745 h12" stroke="#c8941a" stroke-width="4"/>')
    return o


def props_back(t, g):
    o = []
    # rolled rug leaning far left
    o.append(f'<g transform="translate(40 {FLOOR-40:.0f}) rotate(-8)"><rect x="-34" y="-330" width="68" height="330" rx="30" fill="#c8506a" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M-34 -250 h68 M-34 -160 h68 M-34 -70 h68" stroke="#e8c46a" stroke-width="10"/>'
             f'<ellipse cx="0" cy="-330" rx="34" ry="14" fill="#e88aa0" stroke="{OL}" stroke-width="5"/><ellipse cx="0" cy="-330" rx="12" ry="5" fill="#8a2a40"/></g>')
    # right stack of boxes
    o.append(boxsvg(1040, FLOOR - 40, 190, 150, ICON_ARROWS))
    o.append(boxsvg(1035, FLOOR - 190, 160, 128, ICON_GLASS, rot=-2))
    o.append(boxsvg(1045, FLOOR - 318, 128, 104, "", rot=3))
    # big open box (the wrap came from here)
    bx, by, bw, bh = 550, FLOOR - 40, 236, 168
    o.append(f'<path d="M{bx-bw/2:.0f} {by-bh:.0f} l-40 -54 l26 -10 l40 64z" fill="#dbb07a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{bx+bw/2:.0f} {by-bh:.0f} l40 -54 l-26 -10 l-40 64z" fill="#dbb07a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M{bx-bw/2+10:.0f} {by-bh:.0f} Q {bx-60:.0f} {by-bh-40:.0f} {bx-20:.0f} {by-bh-14:.0f} Q {bx+30:.0f} {by-bh-46:.0f} {bx+bw/2-10:.0f} {by-bh:.0f}Z" fill="#fff6e4" stroke="{OL}" stroke-width="4"/>')
    for k, (dx, dy, r) in enumerate([(-70, -10, 20), (-30, -26, -30), (20, -18, 60), (64, -8, 10)]):
        o.append(peanut(bx + dx, by - bh + dy, r, 0.8))
    o.append(boxsvg(bx, by, bw, bh, ICON_ARROWS))
    return o


def props_front(t, g):
    o = []
    for (x, y, r) in PEANUTS:
        o.append(peanut(x, y, r, 0.85))
    # tape roll
    o.append(f'<g transform="translate(395 {FLOOR-22:.0f})"><ellipse rx="34" ry="14" fill="#c9a96a" stroke="{OL}" stroke-width="5"/>'
             f'<ellipse rx="16" ry="6" fill="#8f5a30" stroke="{OL}" stroke-width="3"/><path d="M30 2 l36 10" stroke="#e8d7a8" stroke-width="10" stroke-linecap="round"/></g>')
    return o


# ---------------------------------------------------------------- camera
CAM = [(0.0, (550, 1034, 1.42)), (1.1, (550, 1040, 1.46)), (1.7, (552, 1050, 1.54)), (2.35, (556, 1042, 1.48)),
       (2.9, (552, 1040, 1.46)), (4.8, (552, 1045, 1.50)), (5.1, (552, 1075, 1.62)), (5.6, (552, 1050, 1.50)),
       (6.2, (552, 1040, 1.45)), (7.2, (552, 1045, 1.48)), (7.6, (552, 1025, 1.40)), (8.4, (552, 1040, 1.42)),
       (8.7, (570, 1120, 1.70)), (8.95, (560, 1045, 1.44)), (9.4, (510, 1090, 1.62)), (10.25, (520, 1085, 1.60)),
       (10.7, (535, 1070, 1.54)), (11.7, (440, 1050, 1.48)), (12.6, (380, 1030, 1.42)), (13.05, (480, 1055, 1.48)),
       (13.5, (540, 1090, 1.62)), (14.1, (570, 1075, 1.56)), (14.6, (640, 1045, 1.44)), (15.25, (730, 1095, 1.66)),
       (15.9, (730, 1095, 1.68)), (16.3, (640, 1060, 1.50)), (17.5, (650, 1065, 1.52)), (DUR, (670, 1075, 1.60))]
SHAKES = [(T_CHAIN + 0.1, 5, 0.4), (T_FALL, 9, 0.3), (T_DLAND, 7, 0.25), (T_NBONK, 6, 0.2), (T_SIT, 9, 0.3),
          (T_SLAM, 16, 0.45), (T_BOXLAND, 6, 0.2), (T_COLL1, 6, 0.25), (T_NPOP, 3, 0.15)]


def camera(t):
    c = kv(t, CAM)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return c[0] + amp * math.sin(t * 93), c[1] + amp * math.cos(t * 79), c[2]


EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.26"/></radialGradient>'
              '<linearGradient id="wallG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9d3ad"/><stop offset="0.6" stop-color="#f6e6c8"/><stop offset="1" stop-color="#efd9b4"/></linearGradient>'
              '<linearGradient id="skyW" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f9eea"/><stop offset="1" stop-color="#bfe6ff"/></linearGradient>'
              '<radialGradient id="bulbglow"><stop offset="0" stop-color="#fff6c0" stop-opacity="0.8"/><stop offset="1" stop-color="#fff6c0" stop-opacity="0"/></radialGradient>')


# ---------------------------------------------------------------- draw
def draw_g(ctx, g, t):
    s = GS
    o = grumpo(ctx, g["x"], g["y"], s, "none", g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    o += g_face5(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    return o


def bloop_face_at(n, expr):
    s = NR / 48
    return (f'<g transform="translate({n["x"]:.1f} {n["y"]:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">'
            + bloop_face(expr, s * 1.05) + '</g>')


def draw_n(ctx, n, t):
    face = n["face"]
    o = nibbo(ctx, n["x"], n["y"], NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
    if face == "joy":
        o += bloop_face_at(n, "joy")
    else:
        o += n_face5(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], face, t, n["look"], n.get("cheek", 0.0))
    return o


def g_body(ctx, g, t):
    return arms_only(g["x"], g["y"], GR * min(g["sx"], g["sy"]), g["hands"], "#7a4ccc", 13) + draw_g(ctx, g, t)


def n_body(ctx, n, t):
    return arms_only(n["x"], n["y"], NR * min(n["sx"], n["sy"]), n["hands"], "#f0a21c", 10) + draw_n(ctx, n, t)


def g_hands(g):
    return hands_only([h for h in g["hands"] if h], GFILL, 16)


def n_hands(n):
    return hands_only([h for h in n["hands"] if h], NB, 13)


def heart_pop(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = min(1, p * 5) * s
    yy = y - 50 * p
    return (f'<g transform="translate({x:.1f} {yy:.1f}) scale({sc:.2f})" opacity="{1 - max(0, p - 0.7) / 0.3:.2f}">'
            '<path d="M0 22 C -34 0 -30 -26 -12 -26 C -4 -26 0 -18 0 -14 C 0 -18 4 -26 12 -26 C 30 -26 34 0 0 22Z" fill="#ff4a6a" stroke="#221c2e" stroke-width="5"/></g>')


def dust(x, y, p, n=6, spread=160):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.pi * (k / (n - 1))
        d = spread * eout(p)
        cx, cy = x - math.cos(a) * d, y - math.sin(a) * d * 0.35
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{14+22*p:.1f}" fill="#f1e6d2" stroke="#c8b89a" stroke-width="3" opacity="{(1-p)*0.7:.2f}"/>')
    return "".join(o)


def frame(t):
    ctx = Ctx()
    cxx, cyy, z = camera(t)
    g = g_state(t)
    n = n_state(t, g)
    c = card_state(t, g)
    L = world_back(t)
    L += floor_svg(t)
    L += props_back(t, g)
    # heavy box (behind characters unless carried)
    hb = hbox_state(t, g)
    hb_svg = boxsvg(hb[0], hb[1], BOX_W, BOX_H, ICON_DUMBBELL, hb[3], hb[2], hb[4], "#a87a4a", "#c49460")
    carried = T_LIFT0 + 0.15 <= t < T_REVEAL
    if not carried:
        L.append(hb_svg)
    L += props_front(t, g)
    # shadows
    L.append(shadow(g["x"], STAND + 4, 120 * g["sx"], cl(1 - (GY - g["y"]) / 300)))
    L.append(shadow(n["x"], STAND + 4, 110 * n["sx"], cl(1 - (NY - n["y"]) / 300)))
    FX = []
    sheet_on_floor = c is not None and c[3] <= 57 and t < T_TROPHY
    # floor card drawn before characters
    card_front = ""
    if c is not None:
        sq = dome_squash(t, g)
        csvg = card_svg(c[0], c[1], c[2], c[3], c[4], t, sq, c[5])
        if sheet_on_floor:
            L.append(csvg)
        else:
            card_front = csvg
    if carried and t >= T_SLAM:
        L.append(hb_svg)
    L.append(g_body(ctx, g, t))
    L.append(n_body(ctx, n, t))
    if c is None:
        L.append(held_sheet_svg(held_geom(t), t))
    L.append(card_front)
    if carried and t < T_SLAM:
        L.append(hb_svg)
    L.append(g_hands(g))
    L.append(n_hands(n))
    # ---- effects
    if 5.32 <= t < 5.9:
        FX.append(bolt(g["x"] + 50, g["y"] - 10, n["x"] - 40, n["y"] - 8, seg(t, 5.32, 5.9), t))
    if c is not None and sheet_on_floor:
        lx, ly = card_last_world(c[0], c[1], c[2], c[3], c[4])
        FX.append(glint(lx + 18, ly - 34, seg(t, T_GLINT, T_GLINT + 0.5), 0.9))
        FX.append(glint(lx + 18, ly - 34, seg(t, T_PUSHB + 0.25, T_PUSHB + 0.7), 0.8))
        FX.append(glint(lx + 18, ly - 34, seg(t, T_REVEAL + 0.3, T_REVEAL + 0.8), 1.0))
        if T_NPOP <= t < T_NPOP + 0.5:
            p = seg(t, T_NPOP, T_NPOP + 0.5)
            FX.append(burst_lines(lx, ly - 10, p, 20, 120, 12, "#fff6a8", 7))
            FX.append(impact(lx, ly - 10, p * 0.9, "#ffffff"))
            for k in range(5):
                FX.append(star_twinkle(lx + 90 * math.cos(k * 1.26 + 0.3), ly - 40 + 50 * math.sin(k * 1.26 + 0.3) - 40 * p, cl(p * 1.3 - k * 0.06)))
    if T_CHAIN <= t < T_CHAIN + 0.7:
        FX.append(symbol(g["x"] + 20, g["y"] - 175, "!", seg(t, T_CHAIN + 0.05, T_CHAIN + 0.75)))
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, T_CHAIN + 0.08, T_CHAIN + 0.78)))
    if T_STOP <= t < T_STOP + 0.6:
        FX.append(symbol(540, 1060, "!", seg(t, T_STOP, T_STOP + 0.6), "#ff8a00"))
    if T_FALL <= t < T_GLINT:
        FX.append(stars_ring(g["x"], g["y"] - 140, t))
        FX.append(stars_ring(n["x"], n["y"] - 130, t + 1, 60))
    if T_NBONK <= t < T_NBONK + 0.3:
        FX.append(impact(n["x"] - 100, n["y"] - 10, seg(t, T_NBONK, T_NBONK + 0.3)))
    if T_NBONK + 0.42 <= t < 10.05:
        FX.append(stars_ring(n["x"], n["y"] - 130, t, 55))
    if T_PREL <= t < T_PREL + 0.6:
        FX.append(symbol(g["x"] + 10, g["y"] - 180, "?", seg(t, T_PREL + 0.05, T_PREL + 0.6)))
    if T_SIT + 0.3 <= t < T_PUSHB:
        FX.append(sweat(g["x"] - 100, g["y"] - 90, ((t - T_SIT) * 2.2) % 1, 1.0))
    if T_PUSHB + 0.05 <= t < T_PUSHB + 0.4:
        FX.append(speed_lines(g["x"], g["y"] + 120, 270, 0.8))
    if T_LIFT0 <= t < T_CARRY1:
        FX.append(sweat(g["x"] + 110, g["y"] - 60, ((t - T_LIFT0) * 2.0) % 1, 0.9))
    if T_SLAM <= t < T_SLAM + 0.6:
        FX.append(dust(560, STAND, seg(t, T_SLAM, T_SLAM + 0.6), 7, 200))
        FX.append(impact(560, STAND - 120, seg(t, T_SLAM, T_SLAM + 0.22), "#fff6a8"))
    if T_BOXLAND <= t < T_BOXLAND + 0.5:
        FX.append(dust(120, FLOOR - 30, seg(t, T_BOXLAND, T_BOXLAND + 0.5), 5, 110))
    if T_REVEAL + 0.25 <= t < T_REVEAL + 0.95:
        FX.append(symbol(g["x"] + 20, g["y"] - 180, "!", seg(t, T_REVEAL + 0.25, T_REVEAL + 0.95)))
    if T_FLING0 <= t < T_FLING1 and c is not None:
        FX.append(speed_lines(c[0], c[1], -30, 0.6))
    if T_NPOP + 0.1 <= t < T_NPOP + 1.4:
        for k in range(3):
            FX.append(heart_pop(n["x"] - 50 + k * 50, n["y"] - 120 - k * 10, seg(t, T_NPOP + 0.15 + k * 0.18, T_NPOP + 1.05 + k * 0.18), 0.7))
    if T_TURN1 <= t < T_TURN1 + 0.6:
        FX.append(symbol(g["x"] + 10, g["y"] - 185, "!", seg(t, T_TURN1, T_TURN1 + 0.6)))
    if t >= T_COLL1:
        # tiny rain cloud of despair is a used gag - instead: the deflated, flat Grumpo + a packing peanut drop
        if t < T_PEANUT + 0.35:
            p = seg(t, T_PEANUT - 0.25, T_PEANUT)
            if p > 0:
                FX.append(peanut(g["x"] + 10, lerp(760, g["y"] - GR * g["sy"] - 12, ein(p)), 200 * p, 0.95))
        else:
            q = seg(t, T_PEANUT + 0.35, T_PEANUT + 0.6)
            FX.append(peanut(g["x"] + 10 + 30 * q, g["y"] - GR * g["sy"] - 12 - 40 * 4 * q * (1 - q), 200 + 90 * q, 0.95))
    if T_WINK <= t:
        FX.append(glint(n["x"] + 50, n["y"] - 40, seg(t, T_WINK, T_WINK + 0.5), 0.6))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#f6e6c8"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    rem = remaining(t)
    lp = last_pop_before(t)
    return overlay(svg, hook_title(t + 0.12, "Bubble wrap war:", "LAST BUBBLE!"),
                   counter(t, rem, "BUBBLES", bump_t=lp))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "crinkle", 0.6, 1.0); sfx(0.02, "stretch", 0.6, 1.1)
    sfx(0.04, "alert", 0.4, 1.2)
    sfx(0.05, "strain", 0.5, 0.9); sfx(0.1, "strain", 0.45, 1.8)
    for k in range(4):
        sfx(0.25 + k * 0.22, "crinkle", 0.35, 0.9 + 0.1 * k)
    sfx(0.7, "stretch", 0.5, 0.9)
    sfx(T_CHAIN + 0.05, "wrap_chain", 0.9, 1.15)
    sfx(T_CHAIN + 0.08, "gasp", 0.5, 0.85); sfx(T_CHAIN + 0.12, "gasp", 0.4, 1.8)
    sfx(T_FREEZE + 0.05, "blip_down", 0.35, 1.2)
    sfx(T_EASE0, "tiptoe", 0.4, 1.0); sfx(T_EASE0 + 0.2, "crinkle", 0.3, 1.1)
    # duel
    for tp, w, i in _duel:
        sfx(tp, "wrap_pop", 0.95, 1.0 if w == "g" else 1.25)
    sfx(2.78, "ahh", 0.6, 0.9)
    sfx(3.18, "giggle" if False else "laugh", 0.3, 2.0)
    sfx(3.2, "grumble", 0.5, 0.9)
    sfx(4.2, "scuffle", 0.25, 1.4)
    sfx(T_STOP, "gasp", 0.6, 0.9); sfx(T_STOP + 0.04, "gasp", 0.4, 1.9)
    sfx(5.32, "zap", 0.6, 1.0); sfx(5.35, "elec_hum", 0.35, 1.2)
    sfx(T_GRAB2, "crinkle", 0.6, 0.8); sfx(T_GRAB2 + 0.05, "whoosh", 0.4, 1.0)
    sfx(T_TW0, "stretch", 0.7, 0.8); sfx(T_TW0 + 0.05, "strain", 0.7, 0.85); sfx(T_TW0 + 0.1, "strain", 0.4, 1.9)
    sfx(T_TW0 + 0.1, "creak", 0.5, 1.4)
    sfx(6.40, "wrap_chain", 1.0, 0.95)
    sfx(7.0, "stretch", 0.5, 0.7)
    sfx(T_REC, "twang", 0.9, 0.9); sfx(T_REC + 0.02, "spin_up", 0.5, 1.2)
    sfx(T_REC + 0.05, "yelp", 0.6, 0.8); sfx(T_REC + 0.08, "yelp", 0.5, 1.8)
    sfx(T_REC + 0.1, "whoosh", 0.6, 1.0); sfx(T_REC + 0.3, "whoosh", 0.5, 1.3)
    sfx(T_REC + 0.3, "flutter", 0.5, 1.2)
    sfx(T_FALL, "thud", 0.9, 0.8); sfx(T_FALL + 0.02, "thud", 0.6, 1.4)
    sfx(T_FALL + 0.1, "tweet", 0.35, 1.5)
    sfx(T_LANDC - 0.05, "paper_slide", 0.4, 1.2)
    sfx(T_GLINT, "shine", 0.7, 1.2); sfx(T_GLINT + 0.02, "ding", 0.35, 1.5)
    sfx(T_GLINT + 0.1, "gasp", 0.5, 0.9); sfx(T_GLINT + 0.12, "gasp", 0.4, 1.9)
    sfx(T_DIVE, "whoosh", 0.7, 0.9); sfx(T_DIVE + 0.04, "whoosh", 0.5, 1.5)
    sfx(T_DLAND, "thud", 0.8, 0.85)
    sfx(T_NBONK, "boing", 0.9, 1.1); sfx(T_NBONK + 0.02, "rubber_bump", 0.6, 1.3); sfx(T_NBONK + 0.05, "yelp", 0.5, 1.9)
    sfx(T_NBONK + 0.42, "thud", 0.5, 1.5)
    sfx(T_PRESS0, "squeak", 0.6, 0.9); sfx(T_PRESS0 + 0.1, "strain", 0.5, 0.9)
    sfx(T_PRESS1, "rub_squeak", 0.5, 1.0)
    sfx(T_PREL, "boing", 0.8, 1.6); sfx(T_PREL + 0.1, "blip", 0.3, 1.4)
    sfx(T_SITH, "hop", 0.6, 0.9); sfx(T_SITH + 0.05, "whoosh", 0.5, 1.0)
    sfx(T_SIT, "thud", 0.9, 0.8); sfx(T_SIT + 0.01, "squeak", 0.7, 0.7)
    for k in range(4):
        sfx(T_SIT + 0.25 + k * 0.17, "squeak", 0.4, 0.75 + 0.08 * k)
    sfx(T_SIT + 0.3, "strain", 0.7, 0.8)
    sfx(T_PUSHB, "boing", 1.0, 0.9); sfx(T_PUSHB + 0.02, "sproing", 0.7, 1.0); sfx(T_PUSHB + 0.05, "yelp", 0.6, 0.85)
    sfx(T_GLAND2, "thud", 0.6, 1.0)
    sfx(T_PUSHB + 0.3, "shine", 0.45, 1.4)
    for k in range(3):
        sfx(T_GLAND2 + 0.1 + k * 0.17, "footstep", 0.4, 0.8)
    sfx(12.15, "grumble", 0.5, 0.85)
    sfx(T_LIFT0, "strain", 0.9, 0.75); sfx(T_LIFT0 + 0.1, "creak", 0.5, 0.9)
    for k in range(3):
        sfx(T_LIFT1 + 0.05 + k * 0.13, "thud", 0.5, 0.75)
    sfx(T_CARRY1, "whoosh", 0.8, 0.8)
    sfx(T_SLAM, "metal_crash", 0.4, 0.7); sfx(T_SLAM, "crunch", 1.0, 0.8); sfx(T_SLAM + 0.01, "thud", 1.0, 0.65)
    sfx(T_SLAM + 0.02, "crumple", 0.8, 0.9)
    sfx(T_SLAM + 0.2, "clap", 0.4, 1.0); sfx(T_SLAM + 0.3, "clap", 0.35, 1.1)
    sfx(T_REVEAL, "crinkle", 0.4, 0.8); sfx(T_REVEAL + 0.05, "whoosh", 0.5, 0.9)
    sfx(T_REVEAL + 0.08, "boing", 0.9, 1.5); sfx(T_REVEAL + 0.3, "shine", 0.7, 1.3); sfx(T_REVEAL + 0.32, "ding", 0.3, 1.8)
    sfx(T_REVEAL + 0.25, "yelp", 0.6, 0.8)
    sfx(T_BOXLAND, "thud", 0.6, 1.1)
    sfx(13.72, "laugh", 0.8, 1.9); sfx(14.0, "laugh", 0.6, 2.0)
    sfx(13.95, "boing", 0.3, 0.7)
    sfx(T_GRABS + 0.1, "grumble", 0.7, 0.8); sfx(T_GRABS + 0.25, "crinkle", 0.6, 0.9)
    sfx(T_FLING0, "whoosh", 0.8, 0.85); sfx(T_FLING0 + 0.1, "flutter", 0.6, 1.1)
    sfx(T_FLING1 - 0.05, "paper_slide", 0.5, 1.2)
    sfx(T_FLING1 + 0.1, "grumble", 0.4, 0.95)
    sfx(T_NREACH, "tiptoe", 0.35, 1.4)
    sfx(T_NPOP, "wrap_pop", 1.0, 1.0); sfx(T_NPOP + 0.01, "pop", 0.4, 1.3)
    sfx(T_NPOP + 0.05, "shine", 0.6, 1.4); sfx(T_NPOP + 0.1, "ding", 0.5, 1.6)
    sfx(T_NPOP + 0.25, "cheer", 0.5, 1.6); sfx(T_NPOP + 0.3, "ahh", 0.4, 1.7)
    sfx(T_NPOP + 0.6, "hop", 0.3, 1.6)
    sfx(T_HEAR, "blip_down", 0.3, 0.8)
    sfx(T_HEAR + 0.1, "creak", 0.4, 0.7)
    sfx(T_TURN1, "gasp", 0.8, 0.8); sfx(T_TURN1 + 0.02, "alert", 0.4, 0.9)
    sfx(T_COLL0, "deflate", 0.8, 0.8)
    sfx(T_COLL1, "thud", 0.6, 0.9); sfx(T_COLL1 + 0.1, "sigh", 0.6, 0.85)
    sfx(T_TROPHY, "crinkle", 0.5, 1.3); sfx(T_TROPHY + 0.1, "cheer", 0.35, 1.8)
    sfx(T_PEANUT, "tink", 0.6, 1.2)
    sfx(T_WINK, "blip", 0.45, 1.6); sfx(T_WINK + 0.05, "kiss", 0.3, 1.6)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events", remaining(0), remaining(8))
