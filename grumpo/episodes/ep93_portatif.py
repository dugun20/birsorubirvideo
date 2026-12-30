"""Grumpo & Nibbo — Episode 93: Marathon emergency – only 1 porta-potty (city marathon, 60 fps).

Structure T (swap machine): one porta-potty swaps who is inside every round, each time by a new trick:
  intro  both runners spot the only toilet, Nibbo gets there first, Grumpo belly-bumps him into the water station.
  R1     Nibbo knocks (box jolts back), then rocks the box until it tips: Grumpo is flung out spinning. Nibbo in.
  R2     Grumpo lifts the whole box, flips it upside down and shakes it like a piggy bank: Nibbo drops out. Grumpo in.
  R3     Nibbo blasts the race air horn at the door: runner reflex - Grumpo bursts out sprinting (with the only roll
         of toilet paper in his hand). Nibbo in. Grumpo's own air-horn blast does nothing.
  final  Nibbo peeks out with an empty tube - no paper! Grumpo dangles the last roll, throws it far, Nibbo fetches,
         Grumpo slams the door: he wins the toilet... then peeks out with an empty tube himself. The roll is Nibbo's.
End: unexpected twist.  Hook: "Marathon emergency:" / "ONLY 1 TOILET!"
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


# ================================================================ EPISODE 93
DUR = 24.0
STAND = 1400.0
GY = STAND - GR
NY = STAND - NR
PX, BB = 560.0, STAND - 16.0     # porta-potty bottom centre (world)
BW2, BH = 140.0, 440.0           # half width, height
DL, DR, DT, DBm = -112.0, 112.0, -404.0, -14.0   # doorway (box-local)
TABLE_X0, TABLE_X1, TABLE_Y = 836.0, 1070.0, 1232.0
HORN_HOME = (884.0, TABLE_Y - 34)

# ---------------------------------------------------------------- timeline
T_SPRINT, T_NARR, T_BUMP, T_NLAND1 = 0.42, 0.86, 1.05, 1.58
T_GIN1, T_SLAM1 = 1.30, 1.55
T_NREC1 = 2.15
T_KN = (2.72, 2.90, 3.08)
T_JOLT1 = 3.26
T_IDEA1 = 4.0
T_ROCK0, T_SHOVE, T_BURST1, T_GLAND1 = 4.42, 5.52, 5.66, 6.2
T_NIN1, T_SLAM2 = 6.25, 6.45
T_GREC1 = 6.95
T_HANDLE = 7.5
T_LIFT0, T_LIFT1, T_FLIP1, T_SHAKE1 = 8.8, 9.3, 9.75, 10.7
T_DOOR2, T_NFALL, T_NLAND2 = 10.22, 10.3, 10.68
T_UNFLIP0, T_UNFLIP1, T_DOWN = 10.8, 11.18, 11.35
T_GIN2, T_SLAM3 = 11.65, 11.95
T_NREC2 = 12.05
T_IDEA3, T_GRAB = 12.72, 12.95
T_HONK, T_BURST3 = 13.55, 13.62
T_NIN3, T_SLAM4 = 13.86, 14.08
T_SCREECH, T_BACK0, T_BACK1 = 14.2, 14.28, 14.68
T_STOMP = 15.3
T_PICK, T_HONK2 = 15.9, 16.22
T_PEEK, T_GLINT = 16.95, 17.85
T_NOUT, T_THROW, T_CATCH = 18.12, 18.7, 19.42
T_GIN3, T_SLAM5 = 18.95, 19.2
T_AHH = 19.75
T_PEEK2 = 20.55
T_REAL = 21.05

SLAMS = [T_SLAM1, T_SLAM2, T_SLAM3, T_SLAM4, T_SLAM5]


# ---------------------------------------------------------------- box
def door_open(t):
    """0 closed .. 1 wide open."""
    if t < 0.88:
        return 0.0
    if t < T_SLAM1:
        if t < 1.05:
            return eout(seg(t, 0.88, 1.05))
        return 1 - ein(seg(t, 1.42, T_SLAM1))
    if t < T_BURST1:
        return 0.0
    if t < T_SLAM2:
        if t < T_BURST1 + 0.1:
            return eout(seg(t, T_BURST1, T_BURST1 + 0.08)) * 1.08
        return (1.0 + 0.06 * math.sin((t - T_BURST1) * 14) * math.exp(-(t - T_BURST1) * 4)) * (1 - ein(seg(t, 6.3, T_SLAM2)))
    if t < T_DOOR2:
        return 0.0
    if t < T_SLAM3:
        o = eout(seg(t, T_DOOR2, T_DOOR2 + 0.12)) * (1 + 0.05 * math.sin(t * 30) * (t < T_DOWN + 0.3))
        return o * (1 - ein(seg(t, 11.8, T_SLAM3)))
    if t < T_BURST3:
        return 0.0
    if t < T_SLAM4:
        return eout(seg(t, T_BURST3, T_BURST3 + 0.07)) * 1.06 * (1 - ein(seg(t, 13.95, T_SLAM4)))
    if t < T_PEEK:
        return 0.0
    if t < T_SLAM5:
        if t < 18.0:
            return 0.55 * eout(seg(t, T_PEEK, T_PEEK + 0.2))
        if t < 18.9:
            return lerp(0.55, 1.0, eout(seg(t, 18.0, 18.2)))
        return 1 - ein(seg(t, 19.05, T_SLAM5))
    if t < T_PEEK2:
        return 0.0
    return 0.55 * eout(seg(t, T_PEEK2, T_PEEK2 + 0.22))


def occupant(t):
    if T_GIN1 <= t < T_BURST1 or T_GIN2 <= t < T_BURST3 or t >= T_GIN3:
        return "G"
    if T_NIN1 <= t < T_NFALL or T_NIN3 <= t < T_NOUT:
        return "N"
    return None


def box_state(t):
    """ox, oy (offset of bottom centre), rot (deg), pivot (local), sx, sy."""
    ox, oy, rot, pv = 0.0, 0.0, 0.0, (0.0, 0.0)
    sx = sy = 1.0
    # slam jolts + small hops
    for ts in SLAMS + [T_JOLT1, T_BURST3, T_DOWN]:
        k = t - ts
        if 0 <= k < 0.35:
            a = 0.05 if ts != T_DOWN else 0.07
            sy *= 1 - a * math.sin(math.pi * k / 0.35) * (1 - k / 0.35)
            sx *= 1 + a * 0.6 * math.sin(math.pi * k / 0.35) * (1 - k / 0.35)
    if T_JOLT1 <= t < T_JOLT1 + 0.3:
        oy -= hop(t, T_JOLT1, T_JOLT1 + 0.3, 22)
    if T_BURST3 <= t < T_BURST3 + 0.28:
        oy -= hop(t, T_BURST3, T_BURST3 + 0.28, 28)
    # Grumpo rattling the handle
    if T_HANDLE <= t < T_HANDLE + 0.32:
        ox += 3 * math.sin((t - T_HANDLE) * 80)
    # inside grumpiness wiggle while knocked
    for kt in T_KN:
        if kt <= t < kt + 0.12:
            ox += 1.5 * math.sin((t - kt) * 120)
    # R1: rocking
    if T_ROCK0 <= t < 6.1:
        if t < T_SHOVE:
            p = seg(t, T_ROCK0, T_SHOVE)
            A = 2 + 11 * p
            rot = -A * math.sin(2 * math.pi * 1.8 * (t - T_ROCK0))
        elif t < T_SHOVE + 0.22:
            r0 = -13 * math.sin(2 * math.pi * 1.8 * (T_SHOVE - T_ROCK0))
            rot = lerp(r0, -27, eout(seg(t, T_SHOVE, T_SHOVE + 0.2)))
        else:
            k = t - (T_SHOVE + 0.22)
            rot = -27 * math.cos(k * 9) * math.exp(-k * 6)
        pv = (-BW2, 0.0) if rot < 0 else (BW2, 0.0)
    # R2: lift / flip / shake / unflip
    if T_LIFT0 <= t < T_DOWN:
        lift = -112 * eio(seg(t, T_LIFT0, T_LIFT1))
        if t >= T_UNFLIP1:
            lift = -112 * (1 - ein(seg(t, T_UNFLIP1, T_DOWN)))
        oy += lift
        if T_FLIP1 <= t < T_SHAKE1:
            oy += 26 * math.sin(2 * math.pi * 6.5 * (t - T_FLIP1)) * (1 - 0.3 * seg(t, T_FLIP1, T_SHAKE1))
        if t < T_LIFT1:
            rot = -2 * math.sin(t * 30) * seg(t, T_LIFT0, T_LIFT1)
        elif t < T_FLIP1:
            rot = 180 * eio(seg(t, T_LIFT1, T_FLIP1))
        elif t < T_UNFLIP0:
            rot = 180 + 4 * math.sin(t * 40) * (t < T_SHAKE1)
        else:
            rot = lerp(180, 360, eio(seg(t, T_UNFLIP0, T_UNFLIP1)))
        pv = (0.0, -BH / 2)
    if T_DOWN <= t < T_DOWN + 0.4:
        k = t - T_DOWN
        rot = 2.5 * math.sin(k * 30) * math.exp(-k * 8)
        pv = (0.0, 0.0)
    # relieved happy jiggle (Grumpo inside, final)
    if T_AHH <= t < T_AHH + 0.6:
        k = t - T_AHH
        sx *= 1 + 0.025 * math.sin(k * 40) * (1 - k / 0.6)
    return ox, oy, rot, pv, sx, sy


def box_pt(t, lx, ly, bs=None):
    ox, oy, rot, pv, sx, sy = bs or box_state(t)
    x, y = lx * sx, ly * sy
    a = math.radians(rot)
    dx, dy = x - pv[0], y - pv[1]
    x = pv[0] + dx * math.cos(a) - dy * math.sin(a)
    y = pv[1] + dx * math.sin(a) + dy * math.cos(a)
    return PX + ox + x, BB + oy + y


def box_tf(bs):
    ox, oy, rot, pv, sx, sy = bs
    return f"translate({PX+ox:.1f} {BB+oy:.1f}) rotate({rot:.2f} {pv[0]:.1f} {pv[1]:.1f}) scale({sx:.4f} {sy:.4f})"


# ---------------------------------------------------------------- props
def tp_svg(x, y, r=30, rot=0.0, used=0.0):
    """toilet paper roll seen end-on; used shrinks the paper."""
    rr = r * (1 - 0.25 * used)
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<rect x="{-rr:.1f}" y="-4" width="{2*rr:.1f}" height="16" fill="#d9dee8" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="12" rx="{rr:.1f}" ry="{rr*0.36:.1f}" fill="#d9dee8" stroke="{OL}" stroke-width="5"/>'
            f'<circle r="{rr:.1f}" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
            f'<circle r="{rr*0.62:.1f}" fill="none" stroke="#e3e8f0" stroke-width="3"/>'
            f'<circle r="{r*0.34:.1f}" fill="#c9965a" stroke="{OL}" stroke-width="4"/><circle r="{r*0.22:.1f}" fill="#5a3a1a"/>'
            f'<ellipse cx="{-rr*0.4:.1f}" cy="{-rr*0.45:.1f}" rx="{rr*0.22:.1f}" ry="{rr*0.1:.1f}" fill="#fff" opacity="0.9" transform="rotate(-35 {-rr*0.4:.1f} {-rr*0.45:.1f})"/></g>')


def tube_svg(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-14" y="-2" width="28" height="22" fill="#a8743e" stroke="{OL}" stroke-width="4"/>'
            f'<ellipse cx="0" cy="20" rx="14" ry="5" fill="#a8743e" stroke="{OL}" stroke-width="4"/>'
            f'<circle r="15" fill="#c9965a" stroke="{OL}" stroke-width="5"/><circle r="9" fill="#4a2c12"/>'
            f'<path d="M-10 8 l20 -16" stroke="#e0b480" stroke-width="2.5"/></g>')


def horn_svg(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-17" y="-14" width="34" height="58" rx="8" fill="#e8343a" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-11" y="-6" width="8" height="40" rx="3" fill="#ff7a6e"/>'
            f'<rect x="-12" y="-28" width="24" height="16" rx="3" fill="#2c2c36" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M-6 -28 L-14 -66 Q 0 -78 14 -66 L6 -28Z" fill="#f4f6fa" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-68" rx="16" ry="6" fill="#ffffff" stroke="{OL}" stroke-width="4"/></g>')


def toilet_icon(x, y, s=1.0, col="#ffffff"):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}">'
            '<rect x="-16" y="-30" width="20" height="26" rx="3"/>'
            '<path d="M-20 -4 h40 q0 22 -18 26 l2 12 h-18 l2 -12 q-8 -6 -8 -26z"/></g>')


def box_body_svg(t, bs, occ_svg, clip_id, occ_front=""):
    """porta-potty in its own local transform (origin = bottom centre)."""
    o = [f'<g transform="{box_tf(bs)}">']
    # skid + body
    o.append(f'<rect x="-152" y="-18" width="304" height="18" rx="5" fill="#3a4a66" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="-140" y="-440" width="280" height="424" rx="10" fill="#2f7fd8" stroke="{OL}" stroke-width="7"/>')
    o.append('<rect x="98" y="-434" width="38" height="414" rx="6" fill="#2466b8"/>'
             '<rect x="-132" y="-432" width="12" height="410" rx="5" fill="#5aa6f0"/>')
    # roof + vent
    o.append(f'<rect x="78" y="-512" width="22" height="52" rx="4" fill="#c4ccd8" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="72" y="-520" width="34" height="12" rx="4" fill="#a8b2c0" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M-150 -432 Q -146 -486 0 -494 Q 146 -486 150 -432Z" fill="#eef2f8" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             '<path d="M-110 -462 Q -40 -486 40 -484" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>')
    # side vents (slots)
    for k in range(3):
        o.append(f'<rect x="-128" y="{-410 + k*16}" width="10" height="9" rx="3" fill="#1f4f94"/>')
    d = door_open(t)
    # doorway + interior
    o.append(f'<rect x="{DL-5}" y="{DT-5}" width="{DR-DL+10}" height="{DBm-DT+10}" rx="6" fill="#1f5aa8" stroke="{OL}" stroke-width="5"/>')
    if d > 0.01:
        o.append(f'<rect x="{DL}" y="{DT}" width="{DR-DL}" height="{DBm-DT}" fill="#161b30"/>'
                 f'<rect x="{DL+10}" y="{DT+10}" width="{DR-DL-20}" height="{DBm-DT-20}" fill="#222a46"/>'
                 f'<rect x="-36" y="-196" width="72" height="54" rx="6" fill="#cfd6e2" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M-50 -140 h100 q0 52 -30 66 l4 40 h-48 l4 -40 q-30 -14 -30 -66z" fill="#e6ebf2" stroke="{OL}" stroke-width="4"/>'
                 f'<ellipse cx="0" cy="-140" rx="50" ry="10" fill="#9aa6b8" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M66 -262 h22 v12" fill="none" stroke="#8a94a6" stroke-width="5"/>')
        if t < T_BURST3:
            o.append(tp_svg(80, -236, 22))
        else:
            o.append(tube_svg(80, -238, 0, 0.8) if t < T_PEEK else f'<rect x="76" y="-240" width="8" height="10" fill="#8a94a6"/>')
        o.append(f'<g clip-path="url(#{clip_id})">{occ_svg}</g>')
    # door panel
    a = math.radians(min(1.12, d) * 105)
    c = math.cos(a)
    xf = DL + (DR - DL) * c
    sp = 22 * math.sin(a)
    if True:
        pts = f"{DL},{DT} {xf:.1f},{DT-sp:.1f} {xf:.1f},{DBm+sp:.1f} {DL},{DBm}"
        fill = "#3d92ea" if c > 0 else "#2a6cc0"
        o.append(f'<polygon points="{pts}" fill="{fill}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
        if c > 0.15:
            o.append(f'<g transform="translate({DL} 0) scale({c:.3f} 1) translate({-DL} 0)">'
                     f'<rect x="-92" y="-384" width="184" height="150" rx="8" fill="none" stroke="#2c78d0" stroke-width="5"/>'
                     + toilet_icon(0, -300, 1.5) +
                     f'<rect x="84" y="-222" width="14" height="44" rx="6" fill="#2c3242" stroke="{OL}" stroke-width="4"/>'
                     f'<rect x="72" y="-268" width="38" height="20" rx="4" fill="{"#e8343a" if occupant(t) and d < 0.02 else "#3ccf5a"}" stroke="{OL}" stroke-width="4"/>'
                     f'<rect x="-92" y="-206" width="184" height="170" rx="8" fill="none" stroke="#2c78d0" stroke-width="5"/>'
                     '</g>')
    if d > 0.01:
        o.append(occ_front)
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- characters
def G(x, y, face="glare", look=(1, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None), red=0.0, inside=False):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands), "red": red, "inside": inside}


def N(x, y, face="happy", look=(0, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None), cheek=0.0, inside=False):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands), "cheek": cheek, "inside": inside}


def run_bob(t, f=22, h=14):
    return h * abs(math.sin(t * f))


def pdance(t, amp=14, f=17):
    """potty dance: quick knee-bounce with squash."""
    b = abs(math.sin(t * f))
    return amp * b, 1 + 0.05 * (1 - b), 1 - 0.06 * (1 - b)


GIN_LOC = (0.0, -134.0)     # Grumpo inside (local)
NIN_LOC = (0.0, -124.0)


def reach(x, y, hp, L=165.0):
    dx, dy = hp[0] - x, hp[1] - y
    d = math.hypot(dx, dy)
    if d <= L:
        return hp
    return x + dx / d * L, y + dy / d * L


def g_state(t):
    # ---------------- intro
    if t < T_GIN1:
        if t < T_SPRINT:
            return G(150, GY - run_bob(t, 20, 10), "careful", (1, 0), 6, 1.03, 0.97)
        if t < T_BUMP:
            x = lerp(150, 470, eio(seg(t, T_SPRINT, T_BUMP)))
            return G(x, GY - run_bob(t, 24, 16), "push", (1, 0), 10)
        if t < 1.14:
            x = lerp(470, 505, eout(seg(t, T_BUMP, 1.12)))
            return G(x, GY, "smug", (1, 0), -6, 1.08, 0.92)
        p = seg(t, 1.14, T_GIN1)
        return G(lerp(505, PX, p), GY - hop(t, 1.14, 1.46, 60), "smug", (1, -0.2), -4)
    if t < T_BURST1:
        p = seg(t, T_GIN1, 1.46)
        if p < 1:
            # stepping in (local coords): keep matching the hop
            return G(lerp(PX - 10, PX, p) - PX + GIN_LOC[0], GIN_LOC[1] - 40 * (1 - p), "smug", (1, 0), -3, 0.92, 0.92, inside=True)
        if T_KN[0] <= t < T_JOLT1 + 0.3:
            return G(GIN_LOC[0], GIN_LOC[1], "glare", (1, 0), 0, 0.92, 0.92, inside=True)
        return G(GIN_LOC[0], GIN_LOC[1], "scared" if t > T_ROCK0 else "smug", (0, 0), 0, 0.92, 0.92, inside=True)
    # ---------------- R1 flung out
    if t < T_GLAND1:
        p = seg(t, T_BURST1, T_GLAND1)
        x0, y0 = box_pt(T_BURST1, 0, -150)
        x = lerp(x0, 215, eout(p) * 0.6 + p * 0.4)
        y = lerp(y0, GY, p) - 4 * 150 * p * (1 - p)
        return G(x, y, "yelp", (-1, -0.5), -560 * p)
    if t < T_GREC1:
        sx, sy = squash(t, T_GLAND1, 0.3, 0.25)
        return G(215, GY, "dizzy", (0, 0), 6 * math.sin(t * 7), sx, sy)
    if t < 7.1:
        return G(215, GY, "glare", (1, 0), 10 * math.sin((t - T_GREC1) * 50) * (1 - seg(t, T_GREC1, 7.1)))
    # ---------------- R2
    if t < 7.45:
        x = lerp(215, 548, eio(seg(t, 7.1, 7.45)))
        return G(x, GY - run_bob(t, 20, 12), "glare", (1, 0), 6, red=0.15)
    if t < 7.85:
        k = 4 * math.sin((t - T_HANDLE) * 80) if T_HANDLE <= t < T_HANDLE + 0.32 else 0
        return G(548, GY, "push" if t > T_HANDLE else "glare", (1, 0), 0, hands=[(648 + k, 1184), None], red=0.2)
    if t < 8.4:
        b, sx, sy = pdance(t, 12, 16)
        return G(548, GY - b, "brace", (0, 0), 3 * math.sin(t * 16), sx, sy, red=0.3)
    if t < 8.78:
        p = eio(seg(t, 8.45, 8.78))
        x = lerp(548, 316, p)
        return G(x, GY - walk_bob(t, 8.45, 8.78, 2, 12), "glare", (1, 0), -6, red=0.3,
                 hands=[(x + 70, GY - 60), (x + 80, GY + 40)])
    if t < T_UNFLIP1 + 0.05:
        cx, cy = box_pt(t, 0, -BH / 2)
        hy = cy
        bot = max(box_pt(t, 0, 0)[1], box_pt(t, 0, -BH)[1])
        hands = [reach(316, GY, (cx - 146, bot - 120)), reach(316, GY, (cx - 146, bot - 40))]
        if t < T_LIFT1:
            sx, sy = 1.04, 0.92
        else:
            sx, sy = 1.0 + 0.03 * math.sin(t * 40), 0.97
        face = "push" if t < T_FLIP1 else ("laugh" if t < T_NLAND2 + 0.2 else "push")
        return G(316, GY + (1 - sy) * GR, face, (1, -0.3), 4, sx, sy, hands, red=0.3 * (1 - seg(t, T_NLAND2, T_UNFLIP1)))
    if t < T_DOWN + 0.1:
        cx, cy = box_pt(t, 0, -BH / 2)
        bot = max(box_pt(t, 0, 0)[1], box_pt(t, 0, -BH)[1])
        return G(316, GY, "push", (1, 0), 0, 1.0, 1.0, [(cx - 146, bot - 120), (cx - 146, bot - 40)])
    if t < T_GIN2:
        p = seg(t, 11.45, T_GIN2)
        return G(lerp(316, 470, p), GY - hop(t, 11.45, 11.85, 70), "smug", (1, 0), -4)
    if t < T_BURST3:
        p = seg(t, T_GIN2, 11.85)
        if p < 1:
            return G(lerp(-80, 0, p), GIN_LOC[1] - 40 * (1 - p), "smug", (1, 0), -3, 0.92, 0.92, inside=True)
        return G(GIN_LOC[0], GIN_LOC[1], "bliss" if t > 12.6 else "smug", (0, 0), 0, 0.92, 0.92, inside=True)
    # ---------------- R3: bursts out sprinting
    if t < T_SCREECH:
        if t < 13.74:
            p = seg(t, T_BURST3, 13.74)
            x0, y0 = box_pt(T_BURST3, 0, -150)
            return G(lerp(x0, 530, p), lerp(y0, GY, p) - 30 * math.sin(p * math.pi), "push", (-1, 0), -8,
                     hands=[(lerp(x0, 530, p) - 120, GY - 10), None])
        x = lerp(530, -420, ein(seg(t, 13.74, 14.1)) * 0.5 + seg(t, 13.74, 14.1) * 0.5)
        return G(x, GY - run_bob(t, 30, 20), "push", (-1, 0), -14, hands=[(x - 125, GY - 15), None])
    if t < T_BACK0:
        return G(-420, GY, "push", (-1, 0), 0)
    if t < T_BACK1 + 0.1:
        x = lerp(-420, 330, eout(seg(t, T_BACK0, T_BACK1)))
        return G(x, GY - run_bob(t, 26, 10) * (1 - seg(t, T_BACK0, T_BACK1)), "push", (1, 0), 12 * (1 - seg(t, 14.7, T_BACK1 + 0.1)),
                 hands=[(x - 90, GY + 40), None])
    if t < T_STOMP:
        return G(330, GY, "yelp" if t < 15.1 else "glare", (1, -0.2), 0, hands=[(260, GY + 50), None], red=0.4 * seg(t, 15.0, T_STOMP))
    if t < 15.6:
        sx, sy = squash(t, 15.5, 0.25, 0.22)
        return G(330, GY - hop(t, T_STOMP, 15.5, 46), "taunt", (1, 0), 0, sx, sy, hands=[(260, GY + 50), None], red=0.5)
    if t < T_PICK:
        p = eio(seg(t, 15.6, T_PICK))
        x = lerp(330, 600, p)
        return G(x, GY - walk_bob(t, 15.6, T_PICK, 2, 12) + 14 * seg(t, 15.75, T_PICK), "glare", (1, 0.6), 8 * p,
                 hands=[(x - 100, GY + 50), (lerp(x + 60, 700, seg(t, 15.7, T_PICK)), lerp(GY + 20, STAND - 30, seg(t, 15.7, T_PICK)))], red=0.5)
    if t < T_PEEK:
        hx = lerp(700, 650, seg(t, T_PICK, 16.12))
        hy = lerp(STAND - 30, 1110, eout(seg(t, T_PICK, 16.12)))
        x = 600
        if t > 16.45:
            hy = lerp(1110, 1230, eio(seg(t, 16.45, 16.7)))
        if t > 16.6:
            x = lerp(600, 410, eio(seg(t, 16.6, T_PEEK)))
            hx = x + 55
        face = "glare" if t < T_HONK2 + 0.3 else "flat"
        return G(x, GY - walk_bob(t, 16.6, T_PEEK, 2, 10), face, (1, -0.4) if t < 16.6 else (-1, 0.3), -4 if t < 16.6 else 4,
                 hands=[(x - 100, GY + 50), (hx, hy)], red=0.5 * (1 - seg(t, 16.3, 16.8)))
    # ---------------- final
    if t < T_GIN3:
        if t < 17.42:
            face = "flat" if t < 17.2 else "track"
            return G(410, GY, face, (-1, 0.3) if t < 17.2 else (1, -0.1), 4 if t < 17.2 else -2, hands=[(310, GY + 50), (465, 1230)])
        if t < 17.7:
            q = eio(seg(t, 17.42, 17.7))
            return G(410, GY, "smug", (1, 0), -4, hands=[(lerp(310, 470, q), GY + 50 - 20 * math.sin(q * math.pi)), None])
        if t < 18.5:
            hy = lerp(GY + 50, 1085, eout(seg(t, 17.7, 17.9)))
            hx = lerp(470, 500, seg(t, 17.7, 17.9)) + (6 * math.sin(t * 22) if t > 18.15 else 0)
            return G(410, GY, "smug", (1, -0.3), -3, hands=[(hx, hy), None])
        if t < T_THROW:
            p = eio(seg(t, 18.5, T_THROW - 0.04))
            return G(410, GY, "taunt", (1, -0.5), -10 * p, hands=[(lerp(470, 330, p), lerp(1100, 1080, p)), None])
        if t < 18.8:
            return G(410, GY, "taunt", (1, -0.6), 8, hands=[(530, 1090), None])
        p = seg(t, 18.8, T_GIN3)
        return G(lerp(410, 520, p), GY - hop(t, 18.8, 19.12, 60), "smug", (1, -0.2), -4)
    p = seg(t, T_GIN3, 19.12)
    if p < 1:
        return G(lerp(-40, 0, p), GIN_LOC[1] - 40 * (1 - p), "smug", (1, 0), -3, 0.92, 0.92, inside=True)
    if t < T_PEEK2:
        return G(0, GIN_LOC[1], "bliss", (0, 0), 0, 0.92, 0.92, inside=True)
    # peeks out of the crack with an empty tube
    lx = lerp(0, 84, eout(seg(t, T_PEEK2, T_PEEK2 + 0.3)))
    face = "fluster" if t < T_REAL + 0.3 else "careful"
    hand = (158 + 12 * math.sin(t * 16) if t > 21.0 else 150, -215 + 10 * math.sin(t * 16) if t > 21.0 else -190)
    return G(lx, GIN_LOC[1], face, (1, 0), 6, 0.92, 0.92, hands=[hand, None], inside=True)


def n_state(t):
    # ---------------- intro
    if t < T_BUMP:
        if t < T_SPRINT:
            return N(370, NY - run_bob(t, 21, 9), "careful", (1, 0), 5, 1.03, 0.97, cheek=0.3)
        if t < T_NARR:
            x = lerp(370, 600, eio(seg(t, T_SPRINT, T_NARR)))
            return N(x, NY - run_bob(t, 26, 16), "reach", (1, 0), 12)
        return N(600, NY, "happy", (-0.5, 0), -4, hands=[(565, 1190), None])
    if t < T_NLAND1:
        p = seg(t, T_BUMP, T_NLAND1)
        x = lerp(600, 960, p)
        y = lerp(NY, NY, p) - 4 * 260 * p * (1 - p)
        return N(x, y, "squeezed", (0, 0), 720 * eout(p))
    if t < T_NREC1:
        sx, sy = squash(t, T_NLAND1, 0.3, 0.3)
        return N(960, NY + (1 - sy) * NR, "dizzy", (0, 0), 6 * math.sin(t * 8), sx, sy)
    if t < 2.3:
        return N(960, NY, "angry", (-1, 0), 8 * math.sin((t - T_NREC1) * 60))
    # ---------------- R1
    if t < 2.6:
        x = lerp(960, 690, eio(seg(t, 2.3, 2.6)))
        return N(x, NY - run_bob(t, 26, 12), "angry", (-1, 0), -10)
    if t < T_JOLT1:
        hx = 612
        for kt in T_KN:
            if kt - 0.08 <= t < kt + 0.1:
                hx = 596 + 16 * abs((t - kt) / 0.1)
        b, sx, sy = pdance(t, 6, 15)
        return N(690, NY - b, "pain", (-1, 0), -3, sx, sy, hands=[(hx, 1176), None])
    if t < 3.45:
        x = lerp(690, 745, eout(seg(t, T_JOLT1, 3.45)))
        return N(x, NY - hop(t, T_JOLT1, 3.45, 40), "wow", (-1, -0.3), 10)
    if t < T_IDEA1:
        b, sx, sy = pdance(t, 16, 18)
        return N(745, NY - b, "pain", (0, 0), 4 * math.sin(t * 18), sx, sy, cheek=0.2)
    if t < 4.1:
        return N(745, NY, "sly", (-1, 0), 0)
    if t < T_ROCK0:
        x = lerp(745, 806, eio(seg(t, 4.1, T_ROCK0)))
        return N(x, NY, "sly", (-1, 0), -8)
    if t < T_SHOVE + 0.25:
        ex, ey = box_pt(t, BW2, -230)
        ex2, ey2 = box_pt(t, BW2, -110)
        x = max(ex, ex2) + NR - 4
        face = "squeezed" if t > T_SHOVE else "angry"
        return N(x, NY, face, (-1, 0), -14, hands=[(ex + 2, ey), (ex2 + 2, ey2)])
    if t < 6.1:
        return N(lerp(712, 760, seg(t, T_SHOVE + 0.25, 5.9)), NY, "wow" if t < 5.95 else "sly", (-1, 0), 0)
    if t < T_NIN1:
        p = seg(t, 6.1, T_NIN1)
        return N(lerp(760, PX, p), NY - hop(t, 6.1, 6.38, 70), "joy", (-1, 0), -10)
    # inside (R1 win)
    if t < T_NFALL:
        p = seg(t, T_NIN1, 6.38)
        if p < 1:
            return N(lerp(30, 0, p), NIN_LOC[1] - 40 * (1 - p), "joy", (0, 0), -8, 0.93, 0.93, inside=True)
        face = "happy" if t < T_LIFT0 else ("wow" if t < T_FLIP1 else "squeezed")
        return N(0, NIN_LOC[1], face, (0, 0), 0, 0.93, 0.93, inside=True)
    # ---------------- R2: drops out
    if t < T_NLAND2:
        p = ein(seg(t, T_NFALL, T_NLAND2))
        x0, y0 = box_pt(T_NFALL, 0, -124)
        return N(lerp(x0, 600, p), lerp(y0, NY, p), "dizzy", (0, 0), 180 + 180 * p)
    if t < 11.25:
        p = eout(seg(t, T_NLAND2 + 0.1, 11.25))
        sx, sy = squash(t, T_NLAND2, 0.25, 0.3)
        return N(lerp(600, 850, p), NY - hop(t, T_NLAND2 + 0.05, T_NLAND2 + 0.3, 40), "dizzy", (0, 0), 360 * p, sx, sy)
    if t < T_NREC2:
        return N(850, NY, "dizzy", (0, 0), 8 * math.sin(t * 7))
    if t < 12.2:
        return N(850, NY, "angry", (-1, 0), 8 * math.sin((t - T_NREC2) * 60))
    # ---------------- R3
    if t < T_IDEA3:
        b, sx, sy = pdance(t, 18, 19)
        return N(850, NY - b, "pain", (0, 0), 5 * math.sin(t * 19), sx, sy, cheek=0.3)
    if t < T_GRAB + 0.08:
        p = eio(seg(t, T_IDEA3 + 0.05, T_GRAB))
        return N(850, NY, "sly", (1, -0.8), 6, hands=[None, (lerp(900, HORN_HOME[0] + 10, p), lerp(NY - 10, HORN_HOME[1] + 20, p))])
    if t < 13.5:
        p = eio(seg(t, 13.05, 13.5))
        x = lerp(850, 700, p)
        hx, hy = lerp(HORN_HOME[0] + 10, x - 70, p), lerp(HORN_HOME[1] + 20, 1130, p)
        return N(x, NY - 10 * abs(math.sin(t * 14)), "sly", (-1, -0.3), -6, hands=[(hx, hy), None])
    if t < 13.72:
        return N(700, NY, "blow" if t < T_BURST3 + 0.05 else "wow", (-1, -0.4), -4, hands=[(630, 1130), None])
    if t < T_NIN3:
        p = seg(t, 13.72, T_NIN3)
        return N(lerp(700, PX, p), NY - hop(t, 13.72, 13.98, 70), "joy", (-1, 0), -10)
    if t < T_NOUT:
        p = seg(t, T_NIN3, 13.98)
        if p < 1:
            return N(lerp(40, 0, p), NIN_LOC[1] - 40 * (1 - p), "joy", (0, 0), -8, 0.93, 0.93, inside=True)
        if t < T_PEEK:
            return N(0, NIN_LOC[1], "happy", (0, 0), 0, 0.93, 0.93, inside=True)
        lx = lerp(0, 86, eout(seg(t, T_PEEK, T_PEEK + 0.3)))
        shake = 8 * math.sin((t - 17.2) * 30) if 17.2 <= t < 17.6 else 0
        face = "careful" if t < 17.85 else "wow"
        hand = (150 + shake, -205) if t < 17.85 else (148, -175)
        return N(lx, NIN_LOC[1], face, (1, 0), 6, 0.93, 0.93, hands=[hand, None], inside=True)
    # ---------------- final: hops out, fetches the roll
    if t < 18.4:
        p = seg(t, T_NOUT, 18.4)
        return N(lerp(PX + 40, 640, p), NY - hop(t, T_NOUT, 18.4, 50), "reach", (-1, -0.3), -6, hands=[(lerp(PX, 560, p), 1180), None])
    if t < T_THROW + 0.06:
        return N(640, NY, "reach", (-1, -0.5), -8, hands=[(560, 1150), None])
    if t < 18.82:
        return N(640, NY, "wow", (1, -1), 4)
    if t < T_CATCH:
        p = eio(seg(t, 18.82, T_CATCH))
        x = lerp(640, 930, p)
        return N(x, NY - run_bob(t, 28, 16), "reach", (1, 0.3), 14)
    if t < 19.55:
        return N(930, NY, "joy", (0, 0), 0, *squash(t, T_CATCH, 0.2, 0.15), hands=[(900, 1362), (960, 1362)])
    if t < T_REAL:
        face = "gape" if t < 20.2 else "sulk"
        return N(930, NY, face, (-1, -0.2), -4 if t < 20.2 else 2, hands=[(900, 1362), (960, 1362)])
    if t < 21.5:
        return N(930, NY, "sly", (-1, -0.2), -4, hands=[(900, 1362), (960, 1362)])
    # spins the roll on a fingertip / tosses it
    return N(930, NY - 6 * abs(math.sin(t * 5)), "wink" if t < 22.8 else "giggle", (-1, -0.3), -4 + 3 * math.sin(t * 5),
             hands=[(900, 1362), (lerp(960, 985, eio(seg(t, 21.5, 21.8))), lerp(1362, 1170, eio(seg(t, 21.5, 21.8))))])


def tp_state(t):
    """last roll: on holder (inside box) -> Grumpo's hand -> thrown -> Nibbo."""
    if t < T_BURST3:
        return None
    if t < T_PEEK:
        g = g_state(t)
        if g["inside"]:
            return None
        hx, hy = g["hands"][0] if g["hands"][0] else (g["x"] - 120, g["y"])
        return ("hand", hx, hy - 2, 0)
    if t < T_THROW:
        g = g_state(t)
        h = g["hands"][0]
        return ("hand", h[0], h[1] - lerp(2, 34, seg(t, 17.7, 17.9)), 0)
    if t < T_CATCH:
        p = seg(t, T_THROW, T_CATCH)
        x = lerp(530, 930, p)
        y = lerp(1060, 1350, p) - 4 * 260 * p * (1 - p)
        return ("fly", x, y, 900 * p)
    n = n_state(t)
    if t < 21.5:
        return ("hand", 930, 1350, 0)
    up = 0.0
    if 22.0 <= t < 22.55:
        up = 4 * 120 * seg(t, 22.0, 22.55) * (1 - seg(t, 22.0, 22.55))
    q = eio(seg(t, 21.5, 21.8))
    return ("hand", lerp(930, 985, q), lerp(1350, 1170 - 36 - up + (n["y"] - NY), q), (t - 21.5) * 520 * q)


