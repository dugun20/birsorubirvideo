"""Grumpo & Nibbo — Episode 96: 2 lanes become 1 – nobody yields! (traffic jam merge, front view, 60 fps).

1 thing, 2 people: ONE gap where two jammed lanes funnel into one (cones + merge sign). Grumpo's purple
convertible and Nibbo's little yellow one sit side by side at the funnel mouth; neither lets the other in.
Structure E (one escalating gag): the inch war grows each round.
  0. Inch war: they creep forward in turns, a little more each time, until the bumpers touch (tink) - glare.
  1. Horns: Grumpo's huge HONK blasts Nibbo sideways; her tiny 'meep' makes him laugh - so she machine-guns
     meep-meep-meep until he covers his ears... and sneaks her nose ahead while his hands are off the wheel.
  2. Bumps: Grumpo shoves her car up on two wheels; her springy little car crouches and hops back,
     tipping his car onto two wheels.
  3. Burnout: both rev, tyres smoke, both lunge - and wedge side by side in the funnel (cones fly),
     cheeks squashed together, wheels spinning while the whole jam behind honks.
End (peace / literal merge): the squeeze pops Nibbo's lighter car out like a seed; Grumpo's car shoots into
the gap - he fist-pumps - and her car lands on his head. A beat of glares... she meeps happily, he sighs,
smiles, honks along, and the two-storey 'merged' car rolls through the gap together. Nibbo winks.
Hook: "2 lanes become 1," / "NOBODY YIELDS!" (no counter)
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



# ================================================================ EPISODE 96
DUR = 19.0
HORIZON = 1000.0
YB0 = 1650.0
NX0, GX0 = 300.0, 780.0
GW, NW = 400.0, 360.0          # car widths (local units)
G_CY, N_CY = -335.0, -305.0    # character centre inside the car (local)
WHEEL_Y = -228.0
GCAR = ("#6c46c8", "#4a2c96", "#9a7ae8")   # base, shade, light
NCAR = ("#ffb11f", "#e0860a", "#ffd86a")
ASPH, ASPH2 = "#5d6272", "#4b4f5e"

# ---------------------------------------------------------------- times
T_TINK = 2.82
T_HONK0, T_HONK1 = 3.58, 4.35
T_MEEP1 = 4.55
T_LAUGH0, T_LAUGH1 = 4.7, 5.3
T_MEEPS0 = 5.35
T_EARS0, T_EARS1 = 5.45, 6.25
T_SNEAK = 5.85
T_NOTICE = 6.28
T_GBUMP = 6.85
T_NCROUCH, T_NHOP, T_NHIT = 7.5, 7.75, 7.95
T_REV0, T_LUNGE, T_WEDGE = 8.8, 9.35, 9.6
T_STUCK1 = 11.2
T_POP = 11.45
T_LURCH = 11.5
T_PUMP = 11.95
T_LOOKUP = 12.3
T_LAND = 12.6
T_UP = 13.4
T_NMEEP = 14.2
T_SIGH = 14.95
T_DUO = 15.45
T_DRIVE0, T_DRIVE1 = 15.65, 17.7
T_WINK = 17.5

# creeps: (t0, dur, dx, dy)
N_MOVES = [(0.30, 0.22, 6, 22), (1.25, 0.22, 8, 30), (2.20, 0.12, 4, 10), (2.50, 0.12, 4, 10),
           (T_SNEAK, 0.3, 10, 34), (T_GBUMP, 0.35, -66, 0), (T_NHOP, 0.2, 62, 0), (T_LUNGE, 0.25, 40, 55)]
G_MOVES = [(0.80, 0.22, -6, 30), (1.72, 0.22, -10, 36), (2.35, 0.12, -4, 10), (2.65, 0.12, -4, 10),
           (6.55, 0.3, -36, 0), (6.9, 0.3, 14, 0), (T_NHIT, 0.3, 28, 0), (T_LUNGE, 0.25, -40, 55)]


def ps(yb):
    """perspective scale of something standing at depth yb."""
    return 1 + (yb - YB0) * 0.0011


def road_hw(y):
    return 40 + (y - HORIZON) * 0.72


def moves(t, base, mv):
    x, y = base
    for t0, d, dx, dy in mv:
        p = eout(seg(t, t0, t0 + d))
        x += dx * p
        y += dy * p
    return x, y


def wob(t, t0, d, amp, f=22):
    k = t - t0
    if 0 <= k < d:
        return amp * math.sin(k * f) * (1 - k / d)
    return 0.0


# ---------------------------------------------------------------- car states
def n_car(t):
    x, yb = moves(t, (NX0, YB0), N_MOVES)
    c = {"x": x, "yb": yb, "rot": 0.0, "piv": 0.0, "sx": 1.0, "sy": 1.0, "s": ps(yb), "rev": 0.0, "fly": False}
    # creep nose-dips
    for t0, d, dx, dy in N_MOVES[:5]:
        c["sy"] *= squash(t, t0 + d, 0.22, 0.05)[1]
    # shoved: up on two (left) wheels
    if T_GBUMP <= t < T_GBUMP + 0.9:
        p = seg(t, T_GBUMP, T_GBUMP + 0.55)
        c["rot"] = -15 * math.sin(math.pi * p) + wob(t, T_GBUMP + 0.55, 0.35, 3)
        c["piv"] = -(NW / 2 - 40)
    # crouch + spring hop
    if T_NCROUCH <= t < T_NHOP:
        c["sy"] *= 1 - 0.16 * eio(seg(t, T_NCROUCH, T_NHOP))
    if T_NHOP <= t < T_NHIT + 0.25:
        c["yb"] -= hop(t, T_NHOP, T_NHIT + 0.05, 46)
        c["sy"] *= 1.06 if t < T_NHIT else squash(t, T_NHIT, 0.25, 0.12)[1]
    # revving / wedged
    if T_REV0 <= t < T_LUNGE:
        c["rev"] = 1.0
    if T_WEDGE <= t < T_POP:
        c["rev"] = 1.0
        c["sx"] = lerp(1.0, 0.86, eout(seg(t, T_WEDGE, T_WEDGE + 0.15)))
        c["sy"] *= lerp(1.0, 1.05, eout(seg(t, T_WEDGE, T_WEDGE + 0.15)))
        if t >= T_STUCK1:  # squeezed upward like a seed
            p = eio(seg(t, T_STUCK1, T_POP))
            c["yb"] -= 46 * p
            c["sx"] = lerp(0.86, 0.8, p)
            c["sy"] *= 1 + 0.1 * p
    if T_LUNGE <= t < T_WEDGE:
        c["rev"] = 0.6
    # flight onto Grumpo's head
    if t >= T_POP:
        g = g_car(t)
        p0x, p0y = moves(T_POP, (NX0, YB0), N_MOVES)
        p0y -= 46
        s0 = ps(p0y + 46)
        s1 = g["s"] * 0.94
        hx_, hy_ = g_head_top(t, g)
        head = (hx_, hy_ + 58 * s1)   # body underside rests on his head, tyres hang beside it
        if t < T_LAND:
            p = seg(t, T_POP, T_LAND)
            c["x"] = lerp(p0x, head[0], eio(p))
            c["yb"] = lerp(p0y, head[1], p) - 4 * 430 * p * (1 - p)
            c["rot"] = 360 * eio(p)
            c["piv"] = 0.0
            c["s"] = lerp(s0, s1, p)
            c["sx"], c["sy"] = lerp(0.85, 1.0, seg(t, T_POP, T_POP + 0.2)), lerp(1.2, 1.0, seg(t, T_POP, T_POP + 0.3))
        else:
            c["x"], c["yb"] = head
            c["s"] = s1
            c["rot"] = wob(t, T_LAND, 0.8, 5, 18) + 2.5 * math.sin((t - T_LAND) * 3) * cl(t - T_LAND - 0.8)
            c["piv"] = 0.0
            c["sx"], c["sy"] = squash(t, T_LAND, 0.35, 0.18)
            # bounce on the springy head
            c["yb"] -= 10 * math.sin((t - T_LAND) * 16) * max(0, 1 - (t - T_LAND) / 0.8) if t < T_LAND + 0.8 else 0
            if t >= T_DRIVE0:
                c["yb"] -= abs(math.sin((t - T_DRIVE0) * 9)) * 10 * (1 - seg(t, T_DRIVE1 - 0.2, T_DRIVE1 + 0.2))
        c["fly"] = True
    return c


def g_car(t):
    x, yb = moves(t, (GX0, YB0), G_MOVES)
    c = {"x": x, "yb": yb, "rot": 0.0, "piv": 0.0, "sx": 1.0, "sy": 1.0, "rev": 0.0, "fly": False}
    for t0, d, dx, dy in G_MOVES[:4]:
        c["sy"] *= squash(t, t0 + d, 0.22, 0.05)[1]
    # honk recoil
    c["sy"] *= squash(t, T_HONK0, 0.25, 0.05)[1]
    # hit by Nibbo: up on two (right) wheels
    if T_NHIT <= t < T_NHIT + 0.95:
        p = seg(t, T_NHIT, T_NHIT + 0.6)
        c["rot"] = 13 * math.sin(math.pi * p) + wob(t, T_NHIT + 0.6, 0.35, -3)
        c["piv"] = GW / 2 - 40
    if T_REV0 <= t < T_LUNGE:
        c["rev"] = 1.0
    if T_LUNGE <= t < T_WEDGE:
        c["rev"] = 0.6
    if T_WEDGE <= t < T_POP:
        c["rev"] = 1.0
        c["sx"] = lerp(1.0, 0.88, eout(seg(t, T_WEDGE, T_WEDGE + 0.15)))
    if t >= T_POP:
        # freed: lurches into the single lane
        p = eout(seg(t, T_LURCH, T_LURCH + 0.4))
        c["x"] = lerp(x, 560.0, p)
        c["yb"] = yb + 50 * p
        c["sx"] = lerp(0.88, 1.0, seg(t, T_POP, T_POP + 0.2))
        c["sy"] *= squash(t, T_LURCH + 0.4, 0.3, 0.08)[1]
    if t >= T_LAND:
        k = t - T_LAND
        c["sy"] *= 1 - 0.1 * math.sin(min(k, 0.6) / 0.6 * math.pi) * max(0, 1 - k / 0.9)
    if t >= T_DRIVE0:
        p = eio(seg(t, T_DRIVE0, T_DRIVE1))
        c["yb"] += 110 * p
        c["rot"] = 1.5 * math.sin((t - T_DRIVE0) * 9) * (1 - seg(t, T_DRIVE1 - 0.2, T_DRIVE1 + 0.2))
        c["piv"] = 0.0
    c["s"] = ps(c["yb"])
    return c


def g_squash(t):
    """vertical squash of Grumpo inside the car (Nibbo's car sitting on his head)."""
    if t < T_LAND:
        return 1.0, 1.0
    k = t - T_LAND
    base = 0.8
    if k < 0.5:
        sy = lerp(0.62, base, eout(k / 0.5)) + 0.06 * math.sin(k * 30) * (1 - k / 0.5)
    else:
        sy = base + 0.015 * math.sin(k * 3)
    return 1 + (1 - sy) * 0.6, sy


def g_head_top(t, g):
    """world point on top of Grumpo's head (bottom of his body stays at the seat)."""
    sx, sy = g_squash(t)
    bottom = G_CY + GR
    top_local = bottom - 2 * GR * sy
    return g["x"], g["yb"] + top_local * g["s"] * g["sy"]


# ---------------------------------------------------------------- character states (car-local)
def g_in(t):
    face, look, lean, rot = "glare", (-0.7, 0), 0.0, 0.0
    hL, hR = (-58, -238), (58, -238)
    if t < 0.8:
        face, look = "glare", (-0.8, 0)
    elif t < 1.25:
        face, look = "smug", (-0.6, 0)
    elif t < 1.72:
        face, look = "glare", (-0.9, 0)
    elif t < 2.2:
        face, look = "smug", (-0.6, 0)
    elif t < T_TINK:
        face, look = "push", (0, 0)
    elif t < T_HONK0 - 0.1:
        face, look, lean, rot = "glare", (-1, 0), -14, -8
    elif t < T_HONK1:
        face, look = "taunt", (-0.8, 0)
        p = seg(t, T_HONK0 - 0.1, T_HONK0)
        hR = (lerp(58, 4, p), lerp(-238, -236, p))
        if t > T_HONK1 - 0.15:
            hR = (lerp(4, 58, seg(t, T_HONK1 - 0.15, T_HONK1)), -238)
    elif t < T_MEEP1 + 0.12:
        face, look = "smug", (-0.7, 0)
    elif t < T_LAUGH1:
        face = "laugh"
        rot = 5 * math.sin(t * 40)
    elif t < T_EARS1:
        face = "pain"
        p = eout(seg(t, T_EARS0 - 0.1, T_EARS0)) * (1 - seg(t, T_EARS1 - 0.1, T_EARS1))
        hL = (lerp(-58, -GR + 2, p), lerp(-238, G_CY - 20, p))
        hR = (lerp(58, GR - 2, p), lerp(-238, G_CY - 20, p))
        rot = 4 * math.sin(t * 30) * p
    elif t < 6.55:
        face, look = "open", (-1, 0)
    elif t < 7.0:
        face, look, lean, rot = "push", (-1, 0), -16, -10
    elif t < 7.7:
        face, look = "smug", (-0.8, 0)
    elif t < T_NHIT:
        face, look = "dazed", (-1, 0)
    elif t < T_NHIT + 0.7:
        face = "yelp"
        lean = 16 * math.sin(math.pi * seg(t, T_NHIT, T_NHIT + 0.7))
        rot = 12 * math.sin(math.pi * seg(t, T_NHIT, T_NHIT + 0.7))
    elif t < T_REV0:
        face, look = "glare", (-1, 0)
    elif t < T_WEDGE:
        face, look = "push", (0, 0)
        rot = 2 * math.sin(t * 50)
    elif t < T_POP:
        face, look = "squish", (-1, 0)
        p = eout(seg(t, T_WEDGE, T_WEDGE + 0.15))
        lean, rot = -44 * p, -14 * p
        rot += 1.5 * math.sin(t * 45)
    elif t < T_PUMP:
        face, look = "dazed", (0, 0)
        lean = -44 * (1 - eout(seg(t, T_POP, T_POP + 0.3)))
    elif t < T_LOOKUP:
        face = "grin"
        p = eout(seg(t, T_PUMP, T_PUMP + 0.15))
        pump = 18 * math.sin((t - T_PUMP) * 22)
        hR = (lerp(58, 150, p), lerp(-238, -470 + pump, p))
    elif t < T_LAND:
        face, look = "yelp", (0, -1)
        hR = (lerp(150, 58, seg(t, T_LOOKUP, T_LOOKUP + 0.2)), lerp(-470, -238, seg(t, T_LOOKUP, T_LOOKUP + 0.2)))
    elif t < T_UP:
        face = "pain"
    elif t < T_SIGH:
        face, look = "glare", (0, -1)
    elif t < T_DUO:
        face = "flat"
    else:
        face = "soft"
        if T_DUO <= t < T_DUO + 0.55:
            p = seg(t, T_DUO, T_DUO + 0.1) * (1 - seg(t, T_DUO + 0.45, T_DUO + 0.55))
            hR = (lerp(58, 4, p), -238)
    return {"face": face, "look": look, "lean": lean, "rot": rot, "hands": [hL, hR]}


def n_in(t):
    face, look, lean, rot = "happy", (0.8, 0), 0.0, 0.0
    hL, hR = (-52, -238), (52, -238)
    if t < 0.3:
        face = "sly"
    elif t < 0.8:
        face, look = "happy", (1, 0)
    elif t < 1.25:
        face, look = "angry", (1, 0)
    elif t < 1.72:
        face = "tongue"
    elif t < T_TINK:
        face, look = "angry", (1, 0)
    elif t < T_HONK0:
        face, look, lean, rot = "angry", (1, 0), 14, 8
    elif t < T_HONK1:
        face = "pain"
        lean, rot = -18, -12 + 3 * math.sin(t * 60)
    elif t < T_MEEP1 - 0.1:
        face = "sly"
    elif t < T_LAUGH0:
        face = "sly"
        p = seg(t, T_MEEP1 - 0.1, T_MEEP1) * (1 - seg(t, T_MEEP1 + 0.1, T_MEEP1 + 0.15))
        hR = (lerp(52, 4, p), -238)
    elif t < T_MEEPS0:
        face = "sulk"
    elif t < T_SNEAK + 0.3:
        face = "giggle"
        q = (t - T_MEEPS0) / 0.13
        press = 1 - abs(math.sin(math.pi * q))
        hR = (lerp(52, 4, 0.8 + 0.2 * press), -238 + 6 * press)
    elif t < 6.6:
        face = "tongue"
    elif t < T_GBUMP:
        face, look = "uhoh", (1, 0)
    elif t < T_GBUMP + 0.6:
        face = "nervous"
        lean = -14 * math.sin(math.pi * seg(t, T_GBUMP, T_GBUMP + 0.6))
    elif t < T_NHOP:
        face, look = "angry", (1, 0)
    elif t < T_NHIT + 0.15:
        face, look = "angry", (1, 0)
    elif t < T_REV0:
        face = "giggle"
    elif t < T_WEDGE:
        face, look = "angry", (0, 0)
        rot = 2 * math.sin(t * 50)
    elif t < T_STUCK1:
        face = "squeezed"
        p = eout(seg(t, T_WEDGE, T_WEDGE + 0.15))
        lean, rot = 40 * p, 14 * p + 1.5 * math.sin(t * 47)
    elif t < T_POP:
        face = "uhoh"
        lean, rot = 40, 14
    elif t < T_LAND:
        face = "gape"
        lean = 40 * (1 - seg(t, T_POP, T_POP + 0.2))
    elif t < T_UP:
        face = "dizzy"
    elif t < T_NMEEP:
        face, look = "innocent", (0, 1)
    elif t < T_SIGH:
        face = "joy"
        hL = (-52, -238)
        hR = (52 + 70 * eout(seg(t, T_NMEEP, T_NMEEP + 0.15)), -238 - 170 * eout(seg(t, T_NMEEP, T_NMEEP + 0.15)) + 10 * math.sin(t * 20))
        if T_NMEEP + 0.2 <= t < T_NMEEP + 0.6:
            hL = (lerp(-52, -6, cl((t - T_NMEEP - 0.2) / 0.08)), -238)
    elif t < T_WINK:
        face = "joy" if t < T_DUO + 0.6 else "happy"
        if T_DUO <= t < T_DUO + 0.55:
            p = seg(t, T_DUO, T_DUO + 0.1) * (1 - seg(t, T_DUO + 0.45, T_DUO + 0.55))
            hL = (lerp(-52, -4, p), -238)
    else:
        face = "wink"
        hR = (52 + 70, -238 - 170 + 10 * math.sin(t * 20))
    return {"face": face, "look": look, "lean": lean, "rot": rot, "hands": [hL, hR]}


# ---------------------------------------------------------------- drawing: props
def car_tr(c):
    s = c["s"]
    return (f'translate({c["x"]:.1f} {c["yb"]:.1f}) scale({s:.4f}) rotate({c["rot"]:.2f} {c["piv"]:.1f} 0) '
            f'scale({c["sx"]:.4f} {c["sy"]:.4f})')


def car_back(W, col, jit=0.0):
    b, d, l = col
    o = []
    # seat back
    o.append(f'<rect x="{-W*0.34:.0f}" y="-372" width="{W*0.68:.0f}" height="170" rx="42" fill="#3a2f45" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{-W*0.28:.0f}" y="-360" width="{W*0.56:.0f}" height="24" rx="12" fill="#55486a"/>')
    # rear deck / fenders seen over the bonnet
    o.append(f'<path d="M{-W*0.5:.0f} -228 Q {-W*0.5:.0f} -284 {-W*0.4:.0f} -286 L{W*0.4:.0f} -286 Q {W*0.5:.0f} -284 {W*0.5:.0f} -228Z" fill="{d}" stroke="{OL}" stroke-width="6"/>')
    return "".join(o)


def car_front(W, col, plate="g", lights=1.0):
    b, d, l = col
    hw = W / 2
    o = []
    # tyres
    for sgn in (-1, 1):
        tx = sgn * (hw - 40)
        o.append(f'<rect x="{tx-34:.0f}" y="-84" width="68" height="86" rx="18" fill="#2a2630" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M{tx-22:.0f} -60 h44 M{tx-22:.0f} -36 h44 M{tx-22:.0f} -12 h44" stroke="#44404e" stroke-width="5"/>')
    # side mirrors
    for sgn in (-1, 1):
        mx = sgn * (hw + 14)
        o.append(f'<path d="M{sgn*(hw-14):.0f} -214 L{mx:.0f} -236" stroke="{OL}" stroke-width="9"/>'
                 f'<ellipse cx="{mx + sgn*8:.0f}" cy="-244" rx="22" ry="16" fill="{b}" stroke="{OL}" stroke-width="6"/>'
                 f'<ellipse cx="{mx + sgn*8:.0f}" cy="-244" rx="12" ry="8" fill="#bfe6ff"/>')
    # body
    o.append(f'<path d="M{-hw:.0f} -70 L{-hw:.0f} -186 Q {-hw:.0f} -230 {-hw*0.66:.0f} -228 Q 0 -212 {hw*0.66:.0f} -228 Q {hw:.0f} -230 {hw:.0f} -186 L{hw:.0f} -70 Q {hw:.0f} -52 {hw-20:.0f} -52 L{-hw+20:.0f} -52 Q {-hw:.0f} -52 {-hw:.0f} -70Z" '
             f'fill="{b}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M{-hw+6:.0f} -112 L{hw-6:.0f} -112 L{hw-6:.0f} -70 Q {hw-6:.0f} -58 {hw-22:.0f} -58 L{-hw+22:.0f} -58 Q {-hw+6:.0f} -58 {-hw+6:.0f} -70Z" fill="{d}"/>')
    o.append(f'<path d="M{-hw*0.6:.0f} -214 Q 0 -200 {hw*0.6:.0f} -214" fill="none" stroke="{l}" stroke-width="9" stroke-linecap="round"/>')
    # dashboard lip + steering wheel
    o.append(f'<path d="M{-hw*0.82:.0f} -226 Q 0 -246 {hw*0.82:.0f} -226" fill="none" stroke="#2b2236" stroke-width="16" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="0" cy="{WHEEL_Y}" rx="64" ry="17" fill="none" stroke="{OL}" stroke-width="15"/>'
             f'<ellipse cx="0" cy="{WHEEL_Y}" rx="64" ry="17" fill="none" stroke="#3a3446" stroke-width="7"/>'
             f'<circle cx="0" cy="{WHEEL_Y - 2}" r="12" fill="#e8304a" stroke="{OL}" stroke-width="5"/>')
    # headlights
    for sgn in (-1, 1):
        hx = sgn * hw * 0.62
        o.append(f'<circle cx="{hx:.0f}" cy="-160" r="31" fill="#fff6c8" stroke="{OL}" stroke-width="6"/>'
                 f'<circle cx="{hx:.0f}" cy="-160" r="19" fill="#ffffff"/>'
                 f'<ellipse cx="{hx-9:.0f}" cy="-170" rx="8" ry="5" fill="#fff" opacity="0.9"/>')
    # grille
    o.append(f'<rect x="{-hw*0.32:.0f}" y="-182" width="{hw*0.64:.0f}" height="56" rx="20" fill="#2b2236" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{-hw*0.24:.0f} -164 h{hw*0.48:.0f} M{-hw*0.24:.0f} -146 h{hw*0.48:.0f}" stroke="#57506a" stroke-width="5" stroke-linecap="round"/>')
    # bumper
    o.append(f'<rect x="{-hw-10:.0f}" y="-100" width="{W+20:.0f}" height="34" rx="17" fill="#c9d0da" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{-hw+10:.0f} -91 h{W-40:.0f}" stroke="#f2f5f9" stroke-width="6" stroke-linecap="round"/>')
    # plate (blank + tiny owner dot)
    pc = "#9466e0" if plate == "g" else "#ffd23c"
    o.append(f'<rect x="-48" y="-98" width="96" height="30" rx="6" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="0" cy="-83" r="9" fill="{pc}" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def car_far(x, yb, s, col, glint=0.0):
    b, d, l = col
    W = 360
    hw = W / 2
    o = [f'<g transform="translate({x:.1f} {yb:.1f}) scale({s:.4f})">']
    for sgn in (-1, 1):
        tx = sgn * (hw - 40)
        o.append(f'<rect x="{tx-32:.0f}" y="-70" width="64" height="72" rx="16" fill="#2a2630" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<path d="M{-hw*0.72:.0f} -220 L{-hw*0.6:.0f} -330 Q {-hw*0.56:.0f} -350 {-hw*0.4:.0f} -350 L{hw*0.4:.0f} -350 Q {hw*0.56:.0f} -350 {hw*0.6:.0f} -330 L{hw*0.72:.0f} -220Z" fill="{d}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M{-hw*0.62:.0f} -228 L{-hw*0.52:.0f} -322 L{hw*0.52:.0f} -322 L{hw*0.62:.0f} -228Z" fill="#33496a"/>'
             f'<path d="M{-hw*0.3:.0f} -322 L{-hw*0.46:.0f} -228 L{-hw*0.32:.0f} -228 L{-hw*0.16:.0f} -322Z" fill="#6f8db4" opacity="0.8"/>')
    o.append(f'<path d="M{-hw:.0f} -60 L{-hw:.0f} -180 Q {-hw:.0f} -224 {-hw*0.7:.0f} -224 L{hw*0.7:.0f} -224 Q {hw:.0f} -224 {hw:.0f} -180 L{hw:.0f} -60Z" fill="{b}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M{-hw+8:.0f} -110 h{W-16:.0f} v46 h{-(W-16):.0f}z" fill="{d}"/>')
    for sgn in (-1, 1):
        o.append(f'<circle cx="{sgn*hw*0.64:.0f}" cy="-160" r="28" fill="#fff6c8" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{-hw*0.3:.0f}" y="-180" width="{hw*0.6:.0f}" height="46" rx="16" fill="#2b2236"/>'
             f'<rect x="{-hw-8:.0f}" y="-96" width="{W+16:.0f}" height="32" rx="16" fill="#c9d0da" stroke="{OL}" stroke-width="6"/>')
    o.append('</g>')
    return "".join(o)


def cone(x, y, s, rot=0.0, piv_y=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f}) rotate({rot:.1f} 0 {piv_y:.1f})">'
            f'<rect x="-46" y="-16" width="92" height="18" rx="5" fill="#2b2236" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-34 -16 L-10 -128 Q 0 -138 10 -128 L34 -16Z" fill="#ff7a1a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-26 -52 L26 -52 L21 -76 L-21 -76Z" fill="#ffffff"/><path d="M-16 -98 L16 -98 L13 -112 L-13 -112Z" fill="#ffffff"/>'
            f'<path d="M-6 -122 L-22 -30" stroke="#ffb06a" stroke-width="6" stroke-linecap="round" opacity="0.8"/></g>')


