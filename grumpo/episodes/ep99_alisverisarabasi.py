"""Grumpo & Nibbo — Episode 99: Supermarket chaos: 1 CART LEFT! (supermarket parking lot, 3/4 front view, 60 fps).

1 thing, 2 people: ONE shopping cart left at the cart corral - and it has a wonky front wheel.
Structure M (loop): every hard shove sends the cart on a big wobbly lap around the parking lot and it comes back.
  1. Tug of war; Grumpo yanks it free (Nibbo tumbles), shoves it off proudly and turns to taunt Nibbo.
     The wonky wheel takes the cart on a lap (past the store doors) - it comes back and scoops Grumpo into the basket.
  2. Grumpo sits in the cart = his. Nibbo can't push the weight. She takes a run-up and rams the handle:
     another lap, faster - the cart comes straight at her, she jumps over it, it hits the concrete wheel stop
     and catapults Grumpo into a metal trash can (the lid spins up and clangs shut on him).
  3. Nibbo karate-chops the cart - the wonky wheel clunks straight - and she pushes it calmly to the store.
Ending (unexpected twist): the automatic doors open - inside are DOZENS of carts. Both gape.
Nibbo nests hers into the row; the bump sends one of those carts rolling out on its own wonky lap ... and it
scoops Grumpo (who just climbed out of the can) and carries him away. Nibbo waves bye.
Hook: "Supermarket chaos:" / "1 CART LEFT!"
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
DUR = 18.9
GROUND = 1700.0
VX = 560.0
G_FL = GROUND - GR
N_FL = GROUND - NR
D_FAC = 1.2                     # depth of the store facade
FB = GROUND - 330 * D_FAC        # facade base y (1304)
DOOR = (640.0, 880.0, 1100.0)   # door x0, x1, top (screen-world, facade plane)
CAN_X = 1090.0                   # metal trash can (near plane)
CAN_TOP = 1470.0
STOP_X = 930.0                  # concrete wheel stop (near plane)


def proj(x, d):
    s = 1 - 0.45 * d
    return VX + (x - VX) * s, GROUND - 330 * d, s


# ---------------------------------------------------------------- times
T_SLAP = 0.22
T_YANK = 1.45
T_BUMP = 1.72
T_SHOVE = 2.35
T_WALK0, T_WALK1 = 2.6, 3.15
T_POINT = 4.45
T_SCOOP = 5.22
T_LAND = 5.75
T_STOP1 = 6.2
T_HOP0, T_HOP1 = 6.75, 7.3
T_IDEA = 8.3
T_BACK0, T_BACK1 = 8.45, 8.9
T_RAM = 9.25
T_JUMP0, T_JUMP1 = 11.35, 11.95
T_CRASH = 11.85
T_CANIN = 12.5
T_LIDDOWN = 12.95
T_SKIP0, T_SKIP1 = 12.2, 12.7
T_CHOP = 12.95
T_PUSH0, T_PUSH1 = 13.35, 14.7
T_DOOR0, T_DOOR1 = 14.25, 14.65
T_REVEAL = 14.75
T_PEEK = 13.9
T_POP = 14.95
T_NEST0, T_NEST1 = 15.15, 15.35
T_OUT0, T_OUT1 = 15.65, 16.05
T_LID = 16.75
T_HIT = 17.41
T_LAND3 = 17.85

L1 = [(2.35, (560, 0.0)), (2.85, (720, 0.2)), (3.3, (900, 0.55)), (3.75, (760, 0.95)), (4.2, (470, 1.0)),
      (4.6, (190, 0.74)), (4.92, (160, 0.25)), (5.2, (250, 0.0))]
L2 = [(9.25, (615, 0.0)), (9.65, (780, 0.2)), (10.05, (960, 0.55)), (10.45, (780, 0.95)), (10.85, (430, 1.03)),
      (11.15, (180, 0.72)), (11.38, (150, 0.24)), (11.55, (260, 0.0))]
L3 = [(15.35, (1154, 1.25)), (15.8, (900, 1.08)), (16.2, (560, 0.88)), (16.6, (260, 0.6)), (16.95, (170, 0.22)),
      (17.2, (420, -0.1))]
V3 = 700.0


def crpath(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    if t >= keys[-1][0]:
        return keys[-1][1]
    i = 0
    while keys[i + 1][0] < t:
        i += 1
    p0 = keys[max(0, i - 1)][1]
    p1 = keys[i][1]
    p2 = keys[i + 1][1]
    p3 = keys[min(len(keys) - 1, i + 2)][1]
    u = (t - keys[i][0]) / (keys[i + 1][0] - keys[i][0])
    u2, u3 = u * u, u * u * u
    out = []
    for k in range(2):
        a, b, c, d = p0[k], p1[k], p2[k], p3[k]
        out.append(0.5 * ((2 * b) + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u2 + (-a + 3 * b - 3 * c + d) * u3))
    return tuple(out)


def osc_tug(t):
    if t < T_SLAP or t >= T_YANK:
        return 0.0
    k = seg(t, T_SLAP, T_SLAP + 0.25)
    return 26 * k * math.sin(2 * math.pi * (t - T_SLAP) * 2.2)


# ---------------------------------------------------------------- carts
def cart1(t):
    """main cart: x, d, facing (-1..1), tilt, wonky(bool), moving(bool)."""
    c = {"x": 560.0, "d": 0.0, "f": 1.0, "rot": 0.0, "wonky": True, "mov": False, "lift": 0.0}
    if t < T_YANK:
        c["x"] = 560 + osc_tug(t)
        c["mov"] = T_SLAP < t
    elif t < T_SHOVE:
        k = seg(t, T_YANK, 1.9)
        c["x"] = 560 - 46 * math.sin(math.pi * k)
        c["mov"] = t < 1.9
    elif t < L1[-1][0]:
        c["x"], c["d"] = crpath(t, L1)
        c["mov"] = True
    elif t < T_STOP1:
        p = seg(t, L1[-1][0], T_STOP1)
        c["x"] = 250 + 365 * (1 - (1 - p) ** 2)
        c["mov"] = p < 0.95
        if T_LAND <= t < T_LAND + 0.3:
            c["lift"] = -14 * math.sin(math.pi * seg(t, T_LAND, T_LAND + 0.3))
    elif t < T_RAM:
        c["x"] = 615.0
        if 7.4 <= t < T_IDEA:
            c["x"] += 2.5 * math.sin(t * 60)
    elif t < L2[-1][0]:
        c["x"], c["d"] = crpath(t, L2)
        c["mov"] = True
    elif t < T_CRASH:
        p = seg(t, L2[-1][0], T_CRASH)
        c["x"] = lerp(260, 805, p)
        c["mov"] = True
    elif t < T_PUSH0:
        c["x"] = 805.0
        k = seg(t, T_CRASH, T_CRASH + 0.55)
        c["rot"] = 16 * math.sin(math.pi * min(1, k * 1.6)) * (1 - k) + (3 * math.sin(k * 30) * (1 - k))
        c["mov"] = t < T_CRASH + 0.9 or (T_CHOP <= t < T_CHOP + 0.15)
        if T_CHOP <= t < T_CHOP + 0.2:
            c["lift"] = 8 * math.sin(math.pi * seg(t, T_CHOP, T_CHOP + 0.2))
    elif t < T_NEST0:
        p = eio(seg(t, T_PUSH0, T_PUSH1))
        c["x"], c["d"] = lerp(805, 860, p), lerp(0.0, 1.1, p)
        c["mov"] = p < 1
    else:
        p = eout(seg(t, T_NEST0, T_NEST1))
        c["x"], c["d"] = lerp(860, 872, p), lerp(1.1, 1.24, p)
    if t >= T_CHOP:
        c["wonky"] = False
    # facing from screen velocity
    if c["mov"] and (T_SHOVE <= t < L1[-1][0] or T_RAM <= t < L2[-1][0]):
        a = proj(*cart_xy(t - 0.02))
        b = proj(*cart_xy(t + 0.02))
        vx, vy = b[0] - a[0], (b[1] - a[1]) * 2.0
        m = math.hypot(vx, vy) + 1e-6
        f = vx / m
        if abs(f) < 0.3:
            f = 0.3 if f >= 0 else -0.3
        c["f"] = f
    return c


def cart_xy(t):
    if T_SHOVE <= t < L1[-1][0]:
        return crpath(t, L1)
    if T_RAM <= t < L2[-1][0]:
        return crpath(t, L2)
    return (560.0, 0.0)


def cart3(t):
    if t < L3[0][0]:
        return None
    c = {"x": 0.0, "d": 0.0, "f": 1.0, "rot": 0.0, "wonky": True, "mov": True, "lift": 0.0}
    if t < L3[-1][0]:
        c["x"], c["d"] = crpath(t, L3)
        a = proj(*crpath(t - 0.02, L3))
        b = proj(*crpath(t + 0.02, L3))
        vx, vy = b[0] - a[0], (b[1] - a[1]) * 2.0
        m = math.hypot(vx, vy) + 1e-6
        f = vx / m
        if abs(f) < 0.3:
            f = 0.3 if f >= 0 else -0.3
        c["f"] = f
    else:
        c["x"] = 420 + V3 * (t - L3[-1][0])
        c["d"] = -0.1
        if T_LAND3 <= t < T_LAND3 + 0.3:
            c["lift"] = -14 * math.sin(math.pi * seg(t, T_LAND3, T_LAND3 + 0.3))
    if t < 15.5:
        c["f"] = 0.3 + 0.7 * seg(t, 15.35, 15.5) if c["f"] > 0 else c["f"]
    return c


def handle_pt(c, t):
    X, Y, s = proj(c["x"], c["d"])
    return X - 150 * c["f"] * s, Y - 240 * s + c["lift"] * s


def cart_svg(c, t, occ="", occ_hands="", seed=0):
    X, Y, s = proj(c["x"], c["d"])
    f = c["f"]
    rot = c["rot"]
    Y += c["lift"] * s
    o = [shadow(X, Y + 2, 150 * s, 1.0)]
    wob = 0.0
    if c["wonky"] and c["mov"]:
        wob = 2.2 * math.sin(t * 47 + seed)
    o.append(f'<g transform="translate({X:.1f} {Y:.1f}) rotate({rot + wob * f:.2f} {95 * f * s:.1f} 0) scale({f * s:.3f} {s:.3f})">')
    # ---- back: wheels, legs, lower tray, basket back panel, handle
    # rear wheel
    o.append(f'<path d="M-95 -30 V-16" stroke="{OL}" stroke-width="10"/><circle cx="-95" cy="-15" r="16" fill="#3a3a48" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="-95" cy="-15" r="5" fill="#c9ced8"/>')
    # front caster (wonky)
    if c["wonky"] and c["mov"]:
        ph = t * 38 + seed
        rx = 4 + 13 * abs(math.cos(ph))
        fa = 18 * math.sin(ph * 0.5)
    else:
        rx, fa = 16, 0
    o.append(f'<g transform="translate(95 -30) rotate({fa:.1f})"><path d="M0 0 V14" stroke="{OL}" stroke-width="10"/>'
             f'<ellipse cx="0" cy="15" rx="{rx:.1f}" ry="16" fill="#3a3a48" stroke="{OL}" stroke-width="5"/>'
             f'<ellipse cx="0" cy="15" rx="{max(1.5, rx*0.3):.1f}" ry="5" fill="#c9ced8"/></g>')
    # frame: lower bar, legs
    o.append(f'<path d="M-112 -30 H112" stroke="{OL}" stroke-width="13" stroke-linecap="round"/><path d="M-112 -30 H112" stroke="#aeb6c4" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<path d="M-104 -96 L-96 -30 M96 -96 L96 -30" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M-104 -96 L-96 -30 M96 -96 L96 -30" stroke="#aeb6c4" stroke-width="5" stroke-linecap="round"/>')
    # lower tray
    o.append(f'<path d="M-96 -52 H92" stroke="{OL}" stroke-width="9" stroke-linecap="round"/><path d="M-96 -52 H92" stroke="#c9ced8" stroke-width="3.5" stroke-linecap="round"/>')
    # basket back panel (slightly darker, behind the occupant)
    o.append(f'<path d="M-126 -216 L132 -216 L98 -96 L-102 -96Z" fill="#8f98a8" opacity="0.35"/>')
    # handle
    o.append(f'<path d="M-126 -216 L-150 -238" stroke="{OL}" stroke-width="13" stroke-linecap="round"/><path d="M-126 -216 L-150 -238" stroke="#aeb6c4" stroke-width="6" stroke-linecap="round"/>'
             f'<rect x="-166" y="-252" width="30" height="26" rx="10" fill="#e3342c" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-160 -246 h14" stroke="#ff8a7a" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    o.append(occ)
    # ---- front: wire basket mesh + rim + child seat
    o.append(f'<g transform="translate({X:.1f} {Y:.1f}) rotate({rot + wob * f:.2f} {95 * f * s:.1f} 0) scale({f * s:.3f} {s:.3f})">')
    mesh = []
    for k in range(11):
        u = k / 10
        xt = lerp(-126, 132, u)
        xb = lerp(-102, 98, u)
        mesh.append(f"M{xt:.1f} -216 L{xb:.1f} -96")
    for k in range(1, 5):
        v = k / 5
        yy = lerp(-216, -96, v)
        xl = lerp(-126, -102, v)
        xr = lerp(132, 98, v)
        mesh.append(f"M{xl:.1f} {yy:.1f} L{xr:.1f} {yy:.1f}")
    md = " ".join(mesh)
    o.append(f'<path d="{md}" stroke="{OL}" stroke-width="6" fill="none" stroke-linecap="round"/>'
             f'<path d="{md}" stroke="#c9ced8" stroke-width="2.6" fill="none" stroke-linecap="round"/>')
    o.append(f'<path d="M-126 -216 L132 -216 L98 -96 L-102 -96Z" fill="none" stroke="{OL}" stroke-width="11" stroke-linejoin="round"/>'
             f'<path d="M-126 -216 L132 -216 L98 -96 L-102 -96Z" fill="none" stroke="#dfe4ec" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M-122 -222 H128" stroke="#ffffff" stroke-width="3" opacity="0.7"/>')
    # red plastic child-seat flap near the handle
    o.append(f'<path d="M-118 -212 L-70 -212 L-74 -176 L-114 -176Z" fill="#e3342c" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M-110 -204 h30" stroke="#ff8a7a" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    o.append(occ_hands)
    return "".join(o)


# ---------------------------------------------------------------- character helpers
def CH(x, d=0.0, yo=0.0, face="glare", look=(0, 0), rot=0.0, sx=1.0, sy=1.0, hands=()):
    return {"x": x, "d": d, "yo": yo, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands),
            "vis": True, "incart": None, "lid": None, "scr": None}


def place(ch, R):
    if ch.get("scr"):
        X, Y = ch["scr"]
        return X, Y, 1.0
    X, Yg, s = proj(ch["x"], ch["d"])
    return X, Yg - (R + ch["yo"]) * s, s


def to_off(ch, R, pt):
    X, Y, s = place(ch, R)
    return ((pt[0] - X) / s, (pt[1] - Y) / s)


def render_g(ctx, g, t):
    X, Y, s = place(g, GR)
    hs = [(X + h[0] * s, Y + h[1] * s) for h in g["hands"] if h is not None]
    body = arms_only(X, Y, GR * s * min(g["sx"], g["sy"]), hs, "#7a4ccc", 13 * s, 14 * s)
    body += grumpo(ctx, X, Y, GS * s, "none", 0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    body += g_face7(X, Y, GS * s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    if g.get("lid"):
        body += lid_svg(X + g["lid"][0] * s, Y - GR * s * g["sy"] + g["lid"][1] * s, g["lid"][2], s)
    return body, hands_only(hs, GFILL, 16 * s)


def render_n(ctx, n, t):
    X, Y, s = place(n, NR)
    hs = [(X + h[0] * s, Y + h[1] * s) for h in n["hands"] if h is not None]
    body = arms_only(X, Y, NR * s * min(n["sx"], n["sy"]), hs, "#f0a21c", 10 * s, 14 * s)
    body += nibbo(ctx, X, Y, NR * s, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
    face = n["face"]
    if face in ("joy", "nervous", "uhoh", "cool"):
        body += (f'<g transform="translate({X:.1f} {Y:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">'
                 + bloop_face(face, NR * s / 48 * 1.05) + '</g>')
    else:
        body += n_face7(X, Y, NR * s, n["rot"], n["sx"], n["sy"], face, t, n["look"], 0.0)
    return body, hands_only(hs, NB, 13 * s)


# ---------------------------------------------------------------- Grumpo
def g_state(t):
    g = CH(280, 0, 0, "brace", (1, 0))
    c = cart1(t)
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        g["x"] = 300 - 20 * p
        g["face"] = "glare"
        hp = handle_pt(c, t)
        h = to_off(g, GR, hp)
        g["hands"] = [(lerp(90, h[0], p), lerp(-10, h[1], p)), (lerp(80, h[0] - 8, p), lerp(40, h[1] + 22, p))]
        return g
    if t < T_YANK:
        o = osc_tug(t)
        g["x"] = 280 + 0.5 * o
        g["rot"] = -4 + 0.12 * o
        hp = handle_pt(c, t)
        h = to_off(g, GR, hp)
        g["hands"] = [h, (h[0] - 6, h[1] + 24)]
        return g
    if t < T_SHOVE:
        k = seg(t, T_YANK, T_YANK + 0.2)
        g["x"] = 280 - 30 * math.sin(math.pi * k) if t < T_YANK + 0.2 else 280
        g["rot"] = -8 * math.sin(math.pi * k)
        if T_BUMP <= t < T_BUMP + 0.25:
            sx, sy = squash(t, T_BUMP, 0.25, 0.14)
            g["sx"], g["sy"] = sy, sx
        g["face"] = "dazed" if t < T_BUMP + 0.2 else "smug"
        g["look"] = (1, 0)
        hp = handle_pt(c, t)
        h = to_off(g, GR, hp)
        g["hands"] = [h, (h[0] - 6, h[1] + 24)]
        if T_YANK + 0.05 < t < T_BUMP + 0.3:
            g["hands"] = [(h[0], h[1]), (110, 40)]
        return g
    if t < T_WALK0:
        p = seg(t, T_SHOVE, T_SHOVE + 0.15)
        g["x"] = 280 + 40 * eout(p)
        g["face"] = "smug"
        g["rot"] = 6 * math.sin(math.pi * p)
        hp = handle_pt(c, min(t, T_SHOVE + 0.12))
        h = to_off(g, GR, hp)
        g["hands"] = [h, (h[0] - 6, h[1] + 24)] if t < T_SHOVE + 0.12 else [(120, -20), (130, 30)]
        return g
    if t < T_SCOOP:
        if t < T_WALK1:
            g["x"] = lerp(320, 510, eio(seg(t, T_WALK0, T_WALK1)))
            g["yo"] = walk_bob(t, T_WALK0, T_WALK1, 3, 16)
            g["face"] = "smug"
            g["hands"] = [(-100, 60), (100, 60)]
        else:
            g["x"] = 510
            g["look"] = (1, 0.1)
            k = t - T_WALK1
            if t < 3.8:
                g["face"] = "taunt"
                g["rot"] = 7 * math.sin(k * 11)
                g["hands"] = [(-118, -70 + 14 * math.sin(k * 22)), (118, -70 - 14 * math.sin(k * 22))]
            elif t < 4.5:
                g["face"] = "laugh"
                g["rot"] = 4 * math.sin(k * 30)
                g["sy"] = 1 + 0.04 * math.sin(k * 30)
                g["hands"] = [(-100, 70), (100, 70)]
            else:
                g["face"] = "taunt"
                g["rot"] = 5 * math.sin(k * 9)
                g["hands"] = [(-122, -60 + 10 * math.sin(k * 20)), (122, -60 - 10 * math.sin(k * 20))]
        return g
    if t < T_LAND:
        # scooped: flip into the basket
        p = seg(t, T_SCOOP, T_LAND)
        cl_ = cart1(T_LAND)
        X1, Yg1, s1 = proj(cl_["x"], 0)
        x, y = arc_pt((510, G_FL), (X1, Yg1 - 250), p, 260)
        g["scr"] = (x, y)
        g["rot"] = -360 * eio(p)
        g["face"] = "yelp"
        g["hands"] = [(-110, -80), (110, -80)]
        return g
    # ---------------- in cart 1
    if t < T_CRASH:
        g["incart"] = "c1"
        g["yo"] = 250 - GR
        g["x"], g["d"] = c["x"], c["d"]
        if t < 6.5:
            g["face"] = "dizzy"
            g["hands"] = [(-118, 50), (118, 50)]
        elif t < 7.45:
            g["face"] = "smug"
            g["look"] = (-0.6, 0)
            g["hands"] = [(-36, 66), (36, 60)]
            g["rot"] = 3 * math.sin(t * 3)
        elif t < T_IDEA:
            g["face"] = "zen"
            g["hands"] = [(-112, -70), (112, -70)]
            g["rot"] = 5 * math.sin(t * 2.6)
        elif t < T_RAM:
            g["face"] = "susp"
            g["look"] = (-1, 0)
            g["hands"] = [(-36, 66), (36, 60)]
        elif t < T_RAM + 0.25:
            g["face"] = "yelp"
            g["hands"] = [(-118, 60), (118, 60)]
            g["rot"] = -12 * math.sin(math.pi * seg(t, T_RAM, T_RAM + 0.25))
        else:
            g["face"] = "scared"
            g["look"] = (0, -1) if T_JUMP0 < t < T_JUMP1 else (0.4, 0)
            g["hands"] = [(-120, 60), (120, 60)]
            g["rot"] = 4 * math.sin(t * 40)
        return g
    if t < T_CANIN + 0.1:
        p = seg(t, T_CRASH, T_CANIN)
        X0, Yg0, s0 = proj(805, 0)
        x, y = arc_pt((X0, Yg0 - 250), (CAN_X, CAN_TOP + 40), p, 360)
        g["scr"] = (x, y)
        g["rot"] = 540 * eio(p)
        g["face"] = "yelp"
        g["hands"] = [(-110, -70), (110, -70)]
        g["vis"] = p < 1
        g["incan"] = p > 0.82
        return g
    # ---------------- in the trash can
    g["incan"] = True
    if t < T_PEEK:
        g["vis"] = False
        return g
    if t < T_OUT0:
        if t < T_POP:
            k = eout(seg(t, T_PEEK, T_PEEK + 0.3))
            g["scr"] = (CAN_X, lerp(CAN_TOP + 90, CAN_TOP - 16, k))
            g["face"] = "susp"
            g["look"] = (-1, -0.3)
            g["lid"] = (0, 0, -6)
        else:
            k = eback(seg(t, T_POP, T_POP + 0.3))
            g["scr"] = (CAN_X, lerp(CAN_TOP - 16, CAN_TOP - 70, k))
            g["face"] = "open"
            g["look"] = (-1, -0.6)
            g["lid"] = (10, 0, 12 + 4 * math.sin(t * 8))
        g["hands"] = [] if t < T_POP else [(-120, 40), (120, 40)]
        return g
    g["incan"] = False
    if t < T_OUT1:
        p = seg(t, T_OUT0, T_OUT1)
        x, y = arc_pt((CAN_X, CAN_TOP - 70), (820, G_FL), p, 160)
        g["scr"] = (x, y)
        g["face"] = "yelp"
        g["hands"] = [(-110, -60), (110, -60)]
        g["lid"] = (10, 0, 12)
        return g
    if t < T_HIT:
        g["x"] = 820
        sx, sy = squash(t, T_OUT1, 0.3, 0.2)
        g["sx"], g["sy"] = sx, sy
        g["yo"] = -GR * (1 - sy)
        if t < 16.5:
            g["face"] = "glare"
            g["look"] = (-0.8, -0.8)
            g["hands"] = [(-118, -60 + 16 * math.sin(t * 40)), (100, 70)]
            g["lid"] = (10, 0, 12)
        elif t < T_LID:
            p = eio(seg(t, 16.5, T_LID))
            g["face"] = "glare"
            g["look"] = (1, 0)
            g["hands"] = [(lerp(0, 150, p), lerp(-150, -100, p)), (lerp(40, 170, p), lerp(-130, -80, p))]
            g["lid"] = (lerp(10, 190, p), lerp(0, 70, p), lerp(12, 0, p))
        else:
            g["face"] = "flat"
            g["look"] = (1, 0.2)
            g["hands"] = [(-36, 66), (36, 60)]
        return g
    if t < T_LAND3:
        p = seg(t, T_HIT, T_LAND3)
        c3 = cart3(T_LAND3)
        X1, Yg1, s1 = proj(c3["x"], 0)
        x, y = arc_pt((820, G_FL), (X1, Yg1 - 250), p, 240)
        g["scr"] = (x, y)
        g["rot"] = -360 * eio(p)
        g["face"] = "yelp"
        g["hands"] = [(-110, -80), (110, -80)]
        return g
    c3 = cart3(t)
    g["incart"] = "c3"
    g["yo"] = 250 - GR
    g["x"], g["d"] = c3["x"], c3["d"]
    g["face"] = "dizzy" if t < 18.1 else "beg"
    g["look"] = (-1, 0)
    g["rot"] = 5 * math.sin(t * 30)
    g["hands"] = [(-120, 40 - 30 * math.sin(t * 18)), (120, 40 + 30 * math.sin(t * 18))]
    return g


# ---------------------------------------------------------------- Nibbo
def n_state(t):
    n = CH(830, 0, 0, "angry", (-1, 0))
    c = cart1(t)
    fr = None
    if c["d"] == 0:
        X, Yg, s = proj(c["x"], 0)
        fr = (X + 130 * s, Yg - 205 * s)
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        n["x"] = 810 + 20 * p
        h = to_off(n, NR, fr)
        n["hands"] = [(lerp(-90, h[0], p), lerp(0, h[1], p)), (lerp(-80, h[0] + 6, p), lerp(40, h[1] + 24, p))]
        return n
    if t < T_YANK:
        o = osc_tug(t)
        n["x"] = 830 + 0.5 * o
        n["rot"] = 4 + 0.12 * o
        n["face"] = "angry"
        h = to_off(n, NR, fr)
        n["hands"] = [h, (h[0] + 6, h[1] + 24)]
        return n
    if t < 2.0:
        p = seg(t, T_YANK, 1.95)
        n["x"] = lerp(830, 885, eout(p))
        n["yo"] = hop(t, T_YANK, 1.95, 90)
        n["rot"] = 360 * eout(p)
        n["face"] = "wow"
        n["hands"] = [(-90, -80), (90, -80)]
        return n
    n["x"] = 885
    if t < T_HOP0:
        if t < 2.6:
            sx, sy = squash(t, 1.95, 0.3, 0.25)
            n["sx"], n["sy"] = sx, sy
            n["yo"] = -NR * (1 - sy)
            n["face"] = "dizzy"
            n["hands"] = [(-100, 40), (100, 40)]
        elif t < 3.4:
            n["face"] = "angry"
            n["look"] = (-1, 0)
            n["hands"] = [(-100, 40), (100, 40)]
        elif t < 4.2:
            cx, cd = cart_xy(t)
            X, Yg, s = proj(cx, cd)
            n["face"] = "watch"
            n["look"] = (cl((X - 885) / 300, -1, 1), cl((Yg - 1600) / 200, -1, 1))
            n["hands"] = [(-100, 40), (100, 40)]
        elif t < T_SCOOP:
            cx, cd = cart_xy(t)
            X, Yg, s = proj(cx, cd)
            n["face"] = "wow"
            n["look"] = (-1, cl((Yg - 1600) / 200, -1, 1))
            p = eout(seg(t, T_POINT, T_POINT + 0.2))
            n["hands"] = [(lerp(-100, -150, p), lerp(40, -30, p) + 6 * math.sin(t * 30)), (100, 40)]
            n["yo"] = hop(t, 4.6, 4.85, 30) + hop(t, 4.85, 5.1, 30)
        elif t < T_STOP1:
            n["face"] = "gape"
            n["look"] = (-1, 0)
            n["hands"] = [(-90, -60), (90, -60)]
        else:
            n["face"] = "angry" if t < 6.45 else "sly"
            n["look"] = (-1, -0.2)
            n["hands"] = [(-100, 40), (100, 40)]
        return n
    if t < T_HOP1:
        p = seg(t, T_HOP0, T_HOP1)
        n["x"] = lerp(885, 350, eio(p))
        n["yo"] = hop(t, T_HOP0, T_HOP1, 385)
        n["rot"] = -360 * eio(p)
        n["face"] = "happy"
        n["hands"] = [(-90, -70), (90, -70)]
        return n
    n["x"] = 350
    hp = handle_pt(c, t)
    if t < 7.4:
        sx, sy = squash(t, T_HOP1, 0.25, 0.2)
        n["sx"], n["sy"] = sx, sy
        n["yo"] = -NR * (1 - sy)
        n["face"] = "happy"
        n["hands"] = [(-100, 40), (100, 40)]
        return n
    if t < T_IDEA:
        n["face"] = "careful"
        n["rot"] = 8 + 2 * math.sin(t * 50)
        n["sx"], n["sy"] = 1.08, 0.93
        n["yo"] = -NR * 0.07
        h = to_off(n, NR, hp)
        n["hands"] = [h, (h[0] - 4, h[1] + 22)]
        return n
    if t < T_BACK0:
        n["face"] = "sly"
        n["look"] = (1, -0.3)
        n["hands"] = [(-100, 40), (100, 40)]
        return n
    if t < T_RAM:
        if t < T_BACK1:
            p = seg(t, T_BACK0, T_BACK1)
            n["x"] = lerp(350, 180, eio(p))
            n["yo"] = walk_bob(t, T_BACK0, T_BACK1, 3, 14)
            n["face"] = "sly"
            n["look"] = (1, 0)
            n["hands"] = [(-100, 40), (100, 40)]
        elif t < 8.95:
            n["x"] = 180
            n["face"] = "angry"
            n["rot"] = 10
            n["hands"] = [(-100, 30), (100, 30)]
        else:
            p = seg(t, 8.95, T_RAM)
            n["x"] = lerp(180, 350, ein(p))
            n["face"] = "angry"
            n["rot"] = 18
            n["sx"], n["sy"] = 1.1, 0.92
            n["hands"] = [(90, 0), (100, 40)]
        return n
    # ram + loop 2
    if t < T_JUMP0:
        k = seg(t, T_RAM, T_RAM + 0.2)
        n["x"] = 350 + 20 * math.sin(math.pi * k)
        if t < T_RAM + 0.3:
            n["face"] = "angry"
            n["hands"] = [(120, -20), (120, 20)]
            sx, sy = squash(t, T_RAM, 0.25, 0.2)
            n["sx"], n["sy"] = sy, sx
        else:
            cx, cd = cart_xy(t)
            X, Yg, s = proj(cx, cd)
            n["face"] = "laugh" if t < 10.2 else ("watch" if t < 11.0 else "wow")
            n["look"] = (cl((X - 350) / 300, -1, 1), cl((Yg - 1600) / 200, -1, 1))
            n["hands"] = [(-100, 40), (100, 40)]
        return n
    if t < T_JUMP1:
        p = seg(t, T_JUMP0, T_JUMP1)
        n["yo"] = hop(t, T_JUMP0, T_JUMP1, 440)
        n["face"] = "wow"
        n["look"] = (0.5, 1)
        n["hands"] = [(-110, -60), (110, -60)]
        n["sx"], n["sy"] = 1.0, 1.0
        return n
    if t < T_SKIP0:
        sx, sy = squash(t, T_JUMP1, 0.3, 0.25)
        n["sx"], n["sy"] = sx, sy
        n["yo"] = -NR * (1 - sy)
        n["face"] = "wow"
        n["look"] = (1, -0.3)
        n["hands"] = [(-100, 40), (100, 40)]
        return n
    if t < T_SKIP1:
        p = seg(t, T_SKIP0, T_SKIP1)
        n["x"] = lerp(350, 545, eio(p))
        n["yo"] = hop(t, T_SKIP0, T_SKIP0 + 0.25, 40) + hop(t, T_SKIP0 + 0.25, T_SKIP1, 40)
        n["face"] = "happy"
        n["look"] = (1, 0)
        n["hands"] = [(-100, 40), (100, 40)]
        return n
    if t < T_PUSH0:
        n["x"] = 545
        if t < T_CHOP:
            p = eio(seg(t, T_SKIP1, T_CHOP - 0.08))
            n["face"] = "angry"
            n["look"] = (1, 0.5)
            n["hands"] = [(-100, 40), (lerp(100, 90, p), lerp(40, -140, p))]
        elif t < T_CHOP + 0.15:
            n["face"] = "angry"
            X, Yg, s = proj(805, 0)
            h = to_off(n, NR, (X - 90, Yg - 218))
            n["hands"] = [(-100, 40), h]
        else:
            n["face"] = "wink" if t < T_PUSH0 - 0.05 else "happy"
            n["look"] = (1, 0.6)
            n["hands"] = [(-100, 40), (100, 40)]
        return n
    if t < T_NEST1 + 0.1:
        cc = cart1(min(t, T_NEST0))
        n["x"], n["d"] = cc["x"] - 265, cc["d"]
        if t < T_PUSH1:
            n["yo"] = walk_bob(t, T_PUSH0, T_PUSH1, 5, 12)
            n["face"] = "happy"
            n["look"] = (1, -0.3)
        else:
            n["face"] = "gape" if t >= T_REVEAL else "happy"
            n["look"] = (1, -0.4)
        hpn = handle_pt(cart1(t), t)
        if t < T_NEST0:
            h = to_off(n, NR, hpn)
            n["hands"] = [h, (h[0] - 4, h[1] + 22)]
        else:
            p = seg(t, T_NEST0, T_NEST1)
            n["hands"] = [(110 + 30 * p, -40), (110 + 30 * p, 0)]
        return n
    cc = cart1(T_NEST0)
    n["x"], n["d"] = cc["x"] - 265, cc["d"]
    n["look"] = (1, 0.6)
    if t < 15.55:
        n["face"] = "sly"
        n["hands"] = [(120, -30), (120, 10)]
    elif t < 16.3:
        n["face"] = "watch"
        n["look"] = (1, 0.8)
        n["hands"] = [(-100, 40), (100, 40)]
    elif t < T_HIT:
        n["face"] = "wow" if t > 16.9 else "watch"
        n["look"] = (0.2, 1)
        n["hands"] = [(-100, 40), (100, 40)]
    elif t < 17.9:
        n["face"] = "giggle"
        n["look"] = (1, 1)
        n["rot"] = 5 * math.sin(t * 30)
        n["hands"] = [(-60, 70), (60, 70)]
    else:
        n["face"] = "happy" if t < 18.35 else "wink"
        n["look"] = (0.4, 0.6)
        w = 30 * math.sin(t * 16)
        n["hands"] = [(-100, 40), (110 + w * 0.4, -100 + abs(w) * 0.2)]
    return n


# ---------------------------------------------------------------- props
def lid_svg(x, y, rot, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M-150 0 Q -140 -46 0 -52 Q 140 -46 150 0Z" fill="#b8c0cc" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-118 -14 Q -90 -38 -20 -42" fill="none" stroke="#e6ebf2" stroke-width="6" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="0" rx="154" ry="14" fill="#9aa3b0" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-30 -52 Q -30 -78 0 -78 Q 30 -78 30 -52" fill="none" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M-30 -52 Q -30 -78 0 -78 Q 30 -78 30 -52" fill="none" stroke="#c9ced8" stroke-width="6" stroke-linecap="round"/></g>')


def lid_free(t):
    """lid position when it is not on Grumpo's head: (x, y, rot) or None."""
    if T_PEEK <= t < T_LID:
        return None
    if t < T_CANIN:
        return CAN_X, CAN_TOP - 4, 0.0
    if t < T_LIDDOWN:
        p = seg(t, T_CANIN, T_LIDDOWN)
        return CAN_X + 40 * math.sin(math.pi * p), CAN_TOP - 4 - 4 * 330 * p * (1 - p), 720 * p
    k = seg(t, T_LIDDOWN, T_LIDDOWN + 0.6) if t < T_LID else seg(t, T_LID, T_LID + 0.6)
    return CAN_X, CAN_TOP - 4, 7 * math.sin(k * 30) * (1 - k)


