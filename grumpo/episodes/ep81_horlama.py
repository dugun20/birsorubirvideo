"""Grumpo & Nibbo — Episode 81: The snorer in the tent (camping night, 60 fps).

Cross-section of a dome tent at night (lantern, clothesline with three socks, mesh window, pegs + guy lines
in the ground section). Grumpo sleeps in his sleeping bag wearing fluffy EARMUFFS and snores so hard the tent
breathes with him. Nibbo, wide awake with eye bags, tries to stop the snoring (structure: E chain - every fix
makes the next snore bigger; no counter). Ending: they make peace / share (with a sting).
  1. Nibbo clamps Grumpo's mouth shut: the blocked snore rumbles into Nibbo, who buzzes like a jackhammer
     until the mouth pops open - SNORK - and Nibbo is fired into the tent wall, which bounces him like a
     trampoline back into his bag.
  2. Nibbo stuffs a sock into the snoring mouth: the next inhale sucks the other two socks off the line
     too... and the exhale machine-guns all three back at Nibbo; the last one sticks on his face (stinky).
  3. Nibbo rolls Grumpo onto his side (the classic fix): silence, crickets, Nibbo finally sleeps... Grumpo
     rolls back the whole way, out of his bag and on top of Nibbo (pancake), and the MEGA snore lifts the
     whole tent off its pegs; it lands with a thud.
  4. The thud wakes Grumpo. He sees wrecked Nibbo, understands, takes off his own earmuffs and puts them on
     Nibbo, who falls asleep instantly. Grumpo smiles and settles... and Nibbo starts a tiny squeaky snore.
     Grumpo's eyes snap open; he sinks into his bag, eye twitching.
Hook: "How do you stop" / "A SNORER?"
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



# ================================================================ EPISODE 81
GHOME = (370.0, 1532.0)
NHOME = (712.0, 1568.0)
NG = (548.0, 1598.0)            # Nibbo standing next to Grumpo (in front of the bags)
WALLHIT = (862.0, 1432.0)
DCX, DBASE, RX, RY = 540.0, 1700.0, 440.0, 520.0
FLOOR = 1712.0
GBAG_TOP, NBAG_TOP = 1650.0, 1662.0
TAN = "#ffb56a"

# snore cycles: (inhale start, exhale start, exhale end, strength)
CYC = [(-0.35, 0.42, 1.12, 1.0), (1.22, 1.72, 2.4, 1.15), (5.2, 5.7, 6.3, 1.0),
       (7.08, 7.95, 8.7, 1.75), (8.85, 9.3, 9.85, 0.95), (12.72, 13.3, 14.15, 2.4)]
BLOCK_IN0, BLOCK_IN1, T_POP, T_POP1 = 2.6, 3.05, 4.0, 4.55

# Nibbo / story beats
T_IDEA1 = 2.45
T_HOP1A, T_HOP1B = 2.55, 2.95
T_CLAMP = 3.05
T_FLY0, T_WALL, T_WALL1, T_LAND1 = 4.0, 4.42, 4.6, 4.98
T_SMACK = 5.05
T_LOOKUP = 6.35
T_HOP2A, T_GRAB, T_HOP2B = 6.48, 6.74, 7.02
T_STUFF0, T_STUFF1 = 7.1, 7.32
T_SUCK_B, T_SUCK_A = 7.42, 7.6
T_SHOT = [(7.97, 8.06), (8.12, 8.2), (8.27, 8.35)]
T_KNOCK_LAND = 8.62
T_PEEL, T_FLING = 9.0, 9.36
T_HOP3A, T_HOP3B = 9.92, 10.26
T_PUSH0, T_PUSH1 = 10.3, 10.8
T_HOP4A, T_HOP4B = 10.85, 11.25
T_CONTENT, T_NSLEEP = 11.35, 11.55
T_MUMBLE, T_ROLL0, T_NWAKE, T_ROLL1 = 11.9, 12.0, 12.38, 12.6
T_LIFT0, T_LIFT1 = 13.34, 14.16
T_PEGS = 13.4
T_GWAKE, T_GLOOK = 14.38, 14.6
T_GHOP0, T_GHOP1 = 14.78, 15.22
T_NBOING = 14.88
T_REAL = 15.62
T_MUFF0, T_MUFF1, T_MUFF2 = 15.86, 16.2, 16.66
T_GSMILE, T_GSLEEP = 16.8, 17.3
T_SQ = [17.62, 18.32, 19.18]
T_SINK0, T_SINK1 = 18.6, 19.15
DUR = 19.9


def bump(t, a, b):
    p = seg(t, a, b)
    return math.sin(math.pi * p)


def inhale(t):
    """inhale fill level 0..S (lungs) and its strength."""
    for a, b, c, s in CYC:
        if a <= t < b:
            return s * eio(seg(t, a, b))
        if b <= t < c:
            return s * (1 - eout(seg(t, b, b + 0.25)))
    if BLOCK_IN0 <= t < T_POP:
        return 1.0 * eio(seg(t, BLOCK_IN0, BLOCK_IN1)) + 0.25 * seg(t, BLOCK_IN1, T_POP)
    if T_POP <= t < T_POP1:
        return 1.25 * (1 - eout(seg(t, T_POP, T_POP + 0.2)))
    return 0.0


def exhale(t):
    """exhale blast 0..S."""
    for a, b, c, s in CYC:
        if b <= t < c:
            p = seg(t, b, c)
            return s * min(1, p * 8) * (1 - p) ** 0.8
    if T_POP <= t < T_POP1:
        p = seg(t, T_POP, T_POP1)
        return 1.5 * min(1, p * 10) * (1 - p) ** 0.8
    return 0.0


def snore_phase(t):
    """'in' / 'out' / None"""
    for a, b, c, s in CYC:
        if a <= t < b:
            return "in", s
        if b <= t < c:
            return "out", s
    if BLOCK_IN0 <= t < BLOCK_IN1:
        return "in", 1.0
    if T_POP <= t < T_POP1:
        return "out", 1.5
    return None, 0


def wall_bow(t):
    b = 0.55 * exhale(t) - 0.42 * inhale(t)
    if T_LIFT0 <= t < T_LIFT1 + 0.4:
        b = max(b, 1.2 * (1 - seg(t, T_LIFT1, T_LIFT1 + 0.4)))
    if T_LIFT1 <= t < T_LIFT1 + 0.6:
        k = t - T_LIFT1
        b += -0.6 * math.exp(-k * 6) * math.cos(k * 22)
    for ts in T_SQ:
        if ts <= t < ts + 0.5:
            b += 0.05 * bump(t, ts, ts + 0.5)
    return b


def lift(t):
    if T_LIFT0 <= t < T_LIFT1:
        p = seg(t, T_LIFT0, T_LIFT1)
        return 240 * (1 - (2 * p - 1) ** 2) ** 0.9
    return 0.0


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#0a0820" stop-opacity="0"/><stop offset="1" stop-color="#0a0820" stop-opacity="0.45"/></radialGradient>'
    '<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1436"/><stop offset="0.6" stop-color="#22306a"/><stop offset="1" stop-color="#3a4a86"/></linearGradient>'
    '<radialGradient id="tentin" cx="0.5" cy="0.45" r="0.7"><stop offset="0" stop-color="#ffc57a"/><stop offset="0.55" stop-color="#f29a48"/><stop offset="1" stop-color="#c8642c"/></radialGradient>'
    '<radialGradient id="lglow"><stop offset="0" stop-color="#fff3c0" stop-opacity="0.55"/><stop offset="0.45" stop-color="#ffd27a" stop-opacity="0.22"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="dirtn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4630"/><stop offset="1" stop-color="#3e2a20"/></linearGradient>'
    '<radialGradient id="moonglow"><stop offset="0.3" stop-color="#fff8d8" stop-opacity="0.5"/><stop offset="1" stop-color="#fff8d8" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="bagG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3fb0c8"/><stop offset="1" stop-color="#2a7f9c"/></linearGradient>'
    '<linearGradient id="bagN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd06a"/><stop offset="1" stop-color="#4ea446"/></linearGradient>'
)


# ---------------------------------------------------------------- outside world
def night_bg(t):
    o = [f'<rect x="-400" y="600" width="1900" height="1200" fill="url(#night)"/>']
    rnd = random.Random(81)
    for k in range(46):
        x, y = rnd.uniform(-200, 1300), rnd.uniform(700, 1500)
        r = rnd.uniform(2, 5)
        tw = 0.55 + 0.45 * math.sin(t * rnd.uniform(1.5, 4) + k)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff8e0" opacity="{tw:.2f}"/>')
    o.append('<circle cx="880" cy="1250" r="120" fill="url(#moonglow)"/>'
             '<circle cx="880" cy="1250" r="44" fill="#fff4c8" stroke="#e8d79a" stroke-width="4"/>'
             '<circle cx="866" cy="1240" r="8" fill="#eadfb0"/><circle cx="894" cy="1266" r="6" fill="#eadfb0"/>')
    # dark hills + pines
    o.append(f'<path d="M-400 1560 Q 0 1440 300 1520 T 900 1500 T 1500 1530 V1720 H-400Z" fill="#1c2a4c"/>')
    for k, (x, s) in enumerate([(20, 1.1), (110, 0.9), (190, 1.25), (930, 1.2), (1010, 0.95), (1090, 1.15), (-60, 1.0)]):
        h = 230 * s
        o.append(f'<path d="M{x} {1712-h:.0f} L{x+60*s:.0f} {1712-h*0.55:.0f} L{x+34*s:.0f} {1712-h*0.55:.0f} L{x+80*s:.0f} {1712-h*0.15:.0f} L{x-80*s:.0f} {1712-h*0.15:.0f} '
                 f'L{x-34*s:.0f} {1712-h*0.55:.0f} L{x-60*s:.0f} {1712-h*0.55:.0f}Z" fill="#14203c" stroke="#0c1428" stroke-width="4" stroke-linejoin="round"/>'
                 f'<rect x="{x-10*s:.0f}" y="{1712-h*0.15:.0f}" width="{20*s:.0f}" height="{h*0.15:.0f}" fill="#0c1428"/>')
    return "".join(o)


def ground(t, ex):
    o = [f'<rect x="-400" y="{FLOOR}" width="1900" height="900" fill="url(#dirtn)"/>']
    rnd = random.Random(7)
    jump = 6 * ex
    for k in range(34):
        x = -300 + k * 50 + rnd.uniform(-15, 15)
        y = FLOOR + 50 + rnd.uniform(0, 520)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y - (jump if k % 3 == 0 and y < FLOOR + 120 else 0):.0f}" rx="{rnd.uniform(6,14):.0f}" ry="{rnd.uniform(4,8):.0f}" fill="#2e1e16" opacity="0.6"/>')
    for (x, y, rx, ry) in [(260, 1900, 52, 30), (820, 1960, 64, 36), (520, 2120, 46, 26), (60, 2060, 40, 24)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#6e6c7e" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#9a98aa"/>')
    # roots
    o.append(f'<path d="M140 {FLOOR+4} q20 60 -10 110 q-20 40 6 90 M140 {FLOOR+60} q30 20 50 70" fill="none" stroke="#2a1a12" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M960 {FLOOR+4} q-30 50 0 100 q24 50 -6 100" fill="none" stroke="#2a1a12" stroke-width="7" stroke-linecap="round"/>')
    # worm in a tunnel (wiggles harder when the snore hits)
    wx, wy = 640, 1860
    o.append(f'<path d="M{wx-120} {wy} q60 -40 120 0 q60 40 120 0" fill="none" stroke="#2a1a12" stroke-width="46" stroke-linecap="round" opacity="0.55"/>')
    amp = 6 + 10 * ex
    pts = []
    for i in range(9):
        u = i / 8
        pts.append((wx - 50 + 100 * u, wy + 6 + amp * math.sin(u * 7 + t * 9)))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="{d}" fill="none" stroke="#f08aa0" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>')
    hx, hy = pts[-1]
    if ex > 0.6:
        o.append(f'<circle cx="{hx-3:.1f}" cy="{hy-2:.1f}" r="3.5" fill="#fff"/><circle cx="{hx+5:.1f}" cy="{hy-2:.1f}" r="3.5" fill="#fff"/>'
                 f'<circle cx="{hx-3:.1f}" cy="{hy-2:.1f}" r="1.6" fill="{OL}"/><circle cx="{hx+5:.1f}" cy="{hy-2:.1f}" r="1.6" fill="{OL}"/>')
    else:
        o.append(f'<path d="M{hx-6:.1f} {hy-2:.1f} h5 M{hx+3:.1f} {hy-2:.1f} h5" stroke="{OL}" stroke-width="2.5" stroke-linecap="round"/>')
    # grass band
    o.append(f'<rect x="-400" y="{FLOOR-12}" width="1900" height="22" fill="#2f6a44" stroke="{OL}" stroke-width="5"/>')
    for k in range(-6, 30):
        x = k * 48 + 10
        o.append(f'<path d="M{x} {FLOOR-10} l6 -20 l5 18 l7 -24 l5 24z" fill="#3c8256" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>')
    return "".join(o)


PEGS = [(150.0, -1), (930.0, 1)]
GUY_ATT = [(205.0, 1470.0), (875.0, 1470.0)]


def guy_lines_and_pegs(t, L):
    o = []
    for (px, side), (ax, ay) in zip(PEGS, GUY_ATT):
        ay2 = ay - L
        if t < T_PEGS:
            top = (px, FLOOR - 8)
            o.append(f'<path d="M{ax:.1f} {ay2:.1f} L{top[0]:.1f} {top[1]:.1f}" stroke="#f4ecd8" stroke-width="5"/>')
            o.append(peg(px, FLOOR + 40, 0))
        elif t < T_LIFT1 + 0.35:
            # yanked: dangles under the attachment point
            k = t - T_PEGS
            sw = 30 * math.exp(-k * 2) * math.sin(k * 9) * side
            pxx, pyy = ax + side * 40 + sw, ay2 + 150 - 40 * math.exp(-k * 5)
            if t >= T_LIFT1:
                q = seg(t, T_LIFT1, T_LIFT1 + 0.35)
                pxx, pyy = lerp(pxx, px + side * 30, q), lerp(pyy, FLOOR - 20, q)
            o.append(f'<path d="M{ax:.1f} {ay2:.1f} L{pxx:.1f} {pyy-48:.1f}" stroke="#f4ecd8" stroke-width="5"/>')
            o.append(peg(pxx, pyy, sw * 0.8 + side * 20))
        else:
            px2 = px + side * 30
            o.append(f'<path d="M{ax:.1f} {ay2:.1f} Q {px2-side*30:.1f} {FLOOR-10:.1f} {px2:.1f} {FLOOR-30:.1f}" fill="none" stroke="#f4ecd8" stroke-width="5"/>')
            o.append(peg(px2 + side * 40, FLOOR - 18, side * 84))
        if T_PEGS <= t < T_PEGS + 0.5:
            o.append(burst_lines(px, FLOOR, seg(t, T_PEGS, T_PEGS + 0.4), 20, 90, 8, "#c89a6a", 6))
    # hole left behind
    if t >= T_PEGS:
        for px, side in PEGS:
            o.append(f'<path d="M{px-9} {FLOOR} V{FLOOR+70} Q {px} {FLOOR+80} {px+9} {FLOOR+70} V{FLOOR}Z" fill="#24160f"/>')
    return "".join(o)


def peg(x, y, rot):
    """tent peg, local origin = middle of the shaft."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><path d="M-6 -48 h12 v80 l-6 16 l-6 -16z" fill="#c9d1dc" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M-6 -48 q-18 -2 -18 -14 h12" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/><path d="M-6 -48 q-18 -2 -18 -14 h12" fill="none" stroke="#c9d1dc" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M-2 -40 v64" stroke="#ffffff" stroke-width="3" opacity="0.7"/></g>')