def merge_sign(x, ground, top):
    icon = (f'<path d="M-38 54 L-38 22 Q -38 4 -10 -10 L-10 -40" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="M38 54 L38 22 Q 38 4 10 -10" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="M-30 -30 L0 -66 L30 -30Z" fill="{OL}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    return (f'<rect x="{x-9}" y="{top+60}" width="18" height="{ground-top-60}" rx="4" fill="#9aa3ae" stroke="{OL}" stroke-width="5"/>'
            f'<g transform="translate({x} {top})"><rect x="-86" y="-86" width="172" height="172" rx="18" transform="rotate(45)" fill="#ffd23a" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="-72" y="-72" width="144" height="144" rx="12" transform="rotate(45)" fill="none" stroke="{OL}" stroke-width="4"/>'
            f'<g transform="scale(0.95)">{icon}</g></g>')


def rings(x, y, p, side=-1, s=1.0, n=3, col="#ffffff"):
    """horn sound rings opening to one side."""
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        q = (p * 1.6 - k * 0.22)
        if not (0 < q < 1):
            continue
        r = (40 + 150 * q) * s
        a0, a1 = (150, 210) if side < 0 else (-30, 30)
        if side == 0:
            a0, a1 = (-120, -60)
        pa = (x + r * math.cos(math.radians(a0)), y + r * math.sin(math.radians(a0)))
        pb = (x + r * math.cos(math.radians(a1)), y + r * math.sin(math.radians(a1)))
        sweep = 1
        o.append(f'<path d="M{pa[0]:.1f} {pa[1]:.1f} A {r:.1f} {r:.1f} 0 0 {sweep} {pb[0]:.1f} {pb[1]:.1f}" fill="none" stroke="{OL}" stroke-width="{16*s:.1f}" stroke-linecap="round" opacity="{(1-q)*0.9:.2f}"/>'
                 f'<path d="M{pa[0]:.1f} {pa[1]:.1f} A {r:.1f} {r:.1f} 0 0 {sweep} {pb[0]:.1f} {pb[1]:.1f}" fill="none" stroke="{col}" stroke-width="{9*s:.1f}" stroke-linecap="round" opacity="{(1-q):.2f}"/>')
    return "".join(o)


