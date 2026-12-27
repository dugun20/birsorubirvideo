"""Grumpo & Nibbo — Episode 84: Rainy night hotel, only 1 room left (hotel lobby, 60 fps).

Both burst out of the hotel's revolving door at once; the key board behind the desk has ONE key left.
1 thing, 2 people. Structure T (new): the revolving door swaps winner and loser every round —
whoever loses gets spun out into the rain, whoever is outside uses the door to come back.
Ending: a third one wins (the sleepy lobby pigeon).
  0. Squeezed together in one door compartment, they pop into the lobby. One key left: dash.
     Grumpo hip-checks Nibbo into the luggage cart, rings the bell, stretches over the desk, grabs the key.
  1. Nibbo shoves the luggage cart: it scoops Grumpo and rams him into the revolving door. He's spun out
     into the rain; the key flips to Nibbo. Grumpo's face mashed on the glass, Nibbo kisses the key, taunts.
  2. Grumpo spins the door from outside like a turbine: the suction drags Nibbo across the lobby into the
     door; one flick and they swap: Nibbo splashes into the street puddle, Grumpo rolls in catching the key.
  3. Tug of war on the door (Grumpo holds the wing, soaked Nibbo pushes). Nibbo lets go: Grumpo falls in
     and spins round and round; Nibbo hops in and is flung into the lobby; the key flies off Grumpo...
  4. ...hits the elevator call button: DING. The pigeon sleeping on the floor dial wakes up, grabs the key,
     walks into the elevator. Nibbo dives and gets squeezed by the doors, Grumpo pops him out, both tumble.
     Needle goes up to the top floor. A feather drifts down onto Nibbo's head. Sigh.
Hook: "Rainy night hotel:" / "ONLY 1 ROOM LEFT"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 15.6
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


# ================================================================ EPISODE 84
FLOOR = 1800.0
GY = FLOOR - GR
NY = FLOOR - NR
SF = 1772.0                        # street floor (outside, seen through the door)
OS = 0.8                           # outside scale
DX, RD, DT = 330.0, 230.0, 1215.0  # revolving door center x, drum radius, drum top
DRY = 34.0                         # drum ellipse ry
DESK_X0, DESK_X1, DESK_TOP = 720.0, 1080.0, 1586.0
BELL = (792.0, DESK_TOP - 4)
BOARD = (860.0, 1320.0, 1070.0, 1478.0)
KEY_HOOK = (1000.0, 1362.0)
CART0 = 1180.0
EX, ET = 1500.0, 1352.0            # elevator center x, door top
BTN = (1362.0, 1606.0)             # elevator call button
DIAL = (EX, 1282.0)

# ---------------------------------------------------------------- timeline
T_POP, T_LAND = 0.55, 0.95
T_SEE, T_DASH0, T_HIP = 1.0, 1.05, 1.33
T_BELL = 1.55
T_NHIT, T_NLAND1 = 1.62, 1.92
T_REACH0, T_GRABK, T_SHOW = 1.7, 2.0, 2.3
T_IDEA, T_GRIP, T_PUSH = 2.45, 2.62, 2.8
T_SCOOP, T_DOORHIT, T_GOUT, T_GSPL = 3.12, 3.62, 4.1, 4.38
T_KCATCH = 4.25
T_KISS, T_TAUNT0, T_TAUNT1, T_WALK0 = 4.42, 4.7, 5.15, 5.2
T_GLASS0, T_GLASS1 = 4.45, 5.1
T_SPIN0, T_SUCK0, T_SWAP0, T_SWAP1 = 5.3, 5.95, 6.75, 6.87
T_NSPL, T_GKEY = 7.25, 7.3
T_BLOW, T_LOOKBACK = 7.65, 8.05
T_NANGRY, T_TUGRUN, T_TUG0 = 8.2, 8.3, 8.65
T_SLY, T_LETGO = 9.55, 9.95
T_STOP = 12.0
SPIN_D = 990.0
T_NIN = 10.15

EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#1a0a14" stop-opacity="0"/><stop offset="1" stop-color="#1a0a14" stop-opacity="0.42"/></radialGradient>'
    '<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141c3c"/><stop offset="1" stop-color="#2c3a66"/></linearGradient>'
    '<linearGradient id="wallp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a1f2e"/><stop offset="1" stop-color="#9a2c3a"/></linearGradient>'
    '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4424"/><stop offset="1" stop-color="#5a2e16"/></linearGradient>'
    '<linearGradient id="brass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c8902a"/><stop offset="0.45" stop-color="#ffe08a"/><stop offset="1" stop-color="#b47a1c"/></linearGradient>'
    '<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#cfefff" stop-opacity="0.38"/><stop offset="1" stop-color="#8fc8e8" stop-opacity="0.22"/></linearGradient>'
    '<linearGradient id="cab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe7b0"/><stop offset="1" stop-color="#e8b870"/></linearGradient>'
    '<linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5e4a3e"/><stop offset="1" stop-color="#3e2e26"/></linearGradient>'
    '<radialGradient id="lamp" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe6a0" stop-opacity="0.75"/><stop offset="1" stop-color="#ffe6a0" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="slamp" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd27a" stop-opacity="0.55"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
    f'<clipPath id="opening"><rect x="{DX-RD-6}" y="{DT-26}" width="{2*RD+12}" height="{FLOOR-DT+26}"/></clipPath>'
    f'<clipPath id="wallclip" clip-rule="evenodd"><path clip-rule="evenodd" d="M-700 700 H2400 V{FLOOR} H-700Z M{DX-RD-6} {DT-26} V{FLOOR} H{DX+RD+6} V{DT-26}Z"/></clipPath>'
    f'<clipPath id="liftclip"><rect x="{EX-92}" y="{ET}" width="184" height="{FLOOR-ET}"/></clipPath>'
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


# ---------------------------------------------------------------- door rotation
def theta(t):
    if t < T_POP:
        return lerp(-20, 140, t / T_POP)
    if t < 1.4:
        return 140 + 50 * eout(seg(t, T_POP, 1.4))
    if t < T_DOORHIT:
        return 190.0
    if t < T_GOUT:
        return 190 + 180 * seg(t, T_DOORHIT, T_GOUT)
    if t < 5.0:
        return 370 + 60 * eout(seg(t, T_GOUT, 5.0))
    if t < T_SPIN0:
        return 430.0
    if t < T_SWAP0:
        p = seg(t, T_SPIN0, T_SWAP0)
        return 430 + 1080 * p * p
    if t < T_SWAP1:
        return 1510 + 180 * seg(t, T_SWAP0, T_SWAP1)
    if t < 8.1:
        return 1690 + 600 * eout(seg(t, T_SWAP1, 8.1))
    if t < T_TUG0:
        return 2290.0
    if t < T_LETGO:
        k = t - T_TUG0
        return 2290 - 7 * math.sin(k * 10) * seg(t, T_TUG0, T_TUG0 + 0.3) - 4 * seg(t, T_TUG0, T_LETGO)
    if t < T_STOP:
        return 2286 + SPIN_D * eout(seg(t, T_LETGO, T_STOP))
    return 2286 + SPIN_D


def door_speed(t):
    return abs(theta(t + 0.01) - theta(t - 0.01)) / 0.02


def solve_t(f, a, b, target):
    lo, hi = a, b
    for _ in range(50):
        m = (lo + hi) / 2
        if f(m) < target:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


TH_NIN = theta(T_NIN)
T_NOUT = solve_t(theta, T_NIN, T_STOP, TH_NIN + 180)          # Nibbo flung out front (lobby)
T_KFLY = solve_t(theta, T_LETGO, T_STOP, 2286 + 270 + 30)       # key leaves Grumpo (first pass at the front)
T_KBTN = T_KFLY + 1.05                                          # key hits the call button
T_OPEN0, T_OPEN1 = T_KBTN + 0.15, T_KBTN + 0.55
T_KFLOOR = T_KBTN + 0.4
T_PWAKE, T_PDIVE0, T_PDIVE1 = T_KBTN + 0.08, T_KBTN + 0.35, T_KBTN + 0.75
T_PIN0, T_PIN1 = T_PDIVE1 + 0.12, T_PDIVE1 + 0.5
T_CLOSE0 = T_PIN1 + 0.1
T_NDIVE0 = T_CLOSE0 + 0.05
T_NSQ = T_CLOSE0 + 0.45          # Nibbo caught between the closing doors
T_GGRAB, T_POPN = T_NSQ + 0.35, T_NSQ + 0.75
T_HEAP = T_POPN + 0.35
T_CLOSED = T_POPN + 0.05
T_RISE0, T_RISE1 = T_CLOSED + 0.15, T_CLOSED + 1.25
T_FEATH, T_FLAND = T_HEAP + 0.05, T_HEAP + 0.95
T_LOOKN, T_SIGH = T_HEAP + 0.6, T_HEAP + 1.05
DUR = round(T_HEAP + 2.0, 2)


def alpha_pt(a, depth_k=1.0, out_r=0.5):
    """position on the drum for compartment angle a (0 = front/lobby, 180 = back/street)."""
    ar = math.radians(a)
    x = DX + out_r * RD * math.sin(ar)
    c = math.cos(ar)
    return x, FLOOR + 20 * c * depth_k, c


# ---------------------------------------------------------------- scene
def street(t):
    o = ['<g clip-path="url(#opening)">',
         f'<rect x="{DX-RD-20}" y="{DT-40}" width="{2*RD+40}" height="{FLOOR-DT+60}" fill="url(#night)"/>']
    # far buildings with lit windows
    for k, (bx, bw, bh) in enumerate([(DX - 260, 150, 380), (DX - 110, 120, 300), (DX + 20, 170, 420), (DX + 180, 130, 340)]):
        top = SF - 60 - bh
        o.append(f'<rect x="{bx}" y="{top}" width="{bw}" height="{bh}" fill="#1e2648"/>')
        r = random.Random(k * 13 + 1)
        for wy in range(int(top + 24), int(SF - 90), 46):
            for wx in range(int(bx + 16), int(bx + bw - 24), 36):
                if r.random() < 0.45:
                    o.append(f'<rect x="{wx}" y="{wy}" width="16" height="22" fill="#ffd77a" opacity="0.8"/>')
    # street lamp
    o.append(f'<rect x="{DX+150}" y="{SF-420}" width="12" height="420" fill="#141824"/>'
             f'<path d="M{DX+156} {SF-420} q0 -30 -40 -30" fill="none" stroke="#141824" stroke-width="10"/>'
             f'<circle cx="{DX+112}" cy="{SF-440}" r="90" fill="url(#lamp)"/>'
             f'<path d="M{DX+96} {SF-452} h34 l-6 16 h-22z" fill="#ffe6a0"/>')
    # sidewalk + road
    o.append(f'<rect x="{DX-RD-20}" y="{SF-40}" width="{2*RD+40}" height="70" fill="#3a405a"/>'
             f'<rect x="{DX-RD-20}" y="{SF-44}" width="{2*RD+40}" height="8" fill="#5a6284"/>'
             f'<ellipse cx="{DX-60}" cy="{SF-4}" rx="110" ry="12" fill="#6c86c8" opacity="0.55"/>'
             f'<ellipse cx="{DX+60}" cy="{SF+10}" rx="70" ry="8" fill="#6c86c8" opacity="0.4"/>'
             f'<path d="M{DX+112} {SF-4} v26" stroke="#ffe6a0" stroke-width="22" opacity="0.18"/>')
    return "".join(o) + "</g>"


def rain(t, x0, x1, y0, y1, n=34, seed=3, op=0.55):
    o = []
    r = random.Random(seed)
    for k in range(n):
        x = r.uniform(x0, x1)
        sp = r.uniform(1500, 1900)
        ph = r.uniform(0, 1)
        yy = y0 + ((t * sp / (y1 - y0) + ph) % 1) * (y1 - y0)
        o.append(f'<line x1="{x:.0f}" y1="{yy:.0f}" x2="{x-8:.0f}" y2="{yy+46:.0f}" stroke="#b8d4ff" stroke-width="3" opacity="{op}"/>')
    return "".join(o)


def lobby_wall(t):
    o = ['<g clip-path="url(#wallclip)">',
         '<rect x="-700" y="700" width="3100" height="1110" fill="url(#wallp)"/>']
    for k, x in enumerate(range(-700, 2400, 60)):
        o.append(f'<rect x="{x}" y="700" width="22" height="1110" fill="#8a2634" opacity="0.6"/>')
        if k % 2 == 0:
            for yy in range(780, 1500, 120):
                o.append(f'<path d="M{x+41} {yy} l10 14 l-10 14 l-10 -14z" fill="#c8902a" opacity="0.35"/>')
    # wainscot
    o.append(f'<rect x="-700" y="1520" width="3100" height="{FLOOR-1520}" fill="url(#wood)"/>'
             '<rect x="-700" y="1508" width="3100" height="18" fill="#c8902a" stroke="#221c2e" stroke-width="5"/>')
    for x in range(-680, 2400, 170):
        o.append(f'<rect x="{x}" y="1556" width="130" height="{FLOOR-1600}" rx="6" fill="none" stroke="#3e1e0e" stroke-width="6"/>'
                 f'<rect x="{x+6}" y="1562" width="118" height="10" fill="#9a5a30" opacity="0.6"/>')
    # crown molding
    o.append('<rect x="-700" y="930" width="3100" height="26" fill="#c8902a" stroke="#221c2e" stroke-width="5"/>')
    o.append('</g>')
    # wall sconces
    for sx in (660, 1290):
        o.append(f'<circle cx="{sx}" cy="1290" r="120" fill="url(#slamp)"/>'
                 f'<path d="M{sx-8} 1320 h16 v30 h-16z" fill="url(#brass)" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{sx-30} 1310 l8 -44 h44 l8 44z" fill="#fff1c8" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # chandelier
    sw = 3 * math.sin(t * 1.3)
    o.append(f'<g transform="rotate({sw:.2f} 700 700)"><path d="M700 700 V1050" stroke="{OL}" stroke-width="6"/>'
             f'<circle cx="700" cy="1110" r="170" fill="url(#lamp)" opacity="0.6"/>'
             f'<path d="M590 1080 Q 700 1150 810 1080" fill="none" stroke="{OL}" stroke-width="16"/><path d="M590 1080 Q 700 1150 810 1080" fill="none" stroke="#e8b84a" stroke-width="8"/>'
             + "".join(f'<path d="M{x-7} 1084 h14 v-26 h-14z" fill="#fff8e0" stroke="{OL}" stroke-width="3"/><path d="M{x} 1056 q-6 -10 0 -20 q6 10 0 20z" fill="#ffb02a"/>' for x in (600, 650, 700, 750, 800))
             + f'<circle cx="700" cy="1112" r="14" fill="url(#brass)" stroke="{OL}" stroke-width="4"/></g>')
    return "".join(o)


def floor_layer(t):
    o = []
    # checker marble floor plane (perspective rows)
    rows = [(FLOOR, FLOOR + 40), (FLOOR + 40, FLOOR + 90), (FLOOR + 90, FLOOR + 150)]
    for ri, (y0, y1) in enumerate(rows):
        w0 = 90 + ri * 18
        for k in range(-12, 40):
            xa = k * w0 - (ri * w0 * 0.5)
            col = "#efe6d8" if (k + ri) % 2 == 0 else "#2e2a3a"
            o.append(f'<path d="M{xa:.0f} {y0} L{xa+w0:.0f} {y0} L{xa+w0*1.12:.0f} {y1} L{xa+w0*0.12:.0f} {y1}Z" fill="{col}"/>')
    o.append(f'<rect x="-700" y="{FLOOR-4}" width="3100" height="8" fill="#221c2e"/>'
             f'<rect x="-700" y="{FLOOR+150}" width="3100" height="16" fill="#c8902a" stroke="{OL}" stroke-width="5"/>')
    # cutaway: foundation + basement pipes
    o.append(f'<rect x="-700" y="{FLOOR+166}" width="3100" height="700" fill="url(#soil)" stroke="{OL}" stroke-width="5"/>')
    for row in range(5):
        yy = FLOOR + 176 + row * 46
        off = 40 if row % 2 else 0
        for x in range(-700 + off, 2400, 120):
            o.append(f'<rect x="{x}" y="{yy}" width="110" height="38" rx="5" fill="#7a4a3a" stroke="#3a221a" stroke-width="4"/>')
    pd = f"M-700 {FLOOR+430} H560 Q 600 {FLOOR+430} 600 {FLOOR+470} V{FLOOR+560} M600 {FLOOR+520} H2400"
    o.append(f'<path d="{pd}" fill="none" stroke="{OL}" stroke-width="44"/><path d="{pd}" fill="none" stroke="#b9805a" stroke-width="32"/>'
             f'<path d="M-700 {FLOOR+424} H560" stroke="#e0b088" stroke-width="7"/>')
    for x in (200, 980, 1500):
        o.append(f'<rect x="{x-14}" y="{FLOOR+404}" width="28" height="52" rx="4" fill="#8a5a3a" stroke="{OL}" stroke-width="4"/>')
    dp = (t * 1.1) % 1
    o.append(f'<path d="M980 {FLOOR+456 + 80*dp:.0f} q8 12 0 18 q-8 -6 0 -18z" fill="#9ad3f5" opacity="{1-dp:.2f}" stroke="#3a6a8a" stroke-width="2"/>')
    return "".join(o)


def door_frame():
    x0, x1 = DX - RD - 30, DX + RD + 30
    return (f'<rect x="{x0}" y="{DT-60}" width="{x1-x0}" height="40" fill="url(#brass)" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x0}" y="{DT-60}" width="26" height="{FLOOR-DT+60}" fill="url(#brass)" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x1-26}" y="{DT-60}" width="26" height="{FLOOR-DT+60}" fill="url(#brass)" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{DX-60} {DT-108} h120 l20 48 h-160z" fill="#7a1f2e" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{DX-40} {DT-90} h80" stroke="#e8b84a" stroke-width="6"/>')


def wing(phi, part):
    """one glass wing. part: 'back' draws only if behind, 'front' only if in front."""
    a = math.radians(phi)
    c = math.cos(a)
    if (part == "back") != (c < 0):
        return ""
    ex = DX + RD * math.sin(a)
    bot, top = FLOOR + DRY * c, DT + DRY * c
    o = [f'<path d="M{DX} {FLOOR} L{ex:.1f} {bot:.1f} L{ex:.1f} {top:.1f} L{DX} {DT}Z" fill="url(#glass)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>',
         f'<path d="M{DX} {FLOOR} L{ex:.1f} {bot:.1f} M{DX} {DT} L{ex:.1f} {top:.1f}" stroke="url(#brass)" stroke-width="9"/>',
         f'<path d="M{ex:.1f} {bot:.1f} V{top:.1f}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M{ex:.1f} {bot:.1f} V{top:.1f}" stroke="#e8b84a" stroke-width="6"/>',
         f'<path d="M{lerp(DX, ex, 0.2):.1f} {lerp(FLOOR, bot, 0.2) - 360:.1f} L{lerp(DX, ex, 0.55):.1f} {lerp(FLOOR, bot, 0.55) - 470:.1f}" stroke="#ffffff" stroke-width="7" opacity="0.45" stroke-linecap="round"/>',
         f'<path d="M{lerp(DX, ex, 0.28):.1f} {lerp(FLOOR, bot, 0.28) - 160:.1f} h{(ex-DX)*0.5:.1f}" stroke="url(#brass)" stroke-width="7" opacity="0.9"/>']
    return "".join(o)


def drum_back(t):
    th = theta(t)
    o = [f'<ellipse cx="{DX}" cy="{FLOOR}" rx="{RD}" ry="{DRY}" fill="#5a4a3a" stroke="{OL}" stroke-width="5"/>',
         f'<ellipse cx="{DX}" cy="{FLOOR}" rx="{RD-24}" ry="{DRY-8}" fill="#3a2e26"/>']
    wings = sorted([th + 45 + 90 * k for k in range(4)], key=lambda p: math.cos(math.radians(p)))
    o += [wing(p, "back") for p in wings]
    o.append(f'<rect x="{DX-9}" y="{DT}" width="18" height="{FLOOR-DT}" fill="url(#brass)" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def drum_front(t):
    th = theta(t)
    wings = sorted([th + 45 + 90 * k for k in range(4)], key=lambda p: math.cos(math.radians(p)))
    o = [wing(p, "front") for p in wings]
    o.append(f'<path d="M{DX-RD} {DT} A {RD} {DRY} 0 0 0 {DX+RD} {DT}" fill="none" stroke="{OL}" stroke-width="14"/>'
             f'<path d="M{DX-RD} {DT} A {RD} {DRY} 0 0 0 {DX+RD} {DT}" fill="none" stroke="#e8b84a" stroke-width="7"/>'
             f'<path d="M{DX-RD} {FLOOR} A {RD} {DRY} 0 0 0 {DX+RD} {FLOOR}" fill="none" stroke="{OL}" stroke-width="12"/>'
             f'<path d="M{DX-RD} {FLOOR} A {RD} {DRY} 0 0 0 {DX+RD} {FLOOR}" fill="none" stroke="#c8902a" stroke-width="6"/>')
    sp = door_speed(t)
    if sp > 500:
        k = cl((sp - 500) / 900)
        for j in range(3):
            yy = DT + 130 + j * 150
            o.append(f'<path d="M{DX-RD+30} {yy} A {RD-30} {DRY} 0 0 0 {DX+RD-30} {yy}" fill="none" stroke="#ffffff" stroke-width="8" opacity="{0.55*k:.2f}" stroke-linecap="round" stroke-dasharray="90 60"/>')
    return "".join(o)


def key_svg(x, y, rot=0.0, s=1.0, glow=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    if glow > 0:
        o.append(f'<circle r="70" fill="#fff6c8" opacity="{0.5*glow:.2f}"/>')
    # tassel tag hanging from the bow (diamond tag with a star icon)
    o.append(f'<path d="M0 -22 l-4 26" stroke="#c81e2e" stroke-width="4"/>'
             f'<path d="M-4 4 l18 22 l-18 22 l-18 -22z" fill="#d82a3a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<path d="M-4 16 l3 6 h6 l-5 4 l2 6 l-6 -4 l-6 4 l2 -6 l-5 -4 h6z" fill="#ffd23a"/>')
    # bow ring + shaft + bit
    o.append(f'<circle cx="0" cy="-34" r="15" fill="none" stroke="{OL}" stroke-width="13"/><circle cx="0" cy="-34" r="15" fill="none" stroke="url(#brass)" stroke-width="7"/>'
             f'<path d="M14 -34 H58" stroke="{OL}" stroke-width="13" stroke-linecap="round"/><path d="M14 -34 H58" stroke="#e8b84a" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M42 -34 v14 h6 v-8 h6 v12 h5 v-18" fill="#e8b84a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def key_board(t, has_key):
    x0, y0, x1, y1 = BOARD
    o = [f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="10" fill="#5a2e16" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x0+10}" y="{y0+10}" width="{x1-x0-20}" height="{y1-y0-20}" rx="6" fill="#7a4424"/>']
    for r in range(2):
        for c in range(4):
            hx, hy = x0 + 36 + c * 46, y0 + 42 + r * 74
            o.append(f'<path d="M{hx} {hy-8} v10 q0 8 -8 8" fill="none" stroke="{OL}" stroke-width="8" stroke-linecap="round"/>'
                     f'<path d="M{hx} {hy-8} v10 q0 8 -8 8" fill="none" stroke="#e8b84a" stroke-width="4" stroke-linecap="round"/>')
    if has_key:
        sw = 6 * math.sin(t * 3)
        o.append(key_svg(KEY_HOOK[0] - 8, KEY_HOOK[1] + 46, sw, 0.82))
    return "".join(o)


def desk(t, bell_p):
    o = [f'<rect x="{DESK_X0}" y="{DESK_TOP+12}" width="{DESK_X1-DESK_X0}" height="{FLOOR-DESK_TOP-12}" fill="url(#wood)" stroke="{OL}" stroke-width="6"/>']
    for k in range(3):
        px = DESK_X0 + 20 + k * 112
        o.append(f'<rect x="{px}" y="{DESK_TOP+40}" width="96" height="{FLOOR-DESK_TOP-70}" rx="8" fill="none" stroke="#3e1e0e" stroke-width="6"/>'
                 f'<path d="M{px+48} {DESK_TOP+70} l12 16 l-12 16 l-12 -16z" fill="#c8902a" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<rect x="{DESK_X0-16}" y="{DESK_TOP-6}" width="{DESK_X1-DESK_X0+32}" height="26" rx="6" fill="#f0e8dc" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{DESK_X0+10} {DESK_TOP+4} h120 M{DESK_X0+200} {DESK_TOP+8} h90" stroke="#c8bcae" stroke-width="4"/>')
    # banker's lamp
    o.append(f'<g transform="translate(1030 {DESK_TOP-6})"><rect x="-26" y="-8" width="52" height="10" rx="4" fill="url(#brass)" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M0 -8 V-60" stroke="{OL}" stroke-width="9"/><path d="M0 -8 V-60" stroke="#e8b84a" stroke-width="4"/>'
             f'<ellipse cx="0" cy="-30" rx="80" ry="40" fill="url(#lamp)" opacity="0.5"/>'
             f'<path d="M-40 -60 Q 0 -96 40 -60 Z" fill="#2a8a5a" stroke="{OL}" stroke-width="5"/><path d="M-30 -62 h60" stroke="#ffe6a0" stroke-width="5"/></g>')
    # guest book + pen
    o.append(f'<path d="M880 {DESK_TOP-4} l70 -10 l70 10 l-70 6z" fill="#fff8ea" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<path d="M950 {DESK_TOP-14} v14" stroke="#c8bcae" stroke-width="3"/>')
    # desk bell
    sq = 1 - 0.25 * bell_p
    bx, by = BELL
    o.append(f'<g transform="translate({bx} {by})"><ellipse cx="0" cy="0" rx="30" ry="7" fill="#9aa4b4" stroke="{OL}" stroke-width="4"/>'
             f'<g transform="scale(1 {sq:.2f})"><path d="M-24 -2 Q -24 -34 0 -34 Q 24 -34 24 -2Z" fill="#dfe5ec" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-12 -24 q6 -6 14 -6" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>'
             f'<rect x="-4" y="-46" width="8" height="12" rx="3" fill="#aab4c0" stroke="{OL}" stroke-width="3"/></g></g>')
    return "".join(o)


def cart(x, wob=0.0, tilt=0.0, luggage=True):
    o = [f'<g transform="translate({x:.1f} 0) rotate({tilt:.1f} 0 {FLOOR})">']
    for wx in (-110, 110):
        o.append(f'<circle cx="{wx}" cy="{FLOOR-20}" r="20" fill="#2a2e3a" stroke="{OL}" stroke-width="5"/><circle cx="{wx}" cy="{FLOOR-20}" r="7" fill="#aab4c0"/>')
    o.append(f'<rect x="-140" y="{FLOOR-62}" width="280" height="24" rx="6" fill="#7a1f2e" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-140" y="{FLOOR-66}" width="280" height="10" rx="4" fill="url(#brass)" stroke="{OL}" stroke-width="3"/>')
    for px in (-122, 122):
        o.append(f'<rect x="{px-7}" y="{FLOOR-360}" width="14" height="300" fill="url(#brass)" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M-122 {FLOOR-356} Q 0 {FLOOR-440} 122 {FLOOR-356}" fill="none" stroke="{OL}" stroke-width="16"/>'
             f'<path d="M-122 {FLOOR-356} Q 0 {FLOOR-440} 122 {FLOOR-356}" fill="none" stroke="#e8b84a" stroke-width="8"/>')
    if luggage:
        w = wob
        o.append(f'<g transform="rotate({w*3:.1f} 0 {FLOOR-66})">'
                 f'<rect x="-104" y="{FLOOR-196}" width="150" height="130" rx="14" fill="#2a7de8" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M-80 {FLOOR-196} v130 M22 {FLOOR-196} v130" stroke="#1f5fb8" stroke-width="8"/>'
                 f'<path d="M-46 {FLOOR-196} v-14 h34 v14" fill="none" stroke="{OL}" stroke-width="7"/>'
                 f'<rect x="54" y="{FLOOR-150}" width="58" height="84" rx="10" fill="#2aa86a" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M54 {FLOOR-120} h58" stroke="#1a7a4a" stroke-width="6"/></g>'
                 f'<g transform="rotate({-w*5:.1f} -30 {FLOOR-196})">'
                 f'<rect x="-88" y="{FLOOR-276}" width="116" height="80" rx="12" fill="#e8402e" stroke="{OL}" stroke-width="6"/>'
                 f'<circle cx="-56" cy="{FLOOR-236}" r="12" fill="#ffd23a" stroke="{OL}" stroke-width="3"/>'
                 f'<path d="M-50 {FLOOR-276} v-12 h32 v12" fill="none" stroke="{OL}" stroke-width="6"/></g>')
    o.append('</g>')
    return "".join(o)


def elevator(t):
    op = 0.0
    if t >= T_OPEN0:
        op = eio(seg(t, T_OPEN0, T_OPEN1))
    if t >= T_CLOSE0:
        cl_p = eio(seg(t, T_CLOSE0, T_CLOSED))
        op = (1 - cl_p)
        if T_NSQ <= t < T_POPN:
            op = 0.41 + 0.02 * math.sin(t * 30)   # held open by squeezed Nibbo
    x0, x1 = EX - 92, EX + 92
    o = [f'<rect x="{x0-30}" y="{ET-40}" width="{x1-x0+60}" height="{FLOOR-ET+40}" fill="url(#brass)" stroke="{OL}" stroke-width="6"/>',
         f'<g clip-path="url(#liftclip)"><rect x="{x0}" y="{ET}" width="{x1-x0}" height="{FLOOR-ET}" fill="url(#cab)"/>'
         f'<rect x="{x0}" y="{FLOOR-60}" width="{x1-x0}" height="60" fill="#c89a5a"/>'
         f'<path d="M{x0} {ET+230} H{x1}" stroke="#b8862a" stroke-width="10"/><circle cx="{EX}" cy="{ET+80}" r="60" fill="#fff6d8" opacity="0.6"/>']
    o.append('</g>')
    return "".join(o), op


def elevator_doors(t, op):
    x0, x1 = EX - 92, EX + 92
    hw = 92 * (1 - op)
    o = ['<g clip-path="url(#liftclip)">']
    for sd in (-1, 1):
        inner = EX + sd * (92 - hw) if False else EX + sd * (92 * op)
        outer = EX + sd * (92 + 92 * op)
        a, b = min(inner, outer), max(inner, outer)
        o.append(f'<rect x="{a:.1f}" y="{ET}" width="{b-a:.1f}" height="{FLOOR-ET}" fill="#d8b46a" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{a+14:.1f}" y="{ET+30}" width="{max(0,b-a-28):.1f}" height="{FLOOR-ET-60}" rx="6" fill="none" stroke="#a07a32" stroke-width="5"/>'
                 f'<path d="M{a+22:.1f} {ET+60} V{FLOOR-60}" stroke="#fff2c8" stroke-width="6" opacity="0.6"/>')
    o.append('</g>')
    # dial with needle
    nd = -70.0
    if t >= T_RISE0:
        nd = -70 + 140 * eio(seg(t, T_RISE0, T_RISE1))
    cx, cy = DIAL
    o.append(f'<path d="M{cx-66} {cy+12} A 66 66 0 0 1 {cx+66} {cy+12}Z" fill="url(#brass)" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{cx-52} {cy+6} A 52 52 0 0 1 {cx+52} {cy+6}Z" fill="#fff6d8" stroke="{OL}" stroke-width="3"/>')
    for k in range(6):
        a = math.radians(-160 + k * 28)
        o.append(f'<circle cx="{cx + 40*math.cos(a):.1f}" cy="{cy + 4 + 40*math.sin(a):.1f}" r="4" fill="{OL}"/>')
    a = math.radians(nd - 90)
    o.append(f'<path d="M{cx} {cy+4} L{cx + 44*math.cos(a):.1f} {cy + 4 + 44*math.sin(a):.1f}" stroke="#c81e2e" stroke-width="6" stroke-linecap="round"/>'
             f'<circle cx="{cx}" cy="{cy+4}" r="7" fill="{OL}"/>')
    # call button
    lit = T_KBTN <= t < T_CLOSED + 0.2
    bx, by = BTN
    o.append(f'<rect x="{bx-24}" y="{by-40}" width="48" height="80" rx="10" fill="url(#brass)" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="{bx}" cy="{by}" r="14" fill="{"#ffdf5a" if lit else "#e8e0d0"}" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M{bx-7} {by+4} l7 -9 l7 9z" fill="{OL}"/>')
    if lit:
        o.append(f'<circle cx="{bx}" cy="{by}" r="34" fill="#fff6a8" opacity="0.4"/>')
    return "".join(o)


def palm(x, t, bend=0.0):
    o = [f'<g transform="translate({x} {FLOOR})">',
         f'<path d="M-46 0 L-56 -100 H56 L46 0Z" fill="#c8902a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>',
         f'<path d="M-56 -100 H56" stroke="#e8b84a" stroke-width="8"/>',
         f'<path d="M0 -100 Q {-6+bend*0.3:.1f} -220 {bend*0.5:.1f} -330" fill="none" stroke="{OL}" stroke-width="18"/><path d="M0 -100 Q {-6+bend*0.3:.1f} -220 {bend*0.5:.1f} -330" fill="none" stroke="#8a5a3a" stroke-width="10"/>']
    tx, ty = bend * 0.5, -330
    for k, a in enumerate([-160, -120, -70, -30, 10, 50]):
        aa = math.radians(a + bend * 0.3 + 4 * math.sin(t * 2 + k))
        ex, ey = tx + 150 * math.cos(aa), ty + 150 * math.sin(aa) + 40
        mx, my = tx + 80 * math.cos(aa) , ty + 80 * math.sin(aa) - 30
        o.append(f'<path d="M{tx:.1f} {ty} Q {mx:.1f} {my:.1f} {ex:.1f} {ey:.1f} Q {mx+10:.1f} {my+20:.1f} {tx:.1f} {ty}Z" fill="#3a9a4a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def pigeon(x, y, s=1.0, face="sleep", flap=0.0, facing=-1, rot=0.0, beak_key=False, t=0.0, bob=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*facing*-1:.3f} {s:.3f})">']
    # (drawn facing LEFT; facing=+1 mirrors to the right)
    o.append(f'<path d="M30 -6 L70 -2 L62 14 L28 10Z" fill="#6a7088" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    o.append(f'<path d="M-8 34 v12 l-8 6 M-8 46 l8 6 M10 34 v12 l-8 6 M10 46 l8 6" stroke="#e86a8a" stroke-width="5" stroke-linecap="round" fill="none"/>')
    o.append(f'<ellipse cx="6" cy="10" rx="40" ry="28" fill="#9aa2b8" stroke="{OL}" stroke-width="5"/>'
             f'<ellipse cx="0" cy="16" rx="28" ry="16" fill="#b4bccf"/>')
    hx, hy = -26, -22 + bob
    o.append(f'<path d="M-14 -4 Q {hx:.1f} {hy+10:.1f} {hx:.1f} {hy:.1f}" stroke="{OL}" stroke-width="26" stroke-linecap="round" fill="none"/>'
             f'<path d="M-14 -4 Q {hx:.1f} {hy+10:.1f} {hx:.1f} {hy:.1f}" stroke="#5aa08a" stroke-width="18" stroke-linecap="round" fill="none"/>'
             f'<path d="M-18 0 Q {hx+2:.1f} {hy+16:.1f} {hx+4:.1f} {hy+8:.1f}" stroke="#9a6ac8" stroke-width="8" stroke-linecap="round" fill="none" opacity="0.8"/>')
    o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="17" fill="#8a92a8" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M{hx-14:.1f} {hy-2:.1f} L{hx-30:.1f} {hy+4:.1f} L{hx-14:.1f} {hy+7:.1f}Z" fill="#3a3a44" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>'
             f'<ellipse cx="{hx-12:.1f}" cy="{hy-5:.1f}" rx="5" ry="3" fill="#f0f0f0"/>')
    if face == "sleep":
        o.append(f'<path d="M{hx-9:.1f} {hy-4:.1f} q5 4 10 0" fill="none" stroke="{OL}" stroke-width="3" stroke-linecap="round"/>')
    elif face == "smug":
        o.append(f'<circle cx="{hx-4:.1f}" cy="{hy-4:.1f}" r="5" fill="#ff8a2a" stroke="{OL}" stroke-width="2"/><path d="M{hx-10:.1f} {hy-8:.1f} h12" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="{hx-4:.1f}" cy="{hy-4:.1f}" r="6" fill="#ff8a2a" stroke="{OL}" stroke-width="2"/><circle cx="{hx-5:.1f}" cy="{hy-4:.1f}" r="2.5" fill="{OL}"/>')
    if beak_key:
        o.append(f'<g transform="translate({hx-36:.1f} {hy+30:.1f}) scale(-1 1)">' + key_svg(0, 0, 80, 0.62) + '</g>')
    wa = -60 * flap
    o.append(f'<g transform="translate(14 0) rotate({wa:.1f})"><path d="M-24 -4 Q 0 -26 42 -2 Q 36 20 -6 18 Q -26 14 -24 -4Z" fill="#848ca4" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             '<path d="M6 4 h24 M2 10 h22" stroke="#5a6278" stroke-width="3"/></g>')
    o.append('</g>')
    return "".join(o)


def heart(x, y, s=1.0, op=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            '<path d="M0 12 C -26 -6 -16 -28 0 -14 C 16 -28 26 -6 0 12Z" fill="#ff5a8a" stroke="#8a1a3a" stroke-width="4" stroke-linejoin="round"/>'
            '<ellipse cx="-8" cy="-10" rx="4" ry="3" fill="#fff" opacity="0.7"/></g>')


def feather(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><path d="M0 -26 Q 12 -8 4 22 Q -10 4 0 -26Z" fill="#c8cede" stroke="{OL}" stroke-width="3"/>'
            '<path d="M0 -22 Q 2 0 2 26" stroke="#6a7088" stroke-width="2" fill="none"/></g>')


def drips(x, y, t, n=3, s=1.0):
    o = []
    for k in range(n):
        q = (t * 1.6 + k / n) % 1
        dx = (k - (n - 1) / 2) * 50 * s
        o.append(f'<g transform="translate({x+dx:.1f} {y + 60*q*s:.1f}) scale({0.7*s:.2f})" opacity="{1-q:.2f}"><path d="M0 -16 Q 10 0 0 8 Q -10 0 0 -16Z" fill="#9ad3f5" stroke="#3a6a8a" stroke-width="3"/></g>')
    return "".join(o)


# ---------------------------------------------------------------- Grumpo
def g_state(t):
    """mode: floor | door | out | cart."""
    st = {"mode": "floor", "x": 520.0, "y": GY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "s": 1.0, "face": "glare", "look": (1, 0), "t": t}
    if t < T_POP:
        a = theta(t) + 160 - 8
        x, y, c = alpha_pt(a)
        st.update(mode="door", x=x - 40, y=y - GR * 0.84 + 8, s=0.84 + 0.06 * c, sx=0.86, sy=1.06, face="brace", rot=6)
        return st
    if t < T_LAND:
        p = seg(t, T_POP, T_LAND)
        x0, y0, _ = alpha_pt(theta(T_POP) + 152)
        x = lerp(x0 - 40, 520, eout(p))
        y = lerp(y0 - GR * 0.84, GY, p) - 4 * 120 * p * (1 - p)
        st.update(x=x, y=y, s=lerp(0.86, 1.0, p), rot=-20 * math.sin(math.pi * p), face="yelp", look=(1, -0.5))
        return st
    a, b = squash(t, T_LAND, 0.3, 0.2)
    st["sx"], st["sy"] = a, b
    if t < T_DASH0:
        st.update(face="shock" if False else "yelp", look=(1, -1))
        st["face"] = "scared" if t < T_SEE else "yelp"
        st["face"] = "glare"
        st["look"] = (1, -1)
        return finalize_g(st)
    if t < T_DOORHIT - 0.5:
        # dash to the desk, hip check, bell, grab key, show it
        x = kv(t, [(T_DASH0, 520), (T_HIP, 800), (1.5, 880)])
        st["x"] = x
        if t < 1.5:
            st["rot"] = 10 * bump(t, T_DASH0, 1.5)
            st["face"], st["look"] = "glare", (1, -0.4)
            if T_HIP - 0.05 <= t < T_HIP + 0.15:
                st["rot"] = -12
                st["sx"], st["sy"] = 1.08, 0.94
        elif t < T_REACH0:
            st["face"], st["look"] = "smug", (-0.6, 0.6)
            a, b = squash(t, T_BELL, 0.2, 0.1)
            st["sx"], st["sy"] = a, b
        elif t < T_GRABK:
            st["face"], st["look"] = "glare", (1, -1)
            st["rot"] = 6 * bump(t, T_REACH0, T_GRABK + 0.2)
        elif t < T_SCOOP:
            st["face"], st["look"] = "smug", (0.6, -1)
            if t > 2.9:
                st["face"], st["look"] = "smug", (1, -0.6)
        return finalize_g(st)
    if t < T_DOORHIT:
        # scooped by the cart, sitting on the luggage, carried left
        cx = cart_x(t)
        p = seg(t, T_SCOOP, T_SCOOP + 0.2)
        x = lerp(880, cx - 10, eout(p))
        y = lerp(GY, FLOOR - 276 - GR * 0.86, eout(p)) - 60 * bump(t, T_SCOOP, T_SCOOP + 0.2)
        st.update(mode="cart", x=x, y=y, rot=lerp(0, -28, eout(p)), face="yelp", look=(-1, -0.5), sx=1.06, sy=0.9)
        return st
    if t < T_GOUT:
        # inside the drum, carried front -> back
        a = (theta(t) - theta(T_DOORHIT))
        x, y, c = alpha_pt(a)
        s = 0.84 + 0.08 * c
        st.update(mode="door", x=x, y=y - GR * s, s=s, rot=-40 * math.sin(math.radians(a)), face="yelp", look=(0, -1), sx=1.04, sy=0.96)
        return st
    if t < T_SPIN0 + 0.0001 or t < T_SWAP0:
        # outside in the rain
        if t < T_GSPL:
            p = seg(t, T_GOUT, T_GSPL)
            x = lerp(DX, DX - 70, p)
            y = lerp(SF - 10 - GR * OS, SF - GR * OS, p) - 4 * 90 * p * (1 - p)
            st.update(mode="out", x=x, y=y, s=OS, rot=-30 * (1 - p), face="yelp", look=(0, -1))
            return st
        a, b = squash(t, T_GSPL, 0.3, 0.25)
        st.update(mode="out", x=DX - 70, y=SF - GR * OS, s=OS, sx=a, sy=b)
        if t < T_GLASS0:
            st["face"] = "dazed"
        elif t < T_GLASS1 + 0.15:
            p = eio(seg(t, T_GLASS0, T_GLASS0 + 0.25))
            st["x"] = lerp(DX - 70, DX + 20, p)
            st["y"] -= 26 * bump(t, T_GLASS0, T_GLASS0 + 0.25)
            st["face"] = "squish" if t > T_GLASS0 + 0.22 else "glare"
            if t > T_GLASS0 + 0.22:
                st["sx"], st["sy"] = 1.12, 0.94
        elif t < T_SPIN0:
            p = eio(seg(t, T_GLASS1 + 0.15, T_SPIN0))
            st["x"] = lerp(DX + 20, DX - 110, p)
            st["face"], st["look"] = "angry", (1, 0)
        else:
            # pushing the wings round and round
            k = t - T_SPIN0
            st["x"] = DX - 110 + 10 * math.sin(k * 30)
            st["rot"] = 14
            st["face"] = "push"
            st["y"] -= 8 * abs(math.sin(k * 15))
        return finalize_g(st)
    if t < T_SWAP1:
        a = 180 + theta(t) - theta(T_SWAP0)
        x, y, c = alpha_pt(a)
        s = 0.84 + 0.08 * c
        st.update(mode="door", x=x, y=y - GR * s, s=s, rot=-60 * seg(t, T_SWAP0, T_SWAP1), face="yelp", look=(1, -0.5))
        return st
    if t < T_GKEY:
        p = seg(t, T_SWAP1, T_GKEY)
        x0, y0, _ = alpha_pt(0)
        x = lerp(x0, 640, eout(p))
        y = lerp(y0 - GR * 0.92, GY, p) - 4 * 60 * p * (1 - p)
        st.update(x=x, y=y, s=lerp(0.92, 1, p), rot=-60 + 420 * eout(p), face="yelp", look=(1, -1))
        return st
    st["x"] = 640
    a, b = squash(t, T_GKEY, 0.3, 0.18)
    st["sx"], st["sy"] = a, b
    if t < T_TUGRUN:
        if t < T_BLOW:
            st["face"], st["look"] = "smug", (0.6, -0.8)
        elif t < T_LOOKBACK:
            st["face"], st["look"] = "smug", (0.8, -0.8)
        else:
            st["face"], st["look"] = "taunt", (-1, -0.2)
        return finalize_g(st)
    if t < T_LETGO:
        p = eio(seg(t, T_TUGRUN, T_TUG0))
        st["x"] = lerp(640, DX + RD + 92, p)
        if t < T_TUG0:
            st["face"], st["look"] = "glare", (-1, 0)
            st["rot"] = -8 * bump(t, T_TUGRUN, T_TUG0)
        else:
            k = t - T_TUG0
            st["x"] += 4 * math.sin(k * 10)
            st["rot"] = -14 - 2 * math.sin(k * 10)
            st["face"] = "push"
            st["sx"], st["sy"] = 1.04 + 0.02 * math.sin(k * 20), 0.97
        return finalize_g(st)
    if t < T_STOP:
        # fell into the compartment at the right edge (alpha 90) -> spins with the door
        a = 90 + theta(t) - theta(T_LETGO)
        x, y, c = alpha_pt(a)
        s = 0.84 + 0.08 * c
        p = seg(t, T_LETGO, T_LETGO + 0.12)
        x = lerp(DX + RD + 92, x, eout(p))
        y = lerp(GY, y - GR * s, eout(p))
        st.update(mode="door", x=x, y=y, s=lerp(1, s, p), rot=-a * 0.6, face="yelp" if t < T_LETGO + 0.4 else "dizzy", look=(0, -1))
        return st
    # stumbles out dizzy, then runs for the elevator
    xk = [(T_STOP, DX), (T_STOP + 0.5, 560), (T_NSQ + 0.05, 1240), (T_GGRAB, 1330)]
    x = kv(t, xk)
    st["x"] = x
    if t < T_STOP + 0.25:
        x0, y0, _ = alpha_pt(0)
        p = seg(t, T_STOP, T_STOP + 0.25)
        st["y"] = lerp(y0 - GR * 0.92, GY, p)
        st["s"] = lerp(0.92, 1, p)
    if t < T_STOP + 0.6:
        st["face"], st["rot"] = "dizzy", 12 * math.sin((t - T_STOP) * 12)
        return finalize_g(st)
    if t < T_GGRAB:
        st["face"], st["look"] = "yelp", (1, 0)
        st["rot"] = 10
        st["y"] -= 18 * abs(math.sin((t - T_STOP) * 14))
        return finalize_g(st)
    if t < T_POPN:
        k = t - T_GGRAB
        st["x"] = 1330 - 12 * seg(t, T_GGRAB, T_POPN) + 3 * math.sin(k * 40)
        st["rot"] = -12
        st["face"] = "brace"
        return finalize_g(st)
    if t < T_HEAP:
        p = seg(t, T_POPN, T_HEAP)
        st["x"] = lerp(1318, 1300, eout(p))
        st["y"] = GY - 40 * bump(t, T_POPN, T_HEAP)
        st["rot"] = lerp(-12, -30, p)
        st["face"] = "yelp"
        return finalize_g(st)
    a, b = squash(t, T_HEAP, 0.3, 0.2)
    st.update(x=1300, sx=a * 1.04, sy=b * 0.96, rot=kv(t, [(T_HEAP, -30), (T_HEAP + 0.3, -6)]))
    if t < T_HEAP + 0.35:
        st["face"] = "dazed"
    elif t < T_LOOKN:
        st["face"], st["look"] = "upcross", (0.8, -1)
    elif t < T_SIGH:
        st["face"], st["look"] = "flat", (0.6, -1)
    else:
        st["face"], st["look"] = "susp", (0.4, -1)
    return finalize_g(st)


def finalize_g(st):
    sy = st["sy"]
    if st["mode"] == "floor":
        st["y"] += GR * (1 - sy)
    return st


def cart_x(t):
    if t < T_PUSH:
        return CART0 + (6 * math.sin((t - T_NHIT) * 30) * math.exp(-(t - T_NHIT) * 5) if t > T_NHIT else 0)
    if t < T_DOORHIT:
        p = seg(t, T_PUSH, T_DOORHIT)
        return lerp(CART0, DX + RD + 120, p ** 1.4)
    p = seg(t, T_DOORHIT, T_DOORHIT + 0.6)
    if t < T_DOORHIT + 0.6:
        return lerp(DX + RD + 120, 640, eout(p))
    return lerp(640, 1020, eio(seg(t, T_DOORHIT + 0.6, T_DOORHIT + 1.6)))


# ---------------------------------------------------------------- Nibbo
def n_state(t):
    st = {"mode": "floor", "x": 640.0, "y": NY, "rot": 0.0, "sx": 1.0, "sy": 1.0, "s": 1.0, "face": "happy", "look": (0, 0)}
    if t < T_POP:
        a = theta(t) + 160 + 14
        x, y, c = alpha_pt(a)
        st.update(mode="door", x=x + 46, y=y - NR * 0.84 + 4, s=0.84 + 0.06 * c, sx=0.82, sy=1.1, face="squeezed", rot=-8)
        return st
    if t < T_LAND:
        p = seg(t, T_POP, T_LAND)
        x0, y0, _ = alpha_pt(theta(T_POP) + 174)
        x = lerp(x0 + 46, 640, eout(p))
        y = lerp(y0 - NR * 0.84, NY, p) - 4 * 170 * p * (1 - p)
        st.update(x=x, y=y, s=lerp(0.86, 1, p), rot=30 * math.sin(math.pi * p), face="wow", look=(1, -1))
        return st
    a, b = squash(t, T_LAND, 0.3, 0.22)
    st["sx"], st["sy"] = a, b
    if t < T_DASH0:
        st["face"], st["look"] = "wow", (1, -1)
        return fin_n(st)
    if t < T_HIP:
        x = kv(t, [(T_DASH0, 640), (T_HIP, 930)])
        st.update(x=x, rot=14, face="angry", look=(1, -0.5))
        st["y"] -= 24 * abs(math.sin((t - T_DASH0) * 12))
        return fin_n(st)
    if t < T_NHIT:
        p = seg(t, T_HIP, T_NHIT)
        st.update(x=lerp(930, 1110, p), y=NY - 4 * 140 * p * (1 - p) - 60 * p, rot=200 * p, face="dizzy")
        return st
    if t < T_NLAND1:
        p = seg(t, T_NHIT, T_NLAND1)
        st.update(x=lerp(1110, 1395, p), y=lerp(NY - 60, NY, p) - 4 * 110 * p * (1 - p), rot=200 + 160 * p, face="dizzy", sx=0.9, sy=1.1)
        return st
    a, b = squash(t, T_NLAND1, 0.3, 0.25)
    st.update(x=1395, sx=a, sy=b)
    if t < T_IDEA:
        st["face"] = "dizzy" if t < 2.2 else "angry"
        st["look"] = (-1, -0.3)
        return fin_n(st)
    if t < T_PUSH:
        p = eio(seg(t, T_IDEA, T_GRIP))
        st["x"] = lerp(1395, CART0 + 205, p)
        st["face"], st["look"] = "sly", (-1, 0)
        if t > T_GRIP:
            st["sx"], st["sy"] = 1.1, 0.92
            st["face"] = "angry"
        return fin_n(st)
    if t < T_DOORHIT:
        # pushes, then runs after the cart
        cx = cart_x(t)
        p = seg(t, T_PUSH, T_PUSH + 0.25)
        x = lerp(CART0 + 205, cx + 205, 1) if t < T_PUSH + 0.25 else lerp(cart_x(T_PUSH + 0.25) + 205, 820, eio(seg(t, T_PUSH + 0.25, T_DOORHIT + 0.3)))
        st.update(x=x, rot=-16, face="angry" if t < T_PUSH + 0.3 else "laugh", look=(-1, 0))
        st["y"] -= 20 * abs(math.sin((t - T_PUSH) * 12))
        return fin_n(st)
    if t < T_KCATCH:
        p = seg(t, T_DOORHIT, T_KCATCH)
        st["x"] = lerp(cart_x(T_DOORHIT) + 205 if False else 840, 780, p)
        st["y"] = NY - 4 * 150 * p * (1 - p) * (p > 0.4)
        st["face"], st["look"] = "wow", (-0.6, -1)
        h = seg(t, T_DOORHIT + 0.25, T_KCATCH)
        st["y"] = NY - 140 * math.sin(math.pi * h)
        return st
    if t < T_WALK0:
        a, b = squash(t, T_KCATCH + 0.28, 0.25, 0.18)
        st.update(x=780, sx=a, sy=b)
        st["y"] = NY - 140 * math.sin(math.pi * seg(t, T_KCATCH, T_KCATCH + 0.28)) * (t < T_KCATCH + 0.28)
        if t < T_KISS:
            st["face"], st["look"] = "wow", (0.5, -1)
        elif t < T_TAUNT0:
            st["face"] = "blow"
        else:
            st["face"], st["look"] = "tongue", (-1, 0)
            st["rot"] = -8 + 6 * math.sin((t - T_TAUNT0) * 20)
        return fin_n(st)
    if t < T_SUCK0:
        p = seg(t, T_WALK0, T_SUCK0)
        st.update(x=lerp(780, 1010, p), face="happy", look=(1, 0))
        st["y"] -= 22 * abs(math.sin((t - T_WALK0) * 10))
        st["rot"] = 6 * math.sin((t - T_WALK0) * 10)
        return fin_n(st)
    if t < T_SWAP0:
        # sucked backwards toward the spinning door
        p = seg(t, T_SUCK0, T_SWAP0)
        x0, y0, _ = alpha_pt(0)
        st["x"] = lerp(1010, x0 + 40, p ** 1.8)
        st["y"] = lerp(NY, y0 - NR * 0.92, p ** 2) - 10 * abs(math.sin(t * 25))
        st["rot"] = 22 + 6 * math.sin(t * 40)
        st["sx"], st["sy"] = 1.12, 0.92
        st["face"] = "gape"
        st["look"] = (1, 0)
        return st
    if t < T_SWAP1:
        a = theta(t) - theta(T_SWAP0)
        x, y, c = alpha_pt(a)
        s = 0.84 + 0.08 * c
        st.update(mode="door", x=x, y=y - NR * s, s=s, rot=a, face="dizzy")
        return st
    if t < T_NSPL:
        p = seg(t, T_SWAP1, T_NSPL)
        st.update(mode="out", x=lerp(DX, DX - 120, p), y=lerp(SF - 10 - NR * OS, SF - NR * OS, p) - 4 * 120 * p * (1 - p), s=OS, rot=-300 * p, face="dizzy")
        return st
    if t < T_NIN:
        a, b = squash(t, T_NSPL, 0.35, 0.3)
        st.update(mode="out", x=DX - 120, y=SF - NR * OS, s=OS, sx=a * 1.05, sy=b * 0.95)
        if t < 7.6:
            st["face"] = "spinny"
        elif t < T_NANGRY:
            st["face"], st["look"] = "wet", (1, 0)
        elif t < T_TUG0:
            p = eio(seg(t, T_NANGRY, T_TUG0))
            st["x"] = lerp(DX - 120, DX - 40, p)
            st["face"] = "angry"
        elif t < T_SLY:
            k = t - T_TUG0
            st["x"] = DX - 40 - 3 * math.sin(k * 10)
            st["rot"] = 16
            st["face"] = "careful"
            st["cheek"] = 0.6
        elif t < T_LETGO:
            st["x"] = DX - 40
            st["rot"] = 16
            st["face"] = "sly"
        else:
            p = eio(seg(t, T_LETGO, T_NIN))
            st["x"] = lerp(DX - 40, DX - 150, p)
            st["face"] = "giggle"
        return st
    if t < T_NOUT:
        a = 180 + theta(t) - TH_NIN
        x, y, c = alpha_pt(a)
        s = 0.84 + 0.08 * c
        p = seg(t, T_NIN, T_NIN + 0.05)
        st.update(mode="door", x=x, y=y - NR * s, s=s, rot=a * 0.5, face="giggle")
        return st
    T_NL = T_NOUT + 0.5
    if t < T_NL:
        p = seg(t, T_NOUT, T_NL)
        x0, y0, _ = alpha_pt(0)
        st.update(x=lerp(x0, 760, eout(p)), y=lerp(y0 - NR * 0.92, NY, p) - 4 * 90 * p * (1 - p), s=lerp(0.92, 1, p), rot=360 * eout(p), face="giggle")
        return st
    a, b = squash(t, T_NL, 0.3, 0.2)
    st.update(x=760, sx=a, sy=b)
    if t < T_KFLY + 0.15:
        st["face"] = "happy"
        return fin_n(st)
    if t < T_NDIVE0:
        xk = [(T_KFLY + 0.15, 760), (T_KFLY + 0.45, 760), (T_NDIVE0, 1330)]
        st["x"] = kv(t, xk)
        st["face"], st["look"] = ("wow", (1, -1)) if t < T_KFLY + 0.45 else ("angry", (1, 0))
        if t >= T_KFLY + 0.45:
            st["rot"] = 14
            st["y"] -= 22 * abs(math.sin(t * 12))
        return fin_n(st)
    if t < T_NSQ:
        p = seg(t, T_NDIVE0, T_NSQ)
        st.update(x=lerp(1330, EX, eout(p)), y=NY - 4 * 50 * p * (1 - p), rot=lerp(14, 0, p), face="angry", sx=1.1, sy=0.92)
        return st
    if t < T_POPN:
        k = t - T_NSQ
        tug = seg(t, T_GGRAB, T_POPN)
        st.update(x=EX - 30 * tug, y=NY, sx=0.42 + 0.08 * tug + 0.02 * math.sin(k * 40), sy=1.18, face="squeezed")
        return st
    if t < T_HEAP + 0.05:
        p = seg(t, T_POPN, T_HEAP + 0.05)
        top = (1300 + 10, GY - GR - NR + 30)
        st.update(x=lerp(EX - 30, top[0], eout(p)), y=lerp(NY, top[1], p) - 4 * 140 * p * (1 - p), rot=-360 * p, face="wow", sx=lerp(0.5, 1, cl(p * 3)), sy=lerp(1.18, 1, cl(p * 3)))
        return st
    a, b = squash(t, T_HEAP + 0.05, 0.3, 0.25)
    gs = g_state(t)
    st.update(x=gs["x"] + 14, y=gs["y"] - GR * gs["sy"] - NR * b + 22, sx=a, sy=b, rot=gs["rot"] * 0.6)
    if t < T_HEAP + 0.35:
        st["face"] = "dizzy"
    elif t < T_LOOKN:
        st["face"], st["look"] = "wow", (0.8, -1)
    elif t < T_SIGH:
        st["face"], st["look"] = "watch", (0, -1)
    else:
        st["face"], st["look"] = "giggle", (0, 0)
    return st


def fin_n(st):
    if st["mode"] == "floor":
        st["y"] += NR * (1 - st["sy"])
    return st


# ---------------------------------------------------------------- key
def key_state(t, g, n):
    """(x, y, rot, glow, where) where: board | g | n | fly | floor | pigeon | none."""
    if t < T_GRABK:
        return None
    if t < T_SHOW:
        p = eio(seg(t, T_GRABK, T_SHOW))
        a = (KEY_HOOK[0] - 8, KEY_HOOK[1] + 46)
        b = (g["x"] + 70, g["y"] - GR - 40)
        return lerp(a[0], b[0], p), lerp(a[1], b[1], p), 20 * p, 0, "g"
    if t < T_SCOOP:
        return g["x"] + 70, g["y"] - GR - 40 + 4 * math.sin(t * 8), 20 + 6 * math.sin(t * 5), bump(t, T_SHOW, T_SHOW + 0.6), "g"
    if t < T_DOORHIT:
        return g["x"] + 40, g["y"] - GR * 0.9 - 40, 40, 0, "g"
    if t < T_KCATCH:
        p = seg(t, T_DOORHIT, T_KCATCH)
        g0 = g_state(T_DOORHIT - 0.001)
        a = (g0["x"] + 40, g0["y"] - GR * 0.9 - 40)
        b = (780 + 10, NY - 140 - NR - 30)
        x, y = arc_pt(a, b, p, 260)
        return x, y, 720 * p, 0, "fly"
    if t < T_SUCK0:
        hx, hy = n_key_hand(t, n)
        rot = 0
        if T_KISS <= t < T_TAUNT0:
            hx, hy = n["x"] - 30, n["y"] - 20
            rot = 70
        return hx, hy, rot + 10 * math.sin(t * 6), 0.0, "n"
    if t < T_SWAP0 + 0.05:
        p = seg(t, T_SUCK0, T_SWAP0)
        hx, hy = n["x"] + 100 + 60 * p, n["y"] - 30
        return hx, hy, -40 + 30 * math.sin(t * 40), 0, "n"
    if t < T_GKEY:
        p = seg(t, T_SWAP0 + 0.05, T_GKEY)
        a = (DX + 40, FLOOR - 160)
        b = (640 + 60, GY - GR - 30)
        x, y = arc_pt(a, b, p, 240)
        return x, y, 900 * p, 0, "fly"
    if t < T_KFLY:
        if t < T_LETGO:
            gx, gy = g_key_hand(t, g)
            rot = 20
            if T_BLOW <= t < T_LOOKBACK:
                rot = 30 + 15 * math.sin(t * 12)
            return gx, gy, rot, bump(t, T_BLOW, T_BLOW + 0.4), "g"
        return g["x"] + 60 * g["s"], g["y"] - 70 * g["s"], 40, 0, "g"
    if t < T_KBTN:
        p = seg(t, T_KFLY, T_KBTN)
        g0 = g_state(T_KFLY)
        a = (g0["x"] + 60, g0["y"] - 70)
        b = (BTN[0] - 30, BTN[1] - 10)
        x, y = arc_pt(a, b, p, 420)
        return x, y, 1080 * p, 0, "fly"
    if t < T_KFLOOR:
        p = seg(t, T_KBTN, T_KFLOOR)
        x = lerp(BTN[0] - 30, 1395, p)
        y = lerp(BTN[1] - 10, FLOOR - 30, ein(p)) - 40 * bump(t, T_KBTN, T_KBTN + 0.15)
        return x, y, 1080 + 200 * p, 0, "fly"
    if t < T_PDIVE1 + 0.1:
        return 1395, FLOOR - 30, 1280 + 4 * math.sin(t * 20) * (t < T_KFLOOR + 0.2), bump(t, T_KFLOOR, T_KFLOOR + 0.4), "floor"
    return None


def n_key_hand(t, n):
    if t < T_KISS:
        return n["x"] + 30, n["y"] - NR - 40
    if t < T_TAUNT0:
        return n["x"] - 30, n["y"] - 20
    if t < T_WALK0:
        return n["x"] + 96, n["y"] - 60
    return n["x"] + 90, n["y"] - 40 + 6 * math.sin(t * 10)


def g_key_hand(t, g):
    if t < T_BLOW:
        return g["x"] + 80, g["y"] - GR - 30
    if t < T_LOOKBACK:
        return g["x"] - 20, g["y"] + 50
    if t < T_TUGRUN:
        return g["x"] - 60 - 70, g["y"] - 60
    return g["x"] + 40, g["y"] - GR - 20


def pigeon_state(t):
    """(x, y, face, flap, facing, rot, beak_key, bob)."""
    perch = (DIAL[0] + 4, DIAL[1] - 104)
    if t < T_PWAKE:
        return perch[0], perch[1] + 2 * math.sin(t * 2), "sleep", 0, -1, 0, False, 3 * math.sin(t * 2)
    if t < T_PDIVE0:
        return perch[0], perch[1] - 14 * bump(t, T_PWAKE, T_PWAKE + 0.2), "open", 0.6 * bump(t, T_PWAKE, T_PWAKE + 0.2), -1, 0, False, -6
    if t < T_PDIVE1:
        p = seg(t, T_PDIVE0, T_PDIVE1)
        x, y = arc_pt(perch, (1425, FLOOR - 52), eio(p), -60)
        return x, y, "open", 0.5 + 0.5 * math.sin(t * 50), -1, -20 * math.sin(math.pi * p), False, 0
    if t < T_PIN0:
        return 1425, FLOOR - 52, "open", 0, -1, 30 * bump(t, T_PDIVE1, T_PIN0), t > T_PDIVE1 + 0.08, 0
    if t < T_PIN1:
        p = seg(t, T_PIN0, T_PIN1)
        x, y = arc_pt((1425, FLOOR - 52), (EX + 40, ET + 182), eio(p), 60)
        return x, y, "open", 0.5 + 0.5 * math.sin(t * 50), 1, 0, True, 0
    return EX + 40, ET + 182, "smug", 0, -1, 0, True, 2 * math.sin(t * 6)


# ---------------------------------------------------------------- hands
def g_hands(t, g):
    x, y, s = g["x"], g["y"], g["s"]
    if g["mode"] in ("door", "cart"):
        if g["mode"] == "cart" or t < T_POP:
            return [(x - 110 * s, y - 60 * s), (x + 100 * s, y - 90 * s)]
        return [(x - 100 * s, y - 50 * s), (x + 100 * s, y - 50 * s)]
    if g["mode"] == "out":
        if t >= T_SPIN0:
            k = t - T_SPIN0
            return [(x + 110 * s, y - 20 * s + 14 * math.sin(k * 30)), (x + 120 * s, y + 30 * s - 14 * math.sin(k * 30))]
        if T_GLASS0 + 0.22 <= t < T_GLASS1 + 0.15:
            return [(x - 90 * s, y - 40 * s), (x + 90 * s, y - 40 * s)]
        return [(x - 110 * s, y + 40 * s), (x + 110 * s, y + 40 * s)]
    if t < T_DASH0:
        return [(x - 110, y + 60), (x + 110, y + 60)]
    if t < 1.5:
        k = t - T_DASH0
        return [(x - 120, y + 30 + 30 * math.sin(k * 16)), (x + 120, y + 30 - 30 * math.sin(k * 16))]
    if t < T_REACH0:
        p = bump(t, 1.45, T_BELL + 0.12)
        return [(lerp(x - 100, BELL[0], cl(seg(t, 1.45, T_BELL) * 1.2)), lerp(y + 40, BELL[1] - 46, cl(seg(t, 1.45, T_BELL) * 1.2)) - 30 * (t < T_BELL) * bump(t, 1.45, T_BELL)), (x + 110, y + 50)]
    if t < T_SHOW:
        p = eio(seg(t, T_REACH0, T_GRABK))
        q = eio(seg(t, T_GRABK, T_SHOW))
        tgt = (KEY_HOOK[0] - 6, KEY_HOOK[1] + 12)
        hx = lerp(x + 100, tgt[0], p) if t < T_GRABK else lerp(tgt[0], x + 70, q)
        hy = lerp(y - 20, tgt[1], p) if t < T_GRABK else lerp(tgt[1], y - GR - 40, q)
        return [(x - 100, y + 50), (hx, hy)]
    if t < T_SCOOP:
        return [(x - 110, y + 50), (x + 70, y - GR - 40 + 4 * math.sin(t * 8))]
    if t < T_GKEY:
        return [(x - 110, y - 40), (x + 110, y - 60)]
    if t < T_TUGRUN:
        kh = g_key_hand(t, g)
        other = (x - 110, y + 50)
        if t >= T_LOOKBACK:
            other = (x + 110, y + 40)
        if T_BLOW <= t < T_LOOKBACK:
            other = (x - 60, y + 70)
        return [other, kh]
    if t < T_LETGO:
        if t < T_TUG0:
            return [(x - 120, y), (x + 40, y - GR - 20)]
        edge = DX + RD + 6
        k = t - T_TUG0
        return [(edge + 4 * math.sin(k * 10), y - 30), (x + 40, y - GR - 20)]
    if t < T_GGRAB:
        if t < T_STOP + 0.6:
            k = t - T_STOP
            return [(x - 120, y - 40 + 30 * math.sin(k * 10)), (x + 120, y - 40 - 30 * math.sin(k * 10))]
        k = t - T_STOP
        return [(x - 110, y + 30 * math.sin(k * 14)), (x + 130, y - 20)]
    if t < T_POPN:
        n = n_state(t)
        return [(n["x"] - 30, n["y"] - 30), (n["x"] - 30, n["y"] + 30)]
    if t < T_HEAP:
        return [(x - 120, y - 80), (x + 120, y - 80)]
    return [(x - 120, y + 50), (x + 120, y + 50)]


def n_hands(t, n):
    x, y, s = n["x"], n["y"], n["s"]
    if n["mode"] == "door":
        return [(x - 80 * s, y - 40 * s), (x + 80 * s, y - 40 * s)]
    if n["mode"] == "out":
        if T_TUG0 <= t < T_SLY:
            return [(x + 90 * s, y - 30 * s), (x + 90 * s, y + 20 * s)]
        if T_SLY <= t < T_LETGO:
            return [(x + 90 * s, y - 30 * s), (x - 40 * s, y + 90 * s)]
        return [(x - 90 * s, y + 40 * s), (x + 90 * s, y + 40 * s)]
    if T_GRIP <= t < T_PUSH + 0.25:
        cx = cart_x(t)
        return [(cx + 130, FLOOR - 250), (cx + 130, FLOOR - 170)]
    if T_DOORHIT <= t < T_SUCK0 + 0.0 and t >= T_KCATCH - 0.15:
        kh = n_key_hand(t, n)
        return [(x - 90, y + 40) if not (T_KISS <= t < T_TAUNT0) else (x + 90, y + 40), kh]
    if T_SUCK0 <= t < T_SWAP0:
        return [(x - 90, y + 50), (x + 100, y - 30)]
    if T_NSQ <= t < T_POPN:
        return [(x - 40, y - 70), (x + 40, y - 70)]
    if t < T_DASH0:
        return [(x - 90, y + 40), (x + 90, y + 40)]
    return [(x - 90, y + 40), (x + 90, y + 40)]


def draw_g(ctx, g, t):
    s = GS * g["s"]
    return (grumpo(ctx, g["x"], g["y"], s, "none", 0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
            + g_face4(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"]))


def draw_n(ctx, n, t):
    r = NR * n["s"]
    return (nibbo(ctx, n["x"], n["y"], r, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
            + n_face4(n["x"], n["y"], r, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"], n.get("cheek", 0.0)))


def char_svg(ctx, who, st, t):
    s = st["s"]
    if who == "g":
        hs = g_hands(t, st)
        return (arms_only(st["x"], st["y"], GR * s, hs, INK, 12 * s) + draw_g(ctx, st, t) + hands_only(hs, GFILL, 16 * s))
    hs = n_hands(t, st)
    return (arms_only(st["x"], st["y"], NR * s * min(st["sx"], st["sy"]), hs, NS, 9 * s) + draw_n(ctx, st, t) + hands_only(hs, NB, 13 * s))


# ---------------------------------------------------------------- camera
CK = [(0.0, (420, 1470, 1.55)), (0.55, (440, 1470, 1.55)), (1.0, (660, 1465, 1.42)), (1.5, (900, 1460, 1.42)),
      (2.0, (1060, 1460, 1.42)), (2.7, (1100, 1465, 1.4)), (3.3, (720, 1470, 1.4)), (3.9, (520, 1475, 1.5)),
      (4.6, (520, 1480, 1.55)), (5.2, (600, 1470, 1.45)), (5.9, (690, 1465, 1.36)), (6.6, (560, 1470, 1.4)),
      (7.3, (480, 1480, 1.5)), (8.2, (470, 1480, 1.52)), (8.8, (450, 1490, 1.62)), (9.9, (440, 1490, 1.64)),
      (10.4, (500, 1475, 1.45)), (T_KFLY + 0.5, (860, 1460, 1.36)), (T_KBTN + 0.2, (1200, 1465, 1.4)),
      (T_PIN1, (1320, 1475, 1.48)), (T_NSQ + 0.1, (1400, 1490, 1.62)), (T_HEAP + 0.2, (1340, 1490, 1.58)),
      (DUR, (1320, 1495, 1.66))]
SHAKES = [(T_LAND, 7, 0.25), (T_HIP, 8, 0.25), (T_BELL, 4, 0.15), (T_NHIT, 8, 0.25), (T_DOORHIT, 14, 0.4),
          (T_GSPL, 6, 0.2), (T_SWAP1, 10, 0.3), (T_NSPL, 6, 0.2), (T_GKEY, 6, 0.2), (T_LETGO, 10, 0.3),
          (T_KBTN, 6, 0.2), (T_NSQ, 10, 0.3), (T_POPN, 8, 0.25), (T_HEAP, 10, 0.3)]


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
    if T_SPIN0 + 0.5 <= t < T_SWAP0:
        amp = max(amp, 3 * seg(t, T_SPIN0 + 0.5, T_SWAP0))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g = g_state(t)
    n = n_state(t)
    ks = key_state(t, g, n)
    ps = pigeon_state(t)

    L = []
    # ---- street (behind the wall, seen through the door opening)
    L.append(street(t))
    outside = []
    for who, st in (("n", n), ("g", g)):
        if st["mode"] == "out":
            outside.append(char_svg(ctx, who, st, t))
    L.append('<g clip-path="url(#opening)">' + "".join(outside))
    if g["mode"] == "out" or n["mode"] == "out":
        pass
    if ks and ks[4] == "n" and n["mode"] == "out":
        L.append(key_svg(ks[0], ks[1], ks[2], 0.9))
    # splashes outside
    for ts, xx in ((T_GSPL, DX - 70), (T_NSPL, DX - 120)):
        q = seg(t, ts, ts + 0.5)
        if 0 < q < 1:
            for k in range(7):
                a = math.radians(200 + k * 23)
                d = 30 + 110 * q
                L.append(f'<circle cx="{xx + d*math.cos(a):.0f}" cy="{SF - 6 + d*0.6*math.sin(a) + 90*q*q:.0f}" r="{9*(1-q)+3:.1f}" fill="#9ad3f5" stroke="#3a6a8a" stroke-width="2"/>')
            L.append(f'<ellipse cx="{xx}" cy="{SF}" rx="{60+80*q:.0f}" ry="{10+8*q:.0f}" fill="none" stroke="#b8d4ff" stroke-width="4" opacity="{1-q:.2f}"/>')
    if g["mode"] == "out" and t > T_GSPL:
        L.append(drips(g["x"], g["y"] - GR * OS * 0.2, t, 3, 0.8))
    if n["mode"] == "out" and t > T_NSPL:
        L.append(drips(n["x"], n["y"] - 10, t + 0.3, 2, 0.7))
    L.append(rain(t, DX - RD - 20, DX + RD + 20, DT - 40, FLOOR, 30, 3, 0.6))
    L.append('</g>')
    # ---- lobby wall + door
    L.append(lobby_wall(t))
    L.append(door_frame())
    L.append(floor_layer(t))
    L.append(drum_back(t))
    inside = []
    for who, st in (("g", g), ("n", n)):
        if st["mode"] == "door":
            inside.append((alpha_depth(st), char_svg(ctx, who, st, t)))
    inside.sort(key=lambda z: z[0])
    L += [s for _, s in inside]
    if ks and ks[4] == "g" and g["mode"] == "door":
        L.append(key_svg(ks[0], ks[1], ks[2], 0.8))
    L.append(drum_front(t))
    # ---- props
    L.append(key_board(t, t < T_GRABK))
    lift_svg, op = elevator(t)
    L.append(lift_svg)
    # pigeon inside the cab after it walks in (behind doors)
    pig = pigeon(ps[0], ps[1], 1.0, ps[2], ps[3], ps[4], ps[5], ps[6], t, ps[7])
    if t >= T_PIN1 - 0.15:
        L.append('<g clip-path="url(#liftclip)">' + pig + '</g>')
    L.append(elevator_doors(t, op))
    L.append(palm(1760, t, -30 * bump(t, T_SUCK0, T_SWAP0 + 0.3)))
    L.append(desk(t, bump(t, T_BELL, T_BELL + 0.12)))
    if t < T_PIN1 - 0.15:
        L.append(pig)
    # cart
    cx = cart_x(t)
    wob = 0.0
    if t > T_NHIT:
        wob = 3 * math.sin((t - T_NHIT) * 22) * math.exp(-(t - T_NHIT) * 4)
    if t > T_DOORHIT:
        wob += 4 * math.sin((t - T_DOORHIT) * 18) * math.exp(-(t - T_DOORHIT) * 3)
    tilt = 0.0
    if T_DOORHIT <= t < T_DOORHIT + 0.4:
        tilt = -8 * bump(t, T_DOORHIT, T_DOORHIT + 0.4)
    L.append(shadow(cx, FLOOR + 6, 160))
    L.append(cart(cx, wob, tilt))
    # ---- lobby characters
    for who, st, R in (("g", g, GR), ("n", n, NR)):
        if st["mode"] in ("floor", "cart"):
            L.append(shadow(st["x"], FLOOR + 6, R * 1.0, 1 - 0.5 * cl((FLOOR - R - st["y"]) / 220)))
    order = [("n", n), ("g", g)] if t < T_POPN else [("g", g), ("n", n)]
    for who, st in order:
        if st["mode"] in ("floor", "cart"):
            L.append(char_svg(ctx, who, st, t))
    if T_NSQ <= t < T_POPN:
        L.append(elevator_doors(t, op))
    # key (lobby)
    if ks and ks[4] in ("g", "n", "fly", "floor") and not (ks[4] == "n" and n["mode"] == "out") and not (ks[4] == "g" and g["mode"] == "door"):
        L.append(key_svg(ks[0], ks[1], ks[2], 1.15, ks[3]))
        if ks[4] in ("g", "n"):
            hs = g_hands(t, g) if ks[4] == "g" else n_hands(t, n)
            if ks[4] == "g" and g["mode"] in ("floor", "cart"):
                L.append(hands_only([hs[1]], GFILL, 16))
    # ---- FX
    FX = []
    FX.append(glint(KEY_HOOK[0] + 30, KEY_HOOK[1] + 30, seg(t, 0.75, 1.25), 1.0))
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 70, "!", seg(t, T_SEE - 0.05, T_SEE + 0.5), "#ffcf3a") if t < 1.6 else "")
    FX.append(symbol(n["x"] + 10, n["y"] - NR - 60, "!", seg(t, T_SEE, T_SEE + 0.55), "#ffcf3a") if t < 1.6 else "")
    FX.append(impact(lerp(g["x"], n["x"], 0.5), g["y"], seg(t, T_HIP, T_HIP + 0.25)))
    FX.append(speed_lines(g["x"] - 120, g["y"], 0, 0.7 * bump(t, T_DASH0, 1.45)))
    FX.append(impact(BELL[0], BELL[1] - 40, seg(t, T_BELL, T_BELL + 0.25), "#ffffff"))
    FX.append(burst_lines(BELL[0], BELL[1] - 30, seg(t, T_BELL, T_BELL + 0.45), 40, 120, 10, "#fff6a8", 6))
    FX.append(impact(1130, FLOOR - 230, seg(t, T_NHIT, T_NHIT + 0.25)))
    if T_NLAND1 <= t < 2.25:
        FX.append(stars_ring(1395, NY - NR - 30, t, 60))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "!", seg(t, T_IDEA - 0.05, T_IDEA + 0.5), "#ffcf3a"))
    if ks and T_SHOW <= t < T_SCOOP:
        FX.append(glint(ks[0] + 40, ks[1] - 40, seg(t, T_SHOW, T_SHOW + 0.5), 0.9))
    if T_PUSH < t < T_DOORHIT:
        FX.append(speed_lines(cx + 170, FLOOR - 200, 180, 0.8))
        FX.append(speed_lines(cx + 170, FLOOR - 80, 180, 0.6))
    FX.append(symbol(g["x"], g["y"] - GR - 50, "!", seg(t, T_SCOOP - 0.05, T_SCOOP + 0.45), "#ff5a3a"))
    FX.append(impact(DX + RD - 20, FLOOR - 220, seg(t, T_DOORHIT, T_DOORHIT + 0.3), "#ffffff"))
    FX.append(burst_lines(DX + RD - 20, FLOOR - 220, seg(t, T_DOORHIT, T_DOORHIT + 0.4), 60, 170, 12, "#fff6a8", 8))
    if ks and T_KCATCH <= t < T_KCATCH + 0.5:
        FX.append(glint(ks[0] + 30, ks[1] - 30, seg(t, T_KCATCH, T_KCATCH + 0.5), 0.9))
    if T_KISS <= t < T_TAUNT0 + 0.4:
        for k, t0 in enumerate((T_KISS + 0.05, T_KISS + 0.2)):
            q = seg(t, t0, t0 + 0.7)
            if 0 < q < 1:
                FX.append(heart(n["x"] - 60 + 20 * k + 8 * math.sin(q * 8), n["y"] - 70 - 90 * q, 0.8, 1 - q))
    if T_GLASS0 + 0.22 <= t < T_SPIN0:
        FX.append(bolt(DX + 60, SF - 150, n["x"] - 50, n["y"] - 20, seg(t, T_TAUNT0, T_TAUNT1 + 0.1), t) if T_TAUNT0 <= t < T_TAUNT1 + 0.1 else "")
    # spin gust + suction streaks
    if T_SPIN0 + 0.3 <= t < T_SWAP1 + 0.2:
        k = cl((t - T_SPIN0 - 0.3) / 0.6)
        for j in range(6):
            q = (t * 2.6 + j / 6) % 1
            yy = 1380 + j * 62
            x1 = lerp(1150, DX + RD + 20, q)
            FX.append(f'<path d="M{x1:.0f} {yy} q40 -14 80 0 t80 0" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="{0.55*k*(1-q):.2f}"/>')
        # papers flying from the desk
        for j in range(3):
            q = seg(t, T_SUCK0 + j * 0.18, T_SUCK0 + 0.7 + j * 0.18)
            if 0 < q < 1:
                FX.append(f'<g transform="translate({lerp(930 + 30*j, DX + 80, q):.0f} {DESK_TOP - 30 - 160*math.sin(math.pi*q) + 40*j:.0f}) rotate({q*720:.0f})"><rect x="-22" y="-16" width="44" height="32" fill="#fff8ea" stroke="{OL}" stroke-width="3"/></g>')
    if T_SUCK0 <= t < T_SWAP0:
        FX.append(sweat(n["x"] + 60, n["y"] - 70, seg(t, T_SUCK0 + 0.1, T_SUCK0 + 0.6), 0.9))
        FX.append(symbol(n["x"] + 20, n["y"] - NR - 50, "!", seg(t, T_SUCK0, T_SUCK0 + 0.5), "#ff5a3a"))
        # skid marks
        FX.append(f'<path d="M{n["x"]+40:.0f} {FLOOR+4} H{min(1010, n["x"]+260):.0f}" stroke="#221c2e" stroke-width="5" opacity="0.35"/>')
    if g["mode"] == "out" and t >= T_SPIN0:
        FX.append(sweat(g["x"] + 50, g["y"] - 60, seg((t - T_SPIN0) % 0.6, 0, 0.6), 0.8))
    if ks and T_GKEY <= t < T_GKEY + 0.5:
        FX.append(glint(ks[0] + 30, ks[1] - 30, seg(t, T_GKEY, T_GKEY + 0.5), 0.9))
    if T_BLOW <= t < T_LOOKBACK:
        FX.append(puff_lines(g["x"] + 20, g["y"] + 60, seg(t, T_BLOW, T_BLOW + 0.35), 160))
    if T_TUG0 + 0.15 <= t < T_LETGO:
        FX.append(sweat(g["x"] + 70, g["y"] - 80, seg((t - T_TUG0) % 0.7, 0, 0.7), 1.1))
        FX.append(bolt(n["x"] + 40, n["y"] - 30, g["x"] - 80, g["y"] - 30, seg(t, T_TUG0 + 0.2, T_TUG0 + 0.9), t) if t < T_TUG0 + 0.9 else "")
    FX.append(symbol(n["x"] + 10, n["y"] - NR * OS - 40, "!", seg(t, T_SLY, T_SLY + 0.4), "#ffcf3a") if n["mode"] == "out" else "")
    FX.append(impact(DX + RD - 10, FLOOR - 160, seg(t, T_LETGO, T_LETGO + 0.25), "#ffffff"))
    if ks and ks[4] == "fly" and T_KFLY <= t < T_KBTN:
        FX.append(speed_lines(ks[0] - 40, ks[1], 15, 0.6))
    FX.append(impact(BTN[0], BTN[1], seg(t, T_KBTN, T_KBTN + 0.25), "#fff6a8"))
    FX.append(burst_lines(BTN[0], BTN[1], seg(t, T_KBTN, T_KBTN + 0.4), 30, 100, 10, "#fff6a8", 6))
    FX.append(symbol(ps[0] - 10, ps[1] - 70, "!", seg(t, T_PWAKE, T_PWAKE + 0.45), "#ffcf3a") if t < T_PDIVE0 + 0.2 else "")
    if T_PDIVE0 <= t < T_PIN0 + 0.4:
        for k in range(3):
            q = seg(t, T_PDIVE0 + k * 0.2, T_PDIVE0 + 0.9 + k * 0.2)
            if 0 < q < 1:
                FX.append(feather(ps[0] + 40 * math.sin(q * 6 + k), ps[1] - 40 + 140 * q, 60 * math.sin(q * 8)))
    if T_PIN1 <= t < T_CLOSED:
        FX.append(glint(EX + 10, FLOOR - 100, seg(t, T_PIN1, T_PIN1 + 0.45), 0.8))
    FX.append(impact(EX, NY - 10, seg(t, T_NSQ, T_NSQ + 0.25), "#ffffff"))
    FX.append(symbol(g["x"], g["y"] - GR - 50, "!", seg(t, T_NSQ - 0.1, T_NSQ + 0.4), "#ff5a3a") if t > T_STOP + 0.6 else "")
    if T_GGRAB <= t < T_POPN:
        FX.append(sweat(g["x"] - 60, g["y"] - 80, seg(t, T_GGRAB, T_POPN), 1.0))
    FX.append(burst_lines(EX - 40, NY, seg(t, T_POPN, T_POPN + 0.4), 40, 130, 10, "#fff6a8", 7))
    FX.append(impact(1300, GY + 60, seg(t, T_HEAP, T_HEAP + 0.3), "#fff6a8"))
    if T_HEAP <= t < T_RISE0 + 0.5:
        FX.append(stars_ring(1310, GY - GR - NR - 20, t, 80))
    # needle ding sparkles
    for td in (T_RISE0 + 0.35, T_RISE0 + 0.7, T_RISE1):
        FX.append(burst_lines(DIAL[0], DIAL[1] - 10, seg(t, td, td + 0.3), 50, 90, 8, "#ffffff", 4))
    # the last feather drifts down onto Nibbo's head
    if t >= T_FEATH:
        q = seg(t, T_FEATH, T_FLAND)
        nx, ny = n["x"], n["y"] - NR * n["sy"] - 14
        fx = lerp(EX - 20, nx + 6, q) + 50 * math.sin(q * 9) * (1 - q)
        fy = lerp(ET + 60, ny, eio(q))
        FX.append(f'<g transform="translate({fx:.1f} {fy:.1f}) scale(1.7)">' + feather(0, 0, 50 * math.sin(q * 9) * (1 - q) + 70 * q) + '</g>')
    if t >= T_SIGH:
        FX.append(puff_lines(g["x"] - 10, g["y"] + 70, seg(t, T_SIGH, T_SIGH + 0.35), 120))
    L += FX

    cxx, cyy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#3e1e0e"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Rainy night hotel:", "ONLY 1 ROOM LEFT"))


def alpha_depth(st):
    return st["y"] + 200 * st["s"]


# ---------------------------------------------------------------- sound
def build_sfx():
    # ambience: rain outside (looped), soft lobby hum
    tt = 0.0
    while tt < DUR:
        sfx(tt, "rain", 0.22, 1.0)
        tt += 2.8
    # 0: burst out of the revolving door
    sfx(0.0, "whirr", 0.5, 1.2); sfx(0.05, "squeak", 0.4, 1.3); sfx(0.25, "rub_squeak", 0.5, 1.0)
    sfx(T_POP, "pop", 0.8, 1.0); sfx(T_POP + 0.02, "whoosh", 0.5, 1.2)
    sfx(T_LAND, "thud", 0.7, 1.0); sfx(T_LAND + 0.05, "hop", 0.5, 1.4)
    sfx(0.8, "shine", 0.6, 1.2); sfx(0.82, "jingle", 0.5, 1.3)
    sfx(T_SEE, "gasp", 0.5, 1.0); sfx(T_SEE + 0.05, "gasp", 0.4, 1.5)
    # 1: dash, hip check, bell, grab key
    sfx(T_DASH0, "whoosh", 0.6, 1.0); sfx(T_DASH0 + 0.03, "zip", 0.4, 1.3)
    for k in range(4):
        sfx(T_DASH0 + 0.05 + k * 0.07, "footfall", 0.4, 1.3 + 0.1 * (k % 2))
    sfx(T_HIP, "bonk", 0.8, 0.9); sfx(T_HIP + 0.02, "boing", 0.6, 1.2)
    sfx(T_BELL, "ding", 0.9, 1.6); sfx(T_BELL + 0.02, "tink", 0.6, 1.8)
    sfx(T_NHIT, "thud", 0.8, 1.1); sfx(T_NHIT + 0.02, "clatter", 0.5, 1.2); sfx(T_NHIT + 0.05, "cart_rattle", 0.5, 1.2)
    sfx(T_NLAND1, "thud", 0.6, 1.3); sfx(T_NLAND1 + 0.1, "tweet", 0.4, 1.2)
    sfx(T_REACH0, "stretch", 0.6, 1.2)
    sfx(T_GRABK, "keys", 0.9, 1.0); sfx(T_GRABK + 0.03, "pop", 0.4, 1.5)
    sfx(T_SHOW, "shine", 0.6, 1.3); sfx(T_SHOW + 0.05, "jingle", 0.6, 1.0)
    sfx(2.5, "laugh", 0.35, 0.75)
    # 2: cart shove -> scoop -> door -> outside in the rain
    sfx(T_IDEA, "ding", 0.4, 2.0)
    sfx(T_GRIP, "tap", 0.5, 1.2)
    sfx(T_PUSH, "strain", 0.5, 1.6); sfx(T_PUSH + 0.05, "cart_rattle", 0.9, 1.0); sfx(T_PUSH + 0.6, "cart_rattle", 0.8, 1.15)
    sfx(T_SCOOP, "thud", 0.6, 1.0); sfx(T_SCOOP + 0.02, "yelp", 0.8, 0.9)
    sfx(T_DOORHIT, "glass_clang", 0.9, 0.9); sfx(T_DOORHIT + 0.01, "metal_crash", 0.5, 1.4); sfx(T_DOORHIT + 0.05, "whirr", 0.7, 1.0)
    sfx(T_DOORHIT + 0.1, "keys", 0.6, 1.2); sfx(T_DOORHIT + 0.12, "whoosh", 0.5, 1.5)
    sfx(T_GOUT, "whoosh", 0.6, 0.9)
    sfx(T_GSPL, "splash", 0.9, 1.0)
    sfx(T_KCATCH, "jingle", 0.8, 1.2); sfx(T_KCATCH + 0.02, "ding", 0.4, 1.8)
    sfx(T_KISS, "kiss", 0.7, 1.4)
    sfx(T_GLASS0 + 0.22, "rub_squeak", 0.9, 0.8); sfx(T_GLASS0 + 0.35, "squeak_slide", 0.3, 0.8)
    sfx(T_TAUNT0, "laugh", 0.6, 1.7); sfx(T_TAUNT0 + 0.3, "laugh", 0.4, 1.8)
    sfx(4.9, "grumble", 0.6, 1.0)
    for k in range(4):
        sfx(T_WALK0 + k * 0.17, "tiptoe", 0.5, 1.2 + 0.1 * (k % 2))
    sfx(T_WALK0 + 0.1, "innocent_whistle", 0.35, 1.2)
    # 3: Grumpo spins the door from outside -> suction -> swap
    sfx(T_SPIN0, "strain", 0.6, 1.0); sfx(T_SPIN0 + 0.05, "spin_up", 0.6, 0.8)
    sfx(T_SPIN0 + 0.5, "spin_up", 0.7, 1.0); sfx(T_SPIN0 + 0.9, "whirr", 0.8, 1.2)
    sfx(T_SUCK0 - 0.1, "fan_gale", 0.8, 1.0); sfx(T_SUCK0, "vacuum", 0.7, 1.0)
    sfx(T_SUCK0 + 0.1, "gasp", 0.6, 1.3); sfx(T_SUCK0 + 0.2, "squeak_slide", 0.7, 1.3)
    sfx(T_SUCK0 + 0.3, "crinkle", 0.4, 1.2)
    sfx(T_SWAP0, "suck", 0.9, 0.9); sfx(T_SWAP0 + 0.03, "whoosh", 0.8, 1.2); sfx(T_SWAP1, "pop", 0.7, 1.1)
    sfx(T_SWAP1 + 0.02, "yelp", 0.6, 1.5)
    sfx(T_NSPL, "splash", 0.9, 1.2)
    sfx(T_GKEY, "jingle", 0.8, 1.0); sfx(T_GKEY + 0.02, "thud", 0.6, 1.0)
    sfx(7.75, "wind_down", 0.4, 1.2)
    sfx(T_BLOW, "blow", 0.6, 1.2); sfx(T_BLOW + 0.25, "squeak", 0.5, 1.6)
    sfx(7.9, "drip", 0.5, 1.0); sfx(8.1, "drip", 0.4, 1.2)
    sfx(T_LOOKBACK, "laugh", 0.5, 0.75)
    # 4: tug of war on the door
    sfx(T_NANGRY, "grumble", 0.4, 1.6)
    sfx(T_TUG0, "tap", 0.5, 1.0); sfx(T_TUG0 + 0.02, "door_creak", 0.7, 1.0)
    sfx(T_TUG0 + 0.1, "strain", 0.8, 1.0); sfx(T_TUG0 + 0.5, "strain", 0.6, 1.6); sfx(T_TUG0 + 0.6, "door_creak", 0.6, 1.1)
    sfx(T_TUG0 + 0.9, "strain", 0.7, 1.1); sfx(T_TUG0 + 1.0, "door_creak", 0.5, 0.9)
    sfx(T_SLY, "ding", 0.35, 2.0)
    sfx(T_LETGO, "whoosh", 0.8, 0.9); sfx(T_LETGO + 0.03, "yelp", 0.9, 0.85); sfx(T_LETGO + 0.05, "spin_up", 0.8, 1.2)
    sfx(T_LETGO + 0.4, "whirr", 0.7, 1.3); sfx(T_LETGO + 1.0, "whirr", 0.6, 1.1); sfx(T_LETGO + 1.5, "wind_down", 0.6, 1.0)
    sfx(T_NIN, "hop", 0.6, 1.6); sfx(T_NOUT, "whoosh", 0.6, 1.5); sfx(T_NOUT + 0.5, "thud", 0.5, 1.4)
    sfx(T_NOUT + 0.2, "laugh", 0.5, 1.8)
    # 5: key flies to the button -> DING -> pigeon steals it -> doors close
    sfx(T_KFLY, "keys", 0.8, 1.1); sfx(T_KFLY + 0.02, "whoosh", 0.6, 1.6)
    sfx(T_KFLY + 0.3, "gasp", 0.6, 1.5)
    sfx(T_KBTN, "click", 0.8, 1.0); sfx(T_KBTN + 0.08, "metro_chime", 0.7, 1.2)
    sfx(T_KFLOOR, "tink", 0.6, 1.4); sfx(T_KFLOOR + 0.12, "tink", 0.4, 1.6)
    sfx(T_OPEN0, "lift_door", 0.7, 1.0)
    sfx(T_PWAKE, "squawk", 0.5, 1.4)
    sfx(T_PDIVE0, "wingflap", 0.8, 1.2); sfx(T_PDIVE0 + 0.2, "wingflap", 0.7, 1.3)
    sfx(T_PDIVE1 + 0.08, "peck", 0.7, 1.0); sfx(T_PDIVE1 + 0.12, "jingle", 0.6, 1.4)
    for k in range(3):
        sfx(T_PIN0 + 0.05 + k * 0.13, "tap", 0.4, 1.8)
    sfx(T_CLOSE0, "lift_door", 0.7, 0.9)
    sfx(T_NDIVE0, "whoosh", 0.7, 1.2); sfx(T_NDIVE0 + 0.03, "yelp", 0.5, 1.7)
    sfx(T_NSQ, "squish", 0.9, 1.0); sfx(T_NSQ + 0.02, "clack", 0.7, 0.9); sfx(T_NSQ + 0.1, "rub_squeak", 0.5, 1.4)
    sfx(T_GGRAB, "slap", 0.5, 1.2); sfx(T_GGRAB + 0.05, "strain", 0.8, 1.0); sfx(T_GGRAB + 0.1, "stretch", 0.6, 1.3)
    sfx(T_POPN, "cork_pop", 1.0, 1.0); sfx(T_POPN + 0.03, "whoosh", 0.5, 1.4)
    sfx(T_CLOSED, "clack", 0.8, 0.8)
    sfx(T_HEAP, "thud", 0.9, 0.9); sfx(T_HEAP + 0.05, "squish", 0.5, 1.2); sfx(T_HEAP + 0.2, "tweet", 0.4, 1.2)
    sfx(T_RISE0, "lift_hum", 0.5, 1.0)
    for td in (T_RISE0 + 0.35, T_RISE0 + 0.7, T_RISE1):
        sfx(td, "ding", 0.45, 2.0)
    sfx(T_RISE1 + 0.1, "squawk", 0.35, 1.6)
    sfx(T_FEATH + 0.2, "flutter", 0.3, 1.6)
    sfx(T_FLAND, "tink", 0.3, 2.0)
    sfx(T_SIGH, "sigh", 0.9, 1.0)
    sfx(T_SIGH + 0.35, "laugh", 0.4, 1.8)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events", T_NOUT, T_KFLY, T_KBTN, T_NSQ, T_HEAP)
