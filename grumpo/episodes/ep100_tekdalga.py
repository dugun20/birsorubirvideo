"""Grumpo & Nibbo — Episode 100: They waited all day FOR 1 WAVE! (surf spot, side view + underwater cross-section, 60 fps).

1 thing, 2 people: a totally flat sea ... and ONE single wave of the day. Both want to ride it.
Structure G (race) + tow: paddle race to the peak; Grumpo grabs Nibbo's leash and yanks her back over his head;
Grumpo catches the wave and rides it, runs Nibbo over; she sinks, grabs HIS leash underwater and water-skis behind him,
slingshots onto the nose of his board; shove war on one board (belly bump / butt bump / face-to-face push) while the lip
curls over them; the wave crashes, both tumble in the whitewater.
Ending (Grumpo wins): the whitewater spits Grumpo out onto his board, he rides to the beach, plants the board in the sand
and leans on it; Nibbo rolls up on the sand with a seaweed wig + starfish, spits water. Grumpo laughs, winks.
Hook: "They waited all day" / "FOR 1 WAVE!"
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
def G(x, y, face="glare", look=(1, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None)):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands), "car": False}


def N(x, y, face="happy", look=(0, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None)):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands), "foam": 0.0}




# ---------------------------------------------------------------- extra faces (ep97)
def g_face7(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """extra Grumpo faces: zen (closed calm eyes, serene smile), sleep (snoring), puff (inhaling, cheeks blown)."""
    ink = INK
    base = "#9466e0"
    if kind not in ("zen", "sleep", "puff"):
        return g_face6(x, y, s, rot, sx, sy, kind, t, look)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    brows_calm = f'<path d="M-72 -28 Q -44 -34 -16 -26 M72 -28 Q 44 -34 16 -26" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    if kind == "zen":
        o.append(cover + f'<path d="M-58 20 q20 12 40 0 M18 20 q20 12 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>' + brows_calm +
                 f'<path d="M-26 66 q26 16 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "sleep":
        br = 0.5 + 0.5 * math.sin(t * 5.7)
        o.append(cover + f'<path d="M-58 20 q20 10 40 0 M18 20 q20 10 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>' + brows_calm +
                 f'<ellipse cx="4" cy="74" rx="{12+6*br:.1f}" ry="{9+9*br:.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif kind == "puff":
        o.append(cover + f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 + f'<path d="M-74 -36 L -18 -10 M74 -36 L 18 -10" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 + f'<circle cx="-62" cy="62" r="30" fill="#a27af0" stroke="{OL}" stroke-width="4"/><circle cx="62" cy="62" r="30" fill="#a27af0" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M-10 74 h20" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face7(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0), cheek=0.0):
    if kind not in ("zen",):
        return n_face5(x, y, r, rot, sx, sy, kind, t, look, cheek)
    f = r / 48 * 1.05
    d = "#2a1a10"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    o.append(f'<path d="M-21 -4 q7 6 14 0 M7 -4 q7 6 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
             '<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.7"/><ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.7"/>'
             f'<path d="M-9 11 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def draw_g7(ctx, g, t):
    o = grumpo(ctx, g["x"], g["y"], GS, "none", g.get("red", 0.0), "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    o += g_face7(g["x"], g["y"], GS, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    return o


def draw_n7(ctx, n, t):
    face = n["face"]
    o = nibbo(ctx, n["x"], n["y"], NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
    if face in ("joy", "nervous", "uhoh", "cool"):
        o += bloop_face_at(n, face)
    else:
        o += n_face7(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], face, t, n["look"], 0.0)
    return o



# =====================================================================================================
#                                  EPISODE 99 — THE LAST SHOPPING CART


# =====================================================================================================
#                                  EPISODE 100 — THE ONLY WAVE OF THE DAY
# =====================================================================================================
DUR = 24.0
SEA = 1300.0                 # calm water surface (world y)
BED = 1660.0                 # sea bed
SH0, SH1 = 2750.0, 3700.0    # sand rises from the bed (SH0) to the dry beach (SH1)
BEACH_Y = SEA - 46.0
GL, NL = 460.0, 290.0        # board lengths
FRONT_W, BACK_W = 0.9, 1.5   # wave profile widths (in units of 260 px)

# key times
T_SEE = 0.5
T_GRAB = 2.9
T_YANK = 3.15
T_NLAND = 3.8
T_TURN = 4.6
T_POP = 5.12
T_HIT = 7.0
T_NSPL = 7.45
NSPL_X = 823.0
NLAND_X = 1150.0
T_TOW = 8.35
T_LOOK = 9.0
T_SLING = 10.55
T_NNOSE = 11.1
T_BUMP1 = 11.5
T_BUMP2 = 12.45
T_PUSH = 13.3
T_UP = 14.65
T_CRASH = 15.35
T_SPIT = 17.15
T_GLAND = 17.37
T_NBEACH = 20.75
T_PLANT = 21.05
T_NUP = 21.25
T_SQUIRT = 21.6
T_LAUGH = 21.95
T_WINK = 23.2


def xc(t):
    if t <= 5.0:
        return -700 + 277 * (t - 1.0)
    return 408 + 190 * (t - 5.0)


AMP = [(0, 300), (1.2, 300), (3.5, 320), (5.0, 420), (13.0, 440), (15.2, 450), (16.2, 215), (18.6, 170), (20.0, 70), (21.0, 0)]


def amp(t):
    return kv(t, AMP)


def prof(dx):
    u = dx / 260.0
    if u < 0:
        return math.exp(-(u / BACK_W) ** 2)
    return math.exp(-(u / FRONT_W) ** 2)


def ripple(x, t):
    k = 1.0 - 0.6 * cl((x - 3100) / 500)
    return k * (5 * math.sin(x / 61 + t * 2.3) + 3 * math.sin(x / 23 - t * 3.1))


def surf(x, t):
    return SEA + ripple(x, t) - amp(t) * prof(x - xc(t))


def sand_y(x):
    if x <= SH0:
        return BED + 16 * math.sin(x / 190) + 8 * math.sin(x / 57)
    if x >= SH1:
        return BEACH_Y
    p = (x - SH0) / (SH1 - SH0)
    e = eio(p)
    return lerp(BED + 16 * math.sin(x / 190) + 8 * math.sin(x / 57), BEACH_Y, e)


def top_y(x, t):
    """highest solid/liquid surface at x (water or dry sand)."""
    return min(surf(x, t), sand_y(x))


def slope_ang(x, t, lim=34.0):
    h = 8.0
    d = (top_y(x + h, t) - top_y(x - h, t)) / (2 * h)
    return max(-lim, min(lim, math.degrees(math.atan(d))))


def board_on(x, t, lift=0.0, lim=34.0):
    return x, top_y(x, t) - 5 - lift, slope_ang(x, t, lim)


def on_board(bx, by, ang, off, R, gap=12):
    a = math.radians(ang)
    px, py = bx + math.cos(a) * off, by + math.sin(a) * off
    return px + math.sin(a) * (R + gap), py - math.cos(a) * (R + gap)


def bpt(b, off, up=0.0):
    a = math.radians(b["ang"])
    return b["x"] + math.cos(a) * off + math.sin(a) * up, b["y"] + math.sin(a) * off - math.cos(a) * up


def paddle_hands(cx, cy, r, dirn, t, w=11.0, ph=0.0, rad=38):
    o = []
    for k in range(2):
        a = t * w + ph + k * math.pi
        hx = cx + dirn * (r * 0.78 + rad * math.cos(a)) + (k - 0.5) * 18
        hy = cy + r * 0.62 + rad * 0.8 * math.sin(a)
        o.append((hx, hy))
    return o


def B(x, y, ang, dirn, L, col, stripe, flip=1.0):
    return {"x": x, "y": y, "ang": ang, "dirn": dirn, "L": L, "col": col, "stripe": stripe, "flip": flip, "vis": True}


def GBd(x, y, ang, dirn=1, flip=1.0):
    return B(x, y, ang, dirn, GL, "#ff5a4e", "#ffffff", flip)


def NBd(x, y, ang, dirn=-1, flip=1.0):
    return B(x, y, ang, dirn, NL, "#35c6c0", "#ffd23c", flip)


def surfboard(b):
    if not b.get("vis", True):
        return ""
    if b.get("face", 0) > 0:
        f = b["face"]
        w = 16 + 44 * f
        h = b["L"] / 2
        return (f'<g transform="translate({b["x"]:.1f} {b["y"]:.1f})">'
                f'<path d="M0 {-h:.0f} Q {w:.0f} {-h*0.7:.0f} {w:.0f} 0 Q {w:.0f} {h*0.8:.0f} 0 {h:.0f} Q {-w:.0f} {h*0.8:.0f} {-w:.0f} 0 Q {-w:.0f} {-h*0.7:.0f} 0 {-h:.0f}Z" '
                f'fill="{b["col"]}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                f'<path d="M0 {-h+26:.0f} L0 {h-26:.0f}" stroke="{b["stripe"]}" stroke-width="{6+8*f:.1f}" stroke-linecap="round"/>'
                f'<path d="M{-w*0.55:.0f} {-h*0.45:.0f} Q {-w*0.7:.0f} 0 {-w*0.5:.0f} {h*0.4:.0f}" fill="none" stroke="#fff" stroke-opacity="0.5" stroke-width="6" stroke-linecap="round"/>'
                f'<path d="M{w*0.6:.0f} {-h*0.5:.0f} Q {w*0.8:.0f} 0 {w*0.6:.0f} {h*0.5:.0f}" fill="none" stroke="#000" stroke-opacity="0.15" stroke-width="10" stroke-linecap="round"/>'
                '</g>')
    L = b["L"]
    h = L / 2
    d = b["dirn"] * b["flip"]
    # nose at +h (local), tail at -h
    path = (f'M{-h:.0f} -4 Q {-h:.0f} -15 {-h+24:.0f} -15 L {h*0.35:.0f} -15 Q {h*0.85:.0f} -14 {h:.0f} 2 '
            f'Q {h*0.8:.0f} 14 {h*0.35:.0f} 14 L {-h+24:.0f} 14 Q {-h:.0f} 14 {-h:.0f} -4Z')
    fin = f'M{-h+30:.0f} 12 q8 30 30 34 q-4 -20 6 -34z'
    return (f'<g transform="translate({b["x"]:.1f} {b["y"]:.1f}) rotate({b["ang"]:.1f}) scale({d:.3f} 1)">'
            f'<path d="{fin}" fill="#2b3a55" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="{path}" fill="{b["col"]}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{-h+20:.0f} 7 L {h*0.5:.0f} 7 Q {h*0.8:.0f} 6 {h*0.93:.0f} 0" fill="none" stroke="#000" stroke-opacity="0.18" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M{-h+40:.0f} -3 L {h*0.7:.0f} -3" stroke="{b["stripe"]}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M{-h+30:.0f} -10 L {h*0.2:.0f} -10" stroke="#fff" stroke-opacity="0.55" stroke-width="4" stroke-linecap="round"/>'
            '</g>')


def tail_pt(b):
    return bpt(b, -b["dirn"] * b["flip"] * (b["L"] / 2 - 10), 2)


def leash(p0, p1, sag=40, tight=False):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + (0 if tight else sag)
    return (f'<path d="M{p0[0]:.1f} {p0[1]:.1f} Q {mx:.1f} {my:.1f} {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M{p0[0]:.1f} {p0[1]:.1f} Q {mx:.1f} {my:.1f} {p1[0]:.1f} {p1[1]:.1f}" fill="none" stroke="#3b4a6b" stroke-width="4.5" stroke-linecap="round"/>')


def G(x, y, face="glare", look=(1, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None)):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands), "vis": True, "uw": 0.0}


def N(x, y, face="happy", look=(0, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None)):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands), "vis": True, "uw": 0.0, "wig": 0.0}


def render_g(ctx, g, t):
    X, Y = g["x"], g["y"]
    hs = [h for h in g["hands"] if h is not None]
    body = arms_only(X, Y, GR * min(g["sx"], g["sy"]), hs, "#7a4ccc", 13, 14)
    body += grumpo(ctx, X, Y, GS, "none", 0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    body += g_face7(X, Y, GS, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    return body, hands_only(hs, GFILL, 16)


def render_n(ctx, n, t):
    X, Y = n["x"], n["y"]
    hs = [h for h in n["hands"] if h is not None]
    body = arms_only(X, Y, NR * min(n["sx"], n["sy"]), hs, "#f0a21c", 10, 14)
    body += nibbo(ctx, X, Y, NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
    face = n["face"]
    if face in ("joy", "nervous", "uhoh", "cool"):
        body += (f'<g transform="translate({X:.1f} {Y:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">'
                 + bloop_face(face, NR / 48 * 1.05) + '</g>')
    else:
        body += n_face7(X, Y, NR, n["rot"], n["sx"], n["sy"], face, t, n["look"], 0.0)
    if n.get("wig", 0) > 0:
        body += seaweed_wig(X, Y, n["rot"], n["wig"], t)
    return body, hands_only(hs, NB, 13)


def seaweed_wig(x, y, rot, p, t):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})" opacity="{p:.2f}">']
    strands = [(-84, -52, -112, 40), (-64, -76, -86, 64), (62, -78, 92, 60), (84, -54, 110, 34), (-20, -98, -34, -30)]
    for k, (x0, y0, x1, y1) in enumerate(strands):
        sw = 6 * math.sin(t * 3 + k)
        o.append(f'<path d="M{x0} {y0} Q {(x0+x1)/2+sw:.1f} {(y0+y1)/2:.1f} {x1} {y1}" fill="none" stroke="{OL}" stroke-width="19" stroke-linecap="round"/>'
                 f'<path d="M{x0} {y0} Q {(x0+x1)/2+sw:.1f} {(y0+y1)/2:.1f} {x1} {y1}" fill="none" stroke="#3f9a4a" stroke-width="11" stroke-linecap="round"/>')
    o.append(f'<path d="M-96 -44 Q -92 -122 0 -124 Q 92 -122 96 -44 Q 70 -74 40 -66 Q 10 -88 -20 -70 Q -60 -84 -96 -44Z" fill="#4fb35a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M-56 -100 Q 0 -120 50 -102" fill="none" stroke="#8fe08a" stroke-width="6" stroke-linecap="round"/>')
    # tiny starfish
    pts = []
    for k in range(10):
        a = math.radians(k * 36 - 90)
        rr = 22 if k % 2 == 0 else 9
        pts.append(f"{58 + rr*math.cos(a):.1f},{-96 + rr*math.sin(a):.1f}")
    o.append(f'<polygon points="{" ".join(pts)}" fill="#ff8a5a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             '<circle cx="58" cy="-96" r="3" fill="#fff3c8"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- Grumpo
def g_ride_x(t, d=150.0):
    return xc(t) + d


def g_state(t):
    """returns (grumpo dict, grumpo board dict, leash end point or None, extra)"""
    ex = {}
    if t < T_TURN:
        # sitting on board, facing left
        if t < 1.3:
            bx = 860
        elif t < T_GRAB:
            bx = lerp(860, 760, eio(seg(t, 1.3, T_GRAB)))
        elif t < 3.9:
            bx = 760 + 18 * eout(seg(t, T_YANK, T_YANK + 0.3)) - 18 * seg(t, T_YANK + 0.3, 3.9)
        else:
            bx = lerp(760, 560, eio(seg(t, 3.9, T_TURN)))
        x, y, a = board_on(bx, t, 0, 12)
        b = GBd(x, y, a, -1)
        cx, cy = on_board(x, y, a, 0, GR)
        g = G(cx, cy, "glare", (-1, 0), a)
        if t < T_SEE:
            g["face"], g["look"] = "glare", (-1, 0.1)
        elif t < 0.9:
            g["face"], g["look"] = "yelp", (-1, -0.3)
            s1, s2 = squash(t, T_SEE, 0.25, 0.18)
            g["sx"], g["sy"] = s1, s2
        elif t < 1.3:
            g["face"], g["look"] = "glare", (-1, 0)
        elif t < T_GRAB:
            g["face"], g["look"] = "push", (-1, 0)
            g["hands"] = paddle_hands(cx, cy, GR, -1, t, 9.0, 0, 46)
            g["rot"] = a + 4 * math.sin(t * 9.0)
        elif t < T_YANK + 0.35:
            g["face"], g["look"] = "smug", (-1, 0)
            # left hand holds Nibbo's leash end
            hx = lerp(cx - 120, cx - 150, eout(seg(t, T_GRAB - 0.15, T_GRAB)))
            hx += 70 * eout(seg(t, T_YANK, T_YANK + 0.12))
            hy = lerp(cy + 80, SEA - 8, eout(seg(t, T_GRAB - 0.15, T_GRAB)))
            hy -= 40 * eout(seg(t, T_YANK, T_YANK + 0.12))
            g["hands"] = [(hx, hy), None]
            ex["ghold"] = (hx, hy)
            if t >= T_YANK:
                g["face"] = "taunt"
                g["rot"] = a + 8 * eout(seg(t, T_YANK, T_YANK + 0.15))
        elif t < 3.9:
            g["face"], g["look"] = "taunt", (1, -0.4)
            g["rot"] = a + 8 - 8 * seg(t, T_YANK + 0.35, 3.9) + 3 * math.sin(t * 20)
        else:
            g["face"], g["look"] = "push", (-1, 0)
            g["hands"] = paddle_hands(cx, cy, GR, -1, t, 9.5, 0, 46)
        tp = tail_pt(b)
        lend = (tp[0] + 110, SEA + 30)
        return g, b, lend, ex
    if t < T_POP:
        # spin board to face right, paddle, wave lifts him
        bx = 560 if t < 5.0 else g_ride_x(t)
        x, y, a = board_on(bx, t, 0, 30)
        p = eio(seg(t, T_TURN, T_TURN + 0.28))
        fl = math.cos(math.pi * p)  # 1 -> -1  (dirn -1 * fl)
        b = GBd(x, y, a, 1, -fl if abs(fl) > 0.08 else (-0.08 if fl > 0 else 0.08))
        cx, cy = on_board(x, y, a, 0, GR)
        g = G(cx, cy, "smug", (1, 0), a)
        if t < T_TURN + 0.28:
            g["look"] = (lerp(-1, 1, p), 0)
        else:
            g["face"] = "push"
            g["hands"] = paddle_hands(cx, cy, GR, 1, t, 10.0, 0, 44)
        tp = tail_pt(b)
        return g, b, (tp[0] - 120, tp[1] + 90), ex
    if t < T_NNOSE:
        # riding the face, standing
        d = 150.0
        env = math.sin(math.pi * seg(t, T_LOOK + 0.35, 10.35))
        d += 38 * math.sin((t - T_LOOK - 0.35) * 7.5) * env
        x, y, a = board_on(g_ride_x(t, d), t, 0, 30)
        a += 9 * math.sin((t - T_LOOK - 0.35) * 7.5 + 0.8) * env
        hopy = hop(t, T_POP, T_POP + 0.32, 70)
        b = GBd(x, y, a, 1)
        cx, cy = on_board(x, y, a, -10, GR)
        cy -= hopy
        s1, s2 = squash(t, T_POP + 0.32, 0.25, 0.2)
        g = G(cx, cy, "smug", (1, 0.2), a * 0.6, s1, s2)
        arm_w = math.sin(t * 5.0) * 14
        g["hands"] = [(cx - 150, cy - 20 + arm_w), (cx + 150, cy - 20 - arm_w)]
        if t < T_POP + 0.4:
            g["face"] = "yelp" if t < T_POP + 0.3 else "smug"
        elif t < T_HIT - 0.25:
            g["face"], g["look"] = "bliss", (1, 0)
        elif t < T_HIT + 0.1:
            g["face"], g["look"] = "taunt", (1, -0.2)
        elif t < 7.9:
            g["face"], g["look"] = "laugh", (0, 0)
        elif t < T_LOOK:
            g["face"], g["look"] = "bliss", (1, 0)
        elif t < T_LOOK + 0.35:
            g["face"], g["look"] = "yelp", (-1, -0.2)
            s1, s2 = squash(t, T_LOOK, 0.25, 0.15)
            g["sx"], g["sy"] = s1, s2
        elif t < T_SLING:
            g["face"], g["look"] = "glare", (-1, 0)
            g["rot"] = a * 0.6 - 10 * math.sin((t - T_LOOK) * 7.5)
        else:
            g["face"], g["look"] = "scared", (0.4, -1)
            s1, s2 = squash(t, T_NNOSE - 0.05, 0.3, 0.25)
            g["sx"], g["sy"] = s1, s2
        if t >= T_NNOSE - 0.05:
            b["ang"] += 10
        tp = tail_pt(b)
        ex["tail"] = tp
        return g, b, None, ex
    if t < T_CRASH:
        # one board, two riders
        bx = g_ride_x(t, lerp(150, 250, eio(seg(t, T_NNOSE, T_NNOSE + 0.8))))
        x, y, a = board_on(bx, t, 0, 28)
        # board see-saw
        a += 12 * math.exp(-(t - T_NNOSE) * 5) * math.cos((t - T_NNOSE) * 18)
        a += 6 * math.exp(-max(0, t - T_BUMP1 - 0.2) * 4) * math.sin(max(0, t - T_BUMP1 - 0.2) * 16) * (t > T_BUMP1 + 0.2)
        if T_BUMP2 + 0.1 <= t < 13.25:
            a -= 13 * math.sin(math.pi * seg(t, T_BUMP2 + 0.1, 13.25))
        if T_PUSH <= t < T_UP:
            a += 3 * math.sin(t * 24)
        b = GBd(x, y, a, 1)
        off = lerp(-10, -135, eout(seg(t, T_NNOSE, T_NNOSE + 0.25)))
        off = lerp(off, -72, eout(seg(t, T_BUMP1, T_BUMP1 + 0.18)))
        off = lerp(off, -205, eout(seg(t, T_BUMP2, T_BUMP2 + 0.2)))
        off = lerp(off, -118, eio(seg(t, 13.1, T_PUSH + 0.15)))
        cx, cy = on_board(x, y, a, off, GR)
        g = G(cx, cy, "glare", (1, 0), a * 0.7)
        g["hands"] = [(cx - 150, cy - 10), (cx + 140, cy - 30)]
        if t < T_BUMP1:
            g["face"], g["look"] = "glare", (1, 0)
        elif t < T_BUMP1 + 0.5:
            g["face"] = "taunt"
            s1, s2 = squash(t, T_BUMP1, 0.22, -0.18)
            g["sx"], g["sy"] = s1, s2
            g["hands"] = [(cx - 140, cy - 40), None]
        elif t < T_BUMP2:
            g["face"], g["look"] = "laugh", (1, 0)
        elif t < 13.2:
            g["face"], g["look"] = "scared", (1, -0.2)
            w = math.sin((t - T_BUMP2) * 22)
            g["rot"] = a * 0.7 - 16 * w * (1 - seg(t, T_BUMP2, 13.2))
            g["hands"] = [(cx - 120 + 40 * math.sin(t * 24), cy - 110 + 30 * math.cos(t * 24)),
                          (cx + 120 - 40 * math.sin(t * 24 + 1), cy - 110 + 30 * math.cos(t * 24 + 1))]
        elif t < T_UP:
            g["face"], g["look"] = "squish", (1, 0)
            jig = 5 * math.sin(t * 40)
            g["x"] += jig
            g["sx"], g["sy"] = 0.95, 1.04
            g["hands"] = [(cx - 140, cy + 10), (cx + 118, cy - 40 + 6 * math.sin(t * 30))]
        else:
            g["face"], g["look"] = "yelp", (0.3, -1)
            g["hands"] = [(cx - 150, cy - 60), (cx + 60, cy - 160)]
        tp = tail_pt(b)
        ex["tail"] = tp
        ex["off"] = off
        return g, b, (tp[0] - 150, tp[1] + 110), ex
    if t < T_GLAND:
        # tumbling in the whitewater, then spit out onto his board
        fc = foam_center(t)
        ph = 7.0 * (t - T_CRASH)
        gx, gy = fc[0] + 200 * math.cos(ph), fc[1] + 125 * math.sin(ph)
        kb = eout(seg(t, T_CRASH, T_CRASH + 0.3))
        if kb < 1:
            g0 = g_state(T_CRASH - 1e-3)[0]
            gx, gy = lerp(g0["x"], gx, kb), lerp(g0["y"], gy, kb)
        g = G(gx, gy, "dizzy", (0, 0), 760 * (t - T_CRASH))
        g["hands"] = [(gx - 140 * math.cos(ph), gy - 140 * math.sin(ph)), (gx + 140 * math.cos(ph + 0.6), gy + 140 * math.sin(ph + 0.6))]
        # board flies up and comes back down on the whitewater front
        p = seg(t, T_CRASH, T_GLAND)
        bx0, by0 = g_ride_x(T_CRASH, 250), surf(g_ride_x(T_CRASH, 250), T_CRASH) - 5
        bx1, by1, a1 = board_on(g_ride_x(T_GLAND, 420), T_GLAND, 0, 20)
        bx, by = arc_pt((bx0, by0), (bx1, by1), p, 520)
        b = GBd(bx, by, lerp(0, 720, eio(p)) + a1 * p, 1)
        if t >= T_SPIT:
            q = seg(t, T_SPIT, T_GLAND)
            ox, oy = on_board(bx1, by1, a1, -10, GR)
            sx0, sy0 = fc[0] + 200 * math.cos(7.0 * (T_SPIT - T_CRASH)), fc[1] + 125 * math.sin(7.0 * (T_SPIT - T_CRASH))
            gx, gy = arc_pt((sx0, sy0), (ox, oy), 1 - (1 - q) ** 2, 160)
            g = G(gx, gy, "yelp", (1, 0), lerp(760 * (T_SPIT - T_CRASH) % 360, 360, eout(q)))
            g["hands"] = [(gx - 150, gy - 60), (gx + 150, gy - 60)]
        tp = tail_pt(b)
        return g, b, (tp[0] - 120, tp[1] + 60), ex
    if t < 20.5:
        # ride the whitewater to the beach, slide up the sand
        if t < 20.0:
            bx = g_ride_x(t, lerp(420, 300, eio(seg(t, T_GLAND, 19.0))))
        else:
            x20 = g_ride_x(20.0, 300)
            bx = x20 + (3720 - x20) * eout(seg(t, 20.0, 20.5))
        x, y, a = board_on(bx, t, 0, 20)
        b = GBd(x, y, a, 1)
        cx, cy = on_board(x, y, a, -10, GR)
        s1, s2 = squash(t, T_GLAND, 0.3, 0.25)
        g = G(cx, cy, "bliss", (1, 0), a * 0.6, s1, s2)
        g["hands"] = [(cx - 130, cy - 150 + 10 * math.sin(t * 6)), (cx + 130, cy - 150 - 10 * math.sin(t * 6))]
        if t < T_GLAND + 0.35:
            g["face"] = "yelp"
        elif t > 19.9:
            g["face"] = "smug"
        tp = tail_pt(b)
        return g, b, (tp[0] - 110, tp[1] + 20), ex
    # on the beach: hop off, plant the board, lean on it
    gx_land = 3850.0
    if t < 20.82:
        p = seg(t, 20.5, 20.82)
        x0, y0 = on_board(3720, sand_y(3720) - 5, 0, -10, GR)
        gx, gy = arc_pt((x0, y0), (gx_land, BEACH_Y - GR), p, 90)
        g = G(gx, gy, "smug", (1, -0.2), 0)
        g["hands"] = [(gx - 140, gy - 90), (gx + 140, gy - 90)]
        b = GBd(3720, sand_y(3720) - 5, 0, 1)
        return g, b, None, ex
    gy = BEACH_Y - GR
    s1, s2 = squash(t, 20.82, 0.25, 0.2)
    g = G(gx_land, gy, "smug", (-1, 0), 0, s1, s2)
    # board: lifted and planted upright at x=3640
    p = eio(seg(t, 20.82, T_PLANT))
    bx = lerp(3720, 3690, p)
    by = lerp(sand_y(3720) - 5, BEACH_Y - GL / 2 + 40, p)
    b = GBd(bx, by, lerp(0, -90, p), 1)
    b["face"] = eio(seg(t, T_PLANT - 0.12, T_PLANT + 0.05))
    top = bpt(b, GL / 2 - 20)
    if t < T_PLANT + 0.1:
        grip = bpt(b, 40, -20)
        g["hands"] = [(lerp(gx_land - 150, grip[0], p), lerp(gy - 40, grip[1], p)), (gx_land + 120, gy - 20)]
        g["face"] = "push"
    else:
        lean = eio(seg(t, T_PLANT + 0.1, T_PLANT + 0.4))
        g["rot"] = -9 * lean
        g["x"] -= 12 * lean
        g["hands"] = [(bx + 22, gy - 36), (gx_land + 95, gy + 70)]
        g["face"] = "smug"
        if T_LAUGH <= t < T_WINK:
            g["face"], g["look"] = "laugh", (0, 0)
            g["y"] += -6 * abs(math.sin((t - T_LAUGH) * 14))
            g["rot"] = -9 + 4 * math.sin((t - T_LAUGH) * 14)
        elif t >= T_WINK:
            g["face"], g["look"] = "oneeye", (-1, 0)
            g["hands"][1] = (gx_land + 150, gy - 70)   # 'hang loose' hand up
    return g, b, None, ex


# ---------------------------------------------------------------- Nibbo
def n_state(t):
    ex = {}
    if t < T_YANK:
        if t < 1.3:
            bx = 560
        else:
            bx = lerp(560, 300, eio(seg(t, 1.3, T_GRAB + 0.1)))
        x, y, a = board_on(bx, t, 0, 12)
        b = NBd(x, y, a, -1)
        cx, cy = on_board(x, y, a, 0, NR)
        n = N(cx, cy, "sly", (1, 0), a)
        if t < T_SEE + 0.05:
            n["face"], n["look"] = "sly", (1, 0)
        elif t < 0.95:
            n["face"], n["look"] = "wow", (-1, -0.3)
            s1, s2 = squash(t, T_SEE + 0.05, 0.25, 0.2)
            n["sx"], n["sy"] = s1, s2
        elif t < 1.3:
            n["face"], n["look"] = "angry", (-1, 0)
        else:
            n["face"], n["look"] = "angry", (-1, 0)
            n["hands"] = paddle_hands(cx, cy, NR, -1, t, 19.0, 1.0, 30)
            n["rot"] = a + 3 * math.sin(t * 19)
            if t >= T_GRAB + 0.05:
                n["face"] = "gape"
        tp = tail_pt(b)
        ex["leash"] = (tp, (tp[0] + 130, SEA - 6))
        return n, b, ex
    if t < T_NLAND:
        # yanked: flies back over Grumpo with her board
        p = seg(t, T_YANK, T_NLAND)
        x0, y0 = on_board(300, surf(300, T_YANK) - 5, 0, 0, NR)
        x1, y1 = on_board(NLAND_X, surf(NLAND_X, T_NLAND) - 5, 0, 0, NR)
        cx, cy = arc_pt((x0, y0), (x1, y1), eio(p) * 0.15 + p * 0.85, 380)
        n = N(cx, cy, "gape", (1, 0), -400 * eio(p))
        n["hands"] = [(cx - 120, cy - 60), (cx + 120, cy - 60)]
        bx, by = arc_pt((300, surf(300, T_YANK) - 5), (NLAND_X, surf(NLAND_X, T_NLAND) - 5), eio(p) * 0.15 + p * 0.85, 350)
        b = NBd(bx, by, -400 * eio(p), -1)
        tp = tail_pt(b)
        ex["leash"] = (tp, (tp[0] + 80 * math.cos(p * 9), tp[1] + 60 + 40 * math.sin(p * 9)))
        return n, b, ex
    if t < T_HIT:
        x, y, a = board_on(NLAND_X, t, 0, 30)
        b = NBd(x, y, a, -1)
        cx, cy = on_board(x, y, a, 0, NR)
        s1, s2 = squash(t, T_NLAND, 0.3, 0.3)
        n = N(cx, cy, "dizzy", (0, 0), a, s1, s2)
        if t >= 4.5 and t < 5.9:
            n["face"], n["look"] = "angry", (-1, 0)
        elif t >= 5.9:
            n["face"], n["look"] = "uhoh", (-1, -0.2)
            n["hands"] = paddle_hands(cx, cy, NR, 1, t, 24.0, 0.3, 30)
            n["rot"] = a + 5 * math.sin(t * 24)
        tp = tail_pt(b)
        ex["leash"] = (tp, (tp[0] + 90, tp[1] + 40))
        return n, b, ex
    if t < T_NSPL:
        # knocked up into the air, Grumpo passes underneath, she drops into the back of the wave
        p = seg(t, T_HIT, T_NSPL)
        x0, y0 = on_board(NLAND_X, surf(NLAND_X, T_HIT) - 5, slope_ang(NLAND_X, T_HIT, 30), 0, NR)
        x1, y1 = NSPL_X, surf(NSPL_X, T_NSPL) + 10
        cx, cy = arc_pt((x0, y0), (x1, y1), p, 330)
        n = N(cx, cy, "gape", (0, -1), 300 * p)
        n["hands"] = [(cx - 120, cy - 80), (cx + 120, cy - 80)]
        # her board spins away backwards
        bx, by = arc_pt((NLAND_X, surf(NLAND_X, T_HIT)), (560, SEA + 10), seg(t, T_HIT, 8.0), 420)
        b = NBd(bx, by, -700 * p, -1)
        ex["leash"] = None
        return n, b, ex
    # board left floating behind
    def lost_board(tt):
        if tt < 8.0:
            p = seg(tt, T_HIT, 8.0)
            bx, by = arc_pt((NLAND_X, surf(NLAND_X, T_HIT)), (560, SEA + 10), p, 420)
            return NBd(bx, by, -700 * p, -1)
        x, y, a = board_on(560 + 20 * (tt - 8.0), tt, 0, 20)
        return NBd(x, y, a, -1)
    if t < T_TOW:
        b = lost_board(t)
        p = seg(t, T_NSPL, T_TOW)
        cx = NSPL_X + 20 * math.sin(p * 5)
        cy = lerp(surf(NSPL_X, T_NSPL) + 10, SEA + 170, eout(seg(t, T_NSPL, 7.9)))
        n = N(cx, cy, "spinny", (0, 0), 300 + 620 * (t - T_NSPL) * (1 - 0.7 * seg(t, 7.9, 8.2)))
        n["uw"] = 1.0
        if t > 8.05:
            n["face"], n["look"] = "wow", (1, -0.4)
            n["rot"] = n["rot"] * (1 - seg(t, 8.05, 8.25)) + 0
            n["rot"] = (n["rot"] % 360) * (1 - seg(t, 8.05, 8.3))
            n["hands"] = [(cx + 80, cy - 110 + 20 * seg(t, 8.2, T_TOW)), None]
        return n, b, ex
    b = lost_board(t)
    g, gb, _, gex = g_state(t)
    if t < T_SLING:
        tp = gex.get("tail", tail_pt(gb))
        gx = g["x"]
        base = (tp[0] - 190, top_y(tp[0] - 190, t) + 16)
        if t < 8.95:
            p = eio(seg(t, T_TOW, 8.95))
            e0 = (tp[0] - 150, SEA + 110)
            E = (lerp(e0[0], base[0], p), lerp(e0[1], base[1], p))
        else:
            E = base
        sw = 60 * math.sin((t - T_LOOK - 0.35) * 7.5 - 1.2) * math.sin(math.pi * seg(t, T_LOOK + 0.35, 10.35))
        if t >= 10.2:
            pull = eio(seg(t, 10.2, T_SLING))
            E = (lerp(E[0], tp[0] - 120, pull), lerp(E[1], tp[1] + 20, pull))
        nx = E[0] - 80 + sw
        ny = min(top_y(nx, t) - NR * 0.72, E[1] + 30)
        if t < 8.95:
            ny = lerp(E[1] + 40, ny, eio(seg(t, T_TOW, 8.95)))
        n = N(nx, ny, "joy", (1, 0), -14 + sw * 0.25)
        n["hands"] = [(E[0] - 6, E[1] - 4), (E[0] + 8, E[1] + 6)]
        if t < 8.9:
            n["face"] = "wow"
            n["uw"] = 1 - seg(t, 8.6, 8.9)
        elif T_LOOK + 0.35 <= t < 10.2:
            n["face"] = "laugh"
        elif t >= 10.2:
            n["face"] = "sly"
        ex["gleash"] = (tp, E)
        ex["spray"] = (nx - 60, top_y(nx - 60, t))
        return n, b, ex
    if t < T_NNOSE:
        p = seg(t, T_SLING, T_NNOSE)
        tp = gex.get("tail", tail_pt(gb))
        s0x = tp[0] - 120 - 80
        s0y = top_y(s0x, T_SLING) - NR * 0.72
        nose = on_board(gb["x"], gb["y"], gb["ang"], 130, NR)
        cx, cy = arc_pt((s0x, s0y), nose, eio(p), 260)
        n = N(cx, cy, "joy", (1, 0), -360 * eio(p))
        n["hands"] = [(cx - 120, cy - 70), (cx + 120, cy - 70)]
        ex["gleash"] = (tp, (lerp(tp[0] - 120, tp[0] - 60, p), lerp(tp[1] + 20, tp[1] + 80, p)))
        return n, b, ex
    if t < T_CRASH:
        off = 130
        off = lerp(off, 212, eout(seg(t, T_BUMP1 + 0.05, T_BUMP1 + 0.3)))
        off = lerp(off, 122, eout(seg(t, T_BUMP2 - 0.12, T_BUMP2 + 0.05)))
        off = lerp(off, 118, eio(seg(t, 13.1, T_PUSH + 0.15)))
        hopy = hop(t, T_BUMP2 - 0.25, T_BUMP2 + 0.02, 60)
        cx, cy = on_board(gb["x"], gb["y"], gb["ang"], off, NR)
        cy -= hopy
        s1, s2 = squash(t, T_NNOSE, 0.3, 0.3)
        n = N(cx, cy, "sly", (-1, 0), gb["ang"] * 0.7, s1, s2)
        n["hands"] = [(cx - 120, cy - 20), (cx + 120, cy - 30)]
        if t < T_BUMP1:
            n["face"], n["look"] = ("happy" if t < T_NNOSE + 0.2 else "sly"), (-1, 0)
        elif t < T_BUMP2 - 0.25:
            n["face"] = "nervous"
            a1 = t * 20
            n["hands"] = [(cx - 100 + 30 * math.cos(a1), cy - 100 + 40 * math.sin(a1)), (cx + 100 + 30 * math.cos(a1 + 2), cy - 100 + 40 * math.sin(a1 + 2))]
            n["rot"] = gb["ang"] * 0.7 + 14 * math.sin(t * 17)
        elif t < 13.2:
            n["face"], n["look"] = "angry", (-1, 0)
            n["hands"] = [(cx - 110, cy - 40), (cx + 110, cy - 40)]
        elif t < T_UP:
            n["face"], n["look"] = "squeezed", (-1, 0)
            n["x"] -= 5 * math.sin(t * 40)
            n["sx"], n["sy"] = 0.92, 1.06
            n["hands"] = [(cx - 100, cy - 30 - 6 * math.sin(t * 30)), (cx + 120, cy + 10)]
        else:
            n["face"], n["look"] = "gape", (0, -1)
            n["hands"] = [(cx - 60, cy - 150), (cx + 120, cy - 60)]
        return n, b, ex
    if t < 18.6:
        fc = foam_center(t)
        ph = 7.0 * (t - T_CRASH) + math.pi
        nx, ny = fc[0] + 200 * math.cos(ph), fc[1] + 125 * math.sin(ph)
        if t > T_SPIT:
            q = eio(seg(t, T_SPIT, T_SPIT + 0.6))
            bx_ = xc(t) - 70 + 30 * math.sin(t * 5)
            by_ = surf(bx_, t) - NR * 0.35 + 25 * math.cos(t * 6)
            nx, ny = lerp(nx, bx_, q), lerp(ny, by_, q)
        kb = eout(seg(t, T_CRASH, T_CRASH + 0.3))
        if kb < 1:
            n0 = n_state(T_CRASH - 1e-3)[0]
            nx, ny = lerp(n0["x"], nx, kb), lerp(n0["y"], ny, kb)
        n = N(nx, ny, "spinny", (0, 0), -780 * (t - T_CRASH))
        n["hands"] = [(nx - 120 * math.cos(ph), ny - 120 * math.sin(ph)), (nx + 120 * math.cos(ph + 0.7), ny + 120 * math.sin(ph + 0.7))]
        # her lost board (second one) flies off the back of the wave
        return n, nboard2(t), ex
    if t < T_NBEACH:
        fc = foam_center(18.6)
        ph = 7.0 * (18.6 - T_CRASH) + math.pi
        sx0 = xc(18.6) - 70 + 30 * math.sin(18.6 * 5)
        p = seg(t, 18.6, T_NBEACH)
        nx = lerp(sx0, 3470, eio(p) * 0.5 + p ** 1.6 * 0.5)
        ny = min(surf(nx, t) - NR * 0.55, sand_y(nx) - NR)
        rot = -780 * (18.6 - T_CRASH) - 520 * (t - 18.6)
        n = N(nx, ny, "dizzy", (0, 0), rot)
        return n, nboard2(t), ex
    # beached
    s1, s2 = 1.0, 1.0
    ny = sand_y(3470) - NR
    if t < T_NUP:
        s1, s2 = 1.25, 0.7
        ny += NR * 0.3
        n = N(3470, ny, "dizzy", (0, 0), 0, s1, s2)
    else:
        s1, s2 = squash(t, T_NUP, 0.3, -0.2)
        n = N(3470, ny, "wet", (1, 0), 0, s1, s2)
        n["wig"] = 1.0
        if t >= T_SQUIRT + 0.35:
            n["face"], n["look"] = "angry", (1, 0)
        if t >= T_WINK + 0.15:
            n["face"], n["look"] = "sulk", (1, 0.3)
    if t < T_NUP:
        n["wig"] = 1.0
    return n, nboard2(t), ex


def nboard2(t):
    """Nibbo's board after the crash: it was left behind on the calm water — stays invisible (off to the left)."""
    b = NBd(0, 0, 0, -1)
    b["vis"] = False
    return b