def can_wob(t):
    for t0 in (T_CANIN, T_LIDDOWN, T_LID, T_OUT0):
        if t0 <= t < t0 + 0.45:
            k = seg(t, t0, t0 + 0.45)
            return 3.5 * math.sin(k * 26) * (1 - k)
    return 0.0


def can_back(t):
    w = can_wob(t)
    return (f'<g transform="rotate({w:.2f} {CAN_X} {GROUND})">'
            f'<ellipse cx="{CAN_X}" cy="{CAN_TOP}" rx="140" ry="24" fill="#3a3f4c" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="{CAN_X}" cy="{CAN_TOP+6}" rx="120" ry="16" fill="#262a34"/></g>')


def can_front(t):
    w = can_wob(t)
    x = CAN_X
    o = [f'<g transform="rotate({w:.2f} {x} {GROUND})">',
         f'<path d="M{x-140} {CAN_TOP} L{x-124} {GROUND-6} Q {x} {GROUND+10} {x+124} {GROUND-6} L{x+140} {CAN_TOP} Q {x} {CAN_TOP+26} {x-140} {CAN_TOP}Z" '
         f'fill="#aab3c0" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>']
    for k in range(-3, 4):
        xx = x + k * 36
        o.append(f'<path d="M{xx} {CAN_TOP+22-abs(k)*2} L{xx*0.98+x*0.02:.1f} {GROUND-4-abs(k)*2}" stroke="#8d96a4" stroke-width="7"/>')
    for yy in (CAN_TOP + 70, GROUND - 60):
        o.append(f'<path d="M{x-136} {yy} Q {x} {yy+22} {x+134} {yy}" fill="none" stroke="{OL}" stroke-width="14"/>'
                 f'<path d="M{x-136} {yy} Q {x} {yy+22} {x+134} {yy}" fill="none" stroke="#c9d0da" stroke-width="7"/>')
    o.append(f'<path d="M{x-110} {CAN_TOP+40} L{x-98} {GROUND-30}" stroke="#e6ebf2" stroke-width="8" stroke-linecap="round" opacity="0.7"/>')
    # side handles
    o.append(f'<path d="M{x-138} {CAN_TOP+36} q-26 8 -20 34" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M{x+138} {CAN_TOP+36} q26 8 20 34" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>')
    # recycle icon plate
    o.append(f'<circle cx="{x}" cy="{CAN_TOP+128}" r="34" fill="#3fae5a" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{x-14} {CAN_TOP+140} l14 -26 l14 26z" fill="none" stroke="#ffffff" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<ellipse cx="{x}" cy="{CAN_TOP}" rx="140" ry="24" fill="none" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M{x-140} {CAN_TOP} Q {x} {CAN_TOP+28} {x+140} {CAN_TOP}" fill="none" stroke="#d6dce6" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def wheel_stop():
    x = STOP_X
    return (f'<path d="M{x-62} {GROUND+4} L{x-54} {GROUND-30} H{x+54} L{x+62} {GROUND+4}Z" fill="#f2c230" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x-30} {GROUND-28} l-10 30 M{x+10} {GROUND-28} l-10 30 M{x+48} {GROUND-28} l-8 24" stroke="#2b2a33" stroke-width="9"/>'
            f'<path d="M{x-50} {GROUND-24} H{x+48}" stroke="#fff0a8" stroke-width="4" opacity="0.8"/>')


def corral():
    o = []
    posts = [(-40, 0.38), (320, 0.38), (-40, 0.62), (320, 0.62)]
    for x, d in posts[2:]:
        X, Yg, s = proj(x, d)
        o.append(f'<rect x="{X-7*s:.1f}" y="{Yg-300*s:.1f}" width="{14*s:.1f}" height="{300*s:.1f}" fill="#8f98a8" stroke="{OL}" stroke-width="4"/>')
    # back rail
    Xa, Ya, sa = proj(-40, 0.62)
    Xb, Yb, sb = proj(320, 0.62)
    o.append(f'<path d="M{Xa:.1f} {Ya-130*sa:.1f} L{Xb:.1f} {Yb-130*sb:.1f}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M{Xa:.1f} {Ya-130*sa:.1f} L{Xb:.1f} {Yb-130*sb:.1f}" stroke="#c0c7d2" stroke-width="5" stroke-linecap="round"/>')
    # roof
    pts = [proj(-70, 0.32), proj(350, 0.32), proj(350, 0.66), proj(-70, 0.66)]
    poly = " ".join(f"{X:.1f},{Yg - 310 * s:.1f}" for X, Yg, s in pts)
    o.append(f'<polygon points="{poly}" fill="#2f8a78" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    X0, Y0, s0 = proj(-70, 0.32)
    X1, Y1, s1 = proj(350, 0.32)
    o.append(f'<path d="M{X0:.1f} {Y0-310*s0:.1f} L{X1:.1f} {Y1-310*s1:.1f}" stroke="#56b8a0" stroke-width="8"/>')
    for x, d in posts[:2]:
        X, Yg, s = proj(x, d)
        o.append(f'<rect x="{X-8*s:.1f}" y="{Yg-305*s:.1f}" width="{16*s:.1f}" height="{305*s:.1f}" fill="#aab3c0" stroke="{OL}" stroke-width="5"/>')
    # front rail
    Xa, Ya, sa = proj(-40, 0.38)
    Xb, Yb, sb = proj(320, 0.38)
    o.append(f'<path d="M{Xa:.1f} {Ya-140*sa:.1f} L{Xb:.1f} {Yb-140*sb:.1f}" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
             f'<path d="M{Xa:.1f} {Ya-140*sa:.1f} L{Xb:.1f} {Yb-140*sb:.1f}" stroke="#d6dce6" stroke-width="6" stroke-linecap="round"/>')
    # cart icon sign on the roof
    X, Yg, s = proj(140, 0.32)
    o.append(f'<g transform="translate({X:.1f} {Yg-370*s:.1f}) scale({s:.3f})">'
             f'<rect x="-66" y="-52" width="132" height="92" rx="18" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
             + cart_icon(0, -2, 0.9, "#2f8a78") + '</g>')
    return "".join(o)


def cart_icon(x, y, s=1.0, col="#ffffff"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
            f'<path d="M-46 -30 h14 l12 40 h44 l12 -30 h-64" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="-14" cy="24" r="8" fill="{col}"/><circle cx="26" cy="24" r="8" fill="{col}"/></g>')


def apple_icon(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
            f'<path d="M0 -20 C -30 -36 -44 -4 -30 20 C -20 38 -6 34 0 30 C 6 34 20 38 30 20 C 44 -4 30 -36 0 -20Z" fill="#e8403a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M0 -20 q2 -14 10 -20" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M4 -30 q14 -12 24 -4 q-12 10 -24 4z" fill="#5fbf4a" stroke="{OL}" stroke-width="4"/>'
            f'<ellipse cx="-16" cy="-8" rx="6" ry="9" fill="#ff9a8a" opacity="0.8"/></g>')


def carrot_icon(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f}) rotate(30)">'
            f'<path d="M-14 -24 L14 -24 L0 40Z" fill="#ff8a2a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-6 -8 h8 M-2 8 h6" stroke="{OL}" stroke-width="3"/>'
            f'<path d="M-2 -24 l-12 -20 M2 -24 l2 -24 M6 -24 l14 -18" stroke="#3fae5a" stroke-width="8" stroke-linecap="round"/></g>')


