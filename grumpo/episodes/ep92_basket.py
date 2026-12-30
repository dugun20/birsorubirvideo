"""Grumpo & Nibbo — Episode 92: Copy my shot (park basketball court, 60 fps).

Structure H (copycat / HORSE-style): Grumpo shows off a trick shot, Nibbo must copy it. Every copy is clumsier
but STILL goes in - Grumpo gets more and more furious, his tricks get bigger:
  1. plain jump shot -> Nibbo's granny shot: swish.
  2. no-look shot over his head -> Nibbo's ball goes straight up, bonks his own head, bounces in.
  3. finger spin + flick -> Nibbo spins himself like a top, ball flies off, clangs the backboard, rolls the rim, drops.
  4. slam dunk (rim bends) -> Nibbo rides the ball like a hopper ball, bounces up and dunks.
  Final: Grumpo's ultimate self-dunk - he jams HIMSELF into the rim and gets stuck. Nibbo copies even that,
  lands on top; the rim snaps off. Both crash down: Grumpo wears rim+net as a tutu, Nibbo dizzy on his head,
  the ball bounces back and settles on top - a 3-ball totem.
End: both humiliated.  Hook: "Copy my shot" / "IF YOU CAN!"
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


# ================================================================ EPISODE 92
DUR = 30.0
STAND = 1400.0
GY = STAND - GR
NY = STAND - NR
BR = 44.0
BALLY = STAND - BR
SPOT, WATCH = 525.0, 270.0
RX, RY = 820.0, 905.0          # rim centre
RIM_RX, RIM_RY = 72.0, 15.0
PICKX = 695.0
ORANGE = "#f07a28"


def arcp(t, t0, t1, a, b, h):
    p = seg(t, t0, t1)
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - 4 * h * p * (1 - p)


def bounce_roll(t, t0, t1, x0, x1, hops=(120, 55, 22)):
    """ball rolling/bouncing on the floor from x0 to x1 (eased), decreasing hops."""
    p = seg(t, t0, t1)
    x = lerp(x0, x1, eout(p))
    n = len(hops)
    q = p * (n + 1)
    k = int(q)
    y = BALLY
    if k < n:
        f = q - k
        y = BALLY - hops[k] * 4 * f * (1 - f)
    return x, y


# score sequence: arrive at rim top at ts -> through net -> floor -> roll to tx by te
def score_path(t, ts, tx, te, x_from=RX):
    if t < ts + 0.18:
        p = seg(t, ts, ts + 0.18)
        return (x_from + (RX - x_from) * p, lerp(RY - 34, RY + 92, p)), "net"
    if t < ts + 0.38:
        p = ein(seg(t, ts + 0.18, ts + 0.38))
        return (RX + 10 * p, lerp(RY + 92, BALLY, p)), "front"
    return bounce_roll(t, ts + 0.38, te, RX + 10, tx), "front"


def net_kick(t):
    """net ripple amount (0..1) for swishes."""
    k = 0.0
    for ts in SWISHES:
        if ts <= t < ts + 0.6:
            q = (t - ts) / 0.6
            k = max(k, math.sin(min(1, q * 3) * math.pi / 2) * (1 - q) * (1 + 0.3 * math.sin(q * 30)))
    return k


# ---------------------------------------------------------------- timeline
T_SHOT1, T_SW1 = 1.15, 1.80
T_SWAP1 = 2.50
T_NSHOT1, T_NSW1 = 3.55, 4.30
T_SWAP2 = 4.90
T_SHOT2, T_SW2 = 5.95, 6.60
T_SWAP3 = 7.20
T_UP, T_TOP, T_HEAD, T_SW3 = 8.05, 8.55, 9.00, 9.65
T_SWAP4 = 10.0
T_FLICK, T_SW4 = 11.5, 12.1
T_SWAP5 = 12.6
T_NSPIN, T_FLY, T_CLANG, T_RIMON, T_RIMOFF, T_SW5 = 13.55, 14.40, 14.65, 15.05, 15.85, 16.0
T_SWAP6 = 16.4
T_RUN1, T_JUMP1, T_DUNK1, T_LET1, T_LAND1 = 17.45, 17.85, 18.38, 19.2, 19.45
T_HOPON, T_B1, T_B2, T_B3, T_APEX, T_NDUNK, T_NLET, T_NLAND = 20.15, 20.45, 20.8, 21.25, 21.85, 22.05, 22.70, 22.95
T_GRAB, T_BACK, T_RUN2, T_JUMP2, T_SLAM2, T_STUCK = 23.0, 23.3, 23.7, 24.15, 24.6, 24.85
T_NIDEA, T_NBACK, T_NRUN, T_NJUMP, T_NLAND2 = 25.45, 25.6, 25.9, 26.15, 26.6
T_SNAP, T_CRASH = 27.3, 27.65
T_NBOUNCE = 28.1
T_BALLBACK, T_BALLTOP = 28.0, 28.9
SWISHES = [T_SW1, T_NSW1, T_SW2, T_SW3, T_SW4, T_SW5, T_DUNK1 + 0.05, T_NDUNK, T_SLAM2 + 0.12]


def rim_state(t):
    """returns (cx, cy, ry, attached) - bend makes the rim tilt toward camera."""
    b = 0.0
    if T_DUNK1 <= t < T_LET1 + 0.6:
        if t < T_LET1:
            b = 0.55 * eout(seg(t, T_DUNK1, T_DUNK1 + 0.15)) + 0.06 * math.sin((t - T_DUNK1) * 12)
        else:
            k = t - T_LET1
            b = 0.55 * math.cos(k * 18) * math.exp(-k * 7)
    if T_STUCK <= t < T_SNAP:
        b = 0.25 * eout(seg(t, T_STUCK, T_STUCK + 0.2)) + 0.03 * math.sin(t * 20)
        if t >= T_NLAND2:
            b = 0.25 + 0.45 * eout(seg(t, T_NLAND2, T_NLAND2 + 0.25)) + 0.12 * seg(t, T_NLAND2 + 0.3, T_SNAP) + 0.03 * math.sin(t * 26)
    if t >= T_SNAP:
        return None
    return RX, RY + 26 * b, RIM_RY + 26 * b, True


# ---------------------------------------------------------------- Grumpo
def G(x, y, face="glare", look=(1, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None), red=0.0):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands), "red": red}


def walk_bob(t, t0, t1, n=2, h=16):
    p = seg(t, t0, t1)
    if p <= 0 or p >= 1:
        return 0.0
    q = p * n
    f = q - int(q)
    return h * 4 * f * (1 - f)


def g_state(t):
    # ---------- shot 1
    if t < T_SWAP1:
        if t < 0.95:
            b = ball_dribble(t)
            return G(SPOT, GY + 4 * math.sin(t * 21), "smug", (1, 0.4), 4, hands=[(687, min(b[1] - BR - 2, 1236)), None])
        if t < T_SHOT1 + 0.1:
            p = eio(seg(t, 0.95, T_SHOT1))
            bx, by = lerp(687, 545, p), lerp(1230, GY - 172, p)
            sx, sy = squash(t, 1.02, 0.2, 0.18)
            yy = GY - hop(t, T_SHOT1 - 0.12, T_SHOT1 + 0.25, 40)
            if t < T_SHOT1:
                return G(SPOT, yy, "glare", (1, -0.8), 0, sx, sy, [(bx - 40, by + 10), (bx + 40, by + 10)])
            return G(SPOT, yy, "glare", (1, -0.8), 0, sx, sy, [(530, GY - 190), (575, GY - 180)])
        if t < T_SW1:
            yy = GY - hop(t, T_SHOT1 - 0.12, T_SHOT1 + 0.25, 40)
            return G(SPOT, yy, "glare", (1, -0.9), 0, hands=[(530, GY - 190), (575, GY - 175)] if t < 1.4 else [None, None])
        if t < 2.0:
            return G(SPOT, GY, "smug", (1, -0.5), -3)
        # point at Nibbo, then at the spot: "your turn"
        if t < 2.25:
            return G(SPOT, GY, "smug", (-1, 0), -4, hands=[(SPOT - 175, GY - 30), None])
        return G(SPOT, GY, "smug", (-1, 0.4), -2, hands=[(SPOT - 60, GY + 130), None])
    if t < T_SWAP1 + 0.45:
        x = lerp(SPOT, WATCH, eio(seg(t, T_SWAP1, T_SWAP1 + 0.45)))
        return G(x, GY - walk_bob(t, T_SWAP1, T_SWAP1 + 0.45), "smug", (1, 0), -6)
    # ---------- Nibbo copies 1
    if t < T_SWAP2:
        if t < T_NSW1:
            return G(WATCH, GY, "smug" if t < T_NSHOT1 + 0.2 else "track", (1, -0.6 if t > T_NSHOT1 else 0.2), 0)
        if t < T_NSW1 + 0.5:
            return G(WATCH, GY, "yelp", (1, -0.6), 0, sx=1.02, sy=0.98)
        return G(WATCH, GY, "susp", (1, 0), 0)
    if t < T_SWAP2 + 0.45:
        x = lerp(WATCH, SPOT, eio(seg(t, T_SWAP2, T_SWAP2 + 0.45)))
        return G(x, GY - walk_bob(t, T_SWAP2, T_SWAP2 + 0.45), "glare", (1, 0.3), 5)
    # ---------- no-look shot
    if t < T_SWAP3:
        if t < 5.6:
            p = eio(seg(t, 5.35, 5.6))
            b = ball_state(t)[0]
            return G(SPOT, GY, "glare", (1, 0.6), 0, hands=[(b[0] - 40, b[1] + 6), (b[0] + 40, b[1] + 6)])
        if t < T_SHOT2:
            b = ball_state(t)[0]
            return G(SPOT, GY, "smug", (-1, -0.2), -6, hands=[(b[0] - 40, b[1] + 8), (b[0] + 40, b[1] + 8)])
        if t < T_SHOT2 + 0.35:
            return G(SPOT, GY - hop(t, T_SHOT2 - 0.05, T_SHOT2 + 0.3, 24), "smug", (-1, -0.2), -10, hands=[(SPOT + 30, GY - 200), (SPOT + 80, GY - 185)])
        if t < 6.75:
            return G(SPOT, GY, "smug", (-1, 0), -8)
        if t < 6.95:  # dust hands
            k = math.sin((t - 6.75) * 60) * 14
            return G(SPOT, GY, "smug", (-1, 0), -4, hands=[(SPOT - 40 + k, GY + 70), (SPOT + 40 - k, GY + 70)])
        return G(SPOT, GY, "smug", (-1, 0.3), -3, hands=[(SPOT - 175, GY - 20), None])
    if t < T_SWAP3 + 0.45:
        x = lerp(SPOT, WATCH, eio(seg(t, T_SWAP3, T_SWAP3 + 0.45)))
        return G(x, GY - walk_bob(t, T_SWAP3, T_SWAP3 + 0.45), "smug", (1, 0), -6)
    # ---------- Nibbo copies 2 (head bonk)
    if t < T_SWAP4:
        if t < T_UP:
            return G(WATCH, GY, "smug", (1, 0), -2)
        if t < T_HEAD:
            return G(WATCH, GY, "laugh" if t > 8.3 else "smug", (1, -0.8), 0, sx=1 + 0.02 * math.sin(t * 30))
        if t < T_SW3:
            return G(WATCH, GY, "track", (1, -0.6), 0)
        return G(WATCH, GY - hop(t, T_SW3, T_SW3 + 0.25, 18), "yelp", (1, -0.4), 0)
    if t < T_SWAP4 + 0.45:
        x = lerp(WATCH, SPOT, eio(seg(t, T_SWAP4, T_SWAP4 + 0.45)))
        return G(x, GY - walk_bob(t, T_SWAP4, T_SWAP4 + 0.45), "glare", (1, 0.3), 5)
    # ---------- finger spin
    if t < T_SWAP5:
        b = ball_state(t)[0]
        if t < 10.7:
            return G(SPOT, GY, "glare", (1, 0.6), 0, hands=[(b[0] - 30, b[1] + 30), (b[0] + 30, b[1] + 30)])
        if t < T_FLICK + 0.15:
            return G(SPOT, GY, "smug", (0.4, -1), -3, hands=[(545, GY - GR - 52), None])
        if t < 12.2:
            return G(SPOT, GY, "smug", (1, -0.8), 0, hands=[(560, GY - GR - 70), None])
        # blow on the finger like a smoking gun
        return G(SPOT, GY, "smug", (-0.5, 0), -4, hands=[(SPOT - 40, GY + 30), None])
    if t < T_SWAP5 + 0.45:
        x = lerp(SPOT, WATCH, eio(seg(t, T_SWAP5, T_SWAP5 + 0.45)))
        return G(x, GY - walk_bob(t, T_SWAP5, T_SWAP5 + 0.45), "smug", (1, 0), -6)
    # ---------- Nibbo copies 3 (spinning top)
    if t < T_SWAP6:
        if t < T_FLY:
            return G(WATCH, GY, "smug" if t < 13.9 else "track", (1, -0.3), 0)
        if t < T_CLANG + 0.2:
            return G(WATCH, GY, "scared", (1, -0.8), 0, hands=[(WATCH - 60, GY - 120), (WATCH + 60, GY - 120)])
        if t < T_SW5:
            return G(WATCH, GY, "track", (1, -0.7), 0)
        # furious stomp
        yy = GY - hop(t, T_SW5 + 0.05, T_SW5 + 0.3, 50)
        return G(WATCH, yy, "taunt", (1, 0), 0, *squash(t, T_SW5 + 0.3, 0.25, 0.22), red=0.25 * seg(t, T_SW5, T_SW5 + 0.3))
    if t < T_SWAP6 + 0.45:
        x = lerp(WATCH, SPOT, eio(seg(t, T_SWAP6, T_SWAP6 + 0.45)))
        return G(x, GY - walk_bob(t, T_SWAP6, T_SWAP6 + 0.45), "glare", (1, 0.3), 5, red=0.25 * (1 - seg(t, T_SWAP6, T_SWAP6 + 0.45)))
    # ---------- slam dunk
    if t < T_RUN1:
        if t < 17.05:
            b = ball_state(t)[0]
            return G(SPOT, GY, "glare", (1, 0.6), 0, hands=[(b[0] - 20, b[1] + 30), None])
        x = lerp(SPOT, 330, eio(seg(t, 17.05, T_RUN1)))
        y = GY - walk_bob(t, 17.05, T_RUN1, 2, 10)
        return G(x, y, "glare", (1, -0.4), -8, hands=[(x + 60, y - 58), None])
    if t < T_JUMP1:
        x = lerp(330, 630, ein(seg(t, T_RUN1, T_JUMP1)) * 0.6 + seg(t, T_RUN1, T_JUMP1) * 0.4)
        y = GY - walk_bob(t, T_RUN1, T_JUMP1, 3, 18)
        return G(x, y, "glare", (1, -0.6), 14, hands=[(x + 60, y - 58), None])
    if t < T_DUNK1:
        x, y = arcp(t, T_JUMP1, T_DUNK1, (630, GY), (745, 860), 150)
        sx, sy = (0.92, 1.1)
        return G(x, y, "glare", (1, -1), 10, sx, sy, hands=[(x + 60, y - 54), None])
    if t < T_LET1:
        rc = rim_state(t)
        p = eout(seg(t, T_DUNK1, T_DUNK1 + 0.2))
        hy = rc[1] + 4
        x = lerp(745, 742, p)
        y = lerp(860, hy + GR + 30, p) + 6 * math.sin((t - T_DUNK1) * 9)
        return G(x, y, "grin" if t > 18.65 else "glare", (1, -0.8), 6 * math.sin((t - T_DUNK1) * 4), hands=[(RX - 52, hy), (RX - 10, hy)])
    if t < T_LAND1:
        p = ein(seg(t, T_LET1, T_LAND1))
        return G(742, lerp(RY + 30 + GR, GY, p), "grin", (0, 0), 0, 0.95, 1.06)
    if t < 19.55:
        return G(742, GY, "grin", (-1, 0), 0, *squash(t, T_LAND1, 0.3, 0.25))
    if t < 20.05:
        x = lerp(742, WATCH, eio(seg(t, 19.55, 20.05)))
        return G(x, GY - walk_bob(t, 19.55, 20.05, 2, 20), "smug", (1, 0), -6)
    # ---------- Nibbo hopper dunk
    if t < T_GRAB:
        if t < 20.35:   # "you are THIS small" (low hand)
            return G(WATCH, GY, "smug", (1, 0.6), 3, hands=[(WATCH + 150, STAND - 40), None])
        if t < 20.6:    # "and the rim is THIS high"
            return G(WATCH, GY, "smug", (1, -0.8), 3, hands=[(WATCH + 150, GY - 190), None])
        if t < T_NDUNK:
            return G(WATCH, GY, "laugh" if t < T_B3 else "track", (1, -0.6), 0)
        if t < 22.45:
            return G(WATCH, GY, "yelp", (1, -0.5), 0, 1.03, 0.97)
        tr = 5 * math.sin(t * 70)
        return G(WATCH + tr, GY, "taunt", (1, 0), 0, red=0.3)
    # ---------- the ultimate self-dunk
    if t < T_BACK:
        x = lerp(WATCH, 360, eio(seg(t, T_GRAB, T_BACK)))
        return G(x, GY, "taunt", (1, 0.5), 0, hands=[(lerp(420, x + 60, eio(seg(t, T_GRAB, T_BACK))) - 20, lerp(BALLY, GY - 90, eio(seg(t, T_GRAB, T_BACK))) + 32), None], red=0.3)
    if t < T_RUN2:
        x = lerp(360, 200, eio(seg(t, T_BACK, T_RUN2)))
        y = GY - walk_bob(t, T_BACK, T_RUN2, 2, 10)
        return G(x, y, "glare", (1, -0.3), -8, hands=[(x + 60, y - 58), None], red=0.2)
    if t < T_JUMP2:
        x = lerp(200, 470, seg(t, T_RUN2, T_JUMP2) ** 1.4)
        y = GY - walk_bob(t, T_RUN2, T_JUMP2, 3, 18)
        return G(x, y, "glare", (1, -0.6), 16, hands=[(x + 60, y - 58), None], red=0.2)
    if t < T_SLAM2:
        x, y = arcp(t, T_JUMP2, T_SLAM2, (470, GY), (730, 770), 260)
        return G(x, y, "glare", (1, -1), 12, 0.92, 1.1, hands=[(x + 56, y - 54), None])
    if t < T_STUCK:
        p = ein(seg(t, T_SLAM2, T_STUCK))
        return G(lerp(730, RX, p), lerp(770, 858, p), "yelp", (0, -1), 0, lerp(0.92, 0.66, p), lerp(1.1, 1.24, p), hands=[(RX - 120, 760), (RX + 120, 760)])
    if t < T_SNAP:
        rc = rim_state(t)
        push = 30 * eout(seg(t, T_NLAND2, T_NLAND2 + 0.2)) if t >= T_NLAND2 else 0
        wig = 5 * math.sin(t * 24)
        sx, sy = 0.66, 1.24
        if T_NLAND2 <= t < T_NLAND2 + 0.3:
            k = squash(t, T_NLAND2, 0.3, 0.12)
            sx, sy = sx * k[0], sy * k[1]
        y = rc[1] - 47 + push
        fl = math.sin(t * 17)
        face = "brace" if t < T_NLAND2 else ("yelp" if t < T_NLAND2 + 0.35 else "scared")
        hands = [(RX - 125 + 18 * fl, y - 110 - 30 * fl), (RX + 125 - 18 * fl, y - 110 + 30 * fl)] if t < T_NLAND2 else [(RX - 120, rc[1] - 4), (RX + 120, rc[1] - 4)]
        return G(RX + wig, y, face, (0, -1) if t > T_NIDEA else (-0.6, 0.6), 0, sx, sy, hands=hands)
    if t < T_CRASH:
        p = ein(seg(t, T_SNAP, T_CRASH))
        return G(RX, lerp(RY - 47 + 30, GY, p), "yelp", (0, -1), 0, lerp(0.66, 1.0, p), lerp(1.24, 1.0, p), hands=[(RX - 130, 700), (RX + 130, 700)])
    sx, sy = squash(t, T_CRASH, 0.35, 0.28)
    face = "dizzy" if t < 28.7 else "flat"
    return G(RX, GY, face, (0, -1) if t > 29.0 else (0, 0), 0, sx, sy)


# ---------------------------------------------------------------- Nibbo
def N(x, y, face="happy", look=(0, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None), cheek=0.0):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands), "cheek": cheek}


def n_spin(t):
    """Nibbo's spinning-top rotation (deg) during the finger-spin copy."""
    if t < T_NSPIN:
        return 0.0
    if t < T_FLY:
        k = t - T_NSPIN
        return 360 * (0.6 * k + 1.9 * k * k)
    k = t - T_FLY
    w0 = 360 * (0.6 + 3.8 * (T_FLY - T_NSPIN))
    base = 360 * (0.6 * (T_FLY - T_NSPIN) + 1.9 * (T_FLY - T_NSPIN) ** 2)
    tau = 0.35
    return base + w0 * tau * (1 - math.exp(-k / tau))


