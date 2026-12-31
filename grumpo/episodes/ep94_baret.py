"""Grumpo & Nibbo — Episode 94: 1 hard hat, 2 heads – heads up! (construction site, 60 fps).

1 thing, 2 people: the site's ONLY hard hat; stuff keeps falling from the crane, each drop 10x heavier
(counter INCOMING 1 KG -> 10 -> 100 -> 1,000 KG). Structure R (outside trigger exploited):
  intro  both lunge for the hard hat on the sign post, tug of war, it pops up and lands on Grumpo.
  1 KG   a wrench falls - TINK off Grumpo's hat, ricochets and bonks Nibbo. Grumpo laughs.
  10 KG  Nibbo slams the raised end of a plank seesaw: Grumpo (on the other end) is launched, the hat flies
         to Nibbo, and Grumpo meets the falling brick at the apex with his bare head (big lump).
  100 KG Grumpo lifts the hatted Nibbo over his head as a shield: the cement bucket BONGs on her hat,
         the hat pops onto Grumpo's lump, the bucket lands upside down over Nibbo.
  1,000 KG  Nibbo sulks on the plank's low end; Grumpo calmly walks to his lunchbox. The steel beam lands on the
         raised end: Nibbo is catapulted up and ends dangling from the crane hook.
End: Grumpo wins - eats his sandwich sitting on the fallen beam, hat on his lump, Nibbo hanging above.
Hook: "1 hard hat, 2 heads:" / "HEADS UP!"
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



# ================================================================ EPISODE 94
DUR = 20.0
STAND = 1400.0
GY = STAND - GR
NY = STAND - NR
YEL, YELS = "#ffc21a", "#e0920a"

# plank seesaw (cinder block fulcrum)
PIV = (360.0, STAND - 67.0)
PHALF = 190.0
PANG = 17.0
POST_X = 660.0
PEG_Y = 1190.0
HOOK_X = 486.0
TROLLEY_Y = 470.0
HOOK_L = 262.0
BOX_X = 905.0           # lunchbox on cinder blocks
BOX_Y = STAND - 112 - 26

T_TUGE = 1.75           # hat pops out of the tug
T_HAT1 = 2.32           # hat lands on Grumpo
T_C1 = 3.0              # INCOMING 1 KG
T_TINK = 3.7            # wrench hits Grumpo's hat
T_NBONK = 4.3           # wrench bonks Nibbo
T_IDEA = 5.75
T_C2 = 6.0              # 10 KG
T_SLAM = 7.5            # Nibbo slams the raised plank end
T_FLIP = 7.62
T_BRICK = 7.95          # brick meets Grumpo at the apex
T_GLAND = 8.45
T_HAT2 = 8.3            # hat lands on Nibbo
T_C3 = 9.6              # 100 KG
T_GIDEA = 9.85
T_LIFT = 10.55
T_BONG = 11.0
T_HATOFF = 11.12
T_HAT3 = 11.6           # hat on Grumpo (on the lump)
T_DROPN = 11.3
T_BUCKET = 11.9         # bucket lands over Nibbo
T_UNBUCKET = 13.0
T_HOPN = 13.6
T_SITN = 14.2
T_C4 = 14.4             # 1,000 KG
T_PICK = 15.4
T_BEAM = 15.75
T_FLIP2 = 15.85
T_GRAB = 16.35
T_SIT = 17.45
T_OPEN = 17.7
T_BITE1 = 18.3
T_BITE2 = 19.3


def plank_ang(t):
    if t < T_SLAM:
        return -PANG
    if t < T_FLIP:
        return lerp(-PANG, PANG, eout(seg(t, T_SLAM, T_FLIP)))
    if t < T_BEAM:
        # small wobble after the flip
        k = t - T_FLIP
        return PANG - 3 * math.exp(-k * 6) * math.sin(k * 30) if k < 1.2 else PANG
    if t < T_FLIP2:
        return lerp(PANG, -PANG, eout(seg(t, T_BEAM, T_FLIP2)))
    k = t - T_FLIP2
    return -PANG + (2.5 * math.exp(-k * 6) * math.sin(k * 30) if k < 1.2 else 0)


def pl(u, v, ang=None, t=0.0):
    a = math.radians(plank_ang(t) if ang is None else ang)
    return PIV[0] + u * math.cos(a) - v * math.sin(a), PIV[1] + u * math.sin(a) + v * math.cos(a)


G_ON_PLANK = (-140.0, -11.0 - GR)
N_ON_PLANK = (170.0, -11.0 - NR)


# ---------------------------------------------------------------- props
def hardhat(x, y, rot=0.0, s=1.0):
    """origin = brim centre."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M-92 0 Q -94 -96 0 -98 Q 94 -96 92 0Z" fill="{YELS}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-80 -4 Q -84 -86 -6 -90 Q 64 -88 78 -30 Q 40 -60 -10 -56 Q -60 -50 -80 -4Z" fill="{YEL}"/>'
            f'<path d="M-16 -97 Q -18 -40 -14 -2 L14 -2 Q 18 -40 16 -97Z" fill="#ffd95a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-126 2 Q 0 -18 126 2 Q 132 14 120 16 Q 0 2 -120 16 Q -132 14 -126 2Z" fill="{YEL}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-112 8 Q 0 -6 112 8" fill="none" stroke="{YELS}" stroke-width="4"/>'
            '<ellipse cx="-48" cy="-62" rx="22" ry="10" fill="#fff8d0" opacity="0.75" transform="rotate(-38 -48 -62)"/>'
            '</g>')


def hat_icon(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
            f'<path d="M-30 6 Q -30 -28 0 -29 Q 30 -28 30 6Z" fill="{YEL}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-42 8 h84" stroke="{OL}" stroke-width="10" stroke-linecap="round"/><path d="M-40 8 h80" stroke="{YEL}" stroke-width="5" stroke-linecap="round"/></g>')


