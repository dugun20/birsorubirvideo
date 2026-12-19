"""Grumpo & Nibbo — Episode 60: No Peeking! (Christmas Eve living room, 60 fps).

Front view of a cosy living room at night: snowy window on the left, a lit Christmas tree in the middle with
ONE big red present under it, a wall clock on the right showing 11:57.
Christmas special. Structure J (team-up that backfires) + climbing clock counter 11:57 -> 12:00.
Ending: both end up humiliated (they literally become tree ornaments).
  0. Both tiptoe in from opposite sides and slap their hands on the same present at the same time. Glare, tug.
  1. The gift tag flips round: icons purple + yellow (it's for BOTH) and a clock at 12 -> open at midnight.
     They look at the wall clock: 11:57. Sigh. Grumpo gets an idea: fist bump, team-up to PEEK.
  2. Try 1 (11:57): Grumpo lifts and shakes it, Nibbo presses his ear on it... inside: 'BOING'. ??
  3. Try 2 (11:58): Nibbo X-rays it with a flashlight: a spring + a round thing in silhouette. Grumpo leans
     closer and closer... the silhouette twitches at him: he jumps out of his skin and lands on his bottom.
  4. Try 3 (11:59): Grumpo peels the tape, squeak by squeak (Nibbo winces), the tape lands on Nibbo's cheek.
     The lid opens a crack, both press their eyes to it... silence... a BOXING GLOVE ON A SPRING bursts out,
     punches Grumpo into the tree, swings back and punches Nibbo onto the tree top. The star falls onto the glove.
  5. 12:00: the clock strikes (DONG x3), the lights blink, the glove takes a bow. Two sad 'ornaments'.
Hook: "Christmas Eve:" / "NO PEEKING!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 22.6
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FLOOR = 1600.0
GROUND = 1730.0
GY = GROUND - GR + 4
NY = GROUND - NR + 4
TX, TBASE, TTOP = 560.0, 1640.0, 1215.0     # tree centre x, bottom of branches, top of branches
TS = 0.86                                     # tree drawn scaled about its base
STAR0 = (560.0, 1196.0)                       # star in tree-local coords
STAR = (560.0, TBASE - (TBASE - 1196.0) * TS)
BX, BB = 560.0, 1738.0                       # gift centre x, gift bottom
BW, BH = 220.0, 130.0                        # body
LW, LH = 238.0, 36.0                         # lid
CLOCK = (875.0, 1262.0)

# ---------------------------------------------------------------- timeline
T_GRAB = 1.15
T_TUG0, T_TUG1 = 1.75, 2.45
T_TAG = 2.5
T_READ = 2.8
T_CLOCK = 3.75
T_CNT = 3.95
T_SLUMP = 4.45
T_IDEA = 4.95
T_FIST = 5.45
T_LIFT0, T_LIFT1 = 5.8, 6.15
T_SH0, T_SH1 = 6.2, 7.2
T_BOING1 = 7.3
T_DOWN0, T_DOWN1 = 8.1, 8.4
T_M58 = 8.5
T_FL = 8.75
T_FLON = 9.05
T_LEAN0, T_LEAN1 = 9.3, 10.6
T_TWITCH = 10.75
T_JUMP0, T_LAND = 10.8, 11.35
T_LOL = 11.45
T_M59 = 12.05
T_KNUCK = 12.4
T_PEEL = (12.85, 13.35, 13.85)
T_PEELEND = 14.3
T_TAPEHIT = 14.5
T_CRACK0, T_CRACK1 = 14.6, 14.95
T_HOLD0, T_HOLD1 = 15.0, 15.95
T_POP = 16.0
T_HITG = 16.12
T_GSTICK = 16.6
T_HITN = 16.38
T_NSTICK = 16.9
T_STAR1 = 17.6
T_WAKE = 18.4
T_DONG = (19.0, 19.6, 20.2)
T_BOW0, T_BOW1 = 20.7, 21.4
T_SIGH = 21.2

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


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def kf(t, keys, ease=eio):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = ease(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


def rot_pt(x, y, cx, cy, ang):
    a = math.radians(ang)
    dx, dy = x - cx, y - cy
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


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


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#0c0a1e" stop-opacity="0"/><stop offset="1" stop-color="#0c0a1e" stop-opacity="0.5"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26315c"/><stop offset="1" stop-color="#34407a"/></linearGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4e30"/><stop offset="1" stop-color="#55331e"/></linearGradient>'
    '<linearGradient id="nightsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121a44"/><stop offset="1" stop-color="#2c3d7a"/></linearGradient>'
    '<radialGradient id="treeglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffcf6a" stop-opacity="0.42"/><stop offset="0.6" stop-color="#ffb04a" stop-opacity="0.16"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="bulb" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffffff" stop-opacity="0.9"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="xglow" cx="0.75" cy="0.5" r="0.75"><stop offset="0" stop-color="#fff4c8"/><stop offset="0.5" stop-color="#ffb07a"/><stop offset="1" stop-color="#e8505a"/></radialGradient>'
    '<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff6c8" stop-opacity="0.85"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></linearGradient>'
    '<radialGradient id="halo" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff27a" stop-opacity="0.75"/><stop offset="1" stop-color="#ffcf3a" stop-opacity="0"/></radialGradient>'
)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = "#9466e0"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed = f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_sad = f'<path d="M-72 -22 Q -44 -40 -16 -46 M72 -22 Q 44 -40 16 -46" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    eyes_w = (f'<ellipse cx="-38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
              f'<circle cx="{-36+lx*8:.1f}" cy="{18+ly*8:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{18+ly*8:.1f}" r="8" fill="{ink}"/>')
    if kind == "listen":
        o.append(cover + closed + brows_up + f'<ellipse cx="0" cy="72" rx="12" ry="10" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "focus":
        o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M-56 18 q18 -6 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<ellipse cx="38" cy="16" rx="20" ry="23" fill="#fff" stroke="#221c2e" stroke-width="3"/><circle cx="{40+lx*7:.1f}" cy="{20+ly*7:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M-72 -18 Q -44 -14 -16 -10 M72 -44 Q 44 -50 16 -36" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-24 70 q26 -10 52 2" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M14 70 q8 22 22 6 q-6 -6 -22 -6z" fill="#ff7a9a" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/>')
    elif kind == "peek":
        o.append(eyes_w + brows_up + f'<ellipse cx="0" cy="74" rx="10" ry="9" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "sad":
        o.append(eyes_w.replace('r="8"', 'r="7"') + brows_sad +
                 f'<path d="M-30 80 q30 -24 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "flat":
        o.append(brows_flat + f'<path d="M-30 72 h60" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-34+lx*8:.1f}" cy="{22+ly*6:.1f}" r="9" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{22+ly*6:.1f}" r="9" fill="{ink}"/>'
                 f'<path d="M-60 16 h44 v-24 h-44z M16 16 h44 v-24 h-44z" fill="{base}"/><path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>')
    elif kind == "content":
        o.append(cover + closed + brows_flat +
                 f'<path d="M-30 64 q32 26 62 -4" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "dizzy":
        o.append(cover + f'<path d="M-54 0 l32 32 M-22 0 l-32 32 M22 0 l32 32 M54 0 l-32 32" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 + brows_up + f'<path d="M-30 74 q10 -12 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    sad_b = f'<path d="M-24 -16 l12 -5 M24 -16 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "listen":
        o.append(cheeks + closed + f'<ellipse cx="0" cy="13" rx="5" ry="4" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 + det_b + f'<rect x="-11" y="10" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>')
    elif kind == "wince":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 + sad_b + f'<path d="M-10 15 q5 -5 10 0 t10 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wow":
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/>'
                 f'<circle cx="{-12+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/>' + cheeks +
                 f'<ellipse cx="0" cy="20" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "peek":
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/>'
                 f'<circle cx="{-12+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/>' + cheeks +
                 f'<ellipse cx="0" cy="17" rx="4" ry="4" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "oops":
        o.append(eyes + cheeks + sad_b + f'<path d="M-12 14 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M26 -26 q8 13 0 18 q-8 -5 0 -18z" fill="#bfefff" stroke="#3a6a8a" stroke-width="2.5"/>')
    elif kind == "sad":
        o.append(eyes + cheeks + sad_b + f'<path d="M-9 17 q9 -8 18 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def stars_ring(x, y, t, r=70):
    return "".join(star_twinkle(x + r * math.cos(t * 6 + k * 2.1), y + 16 * math.sin(t * 6 + k * 2.1), 0.5) for k in range(3))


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


def dust(x, y, p, s=1.0, col="#f4e6d8", st="#b89a80"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(18 + 22*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def needles(x, y, p, seed=1, n=12):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        v = rnd.uniform(90, 220)
        xx = x + math.cos(a) * v * p
        yy = y + math.sin(a) * v * p * 0.7 + 200 * p * p
        rr = rnd.uniform(0, 180)
        o.append(f'<path d="M{xx-9:.1f} {yy:.1f} h18" transform="rotate({rr:.0f} {xx:.1f} {yy:.1f})" stroke="#3f8a52" stroke-width="5" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


def music_note(x, y, p, col="#ffffff"):
    if p <= 0 or p >= 1:
        return ""
    yy = y - 60 * p
    xx = x + 14 * math.sin(p * 9)
    return (f'<g transform="translate({xx:.1f} {yy:.1f})" opacity="{1 - p:.2f}"><path d="M0 0 v-34 l18 6 v8 l-14 -4 v24" fill="none" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="-6" cy="2" rx="9" ry="7" fill="{col}" stroke="{OL}" stroke-width="4"/></g>')


# ---------------------------------------------------------------- room
def snowflakes(t, x0, x1, y0, y1, n=18):
    rnd = random.Random(4)
    o = []
    for k in range(n):
        ph = rnd.random()
        sp = rnd.uniform(0.12, 0.22)
        q = (t * sp + ph) % 1
        x = lerp(x0, x1, rnd.random()) + 14 * math.sin(t * 1.3 + k)
        y = lerp(y0 - 20, y1 + 20, q)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.uniform(3,7):.1f}" fill="#ffffff" opacity="0.85"/>')
    return "".join(o)


def clock_svg(t):
    x, y = CLOCK
    # minutes after 11:00
    m = 57 + seg(t, T_M58 - 0.08, T_M58 + 0.06) + seg(t, T_M59 - 0.08, T_M59 + 0.06) + seg(t, T_DONG[0] - 0.1, T_DONG[0] + 0.02)
    am = m * 6 + (2 * math.sin((t - T_M58) * 40) * math.exp(-(t - T_M58) * 8) if t > T_M58 else 0)
    ah = (11 + m / 60) * 30
    o = [f'<g transform="translate({x} {y})">']
    o.append(f'<rect x="-14" y="62" width="28" height="140" rx="6" fill="#6a3e1c" stroke="{OL}" stroke-width="6"/>')
    # pendulum
    pa = 14 * math.sin(t * 2 * math.pi * 0.9)
    o.append(f'<g transform="translate(0 70) rotate({pa:.1f})"><path d="M0 0 V110" stroke="#c9a040" stroke-width="5"/><circle cy="118" r="16" fill="#e8c050" stroke="{OL}" stroke-width="5"/></g>')
    o.append(f'<circle r="74" fill="#6a3e1c" stroke="{OL}" stroke-width="7"/><circle r="60" fill="#f6eedc" stroke="{OL}" stroke-width="4"/>')
    for k in range(12):
        a = math.radians(k * 30)
        L = 12 if k % 3 == 0 else 6
        o.append(f'<path d="M{50*math.sin(a):.1f} {-50*math.cos(a):.1f} L{(50-L)*math.sin(a):.1f} {-(50-L)*math.cos(a):.1f}" stroke="{OL}" stroke-width="{6 if k%3==0 else 4}" stroke-linecap="round"/>')
    a1, a2 = math.radians(ah), math.radians(am)
    o.append(f'<path d="M0 0 L{28*math.sin(a1):.1f} {-28*math.cos(a1):.1f}" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
             f'<path d="M0 0 L{46*math.sin(a2):.1f} {-46*math.cos(a2):.1f}" stroke="#c22a3a" stroke-width="6" stroke-linecap="round"/>'
             f'<circle r="6" fill="{OL}"/>')
    # ring glow on DONG
    for td in T_DONG:
        p = seg(t, td, td + 0.6)
        if 0 < p < 1:
            o.append(f'<circle r="{74 + 70*p:.1f}" fill="none" stroke="#fff27a" stroke-width="{10*(1-p):.1f}" opacity="{1-p:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def room(t):
    o = [f'<rect x="-900" y="-600" width="2900" height="{FLOOR+600}" fill="url(#wallg)"/>']
    for x in range(-880, 2000, 70):
        o.append(f'<path d="M{x} -600 V{FLOOR}" stroke="#3a4888" stroke-width="18" opacity="0.35"/>')
    # small diamond pattern
    for yy in range(700, int(FLOOR), 120):
        for x in range(-860 + (yy // 120 % 2) * 35, 2000, 70):
            o.append(f'<path d="M{x} {yy-7} l6 7 l-6 7 l-6 -7z" fill="#5a6ab0" opacity="0.35"/>')
    # window (left)
    wx0, wx1, wy0, wy1 = 128.0, 338.0, 990.0, 1330.0
    o.append(f'<rect x="{wx0-20}" y="{wy0-20}" width="{wx1-wx0+40}" height="{wy1-wy0+40}" rx="8" fill="#e8dcc6" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="url(#nightsky)"/>')
    o.append(f'<circle cx="{wx1-58}" cy="{wy0+70}" r="34" fill="#fff6d6"/><circle cx="{wx1-44}" cy="{wy0+60}" r="30" fill="#2a3a76"/>')
    o.append(f'<path d="M{wx0} {wy1-40} Q {wx0+60} {wy1-78} {wx0+120} {wy1-52} Q {wx0+170} {wy1-36} {wx1} {wy1-62} V{wy1} H{wx0}Z" fill="#eaf2ff"/>')
    o.append(f'<path d="M{wx0+40} {wy1-60} l26 -80 l26 80z M{wx0+120} {wy1-58} l18 -56 l18 56z" fill="#1e3a4a" opacity="0.7"/>')
    o.append(f'<g clip-path="url(#winclip)">{snowflakes(t, wx0, wx1, wy0, wy1)}</g>')
    o.append(f'<path d="M{(wx0+wx1)/2} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2} H{wx1}" stroke="#e8dcc6" stroke-width="14"/>'
             f'<path d="M{(wx0+wx1)/2} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2} H{wx1}" stroke="{OL}" stroke-width="3" opacity="0.4"/>')
    # frosty corners
    o.append(f'<path d="M{wx0} {wy0} q40 6 60 0 q-20 18 -60 30z M{wx1} {wy1} q-50 -4 -70 0 q20 -16 70 -26z" fill="#ffffff" opacity="0.55"/>')
    o.append(f'<rect x="{wx0-34}" y="{wy1+18}" width="{wx1-wx0+68}" height="22" rx="6" fill="#e8dcc6" stroke="{OL}" stroke-width="6"/>')
    # garland above window
    for k in range(8):
        gx = wx0 - 30 + k * (wx1 - wx0 + 60) / 7
        o.append(f'<circle cx="{gx:.1f}" cy="{wy0-30 + 10*math.sin(k*1.4):.1f}" r="18" fill="#3f8a52" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<circle cx="{wx0+20}" cy="{wy0-26}" r="7" fill="#e8243a" stroke="{OL}" stroke-width="3"/><circle cx="{wx1-30}" cy="{wy0-30}" r="7" fill="#e8243a" stroke="{OL}" stroke-width="3"/>')
    # stockings on the wall (right, small) — one purple, one yellow
    for sx_, col in ((720.0, "#9466e0"), (790.0, "#ffd23c")):
        o.append(f'<path d="M{sx_-6} 1060 H{sx_+6}" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{sx_-20} 1064 h40 v70 q0 26 -30 26 h-28 q-16 0 -16 -14 q0 -14 16 -14 h18z" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<rect x="{sx_-24}" y="1058" width="48" height="20" rx="8" fill="#ffffff" stroke="{OL}" stroke-width="4"/>')
    o.append(clock_svg(t))
    # floor
    o.append(f'<rect x="-900" y="{FLOOR}" width="2900" height="900" fill="url(#floorg)"/>')
    for kx in range(-12, 30):
        o.append(f'<path d="M{kx*100} {FLOOR} L{(kx*100-540)*1.9+540:.0f} 2500" stroke="#3e2414" stroke-width="4" opacity="0.45"/>')
    o.append(f'<rect x="-900" y="{FLOOR-10}" width="2900" height="18" fill="#e8dcc6"/><rect x="-900" y="{FLOOR+6}" width="2900" height="6" fill="{OL}" opacity="0.5"/>')
    # rug
    o.append(f'<ellipse cx="{TX}" cy="{GROUND+6}" rx="430" ry="70" fill="#8a2a3a" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{TX}" cy="{GROUND+6}" rx="380" ry="54" fill="none" stroke="#f2d27a" stroke-width="6"/>'
             f'<ellipse cx="{TX}" cy="{GROUND+6}" rx="300" ry="38" fill="#a8364a"/>')
    # warm glow of the tree
    o.append(f'<ellipse cx="{TX}" cy="1450" rx="560" ry="520" fill="url(#treeglow)" opacity="{0.9 + 0.1*math.sin(t*3):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- tree
ORN = [(-120, 1585, "#e8243a"), (95, 1600, "#2a8fd8"), (-40, 1540, "#f2c84a"), (130, 1520, "#e8243a"),
       (-95, 1470, "#2a8fd8"), (45, 1455, "#f2c84a"), (-30, 1380, "#e8243a"), (80, 1360, "#9a5ae0"),
       (-70, 1330, "#f2c84a"), (20, 1290, "#2a8fd8"), (-15, 1240, "#e8243a")]


def tier(y0, y1, w, dark=False):
    """scalloped triangle tier: top at y0 (point), bottom edge at y1 with half width w."""
    c = "#2f7a46" if not dark else "#26683b"
    n = 5
    pts = f"M{TX} {y0} Q {TX - w*0.35:.1f} {lerp(y0, y1, 0.55):.1f} {TX - w:.1f} {y1:.1f} "
    for k in range(n):
        xa = TX - w + 2 * w * k / n
        xb = TX - w + 2 * w * (k + 1) / n
        pts += f"Q {(xa+xb)/2:.1f} {y1 + 26:.1f} {xb:.1f} {y1:.1f} "
    pts += f"Q {TX + w*0.35:.1f} {lerp(y0, y1, 0.55):.1f} {TX} {y0}Z"
    shade = (f'<path d="M{TX} {y0} Q {TX + w*0.35:.1f} {lerp(y0, y1, 0.55):.1f} {TX + w:.1f} {y1:.1f} Q {TX+w*0.6:.1f} {y1+20:.1f} {TX+w*0.3:.1f} {y1+6:.1f} Q {TX+w*0.2:.1f} {lerp(y0,y1,0.5):.1f} {TX} {y0}Z" fill="#256a3a" opacity="0.8"/>')
    hl = f'<path d="M{TX-8} {y0+30} Q {TX - w*0.3:.1f} {lerp(y0, y1, 0.6):.1f} {TX - w*0.72:.1f} {y1-12:.1f}" fill="none" stroke="#4aa060" stroke-width="8" stroke-linecap="round" opacity="0.7"/>'
    return f'<path d="{pts}" fill="{c}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>' + shade + hl


def light_bulbs(t, sync=0.0):
    o = []
    cols = ["#ff4a5a", "#ffd23a", "#4ac8ff", "#7be08a", "#ff8ad8"]
    swags = [(1300, 60, 1280, 1330), (1420, 110, 1395, 1455), (1545, 160, 1520, 1590)]
    k = 0
    for (yc, w, ya, yb) in swags:
        o.append(f'<path d="M{TX-w-10} {ya} Q {TX} {yb+30} {TX+w+10} {ya}" fill="none" stroke="#1e3a22" stroke-width="4"/>')
        nb = 5 + int(w / 40)
        for j in range(nb):
            q = (j + 0.5) / nb
            x = lerp(TX - w - 10, TX + w + 10, q)
            y = (1 - q) ** 2 * ya + 2 * (1 - q) * q * (yb + 30) + q * q * ya
            col = cols[k % 5]
            on = 0.55 + 0.45 * math.sin(t * 4 + k * 1.7)
            on = lerp(on, 1.0, sync)
            o.append(f'<circle cx="{x:.1f}" cy="{y+6:.1f}" r="{18 + 8*on:.1f}" fill="{col}" opacity="{0.28*on:.2f}"/>'
                     f'<ellipse cx="{x:.1f}" cy="{y+7:.1f}" rx="6" ry="9" fill="{col}" stroke="{OL}" stroke-width="2.5"/>'
                     f'<circle cx="{x-2:.1f}" cy="{y+4:.1f}" r="2.5" fill="#ffffff" opacity="{0.4 + 0.6*on:.2f}"/>')
            k += 1
    return "".join(o)


def star_svg(x, y, rot=0.0, s=1.0, glow=1.0):
    pts = []
    for k in range(10):
        a = math.radians(k * 36 - 90)
        rr = 40 if k % 2 == 0 else 17
        pts.append(f"{rr*math.cos(a):.1f},{rr*math.sin(a):.1f}")
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<circle r="64" fill="url(#halo)" opacity="{glow:.2f}"/>'
            f'<polygon points="{" ".join(pts)}" fill="#ffd23a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<polygon points="0,-28 6,-8 -6,-8" fill="#fff6a8"/></g>')


def tree_svg(t, star_on, sync):
    o = []
    # stand + trunk
    o.append(f'<rect x="{TX-18}" y="{TBASE-30}" width="36" height="70" fill="#6a3e1c" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M{TX-70} {TBASE+20} h140 l-14 52 h-112z" fill="#9a6a3a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M{TX-66} {TBASE+34} h132 M{TX-62} {TBASE+50} h124" stroke="#6a4420" stroke-width="5"/>')
    o.append(tier(1430, TBASE, 205))
    o.append(tier(1320, 1500, 160))
    o.append(tier(TTOP, 1375, 112))
    for x, y, c in ORN:
        o.append(f'<path d="M{TX+x:.1f} {y-16} v-8" stroke="#c9a040" stroke-width="4"/>'
                 f'<circle cx="{TX+x:.1f}" cy="{y:.1f}" r="16" fill="{c}" stroke="{OL}" stroke-width="4"/>'
                 f'<circle cx="{TX+x-5:.1f}" cy="{y-5:.1f}" r="5" fill="#ffffff" opacity="0.7"/>')
    o.append(light_bulbs(t, sync))
    if star_on:
        o.append(star_svg(STAR0[0], STAR0[1], 0, 1.0, 0.8 + 0.2 * math.sin(t * 5)))
    return "".join(o)


def front_fronds(x, y, s):
    """a few branch tips drawn over a stuck character so he looks lodged in the tree."""
    o = []
    for dx, dy, a in ((-0.85, 0.35, 200), (0.9, 0.2, -20), (-0.6, 0.85, 150), (0.7, 0.8, 30)):
        cx, cy = x + dx * 100 * s, y + dy * 100 * s
        o.append(f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({a})"><path d="M-44 0 Q 0 -26 44 0 Q 0 18 -44 0Z" fill="#2f7a46" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M-30 -2 h52" stroke="#4aa060" stroke-width="5" stroke-linecap="round"/></g>')
    return "".join(o)


def tree_wob(t):
    a = 0.0
    for t0, amp in ((T_GSTICK, 5.0), (T_NSTICK, 4.0), (T_DONG[0], 1.2), (T_DONG[1], 1.2), (T_DONG[2], 1.6)):
        k = t - t0
        if k >= 0:
            a += amp * math.exp(-k * 2.6) * math.sin(k * 11)
    # final slow lean under Grumpo's weight
    a -= 3.0 * eio(seg(t, T_SIGH, DUR))
    return a


# ---------------------------------------------------------------- gift
def gift_state(t):
    """x, bottom y, rot, lid lift, bulge, visible lid."""
    x, b, rot, lid, lidrot, lidx = BX, BB, 0.0, 0.0, 0.0, 0.0
    if T_TUG0 <= t < T_TUG1 + 0.1:
        p = seg(t, T_TUG0, T_TUG1 + 0.1)
        x = BX + 38 * math.sin(p * math.pi * 5) * math.sin(p * math.pi)
        rot = 3 * math.sin(p * math.pi * 5)
    # lift + shake (held by Grumpo)
    lift = eio(seg(t, T_LIFT0, T_LIFT1)) * (1 - eio(seg(t, T_DOWN0, T_DOWN1)))
    b -= 80 * lift
    x -= 18 * lift
    if T_SH0 <= t < T_SH1:
        k = t - T_SH0
        x += 13 * math.sin(k * 55)
        b += 8 * math.sin(k * 41)
        rot += 5 * math.sin(k * 47)
    if T_BOING1 <= t < T_BOING1 + 0.5:
        k = t - T_BOING1
        lid = 30 * math.exp(-k * 9) * abs(math.sin(k * 30)) + 18 * (1 - seg(t, T_BOING1, T_BOING1 + 0.08)) * (k < 0.08)
        b -= 24 * math.sin(math.pi * seg(t, T_BOING1, T_BOING1 + 0.25))
    # crack open
    lid += 40 * eio(seg(t, T_CRACK0, T_CRACK1))
    # lid flies off
    fly = 0.0
    if t >= T_POP:
        p = seg(t, T_POP, T_POP + 0.55)
        fly = p
        lid = 40 + 1400 * eout(p)
        lidrot = -260 * p
        lidx = -120 * p
    if t >= T_POP:
        k = t - T_POP
        b += -10 * math.exp(-k * 8) * math.sin(k * 40)
    return dict(x=x, b=b, rot=rot, lid=lid, lidrot=lidrot, lidx=lidx, fly=fly)


def tag_svg(ax, ay, t):
    """gift tag hanging from (ax, ay). Flips at T_TAG to show: purple + yellow dots and a clock at 12."""
    sw = 0.0
    if T_TUG0 <= t < T_TAG:
        sw = 18 * math.sin((t - T_TUG0) * 14)
    p = seg(t, T_TAG, T_TAG + 0.28)
    k = t - T_TAG - 0.28
    if k > 0:
        sw = 10 * math.exp(-k * 4) * math.sin(k * 12)
    flip = math.cos(p * math.pi)  # 1 -> -1
    showback = flip < 0
    sx = abs(flip) if abs(flip) > 0.06 else 0.06
    o = [f'<g transform="translate({ax:.1f} {ay:.1f}) rotate({sw:.1f})">']
    o.append(f'<path d="M0 0 Q 12 34 34 60" fill="none" stroke="#f2c84a" stroke-width="4"/>')
    o.append(f'<g transform="translate(48 110) rotate(-8) scale({sx*1.35:.3f} 1.35)">')
    o.append('<path d="M-52 -40 L36 -40 L56 -20 L56 20 L36 40 L-52 40Z" fill="#f6eedc" stroke="#221c2e" stroke-width="5" stroke-linejoin="round"/>'
             '<circle cx="40" cy="0" r="7" fill="#c9a040" stroke="#221c2e" stroke-width="3"/>')
    if showback:
        o.append('<circle cx="-34" cy="-14" r="13" fill="#9466e0" stroke="#221c2e" stroke-width="3.5"/>'
                 '<path d="M-21 -14 h8 M-17 -18 v8" stroke="#c22a3a" stroke-width="4" stroke-linecap="round"/>'
                 '<circle cx="-4" cy="-14" r="13" fill="#ffd23c" stroke="#221c2e" stroke-width="3.5"/>'
                 '<circle cx="-38" cy="-16" r="2" fill="#221c2e"/><circle cx="-30" cy="-16" r="2" fill="#221c2e"/>'
                 '<circle cx="-8" cy="-16" r="2" fill="#221c2e"/><circle cx="0" cy="-16" r="2" fill="#221c2e"/>'
                 '<circle cx="-18" cy="20" r="15" fill="#ffffff" stroke="#221c2e" stroke-width="3.5"/>'
                 '<path d="M-18 20 V8 M-18 20 V10" stroke="#c22a3a" stroke-width="4" stroke-linecap="round"/>'
                 '<circle cx="-18" cy="20" r="2.5" fill="#221c2e"/>'
                 '<path d="M2 20 l8 -6 v12z" fill="#221c2e"/>'
                 '<rect x="14" y="8" width="18" height="24" rx="3" fill="#c22a3a" stroke="#221c2e" stroke-width="3"/>'
                 '<path d="M14 18 h18 M23 8 v24" stroke="#f2c84a" stroke-width="3"/>')
    else:
        o.append('<path d="M-34 -10 q20 -10 40 0 M-34 10 q20 -10 40 0" fill="none" stroke="#d8c8a8" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g></g>')
    return "".join(o)


def spring_path(x0, y0, x1, y1, n=9, w=26):
    pts = [f"{x0:.1f},{y0:.1f}"]
    for k in range(1, n):
        q = k / n
        x = lerp(x0, x1, q)
        y = lerp(y0, y1, q)
        dx, dy = y1 - y0, -(x1 - x0)
        d = math.hypot(dx, dy) + 1e-6
        s = w * (1 if k % 2 else -1)
        pts.append(f"{x + dx/d*s:.1f},{y + dy/d*s:.1f}")
    pts.append(f"{x1:.1f},{y1:.1f}")
    pl = " ".join(pts)
    return (f'<polyline points="{pl}" fill="none" stroke="{OL}" stroke-width="15" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#c8ccd8" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round" opacity="0.7"/>')


def glove_svg(x, y, rot, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            '<rect x="-30" y="30" width="60" height="36" rx="10" fill="#f6eedc" stroke="#221c2e" stroke-width="6"/>'
            '<path d="M-30 44 h60" stroke="#c22a3a" stroke-width="6"/>'
            '<path d="M-46 30 Q -60 -40 0 -54 Q 58 -58 56 0 Q 56 34 30 36 L-30 36 Q -46 36 -46 30Z" fill="#e8243a" stroke="#221c2e" stroke-width="7" stroke-linejoin="round"/>'
            '<path d="M30 -2 Q 62 -6 58 22 Q 52 40 26 30" fill="#d01c32" stroke="#221c2e" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M-28 -36 Q -10 -48 16 -44" fill="none" stroke="#ff8a96" stroke-width="8" stroke-linecap="round"/>'
            '<path d="M-20 4 Q 0 14 20 4" fill="none" stroke="#8a1020" stroke-width="5" stroke-linecap="round"/></g>')


def glove_state(t):
    """returns (x, y, rot) of glove centre, or None. Spring base sits on the gift's top centre."""
    if t < T_POP:
        return None
    keys = [(T_POP, (560, 1600, 0)), (T_POP + 0.08, (560, 1390, 0)), (T_HITG, (470, 1520, -60)),
            (T_HITG + 0.16, (650, 1420, 30)), (T_HITN, (668, 1520, 65)), (T_HITN + 0.18, (560, 1480, 0))]
    if t < keys[-1][0]:
        x, y, r = kf(t, keys, eout)
        return x, y, r
    k = t - keys[-1][0]
    x = 560 + 55 * math.exp(-k * 3.5) * math.sin(k * 13)
    y = 1480 + 6 * math.sin(t * 3)
    r = 18 * math.exp(-k * 3.5) * math.sin(k * 13)
    for td in T_DONG:
        q = t - td
        if 0 <= q < 0.5:
            y -= 18 * math.exp(-q * 7) * abs(math.sin(q * 20))
    # bow
    bow = math.sin(math.pi * seg(t, T_BOW0, T_BOW1))
    r -= 38 * bow
    y += 22 * bow
    return x, y, r


