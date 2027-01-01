"""Grumpo & Nibbo — Episode 97: Who gets the LAST yoga mat? (yoga studio, side view, 60 fps).

1 thing, 2 people: ONE yoga mat left in the studio (the wall rack is empty). A wall screen runs the class
(POSE 1/4 .. 4/4, a soft chime each time).
Structure Q (king of the hill): whoever holds the mat, the mat itself changes with every move.
  0. Tug on the rolled mat; Grumpo shoves it, it unrolls and bowls Nibbo over; he plops in the middle: lotus.
  1. Nibbo squeezes onto the edge - a one-eyed hip bump pops her off. She rolls the mat up from her end...
     and rolls Grumpo up inside it. She stands on the Grumpo-log in tree pose and log-rolls it back and forth
     (Grumpo spins, dizzy).
  2. Grumpo puffs up and bursts the roll open: the mat flicks flat, Nibbo is launched into the potted monstera.
     He lies back in savasana and falls asleep.
  3. Nibbo (leaf on head) sneaks a foam block under the mat's head end: the sleeping ball slowly rolls down the
     slope, off the mat, across the floor into the singing-bowl stool - the brass bowl lands on his head: GONG.
End (Nibbo wins): she pulls the block out, sits in the middle, arms up - POSE 4/4. Grumpo vibrates under the bowl,
it slips over his eyes; he lifts it to glare; Nibbo winks.
Hook: "Who gets the" / "LAST YOGA MAT?"  + counter POSE 1/4 -> 4/4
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


# ================================================================ EPISODE 97
DUR = 17.3
FLOOR = 1700.0
MAT_L, MAT_R = 300.0, 760.0
MAT_TH = 18.0
MAT_C = 530.0
G_SIT = FLOOR - MAT_TH - GR          # Grumpo centre sitting on the mat
G_FLOOR = FLOOR - GR
N_SIT = FLOOR - MAT_TH - NR
N_FLOOR = FLOOR - NR
LOG_R = GR + 22                      # Grumpo + mat band
POT_X = 150.0
BLK_X = 262.0
BLK_W, BLK_H = 76.0, 44.0
STOOL_X = 1020.0
TV_X, TV_Y = 835.0, 1235.0
MAT_COL, MAT_SIDE, MAT_HI = "#3cc7b2", "#1f8c80", "#8ff0df"

# ---------------------------------------------------------------- times
T_GRAB = 0.22
T_SHOVE = 1.08
T_ROLLHIT = 1.2        # unrolling roll bowls Nibbo over
T_UNROLLED = 1.42
T_GLAND = 1.62
T_NLAND = 1.66
T_P1 = 1.8
T_NHOP = 2.2
T_NSIT = 2.55
T_PEEK1 = 2.85
T_BUMP = 3.05
T_NLAND2 = 3.4
T_IDEA = 3.72
T_ROLL0 = 3.95
T_ROLL1 = 4.75
T_WRAP1 = 5.02
T_NHOP2 = 5.05
T_NTOP = 5.42
T_P2 = 5.48
LOG_KEYS = [(5.5, 530.0), (6.05, 410.0), (6.65, 650.0), (7.2, 450.0), (7.72, 560.0)]
T_STOP = 7.72
T_ANGRY = 7.82
T_INH0 = 8.0
T_BURST = 8.5
T_NPOT = 9.3
T_GLAND2 = 8.92
T_P3 = 9.55
T_LIE0, T_LIE1 = 9.68, 10.1
T_SLEEP = 10.2
T_PEEK = 9.78
T_OUT0, T_OUT1 = 10.3, 10.62
T_SHAKE = 10.72
T_SLY = 10.95
T_PICK = 11.12
T_LIFT0, T_LIFT1 = 11.62, 11.9
T_SLIDE0, T_SLIDE1 = 11.92, 12.2
T_DROP = 12.26
T_CREEP = 12.36
T_OFF = 13.42
T_HIT = 13.63
T_BOUNCE1 = 13.92
T_BOWL = 14.24
T_PULL0, T_PULL1 = 13.74, 13.98
T_NHOP3 = 14.08
T_NSIT3 = 14.46
T_ZEN = 14.56
T_P4 = 14.8
T_SLIP = 15.55
T_LIFTBOWL = 16.0
T_WINK = 16.35

HIT_X = STOOL_X - 55 - GR + 4        # Grumpo centre at contact


def grumpo_roll_x(t):
    """x of sleeping Grumpo rolling down the tilted mat and across the floor."""
    if t < T_CREEP:
        return MAT_C
    if t < T_OFF:
        p = (t - T_CREEP) / (T_OFF - T_CREEP)
        return MAT_C + (MAT_R - MAT_C) * p * p
    v = 2 * (MAT_R - MAT_C) / (T_OFF - T_CREEP)
    x = MAT_R + v * (t - T_OFF)
    return min(x, HIT_X)


# ---------------------------------------------------------------- mat state
def mat_left_y(t):
    """top-left raise of the mat (0 = flat). Nibbo lifts it and slides a block under."""
    if t < T_LIFT0:
        return 0.0
    if t < T_LIFT1:
        return 70 * eout(seg(t, T_LIFT0, T_LIFT1))
    if t < T_DROP:
        return 70.0
    if t < T_DROP + 0.1:
        return lerp(70, BLK_H, seg(t, T_DROP, T_DROP + 0.1))
    if t < T_PULL1:
        return BLK_H
    if t < T_PULL1 + 0.08:
        return lerp(BLK_H, 0, seg(t, T_PULL1, T_PULL1 + 0.08))
    return 0.0


def mat_top(x, t):
    ly = mat_left_y(t)
    q = cl((x - MAT_L) / (MAT_R - MAT_L))
    return FLOOR - MAT_TH - ly * (1 - q)


def roll_r(length):
    return math.sqrt(14.0 ** 2 + length * MAT_TH / math.pi * 2.2)


def mat_state(t):
    """returns dict: flat=(x0,x1) or None, roll=(x, r) or None, band=extent 0..1"""
    st = {"flat": (MAT_L, MAT_R), "roll": None, "band": 0.0, "wave": 0.0}
    if t < T_SHOVE:
        rx = 420 + 6 * math.sin(t * 17) * seg(t, 0.3, 0.5) * (1 - seg(t, 0.95, 1.05))
        st["flat"] = (MAT_L, rx)
        st["roll"] = (rx, roll_r(MAT_R - rx))
    elif t < T_UNROLLED:
        p = eout(seg(t, T_SHOVE, T_UNROLLED))
        rx = lerp(420, MAT_R, p)
        st["flat"] = (MAT_L, rx)
        st["roll"] = (rx, roll_r(MAT_R - rx)) if p < 0.97 else None
        st["wave"] = 1 - p
    elif t < T_ROLL0:
        pass
    elif t < T_ROLL1:
        p = eio(seg(t, T_ROLL0, T_ROLL1))
        rx = lerp(MAT_R, 668, p)
        st["flat"] = (MAT_L, rx)
        st["roll"] = (rx, roll_r(MAT_R - rx))
    elif t < T_WRAP1:
        p = eout(seg(t, T_ROLL1, T_WRAP1))
        st["flat"] = (lerp(MAT_L, MAT_C - 20, p), lerp(668, MAT_C + 20, p)) if p < 0.95 else None
        st["roll"] = None
        st["band"] = p
    elif t < T_BURST:
        st["flat"] = None
        st["band"] = 1.0
    elif t < T_BURST + 0.3:
        p = eout(seg(t, T_BURST, T_BURST + 0.3))
        lx = log_x(t)
        st["flat"] = (lerp(lx - 20, MAT_L, p), lerp(lx + 20, MAT_R, p))
        st["band"] = max(0.0, 1 - seg(t, T_BURST, T_BURST + 0.12))
        st["wave"] = 1 - p
    return st


def log_x(t):
    if t < T_ROLL1:
        return MAT_C
    if t < LOG_KEYS[0][0]:
        return MAT_C
    return kv(t, LOG_KEYS)


# ---------------------------------------------------------------- character states
def g_state(t):
    g = G(MAT_C, G_SIT, "glare", (1, 0))
    g["band"] = 0.0
    g["red"] = 0.0
    if t < T_GRAB:
        p = eout(seg(t, 0, T_GRAB))
        g.update(x=lerp(200, 270, p), y=G_FLOOR, face="glare", rot=lerp(8, 0, p))
        g["hands"] = [(lerp(300, 395, p), 1600), None]
        return g
    if t < T_SHOVE:
        tug = math.sin((t - T_GRAB) * 17) * seg(t, 0.3, 0.5)
        g.update(x=270 - 10 * tug - 14 * seg(t, 0.92, T_SHOVE), y=G_FLOOR, face="glare", look=(1, 0.3), rot=-5 * tug - 8 * seg(t, 0.92, T_SHOVE))
        g["hands"] = [(395 + 6 * tug, 1636), (385 + 6 * tug, 1662)]
        sx, sy = squash(t, T_GRAB, 0.2, 0.15)
        g.update(sx=sx, sy=sy)
        return g
    if t < T_GLAND:
        # shove, then hop onto the mat centre
        p = seg(t, T_SHOVE + 0.12, T_GLAND)
        x = lerp(270, MAT_C, eio(p))
        y = lerp(G_FLOOR, G_SIT, p) - hop(t, T_SHOVE + 0.12, T_GLAND, 120)
        face = "push" if t < T_SHOVE + 0.15 else "smug"
        g.update(x=x, y=y, face=face, rot=lerp(-6, 0, p))
        if t < T_SHOVE + 0.2:
            g["hands"] = [(430, 1640), (420, 1660)]
        return g
    g["x"], g["y"] = MAT_C, G_SIT
    if t < T_ROLL1:
        sx, sy = squash(t, T_GLAND, 0.3, 0.2)
        g.update(sx=sx, sy=sy, face="zen")
        # lotus hands
        b = 3 * math.sin(t * 3)
        g["hands"] = [(MAT_C - 150, G_SIT + 44 + b), (MAT_C + 150, G_SIT + 44 + b)]
        if T_PEEK1 <= t < T_BUMP + 0.35:
            g["face"] = "oneeye"
            g["look"] = (1, 0)
        # hip bump to the right
        if T_BUMP - 0.08 <= t < T_BUMP + 0.4:
            k = hop(t, T_BUMP - 0.08, T_BUMP + 0.4, 1.0)
            g["x"] = MAT_C + 44 * k
            g["rot"] = 14 * k
            g["sx"], g["sy"] = 1 + 0.1 * k, 1 - 0.06 * k
            g["hands"] = [(g["x"] - 150, G_SIT + 44), (g["x"] + 140, G_SIT + 20 - 30 * k)]
        if t >= T_ROLL1 - 0.1:
            g["face"] = "yelp"
        return g
    if t < T_BURST:
        # wrapped inside the rolled mat
        lx = log_x(t)
        g["x"] = lx
        g["y"] = FLOOR - LOG_R
        g["band"] = eout(seg(t, T_ROLL1, T_WRAP1))
        g["rot"] = (lx - MAT_C) / LOG_R * 57.3
        g["hands"] = [None, None]
        g["face"] = "yelp"
        if T_P2 <= t < T_STOP + 0.1:
            g["face"] = "dizzy"
        if t >= T_ANGRY:
            g["face"] = "glare"
        if t >= T_INH0:
            p = seg(t, T_INH0, T_BURST - 0.05)
            g["face"] = "puff"
            g["sx"] = g["sy"] = 1 + 0.13 * eio(p) + 0.015 * math.sin(t * 60) * p
            g["red"] = 0.35 * p
        if t < T_WRAP1:
            g["y"] = lerp(G_SIT, FLOOR - LOG_R, g["band"]) - 20 * math.sin(math.pi * g["band"])
        return g
    if t < T_GLAND2:
        p = seg(t, T_BURST, T_GLAND2)
        x0 = log_x(T_BURST)
        g["x"] = lerp(x0, MAT_C, eio(p))
        g["y"] = lerp(FLOOR - LOG_R, G_SIT, p) - hop(t, T_BURST, T_GLAND2, 150)
        g["rot"] = lerp((x0 - MAT_C) / LOG_R * 57.3, 0, p) - 360 * eio(p)
        g["face"] = "yelp" if p < 0.5 else "dazed"
        g["hands"] = [(g["x"] - 160, g["y"] - 60), (g["x"] + 160, g["y"] - 60)]
        return g
    if t < T_LIE0:
        sx, sy = squash(t, T_GLAND2, 0.3, 0.22)
        g.update(sx=sx, sy=sy, face="dizzy" if t < 9.3 else "smug", look=(-1, 0))
        g["hands"] = [(MAT_C - 150, G_SIT + 44), (MAT_C + 150, G_SIT + 44)]
        return g
    if t < T_CREEP:
        p = eio(seg(t, T_LIE0, T_LIE1))
        g["rot"] = -28 * p
        g["face"] = "bliss" if t < T_SLEEP else "sleep"
        g["y"] = mat_top(MAT_C, t) - GR
        g["hands"] = [(MAT_C + lerp(-150, 60, p), g["y"] + lerp(44, 70, p)), (MAT_C + lerp(150, 100, p), g["y"] + lerp(44, 20, p))]
        return g
    if t < T_HIT:
        x = grumpo_roll_x(t)
        u = (x - MAT_C) / (HIT_X - MAT_C)
        g["x"] = x
        g["y"] = (mat_top(x, t) - GR) if x < MAT_R else G_FLOOR
        if MAT_R - 30 < x < MAT_R + 40:
            g["y"] = lerp(mat_top(MAT_R, t) - GR, G_FLOOR, seg(x, MAT_R - 30, MAT_R + 40))
        g["rot"] = -28 + 388 * u
        g["face"] = "sleep"
        g["hands"] = [None, None]
        return g
    # hit the stool, bounce back, singing bowl on the head
    p = seg(t, T_HIT, T_BOUNCE1)
    g["x"] = lerp(HIT_X, HIT_X - 34, eout(p))
    g["y"] = G_FLOOR - hop(t, T_HIT, T_BOUNCE1, 26)
    g["rot"] = 360 - 14 * math.sin(math.pi * p)
    g["face"] = "yelp" if t < T_BOWL else "twitch"
    g["look"] = (0, -1)
    if t < T_BOWL:
        sx, sy = squash(t, T_HIT, 0.22, 0.25)
        g["sx"], g["sy"] = sy, sx
    else:
        k = math.exp(-(t - T_BOWL) * 1.6)
        g["x"] += 7 * math.sin(t * 95) * k
        g["sx"] = 1 + 0.05 * math.sin(t * 80) * k
        g["sy"] = 1 - 0.05 * math.sin(t * 80) * k
        sx, sy = squash(t, T_BOWL, 0.25, 0.2)
        g["sx"] *= sx
        g["sy"] *= sy
    if t >= T_SLIP:
        g["face"] = "glare"
    if t >= T_LIFTBOWL:
        g["face"] = "oneeye"
        g["look"] = (-1, 0)
        g["hands"] = [None, (g["x"] + 120, g["y"] - 112)]
    return g


def n_state(t):
    n = N(700, N_SIT, "happy")
    n["pot"] = False
    n["leaf"] = False
    if t < T_GRAB:
        p = eout(seg(t, 0, T_GRAB))
        n.update(x=lerp(650, 560, p), y=N_FLOOR, face="angry", rot=lerp(-8, 0, p))
        n["hands"] = [(lerp(520, 446, p), 1604), None]
        return n
    if t < T_ROLLHIT:
        tug = math.sin((t - T_GRAB) * 17) * seg(t, 0.3, 0.5)
        x = 560 + 8 * tug
        rx = mat_state(t)["roll"][0] if mat_state(t)["roll"] else 420
        n.update(x=x, y=N_FLOOR, face="angry" if t < T_SHOVE else "gape", rot=5 * tug)
        n["hands"] = [(rx + 26, 1640), (rx + 30, 1664)]
        sx, sy = squash(t, T_GRAB, 0.2, 0.15)
        n.update(sx=sx, sy=sy)
        return n
    if t < T_NLAND:
        p = seg(t, T_ROLLHIT, T_NLAND)
        n.update(x=lerp(560, 880, eout(p)), y=N_FLOOR - hop(t, T_ROLLHIT, T_NLAND, 150), rot=360 * eout(p), face="gape")
        return n
    if t < T_NHOP:
        sx, sy = squash(t, T_NLAND, 0.3, 0.25)
        n.update(x=880, y=N_FLOOR, sx=sx, sy=sy, face="dizzy" if t < 2.0 else "sulk", look=(-1, 0))
        return n
    if t < T_NSIT:
        p = seg(t, T_NHOP, T_NSIT)
        n.update(x=lerp(880, 694, eio(p)), y=lerp(N_FLOOR, N_SIT, p) - hop(t, T_NHOP, T_NSIT, 110), face="happy", look=(-1, 0))
        return n
    if t < T_BUMP:
        sx, sy = squash(t, T_NSIT, 0.25, 0.2)
        n.update(x=694, y=N_SIT, sx=sx * 0.94, sy=sy, face="zen" if t > 2.7 else "happy")
        b = 3 * math.sin(t * 3)
        n["hands"] = [(694 - 112, N_SIT + 40 + b), (694 + 124, N_SIT + 40 + b)]
        return n
    if t < T_NLAND2:
        p = seg(t, T_BUMP, T_NLAND2)
        n.update(x=lerp(694, 900, eout(p)), y=lerp(N_SIT, N_FLOOR, p) - hop(t, T_BUMP, T_NLAND2, 130), rot=200 * eout(p), face="gape")
        return n
    if t < T_ROLL0:
        sx, sy = squash(t, T_NLAND2, 0.3, 0.25)
        n.update(x=lerp(900, 880, seg(t, 3.6, T_ROLL0)), y=N_FLOOR, sx=sx, sy=sy, face="angry" if t < T_IDEA else "sly", look=(-1, 0))
        if t > 3.78:
            n["hands"] = [(lerp(800, 770, seg(t, 3.78, T_ROLL0)), 1684), None]
        return n
    if t < T_NHOP2:
        ms = mat_state(t)
        rx = ms["roll"][0] if ms["roll"] else 668
        x = rx + 138
        k = math.sin(t * 22) * 0.5 + 0.5
        n.update(x=x, y=N_FLOOR - 6 * k, face="careful" if t < T_ROLL1 else "giggle", look=(-1, 0), rot=-6)
        rr = ms["roll"][1] if ms["roll"] else 30
        n["hands"] = [(rx + rr + 4, FLOOR - rr - 10), (rx + rr + 8, FLOOR - rr * 0.4)] if t < T_ROLL1 else [(x - 110, N_FLOOR - 40), (x - 96, N_FLOOR + 10)]
        return n
    top_y = FLOOR - 2 * LOG_R - NR + 8
    if t < T_NTOP:
        p = seg(t, T_NHOP2, T_NTOP)
        n.update(x=lerp(806, MAT_C, eio(p)), y=lerp(N_FLOOR, top_y, p) - hop(t, T_NHOP2, T_NTOP, 160), face="happy", rot=-20 * math.sin(math.pi * p))
        return n
    if t < T_BURST:
        lx = log_x(t)
        # tree pose on top of the rolling log; tiny running steps
        v = (kv(t + 0.02, LOG_KEYS) - kv(t - 0.02, LOG_KEYS)) / 0.04 if t >= LOG_KEYS[0][0] else 0.0
        step = abs(math.sin(t * 24)) * min(1.0, abs(v) / 200) * 14
        wob = cl(v / 900, -1, 1)
        sx, sy = squash(t, T_NTOP, 0.25, 0.2)
        n.update(x=lx - 6 * wob, y=top_y - step, rot=-14 * wob + 4 * math.sin(t * 7), sx=sx, sy=sy, face="giggle")
        n["hands"] = [(n["x"] - 12, n["y"] - 178), (n["x"] + 12, n["y"] - 178)]
        if t >= T_INH0:
            p = seg(t, T_INH0, T_BURST)
            sc = 1 + 0.13 * eio(p)
            n["y"] = FLOOR - 2 * LOG_R * sc - NR + 8 - 4 * math.sin(t * 40) * p
            n["face"] = "uhoh"
            n["rot"] = 8 * math.sin(t * 30) * p
            n["hands"] = [(n["x"] - 130, n["y"] - 40 + 20 * math.sin(t * 25)), (n["x"] + 130, n["y"] - 40 - 20 * math.sin(t * 25))]
        return n
    if t < T_NPOT:
        p = seg(t, T_BURST, T_NPOT)
        x0, y0 = log_x(T_BURST), FLOOR - 2 * LOG_R * 1.13 - NR + 8
        x, y = arc_pt((x0, y0), (POT_X, 1600), eio(p) * 0.3 + p * 0.7, 250)
        n.update(x=x, y=y, rot=-560 * p, face="gape")
        return n
    # in the pot / climbing out / sneaking
    if t < T_OUT0:
        n["pot"] = True
        n["leaf"] = t >= T_PEEK
        up = eback(seg(t, T_PEEK, T_PEEK + 0.3)) if t >= T_PEEK else 0.0
        n.update(x=POT_X, y=1600 - 60 * up, face="dizzy" if t < T_PEEK + 0.2 else "sulk", look=(1, 0))
        return n
    if t < T_OUT1:
        p = seg(t, T_OUT0, T_OUT1)
        n.update(x=lerp(POT_X, 192, p), y=lerp(1540, N_FLOOR, p) - hop(t, T_OUT0, T_OUT1, 120), face="sulk", look=(1, 0))
        n["leaf"] = True
        n["front"] = True
        return n
    n["x"], n["y"] = 192, N_FLOOR
    n["front"] = True
    n["look"] = (1, 0)
    if t < T_SHAKE + 0.2:
        sx, sy = squash(t, T_OUT1, 0.25, 0.2)
        n.update(sx=sx, sy=sy, face="sulk")
        n["leaf"] = t < T_SHAKE
        if t >= T_SHAKE:
            n["rot"] = 12 * math.sin((t - T_SHAKE) * 50)
        return n
    if t < T_PICK:
        n["face"] = "sly"
        return n
    if t < T_LIFT0:
        # grab the top block and lift it
        p = seg(t, T_PICK, T_PICK + 0.3)
        n["face"] = "sly"
        bx, by = block_top_pos(t)
        n["hands"] = [(bx - 30, by + 4), (bx + 30, by + 4)] if p < 1 else [(bx - 34, by + 6), (bx + 34, by + 6)]
        n["y"] = N_FLOOR - 4 * math.sin(t * 20) * (1 if t > T_PICK + 0.35 else 0)
        return n
    if t < T_DROP + 0.1:
        n["face"] = "careful"
        lift = mat_left_y(t)
        bx, by = block_top_pos(t)
        n["hands"] = [(MAT_L + 6, FLOOR - lift - 4), (bx - 30, by + 6)]
        n["rot"] = 6
        return n
    if t < T_PULL0:
        n["face"] = "sly" if t < 12.9 else "giggle"
        n["look"] = (1, 0)
        n["hands"] = [(n["x"] + 90, n["y"] + 40), None] if t < 12.6 else [None, None]
        if t > 12.8:
            n["face"] = "laugh"
        return n
    if t < T_NHOP3:
        p = seg(t, T_PULL0, T_PULL1)
        n["face"] = "careful"
        bx, by = block_top_pos(t)
        n["hands"] = [(bx + 30, by + 6), (bx + 20, by + 30)]
        n["rot"] = -8 * p
        return n
    if t < T_NSIT3:
        p = seg(t, T_NHOP3, T_NSIT3)
        n.update(x=lerp(192, MAT_C, eio(p)), y=lerp(N_FLOOR, N_SIT, p) - hop(t, T_NHOP3, T_NSIT3, 140), face="happy", rot=-10 * math.sin(math.pi * p))
        n["front"] = False
        return n
    sx, sy = squash(t, T_NSIT3, 0.28, 0.2)
    n.update(x=MAT_C, y=N_SIT, sx=sx, sy=sy, face="zen" if t < T_WINK else "wink", look=(1, 0))
    n["front"] = False
    p = eback(seg(t, T_ZEN, T_ZEN + 0.35)) if t >= T_ZEN else 0
    b = 4 * math.sin(t * 3)
    n["hands"] = [(MAT_C - lerp(120, 100, p), N_SIT + lerp(40, -130, p) + b), (MAT_C + lerp(120, 100, p), N_SIT + lerp(40, -130, p) + b)]
    return n


def block_top_pos(t):
    """centre of the moving foam block (the one Nibbo uses)."""
    rest = (BLK_X, FLOOR - BLK_H * 1.5)
    if t < T_PICK:
        return rest
    if t < T_PICK + 0.3:
        p = eio(seg(t, T_PICK, T_PICK + 0.3))
        return lerp(rest[0], 192, p), lerp(rest[1], N_FLOOR - 150, p) - 30 * math.sin(math.pi * p)
    if t < T_LIFT1:
        return 192, N_FLOOR - 150
    if t < T_SLIDE1:
        p = eio(seg(t, T_LIFT1, T_SLIDE1))
        return lerp(192, MAT_L + 40, p), lerp(N_FLOOR - 150, FLOOR - BLK_H / 2, p)
    if t < T_PULL0:
        return MAT_L + 40, FLOOR - BLK_H / 2
    if t < T_PULL1:
        p = eio(seg(t, T_PULL0, T_PULL1))
        return lerp(MAT_L + 40, MAT_L - 20, p), FLOOR - BLK_H / 2
    return MAT_L - 20, FLOOR - BLK_H / 2


# ---------------------------------------------------------------- props
def foam_block(x, y, rot=0.0, col="#b69cf0", side="#8466cc"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<rect x="{-BLK_W/2}" y="{-BLK_H/2}" width="{BLK_W}" height="{BLK_H}" rx="10" fill="{col}" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{-BLK_W/2+6}" y="{BLK_H/2-14}" width="{BLK_W-12}" height="8" rx="4" fill="{side}" opacity="0.7"/>'
            f'<rect x="{-BLK_W/2+10}" y="{-BLK_H/2+7}" width="22" height="6" rx="3" fill="#fff" opacity="0.5"/></g>')


def mat_flat_svg(x0, x1, t, wave=0.0):
    yl0 = mat_top(x0, t)
    yr0 = mat_top(x1, t)
    th = MAT_TH
    if wave > 0.01:
        # ripple travelling along the freshly flicked mat
        pts_top, pts_bot = [], []
        n = 16
        for k in range(n + 1):
            q = k / n
            x = lerp(x0, x1, q)
            y = lerp(yl0, yr0, q) - 30 * wave * math.sin(q * math.pi * 3 + t * 30) * math.sin(q * math.pi)
            pts_top.append((x, y))
            pts_bot.append((x, y + th))
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts_top) + " L" + " L".join(f"{x:.1f} {y:.1f}" for x, y in reversed(pts_bot)) + "Z"
        return f'<path d="{d}" fill="{MAT_COL}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
    o = [f'<path d="M{x0:.1f} {yl0:.1f} L{x1:.1f} {yr0:.1f} L{x1:.1f} {yr0+th:.1f} L{x0:.1f} {yl0+th:.1f}Z" fill="{MAT_COL}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>']
    o.append(f'<path d="M{x0+8:.1f} {yl0+th-6:.1f} L{x1-8:.1f} {yr0+th-6:.1f}" stroke="{MAT_SIDE}" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<path d="M{x0+14:.1f} {yl0+4:.1f} L{x0+lerp(0, x1-x0, 0.35):.1f} {lerp(yl0, yr0, 0.35)+4:.1f}" stroke="{MAT_HI}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
    return "".join(o)


def roll_svg(x, r):
    y = FLOOR - r
    o = [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{MAT_COL}" stroke="{OL}" stroke-width="5"/>']
    k = 1
    rr = r - 7
    while rr > 5:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="none" stroke="{MAT_SIDE}" stroke-width="3"/>')
        rr -= 7
        k += 1
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{OL}"/>')
    return "".join(o)


def arc_path(r, a0, a1):
    """arc from angle a0 to a1 (deg, SVG frame), going in negative direction (counter-clockwise on screen)."""
    x0, y0 = r * math.cos(math.radians(a0)), r * math.sin(math.radians(a0))
    x1, y1 = r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1))
    large = 1 if abs(a0 - a1) > 180 else 0
    return f"M{x0:.1f} {y0:.1f} A{r:.1f} {r:.1f} 0 {large} 0 {x1:.1f} {y1:.1f}"


def band_svg(g):
    e = g["band"]
    if e <= 0.01:
        return ""
    s = max(g["sx"], g["sy"])
    R = (GR + 11) * s
    sweep = 330 * e
    a0 = 95
    a1 = a0 - sweep
    d = arc_path(R, a0, a1)
    d2 = arc_path(R - 8, a0 - 4, a1 + 6) if sweep > 20 else ""
    o = [f'<g transform="translate({g["x"]:.1f} {g["y"]:.1f}) rotate({g["rot"]:.1f})">',
         f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="34" stroke-linecap="butt"/>',
         f'<path d="{d}" fill="none" stroke="{MAT_COL}" stroke-width="24" stroke-linecap="butt"/>']
    if d2:
        o.append(f'<path d="{d2}" fill="none" stroke="{MAT_SIDE}" stroke-width="4"/>')
    # flap end
    ex, ey = R * math.cos(math.radians(a1)), R * math.sin(math.radians(a1))
    o.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="14" fill="{MAT_COL}" stroke="{OL}" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def pot_back():
    o = []
    # monstera leaves (back)
    for (dx, top, ang, s) in [(-40, 1300, -24, 1.0), (40, 1270, 18, 1.05), (0, 1230, -4, 0.9)]:
        o.append(monstera_leaf(POT_X + dx, top, ang, s))
    return "".join(o)


def monstera_leaf(x, y, ang, s):
    stem = f'<path d="M{POT_X:.1f} 1600 Q {lerp(POT_X, x, 0.6):.1f} {lerp(1600, y, 0.4):.1f} {x:.1f} {y+40*s:.1f}" fill="none" stroke="{OL}" stroke-width="12"/>' \
           f'<path d="M{POT_X:.1f} 1600 Q {lerp(POT_X, x, 0.6):.1f} {lerp(1600, y, 0.4):.1f} {x:.1f} {y+40*s:.1f}" fill="none" stroke="#4a9a3e" stroke-width="6"/>'
    leaf = (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({s:.2f})">'
            '<path d="M0 60 C -90 40 -100 -60 0 -70 C 100 -60 90 40 0 60Z" fill="#3f9a48" stroke="#221c2e" stroke-width="5"/>'
            '<path d="M0 -60 V52" stroke="#2f7a36" stroke-width="4"/>'
            '<path d="M-70 -20 L-30 -10 M-78 14 L-30 8 M70 -20 L30 -10 M78 14 L30 8 M-50 40 L-20 24 M50 40 L20 24" stroke="#f3e6cf" stroke-width="9" stroke-linecap="round"/>'
            '<path d="M-30 -40 q20 -14 30 -14" stroke="#6cc46a" stroke-width="5" fill="none" stroke-linecap="round"/></g>')
    return stem + leaf


def pot_front(t, shake=0.0):
    o = []
    j = shake * math.sin(t * 40)
    o.append(monstera_leaf(POT_X - 70 + j, 1420, -40 + j * 2, 0.8))
    o.append(monstera_leaf(POT_X + 78 - j, 1440, 38 - j * 2, 0.75))
    # terracotta pot
    o.append(f'<path d="M{POT_X-78} 1590 h156 l-20 110 h-116z" fill="#d7774a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<rect x="{POT_X-88}" y="1578" width="176" height="30" rx="8" fill="#e58a5c" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M{POT_X-60} 1630 l8 56" stroke="#b85a32" stroke-width="6" stroke-linecap="round" opacity="0.7"/>')
    return "".join(o)


def stool_bowl(t):
    """wooden low stool + brass singing bowl (bowl drawn here only while resting)."""
    o = []
    rot, dx = 0.0, 0.0
    if t >= T_HIT:
        p = seg(t, T_HIT, T_HIT + 0.35)
        rot = 78 * eout(p)
        dx = 40 * eout(p)
        if p >= 1:
            rot = 78 + 3 * math.sin((t - T_HIT) * 18) * math.exp(-(t - T_HIT - 0.35) * 4)
    px, py = STOOL_X + 55 + dx, FLOOR
    o.append(f'<g transform="rotate({rot:.1f} {px:.1f} {py:.1f}) translate({dx:.1f} 0)">')
    o.append(f'<rect x="{STOOL_X-50}" y="{FLOOR-74}" width="14" height="74" rx="4" fill="#a8703f" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{STOOL_X+36}" y="{FLOOR-74}" width="14" height="74" rx="4" fill="#a8703f" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{STOOL_X-62}" y="{FLOOR-90}" width="124" height="22" rx="7" fill="#c98b52" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{STOOL_X-52} {FLOOR-84} h60" stroke="#e8b27a" stroke-width="5" stroke-linecap="round"/>')
    if t < T_HIT:
        o.append(f'<ellipse cx="{STOOL_X}" cy="{FLOOR-96}" rx="46" ry="10" fill="#d84a5a" stroke="{OL}" stroke-width="4"/>')
        o.append(singing_bowl(STOOL_X, FLOOR - 104, 0, ring_glow(t)))
        # mallet
        o.append(f'<path d="M{STOOL_X+16} {FLOOR-94} l58 -10" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M{STOOL_X+16} {FLOOR-94} l58 -10" stroke="#b07a45" stroke-width="6" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def ring_glow(t):
    g = 0.0
    for tp in (T_P1, T_P2, T_P3):
        if tp <= t < tp + 0.8:
            g = max(g, 1 - (t - tp) / 0.8)
    return g


def singing_bowl(x, y, rot, glow=0.0):
    """bowl rim at (x,y) (upright: opening up)."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    o.append(f'<path d="M-58 0 Q -54 52 0 56 Q 54 52 58 0Z" fill="#e0a33a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append('<path d="M-44 14 Q -36 40 -8 44" fill="none" stroke="#ffd98a" stroke-width="6" stroke-linecap="round" opacity="0.9"/>')
    o.append(f'<ellipse cx="0" cy="0" rx="58" ry="12" fill="#a8701c" stroke="{OL}" stroke-width="6"/>')
    o.append('<ellipse cx="0" cy="2" rx="46" ry="7" fill="#7a4e12"/>')
    o.append('</g>')
    if glow > 0:
        for k in range(2):
            rr = 70 + (1 - glow) * 60 + k * 26
            o.append(f'<ellipse cx="{x:.1f}" cy="{y+20:.1f}" rx="{rr:.1f}" ry="{rr*0.55:.1f}" fill="none" stroke="#fff3b0" stroke-width="5" opacity="{glow*0.8*(1-k*0.4):.2f}"/>')
    return "".join(o)