# ---------------------------------------------------------------- tent
def dome_pts(t, L, bow, hit=0.0):
    pts = []
    ex = exhale(t)
    N = 60
    th0 = math.atan2((DBASE - WALLHIT[1]) / RY, (WALLHIT[0] - DCX) / RX)
    for i in range(N + 1):
        th = math.pi * i / N
        rx = RX * (1 + 0.055 * bow)
        ry = RY * (1 + 0.045 * bow)
        rip = (7 * ex) * math.sin(th * 16 - t * 34) * math.sin(th)
        g = hit * 80 * math.exp(-((th - th0) / 0.18) ** 2)
        x = DCX + (rx + rip + g) * math.cos(th)
        y = DBASE - L - (ry + rip + g * 0.8) * math.sin(th)
        pts.append((x, y))
    return pts


def wall_hit(t):
    if T_WALL - 0.04 <= t < T_WALL1 + 0.25:
        if t < T_WALL1:
            return eout(seg(t, T_WALL - 0.04, T_WALL1))
        k = t - T_WALL1
        return math.exp(-k * 9) * math.cos(k * 26)
    return 0.0


def tent_back(t, L, pts):
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "Z"
    o = [f'<defs><clipPath id="domec"><path d="{d}"/></clipPath></defs>',
         f'<path d="{d}" fill="url(#tentin)"/>',
         '<g clip-path="url(#domec)">']
    # seams (back wall) - arcs from apex
    for k, f in enumerate([0.42, 0.75]):
        for sgn in (-1, 1):
            pts2 = []
            for i in range(31):
                th = math.pi / 2 + sgn * (math.pi / 2) * i / 30
                x = DCX + RX * f * math.cos(th)
                y = DBASE - L - RY * math.sin(th)
                pts2.append((x, y))
            dd = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts2)
            o.append(f'<path d="{dd}" fill="none" stroke="#c4672e" stroke-width="7" opacity="0.65"/>'
                     f'<path d="{dd}" fill="none" stroke="#ffd09a" stroke-width="2.5" opacity="0.6" transform="translate(5 0)"/>')
    # mesh window (stars through it)
    wx, wy = 352, 1300 - L
    o.append(f'<circle cx="{wx}" cy="{wy:.1f}" r="54" fill="#1c2656" stroke="#8a4a22" stroke-width="9"/>')
    o.append(f'<circle cx="{wx+16}" cy="{wy-14:.1f}" r="4" fill="#fff8e0"/><circle cx="{wx-20}" cy="{wy+10:.1f}" r="3" fill="#fff8e0"/><circle cx="{wx+4}" cy="{wy+26:.1f}" r="2.5" fill="#fff8e0"/>')
    for k in range(-4, 5):
        o.append(f'<path d="M{wx+k*12} {wy-52:.1f} V{wy+52:.1f} M{wx-52} {wy+k*12:.1f} H{wx+52}" stroke="#8a6a8a" stroke-width="1.6" opacity="0.6"/>')
    o.append(f'<path d="M{wx-62} {wy:.1f} a62 62 0 0 1 124 0" fill="none" stroke="#e8c070" stroke-width="5" stroke-dasharray="6 6"/>')
    # lantern glow (moves with lantern)
    lx, ly = lantern_pos(t, L)
    o.append(f'<circle cx="{lx:.1f}" cy="{ly+30:.1f}" r="460" fill="url(#lglow)"/>')
    # floor
    o.append(f'<rect x="0" y="{DBASE-L-4:.1f}" width="1080" height="30" fill="#9a4c26"/>')
    o.append('</g>')
    return "".join(o)


