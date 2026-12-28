"""Grumpo & Nibbo — Episode 87: 1 boat, only 1 oar (lake, 60 fps).

1 thing, 2 people: a single oar in a rowboat in the middle of a lake. Structure M (loop: every time Grumpo rows,
the boat just spins in a circle and comes back to the same spot; each loop changes one detail).
Ending: Grumpo wins (he uses Nibbo as the second oar and rows straight to the dock).
  0. Tug-of-war on the oar. Grumpo yanks it, Nibbo tumbles into the bow.
  1. Grumpo rows on one side: the boat spins 360 degrees in place. Dizzy Grumpo, giggling Nibbo.
  2. Angry Grumpo rows like crazy: whirlpool, 3 fast spins. The oar flies out of his hands, Nibbo catches it.
  3. Nibbo switches sides every stroke (over his head): the boat goes straight toward the shore.
  4. Grumpo snatches the oar back, Nibbo crosses his arms ("go on, spin again"). Grumpo pauses... lightbulb.
  5. He grabs Nibbo by the head: oar on one side, Nibbo dunked on the other side. The boat zooms to the dock.
  6. Bump: Nibbo flies into the bow. Grumpo hops onto the dock and racks the oar next to a rack FULL of oars.
     Soaked Nibbo spits out water and a little fish. Grumpo winks.
Hook: "Can they row home" / "WITH 1 OAR?"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, hills, cloud, sun, ground_strip, tree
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






# ================================================================ EPISODE 87
rnd = random.Random(87)

WL = 1600.0            # water line (z = 0)
RIM_H = 75.0           # rim height above the water
RIMY = WL - RIM_H
KEEL = WL + 70.0
KZ = 0.22              # depth -> screen y (far = higher)
BL, BW = 300.0, 96.0   # boat half length / half width
BX0 = 540.0
GU, NU = -150.0, 185.0 # seats along the boat axis (stern / bow)
SIDE = 132.0           # lateral offset of the blade from the boat axis
DECK = WL - 52.0       # dock deck top
NPULL = 0.62           # fraction of a stroke spent pulling (blade in the water)

# ---- timeline
T_YANK = 1.25
T_NLAND = 1.62
T_PLANT = 1.7
S1 = [1.95, 2.5, 3.05, 3.6]                 # slow strokes (spin 1)
S1D = 0.55
T_SP1A, T_SP1B = 2.1, 4.35
T_MAD = 4.8
S2 = [5.15, 5.4, 5.65, 5.9, 6.15]           # frantic strokes (spin 2)
S2D = 0.25
T_SP2A, T_SP2B = 5.2, 7.65
T_SLIP = 7.62                               # the oar flies out of Grumpo's hands
T_NHOP = 7.9
T_NGRAB = 8.2
T_NSEAT = 8.42
SN = [(8.5, -1), (9.25, 1), (10.0, -1), (10.75, 1)]   # Nibbo strokes: start, side (-1 = front, +1 = back)
SND = 0.5                                   # pull time; then 0.25 s swap over his head
SNADV = 110.0                               # boat advance per Nibbo stroke
T_NOTICE = 10.15
T_SNATCH = 11.3
T_RAISE = 11.65
T_IDEA = 12.25
T_LOOK = 12.55
T_GRAB = 12.95
SD = [13.5, 14.3, 15.0, 15.6]               # double strokes (oar + Nibbo)
SDD = [0.8, 0.7, 0.6, 0.55]
T_DASH0, T_HIT = 13.6, 16.7
DASH = 1000.0
T_NLAND2 = 17.2
T_GHOP, T_GLAND = 17.5, 18.15
T_RACK = 18.55
T_NUP = 18.55
T_SPIT = 19.15
T_FISHW = 19.65
T_WINK = 20.25
DUR = 21.3

X_END = BX0 + 4 * SNADV + DASH
X_DOCK = X_END + BL + 6            # front edge of the dock deck
G_DOCK_X = X_DOCK + 135


def kv(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(a, b, eio(seg(t, t0, t1)))
    return keys[-1][1]


# ---------------------------------------------------------------- boat motion
def theta(t):
    """boat heading in degrees (0 = bow to the right)."""
    th = 360 * eio(seg(t, T_SP1A, T_SP1B))
    p = seg(t, T_SP2A, T_SP2B)
    # accelerate hard, then a long coast to a stop
    q = 0.4 * eio(p) + 0.6 * (1 - (1 - p) ** 2.4) * cl(p * 8)
    th += 1080 * q
    # Nibbo's alternating strokes wiggle the bow
    for (t0, sd) in SN:
        pp = seg(t, t0, t0 + SND)
        if 0 < pp < 1:
            th += -sd * 9 * math.sin(math.pi * pp)
    # double rowing: tiny wobble
    if T_DASH0 <= t < T_HIT:
        th += 1.5 * math.sin(t * 9)
    if T_HIT <= t < T_HIT + 0.6:
        th += 4 * math.sin((t - T_HIT) * 30) * (1 - seg(t, T_HIT, T_HIT + 0.6))
    return th


def omega(t):
    return (theta(t + 0.01) - theta(t - 0.01)) / 0.02


def boat_x(t):
    x = BX0
    for (t0, sd) in SN:
        x += SNADV * eio(seg(t, t0 + 0.05, t0 + SND + 0.15))
    if t >= T_DASH0:
        p = seg(t, T_DASH0, T_HIT)
        x += DASH * (p ** 1.55)
    if t >= T_HIT:
        k = t - T_HIT
        x -= 22 * math.sin(min(k, 0.5) / 0.5 * math.pi) * (1 if k < 0.5 else 0)
    return x


def bob(t):
    b = 4 * math.sin(t * 2.3)
    p = seg(t, T_SP2A, T_SP2B)
    if 0 < p < 1:
        b += 26 * math.sin(math.pi * p) ** 1.5           # sinks into the whirlpool
    if T_NLAND2 <= t < T_NLAND2 + 0.4:
        b += 12 * math.sin(math.pi * seg(t, T_NLAND2, T_NLAND2 + 0.4))
    if T_GHOP <= t < T_GHOP + 0.3:
        b += 16 * math.sin(math.pi * seg(t, T_GHOP, T_GHOP + 0.3))
    if t < T_YANK:
        b += 3 * math.sin(t * 17)
    return b


class Boat:
    def __init__(self, t):
        self.t = t
        self.th = theta(t)
        a = math.radians(self.th)
        self.c, self.s = math.cos(a), math.sin(a)
        self.x = boat_x(t)
        self.b = bob(t)

    def P(self, u, v, y):
        """boat-local (u along the axis, v sideways (- = toward the viewer), y = world height at z=0)."""
        X = self.x + u * self.c - v * self.s
        Z = u * self.s + v * self.c
        return X, y - Z * KZ, Z

    def rim(self):
        pts = []
        for k in range(56):
            ph = 2 * math.pi * k / 56
            c, s = math.cos(ph), math.sin(ph)
            u = BL * c if c >= 0 else -BL * (-c) ** 0.5
            v = BW * s * (1 - 0.55 * max(0.0, c) ** 2.4)
            pts.append((u, v))
        return pts


def lower_chain(pts):
    n = len(pts)
    iL = min(range(n), key=lambda i: pts[i][0])
    iR = max(range(n), key=lambda i: pts[i][0])
    a, i = [], iL
    while True:
        a.append(pts[i])
        if i == iR:
            break
        i = (i + 1) % n
    b, i = [], iR
    while True:
        b.append(pts[i])
        if i == iL:
            break
        i = (i + 1) % n
    b = b[::-1]
    ma = sum(p[1] for p in a) / len(a)
    mb = sum(p[1] for p in b) / len(b)
    return a if ma > mb else b


def ptsd(pts):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def boat_geom(B):
    R = B.rim()
    rim = [B.P(u, v, RIMY + B.b)[:2] for u, v in R]
    bot = [B.P(u * 0.84, v * 0.58, KEEL + B.b)[:2] for u, v in R]
    lr = lower_chain(rim)
    lb = lower_chain(bot)
    return rim, bot, lr, lb


def boat_back(B, geo):
    rim, bot, lr, lb = geo
    cx = sum(p[0] for p in rim) / len(rim)
    cy = sum(p[1] for p in rim) / len(rim)
    floor = [(cx + (x - cx) * 0.8, cy + (y - cy) * 0.7 + 14) for x, y in rim]
    o = [f'<polygon points="{ptsd(rim)}" fill="#a8663a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>',
         f'<polygon points="{ptsd(floor)}" fill="#8a4c2c"/>']
    # floor planks
    for k in (-0.5, 0.0, 0.5):
        a = B.P(-BL * 0.72, k * BW * 0.7, RIMY + B.b + 22)
        b = B.P(BL * 0.62, k * BW * 0.55, RIMY + B.b + 22)
        o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#76401f" stroke-width="4" opacity="0.7"/>')
    # middle bench (thwart)
    a = B.P(0, -BW * 0.93, RIMY + B.b + 6)
    b = B.P(0, BW * 0.93, RIMY + B.b + 6)
    o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{OL}" stroke-width="30" stroke-linecap="round"/>'
             f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#d99a5c" stroke-width="20" stroke-linecap="round"/>')
    # gunwale highlight
    o.append(f'<polygon points="{ptsd(rim)}" fill="none" stroke="#e8a06a" stroke-width="4" stroke-linejoin="round" opacity="0.8"/>')
    return "".join(o)


def boat_front(B, geo):
    rim, bot, lr, lb = geo
    wall = lr + lb[::-1]
    o = [f'<polygon points="{ptsd(wall)}" fill="#e0582f" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>']
    # lower darker shade band
    shade = [(x, y + 0.55 * (yb - y)) for (x, y), (xb, yb) in zip(lr, _resample(lb, len(lr)))]
    o.append(f'<polygon points="{ptsd(shade + _resample(lb, len(lr))[::-1])}" fill="#b8401f"/>')
    # white stripe under the rim
    stripe = [(x, y + 0.2 * (yb - y)) for (x, y), (xb, yb) in zip(lr, _resample(lb, len(lr)))]
    o.append(f'<polyline points="{ptsd(stripe[1:-1])}" fill="none" stroke="#fff4e0" stroke-width="11" stroke-linecap="round"/>')
    o.append(f'<polyline points="{ptsd(lr)}" fill="none" stroke="{OL}" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<polyline points="{ptsd(lr[1:-1])}" fill="none" stroke="#f08a5a" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
    o.append(f'<polygon points="{ptsd(wall)}" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    return "".join(o)


def _resample(chain, n):
    if len(chain) == n:
        return chain
    out = []
    for i in range(n):
        f = i * (len(chain) - 1) / (n - 1)
        k = int(f)
        k2 = min(k + 1, len(chain) - 1)
        q = f - k
        out.append((lerp(chain[k][0], chain[k2][0], q), lerp(chain[k][1], chain[k2][1], q)))
    return out


def inboat_clip(ctx, geo):
    """clip that hides everything below the rim's front edge (bodies sit inside the boat)."""
    lr = geo[2]
    pts = [(-6000, -6000), (-6000, lr[0][1])] + lr + [(9000, lr[-1][1]), (9000, -6000)]
    cid = ctx.uid("ib")
    ctx.defs.append(f'<clipPath id="{cid}"><polygon points="{ptsd(pts)}"/></clipPath>')
    return cid