def bowl_fly(t, g):
    """bowl flight after the stool is hit; then on Grumpo's head."""
    if t < T_HIT:
        return ""
    head = (g["x"], g["y"] - GR * g["sy"] + 8)
    if t < T_BOWL:
        p = seg(t, T_HIT, T_BOWL)
        x, y = arc_pt((STOOL_X, FLOOR - 104), (head[0], head[1] - 52), p, 320)
        rot = 180 * eio(p) + 360 * p
        return singing_bowl(x, y, rot)
    # sitting upside down on his head; later slips over one eye, then lifted by his hand
    slip = eout(seg(t, T_SLIP, T_SLIP + 0.25)) * (1 - 0.55 * eio(seg(t, T_LIFTBOWL, T_LIFTBOWL + 0.2)))
    k = math.exp(-(t - T_BOWL) * 1.6)
    x = head[0] + 6 * slip
    y = head[1] - 52 + 70 * slip
    rot = 180 - 18 * slip + 5 * math.sin(t * 95) * k
    o = [singing_bowl(x, y, rot)]
    # resonance rings
    if t < T_BOWL + 1.6:
        for j in range(3):
            q = ((t - T_BOWL) * 2.2 + j / 3) % 1
            op = (1 - q) * k
            rr = 70 + q * 110
            o.append(f'<ellipse cx="{x:.1f}" cy="{y-10:.1f}" rx="{rr:.1f}" ry="{rr*0.6:.1f}" fill="none" stroke="#fff3b0" stroke-width="6" opacity="{op:.2f}"/>')
    return "".join(o)


