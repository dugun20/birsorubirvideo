"""Grumpo & Nibbo — Episode 98: The only pen is ON A CHAIN! (post office, side view, 60 fps).

1 thing, 2 people: a post office writing desk with ONE ballpoint pen on a coiled cord; both need to fill in
their form before the clerk window closes at 5:00 (wall clock, red second hand sweeping to 12).
Structure A (3 tries + final), ending: both lose.
  1. Both slap the pen, tug of war; Grumpo yanks it and scribbles. Nibbo plucks the taut cord like a bow
     string: TWANG - the pen leaps out of his hand, bonks his forehead and flies into Nibbo's hand.
  2. Nibbo writes; Grumpo grabs the cord and reels it around his fist - Nibbo (clinging to the pen) is dragged
     up over the desk and splats against him. He takes the pen and flicks her away.
  3. Grumpo backs away across the room with pen + form, stretching the cord, humming with eyes closed.
     Nibbo hops on the desk and presses the release button on the pen holder.
Final: the freed cord whips Grumpo in the face; pen + coil ricochet off him straight into the mail box slot.
He can't reach in. 5:00 - DONG - the roller shutter slams down. Both sag; the cord pokes out of the slot,
wags, and pulls back in.
Hook: "The only pen is" / "ON A CHAIN!"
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
#                                     EPISODE 98 — THE CHAINED PEN
# =====================================================================================================
DUR = 15.6
FLOOR = 1700.0
G_FL = FLOOR - GR
N_FL = FLOOR - NR

# writing desk (slanted lectern top seen a little from above)
DX0, DX1 = 390.0, 690.0
D_BACK, D_FRONT = 1518.0, 1566.0
D_SURF = 1542.0
BASE = (520.0, 1536.0)             # chrome pen-holder base (cord anchor)
NFORM = (445.0, 1544.0)            # Nibbo's form on the desk
GFORM = (636.0, 1544.0)            # Grumpo's form on the desk
N_DESK_Y = 1432.0                  # Nibbo centre sitting on the desk
WIN = (392.0, 688.0, 1180.0, 1452.0)   # clerk window in the back wall
CLOCK = (800.0, 1300.0)
MBX = 1110.0                       # red mail box centre x
SLOT = (MBX, 1462.0)
PEN_L = 100.0
G_FAR = 930.0

# ---------------------------------------------------------------- times
T_SLAP = 0.22
T_YANK = 1.30
T_IDEA = 2.5
T_PINCH = 2.95
T_REL = 3.22
T_BONK = 3.30
T_CATCH = 3.62
T_GRABC = 5.0
T_REEL = 5.08
T_SPLAT = 6.15
T_TAKE = 6.38
T_FLICK = 6.58
T_NLAND = 7.05
T_FORM = 7.2
T_WALK0, T_WALK1 = 7.3, 8.5
T_WRITE3 = 8.55
T_NHOP0, T_NHOP1 = 8.05, 8.45
T_GLINT = 9.0
T_PRESS0 = 9.45
T_CLICK = 9.9
T_WHIP = 10.2
T_MAIL = 11.0
T_REACH = 11.35
T_CLOCK = 12.3
T_SHUT = 12.75
T_SHUT1 = 12.92
T_POKE = 14.15
T_SIGH = 14.85


def osc_tug(t):
    if t < T_SLAP or t >= T_YANK:
        return 0.0
    k = seg(t, T_SLAP, T_SLAP + 0.25)
    return 30 * k * math.sin(2 * math.pi * (t - T_SLAP) * 2.3)


# ---------------------------------------------------------------- Grumpo
def g_state(t):
    g = G(770, G_FL, "glare", (-1, 0.2))
    o = osc_tug(t)
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        g["x"] = 770 - 8 * p
        g["face"] = "glare"
        tip = pen_tip_rest()
        g["hands"] = [(lerp(705, tip[0] + 6, p), lerp(1500, tip[1] - 4, p)), (lerp(690, tip[0] - 24, p), lerp(1560, tip[1] + 6, p))]
    elif t < T_YANK:
        g["x"] = 762 + 0.5 * o
        g["face"] = "brace"
        g["rot"] = -3 + 0.08 * o
        tip, a = pen_pose(t)
        g["hands"] = [(tip[0] - 6, tip[1] - 6), (tip[0] - 30, tip[1] + 8)]
    elif t < T_REL:
        k = seg(t, T_YANK, T_YANK + 0.15)
        g["x"] = lerp(762, 800, eout(k)) if t < T_YANK + 0.15 else lerp(800, 775, eio(seg(t, T_YANK + 0.15, 1.8)))
        g["rot"] = 6 * (1 - seg(t, T_YANK, 1.8))
        g["face"] = "dazed" if t < T_YANK + 0.12 else "smug"
        g["look"] = (-0.6, 0.7)
        tip, a = pen_pose(t)
        g["hands"] = [pen_hand(t), (612, 1552)]
    elif t < T_GRABC:
        g["x"] = 775
        if t < T_BONK:
            g["face"] = "smug"
            g["look"] = (-0.6, 0.7)
            g["hands"] = [(668 + 40 * seg(t, T_REL, T_BONK), 1500 - 20 * seg(t, T_REL, T_BONK)), (612, 1552)]
        elif t < 4.25:
            k = seg(t, T_BONK, T_BONK + 0.25)
            g["rot"] = -10 * math.sin(math.pi * k) + 4 * math.sin((t - T_BONK) * 9) * (1 - seg(t, T_BONK, 4.25))
            g["face"] = "yelp" if t < T_BONK + 0.3 else "dazed"
            g["hands"] = [(700 + 10 * math.sin(t * 20), 1478), (720, 1520)]
        elif t < 4.6:
            g["face"] = "glare"
            g["look"] = (-1, 0.1)
            g["hands"] = [(690, 1520), (700, 1560)]
        else:
            g["face"] = "track"
            g["look"] = (-1, 0.5)
            p = eio(seg(t, 4.7, T_GRABC))
            g["hands"] = [(lerp(690, 562, p), lerp(1520, 1520, p)), (700, 1560)]
    elif t < T_TAKE:
        p = seg(t, T_REEL, T_SPLAT)
        g["x"] = lerp(775, 840, eio(p))
        g["face"] = "glare" if t < T_SPLAT else "dazed"
        if t >= T_SPLAT + 0.08:
            g["face"] = "smug"
        g["rot"] = 5 * math.sin(p * math.pi)
        g["hands"] = [reel_fist(t), (g["x"] - 100, 1575)]
    elif t < T_WALK0:
        g["x"] = 840
        g["face"] = "smug" if t < T_FORM else "taunt"
        g["look"] = (-1, 0)
        tip, a = pen_pose(t)
        fl = (g["x"] - 150 + 30 * seg(t, T_FLICK - 0.1, T_FLICK) - 40 * seg(t, T_FLICK, T_FLICK + 0.1), 1462)
        if t < T_FORM:
            g["hands"] = [pen_hand(t), fl if t < T_FLICK + 0.3 else (g["x"] - 110, 1560)]
        else:
            p = eio(seg(t, T_FORM, T_FORM + 0.15))
            fp = held_form_pos(t, g["x"])
            g["hands"] = [pen_hand(t), (lerp(g["x"] - 110, fp[0] + 30, p), lerp(1560, fp[1] + 20, p))]
    elif t < T_WHIP:
        if t < T_WALK1:
            p = seg(t, T_WALK0, T_WALK1)
            g["x"] = lerp(840, G_FAR, eio(p))
            g["y"] = G_FL - walk_bob(t, T_WALK0, T_WALK1, 4, 14)
            g["face"] = "taunt"
            g["look"] = (-1, 0)
        else:
            g["x"] = G_FAR
            g["face"] = "bliss"
            g["rot"] = 3 * math.sin((t - T_WALK1) * 5)
        fp = held_form_pos(t, g["x"])
        g["hands"] = [pen_hand(t), (fp[0] + 30, fp[1] + 20)]
    elif t < T_CLOCK:
        g["x"] = G_FAR + 14 * eout(seg(t, T_WHIP, T_WHIP + 0.2))
        k = seg(t, T_WHIP, T_WHIP + 0.35)
        g["rot"] = 14 * math.sin(math.pi * k)
        if t < 10.6:
            g["face"] = "pain"
            g["hands"] = [(g["x"] - 100, 1440 - 30 * k), (g["x"] - 80, 1480)]
        elif t < 10.78:
            g["face"] = "dazed"
            g["hands"] = [(g["x"] - 100, 1560), (g["x"] + 100, 1560)]
        elif t < T_REACH:
            g["face"] = "dazed"
            lx = 1 if t > 10.9 else -0.3
            g["look"] = (lx, -0.6 if t < 10.95 else 0.2)
            g["hands"] = [(g["x"] - 100, 1560), (g["x"] + 100, 1540)]
        else:
            g["face"] = "brace"
            g["look"] = (1, 0)
            p = eio(seg(t, T_REACH, T_REACH + 0.25))
            jig = 6 * math.sin(t * 38) if t > T_REACH + 0.25 else 0
            g["hands"] = [(g["x"] - 100, 1560), (lerp(g["x"] + 100, SLOT[0] - 18, p) + jig, lerp(1540, SLOT[1] + 2, p))]
            g["rot"] = 4 * p
    else:
        g["x"] = G_FAR + 14
        g["rot"] = 0
        if t < T_SHUT:
            g["face"] = "dazed"
            g["look"] = (-1, -1)
            g["hands"] = [(g["x"] - 100, 1560), (g["x"] + 100, 1560)]
        elif t < T_SHUT + 0.4:
            g["face"] = "yelp"
            g["look"] = (-1, -0.5)
            g["y"] = G_FL - hop(t, T_SHUT1, T_SHUT1 + 0.3, 40)
            g["hands"] = [(g["x"] - 110, 1500), (g["x"] + 110, 1500)]
        elif t < T_POKE:
            g["face"] = "flat"
            g["look"] = (-1, -0.2)
            g["hands"] = [(g["x"] - 100, 1575), (g["x"] + 100, 1575)]
        elif t < T_SIGH:
            g["face"] = "track"
            g["look"] = (1, -0.4)
            g["hands"] = [(g["x"] - 100, 1575), (g["x"] + 100, 1575)]
        else:
            k = eio(seg(t, T_SIGH, T_SIGH + 0.5))
            g["face"] = "flat"
            g["look"] = (0, 0.6)
            g["sx"], g["sy"] = 1 + 0.06 * k, 1 - 0.08 * k
            g["y"] = G_FL + GR * 0.08 * k
            g["hands"] = [(g["x"] - 100, 1595), (g["x"] + 100, 1595)]
    sx, sy = squash(t, T_BONK, 0.25, 0.12)
    if T_BONK <= t < T_BONK + 0.25:
        g["sx"], g["sy"] = sx, sy
    return g


def reel_fist(t):
    """Grumpo's right fist winding the cord around itself."""
    p = seg(t, T_REEL, T_SPLAT)
    cx = lerp(562, 700, eio(p))
    cy = lerp(1520, 1500, p)
    if T_REEL <= t < T_SPLAT:
        a = (t - T_REEL) * 18
        return cx + 16 * math.cos(a), cy + 16 * math.sin(a)
    return cx, cy