def bread_icon(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
            f'<path d="M-44 18 Q -50 -26 0 -28 Q 50 -26 44 18Z" fill="#e0a860" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-20 -14 l8 16 M0 -16 l8 16 M20 -14 l8 16" stroke="#b07a3a" stroke-width="5" stroke-linecap="round"/></g>')


def parked_car(X, Yg, s, col, flip=1):
    return (f'<g transform="translate({X:.1f} {Yg:.1f}) scale({s*flip:.3f} {s:.3f})">'
            f'<ellipse cx="0" cy="4" rx="230" ry="20" fill="#1a1028" opacity="0.2"/>'
            f'<path d="M-220 -20 Q -224 -86 -160 -92 L-110 -96 Q -70 -168 10 -170 Q 96 -170 140 -100 L196 -90 Q 226 -80 222 -20Z" fill="{col}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-92 -100 Q -60 -150 0 -152 L0 -100Z M18 -100 V-152 Q 90 -150 118 -100Z" fill="#bfe6ff" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="-130" cy="-18" r="40" fill="#2b2a33" stroke="{OL}" stroke-width="6"/><circle cx="-130" cy="-18" r="16" fill="#c9ced8"/>'
            f'<circle cx="130" cy="-18" r="40" fill="#2b2a33" stroke="{OL}" stroke-width="6"/><circle cx="130" cy="-18" r="16" fill="#c9ced8"/>'
            f'<rect x="196" y="-74" width="22" height="16" rx="5" fill="#fff6c8" stroke="{OL}" stroke-width="4"/></g>')