def smoke(x, y, t, k=1.0, side=-1, seed=0, dark=False):
    if k <= 0:
        return ""
    o = []
    col, st = ("#d9d9e2", "#9a9aab") if not dark else ("#8a8798", "#5a5768")
    for i in range(5):
        p = (t * 2.2 + i / 5 + seed * 0.37) % 1
        cx = x + side * (20 + 150 * p) + 18 * math.sin(i * 2.1 + seed)
        cy = y - 20 - 60 * p
        r = (18 + 40 * p) * k
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{(1-p)*0.85*k:.2f}"/>')
    return "".join(o)


def exhaust(x, y, t, k=1.0, seed=0):
    if k <= 0:
        return ""
    o = []
    for i in range(3):
        p = (t * 1.4 + i / 3 + seed * 0.29) % 1
        o.append(f'<circle cx="{x + 14*math.sin(p*7+seed):.1f}" cy="{y - 110*p:.1f}" r="{(10 + 26*p)*k:.1f}" fill="#c8c8d4" stroke="#8a8a9c" stroke-width="3" opacity="{(1-p)*0.7:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- characters in car-local space
def draw_g_local(ctx, t, c):
    gi = g_in(t)
    sx, sy = g_squash(t)
    cy = G_CY
    if t >= T_LAND:
        cy = G_CY + GR * (1 - sy)
    x = gi["lean"]
    if t >= T_LAND:
        x = 0
    jit = 0
    if c["rev"] > 0:
        jit = 2.5 * math.sin(t * 70)
    g = G(x + jit, cy, gi["face"], gi["look"], gi["rot"], sx, sy, gi["hands"])
    return g


def draw_n_local(ctx, t, c):
    ni = n_in(t)
    jit = 2.0 * math.sin(t * 66) if c["rev"] > 0 else 0
    return N(ni["lean"] + jit, N_CY, ni["face"], ni["look"], ni["rot"], 1.0, 1.0, ni["hands"])


def car_with_driver(ctx, t, c, kind):
    W = GW if kind == "g" else NW
    col = GCAR if kind == "g" else NCAR
    o = [f'<g transform="{car_tr(c)}">']
    # engine shake
    shake = 0.0
    if c["rev"] > 0:
        shake = 3 * math.sin(t * 80) * c["rev"]
    o.append(f'<g transform="translate({shake:.1f} {abs(shake)*0.5:.1f})">')
    o.append(car_back(W, col))
    if kind == "g":
        ch = draw_g_local(ctx, t, c)
        o.append(arms_only(ch["x"], ch["y"], GR * min(ch["sx"], ch["sy"]), [h for h in ch["hands"] if h], "#7a4ccc", 13))
        o.append(draw_g(ctx, ch, t))
    else:
        ch = draw_n_local(ctx, t, c)
        o.append(arms_only(ch["x"], ch["y"], NR, [h for h in ch["hands"] if h], "#f0a21c", 10))
        o.append(draw_n(ctx, ch, t))
    o.append(car_front(W, col, kind))
    if kind == "g" and T_EARS0 - 0.1 <= t < T_EARS1:
        o.append(hands_only([h for h in ch["hands"] if h], "#b08af0", 24))
    else:
        o.append(g_hands(ch) if kind == "g" else n_hands(ch))
    o.append('</g></g>')
    return "".join(o), ch


def car_pt(c, lx, ly):
    """car-local -> world (ignores tiny shake)."""
    s = c["s"]
    px = lx * c["sx"]
    py = ly * c["sy"]
    a = math.radians(c["rot"])
    qx, qy = px - c["piv"], py
    rx, ry = qx * math.cos(a) - qy * math.sin(a) + c["piv"], qx * math.sin(a) + qy * math.cos(a)
    return c["x"] + rx * s, c["yb"] + ry * s


# ---------------------------------------------------------------- world
rnd = random.Random(96)
FAR = []
for k, y in enumerate([1030, 1060, 1100, 1150, 1215, 1300, 1400]):
    for lane in (-1, 1):
        cols = [("#e8463a", "#b52a22", "#ff7a6a"), ("#38b4a8", "#22857c", "#6fe0d2"), ("#f2f2f2", "#c0c4cc", "#ffffff"),
                ("#3a7ae0", "#2552a8", "#6fa8ff"), ("#7ac04a", "#4f8c2a", "#a8e07a"), ("#ff9a3a", "#d06a14", "#ffc27a")]
        FAR.append((y, lane, cols[(k * 2 + (lane > 0)) % len(cols)], rnd.uniform(-8, 8)))
FAR.sort()

L_CONES = [(78, 1575), (118, 1650), (168, 1735), (228, 1835), (296, 1948)]
R_CONES = [(1080 - x, y) for x, y in L_CONES]
KNOCK = 3   # cone index knocked by the wedge

HONKERS = [(10.0, 4, 1), (10.3, 7, -1), (10.55, 2, -1), (10.8, 9, 1), (11.05, 5, 1)]


def world_back(t):
    o = [f'<rect x="-600" y="-400" width="2300" height="1500" fill="url(#sky2)"/>', sun(880, 620)]
    for (cx0, cy0, s) in [(180, 560, 0.8), (760, 470, 0.9), (1240, 660, 0.7)]:
        o.append(cloud((cx0 + t * 9 * s + 300) % 1800 - 300, cy0, s))
    o.append(hills(-300, 1400, HORIZON))
    # fields
    o.append(f'<rect x="-600" y="{HORIZON-6}" width="2300" height="1300" fill="#7cc65c"/>')
    o.append(f'<rect x="-600" y="{HORIZON-6}" width="2300" height="40" fill="#98d672" opacity="0.6"/>')
    for k in range(14):
        y = HORIZON + 30 + k * k * 6.5
        o.append(f'<path d="M-600 {y:.0f} H1700" stroke="#6ab54e" stroke-width="{3 + k*0.6:.1f}" opacity="0.5"/>')
    # road
    yb = 2100
    hw0, hw1 = road_hw(HORIZON), road_hw(yb)
    o.append(f'<path d="M{540-hw0:.0f} {HORIZON} L{540+hw0:.0f} {HORIZON} L{540+hw1:.0f} {yb} L{540-hw1:.0f} {yb}Z" fill="url(#asph)" stroke="{OL}" stroke-width="5"/>')
    # edge lines
    for sgn in (-1, 1):
        a = 540 + sgn * (hw0 - 6)
        b = 540 + sgn * (hw1 - 40)
        o.append(f'<path d="M{a:.0f} {HORIZON} L{b:.0f} {yb}" stroke="#f4f4f4" stroke-width="12"/>')
    # centre dashes up to the funnel
    y = HORIZON + 6
    while y < 1590:
        s = road_hw(y) / road_hw(YB0)
        L = 150 * s
        w = 3 + 16 * s
        o.append(f'<path d="M540 {y:.1f} L540 {min(y+L, 1590):.1f}" stroke="#f4f4f4" stroke-width="{w:.1f}" stroke-linecap="butt"/>')
        y += L + 120 * s
    # gore hatching outside the funnel (foreground)
    for sgn in (-1, 1):
        cid = f"gore{sgn+1}"
        x0, y0 = (40, 1560)
        x1, y1 = (330, 2010)
        if sgn > 0:
            x0, x1 = 1080 - x0, 1080 - x1
        far = -700 if sgn < 0 else 1780
        o.append(f'<clipPath id="{cid}"><path d="M{x0} {y0} L{x1} {y1} L{x1} 2200 L{far} 2200 L{far} {y0}Z"/></clipPath>')
        st = []
        for k in range(-6, 14):
            xa = 540 + sgn * (k * 90 - 300)
            st.append(f'<path d="M{xa:.0f} 1500 l{sgn*-520:.0f} 700" stroke="#f4f4f4" stroke-width="28" opacity="0.85"/>')
        o.append(f'<g clip-path="url(#{cid})">' + "".join(st) + '</g>')
        o.append(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="#f4f4f4" stroke-width="12"/>')
    # roadside sign + bushes
    o.append(bush_big(60, 1140, 0.45))
    o.append(merge_sign(250, 1175, 1030))
    o.append(bush_big(1040, 1170, 0.5))
    o.append(tufts([300, 360, 960, 1010], 1180))
    return "".join(o)


def far_cars(t, ymax, ymin=0):
    o = []
    for (y, lane, col, jx) in FAR:
        if not (ymin <= y < ymax):
            continue
        hw = road_hw(y)
        x = 540 + lane * hw * 0.5 + jx * hw / 500
        s = hw / road_hw(YB0) * 0.95
        o.append(shadow(x, y - 2, 200 * s, 1.0))
        o.append(car_far(x, y, s, col))
    return "".join(o)


def honk_fx(t):
    o = []
    for t0, idx, side in HONKERS:
        if t0 <= t < t0 + 0.7:
            y, lane, col, jx = FAR[idx]
            hw = road_hw(y)
            x = 540 + lane * hw * 0.5 + jx * hw / 500
            s = hw / road_hw(YB0) * 0.95
            o.append(rings(x, y - 360 * s, seg(t, t0, t0 + 0.7), 0, s * 1.4, 3, "#ffe36a"))
    return "".join(o)


def cone_layer(t, front_of):
    """front_of: draw cones with y in this interval."""
    o = []
    lo, hi = front_of
    for side, lst in ((-1, L_CONES), (1, R_CONES)):
        for i, (x, y) in enumerate(lst):
            if not (lo <= y < hi):
                continue
            s = ps(y) * 0.95
            rot = 0.0
            xx, yy = x, y
            if i == KNOCK and t >= T_WEDGE:
                p = seg(t, T_WEDGE, T_WEDGE + 0.55)
                xx = x + side * 170 * eout(p)
                yy = y + 30 * p - 4 * 110 * p * (1 - p)
                rot = side * 100 * eout(p)
                if p >= 1:
                    rot = side * (90 + 4 * math.sin((t - T_WEDGE) * 6) * max(0, 1 - (t - T_WEDGE - 0.55)))
                o.append(shadow(xx, y + 30 * p, 60 * s, 1.0))
                o.append(cone(xx, yy, s, rot, -20))
                continue
            rot = wob(t, T_WEDGE, 0.6, 8 * side, 26) + wob(t, T_LAND, 0.6, 5 * side, 26)
            o.append(shadow(xx, yy, 60 * s, 1.0))
            o.append(cone(xx, yy, s, rot))
    return "".join(o)


# ---------------------------------------------------------------- camera
CAM = [(0.0, (540, 1290, 1.24)), (1.0, (540, 1300, 1.26)), (2.2, (545, 1320, 1.30)), (T_TINK, (545, 1330, 1.36)),
       (3.5, (545, 1330, 1.36)), (4.0, (530, 1320, 1.30)), (6.2, (540, 1325, 1.30)), (6.8, (520, 1330, 1.28)),
       (8.6, (540, 1335, 1.28)), (T_LUNGE, (545, 1340, 1.30)), (T_WEDGE + 0.2, (548, 1375, 1.40)), (T_STUCK1, (548, 1370, 1.42)),
       (T_POP + 0.25, (550, 1210, 1.02)), (T_LAND, (555, 1200, 1.02)), (T_LAND + 0.6, (560, 1215, 1.08)),
       (T_SIGH, (560, 1220, 1.12)), (T_DRIVE0, (560, 1230, 1.10)), (T_DRIVE1, (560, 1300, 1.04)), (DUR, (560, 1300, 1.05))]
SHAKES = [(T_TINK, 4, 0.15), (T_HONK0, 6, 0.5), (T_GBUMP, 12, 0.3), (T_NHIT, 14, 0.35), (T_WEDGE, 16, 0.35),
          (T_WEDGE + 0.35, 3, 1.4), (T_POP, 10, 0.25), (T_LAND, 22, 0.45)]

EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.22"/></radialGradient>'
              '<linearGradient id="asph" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8e93a2"/>'
              '<stop offset="0.25" stop-color="#6a6f7f"/><stop offset="1" stop-color="#555a69"/></linearGradient>')


def camera(t):
    c = kv(t, CAM)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d) if d < 1 else a)
    return c[0] + amp * math.sin(t * 93), c[1] + amp * math.cos(t * 79), c[2]


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cxx, cyy, z = camera(t)
    nc = n_car(t)
    gc = g_car(t)
    L = [world_back(t)]
    near_y = 1560
    L.append(far_cars(t, near_y))
    L.append(cone_layer(t, (0, 1700)))

    # ground fx behind cars: shadows, tyre smoke
    L.append(shadow(gc["x"], gc["yb"] - 4, 250 * gc["s"], 1.0))
    if not nc["fly"]:
        L.append(shadow(nc["x"], nc["yb"] - 4, 225 * nc["s"], 1.0))
    else:
        # shadow of the flying car on the road / on Grumpo's head
        if t < T_LAND:
            p = seg(t, T_POP, T_LAND)
            sx_ = lerp(nc["x"], gc["x"], 0.5 + 0.5 * p)
            L.append(shadow(sx_, gc["yb"] - 4 + 30 * (1 - p), 220 * nc["s"] * (0.6 + 0.4 * p), 0.8))
    for c, CW, side_seed in ((nc, NW, 1), (gc, GW, 2)):
        if c["rev"] > 0 and not c["fly"]:
            for sgn in (-1, 1):
                px, py = car_pt(c, sgn * (CW / 2 - 40), 0)
                L.append(smoke(px, py, t, 1.1 * c["rev"], sgn, side_seed + sgn, dark=False))
    # exhaust puffs (rising from behind)
    for c, CW, sd in ((nc, NW, 3), (gc, GW, 4)):
        if c["fly"]:
            continue
        k = 0.55 + 0.6 * c["rev"]
        px, py = car_pt(c, CW * 0.42, -250)
        L.append(exhaust(px, py, t * (1 + c["rev"]), k * c["s"], sd))

    # cars: Nibbo first unless stacked (then on top)
    ncar_svg, nch = car_with_driver(ctx, t, nc, "n")
    gcar_svg, gch = car_with_driver(ctx, t, gc, "g")
    if nc["fly"]:
        L.append(gcar_svg)
        L.append(ncar_svg)
    else:
        L.append(ncar_svg)
        L.append(gcar_svg)
    L.append(cone_layer(t, (1700, 3000)))

    # ---------------- fx
    FX = []
    if T_TINK <= t < T_TINK + 0.3:
        mx = (car_pt(nc, NW / 2, -84)[0] + car_pt(gc, -GW / 2, -84)[0]) / 2
        FX.append(impact(mx, car_pt(gc, 0, -84)[1], seg(t, T_TINK, T_TINK + 0.3)))
    if T_TINK <= t < T_HONK0:
        FX.append(sweat(*car_pt(gc, 95, G_CY - 90), seg(t, T_TINK, T_HONK0)))
    # Grumpo's horn
    if T_HONK0 <= t < T_HONK1 + 0.3:
        hx, hy = car_pt(gc, -GW / 2 - 10, -160)
        FX.append(rings(hx, hy, seg(t, T_HONK0, T_HONK1 + 0.3), -1, 1.9 * gc["s"], 4, "#fff6a8"))
        FX.append(burst_lines(*car_pt(gc, 0, WHEEL_Y), seg(t, T_HONK0, T_HONK0 + 0.3), 30, 90, 8, "#fff6a8", 7))
    # Nibbo's tiny meep(s)
    meeps = [T_MEEP1] + [T_MEEPS0 + k * 0.13 for k in range(6)] + [T_NMEEP + 0.22, T_NMEEP + 0.42] + [T_DUO + 0.05]
    for m in meeps:
        if m <= t < m + 0.3:
            hx, hy = car_pt(nc, NW / 2 + 10, -160) if not nc["fly"] else car_pt(nc, 0, N_CY - 140)
            FX.append(rings(hx, hy, seg(t, m, m + 0.3), 1 if not nc["fly"] else 0, 0.55 * nc["s"], 2, "#fff6a8"))
    if T_DUO <= t < T_DUO + 0.6:
        hx, hy = car_pt(gc, GW / 2 + 10, -160)
        FX.append(rings(hx, hy, seg(t, T_DUO, T_DUO + 0.6), 1, 1.2 * gc["s"], 3))
    if T_NOTICE <= t < T_NOTICE + 0.6:
        gx_, gy_ = car_pt(gc, 0, G_CY - 190)
        FX.append(symbol(gx_ + 30, gy_, "!", seg(t, T_NOTICE, T_NOTICE + 0.6)))
    if T_GBUMP <= t < T_GBUMP + 0.3:
        FX.append(impact(*car_pt(nc, NW / 2, -150), seg(t, T_GBUMP, T_GBUMP + 0.3)))
    if T_NHIT <= t < T_NHIT + 0.3:
        FX.append(impact(*car_pt(gc, -GW / 2, -150), seg(t, T_NHIT, T_NHIT + 0.3)))
    if T_WEDGE <= t < T_WEDGE + 0.35:
        mx = (car_pt(nc, NW / 2, -150)[0] + car_pt(gc, -GW / 2, -150)[0]) / 2
        FX.append(impact(mx, car_pt(gc, 0, -150)[1], seg(t, T_WEDGE, T_WEDGE + 0.35), "#ffffff"))
    if T_WEDGE + 0.3 <= t < T_POP:
        FX.append(sweat(*car_pt(gc, 100, G_CY - 80), ((t - T_WEDGE) * 1.6) % 1))
        FX.append(sweat(*car_pt(nc, -70, N_CY - 80), ((t - T_WEDGE) * 1.6 + 0.5) % 1, 0.8))
    FX.append(honk_fx(t))
    if T_POP <= t < T_POP + 0.3:
        FX.append(burst_lines(*car_pt(gc, -GW / 2, -260), seg(t, T_POP, T_POP + 0.3), 40, 140, 10, "#ffffff", 8))
    if T_POP + 0.1 <= t < T_LAND:
        FX.append(speed_lines(nc["x"], nc["yb"] - 200 * nc["s"], -90 if t < (T_POP + T_LAND) / 2 else 90, 0.7))
    if T_LAND <= t < T_LAND + 0.35:
        FX.append(impact(*g_head_top(t, gc), seg(t, T_LAND, T_LAND + 0.35)))
    if T_LAND + 0.05 <= t < T_UP:
        x_, y_ = car_pt(nc, 0, N_CY - 150)
        FX.append(stars_ring(x_, y_, t, 70))
    if T_SIGH <= t < T_SIGH + 0.6:
        x_, y_ = car_pt(gc, 40, G_CY + 40)
        FX.append(puff_lines(x_ + 60, y_ + 30, seg(t, T_SIGH, T_SIGH + 0.6), 20))
    if T_WINK + 0.05 <= t < T_WINK + 0.6:
        x_, y_ = car_pt(nc, 40, N_CY - 40)
        FX.append(glint(x_ + 70, y_ - 40, seg(t, T_WINK + 0.05, T_WINK + 0.6), 1.0))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#78bdf5"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "2 lanes become 1,", "NOBODY YIELDS!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    for k in range(10):
        sfx(k * 1.9, "idle", 0.5, 1.0 + 0.03 * (k % 2))
    for k in range(9):
        sfx(k * 1.9 + 0.95, "idle", 0.35, 1.25)
    sfx(0.0, "car_horn", 0.0, 1.0)
    for t0, d, dx, dy in N_MOVES[:4]:
        sfx(t0, "rev", 0.35, 1.7); sfx(t0 + d, "squeak", 0.35, 1.5)
    for t0, d, dx, dy in G_MOVES[:4]:
        sfx(t0, "rev", 0.45, 1.0); sfx(t0 + d, "squeak", 0.35, 1.0)
    sfx(T_TINK, "tink", 0.9, 1.0); sfx(T_TINK + 0.05, "tink", 0.4, 1.4)
    sfx(3.1, "grumble", 0.5, 0.9)
    sfx(T_HONK0, "honk", 1.0, 0.9)
    sfx(T_HONK0 + 0.05, "yelp", 0.5, 1.9)
    sfx(T_MEEP1, "car_horn", 0.9, 1.7)
    sfx(T_LAUGH0, "laugh", 0.7, 0.8)
    for k in range(6):
        sfx(T_MEEPS0 + k * 0.13, "car_horn", 0.8, 1.7 + 0.04 * (k % 2))
    sfx(T_SNEAK, "rev", 0.4, 1.8); sfx(T_SNEAK + 0.3, "squeak", 0.3, 1.6)
    sfx(T_NOTICE, "gasp", 0.6, 0.9)
    sfx(6.55, "tire_screech", 0.6, 1.2); sfx(6.55, "rev", 0.5, 1.0)
    sfx(T_GBUMP, "rubber_bump", 1.0, 0.9); sfx(T_GBUMP, "bonk", 0.7, 0.9)
    sfx(T_GBUMP + 0.05, "yelp", 0.5, 1.8); sfx(T_GBUMP + 0.5, "thud", 0.6, 1.3)
    sfx(7.2, "laugh", 0.4, 0.9)
    sfx(T_NCROUCH, "stretch" if False else "squeak", 0.4, 0.8)
    sfx(T_NHOP, "boing", 0.8, 1.3); sfx(T_NHOP, "rev", 0.4, 1.8)
    sfx(T_NHIT, "rubber_bump", 1.0, 0.8); sfx(T_NHIT, "bonk", 0.8, 0.7)
    sfx(T_NHIT + 0.05, "yelp", 0.5, 0.9); sfx(T_NHIT + 0.55, "thud", 0.7, 0.9)
    sfx(T_REV0, "rev", 0.9, 0.8); sfx(T_REV0 + 0.1, "rev", 0.8, 1.5)
    sfx(T_REV0 + 0.5, "rev", 0.8, 0.85); sfx(T_REV0 + 0.55, "rev", 0.7, 1.6)
    sfx(T_LUNGE, "tire_screech", 0.9, 1.0); sfx(T_LUNGE + 0.05, "tire_screech", 0.6, 1.4)
    sfx(T_WEDGE, "metal_crash", 0.7, 1.2); sfx(T_WEDGE, "squish", 0.6, 0.7); sfx(T_WEDGE, "thud", 0.8, 0.8)
    sfx(T_WEDGE + 0.1, "plastic_knock", 0.8, 1.0); sfx(T_WEDGE + 0.15, "plastic_knock", 0.7, 1.2)
    sfx(T_WEDGE + 0.6, "plastic_knock", 0.5, 0.9); sfx(T_WEDGE + 0.65, "plastic_knock", 0.5, 1.1)
    for k in range(4):
        sfx(T_WEDGE + 0.3 + k * 0.4, "tire_screech", 0.35, 1.1 + 0.15 * (k % 2))
        sfx(T_WEDGE + 0.35 + k * 0.4, "rev", 0.5, 1.3 + 0.2 * (k % 2))
    sfx(T_WEDGE + 0.4, "strain", 0.6, 0.9); sfx(T_WEDGE + 0.9, "strain", 0.5, 1.6)
    for t0, idx, side in HONKERS:
        sfx(t0, "car_horn", 0.5, 0.9 + 0.12 * (idx % 3))
    sfx(10.9, "bus_horn", 0.35, 1.2)
    sfx(T_STUCK1, "squeak", 0.6, 0.7); sfx(T_STUCK1 + 0.12, "squeak", 0.6, 0.9)
    sfx(T_POP, "cork_pop", 1.0, 0.6); sfx(T_POP, "sproing", 0.6, 1.0)
    sfx(T_POP + 0.05, "yelp", 0.6, 1.9)
    sfx(T_LURCH, "tire_screech", 0.6, 1.1); sfx(T_LURCH, "rev", 0.6, 1.0)
    sfx(T_PUMP, "cheer" if False else "laugh", 0.6, 0.85)
    sfx(T_POP + 0.15, "fall_whistle", 0.5, 1.5)
    sfx(T_LOOKUP, "gasp", 0.6, 0.85)
    sfx(T_LAND, "metal_crash", 0.8, 0.9); sfx(T_LAND, "squish", 0.9, 0.6); sfx(T_LAND, "thud", 1.0, 0.7)
    sfx(T_LAND + 0.08, "boing", 0.6, 0.8)
    sfx(T_LAND + 0.1, "plastic_knock", 0.4, 1.3)
    sfx(T_LAND + 0.3, "squeak", 0.4, 0.8); sfx(T_LAND + 0.5, "squeak", 0.3, 1.0)
    sfx(T_UP, "grumble", 0.6, 0.85)
    sfx(T_NMEEP + 0.22, "car_horn", 0.9, 1.8); sfx(T_NMEEP + 0.42, "car_horn", 0.9, 1.9)
    sfx(T_SIGH, "sigh", 0.8, 0.9)
    sfx(T_DUO, "honk", 0.8, 1.0); sfx(T_DUO + 0.05, "car_horn", 0.9, 1.75)
    sfx(T_DRIVE0, "rev", 0.6, 1.0); sfx(T_DRIVE0 + 0.1, "rev", 0.4, 1.7)
    for k in range(8):
        sfx(T_DRIVE0 + 0.15 + k * 0.33, "squeak", 0.2, 1.0 + 0.3 * (k % 2))
    sfx(T_WINK, "shine", 0.6, 1.3)
    sfx(T_WINK + 0.5, "car_horn", 0.6, 1.9)