def held_form_pos(t, gx):
    return gx - 135, 1518


# ---------------------------------------------------------------- Nibbo
def n_state(t):
    n = N(310, N_FL, "angry", (1, 0.2))
    o = osc_tug(t)
    n["desk"] = False
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        n["x"] = 310 + 8 * p
        tip = pen_tip_rest()
        n["hands"] = [(lerp(380, tip[0] - 92, p), lerp(1520, tip[1] - 4, p)), (lerp(390, tip[0] - 70, p), lerp(1560, tip[1] + 6, p))]
    elif t < T_YANK:
        n["x"] = 318 + 0.5 * o
        n["rot"] = 3 + 0.08 * o
        n["face"] = "angry"
        tip, a = pen_pose(t)
        n["hands"] = [(tip[0] - 95, tip[1] - 4), (tip[0] - 72, tip[1] + 8)]
    elif t < 2.1:
        if t < 1.75:
            p = seg(t, T_YANK, 1.75)
            n["x"] = lerp(318, 240, eout(p))
            n["y"] = N_FL - hop(t, T_YANK, 1.75, 60)
            n["rot"] = -80 * eout(p)
            n["face"] = "wow"
            n["hands"] = [(n["x"] + 90, n["y"] - 90), (n["x"] + 100, n["y"] - 40)]
        else:
            p = eio(seg(t, 1.75, 2.1))
            n["x"] = lerp(240, 300, p)
            n["rot"] = lerp(-80, 0, p)
            n["face"] = "dizzy"
            n["hands"] = [(n["x"] - 100, 1620), (n["x"] + 100, 1620)]
    elif t < T_CATCH:
        n["x"] = 300 if t < 2.75 else lerp(300, 332, eio(seg(t, 2.75, T_PINCH)))
        if t < T_IDEA:
            n["face"] = "angry"
            n["hands"] = [(n["x"] - 100, 1620), (n["x"] + 100, 1620)]
        elif t < 2.75:
            n["face"] = "sly"
            n["look"] = (1, -0.3)
            n["hands"] = [(n["x"] - 100, 1620), (n["x"] + 100, 1620)]
        elif t < T_REL:
            n["face"] = "sly" if t < T_PINCH else "careful"
            n["look"] = (1, 0)
            n["hands"] = [pinch_pt(t), (n["x"] + 60, 1640)]
            n["rot"] = -8 * seg(t, T_PINCH, T_REL)
        else:
            n["face"] = "wow"
            n["look"] = (1, -0.6)
            tip, a = pen_pose(t)
            p = seg(t, T_REL, T_CATCH)
            n["hands"] = [(lerp(500, pen_hand(t)[0], p), lerp(1610, pen_hand(t)[1], p)), (n["x"] + 60, 1640)]
    elif t < T_REEL + 0.08:
        n["x"] = 332
        n["face"] = "happy" if t < 4.6 else "giggle"
        n["look"] = (1, 0.7)
        n["hands"] = [pen_hand(t), (NFORM[0] - 40, NFORM[1] + 4)]
    elif t < T_FLICK:
        x, y, r = n_drag(t)
        n["x"], n["y"], n["rot"] = x, y, r
        n["face"] = "wow" if t < T_SPLAT else "squeezed"
        n["look"] = (1, 0)
        if T_REEL + 0.08 <= t < T_SPLAT and t > 5.5:
            n["sx"], n["sy"] = 1.12, 0.88
        if t >= T_SPLAT:
            k = seg(t, T_SPLAT, T_SPLAT + 0.2)
            n["sx"], n["sy"] = lerp(0.78, 0.9, k), lerp(1.18, 1.08, k)
            n["x"] = 600 - 8 * k
        if t < T_TAKE:
            hx, hy = drag_pen(t)[2]
            n["hands"] = [(hx, hy), (hx + 4, hy + 26)]
        else:
            n["face"] = "sulk"
            n["hands"] = [(n["x"] + 70, n["y"] + 60), (n["x"] - 80, n["y"] + 60)]
    elif t < T_NHOP0:
        if t < T_NLAND:
            p = seg(t, T_FLICK, T_NLAND)
            x, y = arc_pt((592, 1446), (300, N_FL), eout(p) if False else p, 150)
            n["x"], n["y"] = x, y
            n["rot"] = -360 * p
            n["face"] = "wow"
            n["hands"] = [(x - 90, y - 60), (x + 90, y - 60)]
        else:
            n["x"] = 300
            sx, sy = squash(t, T_NLAND, 0.3, 0.25)
            n["sx"], n["sy"] = sx, sy
            n["y"] = N_FL + NR * (1 - sy)
            n["face"] = "dizzy" if t < 7.6 else ("angry" if t < 7.85 else "sly")
            n["look"] = (1, 0.2) if t < 7.85 else (1, -0.2)
            n["hands"] = [(n["x"] - 100, 1620), (n["x"] + 100, 1620)]
    elif t < T_NHOP1:
        p = seg(t, T_NHOP0, T_NHOP1)
        x, y = arc_pt((300, N_FL), (418, N_DESK_Y), p, 120)
        n["x"], n["y"] = x, y
        n["face"] = "sly"
        n["desk"] = True
        n["hands"] = [(x - 90, y + 20), (x + 90, y + 20)]
    else:
        n["desk"] = True
        n["x"] = 418
        sx, sy = squash(t, T_NHOP1, 0.25, 0.2)
        n["sx"], n["sy"] = sx, sy
        n["y"] = N_DESK_Y + NR * (1 - sy)
        if t < T_GLINT:
            n["face"] = "watch"
            n["look"] = (1, 0.8)
            n["hands"] = [(n["x"] - 95, n["y"] + 70), (n["x"] + 80, n["y"] + 80)]
        elif t < T_CLICK + 0.05:
            n["face"] = "sly" if t < T_PRESS0 else "careful"
            n["look"] = (1, 0.6)
            p = eio(seg(t, T_PRESS0, T_PRESS0 + 0.3))
            dip = 10 * seg(t, T_CLICK - 0.08, T_CLICK)
            n["hands"] = [(n["x"] - 95, n["y"] + 70), (lerp(n["x"] + 80, BASE[0] - 4, p), lerp(n["y"] + 80, BASE[1] - 30, p) + dip)]
        elif t < T_MAIL:
            n["face"] = "giggle" if t < T_WHIP else "wow"
            n["look"] = (1, -0.2)
            n["hands"] = [(n["x"] - 95, n["y"] + 70), (n["x"] + 60, n["y"] - 60) if t > T_WHIP else (BASE[0] - 4, BASE[1] - 20)]
        elif t < T_CLOCK:
            n["face"] = "gape" if t < 11.6 else "sulk"
            n["look"] = (1, 0)
            n["hands"] = [(n["x"] - 95, n["y"] + 70), (n["x"] + 95, n["y"] + 70)]
        elif t < T_SHUT:
            n["face"] = "wow"
            n["look"] = (1, -1)
            n["hands"] = [(n["x"] - 95, n["y"] + 70), (n["x"] + 95, n["y"] + 70)]
        elif t < T_SHUT + 0.45:
            n["face"] = "wow"
            n["look"] = (1, -0.4)
            n["y"] = N_DESK_Y - hop(t, T_SHUT1, T_SHUT1 + 0.3, 50)
            n["hands"] = [(n["x"] - 100, n["y"] - 50), (n["x"] + 100, n["y"] - 50)]
        elif t < T_POKE:
            n["face"] = "sulk"
            n["look"] = (1, -0.4)
            n["hands"] = [(n["x"] - 95, n["y"] + 70), (n["x"] + 95, n["y"] + 70)]
        elif t < T_SIGH:
            n["face"] = "wow"
            n["look"] = (1, 0)
            n["hands"] = [(n["x"] - 95, n["y"] + 70), (n["x"] + 95, n["y"] + 70)]
        else:
            k = eio(seg(t, T_SIGH, T_SIGH + 0.5))
            n["face"] = "sulk"
            n["look"] = (0.5, 0.6)
            n["sx"], n["sy"] = 1 + 0.06 * k, 1 - 0.08 * k
            n["y"] = N_DESK_Y + NR * 0.08 * k
            n["hands"] = [(n["x"] - 95, n["y"] + 74), (n["x"] + 95, n["y"] + 74)]
    return n