def lamp_post(x, d):
    X, Yg, s = proj(x, d)
    return (f'<g transform="translate({X:.1f} {Yg:.1f}) scale({s:.3f})">'
            f'<rect x="-10" y="-640" width="20" height="640" fill="#5a6070" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M0 -630 Q 0 -680 70 -680" fill="none" stroke="{OL}" stroke-width="16"/><path d="M0 -630 Q 0 -680 70 -680" fill="none" stroke="#5a6070" stroke-width="8"/>'
            f'<path d="M40 -690 h70 l-10 24 h-50z" fill="#3a3f4c" stroke="{OL}" stroke-width="5"/><ellipse cx="75" cy="-664" rx="26" ry="6" fill="#fff6c8"/>'
            f'<ellipse cx="0" cy="0" rx="30" ry="8" fill="#5a6070" stroke="{OL}" stroke-width="5"/></g>')


def door_open(t):
    if t < T_DOOR0:
        return 0.0
    return eio(seg(t, T_DOOR0, T_DOOR1))


def interior(t):
    x0, x1, top = DOOR
    o = [f'<rect x="{x0}" y="{top}" width="{x1-x0}" height="{FB-top}" fill="url(#shop99)"/>']
    # shelves with products, receding
    for j, (yy, cols) in enumerate(((top + 40, ("#ff7a5a", "#ffd23c", "#5fbf4a", "#4aa8ff")), (top + 95, ("#c66bff", "#ff5a8a", "#ffb02a", "#3fd0c0")))):
        o.append(f'<rect x="{x0}" y="{yy+34}" width="{x1-x0}" height="8" fill="#9aa3b0"/>')
        for k in range(9):
            o.append(f'<rect x="{x0+6+k*27}" y="{yy+8+(k%2)*6}" width="20" height="{26-(k%2)*6}" rx="3" fill="{cols[k%4]}" stroke="{OL}" stroke-width="2.5"/>')
    o.append(f'<rect x="{x0}" y="{FB-50}" width="{x1-x0}" height="50" fill="#e9eef4"/>')
    o.append(f'<path d="M{x0} {FB-50} H{x1}" stroke="#c4ccd8" stroke-width="3"/>')
    # row of nested carts (the twist)
    out3 = t >= L3[0][0]
    for i in range(12, 0 if out3 else -1, -1):
        c = {"x": 1154 - i * 52, "d": 1.25 + i * 0.03, "f": 1.0, "rot": 0.0, "wonky": False, "mov": False, "lift": 0.0}
        if T_NEST1 <= t < T_NEST1 + 0.3:
            c["x"] += 10 * math.sin(math.pi * seg(t, T_NEST1, T_NEST1 + 0.3))
        o.append(cart_svg(c, t))
    if t >= T_REVEAL:
        p = seg(t, T_REVEAL, T_REVEAL + 0.9)
        o.append(glint(812, 1215, p, 0.7) + glint(700, 1250, seg(t, T_REVEAL + 0.25, T_REVEAL + 1.1), 0.5))
    return "".join(o)


