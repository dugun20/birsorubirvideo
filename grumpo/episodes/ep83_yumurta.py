"""Grumpo & Nibbo — Episode 83: 1 egg, 2 breakfasts (farm barn, morning, 60 fps).

The hen gets up and reveals ONE egg. Grumpo has a frying pan, Nibbo has an egg cup. 1 thing, 2 people.
Structure S (new): fragile prize — every scuffle cracks the egg a little more (CRACKS counter 0 -> 3).
Ending: unexpected twist — the egg hatches and the chick decides Grumpo is its mom.
  0. Hen flaps off the nest. Grumpo scoops the egg onto his pan; Nibbo belly-flops into the empty nest.
  1. Grumpo raises the egg to crack it on the pan rim - Nibbo leaps off the crate and snatches it mid-swing:
     Grumpo's fist hits the empty pan: BONG.
  2. Nibbo gloats with the egg in his egg cup; Grumpo flicks the cup - the egg spins up and lands on
     Grumpo's head: CRACK 1. Both freeze.
  3. Grumpo tiptoes away cradling it. The angry hen swoops down and pecks him - he leaps, the egg
     ricochets off the hanging lantern: CRACK 2 - right into Nibbo's egg cup.
  4. Tug of war over the cup, the egg pops out, both lunge: heads collide with the egg squeezed between
     their foreheads: CRACK 3. It drops into Grumpo's pan, Nibbo slams the cup over it. Glare.
  5. The egg rattles by itself... cracks spread... POP! A chick. It sees Grumpo first: hearts, nuzzles his
     cheek. He tries to hand it to Nibbo (nope!), the chick hops onto his head. Sigh... tiny smile.
Hook: "1 egg, 2 breakfasts:" / "WHO EATS IT?"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 22.2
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


# ================================================================ EPISODE 83
FLOOR = 1800.0
GY = FLOOR - GR
NY = FLOOR - NR
CRATE_X, CRATE_TOP = 760.0, 1640.0
NEST_EGG = (760.0, 1612.0)
LANT_X, LANT_TOP, LANT_BOT = 612.0, 1338.0, 1418.0
HEN_BALE = (1010.0, 1536.0)
HEN_NEST = (760.0, 1592.0)
ER_X, ER_Y = 24.0, 31.0          # egg radii

# ---------------------------------------------------------------- timeline
T_HEN_UP, T_HEN_LAND = 0.22, 0.78
T_DASH, T_SCOOP, T_FLOP = 0.5, 0.88, 1.0
T_TAKE0, T_TAKE1 = 1.45, 1.75
T_RAISE1, T_WIND1 = 2.25, 2.62
T_NUP0, T_NUP1, T_NSEE = 1.55, 1.95, 2.05
T_CROUCH, T_NJUMP, T_SNATCH, T_NLAND = 2.3, 2.5, 3.0, 3.25
T_DOWN0, T_BONG = 2.93, 3.1
T_INCUP0, T_INCUP1 = 3.35, 3.6
T_FLICK0, T_FLICK = 3.95, 4.2
T_HEAD = 5.2
T_LIFT0, T_LIFT1 = 6.05, 6.7
T_TIP0, T_TIP1 = 6.7, 7.9
T_HEN_MAD, T_SWOOP, T_PECK, T_HEN_BACK = 7.35, 7.7, 8.0, 8.65
T_LANT, T_CATCH = 8.33, 8.85
T_VHOP0, T_VHOP1 = 9.0, 9.4
T_GRAB, T_TUG0, T_TUG1 = 9.7, 9.8, 10.5
T_POPUP, T_BONK = 10.5, 11.2
T_APART0, T_APART1 = 11.9, 12.3
T_PAN, T_SLAM = 12.45, 12.58
T_RATTLE0, T_LIFTCUP0, T_LIFTCUP1 = 13.1, 13.6, 13.85
CR4, CR5, CR6 = 13.95, 14.18, 14.38
T_HATCH = 14.55
T_CAP = 15.0
T_LOOKG, T_HEART = 15.05, 15.3
T_CHOP0, T_CHEEK = 15.55, 15.8
T_PICK0, T_PICK1 = 16.5, 17.0
T_NOPE0, T_NOPE1 = 16.95, 17.5
T_HOP2, T_HEAD2 = 17.5, 17.9
T_SIGH, T_SOFT = 18.1, 18.65
DUR = 19.9

EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#2a1408" stop-opacity="0"/><stop offset="1" stop-color="#2a1408" stop-opacity="0.38"/></radialGradient>'
    '<linearGradient id="plank" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9c4a2e"/><stop offset="1" stop-color="#b65a36"/></linearGradient>'
    '<linearGradient id="barnfloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9a15e"/><stop offset="1" stop-color="#a97f45"/></linearGradient>'
    '<linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4d2e"/><stop offset="1" stop-color="#5e3a22"/></linearGradient>'
    '<radialGradient id="sunbeam" cx="0.5" cy="0" r="1"><stop offset="0" stop-color="#fff3c0" stop-opacity="0.45"/><stop offset="1" stop-color="#fff3c0" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="lglow"><stop offset="0" stop-color="#ffd27a" stop-opacity="0.6"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="eggG" cx="0.38" cy="0.32" r="0.8"><stop offset="0" stop-color="#ffffff"/><stop offset="0.7" stop-color="#fbf1df"/><stop offset="1" stop-color="#ead3ae"/></radialGradient>'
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


def rot_pt(px, py, cx, cy, ang):
    a = math.radians(ang)
    dx, dy = px - cx, py - cy
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


# ---------------------------------------------------------------- barn
def hay_bale(x, y, w, h):
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#e2b552" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x+6}" y="{y+h-26}" width="{w-12}" height="20" rx="8" fill="#c99638"/>',
         f'<rect x="{x+10}" y="{y+8}" width="{w-20}" height="14" rx="7" fill="#f3d27a" opacity="0.8"/>']
    r = random.Random(int(x * 7 + y))
    for k in range(int(w / 16)):
        xx = x + 10 + k * 16 + r.uniform(-4, 4)
        o.append(f'<path d="M{xx:.0f} {y+26+r.uniform(0,10):.0f} q{r.uniform(-6,6):.0f} {h*0.25:.0f} {r.uniform(-4,4):.0f} {h*0.5:.0f}" stroke="#b5832e" stroke-width="3" fill="none" stroke-linecap="round"/>')
    for bx in (x + w * 0.28, x + w * 0.72):
        o.append(f'<rect x="{bx-6:.0f}" y="{y-2}" width="12" height="{h+4}" fill="#9a3a2a" stroke="{OL}" stroke-width="3"/>')
    # stray straws on top
    for k in range(5):
        xx = x + 20 + k * (w - 40) / 4
        o.append(f'<path d="M{xx:.0f} {y+4} l{r.uniform(-14,14):.0f} {-r.uniform(10,22):.0f}" stroke="#e2b552" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M{xx:.0f} {y+4} l{r.uniform(-14,14):.0f} {-r.uniform(10,22):.0f}" stroke="{OL}" stroke-width="1.5" stroke-linecap="round" opacity="0.5"/>')
    return "".join(o)


def barn(t):
    o = []
    # far outside seen through the big window + the open hatch
    o.append('<rect x="-600" y="700" width="2500" height="1110" fill="url(#plank)"/>')
    # vertical planks
    for k, x in enumerate(range(-600, 1900, 86)):
        sh = "#8a3f26" if k % 2 else "#a54e30"
        o.append(f'<rect x="{x}" y="700" width="86" height="1110" fill="{sh}" opacity="0.55"/>'
                 f'<path d="M{x} 700 V1800" stroke="#5e2616" stroke-width="5"/>')
        for ny in (900 + (k % 3) * 60, 1480 + (k % 2) * 90):
            o.append(f'<circle cx="{x+14}" cy="{ny}" r="4" fill="#5e2616"/><circle cx="{x+72}" cy="{ny}" r="4" fill="#5e2616"/>')
        if k % 4 == 1:
            o.append(f'<ellipse cx="{x+44}" cy="{1180 + (k*37)%300}" rx="8" ry="14" fill="#7a331f" opacity="0.7"/>')
    # window (morning sky, hills)
    wx0, wy0, wx1, wy1 = 170, 1090, 470, 1390
    o.append(f'<rect x="{wx0-20}" y="{wy0-20}" width="{wx1-wx0+40}" height="{wy1-wy0+40}" fill="#f4ead8" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<clipPath id="winc"><rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}"/></clipPath>')
    o.append(f'<g clip-path="url(#winc)"><rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="#9ad3f5"/>'
             f'<rect x="{wx0}" y="{wy0+150}" width="{wx1-wx0}" height="150" fill="#cdeeff" opacity="0.8"/>'
             '<circle cx="390" cy="1170" r="60" fill="url(#sunglow)"/><circle cx="390" cy="1170" r="26" fill="#fff8cc"/>'
             '<path d="M150 1330 Q 250 1250 340 1300 Q 420 1240 500 1290 V1400 H150Z" fill="#8ccc7f"/>'
             '<path d="M150 1360 Q 260 1320 360 1350 Q 430 1330 500 1345 V1400 H150Z" fill="#6fb85f"/>'
             f'<g transform="translate({220 + 18*math.sin(t*0.4):.1f} 1150)"><circle r="20" fill="#fff"/><circle cx="24" cy="4" r="16" fill="#fff"/><circle cx="-22" cy="6" r="14" fill="#fff"/></g>'
             '<path d="M300 1318 v-30 m-10 8 l10 -12 l10 12" stroke="#5a3a20" stroke-width="4" fill="none"/></g>')
    o.append(f'<path d="M{wx0} {wy0} L{wx1} {wy1} M{wx1} {wy0} L{wx0} {wy1}" stroke="#f4ead8" stroke-width="14" opacity="0"/>')
    o.append(f'<path d="M{(wx0+wx1)/2} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2} H{wx1}" stroke="#f4ead8" stroke-width="12"/>')
    o.append(f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="none" stroke="{OL}" stroke-width="5"/>')
    # sun beam from window
    o.append('<path d="M180 1390 L470 1390 L700 1800 L300 1800Z" fill="#fff3c0" opacity="0.10"/>')
    # wall beam with hanging horseshoe + rope coil
    o.append('<rect x="-600" y="1480" width="2500" height="34" fill="#6e3420" stroke="#221c2e" stroke-width="6"/>'
             '<rect x="-600" y="1486" width="2500" height="8" fill="#8c4a2c"/>')
    o.append('<g transform="translate(860 1462)"><path d="M-22 0 Q -24 -40 0 -42 Q 24 -40 22 0" fill="none" stroke="#221c2e" stroke-width="16" stroke-linecap="round"/>'
             '<path d="M-22 0 Q -24 -40 0 -42 Q 24 -40 22 0" fill="none" stroke="#9aa4b4" stroke-width="8" stroke-linecap="round"/></g>')
    o.append('<g transform="translate(160 1460)"><ellipse rx="38" ry="22" fill="none" stroke="#221c2e" stroke-width="14"/><ellipse rx="38" ry="22" fill="none" stroke="#d4b06a" stroke-width="7"/>'
             '<ellipse rx="26" ry="14" fill="none" stroke="#221c2e" stroke-width="12"/><ellipse rx="26" ry="14" fill="none" stroke="#d4b06a" stroke-width="6"/></g>')
    # floor (straw-covered packed earth) + cutaway soil
    o.append(f'<rect x="-600" y="{FLOOR-8}" width="2500" height="110" fill="url(#barnfloor)" stroke="{OL}" stroke-width="6"/>')
    r = random.Random(4)
    for k in range(90):
        x = -300 + k * 22 + r.uniform(-8, 8)
        y = FLOOR + 6 + r.uniform(0, 80)
        a = r.uniform(-40, 40)
        o.append(f'<path d="M{x:.0f} {y:.0f} l{18*math.cos(math.radians(a)):.0f} {6*math.sin(math.radians(a)):.0f}" stroke="#e8c46a" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<rect x="-600" y="{FLOOR+102}" width="2500" height="700" fill="url(#soil)" stroke="{OL}" stroke-width="6"/>')
    for k in range(40):
        x = -300 + k * 50 + r.uniform(-20, 20)
        y = FLOOR + 150 + r.uniform(0, 450)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r.uniform(7,15):.0f}" ry="{r.uniform(4,8):.0f}" fill="#6a4027" opacity="0.7"/>')
    for (x, y, rx, ry) in [(260, 2060, 46, 28), (980, 2140, 56, 32), (620, 2250, 36, 22), (1180, 1990, 30, 18)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    # roots + worm + buried horseshoe
    o.append('<path d="M420 1905 q-20 50 10 90 q20 40 -10 80 M436 1950 q30 20 40 60" fill="none" stroke="#4e2e1a" stroke-width="7" stroke-linecap="round"/>')
    wv = 6 * math.sin(t * 3)
    o.append(f'<path d="M760 {2030+wv:.1f} q20 -18 40 0 t40 0 t40 0" fill="none" stroke="#221c2e" stroke-width="20" stroke-linecap="round"/>'
             f'<path d="M760 {2030+wv:.1f} q20 -18 40 0 t40 0 t40 0" fill="none" stroke="#f08aa0" stroke-width="12" stroke-linecap="round"/>'
             f'<circle cx="878" cy="{2028+wv:.1f}" r="2.5" fill="#221c2e"/>')
    o.append('<g transform="translate(520 2140) rotate(160)"><path d="M-22 0 Q -24 -40 0 -42 Q 24 -40 22 0" fill="none" stroke="#221c2e" stroke-width="15" stroke-linecap="round"/>'
             '<path d="M-22 0 Q -24 -40 0 -42 Q 24 -40 22 0" fill="none" stroke="#a0623a" stroke-width="7" stroke-linecap="round"/></g>')
    # hay stack (right)
    o.append(hay_bale(880, 1690, 230, 112))
    o.append(hay_bale(1110, 1690, 230, 112))
    o.append(hay_bale(920, 1580, 200, 112))
    # milk can (far left)
    o.append('<g transform="translate(110 1800)"><path d="M-40 0 V-120 Q -40 -140 -22 -146 V-170 H22 V-146 Q 40 -140 40 -120 V0Z" fill="#cfd6de" stroke="#221c2e" stroke-width="6" stroke-linejoin="round"/>'
             '<rect x="-30" y="-182" width="60" height="16" rx="6" fill="#aab4c0" stroke="#221c2e" stroke-width="5"/>'
             '<path d="M-40 -60 H40 M-40 -100 H40" stroke="#9aa4b4" stroke-width="6"/><path d="M-28 -130 V-20" stroke="#ffffff" stroke-width="7" opacity="0.5"/></g>')
    # straw tufts at floor line
    for x in (230, 380, 560, 840, 1180):
        o.append(f'<path d="M{x-14} {FLOOR} l6 -20 l4 16 l6 -24 l5 22 l7 -16 l2 22z" fill="#e2b552" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>')
    return "".join(o)


def crate():
    x0, x1 = CRATE_X - 78, CRATE_X + 78
    o = [shadow(CRATE_X, FLOOR + 4, 110),
         f'<rect x="{x0}" y="{CRATE_TOP}" width="{x1-x0}" height="{FLOOR-CRATE_TOP}" fill="#c48a52" stroke="{OL}" stroke-width="6"/>']
    for k in range(1, 4):
        yy = CRATE_TOP + k * (FLOOR - CRATE_TOP) / 4
        o.append(f'<path d="M{x0} {yy:.0f} H{x1}" stroke="#8a5a30" stroke-width="5"/>')
    o.append(f'<path d="M{x0+8} {CRATE_TOP+8} L{x1-8} {FLOOR-8} M{x1-8} {CRATE_TOP+8} L{x0+8} {FLOOR-8}" stroke="#a06a3a" stroke-width="12"/>'
             f'<rect x="{x0}" y="{CRATE_TOP}" width="{x1-x0}" height="{FLOOR-CRATE_TOP}" fill="none" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{x0-6}" y="{CRATE_TOP-6}" width="{x1-x0+12}" height="16" rx="4" fill="#d9a066" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def nest_back():
    x, y = CRATE_X, CRATE_TOP - 4
    return (f'<ellipse cx="{x}" cy="{y-10}" rx="70" ry="20" fill="#8a5a2a" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y-12}" rx="52" ry="12" fill="#5e3a1a"/>')


def nest_front():
    x, y = CRATE_X, CRATE_TOP - 4
    o = [f'<path d="M{x-72} {y-12} Q {x-70} {y+16} {x} {y+18} Q {x+70} {y+16} {x+72} {y-12} Q {x} {y+4} {x-72} {y-12}Z" fill="#d9a44a" stroke="{OL}" stroke-width="5"/>']
    r = random.Random(9)
    for k in range(12):
        xx = x - 64 + k * 11.6
        o.append(f'<path d="M{xx:.0f} {y+4+r.uniform(-4,6):.0f} l{r.uniform(-16,16):.0f} {-r.uniform(10,24):.0f}" stroke="#e8c46a" stroke-width="4" stroke-linecap="round"/>')
    return "".join(o)


def lantern(t):
    ang = 0.0
    if t >= T_LANT:
        k = t - T_LANT
        ang = 22 * math.sin(k * 6.5) * math.exp(-k * 1.2)
    ang += 1.5 * math.sin(t * 1.3)
    top = (LANT_X, 700.0)
    o = [f'<g transform="rotate({ang:.2f} {top[0]} {top[1]})">',
         f'<path d="M{LANT_X} 700 V{LANT_TOP-18}" stroke="{OL}" stroke-width="8"/><path d="M{LANT_X} 700 V{LANT_TOP-18}" stroke="#9aa4b4" stroke-width="3" stroke-dasharray="10 6"/>',
         f'<circle cx="{LANT_X}" cy="{(LANT_TOP+LANT_BOT)/2}" r="150" fill="url(#lglow)"/>',
         f'<path d="M{LANT_X-22} {LANT_TOP-6} Q {LANT_X} {LANT_TOP-36} {LANT_X+22} {LANT_TOP-6}" fill="none" stroke="{OL}" stroke-width="6"/>',
         f'<path d="M{LANT_X-30} {LANT_TOP} h60 l-6 14 h-48z" fill="#3a4250" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>',
         f'<rect x="{LANT_X-26}" y="{LANT_TOP+14}" width="52" height="{LANT_BOT-LANT_TOP-26}" rx="8" fill="#ffe7a0" stroke="{OL}" stroke-width="5"/>',
         f'<path d="M{LANT_X} {LANT_TOP+58} q-12 -14 0 -34 q12 20 0 34z" fill="#ff9a2a" stroke="#d45a0a" stroke-width="3"/>',
         f'<path d="M{LANT_X-26} {LANT_TOP+30} h52 M{LANT_X-26} {LANT_TOP+50} h52" stroke="{OL}" stroke-width="3" opacity="0.6"/>',
         f'<path d="M{LANT_X-32} {LANT_BOT-12} h64 l-8 14 h-48z" fill="#3a4250" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>',
         '</g>']
    return "".join(o)


# ---------------------------------------------------------------- props
CRACKS = [
    "M-20 -6 l8 6 l6 -8 l8 7",
    "M4 -24 l-5 9 l7 4 l-4 9",
    "M-6 12 l9 -5 l6 8 l9 -6",
    "M-22 -16 l7 3 l2 -8",
    "M12 0 l6 6 l6 -5",
    "M-16 22 l6 -6 l6 4",
]


def egg(x, y, rot=0.0, n=0, sx=1.0, sy=1.0, glow=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">']
    if glow > 0:
        o.append(f'<ellipse rx="{ER_X*2.2:.0f}" ry="{ER_Y*2.0:.0f}" fill="#fff6c8" opacity="{0.55*glow:.2f}"/>')
    o.append(f'<path d="M0 {-ER_Y} C {ER_X*0.78:.1f} {-ER_Y} {ER_X:.1f} {-ER_Y*0.1:.1f} {ER_X:.1f} {ER_Y*0.3:.1f} C {ER_X:.1f} {ER_Y*0.82:.1f} {ER_X*0.55:.1f} {ER_Y} 0 {ER_Y} '
             f'C {-ER_X*0.55:.1f} {ER_Y} {-ER_X:.1f} {ER_Y*0.82:.1f} {-ER_X:.1f} {ER_Y*0.3:.1f} C {-ER_X:.1f} {-ER_Y*0.1:.1f} {-ER_X*0.78:.1f} {-ER_Y} 0 {-ER_Y}Z" '
             f'fill="url(#eggG)" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<ellipse cx="-8" cy="-14" rx="6" ry="9" fill="#fff" opacity="0.85" transform="rotate(-20 -8 -14)"/>')
    for k in range(min(n, len(CRACKS))):
        o.append(f'<path d="{CRACKS[k]}" fill="none" stroke="{OL}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


ZIG = " ".join(f"L{-ER_X + k*ER_X/4:.1f} {(-2 if k % 2 else 6):.1f}" for k in range(9))


def shell_bottom(x, y, rot=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<path d="M{-ER_X} 2 {ZIG} C {ER_X:.1f} {ER_Y*0.82:.1f} {ER_X*0.55:.1f} {ER_Y} 0 {ER_Y} C {-ER_X*0.55:.1f} {ER_Y} {-ER_X:.1f} {ER_Y*0.82:.1f} {-ER_X} 2Z" '
            f'fill="url(#eggG)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')


def shell_cap(x, y, rot=0.0, s=1.0):
    zz = " ".join(f"L{ER_X - k*ER_X/4:.1f} {(-2 if k % 2 else 6):.1f}" for k in range(9))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M{-ER_X} 4 C {-ER_X:.1f} {-ER_Y*0.6:.1f} {-ER_X*0.78:.1f} {-ER_Y} 0 {-ER_Y} C {ER_X*0.78:.1f} {-ER_Y} {ER_X:.1f} {-ER_Y*0.6:.1f} {ER_X} 4 {zz}Z" '
            f'fill="url(#eggG)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            '<ellipse cx="-8" cy="-16" rx="5" ry="8" fill="#fff" opacity="0.85" transform="rotate(-20 -8 -16)"/></g>')


def pan(hx, hy, ang):
    """frying pan held at the handle end (hx, hy); ang = direction from hand to bowl (deg)."""
    a = math.radians(ang)
    bx, by = hx + 112 * math.cos(a), hy + 112 * math.sin(a)
    flip = -1 if math.cos(a) < 0 else 1
    o = [f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{lerp(hx,bx,0.62):.1f}" y2="{lerp(hy,by,0.62):.1f}" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>',
         f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{lerp(hx,bx,0.62):.1f}" y2="{lerp(hy,by,0.62):.1f}" stroke="#5a3a24" stroke-width="11" stroke-linecap="round"/>',
         f'<line x1="{lerp(hx,bx,0.4):.1f}" y1="{lerp(hy,by,0.4):.1f}" x2="{lerp(hx,bx,0.66):.1f}" y2="{lerp(hy,by,0.66):.1f}" stroke="#2a2e3a" stroke-width="12" stroke-linecap="round"/>']
    tilt = ang if flip > 0 else ang - 180
    o.append(f'<g transform="translate({bx:.1f} {by:.1f}) rotate({tilt:.1f})">'
             f'<path d="M-60 -6 Q -56 24 0 26 Q 56 24 60 -6Z" fill="#2a2e3a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<ellipse cx="0" cy="-6" rx="60" ry="16" fill="#454b5c" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="0" cy="-5" rx="48" ry="10" fill="#333846"/>'
             '<path d="M-40 10 Q 0 20 40 10" fill="none" stroke="#6a7088" stroke-width="4" opacity="0.7"/></g>')
    return "".join(o), (bx, by), tilt


def pan_bowl(hx, hy, ang):
    a = math.radians(ang)
    return hx + 112 * math.cos(a), hy + 112 * math.sin(a)


def eggcup(x, y, rot=0.0):
    """egg cup held at its stem (x, y). Egg sits at (0, -50) local."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<ellipse cx="0" cy="14" rx="24" ry="8" fill="#2a7de8" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-9 12 Q -6 -2 -10 -12 H10 Q 6 -2 9 12Z" fill="#3a9af0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-30 -40 Q -30 -8 0 -8 Q 30 -8 30 -40Z" fill="#3a9af0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-40" rx="30" ry="8" fill="#1f5fb8" stroke="{OL}" stroke-width="5"/>'
            '<path d="M-20 -32 Q -18 -16 -6 -14" fill="none" stroke="#bfe2ff" stroke-width="5" stroke-linecap="round"/>'
            '<circle cx="12" cy="-24" r="4" fill="#ffffff" opacity="0.8"/><circle cx="20" cy="-30" r="2.5" fill="#ffffff" opacity="0.8"/></g>')


