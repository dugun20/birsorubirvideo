"""Grumpo & Nibbo — Episode 89: Game show final, only 1 buzzer (TV studio stage, 60 fps).

1 thing, 2 people: one big red buzzer on a pedestal between them, a golden trophy behind it.
Rule shown, not told: a lamp display counts 3-2-1-GO; a false start or a lost round opens the
loser's trapdoor - he drops into the foam-ball pit under the stage and a spring pops him back up.
Structure A (3 rounds + final twist) + F counter (ROUND 1/3 -> 3/3). Stars on the stage edge keep score.
  R1. Grumpo can't wait: slams on '1' -> wrong buzzer, red X, his trapdoor drops him, spring returns him
      with foam balls on his head. Nibbo gets a star.
  R2. Grumpo points up in fake shock, Nibbo looks up; GO - Grumpo calmly taps: purple, his star.
      Nibbo's trapdoor drops him; the spring shoots him onto Grumpo's head (the last foam ball pops off).
  R3. Final: nose to nose, trembling, heartbeat. GO - both slam at the exact same frame: TIE
      (dome half purple / half yellow, '=' on the display, both get a star).
  End (share): both lunge for the trophy, tug-of-war, it SNAPS into two halves, they fly back onto their
      trapdoors, both drop into the pit, both springs fire - they collide mid-air above the buzzer and
      the halves CLINK back into one trophy. They lift it together. Confetti.
Hook: "Who hits the" / "BUZZER FIRST?"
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




# ================================================================ EPISODE 89
rnd = random.Random(89)

FLOOR = 1360.0                 # stage top
SLAB_B = 1402.0                # stage slab bottom
GY = FLOOR - GR                # Grumpo centre standing
NY = FLOOR - NR
GX0, NX0 = 330.0, 770.0
TDG = (210.0, 450.0)           # Grumpo trapdoor span (hinge left)
TDN = (650.0, 890.0)           # Nibbo trapdoor span (hinge right)
PAD_Y = 1600.0                 # spring pad top (rest)
PAD_LOW = 1650.0               # compressed
PIT_TOP, PIT_BOT = 1665.0, 1790.0
BX, BY = 550.0, 1196.0         # buzzer plate centre (dome sits on it)
TB = 1128.0                    # trophy base y on its plinth
TS = 1.25                      # trophy scale
HX, HY = 72 * TS, 66 * TS      # handle grip offset from the base centre
PURP, YEL = "#9466e0", "#ffd23c"

# ---- timeline
C1 = (0.0, 0.5, 1.0)
T_FS = 1.22
T_UH = 1.42
T_TDG1 = 1.6
T_F1A, T_F1B = 1.66, 2.0
T_LAUNCH1 = 2.38
T_CLOSE1 = 2.8
T_UP1 = 3.15
T_NSTAR1 = 2.08
T_R2 = 3.75
C2 = (3.9, 4.45, 5.0)
GO2 = 5.55
T_POINT0, T_POINT1 = 4.0, 4.22
T_NLOOK0 = 4.3
T_PRESS2 = 5.62
T_GSTAR1 = 5.78
T_NBACK = 5.92
T_TDN2 = 6.12
T_F2A, T_F2B = 6.18, 6.48
T_LAUNCH2 = 6.8
T_CLOSE2 = 7.1
T_NHEAD = 7.42
T_NOFF0, T_NOFF1 = 7.8, 8.25
T_R3 = 8.3
T_STEP0, T_STEP1 = 8.35, 8.65
C3 = (8.75, 9.35, 9.95)
GO3 = 10.55
T_SLAM3 = 10.58
T_STARS3 = 10.78
T_LOOK = 10.9
T_UPLOOK = 11.18
T_GRAB0, T_GRAB1 = 11.38, 11.58
T_TUG0, T_TUG1 = 11.58, 12.48
T_SNAP = 12.48
T_BACK1 = 12.82
T_TD3 = 12.98
T_F3A, T_F3B = 13.04, 13.36
T_LAUNCH3 = 13.66
T_CLOSE3 = 13.95
T_CLINK = 14.12
T_TLAND = 14.42
T_LAND3 = 14.55
T_LOOK2 = 14.75
T_NHANDLE = 15.05
T_GHANDLE = 15.35
T_RAISE0, T_RAISE1 = 15.55, 15.9
T_WINK = 16.45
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


def ballistic(p, y0, y1, ya):
    """constant-gravity flight from y0 to y1 with apex ya (ya above both), p in 0..1."""
    a = math.sqrt(max(1e-6, y0 - ya))
    b = math.sqrt(max(1e-6, y1 - ya))
    pa = a / (a + b)
    if p < pa:
        q = 1 - p / pa
        return ya + (y0 - ya) * q * q
    q = (p - pa) / (1 - pa)
    return ya + (y1 - ya) * q * q


# ---------------------------------------------------------------- display / buzzer logic
def display_state(t):
    """what the countdown display on the pedestal shows."""
    for cs, go, fs in ((C1, None, T_FS), (C2, GO2, None), (C3, GO3, None)):
        pass
    if t < T_FS:
        return ("3" if t < C1[1] else "2" if t < C1[2] else "1"), "#e8403a"
    if t < T_R2:
        return "X", "#e8403a"
    if t < C2[0]:
        return "", "#2a2040"
    if t < GO2:
        return ("3" if t < C2[1] else "2" if t < C2[2] else "1"), "#e8403a"
    if t < T_PRESS2:
        return "GO", "#3fcf5a"
    if t < T_R3:
        return "G", PURP
    if t < C3[0]:
        return "", "#2a2040"
    if t < GO3:
        return ("3" if t < C3[1] else "2" if t < C3[2] else "1"), "#e8403a"
    if t < T_SLAM3:
        return "GO", "#3fcf5a"
    return "=", "split"


def dome_state(t):
    """dome colour + press depth."""
    press = 0.0
    col = "#e8303a"
    if T_FS <= t < T_FS + 0.25:
        press = math.sin(math.pi * seg(t, T_FS, T_FS + 0.25))
    if T_FS <= t < T_R2:
        col = "#ff2a2a" if int((t - T_FS) * 10) % 2 == 0 and t < T_FS + 0.9 else "#e8303a"
    if T_PRESS2 <= t < T_PRESS2 + 0.3:
        press = math.sin(math.pi * seg(t, T_PRESS2, T_PRESS2 + 0.3))
    if T_PRESS2 <= t < T_R3:
        col = PURP
    if T_SLAM3 <= t < T_SLAM3 + 0.25:
        press = math.sin(math.pi * seg(t, T_SLAM3, T_SLAM3 + 0.25)) * 1.3
    if t >= T_SLAM3:
        col = "split"
    return col, press


def stars(t):
    """lit stars on the stage edge: (grumpo_count, nibbo_count, last_bump_times)."""
    g = (1 if t >= T_GSTAR1 else 0) + (1 if t >= T_STARS3 else 0)
    n = (1 if t >= T_NSTAR1 else 0) + (1 if t >= T_STARS3 else 0)
    return g, n


def trap_angle(t, side):
    """flap rotation in degrees (0 closed, 92 open)."""
    a = 0.0
    if side == "g":
        for t0, t1 in ((T_TDG1, T_CLOSE1), (T_TD3, T_CLOSE3)):
            if t0 <= t < t1 + 0.2:
                op = eout(seg(t, t0, t0 + 0.14))
                cls = ein(seg(t, t1, t1 + 0.12))
                a = 92 * op * (1 - cls) + wob(t, t0 + 0.14, 0.4, 8, 30) * (1 - cls)
                if t >= t1 + 0.12:
                    a = wob(t, t1 + 0.12, 0.25, -3, 50)
    else:
        for t0, t1 in ((T_TDN2, T_CLOSE2), (T_TD3, T_CLOSE3)):
            if t0 <= t < t1 + 0.2:
                op = eout(seg(t, t0, t0 + 0.14))
                cls = ein(seg(t, t1, t1 + 0.12))
                a = 92 * op * (1 - cls) + wob(t, t0 + 0.14, 0.4, 8, 30) * (1 - cls)
                if t >= t1 + 0.12:
                    a = wob(t, t1 + 0.12, 0.25, -3, 50)
    return a


def pad_y(t, side):
    y = PAD_Y
    lands = ((T_F1B, T_LAUNCH1), (T_F3B, T_LAUNCH3)) if side == "g" else ((T_F2B, T_LAUNCH2), (T_F3B, T_LAUNCH3))
    for tl, tla in lands:
        if tl <= t < tla:
            y = lerp(PAD_Y, PAD_LOW, eout(seg(t, tl, tl + 0.12))) + 4 * math.sin((t - tl) * 30) * (1 - seg(t, tl, tla))
        elif tla <= t < tla + 0.6:
            k = t - tla
            y = lerp(PAD_LOW, PAD_Y, eout(seg(t, tla, tla + 0.06))) - 34 * math.sin(k * 26) * math.exp(-k * 6)
    return y


# ---------------------------------------------------------------- trophy
def trophy_pose(t, g, n, gh, nh):
    """returns list of (part, x_base, y_base, rot) pieces to draw."""
    if t < T_GRAB1:
        x, y, r = BX, TB, 0.0
        if T_UP1 - 0.02 <= t < T_UP1 + 0.4:
            r = wob(t, T_UP1, 0.4, 4, 40)
        if T_NHEAD <= t < T_NHEAD + 0.5:
            r = wob(t, T_NHEAD, 0.5, 5, 40)
        if T_SLAM3 <= t < T_SLAM3 + 0.6:
            r = wob(t, T_SLAM3, 0.6, 7, 45)
            y -= 10 * math.sin(math.pi * seg(t, T_SLAM3, T_SLAM3 + 0.2))
        return [("whole", x, y, r)]
    if t < T_SNAP:
        # held by both handles: base below the handles' midpoint
        hx = (gh[1][0] + nh[0][0]) / 2
        hy = (gh[1][1] + nh[0][1]) / 2
        r = 3 * math.sin(t * 38) * seg(t, T_TUG0, T_TUG1)
        return [("whole", hx, hy + HY, r)]
    if t < T_CLINK:
        # halves held in the hand closest to the trophy
        L = (gh[1][0] + HX, gh[1][1] + HY)
        R = (nh[0][0] - HX, nh[0][1] + HY)
        p = seg(t, T_SNAP, T_SNAP + 0.3)
        k = 1 - seg(t, T_CLINK - 0.3, T_CLINK)
        return [("L", L[0], L[1], (-14 * math.sin(math.pi * p) + 6 * math.sin(t * 11)) * k),
                ("R", R[0], R[1], (14 * math.sin(math.pi * p) - 6 * math.sin(t * 11)) * k)]
    if t < T_NHANDLE:
        p = seg(t, T_CLINK, T_TLAND)
        y = lerp(1075, TB, ein(p))
        r = (1 - p) * 20 * math.sin(t * 20)
        if t >= T_TLAND:
            y = TB - 14 * math.sin(math.pi * seg(t, T_TLAND, T_TLAND + 0.18))
            r = wob(t, T_TLAND, 0.4, 5, 40)
        return [("whole", BX, y, r)]
    # lifted together (raise)
    lift = eback(seg(t, T_RAISE0, T_RAISE1), 1.3) if t >= T_RAISE0 else 0.0
    y = TB - 4 * seg(t, T_GHANDLE, T_GHANDLE + 0.2) - 58 * lift + 3 * math.sin(t * 7) * seg(t, T_RAISE1, T_RAISE1 + 0.3)
    return [("whole", BX, y, 0.0)]


def trophy_svg(ctx, part, x, y, rot, crack=0.0, t=0.0):
    """golden two-handle cup; base centre at (x, y). part: whole / L / R."""
    body = (
        # handles
        '<path d="M-42 -88 Q -84 -90 -80 -64 Q -76 -42 -34 -42" fill="none" stroke="#221c2e" stroke-width="20" stroke-linecap="round"/>'
        '<path d="M42 -88 Q 84 -90 80 -64 Q 76 -42 34 -42" fill="none" stroke="#221c2e" stroke-width="20" stroke-linecap="round"/>'
        '<path d="M-42 -88 Q -84 -90 -80 -64 Q -76 -42 -34 -42" fill="none" stroke="#f2b51c" stroke-width="10" stroke-linecap="round"/>'
        '<path d="M42 -88 Q 84 -90 80 -64 Q 76 -42 34 -42" fill="none" stroke="#f2b51c" stroke-width="10" stroke-linecap="round"/>'
        # foot + stem
        '<path d="M-40 0 L 40 0 L 30 -16 L -30 -16Z" fill="#d18e12" stroke="#221c2e" stroke-width="6" stroke-linejoin="round"/>'
        '<rect x="-12" y="-40" width="24" height="26" fill="#e8a417" stroke="#221c2e" stroke-width="6"/>'
        '<ellipse cx="0" cy="-40" rx="22" ry="7" fill="#f2b51c" stroke="#221c2e" stroke-width="5"/>'
        # cup
        '<path d="M-52 -100 L 52 -100 Q 52 -46 0 -40 Q -52 -46 -52 -100Z" fill="#f6c02a" stroke="#221c2e" stroke-width="7" stroke-linejoin="round"/>'
        '<path d="M14 -100 L 52 -100 Q 52 -46 0 -40 Q 30 -60 14 -100Z" fill="#d99a10" opacity="0.9"/>'
        '<ellipse cx="0" cy="-100" rx="52" ry="11" fill="#ffe07a" stroke="#221c2e" stroke-width="6"/>'
        '<ellipse cx="0" cy="-99" rx="40" ry="6" fill="#c98a0c"/>'
        '<path d="M-38 -88 Q -36 -60 -14 -52" fill="none" stroke="#fff6c8" stroke-width="7" stroke-linecap="round" opacity="0.85"/>'
        # star emblem
        '<path d="M0 -84 L5 -74 L16 -73 L8 -66 L10 -55 L0 -61 L-10 -55 L-8 -66 L-16 -73 L-5 -74Z" fill="#fff3a8" stroke="#b07808" stroke-width="2.5"/>'
    )
    jag = "M0 -112 L -6 -96 L 5 -82 L -5 -68 L 6 -54 L -4 -40 L 4 -24 L -3 -8 L 0 4"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({TS})">']
    if part == "whole":
        o.append(body)
        if crack > 0:
            n = int(2 + crack * 7)
            pts = jag.split(" L ")
            d = " L ".join(pts[:n + 1])
            o.append(f'<path d="{d}" fill="none" stroke="#221c2e" stroke-width="{3 + 2*crack:.1f}" stroke-linejoin="round"/>')
    else:
        cid = ctx.uid("tc")
        if part == "L":
            clip = f'<path d="M-140 -140 L 0 -140 L 0 -112 L -6 -96 L 5 -82 L -5 -68 L 6 -54 L -4 -40 L 4 -24 L -3 -8 L 0 4 L 0 30 L -140 30Z"/>'
        else:
            clip = f'<path d="M140 -140 L 0 -140 L 0 -112 L -6 -96 L 5 -82 L -5 -68 L 6 -54 L -4 -40 L 4 -24 L -3 -8 L 0 4 L 0 30 L 140 30Z"/>'
        ctx.defs.append(f'<clipPath id="{cid}">{clip}</clipPath>')
        o.append(f'<g clip-path="url(#{cid})">{body}</g>')
        o.append(f'<path d="{jag}" fill="none" stroke="#221c2e" stroke-width="6" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- characters
def g_state(t):
    st = dict(x=GX0, y=GY, rot=0.0, sx=1.0, sy=1.0, face="glare", look=(0.6, 0), red=0.0, balls=0, hands=[None, None])
    hov = lambda: (498 + 3 * math.sin(t * 47), 1132 + 3 * math.cos(t * 53))
    # ---------- R1
    if t < T_FS:
        st["face"] = "glare" if t < 0.75 else "push"
        st["look"] = (1, 0) if t < 0.75 else (0.9, 0.4)
        st["rot"] = 6 + 2 * math.sin(t * 30) * seg(t, 0.6, 1.2)
        h = hov()
        if t > 1.04:   # wind up
            p = seg(t, 1.04, 1.16)
            h = (lerp(h[0], 470, p), lerp(h[1], 1040, eout(p)))
        st["hands"] = [None, h]
        st["sx"], st["sy"] = 1 + 0.03 * seg(t, 0.8, 1.2), 1 - 0.04 * seg(t, 0.8, 1.2)
    elif t < T_TDG1:
        st["face"] = "smug" if t < T_UH else "scared"
        st["look"] = (0.5, 0.6) if t < T_UH else (0, 1)
        p = seg(t, T_FS - 0.06, T_FS)
        st["hands"] = [None, (522, 1166 - 8 * (1 - p))]
        st["rot"] = 8
        if t >= T_UH:
            st["hands"] = [None, (lerp(522, 470, seg(t, T_UH, T_UH + 0.12)), lerp(1166, 1120, seg(t, T_UH, T_UH + 0.12)))]
            st["rot"] = 8 * (1 - seg(t, T_UH, T_UH + 0.1))
    elif t < T_LAUNCH1:
        p = seg(t, T_F1A, T_F1B)
        land = pad_y(t, "g") - GR
        st["y"] = lerp(GY, PAD_Y - GR, ein(p)) if t < T_F1B else land
        st["face"] = "yelp" if t < T_F1B else "squash"
        st["sx"], st["sy"] = (0.92, 1.1) if t < T_F1B else squash(t, T_F1B, 0.38, 0.28)
        st["hands"] = [(GX0 - 150, st["y"] - 120 - 10 * math.sin(t * 40)), (GX0 + 150, st["y"] - 120 + 10 * math.sin(t * 40))] if t < T_F1B else [None, None]
        st["rot"] = 10 * math.sin(t * 30) if t < T_F1B else 0
        if t >= T_F1B + 0.12:
            st["face"] = "dazed"
        st["balls"] = 2 if t >= T_F1B else 0
    elif t < T_UP1:
        p = seg(t, T_LAUNCH1, T_UP1)
        st["y"] = ballistic(p, PAD_LOW - GR, GY, 1010)
        st["rot"] = -360 * eio(seg(p, 0.05, 0.75))
        st["face"] = "yelp"
        st["sx"], st["sy"] = (0.9, 1.12) if p < 0.3 else (1, 1)
        st["balls"] = 2
    elif t < T_R2:
        st["face"] = "glare" if t > T_UP1 + 0.2 else "squash"
        st["sx"], st["sy"] = squash(t, T_UP1, 0.35, 0.25)
        st["red"] = 0.5 * seg(t, T_UP1 + 0.2, T_UP1 + 0.4)
        st["look"] = (1, 0)
        st["balls"] = 2 if t < 3.45 else 1
    # ---------- R2
    elif t < T_PRESS2:
        st["balls"] = 1
        st["red"] = 0.5 * (1 - seg(t, T_R2, T_R2 + 0.3))
        if t < T_POINT0:
            st["face"] = "susp"
            st["look"] = (1, 0)
            st["hands"] = [None, hov()]
        elif t < GO2:
            st["face"] = "yelp" if t < 4.9 else "smug"
            st["look"] = (0.5, -1) if t < 4.9 else (1, 0.2)
            p = eback(seg(t, T_POINT0, T_POINT1))
            if t < 4.9:
                st["hands"] = [(lerp(GX0 - 110, 250, p), lerp(GY, 1020, p)), hov()]
            else:
                q = seg(t, 4.9, 5.05)
                st["hands"] = [(lerp(250, GX0 - 120, q), lerp(1020, GY + 20, q)) if q < 1 else None, hov()]
            st["rot"] = -4 if t < 4.9 else 3
        else:
            st["face"] = "smug"
            st["hands"] = [None, hov()]
    elif t < T_R3:
        st["balls"] = 1
        st["face"] = "smug"
        st["look"] = (1, 0)
        p = seg(t, T_PRESS2, T_PRESS2 + 0.16)
        h = (lerp(498, 520, p), lerp(1132, 1166, p))
        if t > T_PRESS2 + 0.45:
            q = seg(t, T_PRESS2 + 0.45, T_PRESS2 + 0.6)
            h = (lerp(520, GX0 + 140, q), lerp(1166, GY + 30, q)) if q < 1 else None
        st["hands"] = [None, h]
        if T_NBACK <= t < T_NHEAD:
            st["face"] = "laugh" if T_F2A <= t < T_LAUNCH2 + 0.2 else "smug"
            st["look"] = (1, 0.5)
            if t >= T_LAUNCH2 + 0.2:
                st["face"] = "track"
                nx, ny = n_path_r2(t)
                dx, dy = nx - GX0, ny - GY
                d = math.hypot(dx, dy) + 1e-6
                st["look"] = (dx / d, dy / d)
        if T_NHEAD <= t < T_NOFF1 + 0.1:
            st["face"] = "squash" if t < T_NHEAD + 0.3 else "flat"
            st["sx"], st["sy"] = squash(t, T_NHEAD, 0.45, 0.22)
            st["balls"] = 0
            if t >= T_NOFF0:
                st["face"] = "glare"
        if t >= T_NOFF1 + 0.1:
            st["balls"] = 0
            st["face"] = "glare"
        if t >= T_NHEAD:
            st["balls"] = 0
    # ---------- R3
    elif t < T_SLAM3:
        st["x"] = kv(t, [(T_STEP0, GX0), (T_STEP1, 400)])
        st["face"] = "susp" if t < C3[1] else "careful"
        st["look"] = (1, 0)
        st["rot"] = 7 * seg(t, T_STEP0, T_STEP1) + 1.5 * math.sin(t * 40) * seg(t, C3[1], GO3)
        tr = seg(t, C3[1], GO3)
        st["sx"], st["sy"] = 1 + 0.02 * math.sin(t * 50) * tr, 1 - 0.02 * math.sin(t * 50) * tr
        st["hands"] = [None, (505 + 4 * tr * math.sin(t * 60), 1128 + 4 * tr * math.cos(t * 55))] if t > T_STEP1 else [None, None]
    elif t < T_GRAB0:
        st["x"] = 400
        p = seg(t, T_SLAM3 - 0.04, T_SLAM3)
        st["hands"] = [None, (522, 1166)]
        st["rot"] = 8
        st["face"] = "push" if t < T_LOOK else "track"
        st["look"] = (1, 0) if t < T_UPLOOK else (0.7, -1)
    elif t < T_SNAP:
        p = seg(t, T_GRAB0, T_GRAB1)
        tug = seg(t, T_TUG0, T_TUG1)
        st["x"] = lerp(400, 420, eout(p)) - 40 * eio(tug)
        st["y"] = GY - 40 * math.sin(math.pi * p) - 5 * tug
        st["rot"] = lerp(8, -12, tug) + 2 * math.sin(t * 40) * tug
        st["face"] = "track" if t < T_GRAB1 else "push"
        st["look"] = (0.7, -1)
        hx = lerp(455, 460, eout(p)) + 2 * math.sin(t * 41) * tug
        hy = lerp(1100, 1010, eout(p)) - 22 * eio(tug)
        st["hands"] = [None, (hx, hy)]
        st["red"] = 0.45 * tug
        st["sx"], st["sy"] = 1 + 0.05 * tug, 1 - 0.04 * tug
    elif t < T_F3A:
        p = seg(t, T_SNAP, T_BACK1)
        st["x"] = lerp(380, GX0, eout(p))
        st["y"] = GY - 70 * math.sin(math.pi * p)
        st["rot"] = -24 * math.sin(math.pi * p)
        st["face"] = "yelp" if t < T_BACK1 else ("squash" if t < T_BACK1 + 0.1 else "scared")
        st["look"] = (0, 1)
        if t >= T_BACK1:
            st["sx"], st["sy"] = squash(t, T_BACK1, 0.3, 0.2)
        q = eout(seg(t, T_SNAP, T_SNAP + 0.3))
        st["hands"] = [None, (lerp(460, st["x"] + 78, q), lerp(988, st["y"] - 110, q))]
    elif t < T_LAUNCH3:
        p = seg(t, T_F3A, T_F3B)
        st["y"] = lerp(GY, PAD_Y - GR, ein(p)) if t < T_F3B else pad_y(t, "g") - GR
        st["face"] = "yelp" if t < T_F3B else "squash"
        st["sx"], st["sy"] = (0.92, 1.1) if t < T_F3B else squash(t, T_F3B, 0.38, 0.28)
        st["hands"] = [(GX0 - 150, st["y"] - 110), (st["x"] + 78, st["y"] - 110)]
        if t >= T_F3B + 0.1:
            st["face"] = "dazed"
    elif t < T_LAND3:
        if t < T_CLINK:
            p = seg(t, T_LAUNCH3, T_CLINK)
            st["x"] = lerp(GX0, 382, eout(p))
            st["y"] = lerp(PAD_LOW - GR, 1102, eout(p))
            st["rot"] = 15 * math.sin(math.pi * p)
            st["face"] = "yelp"
            st["hands"] = [(st["x"] - 150, st["y"] - 60), (st["x"] + 78, st["y"] - 110)]
        else:
            p = seg(t, T_CLINK, T_LAND3)
            st["x"] = lerp(382, 410, p)
            st["y"] = ballistic(p, 1102, GY, 1080)
            st["face"] = "dazed"
            st["rot"] = -10 * math.sin(math.pi * p)
            st["hands"] = [None, None]
    else:
        st["x"] = 410
        st["sx"], st["sy"] = squash(t, T_LAND3, 0.35, 0.22)
        st["face"] = "dazed" if t < T_LAND3 + 0.15 else "glare"
        st["look"] = (1, 0)
        if t >= T_LOOK2 + 0.3:
            st["face"] = "track"
            st["look"] = (0.6, -0.8)
        if t >= T_NHANDLE + 0.1:
            st["face"] = "flat"
            st["look"] = (1, 0)
        if t >= T_GHANDLE:
            st["face"] = "soft" if t < T_RAISE0 else "grin"
        if t >= T_GHANDLE - 0.15:
            tp = trophy_pose(t, None, None, None, None)[0]
            st["hands"] = [None, (tp[1] - HX, tp[2] - HY)]
        if t >= T_RAISE0:
            st["y"] = GY - 30 * eback(seg(t, T_RAISE0, T_RAISE1), 1.3) * (1 - seg(t, T_RAISE1, T_RAISE1 + 0.3)) + 0
    return st


def n_path_r2(t):
    """Nibbo's flight from his pad onto Grumpo's head, then hop back."""
    if t < T_NHEAD:
        p = seg(t, T_LAUNCH2, T_NHEAD)
        x = lerp(NX0, GX0 + 6, eio(p))
        y = ballistic(p, PAD_LOW - NR, GY - GR - NR + 14, 930)
        return x, y
    if t < T_NOFF0:
        return GX0 + 6, GY - GR - NR + 14
    p = seg(t, T_NOFF0, T_NOFF1)
    return lerp(GX0 + 6, NX0, eio(p)), ballistic(p, GY - GR - NR + 14, NY, 990)


def n_state(t):
    st = dict(x=NX0, y=NY, rot=0.0, sx=1.0, sy=1.0, face="angry", look=(-1, 0), cheek=0.0, turn=0.0, hands=[None, None])
    hov = lambda: (602 + 3 * math.sin(t * 51), 1132 + 3 * math.cos(t * 43))
    if t < T_FS:
        st["face"] = "angry"
        st["rot"] = -6 - 2 * math.sin(t * 32) * seg(t, 0.6, 1.2)
        st["hands"] = [hov(), None]
    elif t < T_R2:
        st["hands"] = [(lerp(602, 640, seg(t, T_FS, T_FS + 0.2)), lerp(1132, 1180, seg(t, T_FS, T_FS + 0.2))), None]
        if t >= T_FS + 0.2:
            st["hands"] = [None, None]
        if t < T_TDG1:
            st["face"] = "wow"
            st["look"] = (-1, 0.3)
        elif t < T_UP1:
            st["face"] = "laugh"
            st["sy"] = 1 + 0.04 * math.sin(t * 30)
            st["rot"] = 4 * math.sin(t * 15)
            if t >= T_LAUNCH1 + 0.1:
                st["face"] = "gape"
                st["look"] = (-0.6, -1)
        else:
            st["face"] = "innocent"
            st["rot"] = -3
    elif t < T_NBACK:
        if t < T_POINT1:
            st["face"] = "angry"
            st["hands"] = [hov(), None]
        else:
            # looks up where Grumpo points, slowly turns head up/away
            st["face"] = "wow" if t < 4.75 else "reach"
            st["look"] = (-0.5, -1)
            st["rot"] = -14 * seg(t, T_NLOOK0, T_NLOOK0 + 0.25)
            st["hands"] = [None, None]
            st["turn"] = seg(t, T_NLOOK0, T_NLOOK0 + 0.25)
    elif t < T_TDN2:
        st["face"] = "gape"
        st["look"] = (-1, 0.2)
        st["rot"] = -14 * (1 - seg(t, T_NBACK, T_NBACK + 0.12))
        st["turn"] = 1 - seg(t, T_NBACK, T_NBACK + 0.12)
        st["sx"], st["sy"] = squash(t, T_NBACK, 0.25, -0.12)
    elif t < T_LAUNCH2:
        p = seg(t, T_F2A, T_F2B)
        st["y"] = lerp(NY, PAD_Y - NR, ein(p)) if t < T_F2B else pad_y(t, "n") - NR
        st["face"] = "gape" if t < T_F2B else "squeezed"
        st["look"] = (0, 1)
        st["sx"], st["sy"] = (0.92, 1.1) if t < T_F2B else squash(t, T_F2B, 0.35, 0.28)
        if t < T_F2B:
            st["hands"] = [(NX0 - 130, st["y"] - 110), (NX0 + 130, st["y"] - 110)]
    elif t < T_NOFF1:
        x, y = n_path_r2(t)
        st["x"], st["y"] = x, y
        if t < T_NHEAD:
            p = seg(t, T_LAUNCH2, T_NHEAD)
            st["rot"] = -540 * eio(p)
            st["face"] = "gape"
            st["sx"], st["sy"] = (0.88, 1.14) if p < 0.25 else (1, 1)
        elif t < T_NOFF0:
            st["face"] = "spinny"
            st["sx"], st["sy"] = squash(t, T_NHEAD, 0.3, 0.25)
        else:
            st["face"] = "sly"
            st["rot"] = 360 * eio(seg(t, T_NOFF0, T_NOFF1))
    elif t < T_SLAM3:
        st["x"] = kv(t, [(T_STEP0, NX0), (T_STEP1, 700)])
        st["sx"], st["sy"] = squash(t, T_NOFF1, 0.3, 0.2) if t < T_STEP0 else (1, 1)
        st["face"] = "angry"
        st["look"] = (-1, 0)
        tr = seg(t, C3[1], GO3)
        st["rot"] = -7 * seg(t, T_STEP0, T_STEP1) - 1.5 * math.sin(t * 43) * tr
        st["hands"] = [(595 + 4 * tr * math.sin(t * 57), 1128 + 4 * tr * math.cos(t * 61)), None] if t > T_STEP1 else [None, None]
        if tr > 0:
            st["face"] = "careful"
            st["cheek"] = 0.3 * tr
    elif t < T_GRAB0:
        st["x"] = 700
        st["hands"] = [(578, 1166), None]
        st["rot"] = -8
        st["face"] = "angry" if t < T_LOOK else "reach"
        st["look"] = (-1, 0) if t < T_UPLOOK else (-0.6, -1)
    elif t < T_SNAP:
        p = seg(t, T_GRAB0, T_GRAB1)
        tug = seg(t, T_TUG0, T_TUG1)
        st["x"] = lerp(700, 690, eout(p)) + 34 * eio(tug)
        st["y"] = NY - 70 * math.sin(math.pi * p)
        st["rot"] = lerp(-8, 14, tug) + 2 * math.sin(t * 43) * tug
        st["face"] = "reach" if t < T_GRAB1 else "careful"
        st["cheek"] = 0.8 * tug
        st["look"] = (-0.6, -1)
        hx = lerp(645, 640, eout(p)) + 2 * math.sin(t * 41) * tug
        hy = lerp(1100, 1010, eout(p)) - 22 * eio(tug)
        st["hands"] = [(hx, hy), None]
    elif t < T_F3A:
        p = seg(t, T_SNAP, T_BACK1)
        st["x"] = lerp(724, NX0, eout(p))
        st["y"] = NY - 90 * math.sin(math.pi * p)
        st["rot"] = 26 * math.sin(math.pi * p)
        st["face"] = "gape" if t < T_BACK1 else "wow"
        st["look"] = (0, 1)
        if t >= T_BACK1:
            st["sx"], st["sy"] = squash(t, T_BACK1, 0.3, 0.22)
        q = eout(seg(t, T_SNAP, T_SNAP + 0.3))
        st["hands"] = [(lerp(640, st["x"] - 78, q), lerp(988, st["y"] - 110, q)), None]
    elif t < T_LAUNCH3:
        p = seg(t, T_F3A, T_F3B)
        st["y"] = lerp(NY, PAD_Y - NR, ein(p)) if t < T_F3B else pad_y(t, "n") - NR
        st["face"] = "gape" if t < T_F3B else "squeezed"
        st["sx"], st["sy"] = (0.92, 1.1) if t < T_F3B else squash(t, T_F3B, 0.35, 0.28)
        st["hands"] = [(st["x"] - 78, st["y"] - 110), (NX0 + 130, st["y"] - 100)]
    elif t < T_LAND3:
        if t < T_CLINK:
            p = seg(t, T_LAUNCH3, T_CLINK)
            st["x"] = lerp(NX0, 718, eout(p))
            st["y"] = lerp(PAD_LOW - NR, 1102, eout(p))
            st["rot"] = -15 * math.sin(math.pi * p)
            st["face"] = "gape"
            st["hands"] = [(st["x"] - 78, st["y"] - 110), (st["x"] + 130, st["y"] - 40)]
        else:
            p = seg(t, T_CLINK, T_LAND3)
            st["x"] = lerp(718, 690, p)
            st["y"] = ballistic(p, 1102, NY, 1080)
            st["face"] = "spinny"
            st["rot"] = 12 * math.sin(math.pi * p)
    else:
        st["x"] = 690
        st["sx"], st["sy"] = squash(t, T_LAND3, 0.3, 0.22)
        st["face"] = "spinny" if t < T_LAND3 + 0.15 else "angry"
        st["look"] = (-1, 0)
        if t >= T_LOOK2:
            st["face"] = "watch"
            st["look"] = (-1, 0)
        if t >= T_LOOK2 + 0.3:
            st["face"] = "happy"
            st["look"] = (-0.5, -0.8)
        if t >= T_NHANDLE - 0.15:
            tp = trophy_pose(t, None, None, None, None)[0]
            st["hands"] = [(tp[1] + HX, tp[2] - HY), None]
            st["face"] = "happy"
            st["look"] = (-1, 0)
        if t >= T_RAISE0:
            st["face"] = "laugh"
            st["y"] = NY - 40 * eback(seg(t, T_RAISE0, T_RAISE1), 1.3) * (1 - seg(t, T_RAISE1, T_RAISE1 + 0.3))
        if t >= T_WINK:
            st["face"] = "wink"
            st["look"] = (0, 0)
    return st


# ---------------------------------------------------------------- world
BULBS = []
for k in range(23):
    a = math.pi * (k / 22)
    BULBS.append((550 - 330 * math.cos(a), 1290 - 420 * math.sin(a)))
PITBALLS = []
for k in range(150):
    x = rnd.uniform(110, 990)
    y = rnd.uniform(PIT_TOP + 4, PIT_BOT - 10)
    PITBALLS.append((x, y, rnd.uniform(15, 21), rnd.choice(["#ff5a6e", "#ffd23c", "#3ac0ff", "#5fd36a", "#ff9a3a", "#b98cff"])))
PITBALLS.sort(key=lambda b: b[1])
CONF = [(rnd.uniform(150, 950), rnd.uniform(0, 1), rnd.choice(["#ff5a6e", "#ffd23c", "#3ac0ff", "#5fd36a", "#ffffff", "#b98cff"]), rnd.uniform(0, 360), rnd.uniform(0.8, 1.3)) for _ in range(60)]


def world_back(t):
    o = []
    o.append('<rect x="-600" y="-400" width="2300" height="1800" fill="url(#wallG)"/>')
    # vertical light panels
    for k, x in enumerate(range(-160, 1300, 120)):
        o.append(f'<rect x="{x}" y="380" width="70" height="980" rx="10" fill="#3a2a7a" opacity="0.55"/>'
                 f'<rect x="{x+10}" y="400" width="12" height="940" rx="6" fill="#6a56c8" opacity="{0.25 + 0.15*math.sin(t*2 + k):.2f}"/>')
    # big arch frame behind the buzzer + chasing bulbs
    o.append('<path d="M190 1362 L190 1290 A360 440 0 0 1 910 1290 L910 1362" fill="none" stroke="#221c2e" stroke-width="54"/>'
             '<path d="M190 1362 L190 1290 A360 440 0 0 1 910 1290 L910 1362" fill="none" stroke="#e8a417" stroke-width="40"/>'
             '<path d="M190 1362 L190 1290 A360 440 0 0 1 910 1290 L910 1362" fill="none" stroke="#ffd25a" stroke-width="10" opacity="0.8"/>')
    o.append('<path d="M232 1362 L232 1290 A318 396 0 0 1 868 1290 L868 1362Z" fill="#2a1d5c"/>')
    # inner glow rays
    for k in range(9):
        a = math.radians(200 + k * 17.5)
        o.append(f'<path d="M550 1300 L{550 + 700*math.cos(a):.0f} {1300 + 700*math.sin(a):.0f} L{550 + 700*math.cos(a + 0.12):.0f} {1300 + 700*math.sin(a + 0.12):.0f}Z" fill="#4a35a8" opacity="0.5"/>')
    fast = 1.0
    if T_SLAM3 <= t < T_SLAM3 + 1.0 or t >= T_RAISE0:
        fast = 4.0
    flash_red = T_FS <= t < T_FS + 0.9
    for k, (x, y) in enumerate(BULBS):
        on = (int(t * 8 * fast) + k) % 3 == 0
        c = "#fff3b0" if on else "#c98a2a"
        if flash_red:
            c = "#ff5a4a" if int((t - T_FS) * 10) % 2 == 0 else "#7a2a2a"
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{c}" stroke="#221c2e" stroke-width="4"/>')
        if on and not flash_red:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="#fff3b0" opacity="0.25"/>')
    # side curtains
    for side in (-1, 1):
        x0 = 20 if side < 0 else 1080
        o.append(f'<path d="M{x0 - side*20} 380 L{x0 + side*150} 380 Q{x0 + side*120} 900 {x0 + side*175} 1362 L{x0 - side*20} 1362Z" fill="#b8243a" stroke="#221c2e" stroke-width="7" stroke-linejoin="round"/>')
        for j in range(3):
            xx = x0 + side * (30 + j * 40)
            o.append(f'<path d="M{xx} 400 Q{xx - side*12} 900 {xx + side*14} 1350" fill="none" stroke="#8a1428" stroke-width="10" stroke-linecap="round"/>')
        o.append(f'<path d="M{x0 + side*60} 395 Q{x0 + side*48} 900 {x0 + side*80} 1350" fill="none" stroke="#e85a6a" stroke-width="5" opacity="0.6" stroke-linecap="round"/>')
    # spotlight cones onto both spots
    for (sx, tx) in ((140, GX0), (960, NX0)):
        o.append(f'<path d="M{sx-20} 380 L{sx+20} 380 L{tx+170} {FLOOR} L{tx-170} {FLOOR}Z" fill="url(#beamG)" opacity="0.5"/>')
    return o


def stage_svg(t):
    o = []
    g_on, n_on = stars(t)
    # slab pieces (with holes for open trapdoors)
    ag, an = trap_angle(t, "g"), trap_angle(t, "n")
    pieces = [(-400, TDG[0]), (TDG[1], TDN[0]), (TDN[1], 1500)]
    if ag < 1:
        pieces.append(TDG)
    if an < 1:
        pieces.append(TDN)
    for (x0, x1) in pieces:
        o.append(f'<rect x="{x0}" y="{FLOOR}" width="{x1-x0}" height="{SLAB_B-FLOOR}" fill="#2b2338" stroke="#221c2e" stroke-width="6"/>'
                 f'<rect x="{x0+3}" y="{FLOOR+3}" width="{x1-x0-6}" height="7" fill="#6a5f88" opacity="0.8"/>')
    for (x0, x1), a, hinge in ((TDG, ag, TDG[0]), (TDN, an, TDN[1])):
        if a >= 1:
            sgn = 1 if hinge == x0 else -1
            o.append(f'<g transform="rotate({sgn*a:.1f} {hinge} {FLOOR})"><rect x="{x0}" y="{FLOOR}" width="{x1-x0}" height="{SLAB_B-FLOOR}" fill="#3a3050" stroke="#221c2e" stroke-width="6"/>'
                     f'<rect x="{x0+8}" y="{FLOOR+12}" width="{x1-x0-16}" height="18" rx="6" fill="#ffcf3a" opacity="0.8"/></g>'
                     f'<circle cx="{hinge}" cy="{FLOOR+20}" r="9" fill="#aab4c0" stroke="#221c2e" stroke-width="4"/>')
        else:
            # trapdoor outline + yellow-black hazard edge on the closed flap
            o.append(f'<rect x="{x0+4}" y="{FLOOR+12}" width="{x1-x0-8}" height="18" rx="6" fill="#ffcf3a" stroke="#221c2e" stroke-width="3"/>')
            for xx in range(int(x0) + 14, int(x1) - 10, 26):
                o.append(f'<path d="M{xx} {FLOOR+28} l12 -14 h8 l-12 14z" fill="#221c2e"/>')
            o.append(f'<path d="M{x0} {FLOOR} v{SLAB_B-FLOOR} M{x1} {FLOOR} v{SLAB_B-FLOOR}" stroke="#151020" stroke-width="5"/>')
    # score stars on the front edge, under each contestant (below the trapdoor hazard strip)
    for k in range(3):
        for (cx, lit, col) in ((GX0, g_on, PURP), (NX0, n_on, YEL)):
            x = cx - 50 + k * 50
            on = k < lit
            fill = col if on else "#4a4060"
            pts = " ".join(f"{x + (17 if j % 2 == 0 else 7) * math.cos(math.radians(-90 + j*36)):.1f},{FLOOR + 62 + (17 if j % 2 == 0 else 7) * math.sin(math.radians(-90 + j*36)):.1f}" for j in range(10))
            if on:
                o.append(f'<circle cx="{x}" cy="{FLOOR+62}" r="26" fill="{col}" opacity="0.35"/>')
            o.append(f'<polygon points="{pts}" fill="{fill}" stroke="#221c2e" stroke-width="4" stroke-linejoin="round"/>')
    return o


def under_svg(t):
    o = []
    o.append(f'<rect x="-400" y="{SLAB_B}" width="1900" height="{PIT_BOT - SLAB_B + 40}" fill="url(#underG)"/>')
    # stage plate strip with score stars sits below slab
    o.append(f'<rect x="-400" y="{SLAB_B}" width="1900" height="46" fill="#1e1830" stroke="#221c2e" stroke-width="5"/>')
    # wooden posts + cross beams
    for x in (60, 545, 1040):
        o.append(f'<rect x="{x-22}" y="{SLAB_B+46}" width="44" height="{PIT_TOP - SLAB_B - 30}" fill="#7a5638" stroke="#221c2e" stroke-width="5"/>'
                 f'<path d="M{x-10} {SLAB_B+60} v{PIT_TOP - SLAB_B - 60}" stroke="#93693f" stroke-width="6"/>')
    o.append(f'<path d="M60 {SLAB_B+70} L545 {PIT_TOP-30} M545 {SLAB_B+70} L60 {PIT_TOP-30} M545 {SLAB_B+70} L1040 {PIT_TOP-30} M1040 {SLAB_B+70} L545 {PIT_TOP-30}" stroke="#4a3424" stroke-width="10" opacity="0.6"/>')
    # cables + light under the stage
    o.append(f'<path d="M545 {SLAB_B+46} q-40 60 -120 70 q-90 10 -160 80" fill="none" stroke="#151020" stroke-width="8"/>')
    o.append(f'<circle cx="760" cy="{SLAB_B+70}" r="12" fill="#ffe27a" stroke="#221c2e" stroke-width="4"/>'
             f'<path d="M748 {SLAB_B+80} L700 {SLAB_B+230} L820 {SLAB_B+230} L772 {SLAB_B+80}Z" fill="#ffe27a" opacity="0.10"/>')
    # concrete floor under the pit
    o.append(f'<rect x="-400" y="{PIT_BOT+10}" width="1900" height="600" fill="#2e2540"/>')
    for k in range(-3, 14):
        for r in range(4):
            x = k * 110 + (55 if r % 2 else 0)
            o.append(f'<rect x="{x}" y="{PIT_BOT + 22 + r*46}" width="100" height="38" rx="5" fill="#3a3050" stroke="#221c2e" stroke-width="3"/>')
    # pit tub
    o.append(f'<rect x="96" y="{PIT_TOP-14}" width="908" height="{PIT_BOT - PIT_TOP + 24}" rx="18" fill="#3ac0ff" stroke="#221c2e" stroke-width="7"/>')
    o.append(f'<rect x="110" y="{PIT_TOP-2}" width="880" height="{PIT_BOT - PIT_TOP}" rx="12" fill="#1a6fa8"/>')
    return o


def spring_svg(x, top, t):
    o = []
    bot = PIT_BOT - 6
    n = 7
    h = bot - (top + 16)
    pts = [(x, bot)]
    for k in range(n * 2 + 1):
        y = bot - h * (k + 0.5) / (n * 2 + 1)
        pts.append((x + (46 if k % 2 == 0 else -46), y))
    pts.append((x, top + 16))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    o.append(f'<path d="{d}" fill="none" stroke="#221c2e" stroke-width="16" stroke-linejoin="round"/>'
             f'<path d="{d}" fill="none" stroke="#c9d2dc" stroke-width="8" stroke-linejoin="round"/>')
    return "".join(o)


def pad_svg(x, top):
    return (f'<rect x="{x-92}" y="{top}" width="184" height="26" rx="12" fill="#e8403a" stroke="#221c2e" stroke-width="6"/>'
            f'<rect x="{x-80}" y="{top+4}" width="160" height="7" rx="3" fill="#ff9a8a" opacity="0.8"/>')


def balls_svg(t, splashes):
    o = []
    for (x, y, r, c) in PITBALLS:
        dy = 0.0
        for (sx, st0, amp) in splashes:
            k = t - st0
            if 0 <= k < 0.8:
                d = abs(x - sx)
                if d < 260:
                    dy -= amp * (1 - d / 260) * math.sin(min(math.pi, k * 9)) * math.exp(-k * 3)
        o.append(f'<circle cx="{x:.1f}" cy="{y+dy:.1f}" r="{r:.1f}" fill="{c}" stroke="#221c2e" stroke-width="3.5"/>'
                 f'<circle cx="{x-r*0.35:.1f}" cy="{y+dy-r*0.35:.1f}" r="{r*0.28:.1f}" fill="#fff" opacity="0.55"/>')
    return "".join(o)


def ball_burst(x, y, t0, t, n=12, spread=260, up=320):
    p = seg(t, t0, t0 + 0.9)
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        r0 = random.Random(k * 7 + int(x)).random()
        vx = (k / (n - 1) - 0.5) * 2 * spread
        vy = up * (0.6 + 0.6 * r0)
        xx = x + vx * p
        yy = y - vy * p * 1.6 + 900 * p * p
        if yy > PIT_TOP + 40:
            continue
        c = ["#ff5a6e", "#ffd23c", "#3ac0ff", "#5fd36a", "#ff9a3a", "#b98cff"][k % 6]
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="17" fill="{c}" stroke="#221c2e" stroke-width="3.5"/>'
                 f'<circle cx="{xx-6:.1f}" cy="{yy-6:.1f}" r="5" fill="#fff" opacity="0.55"/>')
    return "".join(o)


def pedestal_svg(t):
    o = []
    # trophy plinth (behind the buzzer)
    o.append(f'<rect x="{BX-58}" y="{TB}" width="116" height="22" rx="8" fill="#5a3aa0" stroke="#221c2e" stroke-width="6"/>'
             f'<rect x="{BX-20}" y="{TB+20}" width="40" height="60" fill="#3e2a78" stroke="#221c2e" stroke-width="5"/>')
    # column
    o.append(f'<path d="M{BX-56} {FLOOR} L{BX-46} {BY+10} L{BX+46} {BY+10} L{BX+56} {FLOOR}Z" fill="#3b3f8f" stroke="#221c2e" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M{BX+20} {FLOOR} L{BX+18} {BY+10} L{BX+46} {BY+10} L{BX+56} {FLOOR}Z" fill="#2c2f70"/>'
             f'<rect x="{BX-78}" y="{BY}" width="156" height="20" rx="8" fill="#c9d2dc" stroke="#221c2e" stroke-width="6"/>')
    # display panel
    txt, col = display_state(t)
    o.append(f'<rect x="{BX-40}" y="{BY+46}" width="80" height="70" rx="10" fill="#14101e" stroke="#221c2e" stroke-width="5"/>')
    if col == "split":
        o.append(f'<rect x="{BX-34}" y="{BY+52}" width="34" height="58" rx="6" fill="{PURP}"/><rect x="{BX}" y="{BY+52}" width="34" height="58" rx="6" fill="{YEL}"/>'
                 f'<path d="M{BX-18} {BY+72} h36 M{BX-18} {BY+88} h36" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M{BX-18} {BY+72} h36 M{BX-18} {BY+88} h36" stroke="#221c2e" stroke-width="3" stroke-linecap="round" opacity="0.5"/>')
    elif txt in ("1", "2", "3"):
        o.append(f'<text x="{BX}" y="{BY+104}" font-family="Fredoka" font-weight="700" font-size="62" text-anchor="middle" fill="{col}">{txt}</text>')
    elif txt == "X":
        if int((t - T_FS) * 8) % 2 == 0 or t > T_FS + 1:
            o.append(f'<path d="M{BX-18} {BY+63} L{BX+18} {BY+99} M{BX+18} {BY+63} L{BX-18} {BY+99}" stroke="{col}" stroke-width="11" stroke-linecap="round"/>')
    elif txt == "GO":
        o.append(f'<circle cx="{BX}" cy="{BY+81}" r="26" fill="{col}"/><circle cx="{BX}" cy="{BY+81}" r="34" fill="{col}" opacity="0.3"/>')
    elif txt == "G":
        o.append(f'<circle cx="{BX}" cy="{BY+81}" r="26" fill="{PURP}"/><path d="M{BX-12} {BY+81} l9 9 l16 -18" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    # front stripes
    o.append(f'<path d="M{BX-52} {BY+136} H{BX+52} M{BX-54} {BY+150} H{BX+54}" stroke="#ffcf3a" stroke-width="5"/>')
    return "".join(o)


def dome_svg(ctx, t):
    col, press = dome_state(t)
    ry = 42 * (1 - 0.35 * min(1, press))
    rx = 58 * (1 + 0.08 * min(1, press))
    o = []
    glow = None
    if col == "split":
        cid = ctx.uid("dc")
        ctx.defs.append(f'<clipPath id="{cid}"><rect x="{BX-80}" y="{BY-60}" width="80" height="62"/></clipPath>')
        cid2 = ctx.uid("dc")
        ctx.defs.append(f'<clipPath id="{cid2}"><rect x="{BX}" y="{BY-60}" width="80" height="62"/></clipPath>')
        o.append(f'<circle cx="{BX}" cy="{BY-16}" r="110" fill="#fff6c8" opacity="{0.25 + 0.15*math.sin(t*20):.2f}"/>')
        o.append(f'<path d="M{BX-rx:.1f} {BY} A{rx:.1f} {ry:.1f} 0 0 1 {BX+rx:.1f} {BY}Z" fill="{PURP}" clip-path="url(#{cid})"/>'
                 f'<path d="M{BX-rx:.1f} {BY} A{rx:.1f} {ry:.1f} 0 0 1 {BX+rx:.1f} {BY}Z" fill="{YEL}" clip-path="url(#{cid2})"/>')
        o.append(f'<path d="M{BX-rx:.1f} {BY} A{rx:.1f} {ry:.1f} 0 0 1 {BX+rx:.1f} {BY}Z" fill="none" stroke="#221c2e" stroke-width="7"/>'
                 f'<path d="M{BX} {BY} V{BY-ry:.1f}" stroke="#221c2e" stroke-width="4"/>')
    else:
        if col != "#e8303a":
            glow = col
            o.append(f'<circle cx="{BX}" cy="{BY-16}" r="110" fill="{col}" opacity="{0.25 + 0.12*math.sin(t*20):.2f}"/>')
        o.append(f'<path d="M{BX-rx:.1f} {BY} A{rx:.1f} {ry:.1f} 0 0 1 {BX+rx:.1f} {BY}Z" fill="{col}" stroke="#221c2e" stroke-width="7"/>')
        o.append(f'<path d="M{BX+10:.1f} {BY-2} A{rx-10:.1f} {ry-8:.1f} 0 0 0 {BX+rx-8:.1f} {BY-2}Z" fill="#000" opacity="0.18"/>')
    o.append(f'<ellipse cx="{BX-20:.1f}" cy="{BY-ry*0.62:.1f}" rx="16" ry="7" fill="#fff" opacity="0.6" transform="rotate(-20 {BX-20:.1f} {BY-ry*0.62:.1f})"/>')
    return "".join(o)


def foam_ball(x, y, c="#3ac0ff", r=19):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="#221c2e" stroke-width="4"/>'
            f'<circle cx="{x-r*0.35:.1f}" cy="{y-r*0.35:.1f}" r="{r*0.28:.1f}" fill="#fff" opacity="0.6"/>')


def head_balls(g, t):
    """foam balls stuck on Grumpo's head after R1."""
    o = []
    if g["balls"] <= 0:
        return ""
    top = g["y"] - GR * g["sy"]
    pos = [(-34, -6, "#ff5a6e"), (30, -2, "#5fd36a")]
    for k in range(g["balls"]):
        dx, dy, c = pos[k] if g["balls"] == 2 else pos[0]
        a = math.radians(g["rot"])
        px, py = g["x"] + dx * math.cos(a) - (dy - GR * g["sy"]) * math.sin(a), g["y"] + dx * math.sin(a) + (dy - GR * g["sy"]) * math.cos(a)
        o.append(foam_ball(px, py + 6, c))
    return "".join(o)


