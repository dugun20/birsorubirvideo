"""Grumpo & Nibbo — Episode 48: The Last Puzzle Piece (park picnic table, 60 fps).

Sunny park, front view of a wooden picnic table with a gingham cloth. On it lies a nearly finished
jigsaw puzzle (a sunset over a lake) — ONE hole left, right in the middle of the sun.
'1 thing, 2 people' (who gets to place the LAST piece). Structure M (loop: whoever is about to place it
gets sabotaged by a bigger jolt every round; the changing detail = the jolt grows and the piece count
drops) + counter (PIECES 999/1000 → 990 → 900 → 0 → 999 → 1000 → 0).
Ending: both lose (the piece falls in by itself — neither gets to place it; they wail, their tears flood
the table and the finished puzzle floats away).
  0. Grumpo, eyes closed in ceremony, lowers the last piece. Nibbo slams the table: pieces pop, the last
     piece flips into Nibbo's hands (990).
  1. Nibbo, tongue out, lowers it. Grumpo belly-flops onto the table: more pieces fly (900), the piece
     lands on Grumpo's head, he grabs it and hops back.
  2. Grumpo lowers it again, eyes locked on Nibbo. Nibbo inflates and BLOWS: the whole puzzle flies
     into the sky (0), the last piece is blown away.
  3. The pieces swirl, then rain back down and click into place one by one (0 → 999).
  4. The last piece floats down like a leaf; both chase it with cupped hands, their hands slap together,
     the piece slips between and drops into the hole by itself: CLICK 1000/1000.
  5. Frozen… lips tremble… tear fountains. The puddle floats the puzzle apart (→ 0). They look down,
     then wail even harder.
Hook: "Who places the" / "LAST PIECE?".
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, sky, cloud, hills, ground_strip, tree, tufts
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 17.2
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
GSHADE = "#6a41ba"
NB, NS = "#ffd23c", "#3d2a12"

GROUND = 1790
GHOME = (300.0, 1202.0)
NHOME = (785.0, 1210.0)
# table (world)
TB_Y, TB_X0, TB_X1 = 1296, 130, 950          # back edge
TF_Y, TF_X0, TF_X1 = 1526, 76, 1004          # front edge
# puzzle
SQ = 0.5                                     # perspective squash of the table plane
PS = 1.2                                     # puzzle scale in the world
PZX, PZY = 540.0, 1412.0
CELL, COLS, ROWS = 80, 6, 4
HOLE = 1 * COLS + 3                          # (i=3, j=1) — the sun piece

# ---------------------------------------------------------------- times
T_SLAM1 = 1.25
T_CATCH1 = 2.0
T_NPLACE0, T_NPLACE1 = 2.35, 3.55
T_CROUCH, T_JUMP, T_FLOP = 3.0, 3.3, 3.8
T_HEAD = 4.45
T_GRAB = 4.62
T_HOP0, T_HOP1 = 4.85, 5.3
T_GPLACE0, T_GPLACE1 = 5.4, 6.5
T_IDEA = 5.55
T_INHALE0, T_INHALE1 = 5.7, 6.45
T_GSEE = 6.2
T_BLOW = 6.55
T_BLOW1 = 7.5
T_RAIN0, T_RAINDT, T_FALL = 8.3, 0.095, 0.42
T_LEAF0, T_CLICK = 10.85, 12.95
T_HANDSLAP = 12.5
T_TREM = 13.65
T_CRY = 14.05
T_PUD0, T_PUD1 = 14.15, 15.6
T_FLOAT = 14.9
T_LOOK = 15.55
T_WAIL = 16.1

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


def eback(p, s=1.7):
    p -= 1
    return p * p * ((s + 1) * p + s) + 1


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def arc(p, a, b, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - h * 4 * p * (1 - p)


def wob(t, t0, d, amp, freq=30):
    k = t - t0
    if 0 <= k < d:
        return amp * math.sin(k * freq) * (1 - k / d)
    return 0.0


def kf(t, keys, ease=eio):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = ease(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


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


# ---------------------------------------------------------------- puzzle geometry
_r = random.Random(7)
HS = {(i, j): _r.choice((1, -1)) for i in range(COLS) for j in range(ROWS - 1)}
VS = {(i, j): _r.choice((1, -1)) for i in range(COLS - 1) for j in range(ROWS)}


def cell_ij(k):
    return k % COLS, k // COLS


def cell_local(k):
    i, j = cell_ij(k)
    return -240 + CELL * i + CELL / 2, -160 + CELL * j + CELL / 2


def cell_world(k):
    lx, ly = cell_local(k)
    return PZX + lx * PS, PZY + ly * SQ * PS


def _edge(ax, ay, bx, by, mode, r=13):
    if mode == 0:
        return f" L{bx} {by}"
    mx, my = (ax + bx) / 2, (ay + by) / 2
    dx, dy = (bx - ax) / CELL, (by - ay) / CELL
    sw = 1 if mode > 0 else 0
    return f" L{mx-dx*r:.0f} {my-dy*r:.0f} A{r} {r} 0 0 {sw} {mx+dx*r:.0f} {my+dy*r:.0f} L{bx} {by}"


def piece_path(k):
    i, j = cell_ij(k)
    x0, y0 = -240 + CELL * i, -160 + CELL * j
    x1, y1 = x0 + CELL, y0 + CELL
    top = 0 if j == 0 else -HS[(i, j - 1)]
    right = 0 if i == COLS - 1 else VS[(i, j)]
    bot = 0 if j == ROWS - 1 else HS[(i, j)]
    left = 0 if i == 0 else -VS[(i - 1, j)]
    return (f"M{x0} {y0}" + _edge(x0, y0, x1, y0, top) + _edge(x1, y0, x1, y1, right)
            + _edge(x1, y1, x0, y1, bot) + _edge(x0, y1, x0, y0, left) + "Z")


PATHS = [piece_path(k) for k in range(COLS * ROWS)]
SUNX, SUNY = cell_local(HOLE)

PIC = (
    '<g id="pic">'
    '<rect x="-260" y="-180" width="520" height="360" fill="url(#psky)"/>'
    f'<circle cx="{SUNX}" cy="{SUNY}" r="112" fill="#fff2a8" opacity="0.35"/>'
    f'<circle cx="{SUNX}" cy="{SUNY}" r="86" fill="#ffe9a0" opacity="0.55"/>'
    f'<circle cx="{SUNX}" cy="{SUNY}" r="66" fill="#fff6c0"/><circle cx="{SUNX}" cy="{SUNY}" r="54" fill="#ffd84a"/>'
    f'<circle cx="{SUNX-18}" cy="{SUNY-18}" r="16" fill="#fff6c0" opacity="0.8"/>'
    '<path d="M-150 -110 q10 -10 20 0 q10 -10 20 0 M-90 -128 q8 -8 16 0 q8 -8 16 0 M150 -120 q9 -9 18 0 q9 -9 18 0" fill="none" stroke="#7a3a5a" stroke-width="5" stroke-linecap="round"/>'
    '<path d="M-260 70 L-190 -10 L-130 40 L-60 -30 L10 50 L90 -6 L160 46 L210 0 L260 40 V180 H-260Z" fill="#8a5ab8"/>'
    '<path d="M-190 -10 L-170 12 L-200 14Z M-60 -30 L-36 0 L-76 -6Z M90 -6 L110 16 L74 18Z" fill="#cbb2ea"/>'
    '<path d="M-260 82 L-200 40 L-120 78 L-30 30 L60 74 L150 36 L260 80 V180 H-260Z" fill="#5d3f9a"/>'
    '<rect x="-260" y="86" width="520" height="100" fill="#3f86d6"/>'
    '<rect x="-260" y="86" width="520" height="12" fill="#7cc0f0"/>'
    f'<path d="M{SUNX-46} 106 h92 M{SUNX-34} 124 h68 M{SUNX-24} 142 h48 M{SUNX-14} 158 h28" stroke="#ffd36a" stroke-width="8" stroke-linecap="round"/>'
    '<path d="M-260 160 Q -180 112 -90 150 Q -40 172 0 182 H-260Z" fill="#4aa857"/>'
    '<path d="M-235 148 l6 -20 l5 18 M-200 140 l6 -24 l6 22" fill="none" stroke="#2f7a3a" stroke-width="5" stroke-linecap="round"/>'
    '<path d="M150 150 l34 -10 l10 14 l-44 6z" fill="#ffffff"/><path d="M168 140 v-34 l18 30z" fill="#ffffff" stroke="#c97a3a" stroke-width="2"/>'
    '</g>'
)

EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.65" stop-color="#1a1028" stop-opacity="0"/><stop offset="1" stop-color="#1a1028" stop-opacity="0.26"/></radialGradient>'
    '<linearGradient id="psky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff7a6a"/><stop offset="0.45" stop-color="#ffa36a"/><stop offset="0.8" stop-color="#ffd48a"/></linearGradient>'
    '<pattern id="ging" width="72" height="30" patternUnits="userSpaceOnUse"><rect width="72" height="30" fill="#ffffff"/>'
    '<rect width="36" height="30" fill="#e8424a" opacity="0.45"/><rect width="72" height="15" fill="#e8424a" opacity="0.45"/></pattern>'
    '<pattern id="gingv" width="72" height="72" patternUnits="userSpaceOnUse"><rect width="72" height="72" fill="#f2f2f2"/>'
    '<rect width="36" height="72" fill="#d23a42" opacity="0.45"/><rect width="72" height="36" fill="#d23a42" opacity="0.45"/></pattern>'
    '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98a52"/><stop offset="1" stop-color="#a86a3a"/></linearGradient>'
    '<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9adcff" stop-opacity="0.85"/><stop offset="1" stop-color="#4aa8e8" stop-opacity="0.85"/></linearGradient>'
    f'<clipPath id="clothclip"><path d="M{TB_X0+36} {TB_Y+6} H{TB_X1-36} L{TF_X1-40} {TF_Y-6} H{TF_X0+40}Z"/></clipPath>'
    + "".join(f'<clipPath id="pc{k}"><path d="{PATHS[k]}"/></clipPath>' for k in range(COLS * ROWS))
)

# ---------------------------------------------------------------- piece schedule
A = [0, 17, 4, 20, 14]
B = [1, 6, 11, 13, 22, 16, 3, 18]
C = [k for k in range(COLS * ROWS) if k not in A and k not in B and k != HOLE]
NONHOLE = [k for k in range(COLS * ROWS) if k != HOLE]
RAIN_ORDER = sorted(NONHOLE, key=lambda k: (cell_ij(k)[1], cell_ij(k)[0]))
T_LAND = {k: T_RAIN0 + n * T_RAINDT + T_FALL for n, k in enumerate(RAIN_ORDER)}
_pr = random.Random(11)
POP = {}
for k in A + B:
    t0 = (T_SLAM1 if k in A else T_FLOP) + _pr.uniform(0, 0.06)
    lx, _ = cell_local(k)
    POP[k] = (t0, (lx * 1.6 + _pr.uniform(-160, 160), _pr.uniform(-1250, -950)), _pr.uniform(-720, 720))
C_ORDER = sorted(C, key=lambda k: -cell_local(k)[0])
BLOWT = {k: T_BLOW + 0.03 + 0.035 * n for n, k in enumerate(C_ORDER)}
JOINT = {k: T_BLOW + 0.15 + 0.05 * n for n, k in enumerate(A + B)}
PHASE = {k: 2 * math.pi * n / len(NONHOLE) for n, k in enumerate(NONHOLE)}
SWX, SWY = 540.0, 930.0
FLOATD = {}
for k in range(COLS * ROWS):
    lx, ly = cell_local(k)
    d = math.hypot(lx, ly * 1.3) + 1e-6
    FLOATD[k] = (lx / d + _pr.uniform(-0.3, 0.3), ly / d + _pr.uniform(-0.3, 0.3), _pr.uniform(0.75, 1.35), _pr.choice((-1, 1)))


def orbit(k, t):
    a = PHASE[k] + 3.1 * (t - T_BLOW)
    rx = 280 + 30 * math.sin(k * 1.7)
    sy0 = SWY + 90 * seg(t, 8.6, 10.4)
    return SWX + rx * math.cos(a), sy0 + 85 * math.sin(a) + 18 * math.sin(t * 5 + k), 0.85 + 0.15 * math.sin(a)


def float_off(k, t):
    """drift in local (unsquashed) units while the puddle floats the puzzle away."""
    if t < T_FLOAT:
        return 0.0, 0.0, 0.0, 1.0
    s = t - T_FLOAT
    ux, uy, sp, sg = FLOATD[k]
    d = 70 * sp * s ** 1.5
    lx, ly = cell_local(k)
    dx, dy = ux * d, uy * d
    nx, ny = lx + dx, ly + dy
    out = max(abs(nx) - 420, abs(ny) - 300, 0)
    op = 1 - cl(out / 60)
    return dx, dy + 5 * math.sin(t * 6 + k), sg * 30 * s, op


def floated_count(t):
    if t < T_FLOAT:
        return COLS * ROWS
    return sum(1 for k in range(COLS * ROWS) if math.hypot(*float_off(k, t)[:2]) < 46)


# ---------------------------------------------------------------- hole piece (the sun piece)
def leaf_pos(t):
    keys = [(T_LEAF0, (575, 985)), (11.4, (468, 1015)), (11.95, (690, 1090)), (12.45, (560, 1185)), (T_CLICK, cell_world(HOLE))]
    pts = [k[1] for k in keys]
    ts = [k[0] for k in keys]
    if t <= ts[0]:
        return pts[0], 0
    for n in range(len(ts) - 1):
        if t <= ts[n + 1]:
            p = seg(t, ts[n], ts[n + 1])
            p0 = pts[max(0, n - 1)]
            p1, p2 = pts[n], pts[n + 1]
            p3 = pts[min(len(pts) - 1, n + 2)]
            # catmull-rom
            def cr(a, b, c, d):
                return 0.5 * ((2 * b) + (-a + c) * p + (2 * a - 5 * b + 4 * c - d) * p * p + (-a + 3 * b - 3 * c + d) * p ** 3)
            x = cr(p0[0], p1[0], p2[0], p3[0])
            y = cr(p0[1], p1[1], p2[1], p3[1])
            return (x, y), n
    return pts[-1], len(ts) - 1


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = GFILL
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    eyes = (f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
            f'<circle cx="{-34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/>')
    brows_angry = f'<path d="M-76 -36 L -20 -6 M76 -36 L 20 -6" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
    if kind == "proud":
        o.append(cover + f'<path d="M-56 20 q18 -16 36 0 M20 20 q18 -16 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -40 Q -44 -54 -16 -40 M72 -40 Q 44 -54 16 -40" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 64 q30 22 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 + brows_angry +
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "dizzy":
        o.append(cover)
        for cx in (-38, 38):
            o.append(f'<g transform="translate({cx} 16) rotate({t*400:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a7 7 0 1 1 -14 0 a11 11 0 1 1 22 0 a15 15 0 1 1 -30 0" fill="none" stroke="{ink}" stroke-width="5" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-30 74 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "awe":
        o.append(f'<ellipse cx="-38" cy="16" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*8:.1f}" cy="{18+ly*10:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{18+ly*10:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M-72 -44 Q -40 -64 -10 -46 M10 -46 Q 40 -64 72 -44" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="78" rx="18" ry="24" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif kind == "tremble":
        w = math.sin(t * 60)
        o.append(f'<ellipse cx="-38" cy="16" rx="19" ry="21" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="19" ry="21" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*8:.1f}" cy="{22+ly*6:.1f}" r="11" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{22+ly*6:.1f}" r="11" fill="{ink}"/>'
                 f'<circle cx="{-40+lx*8:.1f}" cy="{17+ly*6:.1f}" r="4" fill="#fff"/><circle cx="{32+lx*8:.1f}" cy="{17+ly*6:.1f}" r="4" fill="#fff"/>'
                 f'<path d="M-36 36 q-14 2 -18 -8 M36 36 q14 2 18 -8" fill="none" stroke="#8fd4ff" stroke-width="7" stroke-linecap="round"/>'
                 f'<path d="M-70 -12 Q -44 -30 -16 -26 M70 -12 Q 44 -30 16 -26" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-32 {80+2*w:.1f} q8 {-8-4*w:.1f} 16 0 t16 0 t16 0 t16 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "cry":
        w = math.sin(t * 22)
        o.append(cover + f'<path d="M-60 6 l22 12 l22 -12 M16 6 l22 12 l22 -12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-72 -14 Q -44 -34 -16 -28 M72 -14 Q 44 -34 16 -28" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-46 {50-3*w:.1f} Q 0 {36-3*w:.1f} 46 {50-3*w:.1f} Q 40 {112+4*w:.1f} 0 {112+4*w:.1f} Q -40 {112+4*w:.1f} -46 {50-3*w:.1f}Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-20 {98+4*w:.1f} q20 -14 40 0 q-6 9 -20 9 q-14 0 -20 -9z" fill="#ff7a8a"/>'
                 f'<path d="M-30 54 h60" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    big_eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7.5" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7.5" ry="10" fill="{d}"/>'
                f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="3" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="3" fill="#fff"/>'
                f'<circle cx="{-16+lx*4:.1f}" cy="{-1+ly*3:.1f}" r="1.5" fill="#fff"/><circle cx="{12+lx*4:.1f}" cy="{-1+ly*3:.1f}" r="1.5" fill="#fff"/>')
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    squeezed = f'<path d="M-22 -9 l9 5 l-9 5 M22 -9 l-9 5 l9 5" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "tongue":
        o.append(big_eyes + cheeks + f'<path d="M-10 12 q10 6 20 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M4 13 Q 6 26 14 25 Q 19 22 13 12Z" fill="#ff7a8a" stroke="{d}" stroke-width="2.5"/>')
    elif kind == "jaw":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="24" rx="9" ry="17" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "awe":
        o.append(big_eyes + cheeks + f'<ellipse cx="0" cy="17" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "joy":
        o.append(cheeks + closed + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "strain":
        o.append(cheeks + squeezed + det_b + f'<rect x="-11" y="10" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>')
    elif kind == "puff":
        o.append(squeezed + f'<path d="M-24 -20 l12 -3 M24 -20 l-12 -3" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-5 16 h10" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<ellipse cx="-26" cy="10" rx="10" ry="6" fill="#ff7fa0" opacity="0.75"/><ellipse cx="26" cy="10" rx="10" ry="6" fill="#ff7fa0" opacity="0.75"/>')
    elif kind == "blow":
        o.append(squeezed + det_b + cheeks + f'<ellipse cx="-8" cy="15" rx="6" ry="7" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "tremble":
        w = math.sin(t * 60)
        o.append(big_eyes + cheeks + f'<path d="M-24 -16 l12 -5 M24 -16 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-10 {17+w:.1f} q5 {-4-2*w:.1f} 10 0 t10 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-20 4 q-4 6 -2 10" fill="none" stroke="#8fd4ff" stroke-width="3" stroke-linecap="round"/>')
    elif kind == "cry":
        w = math.sin(t * 24 + 1)
        o.append(cheeks + squeezed + f'<path d="M-24 -18 l12 -6 M24 -18 l-12 -6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-15 {9-w:.1f} Q 0 {5-w:.1f} 15 {9-w:.1f} Q 14 {32+2*w:.1f} 0 {32+2*w:.1f} Q -14 {32+2*w:.1f} -15 {9-w:.1f}Z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 f'<path d="M-7 {27+2*w:.1f} q7 -5 14 0" fill="#ff7a8a"/>')
    o.append('</g>')
    return "".join(o)


def pouches(x, y, R, rot, sx, sy, a, fill, shade, st, sw):
    if a <= 0.01:
        return ""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">']
    for side in (-1, 1):
        cx = side * R * (0.62 + 0.12 * a)
        cy = R * 0.30
        rx = R * (0.30 + 0.22 * a)
        ry = R * (0.27 + 0.17 * a)
        o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>'
                 f'<ellipse cx="{cx + side*rx*0.25:.1f}" cy="{cy + ry*0.35:.1f}" rx="{rx*0.6:.1f}" ry="{ry*0.45:.1f}" fill="{shade}" opacity="0.6"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def dust(x, y, p, s=1.0, col="#efe6da", st="#b8a894"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(20 + 24*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def shockwave(x, y, p, rx=300, ry=60):
    if p <= 0 or p >= 1:
        return ""
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx*eout(p):.1f}" ry="{ry*eout(p):.1f}" fill="none" stroke="#ffffff" stroke-width="{10*(1-p)+2:.1f}" opacity="{1-p:.2f}"/>')


def tear_stream(ex, ey, side, t, t0, vx=260.0, vy=300.0, land_y=1400.0, g=2000.0):
    """cartoon tear fountain from eye (ex,ey) to the table; side -1 = to the left."""
    grow = cl((t - t0) / 0.25)
    if grow <= 0:
        return ""
    # landing time
    c = ey - land_y
    tau = (vy + math.sqrt(vy * vy - 2 * g * c)) / g
    tau *= grow
    pts = []
    for n in range(15):
        s = tau * n / 14
        pts.append((ex + side * vx * s, ey - vy * s + 0.5 * g * s * s))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    o = [f'<path d="{d}" fill="none" stroke="#2a6aa8" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<path d="{d}" fill="none" stroke="#8fd8ff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<path d="{d}" fill="none" stroke="#e6f8ff" stroke-width="4" stroke-linecap="round" stroke-dasharray="14 22" stroke-dashoffset="{-t*260:.0f}"/>']
    if grow >= 1:
        lx, ly = pts[-1]
        for k in range(3):
            q = (t * 3 + k / 3) % 1
            o.append(f'<circle cx="{lx + side*(10 + 40*q)*(1 if k % 2 else -0.6):.1f}" cy="{ly - 40*q + 60*q*q:.1f}" r="{7*(1-q)+2:.1f}" fill="#8fd8ff" stroke="#2a6aa8" stroke-width="2.5"/>')
    return "".join(o)


def wind_lines(t, x0, y0):
    if not (T_BLOW <= t < T_BLOW1):
        return ""
    p = seg(t, T_BLOW, T_BLOW1)
    op = min(1, p * 8) * (1 - seg(t, T_BLOW1 - 0.25, T_BLOW1))
    o = []
    for k in range(7):
        q = ((t - T_BLOW) * 2.4 + k / 7) % 1
        yy = y0 + (k - 3) * 38
        xs = x0 - 40 - q * 700
        L = 160 + 60 * (k % 3)
        o.append(f'<path d="M{xs:.1f} {yy + 30*math.sin(q*6+k):.1f} q{-L/2:.1f} {-30 - 10*(k%2):.1f} {-L:.1f} 0" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="{op*(1-q)*0.9:.2f}"/>')
    # curly gust
    o.append(f'<path d="M{x0-30:.1f} {y0:.1f} Q {x0-200:.1f} {y0-90:.1f} {x0-380:.1f} {y0-20:.1f} q-60 30 -30 70 q30 30 60 -10" fill="none" stroke="#e8f6ff" stroke-width="8" stroke-linecap="round" opacity="{op*0.7:.2f}"/>')
    return "".join(o)


def stars_ring(x, y, t, r=70):
    o = []
    for k in range(3):
        a = t * 6 + k * 2.1
        o.append(star_twinkle(x + r * math.cos(a), y + 16 * math.sin(a), 0.5))
    return "".join(o)


# ---------------------------------------------------------------- world
def park():
    o = [sky(-400, 1500)]
    o.append(f'<circle cx="930" cy="900" r="150" fill="url(#sunglow)"/><circle cx="930" cy="900" r="54" fill="#fff6c8"/>')
    o.append(cloud(170, 880, 0.9) + cloud(700, 760, 0.7) + cloud(-120, 1010, 0.6))
    o.append(hills(-400, 1500, GROUND))
    o.append(tree(-20, GROUND - 120, 3.2))
    o.append(tree(1120, GROUND - 110, 3.0))
    o.append(ground_strip(-400, 1500, GROUND))
    o.append(tufts([60, 210, 470, 640, 860, 1010], GROUND))
    return "".join(o)


def jolt(t):
    return -(wob(t, T_SLAM1, 0.5, 16, 40) + wob(t, T_FLOP, 0.7, 26, 36))


def table_top(t):
    j = jolt(t)
    o = [f'<g transform="translate(0 {j:.1f})">']
    o.append(f'<path d="M{TB_X0} {TB_Y} H{TB_X1} L{TF_X1} {TF_Y} H{TF_X0}Z" fill="url(#wood)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    for k in range(1, 5):
        yb = TB_Y + (TF_Y - TB_Y) * k / 5
        xa = lerp(TB_X0, TF_X0, k / 5)
        xb = lerp(TB_X1, TF_X1, k / 5)
        o.append(f'<path d="M{xa:.0f} {yb:.0f} H{xb:.0f}" stroke="#9a5e30" stroke-width="3" opacity="0.6"/>')
    # cloth (gingham)
    o.append(f'<path d="M{TB_X0+36} {TB_Y+6} H{TB_X1-36} L{TF_X1-40} {TF_Y-6} H{TF_X0+40}Z" fill="url(#ging)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def table_front(t):
    j = jolt(t)
    o = []
    # legs (A-frame) + bench
    for x, s in ((230, -1), (850, 1)):
        o.append(f'<path d="M{x-14} {TF_Y+20} L{x + s*90 - 18} {GROUND} h36 L{x+14} {TF_Y+20}Z" fill="#9a5e30" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
        o.append(f'<path d="M{x-14} {TF_Y+20} L{x - s*70 - 18} {GROUND} h36 L{x+14} {TF_Y+20}Z" fill="#b5743e" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(shadow(540, GROUND - 4, 520, 1.0))
    o.append(f'<g transform="translate(0 {j:.1f})">')
    o.append(f'<rect x="{TF_X0}" y="{TF_Y}" width="{TF_X1-TF_X0}" height="30" rx="6" fill="#a86a3a" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M{TF_X0+10} {TF_Y+9} H{TF_X1-10}" stroke="#d09a62" stroke-width="5" stroke-linecap="round"/>')
    # cloth flap hanging over the front (scalloped)
    x0, x1, y0, y1 = TF_X0 + 40, TF_X1 - 40, TF_Y - 6, TF_Y + 62
    d = f"M{x0} {y0} H{x1} V{y1}"
    n = 12
    for k in range(n):
        xa = x1 - (x1 - x0) * (k + 0.5) / n
        xb = x1 - (x1 - x0) * (k + 1) / n
        d += f" Q{xa:.0f} {y1+16} {xb:.0f} {y1}"
    d += "Z"
    o.append(f'<path d="{d}" fill="url(#gingv)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append('</g>')
    # bench in front
    o.append(f'<rect x="60" y="1650" width="960" height="34" rx="8" fill="#b5743e" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M72 1660 H1008" stroke="#d9a06a" stroke-width="5" stroke-linecap="round"/>'
             f'<rect x="140" y="1684" width="30" height="{GROUND-1684}" fill="#9a5e30" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="910" y="1684" width="30" height="{GROUND-1684}" fill="#9a5e30" stroke="{OL}" stroke-width="6"/>')
    return "".join(o)


def puddle(t):
    if t < T_PUD0:
        return ""
    p = eout(seg(t, T_PUD0, T_PUD1))
    j = jolt(t)
    rx, ry = 60 + 440 * p, 14 + 100 * p
    rip = []
    for k in range(3):
        q = (t * 0.8 + k / 3) % 1
        rip.append(f'<ellipse cx="{PZX + (k-1)*120:.0f}" cy="{PZY + 10:.0f}" rx="{30 + 120*q:.0f}" ry="{8 + 26*q:.0f}" fill="none" stroke="#ffffff" stroke-width="4" opacity="{(1-q)*0.6*p:.2f}"/>')
    o = (f'<g transform="translate(0 {j:.1f})" clip-path="url(#clothclip)">'
         f'<ellipse cx="{PZX}" cy="{PZY}" rx="{rx:.1f}" ry="{ry:.1f}" fill="url(#water)" stroke="#2a78c0" stroke-width="5"/>'
         + "".join(rip) + '</g>')
    # drips over the front edge
    if p > 0.6:
        q = seg(t, T_PUD0 + 0.9, T_PUD0 + 1.6)
        for k, x in enumerate((300, 520, 760)):
            L = 30 + 70 * q + 10 * math.sin(t * 7 + k)
            o += f'<path d="M{x-10} {TF_Y-4} h20 v{L:.0f} q-10 18 -20 0z" fill="#8fd8ff" stroke="#2a78c0" stroke-width="4" opacity="{min(1, (p-0.6)*3):.2f}"/>'
    return o


# ---------------------------------------------------------------- pieces
def piece_local(k, dx=0.0, dy=0.0, rot=0.0, op=1.0, thick=7):
    lx, ly = cell_local(k)
    return (f'<g transform="translate({dx:.1f} {dy:.1f}) rotate({rot:.1f} {lx:.0f} {ly:.0f})" opacity="{op:.2f}">'
            f'<path d="{PATHS[k]}" transform="translate(0 {thick})" fill="#b89a6a" stroke="{OL}" stroke-width="5"/>'
            f'<use xlink:href="#pic" clip-path="url(#pc{k})"/>'
            f'<path d="{PATHS[k]}" fill="none" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/></g>')


def piece_air(k, x, y, rot=0.0, s=1.0, sy=1.0, op=1.0):
    lx, ly = cell_local(k)
    th = ""
    if sy < 0.9:
        th = f'<path d="{PATHS[k]}" transform="translate(0 7)" fill="#b89a6a" stroke="{OL}" stroke-width="5"/>'
    s *= PS
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f} {s*sy:.3f}) translate({-lx:.0f} {-ly:.0f})" opacity="{op:.2f}">'
            + th +
            f'<use xlink:href="#pic" clip-path="url(#pc{k})"/>'
            f'<path d="{PATHS[k]}" fill="none" stroke="{OL}" stroke-width="{5/s:.1f}" stroke-linejoin="round"/></g>')


def in_place(k, t):
    """True if the piece lies in its cell on the table (not in the air) at time t."""
    if k == HOLE:
        return t >= T_CLICK
    if k in POP:
        return t < POP[k][0] or t >= T_LAND[k]
    return t < BLOWT[k] or t >= T_LAND[k]


def puzzle_layer(t):
    j = jolt(t)
    o = [f'<g transform="translate({PZX} {PZY + j:.1f}) scale({PS} {SQ*PS})">']
    # subtle shadow under the puzzle area
    if t < T_BLOW + 0.3 or t >= T_RAIN0:
        o.append('<rect x="-246" y="-150" width="492" height="322" rx="6" fill="#1a1028" opacity="0.18"/>')
    hole_ring = t < T_CLICK
    for k in range(COLS * ROWS):
        if not in_place(k, t):
            continue
        dx, dy, rot, op = 0.0, 0.0, 0.0, 1.0
        # land bounce
        if k != HOLE and T_LAND[k] <= t < T_LAND[k] + 0.18:
            dy = -18 * math.sin(math.pi * (t - T_LAND[k]) / 0.18)
        if k == HOLE and T_CLICK <= t < T_CLICK + 0.2:
            dy = -16 * math.sin(math.pi * (t - T_CLICK) / 0.2)
        if t >= T_FLOAT:
            dx, dy, rot, op = float_off(k, t)
        if op <= 0.01:
            continue
        o.append(piece_local(k, dx, dy, rot, op))
    if hole_ring and in_place(HOLE - 1, t) and in_place(HOLE + 1, t):
        # inner shadow of the empty slot
        o.append(f'<path d="{PATHS[HOLE]}" fill="#1a1028" opacity="0.3"/>'
                 f'<path d="{PATHS[HOLE]}" fill="none" stroke="#1a1028" stroke-width="10" opacity="0.45"/>')
    o.append('</g>')
    return "".join(o)


def air_pieces(t, g, n):
    o = []
    for k in NONHOLE:
        if in_place(k, t):
            continue
        cw = cell_world(k)
        # phase 1: popped off the table (A/B) -> fall out of frame
        if k in POP and t < JOINT[k]:
            t0, (vx, vy), w = POP[k]
            s = t - t0
            x = cw[0] + vx * s
            y = cw[1] + vy * s + 0.5 * 2600 * s * s
            if y > 2100:
                continue
            sy = lerp(SQ, 1.0, cl(s / 0.15))
            o.append(piece_air(k, x, y, w * s, 0.95, sy))
            continue
        if t >= T_LAND[k] - T_FALL:
            # rain down into the cell
            tf = T_LAND[k] - T_FALL
            ox, oy, os_ = orbit(k, tf)
            p = seg(t, tf, T_LAND[k])
            x = lerp(ox, cw[0], eout(p) if p < 1 else 1)
            y = lerp(oy, cw[1], ein(p))
            rot0 = (tf * 220 + k * 40) % 360
            rot = rot0 * (1 - eio(cl(p * 1.25)))
            sy = lerp(1.0, SQ, eio(seg(p, 0.7, 1.0)))
            o.append(piece_air(k, x, y, rot, lerp(os_, 1.0, p), sy))
            continue
        ox, oy, os_ = orbit(k, t)
        rot = (t * 220 + k * 40) % 360
        if k in C:
            t0 = BLOWT[k]
            p = seg(t, t0, t0 + 0.85)
            if p < 1:
                q = eio(p)
                c1 = (cw[0] - 260, cw[1] - 260)
                x = (1 - q) ** 2 * cw[0] + 2 * (1 - q) * q * c1[0] + q * q * ox
                y = (1 - q) ** 2 * cw[1] + 2 * (1 - q) * q * c1[1] + q * q * oy
                sy = lerp(SQ, 1.0, cl(p * 5))
                o.append(piece_air(k, x, y, rot * p, lerp(1.0, os_, p), sy))
                continue
        else:
            t0 = JOINT[k]
            p = seg(t, t0, t0 + 0.9)
            if p < 1:
                q = eout(p)
                st = (cw[0] * 0.6 + 60, 2050)
                x, y = lerp(st[0], ox, q), lerp(st[1], oy, q)
                o.append(piece_air(k, x, y, rot, os_, 1.0))
                continue
        o.append(piece_air(k, ox, oy, rot, os_, 1.0))
    return "".join(o)


def hole_piece(t, g, n):
    """the sun piece when it is not in place (held, flying, floating)."""
    if t >= T_CLICK:
        return ""
    hw = cell_world(HOLE)
    if t < T_SLAM1:
        hp = g["hands"][1]
        p = seg(t, 0.75, T_SLAM1)
        return piece_air(HOLE, hp[0] + 2, hp[1] + 30, -4, 0.85, lerp(1.0, 0.62, eio(p)))
    if t < T_CATCH1:
        p = seg(t, T_SLAM1, T_CATCH1)
        x, y = arc(p, (hw[0] + 2, hw[1] - 30), (NHOME[0] - 30, 1300), 320)
        return piece_air(HOLE, x, y, 720 * eout(p), 0.85, lerp(0.62, 1.0, cl(p * 4)))
    if t < T_FLOP:
        hp = n["hands"]
        x = (hp[0][0] + hp[1][0]) / 2
        y = (hp[0][1] + hp[1][1]) / 2 + 8
        p = seg(t, T_NPLACE1 - 0.4, T_NPLACE1)
        return piece_air(HOLE, x, y, 0, 0.85, lerp(1.0, 0.62, eio(p)))
    if t < T_HEAD:
        p = seg(t, T_FLOP, T_HEAD)
        st = (hw[0] + 10, hw[1] - 34)
        x, y = arc(p, st, (g["x"] + 6, g["y"] - GR * g["sy"] - 6), 330)
        return piece_air(HOLE, x, y, -540 * eout(p), 0.85, lerp(0.62, 1.0, cl(p * 4)) if p < 0.85 else lerp(1.0, 0.5, (p - 0.85) / 0.15))
    if t < T_GRAB:
        return piece_air(HOLE, g["x"] + 6, g["y"] - GR * g["sy"] - 6 + wob(t, T_HEAD, 0.2, 5), 0, 0.85, 0.5)
    if t < T_BLOW:
        hp = g["hands"][1]
        p = seg(t, T_GPLACE1 - 0.45, T_GPLACE1)
        return piece_air(HOLE, hp[0] + 2, hp[1] + 30, -4 + 6 * math.sin(t * 3) * (t < T_GPLACE0), 0.85, lerp(1.0, 0.62, eio(p)))
    if t < T_LEAF0:
        p = seg(t, T_BLOW, T_BLOW + 0.8)
        if p >= 1:
            return ""
        st = (hw[0] + 2, hw[1] - 20)
        x = lerp(st[0], -260, eout(p))
        y = lerp(st[1], 1000, eout(p)) + 50 * math.sin(p * 9)
        return piece_air(HOLE, x, y, 900 * p, 0.85, 1.0)
    (x, y), _ = leaf_pos(t)
    rot = 28 * math.sin((t - T_LEAF0) * 5.2)
    p = seg(t, T_CLICK - 0.28, T_CLICK)
    s = lerp(0.95, 1.0, p)
    return piece_air(HOLE, x, y, rot * (1 - p), s, lerp(1.0, SQ, eio(p)), cl((t - T_LEAF0) / 0.15))


# ---------------------------------------------------------------- characters
def g_state(t):
    x0, y0 = GHOME
    g = dict(x=x0, y=y0, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(1, 0), hands=[None, None],
             stars=False, vis=True, layer="back", tears=None)
    hw = cell_world(HOLE)
    breath = 1 + 0.015 * math.sin(t * 3)
    g["sy"] = breath
    if t < T_SLAM1:
        p = eio(seg(t, 0.0, T_SLAM1 - 0.05))
        g["hands"] = [None, (lerp(560, hw[0] - 2, p), lerp(1150, hw[1] - 58, p))]
        g["face"] = "proud"
        g["rot"] = -4 + 3 * p
        return g
    if t < T_CATCH1 + 0.15:
        g["sx"], g["sy"] = squash(t, T_SLAM1, 0.3, 0.16)
        g["y"] = y0 - 26 * math.sin(math.pi * seg(t, T_SLAM1, T_SLAM1 + 0.3))
        hp = kf(t, [(T_SLAM1, (hw[0] - 2, hw[1] - 58)), (T_SLAM1 + 0.12, (hw[0] - 10, hw[1] - 110)), (1.75, (hw[0] - 10, hw[1] - 110)), (2.1, (450, 1190))], eout)
        g["hands"] = [None, hp]
        g["ex"], g["look"] = "shock", (1, -0.3)
        if t > 1.6:
            g["look"] = (1, 0.2)
        return g
    if t < T_CROUCH:
        g["ex"], g["look"] = "angry", (1, 0.3)
        if t > 2.55:
            g["ex"], g["look"] = "suspicious", (1, 0.4)
        g["hands"] = [None, (430, 1200)] if t < 2.4 else [None, None]
        return g
    if t < T_JUMP:
        p = eio(seg(t, T_CROUCH, T_JUMP))
        g["sy"], g["sx"] = 1 - 0.16 * p, 1 + 0.1 * p
        g["y"] = y0 + 16 * p
        g["ex"], g["look"] = "angry", (1, 0.4)
        return g
    if t < T_FLOP:
        p = seg(t, T_JUMP, T_FLOP)
        g["x"], g["y"] = arc(eio(p), (x0, y0 + 16), (450, 1372), 170)
        g["sx"], g["sy"] = lerp(0.92, 1.0, p), lerp(1.12, 1.0, p)
        g["rot"] = 10 * math.sin(math.pi * p)
        g["ex"], g["look"] = "angry", (1, 0.6)
        g["layer"] = "air" if p < 0.75 else "table"
        g["hands"] = [(g["x"] - 160, g["y"] - 30), (g["x"] + 160, g["y"] - 30)]
        return g
    if t < T_HOP0:
        g["x"], g["y"] = 450, 1372
        k = t - T_FLOP
        a = 0.36 * math.exp(-k * 7) * math.cos(k * 22)
        g["sx"], g["sy"] = 1.12 + a * 0.6, 0.8 - a
        g["layer"] = "table"
        g["hands"] = [(300, 1420), (600, 1420)]
        g["face"] = "strain" if t < T_FLOP + 0.25 else None
        g["ex"], g["look"] = "smug", (1, -0.3)
        if T_HEAD <= t < T_HEAD + 0.3:
            g["ex"], g["look"] = "shock", (0, -1)
        if t >= T_GRAB:
            q = eout(seg(t, T_GRAB, T_GRAB + 0.15))
            g["hands"][1] = (lerp(600, g["x"] + 6, q), lerp(1420, g["y"] - GR * g["sy"] - 36, q))
            g["ex"], g["look"] = "smug", (1, -0.2)
        return g
    if t < T_HOP1:
        p = seg(t, T_HOP0, T_HOP1)
        g["x"], g["y"] = arc(eio(p), (450, 1372), GHOME, 220)
        g["sx"], g["sy"] = lerp(1.12, 1.0, p), lerp(0.8, 1.0, p)
        g["layer"] = "table" if p < 0.45 else "back"
        g["ex"], g["look"] = "smug", (1, 0)
        g["hands"] = [None, (g["x"] + 120, g["y"] - 120)]
        return g
    if t < T_BLOW:
        g["sx"], g["sy"] = squash(t, T_HOP1, 0.25, 0.14)
        p = eio(seg(t, T_GPLACE0, T_GPLACE1))
        g["hands"] = [None, (lerp(510, hw[0] - 2, p), lerp(1130, hw[1] - 58, p))]
        g["ex"], g["look"] = "suspicious", (1, 0.1)
        g["rot"] = 4 * p
        if t >= T_GSEE:
            g["ex"], g["look"] = "shock", (1, -0.1)
            g["x"] = x0 - 6 * seg(t, T_GSEE, T_GSEE + 0.2)
        return g
    if t < T_BLOW1 + 0.2:
        k = t - T_BLOW
        g["face"] = "strain"
        g["rot"] = -12 + 3 * math.sin(k * 40)
        g["x"] = x0 - 16 + 4 * math.sin(k * 55)
        g["sx"] = 0.9 + 0.04 * math.sin(k * 70)
        g["sy"] = 1.08 - 0.03 * math.sin(k * 70)
        hx = x0 - 150 + 20 * math.sin(k * 30)
        g["hands"] = [(x0 - 160, y0 - 40 + 30 * math.sin(k * 33)), (hx + 40, y0 - 120 + 30 * math.sin(k * 29))]
        return g
    if t < T_RAIN0:
        g["face"] = "awe"
        g["look"] = (0.6, -1)
        g["rot"] = -6 * (1 - seg(t, T_BLOW1 + 0.2, T_BLOW1 + 0.6))
        return g
    if t < T_LEAF0:
        nd = sum(1 for k in NONHOLE if t >= T_LAND[k])
        g["face"] = "awe"
        g["look"] = (0.7, lerp(-1, 0.8, seg(t, T_RAIN0, T_RAIN0 + 0.6)) if nd < 22 else 0.8)
        g["x"] = x0 + 25 * seg(t, T_RAIN0, 9.2)
        return g
    if t < T_HANDSLAP:
        (lx, ly), _ = leaf_pos(t)
        g["x"] = x0 + 25
        g["look"] = (cl((lx - x0) / 250, -1, 1), cl((ly - y0) / 200, -1, 1))
        g["ex"] = "grumpy"
        if t < 10.95:
            g["face"], g["look"] = "awe", (1, -1)
        hp = kf(t, [(10.95, (420, 1180)), (11.35, (470, 1010)), (11.55, (470, 1010)), (11.95, (600, 1090)), (12.2, (560, 1150)), (T_HANDSLAP, (562, 1225))], eio)
        g["hands"] = [(hp[0] - 34, hp[1]), (hp[0] + 22, hp[1] + 6)]
        g["rot"] = cl((hp[0] - x0) / 40, -6, 8)
        return g
    if t < T_CLICK + 0.75:
        g["x"] = x0 + 25
        k = t - T_HANDSLAP
        sh = 6 * math.sin(k * 60) * math.exp(-k * 3)
        hp = kf(t, [(T_HANDSLAP, (562, 1225)), (T_HANDSLAP + 0.15, (440, 1190))], eout)
        g["hands"] = [(hp[0] - 34 + sh, hp[1]), (hp[0] + 22 + sh, hp[1] + 6)]
        g["face"] = "strain" if t < T_CLICK - 0.1 else None
        g["ex"], g["look"] = "shock", (1, 0.8)
        if t >= T_CLICK:
            g["sx"], g["sy"] = squash(t, T_CLICK, 0.25, 0.1)
        return g
    if t < T_TREM:
        g["x"] = x0 + 25
        g["hands"] = [(406, 1190), (462, 1196)]
        g["ex"], g["look"] = "shock", (1, 0.8)
        return g
    g["x"] = x0 + 25
    if t < T_CRY:
        g["face"], g["look"] = "tremble", (0.4, 0.4)
        g["hands"] = [(406, 1196), (462, 1200)]
        return g
    heave = math.sin(t * 16)
    g["sy"], g["sx"] = 1 + 0.03 * heave, 1 - 0.02 * heave
    if T_LOOK <= t < T_WAIL:
        g["ex"], g["look"] = "shock", (0.6, 1)
        g["sx"], g["sy"] = 1, 1
        return g
    g["face"] = "cry"
    g["tears"] = T_CRY if t < T_LOOK else T_WAIL
    return g


def n_state(t):
    x0, y0 = NHOME
    n = dict(x=x0, y=y0, r=NR, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(-1, 0), hands=[None, None],
             vis=True, cheek=0.0, tears=None)
    hw = cell_world(HOLE)
    n["sy"] = 1 + 0.015 * math.sin(t * 3.3 + 1)
    if t < T_SLAM1:
        n["face"], n["look"] = ("awe", (-1, 0.6)) if t < 0.55 else ("sly", (-1, 0.5))
        p = eio(seg(t, 0.75, T_SLAM1 - 0.12))
        if t >= 0.75:
            n["hands"] = [(lerp(700, 690, p), lerp(1260, 1150, p)), (lerp(860, 840, p), lerp(1260, 1150, p))]
            n["y"] = y0 - 14 * p
            n["sx"], n["sy"] = 1 - 0.05 * p, 1 + 0.08 * p
        if t >= T_SLAM1 - 0.12:
            q = ein(seg(t, T_SLAM1 - 0.12, T_SLAM1))
            n["hands"] = [(690, lerp(1150, 1420, q)), (840, lerp(1150, 1420, q))]
            n["face"] = "strain"
        return n
    if t < T_CATCH1:
        n["hands"] = [(690, 1420), (840, 1420)] if t < 1.55 else [(lerp(690, x0 - 60, eout(seg(t, 1.55, T_CATCH1))), lerp(1420, 1300, eout(seg(t, 1.55, T_CATCH1)))),
                                                                  (lerp(840, x0 + 10, eout(seg(t, 1.55, T_CATCH1))), lerp(1420, 1300, eout(seg(t, 1.55, T_CATCH1))))]
        n["sx"], n["sy"] = squash(t, T_SLAM1, 0.3, 0.2)
        n["face"], n["look"] = ("strain", (-1, 0)) if t < 1.45 else ("awe", (-0.6, -1))
        return n
    if t < T_FLOP:
        if t < T_NPLACE0:
            n["face"] = "joy"
            n["sx"], n["sy"] = squash(t, T_CATCH1, 0.25, 0.12)
            hp = [(x0 - 60, 1300), (x0 + 10, 1300)]
        else:
            p = eio(seg(t, T_NPLACE0, T_NPLACE1))
            cx, cy = lerp(x0 - 25, hw[0] + 4, p), lerp(1300, hw[1] - 52, p)
            hp = [(cx - 34, cy), (cx + 34, cy)]
            n["face"], n["look"] = "tongue", (-1, 0.7)
            n["rot"] = -8 * p
            n["x"] = x0 - 22 * p
        n["hands"] = hp
        return n
    if t < T_HOP1:
        k = t - T_FLOP
        n["x"] = x0 - 22 * (1 - eio(seg(t, T_FLOP, T_FLOP + 0.4)))
        n["y"] = y0 - 40 * math.sin(math.pi * seg(t, T_FLOP, T_FLOP + 0.35))
        n["sx"], n["sy"] = squash(t, T_FLOP + 0.35, 0.25, 0.18)
        n["face"], n["look"] = "jaw", (-1, -0.6)
        n["hands"] = [(x0 - 150, y0 - 40), (x0 + 150, y0 - 40)] if t < T_FLOP + 0.5 else [None, None]
        if t >= T_HEAD + 0.1:
            n["face"], n["look"] = "frown", (-1, 0.2)
        return n
    if t < T_BLOW:
        n["face"], n["look"] = "frown", (-1, 0.3)
        if t >= T_IDEA - 0.1:
            n["look"] = (-0.5, -0.8)
        if t >= T_INHALE0:
            p = eio(seg(t, T_INHALE0, T_INHALE1))
            n["r"] = NR * (1 + 0.42 * p)
            n["y"] = y0 - 30 * p
            n["face"] = "puff"
            n["cheek"] = 0.9 * p
            n["sx"] = 1 + 0.03 * math.sin(t * 30) * p
        return n
    if t < T_BLOW1 + 0.2:
        k = t - T_BLOW
        p = eout(seg(t, T_BLOW, T_BLOW1))
        n["r"] = NR * (1.42 - 0.42 * p)
        n["y"] = y0 - 30 * (1 - p)
        n["x"] = x0 + 26 * math.sin(math.pi * seg(t, T_BLOW, T_BLOW + 0.4)) + 3 * math.sin(k * 60) * (1 - p)
        n["face"] = "blow"
        n["cheek"] = 0.5 * (1 - p)
        n["rot"] = 6 * math.sin(k * 26) * (1 - p)
        return n
    if t < T_RAIN0:
        n["face"], n["look"] = "awe", (-0.4, -1)
        return n
    if t < T_LEAF0:
        nd = sum(1 for k in NONHOLE if t >= T_LAND[k])
        n["face"] = "awe"
        n["look"] = (-0.7, lerp(-1, 0.9, seg(t, T_RAIN0, T_RAIN0 + 0.6)))
        n["x"] = x0 - 15 * seg(t, T_RAIN0, 9.2)
        return n
    if t < T_HANDSLAP:
        (lx, ly), _ = leaf_pos(t)
        n["x"] = x0 - 15
        n["face"] = "tongue" if 11.4 < t else "awe"
        n["look"] = (cl((lx - x0) / 200, -1, 1), cl((ly - y0) / 200, -1, 1))
        hp = kf(t, [(10.95, (720, 1200)), (11.4, (700, 1170)), (11.95, (690, 1135)), (12.15, (690, 1135)), (12.3, (640, 1170)), (T_HANDSLAP, (598, 1225))], eio)
        n["hands"] = [(hp[0] - 20, hp[1] + 6), (hp[0] + 34, hp[1])]
        n["rot"] = cl((hp[0] - x0) / 30, -8, 6)
        return n
    if t < T_CLICK + 0.75:
        n["x"] = x0 - 15
        k = t - T_HANDSLAP
        sh = 6 * math.sin(k * 60 + 1) * math.exp(-k * 3)
        hp = kf(t, [(T_HANDSLAP, (598, 1225)), (T_HANDSLAP + 0.15, (720, 1190))], eout)
        n["hands"] = [(hp[0] - 20 + sh, hp[1] + 6), (hp[0] + 34 + sh, hp[1])]
        n["face"], n["look"] = ("strain", (0, 0)) if t < T_CLICK - 0.1 else ("jaw", (-1, 0.8))
        if t >= T_CLICK:
            n["sx"], n["sy"] = squash(t, T_CLICK, 0.25, 0.12)
        return n
    n["x"] = x0 - 15
    if t < T_TREM:
        n["hands"] = [(700, 1196), (754, 1190)]
        n["face"], n["look"] = "jaw", (-1, 0.8)
        return n
    if t < T_CRY:
        n["hands"] = [(700, 1200), (754, 1196)]
        n["face"], n["look"] = "tremble", (-0.5, 0.5)
        return n
    heave = math.sin(t * 17 + 1)
    n["sy"], n["sx"] = 1 + 0.04 * heave, 1 - 0.03 * heave
    if T_LOOK <= t < T_WAIL:
        n["face"], n["look"] = "jaw", (-0.5, 1)
        n["sx"], n["sy"] = 1, 1
        return n
    n["face"] = "cry"
    n["tears"] = T_CRY if t < T_LOOK else T_WAIL
    return n


def draw_grumpo(ctx, g, t):
    if not g["vis"]:
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    ex = g["ex"] if g["face"] is None else "none"
    o = [grumpo(ctx, x, y, GS, ex, 0.0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)]
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    x, y, rot, r = n["x"], n["y"], n["rot"], n["r"]
    o = [pouches(x, y, r, rot, n["sx"], n["sy"], n["cheek"], NB, "#f0a21c", NS, 6)]
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, r, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, r, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    return "".join(o)


def g_eyes(g):
    s = GS
    out = []
    for ex_ in (-38, 38):
        a = math.radians(g["rot"])
        lx, ly = ex_ * s * g["sx"], 16 * s * g["sy"]
        out.append((g["x"] + lx * math.cos(a) - ly * math.sin(a), g["y"] + lx * math.sin(a) + ly * math.cos(a)))
    return out


def n_eyes(n):
    f = n["r"] / 48 * 1.05
    out = []
    for ex_ in (-14, 14):
        out.append((n["x"] + ex_ * f * n["sx"], n["y"] - 2 * f * n["sy"]))
    return out


# ---------------------------------------------------------------- camera
CK = [(0.0, (548, 1235, 1.42)), (1.2, (560, 1250, 1.46)), (1.5, (580, 1250, 1.40)), (2.3, (620, 1245, 1.38)),
      (3.0, (560, 1235, 1.34)), (3.4, (520, 1200, 1.28)), (3.9, (520, 1255, 1.32)), (4.9, (500, 1250, 1.34)),
      (5.5, (540, 1240, 1.36)), (6.2, (620, 1225, 1.36)), (6.55, (600, 1225, 1.34)), (7.2, (540, 1030, 1.25)),
      (8.2, (540, 1010, 1.25)), (9.0, (540, 1040, 1.26)), (10.3, (540, 1180, 1.30)), (10.8, (545, 1195, 1.32)), (11.5, (520, 1150, 1.32)),
      (12.2, (590, 1175, 1.33)), (12.95, (580, 1290, 1.48)), (13.6, (575, 1285, 1.48)), (14.05, (545, 1245, 1.32)),
      (15.5, (545, 1270, 1.30)), (16.1, (545, 1280, 1.32)), (17.2, (545, 1265, 1.26))]
SHAKES = [(T_SLAM1, 14, 0.3), (T_FLOP, 24, 0.45), (T_HEAD, 4, 0.15), (T_BLOW, 8, 0.9), (T_HANDSLAP, 8, 0.2), (T_CLICK, 6, 0.2)]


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
    if T_WAIL <= t:
        amp = max(amp, 3)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


def count(t):
    """returns (value, bump time)"""
    if t < T_SLAM1 + 0.05:
        return 999, None
    if t < T_FLOP + 0.05:
        return 990, T_SLAM1 + 0.05
    if t < T_BLOW + 0.05:
        return 900, T_FLOP + 0.05
    if t < T_RAIN0:
        p = seg(t, T_BLOW + 0.05, T_BLOW + 0.5)
        return int(round(900 * (1 - p))), (T_BLOW + 0.05 if p < 1 else T_BLOW + 0.5)
    if t < T_CLICK:
        nd = [T_LAND[k] for k in NONHOLE if t >= T_LAND[k]]
        if not nd:
            return 0, None
        return int(round(999 * len(nd) / len(NONHOLE))), max(nd)
    if t < T_FLOAT + 0.05:
        return 1000, T_CLICK
    c = floated_count(t)
    return int(1000 * c / (COLS * ROWS)) if c < COLS * ROWS else 1000, None


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    L = [park()]
    if g["layer"] == "back":
        L.append(draw_grumpo(ctx, g, t))
    L.append(draw_nibbo(ctx, n, t))
    L.append(table_top(t))
    L.append(puddle(t))
    L.append(puzzle_layer(t))
    if g["layer"] == "table":
        L.append(shadow(g["x"], 1440, GR * 1.2, 1.0) + draw_grumpo(ctx, g, t))
    L.append(table_front(t))
    if g["layer"] == "air":
        L.append(draw_grumpo(ctx, g, t))
    # arms, hands, held piece
    L.append(arms_only(g["x"], g["y"], GR * max(g["sx"], g["sy"]), g["hands"], INK, 12))
    L.append(arms_only(n["x"], n["y"], n["r"], n["hands"], NS, 9))
    L.append(hole_piece(t, g, n))
    L.append(hands_only(g["hands"], GFILL, 16))
    L.append(hands_only(n["hands"], NB, 13))
    L.append(air_pieces(t, g, n))

    FX = []
    hw = cell_world(HOLE)
    FX.append(glint(hw[0] + 30, hw[1] - 40, seg(t, 0.05, 0.5), 0.9))
    # slam 1
    FX.append(shockwave(PZX, PZY, seg(t, T_SLAM1, T_SLAM1 + 0.4)))
    FX.append(impact(690, 1420, seg(t, T_SLAM1, T_SLAM1 + 0.25)) + impact(840, 1420, seg(t, T_SLAM1 + 0.02, T_SLAM1 + 0.27)))
    FX.append(symbol(GHOME[0], GHOME[1] - GR - 22, "!", seg(t, T_SLAM1 + 0.05, T_SLAM1 + 0.55)))
    FX.append(symbol(GHOME[0], GHOME[1] - GR - 22, "?", seg(t, 2.1, 2.55), "#e8453a"))
    # flop
    FX.append(shockwave(PZX, PZY, seg(t, T_FLOP, T_FLOP + 0.5), 460, 90))
    FX.append(impact(450, 1400, seg(t, T_FLOP, T_FLOP + 0.3)))
    FX.append(dust(450, 1440, seg(t, T_FLOP, T_FLOP + 0.6), 0.9))
    FX.append(symbol(NHOME[0], NHOME[1] - NR - 26, "!", seg(t, T_FLOP + 0.05, T_FLOP + 0.55)))
    FX.append(glint(450 + 6, 1372 - 100, seg(t, T_HEAD, T_HEAD + 0.35), 0.6))
    # idea + inhale
    FX.append(symbol(NHOME[0] + 10, NHOME[1] - NR - 26, "!", seg(t, T_IDEA, T_IDEA + 0.5), "#ffb020"))
    if T_INHALE0 <= t < T_BLOW:
        p = seg(t, T_INHALE0, T_INHALE1)
        for k in range(5):
            q = ((t - T_INHALE0) * 2.5 + k / 5) % 1
            a = math.radians(140 + k * 22)
            d = 230 * (1 - q)
            FX.append(f'<path d="M{n["x"] + d*math.cos(a):.1f} {n["y"] + d*math.sin(a)*0.6:.1f} l{-26*math.cos(a):.1f} {-26*math.sin(a)*0.6:.1f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{0.8*q*(1-seg(t, T_INHALE1, T_BLOW)):.2f}"/>')
    FX.append(symbol(GHOME[0] - 10, GHOME[1] - GR - 22, "!", seg(t, T_GSEE, T_GSEE + 0.4)))
    FX.append(wind_lines(t, n["x"] - n["r"] * 0.3, n["y"] + 20))
    # rain landings
    for k in NONHOLE:
        p = seg(t, T_LAND[k], T_LAND[k] + 0.22)
        if 0 < p < 1:
            cw = cell_world(k)
            FX.append(f'<ellipse cx="{cw[0]:.0f}" cy="{cw[1]:.0f}" rx="{40 + 40*p:.0f}" ry="{14 + 12*p:.0f}" fill="none" stroke="#ffffff" stroke-width="5" opacity="{1-p:.2f}"/>')
    # hand slap
    FX.append(impact(580, 1222, seg(t, T_HANDSLAP, T_HANDSLAP + 0.3)))
    # CLICK: complete!
    if T_CLICK <= t < T_CLICK + 1.0:
        p = seg(t, T_CLICK, T_CLICK + 1.0)
        FX.append(f'<g opacity="{1-p:.2f}"><ellipse cx="{PZX}" cy="{PZY}" rx="{260 + 140*p:.0f}" ry="{80 + 50*p:.0f}" fill="none" stroke="#fff6a8" stroke-width="{14*(1-p)+3:.1f}"/></g>')
        for k in range(8):
            a = math.radians(k * 45 + 20)
            r = 120 + 260 * eout(p)
            FX.append(star_twinkle(PZX + r * math.cos(a), PZY - 30 + r * math.sin(a) * 0.45, cl(p * 1.2)))
    FX.append(glint(hw[0] + 10, hw[1] - 10, seg(t, T_CLICK, T_CLICK + 0.5), 1.2))
    # tears
    for st, eyes, (vx, vy) in ((g, g_eyes(g), (250, 280)), (n, n_eyes(n), (210, 250))):
        if st["tears"] is not None:
            big = st["tears"] == T_WAIL
            for side, (ex, ey) in zip((-1, 1), eyes):
                FX.append(tear_stream(ex, ey, side, t, st["tears"], vx * (1.45 if big else 1), vy * (1.4 if big else 1), 1420))
    FX.append(symbol(GHOME[0] + 25, GHOME[1] - GR - 22, "!", seg(t, T_LOOK + 0.1, T_LOOK + 0.5)))
    FX.append(symbol(NHOME[0] - 15, NHOME[1] - NR - 22, "!", seg(t, T_LOOK + 0.12, T_LOOK + 0.52)))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{PIC}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    v, bt = count(t)
    return overlay(svg, hook_title(t + 0.12, "Who places the", "LAST PIECE?"),
                   counter(t, f"{v}/1000", "PIECES", bump_t=bt))


# ---------------------------------------------------------------- sound
def build_sfx():
    hw = None
    sfx(0.0, "zoom", 0.7, 1.1); sfx(0.05, "shine", 0.5, 1.3)
    sfx(0.15, "tiptoe", 0.4, 1.2); sfx(0.6, "suspense", 0.4, 1.4)
    sfx(0.6, "sneak", 0.35, 1.3)
    # slam 1
    sfx(T_SLAM1 - 0.12, "whoosh", 0.6, 1.4)
    sfx(T_SLAM1, "thud", 1.2, 1.0); sfx(T_SLAM1 + 0.01, "bonk", 0.8, 1.3); sfx(T_SLAM1 + 0.03, "clatter", 0.8, 1.3)
    sfx(T_SLAM1 + 0.05, "popcorn", 0.6, 1.2); sfx(T_SLAM1 + 0.08, "yelp", 0.5, 0.9)
    sfx(T_SLAM1 + 0.1, "whoosh", 0.5, 1.6); sfx(1.6, "gasp", 0.6, 0.9)
    sfx(T_CATCH1, "pop", 0.8, 1.2); sfx(T_CATCH1 + 0.05, "cool", 0.5, 1.3)
    sfx(2.1, "error_beep", 0.4, 1.0); sfx(2.2, "grumble", 0.6, 1.0)
    sfx(T_NPLACE0 + 0.1, "tiptoe", 0.4, 1.5); sfx(2.9, "suspense", 0.4, 1.6)
    # flop
    sfx(T_CROUCH, "strain", 0.6, 0.9); sfx(T_JUMP, "boing", 0.8, 0.8); sfx(T_JUMP + 0.05, "whoosh", 0.7, 0.9)
    sfx(T_FLOP, "thud", 1.3, 0.75); sfx(T_FLOP + 0.01, "splat", 0.7, 0.8); sfx(T_FLOP + 0.02, "clatter", 0.9, 1.1)
    sfx(T_FLOP + 0.04, "popcorn", 0.8, 1.0); sfx(T_FLOP + 0.06, "creak", 0.6, 0.8); sfx(T_FLOP + 0.1, "gasp", 0.7, 1.6)
    sfx(T_FLOP + 0.12, "whoosh", 0.5, 1.3)
    sfx(T_HEAD, "tink", 0.8, 1.2); sfx(T_HEAD + 0.02, "boing", 0.4, 1.8)
    sfx(T_GRAB, "pop", 0.6, 1.4); sfx(T_GRAB + 0.1, "laugh", 0.4, 0.9)
    sfx(T_HOP0, "hop", 0.6, 0.9); sfx(T_HOP1, "thud", 0.6, 1.1)
    sfx(T_GPLACE0, "tiptoe", 0.4, 1.0)
    # idea + inhale + blow
    sfx(T_IDEA, "ding", 0.6, 1.4)
    sfx(T_INHALE0, "inhale", 1.0, 0.8); sfx(T_INHALE0 + 0.2, "balloon", 0.6, 1.0)
    sfx(T_GSEE, "gasp", 0.6, 0.85)
    sfx(T_BLOW, "blow", 1.0, 0.8); sfx(T_BLOW, "wind", 1.0, 0.9); sfx(T_BLOW + 0.05, "jet", 0.5, 1.4)
    sfx(T_BLOW + 0.1, "flutter", 0.7, 1.0); sfx(T_BLOW + 0.2, "popcorn", 0.7, 0.9); sfx(T_BLOW + 0.4, "flutter", 0.6, 1.3)
    sfx(T_BLOW + 0.3, "deflate", 0.7, 1.0); sfx(T_BLOW + 0.5, "wind", 0.6, 1.2)
    sfx(T_BLOW + 0.1, "strain", 0.5, 0.9)
    sfx(7.6, "flutter", 0.5, 1.1); sfx(8.0, "flutter", 0.4, 1.4)
    # rain: clicks in order
    for n, k in enumerate(RAIN_ORDER):
        sfx(T_LAND[k] - 0.2, "whoosh", 0.2, 1.8 + 0.02 * n)
        sfx(T_LAND[k], "click", 0.7, 0.9 + 0.025 * n)
        sfx(T_LAND[k] + 0.005, "tap", 0.5, 1.0 + 0.03 * n)
    sfx(T_RAIN0 + 1.0, "gasp", 0.5, 1.2)
    # leaf
    sfx(T_LEAF0, "shine", 0.5, 1.6)
    for k, tt in enumerate((T_LEAF0 + 0.1, 11.35, 11.9, 12.4)):
        sfx(tt, "flutter", 0.5, 1.4 + 0.1 * k)
    sfx(11.38, "whoosh", 0.5, 1.2); sfx(11.93, "whoosh", 0.5, 1.4)
    sfx(12.3, "zoom", 0.6, 1.2); sfx(12.32, "zoom", 0.5, 1.5)
    sfx(T_HANDSLAP, "slap", 1.1, 1.0); sfx(T_HANDSLAP + 0.01, "slap", 0.9, 1.3); sfx(T_HANDSLAP + 0.05, "yelp", 0.6, 1.0)
    sfx(T_HANDSLAP + 0.06, "yelp", 0.5, 1.6)
    sfx(T_CLICK, "click", 1.1, 0.8); sfx(T_CLICK + 0.01, "lock_click", 0.8, 1.0)
    sfx(T_CLICK + 0.05, "ding", 1.0, 1.0); sfx(T_CLICK + 0.08, "shine", 0.8, 1.0); sfx(T_CLICK + 0.2, "ding", 0.6, 1.5)
    sfx(13.3, "tick", 0.4, 1.0); sfx(13.5, "tick", 0.35, 1.0)
    # tears
    sfx(T_TREM, "squeak", 0.4, 0.8); sfx(T_TREM + 0.2, "squeak", 0.35, 1.1)
    sfx(T_CRY, "stream", 1.0, 1.0); sfx(T_CRY + 0.05, "stream", 0.9, 1.3)
    sfx(T_CRY + 0.9, "stream", 0.8, 1.1); sfx(T_CRY + 1.0, "stream", 0.7, 1.4)
    sfx(T_CRY + 0.3, "splash_small", 0.6, 1.2); sfx(T_CRY + 0.8, "splash_small", 0.5, 1.4)
    sfx(T_PUD0 + 0.3, "bubbles", 0.5, 1.0); sfx(T_FLOAT, "drip", 0.6, 1.0); sfx(T_FLOAT + 0.3, "plop", 0.5, 1.2)
    sfx(T_FLOAT + 0.5, "bubbles", 0.5, 1.3); sfx(T_FLOAT + 0.6, "drip", 0.5, 1.4)
    sfx(T_LOOK, "blip_down", 0.5, 1.0); sfx(T_LOOK + 0.1, "gasp", 0.7, 1.0); sfx(T_LOOK + 0.12, "gasp", 0.6, 1.5)
    sfx(T_WAIL, "stream", 1.1, 0.9); sfx(T_WAIL + 0.03, "stream", 1.0, 1.2); sfx(T_WAIL + 0.05, "splash", 0.6, 1.2)
    sfx(T_WAIL + 0.6, "stream", 0.8, 1.0); sfx(T_WAIL + 0.65, "splash_small", 0.6, 1.1)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