# ---------------------------------------------------------------- oar
def stroke_off(p):
    """(du, depth) of the blade for a stroke phase p (0..1): pull back under water, recover above."""
    if p < NPULL:
        q = p / NPULL
        du = lerp(95, -95, eio(q))
        dep = 46 * math.sin(math.pi * cl(q * 1.15))
        return du, WL + 6 + dep
    q = (p - NPULL) / (1 - NPULL)
    du = lerp(-95, 95, eio(q))
    return du, WL - 30 - 60 * math.sin(math.pi * q)


def in_strokes(t, starts, d):
    for t0 in starts:
        if t0 <= t < t0 + d:
            return (t - t0) / d
    return None


def g_center(B, t):
    return B.P(GU, 0, RIMY + B.b - 0.56 * GR)


def n_seat(B, t):
    return B.P(NU, 0, RIMY + B.b - 0.56 * NR)


def oar_state(t, B):
    """returns dict: A (grip top), Bl (blade centre), Zb (blade depth), holder, side."""
    gx, gy, gz = g_center(B, t)
    nx, ny, nz = n_seat(B, t)
    if t < T_YANK:
        tug = 22 * math.sin(t * 7.5) * seg(t, 0, 0.3)
        A = (gx + 100 + tug, gy + 18)
        Bp = (nx - 40 + tug, ny + 6)
        return dict(A=A, Bl=Bp, Zb=0, holder="both", side=0, flat=True)
    if t < T_PLANT:
        p = eout(seg(t, T_YANK, T_YANK + 0.3))
        A = (lerp(gx + 100, gx + 40, p), lerp(gy + 18, gy - 40, p))
        Bp = (lerp(nx - 40, gx + 230, p), lerp(ny + 6, gy - 200, p))
        return dict(A=A, Bl=Bp, Zb=-50, holder="g", side=-1)
    if t < T_SLIP:
        # rowing on the front side
        p = in_strokes(t, S1, S1D)
        if p is None:
            p = in_strokes(t, S2, S2D)
        if p is not None:
            du, yb = stroke_off(p)
        elif t < S1[0]:
            q = eio(seg(t, T_PLANT, S1[0]))
            du, yb = 95, lerp(RIMY - 150, WL + 6, q)
        elif t < T_MAD:
            du, yb = -60, WL + 20       # limp, dragging
        elif t < S2[0]:
            q = eio(seg(t, T_MAD, S2[0]))
            du, yb = lerp(-60, 95, q), lerp(WL + 20, WL - 40, q)
        else:
            du, yb = -95 + 20 * math.sin(t * 20), WL + 30
        X, Y, Z = B.P(GU + du, -SIDE, yb)
        A = (gx + 60, gy - 40)
        return dict(A=A, Bl=(X, Y), Zb=Z, holder="g", side=-1)
    if t < T_NSEAT:
        # flung up, spinning, caught by Nibbo
        p = seg(t, T_SLIP, T_NGRAB)
        cx = lerp(gx + 60, nx - 10, p)
        cy = lerp(gy - 60, ny - 190, eout(p)) if p < 1 else ny - 190
        if t >= T_NGRAB:
            q = eio(seg(t, T_NGRAB, T_NSEAT))
            cy = lerp(ny - 190, ny - 120, q)
            ang = lerp(-60, -100, q)
        else:
            ang = -60 + 900 * (1 - p) * 0 + 720 * p
        L = 165
        a = math.radians(ang)
        A = (cx - L * math.cos(a), cy - L * math.sin(a))
        Bp = (cx + L * math.cos(a), cy + L * math.sin(a))
        return dict(A=A, Bl=Bp, Zb=-10, holder="n" if t >= T_NGRAB else None, side=0)
    if t < T_SNATCH:
        # Nibbo alternating sides
        for i, (t0, sd) in enumerate(SN):
            nxt = SN[i + 1][0] if i + 1 < len(SN) else T_SNATCH
            if t < t0:
                # before the first stroke: lower blade into the front water
                q = eio(seg(t, T_NSEAT, t0))
                X, Y, Z = B.P(NU + 95, -SIDE, lerp(RIMY - 140, WL + 6, q))
                return dict(A=(nx + 30, ny - 60), Bl=(X, Y), Zb=Z, holder="n", side=-1)
            if t < t0 + SND:
                p = (t - t0) / SND * NPULL
                du, yb = stroke_off(p)
                X, Y, Z = B.P(NU + du, sd * SIDE, yb)
                return dict(A=(nx + 20 * -sd, ny - 60), Bl=(X, Y), Zb=Z, holder="n", side=sd)
            if t < nxt:
                # swap over his head to the other side (or hold, after the last one)
                q = eio(seg(t, t0 + SND, min(nxt, t0 + SND + 0.25)))
                nsd = -sd
                if i + 1 >= len(SN):
                    nsd = sd
                    q = 0
                u0, v0, y0 = NU - 95, sd * SIDE, WL + 6
                u1, v1, y1 = NU + 95, nsd * SIDE, WL + 6
                um, vm, ym = NU, 0, RIMY - 290
                if q < 0.5:
                    r = eio(q * 2)
                    u, v, y = lerp(u0, um, r), lerp(v0, vm, r), lerp(y0, ym, r)
                else:
                    r = eio((q - 0.5) * 2)
                    u, v, y = lerp(um, u1, r), lerp(vm, v1, r), lerp(ym, y1, r)
                X, Y, Z = B.P(u, v, y)
                return dict(A=(nx, ny - 70), Bl=(X, Y), Zb=Z, holder="n", side=nsd)
    if t < T_GRAB:
        # Grumpo snatches it, raises it over the front side ... and pauses
        p = eio(seg(t, T_SNATCH, T_RAISE))
        X0, Y0, Z0 = B.P(NU - 95, SIDE, WL + 6)
        X1, Y1, Z1 = B.P(GU + 95, -SIDE, WL - 30)
        X, Y = lerp(X0, X1, p), lerp(Y0, Y1, p) - 120 * math.sin(math.pi * p)
        if t > T_RAISE:
            Y = Y1 + 4 * math.sin(t * 6)
        return dict(A=(gx + 60, gy - 50), Bl=(X, Y), Zb=-60, holder="g", side=-1)
    if t < T_HIT:
        # double rowing: oar on the BACK side
        p = in_strokes(t, SD, 0) if False else None
        for t0, d in zip(SD, SDD):
            if t0 <= t < t0 + d:
                p = (t - t0) / d
        if p is not None:
            du, yb = stroke_off(p)
        elif t < SD[0]:
            q = eio(seg(t, T_GRAB, SD[0]))
            du, yb = 95, lerp(WL - 30, WL + 6, q)
        else:
            du, yb = -40, WL - 10
        X, Y, Z = B.P(GU + du, SIDE, yb)
        return dict(A=(gx + 30, gy - 70), Bl=(X, Y), Zb=Z, holder="g", side=1)
    # after the bump: Grumpo carries it to the dock, then leans it in the rack
    g = g_state(t, B)
    if t < T_RACK:
        A = (g["x"] + 70, g["y"] - 60)
        Bp = (g["x"] + 130, g["y"] + 160)
        if t < T_GHOP:
            Bp = (g["x"] + 160, g["y"] - 230)
            A = (g["x"] + 70, g["y"] - 40)
        return dict(A=A, Bl=Bp, Zb=-80, holder="g", side=0)
    q = eio(seg(t, T_RACK, T_RACK + 0.35))
    A = (lerp(g["x"] + 70, RACK_X + 8 * 46 - 10, q), lerp(g["y"] - 60, DECK - 300, q))
    Bp = (lerp(g["x"] + 130, RACK_X + 8 * 46 - 10, q), lerp(g["y"] + 160, DECK - 40, q))
    return dict(A=A, Bl=Bp, Zb=-80, holder="g" if t < T_RACK + 0.35 else None, side=0)