def gift_svg(t, gs, xray=0.0, sil=0.0, peel=0.0, tape_gone=False):
    x, b, rot = gs["x"], gs["b"], gs["rot"]
    top = b - BH
    o = [f'<g transform="rotate({rot:.1f} {x:.1f} {b:.1f})">']
    o.append(shadow(x, b + 2, 140, 1.0))
    # body
    o.append(f'<rect x="{x-BW/2:.1f}" y="{top:.1f}" width="{BW}" height="{BH}" rx="6" fill="#d8343e" stroke="{OL}" stroke-width="7"/>')
    if xray > 0:
        o.append(f'<rect x="{x-BW/2+4:.1f}" y="{top+4:.1f}" width="{BW-8}" height="{BH-8}" rx="4" fill="url(#xglow)" opacity="{xray:.2f}"/>')
        # silhouette: spring + glove inside
        jx = -26 * sil
        jy = -10 * sil
        o.append(f'<g opacity="{0.9*xray:.2f}" clip-path="url(#giftclip)">'
                 f'<path d="M{x-28+jx*0.3:.1f} {b-10:.1f} l46 -12 l-46 -12 l46 -12 l-46 -12 l46 -12" fill="none" stroke="#5a0a18" stroke-width="12" stroke-linejoin="round"/>'
                 f'<path d="M{x-58+jx:.1f} {b-74+jy:.1f} Q {x-66+jx:.1f} {b-126+jy:.1f} {x-6+jx:.1f} {b-128+jy:.1f} Q {x+46+jx:.1f} {b-128+jy:.1f} {x+44+jx:.1f} {b-84+jy:.1f} Q {x+66+jx:.1f} {b-90+jy:.1f} {x+60+jx:.1f} {b-70+jy:.1f} Q {x+50+jx:.1f} {b-58+jy:.1f} {x+30+jx:.1f} {b-64+jy:.1f} L{x-50+jx:.1f} {b-64+jy:.1f}Z" fill="#5a0a18"/></g>')
    else:
        # polka dots
        for k, (dx, dy) in enumerate(((-80, 30), (-50, 90), (50, 30), (82, 92), (-84, 104), (76, 58), (-18, 106), (22, 70), (-60, 60))):
            o.append(f'<circle cx="{x+dx:.1f}" cy="{top+dy:.1f}" r="7" fill="#ffffff" opacity="0.8"/>')
        o.append(f'<rect x="{x+BW/2-34:.1f}" y="{top+6:.1f}" width="28" height="{BH-12}" fill="#a8222e" opacity="0.6"/>')
    o.append(f'<rect x="{x-16:.1f}" y="{top+2:.1f}" width="32" height="{BH-4}" fill="#f2c84a" stroke="{OL}" stroke-width="5" opacity="{1 - 0.35*xray:.2f}"/>')
    # tape strips across the seam (front)
    for k, tx_ in enumerate((x - 72, x + 72)):
        if k == 0 and tape_gone:
            continue
        if k == 0 and peel > 0:
            # peel from the bottom up: stuck part shrinks, free end curls out
            stuck = 52 * (1 - peel)
            o.append(f'<rect x="{tx_-13:.1f}" y="{top-24:.1f}" width="26" height="{stuck:.1f}" fill="#d8f0ff" opacity="0.65" stroke="#8ab0c8" stroke-width="2"/>')
            fy = top - 24 + stuck
            L = 52 - stuck
            o.append(f'<path d="M{tx_-13:.1f} {fy:.1f} q-6 {L*0.5:.1f} -{10+L*0.6:.1f} {L*0.7:.1f} l26 4 q6 -{L*0.4:.1f} {10+L*0.6-26+26:.1f} -{L*0.7+4:.1f}z" fill="#d8f0ff" opacity="0.65" stroke="#8ab0c8" stroke-width="2"/>')
        else:
            o.append(f'<rect x="{tx_-13:.1f}" y="{top-24:.1f}" width="26" height="52" fill="#e8f8ff" opacity="0.8" stroke="#6a98b8" stroke-width="3"/>'
                     f'<path d="M{tx_-7:.1f} {top-18:.1f} v40" stroke="#ffffff" stroke-width="3" opacity="0.7"/>')
    o.append('</g>')
    return "".join(o)


