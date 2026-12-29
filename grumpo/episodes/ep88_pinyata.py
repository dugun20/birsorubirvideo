"""Grumpo & Nibbo — Episode 88: 1 pinata, 1 stick (backyard tree party, 60 fps).

1 thing, 2 people: a single donkey pinata hanging from a tree branch on a rope + pulley, and a single stick.
Structure C (role swap): first Grumpo is blindfolded and swings, Nibbo works the rope; then the roles swap.
Callback: both give their position away by laughing. Ending: the prize is worthless (the pinata is empty - a moth).
  0. Tug-of-war on the stick. Grumpo yanks it, Nibbo tumbles back next to the rope.
  1. Grumpo pulls the bandana over his eyes. Nibbo grabs the rope: every swing, the pinata zips up.
     Chop into the ground (twang!), sweep at the giggle (Nibbo ducks, Grumpo spins), wild swing hits the rope:
     Nibbo is twanged up to the pulley, the pinata drops onto Grumpo's head.
  2. Grumpo feels it, grins... and whacks his own head (Nibbo slid down, the pinata rose away). Bump.
  3. Grumpo sees the trick, swaps: bandana + stick onto Nibbo, spins him like a top, takes the rope.
  4. Grumpo yanks the pinata into the pulley (clonk) and laughs out loud; Nibbo follows the laugh and whacks him.
  5. Grumpo jumps, lets go of the rope, the pinata falls and he lands on it butt-first: SMASH.
  6. It is empty: a moth flutters out. Grumpo shakes the head piece: one empty wrapper drops on his head.
     The moth lands on his face. Sigh.
Hook: "1 piñata, 1 stick:" / "BLINDFOLD WAR!"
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




# ================================================================ EPISODE 88
rnd = random.Random(88)

GROUND = 1580.0
GY = GROUND - 22 - GR          # Grumpo centre y on the grass
NY = GROUND - 22 - NR          # Nibbo centre y
PX = 560.0                     # pulley 1 / pinata x
RX = 925.0                     # control rope x (pulley 2)
PULY = 1050.0                  # pulley axle y
STAKE = (RX, GROUND - 30)
P_REST, P_UP, P_TOP = 1215.0, 1100.0, 1082.0
P_HEAD = 1235.0
P_FLOOR = GROUND - 22 - 85.0
SL = 232.0                     # stick length

# ---- timeline
T_YANK = 1.25
T_NLAND = 1.62
T_BF = 1.75                    # blindfold down
T_ROPE = 2.2
T_WIND1, T_CHOP1, T_HIT1 = 2.35, 2.55, 2.78
T_LIFT1 = 2.55
T_LOWER1 = 3.3
T_GIG = 3.4
T_TURN = 3.85
T_TIP0, T_TIP1 = 4.0, 4.4
T_LIFT2 = 4.05
T_WIND2, T_SW2, T_SW2E = 4.42, 4.6, 4.8
T_SPIN0, T_SPIN1 = 4.8, 5.4
T_STAG = 5.65
T_SW3, T_TWANG = 5.66, 5.78
T_ONHEAD = 5.95
T_FEEL = 6.0
T_AHA = 6.2
T_WIND4, T_SELF = 6.32, 6.6
T_SLIDE0, T_SLIDE1 = 6.36, 7.05
T_BFUP = 7.0
T_SEE = 7.3
T_MAD = 7.5
T_GRABN = 7.95
T_BFFLY0, T_BFFLY1 = 8.0, 8.25
T_GIVE = 8.32
T_SPINN0, T_SPINN1 = 8.42, 9.05
T_GWALK0, T_GWALK1 = 9.0, 9.38
T_NREADY = 9.45
T_NWIND, T_NCHOP, T_NHIT = 9.52, 9.72, 9.9
T_GYANK, T_CLONK = 9.66, 9.78
T_LAUGH0, T_LAUGH1 = 9.95, 11.7
T_NTURN = 10.35
T_NTIP0, T_NTIP1 = 10.6, 11.3
T_NWIND2, T_NSW2, T_WHACK = 11.34, 11.55, 11.68
T_JUMP0, T_JUMP1 = 11.7, 12.45
T_PFALL0, T_PFALL1 = 11.74, 12.18
T_SMASH = 12.45
T_NBFUP = 12.95
T_GOFF0, T_GOFF1 = 13.2, 13.5
T_MOTH0 = 13.62
T_PICK0, T_PICK1 = 14.45, 14.8
T_SHAKE0, T_SHAKE1 = 14.95, 15.4
T_WRAP0, T_WRAP1 = 15.22, 15.75
T_MLAND = 15.95
T_SIGH = 16.45
DUR = 17.3


def kv(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(a, b, eio(seg(t, t0, t1)))
    return keys[-1][1]


def wob(t, t0, d, amp, f=40):
    k = t - t0
    if 0 <= k < d:
        return amp * math.sin(k * f) * (1 - k / d)
    return 0.0


# ---------------------------------------------------------------- pinata height
def pin_y(t):
    if t < T_LIFT1:
        return P_REST
    if t < T_LOWER1:
        return lerp(P_REST, P_UP, eout(seg(t, T_LIFT1, T_LIFT1 + 0.13)))
    if t < T_LIFT2:
        return lerp(P_UP, P_REST, eio(seg(t, T_LOWER1, T_LOWER1 + 0.4)))
    if t < T_TWANG + 0.02:
        return lerp(P_REST, P_UP, eout(seg(t, T_LIFT2, T_LIFT2 + 0.15)))
    if t < T_SLIDE0:
        p = seg(t, T_TWANG + 0.02, T_ONHEAD)
        return lerp(P_UP, P_HEAD, ein(p))
    if t < T_GRABN:
        return lerp(P_HEAD, P_UP, eout(seg(t, T_SLIDE0, T_SLIDE0 + 0.2)))
    if t < T_GYANK:
        p = seg(t, T_GRABN, T_GRABN + 0.22)
        y = lerp(P_UP, P_REST, ein(p))
        if p >= 1:
            y += -18 * math.sin(math.pi * seg(t, T_GRABN + 0.22, T_GRABN + 0.45))
        return y
    if t < T_PFALL0:
        p = seg(t, T_GYANK, T_CLONK)
        y = lerp(P_REST, P_TOP, ein(p) * 0.4 + 0.6 * p)
        if t >= T_CLONK:
            y = P_TOP + 18 * math.sin(math.pi * seg(t, T_CLONK, T_CLONK + 0.2))
            if t > T_CLONK + 0.2:
                y = P_TOP + 14
        return y
    p = seg(t, T_PFALL0, T_PFALL1)
    y = lerp(P_TOP + 14, P_FLOOR, p * p)
    if t >= T_PFALL1:
        y = P_FLOOR - 26 * math.sin(math.pi * seg(t, T_PFALL1, T_PFALL1 + 0.2))
    return y


def pin_x(t):
    x = PX
    # sway from the tug + every yank
    x += 10 * math.sin(t * 3.1) * (1 - seg(t, 0, 2.5)) + 4 * math.sin(t * 2.3)
    for t0, a in ((T_LIFT1, 14), (T_LIFT2, 12), (T_TWANG, 10), (T_CLONK, 18), (T_GRABN + 0.22, 10)):
        x += wob(t, t0, 0.9, a, 9)
    if T_ONHEAD <= t < T_SLIDE0 + 0.15:
        x = lerp(PX, 590, seg(t, T_TWANG, T_ONHEAD))
    return x


def pin_rot(t):
    r = 6 * math.sin(t * 3.1) * (1 - seg(t, 0, 2.5)) + 2 * math.sin(t * 2.3)
    for t0, a in ((T_LIFT1, 8), (T_LIFT2, 7), (T_CLONK, 14)):
        r += wob(t, t0, 0.9, a, 9)
    if T_ONHEAD <= t < T_SLIDE0:
        r = 12
    if t >= T_PFALL0:
        r = lerp(0, 25, seg(t, T_PFALL0, T_PFALL1))
    return r


# ---------------------------------------------------------------- characters
def g_x(t):
    return kv(t, [(0, 390), (T_TIP0, 390), (T_TIP1, 560), (T_SPIN1, 560), (T_STAG, 600), (T_GWALK0, 600),
                  (T_GWALK1, 845), (T_JUMP0, 845)])


def g_state(t):
    st = dict(x=g_x(t), y=GY, rot=0.0, sx=1.0, sy=1.0, face="smug", look=(0, 0), blind=None, red=0.0, bump=0.0)
    # blindfold: None = on forehead (start), "eyes", "fore", "gone"
    st["blind"] = "fore"
    if T_BF <= t < T_BFUP:
        st["blind"] = "eyes" if t >= T_BF + 0.12 else "fore"
    if t >= T_BFFLY0:
        st["blind"] = None
    # -------- faces & body
    if t < T_YANK:
        st["face"] = "push"
        st["rot"] = -5 + 4 * math.sin(t * 8)
        st["x"] -= 8 * math.sin(t * 8) * seg(t, 0, 0.3)
    elif t < T_BF:
        st["face"] = "smug"
        st["sx"], st["sy"] = squash(t, T_YANK, 0.3, 0.12)
    elif t < T_WIND1:
        st["face"] = "smug"
    elif t < T_HIT1:
        st["face"] = "push"
    elif t < T_HIT1 + 0.6:
        st["face"] = "shiver"
        k = t - T_HIT1
        st["sx"] = 1 + 0.07 * math.sin(k * 60) * (1 - k / 0.6)
        st["sy"] = 1 - 0.07 * math.sin(k * 60) * (1 - k / 0.6)
    elif t < T_TURN:
        st["face"] = "flat"
    elif t < T_SPIN0:
        st["face"] = "smug"
        if T_TIP0 <= t < T_TIP1:
            st["y"] -= abs(math.sin(math.pi * seg(t, T_TIP0, T_TIP1) * 3)) * 22
    elif t < T_SPIN1:
        p = seg(t, T_SPIN0, T_SPIN1)
        st["rot"] = 360 * eout(p)
        st["face"] = "yelp"
    elif t < T_SW3:
        st["face"] = "dazed"
        st["rot"] = 10 * math.sin(t * 9)
    elif t < T_ONHEAD:
        st["face"] = "push"
        st["rot"] = -8
    elif t < T_AHA:
        st["face"] = "yelp" if t < T_ONHEAD + 0.15 else "flat"
        st["sx"], st["sy"] = squash(t, T_ONHEAD, 0.3, 0.16)
    elif t < T_SELF:
        st["face"] = "grin"
    elif t < T_BFUP:
        st["face"] = "pain"
        st["sx"], st["sy"] = squash(t, T_SELF, 0.4, 0.3)
    elif t < T_SEE:
        st["face"] = "dazed"
    elif t < T_MAD:
        st["face"] = "track"
        st["look"] = (1, 0)
    elif t < T_GWALK0:
        st["face"] = "glare"
        st["red"] = 0.55 * seg(t, T_MAD, T_MAD + 0.3) * (1 - seg(t, 8.8, 9.0))
        st["sx"], st["sy"] = 1.03, 0.98
    elif t < T_GYANK:
        st["face"] = "smug"
    elif t < T_LAUGH0:
        st["face"] = "push"
        st["rot"] = 6
    elif t < T_WHACK:
        st["face"] = "laugh"
        st["sy"] = 1 + 0.045 * math.sin(t * 28)
        st["rot"] = 4 * math.sin(t * 14)
    if t >= T_SELF:
        st["bump"] = seg(t, T_SELF, T_SELF + 0.25)
    if t >= T_WHACK:
        p = seg(t, T_JUMP0, T_JUMP1)
        st["x"] = lerp(845, PX, eio(p))
        y_land = GROUND - 22 - 46 - GR
        st["y"] = lerp(GY, y_land, p) - 4 * 330 * p * (1 - p)
        st["rot"] = -40 * math.sin(math.pi * p)
        st["face"] = "yelp"
        if t < T_JUMP0 + 0.05:
            st["sx"], st["sy"] = 0.9, 1.1
        if t >= T_SMASH:
            st["x"], st["y"], st["rot"] = PX, y_land, 0
            st["sx"], st["sy"] = squash(t, T_SMASH, 0.4, 0.3)
            st["face"] = "squash" if t < T_SMASH + 0.3 else "dazed"
        if t >= T_GOFF0:
            q = seg(t, T_GOFF0, T_GOFF1)
            st["x"] = lerp(PX, 690, eio(q))
            st["y"] = lerp(y_land, GY, q) - 4 * 70 * q * (1 - q)
            st["face"] = "flat"
            if t >= T_GOFF1:
                st["sx"], st["sy"] = squash(t, T_GOFF1, 0.25, 0.12)
        if t >= T_MOTH0:
            mx, my = moth_pos(t)
            st["face"] = "track"
            dx, dy = mx - st["x"], my - (st["y"] - 20)
            d = math.hypot(dx, dy) + 1e-6
            st["look"] = (dx / d, dy / d)
        if T_PICK0 <= t < T_PICK1:
            st["rot"] = 14 * math.sin(math.pi * seg(t, T_PICK0, T_PICK1))
        if t >= T_MLAND:
            st["face"] = "cross"
        if t >= T_SIGH:
            st["face"] = "flat"
            st["sy"] = 1 - 0.05 * eio(seg(t, T_SIGH, T_SIGH + 0.5))
    return st


def n_x(t):
    return kv(t, [(0, 760), (T_YANK, 760), (T_NLAND, 860), (T_GRABN, 860)])


def n_state(t):
    st = dict(x=n_x(t), y=NY, rot=0.0, sx=1.0, sy=1.0, face="happy", look=(0, 0), blind=None, cheek=0.0)
    if t < T_YANK:
        st["face"] = "angry"
        st["rot"] = 7 + 4 * math.sin(t * 8)
        st["x"] += 7 * math.sin(t * 8) * seg(t, 0, 0.3)
    elif t < T_NLAND:
        p = seg(t, T_YANK, T_NLAND)
        st["y"] = NY - 130 * 4 * p * (1 - p)
        st["rot"] = 200 * p
        st["face"] = "gape"
    elif t < 1.95:
        st["sx"], st["sy"] = squash(t, T_NLAND, 0.3, 0.25)
        st["rot"] = 200 * (1 - eio(seg(t, T_NLAND, 1.9)))
        st["face"] = "dizzy"
    elif t < 2.1:
        st["face"] = "watch"
        st["look"] = (1, -0.6)
    elif t < T_LIFT1:
        st["face"] = "sly"
    elif t < T_GIG:
        st["face"] = "sly" if t < T_HIT1 else "giggle"
        st["sy"] = 1 - 0.06 * math.sin(math.pi * seg(t, T_LIFT1, T_LIFT1 + 0.15))
    elif t < 3.95:
        st["face"] = "laugh"
        st["sy"] = 1 + 0.05 * math.sin(t * 34)
    elif t < T_LIFT2 + 0.2:
        st["face"] = "wow"
    elif t < T_SW2:
        st["face"] = "sly"
    elif t < 5.1:
        # duck flat under the swing
        q = seg(t, T_SW2, T_SW2 + 0.08)
        r = seg(t, 4.95, 5.1)
        f = q * (1 - r)
        st["sy"] = 1 - 0.55 * f
        st["sx"] = 1 + 0.35 * f
        st["y"] = NY + NR * 0.55 * f
        st["face"] = "frozen"
    elif t < T_TWANG:
        st["face"] = "giggle"
    elif t < T_SLIDE0:
        p = seg(t, T_TWANG, T_TWANG + 0.25)
        st["x"] = lerp(860, 878, p)
        st["y"] = lerp(NY, 1160, eout(p))
        st["face"] = "gape" if t < T_TWANG + 0.3 else "frozen"
        st["sx"], st["sy"] = (0.9, 1.12) if p < 1 else (1, 1)
        st["cheek"] = 0.6
    elif t < T_SLIDE1:
        p = seg(t, T_SLIDE0, T_SLIDE1)
        st["x"] = lerp(878, 860, p)
        st["y"] = lerp(1160, NY, p ** 1.3)
        st["face"] = "wow" if t < T_SELF else "innocent"
        st["rot"] = 3 * math.sin(t * 30)
    elif t < T_GRABN:
        st["face"] = "innocent" if t < T_MAD else "gape"
        st["sx"], st["sy"] = squash(t, T_SLIDE1, 0.25, 0.15)
    # ---- act 2: Nibbo blindfolded
    if t >= T_GRABN:
        st["face"] = "gape"
        st["x"] = 860
    if t >= T_BFFLY1:
        st["blind"] = "eyes"
        st["face"] = "innocent"
    if t >= T_SPINN0:
        p = seg(t, T_SPINN0, T_SPINN1)
        st["x"] = lerp(860, 430, eout(p))
        st["rot"] = -720 * eout(p)
        st["y"] = NY - 12 * abs(math.sin(p * math.pi * 4)) * (1 - p)
        st["face"] = "frozen"
        if t >= T_SPINN1:
            st["rot"] = 14 * math.sin(t * 8) * (1 - seg(t, T_SPINN1, T_NREADY))
            st["face"] = "dizzy"
    if t >= T_NREADY:
        st["face"] = "angry"
        st["rot"] = 0
    if t >= T_NHIT:
        st["face"] = "frozen" if t < T_NHIT + 0.4 else "sulk"
        st["sx"], st["sy"] = squash(t, T_NHIT, 0.3, 0.12)
    if t >= T_NTURN:
        st["face"] = "sly"
    if T_NTIP0 <= t < T_NTIP1:
        p = seg(t, T_NTIP0, T_NTIP1)
        st["x"] = lerp(430, 520, p)
        st["y"] = NY - 30 * abs(math.sin(p * math.pi * 3))
    elif t >= T_NTIP1:
        st["x"] = 520
    if t >= T_NWIND2:
        st["face"] = "angry"
    if t >= T_WHACK:
        p = seg(t, T_WHACK + 0.02, 12.0)
        st["x"] = lerp(520, 330, eout(p))
        st["y"] = NY - 70 * 4 * p * (1 - p)
        st["face"] = "gape" if t < 12.3 else "watch"
        if t >= 12.0:
            st["sx"], st["sy"] = squash(t, 12.0, 0.25, 0.15)
    if t >= T_NBFUP:
        st["blind"] = "fore" if t >= T_NBFUP + 0.12 else "eyes"
        st["face"] = "wow"
    if t >= 13.25:
        q = seg(t, 13.25, 13.5)
        st["x"] = lerp(330, 352, q)
        st["y"] = NY - 30 * 4 * q * (1 - q)
    if t >= T_MOTH0:
        mx, my = moth_pos(t)
        dx, dy = mx - st["x"], my - st["y"]
        d = math.hypot(dx, dy) + 1e-6
        st["look"] = (dx / d, dy / d)
        st["face"] = "wow" if t < 14.4 else "watch"
    if t >= T_WRAP1:
        st["face"] = "sulk"
    if t >= T_SIGH + 0.2:
        st["face"] = "giggle" if t > 16.8 else "sulk"
    return st


# ---------------------------------------------------------------- stick
def stick_state(t, g, n):
    """H = front-hand grip, a = angle (deg, screen), k = projected length factor, holder."""
    gx, gy = g["x"], g["y"]
    nx, ny = n["x"], n["y"]
    if t < T_YANK:
        tug = 16 * math.sin(t * 8) * seg(t, 0, 0.3)
        return dict(H=(492 + tug, 1428), a=0, k=1.0, holder="both")
    if t < T_WIND1:
        q = eout(seg(t, T_YANK, T_YANK + 0.3))
        a = lerp(0, -62, q)
        return dict(H=(lerp(492, gx + 108, q), lerp(1428, gy - 2, q)), a=a, k=1.0, holder="g")
    if t < T_CHOP1:
        q = eio(seg(t, T_WIND1, T_CHOP1))
        return dict(H=(lerp(gx + 108, gx + 40, q), lerp(gy - 2, gy - 150, q)), a=lerp(-62, -128, q), k=1.0, holder="g")
    if t < T_HIT1:
        q = ein(seg(t, T_CHOP1, T_HIT1))
        return dict(H=(lerp(gx + 40, gx + 118, q), lerp(gy - 150, gy - 4, q)), a=lerp(-128, 46, q), k=1.0, holder="g")
    if t < T_TURN:
        a = 46 + 5 * math.sin((t - T_HIT1) * 60) * (1 - seg(t, T_HIT1, T_HIT1 + 0.6))
        if t > T_HIT1 + 0.7:
            q = eio(seg(t, T_HIT1 + 0.7, T_TURN))
            return dict(H=(gx + 118 - 10 * q, gy - 4 - 40 * q), a=lerp(46, -70, q), k=1.0, holder="g")
        return dict(H=(gx + 118, gy - 4), a=a, k=1.0, holder="g")
    if t < T_WIND2:
        return dict(H=(gx + 108, gy - 44 + 6 * math.sin(t * 10)), a=-70, k=1.0, holder="g")
    if t < T_SW2:
        q = eio(seg(t, T_WIND2, T_SW2))
        phi = lerp(-70, -175, q)
        return dict(H=(lerp(gx + 108, gx - 112, q), lerp(gy - 44, gy - 10, q)), a=phi, k=1.0, holder="g")
    if t < T_SW2E:
        q = seg(t, T_SW2, T_SW2E)
        phi = lerp(180, 0, q)                     # horizontal sweep: tip goes left -> right
        k = abs(math.cos(math.radians(phi)))
        a = 180 if math.cos(math.radians(phi)) < 0 else 0
        return dict(H=(lerp(gx - 112, gx + 118, q), gy - 10), a=a, k=max(k, 0.12), holder="g", sweep=True)
    if t < T_SPIN1:
        ang = g["rot"]
        hx, hy = rv(125, -10, ang)
        return dict(H=(gx + hx, gy + hy), a=ang, k=1.0, holder="g")
    if t < T_SW3:
        return dict(H=(gx + 112, gy - 30), a=-20 + 14 * math.sin(t * 9), k=1.0, holder="g")
    if t < T_ONHEAD:
        q = eout(seg(t, T_SW3, T_TWANG))
        return dict(H=(gx + 112, gy - 70), a=lerp(60, -22, q), k=1.0, holder="g")
    if t < T_WIND4:
        q = eio(seg(t, T_ONHEAD, T_ONHEAD + 0.3))
        return dict(H=(gx + 120, gy - 20), a=lerp(-22, -80, q), k=1.0, holder="g")
    if t < T_SELF:
        q = seg(t, T_WIND4, T_SELF)
        if q < 0.45:
            r = eio(q / 0.45)
            return dict(H=(gx + 120 - 30 * r, gy - 20 - 120 * r), a=lerp(-80, -30, r), k=1.0, holder="g")
        r = ein((q - 0.45) / 0.55)
        return dict(H=(gx + 90 + 20 * r, gy - 140 + 10 * r), a=lerp(-30, -178, r), k=1.0, holder="g")
    if t < T_GIVE:
        a = -178 + 6 * math.sin((t - T_SELF) * 50) * (1 - seg(t, T_SELF, T_SELF + 0.5))
        if t > T_SELF + 0.55:
            q = eio(seg(t, T_SELF + 0.55, T_SELF + 0.95))
            return dict(H=(gx + 110 + 6 * q, gy - 130 + 120 * q), a=lerp(-178, -100, q), k=1.0, holder="g")
        return dict(H=(gx + 110, gy - 130), a=a, k=1.0, holder="g")
    if t < T_SPINN0:
        q = eio(seg(t, T_GIVE, T_SPINN0))
        return dict(H=(lerp(gx + 116, nx - 70, q), lerp(gy - 10, ny - 20, q)), a=lerp(-100, -60, q), k=1.0, holder="g")
    # Nibbo holds it now
    if t < T_NWIND:
        ang = n["rot"]
        hx, hy = rv(-78, -30, ang)
        return dict(H=(nx + hx, ny + hy), a=-60 + ang, k=1.0, holder="n")
    if t < T_NCHOP:
        q = eio(seg(t, T_NWIND, T_NCHOP))
        return dict(H=(lerp(nx - 78, nx + 30, q), lerp(ny - 30, ny - 140, q)), a=lerp(-60, -125, q), k=1.0, holder="n")
    if t < T_NHIT:
        q = ein(seg(t, T_NCHOP, T_NHIT))
        return dict(H=(lerp(nx + 30, nx + 98, q), lerp(ny - 140, ny + 4, q)), a=lerp(-125, 42, q), k=1.0, holder="n")
    if t < T_NWIND2:
        a = 42 + 4 * math.sin((t - T_NHIT) * 60) * (1 - seg(t, T_NHIT, T_NHIT + 0.4))
        if t > T_NHIT + 0.5:
            q = eio(seg(t, T_NHIT + 0.5, T_NHIT + 0.9))
            a = lerp(42, -55, q)
            return dict(H=(nx + 98 - 10 * q, ny + 4 - 40 * q), a=a, k=1.0, holder="n")
        return dict(H=(nx + 98, ny + 4), a=a, k=1.0, holder="n")
    if t < T_NSW2:
        q = eio(seg(t, T_NWIND2, T_NSW2))
        return dict(H=(lerp(nx + 88, nx - 92, q), lerp(ny - 36, ny - 10, q)), a=lerp(-55, -175, q), k=1.0, holder="n")
    if t < T_WHACK:
        q = seg(t, T_NSW2, T_WHACK)
        phi = lerp(180, 0, q)
        k = abs(math.cos(math.radians(phi)))
        a = 180 if math.cos(math.radians(phi)) < 0 else 0
        return dict(H=(lerp(nx - 92, nx + 92, q), ny - 10), a=a, k=max(k, 0.12), holder="n", sweep=True)
    if t < T_NBFUP:
        a = 0 + 4 * math.sin((t - T_WHACK) * 50) * (1 - seg(t, T_WHACK, T_WHACK + 0.4))
        if t > 12.1:
            q = eio(seg(t, 12.1, 12.5))
            return dict(H=(nx + 96 - 6 * q, ny - 10 + 30 * q), a=lerp(0, 55, q), k=1.0, holder="n")
        return dict(H=(nx + 96, ny - 10), a=a, k=1.0, holder="n")
    # leaned on the ground at Nibbo's side
    return dict(H=(n["x"] - 100, NY + 40), a=-80, k=1.0, holder=None)


def stick_pts(s):
    a = math.radians(s["a"])
    ux, uy = math.cos(a), math.sin(a)
    H = s["H"]
    L = SL * s["k"]
    tip = (H[0] + ux * (L - 40), H[1] + uy * (L - 40))
    butt = (H[0] - ux * 40 * s["k"], H[1] - uy * 40 * s["k"])
    H2 = (H[0] - ux * 34 * s["k"], H[1] - uy * 34 * s["k"])
    return butt, tip, H2


def stick_tip(s):
    return stick_pts(s)[1]


def stick_svg(s, t):
    butt, tip, _ = stick_pts(s)
    o = [f'<line x1="{butt[0]:.1f}" y1="{butt[1]:.1f}" x2="{tip[0]:.1f}" y2="{tip[1]:.1f}" stroke="{OL}" stroke-width="27" stroke-linecap="round"/>',
         f'<line x1="{butt[0]:.1f}" y1="{butt[1]:.1f}" x2="{tip[0]:.1f}" y2="{tip[1]:.1f}" stroke="#e6b46a" stroke-width="16" stroke-linecap="round"/>']
    # spiral ribbon stripes
    cols = ["#ff4f8a", "#3ac6c0", "#ffd23c"]
    n = 8
    for k in range(n):
        f0 = 0.08 + k / n * 0.9
        f1 = f0 + 0.045
        x0, y0 = lerp(butt[0], tip[0], f0), lerp(butt[1], tip[1], f0)
        x1, y1 = lerp(butt[0], tip[0], f1), lerp(butt[1], tip[1], f1)
        o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{cols[k%3]}" stroke-width="16" stroke-linecap="butt"/>')
    o.append(f'<line x1="{lerp(butt[0],tip[0],0.1):.1f}" y1="{lerp(butt[1],tip[1],0.1)-4:.1f}" x2="{lerp(butt[0],tip[0],0.9):.1f}" y2="{lerp(butt[1],tip[1],0.9)-4:.1f}" stroke="#fff6dc" stroke-width="3" opacity="0.6" stroke-linecap="round"/>')
    # tassels at the butt
    for k, c in enumerate(("#ff4f8a", "#ffd23c", "#3ac6c0")):
        sw = 14 * math.sin(t * 7 + k)
        o.append(f'<path d="M{butt[0]:.1f} {butt[1]:.1f} q{-10+k*10+sw:.1f} 30 {-16+k*16+sw*1.4:.1f} 52" fill="none" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
                 f'<path d="M{butt[0]:.1f} {butt[1]:.1f} q{-10+k*10+sw:.1f} 30 {-16+k*16+sw*1.4:.1f} 52" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>')
    if s["k"] < 0.4:
        o.append(f'<circle cx="{tip[0]:.1f}" cy="{tip[1]:.1f}" r="15" fill="#c8904a" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def swish(s, t, t0, t1, flip=False):
    """motion arc for a sweep."""
    p = seg(t, t0, t1 + 0.12)
    if p <= 0 or p >= 1:
        return ""
    tip = stick_tip(s)
    H = s["H"]
    op = math.sin(math.pi * p)
    return (f'<path d="M{H[0]-230:.1f} {H[1]-4:.1f} Q {H[0]:.1f} {H[1]+50:.1f} {H[0]+260:.1f} {H[1]-4:.1f}" fill="none" stroke="#ffffff" stroke-width="16" stroke-linecap="round" opacity="{0.55*op:.2f}"/>'
            f'<path d="M{H[0]-200:.1f} {H[1]+20:.1f} Q {H[0]:.1f} {H[1]+66:.1f} {H[0]+230:.1f} {H[1]+20:.1f}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{0.45*op:.2f}"/>')


# ---------------------------------------------------------------- hands
def g_hands(t, g, s, n):
    if t >= T_GIVE and t < T_SPINN0:
        b, tip, H2 = stick_pts(s)
        return [s["H"]]
    if s["holder"] in ("g", "both"):
        b, tip, H2 = stick_pts(s)
        hs = [s["H"], H2]
        if T_BF - 0.15 <= t < T_BF + 0.25 and s["holder"] == "g":
            # free hand pulls the blindfold down
            q = seg(t, T_BF - 0.15, T_BF + 0.12)
            hs = [s["H"], (g["x"] - 70, lerp(g["y"] - 90, g["y"] - 20, eio(q)))]
        if T_FEEL <= t < T_WIND4:
            q = seg(t, T_FEEL, T_FEEL + 0.15)
            hs = [s["H"], (lerp(g["x"] - 80, g["x"] - 40, q), g["y"] - GR - 10 + 8 * math.sin(t * 22))]
        if T_BFUP <= t < T_BFUP + 0.3:
            hs = [s["H"], (g["x"] - 60, lerp(g["y"] - 10, g["y"] - 80, seg(t, T_BFUP, T_BFUP + 0.25)))]
        return hs
    if T_GRABN <= t < T_GIVE:
        return [(n["x"] - 60, n["y"] - 10), (g["x"] - 70, g["y"] - 60)]
    if t >= T_GWALK1 - 0.05 and t < T_WHACK:
        return [(RX - 6, 1350 + (8 if T_GYANK <= t < T_CLONK + 0.1 else 0)), (RX - 4, 1410 + (40 * seg(t, T_GYANK, T_CLONK) if t < T_LAUGH0 else 30))]
    if T_WHACK <= t < T_JUMP1:
        return [(g["x"] - 120, g["y"] - 120), (g["x"] + 120, g["y"] - 120)]
    if t >= T_PICK0:
        return head_piece_hands(t, g)
    return []


def n_hands(t, n, s):
    if t < T_YANK:
        b, tip, H2 = stick_pts(s)
        return [(lerp(s["H"][0], tip[0], 0.82), s["H"][1]), (lerp(s["H"][0], tip[0], 0.94), s["H"][1])]
    if T_ROPE <= t < T_GRABN:
        dn = 0
        if T_LIFT1 <= t < T_LOWER1:
            dn = 34 * eout(seg(t, T_LIFT1, T_LIFT1 + 0.13))
        elif T_LIFT2 <= t < T_TWANG:
            dn = 34 * eout(seg(t, T_LIFT2, T_LIFT2 + 0.15))
        if t < T_ROPE + 0.15:
            q = eout(seg(t, T_ROPE, T_ROPE + 0.15))
            return [(lerp(n["x"] + 40, RX - 8, q), lerp(n["y"] + 20, n["y"] - 60, q)), (lerp(n["x"] + 50, RX - 6, q), lerp(n["y"] + 30, n["y"] - 10, q))]
        if t >= T_TWANG:
            return [(RX - 6, n["y"] - 80), (RX - 4, n["y"] - 30)]
        return [(RX - 8, n["y"] - 60 + dn), (RX - 6, n["y"] - 10 + dn)]
    if s["holder"] == "n":
        b, tip, H2 = stick_pts(s)
        return [s["H"], H2]
    if t >= T_NBFUP and t < T_NBFUP + 0.3:
        return [(n["x"] - 40, lerp(n["y"] - 20, n["y"] - 70, seg(t, T_NBFUP, T_NBFUP + 0.2)))]
    return []


# ---------------------------------------------------------------- props
PCOL = ["#ff5fa2", "#ffd23c", "#3ac6c0", "#ff8a3a", "#9b6bff"]


def stripes_clip(ctx, shape):
    cid = ctx.uid("pc")
    ctx.defs.append(f'<clipPath id="{cid}">{shape}</clipPath>')
    o = [f'<g clip-path="url(#{cid})">']
    for k in range(16):
        y = -150 + k * 18
        c = PCOL[k % 5]
        o.append(f'<rect x="-140" y="{y}" width="300" height="19" fill="{c}"/>')
        zz = " ".join(f"l6 9 l6 -9" for _ in range(26))
        o.append(f'<path d="M-140 {y+18} {zz}" fill="none" stroke="#ffffff" stroke-width="2.5" opacity="0.55"/>')
    o.append('</g>')
    return "".join(o)


BODY = '<rect x="-82" y="-42" width="150" height="84" rx="38"/>'
HEADS = '<path d="M34 -30 L58 -86 Q 70 -118 104 -108 Q 140 -96 132 -66 Q 126 -48 100 -52 L 72 -6Z"/>'
LEGS = [(-64, 36), (-36, 38), (16, 38), (42, 36)]


def pinata_svg(ctx, x, y, rot, t, s=1.0, nohead=False, squashed=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f} {s*(1-squashed*0.6):.3f})">']
    # legs
    for k, (lx, ly) in enumerate(LEGS):
        o.append(f'<rect x="{lx-11}" y="{ly}" width="22" height="46" rx="6" fill="{PCOL[(k+1)%5]}" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{lx-11} {ly+40} l4 8 l4 -8 l4 8 l4 -8 l4 8" fill="none" stroke="#fff" stroke-width="2.5"/>')
    # tail fringe
    for k, c in enumerate(("#ff5fa2", "#ffd23c", "#3ac6c0")):
        sw = 8 * math.sin(t * 6 + k)
        o.append(f'<path d="M-80 -10 q{-30+sw:.1f} {10+k*8} {-34+sw:.1f} {36+k*8}" fill="none" stroke="{OL}" stroke-width="11" stroke-linecap="round"/>'
                 f'<path d="M-80 -10 q{-30+sw:.1f} {10+k*8} {-34+sw:.1f} {36+k*8}" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/>')
    if not nohead:
        # ears
        for ex, ea, c in ((86, -20, "#ff8a3a"), (104, 10, "#ffd23c")):
            o.append(f'<g transform="translate({ex} -104) rotate({ea + 6*math.sin(t*5):.1f})"><ellipse cx="0" cy="-26" rx="13" ry="30" fill="{c}" stroke="{OL}" stroke-width="5"/>'
                     '<ellipse cx="0" cy="-24" rx="6" ry="18" fill="#ffb6d0"/></g>')
        o.append(f'<path d="M34 -30 L58 -86 Q 70 -118 104 -108 Q 140 -96 132 -66 Q 126 -48 100 -52 L 72 -6Z" fill="#ffffff"/>')
        o.append(stripes_clip(ctx, HEADS))
        o.append(f'<path d="M34 -30 L58 -86 Q 70 -118 104 -108 Q 140 -96 132 -66 Q 126 -48 100 -52 L 72 -6Z" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
        o.append(f'<ellipse cx="124" cy="-74" rx="19" ry="16" fill="#ffc2d6" stroke="{OL}" stroke-width="5"/>'
                 f'<circle cx="130" cy="-78" r="3.5" fill="{OL}"/>'
                 f'<circle cx="96" cy="-88" r="8" fill="{OL}"/><circle cx="98" cy="-91" r="3" fill="#fff"/>'
                 '<path d="M114 -62 q8 6 16 2" fill="none" stroke="#221c2e" stroke-width="3.5" stroke-linecap="round"/>')
        # fringe mane
        for k in range(5):
            o.append(f'<path d="M{60+k*8} {-96+k*-3} l-12 -14" stroke="{PCOL[k%5]}" stroke-width="7" stroke-linecap="round"/>')
    # body
    o.append(f'<rect x="-82" y="-42" width="150" height="84" rx="38" fill="#ffffff"/>')
    o.append(stripes_clip(ctx, BODY))
    o.append(f'<rect x="-82" y="-42" width="150" height="84" rx="38" fill="none" stroke="{OL}" stroke-width="6"/>')
    o.append('<path d="M-60 -30 q30 -10 60 -6" fill="none" stroke="#fff" stroke-width="6" opacity="0.5" stroke-linecap="round"/>')
    if nohead:
        o.append(f'<ellipse cx="50" cy="-24" rx="16" ry="20" fill="#3a2440" stroke="{OL}" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def head_piece_svg(ctx, x, y, rot, t):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><g transform="translate(-86 70)">']
    for ex, ea, c in ((86, -20, "#ff8a3a"), (104, 10, "#ffd23c")):
        o.append(f'<g transform="translate({ex} -104) rotate({ea:.1f})"><ellipse cx="0" cy="-26" rx="13" ry="30" fill="{c}" stroke="{OL}" stroke-width="5"/>'
                 '<ellipse cx="0" cy="-24" rx="6" ry="18" fill="#ffb6d0"/></g>')
    o.append('<path d="M34 -30 L58 -86 Q 70 -118 104 -108 Q 140 -96 132 -66 Q 126 -48 100 -52 L 72 -6Z" fill="#ffffff"/>')
    o.append(stripes_clip(ctx, HEADS))
    o.append(f'<path d="M34 -30 L58 -86 Q 70 -118 104 -108 Q 140 -96 132 -66 Q 126 -48 100 -52 L 72 -6Z" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<ellipse cx="53" cy="-18" rx="22" ry="11" fill="#3a2440" stroke="{OL}" stroke-width="5" transform="rotate(-30 53 -18)"/>')
    o.append(f'<ellipse cx="124" cy="-74" rx="19" ry="16" fill="#ffc2d6" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M89 -88 l14 0" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>'
             '<path d="M112 -60 q8 -5 16 0" fill="none" stroke="#221c2e" stroke-width="3.5" stroke-linecap="round"/>')
    o.append('</g></g>')
    return "".join(o)


def wreck_svg(ctx, t):
    """flattened pinata body under/after the smash."""
    p = seg(t, T_SMASH, T_SMASH + 0.15)
    x, y = PX, GROUND - 22 - 30
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale(1.3)">']
    shape = '<path d="M-130 20 Q -140 -24 -80 -34 L -50 -20 L -20 -40 L 10 -22 L 40 -42 L 70 -20 L 110 -30 Q 150 -16 132 20Z"/>'
    o.append('<path d="M-130 20 Q -140 -24 -80 -34 L -50 -20 L -20 -40 L 10 -22 L 40 -42 L 70 -20 L 110 -30 Q 150 -16 132 20Z" fill="#fff"/>')
    o.append(stripes_clip(ctx, shape))
    o.append(f'<path d="M-130 20 Q -140 -24 -80 -34 L -50 -20 L -20 -40 L 10 -22 L 40 -42 L 70 -20 L 110 -30 Q 150 -16 132 20Z" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M-50 -14 L -20 -30 L 10 -14 L 40 -32 L 70 -14 Q 10 6 -50 -14Z" fill="#3a2440" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    # flattened legs sticking out
    for k, (lx, a) in enumerate(((-120, -40), (-70, 200), (90, 30), (130, -150))):
        o.append(f'<g transform="translate({lx} 14) rotate({a})"><rect x="-10" y="0" width="20" height="40" rx="6" fill="{PCOL[k%5]}" stroke="{OL}" stroke-width="5"/></g>')
    o.append('</g>')
    return "".join(o)


def blindfold_g(x, y, s, rot, sx, sy, pos):
    """red bandana over Grumpo's eyes ('eyes') or pushed up on the forehead ('fore')."""
    yy = 16 if pos == "eyes" else -80
    h = 50 if pos == "eyes" else 40
    w = 136 if pos == "eyes" else 118
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    o.append(f'<path d="M{-w} {yy-h/2+4} Q 0 {yy-h/2-8} {w} {yy-h/2+4} L {w} {yy+h/2-2} Q 0 {yy+h/2+10} {-w} {yy+h/2-2}Z" fill="#e8303a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    for k in range(7):
        px = -100 + k * 34
        o.append(f'<circle cx="{px}" cy="{yy + (6 if k%2 else -6)}" r="5" fill="#fff" opacity="0.85"/>')
    o.append(f'<path d="M{-w+10} {yy-h/2+10} Q 0 {yy-h/2-2} {w-10} {yy-h/2+10}" fill="none" stroke="#ff7a7e" stroke-width="5" stroke-linecap="round"/>')
    # knot + tails on the left side
    o.append(f'<circle cx="{-w+4}" cy="{yy}" r="15" fill="#c8202a" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{-w} {yy+4} q-34 10 -44 36 l18 2 q8 -20 30 -28z" fill="#e8303a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{-w} {yy} q-40 -8 -54 10 l14 10 q14 -12 40 -12z" fill="#e8303a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def blindfold_n(x, y, r, rot, sx, sy, pos):
    f = r / 48 * 1.05
    yy = -4 if pos == "eyes" else -34
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    w = 47 if pos == "eyes" else 38
    o.append(f'<path d="M{-w} {yy-9} Q 0 {yy-13} {w} {yy-9} L {w} {yy+9} Q 0 {yy+13} {-w} {yy+9}Z" fill="#e8303a" stroke="#3d2a12" stroke-width="2.6" stroke-linejoin="round"/>')
    for k in range(5):
        o.append(f'<circle cx="{-26 + k*13}" cy="{yy + (2.5 if k%2 else -2.5)}" r="2" fill="#fff" opacity="0.85"/>')
    o.append(f'<circle cx="{w-2}" cy="{yy}" r="6" fill="#c8202a" stroke="#3d2a12" stroke-width="2.2"/>'
             f'<path d="M{w} {yy+2} q14 4 18 15 l-7 1 q-3 -8 -12 -11z M{w} {yy} q16 -4 22 4 l-6 4 q-6 -5 -16 -5z" fill="#e8303a" stroke="#3d2a12" stroke-width="2.2" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def bump_svg(x, y, s, rot, p):
    if p <= 0:
        return ""
    sc = (eback(min(1, p)) if p < 1 else 1) * 0.72
    bx, by = rv(-24, -GR + 14, rot)
    return (f'<g transform="translate({x+bx:.1f} {y+by:.1f}) rotate({rot:.1f}) scale({sc:.2f})">'
            f'<ellipse cx="0" cy="-12" rx="34" ry="26" fill="#a47cf0" stroke="{OL}" stroke-width="6"/>'
            '<ellipse cx="-10" cy="-22" rx="10" ry="6" fill="#d8c4ff" opacity="0.8"/></g>')


def moth_pos(t):
    if t < T_MOTH0:
        return PX, GROUND - 40
    k = t - T_MOTH0
    if t < 14.0:
        p = seg(t, T_MOTH0, 14.0)
        return PX + 30 * math.sin(p * 9), lerp(GROUND - 50, 1300, eout(p))
    if t < 15.5:
        p = seg(t, 14.0, 15.5)
        a = -math.pi / 2 + p * 2 * math.pi * 1.1
        cx, cy = 560, 1300
        return cx + 170 * math.cos(a) + 18 * math.sin(k * 11), cy + 90 * math.sin(a) + 14 * math.sin(k * 13)
    p = seg(t, 15.5, T_MLAND)
    a = -math.pi / 2 + 2 * math.pi * 1.1
    sx, sy = 560 + 170 * math.cos(a), 1300 + 90 * math.sin(a)
    if t >= T_MLAND:
        return 690 + 1.5 * math.sin(t * 3), GY + 46
    return lerp(sx, 690, eio(p)) + 14 * math.sin(k * 11) * (1 - p), lerp(sy, GY + 46, eio(p)) - 40 * math.sin(math.pi * p)


def moth_svg(t):
    if t < T_MOTH0 + 0.05:
        return ""
    x, y = moth_pos(t)
    landed = t >= T_MLAND
    fl = 0.35 if landed else abs(math.sin(t * 34))
    sc = 1.0 if t > T_MOTH0 + 0.25 else seg(t, T_MOTH0, T_MOTH0 + 0.25)
    if landed:
        fl = 0.55 + 0.45 * abs(math.sin(t * 2.5))
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({1.4*sc:.2f})">'
            f'<g transform="scale(1 {0.25+0.75*fl:.2f})"><path d="M0 0 Q -34 -42 -50 -14 Q -46 10 0 4Z" fill="#c9b79a" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M0 0 Q 34 -42 50 -14 Q 46 10 0 4Z" fill="#c9b79a" stroke="{OL}" stroke-width="4"/>'
            '<circle cx="-28" cy="-14" r="6" fill="#a8946f"/><circle cx="28" cy="-14" r="6" fill="#a8946f"/></g>'
            f'<ellipse cx="0" cy="4" rx="8" ry="16" fill="#8a7658" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M-3 -10 q-8 -14 -16 -16 M3 -10 q8 -14 16 -16" fill="none" stroke="{OL}" stroke-width="3" stroke-linecap="round"/>'
            '<circle cx="-3" cy="-4" r="2" fill="#221c2e"/><circle cx="3" cy="-4" r="2" fill="#221c2e"/></g>')


def wrapper_svg(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<path d="M-36 -14 L -14 -6 L -14 6 L -36 14 Q -40 0 -36 -14Z M36 -14 L 14 -6 L 14 6 L 36 14 Q 40 0 36 -14Z" fill="#ff6fa8" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-14 -6 Q 0 -2 14 -6 L 14 6 Q 0 2 -14 6Z" fill="#ffd0e2" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            '<path d="M-28 -6 l8 4 M28 -6 l-8 4" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>')


def wrapper_pos(t, g):
    p = seg(t, T_WRAP0, T_WRAP1)
    hx, hy = head_piece_pos(t, g)[:2]
    x0, y0 = hx, hy + 30
    x1, y1 = g["x"] - 10, g["y"] - GR * g["sy"] - 6
    x = lerp(x0, x1, p) + 40 * math.sin(p * 9) * (1 - p)
    y = lerp(y0, y1, p)
    rot = 40 * math.sin(p * 8) * (1 - p)
    return x, y, rot


HP_REST = (792.0, GROUND - 22 - 40)


def head_piece_pos(t, g):
    """position + rotation of the detached donkey head."""
    if t < T_SMASH:
        return None
    if t < T_SMASH + 0.5:
        p = seg(t, T_SMASH, T_SMASH + 0.45)
        x = lerp(PX + 90, HP_REST[0], p)
        y = lerp(GROUND - 120, HP_REST[1], p) - 4 * 180 * p * (1 - p)
        return x, y, 540 * p
    if t < T_PICK0:
        return HP_REST[0], HP_REST[1], 0
    if t < T_PICK1:
        q = eio(seg(t, T_PICK0, T_PICK1))
        return lerp(HP_REST[0], g["x"] + 120, q), lerp(HP_REST[1], g["y"] - 215, q), lerp(0, 160, q)
    sh = 0.0
    if T_SHAKE0 <= t < T_SHAKE1:
        sh = 1.0
    return g["x"] + 120 + 16 * math.sin(t * 40) * sh, g["y"] - 215 + 10 * math.sin(t * 52) * sh, 160 + 10 * math.sin(t * 40) * sh


def head_piece_hands(t, g):
    hp = head_piece_pos(t, g)
    if hp is None:
        return []
    x, y, r = hp
    if t < T_PICK0 + 0.12:
        q = seg(t, T_PICK0 - 0.1, T_PICK0 + 0.12)
        return [(lerp(g["x"] + 100, x - 30, q), lerp(g["y"] + 20, y + 10, q))]
    return [(x - 50, y + 20), (x + 30, y + 50)]


# ---------------------------------------------------------------- world
LEAVES = [(rnd.uniform(-200, 1300), rnd.uniform(380, 1000), rnd.uniform(0.7, 1.2), rnd.uniform(0, 6.28)) for _ in range(46)]
FALL = [(rnd.uniform(420, 980), rnd.uniform(0, 6.28), rnd.uniform(0.8, 1.2)) for _ in range(7)]
BITS = [(rnd.uniform(-1, 1), rnd.uniform(0.5, 1.0), rnd.choice(PCOL), rnd.uniform(0, 360)) for _ in range(26)]
ROCKS = [(rnd.uniform(-200, 1300), rnd.uniform(GROUND + 120, GROUND + 520), rnd.uniform(22, 48)) for _ in range(11)]


def world_back(t, cx):
    o = [f'<rect x="-1500" y="-600" width="4500" height="{GROUND+700:.0f}" fill="url(#sky2)"/>']
    o.append(f'<g transform="translate({cx*0.92:.1f} 0)">' + sun(320 - 540, 760) + '</g>')
    o.append(f'<g transform="translate({cx*0.85:.1f} 0)">')
    for k, (x, y, s) in enumerate([(-300, 700, 0.8), (150, 820, 0.65), (520, 690, 0.9)]):
        o.append(cloud(x - 540 + 14 * math.sin(t * 0.3 + k) + t * 6, y, s))
    o.append('</g>')
    o.append(f'<g transform="translate({cx*0.35:.1f} 0)">' + hills(-900, 1400, GROUND - 190) + '</g>')
    # wooden fence
    fy = GROUND - 30
    for x in range(-260, 1500, 70):
        o.append(f'<path d="M{x} {fy} V{fy-170} l26 -26 l26 26 V{fy}Z" fill="#f0e2c4" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M{x+8} {fy-160} V{fy-10}" stroke="#d8c6a0" stroke-width="6"/>')
    o.append(f'<rect x="-300" y="{fy-130}" width="1900" height="22" fill="#e4d2ae" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-300" y="{fy-60}" width="1900" height="22" fill="#e4d2ae" stroke="{OL}" stroke-width="5"/>')
    o.append(bush_big(1060, GROUND - 30, 0.75) + bush_big(-120, GROUND - 30, 0.6))
    # balloons tied to the fence
    for k, (bx, by, c) in enumerate(((1015, 1210, "#ff5fa2"), (1065, 1170, "#3ac6c0"), (1110, 1225, "#ffd23c"))):
        sw = 8 * math.sin(t * 1.7 + k)
        o.append(f'<path d="M{bx+sw:.1f} {by+50} Q {bx-10} {by+140} 1060 {GROUND-160}" fill="none" stroke="{OL}" stroke-width="3"/>'
                 f'<ellipse cx="{bx+sw:.1f}" cy="{by:.1f}" rx="38" ry="48" fill="{c}" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{bx+sw-12:.1f}" cy="{by-18:.1f}" rx="9" ry="14" fill="#fff" opacity="0.55"/>'
                 f'<path d="M{bx+sw-6:.1f} {by+48} l6 10 l6 -10z" fill="{c}" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def tree_svg(t, shake):
    o = []
    # canopy behind (top)
    for (x, y, s, ph) in LEAVES:
        if y > 900 and x > 1000:
            continue
        r = 70 * s
        sw = 3 * math.sin(t * 1.2 + ph) + shake * math.sin(t * 50 + ph)
        o.append(f'<circle cx="{x+sw:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#4f9e4c" stroke="{OL}" stroke-width="6"/>')
    for (x, y, s, ph) in LEAVES:
        if y > 900 and x > 1000:
            continue
        r = 70 * s
        sw = 3 * math.sin(t * 1.2 + ph) + shake * math.sin(t * 50 + ph)
        o.append(f'<circle cx="{x+sw:.1f}" cy="{y:.1f}" r="{r-4:.1f}" fill="#5aa957"/>'
                 f'<circle cx="{x+sw-r*0.3:.1f}" cy="{y-r*0.3:.1f}" r="{r*0.35:.1f}" fill="#79c46d"/>')
    # trunk
    o.append(f'<path d="M30 {GROUND-20} Q 70 {GROUND-90} 70 {GROUND-260} L 80 700 L 210 700 L 214 {GROUND-260} Q 220 {GROUND-80} 280 {GROUND-20}Z" fill="#9a6440" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M180 720 L 184 {GROUND-260} Q 190 {GROUND-80} 250 {GROUND-20} L 280 {GROUND-20} Q 220 {GROUND-80} 214 {GROUND-260} L 210 720Z" fill="#7a4a2e"/>')
    for k in range(9):
        y = 760 + k * 92
        o.append(f'<path d="M{100+(k%3)*24} {y} q10 30 0 60" fill="none" stroke="#6a3e24" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="150" cy="1300" rx="18" ry="26" fill="#4a2a18" stroke="{OL}" stroke-width="5"/>')
    # branch (pinata beam)
    by = PULY - 36
    bsh = 3 * shake * math.sin(t * 46)
    o.append(f'<path d="M200 {by-40} Q 600 {by-30+bsh:.1f} 1090 {by-6+bsh*1.5:.1f} L 1094 {by+30+bsh*1.5:.1f} Q 600 {by+18+bsh:.1f} 200 {by+34}Z" fill="#9a6440" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M220 {by+20} Q 600 {by+8+bsh:.1f} 1090 {by+20+bsh*1.5:.1f}" fill="none" stroke="#7a4a2e" stroke-width="12"/>')
    o.append(f'<path d="M260 {by-24} Q 600 {by-18+bsh:.1f} 1000 {by-6+bsh:.1f}" fill="none" stroke="#c08a5e" stroke-width="5" stroke-linecap="round" opacity="0.7"/>')
    # treehouse on the trunk (high, partly under the title)
    hx, hy = 20, 640
    o.append(f'<rect x="{hx}" y="{hy}" width="330" height="190" fill="#e08a4a" stroke="{OL}" stroke-width="7"/>')
    for k in range(1, 6):
        o.append(f'<path d="M{hx} {hy+k*32} h330" stroke="#c06a34" stroke-width="4"/>')
    o.append(f'<path d="M{hx-30} {hy+4} L {hx+165} {hy-140} L {hx+360} {hy+4}Z" fill="#d8443a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<rect x="{hx+200}" y="{hy+46}" width="90" height="80" rx="10" fill="#bfe8ff" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{hx+245} {hy+46} v80 M{hx+200} {hy+86} h90" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{hx-20}" y="{hy+186}" width="390" height="24" fill="#b0764a" stroke="{OL}" stroke-width="6"/>')
    # rope ladder down the trunk side
    lx = 250
    for side in (lx, lx + 60):
        o.append(f'<path d="M{side} {hy+208} Q {side+4} {hy+500} {side} {GROUND-150}" fill="none" stroke="#c9a46a" stroke-width="6"/>')
    for k in range(9):
        y = hy + 260 + k * 76
        if y > GROUND - 160:
            break
        o.append(f'<rect x="{lx-8}" y="{y}" width="76" height="14" rx="5" fill="#a8744a" stroke="{OL}" stroke-width="4"/>')
    # bunting under the branch
    for (xa, xb) in ((300, 500), (630, 880)):
        o.append(f'<path d="M{xa} {by+24} Q {(xa+xb)/2} {by+70} {xb} {by+24}" fill="none" stroke="{OL}" stroke-width="3"/>')
        n = 6
        for k in range(1, n):
            f = k / n
            x = lerp(xa, xb, f)
            y = by + 24 + 4 * 46 * f * (1 - f)
            o.append(f'<path d="M{x-14:.1f} {y:.1f} L {x+14:.1f} {y:.1f} L {x:.1f} {y+30:.1f}Z" fill="{PCOL[(k+xa)%5]}" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>')
    return "".join(o)


def pulley(x, y, t, spin):
    a = spin
    return (f'<rect x="{x-8}" y="{y-44}" width="16" height="40" fill="#8b96a4" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="{x}" cy="{y}" r="22" fill="#aab4c0" stroke="{OL}" stroke-width="5"/>'
            f'<line x1="{x-16*math.cos(a):.1f}" y1="{y-16*math.sin(a):.1f}" x2="{x+16*math.cos(a):.1f}" y2="{y+16*math.sin(a):.1f}" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="{x}" cy="{y}" r="6" fill="{OL}"/>')


def rope_line(pts, w=7):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="{w+5}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="#e8cf9a" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def ropes(t, n_hands_pts, g_hands_pts, py, px, prot, grumpo_holds):
    o = []
    top = (PX + 22, PULY)
    # beam rope between the pulleys
    o.append(rope_line([(PX, PULY - 22), (RX, PULY - 22)], 6))
    # pinata rope (from pulley 1 to the pinata's back)
    hx, hy = rv(-6, -42, prot)
    att = (px + hx, py + hy)
    o.append(rope_line([(PX - 22 if False else PX, PULY), att]))
    o.append(f'<path d="M{att[0]-16:.1f} {att[1]+6:.1f} Q {att[0]:.1f} {att[1]-22:.1f} {att[0]+16:.1f} {att[1]+6:.1f}" fill="none" stroke="#e8cf9a" stroke-width="5"/>')
    # control rope down from pulley 2
    holder = None
    if T_ROPE + 0.15 <= t < T_GRABN:
        holder = n_hands_pts
    elif grumpo_holds:
        holder = g_hands_pts
    # twang vibration
    vib = 0.0
    if T_TWANG <= t < T_TWANG + 0.55:
        k = t - T_TWANG
        vib = 34 * math.sin(k * 70) * (1 - k / 0.55)
    if holder and len(holder) >= 1:
        hy0 = min(h[1] for h in holder)
        mid = (RX + vib, (PULY + hy0) / 2)
        pts = [(RX, PULY)]
        for j in range(1, 8):
            f = j / 8
            pts.append((RX + vib * math.sin(math.pi * f), lerp(PULY, hy0, f)))
        pts.append((RX - 4, hy0))
        o.append(rope_line(pts))
        hy1 = max(h[1] for h in holder)
        # slack tail from the hands to the stake
        o.append(f'<path d="M{RX-4:.1f} {hy1:.1f} Q {RX-60:.1f} {(hy1+STAKE[1])/2+40:.1f} {STAKE[0]:.1f} {STAKE[1]:.1f}" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
                 f'<path d="M{RX-4:.1f} {hy1:.1f} Q {RX-60:.1f} {(hy1+STAKE[1])/2+40:.1f} {STAKE[0]:.1f} {STAKE[1]:.1f}" fill="none" stroke="#e8cf9a" stroke-width="7" stroke-linecap="round"/>')
    else:
        # tied to the stake; pinata at rest / falling
        o.append(rope_line([(RX, PULY), (RX + 2, STAKE[1] - 30)]))
    return "".join(o)


def stake_svg():
    x, y = STAKE
    return (f'<rect x="{x-12}" y="{y-60}" width="24" height="90" rx="5" fill="#b07a45" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="{x}" cy="{y-30}" rx="18" ry="8" fill="none" stroke="{OL}" stroke-width="10"/><ellipse cx="{x}" cy="{y-30}" rx="18" ry="8" fill="none" stroke="#e8cf9a" stroke-width="5"/>')


def underground_svg(t):
    o = []
    for (x, y, r) in ROCKS:
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r:.0f}" ry="{r*0.62:.0f}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{x-r*0.3:.0f}" cy="{y-r*0.22:.0f}" rx="{r*0.35:.0f}" ry="{r*0.18:.0f}" fill="#c3c6d0"/>')
    # roots of the tree
    for k, (dx, ddx, ddy) in enumerate(((60, -120, 220), (140, 60, 300), (200, 220, 180), (100, -40, 420))):
        o.append(f'<path d="M{dx} {GROUND} q{ddx*0.4:.0f} {ddy*0.5:.0f} {ddx} {ddy}" fill="none" stroke="#6a3e24" stroke-width="{16-k*2}" stroke-linecap="round"/>')
    # worm in a tunnel
    wx, wy = 720, GROUND + 230
    o.append(f'<path d="M{wx-140} {wy+20} q70 -40 140 0 q70 40 140 0" fill="none" stroke="#5a3620" stroke-width="40" stroke-linecap="round" opacity="0.6"/>')
    wv = 6 * math.sin(t * 4)
    o.append(f'<path d="M{wx-40} {wy+4} q20 {-12+wv:.1f} 40 0 q20 {12-wv:.1f} 40 0" fill="none" stroke="{OL}" stroke-width="22" stroke-linecap="round"/>'
             f'<path d="M{wx-40} {wy+4} q20 {-12+wv:.1f} 40 0 q20 {12-wv:.1f} 40 0" fill="none" stroke="#ff9aa8" stroke-width="14" stroke-linecap="round"/>'
             f'<circle cx="{wx+36}" cy="{wy}" r="2.5" fill="{OL}"/>')
    # an old buried candy (fossil-like) — the only sweet in the yard
    o.append(f'<g transform="translate(330 {GROUND+380}) rotate(20) scale(0.9)">' + wrapper_svg(0, 0, 0) + '</g>')
    return "".join(o)


def leaf_fall(t):
    o = []
    p0 = T_CLONK
    for k, (x, ph, s) in enumerate(FALL):
        p = seg(t, p0 + k * 0.08, p0 + 1.4 + k * 0.08)
        if p <= 0 or p >= 1:
            continue
        y = lerp(PULY + 10, GROUND - 60, p)
        xx = x + 50 * math.sin(p * 7 + ph)
        r = 40 * math.sin(p * 9 + ph)
        o.append(f'<g transform="translate({xx:.1f} {y:.1f}) rotate({r:.1f}) scale({s:.2f})" opacity="{1 - max(0, p - 0.8) / 0.2:.2f}">'
                 f'<path d="M0 -18 Q 16 0 0 18 Q -16 0 0 -18Z" fill="#6dbb5f" stroke="{OL}" stroke-width="4"/><path d="M0 -14 V14" stroke="#3f8a3c" stroke-width="2.5"/></g>')
    return "".join(o)


def paper_burst(t):
    p = seg(t, T_SMASH, T_SMASH + 1.0)
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k, (dx, dv, c, r0) in enumerate(BITS):
        vx = dx * 340
        vy = 420 * dv
        x = PX + vx * p
        y = GROUND - 60 - vy * p * 1.6 + 700 * p * p
        y = min(y, GROUND - 26)
        rot = r0 + 600 * p * (1 if k % 2 else -1)
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.0f})" opacity="{1 - max(0, p-0.75)/0.25:.2f}"><rect x="-10" y="-5" width="20" height="10" fill="{c}" stroke="{OL}" stroke-width="2.5"/></g>')
    return "".join(o)


def dust(x, y, p, n=7, r0=40, spread=200):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.pi + k * math.pi / (n - 1)
        rr = spread * eout(p)
        cx = x + rr * math.cos(a) * 1.0
        cy = y + rr * math.sin(a) * 0.35 - 30 * p
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r0*(0.6+0.7*p):.1f}" fill="#efe4cc" stroke="#c8b48a" stroke-width="4" opacity="{0.9*(1-p):.2f}"/>')
    return "".join(o)