DRAG_KEYS = [(T_REEL + 0.08, (332.0, N_FL, 0.0)), (5.5, (420.0, 1476.0, -28.0)), (T_SPLAT, (600.0, 1446.0, -12.0))]


def n_drag(t):
    x, y, r = kv(min(t, T_SPLAT), DRAG_KEYS)
    if t >= T_SPLAT:
        x -= 8 * seg(t, T_SPLAT, T_SPLAT + 0.2)
    return x, y, r


def drag_pen(t):
    """pen clutched in front of Nibbo while she is dragged: tip, angle, hand."""
    x, y, r = n_drag(t)
    rr = math.radians(r)
    tip = (x + 125 * math.cos(rr), y + 125 * math.sin(rr) - 10)
    a = 10 + r
    ra = math.radians(a)
    return tip, a, (tip[0] - 36 * math.cos(ra), tip[1] - 36 * math.sin(ra))


def pinch_pt(t):
    """Nibbo's fingers on the cord: reach the mid point, then pull it down like a bow string."""
    tip, a = pen_pose(T_REL - 0.01)
    c = pen_cap(tip, a)
    m0 = ((BASE[0] + c[0]) / 2, (BASE[1] + c[1]) / 2)
    if t < T_PINCH:
        p = eio(seg(t, 2.75, T_PINCH))
        return lerp(300 + 100, m0[0], p), lerp(1620, m0[1], p)
    p = eio(seg(t, T_PINCH, T_REL))
    return lerp(m0[0], 500, p), lerp(m0[1], 1612, p)


# ---------------------------------------------------------------- pen
def pen_tip_rest():
    return (BASE[0] + 108, BASE[1] - 2)


def pen_cap(tip, a):
    r = math.radians(a)
    return tip[0] - PEN_L * math.cos(r), tip[1] - PEN_L * math.sin(r)


def write_wig(t, t0, speed=1.0):
    k = t - t0
    return 14 * math.sin(k * 26 * speed) + 6 * math.sin(k * 7.3), 4 * math.sin(k * 13 * speed + 1)


def pen_pose(t):
    """returns tip (x,y), angle (deg, cap -> tip)."""
    if t < T_SLAP:
        return pen_tip_rest(), 0.0
    if t < T_YANK:
        o = osc_tug(t)
        lift = 14 * seg(t, T_SLAP, T_SLAP + 0.2)
        return (BASE[0] + 112 + o, BASE[1] - 4 - lift), -4.0
    if t < T_YANK + 0.15:
        p = eout(seg(t, T_YANK, T_YANK + 0.15))
        a0 = (BASE[0] + 112, BASE[1] - 18)
        return (lerp(a0[0], GFORM[0], p), lerp(a0[1], GFORM[1], p)), lerp(-4, 105, p)
    if t < T_REL:
        wx, wy = write_wig(t, T_YANK + 0.15) if t > T_YANK + 0.3 else (0, 0)
        return (GFORM[0] + wx, GFORM[1] - 2 + wy), 105.0
    if t < T_BONK:
        p = seg(t, T_REL, T_BONK)
        a0 = (GFORM[0] + write_wig(T_REL, T_YANK + 0.15)[0], GFORM[1] - 2)
        return (lerp(a0[0], 712, p), lerp(a0[1], 1488, p)), lerp(105, 20, p)
    if t < T_CATCH:
        p = seg(t, T_BONK, T_CATCH)
        x, y = arc_pt((712, 1488), (NFORM[0] + 4, NFORM[1] - 2), eio(p), 110)
        return (x, y), lerp(20, 75 - 360, eio(p))
    if t < T_REEL + 0.08:
        wx, wy = write_wig(t, T_CATCH, 1.1) if t > T_CATCH + 0.12 else (0, 0)
        return (NFORM[0] + 4 + wx, NFORM[1] - 2 + wy), 75.0
    if t < T_TAKE:
        tip, a, h = drag_pen(t)
        return tip, a
    if t < T_WALK0:
        p = eout(seg(t, T_TAKE, T_TAKE + 0.15))
        a0, a1, h = drag_pen(T_TAKE)
        return (lerp(a0[0], 760, p), lerp(a0[1], 1372, p)), lerp(a1, -80, p)
    if t < T_WHIP:
        g = g_state_pos(t)
        if t < T_WALK1:
            return (g - 80, 1372 + walk_off(t)), -80.0
        p = eio(seg(t, T_WALK1, T_WRITE3 + 0.1))
        fx, fy = held_form_pos(t, g)
        wx, wy = write_wig(t, T_WRITE3, 0.9) if t > T_WRITE3 + 0.1 else (0, 0)
        return (lerp(g - 80, fx + wx * 0.7, p), lerp(1372, fy + 8 + wy, p)), lerp(-80, 118, p)
    # flying into the mail box
    p = seg(t, T_WHIP, T_MAIL)
    x, y = arc_pt((G_FAR - 100, 1505), (SLOT[0], SLOT[1] + 8), ein(p) * 0.35 + p * 0.65, 230)
    a = lerp(118, 90 + 720, eio(p))
    if t >= T_MAIL:
        k = seg(t, T_MAIL, T_MAIL + 0.15)
        return (SLOT[0], SLOT[1] + 8 + 120 * k), 90.0
    return (x, y), a


def g_state_pos(t):
    if t < T_WALK0:
        return 840.0
    if t < T_WALK1:
        return lerp(840, G_FAR, eio(seg(t, T_WALK0, T_WALK1)))
    return G_FAR


def walk_off(t):
    return -walk_bob(t, T_WALK0, T_WALK1, 4, 14)


def pen_hand(t):
    tip, a = pen_pose(t)
    r = math.radians(a)
    return tip[0] - 36 * math.cos(r), tip[1] - 36 * math.sin(r)


def pen_svg(tip, a):
    return (f'<g transform="translate({tip[0]:.1f} {tip[1]:.1f}) rotate({a:.1f})">'
            f'<path d="M0 0 L-14 -6 L-14 6Z" fill="#cfd6de" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>'
            f'<circle cx="-1" cy="0" r="2.5" fill="{OL}"/>'
            f'<rect x="-{PEN_L}" y="-8" width="{PEN_L-14}" height="16" rx="6" fill="#2f6fd8" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="-34" y="-9" width="18" height="18" rx="4" fill="#8fb8ff" stroke="{OL}" stroke-width="3"/>'
            f'<path d="M-{PEN_L-8} -3 h{PEN_L-44}" stroke="#ffffff" stroke-width="3" opacity="0.6" stroke-linecap="round"/>'
            f'<rect x="-{PEN_L+8}" y="-6" width="12" height="12" rx="3" fill="#9aa3ad" stroke="{OL}" stroke-width="3"/></g>')


# ---------------------------------------------------------------- coil cord
def coil_path(p0, p1, loops=None, amp=None, sag=0.0, phase=0.0, wob=0.0):
    x0, y0 = p0
    x1, y1 = p1
    L = math.hypot(x1 - x0, y1 - y0) + 1e-6
    if loops is None:
        loops = max(4, min(22, int(L / 22)))
    if amp is None:
        amp = max(4.5, min(11.0, 11.0 * (120.0 / L) ** 0.5))
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    pts = []
    N_ = loops * 8
    for k in range(N_ + 1):
        u = k / N_
        s = math.sin(2 * math.pi * loops * u + phase)
        w = wob * math.sin(math.pi * u) * math.sin(phase * 0.7)
        sy = sag * math.sin(math.pi * u)
        e = min(1.0, u * 8, (1 - u) * 8)
        x = x0 + ux * L * u + nx * (amp * s * e + w)
        y = y0 + uy * L * u + ny * (amp * s * e + w) + sy
        pts.append(f"{x:.1f},{y:.1f}")
    return " ".join(pts)