def n_state(t):
    if t < T_SWAP1:
        if t < 1.2:
            return N(WATCH, NY, "watch", (1, 0.3 if t < 0.95 else -0.4))
        if t < T_SW1:
            return N(WATCH, NY, "watch", (1, -0.8))
        if t < 2.0:
            return N(WATCH, NY - hop(t, T_SW1, T_SW1 + 0.25, 18), "wow", (1, -0.6))
        return N(WATCH, NY, "happy", (1, 0))
    if t < T_SWAP1 + 0.45:
        x, y = arcp(t, T_SWAP1, T_SWAP1 + 0.45, (WATCH, NY), (SPOT, NY), 150)
        return N(x, y, "joy", (1, 0), 0, 0.95, 1.05)
    if t < T_SWAP2:
        b = ball_state(t)[0]
        if t < 3.15:
            return N(SPOT, NY, "happy", (1, 0.7), 0, *squash(t, T_SWAP1 + 0.45, 0.2, 0.15), hands=[(b[0] - 34, b[1] + 10), (b[0] + 34, b[1] + 10)])
        if t < T_NSHOT1:
            sw = math.sin((t - 3.15) / (T_NSHOT1 - 3.15) * math.pi * 1.5)
            return N(SPOT, NY + 6 * sw, "careful", (1, -0.4), 0, cheek=0.4, hands=[(b[0] - 30, b[1] + 24), (b[0] + 30, b[1] + 24)])
        if t < T_NSW1:
            return N(SPOT, NY, "watch", (1, -0.9), 0, hands=[(SPOT + 20, NY - 140), (SPOT + 60, NY - 130)] if t < 3.8 else [None, None])
        if t < 4.65:
            return N(SPOT, NY - hop(t, T_NSW1 + 0.03, T_NSW1 + 0.33, 70), "joy", (0, 0), 0, *squash(t, T_NSW1 + 0.33, 0.2, 0.2))
        return N(SPOT, NY, "happy", (-1, 0))
    if t < T_SWAP2 + 0.45:
        x, y = arcp(t, T_SWAP2, T_SWAP2 + 0.45, (SPOT, NY), (WATCH, NY), 150)
        return N(x, y, "happy", (-1, 0), 0, 0.95, 1.05)
    if t < T_SWAP3:
        if t < T_SHOT2:
            return N(WATCH, NY, "watch", (1, -0.2))
        if t < T_SW2:
            return N(WATCH, NY, "watch", (1, -0.9))
        if t < 7.0:
            return N(WATCH, NY - hop(t, T_SW2, T_SW2 + 0.25, 16), "wow", (1, -0.6))
        return N(WATCH, NY, "happy", (1, 0))
    if t < T_SWAP3 + 0.45:
        x, y = arcp(t, T_SWAP3, T_SWAP3 + 0.45, (WATCH, NY), (SPOT, NY), 150)
        return N(x, y, "joy", (1, 0), 0, 0.95, 1.05)
    if t < T_SWAP4:
        b = ball_state(t)[0]
        if t < 7.9:
            return N(SPOT, NY, "happy", (1, 0.7), 0, hands=[(b[0] - 34, b[1] + 12), (b[0] + 34, b[1] + 12)])
        if t < T_UP:
            return N(SPOT, NY, "sly", (-1, 0), -6, hands=[(b[0] - 34, b[1] + 14), (b[0] + 34, b[1] + 14)])
        if t < T_HEAD:
            up = t < 8.35
            return N(SPOT, NY - (hop(t, T_UP - 0.02, T_UP + 0.25, 20)), "innocent" if t < 8.6 else "wow", (-1, -1) if t < 8.6 else (0, -1), -6 if t < 8.6 else 0,
                     hands=[(SPOT - 20, NY - 150), (SPOT + 20, NY - 150)] if up else [None, None])
        if t < T_SW3 + 0.05:
            sx, sy = squash(t, T_HEAD, 0.35, 0.3)
            return N(SPOT, NY + (1 - sy) * NR * 0.8, "dizzy", (0, 0), 6 * math.sin(t * 14), sx, sy)
        if t < 9.95:
            return N(SPOT, NY - hop(t, T_SW3 + 0.05, T_SW3 + 0.35, 60), "joy", (0, 0))
        return N(SPOT, NY, "happy", (-1, 0))
    if t < T_SWAP4 + 0.45:
        x, y = arcp(t, T_SWAP4, T_SWAP4 + 0.45, (SPOT, NY), (WATCH, NY), 150)
        return N(x, y, "happy", (-1, 0), 0, 0.95, 1.05)
    if t < T_SWAP5:
        if t < 11.0:
            return N(WATCH, NY, "watch", (1, -0.7))
        if t < T_SW4:
            return N(WATCH, NY, "wow", (1, -1))
        return N(WATCH, NY, "happy", (1, 0) if t > 12.3 else (1, -0.6))
    if t < T_SWAP5 + 0.45:
        x, y = arcp(t, T_SWAP5, T_SWAP5 + 0.45, (WATCH, NY), (SPOT, NY), 150)
        return N(x, y, "joy", (1, 0), 0, 0.95, 1.05)
    if t < T_SWAP6:
        b = ball_state(t)[0]
        if t < 13.3:
            return N(SPOT, NY, "happy", (1, 0.7), 0, hands=[(b[0] - 30, b[1] + 26), (b[0] + 30, b[1] + 26)])
        r = n_spin(t)
        fx, fy = finger_n(t)
        if t < T_NSPIN:
            return N(SPOT, NY, "careful", (0.3, -1), 0, cheek=0.3, hands=[(fx, fy), None])
        if t < T_FLY:
            return N(SPOT, NY - 8 * seg(t, T_NSPIN, T_FLY), "spinny", (0, 0), r, hands=[(fx, fy), None])
        if t < T_SW5 + 0.05:
            wob_ = 10 * math.sin(t * 9) * (1 - seg(t, T_FLY, T_SW5))
            return N(SPOT + wob_, NY, "dizzy", (0, 0), r + 8 * math.sin(t * 7), hands=[(fx, fy), None] if t < T_FLY + 0.6 else [None, None])
        if t < 16.3:
            return N(SPOT, NY - hop(t, T_SW5 + 0.05, T_SW5 + 0.35, 60), "joy", (0, 0), n_spin(t) % 360 * (1 - seg(t, T_SW5, T_SW5 + 0.2)))
        return N(SPOT, NY, "happy", (-1, 0))
    if t < T_SWAP6 + 0.45:
        x, y = arcp(t, T_SWAP6, T_SWAP6 + 0.45, (SPOT, NY), (WATCH, NY), 150)
        return N(x, y, "happy", (-1, 0), 0, 0.95, 1.05)
    # ---------- Grumpo's dunk: Nibbo watches
    if t < 19.55:
        if t < T_JUMP1:
            return N(WATCH, NY, "watch", (1, -0.2))
        if t < T_LAND1:
            return N(WATCH, NY, "wow", (1, -0.9))
        return N(WATCH, NY - hop(t, T_LAND1, T_LAND1 + 0.2, 12), "gape", (1, 0))
    if t < 20.0:
        x, y = arcp(t, 19.55, 20.0, (WATCH, NY), (500, NY), 220)
        return N(x, y, "happy", (1, 0), 0, 0.95, 1.05)
    # ---------- hopper ball dunk
    if t < T_HOPON:
        return N(500, NY, "sly" if t > 20.6 else "watch", (-1, 0) if t < 20.6 else (1, 0.5))
    if t < T_B1:
        bx, by = ball_state(t)[0]
        x, y = arcp(t, T_HOPON, T_B1, (500, NY), (bx, by - BR - NR * 0.86), 80)
        return N(x, y, "happy", (1, 0.5))
    if t < T_APEX:
        bx, by = ball_state(t)[0]
        ss = 1 + 0.06 * math.sin(t * 30)
        return N(bx, by - BR - NR * 0.86, "joy", (0, 0), 0, 1.0, 1.0, hands=[(bx - 50, by - 10), (bx + 50, by - 10)])
    if t < T_NDUNK:
        p = eio(seg(t, T_APEX, T_NDUNK))
        x, y = lerp(700, 735, p), lerp(760, 820, p)
        b = ball_state(t)[0]
        return N(x, y, "sly", (1, 0.5), 10 * p, hands=[(b[0] - 34, b[1] + 6), (b[0] + 30, b[1] + 10)])
    if t < T_NLET:
        rc = rim_state(t)
        p = eout(seg(t, T_NDUNK, T_NDUNK + 0.18))
        sw = 14 * math.sin((t - T_NDUNK) * 8) * math.exp(-(t - T_NDUNK) * 2)
        hx, hy = RX - 55, rc[1] + 4
        x = hx + (NR + 30) * math.sin(math.radians(-sw)) * 0.5 - 20
        y = lerp(820, hy + NR + 26, p)
        return N(x, y, "joy" if t < 22.4 else "happy", (0, -0.5), sw, hands=[(hx, hy), None])
    if t < T_NLAND:
        p = ein(seg(t, T_NLET, T_NLAND))
        return N(745, lerp(RY + NR + 30, NY, p), "happy", (0, 0), 0, 0.95, 1.05)
    if t < T_GRAB + 0.4:
        sx, sy = squash(t, T_NLAND, 0.25, 0.2)
        return N(745, NY - hop(t, T_NLAND + 0.25, T_NLAND + 0.5, 40), "joy" if t < 23.2 else "happy", (-1, 0), 0, sx, sy)
    # ---------- final
    if t < 23.8:
        x, y = arcp(t, T_GRAB + 0.4, 23.8, (745, NY), (650, NY), 90)
        return N(x, y, "watch", (-1, 0))
    if t < T_JUMP2 + 0.05:
        return N(650, NY, "wow", (-1, 0) if t < T_JUMP2 - 0.15 else (0, -1))
    if t < T_SLAM2:   # ducks as Grumpo flies over
        sy = 1 - 0.3 * math.sin(math.pi * seg(t, T_JUMP2, T_SLAM2))
        return N(650, NY + (1 - sy) * NR, "pain", (0, -1), 0, 1 + (1 - sy) * 0.6, sy)
    if t < T_NIDEA:
        return N(650, NY - hop(t, T_STUCK, T_STUCK + 0.3, 30), "gape" if t < 25.0 else "laugh", (1, -1))
    if t < T_NBACK:
        return N(650, NY, "sly", (1, -1), 0)
    if t < T_NRUN:
        x, y = arcp(t, T_NBACK, T_NRUN, (650, NY), (440, NY), 60)
        return N(x, y, "sly", (1, -1))
    if t < T_NJUMP:
        x = lerp(440, 600, ein(seg(t, T_NRUN, T_NJUMP)))
        return N(x, NY - walk_bob(t, T_NRUN, T_NJUMP, 3, 16), "angry", (1, -1), 12)
    gtop = None
    if t < T_NLAND2:
        g = g_state(t)
        tx, ty = RX, g["y"] - GR * g["sy"] - NR * 0.88
        x, y = arcp(t, T_NJUMP, T_NLAND2, (600, NY), (tx, ty), 280)
        return N(x, y, "angry", (1, -0.5), 20 * (1 - seg(t, T_NJUMP, T_NLAND2)))
    if t < T_SNAP:
        g = g_state(t)
        sx, sy = squash(t, T_NLAND2, 0.3, 0.25)
        y = g["y"] - GR * g["sy"] - NR * 0.88 * sy
        face = "innocent" if t < 27.0 else "gape"
        return N(g["x"], y, face, (0, 0.6) if t < 27.0 else (0, 1), 0, sx, sy)
    if t < T_CRASH:
        g = g_state(t)
        return N(g["x"], g["y"] - GR * g["sy"] - NR * 0.88, "gape", (0, -1))
    # bounce up and land back on top (above the rim crown)
    top = GY - GR - NR * 0.86
    if t < T_NBOUNCE:
        x, y = arcp(t, T_CRASH, T_NBOUNCE, (RX, top), (RX, top), 140)
        return N(x, y, "dizzy", (0, 0), 30 * seg(t, T_CRASH, T_NBOUNCE))
    sx, sy = squash(t, T_NBOUNCE, 0.3, 0.25)
    if T_BALLTOP <= t:
        sx2, sy2 = squash(t, T_BALLTOP, 0.25, 0.15)
        sx, sy = sx * sx2, sy * sy2
    face = "dizzy" if t < T_BALLTOP + 0.2 else ("wow" if t < 29.3 else "innocent")
    return N(RX, top + (1 - sy) * NR * 0.5, face, (0, -1) if t > T_BALLTOP else (0, 0), 0, sx, sy)