def falling_ball(t):
    """the green ball rolls off Grumpo's head at 3.45; the red one pops off when Nibbo lands."""
    o = []
    p = seg(t, 3.45, 4.05)
    if 0 < p < 1:
        x = GX0 + 30 + 150 * p
        y = GY - GR - 4 + (-60 * math.sin(math.pi * min(1, p * 1.6)) if p < 0.62 else (p - 0.62) / 0.38 * (GR + 4 - 19))
        o.append(f'<g transform="rotate({p*400:.0f} {x:.1f} {y:.1f})">' + foam_ball(x, y, "#5fd36a") + '</g>')
    elif p >= 1 and t < T_STEP0:
        o.append(foam_ball(GX0 + 180, FLOOR - 19, "#5fd36a"))
    p2 = seg(t, T_NHEAD, T_NHEAD + 0.9)
    if 0 < p2 < 1:
        x = lerp(GX0 - 34, 70, p2)
        y = ballistic(p2, GY - GR, FLOOR - 19, 860)
        o.append(foam_ball(x, y, "#ff5a6e"))
    return "".join(o)


# ---------------------------------------------------------------- FX helpers
def confetti(t):
    if t < T_RAISE0:
        return ""
    o = []
    for k, (x, ph, c, r0, s) in enumerate(CONF):
        k0 = T_RAISE0 + ph * 0.9
        p = t - k0
        if p < 0:
            continue
        y = 700 + 330 * p * s
        if y > FLOOR + 10:
            continue
        xx = x + 40 * math.sin(p * 4 + ph * 9)
        rot = r0 + 300 * p * (1 if k % 2 else -1)
        o.append(f'<g transform="translate({xx:.1f} {y:.1f}) rotate({rot:.0f})"><rect x="-11" y="-5" width="22" height="10" fill="{c}" stroke="#221c2e" stroke-width="2.5"/></g>')
    return "".join(o)