def coil_svg(p0, p1, **kw):
    pts = coil_path(p0, p1, **kw)
    return (f'<polyline points="{pts}" fill="none" stroke="{OL}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pts}" fill="none" stroke="#5b6274" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>')


def cord_layer(t):
    """cord from anchor (base or free end) to the pen cap (+ mid points for pinch / reel)."""
    tip, a = pen_pose(t)
    c = pen_cap(tip, a)
    if t >= T_MAIL + 0.1:
        return ""
    if t < T_CLICK:
        A = BASE
    elif t < T_WHIP:
        p = ein(seg(t, T_CLICK, T_WHIP))
        A = (lerp(BASE[0], G_FAR - 42, p), lerp(BASE[1], 1562, p))
    else:
        r = math.radians(a)
        A = (c[0] - 46 * math.cos(r), c[1] - 46 * math.sin(r))
    L = math.hypot(c[0] - A[0], c[1] - A[1])
    sag = max(0.0, (150 - L) * 0.28)
    if T_PINCH <= t < T_REL:
        m = pinch_pt(t)
        return coil_svg(A, m) + coil_svg(m, c)
    if 2.75 <= t < T_PINCH:
        return coil_svg(A, c, sag=sag)
    if T_REL <= t < T_REL + 0.6:
        k = seg(t, T_REL, T_REL + 0.6)
        return coil_svg(A, c, wob=40 * (1 - k), phase=(t - T_REL) * 60)
    if T_GRABC <= t < T_TAKE:
        f = reel_fist(t)
        wound = 18 * seg(t, T_REEL, T_SPLAT) if t >= T_REEL else 0
        o = coil_svg(A, f) + coil_svg(f, c)
        if wound > 0:
            o += (f'<circle cx="{f[0]:.1f}" cy="{f[1]:.1f}" r="{16 + wound * 0.6:.1f}" fill="none" stroke="{OL}" stroke-width="{8 + wound*0.5:.1f}"/>'
                  f'<circle cx="{f[0]:.1f}" cy="{f[1]:.1f}" r="{16 + wound * 0.6:.1f}" fill="none" stroke="#5b6274" stroke-width="{3 + wound*0.4:.1f}" stroke-dasharray="6 4"/>')
        return o
    if T_CLICK <= t < T_WHIP:
        return coil_svg(A, c, phase=(t - T_CLICK) * 80)
    if t >= T_WHIP:
        return coil_svg(A, c, loops=6, amp=10, phase=(t - T_WHIP) * 50)
    return coil_svg(A, c, sag=sag)


# ---------------------------------------------------------------- forms + scribbles
def desk_pt(cx, cy, u, v, w=40.0):
    return cx + u * (w + 4 * v), cy + v * 15


def form_flat(cx, cy, prog, streak=0.0, t=0.0, tint="#ffffff"):
    c = [desk_pt(cx, cy, -1, -1), desk_pt(cx, cy, 1, -1), desk_pt(cx, cy, 1, 1), desk_pt(cx, cy, -1, 1)]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in c)
    o = [f'<polygon points="{pts}" fill="{tint}" stroke="{OL}" stroke-width="3.5" stroke-linejoin="round"/>']
    for v in (-0.55, -0.1, 0.35):
        x0, y0 = desk_pt(cx, cy, -0.8, v)
        x1, y1 = desk_pt(cx, cy, 0.8, v)
        o.append(f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="#b9c8d8" stroke-width="2.5"/>')
    o.append(scribble(cx, cy, prog))
    if streak > 0:
        x0, y0 = desk_pt(cx, cy, 0.2, 0.1)
        o.append(f'<path d="M{x0:.1f} {y0:.1f} q{30*streak:.1f} {-10*streak:.1f} {80*streak:.1f} {-46*streak:.1f}" fill="none" stroke="#1f4fb0" stroke-width="3.5" stroke-linecap="round"/>')
    return "".join(o)


def scribble(cx, cy, prog, rows=(-0.55, -0.1, 0.35), tf=desk_pt):
    if prog <= 0:
        return ""
    o = []
    for j, v in enumerate(rows):
        q = cl(prog * len(rows) - j)
        if q <= 0:
            continue
        pts = []
        n = int(2 + 12 * q)
        for k in range(n + 1):
            u = -0.78 + 1.56 * q * k / max(1, n)
            vv = v + (-0.12 if k % 2 else 0.1)
            x, y = tf(cx, cy, u, vv)
            pts.append(f"{x:.1f},{y:.1f}")
        o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#1f4fb0" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>')
    return "".join(o)


def held_pt(cx, cy, u, v, w=36.0):
    return cx + u * w, cy + v * 44


def form_held(cx, cy, prog, rot=0.0):
    o = [f'<g transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})">',
         f'<rect x="{cx-38:.1f}" y="{cy-48:.1f}" width="76" height="96" rx="4" fill="#ffffff" stroke="{OL}" stroke-width="4"/>']
    for v in (-0.6, -0.2, 0.2, 0.6):
        o.append(f'<path d="M{cx-28:.1f} {cy+v*44:.1f} h56" stroke="#b9c8d8" stroke-width="2.5"/>')
    o.append(scribble(cx, cy, 0.34, rows=(-0.6,), tf=held_pt))
    o.append(f'<path d="M{cx-10:.1f} {cy-30:.1f} q20 -6 40 -12" fill="none" stroke="#1f4fb0" stroke-width="3" stroke-linecap="round"/>')
    o.append(scribble(cx, cy, prog, rows=(-0.2, 0.2, 0.6), tf=held_pt))
    o.append('</g>')
    return "".join(o)


def forms_layer(t):
    o = []
    # Nibbo's form (stays on the desk)
    nprog = 0.0
    if t >= T_CATCH + 0.12:
        nprog = cl((min(t, T_REEL + 0.08) - T_CATCH - 0.12) / 1.6) * 0.62
    o.append(form_flat(NFORM[0], NFORM[1], nprog, t=t))
    # Grumpo's form on the desk until he takes it
    if t < T_FORM:
        gprog = 0.0
        if t >= T_YANK + 0.3:
            gprog = cl((min(t, T_REL) - T_YANK - 0.3) / 1.6) * 0.34
        streak = eout(seg(t, T_REL, T_REL + 0.08)) if t >= T_REL else 0.0
        o.append(form_flat(GFORM[0], GFORM[1], gprog, streak, t))
    return "".join(o)


def held_form_layer(t, g):
    if t < T_FORM:
        return ""
    if t < T_WHIP:
        p = eio(seg(t, T_FORM, T_FORM + 0.15))
        fx, fy = held_form_pos(t, g["x"])
        x, y = lerp(GFORM[0], fx, p), lerp(GFORM[1], fy, p)
        prog = cl((t - T_WRITE3 - 0.1) / 1.6) if t > T_WRITE3 + 0.1 else 0.0
        return form_held(x, y, prog, lerp(0, -6, p))
    # falls fluttering to the floor
    p = seg(t, T_WHIP, T_WHIP + 1.1)
    fx, fy = held_form_pos(T_WHIP, G_FAR)
    x = fx - 40 * p + 30 * math.sin(p * 9)
    y = lerp(fy, FLOOR - 8, eio(p))
    rot = -6 + 40 * math.sin(p * 7) * (1 - p) + 84 * eio(p)
    sc = lerp(1.0, 1.0, p)
    if p >= 1:
        return (f'<g transform="translate({fx-40:.1f} {FLOOR-6:.1f})"><path d="M-46 -4 L42 -6 L50 4 L-40 6Z" fill="#ffffff" stroke="{OL}" stroke-width="3.5"/>'
                f'<path d="M-30 -1 l20 0 M0 -1 l26 -1" stroke="#1f4fb0" stroke-width="2.5"/></g>')
    return form_held(x, y, 1.0, rot)


# ---------------------------------------------------------------- scenery
EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.22"/></radialGradient>'
              '<linearGradient id="wall98" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe3ec"/>'
              '<stop offset="1" stop-color="#e3eff2"/></linearGradient>'
              '<linearGradient id="inside98" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4464"/>'
              '<stop offset="1" stop-color="#2e2a44"/></linearGradient>'
              '<linearGradient id="slat98" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c7ccd6"/>'
              '<stop offset="1" stop-color="#9aa1b0"/></linearGradient>'
              '<linearGradient id="red98" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e8463a"/>'
              '<stop offset="0.7" stop-color="#d8342c"/><stop offset="1" stop-color="#a81f1a"/></linearGradient>')


def envelope_icon(x, y, s=1.0, col="#ffffff", line="#d8342c"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
            f'<rect x="-34" y="-22" width="68" height="44" rx="6" fill="{col}" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M-32 -18 L0 6 L32 -18" fill="none" stroke="{line}" stroke-width="5" stroke-linejoin="round"/></g>')