def sign_board(t):
    x = POST_X
    o = [f'<rect x="{x-10}" y="1030" width="20" height="{STAND-1030+4}" rx="4" fill="#9aa3b0" stroke="{OL}" stroke-width="5"/>',
         f'<rect x="{x-10}" y="1032" width="7" height="{STAND-1036}" fill="#c2c9d3"/>']
    # board with two icons: hard hat = OK, falling brick
    o.append(f'<rect x="{x-118}" y="940" width="236" height="116" rx="14" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{x-108}" y="950" width="216" height="96" rx="9" fill="#2f7be0"/>'
             f'<circle cx="{x-52}" cy="998" r="38" fill="#ffffff"/>' + hat_icon(x - 52, 1006, 0.9) +
             f'<path d="M{x+52} 962 L{x+92} 1034 L{x+12} 1034Z" fill="#ffd23a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<rect x="{x+38}" y="980" width="28" height="16" rx="3" fill="#d4553a" stroke="{OL}" stroke-width="3.5"/>'
             f'<path d="M{x+52} 1000 v18 m-8 -8 l8 9 l8 -9" fill="none" stroke="{OL}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    # peg
    o.append(f'<path d="M{x+6} {PEG_Y-4} h40 q10 0 10 -10" fill="none" stroke="{OL}" stroke-width="11" stroke-linecap="round"/>'
             f'<path d="M{x+6} {PEG_Y-4} h40 q10 0 10 -10" fill="none" stroke="#c2c9d3" stroke-width="5" stroke-linecap="round"/>')
    return "".join(o)


def wrench_svg(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-46" y="-9" width="92" height="18" rx="7" fill="#b8c2cf" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M40 -22 a24 24 0 1 1 0 44 l0 -14 l14 -8 l-14 -8z" fill="#b8c2cf" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<circle cx="-50" cy="0" r="18" fill="#b8c2cf" stroke="{OL}" stroke-width="5"/><circle cx="-50" cy="0" r="7" fill="{OL}"/>'
            '<path d="M-30 -3 h56" stroke="#e8eef5" stroke-width="4"/></g>')


def brick_svg(x, y, rot=0.0, half=0):
    return f'<g transform="translate({x:.1f} {y:.1f}) scale(1.3) translate({-x:.1f} {-y:.1f})">' + _brick(x, y, rot, half) + '</g>'


def _brick(x, y, rot=0.0, half=0):
    if half == 0:
        body = (f'<rect x="-58" y="-26" width="116" height="52" rx="5" fill="#d4553a" stroke="{OL}" stroke-width="6"/>'
                '<rect x="-52" y="-22" width="104" height="10" rx="3" fill="#e8795a"/>'
                '<circle cx="-30" cy="4" r="7" fill="#8a2e1c"/><circle cx="0" cy="4" r="7" fill="#8a2e1c"/><circle cx="30" cy="4" r="7" fill="#8a2e1c"/>')
    else:
        sgn = -1 if half == 1 else 1
        body = (f'<g transform="scale({sgn} 1)"><path d="M-58 -26 H0 l-8 18 l10 12 l-6 22 H-58Z" fill="#d4553a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                '<circle cx="-30" cy="4" r="7" fill="#8a2e1c"/><rect x="-52" y="-22" width="40" height="10" rx="3" fill="#e8795a"/></g>')
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">{body}</g>'


def bucket_svg(x, y, rot=0.0, full=True, s=1.0):
    """origin = bucket centre (upright: rim at top)."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">']
    o.append(f'<path d="M-118 -76 L-92 76 Q 0 90 92 76 L118 -76Z" fill="#8c96a6" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             '<path d="M-104 -60 L-84 64 Q -40 72 -30 72 L-50 -64Z" fill="#a9b3c2"/>'
             f'<path d="M-112 -36 Q 0 -24 112 -36 M-100 40 Q 0 52 100 40" fill="none" stroke="{OL}" stroke-width="5" opacity="0.6"/>')
    if full:
        o.append(f'<ellipse cx="0" cy="-74" rx="114" ry="18" fill="#b9bcc2" stroke="{OL}" stroke-width="6"/>'
                 '<ellipse cx="-30" cy="-78" rx="36" ry="6" fill="#d8dbe0"/>')
    else:
        o.append(f'<ellipse cx="0" cy="-74" rx="114" ry="18" fill="#4a5262" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M-116 -70 Q 0 -230 116 -70" fill="none" stroke="{OL}" stroke-width="10"/>'
             '<path d="M-116 -70 Q 0 -230 116 -70" fill="none" stroke="#c2c9d3" stroke-width="4"/>'
             f'<circle cx="-116" cy="-70" r="10" fill="#6a7484" stroke="{OL}" stroke-width="4"/><circle cx="116" cy="-70" r="10" fill="#6a7484" stroke="{OL}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def beam_svg(x, y, rot=0.0, L=340.0):
    h = 58
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    o.append(f'<rect x="{-L/2}" y="{-h/2}" width="{L}" height="{h}" fill="#c4481e" stroke="{OL}" stroke-width="7"/>'
             f'<rect x="{-L/2}" y="{-h/2}" width="{L}" height="14" fill="#f0763a" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{-L/2}" y="{h/2-14}" width="{L}" height="14" fill="#e0612c" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{-L/2+6}" y="{-h/2+3}" width="{L-12}" height="4" fill="#ffa070" opacity="0.8"/>')
    for k in range(6):
        cx = -L / 2 + 32 + k * (L - 64) / 5
        o.append(f'<circle cx="{cx:.1f}" cy="0" r="6" fill="#6a1e08"/>')
    o.append('</g>')
    return "".join(o)


def cinder(x, y, w=110, h=56):
    return (f'<g transform="translate({x:.1f} {y:.1f})"><rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" rx="4" fill="#a7acb6" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{-w/2+14}" y="{-h+14}" width="{w/2-22}" height="{h-28}" rx="3" fill="#6e7480"/>'
            f'<rect x="{8}" y="{-h+14}" width="{w/2-22}" height="{h-28}" rx="3" fill="#6e7480"/>'
            f'<rect x="{-w/2+5}" y="{-h+4}" width="{w-10}" height="5" fill="#cfd3da"/></g>')


def plank_svg(t):
    a = plank_ang(t)
    return (cinder(PIV[0], STAND, 104, 56) +
            f'<g transform="translate({PIV[0]:.1f} {PIV[1]:.1f}) rotate({a:.2f})">'
            f'<rect x="{-PHALF}" y="-11" width="{2*PHALF}" height="22" rx="5" fill="#d9a35a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{-PHALF+12} -3 H{PHALF-40} M{-PHALF+60} 5 H{PHALF-12}" stroke="#a8743a" stroke-width="3"/>'
            f'<rect x="{-PHALF+6}" y="-8" width="{2*PHALF-12}" height="4" fill="#f0c88a"/></g>')


def lunchbox(x, y, rot=0.0, open_=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    o.append(f'<path d="M-24 -26 v-14 q0 -10 10 -10 h28 q10 0 10 10 v14" fill="none" stroke="{OL}" stroke-width="10"/>'
             f'<path d="M-24 -26 v-14 q0 -10 10 -10 h28 q10 0 10 10 v14" fill="none" stroke="#c2c9d3" stroke-width="4"/>')
    o.append(f'<rect x="-46" y="-26" width="92" height="52" rx="8" fill="#e83a3a" stroke="{OL}" stroke-width="6"/>'
             '<rect x="-40" y="-20" width="80" height="8" rx="3" fill="#ff7a6a"/>'
             f'<rect x="-8" y="-6" width="16" height="12" rx="3" fill="#ffd23a" stroke="{OL}" stroke-width="3"/>')
    if open_ > 0:
        o.append(f'<g transform="translate(-46 -26) rotate({-110*open_:.1f})"><rect x="0" y="-10" width="92" height="14" rx="6" fill="#c42a2a" stroke="{OL}" stroke-width="5"/></g>')
    o.append('</g>')
    return "".join(o)


def sandwich(x, y, rot=0.0, bites=0, s=1.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">']
    cid = f"sw{bites}"
    body = (f'<path d="M-50 10 Q -54 -26 -40 -30 H40 Q 54 -26 50 10Z" fill="#f2c27a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-54 8 q14 10 28 0 t28 0 t28 0 t28 0" fill="#7cc65c" stroke="{OL}" stroke-width="4"/>'
            '<rect x="-50" y="12" width="100" height="10" fill="#ff6a5a"/>'
            '<rect x="-48" y="20" width="96" height="8" fill="#ffd23a"/>'
            f'<path d="M-50 26 H50 Q 52 42 40 44 H-40 Q -52 42 -50 26Z" fill="#e8ae62" stroke="{OL}" stroke-width="5"/>')
    if bites:
        bx = 50 - 0 * bites
        cuts = "".join(f'<circle cx="{bx - 4 - 26*k:.0f}" cy="{-20 + 12*(k%2)}" r="22" fill="#000"/>' for k in range(bites))
        o.append(f'<mask id="{cid}"><rect x="-80" y="-60" width="160" height="120" fill="#fff"/>{cuts}</mask><g mask="url(#{cid})">{body}</g>')
    else:
        o.append(body)
    o.append('</g>')
    return "".join(o)


def crane_hook(x, y, rot=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<rect x="-34" y="-70" width="68" height="56" rx="10" fill="#ffc21a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-28" y="-64" width="56" height="10" rx="4" fill="#ffe07a"/>'
            f'<circle cx="0" cy="-42" r="10" fill="#6a7484" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M0 -14 V10 Q 0 46 -28 46 Q -52 46 -52 22" fill="none" stroke="{OL}" stroke-width="22" stroke-linecap="round"/>'
            '<path d="M0 -14 V10 Q 0 46 -28 46 Q -52 46 -52 22" fill="none" stroke="#9aa3b0" stroke-width="11" stroke-linecap="round"/></g>')


def hook_swing(t):
    a = 2.0 * math.sin(t * 1.3)
    if t >= T_GRAB:
        k = t - T_GRAB
        a += 11 * math.exp(-k * 0.55) * math.sin(k * 3.1)
    return a


def hook_pos(t):
    a = math.radians(hook_swing(t))
    return HOOK_X + HOOK_L * math.sin(a), TROLLEY_Y + HOOK_L * math.cos(a), -hook_swing(t)


# ---------------------------------------------------------------- world
def scaffold_building():
    o = []
    x0, x1, base = 760, 1280, STAND - 70
    floors = [base, base - 190, base - 380, base - 570]
    for fy in floors[1:]:
        o.append(f'<rect x="{x0-20}" y="{fy-14}" width="{x1-x0+40}" height="28" fill="#d0612c" stroke="{OL}" stroke-width="5"/>')
    for x in range(x0, x1 + 1, 130):
        o.append(f'<rect x="{x-12}" y="{floors[-1]-14}" width="24" height="{base-floors[-1]+14}" fill="#c4481e" stroke="{OL}" stroke-width="5"/>')
    for i in range(len(floors) - 1):
        for x in range(x0, x1 - 129, 130):
            if (i + x // 130) % 2 == 0:
                o.append(f'<path d="M{x+12} {floors[i]-14} L{x+118} {floors[i+1]+14}" stroke="{OL}" stroke-width="9"/>'
                         f'<path d="M{x+12} {floors[i]-14} L{x+118} {floors[i+1]+14}" stroke="#e0763e" stroke-width="4"/>')
    o.append(f'<rect x="{x0-30}" y="{floors[-1]-60}" width="16" height="50" fill="#9aa3b0" stroke="{OL}" stroke-width="4"/>')
    return f'<g opacity="0.93">{"".join(o)}</g>'


def crane_back(t):
    o = []
    tx = 40
    top = 400
    # lattice tower
    o.append(f'<rect x="{tx-40}" y="{top}" width="80" height="{STAND-70-top}" fill="none" stroke="{OL}" stroke-width="12"/>'
             f'<rect x="{tx-40}" y="{top}" width="80" height="{STAND-70-top}" fill="none" stroke="#ffc21a" stroke-width="6"/>')
    y = top
    while y < STAND - 120:
        o.append(f'<path d="M{tx-40} {y} L{tx+40} {y+80} M{tx+40} {y} L{tx-40} {y+80}" stroke="{OL}" stroke-width="8"/>'
                 f'<path d="M{tx-40} {y} L{tx+40} {y+80} M{tx+40} {y} L{tx-40} {y+80}" stroke="#ffc21a" stroke-width="3.5"/>')
        y += 80
    # jib
    jt, jb = TROLLEY_Y - 64, TROLLEY_Y - 10
    o.append(f'<path d="M{tx-260} {jb} H1400 M{tx-260} {jt} H1400" stroke="{OL}" stroke-width="12"/>'
             f'<path d="M{tx-260} {jb} H1400 M{tx-260} {jt} H1400" stroke="#ffc21a" stroke-width="6"/>')
    x = tx - 260
    while x < 1400:
        o.append(f'<path d="M{x} {jb} L{x+40} {jt} L{x+80} {jb}" fill="none" stroke="{OL}" stroke-width="8"/>'
                 f'<path d="M{x} {jb} L{x+40} {jt} L{x+80} {jb}" fill="none" stroke="#ffc21a" stroke-width="3.5"/>')
        x += 80
    o.append(f'<rect x="{tx-50}" y="{jb}" width="100" height="70" rx="6" fill="#ffc21a" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{tx-36}" y="{jb+12}" width="72" height="34" rx="4" fill="#9fd8f5" stroke="{OL}" stroke-width="4"/>')
    # counterweight
    o.append(f'<rect x="{tx-250}" y="{jb}" width="110" height="80" rx="4" fill="#8c96a6" stroke="{OL}" stroke-width="6"/>')
    # trolley + cable
    hx, hy, hr = hook_pos(t)
    o.append(f'<rect x="{HOOK_X-36}" y="{jb-6}" width="72" height="30" rx="6" fill="#6a7484" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{HOOK_X-8} {jb+20} L{hx-8:.1f} {hy-70:.1f} M{HOOK_X+8} {jb+20} L{hx+8:.1f} {hy-70:.1f}" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def world_back(t):
    o = [f'<rect x="-900" y="-800" width="3000" height="3000" fill="url(#sky2)"/>']
    o.append(sun(880, 760))
    o.append(cloud(300 + 8 * math.sin(t * 0.3), 820, 0.7))
    o.append(cloud(1000 - 6 * t, 650, 0.5))
    o.append(hills(-500, 1500, 1230))
    o.append(scaffold_building())
    o.append(crane_back(t))
    # orange site fence along the back
    fy = STAND - 150
    o.append(f'<rect x="-900" y="{fy}" width="3000" height="80" fill="#ff8a2a" opacity="0.85" stroke="{OL}" stroke-width="5"/>')
    for x in range(-880, 2100, 26):
        o.append(f'<path d="M{x} {fy+4} l13 36 l13 -36 M{x} {fy+76} l13 -36 l13 36" fill="none" stroke="#c45a10" stroke-width="3"/>')
    for x in range(-800, 2100, 300):
        o.append(f'<rect x="{x-8}" y="{fy-14}" width="16" height="108" rx="3" fill="#9aa3b0" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def ground_svg():
    o = []
    top = STAND - 70
    o.append(f'<rect x="-900" y="{top}" width="3000" height="90" fill="#c99a62" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="-900" y="{top+4}" width="3000" height="14" fill="#ddb37a"/>')
    rnd = random.Random(11)
    for k in range(70):
        x = rnd.uniform(-300, 1500)
        y = rnd.uniform(top + 24, top + 84)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(3,7):.1f}" ry="{rnd.uniform(2,4):.1f}" fill="#8c6a44" opacity="0.8"/>')
    # tyre tracks
    for x in range(-400, 1600, 44):
        o.append(f'<rect x="{x}" y="{top+56}" width="24" height="8" rx="2" fill="#9c7448" opacity="0.8"/>')
    base = top + 90
    o.append(f'<rect x="-900" y="{base}" width="3000" height="900" fill="url(#dirt2)" stroke="{OL}" stroke-width="5"/>')
    for (x, y, rx, ry) in [(60, base + 160, 44, 26), (420, base + 300, 54, 30), (960, base + 170, 38, 22), (260, base + 420, 40, 24), (760, base + 450, 30, 18)]:
        o.append(f'<ellipse cx="{x}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    # foundation pillar + pipe cross-section
    o.append(f'<rect x="700" y="{base}" width="70" height="380" fill="#b0b4bc" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M700 {base+120} h70 M700 {base+250} h70" stroke="{OL}" stroke-width="4" opacity="0.5"/>')
    d = f"M-900 {base+230} H560 q50 0 50 50 V{base+520}"
    o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="58"/><path d="{d}" fill="none" stroke="#4a8fd0" stroke-width="44"/>'
             f'<path d="M-900 {base+218} H560" fill="none" stroke="#8cc4f0" stroke-width="7"/>')
    o.append(f'<path d="M140 {base+40} q-16 40 8 80 q18 30 -6 60" fill="none" stroke="#6a4027" stroke-width="6" stroke-linecap="round"/>')
    # worm
    o.append(f'<path d="M880 {base+330} q16 -14 32 0 t32 0" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M880 {base+330} q16 -14 32 0 t32 0" fill="none" stroke="#ff9ab0" stroke-width="9" stroke-linecap="round"/>')
    return "".join(o)


def sandbags(x, y):
    o = []
    for dx, dy in [(-60, 0), (0, 0), (60, 0), (-30, -34), (30, -34)]:
        o.append(f'<ellipse cx="{x+dx}" cy="{y+dy-18}" rx="34" ry="20" fill="#cdb98a" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{x+dx-14} {y+dy-30} q14 6 28 0" fill="none" stroke="#a8935e" stroke-width="3"/>')
    return "".join(o)


# ---------------------------------------------------------------- characters
def G(x, y, face="glare", look=(1, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None)):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands)}


def N(x, y, face="happy", look=(0, 0), rot=0.0, sx=1.0, sy=1.0, hands=(None, None)):
    return {"x": x, "y": y, "face": face, "look": look, "rot": rot, "sx": sx, "sy": sy, "hands": list(hands)}


def run_bob(t, f=22, h=14):
    return h * abs(math.sin(t * f))


def reach(x, y, hp, L=165.0):
    dx, dy = hp[0] - x, hp[1] - y
    d = math.hypot(dx, dy)
    if d <= L:
        return hp
    return x + dx / d * L, y + dy / d * L


def g_on_plank(t, dy=0.0):
    x, y = pl(G_ON_PLANK[0], G_ON_PLANK[1], t=t)
    return x, y + dy


HAT_HOOK = (POST_X + 52, PEG_Y - 20)
TUG_X = 560.0
NTUG_X = 800.0


def g_state(t):
    # ---------------- intro: lunge + tug
    if t < 0.25:
        x, y = g_on_plank(t)
        return G(x, y, "track", (1, -0.4), 4)
    if t < 0.75:
        p = eio(seg(t, 0.25, 0.75))
        x0, y0 = g_on_plank(t)
        return G(lerp(x0, TUG_X, p), lerp(y0, GY, p) - run_bob(t, 24, 14), "push", (1, -0.2), 8)
    if t < T_TUGE:
        k = 8 * math.sin(t * 34)
        hp = (HAT_HOOK[0] - 52 + k, HAT_HOOK[1] - 6)
        return G(TUG_X - 6 * math.sin(t * 17), GY, "push", (1, -0.3), -6, 1.04, 0.97,
                 [reach(TUG_X, GY, hp), reach(TUG_X, GY, (hp[0] - 6, hp[1] + 30))])
    if t < 2.05:
        p = seg(t, T_TUGE, 2.05)
        return G(lerp(TUG_X, 600, eout(p)), GY, "glare", (1, -1), 10 * p, 1 + 0.08 * math.sin(p * math.pi), 1 - 0.08 * math.sin(p * math.pi))
    if t < 2.45:
        return G(600, GY - hop(t, T_HAT1 - 0.02, 2.45, 10), "track" if t < T_HAT1 else "smug", (0, -1) if t < T_HAT1 else (-1, 0), 0,
                 *squash(t, T_HAT1, 0.2, 0.08))
    if t < 3.05:
        p = eio(seg(t, 2.45, 3.05))
        x1, y1 = g_on_plank(t)
        return G(lerp(600, x1, p), lerp(GY, y1, p) - run_bob(t, 18, 8), "smug", (1, 0), -4)
    # ---------------- beat 2: wrench
    x, y = g_on_plank(t)
    if t < T_TINK:
        tap = (x + 60, y - 150 + 8 * abs(math.sin(t * 16))) if 3.25 < t < 3.55 else None
        return G(x, y, "track", (0, -1), 0, hands=[tap, None])
    if t < 4.3:
        sx, sy = squash(t, T_TINK, 0.25, 0.12)
        return G(x, y, "track", (1, -0.6), 0, sx, sy)
    if t < 5.6:
        b = 10 * abs(math.sin(t * 20))
        return G(x, y - b, "laugh", (0, 0), 6 * math.sin(t * 20), 1.02, 0.98)
    # ---------------- beat 3: launched
    if t < 6.4:
        return G(x, y, "smug", (1, 0), 0)
    if t < T_SLAM:
        tap = (x + 60, y - 150 + 8 * abs(math.sin(t * 16))) if 6.5 < t < 7.0 else None
        return G(x, y, "track", (0, -1), 0, hands=[tap, None])
    if t < T_FLIP:
        return G(x, y, "scared", (0, 1), 0, 0.95, 1.05)
    if t < T_BRICK:
        p = seg(t, T_FLIP, T_BRICK)
        x0, y0 = g_on_plank(T_FLIP)
        return G(lerp(x0, 170, p), lerp(y0, 1010, eout(p)), "yelp", (0, -1), -40 * p, 0.92, 1.1)
    if t < T_GLAND:
        p = seg(t, T_BRICK, T_GLAND)
        sx, sy = squash(t, T_BRICK, 0.2, 0.25)
        return G(lerp(170, 130, p), lerp(1010, GY, ein(p)), "dizzy", (0, 0), -40 - 320 * p, sx, sy)
    if t < T_GIDEA:
        sx, sy = squash(t, T_GLAND, 0.35, 0.3)
        return G(130, GY + (1 - sy) * GR, "dizzy", (0, 0), 5 * math.sin(t * 6), sx, sy)
    # ---------------- beat 4: shield
    if t < 10.0:
        return G(130, GY, "glare", (1, -0.5), 6)
    if t < T_LIFT - 0.05:
        p = seg(t, 10.0, T_LIFT - 0.05)
        return G(lerp(130, 600, eio(p)), GY - 4 * 210 * p * (1 - p), "push", (1, -0.3), 18 * math.sin(p * math.pi))
    nx = 600
    if t < T_DROPN:
        lift = seg(t, T_LIFT - 0.05, T_LIFT + 0.15)
        hy = lerp(NY - 10, 1045 + 40, eout(lift))
        k = 8 * math.sin(t * 60) if T_BONG <= t < T_BONG + 0.3 else 0
        face = "brace" if t < T_BONG else "scared"
        return G(nx, GY + (6 if t >= T_BONG else 0), face, (0, -1), 0, 1.04 if t >= T_BONG else 1, 0.95 if t >= T_BONG else 1,
                 [(nx - 70 + k, hy), (nx + 70 - k, hy)])
    if t < T_HAT3:
        p = seg(t, T_DROPN, T_HAT3)
        return G(nx, GY, "track", (0.4, -1), 0, hands=[(lerp(nx + 70, nx + 30, p), lerp(1085, 1080, p)), None])
    if t < 12.9:
        sx, sy = squash(t, T_HAT3, 0.2, 0.1)
        return G(nx, GY, "smug", (1, 0), 0, sx, sy)
    if t < 13.5:
        p = eio(seg(t, 12.9, 13.5))
        return G(lerp(nx, 800, p), GY - run_bob(t, 14, 8), "smug", (1, 0) if t < 13.0 else (-0.5, 0), -3)
    # ---------------- beat 5: 1000 kg + lunch
    if t < T_C4 + 0.1:
        look = (-1, -1) if t < T_SITN else (-1, 0)
        return G(800, GY, "track", look, 0)
    if t < 14.75:
        return G(800, GY, "scared" if t < 14.6 else "smug", (-0.6, -1), 0)
    if t < T_PICK:
        p = seg(t, 14.75, T_PICK - 0.05)
        return G(lerp(800, BOX_X - 40, eio(p)), GY - run_bob(t, 12, 8), "smug", (1, 0), -3)
    hold = lambda x, y: [(x + 92, y + 10), None]
    if t < T_BEAM:
        x = BOX_X - 40
        return G(x, GY, "smug", (-1, -0.2), 0, hands=hold(x, GY))
    if t < 16.2:
        sx, sy = squash(t, T_BEAM, 0.3, 0.12)
        x = BOX_X - 40
        return G(x, GY - hop(t, T_BEAM, 16.05, 40), "scared", (-1, 0), 0, sx, sy, hold(x, GY))
    # sit spot on the beam
    sx_, sy_ = pl(-70, -11 - 58 - GR * 0.95, t=t)
    if t < 17.2:
        p = eio(seg(t, 16.2, 17.2))
        x = lerp(BOX_X - 40, sx_ + 30, p)
        return G(x, GY - run_bob(t, 12, 8), "smug", (-1, 0), 0, hands=[(x - 92, GY + 10), None])
    if t < T_SIT:
        p = seg(t, 17.2, T_SIT)
        x = lerp(sx_ + 30, sx_, p)
        y = lerp(GY, sy_, p) - 4 * 50 * p * (1 - p)
        return G(x, y, "smug", (-1, 0), lerp(0, -8, p), hands=[(x - 92, y + 10), None])
    rot = -8
    sxx, syy = squash(t, T_SIT, 0.25, 0.1)
    x, y = sx_, sy_
    if t < 17.95:
        return G(x, y, "smug", (1, 0.3), rot, sxx, syy, [(x + 110, y + 90), (x + 70, y + 70) if t > T_OPEN - 0.1 else None])
    # sandwich hand position
    if t < T_BITE1:
        p = eio(seg(t, 17.95, T_BITE1 - 0.05))
        hp = (lerp(x + 110, x + 40, p), lerp(y + 60, y + 50, p))
        return G(x, y, "bliss" if t > 18.15 else "smug", (1, 0), rot, hands=[hp, None])
    if t < 18.6:
        c = squash(t, T_BITE1, 0.25, 0.08)
        return G(x, y, "open" if t < T_BITE1 + 0.08 else "bliss", (0, 0), rot, *c, [(x + 40, y + 50), None])
    if t < T_BITE2 - 0.3:
        chew = abs(math.sin((t - 18.6) * 12))
        hp = (lerp(x + 40, x + 110, eio(seg(t, 18.6, 18.9))), lerp(y + 50, y - 40, eio(seg(t, 18.6, 18.9))))
        return G(x, y - 3 * chew, "taunt" if t > 18.8 else "smug", (1, -1), rot, 1.0, 1 - 0.02 * chew, [hp, None])
    if t < T_BITE2 + 0.25:
        p = eio(seg(t, T_BITE2 - 0.3, T_BITE2))
        hp = (lerp(x + 110, x + 40, p), lerp(y - 40, y + 50, p))
        return G(x, y, "open" if t < T_BITE2 + 0.08 else "bliss", (0, 0), rot, *squash(t, T_BITE2, 0.25, 0.08), [hp, None])
    chew = abs(math.sin((t - 19.5) * 12))
    return G(x, y - 3 * chew, "bliss", (0, 0), rot, 1.0, 1 - 0.02 * chew, [(x + 50, y + 55), None])


def n_hang(t):
    hx, hy, hr = hook_pos(t)
    a = math.radians(hook_swing(t))
    # Nibbo hangs below the hook, holding it with both hands
    cx = hx - 18 + (100 + NR) * math.sin(a) * 0.6
    cy = hy + 80 + NR
    return cx, cy, hx, hy


def n_state(t):
    if t < 0.25:
        return N(820, NY, "wow", (-1, -0.3))
    if t < 0.75:
        p = eio(seg(t, 0.25, 0.75))
        return N(lerp(820, NTUG_X, p), NY - run_bob(t, 24, 12), "reach", (-1, -0.3), -6)
    if t < T_TUGE + 0.1:
        k = 8 * math.sin(t * 34)
        hp = (HAT_HOOK[0] + 40 + k, HAT_HOOK[1] - 6)
        return N(NTUG_X + 6 * math.sin(t * 17), NY, "pain", (-1, -0.3), 6, 1.04, 0.97,
                 [reach(NTUG_X, NY, hp, 150), reach(NTUG_X, NY, (hp[0] + 6, hp[1] + 30), 150)])
    if t < 2.3:
        p = seg(t, T_TUGE + 0.1, 2.3)
        return N(lerp(NTUG_X, 850, eout(p)), NY - 4 * 50 * p * (1 - p), "gape", (-1, -1), 400 * p)
    if t < 3.0:
        return N(850, NY, "angry", (-1, 0), 0, *squash(t, 2.3, 0.25, 0.15))
    if t < T_NBONK:
        return N(850, NY, "watch", (-1, -1) if t < T_TINK else (-0.5, -1), 0)
    if t < 5.3:
        sx, sy = squash(t, T_NBONK, 0.35, 0.3)
        return N(850, NY + (1 - sy) * NR, "dizzy", (0, 0), 6 * math.sin(t * 7), sx, sy)
    if t < T_IDEA:
        return N(850, NY, "angry", (-1, 0), 0)
    if t < 6.1:
        return N(850, NY, "sly", (-1, 0.4), 0)
    # hop over to the raised plank end
    if t < 6.7:
        p = seg(t, 6.1, 6.7)
        return N(lerp(850, 640, eio(p)), NY - 4 * 40 * p * (1 - p) - run_bob(t, 20, 8), "sly", (-1, 0), -6)
    if t < 7.0:
        return N(640, NY, "sly", (-1, -0.6), 0, *((1.08, 0.9) if t > 6.85 else (1, 1)))
    if t < T_SLAM:
        p = seg(t, 7.0, T_SLAM)
        ex, ey = pl(N_ON_PLANK[0], N_ON_PLANK[1], ang=-PANG)
        x = lerp(640, ex, p)
        y = lerp(NY, ey, p) - 4 * 200 * p * (1 - p)
        return N(x, y, "angry", (-1, 1), -200 * p, 0.95, 1.06)
    if t < T_HAT2 + 0.05:
        x, y = pl(N_ON_PLANK[0], N_ON_PLANK[1], t=t)
        sx, sy = squash(t, T_SLAM, 0.3, 0.25)
        return N(x, y + (1 - sy) * NR, "watch", (-1, -1), 0, sx, sy)
    # with the hat: dance
    if t < 9.6:
        p = seg(t, T_HAT2 + 0.05, 8.75)
        x0, y0 = pl(N_ON_PLANK[0], N_ON_PLANK[1], t=t)
        if p < 1:
            return N(lerp(x0, 620, p), lerp(y0, NY, p) - 4 * 70 * p * (1 - p), "joy", (0, 0), 0)
        b = abs(math.sin((t - 8.75) * 9))
        return N(620, NY - 26 * b, "joy", (0, 0), 10 * math.sin((t - 8.75) * 9), 1 + 0.04 * (1 - b), 1 - 0.05 * (1 - b))
    if t < T_LIFT - 0.05:
        if t < 9.8:
            return N(620, NY, "watch", (0, -1))
        return N(620, NY, "cool", (0, 0), 0)
    if t < T_DROPN:
        lift = seg(t, T_LIFT - 0.05, T_LIFT + 0.15)
        x = lerp(620, 600, lift)
        y = lerp(NY, 1045, eout(lift))
        if t < T_BONG:
            return N(x, y, "gape", (0, -1), 0)
        k = t - T_BONG
        sq = 0.22 * math.exp(-k * 6) * abs(math.cos(k * 40))
        return N(x + 5 * math.sin(k * 70) * math.exp(-k * 4), y + sq * NR, "dizzy", (0, 0), 0, 1 + sq * 0.8, 1 - sq)
    if t < T_BUCKET:
        p = seg(t, T_DROPN, 11.6)
        x = lerp(600, 760, eout(p))
        y = lerp(1045, NY, ein(p))
        sx, sy = squash(t, 11.6, 0.3, 0.2)
        return N(x, y + (1 - sy) * NR, "dizzy", (0, 0), 6 * math.sin(t * 7), sx, sy)
    if t < T_UNBUCKET:
        k = t - T_BUCKET
        w = 8 * math.sin(k * 9)
        return N(760 + w, NY, "angry", (0, 0), w * 0.6, *squash(t, T_BUCKET, 0.3, 0.22))
    if t < T_HOPN:
        sx, sy = squash(t, T_UNBUCKET, 0.25, 0.1)
        return N(760, NY, "angry", (-1, 0), 0, sx, sy)
    if t < T_SITN:
        p = seg(t, T_HOPN, T_SITN)
        ex, ey = pl(N_ON_PLANK[0], N_ON_PLANK[1], ang=PANG)
        return N(lerp(760, ex, p), lerp(NY, ey, p) - 4 * 330 * p * (1 - p), "angry", (-1, 0), -360 * p)
    if t < T_FLIP2:
        x, y = pl(N_ON_PLANK[0], N_ON_PLANK[1], t=t)
        sx, sy = squash(t, T_SITN, 0.25, 0.15)
        if t < T_C4 + 0.2:
            face, look = "sulk", (0, 0)
        elif t < 15.2:
            face, look = "watch", (-1, -1)
        else:
            face, look = "sly", (-1, 0)
        return N(x, y + (1 - sy) * NR, face, look, 0, sx, sy)
    if t < T_GRAB:
        p = seg(t, T_FLIP2, T_GRAB)
        x0, y0 = pl(N_ON_PLANK[0], N_ON_PLANK[1], t=T_FLIP2)
        cx, cy, hx, hy = n_hang(T_GRAB)
        return N(lerp(x0, cx, p), lerp(y0, cy, eout(p)), "gape", (0, -1), 0, 0.9, 1.12)
    cx, cy, hx, hy = n_hang(t)
    a = hook_swing(t)
    face = "pain" if t < 17.0 else ("sulk" if t < 18.75 else "angry")
    look = (0, 0) if face != "sulk" else (-1, 1)
    sx, sy = squash(t, T_GRAB, 0.3, 0.18)
    return N(cx, cy, face, look, -a * 0.6, sx, sy, [(hx - 46, hy + 30), (hx + 8, hy + 30)])


# ---------------------------------------------------------------- hat / objects
def g_hat_anchor(g, t):
    lump = g_lump(t)
    dx, dy = rv(0, -GR * 0.80 * g["sy"] - lump * 0.9, g["rot"])
    tilt = 14 * cl(lump / 40) if t >= T_HAT3 else 0
    return g["x"] + dx, g["y"] + dy, g["rot"] + tilt


def n_hat_anchor(n, t):
    lump = n_lump(t)
    dx, dy = rv(0, -NR * 0.78 * n["sy"] - lump * 0.6, n["rot"])
    return n["x"] + dx, n["y"] + dy, n["rot"] - 12 * cl(lump / 24)


def g_lump(t):
    if t < T_BRICK:
        return 0.0
    return 40 * eback(seg(t, T_BRICK, T_BRICK + 0.3))


def n_lump(t):
    if t < T_NBONK:
        return 0.0
    return 24 * eback(seg(t, T_NBONK, T_NBONK + 0.3))


def hat_state(t, g, n):
    """returns (x, y, rot) or None-with-owner."""
    if t < 0.75:
        return HAT_HOOK[0], HAT_HOOK[1] + 6, 0
    if t < T_TUGE:
        return HAT_HOOK[0] - 6 + 8 * math.sin(t * 34), HAT_HOOK[1] + 6, 6 * math.sin(t * 21)
    if t < T_HAT1:
        p = seg(t, T_TUGE, T_HAT1)
        gx, gy, gr = g_hat_anchor(g_state(T_HAT1), T_HAT1)
        return lerp(HAT_HOOK[0], gx, p), lerp(HAT_HOOK[1], gy, p) - 4 * 260 * p * (1 - p), 720 * p
    if t < T_FLIP + 0.02:
        return g_hat_anchor(g, t)
    if t < T_HAT2:
        p = seg(t, T_FLIP + 0.02, T_HAT2)
        sx, sy, _ = g_hat_anchor(g_state(T_FLIP), T_FLIP)
        nx, ny, nr = n_hat_anchor(n_state(T_HAT2 + 0.06), T_HAT2)
        return lerp(sx, nx, p), lerp(sy - 30, ny, p) - 4 * 200 * p * (1 - p), -540 * p
    if t < T_HATOFF:
        return n_hat_anchor(n, t)
    if t < T_HAT3:
        p = seg(t, T_HATOFF, T_HAT3)
        sx, sy, _ = n_hat_anchor(n_state(T_HATOFF), T_HATOFF)
        gx, gy, gr = g_hat_anchor(g_state(T_HAT3 + 0.01), T_HAT3 + 0.01)
        return lerp(sx, gx, p), lerp(sy, gy, p) - 4 * 220 * p * (1 - p), lerp(0, 360 + gr, p)
    return g_hat_anchor(g, t)


def wrench_state(t):
    if t < 3.2:
        return None
    gx, gy = g_on_plank(t)
    hit_y = gy - GR * 0.8 - 112
    if t < T_TINK:
        p = seg(t, 3.2, T_TINK)
        return gx + 10, lerp(150, hit_y, ein(p) * 0.6 + p * 0.4), 300 * p
    if t < T_NBONK:
        p = seg(t, T_TINK, T_NBONK)
        return lerp(gx + 10, 850, p), lerp(hit_y, NY - NR - 30, p) - 4 * 220 * p * (1 - p), 300 + 900 * p
    if t < 4.65:
        p = seg(t, T_NBONK, 4.65)
        return lerp(850, 960, p), lerp(NY - NR - 30, STAND - 20, p) - 4 * 80 * p * (1 - p), 1200 + 300 * p
    return 960, STAND - 20, 1500


def brick_state(t):
    if t < 7.45:
        return None
    if t < T_BRICK:
        p = seg(t, 7.45, T_BRICK)
        return [(lerp(170, 170, p), lerp(150, 1010 - GR - 34, ein(p) * 0.5 + p * 0.5), 12 * p, 0)]
    p = seg(t, T_BRICK, 8.6)
    y0 = 1010 - GR - 34
    out = []
    for sgn, xe in ((-1, 70), (1, 300)):
        if p < 1:
            x = lerp(170 + 20 * sgn, xe, p)
            y = lerp(y0, STAND - 26, ein(p)) - 4 * 110 * p * (1 - p)
            out.append((x, y, sgn * 500 * p, 1 if sgn < 0 else 2))
        else:
            out.append((xe, STAND - 26, sgn * 500, 1 if sgn < 0 else 2))
    return out


def bucket_state(t):
    """(x, y, rot, full)"""
    if t < 10.55:
        return None
    top_y = 1045 - NR * 0.78 - 98 - 80
    if t < T_BONG:
        p = seg(t, 10.55, T_BONG)
        return 600, lerp(60, top_y, ein(p) * 0.5 + p * 0.5), 0, True
    if t < T_BUCKET:
        p = seg(t, T_BONG, T_BUCKET)
        x = lerp(600, 760, p)
        y = lerp(top_y, NY - 36, ein(p)) - 4 * 230 * p * (1 - p)
        return x, y, 180 * eio(p), p < 0.45
    if t < T_UNBUCKET:
        k = t - T_BUCKET
        w = 8 * math.sin(k * 9)
        sq = squash(t, T_BUCKET, 0.3, 0.22)
        return 760 + w, NY - 36 + (1 - sq[1]) * 40, 180 + w * 0.6, False
    if t < 13.6:
        p = seg(t, T_UNBUCKET, 13.6)
        return lerp(760, 1150, p), lerp(NY - 36, STAND - 80, p) - 4 * 260 * p * (1 - p), 180 + 700 * p, False
    return None


def beam_state(t):
    if t < 15.2:
        return None
    rest = pl(-40, -11 - 29, ang=PANG)
    if t < T_BEAM:
        p = seg(t, 15.2, T_BEAM)
        return rest[0], lerp(-200, rest[1], ein(p) * 0.6 + p * 0.4), PANG
    x, y = pl(-40, -11 - 29, t=t)
    return x, y, plank_ang(t)


def target_shadow(t):
    """(x, size 0..1) of the growing falling-object shadow."""
    out = []
    if 3.0 <= t < T_TINK:
        out.append((g_on_plank(t)[0], seg(t, 3.0, T_TINK), 70))
    if 6.0 <= t < T_FLIP:
        out.append((g_on_plank(t)[0] - 30, seg(t, 6.0, T_FLIP) * 0.8, 90))
    if 9.6 <= t < T_BONG:
        out.append((610, seg(t, 9.6, T_BONG), 130))
    if T_C4 <= t < T_BEAM:
        out.append((pl(-40, 0, ang=PANG)[0], seg(t, T_C4, T_BEAM), 230))
    return out


# ---------------------------------------------------------------- draw chars
def draw_g(ctx, g, t):
    s = GS
    o = ""
    lump = g_lump(t)
    if lump > 0:
        k = lump / 40
        lx, ly = rv(0, -GR * g["sy"] + 8, g["rot"])
        o += f'<circle cx="{g["x"]+lx:.1f}" cy="{g["y"]+ly:.1f}" r="{34*k:.1f}" fill="#9466e0" stroke="{OL}" stroke-width="7"/>'
        lx2, ly2 = rv(-10, -GR * g["sy"] - 14 * k, g["rot"])
        o += f'<ellipse cx="{g["x"]+lx2:.1f}" cy="{g["y"]+ly2:.1f}" rx="{10*k:.1f}" ry="{5*k:.1f}" fill="#fff" opacity="0.5"/>'
    o += grumpo(ctx, g["x"], g["y"], s, "none", 0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    o += g_face5(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    return o


def bloop_face_at(n, expr):
    s = NR / 48
    return (f'<g transform="translate({n["x"]:.1f} {n["y"]:.1f}) rotate({n["rot"]:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">'
            + bloop_face(expr, s * 1.05) + '</g>')


def draw_n(ctx, n, t):
    face = n["face"]
    o = ""
    lump = n_lump(t)
    if lump > 0:
        k = lump / 24
        lx, ly = rv(6, -NR * n["sy"] + 6, n["rot"])
        o += f'<circle cx="{n["x"]+lx:.1f}" cy="{n["y"]+ly:.1f}" r="{24*k:.1f}" fill="#ffd23c" stroke="#3d2a12" stroke-width="6"/>'
    o += nibbo(ctx, n["x"], n["y"], NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
    if face in ("joy", "nervous", "uhoh", "cool"):
        o += bloop_face_at(n, face)
    else:
        o += n_face5(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], face, t, n["look"], 0.0)
    if t >= T_UNBUCKET:
        # cement splat on her head
        cx, cy = rv(0, -NR * n["sy"] + 18, n["rot"])
        x, y = n["x"] + cx, n["y"] + cy
        o += (f'<g transform="translate({x:.1f} {y:.1f}) rotate({n["rot"]:.1f})">'
              f'<path d="M-70 4 Q -76 -30 -30 -34 Q 0 -50 34 -34 Q 76 -30 70 4 Q 60 20 50 6 Q 44 34 30 30 Q 22 8 8 14 Q 0 40 -14 30 Q -18 8 -34 12 Q -44 30 -54 18 Q -56 4 -70 4Z" '
              f'fill="#b9bcc2" stroke="{OL}" stroke-width="5"/><ellipse cx="-20" cy="-24" rx="18" ry="6" fill="#dcdfe4"/></g>')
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
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{14+22*p:.1f}" fill="#efe2c8" stroke="#b8a27a" stroke-width="3" opacity="{(1-p)*0.75:.2f}"/>')
    return "".join(o)


def sound_rings(x, y, p, ang=-90, n=3, col="#fff27a"):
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
                 f'<path d="M{x0:.1f} {y0:.1f} A {r:.1f} {r:.1f} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    return "".join(o)


def cone(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-34" y="-8" width="68" height="12" rx="3" fill="#e86a1a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-22 -8 L-7 -76 Q 0 -82 7 -76 L22 -8Z" fill="#ff8a2a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            '<path d="M-16 -32 L16 -32 L13 -46 L-13 -46Z" fill="#ffffff"/></g>')


def fall_lines(x, y, op=0.8):
    o = []
    for dx in (-40, 0, 40):
        o.append(f'<line x1="{x+dx:.1f}" y1="{y-70:.1f}" x2="{x+dx:.1f}" y2="{y-170:.1f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{op:.2f}"/>')
    return "".join(o)


def drips(x, y, t, k):
    o = []
    for i, dx in enumerate((-80, -30, 30, 85)):
        L = 14 + 30 * cl(k * 1.5 - i * 0.15)
        o.append(f'<path d="M{x+dx-7:.1f} {y:.1f} v{L:.1f} a7 7 0 0 0 14 0 v{-L:.1f}z" fill="#b9bcc2" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.22"/></radialGradient>')

CAM = [(0.0, (490, 1070, 1.20)), (0.45, (520, 1075, 1.22)), (0.9, (620, 1100, 1.38)), (1.7, (640, 1110, 1.42)), (2.4, (560, 1095, 1.34)),
       (3.0, (520, 1085, 1.32)), (3.6, (430, 1075, 1.34)), (4.25, (515, 1085, 1.22)), (5.6, (515, 1085, 1.22)),
       (6.8, (470, 1080, 1.26)), (7.5, (420, 1070, 1.30)), (7.95, (400, 1060, 1.30)), (8.6, (400, 1080, 1.30)),
       (9.6, (400, 1080, 1.30)), (10.5, (560, 1040, 1.30)), (11.0, (600, 1000, 1.30)), (11.9, (650, 1080, 1.34)),
       (13.0, (650, 1085, 1.36)), (13.6, (580, 1085, 1.30)), (14.4, (560, 1075, 1.22)), (15.7, (540, 1065, 1.20)),
       (16.5, (500, 985, 1.14)), (17.5, (450, 990, 1.22)), (DUR, (420, 1000, 1.30))]
SHAKES = [(T_TINK, 6, 0.2), (T_NBONK, 6, 0.2), (T_BRICK, 12, 0.3), (T_GLAND, 12, 0.35), (T_BONG, 12, 0.35),
          (T_BUCKET, 7, 0.25), (T_BEAM, 26, 0.6), (T_GRAB, 6, 0.25)]


def camera(t):
    c = kv(t, CAM)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return c[0] + amp * math.sin(t * 93), c[1] + amp * math.cos(t * 79), c[2]


COUNTS = [(T_C1, "1 KG", 1), (T_C2, "10 KG", 2), (T_C3, "100 KG", 3), (T_C4, "1,000 KG", 4)]


def counter_layer(t):
    if t < T_C1 or t >= 17.0:
        return ""
    val, step, bt = COUNTS[0][1], 1, COUNTS[0][0]
    for t0, v, s in COUNTS:
        if t >= t0:
            val, step, bt = v, s, t0
    layer = counter(t, val, "INCOMING", step, 4, bump_t=bt)
    if t < T_C1 + 0.2:
        sc = eback(seg(t, T_C1, T_C1 + 0.2))
        layer = f'<g transform="translate(540 560) scale({sc:.3f}) translate(-540 -560)">{layer}</g>'
    if t > 16.7:
        layer = f'<g opacity="{1 - seg(t, 16.7, 17.0):.2f}">{layer}</g>'
    return layer


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cxx, cyy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    L = [world_back(t), ground_svg()]
    L.append(sandbags(110, STAND - 64))
    L.append(cone(1010, STAND - 60, 0, 0.95))
    L.append(cone(-40, STAND - 60, 0, 0.95))
    L.append(sign_board(t))
    L.append(cinder(BOX_X, STAND - 56, 110, 56) + cinder(BOX_X, STAND, 110, 56))
    if t < T_PICK:
        L.append(lunchbox(BOX_X, BOX_Y))
    # falling-object shadows
    for x, k, w in target_shadow(t):
        L.append(f'<ellipse cx="{x:.1f}" cy="{STAND-30:.1f}" rx="{w*(0.25+0.75*k):.1f}" ry="{w*0.16*(0.25+0.75*k):.1f}" fill="#1a1028" opacity="{0.18+0.3*k:.2f}"/>')
    L.append(shadow(g["x"], STAND - 26, 120 * g["sx"], cl(1 - (GY - g["y"]) / 500)))
    L.append(shadow(n["x"], STAND - 26, 110 * n["sx"], cl(1 - (NY - n["y"]) / 500)))
    # wrench lying on ground
    ws = wrench_state(t)
    if ws and t >= 4.65:
        L.append(wrench_svg(ws[0], ws[1], ws[2] % 360, 1.3))
    bs = brick_state(t)
    if bs and t >= 8.6:
        for b in bs:
            L.append(brick_svg(b[0], b[1], b[2], b[3]))
    # crane hook (behind Nibbo)
    hx, hy, hr = hook_pos(t)
    L.append(crane_hook(hx, hy, hr))
    L.append(plank_svg(t))
    beam = beam_state(t)
    if beam and t >= T_BEAM:
        L.append(beam_svg(*beam))
    # characters
    nb = n_body(ctx, n, t)
    gb = g_body(ctx, g, t)
    if T_HOPN <= t < T_SITN or t >= T_FLIP2:
        L.append(nb); L.append(gb)
    else:
        L.append(gb); L.append(nb)
    # hat
    hs = hat_state(t, g, n)
    L.append(hardhat(hs[0], hs[1], hs[2]))
    # bucket
    bk = bucket_state(t)
    if bk:
        L.append(bucket_svg(bk[0], bk[1], bk[2], bk[3]))
        if T_BUCKET <= t < T_UNBUCKET:
            L.append(drips(bk[0], bk[1] + 70, t, seg(t, T_BUCKET, T_UNBUCKET)))
    # flying wrench / brick / beam
    if ws and t < 4.65:
        L.append(wrench_svg(ws[0], ws[1], ws[2], 1.3))
        if t < T_TINK:
            L.append(fall_lines(ws[0], ws[1], 0.7))
    if bs and t < 8.6:
        for b in bs:
            L.append(brick_svg(b[0], b[1], b[2], b[3]))
        if t < T_BRICK:
            L.append(fall_lines(bs[0][0], bs[0][1], 0.75))
    if beam and t < T_BEAM:
        L.append(beam_svg(*beam))
        L.append(fall_lines(beam[0] - 100, beam[1], 0.8) + fall_lines(beam[0] + 100, beam[1], 0.8))
    if bk and t < T_BONG:
        L.append(fall_lines(bk[0], bk[1] - 60, 0.75))
    # lunchbox in hand + sandwich
    if t >= T_PICK:
        hp = g["hands"][0]
        if t < T_SIT + 0.02:
            L.append(lunchbox(hp[0] + (40 if hp[0] > g["x"] else -40) * 0, hp[1] + 30, 0))
        else:
            x, y = g["x"], g["y"]
            L.append(lunchbox(x + 150, y + 150 - 30, -8, cl(seg(t, T_OPEN, T_OPEN + 0.25))))
        if t >= 17.95:
            bites = 0 if t < T_BITE1 else (1 if t < T_BITE2 else 2)
            L.append(sandwich(hp[0] + 6, hp[1] - 30, -10, bites, 1.3))
    L.append(g_hands(g))
    L.append(n_hands(n))

    # ---------------- effects
    FX = []
    if 0.05 <= t < 0.75:
        p = seg(t, 0.05, 0.75)
        FX.append(symbol(g["x"], g["y"] - 180, "!", p))
        FX.append(symbol(n["x"], n["y"] - 165, "!", p))
    if t < 0.45:
        FX.append(glint(HAT_HOOK[0] + 40, HAT_HOOK[1] - 60, seg(t, 0.0, 0.45), 0.9))
    if 0.25 <= t < 0.75:
        FX.append(speed_lines(g["x"] - 140, g["y"], 0, 0.8))
        FX.append(speed_lines(n["x"] + 125, n["y"], 180, 0.7))
    if 0.8 <= t < T_TUGE:
        FX.append(sweat(g["x"] - 100, g["y"] - 100, (t * 3) % 1, 1.0))
        FX.append(sweat(n["x"] + 90, n["y"] - 90, (t * 3 + 0.5) % 1, 0.9))
    if T_TUGE <= t < T_TUGE + 0.3:
        FX.append(impact(HAT_HOOK[0], HAT_HOOK[1], seg(t, T_TUGE, T_TUGE + 0.3)))
    if 1.85 <= t < 2.15:
        FX.append(impact(720, NY - 20, seg(t, 1.85, 2.15)))
    if T_HAT1 <= t < T_HAT1 + 0.3:
        FX.append(burst_lines(hs[0], hs[1] - 50, seg(t, T_HAT1, T_HAT1 + 0.3), 90, 150, 8, "#fff6a8", 6))
    if T_TINK <= t < T_TINK + 0.3:
        FX.append(impact(g["x"], g["y"] - GR - 90, seg(t, T_TINK, T_TINK + 0.3)))
    if T_NBONK <= t < T_NBONK + 0.3:
        FX.append(impact(850, NY - NR - 20, seg(t, T_NBONK, T_NBONK + 0.3)))
    if T_NBONK + 0.1 <= t < 5.3:
        FX.append(stars_ring(n["x"], n["y"] - 150, t, 60))
    if T_IDEA <= t < T_IDEA + 0.6:
        FX.append(symbol(n["x"], n["y"] - 170, "!", seg(t, T_IDEA - 0.05, T_IDEA + 0.6), "#ff8a00"))
    if T_SLAM <= t < T_SLAM + 0.3:
        x, y = pl(PHALF, 0, t=t)
        FX.append(impact(x, y, seg(t, T_SLAM, T_SLAM + 0.3)))
    if T_FLIP <= t < T_BRICK:
        FX.append(speed_lines(g["x"] + 10, g["y"] + 150, 90, 0.8))
    if T_BRICK <= t < T_BRICK + 0.3:
        FX.append(impact(170, 1010 - GR - 10, seg(t, T_BRICK, T_BRICK + 0.3)))
    if T_GLAND <= t < T_GLAND + 0.45:
        FX.append(dust(130, STAND - 30, seg(t, T_GLAND, T_GLAND + 0.45), 7, 180))
    if T_GLAND + 0.1 <= t < T_GIDEA:
        FX.append(stars_ring(130, GY - 170, t, 75))
    if T_GIDEA <= t < T_GIDEA + 0.6:
        FX.append(symbol(g["x"], g["y"] - 185, "!", seg(t, T_GIDEA - 0.05, T_GIDEA + 0.6), "#ff8a00"))
    if T_BONG <= t < T_BONG + 0.7:
        FX.append(sound_rings(600, 900, seg(t, T_BONG, T_BONG + 0.7), -150, 3))
        FX.append(sound_rings(600, 900, seg(t, T_BONG, T_BONG + 0.7), -30, 3))
    if T_BONG <= t < T_BONG + 0.3:
        FX.append(impact(600, 860, seg(t, T_BONG, T_BONG + 0.3)))
    if 11.6 <= t < 11.95:
        FX.append(dust(760, STAND - 30, seg(t, 11.6, 11.95), 5, 120))
    if T_BUCKET <= t < T_BUCKET + 0.3:
        FX.append(burst_lines(760, NY - 60, seg(t, T_BUCKET, T_BUCKET + 0.3), 130, 200, 10, "#ffffff", 6))
    if T_BUCKET + 0.2 <= t < T_UNBUCKET:
        FX.append(stars_ring(760, NY - 210, t, 70))
    if T_UNBUCKET <= t < T_UNBUCKET + 0.3:
        FX.append(impact(760, NY - 120, seg(t, T_UNBUCKET, T_UNBUCKET + 0.3)))
    if 13.0 <= t < 13.6:
        FX.append(f'<g opacity="{1-seg(t,13.0,13.6):.2f}">' + "".join(
            f'<path d="M{n["x"]-80+40*k:.0f} {n["y"]-150-30*seg(t,13.0,13.6):.0f} q8 -14 0 -28 q-8 -14 0 -28" fill="none" stroke="#ff5a3a" stroke-width="7" stroke-linecap="round"/>' for k in range(5)) + '</g>')
    if T_C4 <= t < T_C4 + 0.7:
        FX.append(symbol(g["x"], g["y"] - 185, "!", seg(t, T_C4, T_C4 + 0.7)))
    if 15.0 <= t < 15.7:
        FX.append(sweat(n["x"] + 85, n["y"] - 80, ((t * 2.6) % 1), 0.9))
    if T_BEAM <= t < T_BEAM + 0.35:
        FX.append(impact(200, STAND - 70, seg(t, T_BEAM, T_BEAM + 0.35)))
        FX.append(dust(300, STAND - 30, seg(t, T_BEAM, T_BEAM + 0.5), 9, 300))
    if T_BEAM + 0.35 <= t < T_BEAM + 0.6:
        FX.append(dust(300, STAND - 30, seg(t, T_BEAM, T_BEAM + 0.6), 9, 300))
    if T_FLIP2 <= t < T_GRAB:
        FX.append(speed_lines(n["x"], n["y"] + 140, 90, 0.85))
    if T_GRAB <= t < T_GRAB + 0.3:
        FX.append(burst_lines(hx, hy, seg(t, T_GRAB, T_GRAB + 0.3), 60, 120, 8, "#fff6a8", 6))
    if 17.0 <= t:
        FX.append(sweat(n["x"] - 90, n["y"] - 60, ((t * 1.8) % 1), 0.9))
    if T_BITE1 <= t < T_BITE1 + 0.5:
        FX.append(star_twinkle(g["x"] + 90, g["y"] - 120, seg(t, T_BITE1, T_BITE1 + 0.5)))
    if 18.8 <= t < 19.4:
        FX.append(symbol(n["x"] + 10, n["y"] - 170, "!", seg(t, 18.8, 19.4)))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#78bdf5"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "1 hard hat, 2 heads:", "HEADS UP!"), counter_layer(t))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.04, "gasp", 0.5, 1.0); sfx(0.08, "gasp", 0.4, 1.8)
    sfx(0.06, "shine", 0.4, 1.3)
    sfx(0.25, "zoom", 0.6, 1.0)
    for k in range(4):
        sfx(0.28 + k * 0.11, "footstep", 0.5, 0.9 + 0.08 * k)
    sfx(0.76, "glove_catch", 0.5, 1.0); sfx(0.8, "glove_catch", 0.4, 1.4)
    sfx(0.85, "strain", 0.7, 0.9); sfx(1.1, "strain", 0.6, 1.7)
    for k in range(5):
        sfx(0.9 + k * 0.17, "squeak", 0.2, 1.2 + 0.2 * (k % 2))
    sfx(1.3, "grumble", 0.5, 0.9)
    sfx(T_TUGE, "cork_pop", 0.9, 0.9); sfx(T_TUGE + 0.03, "whoosh", 0.5, 1.2)
    sfx(1.86, "boing", 0.8, 0.8); sfx(1.87, "thud", 0.5, 1.2); sfx(1.9, "yelp", 0.45, 1.9)
    sfx(2.3, "thud", 0.5, 1.4)
    sfx(T_HAT1, "clack", 0.9, 0.9); sfx(T_HAT1 + 0.03, "ding", 0.4, 1.5)
    sfx(2.6, "laugh", 0.3, 0.8)
    for k in range(3):
        sfx(2.5 + k * 0.18, "footstep", 0.4, 0.8)
    sfx(T_C1, "blip", 0.5, 1.0)
    sfx(3.05, "fall_whistle", 0.75, 1.5)
    sfx(3.3, "tap", 0.5, 1.2); sfx(3.45, "tap", 0.5, 1.2)
    sfx(T_TINK, "tink", 1.0, 0.9); sfx(T_TINK + 0.01, "clank", 0.5, 1.6)
    sfx(T_TINK + 0.05, "whoosh", 0.4, 1.6)
    sfx(4.0, "gasp", 0.5, 1.8)
    sfx(T_NBONK, "bonk", 1.0, 1.1); sfx(T_NBONK + 0.02, "yelp", 0.5, 2.0)
    sfx(4.62, "clank", 0.5, 1.3)
    sfx(T_NBONK + 0.2, "tweet", 0.4, 1.6); sfx(4.9, "tweet", 0.35, 1.8)
    sfx(4.45, "laugh", 0.8, 0.85); sfx(5.0, "laugh", 0.6, 0.8)
    sfx(5.4, "grumble", 0.4, 1.6)
    sfx(T_IDEA - 0.03, "ding", 0.6, 1.7)
    sfx(T_C2, "blip", 0.55, 0.9)
    sfx(6.05, "fall_whistle", 0.8, 1.2)
    for k in range(3):
        sfx(6.15 + k * 0.17, "hop", 0.35, 1.6)
    sfx(6.5, "tap", 0.5, 1.2); sfx(6.7, "tap", 0.5, 1.2)
    sfx(6.92, "sneak", 0.4, 1.4)
    sfx(7.0, "hop", 0.6, 1.3); sfx(7.05, "whoosh", 0.5, 1.4)
    sfx(T_SLAM, "wood_bump", 1.0, 0.8); sfx(T_SLAM + 0.01, "sproing", 0.8, 0.9); sfx(T_SLAM + 0.02, "thud", 0.6, 1.2)
    sfx(T_FLIP, "yelp", 0.8, 0.9); sfx(T_FLIP + 0.02, "launch", 0.6, 1.0)
    sfx(T_FLIP + 0.05, "cork_pop", 0.5, 1.3)
    sfx(T_BRICK, "bonk", 1.0, 0.7); sfx(T_BRICK + 0.02, "slab_crack", 0.8, 1.2)
    sfx(T_BRICK + 0.05, "fall_whistle", 0.4, 2.0)
    sfx(T_HAT2, "clack", 0.8, 1.2); sfx(T_HAT2 + 0.03, "ding", 0.5, 1.8)
    sfx(T_GLAND, "thud", 1.0, 0.65); sfx(T_GLAND + 0.03, "squish", 0.5, 0.8)
    sfx(8.6, "clatter", 0.4, 1.2); sfx(8.62, "stone_tock", 0.5, 1.0)
    sfx(T_GLAND + 0.2, "tweet", 0.45, 1.3); sfx(9.0, "tweet", 0.4, 1.5)
    for k in range(4):
        sfx(8.8 + k * 0.35, "hop", 0.35, 1.7)
    sfx(8.9, "laugh", 0.5, 1.7)
    sfx(T_C3, "blip", 0.6, 0.8)
    sfx(9.65, "fall_whistle", 0.85, 0.85)
    sfx(9.8, "cool", 0.4, 1.0)
    sfx(T_GIDEA - 0.03, "ding", 0.6, 1.2)
    sfx(10.0, "zoom", 0.6, 0.9); sfx(10.05, "hop", 0.5, 0.9)
    sfx(10.5, "thud", 0.4, 1.0); sfx(T_LIFT, "strain", 0.7, 0.85)
    sfx(10.62, "gasp", 0.5, 1.8)
    sfx(T_BONG, "pan_bong", 1.0, 0.75); sfx(T_BONG + 0.01, "gong", 0.6, 1.4)
    sfx(T_BONG + 0.05, "wobble", 0.5, 1.4)
    sfx(T_HATOFF, "cork_pop", 0.6, 1.1); sfx(T_HATOFF + 0.05, "whoosh", 0.4, 1.3)
    sfx(T_DROPN + 0.05, "whoosh", 0.4, 1.0)
    sfx(11.6, "thud", 0.6, 1.4)
    sfx(T_HAT3, "clack", 0.9, 0.85); sfx(T_HAT3 + 0.03, "ding", 0.4, 1.3)
    sfx(T_BUCKET, "clank", 1.0, 0.7); sfx(T_BUCKET + 0.02, "metal_crash", 0.5, 1.3)
    for k in range(5):
        sfx(12.05 + k * 0.2, "wood_bump", 0.35, 0.7 + 0.05 * k)
    sfx(12.2, "mumble", 0.5, 1.4)
    sfx(12.3, "laugh", 0.6, 0.8)
    sfx(12.5, "drip", 0.4, 1.0); sfx(12.75, "drip", 0.35, 1.2)
    sfx(T_UNBUCKET, "cork_pop", 0.8, 0.8); sfx(T_UNBUCKET + 0.04, "grumble", 0.6, 1.7)
    sfx(13.5, "clank", 0.4, 1.1)
    sfx(T_HOPN, "hop", 0.6, 1.4); sfx(T_HOPN + 0.05, "whoosh", 0.4, 1.4)
    sfx(T_SITN, "wood_bump", 0.6, 1.0)
    sfx(T_C4, "blip", 0.7, 0.6)
    sfx(T_C4 + 0.05, "rumble", 0.9, 0.8)
    sfx(T_C4 + 0.1, "gasp", 0.7, 0.8)
    sfx(14.6, "fall_whistle", 0.9, 0.55)
    for k in range(4):
        sfx(14.8 + k * 0.17, "footstep", 0.45, 0.8)
    sfx(T_PICK, "lock_click", 0.4, 1.0)
    sfx(15.25, "fall_whistle", 0.6, 0.7)
    sfx(T_BEAM, "metal_crash", 1.0, 0.7); sfx(T_BEAM + 0.01, "thud", 1.0, 0.5); sfx(T_BEAM + 0.02, "wood_bump", 0.8, 0.6)
    sfx(T_BEAM + 0.1, "sproing", 0.8, 0.8)
    sfx(T_FLIP2, "launch", 0.8, 1.2); sfx(T_FLIP2 + 0.03, "yelp", 0.7, 2.0)
    sfx(T_GRAB, "clank", 0.9, 1.0); sfx(T_GRAB + 0.03, "glove_catch", 0.6, 1.3)
    sfx(T_GRAB + 0.3, "creak", 0.5, 1.0); sfx(17.3, "creak", 0.4, 1.1); sfx(18.3, "creak", 0.3, 1.2)
    for k in range(5):
        sfx(16.3 + k * 0.18, "footstep", 0.4, 0.85)
    sfx(T_SIT, "thud", 0.5, 1.1); sfx(T_SIT + 0.02, "ahh", 0.5, 0.9)
    sfx(T_OPEN, "lock_click", 0.6, 1.0); sfx(T_OPEN + 0.08, "creak", 0.3, 1.8)
    sfx(17.95, "paper_slide", 0.4, 1.2)
    sfx(T_BITE1, "chomp", 0.9, 0.9); sfx(T_BITE1 + 0.1, "munch", 0.7, 0.9)
    sfx(18.8, "laugh", 0.5, 0.8)
    sfx(18.85, "tummy", 0.6, 1.4)
    sfx(19.05, "grumble", 0.5, 1.8)
    sfx(T_BITE2, "chomp", 0.9, 0.95); sfx(T_BITE2 + 0.1, "munch", 0.7, 0.95)
    sfx(19.6, "sigh", 0.4, 1.6)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