def facade(t):
    x0, x1, top = DOOR
    o = []
    # wall with the doorway hole
    o.append(f'<path d="M-700 700 H1800 V{FB} H-700Z M{x0} {top} V{FB} H{x1} V{top}Z" fill="#f3e6cc" fill-rule="evenodd" stroke="{OL}" stroke-width="6"/>')
    # brick plinth
    o.append(f'<path d="M-700 {FB-40} H{x0} V{FB} H-700Z M{x1} {FB-40} H1800 V{FB} H{x1}Z" fill="#c8704a" stroke="{OL}" stroke-width="5"/>')
    for k in range(-12, 40):
        xx = -700 + k * 64
        if x0 - 10 < xx < x1:
            continue
        o.append(f'<path d="M{xx} {FB-40} V{FB}" stroke="#a85a3a" stroke-width="3"/>')
    o.append(f'<path d="M-700 {FB-20} H{x0} M{x1} {FB-20} H1800" stroke="#a85a3a" stroke-width="3"/>')
    # awning stripe
    o.append(f'<rect x="-700" y="1000" width="2500" height="44" fill="#2f8a78" stroke="{OL}" stroke-width="6"/>')
    sc = []
    for k in range(-14, 38):
        xx = -700 + k * 60
        sc.append(f'M{xx} 1044 q30 30 60 0')
    o.append(f'<path d="{" ".join(sc)}" fill="#3fae8a" stroke="{OL}" stroke-width="5"/>')
    for k in range(-14, 38):
        o.append(f'<rect x="{-700+k*60+6}" y="1004" width="26" height="36" fill="#f6f1e6" opacity="0.85"/>')
    # windows
    for (wx0, wx1) in ((120, 590), (930, 1420)):
        o.append(f'<rect x="{wx0}" y="1110" width="{wx1-wx0}" height="{FB-1110-46}" rx="6" fill="#9fd4ee" stroke="{OL}" stroke-width="7"/>')
        o.append(f'<path d="M{wx0+30} {FB-60} L{wx0+110} 1120 M{wx0+80} {FB-60} L{wx0+160} 1120" stroke="#e8f6ff" stroke-width="10" opacity="0.7"/>')
        o.append(f'<path d="M{(wx0+wx1)/2:.0f} 1110 V{FB-46}" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="200" y="1134" width="120" height="90" rx="10" fill="#fff6d8" stroke="{OL}" stroke-width="5"/>' + apple_icon(260, 1182, 0.9))
    o.append(f'<rect x="420" y="1134" width="120" height="90" rx="10" fill="#fff6d8" stroke="{OL}" stroke-width="5"/>' + bread_icon(480, 1182, 0.85))
    o.append(f'<rect x="1000" y="1134" width="120" height="90" rx="10" fill="#fff6d8" stroke="{OL}" stroke-width="5"/>' + carrot_icon(1060, 1180, 0.9))
    # door frame + sensor
    o.append(f'<rect x="{x0-18}" y="{top-18}" width="{x1-x0+36}" height="{FB-top+18}" fill="none" stroke="{OL}" stroke-width="22"/>'
             f'<rect x="{x0-18}" y="{top-18}" width="{x1-x0+36}" height="{FB-top+18}" fill="none" stroke="#8f98a8" stroke-width="12"/>')
    op = door_open(t)
    lc = "#5fd36a" if op > 0 else "#e8403a"
    o.append(f'<rect x="{(x0+x1)/2-40:.0f}" y="{top-46}" width="80" height="26" rx="8" fill="#3a3f4c" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="{(x0+x1)/2:.0f}" cy="{top-33}" r="7" fill="{lc}"/>')
    # sliding glass panels
    hw = (x1 - x0) / 2
    for side in (-1, 1):
        px0 = (x0 if side < 0 else x0 + hw) + side * hw * op
        o.append(f'<rect x="{px0:.1f}" y="{top}" width="{hw:.1f}" height="{FB-top}" fill="#8cc6e6" opacity="0.94" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M{px0+20:.1f} {FB-20} L{px0+70:.1f} {top+20} M{px0+54:.1f} {FB-20} L{px0+96:.1f} {top+40}" stroke="#e8f6ff" stroke-width="8" opacity="0.7"/>'
                 f'<rect x="{px0+(hw-30 if side < 0 else 10):.1f}" y="{(top+FB)/2-30:.0f}" width="20" height="60" rx="8" fill="#c9ced8" stroke="{OL}" stroke-width="4"/>')
    # sidewalk in front
    o.append(f'<rect x="-700" y="{FB}" width="2500" height="26" fill="#d4d7de" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M-700 {FB+26} H1800" stroke="#9aa0ab" stroke-width="6"/>')
    return "".join(o)