def parcel_icon(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
            f'<path d="M-30 -14 L0 -28 L30 -14 L30 20 L0 34 L-30 20Z" fill="#e0a860" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-30 -14 L0 0 L30 -14 M0 0 V34" fill="none" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-15 -21 L15 -7" stroke="#c0824a" stroke-width="6"/></g>')


def plane_icon(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f}) rotate(-20)">'
            f'<path d="M-40 0 L40 -4 L46 0 L40 4Z M-6 -2 L-20 -30 L-10 -30 L12 -2Z M-6 2 L-20 30 L-10 30 L12 2Z M-36 0 L-44 -14 L-38 -14 L-28 0Z" '
            f'fill="#ffffff" stroke="{OL}" stroke-width="3.5" stroke-linejoin="round"/></g>')


def clock_svg(t):
    cx, cy = CLOCK
    rem = T_CLOCK - t      # seconds until 5:00
    if rem > 0:
        sec_a = -rem * 6
        min_a = -6.0
    else:
        sec_a = -rem * 6
        min_a = 0.0 + 2 * math.sin(min(1.0, -rem * 8) * math.pi) * (1 if -rem < 0.2 else 0)
    hr_a = 150 + min_a / 12
    sc = 1 + 0.12 * math.sin(math.pi * seg(t, T_CLOCK, T_CLOCK + 0.3)) if t >= T_CLOCK else 1.0
    o = [f'<g transform="translate({cx} {cy}) scale({sc:.3f})">',
         f'<circle r="58" fill="#f6f1e6" stroke="{OL}" stroke-width="6"/><circle r="50" fill="#ffffff" stroke="#c8ccd6" stroke-width="3"/>']
    for k in range(12):
        a = math.radians(k * 30)
        r0 = 38 if k % 3 else 34
        o.append(f'<line x1="{r0*math.sin(a):.1f}" y1="{-r0*math.cos(a):.1f}" x2="{44*math.sin(a):.1f}" y2="{-44*math.cos(a):.1f}" stroke="{OL}" stroke-width="{4 if k % 3 == 0 else 2.5}" stroke-linecap="round"/>')
    o.append(f'<line x1="0" y1="0" x2="0" y2="-24" stroke="{OL}" stroke-width="7" stroke-linecap="round" transform="rotate({hr_a:.1f})"/>')
    o.append(f'<line x1="0" y1="0" x2="0" y2="-38" stroke="{OL}" stroke-width="5" stroke-linecap="round" transform="rotate({min_a:.1f})"/>')
    o.append(f'<line x1="0" y1="8" x2="0" y2="-42" stroke="#e8302a" stroke-width="2.5" stroke-linecap="round" transform="rotate({sec_a:.1f})"/>')
    o.append(f'<circle r="5" fill="#e8302a" stroke="{OL}" stroke-width="2"/></g>')
    return "".join(o)


def shutter_y(t):
    top = WIN[2]
    if t < T_SHUT:
        return top + 44
    if t < T_SHUT1:
        return lerp(top + 44, WIN[3], ein(seg(t, T_SHUT, T_SHUT1)))
    k = seg(t, T_SHUT1, T_SHUT1 + 0.3)
    return WIN[3] - 14 * math.sin(math.pi * k) * (1 - k)