def tent_rim(t, pts, L):
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    o = [f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="40" stroke-linejoin="round"/>',
         f'<path d="{d}" fill="none" stroke="#ff8a3a" stroke-width="28" stroke-linejoin="round"/>',
         f'<path d="{d}" fill="none" stroke="#ffbf7a" stroke-width="7" stroke-linejoin="round" transform="translate(0 -6)" opacity="0.8"/>']
    # pole sleeves (little loops)
    for i in range(6, 60, 9):
        x, y = pts[i]
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#3a3a52" stroke="{OL}" stroke-width="3"/>')
    # base corners
    o.append(f'<rect x="{pts[0][0]-30:.1f}" y="{DBASE-L-10:.1f}" width="40" height="22" rx="6" fill="#3a3a52" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{pts[-1][0]-10:.1f}" y="{DBASE-L-10:.1f}" width="40" height="22" rx="6" fill="#3a3a52" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def lantern_pos(t, L):
    ang = lantern_ang(t)
    a = math.radians(ang)
    ax, ay = DCX, DBASE - L - RY * (1 + 0.045 * wall_bow(t)) + 22
    return ax + 100 * math.sin(a), ay + 100 * math.cos(a)


def lantern_ang(t):
    a = -14 * inhale(t) + 12 * exhale(t) * math.sin(t * 11)
    if T_LIFT1 <= t < T_LIFT1 + 1.5:
        k = t - T_LIFT1
        a += 30 * math.exp(-k * 2.5) * math.sin(k * 9)
    if 7.95 <= t < 9.2:
        k = t - 7.95
        a += 34 * math.exp(-k * 2.2) * math.sin(k * 8)
    return a + 2 * math.sin(t * 1.3)


def lantern(t, L):
    ang = lantern_ang(t)
    ax, ay = DCX, DBASE - L - RY * (1 + 0.045 * wall_bow(t)) + 22
    lx, ly = lantern_pos(t, L)
    fl = 1 + 0.12 * math.sin(t * 23) + 0.06 * math.sin(t * 37)
    return (f'<path d="M{ax:.1f} {ay:.1f} L{lx:.1f} {ly:.1f}" stroke="{OL}" stroke-width="5"/>'
            f'<g transform="translate({lx:.1f} {ly:.1f}) rotate({-ang:.1f})">'
            f'<path d="M-14 -4 q14 -22 28 0" fill="none" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-26" y="0" width="52" height="14" rx="5" fill="#3a3a52" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="-22" y="14" width="44" height="54" rx="12" fill="#fff2b8" stroke="{OL}" stroke-width="5"/>'
            f'<g transform="translate(0 46) scale(1 {fl:.2f})"><path d="M0 -26 Q 12 -6 0 4 Q -12 -6 0 -26Z" fill="#ffb02a" stroke="#d45a0a" stroke-width="3"/><path d="M0 -14 Q 5 -4 0 1 Q -5 -4 0 -14Z" fill="#fff3a8"/></g>'
            f'<path d="M-14 22 v38" stroke="#ffffff" stroke-width="5" opacity="0.7" stroke-linecap="round"/>'
            f'<rect x="-26" y="66" width="52" height="12" rx="5" fill="#3a3a52" stroke="{OL}" stroke-width="4"/></g>')


# ---------------------------------------------------------------- clothesline + socks
LINE_Y = 1352.0
LX0, LX1 = 236.0, 844.0
SOCKS = {"A": (300.0, "#ffd23c", "#ff6a3a"), "B": (448.0, "#6ccf7a", "#ffffff"), "C": (640.0, "#a678e8", "#ffd23c")}


def line_y(x, t, L):
    u = (x - LX0) / (LX1 - LX0)
    sag = 20 + 10 * inhale(t) * (1 if T_SUCK_B - 0.3 < t < 7.95 else 0.3)
    return LINE_Y - L + sag * 4 * u * (1 - u)


def sock(x, y, ang, col, stripe, s=1.0, stretch=1.0):
    """hanging sock, origin at the top cuff."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({s:.2f} {s*stretch:.2f})">'
            f'<path d="M-14 0 h28 v52 q0 12 10 16 l14 6 q10 6 4 16 q-6 8 -18 4 l-30 -10 q-10 -4 -8 -20z" fill="{col}" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>'
            f'<path d="M-14 8 h28 M-14 18 h28" stroke="{stripe}" stroke-width="5"/>'
            f'<path d="M-14 0 h28 v6 h-28z" fill="#ffffff" stroke="{OL}" stroke-width="3"/>'
            f'<path d="M14 76 q8 4 14 8" stroke="{stripe}" stroke-width="5" fill="none" stroke-linecap="round"/></g>')


def pin(x, y, rot=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><rect x="-5" y="-12" width="10" height="26" rx="3" fill="#e0b07a" stroke="{OL}" stroke-width="3"/>'
            f'<circle cx="0" cy="0" r="3" fill="#8a8a9a"/></g>')


def g_mouth(g):
    """world position of Grumpo's mouth."""
    dx, dy = rv(0, 66 * GS * g["sy"], g["rot"])
    return g["x"] + dx, g["y"] + dy


def sock_state(t, key, g, n):
    """(x, y, ang, s, stretch) or None (inside Grumpo)."""
    x0, _, _ = SOCKS[key]
    ly = line_y(x0, t, 0)
    hang = (x0, ly - 4, 2 * math.sin(t * 1.7 + x0) - 8 * inhale(t) * (1 if x0 > 400 else 0.4), 1.0, 1.0)
    mx, my = g_mouth(g)
    if key == "C":
        if t < T_GRAB:
            return hang
        if t < T_STUFF0:
            h = n["hands"][1] if n["hands"] else (n["x"], n["y"])
            return h[0] - 6, h[1] - 10, -20 + 60 * seg(t, T_GRAB, T_HOP2B), 1.0, 1.0
        if t < T_STUFF1:
            p = eio(seg(t, T_STUFF0, T_STUFF1))
            return lerp(n["hands"][1][0], mx, p), lerp(n["hands"][1][1] - 10, my - 30, p), 70 + 30 * p, 1 - 0.6 * p, 1.0
        t_shot, t_hit = T_SHOT[0]
    elif key == "B":
        if t < T_SUCK_B:
            return hang
        if t < T_SUCK_B + 0.18:
            p = ein(seg(t, T_SUCK_B, T_SUCK_B + 0.18))
            return lerp(x0, mx, p), lerp(ly, my - 20, p), lerp(0, -120, p), 1 - 0.5 * p, 1 + 0.8 * p
        t_shot, t_hit = T_SHOT[1]
    else:
        if t < T_SUCK_A:
            return hang
        if t < T_SUCK_A + 0.2:
            p = ein(seg(t, T_SUCK_A, T_SUCK_A + 0.2))
            return lerp(x0, mx, p), lerp(ly, my - 20, p), lerp(0, 160, p), 1 - 0.5 * p, 1 + 0.8 * p
        t_shot, t_hit = T_SHOT[2]
    if t < t_shot:
        return None
    if t < t_hit:
        p = seg(t, t_shot, t_hit)
        tx, ty = n["x"] - 20, n["y"] - 20
        return lerp(mx + 20, tx, p), lerp(my - 10, ty, p), -90 + 30 * p, 0.5 + 0.6 * p, 1.6 - 0.6 * p
    # after the hit
    k = t - t_hit
    if key == "A":
        if t < T_PEEL:
            return n["x"] - 16, n["y"] - 52, -80, 1.15, 1.0   # stuck across Nibbo's face
        if t < T_FLING:
            h = n["hands"][0]
            return h[0] + 10, h[1] - 6, -30 + 20 * math.sin(t * 12), 1.0, 1.0
        p = seg(t, T_FLING, T_FLING + 0.45)
        if p < 1:
            return lerp(n["hands"][0][0], 878, p), lerp(n["hands"][0][1], 1690, p) - 260 * 4 * p * (1 - p), 720 * p, 1.0, 1.0
        return 878, 1690, 100, 1.0, 1.0
    # B / C fall to the floor
    land = (598.0, 1674.0, 75) if key == "C" else (812.0, 1676.0, -80)
    hx, hy = n["x"] - 20, n["y"] - 20
    p = seg(t, t_hit, t_hit + 0.35)
    if p < 1:
        return lerp(hx, land[0], p), lerp(hy, land[1], p) - 120 * 4 * p * (1 - p), lerp(-60, land[2], p), 1.0, 1.0
    return land[0], land[1], land[2], 1.0, 1.0


def pins_svg(t, L):
    o = []
    for key, tt in (("C", T_GRAB), ("B", T_SUCK_B), ("A", T_SUCK_A)):
        x0 = SOCKS[key][0]
        ly = line_y(x0, t, L)
        if t < tt:
            o.append(pin(x0, ly - 2, 0))
        else:
            p = seg(t, tt, tt + 0.55)
            fx = x0 + (40 if key == "C" else -30) * p
            fy = lerp(ly, 1690 - L, p * p) - 60 * math.sin(math.pi * min(1, p * 1.4))
            o.append(pin(fx, fy, 540 * p if p < 1 else 90))
    return "".join(o)


def clothesline(t, L):
    pts = [(LX0 + (LX1 - LX0) * i / 20, line_y(LX0 + (LX1 - LX0) * i / 20, t, L)) for i in range(21)]
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="7"/><path d="{d}" fill="none" stroke="#f4ecd8" stroke-width="3"/>'
            f'<circle cx="{LX0}" cy="{LINE_Y-L:.1f}" r="8" fill="#3a3a52" stroke="{OL}" stroke-width="3"/><circle cx="{LX1}" cy="{LINE_Y-L:.1f}" r="8" fill="#3a3a52" stroke="{OL}" stroke-width="3"/>')


# ---------------------------------------------------------------- sleeping bags
def sleeping_bag(cx, top, w, fill, dark, L, occupied=True, puff=0.0):
    bot = FLOOR + 2 - L
    top = top - L
    hw = w / 2
    if occupied:
        d = (f"M{cx-hw:.1f} {bot:.1f} L{cx-hw:.1f} {top+26:.1f} Q {cx-hw:.1f} {top:.1f} {cx-hw+40:.1f} {top-2:.1f} "
             f"Q {cx:.1f} {top-14-puff*10:.1f} {cx+hw-40:.1f} {top-2:.1f} Q {cx+hw:.1f} {top:.1f} {cx+hw:.1f} {top+26:.1f} L{cx+hw:.1f} {bot:.1f}Z")
    else:
        top2 = bot - 30
        d = (f"M{cx-hw-10:.1f} {bot:.1f} L{cx-hw-6:.1f} {top2+10:.1f} Q {cx:.1f} {top2-6:.1f} {cx+hw+6:.1f} {top2+10:.1f} L{cx+hw+10:.1f} {bot:.1f}Z")
    o = [f'<path d="{d}" fill="{fill}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>']
    if occupied:
        o.append(f'<path d="M{cx-hw+6:.1f} {top+20:.1f} Q {cx:.1f} {top+8:.1f} {cx+hw-6:.1f} {top+20:.1f}" fill="none" stroke="#ffffff" stroke-width="8" opacity="0.45" stroke-linecap="round"/>')
        for k in range(1, 3):
            yy = top + 14 + k * ((bot - top - 14) / 3)
            o.append(f'<path d="M{cx-hw+10:.1f} {yy:.1f} H{cx+hw-10:.1f}" stroke="{dark}" stroke-width="4" stroke-dasharray="14 8"/>')
        o.append(f'<path d="M{cx+hw-26:.1f} {top+6:.1f} V{bot-4:.1f}" stroke="{dark}" stroke-width="5"/>'
                 f'<rect x="{cx+hw-33:.1f}" y="{top+12:.1f}" width="14" height="20" rx="4" fill="#d8dde6" stroke="{OL}" stroke-width="3"/>')
    else:
        o.append(f'<path d="M{cx-hw+20:.1f} {bot-14:.1f} H{cx+hw-20:.1f}" stroke="{dark}" stroke-width="4" stroke-dasharray="14 8"/>')
    return "".join(o)