def world_back(t):
    o = []
    o.append(f'<rect x="-700" y="-200" width="2500" height="1000" fill="url(#sky2)"/>')
    o.append(cloud(300, 760, 0.9) + cloud(1050, 730, 0.8))
    o.append(interior(t))
    c1 = cart1(t)
    if c1["d"] > 1.15:
        o.append(cart_svg(c1, t))
    o.append(facade(t))
    # asphalt lot
    o.append(f'<rect x="-700" y="{FB+26}" width="2500" height="{GROUND-FB+40}" fill="url(#asph99)"/>')
    # parking lines (perspective)
    for x in (-420, -40, 1160, 1540):
        Xa, Ya, sa = proj(x, 1.12)
        Xb, Yb, sb = proj(x, -0.3)
        o.append(f'<path d="M{Xa:.1f} {Ya:.1f} L{Xb:.1f} {Yb:.1f}" stroke="#eef0f4" stroke-width="{10*sa:.1f}" opacity="0.8"/>')
    Xa, Ya, sa = proj(-700, 0.75)
    Xb, Yb, sb = proj(1800, 0.75)
    o.append(f'<path d="M{Xa:.1f} {Ya:.1f} L{Xb:.1f} {Yb:.1f}" stroke="#eef0f4" stroke-width="5" opacity="0.6" stroke-dasharray="40 30"/>')
    # painted arrow
    X, Yg, s = proj(600, 0.55)
    o.append(f'<path d="M{X-60*s:.1f} {Yg:.1f} h{90*s:.1f} v{-10*s:.1f} l{40*s:.1f} {16*s:.1f} l{-40*s:.1f} {16*s:.1f} v{-10*s:.1f} h{-90*s:.1f}z" fill="#eef0f4" opacity="0.7"/>')
    # oil stains + manhole
    X, Yg, s = proj(300, 0.15)
    o.append(f'<ellipse cx="{X:.1f}" cy="{Yg:.1f}" rx="{50*s:.1f}" ry="{10*s:.1f}" fill="#4a4d58" opacity="0.5"/>')
    X, Yg, s = proj(980, 0.85)
    o.append(f'<ellipse cx="{X:.1f}" cy="{Yg:.1f}" rx="{60*s:.1f}" ry="{12*s:.1f}" fill="#6a6f7c" stroke="{OL}" stroke-width="4"/>'
             f'<ellipse cx="{X:.1f}" cy="{Yg:.1f}" rx="{40*s:.1f}" ry="{7*s:.1f}" fill="none" stroke="#50545f" stroke-width="3"/>')
    # parked cars far left / far right
    X, Yg, s = proj(-330, 0.92)
    o.append(parked_car(X, Yg, s * 1.15, "#4aa8ff", 1))
    X, Yg, s = proj(1420, 0.8)
    o.append(parked_car(X, Yg, s * 1.15, "#ff7a5a", -1))
    o.append(lamp_post(-160, 0.55))
    o.append(corral())
    # near curb + cross-section
    o.append(f'<rect x="-700" y="{GROUND+30}" width="2500" height="26" fill="#c9cdd6" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-700" y="{GROUND+56}" width="2500" height="44" fill="#4a4d58" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-700" y="{GROUND+100}" width="2500" height="60" fill="#a7a294"/>')
    rnd = random.Random(99)
    for k in range(90):
        x = -300 + k * 18 + rnd.uniform(-6, 6)
        y = GROUND + 108 + rnd.uniform(0, 44)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(3,7):.1f}" fill="#8a8578"/>')
    o.append(f'<rect x="-700" y="{GROUND+160}" width="2500" height="600" fill="url(#dirt2)"/>')
    o.append(f'<path d="M-700 {GROUND+250} H1800" stroke="{OL}" stroke-width="40"/><path d="M-700 {GROUND+250} H1800" stroke="#aab4c0" stroke-width="28"/>'
             f'<path d="M-700 {GROUND+242} H1800" stroke="#dbe2ea" stroke-width="6"/>')
    for x in (100, 640, 1180):
        o.append(f'<rect x="{x}" y="{GROUND+226}" width="24" height="48" rx="4" fill="#8b96a4" stroke="{OL}" stroke-width="4"/>')
    for k in range(26):
        x = -150 + k * 66 + rnd.uniform(-15, 15)
        y = GROUND + 300 + rnd.uniform(0, 140)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(8,18):.0f}" ry="{rnd.uniform(5,10):.0f}" fill="#6a4228" opacity="0.8"/>')
    # lost coin in the dirt + a worm
    o.append(f'<circle cx="420" cy="{GROUND+330}" r="16" fill="#ffd23c" stroke="{OL}" stroke-width="4"/><circle cx="420" cy="{GROUND+330}" r="9" fill="none" stroke="#c99a1a" stroke-width="3"/>')
    o.append(f'<path d="M760 {GROUND+360} q14 -14 28 0 t28 0 t28 0" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M760 {GROUND+360} q14 -14 28 0 t28 0 t28 0" fill="none" stroke="#ff9aa8" stroke-width="9" stroke-linecap="round"/>'
             f'<circle cx="846" cy="{GROUND+357}" r="2.5" fill="{OL}"/>')
    return "".join(o)


EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.22"/></radialGradient>'
              '<linearGradient id="asph99" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a8f9c"/>'
              '<stop offset="1" stop-color="#6c717e"/></linearGradient>'
              '<linearGradient id="shop99" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffbe8"/>'
              '<stop offset="1" stop-color="#f1f5fa"/></linearGradient>')


# ---------------------------------------------------------------- camera
def _ck(t, cx, z, gy=1480.0, cy=None):
    return (t, (cx, cy if cy is not None else GROUND - (gy - 960) / z, z))