def eq_sign(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    sc = eback(min(1, p * 4), 2.0)
    op = 1 if p < 0.8 else (1 - p) / 0.2
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})" opacity="{op:.2f}">'
            f'<circle r="54" fill="#ffffff" stroke="#221c2e" stroke-width="7"/>'
            f'<clipPath id="eqc"><rect x="-60" y="-60" width="60" height="120"/></clipPath>'
            f'<circle r="46" fill="{PURP}" clip-path="url(#eqc)"/><circle r="46" fill="{YEL}" clip-path="url(#eqc)" transform="scale(-1 1)"/>'
            f'<path d="M-24 -12 h48 M-24 12 h48" stroke="#ffffff" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M-24 -12 h48 M-24 12 h48" stroke="#221c2e" stroke-width="4" stroke-linecap="round" opacity="0.6"/></g>')


def x_mark(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    sc = eback(min(1, p * 4), 2.0)
    op = 1 if p < 0.8 else (1 - p) / 0.2
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f}) rotate({-8 + 6*math.sin(p*30):.1f})" opacity="{op:.2f}">'
            f'<path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="#221c2e" stroke-width="34" stroke-linecap="round"/>'
            f'<path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="#ff3a2a" stroke-width="22" stroke-linecap="round"/></g>')


def check_mark(x, y, p, col=PURP):
    if p <= 0 or p >= 1:
        return ""
    sc = eback(min(1, p * 4), 2.0)
    op = 1 if p < 0.8 else (1 - p) / 0.2
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})" opacity="{op:.2f}">'
            f'<circle r="50" fill="{col}" stroke="#221c2e" stroke-width="7"/>'
            f'<path d="M-22 2 l14 15 l28 -32" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></g>')