def music_hehe(x, y, t, t0, t1):
    """little giggle shake marks around a laughing face."""
    p = seg(t, t0, t1)
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(3):
        a = math.radians(-150 + k * 30)
        r = 80 + 10 * math.sin(t * 30 + k)
        o.append(f'<path d="M{x + r*math.cos(a):.1f} {y + r*math.sin(a):.1f} l{14*math.cos(a):.1f} {14*math.sin(a):.1f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{math.sin(math.pi*p):.2f}"/>')
        a2 = math.radians(-30 - k * 30)
        o.append(f'<path d="M{x + r*math.cos(a2):.1f} {y + r*math.sin(a2):.1f} l{14*math.cos(a2):.1f} {14*math.sin(a2):.1f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{math.sin(math.pi*p):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- camera
CAM = [(0.0, (600, 1220, 1.34)), (1.3, (600, 1220, 1.34)), (2.3, (580, 1225, 1.40)), (3.4, (600, 1218, 1.37)),
       (4.4, (660, 1218, 1.36)), (5.5, (690, 1205, 1.33)), (6.1, (650, 1200, 1.46)), (7.0, (660, 1210, 1.44)),
       (8.2, (650, 1220, 1.36)), (9.2, (645, 1220, 1.33)), (10.2, (660, 1220, 1.40)), (11.3, (660, 1220, 1.37)),
       (12.6, (600, 1220, 1.34)), (13.6, (560, 1215, 1.42)), (15.0, (600, 1195, 1.46)), (DUR, (590, 1205, 1.52))]
SHAKES = [(T_HIT1, 8, 0.25), (T_ONHEAD, 8, 0.25), (T_SELF, 13, 0.3), (T_CLONK, 9, 0.3), (T_WHACK, 7, 0.2),
          (T_PFALL1, 6, 0.2), (T_SMASH, 18, 0.45), (T_GOFF1, 4, 0.2)]


def camera(t):
    if t <= CAM[0][0]:
        c = CAM[0][1]
    else:
        c = CAM[-1][1]
        for (t0, a), (t1, b) in zip(CAM, CAM[1:]):
            if t <= t1:
                p = eio(seg(t, t0, t1))
                c = tuple(lerp(a[i], b[i], p) for i in range(3))
                break
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return c[0] + amp * math.sin(t * 93), c[1] + amp * math.cos(t * 79), c[2]


EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.65" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#1a1028" stop-opacity="0.26"/></radialGradient>')


# ---------------------------------------------------------------- draw
def draw_g(ctx, g, t):
    s = GS
    o = grumpo(ctx, g["x"], g["y"], s, "none", g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    o += g_face5(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    if g["blind"]:
        o += blindfold_g(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["blind"])
    o += bump_svg(g["x"], g["y"], s, g["rot"], g["bump"])
    return o


def draw_n(ctx, n, t):
    o = (nibbo(ctx, n["x"], n["y"], NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
         + n_face5(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"], n.get("cheek", 0.0)))
    if n["blind"]:
        o += blindfold_n(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], n["blind"])
    return o


def fly_blindfold(t, g, n):
    """the bandana flies from Grumpo's forehead onto Nibbo's eyes."""
    p = seg(t, T_BFFLY0, T_BFFLY1)
    if p <= 0 or p >= 1:
        return ""
    x0, y0 = g["x"], g["y"] - 80 * GS
    x1, y1 = n["x"], n["y"] - 4
    x = lerp(x0, x1, eio(p))
    y = lerp(y0, y1, p) - 120 * math.sin(math.pi * p)
    sc = lerp(1.0, 0.6, p)
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({360*p:.0f}) scale({sc:.2f})">'
            f'<path d="M-90 -14 Q 0 -24 90 -14 L 90 14 Q 0 24 -90 14Z" fill="#e8303a" stroke="{OL}" stroke-width="6"/></g>')


def frame(t):
    ctx = Ctx()
    cxx, cyy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    s = stick_state(t, g, n)
    gh = g_hands(t, g, s, n)
    nh = n_hands(t, n, s)
    py, px, prot = pin_y(t), pin_x(t), pin_rot(t)
    shake = 6 * (1 - seg(t, T_CLONK, T_CLONK + 0.6)) if t >= T_CLONK else 0
    grumpo_holds = T_GWALK1 - 0.05 <= t < T_WHACK

    L = [world_back(t, cxx), tree_svg(t, shake)]
    L.append(ground_strip(-300, 1400, GROUND))
    L.append(tufts([330, 470, 690, 1010, 1180, 60], GROUND))
    L.append(underground_svg(t))
    L.append(stake_svg())
    spin = 0.0
    spin += 6 * (P_REST - py) / 100
    L.append(pulley(PX, PULY, t, spin) + pulley(RX, PULY, t, -spin))
    L.append(ropes(t, nh, gh, py, px, prot, grumpo_holds))
    # shadows
    L.append(shadow(g["x"], GROUND - 20, 130 * cl(1 - (GY - g["y"]) / 500), 1.0))
    L.append(shadow(n["x"], GROUND - 20, 115 * cl(1 - (NY - n["y"]) / 500), 1.0))
    if t < T_SMASH:
        L.append(shadow(px, GROUND - 20, 90 * cl(0.3 + (py - P_UP) / 400), 0.9))
    # wreck under Grumpo
    if t >= T_SMASH:
        L.append(wreck_svg(ctx, t))
    hp = head_piece_pos(t, g)
    if hp and t < T_PICK0:
        L.append(head_piece_svg(ctx, hp[0], hp[1], hp[2], t))
    # pinata (behind characters when it is up / falling)
    pin = pinata_svg(ctx, px, py, prot, t) if t < T_SMASH else ""
    pin_front = T_ONHEAD <= t < T_SLIDE0 + 0.12      # on Grumpo's head
    if not pin_front:
        L.append(pin)

    stick_item = stick_svg(s, t)
    stick_front_of_g = s["holder"] in ("g", "both")
    # Nibbo (behind Grumpo when he is spun across)
    n_first = not (T_SPINN0 <= t < T_SPINN1)
    gfull = (arms_only(g["x"], g["y"], GR * min(g["sx"], g["sy"]), gh, INK, 12) + draw_g(ctx, g, t) + hands_only(gh, GFILL, 16))
    nfull = (arms_only(n["x"], n["y"], NR * min(n["sx"], n["sy"]), nh, NS, 9) + draw_n(ctx, n, t) + hands_only(nh, NB, 13))
    if s["holder"] is None:
        L.append(stick_item)
    if n_first:
        L.append(nfull)
        L.append(gfull)
    else:
        L.append(gfull)
        L.append(nfull)
    if s["holder"] is not None:
        L.append(stick_item)
        if s["holder"] in ("g", "both"):
            L.append(hands_only(gh[:2], GFILL, 16))
        if s["holder"] in ("n", "both"):
            L.append(hands_only(nh[:2], NB, 13))
    if pin_front:
        L.append(pin)
    if hp and t >= T_PICK0:
        L.append(head_piece_svg(ctx, hp[0], hp[1], hp[2], t))
        L.append(hands_only(gh, GFILL, 16))

    # ---- FX
    FX = []
    if t < T_YANK:
        FX.append(sweat(g["x"] - 110, g["y"] - 80, (t * 1.8) % 1, 0.9))
        FX.append(sweat(n["x"] + 80, n["y"] - 60, (t * 1.9 + 0.4) % 1, 0.8))
        FX.append(bolt(g["x"] + 60, g["y"] - 60, n["x"] - 50, n["y"] - 50, seg(t, 0.15, 1.1), t))
    FX.append(burst_lines(n["x"], n["y"], seg(t, T_YANK, T_YANK + 0.3), 40, 130, 8, "#ffffff", 6))
    FX.append(impact(n["x"] + 20, n["y"] + 60, seg(t, T_NLAND, T_NLAND + 0.25), "#fff6a8"))
    if T_NLAND <= t < 1.95:
        FX.append(stars_ring(n["x"], n["y"] - NR - 20, t, 55))
    FX.append(glint(g["x"] - 10, g["y"] + 10, seg(t, T_BF + 0.08, T_BF + 0.5), 0.8))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "!", seg(t, 1.98, 2.4), "#ff5a3a"))
    # chop 1 into the ground
    tip = stick_tip(s)
    if T_CHOP1 <= t < T_HIT1:
        FX.append(speed_lines(tip[0], tip[1], s["a"] + 90, 0.8))
    FX.append(impact(g["x"] + 300, GROUND - 26, seg(t, T_HIT1, T_HIT1 + 0.25), "#fff6a8"))
    FX.append(dust(g["x"] + 300, GROUND - 26, seg(t, T_HIT1, T_HIT1 + 0.6), 5, 22, 90))
    if T_HIT1 <= t < T_HIT1 + 0.6:
        for k in range(3):
            FX.append(f'<path d="M{g["x"]-150-12*k:.1f} {g["y"]-40+40*k:.1f} q-10 10 0 20 q10 10 0 20" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.8"/>'
                      f'<path d="M{g["x"]+150+12*k:.1f} {g["y"]-40+40*k:.1f} q10 10 0 20 q-10 10 0 20" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.8"/>')
    FX.append(music_hehe(n["x"], n["y"], t, T_GIG, 3.95))
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 60, "!", seg(t, T_TURN, T_TURN + 0.45), "#ff5a3a"))
    FX.append(swish(s, t, T_SW2, T_SW2E))
    if T_SPIN0 <= t < T_SPIN1:
        FX.append(f'<circle cx="{g["x"]:.1f}" cy="{g["y"]:.1f}" r="{GR+70:.1f}" fill="none" stroke="#ffffff" stroke-width="10" stroke-dasharray="80 60" opacity="0.6" transform="rotate({t*900:.0f} {g["x"]:.1f} {g["y"]:.1f})"/>')
    if T_SPIN1 - 0.1 <= t < T_SW3:
        FX.append(stars_ring(g["x"], g["y"] - GR - 30, t, 80))
    # twang
    FX.append(impact(RX, 1240, seg(t, T_TWANG, T_TWANG + 0.25), "#fff6a8"))
    FX.append(burst_lines(RX, 1240, seg(t, T_TWANG, T_TWANG + 0.35), 30, 110, 8, "#fff6a8", 6))
    if T_TWANG <= t < T_TWANG + 0.3:
        FX.append(speed_lines(n["x"], n["y"] + 80, 90, 0.8))
    # pinata lands on the head
    FX.append(impact(g["x"] - 20, g["y"] - GR, seg(t, T_ONHEAD, T_ONHEAD + 0.25), "#ffffff"))
    FX.append(symbol(g["x"] + 20, g["y"] - GR - 170, "?", seg(t, T_FEEL, T_AHA), "#3a8fe0"))
    FX.append(bulb(g["x"] - 170, g["y"] - GR - 60, seg(t, T_AHA, T_AHA + 0.5)))
    # self-whack
    FX.append(impact(g["x"] + 10, g["y"] - GR, seg(t, T_SELF, T_SELF + 0.3), "#fff6a8"))
    FX.append(burst_lines(g["x"] + 10, g["y"] - GR, seg(t, T_SELF, T_SELF + 0.4), 40, 150, 10, "#fff6a8", 8))
    if T_SELF <= t < T_BFUP + 0.5:
        FX.append(stars_ring(g["x"], g["y"] - GR - 50, t, 85))
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 80, "!", seg(t, T_SEE, T_SEE + 0.45), "#ff5a3a"))
    FX.append(bolt(g["x"] + 90, g["y"] - 30, n["x"] - 70, n["y"] - 30, seg(t, T_MAD, T_GRABN), t))
    FX.append(sweat(n["x"] + 70, n["y"] - 70, seg(t, T_MAD, T_GRABN), 0.9))
    FX.append(fly_blindfold(t, g, n))
    if T_SPINN0 <= t < T_SPINN1:
        FX.append(f'<ellipse cx="{n["x"]:.1f}" cy="{n["y"]+40:.1f}" rx="{NR+40:.1f}" ry="30" fill="none" stroke="#ffffff" stroke-width="8" stroke-dasharray="50 40" opacity="0.6"/>')
        FX.append(speed_lines(n["x"] + 140, n["y"], 180, 0.7))
    if T_SPINN1 <= t < T_NREADY:
        FX.append(stars_ring(n["x"], n["y"] - NR - 20, t, 55))
    # clonk on the pulley
    FX.append(impact(PX, PULY + 30, seg(t, T_CLONK, T_CLONK + 0.25), "#fff6a8"))
    FX.append(leaf_fall(t))
    FX.append(impact(stick_tip(s)[0], GROUND - 26, seg(t, T_NHIT, T_NHIT + 0.2), "#ffffff") if t < T_NWIND2 else "")
    FX.append(music_hehe(g["x"], g["y"], t, T_LAUGH0, T_WHACK))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "!", seg(t, T_NTURN, T_NTURN + 0.45), "#ff5a3a"))
    FX.append(swish(s, t, T_NSW2, T_WHACK))
    FX.append(impact(g["x"] - GR + 10, g["y"] + 10, seg(t, T_WHACK, T_WHACK + 0.25), "#fff6a8") if t < T_JUMP1 else "")
    FX.append(burst_lines(g["x"], g["y"], seg(t, T_WHACK, T_WHACK + 0.35), GR + 10, GR + 110, 10, "#ffffff", 7) if t < T_JUMP1 else "")
    if T_PFALL0 <= t < T_PFALL1:
        FX.append(speed_lines(px, py - 120, -90, 0.8))
    FX.append(dust(px, GROUND - 30, seg(t, T_PFALL1, T_PFALL1 + 0.4), 5, 20, 80))
    # smash
    FX.append(impact(PX, GROUND - 60, seg(t, T_SMASH, T_SMASH + 0.3), "#fff6a8"))
    FX.append(burst_lines(PX, GROUND - 80, seg(t, T_SMASH, T_SMASH + 0.45), 90, 260, 12, "#fff6a8", 9))
    FX.append(dust(PX, GROUND - 40, seg(t, T_SMASH, T_SMASH + 0.8), 8, 44, 260))
    FX.append(paper_burst(t))
    if T_SMASH + 0.3 <= t < T_GOFF0:
        FX.append(stars_ring(g["x"], g["y"] - GR - 30, t, 80))
    FX.append(moth_svg(t))
    FX.append(dust(PX, GROUND - 50, seg(t, T_MOTH0, T_MOTH0 + 0.7), 5, 24, 70))
    if t >= T_WRAP0:
        if t < T_WRAP1:
            wx, wy, wr = wrapper_pos(t, g)
        else:
            wx, wy, wr = g["x"] - 10, g["y"] - GR * g["sy"] - 6, -8
        FX.append(wrapper_svg(wx, wy, wr))
    if T_SHAKE0 <= t < T_SHAKE1:
        hpp = head_piece_pos(t, g)
        FX.append(f'<path d="M{hpp[0]-110:.1f} {hpp[1]-30:.1f} q-14 20 0 40 M{hpp[0]+110:.1f} {hpp[1]-30:.1f} q14 20 0 40" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>')
    if t >= T_SIGH:
        FX.append(puff_lines(g["x"] - 20, g["y"] + 70, seg(t, T_SIGH, T_SIGH + 0.6), 120))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#78bdf5"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "1 piñata, 1 stick:", "BLINDFOLD WAR!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    for tt in (0.4, 5.0, 9.5, 14.2):
        sfx(tt, "tweet", 0.15, 1.3)
    # tug of war over the stick
    sfx(0.0, "strain", 0.6, 1.0); sfx(0.04, "grumble", 0.45, 1.0); sfx(0.3, "creak", 0.3, 1.4)
    for k in range(4):
        sfx(0.15 + k * 0.26, "stretch", 0.25, 1.2 + 0.1 * (k % 2))
    sfx(0.6, "strain", 0.4, 1.7)
    sfx(T_YANK, "whoosh", 0.8, 1.0); sfx(T_YANK + 0.03, "yelp", 0.6, 1.7)
    sfx(T_NLAND, "thud", 0.8, 1.2); sfx(T_NLAND + 0.08, "tweet", 0.35, 1.7)
    sfx(T_YANK + 0.3, "laugh", 0.35, 0.9)
    # blindfold
    sfx(T_BF, "whoosh", 0.35, 1.8); sfx(T_BF + 0.1, "shine", 0.4, 1.3)
    sfx(1.98, "ding", 0.4, 1.4); sfx(T_ROPE + 0.1, "rub_squeak", 0.3, 1.4)
    # chop 1
    sfx(T_WIND1, "slide_up", 0.3, 1.0)
    sfx(T_CHOP1, "whoosh", 0.8, 0.8); sfx(T_LIFT1 + 0.02, "zip", 0.5, 1.6)
    sfx(T_HIT1, "thud", 1.0, 0.8); sfx(T_HIT1 + 0.01, "twang", 0.8, 0.8); sfx(T_HIT1 + 0.05, "wobble", 0.6, 1.2)
    sfx(T_HIT1 + 0.08, "shiver", 0.4, 1.0)
    sfx(T_LOWER1, "creak", 0.3, 1.3)
    sfx(T_GIG, "laugh", 0.6, 1.9); sfx(T_GIG + 0.3, "laugh", 0.45, 2.0)
    sfx(T_TURN, "ding", 0.5, 1.2)
    for k in range(4):
        sfx(T_TIP0 + k * 0.11, "tiptoe", 0.4, 1.0 + 0.1 * k)
    sfx(T_LIFT2 + 0.02, "zip", 0.5, 1.7); sfx(T_LIFT2 + 0.1, "gasp", 0.35, 1.8)
    # swing 2 + spin
    sfx(T_WIND2, "slide_up", 0.3, 1.2)
    sfx(T_SW2, "whoosh", 0.9, 0.9); sfx(T_SW2 + 0.05, "squish", 0.5, 1.6)
    sfx(T_SPIN0, "spin_up", 0.6, 1.1); sfx(T_SPIN0 + 0.05, "yelp", 0.45, 0.9)
    sfx(T_SPIN1, "wobble", 0.5, 1.0); sfx(T_SPIN1 + 0.05, "tweet", 0.3, 1.5)
    sfx(5.15, "laugh", 0.45, 1.9)
    # swing 3: twang on the rope
    sfx(T_SW3, "whoosh", 0.7, 1.1)
    sfx(T_TWANG, "twang", 1.0, 1.0); sfx(T_TWANG + 0.02, "sproing", 0.7, 1.1); sfx(T_TWANG + 0.05, "yelp", 0.6, 1.8)
    sfx(T_TWANG + 0.06, "zip", 0.5, 1.3)
    sfx(T_ONHEAD, "bonk", 0.9, 1.0); sfx(T_ONHEAD + 0.02, "crinkle", 0.5, 1.0)
    sfx(T_FEEL + 0.05, "crinkle", 0.35, 1.3); sfx(T_FEEL + 0.25, "crinkle", 0.3, 1.5)
    sfx(T_AHA, "ding", 0.7, 1.0); sfx(T_AHA + 0.02, "shine", 0.4, 1.2)
    sfx(T_SLIDE0, "squeak_slide", 0.5, 1.0); sfx(T_SLIDE0 + 0.02, "zip", 0.4, 1.2)
    sfx(T_WIND4, "slide_up", 0.3, 1.1)
    sfx(T_SELF - 0.12, "whoosh", 0.8, 0.9)
    sfx(T_SELF, "bonk", 1.0, 0.75); sfx(T_SELF + 0.01, "thud", 0.6, 0.9); sfx(T_SELF + 0.08, "tweet", 0.4, 1.3)
    sfx(T_SELF + 0.1, "yelp", 0.55, 0.8)
    sfx(T_SLIDE1, "thud", 0.4, 1.6)
    sfx(T_BFUP, "whoosh", 0.3, 1.8)
    sfx(7.1, "innocent_whistle", 0.4, 1.1)
    sfx(T_SEE, "ding", 0.5, 1.3); sfx(T_MAD, "grumble", 0.75, 0.85); sfx(T_MAD + 0.1, "steam", 0.3, 1.2)
    sfx(7.8, "gulp", 0.5, 1.5)
    # act 2: swap
    sfx(T_GRABN, "glove_catch", 0.6, 1.0); sfx(T_GRABN + 0.05, "zip", 0.4, 1.0)
    sfx(T_GRABN + 0.23, "thud", 0.35, 1.3)
    sfx(T_BFFLY0, "whoosh", 0.45, 1.6); sfx(T_BFFLY1, "slap", 0.4, 1.5)
    sfx(T_GIVE, "clack", 0.4, 1.2)
    sfx(T_SPINN0, "spin_up", 0.6, 1.4); sfx(T_SPINN0 + 0.05, "yelp", 0.4, 1.9)
    sfx(T_SPINN0 + 0.2, "whirr", 0.4, 1.3)
    for k in range(3):
        sfx(T_GWALK0 + k * 0.13, "footstep", 0.35, 0.8)
    sfx(T_SPINN1, "wobble", 0.4, 1.4)
    sfx(T_NREADY, "grumble", 0.25, 2.0)
    sfx(T_NWIND, "slide_up", 0.25, 1.6)
    sfx(T_NCHOP, "whoosh", 0.6, 1.3)
    sfx(T_GYANK, "zip", 0.7, 1.1)
    sfx(T_CLONK, "clank", 0.9, 0.9); sfx(T_CLONK + 0.02, "rustle", 0.6, 1.0); sfx(T_CLONK + 0.05, "creak", 0.4, 1.0)
    sfx(T_NHIT, "tap", 0.6, 1.0); sfx(T_NHIT + 0.05, "wobble", 0.3, 1.8)
    sfx(T_LAUGH0, "laugh", 0.9, 0.85); sfx(T_LAUGH0 + 0.6, "laugh", 0.8, 0.8); sfx(T_LAUGH0 + 1.2, "laugh", 0.7, 0.85)
    sfx(T_NTURN, "ding", 0.5, 1.5)
    for k in range(3):
        sfx(T_NTIP0 + 0.1 + k * 0.23, "tiptoe", 0.45, 1.3)
    sfx(T_NWIND2, "slide_up", 0.3, 1.5)
    sfx(T_NSW2, "whoosh", 0.8, 1.2)
    sfx(T_WHACK, "slap", 1.0, 0.9); sfx(T_WHACK + 0.01, "thud", 0.6, 1.0)
    sfx(T_JUMP0, "yelp", 0.9, 0.85); sfx(T_JUMP0 + 0.03, "boing", 0.5, 1.0)
    sfx(T_PFALL0, "zip", 0.6, 0.9); sfx(T_PFALL0 + 0.05, "fall_whistle", 0.5, 1.3)
    sfx(T_PFALL1, "thud", 0.6, 1.2); sfx(T_PFALL1 + 0.02, "crinkle", 0.4, 1.0)
    sfx(T_SMASH, "crash_bush", 0.8, 1.0); sfx(T_SMASH, "thud", 1.0, 0.8); sfx(T_SMASH + 0.02, "rip", 0.8, 1.0)
    sfx(T_SMASH + 0.04, "crumple", 0.6, 1.0); sfx(T_SMASH + 0.06, "party_horn", 0.35, 0.7)
    sfx(T_SMASH + 0.2, "paper_slide", 0.4, 1.2); sfx(T_SMASH + 0.4, "tink", 0.3, 1.4)
    sfx(T_NBFUP, "whoosh", 0.3, 1.8); sfx(T_NBFUP + 0.1, "gasp", 0.45, 1.8)
    sfx(T_GOFF0, "hop", 0.5, 0.9); sfx(T_GOFF1, "thud", 0.4, 1.1)
    sfx(13.3, "hop", 0.4, 1.6)
    sfx(T_MOTH0, "poof", 0.5, 1.3); sfx(T_MOTH0 + 0.1, "flutter", 0.6, 1.4)
    sfx(14.1, "flutter", 0.4, 1.6); sfx(14.8, "flutter", 0.4, 1.5); sfx(15.5, "flutter", 0.35, 1.7)
    sfx(T_PICK0 + 0.1, "crinkle", 0.4, 1.2)
    for k in range(4):
        sfx(T_SHAKE0 + k * 0.11, "crinkle", 0.35, 1.2 + 0.1 * k)
    sfx(T_WRAP0, "pop", 0.3, 1.6); sfx(T_WRAP1, "crinkle", 0.4, 1.6)
    sfx(T_MLAND, "tink", 0.35, 1.8); sfx(T_MLAND + 0.1, "gasp", 0.3, 0.9)
    sfx(T_SIGH, "sigh", 0.7, 0.85); sfx(T_SIGH + 0.4, "laugh", 0.3, 2.0)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