CAM = [_ck(0.0, 560, 1.38), _ck(1.4, 585, 1.36), _ck(2.2, 620, 1.32), _ck(2.75, 600, 1.20),
       _ck(5.0, 570, 1.22), _ck(5.8, 575, 1.38), _ck(6.6, 590, 1.30), _ck(7.4, 560, 1.36), _ck(8.5, 520, 1.34),
       _ck(9.45, 590, 1.20), _ck(11.3, 580, 1.22), _ck(11.8, 620, 1.22), _ck(12.45, 800, 1.26), _ck(12.9, 790, 1.30),
       _ck(13.5, 790, 1.28), _ck(14.6, 820, 1.42, 1420), _ck(17.0, 810, 1.38, 1440), _ck(17.75, 850, 1.32),
       _ck(18.45, 620, 1.7, cy=1150), _ck(DUR, 615, 1.72, cy=1150)]
SHAKES = [(T_SLAP, 4, 0.15), (T_YANK, 6, 0.2), (T_BUMP, 5, 0.2), (T_SCOOP, 9, 0.25), (T_LAND, 8, 0.25), (T_HOP1, 4, 0.15),
          (T_RAM, 10, 0.25), (T_JUMP1, 6, 0.2), (T_CRASH, 16, 0.35), (T_CANIN, 10, 0.3), (T_LIDDOWN, 8, 0.25), (T_CHOP, 5, 0.2),
          (T_NEST1, 4, 0.2), (T_OUT1, 6, 0.2), (T_LID, 8, 0.25), (T_HIT, 9, 0.25), (T_LAND3, 7, 0.25)]


def camera(t):
    c = kv(t, CAM)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return c[0] + amp * math.sin(t * 93), c[1] + amp * math.cos(t * 79), c[2]