def pose_icon(k, x, y, s=1.0, col="#2e6f68"):
    st = f'stroke="{col}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    head = lambda hx, hy: f'<circle cx="{hx}" cy="{hy}" r="11" fill="{col}"/>'
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">']
    if k == 1:   # lotus
        o.append(head(0, -34) + f'<path d="M0 -20 V10 M0 -8 L-26 8 M0 -8 L26 8 M-32 22 Q 0 4 32 22 Z" {st}/>')
    elif k == 2:  # tree
        o.append(head(0, -46) + f'<path d="M0 -32 V12 L0 36 M0 12 L-16 0 L0 -2 M0 -28 L-6 -58 M0 -28 L6 -58" {st}/>')
    elif k == 3:  # savasana
        o.append(head(-38, 14) + f'<path d="M-24 16 H34 M-10 16 l-6 10 M20 16 l6 10" {st}/>')
    else:        # seated, arms up
        o.append(head(0, -30) + f'<path d="M0 -16 V10 M0 -12 L-22 -40 M0 -12 L22 -40 M-32 24 Q 0 6 32 24 Z" {st}/>')
    o.append('</g>')
    return "".join(o)


def pose_now(t):
    if t < T_P2:
        return 1, T_P1
    if t < T_P3:
        return 2, T_P2
    if t < T_P4:
        return 3, T_P3
    return 4, T_P4


