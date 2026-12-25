"""Grumpo & Nibbo — Episode 78: Heat wave, only 1 fan (backyard courtyard, 60 fps).

Blazing summer afternoon in a little paved backyard: house wall with a window, an outdoor thermometer near the
top, a socket with an extension cord; a wooden fence, heat haze, cicadas. A clothesline across the top with a
striped towel, a pair of heart boxers, a T-shirt and a sock. Two folding lawn chairs, and between them ONE small
oscillating desk fan on a wooden stool. The fan swings left-right like a metronome: whoever it points at is in
heaven, the other melts.
1 thing, 2 people. Structure M (loop: the fan keeps swinging back; every swing a new way to steal the breeze).
Ending: both lose (fan dies, clothesline snaps, both buried in laundry; the thermometer pops).
  0. Fan sweeps: Grumpo blissful -> Nibbo blissful -> back to Grumpo.
  1. Grumpo grabs the fan head and holds it on himself (motor grinding). Nibbo hops over and slams MAX:
     Grumpo's face flaps in the gale, he's blown out of his chair into the clothesline pole; the boxers drop
     onto his head. Nibbo sets it back to normal, hops back.
  2. Nibbo "surfs" the beam: he hops along wherever the fan points, always in front of it - right in front of
     Grumpo's face on Grumpo's turn. Grumpo flicks him: Nibbo is launched up and clipped to the clothesline
     by a clothespin, dangling.
  3. Grumpo lifts the whole fan into his lap, keeps twisting it back to himself and cranks MAX himself.
     Thrust! The fan drags him out of the chair and flies him round the yard like a jet pack; the plug pops
     out of the wall, the fan dies mid-air, he crashes into the clothesline, it snaps: Grumpo, Nibbo, the
     laundry and the broken fan all land in one heap. The fan cage rolls away. The thermometer pops.
Hook: "Heat wave, but" / "ONLY 1 FAN!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 15.6
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

GROUND = 1690.0
FLOOR_TOP = 1640.0
WALL_X1 = 470.0                # house wall spans x < WALL_X1
GCX, NCX = 320.0, 800.0        # chair centres
SEAT = 1612.0
GSY = SEAT - GR * 0.78         # Grumpo sitting centre y
NSY = SEAT - NR * 0.78
GY = GROUND - GR + 4           # standing centres
NY = GROUND - NR + 4
FX0, STOOL_TOP = 550.0, 1578.0
FHY = 1458.0                   # fan head centre on the stool
FR = 68.0                      # fan cage radius
LP, RP, LINE_Y, SAG = 120.0, 965.0, 1290.0, 34.0
SOCKET = (440.0, 1596.0)
CLAMP_X = 735.0
THERMO = (215.0, 1170.0)

# ---------------------------------------------------------------- timeline
PER = 1.8                      # fan sweep period (G -> N -> G)
T_GRAB = 1.85
T_NEXCL, T_NHOP0, T_NHOP1 = 2.15, 2.45, 2.85
T_SLAM = 3.0
T_SLIP, T_CRASH = 3.7, 3.95
T_NSLOW = 4.0
T_BOX0, T_BOXL = 4.05, 4.5
T_NBACK0, T_NBACK1 = 4.1, 4.5
T_OSC2 = 3.7                   # fan free again (phase reference)
T_GBACK0, T_GBACK1 = 4.75, 5.25
T_SURF0 = 4.9
T_FLICK_W, T_FLICK, T_CLAMP = 7.3, 7.5, 7.98
T_GSTAND, T_GAT, T_LIFT, T_GSIT2 = 8.3, 8.75, 8.85, 9.4
T_TW1, T_TW2 = 9.85, 10.3
T_GMAX, T_THRUST = 10.65, 11.0
T_UNPLUG, T_LINE, T_SNAP, T_GLAND, T_NLAND, T_FLAND = 11.95, 12.5, 12.8, 13.12, 13.3, 13.2
T_CAGE1, T_LOOK, T_POP, T_SIGH = 14.0, 14.2, 14.45, 14.85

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


def path_pts(t, keys):
    """piecewise eased interpolation through (time, (x, y)) keys."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return lerp(a[0], b[0], p), lerp(a[1], b[1], p)
    return keys[-1][1]




EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#3a1a06" stop-opacity="0"/><stop offset="1" stop-color="#3a1a06" stop-opacity="0.35"/></radialGradient>'
    '<linearGradient id="hotsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9e45"/><stop offset="0.5" stop-color="#ffc56a"/><stop offset="1" stop-color="#ffe7a8"/></linearGradient>'
    '<radialGradient id="hotsun" cx="0.5" cy="0.5" r="0.5"><stop offset="0.25" stop-color="#fffbe0" stop-opacity="1"/><stop offset="0.5" stop-color="#fff0a0" stop-opacity="0.5"/><stop offset="1" stop-color="#ffd060" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2c58e"/><stop offset="1" stop-color="#e6ad73"/></linearGradient>'
    '<linearGradient id="fenceg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98a52"/><stop offset="1" stop-color="#a86a3a"/></linearGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d98a5e"/><stop offset="1" stop-color="#c06e44"/></linearGradient>'
    '<linearGradient id="soilg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a36"/><stop offset="1" stop-color="#5a3822"/></linearGradient>'
    '<linearGradient id="glassg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bfe8ff"/><stop offset="1" stop-color="#7cc0ea"/></linearGradient>'
    '<radialGradient id="blur" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffffff" stop-opacity="0.75"/><stop offset="0.8" stop-color="#d8f2ff" stop-opacity="0.45"/><stop offset="1" stop-color="#d8f2ff" stop-opacity="0.1"/></radialGradient>'
)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = INK
    base = mix_hex("#9466e0", "#ff6a52", red)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed_happy = f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    closed_calm = f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    squeeze = f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_relax = f'<path d="M-70 -34 Q -44 -44 -18 -34 M70 -34 Q 44 -44 18 -34" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_angry = f'<path d="M-74 -36 L -18 -10 M74 -36 L 18 -10" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
    eyes_w = (f'<ellipse cx="-38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
              f'<circle cx="{-36+lx*8:.1f}" cy="{18+ly*8:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{18+ly*8:.1f}" r="8" fill="{ink}"/>')
    eyes_half = (f'<ellipse cx="-38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*8:.1f}" cy="{22+ly*6:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{22+ly*6:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M-62 16 h48 v-26 h-48z M14 16 h48 v-26 h-48z" fill="{base}"/><path d="M-60 14 h44 M16 14 h44" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>')
    if kind == "ahh":             # breeze bliss: closed calm eyes, relaxed brows, little open smile
        o.append(cover + closed_calm + brows_relax + f'<path d="M-26 62 q26 26 52 0z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 '<ellipse cx="-70" cy="56" rx="20" ry="10" fill="#ff7fa0" opacity="0.55"/><ellipse cx="70" cy="56" rx="20" ry="10" fill="#ff7fa0" opacity="0.55"/>')
    elif kind == "hot":           # melting: half-lidded, tongue out
        o.append(eyes_half + brows_up + f'<path d="M-30 66 q30 -12 60 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-4 66 q2 30 16 30 q14 0 14 -30z" fill="#ff7a9a" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/>')
    elif kind == "whistle":       # smug, eyes closed, little O mouth
        o.append(cover + closed_calm + brows_flat + f'<ellipse cx="18" cy="70" rx="10" ry="10" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "gale":          # face in a hurricane: squeezed eyes, flapping wide mouth
        fl = 10 * math.sin(t * 60)
        o.append(cover + squeeze + f'<path d="M-76 -26 Q -46 {-30+fl*0.4:.1f} -16 -22 M76 -26 Q 46 {-30-fl*0.4:.1f} 16 -22" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-50 56 Q -20 {44+fl:.1f} 0 52 Q 20 {44-fl:.1f} 50 56 Q 44 {104+fl:.1f} 0 100 Q -44 {104-fl:.1f} -50 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M-30 60 h60" stroke="#fff" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cover + squeeze + brows_angry + f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "dizzy":
        o.append(cover + f'<path d="M-54 0 l32 32 M-22 0 l-32 32 M22 0 l32 32 M54 0 l-32 32" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 + brows_up + f'<path d="M-30 74 q10 -12 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "flat":          # deadpan, defeated
        o.append(eyes_half + brows_flat + f'<path d="M-24 74 h48" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "joy":
        o.append(cover + closed_happy + brows_up + f'<path d="M-34 58 q34 40 68 0z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>')
    elif kind == "smugmax":       # evil grin
        o.append(eyes_half + brows_angry + f'<path d="M-40 58 q40 34 80 0z" fill="#fff" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M-30 64 v14 M-10 66 v20 M10 66 v20 M30 64 v14" stroke="{ink}" stroke-width="3"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    big = (f'<ellipse cx="{-14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/>'
           f'<circle cx="{-12+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/>')
    half = (f'<ellipse cx="-14" cy="-2" rx="6" ry="6" fill="{d}"/><ellipse cx="14" cy="-2" rx="6" ry="6" fill="{d}"/>'
            f'<path d="M-22 -5 h16 M6 -5 h16" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    hotcheeks = ('<ellipse cx="-27" cy="10" rx="10" ry="6" fill="#ff5a4a" opacity="0.75"/>'
                 '<ellipse cx="27" cy="10" rx="10" ry="6" fill="#ff5a4a" opacity="0.75"/>')
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    calm = f'<path d="M-21 -5 q7 7 14 0 M7 -5 q7 7 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    squeeze = f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    up_b = f'<path d="M-24 -20 q7 -5 14 -2 M24 -20 q-7 -5 -14 -2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "ahh":
        o.append(calm + cheeks + f'<path d="M-8 10 q8 12 16 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>')
    elif kind == "hot":           # melting: half eyes, tongue out panting
        o.append(half + up_b + hotcheeks + f'<path d="M-9 12 q9 -4 18 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-3 12 q0 14 7 14 q7 0 7 -14z" fill="#ff7a9a" stroke="{d}" stroke-width="3" stroke-linejoin="round"/>')
    elif kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sly":           # sneaky grin
        o.append(half + det_b + cheeks + f'<path d="M-10 10 q12 10 22 -2" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "sulk":
        o.append(eyes + det_b + '<circle cx="-24" cy="12" r="10" fill="#ffe27a" stroke="#3d2a12" stroke-width="2.5"/><circle cx="24" cy="12" r="10" fill="#ffe27a" stroke="#3d2a12" stroke-width="2.5"/>'
                 + f'<path d="M-6 18 q6 -4 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "squish":
        o.append(squeeze + cheeks + f'<ellipse cx="0" cy="17" rx="8" ry="6" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "wow":
        o.append(big + cheeks + f'<ellipse cx="0" cy="20" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "laugh":
        o.append(closed + cheeks + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "flat":
        o.append(half + up_b + f'<path d="M-8 16 h16" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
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


def dust(x, y, p, s=1.0, col="#e8e4ee", st="#9a96aa"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(18 + 22*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def heart(x, y, s, op, col="#ff5a7a", st=OL):
    if op <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            f'<path d="M0 14 C -30 -8 -26 -30 -12 -30 C -4 -30 0 -22 0 -18 C 0 -22 4 -30 12 -30 C 26 -30 30 -8 0 14Z" fill="{col}" stroke="{st}" stroke-width="4" stroke-linejoin="round"/></g>')


def note(x, y, op, s=1.0):
    if op <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            f'<path d="M0 0 V-44 L26 -52 V-10" fill="none" stroke="{OL}" stroke-width="11" stroke-linejoin="round"/>'
            f'<path d="M0 0 V-44 L26 -52 V-10" fill="none" stroke="#ffffff" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="-8" cy="0" rx="12" ry="9" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="18" cy="-10" rx="12" ry="9" fill="#ffffff" stroke="{OL}" stroke-width="5"/></g>')


def steam_puffs(x, y, t, amt, seed=1):
    if amt <= 0:
        return ""
    o = []
    for k in range(4):
        q = (t * 2.4 + k / 4) % 1
        px = x + (k - 1.5) * 30 + 12 * math.sin(q * 6 + k)
        py = y - q * 110
        o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{12 + 20*q:.1f}" fill="#eeeeee" stroke="#a8a8b4" stroke-width="3" opacity="{amt*(1-q)*0.9:.2f}"/>')
    return "".join(o)


def splash_fx(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(7):
        a = math.radians(200 + k * 23)
        d = 30 + 120 * eout(p)
        hx = x + d * math.cos(a) * s
        hy = y + d * math.sin(a) * s + 160 * p * p
        o.append(f'<path d="M{hx:.1f} {hy-14:.1f} q10 10 0 20 q-10 -10 0 -20z" fill="#9fe6dc" stroke="#1f5a5e" stroke-width="3" opacity="{1-p:.2f}"/>')
    o.append(f'<ellipse cx="{x:.1f}" cy="{y+4:.1f}" rx="{(40+90*p)*s:.1f}" ry="{(10+14*p)*s:.1f}" fill="none" stroke="#bff3ea" stroke-width="5" opacity="{1-p:.2f}"/>')
    return "".join(o)


def catmull(t, keys):
    """smooth Catmull-Rom through (time, (x, y)) keys (no stop at keys)."""
    if t <= keys[0][0]:
        return keys[0][1]
    if t >= keys[-1][0]:
        return keys[-1][1]
    for i in range(len(keys) - 1):
        t0, t1 = keys[i][0], keys[i + 1][0]
        if t0 <= t <= t1:
            p0 = keys[max(0, i - 1)][1]
            p1, p2 = keys[i][1], keys[i + 1][1]
            p3 = keys[min(len(keys) - 1, i + 2)][1]
            u = (t - t0) / (t1 - t0)
            u2, u3 = u * u, u * u * u
            return tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * u + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * u2
                                + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * u3) for k in (0, 1))
    return keys[-1][1]


def rv(dx, dy, ang):
    a = math.radians(ang)
    return dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)


# ---------------------------------------------------------------- fan logic
def fan_theta(t):
    """-1 = blowing at Grumpo (left), +1 = at Nibbo (right)."""
    if t < T_GRAB:
        return -math.cos(2 * math.pi * t / PER)
    if t < T_SLIP:
        k = 0.1 if t < T_SLAM else 0.2
        return -1 + k * abs(math.sin(t * 23))
    if t < T_LIFT:
        return -math.cos(2 * math.pi * (t - T_OSC2) / PER)
    th_lift = -math.cos(2 * math.pi * (T_LIFT - T_OSC2) / PER)
    if t < T_GSIT2:
        return lerp(th_lift, -1, eio(seg(t, T_LIFT, T_GSIT2)))
    if t < T_GMAX:
        return held_theta(t)
    return -1.0


def held_theta(t):
    """fan in Grumpo's lap: the oscillation motor turns the head away, he twists it back."""
    def drift(t0):
        return -1 + min(1.0, 1.25 * (t - t0))
    if t < T_TW1:
        return drift(T_GSIT2)
    if t < T_TW1 + 0.12:
        v = -1 + min(1.0, 1.25 * (T_TW1 - T_GSIT2))
        return lerp(v, -1, eout(seg(t, T_TW1, T_TW1 + 0.12)))
    if t < T_TW2:
        return drift(T_TW1 + 0.12)
    if t < T_TW2 + 0.12:
        v = -1 + min(1.0, 1.25 * (T_TW2 - T_TW1 - 0.12))
        return lerp(v, -1, eout(seg(t, T_TW2, T_TW2 + 0.12)))
    v = -1 + min(1.0, 1.25 * (t - T_TW2 - 0.12))
    if t > T_GMAX - 0.12:
        v0 = -1 + 1.25 * (T_GMAX - 0.12 - T_TW2 - 0.12)
        return lerp(v0, -1, eout(seg(t, T_GMAX - 0.12, T_GMAX)))
    return v


def _speed(t):
    if t < T_SLAM:
        return 1.0
    if t < T_NSLOW:
        return lerp(1.0, 3.0, eout(seg(t, T_SLAM, T_SLAM + 0.25)))
    if t < T_GMAX:
        return lerp(3.0, 1.0, seg(t, T_NSLOW, T_NSLOW + 0.3))
    if t < T_UNPLUG:
        return lerp(1.0, 3.4, eout(seg(t, T_GMAX, T_GMAX + 0.25)))
    if t < T_FLAND:
        return 3.4 * math.exp(-(t - T_UNPLUG) * 3.2)
    return 0.0


_BL = [0.0]
for _i in range(1, int(DUR * 240) + 10):
    _BL.append(_BL[-1] + _speed(_i / 240) * 1000.0 / 240)


def blade_ang(t):
    return _BL[min(len(_BL) - 1, int(t * 240))]


FLIGHT = [(T_THRUST, (GCX, GSY)), (11.25, (470.0, 1560.0)), (11.5, (690.0, 1545.0)), (11.75, (850.0, 1450.0)),
          (11.95, (875.0, 1350.0)), (12.2, (730.0, 1300.0)), (T_LINE, (500.0, 1335.0))]


def flight_pos(t):
    p = catmull(t, FLIGHT)
    q = catmull(min(T_LINE, t + 0.02), FLIGHT)
    if t + 0.02 > T_LINE:
        q0 = catmull(T_LINE - 0.02, FLIGHT)
        ang = math.degrees(math.atan2(p[1] - q0[1], p[0] - q0[0]))
    else:
        ang = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
    return p, ang


FAN_REST = (790.0, 1622.0)


def fan_state(t, g):
    f = dict(hx=FX0, hy=FHY, rot=0.0, theta=fan_theta(t), sp=_speed(t), mode="stool", buttons=0)
    f["buttons"] = 2 if (T_SLAM <= t < T_NSLOW or T_GMAX <= t) else 0
    if t < T_LIFT:
        if T_SLAM <= t < T_NSLOW:
            f["hx"] += 3 * math.sin(t * 70)
            f["hy"] += 2 * math.cos(t * 83)
        return f
    if t < T_THRUST:
        f["mode"] = "held"
        off = (130.0, -24.0)
        tx, ty = g["x"] + off[0], g["y"] + off[1]
        p = eio(seg(t, T_LIFT, T_LIFT + 0.12))
        f["hx"], f["hy"] = lerp(FX0, tx, p), lerp(FHY, ty, p)
        f["rot"] = -6 * math.sin(math.pi * seg(t, T_LIFT, T_GSIT2))
        if t >= T_GMAX:
            f["hx"] += 3 * math.sin(t * 70)
        return f
    if t < T_LINE:
        f["mode"] = "flight"
        (gx, gy), ang = flight_pos(t)
        dx, dy = rv(150, -24, ang)
        f["hx"], f["hy"], f["rot"] = gx + dx, gy + dy, ang
        f["hx"] += 3 * math.sin(t * 70)
        return f
    if t < T_FLAND:
        f["mode"] = "fall"
        (gx, gy), ang = flight_pos(T_LINE)
        dx, dy = rv(150, -24, ang)
        sx_, sy_ = gx + dx, gy + dy
        p = seg(t, T_LINE, T_FLAND)
        f["hx"] = lerp(sx_, FAN_REST[0], p)
        f["hy"] = lerp(sy_, FAN_REST[1], p * p) - 160 * math.sin(math.pi * p) * (1 - p)
        f["rot"] = lerp(ang, 460, p)
        return f
    f["mode"] = "broken"
    f["hx"], f["hy"], f["rot"] = FAN_REST[0], FAN_REST[1], 100 + 6 * math.exp(-(t - T_FLAND) * 5) * math.sin((t - T_FLAND) * 30)
    return f


def wind_on(t, side):
    """how much of the breeze reaches the chair on this side (-1 G, +1 N) when the fan is on the stool."""
    th = fan_theta(t)
    return cl(1 - abs(th - side) / 0.7) * min(1.0, _speed(t))


# ---------------------------------------------------------------- scenery
def line_y(x, t=0.0, extra=None):
    u = (x - (LP + RP) / 2) / ((RP - LP) / 2)
    y = LINE_Y + SAG * (1 - u * u)
    return y


def background(t):
    o = [f'<rect x="-600" y="-800" width="2400" height="3400" fill="url(#hotsky)"/>']
    # sun + rays
    sx, sy = 880.0, 1060.0
    o.append(f'<circle cx="{sx}" cy="{sy}" r="300" fill="url(#hotsun)"/>')
    for k in range(12):
        a = math.radians(k * 30 + t * 12)
        r0, r1 = 120, 175 + 18 * math.sin(t * 4 + k)
        o.append(f'<path d="M{sx+r0*math.cos(a-0.06):.1f} {sy+r0*math.sin(a-0.06):.1f} L{sx+r1*math.cos(a):.1f} {sy+r1*math.sin(a):.1f} L{sx+r0*math.cos(a+0.06):.1f} {sy+r0*math.sin(a+0.06):.1f}Z" fill="#fff3b0" opacity="0.7"/>')
    o.append(f'<circle cx="{sx}" cy="{sy}" r="92" fill="#fff6c8" stroke="#ffb43a" stroke-width="6"/><circle cx="{sx}" cy="{sy}" r="74" fill="#fffbe6"/>')
    # far dry hills + trees
    o.append('<path d="M-600 1330 Q -300 1240 0 1300 Q 300 1220 600 1290 Q 900 1210 1200 1280 Q 1500 1240 1800 1300 V1500 H-600Z" fill="#e9b979"/>')
    o.append('<path d="M-600 1370 Q -200 1310 200 1360 Q 600 1300 1000 1350 Q 1400 1310 1800 1360 V1500 H-600Z" fill="#d9a35f"/>')
    for x, s in ((560, 0.8), (700, 0.6), (1040, 0.9), (1150, 0.7)):
        y = 1362
        o.append(f'<rect x="{x-5*s:.1f}" y="{y-60*s:.1f}" width="{10*s:.1f}" height="{60*s:.1f}" fill="#9a7452"/>'
                 f'<ellipse cx="{x:.1f}" cy="{y-70*s:.1f}" rx="{34*s:.1f}" ry="{26*s:.1f}" fill="#b5a24e"/>'
                 f'<ellipse cx="{x-10*s:.1f}" cy="{y-78*s:.1f}" rx="{16*s:.1f}" ry="{10*s:.1f}" fill="#c9b866"/>')
    return "".join(o)


def fence():
    o = []
    x0, x1, top = WALL_X1 - 10, 1400.0, 1400.0
    o.append(f'<rect x="{x0}" y="{top+40}" width="{x1-x0}" height="{FLOOR_TOP-top-30}" fill="#8a5530"/>')
    k = 0
    x = x0
    while x < x1:
        w = 58
        h = top + (8 if k % 2 else 0)
        o.append(f'<path d="M{x+3:.0f} {FLOOR_TOP+4:.0f} V{h+18:.0f} L{x+w/2:.0f} {h:.0f} L{x+w-3:.0f} {h+18:.0f} V{FLOOR_TOP+4:.0f}Z" fill="url(#fenceg)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
        o.append(f'<path d="M{x+14:.0f} {h+40:.0f} V{FLOOR_TOP-10:.0f}" stroke="#d9a06a" stroke-width="5" opacity="0.6"/>')
        o.append(f'<circle cx="{x+w/2:.0f}" cy="{top+70:.0f}" r="3.5" fill="{OL}"/><circle cx="{x+w/2:.0f}" cy="{FLOOR_TOP-50:.0f}" r="3.5" fill="{OL}"/>')
        x += w
        k += 1
    for yy in (top + 62, FLOOR_TOP - 58):
        o.append(f'<rect x="{x0}" y="{yy:.0f}" width="{x1-x0}" height="18" fill="#9a6036" stroke="{OL}" stroke-width="4"/>')
    # dry bush in front of the fence
    for (bx, br) in ((1000, 60), (940, 44), (1060, 40)):
        o.append(f'<circle cx="{bx}" cy="{FLOOR_TOP-br*0.6:.0f}" r="{br}" fill="#9cab4a" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<circle cx="985" cy="{FLOOR_TOP-60:.0f}" r="20" fill="#b9c75e"/>')
    return "".join(o)


def house(t):
    o = []
    x1 = WALL_X1
    o.append(f'<rect x="-600" y="1000" width="{x1+600}" height="{FLOOR_TOP-1000+6}" fill="url(#wallg)" stroke="{OL}" stroke-width="6"/>')
    # roof edge + gutter
    o.append(f'<path d="M-600 960 H{x1+40} L{x1+20} 1010 H-600Z" fill="#c4553a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    for k in range(-12, 12):
        xx = k * 44
        if xx < x1 + 20:
            o.append(f'<path d="M{xx} 968 q22 30 44 0" fill="none" stroke="#9a3a26" stroke-width="4"/>')
    o.append(f'<rect x="-600" y="1004" width="{x1+620}" height="16" rx="6" fill="#b8bcc8" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{x1-26}" y="1012" width="18" height="{FLOOR_TOP-1012}" fill="#b8bcc8" stroke="{OL}" stroke-width="5"/>')
    # plaster patches
    for (px, py, rx, ry) in ((70, 1460, 34, 16), (380, 1380, 26, 12), (-40, 1220, 30, 14), (430, 1150, 18, 9)):
        o.append(f'<ellipse cx="{px}" cy="{py}" rx="{rx}" ry="{ry}" fill="#d99a62" opacity="0.6"/>')
    o.append(f'<path d="M352 1430 l14 22 l-8 18 l12 20" fill="none" stroke="#b77a48" stroke-width="3"/>')
    # window with half-open blinds
    wx0, wy0, ww, wh = 292.0, 1090.0, 132.0, 190.0
    o.append(f'<rect x="{wx0-14}" y="{wy0-14}" width="{ww+28}" height="{wh+28}" rx="6" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{wx0}" y="{wy0}" width="{ww}" height="{wh}" fill="url(#glassg)" stroke="{OL}" stroke-width="4"/>')
    for k in range(6):
        o.append(f'<rect x="{wx0+4}" y="{wy0+6+k*14}" width="{ww-8}" height="10" rx="3" fill="#f4efe4" stroke="#b8aa90" stroke-width="2"/>')
    o.append(f'<path d="M{wx0+20} {wy0+110} l40 -16 M{wx0+70} {wy0+150} l50 -20" stroke="#fff" stroke-width="8" opacity="0.6" stroke-linecap="round"/>')
    o.append(f'<line x1="{wx0+ww/2}" y1="{wy0}" x2="{wx0+ww/2}" y2="{wy0+wh}" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{wx0-22}" y="{wy0+wh+10}" width="{ww+44}" height="16" rx="4" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    # socket
    sx, sy = SOCKET
    o.append(f'<rect x="{sx-26}" y="{sy-30}" width="52" height="60" rx="10" fill="#f6f6f2" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="{sx}" cy="{sy}" r="17" fill="#dcdcd6" stroke="{OL}" stroke-width="3"/>'
             f'<circle cx="{sx-6}" cy="{sy}" r="3" fill="{OL}"/><circle cx="{sx+6}" cy="{sy}" r="3" fill="{OL}"/>')
    return "".join(o)


def thermometer(t):
    x, y = THERMO
    lv = lerp(0.78, 0.97, seg(t, 0.0, T_POP - 0.1))
    if t >= T_POP:
        lv = 1.0
    o = [f'<rect x="{x-34}" y="{y-6}" width="68" height="232" rx="22" fill="#ffffff" stroke="{OL}" stroke-width="6"/>']
    for k in range(9):
        yy = y + 22 + k * 19
        o.append(f'<path d="M{x+8} {yy} h{16 if k%2==0 else 9}" stroke="{OL}" stroke-width="3"/>')
    # sun / snow icons at the ends
    o.append(f'<circle cx="{x+20}" cy="{y+14}" r="7" fill="#ff8a2a" stroke="{OL}" stroke-width="2.5"/>')
    o.append(f'<path d="M{x+20} {y+176} m-7 0 h14 m-7 -7 v14" stroke="#4ab0e8" stroke-width="3" stroke-linecap="round"/>')
    tube_top, tube_bot = y + 10, y + 190
    o.append(f'<rect x="{x-10}" y="{tube_top}" width="20" height="{tube_bot-tube_top}" rx="10" fill="#f0f4f8" stroke="{OL}" stroke-width="4"/>')
    hgt = (tube_bot - tube_top - 8) * lv
    wob = 2 * math.sin(t * 9)
    o.append(f'<rect x="{x-5}" y="{tube_bot-hgt+wob:.1f}" width="10" height="{hgt-wob:.1f}" rx="5" fill="#e8302a"/>')
    o.append(f'<circle cx="{x}" cy="{y+204}" r="22" fill="#e8302a" stroke="{OL}" stroke-width="5"/><circle cx="{x-7}" cy="{y+197}" r="6" fill="#ff9a8a"/>')
    if t >= T_POP:
        p = seg(t, T_POP, T_POP + 0.9)
        # cracked top + flying red blob
        o.append(f'<path d="M{x-10} {tube_top+4} l6 -10 l4 8 l6 -12 l4 14" fill="none" stroke="{OL}" stroke-width="3"/>')
        if p < 1:
            bx = x + 60 * p
            by = tube_top - 160 * math.sin(math.pi * min(1, p * 1.2)) + 60 * p
            o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{12*(1-0.4*p):.1f}" fill="#e8302a" stroke="{OL}" stroke-width="4"/>')
        o.append(impact(x, tube_top - 6, seg(t, T_POP, T_POP + 0.35), "#ffe27a"))
        o.append(impact(x, tube_top - 6, seg(t, T_POP + 0.05, T_POP + 0.45), "#ff8a5a"))
    return "".join(o)


def floor_and_soil():
    o = [f'<rect x="-600" y="{FLOOR_TOP}" width="2400" height="70" fill="url(#floorg)"/>']
    # tiles: perspective lines towards a vanishing point high above
    vx, vy = 540.0, 700.0
    for k in range(-14, 16):
        xb = 540 + k * 110
        xt = vx + (xb - vx) * (FLOOR_TOP - vy) / (1710 - vy)
        o.append(f'<line x1="{xt:.1f}" y1="{FLOOR_TOP}" x2="{xb:.1f}" y2="1710" stroke="#a85a36" stroke-width="3"/>')
    for yy in (1662, 1686):
        o.append(f'<line x1="-600" y1="{yy}" x2="1800" y2="{yy}" stroke="#a85a36" stroke-width="3"/>')
    o.append(f'<line x1="-600" y1="{FLOOR_TOP}" x2="1800" y2="{FLOOR_TOP}" stroke="{OL}" stroke-width="5"/>')
    # slab edge + soil
    o.append(f'<rect x="-600" y="1708" width="2400" height="26" fill="#b86a42" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-600" y="1734" width="2400" height="900" fill="url(#soilg)"/>')
    o.append(f'<line x1="-600" y1="1734" x2="1800" y2="1734" stroke="{OL}" stroke-width="5"/>')
    rnd = random.Random(78)
    for k in range(46):
        x = rnd.uniform(-100, 1200)
        y = rnd.uniform(1770, 2350)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(6,14):.0f}" ry="{rnd.uniform(4,8):.0f}" fill="#4a2e1a" opacity="0.55"/>')
    for (x, y, rx, ry) in ((140, 1860, 46, 28), (960, 2060, 56, 32), (520, 2190, 40, 24)):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#9a9488" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c4beb2"/>')
    # water pipe from the house
    d = "M-200 1900 H360 a40 40 0 0 1 40 40 V2400"
    o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="52"/><path d="{d}" fill="none" stroke="#8fa0b4" stroke-width="40"/>'
             '<path d="M-200 1890 H356" stroke="#c4d0de" stroke-width="7"/>')
    o.append(f'<rect x="200" y="1872" width="18" height="56" rx="4" fill="#6e7c8e" stroke="{OL}" stroke-width="4"/>')
    # sleepy worm + buried popsicle stick
    o.append(f'<path d="M700 1930 q20 -18 40 0 t40 0 t40 0" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
             f'<path d="M700 1930 q20 -18 40 0 t40 0 t40 0" fill="none" stroke="#ff9aa8" stroke-width="12" stroke-linecap="round"/>'
             f'<path d="M813 1922 q5 4 10 0" stroke="{OL}" stroke-width="3" fill="none"/>')
    o.append(f'<g transform="rotate(-24 880 1820)"><rect x="866" y="1790" width="26" height="70" rx="12" fill="#e8c890" stroke="{OL}" stroke-width="4"/></g>')
    for x in (60, 300, 620, 1000):
        o.append(f'<path d="M{x} 1736 q-10 40 6 80 q14 30 -4 60" fill="none" stroke="#3e2614" stroke-width="5" stroke-linecap="round"/>')
    return "".join(o)


def heat_haze(t):
    o = []
    for k in range(7):
        q = (t * 0.45 + k / 7) % 1
        x = 140 + k * 130 + 20 * math.sin(k * 2.3)
        y = 1640 - q * 380
        d = f"M{x:.0f} {y:.0f} " + " ".join(f"q 10 -14 0 -28" if i % 2 == 0 else "q -10 -14 0 -28" for i in range(4))
        o.append(f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="{0.35*math.sin(math.pi*q):.2f}"/>')
    return "".join(o)


def chair(cx, part, rot=0.0, pivot=None):
    """folding lawn chair. part='back' (behind sitter) or 'front'."""
    o = []
    st = "#cfd6de"
    if part == "back":
        o.append(f'<path d="M{cx-112} {SEAT+4} L{cx-104} 1440 M{cx+112} {SEAT+4} L{cx+104} 1440" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M{cx-112} {SEAT+4} L{cx-104} 1440 M{cx+112} {SEAT+4} L{cx+104} 1440" stroke="{st}" stroke-width="8" stroke-linecap="round"/>')
        cid = f"cb{int(cx)}"
        o.append(f'<clipPath id="{cid}"><path d="M{cx-104} 1446 H{cx+104} L{cx+110} {SEAT-10} H{cx-110}Z"/></clipPath>')
        stripes = "".join(f'<rect x="{cx-120+k*34}" y="1440" width="17" height="190" fill="#ffffff"/>' for k in range(8))
        o.append(f'<path d="M{cx-104} 1446 H{cx+104} L{cx+110} {SEAT-10} H{cx-110}Z" fill="#2ab0a8"/>'
                 f'<g clip-path="url(#{cid})">{stripes}</g>'
                 f'<path d="M{cx-104} 1446 H{cx+104} L{cx+110} {SEAT-10} H{cx-110}Z" fill="none" stroke="{OL}" stroke-width="5"/>')
        # back legs
        o.append(f'<path d="M{cx-100} {SEAT} L{cx-80} {GROUND} M{cx+100} {SEAT} L{cx+80} {GROUND}" stroke="{OL}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M{cx-100} {SEAT} L{cx-80} {GROUND} M{cx+100} {SEAT} L{cx+80} {GROUND}" stroke="#aab4c0" stroke-width="7" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M{cx-124} {SEAT-6} Q {cx} {SEAT+30} {cx+124} {SEAT-6} L{cx+124} {SEAT+10} Q {cx} {SEAT+44} {cx-124} {SEAT+10}Z" fill="#2ab0a8" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<path d="M{cx-124} {SEAT+2} L{cx-140} {GROUND} M{cx+124} {SEAT+2} L{cx+140} {GROUND}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M{cx-124} {SEAT+2} L{cx-140} {GROUND} M{cx+124} {SEAT+2} L{cx+140} {GROUND}" stroke="{st}" stroke-width="8" stroke-linecap="round"/>')
        o.append(f'<path d="M{cx-150} 1545 H{cx-104} M{cx+104} 1545 H{cx+150}" stroke="{OL}" stroke-width="18" stroke-linecap="round"/>'
                 f'<path d="M{cx-150} 1545 H{cx-104} M{cx+104} 1545 H{cx+150}" stroke="#f2b04a" stroke-width="10" stroke-linecap="round"/>'
                 f'<path d="M{cx-144} 1545 L{cx-128} {SEAT} M{cx+144} 1545 L{cx+128} {SEAT}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
                 f'<path d="M{cx-144} 1545 L{cx-128} {SEAT} M{cx+144} 1545 L{cx+128} {SEAT}" stroke="{st}" stroke-width="5" stroke-linecap="round"/>')
    s = "".join(o)
    if rot and pivot:
        s = f'<g transform="rotate({rot:.1f} {pivot[0]:.1f} {pivot[1]:.1f})">{s}</g>'
    return s


def stool():
    x, y = FX0, STOOL_TOP
    return (f'<path d="M{x-52} {y+10} L{x-74} {GROUND} M{x+52} {y+10} L{x+74} {GROUND} M{x} {y+14} L{x} {GROUND-6}" stroke="{OL}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M{x-52} {y+10} L{x-74} {GROUND} M{x+52} {y+10} L{x+74} {GROUND} M{x} {y+14} L{x} {GROUND-6}" stroke="#c98a52" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M{x-62} {y+62} H{x+62}" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M{x-62} {y+62} H{x+62}" stroke="#a86a3a" stroke-width="6"/>'
            f'<rect x="{x-80}" y="{y-6}" width="160" height="26" rx="12" fill="#d99a5e" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x-66} {y+2} h120" stroke="#f0c08a" stroke-width="5" stroke-linecap="round"/>')


def fan_svg(f, t, broken=False):
    th = f["theta"]
    phi = math.radians(th * 58)
    c, s = math.cos(phi), math.sin(phi)
    cs = max(c, 0.34)
    o = [f'<g transform="translate({f["hx"]:.1f} {f["hy"]:.1f}) rotate({f["rot"]:.1f})">']
    # base + buttons
    o.append(f'<path d="M-9 26 V114 M9 26 V114" stroke="{OL}" stroke-width="6"/><rect x="-9" y="26" width="18" height="90" fill="#e8ecf2"/>'
             f'<path d="M-9 26 V114 M9 26 V114" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-64" y="108" width="128" height="34" rx="14" fill="#f4f6fa" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="0" cy="110" rx="58" ry="12" fill="#ffffff" stroke="{OL}" stroke-width="4"/>')
    for k, (bx, col) in enumerate(((-28, "#5fd36a"), (0, "#ffd23a"), (28, "#ff4a3a"))):
        down = (f["buttons"] == 2 and k == 2) or (f["buttons"] == 0 and k == 0)
        yy = 128 if down else 125
        o.append(f'<circle cx="{bx}" cy="{yy}" r="9" fill="{mix_hex(col, "#000000", 0.25) if down else col}" stroke="{OL}" stroke-width="3.5"/>')
    o.append(f'<path d="M26 120 q4 -4 8 0" stroke="#fff" stroke-width="2" fill="none"/>')
    # motor housing (behind the cage, opposite the blowing side)
    mx = -s * 44
    o.append(f'<rect x="{mx-30:.1f}" y="-26" width="60" height="54" rx="22" fill="#e8ecf2" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{mx-18:.1f} -12 h36 M{mx-18:.1f} 0 h36 M{mx-18:.1f} 12 h36" stroke="#aab4c0" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<circle cx="0" cy="26" r="11" fill="#cfd6de" stroke="{OL}" stroke-width="5"/>')
    # cage + blades
    cx = s * 14
    o.append(f'<g transform="translate({cx:.1f} 0) scale({cs:.3f} 1)">')
    if not broken:
        o.append(f'<circle r="{FR}" fill="#dff4ff" fill-opacity="0.55"/>')
    sp = f["sp"]
    ang = blade_ang(t)
    bo = cl(1.15 - sp * 0.35, 0.25, 1)
    blades = "".join(f'<path d="M0 0 C 18 -20 52 -30 58 -6 C 60 10 30 14 0 0Z" fill="#4ab4e6" stroke="{OL}" stroke-width="4" transform="rotate({ang + k*120:.1f})"/>' for k in range(3))
    if broken:
        blades = ("<path d=\"M0 0 C 18 -20 52 -30 58 -6 C 60 10 30 14 0 0Z\" fill=\"#4ab4e6\" stroke=\"#221c2e\" stroke-width=\"4\" transform=\"rotate(20)\"/>"
                  "<path d=\"M0 0 C 18 -20 40 -40 44 -30 C 50 -10 30 14 0 0Z\" fill=\"#4ab4e6\" stroke=\"#221c2e\" stroke-width=\"4\" transform=\"rotate(150)\"/>")
        bo = 1
    o.append(f'<g opacity="{bo:.2f}">{blades}</g>')
    if sp > 1.2 and not broken:
        o.append(f'<circle r="{FR-8}" fill="url(#blur)" opacity="{cl((sp-1.2)/1.5):.2f}"/>')
    if not broken:
        spokes = "".join(f'<path d="M0 0 L{FR*math.cos(math.radians(k*30)):.1f} {FR*math.sin(math.radians(k*30)):.1f}" stroke="#8a96a6" stroke-width="3"/>' for k in range(12))
        o.append(spokes + f'<circle r="{FR*0.66:.1f}" fill="none" stroke="#8a96a6" stroke-width="3"/><circle r="{FR*0.36:.1f}" fill="none" stroke="#8a96a6" stroke-width="3"/>')
        o.append(f'<circle r="{FR}" fill="none" stroke="{OL}" stroke-width="7"/><circle r="{FR-4}" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.7"/>')
    o.append(f'<circle r="14" fill="#ff7a3a" stroke="{OL}" stroke-width="5"/><circle cx="-4" cy="-4" r="4" fill="#ffd0a8"/>')
    o.append('</g>')
    if not broken:
        o.append(f'<ellipse cx="{cx-FR*cs*0.45:.1f}" cy="{-FR*0.55:.1f}" rx="{10*cs:.1f}" ry="5" fill="#fff" opacity="0.8" transform="rotate(-30 {cx-FR*cs*0.45:.1f} {-FR*0.55:.1f})"/>')
    o.append('</g>')
    return "".join(o)


def cage_loose(t):
    """the fan's front grille after the crash: pops off, rolls right, spins down flat like a coin."""
    if t < T_FLAND:
        return ""
    t0 = T_FLAND
    x0, x1 = FAN_REST[0] + 40, 900.0
    if t < 13.85:
        p = seg(t, t0, 13.85)
        x = lerp(x0, x1, eout(p))
        y = GROUND - FR + 2 - (110 * math.sin(math.pi * min(1, p * 2.2)) if p < 0.45 else 0)
        rot = (x - x0) / FR * 57.3
        ry = FR
        wob = 0
    else:
        p = seg(t, 13.85, T_CAGE1)
        x = x1 + 6 * math.sin(p * 20) * (1 - p)
        ry = lerp(FR, 12, ein(p))
        y = GROUND - ry + 2
        rot = 0
        wob = 22 * (1 - p) * math.sin(p * 40)
    spokes = "".join(f'<path d="M0 0 L{FR*math.cos(math.radians(k*30)):.1f} {FR*math.sin(math.radians(k*30)):.1f}" stroke="#8a96a6" stroke-width="3"/>' for k in range(12))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({wob:.1f}) scale(1 {ry/FR:.3f}) rotate({rot:.1f})">'
            f'<circle r="{FR}" fill="#dff4ff" fill-opacity="0.4"/>{spokes}<circle r="{FR*0.66:.1f}" fill="none" stroke="#8a96a6" stroke-width="3"/>'
            f'<circle r="{FR}" fill="none" stroke="{OL}" stroke-width="7"/></g>')


def cord_svg(t, f):
    sx, sy = SOCKET
    plug = (sx, sy + 2)
    base = rv(0, 128, f["rot"])
    bx, by = f["hx"] + base[0], f["hy"] + base[1]
    o = []
    if f["mode"] == "stool":
        d = f"M{sx} {sy+16} Q {sx+4} 1660 {sx+40} 1668 L {FX0-30} 1672 Q {FX0-8} 1668 {FX0-6} {STOOL_TOP+40} L{bx:.1f} {by:.1f}"
    elif t < T_UNPLUG:
        L = math.hypot(bx - sx, by - sy)
        sag = max(0.0, 560 - L) * 0.45 + 20
        d = f"M{sx} {sy+16} Q {(sx+bx)/2:.1f} {max(sy, by)+sag:.1f} {bx:.1f} {by:.1f}"
    else:
        p = eout(seg(t, T_UNPLUG, T_UNPLUG + 0.35))
        # plug end whips from the socket to dangle below the fan
        ex = lerp(sx, bx - 30, p)
        ey = lerp(sy, by + 140, p) - 120 * math.sin(math.pi * p)
        if f["mode"] == "broken":
            ex, ey = bx - 150, GROUND - 8
        d = f"M{ex:.1f} {ey:.1f} Q {(ex+bx)/2:.1f} {max(ey, by)+30:.1f} {bx:.1f} {by:.1f}"
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="11" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#f4f4f4" stroke-width="5" stroke-linecap="round"/>')
        o.append(f'<rect x="{ex-12:.1f}" y="{ey-14:.1f}" width="24" height="28" rx="6" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{ex-5:.1f} {ey-14:.1f} v-10 M{ex+5:.1f} {ey-14:.1f} v-10" stroke="#c8a040" stroke-width="4"/>')
        return "".join(o)
    o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="11" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#f4f4f4" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<rect x="{sx-12}" y="{sy-4}" width="24" height="26" rx="6" fill="#ffffff" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def wind_fx(f, t, strength, reach=250.0):
    if strength <= 0.02 or f["mode"] in ("fall", "broken"):
        return ""
    th = f["theta"]
    dirx = th if abs(th) > 0.15 else 0.15 * (1 if th >= 0 else -1)
    ang = f["rot"]
    o = []
    n = 7 if f["sp"] > 1.5 else 5
    rate = 1.3 * max(1.0, f["sp"] * 0.9)
    for k in range(n):
        q = (t * rate + k / n) % 1
        lx = dirx * (FR * 0.7 + reach * q * (1.0 if f["sp"] < 1.5 else 1.2))
        ly = ((k % 3) - 1) * 40 + 12 * math.sin(q * 9 + k)
        L = 60 if f["sp"] < 1.5 else 95
        x0, y0 = rv(lx, ly, ang)
        x1, y1 = rv(lx + dirx * L, ly + 10 * math.sin(q * 9 + k + 1), ang)
        cx_, cy_ = rv(lx + dirx * L * 0.5, ly - 16, ang)
        op = strength * math.sin(math.pi * q) * 0.95
        w = 6 if f["sp"] < 1.5 else 9
        d = f"M{f['hx']+x0:.1f} {f['hy']+y0:.1f} Q {f['hx']+cx_:.1f} {f['hy']+cy_:.1f} {f['hx']+x1:.1f} {f['hy']+y1:.1f}"
        o.append(f'<path d="{d}" fill="none" stroke="#5aa8d0" stroke-width="{w+5}" stroke-linecap="round" opacity="{op*0.35:.2f}"/>'
                 f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w}" stroke-linecap="round" opacity="{op:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- laundry
def pin(x, y, rot=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><rect x="-6" y="-14" width="12" height="32" rx="4" fill="#e8b86a" stroke="{OL}" stroke-width="3.5"/>'
            f'<circle cx="0" cy="-2" r="3" fill="#b8b8c4" stroke="{OL}" stroke-width="2"/></g>')


def towel(x, y, rot=0.0, sw=0.0, drape=0.0):
    """hangs from top-centre (x, y). drape>0: draped over a head (curved, shorter)."""
    w, h = 130.0, 120.0
    if drape > 0:
        d = f"M{-w/2-10} {h*0.55} Q {-w/2-8} -6 0 -10 Q {w/2+8} -6 {w/2+10} {h*0.55} Q {w/4} {h*0.45} 0 {h*0.5} Q {-w/4} {h*0.45} {-w/2-10} {h*0.55}Z"
    else:
        d = f"M{-w/2} 0 H{w/2} L{w/2+sw} {h} H{-w/2+sw} Z"
    cid = f"tw{int(x)}{int(y)}"
    stripes = "".join(f'<rect x="-100" y="{-20+k*28}" width="200" height="12" fill="#ffffff"/>' for k in range(7))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><clipPath id="{cid}"><path d="{d}"/></clipPath>'
            f'<path d="{d}" fill="#3a8ae8"/><g clip-path="url(#{cid})">{stripes}</g>'
            f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')


def boxers(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<path d="M-42 0 H42 L48 52 H8 L0 26 L-8 52 H-48Z" fill="#ff5a6e" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="-42" y="-2" width="84" height="12" rx="4" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
            + heart(-24, 32, 0.35, 1, "#ffffff", "#ffffff") + heart(24, 34, 0.35, 1, "#ffffff", "#ffffff") + heart(0, 18, 0.3, 1, "#ffffff", "#ffffff") +
            '</g>')


def tshirt(x, y, rot=0.0, s=1.0, flat=0.0):
    sy = 1 - 0.55 * flat
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f} {s*sy:.2f})">'
            f'<path d="M-24 0 Q 0 14 24 0 L56 14 L46 40 L32 34 V96 H-32 V34 L-46 40 L-56 14Z" fill="#7be08a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="56" r="14" fill="#ffd23a" stroke="{OL}" stroke-width="3"/></g>')


def sock(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<path d="M-14 0 H14 V54 Q 14 62 30 66 Q 42 70 40 82 Q 36 92 20 88 L-6 80 Q -14 76 -14 66Z" fill="#ffffff" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>'
            f'<path d="M-14 10 H14 M-14 20 H14" stroke="#ff5a6e" stroke-width="5"/></g>')


# ---------------------------------------------------------------- character states
def g_state(t):
    g = dict(x=GCX, y=GSY, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), hands=[None, None],
             stars=False, seated=True, box=False, red=0.0)
    breathe = 0.012 * math.sin(t * 3.2)
    g["sx"], g["sy"] = 1 + breathe, 1 - breathe
    if t < T_GRAB:
        w = wind_on(t, -1)
        g["face"] = "ahh" if w > 0.35 else "hot"
        if w <= 0.35:
            g["sx"], g["sy"] = 1.03, 0.96
        g["look"] = (1, 0)
        if 1.55 <= t:
            g["x"] += 18 * seg(t, 1.55, T_GRAB)
            g["rot"] = 6 * seg(t, 1.55, T_GRAB)
        return g
    if t < T_SLAM:
        g["x"] += 18
        g["rot"] = 6
        g["face"] = "whistle" if t > T_GRAB + 0.12 else "hot"
        g["hands"] = [(505 + 2 * math.sin(t * 23), FHY + 6), None]
        return g
    if t < T_SLIP:
        p = seg(t, T_SLAM, T_SLIP)
        g["x"] = GCX + 18 - 34 * eout(p)
        g["rot"] = lerp(6, -16, eout(p))
        g["face"] = "gale"
        g["sx"] = 0.9 + 0.03 * math.sin(t * 50)
        g["sy"] = 1.06
        g["hands"] = [(505 + 3 * math.sin(t * 40), FHY + 6), None]
        return g
    crash = (LP + GR * 0.86, 1548.0)
    if t < T_CRASH:
        p = seg(t, T_SLIP, T_CRASH)
        g["seated"] = False
        g["x"] = lerp(GCX - 16, crash[0], ein(p) * 0.4 + p * 0.6)
        g["y"] = lerp(GSY, crash[1], p) - 70 * math.sin(math.pi * p)
        g["rot"] = lerp(-16, -320, p)
        g["face"] = "gale"
        g["sx"], g["sy"] = 0.94, 1.04
        return g
    if t < T_GBACK0:
        g["seated"] = False
        sxq, syq = squash(t, T_CRASH, 0.3, -0.25)
        g["x"] = crash[0] + 6 * seg(t, T_CRASH, T_CRASH + 0.2)
        g["y"] = lerp(crash[1], GY, eio(seg(t, T_CRASH + 0.1, T_CRASH + 0.4)))
        g["rot"] = -320 + 320 * 0 - 40 * (1 - eout(seg(t, T_CRASH, T_CRASH + 0.4)))
        g["rot"] = -40 * (1 - eout(seg(t, T_CRASH, T_CRASH + 0.45)))
        g["sx"], g["sy"] = sxq, syq
        g["face"] = "dizzy"
        g["stars"] = t < T_GBACK0 - 0.1
        g["box"] = t >= T_BOXL
        return g
    g["box"] = t < T_THRUST + 0.05
    if t < T_GBACK1:
        p = seg(t, T_GBACK0, T_GBACK1)
        g["seated"] = p > 0.85
        g["x"] = lerp(crash[0] + 6, GCX, eio(p))
        g["y"] = lerp(GY, GSY, p) - 120 * math.sin(math.pi * p)
        g["rot"] = 14 * math.sin(math.pi * p)
        g["ex"], g["look"] = "angry", (1, 0)
        return g
    if t < T_FLICK_W:
        g["sx"], g["sy"] = squash(t, T_GBACK1, 0.3, 0.2)
        blocked = (5.3 <= t < 5.85) or (6.95 <= t)
        if blocked:
            g["ex"], g["look"] = "angry", (0.3, -0.6)
            g["y"] -= 6
        else:
            g["face"] = "hot"
            g["sx"], g["sy"] = 1.03, 0.96
        return g
    if t < T_FLICK + 0.15:
        g["face"] = "smugmax"
        wind = eio(seg(t, T_FLICK_W, T_FLICK))
        hx = lerp(GCX + 90, GCX + 40, wind) if t < T_FLICK else GCX + 150
        hy = lerp(GSY + 20, GSY + 60, wind) if t < T_FLICK else GSY + 30
        g["hands"] = [None, (hx, hy)]
        g["rot"] = 6 * wind if t < T_FLICK else -6
        return g
    if t < T_GSTAND:
        w = wind_on(t, -1)
        if w > 0.3:
            g["face"] = "ahh"
        else:
            g["face"] = "hot"
            g["sx"], g["sy"] = 1.03, 0.96
        if t > 7.95:
            g["face"], g["ex"], g["look"] = None, "angry", (1, 0)
        return g
    if t < T_GAT:
        p = seg(t, T_GSTAND, T_GAT)
        g["seated"] = p < 0.15
        g["x"] = lerp(GCX, 410, eio(p))
        g["y"] = lerp(GSY, GY, p) - 90 * math.sin(math.pi * p)
        g["ex"], g["look"] = "angry", (1, 0.3)
        return g
    if t < T_LIFT:
        g["seated"] = False
        g["x"], g["y"] = 410, GY
        g["ex"], g["look"] = "angry", (1, 0.4)
        g["hands"] = [(FX0 - 14, STOOL_TOP - 30), (FX0 + 4, STOOL_TOP - 4)]
        return g
    if t < T_GSIT2:
        p = seg(t, T_LIFT, T_GSIT2)
        g["seated"] = p > 0.85
        g["x"] = lerp(410, GCX, eio(p))
        g["y"] = lerp(GY, GSY, p) - 80 * math.sin(math.pi * p)
        g["ex"], g["look"] = "smug", (1, -0.2)
        return g
    if t < T_GMAX:
        g["sx"], g["sy"] = squash(t, T_GSIT2, 0.25, 0.18)
        th = fan_theta(t)
        if th < -0.75:
            g["face"] = "ahh"
        else:
            g["face"], g["ex"], g["look"] = None, "angry", (1, 0)
        for tw in (T_TW1, T_TW2):
            if tw - 0.05 <= t < tw + 0.18:
                g["face"], g["ex"] = None, "angry"
                g["rot"] = -10 * math.sin(math.pi * seg(t, tw - 0.05, tw + 0.18))
        if t > T_GMAX - 0.3:
            g["face"] = "smugmax"
        return g
    if t < T_THRUST:
        g["face"] = "smugmax" if t < T_GMAX + 0.12 else "gale"
        if t >= T_GMAX + 0.12:
            g["sx"] = 0.92 + 0.03 * math.sin(t * 50)
            g["sy"] = 1.05
            g["rot"] = -8
        return g
    if t < T_LINE:
        (x, y), ang = flight_pos(t)
        g["seated"] = False
        g["x"], g["y"] = x, y
        g["rot"] = ang * 0.6 + 8 * math.sin(t * 20)
        g["face"] = "gale"
        g["sx"], g["sy"] = 0.95, 1.04
        return g
    g["seated"] = False
    if t < T_SNAP:
        p = eout(seg(t, T_LINE, T_SNAP))
        g["x"], g["y"] = lerp(500, 455, p), lerp(1335, 1395, p)
        g["rot"] = lerp(flight_pos(T_LINE)[1] * 0.6, -10, p)
        g["sx"], g["sy"] = 1 + 0.12 * p, 1 - 0.1 * p
        g["ex"], g["look"] = "shock", (0, -0.5)
        return g
    if t < T_GLAND:
        p = seg(t, T_SNAP, T_GLAND)
        g["x"] = lerp(455, 440, p)
        g["y"] = lerp(1395, GY + 6, ein(p)) - 40 * math.sin(math.pi * p) * (1 - p)
        g["rot"] = lerp(-10, 0, p)
        g["ex"], g["look"] = "shock", (0, 1)
        return g
    sxq, syq = squash(t, T_GLAND, 0.35, 0.3)
    g["x"], g["y"] = 440, GY + 6
    g["sx"], g["sy"] = sxq, syq
    if t < 13.95:
        g["face"], g["stars"] = "dizzy", True
    elif t < T_LOOK:
        g["face"] = "flat"
    elif t < T_POP + 0.05:
        g["face"], g["look"] = "flat", (1, 0)
    else:
        g["face"], g["ex"], g["look"] = None, "shock", (-1, -1)
        if t >= T_SIGH:
            g["face"], g["look"] = "flat", (-1, -0.5)
    if t >= T_SIGH:
        k = eout(seg(t, T_SIGH, T_SIGH + 0.35))
        g["sx"], g["sy"] = 1 + 0.08 * k, 1 - 0.08 * k
        g["y"] = GY + 6 + 8 * k
    return g


def n_surf_x(t):
    return cl(FX0 + 250 * fan_theta(t), 300, 800)


def n_state(t):
    n = dict(x=NCX, y=NSY, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0), hands=[None, None],
             stars=False, seated=True, hang=False)
    breathe = 0.012 * math.sin(t * 3.4 + 1)
    n["sx"], n["sy"] = 1 + breathe, 1 - breathe
    if t < T_NEXCL:
        w = wind_on(t, 1)
        n["face"] = "ahh" if w > 0.35 else "hot"
        if w <= 0.35:
            n["sx"], n["sy"] = 1.04, 0.95
        if t > T_GRAB + 0.1:
            n["face"], n["look"] = "frown", (-1, 0)
        return n
    if t < T_NHOP0:
        n["face"], n["look"] = "frown", (-1, 0)
        return n
    nb = (712.0, NY)
    if t < T_NHOP1:
        p = seg(t, T_NHOP0, T_NHOP1)
        n["seated"] = p < 0.2
        n["x"] = lerp(NCX, nb[0], eio(p))
        n["y"] = lerp(NSY, nb[1], p) - 110 * math.sin(math.pi * p)
        n["face"] = "sly"
        return n
    if t < T_NBACK0:
        n["seated"] = False
        n["x"], n["y"] = nb
        n["sx"], n["sy"] = squash(t, T_NHOP1, 0.25, 0.2)
        if t < T_SLAM + 0.15:
            p = seg(t, T_NHOP1 + 0.05, T_SLAM)
            n["hands"] = [(lerp(nb[0] - 80, 580, eio(p)), lerp(NY - 30, STOOL_TOP + 2 + 125 - 120, eio(p))), None]
            n["face"] = "sly"
        elif t < T_NSLOW - 0.15:
            n["face"], n["look"] = "laugh", (-1, 0)
        else:
            p = seg(t, T_NSLOW - 0.15, T_NSLOW)
            n["hands"] = [(lerp(nb[0] - 80, 522, eio(p)), lerp(NY - 30, STOOL_TOP + 7, eio(p))), None]
            n["face"] = "sly"
        return n
    if t < T_NBACK1:
        p = seg(t, T_NBACK0, T_NBACK1)
        n["seated"] = p > 0.8
        n["x"] = lerp(nb[0], NCX, eio(p))
        n["y"] = lerp(nb[1], NSY, p) - 100 * math.sin(math.pi * p)
        n["face"] = "laugh"
        return n
    if t < T_SURF0:
        n["sx"], n["sy"] = squash(t, T_NBACK1, 0.25, 0.2)
        n["face"] = "ahh"
        return n
    if t < T_FLICK:
        n["seated"] = t < T_SURF0 + 0.12
        tt = min(t, 7.25)
        tx = n_surf_x(tt)
        hop = 34 * abs(math.sin(math.pi * (tt - T_SURF0) / 0.28))
        blend = eio(seg(t, T_SURF0, T_SURF0 + 0.25))
        n["x"] = lerp(NCX, tx, blend)
        n["y"] = lerp(NSY, NY, blend) - hop * blend
        n["face"] = "ahh"
        n["rot"] = 6 * math.sin(math.pi * (tt - T_SURF0) / 0.28)
        if t >= T_FLICK_W:
            n["face"] = "ahh"
            n["x"], n["y"], n["rot"] = 300, NY, 0
        return n
    hang = (CLAMP_X, line_y(CLAMP_X) + 26 + NR * 0.92)
    n["seated"] = False
    if t < T_CLAMP:
        p = seg(t, T_FLICK, T_CLAMP)
        n["x"] = lerp(300, hang[0], p)
        n["y"] = lerp(NY, hang[1], p) - 240 * math.sin(math.pi * p)
        n["rot"] = 720 * eout(p)
        n["face"] = "wow"
        return n
    if t < T_SNAP:
        n["hang"] = True
        k = t - T_CLAMP
        sw = 26 * math.exp(-k * 1.3) * math.sin(k * 7)
        if T_LINE <= t:
            sw += -12 * math.sin(math.pi * seg(t, T_LINE, T_SNAP))
        n["rot"] = sw
        top = (CLAMP_X, line_y(CLAMP_X) + 18)
        dx, dy = rv(0, NR * 0.92 + 8, sw)
        n["x"], n["y"] = top[0] + dx, top[1] + dy
        n["sx"], n["sy"] = 0.96, 1.05
        if t < 8.6:
            n["face"] = "squish" if t < T_CLAMP + 0.2 else "sulk"
        elif t < T_THRUST:
            n["face"], n["look"] = "frown", (-1, 0.3)
        else:
            n["face"] = "wow"
            gx = g_state(t)["x"]
            n["look"] = (cl((gx - n["x"]) / 200, -1, 1), 0)
        return n
    if t < T_NLAND:
        p = seg(t, T_SNAP, T_NLAND)
        n["x"] = lerp(CLAMP_X, 640, p)
        n["y"] = lerp(line_y(CLAMP_X) + 26 + NR * 0.92, NY + 4, ein(p))
        n["rot"] = lerp(0, -30, p)
        n["face"] = "wow"
        return n
    sxq, syq = squash(t, T_NLAND, 0.3, 0.32)
    n["x"], n["y"] = 640, NY + 4
    n["sx"], n["sy"] = sxq, syq
    n["rot"] = -30 * (1 - eout(seg(t, T_NLAND, T_NLAND + 0.4)))
    if t < 14.0:
        n["face"], n["stars"] = "dizzy", True
    elif t < T_LOOK:
        n["face"] = "flat"
    elif t < T_POP + 0.05:
        n["face"], n["look"] = "flat", (-1, 0)
    else:
        n["face"], n["look"] = ("wow", (-1, -1)) if t < T_SIGH else ("flat", (-1, -0.5))
    if t >= T_SIGH:
        k = eout(seg(t, T_SIGH, T_SIGH + 0.35))
        n["sx"], n["sy"] = 1 + 0.08 * k, 1 - 0.08 * k
        n["y"] = NY + 4 + 8 * k
    return n


def g_chair_pose(t):
    """(rot, pivot) of Grumpo's chair."""
    pv = (GCX - 80, GROUND)
    if T_SLAM <= t < T_GBACK0:
        a = -14 * math.sin(math.pi * seg(t, T_SLAM + 0.3, T_CRASH + 0.2))
        return a, pv
    if t >= T_THRUST:
        p = seg(t, T_THRUST + 0.05, T_THRUST + 0.45)
        if p < 1:
            return -82 * ein(p) if p < 0.8 else -82 + 8 * math.sin((p - 0.8) * 30) * (1 - p), pv
        return -82, pv
    return 0, pv


# ---------------------------------------------------------------- drawing characters
def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    o = []
    hs = [h for h in g["hands"] if h is not None]
    o.append(arms_only(x, y, GR, hs, INK, 12))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    if g["box"]:
        bx, by = rv(0, -GR * 0.9, rot)
        o.append(boxers(x + bx, y + by + 4, rot + 180, 1.55))
    o.append(hands_only(hs, GFILL, 16))
    if g["stars"]:
        o.append(stars_ring(x, y - 140, t, 86))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    o = []
    hs = [h for h in n["hands"] if h is not None]
    o.append(arms_only(x, y, NR, hs, NS, 9))
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    o.append(hands_only(hs, NB, 13))
    if n["hang"]:
        px, py = rv(0, -NR * 0.92, rot)
        o.append(f'<g transform="translate({x+px:.1f} {y+py-6:.1f}) scale(1.7) translate({-(x+px):.1f} {-(y+py-6):.1f})">' + pin(x + px, y + py - 6, rot) + '</g>')
    if n["stars"]:
        o.append(stars_ring(x, y - 120, t, 74))
    return "".join(o)


# ---------------------------------------------------------------- clothesline + laundry
TOWEL_X, BOX_X, SOCK_X, SHIRT_X = 330.0, 210.0, 600.0, 875.0


def clothesline(t, g, n, front):
    """front=False: line + poles behind the characters; front=True: only while Grumpo is caught in it."""
    o = []
    caught = T_LINE <= t < T_SNAP
    if front != caught:
        if not front:
            o.append(poles())
        return "".join(o)
    if not front:
        o.append(poles())
    pts = []
    if t < T_SNAP:
        if caught:
            gp = (g["x"] + 12, g["y"] + 18)
            for k in range(41):
                x = LP + (RP - LP) * k / 40
                y = line_y(x)
                # V towards the caught Grumpo
                if x <= gp[0]:
                    yy = lerp(LINE_Y, gp[1], (x - LP) / (gp[0] - LP))
                else:
                    yy = lerp(gp[1], LINE_Y, (x - gp[0]) / (RP - gp[0]))
                pts.append((x, max(y, yy)))
        else:
            for k in range(41):
                x = LP + (RP - LP) * k / 40
                y = line_y(x)
                if n["hang"]:
                    y += 16 * max(0.0, 1 - abs(x - n["x"]) / 120)
                pts.append((x, y))
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#f4f4f4" stroke-width="3" stroke-linejoin="round"/>')
    else:
        p = eout(seg(t, T_SNAP, T_SNAP + 0.4))
        sw = 10 * math.exp(-(t - T_SNAP) * 2) * math.sin((t - T_SNAP) * 9)
        for (px, sgn, L) in ((LP, 1, 330.0), (RP, -1, 500.0)):
            ex = px + sgn * lerp(L, 40, p) + sw
            ey = LINE_Y + lerp(0, 330, p)
            mx = px + sgn * lerp(L * 0.5, 20, p)
            my = LINE_Y + lerp(25, 160, p)
            d = f"M{px} {LINE_Y} Q {mx:.1f} {my:.1f} {ex:.1f} {ey:.1f}"
            o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="7"/><path d="{d}" fill="none" stroke="#f4f4f4" stroke-width="3"/>')
    return "".join(o)


def poles():
    o = []
    for x in (LP, RP):
        o.append(f'<rect x="{x-11}" y="{LINE_Y-30}" width="22" height="{GROUND-LINE_Y+28}" rx="6" fill="#c8ccd6" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="{x-40}" y="{LINE_Y-26}" width="80" height="16" rx="6" fill="#c8ccd6" stroke="{OL}" stroke-width="5"/>'
                 f'<circle cx="{x}" cy="{LINE_Y}" r="7" fill="{OL}"/>'
                 f'<path d="M{x-4} {LINE_Y-20} V{GROUND-10}" stroke="#eef0f6" stroke-width="5" opacity="0.7"/>')
    return "".join(o)


def laundry(t, g, n, layer):
    """layer 'back' = hanging on the line / lying on the floor; 'front' = falling or draped over the characters."""
    o_back, o_front = [], []
    wiggle = 4 * math.sin(t * 2.6)
    shake = 0.0
    if T_CRASH <= t < T_CRASH + 0.6:
        shake = 14 * math.exp(-(t - T_CRASH) * 6) * math.sin((t - T_CRASH) * 40)
    # boxers: fall onto Grumpo's head after he crashes into the left pole (then drawn with Grumpo)
    if t < T_BOX0:
        y = line_y(BOX_X) + 10
        o_back.append(boxers(BOX_X, y, wiggle * 0.5 + shake, 1.0) + pin(BOX_X - 24, y - 4) + pin(BOX_X + 24, y - 4))
    elif t < T_BOXL:
        p = seg(t, T_BOX0, T_BOXL)
        x = lerp(BOX_X, g["x"], p) + 26 * math.sin(p * 9)
        y = lerp(line_y(BOX_X) + 10, g["y"] - GR * 0.86, p * p)
        o_front.append(boxers(x, y, 30 * math.sin(p * 8), lerp(1.0, 1.25, p)))
    elif T_THRUST + 0.05 <= t < T_THRUST + 0.9:
        p = seg(t, T_THRUST + 0.05, T_THRUST + 0.9)
        x = lerp(GCX, -120, p)
        y = lerp(GSY - GR, 1200, p)
        o_front.append(boxers(x, y, -400 * p, 1.25))
    # pins + towel / sock / shirt on the line until it snaps
    if t < T_SNAP:
        for (x, kind) in ((TOWEL_X, "towel"), (SOCK_X, "sock"), (SHIRT_X, "shirt")):
            y = line_y(x)
            if T_LINE <= t:
                gp = (g["x"] + 12, g["y"] + 18)
                if x <= gp[0]:
                    yy = lerp(LINE_Y, gp[1], (x - LP) / (gp[0] - LP))
                else:
                    yy = lerp(gp[1], LINE_Y, (x - gp[0]) / (RP - gp[0]))
                y = max(y, yy)
            sw = wiggle + shake * (1 if x < 400 else 0.3)
            if kind == "towel":
                o_back.append(towel(x, y + 4, sw * 0.4, sw) + pin(x - 50, y) + pin(x + 50, y))
            elif kind == "sock":
                o_back.append(sock(x, y + 6, sw) + pin(x, y))
            else:
                o_back.append(tshirt(x, y + 6, sw * 0.5) + pin(x - 26, y) + pin(x + 26, y))
    else:
        # towel -> drapes over Grumpo's head; sock -> lands on Nibbo's head; shirt -> floor
        p = seg(t, T_SNAP, T_GLAND + 0.15)
        if p < 1:
            x = lerp(TOWEL_X, g["x"], p)
            y = lerp(line_y(TOWEL_X), g["y"] - GR * 0.95, p * p)
            o_front.append(towel(x, y, 40 * math.sin(p * 6), 20 * math.sin(p * 9)))
        else:
            bx, by = rv(0, -GR * 0.9, g["rot"])
            k = squash(t, T_GLAND + 0.15, 0.3, 0.15)
            o_front.append(f'<g transform="translate({g["x"]+bx:.1f} {g["y"]+by:.1f}) scale({k[0]:.3f} {k[1]:.3f})">' + towel(0, 0, 0, 0, drape=1.0) + '</g>')
        p = seg(t, T_SNAP, T_NLAND + 0.2)
        if p < 1:
            x = lerp(SOCK_X, n["x"] + 6, p) + 20 * math.sin(p * 10)
            y = lerp(line_y(SOCK_X), n["y"] - NR - 30, p * p)
            o_front.append(sock(x, y, 60 * math.sin(p * 7)))
        else:
            bx, by = rv(0, -NR - 28, n["rot"])
            o_front.append(sock(n["x"] + bx + 6, n["y"] + by + 6 * n["sy"], -8 + n["rot"], 1.0))
        p = seg(t, T_SNAP, T_SNAP + 0.7)
        x = lerp(SHIRT_X, 900, p) + 30 * math.sin(p * 8)
        y = lerp(line_y(SHIRT_X), GROUND - 30, p * p)
        o_back.append(tshirt(x, y, lerp(0, -80, p), 1.0, flat=0.0))
    return "".join(o_back) if layer == "back" else "".join(o_front)


# ---------------------------------------------------------------- camera
CK = [(0.0, (545, 1445, 1.37)), (1.6, (545, 1445, 1.37)), (2.1, (470, 1465, 1.49)), (2.6, (520, 1465, 1.49)),
      (2.95, (610, 1495, 1.66)), (3.15, (600, 1495, 1.66)), (3.45, (430, 1465, 1.49)), (4.05, (390, 1465, 1.45)),
      (4.6, (480, 1455, 1.39)), (5.5, (470, 1455, 1.39)), (6.5, (560, 1445, 1.37)), (7.2, (440, 1455, 1.45)),
      (7.55, (470, 1445, 1.42)), (8.1, (560, 1415, 1.37)), (8.8, (500, 1445, 1.39)), (9.6, (500, 1465, 1.40)),
      (10.6, (480, 1465, 1.42)), (10.95, (470, 1455, 1.40)), (11.35, (545, 1445, 1.18)), (12.6, (545, 1445, 1.18)),
      (13.2, (545, 1465, 1.30)), (14.0, (590, 1495, 1.34)), (14.5, (560, 1485, 1.37)), (DUR, (560, 1490, 1.39))]


def shakes():
    return [(T_SLAM, 6, 0.25), (T_CRASH, 12, 0.35), (T_FLICK, 5, 0.2), (T_CLAMP, 6, 0.25), (T_GMAX, 5, 0.3),
            (T_THRUST, 8, 0.3), (T_UNPLUG, 6, 0.25), (T_SNAP, 8, 0.3), (T_GLAND, 15, 0.4), (T_FLAND, 8, 0.3), (T_NLAND, 7, 0.25),
            (T_POP, 4, 0.2)]


SHAKES = shakes()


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
    if T_GMAX + 0.1 <= t < T_THRUST:
        amp = max(amp, 3)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    f = fan_state(t, g)
    L = [background(t), fence(), house(t), thermometer(t), heat_haze(t)]
    L.append(clothesline(t, g, n, front=False))
    L.append(laundry(t, g, n, "back"))
    L.append(floor_and_soil())
    # shadows
    L.append(shadow(GCX, GROUND, 150, 0.9))
    L.append(shadow(NCX, GROUND, 150, 0.9))
    L.append(shadow(FX0, GROUND, 90, 0.8))
    if not g["seated"] and g["y"] > 1300:
        L.append(shadow(g["x"], GROUND, 120, cl(1 - (GY - g["y"]) / 500)))
    if not n["seated"] and not n["hang"] and n["y"] > 1300:
        L.append(shadow(n["x"], GROUND, 100, cl(1 - (NY - n["y"]) / 500)))
    grot, gpv = g_chair_pose(t)
    L.append(chair(GCX, "back", grot, gpv))
    L.append(chair(NCX, "back"))
    if g["seated"]:
        L.append(draw_grumpo(ctx, g, t))
    L.append(chair(GCX, "front", grot, gpv))
    if n["seated"]:
        L.append(draw_nibbo(ctx, n, t))
    L.append(chair(NCX, "front"))
    L.append(stool())
    L.append(cord_svg(t, f))
    if f["mode"] == "stool":
        L.append(fan_svg(f, t))
    if f["mode"] == "broken":
        L.append(fan_svg(f, t, broken=True))
        L.append(cage_loose(t))
    if not g["seated"]:
        L.append(draw_grumpo(ctx, g, t))
    if not n["seated"]:
        L.append(draw_nibbo(ctx, n, t))
    if f["mode"] in ("held", "flight", "fall"):
        L.append(fan_svg(f, t))
        if f["mode"] != "fall" and t >= T_LIFT + 0.05:
            # Grumpo's hands on the neck / base
            h1 = rv(-12, 62, f["rot"])
            h2 = rv(14, 112, f["rot"])
            hands = [(f["hx"] + h1[0], f["hy"] + h1[1]), (f["hx"] + h2[0], f["hy"] + h2[1])]
            if T_GMAX - 0.15 <= t < T_GMAX + 0.12:
                hands[1] = (f["hx"] + 28, f["hy"] + 124)
            L.append(arms_only(g["x"], g["y"], GR, hands, INK, 12))
            L.append(hands_only(hands, GFILL, 16))
    if T_LIFT <= t < T_LIFT + 0.05:
        pass
    L.append(clothesline(t, g, n, front=True))
    L.append(laundry(t, g, n, "front"))
    # wind
    if f["mode"] == "stool":
        L.append(wind_fx(f, t, 1.0, 230 if f["sp"] < 1.5 else 290))
    elif f["mode"] in ("held", "flight") and t < T_UNPLUG + 0.4:
        # in the lap it blows straight into Grumpo's face (short reach); in flight it trails behind
        L.append(wind_fx(f, t, 1.0 if t < T_UNPLUG else 1 - seg(t, T_UNPLUG, T_UNPLUG + 0.4), 150))

    FX = []
    # sweat on whoever is not in the breeze
    if g["face"] == "hot":
        FX.append(sweat(g["x"] + 100, g["y"] - 70, (t * 2.0) % 1, 0.9))
        FX.append(sweat(g["x"] - 96, g["y"] - 40, (t * 2.0 + 0.5) % 1, 0.8))
    if n["face"] == "hot":
        FX.append(sweat(n["x"] - 90, n["y"] - 60, (t * 2.2 + 0.3) % 1, 0.8))
        FX.append(sweat(n["x"] + 84, n["y"] - 40, (t * 2.2 + 0.8) % 1, 0.7))
    if t >= 13.95:
        FX.append(sweat(g["x"] + 96, g["y"] - 60, ((t - 13.95) * 1.6) % 1, 0.9))
        FX.append(sweat(n["x"] - 84, n["y"] - 50, ((t - 14.05) * 1.7) % 1, 0.8))
    FX.append(symbol(n["x"], n["y"] - NR - 80, "!", seg(t, T_NEXCL, T_NEXCL + 0.45)))
    FX.append(glint(580, STOOL_TOP + 4, seg(t, T_SLAM, T_SLAM + 0.35), 0.9))
    FX.append(impact(580, STOOL_TOP + 4, seg(t, T_SLAM, T_SLAM + 0.25), "#ffffff"))
    FX.append(impact(LP + 10, 1540, seg(t, T_CRASH, T_CRASH + 0.35)))
    if T_SLIP <= t < T_CRASH:
        FX.append(speed_lines(g["x"] + 90, g["y"], 180, 0.8))
    FX.append(glint(522, STOOL_TOP + 8, seg(t, T_NSLOW, T_NSLOW + 0.3), 0.7))
    FX.append(symbol(g["x"], g["y"] - GR - 80, "!", seg(t, 5.32, 5.8)))
    FX.append(bolt(g["x"] + 60, g["y"] - 120, n["x"] - 30, n["y"] - 110, seg(t, 7.0, T_FLICK_W + 0.1), t))
    FX.append(impact(GCX + 150, GSY + 30, seg(t, T_FLICK, T_FLICK + 0.25), "#ffffff"))
    if T_FLICK <= t < T_CLAMP:
        FX.append(speed_lines(n["x"] - 70, n["y"] + 40, 30, 0.7))
    FX.append(glint(CLAMP_X, line_y(CLAMP_X) + 12, seg(t, T_CLAMP, T_CLAMP + 0.35), 0.8))
    FX.append(symbol(g["x"] + 20, g["y"] - GR - 80, "!", seg(t, 8.0, 8.4)))
    FX.append(glint(f["hx"] + 28, f["hy"] + 126, seg(t, T_GMAX, T_GMAX + 0.3), 0.8) if f["mode"] == "held" else "")
    if T_THRUST <= t < T_LINE:
        (gx, gy), ang = flight_pos(t)
        FX.append(speed_lines(gx - 80 * math.cos(math.radians(ang)), gy - 80 * math.sin(math.radians(ang)), ang, 0.8))
    FX.append(impact(SOCKET[0], SOCKET[1], seg(t, T_UNPLUG, T_UNPLUG + 0.3), "#fff6a8"))
    if T_UNPLUG <= t < T_UNPLUG + 0.25:
        FX.append(bolt(SOCKET[0] - 30, SOCKET[1] - 40, SOCKET[0] + 40, SOCKET[1] + 20, seg(t, T_UNPLUG, T_UNPLUG + 0.25), t))
    FX.append(impact(455, 1330, seg(t, T_SNAP, T_SNAP + 0.3), "#ffffff"))
    FX.append(dust(440, GROUND, seg(t, T_GLAND, T_GLAND + 0.5), 1.4))
    FX.append(dust(640, GROUND, seg(t, T_NLAND, T_NLAND + 0.45), 1.0))
    FX.append(dust(FAN_REST[0], GROUND, seg(t, T_FLAND, T_FLAND + 0.45), 0.9))
    if f["mode"] == "broken":
        FX.append(steam_puffs(FAN_REST[0] - 20, FAN_REST[1] - 40, t, 1 - 0.5 * seg(t, T_FLAND, DUR), 3))
    FX.append(symbol(g["x"] - 20, g["y"] - GR - 110, "!", seg(t, T_POP + 0.05, T_POP + 0.6)))
    FX.append(symbol(n["x"] + 10, n["y"] - NR - 120, "!", seg(t, T_POP + 0.08, T_POP + 0.63)))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="#ff8a2a" opacity="0.06"/><rect width="{W}" height="{H}" fill="url(#vig)"/>'
           + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Heat wave, but", "ONLY 1 FAN!"))



# ---------------------------------------------------------------- sound
def build_sfx():
    # ambience: cicadas all the way through, fan hum while it runs
    for k in range(7):
        sfx(k * 2.3, "cicada", 0.35, 1.0 + 0.05 * (k % 2))
    tt = 0.0
    while tt < T_UNPLUG:
        mx = (T_SLAM <= tt < T_NSLOW) or (T_GMAX <= tt)
        sfx(tt, "fan_gale" if mx else "fan_hum", 0.8 if mx else 0.55, 1.0 if not mx else 1.05)
        tt += 0.5 if mx else 1.6
    sfx(T_UNPLUG, "wind_down", 0.9, 1.0)
    # L0 sweep: sighs as the breeze arrives
    sfx(0.05, "ahh", 0.6, 0.8)
    sfx(0.75, "ahh", 0.6, 1.5); sfx(0.8, "grumble", 0.4, 1.0)
    sfx(1.6, "ahh", 0.55, 0.85); sfx(1.62, "pant", 0.35, 1.6)
    # L1 grab + MAX
    sfx(T_GRAB, "clack", 0.8, 1.0); sfx(T_GRAB + 0.1, "strain", 0.5, 1.6)
    sfx(T_GRAB + 0.2, "whirr", 0.5, 0.8); sfx(T_GRAB + 1.0, "whirr", 0.5, 0.85)
    sfx(T_GRAB + 0.25, "innocent_whistle", 0.6, 1.0)
    sfx(T_NEXCL, "blip", 0.6, 1.5)
    sfx(T_NHOP0, "hop", 0.6, 1.4); sfx(T_NHOP1, "plop", 0.5, 1.4)
    sfx(T_NHOP1 + 0.08, "sneak", 0.5, 1.3)
    sfx(T_SLAM, "click", 1.0, 0.9); sfx(T_SLAM + 0.02, "spin_up", 0.8, 1.2)
    sfx(T_SLAM + 0.1, "blast", 0.6, 1.4)
    sfx(T_SLAM + 0.2, "flap", 0.6, 1.0); sfx(T_SLAM + 0.45, "flap", 0.6, 1.2); sfx(T_SLAM + 0.7, "yelp", 0.5, 0.8)
    sfx(T_SLIP, "whoosh", 0.9, 0.8); sfx(T_SLIP + 0.02, "yelp", 0.7, 0.9)
    sfx(T_CRASH, "metal_crash", 0.7, 1.2); sfx(T_CRASH, "bonk", 1.0, 0.8); sfx(T_CRASH + 0.1, "tweet", 0.5, 1.2)
    sfx(T_NSLOW, "click", 0.7, 1.2); sfx(T_NSLOW + 0.05, "slide_down", 0.4, 1.4)
    sfx(T_BOX0, "flutter", 0.5, 1.2); sfx(T_BOXL, "plop", 0.6, 1.0); sfx(T_BOXL + 0.15, "laugh", 0.5, 1.9)
    sfx(T_NBACK0, "hop", 0.5, 1.5); sfx(T_NBACK1, "sofa_spring", 0.5, 1.4)
    sfx(4.55, "ahh", 0.6, 1.5)
    # L2 surfing the beam
    sfx(T_GBACK0, "hop", 0.6, 0.9); sfx(T_GBACK1, "sofa_spring", 0.6, 0.9)
    k = 0
    tt = T_SURF0 + 0.28
    while tt < 7.25:
        sfx(tt, "hop", 0.4, 1.5 + 0.1 * (k % 3))
        tt += 0.28
        k += 1
    sfx(5.35, "grumble", 0.6, 1.0); sfx(5.5, "ahh", 0.5, 1.6)
    sfx(6.4, "ahh", 0.4, 1.7)
    sfx(7.05, "zap", 0.6, 1.0); sfx(7.15, "grumble", 0.6, 0.9)
    sfx(T_FLICK - 0.05, "stretch", 0.4, 1.6)
    sfx(T_FLICK, "flick", 1.0, 1.0); sfx(T_FLICK + 0.02, "boing", 0.7, 1.4); sfx(T_FLICK + 0.05, "yelp", 0.6, 1.7)
    sfx(T_FLICK + 0.1, "whoosh", 0.6, 1.4)
    sfx(T_CLAMP, "snap", 0.8, 1.6); sfx(T_CLAMP + 0.02, "sproing", 0.6, 1.3); sfx(T_CLAMP + 0.1, "squeak", 0.5, 1.5)
    sfx(7.6, "ahh", 0.6, 0.8)
    # L3 Grumpo takes the whole fan
    sfx(8.0, "blip", 0.5, 1.1)
    sfx(T_GSTAND, "hop", 0.6, 0.9); sfx(T_GAT, "plop", 0.5, 0.9)
    sfx(T_LIFT, "clank", 0.6, 1.3); sfx(T_LIFT + 0.05, "strain", 0.4, 1.4)
    sfx(T_GSIT2, "sofa_spring", 0.6, 0.85)
    sfx(T_GSIT2 + 0.1, "ahh", 0.5, 0.8)
    for tw in (T_TW1, T_TW2):
        sfx(tw - 0.35, "whirr", 0.5, 0.9)
        sfx(tw, "clack", 0.8, 0.9); sfx(tw + 0.02, "grumble", 0.5, 1.1)
    sfx(T_GMAX - 0.25, "laugh", 0.45, 0.8)
    sfx(T_GMAX, "click", 1.0, 0.8); sfx(T_GMAX + 0.02, "spin_up", 0.9, 1.0); sfx(T_GMAX + 0.12, "blast", 0.7, 1.2)
    sfx(T_GMAX + 0.15, "flap", 0.6, 0.9)
    sfx(T_THRUST, "whoosh", 1.0, 0.7); sfx(T_THRUST + 0.02, "yelp", 0.7, 0.8)
    sfx(T_THRUST + 0.15, "metal_crash", 0.5, 1.5); sfx(T_THRUST + 0.4, "clank", 0.6, 1.1)
    sfx(11.3, "zoom", 0.7, 0.9); sfx(11.75, "zoom", 0.7, 1.1); sfx(12.2, "zoom", 0.6, 1.0)
    sfx(11.6, "gasp", 0.5, 1.6)
    sfx(T_UNPLUG, "pop", 1.0, 0.8); sfx(T_UNPLUG + 0.02, "zap", 0.8, 1.2); sfx(T_UNPLUG + 0.05, "power_off", 0.6, 0.7)
    sfx(T_LINE, "stretch", 0.9, 0.8); sfx(T_LINE + 0.05, "creak", 0.5, 1.3)
    sfx(T_SNAP, "snap", 1.0, 0.9); sfx(T_SNAP + 0.01, "twang", 0.9, 0.9)
    sfx(T_SNAP + 0.05, "fall_whistle", 0.5, 1.2)
    sfx(T_GLAND, "thud", 1.1, 0.8); sfx(T_GLAND + 0.02, "squish", 0.6, 0.9)
    sfx(T_FLAND, "metal_crash", 0.9, 1.0); sfx(T_FLAND + 0.03, "clatter", 0.6, 1.2)
    sfx(T_NLAND, "plop", 0.8, 1.1); sfx(T_NLAND + 0.05, "squeak", 0.4, 1.6)
    sfx(T_GLAND + 0.17, "flutter", 0.4, 1.0); sfx(T_NLAND + 0.22, "flutter", 0.3, 1.4)
    sfx(T_GLAND + 0.2, "tweet", 0.5, 1.1)
    sfx(T_FLAND + 0.1, "coin_roll", 0.6, 0.8)
    sfx(13.85, "coin", 0.4, 0.7)
    sfx(T_CAGE1 - 0.05, "clank", 0.4, 1.4)
    sfx(T_POP - 0.3, "tick", 0.4, 1.0)
    sfx(T_POP, "cork_pop", 1.0, 1.0); sfx(T_POP + 0.03, "boing", 0.6, 1.2); sfx(T_POP + 0.05, "gasp", 0.6, 1.2)
    sfx(T_POP + 0.5, "splat", 0.5, 1.4)
    sfx(T_SIGH, "blip_down", 0.6, 0.8); sfx(T_SIGH + 0.05, "pant", 0.4, 1.0)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
