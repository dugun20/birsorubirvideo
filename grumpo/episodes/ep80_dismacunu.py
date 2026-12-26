"""Grumpo & Nibbo — Episode 80: The last squeeze of toothpaste (bathroom sink, morning, 60 fps).

We look out of the bathroom mirror: Grumpo and Nibbo stand behind the sink counter, toothbrushes in hand,
and between them lies ONE nearly empty toothpaste tube. 1 thing, 2 people.
Structure A (3 tries + final), every try backfires physically. Counter: PASTE LEFT 5% -> 1% -> 0%.
Ending: Grumpo wins.
  0. Both hands slap onto the tube at once. Tug of war: the tube stretches like gum; Nibbo lets go, Grumpo
     reels back with it.
  1. Grumpo squeezes with all his might over his brush... only a sad 'pfft' of air - and the cap shoots off,
     ricochets off the counter and bonks Nibbo's forehead.
  2. Nibbo snatches the tube, lays it flat and rolls it up from the end, tongue out: a PERFECT swirl lands on
     his brush (5% -> 1%). Just as he opens wide, Grumpo flicks the brush from below: the swirl flies straight
     at us and SPLATS on the mirror (on the screen).
  3. Grumpo grabs the tube, slaps it on the counter, sets his brush in front of the nozzle, jumps up and
     belly-slams it. KA-SPLOOSH: all the rest blasts out (1% -> 0%)... right over his brush and onto Nibbo, who
     is now a mint paste snowball with blinking eyes.
  4. Grumpo looks at his empty brush, at Nibbo... grins, scrapes a big scoop off Nibbo's head and brushes his
     teeth: sparkling grin. Nibbo's sulky paste bubble pops.
Hook: "Toothpaste war:" / "LAST SQUEEZE!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 18.8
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




# ================================================================ EPISODE 80
EDGE = 1560.0                  # far edge of the counter (characters stand behind it)
GCX, GCY = 360.0, 1450.0
NCX, NCY = 718.0, 1458.0
BASIN = (540.0, 1740.0)
SPLAT = (545.0, 900.0)         # screen-space point where the swirl hits the mirror

# ---------------------------------------------------------------- timeline
T_SLAP = 0.35
T_TUG0, T_LETGO = 1.15, 2.25
T_SQ0, T_POP = 2.95, 3.9
T_BOUNCE, T_BONK, T_CAPIN = 4.05, 4.3, 4.8
T_SNATCH0, T_GRAB_N, T_PLACE_N = 5.0, 5.25, 5.75
T_ROLL0, T_ROLL1 = 5.9, 7.4
T_EXT1 = 8.0
T_LIFT0, T_LIFT1 = 8.05, 8.35
T_FLICK = 8.55
T_HIT = 8.95
T_LAUGH0, T_LAUGH1 = 9.0, 9.85
T_GRAB_G, T_PLACE_G = 10.15, 10.5
T_BRUSH_DOWN = 10.55
T_CROUCH, T_JUMP, T_SLAM = 10.62, 10.78, 11.55
T_JET1 = 12.35
T_HOPB0, T_HOPB1 = 12.4, 12.8
T_PICK = 12.95
T_LOOKN, T_BLINK, T_IDEA = 13.6, 13.9, 14.05
T_SW0, T_SCOOP, T_SW1 = 14.35, 14.6, 14.85
T_SCRUB0, T_SCRUB1 = 15.05, 16.5
T_GRIN = 16.6
T_BUB0, T_BUBPOP = 16.95, 17.65
ROLL_MAX = 0.6

PASTE_W, PASTE_T, PASTE_L = "#ffffff", "#2fbfa8", "#8fd8ff"
POL = "#5a7690"                # paste outline (soft blue-grey)


def bump(t, a, b):
    p = seg(t, a, b)
    return math.sin(math.pi * p)


def keys_at(t, keys):
    return path_pts(t, keys)


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#2a1830" stop-opacity="0"/><stop offset="1" stop-color="#2a1830" stop-opacity="0.38"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7e6cf"/><stop offset="1" stop-color="#f3dcc0"/></linearGradient>'
    '<linearGradient id="tileg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd0bc"/><stop offset="1" stop-color="#78bfaa"/></linearGradient>'
    '<linearGradient id="marble" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e4ee"/><stop offset="0.25" stop-color="#f8f6fa"/><stop offset="1" stop-color="#ffffff"/></linearGradient>'
    '<radialGradient id="basing" cx="0.5" cy="0.35" r="0.7"><stop offset="0" stop-color="#c9d6e4"/><stop offset="0.7" stop-color="#e8eef5"/><stop offset="1" stop-color="#ffffff"/></radialGradient>'
    '<linearGradient id="chrome" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8e9aac"/><stop offset="0.35" stop-color="#f4f7fb"/><stop offset="0.6" stop-color="#b9c3d1"/><stop offset="1" stop-color="#6f7b8e"/></linearGradient>'
    '<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb6ff"/><stop offset="0.55" stop-color="#ffc7a8"/><stop offset="1" stop-color="#ffe29a"/></linearGradient>'
    '<radialGradient id="sunbeam" cx="0.15" cy="0.2" r="0.9"><stop offset="0" stop-color="#fff2c8" stop-opacity="0.35"/><stop offset="1" stop-color="#fff2c8" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="towelP" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a5ad6"/><stop offset="1" stop-color="#6e43b8"/></linearGradient>'
    '<linearGradient id="towelY" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffd760"/><stop offset="1" stop-color="#f0b830"/></linearGradient>'
)


# ---------------------------------------------------------------- props
def toothbrush(x, y, ang=0.0, flip=1, col="#ff6fa8", paste=0.0, scoop=0.0, s=1.0):
    """local: handle -80..30, head 42..84; bristles up (y<0). flip=-1 -> head points left."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({flip*s:.2f} {s:.2f})">']
    o.append(f'<path d="M-82 -7 Q -86 0 -82 7 L 30 6 L 44 4 L 86 4 Q 92 4 92 -2 L 92 -6 Q 92 -10 86 -10 L 44 -10 L 30 -7Z" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append('<path d="M-60 -2 h56" stroke="#ffffff" stroke-width="4" stroke-linecap="round" opacity="0.6"/>')
    o.append(f'<rect x="-46" y="-8" width="30" height="15" rx="6" fill="#4fd1ff" stroke="{OL}" stroke-width="4"/>')
    for k in range(6):
        bx = 48 + k * 7
        c = "#ffffff" if k % 2 == 0 else "#8fd8ff"
        o.append(f'<rect x="{bx}" y="-30" width="6" height="21" rx="2.5" fill="{c}" stroke="{OL}" stroke-width="2.5"/>')
    o.append('</g>')
    return "".join(o)


def brush_head(x, y, ang, flip, s=1.0):
    """world point on top of the bristles."""
    a = math.radians(ang)
    lx, ly = flip * 66 * s, -32 * s
    return x + lx * math.cos(a) - ly * math.sin(a), y + lx * math.sin(a) + ly * math.cos(a)


def paste_swirl(x, y, k=1.0, s=1.0, rot=0.0):
    """perfect striped swirl, k = amount 0..1 (grows bottom->top)."""
    if k <= 0.01:
        return ""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">']
    tiers = [(0, 0, 34, 13), (2, -14, 26, 11), (4, -26, 17, 9), (7, -36, 7, 7)]
    for i, (dx, dy, rx, ry) in enumerate(tiers):
        q = cl(k * 4 - i)
        if q <= 0:
            break
        rxq, ryq = rx * (0.4 + 0.6 * q), ry * (0.5 + 0.5 * q)
        o.append(f'<ellipse cx="{dx}" cy="{dy}" rx="{rxq:.1f}" ry="{ryq:.1f}" fill="{PASTE_W}" stroke="{POL}" stroke-width="3.5"/>')
        o.append(f'<path d="M{dx-rxq*0.7:.1f} {dy+1:.1f} Q {dx:.1f} {dy+ryq*0.9:.1f} {dx+rxq*0.7:.1f} {dy+1:.1f}" fill="none" stroke="{PASTE_T}" stroke-width="{3+ryq*0.35:.1f}" stroke-linecap="round"/>')
        o.append(f'<path d="M{dx-rxq*0.5:.1f} {dy-ryq*0.35:.1f} q {rxq*0.3:.1f} -{ryq*0.3:.1f} {rxq*0.6:.1f} 0" fill="none" stroke="{PASTE_L}" stroke-width="3" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def paste_mound(x, y, s=1.0):
    """messy scoop of paste scraped off Nibbo."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
            f'<path d="M-34 6 Q -38 -14 -20 -18 Q -14 -36 4 -30 Q 22 -38 28 -18 Q 42 -10 34 6Z" fill="{PASTE_W}" stroke="{POL}" stroke-width="3.5"/>'
            f'<path d="M-24 -4 Q -4 -12 20 -4 M-10 -22 q10 -4 18 2" fill="none" stroke="{PASTE_T}" stroke-width="5" stroke-linecap="round"/></g>')


def tube(x, y, rot=0.0, L=170.0, flat=0.0, roll=0.0, cap=True, sy=1.0, wob=0.0):
    """toothpaste tube, nozzle along +x. flat 0..1 squeezed, roll 0..1 rolled up from the tail."""
    hl = L / 2
    x0 = -hl + roll * (L - 40)           # start of the visible (unrolled) body
    xs = hl - 30                          # shoulder start
    top, bot = [], []
    N = 18
    for i in range(N + 1):
        u = x0 + (xs - x0) * i / N
        q = (u - x0) / max(1, xs - x0)
        hw = 24 * (1 - flat * 0.72 * math.sin(math.pi * cl(q * 1.1)) ** 0.7) * (1 - 0.25 * roll * (1 - q))
        hw *= 1 + wob * 0.12 * math.sin(q * 9 + wob * 20)
        top.append((u, -hw))
        bot.append((u, hw * 0.92))
    pts = top + [(xs + 14, -13), (xs + 18, -9), (hl + 2, -9)] + [(hl + 2, 9), (xs + 18, 9), (xs + 14, 12)] + bot[::-1]
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "Z"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale(1 {sy:.2f})">']
    o.append(f'<path d="{d}" fill="#fbfbff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # stripe band + tooth logo
    bx0, bx1 = max(x0 + 6, -hl * 0.35), max(x0 + 8, hl * 0.25)
    if bx1 > bx0 + 4:
        cid = f"tb{int(x*7)%997}{int(y*3)%991}{int(rot)%360}"
        o.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
        o.append(f'<g clip-path="url(#{cid})"><rect x="{bx0:.1f}" y="-30" width="{bx1-bx0:.1f}" height="60" fill="#2fbfa8"/>'
                 f'<rect x="{bx0:.1f}" y="-30" width="{bx1-bx0:.1f}" height="9" fill="#e8304a"/>'
                 f'<path d="M{(bx0+bx1)/2-9:.1f} -6 q0 -8 9 -6 q9 -2 9 6 q0 8 -4 14 q-2 -6 -5 -6 q-3 0 -5 6 q-4 -6 -4 -14z" fill="#fff" opacity="{1-flat*0.5:.2f}"/>'
                 f'<rect x="{x0:.1f}" y="-30" width="{L:.1f}" height="10" fill="#ffffff" opacity="0.5"/></g>')
    if roll < 0.05:
        # crimped tail
        o.append(f'<rect x="{-hl-8:.1f}" y="-27" width="14" height="54" rx="3" fill="#eef0f6" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{-hl-4:.1f} -20 v40 M{-hl+1:.1f} -20 v40" stroke="#b8bfd0" stroke-width="2.5"/>')
    else:
        rr = 12 + roll * 16
        o.append(f'<ellipse cx="{x0:.1f}" cy="0" rx="{rr*0.8:.1f}" ry="{rr+6:.1f}" fill="#eef0f6" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{x0-rr*0.5:.1f} {-rr*0.6:.1f} q{rr*0.9:.1f} {rr*0.2:.1f} 0 {rr*1.2:.1f} q{-rr*0.5:.1f} {-rr*0.3:.1f} 0 {-rr*0.7:.1f}" fill="none" stroke="#2fbfa8" stroke-width="4"/>')
    if cap:
        o.append(f'<path d="M{hl:.1f} -14 h20 q4 0 4 4 v20 q0 4 -4 4 h-20z" fill="#2a7de8" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M{hl+6:.1f} -10 v20 M{hl+12:.1f} -10 v20 M{hl+18:.1f} -10 v20" stroke="#174f9e" stroke-width="2.5"/>')
    else:
        o.append(f'<ellipse cx="{hl+2:.1f}" cy="0" rx="3" ry="8" fill="#e7f6ff" stroke="{OL}" stroke-width="3"/>')
    o.append('</g>')
    return "".join(o)


def tube_tip(ts):
    a = math.radians(ts["rot"])
    d = ts["L"] / 2 + (22 if ts["cap"] else 4)
    return ts["x"] + d * math.cos(a), ts["y"] + d * math.sin(a) * ts.get("sy", 1.0)


def cap_svg(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><rect x="-11" y="-14" width="22" height="28" rx="4" fill="#2a7de8" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-5 -10 v20 M1 -10 v20 M7 -10 v20" stroke="#174f9e" stroke-width="2.5"/></g>')


# ---------------------------------------------------------------- scene
def back_wall(t):
    o = [f'<rect x="-300" y="300" width="1700" height="1300" fill="url(#wallg)"/>']
    # tiled wainscot
    o.append(f'<rect x="-300" y="1330" width="1700" height="260" fill="url(#tileg)"/>')
    for r in range(6):
        yy = 1330 + r * 44
        o.append(f'<line x1="-300" y1="{yy}" x2="1400" y2="{yy}" stroke="#e6f6ef" stroke-width="4"/>')
        off = 45 if r % 2 else 0
        for k in range(-4, 16):
            xx = k * 90 + off
            o.append(f'<line x1="{xx}" y1="{yy}" x2="{xx}" y2="{yy+44}" stroke="#e6f6ef" stroke-width="4"/>')
    o.append(f'<rect x="-300" y="1316" width="1700" height="18" fill="#ffffff" stroke="{OL}" stroke-width="4"/>')
    # window (dawn)
    o.append(f'<rect x="40" y="1035" width="220" height="250" rx="16" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="58" y="1053" width="184" height="214" rx="8" fill="url(#dawn)"/>'
             f'<circle cx="190" cy="1210" r="34" fill="#fff3b0" opacity="0.95"/>'
             f'<path d="M58 1230 Q 110 1200 160 1228 T 242 1222 V1267 H58Z" fill="#c49ad8" opacity="0.7"/>'
             f'<rect x="58" y="1160" width="184" height="107" fill="#ffffff" opacity="0.45"/>'
             f'<path d="M150 1053 V1267 M58 1160 H242" stroke="#ffffff" stroke-width="8"/>'
             f'<rect x="28" y="1280" width="244" height="20" rx="6" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    # little cactus pot on the sill
    o.append(f'<path d="M84 1280 l6 -34 h36 l6 34z" fill="#e0714a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<rect x="96" y="1196" width="24" height="52" rx="12" fill="#5fbf6a" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M96 1222 h-10 v-16" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/><path d="M96 1222 h-10 v-16" fill="none" stroke="#5fbf6a" stroke-width="6" stroke-linecap="round"/>')
    # rubber duck on sill
    o.append(f'<g transform="translate(222 1262)"><ellipse cx="0" cy="6" rx="22" ry="13" fill="#ffd23c" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="10" cy="-10" r="11" fill="#ffd23c" stroke="{OL}" stroke-width="4"/><path d="M20 -10 l10 3 l-10 4z" fill="#ff8a2a" stroke="{OL}" stroke-width="3"/>'
             f'<circle cx="12" cy="-12" r="2.5" fill="{OL}"/></g>')
    # towel bar + two towels (purple + yellow)
    o.append(f'<rect x="800" y="1150" width="280" height="12" rx="6" fill="url(#chrome)" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="806" cy="1156" r="10" fill="url(#chrome)" stroke="{OL}" stroke-width="4"/><circle cx="1074" cy="1156" r="10" fill="url(#chrome)" stroke="{OL}" stroke-width="4"/>')
    sway = 2 * math.sin(t * 1.3)
    o.append(f'<path d="M828 1150 h110 l{4+sway:.1f} 200 q-58 10 -118 0z" fill="url(#towelP)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M832 1310 h112" stroke="#ffffff" stroke-width="8" opacity="0.6"/>')
    o.append(f'<path d="M952 1150 h106 l{2-sway:.1f} 180 q-56 9 -112 0z" fill="url(#towelY)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M956 1292 h106" stroke="#ffffff" stroke-width="8" opacity="0.6"/>')
    # round wall clock (7 o'clock) + small shelf
    o.append(f'<g transform="translate(540 1110)"><circle r="56" fill="#ffffff" stroke="{OL}" stroke-width="7"/>'
             + "".join(f'<circle cx="{44*math.cos(math.radians(k*30)):.1f}" cy="{44*math.sin(math.radians(k*30)):.1f}" r="3.5" fill="{OL}"/>' for k in range(12)) +
             f'<path d="M0 0 L-17 28" stroke="{OL}" stroke-width="7" stroke-linecap="round"/><path d="M0 0 V-38" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>'
             f'<circle r="6" fill="#e8304a"/></g>')
    o.append(f'<rect x="-300" y="300" width="1700" height="1300" fill="url(#sunbeam)"/>')
    return "".join(o)


def counter_top(t):
    o = [f'<rect x="-300" y="{EDGE}" width="1700" height="900" fill="url(#marble)"/>']
    o.append(f'<path d="M-300 {EDGE} H1400" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<path d="M-300 {EDGE+8} H1400" stroke="#ffffff" stroke-width="5" opacity="0.9"/>')
    # veins
    o.append('<path d="M-40 1640 q90 -20 160 18 t170 -6 M720 1700 q80 30 170 -4 t160 16 M40 1950 q120 -30 220 10 M820 2000 q90 -20 200 14" '
             'fill="none" stroke="#cfc6d8" stroke-width="3" opacity="0.7"/>')
    bx, by = BASIN
    o.append(f'<ellipse cx="{bx}" cy="{by}" rx="190" ry="70" fill="#ffffff" stroke="#c9c2d6" stroke-width="5"/>')
    o.append(f'<ellipse cx="{bx}" cy="{by+4}" rx="168" ry="58" fill="url(#basing)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<ellipse cx="{bx}" cy="{by+18}" rx="15" ry="6" fill="#7d8798" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<path d="M{bx-120} {by-20} q60 -24 130 -22" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.8"/>')
    # soap pump + cup
    o.append(f'<g transform="translate(150 1640)"><rect x="-28" y="-60" width="56" height="78" rx="14" fill="#ff8fb4" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-8" y="-82" width="16" height="22" fill="url(#chrome)" stroke="{OL}" stroke-width="4"/><path d="M-6 -84 h34 v8 h-34z" fill="url(#chrome)" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="-18" y="-40" width="36" height="22" rx="6" fill="#ffffff" opacity="0.8"/><ellipse cx="-14" cy="-44" rx="5" ry="12" fill="#ffffff" opacity="0.55"/></g>')
    o.append(f'<g transform="translate(930 1640)"><path d="M-30 -66 h60 l-6 84 h-48z" fill="#bfe8ff" fill-opacity="0.75" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M-18 -54 v56" stroke="#ffffff" stroke-width="6" opacity="0.7" stroke-linecap="round"/></g>')
    return "".join(o)


def faucet(t):
    bx, by = BASIN
    drip = ""
    k = (t % 2.6) / 2.6
    if k < 0.22:
        drip = drop(bx + 2, by - 12 + 70 * (k / 0.22) ** 2, 1.0, 0.55)
    return (f'<rect x="{bx-34}" y="1860" width="68" height="70" rx="12" fill="url(#chrome)" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{bx} 1870 V1820 Q {bx} 1774 {bx-2} 1766" fill="none" stroke="{OL}" stroke-width="42" stroke-linecap="round"/>'
            f'<path d="M{bx} 1870 V1820 Q {bx} 1774 {bx-2} 1766" fill="none" stroke="url(#chrome)" stroke-width="30" stroke-linecap="round"/>'
            f'<ellipse cx="{bx-2}" cy="1764" rx="14" ry="7" fill="#5a6474" stroke="{OL}" stroke-width="4"/>'
            f'<g><rect x="{bx-118}" y="1872" width="54" height="40" rx="12" fill="url(#chrome)" stroke="{OL}" stroke-width="5"/><circle cx="{bx-91}" cy="1872" r="9" fill="#e8304a" stroke="{OL}" stroke-width="3"/></g>'
            f'<g><rect x="{bx+64}" y="1872" width="54" height="40" rx="12" fill="url(#chrome)" stroke="{OL}" stroke-width="5"/><circle cx="{bx+91}" cy="1872" r="9" fill="#2a7de8" stroke="{OL}" stroke-width="3"/></g>'
            + drip)


def drop(x, y, op=1.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}"><path d="M0 -16 Q 11 0 0 9 Q -11 0 0 -16Z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3"/></g>')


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


# ---------------------------------------------------------------- Grumpo
GA_KEYS = [(0.0, (275, 1612)), (2.7, (275, 1612)), (2.95, (488, 1624)), (10.2, (488, 1624)),
           (T_BRUSH_DOWN, (468, 1694)), (T_CROUCH, (420, 1640))]
GB_KEYS = [(0.0, (470, 1615)), (T_SLAP, (505, 1650)), (T_TUG0, (505, 1650)), (T_LETGO, (420, 1632)),
           (T_LETGO + 0.22, (318, 1586)), (2.7, (440, 1540)), (2.95, (478, 1472)), (T_POP, (478, 1472)),
           (4.2, (478, 1480)), (T_SNATCH0, (478, 1480)), (5.3, (478, 1480)), (5.7, (470, 1615)),
           (T_EXT1, (470, 1615)), (8.42, (718, 1585)), (T_FLICK, (730, 1532)), (8.9, (470, 1600)),
           (T_LAUGH0, (420, 1548)), (T_LAUGH1, (440, 1590)), (9.95, (470, 1615)), (T_GRAB_G, (640, 1652)),
           (T_PLACE_G, (430, 1655)), (T_CROUCH, (430, 1640))]
GB2_KEYS = [(T_HOPB1, (470, 1615)), (T_PICK, (468, 1694)), (13.25, (478, 1596)), (T_SW0, (478, 1596)),
            (T_SCOOP, (650, 1372)), (T_SW1, (800, 1378)), (T_SCRUB0, (452, 1528)), (T_SCRUB1, (452, 1528)),
            (T_GRIN, (500, 1612)), (DUR, (500, 1612))]


def g_pos(t):
    """body x, y, sx, sy, rot, layer."""
    x, y, sx, sy, rot, layer = GCX, GCY, 1.0, 1.0, 0.0, "back"
    if T_LETGO <= t < T_LETGO + 0.6:
        b = bump(t, T_LETGO, T_LETGO + 0.6)
        x -= 26 * b
        rot -= 11 * b
    if T_SQ0 <= t < T_POP:
        k = seg(t, T_SQ0, T_POP)
        x += 2.5 * k * math.sin(t * 70)
        sy = 1 - 0.04 * k
        sx = 1 + 0.03 * k
    if T_POP <= t < T_POP + 0.35:
        y -= 26 * bump(t, T_POP, T_POP + 0.35)
    if T_LAUGH0 <= t < T_LAUGH1:
        k = abs(math.sin((t - T_LAUGH0) * 15))
        y -= 8 * k
        sy = 1 - 0.04 * k
        rot = 5 * math.sin((t - T_LAUGH0) * 7.5)
    if T_CROUCH <= t < T_JUMP:
        k = bump(t, T_CROUCH - 0.1, T_JUMP + 0.02)
        sy, sx = 1 - 0.14 * k, 1 + 0.09 * k
        y += 12 * k
    if T_JUMP <= t < T_SLAM:
        p = seg(t, T_JUMP, T_SLAM)
        x = lerp(GCX, 432, p)
        y = lerp(GCY, 1552, p ** 1.4) - 4 * 200 * p * (1 - p)
        sy, sx = 1 + 0.08 * math.sin(math.pi * p), 1 - 0.05 * math.sin(math.pi * p)
        rot = 14 * math.sin(math.pi * p)
        layer = "front" if p > 0.18 else "back"
    if T_SLAM <= t < T_HOPB0:
        x, y = 432, 1552
        k = t - T_SLAM
        sq = math.exp(-k * 7) * math.cos(k * 24)
        sx, sy = 1 + 0.28 * sq, 1 - 0.28 * sq
        y += 30 * max(0, sq)
        layer = "front"
    if T_HOPB0 <= t < T_HOPB1:
        p = seg(t, T_HOPB0, T_HOPB1)
        x = lerp(432, GCX, p)
        y = lerp(1552, GCY, p) - 4 * 90 * p * (1 - p)
        layer = "front" if p < 0.5 else "back"
    if T_HOPB1 <= t < T_HOPB1 + 0.25:
        k = bump(t, T_HOPB1, T_HOPB1 + 0.25)
        sx, sy = 1 + 0.08 * k, 1 - 0.08 * k
    if T_SCRUB0 <= t < T_SCRUB1:
        x += 3 * math.sin(t * 60)
    if T_GRIN <= t < T_GRIN + 0.3:
        k = bump(t, T_GRIN, T_GRIN + 0.3)
        y -= 18 * k
    return x, y, sx, sy, rot, layer


def g_state(t):
    x, y, sx, sy, rot, layer = g_pos(t)
    look = (0.5, 0.6)
    face = "susp"
    if t < T_SLAP:
        face, look = "susp", (0.6, 0.9)
    elif t < T_TUG0:
        face, look = "glare", (1, 0)
    elif t < T_LETGO:
        face, look = "brace", (1, 0)
    elif t < T_LETGO + 0.4:
        face, look = "yelp", (0, 0)
    elif t < T_SQ0:
        face, look = "smug", (0.8, 0.4)
    elif t < T_POP:
        face = "brace"
    elif t < T_POP + 0.4:
        face, look = "yelp", (0.6, 0.6)
    elif t < T_SNATCH0:
        face, look = "flat", (1, -0.2)
    elif t < 5.7:
        face, look = "dazed", (0.7, 0.2)
    elif t < T_EXT1:
        face, look = "susp", (1, 0.6)
    elif t < T_LAUGH0:
        face, look = "smug", (1, 0.2)
    elif t < T_LAUGH1:
        face = "laugh"
    elif t < T_CROUCH:
        face, look = "glare", (0.9, 0.7)
    elif t < T_SLAM:
        face, look = "brace", (0, 1)
    elif t < T_HOPB0:
        face = "squash" if t < T_SLAM + 0.3 else "yelp"
        look = (1, -0.4)
    elif t < T_PICK + 0.1:
        face, look = "dazed", (0.6, 0.8)
    elif t < T_LOOKN:
        face, look = "flat", (0.9, 0.8)
    elif t < T_IDEA:
        face, look = "flat", (1, -0.3)
    elif t < T_SCRUB0:
        face, look = "smug", (1, -0.4)
    elif t < T_GRIN:
        face = "brush"
    else:
        face = "grin"
    # hands
    hands = []
    jump_phase = T_CROUCH <= t < T_HOPB1
    if jump_phase:
        if t < T_JUMP:
            ha, hb = keys_at(t, GA_KEYS), keys_at(t, GB_KEYS)
        elif t < T_SLAM:
            p = seg(t, T_JUMP, T_SLAM)
            ha = (x - 150 + 10 * p, y - 70 + 40 * p)
            hb = (x + 150 - 10 * p, y - 70 + 40 * p)
        else:
            ha = (x - 160, min(y + 40, 1672))
            hb = (x + 160, min(y + 40, 1672))
            if t >= T_HOPB0:
                p = seg(t, T_HOPB0, T_HOPB1)
                ha = (lerp(x - 160, 275, p), lerp(1672, 1612, p))
                hb = (lerp(x + 160, 470, p), lerp(1672, 1615, p))
        hands = [ha, hb]
    elif t < T_HOPB1:
        hands = [keys_at(t, GA_KEYS), keys_at(t, GB_KEYS)]
    else:
        hb = keys_at(t, GB2_KEYS)
        if T_SCRUB0 <= t < T_SCRUB1:
            hb = (hb[0] + 20 * math.sin((t - T_SCRUB0) * 2 * math.pi * 4.7), hb[1] + 3 * math.cos((t - T_SCRUB0) * 2 * math.pi * 4.7))
        hands = [(275, 1612), hb]
    if T_SQ0 <= t < T_POP:
        k = seg(t, T_SQ0, T_POP)
        hb = hands[1]
        hands[1] = (hb[0] + 3 * k * math.sin(t * 80), hb[1] + 3 * k * math.cos(t * 70))
    return {"x": x, "y": y, "sx": sx, "sy": sy, "rot": rot, "layer": layer, "face": face, "look": look, "hands": hands}


def g_brush(t, g):
    """Grumpo's toothbrush pose: (x, y, ang, flip, paste_kind)."""
    if t < T_BRUSH_DOWN:
        h = g["hands"][0]
        return h[0] - 6, h[1], 0.0, 1
    if t < T_PICK:
        return 462.0, 1694.0, 0.0, 1
    h = g["hands"][1]
    if t < T_SW0:
        return h[0] - 6, h[1], -12 * seg(t, T_PICK, 13.25), 1
    if t < T_SCRUB0 - 0.15:
        return h[0] - 6, h[1], -20.0, 1
    if t < T_GRIN:
        return h[0] + 6, h[1], 0.0, -1
    return h[0] - 6, h[1], -8.0, 1


def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    return (grumpo(ctx, x, y, GS, "none", 0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)
            + g_face2(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))


def grumpo_arms(g):
    hs = [h for h in g["hands"] if h is not None]
    return arms_only(g["x"], g["y"], GR, hs, INK, 12)


def grumpo_hands(g):
    return hands_only([h for h in g["hands"] if h is not None], GFILL, 16)


# ---------------------------------------------------------------- Nibbo
NL_KEYS = [(0.0, (610, 1620)), (T_SLAP, (588, 1650)), (T_TUG0, (588, 1650)), (T_LETGO, (672, 1632)),
           (T_LETGO + 0.3, (612, 1596)), (T_SNATCH0, (612, 1606)), (T_GRAB_N, (500, 1486)), (5.55, (600, 1640)),
           (T_PLACE_N, (568, 1652)), (T_ROLL0, (568, 1652)), (T_ROLL1, (568 + ROLL_MAX * 130, 1650)),
           (T_EXT1, (568 + ROLL_MAX * 130, 1650)), (8.3, (612, 1612)), (9.3, (612, 1612)), (9.6, (622, 1598)),
           (11.3, (622, 1598))]
NR_KEYS = [(0.0, (815, 1615)), (T_PLACE_N, (815, 1615)), (6.0, (842, 1682)), (T_EXT1 + 0.05, (842, 1682)),
           (T_LIFT1, (808, 1548)), (9.1, (808, 1548)), (9.5, (815, 1612)), (11.3, (815, 1612))]


def n_state(t):
    x, y, sx, sy, rot = NCX, NCY, 1.0, 1.0, 0.0
    if T_LETGO <= t < T_LETGO + 0.5:
        y -= 10 * bump(t, T_LETGO, T_LETGO + 0.5)
    if T_BONK <= t < T_BONK + 0.7:
        b = bump(t, T_BONK, T_BONK + 0.7)
        rot += 13 * b
        x += 12 * b
        q = t - T_BONK
        sx, sy = 1 + 0.12 * math.exp(-q * 9) * math.cos(q * 30), 1 - 0.12 * math.exp(-q * 9) * math.cos(q * 30)
    if T_ROLL0 <= t < T_ROLL1:
        rot = -6 * math.sin((t - T_ROLL0) * 4)
    if T_EXT1 <= t < T_EXT1 + 0.3:
        y -= 14 * bump(t, T_EXT1, T_EXT1 + 0.3)
    if 9.3 <= t < 9.9:
        x += 3 * math.sin(t * 60)
    hit = T_SLAM + 0.07
    if t >= hit:
        k = t - hit
        x += 24 * (1 - math.exp(-k * 8))
        rot += 10 * math.exp(-k * 3) * math.cos(k * 9)
    face, look = "watch", (-0.6, 0.8)
    if t < T_SLAP:
        face = "sly"
    elif t < T_TUG0:
        face, look = "sly", (-1, 0)
    elif t < T_LETGO - 0.25:
        face, look = "careful", (-1, 0)
    elif t < T_LETGO:
        face, look = "sly", (-1, 0)
    elif t < T_SQ0:
        face, look = "innocent", (-1, 0)
    elif t < T_POP + 0.05:
        face, look = "happy", (-1, 0.2)
    elif t < T_BONK:
        face, look = "giggle", (-1, 0)
    elif t < T_SNATCH0:
        face = "dizzy"
    elif t < T_PLACE_N:
        face, look = "sly", (-1, 0)
    elif t < T_ROLL1:
        face, look = "tongue", (-0.4, 1)
    elif t < T_LIFT0:
        face, look = "wow", (0.6, 1)
    elif t < T_LIFT1 + 0.1:
        face, look = "happy", (-0.3, 0.4)
    elif t < T_FLICK:
        face = "gape"
    elif t < 9.3:
        face, look = "wow", (-0.6, -1)
    elif t < 9.9:
        face, look = "angry", (-1, 0)
    elif t < T_SLAM - 0.25:
        face, look = "sulk", (-1, 0.4)
    else:
        face, look = "wow", (-1, 0.6)
    hands = [keys_at(t, NL_KEYS), keys_at(t, NR_KEYS)] if t < hit else []
    if T_ROLL0 <= t < T_ROLL1:
        hl = hands[0]
        hands[0] = (hl[0], hl[1] + 4 * math.sin(t * 25))
    return {"x": x, "y": y, "sx": sx, "sy": sy, "rot": rot, "face": face, "look": look, "hands": hands}


def n_brush(t, n):
    if not n["hands"]:
        return None
    h = n["hands"][1]
    ang = 0.0
    if t >= T_EXT1 + 0.05:
        ang = 22 * eio(seg(t, T_EXT1 + 0.05, T_LIFT1))
    if T_FLICK <= t < 9.1:
        q = t - T_FLICK
        ang += 40 * math.exp(-q * 6) * math.cos(q * 22)
    if t >= 9.1:
        ang = 22 * (1 - seg(t, 9.1, 9.5))
    return h[0] + 6, h[1], ang, -1


def draw_nibbo(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    return (nibbo(ctx, x, y, NR, "none", rot=rot, sx=n["sx"], sy=n["sy"])
            + n_face2(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))


def coat(n, t):
    """Nibbo buried in toothpaste. Returns svg (body coat) drawn over Nibbo."""
    hit = T_SLAM + 0.07
    if t < hit:
        return ""
    c = eout(seg(t, hit, T_JET1 - 0.05))
    x, y = n["x"], n["y"]
    hx, hy = x - 90, y + 10
    cid = "coatclip"
    R = 30 + c * 330
    pts = []
    for k in range(28):
        a = 2 * math.pi * k / 28
        rr = NR * (1.16 + 0.07 * math.sin(k * 2.7) + 0.05 * math.cos(k * 4.1))
        if 0.6 < math.sin(a) and k % 3 == 0:
            rr += 26 * c
        pts.append((x + rr * math.cos(a), y - 8 + rr * math.sin(a) * 1.02))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "Z"
    wob = 1 + 0.02 * math.sin(t * 9) * math.exp(-(t - hit) * 2)
    o = [f'<defs><clipPath id="{cid}"><circle cx="{hx:.1f}" cy="{hy:.1f}" r="{R:.1f}"/></clipPath></defs>',
         f'<g clip-path="url(#{cid})"><g transform="translate({x:.1f} {y:.1f}) scale({wob:.3f}) translate({-x:.1f} {-y:.1f})">',
         f'<path d="{d}" fill="{PASTE_W}" stroke="{POL}" stroke-width="6" stroke-linejoin="round"/>']
    for k, (a0, a1, rr, col, w) in enumerate([(200, 330, 0.85, PASTE_T, 16), (20, 150, 0.8, PASTE_T, 14),
                                             (230, 300, 0.55, PASTE_L, 9), (40, 120, 0.5, PASTE_L, 8)]):
        r0 = NR * rr
        ax0, ay0 = x + r0 * math.cos(math.radians(a0)), y + r0 * math.sin(math.radians(a0))
        ax1, ay1 = x + r0 * math.cos(math.radians(a1)), y + r0 * math.sin(math.radians(a1))
        o.append(f'<path d="M{ax0:.1f} {ay0:.1f} A {r0:.1f} {r0:.1f} 0 0 1 {ax1:.1f} {ay1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="{x-48:.1f}" cy="{y-70:.1f}" rx="26" ry="12" fill="#ffffff" stroke="none" opacity="0.9" transform="rotate(-30 {x-48:.1f} {y-70:.1f})"/>')
    # scraped groove after Grumpo's scoop
    if t >= T_SCOOP:
        o.append(f'<path d="M{x-62:.1f} {y-98:.1f} Q {x:.1f} {y-122:.1f} {x+64:.1f} {y-96:.1f}" fill="none" stroke="#d6e6f0" stroke-width="22" stroke-linecap="round"/>'
                 f'<path d="M{x-62:.1f} {y-104:.1f} Q {x:.1f} {y-128:.1f} {x+64:.1f} {y-102:.1f}" fill="none" stroke="{POL}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g></g>')
    # eyes peeking through
    if c > 0.7:
        bl = T_BLINK <= t < T_BLINK + 0.14 or 15.8 <= t < 15.94
        sulk = t >= 16.7
        lx = -0.6 if t < T_LOOKN + 0.6 else -0.8
        ex, ey = x + lx * 6, y - 8
        if bl:
            o.append(f'<path d="M{ex-26:.1f} {ey:.1f} h18 M{ex+8:.1f} {ey:.1f} h18" stroke="#2a1a10" stroke-width="5" stroke-linecap="round"/>')
        else:
            o.append(f'<ellipse cx="{ex-17:.1f}" cy="{ey:.1f}" rx="7.5" ry="10" fill="#2a1a10"/><ellipse cx="{ex+17:.1f}" cy="{ey:.1f}" rx="7.5" ry="10" fill="#2a1a10"/>'
                     f'<circle cx="{ex-15:.1f}" cy="{ey-4:.1f}" r="2.6" fill="#fff"/><circle cx="{ex+19:.1f}" cy="{ey-4:.1f}" r="2.6" fill="#fff"/>')
            if sulk:
                o.append(f'<path d="M{ex-30:.1f} {ey-22:.1f} l18 8 M{ex+30:.1f} {ey-22:.1f} l-18 8" stroke="#2a1a10" stroke-width="5" stroke-linecap="round"/>')
    return "".join(o)


def coat_drips(n, t):
    hit = T_SLAM + 0.07
    if t < hit + 0.4:
        return ""
    o = []
    for k, (dx, t0) in enumerate([(-60, 12.6), (40, 13.3), (-20, 16.1), (70, 17.2)]):
        if t0 <= t < t0 + 0.9:
            p = seg(t, t0, t0 + 0.9)
            yy = n["y"] + NR * 1.05 + 120 * p * p
            o.append(f'<ellipse cx="{n["x"]+dx:.1f}" cy="{yy:.1f}" rx="{9-3*p:.1f}" ry="{11:.1f}" fill="{PASTE_W}" stroke="{POL}" stroke-width="3" opacity="{1-max(0,p-0.75)/0.25:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- tube + cap
def tube_state(t, g, n):
    ts = {"x": 540.0, "y": 1655.0, "rot": 0.0, "L": 170.0, "flat": 0.0, "roll": 0.0, "cap": True, "sy": 1.0, "wob": 0.0}
    if t < T_TUG0:
        return ts
    if t < T_LETGO:
        ga, nl = g["hands"][1], n["hands"][0]
        ts["x"], ts["y"] = (ga[0] + nl[0]) / 2, (ga[1] + nl[1]) / 2 + 4
        ts["L"] = 170 + (nl[0] - ga[0] - 83)
        ts["wob"] = 0.4 * seg(t, T_TUG0, T_LETGO)
        return ts
    if t < T_POP + 1.1 or t < T_GRAB_N:
        hb = g["hands"][1]
        p = eio(seg(t, T_LETGO + 0.25, T_SQ0))
        ts["rot"] = 60 * p
        ts["x"], ts["y"] = hb[0] + 28 * p, hb[1] + 36 * p
        k = t - T_LETGO
        ts["L"] = 170 + 80 * math.exp(-k * 7) * math.cos(k * 26)
        ts["flat"] = 0.8 * eio(seg(t, T_SQ0, T_POP)) if t < T_POP + 0.2 else 0.8
        ts["cap"] = t < T_POP
        return ts
    ts["cap"] = False
    ts["flat"] = 0.55
    if t < T_PLACE_N:
        nl = n["hands"][0]
        p = eio(seg(t, T_GRAB_N, T_PLACE_N))
        ts["rot"] = lerp(60, 0, p)
        ts["x"], ts["y"] = nl[0] + 72 * p, nl[1] + 8 * p
        return ts
    if t < T_GRAB_G:
        ts["x"], ts["y"] = 640.0, 1660.0
        ts["roll"] = ROLL_MAX * eio(seg(t, T_ROLL0, T_ROLL1))
        if T_ROLL0 <= t < T_ROLL1:
            ts["wob"] = 0.2
        return ts
    ts["roll"] = ROLL_MAX
    if t < T_PLACE_G:
        hb = g["hands"][1]
        ts["x"], ts["y"] = hb[0], hb[1] + 8
        return ts
    ts["x"], ts["y"] = 430.0, 1668.0
    if t >= T_SLAM:
        ts["flat"] = 1.0
        ts["sy"] = 0.55
    return ts


def cap_state(t):
    if t < T_POP:
        return None
    tip = (560.0, 1600.0)
    if t < T_BOUNCE:
        p = seg(t, T_POP, T_BOUNCE)
        return lerp(tip[0], 612, p), lerp(tip[1], 1684, p), 700 * p
    if t < T_BONK:
        p = seg(t, T_BOUNCE, T_BONK)
        return lerp(612, 690, p), lerp(1684, 1392, p) - 60 * math.sin(math.pi * p), 700 + 900 * p
    if t < T_CAPIN:
        p = seg(t, T_BONK, T_CAPIN)
        return lerp(690, 572, p), lerp(1392, 1748, p) - 150 * 4 * p * (1 - p), 1600 + 800 * p
    return 572, 1748, 90


# ---------------------------------------------------------------- jet
def jet(t, ts):
    if not (T_SLAM <= t < T_JET1 + 0.1):
        return ""
    tip = (ts["x"] + 85 + 4, ts["y"] - 4)
    end = (NCX - 70, NCY + 18)
    ctrl = (640, 1545)
    h = cl(seg(t, T_SLAM, T_SLAM + 0.08))
    s0 = eio(seg(t, T_JET1 - 0.25, T_JET1 + 0.1))
    pts = []
    N = 26
    for i in range(N + 1):
        u = lerp(s0, h, i / N)
        x = (1 - u) ** 2 * tip[0] + 2 * (1 - u) * u * ctrl[0] + u * u * end[0]
        y = (1 - u) ** 2 * tip[1] + 2 * (1 - u) * u * ctrl[1] + u * u * end[1]
        y += 5 * math.sin(u * 20 - t * 40)
        pts.append((x, y))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    w = 46 * (1 - 0.6 * seg(t, T_JET1 - 0.4, T_JET1))
    return (f'<path d="{d}" fill="none" stroke="{POL}" stroke-width="{w+10:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{PASTE_W}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{PASTE_T}" stroke-width="{w*0.28:.1f}" stroke-linecap="round" stroke-dasharray="40 26" stroke-dashoffset="{-t*900:.0f}"/>'
            f'<path d="{d}" fill="none" stroke="{PASTE_L}" stroke-width="{w*0.12:.1f}" stroke-linecap="round" transform="translate(0 {-w*0.28:.1f})" opacity="0.9"/>')


def jet_spray(t):
    """paste droplets flying off at the impact."""
    hit = T_SLAM + 0.07
    if not (hit <= t < hit + 0.7):
        return ""
    p = seg(t, hit, hit + 0.7)
    o = []
    rnd = random.Random(80)
    for k in range(12):
        a = math.radians(rnd.uniform(-170, 10))
        sp = rnd.uniform(160, 330)
        x = NCX - 80 + math.cos(a) * sp * p
        y = NCY + math.sin(a) * sp * p + 380 * p * p
        r = rnd.uniform(7, 14) * (1 - 0.4 * p)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{PASTE_W}" stroke="{POL}" stroke-width="3" opacity="{1-max(0,p-0.7)/0.3:.2f}"/>')
    return "".join(o)


def foam(t, mx, my):
    if not (T_SCRUB0 + 0.1 <= t < T_GRIN + 0.25):
        return ""
    k = seg(t, T_SCRUB0 + 0.1, T_SCRUB0 + 0.9)
    fade = 1 - seg(t, T_GRIN, T_GRIN + 0.25)
    o = []
    rnd = random.Random(7)
    for i in range(14):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(36, 74) * (0.6 + 0.4 * k)
        x = mx + math.cos(a) * rr * 1.25
        y = my + math.sin(a) * rr * 0.55 + 2 * math.sin(t * 20 + i)
        r = rnd.uniform(9, 20) * k * (1 + 0.15 * math.sin(t * 13 + i))
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#ffffff" stroke="{POL}" stroke-width="2.5" opacity="{fade:.2f}"/>')
    # bubbles floating up
    for i in range(5):
        q = ((t - T_SCRUB0) * 0.9 + i / 5) % 1
        x = mx - 50 + i * 26 + 8 * math.sin(t * 3 + i)
        y = my - 30 - q * 160
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7+5*q:.1f}" fill="#e8f8ff" fill-opacity="0.6" stroke="#8fc8e8" stroke-width="2.5" opacity="{(1-q)*fade:.2f}"/>')
    return "".join(o)


def sulk_bubble(t, n):
    if not (T_BUB0 <= t < T_BUBPOP + 0.25):
        return ""
    x, y = n["x"] + 2, n["y"] + 34
    if t < T_BUBPOP:
        r = 6 + 40 * eio(seg(t, T_BUB0, T_BUBPOP))
        return (f'<circle cx="{x:.1f}" cy="{y+r*0.6:.1f}" r="{r:.1f}" fill="#ffffff" fill-opacity="0.75" stroke="{POL}" stroke-width="3.5"/>'
                f'<ellipse cx="{x-r*0.35:.1f}" cy="{y+r*0.25:.1f}" rx="{r*0.22:.1f}" ry="{r*0.12:.1f}" fill="#ffffff"/>')
    p = seg(t, T_BUBPOP, T_BUBPOP + 0.25)
    return burst_lines(x, y + 28, p, 20, 70, 8, "#ffffff", 5)


# ---------------------------------------------------------------- screen-space splat on the mirror
def splat_shape(cx, cy, s, t):
    rnd = random.Random(5)
    pts = []
    for k in range(18):
        a = 2 * math.pi * k / 18
        rr = (76 + rnd.uniform(-10, 18) + (30 if k % 4 == 1 else 0)) * s
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.86))
    d = "M" + " ".join(f"{'L' if i else ''}{a:.1f} {b:.1f}" for i, (a, b) in enumerate(pts)) + "Z"
    return d


def mirror_splat(t, fly_from):
    o = []
    if T_FLICK <= t < T_HIT and fly_from is not None:
        p = seg(t, T_FLICK, T_HIT)
        x = lerp(fly_from[0], SPLAT[0], p)
        y = lerp(fly_from[1], SPLAT[1], p) - 140 * math.sin(math.pi * p)
        sc = lerp(1.2, 3.6, p ** 1.6)
        o.append(paste_swirl(x, y, 1.0, sc, 400 * p))
    if t >= T_HIT:
        k = t - T_HIT
        s = 1.35 * (1 + 0.3 * math.exp(-k * 10) * math.cos(k * 30))
        slide = 20 * seg(t, T_HIT + 0.3, 9.6) + 1250 * seg(t, 9.6, 11.3) ** 2.2
        cx, cy = SPLAT[0], SPLAT[1] + slide
        d = splat_shape(cx, cy, s, t)
        # drips running down the glass
        for i, (dx, L0, sp) in enumerate([(-40, 60, 34), (18, 90, 46), (56, 40, 22)]):
            L = L0 + sp * min(k, 6)
            o.append(f'<path d="M{cx+dx:.1f} {cy+40:.1f} V{cy+40+L:.1f}" stroke="{POL}" stroke-width="{26-i*4}" stroke-linecap="round"/>'
                     f'<path d="M{cx+dx:.1f} {cy+40:.1f} V{cy+40+L:.1f}" stroke="{PASTE_W}" stroke-width="{18-i*4}" stroke-linecap="round"/>')
        o.append(f'<path d="{d}" fill="{PASTE_W}" stroke="{POL}" stroke-width="7" stroke-linejoin="round"/>')
        o.append(f'<path d="M{cx-58:.1f} {cy+6:.1f} Q {cx-10:.1f} {cy+40:.1f} {cx+56:.1f} {cy+2:.1f}" fill="none" stroke="{PASTE_T}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M{cx-40:.1f} {cy-30:.1f} Q {cx+4:.1f} {cy-6:.1f} {cx+44:.1f} {cy-34:.1f}" fill="none" stroke="{PASTE_L}" stroke-width="10" stroke-linecap="round"/>'
                 f'<ellipse cx="{cx-34:.1f}" cy="{cy-44:.1f}" rx="20" ry="9" fill="#ffffff" opacity="0.95" transform="rotate(-20 {cx-34:.1f} {cy-44:.1f})"/>')
        if k < 0.35:
            o.append(burst_lines(cx, cy, k / 0.35, 90, 190, 12, "#ffffff", 8))
    return "".join(o)


def glass():
    """faint mirror reflections (we are looking out of the mirror)."""
    return ('<path d="M-40 1480 L180 1260 L230 1260 L10 1480Z" fill="#ffffff" opacity="0.10"/>'
            '<path d="M60 1560 L300 1320 L330 1320 L90 1560Z" fill="#ffffff" opacity="0.08"/>'
            '<path d="M900 1920 L1100 1720 L1100 1790 L970 1920Z" fill="#ffffff" opacity="0.09"/>')


# ---------------------------------------------------------------- camera
CK = [(0.0, (540, 1430, 1.7)), (1.1, (540, 1440, 1.74)), (2.5, (470, 1440, 1.8)), (3.8, (490, 1440, 1.85)),
      (4.1, (560, 1440, 1.7)), (4.6, (600, 1430, 1.78)), (5.4, (600, 1450, 1.72)), (7.2, (660, 1480, 1.95)),
      (8.1, (640, 1450, 1.8)), (8.6, (560, 1420, 1.62)), (9.6, (540, 1420, 1.62)), (10.6, (500, 1430, 1.65)),
      (11.1, (520, 1350, 1.45)), (11.6, (560, 1430, 1.55)), (12.4, (580, 1430, 1.62)), (13.1, (470, 1450, 1.85)),
      (13.8, (570, 1430, 1.7)), (14.9, (570, 1410, 1.62)), (15.4, (430, 1440, 1.95)), (16.6, (460, 1430, 1.8)),
      (17.3, (550, 1430, 1.7)), (DUR, (550, 1430, 1.72))]
SHAKES = [(T_SLAP, 6, 0.2), (T_POP, 6, 0.25), (T_BONK, 8, 0.3), (T_HIT, 14, 0.4), (T_PLACE_G, 5, 0.2),
          (T_SLAM, 22, 0.55), (T_HOPB1, 5, 0.2)]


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


def to_screen(p, cam):
    cx, cy, z = cam
    return 540 + z * (p[0] - cx), 960 + z * (p[1] - cy)


def paste_counter(t):
    if t < T_EXT1:
        v, b = "5%", None
    elif t < T_SLAM:
        v, b = "1%", T_EXT1
    else:
        v, b = "0%", T_SLAM
    return counter(t, v, "PASTE LEFT", bump_t=b)


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    ts = tube_state(t, g, n)
    cam = camera(t)
    L = [back_wall(t)]
    # characters behind the counter
    L.append(draw_nibbo(ctx, n, t))
    L.append(coat(n, t))
    L.append(coat_drips(n, t))
    L.append(sulk_bubble(t, n))
    if g["layer"] == "back":
        L.append(draw_grumpo(ctx, g, t))
    L.append(counter_top(t))
    cs = cap_state(t)
    if cs and t >= T_CAPIN:
        L.append(cap_svg(cs[0], cs[1], cs[2]))
    # objects on the counter
    gb = g_brush(t, g)
    gpaste = ""
    hx, hy = brush_head(gb[0], gb[1], gb[2], gb[3])
    if T_SCOOP <= t < T_SCRUB0 - 0.05:
        gpaste = paste_mound(hx, hy + 4, 1.0)
    nb = n_brush(t, n)
    on_counter_tube = T_PLACE_N <= t < T_GRAB_G or t >= T_PLACE_G
    if on_counter_tube:
        L.append(tube(ts["x"], ts["y"], ts["rot"], ts["L"], ts["flat"], ts["roll"], ts["cap"], ts["sy"], ts["wob"]))
    if t < T_BRUSH_DOWN or t >= T_PICK:
        pass
    else:
        L.append(toothbrush(gb[0], gb[1], gb[2], gb[3], "#ff6fa8"))
    # Nibbo's arms + brush
    if n["hands"]:
        L.append(arms_only(n["x"], n["y"], NR, n["hands"], NS, 9))
    if nb:
        L.append(toothbrush(nb[0], nb[1], nb[2], nb[3], "#4fb6ff"))
        bx, by = brush_head(nb[0], nb[1], nb[2], nb[3])
        amt = 0.0
        if 7.4 <= t < T_FLICK:
            amt = eio(seg(t, 7.4, T_EXT1))
        if amt > 0:
            if t < T_EXT1:
                tip = (ts["x"] + ts["L"] / 2 + 6, ts["y"] - 2)
                L.append(f'<path d="M{tip[0]:.1f} {tip[1]:.1f} Q {tip[0]+30:.1f} {tip[1]-30:.1f} {bx:.1f} {by-10:.1f}" fill="none" stroke="{POL}" stroke-width="20" stroke-linecap="round"/>'
                         f'<path d="M{tip[0]:.1f} {tip[1]:.1f} Q {tip[0]+30:.1f} {tip[1]-30:.1f} {bx:.1f} {by-10:.1f}" fill="none" stroke="{PASTE_W}" stroke-width="13" stroke-linecap="round"/>'
                         f'<path d="M{tip[0]:.1f} {tip[1]:.1f} Q {tip[0]+30:.1f} {tip[1]-30:.1f} {bx:.1f} {by-10:.1f}" fill="none" stroke="{PASTE_T}" stroke-width="4" stroke-linecap="round" stroke-dasharray="12 10" stroke-dashoffset="{-t*200:.0f}"/>')
            L.append(paste_swirl(bx, by + 4, amt, 1.0, nb[2] * 0.3))
    if n["hands"]:
        L.append(hands_only(n["hands"], NB, 13))
    # tube in hands
    if not on_counter_tube:
        L.append(tube(ts["x"], ts["y"], ts["rot"], ts["L"], ts["flat"], ts["roll"], ts["cap"], ts["sy"], ts["wob"]))
    # Grumpo (arms, brush, hands)
    if g["layer"] == "back":
        L.append(grumpo_arms(g))
    else:
        L.append(grumpo_arms(g))
        L.append(draw_grumpo(ctx, g, t))
    if t < T_BRUSH_DOWN or t >= T_PICK:
        L.append(toothbrush(gb[0], gb[1], gb[2], gb[3], "#ff6fa8"))
        L.append(gpaste)
    L.append(grumpo_hands(g))
    L.append(foam(t, g["x"] + 14, g["y"] + 68))
    L.append(faucet(t))
    if cs and t < T_CAPIN:
        L.append(cap_svg(cs[0], cs[1], cs[2]))
    L.append(jet(t, ts))
    L.append(jet_spray(t))

    FX = []
    FX.append(burst_lines(548, 1650, seg(t, T_SLAP, T_SLAP + 0.25), 30, 100, 10, "#fff6a8", 6))
    FX.append(bolt(GCX + 70, GCY + 5, NCX - 45, NCY - 8, seg(t, 0.45, 1.1), t))
    if T_TUG0 + 0.2 <= t < T_LETGO:
        FX.append(sweat(GCX + 100, GCY - 70, ((t - T_TUG0) * 2.2) % 1, 0.9))
    FX.append(burst_lines(ts["x"], ts["y"], seg(t, T_LETGO, T_LETGO + 0.3), 40, 120, 8, "#ffffff", 6))
    if T_SQ0 + 0.2 <= t < T_POP:
        FX.append(sweat(GCX - 104, GCY - 60, ((t - T_SQ0) * 2.5) % 1, 0.9))
        FX.append(sweat(GCX + 108, GCY - 76, ((t - T_SQ0) * 2.5 + 0.5) % 1, 0.8))
    if T_POP <= t < T_POP + 0.45:
        p = seg(t, T_POP, T_POP + 0.45)
        FX.append(f'<circle cx="{562+30*p:.1f}" cy="{1606+40*p:.1f}" r="{10+26*p:.1f}" fill="#f2f6ff" stroke="#aab8cc" stroke-width="4" opacity="{1-p:.2f}"/>')
    FX.append(burst_lines(612, 1684, seg(t, T_BOUNCE, T_BOUNCE + 0.2), 14, 50, 6, "#fff6a8", 4))
    FX.append(impact(690, 1392, seg(t, T_BONK, T_BONK + 0.35)))
    if T_BONK + 0.1 <= t < T_SNATCH0 + 0.1:
        FX.append(stars_ring(n["x"], n["y"] - NR - 18, t, 80))
    FX.append(symbol(GCX + 30, GCY - GR - 60, "?", seg(t, T_GRAB_N + 0.05, T_GRAB_N + 0.7)))
    if T_ROLL0 <= t < T_ROLL1:
        FX.append(speed_lines(ts["x"] - 70 + ROLL_MAX * 130 * seg(t, T_ROLL0, T_ROLL1), 1650, 0, 0.5))
    if 7.0 <= t < 7.4:
        FX.append(f'<ellipse cx="{ts["x"]+92:.1f}" cy="{ts["y"]-2:.1f}" rx="{4+10*seg(t,7.0,7.4):.1f}" ry="{4+7*seg(t,7.0,7.4):.1f}" fill="#ffffff" stroke="{POL}" stroke-width="3"/>')
    if nb:
        bx, by = brush_head(nb[0], nb[1], nb[2], nb[3])
        FX.append(glint(bx + 4, by - 52, seg(t, T_EXT1, T_EXT1 + 0.5), 0.9))
        FX.append(glint(bx - 30, by - 30, seg(t, T_EXT1 + 0.15, T_EXT1 + 0.6), 0.6))
    FX.append(burst_lines(730, 1540, seg(t, T_FLICK, T_FLICK + 0.25), 20, 70, 8, "#fff6a8", 5))
    FX.append(symbol(NCX + 10, NCY - NR - 70, "!", seg(t, T_HIT + 0.05, T_HIT + 0.6)))
    FX.append(burst_lines(430, 1668, seg(t, T_PLACE_G, T_PLACE_G + 0.25), 30, 90, 8, "#fff6a8", 5))
    if T_JUMP <= t < T_SLAM:
        FX.append(speed_lines(g["x"], g["y"] - 60, 90, 0.6 * seg(t, T_JUMP + 0.3, T_SLAM)))
    FX.append(impact(440, 1676, seg(t, T_SLAM, T_SLAM + 0.4), "#ffffff"))
    FX.append(burst_lines(NCX - 80, NCY + 10, seg(t, T_SLAM + 0.07, T_SLAM + 0.45), 90, 220, 12, "#ffffff", 9))
    if T_HOPB1 <= t < T_LOOKN:
        hx2, hy2 = brush_head(gb[0], gb[1], gb[2], gb[3])
        if t >= 13.25:
            FX.append(glint(hx2, hy2 - 10, seg(t, 13.25, 13.6), 0.45))
    FX.append(symbol(GCX + 20, GCY - GR - 60, "!", seg(t, T_IDEA, T_IDEA + 0.6), "#ffcf3a"))
    FX.append(glint(GCX + 70, GCY - 70, seg(t, T_IDEA + 0.05, T_IDEA + 0.45), 0.8))
    if T_GRIN <= t:
        FX.append(glint(GCX - 20, GCY + 70, seg(t, T_GRIN + 0.05, T_GRIN + 0.55), 1.0))
        FX.append(glint(GCX + 40, GCY + 62, seg(t, T_GRIN + 0.3, T_GRIN + 0.8), 0.7))
        FX.append(glint(GCX + 10, GCY + 76, seg(t, 17.7, 18.2), 0.8))
    L += FX

    cx, cy, z = cam
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    # screen-space: the swirl flying at the mirror + the splat on the glass
    fly_from = None
    if T_FLICK <= t < T_HIT:
        nb0 = n_brush(T_FLICK, n_state(T_FLICK))
        fly_from = to_screen(brush_head(nb0[0], nb0[1], nb0[2], nb0[3]), camera(T_FLICK))
    light = (f'<rect width="{W}" height="{H}" fill="#ffd9a8" opacity="0.06"/>'
             f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + glass() + mirror_splat(t, fly_from) + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Toothpaste war:", "LAST SQUEEZE!"), paste_counter(t))


# ---------------------------------------------------------------- sound
def build_sfx():
    k = 0
    while k * 2.6 + 0.57 < DUR:
        sfx(k * 2.6 + 0.57, "drip", 0.28, 1.0 + 0.05 * (k % 3))
        k += 1
    sfx(0.4, "tweet", 0.18, 1.2); sfx(6.8, "tweet", 0.15, 1.3)
    # 0: slap + tug of war
    sfx(0.05, "whoosh", 0.45, 1.3)
    sfx(T_SLAP, "slap", 1.0, 1.0); sfx(T_SLAP + 0.02, "slap", 0.7, 1.25)
    sfx(0.5, "zap", 0.5, 1.0); sfx(0.6, "grumble", 0.55, 1.0)
    sfx(T_TUG0, "stretch", 0.8, 1.0); sfx(1.6, "stretch", 0.6, 1.25)
    sfx(1.3, "strain", 0.5, 1.0); sfx(1.85, "squeak", 0.4, 1.4)
    sfx(T_LETGO, "snap", 0.9, 1.0); sfx(T_LETGO + 0.02, "twang", 0.7, 1.0)
    sfx(T_LETGO + 0.06, "boing", 0.5, 1.1); sfx(T_LETGO + 0.08, "yelp", 0.5, 0.9)
    sfx(2.45, "innocent_whistle", 0.5, 1.1)
    # 1: Grumpo squeezes -> pfft, cap ricochet
    sfx(2.7, "whoosh", 0.4, 1.1)
    sfx(T_SQ0, "strain", 0.8, 0.8); sfx(3.35, "strain", 0.75, 0.9)
    sfx(3.0, "crinkle", 0.5, 1.2); sfx(3.5, "rub_squeak", 0.5, 1.0)
    sfx(T_POP, "cork_pop", 1.0, 1.0); sfx(T_POP + 0.03, "pfft", 0.9, 1.0)
    sfx(3.98, "laugh", 0.35, 1.9)
    sfx(T_BOUNCE, "tink", 0.8, 1.2)
    sfx(T_BONK, "bonk", 1.0, 1.1); sfx(T_BONK + 0.15, "tweet", 0.5, 1.1)
    sfx(T_CAPIN, "tink", 0.6, 1.5); sfx(T_CAPIN + 0.12, "clank", 0.3, 1.6)
    sfx(4.5, "blip_down", 0.4, 0.9)
    # 2: Nibbo's perfect roll
    sfx(T_SNATCH0, "zip", 0.7, 1.0); sfx(T_SNATCH0 + 0.02, "stretch", 0.4, 1.5)
    sfx(T_GRAB_N, "squeak", 0.5, 1.6)
    sfx(5.5, "whoosh", 0.4, 1.3); sfx(T_PLACE_N, "tap", 0.5, 1.0)
    for tt in (6.0, 6.6, 7.1):
        sfx(tt, "crinkle", 0.5, 1.1)
    sfx(6.3, "rub_squeak", 0.3, 1.3); sfx(6.9, "rub_squeak", 0.3, 1.4)
    sfx(7.4, "squirt", 0.8, 1.1); sfx(7.7, "squish", 0.6, 1.2)
    sfx(T_EXT1, "ding", 0.8, 1.3); sfx(T_EXT1 + 0.05, "shine", 0.5, 1.1)
    sfx(T_LIFT0, "whoosh", 0.3, 1.4); sfx(8.3, "inhale", 0.4, 1.4)
    sfx(8.1, "sneak", 0.4, 1.0)
    sfx(T_FLICK, "sproing", 0.8, 1.1); sfx(T_FLICK + 0.04, "whoosh", 0.8, 0.8)
    sfx(T_HIT, "splat", 1.2, 1.0); sfx(T_HIT + 0.02, "squish", 0.7, 0.9); sfx(T_HIT + 0.03, "glass_clang", 0.25, 1.5)
    sfx(T_LAUGH0 + 0.05, "laugh", 0.8, 0.7); sfx(9.45, "laugh", 0.6, 0.75)
    sfx(9.3, "grumble", 0.45, 1.6)
    # 3: belly slam
    sfx(9.95, "whoosh", 0.5, 1.2); sfx(T_GRAB_G, "zip", 0.5, 0.9)
    sfx(T_PLACE_G, "slap", 0.8, 0.9); sfx(T_BRUSH_DOWN, "tap", 0.5, 1.2)
    sfx(T_CROUCH, "strain", 0.5, 0.9)
    sfx(T_JUMP, "boing", 0.8, 0.8); sfx(T_JUMP + 0.02, "whoosh", 0.6, 0.9)
    sfx(11.15, "fall_whistle", 0.45, 1.0)
    sfx(T_SLAM, "thud", 1.2, 0.9); sfx(T_SLAM, "goo_boom", 0.8, 1.1)
    sfx(T_SLAM + 0.02, "squirt", 1.0, 0.7); sfx(T_SLAM + 0.04, "spray", 0.7, 0.9)
    sfx(T_SLAM + 0.07, "splat", 1.0, 0.8); sfx(11.9, "squish", 0.6, 0.8)
    sfx(12.0, "bubbles", 0.35, 1.2)
    sfx(T_HOPB0, "hop", 0.5, 1.0); sfx(T_HOPB1, "thud", 0.5, 1.2)
    # 4: empty brush, scoop, brushing
    sfx(T_PICK, "tap", 0.4, 1.1); sfx(13.3, "blip_down", 0.6, 0.9); sfx(13.4, "blow", 0.4, 0.8)
    sfx(T_BLINK, "blip", 0.5, 1.6)
    sfx(T_IDEA, "ding", 0.7, 1.0); sfx(T_IDEA + 0.1, "laugh", 0.4, 0.65)
    sfx(T_SW0, "whoosh", 0.5, 1.1); sfx(T_SCOOP, "rub_squeak", 0.8, 1.0); sfx(T_SCOOP + 0.02, "squish", 0.6, 1.1)
    sfx(T_SW1, "whoosh", 0.4, 1.3)
    sfx(T_SCRUB0, "scrub", 0.9, 1.0); sfx(15.5, "bubbles", 0.4, 1.3)
    sfx(T_GRIN, "shine", 0.9, 1.0); sfx(T_GRIN + 0.03, "ding", 0.8, 1.5); sfx(16.85, "tink", 0.5, 2.0)
    sfx(T_BUB0, "inflate", 0.4, 1.6); sfx(T_BUBPOP, "pop", 0.9, 1.0)
    sfx(17.85, "grumble", 0.4, 1.7)
    sfx(18.1, "laugh", 0.4, 0.75)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