def tv_screen(t):
    k, t0 = pose_now(t)
    o = [f'<rect x="{TV_X-10}" y="{TV_Y+72}" width="20" height="40" fill="#5a4a66" stroke="{OL}" stroke-width="5"/>',
         f'<rect x="{TV_X-128}" y="{TV_Y-80}" width="256" height="160" rx="18" fill="#2b2238" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{TV_X-114}" y="{TV_Y-66}" width="228" height="132" rx="10" fill="#cdf2ea"/>']
    fl = 1 - seg(t, t0, t0 + 0.4) if t >= T_P1 else 0
    if fl > 0:
        o.append(f'<rect x="{TV_X-114}" y="{TV_Y-66}" width="228" height="132" rx="10" fill="#ffffff" opacity="{fl*0.9:.2f}"/>')
    sc = 1.0 + 0.25 * math.sin(math.pi * seg(t, t0, t0 + 0.3)) if t >= T_P1 else 1.0
    o.append(pose_icon(k, TV_X - 30, TV_Y + 6, 1.15 * sc, "#2e6f68" if t >= T_P1 else "#8ab8b0"))
    # progress dots on the screen
    for i in range(4):
        done = (i < k) and t >= T_P1
        o.append(f'<circle cx="{TV_X+56:.0f}" cy="{TV_Y-42+i*28:.0f}" r="9" fill="{"#3cc7b2" if done else "#ffffff"}" stroke="#2e6f68" stroke-width="3"/>')
    o.append(f'<path d="M{TV_X-100} {TV_Y-56} l40 0" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity="0.6"/>')
    return "".join(o)


