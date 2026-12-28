"""Grumpo & Nibbo — Episode 85: Wedding bouquet toss, 2 catchers (wedding reception hall, 60 fps).

A bouquet sails in from off-screen; Grumpo and Nibbo both want to catch it. 1 thing, 2 people.
Structure P (physics backfire): every grab knocks the bouquet somewhere new (chandelier -> cake -> back).
Ending: Nibbo wins.
  0. Elbowing, both jump, heads collide: BONK. The bouquet bounces off Grumpo's head onto the chandelier.
  1. Grumpo hops twice, can't reach. Nibbo uses Grumpo's head as a springboard and grabs the chandelier.
  2. The swing shakes the bouquet loose: it lands on top of the wedding cake. Grumpo hop-grabs it, sniffs it.
  3. Nibbo swings down like Tarzan and snatches it; Grumpo pirouettes face-first into the cake (frosting face).
  4. Grumpo tracks the swing with his eyes, times a jump and hugs Nibbo from below. The chain stretches... SNAP.
  5. Crash: the chandelier ring lands around Grumpo like a cage, Nibbo bounces off his head,
     the bouquet drops straight into Nibbo's arms. Grumpo licks frosting, the last candle goes out. Sigh.
Hook: "Wedding bouquet toss:" / "2 CATCHERS!"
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


# ================================================================ EPISODE 85
FLOOR = 1800.0
GY = FLOOR - GR
NY = FLOOR - NR
PX, PY = 560.0, 880.0           # chandelier pivot (ceiling)
L0 = 350.0                      # chain length to the ring centre
NH = 150.0                      # Nibbo centre below ring centre when hanging
CAKE_X = 160.0
CAKE_TOP = 1318.0               # where the bouquet sits on the cake
TABLE_TOP = 1580.0

# ---------------------------------------------------------------- timings
T_JUMP = 0.72
T_COL = 1.08
T_GL, T_NL = 1.52, 1.56
T_HOOK = 1.72
T_LOOK = 1.95
T_BOLT0, T_BOLT1 = 2.25, 2.75
T_SH0, T_SH1 = 2.8, 3.05
T_H1 = (3.05, 3.45)
T_H2 = (3.5, 3.95)
T_NRUN = 3.7
T_NHOP0, T_SPR = 3.95, 4.18
T_NAPEX, T_GRAB = 4.48, 4.72
T_BREL = 5.3
T_BCAKE = 5.95
T_GDASH0, T_GDASH1 = 5.95, 6.45
T_GHOP0, T_GGRAB, T_GHOP1 = 6.55, 6.82, 7.1
T_SNIFF0, T_SNIFF1 = 7.25, 7.85
T_SN = 8.3
T_TIP0, T_SPLAT = 8.68, 8.92
T_PULL = 9.45
T_WIPE0, T_WIPE = 9.65, 9.9
T_WALK0, T_WALK1 = 10.1, 10.7
T_TRACK1 = 12.12
T_GJ0, T_CATCH = 12.28, 12.5
T_SNAP = 13.35
T_GLAND = 13.47
T_NLAUNCH = 13.6
T_RING = 13.72
T_NLAND2 = 14.35
T_NLOOK = 14.8
T_BCATCH = 15.3
T_WINK = 16.35
T_LICK0, T_LICK1 = 16.25, 17.0
T_BULB = 16.95
DUR = 17.7

TP = 4.2 / 2.75                 # swing period while Nibbo hangs
WSW = 2 * math.pi / TP

EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#1a0a14" stop-opacity="0"/><stop offset="1" stop-color="#1a0a14" stop-opacity="0.4"/></radialGradient>'
    '<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16204a"/><stop offset="1" stop-color="#3a4a86"/></linearGradient>'
    '<linearGradient id="wallc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4dcc0"/><stop offset="1" stop-color="#eac9a6"/></linearGradient>'
    '<linearGradient id="wains" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98f6a"/><stop offset="1" stop-color="#a86e4e"/></linearGradient>'
    '<linearGradient id="parq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b8743e"/><stop offset="1" stop-color="#d89a5a"/></linearGradient>'
    '<linearGradient id="brass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c8902a"/><stop offset="0.45" stop-color="#ffe08a"/><stop offset="1" stop-color="#b47a1c"/></linearGradient>'
    '<linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5e4234"/><stop offset="1" stop-color="#3a281e"/></linearGradient>'
    '<linearGradient id="cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#ead8f0"/></linearGradient>'
    '<linearGradient id="curt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b8364e"/><stop offset="0.5" stop-color="#e05a72"/><stop offset="1" stop-color="#a42a42"/></linearGradient>'
    '<radialGradient id="lamp" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe6a0" stop-opacity="0.8"/><stop offset="1" stop-color="#ffe6a0" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="slamp" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd27a" stop-opacity="0.5"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
)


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


# ---------------------------------------------------------------- chandelier swing
def phi(t):
    """swing angle in degrees (+ = bob to the right)."""
    if t < T_HOOK:
        return 0.6 * math.sin(t * 2.2)
    if t < T_GRAB:
        k = t - T_HOOK
        return 4.0 * math.exp(-k * 1.1) * math.sin(k * WSW)
    if t < T_CATCH:
        if t < T_SN:
            A = lerp(9, 30, eio(seg(t, T_GRAB, T_SN)))
        else:
            A = lerp(30, 22, seg(t, T_SN, T_CATCH))
        base = -A * math.cos(WSW * (t - T_SN))
        # fade-in from the residual wobble
        k = seg(t, T_GRAB, T_GRAB + 0.25)
        return base * k + (1 - k) * 4.0 * math.exp(-(t - T_HOOK) * 1.1) * math.sin((t - T_HOOK) * WSW)
    if t < T_SNAP:
        k = t - T_CATCH
        return -9.0 * math.exp(-k * 4.5) * math.sin(k * 9)
    return 0.0


def ext(t):
    """chain stretch under Grumpo's weight."""
    if t < T_CATCH:
        return 0.0
    k = t - T_CATCH
    return 46 * eout(cl(k / 0.6)) + 12 * math.sin(k * 22) * math.exp(-k * 3)


def ring_center(t):
    if t >= T_SNAP:
        return ring_fall(t)[:2]
    a = math.radians(phi(t))
    L = L0 + ext(t)
    return PX + L * math.sin(a), PY + L * math.cos(a)


def ring_local(t, lx, ly):
    """chandelier-local point -> world (before the snap)."""
    a = math.radians(phi(t))
    L = L0 + ext(t)
    cx, cy = PX + L * math.sin(a), PY + L * math.cos(a)
    dx, dy = rv(lx, ly, -phi(t))
    return cx + dx, cy + dy


def ring_fall(t):
    """after the snap: (x, y, tilt)."""
    y0 = PY + L0 + ext(T_SNAP)
    if t < T_RING:
        k = t - T_SNAP
        return PX, y0 + 0.5 * 5200 * k * k, 4 * math.sin(k * 30)
    k = t - T_RING
    yb = FLOOR - 40
    return PX, yb - 26 * abs(math.sin(k * 14)) * math.exp(-k * 6), 6 * math.exp(-k * 5) * math.sin(k * 25)


# ---------------------------------------------------------------- background
def wall(t):
    o = []
    o.append('<rect x="-700" y="500" width="2600" height="1300" fill="url(#wallc)"/>')
    # damask dots on the wall
    for row in range(9):
        for col in range(-6, 22):
            x = col * 110 + (55 if row % 2 else 0)
            y = 760 + row * 96
            if y > 1460:
                continue
            o.append(f'<path d="M{x} {y-12} l9 12 l-9 12 l-9 -12z" fill="#e2b98e" opacity="0.6"/>')
    # arched windows (night) with curtains
    for wx in (-160, 280, 840, 1280):
        o.append(f'<path d="M{wx-120} 1470 V1090 A120 120 0 0 1 {wx+120} 1090 V1470Z" fill="url(#night)" stroke="{OL}" stroke-width="7"/>')
        for k, (sx_, sy_) in enumerate([(-60, 1010), (40, 1060), (-20, 1180), (70, 1240), (-80, 1320), (30, 1380)]):
            tw = 0.5 + 0.5 * math.sin(t * 3 + k * 1.7 + wx)
            o.append(f'<circle cx="{wx+sx_}" cy="{sy_}" r="{3+2*tw:.1f}" fill="#fff6d0" opacity="{0.5+0.5*tw:.2f}"/>')
        if wx == 280:
            o.append(f'<circle cx="{wx+50}" cy="1040" r="34" fill="#fff2c0" stroke="#e8d08a" stroke-width="4"/><circle cx="{wx+64}" cy="1030" r="30" fill="url(#night)" opacity="0.0"/>'
                     f'<circle cx="{wx+38}" cy="1030" r="6" fill="#ead89a"/><circle cx="{wx+60}" cy="1056" r="8" fill="#ead89a"/>')
        o.append(f'<path d="M{wx} 975 V1470 M{wx-120} 1240 H{wx+120}" stroke="#ead7b8" stroke-width="10"/>'
                 f'<path d="M{wx} 975 V1470 M{wx-120} 1240 H{wx+120}" stroke="{OL}" stroke-width="3" opacity="0.5"/>')
        o.append(f'<rect x="{wx-136}" y="1466" width="272" height="20" rx="5" fill="#f8ead6" stroke="{OL}" stroke-width="6"/>')
        # curtains
        for sgn in (-1, 1):
            cx = wx + sgn * 128
            sway = 5 * math.sin(t * 1.3 + wx)
            o.append(f'<path d="M{cx-34} 950 Q {cx-44+sway:.1f} 1200 {cx-30-sgn*10} 1500 L{cx+30-sgn*10} 1500 Q {cx+40+sway:.1f} 1200 {cx+34} 950Z" fill="url(#curt)" stroke="{OL}" stroke-width="6"/>'
                     f'<path d="M{cx-12} 960 Q {cx-14+sway:.1f} 1200 {cx-8} 1490 M{cx+12} 960 Q {cx+14+sway:.1f} 1200 {cx+16} 1490" stroke="#8a1e34" stroke-width="4" fill="none" opacity="0.6"/>'
                     f'<path d="M{cx-38} 1270 q38 16 76 0" stroke="#ffd27a" stroke-width="9" fill="none"/>')
        o.append(f'<rect x="{wx-180}" y="934" width="360" height="22" rx="10" fill="url(#brass)" stroke="{OL}" stroke-width="5"/>')
    # sconces
    for sx_ in (60, 1060):
        o.append(f'<circle cx="{sx_}" cy="1330" r="80" fill="url(#slamp)"/>'
                 f'<path d="M{sx_-10} 1380 h20 l-4 -36 h-12z" fill="url(#brass)" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{sx_-26} 1346 L{sx_-18} 1300 h36 l8 46z" fill="#fff4dc" stroke="{OL}" stroke-width="5"/>')
    # string lights (catenaries)
    for (xa, xb, ya, sag) in ((-300, 420, 1010, 120), (420, 1140, 1010, 120), (1140, 1800, 1010, 120)):
        pts = []
        for k in range(21):
            q = k / 20
            pts.append((lerp(xa, xb, q), ya + sag * 4 * q * (1 - q)))
        o.append('<polyline points="' + " ".join(f"{a:.0f},{b:.0f}" for a, b in pts) + f'" fill="none" stroke="{OL}" stroke-width="4"/>')
        for k in range(1, 20, 2):
            a, b = pts[k]
            fl = 0.75 + 0.25 * math.sin(t * 5 + k * 1.3 + xa)
            col = ("#ffe27a", "#ff9ab8", "#9ae0ff")[k % 3]
            o.append(f'<circle cx="{a:.0f}" cy="{b+14:.0f}" r="20" fill="url(#lamp)" opacity="{fl:.2f}"/>'
                     f'<ellipse cx="{a:.0f}" cy="{b+14:.0f}" rx="8" ry="11" fill="{col}" stroke="{OL}" stroke-width="3"/>')
    # wainscot
    o.append(f'<rect x="-700" y="1500" width="2600" height="230" fill="url(#wains)"/>'
             f'<rect x="-700" y="1492" width="2600" height="18" fill="#e8c49c" stroke="{OL}" stroke-width="5"/>')
    for k in range(-6, 16):
        x = k * 150
        o.append(f'<rect x="{x+16}" y="1532" width="118" height="160" rx="8" fill="none" stroke="#7e4a32" stroke-width="5" opacity="0.7"/>')
    return "".join(o)


