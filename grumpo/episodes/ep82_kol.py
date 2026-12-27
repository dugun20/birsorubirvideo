"""Grumpo & Nibbo — Episode 82: Grumpo won't share the controller (gaming den at night, 60 fps).

Grumpo sits in a beanbag under a wall-mounted TV, playing a racing game with the ONLY controller.
Nibbo wants a turn. 1 thing, 2 people. Structure K (stealth / sneaking in), ending: the prize is worthless.
  0. Nibbo lunges for the pad - Grumpo swings it away without even looking; Nibbo face-plants into the
     beanbag and boings out.
  1. Nibbo tiptoes behind the beanbag, rises behind Grumpo and stretches one long arm toward the pad...
     the game swerves: GAMER LEAN left, then a huge lean right that swats Nibbo onto the window glass.
  2. Nibbo hides under an empty pizza box and scoots closer (freezes when Grumpo glances). Grumpo gropes
     the box for a slice, lifts it: Nibbo's grin. Lid slammed, box flicked away - crash + pillow burst offscreen.
  3. Nibbo returns with a feather stuck on his head: tickle attack. Grumpo bursts out laughing, the pad flies,
     Nibbo catches it. Victory!
  4. Nibbo presses START... LOW BATTERY icon, beep beep, the pad dies. Shake -> lid pops, two dead AA
     batteries drop out. Each grabs one, nose to nose glare... then both spot the TV REMOTE (with batteries)
     on the cabinet and leap for it - freeze.
Hook: "Grumpo won't share" / "THE CONTROLLER!"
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



def g_face3(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    """extra Grumpo faces for this episode: focus (gamer tongue), suppress (holding a laugh)."""
    ink = INK
    base = "#9466e0"
    if kind not in ("focus", "suppress"):
        return g_face2(x, y, s, rot, sx, sy, kind, t, look)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    if kind == "focus":
        o.append(cover + f'<ellipse cx="-38" cy="16" rx="21" ry="23" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="23" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*9:.1f}" cy="{18+ly*9:.1f}" r="9" fill="{ink}"/><circle cx="{36+lx*9:.1f}" cy="{18+ly*9:.1f}" r="9" fill="{ink}"/>'
                 f'<circle cx="{-33+lx*9:.1f}" cy="{14+ly*9:.1f}" r="3" fill="#bff4ff"/><circle cx="{39+lx*9:.1f}" cy="{14+ly*9:.1f}" r="3" fill="#bff4ff"/>'
                 f'<path d="M-62 2 h48 v-14 h-48z M14 2 h48 v-14 h-48z" fill="{base}"/>'
                 f'<path d="M-76 -32 L -18 -6 M76 -32 L 18 -6" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-30 74 q30 -14 60 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-30 74 q-6 18 6 22 q12 2 10 -16" fill="#ff7a9a" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/>')
    elif kind == "suppress":
        w = 3 * math.sin(t * 46)
        o.append(cover + f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<circle cx="-62" cy="66" r="{17+2*math.sin(t*30):.1f}" fill="#b48af2" stroke="{ink}" stroke-width="4"/><circle cx="62" cy="66" r="{17+2*math.sin(t*30+1):.1f}" fill="#b48af2" stroke="{ink}" stroke-width="4"/>'
                 f'<path d="M-34 {72+w:.1f} q8 -8 17 0 t17 0 t17 0 t17 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ================================================================ EPISODE 82
FLOOR = 1716.0                 # wall/floor seam
CONTACT = 1900.0
GPIV = (700.0, 1880.0)         # Grumpo sits in the beanbag; leans pivot here
GLEN = 110.0
NX0, NY0 = 900.0, 1788.0
TV = (220.0, 1090.0, 580.0, 1340.0)        # frame
SCR = (238.0, 1106.0, 562.0, 1324.0)       # screen
REMOTE = (530.0, 1566.0)

# ---------------------------------------------------------------- timeline
T_LUNGE0, T_SWING, T_PLANT, T_BOING = 0.2, 0.5, 0.72, 0.95
T_LAND0 = 1.35
T_SNEAK0, T_BEHIND = 2.0, 3.25
T_RISE1, T_ARM0, T_ARM1 = 3.85, 3.9, 4.55
T_LEANL0, T_LEANL1 = 4.55, 4.8
T_LEANR0, T_WHACK = 5.15, 5.33
T_GLASS, T_SLIDE1, T_DROP1 = 5.75, 6.7, 7.0
T_IDEA1 = 7.15
T_HOPB0, T_HOPB1 = 7.3, 7.65
T_LIFTBOX, T_UNDER = 7.88, 8.1
HOPS = [(8.2, 925.0), (8.62, 890.0), (9.65, 855.0), (10.05, 820.0)]
T_GLANCE0, T_GLANCE1 = 8.95, 9.5
T_GROPE0, T_GROPE1, T_LID0, T_LID1 = 10.35, 10.72, 10.75, 10.98
T_LOOKDN, T_WAVE = 11.05, 11.3
T_SLAM, T_FLICK, T_GONE, T_CRASH = 11.6, 11.8, 12.15, 12.22
T_BACK0, T_BACK1 = 12.5, 12.9
T_PLUCK, T_HOLDF = 13.0, 13.15
T_TIP0, T_TIP1 = 13.2, 13.8
T_TICK0, T_LAUGH0, T_LAUNCH = 13.8, 14.35, 14.55
T_DROPF = 14.9
T_NHOP0, T_CATCH, T_NHOP1 = 15.1, 15.45, 15.75
T_LAUGH1 = 15.15
T_MASH0, T_LOWB, T_DEAD = 16.4, 17.1, 18.0
T_SHAKE0, T_POPLID = 18.4, 19.05
T_BLAND1, T_BLAND2 = 19.45, 19.5
T_DIVE, T_GRAB = 19.7, 19.95
T_UP1, T_GLARE1 = 20.35, 21.1
T_SPOT, T_LEAP, T_FREEZE = 21.15, 21.5, 21.85

LAMP = "#ffd9a0"


def bump(t, a, b):
    p = seg(t, a, b)
    return math.sin(math.pi * p)


def kv(t, keys):
    """scalar keyframes with smoothstep."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(a, b, eio(seg(t, t0, t1)))
    return keys[-1][1]


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.55" stop-color="#0a0a1a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a1a" stop-opacity="0.45"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d4652"/><stop offset="1" stop-color="#24596a"/></linearGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4e34"/><stop offset="1" stop-color="#9a6844"/></linearGradient>'
    '<linearGradient id="nightg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141c4a"/><stop offset="1" stop-color="#3b3d8c"/></linearGradient>'
    '<linearGradient id="ledg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff4fb8"/><stop offset="0.5" stop-color="#9a6bff"/><stop offset="1" stop-color="#3fe0ff"/></linearGradient>'
    '<radialGradient id="lampglow"><stop offset="0" stop-color="#ffd9a0" stop-opacity="0.55"/><stop offset="1" stop-color="#ffd9a0" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="bbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a48"/><stop offset="1" stop-color="#e2502c"/></linearGradient>'
    '<linearGradient id="woodg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b4532"/><stop offset="1" stop-color="#55352a"/></linearGradient>'
)


# ---------------------------------------------------------------- game on the TV
LANES = [302.0, 400.0, 498.0]
LANE_KEYS = [(0.0, 1), (1.0, 1), (1.2, 0), (1.9, 0), (2.1, 1), (2.9, 1), (3.1, 2), (3.7, 2), (3.9, 1),
             (4.55, 1), (4.8, 0), (5.15, 0), (5.33, 2), (6.0, 2), (6.3, 1), (7.4, 1), (7.6, 0), (8.6, 0), (8.8, 1),
             (9.9, 1), (10.1, 2), (11.0, 2), (11.2, 1), (12.4, 1), (12.6, 0), (13.4, 0), (13.6, 1),
             (16.5, 1), (16.62, 2), (16.74, 0), (16.86, 2), (16.98, 1)]
OBST = [(1.15, 1), (2.05, 0), (3.05, 1), (3.85, 2), (4.75, 1), (5.3, 0), (5.45, 1), (6.25, 2), (7.55, 1),
        (8.75, 0), (10.05, 1), (11.15, 2), (12.55, 1), (13.55, 0), (14.6, 2), (15.3, 1), (16.0, 1), (16.9, 0)]


def car_x(t):
    return kv(t, [(a, LANES[b]) for a, b in LANE_KEYS])


def tv_light(t):
    """(color, strength) of the TV glow on the room."""
    if t < T_LOWB:
        fl = 0.5 + 0.5 * math.sin(t * 9) * math.sin(t * 3.7)
        return "#7fe0ff", 0.16 + 0.05 * fl
    if t < T_DEAD:
        on = int((t - T_LOWB) * 3.3) % 2 == 0
        return "#ff5a5a", 0.16 if on else 0.08
    return "#6f8cff", 0.07 + 0.03 * (int((t - T_DEAD) * 1.6) % 2)