def foam_center(t):
    a = amp(t)
    return xc(t) + 190, SEA - a * 0.55


# ---------------------------------------------------------------- environment
WDEFS = (f'<linearGradient id="sea" gradientUnits="userSpaceOnUse" x1="0" y1="{SEA-460}" x2="0" y2="{BED+80}">'
         '<stop offset="0" stop-color="#7fe0f7"/><stop offset="0.35" stop-color="#3fb4e8"/><stop offset="0.7" stop-color="#2280c8"/><stop offset="1" stop-color="#1a5aa0"/></linearGradient>'
         '<linearGradient id="ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.22"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'
         '<linearGradient id="sandg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4d99a"/><stop offset="1" stop-color="#d8b06a"/></linearGradient>'
         '<radialGradient id="barrel" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#0b3c78" stop-opacity="0.55"/><stop offset="1" stop-color="#0b3c78" stop-opacity="0"/></radialGradient>'
         '<linearGradient id="horiz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cdeeff" stop-opacity="0"/><stop offset="1" stop-color="#e8f8ff" stop-opacity="0.8"/></linearGradient>')

XMIN, XMAX = -1700.0, 4700.0


def far_layer(t, cx):
    """sky, sun, clouds, distant islands (parallax)."""
    o = [f'<rect x="{XMIN-800}" y="-600" width="{XMAX-XMIN+1600}" height="{SEA+700}" fill="url(#sky2)"/>']
    k = 0.82
    o.append(f'<g transform="translate({cx*k:.1f} 0)">')
    o.append(sun(380, 620))
    for (x, y, s) in [(-180, 760, 0.9), (700, 560, 1.1), (1050, 860, 0.7)]:
        dx = (t * 12) % 2400
        o.append(cloud(x + dx - 1200 * (x + dx > 1400), y, s))
    # distant islands on the horizon
    for (x, w, h) in [(-420, 360, 80), (820, 520, 120)]:
        o.append(f'<path d="M{x-w/2} {SEA+2} Q {x-w*0.2} {SEA-h} {x} {SEA-h*0.9} Q {x+w*0.25} {SEA-h*1.05} {x+w/2} {SEA+2}Z" fill="#8fc7b0"/>'
                 f'<path d="M{x+20} {SEA-h*0.95} q-6 -60 10 -110" fill="none" stroke="#7aae98" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M{x+30} {SEA-h*0.95-110} q-40 -6 -64 20 M{x+30} {SEA-h*0.95-110} q40 -10 60 14 M{x+30} {SEA-h*0.95-110} q-10 -34 -40 -40 M{x+30} {SEA-h*0.95-110} q20 -34 50 -30" fill="none" stroke="#7aae98" stroke-width="11" stroke-linecap="round"/>')
    o.append(f'<path d="M1500 {SEA-30} l60 0 l-30 -60z" fill="#ffffff" opacity="0.8"/><path d="M1530 {SEA-92} v64" stroke="#9fb5c8" stroke-width="4"/>')
    o.append('</g>')
    o.append(f'<rect x="{XMIN-800}" y="{SEA-160}" width="{XMAX-XMIN+1600}" height="160" fill="url(#horiz)"/>')
    return "".join(o)


