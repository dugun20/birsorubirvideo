"""Grumpo & Nibbo — Episode 32: the pro skater and the first-timer (outdoor ice rink at night, 60 fps).

Side view of an outdoor ice rink in a snowy park at night: string lights, back boards, cut-away end walls, the ice slab
in cross-section (cooling pipes in the concrete below), a big snowbank outside the right wall.
  - Grumpo (white figure skates) glides in like a pro and hockey-stops, spraying ice all over Nibbo, a first-timer in
    a helmet clinging to the wall with scrambling rental skates.
  - Grumpo's big spin: Nibbo, inspired, lets go of the wall, wobbles, speeds out of control and grabs him — they spin
    together like a top and fly apart. Grumpo slides on his bottom into the far wall (FALLS 1).
  - Grumpo plants Nibbo back on the wall ("stay!") and goes for a triple jump. Nibbo's skates slowly split, he flops
    on his belly, kicks off the wall and slides across the rink like a penguin — Grumpo lands right on him, rides him
    like a sled and is launched over the wall head-first into the snowbank (FALLS 2).
  - Nibbo stands up… and can suddenly skate. Grumpo bursts out of the snow, lands on the ice, slips, windmills and
    flips flat on his back — the ice cracks (FALLS 3).
  - Nibbo glides over and offers a hand. Grumpo takes it: a perfect pair spin and lift (SCORE 10/10). Grumpo smiles…
    notices the camera, goes grumpy and crosses his arms; Nibbo giggles and winks.
Structure: C reverse role (Grumpo wants his perfect show, Nibbo ruins it) + rising counter. Ending: they make peace.
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 24.8
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FLOOR = 1720
XL, XR = 0, 1500            # inner faces of the end walls
WT = 40                     # wall thickness
WH = 168                    # wall height above the ice
SKH = 33                    # skate height under the ball
GY = FLOOR - SKH - GR       # standing centre y (Grumpo)
NY = FLOOR - SKH - NR       # standing centre y (Nibbo)
NXW = 150                   # Nibbo at the wall
BANKX = 1790                # snowbank peak x

# ---------------------------------------------------------------- timeline
T_STOP0, T_STOP1 = 1.45, 1.80
T_SPRAYHIT = 1.72
T_BACK0, T_BACK1 = 2.55, 3.10
T_SPIN0 = 3.10
T_LET = 3.60
T_FAST = 4.40
T_COLL = 5.15
C1, R1 = 634.0, 106.0
T_FLING = 5.85
T_F1 = 6.15                 # Grumpo lands on his bottom
T_WALL1 = 6.75
T_UP0, T_UP1 = 7.40, 7.80
T_CH1 = 8.40
T_PUSH1 = 8.95
T_WAG1 = 9.60
T_TAKE = 10.60              # take-off
T_FLOP0, T_FLOP1 = 10.00, 10.15
T_LAND = 11.35              # lands on Nibbo
XLAND = 1300
T_SLED1 = 11.70
T_F2 = 12.35                # into the snowbank
T_STAND0, T_STAND1 = 12.90, 13.30
T_POP0, T_POP1 = 13.55, 14.30
XPOP = 1250
T_NGLIDE0, T_NGLIDE1 = 13.40, 14.40
NXG = 600
T_FLIP0 = 15.40
T_F3 = 15.95
XFALL = 880
T_NCOME0, T_NCOME1 = 16.50, 17.20
NXH = 615
T_OFFER0, T_OFFER1 = 17.35, 17.65
T_TAKEH = 18.30
T_PULL0, T_PULL1 = 18.40, 18.90
T_PAIR0, T_PAIR1 = 19.00, 20.90
C2, R2 = (NXH + XFALL) / 2, (XFALL - NXH) / 2
T_LIFT0, T_LIFT1 = 20.90, 21.25
T_SCORE = 21.30
T_GL1 = 22.50
XLIFT1 = 1060
T_DOWN1 = 22.85
T_NOTICE = 23.30
T_CROSS = 23.50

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
    return p ** 2.2


def kf(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


def arc(q, p0, p1, h):
    return lerp(p0[0], p1[0], q), lerp(p0[1], p1[1], q) - h * 4 * q * (1 - q)


def wob(t, t0, a=0.2, f=20, k=8):
    """damped squash wobble after an impact at t0 (returns 0 before)."""
    if t < t0:
        return 0.0
    d = t - t0
    return a * math.exp(-k * d) * math.cos(f * d)


def rotp(x, y, rot, lx, ly):
    a = math.radians(rot)
    return x + lx * math.cos(a) - ly * math.sin(a), y + lx * math.sin(a) + ly * math.cos(a)


def hand(x, y, fill, stroke, r=15, sw=5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.1f}"/>'


def sym(x, y, ch, p, color, sc=1.0):
    s = symbol(0, 0, ch, p, color)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f})">{s}</g>' if s else ""


def dizzy_stars(x, y, r, t, op, n=3):
    if op <= 0:
        return ""
    o = []
    for k in range(n):
        a = t * 5 + k * 2 * math.pi / n
        xx = x + r * 0.9 * math.cos(a)
        yy = y + r * 0.25 * math.sin(a)
        sc = r / 120
        o.append(f'<g transform="translate({xx:.1f} {yy:.1f}) scale({sc:.3f})" opacity="{op:.2f}">'
                 '<polygon points="0,-26 7,-8 26,-8 11,4 16,22 0,11 -16,22 -11,4 -26,-8 -7,-8" fill="#fff27a" stroke="#e8a400" stroke-width="5" stroke-linejoin="round"/></g>')
    return "".join(o)


def impact_at(x, y, t, t0, d=0.25, sc=1.0, color="#fff6a8"):
    if not (t0 <= t < t0 + d):
        return ""
    p = seg(t, t0, t0 + d)
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})">{impact(0, 0, p, color)}</g>'


def puff(x, y, t, t0, sc=1.0, d=0.6, n=8, col="#ffffff", st="#a9bde0"):
    """snow puff burst."""
    if not (t0 <= t < t0 + d):
        return ""
    q = seg(t, t0, t0 + d)
    o = []
    for k in range(n):
        a = math.radians(-180 + k * 180 / (n - 1))
        r = (30 + 120 * eout(q)) * sc
        o.append(f'<circle cx="{x + r*math.cos(a):.1f}" cy="{y + r*math.sin(a)*0.8 + 60*q*q*sc:.1f}" r="{(26 - 10*q)*sc:.1f}" '
                 f'fill="{col}" stroke="{st}" stroke-width="{4*sc:.1f}" opacity="{(1-q)**0.7:.2f}"/>')
    return "".join(o)


def spray(x, t, t0, dirn, sc=1.0, d=0.55, n=14, dist=260, h=120):
    """ice shavings spraying from the blades along the ice (dirn = -1 left / +1 right)."""
    if not (t0 <= t < t0 + d):
        return ""
    q = seg(t, t0, t0 + d)
    o = []
    for k in range(n):
        f = 0.35 + 0.65 * ((k * 37) % n) / n
        qq = cl(q * (1.25 - 0.3 * f))
        xx = x + dirn * dist * f * eout(qq) * sc
        yy = FLOOR - 8 - h * f * 4 * qq * (1 - qq) * sc
        r = (5 + 7 * ((k * 13) % 5) / 4) * sc * (1 - 0.4 * q)
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="#9fc4e8" stroke-width="2.5" opacity="{1 - q**3:.2f}"/>')
    # low mist
    o.append(f'<ellipse cx="{x + dirn*dist*0.45*sc*eout(q):.1f}" cy="{FLOOR-14}" rx="{(60+120*q)*sc:.1f}" ry="{(16+20*q)*sc:.1f}" '
             f'fill="#ffffff" opacity="{0.55*(1-q):.2f}"/>')
    return "".join(o)


def speedl(x, y, dirn, op, sc=1.0):
    """horizontal speed lines behind something moving in dirn."""
    if op <= 0:
        return ""
    o = []
    for k in range(4):
        yy = y + (k - 1.5) * 38 * sc
        L = (90 + 40 * (k % 2)) * sc
        x0 = x - dirn * (40 + 20 * (k % 2)) * sc
        o.append(f'<line x1="{x0:.1f}" y1="{yy:.1f}" x2="{x0 - dirn*L:.1f}" y2="{yy:.1f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{op:.2f}"/>')
    return "".join(o)


def sparkle(x, y, s, rot=0, op=1.0, col="#fff6a8"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})" opacity="{op:.2f}">'
            f'<path d="M0 -30 Q 4 -4 30 0 Q 4 4 0 30 Q -4 4 -30 0 Q -4 -4 0 -30Z" fill="{col}" stroke="#ffb020" stroke-width="3.5" stroke-linejoin="round"/></g>')


def heart(x, y, s, op=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})" opacity="{op:.2f}">'
            f'<path d="M0 22 C -40 -6 -26 -36 0 -16 C 26 -36 40 -6 0 22Z" fill="#ff5a86" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            '<ellipse cx="-12" cy="-12" rx="6" ry="4" fill="#fff" opacity="0.7"/></g>')


# ---------------------------------------------------------------- skates
def skate(fx, fy, d, kind, ang=0.0, s=1.0):
    """one skate; (fx, fy) = top centre of the boot; d = +1 toe right / -1 toe left."""
    if kind == "g":
        boot, bs, lace, cuff = "#fbfbff", "#d5d8e6", "#c9cde0", "#e8e9f2"
    else:
        boot, bs, lace, cuff = "#3a7ad6", "#2a5aa6", "#ffd23a", "#ff8a3a"
    o = [f'<g transform="translate({fx:.1f} {fy:.1f}) rotate({ang:.1f}) scale({d*s:.3f} {s:.3f})">']
    o.append(f'<path d="M-20 0 H8 Q14 0 14 6 V12 Q30 14 32 22 Q33 29 25 29 H-22 Q-26 29 -26 25 V4 Q-26 0 -20 0Z" '
             f'fill="{boot}" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>')
    o.append(f'<path d="M-22 22 H28" stroke="{bs}" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<path d="M-24 3 H12" stroke="{cuff}" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<path d="M0 8 l8 2 M2 13 l9 2" stroke="{lace}" stroke-width="3.5" stroke-linecap="round"/>')
    o.append(f'<rect x="-16" y="28" width="7" height="6" fill="#9aa3b4" stroke="{OL}" stroke-width="3"/>'
             f'<rect x="14" y="28" width="7" height="6" fill="#9aa3b4" stroke="{OL}" stroke-width="3"/>')
    if kind == "g":
        o.append(f'<path d="M-28 34 H30 Q40 34 38 40 Q36 44 30 43 L34 46 H-24 Q-30 46 -30 40 Q-30 34 -28 34Z" fill="#e4e9f2" stroke="{OL}" stroke-width="3.5" stroke-linejoin="round"/>')
    else:
        o.append(f'<path d="M-28 34 H32 Q38 34 36 40 Q34 46 28 46 H-24 Q-30 46 -30 40 Q-30 34 -28 34Z" fill="#e4e9f2" stroke="{OL}" stroke-width="3.5" stroke-linejoin="round"/>')
    o.append('<path d="M-20 38 H22" stroke="#ffffff" stroke-width="2.5" opacity="0.9"/>')
    o.append('</g>')
    return "".join(o)


def skates(x, y, r, sx, sy, rot, feet, kind, d):
    """feet: list of (dx, lift, ang) in the character's local frame."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    base = [-0.30 * r, 0.26 * r]
    for k, (dx, lift, ang) in enumerate(feet):
        fx = base[k] * sx + dx
        fy = r * sy - 8 - lift
        o.append(skate(fx, fy, d, kind, ang, 1.0 if kind == "g" else 0.92))
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- character extras
def grumpo_extra(x, y, s, rot, sx, sy, kind, t, red=0.0):
    ink = mix_hex(INK, "#3a0505", red)
    base = mix_hex("#9466e0", "#ff6a52", red)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="28" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="28" fill="{base}"/>'
    if kind == "pleased":
        o.append(cover + f'<path d="M-58 24 q20 -24 40 0 M18 24 q20 -24 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -30 Q -44 -38 -16 -24 M72 -30 Q 44 -38 16 -24" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-34 60 Q 0 100 34 60" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<ellipse cx="-70" cy="52" rx="16" ry="9" fill="#ff8ab0" opacity="0.6"/><ellipse cx="70" cy="52" rx="16" ry="9" fill="#ff8ab0" opacity="0.6"/>')
    elif kind == "proud":   # eyes closed, chin up, little smirk
        o.append(cover + f'<path d="M-58 18 q20 10 40 0 M18 18 q20 10 40 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -26 Q -44 -40 -16 -22 M72 -26 Q 44 -40 16 -22" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-24 66 q30 16 54 -6" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "dizzy":
        sp = t * 600
        o.append(cover)
        for ex in (-38, 38):
            o.append(f'<g transform="translate({ex} 16) rotate({sp if ex < 0 else -sp:.0f})"><path d="M0 0 m-14 0 a14 14 0 1 1 14 14 a8 8 0 1 1 -8 -8" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-72 -34 Q -44 -44 -16 -30 M16 -30 Q 44 -44 72 -34" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-26 74 q8 -10 16 0 t16 0 t16 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "sad":
        o.append(f'<path d="M-70 -14 Q -44 -34 -16 -36 M16 -36 Q 44 -34 70 -14" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-30 82 q30 -20 60 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "blush":   # caught smiling
        o.append('<ellipse cx="-70" cy="52" rx="18" ry="10" fill="#ff6a8a" opacity="0.75"/><ellipse cx="70" cy="52" rx="18" ry="10" fill="#ff6a8a" opacity="0.75"/>')
    o.append('</g>')
    return "".join(o)


def grumpo_back(ctx, x, y, s, rot, sx, sy):
    cid = ctx.uid("gb")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="130"/></clipPath>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">'
            f'<g clip-path="url(#{cid})"><rect x="-140" y="-140" width="280" height="280" fill="#6a41ba"/><circle cx="16" cy="-18" r="130" fill="#8a5cd6"/></g>'
            f'<circle r="130" fill="none" stroke="{OL}" stroke-width="8"/>'
            '<ellipse cx="50" cy="-70" rx="26" ry="12" fill="#fff" opacity="0.35" transform="rotate(38 50 -70)"/></g>')


def nibbo_back(ctx, x, y, r, rot, sx, sy):
    cid = ctx.uid("nb")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="{r}"/></clipPath>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">'
            f'<g clip-path="url(#{cid})"><rect x="{-r-4}" y="{-r-4}" width="{2*r+8}" height="{2*r+8}" fill="#f0a21c"/><circle cx="{r*0.12:.1f}" cy="{-r*0.14:.1f}" r="{r}" fill="#ffd23c"/></g>'
            f'<circle r="{r}" fill="none" stroke="{NS}" stroke-width="7"/></g>')


def helmet(x, y, r, rot, sx, sy, back=False):
    """Nibbo's red beginner helmet (dome on top of the head)."""
    R = r * 1.06
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">'
            f'<path d="M{-R:.1f} {-r*0.22:.1f} A{R:.1f} {R:.1f} 0 0 1 {R:.1f} {-r*0.22:.1f} Q 0 {-r*0.34:.1f} {-R:.1f} {-r*0.22:.1f}Z" fill="#e8363a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{-R*0.86:.1f} {-r*0.5:.1f} A{R:.1f} {R:.1f} 0 0 1 {R*0.86:.1f} {-r*0.5:.1f}" fill="none" stroke="#b81e2a" stroke-width="10" opacity="0.55"/>'
            f'<path d="M{-14 if not back else -10} {-R*0.98:.1f} V{-r*0.3:.1f} M{14 if not back else 10} {-R*0.98:.1f} V{-r*0.3:.1f}" stroke="#ffffff" stroke-width="9"/>'
            f'<ellipse cx="{-R*0.45:.1f}" cy="{-R*0.72:.1f}" rx="{R*0.2:.1f}" ry="{R*0.08:.1f}" fill="#fff" opacity="0.55" transform="rotate(-30 {-R*0.45:.1f} {-R*0.72:.1f})"/>'
            f'<circle cx="{-R*0.98:.1f}" cy="{-r*0.12:.1f}" r="{r*0.13:.1f}" fill="#e8363a" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="{R*0.98:.1f}" cy="{-r*0.12:.1f}" r="{r*0.13:.1f}" fill="#e8363a" stroke="{OL}" stroke-width="4"/></g>')