def window_svg(t):
    x0, x1, y0, y1 = WIN
    o = []
    # frame
    o.append(f'<rect x="{x0-26}" y="{y0-26}" width="{x1-x0+52}" height="{y1-y0+40}" rx="10" fill="#7b5a3c" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="url(#inside98)"/>')
    # pigeonholes inside
    for j in range(2):
        for i in range(6):
            xx = x0 + 22 + i * 44
            yy = y0 + 62 + j * 56
            o.append(f'<rect x="{xx}" y="{yy}" width="40" height="50" fill="#3a3552" stroke="#221c2e" stroke-width="3"/>')
            if (i + j) % 3 != 1:
                col = ["#f6f1e6", "#ffd9a0", "#cfe8ff", "#ffc7d4"][(i * 3 + j) % 4]
                o.append(f'<rect x="{xx+6}" y="{yy+22}" width="28" height="22" rx="2" fill="{col}" stroke="{OL}" stroke-width="2.5"/>')
    # inner counter with a parcel scale
    o.append(f'<rect x="{x0}" y="{y1-78}" width="{x1-x0}" height="78" fill="#5c4a3a"/>')
    o.append(f'<rect x="{x0+180}" y="{y1-108}" width="84" height="26" rx="6" fill="#d0d6de" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{x0+196}" y="{y1-82}" width="52" height="12" fill="#9aa3ad" stroke="{OL}" stroke-width="3"/>'
             f'{parcel_icon(x0 + 222, y1 - 136, 0.8)}')
    # rolling shutter
    sy = shutter_y(t)
    h = sy - y0
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{h:.1f}" fill="url(#slat98)"/>')
    k = 0
    yy = sy - 22
    while yy > y0:
        o.append(f'<path d="M{x0} {yy:.1f} H{x1}" stroke="#7c8494" stroke-width="3"/>')
        yy -= 22
        k += 1
    o.append(f'<rect x="{x0}" y="{sy-16:.1f}" width="{x1-x0}" height="16" fill="#8a92a2" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{(x0+x1)/2-24:.1f}" y="{sy-12:.1f}" width="48" height="8" rx="4" fill="#5a6070"/>')
    # housing box on top
    o.append(f'<rect x="{x0-10}" y="{y0-30}" width="{x1-x0+20}" height="34" rx="6" fill="#9aa1b0" stroke="{OL}" stroke-width="5"/>')
    # sill
    o.append(f'<rect x="{x0-36}" y="{y1-6}" width="{x1-x0+72}" height="24" rx="6" fill="#a07a52" stroke="{OL}" stroke-width="5"/>')
    # lock icon plate appears when closed
    if t >= T_SHUT1:
        k = eback(seg(t, T_SHUT1, T_SHUT1 + 0.35))
        cx, cy = (x0 + x1) / 2, y0 + 150
        o.append(f'<g transform="translate({cx} {cy}) scale({k:.3f})"><circle r="46" fill="#e8302a" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M-16 -4 v-12 a16 16 0 0 1 32 0 v12" fill="none" stroke="#ffffff" stroke-width="7"/>'
                 f'<rect x="-22" y="-6" width="44" height="32" rx="6" fill="#ffffff"/><circle cx="0" cy="8" r="5" fill="#e8302a"/></g>')
    return "".join(o)


def mailbox_svg(t, front=True):
    x = MBX
    wob = 0.0
    if T_MAIL <= t < T_MAIL + 0.5:
        k = seg(t, T_MAIL, T_MAIL + 0.5)
        wob = 4 * math.sin(k * 20) * (1 - k)
    if T_POKE <= t < T_POKE + 1.0:
        k = seg(t, T_POKE + 0.55, T_POKE + 1.0)
        wob = 2 * math.sin(k * 24) * (1 - k) if t > T_POKE + 0.55 else 0
    o = [f'<g transform="rotate({wob:.2f} {x} {FLOOR})">']
    o.append(f'<rect x="{x-86}" y="{FLOOR-40}" width="172" height="40" rx="6" fill="#2b2a33" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{x-70} {FLOOR-40} V1420 Q {x-70} 1350 {x} 1350 Q {x+70} 1350 {x+70} 1420 V{FLOOR-40}Z" fill="url(#red98)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M{x-80} 1412 H{x+80}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/><path d="M{x-80} 1412 H{x+80}" stroke="#c42a22" stroke-width="9" stroke-linecap="round"/>')
    o.append(f'<path d="M{x-46} 1380 q20 -18 40 -20" fill="none" stroke="#ff8a7a" stroke-width="6" stroke-linecap="round" opacity="0.7"/>')
    # slot
    o.append(f'<rect x="{x-44}" y="{SLOT[1]-9}" width="88" height="18" rx="6" fill="#1a1020" stroke="{OL}" stroke-width="4"/>')
    # flap
    fa = 0.0
    if T_MAIL - 0.08 <= t < T_MAIL + 0.35:
        fa = 70 * math.sin(math.pi * seg(t, T_MAIL - 0.08, T_MAIL + 0.35))
    if T_POKE <= t < T_POKE + 1.05:
        fa = 60 * math.sin(math.pi * seg(t, T_POKE, T_POKE + 1.05)) ** 0.5
    o.append(f'<g transform="translate(0 {SLOT[1]-12}) " ><g transform="translate({x} 0) scale(1 {math.cos(math.radians(fa)):.3f})">'
             f'<rect x="-50" y="0" width="100" height="16" rx="5" fill="#b02620" stroke="{OL}" stroke-width="4"/></g></g>')
    # envelope plate
    o.append(f'<rect x="{x-44}" y="1510" width="88" height="62" rx="8" fill="#f6f1e6" stroke="{OL}" stroke-width="4"/>')
    o.append(envelope_icon(x, 1541, 0.9))
    o.append(f'<path d="M{x+46} 1440 V{FLOOR-60}" stroke="#a81f1a" stroke-width="10" opacity="0.6"/>')
    o.append('</g>')
    return "".join(o)


def poke_svg(t):
    """the cord end pokes out of the mail slot, wags, and pulls back in."""
    if not (T_POKE + 0.1 <= t < T_POKE + 1.0):
        return ""
    k = seg(t, T_POKE + 0.1, T_POKE + 1.0)
    out = math.sin(math.pi * k) ** 0.6
    L = 120 * out
    ang = -90 + 35 * math.sin((t - T_POKE) * 16)
    x0, y0 = SLOT[0] - 10, SLOT[1] - 4
    x1, y1 = x0 + L * math.cos(math.radians(ang)), y0 + L * math.sin(math.radians(ang))
    if L < 6:
        return ""
    return (coil_svg((x0, y0), (x1, y1), loops=5, amp=11, phase=t * 30) +
            f'<rect x="{x1-7:.1f}" y="{y1-7:.1f}" width="14" height="14" rx="3" fill="#9aa3ad" stroke="{OL}" stroke-width="3"/>')


def desk_back():
    o = []
    # legs
    for lx, fx in ((DX0 + 40, DX0 + 20), (DX1 - 40, DX1 - 20)):
        o.append(f'<path d="M{lx} {D_FRONT+10} L{fx} {FLOOR-6}" stroke="{OL}" stroke-width="22" stroke-linecap="round"/>'
                 f'<path d="M{lx} {D_FRONT+10} L{fx} {FLOOR-6}" stroke="#8a92a2" stroke-width="12" stroke-linecap="round"/>')
    o.append(f'<path d="M{DX0+34} {FLOOR-70} H{DX1-34}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/><path d="M{DX0+34} {FLOOR-70} H{DX1-34}" stroke="#a7aebb" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{DX0+20}" cy="{FLOOR-4}" rx="28" ry="7" fill="{OL}"/><ellipse cx="{DX1-20}" cy="{FLOOR-4}" rx="28" ry="7" fill="{OL}"/>')
    # top surface + front edge
    o.append(f'<path d="M{DX0+22} {D_BACK} L{DX1-22} {D_BACK} L{DX1} {D_FRONT} L{DX0} {D_FRONT}Z" fill="#c9905a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M{DX0+40} {D_BACK+10} L{DX1-60} {D_BACK+10}" stroke="#e0ac78" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')
    o.append(f'<rect x="{DX0}" y="{D_FRONT}" width="{DX1-DX0}" height="20" fill="#9a6a3e" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    return "".join(o)


def base_svg(t):
    x, y = BASE
    popped = t >= T_CLICK
    btn_y = 3 if T_CLICK - 0.06 <= t < T_CLICK + 0.12 else 0
    o = [f'<ellipse cx="{x}" cy="{y+4}" rx="30" ry="9" fill="#1a1028" opacity="0.25"/>',
         f'<path d="M{x-26} {y+4} Q {x-26} {y-22} {x} {y-24} Q {x+26} {y-22} {x+26} {y+4}Z" fill="#cfd6de" stroke="{OL}" stroke-width="4"/>',
         f'<path d="M{x-16} {y-10} q6 -8 14 -9" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>',
         f'<rect x="{x-9}" y="{y-34+btn_y}" width="18" height="12" rx="4" fill="#e8302a" stroke="{OL}" stroke-width="3"/>']
    if not popped:
        o.append(f'<circle cx="{x+20}" cy="{y-10}" r="7" fill="#9aa3ad" stroke="{OL}" stroke-width="3"/>')
    else:
        o.append(f'<circle cx="{x+20}" cy="{y-10}" r="5" fill="#2b2a33" stroke="{OL}" stroke-width="2"/>')
    return "".join(o)


def world_back(t):
    o = []
    o.append(f'<rect x="-500" y="300" width="2300" height="{FLOOR-300}" fill="url(#wall98)"/>')
    # ceiling trim + hanging lamps (above the action)
    o.append(f'<rect x="-500" y="820" width="2300" height="34" fill="#f6f1e6" stroke="{OL}" stroke-width="5"/>')
    for lx in (250, 830):
        o.append(f'<path d="M{lx} 854 V960" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{lx-46} 1010 Q {lx-40} 958 {lx} 956 Q {lx+40} 958 {lx+46} 1010Z" fill="#2f8a78" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{lx}" cy="1012" rx="20" ry="8" fill="#fff6c8"/>')
    # wainscot
    o.append(f'<rect x="-500" y="1462" width="2300" height="{FLOOR-1462}" fill="#5f8fb0"/>')
    for k in range(-5, 22):
        xx = k * 96
        o.append(f'<path d="M{xx} 1478 V{FLOOR-50}" stroke="#4f7d9e" stroke-width="5"/>')
    o.append(f'<rect x="-500" y="1452" width="2300" height="18" fill="#f6f1e6" stroke="{OL}" stroke-width="5"/>')
    # posters
    o.append(f'<rect x="150" y="1176" width="150" height="196" rx="10" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="162" y="1188" width="126" height="120" rx="6" fill="#ffe08a"/>' + envelope_icon(225, 1248, 1.1) +
             f'<rect x="176" y="1324" width="98" height="12" rx="6" fill="#d8342c"/><rect x="196" y="1346" width="58" height="10" rx="5" fill="#5f8fb0"/>')
    o.append(f'<rect x="872" y="1170" width="150" height="196" rx="10" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="884" y="1182" width="126" height="120" rx="6" fill="#bfe3ff"/>' + plane_icon(955, 1222, 0.7) + parcel_icon(925, 1272, 0.7) +
             f'<path d="M918 1232 q-16 16 -4 34" fill="none" stroke="#ffffff" stroke-width="5" stroke-dasharray="8 7"/>'
             f'<rect x="898" y="1318" width="98" height="12" rx="6" fill="#d8342c"/><rect x="918" y="1340" width="58" height="10" rx="5" fill="#5f8fb0"/>')
    o.append(window_svg(t))
    o.append(clock_svg(t))
    # queue stanchion far right (behind the mail box)
    o.append(f'<rect x="1380" y="1470" width="16" height="{FLOOR-1480}" fill="#c9a23a" stroke="{OL}" stroke-width="4"/><circle cx="1388" cy="1466" r="14" fill="#e8c04a" stroke="{OL}" stroke-width="4"/>'
             f'<ellipse cx="1388" cy="{FLOOR-4}" rx="34" ry="8" fill="#c9a23a" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M1388 1476 Q 1460 1530 1540 1476" fill="none" stroke="{OL}" stroke-width="16"/><path d="M1388 1476 Q 1460 1530 1540 1476" fill="none" stroke="#c0283a" stroke-width="9"/>')
    # baseboard + tiled floor
    o.append(f'<rect x="-500" y="{FLOOR-40}" width="2300" height="40" fill="#f6f1e6" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-500" y="{FLOOR}" width="2300" height="36" fill="#e9dcc4" stroke="{OL}" stroke-width="5"/>')
    for k in range(-6, 24):
        x = k * 90
        col = "#d8c8aa" if k % 2 else "#efe4d0"
        o.append(f'<path d="M{x} {FLOOR+3} L{x+90} {FLOOR+3} L{x+80} {FLOOR+33} L{x-10} {FLOOR+33}Z" fill="{col}"/>')
        o.append(f'<path d="M{x} {FLOOR+3} L{x-10} {FLOOR+33}" stroke="#b8a888" stroke-width="3"/>')
    o.append(f'<rect x="-500" y="{FLOOR+36}" width="2300" height="70" fill="#9ea3ad" stroke="{OL}" stroke-width="5"/>')
    for k in range(-4, 14):
        o.append(f'<path d="M{k*160+30} {FLOOR+46} l30 50" stroke="#868b96" stroke-width="4"/>')
    o.append(f'<rect x="-500" y="{FLOOR+106}" width="2300" height="600" fill="url(#dirt2)"/>')
    o.append(f'<path d="M-500 {FLOOR+190} H1800" stroke="{OL}" stroke-width="30"/><path d="M-500 {FLOOR+190} H1800" stroke="#e0a830" stroke-width="18"/>'
             f'<path d="M-500 {FLOOR+185} H1800" stroke="#ffd36a" stroke-width="4"/>')
    for x in (180, 720, 1260):
        o.append(f'<rect x="{x}" y="{FLOOR+172}" width="22" height="36" rx="4" fill="#8b96a4" stroke="{OL}" stroke-width="4"/>')
    rnd = random.Random(98)
    for k in range(30):
        x = -150 + k * 60 + rnd.uniform(-15, 15)
        y = FLOOR + 230 + rnd.uniform(0, 120)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(8,18):.0f}" ry="{rnd.uniform(5,10):.0f}" fill="#6a4228" opacity="0.8"/>')
    # a worm
    o.append(f'<path d="M560 {FLOOR+290} q14 -14 28 0 t28 0 t28 0" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M560 {FLOOR+290} q14 -14 28 0 t28 0 t28 0" fill="none" stroke="#ff9aa8" stroke-width="9" stroke-linecap="round"/>'
             f'<circle cx="646" cy="{FLOOR+287}" r="2.5" fill="{OL}"/>')
    return "".join(o)


def whip_mark(g, t):
    if t < T_WHIP:
        return ""
    op = 0.9 * (1 - 0.5 * seg(t, 13.5, DUR))
    x, y = g["x"], g["y"]
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({g["rot"]:.1f})" opacity="{op:.2f}">'
            f'<path d="M-118 -4 q40 14 70 -4 q30 -16 58 4" fill="none" stroke="#ff5a7a" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M-112 -6 q40 12 66 -4" fill="none" stroke="#ffb0c0" stroke-width="4" stroke-linecap="round"/></g>')