def inside_dark(gs):
    """dark gap between body and lifted lid."""
    if gs["lid"] < 2:
        return ""
    top = gs["b"] - BH
    h = min(gs["lid"], 60)
    return (f'<g transform="rotate({gs["rot"]:.1f} {gs["x"]:.1f} {gs["b"]:.1f})"><path d="M{gs["x"]-BW/2+4:.1f} {top:.1f} L{gs["x"]-BW/2+10:.1f} {top-h:.1f} H{gs["x"]+BW/2-10:.1f} L{gs["x"]+BW/2-4:.1f} {top:.1f}Z" fill="#1a0e18" stroke="{OL}" stroke-width="5"/></g>')


def lid_svg(t, gs, tilt=0.0):
    x, b = gs["x"] + gs["lidx"], gs["b"]
    top = b - BH - gs["lid"]
    o = [f'<g transform="rotate({gs["rot"]:.1f} {gs["x"]:.1f} {b:.1f}) translate(0 0) rotate({gs["lidrot"]:.1f} {x:.1f} {top-LH/2:.1f})">']
    o.append(f'<rect x="{x-LW/2:.1f}" y="{top-LH:.1f}" width="{LW}" height="{LH}" rx="8" fill="#e8434c" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M{x-LW/2+8:.1f} {top-LH+9:.1f} H{x+LW/2-8:.1f}" stroke="#ff7a80" stroke-width="5" stroke-linecap="round"/>'
             f'<rect x="{x-17:.1f}" y="{top-LH+2:.1f}" width="34" height="{LH-4}" fill="#f2c84a" stroke="{OL}" stroke-width="5"/>')
    # bow
    by = top - LH
    o.append(f'<path d="M{x:.1f} {by:.1f} Q {x-70:.1f} {by-58:.1f} {x-86:.1f} {by-18:.1f} Q {x-70:.1f} {by+14:.1f} {x:.1f} {by:.1f}Z" fill="#f2c84a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{x:.1f} {by:.1f} Q {x+70:.1f} {by-58:.1f} {x+86:.1f} {by-18:.1f} Q {x+70:.1f} {by+14:.1f} {x:.1f} {by:.1f}Z" fill="#f2c84a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{x-50:.1f} {by-24:.1f} q16 -10 30 4 M{x+50:.1f} {by-24:.1f} q-16 -10 -30 4" fill="none" stroke="#c99a20" stroke-width="5" stroke-linecap="round"/>'
             f'<path d="M{x-8:.1f} {by+4:.1f} l-26 40 l12 -2 l6 10 l18 -40z M{x+8:.1f} {by+4:.1f} l26 40 l-12 -2 l-6 10 l-18 -40z" fill="#e8b830" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<ellipse cx="{x:.1f}" cy="{by:.1f}" rx="16" ry="13" fill="#ffd84a" stroke="{OL}" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def flashlight_svg(x, y, on, rot=180):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    if on > 0:
        o.append(f'<path d="M40 -16 L200 -80 L200 80 L40 16Z" fill="url(#beam)" opacity="{0.7*on:.2f}"/>')
    o.append('<rect x="-34" y="-12" width="56" height="24" rx="6" fill="#3a3a48" stroke="#221c2e" stroke-width="5"/>'
             '<path d="M22 -18 L40 -22 L40 22 L22 18Z" fill="#5a5a6a" stroke="#221c2e" stroke-width="5" stroke-linejoin="round"/>'
             f'<rect x="-14" y="-16" width="10" height="8" rx="2" fill="{"#ff4a4a" if on > 0 else "#7a7a88"}" stroke="#221c2e" stroke-width="3"/>')
    if on > 0:
        o.append(f'<ellipse cx="40" cy="0" rx="5" ry="18" fill="#fff6c8" opacity="{on:.2f}"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- characters
def g_state(t, gs):
    g = dict(x=330.0, y=GY, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), hands=[None, None],
             stars=False, scale=1.0, layer="front", fronds=False, string=False)
    gx, gb = gs["x"], gs["b"]
    if t < T_GRAB:
        p = eio(seg(t, -0.05, 1.05))
        g["x"] = lerp(190, 330, p)
        hop = abs(math.sin(t * math.pi * 3.6)) * (1 - seg(t, 0.95, 1.1))
        g["y"] = GY - 16 * hop
        g["sx"], g["sy"] = 1 + 0.04 * hop, 1 - 0.04 * hop
        g["rot"] = 5 * math.sin(t * math.pi * 3.6)
        g["ex"], g["look"] = "smug", (1, 0.3)
        g["hands"] = [(g["x"] + 70, g["y"] - 40), (g["x"] + 104, g["y"] - 10)]
        if t > 0.95:
            q = seg(t, 0.95, T_GRAB)
            g["hands"][1] = (lerp(g["x"] + 104, gx - 96, q), lerp(g["y"] - 10, gb - BH - 18, q))
        return g
    if t < T_TUG0:
        g["x"] = 330
        g["ex"] = "shock" if t < T_GRAB + 0.25 else "angry"
        g["look"] = (1, 0)
        g["sx"], g["sy"] = squash(t, T_GRAB, 0.25, -0.1)
        g["hands"] = [(gx - 96, gb - BH - 18), (gx - 104, gb - 60)]
        return g
    if t < T_TAG:
        p = seg(t, T_TUG0, T_TUG1 + 0.1)
        g["x"] = 330 + (gx - BX) * 0.9 - 8
        g["rot"] = -7 + 4 * math.sin(t * 20)
        g["ex"], g["look"] = "angry", (1, 0)
        g["hands"] = [(gx - 96, gb - BH - 18), (gx - 104, gb - 60)]
        return g
    if t < T_CLOCK:
        p = eio(seg(t, T_READ, T_READ + 0.3))
        g["x"] = lerp(330, 370, p)
        g["rot"] = 10 * p
        g["y"] = GY + 6 * p
        g["ex"] = "shock" if t < T_READ else "grumpy"
        g["look"] = (1, 0.7)
        if t < T_TAG + 0.3:
            g["hands"] = [(gx - 96, gb - BH - 18), None]
        return g
    if t < T_SLUMP:
        p = eio(seg(t, T_CLOCK, T_CLOCK + 0.25))
        g["x"] = lerp(370, 340, p)
        g["rot"] = lerp(10, -8, p)
        g["ex"], g["look"] = "grumpy", (1, -1)
        return g
    if t < T_IDEA:
        g["x"] = 340
        g["sx"], g["sy"] = 1.07, 0.9
        g["y"] = GY + 10
        g["face"] = "flat"
        g["look"] = (0.4, 0.4)
        # impatient foot tap -> hand drums on hip
        g["hands"] = [(g["x"] + 108, g["y"] + 40 + 8 * math.sin(t * 30)), None]
        return g
    if t < T_FIST + 0.25:
        g["x"] = 340
        g["ex"], g["look"] = "smug", (1, 0)
        sxq, syq = squash(t, T_IDEA, 0.3, -0.12)
        g["sx"], g["sy"] = sxq, syq
        if t < T_FIST - 0.15:
            g["hands"] = [(g["x"] + 60, g["y"] - 160)]
        else:
            q = eio(seg(t, T_FIST - 0.15, T_FIST))
            g["hands"] = [(lerp(g["x"] + 60, 548, q), lerp(g["y"] - 160, 1520, q))]
        return g
    if t < T_LIFT0:
        g["x"] = lerp(340, 360, seg(t, T_FIST + 0.25, T_LIFT0))
        g["ex"], g["look"] = "smug", (1, 0.4)
        g["hands"] = [(gx - 112, gb - 90), (gx - 104, gb - 30)]
        return g
    if t < T_DOWN1:
        g["x"] = 360
        top = gb - BH
        g["hands"] = [(gx - 114, top + 40), (gx - 106, gb - 14)]
        if t < T_SH0:
            g["ex"], g["look"] = "smug", (1, 0)
            g["rot"] = 10 * seg(t, T_LIFT0, T_LIFT1)
        elif t < T_BOING1:
            g["face"] = "listen"
            g["rot"] = 12 + 3 * math.sin(t * 47)
            g["x"] = 360 + 4 * math.sin(t * 55)
        elif t < T_BOING1 + 0.15:
            g["ex"], g["look"] = "shock", (1, -0.3)
            g["x"] = 350
            g["sx"], g["sy"] = squash(t, T_BOING1, 0.15, -0.12)
        else:
            g["ex"], g["look"] = "suspicious", (1, 0.3)
            g["rot"] = 4
        return g
    if t < T_LEAN0:
        g["x"] = 350
        g["ex"], g["look"] = "grumpy", (1, 0.2)
        if t > T_FL:
            g["look"] = (1, 0.4)
        return g
    if t < T_TWITCH + 0.05:
        p = eio(seg(t, T_LEAN0, T_LEAN1))
        g["x"] = lerp(350, 412, p)
        g["y"] = GY - 6 * p
        g["rot"] = 18 * p
        g["ex"], g["look"] = "suspicious", (1, 0.4)
        g["hands"] = [(g["x"] - 100, g["y"] + 50)] if p > 0.3 else [None]
        return g
    if t < T_LAND:
        p = seg(t, T_JUMP0, T_LAND)
        g["x"] = lerp(412, 255, p)
        g["y"] = lerp(GY - 6, GY + 14, p) - 230 * 4 * p * (1 - p)
        g["rot"] = lerp(18, -30, p)
        g["ex"], g["look"] = "shock", (1, 0.2)
        g["sx"], g["sy"] = 0.94, 1.1
        g["hands"] = [(g["x"] - 110, g["y"] - 120), (g["x"] + 110, g["y"] - 120)]
        return g
    if t < T_M59:
        g["x"] = 255
        g["y"] = GY + 14
        sxq, syq = squash(t, T_LAND, 0.3, 0.24)
        g["sx"], g["sy"] = sxq, syq
        g["rot"] = -10 * (1 - seg(t, T_LAND, T_LAND + 0.4))
        g["ex"] = "shock" if t < T_LAND + 0.3 else "angry"
        g["look"] = (1, 0)
        g["stars"] = t < T_LAND + 0.5
        return g
    if t < T_KNUCK:
        p = eio(seg(t, T_M59, T_KNUCK))
        g["x"] = lerp(255, 365, p)
        g["y"] = GY + 14 * (1 - p) - 10 * abs(math.sin(p * math.pi * 2))
        g["ex"], g["look"] = "grumpy", (1, 0.3)
        return g
    if t < T_PEEL[0] - 0.05:
        g["x"] = 365
        g["ex"], g["look"] = "smug", (1, 0.3)
        j = 5 * math.sin(t * 60) if t > T_KNUCK + 0.1 else 0
        g["hands"] = [(g["x"] + 78, g["y"] - 10 + j), (g["x"] + 104, g["y"] + 12 - j)]
        return g
    top = gb - BH
    tapex = gx - 72
    if t < T_PEELEND:
        g["x"] = 372
        g["rot"] = 8
        g["face"], g["look"] = "focus", (1, 0.5)
        pp = peel_amount(t)
        fy = top - 24 + 52 * (1 - pp)
        g["hands"] = [(tapex - 20 - 20 * pp, fy + 18 + 22 * pp)]
        # freeze on each squeak
        for tp in T_PEEL:
            if tp <= t < tp + 0.18:
                g["sx"], g["sy"] = 1.03, 0.97
        return g
    if t < T_CRACK0:
        g["x"] = 372
        g["ex"], g["look"] = "smug", (1, 0)
        q = seg(t, T_PEELEND, T_PEELEND + 0.15)
        g["hands"] = [(lerp(tapex - 40, tapex + 10, q), lerp(top + 20, top - 40, q))]
        return g
    if t < T_POP:
        p = eio(seg(t, T_CRACK0, T_CRACK1))
        g["x"] = lerp(372, 425, p) + 4 * seg(t, T_HOLD0, T_HOLD1)
        g["y"] = lerp(GY, 1598, p)
        g["rot"] = lerp(8, 22, p)
        g["face"], g["look"] = "peek", (1, 0.6)
        g["hands"] = [(gx - BW / 2 - 6, gb - BH - gs["lid"] - 14)]
        return g
    if t < T_HITG:
        g["x"], g["y"], g["rot"] = 425, 1598, 22
        g["ex"], g["look"] = "shock", (0.6, -1)
        g["sx"], g["sy"] = squash(t, T_POP, 0.12, -0.15)
        return g
    if t < T_GSTICK:
        p = seg(t, T_HITG, T_GSTICK)
        e = eout(p)
        g["x"] = lerp(425, 420, e) - 120 * math.sin(math.pi * p)
        g["y"] = lerp(1598, 1470, e) - 120 * math.sin(math.pi * p)
        g["rot"] = 22 - 400 * e
        g["scale"] = lerp(1.0, 0.8, e)
        g["face"] = "dizzy"
        g["sx"], g["sy"] = (0.85, 1.12) if p < 0.15 else (1, 1)
        g["hands"] = [(g["x"] - 100 * g["scale"], g["y"] - 90 * g["scale"]), (g["x"] + 100 * g["scale"], g["y"] - 80 * g["scale"])]
        g["layer"] = "tree"
        return g
    # stuck in the tree
    g["x"], g["y"], g["rot"], g["scale"] = 420, 1470, -8, 0.8
    g["layer"] = "tree"
    g["fronds"] = True
    g["string"] = True
    g["sx"], g["sy"] = squash(t, T_GSTICK, 0.3, 0.2)
    if t < T_WAKE:
        g["face"] = "dizzy"
        g["stars"] = True
    elif t < T_DONG[0]:
        g["face"], g["look"] = "sad", (0.6, -0.6)
    elif t < T_SIGH:
        g["face"], g["look"] = "flat", (1, 0.2)
        for td in T_DONG:
            if td <= t < td + 0.12:
                g["face"] = "listen"
    else:
        g["face"], g["look"] = "flat", (1, 0.4)
        g["sx"], g["sy"] = squash(t, T_SIGH, 0.6, 0.1)
    return g


def peel_amount(t):
    p = 0.0
    for k, tp in enumerate(T_PEEL):
        p += 0.32 * eio(seg(t, tp, tp + 0.22))
    p += 0.04 * seg(t, T_PEEL[-1] + 0.3, T_PEELEND)
    return cl(p)


def n_state(t, gs):
    n = dict(x=790.0, y=NY, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0), hands=[None, None],
             stars=False, scale=1.0, layer="front", tape=False, halo=False, fronds=False, flash=None)
    gx, gb = gs["x"], gs["b"]
    if t < T_GRAB:
        p = eio(seg(t, -0.05, 1.05))
        n["x"] = lerp(930, 790, p)
        hop = abs(math.sin(t * math.pi * 4.2 + 0.6)) * (1 - seg(t, 0.95, 1.1))
        n["y"] = NY - 18 * hop
        n["rot"] = -6 * math.sin(t * math.pi * 4.2)
        n["face"], n["look"] = "sly", (-1, 0.3)
        n["hands"] = [(n["x"] - 66, n["y"] - 36), (n["x"] - 92, n["y"] - 6)]
        if t > 0.95:
            q = seg(t, 0.95, T_GRAB)
            n["hands"][1] = (lerp(n["x"] - 92, gx + 96, q), lerp(n["y"] - 6, gb - BH - 18, q))
        return n
    if t < T_TUG0:
        n["face"] = "wow" if t < T_GRAB + 0.25 else "frown"
        n["look"] = (-1, 0)
        n["sx"], n["sy"] = squash(t, T_GRAB, 0.25, -0.1)
        n["hands"] = [(gx + 96, gb - BH - 18), (gx + 102, gb - 60)]
        return n
    if t < T_TAG:
        n["x"] = 790 + (gx - BX) * 0.9 + 8
        n["rot"] = 7 + 4 * math.sin(t * 20 + 1)
        n["face"], n["look"] = "strain", (-1, 0)
        n["hands"] = [(gx + 96, gb - BH - 18), (gx + 102, gb - 60)]
        return n
    if t < T_CLOCK:
        p = eio(seg(t, T_READ, T_READ + 0.3))
        n["x"] = lerp(790, 770, p)
        n["rot"] = -10 * p
        n["face"] = "wow"
        n["look"] = (-1, 0.8)
        return n
    if t < T_SLUMP:
        p = eio(seg(t, T_CLOCK, T_CLOCK + 0.25))
        n["x"] = lerp(770, 780, p)
        n["face"], n["look"] = "wow", (0.6, -1)
        return n
    if t < T_IDEA:
        n["sx"], n["sy"] = 1.08, 0.9
        n["y"] = NY + 10
        n["face"], n["look"] = "sad", (-0.4, 0.5)
        return n
    if t < T_LIFT0:
        n["x"] = 780
        n["face"] = "sly" if t > T_IDEA + 0.25 else "wow"
        n["look"] = (-1, 0)
        n["y"] = NY - 10 * abs(math.sin((t - T_IDEA) * 9)) * (t < T_FIST - 0.15)
        if t >= T_FIST - 0.15:
            q = eio(seg(t, T_FIST - 0.15, T_FIST))
            n["hands"] = [(lerp(n["x"] - 80, 572, q), lerp(n["y"], 1520, q))]
            if t > T_FIST + 0.25:
                n["hands"] = [None]
        return n
    if t < T_DOWN1:
        # ear pressed to the gift's right side (on tiptoe)
        top = gb - BH
        n["x"] = gx + BW / 2 + NR - 18
        n["y"] = min(NY, top + 64)
        n["rot"] = -16
        if t < T_SH0:
            n["face"], n["look"] = "sly", (-1, 0)
        elif t < T_BOING1:
            n["face"] = "listen"
            n["rot"] = -16 + 3 * math.sin(t * 47 + 1)
        elif t < T_BOING1 + 0.15:
            n["face"] = "wow"
            n["x"] += 26
            n["sx"], n["sy"] = squash(t, T_BOING1, 0.15, -0.14)
        else:
            n["face"], n["look"] = "oops", (-1, 0)
            n["x"] += 26
            n["rot"] = -6
        n["hands"] = [(gx + BW / 2 + 6, top + 50)] if t < T_BOING1 else [None]
        return n
    if t < T_JUMP0:
        n["x"] = 795
        top = gb - BH
        if t < T_FL:
            n["face"], n["look"] = "sly", (-1, 0)
            n["hands"] = [None]
        else:
            n["face"], n["look"] = "sly", (-1, 0)
            q = eio(seg(t, T_FL, T_FL + 0.3))
            hx, hy = lerp(n["x"] - 40, gx + BW / 2 + 34, q), lerp(n["y"] - 60, top + 24, q)
            n["hands"] = [(hx, hy)]
            n["flash"] = (hx, hy, 1.0 * seg(t, T_FLON, T_FLON + 0.12))
        return n
    if t < T_M59:
        n["x"] = 795
        top = gb - BH
        if t < T_LOL:
            n["face"], n["look"] = "wow", (-1, -0.4)
            hx, hy = gx + BW / 2 + 34, top + 24
            n["hands"] = [(hx, hy)]
            n["flash"] = (hx, hy, 1.0)
        else:
            n["face"] = None
            n["ex"] = "joy"
            n["y"] = NY - 14 * abs(math.sin((t - T_LOL) * 14))
            n["rot"] = 6 * math.sin((t - T_LOL) * 14)
            n["hands"] = [(n["x"] - 60, n["y"] + 70)]
            n["flash"] = (n["x"] - 60, n["y"] + 70, 1.0 - seg(t, T_M59 - 0.2, T_M59))
        return n
    if t < T_CRACK0:
        n["x"] = 790
        if t < T_PEEL[0]:
            n["face"], n["look"] = "nervous" if False else "oops", (-1, 0.2)
        else:
            n["face"], n["look"] = "peek", (-1, 0.3)
            for tp in T_PEEL:
                if tp <= t < tp + 0.3:
                    n["face"] = "wince"
                    n["sx"], n["sy"] = 0.96, 1.04
        if t >= T_TAPEHIT:
            n["tape"] = True
            n["face"] = "frown" if t < T_CRACK0 else n["face"]
            n["sx"], n["sy"] = squash(t, T_TAPEHIT, 0.2, 0.12)
        return n
    if t < T_POP:
        p = eio(seg(t, T_CRACK0, T_CRACK1))
        n["x"] = lerp(790, 694, p) - 4 * seg(t, T_HOLD0, T_HOLD1)
        n["y"] = lerp(NY, 1594, p)
        n["rot"] = lerp(0, -24, p)
        n["face"], n["look"] = "peek", (-1, 0.7)
        n["tape"] = True
        n["hands"] = [(gx + BW / 2 + 6, gb - BH - gs["lid"] - 14)]
        return n
    if t < T_HITN:
        n["x"], n["y"], n["rot"] = 694, 1594, -24
        n["face"], n["look"] = "wow", (-0.6, -1)
        n["tape"] = True
        n["sx"], n["sy"] = squash(t, T_POP, 0.12, -0.15)
        return n
    if t < T_NSTICK:
        p = seg(t, T_HITN, T_NSTICK)
        e = eout(p)
        n["x"] = lerp(694, 560, e) + 110 * math.sin(math.pi * p)
        n["y"] = lerp(1594, 1292, e) - 80 * math.sin(math.pi * p)
        n["rot"] = -24 + 420 * e
        n["scale"] = lerp(1.0, 0.8, e)
        n["face"] = "dizzy"
        n["tape"] = True
        n["layer"] = "tree"
        return n
    n["x"], n["y"], n["rot"], n["scale"] = 560, 1292, 0, 0.8
    n["layer"] = "tree"
    n["tape"] = True
    n["halo"] = True
    n["sx"], n["sy"] = squash(t, T_NSTICK, 0.3, 0.2)
    if t < T_WAKE:
        n["face"] = "dizzy"
        n["stars"] = True
    elif t < T_DONG[0]:
        n["face"], n["look"] = "oops", (-0.6, 1)
    elif t < T_SIGH:
        n["face"], n["look"] = "sad", (0, 1)
        for td in T_DONG:
            if td <= t < td + 0.12:
                n["face"] = "listen"
    else:
        n["face"], n["look"] = "sad", (-0.4, 1)
        n["sx"], n["sy"] = squash(t, T_SIGH, 0.6, 0.1)
    return n