def finger_n(t):
    r = math.radians(n_spin(t))
    dx, dy = 12, -NR - 46
    return SPOT + dx * math.cos(r) - dy * math.sin(r), NY + dx * math.sin(r) + dy * math.cos(r)


# ---------------------------------------------------------------- ball
def ball_dribble(t):
    ph = (t % 0.32) / 0.32
    y = BALLY - 118 * abs(math.cos(math.pi * ph))
    return 695.0, y


def ball_state(t):
    """((x, y), layer, rot, squash)  layer: front | net | behind"""
    sp = 0.0
    if t < 0.95:
        x, y = ball_dribble(t)
        return (x, y), "front", 0, 0
    if t < T_SHOT1:
        p = eio(seg(t, 0.95, T_SHOT1))
        return (lerp(695, 545, p), lerp(1230, GY - 172, p)), "front", 0, 0
    if t < T_SW1:
        x, y = arcp(t, T_SHOT1, T_SW1, (545, GY - 172), (RX, RY - 34), 260)
        return (x, y), "front", -(t - T_SHOT1) * 700, 0
    if t < 2.95:
        (x, y), L = score_path(t, T_SW1, PICKX, 2.95)
        return (x, y), L, x * 1.2, 0
    # Nibbo granny shot
    if t < 3.15:
        p = eio(seg(t, 2.95, 3.15))
        return (lerp(PICKX, SPOT + 85, p), lerp(BALLY, NY + 55, p)), "front", PICKX * 1.2, 0
    if t < T_NSHOT1:
        sw = math.sin((t - 3.15) / (T_NSHOT1 - 3.15) * math.pi * 1.5)
        return (SPOT + 85, NY + 55 - 20 * sw - 120 * seg(t, T_NSHOT1 - 0.15, T_NSHOT1)), "front", 0, 0
    if t < T_NSW1:
        x, y = arcp(t, T_NSHOT1, T_NSW1, (SPOT + 85, NY - 65), (RX, RY - 34), 430)
        return (x, y), "front", -(t - T_NSHOT1) * 500, 0
    if t < 5.35:
        (x, y), L = score_path(t, T_NSW1, PICKX, 5.35)
        return (x, y), L, x * 1.2, 0
    # no-look over-the-head shot
    if t < 5.6:
        p = eio(seg(t, 5.35, 5.6))
        return (lerp(PICKX, 495, p), lerp(BALLY, GY - 170, p)), "front", 0, 0
    if t < T_SHOT2:
        return (495 - 22 * seg(t, T_SHOT2 - 0.2, T_SHOT2), GY - 170 + 10 * seg(t, T_SHOT2 - 0.2, T_SHOT2)), "front", 0, 0
    if t < T_SW2:
        x, y = arcp(t, T_SHOT2, T_SW2, (473, GY - 160), (RX, RY - 34), 300)
        return (x, y), "front", (t - T_SHOT2) * 600, 0
    if t < 7.65:
        (x, y), L = score_path(t, T_SW2, PICKX, 7.65)
        return (x, y), L, x * 1.2, 0
    # Nibbo: over the head -> straight up -> bonk on his own head -> in
    HTOP = NY - NR - BR + 6
    if t < 7.9:
        p = eio(seg(t, 7.65, 7.9))
        return (lerp(PICKX, SPOT, p), lerp(BALLY, HTOP - 40, p)), "front", 0, 0
    if t < T_UP:
        return (SPOT, HTOP - 40), "front", 0, 0
    if t < T_TOP:
        p = eout(seg(t, T_UP, T_TOP))
        return (SPOT + 4 * p, lerp(HTOP - 40, 770, p)), "front", (t - T_UP) * 300, 0
    if t < T_HEAD:
        p = ein(seg(t, T_TOP, T_HEAD))
        return (SPOT + 4, lerp(770, HTOP, p)), "front", (t - T_UP) * 300, 0
    if t < T_SW3:
        x, y = arcp(t, T_HEAD, T_SW3, (SPOT + 4, HTOP), (RX, RY - 34), 260)
        return (x, y), "front", -(t - T_HEAD) * 700, squash(t, T_HEAD, 0.15, 0.3)[1]
    if t < 10.45:
        (x, y), L = score_path(t, T_SW3, PICKX, 10.45)
        return (x, y), L, x * 1.2, 0
    # Grumpo finger spin
    FT = GY - GR - 52 - BR + 4
    if t < 10.7:
        p = eio(seg(t, 10.45, 10.7))
        return (lerp(PICKX, 545, p), lerp(BALLY, FT, p)), "front", 0, 0
    if t < T_FLICK:
        return (545, FT), "spin", (t - 10.7) * 1500, 0
    if t < T_SW4:
        x, y = arcp(t, T_FLICK, T_SW4, (545, FT), (RX, RY - 34), 200)
        return (x, y), "spin", (t - 10.7) * 1500, 0
    if t < 13.05:
        (x, y), L = score_path(t, T_SW4, PICKX, 13.05)
        return (x, y), L, x * 1.2, 0
    # Nibbo finger spin -> top spin -> clang -> rim roll -> in
    if t < 13.3:
        p = eio(seg(t, 13.05, 13.3))
        fx, fy = finger_n(13.3)
        return (lerp(PICKX, fx, p), lerp(BALLY, fy - BR + 4, p)), "front", 0, 0
    if t < T_FLY:
        r = math.radians(n_spin(t))
        fx, fy = finger_n(t)
        return (fx + BR * math.sin(r), fy - BR * math.cos(r)), "spin", (t - 13.3) * 1500, 0
    if t < T_CLANG:
        r = math.radians(n_spin(T_FLY))
        fx, fy = finger_n(T_FLY)
        a = (fx + BR * math.sin(r), fy - BR * math.cos(r))
        p = seg(t, T_FLY, T_CLANG)
        return (lerp(a[0], 905, p), lerp(a[1], 735, p)), "front", (t - 13.3) * 1500, 0
    if t < T_RIMON:
        x, y = arcp(t, T_CLANG, T_RIMON, (905, 735), (RX - RIM_RX + 8, RY - BR + 2), 120)
        return (x, y), "front", (t - 13.3) * 900, 0
    if t < T_RIMOFF:
        p = seg(t, T_RIMON, T_RIMOFF)
        phi = math.pi + p * math.pi * 2.25
        x = RX + (RIM_RX - 8) * math.cos(phi)
        y = RY - BR + 2 + (RIM_RY) * math.sin(phi)
        return (x, y), ("front" if math.sin(phi) > 0 else "behind"), phi * 180 / math.pi * 2, 0
    if t < T_SW5:
        phi = math.pi + math.pi * 2.25
        x0 = RX + (RIM_RX - 8) * math.cos(phi)
        p = ein(seg(t, T_RIMOFF, T_SW5))
        return (lerp(x0, RX, p), lerp(RY - BR + 2 + RIM_RY * math.sin(phi), RY - 34, p)), "net", 0, 0
    if t < 16.85:
        (x, y), L = score_path(t, T_SW5, PICKX, 16.85)
        return (x, y), L, x * 1.2, 0
    # Grumpo's slam dunk
    if t < 17.05:
        p = eio(seg(t, 16.85, 17.05))
        return (lerp(PICKX, SPOT + 60, p), lerp(BALLY, GY - 60, p)), "front", 0, 0
    if t < T_DUNK1:
        g = g_state(t)
        return (g["x"] + 70, g["y"] - 90), "front", 0, 0
    if t < 20.05:
        if t < T_DUNK1 + 0.08:
            return (RX, lerp(RY - 60, RY - 34, seg(t, T_DUNK1, T_DUNK1 + 0.08))), "front", 0, 0
        (x, y), L = score_path(t, T_DUNK1 + 0.08, 610, 20.05)
        return (x, y), L, x * 1.2, 0
    # Nibbo hopper ball
    if t < T_B1:
        return (610, BALLY), "front", 0, 0
    if t < T_APEX:
        if t < T_B2:
            x, y = arcp(t, T_B1, T_B2, (610, BALLY), (640, BALLY), 90)
            sq = squash(t, T_B1, 0.12, 0.3)[1]
        elif t < T_B3:
            x, y = arcp(t, T_B2, T_B3, (640, BALLY), (670, BALLY), 220)
            sq = squash(t, T_B2, 0.12, 0.35)[1]
        else:
            p = seg(t, T_B3, T_APEX)
            q = eout(p)
            x, y = lerp(670, 700, p), lerp(BALLY, 760 + BR + NR * 0.86, q)
            sq = squash(t, T_B3, 0.14, 0.45)[1]
        return (x, y), "front", x * 1.2, sq
    if t < T_NDUNK:
        p = eio(seg(t, T_APEX, T_NDUNK))
        a = (700, 760 + BR + NR * 0.86)
        if p < 0.5:
            q = p / 0.5
            return (lerp(a[0], 790, q), lerp(a[1], 700, q)), "front", 0, 0
        q = (p - 0.5) / 0.5
        return (lerp(790, RX, q), lerp(700, RY - 34, ein(q))), "front", 0, 0
    if t < T_GRAB:
        (x, y), L = score_path(t, T_NDUNK, 420, T_GRAB)
        return (x, y), L, x * 1.2, 0
    # final self-dunk
    if t < T_BACK:
        p = eio(seg(t, T_GRAB, T_BACK))
        g = g_state(t)
        return (lerp(420, g["x"] + 70, p), lerp(BALLY, g["y"] - 90, p)), "front", 0, 0
    if t < T_SLAM2:
        g = g_state(t)
        return (g["x"] + 70, g["y"] - 90), "front", 0, 0
    if t < T_STUCK + 0.1:
        p = seg(t, T_SLAM2, T_SLAM2 + 0.12)
        g = g_state(T_SLAM2)
        if p < 1:
            return (lerp(g["x"] + 70, RX, p), lerp(g["y"] - 90, RY - 34, p)), "front", 0, 0
        p2 = seg(t, T_SLAM2 + 0.12, T_STUCK + 0.1)
        return (RX, lerp(RY - 34, RY + 150, p2)), "net", 0, 0
    if t < T_BALLBACK:
        if t < T_STUCK + 0.3:
            p = ein(seg(t, T_STUCK + 0.1, T_STUCK + 0.3))
            return (RX, lerp(RY + 150, BALLY, p)), "front", 0, 0
        x, y = bounce_roll(t, T_STUCK + 0.3, T_STUCK + 1.4, RX, 80, (130, 70, 30))
        return (x, y), "front", x * 1.2, 0
    # the ball bounces back and lands on top of the stack
    if t < 28.45:
        x, y = arcp(t, T_BALLBACK, 28.45, (80, BALLY), (560, BALLY), 160)
        return (x, y), "front", x * 1.2, 0
    ntop = GY - GR - NR * 0.86 - NR - BR + 8
    if t < T_BALLTOP:
        x, y = arcp(t, 28.45, T_BALLTOP, (560, BALLY), (RX, ntop), 220)
        return (x, y), "front", x * 1.2, squash(t, 28.45, 0.12, 0.3)[1]
    sq = squash(t, T_BALLTOP, 0.25, 0.3)[1]
    return (RX, ntop + 8 * (1 - sq) * 4), "front", RX * 1.2, sq