# ---------------------------------------------------------------- camera
CAM = [(0.0, (540, 1465, 1.52)), (1.2, (545, 1465, 1.50)), (T_YANK + 0.1, (560, 1465, 1.48)), (2.6, (575, 1465, 1.50)),
       (T_REL, (590, 1465, 1.52)), (T_CATCH, (560, 1465, 1.48)), (4.9, (590, 1465, 1.46)), (T_SPLAT, (640, 1450, 1.54)),
       (T_FLICK + 0.1, (620, 1455, 1.50)), (T_NLAND + 0.2, (560, 1465, 1.44)), (T_WALK1, (690, 1470, 1.36)),
       (T_CLICK, (690, 1470, 1.36)), (T_WHIP + 0.05, (740, 1465, 1.40)), (T_MAIL, (860, 1470, 1.46)), (T_CLOCK - 0.1, (850, 1470, 1.46)),
       (T_SHUT, (700, 1455, 1.34)), (T_POKE - 0.2, (730, 1460, 1.32)), (T_POKE + 0.4, (800, 1465, 1.33)), (T_SIGH + 0.2, (770, 1465, 1.30)), (DUR, (770, 1465, 1.31))]
SHAKES = [(T_SLAP, 4, 0.15), (T_YANK, 5, 0.2), (T_BONK, 9, 0.25), (T_SPLAT, 10, 0.3), (T_NLAND, 7, 0.25), (T_NHOP1, 3, 0.15),
          (T_WHIP, 12, 0.3), (T_MAIL, 6, 0.25), (T_SHUT1, 16, 0.4)]


def camera(t):
    c = kv(t, CAM)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return c[0] + amp * math.sin(t * 93), c[1] + amp * math.cos(t * 79), c[2]