def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    sc = g["scale"]
    o = []
    if sc != 1.0:
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f}) translate({-x:.1f} {-y:.1f})">')
    if g["string"]:
        # ornament hook string from a branch above
        o.append(f'<path d="M{x+10:.1f} {y-GR-150:.1f} Q {x+30:.1f} {y-GR-70:.1f} {x+4:.1f} {y-GR+6:.1f}" fill="none" stroke="#c9a040" stroke-width="6"/>'
                 f'<rect x="{x-16:.1f}" y="{y-GR-14:.1f}" width="32" height="24" rx="5" fill="#c9a040" stroke="{OL}" stroke-width="5"/>')
    hs = [h for h in g["hands"] if h is not None]
    if sc != 1.0:
        hs = [(x + (h[0] - x) / sc, y + (h[1] - y) / sc) for h in hs]
    o.append(arms_only(x, y, GR, hs, INK, 12))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, 0.0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    o.append(hands_only(hs, GFILL, 16))
    if g["string"]:
        # tangled light string across his belly
        cols = ["#ff4a5a", "#ffd23a", "#4ac8ff", "#7be08a"]
        o.append(f'<path d="M{x-130:.1f} {y+30:.1f} Q {x:.1f} {y+110:.1f} {x+130:.1f} {y+20:.1f}" fill="none" stroke="#1e3a22" stroke-width="5"/>')
        for k in range(6):
            q = (k + 0.5) / 6
            bx = (1 - q) ** 2 * (x - 130) + 2 * (1 - q) * q * x + q * q * (x + 130)
            by = (1 - q) ** 2 * (y + 30) + 2 * (1 - q) * q * (y + 110) + q * q * (y + 20)
            on = 0.5 + 0.5 * math.sin(t * 5 + k * 2)
            o.append(f'<circle cx="{bx:.1f}" cy="{by+8:.1f}" r="{16+6*on:.1f}" fill="{cols[k%4]}" opacity="{0.3*on:.2f}"/>'
                     f'<ellipse cx="{bx:.1f}" cy="{by+9:.1f}" rx="7" ry="10" fill="{cols[k%4]}" stroke="{OL}" stroke-width="3"/>')
    if g["fronds"]:
        o.append(front_fronds(x, y, 1.0))
    if g["stars"]:
        o.append(stars_ring(x, y - 120, t, 86))
    if sc != 1.0:
        o.append('</g>')
    return "".join(o)