def streamer(t):
    """paper ribbon unrolling behind the thrown roll."""
    if t < T_THROW or t > 20.4:
        return ""
    pts = []
    tend = min(t, T_CATCH)
    n = 18
    for k in range(n + 1):
        tt = lerp(T_THROW, tend, k / n)
        p = seg(tt, T_THROW, T_CATCH)
        x = lerp(530, 930, p)
        y = lerp(1060, 1350, p) - 4 * 260 * p * (1 - p)
        sag = 0
        if t > T_CATCH:
            sag = 120 * seg(t, T_CATCH, T_CATCH + 0.5) * math.sin(math.pi * k / n)
        pts.append((x, y + sag + 6 * math.sin(k * 1.3 + t * 8)))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    op = 1 - seg(t, 19.9, 20.4)
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round" opacity="{op:.2f}"/>'
            f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="12" stroke-linejoin="round" stroke-linecap="round" opacity="{op:.2f}"/>')


def horn_state(t):
    if t < T_GRAB + 0.05:
        return HORN_HOME[0], HORN_HOME[1], 0.0
    if t < 13.72:
        n = n_state(t)
        h = n["hands"][0] or n["hands"][1]
        rot = -55 if t > 13.35 else -20
        return h[0], h[1] + 4, rot
    if t < T_PICK:
        p = seg(t, 13.72, 13.92)
        y = lerp(1140, STAND - 30, ein(p))
        return lerp(640, 702, p), y, lerp(-55, -95, p)
    if t < 17.42:
        g = g_state(t)
        h = g["hands"][1]
        rot = -55 if t < 16.5 else lerp(-55, 20, seg(t, 16.5, 16.85))
        return h[0], h[1] + 4, rot
    p = seg(t, 17.42, 17.7)
    return lerp(465, 520, p), lerp(1234, STAND - 30, ein(p)), lerp(20, 95, p)