def world_back(t):
    o = []
    # wall
    o.append(f'<rect x="-400" y="200" width="1900" height="{FLOOR-200}" fill="url(#wall)"/>')
    # ceiling beam + hanging planters (upper area, under the hook)
    o.append(f'<rect x="-400" y="520" width="1900" height="46" fill="#c98b52" stroke="{OL}" stroke-width="5"/>')
    # window (arched) with sky + hills
    wx0, wx1, wy0, wy1 = 200, 540, 860, 1440
    cx = (wx0 + wx1) / 2
    rr = (wx1 - wx0) / 2
    win = f'M{wx0} {wy1} V{wy0+rr} A{rr} {rr} 0 0 1 {wx1} {wy0+rr} V{wy1}Z'
    o.append(f'<clipPath id="winclip"><path d="{win}"/></clipPath>')
    o.append(f'<g clip-path="url(#winclip)"><rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="url(#sky2)"/>'
             f'{sun(430, 1020)}{cloud(300 + (t*10) % 80, 990, 0.55)}'
             f'<path d="M{wx0-20} 1330 Q 300 1250 380 1300 T {wx1+30} 1280 V{wy1} H{wx0-20}Z" fill="#a8d9b4"/>'
             f'{tree(260, 1370, 0.7, far=True)}{tree(470, 1360, 0.8, far=True)}'
             f'<path d="M{wx0-20} 1380 Q 320 1340 420 1372 T {wx1+30} 1360 V{wy1} H{wx0-20}Z" fill="#8ccc7f"/></g>')
    o.append(f'<path d="{win}" fill="none" stroke="#f6f1e6" stroke-width="26"/><path d="{win}" fill="none" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{cx} {wy0} V{wy1} M{wx0} 1150 H{wx1}" stroke="#f6f1e6" stroke-width="14"/>')
    o.append(f'<path d="M{cx-7} {wy0+4} V{wy1} M{cx+7} {wy0+4} V{wy1}" stroke="{OL}" stroke-width="3" opacity="0.5"/>')
    o.append(f'<rect x="{wx0-24}" y="{wy1}" width="{wx1-wx0+48}" height="22" rx="6" fill="#f6f1e6" stroke="{OL}" stroke-width="5"/>')
    # empty mat rack (3 bare pegs, faint outlines of missing mats)
    rx0 = 590
    o.append(f'<rect x="{rx0}" y="1150" width="70" height="330" rx="10" fill="#c98b52" stroke="{OL}" stroke-width="5"/>')
    for j in range(3):
        yy = 1200 + j * 100
        o.append(f'<rect x="{rx0+68}" y="{yy-8}" width="34" height="16" rx="6" fill="#8a5a32" stroke="{OL}" stroke-width="4"/>')
        o.append(f'<rect x="{rx0+74}" y="{yy+12}" width="46" height="70" rx="20" fill="none" stroke="#b9a48a" stroke-width="4" stroke-dasharray="10 8"/>')
    # wall screen with the pose
    o.append(tv_screen(t))
    # baseboard
    o.append(f'<rect x="-400" y="{FLOOR-40}" width="1900" height="40" fill="#f6f1e6" stroke="{OL}" stroke-width="5"/>')
    # floor (parquet) + under-floor section
    o.append(f'<rect x="-400" y="{FLOOR}" width="1900" height="34" fill="#d9a06a" stroke="{OL}" stroke-width="5"/>')
    for k in range(-4, 16):
        x = k * 120 + (40 if k % 2 else 0)
        o.append(f'<path d="M{x} {FLOOR+3} v28" stroke="#a86e3c" stroke-width="4"/>')
    o.append(f'<rect x="-400" y="{FLOOR+4}" width="1900" height="7" fill="#f0c48e" opacity="0.7"/>')
    o.append(f'<rect x="-400" y="{FLOOR+34}" width="1900" height="600" fill="#4a3428"/>')
    for k in range(-3, 10):
        x = k * 170 + 40
        o.append(f'<rect x="{x}" y="{FLOOR+34}" width="58" height="84" fill="#8a5a32" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{x+8} {FLOOR+50} h40 M{x+8} {FLOOR+70} h40" stroke="#6a4226" stroke-width="3"/>')
    o.append(f'<path d="M-400 {FLOOR+150} H1500" stroke="{OL}" stroke-width="34"/><path d="M-400 {FLOOR+150} H1500" stroke="#5aa0d8" stroke-width="22"/>'
             f'<path d="M-400 {FLOOR+145} H1500" stroke="#a8d4f4" stroke-width="5"/>')
    for x in (220, 760):
        o.append(f'<rect x="{x}" y="{FLOOR+132}" width="20" height="38" rx="4" fill="#8b96a4" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="-400" y="{FLOOR+200}" width="1900" height="500" fill="#8a8e9c"/>')
    o.append(f'<path d="M-400 {FLOOR+200} H1500" stroke="{OL}" stroke-width="5"/>')
    rnd = random.Random(7)
    for k in range(26):
        x = -100 + k * 55 + rnd.uniform(-15, 15)
        y = FLOOR + 230 + rnd.uniform(0, 110)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(8,18):.0f}" ry="{rnd.uniform(5,10):.0f}" fill="#737786" opacity="0.8"/>')
    return "".join(o)