def tape_on_face(x, y, r, rot, sx, sy):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">'
            f'<rect x="{-r*0.72:.1f}" y="{r*0.0:.1f}" width="{r*0.5:.1f}" height="{r*0.22:.1f}" rx="3" fill="#d8f0ff" opacity="0.75" stroke="#8ab0c8" stroke-width="3" transform="rotate(-24 {-r*0.5:.1f} {r*0.1:.1f})"/></g>')


def draw_nibbo(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    sc = n["scale"]
    o = []
    if sc != 1.0:
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f}) translate({-x:.1f} {-y:.1f})">')
    if n["halo"]:
        # he IS the tree topper now: golden rays behind him
        a0 = t * 25
        rays = "".join(f'<path d="M0 0 L{200*math.cos(math.radians(a0+k*30-6)):.1f} {200*math.sin(math.radians(a0+k*30-6)):.1f} L{200*math.cos(math.radians(a0+k*30+6)):.1f} {200*math.sin(math.radians(a0+k*30+6)):.1f}Z" fill="#fff27a" opacity="0.35"/>' for k in range(12))
        o.append(f'<g transform="translate({x:.1f} {y:.1f})"><circle r="190" fill="url(#halo)"/>{rays}</g>')
    hs = [h for h in n["hands"] if h is not None]
    if sc != 1.0:
        hs = [(x + (h[0] - x) / sc, y + (h[1] - y) / sc) for h in hs]
    o.append(arms_only(x, y, NR, hs, NS, 9))
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["tape"]:
        o.append(tape_on_face(x, y, NR, rot, n["sx"], n["sy"]))
    o.append(hands_only(hs, NB, 13))
    if n["stars"]:
        o.append(stars_ring(x, y - 110, t, 74))
    if sc != 1.0:
        o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (560, 1440, 1.45)), (1.1, (560, 1450, 1.5)), (2.45, (575, 1460, 1.52)),
      (2.85, (700, 1655, 2.45)), (3.6, (700, 1660, 2.45)), (4.0, (720, 1420, 1.55)),
      (4.5, (570, 1460, 1.5)), (5.6, (570, 1460, 1.5)), (6.2, (560, 1470, 1.58)), (8.3, (560, 1470, 1.58)),
      (8.9, (590, 1480, 1.62)), (10.6, (560, 1500, 1.8)), (10.85, (520, 1450, 1.55)), (11.8, (520, 1450, 1.55)),
      (12.4, (560, 1480, 1.65)), (14.3, (540, 1520, 1.86)), (14.9, (560, 1530, 2.0)), (15.95, (560, 1545, 2.12)),
      (16.05, (560, 1500, 1.85)), (16.6, (560, 1430, 1.42)), (18.3, (550, 1420, 1.52)),
      (19.0, (550, 1420, 1.48)), (20.6, (550, 1425, 1.54)), (DUR, (550, 1430, 1.6))]