def heart_pop(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    yy = y - 80 * p
    sc = s * (0.6 + 0.6 * eout(min(1, p * 2)))
    return (f'<g transform="translate({x:.1f} {yy:.1f}) scale({sc:.2f})" opacity="{1 - max(0, p-0.6)/0.4:.2f}">'
            '<path d="M0 18 C -30 -4 -26 -30 -10 -30 C -2 -30 0 -22 0 -20 C 0 -22 2 -30 10 -30 C 26 -30 30 -4 0 18Z" fill="#ff5a7a" stroke="#221c2e" stroke-width="5"/></g>')


# ---------------------------------------------------------------- camera
CAM = [(0.0, (550, 1155, 1.40)), (1.45, (548, 1155, 1.42)), (1.85, (505, 1250, 1.36)), (2.35, (505, 1260, 1.36)),
       (2.85, (520, 1160, 1.38)), (3.7, (540, 1155, 1.40)), (4.5, (570, 1150, 1.42)), (5.7, (560, 1150, 1.44)),
       (6.1, (620, 1190, 1.38)), (6.6, (620, 1260, 1.36)), (7.0, (560, 1150, 1.36)), (7.6, (480, 1150, 1.40)),
       (8.3, (550, 1155, 1.40)), (8.75, (550, 1150, 1.44)), (10.5, (550, 1135, 1.62)), (10.75, (550, 1145, 1.50)),
       (11.5, (550, 1135, 1.48)), (12.45, (550, 1130, 1.52)), (12.95, (550, 1200, 1.38)), (13.4, (550, 1260, 1.36)),
       (13.75, (550, 1175, 1.38)), (14.6, (550, 1140, 1.42)), (DUR, (550, 1125, 1.48))]
SHAKES = [(T_FS, 7, 0.25), (T_F1B, 9, 0.3), (T_UP1, 6, 0.2), (T_PRESS2, 3, 0.15), (T_F2B, 6, 0.25), (T_NHEAD, 8, 0.25),
          (T_SLAM3, 14, 0.35), (T_SNAP, 10, 0.3), (T_BACK1, 7, 0.2), (T_F3B, 12, 0.35), (T_CLINK, 8, 0.25), (T_LAND3, 6, 0.2)]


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


EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#0e0818" stop-opacity="0.38"/></radialGradient>'
              '<linearGradient id="wallG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d1448"/><stop offset="0.6" stop-color="#3a2786"/><stop offset="1" stop-color="#5a3ab0"/></linearGradient>'
              '<linearGradient id="underG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2140"/><stop offset="1" stop-color="#1a1428"/></linearGradient>'
              '<linearGradient id="beamG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c8" stop-opacity="0.05"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0.55"/></linearGradient>')