def sunbeams(t):
    a = 0.13 + 0.02 * math.sin(t * 1.3)
    o = [f'<path d="M210 900 L540 900 L1000 {FLOOR} L520 {FLOOR}Z" fill="#fff6cf" opacity="{a:.2f}"/>',
         f'<path d="M300 1000 L460 1000 L860 {FLOOR} L640 {FLOOR}Z" fill="#fffbe8" opacity="{a*0.9:.2f}"/>']
    if t >= T_P4:
        k = eout(seg(t, T_P4, T_P4 + 0.5))
        o.append(f'<circle cx="{MAT_C}" cy="{N_SIT-20}" r="{200*k:.0f}" fill="url(#halo)" opacity="{0.9*k:.2f}"/>')
    return "".join(o)


def zzz(x, y, t, t0):
    o = []
    for j in range(3):
        q = ((t - t0) * 0.6 + j / 3) % 1
        sz = 48 + 40 * q
        o.append(f'<text x="{x + 60*q + j*4:.0f}" y="{y - 110*q:.0f}" font-family="Fredoka" font-weight="700" font-size="{sz:.0f}" fill="#ffffff" stroke="{OL}" stroke-width="6" paint-order="stroke" opacity="{(1-q)*0.95:.2f}">z</text>')
    return "".join(o)


def leaf_hat(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale(0.55)">'
            '<path d="M0 60 C -90 40 -100 -60 0 -70 C 100 -60 90 40 0 60Z" fill="#3f9a48" stroke="#221c2e" stroke-width="7"/>'
            '<path d="M-70 -20 L-30 -10 M-78 14 L-30 8 M70 -20 L30 -10 M78 14 L30 8" stroke="#f3e6cf" stroke-width="10" stroke-linecap="round"/>'
            '<path d="M0 -60 V52" stroke="#2f7a36" stroke-width="5"/></g>')


# ---------------------------------------------------------------- camera
CAM = [(0.0, (470, 1290, 1.45)), (1.0, (490, 1290, 1.47)), (T_SHOVE + 0.05, (520, 1290, 1.42)), (1.45, (620, 1290, 1.38)),
       (2.6, (640, 1295, 1.42)), (3.3, (650, 1295, 1.40)), (4.2, (640, 1290, 1.42)), (T_WRAP1, (580, 1270, 1.40)),
       (T_NTOP + 0.1, (530, 1265, 1.42)), (7.6, (535, 1270, 1.44)), (T_BURST - 0.05, (540, 1285, 1.52)),
       (T_BURST + 0.35, (400, 1270, 1.32)), (T_NPOT + 0.1, (390, 1290, 1.40)), (10.2, (400, 1295, 1.42)),
       (11.4, (400, 1300, 1.48)), (12.3, (470, 1300, 1.42)), (T_OFF, (600, 1290, 1.36)), (T_HIT + 0.15, (630, 1290, 1.32)),
       (T_P4, (680, 1295, 1.42)), (DUR, (680, 1300, 1.48))]
SHAKES = [(T_GRAB, 4, 0.15), (T_ROLLHIT, 7, 0.25), (T_GLAND, 9, 0.25), (T_BUMP, 7, 0.2), (T_WRAP1 - 0.2, 6, 0.2),
          (T_BURST, 16, 0.35), (T_NPOT, 8, 0.25), (T_GLAND2, 10, 0.25), (T_HIT, 14, 0.3), (T_BOWL, 9, 0.5)]

EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.22"/></radialGradient>'
              '<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4dcc0"/>'
              '<stop offset="0.6" stop-color="#f7e6cf"/><stop offset="1" stop-color="#efd6b6"/></linearGradient>'
              '<radialGradient id="halo"><stop offset="0" stop-color="#fff6c0" stop-opacity="0.8"/><stop offset="1" stop-color="#fff6c0" stop-opacity="0"/></radialGradient>')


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
    ms = mat_state(t)
    L = [world_back(t), sunbeams(t)]
    L.append(pot_back())
    L.append(stool_bowl(t))
    # foam blocks (bottom one stays, top one is Nibbo's)
    L.append(foam_block(BLK_X, FLOOR - BLK_H / 2, 0, "#8fd4ff", "#5aa0d8"))
    bx, by = block_top_pos(t)
    block_in_hands = T_PICK <= t < T_SLIDE1
    block_under = T_SLIDE1 <= t
    if not block_in_hands and not block_under:
        L.append(foam_block(bx, by))
    # shadows
    if not n["pot"]:
        L.append(shadow(n["x"], FLOOR - 2, 110 * (1 - 0.3 * cl((N_FLOOR - n["y"]) / 300)), 1.0))
    L.append(shadow(g["x"], FLOOR - 2, 130 * (1 - 0.3 * cl((G_FLOOR - g["y"]) / 300)), 1.0))
    if block_under:
        L.append(foam_block(bx, by))
    # mat
    if ms["flat"]:
        x0, x1 = ms["flat"]
        L.append(mat_flat_svg(x0, x1, t, ms["wave"]))
    if ms["roll"]:
        L.append(roll_svg(*ms["roll"]))
    # characters
    NB_ = []
    if n["pot"]:
        NB_.append(n_body(ctx, n, t) + n_hands(n))
        if n["leaf"]:
            NB_.append(leaf_hat(n["x"] + 10, n["y"] - NR + 6, 14 + 6 * math.sin(t * 5)))
        L += NB_
        L.append(pot_front(t, max(0.0, 1 - (t - T_NPOT) / 0.6) * 8 if t >= T_NPOT else 0))
    else:
        L.append(pot_front(t))
    gsv = arms_only(g["x"], g["y"], GR * min(g["sx"], g["sy"]), g["hands"], "#7a4ccc", 13) + draw_g7(ctx, g, t) + band_svg(g) + g_hands(g)
    nsv = ""
    if not n["pot"]:
        nsv = arms_only(n["x"], n["y"], NR * min(n["sx"], n["sy"]), n["hands"], "#f0a21c", 10) + draw_n7(ctx, n, t) + n_hands(n)
        if n["leaf"]:
            nsv += leaf_hat(n["x"] + 10, n["y"] - NR + 6, 14 + 6 * math.sin(t * 5))
        if block_in_hands:
            nsv += foam_block(bx, by, 0) + n_hands(n)
    L.append(gsv)
    L.append(nsv)
    L.append(bowl_fly(t, g))

    # ---------------- fx
    FX = []
    if T_GRAB <= t < T_GRAB + 0.3:
        FX.append(impact(420, 1620, seg(t, T_GRAB, T_GRAB + 0.3)))
    if 0.35 <= t < T_SHOVE:
        FX.append(bolt(330, 1560, 525, 1560, ((t - 0.35) * 2.5) % 1 * 0.9, t))
    if T_SHOVE <= t < T_SHOVE + 0.3:
        FX.append(speed_lines(560, 1660, 0, 0.8))
    if T_ROLLHIT <= t < T_ROLLHIT + 0.3:
        FX.append(impact(500, 1640, seg(t, T_ROLLHIT, T_ROLLHIT + 0.3)))
    if T_NLAND <= t < 2.05:
        FX.append(stars_ring(880, N_FLOOR - 120, t, 60))
    if T_P1 <= t < T_P1 + 1.0:
        FX.append(om_rings(MAT_C, G_SIT - 60, seg(t, T_P1, T_P1 + 1.0)))
    if T_BUMP <= t < T_BUMP + 0.3:
        FX.append(impact(650, 1560, seg(t, T_BUMP, T_BUMP + 0.3)))
    if T_NLAND2 <= t < T_NLAND2 + 0.3:
        FX.append(dust(900, FLOOR, seg(t, T_NLAND2, T_NLAND2 + 0.4), 5, 120))
    if T_IDEA <= t < T_IDEA + 0.6:
        FX.append(symbol(900, 1390, "!", seg(t, T_IDEA, T_IDEA + 0.6)))
    if T_ROLL1 <= t < T_ROLL1 + 0.3:
        FX.append(impact(650, 1620, seg(t, T_ROLL1, T_ROLL1 + 0.3), "#ffffff"))
    if T_P2 + 0.1 <= t < T_STOP:
        FX.append(stars_ring(g["x"], g["y"] - 40, t, 60))
    if T_INH0 <= t < T_BURST:
        FX.append(sweat(g["x"] + 120, g["y"] - 120, ((t - T_INH0) * 2.5) % 1))
    if T_BURST <= t < T_BURST + 0.4:
        FX.append(burst_lines(log_x(T_BURST), FLOOR - LOG_R, seg(t, T_BURST, T_BURST + 0.4), 150, 290, 12))
        FX.append(impact(log_x(T_BURST), FLOOR - LOG_R - 100, seg(t, T_BURST, T_BURST + 0.35), "#ffffff"))
    if T_BURST + 0.05 <= t < T_NPOT:
        FX.append(speed_lines(n["x"] + 60, n["y"], 200, 0.7))
    if T_NPOT <= t < T_NPOT + 0.35:
        FX.append(burst_lines(POT_X, 1500, seg(t, T_NPOT, T_NPOT + 0.35), 60, 170, 9, "#bff0a8"))
    if T_GLAND2 <= t < 9.4:
        FX.append(stars_ring(MAT_C, G_SIT - 130, t, 70))
    if T_SLEEP <= t < T_HIT:
        FX.append(zzz(g["x"] + 20, g["y"] - 100, t, T_SLEEP))
    if T_SHAKE <= t < T_SHAKE + 0.6:
        p = seg(t, T_SHAKE, T_SHAKE + 0.6)
        FX.append(leaf_hat(192 + 160 * p, N_FLOOR - NR - 30 - 120 * math.sin(math.pi * p) + 200 * p * p, 14 + 400 * p))
    if T_SLY <= t < T_SLY + 0.5:
        FX.append(glint(250, 1440, seg(t, T_SLY, T_SLY + 0.5), 0.7))
    if T_CREEP + 0.1 <= t < T_HIT:
        FX.append(speed_lines(g["x"] - 140, g["y"], 0, cl((t - T_CREEP) / 0.8) * 0.8))
    if T_HIT <= t < T_HIT + 0.3:
        FX.append(impact(g["x"] + 120, FLOOR - 60, seg(t, T_HIT, T_HIT + 0.3)))
    if T_BOWL <= t < T_BOWL + 0.35:
        FX.append(impact(g["x"], g["y"] - 150, seg(t, T_BOWL, T_BOWL + 0.35)))
    if T_PULL1 <= t < T_PULL1 + 0.3:
        FX.append(dust(MAT_L + 10, FLOOR, seg(t, T_PULL1, T_PULL1 + 0.35), 4, 80))
    if T_NSIT3 <= t < T_NSIT3 + 0.3:
        FX.append(dust(MAT_C, FLOOR, seg(t, T_NSIT3, T_NSIT3 + 0.35), 5, 120))
    if T_P4 <= t < T_P4 + 1.0:
        FX.append(om_rings(MAT_C, N_SIT - 40, seg(t, T_P4, T_P4 + 1.0)))
    if T_SLIP + 0.3 <= t < T_LIFTBOWL:
        FX.append(rings_small(g["x"] - 90, g["y"] + 20, t))
    if T_WINK + 0.05 <= t < T_WINK + 0.6:
        FX.append(glint(MAT_C + 60, N_SIT - 50, seg(t, T_WINK + 0.05, T_WINK + 0.6), 1.0))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#f4dcc0"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    layers = [hook_title(t + 0.12, "Who gets the", "LAST YOGA MAT?")]
    if t >= T_P1:
        k, t0 = pose_now(t)
        layers.append(counter(t, f"{k}/4", "POSE", k, 4, bump_t=t0))
    return overlay(svg, *layers)