SHAKES = [(T_GRAB, 6, 0.2), (T_FIST, 4, 0.15), (T_BOING1, 9, 0.3), (T_LAND, 12, 0.3), (T_TAPEHIT, 3, 0.1),
          (T_POP, 16, 0.35), (T_HITG, 14, 0.3), (T_HITN, 12, 0.3), (T_GSTICK, 10, 0.3), (T_NSTICK, 9, 0.3),
          (T_STAR1, 4, 0.15), (T_DONG[0], 7, 0.3), (T_DONG[1], 7, 0.3), (T_DONG[2], 9, 0.35)]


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


def clock_value(t):
    if t >= T_DONG[0]:
        return "12:00", T_DONG[0]
    if t >= T_M59:
        return "11:59", T_M59
    if t >= T_M58:
        return "11:58", T_M58
    return "11:57", T_CNT


def star_pos(t, gl):
    """tree-top star: on the tree, knocked off at T_NSTICK, lands on the glove."""
    if t < T_NSTICK - 0.02:
        return None
    if t < T_STAR1:
        p = seg(t, T_NSTICK - 0.02, T_STAR1)
        ex, ey = gl[0], gl[1] - 66
        x = lerp(STAR[0], ex, p) + 160 * math.sin(math.pi * p)
        y = lerp(STAR[1], ey, p) - 220 * math.sin(math.pi * p)
        return x, y, 540 * p
    return gl[0], gl[1] - 66 + 0 * t, gl[2]


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    gs = gift_state(t)
    g, n = g_state(t, gs), n_state(t, gs)
    gl = glove_state(t)
    L = [room(t)]
    # tree group (rotates when hit); stuck characters go inside it
    wob = tree_wob(t)
    sync = 0.0
    for td in T_DONG:
        sync = max(sync, 1 - seg(t, td, td + 0.35))
    TG = [f'<g transform="translate({TX} {TBASE}) scale({TS}) translate({-TX} {-TBASE})">' + tree_svg(t, t < T_NSTICK - 0.02, sync) + '</g>']
    if g["layer"] == "tree":
        TG.append(draw_grumpo(ctx, g, t))
    if n["layer"] == "tree":
        TG.append(draw_nibbo(ctx, n, t))
    L.append(f'<g transform="rotate({wob:.2f} {TX} {TBASE+70})">{"".join(TG)}</g>')
    # falling ornaments
    for k, (ox, oy, col, t0, dx) in enumerate(((-95, 1470, "#2a8fd8", T_GSTICK, -90), (80, 1360, "#9a5ae0", T_NSTICK, 120))):
        if t >= t0:
            p = seg(t, t0, t0 + 0.55)
            yy = lerp(oy, GROUND - 14, ein(p)) if p < 1 else GROUND - 14 - 30 * abs(math.sin((t - t0 - 0.55) * 9)) * math.exp(-(t - t0 - 0.55) * 5)
            oy = TBASE + (oy - TBASE) * TS
            xx = TX + ox * TS + dx * min(1, (t - t0) / 0.9)
            L.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="16" fill="{col}" stroke="{OL}" stroke-width="4"/><circle cx="{xx-5:.1f}" cy="{yy-5:.1f}" r="5" fill="#ffffff" opacity="0.7"/>')
    # front characters (behind the gift when they hold/peek it)
    xray = seg(t, T_FLON, T_FLON + 0.15) * (1 - seg(t, T_M59 - 0.25, T_M59))
    sil = math.sin(math.pi * seg(t, T_TWITCH, T_TWITCH + 0.25))
    for who, st in (("G", g), ("N", n)):
        if st["layer"] == "front":
            L.append(shadow(st["x"], GROUND, 120 if who == "G" else 100, 1.0))
            L.append(draw_grumpo(ctx, g, t) if who == "G" else draw_nibbo(ctx, n, t))
    # gift
    peel = peel_amount(t) if t < T_PEELEND else 1.0
    tape_gone = t >= T_PEELEND
    L.append(inside_dark(gs))
    L.append(gift_svg(t, gs, xray, sil, peel if t >= T_PEEL[0] else 0.0, tape_gone))
    # glove + spring (between body and lid)
    if gl:
        L.append(spring_path(gs["x"], gs["b"] - BH + 4, gl[0], gl[1] + 50))
        L.append(glove_svg(gl[0], gl[1], gl[2]))
    L.append(lid_svg(t, gs))
    if t < T_POP:
        L.append(tag_svg(gs["x"] + 104, gs["b"] - BH - 10, t))
    if n["flash"]:
        fx, fy, on = n["flash"]
        L.append(flashlight_svg(fx, fy, on))
        L.append(hands_only([(fx + 14, fy + 4)], NB, 13))
    # hands over the gift (grab / lift / peek) — redraw hands on top
    if T_GRAB <= t < T_TAG + 0.3 or T_LIFT0 - 0.4 <= t < T_DOWN1 or T_CRACK0 <= t < T_POP:
        L.append(hands_only([h for h in g["hands"] if h is not None], GFILL, 16))
    if T_GRAB <= t < T_TAG or T_SH0 - 0.5 <= t < T_BOING1 or T_CRACK0 <= t < T_POP:
        L.append(hands_only([h for h in n["hands"] if h is not None], NB, 13))
    if t >= T_PEEL[0] and t < T_PEELEND:
        L.append(hands_only([h for h in g["hands"] if h is not None], GFILL, 16))
    # flying tape strip -> Nibbo's cheek
    if T_PEELEND <= t < T_TAPEHIT:
        p = seg(t, T_PEELEND, T_TAPEHIT)
        tx0, ty0 = gs["x"] - 72, gs["b"] - BH - 20
        tx1, ty1 = n["x"] - NR * 0.5, n["y"] + 10
        xx, yy = lerp(tx0, tx1, p), lerp(ty0, ty1, p) - 120 * math.sin(math.pi * p)
        L.append(f'<rect x="{xx-26:.1f}" y="{yy-10:.1f}" width="52" height="22" rx="3" fill="#d8f0ff" opacity="0.8" stroke="#8ab0c8" stroke-width="3" transform="rotate({p*720:.0f} {xx:.1f} {yy:.1f})"/>')
    # star
    if gl:
        sp = star_pos(t, gl)
        if sp:
            L.append(star_svg(sp[0], sp[1], sp[2], 0.9, 0.8 + 0.2 * math.sin(t * 6)))

    FX = []
    # grab
    FX.append(impact(gs["x"], gs["b"] - BH - 30, seg(t, T_GRAB, T_GRAB + 0.28)))
    FX.append(symbol(330, GY - GR - 50, "!", seg(t, T_GRAB, T_GRAB + 0.5)))
    FX.append(symbol(790, NY - NR - 50, "!", seg(t, T_GRAB + 0.04, T_GRAB + 0.54)))
    FX.append(bolt(400, GY - 30, 712, NY - 30, seg(t, T_GRAB + 0.3, T_TUG0), t))
    # tag reveal
    FX.append(glint(gs["x"] + 150, gs["b"] - BH + 80, seg(t, T_TAG + 0.2, T_TAG + 0.65), 0.9))
    # clock glance
    FX.append(glint(CLOCK[0] - 50, CLOCK[1] - 60, seg(t, T_CLOCK + 0.1, T_CLOCK + 0.5), 0.8))
    # idea + fist bump
    FX.append(glint(400, GY - GR - 70, seg(t, T_IDEA, T_IDEA + 0.5), 1.1))
    FX.append(impact(560, 1520, seg(t, T_FIST, T_FIST + 0.25), "#ffffff"))
    # shake: rattle lines
    if T_SH0 <= t < T_SH1:
        for k, sgn in enumerate((-1, 1)):
            q = (t * 5 + k * 0.5) % 1
            cx_ = gs["x"] + sgn * (BW / 2 + 30 + 20 * q)
            FX.append(f'<path d="M{cx_:.1f} {gs["b"]-110:.1f} q{sgn*12} 14 0 28 q{-sgn*12} 14 0 28" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="{0.8*(1-q):.2f}"/>')
    FX.append(impact(gs["x"], gs["b"] - BH - 40, seg(t, T_BOING1, T_BOING1 + 0.25), "#ffffff"))
    FX.append(symbol(360, GY - GR - 60, "?", seg(t, T_BOING1 + 0.15, T_BOING1 + 0.85), "#ffb020"))
    FX.append(symbol(790, NY - NR - 70, "?", seg(t, T_BOING1 + 0.2, T_BOING1 + 0.9), "#ffb020"))
    # flashlight
    FX.append(glint(760, NY - 70, seg(t, T_FL, T_FL + 0.4), 0.8))
    # twitch + jump
    FX.append(symbol(410, GY - GR - 60, "!", seg(t, T_TWITCH + 0.03, T_TWITCH + 0.6)))
    FX.append(dust(255, GROUND, seg(t, T_LAND, T_LAND + 0.45)))
    if T_LOL <= t < T_M59:
        FX.append(music_note(860, NY - 120, ((t - T_LOL) * 1.6) % 1, "#ffd23c"))
    # knuckles
    for k in range(3):
        FX.append(star_twinkle(470 + k * 16, GY - 10 - k * 14, seg(t, T_KNUCK + 0.1 + k * 0.1, T_KNUCK + 0.3 + k * 0.1)))
    # peel squeaks
    for tp in T_PEEL:
        FX.append(impact(gs["x"] - 72, gs["b"] - BH, seg(t, tp, tp + 0.2), "#ffffff"))
    FX.append(sweat(470, GY - 110, seg(t, T_PEEL[1], T_PEEL[1] + 0.7)))
    FX.append(sweat(850, NY - 80, seg(t, T_PEEL[2], T_PEEL[2] + 0.7)))
    # hold: tension sweat
    FX.append(sweat(330, 1520, seg(t, T_HOLD0 + 0.3, T_HOLD0 + 1.0), 0.8))
    # pop
    FX.append(impact(gs["x"], gs["b"] - BH - 50, seg(t, T_POP, T_POP + 0.3)))
    FX.append(impact(470, 1540, seg(t, T_HITG, T_HITG + 0.3)))
    FX.append(impact(668, 1545, seg(t, T_HITN, T_HITN + 0.3)))
    if T_HITG <= t < T_GSTICK:
        FX.append(speed_lines(g["x"] + 90, g["y"] + 60, -120, 0.8))
    if T_HITN <= t < T_NSTICK:
        FX.append(speed_lines(n["x"] - 60, n["y"] + 80, -70, 0.8))
    FX.append(needles(420, 1470, seg(t, T_GSTICK, T_GSTICK + 0.7), 3, 14))
    FX.append(needles(560, 1292, seg(t, T_NSTICK, T_NSTICK + 0.7), 5, 12))
    if gl:
        FX.append(star_twinkle(gl[0] + 40, gl[1] - 110, seg(t, T_STAR1, T_STAR1 + 0.4)))
        FX.append(star_twinkle(gl[0] - 50, gl[1] - 90, seg(t, T_BOW1 - 0.1, T_BOW1 + 0.35)))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}<clipPath id="winclip"><rect x="128" y="990" width="210" height="340"/></clipPath>'
           f'<clipPath id="giftclip"><rect x="{gs["x"]-BW/2+4:.1f}" y="{gs["b"]-BH+4:.1f}" width="{BW-8}" height="{BH-8}"/></clipPath>'
           f'{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="#1a2a6a" opacity="0.06"/><rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    layers = [hook_title(t + 0.12, "Christmas Eve:", "NO PEEKING!")]
    if t >= T_CNT:
        val, bt = clock_value(t)
        layers.append(counter(t, val, "", bump_t=bt))
    return overlay(svg, *layers)