# ---------------------------------------------------------------- draw
def draw_g(ctx, g, t):
    s = GS
    o = grumpo(ctx, g["x"], g["y"], s, "none", g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t)
    o += g_face5(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"])
    return o


def draw_n(ctx, n, t):
    turn = n.get("turn", 0.0)
    fx = n["x"] + 34 * turn
    fsx = n["sx"] * (1 - 0.3 * turn)
    o = (nibbo(ctx, n["x"], n["y"], NR, "none", rot=n["rot"], sx=n["sx"], sy=n["sy"])
         + n_face5(fx, n["y"] - 18 * turn, NR, n["rot"], fsx, n["sy"], n["face"], t, n["look"], n.get("cheek", 0.0)))
    return o


def gfull(ctx, g, t):
    gh = g["hands"]
    return arms_only(g["x"], g["y"], GR * min(g["sx"], g["sy"]), gh, "#7a4ccc", 13) + draw_g(ctx, g, t) + hands_only([h for h in gh if h], GFILL, 16)


def nfull(ctx, n, t):
    nh = n["hands"]
    return arms_only(n["x"], n["y"], NR * min(n["sx"], n["sy"]), nh, "#f0a21c", 10) + draw_n(ctx, n, t) + hands_only([h for h in nh if h], NB, 13)


def frame(t):
    ctx = Ctx()
    cxx, cyy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    if g["hands"][1] is None and t >= T_GRAB0 and t < T_CLINK:
        g["hands"][1] = (g["x"] + 78, g["y"] - 110)
    if n["hands"][0] is None and t >= T_GRAB0 and t < T_CLINK:
        n["hands"][0] = (n["x"] - 78, n["y"] - 110)
    pieces = trophy_pose(t, g, n, g["hands"], n["hands"])
    crack = seg(t, T_TUG0 + 0.2, T_SNAP) if T_TUG0 <= t < T_SNAP else 0.0

    L = world_back(t)
    L += under_svg(t)
    # springs + pads + balls (pit)
    gp, np_ = pad_y(t, "g"), pad_y(t, "n")
    L.append(spring_svg(GX0, gp, t) + spring_svg(NX0, np_, t))
    splashes = [(GX0, T_F1B, 40), (NX0, T_F2B, 34), (GX0, T_F3B, 44), (NX0, T_F3B, 40)]
    L.append(balls_svg(t, splashes))
    L.append(pad_svg(GX0, gp) + pad_svg(NX0, np_))
    L += stage_svg(t)
    # shadows on the stage
    for (cx, cy, r, base) in ((g["x"], g["y"], 130, GY), (n["x"], n["y"], 115, NY)):
        if cy < FLOOR - 40:
            L.append(shadow(cx, FLOOR - 4, r * cl(1 - (base - cy) / 500), 1.0))
    L.append(pedestal_svg(t))
    trophy_front = T_GRAB0 <= t < T_TLAND
    if not trophy_front:
        for (part, x, y, r) in pieces:
            L.append(trophy_svg(ctx, part, x, y, r, crack, t))
    L.append(dome_svg(ctx, t))
    # characters
    L.append(gfull(ctx, g, t))
    L.append(head_balls(g, t))
    L.append(nfull(ctx, n, t))
    if trophy_front:
        for (part, x, y, r) in pieces:
            L.append(trophy_svg(ctx, part, x, y, r, crack, t))
        # hands on top of the trophy handles
        if g["hands"][1]:
            L.append(hands_only([g["hands"][1]], GFILL, 16))
        if n["hands"][0]:
            L.append(hands_only([n["hands"][0]], NB, 13))
    elif t >= T_NHANDLE - 0.15:
        if g["hands"][1]:
            L.append(hands_only([g["hands"][1]], GFILL, 16))
        if n["hands"][0]:
            L.append(hands_only([n["hands"][0]], NB, 13))
    L.append(falling_ball(t))

    # ---------------- FX
    FX = []
    # opening stare-down
    if t < T_FS:
        FX.append(bolt(g["x"] + 70, g["y"] - 40, n["x"] - 60, n["y"] - 40, seg(t, 0.05, T_FS - 0.05), t))
        FX.append(sweat(g["x"] - 100, g["y"] - 70, (t * 1.9) % 1, 0.9))
        FX.append(sweat(n["x"] + 75, n["y"] - 60, (t * 2.1 + 0.4) % 1, 0.8))
    # R1 false start
    FX.append(impact(522, 1170, seg(t, T_FS, T_FS + 0.25), "#ffb0a0"))
    FX.append(x_mark(GX0 + 10, 975, seg(t, T_FS + 0.02, T_FS + 1.0)))
    FX.append(symbol(g["x"] - 10, g["y"] - GR - 50, "!", seg(t, T_UH, T_UH + 0.3), "#ff5a3a") if t < T_TDG1 + 0.1 else "")
    if T_F1A <= t < T_F1B:
        FX.append(speed_lines(g["x"], g["y"] - 150, -90, 0.8))
    FX.append(ball_burst(GX0, PAD_Y - 10, T_F1B, t, 12))
    if T_F1B + 0.1 <= t < T_LAUNCH1:
        FX.append(stars_ring(g["x"], g["y"] - GR - 30, t, 80))
    FX.append(check_mark(NX0, 1040, seg(t, T_NSTAR1 - 0.1, T_NSTAR1 + 1.0), YEL))
    FX.append(glint(NX0 - 50, FLOOR + 62, seg(t, T_NSTAR1, T_NSTAR1 + 0.4), 0.7))
    if T_LAUNCH1 <= t < T_LAUNCH1 + 0.3:
        FX.append(speed_lines(GX0, g["y"] + 150, 90, 0.8))
    FX.append(impact(GX0, FLOOR - 4, seg(t, T_UP1, T_UP1 + 0.25), "#ffffff"))
    FX.append(bolt(g["x"] + 80, g["y"] - 30, n["x"] - 60, n["y"] - 30, seg(t, T_UP1 + 0.25, T_R2), t))
    # R2 trick
    FX.append(symbol(g["x"] - 70, g["y"] - GR - 70, "!", seg(t, T_POINT1, T_POINT1 + 0.5), "#ff5a3a"))
    FX.append(symbol(n["x"] + 30, n["y"] - NR - 60, "?", seg(t, T_NLOOK0 + 0.25, 5.4), "#3a8fe0"))
    FX.append(impact(522, 1168, seg(t, T_PRESS2 + 0.14, T_PRESS2 + 0.35), "#e8d8ff"))
    FX.append(check_mark(GX0, 1040, seg(t, T_GSTAR1 - 0.1, T_GSTAR1 + 1.0), PURP))
    FX.append(glint(GX0 - 50, FLOOR + 62, seg(t, T_GSTAR1, T_GSTAR1 + 0.4), 0.7))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "!", seg(t, T_NBACK, T_NBACK + 0.35), "#ff5a3a") if t < T_TDN2 + 0.1 else "")
    if T_F2A <= t < T_F2B:
        FX.append(speed_lines(n["x"], n["y"] - 140, -90, 0.8))
    FX.append(ball_burst(NX0, PAD_Y - 10, T_F2B, t, 10, 220, 280))
    if T_LAUNCH2 <= t < T_LAUNCH2 + 0.3:
        FX.append(speed_lines(NX0, n["y"] + 140, 90, 0.8))
    FX.append(impact(GX0, GY - GR - 10, seg(t, T_NHEAD, T_NHEAD + 0.25), "#fff6a8"))
    if T_NHEAD + 0.1 <= t < T_NOFF0:
        FX.append(stars_ring(n["x"], n["y"] - NR - 15, t, 55))
    # R3 showdown
    if C3[0] <= t < T_SLAM3:
        FX.append(bolt(g["x"] + 75, g["y"] - 40, n["x"] - 60, n["y"] - 40, seg(t, C3[0], T_SLAM3 + 0.01), t))
        FX.append(sweat(g["x"] - 95, g["y"] - 70, ((t - C3[0]) * 2.2) % 1, 1.0))
        FX.append(sweat(n["x"] + 70, n["y"] - 60, ((t - C3[0]) * 2.4 + 0.5) % 1, 0.85))
        FX.append(sweat(g["x"] + 40, g["y"] - 100, ((t - C3[0]) * 2.0 + 0.3) % 1, 0.7))
    FX.append(impact(BX, BY - 30, seg(t, T_SLAM3, T_SLAM3 + 0.3), "#ffffff"))
    FX.append(burst_lines(BX, BY - 20, seg(t, T_SLAM3, T_SLAM3 + 0.45), 70, 210, 12, "#fff6a8", 8))
    FX.append(glint(GX0, FLOOR + 62, seg(t, T_STARS3, T_STARS3 + 0.4), 0.7))
    FX.append(glint(NX0, FLOOR + 62, seg(t, T_STARS3, T_STARS3 + 0.4), 0.7))
    FX.append(symbol(g["x"], g["y"] - GR - 50, "?", seg(t, T_LOOK, T_UPLOOK + 0.1), "#3a8fe0") if t < T_GRAB0 else "")
    FX.append(symbol(n["x"], n["y"] - NR - 50, "?", seg(t, T_LOOK + 0.05, T_UPLOOK + 0.12), "#3a8fe0") if t < T_GRAB0 else "")
    FX.append(glint(BX + 30, TB - 80, seg(t, T_UPLOOK, T_UPLOOK + 0.45), 1.0))
    if T_TUG0 <= t < T_SNAP:
        FX.append(sweat(g["x"] - 100, g["y"] - 60, ((t - T_TUG0) * 2.5) % 1, 0.9))
        FX.append(sweat(n["x"] + 70, n["y"] - 60, ((t - T_TUG0) * 2.7 + 0.5) % 1, 0.8))
    FX.append(impact(BX, 1050, seg(t, T_SNAP, T_SNAP + 0.25), "#fff6a8"))
    FX.append(burst_lines(BX, 1060, seg(t, T_SNAP, T_SNAP + 0.4), 40, 160, 10, "#fff6a8", 7))
    FX.append(symbol(g["x"] - 20, g["y"] - GR - 40, "!", seg(t, T_BACK1 + 0.04, T_TD3 + 0.08), "#ff5a3a") if t < T_F3A else "")
    FX.append(symbol(n["x"] + 10, n["y"] - NR - 40, "!", seg(t, T_BACK1 + 0.06, T_TD3 + 0.08), "#ff5a3a") if t < T_F3A else "")
    if T_F3A <= t < T_F3B:
        FX.append(speed_lines(g["x"], g["y"] - 150, -90, 0.8))
        FX.append(speed_lines(n["x"], n["y"] - 140, -90, 0.8))
    FX.append(ball_burst(GX0, PAD_Y - 10, T_F3B, t, 12))
    FX.append(ball_burst(NX0, PAD_Y - 10, T_F3B + 0.02, t, 12))
    if T_LAUNCH3 <= t < T_LAUNCH3 + 0.3:
        FX.append(speed_lines(GX0, PAD_Y - 60, 70, 0.8))
        FX.append(speed_lines(NX0, PAD_Y - 60, 110, 0.8))
    # clink!
    FX.append(impact(BX, 1030, seg(t, T_CLINK, T_CLINK + 0.3), "#fff6a8"))
    FX.append(burst_lines(BX, 1030, seg(t, T_CLINK, T_CLINK + 0.5), 60, 200, 12, "#ffffff", 8))
    FX.append(glint(BX - 40, 1000, seg(t, T_CLINK + 0.05, T_CLINK + 0.5), 1.1))
    FX.append(glint(BX + 46, 1040, seg(t, T_CLINK + 0.15, T_CLINK + 0.6), 0.8))
    if T_LAND3 <= t < T_LOOK2 + 0.2:
        FX.append(stars_ring(g["x"], g["y"] - GR - 30, t, 80))
        FX.append(stars_ring(n["x"], n["y"] - NR - 15, t, 55))
    FX.append(heart_pop(n["x"] + 30, n["y"] - NR - 30, seg(t, T_NHANDLE, T_NHANDLE + 0.9), 1.0))
    FX.append(glint(BX + 20, TB - 150, seg(t, T_RAISE1, T_RAISE1 + 0.5), 1.2))
    FX.append(confetti(t))
    FX.append(heart_pop(g["x"] - 40, g["y"] - GR - 30, seg(t, 16.0, 16.9), 1.1))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cxx:.1f} {-cyy:.1f})"
    light = f'<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#1d1448"/>'
           f'<g transform="{tr}">{"".join(L)}</g>' + light + '</svg>')
    layers = [hook_title(t + 0.12, "Who hits the", "BUZZER FIRST?")]
    if t < 11.4:
        if t < T_R2:
            layers.append(counter(t, "1/3", "ROUND", 0, 3))
        elif t < T_R3:
            layers.append(counter(t, "2/3", "ROUND", 1, 3, bump_t=T_R2))
        elif t < T_STARS3:
            layers.append(counter(t, "3/3", "ROUND", 2, 3, bump_t=T_R3))
        else:
            layers.append(counter(t, "TIE!", "", 3, 3, bump_t=T_STARS3))
    return overlay(svg, *layers)