def snowcap(x, y, r, rot, sx, sy, op=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})" opacity="{op:.2f}">'
            f'<path d="M{-r*0.78:.1f} {-r*0.62:.1f} Q {-r*0.7:.1f} {-r*1.18:.1f} 0 {-r*1.2:.1f} Q {r*0.7:.1f} {-r*1.18:.1f} {r*0.8:.1f} {-r*0.6:.1f} '
            f'Q {r*0.6:.1f} {-r*0.46:.1f} {r*0.42:.1f} {-r*0.56:.1f} Q {r*0.3:.1f} {-r*0.36:.1f} {r*0.12:.1f} {-r*0.52:.1f} Q {-r*0.1:.1f} {-r*0.34:.1f} {-r*0.3:.1f} {-r*0.52:.1f} '
            f'Q {-r*0.56:.1f} {-r*0.4:.1f} {-r*0.78:.1f} {-r*0.62:.1f}Z" fill="#ffffff" stroke="#9fb6dc" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="{-r*0.3:.1f}" cy="{-r*1.0:.1f}" rx="{r*0.18:.1f}" ry="{r*0.07:.1f}" fill="#e6efff"/></g>')


# ---------------------------------------------------------------- orbit (spinning together)
def orbit_a(t):
    if t < T_FLING + 0.0001 and t >= T_COLL:
        q = seg(t, T_COLL, T_FLING)
        return math.pi + 2 * math.pi * 3 * (q ** 1.3), C1, R1
    q = seg(t, T_PAIR0, T_PAIR1)
    return math.pi + 2 * math.pi * 2 * eio(q), C2, R2


def orbit_pos(t, who):
    a, c, r = orbit_a(t)
    k = 1 if who == "n" else -1
    return c + k * r * math.cos(a), k * math.sin(a)   # x, depth (>0 = in front)


# ---------------------------------------------------------------- GRUMPO
STAND = [(0, 0, 0), (0, 0, 0)]