# ---------------------------------------------------------------- sound
def build_sfx():
    # sneaking in
    for k in range(7):
        sfx(0.02 + k * 0.15, "tiptoe", 0.55, 1.0 + 0.12 * (k % 2))
    sfx(0.05, "sneak", 0.6, 1.0)
    sfx(T_GRAB, "slap", 1.0, 1.0); sfx(T_GRAB + 0.01, "slap", 0.8, 1.3); sfx(T_GRAB + 0.05, "gasp", 0.6, 0.9); sfx(T_GRAB + 0.08, "gasp", 0.5, 1.5)
    sfx(T_GRAB + 0.3, "zap", 0.8, 1.0)
    sfx(T_TUG0, "strain", 0.8, 1.0); sfx(T_TUG0 + 0.05, "strain", 0.6, 1.5)
    for k in range(5):
        sfx(T_TUG0 + 0.07 + k * 0.14, "drag", 0.45, 1.1 + 0.1 * (k % 2))
    sfx(T_TUG0 + 0.2, "jingle", 0.45, 1.2)
    sfx(T_TAG, "flutter", 0.7, 1.3); sfx(T_TAG + 0.3, "shine", 0.8, 1.1)
    sfx(T_READ, "gasp", 0.5, 1.2)
    sfx(T_CLOCK, "tick", 0.8, 1.0); sfx(T_CLOCK + 0.55, "tick", 0.7, 1.0)
    sfx(T_CNT, "pop", 0.6, 1.2)
    sfx(T_SLUMP, "deflate", 0.6, 1.0); sfx(T_SLUMP + 0.05, "deflate", 0.45, 1.5)
    sfx(T_SLUMP + 0.1, "tap", 0.5, 1.0); sfx(T_SLUMP + 0.22, "tap", 0.5, 1.1); sfx(T_SLUMP + 0.34, "tap", 0.5, 1.0)
    sfx(T_IDEA, "ding", 0.8, 1.2); sfx(T_IDEA + 0.05, "sneak", 0.5, 1.2)
    sfx(T_FIST, "clap", 0.8, 1.1)
    # try 1: shake
    sfx(T_LIFT0, "rise", 0.5, 1.1); sfx(T_LIFT1, "strain", 0.5, 0.9)
    sfx(T_SH0, "shaker", 0.9, 1.0); sfx(T_SH0 + 0.4, "shaker", 0.8, 0.9); sfx(T_SH0 + 0.75, "shaker", 0.7, 1.1)
    sfx(T_SH0 + 0.1, "jingle", 0.35, 0.9)
    sfx(T_BOING1, "sproing", 0.9, 1.4); sfx(T_BOING1, "boing", 0.6, 1.0)
    sfx(T_BOING1 + 0.05, "gasp", 0.6, 1.0); sfx(T_BOING1 + 0.08, "gasp", 0.5, 1.6)
    sfx(T_BOING1 + 0.3, "blip", 0.5, 1.2)
    sfx(T_DOWN1, "thud", 0.5, 1.4)
    sfx(T_M58, "tick", 0.9, 0.95); sfx(T_M58 + 0.02, "pop", 0.4, 1.3)
    # try 2: x-ray
    sfx(T_FL, "pop", 0.6, 1.5); sfx(T_FL + 0.05, "shine", 0.5, 1.3)
    sfx(T_FLON, "click", 0.9, 1.0); sfx(T_FLON + 0.03, "power_up", 0.5, 1.4)
    sfx(T_LEAN0, "suspense", 0.6, 1.0); sfx(T_LEAN0 + 0.8, "creak", 0.4, 1.3)
    sfx(T_TWITCH, "sproing", 0.6, 1.8)
    sfx(T_JUMP0, "yelp", 0.9, 0.8); sfx(T_JUMP0 + 0.02, "whoosh", 0.7, 1.2)
    sfx(T_LAND, "thud", 1.0, 0.9); sfx(T_LAND + 0.02, "bonk", 0.5, 0.8)
    sfx(T_LOL, "laugh", 0.8, 1.5)
    sfx(T_M59, "tick", 0.9, 0.9); sfx(T_M59 + 0.02, "pop", 0.4, 1.3)
    # try 3: tape
    sfx(T_KNUCK + 0.1, "crunch", 0.5, 1.6); sfx(T_KNUCK + 0.2, "crunch", 0.45, 1.8); sfx(T_KNUCK + 0.3, "crunch", 0.45, 1.5)
    for tp in T_PEEL:
        sfx(tp, "tape_peel", 1.0, 1.0)
    sfx(T_PEEL[1] - 0.2, "tick", 0.4, 1.1); sfx(T_PEEL[2] - 0.2, "tick", 0.4, 1.1)
    sfx(T_PEELEND, "tape_peel", 0.8, 1.3); sfx(T_PEELEND + 0.02, "whoosh", 0.5, 1.6)
    sfx(T_TAPEHIT, "slap", 0.6, 1.6)
    sfx(T_CRACK0, "creak", 0.8, 0.9)
    sfx(T_HOLD0, "tick", 0.7, 1.0); sfx(T_HOLD0 + 0.45, "tick", 0.7, 1.0); sfx(T_HOLD0 + 0.75, "tick", 0.7, 1.05)
    sfx(T_HOLD0 + 0.6, "suspense", 0.4, 1.4)
    # the punch
    sfx(T_POP, "sproing", 1.2, 1.0); sfx(T_POP, "cork_pop", 0.8, 0.9); sfx(T_POP + 0.02, "whoosh", 0.7, 1.0)
    sfx(T_HITG, "slap", 1.1, 0.8); sfx(T_HITG, "bonk", 0.9, 0.9); sfx(T_HITG + 0.05, "yelp", 0.6, 0.8)
    sfx(T_HITG + 0.06, "fall_whistle", 0.5, 1.3)
    sfx(T_HITN, "slap", 1.0, 1.1); sfx(T_HITN, "boing", 0.8, 1.2); sfx(T_HITN + 0.05, "yelp", 0.6, 1.6)
    sfx(T_GSTICK, "needles", 1.0, 0.9); sfx(T_GSTICK + 0.02, "crash_bush", 0.8, 1.0); sfx(T_GSTICK + 0.05, "jingle", 0.9, 1.0)
    sfx(T_NSTICK, "needles", 0.9, 1.2); sfx(T_NSTICK + 0.03, "jingle", 0.8, 1.3); sfx(T_NSTICK + 0.05, "crash_bush", 0.5, 1.3)
    sfx(T_GSTICK + 0.55, "tink", 0.8, 1.1); sfx(T_GSTICK + 0.75, "tink", 0.5, 1.3)
    sfx(T_NSTICK + 0.55, "tink", 0.8, 0.9); sfx(T_NSTICK + 0.75, "tink", 0.5, 1.1)
    sfx(T_NSTICK + 0.05, "whoosh", 0.5, 1.8)
    sfx(T_STAR1, "tink", 1.0, 1.5); sfx(T_STAR1 + 0.02, "shine", 0.6, 1.2)
    sfx(T_GSTICK + 0.3, "creak", 0.6, 1.0); sfx(T_NSTICK + 0.4, "creak", 0.5, 1.2)
    sfx(17.0, "tweet", 0.35, 1.3)
    # midnight
    for k, td in enumerate(T_DONG):
        sfx(td, "clock_dong", 1.1, 1.0)
        sfx(td + 0.02, "jingle", 0.4, 1.0 + 0.1 * k)
        sfx(td + 0.05, "sproing", 0.35, 1.6)
    sfx(T_BOW0, "sproing", 0.6, 1.3); sfx(T_BOW1 - 0.1, "shine", 0.7, 1.1)
    sfx(T_SIGH, "deflate", 0.8, 0.9); sfx(T_SIGH + 0.05, "deflate", 0.6, 1.5)
    sfx(T_SIGH + 0.3, "creak", 0.7, 0.8)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