def flower_arch(x, t):
    """wedding arch with roses and a heart, in the back."""
    o = []
    o.append(f'<path d="M{x-150} 1730 V1360 A150 150 0 0 1 {x+150} 1360 V1730" fill="none" stroke="{OL}" stroke-width="26"/>'
             f'<path d="M{x-150} 1730 V1360 A150 150 0 0 1 {x+150} 1360 V1730" fill="none" stroke="#fff6ec" stroke-width="16"/>')
    rnd = random.Random(7)
    for k in range(26):
        a = math.radians(180 + k * 180 / 25)
        if k < 4 or k > 21:
            pass
        px = x + 150 * math.cos(a)
        py = 1360 + 150 * math.sin(a)
        c = ("#ff7aa8", "#ffffff", "#e84a6a", "#ffc2d6")[k % 4]
        o.append(f'<circle cx="{px+rnd.uniform(-8,8):.0f}" cy="{py+rnd.uniform(-8,8):.0f}" r="{rnd.uniform(15,21):.0f}" fill="{c}" stroke="{OL}" stroke-width="4"/>')
        if k % 3 == 0:
            o.append(f'<ellipse cx="{px+18:.0f}" cy="{py+10:.0f}" rx="14" ry="7" fill="#5aa84a" stroke="{OL}" stroke-width="3" transform="rotate({k*20} {px+18:.0f} {py+10:.0f})"/>')
    for sgn in (-1, 1):
        for k in range(6):
            py = 1420 + k * 52
            c = ("#ff7aa8", "#ffffff", "#e84a6a")[k % 3]
            o.append(f'<circle cx="{x+sgn*150+(8 if k%2 else -8)}" cy="{py}" r="15" fill="{c}" stroke="{OL}" stroke-width="4"/>')
    pul = 1 + 0.05 * math.sin(t * 4)
    o.append(f'<g transform="translate({x} 1300) scale({pul:.3f})"><path d="M0 40 C -60 0 -50 -44 -20 -44 C -6 -44 0 -32 0 -26 C 0 -32 6 -44 20 -44 C 50 -44 60 0 0 40Z" fill="#ff5a7e" stroke="{OL}" stroke-width="6"/>'
             '<ellipse cx="-22" cy="-24" rx="10" ry="6" fill="#fff" opacity="0.6" transform="rotate(-30 -22 -24)"/></g>')
    return "".join(o)


def back_table(x, s=0.62):
    o = [f'<g transform="translate({x} 1736) scale({s})">']
    o.append(f'<path d="M-150 0 Q -150 -150 -120 -150 H120 Q 150 -150 150 0Z" fill="url(#cloth)" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M-150 -40 q37 22 75 0 q37 22 75 0 q37 22 75 0 q37 22 75 0" fill="none" stroke="#d8b8e0" stroke-width="5"/>'
             f'<path d="M-6 -150 V-250 M-50 -210 Q 0 -250 50 -210" stroke="#5aa84a" stroke-width="8" fill="none"/>'
             f'<circle cx="0" cy="-262" r="22" fill="#ff7aa8" stroke="{OL}" stroke-width="5"/><circle cx="-40" cy="-232" r="16" fill="#fff" stroke="{OL}" stroke-width="5"/><circle cx="40" cy="-232" r="16" fill="#e84a6a" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-70" y="-190" width="16" height="40" rx="4" fill="#cfefff" stroke="{OL}" stroke-width="4" opacity="0.9"/><rect x="54" y="-190" width="16" height="40" rx="4" fill="#cfefff" stroke="{OL}" stroke-width="4" opacity="0.9"/>')
    o.append('</g>')
    return "".join(o)