# ---------------------------------------------------------------- drawing: props
def ball_svg(x, y, rot=0.0, sq=0.0, spin=False, t=0.0):
    sy = 1.0 if not sq else sq
    sx = 1.0 if not sq else 1 + (1 - sq) * 0.6
    r = BR
    o = [f'<g transform="translate({x:.1f} {y + (1 - sy) * r:.1f}) scale({sx:.3f} {sy:.3f})">',
         f'<circle r="{r}" fill="#c4521a"/><circle cx="-6" cy="-6" r="{r - 5}" fill="{ORANGE}"/>']
    if spin:
        ph = (rot % 90) / 90
        for k in range(3):
            xx = (ph + k / 3) % 1 * 2 * r - r
            w = math.sqrt(max(0, r * r - xx * xx))
            o.append(f'<path d="M{xx:.1f} {-w:.1f} Q {xx + (xx) * 0.35:.1f} 0 {xx:.1f} {w:.1f}" fill="none" stroke="{OL}" stroke-width="4"/>')
        o.append(f'<path d="M{-r} 0 H{r}" stroke="{OL}" stroke-width="4"/>')
    else:
        o.append(f'<g transform="rotate({rot:.1f})"><path d="M{-r} 0 H{r} M0 {-r} V{r}" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{-r*0.72:.1f} {-r*0.72:.1f} Q {-r*0.25:.1f} 0 {-r*0.72:.1f} {r*0.72:.1f} M{r*0.72:.1f} {-r*0.72:.1f} Q {r*0.25:.1f} 0 {r*0.72:.1f} {r*0.72:.1f}" fill="none" stroke="{OL}" stroke-width="4"/></g>')
    o.append(f'<circle r="{r}" fill="none" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{-r*0.4:.1f}" cy="{-r*0.5:.1f}" rx="{r*0.22:.1f}" ry="{r*0.11:.1f}" fill="#fff" opacity="0.45" transform="rotate(-35 {-r*0.4:.1f} {-r*0.5:.1f})"/></g>')
    return "".join(o)