def hood(cx, top, rx, ry, col, occupied):
    """back half / hood of the sleeping bag, behind the sleeper."""
    if occupied:
        return (f'<path d="M{cx-rx:.1f} {top+20:.1f} Q {cx-rx:.1f} {top-ry*1.6:.1f} {cx:.1f} {top-ry*1.62:.1f} Q {cx+rx:.1f} {top-ry*1.6:.1f} {cx+rx:.1f} {top+20:.1f}Z" '
                f'fill="{col}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                f'<path d="M{cx-rx+22:.1f} {top:.1f} Q {cx-rx+22:.1f} {top-ry*1.35:.1f} {cx:.1f} {top-ry*1.38:.1f} Q {cx+rx-22:.1f} {top-ry*1.35:.1f} {cx+rx-22:.1f} {top:.1f}" '
                f'fill="none" stroke="#ffffff" stroke-width="5" opacity="0.25"/>')
    return (f'<path d="M{cx-rx:.1f} {FLOOR-20:.1f} Q {cx:.1f} {FLOOR-70:.1f} {cx+rx:.1f} {FLOOR-20:.1f}Z" fill="{col}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')


# ---------------------------------------------------------------- props: earmuffs, Z, rings
def earmuffs(x, y, s, rot, sx=1.0, sy=1.0, open_=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">'
            f'<path d="M{-118*open_:.1f} -8 Q -110 -170 0 -168 Q 110 -170 {118*open_:.1f} -8" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
            f'<path d="M{-118*open_:.1f} -8 Q -110 -170 0 -168 Q 110 -170 {118*open_:.1f} -8" fill="none" stroke="#5a6ad8" stroke-width="10" stroke-linecap="round"/>'
            + "".join(f'<g transform="translate({sg*126*open_:.1f} 6)">'
                      f'<circle r="40" fill="#ff6f8f" stroke="{OL}" stroke-width="6"/>'
                      + "".join(f'<circle cx="{34*math.cos(a):.1f}" cy="{34*math.sin(a):.1f}" r="12" fill="#ff6f8f" stroke="{OL}" stroke-width="4"/>' for a in [k * math.pi / 4 for k in range(8)])
                      + '<circle r="34" fill="#ff6f8f"/><circle cx="-10" cy="-12" r="10" fill="#ffb0c4"/></g>' for sg in (-1, 1)) +
            '</g>')


def z_icon(x, y, s, rot, op):
    if op <= 0.01:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            f'<path d="M-22 -22 H22 L-22 22 H22" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M-22 -22 H22 L-22 22 H22" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>')


def snore_fx(t, g):
    """Z's + sound arcs from Grumpo's mouth on each exhale."""
    o = []
    mx, my = g_mouth(g)
    starts = [(b, c, s) for a, b, c, s in CYC] + [(T_POP, T_POP1 + 0.2, 1.5)]
    for b, c, s in starts:
        if b <= t < c + 0.9:
            mdx = -math.sin(math.radians(g["rot"]))
            dirx = -1 if mdx < -0.3 else 1
            for k in range(3):
                t0 = b + k * 0.12
                p = seg(t, t0, t0 + 1.1)
                if 0 < p < 1:
                    sc = (0.6 + 0.35 * s) * (0.5 + 0.8 * eout(p)) * (1 - 0.2 * k)
                    x = mx + dirx * (60 + 230 * p * (0.7 + 0.3 * s)) + 20 * math.sin(p * 9 + k)
                    y = my - 70 - 260 * p * (0.6 + 0.3 * s) + k * 30
                    o.append(z_icon(x, y, sc, dirx * (-12 + 20 * math.sin(p * 6 + k)), 1 - p ** 3))
            # sound arcs
            p = seg(t, b, c)
            if 0 < p < 1:
                for k in range(3):
                    q = (p * 2.2 + k / 3) % 1
                    r = 40 + q * 170 * (0.6 + 0.4 * s)
                    a0, a1 = (-50, 50) if dirx > 0 else (130, 230)
                    xa, ya = mx + r * math.cos(math.radians(a0)), my + r * math.sin(math.radians(a0))
                    xb, yb = mx + r * math.cos(math.radians(a1)), my + r * math.sin(math.radians(a1))
                    o.append(f'<path d="M{xa:.1f} {ya:.1f} A {r:.1f} {r:.1f} 0 0 1 {xb:.1f} {yb:.1f}" fill="none" stroke="#fff6d8" stroke-width="{7*(1-q):.1f}" stroke-linecap="round" opacity="{0.8*(1-q)*min(1,s):.2f}"/>')
    return "".join(o)


def tiny_snore_fx(t, n):
    o = []
    for ts in T_SQ:
        p = seg(t, ts, ts + 1.0)
        if 0 < p < 1:
            x = n["x"] + 40 + 90 * p
            y = n["y"] - 90 - 120 * p
            o.append(z_icon(x, y, 0.35 + 0.25 * eout(p), -10, 1 - p ** 3))
            o.append(z_icon(x + 40, y - 40, 0.22 + 0.15 * eout(p), 8, (1 - p ** 3) * (p > 0.15)))
    return "".join(o)