def oar_svg(o):
    A, Bp = o["A"], o["Bl"]
    dx, dy = Bp[0] - A[0], Bp[1] - A[1]
    L = math.hypot(dx, dy) + 1e-6
    ux, uy = dx / L, dy / L
    ang = math.degrees(math.atan2(dy, dx))
    ext = 60.0                   # blade reaches a bit past the blade centre
    tip = (Bp[0] + ux * ext, Bp[1] + uy * ext)
    neck = (Bp[0] - ux * 70, Bp[1] - uy * 70)
    s = (f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{neck[0]:.1f}" y2="{neck[1]:.1f}" stroke="{OL}" stroke-width="26" stroke-linecap="round"/>'
         f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{neck[0]:.1f}" y2="{neck[1]:.1f}" stroke="#e9c48c" stroke-width="15" stroke-linecap="round"/>'
         f'<line x1="{A[0]+uy*2:.1f}" y1="{A[1]-ux*2:.1f}" x2="{neck[0]+uy*2:.1f}" y2="{neck[1]-ux*2:.1f}" stroke="#fff2d6" stroke-width="3" stroke-linecap="round" opacity="0.8"/>'
         f'<g transform="translate({(Bp[0]+tip[0])/2 - ux*20:.1f} {(Bp[1]+tip[1])/2 - uy*20:.1f}) rotate({ang:.1f}) scale(1.35)">'
         '<path d="M-78 -8 Q -50 -26 0 -26 Q 52 -26 58 0 Q 52 26 0 26 Q -50 26 -78 8Z" fill="#e0582f" stroke="#221c2e" stroke-width="6" stroke-linejoin="round"/>'
         '<path d="M-20 -14 h52" stroke="#fff4e0" stroke-width="7" stroke-linecap="round"/></g>'
         f'<rect x="{A[0]-13:.1f}" y="{A[1]-13:.1f}" width="26" height="26" rx="9" fill="#b07a45" stroke="{OL}" stroke-width="5" transform="rotate({ang:.1f} {A[0]:.1f} {A[1]:.1f})"/>')
    return s


def on_shaft(o, f):
    A, Bp = o["A"], o["Bl"]
    return (lerp(A[0], Bp[0], f), lerp(A[1], Bp[1], f))


# ---------------------------------------------------------------- characters
def lean(t):
    return cl(-omega(t) * 0.022, -24, 24)


def g_state(t, B):
    gx, gy, gz = g_center(B, t)
    st = dict(x=gx, y=gy, z=gz, rot=lean(t), sx=1.0, sy=1.0, face="smug", look=(0, 0), hands=[], inboat=True, tint=0.0)
    if t < T_YANK:
        st["x"] -= 10 * math.sin(t * 7.5) * seg(t, 0, 0.3)
        st["rot"] = -6 + 5 * math.sin(t * 7.5)
        st["face"] = "push"
    elif t < T_YANK + 0.35:
        p = seg(t, T_YANK, T_YANK + 0.35)
        st["rot"] = -14 * math.sin(math.pi * p)
        st["sx"], st["sy"] = squash(t, T_YANK, 0.3, 0.12)
        st["face"] = "smug"
    elif t < S1[0] + 0.4:
        st["face"] = "smug"
    elif t < 3.1:
        st["face"] = "track"
        st["look"] = (math.sin(t * 6), -0.3)
    elif t < T_SP1B:
        st["face"] = "yelp"
    elif t < T_MAD:
        st["face"] = "dizzy"
        st["rot"] = 7 * math.sin(t * 8)
    elif t < S2[0]:
        st["face"] = "glare"
        st["sx"], st["sy"] = 1.04, 0.97
    elif t < 6.4:
        st["face"] = "push"
    elif t < T_SP2B:
        st["face"] = "brace"
    elif t < 9.7:
        st["face"] = "dizzy"
        st["tint"] = 0.55 * seg(t, T_SP2B - 0.2, T_SP2B + 0.2) * (1 - seg(t, 9.2, 9.7))
        st["rot"] = 9 * math.sin(t * 5) * (1 - seg(t, 9.0, 9.7))
        st["sy"] = 0.96
    elif t < T_NOTICE:
        st["face"] = "dazed"
    elif t < 10.85:
        st["face"] = "track"
        st["look"] = (1.0, -0.2)
    elif t < T_SNATCH:
        st["face"] = "glare"
    elif t < T_IDEA:
        st["face"] = "smug"
    elif t < T_LOOK:
        st["face"] = "susp"
        st["look"] = (0.6, -0.6)
    elif t < T_GRAB + 0.3:
        st["face"] = "grin"
    elif t < T_HIT:
        st["face"] = "grin" if int(t * 3) % 3 else "push"
        st["rot"] = 4 * math.sin(t * 9) - 6
    if T_GRAB <= t < T_HIT + 0.3:
        st["y"] -= 55 * eio(seg(t, T_GRAB, T_GRAB + 0.4)) * (1 - eio(seg(t, T_HIT, T_HIT + 0.3)))
    if T_HIT <= t < T_GHOP:
        st["face"] = "dazed"
        st["rot"] = -10 * (1 - seg(t, T_HIT, T_HIT + 0.4))
    if t >= T_GHOP:
        p = seg(t, T_GHOP, T_GLAND)
        x0, y0 = g_center(Boat(T_GHOP), T_GHOP)[:2]
        x1, y1 = G_DOCK_X, DECK - GR
        st["x"] = lerp(x0, x1, eio(p))
        st["y"] = lerp(y0, y1, p) - 4 * 230 * p * (1 - p)
        st["inboat"] = p < 0.25
        st["rot"] = 10 * math.sin(math.pi * p)
        st["face"] = "smug"
        if t >= T_GLAND:
            st["sx"], st["sy"] = squash(t, T_GLAND, 0.3, 0.2)
            st["rot"] = 0
            st["inboat"] = False
        if t >= T_SPIT - 0.1 and t < T_FISHW + 0.4:
            st["face"] = "laugh"
        elif t >= T_WINK:
            st["face"] = "oneeye"
            st["look"] = (-0.6, 0.2)
    return st