def board_svg(t):
    o = []
    # pole + arm
    o.append(f'<rect x="948" y="740" width="36" height="{STAND - 740 + 10:.0f}" rx="6" fill="#5f6b7a" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="954" y="740" width="8" height="{STAND - 740:.0f}" fill="#8592a3"/>'
             f'<path d="M948 790 H905 M948 830 L905 790" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M948 790 H905 M948 830 L905 790" stroke="#5f6b7a" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="966" cy="{STAND + 6:.0f}" rx="44" ry="10" fill="#2f2a3a" opacity="0.35"/>')
    # board
    o.append(f'<rect x="700" y="690" width="240" height="196" rx="10" fill="#f6f8fb" stroke="{OL}" stroke-width="7"/>'
             f'<rect x="712" y="702" width="216" height="172" rx="6" fill="none" stroke="#d63a2a" stroke-width="7"/>'
             f'<rect x="772" y="784" width="96" height="84" fill="none" stroke="#d63a2a" stroke-width="7"/>'
             f'<path d="M720 710 l60 0 l-60 50z" fill="#ffffff" opacity="0.8"/>')
    rs = rim_state(t)
    # bracket (always) + broken bolts after snap
    o.append(f'<rect x="{RX-18:.0f}" y="878" width="36" height="20" rx="4" fill="#8a96a6" stroke="{OL}" stroke-width="5"/>')
    if rs is None:
        w = math.sin((t - T_SNAP) * 30) * math.exp(-(t - T_SNAP) * 3) * 12
        o.append(f'<path d="M{RX-8:.0f} 896 l{-4 + w:.1f} 14 M{RX+8:.0f} 896 l{4 + w:.1f} 12" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    return "".join(o)


def net_path(cx, cy, ry, k=0.0, stretch=0.0, bulge=0.0):
    """net hanging under a rim at (cx,cy). returns (back_svg, front_svg)."""
    L = 96 + 40 * k + stretch
    bw = 40 + 8 * k + bulge
    top_l, top_r = cx - RIM_RX + 4, cx + RIM_RX - 4
    bot_l, bot_r = cx - bw, cx + bw
    by = cy + L
    o = []
    n = 6
    for i in range(n + 1):
        u = i / n
        xt = lerp(top_l, top_r, u)
        xb = lerp(bot_l, bot_r, u)
        xm = lerp(xt, xb, 0.5) + (u - 0.5) * bulge * 1.2
        o.append(f'M{xt:.1f} {cy + ry * 0.6:.1f} Q {xm:.1f} {cy + L * 0.5:.1f} {xb:.1f} {by:.1f}')
    for i in range(n):
        u0, u1 = i / n, (i + 1) / n
        o.append(f'M{lerp(top_l, top_r, u0):.1f} {cy + ry*0.6:.1f} L{lerp(bot_l, bot_r, u1):.1f} {by:.1f} M{lerp(top_l, top_r, u1):.1f} {cy + ry*0.6:.1f} L{lerp(bot_l, bot_r, u0):.1f} {by:.1f}')
    d = " ".join(o)
    s = (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round" opacity="0.9"/>'
         f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>'
         f'<path d="M{bot_l:.1f} {by:.1f} Q {cx:.1f} {by + 10:.1f} {bot_r:.1f} {by:.1f}" fill="none" stroke="#ffffff" stroke-width="4"/>')
    return s


def rim_halves(cx, cy, ry, rot=0.0):
    back = (f'<g transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})"><path d="M{cx - RIM_RX:.1f} {cy:.1f} A{RIM_RX} {ry:.1f} 0 0 1 {cx + RIM_RX:.1f} {cy:.1f}" fill="none" stroke="{OL}" stroke-width="14"/>'
            f'<path d="M{cx - RIM_RX:.1f} {cy:.1f} A{RIM_RX} {ry:.1f} 0 0 1 {cx + RIM_RX:.1f} {cy:.1f}" fill="none" stroke="#b8360e" stroke-width="7"/></g>')
    front = (f'<g transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})"><path d="M{cx - RIM_RX:.1f} {cy:.1f} A{RIM_RX} {ry:.1f} 0 0 0 {cx + RIM_RX:.1f} {cy:.1f}" fill="none" stroke="{OL}" stroke-width="15"/>'
             f'<path d="M{cx - RIM_RX:.1f} {cy:.1f} A{RIM_RX} {ry:.1f} 0 0 0 {cx + RIM_RX:.1f} {cy:.1f}" fill="none" stroke="#ff6a2a" stroke-width="8"/>'
             f'<path d="M{cx - RIM_RX*0.6:.1f} {cy + ry*0.75:.1f} Q {cx:.1f} {cy + ry*1.05:.1f} {cx + RIM_RX*0.2:.1f} {cy + ry*0.95:.1f}" fill="none" stroke="#ffb07a" stroke-width="3"/></g>')
    return back, front


def world_back(t):
    o = [f'<rect x="-900" y="-800" width="3000" height="3000" fill="url(#sky2)"/>']
    o.append(sun(180, 560))
    o.append(cloud(380 + 12 * math.sin(t * 0.3), 640, 0.7))
    o.append(cloud(1150 - 10 * t, 520, 0.6))
    o.append(hills(-300, 1500, 1120))
    for k, x in enumerate([60, 330, 640, 1010, 1260]):
        o.append(tree(x, 1150 + 8 * math.cos(k), 1.05 + 0.1 * (k % 2)))
    # chain-link fence
    o.append(f'<rect x="-900" y="1000" width="3000" height="350" fill="url(#mesh)" opacity="0.85"/>')
    o.append(f'<path d="M-900 1000 H2100" stroke="{OL}" stroke-width="14"/><path d="M-900 1000 H2100" stroke="#9aa6b4" stroke-width="7"/>')
    for x in range(-300, 1700, 330):
        o.append(f'<rect x="{x-9}" y="990" width="18" height="360" rx="5" fill="#9aa6b4" stroke="{OL}" stroke-width="5"/>'
                 f'<circle cx="{x}" cy="988" r="14" fill="#9aa6b4" stroke="{OL}" stroke-width="5"/>')
    return o


def court_svg():
    o = []
    top = STAND - 70
    o.append(f'<rect x="-900" y="{top:.0f}" width="3000" height="170" fill="#4f6a86" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="-900" y="{top+6:.0f}" width="3000" height="22" fill="#5e7b98"/>')
    # painted key (paint) under the hoop + free-throw arc
    o.append(f'<path d="M640 {top:.0f} L610 {top+170:.0f} H1060 L1010 {top:.0f}Z" fill="#c8513a" stroke="#ffffff" stroke-width="7"/>')
    o.append(f'<path d="M640 {top:.0f} Q 470 {top+85:.0f} 610 {top+170:.0f}" fill="none" stroke="#ffffff" stroke-width="7"/>')
    o.append(f'<path d="M-900 {top+150:.0f} H2100" stroke="#ffffff" stroke-width="7" opacity="0.9"/>')
    o.append(f'<path d="M180 {top:.0f} Q 110 {top+80:.0f} 150 {top+170:.0f}" fill="none" stroke="#ffffff" stroke-width="7" opacity="0.9"/>')
    # cracks / texture
    rnd = random.Random(3)
    for k in range(40):
        x = rnd.uniform(-300, 1400)
        y = rnd.uniform(top + 30, top + 160)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(2, 5):.1f}" fill="#3e566f" opacity="0.6"/>')
    o.append(f'<path d="M300 {top+120:.0f} l30 10 l20 -8 l26 14" fill="none" stroke="#3a4f66" stroke-width="3"/>')
    # curb + grass + dirt cross-section
    base = top + 170
    o.append(f'<rect x="-900" y="{base:.0f}" width="3000" height="28" fill="#c9ccd4" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-900" y="{base+28:.0f}" width="3000" height="900" fill="url(#dirt2)" stroke="{OL}" stroke-width="5"/>')
    for (x, y, rx, ry) in [(120, base + 120, 40, 24), (560, base + 220, 54, 30), (930, base + 140, 34, 20), (330, base + 330, 46, 26), (780, base + 380, 30, 18)]:
        o.append(f'<ellipse cx="{x}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    # pole foundation in the dirt
    o.append(f'<rect x="926" y="{base+28:.0f}" width="80" height="150" fill="#a7a9b3" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M940 {base+60:.0f} h50 M940 {base+100:.0f} h50" stroke="#8a8c96" stroke-width="4"/>')
    o.append(f'<path d="M420 {base+40:.0f} q-20 50 10 90 q20 34 -10 70" fill="none" stroke="#6a4027" stroke-width="6" stroke-linecap="round"/>')
    return "".join(o)


EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.22"/></radialGradient>'
              '<pattern id="mesh" width="34" height="34" patternUnits="userSpaceOnUse">'
              '<path d="M0 17 L17 0 L34 17 L17 34Z" fill="none" stroke="#7b8796" stroke-width="3"/></pattern>')