def tube_state(t):
    """empty cardboard tube held by whoever peeks out."""
    if T_PEEK <= t < 18.0:
        n = n_state(t)
        h = n["hands"][0]
        return ("local", h[0] + 6, h[1] - 26, 10 * math.sin(t * 30) if 17.2 <= t < 17.6 else 0)
    if 18.0 <= t < T_PEEK2:
        p = seg(t, 18.0, 18.35)
        return ("world", lerp(PX + 70, 690, p), lerp(1150, STAND - 22, ein(p)) - 40 * math.sin(p * math.pi), 200 * p)
    if t >= T_PEEK2:
        g = g_state(t)
        h = g["hands"][0]
        return ("local", h[0] + 6, h[1] - 28, 8 * math.sin(t * 16) if t > 21.0 else 0)
    return None


# ---------------------------------------------------------------- drawing: characters
def draw_g(ctx, g, t):
    s = GS
    o = grumpo(ctx, g["x"], g["y"], s, "none", g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    o += g_face5(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    # sweatband + race bib
    cid = ctx.uid("gb")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="127"/></clipPath>')
    o += (f'<g transform="translate({g["x"]:.1f} {g["y"]:.1f}) rotate({g["rot"]:.1f}) scale({s*g["sx"]:.3f} {s*g["sy"]:.3f})">'
          f'<g clip-path="url(#{cid})"><path d="M-140 -78 Q 0 -104 140 -78 L140 -54 Q 0 -80 -140 -54Z" fill="#e8343a" stroke="{OL}" stroke-width="5"/>'
          f'<path d="M-140 -70 Q 0 -95 140 -70" fill="none" stroke="#ffffff" stroke-width="5"/></g>'
          f'<g transform="translate(78 92) rotate(-20)"><rect x="-30" y="-22" width="60" height="44" rx="6" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
          f'<rect x="-30" y="-22" width="60" height="10" fill="#e8343a"/>'
          f'<text x="0" y="17" font-family="Fredoka" font-weight="700" font-size="26" text-anchor="middle" fill="{OL}">7</text>'
          f'<circle cx="-22" cy="-15" r="3" fill="#8a94a6"/><circle cx="22" cy="-15" r="3" fill="#8a94a6"/></g></g>')
    return o


def bloop_face_at(n, expr):
    s = NR / 48
    return (f'<g transform="translate({n["x"]:.1f} {n["y"]:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">'
            + bloop_face(expr, s * 1.05) + '</g>')


def draw_n(ctx, n, t):
    face = n["face"]
    o = nibbo(ctx, n["x"], n["y"], NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
    if face in ("joy", "nervous", "uhoh"):
        o += bloop_face_at(n, face)
    else:
        o += n_face5(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], face, t, n["look"], n.get("cheek", 0.0))
    cid = ctx.uid("nb")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="{NR-3}"/></clipPath>')
    k = NR / 112
    o += (f'<g transform="translate({n["x"]:.1f} {n["y"]:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]*k:.3f} {n["sy"]*k:.3f})">'
          f'<g clip-path="url(#{cid})"><path d="M-120 -76 Q 0 -100 120 -76 L120 -54 Q 0 -78 -120 -54Z" fill="#2f86e8" stroke="{OL}" stroke-width="4.5"/>'
          f'<path d="M-120 -68 Q 0 -92 120 -68" fill="none" stroke="#ffffff" stroke-width="4.5"/></g>'
          f'<g transform="translate(-70 74) rotate(22)"><rect x="-26" y="-19" width="52" height="38" rx="5" fill="#ffffff" stroke="{OL}" stroke-width="4.5"/>'
          f'<rect x="-26" y="-19" width="52" height="9" fill="#2f86e8"/>'
          f'<text x="0" y="15" font-family="Fredoka" font-weight="700" font-size="22" text-anchor="middle" fill="{OL}">8</text>'
          f'<circle cx="-19" cy="-13" r="2.6" fill="#8a94a6"/><circle cx="19" cy="-13" r="2.6" fill="#8a94a6"/></g></g>')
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


def sound_rings(x, y, p, ang=-90, n=3):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        q = cl(p * 1.6 - k * 0.25)
        if q <= 0 or q >= 1:
            continue
        r = 40 + 150 * q
        a0, a1 = math.radians(ang - 35), math.radians(ang + 35)
        x0, y0 = x + r * math.cos(a0), y + r * math.sin(a0)
        x1, y1 = x + r * math.cos(a1), y + r * math.sin(a1)
        o.append(f'<path d="M{x0:.1f} {y0:.1f} A {r:.1f} {r:.1f} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="15" stroke-linecap="round" opacity="{1-q:.2f}"/>'
                 f'<path d="M{x0:.1f} {y0:.1f} A {r:.1f} {r:.1f} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="#fff27a" stroke-width="8" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- drawing: world
def cone(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-34" y="-8" width="68" height="12" rx="3" fill="#e86a1a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-22 -8 L-7 -76 Q 0 -82 7 -76 L22 -8Z" fill="#ff8a2a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M-16 -32 L16 -32 L13 -46 L-13 -46Z" fill="#ffffff"/></g>')


def balloon_col(x, base, top, col1, col2):
    o = []
    y = base
    k = 0
    while y > top:
        c = col1 if k % 2 == 0 else col2
        o.append(f'<circle cx="{x-14:.0f}" cy="{y:.0f}" r="20" fill="{c}" stroke="{OL}" stroke-width="4"/><circle cx="{x+14:.0f}" cy="{y:.0f}" r="20" fill="{c}" stroke="{OL}" stroke-width="4"/>')
        y -= 30
        k += 1
    return "".join(o)


def world_back(t):
    o = [f'<rect x="-900" y="-800" width="3000" height="3000" fill="url(#sky2)"/>']
    o.append(sun(930, 640))
    o.append(cloud(260 + 10 * math.sin(t * 0.3), 640, 0.7))
    o.append(cloud(1100 - 8 * t, 520, 0.55))
    o.append(hills(-500, 1500, 1170))
    for k, x in enumerate([-120, 120, 420, 760, 1060, 1300]):
        o.append(tree(x, 1205 + 8 * math.cos(k), 1.0 + 0.12 * (k % 2)))
    # distant inflatable finish arch (checkered top band)
    ax0, ax1, ab, at = 40.0, 380.0, 1262.0, 1010.0
    o.append(balloon_col(ax0, ab, at + 30, "#ff5a6e", "#ffffff"))
    o.append(balloon_col(ax1, ab, at + 30, "#ff5a6e", "#ffffff"))
    o.append(f'<path d="M{ax0-34} {at+40} Q {(ax0+ax1)/2} {at-70} {ax1+34} {at+40} L{ax1+34} {at+90} Q {(ax0+ax1)/2} {at-20} {ax0-34} {at+90}Z" fill="#ff5a6e" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{ax0+20}" y="{at-6}" width="{ax1-ax0-40}" height="44" rx="6" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    for i in range(10):
        for j in range(2):
            if (i + j) % 2 == 0:
                o.append(f'<rect x="{ax0+20+i*(ax1-ax0-40)/10:.0f}" y="{at-6+j*22}" width="{(ax1-ax0-40)/10:.1f}" height="22" fill="#2a2a36"/>')
    # bunting
    o.append(f'<path d="M-300 760 Q 420 880 1400 770" fill="none" stroke="{OL}" stroke-width="5"/>')
    cols = ["#ff5a6e", "#ffd23a", "#3ac0ff", "#7be08a"]
    for i in range(22):
        x = -260 + i * 76
        q = (x + 300) / 1700
        y = (1 - q) ** 2 * 760 + 2 * (1 - q) * q * 880 + q * q * 770
        sw = 4 * math.sin(t * 3 + i)
        o.append(f'<path d="M{x-20:.0f} {y:.0f} L{x+20:.0f} {y+2:.0f} L{x+sw:.1f} {y+40:.0f}Z" fill="{cols[i%4]}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    # crowd barriers along the back of the road
    o.append(f'<rect x="-900" y="1268" width="3000" height="64" fill="#8fa0b4" opacity="0.25"/>')
    for x in range(-500, 1600, 220):
        o.append(f'<rect x="{x}" y="1262" width="210" height="66" rx="6" fill="none" stroke="{OL}" stroke-width="11"/>'
                 f'<rect x="{x}" y="1262" width="210" height="66" rx="6" fill="none" stroke="#c4ccd8" stroke-width="5"/>')
        for k in range(1, 7):
            o.append(f'<path d="M{x + k*30} 1266 V1326" stroke="{OL}" stroke-width="7"/><path d="M{x + k*30} 1266 V1326" stroke="#c4ccd8" stroke-width="3"/>')
        o.append(f'<path d="M{x+14} 1328 l-14 14 M{x+196} 1328 l14 14" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>')
    return "".join(o)


def road_svg():
    o = []
    top = STAND - 70
    o.append(f'<rect x="-900" y="{top:.0f}" width="3000" height="180" fill="#5d6474" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="-900" y="{top+6:.0f}" width="3000" height="20" fill="#6c7484"/>')
    # painted blue course line
    o.append(f'<path d="M-900 {top+128:.0f} H2100" stroke="#3a9cff" stroke-width="12"/>')
    for x in range(-800, 2000, 140):
        o.append(f'<path d="M{x} {top+156:.0f} h70" stroke="#e8ecf2" stroke-width="6" opacity="0.7"/>')
    rnd = random.Random(7)
    for k in range(50):
        x = rnd.uniform(-300, 1500)
        y = rnd.uniform(top + 30, top + 170)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(2, 4.5):.1f}" fill="#4c5262" opacity="0.7"/>')
    base = top + 180
    o.append(f'<rect x="-900" y="{base:.0f}" width="3000" height="26" fill="#c9ccd4" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-900" y="{base+26:.0f}" width="3000" height="900" fill="url(#dirt2)" stroke="{OL}" stroke-width="5"/>')
    for (x, y, rx, ry) in [(80, base + 140, 42, 24), (520, base + 260, 52, 30), (980, base + 150, 36, 22), (300, base + 380, 44, 26), (820, base + 420, 30, 18)]:
        o.append(f'<ellipse cx="{x}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    # drain pipe cross-section
    o.append(f'<path d="M-900 {base+90:.0f} H700 q40 0 40 40 V{base+330:.0f}" fill="none" stroke="{OL}" stroke-width="58"/>'
             f'<path d="M-900 {base+90:.0f} H700 q40 0 40 40 V{base+330:.0f}" fill="none" stroke="#9aa6b6" stroke-width="44"/>'
             f'<path d="M-900 {base+80:.0f} H690" stroke="#c6d0dc" stroke-width="8"/>')
    for x in (180, 470):
        o.append(f'<rect x="{x}" y="{base+60:.0f}" width="20" height="62" rx="4" fill="#7e8a9a" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M1040 {base+60:.0f} q-20 50 10 90 q20 34 -10 70" fill="none" stroke="#6a4027" stroke-width="6" stroke-linecap="round"/>')
    # worm
    o.append(f'<path d="M380 {base+520:.0f} q20 -16 40 0 t40 0" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M380 {base+520:.0f} q20 -16 40 0 t40 0" fill="none" stroke="#f08aa0" stroke-width="9" stroke-linecap="round"/>')
    return "".join(o)


CUPS = [(870 + 30 * i, TABLE_Y - 18) for i in range(0)]  # unused


def cup(x, y, rot=0.0, fallen=False):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<path d="M-13 -30 L13 -30 L9 0 L-9 0Z" fill="#ffffff" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-12 -22 L12 -22" stroke="#3a9cff" stroke-width="5"/></g>')


CUP_HOME = [(950 + 28 * i - 14 * r, TABLE_Y - 2 - 30 * r) for r in range(3) for i in range(3 - r)]
CUP_FALL = [(860, STAND - 6, 88), (930, STAND + 30, -84), (1010, STAND + 18, 95), (1080, STAND - 4, 0), (800, STAND + 40, -90), (1120, STAND + 36, 80)]


def table_svg(t):
    o = []
    # legs
    o.append(f'<path d="M{TABLE_X0+20} {TABLE_Y} L{TABLE_X0+4} {STAND-36} M{TABLE_X1-20} {TABLE_Y} L{TABLE_X1-4} {STAND-36}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M{TABLE_X0+20} {TABLE_Y} L{TABLE_X0+4} {STAND-36} M{TABLE_X1-20} {TABLE_Y} L{TABLE_X1-4} {STAND-36}" stroke="#9aa6b6" stroke-width="5" stroke-linecap="round"/>')
    shake = 0
    if T_NLAND1 - 0.05 <= t < T_NLAND1 + 0.4:
        shake = 5 * math.sin((t - T_NLAND1) * 60) * (1 - seg(t, T_NLAND1, T_NLAND1 + 0.4))
    o.append(f'<g transform="rotate({shake:.2f} {(TABLE_X0+TABLE_X1)/2} {TABLE_Y})">')
    o.append(f'<rect x="{TABLE_X0}" y="{TABLE_Y-8}" width="{TABLE_X1-TABLE_X0}" height="18" rx="4" fill="#f4f6fa" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{TABLE_X0} {TABLE_Y+10} h{TABLE_X1-TABLE_X0} l-10 34 h{-(TABLE_X1-TABLE_X0)+20}z" fill="#3a9cff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{TABLE_X0+30} {TABLE_Y+12} v28 M{TABLE_X0+90} {TABLE_Y+12} v28 M{TABLE_X0+150} {TABLE_Y+12} v28 M{TABLE_X0+210} {TABLE_Y+12} v28" stroke="#2a7ad8" stroke-width="4"/>')
    # water jug
    o.append(f'<rect x="1032" y="{TABLE_Y-92}" width="34" height="86" rx="10" fill="#8fd6ff" fill-opacity="0.85" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="1040" y="{TABLE_Y-112}" width="18" height="22" rx="4" fill="#3a9cff" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M1038 {TABLE_Y-60} h22" stroke="#ffffff" stroke-width="5" opacity="0.7"/>')
    o.append('</g>')
    # cups: pyramid -> scatter at Nibbo's crash
    for i, (x, y) in enumerate(CUP_HOME):
        if t < T_NLAND1 - 0.04:
            o.append(cup(x, y))
        else:
            fx, fy, fr = CUP_FALL[i]
            p = seg(t, T_NLAND1 - 0.04, T_NLAND1 + 0.55 + 0.05 * i)
            xx = lerp(x, fx, p)
            yy = lerp(y, fy, p) - 4 * (150 + 30 * i) * p * (1 - p)
            o.append(cup(xx, yy, fr * p + 360 * p * (1 if i % 2 else -1)))
    return "".join(o)


def splash_fx(t):
    if not (T_NLAND1 - 0.04 <= t < T_NLAND1 + 0.6):
        return ""
    p = seg(t, T_NLAND1 - 0.04, T_NLAND1 + 0.6)
    o = []
    for k in range(9):
        a = math.radians(-160 + k * 18)
        d = 40 + 150 * eout(p)
        x = 960 + d * math.cos(a)
        y = TABLE_Y - 30 + d * math.sin(a) + 260 * p * p
        o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{11 - 5*p:.1f}" ry="{15 - 6*p:.1f}" fill="#8fd6ff" stroke="#2a7ad8" stroke-width="3" opacity="{1-p:.2f}"/>')
    return "".join(o)


EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.22"/></radialGradient>')


# ---------------------------------------------------------------- camera
CAM = [(0.0, (480, 1080, 1.26)), (0.9, (540, 1080, 1.32)), (1.3, (640, 1085, 1.30)), (1.9, (680, 1090, 1.32)),
       (2.5, (630, 1085, 1.34)), (2.8, (620, 1075, 1.40)), (3.3, (620, 1075, 1.40)), (4.3, (620, 1075, 1.32)),
       (5.5, (580, 1070, 1.28)), (6.1, (470, 1080, 1.30)), (6.6, (450, 1085, 1.36)), (7.1, (470, 1085, 1.34)),
       (7.6, (560, 1080, 1.38)), (8.4, (540, 1070, 1.32)), (9.0, (520, 1035, 1.26)), (10.6, (540, 1045, 1.26)),
       (11.3, (620, 1075, 1.30)), (12.2, (700, 1085, 1.36)), (13.1, (720, 1085, 1.36)), (13.6, (620, 1075, 1.30)),
       (14.2, (470, 1080, 1.30)), (14.9, (480, 1080, 1.32)), (15.9, (560, 1080, 1.34)), (16.8, (560, 1075, 1.38)),
       (17.5, (580, 1075, 1.38)), (18.6, (620, 1080, 1.30)), (19.5, (700, 1085, 1.28)), (20.4, (680, 1080, 1.32)),
       (21.4, (720, 1085, 1.36)), (DUR, (740, 1090, 1.44))]
SHAKES = [(T_SLAM1, 6, 0.25), (T_NLAND1, 8, 0.3), (T_JOLT1, 5, 0.2), (T_BURST1, 7, 0.3), (T_GLAND1, 10, 0.35),
          (T_SLAM2, 5, 0.2), (T_NLAND2, 6, 0.25), (T_DOWN, 12, 0.4), (T_SLAM3, 5, 0.2), (T_HONK, 12, 0.5),
          (T_SLAM4, 5, 0.2), (T_STOMP + 0.2, 6, 0.25), (T_HONK2, 8, 0.4), (T_SLAM5, 6, 0.25)]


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
    bs = box_state(t)
    L = [world_back(t), road_svg()]
    # cones (back edge)
    L.append(cone(110, STAND - 60, 0, 0.9))
    L.append(cone(1180, STAND - 60, 0, 0.9))
    L.append(table_svg(t))
    hx, hy, hr = horn_state(t)
    horn_in_hand = T_GRAB + 0.05 <= t < 13.72 or T_PICK <= t < 17.42
    if not horn_in_hand:
        L.append(horn_svg(hx, hy, hr, 0.9))
    # box shadow
    bx_c, _ = box_pt(t, 0, 0, bs)
    lift = BB - box_pt(t, 0, -BH / 2, bs)[1] - BH / 2
    L.append(shadow(bx_c, STAND - 8, 170, cl(1 - lift / 400)))
    if not g["inside"]:
        L.append(shadow(g["x"], STAND + 4, 120 * g["sx"], cl(1 - (GY - g["y"]) / 500)))
    if not n["inside"]:
        L.append(shadow(n["x"], STAND + 4, 110 * n["sx"], cl(1 - (NY - n["y"]) / 500)))
    # occupant (box-local)
    occ = ""
    tub = tube_state(t)
    if g["inside"]:
        occ += g_body(ctx, g, t)
    if n["inside"]:
        occ += n_body(ctx, n, t)
    front = ""
    if tub and tub[0] == "local":
        front += tube_svg(tub[1], tub[2], tub[3], 1.0)
    if g["inside"]:
        front += g_hands(g)
    if n["inside"]:
        front += n_hands(n)
    clip_id = ctx.uid("dw")
    ctx.defs.append(f'<clipPath id="{clip_id}"><rect x="{DL}" y="{DT}" width="{DR-DL}" height="{DBm-DT}"/></clipPath>')
    L.append(box_body_svg(t, bs, occ, clip_id, front))
    # characters outside
    if tub and tub[0] == "world":
        L.append(tube_svg(tub[1], tub[2], tub[3], 1.0))
    order = []
    if not g["inside"]:
        order.append(("g", g))
    if not n["inside"]:
        order.append(("n", n))
    # Nibbo in front during the intro bump & R1 shove, Grumpo in front otherwise
    for kind, c in order:
        L.append(g_body(ctx, c, t) if kind == "g" else n_body(ctx, c, t))
    if horn_in_hand:
        L.append(horn_svg(hx, hy, hr, 0.9))
    tp = tp_state(t)
    L.append(streamer(t))
    if tp:
        L.append(tp_svg(tp[1], tp[2], 34, tp[3]))
    if not g["inside"]:
        L.append(g_hands(g))
    if not n["inside"]:
        L.append(n_hands(n))
    L.append(splash_fx(t))

    # ---------------- effects
    FX = []
    if 0.08 <= t < 0.8:
        p = seg(t, 0.08, 0.8)
        FX.append(symbol(150, GY - 170, "!", p))
        FX.append(symbol(370, NY - 160, "!", p))
    if 0.0 <= t < 0.42:
        FX.append(glint(PX + 110, BB - 470, seg(t, 0.0, 0.42), 0.8))
    if T_SPRINT <= t < T_BUMP:
        FX.append(speed_lines(g["x"] - 140, g["y"], 0, 0.8))
        FX.append(speed_lines(n["x"] - 125, n["y"], 0, 0.7))
    if T_BUMP <= t < T_BUMP + 0.3:
        FX.append(impact(560, NY, seg(t, T_BUMP, T_BUMP + 0.3)))
    for ts in SLAMS:
        if ts <= t < ts + 0.3:
            x, y = box_pt(t, 0, -210, bs)
            FX.append(burst_lines(x, y, seg(t, ts, ts + 0.3), 150, 230, 10, "#ffffff", 7))
    if T_NLAND1 <= t < T_NLAND1 + 0.3:
        FX.append(impact(960, NY - 40, seg(t, T_NLAND1, T_NLAND1 + 0.3)))
    if T_NLAND1 + 0.1 <= t < T_NREC1:
        FX.append(stars_ring(960, NY - 130, t, 55))
    for kt in T_KN:
        if kt <= t < kt + 0.25:
            FX.append(burst_lines(600, 1176, seg(t, kt, kt + 0.25), 20, 60, 6, "#fff6a8", 5))
    if T_JOLT1 <= t < T_JOLT1 + 0.7:
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, T_JOLT1, T_JOLT1 + 0.7)))
    if 3.5 <= t < T_IDEA1 or 12.25 <= t < T_IDEA3:
        FX.append(sweat(n["x"] + 85, n["y"] - 80, ((t * 2.6) % 1), 0.9))
    if T_IDEA1 <= t < T_IDEA1 + 0.6:
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, T_IDEA1 - 0.05, T_IDEA1 + 0.6), "#ff8a00"))
    if T_ROCK0 + 0.3 <= t < T_SHOVE:
        FX.append(sweat(n["x"] + 70, n["y"] - 90, ((t * 3) % 1), 0.9))
    if T_BURST1 <= t < T_BURST1 + 0.3:
        x, y = box_pt(t, 0, -200, bs)
        FX.append(impact(x, y, seg(t, T_BURST1, T_BURST1 + 0.3)))
    if T_BURST1 <= t < T_GLAND1:
        FX.append(speed_lines(g["x"] + 120, g["y"] - 20, 200, 0.8))
    if T_GLAND1 <= t < T_GLAND1 + 0.45:
        FX.append(dust(215, STAND, seg(t, T_GLAND1, T_GLAND1 + 0.45), 7, 190))
    if T_GLAND1 + 0.1 <= t < T_GREC1:
        FX.append(stars_ring(215, GY - 145, t, 70))
    if 7.85 <= t < 8.4:
        FX.append(sweat(g["x"] + 105, g["y"] - 95, ((t * 2.6) % 1), 1.0))
    if T_LIFT0 <= t < T_LIFT1:
        FX.append(sweat(g["x"] - 110, g["y"] - 90, ((t * 3) % 1), 1.0))
    if T_FLIP1 <= t < T_SHAKE1:
        for k in range(2):
            x, y = box_pt(t, 0, -BH / 2, bs)
            FX.append(f'<path d="M{x-200:.0f} {y-60+60*k:.0f} q-24 20 0 40 M{x+200:.0f} {y-60+60*k:.0f} q24 20 0 40" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.85"/>')
    if T_NLAND2 <= t < T_NLAND2 + 0.3:
        FX.append(impact(600, NY + 30, seg(t, T_NLAND2, T_NLAND2 + 0.3)))
    if 11.25 <= t < T_NREC2:
        FX.append(stars_ring(850, NY - 130, t, 55))
    if T_DOWN <= t < T_DOWN + 0.5:
        FX.append(dust(PX, STAND, seg(t, T_DOWN, T_DOWN + 0.5), 8, 260))
    if T_IDEA3 <= t < T_IDEA3 + 0.6:
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, T_IDEA3 - 0.05, T_IDEA3 + 0.6), "#ff8a00"))
    if 0 <= t - 12.3 < 0.45 or 13.1 <= t < 13.5:
        pass
    if T_HONK <= t < T_HONK + 0.7:
        FX.append(sound_rings(hx - 40, hy - 50, seg(t, T_HONK, T_HONK + 0.7), -150, 3))
    if T_HONK2 <= t < T_HONK2 + 0.7:
        FX.append(sound_rings(hx - 30, hy - 50, seg(t, T_HONK2, T_HONK2 + 0.7), -120, 3))
    if T_BURST3 <= t < T_BURST3 + 0.3:
        x, y = box_pt(t, 0, -200, bs)
        FX.append(impact(x, y, seg(t, T_BURST3, T_BURST3 + 0.3)))
    if 13.74 <= t < 14.15:
        FX.append(speed_lines(g["x"] + 150, g["y"], 180, 0.9))
        FX.append(dust(g["x"] + 120, STAND, seg(t, 13.74, 14.15), 5, 120))
    if T_SCREECH <= t < T_SCREECH + 0.4:
        FX.append(dust(cxx - 540 / z + 30, STAND, seg(t, T_SCREECH, T_SCREECH + 0.4), 6, 140))
    if T_BACK0 <= t < T_BACK1:
        FX.append(speed_lines(g["x"] - 140, g["y"], 0, 0.8))
    if 14.85 <= t < 15.5:
        FX.append(symbol(g["x"], g["y"] - 175, "!", seg(t, 14.85, 15.5)))
    if T_STOMP + 0.2 <= t < T_STOMP + 0.55:
        FX.append(dust(330, STAND, seg(t, T_STOMP + 0.2, T_STOMP + 0.55), 6, 150))
    if 16.45 <= t < 16.95:
        FX.append(sweat(g["x"] + 105, g["y"] - 100, seg(t, 16.45, 16.95), 1.0))
    if 17.3 <= t < 17.95:
        x, y = box_pt(t, 72, -124 - 140, bs)
        FX.append(symbol(x, y, "?", seg(t, 17.3, 17.95), "#3a9cff"))
    if T_GLINT - 0.05 <= t < T_GLINT + 0.5 and tp:
        FX.append(glint(tp[1] + 30, tp[2] - 30, seg(t, T_GLINT - 0.05, T_GLINT + 0.5), 1.0))
    if 18.82 <= t < T_CATCH:
        FX.append(speed_lines(n["x"] - 125, n["y"], 0, 0.8))
    if T_CATCH <= t < T_CATCH + 0.5:
        FX.append(star_twinkle(930, 1230, seg(t, T_CATCH, T_CATCH + 0.5)))
    if 19.55 <= t < 20.1:
        FX.append(symbol(n["x"], n["y"] - 165, "!", seg(t, 19.55, 20.1)))
    if T_AHH <= t < T_AHH + 0.8:
        x, y = box_pt(t, 0, -520, bs)
        for k in range(3):
            FX.append(heart_pop(x - 60 + 60 * k, y - 10 * k, cl(seg(t, T_AHH, T_AHH + 0.8) * 1.2 - 0.12 * k), 0.8))
    if T_PEEK2 + 0.35 <= t < 21.2:
        x, y = box_pt(t, 72, -134 - 160, bs)
        FX.append(symbol(x, y, "?", seg(t, T_PEEK2 + 0.35, 21.2), "#3a9cff"))
    if 21.3 <= t:
        x, y = box_pt(t, 120, -260, bs)
        FX.append(sweat(x, y, ((t - 21.3) * 2.2) % 1, 1.0))
    if T_REAL - 0.05 <= t < T_REAL + 0.55:
        FX.append(glint(n["x"] + 70, n["y"] - 120, seg(t, T_REAL - 0.05, T_REAL + 0.55), 0.8))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#78bdf5"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Marathon emergency:", "ONLY 1 TOILET!"))