def floor_layer(t):
    o = []
    # parquet (seen at a shallow angle)
    o.append(f'<path d="M-700 1730 H1900 V{FLOOR} H-700Z" fill="url(#parq)" stroke="{OL}" stroke-width="5"/>')
    for k in range(-20, 40):
        x0 = k * 70
        o.append(f'<path d="M{x0} 1730 L{x0 - 20} {FLOOR}" stroke="#8e5428" stroke-width="3" opacity="0.6"/>')
    o.append(f'<path d="M-700 1765 H1900" stroke="#8e5428" stroke-width="3" opacity="0.5"/>')
    # floor reflections of the lights
    for x in (-160, 280, 840, 1280):
        o.append(f'<ellipse cx="{x}" cy="1765" rx="110" ry="12" fill="#ffe8b0" opacity="0.25"/>')
    # front edge + cross-section of the stage floor
    o.append(f'<rect x="-700" y="{FLOOR}" width="2600" height="34" fill="#7a4424" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="-700" y="{FLOOR+6}" width="2600" height="7" fill="url(#brass)"/>')
    o.append(f'<rect x="-700" y="{FLOOR+34}" width="2600" height="600" fill="url(#soil)"/>')
    for k in range(-5, 14):
        x = k * 190
        o.append(f'<rect x="{x}" y="{FLOOR+34}" width="38" height="120" fill="#8a5a34" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{x+8} {FLOOR+60} v70" stroke="#a87448" stroke-width="4"/>')
    o.append(f'<rect x="-700" y="{FLOOR+150}" width="2600" height="26" fill="#8a5a34" stroke="{OL}" stroke-width="5"/>')
    # pipe + cable + rocks
    o.append(f'<path d="M-700 {FLOOR+240} H600 q40 0 40 40 V{FLOOR+420}" fill="none" stroke="{OL}" stroke-width="44"/>'
             f'<path d="M-700 {FLOOR+240} H600 q40 0 40 40 V{FLOOR+420}" fill="none" stroke="#9aa6b4" stroke-width="32"/>'
             f'<path d="M-700 {FLOOR+232} H596" stroke="#d2dae4" stroke-width="7"/>')
    o.append(f'<path d="M900 {FLOOR+190} q60 40 20 90 q-30 40 30 80" fill="none" stroke="#e8c43a" stroke-width="9" stroke-linecap="round"/>')
    for (x, y, rx, ry) in ((200, FLOOR + 320, 44, 26), (1080, FLOOR + 300, 56, 30), (-120, FLOOR + 380, 36, 22), (760, FLOOR + 400, 30, 18)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#7d6a62" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#a2908a"/>')
    # a lost ring in the dirt (wedding easter egg)
    o.append(f'<g transform="translate(420 {FLOOR+300}) rotate(-20)"><ellipse rx="16" ry="11" fill="none" stroke="{OL}" stroke-width="9"/><ellipse rx="16" ry="11" fill="none" stroke="#ffd23a" stroke-width="5"/>'
             f'<path d="M-6 -12 l6 -10 l6 10z" fill="#bff4ff" stroke="{OL}" stroke-width="3"/></g>')
    return "".join(o)


# ---------------------------------------------------------------- props
def bouquet(x, y, rot=0.0, s=1.0, shed=0.0):
    """held at the ribbon (origin)."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    o.append(f'<path d="M-14 0 L-8 64 M0 0 L0 68 M14 0 L8 64 M-6 0 L-14 58 M6 0 L14 58" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M-14 0 L-8 64 M0 0 L0 68 M14 0 L8 64 M-6 0 L-14 58 M6 0 L14 58" stroke="#5aa84a" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<path d="M-46 -30 Q -60 -2 -30 4 L30 4 Q 60 -2 46 -30Z" fill="#5aa84a" stroke="{OL}" stroke-width="5"/>')
    for (fx, fy, r, c) in ((-30, -36, 21, "#ff7aa8"), (30, -36, 21, "#ffffff"), (0, -58, 24, "#e84a6a"), (-22, -70, 18, "#ffffff"),
                           (24, -72, 18, "#ff7aa8"), (0, -30, 20, "#ffc2d6"), (-44, -54, 15, "#ffc2d6"), (44, -54, 15, "#e84a6a")):
        o.append(f'<circle cx="{fx}" cy="{fy}" r="{r}" fill="{c}" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{fx-r*0.45:.0f} {fy:.0f} a{r*0.45:.0f} {r*0.45:.0f} 0 1 1 {r*0.5:.0f} {r*0.35:.0f}" fill="none" stroke="{OL}" stroke-width="3" opacity="0.55"/>')
    o.append(f'<path d="M-16 0 h32 v12 h-32z" fill="#ff9ab8" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M0 6 L-22 -6 L-24 18Z M0 6 L22 -6 L24 18Z" fill="#ff9ab8" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<path d="M-4 12 L-14 40 M4 12 L14 40" stroke="#ff9ab8" stroke-width="7" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def petal(x, y, rot, c="#ff9ab8", s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<path d="M0 -12 Q 12 0 0 12 Q -12 0 0 -12Z" fill="{c}" stroke="{OL}" stroke-width="2.5"/></g>')


def heart(x, y, s=1.0, op=1.0, c="#ff4a6e"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}"><path d="M0 22 C -34 0 -28 -26 -12 -26 C -4 -26 0 -18 0 -14 C 0 -18 4 -26 12 -26 C 28 -26 34 0 0 22Z" fill="{c}" stroke="{OL}" stroke-width="5"/>'
            '<ellipse cx="-12" cy="-14" rx="6" ry="4" fill="#fff" opacity="0.6"/></g>')


def cake(t):
    """table + 3-tier cake; topper knocked off when the bouquet lands; dent after the face plant."""
    o = []
    x = CAKE_X
    # table with cloth
    o.append(f'<path d="M{x-150} {TABLE_TOP} H{x+150} L{x+160} {FLOOR-2} H{x-160}Z" fill="url(#cloth)" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M{x-150} {TABLE_TOP+30} q37 26 75 0 q37 26 75 0 q37 26 75 0 q37 26 75 0" fill="none" stroke="#d8b8e0" stroke-width="6"/>'
             f'<path d="M{x-90} {TABLE_TOP+60} L{x-96} {FLOOR-6} M{x} {TABLE_TOP+64} V{FLOOR-6} M{x+90} {TABLE_TOP+60} L{x+96} {FLOOR-6}" stroke="#e0cce6" stroke-width="5"/>'
             f'<rect x="{x-160}" y="{TABLE_TOP-10}" width="320" height="16" rx="6" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    # cake stand
    o.append(f'<path d="M{x-24} {TABLE_TOP-10} h48 l-10 -16 h-28z" fill="url(#brass)" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{x-128}" y="{TABLE_TOP-36}" width="256" height="12" rx="6" fill="url(#brass)" stroke="{OL}" stroke-width="5"/>')
    tiers = [(116, 1488, 92, "#fff8f0"), (84, 1410, 78, "#fffaf4"), (56, 1346, 64, "#ffffff")]
    for k, (hw, ty, h, c) in enumerate(tiers):
        o.append(f'<rect x="{x-hw}" y="{ty}" width="{2*hw}" height="{h}" rx="12" fill="{c}" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="{x-hw}" y="{ty+h-18}" width="{2*hw}" height="10" fill="#ff9ab8" opacity="0.85"/>')
        n = 5 + 2 * (2 - k)
        dr = []
        for j in range(n + 1):
            xx = x - hw + j * 2 * hw / n
            dr.append(f'{"M" if j == 0 else "L"}{xx:.0f} {ty+4}')
            if j < n:
                xm = xx + hw / n
                dr.append(f'Q {xm:.0f} {ty+28} {xx + 2*hw/n:.0f} {ty+4}')
        o.append(f'<path d="{" ".join(dr)}" fill="none" stroke="#f2c8da" stroke-width="7" stroke-linecap="round"/>')
        for j in range(n):
            xx = x - hw + (j + 0.5) * 2 * hw / n
            o.append(f'<circle cx="{xx:.0f}" cy="{ty+h-13}" r="5" fill="#fff" stroke="#e87aa0" stroke-width="2"/>')
    o.append(f'<ellipse cx="{x-50}" cy="1356" rx="14" ry="5" fill="#fff" opacity="0.8"/>')
    # dent from Grumpo's face (right side of middle/bottom tiers)
    if t >= T_SPLAT:
        o.append(f'<path d="M{x+120} 1470 Q {x+40} 1460 {x+36} 1520 Q {x+40} 1580 {x+120} 1572Z" fill="#f4d6e2" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{x+110} 1482 Q {x+56} 1486 {x+54} 1520" fill="none" stroke="#d8a2b8" stroke-width="5"/>'
                 f'<circle cx="{x+70}" cy="1540" r="5" fill="#9466e0" opacity="0.8"/>')
        for k in range(5):
            o.append(f'<circle cx="{x+128+(k%2)*10}" cy="{1480+k*18}" r="{9-k}" fill="#fffaf4" stroke="{OL}" stroke-width="3"/>')
    # topper (two little hearts on a pick) – knocked away when the bouquet lands
    if t < T_BCAKE:
        o.append(f'<path d="M{x} 1346 V1296" stroke="{OL}" stroke-width="6"/>'
                 + heart(x - 14, 1290, 0.7, 1.0, "#ff4a6e") + heart(x + 16, 1284, 0.62, 1.0, "#ff9ab8"))
    else:
        q = seg(t, T_BCAKE, T_BCAKE + 0.9)
        if q < 1:
            tx = x - 30 - 260 * q
            ty = 1300 - 420 * q + 900 * q * q
            o.append(f'<g transform="translate({tx:.0f} {ty:.0f}) rotate({-720*q:.0f})"><path d="M0 0 V50" stroke="{OL}" stroke-width="6"/>'
                     + heart(-14, -6, 0.7, 1.0, "#ff4a6e") + heart(16, -12, 0.62, 1.0, "#ff9ab8") + '</g>')
    return "".join(o)


def bulb_pts():
    """5 candle bulbs on the ring, local coords (x on ellipse, depth for ordering)."""
    pts = []
    for k in range(5):
        a = math.radians(k * 72 + 54)
        pts.append((150 * math.cos(a), 34 * math.sin(a), math.sin(a)))
    return pts


def chandelier_body(lit=1.0, part="all", t=0.0, flick_out=False):
    """local coords, ring centre at origin. part: back | front | all"""
    o = []
    pts = bulb_pts()
    if part in ("back", "all"):
        # back half of ring
        o.append(f'<path d="M-150 0 A150 34 0 0 1 150 0" fill="none" stroke="{OL}" stroke-width="22"/>'
                 f'<path d="M-150 0 A150 34 0 0 1 150 0" fill="none" stroke="url(#brass)" stroke-width="12"/>')
    for (bx, by, dep) in pts:
        if (dep < 0 and part in ("back", "all")) or (dep >= 0 and part in ("front", "all")):
            o.append(candle(bx, by, lit, t, flick_out and bx > 50 and dep >= 0))
    if part in ("front", "all"):
        o.append(f'<path d="M-150 0 A150 34 0 0 0 150 0" fill="none" stroke="{OL}" stroke-width="24"/>'
                 f'<path d="M-150 0 A150 34 0 0 0 150 0" fill="none" stroke="url(#brass)" stroke-width="13"/>'
                 f'<path d="M-120 18 A150 34 0 0 0 -40 32" fill="none" stroke="#fff6c0" stroke-width="4" opacity="0.8"/>')
        # crystal drops on the front
        for k in range(9):
            a = math.radians(20 + k * 17.5)
            dx, dy = 150 * math.cos(a), 34 * math.sin(a)
            sw = 4 * math.sin(t * 6 + k)
            o.append(f'<path d="M{dx:.0f} {dy+8:.0f} l{sw*0.3:.1f} 18" stroke="{OL}" stroke-width="2"/>'
                     f'<path d="M{dx+sw*0.3:.0f} {dy+24:.0f} l8 12 l-8 14 l-8 -14z" fill="#d8f4ff" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def candle(x, y, lit, t, out=False):
    o = [f'<rect x="{x-9:.0f}" y="{y-56:.0f}" width="18" height="54" rx="4" fill="#fff8ea" stroke="{OL}" stroke-width="4"/>'
         f'<path d="M{x-16:.0f} {y-4:.0f} h32 l-6 -10 h-20z" fill="url(#brass)" stroke="{OL}" stroke-width="3"/>']
    if lit > 0 and not out:
        fl = 1 + 0.12 * math.sin(t * 30 + x)
        o.append(f'<circle cx="{x:.0f}" cy="{y-74:.0f}" r="34" fill="url(#lamp)" opacity="{lit:.2f}"/>'
                 f'<g transform="translate({x:.0f} {y-58:.0f}) scale(1 {fl:.2f})" opacity="{lit:.2f}"><path d="M0 -30 Q 12 -8 0 0 Q -12 -8 0 -30Z" fill="#ffc23a" stroke="#c46a0a" stroke-width="3"/><path d="M0 -16 Q 5 -6 0 -2 Q -5 -6 0 -16Z" fill="#fff6c0"/></g>')
    return "".join(o)


def chain_svg(x0, y0, x1, y1, stretch=0.0):
    """chain of links from (x0,y0) to (x1,y1)."""
    o = []
    L = math.hypot(x1 - x0, y1 - y0)
    n = max(2, int(L / 30))
    ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    for k in range(n):
        q = (k + 0.5) / n
        cx, cy = lerp(x0, x1, q), lerp(y0, y1, q)
        ry = 9 + 5 * stretch
        rx = 16 + 10 * stretch
        if k % 2 == 0:
            o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{OL}" stroke-width="9" transform="rotate({ang:.1f} {cx:.1f} {cy:.1f})"/>'
                     f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="url(#brass)" stroke-width="4.5" transform="rotate({ang:.1f} {cx:.1f} {cy:.1f})"/>')
        else:
            o.append(f'<line x1="{cx - (rx-2)*math.cos(math.radians(ang)):.1f}" y1="{cy - (rx-2)*math.sin(math.radians(ang)):.1f}" x2="{cx + (rx-2)*math.cos(math.radians(ang)):.1f}" y2="{cy + (rx-2)*math.sin(math.radians(ang)):.1f}" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
                     f'<line x1="{cx - (rx-2)*math.cos(math.radians(ang)):.1f}" y1="{cy - (rx-2)*math.sin(math.radians(ang)):.1f}" x2="{cx + (rx-2)*math.cos(math.radians(ang)):.1f}" y2="{cy + (rx-2)*math.sin(math.radians(ang)):.1f}" stroke="#ffe08a" stroke-width="4" stroke-linecap="round"/>')
    return "".join(o)


def chandelier_upper():
    """hub + arms, local coords above the ring."""
    o = []
    for ax in (-150, -60, 60, 150):
        o.append(f'<path d="M0 -112 Q {ax*0.7:.0f} -90 {ax} -4" fill="none" stroke="{OL}" stroke-width="13"/>'
                 f'<path d="M0 -112 Q {ax*0.7:.0f} -90 {ax} -4" fill="none" stroke="url(#brass)" stroke-width="6"/>')
    o.append(f'<path d="M-14 -150 h28 l10 34 l-10 30 h-28 l-10 -30z" fill="url(#brass)" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="0" cy="-74" r="12" fill="url(#brass)" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M0 -62 V40" stroke="{OL}" stroke-width="12"/><path d="M0 -62 V40" stroke="url(#brass)" stroke-width="6"/>'
             f'<path d="M-12 40 h24 l-12 22z" fill="url(#brass)" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def chandelier(t, part):
    """full hanging chandelier (pivoted) in world coords; part back|front."""
    if t >= T_SNAP:
        return ""
    a = phi(t)
    L = L0 + ext(t)
    st = cl(ext(t) / 46)
    tr = f'translate({PX} {PY}) rotate({-a:.2f}) translate(0 {L:.1f})'
    o = []
    if part == "back":
        o.append(f'<g transform="translate({PX} {PY}) rotate({-a:.2f})">' + chain_svg(0, -400, 0, L - 150, st) + '</g>')
        o.append(f'<g transform="{tr}">' + chandelier_upper() + chandelier_body(1.0, "back", t) + '</g>')
    else:
        o.append(f'<g transform="{tr}">' + chandelier_body(1.0, "front", t) + '</g>')
    return "".join(o)


def fallen_chandelier(t, part):
    """after the snap: ring falls, ends around Grumpo on the floor."""
    if t < T_SNAP:
        return ""
    x, y, tilt = ring_fall(t)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({tilt:.2f})">']
    lit = 1.0 if t < T_RING else (0.55 + 0.45 * abs(math.sin(t * 23)) if t < T_RING + 0.6 else 1.0)
    out = t >= T_BULB
    if part == "back":
        if t < T_RING + 0.05:
            o.append(chandelier_upper())
            o.append(chain_svg(0, -150, 0, -150 - 140 * (1 - seg(t, T_SNAP, T_RING)), 0.0))
        o.append(chandelier_body(lit, "back", t))
    else:
        o.append(chandelier_body(lit, "front", t, out))
    o.append('</g>')
    # hub + arms lie on the floor next to Grumpo after the crash
    if part == "back" and t >= T_RING + 0.05:
        o.append(f'<g transform="translate({x - 250:.0f} {FLOOR - 26}) rotate(-78)">' + chandelier_upper() + '</g>')
    return "".join(o)


# ---------------------------------------------------------------- characters
def frosting(x, y, s, rot, mode, sx=1.0, sy=1.0):
    """frosting on Grumpo after the cake face plant.
    full: a blob over the whole face (stuck in the cake / before wiping); cap: a frosting cap with drips + cherry."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    if mode == "full":
        d = ("M-96 -20 Q -104 -70 -60 -78 Q -34 -104 0 -88 Q 44 -106 70 -76 Q 104 -62 96 -16 Q 110 18 92 52 Q 100 86 66 90 "
             "Q 34 106 0 94 Q -34 108 -66 88 Q -100 82 -90 48 Q -108 12 -96 -20Z")
        o.append(f'<path d="{d}" fill="#fffaf4" stroke="#e8b8cc" stroke-width="6"/>')
        o.append('<path d="M-64 -50 q18 -12 36 -4 M34 -60 q20 -6 32 8" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>')
        spr = ((-60, -30, "#ff6fa8"), (26, -56, "#6fd0ff"), (60, -20, "#ffd23a"), (-16, 60, "#7be08a"), (50, 62, "#ff6fa8"), (-52, 66, "#6fd0ff"))
    else:
        d = ("M-118 -46 Q -112 -122 -40 -130 Q 0 -140 40 -130 Q 112 -122 118 -46 "
             "Q 112 -24 104 -30 Q 102 10 90 6 Q 84 -20 72 -22 Q 66 -6 56 -10 Q 46 -40 20 -38 Q 6 -26 -8 -36 "
             "Q -30 -44 -46 -30 Q -52 6 -66 2 Q -72 -24 -84 -26 Q -90 30 -102 28 Q -108 -12 -118 -46Z")
        o.append(f'<path d="{d}" fill="#fffaf4" stroke="#e8b8cc" stroke-width="6"/>')
        o.append('<path d="M-84 -100 q30 -18 60 -12 M30 -116 q30 -2 50 16" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>')
        o.append('<ellipse cx="74" cy="60" rx="18" ry="12" fill="#fffaf4" stroke="#e8b8cc" stroke-width="4"/>')
        spr = ((-70, -96, "#ff6fa8"), (20, -112, "#6fd0ff"), (70, -84, "#ffd23a"), (-30, -114, "#7be08a"), (-90, -56, "#6fd0ff"), (90, -56, "#ff6fa8"))
    for (sx_, sy_, c) in spr:
        o.append(f'<rect x="{sx_}" y="{sy_}" width="14" height="5" rx="2.5" fill="{c}" transform="rotate({sx_*3} {sx_} {sy_})"/>')
    top = -96 if mode == "full" else -136
    o.append(f'<path d="M6 {top-8} q10 -26 30 -30" stroke="#3a7a2a" stroke-width="5" fill="none"/>'
             f'<circle cx="4" cy="{top}" r="18" fill="#e8243a" stroke="{OL}" stroke-width="5"/><ellipse cx="-2" cy="{top-8}" rx="6" ry="4" fill="#fff" opacity="0.6"/>')
    o.append('</g>')
    return "".join(o)


def g_state(t):
    st = {"x": 330.0, "y": GY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "face": "glare", "look": (0.6, -1), "hands": None, "frost": 0, "holes": False}
    x, y = 330.0, GY
    # ---- 0: elbowing, crouch, jump, collide, bounce back
    if t < T_JUMP:
        k = t
        x = 330 + 14 * bump(t, 0.12, 0.36) + 10 * bump(t, 0.4, 0.62)
        st["rot"] = 8 * bump(t, 0.12, 0.36) + 6 * bump(t, 0.4, 0.62)
        st["face"], st["look"] = "glare", (-0.4 + 1.6 * seg(t, 0, 0.7), -1)
        if t > 0.52:
            a, b = 1.12, 0.84
            p = bump(t, 0.52, T_JUMP + 0.05)
            st["sx"], st["sy"] = lerp(1, a, p), lerp(1, b, p)
        st["hands"] = [(x - 110, y + 50), (x + 100 + 30 * bump(t, 0.12, 0.36), y - 10)]
    elif t < T_COL:
        p = seg(t, T_JUMP, T_COL)
        x = lerp(330, 446, p)
        y = lerp(GY, 1480, eout(p))
        st["rot"] = 14 * p
        st["face"], st["look"] = "glare", (0.6, -1)
        st["sx"], st["sy"] = 0.94, 1.08
        st["hands"] = [(x - 60, y - 150), (x + 70, y - 150)]
    elif t < T_GL:
        p = seg(t, T_COL, T_GL)
        x = lerp(446, 380, p)
        y = lerp(1480, GY, p * p) - 4 * 30 * p * (1 - p)
        st["rot"] = lerp(-18, 0, p)
        st["face"] = "pain"
        st["hands"] = [(x - 120, y - 60), (x + 110, y - 80)]
    elif t < T_SH0:
        x = 380
        a, b = squash(t, T_GL, 0.3, 0.2)
        st["sx"], st["sy"] = a, b
        if t < T_LOOK:
            st["face"] = "dizzy"
            st["rot"] = 6 * math.sin(t * 18) * (1 - seg(t, T_GL, T_LOOK))
        elif t < T_BOLT0:
            st["face"], st["look"] = "yelp", (1, -1)
        else:
            st["face"], st["look"] = "glare", (1, 0)
        st["hands"] = [(x - 110, y + 50), (x + 110, y + 50)]
    # ---- 1: hop twice under the bouquet, then springboard for Nibbo
    elif t < T_SPR:
        x = kv(t, [(T_SH0, 380), (T_SH1, 600)])
        h = hop(t, *T_H1, 110) + hop(t, *T_H2, 140)
        y = GY - h
        st["face"], st["look"] = "glare", (0.5, -1)
        if T_H1[0] <= t < T_H2[1]:
            st["face"] = "push" if h > 60 else "glare"
            st["hands"] = [(x - 100, y + 40), (x + 70, y - GR - 90 - 40 * (h / 140))]
            for (a0, a1) in (T_H1, T_H2):
                if a1 <= t < a1 + 0.2:
                    aa, bb = squash(t, a1, 0.2, 0.18)
                    st["sx"], st["sy"] = aa, bb
        else:
            st["hands"] = [(x - 110, y + 40), (x + 110, y + 40)]
        if t >= T_H2[1] + 0.05:
            st["face"], st["look"] = "flat", (1, -0.3)
    elif t < T_GDASH0:
        x = 600
        # flattened by Nibbo's springboard, pops back
        p = seg(t, T_SPR, T_SPR + 0.5)
        if t < T_SPR + 0.5:
            st["sx"] = 1 + 0.42 * math.sin(math.pi * p) * math.exp(-p * 1.2)
            st["sy"] = 1 - 0.45 * math.sin(math.pi * p) * math.exp(-p * 1.2)
            st["face"] = "squash"
        else:
            st["face"], st["look"] = ("yelp", (0, -1)) if t < T_BREL else ("yelp", (-1, -1))
            if t >= T_BREL + 0.25:
                st["face"], st["look"] = "glare", (-1, -0.6)
        st["hands"] = [(x - 120 * st["sx"], y + 40), (x + 120 * st["sx"], y + 40)]
    # ---- 2: dash to the cake, hop-grab the bouquet, sniff it smugly
    elif t < T_SN:
        x = kv(t, [(T_GDASH0, 600), (T_GDASH1, 330)])
        y = GY - hop(t, T_GHOP0, T_GHOP1, 150)
        st["rot"] = -10 * bump(t, T_GDASH0, T_GDASH1)
        st["face"], st["look"] = "glare", (-1, -0.6)
        if t < T_GHOP0:
            k = t - T_GDASH0
            st["hands"] = [(x - 120, y + 30 + 30 * math.sin(k * 18)), (x + 120, y + 30 - 30 * math.sin(k * 18))]
        elif t < T_GGRAB:
            p = eio(seg(t, T_GHOP0, T_GGRAB))
            st["hands"] = [(lerp(x - 100, CAKE_X + 8, p), lerp(y + 20, CAKE_TOP + 4, p)), (x + 110, y + 30)]
            st["face"], st["look"] = "push", (-1, -1)
        else:
            hx, hy = g_bq_hand(t)
            st["hands"] = [(hx, hy), (x + 110, y + 40)]
            st["face"], st["look"] = "smug", (-0.8, -1)
            if T_SNIFF0 <= t < T_SNIFF1:
                st["face"] = "bliss"
            if t >= T_SNIFF1:
                st["face"], st["look"] = "smug", (0.8, -0.6)
            if t >= T_SN - 0.22:
                st["face"], st["look"] = "yelp", (0.4, -1)
        if T_GHOP1 <= t < T_GHOP1 + 0.25:
            aa, bb = squash(t, T_GHOP1, 0.25, 0.15)
            st["sx"], st["sy"] = aa, bb
    # ---- 3: yanked -> pirouette -> face plant into the cake -> frosting face
    elif t < T_WALK0:
        if t < T_TIP0:
            p = seg(t, T_SN, T_TIP0)
            x = 330 - 10 * p
            st["rot"] = -360 * eout(p)
            st["face"] = "yelp"
            st["hands"] = [(x - 120, y - 40), (x + 120, y - 40)]
        elif t < T_SPLAT:
            p = eio(seg(t, T_TIP0, T_SPLAT))
            x = lerp(320, 300, p)
            y = GY - 30 * p
            st["rot"] = -62 * p
            st["face"] = "yelp"
            st["hands"] = [(x + 60, y - 120), (x + 140, y - 20)]
        elif t < T_PULL:
            k = t - T_SPLAT
            x = 300 + 4 * math.sin(k * 30)
            y = GY - 30
            st["rot"] = -62 + 4 * math.sin(k * 26)
            st["face"] = "blind"
            st["frost"] = 1 if k > 0.04 else 0
            st["sx"], st["sy"] = 1.0 + 0.04 * math.sin(k * 30), 1.0
            st["hands"] = [(x + 40, y - 150 + 20 * math.sin(k * 20)), (x + 150, y - 10 - 20 * math.sin(k * 20))]
        else:
            p = seg(t, T_PULL, T_PULL + 0.3)
            x = lerp(300, 350, eout(p))
            y = GY - 30 * (1 - p)
            st["rot"] = lerp(-62, 0, eback(p) if p < 1 else 1) if p < 1 else 6 * math.sin((t - T_PULL) * 12) * math.exp(-(t - T_PULL) * 4)
            st["frost"] = 1
            st["holes"] = t >= T_WIPE
            st["face"] = "glare" if t >= T_WIPE else "blind"
            st["look"] = (0.8, -1)
            if T_WIPE0 <= t < T_WIPE + 0.1:
                k = t - T_WIPE0
                st["hands"] = [(x - 50 + 30 * math.sin(k * 30), y - 10), (x + 50 - 30 * math.sin(k * 30), y - 10)]
            else:
                st["hands"] = [(x - 110, y + 50), (x + 110, y + 50)]
    # ---- 4: walk under the swing, track it, jump and grab Nibbo
    elif t < T_CATCH:
        x = kv(t, [(T_WALK0, 350), (T_WALK1, 560)])
        st["frost"], st["holes"] = 1, True
        nx = n_state(t)["x"]
        st["face"] = "track"
        st["look"] = (cl((nx - x) / 240, -1, 1), -0.9)
        st["rot"] = 7 * cl((nx - x) / 240, -1, 1) if t > T_WALK1 else 0
        if t < T_WALK1:
            k = t - T_WALK0
            y = GY - 10 * abs(math.sin(k * 11))
            st["hands"] = [(x - 115, y + 40 + 14 * math.sin(k * 11)), (x + 115, y + 40 - 14 * math.sin(k * 11))]
        elif t < T_GJ0:
            st["hands"] = [(x - 110, y + 50), (x + 110, y + 50)]
            if t > T_TRACK1:
                p = bump(t, T_TRACK1, T_GJ0 + 0.05)
                st["sx"], st["sy"] = 1 + 0.1 * p, 1 - 0.12 * p
        else:
            p = eout(seg(t, T_GJ0, T_CATCH))
            nx, ny = n_center(T_CATCH)
            y = lerp(GY, ny + 200, p)
            x = lerp(560, nx, p)
            st["face"] = "push"
            st["hands"] = [(x - 90, y - 150), (x + 90, y - 150)]
    # ---- 5: hanging under Nibbo, chain stretches and snaps, crash
    elif t < T_GLAND:
        nx, ny = n_center(t)
        x, y = nx, ny + 200
        st["rot"] = -phi(t) * 0.8
        st["frost"], st["holes"] = 1, True
        st["face"] = "brace" if t < T_CATCH + 0.6 else "scared"
        if t >= T_SNAP:
            st["face"] = "yelp"
        st["hands"] = [(x - 80, y - 150), (x + 80, y - 150)]
        if t >= T_SNAP:
            st["hands"] = [(x - 130, y - 110), (x + 130, y - 110)]
    else:
        x = 560
        k = t - T_GLAND
        st["frost"], st["holes"] = 1, True
        if t < T_GLAND + 0.6:
            st["sx"] = 1 + 0.34 * math.sin(math.pi * cl(k / 0.6)) * math.exp(-k * 2)
            st["sy"] = 1 - 0.36 * math.sin(math.pi * cl(k / 0.6)) * math.exp(-k * 2)
        if t < T_RING + 0.7:
            st["face"] = "squash" if t < T_RING + 0.1 else "dizzy"
        elif t < T_BCATCH - 0.3:
            st["face"], st["look"] = "flat", (1, -0.2)
        elif t < T_BCATCH + 0.5:
            st["face"], st["look"] = "yelp", (1, -0.6)
        elif t < T_LICK0:
            st["face"], st["look"] = "flat", (1, 0)
        elif t < T_LICK1:
            st["face"] = "lick"
        else:
            st["face"], st["look"] = "flat", (0, -1)
        st["hands"] = [(x - 120 * st["sx"], y + 40), (x + 120 * st["sx"], y + 40)]
        if T_BULB <= t < T_BULB + 0.4:
            st["face"] = "shock"
    st["x"], st["y"] = x, y
    # keep feet on the floor when squashed
    if y >= GY - 0.5:
        st["y"] = GY + GR * (1 - st["sy"])
    return st


def n_center(t):
    """Nibbo centre while hanging from the ring."""
    a = math.radians(phi(t))
    L = L0 + ext(t) + NH
    return PX + L * math.sin(a), PY + L * math.cos(a)


def n_state(t):
    st = {"x": 790.0, "y": NY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "face": "angry", "look": (-0.6, -1), "hands": None}
    x, y = 790.0, NY
    if t < T_JUMP:
        x = 790 - 12 * bump(t, 0.12, 0.36) - 14 * bump(t, 0.4, 0.62)
        st["rot"] = -8 * bump(t, 0.12, 0.36) - 8 * bump(t, 0.4, 0.62)
        st["face"], st["look"] = "angry", (-0.2 - 0.6 * seg(t, 0, 0.7), -1)
        if t > 0.52:
            p = bump(t, 0.52, T_JUMP + 0.05)
            st["sx"], st["sy"] = 1 + 0.14 * p, 1 - 0.18 * p
        st["hands"] = [(x - 95 - 26 * bump(t, 0.4, 0.62), y - 10), (x + 90, y + 40)]
    elif t < T_COL:
        p = seg(t, T_JUMP, T_COL)
        x = lerp(790, 678, p)
        y = lerp(NY, 1480, eout(p))
        st["rot"] = -14 * p
        st["face"], st["look"] = "reach", (-0.6, -1)
        st["hands"] = [(x - 60, y - 140), (x + 50, y - 140)]
    elif t < T_NL:
        p = seg(t, T_COL, T_NL)
        x = lerp(678, 760, p)
        y = lerp(1480, NY, p * p) - 4 * 40 * p * (1 - p)
        st["rot"] = lerp(22, 0, p)
        st["face"] = "pain"
        st["hands"] = [(x - 100, y - 70), (x + 100, y - 60)]
    elif t < T_NRUN:
        x = 760
        a, b = squash(t, T_NL, 0.3, 0.22)
        st["sx"], st["sy"] = a, b
        if t < T_LOOK:
            st["face"] = "dizzy"
        elif t < T_BOLT0:
            st["face"], st["look"] = "wow", (-1, -1)
        elif t < T_BOLT1:
            st["face"], st["look"] = "angry", (-1, 0)
        else:
            st["face"], st["look"] = "sly", (-1, -0.5)
            if t > T_H1[0]:
                st["face"], st["look"] = "sly", (-0.7, -1)
        st["hands"] = [(x - 90, y + 40), (x + 90, y + 40)]
    elif t < T_SPR:
        if t < T_NHOP0:
            x = kv(t, [(T_NRUN, 760), (T_NHOP0, 700)])
            st["rot"] = -10
            st["face"], st["look"] = "sly", (-1, -0.6)
            k = t - T_NRUN
            st["hands"] = [(x - 95, y + 20 + 25 * math.sin(k * 20)), (x + 95, y + 20 - 25 * math.sin(k * 20))]
        else:
            p = seg(t, T_NHOP0, T_SPR)
            gx = 600
            x = lerp(700, gx, p)
            ytop = GY - GR - NR + 10
            y = lerp(NY, ytop, p) - 4 * 110 * p * (1 - p)
            st["rot"] = -20 * p
            st["face"] = "giggle"
            st["hands"] = [(x - 90, y - 60), (x + 90, y - 60)]
    elif t < T_GRAB:
        # springboard up past the ring, then grab it on the way down
        gx = 600
        ytop = GY - GR - NR + 10
        rx, ry = n_center(T_GRAB)
        if t < T_SPR + 0.08:
            x, y = gx, ytop + 40 * bump(t, T_SPR, T_SPR + 0.16)
            st["sx"], st["sy"] = 1.2, 0.78
            st["face"] = "giggle"
        elif t < T_NAPEX:
            p = eout(seg(t, T_SPR + 0.08, T_NAPEX))
            x = lerp(gx, 575, p)
            y = lerp(ytop, 1150, p)
            st["sx"], st["sy"] = 0.9, 1.12
            st["face"], st["look"] = "laugh", (0, -1)
        else:
            p = ein(seg(t, T_NAPEX, T_GRAB))
            x = lerp(575, rx, p)
            y = lerp(1150, ry, p)
            st["face"], st["look"] = "reach", (0, 1)
        st["hands"] = [(x - 70, y - 100), (x + 70, y - 100)]
    elif t < T_SNAP:
        # hanging from the ring
        x, y = n_center(t)
        st["rot"] = -phi(t)
        g0 = ring_local(t, -42, 26)
        g1 = ring_local(t, 42, 26)
        hands = [g0, g1]
        if t < T_BREL:
            st["face"], st["look"] = "giggle", (0, 0)
            if t > T_GRAB + 0.3:
                st["face"], st["look"] = "sly", (1, -1)
        elif t < T_SN - 0.6:
            st["face"], st["look"] = ("gape", (-1, 0.6)) if t < T_BREL + 0.9 else ("angry", (-1, 0.6))
        elif t < T_SN:
            st["face"], st["look"] = "sly", (-1, 0.8)
            hands = [g0, (x - 70 + 20 * seg(t, T_SN - 0.6, T_SN), y + 110)]
        else:
            hx, hy = n_bq_hand(t)
            hands = [g0, (hx, hy)]
            ph = (phi(t) / 30)
            st["face"] = "tongue" if abs(ph) > 0.5 else "giggle"
            st["look"] = (-1 if ph < 0 else 1, 0.6)
            if t > T_TRACK1:
                st["face"] = "giggle"
            if t >= T_CATCH:
                st["face"] = "squeezed"
            if t >= T_CATCH + 0.5:
                st["face"] = "gape"
        st["hands"] = hands
    elif t < T_NLAUNCH:
        p = seg(t, T_SNAP, T_NLAUNCH)
        x0, y0 = n_center(T_SNAP)
        x = 560
        y = min(y0 + 0.5 * 5200 * (t - T_SNAP) ** 2, GY - GR * 0.64 - NR + 10)
        st["face"] = "gape"
        st["sx"], st["sy"] = (1.25, 0.75) if t > T_GLAND + 0.05 else (0.92, 1.1)
        st["hands"] = [(x - 100, y - 90), (x + 100, y - 100)]
    elif t < T_NLAND2:
        p = seg(t, T_NLAUNCH, T_NLAND2)
        y0 = GY - GR * 0.64 - NR + 10
        x = lerp(560, 800, p)
        y = lerp(y0, NY, p) - 4 * 240 * p * (1 - p) - 0 * p
        st["rot"] = 360 * eout(p)
        st["face"] = "spinny"
        st["hands"] = [(x - 100, y - 30), (x + 100, y - 30)]
    else:
        x = 800
        a, b = squash(t, T_NLAND2, 0.3, 0.24)
        st["sx"], st["sy"] = a, b
        if t < T_NLOOK:
            st["face"] = "dizzy"
            st["rot"] = 8 * math.sin(t * 16) * (1 - seg(t, T_NLAND2, T_NLOOK))
            st["hands"] = [(x - 90, y + 40), (x + 90, y + 40)]
        elif t < T_BCATCH:
            st["face"], st["look"] = "wow", (-0.4, -1)
            p = eout(seg(t, T_NLOOK, T_NLOOK + 0.3))
            st["hands"] = [(x - lerp(90, 70, p), lerp(y + 40, y - 150, p)), (x + lerp(90, 70, p), lerp(y + 40, y - 150, p))]
        else:
            k = t - T_BCATCH
            hop_ = hop(t, T_BCATCH + 0.05, T_BCATCH + 0.35, 40)
            y = NY - hop_
            st["face"] = "love" if t < T_WINK else "wink"
            st["look"] = (1, 0)
            st["rot"] = 7 * math.sin(k * 6) if t < T_WINK else 4
            st["hands"] = [(x + 20, y + 50), (x + 86, y + 20)]
    st["x"], st["y"] = x, y
    if y >= NY - 0.5:
        st["y"] = NY + NR * (1 - st["sy"])
    return st


def g_bq_hand(t):
    """Grumpo's raised hand holding the bouquet (T_GGRAB..T_SN); at T_SN it meets Nibbo's hand."""
    x = 330
    y = GY - hop(t, T_GHOP0, T_GHOP1, 150)
    tgt = n_bq_hand(T_SN)
    if t < T_SNIFF0:
        p = eio(seg(t, T_GGRAB, T_GHOP1))
        return lerp(CAKE_X + 8, x - 80, p), lerp(CAKE_TOP + 4, y - 120, p)
    if t < T_SNIFF1:
        return x - 70, y - 20 + 6 * math.sin(t * 10)
    p = eio(seg(t, T_SNIFF1, T_SN - 0.05))
    return lerp(x - 70, tgt[0], p), lerp(y - 20, tgt[1], p)


def n_bq_hand(t):
    x, y = n_center(t)
    dx, dy = rv(-62, 104, -phi(t))
    return x + dx, y + dy


def bq_state(t):
    """(x, y, rot, s) of the bouquet, or None."""
    if t < T_COL + 0.04:
        p = seg(t, 0.0, T_COL + 0.04)
        x = lerp(235, 520, p)
        y = lerp(1235, 1372, p) - 4 * 170 * p * (1 - p)
        return x, y, -300 * (1 - p) + 20, 1.0
    if t < T_HOOK:
        hx, hy = ring_local(T_HOOK, 128, 34)
        p = seg(t, T_COL + 0.04, T_HOOK)
        x, y = arc_pt((520, 1372), (hx, hy), p, 190)
        return x, y, 360 * p, 1.0
    if t < T_BREL:
        hx, hy = ring_local(t, 128, 34)
        sw = 10 * math.sin((t - T_HOOK) * 7) * math.exp(-(t - T_HOOK) * 0.8)
        return hx, hy, -phi(t) + sw, 1.0
    if t < T_BCAKE:
        hx, hy = ring_local(T_BREL, 128, 34)
        p = seg(t, T_BREL, T_BCAKE)
        x, y = arc_pt((hx, hy), (CAKE_X + 6, CAKE_TOP), p, 130)
        return x, y, -phi(T_BREL) - 380 * p, 1.0
    if t < T_GGRAB:
        sq = 1 - 0.12 * bump(t, T_BCAKE, T_BCAKE + 0.2)
        return CAKE_X + 6, CAKE_TOP, -20 + 20 * seg(t, T_BCAKE, T_BCAKE + 0.3), sq
    if t < T_SN:
        hx, hy = g_bq_hand(t)
        rot = -10 if t < T_SNIFF0 else (40 if t < T_SNIFF1 else 0)
        return hx, hy - 8, rot, 1.0
    if t < T_NLAUNCH:
        hx, hy = n_bq_hand(min(t, T_SNAP))
        if t >= T_SNAP:
            hy += 0.5 * 5200 * (t - T_SNAP) ** 2
            hy = min(hy, 1560)
        return hx, hy - 8, -phi(min(t, T_SNAP)) - 10, 1.0
    if t < T_BCATCH:
        p = seg(t, T_NLAUNCH, T_BCATCH)
        x0, y0 = n_bq_hand(T_SNAP)
        y0 = 1560
        x, y = arc_pt((x0, y0), (868, NY + 6), p, 470)
        return x, y, 720 * p, 1.0
    k = t - T_BCATCH
    hop_ = hop(t, T_BCATCH + 0.05, T_BCATCH + 0.35, 40)
    rot = 7 * math.sin(k * 6) if t < T_WINK else 4
    return 868, NY + 6 - hop_, rot + 28, 1.0


def draw_g(ctx, g, t):
    s = GS
    o = grumpo(ctx, g["x"], g["y"], s, "none", 0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    if g["frost"] and g["holes"]:
        o += frosting(g["x"], g["y"], s, g["rot"], "cap", g["sx"], g["sy"])
    o += g_face5(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    if g["frost"] and not g["holes"]:
        o += frosting(g["x"], g["y"], s, g["rot"], "full", g["sx"], g["sy"])
    return o


def draw_n(ctx, n, t):
    r = NR
    return (nibbo(ctx, n["x"], n["y"], r, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
            + n_face5(n["x"], n["y"], r, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"]))


def char_svg(ctx, who, st, t, hands_on_top=True):
    if who == "g":
        hs = st["hands"] or []
        return arms_only(st["x"], st["y"], GR * min(st["sx"], st["sy"]), hs, INK, 12) + draw_g(ctx, st, t) + hands_only(hs, GFILL, 16)
    hs = st["hands"] or []
    return arms_only(st["x"], st["y"], NR * min(st["sx"], st["sy"]), hs, NS, 9) + draw_n(ctx, st, t) + hands_only(hs, NB, 13)


# ---------------------------------------------------------------- camera
CK = [(0.0, (560, 1400, 1.45)), (0.9, (560, 1395, 1.47)), (1.5, (560, 1390, 1.47)), (2.1, (565, 1395, 1.48)),
      (2.5, (575, 1440, 1.6)), (2.85, (580, 1400, 1.48)), (4.0, (580, 1395, 1.46)), (4.7, (560, 1375, 1.44)),
      (5.3, (500, 1385, 1.45)), (6.0, (340, 1405, 1.5)), (7.0, (340, 1405, 1.52)), (7.9, (370, 1395, 1.48)),
      (8.6, (350, 1410, 1.52)), (9.3, (330, 1430, 1.6)), (9.9, (340, 1440, 1.66)), (10.5, (460, 1405, 1.5)),
      (11.2, (560, 1390, 1.46)), (12.3, (560, 1380, 1.46)), (13.2, (560, 1385, 1.5)), (13.7, (600, 1405, 1.48)),
      (14.4, (660, 1405, 1.46)), (15.3, (690, 1415, 1.5)), (16.3, (690, 1430, 1.58)), (DUR, (690, 1440, 1.64))]
SHAKES = [(T_COL, 10, 0.3), (T_GL, 6, 0.2), (T_H1[1], 5, 0.15), (T_H2[1], 6, 0.2), (T_SPR, 7, 0.2), (T_BCAKE, 4, 0.15),
          (T_SPLAT, 10, 0.3), (T_CATCH, 5, 0.2), (T_SNAP, 8, 0.2), (T_GLAND, 12, 0.35), (T_RING, 16, 0.45), (T_NLAND2, 6, 0.2)]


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
    if T_CATCH + 0.2 <= t < T_SNAP:
        amp = max(amp, 2.5)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


rnd = random.Random(85)
CONF = [(rnd.uniform(-300, 1400), rnd.uniform(0, 1), rnd.uniform(0, 6.28), ("#ff9ab8", "#ffd23a", "#9ae0ff", "#ffffff", "#c8a8ff")[k % 5]) for k in range(26)]
DUST = [(rnd.uniform(-60, 60), rnd.uniform(0, 1), rnd.uniform(0.6, 1.2)) for _ in range(14)]
GLASS = [(rnd.uniform(-1, 1), rnd.uniform(-1, -0.3), rnd.uniform(0.7, 1.3)) for _ in range(12)]


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g = g_state(t)
    n = n_state(t)
    bq = bq_state(t)
    L = [wall(t)]
    L.append(flower_arch(930, t))
    for bx in (-120, 1240):
        L.append(back_table(bx))
    L.append(floor_layer(t))
    # slow confetti in the air
    for (cx0, ph, sp, c) in CONF:
        yy = 700 + ((t * 70 + ph * 1100) % 1100)
        xx = cx0 + 30 * math.sin(t * 1.5 + sp)
        L.append(f'<rect x="{xx:.0f}" y="{yy:.0f}" width="12" height="6" rx="2" fill="{c}" opacity="0.7" transform="rotate({(t*120+sp*60)%360:.0f} {xx:.0f} {yy:.0f})"/>')
    L.append(cake(t))
    # shadows
    L.append(shadow(g["x"], FLOOR - 4, 120 * cl(1 - (GY - g["y"]) / 500), 1.0))
    L.append(shadow(n["x"], FLOOR - 4, 100 * cl(1 - (NY - n["y"]) / 600), 1.0))
    # chandelier glow on the floor
    if t < T_SNAP:
        rx, ry = ring_center(t)
        L.append(f'<ellipse cx="{rx:.0f}" cy="{FLOOR-30}" rx="200" ry="22" fill="#ffe8b0" opacity="0.3"/>')
    # chandelier back + chain
    L.append(chandelier(t, "back"))
    L.append(fallen_chandelier(t, "back"))
    # bouquet behind characters when on the chandelier / cake
    bq_front = True
    FX = []
    # characters (Nibbo behind Grumpo while he is on Grumpo's head / hanging above)
    order = [("n", n), ("g", g)]
    for who, st in order:
        L.append(char_svg(ctx, who, st, t))
    L.append(chandelier(t, "front"))
    L.append(fallen_chandelier(t, "front"))
    if t < T_SNAP and t >= T_GRAB:
        # Nibbo's hands grip the front of the ring
        L.append(hands_only([ring_local(t, -42, 26), ring_local(t, 42, 26)] if t < T_SN - 0.6 else [ring_local(t, -42, 26)], NB, 13))
    if bq is not None:
        L.append(bouquet(bq[0], bq[1], bq[2], bq[3]))
        if T_GGRAB <= t < T_SN:
            hx, hy = g_bq_hand(t)
            L.append(hand(hx, hy, GFILL, 16))
        if T_SN <= t < T_NLAUNCH:
            hx, hy = n_bq_hand(min(t, T_SNAP))
            if t < T_SNAP:
                L.append(hand(hx, hy, NB, 13))
        if t >= T_BCATCH:
            L.append(hand(n["x"] + 20, n["y"] + 50, NB, 13) + hand(n["x"] + 86, n["y"] + 20, NB, 13))
    # ---- FX
    # petal trail behind the flying bouquet
    for k in range(8):
        tk = t - k * 0.07
        if 0 <= tk < T_COL + 0.04 or (T_BREL <= tk < T_BCAKE) or (T_NLAUNCH <= tk < T_BCATCH):
            b2 = bq_state(tk)
            if b2:
                fall = (t - tk) * 260
                FX.append(petal(b2[0] + 20 * math.sin(k * 2.1), b2[1] - 40 + fall, k * 50 + t * 200, ("#ff9ab8", "#ffffff", "#e84a6a")[k % 3], 1.0 - k * 0.08))
    FX.append(impact(564, 1420, seg(t, T_COL, T_COL + 0.28)))
    FX.append(burst_lines(564, 1420, seg(t, T_COL, T_COL + 0.35), 60, 160, 10, "#fff6a8", 8))
    if T_COL <= t < T_COL + 0.5:
        for k in range(8):
            q = seg(t, T_COL, T_COL + 0.5)
            a = math.radians(k * 45 + 20)
            FX.append(petal(530 + 160 * q * math.cos(a), 1380 + 160 * q * math.sin(a) + 200 * q * q, k * 70 + q * 400, ("#ff9ab8", "#ffffff", "#e84a6a")[k % 3]))
    # glints when the bouquet hooks / lands on cake / gets caught
    hx, hy = ring_local(T_HOOK, 128, 34)
    FX.append(glint(hx + 30, hy - 70, seg(t, T_HOOK, T_HOOK + 0.45), 1.1))
    FX.append(symbol(g["x"], g["y"] - GR - 70, "!", seg(t, T_LOOK, T_LOOK + 0.5), "#ff5a3a"))
    FX.append(symbol(n["x"], n["y"] - NR - 70, "!", seg(t, T_LOOK + 0.05, T_LOOK + 0.55), "#ff5a3a"))
    FX.append(bolt(g["x"] + 60, g["y"] - 10, n["x"] - 40, n["y"] - 10, seg(t, T_BOLT0, T_BOLT1), t))
    FX.append(impact(600, GY - GR + 20, seg(t, T_SPR, T_SPR + 0.25), "#ffffff"))
    FX.append(burst_lines(CAKE_X, CAKE_TOP - 30, seg(t, T_BCAKE, T_BCAKE + 0.35), 40, 120, 8, "#ffffff", 6))
    FX.append(symbol(g["x"], g["y"] - GR - 60, "!", seg(t, T_BREL + 0.1, T_BREL + 0.6), "#ff5a3a"))
    FX.append(symbol(n["x"] + 40, n["y"] - NR - 50, "?", seg(t, T_BREL + 0.15, T_BREL + 0.75), "#3a8aff"))
    if T_SNIFF0 <= t < T_SN - 0.2:
        for k in range(3):
            q = ((t - T_SNIFF0) * 0.9 + k / 3) % 1
            FX.append(heart(g["x"] - 60 + 40 * math.sin(q * 6 + k), g["y"] - GR - 30 - 160 * q, 0.7 + 0.3 * q, 1 - q))
    FX.append(speed_lines(n_center(t)[0] + 100, n_center(t)[1], 180 + 0, seg(t, T_SN - 0.5, T_SN) * (1 - seg(t, T_SN, T_SN + 0.2))) if T_SN - 0.5 < t < T_SN + 0.2 else "")
    FX.append(burst_lines(g_bq_hand(T_SN)[0], g_bq_hand(T_SN)[1], seg(t, T_SN, T_SN + 0.3), 30, 100, 8, "#ffffff", 6))
    # splat
    q = seg(t, T_SPLAT, T_SPLAT + 0.5)
    if 0 < q < 1:
        for k in range(10):
            a = math.radians(150 + k * 26)
            d = 40 + 170 * eout(q)
            FX.append(f'<circle cx="{250 + d*math.cos(a):.0f}" cy="{1520 + d*math.sin(a) + 160*q*q:.0f}" r="{13*(1-q)+5:.1f}" fill="#fffaf4" stroke="#e8b8cc" stroke-width="3"/>')
        FX.append(impact(250, 1520, q * 0.8 + 0.01, "#fffaf4"))
    if T_PULL <= t < T_PULL + 0.35:
        FX.append(burst_lines(g["x"], g["y"], seg(t, T_PULL, T_PULL + 0.35), 120, 200, 10, "#ffffff", 6))
    # stretch / creak: dust from the ceiling, sweat
    if T_CATCH + 0.25 <= t < T_SNAP + 0.6:
        for (dx, ph, sp) in DUST:
            q = ((t - T_CATCH) * sp + ph) % 1
            FX.append(f'<circle cx="{PX + dx:.0f}" cy="{1000 + 420*q:.0f}" r="{5+3*ph:.1f}" fill="#efe2cf" stroke="#b8a48a" stroke-width="2" opacity="{(1-q)*0.9:.2f}"/>')
        FX.append(sweat(g["x"] + 90, g["y"] - 60, ((t - T_CATCH) * 1.4) % 1, 1.0))
        FX.append(sweat(n["x"] - 70, n["y"] - 50, ((t - T_CATCH) * 1.6 + 0.4) % 1, 0.8))
    for tc in (12.75, 13.05, 13.25):
        FX.append(symbol(PX + 90, 1060, "!", seg(t, tc, tc + 0.25) if t < T_SNAP else 0, "#ff5a3a") if False else "")
    if T_SNAP <= t < T_SNAP + 0.3:
        FX.append(burst_lines(PX, 1080, seg(t, T_SNAP, T_SNAP + 0.3), 20, 90, 8, "#fff6a8", 6))
    # crash: glass bits + impact
    q = seg(t, T_RING, T_RING + 0.6)
    if 0 < q < 1:
        for (ux, uy, sp) in GLASS:
            FX.append(f'<path d="M{PX + ux*260*q*sp:.0f} {FLOOR - 40 + uy*300*q*sp + 500*q*q:.0f} l8 12 l-8 14 l-8 -14z" fill="#d8f4ff" stroke="{OL}" stroke-width="3" opacity="{1-q:.2f}"/>')
    FX.append(impact(PX, FLOOR - 40, seg(t, T_RING, T_RING + 0.3), "#fff6a8"))
    FX.append(impact(560, GY - GR * 0.64, seg(t, T_NLAUNCH - 0.05, T_NLAUNCH + 0.2), "#ffffff"))
    if T_RING + 0.1 <= t < T_RING + 0.9:
        FX.append(stars_ring(560, GY - GR - 40, t, 90))
    if T_NLAND2 <= t < T_NLOOK:
        FX.append(stars_ring(800, NY - NR - 30, t, 70))
    # catch: sparkle + hearts
    FX.append(glint(800, NY - 170, seg(t, T_BCATCH, T_BCATCH + 0.5), 1.4))
    FX.append(burst_lines(800, NY - 120, seg(t, T_BCATCH, T_BCATCH + 0.45), 60, 170, 12, "#fff6a8", 7))
    if t >= T_BCATCH + 0.1:
        for k in range(4):
            q = ((t - T_BCATCH) * 0.8 + k / 4) % 1
            FX.append(heart(800 + 90 * math.sin(q * 5 + k * 1.6), NY - 160 - 220 * q, 0.6 + 0.4 * q, 1 - q))
    if T_LICK1 - 0.1 <= t:
        FX.append(puff_lines(g["x"] - 10, g["y"] + 70, seg(t, T_LICK1, T_LICK1 + 0.35), 120))
    # last bulb pops out
    if t >= T_BULB:
        q = seg(t, T_BULB, T_BULB + 0.3)
        FX.append(burst_lines(PX + 88, FLOOR - 40 + 27 - 74, q, 10, 50, 6, "#fff6a8", 4))
        FX.append(f'<circle cx="{PX + 88}" cy="{FLOOR - 40 - 90 - 60*seg(t, T_BULB, DUR):.0f}" r="{10+14*seg(t, T_BULB, DUR):.0f}" fill="#d8d0d8" stroke="#9a909a" stroke-width="3" opacity="{0.8*(1-seg(t, T_BULB, DUR)):.2f}"/>')
    L += FX

    cxx, cyy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#3e1e0e"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Wedding bouquet toss:", "2 CATCHERS!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    # soft hall ambience: string-light hum + distant chatter
    tt = 0.0
    while tt < DUR:
        sfx(tt, "chatter", 0.12, 1.0)
        tt += 2.5
    # 0: toss, elbowing, jump, collision
    sfx(0.0, "whoosh", 0.7, 0.9); sfx(0.02, "shine", 0.5, 1.3); sfx(0.05, "flutter", 0.4, 1.2)
    sfx(0.14, "bonk", 0.4, 1.4); sfx(0.42, "bonk", 0.4, 1.5); sfx(0.2, "grumble", 0.35, 1.0)
    sfx(0.55, "strain", 0.4, 1.4)
    sfx(T_JUMP, "hop", 0.6, 1.0); sfx(T_JUMP + 0.02, "hop", 0.5, 1.5); sfx(T_JUMP + 0.04, "whoosh", 0.5, 1.2)
    sfx(T_COL, "bonk", 1.0, 0.9); sfx(T_COL + 0.01, "boing", 0.7, 1.1); sfx(T_COL + 0.05, "rustle", 0.6, 1.2)
    sfx(T_COL + 0.08, "whoosh", 0.4, 1.6)
    sfx(T_GL, "thud", 0.8, 0.9); sfx(T_NL, "thud", 0.6, 1.3); sfx(T_GL + 0.1, "tweet", 0.4, 1.2)
    sfx(T_HOOK, "glass_clang", 0.6, 1.6); sfx(T_HOOK + 0.02, "tink", 0.6, 1.4); sfx(T_HOOK + 0.05, "jingle", 0.4, 1.5)
    sfx(T_LOOK, "gasp", 0.6, 1.0); sfx(T_LOOK + 0.05, "gasp", 0.5, 1.5)
    sfx(T_BOLT0, "zap", 0.6, 1.0); sfx(T_BOLT0 + 0.2, "zap", 0.4, 1.2)
    # 1: Grumpo hops, Nibbo springboards
    sfx(T_SH0, "drag", 0.4, 1.2)
    for (a0, a1) in (T_H1, T_H2):
        sfx(a0, "hop", 0.6, 0.9); sfx(a0 + 0.05, "strain", 0.5, 1.2); sfx(a1, "thud", 0.7, 0.85)
    for k in range(3):
        sfx(T_NRUN + k * 0.08, "footfall", 0.4, 1.5)
    sfx(T_NHOP0, "hop", 0.6, 1.5)
    sfx(T_SPR, "boing", 1.0, 0.9); sfx(T_SPR + 0.01, "squish", 0.6, 1.0); sfx(T_SPR + 0.03, "yelp", 0.5, 0.9)
    sfx(T_SPR + 0.1, "whoosh", 0.6, 1.4); sfx(T_SPR + 0.15, "laugh", 0.5, 1.8)
    sfx(T_GRAB, "glass_clang", 0.7, 1.2); sfx(T_GRAB + 0.02, "creak", 0.6, 1.1); sfx(T_GRAB + 0.05, "jingle", 0.5, 1.2)
    sfx(T_GRAB + 0.7, "creak", 0.4, 1.3)
    # 2: bouquet slips -> cake; Grumpo grabs it
    sfx(T_BREL, "whoosh", 0.6, 1.3); sfx(T_BREL + 0.03, "gasp", 0.5, 1.6)
    sfx(T_BREL + 0.2, "fall_whistle", 0.4, 1.4)
    sfx(T_BCAKE, "plop", 0.8, 1.0); sfx(T_BCAKE + 0.02, "squish", 0.4, 1.4); sfx(T_BCAKE + 0.05, "tink", 0.5, 1.6)
    sfx(T_BCAKE + 0.85, "tink", 0.4, 1.3)
    sfx(T_GDASH0, "zip", 0.5, 1.0)
    for k in range(4):
        sfx(T_GDASH0 + 0.05 + k * 0.11, "footfall", 0.5, 1.0 + 0.1 * (k % 2))
    sfx(T_GHOP0, "hop", 0.6, 0.95); sfx(T_GGRAB, "rustle", 0.8, 1.0); sfx(T_GGRAB + 0.02, "pop", 0.4, 1.4)
    sfx(T_GHOP1, "thud", 0.6, 0.9); sfx(T_GHOP1 + 0.1, "shine", 0.5, 1.1)
    sfx(T_SNIFF0, "sniff", 0.8, 0.9); sfx(T_SNIFF0 + 0.25, "sniff", 0.7, 1.0); sfx(T_SNIFF0 + 0.45, "ahh", 0.5, 0.9)
    sfx(T_SN - 0.6, "creak", 0.5, 1.0)
    # 3: Tarzan snatch -> pirouette -> face plant
    sfx(T_SN - 0.45, "whoosh", 0.8, 0.8); sfx(T_SN, "rustle", 0.8, 1.2); sfx(T_SN + 0.02, "zip", 0.6, 1.4)
    sfx(T_SN + 0.05, "spin_up", 0.6, 1.3); sfx(T_SN + 0.1, "yelp", 0.6, 0.9)
    sfx(T_SPLAT, "splat", 1.0, 0.9); sfx(T_SPLAT + 0.02, "squish", 0.7, 0.8)
    sfx(T_SPLAT + 0.15, "laugh", 0.5, 1.8)
    sfx(T_SPLAT + 0.2, "mff", 0.5, 0.9); sfx(T_SPLAT + 0.3, "strain", 0.4, 1.0)
    sfx(T_PULL, "cork_pop", 0.9, 0.9); sfx(T_PULL + 0.02, "squish", 0.5, 1.2)
    sfx(T_WIPE0, "rub_squeak", 0.6, 1.4); sfx(T_WIPE0 + 0.12, "rub_squeak", 0.5, 1.6)
    sfx(T_WIPE + 0.05, "grumble", 0.6, 0.9)
    # 4: swinging taunts + tracking
    for k in range(3):
        sfx(T_SN + 0.8 + k * TP / 2 * 2, "creak", 0.35, 1.2 + 0.05 * k)
        sfx(T_SN + 0.4 + k * TP, "laugh", 0.35, 1.9)
    for k in range(4):
        sfx(T_WALK0 + k * 0.15, "footfall", 0.45, 0.95)
    for k in range(3):
        sfx(10.9 + k * 0.42, "tick", 0.35, 1.0 + 0.1 * k)
    sfx(T_GJ0, "hop", 0.7, 0.9); sfx(T_GJ0 + 0.03, "whoosh", 0.5, 1.0)
    sfx(T_CATCH, "slap", 0.7, 1.0); sfx(T_CATCH + 0.02, "squish", 0.6, 1.3); sfx(T_CATCH + 0.04, "yelp", 0.5, 1.6)
    # 5: chain stretches, snaps, crash
    sfx(T_CATCH + 0.05, "stretch", 0.8, 0.8); sfx(T_CATCH + 0.2, "creak", 0.8, 0.8)
    sfx(12.85, "door_creak", 0.8, 0.8); sfx(13.1, "creak", 0.9, 0.7); sfx(13.25, "door_creak", 0.7, 0.9)
    sfx(12.9, "soot_fall", 0.4, 1.2)
    sfx(T_SNAP, "snap", 1.0, 0.9); sfx(T_SNAP + 0.02, "clank", 0.6, 1.1); sfx(T_SNAP + 0.04, "gasp", 0.6, 1.2)
    sfx(T_GLAND, "thud", 1.0, 0.75); sfx(T_GLAND + 0.03, "squish", 0.6, 0.9)
    sfx(T_NLAUNCH - 0.04, "boing", 0.9, 1.0); sfx(T_NLAUNCH, "whoosh", 0.6, 1.3)
    sfx(T_RING, "metal_crash", 1.0, 1.0); sfx(T_RING + 0.02, "ice_shatter", 0.7, 1.5); sfx(T_RING + 0.05, "glass_clang", 0.6, 1.3)
    sfx(T_RING + 0.15, "tink", 0.5, 1.7); sfx(T_RING + 0.3, "tink", 0.4, 2.0); sfx(T_RING + 0.45, "tink", 0.3, 1.8)
    sfx(T_RING + 0.2, "zap", 0.3, 1.6); sfx(T_RING + 0.35, "tweet", 0.4, 1.1)
    sfx(T_NLAND2, "thud", 0.7, 1.4); sfx(T_NLAND2 + 0.1, "tweet", 0.4, 1.4)
    # 6: bouquet drops into Nibbo's arms
    sfx(T_NLOOK, "gasp", 0.5, 1.6); sfx(T_NLOOK + 0.1, "fall_whistle", 0.5, 1.5)
    sfx(T_BCATCH, "rustle", 0.8, 1.1); sfx(T_BCATCH + 0.02, "ding", 0.8, 1.6); sfx(T_BCATCH + 0.04, "shine", 0.7, 1.2)
    sfx(T_BCATCH + 0.06, "jingle", 0.5, 1.4); sfx(T_BCATCH + 0.3, "cheer", 0.35, 1.3)
    sfx(T_BCATCH + 0.15, "kiss", 0.6, 1.5); sfx(T_BCATCH + 0.5, "laugh", 0.4, 1.9)
    sfx(T_LICK0 + 0.05, "lick", 0.7, 1.0); sfx(T_LICK0 + 0.35, "lick", 0.6, 1.1)
    sfx(T_WINK, "ding", 0.4, 2.0)
    sfx(T_BULB, "pop", 0.6, 1.4); sfx(T_BULB + 0.02, "power_off", 0.5, 1.4)
    sfx(T_BULB + 0.3, "sigh", 0.8, 1.0)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