def tv_screen(t):
    x0, y0, x1, y1 = SCR
    w, h = x1 - x0, y1 - y0
    cid = "tvclip"
    o = [f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6"/></clipPath><g clip-path="url(#{cid})">']
    gt = t
    if t >= T_LOWB:
        gt = T_LOWB          # game paused
    scroll = (gt * 520) % 64
    o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#4fc06a"/>')
    for k in range(6):
        yy = y0 + ((k * 50 + gt * 520 * 0.6) % 300) - 40
        o.append(f'<circle cx="{x0+26:.1f}" cy="{yy:.1f}" r="12" fill="#2f8f48"/><circle cx="{x1-24:.1f}" cy="{yy+25:.1f}" r="10" fill="#2f8f48"/>')
    o.append(f'<rect x="256" y="{y0}" width="288" height="{h}" fill="#4a4a5c"/>')
    for k in range(-1, 5):
        yy = y0 + k * 64 + scroll
        o.append(f'<rect x="248" y="{yy:.1f}" width="10" height="32" fill="#ff4a4a"/><rect x="248" y="{yy+32:.1f}" width="10" height="32" fill="#fff"/>'
                 f'<rect x="542" y="{yy:.1f}" width="10" height="32" fill="#ff4a4a"/><rect x="542" y="{yy+32:.1f}" width="10" height="32" fill="#fff"/>'
                 f'<rect x="348" y="{yy+10:.1f}" width="6" height="30" fill="#fff" opacity="0.85"/><rect x="446" y="{yy+10:.1f}" width="6" height="30" fill="#fff" opacity="0.85"/>')
    cy_car = y0 + 168
    # obstacles: cones coming down
    for tp, ln in OBST:
        yy = cy_car - (tp - gt) * 330
        if y0 - 40 < yy < y1 + 40:
            cx = LANES[ln]
            o.append(f'<path d="M{cx-16} {yy+16:.1f} L{cx} {yy-22:.1f} L{cx+16} {yy+16:.1f}Z" fill="#ff9a2a" stroke="#221c2e" stroke-width="3" stroke-linejoin="round"/>'
                     f'<path d="M{cx-9} {yy:.1f} h18" stroke="#fff" stroke-width="5"/>')
    # player car (purple)
    cx = car_x(gt)
    lean = 0.0
    if gt > 0.1:
        lean = (car_x(gt) - car_x(gt - 0.06)) * 0.35
    wob = 0.0
    if T_LAUNCH <= t < T_MASH0:
        wob = 18 * math.sin(t * 9)
        cx += 24 * math.sin(t * 3.1)
    o.append(f'<g transform="translate({cx:.1f} {cy_car:.1f}) rotate({cl(lean, -25, 25) + wob:.1f})">'
             '<rect x="-24" y="-30" width="10" height="16" rx="3" fill="#221c2e"/><rect x="14" y="-30" width="10" height="16" rx="3" fill="#221c2e"/>'
             '<rect x="-24" y="12" width="10" height="16" rx="3" fill="#221c2e"/><rect x="14" y="12" width="10" height="16" rx="3" fill="#221c2e"/>'
             '<rect x="-18" y="-36" width="36" height="70" rx="12" fill="#9466e0" stroke="#221c2e" stroke-width="4"/>'
             '<rect x="-12" y="-22" width="24" height="16" rx="5" fill="#bff4ff" stroke="#221c2e" stroke-width="3"/>'
             '<path d="M-10 18 h20" stroke="#ffd23c" stroke-width="5"/></g>')
    # HUD: hearts + coins
    hearts = 3 if t < 14.9 else (2 if t < 15.35 else 1)
    for k in range(3):
        hx = x0 + 22 + k * 30
        c = "#ff4a6a" if k < hearts else "#5a5a6a"
        o.append(f'<path d="M{hx} {y0+30} q-12 -10 -12 -18 q0 -9 9 -9 q3 0 3 4 q0 -4 3 -4 q9 0 9 9 q0 8 -12 18z" fill="{c}" stroke="#221c2e" stroke-width="2.5"/>')
    ncoins = min(5, 1 + int(gt / 3.5))
    for k in range(ncoins):
        o.append(f'<circle cx="{x1-20-k*24}" cy="{y0+20}" r="9" fill="#ffd23c" stroke="#8a5a08" stroke-width="3"/>')
    if T_LAUNCH + 0.3 <= t < T_MASH0:
        for tc in (14.9, 15.35):
            p = seg(t, tc, tc + 0.35)
            if 0 < p < 1:
                o.append(impact(cx, cy_car - 20, p, "#fff6a8"))
    # low battery overlay
    if t >= T_LOWB:
        k = seg(t, T_LOWB, T_LOWB + 0.15)
        o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#0a0a1a" opacity="{0.68*k:.2f}"/>')
        bx, by = (x0 + x1) / 2 - 6, (y0 + y1) / 2 - 6
        sc = 0.6 + 0.4 * eout(k)
        if t >= T_DEAD:
            sc *= 1 + 0.12 * bump(t, T_DEAD, T_DEAD + 0.25)
        o.append(f'<g transform="translate({bx:.1f} {by:.1f}) scale({sc:.2f})">'
                 '<rect x="-74" y="-40" width="148" height="80" rx="14" fill="none" stroke="#ffffff" stroke-width="10"/>'
                 '<rect x="78" y="-16" width="16" height="32" rx="4" fill="#ffffff"/>')
        if t < T_DEAD:
            if int((t - T_LOWB) * 3.3) % 2 == 0:
                o.append('<rect x="-62" y="-28" width="30" height="56" rx="6" fill="#ff3a3a"/>')
        else:
            if int((t - T_DEAD) * 1.6) % 2 == 0 or t < T_DEAD + 0.6:
                o.append('<path d="M-50 40 L50 -40" stroke="#ff3a3a" stroke-width="14" stroke-linecap="round"/>')
        o.append('</g>')
        # little gamepad icon under it
        o.append(f'<g transform="translate({bx:.1f} {by+74:.1f}) scale(0.32)" opacity="{k:.2f}">'
                 '<path d="M-60 -30 Q -78 -30 -82 -8 L -92 30 Q -94 48 -76 50 Q -62 50 -52 32 L -30 18 L 30 18 L 52 32 Q 62 50 76 50 Q 94 48 92 30 L 82 -8 Q 78 -30 60 -30 Z" fill="#ffffff"/></g>')
    o.append('</g>')
    # glass sheen
    o.append(f'<path d="M{x0+10} {y0+10} L{x0+90} {y0+10} L{x0+20} {y1-60}Z" fill="#ffffff" opacity="0.07"/>')
    return "".join(o)


# ---------------------------------------------------------------- room
def room(t):
    o = []
    o.append('<rect x="-600" y="600" width="2400" height="1130" fill="url(#wallg)"/>')
    # subtle wall panels
    for x in range(-200, 1400, 150):
        o.append(f'<path d="M{x} 700 V{FLOOR}" stroke="#174150" stroke-width="5" opacity="0.6"/>')
    # LED strip
    o.append('<rect x="-600" y="1028" width="2400" height="12" fill="url(#ledg)"/>'
             '<rect x="-600" y="1016" width="2400" height="40" fill="url(#ledg)" opacity="0.18"/>'
             '<rect x="-600" y="1034" width="2400" height="120" fill="url(#ledg)" opacity="0.06"/>')
    # posters (icons only)
    o.append('<g transform="translate(686 1250) scale(0.78)"><rect x="-70" y="-90" width="140" height="180" rx="8" fill="#ff5fae" stroke="#221c2e" stroke-width="7"/>'
             '<path d="M-44 -6 Q -50 -36 -24 -36 L24 -36 Q 50 -36 44 -6 L 50 26 Q 52 40 38 40 Q 28 40 22 26 L -22 26 Q -28 40 -38 40 Q -52 40 -50 26Z" fill="#3a3f52" stroke="#221c2e" stroke-width="5"/>'
             '<circle cx="24" cy="-12" r="6" fill="#5fd36a"/><path d="M-30 -14 h16 M-22 -22 v16" stroke="#fff" stroke-width="5"/></g>')
    # window with night city
    wx0, wy0, wx1, wy1 = 790, 1100, 1030, 1380
    o.append(f'<rect x="{wx0-14}" y="{wy0-14}" width="{wx1-wx0+28}" height="{wy1-wy0+28}" rx="10" fill="#e8dccb" stroke="#221c2e" stroke-width="7"/>'
             f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="url(#nightg)" stroke="#221c2e" stroke-width="5"/>')
    o.append('<circle cx="975" cy="1160" r="30" fill="#fff6d0"/><circle cx="990" cy="1150" r="26" fill="#1c2558"/>')
    for k, (sx, sy) in enumerate([(820, 1130), (870, 1180), (925, 1135), (1010, 1230), (840, 1230)]):
        tw = 0.5 + 0.5 * math.sin(t * 3 + k * 1.7)
        o.append(f'<circle cx="{sx}" cy="{sy}" r="{2.5+1.5*tw:.1f}" fill="#ffffff" opacity="{0.5+0.5*tw:.2f}"/>')
    bld = [(790, 1290, 60), (850, 1250, 50), (900, 1310, 45), (945, 1270, 55), (995, 1300, 35)]
    for bx, by, bw in bld:
        o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{wy1-by}" fill="#151a3a"/>')
        for r in range(3):
            for c in range(2):
                if (bx + r * 7 + c * 3) % 3:
                    o.append(f'<rect x="{bx+10+c*20}" y="{by+14+r*26}" width="9" height="12" fill="#ffd86a" opacity="0.85"/>')
    o.append(f'<path d="M{(wx0+wx1)/2} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2} H{wx1}" stroke="#e8dccb" stroke-width="12"/>'
             f'<path d="M{(wx0+wx1)/2} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2} H{wx1}" stroke="#221c2e" stroke-width="2" opacity="0.4"/>')
    o.append(f'<path d="M{wx0+20} {wy0+20} l60 0 l-50 120z" fill="#ffffff" opacity="0.10"/>')
    # curtains
    o.append(f'<path d="M{wx0-40} {wy0-40} h52 q-8 160 10 330 h-62z" fill="#a23a5a" stroke="#221c2e" stroke-width="6"/>'
             f'<path d="M{wx1+40} {wy0-40} h-52 q8 160 -10 330 h62z" fill="#a23a5a" stroke="#221c2e" stroke-width="6"/>'
             f'<path d="M{wx0-60} {wy0-46} H{wx1+60}" stroke="#221c2e" stroke-width="14" stroke-linecap="round"/>'
             f'<path d="M{wx0-60} {wy0-46} H{wx1+60}" stroke="#c9a46a" stroke-width="7" stroke-linecap="round"/>')
    # floor
    o.append(f'<rect x="-600" y="{FLOOR}" width="2400" height="900" fill="url(#floorg)"/>')
    for k, yy in enumerate([1760, 1820, 1900, 2000, 2120, 2260]):
        o.append(f'<path d="M-600 {yy} H1800" stroke="#5e3b27" stroke-width="4" opacity="0.6"/>')
    o.append(f'<rect x="-600" y="{FLOOR-14}" width="2400" height="18" fill="#e8dccb" stroke="#221c2e" stroke-width="4"/>')
    # rug
    o.append('<ellipse cx="720" cy="2000" rx="470" ry="118" fill="#2c3a7a" stroke="#221c2e" stroke-width="6"/>'
             '<ellipse cx="720" cy="2000" rx="400" ry="94" fill="none" stroke="#3fe0ff" stroke-width="8" opacity="0.7"/>'
             '<ellipse cx="720" cy="2000" rx="320" ry="72" fill="none" stroke="#ff5fae" stroke-width="6" opacity="0.6"/>')
    # TV cabinet
    o.append('<rect x="200" y="1574" width="400" height="150" rx="10" fill="url(#woodg)" stroke="#221c2e" stroke-width="7"/>'
             '<rect x="190" y="1562" width="420" height="22" rx="8" fill="#8a5c40" stroke="#221c2e" stroke-width="6"/>'
             '<path d="M400 1590 V1712" stroke="#221c2e" stroke-width="5"/>'
             '<rect x="222" y="1606" width="160" height="44" rx="8" fill="#e8ecf2" stroke="#221c2e" stroke-width="5"/>'
             '<rect x="232" y="1620" width="60" height="6" rx="3" fill="#9aa4b4"/>')
    led = "#3fe0ff" if t < T_DEAD else ("#3fe0ff" if int(t * 2) % 2 else "#1c4a5a")
    o.append(f'<circle cx="362" cy="1628" r="6" fill="{led}"/>')
    for k, c in enumerate(["#ff5a6e", "#3fc0ff", "#5fd36a", "#ffd23c", "#b07aff"]):
        o.append(f'<rect x="{420+k*24}" y="1612" width="18" height="88" rx="3" fill="{c}" stroke="#221c2e" stroke-width="4"/>')
    o.append('<path d="M260 1724 v18 M540 1724 v18" stroke="#221c2e" stroke-width="10" stroke-linecap="round"/>')
    # TV remote on cabinet (the stinger)
    rx, ry = REMOTE
    o.append(f'<g transform="translate({rx} {ry}) rotate(-6) scale(1.4)"><rect x="-40" y="-9" width="80" height="18" rx="8" fill="#2a2a36" stroke="#221c2e" stroke-width="4"/>'
             '<circle cx="-24" cy="0" r="5" fill="#ff3a3a"/><circle cx="-6" cy="0" r="3.5" fill="#9aa4b4"/><circle cx="6" cy="0" r="3.5" fill="#9aa4b4"/><circle cx="18" cy="0" r="3.5" fill="#9aa4b4"/></g>')
    # wall mount + TV
    x0, y0, x1, y1 = TV
    o.append(f'<rect x="{(x0+x1)/2-40}" y="{(y0+y1)/2-30}" width="80" height="60" fill="#3a3a48" stroke="#221c2e" stroke-width="5"/>')
    col, s = tv_light(t)
    o.append(f'<rect x="{x0-30}" y="{y0-30}" width="{x1-x0+60}" height="{y1-y0+60}" rx="30" fill="{col}" opacity="{s*1.4:.2f}"/>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="14" fill="#15151c" stroke="#221c2e" stroke-width="6"/>')
    o.append(tv_screen(t))
    o.append(f'<circle cx="{x1-22}" cy="{y1-8}" r="3.5" fill="#ff4a4a"/>')
    # floor lamp right
    o.append('<circle cx="1110" cy="1300" r="260" fill="url(#lampglow)"/>'
             '<path d="M1110 1340 V1730" stroke="#221c2e" stroke-width="14"/><path d="M1110 1340 V1730" stroke="#c9a46a" stroke-width="6"/>'
             '<path d="M1050 1340 L1170 1340 L1145 1240 L1075 1240Z" fill="#fff0c8" stroke="#221c2e" stroke-width="6" stroke-linejoin="round"/>'
             '<ellipse cx="1110" cy="1732" rx="50" ry="12" fill="#221c2e"/>')
    # snack props (left foreground)
    o.append('<g transform="translate(250 2045)"><ellipse cx="0" cy="16" rx="78" ry="16" fill="#1a1028" opacity="0.25"/>'
             '<path d="M-74 -10 Q -70 30 0 32 Q 70 30 74 -10Z" fill="#3fc0ff" stroke="#221c2e" stroke-width="6"/>'
             '<ellipse cx="0" cy="-10" rx="74" ry="16" fill="#2a8fd0" stroke="#221c2e" stroke-width="6"/>'
             '<path d="M-50 -14 q8 -14 18 -2 q8 -16 20 -2 q10 -14 20 0 q8 -12 18 2" fill="#ffd23c" stroke="#8a5a08" stroke-width="4"/></g>')
    o.append('<g transform="translate(400 2060)"><rect x="-20" y="-56" width="40" height="62" rx="8" fill="#5fd36a" stroke="#221c2e" stroke-width="5"/>'
             '<ellipse cx="0" cy="-56" rx="20" ry="6" fill="#cfd6de" stroke="#221c2e" stroke-width="4"/><path d="M-14 -30 h28" stroke="#fff" stroke-width="6" opacity="0.6"/></g>')
    return "".join(o)


def room_glow(t):
    col, s = tv_light(t)
    x0, y0, x1, y1 = TV
    return (f'<radialGradient id="tvg" cx="{(x0+x1)/2}" cy="{(y0+y1)/2+80}" r="720" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{col}" stop-opacity="{s:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>'
            '<rect x="-600" y="600" width="2400" height="1900" fill="url(#tvg)"/>')


# ---------------------------------------------------------------- props
def beanbag_back(t, squish=0.0):
    sq = squish
    return (f'<g transform="translate(700 1850) scale({1+0.06*sq:.3f} {1-0.08*sq:.3f})">'
            '<ellipse cx="0" cy="70" rx="230" ry="26" fill="#1a1028" opacity="0.3"/>'
            '<path d="M-215 50 Q -235 -40 -160 -90 Q -90 -150 0 -140 Q 100 -150 165 -95 Q 238 -40 215 50 Q 120 86 0 84 Q -120 86 -215 50Z" fill="url(#bbg)" stroke="#221c2e" stroke-width="7"/>'
            '<path d="M-150 -70 Q -110 -118 -40 -122" fill="none" stroke="#ffb08a" stroke-width="10" stroke-linecap="round" opacity="0.7"/>'
            '<path d="M120 -110 Q 150 -40 140 40" fill="none" stroke="#b8381c" stroke-width="5" opacity="0.6"/></g>')


def beanbag_front(t, squish=0.0):
    sq = squish
    return (f'<g transform="translate(700 1850) scale({1+0.06*sq:.3f} {1-0.08*sq:.3f})">'
            '<path d="M-200 20 Q -130 -8 -60 4 Q 0 14 60 4 Q 130 -8 200 20 Q 216 52 196 62 Q 100 90 0 88 Q -100 90 -196 62 Q -216 52 -200 20Z" fill="url(#bbg)" stroke="#221c2e" stroke-width="7"/>'
            '<path d="M-120 36 Q -60 22 -10 30" fill="none" stroke="#ffb08a" stroke-width="7" stroke-linecap="round" opacity="0.6"/>'
            '<path d="M-60 60 q60 14 120 0" fill="none" stroke="#b8381c" stroke-width="5" opacity="0.6"/></g>')


def pad(x, y, rot=0.0, s=1.0, light="#3fe0ff", lid=True):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">']
    o.append('<path d="M-60 -30 Q -78 -30 -82 -8 L -92 30 Q -94 48 -76 50 Q -62 50 -52 32 L -30 18 L 30 18 L 52 32 Q 62 50 76 50 Q 94 48 92 30 L 82 -8 Q 78 -30 60 -30 Z" '
             f'fill="#3a3f52" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append('<path d="M-70 -20 Q -40 -26 -10 -24" fill="none" stroke="#6a7088" stroke-width="5" stroke-linecap="round"/>')
    if light:
        o.append(f'<rect x="-22" y="-36" width="44" height="9" rx="4" fill="{light}" stroke="{OL}" stroke-width="3"/>')
        if light != "#2a2e3a":
            o.append(f'<rect x="-30" y="-44" width="60" height="22" rx="10" fill="{light}" opacity="0.25"/>')
    else:
        o.append(f'<rect x="-22" y="-36" width="44" height="9" rx="4" fill="#2a2e3a" stroke="{OL}" stroke-width="3"/>')
    o.append('<path d="M-56 -6 h22 M-45 -17 v22" stroke="#15151c" stroke-width="9" stroke-linecap="round"/>')
    for bx, by, c in [(48, -16, "#5fd36a"), (60, -4, "#ff5a6e"), (36, -4, "#3fc0ff"), (48, 8, "#ffd23c")]:
        o.append(f'<circle cx="{bx}" cy="{by}" r="6.5" fill="{c}" stroke="{OL}" stroke-width="2.5"/>')
    o.append('<circle cx="-18" cy="12" r="10" fill="#22252f" stroke="#15151c" stroke-width="3"/><circle cx="18" cy="12" r="10" fill="#22252f" stroke="#15151c" stroke-width="3"/>')
    if not lid:
        o.append('<rect x="-26" y="-8" width="52" height="20" rx="4" fill="#15151c"/>')
    o.append('</g>')
    return "".join(o)


def battery(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-26" y="-10" width="46" height="20" rx="5" fill="#2fbf71" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="8" y="-10" width="12" height="20" fill="#d98a2a" stroke="{OL}" stroke-width="3"/>'
            f'<rect x="20" y="-5" width="6" height="10" rx="2" fill="#cfd6de" stroke="{OL}" stroke-width="2.5"/>'
            '<path d="M-20 -4 h22" stroke="#ffffff" stroke-width="3" opacity="0.35"/></g>')


def lid_piece(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><rect x="-26" y="-10" width="52" height="20" rx="5" fill="#4a5068" stroke="{OL}" stroke-width="4"/>'
            '<path d="M-14 0 h28" stroke="#2a2e3a" stroke-width="4"/></g>')


BOXW, BOXH = 230.0, 52.0


def pizza_box(x, y, rot=0.0, piv=None):
    """x = center, y = bottom (floor). piv: rotate around this (world) point."""
    tr = f'rotate({rot:.1f} {piv[0]:.1f} {piv[1]:.1f}) ' if piv else ''
    w, h = BOXW, BOXH
    d = 34
    return (f'<g transform="{tr}translate({x:.1f} {y:.1f})">'
            f'<path d="M{-w/2} {-h} l{d*0.6:.1f} {-d} h{w} l{-d*0.6:.1f} {d}z" fill="#ecc893" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="{-w/2}" y="{-h}" width="{w}" height="{h}" fill="#d9a86a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{w/2} {-h} l{d*0.6:.1f} {-d} v{h} l{-d*0.6:.1f} {d}z" fill="#b8844a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<g transform="translate({-w/2+44} {-h/2})"><circle r="17" fill="#ffd23c" stroke="#b8381c" stroke-width="5"/>'
            '<circle cx="-5" cy="-4" r="4" fill="#e8302a"/><circle cx="6" cy="3" r="4" fill="#e8302a"/><circle cx="-2" cy="8" r="3" fill="#e8302a"/></g>'
            f'<ellipse cx="{w/2-60}" cy="{-h-14}" rx="22" ry="7" fill="#b98a4e" opacity="0.6"/></g>')


def feather(x, y, rot=0.0, s=1.0, col="#ffffff"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            '<path d="M0 40 Q -4 0 6 -46" fill="none" stroke="#c9a46a" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M2 26 Q -26 0 -10 -26 Q 0 -44 8 -50 Q 26 -26 14 0 Q 10 18 2 26Z" fill="{col}" stroke="#c48aa8" stroke-width="3.5"/>'
            '<path d="M-6 -6 l-10 -6 M-2 6 l-12 -4 M10 -14 l10 -8 M8 0 l10 -4" stroke="#e8b8cc" stroke-width="2.5" stroke-linecap="round"/></g>')


FEATHERS = [(12.28, 1060, 1500, 0.0), (12.35, 1030, 1420, 1.3), (12.42, 1075, 1560, 2.2), (12.5, 1000, 1480, 3.1), (12.6, 1050, 1380, 4.0)]


def falling_feathers(t):
    o = []
    for t0, x, y, ph in FEATHERS:
        if t < t0:
            continue
        k = t - t0
        if k > 3.0:
            continue
        xx = x - 90 * min(k, 1.2) + 28 * math.sin(k * 3.2 + ph)
        yy = y + 120 * k
        if yy > 2000:
            continue
        o.append(feather(xx, yy, 40 * math.sin(k * 3.2 + ph), 0.7))
    return "".join(o)


# ---------------------------------------------------------------- Grumpo
LEAN_KEYS = [(0.0, 0), (0.42, 0), (T_SWING, -14), (0.95, -14), (1.35, 0), (1.95, 0), (2.1, -5), (2.4, 0), (3.05, 6),
             (3.35, 0), (3.85, 4), (4.05, 0), (T_LEANL0, 0), (T_LEANL1, -24), (T_LEANR0, -24), (T_WHACK, 32), (5.6, 30),
             (6.1, 0), (7.45, -6), (7.75, 0), (8.7, 5), (8.95, 0), (10.0, 6), (10.3, 0), (12.5, -6), (12.75, 0),
             (13.45, -5), (13.7, 0)]


def g_state(t):
    t = min(t, T_FREEZE)
    rot = kv(t, LEAN_KEYS)
    px, py = GPIV
    sx, sy = 1.0, 1.0
    yb = 0.0
    if T_LAUGH0 <= t < T_LAUGH1:
        k = t - T_LAUGH0
        rot = 9 * math.sin(k * 19) * (1 - 0.3 * seg(t, 14.9, T_LAUGH1))
        yb = -10 * abs(math.sin(k * 15))
        sy = 1 - 0.04 * abs(math.sin(k * 15))
    if T_LAUGH1 <= t < T_LAUGH1 + 0.35:
        yb = -24 * bump(t, T_LAUGH1, T_LAUGH1 + 0.35)
    if t >= T_DIVE:
        rot = kv(t, [(T_DIVE, 0), (T_GRAB, 44), (T_UP1, 16), (T_LEAP, 16)])
        px += 20 * seg(t, T_DIVE, T_GRAB)
    cx, cy = px + rv(0, -GLEN, rot)[0], py + rv(0, -GLEN, rot)[1] + yb
    if T_PLANT <= t < T_BOING:
        cx -= 8 * bump(t, T_PLANT, T_BOING)
    if t >= T_LEAP:
        p = seg(t, T_LEAP, T_LEAP + 0.6)
        cx = lerp(cx, 625, eout(p))
        cy = lerp(cy, 1700, eout(p)) - 60 * math.sin(math.pi * min(1, p))
        rot = lerp(rot, -22, eout(p))
        sx, sy = 1 - 0.06 * p, 1 + 0.08 * p
    # face
    face, look = "focus", (-0.8, -0.9)
    if t < 0.45:
        pass
    elif t < 1.0:
        face = "smug"
    elif t < 1.6:
        face, look = "smug", (0.9, 0.3)
    elif t < T_GLANCE0:
        pass
    elif t < T_GLANCE1:
        face, look = "susp", (0.8, 0.8)
    elif t < T_LOOKDN:
        pass
    elif t < 11.4:
        face, look = "flat", (0.8, 0.9)
    elif t < 11.85:
        face, look = "glare", (0.8, 0.9)
    elif t < T_CRASH:
        face, look = "smug", (0.9, 0.2)
    elif t < 12.7:
        face, look = "flat", (1, -0.1)
    elif t < 13.9:
        pass
    elif t < T_LAUGH0:
        face = "suppress"
    elif t < T_LAUGH1:
        face = "laugh"
    elif t < 15.8:
        face, look = "yelp", (0.8, -0.8)
    elif t < T_LOWB:
        face, look = "glare", (1, 0.3)
    elif t < T_DEAD:
        face, look = "smug", (-0.8, -0.9)
    elif t < T_POPLID:
        face, look = "flat", (0.9, 0.4)
    elif t < T_DIVE:
        face, look = "dazed", (0.6, 1)
    elif t < T_UP1:
        face, look = "brace", (1, 1)
    elif t < T_SPOT:
        face, look = "glare", (1, 0)
    elif t < T_LEAP:
        face, look = "susp", (-1, 0.1)
    else:
        face, look = "glare", (-1, -0.2)
    return {"x": cx, "y": cy, "rot": rot, "sx": sx, "sy": sy, "face": face, "look": look, "t": t}


def g_pad_center(g):
    """where the pad sits when Grumpo holds it."""
    t = g["t"]
    c = (g["x"] + rv(0, 72, g["rot"])[0], g["y"] + rv(0, 72, g["rot"])[1])
    off = (0.0, 0.0)

    if 0.38 <= t < 1.35:
        k = eio(seg(t, 0.38, T_SWING)) * (1 - eio(seg(t, 0.95, 1.35)))
        off = (-95 * k, -30 * k)
    j = 0.0
    if t < T_LAUNCH and not (T_GROPE0 <= t < 12.0):
        j = 2.5 * math.sin(t * 70)
    return c[0] + off[0], c[1] + off[1] + j


def g_hands(g, pc):
    t = g["t"]
    gr = math.radians(g["rot"] * 0.5)
    L = (pc[0] - 52 * math.cos(gr), pc[1] + 10 - 52 * math.sin(gr))
    R = (pc[0] + 52 * math.cos(gr), pc[1] + 10 + 52 * math.sin(gr))
    m = 3 * math.sin(t * 61)
    if t < T_LAUNCH:
        L = (L[0], L[1] + m)
        R = (R[0], R[1] - m)
    if T_GROPE0 <= t < 12.0:
        bx = box_x(t)
        lid = (bx - BOXW / 2 + 40, 2010 - BOXH - 20)
        if t < T_GROPE1:
            p = eio(seg(t, T_GROPE0, T_GROPE1))
            R = (lerp(R[0], lid[0] + 30, p), lerp(R[1], lid[1] + 6, p) - 40 * math.sin(math.pi * p))
        elif t < T_SLAM + 0.05:
            a = box_rot(t)
            lx, ly = rot_about((lid[0], lid[1] + 8), box_pivot(t), a)
            pat = 6 * math.sin(t * 30) if T_LID1 <= t < T_LOOKDN else 0
            R = (lx + pat, ly)
        elif t < T_FLICK + 0.12:
            p = seg(t, T_SLAM + 0.05, T_FLICK)
            R = (lerp(lid[0], bx - BOXW / 2 - 10, p), lerp(lid[1] + 8, 1985, p))
        else:
            p = eio(seg(t, T_FLICK + 0.12, 12.0))
            R = (lerp(bx_at(T_FLICK) - BOXW / 2 + 30, R[0], p), lerp(1985, R[1], p))
    if T_LAUNCH <= t < T_LAUGH1:
        k = t - T_LAUNCH
        L = (g["x"] - 150 + 14 * math.sin(k * 20), g["y"] - 40 + 20 * math.cos(k * 17))
        R = (g["x"] + 150 + 14 * math.sin(k * 21 + 1), g["y"] - 50 + 20 * math.cos(k * 16 + 1))
    elif T_LAUGH1 <= t < T_DIVE:
        up = bump(t, T_LAUGH1, 16.2)
        L = (g["x"] - 140, g["y"] + 70 - 120 * up)
        R = (g["x"] + 140, g["y"] + 70 - 150 * up)
    elif T_DIVE <= t < T_LEAP:
        L = (g["x"] - 140, g["y"] + 70)
        if t < T_GRAB:
            p = eio(seg(t, T_DIVE, T_GRAB))
            R = (lerp(g["x"] + 140, B1_LAND[0], p), lerp(g["y"] + 70, B1_LAND[1] - 6, p))
        else:
            p = eio(seg(t, T_GRAB, T_UP1))
            R = (lerp(B1_LAND[0], g["x"] + 120, p), lerp(B1_LAND[1] - 6, g["y"] - 70, p))
    elif t >= T_LEAP:
        p = eout(seg(t, T_LEAP, T_LEAP + 0.3))
        L = (g["x"] - 160 - 30 * p, g["y"] - 10 - 40 * p)
        R = (g["x"] - 120 - 40 * p, g["y"] - 90 - 30 * p)
    return [L, R]


def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    return (grumpo(ctx, x, y, GS, "none", 0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)
            + g_face3(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))


# ---------------------------------------------------------------- pizza box
def bx_at(t):
    x = 960.0
    for th, xx in HOPS:
        if t >= th:
            x0 = x
            p = seg(t, th, th + 0.32)
            x = lerp(x0, xx, eio(p))
    if t >= T_FLICK:
        x = lerp(x, 1480, eout(seg(t, T_FLICK, T_GONE + 0.1)))
    return x


def box_x(t):
    return bx_at(t)


def box_lift(t):
    """vertical lift during hops (box held up by Nibbo underneath)."""
    v = 0.0
    for th, xx in HOPS:
        v = max(v, 26 * bump(t, th, th + 0.32))
    return v


def box_pivot(t):
    return (box_x(t) + BOXW / 2, 2010.0)


def box_rot(t):
    if T_LID0 <= t < T_SLAM:
        return 34 * eout(seg(t, T_LID0, T_LID1))
    if T_SLAM <= t < T_SLAM + 0.08:
        return 34 * (1 - seg(t, T_SLAM, T_SLAM + 0.08))
    if t >= T_FLICK:
        return 8 * math.sin((t - T_FLICK) * 25) * (1 - seg(t, T_FLICK, T_GONE))
    return 0.0


def rot_about(p, c, ang):
    dx, dy = p[0] - c[0], p[1] - c[1]
    a = math.radians(ang)
    return c[0] + dx * math.cos(a) - dy * math.sin(a), c[1] + dx * math.sin(a) + dy * math.cos(a)


def box_draw(t):
    if t >= T_GONE + 0.1:
        return ""
    if t < T_HOPB1:
        return pizza_box(960, 2010)
    if t < T_UNDER:
        # lifted over Nibbo's head, then lowered on top of him
        if t < T_LIFTBOX:
            p = eio(seg(t, T_HOPB1, T_LIFTBOX))
            yb = lerp(2010, 1770, p)
        else:
            p = ein(seg(t, T_LIFTBOX, T_UNDER))
            yb = lerp(1770, 2010, p)
        return pizza_box(960, yb, 8 * math.sin(t * 20) * (t < T_LIFTBOX))
    x = box_x(t)
    lift = box_lift(t)
    a = box_rot(t)
    piv = box_pivot(t)
    out = ""
    if lift > 3:
        # peeking eyes in the gap
        out += (f'<rect x="{x-BOXW/2+16:.1f}" y="{2010-lift:.1f}" width="{BOXW-32:.1f}" height="{lift:.1f}" fill="#2a1a10" opacity="0.55"/>'
                f'<ellipse cx="{x-18:.1f}" cy="{2010-lift*0.5:.1f}" rx="7" ry="{min(9, lift*0.35):.1f}" fill="#2a1a10"/><ellipse cx="{x+18:.1f}" cy="{2010-lift*0.5:.1f}" rx="7" ry="{min(9, lift*0.35):.1f}" fill="#2a1a10"/>'
                f'<circle cx="{x-16:.1f}" cy="{2010-lift*0.5-2:.1f}" r="2.5" fill="#fff"/><circle cx="{x+20:.1f}" cy="{2010-lift*0.5-2:.1f}" r="2.5" fill="#fff"/>')
    out += pizza_box(x, 2010 - lift, a, piv if abs(a) > 0.01 else None)
    return out


# ---------------------------------------------------------------- Nibbo
SNEAK_KEYS = [(T_SNEAK0, (930, 1788)), (2.5, (1000, 1762)), (2.9, (940, 1738)), (T_BEHIND, (805, 1760))]


def n_state(t):
    t = min(t, T_FREEZE)
    x, y, sx, sy, rot = NX0, NY0, 1.0, 1.0, 0.0
    face, look = "sly", (-1, 0.3)
    layer = "front"
    hands = None
    if t < T_LUNGE0:
        hands = [(x - 60, y + 40), (x - 20, y + 60)]
    elif t < T_PLANT:
        p = seg(t, T_LUNGE0, T_PLANT)
        x, y = arc_pt((NX0, NY0), (772, 1800), eio(p), 50)
        rot = -18 * p
        face = "careful" if t < T_SWING + 0.05 else "wow"
        hands = [(x - 110, y + 20), (x - 90, y + 50)]
    elif t < T_BOING:
        x, y = 772, 1800
        k = seg(t, T_PLANT, T_BOING)
        sx, sy = 0.78 + 0.05 * k, 1.18 - 0.05 * k
        rot = -18
        face = "pain"
    elif t < T_LAND0:
        p = seg(t, T_BOING, T_LAND0)
        x, y = arc_pt((772, 1800), (935, 1788), p, 150)
        rot = -18 + 378 * eio(p)
        face = "dizzy"
    elif t < T_SNEAK0:
        x, y = 935, 1788
        sxy = squash(t, T_LAND0, 0.3, 0.25)
        sx, sy = sxy
        rot = 0
        face, look = "angry", (-1, -0.2)
        hands = [(x - 80, y + 70), (x + 80, y + 70)]
    elif t < T_BEHIND:
        x, y = path_pts(t, SNEAK_KEYS)
        bob = abs(math.sin((t - T_SNEAK0) * 13))
        y -= 14 * bob
        rot = 6 * math.sin((t - T_SNEAK0) * 13)
        face, look = "sly", (-1, 0.2)
        layer = "back" if t > 2.8 else "front"
        hands = [(x - 70, y - 40 + 10 * bob), (x + 70, y - 30 - 10 * bob)]
    elif t < T_WHACK:
        p = eio(seg(t, T_BEHIND, T_RISE1))
        x, y = lerp(805, 795, p), lerp(1760, 1598, p)
        if t >= T_LEANL0:
            k = eio(seg(t, T_LEANL0, T_LEANL1)) * (1 - eio(seg(t, T_LEANR0, T_WHACK)))
            x -= 26 * k
        layer = "back"
        face, look = ("careful" if t < T_ARM0 else "tongue"), (-0.6, 1)
        if t >= T_LEANL0:
            face, look = "wow", (-1, 0.6)
        if t >= T_RISE1 - 0.1:
            g = g_state(t)
            pc = g_pad_center(g)
            tgt = (pc[0] + 74, pc[1] - 6)
            p2 = eio(seg(t, T_ARM0, T_ARM1))
            r_h = (lerp(x + 70, tgt[0], p2), lerp(y + 20, tgt[1], p2))
            hands = [(x - 40, y - 70), r_h]
        else:
            hands = [(x - 40, y - 70 * p), (x + 40, y - 70 * p)]
    elif t < T_GLASS:
        p = seg(t, T_WHACK, T_GLASS)
        x, y = arc_pt((795, 1598), (905, 1245), eout(p), 90)
        rot = 300 * p
        face = "pain"
        layer = "back"
    elif t < T_SLIDE1:
        k = seg(t, T_GLASS, T_SLIDE1)
        x = 905
        y = lerp(1245, 1300, eio(k))
        sq = math.exp(-(t - T_GLASS) * 10)
        sx, sy = 1.28 - 0.1 * k + 0.1 * sq, 1.22 - 0.08 * k - 0.08 * sq
        face = "pain"
        layer = "back"
        hands = [(x - 120, y - 40 + 30 * k), (x + 120, y - 50 + 30 * k)]
    elif t < T_DROP1:
        p = ein(seg(t, T_SLIDE1, T_DROP1))
        x, y = lerp(905, 900, p), lerp(1300, 1788, p)
        sx, sy = 0.92, 1.1
        face = "wow"
        layer = "back"
    elif t < T_HOPB0:
        x, y = 900, 1788
        sx, sy = squash(t, T_DROP1, 0.3, 0.3)
        face = "dizzy" if t < T_IDEA1 else "sly"
        look = (0.6, 1)
        hands = [(x - 80, y + 70), (x + 80, y + 70)]
    elif t < T_HOPB1:
        p = seg(t, T_HOPB0, T_HOPB1)
        x, y = arc_pt((900, 1788), (960, 1898), eio(p), 90)
        face, look = "sly", (0.2, 1)
        layer = "fore"
    elif t < T_LIFTBOX:
        x, y = 960, 1898
        p = eio(seg(t, T_HOPB1, T_LIFTBOX))
        yb = lerp(2010, 1770, p)
        hands = [(x - 90, yb - 6), (x + 90, yb - 6)]
        face, look = "sly", (0.3, -1)
        layer = "fore"
    elif t < T_UNDER:
        p = ein(seg(t, T_LIFTBOX, T_UNDER))
        x = 960
        sy = lerp(1.0, 0.36, p)
        sx = lerp(1.0, 1.25, p)
        y = 2010 - NR * sy
        yb = lerp(1770, 2010, p)
        hands = [(x - 90, yb - 6), (x + 90, yb - 6)]
        face = "sly"
        layer = "fore"
    elif t < T_LID0:
        x = box_x(t)
        sy, sx = 0.36, 1.25
        y = 2010 - NR * sy - box_lift(t)
        layer = "hidden"
    elif t < T_SLAM:
        x = box_x(t)
        k = eout(seg(t, T_LID0, T_LID1 + 0.1))
        sy, sx = 0.36 + 0.22 * k, 1.25 - 0.12 * k
        y = 2010 - NR * sy
        face, look = "happy", (-0.6, -0.8)
        if t >= T_WAVE:
            face = "wink"
            w = 22 * math.sin((t - T_WAVE) * 26)
            hands = [None, (x + 70 + w, y - 40)]
        layer = "box"
    elif t < T_BACK0:
        layer = "hidden"
        x = box_x(t)
        sy, sx = 0.3, 1.25
        y = 2010 - NR * sy
    elif t < T_BACK1:
        p = seg(t, T_BACK0, T_BACK1)
        x, y = arc_pt((1190, 1788), (950, 1788), eout(p), 70)
        rot = -20 * (1 - p)
        face = "dizzy"
    elif t < T_TIP0:
        x, y = 950, 1788
        sx, sy = squash(t, T_BACK1, 0.25, 0.2)
        face, look = ("wow", (-0.2, -1)) if t < T_HOLDF else ("sly", (-1, 0.3))
        if T_BACK1 + 0.05 <= t < T_HOLDF + 0.05:
            p = bump(t, T_BACK1 + 0.05, T_HOLDF + 0.1)
            hands = [(x - 80, y + 70), (x + 30 + 10 * p, y - NR - 10 * p)]
        else:
            hands = [(x - 80, y + 70), (x + 70, y - 10)]
    elif t < T_TICK0:
        p = seg(t, T_TIP0, T_TIP1)
        x = lerp(950, 860, eio(p))
        bob = abs(math.sin((t - T_TIP0) * 14))
        y = 1795 - 12 * bob
        rot = 5 * math.sin((t - T_TIP0) * 14)
        face, look = "sly", (-1, 0.2)
        hands = [(x - 80, y + 60), (x - 60, y - 20)]
    elif t < T_NHOP0:
        x, y = 860, 1795
        if t < T_LAUNCH:
            face, look = "tongue", (-1, 0.2)
            w = 16 * math.sin((t - T_TICK0) * 34)
            hands = [(x - 80, y + 60), (x - 86 + w * 0.3, y - 10 + w)]
        else:
            face, look = "wow", (-0.3, -1)
            hands = [(x - 70, y + 50), (x + 60, y - 70)] if t >= T_DROPF else [(x - 70, y + 50), (x - 80, y - 10)]
    elif t < T_NHOP1:
        p = seg(t, T_NHOP0, T_NHOP1)
        x, y = arc_pt((860, 1795), (930, 1788), p, 170)
        face, look = ("wow", (0.2, -1)) if t < T_CATCH else ("laugh", (0, 0))
        hands = [(x - 40, y - 130), (x + 40, y - 130)]
        sx, sy = (0.94, 1.08) if p < 0.5 else (1.0, 1.0)
    elif t < T_MASH0:
        x, y = 930, 1788
        sxy = squash(t, T_NHOP1, 0.3, 0.25)
        sx, sy = sxy
        y -= 16 * abs(math.sin((t - T_NHOP1) * 9))
        face = "laugh"
        hands = [(x - 52, y - 150), (x + 52, y - 150)]
    elif t < T_DIVE:
        x, y = 930, 1788
        if t < T_LOWB:
            face, look = "tongue", (-0.6, -0.6)
        elif t < T_DEAD:
            face, look = "wow", (-1, -1)
        elif t < T_SHAKE0:
            face, look = "sulk", (0.2, 0.8)
        elif t < T_POPLID:
            face = "angry"
            x += 6 * math.sin(t * 50)
        else:
            face, look = "gape", (-0.3, 1)
        hands = None   # set by pad grips in frame
    elif t < T_GRAB:
        p = eio(seg(t, T_DIVE, T_GRAB))
        x, y = lerp(930, 1010, p), lerp(1788, 1805, p)
        sy, sx = 1 - 0.12 * p, 1 + 0.08 * p
        face, look = "angry", (0.3, 1)
        hands = [(x - 80, y + 60), (lerp(x + 80, B2_LAND[0], p), lerp(y + 60, B2_LAND[1] - 6, p))]
    elif t < T_LEAP:
        p = eio(seg(t, T_GRAB, T_UP1))
        x, y = arc_pt((1010, 1805), (1000, 1772), p, 60)
        face, look = ("angry", (-1, 0)) if t < T_SPOT else ("wow", (-1, -0.4))
        hands = [(x - 80, y + 60), (lerp(B2_LAND[0], x - 40, p), lerp(B2_LAND[1] - 6, y - 110, p))]
    else:
        p = seg(t, T_LEAP, T_LEAP + 0.6)
        x, y = arc_pt((1000, 1772), (790, 1530), eout(p), 120)
        rot = -25 * p
        sx, sy = 1 - 0.06 * p, 1 + 0.08 * p
        face, look = "angry", (-1, -0.3)
        hands = [(x - 140, y + 10), (x - 120, y - 60)]
    if hands is None and layer not in ("hidden",):
        hands = [(x - 80, y + 70), (x + 80, y + 70)]
    return {"x": x, "y": y, "sx": sx, "sy": sy, "rot": rot, "face": face, "look": look, "hands": hands, "layer": layer, "t": t}


def draw_nibbo(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    return (nibbo(ctx, x, y, NR, "none", rot=rot, sx=n["sx"], sy=n["sy"])
            + n_face2(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))


def nibbo_limbs(n, hands=None, arms=True):
    hs = hands if hands is not None else n["hands"]
    if not hs:
        return "", ""
    hs = [h for h in hs if h is not None]
    a = arms_only(n["x"], n["y"], NR * min(n["sx"], n["sy"]), hs, NS, 9) if arms else ""
    return a, hands_only(hs, NB, 13)


# ---------------------------------------------------------------- pad + batteries
B1_LAND = (845.0, 1912.0)
B2_LAND = (1015.0, 1915.0)


def pad_state(t, g, n):
    """returns dict x, y, rot, light, lid, owner."""
    t = min(t, T_FREEZE)
    light = "#3fe0ff"
    if t >= T_LOWB:
        light = "#ff3a3a" if (t < T_DEAD and int((t - T_LOWB) * 3.3) % 2 == 0) else ("#2a2e3a" if t >= T_DEAD else "#5a1a1a")
    lid = t < T_POPLID
    if t < T_LAUNCH:
        pc = g_pad_center(g)
        return {"x": pc[0], "y": pc[1], "rot": g["rot"] * 0.5, "light": light, "lid": lid, "owner": "g"}
    if t < T_CATCH:
        g0 = g_state(T_LAUNCH)
        a = g_pad_center(g0)
        p = seg(t, T_LAUNCH, T_CATCH)
        b = (930.0, 1530.0)
        x, y = lerp(a[0], b[0], p), lerp(a[1], b[1], p) - 4 * 330 * p * (1 - p)
        return {"x": x, "y": y, "rot": 720 * p, "light": light, "lid": lid, "owner": "air"}
    if t < T_MASH0:
        hx = (n["hands"][0][0] + n["hands"][1][0]) / 2
        hy = (n["hands"][0][1] + n["hands"][1][1]) / 2
        return {"x": hx, "y": hy - 6, "rot": 0, "light": light, "lid": lid, "owner": "n"}
    if t < T_DIVE:
        x, y = n["x"] - 6, n["y"] + 60
        rot = -8
        if t < T_LOWB:
            k = seg(t, T_MASH0, T_MASH0 + 0.3)
            x, y = lerp(n["x"], x, k), lerp(n["y"] - 150, y, k)
            y += 2.5 * math.sin(t * 70)
        if T_SHAKE0 <= t < T_POPLID:
            x += 26 * math.sin((t - T_SHAKE0) * 38)
            y += 10 * math.cos((t - T_SHAKE0) * 31)
            rot += 16 * math.sin((t - T_SHAKE0) * 38)
        if T_POPLID <= t < T_POPLID + 0.3:
            y -= 12 * bump(t, T_POPLID, T_POPLID + 0.3)
        return {"x": x, "y": y, "rot": rot, "light": light, "lid": lid, "owner": "n"}
    # dropped
    p = ein(seg(t, T_DIVE, T_DIVE + 0.25))
    x0, y0 = 924.0, 1848.0
    x, y = lerp(x0, 905, p), lerp(y0, 1975, p)
    rot = -8 + 20 * p
    if t >= T_DIVE + 0.25:
        q = t - T_DIVE - 0.25
        y -= 14 * abs(math.sin(q * 14)) * math.exp(-q * 6)
    return {"x": x, "y": y, "rot": rot, "light": light, "lid": lid, "owner": "floor"}


def batt_states(t, g_hand_r, n_hand_r):
    """two AA batteries: list of (x, y, rot)."""
    t = min(t, T_FREEZE)
    if t < T_POPLID:
        return []
    src = (924.0, 1848.0)
    out = []
    for k, (land, tl, h, spin, hand) in enumerate([(B1_LAND, T_BLAND1, 120, -500, g_hand_r), (B2_LAND, T_BLAND2, 150, 430, n_hand_r)]):
        if t < tl:
            p = seg(t, T_POPLID, tl)
            x, y = arc_pt(src, land, p, h)
            out.append((x, y, spin * p))
        elif t < T_GRAB:
            q = t - tl
            y = land[1] - 22 * abs(math.sin(q * 16)) * math.exp(-q * 7)
            out.append((land[0] + (6 if k else -6) * (1 - math.exp(-q * 5)), y, spin + 20 * math.exp(-q * 6) * math.sin(q * 20)))
        elif t < T_LEAP:
            out.append((hand[0], hand[1] - 18, -70 if k == 0 else 70))
        else:
            p = seg(t, T_LEAP, T_LEAP + 0.5)
            a = (hand[0], hand[1] - 18)
            out.append((a[0] + (260 if k else 200) * p, a[1] - 200 * p + 300 * p * p, 600 * p))
    return out


def lid_state(t):
    t = min(t, T_FREEZE)
    if t < T_POPLID:
        return None
    p = seg(t, T_POPLID, T_POPLID + 0.55)
    x, y = arc_pt((924.0, 1848.0), (770.0, 1930.0), p, 260)
    return x, y, 540 * p


# ---------------------------------------------------------------- camera
CK = [(0.0, (630, 1470, 1.36)), (1.8, (640, 1470, 1.36)), (3.0, (700, 1500, 1.45)), (4.4, (710, 1490, 1.52)),
      (5.25, (730, 1480, 1.45)), (5.7, (790, 1400, 1.36)), (6.8, (800, 1460, 1.36)), (7.4, (820, 1560, 1.42)),
      (9.0, (810, 1580, 1.45)), (10.6, (790, 1620, 1.55)), (11.2, (780, 1640, 1.68)), (11.75, (790, 1590, 1.5)),
      (12.4, (820, 1540, 1.4)), (13.6, (790, 1560, 1.5)), (14.4, (770, 1550, 1.5)), (15.0, (790, 1480, 1.36)),
      (16.3, (760, 1500, 1.4)), (16.9, (640, 1420, 1.25)), (17.9, (640, 1420, 1.25)), (18.4, (800, 1560, 1.45)),
      (19.6, (870, 1630, 1.48)), (20.4, (860, 1600, 1.52)), (21.1, (850, 1590, 1.5)), (21.45, (700, 1500, 1.36)),
      (T_FREEZE, (650, 1500, 1.4)), (DUR, (650, 1500, 1.44))]
SHAKES = [(T_PLANT, 6, 0.2), (T_WHACK, 12, 0.35), (T_GLASS, 10, 0.3), (T_DROP1, 8, 0.25), (T_SLAM, 10, 0.3),
          (T_CRASH, 16, 0.45), (T_LAUNCH, 6, 0.2), (T_POPLID, 6, 0.2), (T_GRAB, 6, 0.2), (T_FREEZE, 14, 0.3)]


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
    tt = min(t, T_FREEZE)
    ps = pad_state(t, g, n)
    gh = g_hands(g, (ps["x"], ps["y"]) if ps["owner"] == "g" else g_pad_center(g))
    # Nibbo holds the pad by its grips while mashing / shaking
    if ps["owner"] == "n" and tt >= T_MASH0:
        r = math.radians(ps["rot"])
        n["hands"] = [(ps["x"] - 50 * math.cos(r), ps["y"] + 10 - 50 * math.sin(r)),
                      (ps["x"] + 50 * math.cos(r), ps["y"] + 10 + 50 * math.sin(r))]
        if tt < T_LOWB:
            j = 3 * math.sin(t * 66)
            n["hands"] = [(n["hands"][0][0], n["hands"][0][1] + j), (n["hands"][1][0], n["hands"][1][1] - j)]
    cam = camera(t)
    squish = 0.0
    if T_PLANT <= tt < T_BOING + 0.3:
        squish = math.sin(math.pi * seg(tt, T_PLANT, T_BOING + 0.3)) * math.exp(-(tt - T_PLANT) * 3)
    if T_LAUGH0 <= tt < T_LAUGH1:
        squish = 0.4 * abs(math.sin((tt - T_LAUGH0) * 15))
    L = [room(t), room_glow(t)]
    # Nibbo behind the beanbag
    if n["layer"] == "back":
        L.append(draw_nibbo(ctx, n, t))
    L.append(beanbag_back(t, squish))
    L.append(draw_grumpo(ctx, g, t) if tt < T_LEAP else "")
    L.append(beanbag_front(t, squish))
    if tt >= T_LEAP:
        L.append(draw_grumpo(ctx, g, t))
    # Grumpo arms + pad + hands
    L.append(arms_only(g["x"], g["y"], GR, gh, INK, 12))
    if ps["owner"] == "g":
        L.append(pad(ps["x"], ps["y"], ps["rot"], 1.0, ps["light"], ps["lid"]))
    L.append(hands_only(gh, GFILL, 16))
    # Nibbo's arms when behind (long arm draped over)
    if n["layer"] == "back":
        a, h = nibbo_limbs(n)
        L.append(a + h)
    # Nibbo in front
    if n["layer"] == "front":
        L.append(draw_nibbo(ctx, n, t))
        a, h = nibbo_limbs(n)
        L.append(a)
        if ps["owner"] in ("n",):
            L.append(pad(ps["x"], ps["y"], ps["rot"], 1.0, ps["light"], ps["lid"]))
        L.append(h)
    if ps["owner"] in ("air", "floor"):
        L.append(pad(ps["x"], ps["y"], ps["rot"], 1.0, ps["light"], ps["lid"]))
    # feather on head / in hand / falling
    if T_BACK0 <= tt < T_HOLDF:
        L.append(feather(n["x"] + 10, n["y"] - NR * n["sy"] - 30, 24 + n["rot"], 1.25, "#ff9ad0"))
    elif T_HOLDF <= tt < T_DROPF and n["hands"]:
        hx, hy = n["hands"][1]
        wig = 30 * math.sin((tt - T_TICK0) * 34) if tt >= T_TICK0 and tt < T_LAUNCH else 0
        L.append(feather(hx - 8, hy - 40, -40 + wig, 1.25, "#ff9ad0"))
    elif T_DROPF <= tt < T_DROPF + 1.4:
        k = tt - T_DROPF
        L.append(feather(800 + 30 * math.sin(k * 4) - 20 * k, 1760 + 110 * k, 40 * math.sin(k * 4), 1.1, "#ff9ad0"))
    # floor layer: pizza box + Nibbo with it
    if n["layer"] == "fore":
        L.append(box_draw(t) if T_LIFTBOX > tt else "")
        L.append(draw_nibbo(ctx, n, t))
        a, h = nibbo_limbs(n)
        L.append(a)
        if tt >= T_LIFTBOX - 0.0 and tt < T_UNDER:
            L.append(box_draw(t))
        elif T_HOPB1 <= tt < T_LIFTBOX:
            pass
        L.append(h)
        if T_HOPB1 <= tt < T_LIFTBOX:
            L.append(box_draw(t))
            L.append(h)
    elif n["layer"] == "box":
        L.append(draw_nibbo(ctx, n, t))
        L.append(box_draw(t))
        a, h = nibbo_limbs(n)
        L.append(a + h)
    else:
        L.append(box_draw(t))
    if T_GROPE0 <= tt < 12.0:
        L.append(arms_only(g["x"], g["y"], GR, [gh[1]], INK, 12) + hands_only([gh[1]], GFILL, 16))
    L.append(falling_feathers(t))
    ls = lid_state(t)
    if ls:
        L.append(lid_piece(*ls))
    for bx, by, br in batt_states(t, gh[1], n["hands"][1] if n["hands"] and len(n["hands"]) > 1 and n["hands"][1] else (0, 0)):
        L.append(battery(bx, by, br, 1.5))
    # re-draw hands over held batteries
    if tt >= T_GRAB:
        L.append(hands_only([gh[1]], GFILL, 16))
        if n["hands"] and n["hands"][1]:
            L.append(hands_only([n["hands"][1]], NB, 13))

    FX = []
    FX.append(speed_lines(ps["x"] + 60, ps["y"], 180, 0.7 * bump(tt, 0.4, 0.75)))
    FX.append(impact(760, 1790, seg(tt, T_PLANT, T_PLANT + 0.3), "#fff6a8"))
    FX.append(burst_lines(772, 1800, seg(tt, T_BOING, T_BOING + 0.3), 60, 150, 8, "#fff6a8", 6))
    if T_PLANT + 0.05 <= tt < 2.0:
        FX.append(symbol(935, 1630, "!", seg(tt, T_LAND0, T_LAND0 + 0.6), "#ff5a3a"))
    FX.append(impact(815, 1640, seg(tt, T_WHACK, T_WHACK + 0.35)))
    if T_WHACK <= tt < T_GLASS:
        FX.append(speed_lines(n["x"], n["y"], -70, 0.7))
    FX.append(burst_lines(905, 1245, seg(tt, T_GLASS, T_GLASS + 0.35), 120, 230, 10, "#ffffff", 8))
    if T_DROP1 <= tt < T_IDEA1 + 0.1:
        FX.append(stars_ring(900, 1640, t, 80))
    FX.append(symbol(905, 1620, "!", seg(tt, T_IDEA1, T_IDEA1 + 0.6), "#ffcf3a"))
    FX.append(symbol(g["x"] + 40, g["y"] - GR - 50, "?", seg(tt, T_GLANCE0, T_GLANCE1 + 0.1)))
    FX.append(symbol(g["x"] + 30, g["y"] - GR - 50, "!", seg(tt, T_LOOKDN + 0.05, T_LOOKDN + 0.65)))
    FX.append(impact(box_x(tt), 1985, seg(tt, T_SLAM, T_SLAM + 0.3), "#ffffff"))
    if T_FLICK <= tt < T_GONE:
        FX.append(speed_lines(box_x(tt) - 130, 1980, 0, 0.8))
    if T_CRASH <= tt < T_CRASH + 0.5:
        p = seg(tt, T_CRASH, T_CRASH + 0.5)
        FX.append(burst_lines(1120, 1900, p, 80, 260, 12, "#fff6a8", 10))
    if T_TICK0 <= tt < T_LAUNCH:
        for k in range(3):
            FX.append(star_twinkle(790 + 30 * k, 1700 + 20 * math.sin(t * 9 + k), ((tt - T_TICK0) * 2 + k * 0.33) % 1))
    FX.append(burst_lines(ps["x"], ps["y"], seg(tt, T_LAUNCH, T_LAUNCH + 0.3), 40, 120, 8, "#fff6a8", 6))
    if T_CATCH <= tt < T_MASH0:
        FX.append(glint(ps["x"] + 40, ps["y"] - 40, seg(tt, T_CATCH, T_CATCH + 0.5), 1.0))
        FX.append(glint(ps["x"] - 50, ps["y"] - 20, seg(tt, T_CATCH + 0.3, T_CATCH + 0.8), 0.7))
        FX.append(burst_lines(ps["x"], ps["y"], seg(tt, T_CATCH, T_CATCH + 0.35), 70, 170, 10, "#fff6a8", 7))
    FX.append(symbol(n["x"] + 10, n["y"] - NR - 60, "?", seg(tt, T_DEAD + 0.1, T_DEAD + 0.7)))
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 60, "?", seg(tt, T_DEAD + 0.25, T_DEAD + 0.85)))
    FX.append(burst_lines(924, 1848, seg(tt, T_POPLID, T_POPLID + 0.3), 30, 100, 8, "#ffffff", 6))
    FX.append(burst_lines(B1_LAND[0], B1_LAND[1], seg(tt, T_BLAND1, T_BLAND1 + 0.25), 16, 50, 6, "#fff6a8", 4))
    FX.append(burst_lines(B2_LAND[0], B2_LAND[1], seg(tt, T_BLAND2, T_BLAND2 + 0.25), 16, 50, 6, "#fff6a8", 4))
    if T_UP1 + 0.05 <= tt < T_SPOT:
        FX.append(bolt(g["x"] + 50, g["y"] + 10, n["x"] - 20, n["y"] - 6, seg(tt, T_UP1 + 0.05, T_SPOT), t))
    FX.append(glint(REMOTE[0], REMOTE[1] - 10, seg(tt, T_SPOT, T_SPOT + 0.45), 0.9))
    FX.append(glint(REMOTE[0] - 20, REMOTE[1] - 16, seg(t, T_FREEZE - 0.05, T_FREEZE + 0.35), 1.1))
    FX.append(symbol(g["x"] - 10, g["y"] - GR - 50, "!", seg(tt, T_SPOT + 0.05, T_SPOT + 0.6), "#ffcf3a"))
    FX.append(symbol(n["x"] - 10, n["y"] - NR - 50, "!", seg(tt, T_SPOT + 0.1, T_SPOT + 0.65), "#ffcf3a"))
    if tt >= T_LEAP:
        FX.append(speed_lines(g["x"] + 120, g["y"] + 20, 200, 0.8))
        FX.append(speed_lines(n["x"] + 100, n["y"], 200, 0.8))
    L += FX

    cx, cy, z = cam
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    flash = ""
    if t >= T_FREEZE:
        k = seg(t, T_FREEZE, T_FREEZE + 0.18)
        flash = f'<rect width="{W}" height="{H}" fill="#ffffff" opacity="{0.35*(1-k):.2f}"/>'
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + flash + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Grumpo won't share", "THE CONTROLLER!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    # TV game bed (engine buzz + lane blips + coins) until the battery dies
    k = 0
    while k * 1.1 < T_LOWB - 0.6:
        g = 0.32 if (T_LAUNCH <= k * 1.1 < T_MASH0) else 0.5
        sfx(k * 1.1, "game_engine", g, 1.0 + 0.04 * (k % 3))
        k += 1
    prev = None
    for tk, ln in LANE_KEYS:
        if prev is not None and ln != prev and tk < T_LOWB:
            sfx(tk - 0.1, "blip", 0.22, 1.0 + 0.15 * ln)
        prev = ln
    for tc in (3.5, 7.0, 10.5, 14.0):
        sfx(tc, "coin", 0.3, 1.3)
    for tc in (14.9, 15.35):
        sfx(tc, "error_beep", 0.25, 1.4)
    # button mashing whenever someone plays
    for tm in [0.0, 0.7, 1.4, 2.6, 3.3, 4.0, 5.9, 6.6, 7.3, 8.0, 8.7, 9.6, 12.3, 13.0, 13.7]:
        sfx(tm, "pad_mash", 0.5, 1.0 + 0.05 * (int(tm * 10) % 3))
    sfx(16.45, "pad_mash", 0.7, 1.15); sfx(16.95, "pad_mash", 0.6, 1.2)
    # 0: lunge + swing away + beanbag face-plant
    sfx(T_LUNGE0, "whoosh", 0.6, 1.3); sfx(T_SWING - 0.05, "whoosh", 0.7, 0.9)
    sfx(T_PLANT, "beanbag", 1.0, 1.0); sfx(T_PLANT + 0.02, "squish", 0.7, 1.1)
    sfx(T_BOING, "boing", 0.9, 1.0); sfx(T_BOING + 0.03, "sofa_spring", 0.5, 1.1)
    sfx(1.1, "laugh", 0.25, 0.75)
    sfx(T_LAND0, "thud", 0.6, 1.4); sfx(T_LAND0 + 0.1, "grumble", 0.5, 1.7)
    # 1: sneak behind, long arm, gamer lean, swat onto the window
    sfx(T_SNEAK0, "sneak", 0.45, 1.0)
    for k in range(6):
        sfx(T_SNEAK0 + 0.1 + k * 0.24, "tiptoe", 0.5, 1.0 + 0.08 * (k % 2))
    sfx(T_BEHIND + 0.1, "slide_up", 0.4, 1.4)
    sfx(T_ARM0, "stretch", 0.6, 1.2); sfx(4.25, "stretch", 0.4, 1.4)
    sfx(T_LEANL0, "whoosh", 0.5, 1.0); sfx(T_LEANL0 + 0.05, "beanbag", 0.5, 1.2)
    sfx(T_LEANR0 + 0.05, "whoosh", 0.9, 0.8)
    sfx(T_WHACK, "slap", 1.0, 0.9); sfx(T_WHACK + 0.01, "bonk", 0.8, 1.0); sfx(T_WHACK + 0.05, "yelp", 0.6, 1.3)
    sfx(T_WHACK + 0.1, "fall_whistle", 0.4, 1.6)
    sfx(T_GLASS, "splat", 0.9, 1.1); sfx(T_GLASS + 0.01, "glass_clang", 0.5, 1.2)
    sfx(T_GLASS + 0.3, "rub_squeak", 0.6, 1.0); sfx(T_GLASS + 0.55, "rub_squeak", 0.5, 0.9); sfx(6.3, "squeak_slide", 0.5, 1.0)
    sfx(T_SLIDE1 + 0.05, "fall_whistle", 0.4, 1.3)
    sfx(T_DROP1, "thud", 0.9, 1.0); sfx(T_DROP1 + 0.05, "tweet", 0.5, 1.2)
    # 2: pizza box disguise
    sfx(T_IDEA1, "ding", 0.7, 1.2)
    sfx(T_HOPB0, "hop", 0.6, 1.1); sfx(T_HOPB1, "tap", 0.5, 1.0)
    sfx(T_HOPB1 + 0.05, "paper_slide", 0.5, 1.2); sfx(T_UNDER, "thud", 0.5, 1.3)
    for th, _ in HOPS:
        sfx(th + 0.02, "tiptoe", 0.6, 0.75); sfx(th + 0.3, "box_knock", 0.25, 1.3)
    sfx(T_GLANCE0, "blip_down", 0.4, 0.8); sfx(T_GLANCE0 + 0.05, "freeze", 0.4, 1.2)
    sfx(T_GLANCE1 + 0.05, "innocent_whistle", 0.25, 1.4)
    sfx(T_GROPE0, "rustle", 0.5, 1.0)
    sfx(T_LID0, "creak", 0.6, 1.3)
    sfx(T_LID1, "squish", 0.6, 1.4); sfx(T_LID1 + 0.15, "squish", 0.5, 1.5)
    sfx(T_LOOKDN, "blip", 0.4, 0.8); sfx(T_WAVE, "kiss", 0.4, 1.3); sfx(T_WAVE + 0.1, "laugh", 0.4, 1.8)
    sfx(T_SLAM, "door_slam", 0.8, 1.4); sfx(T_SLAM + 0.02, "thud", 0.6, 1.1)
    sfx(T_FLICK, "flick", 0.8, 1.0); sfx(T_FLICK + 0.03, "drag", 0.6, 1.4); sfx(T_FLICK + 0.05, "whoosh", 0.6, 1.1)
    sfx(T_CRASH, "metal_crash", 0.8, 1.0); sfx(T_CRASH + 0.05, "feather_burst", 0.9, 1.0)
    sfx(12.6, "flutter", 0.4, 1.1)
    # 3: feather tickle -> laughing fit -> pad flies -> Nibbo catches
    sfx(T_BACK0, "hop", 0.5, 1.2); sfx(T_BACK1, "thud", 0.4, 1.5)
    sfx(T_PLUCK, "pop", 0.5, 1.6); sfx(T_HOLDF + 0.02, "ding", 0.5, 1.5)
    for k in range(3):
        sfx(T_TIP0 + 0.05 + k * 0.22, "tiptoe", 0.5, 1.1)
    sfx(T_TICK0, "flutter", 0.6, 1.4); sfx(T_TICK0 + 0.4, "flutter", 0.5, 1.5)
    sfx(13.95, "mff", 0.6, 1.1); sfx(14.2, "mff", 0.6, 1.2)
    sfx(T_LAUGH0, "laugh", 1.0, 0.7); sfx(T_LAUGH0 + 0.45, "laugh", 0.9, 0.72); sfx(T_LAUGH0 + 0.85, "laugh", 0.6, 0.75)
    sfx(T_LAUGH0 + 0.05, "beanbag", 0.5, 1.1)
    sfx(T_LAUNCH, "boing", 0.6, 1.4); sfx(T_LAUNCH + 0.02, "whoosh", 0.7, 1.0)
    sfx(T_NHOP0, "hop", 0.6, 1.2)
    sfx(T_CATCH, "glove_catch", 0.8, 1.2); sfx(T_CATCH + 0.03, "ding", 0.7, 1.3); sfx(T_CATCH + 0.05, "shine", 0.6, 1.0)
    sfx(T_NHOP1, "tap", 0.5, 1.2); sfx(15.8, "cheer", 0.35, 1.5); sfx(15.9, "laugh", 0.5, 1.8)
    sfx(T_LAUGH1 + 0.1, "gasp", 0.6, 0.9)
    sfx(16.1, "grumble", 0.6, 1.0)
    # 4: low battery -> dead -> batteries -> remote
    sfx(T_LOWB, "low_batt", 0.9, 1.0); sfx(T_LOWB + 0.6, "low_batt", 0.8, 1.0); sfx(T_LOWB + 1.2, "low_batt", 0.7, 0.97)
    sfx(T_DEAD, "power_off", 1.0, 0.9); sfx(T_DEAD + 0.05, "wind_down", 0.4, 1.4)
    sfx(T_DEAD + 0.15, "blip_down", 0.4, 0.7)
    sfx(T_SHAKE0, "shaker", 0.8, 1.0); sfx(T_SHAKE0 + 0.3, "shaker", 0.7, 1.1)
    sfx(T_POPLID, "cork_pop", 0.9, 1.1)
    sfx(T_BLAND1, "tink", 0.8, 1.1); sfx(T_BLAND1 + 0.13, "tink", 0.4, 1.3)
    sfx(T_BLAND2, "tink", 0.8, 1.25); sfx(T_BLAND2 + 0.14, "tink", 0.4, 1.4)
    sfx(T_POPLID + 0.55, "clank", 0.4, 1.6)
    sfx(T_DIVE, "whoosh", 0.7, 1.0); sfx(T_DIVE + 0.25, "clatter", 0.5, 1.3)
    sfx(T_GRAB, "slap", 0.6, 1.4); sfx(T_GRAB + 0.01, "slap", 0.5, 1.6)
    sfx(T_UP1 + 0.05, "zap", 0.6, 1.0); sfx(T_UP1 + 0.1, "grumble", 0.7, 1.0); sfx(20.7, "grumble", 0.5, 1.6)
    sfx(20.75, "low_batt", 0.35, 0.9)
    sfx(T_SPOT, "ding", 0.9, 1.0); sfx(T_SPOT + 0.04, "shine", 0.6, 1.3)
    sfx(T_LEAP, "whoosh", 0.9, 0.8); sfx(T_LEAP + 0.02, "boing", 0.5, 0.9); sfx(T_LEAP + 0.05, "yelp", 0.5, 1.0)
    sfx(T_FREEZE, "shutter", 0.6, 1.0)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
