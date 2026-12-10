"""Grumpo & Nibbo — Episode 51: Only 1 Sled… but It Won't Move! (snowy sled hill, 60 fps).

Side view of a sunny snowy hilltop: a thick snow shelf ends in a cornice lip, a long steep slope runs down
to the right (pines, a little kicker bump) into a big powder pile at the bottom. ONE red sled.
'1 thing, 2 people'. Structure A (3 tries + final). Ending: they make peace and share the ride.
  0. Both slap the sled at the same moment, glare (spark).
  1. Grumpo plops on first: CRUNCH, the sled sinks into the snow — the rope jerks Nibbo face-first into the snow.
     Grumpo paddles with his hands, scoots 3 times… nothing. Nibbo giggles.
  2. Grumpo carries the sled back, bobsled-push run-up, belly-flop: the sled stops DEAD (sinks deeper) and Grumpo
     shoots off the front, plowing the snow face-first into Nibbo, who lands sitting on his head.
  3. Grumpo grabs two ski poles and pushes: the poles bend like bows… TWANG — they launch him straight up
     out of frame. He falls back onto the sled: BOOM — buried to the waist, a crack runs through the shelf.
  4. Nibbo stops laughing, hops into the hole in front of the sulking Grumpo, pats him, signals 'jump together'.
     They jump and slam down: the whole snow shelf breaks off and slides down the hill with them on it.
     Shock → joy, arms up; the kicker shatters the slab, they fly, high-five midair, plunge into the powder pile,
     pop out laughing; the sled lands on top. Grumpo points back up the hill.
Hook: "Only 1 sled, but" / "IT WON'T MOVE!". No counter.
"""
import math, sys, os, random, bisect
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS = 1080, 1920, 60
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

TOP = 1600.0       # snow surface on the hilltop
BED = 1690.0       # frozen ground under the snow shelf
LIP = 1060.0       # cornice edge
SLAB0 = 300.0      # crack line (left end of the shelf that breaks off)
SLAB_L = LIP - SLAB0
SLAB_T = BED - TOP
SLX = 200.0        # sled centre (slab local)
G_SX = 190.0       # grumpo seat x (slab local)
N_SX = 398.0       # nibbo front seat x (slab local)
POLES = (238.0, 262.0)
GSEAT = 165.0
NSEAT = 158.0
SLED_SY = 1.25

# ---------------------------------------------------------------- ground profile (bed / slope surface)
SURF = [(-1600, BED), (-400, BED), (LIP, BED), (1200, 1762), (1700, 2062), (2300, 2422), (2520, 2540), (2640, 2562),
        (2735, 2518), (2800, 2540), (3000, 2760), (3300, 2930), (3500, 2972), (4300, 2975), (6000, 2975)]


def _catmull(pts, step=6.0):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        n = max(2, int(math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / step))
        for k in range(n):
            u = k / n
            u2, u3 = u * u, u * u * u
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * u + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * u2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * u3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * u + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * u2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * u3)
            out.append((x, y))
    out.append(pts[-1])
    return out


PATH = _catmull(SURF)
PX = [p[0] for p in PATH]
PS = [0.0]
for i in range(1, len(PATH)):
    PS.append(PS[-1] + math.hypot(PATH[i][0] - PATH[i - 1][0], PATH[i][1] - PATH[i - 1][1]))


def gy(x):
    i = bisect.bisect_left(PX, x)
    i = max(1, min(len(PX) - 1, i))
    (x0, y0), (x1, y1) = PATH[i - 1], PATH[i]
    return y0 + (y1 - y0) * ((x - x0) / (x1 - x0) if x1 != x0 else 0)


def s_of_x(x):
    i = bisect.bisect_left(PX, x)
    i = max(1, min(len(PX) - 1, i))
    x0, x1 = PX[i - 1], PX[i]
    k = (x - x0) / (x1 - x0) if x1 != x0 else 0
    return PS[i - 1] + (PS[i] - PS[i - 1]) * k


def pt_s(s):
    i = bisect.bisect_left(PS, s)
    i = max(1, min(len(PS) - 1, i))
    s0, s1 = PS[i - 1], PS[i]
    k = (s - s0) / (s1 - s0) if s1 != s0 else 0
    (x0, y0), (x1, y1) = PATH[i - 1], PATH[i]
    return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k


S_B0 = s_of_x(SLAB0)
KICK_X = 2690.0

# ---------------------------------------------------------------- times
T_SLAP = 0.30
T_GLARE0, T_GLARE1 = 0.42, 1.12
T_HOP0, T_SIT1 = 1.15, 1.52
T_NFALL0, T_NFALL1 = 1.55, 1.82
T_BLISS = 1.72
T_PAD0, T_PAD1 = 2.30, 3.02
T_SC0, T_SC1 = 3.06, 3.92
T_Q = 3.95
T_NUP0, T_NUP1 = 2.92, 3.25
T_WIPE0, T_WIPE1 = 3.28, 3.62
T_GIG0, T_GIG1 = 3.95, 4.72
T_GL2 = 4.72
T_WHIS0, T_WHIS1 = 5.02, 5.62
T_OFF0, T_OFF1 = 5.02, 5.32
T_YANK0, T_YANK1 = 5.36, 5.72
T_CARRY1 = 6.52
T_DROP1 = 6.78
T_CROUCH1 = 7.02
T_RUN1 = 7.55
T_FLOP1 = 7.75
T_PLOW1 = 8.55
T_NWALK0, T_NWALK1 = 5.62, 6.3
T_NHIT = 8.42
T_NLAND = 8.9
T_RIGHT0, T_RIGHT1 = 8.98, 9.25
T_SHAKE0, T_SHAKE1 = 9.6, 9.86
T_GWIPE0, T_GWIPE1 = 9.88, 10.16
T_STOMP0, T_STOMP1 = 10.18, 10.62
T_SIT3_0, T_SIT3_1 = 10.62, 10.86
T_GRAB0, T_GRAB1 = 10.98, 11.3
T_PUSH0, T_PUSH1 = 11.34, 12.4
T_LAUNCH1 = 12.8
APEX_Y = 640.0
T_FALL0, T_IMPACT = 13.52, 13.92
T_DIZ1 = 14.75
T_NLAUGH0, T_NLAUGH1 = 14.15, 15.0
T_SOFT = 15.02
T_NHOP0, T_NHOP1 = 15.48, 15.92
T_PAT1, T_PAT2 = 16.04, 16.2
T_POINT0, T_POINT1 = 16.3, 16.62
T_GSUS = 16.5
T_GNOD = 16.82
T_JMP0, T_SLAM = 17.08, 17.55
T_SLIDE0 = 17.75
T_JOY = 18.7
T_ARMS = 19.1
ACC = 430.0


def _u(t):
    if t < T_SLIDE0:
        return 0.0
    dt = t - T_SLIDE0
    return 0.5 * ACC * dt * dt + 18 * dt


def slab_pose(u):
    b = pt_s(S_B0 + u)
    f = pt_s(S_B0 + u + SLAB_L)
    a = math.atan2(f[1] - b[1], f[0] - b[0])
    cx, cy = b[0] + SLAB_T * math.sin(a), b[1] - SLAB_T * math.cos(a)
    return cx, cy, math.degrees(a)


def _find_kick():
    t = T_SLIDE0
    while t < 30:
        cx, cy, a = slab_pose(_u(t))
        mx = cx + SLAB_L / 2 * math.cos(math.radians(a))
        if mx >= KICK_X:
            return t
        t += 1 / 240
    return 30


T_KICK = round(_find_kick(), 3)
T_FLY = 1.55
T_LAND = T_KICK + T_FLY
T_HI5 = T_KICK + 0.78
T_GPOP, T_NPOP = T_LAND + 0.5, T_LAND + 0.72
T_LOOK = T_LAND + 1.0
T_LAUGH2 = T_LAND + 1.25
T_SLEDF0, T_SLEDF1 = T_LAND + 1.45, T_LAND + 1.78
T_POINTUP = T_LAND + 2.35
T_END = T_LAND + 4.0
DUR = round(T_END, 2)

PILE_X, PILE_TOP = 4110.0, 2712.0
SLED_END = (4405.0, 2790.0)
G_LAND = (4020.0, 2790.0)
N_LAND = (4205.0, 2800.0)
G_POP = (4015.0, 2606.0)
N_POP = (4215.0, 2636.0)

EV = []


def sfx(t, name, gain=1.0, pitch=1.0):
    EV.append({"t": round(t, 3), "name": name, "gain": gain, "pitch": pitch})


# ---------------------------------------------------------------- helpers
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


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