def g_state(t):
    s = dict(x=660.0, y=GY, rot=0.0, sx=1.0, sy=1.0, mode="front", ang=0.0, ex="grumpy", kind=None, look=(0, 0),
             red=0.0, arms=[], feet=list(STAND), d=-1, cap=0.0, steam=0.0, depth=0.0)
    x = s["x"]
    if t < T_STOP0:   # graceful glide in
        q = eout(seg(t, 0, T_STOP0))
        x = lerp(620, 410, q)
        s["rot"] = -6
        s["feet"] = [(0, 0, 0), (18, 26, -14)]
        s["ex"], s["kind"] = "none", "proud"
        s["arms"] = [("L", (x - 210, GY - 40)), ("R", (x + 190, GY - 10))]
    elif t < T_STOP1:  # hockey stop
        q = seg(t, T_STOP0, T_STOP1)
        x = lerp(410, 404, eout(q))
        s["rot"] = 16 * math.sin(math.pi * min(1, q * 1.3))
        s["feet"] = [(-8, 0, 0), (8, 0, 0)]
        s["ex"], s["kind"] = "none", "proud"
        s["arms"] = [("L", (x - 200, GY - 60)), ("R", (x + 200, GY - 60))]
    elif t < T_BACK0:
        x = 404
        s["ex"], s["look"] = "smug", (-1, 0)
        if t >= 2.05:
            q = eout(seg(t, 2.05, 2.25))
            s["arms"] = [("R", (x + 150, lerp(GY + 20, GY - 170, q)))]
            s["finger"] = True
    elif t < T_SPIN0:  # glide backwards to centre
        q = eio(seg(t, T_BACK0, T_BACK1))
        x = lerp(404, 740, q)
        s["rot"] = 5
        s["ex"], s["look"] = "smug", (-1, 0)
        s["arms"] = [("L", (x - 200, GY - 20)), ("R", (x + 200, GY - 20))]
        s["d"] = 1
    elif t < T_COLL:   # the big spin
        x = 740
        dt = t - T_SPIN0
        rev = 0.5 * dt + 1.15 * dt * dt
        s["mode"], s["ang"] = "spin", 2 * math.pi * rev
        k = eio(seg(t, T_SPIN0, T_SPIN0 + 0.3))
        s["arms"] = [("L", (lerp(x - 190, x - 30, k), lerp(GY, GY - GR - 70, k))), ("R", (lerp(x + 190, x + 30, k), lerp(GY, GY - GR - 70, k)))]
        s["feet"] = [(0, 0, 0), (10, 30 * k, -10)]
        s["ex"], s["kind"] = "none", "proud"
    elif t < T_FLING:  # spinning together
        x, dep = orbit_pos(t, "g")
        s["mode"], s["ang"] = "spin", 2 * math.pi * 6 * (t - T_COLL)
        s["depth"] = dep
        s["ex"] = "shock"
        s["y"] = GY - 10 * math.sin(t * 30)
    elif t < T_F1:     # flung right, airborne
        q = seg(t, T_FLING, T_F1)
        x0 = C1 - R1 * math.cos(orbit_a(T_FLING - 1e-4)[0])
        x, y = arc(q, (x0, GY), (1000, FLOOR - GR), 160)
        s["y"] = y
        s["rot"] = lerp(0, -60, q)
        s["ex"] = "shock"
        s["arms"] = [("L", (x - 180, y - 120)), ("R", (x + 170, y - 140))]
        s["d"] = 1
    elif t < T_UP0:    # slide on bottom into the far wall, bonk, dizzy
        if t < T_WALL1:
            q = seg(t, T_F1, T_WALL1)
            x = lerp(1000, XR - GR - 26, 1 - (1 - q) ** 1.4)
            s["rot"] = -60 + 6 * math.sin(t * 30)
            s["ex"] = "shock"
            s["arms"] = [("L", (x - 170, FLOOR - GR - 100)), ("R", (x - 40, FLOOR - GR - 170))]
        else:
            x = XR - GR - 26 - 30 * eout(seg(t, T_WALL1, T_WALL1 + 0.3))
            s["rot"] = -60
            s["ex"], s["kind"] = "none", "dizzy"
            s["sx"] = 1 + wob(t, T_WALL1, 0.18)
            s["sy"] = 1 - wob(t, T_WALL1, 0.18)
        s["y"] = FLOOR - GR * s["sy"]
        s["d"] = 1
        s["feet"] = [(0, 0, 0), (0, 0, 0)]
        lift = 30 * math.sin(math.pi * seg(t, T_F1, T_F1 + 0.18)) if t < T_F1 + 0.18 else 0
        s["y"] -= lift
    elif t < T_UP1:    # get up, furious
        q = eio(seg(t, T_UP0, T_UP1))
        x = XR - GR - 56
        s["rot"] = lerp(-60, 0, q)
        s["y"] = lerp(FLOOR - GR, GY, q)
        s["ex"], s["red"] = "angry", 0.6 * q
        s["d"] = -1
    elif t < T_CH1:    # charge back across the rink
        q = eio(seg(t, T_UP1, T_CH1))
        x = lerp(XR - GR - 56, 470, q)
        s["rot"] = -12 * math.sin(math.pi * q)
        s["ex"], s["red"], s["steam"] = "angry", 0.6, 1.0
        st = math.sin((t - T_UP1) * 22)
        s["feet"] = [(-12 * st, max(0, 18 * st), 0), (12 * st, max(0, -18 * st), 0)]
        s["arms"] = [("L", (x - 170 + 30 * st, GY + 20)), ("R", (x + 170 + 30 * st, GY - 10))]
    elif t < T_PUSH1:  # push Nibbo back to the wall
        q = eio(seg(t, T_CH1, T_PUSH1))
        x = lerp(470, 400, q)
        s["ex"], s["red"], s["steam"] = "angry", 0.55, 0.8
        nx = n_pos_x(t)
        s["arms"] = [("L", (nx + NR - 6, NY - 20 + 8 * (1 - q))), ("L2", (nx + NR - 2, NY + 30))]
    elif t < T_WAG1:   # finger wag: STAY!
        x = 400
        s["ex"], s["red"], s["look"] = "angry", 0.4, (-1, 0)
        w = math.sin((t - T_PUSH1) * 22)
        s["arms"] = [("L", (x - 150 + 22 * w, GY - 150))]
        s["finger_l"] = True
    elif t < T_TAKE:   # run-up for the big jump
        q = seg(t, T_WAG1, T_TAKE)
        x = lerp(400, 1000, q ** 1.5)
        st = math.sin((t - T_WAG1) * 16)
        s["rot"] = -8 * st + 6
        s["d"] = 1
        s["feet"] = [(-14 * st, max(0, 22 * st), 0), (14 * st, max(0, -22 * st), 0)]
        s["ex"], s["look"] = "suspicious", (1, 0)
        s["arms"] = [("L", (x - 160 - 30 * st, GY + 30)), ("R", (x + 160 - 30 * st, GY + 10))]
    elif t < T_LAND:   # triple jump in the air
        q = seg(t, T_TAKE, T_LAND)
        x, y = arc(q, (1000, GY), (XLAND, FLOOR - 2 * NR - SKH - GR), 300)
        s["y"] = y
        s["mode"], s["ang"] = "spin", 2 * math.pi * 3 * eio(q)
        s["feet"] = [(0, 0, 0), (6, 26, -12)]
        s["ex"], s["kind"] = "none", "proud"
        s["arms"] = [("L", (x - 50, y + 20)), ("R", (x + 50, y + 20))]
        s["d"] = 1
    elif t < T_SLED1:  # riding Nibbo like a sled
        x = n_pos_x(t)
        s["y"] = FLOOR - 2 * NR - SKH - GR + 14 * math.exp(-10 * (t - T_LAND)) * math.sin((t - T_LAND) * 30)
        s["sy"] = 1 - wob(t, T_LAND, 0.2)
        s["sx"] = 1 + wob(t, T_LAND, 0.2)
        s["ex"] = "shock"
        s["d"] = 1
        s["arms"] = [("L", (x - 170, s["y"] - 110)), ("R", (x + 170, s["y"] - 130))]
    elif t < T_F2:     # launched head-first over the wall
        q = seg(t, T_SLED1, T_F2)
        x, y = arc(q, (n_pos_x(T_SLED1), FLOOR - 2 * NR - SKH - GR), (BANKX, FLOOR - 90), 260)
        s["y"] = y
        s["rot"] = 200 * eio(q)
        s["ex"] = "shock"
        s["d"] = 1
        s["arms"] = [("L", (x - 160, y - 100)), ("R", (x + 160, y - 100))]
    elif t < T_POP0:   # buried, skates wiggling
        x = BANKX
        s["y"] = FLOOR - 90
        s["rot"] = 180 + 7 * math.sin(t * 17)
        w = math.sin(t * 26)
        s["feet"] = [(10 * w, -44 - 10 * max(0, w), 12 * w), (-10 * w, -44 - 10 * max(0, -w), -12 * w)]
        s["ex"] = "angry"
        s["d"] = 1
    elif t < T_POP1:   # bursts out, flies back over the wall
        q = seg(t, T_POP0, T_POP1)
        x, y = arc(q, (BANKX, FLOOR - 90), (XPOP, GY), 520)
        s["y"] = y
        s["rot"] = lerp(180, 360, eio(seg(q, 0, 0.6)))
        s["ex"], s["red"], s["steam"] = "angry", 0.7, 1.0
        s["cap"] = 1.0
        s["arms"] = [("L", (x - 180, y - 60)), ("R", (x + 180, y - 60))]
        s["d"] = -1
    elif t < T_FLIP0:  # slip + windmill
        q = seg(t, T_POP1, T_FLIP0)
        x = lerp(XPOP, 960, 1 - (1 - q) ** 1.5)
        amp = 6 + 22 * q
        s["rot"] = amp * math.sin((t - T_POP1) * 13)
        w = (t - T_POP1) * 26
        s["feet"] = [(26 * math.sin(w), max(0, 26 * math.cos(w)), 18 * math.sin(w)),
                     (26 * math.sin(w + math.pi), max(0, 26 * math.cos(w + math.pi)), 18 * math.sin(w + math.pi))]
        s["ex"], s["red"] = "shock", 0.2 * (1 - q)
        s["cap"] = 1.0
        a1, a2 = w * 0.9, w * 0.9 + math.pi
        s["arms"] = [("L", (x - 150 + 50 * math.cos(a1), GY - 60 + 70 * math.sin(a1))),
                     ("R", (x + 150 + 50 * math.cos(a2), GY - 60 + 70 * math.sin(a2)))]
        s["y"] = GY - 8 * abs(math.sin(w))
        s["d"] = 1
    elif t < T_F3:     # feet shoot up, flat on the back
        q = seg(t, T_FLIP0, T_F3)
        x = lerp(960, XFALL, q)
        s["y"] = lerp(GY, FLOOR - GR * 0.78, ein(q)) - 190 * math.sin(math.pi * q)
        s["rot"] = lerp(0, -90, eout(q))
        s["ex"] = "shock"
        s["cap"] = 1.0
        s["arms"] = [("L", (x - 190, s["y"] - 90)), ("R", (x + 120, s["y"] - 180))]
        s["feet"] = [(0, 0, 0), (0, 0, 0)]
        s["d"] = 1
    elif t < T_PULL0:  # lying flat on the cracked ice
        x = XFALL
        sq = 0.78 - wob(t, T_F3, 0.2, 18, 7)
        s["sx"] = sq
        s["sy"] = 1 + (0.78 - sq) * 0.6 + 0.12
        s["rot"] = -90
        s["y"] = FLOOR - GR * sq
        s["d"] = 1
        if t < 16.9:
            s["ex"], s["kind"] = "none", "dizzy"
        elif t < T_OFFER0 + 0.1:
            s["ex"], s["kind"] = "none", "sad"
        elif t < T_TAKEH:
            s["ex"], s["look"] = "suspicious", (-1, 0) if False else (0, -1)
        else:
            s["ex"], s["look"] = "grumpy", (0, -1)
        w = math.sin(t * 9) * (1 if t < 16.9 else 0.3)
        s["feet"] = [(6 * w, 0, 8 * w), (-6 * w, 0, -8 * w)]
        if t >= T_TAKEH - 0.25:
            q = eout(seg(t, T_TAKEH - 0.25, T_TAKEH))
            hx, hy = n_hand_offer(t)
            s["arms"] = [("U", (lerp(x - 60, hx, q), lerp(FLOOR - 250, hy, q)))]
    elif t < T_PULL1:  # pulled up
        q = eio(seg(t, T_PULL0, T_PULL1))
        x = XFALL
        s["rot"] = lerp(-90, 0, q)
        s["sx"] = lerp(0.78, 1, q)
        s["y"] = lerp(FLOOR - GR * 0.78, GY, q) - 40 * math.sin(math.pi * q)
        s["ex"], s["look"] = "shock" if q < 0.6 else "grumpy", (-1, 0)
        s["d"] = -1
        hx, hy = n_hand_offer(t)
        s["arms"] = [("L", (hx, hy))]
    elif t < T_PAIR1:  # pair spin
        x, dep = orbit_pos(t, "g")
        s["depth"] = dep
        s["ex"], s["kind"] = "none", "pleased"
        q = seg(t, T_PAIR0, T_PAIR1)
        s["feet"] = [(0, 0, 0), (12, 26 * eio(seg(q, 0, 0.2)), -14)]
        nx = orbit_pos(t, "n")[0]
        mx = (x + nx) / 2
        s["arms"] = [("L", (mx, GY - 20)), ("L2", (mx, GY + 10))]
        s["d"] = 1 if nx > x else -1
        s["y"] = GY - 6 * math.sin(t * 8)
    elif t < T_GL1:    # the lift + glide
        q = seg(t, T_LIFT0, T_GL1)
        x = lerp(C2 + R2, XLIFT1, eio(seg(t, T_LIFT1, T_GL1)))
        s["ex"], s["kind"] = "none", "pleased"
        s["d"] = 1
        s["feet"] = [(0, 0, 0), (-20, 40 * eio(seg(t, T_LIFT0, T_LIFT1)), 20)]
        s["rot"] = -4
        nx, ny = n_lift_pos(t)
        s["arms"] = [("U", (nx - 40, ny + NR - 8)), ("U2", (nx + 40, ny + NR - 8))]
        s["y"] = GY + 6 * eio(seg(t, T_LIFT0, T_LIFT1))
    else:              # ending
        x = XLIFT1
        s["d"] = -1
        if t < T_DOWN1:
            q = seg(t, T_GL1, T_DOWN1)
            nx, ny = n_lift_pos(t)
            s["arms"] = [("U", (lerp(nx + 40, x - 80, q), lerp(ny + NR, GY - 160, q)))]
            s["ex"], s["kind"] = "none", "pleased"
        elif t < T_NOTICE:
            s["ex"], s["kind"] = "none", "pleased"
            s["arms"] = [("L", (x - 150, GY - 60))]
        elif t < T_CROSS:
            s["ex"], s["look"] = "shock", (0, 0.3)
            s["kind"] = "blush"
        else:
            q = eout(seg(t, T_CROSS, T_CROSS + 0.2))
            s["ex"], s["look"], s["kind"] = "grumpy", (-0.4, 0), "blush"
            s["arms"] = [("L", (lerp(x - 150, x + 50, q), GY + 62)), ("R", (lerp(x + 150, x - 50, q), GY + 56))]
            s["rot"] = 4 * eout(seg(t, T_CROSS, T_CROSS + 0.2))
        if t >= T_CROSS:
            s["sy"] = 1 + wob(t, T_CROSS, 0.06)
    s["x"] = x
    return s