def om_rings(x, y, p):
    o = []
    for j in range(3):
        q = cl(p * 1.3 - j * 0.15)
        if q <= 0 or q >= 1:
            continue
        rr = 60 + q * 140
        o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rr:.1f}" ry="{rr*0.5:.1f}" fill="none" stroke="#fff3b0" stroke-width="6" opacity="{(1-q)*0.85:.2f}"/>')
    return "".join(o)


def rings_small(x, y, t):
    o = []
    for j in range(2):
        q = (t * 1.5 + j / 2) % 1
        o.append(f'<path d="M{x-20-30*q:.1f} {y-10-14*q:.1f} q-10 14 0 28" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.5, 1.3)
    sfx(T_GRAB, "slap", 0.9, 1.0); sfx(T_GRAB + 0.03, "slap", 0.7, 1.35)
    sfx(0.35, "strain", 0.6, 0.9); sfx(0.5, "grumble", 0.5, 0.9); sfx(0.62, "strain", 0.5, 1.6)
    sfx(0.85, "squeak", 0.3, 1.2)
    sfx(T_SHOVE, "whoosh", 0.7, 0.9); sfx(T_SHOVE + 0.02, "roller", 0.9, 1.2)
    sfx(T_ROLLHIT, "bonk", 0.8, 1.2); sfx(T_ROLLHIT + 0.03, "yelp", 0.6, 1.8)
    sfx(T_UNROLLED, "slap", 0.6, 0.8)
    sfx(T_SHOVE + 0.15, "hop", 0.5, 0.9)
    sfx(T_GLAND, "thud", 0.7, 0.9); sfx(T_GLAND + 0.02, "squish", 0.4, 0.8)
    sfx(T_NLAND, "thud", 0.6, 1.4); sfx(T_NLAND + 0.1, "whirr", 0.3, 1.6)
    sfx(T_P1, "ding", 0.8, 1.0); sfx(T_P1 + 0.05, "shine", 0.4, 0.8)
    sfx(T_P1 + 0.15, "mumble", 0.35, 0.6)
    sfx(T_NHOP, "hop", 0.5, 1.4); sfx(T_NSIT, "squish", 0.4, 1.4)
    sfx(T_NSIT + 0.2, "ahh", 0.3, 1.6)
    sfx(T_PEEK1, "tap", 0.3, 1.0)
    sfx(T_BUMP, "rubber_bump", 0.9, 0.9); sfx(T_BUMP + 0.02, "boing", 0.7, 1.1); sfx(T_BUMP + 0.04, "yelp", 0.5, 1.9)
    sfx(T_NLAND2, "thud", 0.6, 1.5)
    sfx(3.5, "grumble", 0.4, 1.8)
    sfx(T_IDEA, "pop", 0.6, 1.3)
    sfx(T_ROLL0, "roller", 0.6, 0.8); sfx(T_ROLL0 + 0.4, "drag", 0.4, 1.2)
    sfx(T_ROLL1, "squish", 0.8, 0.7); sfx(T_ROLL1 + 0.02, "thunk", 0.6, 1.0); sfx(T_ROLL1 + 0.05, "gasp", 0.5, 0.9)
    sfx(T_NHOP2, "hop", 0.5, 1.5); sfx(T_NTOP, "tap", 0.5, 1.2)
    sfx(T_P2, "ding", 0.8, 1.12); sfx(T_P2 + 0.05, "shine", 0.35, 0.9)
    for k in range(14):
        sfx(5.55 + k * 0.155, "tiptoe", 0.35, 1.2 + 0.1 * (k % 2))
    sfx(5.6, "ball_roll", 0.6, 0.9); sfx(6.3, "ball_roll", 0.5, 1.0); sfx(6.9, "ball_roll", 0.5, 0.95)
    sfx(5.7, "whirr", 0.4, 1.0); sfx(6.5, "whirr", 0.4, 1.2)
    sfx(5.9, "laugh", 0.45, 1.7); sfx(7.0, "laugh", 0.4, 1.8)
    sfx(T_ANGRY, "grumble", 0.7, 0.8)
    sfx(T_INH0, "inhale", 0.9, 0.8); sfx(T_INH0 + 0.2, "creak", 0.5, 1.0); sfx(T_INH0 + 0.3, "strain", 0.5, 0.8)
    sfx(T_BURST, "sproing", 0.9, 0.9); sfx(T_BURST, "cork_pop", 0.8, 0.7); sfx(T_BURST + 0.02, "whoosh", 0.7, 0.8)
    sfx(T_BURST + 0.03, "slap", 0.6, 0.7)
    sfx(T_BURST + 0.06, "yelp", 0.6, 1.9); sfx(T_BURST + 0.15, "fall_whistle", 0.4, 1.6)
    sfx(T_GLAND2, "thud", 0.8, 0.85)
    sfx(T_NPOT, "crash_bush", 0.9, 1.2); sfx(T_NPOT + 0.02, "plop", 0.5, 1.2)
    sfx(T_P3, "ding", 0.8, 0.95); sfx(T_P3 + 0.05, "shine", 0.35, 0.8)
    sfx(T_PEEK, "pop", 0.4, 1.5)
    sfx(T_LIE0, "ahh", 0.7, 0.8)
    for k in range(3):
        sfx(T_SLEEP + 0.1 + k * 1.1, "snore_in", 0.5, 0.9)
        sfx(T_SLEEP + 0.65 + k * 1.1, "snore_out", 0.4, 0.9)
    sfx(T_OUT0, "hop", 0.4, 1.5); sfx(T_OUT1, "tap", 0.4, 1.3)
    sfx(T_SHAKE, "rustle", 0.6, 1.2)
    sfx(T_SLY, "sneak", 0.4, 1.1)
    sfx(T_PICK, "rub_squeak", 0.4, 1.3)
    sfx(T_LIFT0, "creak", 0.4, 1.4)
    sfx(T_SLIDE0, "paper_slide", 0.5, 0.8); sfx(T_DROP, "tap", 0.5, 0.8)
    sfx(T_CREEP, "creak", 0.35, 0.8)
    sfx(12.7, "ball_roll", 0.6, 0.85); sfx(13.2, "ball_roll", 0.7, 1.0)
    sfx(12.9, "laugh", 0.3, 1.9)
    sfx(T_OFF, "thud", 0.5, 1.0)
    sfx(T_HIT, "wood_bump", 0.9, 0.9); sfx(T_HIT, "bonk", 0.8, 0.8); sfx(T_HIT + 0.04, "clatter", 0.6, 1.1)
    sfx(T_HIT + 0.08, "gasp", 0.5, 0.85); sfx(T_HIT + 0.1, "whoosh", 0.4, 1.4)
    sfx(T_PULL0, "paper_slide", 0.5, 1.1); sfx(T_PULL1, "slap", 0.5, 0.9)
    sfx(T_BOWL, "gong", 0.9, 1.6); sfx(T_BOWL, "bonk", 0.6, 1.1); sfx(T_BOWL + 0.02, "glass_clang", 0.4, 0.7)
    sfx(T_BOWL + 0.1, "wobble", 0.5, 1.0)
    sfx(T_NHOP3, "hop", 0.5, 1.4); sfx(T_NSIT3, "squish", 0.4, 1.4)
    sfx(T_P4, "ding", 0.9, 1.25); sfx(T_P4 + 0.04, "shine", 0.6, 1.0); sfx(T_P4 + 0.1, "ahh", 0.4, 1.6)
    sfx(T_SLIP, "clank", 0.4, 1.3); sfx(T_SLIP + 0.15, "grumble", 0.6, 0.7)
    sfx(T_LIFTBOWL, "grumble", 0.5, 0.9)
    sfx(T_WINK, "shine", 0.7, 1.35)