def wobble_fx(c, t):
    """little motion ticks around the wonky front wheel."""
    if not (c["wonky"] and c["mov"]):
        return ""
    X, Yg, s = proj(c["x"], c["d"])
    wx = X + 95 * c["f"] * s
    o = []
    for k in range(2):
        q = (t * 3 + k / 2) % 1
        a = (1 if k == 0 else -1)
        o.append(f'<path d="M{wx + a*(24+14*q)*s:.1f} {Yg-40*s:.1f} q{a*8*s:.1f} {12*s:.1f} 0 {24*s:.1f}" fill="none" stroke="{OL}" stroke-width="{5*s:.1f}" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cxx, cyy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    c1 = cart1(t)
    c3 = cart3(t)
    L = [world_back(t)]
    items = []
    items.append((0.35, "corral", ""))
    # grumpo svg
    gbody, ghands = render_g(ctx, g, t) if g["vis"] else ("", "")
    if g["incart"] == "c1":
        g["yo"] = 250 - GR - c1["lift"]
        gbody, ghands = render_g(ctx, g, t)
    if g["incart"] == "c3":
        g["yo"] = 250 - GR - c3["lift"]
        gbody, ghands = render_g(ctx, g, t)
    # trash can (+ Grumpo inside)
    lf = lid_free(t)
    can = can_back(t) + (gbody + ghands if g.get("incan") and g["vis"] else "") + can_front(t)
    if lf:
        can += lid_svg(lf[0], lf[1], lf[2])
    items.append((0.03, "can", can))
    items.append((-0.02, "stop", wheel_stop()))
    if c1["d"] <= 1.15:
        occ, occh = ("", "")
        if g["incart"] == "c1":
            occ, occh = gbody, ghands
        items.append((c1["d"], "c1", cart_svg(c1, t, occ, occh, 0) + wobble_fx(c1, t)))
    if c3 is not None:
        occ, occh = ("", "")
        if g["incart"] == "c3":
            occ, occh = gbody, ghands
        items.append((c3["d"], "c3", cart_svg(c3, t, occ, occh, 1.7) + wobble_fx(c3, t)))
    if g["vis"] and not g["incart"] and not g.get("incan"):
        dd = -0.05 if g.get("scr") else g["d"] - 0.01
        items.append((dd, "g", gbody + ghands))
    nb, nh = render_n(ctx, n, t)
    X, Yg, s = proj(n["x"], n["d"])
    nshadow = shadow(X, Yg - 2, 110 * s * (1 - 0.3 * cl(n["yo"] / 300)), 1.0)
    items.append((n["d"] - 0.01, "n", nshadow + nb + nh))
    if g["vis"] and not g["incart"] and not g.get("incan") and not g.get("scr"):
        X, Yg, s = proj(g["x"], g["d"])
        L.append(shadow(X, Yg - 2, 130 * s * (1 - 0.3 * cl(g["yo"] / 300)), 1.0))
    items.sort(key=lambda it: -it[0])
    for d, k, sv in items:
        if k == "corral":
            L.append(corral())
        else:
            L.append(sv)

    # ---------------- fx
    FX = []
    gX, gY, gs = place(g, GR)
    nX, nY, ns = place(n, NR)
    if T_SLAP <= t < T_SLAP + 0.3:
        hp = handle_pt(c1, t)
        FX.append(impact(hp[0], hp[1], seg(t, T_SLAP, T_SLAP + 0.3)))
        FX.append(impact(690, 1500, seg(t, T_SLAP + 0.03, T_SLAP + 0.33)))
    if 0.4 <= t < T_YANK:
        FX.append(bolt(gX + 60, gY - 40, nX - 60, nY - 40, ((t - 0.4) * 2.5) % 1 * 0.9, t))
    if T_YANK <= t < T_YANK + 0.3:
        FX.append(speed_lines(780, 1520, 0, 0.8))
    if 1.95 <= t < 2.55:
        FX.append(stars_ring(nX, nY - 120, t, 55))
    if T_BUMP <= t < T_BUMP + 0.25:
        FX.append(impact(gX + 110, gY + 10, seg(t, T_BUMP, T_BUMP + 0.25), "#ffffff"))
    if T_SHOVE <= t < T_SHOVE + 0.3:
        FX.append(speed_lines(560, 1560, 180, 0.8))
    if 3.2 <= t < 3.8:
        FX.append(symbol(gX + 20, gY - 170, "!", seg(t, 3.2, 3.8), "#e8a020") if False else "")
    if T_POINT <= t < T_POINT + 0.6:
        FX.append(symbol(nX, nY - 150, "!", seg(t, T_POINT, T_POINT + 0.6)))
    if T_SCOOP <= t < T_SCOOP + 0.3:
        FX.append(impact(gX - 80, gY + 40, seg(t, T_SCOOP, T_SCOOP + 0.3)))
    if T_LAND + 0.05 <= t < 6.45:
        FX.append(stars_ring(gX, gY - 130, t, 70))
    if T_STOP1 - 0.05 <= t < T_STOP1 + 0.2:
        FX.append(impact(760, 1520, seg(t, T_STOP1 - 0.05, T_STOP1 + 0.25), "#ffffff"))
    if 7.5 <= t < T_IDEA:
        FX.append(sweat(nX - 60, nY - 110, ((t - 7.5) * 2.4) % 1))
        FX.append(sweat(nX + 50, nY - 100, ((t - 7.8) * 2.4) % 1, 0.8))
    if 7.55 <= t < T_IDEA:
        q = (t - 7.55) % 0.7 / 0.7
        FX.append(f'<g opacity="{1-q:.2f}" transform="translate({gX+70:.1f} {gY-150-60*q:.1f}) scale({0.6+0.6*q:.2f})">'
                  f'<path d="M0 0 h26 l-26 30 h26" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>')
    if T_IDEA <= t < T_IDEA + 0.6:
        FX.append(symbol(nX + 10, nY - 150, "!", seg(t, T_IDEA, T_IDEA + 0.6)))
    if 8.95 <= t < T_RAM:
        FX.append(speed_lines(nX - 120, nY, 180, 0.8))
    if T_RAM <= t < T_RAM + 0.3:
        hp = handle_pt(c1, T_RAM)
        FX.append(impact(hp[0], hp[1], seg(t, T_RAM, T_RAM + 0.3)))
        FX.append(burst_lines(hp[0], hp[1], seg(t, T_RAM, T_RAM + 0.3), 30, 110, 9))
    if T_RAM <= t < L2[-1][0] or T_SHOVE + 0.2 <= t < L1[-1][0] - 0.3:
        X, Yg, s = proj(c1["x"], c1["d"])
        ang = 180 if c1["f"] > 0 else 0
        if abs(c1["f"]) > 0.5:
            FX.append(speed_lines(X - 190 * c1["f"] * s, Yg - 120 * s, ang, 0.55))
    if T_RAM + 0.3 <= t < 10.3:
        FX.append(symbol(nX, nY - 140, "♥", 0.5) if False else "")
    if L2[-1][0] <= t < T_CRASH:
        FX.append(speed_lines(proj(c1["x"], 0)[0] - 190, 1560, 180, 0.9))
    if T_CRASH <= t < T_CRASH + 0.35:
        FX.append(impact(STOP_X - 20, 1660, seg(t, T_CRASH, T_CRASH + 0.35)))
        FX.append(burst_lines(STOP_X - 20, 1660, seg(t, T_CRASH, T_CRASH + 0.35), 30, 130, 10))
    if T_CRASH <= t < T_CANIN:
        FX.append(speed_lines(gX - 110, gY + 30, 200, 0.6))
    if T_CANIN <= t < T_CANIN + 0.4:
        FX.append(burst_lines(CAN_X, CAN_TOP, seg(t, T_CANIN, T_CANIN + 0.4), 60, 170, 10))
    if T_LIDDOWN <= t < T_LIDDOWN + 0.35:
        FX.append(impact(CAN_X, CAN_TOP - 30, seg(t, T_LIDDOWN, T_LIDDOWN + 0.35)))
    if T_JUMP1 <= t < T_JUMP1 + 0.35:
        FX.append(dust(nX, GROUND, seg(t, T_JUMP1, T_JUMP1 + 0.35), 5, 110, "#d8dbe2", "#9aa0ab"))
    if T_CHOP - 0.02 <= t < T_CHOP + 0.3:
        X, Yg, s = proj(805, 0)
        FX.append(impact(X - 90, Yg - 218, seg(t, T_CHOP - 0.02, T_CHOP + 0.3)))
    if T_CHOP + 0.1 <= t < T_CHOP + 0.7:
        X, Yg, s = proj(805, 0)
        FX.append(glint(X + 95, Yg - 16, seg(t, T_CHOP + 0.1, T_CHOP + 0.7), 0.7))
    if T_DOOR0 <= t < T_DOOR0 + 0.5:
        FX.append(glint((DOOR[0] + DOOR[1]) / 2, DOOR[2] - 33, seg(t, T_DOOR0, T_DOOR0 + 0.5), 0.35))
    if T_REVEAL <= t < T_REVEAL + 0.6:
        FX.append(symbol(nX, nY - 100, "!", seg(t, T_REVEAL, T_REVEAL + 0.6)))
    if T_POP <= t < T_POP + 0.6:
        FX.append(symbol(gX + 10, gY - 190, "?", seg(t, T_POP, T_POP + 0.6)))
    if T_NEST1 <= t < T_NEST1 + 0.3:
        FX.append(impact(720, 1270, seg(t, T_NEST1, T_NEST1 + 0.3)))
    if T_OUT1 <= t < T_OUT1 + 0.35:
        FX.append(dust(820, GROUND, seg(t, T_OUT1, T_OUT1 + 0.35), 5, 120, "#d8dbe2", "#9aa0ab"))
    if T_LID <= t < T_LID + 0.35:
        FX.append(impact(CAN_X - 60, CAN_TOP - 20, seg(t, T_LID, T_LID + 0.35)))
    if 16.1 <= t < 16.5:
        FX.append(f'<g transform="translate({gX-60:.1f} {gY-160:.1f})">' + bolt(0, 0, -120, -40, ((t - 16.1) * 3) % 1 * 0.9, t) + '</g>')
    if T_HIT <= t < T_HIT + 0.3:
        FX.append(impact(gX - 90, gY + 30, seg(t, T_HIT, T_HIT + 0.3)))
    if 17.2 <= t:
        X, Yg, s = proj(c3["x"], c3["d"])
        FX.append(speed_lines(X - 190 * s, Yg - 120 * s, 180, 0.6))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#cdeeff"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Supermarket chaos:", "1 CART LEFT!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.5, 1.3)
    sfx(T_SLAP, "slap", 0.9, 1.0); sfx(T_SLAP + 0.03, "slap", 0.7, 1.35); sfx(T_SLAP + 0.02, "clank", 0.4, 1.3)
    sfx(0.4, "strain", 0.6, 0.9); sfx(0.5, "grumble", 0.5, 0.9); sfx(0.7, "strain", 0.5, 1.6)
    sfx(0.45, "squeak", 0.35, 1.2); sfx(0.9, "squeak", 0.35, 0.9); sfx(1.2, "squeak", 0.3, 1.1)
    sfx(T_YANK, "whoosh", 0.7, 1.0); sfx(T_YANK + 0.03, "yelp", 0.5, 1.8); sfx(T_YANK + 0.05, "cart_rattle", 0.5, 1.3)
    sfx(T_BUMP, "bonk", 0.6, 0.8); sfx(1.95, "thud", 0.6, 1.4); sfx(2.0, "whirr", 0.3, 1.7)
    sfx(2.05, "laugh", 0.35, 0.8)
    sfx(T_SHOVE, "whoosh", 0.6, 0.9); sfx(T_SHOVE + 0.05, "cart_rattle", 0.7, 1.0)
    for k in range(4):
        sfx(T_SHOVE + 0.3 + k * 0.62, "caster_wobble", 0.55, 1.0 + 0.05 * k)
        sfx(T_SHOVE + 0.55 + k * 0.62, "cart_rattle", 0.4, 0.95)
    for k in range(3):
        sfx(T_WALK0 + 0.1 + k * 0.18, "footstep", 0.35, 0.9)
    sfx(3.3, "bleh", 0.6, 0.9); sfx(3.55, "mumble", 0.35, 0.7)
    sfx(3.85, "laugh", 0.6, 0.75); sfx(4.15, "laugh", 0.5, 0.7)
    sfx(T_POINT, "gasp", 0.5, 1.7)
    sfx(4.6, "hop", 0.3, 1.6); sfx(4.85, "hop", 0.3, 1.7)
    sfx(4.75, "bleh", 0.5, 0.95)
    sfx(T_SCOOP, "metal_crash", 0.55, 1.4); sfx(T_SCOOP + 0.02, "yelp", 0.7, 0.8); sfx(T_SCOOP + 0.05, "whoosh", 0.5, 1.2)
    sfx(T_LAND, "clank", 0.8, 0.8); sfx(T_LAND + 0.02, "thud", 0.6, 1.0); sfx(T_LAND + 0.1, "whirr", 0.35, 1.2)
    sfx(5.8, "cart_rattle", 0.4, 0.9)
    sfx(T_STOP1, "tap", 0.5, 1.0); sfx(T_STOP1 + 0.05, "gasp", 0.4, 1.8)
    sfx(6.5, "grumble", 0.4, 1.2)
    sfx(T_HOP0, "hop", 0.5, 1.4); sfx(T_HOP0 + 0.05, "whoosh", 0.4, 1.5); sfx(T_HOP1, "tap", 0.5, 1.1)
    sfx(7.45, "strain", 0.7, 1.6); sfx(7.85, "strain", 0.6, 1.8); sfx(7.6, "squeak", 0.3, 0.8)
    sfx(7.55, "yawn", 0.5, 0.8); sfx(7.9, "tiny_snore", 0.35, 0.9) if False else sfx(7.95, "mumble", 0.3, 0.6)
    sfx(T_IDEA, "pop", 0.6, 1.3)
    sfx(T_BACK0, "sneak", 0.4, 1.2)
    sfx(8.95, "zoom", 0.6, 1.3); sfx(8.97, "whoosh", 0.5, 1.6)
    sfx(T_RAM, "bonk", 0.8, 0.9); sfx(T_RAM, "metal_crash", 0.45, 1.5); sfx(T_RAM + 0.02, "yelp", 0.7, 0.75)
    sfx(T_RAM + 0.05, "cart_rattle", 0.8, 1.1)
    for k in range(4):
        sfx(T_RAM + 0.2 + k * 0.55, "caster_wobble", 0.6, 1.1 + 0.05 * k)
        sfx(T_RAM + 0.45 + k * 0.55, "cart_rattle", 0.45, 1.05)
    sfx(9.55, "laugh", 0.5, 1.9); sfx(10.4, "yelp", 0.35, 0.9)
    sfx(11.1, "gasp", 0.45, 1.8)
    sfx(T_JUMP0, "boing", 0.6, 1.2); sfx(L2[-1][0], "zoom", 0.5, 1.0)
    sfx(T_JUMP1, "tap", 0.5, 1.1)
    sfx(T_CRASH, "metal_crash", 0.95, 1.0); sfx(T_CRASH, "thunk", 0.7, 0.8); sfx(T_CRASH + 0.03, "yelp", 0.7, 0.8)
    sfx(T_CRASH + 0.1, "fall_whistle", 0.45, 1.3)
    sfx(T_CANIN, "pan_bong", 0.8, 0.7); sfx(T_CANIN + 0.02, "clank", 0.7, 0.9); sfx(T_CANIN + 0.05, "whoosh", 0.4, 1.6)
    sfx(T_LIDDOWN, "pan_bong", 0.8, 1.1); sfx(T_LIDDOWN + 0.05, "clatter", 0.5, 1.2)
    sfx(T_SKIP0, "hop", 0.35, 1.6); sfx(T_SKIP0 + 0.25, "hop", 0.35, 1.7)
    sfx(T_CHOP - 0.15, "whoosh", 0.4, 1.8); sfx(T_CHOP, "bonk", 0.6, 1.3); sfx(T_CHOP + 0.03, "clank", 0.6, 1.2)
    sfx(T_CHOP + 0.12, "ding", 0.6, 1.2); sfx(T_CHOP + 0.15, "shine", 0.4, 1.3)
    for k in range(5):
        sfx(T_PUSH0 + 0.1 + k * 0.27, "footstep", 0.25, 1.4)
    sfx(T_PUSH0 + 0.05, "cart_rattle", 0.35, 0.8)
    sfx(T_PEEK, "metal_scrape" if False else "creak", 0.45, 1.3)
    sfx(T_DOOR0, "auto_door", 0.8, 1.0)
    sfx(T_REVEAL, "shine", 0.6, 1.0); sfx(T_REVEAL + 0.02, "gasp", 0.5, 1.8)
    sfx(T_POP, "pop", 0.5, 0.9); sfx(T_POP + 0.05, "gasp", 0.6, 0.85)
    sfx(T_NEST1, "clank", 0.7, 1.1); sfx(T_NEST1 + 0.02, "clatter", 0.5, 1.3)
    sfx(L3[0][0] + 0.05, "cart_rattle", 0.5, 1.2)
    for k in range(3):
        sfx(L3[0][0] + 0.25 + k * 0.6, "caster_wobble", 0.55, 1.05 + 0.05 * k)
    sfx(T_OUT0, "boing", 0.5, 0.9); sfx(T_OUT1, "thud", 0.6, 1.2)
    sfx(16.15, "grumble", 0.7, 0.9)
    sfx(T_LID, "pan_bong", 0.85, 1.0); sfx(T_LID + 0.03, "clatter", 0.4, 1.1)
    sfx(17.0, "cart_rattle", 0.5, 1.2)
    sfx(T_HIT, "metal_crash", 0.6, 1.3); sfx(T_HIT + 0.02, "yelp", 0.8, 0.8)
    sfx(T_LAND3, "clank", 0.7, 0.85); sfx(T_LAND3 + 0.1, "caster_wobble", 0.5, 1.2)
    sfx(17.35, "laugh", 0.45, 1.9); sfx(17.7, "laugh", 0.35, 2.0)
    sfx(17.95, "cart_rattle", 0.4, 1.0); sfx(18.2, "yelp", 0.35, 0.9)
    sfx(18.35, "kiss" if False else "pop", 0.35, 1.6)