# ---------------------------------------------------------------- NIBBO
def n_pos_x(t):
    """Nibbo x (cheap, used by Grumpo)."""
    return n_state(t)["x"]


def n_hand_offer(t):
    n = n_state(t)
    return n["x"] + 128, n["y"] + 4


def n_lift_pos(t):
    g_x = lerp(C2 + R2, XLIFT1, eio(seg(t, T_LIFT1, T_GL1))) if t < T_GL1 else XLIFT1
    top = GY - GR - 6
    above = (g_x, top - SKH - NR + 4)
    if t < T_LIFT1:
        q = eio(seg(t, T_LIFT0, T_LIFT1))
        x, y = arc(q, (C2 - R2, NY), above, 120)
        return x, y
    if t < T_GL1:
        return above[0], above[1] - 6 * math.sin((t - T_LIFT1) * 6)
    q = seg(t, T_GL1, T_DOWN1)
    return arc(q, above, (XLIFT1 - 250, NY), 60)


def n_state(t):
    s = dict(x=NXW, y=NY, rot=0.0, sx=1.0, sy=1.0, mode="front", ex="nervous", kind=None, look=(0, 0),
             arms=[], feet=list(STAND), d=1, cap=0.0, depth=0.0, belly=False)
    x, y = NXW, NY
    wall_hands = [("L", (-12, FLOOR - WH - 6)), ("L2", (18, FLOOR - WH - 2))]
    if t < T_LET:      # clinging to the wall
        sc = math.sin(t * 19)
        s["feet"] = [(14 * sc, max(0, 14 * sc), 10 * sc), (-14 * sc, max(0, -14 * sc), -10 * sc)]
        s["rot"] = 3 * math.sin(t * 9)
        x = NXW + 4 * math.sin(t * 11)
        s["arms"] = list(wall_hands)
        if t < 1.6:
            s["ex"], s["look"] = "nervous", (1, 0)
        elif t < 2.6:
            s["ex"] = "uhoh"
            s["cap"] = 1.0 if t < 2.35 else 1 - seg(t, 2.35, 2.55)
            if t >= 2.35:
                s["rot"] = 16 * math.sin((t - 2.35) * 50)
        elif t < 3.3:
            s["ex"] = "happy"
        else:
            s["ex"] = "wow"
    elif t < T_COLL:   # lets go, wobbles, speeds out of control
        if t < T_FAST:
            q = seg(t, T_LET, T_FAST)
            x = lerp(NXW, 250, q) + 18 * math.sin(q * 9)
            s["ex"] = "nervous"
        else:
            q = seg(t, T_FAST, T_COLL)
            x = lerp(250 + 18 * math.sin(9), C1 - R1, ein(q))
            s["ex"] = "uhoh"
            s["rot"] = 10
        w = (t - T_LET) * 14
        s["rot"] += 12 * math.sin(w * 0.7)
        s["feet"] = [(22 * math.sin(w), max(0, 18 * math.cos(w)), 14 * math.sin(w)), (-22 * math.sin(w), max(0, -18 * math.cos(w)), -14 * math.sin(w))]
        a1, a2 = w * 1.2, w * 1.2 + math.pi
        s["arms"] = [("L", (x - 130 + 40 * math.cos(a1), NY - 70 + 50 * math.sin(a1))),
                     ("R", (x + 130 + 40 * math.cos(a2), NY - 70 + 50 * math.sin(a2)))]
    elif t < T_FLING:  # spinning together
        x, dep = orbit_pos(t, "n")
        s["depth"] = dep
        s["mode"] = "spin"
        s["ang"] = 2 * math.pi * 6 * (t - T_COLL)
        s["ex"] = "wow"
    elif t < T_CH1:    # flung left, spins on his bottom, dizzy
        if t < T_FLING + 0.25:
            q = seg(t, T_FLING, T_FLING + 0.25)
            x, y = arc(q, (C1 - R1 * math.cos(orbit_a(T_FLING - 1e-4)[0]) * -1 if False else C1 + R1 * math.cos(orbit_a(T_FLING - 1e-4)[0]), NY), (440, FLOOR - NR), 90)
            s["ex"] = "wow"
        else:
            q = seg(t, T_FLING + 0.25, 6.7)
            x = lerp(440, 330, eout(q))
            y = FLOOR - NR
            s["rot"] = 760 * eout(q)
            s["ex"] = "dizzy"
        s["d"] = -1
    elif t < T_PUSH1:  # pushed back to the wall
        q = eio(seg(t, T_CH1, T_PUSH1))
        x = lerp(330, NXW, q)
        y = lerp(FLOOR - NR, NY, q)
        s["ex"] = "dizzy" if q < 0.5 else "happy"
        if q > 0.8:
            s["arms"] = list(wall_hands)
    elif t < T_WAG1:   # nods
        s["arms"] = list(wall_hands)
        y = NY + 6 * abs(math.sin((t - T_PUSH1) * 9))
        s["ex"] = "happy"
        s["look"] = (1, 0)
    elif t < T_FLOP0:  # skates slowly split
        q = eio(seg(t, T_WAG1 + 0.02, T_FLOP0))
        s["feet"] = [(-46 * q, 0, -6 * q), (58 * q, 0, 6 * q)]
        y = NY + 34 * q
        s["arms"] = [("L", (-12, FLOOR - WH - 6)), ("L2", (lerp(18, 6, q), FLOOR - WH - 2))]
        s["ex"] = "happy" if q < 0.35 else ("nervous" if q < 0.8 else "uhoh")
        s["rot"] = 4 * q * math.sin(t * 30)
    elif t < T_FLOP1:  # flop onto the belly
        q = ein(seg(t, T_FLOP0, T_FLOP1))
        s["rot"] = 90 * q
        y = lerp(NY + 34, FLOOR - NR, q)
        s["feet"] = [(-46, 0, 0), (58 * (1 - q), 0, 0)]
        s["ex"] = "uhoh"
    elif t < T_SLED1:  # penguin slide (Grumpo lands on him at T_LAND)
        q = seg(t, T_FLOP1, T_SLED1)
        s["rot"] = 90
        s["belly"] = True
        if t < T_LAND:
            x = lerp(NXW, XLAND, seg(t, T_FLOP1, T_LAND) ** 1.1)
            s["ex"] = "joy"
        else:
            x = lerp(XLAND, XR - NR, seg(t, T_LAND, T_SLED1))
            s["ex"] = "wow"
            s["sy"] = 1 - wob(t, T_LAND, 0.25)
            s["sx"] = 1 + wob(t, T_LAND, 0.25)
        y = FLOOR - NR
        s["feet"] = [(0, 0, 0), (0, 8, 0)]
    elif t < T_STAND0:  # smashed on the wall, peels off, dizzy
        if t < 12.0:
            sq = 0.58 + wob(t, T_SLED1, -0.1, 25, 10)
            s["sy"], s["rot"] = sq, 90
            x = XR - NR * sq
            s["ex"] = "dizzy"
        elif t < 12.35:
            q = eio(seg(t, 12.0, 12.35))
            s["sy"] = lerp(0.58, 1, q)
            s["rot"] = lerp(90, 0, q)
            x = lerp(XR - NR * 0.58, 1360, q)
            s["ex"] = "dizzy"
        else:
            x = 1360
            s["rot"] = 10 * math.sin(t * 7)
            s["ex"] = "dizzy"
        y = FLOOR - NR * (s["sy"] if s["rot"] == 90 else 1)
        if 12.0 <= t:
            y = FLOOR - NR
    elif t < T_NGLIDE0:  # stands up… balance! I can skate!
        q = eio(seg(t, T_STAND0, T_STAND1))
        x = 1360
        y = lerp(FLOOR - NR, NY, q)
        if t < T_STAND1:
            s["rot"] = 14 * math.sin(t * 24) * (1 - q * 0.5)
            s["ex"] = "nervous"
            s["arms"] = [("L", (x - 140, NY - 40 + 20 * math.sin(t * 24))), ("R", (x + 140, NY - 40 - 20 * math.sin(t * 24)))]
        else:
            s["ex"] = "wow"
            s["arms"] = [("L", (x - 150, NY - 30)), ("R", (x + 150, NY - 30))]
    elif t < T_F3:     # glides away gracefully, watches the slip
        q = eio(seg(t, T_NGLIDE0, T_NGLIDE1))
        x = lerp(1360, NXG, q)
        s["d"] = -1
        s["rot"] = -6 * math.sin(math.pi * q)
        if t < T_NGLIDE1:
            s["feet"] = [(0, 0, 0), (-16, 24 * math.sin(math.pi * q), 12)]
            s["ex"] = "joy"
            s["arms"] = [("L", (x - 160, NY - 40)), ("R", (x + 160, NY - 20))]
        else:
            s["ex"] = "wow" if t < T_FLIP0 + 0.3 else "uhoh"
            s["d"] = 1
            s["look"] = (1, 0)
    elif t < T_PULL1:  # comes over, mini stop, offers a hand, pulls
        s["d"] = 1
        if t < T_NCOME0:
            x = NXG
            s["ex"] = "uhoh"
            y = NY - 30 * math.sin(math.pi * seg(t, T_F3, T_F3 + 0.3))
        elif t < T_NCOME1:
            q = eio(seg(t, T_NCOME0, T_NCOME1))
            x = lerp(NXG, NXH, q)
            s["ex"] = "happy"
            s["rot"] = -10 * math.sin(math.pi * seg(t, T_NCOME1 - 0.25, T_NCOME1))
        else:
            x = NXH
            s["ex"] = "happy"
            s["look"] = (1, 0.4)
            if t >= T_OFFER0:
                q = eout(seg(t, T_OFFER0, T_OFFER1))
                hx, hy = lerp(x + 70, x + 128, q), lerp(NY + 40, NY + 4, q)
                if t >= T_PULL0:
                    q2 = eio(seg(t, T_PULL0, T_PULL1))
                    hx, hy = lerp(x + 128, x + 140, q2), lerp(NY + 4, NY - 30, q2)
                    s["rot"] = -14 * math.sin(math.pi * q2)
                    s["ex"] = "nervous" if q2 < 0.7 else "joy"
                s["arms"] = [("R", (hx, hy))]
    elif t < T_PAIR1:  # pair spin
        x, dep = orbit_pos(t, "n")
        s["depth"] = dep
        s["ex"] = "joy"
        gx = orbit_pos(t, "g")[0]
        mx = (x + gx) / 2
        s["arms"] = [("R", (mx, NY - 20)), ("R2", (mx, NY + 10))]
        s["d"] = 1 if gx > x else -1
        q = seg(t, T_PAIR0, T_PAIR1)
        s["feet"] = [(0, 0, 0), (-12, 22 * eio(seg(q, 0, 0.2)), 12)]
        y = NY - 6 * math.sin(t * 8 + 1)
    elif t < T_DOWN1:  # lifted
        x, y = n_lift_pos(t)
        s["ex"] = "joy"
        k = eio(seg(t, T_LIFT0, T_LIFT1))
        s["arms"] = [("L", (x - 120 - 30 * k, y - 60 * k)), ("R", (x + 120 + 30 * k, y - 60 * k))]
        s["feet"] = [(0, 0, 0), (-10, 30 * k, 16)]
        s["d"] = 1
    else:              # ending: giggle + wink
        x = XLIFT1 - 250
        y = NY - 10 * math.sin(math.pi * seg(t, T_DOWN1, T_DOWN1 + 0.2)) + 0
        s["d"] = 1
        s["look"] = (1, 0)
        if t < T_CROSS:
            s["ex"] = "joy"
        elif t < 24.15:
            s["ex"], s["kind"] = "none", "giggle"
            s["sy"] = 1 + 0.04 * math.sin(t * 40)
            s["arms"] = [("R", (x + 30, y + 30))]
        else:
            s["ex"], s["kind"] = "none", "wink"
    s["x"], s["y"] = x, y
    return s