def water_path(t, x0, x1, step=12):
    pts = []
    x = x0
    while x <= x1:
        pts.append((x, surf(x, t)))
        x += step
    return pts


def sea_layer(t, x0, x1):
    pts = water_path(t, x0, x1)
    d = "M" + " L".join(f"{x:.0f} {y:.1f}" for x, y in pts)
    o = [f'<path d="{d} L{x1:.0f} 2700 L{x0:.0f} 2700Z" fill="url(#sea)"/>']
    # light rays
    for k in range(7):
        rx = -1400 + k * 800 + 60 * math.sin(t * 0.6 + k)
        o.append(f'<path d="M{rx:.0f} {SEA} l120 0 l180 600 l-200 0z" fill="url(#ray)"/>')
    return "".join(o), pts


def seabed(t):
    o = []
    xs = list(range(int(XMIN), int(XMAX) + 1, 20))
    d = "M" + " L".join(f"{x} {sand_y(x):.1f}" for x in xs)
    o.append(f'<path d="{d} L{XMAX:.0f} 2800 L{XMIN:.0f} 2800Z" fill="url(#sandg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    # dry beach top highlight + wet line
    o.append(f'<path d="M{SH1-120:.0f} {sand_y(SH1-120):.1f} ' + " ".join(f"L{x} {sand_y(x):.1f}" for x in range(int(SH1 - 100), int(XMAX), 40)) + '" fill="none" stroke="#fff1c8" stroke-width="8" opacity="0.8"/>')
    rnd = random.Random(7)
    for k in range(70):
        x = XMIN + rnd.uniform(0, XMAX - XMIN)
        y = sand_y(x) + rnd.uniform(30, 500)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(6,14):.0f}" ry="{rnd.uniform(3,7):.0f}" fill="#c39a58" opacity="0.6"/>')
    # rocks + seaweed + shells on the bed
    for (x, r) in [(-900, 46), (240, 34), (1350, 52), (2250, 40)]:
        y = sand_y(x)
        o.append(f'<ellipse cx="{x}" cy="{y+4:.0f}" rx="{r*1.5:.0f}" ry="{r:.0f}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{x-r*0.4:.0f}" cy="{y-r*0.3:.0f}" rx="{r*0.5:.0f}" ry="{r*0.25:.0f}" fill="#b9bcc8"/>')
    for k, x in enumerate([-1150, -600, 80, 520, 980, 1700, 1950, 2480]):
        y = sand_y(x)
        for j in range(3):
            xx = x + j * 26
            sw = 16 * math.sin(t * 1.8 + k + j)
            hh = 120 + 40 * ((k + j) % 3)
            o.append(f'<path d="M{xx} {y+6:.0f} q{sw:.1f} {-hh*0.5:.0f} {-sw*0.4:.1f} {-hh:.0f}" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                     f'<path d="M{xx} {y+6:.0f} q{sw:.1f} {-hh*0.5:.0f} {-sw*0.4:.1f} {-hh:.0f}" fill="none" stroke="#3f9a4a" stroke-width="9" stroke-linecap="round"/>')
    for (x, c) in [(700, "#ff9aa8"), (1850, "#fff0d8"), (3950, "#ffb0c0"), (4200, "#fff0d8")]:
        y = sand_y(x)
        o.append(f'<path d="M{x-16} {y+2:.0f} q16 -30 32 0z" fill="{c}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<path d="M{x-6} {y:.0f} l6 -18 M{x+6} {y:.0f} l-2 -18" stroke="{OL}" stroke-width="2.5" opacity="0.5"/>')
    return "".join(o)


def fishes(t):
    o = []
    for k, (x0, y0, sp, col) in enumerate([(-600, 1440, 60, "#ff9a3a"), (400, 1520, -45, "#ffd23c"), (1200, 1420, 50, "#ff6a8a"), (2100, 1500, -55, "#9a7aff")]):
        x = x0 + sp * t
        y = y0 + 14 * math.sin(t * 2 + k)
        dirn = 1 if sp > 0 else -1
        # scatter when Nibbo tumbles nearby
        if k == 1 and 7.3 < t < 9.5:
            x += -140 * eout(seg(t, 7.4, 8.0))
            y += -60 * eout(seg(t, 7.4, 8.0))
        tw = 8 * math.sin(t * 12 + k)
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({dirn} 1)">'
                 f'<path d="M-34 0 l-22 -18 q4 18 0 36z" transform="rotate({tw:.1f} -34 0)" fill="{col}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<ellipse rx="38" ry="22" fill="{col}" stroke="{OL}" stroke-width="5"/>'
                 '<circle cx="18" cy="-5" r="6" fill="#fff" stroke="#221c2e" stroke-width="2"/><circle cx="20" cy="-5" r="3" fill="#221c2e"/>'
                 f'<path d="M-6 -18 q6 18 0 36" fill="none" stroke="{OL}" stroke-width="3" opacity="0.5"/></g>')
    return "".join(o)