def heart_pop(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = min(1, p * 5) * s
    yy = y - 50 * p
    return (f'<g transform="translate({x:.1f} {yy:.1f}) scale({sc:.2f})" opacity="{1 - max(0, p - 0.7) / 0.3:.2f}">'
            '<path d="M0 22 C -34 0 -30 -26 -12 -26 C -4 -26 0 -18 0 -14 C 0 -18 4 -26 12 -26 C 30 -26 34 0 0 22Z" fill="#ff4a6a" stroke="#221c2e" stroke-width="5"/></g>')


# ---------------------------------------------------------------- sound
def build_sfx():
    for k in range(4):
        sfx(0.02 + k * 0.11, "footstep", 0.35, 1.3)
    sfx(0.1, "gasp", 0.5, 1.1); sfx(0.14, "gasp", 0.4, 1.7)
    sfx(T_SPRINT, "zoom", 0.6, 1.0)
    for k in range(4):
        sfx(T_SPRINT + 0.04 + k * 0.1, "footstep", 0.55, 0.9 + 0.06 * k)
    sfx(0.9, "door_creak", 0.5, 1.4)
    sfx(T_BUMP, "boing", 0.8, 0.8); sfx(T_BUMP + 0.01, "thud", 0.6, 1.1); sfx(T_BUMP + 0.04, "yelp", 0.45, 1.9)
    sfx(T_BUMP + 0.05, "whoosh", 0.5, 1.4)
    sfx(1.16, "hop", 0.45, 1.0)
    sfx(T_SLAM1, "door_slam", 0.9, 1.0); sfx(T_SLAM1 + 0.02, "lock_click", 0.6, 1.0)
    sfx(T_NLAND1 - 0.03, "clatter", 0.8, 1.2); sfx(T_NLAND1, "splash_small", 0.7, 1.0); sfx(T_NLAND1 + 0.02, "thud", 0.6, 1.3)
    for k in range(4):
        sfx(T_NLAND1 + 0.3 + k * 0.12, "cup_plunk", 0.35, 1.0 + 0.1 * k)
    sfx(T_NLAND1 + 0.2, "tweet", 0.35, 1.6)
    sfx(T_NREC1, "shaker", 0.3, 1.6)
    sfx(2.3, "zoom", 0.4, 1.4)
    for k in range(3):
        sfx(2.33 + k * 0.09, "footstep", 0.4, 1.4)
    for kt in T_KN:
        sfx(kt, "box_knock", 0.9, 1.0)
    sfx(T_JOLT1, "thud", 0.8, 0.8); sfx(T_JOLT1 + 0.02, "grumble", 0.8, 0.9); sfx(T_JOLT1 + 0.05, "yelp", 0.4, 1.9)
    for k in range(6):
        sfx(3.5 + k * 0.09, "squeak", 0.12, 1.8 + 0.1 * (k % 2))
    sfx(3.6, "tummy", 0.5, 1.4)
    sfx(T_IDEA1 - 0.05, "ding", 0.5, 1.6)
    sfx(4.15, "sneak", 0.35, 1.3)
    tt = T_ROCK0
    k = 0
    while tt < T_SHOVE:
        sfx(tt + 0.14, "creak", 0.35 + 0.05 * k, 0.9 + 0.04 * k)
        sfx(tt + 0.28, "thud", 0.25 + 0.06 * k, 1.0)
        tt += 1 / 1.8 / 2
        k += 1
    sfx(4.5, "strain", 0.45, 1.6); sfx(5.0, "grumble", 0.4, 1.1)
    sfx(T_SHOVE, "strain", 0.6, 1.7); sfx(T_SHOVE + 0.05, "wobble", 0.6, 1.0)
    sfx(T_BURST1, "door_slam", 0.6, 1.3); sfx(T_BURST1 + 0.02, "cork_pop", 0.8, 0.8); sfx(T_BURST1 + 0.04, "yelp", 0.7, 0.9)
    sfx(T_BURST1 + 0.05, "whoosh", 0.6, 0.9)
    sfx(T_SHOVE + 0.25, "thud", 0.7, 0.8); sfx(5.95, "wood_bump", 0.5, 1.0)
    sfx(T_GLAND1, "thud", 1.0, 0.7); sfx(T_GLAND1 + 0.2, "tweet", 0.4, 1.4)
    sfx(6.1, "hop", 0.5, 1.6); sfx(6.12, "laugh", 0.4, 1.5)
    sfx(T_SLAM2, "door_slam", 0.9, 1.05); sfx(T_SLAM2 + 0.02, "lock_click", 0.6, 1.1)
    sfx(T_GREC1, "shaker", 0.3, 1.2)
    for k in range(3):
        sfx(7.12 + k * 0.11, "footstep", 0.55, 0.8)
    sfx(T_HANDLE, "lock_click", 0.8, 0.9); sfx(T_HANDLE + 0.14, "lock_click", 0.8, 1.0); sfx(T_HANDLE + 0.05, "clank", 0.3, 1.4)
    for k in range(6):
        sfx(7.9 + k * 0.09, "squeak", 0.15, 1.2 + 0.1 * (k % 2))
    sfx(7.95, "tummy", 0.6, 0.9); sfx(8.4, "grumble", 0.7, 0.85)
    sfx(8.5, "footstep", 0.5, 0.8); sfx(8.66, "footstep", 0.5, 0.82)
    sfx(T_LIFT0, "strain", 0.9, 0.8); sfx(T_LIFT0 + 0.1, "creak", 0.5, 0.8)
    sfx(T_LIFT1, "whoosh", 0.6, 0.8); sfx(T_LIFT1 + 0.05, "yelp", 0.5, 1.9)
    k = 0
    tt = T_FLIP1
    while tt < T_SHAKE1:
        sfx(tt, "shaker", 0.6, 1.0 + 0.05 * (k % 3)); sfx(tt + 0.02, "wood_bump", 0.3, 1.3)
        tt += 1 / 6.5
        k += 1
    sfx(T_FLIP1 + 0.1, "laugh", 0.6, 0.8)
    sfx(T_DOOR2, "door_creak", 0.5, 1.6)
    sfx(T_NFALL, "fall_whistle", 0.4, 1.8)
    sfx(T_NLAND2, "squish", 0.8, 1.1); sfx(T_NLAND2 + 0.02, "thud", 0.5, 1.4)
    sfx(T_NLAND2 + 0.3, "ball_roll", 0.4, 1.6)
    sfx(T_UNFLIP0, "whoosh", 0.5, 0.8)
    sfx(T_DOWN, "thud", 1.0, 0.6); sfx(T_DOWN + 0.02, "wood_bump", 0.6, 0.7)
    sfx(11.47, "hop", 0.5, 1.0)
    sfx(T_SLAM3, "door_slam", 0.9, 0.95); sfx(T_SLAM3 + 0.02, "lock_click", 0.6, 0.95)
    sfx(11.5, "tweet", 0.35, 1.6)
    sfx(T_NREC2, "shaker", 0.3, 1.6)
    for k in range(7):
        sfx(12.25 + k * 0.08, "squeak", 0.15, 1.9 + 0.1 * (k % 2))
    sfx(12.3, "tummy", 0.6, 1.5)
    sfx(T_IDEA3 - 0.05, "ding", 0.5, 1.7)
    sfx(T_GRAB, "tink", 0.4, 1.0)
    sfx(13.05, "tiptoe", 0.5, 1.2)
    sfx(T_HONK, "honk", 1.0, 1.0)
    sfx(T_BURST3, "door_slam", 0.7, 1.3); sfx(T_BURST3 + 0.02, "cork_pop", 0.6, 0.9)
    sfx(T_BURST3 + 0.08, "zoom", 0.8, 0.8)
    for k in range(5):
        sfx(13.76 + k * 0.07, "footstep", 0.6, 0.9 + 0.05 * k)
    sfx(13.78, "clatter", 0.5, 1.4)
    sfx(13.75, "hop", 0.5, 1.6)
    sfx(T_SLAM4, "door_slam", 0.9, 1.1); sfx(T_SLAM4 + 0.02, "lock_click", 0.6, 1.15)
    sfx(T_SCREECH, "tire_screech", 0.8, 1.2)
    sfx(T_BACK0, "zoom", 0.6, 1.2)
    for k in range(3):
        sfx(T_BACK0 + 0.1 + k * 0.1, "footstep", 0.5, 0.9)
    sfx(14.86, "gasp", 0.8, 0.8)
    sfx(15.15, "grumble", 0.8, 0.8)
    sfx(T_STOMP + 0.2, "thud", 0.9, 0.7)
    sfx(15.65, "footstep", 0.5, 0.8); sfx(15.8, "footstep", 0.5, 0.82)
    sfx(T_PICK, "tink", 0.4, 0.9)
    sfx(T_HONK2, "honk", 0.95, 0.92)
    sfx(16.55, "cricket", 0.6, 1.0)
    sfx(T_PEEK, "door_creak", 0.6, 1.2)
    sfx(17.2, "shaker", 0.3, 2.0)
    sfx(17.32, "blip", 0.35, 1.2)
    sfx(17.48, "clatter", 0.4, 1.3)
    sfx(17.62, "blip", 0.35, 1.5)
    sfx(T_GLINT, "shine", 0.6, 1.2)
    sfx(17.95, "gasp", 0.5, 1.8)
    sfx(18.02, "door_creak", 0.4, 1.6); sfx(T_NOUT, "hop", 0.5, 1.6)
    sfx(18.55, "whoosh", 0.3, 0.9)
    sfx(T_THROW, "whoosh", 0.8, 1.0); sfx(T_THROW + 0.05, "unravel", 0.6, 1.1)
    sfx(18.84, "zoom", 0.6, 1.4)
    for k in range(4):
        sfx(18.9 + k * 0.1, "footstep", 0.4, 1.4)
    sfx(18.85, "hop", 0.5, 1.0)
    sfx(T_SLAM5, "door_slam", 1.0, 0.95); sfx(T_SLAM5 + 0.02, "lock_click", 0.7, 0.95)
    sfx(T_CATCH, "glove_catch", 0.6, 1.4); sfx(T_CATCH + 0.04, "ding", 0.4, 1.6)
    sfx(19.56, "gasp", 0.6, 1.6)
    sfx(T_AHH, "ahh", 0.8, 0.85)
    sfx(20.25, "sigh", 0.5, 1.5)
    sfx(T_PEEK2, "door_creak", 0.6, 1.0)
    sfx(20.95, "gulp", 0.6, 0.9)
    sfx(T_REAL, "ding", 0.5, 1.4)
    sfx(21.3, "tummy", 0.7, 0.85)
    sfx(21.6, "whirr", 0.4, 1.6)
    sfx(22.0, "whoosh", 0.3, 1.6); sfx(22.53, "glove_catch", 0.4, 1.6)
    sfx(22.7, "laugh", 0.5, 1.7)
    sfx(23.1, "grumble", 0.4, 1.2)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