def scribble_fx(x, y, t):
    o = []
    for j in range(2):
        q = (t * 2.2 + j / 2) % 1
        o.append(f'<path d="M{x+18+10*q:.1f} {y-20-20*q:.1f} l10 -6" stroke="{OL}" stroke-width="4" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    return "".join(o)


def hum_notes(x, y, t):
    o = []
    for j in range(2):
        q = ((t - T_WRITE3) * 0.8 + j / 2) % 1
        xx = x + 40 * q + 20 * math.sin(q * 6)
        yy = y - 90 * q
        o.append(f'<g transform="translate({xx:.1f} {yy:.1f}) scale({0.8+0.4*q:.2f})" opacity="{(1-q)*0.9:.2f}">'
                 f'<ellipse cx="0" cy="0" rx="11" ry="8" fill="{OL}" transform="rotate(-20)"/><path d="M9 -2 V-34 q10 4 14 14" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round"/></g>')
    return "".join(o)


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cxx, cyy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    tip, a = pen_pose(t)
    L = [world_back(t)]
    # shadows
    if not n["desk"]:
        L.append(shadow(n["x"], FLOOR - 2, 110 * (1 - 0.3 * cl((N_FL - n["y"]) / 300)), 1.0))
    L.append(shadow(g["x"], FLOOR - 2, 130 * (1 - 0.3 * cl((G_FL - g["y"]) / 300)), 1.0))
    L.append(desk_back())
    L.append(forms_layer(t))
    pen_in_box = t >= T_MAIL - 0.02
    if pen_in_box:
        L.append(pen_svg(tip, a))
    L.append(mailbox_svg(t))
    L.append(poke_svg(t))
    L.append(base_svg(t))
    # characters
    gsv = arms_only(g["x"], g["y"], GR * min(g["sx"], g["sy"]), g["hands"], "#7a4ccc", 13) + draw_g7(ctx, g, t) + whip_mark(g, t)
    nsv = arms_only(n["x"], n["y"], NR * min(n["sx"], n["sy"]), n["hands"], "#f0a21c", 10) + draw_n7(ctx, n, t)
    L.append(nsv)
    L.append(gsv)
    L.append(held_form_layer(t, g))
    L.append(cord_layer(t))
    if not pen_in_box:
        L.append(pen_svg(tip, a))
    L.append(g_hands(g))
    L.append(n_hands(n))

    # ---------------- fx
    FX = []
    if T_SLAP <= t < T_SLAP + 0.3:
        FX.append(impact(BASE[0] + 60, 1530, seg(t, T_SLAP, T_SLAP + 0.3)))
    if 0.35 <= t < T_YANK:
        FX.append(bolt(n["x"] + 50, 1560, g["x"] - 60, 1560, ((t - 0.35) * 2.5) % 1 * 0.9, t))
    if T_YANK <= t < T_YANK + 0.3:
        FX.append(speed_lines(690, 1520, 0, 0.8))
    if T_YANK + 0.3 <= t < T_REL:
        FX.append(scribble_fx(tip[0], tip[1], t))
    if 1.75 <= t < 2.2:
        FX.append(stars_ring(n["x"], n["y"] - 110, t, 55))
    if T_IDEA <= t < T_IDEA + 0.6:
        FX.append(symbol(n["x"] + 10, n["y"] - 150, "!", seg(t, T_IDEA, T_IDEA + 0.6)))
    if T_REL <= t < T_REL + 0.25:
        FX.append(burst_lines(500, 1612, seg(t, T_REL, T_REL + 0.25), 20, 80, 8))
    if T_BONK <= t < T_BONK + 0.3:
        FX.append(impact(716, 1478, seg(t, T_BONK, T_BONK + 0.3)))
    if T_BONK + 0.2 <= t < 4.2:
        FX.append(stars_ring(g["x"], g["y"] - 140, t, 70))
    if T_CATCH + 0.12 <= t < T_REEL:
        FX.append(scribble_fx(tip[0], tip[1], t))
    if T_GRABC <= t < T_GRABC + 0.35:
        FX.append(symbol(g["x"] - 10, g["y"] - 170, "!", seg(t, T_GRABC - 0.1, T_GRABC + 0.5)))
    if T_REEL + 0.1 <= t < T_SPLAT:
        FX.append(speed_lines(n["x"] - 120, n["y"], 0 if t > 5.5 else -40, 0.8))
    if T_SPLAT <= t < T_SPLAT + 0.3:
        FX.append(impact(706, 1440, seg(t, T_SPLAT, T_SPLAT + 0.3), "#ffffff"))
    if T_FLICK <= t < T_FLICK + 0.25:
        FX.append(burst_lines(700, 1462, seg(t, T_FLICK, T_FLICK + 0.25), 20, 90, 8))
    if T_FLICK + 0.05 <= t < T_NLAND:
        FX.append(speed_lines(n["x"] + 110, n["y"], 180, 0.7))
    if T_NLAND <= t < T_NLAND + 0.4:
        FX.append(dust(300, FLOOR, seg(t, T_NLAND, T_NLAND + 0.4), 5, 120, "#f0e8da", "#b8a888"))
    if T_NLAND + 0.05 <= t < 7.6:
        FX.append(stars_ring(300, N_FL - 120, t, 55))
    if T_NHOP1 <= t < T_NHOP1 + 0.25:
        FX.append(dust(418, D_SURF, seg(t, T_NHOP1, T_NHOP1 + 0.3), 4, 80, "#f0e8da", "#b8a888"))
    if T_WRITE3 + 0.15 <= t < T_CLICK:
        FX.append(hum_notes(g["x"] + 40, g["y"] - 150, t))
        FX.append(scribble_fx(tip[0], tip[1], t))
    if T_GLINT <= t < T_GLINT + 0.5:
        FX.append(glint(BASE[0], BASE[1] - 34, seg(t, T_GLINT, T_GLINT + 0.5), 0.6))
    if T_CLICK <= t < T_CLICK + 0.25:
        FX.append(burst_lines(BASE[0] + 20, BASE[1] - 10, seg(t, T_CLICK, T_CLICK + 0.25), 14, 60, 8))
    if T_CLICK + 0.05 <= t < T_WHIP:
        ep = (lerp(BASE[0], G_FAR - 42, ein(seg(t, T_CLICK, T_WHIP))), lerp(BASE[1], 1562, ein(seg(t, T_CLICK, T_WHIP))))
        FX.append(speed_lines(ep[0] - 30, ep[1], 5, 0.8))
    if T_WHIP <= t < T_WHIP + 0.3:
        FX.append(impact(G_FAR - 50, 1560, seg(t, T_WHIP, T_WHIP + 0.3)))
    if T_WHIP + 0.05 <= t < T_MAIL:
        FX.append(speed_lines(tip[0] - 40, tip[1] + 20, -30, 0.6))
    if T_MAIL <= t < T_MAIL + 0.3:
        FX.append(burst_lines(SLOT[0], SLOT[1], seg(t, T_MAIL, T_MAIL + 0.3), 50, 120, 8))
    if T_MAIL + 0.05 <= t < T_MAIL + 0.6:
        FX.append(symbol(g["x"] + 10, g["y"] - 175, "?", seg(t, T_MAIL + 0.05, T_MAIL + 0.7)))
    if T_REACH + 0.3 <= t < T_CLOCK:
        FX.append(sweat(g["x"] - 60, g["y"] - 140, ((t - T_REACH) * 2.2) % 1))
    if T_CLOCK <= t < T_CLOCK + 0.5:
        for k in range(2):
            FX.append(f'<g transform="translate({CLOCK[0]+(-1)**k*84:.0f} {CLOCK[1]-20})" opacity="{1-seg(t, T_CLOCK, T_CLOCK+0.5):.2f}">'
                      f'<path d="M0 -20 q{(-1)**k*16} 20 0 40 M{(-1)**k*12} -30 q{(-1)**k*22} 30 0 60" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round"/></g>')
    if T_SHUT1 <= t < T_SHUT1 + 0.45:
        FX.append(dust((WIN[0] + WIN[1]) / 2, WIN[3], seg(t, T_SHUT1, T_SHUT1 + 0.45), 7, 200, "#ffffff", "#aab0bc"))
    if T_SHUT1 <= t < T_SHUT1 + 0.6:
        FX.append(symbol(n["x"] + 6, n["y"] - 150, "!", seg(t, T_SHUT1, T_SHUT1 + 0.6)))
    if T_SIGH <= t < T_SIGH + 0.6:
        FX.append(puff_lines(g["x"] - 40, g["y"] + 60, seg(t, T_SIGH, T_SIGH + 0.6), 160))
        FX.append(puff_lines(n["x"] + 30, n["y"] + 24, seg(t, T_SIGH, T_SIGH + 0.6), 20))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#cfe3ec"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "The only pen is", "ON A CHAIN!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.5, 1.3)
    sfx(T_SLAP, "slap", 0.9, 1.0); sfx(T_SLAP + 0.03, "slap", 0.7, 1.35)
    sfx(T_SLAP + 0.05, "coil_boing", 0.5, 1.2)
    sfx(0.4, "strain", 0.6, 0.9); sfx(0.55, "grumble", 0.5, 0.9); sfx(0.7, "strain", 0.5, 1.6)
    sfx(0.9, "coil_boing", 0.35, 1.0); sfx(1.1, "rub_squeak", 0.3, 1.2)
    sfx(T_YANK, "whoosh", 0.7, 1.0); sfx(T_YANK + 0.02, "coil_boing", 0.6, 0.9); sfx(T_YANK + 0.05, "yelp", 0.5, 1.8)
    sfx(1.72, "thud", 0.6, 1.4); sfx(1.8, "whirr", 0.3, 1.6)
    sfx(T_YANK + 0.32, "scribble", 0.7, 0.95); sfx(T_YANK + 1.3, "scribble", 0.5, 1.05)
    sfx(2.0, "mumble", 0.35, 0.6)
    sfx(T_IDEA, "pop", 0.6, 1.3)
    sfx(2.78, "sneak", 0.4, 1.2)
    sfx(T_PINCH, "stretch", 0.6, 1.1); sfx(T_PINCH + 0.1, "creak", 0.3, 1.5)
    sfx(T_REL, "twang", 0.9, 1.1); sfx(T_REL, "coil_boing", 0.7, 1.0); sfx(T_REL + 0.02, "paper_slide", 0.4, 1.4)
    sfx(T_BONK, "bonk", 0.9, 1.1); sfx(T_BONK + 0.03, "yelp", 0.6, 0.8)
    sfx(T_BONK + 0.15, "whoosh", 0.4, 1.4)
    sfx(T_CATCH, "glove_catch", 0.5, 1.3); sfx(T_CATCH + 0.05, "giggle" if False else "laugh", 0.3, 1.9)
    sfx(T_CATCH + 0.14, "scribble", 0.6, 1.15); sfx(T_CATCH + 1.2, "scribble", 0.45, 1.2)
    sfx(4.3, "grumble", 0.6, 0.8)
    sfx(T_GRABC, "pop", 0.45, 0.9); sfx(T_GRABC + 0.02, "rub_squeak", 0.4, 0.9)
    sfx(T_REEL, "roller", 0.6, 1.3); sfx(T_REEL + 0.3, "coil_boing", 0.45, 0.8); sfx(T_REEL + 0.5, "roller", 0.5, 1.5)
    sfx(T_REEL + 0.1, "yelp", 0.5, 1.9)
    sfx(5.5, "squeak_slide", 0.7, 1.0)
    sfx(T_SPLAT, "splat", 0.7, 1.2); sfx(T_SPLAT, "squish", 0.6, 1.0)
    sfx(T_TAKE, "zip", 0.5, 1.4)
    sfx(T_FLICK, "flick", 0.8, 1.0); sfx(T_FLICK + 0.03, "whoosh", 0.6, 1.2); sfx(T_FLICK + 0.1, "fall_whistle", 0.35, 1.7)
    sfx(T_NLAND, "thud", 0.7, 1.4); sfx(T_NLAND + 0.1, "whirr", 0.3, 1.7)
    sfx(T_FORM, "paper_slide", 0.5, 1.0)
    for k in range(4):
        sfx(T_WALK0 + 0.15 + k * 0.3, "footstep", 0.35, 0.9)
        sfx(T_WALK0 + 0.2 + k * 0.3, "coil_boing", 0.22, 0.8 + 0.1 * k)
    sfx(7.6, "laugh", 0.35, 0.9)
    sfx(T_NHOP0, "hop", 0.5, 1.4); sfx(T_NHOP1, "tap", 0.5, 1.1)
    sfx(T_WRITE3 + 0.1, "scribble", 0.65, 0.9); sfx(T_WRITE3 + 1.2, "scribble", 0.5, 1.0)
    sfx(T_WRITE3 + 0.2, "mumble", 0.35, 0.7)
    sfx(T_GLINT, "shine", 0.5, 1.3)
    sfx(9.25, "sneak", 0.4, 1.0)
    sfx(T_CLICK, "click", 0.9, 1.0); sfx(T_CLICK + 0.01, "pop", 0.6, 1.5)
    sfx(T_CLICK + 0.0, "coil_whip", 0.9, 1.0)
    sfx(T_WHIP, "towel_whip", 0.9, 1.1); sfx(T_WHIP + 0.02, "slap", 0.7, 0.8); sfx(T_WHIP + 0.05, "yelp", 0.7, 0.75)
    sfx(T_WHIP + 0.1, "coil_boing", 0.7, 1.2); sfx(T_WHIP + 0.4, "coil_boing", 0.5, 1.4)
    sfx(T_WHIP + 0.2, "paper_slide", 0.35, 0.8)
    sfx(T_MAIL - 0.02, "mail_flap", 0.9, 1.0); sfx(T_MAIL + 0.05, "clank", 0.4, 1.2)
    sfx(T_MAIL + 0.15, "gasp", 0.5, 0.9); sfx(T_MAIL + 0.2, "gasp", 0.4, 1.7)
    sfx(T_REACH + 0.25, "strain", 0.6, 0.9); sfx(T_REACH + 0.4, "clank", 0.3, 1.5); sfx(T_REACH + 0.6, "tap", 0.3, 1.3)
    sfx(T_REACH + 0.75, "grumble", 0.5, 1.0)
    for k in range(int(T_CLOCK) - 1):
        if k + 0.0 < T_CLOCK - 0.3:
            sfx(0.05 + k * 1.0, "tick", 0.12, 1.0)
    sfx(T_CLOCK, "clock_dong", 0.9, 1.2); sfx(T_CLOCK + 0.02, "ding", 0.5, 1.0)
    sfx(T_SHUT, "roll_shutter", 0.95, 1.0); sfx(T_SHUT1, "metal_crash", 0.4, 1.2)
    sfx(T_SHUT1 + 0.05, "yelp", 0.5, 0.8); sfx(T_SHUT1 + 0.07, "yelp", 0.4, 1.9)
    sfx(T_SHUT1 + 0.5, "lock_click", 0.6, 0.9)
    sfx(13.6, "cricket", 0.25, 1.0)
    sfx(T_POKE, "mail_flap", 0.6, 1.2); sfx(T_POKE + 0.3, "coil_boing", 0.7, 1.5); sfx(T_POKE + 0.95, "clack", 0.6, 1.0)
    sfx(T_SIGH, "sigh", 0.7, 0.8); sfx(T_SIGH + 0.05, "sigh", 0.5, 1.6)