def surface_line(pts):
    d = "M" + " L".join(f"{x:.0f} {y:.1f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#e9fbff" stroke-width="5" stroke-linejoin="round" transform="translate(0 7)" opacity="0.8"/>')


def wave_face_fx(t):
    """highlights on the wave face + crest foam (only while the wave stands)."""
    a = amp(t)
    if a < 120:
        return ""
    X = xc(t)
    o = []
    # lighter translucent face band
    face = []
    for k in range(0, 17):
        x = X - 20 + k * 20
        face.append((x, surf(x, t) + 18))
    for k in range(16, -1, -1):
        x = X - 20 + k * 20
        face.append((x, surf(x, t) + 70 + 40 * k / 16))
    o.append('<path d="M' + " L".join(f"{x:.0f} {y:.1f}" for x, y in face) + 'Z" fill="#c8f4ff" opacity="0.28"/>')
    # streaks
    for k in range(4):
        x = X + 30 + k * 55
        y = surf(x, t)
        o.append(f'<path d="M{x:.0f} {y+30:.0f} q10 {40+k*10} 4 {90+k*12}" fill="none" stroke="#e9fbff" stroke-width="5" stroke-linecap="round" opacity="0.45"/>')
    # crest foam
    if t < T_CRASH:
        for k in range(7):
            x = X - 60 + k * 22
            y = surf(x, t) - 4
            r = 16 + 6 * math.sin(t * 9 + k)
            o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#ffffff" stroke="#bfe6f5" stroke-width="3"/>')
    return "".join(o)


def curl_of(t):
    return eio(seg(t, 13.6, 15.2))


def lip(t):
    c = curl_of(t)
    if c <= 0 or t >= T_CRASH + 0.45:
        return "", ""
    k = eio(seg(t, 15.15, T_CRASH + 0.1))
    X, A = xc(t), amp(t)
    top = SEA - A
    tipx = X + 480 * c + 60 * k
    tipy = top + 330 * c * c + (SEA - 30 - (top + 330)) * k
    outer_c = (X + 270 * c + 20, top - 280 * c)
    inner_c = (X + 260 * c, top + 110 + 90 * k)
    back = (X + 40, surf(X + 40, t) + 8)
    d = (f'M{X-40:.0f} {surf(X-40, t):.1f} Q {outer_c[0]:.0f} {outer_c[1]:.0f} {tipx:.0f} {tipy:.0f} '
         f'Q {inner_c[0]:.0f} {inner_c[1]:.0f} {back[0]:.0f} {back[1]:.0f}Z')
    op = 1 - seg(t, T_CRASH, T_CRASH + 0.45)
    shade = f'<ellipse cx="{X+280*c:.0f}" cy="{top+150:.0f}" rx="{300*c:.0f}" ry="{220*c:.0f}" fill="url(#barrel)" opacity="{c*op:.2f}"/>'
    body = (f'<g opacity="{op:.2f}"><path d="{d}" fill="#46b8e6" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{tipx:.0f} {tipy:.0f} Q {inner_c[0]:.0f} {inner_c[1]:.0f} {back[0]:.0f} {back[1]:.0f}" fill="none" stroke="#1f6fb0" stroke-width="14" stroke-linecap="round" opacity="0.6"/>'
            f'<path d="M{X-40:.0f} {surf(X-40, t)+10:.1f} Q {outer_c[0]:.0f} {outer_c[1]+16:.0f} {tipx-10:.0f} {tipy-4:.0f}" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity="0.9"/>'
            f'<path d="M{X+20:.0f} {top+40:.0f} Q {outer_c[0]-10:.0f} {outer_c[1]+70:.0f} {tipx-40:.0f} {tipy-20:.0f}" fill="none" stroke="#c8f4ff" stroke-width="6" stroke-linecap="round" opacity="0.6"/>')
    for j in range(5):
        q = j / 4
        fx = lerp(tipx - 30, tipx + 20, q)
        fy = tipy - 10 + 18 * math.sin(t * 20 + j)
        body += f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="{14+6*math.sin(t*13+j):.1f}" fill="#ffffff" stroke="#bfe6f5" stroke-width="3"/>'
    body += '</g>'
    return shade, body


def foam_blobs(t, front):
    """whitewater after the crash. front=True returns the sparse foam drawn over the riders."""
    if t < T_CRASH:
        return ""
    A = amp(t)
    X = xc(t)
    p0 = seg(t, T_CRASH, T_CRASH + 0.35)
    fade = 1 - seg(t, 19.6, 20.9)
    if fade <= 0:
        return ""
    rnd = random.Random(11 if front else 5)
    o = []
    n = 14 if front else 40
    for k in range(n):
        u = rnd.uniform(-0.25, 1.0)
        v = rnd.uniform(0, 1)
        x = X - 120 + u * 520 + 14 * math.sin(t * 8 + k)
        ys = surf(x, t)
        y = ys - 10 + v * 180 * (A / 300) - 20 * math.sin(t * 6 + k * 1.3)
        r = rnd.uniform(26, 62) * (0.4 + 0.6 * eout(p0)) * (0.6 + 0.4 * fade)
        if front:
            if rnd.random() < 0.5:
                continue
            r *= 0.6
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#ffffff" stroke="#bfe6f5" stroke-width="4" opacity="{(0.95 if not front else 0.9)*fade:.2f}"/>')
    if not front:
        # foam sheet on the surface
        xs = [X - 200 + k * 20 for k in range(34)]
        d = "M" + " L".join(f"{x:.0f} {surf(x, t) - 10 - 14*math.sin(x/30+t*9):.1f}" for x in xs) + " " + " L".join(f"{x:.0f} {surf(x, t)+26:.1f}" for x in reversed(xs)) + "Z"
        o.append(f'<path d="{d}" fill="#ffffff" opacity="{0.9*fade:.2f}"/>')
    return "".join(o)


def beach_props(t):
    o = []
    # palm tree on the dry beach
    x, y = 4150, BEACH_Y
    o.append(f'<path d="M{x} {y+4} q-30 -160 -10 -330" fill="none" stroke="{OL}" stroke-width="40" stroke-linecap="round"/>'
             f'<path d="M{x} {y+4} q-30 -160 -10 -330" fill="none" stroke="#b07a45" stroke-width="28" stroke-linecap="round"/>')
    for k in range(5):
        o.append(f'<path d="M{x-14} {y-160-k*34} q-12 6 4 14" fill="none" stroke="#8a5a30" stroke-width="5"/>')
    top = (x - 10, y - 330)
    sw = 6 * math.sin(t * 1.4)
    for ang, L in [(-170, 200), (-140, 220), (-100, 170), (-40, 220), (-10, 200), (20, 160)]:
        a = math.radians(ang + sw)
        ex, ey = top[0] + L * math.cos(a), top[1] + L * math.sin(a) + 60
        mx, my = top[0] + L * 0.5 * math.cos(a), top[1] + L * 0.5 * math.sin(a) - 40
        o.append(f'<path d="M{top[0]} {top[1]} Q {mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}" fill="none" stroke="{OL}" stroke-width="40" stroke-linecap="round"/>'
                 f'<path d="M{top[0]} {top[1]} Q {mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}" fill="none" stroke="#4fa94c" stroke-width="28" stroke-linecap="round"/>')
    o.append(f'<circle cx="{top[0]-14}" cy="{top[1]+16}" r="18" fill="#7a4a2a" stroke="{OL}" stroke-width="5"/><circle cx="{top[0]+14}" cy="{top[1]+20}" r="18" fill="#7a4a2a" stroke="{OL}" stroke-width="5"/>')
    # striped beach umbrella
    ux = 3420 + 560
    o.append(f'<path d="M{ux} {BEACH_Y+6} L{ux+30} {BEACH_Y-250}" stroke="{OL}" stroke-width="14" stroke-linecap="round"/><path d="M{ux} {BEACH_Y+6} L{ux+30} {BEACH_Y-250}" stroke="#eeeeee" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<g transform="translate({ux+30} {BEACH_Y-250}) rotate(8)"><path d="M-150 30 Q 0 -110 150 30 Q 112 12 75 30 Q 38 12 0 30 Q -38 12 -75 30 Q -112 12 -150 30Z" fill="#ff5a6e" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M-75 30 Q -60 -40 0 -76 Q -20 -20 0 30 M75 30 Q 60 -40 0 -76 Q 20 -20 0 30" fill="#ffffff"/></g>')
    return "".join(o)


def squirt(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        q = cl(p * 1.3 - k * 0.06)
        if q <= 0:
            continue
        px = x + 180 * q
        py = y - 120 * q + 220 * q * q
        o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{10-k:.0f}" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p*0.6:.2f}"/>')
    return "".join(o)


def splash_fx(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(9):
        a = math.radians(200 + k * 17.5)
        d = 200 * eout(p) * s
        px = x + math.cos(a) * d * 0.9
        py = y + math.sin(a) * d * 0.9 + 260 * p * p * s
        o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{(16-6*p)*s:.1f}" fill="#e6fbff" stroke="#3a8ac0" stroke-width="3" opacity="{1-p:.2f}"/>')
    o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{(60+120*p)*s:.0f}" ry="{(18+20*p)*s:.0f}" fill="none" stroke="#ffffff" stroke-width="{8*(1-p):.1f}" opacity="{1-p:.2f}"/>')
    return "".join(o)


def spray_trail(x, y, t, dirn=-1, n=6, s=1.0):
    o = []
    for k in range(n):
        q = ((t * 3.5) + k / n) % 1
        px = x + dirn * (30 + 160 * q) * s
        py = y - 90 * q * s + 150 * q * q * s
        o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{(14 - 8*q)*s:.1f}" fill="#ffffff" stroke="#9ed8f0" stroke-width="3" opacity="{1-q:.2f}"/>')
    return "".join(o)


def bubbles_fx(x, y, t, n=6):
    o = []
    for k in range(n):
        q = (t * 0.9 + k / n) % 1
        px = x + 30 * math.sin(t * 4 + k * 2) + (k - n / 2) * 12
        py = y - 260 * q
        o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{6 + 6*(k%3)}" fill="#e6fbff" fill-opacity="0.35" stroke="#e6fbff" stroke-width="3" opacity="{1-q:.2f}"/>')
    return "".join(o)


def paddle_splash(hands, t):
    o = []
    for k, h in enumerate(hands):
        if h is None:
            continue
        if h[1] > SEA - 30:
            q = (t * 6 + k * 0.5) % 1
            o.append(f'<circle cx="{h[0]-20+30*q:.0f}" cy="{SEA-10-40*q:.0f}" r="{10-5*q:.1f}" fill="#ffffff" stroke="#9ed8f0" stroke-width="3" opacity="{1-q:.2f}"/>'
                     f'<circle cx="{h[0]+14-24*q:.0f}" cy="{SEA-6-52*q:.0f}" r="{8-4*q:.1f}" fill="#ffffff" stroke="#9ed8f0" stroke-width="3" opacity="{1-q:.2f}"/>')
    return "".join(o)


def uw_tint(ch, R, k):
    if k <= 0:
        return ""
    return f'<circle cx="{ch["x"]:.1f}" cy="{ch["y"]:.1f}" r="{R*1.05:.0f}" fill="#2a86cf" opacity="{0.28*k:.2f}"/>'


# ---------------------------------------------------------------- camera
def _cam_follow(t):
    g, gb, _, _ = g_state(t)
    n, nb, _ = n_state(t)
    if t < 6.95:
        return (g["x"] + n["x"]) / 2
    if t < 8.6:
        return (g["x"] + n["x"]) / 2 + 20
    if t < T_NNOSE:
        return g["x"] - 245
    if t < T_CRASH:
        return gb["x"] - 10
    if t < T_SPIT:
        return foam_center(t)[0] + 20
    return g["x"] - 150


CAMX = [(0.0, 710), (T_SEE + 0.05, 710), (0.95, -780), (1.12, -780), (1.45, 700), (2.9, 540), (3.2, 620), (3.9, 700), (4.6, 580)]
CAMY = [(0.0, 1170, 1.34), (0.5, 1170, 1.34), (0.95, 1060, 1.25), (1.12, 1060, 1.25), (1.45, 1170, 1.34), (2.9, 1160, 1.36), (3.2, 1120, 1.26),
        (3.9, 1160, 1.32), (4.6, 1120, 1.3), (5.3, 1050, 1.25), (6.6, 1040, 1.26), (7.2, 1120, 1.25), (8.3, 1150, 1.25), (9.0, 1060, 1.22),
        (10.6, 1000, 1.24), (11.2, 1030, 1.34), (13.2, 1030, 1.36), (14.5, 990, 1.3), (15.2, 950, 1.26), (15.6, 1020, 1.25), (17.3, 1060, 1.25),
        (18.4, 1120, 1.3), (20.2, 1150, 1.36), (20.9, 1150, 1.42), (DUR, 1150, 1.45)]
SHAKES = [(T_YANK, 6, 0.2), (T_NLAND, 7, 0.25), (T_POP + 0.32, 5, 0.2), (T_HIT, 10, 0.3), (T_NSPL, 6, 0.25), (T_NNOSE, 8, 0.25),
          (T_BUMP1, 6, 0.2), (T_BUMP2, 6, 0.2), (T_CRASH, 20, 0.6), (T_GLAND, 7, 0.25), (T_NBEACH, 6, 0.25), (T_PLANT, 6, 0.2)]


def camera(t):
    if t < 4.6:
        cx = kv(t, CAMX)
    elif t < 5.2:
        cx = lerp(580, _cam_follow(5.2), eio(seg(t, 4.6, 5.2)))
    elif t < 20.2:
        # blend across segment boundaries
        cx = _cam_follow(t)
        for tb in (6.95, 8.6, T_NNOSE, T_CRASH, T_SPIT):
            if tb - 0.35 <= t < tb + 0.35:
                a = _cam_follow(tb - 0.36)
                b = _cam_follow(tb + 0.36)
                p = eio(seg(t, tb - 0.35, tb + 0.35))
                # follow the moving target during the blend
                a += (xc(t) - xc(tb - 0.36))
                b += (xc(t) - xc(tb + 0.36))
                cx = lerp(a, b, p)
    else:
        c0 = _cam_follow(20.2)
        cx = lerp(c0, 3660, eio(seg(t, 20.2, 21.0)))
    cy, z = kv(t, [(k[0], (k[1], k[2])) for k in CAMY])
    amp_ = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp_ = max(amp_, a * (1 - (t - t0) / d))
    return cx + amp_ * math.sin(t * 93), cy + amp_ * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    half = 540 / z + 60
    x0, x1 = cx - half, cx + half
    g, gb, glend, gex = g_state(t)
    n, nb, nex = n_state(t)
    L = [far_layer(t, cx)]
    sea, pts = sea_layer(t, x0 - 40, x1 + 40)
    L.append(sea)
    L.append(fishes(t))
    L.append(seabed(t))
    # underwater Nibbo (before the surface line)
    nb_svg, nh_svg = render_n(ctx, n, t)
    nunder = n.get("uw", 0) > 0.5
    if nunder:
        L.append(nb_svg + nh_svg + uw_tint(n, NR, n["uw"]))
        L.append(bubbles_fx(n["x"], n["y"] - 60, t, 7))
    L.append(wave_face_fx(t))
    L.append(surface_line([p for p in pts if p[0] < SH1 - 80]))
    shade, lipsvg = lip(t)
    L.append(shade)
    L.append(foam_blobs(t, False))
    L.append(beach_props(t))
    # Nibbo's board + leash
    if nex.get("leash"):
        p0, p1 = nex["leash"]
        if gex.get("ghold") and t >= T_GRAB:
            p1 = gex["ghold"]
            L.append(leash(p0, p1, 0, True))
        else:
            L.append(leash(p0, p1, 30))
    L.append(surfboard(nb))
    # Grumpo's leash
    if nex.get("gleash"):
        L.append(leash(nex["gleash"][0], nex["gleash"][1], 20, t < T_SLING))
    elif glend is not None:
        L.append(leash(tail_pt(gb), glend, 40))
    L.append(surfboard(gb))
    gb_svg, gh_svg = render_g(ctx, g, t)
    # draw order: on the one-board section Nibbo is in front
    if not nunder:
        if n.get("uw", 0) > 0:
            L.append(nb_svg + nh_svg + uw_tint(n, NR, n["uw"]))
        else:
            L.append(nb_svg + nh_svg)
    L.append(gb_svg + gh_svg)
    L.append(foam_blobs(t, True))
    L.append(lipsvg)
    # ------------- fx
    FX = []
    if T_SEE <= t < T_SEE + 0.7:
        FX.append(symbol(g["x"] + 10, g["y"] - 190, "!", seg(t, T_SEE, T_SEE + 0.7)))
        FX.append(symbol(n["x"], n["y"] - 170, "!", seg(t, T_SEE + 0.05, T_SEE + 0.75)))
    if 1.3 <= t < T_YANK:
        FX.append(paddle_splash(g["hands"], t) + paddle_splash(n["hands"], t * 1.6))
    if 3.9 <= t < 5.1:
        FX.append(paddle_splash(g["hands"], t))
    if T_GRAB - 0.05 <= t < T_GRAB + 0.3:
        FX.append(glint(g["hands"][0][0] if g["hands"][0] else g["x"], (g["hands"][0][1] if g["hands"][0] else g["y"]) - 20, seg(t, T_GRAB - 0.05, T_GRAB + 0.3), 0.8))
    if T_YANK <= t < T_YANK + 0.3:
        FX.append(impact(n["x"] + 60, n["y"] + 60, seg(t, T_YANK, T_YANK + 0.3), "#ffffff"))
        FX.append(speed_lines(n["x"] - 120, n["y"], 0, 0.9))
    if T_NLAND <= t < T_NLAND + 0.6:
        FX.append(splash_fx(NLAND_X, SEA - 4, seg(t, T_NLAND, T_NLAND + 0.6)))
    if T_NLAND + 0.1 <= t < 4.5:
        FX.append(stars_ring(n["x"], n["y"] - 120, t, 55))
    if T_POP <= t < T_CRASH:
        tp = gex.get("tail", tail_pt(gb))
        FX.append(spray_trail(tp[0], tp[1], t, -1, 6, 1.1))
        if t < T_NNOSE:
            FX.append(speed_lines(g["x"] - 180, g["y"] + 20, 0, 0.55))
    if 5.9 <= t < T_HIT:
        FX.append(paddle_splash(n["hands"], t * 1.7))
        if t < 6.5:
            FX.append(symbol(n["x"], n["y"] - 170, "!", seg(t, 5.9, 6.5)))
    if T_HIT <= t < T_HIT + 0.3:
        FX.append(impact(g["x"] + 120, g["y"] + 80, seg(t, T_HIT, T_HIT + 0.3)))
    if T_NSPL <= t < T_NSPL + 0.6:
        FX.append(splash_fx(NSPL_X, surf(NSPL_X, T_NSPL) - 4, seg(t, T_NSPL, T_NSPL + 0.6), 0.9))
    if T_TOW <= t < T_TOW + 0.25:
        FX.append(impact(n["x"] + 70, n["y"] - 40, seg(t, T_TOW, T_TOW + 0.25), "#ffffff"))
    if nex.get("spray") and t >= 8.9:
        sx, sy = nex["spray"]
        FX.append(spray_trail(sx, sy, t * 1.2, -1, 7, 1.2))
    if T_LOOK <= t < T_LOOK + 0.6:
        FX.append(symbol(g["x"] - 20, g["y"] - 190, "!", seg(t, T_LOOK, T_LOOK + 0.6)))
    if T_LOOK + 0.35 <= t < T_SLING:
        FX.append(bolt(g["x"] - 90, g["y"] - 30, n["x"] + 60, n["y"] - 20, ((t - T_LOOK) * 2.5) % 1 * 0.9, t))
    if T_SLING <= t < T_SLING + 0.3:
        FX.append(speed_lines(n["x"] - 80, n["y"] + 50, -40, 0.8))
    if T_NNOSE <= t < T_NNOSE + 0.3:
        FX.append(impact(n["x"], n["y"] + 100, seg(t, T_NNOSE, T_NNOSE + 0.3), "#ffffff"))
    if T_BUMP1 <= t < T_BUMP1 + 0.28:
        FX.append(impact((g["x"] + n["x"]) / 2, g["y"], seg(t, T_BUMP1, T_BUMP1 + 0.28), "#ffffff"))
    if T_BUMP1 + 0.2 <= t < T_BUMP1 + 0.7:
        FX.append(sweat(n["x"] + 70, n["y"] - 100, seg(t, T_BUMP1 + 0.2, T_BUMP1 + 0.7)))
    if T_BUMP2 <= t < T_BUMP2 + 0.28:
        FX.append(impact((g["x"] + n["x"]) / 2, n["y"], seg(t, T_BUMP2, T_BUMP2 + 0.28), "#ffffff"))
    if T_BUMP2 + 0.1 <= t < 13.1:
        FX.append(sweat(g["x"] - 90, g["y"] - 120, seg(t, T_BUMP2 + 0.1, 13.0)))
    if T_PUSH + 0.15 <= t < T_UP:
        mx = (g["x"] + GR + n["x"] - NR) / 2
        FX.append(bolt(mx, g["y"] - 160, mx + 10, g["y"] - 60, ((t - T_PUSH) * 3) % 1 * 0.9, t))
    if T_UP <= t < T_UP + 0.6:
        FX.append(symbol(g["x"], g["y"] - 200, "!", seg(t, T_UP, T_UP + 0.6)))
        FX.append(symbol(n["x"] + 20, n["y"] - 170, "!", seg(t, T_UP + 0.05, T_UP + 0.65)))
    if T_CRASH <= t < T_CRASH + 0.5:
        fc = foam_center(t)
        FX.append(impact(fc[0], fc[1], seg(t, T_CRASH, T_CRASH + 0.5), "#ffffff"))
        FX.append(splash_fx(fc[0] + 100, fc[1], seg(t, T_CRASH, T_CRASH + 0.5), 1.8))
    if T_SPIT <= t < T_SPIT + 0.35:
        fc = foam_center(t)
        FX.append(burst_lines(fc[0] + 160, fc[1] - 20, seg(t, T_SPIT, T_SPIT + 0.35), 50, 170, 9))
        FX.append(speed_lines(g["x"] - 150, g["y"], 20, 0.9))
    if T_GLAND <= t < 20.0:
        FX.append(spray_trail(gb["x"] - 160, gb["y"], t, -1, 7, 1.2))
        FX.append(speed_lines(g["x"] - 170, g["y"] + 30, 0, 0.5))
    if 20.0 <= t < 20.5:
        FX.append(dust(gb["x"] + 150, gb["y"] + 10, seg(t, 20.0, 20.5), 6, 130))
    if T_NBEACH <= t < T_NBEACH + 0.4:
        FX.append(dust(n["x"], sand_y(n["x"]) - 4, seg(t, T_NBEACH, T_NBEACH + 0.4), 6, 150))
    if T_PLANT <= t < T_PLANT + 0.35:
        FX.append(dust(3690, BEACH_Y, seg(t, T_PLANT, T_PLANT + 0.35), 6, 120))
        FX.append(impact(3690, BEACH_Y - 10, seg(t, T_PLANT, T_PLANT + 0.3), "#fff6a8"))
    if T_NBEACH <= t < T_NUP:
        FX.append(stars_ring(n["x"], n["y"] - 90, t, 50))
    if T_SQUIRT <= t < T_SQUIRT + 0.6:
        FX.append(squirt(n["x"] + 18, n["y"] + 18, seg(t, T_SQUIRT, T_SQUIRT + 0.6)))
    if T_WINK <= t < T_WINK + 0.5:
        FX.append(glint(g["x"] + 60, g["y"] - 60, seg(t, T_WINK, T_WINK + 0.5), 0.9))
    if T_WINK + 0.15 <= t:
        FX.append(symbol(n["x"] + 10, n["y"] - 190, "?", min(0.7, seg(t, T_WINK + 0.15, T_WINK + 1.5)) , "#2a7de8") if False else "")
    L.append("".join(FX))
    tr = f"translate(540 1240) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{WDEFS}{"".join(ctx.defs)}</defs><rect width="{W}" height="{H}" fill="#3f93ea"/><g transform="{tr}">{"".join(L)}</g></svg>')
    return overlay(svg, hook_title(t, "They waited all day", "FOR 1 WAVE!"))


# ---------------------------------------------------------------- sfx
def build_sfx():
    sfx(0.0, "wave", 0.35, 1.0); sfx(0.0, "tweet", 0.15, 1.2)
    sfx(0.02, "grumble", 0.4, 1.0)
    sfx(T_SEE, "pop", 0.6, 1.2); sfx(T_SEE + 0.05, "gasp", 0.5, 1.7); sfx(T_SEE + 0.02, "gasp", 0.4, 0.8)
    sfx(0.55, "whoosh", 0.6, 0.8); sfx(0.6, "rumble", 0.5, 0.8); sfx(0.7, "wave", 0.7, 0.7)
    sfx(1.1, "whoosh", 0.6, 1.1)
    for k in range(9):
        sfx(1.35 + k * 0.34, "oar_dip", 0.35, 0.85 + 0.03 * (k % 2))
    for k in range(16):
        sfx(1.35 + k * 0.165, "splash_small", 0.22, 1.9)
    sfx(1.5, "strain", 0.4, 0.9)
    sfx(T_GRAB, "snap", 0.5, 1.4); sfx(T_GRAB + 0.05, "squeak", 0.3, 1.2)
    sfx(T_YANK, "twang", 0.8, 1.0); sfx(T_YANK + 0.02, "coil_whip", 0.6, 1.0); sfx(T_YANK + 0.05, "yelp", 0.6, 1.8)
    sfx(T_YANK + 0.1, "whoosh", 0.6, 1.2); sfx(3.35, "laugh", 0.5, 0.75)
    sfx(T_NLAND, "splash", 0.7, 1.2); sfx(T_NLAND + 0.1, "whirr", 0.25, 1.6)
    for k in range(3):
        sfx(3.95 + k * 0.3, "oar_dip", 0.4, 0.8)
    sfx(4.0, "wave", 0.55, 0.9)
    sfx(T_TURN, "whoosh", 0.5, 1.4); sfx(T_TURN + 0.1, "splash_small", 0.4, 1.2)
    sfx(4.9, "oar_dip", 0.4, 0.9)
    sfx(5.0, "surf", 0.6, 0.9); sfx(5.0, "rumble", 0.35, 0.7)
    sfx(T_POP, "hop", 0.6, 1.1); sfx(T_POP + 0.32, "wood_bump", 0.6, 1.2)
    sfx(5.9, "gasp", 0.5, 1.8)
    for k in range(5):
        sfx(5.95 + k * 0.2, "splash_small", 0.25, 2.0)
    sfx(6.6, "surf", 0.5, 1.0)
    sfx(T_HIT, "wood_bump", 0.9, 0.9); sfx(T_HIT + 0.01, "bonk", 0.6, 1.0); sfx(T_HIT + 0.04, "yelp", 0.6, 1.7)
    sfx(T_HIT + 0.1, "whoosh", 0.5, 1.4); sfx(7.15, "laugh", 0.55, 0.75)
    sfx(T_NSPL, "splash", 0.8, 1.0); sfx(T_NSPL + 0.1, "bubbles", 0.7, 1.0); sfx(T_NSPL + 0.3, "whirlpool", 0.35, 1.3)
    sfx(7.9, "bubbles", 0.5, 1.3)
    sfx(8.15, "pop", 0.4, 1.4)
    sfx(T_TOW, "snap", 0.6, 1.0); sfx(T_TOW + 0.05, "zoom", 0.6, 0.9); sfx(T_TOW + 0.3, "pipe_rush", 0.35, 1.2)
    sfx(8.85, "splash", 0.5, 1.5); sfx(8.95, "surf", 0.5, 1.2)
    sfx(T_LOOK, "gasp", 0.6, 0.8); sfx(T_LOOK + 0.05, "pop", 0.4, 1.0)
    sfx(9.3, "grumble", 0.5, 1.0)
    for k in range(3):
        sfx(9.4 + k * 0.42, "whoosh", 0.45, 1.0 + 0.1 * k); sfx(9.5 + k * 0.42, "splash_small", 0.35, 1.5)
    sfx(9.6, "laugh", 0.45, 1.6); sfx(10.1, "laugh", 0.4, 1.7)
    sfx(10.25, "strain", 0.4, 1.7)
    sfx(T_SLING, "sproing", 0.8, 1.0); sfx(T_SLING + 0.05, "whoosh", 0.6, 1.3)
    sfx(T_NNOSE, "wood_bump", 0.8, 1.3); sfx(T_NNOSE + 0.02, "thud", 0.5, 1.5); sfx(T_NNOSE + 0.05, "gasp", 0.5, 0.8)
    sfx(11.2, "surf", 0.55, 1.0)
    sfx(T_BUMP1, "rubber_bump", 0.8, 0.9); sfx(T_BUMP1 + 0.05, "yelp", 0.5, 1.8)
    sfx(T_BUMP1 + 0.3, "whirr", 0.35, 1.8); sfx(11.9, "laugh", 0.5, 0.8)
    sfx(T_BUMP2 - 0.25, "hop", 0.5, 1.6); sfx(T_BUMP2, "rubber_bump", 0.8, 1.2); sfx(T_BUMP2 + 0.05, "yelp", 0.6, 0.8)
    sfx(12.6, "wobble", 0.5, 1.0)
    sfx(T_PUSH, "squish", 0.6, 0.9); sfx(T_PUSH + 0.05, "strain", 0.6, 1.0); sfx(T_PUSH + 0.5, "strain", 0.5, 1.6)
    sfx(13.4, "grumble", 0.5, 1.0); sfx(13.9, "squish", 0.5, 1.1)
    sfx(13.7, "rumble", 0.6, 0.6); sfx(14.2, "wave", 0.6, 0.6)
    sfx(T_UP, "gasp", 0.6, 0.8); sfx(T_UP + 0.05, "gasp", 0.5, 1.8); sfx(T_UP + 0.1, "pop", 0.5, 1.1)
    sfx(15.0, "fall_whistle", 0.4, 1.0)
    sfx(T_CRASH, "splash", 1.0, 0.6); sfx(T_CRASH + 0.02, "goo_boom", 0.5, 0.8); sfx(T_CRASH + 0.05, "gale", 0.45, 1.0)
    sfx(T_CRASH + 0.2, "whirlpool", 0.6, 1.0); sfx(T_CRASH + 0.25, "yelp", 0.5, 0.8); sfx(T_CRASH + 0.35, "yelp", 0.5, 1.9)
    sfx(16.0, "washer", 0.4, 1.0); sfx(16.3, "bubbles", 0.5, 1.0); sfx(16.8, "whirlpool", 0.45, 1.2)
    sfx(T_SPIT, "cork_pop", 0.8, 0.8); sfx(T_SPIT + 0.02, "fwoosh", 0.6, 1.2)
    sfx(T_GLAND, "wood_bump", 0.7, 1.0); sfx(T_GLAND + 0.05, "splash", 0.5, 1.4)
    sfx(17.9, "surf", 0.6, 1.1); sfx(18.2, "laugh", 0.45, 0.75)
    sfx(19.3, "stream", 0.4, 1.0)
    sfx(20.0, "drag", 0.6, 1.2); sfx(20.05, "sand_plunge", 0.4, 1.4)
    sfx(20.5, "hop", 0.5, 1.0); sfx(20.82, "thud", 0.5, 1.3)
    sfx(T_NBEACH, "splat", 0.7, 1.1); sfx(T_NBEACH + 0.02, "sand_plunge", 0.5, 1.0)
    sfx(T_PLANT, "sand_plunge", 0.8, 0.8); sfx(T_PLANT + 0.02, "thunk", 0.6, 1.0)
    sfx(T_NUP, "boing", 0.4, 1.4); sfx(T_NUP + 0.05, "squish", 0.4, 1.0)
    sfx(T_SQUIRT, "spit", 0.8, 1.0); sfx(T_SQUIRT + 0.3, "drip", 0.4, 1.0)
    sfx(T_LAUGH, "laugh", 0.75, 0.75); sfx(T_LAUGH + 0.45, "laugh", 0.7, 0.72); sfx(T_LAUGH + 0.9, "laugh", 0.65, 0.78)
    sfx(22.2, "grumble", 0.4, 1.7)
    sfx(T_WINK, "ding", 0.5, 1.2); sfx(T_WINK + 0.1, "shine", 0.5, 1.0)
    sfx(23.4, "sigh", 0.5, 1.6)
    sfx(22.4, "wave", 0.3, 1.1); sfx(22.6, "tweet", 0.15, 1.1)


if __name__ == "__main__":
    import sys as _s
    t = float(_s.argv[1]) if len(_s.argv) > 1 else 5.0
    open("/tmp/f.svg", "w").write(frame(t))