def n_state(t, B):
    nx, ny, nz = n_seat(B, t)
    st = dict(x=nx, y=ny, z=nz, rot=lean(t) * 1.2, sx=1.0, sy=1.0, face="happy", look=(0, 0), hands=[], inboat=True)
    if t < T_YANK:
        st["x"] += 8 * math.sin(t * 7.5) * seg(t, 0, 0.3)
        st["rot"] = 8 + 5 * math.sin(t * 7.5)
        st["face"] = "angry"
    elif t < T_NLAND:
        p = seg(t, T_YANK, T_NLAND)
        st["x"] = nx + 70 * p
        st["y"] = ny - 120 * 4 * p * (1 - p)
        st["rot"] = 160 * p
        st["face"] = "gape"
    elif t < 2.25:
        st["sx"], st["sy"] = squash(t, T_NLAND, 0.3, 0.25)
        st["x"] = nx + 70 * (1 - eio(seg(t, T_NLAND + 0.2, 2.25)))
        st["rot"] = 160 * (1 - eio(seg(t, T_NLAND, 2.15))) if t > T_NLAND else 160
        st["face"] = "dizzy"
    elif t < T_SP1B + 0.1:
        st["face"] = "giggle" if t < 3.0 else "laugh"
    elif t < S2[0]:
        st["face"] = "laugh"
        st["sy"] = 1 + 0.05 * math.sin(t * 30)
    elif t < T_SP2B:
        st["face"] = "squeezed"
    elif t < T_NHOP:
        st["face"] = "spinny"
    elif t < T_NSEAT:
        p = seg(t, T_NHOP, T_NSEAT)
        st["y"] = ny - 4 * 150 * p * (1 - p)
        st["face"] = "reach"
        st["look"] = (-0.3, -1)
        st["sx"], st["sy"] = (0.92, 1.1) if p < 0.5 else (1, 1)
    elif t < T_SNATCH:
        st["face"] = "happy" if t < 9.6 else "sly"
        # little bounce with each stroke
        for (t0, sd) in SN:
            if t0 <= t < t0 + SND:
                st["rot"] = -sd * 6 * math.sin(math.pi * (t - t0) / SND)
    elif t < T_RAISE:
        st["face"] = "angry"
    elif t < T_LOOK:
        st["face"] = "sly"
    elif t < T_GRAB:
        st["face"] = "wow"
        st["look"] = (-1, 0)
    if T_GRAB <= t < T_HIT + 0.02:
        # Nibbo is the second oar (front side)
        p = None
        for t0, d in zip(SD, SDD):
            if t0 <= t < t0 + d:
                p = (t - t0) / d
        if p is not None:
            du, yb = stroke_off(p)
            du = 40 + du * 1.15
            yb = yb + 40 if p < NPULL else WL - 40 - 50 * math.sin(math.pi * (p - NPULL) / (1 - NPULL))
        elif t < SD[0]:
            q = eio(seg(t, T_GRAB, SD[0]))
            du, yb = lerp(NU - GU, 95, q), lerp(ny, WL - 150, q)
            if q < 0.01:
                yb = ny
        else:
            du, yb = -70, WL - 60
        if t < SD[0]:
            q = eio(seg(t, T_GRAB, SD[0]))
            X0, Y0 = nx, ny
            X1, Y1, Z1 = B.P(GU + 95, -SIDE - 30, WL - 150)
            st["x"], st["y"] = lerp(X0, X1, q), lerp(Y0, Y1, q) - 140 * math.sin(math.pi * q)
            st["z"] = lerp(nz, Z1, q)
        else:
            X, Y, Z = B.P(GU + du, -SIDE - 30, yb)
            st["x"], st["y"], st["z"] = X, Y, Z
        st["inboat"] = t < T_GRAB + 0.12
        under = st["y"] > WL + 10
        st["face"] = "frozen" if under else ("gape" if t < SD[0] else "wet")
        st["cheek"] = 1.0
        st["rot"] = -20 * math.sin(t * 7) if not under else 15
        st["sx"], st["sy"] = (1.08, 0.92) if under else (1, 1)
    if t >= T_HIT:
        # flung forward into the bow when the boat hits the dock
        x0, y0 = B.P(GU - 70, -SIDE - 30, WL - 60)[:2]
        x1, y1 = n_seat(B, t)[:2]
        x1 += 30
        p = seg(t, T_HIT, T_NLAND2)
        st["x"] = lerp(x0, x1, eio(p))
        st["y"] = lerp(y0, y1 + 30, p) - 4 * 260 * p * (1 - p)
        st["rot"] = 360 * eio(p)
        st["face"] = "gape"
        st["inboat"] = p > 0.7
        if t >= T_NLAND2:
            st["x"], st["y"] = x1, y1 + 30
            st["rot"] = 0
            st["sx"], st["sy"] = squash(t, T_NLAND2, 0.35, 0.3)
            st["face"] = "dizzy"
            st["inboat"] = True
            if t >= T_NUP:
                q = eio(seg(t, T_NUP, T_NUP + 0.3))
                st["y"] = y1 + 30 - 30 * q
                st["face"] = "wet"
            if T_SPIT <= t < T_FISHW:
                st["face"] = "gape"
                st["rot"] = 14
                st["sx"], st["sy"] = 1.06, 0.95
            elif t >= T_FISHW:
                st["face"] = "sulk" if t < T_WINK - 0.2 else "wet"
    return st


def g_hands(t, g, o):
    if t < T_YANK:
        return [on_shaft(o, 0.06), on_shaft(o, 0.32)]
    if t < T_SLIP:
        return [on_shaft(o, 0.0), on_shaft(o, 0.4)]
    if t < T_SNATCH:
        if t < T_SNATCH - 0.25:
            return []
        q = eio(seg(t, T_SNATCH - 0.25, T_SNATCH))
        tgt = on_shaft(o, 0.3)
        return [(lerp(g["x"] + 100, tgt[0], q), lerp(g["y"] + 10, tgt[1], q))]
    if t < T_GRAB:
        return [on_shaft(o, 0.0), on_shaft(o, 0.4)]
    if t < T_HIT:
        return [on_shaft(o, 0.05)]
    if t < T_RACK + 0.35:
        return [on_shaft(o, 0.1)]
    return []


def n_hands(t, n, o):
    if t < T_YANK:
        return [on_shaft(o, 0.86), on_shaft(o, 0.7)]
    if T_NGRAB <= t < T_SNATCH:
        return [on_shaft(o, 0.05), on_shaft(o, 0.35)]
    if T_SNATCH <= t < T_SNATCH + 0.3:
        p = seg(t, T_SNATCH, T_SNATCH + 0.3)
        h = on_shaft(o, 0.3)
        return [(lerp(h[0], n["x"] - 60, p), lerp(h[1], n["y"] + 20, p))]
    if T_NHOP + 0.12 <= t < T_NGRAB:
        tg = ((o["A"][0] + o["Bl"][0]) / 2, (o["A"][1] + o["Bl"][1]) / 2)
        q = eout(seg(t, T_NHOP + 0.12, T_NGRAB))
        return [(lerp(n["x"] - 60, tg[0] - 30, q), lerp(n["y"] - 40, tg[1] + 10, q)),
                (lerp(n["x"] + 60, tg[0] + 30, q), lerp(n["y"] - 40, tg[1] + 10, q))]
    if T_RAISE <= t < T_LOOK:
        # arms crossed on the belly ("go on, spin again")
        return [(n["x"] - 30, n["y"] + 40), (n["x"] + 30, n["y"] + 36)]
    return []


def g_grab_hand(t, g, n):
    """Grumpo's hand on Nibbo's head during the double rowing."""
    if T_GRAB <= t < T_HIT:
        return (n["x"] + 10, n["y"] - NR + 12)
    return None