# ---------------------------------------------------------------- characters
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


def dust(x, y, p, n=6, spread=160):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.pi * (k / (n - 1))
        d = spread * eout(p)
        cx, cy = x - math.cos(a) * d, y - math.sin(a) * d * 0.35
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{14+22*p:.1f}" fill="#e8ecf2" stroke="#a8b0bc" stroke-width="3" opacity="{(1-p)*0.7:.2f}"/>')
    return "".join(o)


def heart_pop(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = min(1, p * 5) * s
    yy = y - 50 * p
    return (f'<g transform="translate({x:.1f} {yy:.1f}) scale({sc:.2f})" opacity="{1 - max(0, p - 0.7) / 0.3:.2f}">'
            '<path d="M0 22 C -34 0 -30 -26 -12 -26 C -4 -26 0 -18 0 -14 C 0 -18 4 -26 12 -26 C 30 -26 34 0 0 22Z" fill="#ff4a6a" stroke="#221c2e" stroke-width="5"/></g>')


# ---------------------------------------------------------------- camera
CAM = [(0.0, (545, 1060, 1.30)), (1.2, (565, 1040, 1.28)), (2.3, (545, 1060, 1.30)),
       (7.9, (545, 1060, 1.30)), (8.4, (545, 1010, 1.27)), (9.2, (545, 1050, 1.30)),
       (13.5, (545, 1060, 1.32)), (14.5, (620, 1020, 1.28)), (16.2, (545, 1060, 1.30)),
       (17.3, (545, 1060, 1.30)), (18.2, (615, 1025, 1.28)), (19.6, (580, 1050, 1.30)),
       (20.6, (580, 1050, 1.30)), (21.5, (585, 1000, 1.27)), (22.9, (575, 1050, 1.30)),
       (23.4, (520, 1060, 1.27)), (24.0, (520, 1060, 1.27)), (24.6, (660, 960, 1.28)),
       (25.1, (740, 880, 1.34)), (26.0, (680, 880, 1.28)), (26.6, (760, 850, 1.32)),
       (27.2, (770, 860, 1.36)), (27.6, (740, 1030, 1.36)), (28.2, (680, 1060, 1.30)),
       (29.2, (760, 1050, 1.44)), (DUR, (765, 1050, 1.48))]
SHAKES = [(T_SW5 + 0.3, 7, 0.3), (T_DUNK1, 9, 0.3), (T_LAND1, 10, 0.35), (T_STUCK, 8, 0.3), (T_NLAND2, 9, 0.3),
          (T_SNAP, 6, 0.25), (T_CRASH, 16, 0.45), (T_CLANG, 5, 0.2)]


def camera(t):
    c = kv(t, CAM)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return c[0] + amp * math.sin(t * 93), c[1] + amp * math.cos(t * 79), c[2]


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cxx, cyy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    (bx, by), layer, brot, bsq = ball_state(t)
    spin = layer == "spin"
    L = world_back(t)
    L.append(court_svg())
    L.append(board_svg(t))
    rs = rim_state(t)
    # shadows
    L.append(shadow(g["x"], STAND + 4, 120 * g["sx"], cl(1 - (GY - g["y"]) / 500)))
    L.append(shadow(n["x"], STAND + 4, 110 * n["sx"], cl(1 - (NY - n["y"]) / 500)))
    L.append(shadow(bx, STAND + 4, 46, cl(1 - (BALLY - by) / 500)))
    ball = ball_svg(bx, by, brot, bsq, spin, t)
    g_in_rim = T_STUCK <= t < T_SNAP
    if rs is not None:
        cx_, cy_, ry_, _ = rs
        back, front = rim_halves(cx_, cy_, ry_)
        k = net_kick(t)
        stretch = 0
        bulge = 0
        if g_in_rim:
            stretch, bulge = 60, 70
        net = net_path(cx_, cy_, ry_, k, stretch, bulge)
        L.append(back)
        if layer == "behind":
            L.append(ball)
        if g_in_rim:
            L.append(g_body(ctx, g, t))
            L.append(net)
            L.append(front)
            L.append(g_hands(g))
        else:
            if layer == "net":
                L.append(ball)
            L.append(net)
            L.append(front)
    # characters
    if not g_in_rim:
        L.append(g_body(ctx, g, t))
    L.append(n_body(ctx, n, t))
    # crown rim + net veil after the crash
    if t >= T_SNAP:
        if t < T_CRASH:
            p = ein(seg(t, T_SNAP, T_CRASH))
            cy_ = lerp(RY + 30, GY, p)
            back, front = rim_halves(RX, cy_, RIM_RY + 12)
            L.insert(len(L) - 2, back)
            L.append(net_path(RX, cy_, RIM_RY + 12, 0, 60, 70))
            L.append(front)
        else:
            sx, sy = g["sx"], g["sy"]
            cy_ = g["y"] - 92 * sy
            tilt = -8 + 3 * math.sin((t - T_CRASH) * 10) * math.exp(-(t - T_CRASH) * 2)
            back, front = rim_halves(RX + 4, cy_, RIM_RY + 4, tilt)
            # net drapes down over his face (veil)
            veil = net_path(RX + 4, cy_, RIM_RY + 4, 0, -14, 30)
            L.insert(len(L) - 1, back)
            L.insert(len(L) - 1, veil)
            L.insert(len(L) - 1, front)
    if layer in ("front", "spin"):
        L.append(ball)
    if not g_in_rim:
        L.append(g_hands(g))
    L.append(n_hands(n))

    # ---------------- effects
    FX = []
    for ts in SWISHES:
        if ts <= t < ts + 0.5 and ts not in (T_DUNK1 + 0.05, T_SLAM2 + 0.12):
            FX.append(glint(RX + 90, RY + 40, seg(t, ts, ts + 0.5), 0.8))
    if T_SW1 + 0.1 <= t < T_SW1 + 0.8:
        FX.append(symbol(g["x"] - 10, g["y"] - 185, "!", seg(t, T_SW1 + 0.1, T_SW1 + 0.8), "#ff8a00") if False else "")
    if T_NSW1 + 0.02 <= t < T_NSW1 + 0.7:
        FX.append(symbol(g["x"] + 10, g["y"] - 185, "!", seg(t, T_NSW1 + 0.02, T_NSW1 + 0.7)))
    if T_SW2 + 0.05 <= t < T_SW2 + 0.7:
        FX.append(symbol(n["x"], n["y"] - 170, "!", seg(t, T_SW2 + 0.05, T_SW2 + 0.7), "#ff8a00"))
    if T_HEAD <= t < T_HEAD + 0.3:
        FX.append(impact(SPOT, NY - NR - 6, seg(t, T_HEAD, T_HEAD + 0.3)))
    if T_HEAD + 0.15 <= t < T_SW3:
        FX.append(stars_ring(n["x"], n["y"] - 125, t, 55))
    if T_SW3 <= t < T_SW3 + 0.7:
        FX.append(symbol(g["x"] + 10, g["y"] - 190, "!", seg(t, T_SW3, T_SW3 + 0.7)))
    if 10.9 <= t < 11.45:
        FX.append(glint(565, GY - GR - 110, seg(t, 10.9, 11.45), 0.7))
    if 12.2 <= t < T_SWAP5:
        FX.append(puff_lines(SPOT - 40, GY + 10, seg(t, 12.2, 12.6), 250))
    if T_NSPIN <= t < T_FLY + 0.6:
        op = 0.8 * seg(t, T_NSPIN, T_NSPIN + 0.3) * (1 - seg(t, T_FLY, T_FLY + 0.6))
        for k in range(3):
            a = t * 12 + k * 2.1
            FX.append(f'<path d="M{SPOT - 150:.0f} {NY - 40 + 40*k:.0f} q -30 {20*math.sin(a):.1f} -10 40" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{op:.2f}"/>'
                      f'<path d="M{SPOT + 150:.0f} {NY - 40 + 40*k:.0f} q 30 {20*math.sin(a):.1f} 10 40" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{op:.2f}"/>')
    if T_FLY <= t < T_CLANG:
        FX.append(speed_lines(bx, by, -25, 0.8))
    if T_CLANG <= t < T_CLANG + 0.3:
        FX.append(impact(905, 735, seg(t, T_CLANG, T_CLANG + 0.3)))
    if T_FLY + 0.1 <= t < T_SW5 + 0.1:
        FX.append(stars_ring(n["x"], n["y"] - 125, t, 55))
    if T_RIMON <= t < T_RIMOFF:
        FX.append(sweat(g["x"] + 100, g["y"] - 100, ((t - T_RIMON) * 2.2) % 1, 1.0))
    if T_SW5 + 0.3 <= t < T_SW5 + 0.6:
        FX.append(dust(g["x"], STAND, seg(t, T_SW5 + 0.3, T_SW5 + 0.6), 6, 150))
    if T_RUN1 <= t < T_JUMP1 or T_RUN2 <= t < T_JUMP2:
        FX.append(speed_lines(g["x"] - 140, g["y"], 0, 0.8))
    if T_JUMP1 <= t < T_JUMP1 + 0.3:
        FX.append(dust(630, STAND, seg(t, T_JUMP1, T_JUMP1 + 0.3), 5, 120))
    if T_DUNK1 <= t < T_DUNK1 + 0.3:
        FX.append(impact(RX, RY, seg(t, T_DUNK1, T_DUNK1 + 0.3)))
        FX.append(burst_lines(RX, RY, seg(t, T_DUNK1, T_DUNK1 + 0.35), 50, 170, 10, "#fff6a8", 8))
    if T_LAND1 <= t < T_LAND1 + 0.5:
        FX.append(dust(742, STAND, seg(t, T_LAND1, T_LAND1 + 0.5), 7, 200))
    if T_NDUNK <= t < T_NDUNK + 0.6:
        FX.append(symbol(g["x"] + 10, g["y"] - 190, "!", seg(t, T_NDUNK, T_NDUNK + 0.6)))
        for k in range(3):
            FX.append(star_twinkle(RX - 80 + 80 * k, RY - 60 - 30 * (k % 2), cl(seg(t, T_NDUNK, T_NDUNK + 0.6) * 1.2 - k * 0.1)))
    if 22.45 <= t < T_GRAB:
        FX.append(sweat(g["x"] - 100, g["y"] - 90, ((t - 22.45) * 2.5) % 1, 1.0))
    if T_JUMP2 <= t < T_JUMP2 + 0.35:
        FX.append(dust(470, STAND, seg(t, T_JUMP2, T_JUMP2 + 0.35), 6, 150))
    if T_STUCK <= t < T_STUCK + 0.3:
        FX.append(impact(RX, RY - 20, seg(t, T_STUCK, T_STUCK + 0.3)))
    if T_STUCK + 0.2 <= t < T_NLAND2:
        FX.append(sweat(RX + 90, g["y"] - 110, ((t - T_STUCK) * 2.4) % 1, 1.0))
    if T_NIDEA <= t < T_NIDEA + 0.5:
        FX.append(symbol(n["x"], n["y"] - 170, "!", seg(t, T_NIDEA - 0.05, T_NIDEA + 0.6), "#ff8a00"))
    if T_NRUN <= t < T_NJUMP:
        FX.append(speed_lines(n["x"] - 120, n["y"], 0, 0.7))
    if T_NLAND2 <= t < T_NLAND2 + 0.3:
        FX.append(impact(RX, n["y"] + NR * 0.8, seg(t, T_NLAND2, T_NLAND2 + 0.3)))
    if T_NLAND2 + 0.35 <= t < T_SNAP:
        FX.append(sweat(RX - 90, g["y"] - 90, ((t - T_NLAND2) * 2.6) % 1, 1.0))
        if (t * 3) % 1 < 0.5:
            FX.append(f'<path d="M{RX+70:.0f} {RY+4:.0f} l14 -10 l-4 14 l14 -6" fill="none" stroke="#fff6a8" stroke-width="5" stroke-linecap="round"/>')
    if T_SNAP <= t < T_SNAP + 0.3:
        FX.append(burst_lines(RX, RY - 10, seg(t, T_SNAP, T_SNAP + 0.3), 30, 110, 8, "#fff6a8", 7))
    if T_CRASH <= t < T_CRASH + 0.6:
        FX.append(dust(RX, STAND, seg(t, T_CRASH, T_CRASH + 0.6), 8, 240))
        FX.append(impact(RX, STAND - 20, seg(t, T_CRASH, T_CRASH + 0.25), "#fff6a8"))
    if T_CRASH + 0.2 <= t < 28.8:
        FX.append(stars_ring(RX, GY - 110, t, 90))
    if T_BALLTOP <= t < T_BALLTOP + 0.4:
        FX.append(impact(RX, n["y"] - NR, seg(t, T_BALLTOP, T_BALLTOP + 0.3)))
    if 29.3 <= t:
        FX.append(glint(RX + 70, GY - 260, seg(t, 29.3, 29.8), 0.7))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#78bdf5"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Copy my shot", "IF YOU CAN!"))


# ---------------------------------------------------------------- sound
def swish_fx(ts, g=1.0):
    sfx(ts - 0.02, "net_swish", 0.9 * g, 1.25)
    sfx(ts + 0.38, "ball_bounce", 0.7 * g, 1.0)
    sfx(ts + 0.62, "ball_bounce", 0.45 * g, 1.1)
    sfx(ts + 0.8, "ball_bounce", 0.3 * g, 1.2)


def build_sfx():
    for k in range(3):
        sfx(k * 0.32 + 0.16, "ball_bounce", 0.8, 1.0)
    sfx(T_SHOT1 - 0.12, "hop", 0.5, 0.9); sfx(T_SHOT1, "whoosh", 0.5, 1.3)
    swish_fx(T_SW1); sfx(T_SW1 + 0.05, "ding", 0.35, 1.6)
    sfx(2.0, "blip", 0.35, 1.0); sfx(2.3, "blip", 0.35, 0.8)
    sfx(T_SWAP1, "footstep", 0.4, 0.8); sfx(T_SWAP1 + 0.2, "footstep", 0.4, 0.85); sfx(T_SWAP1, "hop", 0.5, 1.5)
    sfx(3.2, "squeak", 0.3, 1.6)
    sfx(T_NSHOT1, "whoosh", 0.4, 1.7); sfx(T_NSHOT1 + 0.02, "boing", 0.3, 1.9)
    swish_fx(T_NSW1); sfx(T_NSW1 + 0.04, "cheer", 0.45, 1.7); sfx(T_NSW1, "gasp", 0.6, 0.85)
    sfx(T_SWAP2, "hop", 0.5, 1.5); sfx(T_SWAP2, "footstep", 0.4, 0.8); sfx(T_SWAP2 + 0.2, "footstep", 0.4, 0.85)
    sfx(5.7, "grumble", 0.35, 1.0)
    sfx(T_SHOT2, "whoosh", 0.5, 1.2)
    swish_fx(T_SW2); sfx(T_SW2 + 0.05, "ding", 0.3, 1.5)
    sfx(6.75, "clap", 0.4, 1.2); sfx(6.85, "clap", 0.35, 1.3)
    sfx(T_SW2 + 0.06, "gasp", 0.4, 1.8)
    sfx(T_SWAP3, "hop", 0.5, 1.5); sfx(T_SWAP3, "footstep", 0.4, 0.8); sfx(T_SWAP3 + 0.2, "footstep", 0.4, 0.85)
    sfx(T_UP, "whoosh", 0.5, 1.6); sfx(T_TOP - 0.1, "rise", 0.3, 1.4)
    sfx(8.35, "laugh", 0.5, 0.8)
    sfx(T_TOP + 0.05, "fall_whistle", 0.4, 1.5)
    sfx(T_HEAD, "bonk", 1.0, 1.1); sfx(T_HEAD + 0.02, "ball_bounce", 0.8, 1.3); sfx(T_HEAD + 0.05, "yelp", 0.45, 1.9)
    sfx(T_HEAD + 0.15, "tweet", 0.35, 1.6)
    swish_fx(T_SW3); sfx(T_SW3 + 0.02, "gasp", 0.8, 0.8); sfx(T_SW3 + 0.1, "cheer", 0.4, 1.8)
    sfx(T_SWAP4, "hop", 0.5, 1.5); sfx(T_SWAP4, "footstep", 0.4, 0.8); sfx(T_SWAP4 + 0.2, "footstep", 0.4, 0.85)
    sfx(10.7, "whirr", 0.45, 1.6); sfx(11.0, "shine", 0.4, 1.3)
    sfx(T_FLICK, "flick", 0.7, 1.0); sfx(T_FLICK + 0.02, "whoosh", 0.4, 1.4)
    swish_fx(T_SW4); sfx(T_SW4 + 0.05, "ding", 0.3, 1.5)
    sfx(12.25, "blow", 0.6, 1.1)
    sfx(T_SWAP5, "hop", 0.5, 1.5); sfx(T_SWAP5, "footstep", 0.4, 0.8); sfx(T_SWAP5 + 0.2, "footstep", 0.4, 0.85)
    sfx(13.35, "whirr", 0.35, 1.8)
    sfx(T_NSPIN, "spin_up", 0.7, 1.1); sfx(T_NSPIN + 0.4, "whirr", 0.5, 2.1)
    sfx(T_FLY, "whoosh", 0.7, 1.4); sfx(T_FLY + 0.02, "yelp", 0.4, 2.0)
    sfx(T_CLANG, "clank", 0.9, 1.0); sfx(T_CLANG + 0.01, "glass_clang", 0.4, 1.3)
    sfx(T_CLANG + 0.03, "gasp", 0.6, 0.85)
    sfx(T_RIMON, "clank", 0.45, 1.6)
    sfx(T_RIMON + 0.05, "ball_roll", 0.6, 1.4)
    sfx(T_FLY + 0.2, "tweet", 0.3, 1.5)
    swish_fx(T_SW5); sfx(T_SW5 + 0.05, "cheer", 0.4, 1.8)
    sfx(T_SW5 + 0.05, "grumble", 0.6, 0.85); sfx(T_SW5 + 0.3, "thud", 0.9, 0.75)
    sfx(T_SWAP6, "footstep", 0.5, 0.75); sfx(T_SWAP6 + 0.2, "footstep", 0.5, 0.8)
    for k in range(2):
        sfx(17.1 + k * 0.17, "footstep", 0.45, 0.8)
    for k in range(3):
        sfx(T_RUN1 + 0.05 + k * 0.13, "footstep", 0.6, 0.85 + 0.05 * k)
    sfx(T_RUN1, "zoom", 0.5, 0.9)
    sfx(T_JUMP1, "boing", 0.6, 0.7); sfx(T_JUMP1 + 0.05, "whoosh", 0.7, 0.8)
    sfx(T_DUNK1, "clank", 1.0, 0.75); sfx(T_DUNK1 + 0.02, "net_swish", 0.8, 1.0); sfx(T_DUNK1 + 0.04, "thud", 0.5, 1.2)
    sfx(T_DUNK1 + 0.15, "creak", 0.6, 0.8); sfx(T_DUNK1 + 0.5, "creak", 0.5, 0.9)
    sfx(T_DUNK1 + 0.45, "ball_bounce", 0.7, 1.0); sfx(T_DUNK1 + 0.7, "ball_bounce", 0.45, 1.1)
    sfx(T_LET1, "twang", 0.7, 0.9); sfx(T_LAND1, "thud", 1.0, 0.7)
    sfx(19.6, "footstep", 0.4, 0.8); sfx(19.85, "footstep", 0.4, 0.8)
    sfx(19.55, "hop", 0.45, 1.5)
    sfx(20.1, "blip_down", 0.4, 0.9); sfx(20.4, "blip", 0.4, 1.0); sfx(20.65, "laugh", 0.6, 0.85)
    sfx(T_HOPON, "hop", 0.5, 1.6)
    sfx(T_B1, "boing", 0.6, 1.4); sfx(T_B2, "boing", 0.7, 1.15); sfx(T_B3, "boing", 0.9, 0.9)
    sfx(T_B3 + 0.02, "sproing", 0.6, 1.0); sfx(T_B3 + 0.05, "whoosh", 0.5, 1.2)
    sfx(T_APEX, "whoosh", 0.5, 1.6)
    sfx(T_NDUNK, "clank", 0.6, 1.4); sfx(T_NDUNK + 0.02, "net_swish", 0.8, 1.3)
    sfx(T_NDUNK + 0.05, "gasp", 0.8, 0.8); sfx(T_NDUNK + 0.1, "cheer", 0.5, 1.8)
    sfx(T_NDUNK + 0.4, "ball_bounce", 0.7, 1.0); sfx(T_NDUNK + 0.65, "ball_bounce", 0.45, 1.1)
    sfx(T_NLAND, "hop", 0.4, 1.7)
    sfx(22.45, "grumble", 0.8, 0.8)
    sfx(T_GRAB, "ball_bounce", 0.4, 0.9)
    sfx(T_BACK + 0.1, "footstep", 0.5, 0.8); sfx(T_BACK + 0.25, "footstep", 0.5, 0.8)
    sfx(T_RUN2 - 0.05, "rev", 0.4, 1.4)
    for k in range(4):
        sfx(T_RUN2 + 0.04 + k * 0.11, "footstep", 0.7, 0.85 + 0.05 * k)
    sfx(T_RUN2, "zoom", 0.6, 0.85)
    sfx(T_JUMP2, "boing", 0.8, 0.6); sfx(T_JUMP2 + 0.05, "whoosh", 0.8, 0.7)
    sfx(T_JUMP2 + 0.1, "yelp", 0.4, 1.8)
    sfx(T_SLAM2, "clank", 0.7, 0.8); sfx(T_SLAM2 + 0.1, "net_swish", 0.6, 1.1)
    sfx(T_STUCK, "squish", 1.0, 0.8); sfx(T_STUCK + 0.02, "clank", 0.8, 0.65); sfx(T_STUCK + 0.05, "thud", 0.7, 0.9)
    sfx(T_STUCK + 0.3, "ball_bounce", 0.6, 1.0); sfx(T_STUCK + 0.6, "ball_bounce", 0.4, 1.1); sfx(T_STUCK + 0.85, "ball_bounce", 0.25, 1.2)
    sfx(T_STUCK + 0.2, "strain", 0.7, 0.85); sfx(25.2, "strain", 0.6, 0.8); sfx(25.7, "grumble", 0.5, 0.9)
    sfx(25.0, "creak", 0.4, 1.0)
    sfx(T_NIDEA - 0.05, "ding", 0.5, 1.6)
    sfx(T_NBACK, "hop", 0.4, 1.6)
    for k in range(2):
        sfx(T_NRUN + 0.05 + k * 0.1, "footstep", 0.4, 1.4)
    sfx(T_NJUMP, "boing", 0.7, 1.3); sfx(T_NJUMP + 0.04, "whoosh", 0.6, 1.3)
    sfx(T_NLAND2, "squish", 0.9, 1.0); sfx(T_NLAND2 + 0.02, "clank", 0.6, 0.7); sfx(T_NLAND2 + 0.05, "yelp", 0.6, 0.85)
    sfx(T_NLAND2 + 0.3, "creak", 0.8, 0.8); sfx(T_NLAND2 + 0.7, "creak", 0.9, 0.7); sfx(T_NLAND2 + 0.5, "gulp", 0.5, 1.0)
    sfx(T_SNAP, "snap", 1.0, 0.8); sfx(T_SNAP + 0.02, "clank", 0.6, 0.9)
    sfx(T_SNAP + 0.05, "fall_whistle", 0.5, 1.0)
    sfx(T_CRASH, "thud", 1.0, 0.6); sfx(T_CRASH + 0.01, "crash_bush" if False else "metal_crash", 0.5, 0.8); sfx(T_CRASH + 0.03, "net_swish", 0.5, 0.8)
    sfx(T_CRASH + 0.2, "tweet", 0.4, 1.5)
    sfx(T_NBOUNCE, "boing", 0.6, 1.5); sfx(T_NBOUNCE + 0.02, "squish", 0.4, 1.4)
    sfx(T_BALLBACK, "ball_bounce", 0.6, 1.0); sfx(28.45, "ball_bounce", 0.7, 1.05)
    sfx(T_BALLTOP, "ball_bounce", 0.8, 1.2); sfx(T_BALLTOP + 0.02, "boing", 0.5, 1.8)
    sfx(29.3, "blip", 0.4, 1.5)
    sfx(29.5, "sigh", 0.6, 0.85)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