def heart(x, y, s=1.0, op=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            '<path d="M0 12 C -26 -6 -16 -28 0 -14 C 16 -28 26 -6 0 12Z" fill="#ff5a8a" stroke="#8a1a3a" stroke-width="4" stroke-linejoin="round"/>'
            '<ellipse cx="-8" cy="-10" rx="4" ry="3" fill="#fff" opacity="0.7"/></g>')


def chick(x, y, s=1.0, rot=0.0, face="look", look=0.0, t=0.0, sx=1.0, sy=1.0, wing=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    # feet
    o.append(f'<path d="M-10 30 l-4 12 M-10 30 l-10 10 M-10 30 l2 12 M10 30 l4 12 M10 30 l10 10 M10 30 l-2 12" stroke="#e88a1a" stroke-width="4" stroke-linecap="round"/>')
    # fluff body
    o.append(f'<circle r="34" fill="#f6c430" stroke="{OL}" stroke-width="5"/><circle cx="-5" cy="-5" r="30" fill="#ffe45a"/>')
    o.append(f'<path d="M-6 -33 q-4 -14 6 -18 q-2 8 4 10 q2 -10 10 -8 q-6 6 -4 14" fill="#ffe45a" stroke="{OL}" stroke-width="3.5" stroke-linejoin="round"/>')
    # wings
    for sd in (-1, 1):
        o.append(f'<g transform="translate({sd*30} 6) rotate({sd*(-10 - wing*40):.1f})"><ellipse cx="{sd*6}" cy="0" rx="10" ry="16" fill="#f6c430" stroke="{OL}" stroke-width="3.5"/></g>')
    d = "#2a1a10"
    lx = look * 5
    if face == "heart":
        pul = 1 + 0.12 * math.sin(t * 18)
        for ex in (-11, 11):
            o.append(f'<g transform="translate({ex+lx:.1f} -6) scale({0.42*pul:.2f})"><path d="M0 12 C -26 -6 -16 -28 0 -14 C 16 -28 26 -6 0 12Z" fill="#ff4a7a" stroke="{d}" stroke-width="5"/></g>')
    elif face == "blink":
        o.append(f'<path d="M{-16+lx:.1f} -6 h10 M{6+lx:.1f} -6 h10" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif face == "happy":
        o.append(f'<path d="M{-17+lx:.1f} -4 q6 -8 12 0 M{5+lx:.1f} -4 q6 -8 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="{-11+lx:.1f}" cy="-6" r="5" fill="{d}"/><circle cx="{11+lx:.1f}" cy="-6" r="5" fill="{d}"/>'
                 f'<circle cx="{-9.5+lx:.1f}" cy="-8" r="1.8" fill="#fff"/><circle cx="{12.5+lx:.1f}" cy="-8" r="1.8" fill="#fff"/>')
    o.append(f'<ellipse cx="{-18+lx:.1f}" cy="6" rx="5" ry="3" fill="#ff8aa0" opacity="0.7"/><ellipse cx="{18+lx:.1f}" cy="6" rx="5" ry="3" fill="#ff8aa0" opacity="0.7"/>')
    o.append(f'<path d="M{-6+lx:.1f} 2 L{lx:.1f} 12 L{6+lx:.1f} 2Z" fill="#ff9a2a" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def hen(x, y, rot=0.0, face="calm", flap=0.0, legs=False, t=0.0, peck=0.0, sx=1.0, sy=1.0, sit=True):
    """hen facing LEFT. (x, y) = body center."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">']
    if legs:
        o.append(f'<path d="M-8 40 v26 l-12 8 M-8 66 l8 8 M14 40 v26 l-12 8 M14 66 l8 8" stroke="{OL}" stroke-width="10" stroke-linecap="round" fill="none"/>'
                 f'<path d="M-8 40 v26 l-12 8 M-8 66 l8 8 M14 40 v26 l-12 8 M14 66 l8 8" stroke="#f0a02a" stroke-width="5" stroke-linecap="round" fill="none"/>')
    # tail
    o.append(f'<path d="M40 -8 Q 70 -54 84 -40 Q 76 -20 58 6Z" fill="#f4efe6" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M44 2 Q 82 -26 92 -10 Q 80 8 54 18Z" fill="#e8e0d0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # body
    o.append(f'<ellipse cx="6" cy="6" rx="62" ry="46" fill="#e8e0d0" stroke="{OL}" stroke-width="6"/><ellipse cx="0" cy="0" rx="54" ry="38" fill="#fbf8f2"/>')
    # head + neck (peck stretches head forward/down)
    hx, hy = -44 - 26 * peck, -40 + 40 * peck
    o.append(f'<path d="M-20 -12 Q {hx+10:.1f} {hy+20:.1f} {hx:.1f} {hy:.1f}" stroke="{OL}" stroke-width="40" stroke-linecap="round" fill="none"/>'
             f'<path d="M-20 -12 Q {hx+10:.1f} {hy+20:.1f} {hx:.1f} {hy:.1f}" stroke="#fbf8f2" stroke-width="30" stroke-linecap="round" fill="none"/>')
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="26" fill="#fbf8f2" stroke="{OL}" stroke-width="5"/>')
    # comb
    o.append(f'<path d="M{hx-14:.1f} {hy-20:.1f} q-4 -18 8 -16 q2 -16 14 -10 q8 -12 14 2 q4 8 -6 12Z" fill="#e8302a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    # beak + wattle
    o.append(f'<path d="M{hx-22:.1f} {hy-4:.1f} L{hx-44:.1f} {hy+4:.1f} L{hx-20:.1f} {hy+10:.1f}Z" fill="#ffb02a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<path d="M{hx-18:.1f} {hy+12:.1f} q-6 18 4 20 q8 -4 4 -18z" fill="#e8302a" stroke="{OL}" stroke-width="3.5"/>')
    d = "#1a1208"
    if face == "angry":
        o.append(f'<circle cx="{hx-8:.1f}" cy="{hy-4:.1f}" r="5" fill="{d}"/><path d="M{hx-20:.1f} {hy-18:.1f} l18 8" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif face == "shock":
        o.append(f'<circle cx="{hx-8:.1f}" cy="{hy-4:.1f}" r="8" fill="#fff" stroke="{d}" stroke-width="3"/><circle cx="{hx-9:.1f}" cy="{hy-4:.1f}" r="3.5" fill="{d}"/>')
    elif face == "proud":
        o.append(f'<path d="M{hx-15:.1f} {hy-4:.1f} q6 -7 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif face == "sleep":
        o.append(f'<path d="M{hx-15:.1f} {hy-4:.1f} q6 6 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="{hx-8:.1f}" cy="{hy-4:.1f}" r="5" fill="{d}"/><circle cx="{hx-6:.1f}" cy="{hy-6:.1f}" r="1.8" fill="#fff"/>')
    # wing
    wa = -50 * flap
    o.append(f'<g transform="translate(14 -2) rotate({wa:.1f})"><path d="M-30 0 Q -10 -30 34 -6 Q 30 22 -10 22 Q -30 18 -30 0Z" fill="#efe8da" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             '<path d="M-6 6 q12 4 24 -2 M-12 14 q14 4 26 -2" fill="none" stroke="#c9bfae" stroke-width="3"/></g>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- Grumpo
GX_KEYS = [(0, 460), (T_DASH, 460), (T_SCOOP, 520), (4.5, 520), (4.62, 496), (4.85, 548), (5.1, 520),
           (T_TIP0, 520), (T_TIP1, 640), (T_PECK, 640), (8.5, 655), (9.5, 655), (T_GRAB, 652), (10.95, 652),
           (T_BONK, 632), (T_APART0, 632), (T_APART1, 662)]


def g_state(t):
    x = kv(t, GX_KEYS)
    y = GY
    rot, sx, sy = 0.0, 1.0, 1.0
    if T_DASH <= t < T_SCOOP:
        rot = 8 * bump(t, T_DASH, T_SCOOP)
    if T_BONG <= t < 3.6:
        k = t - T_BONG
        sx = 1 + 0.07 * math.sin(k * 55) * math.exp(-k * 4)
        sy = 1 - 0.07 * math.sin(k * 55) * math.exp(-k * 4)
    if T_TIP0 <= t < T_TIP1:
        y -= 9 * abs(math.sin((t - T_TIP0) * 8))
    if T_PECK <= t < 8.5:
        y -= 4 * 170 * seg(t, T_PECK, 8.5) * (1 - seg(t, T_PECK, 8.5))
        sx, sy = 0.94, 1.08
    a, b = squash(t, 8.5, 0.3, 0.2)
    sx, sy = sx * a, sy * b
    if T_TUG0 <= t < T_TUG1:
        k = t - T_TUG0
        x += 10 * math.sin(k * 14)
        rot = 9 + 3 * math.sin(k * 14)
    if T_TUG1 <= t < T_BONK:
        rot = kv(t, [(T_TUG1, 9), (10.75, 0), (10.95, 0), (T_BONK, -12)])
    if T_BONK <= t < T_APART1:
        rot = kv(t, [(T_BONK, -12), (T_APART0, -12), (T_APART1, 0)])
        a, b = squash(t, T_BONK, 0.25, 0.1)
        sx, sy = sx * b, sy * a
    if T_HATCH <= t < T_HATCH + 0.35:
        y -= 20 * bump(t, T_HATCH, T_HATCH + 0.35)
    if T_SIGH <= t < T_SOFT:
        sy *= 1 - 0.05 * bump(t, T_SIGH, T_SOFT)
    y += 120 * (1 - sy)
    # faces
    face, look = "glare", (1, -0.2)
    if t < T_DASH:
        face, look = "glare", (1, -0.4)
    elif t < T_SCOOP:
        face, look = "glare", (1, -0.2)
    elif t < 1.4:
        face, look = "smug", (1, -0.3)
    elif t < T_DOWN0:
        face, look = "smug", (-0.7, -0.9)
    elif t < T_BONG:
        face, look = "smug", (-0.6, -0.8)
    elif t < 3.55:
        face = "pain"
    elif t < 3.85:
        face, look = "dazed", (-0.6, 0.3)
    elif t < T_FLICK + 0.1:
        face, look = "glare", (-1, 0.2)
    elif t < T_HEAD:
        face, look = "scared", (-0.3, -1)
    elif t < T_LIFT0:
        face, look = "upcross", (0, -1)
    elif t < T_PECK:
        face, look = "careful", (0, 0.4)
    elif t < 8.6:
        face, look = "yelp", (0.5, -1)
    elif t < T_CATCH:
        face, look = "scared", (-1, -0.5)
    elif t < T_GRAB:
        face, look = "glare", (-1, 0)
    elif t < T_TUG1:
        face = "brace"
    elif t < T_BONK:
        face, look = "yelp", (-0.5, -1)
    elif t < T_PAN:
        face = "cross"
    elif t < T_SLAM:
        face, look = "smug", (-0.8, 0.6)
    elif t < 13.3:
        face, look = "glare", (-1, 0)
    elif t < T_LIFTCUP0:
        face, look = "susp", (-0.6, 1)
    elif t < T_HATCH:
        face, look = "scared", (-0.8, 1)
    elif t < T_HEART:
        face, look = "yelp", (-0.8, 0.8)
    elif t < T_CHEEK:
        face, look = "scared", (-0.8, 0.6)
    elif t < T_PICK1:
        face, look = "fluster", (-0.7, 0.2)
    elif t < T_HOP2:
        face, look = "fluster", (-1, 0)
    elif t < T_SIGH:
        face, look = "scared", (0, -1)
    elif t < T_SOFT:
        face, look = "upcross", (0, -1)
    else:
        face, look = "soft", (-0.3, -0.9)
    return {"x": x, "y": y, "rot": rot, "sx": sx, "sy": sy, "face": face, "look": look, "t": t}


def g_pan(t, g):
    """returns (hand_x, hand_y, ang) of Grumpo's right hand holding the pan."""
    x, y = g["x"], g["y"]
    idle = (x + 108, y + 40, -72 + 6 * math.sin(t * 7))
    if t < T_DASH:
        return idle
    if t < T_SCOOP:
        p = eio(seg(t, T_DASH, T_SCOOP))
        tgt = (CRATE_X - 116, CRATE_TOP + 4, 0.0)
        return lerp(idle[0], tgt[0], p), lerp(idle[1], tgt[1], p), lerp(idle[2], tgt[2], p)
    if t < 1.3:
        p = eio(seg(t, T_SCOOP, 1.3))
        a = (CRATE_X - 116, CRATE_TOP + 4, 0.0)
        b = (x + 110, y + 10, -20.0)
        return lerp(a[0], b[0], p), lerp(a[1], b[1], p), lerp(a[2], b[2], p)
    front = (x + 62, y + 92, 180.0)
    if t < 1.85:
        p = eio(seg(t, 1.3, 1.85))
        a = (x + 110, y + 10, -20.0)
        return lerp(a[0], front[0], p), lerp(a[1], front[1], p), lerp(a[2], front[2], p)
    if t < T_BONG:
        return front
    if t < 3.6:
        k = t - T_BONG
        return front[0], front[1] + 10 * math.exp(-k * 6), 180 + 14 * math.sin(k * 50) * math.exp(-k * 4)
    if t < 4.0:
        p = eio(seg(t, 3.6, 4.0))
        return lerp(front[0], idle[0], p), lerp(front[1], idle[1], p), lerp(180, -72 + 360, p) - 360 * (p > 0.5) * 0
    if T_PECK <= t < 8.6:
        k = t - T_PECK
        return x + 120, y - 30, -110 + 40 * math.sin(k * 20)
    if t < 12.1:
        return idle
    catch = (600.0, 1770.0, 180.0)
    if t < T_PAN:
        p = eio(seg(t, 12.1, T_PAN - 0.05))
        return lerp(idle[0], catch[0], p), lerp(idle[1], catch[1], p), lerp(-72 + 360, catch[2], p) if p < 1 else catch[2]
    if t < 15.8:
        j = 0.0
        if T_RATTLE0 <= t < T_HATCH:
            j = 2.5 * math.sin(t * 60) * seg(t, T_RATTLE0, T_HATCH)
        dip = 8 * bump(t, T_PAN, T_PAN + 0.2) + 10 * bump(t, T_SLAM, T_SLAM + 0.2)
        return catch[0] + j, catch[1] + dip, catch[2]
    rest = (x + 70, y + 92, 168.0)
    p = eio(seg(t, 15.8, 16.3))
    return lerp(catch[0], rest[0], p), lerp(catch[1], rest[1], p), lerp(catch[2], rest[2], p)


def g_lhand(t, g):
    x, y = g["x"], g["y"]
    idle = (x - 100, y + 62)
    if t < T_TAKE0:
        if T_DASH <= t < 1.3:
            return (x - 110, y + 30 - 30 * bump(t, T_DASH, 1.3))
        return idle
    if t < T_TAKE1:
        hx, hy, a = g_pan(T_TAKE0, g)
        bx, by = pan_bowl(hx, hy, a)
        p = eio(seg(t, T_TAKE0, T_TAKE1))
        return lerp(idle[0], bx - 4, p), lerp(idle[1], by - 2, p)
    if t < T_RAISE1:
        hx, hy, a = g_pan(T_TAKE1, g)
        bx, by = pan_bowl(hx, hy, a)
        p = eio(seg(t, T_TAKE1, T_RAISE1))
        return lerp(bx - 4, x - 178, p), lerp(by - 2, 1495, p)
    if t < T_DOWN0:
        p = eio(seg(t, T_RAISE1, T_WIND1))
        return lerp(x - 178, x - 192, p), lerp(1495, 1478, p)
    if t < T_BONG:
        p = ein(seg(t, T_DOWN0, T_BONG))
        hx, hy, a = g_pan(T_BONG - 0.01, g)
        bx, by = pan_bowl(hx, hy, 180)
        return lerp(x - 192, bx - 52, p), lerp(1478, by - 10, p)
    if t < 3.55:
        hx, hy, a = g_pan(t, g)
        bx, by = pan_bowl(hx, hy, a)
        return bx - 52, by - 10 + 4 * math.sin(t * 50)
    if t < T_FLICK0:
        p = eio(seg(t, 3.55, 3.8))
        return lerp(x - 160, idle[0], 1 - p) if False else (lerp(x - 100, x - 130, p), lerp(y + 60, y + 40, p))
    if t < T_FLICK + 0.25:
        n = n_state(T_FLICK)
        cx, cy = n_cup_hand(T_FLICK, n)
        if t < T_FLICK:
            p = eio(seg(t, T_FLICK0, T_FLICK))
            return lerp(x - 130, cx + 4, p), lerp(y + 40, cy + 22, p)
        p = eout(seg(t, T_FLICK, T_FLICK + 0.25))
        return lerp(cx + 4, x - 120, p), lerp(cy + 22, y + 20, p)
    if t < T_LIFT0:
        if 4.5 <= t < 5.2:
            return (x - 110, y + 10 - 40 * abs(math.sin((t - 4.5) * 9)))
        return (x - 110, y + 30)
    if t < T_LIFT1:
        p = eio(seg(t, T_LIFT0, T_LIFT1))
        top = (x - 10, y - GR - 30)
        cr = (x - 82, y + 36)
        if p < 0.5:
            q = p / 0.5
            return lerp(x - 110, top[0] - 26, q), lerp(y + 30, top[1], q)
        q = (p - 0.5) / 0.5
        return lerp(top[0] - 26, cr[0], q), lerp(top[1], cr[1], q)
    if t < T_PECK + 0.05:
        return (x - 82, y + 36)
    if t < 8.6:
        k = t - T_PECK
        return (x - 120, y - 60 + 30 * math.sin(k * 22))
    if t < T_GRAB:
        p = eio(seg(t, 8.6, 9.0))
        return lerp(x - 120, idle[0], p), lerp(y - 40, idle[1], p)
    if t < T_POPUP:
        n = n_state(t)
        c = cup_pos(t, n)
        if t < T_TUG0:
            p = eio(seg(t, T_GRAB - 0.25, T_TUG0))
            return lerp(idle[0], c[0] + 26, p), lerp(idle[1], c[1] - 6, p)
        return c[0] + 26, c[1] - 6
    if t < T_BONK:
        p = eout(seg(t, T_POPUP, T_POPUP + 0.3))
        return lerp(500 + 26, x - 150, p), lerp(1684, y - 40, p)
    if t < T_PAN:
        return (x - 150, y - 20 + 8 * math.sin(t * 3))
    if t < T_PICK0:
        return (x - 104, y + 52)
    # picks the chick off his face and holds it out
    face_pt = (x - 74, y + 34)
    held = (482.0, 1604.0)
    if t < T_PICK0 + 0.25:
        p = eio(seg(t, T_PICK0, T_PICK0 + 0.25))
        return lerp(x - 104, face_pt[0] - 8, p), lerp(y + 52, face_pt[1] + 34, p)
    if t < T_PICK1:
        p = eio(seg(t, T_PICK0 + 0.25, T_PICK1))
        return lerp(face_pt[0] - 8, held[0], p), lerp(face_pt[1] + 34, held[1], p)
    if t < T_HOP2 + 0.1:
        sh = 6 * math.sin(t * 30) if t > 17.1 else 0
        return held[0] + sh, held[1]
    p = eio(seg(t, T_HOP2 + 0.1, T_HOP2 + 0.5))
    return lerp(held[0], x - 104, p), lerp(held[1], y + 52, p)


def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    return (grumpo(ctx, x, y, GS, "none", 0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)
            + g_face3(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))


# ---------------------------------------------------------------- Nibbo
NX_KEYS = [(0, 960), (T_DASH, 960), (T_NLAND, 270), (4.5, 270), (4.75, 300), (4.95, 250), (5.15, 262),
           (T_TIP0, 262), (T_TIP1, 380), (8.1, 380), (8.6, 380), (9.5, 380), (T_GRAB, 352), (10.95, 352),
           (T_BONK, 372), (T_APART0, 372), (T_APART1, 340)]


def n_state(t):
    x = kv(t, NX_KEYS)
    y = NY
    rot, sx, sy = 0.0, 1.0, 1.0
    layer = "front"
    if t < T_DASH:
        y -= 16 * abs(math.sin(t * 11))
    elif t < T_FLOP:
        p = seg(t, T_DASH, T_FLOP)
        x = lerp(960, 782, eio(p))
        y = lerp(NY, CRATE_TOP - 84, p) - 4 * 150 * p * (1 - p)
        rot = -40 * p
        sx, sy = 1 + 0.08 * p, 1 - 0.05 * p
    elif t < T_NUP0:
        k = t - T_FLOP
        x, y = 782, CRATE_TOP - 84 + 6 * math.exp(-k * 8) * math.sin(k * 30)
        rot = -40 + 30 * seg(t, T_FLOP, T_NUP0)
        sx, sy = 1.28 - 0.1 * seg(t, T_FLOP, T_NUP0), 0.75 + 0.05 * seg(t, T_FLOP, T_NUP0)
    elif t < T_NJUMP:
        p = eio(seg(t, T_NUP0, T_NUP1))
        x = lerp(782, 762, p)
        y = lerp(CRATE_TOP - 84, CRATE_TOP - NR, p)
        rot = lerp(-10, 0, p)
        sx, sy = lerp(1.18, 1, p), lerp(0.8, 1, p)
        if t >= T_CROUCH:
            c = seg(t, T_CROUCH, T_NJUMP)
            sx, sy = 1 + 0.12 * c, 1 - 0.14 * c
            y += NR * 0.14 * c
    elif t < T_NLAND:
        p = seg(t, T_NJUMP, T_NLAND)
        x = lerp(762, 270, p)
        y = lerp(CRATE_TOP - NR, NY, p) - 4 * 225 * p * (1 - p)
        rot = -25 * math.sin(math.pi * p)
        sx, sy = 0.94, 1.08
    a, b = squash(t, T_NLAND, 0.3, 0.22)
    sx, sy = sx * a, sy * b
    if T_NLAND <= t < 4.5:
        if 3.6 <= t < 4.15:
            rot = 8 * math.sin((t - 3.6) * 16)
    if 4.5 <= t < 5.15:
        y -= 26 * abs(math.sin((t - 4.5) * 9.5))
        if 4.83 <= t < 4.98:
            rot = -14 * bump(t, 4.83, 4.98)
    if T_TIP0 <= t < T_TIP1:
        y -= 8 * abs(math.sin((t - T_TIP0) * 8 + 1))
    if 8.3 <= t < T_CATCH + 0.1:
        sy *= 1 + 0.07 * bump(t, 8.3, T_CATCH + 0.1)
        sx *= 1 - 0.04 * bump(t, 8.3, T_CATCH + 0.1)
    if T_VHOP0 <= t < T_VHOP1:
        y -= 4 * 70 * seg(t, T_VHOP0, T_VHOP1) * (1 - seg(t, T_VHOP0, T_VHOP1))
    a, b = squash(t, T_VHOP1, 0.25, 0.15)
    sx, sy = sx * a, sy * b
    if T_TUG0 <= t < T_TUG1:
        k = t - T_TUG0
        x -= 10 * math.sin(k * 14)
        rot = -9 - 3 * math.sin(k * 14)
    if T_TUG1 <= t < T_BONK:
        rot = kv(t, [(T_TUG1, -9), (10.75, 0), (10.95, 0), (T_BONK, 12)])
    if T_BONK <= t < T_APART1:
        rot = kv(t, [(T_BONK, 12), (T_APART0, 12), (T_APART1, 0)])
        a, b = squash(t, T_BONK, 0.25, 0.1)
        sx, sy = sx * b, sy * a
    if T_SLAM - 0.15 <= t < T_SLAM + 0.1:
        y -= 30 * bump(t, T_SLAM - 0.15, T_SLAM + 0.1)
    if T_HATCH <= t < T_HATCH + 0.35:
        y -= 26 * bump(t, T_HATCH, T_HATCH + 0.35)
    if T_NOPE0 <= t < T_NOPE1:
        rot = 10 * math.sin((t - T_NOPE0) * 22)
    if t >= T_NOPE1:
        y -= 6 * abs(math.sin(t * 9)) * (t < 19.0)
    if t < T_DASH or T_NUP1 <= t < T_NJUMP or t >= T_NLAND:
        y += NR * (1 - sy)
    # faces
    face, look = "happy", (0, 0)
    if t < T_DASH:
        face, look = "wow", (-1, 0.4)
    elif t < T_FLOP:
        face, look = "angry", (-1, 0.3)
    elif t < T_NUP0:
        face = "dizzy"
    elif t < T_NSEE:
        face, look = "sulk", (-1, 0)
    elif t < T_NJUMP:
        face, look = "sly", (-1, -0.8)
    elif t < T_NLAND:
        face, look = "wow", (-1, -0.6)
    elif t < T_INCUP1:
        face, look = "happy", (0.6, 0)
    elif t < T_FLICK:
        face, look = "tongue", (1, 0)
    elif t < T_HEAD:
        face, look = "gape", (0.4, -1)
    elif t < T_LIFT0:
        face, look = "frozen", (1, -0.8)
    elif t < T_PECK:
        face, look = "careful", (1, -0.2)
    elif t < T_CATCH:
        face, look = "wow", (1, -1)
    elif t < 9.5:
        face, look = "tongue", (1, 0)
    elif t < T_TUG1:
        face = "angry"
    elif t < T_BONK:
        face, look = "gape", (0.4, -1)
    elif t < T_PAN:
        face = "crossn"
    elif t < 13.3:
        face, look = "angry", (1, 0.3)
    elif t < T_LIFTCUP0:
        face, look = "watch", (1, 1)
    elif t < T_HATCH:
        face, look = "wow", (1, 1)
    elif t < T_HEART:
        face, look = "gape", (1, 0.6)
    elif t < T_NOPE0:
        face = "giggle"
    elif t < T_NOPE1:
        face = "laugh"
    else:
        face = "giggle"
    return {"x": x, "y": y, "rot": rot, "sx": sx, "sy": sy, "face": face, "look": look, "layer": layer, "t": t}


def n_cup_hand(t, n):
    """Nibbo's right hand, which holds the egg cup (until it is dropped)."""
    x, y = n["x"], n["y"]
    idle = (x + 86, y + 40)
    if t < T_DASH:
        return idle[0], idle[1] - 30 * abs(math.sin(t * 11))
    if t < T_NLAND:
        return (x + 70, y + 60) if t < T_NUP0 or t >= T_NJUMP else (x + 84, y + 50)
    if t < T_INCUP0:
        return (x + 80, y + 40)
    if t < T_FLICK:
        p = eio(seg(t, T_INCUP0, T_INCUP1))
        g = (x + 72, y - 6 + 6 * math.sin(t * 16) * (t > 3.6))
        return lerp(x + 80, g[0], p), lerp(y + 40, g[1], p)
    if t < T_TIP0:
        return (x + 80, y + 50)
    if t < 8.3:
        return (x + 84, y + 40)
    if t < T_CATCH:
        p = eout(seg(t, 8.3, T_CATCH - 0.1))
        return lerp(x + 84, x + 50, p), lerp(y + 40, 1562, p)
    if t < T_VHOP1 + 0.2:
        return (x + 50, 1562 - (NY - y))
    if t < T_GRAB:
        p = eio(seg(t, T_VHOP1 + 0.2, T_GRAB))
        return lerp(x + 50, 492, p), lerp(1562, 1700, p)
    return None


def cup_pos(t, n):
    """egg cup stem position + rotation; mode."""
    if t < T_GRAB:
        h = n_cup_hand(t, n)
        rot = 0.0
        if T_FLICK <= t < T_FLICK + 0.25:
            rot = 24 * bump(t, T_FLICK, T_FLICK + 0.25)
        return h[0], h[1] - 4, rot, "n"
    if t < T_POPUP:
        k = max(0.0, t - T_TUG0)
        xx = 500 + (10 * math.sin(k * 14) if t >= T_TUG0 else 0)
        if t < T_TUG0:
            h = n_cup_hand(T_GRAB - 0.001, n)
            xx = lerp(h[0], 500, eio(seg(t, T_GRAB, T_TUG0)))
        return xx, 1700.0, 4 * math.sin(k * 14), "tug"
    if t < 10.92:
        p = ein(seg(t, T_POPUP + 0.05, 10.92))
        return lerp(500, 486, p), lerp(1700, 1782, p), 40 * p, "fall"
    if t < 12.3:
        k = t - 10.92
        return 486, 1782 - 18 * abs(math.sin(k * 14)) * math.exp(-k * 7), 40 + 10 * math.exp(-k * 5) * math.sin(k * 20), "floor"
    if t < T_SLAM:
        # Nibbo snatches it off the floor and slams it upside down over the egg in the pan
        p = eio(seg(t, 12.3, T_SLAM))
        return lerp(486, 500, p), lerp(1782, 1708, p) - 90 * math.sin(math.pi * p), lerp(40, 180, p), "n2"
    if t < T_LIFTCUP0:
        j = 0.0
        if t >= T_RATTLE0:
            j = 3 * math.sin(t * 55)
        return 500 + j, 1708 - abs(j), 180 + 2 * j, "n2"
    if t < T_LIFTCUP1:
        p = eout(seg(t, T_LIFTCUP0, T_LIFTCUP1))
        return lerp(500, 470, p), lerp(1708, 1640, p), lerp(180, 150, p), "n2"
    if t < T_HATCH:
        return 470, 1642 + 4 * math.sin(t * 5), 150, "n2"
    # dropped in surprise when the egg hatches
    if t < T_HATCH + 0.35:
        p = ein(seg(t, T_HATCH, T_HATCH + 0.35))
        return lerp(470, 440, p), lerp(1642, 1788, p) - 60 * math.sin(math.pi * p), lerp(150, -80, p), "drop"
    k = t - T_HATCH - 0.35
    return 440, 1788 - 14 * abs(math.sin(k * 14)) * math.exp(-k * 7), -80 + 8 * math.exp(-k * 5) * math.sin(k * 20), "drop"


def n_hands(t, n, cp):
    x, y = n["x"], n["y"]
    L = (x - 86, y + 44)
    R = None
    ch = n_cup_hand(t, n)
    if ch is not None:
        R = ch
    if t < T_DASH:
        L = (x - 84, y + 40 - 30 * abs(math.sin(t * 11 + 1)))
    elif t < T_FLOP:
        L, R = (x - 120, y - 40), (x + 40, y - 110)
    elif t < T_NUP0:
        L = (x - 120, y + 10)
    elif t < T_NJUMP:
        L = (x - 90, y + 40)
    elif t < T_NLAND:
        if t < T_SNATCH:
            p = eio(seg(t, T_NJUMP, T_SNATCH))
            g = g_state(T_SNATCH)
            gl = g_lhand(T_SNATCH - 0.001, g)
            L = (lerp(x - 90, gl[0] + 4, p), lerp(y + 20, gl[1] - 2, p))
        else:
            L = (x - 70, y - 70)
    elif t < T_INCUP1:
        cp0 = n_cup_hand(t, n)
        p = eio(seg(t, T_INCUP0, T_INCUP1))
        L = (lerp(x - 70, cp0[0] - 2, p), lerp(y - 50, cp0[1] - 52, p))
    elif t < T_FLICK:
        L = (x - 80, y + 30 + 8 * math.sin(t * 16))
    elif t < T_HEAD:
        L = (x - 100, y - 10 - 30 * abs(math.sin(t * 9)))
        if R:
            R = (R[0] + 10, R[1] - 50)
    elif t < T_LIFT0:
        L = (x - 70, y - 40)
        if R:
            R = (x + 76, y - 40)
    elif t < T_PECK:
        L = (x + 60, y - 30 + 6 * math.sin(t * 8))
    elif t < T_VHOP1 + 0.2:
        L = (x - 100, y - 40)
    elif t < T_GRAB:
        L = (x - 90, y + 40)
    if T_GRAB <= t < T_POPUP:
        L = (cp[0] - 26, cp[1] - 10)
        R = (cp[0] - 10, cp[1] + 12)
    elif T_POPUP <= t < T_PAN:
        p = eout(seg(t, T_POPUP, T_POPUP + 0.3))
        L = (lerp(cp[0] - 26, x - 120, p), lerp(cp[1], y - 40, p))
        R = (lerp(cp[0] - 10, x + 140, p), lerp(cp[1], y - 30, p))
        if t >= 12.3:
            R = (cp[0] - 8, cp[1] + 2)
    elif T_PAN <= t < T_HATCH:
        L = (x - 92, y + 44)
        R = (cp[0] - 10, cp[1] - 14) if t < T_LIFTCUP0 else (cp[0] + 6, cp[1] + 14)
    elif T_HATCH <= t < T_NOPE0:
        p = eout(seg(t, T_HATCH, T_HATCH + 0.25))
        L = (x - 92 - 30 * p, y + 44 - 90 * p)
        R = (x + 96 + 20 * p, y + 30 - 100 * p)
        if t > T_HATCH + 0.6:
            q = eio(seg(t, T_HATCH + 0.6, T_HATCH + 1.0))
            L = (lerp(L[0], x - 60, q), lerp(L[1], y + 50, q))
            R = (lerp(R[0], x + 50, q), lerp(R[1], y + 56, q))
    elif t >= T_NOPE0:
        k = eout(seg(t, T_NOPE0, T_NOPE0 + 0.2))
        L = (lerp(x - 60, x - 104, k), lerp(y + 50, y - 80, k))
        R = (lerp(x + 50, x + 104, k), lerp(y + 56, y - 80, k))
        if t >= T_NOPE1 + 0.2:
            q = eio(seg(t, T_NOPE1 + 0.2, T_NOPE1 + 0.5))
            L = (lerp(L[0], x - 60, q), lerp(L[1], y + 50, q))
            R = (lerp(R[0], x + 50, q), lerp(R[1], y + 56, q))
    return [L, R]


def draw_nibbo(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    return (nibbo(ctx, x, y, NR, "none", rot=rot, sx=n["sx"], sy=n["sy"])
            + n_face3(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))


# ---------------------------------------------------------------- egg
def n_cracks(t):
    n = 0
    for tc in (T_HEAD, T_LANT, T_BONK, CR4, CR5, CR6):
        if t >= tc:
            n += 1
    return n


def egg_state(t, g, n, cp):
    """(x, y, rot, sx, sy, mode)."""
    if t < T_SCOOP:
        return NEST_EGG[0], NEST_EGG[1], 0, 1, 1, "nest"
    if t < T_TAKE0 + 0.15:
        hx, hy, a = g_pan(t, g)
        bx, by = pan_bowl(hx, hy, a)
        if t < T_SCOOP + 0.12:
            p = eio(seg(t, T_SCOOP, T_SCOOP + 0.12))
            return lerp(NEST_EGG[0], bx, p), lerp(NEST_EGG[1], by - 30, p) - 20 * math.sin(math.pi * p), 0, 1, 1, "pan"
        return bx, by - 30, 4 * math.sin(t * 9), 1, 1, "pan"
    if t < T_SNATCH:
        h = g_lhand(t, g)
        if t < T_TAKE1:
            hx, hy, a = g_pan(t, g)
            bx, by = pan_bowl(hx, hy, a)
            p = eio(seg(t, T_TAKE0 + 0.15, T_TAKE1))
            return lerp(bx, h[0], p), lerp(by - 30, h[1] - 24, p), 0, 1, 1, "g"
        return h[0], h[1] - 24, -10, 1, 1, "g"
    if t < T_INCUP1:
        L = n_hands(t, n, cp)[0]
        return L[0], L[1] - 24, -20 if t < T_NLAND else 0, 1, 1, "n"
    if t < T_FLICK:
        return cp[0], cp[1] - 50, 0, 1, 1, "cup"
    if t < T_HEAD:
        n0 = n_state(T_FLICK)
        c0 = cup_pos(T_FLICK, n0)
        a = (c0[0], c0[1] - 50)
        gh = g_state(T_HEAD)
        b = (gh["x"], gh["y"] - GR * gh["sy"] - 28)
        p = seg(t, T_FLICK, T_HEAD)
        x, y = arc_pt(a, b, p, 230)
        return x, y, 900 * p, 1, 1, "air"
    if t < T_LIFT0:
        k = t - T_HEAD
        a, b = squash(t, T_HEAD, 0.2, 0.25)
        return g["x"] + 2 * math.sin(k * 3), g["y"] - GR * g["sy"] - 28 + 30 * (1 - b), 10 * math.sin(k * 7) * math.exp(-k * 1.5), a, b, "head"
    if t < T_PECK + 0.05:
        h = g_lhand(t, g)
        return h[0] + 6, h[1] - 22, 0, 1, 1, "g"
    if t < T_LANT:
        g0 = g_state(T_PECK + 0.05)
        h0 = g_lhand(T_PECK + 0.0499, g0)
        p = eout(seg(t, T_PECK + 0.05, T_LANT))
        return lerp(h0[0] + 6, LANT_X - 6, p), lerp(h0[1] - 22, LANT_BOT + ER_Y + 2, p), 300 * p, 1, 1, "air"
    if t < T_CATCH:
        n1 = n_state(T_CATCH)
        c1 = cup_pos(T_CATCH, n1)
        p = seg(t, T_LANT, T_CATCH)
        x, y = arc_pt((LANT_X - 6, LANT_BOT + ER_Y + 2), (c1[0], c1[1] - 50), ein(p) * 0.4 + p * 0.6, 60)
        return x, y, 300 + 500 * p, 1, 1, "air"
    if t < T_POPUP:
        return cp[0], cp[1] - 50, cp[2], 1, 1, "cup"
    if t < T_BONK:
        p = seg(t, T_POPUP, T_BONK)
        y0 = 1650.0
        x = lerp(500, 500, p)
        y = lerp(y0, 1684, p) - 4 * 240 * p * (1 - p)
        return x, y, 360 * p, 1, 1, "air"
    if t < T_APART1:
        k = t - T_BONK
        sxk = 0.55 + 0.25 * seg(t, T_APART0, T_APART1)
        return 500 + 2 * math.sin(k * 40) * math.exp(-k * 6), 1684, 0, sxk, 1 / sxk ** 0.4, "squeeze"
    if t < T_PAN:
        p = ein(seg(t, T_APART1, T_PAN))
        return 500, lerp(1684, 1770 - 30, p), 0, 1, 1, "air"
    hx, hy, a = g_pan(t, g)
    bx, by = pan_bowl(hx, hy, a)
    wob = 0.0
    if T_RATTLE0 <= t < T_HATCH:
        wob = (6 + 16 * seg(t, T_LIFTCUP1, T_HATCH)) * math.sin(t * 38)
    return bx, by - 30 - 3 * abs(math.sin(t * 38)) * (t > T_LIFTCUP1), wob, 1, 1, "pan"


def chick_state(t, g):
    """(x, y, rot, face, look, sx, sy, wing) or None."""
    if t < T_HATCH:
        return None
    hx, hy, a = g_pan(min(t, 15.79), g)
    bx, by = pan_bowl(hx, hy, a)
    inpan = (bx, by - 60)
    if t < T_HATCH + 0.2:
        p = eout(seg(t, T_HATCH, T_HATCH + 0.2))
        return inpan[0], inpan[1] + 26 * (1 - p), 0, "blink", 0, 0.9 + 0.1 * p, 1.2 - 0.2 * p, 0.8
    if t < T_LOOKG:
        lk = -1 if t < 14.85 else 1
        face = "blink" if 14.75 <= t < 14.83 else "look"
        return inpan[0], inpan[1], 0, face, lk, 1, 1, 0.2 * math.sin(t * 20)
    if t < T_CHOP0:
        face = "heart" if t >= T_HEART else "look"
        return inpan[0], inpan[1] - 6 * bump(t, T_HEART, T_HEART + 0.2), 0, face, 1, 1, 1, 0.5 * (t >= T_HEART) * abs(math.sin(t * 25))
    cheek = (g["x"] - 96, g["y"] + 50)
    if t < T_CHEEK:
        p = seg(t, T_CHOP0, T_CHEEK)
        x, y = arc_pt(inpan, cheek, p, 70)
        return x, y, -30 * p, "heart", 1, 1, 1, 0.8
    if t < T_PICK0 + 0.25:
        k = t - T_CHEEK
        return cheek[0] + 6 * math.sin(k * 14), cheek[1] + 2 * math.cos(k * 14), -25 + 12 * math.sin(k * 14), "happy", 1, 1, 1, 0.3 * abs(math.sin(k * 20))
    if t < T_HOP2:
        h = g_lhand(t, g)
        face = "look" if t < T_PICK1 + 0.1 else "heart"
        lk = -1 if t < 17.25 else 1
        return h[0], h[1] - 50, 0, face, lk, 1, 1, 0.0
    top = (g["x"] + 4, g["y"] - GR * g["sy"] - 40)
    if t < T_HEAD2:
        g0 = g_state(T_HOP2)
        h0 = g_lhand(T_HOP2, g0)
        p = seg(t, T_HOP2, T_HEAD2)
        x, y = arc_pt((h0[0], h0[1] - 50), top, p, 120)
        return x, y, 360 * eio(p), "heart", 1, 1, 1, 0.9
    a, b = squash(t, T_HEAD2, 0.25, 0.3)
    k = t - T_HEAD2
    face = "happy" if (k % 1.4) < 1.1 else "blink"
    if t >= T_SOFT:
        face = "heart"
    return top[0] + 2 * math.sin(k * 4), top[1] + 34 * (1 - b), 4 * math.sin(k * 3), face, 0, a, b, 0.0


def cap_state(t, ch):
    """egg top shell after hatching: flies up, lands back on the chick's head."""
    if t < T_HATCH or ch is None:
        return None
    if t < T_CAP:
        p = seg(t, T_HATCH, T_CAP)
        x0, y0 = ch[0], ch[1] - 40
        return x0 + 30 * math.sin(math.pi * p), y0 - 4 * 170 * p * (1 - p), 720 * p
    return ch[0] + 5, ch[1] - 40 * ch[6] - 8, ch[2] + 16


def hen_state(t, g):
    """(x, y, rot, face, flap, legs, peck)."""
    if t < T_HEN_UP:
        return HEN_NEST[0], HEN_NEST[1] + 3 * math.sin(t * 20), 0, "sleep", 0, False, 0
    if t < T_HEN_LAND:
        p = seg(t, T_HEN_UP, T_HEN_LAND)
        x, y = arc_pt(HEN_NEST, HEN_BALE, eio(p), 160)
        return x, y, -10 * math.sin(math.pi * p), "shock", 0.5 + 0.5 * math.sin(t * 40), True, 0
    face = "calm"
    if T_HEAD <= t < 6.2 or T_HATCH <= t < 15.4:
        face = "shock"
    if T_HEN_MAD <= t < T_HEN_BACK + 0.4:
        face = "angry"
    if t >= 18.4:
        face = "proud"
    if t < T_SWOOP:
        bob = 3 * math.sin(t * 4)
        return HEN_BALE[0], HEN_BALE[1] + bob, 0, face, 0.6 * bump(t, T_HEN_MAD, T_HEN_MAD + 0.3), False, 0.2 * bump(t, 2.0, 2.3) + 0.2 * bump(t, 4.0, 4.3)
    tgt = (g_state(T_PECK)["x"] + 186, FLOOR - 70)
    if t < T_PECK:
        p = seg(t, T_SWOOP, T_PECK)
        x, y = arc_pt(HEN_BALE, tgt, ein(p), -40)
        return x, y, -20 * p, "angry", 0.5 + 0.5 * math.sin(t * 45), True, 0
    if t < T_PECK + 0.12:
        return tgt[0], tgt[1], -20, "angry", 0.3, True, bump(t, T_PECK - 0.02, T_PECK + 0.12)
    if t < T_HEN_BACK:
        p = seg(t, T_PECK + 0.12, T_HEN_BACK)
        x, y = arc_pt(tgt, HEN_BALE, eio(p), 120)
        return x, y, 10 * math.sin(math.pi * p), "angry", 0.5 + 0.5 * math.sin(t * 45), True, 0
    k = t - T_HEN_BACK
    nod = 0.25 * bump(t, 18.6, 18.85) + 0.25 * bump(t, 18.95, 19.2)
    return HEN_BALE[0], HEN_BALE[1] + 3 * math.sin(t * 4), 0, face, 0.6 * bump(t, T_HEN_BACK, T_HEN_BACK + 0.25), False, nod


# ---------------------------------------------------------------- camera
CK = [(0.0, (700, 1530, 1.38)), (0.9, (690, 1530, 1.4)), (1.6, (600, 1520, 1.42)), (2.3, (560, 1500, 1.4)),
      (3.0, (480, 1500, 1.38)), (3.6, (420, 1550, 1.55)), (4.1, (410, 1540, 1.5)), (4.6, (420, 1510, 1.4)),
      (5.4, (420, 1540, 1.6)), (6.1, (450, 1550, 1.52)), (7.4, (612, 1540, 1.28)), (8.2, (630, 1520, 1.32)),
      (8.9, (520, 1540, 1.45)), (9.6, (500, 1560, 1.5)), (10.6, (500, 1540, 1.45)), (11.0, (500, 1550, 1.5)),
      (11.35, (500, 1595, 1.78)), (12.0, (500, 1598, 1.74)), (12.6, (500, 1620, 1.6)), (13.6, (500, 1625, 1.66)),
      (14.6, (520, 1615, 1.7)), (15.5, (540, 1605, 1.78)), (16.4, (560, 1595, 1.68)), (17.2, (520, 1575, 1.55)),
      (17.9, (560, 1545, 1.55)), (18.7, (580, 1545, 1.68)), (DUR, (590, 1550, 1.74))]
SHAKES = [(T_FLOP, 7, 0.25), (T_BONG, 12, 0.4), (T_HEAD, 6, 0.2), (T_PECK, 8, 0.25), (T_LANT, 8, 0.25),
          (8.5, 6, 0.2), (T_BONK, 14, 0.35), (T_SLAM, 6, 0.2), (T_HATCH, 10, 0.3)]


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
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g = g_state(t)
    n = n_state(t)
    cp = cup_pos(t, n)
    gp = g_pan(t, g)
    gl = g_lhand(t, g)
    nh = n_hands(t, n, cp)
    ex, ey, er, esx, esy, emode = egg_state(t, g, n, cp)
    ch = chick_state(t, g)
    cap = cap_state(t, ch)
    hs = hen_state(t, g)
    nc = n_cracks(t)

    L = [barn(t), lantern(t), crate(), nest_back()]
    egg_svg = "" if t >= T_HATCH else egg(ex, ey, er, nc, esx, esy, glow=bump(t, 0.3, 0.9) if t < T_SCOOP else 0)
    if emode == "nest":
        L.append(egg_svg)
    L.append(nest_front())
    # hen (sitting on the nest covers the egg)
    hen_svg = hen(hs[0], hs[1], hs[2], hs[3], hs[4], hs[5], t, hs[6])
    if t < T_HEN_UP:
        L.append(hen_svg)
    # shadows
    L.append(shadow(g["x"], FLOOR + 4, 120, 1 - 0.5 * cl((GY - g["y"]) / 200)))
    if n["y"] > CRATE_TOP:
        L.append(shadow(n["x"], FLOOR + 4, 105, 1 - 0.5 * cl((NY - n["y"]) / 200)))
    # characters
    L.append(draw_grumpo(ctx, g, t))
    L.append(draw_nibbo(ctx, n, t))
    # head-top egg (on Grumpo's head) is drawn over bodies anyway
    # Grumpo arms + pan
    pan_svg, bowl, tilt = pan(*gp)
    L.append(arms_only(g["x"], g["y"], GR, [(gp[0], gp[1]), gl], INK, 12))
    L.append(pan_svg)
    # things in the pan
    if emode == "pan" and t >= T_PAN:
        L.append(egg_svg)
    if t >= T_HATCH:
        L.append(shell_bottom(bowl[0], bowl[1] - 26, 0))
    if emode == "pan" and t < T_PAN:
        L.append(egg_svg)
    L.append(hands_only([(gp[0], gp[1]), gl], GFILL, 16))
    # Nibbo arms + cup
    nhs = [h for h in nh if h is not None]
    L.append(arms_only(n["x"], n["y"], NR * min(n["sx"], n["sy"]), nhs, NS, 9))
    if emode in ("cup",):
        L.append(egg_svg)
    if cp[3] not in ("n2", "drop") or (cp[3] == "n2" and t < T_SLAM):
        L.append(eggcup(cp[0], cp[1], cp[2]))
    L.append(hands_only(nhs, NB, 13))
    if emode in ("g", "n", "air", "head", "squeeze"):
        L.append(egg_svg)
    if cp[3] == "n2" and t >= T_SLAM:
        L.append(eggcup(cp[0], cp[1], cp[2]))
        L.append(hands_only([nh[1]] if nh[1] else [], NB, 13))
    if cp[3] == "drop":
        L.append(eggcup(cp[0], cp[1], cp[2]))
    # chick + cap
    if ch:
        L.append(chick(ch[0], ch[1], 1.3, ch[2], ch[3], ch[4], t, ch[5], ch[6], ch[7]))
        if t >= T_PICK0 + 0.25 and t < T_HOP2:
            L.append(hands_only([gl], GFILL, 16))
    if cap:
        L.append(shell_cap(cap[0], cap[1], cap[2], 1.15))
    if t >= T_HEN_UP:
        L.append(hen_svg)

    FX = []
    tt = t
    FX.append(glint(NEST_EGG[0] + 30, NEST_EGG[1] - 30, seg(tt, 0.3, 0.75), 0.9))
    FX.append(symbol(g["x"] + 20, g["y"] - GR - 60, "!", seg(tt, 0.28, 0.85), "#ffcf3a"))
    FX.append(symbol(960, NY - NR - 60, "!", seg(tt, 0.3, 0.85), "#ffcf3a"))
    if T_HEN_UP <= tt < T_HEN_LAND:
        for k in range(3):
            q = seg(tt, T_HEN_UP + k * 0.08, T_HEN_UP + 0.5 + k * 0.08)
            if 0 < q < 1:
                FX.append(f'<g transform="translate({760 + 40*k - 40 + 30*q:.1f} {1560 + 120*q:.1f}) rotate({200*q:.0f})" opacity="{1-q:.2f}"><ellipse rx="8" ry="16" fill="#fbf8f2" stroke="{OL}" stroke-width="3"/></g>')
    FX.append(speed_lines(g["x"] - 60, g["y"], 0, 0.7 * bump(tt, T_DASH, T_SCOOP)))
    FX.append(speed_lines(n["x"] + 120, n["y"], 200, 0.7 * bump(tt, T_DASH, T_FLOP)))
    FX.append(impact(782, CRATE_TOP - 40, seg(tt, T_FLOP, T_FLOP + 0.3)))
    if T_FLOP <= tt < T_FLOP + 0.5:
        r = random.Random(3)
        q = seg(tt, T_FLOP, T_FLOP + 0.5)
        for k in range(8):
            a = math.radians(200 + k * 18)
            d = 40 + 120 * q
            FX.append(f'<path d="M{782 + d*math.cos(a):.0f} {CRATE_TOP - 20 + d*math.sin(a) + 80*q*q:.0f} l{12*math.cos(a+1):.0f} {12*math.sin(a+1):.0f}" stroke="#e8c46a" stroke-width="5" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    if T_FLOP + 0.1 <= tt < T_NUP0:
        FX.append(stars_ring(782, CRATE_TOP - 150, t, 70))
    FX.append(glint(bowl[0] + 30, bowl[1] - 50, seg(tt, T_SCOOP + 0.1, T_SCOOP + 0.55), 0.8))
    FX.append(symbol(762, CRATE_TOP - NR * 2 - 50, "!", seg(tt, T_NSEE, T_NSEE + 0.55), "#ffcf3a"))
    if T_NJUMP <= tt < T_SNATCH:
        FX.append(speed_lines(n["x"] + 110, n["y"] + 20, 200, 0.7))
    FX.append(impact(bowl[0] - 52, bowl[1] - 10, seg(tt, T_BONG, T_BONG + 0.3), "#ffffff"))
    FX.append(burst_lines(bowl[0] - 40, bowl[1] - 6, seg(tt, T_BONG, T_BONG + 0.4), 50, 140, 10, "#fff6a8", 7))
    if T_BONG <= tt < 3.55:
        k = tt - T_BONG
        for j in range(3):
            q = (k * 2.2 + j / 3) % 1
            FX.append(f'<path d="M{bowl[0]-80-20*q:.0f} {bowl[1]-40-30*j:.0f} q-10 10 0 20 q10 10 0 20" fill="none" stroke="#ffffff" stroke-width="6" opacity="{1-q:.2f}"/>'
                      f'<path d="M{bowl[0]+80+20*q:.0f} {bowl[1]-40-30*j:.0f} q10 10 0 20 q-10 10 0 20" fill="none" stroke="#ffffff" stroke-width="6" opacity="{1-q:.2f}"/>')
    FX.append(symbol(g["x"] - 20, g["y"] - GR - 60, "?", seg(tt, 3.45, 3.95)))
    FX.append(impact(ex, ey + 40, seg(tt, T_HEAD, T_HEAD + 0.25), "#ffffff"))
    FX.append(burst_lines(ex, ey, seg(tt, T_HEAD, T_HEAD + 0.35), 40, 100, 8, "#fff6a8", 6))
    FX.append(symbol(g["x"] + 120, g["y"] - GR - 20, "!", seg(tt, T_HEAD + 0.05, T_HEAD + 0.6), "#ff5a3a"))
    FX.append(symbol(n["x"] - 10, n["y"] - NR - 50, "!", seg(tt, T_HEAD + 0.1, T_HEAD + 0.65), "#ff5a3a"))
    FX.append(sweat(g["x"] + 80, g["y"] - 70, seg(tt, T_HEAD + 0.3, T_HEAD + 1.0), 1.2))
    FX.append(sweat(n["x"] + 60, n["y"] - 70, seg(tt, T_HEAD + 0.4, T_HEAD + 1.1), 0.9))
    FX.append(sweat(g["x"] - 80, g["y"] - 80, seg(tt, 6.9, 7.6), 1.0))
    FX.append(symbol(HEN_BALE[0] - 40, HEN_BALE[1] - 120, "!", seg(tt, T_HEN_MAD, T_HEN_MAD + 0.5), "#ff3a2a"))
    hen_peck_pt = (g_state(T_PECK)["x"] + 112, FLOOR - 90)
    FX.append(impact(hen_peck_pt[0], hen_peck_pt[1], seg(tt, T_PECK, T_PECK + 0.25), "#ffffff"))
    FX.append(burst_lines(hen_peck_pt[0], hen_peck_pt[1], seg(tt, T_PECK, T_PECK + 0.3), 30, 90, 8, "#fff6a8", 6))
    if T_PECK <= tt < 8.4:
        FX.append(speed_lines(g["x"], g["y"] + 140, -90, 0.8))
    FX.append(impact(LANT_X, LANT_BOT + 8, seg(tt, T_LANT, T_LANT + 0.25), "#fff6a8"))
    FX.append(burst_lines(LANT_X, LANT_BOT + 10, seg(tt, T_LANT, T_LANT + 0.35), 40, 110, 8, "#ffffff", 6))
    FX.append(glint(cp[0] + 40, cp[1] - 90, seg(tt, T_CATCH, T_CATCH + 0.5), 0.9))
    if T_TUG0 + 0.1 <= tt < T_TUG1:
        FX.append(sweat(g["x"] + 70, g["y"] - 80, seg(tt, T_TUG0 + 0.1, T_TUG1), 1.0))
        FX.append(sweat(n["x"] - 60, n["y"] - 70, seg(tt, T_TUG0 + 0.2, T_TUG1), 0.8))
    FX.append(burst_lines(500, 1660, seg(tt, T_POPUP, T_POPUP + 0.3), 30, 90, 8, "#ffffff", 6))
    FX.append(impact(500, 1640, seg(tt, T_BONK, T_BONK + 0.3), "#fff6a8"))
    FX.append(burst_lines(500, 1684, seg(tt, T_BONK, T_BONK + 0.4), 50, 150, 12, "#fff6a8", 8))
    FX.append(sweat(g["x"] + 70, g["y"] - 80, seg(tt, T_BONK + 0.3, T_BONK + 1.0), 1.2))
    FX.append(sweat(n["x"] - 50, n["y"] - 70, seg(tt, T_BONK + 0.35, T_BONK + 1.05), 0.9))
    FX.append(impact(500, 1720, seg(tt, T_SLAM, T_SLAM + 0.25), "#ffffff"))
    if T_SLAM + 0.05 <= tt < 13.3:
        FX.append(bolt(n["x"] + 60, n["y"] - 20, g["x"] - 70, g["y"] - 20, seg(tt, T_SLAM + 0.05, 13.3), t))
    FX.append(symbol(g["x"] - 10, g["y"] - GR - 50, "?", seg(tt, 13.2, 13.75)))
    FX.append(symbol(n["x"] + 10, n["y"] - NR - 50, "?", seg(tt, 13.25, 13.8)))
    for tc in (CR4, CR5, CR6):
        FX.append(burst_lines(bowl[0], bowl[1] - 30, seg(tt, tc, tc + 0.2), 30, 70, 6, "#ffffff", 4))
    FX.append(burst_lines(bowl[0], bowl[1] - 50, seg(tt, T_HATCH, T_HATCH + 0.4), 40, 140, 12, "#fff6a8", 8))
    FX.append(impact(bowl[0], bowl[1] - 50, seg(tt, T_HATCH, T_HATCH + 0.3), "#fffbe0"))
    FX.append(symbol(g["x"] + 20, g["y"] - GR - 50, "!", seg(tt, T_HATCH + 0.05, T_HATCH + 0.6), "#ff5a3a"))
    FX.append(symbol(n["x"] + 10, n["y"] - NR - 50, "!", seg(tt, T_HATCH + 0.1, T_HATCH + 0.65), "#ff5a3a"))
    if ch:
        for k, (t0, dx) in enumerate([(T_HEART, -20), (T_HEART + 0.25, 20), (15.9, -30), (16.2, 10), (16.45, 30), (T_HEAD2 + 0.1, -10), (T_SOFT, 20), (T_SOFT + 0.4, -20), (19.2, 0)]):
            q = seg(tt, t0, t0 + 0.9)
            if 0 < q < 1:
                FX.append(heart(ch[0] + dx + 8 * math.sin(q * 9), ch[1] - 50 - 90 * q, 0.8 + 0.3 * q, 1 - q))
    FX.append(burst_lines(ch[0] if ch else 0, ch[1] if ch else 0, seg(tt, T_HEAD2, T_HEAD2 + 0.3), 30, 80, 8, "#fff6a8", 5) if ch else "")
    if T_SIGH <= tt < T_SOFT:
        q = seg(tt, T_SIGH, T_SOFT)
        FX.append(puff_lines(g["x"] - 10, g["y"] + 80, q, 120))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    # counter: cracks
    cnt = ""
    if t >= 0.8:
        if t < T_HATCH:
            bt = None
            for tc in (T_HEAD, T_LANT, T_BONK, CR4, CR5, CR6):
                if t >= tc:
                    bt = tc
            cnt = counter(t, nc, "CRACKS", min(nc, 3), 3, bump_t=bt)
        else:
            cnt = counter(t, "HATCHED!", "", 3, 3, bump_t=T_HATCH)
    return overlay(svg, hook_title(t + 0.12, "1 egg, 2 breakfasts:", "WHO EATS IT?"), cnt)


# ---------------------------------------------------------------- sound
def build_sfx():
    # 0: hen gets up, egg revealed, dash
    sfx(0.05, "chicken", 0.5, 1.6)
    sfx(T_HEN_UP, "chicken", 0.8, 1.25); sfx(T_HEN_UP + 0.02, "wingflap", 0.8, 1.0); sfx(T_HEN_UP + 0.3, "wingflap", 0.6, 1.1)
    sfx(0.35, "shine", 0.6, 1.2); sfx(0.4, "ding", 0.6, 1.4)
    sfx(T_HEN_LAND, "thud", 0.3, 1.6); sfx(T_HEN_LAND + 0.05, "rustle", 0.4, 1.3)
    sfx(T_DASH, "whoosh", 0.6, 1.1); sfx(T_DASH + 0.03, "zip", 0.4, 1.3)
    sfx(T_SCOOP, "tink", 0.7, 1.0); sfx(T_SCOOP + 0.05, "clank", 0.4, 1.6)
    sfx(T_FLOP, "squish", 0.8, 1.0); sfx(T_FLOP + 0.01, "thud", 0.7, 1.1); sfx(T_FLOP + 0.05, "rustle", 0.8, 1.0)
    sfx(T_FLOP + 0.2, "tweet", 0.5, 1.1); sfx(T_FLOP + 0.55, "tweet", 0.4, 1.2)
    sfx(1.15, "laugh", 0.3, 0.75)
    # 1: Grumpo raises the egg, Nibbo leaps from the crate, BONG
    sfx(T_TAKE0, "pop", 0.3, 1.6)
    sfx(T_RAISE1 - 0.3, "rise", 0.4, 1.3)
    sfx(T_NSEE, "ding", 0.5, 1.6)
    sfx(T_CROUCH, "strain", 0.3, 1.6)
    sfx(T_NJUMP, "boing", 0.6, 1.3); sfx(T_NJUMP + 0.03, "whoosh", 0.6, 1.2)
    sfx(T_SNATCH, "zip", 0.6, 1.6); sfx(T_SNATCH + 0.02, "pop", 0.4, 1.4)
    sfx(T_DOWN0, "whoosh", 0.6, 0.8)
    sfx(T_BONG, "pan_bong", 1.0, 1.0); sfx(T_BONG + 0.02, "gong", 0.35, 1.6); sfx(T_BONG + 0.05, "yelp", 0.6, 1.0)
    sfx(T_NLAND, "thud", 0.6, 1.3)
    sfx(T_INCUP1 - 0.05, "cup_plunk", 0.6, 1.3)
    sfx(3.62, "laugh", 0.45, 1.7)
    sfx(3.7, "grumble", 0.6, 1.0)
    # 2: flick -> egg flies -> lands on Grumpo's head: CRACK 1
    sfx(T_FLICK0, "stretch", 0.5, 1.3)
    sfx(T_FLICK, "flick", 0.8, 1.0); sfx(T_FLICK + 0.02, "whoosh", 0.6, 1.4)
    sfx(4.5, "gasp", 0.5, 1.2)
    for k in range(4):
        sfx(4.55 + k * 0.16, "tiptoe", 0.6, 0.9 + 0.1 * (k % 2))
    sfx(4.85, "bonk", 0.4, 1.6)
    sfx(T_HEAD - 0.05, "fall_whistle", 0.3, 2.0)
    sfx(T_HEAD, "tap", 0.7, 1.3); sfx(T_HEAD + 0.02, "eggcrack", 1.0, 1.0)
    sfx(T_HEAD + 0.1, "gasp", 0.7, 1.0); sfx(T_HEAD + 0.15, "gasp", 0.5, 1.5)
    sfx(T_HEAD + 0.3, "freeze", 0.4, 1.2)
    sfx(T_HEN_UP + 5.0, "chicken", 0.4, 1.9)
    # 3: careful lift + tiptoe; hen pecks; egg hits lantern: CRACK 2; Nibbo catches
    sfx(T_LIFT0, "squeak", 0.3, 1.4)
    sfx(T_TIP0, "sneak", 0.4, 1.0)
    for k in range(6):
        sfx(T_TIP0 + 0.05 + k * 0.2, "tiptoe", 0.55, 1.0 + 0.08 * (k % 2))
    sfx(T_HEN_MAD, "chicken", 0.7, 1.0)
    sfx(T_SWOOP, "wingflap", 0.8, 1.0); sfx(T_SWOOP + 0.05, "whoosh", 0.5, 1.3)
    sfx(T_PECK, "peck", 1.0, 1.0); sfx(T_PECK + 0.03, "yelp", 0.9, 0.85)
    sfx(T_PECK + 0.05, "boing", 0.6, 0.9)
    sfx(T_PECK + 0.1, "wingflap", 0.6, 1.1); sfx(T_PECK + 0.15, "chicken", 0.5, 1.4)
    sfx(T_LANT, "clank", 0.8, 1.2); sfx(T_LANT + 0.01, "eggcrack", 1.0, 1.05); sfx(T_LANT + 0.05, "glass_clang", 0.35, 1.5)
    sfx(T_LANT + 0.2, "creak", 0.4, 1.4); sfx(T_LANT + 0.8, "creak", 0.3, 1.5)
    sfx(8.5, "thud", 0.7, 1.0)
    sfx(8.45, "whoosh", 0.4, 1.6)
    sfx(T_CATCH, "cup_plunk", 0.8, 1.1); sfx(T_CATCH + 0.02, "ding", 0.6, 1.4)
    sfx(T_VHOP0, "hop", 0.6, 1.3); sfx(T_VHOP1, "tap", 0.5, 1.2); sfx(T_VHOP0 + 0.1, "cheer", 0.35, 1.6)
    sfx(9.3, "laugh", 0.4, 1.8)
    # 4: tug of war -> egg pops up -> heads collide with the egg between: CRACK 3
    sfx(T_GRAB, "slap", 0.6, 1.3); sfx(T_TUG0, "grumble", 0.6, 1.1)
    sfx(T_TUG0 + 0.05, "strain", 0.7, 1.0); sfx(T_TUG0 + 0.4, "strain", 0.6, 1.2)
    sfx(T_TUG0 + 0.2, "stretch", 0.5, 1.2)
    sfx(T_POPUP, "cork_pop", 0.9, 1.1); sfx(T_POPUP + 0.03, "whoosh", 0.4, 1.6)
    sfx(10.92, "clatter", 0.6, 1.3); sfx(11.05, "tink", 0.3, 1.5)
    sfx(10.6, "gasp", 0.5, 1.0); sfx(10.65, "gasp", 0.4, 1.5)
    sfx(T_BONK, "bonk", 1.0, 0.95); sfx(T_BONK + 0.01, "eggcrack", 1.0, 0.95); sfx(T_BONK + 0.05, "squish", 0.5, 1.2)
    sfx(T_BONK + 0.3, "freeze", 0.4, 1.1)
    sfx(T_APART0, "squeak", 0.4, 1.0)
    sfx(T_PAN - 0.12, "whoosh", 0.5, 1.2)
    sfx(T_PAN, "plop", 0.7, 1.3); sfx(T_PAN + 0.02, "tink", 0.5, 1.2)
    sfx(12.32, "zip", 0.5, 1.4)
    sfx(T_SLAM, "clack", 0.9, 1.0); sfx(T_SLAM + 0.02, "tap", 0.5, 1.0)
    sfx(T_SLAM + 0.1, "zap", 0.5, 1.0); sfx(12.8, "grumble", 0.6, 1.0)
    # 5: rattle -> cracks spread -> hatch!
    for k in range(6):
        sfx(T_RATTLE0 + k * 0.08, "tink", 0.35, 1.6 + 0.1 * (k % 2))
    sfx(13.25, "blip", 0.4, 0.8)
    sfx(T_LIFTCUP0, "pop", 0.4, 1.2)
    sfx(CR4, "eggcrack", 0.9, 1.1); sfx(CR5, "eggcrack", 0.9, 1.2); sfx(CR6, "eggcrack", 0.9, 1.3)
    sfx(13.7, "wobble", 0.4, 1.4)
    sfx(T_HATCH, "pop", 1.0, 1.0); sfx(T_HATCH + 0.01, "eggcrack", 0.9, 0.9); sfx(T_HATCH + 0.03, "sproing", 0.5, 1.4)
    sfx(T_HATCH + 0.05, "gasp", 0.7, 1.0); sfx(T_HATCH + 0.08, "gasp", 0.5, 1.5)
    sfx(T_HATCH + 0.1, "chicken", 0.5, 1.7)
    sfx(T_CAP, "tink", 0.7, 1.4)
    sfx(T_HATCH + 0.35, "clatter", 0.5, 1.4)
    sfx(14.78, "peep", 0.6, 1.0); sfx(14.95, "peep", 0.5, 1.1)
    # 6: the chick thinks Grumpo is its mom
    sfx(T_HEART, "peep", 0.9, 1.0); sfx(T_HEART + 0.15, "peep", 0.8, 1.1); sfx(T_HEART + 0.05, "shine", 0.5, 1.3)
    sfx(T_CHOP0, "hop", 0.5, 1.8)
    sfx(T_CHEEK, "kiss", 0.6, 1.4)
    for k in range(4):
        sfx(T_CHEEK + 0.1 + k * 0.17, "peep", 0.55, 1.05 + 0.05 * (k % 2))
    sfx(T_CHEEK + 0.15, "rub_squeak", 0.4, 1.6)
    sfx(16.0, "laugh", 0.45, 1.8)
    sfx(T_PICK0 + 0.25, "pop", 0.4, 1.8)
    sfx(T_PICK1, "grumble", 0.5, 1.4)
    sfx(T_NOPE0, "laugh", 0.6, 1.7); sfx(T_NOPE0 + 0.35, "laugh", 0.4, 1.8)
    sfx(17.2, "peep", 0.6, 0.95)
    sfx(T_HOP2, "hop", 0.6, 1.6); sfx(T_HOP2 + 0.05, "whoosh", 0.4, 1.8)
    sfx(T_HEAD2, "tap", 0.5, 1.6); sfx(T_HEAD2 + 0.05, "peep", 0.8, 1.0); sfx(T_HEAD2 + 0.25, "peep", 0.6, 1.1)
    sfx(T_SIGH, "sigh", 0.9, 1.0)
    sfx(T_SOFT, "peep", 0.7, 1.05); sfx(T_SOFT + 0.15, "shine", 0.4, 1.4)
    sfx(18.65, "chicken", 0.4, 1.8)
    sfx(19.0, "laugh", 0.35, 1.9)
    sfx(19.35, "peep", 0.5, 1.15)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