# ---------------------------------------------------------------- faces (extra)
def g_face3(x, y, s, rot, sx, sy, kind, t, look=(0, 0), lv=0.0):
    ink = INK
    base = "#9466e0"
    if kind not in ("sleep", "snore_in", "snore_out", "puff", "smack", "groggy", "soft", "stare", "realize", "sleepsmile"):
        return g_face2(x, y, s, rot, sx, sy, kind, t, look)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed = f'<path d="M-58 16 q20 16 40 0 M18 16 q20 16 40 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    tight = f'<path d="M-60 10 q20 12 42 4 M18 14 q22 8 42 -4" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
    brows_rel = f'<path d="M-70 -20 Q -44 -14 -18 -10 M70 -20 Q 44 -14 18 -10" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_down = f'<path d="M-72 -26 Q -44 -10 -16 -4 M72 -26 Q 44 -10 16 -4" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    blush = '<ellipse cx="-74" cy="46" rx="16" ry="8" fill="#ff7fa0" opacity="0.5"/><ellipse cx="74" cy="46" rx="16" ry="8" fill="#ff7fa0" opacity="0.5"/>'
    if kind == "sleep":
        b = 1 + 0.25 * math.sin(t * 2.6)
        o.append(cover + closed + brows_rel + f'<ellipse cx="0" cy="66" rx="{10*b:.1f}" ry="{8*b:.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "sleepsmile":
        o.append(cover + closed + brows_rel + blush + f'<path d="M-24 60 q24 16 48 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "snore_in":
        k = cl(lv / 1.6)
        o.append(cover + closed + brows_rel + f'<ellipse cx="0" cy="{70:.1f}" rx="{12+10*k:.1f}" ry="{10+24*k:.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif kind == "snore_out":
        k = cl(lv / 1.6)
        j = (4 + 6 * k) * math.sin(t * 58)
        o.append(cover + tight + brows_down +
                 f'<path d="M-{36+18*k:.1f} 60 Q -{30+14*k:.1f} {98+30*k+j:.1f} 0 {100+34*k+j:.1f} Q {30+14*k:.1f} {98+30*k-j:.1f} {36+18*k:.1f} 60 Q 0 {48-j*0.5:.1f} -{36+18*k:.1f} 60Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<ellipse cx="0" cy="{84+22*k+j:.1f}" rx="{16+8*k:.1f}" ry="{7+4*k:.1f}" fill="#ff7a9a"/>'
                 f'<path d="M-4 {62:.1f} q4 {10+6*k:.1f} 8 0" fill="#ff7a9a" stroke="{ink}" stroke-width="3"/>')
    elif kind == "puff":
        k = cl(lv)
        j = (2 + 5 * k) * math.sin(t * 70)
        r = 26 + 22 * k
        o.append(cover + tight + brows_up +
                 f'<circle cx="{-58-6*k:.1f}" cy="{60+j:.1f}" r="{r:.1f}" fill="{base}" stroke="{ink}" stroke-width="6"/>'
                 f'<circle cx="{58+6*k:.1f}" cy="{60-j:.1f}" r="{r:.1f}" fill="{base}" stroke="{ink}" stroke-width="6"/>'
                 f'<ellipse cx="{-58-6*k:.1f}" cy="{60+j:.1f}" rx="{r*0.6:.1f}" ry="{r*0.35:.1f}" fill="#ff7fa0" opacity="0.6"/>'
                 f'<ellipse cx="{58+6*k:.1f}" cy="{60-j:.1f}" rx="{r*0.6:.1f}" ry="{r*0.35:.1f}" fill="#ff7fa0" opacity="0.6"/>')
    elif kind == "smack":
        c = abs(math.sin(t * 22))
        o.append(cover + closed + brows_rel + f'<path d="M-20 {66:.1f} q10 {-8+12*c:.1f} 20 0 q10 {-8+12*c:.1f} 20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "groggy":
        o.append(cover + f'<path d="M-58 16 q20 16 40 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<ellipse cx="38" cy="18" rx="20" ry="22" fill="#fff" stroke="#221c2e" stroke-width="3"/><circle cx="{36+lx*7:.1f}" cy="{22+ly*8:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M14 18 h48 v-26 h-48z" fill="{base}"/><path d="M16 16 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-72 -22 Q -44 -14 -16 -8 M74 -40 Q 46 -54 16 -40" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="70" rx="12" ry="9" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "soft":
        o.append(cover + f'<path d="M-58 22 q20 -18 40 0 M18 22 q20 -18 40 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 + f'<path d="M-70 -34 Q -44 -44 -18 -30 M70 -34 Q 44 -44 18 -30" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 + blush + f'<path d="M-30 60 q30 26 60 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "realize":
        o.append(cover + f'<ellipse cx="-38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*8:.1f}" cy="{18+ly*9:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{18+ly*9:.1f}" r="8" fill="{ink}"/>' + brows_up +
                 f'<ellipse cx="0" cy="72" rx="11" ry="13" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "stare":
        tw = lv
        o.append(cover + f'<ellipse cx="-38" cy="14" rx="26" ry="31" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="14" rx="26" ry="31" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*6:.1f}" cy="{14+ly*6:.1f}" r="5.5" fill="{ink}"/><circle cx="{36+lx*6:.1f}" cy="{14+ly*6:.1f}" r="5.5" fill="{ink}"/>'
                 f'<path d="M-62 {-14+tw*10:.1f} h48" stroke="{base}" stroke-width="{2+tw*22:.1f}"/>'
                 f'<path d="M-72 -46 Q -44 -58 -16 -48 M72 {-44-6*tw:.1f} Q 44 {-56-6*tw:.1f} 16 -46" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-26 76 q8 -6 17 0 t17 0 t17 0" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face3(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0), tw=0.0):
    if kind not in ("tired", "buzz", "zzz", "gag", "tinysnore", "push", "content", "flat"):
        return n_face2(x, y, r, rot, sx, sy, kind, t, look)
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    closed = f'<path d="M-21 -4 q7 6 14 0 M7 -4 q7 6 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    bags = '<path d="M-22 5 q8 6 16 0 M6 5 q8 6 16 0" fill="none" stroke="#8a5ab0" stroke-width="3.5" stroke-linecap="round" opacity="0.85"/>'
    if kind in ("tired", "flat"):
        j = tw * 2.2 * math.sin(t * 60)
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="-2" rx="6.5" ry="6.5" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="{-2+j:.1f}" rx="6.5" ry="6.5" fill="{d}"/>'
                 f'<circle cx="{-12+lx*3:.1f}" cy="-4" r="2" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="{-4+j:.1f}" r="2" fill="#fff"/>'
                 f'<path d="M-23 -6 h18" stroke="#f0a21c" stroke-width="7"/><path d="M5 {-6+j:.1f} h18" stroke="#f0a21c" stroke-width="7"/>'
                 f'<path d="M-23 -4 h18 M5 {-4+j:.1f} h18" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>' + bags +
                 (f'<path d="M-8 16 q4 -3 8 0 t8 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>' if kind == "tired" else
                  f'<path d="M-7 15 h14" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'))
    elif kind == "buzz":
        j = 2.5 * math.sin(t * 80)
        o.append(f'<ellipse cx="-14" cy="{-6+j:.1f}" rx="7.5" ry="11" fill="{d}"/><ellipse cx="14" cy="{-6-j:.1f}" rx="7.5" ry="11" fill="{d}"/>'
                 f'<circle cx="-12" cy="{-10+j:.1f}" r="2.5" fill="#fff"/><circle cx="16" cy="{-10-j:.1f}" r="2.5" fill="#fff"/>'
                 f'<path d="M-24 -24 q7 -5 14 -2 M24 -24 q-7 -5 -14 -2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<rect x="-14" y="{9+j:.1f}" width="28" height="13" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>'
                 f'<path d="M-12 {15+j:.1f} l5 -4 l5 4 l5 -4 l5 4 l5 -4" fill="none" stroke="{d}" stroke-width="2.5"/>' + cheeks)
    elif kind in ("zzz", "content"):
        o.append(closed + cheeks + '<ellipse cx="-28" cy="10" rx="10" ry="5.5" fill="#ff7fa0" opacity="0.45"/><ellipse cx="28" cy="10" rx="10" ry="5.5" fill="#ff7fa0" opacity="0.45"/>'
                 f'<path d="M-9 11 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "tinysnore":
        o.append(closed + cheeks + f'<ellipse cx="0" cy="14" rx="4.5" ry="5.5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "gag":
        o.append(f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-12 12 q12 -6 24 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-4 12 q2 14 9 12 q6 -2 3 -12" fill="#ff7a9a" stroke="{d}" stroke-width="3"/>'
                 '<ellipse cx="-28" cy="10" rx="9" ry="5" fill="#9ad86a" opacity="0.6"/><ellipse cx="28" cy="10" rx="9" ry="5" fill="#9ad86a" opacity="0.6"/>')
    elif kind == "push":
        o.append(f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-25 -22 l16 8 M25 -22 l-16 8" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<rect x="-11" y="10" width="22" height="10" rx="3" fill="#fff" stroke="{d}" stroke-width="3"/><path d="M-11 15 h22" stroke="{d}" stroke-width="2"/>' + cheeks)
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- Grumpo
def g_state(t):
    x, y = GHOME
    sx = sy = 1.0
    rot = 0.0
    layer = "back"
    I, E = inhale(t), exhale(t)
    ph, s = snore_phase(t)
    face, look, lv = "sleep", (0, 0), 0.0
    # breathing
    sy += 0.07 * I - 0.05 * E
    sx += 0.03 * I + 0.06 * E
    y -= 8 * I
    x += 2.5 * E * math.sin(t * 60)
    if ph == "in":
        face, lv = "snore_in", I
    elif ph == "out":
        face, lv = "snore_out", E
    # blocked snore
    if BLOCK_IN1 <= t < T_POP:
        k = seg(t, BLOCK_IN1, T_POP - 0.05)
        face, lv = "puff", k
        x += (2 + 6 * k) * math.sin(t * 70)
        sx, sy = 1 + 0.1 * k, 1 + 0.05 * k
    if T_SMACK <= t < T_SMACK + 0.22:
        face = "smack"
    # roll onto the left side
    if t >= T_PUSH0 + 0.05:
        p = eio(seg(t, T_PUSH0 + 0.05, T_PUSH1))
        rot = -82 * p
        x, y = lerp(GHOME[0], 352, p), lerp(GHOME[1], 1548, p)
        if T_PUSH1 <= t < T_PUSH1 + 0.3:
            k = t - T_PUSH1
            sx, sy = 1 + 0.08 * math.exp(-k * 9) * math.cos(k * 30), 1 - 0.08 * math.exp(-k * 9) * math.cos(k * 30)
        if t < T_PUSH0 + 0.4:
            face = "smack"
        elif t < T_ROLL0:
            face = "sleep"
    if T_MUMBLE <= t < T_ROLL0 + 0.2:
        face = "smack"
    if t >= T_ROLL0:
        p = seg(t, T_ROLL0, T_ROLL1)
        pe = p ** 1.25
        x = lerp(352, 705, pe)
        y = lerp(1548, 1528, pe) - 34 * math.sin(math.pi * p)
        rot = lerp(-82, 80, pe)
        layer = "front" if p > 0.12 else "back"
        if t >= T_ROLL1:
            x, y, rot = 705, 1528, 80
            k = t - T_ROLL1
            if k < 0.45:
                sx, sy = 1 + 0.16 * math.exp(-k * 8) * math.cos(k * 26), 1 - 0.16 * math.exp(-k * 8) * math.cos(k * 26)
            # re-apply breathing (on Nibbo)
            sy *= 1 + 0.07 * I - 0.05 * E
            sx *= 1 + 0.03 * I + 0.06 * E
            x += 3 * E * math.sin(t * 60)
    if t >= T_GWAKE:
        face, look = "groggy", (0.6, 0.4)
        sx = sy = 1.0
        if t >= T_GLOOK:
            face, look = "realize", (1, 0.3)
    if t >= T_GHOP0:
        p = seg(t, T_GHOP0, T_GHOP1)
        x = lerp(705, GHOME[0], p)
        y = lerp(1528, GHOME[1], p) - 140 * 4 * p * (1 - p)
        rot = lerp(80, 0, eio(p))
        layer = "front" if p < 0.82 else "back"
        face, look = ("realize", (0.8, 0.6)) if p < 1 else ("susp", (1, 0.2))
        if t >= T_GHOP1:
            x, y, rot = GHOME[0], GHOME[1], 0.0
            k = t - T_GHOP1
            if k < 0.35:
                sx, sy = 1 + 0.14 * math.exp(-k * 9) * math.cos(k * 28), 1 - 0.14 * math.exp(-k * 9) * math.cos(k * 28)
    if t >= T_REAL:
        face, look = "realize", (0.5, -1) if t < T_MUFF0 else (0.8, 0)
    if t >= T_MUFF0:
        face, look = "flat", (0.9, 0.1)
        lean = eio(seg(t, T_MUFF1, T_MUFF2)) * (1 - eio(seg(t, T_MUFF2 + 0.05, T_MUFF2 + 0.4)))
        x += 46 * lean
        rot = 12 * lean
        if t >= T_MUFF2:
            face = "soft"
    if t >= T_GSLEEP:
        face = "sleepsmile"
    if t >= T_SQ[0] + 0.06:
        tw = 0.0
        for ts, a in ((T_SQ[0] + 0.06, 0.5), (T_SQ[1] + 0.06, 1.0), (T_SQ[2] + 0.06, 1.0)):
            if ts <= t < ts + 0.4:
                tw = max(tw, a * abs(math.sin((t - ts) * 40)))
        face, look, lv = "stare", (0, -0.6), tw
        if T_SQ[0] + 0.06 <= t < T_SQ[0] + 0.3:
            k = t - T_SQ[0] - 0.06
            y -= 22 * math.sin(math.pi * k / 0.24)
    if t >= T_SINK0:
        y += 32 * eio(seg(t, T_SINK0, T_SINK1))
        look = (0.9 * eio(seg(t, T_SINK0, T_SINK1)), -0.2)
    # hand (only for the earmuff hand-over)
    hands = []
    if T_MUFF0 <= t < T_MUFF2 + 0.32:
        mp = muff_pose(t, {"x": x, "y": y, "rot": rot, "sx": sx, "sy": sy})
        gp = rv(84 * mp[2], -140 * mp[2], mp[3])
        top = (mp[0] + gp[0], mp[1] + gp[1])
        rest = (x + 96, y + 104)
        if t < T_MUFF0 + 0.1:
            p = eio(seg(t, T_MUFF0, T_MUFF0 + 0.1))
            hands = [(lerp(rest[0], top[0], p), lerp(rest[1], top[1], p))]
        elif t < T_MUFF2:
            hands = [top]
        else:
            p = eio(seg(t, T_MUFF2, T_MUFF2 + 0.32))
            hands = [(lerp(top[0], rest[0], p), lerp(top[1], rest[1], p))]
    return {"x": x, "y": y, "sx": sx, "sy": sy, "rot": rot, "layer": layer, "face": face, "look": look, "lv": lv, "hands": hands}


def muff_pose(t, g, n=None):
    """earmuffs (x, y, s, rot, sx, sy)."""
    if t < T_MUFF0 + 0.1:
        return g["x"], g["y"], GS, g["rot"], g["sx"], g["sy"]
    if t < T_MUFF1:
        p = eio(seg(t, T_MUFF0 + 0.1, T_MUFF1))
        return g["x"] + 20 * p, g["y"] - 70 * p, GS, g["rot"] + 8 * p, 1.0, 1.0
    if t < T_MUFF2:
        p = eio(seg(t, T_MUFF1, T_MUFF2))
        sx0, sy0 = g["x"] + 20, g["y"] - 70
        return lerp(sx0, NHOME[0], p), lerp(sy0, NHOME[1] - 2, p) - 70 * math.sin(math.pi * p), lerp(GS, 0.94, p), 8 * (1 - p), 1.0, 1.0
    if n is None:
        return NHOME[0], NHOME[1], 0.94, 0.0, 1.0, 1.0
    return n["x"], n["y"], 0.94, n["rot"], n["sx"], n["sy"]


def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    return (grumpo(ctx, x, y, GS, "none", 0, "none", (0, 0), rot, g["sx"], g["sy"], False, 0, None, 0, t)
            + g_face3(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["lv"]))


# ---------------------------------------------------------------- Nibbo
def nib_hop(t, t0, t1, a, b, h):
    p = seg(t, t0, t1)
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - 4 * h * p * (1 - p), p


def n_state(t, g):
    x, y = NHOME
    sx = sy = 1.0
    rot = 0.0
    layer = "back"
    face, look, tw = "tired", (-0.6, 0), 0.5
    hands = []
    E = exhale(t)
    mx, my = g_mouth(g)
    if t < T_HOP1A:
        x += 6 * E
        rot = 5 * E * math.sin(t * 30)
        hands = [(x - 118 + 4 * E * math.sin(t * 50), y - 14), (x + 118 - 4 * E * math.sin(t * 50), y - 14)]
        if t >= 1.15:
            face, look = "angry", (-1, 0)
        if t >= T_IDEA1:
            face = "sly"
    elif t < T_HOP1B:
        x, y, p = nib_hop(t, T_HOP1A, T_HOP1B, NHOME, NG, 95)
        layer = "front" if p > 0.3 else "back"
        face, look = "sly", (-1, 0.2)
        hands = [(x - 90, y - 40 - 30 * p), (x + 90, y - 40)]
    elif t < T_FLY0:
        x, y = NG
        face, look = "sly", (-1, 0.3)
        layer = "front"
        if t >= T_CLAMP - 0.1:
            p = eio(seg(t, T_CLAMP - 0.1, T_CLAMP))
            ha, hb = (lerp(x - 90, mx + 4, p), lerp(y - 40, my - 4, p)), (lerp(x + 40, mx + 30, p), lerp(y + 40, my + 12, p))
            hands = [ha, hb]
            face = "careful"
        else:
            hands = [(x - 90, y - 30), (x + 60, y + 40)]
        if t >= T_CLAMP + 0.25:
            k = seg(t, T_CLAMP + 0.25, T_POP)
            a = 3 + 13 * k
            x += a * math.sin(t * 83)
            y += a * 0.5 * math.cos(t * 71)
            rot = a * 0.6 * math.sin(t * 64)
            face = "buzz"
            hands = [(mx + 4 + a * 0.3 * math.sin(t * 90), my - 4), (mx + 30, my + 12 + a * 0.3 * math.cos(t * 80))]
    elif t < T_WALL:
        x, y, p = nib_hop(t, T_FLY0, T_WALL, NG, WALLHIT, 150)
        rot = -400 * p
        layer = "front"
        face = "wow"
        hands = [(x - 100, y - 60), (x + 100, y - 70)]
    elif t < T_WALL1:
        x, y = WALLHIT
        k = seg(t, T_WALL, T_WALL1)
        sx, sy = 1 - 0.32 * math.sin(math.pi * k), 1 + 0.18 * math.sin(math.pi * k)
        x += 40 * math.sin(math.pi * k)
        face = "pain"
        layer = "front"
    elif t < T_LAND1:
        x, y, p = nib_hop(t, T_WALL1, T_LAND1, WALLHIT, NHOME, 60)
        rot = 200 * p
        face = "wow"
        layer = "front" if p < 0.75 else "back"
        hands = [(x - 100, y - 40), (x + 100, y - 40)]
    elif t < T_HOP2A:
        k = t - T_LAND1
        if k < 0.35:
            sx, sy = 1 + 0.2 * math.exp(-k * 9) * math.cos(k * 28), 1 - 0.2 * math.exp(-k * 9) * math.cos(k * 28)
        face = "dizzy" if t < 5.7 else ("sulk" if t < T_LOOKUP else "watch")
        look = (-1, 0.3) if t < T_LOOKUP else (-0.4, -1)
        hands = [(x - 80, NBAG_TOP + 6), (x + 80, NBAG_TOP + 6)] if t >= 5.4 else []
    elif t < T_HOP2B:
        x, y, p = nib_hop(t, T_HOP2A, T_HOP2B, NHOME, NG, 160)
        layer = "front" if p > 0.25 else "back"
        face, look = "sly", (-0.6, -0.6)
        cx0 = SOCKS["C"][0]
        sock_top = (cx0, line_y(cx0, t, 0) + 10)
        if t < T_GRAB:
            q = eio(seg(t, T_HOP2A, T_GRAB))
            hands = [(x - 90, y - 20), (lerp(x + 60, sock_top[0], q), lerp(y - 60, sock_top[1], q))]
        else:
            hands = [(x - 90, y - 20), (x + 70, y - 110 + 70 * seg(t, T_GRAB, T_HOP2B))]
    elif t < T_SHOT[0][1]:
        x, y = NG
        layer = "front"
        face, look = "sly", (-1, 0.3)
        hands = [(x - 90, y - 10), (x + 70, y - 40)]
        if t >= T_STUFF0:
            if t < T_STUFF1:
                p = eio(seg(t, T_STUFF0, T_STUFF1))
                hands = [(x - 90, y - 10), (lerp(x + 70, mx + 30, p), lerp(y - 40, my - 30, p))]
            else:
                p = eio(seg(t, T_STUFF1, T_STUFF1 + 0.15))
                hands = [(x - 90, y - 10), (lerp(mx + 30, x + 60, p), lerp(my - 30, y + 30, p))]
                face = "happy"
        if t >= T_SUCK_B - 0.1:
            k = seg(t, T_SUCK_B - 0.1, 7.95)
            x -= 34 * eio(k)
            rot = -14 * eio(k) + 3 * math.sin(t * 40) * k
            face, look = "gape", (-1, 0.2)
            hands = [(x + 80, y + 70), (x + 110, y + 40)]
        if t >= 7.95:
            face = "wow"
            q = seg(t, 7.95, T_SHOT[0][1])
            x = lerp(NG[0] - 34, NG[0], q)
            rot = -14 * (1 - q)
            hands = [(x - 90, y - 60), (x + 90, y - 60)]
    elif t < T_KNOCK_LAND:
        # knocked back by three sock shots
        if t < T_SHOT[1][1]:
            p = eout(seg(t, T_SHOT[0][1], T_SHOT[0][1] + 0.1))
            x = lerp(NG[0], 610, p)
        elif t < T_SHOT[2][1]:
            p = eout(seg(t, T_SHOT[1][1], T_SHOT[1][1] + 0.08))
            x = lerp(610, 660, p)
        else:
            x0 = 660
            x, y, p = nib_hop(t, T_SHOT[2][1], T_KNOCK_LAND, (x0, NG[1]), NHOME, 60)
        if t < T_SHOT[2][1]:
            y = NG[1]
        rot = 10 * math.sin(t * 30)
        face = "pain"
        layer = "front" if t < T_KNOCK_LAND - 0.08 else "back"
        hands = [(x - 100, y - 50), (x + 90, y - 70)]
    elif t < T_HOP3A:
        k = t - T_KNOCK_LAND
        if k < 0.35:
            sx, sy = 1 + 0.18 * math.exp(-k * 9) * math.cos(k * 28), 1 - 0.18 * math.exp(-k * 9) * math.cos(k * 28)
        if t < T_PEEL:
            face = "pain"
            w = 12 * math.sin(t * 22)
            hands = [(x - 70 + w, y - 40), (x + 70 - w, y - 46)]
        elif t < T_FLING + 0.1:
            face, look = "gag", (0, 0)
            q = eio(seg(t, T_PEEL, T_PEEL + 0.15))
            hands = [(lerp(x - 70, x - 150, q), lerp(y - 40, y - 34, q)), (x + 80, NBAG_TOP + 6)]
            if t >= T_FLING:
                hands[0] = (x - 120, y - 120)
        else:
            face, look = "angry", (-1, 0)
            hands = [(x - 80, NBAG_TOP + 6), (x + 80, NBAG_TOP + 6)]
    elif t < T_HOP3B:
        x, y, p = nib_hop(t, T_HOP3A, T_HOP3B, NHOME, NG, 90)
        layer = "front" if p > 0.3 else "back"
        face, look = "angry", (-1, 0.2)
        hands = [(x - 90, y - 40), (x + 90, y - 50)]
    elif t < T_HOP4A:
        x, y = NG
        layer = "front"
        face, look = "push", (-1, 0)
        gx, gy, gr = g["x"], g["y"], GR
        if t < T_PUSH0:
            hands = [(x - 90, y - 10), (x - 80, y + 30)]
        else:
            k = eio(seg(t, T_PUSH0, T_PUSH1))
            x -= 26 * k
            rot = -12 * bump(t, T_PUSH0, T_PUSH1 + 0.1)
            hands = [(gx + gr * 0.98, gy - 10), (gx + gr * 0.9, gy + 40)]
            if t >= T_PUSH1:
                face = "happy"
                hands = [(x - 80, y - 20), (x - 70, y + 30)]
    elif t < T_HOP4B:
        x, y, p = nib_hop(t, T_HOP4A, T_HOP4B, (NG[0] - 26, NG[1]), NHOME, 80)
        layer = "front" if p < 0.75 else "back"
        face = "happy"
        hands = [(x - 90, y - 40), (x + 90, y - 40)]
    elif t < T_ROLL1:
        k = t - T_HOP4B
        if k < 0.3:
            sx, sy = 1 + 0.15 * math.exp(-k * 9) * math.cos(k * 28), 1 - 0.15 * math.exp(-k * 9) * math.cos(k * 28)
        face = "happy" if t < T_CONTENT else ("content" if t < T_NSLEEP else "zzz")
        if t < T_CONTENT + 0.15:
            hands = [(x - 80, NBAG_TOP + 6), (x + 64, y - 76)]
        if t >= T_NWAKE:
            face, look = "gape", (-0.6, -0.6)
    elif t < T_NBOING:
        x, y = NHOME[0], 1672
        sx, sy = 1.62, 0.36
        layer = "front"
        face = "pain"
        k = t - T_ROLL1
        if k < 0.3:
            sy = 0.36 + 0.5 * math.exp(-k * 10) * (1 - k / 0.3)
    else:
        k = t - T_NBOING
        p = eout(seg(t, T_NBOING, T_NBOING + 0.2))
        y = lerp(1672, NHOME[1], p)
        sy = lerp(0.36, 1.0, p) + 0.22 * math.exp(-k * 7) * math.sin(k * 26) * (k > 0.2)
        sx = lerp(1.62, 1.0, p) - 0.18 * math.exp(-k * 7) * math.sin(k * 26) * (k > 0.2)
        face, look, tw = ("dizzy", (0, 0), 0) if t < 15.3 else ("tired", (-0.8, 0), 1.0)
        if t >= T_MUFF2:
            m = t - T_MUFF2
            face = "zzz"
            sy *= 1 - 0.06 * eout(seg(t, T_MUFF2, T_MUFF2 + 0.3))
            y += 5 * eout(seg(t, T_MUFF2, T_MUFF2 + 0.3))
            for ts in T_SQ:
                if ts <= t < ts + 0.45:
                    face = "tinysnore"
                    sy *= 1 + 0.05 * math.sin(math.pi * seg(t, ts, ts + 0.45))
    return {"x": x, "y": y, "sx": sx, "sy": sy, "rot": rot, "layer": layer, "face": face, "look": look, "tw": tw, "hands": hands}


def draw_nibbo(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    return (nibbo(ctx, x, y, NR, "none", rot=rot, sx=n["sx"], sy=n["sy"])
            + n_face3(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"], n["tw"]))


# ---------------------------------------------------------------- camera
CK = [(0.0, (520, 1400, 1.78)), (1.1, (540, 1400, 1.72)), (2.4, (560, 1400, 1.72)), (3.0, (470, 1420, 1.92)),
      (3.9, (480, 1420, 1.98)), (4.15, (620, 1390, 1.45)), (4.5, (690, 1390, 1.42)), (4.75, (660, 1400, 1.5)), (5.3, (620, 1410, 1.7)),
      (6.3, (610, 1390, 1.72)), (6.8, (590, 1360, 1.7)), (7.2, (470, 1400, 1.82)), (7.9, (460, 1400, 1.86)),
      (8.15, (580, 1400, 1.62)), (8.8, (680, 1420, 1.9)), (9.6, (660, 1420, 1.85)), (10.1, (560, 1410, 1.72)),
      (10.6, (450, 1420, 1.8)), (11.2, (620, 1410, 1.72)), (11.9, (580, 1410, 1.72)), (12.6, (640, 1420, 1.7)),
      (13.0, (600, 1410, 1.5)), (13.32, (540, 1420, 1.27)), (14.2, (540, 1420, 1.3)), (14.6, (640, 1430, 1.8)),
      (15.3, (560, 1430, 1.72)), (15.9, (480, 1420, 1.8)), (16.4, (560, 1420, 1.66)), (17.0, (600, 1430, 1.7)),
      (17.6, (560, 1440, 1.78)), (DUR, (550, 1450, 1.86))]
SHAKES = [(0.45, 6, 0.4), (1.75, 7, 0.4), (T_POP, 14, 0.4), (T_WALL, 10, 0.3), (T_LAND1, 6, 0.25),
          (T_SHOT[0][1], 6, 0.15), (T_SHOT[1][1], 6, 0.15), (T_SHOT[2][1], 9, 0.25), (7.95, 12, 0.4),
          (T_ROLL1, 14, 0.35), (13.3, 26, 0.8), (T_LIFT1, 28, 0.55), (T_GHOP1, 6, 0.2)]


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
    n = n_state(t, g)
    L = lift(t)
    E = exhale(t)
    bow = wall_bow(t)
    pts = dome_pts(t, L, bow, wall_hit(t))
    cam = camera(t)
    S = [night_bg(t), ground(t, E + (1.5 if T_LIFT1 <= t < T_LIFT1 + 0.4 else 0)), guy_lines_and_pegs(t, L)]
    S.append(shadow(DCX, FLOOR, 520, 0.6 + 0.4 * (1 - L / 240)))
    S.append(tent_back(t, L, pts))
    S.append(tent_rim(t, pts, L))
    # inside the tent (moves with the tent)
    I_ = []
    I_.append(clothesline(t, 0))
    for key in ("A", "B", "C"):
        ss = sock_state(t, key, g, n)
        tt = {"C": T_GRAB, "B": T_SUCK_B, "A": T_SUCK_A}[key]
        if ss and t < tt:
            x0, col, st = SOCKS[key]
            I_.append(sock(ss[0], ss[1], ss[2], col, st, ss[3], ss[4]))
    I_.append(pins_svg(t, 0))
    I_.append(lantern(t, 0))
    gocc = not (T_ROLL0 + 0.05 <= t < T_GHOP1 - 0.05)
    nocc = (t < T_HOP1A + 0.1) or (T_LAND1 - 0.05 <= t < T_HOP2A + 0.1) or (T_KNOCK_LAND - 0.05 <= t < T_HOP3A + 0.1) or (T_HOP4B - 0.05 <= t < T_ROLL1) or t >= T_NBOING + 0.1
    I_.append(hood(GHOME[0], GBAG_TOP, 160, 104, "#2a7f9c", gocc))
    I_.append(hood(NHOME[0], NBAG_TOP, 148, 96, "#4ea446", nocc))
    if n["layer"] == "back":
        I_.append(draw_nibbo(ctx, n, t))
    if g["layer"] == "back":
        I_.append(draw_grumpo(ctx, g, t))
        if t < T_MUFF0 + 0.1:
            I_.append(earmuffs(g["x"], g["y"], GS, g["rot"], g["sx"], g["sy"]))
    sink = eio(seg(t, T_SINK0, T_SINK1))
    I_.append(sleeping_bag(GHOME[0], GBAG_TOP - 38 * sink, 330, "url(#bagG)", "#1f6178", 0, gocc, 0.3 * inhale(t) if gocc else 0))
    I_.append(sleeping_bag(NHOME[0], NBAG_TOP, 300, "url(#bagN)", "#2f7a32", 0, nocc))
    # floor socks
    for key in ("B", "C"):
        ss = sock_state(t, key, g, n)
        if ss and t > T_SHOT[{"C": 0, "B": 1}[key]][1] + 0.35:
            x0, col, st = SOCKS[key]
            I_.append(sock(ss[0], ss[1], ss[2], col, st, ss[3], ss[4]))
    if n["layer"] == "front":
        I_.append(draw_nibbo(ctx, n, t))
    if t >= T_MUFF2:
        mp = muff_pose(t, g, n)
        I_.append(earmuffs(*mp))
    if g["layer"] == "front":
        I_.append(draw_grumpo(ctx, g, t))
        if t < T_MUFF0 + 0.1:
            I_.append(earmuffs(g["x"], g["y"], GS, g["rot"], g["sx"], g["sy"]))
    if T_MUFF0 + 0.1 <= t < T_MUFF2:
        I_.append(earmuffs(*muff_pose(t, g, n)))
    # arms
    if n["hands"]:
        I_.append(arms_only(n["x"], n["y"], NR, n["hands"], NS, 9))
    if g["hands"]:
        sx0, sy0 = g["x"] + rv(GR * 0.86, 24, g["rot"])[0], g["y"] + rv(GR * 0.86, 24, g["rot"])[1]
        hx, hy = g["hands"][0]
        I_.append(arm(sx0, sy0, hx, hy, INK, 12, -30 if hy < sy0 - 60 else 20))
    # flying socks / socks in hand / on face
    for key in ("A", "B", "C"):
        ss = sock_state(t, key, g, n)
        tt = {"C": T_GRAB, "B": T_SUCK_B, "A": T_SUCK_A}[key]
        on_floor = key != "A" and t > T_SHOT[{"C": 0, "B": 1}[key]][1] + 0.35
        if ss and t >= tt and not on_floor:
            x0, col, st = SOCKS[key]
            if key == "A" and T_SHOT[2][1] <= t < T_PEEL:
                I_.append(sock(n["x"] - 52, n["y"] - 14, -84, col, st, 1.2, 1.0))
            else:
                I_.append(sock(ss[0], ss[1], ss[2], col, st, ss[3], ss[4]))
    if n["hands"]:
        I_.append(hands_only(n["hands"], NB, 13))
    if g["hands"]:
        I_.append(hands_only(g["hands"], GFILL, 16))
    # FX
    FX = [snore_fx(t, g), tiny_snore_fx(t, n)]
    FX.append(symbol(n["x"], n["y"] - NR - 70, "!", seg(t, T_IDEA1, T_IDEA1 + 0.6), "#ffcf3a"))
    if T_CLAMP + 0.3 <= t < T_POP:
        k = seg(t, T_CLAMP + 0.3, T_POP)
        for j in range(3):
            q = (t * 3 + j / 3) % 1
            FX.append(f'<path d="M{n["x"]+70+q*40:.1f} {n["y"]-80+j*50:.1f} l12 -10 l-6 18 l14 -8" fill="none" stroke="#fff6a8" stroke-width="5" stroke-linecap="round" opacity="{k*(1-q):.2f}"/>')
            FX.append(f'<path d="M{n["x"]-70-q*40:.1f} {n["y"]-60+j*50:.1f} l-12 -10 l6 18 l-14 -8" fill="none" stroke="#fff6a8" stroke-width="5" stroke-linecap="round" opacity="{k*(1-q):.2f}"/>')
    mx, my = g_mouth(g)
    FX.append(burst_lines(mx + 20, my, seg(t, T_POP, T_POP + 0.35), 40, 160, 12, "#ffffff", 8))
    FX.append(impact(WALLHIT[0] + 60, WALLHIT[1], seg(t, T_WALL, T_WALL + 0.35)))
    FX.append(burst_lines(NHOME[0], NBAG_TOP, seg(t, T_LAND1, T_LAND1 + 0.3), 50, 140, 10, "#fff6a8", 6))
    if T_LAND1 + 0.05 <= t < 5.7:
        FX.append(stars_ring(NHOME[0], NHOME[1] - NR - 18, t, 80))
    FX.append(glint(SOCKS["C"][0], line_y(SOCKS["C"][0], t, 0) + 40, seg(t, T_LOOKUP, T_LOOKUP + 0.4), 0.7))
    if T_SUCK_B - 0.2 <= t < 7.95:
        k = seg(t, T_SUCK_B - 0.2, 7.9)
        for j in range(6):
            q = 1 - ((t * 2.4 + j / 6) % 1)
            a = math.radians(-60 + j * 22)
            r = 60 + 260 * q
            FX.append(f'<path d="M{mx+r*math.cos(a):.1f} {my+r*math.sin(a)-20:.1f} l{-30*math.cos(a):.1f} {-30*math.sin(a):.1f}" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="{k*0.8*(1-q*0.6):.2f}"/>')
    for (ts, th) in T_SHOT:
        FX.append(impact(n["x"] - 10, n["y"] - 20, seg(t, th, th + 0.25)))
    if T_PEEL <= t < T_FLING + 0.6:
        hx, hy = (n["hands"][0] if n["hands"] else (n["x"] - 140, n["y"] - 40))
        for j in range(3):
            q = ((t - T_PEEL) * 1.8 + j / 3) % 1
            FX.append(f'<path d="M{hx-20+j*22:.1f} {hy-30-q*80:.1f} q10 -12 0 -24 q-10 -12 0 -24" fill="none" stroke="#8ad84a" stroke-width="6" stroke-linecap="round" opacity="{(1-q)*0.9:.2f}"/>')
    if T_PUSH0 <= t < T_PUSH1:
        FX.append(sweat(n["x"] + 70, n["y"] - 90, ((t - T_PUSH0) * 2.5) % 1, 0.8))
    if T_PUSH1 + 0.1 <= t < 11.9:
        FX.append(f'<g opacity="{0.7*seg(t, T_PUSH1 + 0.1, T_PUSH1 + 0.4):.2f}">' + "".join(
            f'<circle cx="{560+j*40+10*math.sin(t*2+j):.1f}" cy="{1300-((t*30+j*40)%120):.1f}" r="4" fill="#fff6a8"/>' for j in range(3)) + '</g>')
    FX.append(sweat(NHOME[0] + 70, NHOME[1] - 96, seg(t, T_HOP4B + 0.05, T_HOP4B + 0.6), 0.8))
    FX.append(symbol(NHOME[0], NHOME[1] - NR - 70, "!", seg(t, T_NWAKE, T_NWAKE + 0.5)))
    FX.append(impact(NHOME[0], 1650, seg(t, T_ROLL1, T_ROLL1 + 0.35)))
    FX.append(burst_lines(DCX, FLOOR - 40, seg(t, T_LIFT1, T_LIFT1 + 0.45), 380, 540, 14, "#e8c89a", 8))
    if T_ROLL1 + 0.1 <= t < T_GHOP0:
        FX.append(stars_ring(NHOME[0] + 30, 1610, t, 110))
    FX.append(symbol(g["x"] - 40, g["y"] - GR - 50, "?", seg(t, T_GWAKE + 0.05, T_GWAKE + 0.6)))
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 70, "!", seg(t, T_REAL, T_REAL + 0.6), "#ffcf3a"))
    if T_MUFF2 <= t < T_MUFF2 + 0.8:
        p = seg(t, T_MUFF2, T_MUFF2 + 0.8)
        for j in range(3):
            q = cl(p * 1.3 - j * 0.15)
            if 0 < q < 1:
                FX.append(f'<g transform="translate({NHOME[0]-50+j*50:.1f} {NHOME[1]-140-90*q:.1f}) scale({0.5+0.4*q:.2f})" opacity="{1-q:.2f}">'
                          '<path d="M0 12 C -30 -10 -18 -34 0 -18 C 18 -34 30 -10 0 12Z" fill="#ff6f8f" stroke="#221c2e" stroke-width="4"/></g>')
    if t >= T_SQ[0]:
        FX.append(sweat(g["x"] + 100, g["y"] - 80, seg(t, T_SQ[1] + 0.1, T_SQ[1] + 0.9), 0.9))
    I_ += FX
    S.append(f'<g transform="translate(0 {-L:.1f})">' + "".join(I_) + '</g>')

    cx, cy, z = cam
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    light = (f'<rect width="{W}" height="{H}" fill="#ffb060" opacity="0.04"/>'
             f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<rect width="{W}" height="{H}" fill="#0f1436"/>'
           f'<g transform="{tr}">{"".join(S)}</g>' + light + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "How do you stop", "A SNORER?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    # night bed: crickets
    k = 0
    while k * 1.9 + 0.3 < DUR:
        sfx(k * 1.9 + 0.3, "cricket", 0.16 if not (10.8 < k * 1.9 + 0.3 < 12.0) else 0.38, 1.0 + 0.04 * (k % 3))
        k += 1
    sfx(11.0, "cricket", 0.4, 1.1); sfx(11.5, "cricket", 0.35, 0.95)
    # snore cycles
    for a, b, c, s in CYC:
        if a >= 0:
            sfx(b - 0.55, "snore_in", 0.5 + 0.25 * s, 1.0)
        sfx(b, "snore_out", 0.55 + 0.3 * s, 1.05 - 0.12 * (s - 1))
        sfx(b + 0.02, "rumble", 0.25 * s, 1.0)
    sfx(0.0, "snore_in", 0.45, 1.4)
    # 1: mouth clamp -> buzz -> pop, wall trampoline
    sfx(T_IDEA1, "ding", 0.6, 1.2)
    sfx(BLOCK_IN0, "snore_in", 0.7, 1.0)
    sfx(T_HOP1A, "hop", 0.5, 1.1); sfx(T_HOP1B, "tap", 0.4, 1.0)
    sfx(T_CLAMP, "slap", 0.8, 1.2); sfx(T_CLAMP + 0.05, "mff", 0.7, 0.8)
    sfx(T_CLAMP + 0.25, "buzz", 0.6, 0.55); sfx(3.6, "buzz", 0.7, 0.5); sfx(3.4, "shiver", 0.6, 0.9); sfx(3.75, "shiver", 0.7, 0.8)
    sfx(3.55, "strain", 0.4, 0.8)
    sfx(T_POP, "cork_pop", 1.0, 0.7); sfx(T_POP + 0.02, "snore_out", 1.0, 0.85); sfx(T_POP + 0.03, "whoosh", 0.8, 0.8)
    sfx(T_WALL, "rubber_bump", 0.9, 0.9); sfx(T_WALL + 0.05, "sproing", 0.8, 0.9)
    sfx(T_WALL1, "whoosh", 0.5, 1.2)
    sfx(T_LAND1, "thud", 0.7, 1.2); sfx(T_LAND1 + 0.03, "plop", 0.5, 1.0); sfx(T_LAND1 + 0.15, "tweet", 0.4, 1.1)
    sfx(T_SMACK, "lick", 0.5, 0.8)
    # 2: socks
    sfx(T_LOOKUP, "shine", 0.4, 1.3)
    sfx(T_HOP2A, "hop", 0.5, 1.2); sfx(T_GRAB, "snap", 0.6, 1.4); sfx(T_GRAB + 0.02, "tink", 0.3, 1.6)
    sfx(T_HOP2B, "tap", 0.4, 1.0)
    sfx(T_STUFF0 + 0.12, "squish", 0.6, 1.2); sfx(T_STUFF1, "gulp", 0.6, 0.9)
    sfx(7.35, "vacuum", 0.6, 0.8); sfx(7.38, "suck", 0.7, 0.8)
    sfx(T_SUCK_B, "snap", 0.5, 1.5); sfx(T_SUCK_B + 0.15, "suck", 0.6, 1.2)
    sfx(T_SUCK_A, "snap", 0.5, 1.6); sfx(T_SUCK_A + 0.17, "suck", 0.6, 1.3); sfx(7.7, "gulp", 0.5, 1.1)
    for ts, th in T_SHOT:
        sfx(ts, "pop", 0.6, 0.8)
        sfx(th, "slap", 0.9, 1.0 + 0.1 * T_SHOT.index((ts, th)))
    sfx(T_SHOT[2][1] + 0.02, "squish", 0.5, 1.2)
    sfx(T_KNOCK_LAND, "thud", 0.6, 1.2); sfx(T_KNOCK_LAND + 0.04, "plop", 0.4, 1.0)
    sfx(T_KNOCK_LAND + 0.15, "mff", 0.6, 1.2)
    sfx(T_PEEL - 0.1, "sniff", 0.6, 1.1); sfx(T_PEEL + 0.05, "rip", 0.4, 1.6); sfx(T_PEEL + 0.15, "bleh", 0.8, 1.1)
    sfx(T_FLING, "whoosh", 0.5, 1.2); sfx(T_FLING + 0.45, "plop", 0.3, 1.3)
    # 3: roll onto the side
    sfx(T_HOP3A, "hop", 0.5, 1.0); sfx(T_HOP3B, "tap", 0.4, 1.0)
    sfx(T_PUSH0, "strain", 0.6, 1.3); sfx(T_PUSH0 + 0.2, "drag", 0.4, 1.0)
    sfx(T_PUSH1, "thud", 0.5, 0.9); sfx(T_PUSH1 + 0.1, "mumble", 0.5, 1.0)
    sfx(T_HOP4A, "hop", 0.5, 1.2); sfx(T_HOP4B, "plop", 0.4, 1.0)
    sfx(T_CONTENT, "ahh", 0.5, 1.4)
    sfx(T_MUMBLE, "mumble", 0.6, 0.9)
    sfx(T_ROLL0, "drag", 0.6, 0.8); sfx(T_ROLL0 + 0.2, "whoosh", 0.4, 0.8)
    sfx(T_NWAKE, "gasp", 0.5, 1.4)
    sfx(T_ROLL1, "pancake", 1.0, 0.8); sfx(T_ROLL1 + 0.02, "thud", 0.9, 0.8); sfx(T_ROLL1 + 0.05, "squish", 0.6, 0.9)
    # mega snore + lift
    sfx(13.3, "blast", 0.6, 0.7)
    sfx(T_PEGS, "peg_yank", 0.9, 1.0); sfx(T_PEGS + 0.06, "peg_yank", 0.8, 1.2)
    sfx(13.45, "flap", 0.5, 0.8); sfx(13.7, "fall_whistle", 0.4, 1.0)
    sfx(T_LIFT1, "thud", 1.2, 0.7); sfx(T_LIFT1 + 0.03, "crash_bush", 0.4, 1.0); sfx(T_LIFT1 + 0.25, "tink", 0.4, 1.3)
    sfx(T_LIFT1 + 0.3, "tink", 0.3, 1.1)
    # ending
    sfx(T_GWAKE, "blip", 0.5, 1.0); sfx(T_GLOOK, "blip", 0.5, 1.3)
    sfx(T_GHOP0, "hop", 0.6, 0.9); sfx(T_GHOP1, "thud", 0.6, 1.1)
    sfx(T_NBOING, "boing", 0.8, 1.2); sfx(T_NBOING + 0.2, "tweet", 0.3, 1.2)
    sfx(T_REAL, "ding", 0.6, 0.9)
    sfx(T_MUFF0 + 0.1, "rub_squeak", 0.4, 1.4); sfx(T_MUFF1, "whoosh", 0.4, 1.3)
    sfx(T_MUFF2, "pillow", 0.6, 1.2); sfx(T_MUFF2 + 0.1, "ahh", 0.5, 1.7)
    sfx(T_GSMILE, "shine", 0.4, 1.0); sfx(T_GSLEEP - 0.1, "yawn", 0.4, 1.1)
    for i, ts in enumerate(T_SQ):
        sfx(ts, "tiny_snore", 0.7 + 0.1 * i, 1.0 + 0.04 * i)
    sfx(T_SQ[0] + 0.08, "blip", 0.5, 1.6)
    sfx(T_SQ[1] + 0.1, "tick", 0.3, 1.4)
    sfx(T_SINK0, "rustle", 0.5, 1.0)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