def draw_g(ctx, g, t):
    s = GS
    o = grumpo(ctx, g["x"], g["y"], s, "none", 0, "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    if g.get("tint", 0) > 0.01:
        o += (f'<g transform="translate({g["x"]:.1f} {g["y"]:.1f}) rotate({g["rot"]:.1f}) scale({s*g["sx"]:.3f} {s*g["sy"]:.3f})">'
              f'<circle r="126" fill="#7ad05a" opacity="{g["tint"]*0.55:.2f}"/></g>')
    o += g_face5(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    return o


def draw_n(ctx, n, t):
    return (nibbo(ctx, n["x"], n["y"], NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
            + n_face5(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"], n.get("cheek", 0.0)))


# ---------------------------------------------------------------- world
RACK_X = X_DOCK + 255
FISH = [(rnd.uniform(-200, 2600), rnd.uniform(1740, 1960), rnd.uniform(0.7, 1.15), rnd.choice((-1, 1)), rnd.choice(("#ff8a3a", "#ffb02a", "#ff6a7a"))) for _ in range(12)]
WEEDS = [(rnd.uniform(-500, 3400), rnd.uniform(0.7, 1.3), rnd.uniform(0, 6.28)) for _ in range(26)]
ROCKS = [(rnd.uniform(-500, 3400), rnd.uniform(26, 60)) for _ in range(16)]
SPARK = [(rnd.uniform(-600, 3600), rnd.uniform(WL - 95, WL - 8), rnd.uniform(0, 6.28)) for _ in range(40)]
BED = 2075.0


def para(cx, f):
    return f'<g transform="translate({cx*(1-f):.1f} 0)">'


def world_back(t, cx):
    o = [f'<rect x="-3000" y="-1000" width="9000" height="{WL+1000:.0f}" fill="url(#sky2)"/>']
    o.append(para(cx, 0.05) + sun(780, 820) + '</g>')
    o.append(para(cx, 0.12))
    for k, (x, y, s) in enumerate([(150, 760, 0.9), (720, 690, 0.7), (1250, 800, 1.0), (1800, 720, 0.8), (2400, 770, 0.9), (3000, 700, 0.75)]):
        o.append(cloud(x + 10 * math.sin(t * 0.3 + k), y, s))
    o.append('</g>')
    # far shore hills + forest
    o.append(para(cx, 0.3))
    g = WL - 112
    o.append(f'<path d="M-1200 {g-120} ' + " ".join(f"Q {x+170} {g-260-50*math.sin(x/230)} {x+340} {g-130-25*math.cos(x/150)}" for x in range(-1200, 4200, 340)) +
             f' V{g+30} H-1200Z" fill="#a8d9b4"/>')
    for k, x in enumerate(range(-1100, 4200, 150)):
        o.append(tree(x + 40 * math.sin(k * 1.7), g - 30 + 10 * math.cos(k), 0.75, far=True))
    o.append(f'<rect x="-1200" y="{g-330}" width="5600" height="300" fill="url(#haze)"/>')
    o.append(f'<path d="M-1200 {g-30} ' + " ".join(f"Q {x+200} {g-90} {x+400} {g-40}" for x in range(-1200, 4200, 400)) +
             f' V{g+20} H-1200Z" fill="#7cc06c"/>')
    o.append('</g>')
    # far water band (lake surface seen at a glance)
    o.append(f'<rect x="-3000" y="{WL-112}" width="9000" height="132" fill="#7fd0f4"/>')
    o.append(f'<rect x="-3000" y="{WL-112}" width="9000" height="10" fill="#b8ecff" opacity="0.8"/>')
    for (x, y, ph) in SPARK:
        a = 0.5 + 0.5 * math.sin(t * 3 + ph)
        o.append(f'<path d="M{x-14:.0f} {y:.0f} h28" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="{0.25+0.5*a:.2f}"/>')
    for k in range(5):
        y = WL - 80 + k * 18
        o.append(f'<path d="M-3000 {y} h9000" stroke="#a6e2fa" stroke-width="3" opacity="0.5" stroke-dasharray="60 90" stroke-dashoffset="{(t*20+k*37)%150:.0f}"/>')
    return "".join(o)


def fish_svg(x, y, s, d, col, t, k=0):
    w = 8 * math.sin(t * 9 + k)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s*d:.2f} {s:.2f})">'
            f'<path d="M-34 0 L-58 {-18+w:.1f} L-56 {18+w:.1f}Z" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="0" rx="40" ry="22" fill="{col}" stroke="{OL}" stroke-width="5"/>'
            '<path d="M-6 -20 q10 -12 22 -4" fill="none" stroke="#221c2e" stroke-width="4"/>'
            '<circle cx="20" cy="-5" r="6" fill="#fff" stroke="#221c2e" stroke-width="2.5"/><circle cx="22" cy="-5" r="3" fill="#221c2e"/>'
            '<path d="M-10 -8 q6 8 0 16" fill="none" stroke="#221c2e" stroke-width="3" opacity="0.6"/></g>')


def underwater(t):
    o = [f'<rect x="-3000" y="{WL}" width="9000" height="1200" fill="url(#lakeG)"/>']
    # light rays
    for k in range(9):
        x = -400 + k * 460
        o.append(f'<path d="M{x} {WL} l120 0 l-160 480 l-70 0Z" fill="#ffffff" opacity="{0.06+0.03*math.sin(t*1.3+k):.3f}"/>')
    # lake bed
    o.append(f'<path d="M-3000 {BED} ' + " ".join(f"Q {x+110} {BED-24-10*math.sin(x/90)} {x+220} {BED}" for x in range(-3000, 6000, 220)) +
             f' V{BED+600} H-3000Z" fill="#d9b67a" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="-3000" y="{BED+40}" width="9000" height="600" fill="#b8925a"/>')
    for k in range(70):
        x = -600 + k * 62 + 20 * math.sin(k * 2.1)
        o.append(f'<ellipse cx="{x:.0f}" cy="{BED+70+30*math.sin(k*1.3):.0f}" rx="9" ry="5" fill="#9a7444" opacity="0.7"/>')
    for (x, r) in ROCKS:
        o.append(f'<ellipse cx="{x:.0f}" cy="{BED+4:.0f}" rx="{r:.0f}" ry="{r*0.6:.0f}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{x-r*0.3:.0f}" cy="{BED-r*0.2:.0f}" rx="{r*0.35:.0f}" ry="{r*0.18:.0f}" fill="#c3c6d0"/>')
    for (x, s, ph) in WEEDS:
        h = 150 * s
        sw = 18 * math.sin(t * 1.6 + ph)
        o.append(f'<path d="M{x:.0f} {BED+6} q{sw:.1f} {-h*0.5:.0f} {sw*0.4:.1f} {-h:.0f}" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M{x:.0f} {BED+6} q{sw:.1f} {-h*0.5:.0f} {sw*0.4:.1f} {-h:.0f}" fill="none" stroke="#3f9a52" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M{x+18:.0f} {BED+6} q{-sw:.1f} {-h*0.35:.0f} {sw*0.2-6:.1f} {-h*0.7:.0f}" fill="none" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M{x+18:.0f} {BED+6} q{-sw:.1f} {-h*0.35:.0f} {sw*0.2-6:.1f} {-h*0.7:.0f}" fill="none" stroke="#5ab866" stroke-width="7" stroke-linecap="round"/>')
    # an old boot on the bottom
    bx = 1180
    o.append(f'<g transform="translate({bx} {BED-30}) rotate(-12)"><path d="M-40 -50 h40 v52 h46 q14 0 14 18 v8 h-100z" fill="#6a4a3a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M-40 22 h100" stroke="#3a2a20" stroke-width="8"/><path d="M-30 -36 h22 M-30 -22 h22" stroke="#e8d8b0" stroke-width="4"/></g>')
    # tyre
    o.append(f'<ellipse cx="2380" cy="{BED-10}" rx="70" ry="26" fill="none" stroke="{OL}" stroke-width="30"/><ellipse cx="2380" cy="{BED-10}" rx="70" ry="26" fill="none" stroke="#3a3a44" stroke-width="20"/>')
    for k, (x, y, s, d, col) in enumerate(FISH):
        xx = x + d * 40 * t
        o.append(fish_svg(xx, y + 10 * math.sin(t * 2 + k), s, d, col, t, k))
    # rising bubbles
    for k in range(14):
        x = -300 + k * 260 + 30 * math.sin(k)
        p = (t * 0.35 + k * 0.37) % 1
        y = BED - 40 - p * (BED - WL - 60)
        o.append(f'<circle cx="{x + 8*math.sin(p*12):.0f}" cy="{y:.0f}" r="{5+4*(k%3)}" fill="none" stroke="#d8f4ff" stroke-width="3" opacity="{0.7*(1-p):.2f}"/>')
    return "".join(o)


def dock_svg(t):
    x0 = X_DOCK
    o = []
    # shore (grass bank) at the far right
    sx = x0 + 760
    o.append(f'<path d="M{sx} {DECK+10} Q {sx+40} {WL+20} {sx+140} {BED} H{sx+2000} V{DECK-30} H{sx}Z" fill="url(#dirt2)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{sx-20}" y="{DECK-34}" width="2100" height="30" rx="8" fill="#7cc65c" stroke="{OL}" stroke-width="5"/>')
    o.append(tree(sx + 330, DECK - 30, 1.5))
    # posts
    for k, px in enumerate(range(int(x0 + 30), int(x0 + 800), 180)):
        o.append(f'<rect x="{px-16}" y="{DECK-20}" width="32" height="{BED-DECK+30:.0f}" fill="#8a5a3a" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{px-16}" y="{DECK-20}" width="10" height="{BED-DECK+30:.0f}" fill="#a8744a"/>'
                 f'<rect x="{px-17}" y="{WL+30}" width="34" height="30" fill="#5a7a4a" opacity="0.6"/>')
    # deck (top surface in light perspective + front edge)
    o.append(f'<path d="M{x0} {DECK} L{x0+40} {DECK-40} H{sx+40} L{sx} {DECK}Z" fill="#d9a46a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    for k in range(1, 4):
        y = DECK - 10 * k
        o.append(f'<path d="M{x0+10*k} {y} H{sx+10*k}" stroke="#b07a45" stroke-width="3"/>')
    o.append(f'<rect x="{x0}" y="{DECK}" width="{sx-x0}" height="28" fill="#b07a45" stroke="{OL}" stroke-width="6"/>')
    for k in range(int((sx - x0) / 60)):
        o.append(f'<path d="M{x0+30+k*60} {DECK+4} v20" stroke="#8a5a3a" stroke-width="3"/>')
    # rubber bumper on the front post
    o.append(f'<rect x="{x0-18}" y="{DECK+6}" width="26" height="70" rx="10" fill="#3a3a44" stroke="{OL}" stroke-width="5"/>')
    # oar rack full of oars (lots of them!)
    rx = RACK_X
    o.append(f'<rect x="{rx-30}" y="{DECK-330}" width="{8*46+40}" height="22" rx="6" fill="#a8744a" stroke="{OL}" stroke-width="5"/>')
    for k in range(8):
        x = rx + k * 46
        o.append(f'<line x1="{x}" y1="{DECK-360}" x2="{x}" y2="{DECK-120}" stroke="{OL}" stroke-width="18" stroke-linecap="round"/>'
                 f'<line x1="{x}" y1="{DECK-360}" x2="{x}" y2="{DECK-120}" stroke="#e9c48c" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M{x-17} {DECK-140} Q {x-19} {DECK-40} {x} {DECK-24} Q {x+19} {DECK-40} {x+17} {DECK-140}Z" fill="#e0582f" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{x-6} {DECK-110} v50" stroke="#fff4e0" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<rect x="{rx-30}" y="{DECK-180}" width="{8*46+40}" height="18" rx="6" fill="#a8744a" stroke="{OL}" stroke-width="5"/>')
    for x in (rx - 22, rx + 8 * 46 + 2):
        o.append(f'<rect x="{x}" y="{DECK-340}" width="16" height="320" fill="#8a5a3a" stroke="{OL}" stroke-width="5"/>')
    # sign on the rack: boat + 2 oars icon
    o.append(f'<g transform="translate({rx+150} {DECK-420})"><rect x="-80" y="-48" width="160" height="96" rx="16" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
             '<path d="M-48 10 h96 l-14 22 h-68z" fill="#e0582f" stroke="#221c2e" stroke-width="5" stroke-linejoin="round"/>'
             '<path d="M-50 -30 L-14 18 M50 -30 L14 18" stroke="#b07a45" stroke-width="8" stroke-linecap="round"/>'
             '<ellipse cx="-52" cy="-32" rx="10" ry="16" fill="#e0582f" stroke="#221c2e" stroke-width="4" transform="rotate(-36 -52 -32)"/>'
             '<ellipse cx="52" cy="-32" rx="10" ry="16" fill="#e0582f" stroke="#221c2e" stroke-width="4" transform="rotate(36 52 -32)"/></g>'
             f'<rect x="{rx+142}" y="{DECK-372}" width="16" height="40" fill="#8a5a3a" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def water_front(t, cx):
    x0, x1 = cx - 1200, cx + 1200
    pts = [f"{x:.0f},{WL+10+5*math.sin(x/55+t*3):.1f}" for x in range(int(x0), int(x1) + 40, 40)]
    path = f'M{x0:.0f} {WL+600} L' + " L".join(pts) + f' L{x1:.0f} {WL+600}Z'
    o = [f'<path d="{path}" fill="#2f8fd8" opacity="0.40"/>',
         f'<polyline points="{" ".join(pts)}" fill="none" stroke="#c8f0ff" stroke-width="6" opacity="0.85"/>']
    return "".join(o)


def ripple(x, y, p, r0=40, r1=200, w=5):
    if p <= 0 or p >= 1:
        return ""
    r = lerp(r0, r1, eout(p))
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*KZ*1.2:.1f}" fill="none" stroke="#ffffff" stroke-width="{w}" opacity="{0.8*(1-p):.2f}"/>'


def droplets(x, y, p, n=7, spread=120, h=150, seed=0, col="#dff6ff"):
    if p <= 0 or p >= 1:
        return ""
    r = random.Random(seed)
    o = []
    for k in range(n):
        vx = r.uniform(-1, 1) * spread
        vh = r.uniform(0.5, 1) * h
        xx = x + vx * p
        yy = y - 4 * vh * p * (1 - p) + 80 * p * p
        rr = r.uniform(7, 13) * (1 - 0.5 * p)
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{rr:.1f}" fill="{col}" stroke="#3a7ab0" stroke-width="3"/>')
    return "".join(o)


def whirl(t, B):
    """swirl marks on the surface during the spins (behind the boat)."""
    o = []
    for (a, b, k) in ((T_SP1A, T_SP1B, 0.5), (T_SP2A, T_SP2B + 0.4, 1.0)):
        p = seg(t, a, b)
        if 0 < p < 1:
            env = math.sin(math.pi * p)
            ang = math.radians(theta(t))
            for i in range(3):
                R = (230 + 120 * i) * (0.8 + 0.3 * env)
                st = ang + i * 2.1
                pts = []
                for j in range(14):
                    q = st + j * 0.22
                    rr = R * (1 - 0.02 * j)
                    pts.append(f"{B.x + rr*math.cos(q):.1f},{WL + 2 + B.b*0.3 - rr*math.sin(q)*KZ:.1f}")
                o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#ffffff" stroke-width="{6*k+2:.1f}" stroke-linecap="round" opacity="{0.75*env:.2f}"/>')
            if k > 0.9:
                o.append(f'<ellipse cx="{B.x:.1f}" cy="{WL+8:.1f}" rx="{420*env:.1f}" ry="{420*env*KZ:.1f}" fill="#1f5f9a" opacity="{0.35*env:.2f}"/>')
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


def spit_stream(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(9):
        q = cl(p * 1.6 - k * 0.07)
        if q <= 0 or q >= 1:
            continue
        xx = x - 40 - 260 * q
        yy = y - 220 * q + 300 * q * q
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{14-k*0.8:.1f}" fill="#bfe8ff" stroke="#3a7ab0" stroke-width="3" opacity="{1-q*0.5:.2f}"/>')
    return "".join(o)


def fish_jump(t, n):
    """a small fish shoots out of Nibbo's mouth, flops on the rim, and dives back."""
    if t < T_SPIT + 0.1 or t > T_FISHW + 0.6:
        return ""
    p = seg(t, T_SPIT + 0.1, T_FISHW)
    x0, y0 = n["x"] - 30, n["y"] + 10
    x1, y1 = n["x"] - 230, WL + 24
    if t < T_FISHW:
        x = lerp(x0, x1, p)
        y = lerp(y0, y1, p) - 4 * 230 * p * (1 - p)
        rot = -540 * p
        return f'<g transform="rotate({rot:.0f} {x:.1f} {y:.1f})">' + fish_svg(x, y, 0.75, -1, "#ff8a3a", t, 3) + '</g>'
    return ""


def heart(x, y, s=1.0, op=1.0, c="#ff4a6e"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}"><path d="M0 18 C -26 -2 -22 -24 -8 -24 C -2 -24 0 -18 0 -16 C 0 -18 2 -24 8 -24 C 22 -24 26 -2 0 18Z" '
            f'fill="{c}" stroke="{OL}" stroke-width="4"/></g>')


# ---------------------------------------------------------------- camera
CY = [(0.0, 1475), (1.3, 1475), (2.1, 1495), (4.35, 1485), (5.1, 1505), (7.7, 1495), (8.4, 1490), (11.2, 1480),
      (12.4, 1465), (13.4, 1495), (16.6, 1485), (17.4, 1465), (18.4, 1455), (DUR, 1465)]
CZ = [(0.0, 1.57), (1.3, 1.55), (2.1, 1.45), (4.35, 1.48), (4.9, 1.55), (5.2, 1.42), (7.6, 1.45), (8.4, 1.50), (11.2, 1.50),
      (12.4, 1.55), (13.1, 1.52), (13.6, 1.44), (16.6, 1.42), (17.4, 1.42), (18.4, 1.34), (DUR, 1.38)]
COFF = [(0.0, 10), (2.0, 10), (8.4, 30), (10.5, 90), (11.2, 40), (12.4, 30), (13.1, -20), (13.8, -40), (16.0, 0), (16.6, 80)]
SHAKES = [(T_YANK, 6, 0.2), (T_NLAND, 5, 0.25), (T_HIT, 16, 0.4), (T_NLAND2, 6, 0.25), (T_GLAND, 9, 0.3)]


def camera(t):
    bx = boat_x(t)
    if t < T_HIT:
        cx = bx + kv(t, COFF)
    else:
        cx0 = boat_x(T_HIT - 0.001) + kv(T_HIT - 0.001, COFF)
        cx = lerp(cx0, X_END + 385, eio(seg(t, T_HIT, T_GLAND + 0.5)))
    cy, z = kv(t, CY), kv(t, CZ)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    p = seg(t, T_SP2A, T_SP2B)
    if 0.1 < p < 0.85:
        amp = max(amp, 3.0)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


EXTRA_DEFS = ('<linearGradient id="lakeG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fc0ee"/><stop offset="0.5" stop-color="#3a90cf"/>'
              '<stop offset="1" stop-color="#25609e"/></linearGradient>'
              '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.65" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#1a1028" stop-opacity="0.28"/></radialGradient>')


# ---------------------------------------------------------------- frame
def char_body(ctx, who, st, t, clip=None):
    body = draw_g(ctx, st, t) if who == "g" else draw_n(ctx, st, t)
    if clip and st.get("inboat"):
        body = f'<g clip-path="url(#{clip})">{body}</g>'
    return body


def char_full(ctx, who, st, hands, t, clip=None):
    if who == "g":
        return (arms_only(st["x"], st["y"], GR * min(st["sx"], st["sy"]), hands, INK, 12) + char_body(ctx, "g", st, t, clip)
                + hands_only(hands, GFILL, 16))
    return (arms_only(st["x"], st["y"], NR * min(st["sx"], st["sy"]), hands, NS, 9) + char_body(ctx, "n", st, t, clip)
            + hands_only(hands, NB, 13))


def frame(t):
    ctx = Ctx()
    B = Boat(t)
    cxx, cyy, z = camera(t)
    g = g_state(t, B)
    n = n_state(t, B)
    o = oar_state(t, B)
    gh = g_hands(t, g, o)
    nh = n_hands(t, n, o)
    grab = g_grab_hand(t, g, n)
    geo = boat_geom(B)
    clip = inboat_clip(ctx, geo)

    L = [world_back(t, cxx), underwater(t), dock_svg(t)]
    L.append(whirl(t, B))
    # stroke ripples (behind the boat on the surface)
    for starts, d, who in ((S1, S1D, "g"), (S2, S2D, "g")):
        for t0 in starts:
            pr = seg(t, t0, t0 + 1.0)
            if 0 < pr < 1:
                bb = Boat(t0)
                X, Y, Z = bb.P(GU + 95, -SIDE, WL)
                L.append(ripple(X, Y + 6, pr))
    L.append(boat_back(B, geo))

    # who is in the boat and how deep (draw far first)
    items = []
    oar_front = o["Zb"] < -20
    oar_item = oar_svg(o)
    gi = ("g", g, gh + ([grab] if grab else []))
    ni = ("n", n, nh)
    chars = sorted([gi, ni], key=lambda c: -c[1]["z"])
    nib_paddle = T_GRAB + 0.12 <= t < T_HIT          # Nibbo outside the boat, in front
    nib_fly = T_HIT <= t < T_NLAND2
    g_out = t >= T_GHOP + 0.15
    for who, st, hs in chars:
        if who == "n" and (nib_paddle or nib_fly):
            continue
        if who == "g" and g_out:
            continue
        if who == "g" and grab:
            # arm toward Nibbo is drawn later (with Nibbo) so it is in front of the hull
            L.append(char_full(ctx, "g", st, gh, t, clip))
        else:
            L.append(char_full(ctx, who, st, hs, t, clip))
    if g_out:
        oar_front = None
    if oar_front is False:
        L.append(oar_item)
        # holder's hands back on top of the shaft
        if o["holder"] == "g" and not g_out:
            L.append(hands_only(gh, GFILL, 16))
        elif o["holder"] == "n":
            L.append(hands_only(nh, NB, 13))
    L.append(boat_front(B, geo))
    if oar_front:
        L.append(oar_item)
        if o["holder"] == "g":
            L.append(hands_only(gh, GFILL, 16))
        elif o["holder"] == "n":
            L.append(hands_only(nh, NB, 13))
    if t < T_YANK:
        L.append(hands_only(gh, GFILL, 16) + hands_only(nh, NB, 13))
    if nib_paddle:
        L.append(arm(g["x"] - 60, g["y"] + 20, grab[0], grab[1], INK, 12, 30))
        L.append(draw_n(ctx, n, t))
        L.append(hand(grab[0], grab[1], GFILL, 16))
    if nib_fly:
        L.append(draw_n(ctx, n, t))
    L.append(water_front(t, cxx))
    if g_out:
        if o["holder"] is None:
            L.append(oar_item)
        L.append(shadow(g["x"], DECK - 22, 120 * cl(1 - (DECK - GR - g["y"]) / 400), 1.0))
        L.append(char_full(ctx, "g", g, gh, t))
        if o["holder"] == "g":
            L.append(oar_item + hands_only(gh, GFILL, 16))

    # ---- FX
    FX = []
    FX.append(sweat(g["x"] - 110, g["y"] - 80, (t * 1.8) % 1, 0.9) if t < T_YANK else "")
    FX.append(sweat(n["x"] + 80, n["y"] - 60, (t * 1.9 + 0.4) % 1, 0.8) if t < T_YANK else "")
    FX.append(burst_lines(n["x"], n["y"], seg(t, T_YANK, T_YANK + 0.3), 40, 130, 8, "#ffffff", 6))
    FX.append(impact(n["x"] + 30, n["y"] + 40, seg(t, T_NLAND, T_NLAND + 0.25), "#fff6a8"))
    if T_NLAND <= t < 2.2:
        FX.append(stars_ring(n["x"], n["y"] - NR - 20, t, 55))
    # entry splashes for every stroke
    allst = [(t0, S1D, "g", -1) for t0 in S1] + [(t0, S2D, "g", -1) for t0 in S2] + [(t0, SND, "n", sd) for t0, sd in SN]
    for t0, d, who, sd in allst:
        pe = seg(t, t0, t0 + 0.45)
        if 0 < pe < 1:
            bb = Boat(t0)
            u = (GU if who == "g" else NU) + 95
            X, Y, Z = bb.P(u, sd * SIDE, WL)
            if sd < 0 or True:
                FX.append(droplets(X, Y, pe, 6, 90, 120, int(t0 * 100)))
        px = seg(t, t0 + d * NPULL, t0 + d * NPULL + 0.4)
        if 0 < px < 1:
            bb = Boat(t0 + d * NPULL)
            u = (GU if who == "g" else NU) - 95
            X, Y, Z = bb.P(u, sd * SIDE, WL)
            FX.append(droplets(X, Y, px, 5, 70, 90, int(t0 * 100) + 7))
    # spin 1 / 2 speed + dizzy marks
    if T_SP1A + 0.6 <= t < T_SP1B - 0.4:
        FX.append(symbol(g["x"], g["y"] - GR - 70, "?", seg(t, T_SP1A + 0.6, T_SP1A + 1.6), "#3a8fe0"))
    if T_SP1B <= t < T_MAD:
        FX.append(stars_ring(g["x"], g["y"] - GR - 30, t, 80))
    FX.append(symbol(g["x"], g["y"] - GR - 60, "!", seg(t, T_MAD - 0.05, T_MAD + 0.45), "#ff5a3a"))
    p2 = seg(t, T_SP2A, T_SP2B)
    if 0.15 < p2 < 0.9:
        for k in range(6):
            q = (t * 2.2 + k / 6) % 1
            a = math.radians(theta(t) + k * 60)
            r0 = 320
            FX.append(f'<circle cx="{B.x + (r0 + 260*q)*math.cos(a):.1f}" cy="{WL - 30 - 160*math.sin(math.pi*q) - (r0+260*q)*math.sin(a)*KZ:.1f}" r="{12*(1-q)+4:.1f}" fill="#dff6ff" stroke="#3a7ab0" stroke-width="3" opacity="{1-q:.2f}"/>')
    if T_SP2B - 0.1 <= t < 9.4:
        FX.append(stars_ring(g["x"], g["y"] - GR - 30, t, 85))
    if T_SP2B <= t < T_NHOP:
        FX.append(stars_ring(n["x"], n["y"] - NR - 20, t, 55))
    # oar flies up
    if T_SLIP <= t < T_NGRAB:
        FX.append(speed_lines((o["A"][0] + o["Bl"][0]) / 2, (o["A"][1] + o["Bl"][1]) / 2 + 60, -90, 0.7))
    FX.append(glint((o["A"][0] + o["Bl"][0]) / 2, (o["A"][1] + o["Bl"][1]) / 2, seg(t, T_NGRAB, T_NGRAB + 0.4), 1.0))
    # Nibbo's progress: little wake behind the stern
    for (t0, sd) in SN:
        pw = seg(t, t0 + 0.1, t0 + 0.9)
        if 0 < pw < 1:
            X, Y, Z = Boat(t0).P(-BL - 20, 0, WL)
            FX.append(ripple(X - 60 * pw, Y + 8, pw, 30, 140, 4))
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 60, "!", seg(t, T_NOTICE + 0.25, T_NOTICE + 0.75), "#ff5a3a"))
    FX.append(bolt(g["x"] + 80, g["y"] - 20, n["x"] - 70, n["y"] - 20, seg(t, 10.85, 11.3), t))
    FX.append(burst_lines(on_shaft(o, 0.3)[0], on_shaft(o, 0.3)[1], seg(t, T_SNATCH, T_SNATCH + 0.3), 30, 100, 8, "#ffffff", 6))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "!", seg(t, T_SNATCH + 0.05, T_SNATCH + 0.5), "#ff5a3a"))
    FX.append(bulb(g["x"] - 10, g["y"] - GR - 90, seg(t, T_IDEA, T_IDEA + 0.9)))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "?", seg(t, T_LOOK + 0.05, T_GRAB + 0.2), "#3a8fe0"))
    # double rowing: speed lines, bow wave, Nibbo's bubbles
    if T_DASH0 + 0.4 <= t < T_HIT:
        sp = cl(seg(t, T_DASH0, T_HIT) * 2)
        for k in range(6):
            yy = 1250 + k * 70
            xx = B.x - 180 - ((t * 900 + k * 173) % 520)
            FX.append(f'<line x1="{xx:.0f}" y1="{yy}" x2="{xx-160:.0f}" y2="{yy}" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{0.7*sp:.2f}"/>')
        bx, by, bz = B.P(BL + 10, 0, WL)
        for k in range(5):
            q = (t * 3 + k / 5) % 1
            FX.append(f'<circle cx="{bx + 30 + 90*q:.1f}" cy="{by - 10 - 60*math.sin(math.pi*q):.1f}" r="{14*(1-q)+5:.1f}" fill="#ffffff" stroke="#3a7ab0" stroke-width="3" opacity="{(1-q)*sp:.2f}"/>')
        sx_, sy_, sz_ = B.P(-BL - 10, 0, WL)
        FX.append(f'<path d="M{sx_:.0f} {sy_+6:.0f} q-120 -26 -320 0" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="{0.8*sp:.2f}"/>')
    if T_GRAB <= t < T_HIT and n["y"] > WL + 10:
        for k in range(4):
            q = (t * 2.5 + k / 4) % 1
            FX.append(f'<circle cx="{n["x"] + 30 + 14*math.sin(q*10+k):.1f}" cy="{n["y"] - NR*0.6 - 90*q:.1f}" r="{6+3*(k%2)}" fill="none" stroke="#e8f8ff" stroke-width="3" opacity="{1-q:.2f}"/>')
    for t0, d in zip(SD, SDD):
        pe = seg(t, t0 + 0.02, t0 + 0.45)
        if 0 < pe < 1:
            X, Y, Z = Boat(t0).P(GU + 95, -SIDE - 30, WL)
            FX.append(droplets(X, Y, pe, 9, 150, 170, int(t0 * 77)))
            FX.append(ripple(X, Y + 8, pe, 50, 220, 5))
        px = seg(t, t0 + d * NPULL, t0 + d * NPULL + 0.45)
        if 0 < px < 1:
            X, Y, Z = Boat(t0 + d * NPULL).P(GU - 95, -SIDE - 30, WL)
            FX.append(droplets(X, Y - 20, px, 8, 110, 140, int(t0 * 77) + 3))
    # dock hit
    FX.append(impact(X_DOCK - 4, WL - 40, seg(t, T_HIT, T_HIT + 0.3), "#fff6a8"))
    FX.append(burst_lines(X_DOCK - 4, WL - 40, seg(t, T_HIT, T_HIT + 0.4), 40, 160, 10, "#fff6a8", 8))
    FX.append(droplets(X_DOCK - 40, WL, seg(t, T_HIT, T_HIT + 0.6), 10, 160, 200, 5))
    FX.append(impact(n["x"], n["y"] + 50, seg(t, T_NLAND2, T_NLAND2 + 0.25), "#ffffff"))
    if T_NLAND2 <= t < T_NUP:
        FX.append(stars_ring(n["x"], n["y"] - NR - 20, t, 55))
    FX.append(impact(g["x"], DECK - 10, seg(t, T_GLAND, T_GLAND + 0.25), "#ffffff"))
    # Nibbo dripping
    if T_HIT <= t:
        for k in range(3):
            q = ((t - T_HIT) * 1.6 + k / 3) % 1
            FX.append(f'<path d="M{n["x"] - 50 + 50*k:.1f} {n["y"] + 30 + 60*q:.1f} q8 12 0 18 q-8 -6 0 -18z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-q:.2f}"/>')
        # wet hair-ish weed on Nibbo's head
        wx, wy = n["x"] + 6, n["y"] - NR + 8
        FX.append(f'<path d="M{wx-40:.1f} {wy:.1f} q20 -30 40 -4 q20 -30 44 0 q-10 26 -18 42 M{wx:.1f} {wy-4:.1f} q-6 30 -24 44" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/>'
                  f'<path d="M{wx-40:.1f} {wy:.1f} q20 -30 40 -4 q20 -30 44 0 q-10 26 -18 42 M{wx:.1f} {wy-4:.1f} q-6 30 -24 44" fill="none" stroke="#4fae5c" stroke-width="7" stroke-linecap="round"/>')
    FX.append(spit_stream(n["x"], n["y"] + 10, seg(t, T_SPIT, T_SPIT + 0.6)))
    FX.append(fish_jump(t, n))
    if T_FISHW <= t < T_FISHW + 0.7:
        FX.append(droplets(n["x"] - 230, WL + 20, seg(t, T_FISHW, T_FISHW + 0.6), 7, 90, 120, 9))
        FX.append(ripple(n["x"] - 230, WL + 26, seg(t, T_FISHW, T_FISHW + 0.9), 30, 160, 5))
    if t >= T_WINK:
        FX.append(glint(g["x"] + 60, g["y"] - 30, seg(t, T_WINK, T_WINK + 0.45), 0.9))
    if T_WINK + 0.2 <= t:
        FX.append(puff_lines(n["x"] + 6, n["y"] + 30, seg(t, T_WINK + 0.25, T_WINK + 0.75), 100))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#3a90cf"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Can they row home", "WITH 1 OAR?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    # lake ambience
    for tt in (0.3, 4.6, 8.8, 13.0, 18.8):
        sfx(tt, "tweet", 0.16, 1.3)
    for tt in (0.0, 3.0, 6.0, 9.0, 12.0, 15.0, 18.0):
        sfx(tt, "wave", 0.12, 1.2)
    # tug-of-war
    sfx(0.0, "strain", 0.6, 1.0); sfx(0.03, "creak", 0.4, 1.3); sfx(0.05, "grumble", 0.4, 1.0)
    for k in range(4):
        sfx(0.12 + k * 0.27, "creak", 0.3, 1.1 + 0.1 * (k % 2)); sfx(0.2 + k * 0.27, "splash_small", 0.15, 1.4)
    sfx(0.55, "strain", 0.5, 1.6)
    sfx(T_YANK, "whoosh", 0.8, 1.0); sfx(T_YANK + 0.03, "yelp", 0.6, 1.7)
    sfx(T_NLAND, "thud", 0.8, 1.2); sfx(T_NLAND + 0.02, "wood_bump", 0.5, 1.4); sfx(T_NLAND + 0.1, "tweet", 0.4, 1.6)
    sfx(T_YANK + 0.25, "laugh", 0.4, 0.9)
    # slow strokes -> spin 1
    for t0 in S1:
        sfx(t0, "oar_dip", 0.8, 1.0)
    sfx(T_SP1A + 0.1, "whirlpool", 0.5, 1.2); sfx(T_SP1A + 0.3, "spin_up", 0.35, 0.8)
    sfx(2.9, "gasp", 0.45, 1.0); sfx(3.3, "laugh", 0.5, 1.8); sfx(3.9, "laugh", 0.4, 1.9)
    sfx(T_SP1B, "wobble", 0.5, 1.0); sfx(T_SP1B + 0.05, "tweet", 0.3, 1.5)
    # angry, frantic strokes -> spin 2
    sfx(T_MAD, "ding", 0.4, 0.8); sfx(T_MAD + 0.05, "grumble", 0.6, 0.9)
    for t0 in S2:
        sfx(t0, "oar_dip", 0.8, 1.15 + 0.05 * S2.index(t0))
    sfx(T_SP2A + 0.2, "whirlpool", 0.9, 1.0); sfx(T_SP2A + 1.4, "whirlpool", 0.8, 0.9)
    sfx(T_SP2A + 0.3, "spin_up", 0.7, 1.0); sfx(T_SP2A + 0.4, "yelp", 0.5, 1.7); sfx(5.9, "yelp", 0.45, 0.9)
    for k in range(5):
        sfx(5.8 + k * 0.32, "spray", 0.5, 1.0 + 0.1 * (k % 2))
    sfx(T_SP2B - 0.4, "wind_down", 0.5, 1.2)
    sfx(T_SLIP, "whoosh", 0.7, 1.4); sfx(T_SLIP + 0.1, "flutter", 0.5, 1.2)
    sfx(T_NHOP, "hop", 0.6, 1.5); sfx(T_NGRAB, "glove_catch", 0.6, 1.3); sfx(T_NGRAB + 0.02, "shine", 0.4, 1.4)
    sfx(T_NSEAT, "thud", 0.4, 1.6)
    # Nibbo's alternating strokes
    for i, (t0, sd) in enumerate(SN):
        sfx(t0, "oar_dip", 0.75, 1.35); sfx(t0 + 0.1, "slide_up", 0.2, 1.8)
        if i < len(SN) - 1:
            sfx(t0 + SND + 0.02, "whoosh", 0.35, 1.8)
    sfx(9.6, "innocent_whistle", 0.3, 1.2)
    sfx(T_NOTICE + 0.25, "ding", 0.5, 1.3)
    sfx(10.85, "zap", 0.4, 1.1)
    sfx(T_SNATCH, "slap", 0.7, 1.1); sfx(T_SNATCH + 0.05, "whoosh", 0.4, 1.3); sfx(T_SNATCH + 0.1, "yelp", 0.4, 1.8)
    sfx(T_RAISE + 0.1, "laugh", 0.3, 1.9)
    sfx(T_IDEA, "ding", 0.8, 1.0); sfx(T_IDEA + 0.02, "shine", 0.5, 1.2)
    sfx(T_LOOK + 0.05, "gasp", 0.4, 1.7)
    sfx(T_GRAB, "glove_catch", 0.6, 1.0); sfx(T_GRAB + 0.05, "yelp", 0.5, 1.6); sfx(T_GRAB + 0.1, "whoosh", 0.4, 1.2)
    # double rowing: oar + Nibbo
    for t0, d in zip(SD, SDD):
        sfx(t0, "splash", 0.55, 1.4); sfx(t0 + 0.02, "oar_dip", 0.7, 1.0)
        sfx(t0 + 0.06, "bubbles", 0.45, 1.3); sfx(t0 + d * NPULL, "spray", 0.5, 1.1)
        sfx(t0 + d * NPULL + 0.06, "spit", 0.35, 1.6)
    sfx(T_DASH0 + 0.5, "zoom", 0.4, 0.9); sfx(14.6, "wave", 0.4, 1.4); sfx(15.4, "laugh", 0.4, 0.85)
    # dock
    sfx(T_HIT, "wood_bump", 1.0, 1.0); sfx(T_HIT + 0.01, "thud", 0.8, 0.9); sfx(T_HIT + 0.04, "splash_small", 0.5, 1.0)
    sfx(T_HIT + 0.05, "yelp", 0.5, 1.7); sfx(T_HIT + 0.08, "whoosh", 0.5, 1.4)
    sfx(T_NLAND2, "squish", 0.8, 1.2); sfx(T_NLAND2 + 0.02, "wood_bump", 0.4, 1.5); sfx(T_NLAND2 + 0.15, "drip", 0.4, 1.2)
    sfx(T_GHOP, "hop", 0.6, 0.9); sfx(T_GLAND, "thud", 0.8, 0.9); sfx(T_GLAND + 0.03, "creak", 0.5, 1.0)
    sfx(T_RACK + 0.2, "clack", 0.5, 1.0); sfx(T_RACK + 0.28, "clatter", 0.25, 1.4)
    sfx(T_NUP, "drip", 0.4, 1.4); sfx(T_NUP + 0.3, "drip", 0.3, 1.6)
    sfx(T_SPIT, "spit", 0.9, 1.0); sfx(T_SPIT + 0.03, "squirt", 0.5, 1.1)
    sfx(T_SPIT + 0.15, "laugh", 0.6, 0.9)
    sfx(T_FISHW, "splash_small", 0.6, 1.3); sfx(T_FISHW + 0.05, "plop", 0.5, 1.4)
    sfx(T_WINK, "shine", 0.6, 1.2); sfx(T_WINK + 0.25, "sigh", 0.6, 1.5); sfx(T_WINK + 0.4, "drip", 0.4, 1.3)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