def sink(t):
    if t < T_SIT1:
        return 0.0
    if t < T_YANK0:
        return 28 * eout(seg(t, T_SIT1, T_SIT1 + 0.12))
    if t < T_FLOP1:
        return 0.0
    if t < T_IMPACT:
        return lerp(0, 58, eout(seg(t, T_FLOP1, T_FLOP1 + 0.1)))
    if t < T_SLAM + 0.08:
        return lerp(58, 92, eout(seg(t, T_IMPACT, T_IMPACT + 0.1)))
    return lerp(92, 40, eback(seg(t, T_SLAM + 0.1, T_SLAM + 0.38)))


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#0c1430" stop-opacity="0"/><stop offset="1" stop-color="#0c1430" stop-opacity="0.28"/></radialGradient>'
    '<linearGradient id="wsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3d8fe6"/><stop offset="0.55" stop-color="#86c3f4"/><stop offset="1" stop-color="#e2f3ff"/></linearGradient>'
    '<radialGradient id="wsun"><stop offset="0.25" stop-color="#fffbe6" stop-opacity="0.95"/><stop offset="0.55" stop-color="#fff2b8" stop-opacity="0.35"/><stop offset="1" stop-color="#fff2b8" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d4e1f5"/></linearGradient>'
    '<linearGradient id="snowside" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef4fd"/><stop offset="1" stop-color="#bccde9"/></linearGradient>'
    '<linearGradient id="frozen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6a52"/><stop offset="1" stop-color="#5a4236"/></linearGradient>'
    '<linearGradient id="farmt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9bde6"/><stop offset="1" stop-color="#d6e3f7"/></linearGradient>'
)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = "#9466e0"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    if kind == "glare":
        o.append(f'<path d="M-60 14 h44 v-16 h-44z M16 14 h44 v-16 h-44z" fill="{base}"/>'
                 f'<path d="M-78 -36 L -20 -4 M78 -36 L 20 -4" fill="none" stroke="{ink}" stroke-width="19" stroke-linecap="round"/>'
                 f'<path d="M-30 80 q30 -16 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-76 -40 L -20 -10 M76 -40 L 20 -10" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "dizzy":
        o.append(cover)
        for cx in (-38, 38):
            sp = t * 400
            o.append(f'<g transform="translate({cx} 16) rotate({sp:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a7 7 0 1 1 -14 0 a11 11 0 1 1 22 0 a15 15 0 1 1 -30 0" fill="none" stroke="{ink}" stroke-width="5" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-30 74 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "bliss":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -26 Q -44 -18 -18 -14 M70 -26 Q 44 -18 18 -14" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-30 64 q30 24 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(cover + f'<path d="M-58 20 q20 -22 40 0 M18 20 q20 -22 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -34 Q -44 -48 -18 -32 M72 -34 Q 44 -48 18 -32" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-44 52 Q 0 58 44 52 Q 36 110 0 110 Q -36 110 -44 52Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-20 92 q20 -14 40 0 q-6 14 -20 14 q-14 0 -20 -14z" fill="#ff7a8a"/>'
                 '<path d="M-36 56 h72 v10 q-36 6 -72 0z" fill="#ffffff"/>')
    elif kind == "sulk":
        o.append(cover + f'<ellipse cx="-38" cy="22" rx="16" ry="14" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="22" rx="16" ry="14" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-36" cy="28" r="8" fill="{ink}"/><circle cx="36" cy="28" r="8" fill="{ink}"/>'
                 f'<path d="M-60 12 h44 v-14 h-44z M16 12 h44 v-14 h-44z" fill="{base}"/><path d="M-58 10 h40 M18 10 h40" stroke="{ink}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-70 -20 Q -44 -34 -18 -40 M70 -20 Q 44 -34 18 -40" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-24 84 q12 -14 24 -6 q12 -8 24 6" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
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
    if kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "squish":
        o.append(f'<path d="M-22 -4 l12 -4 M22 -4 l-12 -4" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(cheeks + closed + f'<path d="M-12 8 q12 20 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 '<path d="M-6 15 q6 -5 12 0 q-2 5 -6 5 q-4 0 -6 -5z" fill="#ff7a8a"/>')
    elif kind == "excited":
        o.append(eyes + cheeks + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>')
    elif kind == "happy":
        o.append(eyes + cheeks + f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "whistle":
        o.append(f'<ellipse cx="-12" cy="-9" rx="6" ry="8" fill="{d}"/><ellipse cx="16" cy="-9" rx="6" ry="8" fill="{d}"/>'
                 '<circle cx="-10" cy="-12" r="2.2" fill="#fff"/><circle cx="18" cy="-12" r="2.2" fill="#fff"/>'
                 + cheeks + f'<circle cx="6" cy="15" r="5" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "soft":
        o.append(eyes + cheeks + f'<path d="M-24 -16 l12 -6 M24 -16 l-12 -6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-7 16 q7 -5 14 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def snowpuff(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(8):
        a = math.radians(160 + k * 30)
        d = 30 + 150 * eout(p)
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.5*s - 40*p*s:.1f}" r="{(22 + 26*p)*s:.1f}" fill="#ffffff" stroke="#b8c8e2" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def chunks(x, y, p, n=12, s=1.0, seed=3, spread=(190, 350)):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = math.radians(rnd.uniform(*spread))
        v = rnd.uniform(260, 520) * s
        tt = p * 0.9
        cx = x + v * math.cos(a) * tt
        cy = y + v * math.sin(a) * tt + 900 * tt * tt
        r = rnd.uniform(12, 26) * s
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="#9fb3d4" stroke-width="4" opacity="{1 - p*0.6:.2f}"/>')
    return "".join(o)


def blocks(x, y, p, n=9, s=1.0, seed=5):
    """angular snow-slab chunks."""
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = math.radians(rnd.uniform(200, 340))
        v = rnd.uniform(300, 620) * s
        tt = p * 1.1
        cx = x + v * math.cos(a) * tt + 500 * tt
        cy = y + v * math.sin(a) * tt + 1100 * tt * tt
        w = rnd.uniform(40, 80) * s
        rot = rnd.uniform(-1, 1) * 500 * tt
        o.append(f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.1f})" opacity="{1 - p*0.5:.2f}"><path d="M{-w/2:.1f} {-w*0.35:.1f} L{w*0.3:.1f} {-w*0.5:.1f} L{w/2:.1f} {w*0.2:.1f} L{-w*0.1:.1f} {w*0.45:.1f}Z" fill="url(#snowside)" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')
    return "".join(o)


def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def zap(x0, x1, y, t, op):
    if op <= 0:
        return ""
    rnd = random.Random(int(t * 30))
    pts = []
    n = 9
    for k in range(n + 1):
        x = lerp(x0, x1, k / n)
        yy = y + (0 if k in (0, n) else rnd.uniform(-34, 34))
        pts.append(f"{x:.1f},{yy:.1f}")
    pl = " ".join(pts)
    return (f'<g opacity="{op:.2f}"><polyline points="{pl}" fill="none" stroke="{OL}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#fff36a" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/></g>')


def spray(x, y, t, op, d=1, s=1.0):
    if op <= 0:
        return ""
    o = []
    for k in range(9):
        p = (t * 3.4 + k / 9) % 1
        o.append(f'<circle cx="{x - d*(20 + 160*p)*s:.1f}" cy="{y - 90*p*s + 120*p*p*s:.1f}" r="{(14 - 7*p)*s:.1f}" fill="#ffffff" stroke="#9fb3d4" stroke-width="3" opacity="{op*(1-p):.2f}"/>')
    return "".join(o)


def stars_ring(x, y, t, r=70):
    o = []
    for k in range(3):
        a = t * 6 + k * 2.1
        o.append(star_twinkle(x + r * math.cos(a), y + 16 * math.sin(a), 0.5))
    return "".join(o)


def sweat(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    yy = y + 40 * p
    return f'<path d="M{x:.1f} {yy-26:.1f} q12 20 0 28 q-12 -8 0 -28z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1 - p*0.6:.2f}"/>'


def snow_cap(x, y, rot, s=1.0, k=1.0):
    if k <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*k:.3f})">'
            '<path d="M-96 -86 Q -104 -150 -40 -150 Q -20 -186 20 -166 Q 70 -176 84 -136 Q 112 -120 96 -86 Q 60 -100 30 -92 Q 10 -80 -16 -94 Q -50 -76 -96 -86Z" fill="url(#snowg)" stroke="#9fb3d4" stroke-width="6" stroke-linejoin="round"/>'
            '<ellipse cx="-30" cy="-140" rx="22" ry="8" fill="#ffffff"/></g>')


def snow_face(x, y, rot, k, s=GS):
    if k <= 0:
        return ""
    spots = [(-60, 60, 30), (-20, 92, 34), (30, 86, 36), (70, 54, 28), (-84, 20, 22), (88, 10, 20), (0, 116, 26), (-42, 30, 24), (40, 24, 22), (0, 44, 26)]
    n = int(math.ceil(len(spots) * k))
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    for (dx, dy, r) in spots[:n]:
        o.append(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def lip(x, y, rx, top):
    """small snow mound (rim) standing on surface y, rising to top."""
    return (f'<path d="M{x-rx:.1f} {y+2:.1f} Q {x-rx*0.8:.1f} {top:.1f} {x:.1f} {top:.1f} Q {x+rx*0.8:.1f} {top:.1f} {x+rx:.1f} {y+2:.1f}Z" fill="url(#snowg)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-rx*0.45:.1f} {top+10:.1f} Q {x:.1f} {top+2:.1f} {x+rx*0.4:.1f} {top+10:.1f}" fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>')


# ---------------------------------------------------------------- props
def sled(x, y, rot=0.0, front_only=False, sx=1.0):
    """red wooden sled; (x,y) = bottom centre of the runners; nose points right."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {SLED_SY})">']
    run = "M-176 -8 H118 Q 172 -8 176 -52 Q 179 -96 146 -98 Q 124 -98 128 -76"
    if not front_only:
        o.append(f'<path d="{run}" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="{run}" fill="none" stroke="#c9ced8" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
        for sx_ in (-130, -30, 70):
            o.append(f'<rect x="{sx_-8}" y="-40" width="16" height="32" rx="4" fill="#a8432e" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<rect x="-170" y="-58" width="300" height="24" rx="9" fill="#e8483a" stroke="{OL}" stroke-width="6"/>'
                 '<path d="M-150 -51 h260" stroke="#ff8a76" stroke-width="5" stroke-linecap="round"/>'
                 '<path d="M-90 -58 v22 M-10 -58 v22 M70 -58 v22" stroke="#b8322a" stroke-width="4"/>')
    else:
        o.append(f'<path d="M150 -8 Q 172 -8 176 -52 Q 179 -96 146 -98 Q 124 -98 128 -76" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
                 f'<path d="M150 -8 Q 172 -8 176 -52 Q 179 -96 146 -98 Q 124 -98 128 -76" fill="none" stroke="#c9ced8" stroke-width="10" stroke-linecap="round"/>'
                 '<path d="M164 -20 Q 172 -50 162 -80" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.7" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def rope(x0, y0, x1, y1, sag=30):
    mx, my = (x0 + x1) / 2, max(y0, y1) + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="#f2c04a" stroke-width="5" stroke-linecap="round" stroke-dasharray="10 6"/>')


def pole(x0, y0, x1, y1, bend=0.0, col="#2a8ad8"):
    """ski pole from tip (x0,y0) to grip (x1,y1); bend bows it."""
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    cx, cy = mx + nx * bend, my + ny * bend
    d = f"M{x0:.1f} {y0:.1f} Q {cx:.1f} {cy:.1f} {x1:.1f} {y1:.1f}"
    bx, by = lerp(x0, x1, 0.12) + nx * bend * 0.2, lerp(y0, y1, 0.12) + ny * bend * 0.2
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round"/>'
            f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="22" ry="8" fill="none" stroke="{OL}" stroke-width="5" transform="rotate({math.degrees(math.atan2(dy, dx))+90:.1f} {bx:.1f} {by:.1f})"/>'
            f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="10" fill="#2b2935" stroke="{OL}" stroke-width="4"/>')


def pine(x, y, s=1.0, far=False):
    if far:
        c = "#7d9fbc"
        return (f'<path d="M{x:.1f} {y-170*s:.1f} L{x+55*s:.1f} {y-40*s:.1f} L{x-55*s:.1f} {y-40*s:.1f}Z M{x:.1f} {y-120*s:.1f} L{x+70*s:.1f} {y:.1f} L{x-70*s:.1f} {y:.1f}Z" fill="{c}"/>'
                f'<path d="M{x:.1f} {y-170*s:.1f} L{x+22*s:.1f} {y-118*s:.1f} L{x-22*s:.1f} {y-118*s:.1f}Z" fill="#eef4fd"/>')
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">']
    o.append(f'<rect x="-13" y="-60" width="26" height="64" rx="4" fill="#7a4f33" stroke="{OL}" stroke-width="5"/>')
    tiers = [(-50, 120, 110), (-120, 96, 100), (-185, 70, 90)]
    for (yy, w, h) in tiers:
        o.append(f'<path d="M0 {yy-h} L{w} {yy} Q 0 {yy+16} {-w} {yy}Z" fill="#3f8a5a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
        o.append(f'<path d="M0 {yy-h} L{w} {yy} Q 0 {yy+16} 0 {yy+8}Z" fill="#2f7048"/>')
        o.append(f'<path d="M0 {yy-h+4} L{w*0.45:.0f} {yy-h*0.52:.0f} Q {w*0.25:.0f} {yy-h*0.42:.0f} {w*0.1:.0f} {yy-h*0.5:.0f} Q {-w*0.1:.0f} {yy-h*0.38:.0f} {-w*0.25:.0f} {yy-h*0.48:.0f} Q {-w*0.35:.0f} {yy-h*0.4:.0f} {-w*0.45:.0f} {yy-h*0.52:.0f}Z" fill="#ffffff" stroke="#9fb3d4" stroke-width="3" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def sign_post(x, y):
    icon = ('<g transform="translate(0 -6) scale(0.62)">'
            f'<path d="M-60 10 H40 Q 62 10 64 -8" fill="none" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
            f'<rect x="-56" y="-12" width="90" height="12" rx="5" fill="{OL}"/>'
            f'<circle cx="-14" cy="-38" r="22" fill="{OL}"/></g>')
    return (f'<rect x="{x-10}" y="{y-250}" width="20" height="254" rx="4" fill="#a06a3e" stroke="{OL}" stroke-width="5"/>'
            f'<g transform="translate({x} {y-250}) rotate(8)"><rect x="-80" y="-56" width="160" height="96" rx="14" fill="#c68a50" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-66" y="-44" width="132" height="72" rx="8" fill="#fff6e4" stroke="{OL}" stroke-width="4"/>{icon}'
            f'<path d="M30 -30 l26 26 M56 -4 l-4 -22 M56 -4 l-22 -4" stroke="#e8302a" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M-84 -58 Q -40 -80 0 -66 Q 40 -82 84 -58 Q 60 -50 0 -54 Q -60 -48 -84 -58Z" fill="#ffffff" stroke="#9fb3d4" stroke-width="3"/></g>')


# ---------------------------------------------------------------- world
def backdrop(cx, cy):
    """screen space, parallax."""
    o = [f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#wsky)"/>']
    o.append('<circle cx="860" cy="790" r="220" fill="url(#wsun)"/><circle cx="860" cy="790" r="64" fill="#fff8d8"/><circle cx="860" cy="790" r="50" fill="#fffcef"/>')
    px, py = -(cx - 560) * 0.05, -(cy - 1250) * 0.07
    o.append(f'<g transform="translate({px:.1f} {py:.1f})">')
    o.append('<g opacity="0.95">' + "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff"/>' for (x, y, r) in [(120, 900, 46), (170, 880, 60), (230, 905, 44), (-60, 960, 40)]) + '</g>')
    pk = [(-700, 1500), (-560, 1130), (-430, 1250), (-260, 1060), (-60, 1240), (120, 1110), (300, 1260), (470, 1050), (650, 1220),
          (820, 1120), (1000, 1260), (1180, 1080), (1380, 1250), (1560, 1140), (1760, 1300), (1900, 1500)]
    d = "M" + " L".join(f"{x} {y}" for x, y in pk) + " L1900 2400 L-700 2400Z"
    o.append(f'<path d="{d}" fill="url(#farmt)"/>')
    for i in range(1, len(pk) - 1):
        x, y = pk[i]
        if y < pk[i - 1][1] and y < pk[i + 1][1]:
            o.append(f'<path d="M{x} {y} L{x+60} {y+70} L{x+30} {y+60} L{x+8} {y+84} L{x-20} {y+60} L{x-45} {y+74}Z" fill="#ffffff"/>')
    o.append('</g>')
    px2, py2 = -(cx - 560) * 0.14, -(cy - 1250) * 0.16
    o.append(f'<g transform="translate({px2:.1f} {py2:.1f})">')
    o.append('<path d="M-900 1380 Q -600 1260 -300 1330 Q 0 1400 300 1300 Q 600 1210 900 1320 Q 1200 1420 1500 1300 Q 1800 1220 2200 1330 L2200 3000 L-900 3000Z" fill="#e4edf9"/>')
    for k, x in enumerate(range(-800, 2200, 95)):
        yy = 1330 + 50 * math.sin(x / 300.0) + 25 * math.cos(k * 1.3)
        o.append(pine(x, yy + 30, 0.55 + 0.12 * ((k * 7) % 3), far=True))
    o.append('<path d="M-900 1450 Q -500 1400 -100 1440 Q 400 1490 800 1430 Q 1300 1380 2200 1450 L2200 3000 L-900 3000Z" fill="#f2f6fd"/>')
    o.append('</g>')
    return "".join(o)


def ground_world(t):
    o = []
    # trees behind the slope
    for (x, s) in [(-520, 1.0), (-180, 0.85), (1500, 1.05), (1880, 0.9), (2250, 1.1), (3150, 0.95), (3560, 1.1), (4620, 1.05), (4900, 0.85)]:
        o.append(pine(x, gy(x) + 22, s))
    # frozen dirt cross-section below the bed / slope snow
    pts = [(x, y + (70 if x > LIP else 0)) for (x, y) in PATH if -1600 <= x <= 6000]
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " L6000 4400 L-1600 4400Z"
    o.append(f'<path d="{d}" fill="url(#frozen)" stroke="{OL}" stroke-width="5"/>')
    rnd = random.Random(8)
    for k in range(70):
        x = rnd.uniform(-1200, 5800)
        y = gy(x) + 90 + rnd.uniform(40, 700)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(9,22):.0f}" ry="{rnd.uniform(5,12):.0f}" fill="#4a362c" opacity="0.6"/>')
    for (x, dy, rx, ry) in [(-200, 260, 52, 32), (700, 330, 60, 36), (1700, 300, 48, 30), (2900, 320, 56, 34), (3900, 280, 64, 38)]:
        y = gy(x) + dy
        o.append(f'<ellipse cx="{x}" cy="{y:.0f}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    o.append(f'<path d="M180 {BED+40} q-20 60 10 110 q20 40 -10 80" fill="none" stroke="#3e2a20" stroke-width="7" stroke-linecap="round"/>')
    # slope snow layer
    sp = [(x, y) for (x, y) in PATH if LIP - 2 <= x <= 6000]
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in sp) + " " + " L".join(f"{x:.0f} {y+70:.0f}" for x, y in reversed(sp)) + "Z"
    o.append(f'<path d="{d}" fill="url(#snowside)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    d2 = "M" + " L".join(f"{x:.0f} {y+8:.0f}" for x, y in sp[::3])
    o.append(f'<path d="{d2}" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="0.9"/>')
    # sled tracks on the slope
    for x0 in (1400, 2000, 3100):
        o.append(f'<path d="M{x0} {gy(x0)+20:.0f} L{x0+160} {gy(x0+160)+20:.0f}" stroke="#c7d6ee" stroke-width="5" stroke-linecap="round"/>')
    # exposed bed under the shelf (dusting)
    o.append(f'<rect x="-1600" y="{BED-8}" width="{LIP+1600}" height="16" rx="6" fill="#f2f6fd" stroke="{OL}" stroke-width="4"/>')
    # static snow layer left of the crack
    o.append(f'<path d="M-1600 {TOP} H{SLAB0} V{BED} H-1600Z" fill="url(#snowside)"/>')
    o.append(f'<path d="M-1600 {TOP} H{SLAB0} M{SLAB0} {BED} H-1600" fill="none" stroke="{OL}" stroke-width="6"/>')
    if t >= T_SLAM:
        o.append(f'<path d="M{SLAB0} {TOP} V{BED}" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M-1600 {TOP+8} H{SLAB0-10}" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>')
    for k in range(10):
        x = -1500 + k * 180
        o.append(f'<ellipse cx="{x}" cy="{TOP+40+(k%3)*12}" rx="34" ry="6" fill="#c2d2ec" opacity="0.8"/>')
    return "".join(o)


def slab_body(t, crack):
    """slab in local coords (0..SLAB_L, 0..SLAB_T)."""
    L, T_ = SLAB_L, SLAB_T
    o = [f'<path d="M0 0 H{L-30} Q {L+22} 0 {L+18} {T_*0.45} Q {L+10} {T_} {L-40} {T_} H0Z" fill="url(#snowside)"/>',
         f'<path d="M-2 0 H{L-30} Q {L+22} 0 {L+18} {T_*0.45} Q {L+10} {T_} {L-40} {T_} H-2" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>']
    if t >= T_SLAM:
        o.append(f'<path d="M0 0 V{T_}" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M14 8 H{L-40}" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>')
    for k in range(4):
        x = 60 + k * 180
        o.append(f'<ellipse cx="{x}" cy="{40+(k%2)*14}" rx="34" ry="6" fill="#c2d2ec" opacity="0.8"/>')
    if crack > 0:
        n = 6
        pts = []
        for k in range(n + 1):
            yy = T_ * k / n * cl(crack * 1.4)
            xx = (8 if k % 2 else -6) * (1 if k else 0)
            pts.append(f"{xx:.1f},{yy:.1f}")
        o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{OL}" stroke-width="{4 + 4*cl(crack):.1f}" stroke-linejoin="round"/>')
        if crack > 0.4:
            # branch cracks
            o.append(f'<path d="M6 30 l26 10 l10 18 M-4 60 l30 -4" fill="none" stroke="{OL}" stroke-width="4" opacity="{cl((crack-0.4)*2):.2f}"/>')
    return "".join(o)


def pile(t):
    x, top = PILE_X, PILE_TOP
    base = 2975
    sq = 1.0
    if T_LAND <= t < T_LAND + 0.4:
        sq = 1 - 0.08 * math.sin(math.pi * seg(t, T_LAND, T_LAND + 0.4))
    h = (base - top) * sq
    return (f'<path d="M{x-420} {base+4} Q {x-330} {base-h*0.55:.0f} {x-200} {base-h*0.92:.0f} Q {x-60} {base-h*1.08:.0f} {x+60} {base-h:.0f} Q {x+250} {base-h*0.9:.0f} {x+330} {base-h*0.5:.0f} Q {x+390} {base-h*0.2:.0f} {x+460} {base+4}Z" '
            f'fill="url(#snowg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x-230} {base-h*0.82:.0f} Q {x-80} {base-h*1.0:.0f} {x+80} {base-h*0.93:.0f}" fill="none" stroke="#ffffff" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M{x+180} {base-h*0.55:.0f} q40 30 90 20" fill="none" stroke="#c2d2ec" stroke-width="8" stroke-linecap="round"/>')


# ---------------------------------------------------------------- characters: state
def g_state(t):
    g = dict(sp="w", x=230.0, y=TOP - GR, ex="angry", face=None, look=(1, 0), rot=0.0, sx=1.0, sy=1.0,
             hl=None, hr=None, snow=0.0, cap=0.0, red=0.0, hidden=False, poles=None)
    SY = TOP - GR
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        g["x"] = lerp(250, 300, p)
        g["rot"] = 10 * math.sin(math.pi * p)
        g["hr"] = (lerp(g["x"] + 120, 392, p), lerp(SY - 30, 1548, p))
        g["hl"] = (g["x"] - 140, SY + 20)
        return g
    if t < T_HOP0:
        g["x"] = 300
        g["hr"] = (392, 1548)
        g["hl"] = (g["x"] - 132, SY + 40)
        g["sx"], g["sy"] = squash(t, T_SLAP, 0.2, 0.1)
        if T_GLARE0 <= t < T_GLARE1:
            g["face"] = "glare"
        else:
            g["ex"] = "angry" if t < T_GLARE0 else "smug"
        return g
    if t < T_SIT1:
        p = eio(seg(t, T_HOP0, T_SIT1))
        dst = (SLAB0 + G_SX, TOP + 28 - GSEAT)
        g["x"], g["y"] = arc(p, (300, SY), dst, 190)
        g["rot"] = -18 * math.sin(math.pi * p)
        g["ex"] = "smug"
        g["hl"] = (g["x"] - 140, g["y"] - 40)
        g["hr"] = (g["x"] + 140, g["y"] - 40)
        return g
    # ---- seated (slab local) ----
    if t < T_OFF0:
        g["sp"] = "s"
        g["x"], g["y"] = G_SX, sink(t) - GSEAT
        g["sx"], g["sy"] = squash(t, T_SIT1, 0.3, 0.22)
        x, y = g["x"], g["y"]
        if t < T_PAD0:
            g["ex"], g["look"] = "smug", (1, 0)
            if t >= T_BLISS:
                g["face"] = "bliss"
                hu = eback(seg(t, T_BLISS, T_BLISS + 0.3))
                g["hl"] = (x - 92, y - 40 - 50 * hu)
                g["hr"] = (x + 92, y - 40 - 50 * hu)
            else:
                g["hl"], g["hr"] = (x - 132, y + 40), (x + 132, y + 40)
        elif t < T_PAD1:
            k = (t - T_PAD0) / (T_PAD1 - T_PAD0)
            st = abs(math.sin(k * math.pi * 3))
            g["ex"], g["look"] = "angry", (0, 0.6)
            g["hl"] = (x - 150 - 30 * st, -4 - 50 * (1 - st))
            g["hr"] = (x + 150 + 30 * st, -4 - 50 * (1 - st))
            g["rot"] = 4 * math.sin(k * math.pi * 6)
        elif t < T_SC1:
            k = (t - T_SC0) / (T_SC1 - T_SC0)
            b = abs(math.sin(k * math.pi * 3))
            g["y"] = y - 36 * b
            g["sy"] = 1 - 0.12 * (1 - b) if b < 0.3 else 1 + 0.05 * b
            g["sx"] = 2 - g["sy"]
            g["rot"] = 6 * math.sin(k * math.pi * 3)
            g["ex"], g["look"] = "angry", (1, 0)
            g["hl"] = (x - 130, g["y"] + 50)
            g["hr"] = (x + 130, g["y"] + 50)
        elif t < T_GL2:
            g["ex"], g["look"] = "suspicious", (0, 1)
            g["hl"], g["hr"] = (x - 132, y + 40), (x + 132, y + 40)
            if t > T_GIG0 + 0.1:
                g["ex"], g["look"] = "suspicious", (1, 0)
        else:
            g["face"], g["look"] = "glare", (1, 0)
            g["hl"], g["hr"] = (x - 132, y + 40), (x + 132, y + 40)
        return g
    if t < T_OFF1:
        p = eio(seg(t, T_OFF0, T_OFF1))
        st = (SLAB0 + G_SX, TOP + 28 - GSEAT)
        g["x"], g["y"] = arc(p, st, (330, SY), 120)
        g["ex"], g["look"] = "angry", (1, 0)
        g["hl"], g["hr"] = (g["x"] - 140, g["y"] - 50), (g["x"] + 140, g["y"] - 50)
        return g
    if t < T_YANK1:
        p = seg(t, T_YANK0, T_YANK1)
        g["x"] = 330
        g["rot"] = 14 * math.sin(math.pi * min(1, p * 1.3))
        g["ex"], g["look"] = "angry", (1, 0.4)
        sx_, sy_ = sled_pos(t)[:2]
        g["hl"] = (sx_ - 150, sy_ - 50)
        g["hr"] = (sx_ - 90, sy_ - 56)
        return g
    if t < T_CARRY1:
        p = seg(t, T_YANK1, T_CARRY1)
        g["x"] = lerp(330, 40, eio(p))
        g["y"] = SY - 18 * abs(math.sin(p * math.pi * 4))
        g["rot"] = 5 * math.sin(p * math.pi * 4)
        g["ex"], g["look"] = "angry", (-1, 0)
        sx_, sy_ = sled_pos(t)[:2]
        g["hl"] = (sx_ - 110, sy_ - 50)
        g["hr"] = (sx_ + 110, sy_ - 50)
        return g
    if t < T_DROP1:
        g["x"] = 40
        g["ex"], g["look"] = "smug", (1, 0)
        sx_, sy_ = sled_pos(t)[:2]
        k = seg(t, T_CARRY1, T_DROP1)
        g["hl"] = (lerp(sx_ - 110, g["x"] - 132, k), lerp(sy_ - 50, SY + 40, k))
        g["hr"] = (lerp(sx_ + 110, g["x"] + 132, k), lerp(sy_ - 50, SY + 40, k))
        return g
    if t < T_RUN1:
        sx_ = sled_pos(t)[0]
        g["x"] = sx_ - 170 - 105
        g["ex"], g["look"] = "angry", (1, 0)
        if t < T_CROUCH1:
            k = seg(t, T_DROP1, T_CROUCH1)
            g["sy"], g["sx"] = 1 - 0.14 * eout(k), 1 + 0.08 * eout(k)
            g["y"] = SY + 10 * eout(k)
            g["rot"] = 12 * eout(k)
        else:
            k = seg(t, T_CROUCH1, T_RUN1)
            g["y"] = SY - 26 * abs(math.sin(k * math.pi * 4))
            g["rot"] = 16
        g["hl"] = (sx_ - 172, TOP - 66)
        g["hr"] = (sx_ - 168, TOP - 40)
        return g
    if t < T_FLOP1:
        p = eio(seg(t, T_RUN1, T_FLOP1))
        st = (sled_pos(T_RUN1)[0] - 275, SY)
        g["x"], g["y"] = arc(p, st, (SLAB0 + G_SX, TOP - GR * 0.62), 150)
        g["rot"] = lerp(16, 78, p)
        g["ex"] = "shock"
        g["hl"] = (g["x"] - 40, g["y"] - 160)
        g["hr"] = (g["x"] + 60, g["y"] - 150)
        return g
    if t < T_RIGHT0:
        p = eout(seg(t, T_FLOP1, T_PLOW1))
        g["x"] = lerp(SLAB0 + G_SX, 725, p)
        g["y"] = TOP - GR * 0.62 + 6 * math.sin(t * 40) * (1 - p)
        g["rot"] = 78 + wob(t, T_PLOW1, 0.4, 6, 20)
        g["ex"] = "shock"
        g["snow"] = cl(p * 1.5)
        g["hl"] = (g["x"] - 30, g["y"] - 150)
        g["hr"] = (g["x"] + 70, g["y"] - 130)
        return g
    if t < T_STOMP0:
        g["x"] = 725
        if t < T_RIGHT1:
            k = eio(seg(t, T_RIGHT0, T_RIGHT1))
            g["rot"] = lerp(78, 0, k)
            g["y"] = lerp(TOP - GR * 0.62, SY, k)
        else:
            g["y"] = SY
        g["rot"] += wob(t, T_SHAKE0, T_SHAKE1 - T_SHAKE0, 12, 40)
        g["ex"], g["look"] = "angry", (0, -0.6)
        g["snow"] = 1.0 - eio(seg(t, T_GWIPE0, T_GWIPE1))
        if T_GWIPE0 <= t < T_GWIPE1:
            k = seg(t, T_GWIPE0, T_GWIPE1)
            g["hr"] = (g["x"] + 60 - 120 * math.sin(k * math.pi * 2), g["y"] + 40)
            g["hl"] = (g["x"] - 132, g["y"] + 40)
        else:
            g["hl"], g["hr"] = (g["x"] - 132, g["y"] + 40), (g["x"] + 132, g["y"] + 40)
        if t >= T_GWIPE1:
            g["look"] = (-1, 0)
        return g
    if t < T_SIT3_0:
        p = seg(t, T_STOMP0, T_STOMP1)
        g["x"] = lerp(725, 560, eio(p))
        g["y"] = SY - 20 * abs(math.sin(p * math.pi * 3))
        g["rot"] = 6 * math.sin(p * math.pi * 3)
        g["ex"], g["look"] = "angry", (-1, 0)
        g["hl"], g["hr"] = (g["x"] - 130, g["y"] + 44), (g["x"] + 130, g["y"] + 44)
        return g
    if t < T_SIT3_1:
        p = eio(seg(t, T_SIT3_0, T_SIT3_1))
        g["x"], g["y"] = arc(p, (560, SY), (SLAB0 + G_SX, TOP + 58 - GSEAT), 90)
        g["ex"] = "angry"
        g["hl"], g["hr"] = (g["x"] - 140, g["y"] - 40), (g["x"] + 140, g["y"] - 40)
        return g
    # ---- try 3: seated (slab local) ----
    if t < T_PUSH1 + 0.02:
        g["sp"] = "s"
        g["x"], g["y"] = G_SX, sink(t) - GSEAT
        g["sx"], g["sy"] = squash(t, T_SIT3_1, 0.25, 0.15)
        x, y = g["x"], g["y"]
        if t < T_GRAB0:
            g["ex"], g["look"] = "suspicious", (-1, 0.2)
            g["hl"], g["hr"] = (x - 132, y + 40), (x + 132, y + 40)
        elif t < T_GRAB1:
            k = eout(seg(t, T_GRAB0, T_GRAB1))
            g["ex"], g["look"] = "smug", (-1, 0)
            g["hl"] = (lerp(x - 132, x - 138, k), lerp(y + 40, y + 22, k) - 90 * math.sin(math.pi * k))
            g["hr"] = (lerp(x + 132, x - 116, k), lerp(y + 40, y + 52, k) - 70 * math.sin(math.pi * k))
            g["poles"] = ("hold", k)
        else:
            k = seg(t, T_PUSH0, T_PUSH1)
            g["face"] = "strain" if t >= T_PUSH0 else None
            g["ex"] = "smug"
            g["red"] = 0.55 * eio(k)
            g["rot"] = -8 * eio(min(1, k * 2)) + 2 * math.sin(t * 60) * k
            g["hl"] = (x - 138, y + 22)
            g["hr"] = (x - 116, y + 52)
            g["poles"] = ("push", k)
        return g
    if t < T_FALL0:
        g["x"] = SLAB0 + G_SX
        st_y = TOP + 58 - GSEAT
        if t < T_LAUNCH1:
            p = seg(t, T_PUSH1, T_LAUNCH1)
            g["y"] = lerp(st_y, APEX_Y, eout(p))
            g["rot"] = 540 * eout(p)
        else:
            k = seg(t, T_LAUNCH1, T_FALL0)
            g["y"] = APEX_Y - 18 * math.sin(math.pi * k)
            g["rot"] = 540 + 40 * eout(k) + 8 * math.sin(t * 30) * (1 - k)
        g["ex"], g["look"] = "shock", (0, 1)
        fl = math.sin(t * 38)
        g["hl"], g["hr"] = (g["x"] - 160, g["y"] - 40 + 50 * fl), (g["x"] + 160, g["y"] - 40 - 50 * fl)
        return g
    if t < T_IMPACT:
        p = ein(seg(t, T_FALL0, T_IMPACT))
        g["x"] = SLAB0 + G_SX
        g["y"] = lerp(APEX_Y, TOP + 92 - GSEAT, p)
        g["rot"] = 580 + 140 * p
        g["ex"] = "shock"
        g["hl"], g["hr"] = (g["x"] - 140, g["y"] - 120), (g["x"] + 140, g["y"] - 120)
        return g
    # ---- buried / final (slab local) ----
    if t < T_SLIDE0 or True:
        g["sp"] = "s"
        g["x"], g["y"] = G_SX, sink(t) - GSEAT
        x = g["x"]
        g["sx"], g["sy"] = squash(t, T_IMPACT, 0.35, 0.3)
        if t < T_DIZ1:
            g["face"] = "dizzy"
            g["hl"], g["hr"] = (x - 150, g["y"] + 10), (x + 150, g["y"] + 10)
        elif t < T_GSUS:
            g["face"] = "sulk"
            g["hl"], g["hr"] = (x - 70, g["y"] + 70), (x + 70, g["y"] + 70)
            if T_PAT1 <= t < T_PAT2 + 0.15:
                g["sy"] = 1 - 0.04 * math.sin(math.pi * seg(t, T_PAT1, T_PAT1 + 0.15)) - 0.04 * math.sin(math.pi * seg(t, T_PAT2, T_PAT2 + 0.15))
        elif t < T_GNOD:
            g["ex"], g["look"] = "suspicious", (1, 0)
            g["hl"], g["hr"] = (x - 132, g["y"] + 40), (x + 132, g["y"] + 40)
        elif t < T_JMP0:
            g["ex"], g["look"] = "smug", (1, 0)
            g["y"] += 10 * math.sin(math.pi * seg(t, T_GNOD, T_GNOD + 0.2))
            g["hl"], g["hr"] = (x - 132, g["y"] + 40), (x + 132, g["y"] + 40)
        elif t < T_SLAM:
            p = seg(t, T_JMP0, T_SLAM)
            g["y"] -= 230 * math.sin(math.pi * p) ** 0.8
            g["ex"] = "angry"
            g["hl"], g["hr"] = (x - 150, g["y"] - 100), (x + 150, g["y"] - 100)
        elif t < T_JOY:
            g["ex"], g["look"] = "shock", (1, 0)
            g["hl"], g["hr"] = (x - 140, g["y"] + 20), (x + 140, g["y"] + 20)
            g["sx"], g["sy"] = squash(t, T_SLAM, 0.3, 0.2)
        else:
            g["face"] = "laugh"
            if t >= T_ARMS and t < T_KICK:
                k = eback(seg(t, T_ARMS, T_ARMS + 0.3))
                g["hl"] = (x - 120 - 10 * k, g["y"] - 60 - 140 * k + 8 * math.sin(t * 20))
                g["hr"] = (x + 120 + 10 * k, g["y"] - 60 - 140 * k + 8 * math.sin(t * 21))
            else:
                g["hl"], g["hr"] = (x - 140, g["y"] + 20), (x + 140, g["y"] + 20)
            g["y"] += 4 * math.sin(t * 35)
        g["cap"] = 0.0
        if t < T_KICK:
            return g
    # ---- flight + pile (world) ----
    return g_late(t, g)


def rider_world(t, lx, ly):
    cx, cy, a = slab_pose(_u(t))
    ar = math.radians(a)
    return cx + lx * math.cos(ar) - ly * math.sin(ar), cy + lx * math.sin(ar) + ly * math.cos(ar), a


def flight_p(t):
    q = seg(t, T_KICK, T_LAND)
    return q + 0.08 * math.sin(2 * math.pi * q)


def g_late(t, g):
    g["sp"] = "w"
    g["face"] = None
    st = rider_world(T_KICK, G_SX, 40 - GSEAT)
    if t < T_LAND:
        p = flight_p(t)
        g["x"], g["y"] = arc(p, st[:2], G_LAND, 520)
        g["rot"] = st[2] * (1 - p) - 25 * math.sin(math.pi * p)
        g["face"] = "laugh"
        if T_HI5 - 0.3 <= t < T_HI5 + 0.35:
            k = math.sin(math.pi * seg(t, T_HI5 - 0.3, T_HI5 + 0.35))
            n = n_late_pos(t)
            mid = ((g["x"] + n[0]) / 2, min(g["y"], n[1]) - 170)
            g["hr"] = (lerp(g["x"] + 140, mid[0] - 8, k), lerp(g["y"] - 40, mid[1], k))
            g["hl"] = (g["x"] - 150, g["y"] - 120)
        else:
            g["hl"], g["hr"] = (g["x"] - 150, g["y"] - 120), (g["x"] + 150, g["y"] - 120)
        return g
    if t < T_GPOP:
        g["hidden"] = True
        g["x"], g["y"] = G_LAND
        return g
    p = eback(seg(t, T_GPOP, T_GPOP + 0.25))
    g["hl"] = g["hr"] = None
    g["sx"] = g["sy"] = 1.0
    g["x"] = G_POP[0]
    g["y"] = lerp(G_POP[1] + 160, G_POP[1], p)
    g["cap"] = 1.0
    g["rot"] = 0
    if t < T_LOOK:
        g["face"] = "dizzy"
    elif t < T_LAUGH2:
        g["ex"], g["look"] = "shock", (1, 0)
    elif t < T_POINTUP:
        g["face"] = "laugh"
        g["y"] += 6 * math.sin(t * 30)
        g["rot"] = 4 * math.sin(t * 15)
    else:
        g["face"] = "laugh"
        g["y"] += 4 * math.sin(t * 25)
        k = eback(seg(t, T_POINTUP, T_POINTUP + 0.3))
        g["hl"] = (g["x"] - 130 - 70 * k, g["y"] - 40 - 150 * k)
        g["look"] = (-1, -0.5)
    g["buried"] = True
    return g


def n_late_pos(t):
    st = rider_world(T_KICK, N_SX, 40 - NSEAT)
    p = flight_p(t)
    return arc(p, st[:2], N_LAND, 600)


def n_state(t):
    n = dict(sp="w", x=880.0, y=TOP - NR, ex=None, face="frown", look=(-1, 0), rot=0.0, sx=1.0, sy=1.0,
             hands=[], snow=0.0, cap=0.0, hidden=False, rope=False, buried=False)
    SY = TOP - NR
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        n["x"] = lerp(870, 800, p)
        n["rot"] = -10 * math.sin(math.pi * p)
        n["face"] = "frown"
        n["hands"] = [(lerp(n["x"] - 90, 728, p), lerp(SY - 20, 1540, p))]
        n["rope"] = True
        return n
    if t < T_NFALL0:
        n["x"] = 800
        n["sx"], n["sy"] = squash(t, T_SLAP, 0.2, 0.1)
        n["face"] = "frown"
        n["hands"] = [(728, 1540)]
        n["rope"] = True
        return n
    if t < T_NUP0:
        p = eout(seg(t, T_NFALL0, T_NFALL1))
        n["x"] = lerp(800, 760, p)
        n["y"] = lerp(SY, TOP - NR + 36, p)
        n["rot"] = lerp(0, -82, p)
        n["face"] = "gasp" if p < 0.7 else "squish"
        n["snow"] = 1.0 if p >= 1 else 0.0
        n["hands"] = [(n["x"] - 110, n["y"] + 30)] if p < 0.6 else [(n["x"] + 40, n["y"] - 100)]
        n["sy"] = 1 - 0.15 * math.sin(math.pi * seg(t, T_NFALL1, T_NFALL1 + 0.2))
        n["rope"] = p < 0.6
        return n
    if t < T_WIPE0:
        p = eio(seg(t, T_NUP0, T_NUP1))
        n["x"] = 760
        n["y"] = lerp(TOP - NR + 36, SY, p)
        n["rot"] = lerp(-82, 0, p)
        n["face"], n["snow"] = "squish", 1.0
        return n
    if t < T_GIG0:
        n["x"] = 760
        if t < T_WIPE1:
            k = seg(t, T_WIPE0, T_WIPE1)
            n["face"] = "squish"
            n["snow"] = 1 - eio(k)
            n["hands"] = [(n["x"] + 60 - 120 * math.sin(k * math.pi * 2), n["y"])]
        else:
            n["face"], n["look"] = "happy", (-1, 0)
        return n
    if t < T_GL2:
        n["x"] = 760
        k = t - T_GIG0
        n["face"] = "laugh"
        n["sy"] = 1 + 0.06 * math.sin(k * 40)
        n["sx"] = 2 - n["sy"]
        n["rot"] = 4 * math.sin(k * 20)
        n["hands"] = [(n["x"] - 10, n["y"] + 34)]
        return n
    if t < T_NWALK0:
        n["x"] = 760
        if t < T_WHIS0:
            n["face"], n["look"] = "gasp", (-1, 0)
            n["sx"], n["sy"] = squash(t, T_GL2, 0.15, -0.12)
        else:
            n["face"] = "whistle"
            n["rot"] = 6 * math.sin((t - T_WHIS0) * 8)
            n["hands"] = [(n["x"] - 70, n["y"] + 70), (n["x"] + 70, n["y"] + 70)]
        return n
    if t < T_NHIT:
        if t < T_NWALK1:
            p = seg(t, T_NWALK0, T_NWALK1)
            n["x"] = lerp(760, 945, eio(p))
            n["y"] = SY - 22 * abs(math.sin(p * math.pi * 3))
            n["face"] = "whistle"
        else:
            n["x"] = 945
            n["face"], n["look"] = "happy", (-1, 0)
            if t > T_FLOP1 - 0.1:
                n["face"] = "gasp"
                n["sx"], n["sy"] = squash(t, T_FLOP1 - 0.1, 0.2, -0.15)
        return n
    if t < T_NLAND:
        p = eio(seg(t, T_NHIT, T_NLAND))
        dst = (725, TOP - GR * 0.62 - 120 - NR * 0.7)
        n["x"], n["y"] = arc(p, (945, SY), dst, 330)
        n["rot"] = -360 * p
        n["face"] = "gasp"
        n["hands"] = [(n["x"] - 120, n["y"] - 60), (n["x"] + 120, n["y"] - 60)]
        return n
    if t < T_SHAKE1:
        g = g_state(t)
        n["x"] = g["x"] + 4
        n["y"] = g["y"] - GR - NR + 26
        n["rot"] = g["rot"] * 1.3
        n["face"] = "laugh" if t > T_RIGHT1 else "gasp"
        n["sx"], n["sy"] = squash(t, T_NLAND, 0.25, 0.25)
        if t > T_RIGHT1:
            n["sy"] = 1 + 0.05 * math.sin(t * 40)
            n["hands"] = [(n["x"] - 10, n["y"] + 34)]
        return n
    if t < T_SHAKE1 + 0.3:
        p = eio(seg(t, T_SHAKE1, T_SHAKE1 + 0.3))
        g = g_state(T_SHAKE1)
        n["x"], n["y"] = arc(p, (g["x"] + 4, g["y"] - GR - NR + 26), (935, SY), 80)
        n["rot"] = 200 * p
        n["face"] = "gasp"
        return n
    if t < T_NHOP0:
        n["x"] = 935
        n["sx"], n["sy"] = squash(t, T_SHAKE1 + 0.3, 0.25, 0.2)
        n["face"], n["look"] = "happy", (-1, 0)
        if T_GRAB0 <= t < T_PUSH1:
            n["face"], n["look"] = "excited", (-1, 0)
        if T_PUSH1 <= t < T_IMPACT:
            n["face"], n["look"] = "gasp", (-0.6, -1)
            n["y"] = SY - 10 * math.sin(math.pi * seg(t, T_PUSH1, T_PUSH1 + 0.2))
        if T_IMPACT <= t < T_NLAUGH0:
            n["face"] = "gasp"
            n["y"] = SY - 60 * math.sin(math.pi * seg(t, T_IMPACT, T_NLAUGH0))
        if T_NLAUGH0 <= t < T_NLAUGH1:
            k = t - T_NLAUGH0
            n["face"] = "laugh"
            n["rot"] = -28 * math.sin(k * 9)
            n["y"] = SY + 6 * math.sin(k * 30)
            n["hands"] = [(n["x"] - 30, n["y"] + 50), (n["x"] + 30, n["y"] + 50)]
        if t >= T_SOFT:
            n["face"], n["look"] = "soft", (-1, 0.2)
            n["rot"] = 0
        return n
    if t < T_NHOP1:
        p = eio(seg(t, T_NHOP0, T_NHOP1))
        dst = (SLAB0 + N_SX, TOP + 92 - NSEAT)
        n["x"], n["y"] = arc(p, (935, SY), dst, 220)
        n["rot"] = -20 * math.sin(math.pi * p)
        n["face"] = "happy"
        n["hands"] = [(n["x"] - 110, n["y"] - 60), (n["x"] + 110, n["y"] - 60)]
        return n
    if t < T_KICK:
        n["sp"] = "s"
        n["x"], n["y"] = N_SX, sink(t) - NSEAT
        x = n["x"]
        n["sx"], n["sy"] = squash(t, T_NHOP1, 0.25, 0.2)
        if t < T_JMP0:
            n["face"], n["look"] = "excited", (-1, 0)
            pats = [T_PAT1, T_PAT2]
            hx = x - 95
            for tp in pats:
                if tp <= t < tp + 0.15:
                    hx = x - 95 - 50 * math.sin(math.pi * seg(t, tp, tp + 0.15))
            if t < T_POINT0:
                n["hands"] = [(hx, n["y"] - 30)]
            else:
                n["face"] = "happy"
                n["hands"] = [(x + 30, n["y"] - 170)]
                n["y"] -= 26 * abs(math.sin(math.pi * seg(t, T_POINT0, T_POINT1) * 2))
        elif t < T_SLAM:
            p = seg(t, T_JMP0, T_SLAM)
            n["y"] -= 230 * math.sin(math.pi * p) ** 0.8
            n["face"] = "excited"
            n["hands"] = [(x - 100, n["y"] - 100), (x + 100, n["y"] - 100)]
        elif t < T_JOY:
            n["face"], n["look"] = "gasp", (1, 0)
            n["hands"] = [(x - 110, n["y"] + 20), (x + 110, n["y"] + 20)]
            n["sx"], n["sy"] = squash(t, T_SLAM, 0.3, 0.2)
        else:
            n["face"] = "laugh"
            if t >= T_ARMS:
                k = eback(seg(t, T_ARMS, T_ARMS + 0.3))
                n["hands"] = [(x - 90, n["y"] - 40 - 120 * k + 8 * math.sin(t * 22)), (x + 90, n["y"] - 40 - 120 * k + 8 * math.sin(t * 19))]
            n["y"] += 4 * math.sin(t * 33)
        return n
    # flight + pile
    if t < T_LAND:
        p = flight_p(t)
        n["x"], n["y"] = n_late_pos(t)
        n["rot"] = 20 * math.sin(math.pi * p)
        n["face"] = "laugh"
        if T_HI5 - 0.3 <= t < T_HI5 + 0.35:
            k = math.sin(math.pi * seg(t, T_HI5 - 0.3, T_HI5 + 0.35))
            g = g_state(t)
            mid = ((g["x"] + n["x"]) / 2, min(g["y"], n["y"]) - 170)
            n["hands"] = [(lerp(n["x"] - 110, mid[0] + 8, k), lerp(n["y"] - 40, mid[1], k)), (n["x"] + 120, n["y"] - 100)]
        else:
            n["hands"] = [(n["x"] - 120, n["y"] - 100), (n["x"] + 120, n["y"] - 100)]
        return n
    if t < T_NPOP:
        n["hidden"] = True
        return n
    p = eback(seg(t, T_NPOP, T_NPOP + 0.25))
    n["x"] = N_POP[0]
    n["y"] = lerp(N_POP[1] + 150, N_POP[1], p)
    n["cap"] = 1.0
    n["buried"] = True
    if t < T_LOOK:
        n["face"], n["look"] = "gasp", (0, 0)
    elif t < T_LAUGH2:
        n["face"], n["look"] = "excited", (-1, 0)
    elif t < T_POINTUP + 0.2:
        n["face"] = "laugh"
        n["y"] += 6 * math.sin(t * 32)
        n["rot"] = -5 * math.sin(t * 14)
    else:
        n["face"], n["look"] = "excited", (-1, -0.5)
        n["y"] -= 70 * abs(math.sin((t - T_POINTUP - 0.2) * 7))
        n["hands"] = [(n["x"] - 90, n["y"] - 130), (n["x"] + 90, n["y"] - 130)]
    return n


def sled_pos(t):
    """returns (x, y, rot, mode) ; mode 's' => slab-local, 'w' => world."""
    if t < T_YANK0:
        return SLX, sink(t), 0.0, "s"
    if t < T_YANK1:
        p = eio(seg(t, T_YANK0, T_YANK1))
        st = (SLAB0 + SLX, TOP + 28)
        dst = (330, TOP - GR - GR - 40)
        x, y = arc(p, st, dst, 60)
        return x, y, -20 * math.sin(math.pi * p), "w"
    if t < T_CARRY1:
        p = seg(t, T_YANK1, T_CARRY1)
        gx_ = lerp(330, 40, eio(p))
        gy_ = TOP - GR - 18 * abs(math.sin(p * math.pi * 4))
        return gx_, gy_ - GR - 40, 3 * math.sin(t * 12), "w"
    if t < T_DROP1:
        p = eio(seg(t, T_CARRY1, T_DROP1))
        x, y = arc(p, (40, TOP - GR * 2 - 40), (300, TOP), 60)
        return x, y, 0.0, "w"
    if t < T_CROUCH1:
        return 300, TOP, 0.0, "w"
    if t < T_RUN1:
        p = seg(t, T_CROUCH1, T_RUN1)
        return lerp(300, 470, p * p), TOP, 0.0, "w"
    if t < T_FLOP1:
        p = eout(seg(t, T_RUN1, T_FLOP1))
        return lerp(470, SLAB0 + SLX, p), TOP, 0.0, "w"
    if t < T_KICK:
        return SLX, sink(t), 0.0, "s"
    # flies off, comes back down onto the pile
    st = rider_world(T_KICK, SLX, 40)
    if t < T_KICK + 1.0:
        p = seg(t, T_KICK, T_KICK + 1.0)
        x, y = arc(p, st[:2], (st[0] + 900, st[1] - 400), 900)
        return x, y, st[2] - 520 * p, "w"
    if t < T_SLEDF0:
        return 0, -9000, 0, "hide"
    p = ein(seg(t, T_SLEDF0, T_SLEDF1))
    rot = -72 + 360 * (1 - p) + wob(t, T_SLEDF1, 0.5, 8, 30)
    return SLED_END[0], lerp(SLED_END[1] - 1300, SLED_END[1], p), rot, "w"


# ---------------------------------------------------------------- drawing characters
def draw_grumpo(ctx, g, t):
    if g.get("hidden"):
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    o = []
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g.get("red", 0.0), "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    o.append(snow_face(x, y, rot, g.get("snow", 0)))
    o.append(snow_cap(x, y, rot, GS, g.get("cap", 0)))
    return "".join(o)


def g_arms(g):
    if g.get("hidden"):
        return ""
    o = []
    gx, gy_ = g["x"], g["y"]
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        if hp[1] < gy_ - 60:
            o.append(arm(gx + side * GR * 0.72, gy_ - 46, hp[0], hp[1], INK, 12, -10))
        else:
            o.append(arm(gx + side * GR * 0.86, gy_ + 30, hp[0], hp[1], INK, 12, 14))
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is not None:
            o.append(hand(hp[0], hp[1], GFILL, 16))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if n.get("hidden"):
        return ""
    x, y, rot = n["x"], n["y"], n["rot"]
    o = []
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex or "none", rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n.get("snow", 0) > 0:
        k = n["snow"]
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})" opacity="{cl(k*1.4):.2f}">'
                 '<circle cx="-30" cy="0" r="30" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/><circle cx="20" cy="18" r="34" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/>'
                 '<circle cx="34" cy="-22" r="24" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/><circle cx="-6" cy="38" r="22" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/></g>')
    if n.get("cap", 0) > 0:
        o.append(snow_cap(x, y + 30, rot, 0.78, n["cap"]))
    return "".join(o)


def n_arms(n):
    if n.get("hidden") or not n["hands"]:
        return ""
    o = []
    for (hx, hy) in n["hands"]:
        side = -1 if hx < n["x"] else 1
        o.append(arm(n["x"] + side * NR * 0.8, n["y"] + 10, hx, hy, NS, 9, -6 if hy < n["y"] else 10))
    for (hx, hy) in n["hands"]:
        o.append(hand(hx, hy, NB, 13))
    return "".join(o)


def poles_svg(t, g, local):
    """ski poles: planted (world) / held / pushing (slab local) / sprung / lying."""
    if t < T_GRAB0 or (g.get("poles") is None and t < T_PUSH1):
        return "", (pole(POLES[0], TOP + 6, POLES[0] + 18, TOP - 230, 0, "#2a8ad8") + pole(POLES[1], TOP + 6, POLES[1] - 10, TOP - 236, 0, "#e8483a"))
    if t < T_PUSH1 + 0.02:
        kind, k = g["poles"]
        hl, hr = g["hl"], g["hr"]
        if kind == "hold":
            # poles pulled out and swung into place
            tip0 = (lerp(POLES[0] - SLAB0, -38, k), lerp(6, 0, k))
            tip1 = (lerp(POLES[1] - SLAB0, -6, k), lerp(6, 0, k))
            return (pole(tip0[0], tip0[1], hl[0], hl[1], 0, "#2a8ad8") + pole(tip1[0], tip1[1], hr[0], hr[1], 0, "#e8483a")), ""
        b = 60 * eio(k) + 6 * math.sin(t * 50) * k
        return (pole(82 - 120, 0, hl[0], hl[1], b, "#2a8ad8") + pole(104 - 110, 0, hr[0], hr[1], b * 0.9, "#e8483a")), ""
    # sprung: vibrate then fall flat on the static snow (world)
    k = seg(t, T_PUSH1, T_PUSH1 + 0.6)
    vib = 40 * math.sin((t - T_PUSH1) * 45) * (1 - k)
    ang = lerp(-60, 0, eout(k))
    o = []
    for (bx, col, dl) in ((120.0, "#2a8ad8", 0), (200.0, "#e8483a", 14)):
        a = math.radians(ang - dl * (1 - k))
        L = 236
        x1, y1 = bx + L * math.cos(a), TOP - 6 + L * math.sin(a) - 6
        o.append(pole(bx, TOP - 6, x1, y1, vib, col))
    return "", "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (565, 1255, 1.29)), (1.2, (570, 1255, 1.32)), (1.8, (585, 1262, 1.38)), (2.5, (520, 1268, 1.52)),
      (3.9, (540, 1268, 1.52)), (4.4, (620, 1262, 1.42)), (5.0, (570, 1258, 1.36)), (5.7, (420, 1255, 1.34)), (6.6, (300, 1255, 1.32)),
      (7.1, (330, 1255, 1.32)), (7.7, (560, 1255, 1.34)), (8.6, (760, 1250, 1.36)), (9.6, (760, 1250, 1.42)),
      (10.3, (600, 1258, 1.36)), (11.0, (470, 1268, 1.48)), (12.38, (480, 1272, 1.56)), (12.75, (560, 950, 1.04)),
      (13.5, (560, 950, 1.04)), (13.85, (560, 1262, 1.36)), (14.9, (650, 1265, 1.40)), (15.5, (620, 1265, 1.40)),
      (16.6, (580, 1272, 1.50)), (17.5, (600, 1265, 1.40))]
SHAKES = [(T_SLAP, 7, 0.2), (T_SIT1, 10, 0.3), (T_NFALL1, 5, 0.2), (T_FLOP1, 14, 0.35), (T_NHIT, 8, 0.2), (T_NLAND, 6, 0.2),
          (T_PUSH1, 10, 0.3), (T_IMPACT, 28, 0.55), (T_SLAM, 22, 0.6), (T_KICK, 14, 0.3), (T_LAND, 24, 0.5), (T_SLEDF1, 8, 0.2)]


def plateau_cam(t):
    k0 = CK[0]
    cx, cy, z = CK[-1][1]
    for k1 in CK[1:]:
        if t <= k1[0]:
            p = eio(seg(t, k0[0], k1[0]))
            a, b = k0[1], k1[1]
            cx, cy, z = lerp(a[0], b[0], p), lerp(a[1], b[1], p), lerp(a[2], b[2], p)
            break
        k0 = k1
    return cx, cy, z


def follow_cam(t):
    if t < T_KICK:
        x, y, a = rider_world(t, (G_SX + N_SX) / 2, -150)
        z = lerp(1.34, 1.14, eio(seg(t, T_SLIDE0, T_SLIDE0 + 1.5)))
        return x + 60, y - (1160 - 960) / z - 40, z
    if t < T_LAND:
        g, n = g_state(t), n_state(t)
        x, y = (g["x"] + n["x"]) / 2, (g["y"] + n["y"]) / 2
        z = 1.14
        return x + 60, y - (1150 - 960) / z, z
    x, y = (G_POP[0] + N_POP[0]) / 2, PILE_TOP
    z = 1.42
    return x, y - (1230 - 960) / z, z


def camera(t):
    if t < T_SLAM:
        cx, cy, z = plateau_cam(t)
    elif t < T_KICK:
        a = plateau_cam(t)
        b = follow_cam(t)
        k = eio(seg(t, T_SLAM + 0.15, T_SLAM + 1.0))
        cx, cy, z = (lerp(a[i], b[i], k) for i in range(3))
    elif t < T_LAND:
        a = follow_cam(T_KICK - 1e-3)
        b = follow_cam(t)
        k = eio(seg(t, T_KICK, T_KICK + 0.4))
        cx, cy, z = (lerp(a[i], b[i], k) for i in range(3))
    else:
        a = follow_cam(T_LAND - 1e-3)
        b = follow_cam(t)
        k = eio(seg(t, T_LAND, T_LAND + 0.7))
        cx, cy, z = (lerp(a[i], b[i], k) for i in range(3))
    amp = 0
    for t0, a_, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a_ * (1 - (t - t0) / d))
    if T_SLIDE0 + 0.5 <= t < T_KICK:
        amp = max(amp, 3 + 3 * seg(t, T_SLIDE0, T_KICK))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    sx_, sy_, srot, smode = sled_pos(t)
    in_poles, world_poles = poles_svg(t, g, False)

    L = [ground_world(t), sign_post(110, TOP + 6), world_poles]

    # ---- slab group (things sunk into the shelf are drawn before the snow body)
    slab_alive = t < T_KICK
    if slab_alive:
        if t < T_SLIDE0:
            u = 0.0
            if t >= T_SLAM:
                u = 0
            ox, oy, ang = SLAB0, TOP, 0.0
            if T_SLAM <= t < T_SLIDE0:
                ang = 1.2 * math.sin(math.pi * seg(t, T_SLAM, T_SLIDE0))
        else:
            ox, oy, ang = slab_pose(_u(t))
        inner = []
        if smode == "s":
            inner.append(sled(sx_, sy_, srot))
        if g["sp"] == "s":
            inner.append(draw_grumpo(ctx, g, t))
            inner.append(g_arms(g))
        if n["sp"] == "s":
            inner.append(draw_nibbo(ctx, n, t))
            inner.append(n_arms(n))
        inner.append(in_poles)
        if smode == "s":
            if t < T_NHOP0:
                inner.append(sled(sx_, sy_, srot, front_only=True))
            else:
                inner.insert(1, sled(sx_, sy_, srot, front_only=True))
        if smode == "s" and t < T_NHOP0:
            if n["rope"]:
                hx, hy = n["hands"][0]
                inner.append(rope(sx_ + 140, sy_ - 102, hx - SLAB0, hy - TOP, 24))
            else:
                inner.append(rope(sx_ + 140, sy_ - 102, sx_ + 210, -4, 10))
        crack = 0.0
        if t >= T_IMPACT:
            crack = 0.45 * seg(t, T_IMPACT, T_IMPACT + 0.25)
        if t >= T_SLAM:
            crack = 0.45 + 0.55 * seg(t, T_SLAM, T_SLAM + 0.2)
        body = slab_body(t, crack)
        rims = ""
        s_ = sink(t) if smode == "s" else 0
        if s_ > 4 and t < T_SLAM + 0.2:
            hgt = min(34, 10 + 0.4 * s_)
            rx_ = SLX + (215 if t < T_IMPACT else 350)
            rims = lip(SLX - 190, 0, 46 + 0.3 * s_, -hgt) + lip(rx_, 0, 40 + 0.3 * s_, -hgt * 0.9)
        cid = ctx.uid("slabclip")
        ctx.defs.append(f'<clipPath id="{cid}"><rect x="-900" y="-4000" width="2600" height="{4000 + SLAB_T - 4}"/></clipPath>')
        L.append(f'<g transform="translate({ox:.1f} {oy:.1f}) rotate({ang:.2f})"><g clip-path="url(#{cid})">{"".join(inner)}</g>{body}{rims}</g>')
        # crack gap
        if t >= T_SLAM and t < T_SLIDE0 + 0.4:
            L.append(f'<rect x="{SLAB0-2}" y="{TOP}" width="{6 + 10*seg(t, T_SLAM, T_SLIDE0):.1f}" height="{SLAB_T}" fill="{OL}" opacity="0.6"/>')
    # sled in world
    if smode == "w" and t < T_KICK:
        L.append(shadow(sx_, TOP + 4, 160, 0.8) if sy_ <= TOP + 1 and t < T_KICK else "")
        L.append(sled(sx_, sy_, srot))
        L.append(sled(sx_, sy_, srot, front_only=True))
        if t < T_KICK:
            L.append(rope(sx_ + 140, sy_ - 102, sx_ + 210, sy_ - 4, 10))

    # ---- world characters
    ents = []
    if g["sp"] == "w":
        s = ""
        if not g.get("buried") and abs(g["y"] - (TOP - GR)) < 50 and t < T_KICK:
            s += shadow(g["x"], TOP + 4, 140, 1.0)
        s += draw_grumpo(ctx, g, t) + g_arms(g)
        ents.append((1, s))
    if n["sp"] == "w":
        s = ""
        if not n.get("buried") and abs(n["y"] - (TOP - NR)) < 50 and t < T_KICK:
            s += shadow(n["x"], TOP + 4, 120, 1.0)
        s += draw_nibbo(ctx, n, t) + n_arms(n)
        ents.append((2, s))
    if T_NFALL1 - 0.05 <= t < T_NUP1:
        ents.append((3, lip(690, TOP, 70, TOP - 42)))
    ents.sort(key=lambda e: e[0])
    L += [e[1] for e in ents]
    # rope while N holds it but sled world? (not needed)

    # pile (over buried characters)
    if t >= T_SLEDF1 and smode == "w":
        L.append(sled(sx_, sy_, srot) + sled(sx_, sy_, srot, front_only=True))
    L.append(pile(t))
    if T_KICK <= t < T_SLEDF1 and smode == "w":
        L.append(sled(sx_, sy_, srot) + sled(sx_, sy_, srot, front_only=True))
    if t >= T_GPOP:
        L.append(lip(G_POP[0], 2742, 150, 2700))
    if t >= T_NPOP:
        L.append(lip(N_POP[0] + 10, 2760, 130, 2722))

    # ---- FX
    FX = []
    FX.append(impact(560, 1520, seg(t, T_SLAP, T_SLAP + 0.25)))
    if T_GLARE0 + 0.05 <= t < T_GLARE1:
        FX.append(zap(420, 690, 1400, t, 1 - seg(t, T_GLARE1 - 0.15, T_GLARE1)))
    FX.append(snowpuff(SLAB0 + SLX, TOP - 10, seg(t, T_SIT1, T_SIT1 + 0.45), 1.0))
    FX.append(chunks(SLAB0 + SLX, TOP - 20, seg(t, T_SIT1, T_SIT1 + 0.6), 10, 0.8, 4))
    FX.append(snowpuff(700, TOP - 10, seg(t, T_NFALL1 - 0.05, T_NFALL1 + 0.4), 0.8))
    if T_PAD0 <= t < T_SC1:
        FX.append(chunks(SLAB0 + SLX - 160, TOP - 10, ((t - T_PAD0) * 2.2) % 1, 4, 0.5, int((t - T_PAD0) * 2.2) + 30))
    FX.append(symbol(SLAB0 + G_SX + 10, TOP - 360, "?", seg(t, T_Q, T_Q + 0.75), "#ffffff"))
    FX.append(sweat(SLAB0 + G_SX + 110, TOP - 260, seg(t, T_SC0 + 0.3, T_SC1 + 0.2)))
    # yank out
    FX.append(snowpuff(SLAB0 + SLX, TOP - 10, seg(t, T_YANK0 + 0.05, T_YANK0 + 0.45), 0.9))
    FX.append(chunks(SLAB0 + SLX, TOP - 20, seg(t, T_YANK0, T_YANK0 + 0.6), 10, 0.8, 6))
    # run + flop
    if T_CROUCH1 <= t < T_RUN1:
        gg = g_state(t)
        FX.append(speed_lines(gg["x"] - 120, gg["y"], 0, 0.9))
        FX.append(spray(gg["x"] - 60, TOP - 6, t, 0.9, 1, 0.8))
    FX.append(snowpuff(SLAB0 + SLX, TOP - 10, seg(t, T_FLOP1, T_FLOP1 + 0.5), 1.3))
    FX.append(chunks(SLAB0 + SLX, TOP - 30, seg(t, T_FLOP1, T_FLOP1 + 0.7), 14, 1.0, 8))
    if T_FLOP1 <= t < T_PLOW1:
        gg = g_state(t)
        k = 1 - seg(t, T_PLOW1 - 0.2, T_PLOW1)
        FX.append(spray(gg["x"] + 40, TOP - 10, t, k, -1, 1.2))
        FX.append(speed_lines(gg["x"] - 140, gg["y"], 0, 0.8 * k))
    FX.append(impact(830, 1470, seg(t, T_NHIT, T_NHIT + 0.25)))
    FX.append(symbol(935, 1150, "!", seg(t, T_FLOP1, T_FLOP1 + 0.6)))
    if T_NLAND <= t < T_SHAKE0:
        FX.append(stars_ring(725, 1180, t, 60))
    FX.append(chunks(725, 1450, seg(t, T_SHAKE0, T_SHAKE0 + 0.5), 8, 0.6, 12))
    # try 3
    FX.append(symbol(SLAB0 + G_SX - 40, 1250, "!", seg(t, T_GRAB0 - 0.25, T_GRAB0 + 0.35)))
    if T_PUSH0 <= t < T_PUSH1:
        FX.append(sweat(SLAB0 + G_SX + 120, TOP - 230, ((t - T_PUSH0) * 1.6) % 1))
        FX.append(sweat(SLAB0 + G_SX - 110, TOP - 250, ((t - T_PUSH0) * 1.6 + 0.5) % 1))
    FX.append(impact(SLAB0 + G_SX, TOP - 190, seg(t, T_PUSH1, T_PUSH1 + 0.25), "#ffffff"))
    if T_PUSH1 <= t < T_LAUNCH1:
        gg = g_state(t)
        FX.append(speed_lines(gg["x"], gg["y"] + 160, 90, 0.9))
        FX.append(speed_lines(gg["x"] - 60, gg["y"] + 140, 90, 0.7))
    if T_FALL0 <= t < T_IMPACT:
        gg = g_state(t)
        FX.append(speed_lines(gg["x"], gg["y"] - 150, -90, 0.9))
    FX.append(impact(SLAB0 + G_SX, TOP - 30, seg(t, T_IMPACT, T_IMPACT + 0.35)))
    FX.append(snowpuff(SLAB0 + SLX, TOP - 10, seg(t, T_IMPACT, T_IMPACT + 0.7), 1.6))
    FX.append(chunks(SLAB0 + SLX, TOP - 40, seg(t, T_IMPACT, T_IMPACT + 0.9), 20, 1.3, 14))
    if T_IMPACT + 0.1 <= t < T_DIZ1:
        FX.append(stars_ring(SLAB0 + G_SX, TOP - 200, t, 80))
    # final
    FX.append(symbol(SLAB0 + N_SX + 30, 1260, "!", seg(t, T_POINT0, T_POINT0 + 0.6), "#ffcf3a"))
    FX.append(impact(SLAB0 + 260, TOP - 20, seg(t, T_SLAM, T_SLAM + 0.35), "#ffffff"))
    FX.append(snowpuff(SLAB0 + 260, TOP - 10, seg(t, T_SLAM, T_SLAM + 0.7), 1.7))
    FX.append(chunks(SLAB0, TOP + 20, seg(t, T_SLAM, T_SLAM + 0.8), 10, 0.8, 21))
    if T_SLIDE0 + 0.3 <= t < T_KICK:
        bx, by, _ = rider_world(t, -10, 70)
        FX.append(spray(bx, by, t, 1.0, 1, 1.4))
        fx_, fy_, a_ = rider_world(t, SLAB_L * 0.5, -280)
        sp = seg(t, T_SLIDE0, T_SLIDE0 + 1.5)
        FX.append(speed_lines(fx_ - 380, fy_ - 60, a_, 0.9 * sp))
        FX.append(speed_lines(fx_ - 400, fy_ + 120, a_, 0.9 * sp))
        FX.append(speed_lines(fx_ + 320, fy_ - 160, a_, 0.6 * sp))
    # kicker shatter
    kx, ky, _ = rider_world(T_KICK, SLAB_L * 0.5, 40)
    FX.append(blocks(kx, ky, seg(t, T_KICK, T_KICK + 1.1), 12, 1.2, 31))
    FX.append(snowpuff(kx, ky, seg(t, T_KICK, T_KICK + 0.6), 1.8))
    if T_KICK <= t < T_LAND:
        gg, nn = g_state(t), n_state(t)
        FX.append(speed_lines(gg["x"] - 250, gg["y"] + 10, 20, 0.7))
        FX.append(speed_lines(nn["x"] - 60, nn["y"] + 150, 20, 0.7))
    if T_HI5 - 0.02 <= t < T_HI5 + 0.5:
        gg, nn = g_state(T_HI5), n_state(T_HI5)
        hx, hy = (gg["x"] + nn["x"]) / 2, min(gg["y"], nn["y"]) - 170
        FX.append(impact(hx, hy, seg(t, T_HI5, T_HI5 + 0.4), "#fff6a8"))
        FX.append(impact(hx, hy, seg(t, T_HI5 + 0.05, T_HI5 + 0.45), "#ffffff"))
        FX.append(star_twinkle(hx - 60, hy - 60, seg(t, T_HI5, T_HI5 + 0.5)))
        FX.append(star_twinkle(hx + 70, hy - 30, seg(t, T_HI5 + 0.08, T_HI5 + 0.5)))
    FX.append(snowpuff(PILE_X, PILE_TOP + 30, seg(t, T_LAND, T_LAND + 0.8), 2.2))
    FX.append(chunks(PILE_X, PILE_TOP, seg(t, T_LAND, T_LAND + 1.0), 22, 1.5, 41))
    FX.append(chunks(G_POP[0], PILE_TOP - 20, seg(t, T_GPOP, T_GPOP + 0.6), 8, 0.7, 43))
    FX.append(chunks(N_POP[0], PILE_TOP - 10, seg(t, T_NPOP, T_NPOP + 0.6), 8, 0.6, 45))
    FX.append(snowpuff(SLED_END[0], SLED_END[1] - 40, seg(t, T_SLEDF1, T_SLEDF1 + 0.45), 0.9))
    if T_LAUGH2 <= t:
        FX.append(f'<g opacity="{cl((t - T_LAUGH2) * 3):.2f}">' + "".join(
            f'<path d="M{PILE_X + dx} {PILE_TOP - 300 - ((t * 60 + k * 40) % 120):.0f} q-12 -18 0 -30 q12 -12 24 0 q12 12 0 30 l-12 14z" fill="#ff5a8a" stroke="{OL}" stroke-width="4" opacity="{1 - ((t * 60 + k * 40) % 120) / 120:.2f}"/>'
            for k, dx in enumerate((-60, 40))) + '</g>')
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'{backdrop(cx, cy)}'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Only 1 sled, but", "IT WON'T MOVE!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.7, 1.1); sfx(0.02, "wind", 0.35, 1.2)
    for k in range(3):
        sfx(0.04 + k * 0.08, "snow_crunch", 0.6, 1.0 + 0.15 * k)
    sfx(T_SLAP, "slap", 1.0, 1.0); sfx(T_SLAP + 0.03, "slap", 0.8, 1.3)
    sfx(T_GLARE0, "shock", 0.6, 1.2); sfx(T_GLARE0 + 0.25, "shock", 0.5, 1.4); sfx(T_GLARE0 + 0.05, "zap", 0.5, 1.2)
    sfx(T_HOP0, "hop", 0.8, 0.9); sfx(T_HOP0 + 0.05, "whoosh", 0.5, 1.0)
    sfx(T_SIT1, "crunch", 1.1, 0.8); sfx(T_SIT1, "snow_thump", 1.0, 0.8); sfx(T_SIT1 + 0.04, "creak", 0.7, 0.8)
    sfx(T_NFALL0, "yelp", 0.6, 1.6); sfx(T_NFALL0 + 0.02, "whoosh", 0.5, 1.4)
    sfx(T_NFALL1, "snow_thump", 0.9, 1.3); sfx(T_NFALL1 + 0.05, "mff", 0.7, 1.4)
    sfx(T_BLISS, "cool", 0.5, 0.9)
    for k in range(3):
        sfx(T_PAD0 + 0.05 + k * 0.24, "snow_crunch", 0.8, 0.9 + 0.05 * k)
        sfx(T_PAD0 + 0.08 + k * 0.24, "strain", 0.4, 1.0 + 0.05 * k)
    for k in range(3):
        tk = T_SC0 + (k + 0.5) * (T_SC1 - T_SC0) / 3
        sfx(tk, "thud", 0.8, 0.9 + 0.08 * k); sfx(tk + 0.02, "creak", 0.6, 0.9 + 0.1 * k)
    sfx(T_Q, "blip", 0.5, 0.8)
    sfx(T_NUP0, "snow_crunch", 0.6, 1.3)
    sfx(T_WIPE0, "rustle", 0.6, 1.4)
    sfx(T_GIG0, "laugh", 0.8, 1.6); sfx(T_GIG0 + 0.4, "laugh", 0.6, 1.75)
    sfx(T_GL2, "grumble", 0.9, 0.9); sfx(T_GL2 + 0.05, "gasp", 0.5, 1.6)
    sfx(T_WHIS0 + 0.05, "innocent_whistle", 0.9, 1.0)
    sfx(T_OFF0, "hop", 0.6, 0.9); sfx(T_OFF1, "snow_crunch", 0.8, 0.8)
    sfx(T_YANK0, "strain", 0.7, 0.9); sfx(T_YANK0 + 0.12, "cork_pop", 0.8, 1.0); sfx(T_YANK0 + 0.14, "poof", 0.6, 1.0)
    for k in range(5):
        sfx(T_YANK1 + 0.08 + k * 0.16, "snow_crunch", 0.7, 0.85 + 0.03 * k)
    sfx(T_DROP1, "thunk", 0.7, 1.0); sfx(T_DROP1 + 0.02, "snow_crunch", 0.6, 1.0)
    sfx(T_DROP1 + 0.05, "inhale", 0.6, 0.9)
    for k in range(6):
        sfx(T_CROUCH1 + k * 0.09, "snow_crunch", 0.8, 1.0 + 0.05 * k)
    sfx(T_CROUCH1, "skate_glide", 0.7, 1.0); sfx(T_CROUCH1 + 0.1, "rise", 0.6, 1.0)
    sfx(T_RUN1, "whoosh", 0.8, 0.9)
    sfx(T_FLOP1, "crunch", 1.2, 0.7); sfx(T_FLOP1, "snow_thump", 1.2, 0.7); sfx(T_FLOP1 + 0.03, "clank", 0.5, 0.8)
    sfx(T_FLOP1 + 0.05, "skate_glide", 0.9, 0.7); sfx(T_FLOP1 + 0.08, "ice_spray", 0.7, 0.8); sfx(T_FLOP1 + 0.3, "ice_spray", 0.6, 0.9)
    sfx(T_FLOP1 - 0.1, "gasp", 0.5, 1.6)
    sfx(T_NHIT, "bonk", 0.9, 1.1); sfx(T_NHIT + 0.03, "boing", 0.6, 1.3); sfx(T_NHIT + 0.06, "yelp", 0.5, 1.7)
    sfx(T_NLAND, "plop", 0.8, 1.2); sfx(T_NLAND + 0.04, "squish", 0.6, 1.1)
    sfx(T_RIGHT1, "mff", 0.6, 0.8)
    sfx(T_RIGHT1 + 0.1, "laugh", 0.7, 1.65)
    sfx(T_SHAKE0, "rustle", 0.7, 0.9); sfx(T_SHAKE0 + 0.05, "grumble", 0.9, 0.85)
    sfx(T_SHAKE1 + 0.28, "snow_thump", 0.6, 1.4)
    sfx(T_GWIPE0, "rustle", 0.6, 1.1)
    for k in range(3):
        sfx(T_STOMP0 + 0.05 + k * 0.15, "snow_crunch", 0.9, 0.8)
        sfx(T_STOMP0 + 0.05 + k * 0.15, "thud", 0.4, 0.9)
    sfx(T_SIT3_1, "plop", 0.7, 0.8); sfx(T_SIT3_1 + 0.02, "creak", 0.5, 0.9)
    sfx(T_GRAB0 - 0.2, "alert", 0.4, 1.1)
    sfx(T_GRAB0 + 0.08, "pop", 0.6, 1.0); sfx(T_GRAB0 + 0.14, "pop", 0.6, 1.2); sfx(T_GRAB1, "snow_crunch", 0.6, 1.0)
    sfx(T_PUSH0, "strain", 0.9, 0.85); sfx(T_PUSH0 + 0.45, "strain", 0.9, 0.95)
    sfx(T_PUSH0 + 0.2, "stretch", 0.8, 0.9); sfx(T_PUSH0 + 0.6, "creak", 0.8, 0.8); sfx(T_PUSH0 + 0.85, "creak", 0.7, 1.0)
    sfx(T_PUSH1, "twang", 1.2, 0.9); sfx(T_PUSH1 + 0.02, "twang", 0.8, 1.3); sfx(T_PUSH1 + 0.04, "zoom", 0.9, 1.2)
    sfx(T_PUSH1 + 0.08, "gasp", 0.6, 0.85)
    sfx(T_PUSH1 + 0.45, "clatter", 0.5, 1.2)
    sfx(T_PUSH1 + 0.2, "gasp", 0.5, 1.6)
    sfx(T_LAUNCH1 - 0.1, "fall_whistle", 0.9, 1.0)
    sfx(T_IMPACT, "goo_boom", 0.6, 0.8); sfx(T_IMPACT, "snow_thump", 1.3, 0.6); sfx(T_IMPACT + 0.02, "crunch", 1.0, 0.7)
    sfx(T_IMPACT + 0.06, "ice_crack", 0.6, 1.2)
    sfx(T_IMPACT + 0.2, "tweet", 0.4, 1.3)
    sfx(T_NLAUGH0, "laugh", 0.8, 1.55); sfx(T_NLAUGH0 + 0.45, "laugh", 0.7, 1.7)
    sfx(T_SOFT, "blip_down", 0.4, 1.2)
    sfx(T_NHOP0, "hop", 0.7, 1.4); sfx(T_NHOP1, "plop", 0.6, 1.3)
    sfx(T_PAT1, "tap", 0.6, 1.2); sfx(T_PAT2, "tap", 0.6, 1.3)
    sfx(T_POINT0, "ding", 0.5, 1.5); sfx(T_POINT0 + 0.05, "hop", 0.4, 1.6); sfx(T_POINT0 + 0.2, "hop", 0.4, 1.7)
    sfx(T_GNOD, "blip", 0.4, 0.9)
    sfx(T_JMP0, "hop", 0.8, 0.9); sfx(T_JMP0 + 0.02, "hop", 0.7, 1.5); sfx(T_JMP0 + 0.05, "rise", 0.6, 1.1)
    sfx(T_SLAM, "snow_thump", 1.3, 0.6); sfx(T_SLAM + 0.02, "slab_crack", 1.2, 1.0); sfx(T_SLAM + 0.05, "ice_crack", 0.8, 0.8)
    sfx(T_SLAM + 0.15, "rumble", 0.9, 0.9)
    sfx(T_SLAM + 0.2, "gasp", 0.6, 0.85); sfx(T_SLAM + 0.24, "gasp", 0.5, 1.6)
    sfx(T_SLIDE0, "sled_run", 1.0, 1.0); sfx(T_SLIDE0 + 0.2, "wind", 0.7, 1.0)
    dur = T_KICK - T_SLIDE0
    if dur > 3.2:
        sfx(T_SLIDE0 + 3.2, "skate_glide", 0.7, 0.9)
    sfx(T_JOY, "cheer", 0.6, 1.3); sfx(T_JOY + 0.1, "laugh", 0.7, 1.0); sfx(T_JOY + 0.15, "laugh", 0.6, 1.6)
    sfx(T_ARMS + 0.5, "wind", 0.6, 1.2)
    sfx(T_KICK, "crunch", 1.1, 0.8); sfx(T_KICK, "blast", 0.5, 1.2); sfx(T_KICK + 0.02, "whoosh", 0.9, 0.8)
    sfx(T_KICK + 0.1, "cheer", 0.6, 1.5)
    sfx(T_HI5, "clap", 1.1, 1.0); sfx(T_HI5 + 0.02, "shine", 0.6, 1.2)
    sfx(T_LAND - 0.25, "whoosh", 0.7, 0.9)
    sfx(T_LAND, "snow_thump", 1.3, 0.55); sfx(T_LAND + 0.03, "poof", 0.9, 0.8); sfx(T_LAND + 0.06, "snow_thump", 1.0, 1.0)
    sfx(T_GPOP, "pop", 0.8, 0.9); sfx(T_GPOP + 0.02, "poof", 0.5, 1.0)
    sfx(T_NPOP, "pop", 0.8, 1.4); sfx(T_NPOP + 0.02, "poof", 0.5, 1.3)
    sfx(T_LOOK, "blip", 0.4, 1.2)
    sfx(T_LAUGH2, "laugh", 0.9, 1.0); sfx(T_LAUGH2 + 0.04, "laugh", 0.8, 1.65); sfx(T_LAUGH2 + 0.55, "laugh", 0.7, 1.05); sfx(T_LAUGH2 + 0.6, "laugh", 0.6, 1.7)
    sfx(T_SLEDF0 - 0.3, "slide_down", 0.5, 1.2)
    sfx(T_SLEDF1, "thunk", 0.9, 0.9); sfx(T_SLEDF1 + 0.02, "snow_crunch", 0.7, 1.0); sfx(T_SLEDF1 + 0.05, "ding", 0.5, 1.6)
    sfx(T_POINTUP, "whoosh", 0.5, 1.4); sfx(T_POINTUP + 0.15, "cheer", 0.6, 1.4)
    for k in range(3):
        sfx(T_POINTUP + 0.3 + k * 0.45, "hop", 0.5, 1.5 + 0.05 * k)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events", "DUR", DUR, "T_KICK", T_KICK)