# ---------------------------------------------------------------- drawing characters
def nib_face(x, y, r, rot, sx, sy, kind, look=(0, 0), t=0.0):
    f = r / 48 * 1.05
    d = "#2a1a10"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    cheeks = '<ellipse cx="-26" cy="10" rx="8" ry="5" fill="#ff8a6a" opacity="0.6"/><ellipse cx="26" cy="10" rx="8" ry="5" fill="#ff8a6a" opacity="0.6"/>'
    if kind == "giggle":
        o.append(f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-12 8 q12 16 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>' + cheeks)
    elif kind == "wink":
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -3 q7 -7 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 9 q10 12 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>' + cheeks)
    o.append('</g>')
    return "".join(o)


def arm_paths(cx, cy, rot, sx, sy, arms, sh_x, sh_y, width, ink, fill, hand_r, stroke, extra_finger=None):
    back, front = [], []
    for side, (tx, ty) in arms:
        sg = -1 if side in ("L", "L2", "U") else 1
        ax, ay = rotp(cx, cy, rot, sg * sh_x * sx, (sh_y + (26 if side in ("L2", "R2") else 0)) * sy)
        sag = 14 if ty > ay - 30 else -14
        mx, my = (ax + tx) / 2, (ay + ty) / 2 + sag
        back.append(f'<path d="M{ax:.1f} {ay:.1f} Q {mx:.1f} {my:.1f} {tx:.1f} {ty:.1f}" fill="none" stroke="{ink}" stroke-width="{width}" stroke-linecap="round"/>')
        front.append(hand(tx, ty, fill, stroke, hand_r, 5))
    return back, front


def finger(x, y, ink, fill, up=True):
    return (f'<path d="M{x:.1f} {y-4:.1f} V{y-34:.1f}" stroke="{OL}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="M{x:.1f} {y-4:.1f} V{y-34:.1f}" stroke="{fill}" stroke-width="8" stroke-linecap="round"/>')


def draw_grumpo(ctx, g, t):
    s = GS
    o = []
    h = FLOOR - (g["y"] + GR)
    if not (T_F2 - 0.05 <= t < T_POP0 + 0.25):
        o.append(shadow(g["x"], FLOOR + 4, 120, cl(1 - h / 450, 0.2, 1)))
    o.append(skates(g["x"], g["y"], GR, g["sx"], g["sy"], g["rot"], g["feet"], "g", g["d"]))
    ink = mix_hex(INK, "#3a0505", g["red"])
    gf = mix_hex(GFILL, "#ff6a52", g["red"])
    back, front = arm_paths(g["x"], g["y"], g["rot"], g["sx"], g["sy"], g["arms"], 100 * s, 22 * s, 13, ink, gf, 16, OL)
    if g["mode"] == "spin":
        c = math.cos(g["ang"])
        k = 0.78 + 0.22 * abs(c)
        if c > -0.25:
            o += back
            o.append(grumpo(ctx, g["x"], g["y"], s, g["ex"], g["red"], "none", (math.sin(g["ang"]) * 1.0, 0), g["rot"], k * g["sx"], g["sy"], False, 0, None, g["steam"], t))
            if g["kind"]:
                o.append(grumpo_extra(g["x"], g["y"], s, g["rot"], k * g["sx"], g["sy"], g["kind"], t, g["red"]))
        else:
            o += back
            o.append(grumpo_back(ctx, g["x"], g["y"], s, g["rot"], k * g["sx"], g["sy"]))
        # whirl lines
        for j in range(3):
            a0 = g["ang"] * 0.5 + j * 2.1
            ry = 30 + j * 46
            o.append(f'<path d="M{g["x"]-GR*1.05:.1f} {g["y"]-60+ry:.1f} Q {g["x"]:.1f} {g["y"]-40+ry+26*math.sin(a0):.1f} {g["x"]+GR*1.05:.1f} {g["y"]-60+ry:.1f}" '
                     f'fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.55" stroke-dasharray="70 60" stroke-dashoffset="{(g["ang"]*40) % 130:.0f}"/>')
    else:
        o += back
        o.append(grumpo(ctx, g["x"], g["y"], s, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, g["steam"], t))
        if g["kind"]:
            o.append(grumpo_extra(g["x"], g["y"], s, g["rot"], g["sx"], g["sy"], g["kind"], t, g["red"]))
    if g["cap"] > 0:
        o.append(snowcap(g["x"], g["y"], GR, g["rot"], g["sx"], g["sy"], g["cap"]))
    o += front
    if g.get("finger"):
        hx, hy = g["arms"][0][1]
        o.append(finger(hx, hy - 8, ink, gf))
    if g.get("finger_l"):
        hx, hy = g["arms"][0][1]
        o.append(finger(hx, hy - 8, ink, gf))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    o = []
    h = FLOOR - (n["y"] + NR)
    o.append(shadow(n["x"], FLOOR + 4, 100, cl(1 - h / 450, 0.2, 1)))
    o.append(skates(n["x"], n["y"], NR, n["sx"], n["sy"], n["rot"], n["feet"], "n", n["d"]))
    back, front = arm_paths(n["x"], n["y"], n["rot"], n["sx"], n["sy"], n["arms"], 86, 10, 10, NS, NB, 13, NS)
    if n["mode"] == "spin":
        c = math.cos(n.get("ang", 0))
        k = 0.78 + 0.22 * abs(c)
        if c > -0.25:
            o += back
            o.append(nibbo(ctx, n["x"], n["y"], NR, n["ex"], rot=n["rot"], sx=k * n["sx"], sy=n["sy"]))
            o.append(helmet(n["x"], n["y"], NR, n["rot"], k * n["sx"], n["sy"]))
        else:
            o += back
            o.append(nibbo_back(ctx, n["x"], n["y"], NR, n["rot"], k * n["sx"], n["sy"]))
            o.append(helmet(n["x"], n["y"], NR, n["rot"], k * n["sx"], n["sy"], True))
    else:
        o += back
        o.append(nibbo(ctx, n["x"], n["y"], NR, n["ex"], rot=n["rot"], sx=n["sx"], sy=n["sy"]))
        if n["kind"]:
            o.append(nib_face(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], n["kind"], n["look"], t))
        o.append(helmet(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"]))
    if n["cap"] > 0:
        o.append(snowcap(n["x"], n["y"] - 18, NR, n["rot"], n["sx"], n["sy"], n["cap"]))
    o += front
    return "".join(o)


# ---------------------------------------------------------------- world
def pine(x, y, s=1.0, far=False):
    if far:
        return (f'<path d="M{x} {y-150*s:.1f} L{x+44*s:.1f} {y-60*s:.1f} H{x+24*s:.1f} L{x+60*s:.1f} {y} H{x-60*s:.1f} L{x-24*s:.1f} {y-60*s:.1f} H{x-44*s:.1f}Z" fill="#3c5a8a"/>'
                f'<path d="M{x} {y-150*s:.1f} L{x+18*s:.1f} {y-114*s:.1f} Q {x} {y-104*s:.1f} {x-18*s:.1f} {y-114*s:.1f}Z" fill="#dfe9fb"/>')
    return (f'<rect x="{x-9*s:.1f}" y="{y-30*s:.1f}" width="{18*s:.1f}" height="{34*s:.1f}" fill="#6a4630" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x} {y-250*s:.1f} L{x+62*s:.1f} {y-140*s:.1f} H{x+34*s:.1f} L{x+92*s:.1f} {y-28*s:.1f} H{x-92*s:.1f} L{x-34*s:.1f} {y-140*s:.1f} H{x-62*s:.1f}Z" '
            f'fill="#2f7a63" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x} {y-250*s:.1f} L{x+62*s:.1f} {y-140*s:.1f} H{x+34*s:.1f} L{x+92*s:.1f} {y-28*s:.1f} H{x+10*s:.1f} Z" fill="#245f4d"/>'
            f'<path d="M{x} {y-250*s:.1f} L{x+26*s:.1f} {y-204*s:.1f} Q {x} {y-192*s:.1f} {x-26*s:.1f} {y-204*s:.1f}Z" fill="#ffffff" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M{x-62*s:.1f} {y-140*s:.1f} Q {x-40*s:.1f} {y-128*s:.1f} {x-28*s:.1f} {y-142*s:.1f} M{x+62*s:.1f} {y-140*s:.1f} Q {x+44*s:.1f} {y-126*s:.1f} {x+30*s:.1f} {y-142*s:.1f}" stroke="#ffffff" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x-92*s:.1f} {y-28*s:.1f} Q {x-60*s:.1f} {y-16*s:.1f} {x-40*s:.1f} {y-30*s:.1f} M{x+92*s:.1f} {y-28*s:.1f} Q {x+66*s:.1f} {y-14*s:.1f} {x+44*s:.1f} {y-30*s:.1f}" stroke="#ffffff" stroke-width="9" fill="none" stroke-linecap="round"/>')


BULBS = ["#ff5a6e", "#ffd23a", "#5fd3ff", "#7be08a", "#ff9a3a"]


def lights(t, flash=0.0):
    """two light poles and a sagging string of bulbs."""
    o = []
    y0 = FLOOR - 640
    xa, xb = -150, XR + 150
    for px in (xa, xb):
        o.append(f'<rect x="{px-10}" y="{y0-20}" width="20" height="{FLOOR-y0+20}" fill="#3a3550" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{px-26}" y="{y0-44}" width="52" height="30" rx="8" fill="#4a4566" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{px}" cy="{y0-12}" rx="20" ry="9" fill="#fff4c0"/>')
    n = 22
    pts = []
    for k in range(n + 1):
        q = k / n
        pts.append((lerp(xa, xb, q), y0 + 150 * 4 * q * (1 - q)))
    o.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + f'" fill="none" stroke="{OL}" stroke-width="5"/>')
    for k, (x, y) in enumerate(pts[1:-1]):
        c = BULBS[k % len(BULBS)]
        tw = 0.55 + 0.45 * math.sin(t * 3 + k * 1.7)
        g = cl(0.35 + 0.4 * tw + flash)
        o.append(f'<circle cx="{x:.1f}" cy="{y+18:.1f}" r="{30 + 14*flash:.1f}" fill="{c}" opacity="{0.22*g:.2f}"/>'
                 f'<rect x="{x-5:.1f}" y="{y:.1f}" width="10" height="8" fill="#4a4566"/>'
                 f'<ellipse cx="{x:.1f}" cy="{y+18:.1f}" rx="9" ry="12" fill="{c}" stroke="{OL}" stroke-width="3.5"/>'
                 f'<ellipse cx="{x-3:.1f}" cy="{y+13:.1f}" rx="3" ry="4" fill="#fff" opacity="0.8"/>')
    return "".join(o)


def background(t, ctx, flash=0.0):
    o = [f'<rect x="-1200" y="-400" width="4600" height="{FLOOR+400}" fill="url(#night)"/>']
    for k in range(60):
        x = -900 + (k * 197) % 3400
        y = 260 + (k * 113) % 900
        tw = 0.5 + 0.5 * math.sin(t * 2 + k)
        o.append(f'<circle cx="{x}" cy="{y}" r="{2.5 + (k % 3)}" fill="#ffffff" opacity="{0.35 + 0.5*tw:.2f}"/>')
    # moon
    o.append('<circle cx="1180" cy="760" r="150" fill="url(#moonglow)"/>'
             '<circle cx="1180" cy="760" r="62" fill="#fff8dc"/><circle cx="1160" cy="745" r="11" fill="#efe4bb"/><circle cx="1200" cy="782" r="8" fill="#efe4bb"/>')
    # far snowy hills + far pines
    o.append(f'<path d="M-1200 {FLOOR-300} ' + " ".join(
        f"Q {x+200} {FLOOR-470-50*math.sin(x/310)} {x+400} {FLOOR-310-30*math.cos(x/200)}" for x in range(-1200, 3400, 400)) +
        f' V{FLOOR} H-1200Z" fill="#7d8fc4"/>')
    for k, x in enumerate(range(-1100, 3300, 170)):
        o.append(pine(x + 40 * math.sin(k * 1.3), FLOOR - 250 + 20 * math.cos(k), 0.75, far=True))
    o.append(f'<path d="M-1200 {FLOOR-200} ' + " ".join(
        f"Q {x+260} {FLOOR-300} {x+520} {FLOOR-210}" for x in range(-1200, 3400, 520)) + f' V{FLOOR} H-1200Z" fill="#a9b9e4"/>')
    o.append(f'<rect x="-1200" y="{FLOOR-420}" width="4600" height="300" fill="url(#haze2)"/>')
    # near pines behind the rink
    for x, s in ((-420, 1.3), (-250, 0.95), (300, 0.8), (980, 0.85), (1700, 1.25), (1960, 0.9), (2250, 1.2)):
        o.append(pine(x, FLOOR - 150, s))
    o.append(lights(t, flash))
    return "".join(o)


def rink_back():
    """ice floor seen in perspective + back boards."""
    o = []
    bt, bb = FLOOR - 250, FLOOR - 92       # back boards top / bottom
    o.append(f'<rect x="{XL-WT}" y="{bt}" width="{XR-XL+2*WT}" height="{bb-bt}" fill="#eef3fb" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{XL-WT}" y="{bb-22}" width="{XR-XL+2*WT}" height="22" fill="#f2c94a" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="{XL-WT}" y="{bt-14}" width="{XR-XL+2*WT}" height="18" rx="8" fill="#3a7ad6" stroke="{OL}" stroke-width="5"/>')
    for x in range(XL + 120, XR, 150):
        o.append(f'<path d="M{x} {bt+6} V{bb-24}" stroke="#c9d3e6" stroke-width="5"/>')
    # boards' shadow on the ice + ice surface band
    o.append(f'<rect x="{XL}" y="{bb}" width="{XR-XL}" height="{FLOOR-bb}" fill="url(#icefloor)"/>')
    o.append(f'<rect x="{XL}" y="{bb}" width="{XR-XL}" height="14" fill="#9fb3d8" opacity="0.45"/>')
    for k in range(14):
        x = 40 + k * 108
        o.append(f'<path d="M{x} {FLOOR-20-(k*17)%50} q{80+(k*13)%40} {-6-(k%3)*3} {150+(k*7)%60} {2}" stroke="#ffffff" stroke-width="3" fill="none" opacity="0.75"/>')
    o.append(f'<path d="M{XL+60} {FLOOR-60} H{XR-60}" stroke="#ffffff" stroke-width="10" opacity="0.35" stroke-dasharray="140 120"/>')
    # centre line (red) + faint blue lines in perspective
    o.append(f'<path d="M{XL+XR/2-14} {bb} L{XL+XR/2-26} {FLOOR}" stroke="#e8505a" stroke-width="10" opacity="0.5"/>'
             f'<path d="M{XL+XR*0.25} {bb} L{XL+XR*0.25-18} {FLOOR} M{XL+XR*0.75} {bb} L{XL+XR*0.75-18} {FLOOR}" stroke="#5a8ae0" stroke-width="8" opacity="0.45"/>')
    return "".join(o)


def ground(t, crack=0.0):
    o = []
    # outside: snow-covered ground
    o.append(f'<rect x="-1200" y="{FLOOR}" width="4600" height="900" fill="url(#dirt2)"/>')
    for k in range(70):
        x = -1100 + k * 62 + 25 * math.sin(k * 3.1)
        y = FLOOR + 120 + (k * 137) % 420
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{9 + (k*5) % 8}" ry="{5 + (k*3) % 4}" fill="#6e4429" opacity="0.6"/>')
    for (x, y, rx, ry) in [(-300, 2010, 46, 28), (-700, 1960, 36, 22), (1760, 2060, 52, 30), (2150, 1950, 40, 24)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    o.append(f'<rect x="-1200" y="{FLOOR-6}" width="4600" height="52" fill="#f4f8ff" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-1200" y="{FLOOR+26}" width="4600" height="16" fill="#c9d8f2"/>')
    # rink slab cross-section
    x0, x1 = XL - WT - 30, XR + WT + 30
    o.append(f'<rect x="{x0}" y="{FLOOR+60}" width="{x1-x0}" height="110" fill="#9aa3b4" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{x0}" y="{FLOOR+150}" width="{x1-x0}" height="22" fill="#f2c46a" stroke="{OL}" stroke-width="4"/>')
    for k in range(int((x1 - x0) / 32)):
        xx = x0 + 10 + k * 32
        o.append(f'<path d="M{xx} {FLOOR+152} l14 18" stroke="#d99a3a" stroke-width="4"/>')
    for k in range(23):
        px = XL + 20 + k * 66
        o.append(f'<circle cx="{px}" cy="{FLOOR+104}" r="15" fill="#cfefff" stroke="{OL}" stroke-width="4.5"/>'
                 f'<circle cx="{px}" cy="{FLOOR+104}" r="7" fill="#7cc4f0"/><path d="M{px-9} {FLOOR+92} a12 12 0 0 1 9 -3" stroke="#fff" stroke-width="3" fill="none"/>')
    for k in range(12):
        o.append(f'<circle cx="{XL+80+k*120+(k*37)%50}" cy="{FLOOR+76+(k*29)%60}" r="{3+(k%3)}" fill="#7d8698"/>')
    # ice slab
    o.append(f'<rect x="{XL}" y="{FLOOR-2}" width="{XR-XL}" height="64" fill="url(#iceslab)" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{XL+4} {FLOOR+6} H{XR-4}" stroke="#ffffff" stroke-width="6" opacity="0.9"/>')
    for k in range(26):
        o.append(f'<circle cx="{XL+30+k*57+(k*23)%30}" cy="{FLOOR+22+(k*31)%32}" r="{2+(k%3)}" fill="#ffffff" opacity="0.8"/>')
    for k in range(8):
        x = XL + 90 + k * 190
        o.append(f'<path d="M{x} {FLOOR+16} l40 30 M{x+70} {FLOOR+12} l26 20" stroke="#ffffff" stroke-width="3" opacity="0.5"/>')
    # cracks
    if crack > 0:
        o.append(cracks(crack))
    # end walls (cut-away)
    for wx in (XL - WT, XR):
        o.append(f'<rect x="{wx}" y="{FLOOR-WH}" width="{WT}" height="{WH+64}" fill="#f4f7fc" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{wx+WT-12 if wx < 0 else wx}" y="{FLOOR-WH+8}" width="12" height="{WH+52}" fill="#d3dceb"/>'
                 f'<rect x="{wx}" y="{FLOOR-34}" width="{WT}" height="34" fill="#f2c94a" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="{wx-8}" y="{FLOOR-WH-14}" width="{WT+16}" height="20" rx="9" fill="#3a7ad6" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{wx-2} {FLOOR-WH-8} h{WT+4}" stroke="#7fb0ff" stroke-width="4"/>')
    return "".join(o)


def cracks(k):
    """ice cracks under Grumpo's landing spot (k 0..1 grows)."""
    x = XFALL
    rays = [(-1, -1.0, 210), (-1, -0.2, 300), (1, -0.15, 330), (1, -0.9, 190), (-1, 0.6, 140), (1, 0.7, 150)]
    o = []
    for j, (dx, sl, L) in enumerate(rays):
        L *= k
        pts = [(x, FLOOR)]
        n = 5
        for i in range(1, n + 1):
            q = i / n
            px = x + dx * L * q
            py = FLOOR + 4 + abs(sl) * 50 * q + (8 if i % 2 else -6)
            pts.append((px, min(FLOOR + 56, py)))
        d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
        o.append(f'<path d="{d}" fill="none" stroke="#3e5f94" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linejoin="round" transform="translate(-2 -2)"/>')
    # surface crack star (on the ice band)
    for j in range(7):
        a = math.radians(180 + j * 30)
        L = (150 + 90 * (j % 2)) * k
        o.append(f'<path d="M{x} {FLOOR-8} l{L*0.5*math.cos(a):.1f} {L*0.5*math.sin(a)*0.22+4*(j%2):.1f} l{L*0.5*math.cos(a+0.2):.1f} {L*0.5*math.sin(a+0.2)*0.22:.1f}" fill="none" stroke="#4a6ea6" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(o)


def snowbank(front=True):
    p = (f"M{XR+WT} {FLOOR+4} Q {XR+WT+30} {FLOOR-110} {BANKX-150} {FLOOR-190} Q {BANKX-30} {FLOOR-245} {BANKX+80} {FLOOR-206} "
         f"Q {BANKX+220} {FLOOR-160} {BANKX+300} {FLOOR-50} Q {BANKX+330} {FLOOR} {BANKX+340} {FLOOR+4}Z")
    o = [f'<path d="{p}" fill="#f6f9ff" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>',
         f'<path d="M{BANKX+80} {FLOOR-176} Q {BANKX+220} {FLOOR-140} {BANKX+262} {FLOOR-36} Q {BANKX+180} {FLOOR-10} {BANKX+40} {FLOOR-24}Z" fill="#d6e2f6"/>',
         f'<path d="M{BANKX-160} {FLOOR-180} Q {BANKX-60} {FLOOR-230} {BANKX+20} {FLOOR-220}" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round"/>']
    for k in range(6):
        o.append(f'<circle cx="{XR+WT+90+k*60}" cy="{FLOOR-60-(k*23)%50}" r="4" fill="#c4d4ee"/>')
    return "".join(o)


def left_stuff():
    o = []
    # bench with a pair of spare skates + sign post (skate icon)
    bx = -330
    o.append(f'<rect x="{bx-110}" y="{FLOOR-88}" width="220" height="20" rx="6" fill="#b07a45" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{bx-96}" y="{FLOOR-68}" width="14" height="64" fill="#6a4630" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{bx+82}" y="{FLOOR-68}" width="14" height="64" fill="#6a4630" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M{bx-110} {FLOOR-96} q110 -14 220 0" stroke="#ffffff" stroke-width="10" fill="none" stroke-linecap="round"/>')
    o.append(skate(bx - 30, FLOOR - 134, 1, "n", 0, 0.9))
    o.append(skate(bx + 40, FLOOR - 134, -1, "n", 8, 0.9))
    sx = -130
    o.append(f'<rect x="{sx-8}" y="{FLOOR-330}" width="16" height="330" fill="#6a4630" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{sx-70}" y="{FLOOR-400}" width="140" height="100" rx="16" fill="#3a7ad6" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{sx-70} {FLOOR-404} q70 -18 140 0" stroke="#ffffff" stroke-width="12" fill="none" stroke-linecap="round"/>')
    o.append(f'<g transform="translate({sx-10} {FLOOR-376}) scale(1.25)">' + skate(0, 0, 1, "g", 0, 1.0) + '</g>')
    return "".join(o)


EXTRA_DEFS = (
    '<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141a44"/><stop offset="0.55" stop-color="#2f3a80"/>'
    '<stop offset="0.85" stop-color="#6c5fa8"/><stop offset="1" stop-color="#b48ab8"/></linearGradient>'
    '<radialGradient id="moonglow"><stop offset="0.35" stop-color="#fff8dc" stop-opacity="0.7"/><stop offset="1" stop-color="#fff8dc" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="haze2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c8d4f4" stop-opacity="0"/><stop offset="1" stop-color="#c8d4f4" stop-opacity="0.45"/></linearGradient>'
    '<linearGradient id="icefloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfd2f0"/><stop offset="1" stop-color="#e9f4ff"/></linearGradient>'
    '<linearGradient id="iceslab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e4f6ff"/><stop offset="1" stop-color="#a9dcf6"/></linearGradient>'
)


# ---------------------------------------------------------------- camera
def _c(cx, z, fl=1400):
    return (cx, FLOOR - (fl - 960) / z, z)


CK = [(0.0, _c(365, 1.48)), (1.9, _c(360, 1.52)), (2.6, _c(450, 1.40)), (3.2, _c(470, 1.32)), (4.4, _c(480, 1.32)),
      (5.1, _c(600, 1.42)), (5.85, _c(640, 1.38)), (6.3, _c(980, 1.32)), (6.9, _c(1190, 1.44)), (7.7, _c(1190, 1.46)),
      (8.1, _c(700, 1.34)), (8.55, _c(370, 1.46)), (9.5, _c(370, 1.54)), (10.12, _c(380, 1.48)), (10.6, _c(1000, 1.27, 1520)),
      (11.3, _c(1180, 1.28, 1520)), (11.75, _c(1380, 1.30, 1480)), (12.4, _c(1570, 1.34)),
      (13.3, _c(1560, 1.36)), (13.75, _c(1500, 1.27, 1510)), (14.3, _c(1220, 1.30, 1480)), (14.9, _c(1030, 1.34)),
      (15.6, _c(880, 1.32, 1480)), (16.1, _c(800, 1.44)), (17.0, _c(770, 1.50)), (18.4, _c(760, 1.48)),
      (19.0, _c(750, 1.34, 1440)), (20.9, _c(760, 1.32, 1500)), (21.5, _c(900, 1.28, 1560)), (22.5, _c(980, 1.32, 1520)),
      (23.0, _c(935, 1.56, 1420)), (DUR, _c(935, 1.62, 1420))]
SHAKES = [(T_SPRAYHIT, 3, 0.2), (T_COLL, 8, 0.3), (T_F1, 7, 0.25), (T_WALL1, 10, 0.35), (T_LAND, 9, 0.3),
          (T_SLED1, 9, 0.3), (T_F2, 8, 0.3), (T_POP0, 6, 0.25), (T_F3, 18, 0.5), (T_SCORE, 4, 0.25)]


def camera(t):
    cx, cy, z = kf(t, CK)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def counter_layer(t):
    if t >= T_SCORE:
        return counter(t, "10/10", "SCORE", bump_t=T_SCORE)
    falls = 0 + (t >= T_F1) + (t >= T_F2) + (t >= T_F3)
    bt = [T_F1, T_F2, T_F3][falls - 1] if falls else None
    return counter(t, falls, "FALLS", bump_t=bt)


def frame(t):
    ctx = Ctx()
    g = g_state(t)
    n = n_state(t)
    flash = 0.6 * math.exp(-3 * (t - T_SCORE)) if t >= T_SCORE else 0.0
    L = [background(t, ctx, flash), left_stuff(), rink_back()]
    crack = eout(seg(t, T_F3, T_F3 + 0.35)) if t >= T_F3 else 0.0
    L.append(ground(t, crack))
    # skate trail glints on the ice
    if T_PAIR0 <= t < T_GL1:
        q = seg(t, T_PAIR0, T_PAIR1)
        L.append(f'<ellipse cx="{C2:.0f}" cy="{FLOOR-30}" rx="{R2+40:.0f}" ry="26" fill="none" stroke="#ffffff" stroke-width="5" opacity="{0.8*min(1, q*3):.2f}"/>')
    # buried Grumpo goes behind the snowbank
    buried = T_F2 - 0.04 <= t < T_POP0 + 0.12
    chars = [("g", g), ("n", n)]
    if T_COLL <= t < T_FLING or T_PAIR0 <= t < T_PAIR1:
        chars.sort(key=lambda c: c[1]["depth"])
    elif t >= T_LIFT0 or (T_LAND <= t < T_SLED1):
        chars = [("n", n), ("g", g)] if t < T_LAND + 1 and t < T_SLED1 else [("g", g), ("n", n)]
    if buried:
        cid = ctx.uid("bury")
        ctx.defs.append(f'<clipPath id="{cid}"><rect x="{XR+WT}" y="{FLOOR-900}" width="900" height="{900+4}"/></clipPath>')
        L.append(f'<g clip-path="url(#{cid})">{draw_grumpo(ctx, g, t)}</g>')
        L.append(snowbank())
        L.append(draw_nibbo(ctx, n, t))
    else:
        L.append(snowbank())
        for who, c in chars:
            L.append(draw_grumpo(ctx, c, t) if who == "g" else draw_nibbo(ctx, c, t))
    # snow cap flying off after the flat fall
    if T_F3 <= t < T_F3 + 0.7:
        q = seg(t, T_F3, T_F3 + 0.7)
        cx_, cy_ = arc(q, (XFALL - GR * 0.6, FLOOR - GR), (1130, FLOOR - 40), 300)
        L.append(snowcap(cx_, cy_ + GR * 0.9, GR * 0.8, 400 * q, 1, 1))
    # --- effects
    L.append(spray(410 - 50, t, T_STOP0, -1, 1.1, 0.5, 16, 300, 150))
    L.append(puff(NXW, NY - NR, t, T_SPRAYHIT, 0.5, 0.35, 6))
    L.append(puff(NXW, NY - NR - 20, t, 2.38, 0.6, 0.4, 7))
    if T_SPIN0 + 0.3 <= t < T_COLL:
        L.append(spray(740, t, T_SPIN0 + 0.3 + ((t - T_SPIN0) // 0.3) * 0.3, 1 if int((t - T_SPIN0) / 0.3) % 2 else -1, 0.5, 0.35, 8, 160, 60))
    L.append(impact_at(C1, NY - 40, t, T_COLL, 0.3, 1.0))
    L.append(spray(C1, t, T_COLL + 0.1, 1, 0.8, 0.5, 12, 220, 90))
    L.append(spray(C1, t, T_COLL + 0.35, -1, 0.8, 0.5, 12, 220, 90))
    L.append(puff(1000, FLOOR - 20, t, T_F1, 0.5, 0.35, 6))
    L.append(impact_at(XR - 10, FLOOR - 70, t, T_WALL1, 0.3, 1.0))
    if T_F1 <= t < T_WALL1:
        L.append(speedl(g["x"], FLOOR - GR, 1, 0.8, 1.0))
        L.append(spray(g["x"] - 40, t, T_F1, -1, 0.6, 0.45, 10, 160, 50))
    if T_WALL1 <= t < T_UP0:
        L.append(dizzy_stars(g["x"] + 40, g["y"] - GR - 20, 90, t, 1.0))
    if 6.25 <= t < T_CH1:
        L.append(dizzy_stars(n["x"], n["y"] - NR - 30, 70, t, 1.0))
    if T_UP1 <= t < T_CH1:
        L.append(speedl(g["x"], GY, -1, 0.9 * math.sin(math.pi * seg(t, T_UP1, T_CH1)), 1.1))
    if T_FLOP1 <= t < T_LAND:
        L.append(speedl(n["x"] - 60, FLOOR - NR, 1, 0.9, 0.9))
        L.append(spray(n["x"] - 90, t, T_FLOP1, -1, 0.4, 0.35, 8, 120, 40))
    L.append(spray(NXW - 20, t, T_FLOP1, -1, 0.5, 0.3, 8, 90, 70))
    L.append(impact_at(XLAND, FLOOR - 2 * NR, t, T_LAND, 0.3, 0.9))
    if T_LAND <= t < T_SLED1:
        L.append(speedl(n["x"] - 40, FLOOR - 160, 1, 0.9, 1.2))
    L.append(impact_at(XR - 10, FLOOR - NR, t, T_SLED1, 0.3, 1.1))
    L.append(puff(BANKX, FLOOR - 230, t, T_F2, 1.3, 0.7, 9))
    L.append(puff(BANKX, FLOOR - 230, t, T_POP0, 1.1, 0.6, 8))
    if T_SLED1 + 0.05 <= t < 12.35:
        L.append(dizzy_stars(n["x"], n["y"] - 20, 60, t, 1.0))
    if 12.35 <= t < T_STAND0:
        L.append(dizzy_stars(n["x"], n["y"] - NR - 40, 70, t, 1.0))
    L.append(puff(XPOP, FLOOR - 10, t, T_POP1, 0.5, 0.35, 6))
    if T_POP1 <= t < T_FLIP0:
        L.append(spray(g["x"] + 40, t, T_POP1 + ((t - T_POP1) // 0.25) * 0.25, 1, 0.4, 0.3, 6, 100, 50))
    L.append(impact_at(XFALL, FLOOR - 40, t, T_F3, 0.3, 1.2))
    L.append(spray(XFALL - 80, t, T_F3, -1, 1.0, 0.6, 14, 260, 140))
    L.append(spray(XFALL + 80, t, T_F3, 1, 1.0, 0.6, 14, 260, 140))
    if T_F3 + 0.1 <= t < 16.9:
        L.append(dizzy_stars(XFALL - GR - 10, FLOOR - GR - 40, 80, t, 1.0))
    L.append(spray(NXH + 60, t, T_NCOME1 - 0.22, 1, 0.45, 0.4, 8, 120, 50))
    # pair-spin sparkles
    if T_PAIR0 + 0.2 <= t < T_GL1 + 0.3:
        for k in range(6):
            tt = t - k * 0.06
            if tt < T_PAIR0:
                continue
            a, c, r = orbit_a(min(tt, T_PAIR1))
            for who in (1, -1):
                xx = c + who * (r + 40) * math.cos(a)
                L.append(sparkle(xx, FLOOR - 40 - 30 * math.sin(a) * who, 0.6 * (1 - k / 6), t * 200 + k * 40, 0.9 * (1 - k / 6)))
    if t >= T_SCORE:
        q = seg(t, T_SCORE, T_SCORE + 1.2)
        nx, ny = n_lift_pos(min(t, T_GL1 - 0.01))
        for k in range(10):
            a = k * 2 * math.pi / 10 + 0.3
            rr = 80 + 260 * eout(q)
            L.append(sparkle(nx + rr * math.cos(a), ny + rr * math.sin(a) * 0.8, 0.9 * (1 - q) + 0.01, k * 30 + t * 100, 1 - q))
    if T_CROSS <= t:
        q = seg(t, T_CROSS, T_CROSS + 1.2)
        L.append(heart(n["x"] + 70, n["y"] - NR - 50 - 60 * q, 0.9 * min(1, q * 4), 1 - q ** 3))
    # symbols
    L.append(sym(n["x"] + 30, NY - NR - 110, "!", seg(t, T_FAST, T_FAST + 0.6), "#d62d20", 0.8))
    L.append(sym(n["x"] + 10, NY - NR - 120, "!", seg(t, T_FLOP0 - 0.25, T_FLOP0 + 0.25), "#d62d20", 0.8))
    L.append(sym(g["x"] + 20, g["y"] - GR - 130, "!", seg(t, T_LAND - 0.02, T_LAND + 0.45), "#d62d20", 0.9))
    L.append(sym(1360, NY - NR - 120, "!", seg(t, T_STAND1, T_STAND1 + 0.55), "#ffb020", 0.9))
    if T_STAND1 <= t < T_STAND1 + 0.6:
        L.append(f'<g transform="translate(1360 {NY-NR-40})">{star_twinkle(-130, 0, seg(t, T_STAND1, T_STAND1 + 0.6))}{star_twinkle(130, -40, seg(t, T_STAND1 + 0.1, T_STAND1 + 0.6))}</g>')
    L.append(sym(g["x"] + 140, g["y"] - GR - 60, "?", seg(t, T_OFFER1, T_OFFER1 + 0.6), "#3a7ad6", 0.8))
    L.append(sym(g["x"] + 20, GY - GR - 120, "!", seg(t, T_NOTICE, T_NOTICE + 0.45), "#ffb020", 0.9))

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#10121a" stop-opacity="0"/><stop offset="1" stop-color="#10121a" stop-opacity="0.3"/></radialGradient>'
           f'{"".join(ctx.defs)}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Grumpo skates with a", "FIRST-TIMER!"), counter_layer(t))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "skate_glide", 0.6, 1.0)
    sfx(0.55, "skate_glide", 0.45, 1.1)
    for k in range(5):
        sfx(0.1 + k * 0.33, "blade_clack", 0.12, 0.8 + 0.1 * (k % 2))
    sfx(0.2, "wind", 0.15, 1.3)
    sfx(T_STOP0, "ice_spray", 0.9, 1.0)
    sfx(T_SPRAYHIT, "poof", 0.5, 1.4)
    sfx(T_SPRAYHIT + 0.08, "gasp", 0.35, 1.5)
    sfx(2.08, "ding", 0.3, 1.6)
    sfx(2.38, "shaker", 0.4, 1.5)
    sfx(T_BACK0, "skate_glide", 0.5, 0.9)
    sfx(T_SPIN0, "spin_up", 0.5, 1.0)
    sfx(T_SPIN0 + 0.4, "whirr", 0.6, 1.0)
    sfx(T_SPIN0 + 1.1, "whirr", 0.6, 1.25)
    sfx(T_LET, "squeak_slide", 0.4, 1.4)
    for k in range(5):
        sfx(T_LET + 0.12 + k * 0.17, "blade_clack", 0.3, 1.2 + 0.15 * (k % 2))
    sfx(T_FAST, "zoom", 0.5, 1.2)
    sfx(T_FAST + 0.1, "gasp", 0.4, 1.6)
    sfx(T_COLL, "bonk", 0.8, 1.1)
    sfx(T_COLL + 0.02, "whirr", 0.8, 1.6)
    sfx(T_COLL + 0.1, "ice_spray", 0.5, 1.2)
    sfx(T_FLING, "whoosh", 0.7, 1.0)
    sfx(T_FLING + 0.25, "thud", 0.4, 1.6)
    sfx(T_FLING + 0.3, "plate_spin", 0.4, 1.4)
    sfx(T_F1, "thud", 0.8, 0.9)
    sfx(T_F1 + 0.03, "squish", 0.5, 0.9)
    sfx(T_F1 + 0.05, "squeak_slide", 0.6, 0.8)
    sfx(T_WALL1, "bonk", 1.0, 0.8)
    sfx(T_WALL1 + 0.02, "boing", 0.5, 0.9)
    sfx(T_WALL1 + 0.3, "tweet", 0.3, 1.4)
    sfx(T_UP0, "grumble", 0.8, 0.85)
    sfx(T_UP0 + 0.3, "steam", 0.4, 1.0)
    sfx(T_UP1, "zoom", 0.6, 0.8)
    for k in range(4):
        sfx(T_UP1 + 0.05 + k * 0.14, "blade_clack", 0.35, 0.9)
    sfx(T_CH1, "drag", 0.5, 1.2)
    sfx(T_PUSH1 - 0.1, "thud", 0.4, 1.4)
    for k in range(3):
        sfx(T_PUSH1 + 0.05 + k * 0.14, "tap", 0.3, 1.2)
    sfx(T_WAG1 - 0.2, "hop", 0.3, 1.6)
    for k in range(6):
        sfx(T_WAG1 + k * 0.16, "blade_clack", 0.35, 1.0 + 0.1 * (k % 2))
        sfx(T_WAG1 + 0.08 + k * 0.16, "skate_glide", 0.25, 1.2)
    sfx(T_WAG1 + 0.3, "squeak_slide", 0.3, 1.6)
    sfx(T_FLOP0 - 0.2, "stretch", 0.4, 1.4)
    sfx(T_FLOP1, "squish", 0.5, 1.2)
    sfx(T_FLOP1 + 0.02, "boing", 0.4, 1.4)
    sfx(T_FLOP1 + 0.05, "zoom", 0.6, 1.3)
    sfx(T_TAKE, "whoosh", 0.6, 0.9)
    sfx(T_TAKE + 0.05, "whirr", 0.5, 1.4)
    sfx(T_LAND, "squish", 0.9, 0.8)
    sfx(T_LAND + 0.01, "bonk", 0.6, 1.2)
    sfx(T_LAND + 0.05, "skate_glide", 0.6, 0.7)
    sfx(T_SLED1, "bonk", 0.9, 0.9)
    sfx(T_SLED1 + 0.01, "squish", 0.7, 1.1)
    sfx(T_SLED1 + 0.05, "whoosh", 0.6, 0.8)
    sfx(T_F2, "poof", 0.9, 0.7)
    sfx(T_F2 + 0.02, "thud", 0.6, 0.7)
    sfx(T_F2 + 0.6, "grumble", 0.4, 1.0)
    for k in range(4):
        sfx(T_F2 + 0.3 + k * 0.22, "blade_clack", 0.3, 1.1)
    sfx(12.4, "tweet", 0.3, 1.5)
    sfx(T_STAND0, "wobble", 0.4, 1.3)
    sfx(T_STAND1, "shine", 0.5, 1.1)
    sfx(T_STAND1 + 0.05, "ding", 0.4, 1.4)
    sfx(T_NGLIDE0 + 0.1, "skate_glide", 0.6, 1.2)
    sfx(T_POP0, "poof", 0.8, 0.9)
    sfx(T_POP0 + 0.05, "boing", 0.6, 0.8)
    sfx(T_POP0 + 0.1, "steam", 0.5, 0.9)
    sfx(T_POP1, "thud", 0.6, 1.0)
    sfx(T_POP1 + 0.05, "squeak_slide", 0.6, 1.0)
    for k in range(8):
        sfx(T_POP1 + 0.08 + k * 0.13, "blade_clack", 0.35, 1.0 + 0.2 * (k % 3))
    sfx(T_POP1 + 0.3, "wobble", 0.5, 1.0)
    sfx(T_FLIP0, "whoosh", 0.7, 0.8)
    sfx(T_FLIP0 + 0.05, "gasp", 0.4, 1.4)
    sfx(T_F3, "thud", 1.0, 0.6)
    sfx(T_F3 + 0.01, "ice_crack", 1.0, 1.0)
    sfx(T_F3 + 0.05, "poof", 0.5, 1.1)
    sfx(T_F3 + 0.6, "tweet", 0.3, 1.3)
    sfx(16.95, "deflate", 0.4, 0.9)
    sfx(T_NCOME0, "skate_glide", 0.6, 1.25)
    sfx(T_NCOME1 - 0.2, "ice_spray", 0.4, 1.5)
    sfx(T_OFFER0 + 0.1, "pop", 0.3, 1.5)
    sfx(T_TAKEH, "tap", 0.4, 1.0)
    sfx(T_PULL0, "strain", 0.4, 1.4)
    sfx(T_PULL1 - 0.1, "boing", 0.5, 1.2)
    sfx(T_PAIR0, "skate_glide", 0.6, 1.0)
    sfx(T_PAIR0 + 0.6, "skate_glide", 0.6, 1.05)
    sfx(T_PAIR0 + 1.2, "skate_glide", 0.6, 1.1)
    sfx(T_PAIR0 + 0.2, "shine", 0.5, 1.0)
    sfx(T_PAIR0 + 1.0, "shine", 0.4, 1.2)
    sfx(T_LIFT0, "whoosh", 0.5, 1.3)
    sfx(T_LIFT1, "hop", 0.4, 1.2)
    sfx(T_SCORE, "ding", 0.8, 1.0)
    sfx(T_SCORE + 0.02, "shine", 0.7, 1.0)
    sfx(T_SCORE + 0.1, "cheer", 0.6, 1.0)
    sfx(T_LIFT1 + 0.1, "skate_glide", 0.6, 1.0)
    sfx(T_DOWN1 - 0.05, "hop", 0.4, 1.4)
    sfx(T_NOTICE, "gasp", 0.4, 0.9)
    sfx(T_CROSS, "grumble", 0.5, 1.1)
    sfx(T_CROSS + 0.1, "laugh", 0.5, 1.6)
    sfx(24.15, "ding", 0.35, 1.8)