# ---------------------------------------------------------------- sound
def build_sfx():
    # studio ambience: light crowd murmur bed
    for tt in (0.0, 4.0, 8.0, 12.0):
        sfx(tt, "chatter", 0.08, 0.9)
    # R1 countdown + false start
    sfx(0.0, "suspense", 0.35, 1.0)
    for c in C1:
        sfx(c, "count_beep", 0.7, 1.0)
    sfx(0.05, "grumble", 0.35, 1.0); sfx(0.5, "heartbeat", 0.35, 1.0)
    sfx(1.04, "slide_up", 0.3, 1.2)
    sfx(T_FS - 0.05, "whoosh", 0.6, 1.0); sfx(T_FS, "slap", 0.8, 0.9)
    sfx(T_FS + 0.02, "gs_wrong", 1.0, 1.0)
    sfx(T_FS + 0.1, "gasp", 0.4, 1.8)
    sfx(T_UH, "gulp", 0.6, 0.9)
    sfx(T_TDG1, "trapdoor", 0.9, 1.0)
    sfx(T_F1A, "fall_whistle", 0.5, 1.0); sfx(T_F1A + 0.02, "yelp", 0.7, 0.85)
    sfx(T_F1B, "ball_pit", 0.9, 1.0); sfx(T_F1B + 0.02, "sproing", 0.35, 0.8)
    sfx(T_F1B + 0.15, "tweet", 0.3, 1.4)
    sfx(T_NSTAR1, "gs_right", 0.6, 1.0); sfx(T_NSTAR1 + 0.05, "shine", 0.3, 1.4)
    sfx(1.85, "laugh", 0.6, 1.9); sfx(2.15, "laugh", 0.45, 2.0)
    sfx(1.9, "crowd_roar", 0.2, 1.4)
    sfx(T_LAUNCH1, "sproing", 1.0, 1.0); sfx(T_LAUNCH1 + 0.03, "zoom", 0.4, 1.2)
    sfx(T_CLOSE1, "seat_clack", 0.7, 0.8)
    sfx(T_UP1, "thud", 0.9, 0.9); sfx(T_UP1 + 0.03, "squish", 0.4, 1.0)
    sfx(T_UP1 + 0.2, "grumble", 0.7, 0.9); sfx(T_UP1 + 0.3, "steam", 0.25, 1.2)
    sfx(3.45, "ball_roll", 0.4, 1.4); sfx(3.95, "tink", 0.3, 1.6)
    sfx(3.25, "innocent_whistle", 0.4, 1.2)
    # R2: the fake 'look up!'
    sfx(T_R2, "ding", 0.4, 1.6)
    for c in C2:
        sfx(c, "count_beep", 0.7, 1.0)
    sfx(T_POINT0 + 0.05, "gasp", 0.7, 0.8); sfx(T_POINT1, "whoosh", 0.4, 1.4)
    sfx(T_NLOOK0 + 0.25, "blip", 0.35, 1.3)
    sfx(4.9, "sneak", 0.4, 1.0)
    sfx(GO2, "go_beep", 0.8, 1.0)
    sfx(T_PRESS2 + 0.14, "click", 0.6, 0.9); sfx(T_PRESS2 + 0.16, "gs_right", 0.8, 0.94)
    sfx(T_GSTAR1, "shine", 0.4, 1.2); sfx(T_GSTAR1, "clap", 0.25, 1.0); sfx(T_GSTAR1 + 0.12, "clap", 0.2, 1.1)
    sfx(T_NBACK, "gasp", 0.6, 1.8)
    sfx(T_TDN2, "trapdoor", 0.9, 1.15)
    sfx(T_F2A, "fall_whistle", 0.45, 1.3); sfx(T_F2A + 0.02, "yelp", 0.6, 1.8)
    sfx(T_F2B, "ball_pit", 0.8, 1.2)
    sfx(6.25, "laugh", 0.7, 0.85); sfx(6.6, "laugh", 0.55, 0.9)
    sfx(T_LAUNCH2, "sproing", 1.0, 1.25); sfx(T_LAUNCH2 + 0.04, "zoom", 0.45, 1.5)
    sfx(T_CLOSE2, "seat_clack", 0.6, 0.9)
    sfx(T_LAUNCH2 + 0.3, "gasp", 0.4, 0.8)
    sfx(T_NHEAD, "bonk", 1.0, 1.0); sfx(T_NHEAD + 0.02, "squish", 0.5, 1.2); sfx(T_NHEAD + 0.05, "pop", 0.5, 1.2)
    sfx(T_NHEAD + 0.1, "tweet", 0.35, 1.6)
    sfx(T_NHEAD + 0.3, "ball_roll", 0.3, 1.6); sfx(T_NHEAD + 0.85, "tink", 0.25, 1.5)
    sfx(7.5, "crowd_roar", 0.18, 1.5)
    sfx(T_NOFF0, "hop", 0.6, 1.5); sfx(T_NOFF1, "thud", 0.4, 1.6); sfx(T_NOFF0 + 0.15, "whoosh", 0.3, 1.8)
    sfx(T_NOFF0 + 0.1, "grumble", 0.5, 1.0)
    # R3: final showdown
    sfx(T_R3, "ding", 0.4, 1.4)
    sfx(T_STEP0, "footstep", 0.35, 0.8); sfx(T_STEP0 + 0.12, "footstep", 0.3, 1.4)
    sfx(C3[0] - 0.05, "suspense", 0.5, 0.9)
    for k, c in enumerate(C3):
        sfx(c, "count_beep", 0.75, 1.0)
        sfx(c + 0.2, "heartbeat", 0.4 + 0.15 * k, 1.0 + 0.1 * k)
    sfx(9.9, "shiver", 0.3, 1.2)
    sfx(GO3, "go_beep", 0.9, 1.0)
    sfx(T_SLAM3 - 0.04, "whoosh", 0.7, 0.9)
    sfx(T_SLAM3, "slap", 1.0, 0.85); sfx(T_SLAM3, "slap", 0.8, 1.3)
    sfx(T_SLAM3 + 0.02, "gs_right", 0.6, 0.94); sfx(T_SLAM3 + 0.02, "gs_wrong", 0.45, 1.0)
    sfx(T_STARS3, "shine", 0.5, 1.0)
    sfx(T_LOOK, "blip", 0.3, 1.0); sfx(T_LOOK + 0.05, "blip", 0.3, 1.5)
    sfx(T_UPLOOK, "shine", 0.6, 1.3)
    sfx(T_GRAB0, "whoosh", 0.7, 1.1); sfx(T_GRAB1, "glove_catch", 0.6, 1.0); sfx(T_GRAB1 + 0.02, "tink", 0.5, 1.2)
    sfx(T_TUG0, "strain", 0.7, 1.0); sfx(T_TUG0 + 0.05, "strain", 0.5, 1.8)
    sfx(T_TUG0 + 0.3, "creak", 0.5, 1.6); sfx(T_TUG0 + 0.6, "creak", 0.5, 1.9)
    sfx(T_SNAP, "snap", 1.0, 0.8); sfx(T_SNAP + 0.01, "metal_crash", 0.5, 1.4)
    sfx(T_SNAP + 0.04, "yelp", 0.5, 0.9); sfx(T_SNAP + 0.06, "yelp", 0.4, 1.9)
    sfx(T_BACK1, "thud", 0.7, 0.9); sfx(T_BACK1 + 0.01, "thud", 0.5, 1.5)
    sfx(T_BACK1 + 0.06, "gulp", 0.5, 1.0)
    sfx(T_TD3, "trapdoor", 1.0, 0.95); sfx(T_TD3 + 0.02, "trapdoor", 0.6, 1.2)
    sfx(T_F3A, "fall_whistle", 0.5, 1.1); sfx(T_F3A + 0.02, "yelp", 0.6, 0.85); sfx(T_F3A + 0.04, "yelp", 0.5, 1.8)
    sfx(T_F3B, "ball_pit", 1.0, 0.95); sfx(T_F3B + 0.03, "ball_pit", 0.6, 1.2)
    sfx(T_LAUNCH3, "sproing", 1.0, 1.0); sfx(T_LAUNCH3 + 0.02, "sproing", 0.6, 1.3); sfx(T_LAUNCH3 + 0.05, "zoom", 0.5, 1.2)
    sfx(T_CLOSE3, "seat_clack", 0.6, 0.85)
    sfx(T_CLINK, "tink", 1.0, 1.0); sfx(T_CLINK + 0.01, "ding", 0.8, 1.2); sfx(T_CLINK + 0.05, "shine", 0.6, 1.1)
    sfx(T_TLAND, "clank", 0.5, 1.4)
    sfx(T_LAND3, "thud", 0.7, 1.0); sfx(T_LAND3 + 0.02, "thud", 0.5, 1.6); sfx(T_LAND3 + 0.1, "tweet", 0.35, 1.5)
    sfx(T_LOOK2 + 0.2, "grumble", 0.4, 1.0)
    sfx(T_NHANDLE, "pop", 0.4, 1.6); sfx(T_NHANDLE + 0.05, "kiss", 0.3, 1.4)
    sfx(T_GHANDLE, "sigh", 0.5, 0.9); sfx(T_GHANDLE + 0.1, "tink", 0.3, 1.3)
    sfx(T_RAISE0, "gs_right", 0.8, 1.0); sfx(T_RAISE0 + 0.02, "party_horn", 0.5, 1.0)
    sfx(T_RAISE0 + 0.05, "cheer", 0.6, 1.0); sfx(T_RAISE0 + 0.1, "crowd_roar", 0.45, 1.1)
    for k in range(10):
        sfx(T_RAISE0 + 0.15 + k * 0.11, "clap", 0.25, 0.9 + 0.2 * (k % 3))
    sfx(T_RAISE1 + 0.1, "laugh", 0.5, 1.9)
    sfx(T_WINK, "blip", 0.4, 1.6)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
