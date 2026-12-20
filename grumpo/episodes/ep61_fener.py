"""Grumpo & Nibbo — Episode 61: Lights Out — Only 1 Flashlight (basement, 60 fps).

Front view of a basement: concrete block wall, wooden stairs on the left, a bare bulb hanging from the ceiling,
a small high window with the moon, a wall shelf with paint cans + a metal bucket, a copper pipe and a BREAKER
PANEL on the right wall. A wooden crate in the middle with ONE flashlight on it.
'1 thing, 2 people'. Structure I (the viewer knows: the breaker lever snapped DOWN in the moonlight in second 0.5,
the characters never look at it). Ending: unexpected twist (lights come back by accident -> awkward truce ->
Grumpo switches the power OFF again on purpose to keep fighting... and Nibbo is closer to the flashlight).
  0. Bulb flickers, the breaker trips with a spark: darkness. Only two pairs of eyes.
  1. A glint on the crate: the flashlight. Both lunge, slap it at the same time -> CLICK, the beam points up and
     lights both faces from below: spooky! They scream at each other, the flashlight spins into the air.
  2. Grumpo catches it, dazzles Nibbo, then hogs the light whistling. Nibbo sneaks in the dark: bumps the shelf,
     bucket on his head (CLANG), steps on a rake (BONG on the bucket). Grumpo laughs at him in the beam.
  3. Nibbo's revenge: a hand-shadow MONSTER on the wall in Grumpo's beam. Grumpo yelps, drops the flashlight.
  4. Nibbo twirls with it, then mocks Grumpo with a tiny shadow. Grumpo puffs up and BLOWS the flashlight out
     like a candle. Fight cloud of eyes in the dark; strobe flashes show 4 absurd poses.
  5. The fight flings Grumpo up into the breaker: lever UP, lights ON. Frozen tangle, awkward looks, truce:
     flashlight back on the crate. Grumpo looks at us... pulls the lever DOWN. Eyes. Both lunge. Beam spins. Flash.
Hook: "Lights out! Who gets" / "THE FLASHLIGHT?"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 21.25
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
CRX, CRB, CRW, CRH = 545.0, 1738.0, 190.0, 142.0     # crate centre x, bottom, size
FL_REST = (545.0, CRB - CRH - 13)                      # flashlight lying on the crate
PX, PY0, PY1 = 875.0, 1335.0, 1480.0                   # breaker panel centre x, top, bottom
LEV = (875.0, 1420.0)                                  # main lever pivot
LEVL = 58.0
BULB = (420.0, 1300.0)
WIN = (520.0, 640.0, 1250.0, 1322.0)
SHELF = (600.0, 790.0, 1447.0)
BUCK0 = (705.0, SHELF[2] - 44)                         # bucket on the shelf (centre)
RAKE_P = (662.0, 1748.0)                               # rake pivot (tines)
G0X, N0X = 340.0, 750.0
DARK = 0.86

# ---------------------------------------------------------------- timeline
T_TRIP = 0.55
T_BLINK = 0.95
T_GLINT = 1.22
T_SPOT = 1.45
T_LUNGE0, T_GRAB = 1.7, 2.05
T_CLICK = 2.18
T_SCREAM = 2.42
T_FLY0, T_CATCH = 2.5, 3.4
T_DAZ0, T_DAZ1 = 3.65, 4.55
T_AWAY = 4.6
T_NARROW = 4.8
T_SNEAK0, T_HOP = 4.95, 5.45
T_BFALL, T_BUCKET = 5.5, 5.64
T_SHUF0, T_RAKE, T_BONG = 5.92, 6.12, 6.22
T_SWING0, T_SWING1 = 6.35, 6.55
T_LAUGH0, T_LAUGH1 = 6.6, 7.6
T_UNB0, T_UNB1 = 7.6, 7.85
T_IDEA = 7.95
T_HANDS0, T_HANDS1 = 8.1, 8.35
T_GSHOCK = 8.45
T_CHOMP = (8.55, 8.8, 9.05)
T_YELP = 9.2
T_TOSS1 = 9.75
T_GLAND = 9.55
T_TWIRL0, T_TWIRL1 = 9.8, 10.45
T_REV = 10.5
T_MINI = (10.68, 10.9)
T_UNCOVER = 10.72
T_MAD = 11.0
T_PUFF0, T_BLOW = 11.1, 11.6
T_WIND = 11.82
T_SNUFF = 11.98
T_SHAKE0, T_SHAKE1 = 12.05, 12.35
T_SEE = 12.4
T_LUNGE2, T_CLOUD = 12.5, 12.62
T_STROBE = (12.85, 13.25, 13.65, 14.05)
T_FLING, T_LEVUP = 14.45, 14.7
T_ON = 14.96
T_LOOKUP, T_LOOKEACH, T_LOOKDOWN = 15.3, 15.75, 16.05
T_SLIDE0, T_SLIDE1 = 16.15, 16.45
T_OFF = 16.6
T_PLACE0, T_PLACE = 16.75, 17.15
T_BACK1 = 17.45
T_NOD = 17.5
T_SLY = 17.85
T_REACH0, T_DOWN = 18.1, 18.55
T_EYES = 18.7
T_GLINT2, T_SPOT2, T_EXCL = 19.0, 19.15, 19.3
T_LUNGE3, T_CLOUD2 = 19.45, 19.62
T_SPIN0, T_FLARE = 19.75, 20.75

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


def bump(t, t0, d):
    return math.sin(math.pi * seg(t, t0, t0 + d)) if t0 <= t <= t0 + d else 0.0


def aim(x0, y0, x1, y1):
    return math.degrees(math.atan2(y1 - y0, x1 - x0))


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
        if d < r * 0.85:
            continue
        sx, sy = cx + dx / d * r * 0.8, cy + dy / d * r * 0.8
        o.append(arm(sx, sy, hp[0], hp[1], col, w, sag if hp[1] > cy - 40 else -sag))
    return "".join(o)


def hands_only(hands, fill, hr=15):
    return "".join(hand(h[0], h[1], fill, hr) for h in hands if h is not None)


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#05061a" stop-opacity="0"/><stop offset="1" stop-color="#05061a" stop-opacity="0.55"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a5270"/><stop offset="1" stop-color="#5a6284"/></linearGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a6e84"/><stop offset="1" stop-color="#4c5066"/></linearGradient>'
    '<linearGradient id="nightsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14204e"/><stop offset="1" stop-color="#2c4086"/></linearGradient>'
    '<radialGradient id="bulbglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe7a0" stop-opacity="0.55"/><stop offset="0.5" stop-color="#ffcf6a" stop-opacity="0.18"/><stop offset="1" stop-color="#ffcf6a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="lensglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#000" stop-opacity="0.95"/><stop offset="0.55" stop-color="#000" stop-opacity="0.6"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="glare" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fffbe6" stop-opacity="0.9"/><stop offset="0.4" stop-color="#fff2b0" stop-opacity="0.35"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="eyeglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffffff" stop-opacity="0.35"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = "#9466e0"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed = f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    happy_eyes = f'<path d="M-56 22 q18 -20 36 0 M20 22 q18 -20 36 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
    squeeze = f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_mad = f'<path d="M-76 -40 L -20 -10 M76 -40 L 20 -10" fill="none" stroke="{ink}" stroke-width="17" stroke-linecap="round"/>'
    if kind == "laugh":
        o.append(cover + happy_eyes + brows_up +
                 f'<path d="M-40 54 Q 0 116 40 54 Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-22 88 q22 14 44 0" fill="#ff7a9a"/>'
                 f'<path d="M-62 30 q-14 10 -4 24 M62 30 q14 10 4 24" fill="none" stroke="#bfefff" stroke-width="6" stroke-linecap="round"/>')
    elif kind == "puff":
        o.append(cover + squeeze + brows_mad +
                 f'<circle cx="-62" cy="62" r="34" fill="#b48af0" stroke="{ink}" stroke-width="5"/><circle cx="62" cy="62" r="34" fill="#b48af0" stroke="{ink}" stroke-width="5"/>'
                 f'<path d="M-10 70 q10 -8 20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "blow":
        o.append(cover + squeeze + brows_mad +
                 f'<ellipse cx="4" cy="72" rx="16" ry="14" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>'
                 f'<ellipse cx="4" cy="72" rx="24" ry="20" fill="none" stroke="#b48af0" stroke-width="6"/>')
    elif kind == "flat":
        o.append(brows_flat + f'<path d="M-30 72 h60" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-34+lx*8:.1f}" cy="{22+ly*6:.1f}" r="9" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{22+ly*6:.1f}" r="9" fill="{ink}"/>'
                 f'<path d="M-60 16 h44 v-24 h-44z M16 16 h44 v-24 h-44z" fill="{base}"/><path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>')
    elif kind == "content":
        o.append(cover + closed + brows_flat +
                 f'<path d="M-30 64 q32 26 62 -4" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "whistle":
        o.append(cover + closed + brows_up +
                 f'<ellipse cx="22" cy="70" rx="9" ry="8" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "sly":
        o.append(f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-34+lx*8:.1f}" cy="{22+ly*6:.1f}" r="9" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{22+ly*6:.1f}" r="9" fill="{ink}"/>'
                 f'<path d="M-60 14 h44 v-24 h-44z M16 14 h44 v-24 h-44z" fill="{base}"/><path d="M-58 12 h40 M18 12 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-74 -26 Q -46 -12 -16 -8 M74 -50 Q 46 -56 16 -34" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-36 62 q40 26 70 -12" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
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
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    sad_b = f'<path d="M-24 -16 l12 -5 M24 -16 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    squint = f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    if kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cheeks + squint + det_b + f'<rect x="-11" y="10" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>')
    elif kind == "wince":
        o.append(cheeks + squint + sad_b + f'<path d="M-10 15 q5 -5 10 0 t10 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wow":
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/>'
                 f'<circle cx="{-12+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/>' + cheeks +
                 f'<ellipse cx="0" cy="20" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "oops":
        o.append(eyes + cheeks + sad_b + f'<path d="M-12 14 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M26 -26 q8 13 0 18 q-8 -5 0 -18z" fill="#bfefff" stroke="#3a6a8a" stroke-width="2.5"/>')
    elif kind == "giggle":
        o.append(cheeks + f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<path d="M-6 12 h12" stroke="#fff" stroke-width="3"/>')
    elif kind == "mouth_dizzy":
        o.append(f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks)
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- glowing eyes in the dark
def glow_eyes(who, x, y, rot, sx, sy, kind, look, op):
    if op <= 0.01:
        return ""
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})" opacity="{op:.2f}">']
    if who == "G":
        es = [(-35, 15), (35, 15)]
        rx, ry, pr, pm = 17, 20, 8, 7
    else:
        es = [(-33, -9), (33, -9)]
        rx, ry, pr, pm = 13, 16, 6, 5
    for k, (ex, ey) in enumerate(es):
        o.append(f'<circle cx="{ex}" cy="{ey}" r="{ry*2.2:.0f}" fill="url(#eyeglow)"/>')
        if kind == "closed":
            o.append(f'<path d="M{ex-rx} {ey+2} q{rx} {8} {2*rx} 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
            continue
        r2 = ry * (1.25 if kind == "wide" else 1.0)
        q = (rx * (1.2 if kind == "wide" else 1.0))
        o.append(f'<ellipse cx="{ex}" cy="{ey}" rx="{q:.1f}" ry="{r2:.1f}" fill="#ffffff"/>')
        p = pr * (0.7 if kind == "wide" else 1.0)
        o.append(f'<circle cx="{ex + lx*pm:.1f}" cy="{ey + ly*pm + (4 if kind in ("narrow", "smug", "angry") else 0):.1f}" r="{p:.1f}" fill="#05061a"/>')
        if kind in ("narrow", "smug"):
            cut = 0.15 if kind == "narrow" else 0.0
            o.append(f'<rect x="{ex-q-2:.1f}" y="{ey-r2-2:.1f}" width="{2*q+4:.1f}" height="{r2*(1.0+cut):.1f}" fill="#06081c"/>')
        if kind == "angry":
            sgn = 1 if k == 0 else -1
            o.append(f'<path d="M{ex-q-4:.1f} {ey-r2-4 - sgn*8:.1f} L{ex+q+4:.1f} {ey-r2-4 + sgn*8:.1f} L{ex+q+4:.1f} {ey-4 + sgn*6:.1f} L{ex-q-4:.1f} {ey-4 - sgn*6:.1f}Z" fill="#06081c"/>')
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


def music_note(x, y, p, col="#ffffff"):
    if p <= 0 or p >= 1:
        return ""
    yy = y - 60 * p
    xx = x + 14 * math.sin(p * 9)
    return (f'<g transform="translate({xx:.1f} {yy:.1f})" opacity="{1 - p:.2f}"><path d="M0 0 v-34 l18 6 v8 l-14 -4 v24" fill="none" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="-6" cy="2" rx="9" ry="7" fill="{col}" stroke="{OL}" stroke-width="4"/></g>')


def spark(x, y, p, seed=2):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(9):
        a = rnd.uniform(0, 2 * math.pi)
        v = rnd.uniform(50, 120)
        x0, y0 = x + math.cos(a) * v * p * 0.4, y + math.sin(a) * v * p * 0.4
        x1, y1 = x + math.cos(a) * v * p, y + math.sin(a) * v * p + 60 * p * p
        o.append(f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="#fff27a" stroke-width="5" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    o.append(f'<circle cx="{x}" cy="{y}" r="{30*(1-p)+4:.1f}" fill="#fffbe0" opacity="{(1-p)*0.9:.2f}"/>')
    return "".join(o)


def wind_lines(x0, y0, x1, y1, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(4):
        q = cl(p * 1.3 - k * 0.1)
        if q <= 0 or q >= 1:
            continue
        xx = lerp(x0, x1, q)
        yy = lerp(y0, y1, q) + (k - 1.5) * 26
        o.append(f'<path d="M{xx-70:.1f} {yy:.1f} q35 -18 70 0 q20 10 34 -4" fill="none" stroke="#e8f4ff" stroke-width="8" stroke-linecap="round" opacity="{0.9*(1-q):.2f}"/>')
    return "".join(o)


def smoke(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(3):
        q = cl(p * 1.4 - k * 0.18)
        if q <= 0:
            continue
        o.append(f'<circle cx="{x + 14*math.sin(q*7+k) + 20*q:.1f}" cy="{y - 90*q - k*8:.1f}" r="{8 + 18*q:.1f}" fill="#c8ccd8" stroke="#8a90a8" stroke-width="3" opacity="{0.8*(1-q):.2f}"/>')
    return "".join(o)


def vib_lines(x, y, p, r=90):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for sgn in (-1, 1):
        for k in range(2):
            rr = r + 20 + k * 22 + 20 * p
            o.append(f'<path d="M{x + sgn*rr:.1f} {y-40:.1f} q{sgn*14} 20 0 40 q{-sgn*14} 20 0 40" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="{(1-p)*0.9:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- lighting level
def darkness(t):
    if t < T_TRIP:
        for a, b, v in ((0.12, 0.17, 0.55), (0.3, 0.36, 0.7), (0.42, 0.45, 0.4)):
            if a <= t < b:
                return v
        return 0.0
    if t < T_LEVUP + 0.02:
        d = DARK * seg(t, T_TRIP, T_TRIP + 0.05)
        for ts in T_STROBE:
            if ts <= t < ts + 0.24:
                k = t - ts
                f = 1.0 if k < 0.1 else 1 - (k - 0.1) / 0.14
                d = min(d, DARK - 0.55 * f)
        return d
    if t < T_ON:
        k = t - T_LEVUP
        for a, b, v in ((0.0, 0.06, 0.3), (0.06, 0.14, DARK), (0.14, 0.18, 0.2), (0.18, 0.24, 0.65)):
            if a <= k < b:
                return v
        return 0.15
    if t < T_DOWN:
        return 0.0
    return DARK


# ---------------------------------------------------------------- room
def concrete_wall():
    o = [f'<rect x="-900" y="-600" width="2900" height="{FLOOR+600}" fill="url(#wallg)"/>']
    bw, bh = 132, 66
    for r_, yy in enumerate(range(1000, int(FLOOR), bh)):
        off = (r_ % 2) * bw / 2
        o.append(f'<path d="M-900 {yy} H2000" stroke="#363d56" stroke-width="5" opacity="0.7"/>')
        for x in range(-900, 2000, bw):
            xx = x + off
            o.append(f'<path d="M{xx:.0f} {yy} V{yy+bh}" stroke="#363d56" stroke-width="5" opacity="0.7"/>')
            o.append(f'<path d="M{xx+8:.0f} {yy+8} H{xx+bw-20:.0f}" stroke="#6a7294" stroke-width="4" opacity="0.35"/>')
    # damp stain + cracks
    o.append('<path d="M120 1600 Q 160 1480 260 1500 Q 330 1440 400 1520 Q 460 1560 470 1600Z" fill="#3e4560" opacity="0.5"/>')
    o.append(f'<path d="M980 1180 l-20 60 l16 40 l-26 50" fill="none" stroke="{OL}" stroke-width="4" opacity="0.5"/>')
    return "".join(o)


def window_svg(t):
    x0, x1, y0, y1 = WIN
    o = [f'<rect x="{x0-14}" y="{y0-14}" width="{x1-x0+28}" height="{y1-y0+28}" rx="6" fill="#8a90a8" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="url(#nightsky)" stroke="{OL}" stroke-width="4"/>',
         f'<circle cx="{x1-30}" cy="{y0+24}" r="16" fill="#fff6d6"/><circle cx="{x1-23}" cy="{y0+19}" r="14" fill="#22346e"/>',
         f'<circle cx="{x0+26}" cy="{y0+18}" r="3" fill="#fff"/><circle cx="{x0+60}" cy="{y0+30}" r="2" fill="#fff"/>']
    # grass at ground level outside
    for k in range(9):
        gx = x0 + 6 + k * 14
        o.append(f'<path d="M{gx} {y1} q4 -22 10 -30 q-2 16 4 30z" fill="#2a5a3a"/>')
    o.append(f'<path d="M{x0} {y1-8} H{x1}" stroke="#eaf2ff" stroke-width="10" opacity="0.8"/>')
    for bx in (x0 + 40, x0 + 80):
        o.append(f'<path d="M{bx} {y0} V{y1}" stroke="#5a6078" stroke-width="7"/>')
    o.append(f'<path d="M{x0+4} {y0+4} l26 0 l-26 18z" fill="#ffffff" opacity="0.25"/>')
    return "".join(o)


def stairs_svg():
    o = []
    # side stringer + treads going up to the left
    pts = [(268.0, GROUND + 8)]
    x, y = 268.0, GROUND + 8
    for k in range(9):
        y -= 64
        pts.append((x, y))
        x -= 56
        pts.append((x, y))
    path = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + f" L{x-60:.0f} {y+40:.0f} L{x-60:.0f} {GROUND+8} Z"
    o.append(f'<path d="M{x-60:.0f} {y+10:.0f} L268 {GROUND+8-60} L268 {GROUND+8} L{x-60:.0f} {GROUND+8}Z" fill="#2c3248" opacity="0.8"/>')
    o.append(f'<path d="{path}" fill="#a06a3c" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    for k in range(9):
        tx = 268 - k * 56
        ty = GROUND + 8 - (k + 1) * 64
        o.append(f'<rect x="{tx-60}" y="{ty-8}" width="64" height="16" rx="4" fill="#c58a52" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M268 {GROUND-50} L{268-9*56:.0f} {GROUND+8-9*64-50:.0f}" stroke="#6a4224" stroke-width="10" opacity="0.6"/>')
    # handrail + posts
    for k in (0, 3, 6):
        px = 250 - k * 56
        py = GROUND + 8 - (k + 1) * 64
        o.append(f'<rect x="{px-6}" y="{py-170}" width="12" height="170" fill="#8a5a30" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M262 {GROUND+8-64-170} L{250-9*56:.0f} {GROUND+8-10*64-170:.0f}" stroke="{OL}" stroke-width="18" stroke-linecap="round"/>'
             f'<path d="M262 {GROUND+8-64-170} L{250-9*56:.0f} {GROUND+8-10*64-170:.0f}" stroke="#b07a45" stroke-width="10" stroke-linecap="round"/>')
    return "".join(o)


def shelf_svg(t, bucket_on_shelf, tip):
    x0, x1, y = SHELF
    o = [f'<path d="M{x0+20} {y+10} l0 34 l28 -34z M{x1-20} {y+10} l0 34 l-28 -34z" fill="#5a6078" stroke="{OL}" stroke-width="4"/>',
         f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="18" rx="3" fill="#a06a3c" stroke="{OL}" stroke-width="5"/>']
    # paint cans
    for cx_, col, h in ((628, "#d8503a", 54), (664, "#3a8ad8", 42)):
        o.append(f'<rect x="{cx_-17}" y="{y-h}" width="34" height="{h}" rx="3" fill="#c8ccd8" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="{cx_-17}" y="{y-h+12}" width="34" height="{h-26}" fill="{col}"/>'
                 f'<path d="M{cx_-6} {y-h+20} h12" stroke="#fff" stroke-width="3" opacity="0.6"/>')
    o.append(f'<path d="M{x1-30} {y} l6 -20 l6 20" fill="#7a5a3a" stroke="{OL}" stroke-width="3"/>')
    if bucket_on_shelf:
        o.append(bucket_svg(BUCK0[0] + 4 * tip, BUCK0[1], 18 * tip))
    return "".join(o)


def bucket_svg(x, y, rot, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M-50 -42 Q 0 -96 50 -42" fill="none" stroke="{OL}" stroke-width="9"/><path d="M-50 -42 Q 0 -96 50 -42" fill="none" stroke="#c8ccd8" stroke-width="4"/>'
            f'<path d="M-56 -42 L56 -42 L42 44 L-42 44Z" fill="#9aa4b8" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M20 -42 L14 44 L42 44 L56 -42Z" fill="#7a849a"/>'
            f'<path d="M-56 -42 L56 -42 L42 44 L-42 44Z" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="-42" rx="58" ry="11" fill="#5a6078" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-50 -10 H50 M-46 22 H46" stroke="#6a7288" stroke-width="5"/>'
            f'<path d="M-34 -28 L-28 30" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.5"/></g>')


def rake_svg(ang):
    px, py = RAKE_P
    L = 200
    ex, ey = px + L * math.cos(math.radians(ang)), py + L * math.sin(math.radians(ang))
    nx, ny = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
    o = [f'<path d="M{px:.1f} {py:.1f} L{ex:.1f} {ey:.1f}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>',
         f'<path d="M{px:.1f} {py:.1f} L{ex:.1f} {ey:.1f}" stroke="#c58a52" stroke-width="9" stroke-linecap="round"/>']
    # head (perpendicular bar with tines pointing away from handle)
    hx0, hy0 = px + nx * 34, py + ny * 34
    hx1, hy1 = px - nx * 34, py - ny * 34
    o.append(f'<path d="M{hx0:.1f} {hy0:.1f} L{hx1:.1f} {hy1:.1f}" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
             f'<path d="M{hx0:.1f} {hy0:.1f} L{hx1:.1f} {hy1:.1f}" stroke="#8a90a8" stroke-width="7" stroke-linecap="round"/>')
    dx, dy = -math.cos(math.radians(ang)), -math.sin(math.radians(ang))
    for k in range(5):
        q = k / 4
        tx, ty = lerp(hx0, hx1, q), lerp(hy0, hy1, q)
        o.append(f'<path d="M{tx:.1f} {ty:.1f} l{dx*16:.1f} {dy*16:.1f}" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    return "".join(o)


def panel_svg(t, lever_up):
    o = []
    x0, x1 = PX - 58, PX + 58
    # copper pipe left of the panel
    o.append(f'<path d="M{x0-40} 900 V{FLOOR}" stroke="{OL}" stroke-width="24"/><path d="M{x0-40} 900 V{FLOOR}" stroke="#c87a44" stroke-width="14"/>'
             f'<path d="M{x0-45} 900 V{FLOOR}" stroke="#f0b080" stroke-width="4" opacity="0.6"/>'
             f'<rect x="{x0-54}" y="1400" width="28" height="16" rx="3" fill="#8a90a8" stroke="{OL}" stroke-width="4"/>')
    # conduit to the ceiling
    o.append(f'<rect x="{PX-9}" y="900" width="18" height="{PY0-900}" fill="#8a90a8" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="{x0}" y="{PY0}" width="{x1-x0}" height="{PY1-PY0}" rx="8" fill="#9aa2b6" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{x0+10}" y="{PY0+10}" width="{x1-x0-20}" height="{PY1-PY0-20}" rx="4" fill="#3a4058" stroke="{OL}" stroke-width="3"/>')
    # open door hinged on the left
    o.append(f'<path d="M{x0} {PY0+6} L{x0-30} {PY0+18} L{x0-30} {PY1-18} L{x0} {PY1-6}Z" fill="#b8c0d2" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # small breakers
    for k in range(4):
        by = PY0 + 22 + k * 15
        for sx_ in (x0 + 18, x1 - 32):
            o.append(f'<rect x="{sx_}" y="{by}" width="14" height="10" rx="2" fill="#d8dce6" stroke="{OL}" stroke-width="2"/>')
    # lightning sticker
    o.append(f'<g transform="translate({PX} {PY0-24})"><path d="M-24 18 L0 -24 L24 18Z" fill="#ffd23a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M2 -12 L-6 4 L2 4 L-4 14" fill="none" stroke="{OL}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/></g>')
    # main lever (handle sticks out of the box)
    ang = -90 + 180 * (1 - lever_up)
    lx, ly = LEV
    ex, ey = lx + LEVL * math.cos(math.radians(ang)), ly + LEVL * math.sin(math.radians(ang))
    o.append(f'<rect x="{lx-22}" y="{ly-14}" width="44" height="28" rx="6" fill="#20243a" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M{lx:.1f} {ly:.1f} L{ex:.1f} {ey:.1f}" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
             f'<path d="M{lx:.1f} {ly:.1f} L{ex:.1f} {ey:.1f}" stroke="#c8ccd8" stroke-width="11" stroke-linecap="round"/>'
             f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="15" fill="#e83a2e" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="{ex-4:.1f}" cy="{ey-4:.1f}" r="4" fill="#fff" opacity="0.6"/>')
    # ON / OFF lamp
    on_col = "#5fd36a" if lever_up > 0.5 else "#3a4a3a"
    o.append(f'<circle cx="{x1-18}" cy="{PY1-20}" r="7" fill="{on_col}" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def lever_state(t):
    if t < T_TRIP:
        return 1.0
    if t < T_LEVUP:
        return 1.0 - seg(t, T_TRIP, T_TRIP + 0.06)
    if t < T_DOWN - 0.08:
        return seg(t, T_LEVUP, T_LEVUP + 0.06)
    return 1.0 - seg(t, T_DOWN - 0.08, T_DOWN)


def bulb_svg(t, lit):
    x, y = BULB
    sw = 3 * math.sin(t * 1.7) if t > T_TRIP else 0
    o = [f'<g transform="rotate({sw:.2f} {x} 600)">',
         f'<path d="M{x} 600 V{y-30}" stroke="{OL}" stroke-width="5"/>',
         f'<rect x="{x-13}" y="{y-34}" width="26" height="22" rx="3" fill="#5a5e70" stroke="{OL}" stroke-width="4"/>']
    if lit > 0.02:
        o.append(f'<circle cx="{x}" cy="{y+10}" r="{220}" fill="url(#bulbglow)" opacity="{lit:.2f}"/>')
    glass = mix_hex("#b8bccb", "#fff6c8", lit)
    o.append(f'<path d="M{x-12} {y-12} Q {x-30} {y+8} {x-22} {y+26} Q {x} {y+46} {x+22} {y+26} Q {x+30} {y+8} {x+12} {y-12}Z" fill="{glass}" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M{x-6} {y+4} q6 -10 12 0 q-6 10 -12 0" fill="none" stroke="{mix_hex("#6a6e80", "#ff9a3a", lit)}" stroke-width="3"/>'
             f'<ellipse cx="{x-10}" cy="{y+12}" rx="4" ry="8" fill="#fff" opacity="0.55"/>')
    # pull chain
    o.append(f'<path d="M{x+14} {y-14} V{y+70}" stroke="#a8acbc" stroke-width="3" stroke-dasharray="4 3"/><circle cx="{x+14}" cy="{y+74}" r="5" fill="#a8acbc" stroke="{OL}" stroke-width="2"/>')
    o.append('</g>')
    return "".join(o)


def crate_svg():
    x0, x1 = CRX - CRW / 2, CRX + CRW / 2
    y0, y1 = CRB - CRH, CRB
    o = [f'<rect x="{x0}" y="{y0}" width="{CRW}" height="{CRH}" rx="5" fill="#b07a45" stroke="{OL}" stroke-width="6"/>']
    for k in range(1, 3):
        yy = y0 + k * CRH / 3
        o.append(f'<path d="M{x0+4} {yy:.1f} H{x1-4}" stroke="#7a4e2a" stroke-width="5"/>')
    o.append(f'<rect x="{x0}" y="{y0}" width="24" height="{CRH}" fill="#c58a52" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{x1-24}" y="{y0}" width="24" height="{CRH}" fill="#9a6a3a" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{x0+24} {y1-8} L{x1-24} {y0+8}" stroke="#7a4e2a" stroke-width="12"/>'
             f'<path d="M{x0+24} {y1-8} L{x1-24} {y0+8}" stroke="#c58a52" stroke-width="6"/>')
    for (nx_, ny_) in ((x0 + 12, y0 + 12), (x1 - 12, y0 + 12), (x0 + 12, y1 - 12), (x1 - 12, y1 - 12)):
        o.append(f'<circle cx="{nx_}" cy="{ny_}" r="3.5" fill="#3a3a48"/>')
    o.append(f'<path d="M{x0+30} {y0+6} h{CRW-60}" stroke="#e0aa70" stroke-width="4" opacity="0.6"/>')
    return "".join(o)


def floor_svg():
    o = [f'<rect x="-900" y="{FLOOR}" width="2900" height="900" fill="url(#floorg)"/>',
         f'<rect x="-900" y="{FLOOR-6}" width="2900" height="12" fill="#3a3f56"/>']
    for kx in range(-12, 30):
        o.append(f'<path d="M{kx*120} {FLOOR} L{(kx*120-540)*1.9+540:.0f} 2500" stroke="#4a4e64" stroke-width="4" opacity="0.5"/>')
    for yy in (1680, 1800, 1960):
        o.append(f'<path d="M-900 {yy} H2000" stroke="#4a4e64" stroke-width="4" opacity="0.45"/>')
    o.append(f'<ellipse cx="760" cy="1880" rx="40" ry="12" fill="#3a3f56" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M730 1880 h60 M745 1872 v16 M760 1870 v20 M775 1872 v16" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<path d="M180 1850 l40 14 l-10 22 l50 18" fill="none" stroke="{OL}" stroke-width="4" opacity="0.5"/>')
    # paint drips
    o.append('<ellipse cx="640" cy="1770" rx="28" ry="7" fill="#d8503a" opacity="0.6"/>')
    # cobweb top-left corner
    return "".join(o)


def room(t, lit):
    o = [concrete_wall(), window_svg(t), stairs_svg(), panel_svg(t, lever_state(t))]
    o.append(floor_svg())
    o.append(bulb_svg(t, lit))
    if lit > 0.02:
        o.append(f'<ellipse cx="{BULB[0]}" cy="1500" rx="700" ry="520" fill="url(#bulbglow)" opacity="{0.5*lit:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- flashlight
def flashlight_svg(x, y, ang, on):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})">',
         '<rect x="-46" y="-13" width="62" height="26" rx="7" fill="#d23a3a" stroke="#221c2e" stroke-width="5"/>',
         '<path d="M-36 -13 v26 M-26 -13 v26 M-16 -13 v26" stroke="#8a1a1a" stroke-width="3"/>',
         '<path d="M14 -16 L40 -24 L40 24 L14 16Z" fill="#c8ccd8" stroke="#221c2e" stroke-width="5" stroke-linejoin="round"/>',
         f'<rect x="-6" y="-20" width="12" height="9" rx="2" fill="{"#ffd23a" if on > 0.5 else "#5a5e70"}" stroke="#221c2e" stroke-width="3"/>',
         f'<ellipse cx="41" cy="0" rx="6" ry="21" fill="{mix_hex("#8fa0c0", "#fffbe0", cl(on))}" stroke="#221c2e" stroke-width="3"/>',
         '<path d="M-40 -6 h40" stroke="#ff8a8a" stroke-width="4" stroke-linecap="round" opacity="0.6"/>',
         '</g>']
    return "".join(o)


def lens(F):
    a = math.radians(F["ang"])
    return F["x"] + 44 * math.cos(a), F["y"] + 44 * math.sin(a)


BEAM_L = 1150
BEAM_HALF = 16


def cone_pts(F):
    lx, ly = lens(F)
    a = math.radians(F["ang"])
    h = math.radians(BEAM_HALF)
    p1 = (lx + BEAM_L * math.cos(a - h), ly + BEAM_L * math.sin(a - h))
    p2 = (lx + BEAM_L * math.cos(a + h), ly + BEAM_L * math.sin(a + h))
    nx, ny = -math.sin(a) * 14, math.cos(a) * 14
    return (lx - nx, ly - ny), (lx + nx, ly + ny), p2, p1


def light_at(F, px, py):
    """0..1 how lit a point is by the flashlight."""
    if F is None or F["on"] <= 0.02:
        return 0.0
    lx, ly = lens(F)
    d = math.hypot(px - lx, py - ly)
    v = cl(1 - d / 260) * 1.2
    a = aim(lx, ly, px, py)
    da = abs((a - F["ang"] + 180) % 360 - 180)
    if da < BEAM_HALF + 6 and d < BEAM_L:
        v = max(v, 0.95)
    return cl(v) * F["on"]


# ---------------------------------------------------------------- state
def g_base():
    return dict(x=G0X, y=GY, rot=0.0, sx=1.0, sy=1.0, expr="grumpy", face=None, look=(0, 0), hands=[], red=0.0,
                eyes="open", show=True, cover_eyes=False)


def n_base():
    return dict(x=N0X, y=NY, rot=0.0, sx=1.0, sy=1.0, expr="happy", face=None, look=(0, 0), hands=[], eyes="open",
                show=True, bucket=None, jaw=None, cover_eyes=False)


def g_hand_hold(g, dx=105, dy=-14):
    return (g["x"] + dx, g["y"] + dy)


def g_state(t):
    g = g_base()
    if t < T_TRIP:
        g["look"] = (0.3, -1) if t > 0.1 else (1, 0)
        g["expr"] = "suspicious" if t > 0.1 else "grumpy"
        return g
    if t < T_LUNGE0:
        g["expr"] = "grumpy"
        if t < 0.9:
            g["look"] = (0.3, -1)
        elif t < 1.1:
            g["look"] = (0, 0)
            if T_BLINK <= t < T_BLINK + 0.1:
                g["eyes"] = "closed"
        elif t < T_SPOT:
            g["look"] = (1, 0)
        else:
            g["look"] = (1, 0.7)
            g["eyes"] = "wide"
        return g
    if t < T_SCREAM:
        p = eout(seg(t, T_LUNGE0, T_GRAB))
        g["x"] = lerp(G0X, 425, p)
        g["rot"] = 8 * p
        g["look"] = (1, 0.6) if t < T_GRAB else (1, -0.2)
        g["expr"] = "angry" if t < T_CLICK + 0.06 else "shock"
        g["eyes"] = "angry"
        hx, hy = FL_REST[0] - 30, FL_REST[1] + 2
        g["hands"] = [(lerp(g["x"] + 90, hx, p), lerp(g["y"] - 10, hy, p))]
        if t >= T_GRAB:
            g["sx"], g["sy"] = squash(t, T_GRAB, 0.18, 0.1)
        return g
    if t < T_CATCH:
        p = seg(t, T_SCREAM, T_SCREAM + 0.3)
        g["x"] = lerp(425, 320, eout(p))
        g["y"] = GY - 80 * math.sin(math.pi * p)
        g["rot"] = lerp(8, -10, p) if p < 1 else -10 + 10 * seg(t, T_SCREAM + 0.3, T_SCREAM + 0.5)
        g["expr"] = "shock"
        g["eyes"] = "wide"
        g["sx"], g["sy"] = squash(t, T_SCREAM + 0.3, 0.25, 0.18)
        g["look"] = (1, 0) if t < T_FLY0 + 0.1 else (0.4, -1) if t < 3.0 else (0.6, -0.2)
        if t > T_CATCH - 0.25:
            g["hands"] = [g_hand_hold(g, 100, -60 + 40 * seg(t, T_CATCH - 0.25, T_CATCH))]
        return g
    g["x"] = 320
    if t < T_AWAY:
        g["sx"], g["sy"] = squash(t, T_CATCH, 0.25, 0.12)
        g["hands"] = [g_hand_hold(g)]
        if t < T_CATCH + 0.18:
            g["expr"], g["look"] = "shock", (1, -0.3)
        else:
            g["face"], g["look"] = "sly", (1, -0.1)
        g["eyes"] = "smug"
        return g
    if t < T_SWING0:
        g["hands"] = [g_hand_hold(g, 96, -30)]
        g["face"] = "whistle"
        g["rot"] = 3 * math.sin((t - T_AWAY) * 5)
        g["y"] = GY - 4 * abs(math.sin((t - T_AWAY) * 5))
        g["eyes"] = "closed"
        return g
    if t < T_LAUGH0:
        g["hands"] = [g_hand_hold(g, 100, -20)]
        g["expr"], g["look"] = "suspicious", (1, 0)
        return g
    if t < T_GSHOCK:
        g["hands"] = [g_hand_hold(g, 100, -14)]
        k = t - T_LAUGH0
        fade = 1 - seg(t, T_HANDS0, T_GSHOCK)
        g["face"] = "laugh" if t < T_HANDS1 else "flat"
        g["look"] = (1, -0.3)
        g["y"] = GY - 12 * abs(math.sin(k * 16)) * fade
        g["sx"], g["sy"] = 1 + 0.03 * math.sin(k * 32) * fade, 1 - 0.03 * math.sin(k * 32) * fade
        g["rot"] = -6 * math.sin(k * 8) * fade
        return g
    if t < T_YELP:
        g["hands"] = [g_hand_hold(g, 100 + 4 * math.sin(t * 60), -14)]
        g["expr"], g["look"] = "shock", (0.8, -1)
        g["x"] = 320 + 3 * math.sin(t * 70) * seg(t, T_CHOMP[0], T_CHOMP[0] + 0.1)
        g["eyes"] = "wide"
        return g
    if t < T_UNCOVER:
        p = seg(t, T_YELP, T_GLAND)
        if t < T_GLAND:
            g["y"] = GY - 120 * math.sin(math.pi * p)
            g["x"] = lerp(320, 300, p)
            g["expr"] = "shock"
            g["rot"] = -14 * math.sin(math.pi * p)
            g["sx"], g["sy"] = 0.92, 1.1
            g["hands"] = [(g["x"] - 120, g["y"] - 90), (g["x"] + 120, g["y"] - 90)]
            g["eyes"] = "wide"
        else:
            g["x"] = 300 + 3 * math.sin(t * 55)
            g["expr"] = "shock"
            g["sx"], g["sy"] = 1.06, 0.92
            g["y"] = GY + 8
            g["sx"], g["sy"] = (g["sx"], g["sy"]) if t > T_GLAND + 0.2 else squash(t, T_GLAND, 0.2, 0.2)
            g["cover_eyes"] = True
            g["eyes"] = None
        return g
    g["x"] = 300
    if t < T_PUFF0:
        g["hands"] = []
        if t < T_MAD:
            g["expr"], g["look"] = ("suspicious", (-1, -0.6)) if t < T_UNCOVER + 0.15 else ("suspicious", (1, 0))
        else:
            g["expr"], g["look"], g["red"] = "angry", (1, 0), 0.35 * seg(t, T_MAD, T_MAD + 0.1)
        return g
    if t < T_BLOW:
        p = eio(seg(t, T_PUFF0, T_BLOW - 0.05))
        g["face"] = "puff"
        g["sx"], g["sy"] = 1 + 0.14 * p, 1 + 0.1 * p
        g["rot"] = -6 * p
        return g
    if t < T_SNUFF + 0.1:
        g["face"] = "blow"
        p = seg(t, T_BLOW, T_BLOW + 0.15)
        g["sx"], g["sy"] = lerp(1.14, 0.94, p), lerp(1.1, 0.98, p)
        g["rot"] = lerp(-6, 4, p)
        return g
    if t < T_LUNGE2:
        g["face"], g["look"] = "sly", (1, 0)
        g["eyes"] = "smug" if t < T_SEE else "angry"
        return g
    if t < T_CLOUD:
        p = seg(t, T_LUNGE2, T_CLOUD)
        g["x"] = lerp(300, 520, p)
        g["expr"] = "angry"
        g["eyes"] = "angry"
        g["look"] = (1, 0)
        return g
    if t < T_FLING:
        g["show"] = False
        return g
    if t < T_LEVUP:
        p = seg(t, T_FLING, T_LEVUP)
        g["x"] = lerp(600, 890, eout(p))
        g["y"] = lerp(1600, 1555, p) - 140 * math.sin(math.pi * p)
        g["rot"] = -360 * eout(p)
        g["expr"] = "shock"
        g["eyes"] = "wide"
        return g
    if t < T_SLIDE0:
        g["x"], g["y"] = 890, 1555
        g["sx"], g["sy"] = squash(t, T_LEVUP, 0.3, 0.2)
        g["face"] = "flat"
        if t < T_LOOKUP:
            g["face"], g["expr"] = None, "shock"
            g["look"] = (0, -1)
        elif t < T_LOOKEACH:
            g["look"] = (-1, -1)
        elif t < T_LOOKDOWN:
            g["look"] = (-1, 0)
        else:
            g["look"] = (-0.7, 0.8)
        g["hands"] = [(818, 1612)]
        return g
    if t < T_SLY:
        p = eio(seg(t, T_SLIDE0, T_SLIDE1))
        g["x"], g["y"] = 890, lerp(1555, GY, ein(p))
        if t >= T_SLIDE1:
            g["sx"], g["sy"] = squash(t, T_SLIDE1, 0.25, 0.15)
        g["face"] = "flat" if t < T_NOD else "content"
        g["look"] = (-1, 0.3)
        if t >= T_NOD:
            g["y"] -= 10 * bump(t, T_NOD, 0.3)
        return g
    g["x"], g["y"] = 890, GY
    if t < T_DOWN:
        g["face"], g["look"] = "sly", (-0.2, 0.3)
        g["rot"] = 4 * math.sin((t - T_SLY) * 9) * seg(t, T_SLY, T_SLY + 0.2) * (1 - seg(t, T_REACH0, T_REACH0 + 0.2))
        if t >= T_REACH0:
            p = eio(seg(t, T_REACH0, T_DOWN - 0.1))
            tipx, tipy = LEV[0], LEV[1] - LEVL
            g["hands"] = [(lerp(g["x"] + 90, tipx, p), lerp(g["y"] - 10, tipy, p))]
        return g
    if t < T_LUNGE3:
        g["face"] = "sly" if t < T_SPOT2 else None
        g["expr"] = "shock"
        g["eyes"] = "smug" if t < T_SPOT2 else "wide"
        g["look"] = (0, 0) if t < T_SPOT2 else (-1, 0.4)
        if t < T_DOWN + 0.15:
            g["hands"] = [(LEV[0], LEV[1] + LEVL)]
        return g
    if t < T_CLOUD2:
        p = seg(t, T_LUNGE3, T_CLOUD2)
        g["x"] = lerp(890, 640, p)
        g["expr"], g["eyes"], g["look"] = "angry", "angry", (-1, 0)
        return g
    g["show"] = False
    return g


def n_hold_left(n, dx=-92, dy=-8):
    return (n["x"] + dx, n["y"] + dy)


def n_state(t):
    n = n_base()
    if t < T_TRIP:
        n["look"] = (-1, -0.6) if t > 0.1 else (-1, 0)
        n["expr"] = "uhoh" if t > 0.12 else "happy"
        return n
    if t < T_LUNGE0:
        if t < 0.9:
            n["look"] = (-0.8, -1)
        elif t < 1.12:
            n["look"] = (0, 0)
            if T_BLINK + 0.04 <= t < T_BLINK + 0.14:
                n["eyes"] = "closed"
        elif t < T_SPOT:
            n["look"] = (-1, 0)
        else:
            n["look"] = (-1, 0.7)
            n["eyes"] = "wide"
        n["expr"] = "nervous"
        return n
    if t < T_SCREAM:
        p = eout(seg(t, T_LUNGE0, T_GRAB))
        n["x"] = lerp(N0X, 668, p)
        n["rot"] = -10 * p
        n["face"] = "frown" if t < T_CLICK + 0.06 else "wow"
        n["look"] = (-1, 0.5) if t < T_GRAB else (-1, -0.3)
        n["eyes"] = "angry"
        hx, hy = FL_REST[0] + 32, FL_REST[1] + 2
        n["hands"] = [(lerp(n["x"] - 80, hx, p), lerp(n["y"] - 10, hy, p))]
        if t >= T_GRAB:
            n["sx"], n["sy"] = squash(t, T_GRAB, 0.18, 0.1)
        return n
    if t < T_DAZ0:
        p = seg(t, T_SCREAM, T_SCREAM + 0.3)
        n["x"] = lerp(668, 775, eout(p))
        n["y"] = NY - 70 * math.sin(math.pi * p)
        n["rot"] = lerp(-10, 12, p) if p < 1 else 12 - 12 * seg(t, T_SCREAM + 0.3, T_SCREAM + 0.5)
        n["face"] = "wow"
        n["eyes"] = "wide"
        n["sx"], n["sy"] = squash(t, T_SCREAM + 0.3, 0.25, 0.18)
        n["look"] = (-1, 0) if t < T_FLY0 + 0.1 else (-0.4, -1) if t < 3.0 else (-1, -0.2)
        return n
    n["x"] = 775
    if t < T_AWAY:
        k = seg(t, T_DAZ0, T_DAZ0 + 0.15)
        n["x"] = 775 + 18 * k
        n["face"] = "wince"
        n["rot"] = 6 * k
        n["hands"] = [(n["x"] - 40, n["y"] - 30), (n["x"] + 30, n["y"] - 40)]
        n["cover_eyes"] = True
        return n
    if t < T_SNEAK0:
        n["x"] = 793 - 18 * seg(t, T_AWAY, T_AWAY + 0.2)
        n["face"] = "frown"
        n["look"] = (-1, 0)
        n["eyes"] = "narrow" if t >= T_NARROW else "open"
        return n
    if t < T_BUCKET:
        p = seg(t, T_SNEAK0, T_HOP)
        n["x"] = lerp(775, 705, p)
        hop = abs(math.sin(p * math.pi * 3))
        n["y"] = NY - 16 * hop
        n["face"], n["look"] = "sly", (-1, 0)
        n["eyes"] = "narrow"
        if t >= T_HOP:
            q = seg(t, T_HOP, T_HOP + 0.18)
            n["y"] = NY - 62 * math.sin(math.pi * q)
            n["face"] = "wow"
            n["eyes"] = "wide"
            n["look"] = (0, -1)
        return n
    if t < T_UNB0:
        n["x"] = 705 if t < T_SHUF0 else lerp(705, 662, seg(t, T_SHUF0, T_RAKE))
        n["bucket"] = (0.0, 0.0)
        n["sx"], n["sy"] = squash(t, T_BUCKET, 0.25, 0.25)
        n["face"] = "mouth_dizzy" if t > T_BONG else "oops"
        n["eyes"] = None
        if T_SHUF0 <= t < T_RAKE:
            n["y"] = NY - 6 * abs(math.sin((t - T_SHUF0) * 30))
        if t >= T_BONG:
            v = math.exp(-(t - T_BONG) * 5)
            n["bucket"] = (8 * math.sin((t - T_BONG) * 60) * v, 0.0)
            n["sx"], n["sy"] = squash(t, T_BONG, 0.2, 0.18)
            n["rot"] = 6 * math.sin((t - T_BONG) * 9) * math.exp(-(t - T_BONG) * 2)
        return n
    n["x"] = 662
    if t < T_IDEA:
        p = seg(t, T_UNB0, T_UNB1)
        n["face"] = "frown" if t > T_UNB0 + 0.1 else "mouth_dizzy"
        n["look"] = (-1, 0)
        n["hands"] = [(n["x"] - 60, n["y"] - 110 - 40 * p), (n["x"] + 60, n["y"] - 110 - 40 * p)] if p < 1 else []
        n["sx"], n["sy"] = squash(t, T_UNB0, 0.2, -0.12)
        return n
    if t < T_YELP + 0.05:
        n["face"], n["look"] = "sly", (-1, -0.2)
        p = eio(seg(t, T_HANDS0, T_HANDS1))
        if t >= T_HANDS0:
            j = 0.0
            for tc in T_CHOMP:
                j = max(j, bump(t, tc, 0.2))
            n["jaw"] = j
            ox = 1 - j
            n["hands"] = [(lerp(n["x"] - 70, n["x"] - 30, p), lerp(n["y"] - 20, n["y"] - 150 - 22 * j, p)),
                          (lerp(n["x"] + 70, n["x"] + 20, p), lerp(n["y"] - 20, n["y"] - 118 + 4 * ox, p))]
        return n
    if t < T_TWIRL0:
        n["face"], n["look"] = "giggle", (-1, -0.5)
        if t > T_TOSS1 - 0.2:
            n["hands"] = [n_hold_left(n, -96, -40 + 30 * seg(t, T_TOSS1 - 0.2, T_TOSS1))]
            n["face"] = "wow" if t < T_TOSS1 else "giggle"
        n["sx"], n["sy"] = squash(t, T_TOSS1, 0.2, 0.1)
        return n
    if t < T_REV:
        k = (t - T_TWIRL0)
        n["expr"] = "joy"
        n["rot"] = 10 * math.sin(k * 9)
        n["y"] = NY - 14 * abs(math.sin(k * 9))
        a = math.radians(-140 + 100 * math.sin(k * 6))
        n["hands"] = [(n["x"] + 110 * math.cos(a), n["y"] + 110 * math.sin(a) + 40)]
        return n
    if t < T_SNUFF:
        n["hands"] = [n_hold_left(n)]
        n["face"] = "giggle" if t < T_PUFF0 + 0.2 else ("wow" if t > T_BLOW else "sly")
        n["look"] = (-1, 0)
        if T_MINI[0] - 0.1 <= t < T_MINI[1] + 0.25:
            j = max(bump(t, T_MINI[0], 0.18), bump(t, T_MINI[1], 0.18))
            n["hands"].append((n["x"] - 150, n["y"] - 36 - 18 * j))
        if t > T_WIND:
            n["sx"], n["sy"] = squash(t, T_WIND, 0.2, -0.08)
        return n
    if t < T_LUNGE2:
        n["eyes"] = "wide"
        n["face"] = "oops"
        n["look"] = (-1, 0.4) if t < T_SEE else (-1, 0)
        sh = 10 * math.sin((t - T_SHAKE0) * 50) if T_SHAKE0 <= t < T_SHAKE1 else 0
        n["hands"] = [n_hold_left(n, -92, -8 + sh)]
        if t >= T_SEE:
            n["eyes"] = "angry"
        return n
    if t < T_CLOUD:
        p = seg(t, T_LUNGE2, T_CLOUD)
        n["x"] = lerp(662, 640, p)
        n["face"], n["eyes"] = "frown", "angry"
        return n
    if t < T_SLIDE0:
        if t < T_FLING:
            n["show"] = False
            return n
        if t < T_LEVUP:
            p = seg(t, T_FLING, T_LEVUP)
            n["x"] = lerp(640, 742, eout(p))
            n["y"] = lerp(1620, 1530, p) - 120 * math.sin(math.pi * p)
            n["rot"] = 300 * eout(p) - 300
            n["face"] = "wow"
            n["eyes"] = "wide"
            return n
        n["x"], n["y"], n["rot"] = 735, 1520, -18
        n["face"] = "oops"
        if t < T_LOOKUP:
            n["face"] = "wow"
            n["look"] = (0, -1)
        elif t < T_LOOKEACH:
            n["look"] = (-1, -1)
        elif t < T_LOOKDOWN:
            n["look"] = (1, 0)
        else:
            n["look"] = (0.6, 0.8)
        n["hands"] = [(800, 1604), (845, 1470)]
        return n
    if t < T_SLY:
        if t < T_SLIDE1:
            p = eio(seg(t, T_SLIDE0, T_SLIDE1))
            n["x"], n["y"], n["rot"] = lerp(735, 690, p), lerp(1520, NY, ein(p)), lerp(-18, 0, p)
            n["face"] = "oops"
            n["hands"] = [n_hold_left(n, -80, 10)]
            return n
        n["sx"], n["sy"] = squash(t, T_SLIDE1, 0.25, 0.15)
        if t < T_PLACE0:
            n["x"] = 690
            n["face"], n["look"] = "oops", (1, 0)
            n["hands"] = [n_hold_left(n, -80, 10)]
            return n
        if t < T_PLACE:
            p = eio(seg(t, T_PLACE0, T_PLACE))
            n["x"] = lerp(690, 655, p)
            n["face"], n["look"] = "oops", (-1, 0.4)
            n["hands"] = [(lerp(n["x"] - 80, FL_REST[0] + 30, p), lerp(n["y"] + 10, FL_REST[1] + 2, p))]
            return n
        p = eio(seg(t, T_PLACE, T_BACK1))
        n["x"] = lerp(655, 690, p)
        n["expr"] = "happy"
        n["look"] = (-1, 0.2) if t < T_NOD else (1, 0)
        if t >= T_NOD:
            n["y"] -= 10 * bump(t, T_NOD + 0.05, 0.3)
        return n
    n["x"] = 690
    if t < T_DOWN:
        n["expr"] = "happy"
        n["look"] = (-1, 0.4)
        return n
    if t < T_LUNGE3:
        n["eyes"] = "wide" if t < T_EYES + 0.3 else "open"
        if T_EYES + 0.15 <= t < T_EYES + 0.25:
            n["eyes"] = "closed"
        n["look"] = (1, 0) if t < T_SPOT2 else (-1, 0.5)
        n["expr"] = "wow"
        if t >= T_SPOT2:
            n["eyes"] = "angry"
        return n
    if t < T_CLOUD2:
        p = seg(t, T_LUNGE3, T_CLOUD2)
        n["x"] = lerp(690, 600, p)
        n["face"], n["eyes"] = "frown", "angry"
        n["look"] = (-1, 0.3)
        return n
    n["show"] = False
    return n


# ---------------------------------------------------------------- flashlight state
def fl_state(t, g, n):
    F = dict(x=FL_REST[0], y=FL_REST[1], ang=0.0, on=0.0, show=True)
    if t < T_GRAB:
        return F
    if t < T_FLY0:
        p = seg(t, T_GRAB, T_CLICK)
        F["ang"] = lerp(0, -90, eio(p))
        F["y"] = FL_REST[1] - 14 * p
        F["on"] = 1.0 if t >= T_CLICK else 0.0
        return F
    if t < T_CATCH:
        p = seg(t, T_FLY0, T_CATCH)
        x0, y0 = FL_REST[0], FL_REST[1] - 14
        hx, hy = g_hand_hold(dict(x=320, y=GY))
        F["x"] = lerp(x0, hx, p) - 60 * math.sin(math.pi * p)
        F["y"] = lerp(y0, hy, p) - 330 * math.sin(math.pi * p)
        F["ang"] = -90 + 900 * eio(p) + 0
        F["ang"] = lerp(-90, aim(hx, hy, 793, NY - 20) + 720, eio(p))
        F["on"] = 1.0
        return F
    if t < T_YELP:
        hx, hy = g["hands"][0] if g["hands"] else g_hand_hold(g)
        F["x"], F["y"], F["on"] = hx + 6, hy, 1.0
        tgt_n = aim(hx, hy, n["x"], n["y"] - 20)
        if t < T_AWAY:
            F["ang"] = tgt_n
        elif t < T_SWING0:
            p = eio(seg(t, T_AWAY, T_AWAY + 0.25))
            F["ang"] = lerp(tgt_n, -150, p) + 6 * math.sin((t - T_AWAY) * 4)
        elif t < T_SWING1:
            p = eio(seg(t, T_SWING0, T_SWING1))
            F["ang"] = lerp(-150 + 6 * math.sin((T_SWING0 - T_AWAY) * 4), aim(hx, hy, 662, NY - 60) - 360, p) + 360 * (p >= 1)
            F["ang"] = lerp(-150, aim(hx, hy, 662, NY - 60), p)
        elif t < T_HANDS0:
            F["ang"] = aim(hx, hy, 662, NY - 60) + 4 * math.sin(t * 30) * (t < T_LAUGH1)
        else:
            base = aim(hx, hy, 662, NY - 60)
            F["ang"] = lerp(base, aim(hx, hy, 728, 1400), eio(seg(t, T_HANDS0, T_HANDS1)))
            if t > T_GSHOCK:
                F["ang"] += 2 * math.sin(t * 70)
        return F
    if t < T_TOSS1:
        p = seg(t, T_YELP, T_TOSS1)
        x0, y0 = 425, GY - 14
        x1, y1 = 662 - 96, NY - 10
        F["x"] = lerp(x0, x1, p)
        F["y"] = lerp(y0, y1, p) - 260 * math.sin(math.pi * p)
        F["ang"] = lerp(aim(x0, y0, 728, 1400), 180 + 540, eio(p))
        F["on"] = 1.0
        return F
    if t < T_REV:
        hx, hy = n["hands"][0] if n["hands"] else n_hold_left(n)
        F["x"], F["y"], F["on"] = hx, hy, 1.0
        if t < T_TWIRL0:
            F["ang"] = 180
        else:
            k = t - T_TWIRL0
            F["ang"] = -90 + 80 * math.sin(k * 7) + (180 - (-90)) * (1 - seg(t, T_TWIRL0, T_TWIRL0 + 0.2)) * 0
        return F
    if t < T_LUNGE2 + 0.05:
        hx, hy = n["hands"][0] if n["hands"] else n_hold_left(n)
        F["x"], F["y"] = hx, hy
        p = eio(seg(t, T_REV, T_REV + 0.2))
        F["ang"] = lerp(-90 + 80 * math.sin((T_REV - T_TWIRL0) * 7), aim(hx, hy, 300, GY - 40), p)
        if t >= T_SHAKE0:
            F["ang"] = 160 + 10 * math.sin((t - T_SHAKE0) * 50) * (t < T_SHAKE1)
        F["on"] = 1.0
        if t >= T_WIND:
            k = t - T_WIND
            F["on"] = 0.0 if k > 0.16 else [1, 0.25, 0.8, 0.1, 0.5, 0][min(5, int(k / 0.03))]
        return F
    if t < T_FLING:
        F["show"] = False
        F["x"], F["y"], F["on"] = 600, 1600, 0.0
        for k, ts in enumerate(T_STROBE):
            if ts <= t < ts + 0.24:
                F.update(strobe_fl(k))
                F["show"] = True
        return F
    if t < T_LEVUP:
        p = seg(t, T_FLING, T_LEVUP)
        F["x"] = lerp(600, 812, eout(p))
        F["y"] = lerp(1590, 1605, p) - 130 * math.sin(math.pi * p)
        F["ang"] = -540 * eout(p) - 150
        F["on"] = 1.0
        return F
    if t < T_SLIDE0:
        F["x"], F["y"], F["ang"], F["on"] = 812, 1606, -150, 1.0
        return F
    if t < T_PLACE0:
        hx, hy = n["hands"][0]
        F["x"], F["y"] = hx, hy
        F["ang"] = lerp(-150, 180, seg(t, T_SLIDE0, T_SLIDE1))
        F["on"] = 0.0 if t >= T_OFF else 1.0
        return F
    if t < T_PLACE:
        hx, hy = n["hands"][0]
        F["x"], F["y"] = hx - 30, hy
        F["ang"] = lerp(180, 360, seg(t, T_PLACE0, T_PLACE))
        return F
    if t < T_CLOUD2:
        return F
    if t < T_SPIN0:
        F["x"], F["y"] = 580, 1600
        F["show"] = False
        return F
    F["x"], F["y"] = 580, 1590
    k = t - T_SPIN0
    F["ang"] = -90 + 520 * k + 180 * k * k
    F["on"] = 1.0
    return F


STROBE_FL = [dict(x=640, y=1395, ang=-80, on=1.0), dict(x=610, y=1345, ang=-112, on=1.0),
             dict(x=598, y=1612, ang=70, on=1.0), dict(x=600, y=1480, ang=-20, on=1.0)]


def strobe_fl(k):
    return dict(STROBE_FL[k])


def strobe_poses(k, t):
    """returns (g, n) dicts for strobe pose k."""
    g, n = g_base(), n_base()
    g["eyes"] = n["eyes"] = None
    if k == 0:   # Grumpo sitting on a flattened Nibbo, flashlight held high
        n.update(x=600, y=GROUND - 40, sx=1.5, sy=0.42, face="strain")
        g.update(x=600, y=GROUND - 80 - GR * 0.9, face="sly", look=(0.3, -1), hands=[(640, 1410)])
    elif k == 1:  # Nibbo standing on Grumpo's head, pulling the flashlight up
        g.update(x=560, y=GY, expr="angry", look=(0.4, -1), hands=[(600, 1360)], rot=-6)
        n.update(x=575, y=GY - GR - NR + 18, face="strain", rot=12, hands=[(612, 1342), (632, 1352)])
    elif k == 2:  # horizontal tug of war, feet off the ground
        g.update(x=455, y=GY - 30, expr="angry", look=(1, 0), rot=18, hands=[(560, 1610)], red=0.25)
        n.update(x=742, y=NY - 30, face="strain", rot=-18, hands=[(640, 1612)])
    else:         # both spinning in mid-air, upside down
        g.update(x=470, y=1500, expr="shock", rot=160, sx=1.04, sy=0.96, hands=[(560, 1480)])
        n.update(x=720, y=1470, face="wow", rot=-150, hands=[(640, 1480)])
    return g, n


# ---------------------------------------------------------------- shadow monster on the wall
def monster_shadow(x, y, s, jaw, op):
    if op <= 0.01 or s <= 0.01:
        return ""
    ja = 32 * jaw
    teeth_u = "".join(f"L{-170 + k*26 + 13:.0f} {14:.0f} L{-170 + (k+1)*26:.0f} -4 " for k in range(8))
    teeth_l = "".join(f"L{-150 + k*26 + 13:.0f} {-8:.0f} L{-150 + (k+1)*26:.0f} 10 " for k in range(7))
    head = (f'M150 -40 L120 -140 L80 -70 L40 -160 L10 -80 Q -90 -86 -175 -30 L-180 -4 {teeth_u}'
            f'L60 -4 L150 10Z')
    lower = f'M60 10 L-150 10 {teeth_l} L-140 44 Q -40 70 80 60Z'
    arm = 'M60 -10 L170 -30 L200 300 L80 300Z'
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})" opacity="{op:.2f}" fill="#080a1c">'
            f'<path d="{arm}"/><path d="{head}"/>'
            f'<g transform="rotate({ja:.1f} 60 10)"><path d="{lower}"/></g>'
            f'<circle cx="-40" cy="-46" r="16" fill="#e8e0c0"/><circle cx="-44" cy="-46" r="7" fill="#080a1c"/></g>')


# ---------------------------------------------------------------- drawing characters
def draw_grumpo(ctx, g, t):
    if not g["show"]:
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    o = []
    hs = [h for h in g["hands"] if h is not None]
    o.append(arms_only(x, y, GR, hs, INK, 12))
    ex = g["expr"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    o.append(hands_only(hs, GFILL, 16))
    if g["cover_eyes"]:
        o.append(hands_only([(x - 36, y + 10), (x + 36, y + 10)], GFILL, 22))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if not n["show"]:
        return ""
    x, y, rot = n["x"], n["y"], n["rot"]
    o = []
    hs = [h for h in n["hands"] if h is not None]
    o.append(arms_only(x, y, NR, hs, NS, 9))
    ex = n["expr"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["bucket"] is not None:
        bx, _ = n["bucket"]
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">'
                 + bucket_svg(bx, -NR * 0.42, 180, 1.28) + '</g>')
    o.append(hands_only(hs, NB, 13))
    if n["cover_eyes"]:
        pass
    return "".join(o)


def eyes_for(who, st, dark_eff):
    if not st["show"] or st["eyes"] is None:
        return ""
    op = cl((dark_eff - 0.45) / 0.25)
    if who == "G":
        return glow_eyes("G", st["x"], st["y"], st["rot"], GS * st["sx"], GS * st["sy"], st["eyes"], st["look"], op)
    return glow_eyes("N", st["x"], st["y"], st["rot"], st["sx"] * 1.15, st["sy"] * 1.15, st["eyes"], st["look"], op)


# ---------------------------------------------------------------- fight cloud
def fight_cloud(t, cx, cy, t0, show_eyes=True):
    k = t - t0
    o = []
    for j in range(9):
        a = j * 0.7 + k * 5
        rr = 120 + 24 * math.sin(k * 9 + j)
        x = cx + rr * math.cos(a) * 1.1
        y = cy + rr * math.sin(a) * 0.55
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{78 + 14*math.sin(k*11+j):.1f}" fill="#c8c4d8" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="200" ry="120" fill="#c8c4d8"/>')
    for j in range(4):
        a = j * 1.9 + k * 7
        o.append(f'<path d="M{cx + 120*math.cos(a):.1f} {cy + 60*math.sin(a):.1f} q20 -30 40 0" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round" opacity="0.7"/>')
    return "".join(o)


def cloud_eyes(t, cx, cy, t0):
    k = t - t0
    o = []
    for j, (who, ph) in enumerate((("G", 0.0), ("N", 2.6))):
        a = ph + k * 6.5
        x = cx + 110 * math.cos(a)
        y = cy - 10 + 50 * math.sin(a)
        rot = 25 * math.sin(k * 13 + j)
        s = 1.0 if who == "G" else 1.15
        if who == "G":
            s *= GS
        o.append(glow_eyes(who, x, y, rot, s, s, "angry", (math.cos(a + 3), 0), 1.0))
    for j in range(3):
        q = ((t * 2.7 + j * 0.37) % 1)
        rnd = random.Random(int(t * 2.7 + j * 0.37) * 7 + j)
        o.append(impact(cx + rnd.uniform(-160, 160), cy + rnd.uniform(-90, 60), q, "#fff6a8"))
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (560, 1455, 1.5)), (1.5, (555, 1470, 1.55)), (2.05, (545, 1530, 1.8)), (2.4, (545, 1535, 1.92)),
      (2.7, (555, 1460, 1.5)), (3.5, (555, 1460, 1.5)), (4.0, (560, 1480, 1.55)), (4.9, (545, 1480, 1.52)),
      (5.5, (560, 1490, 1.55)), (6.4, (550, 1490, 1.55)), (7.5, (510, 1480, 1.52)), (8.25, (560, 1440, 1.48)),
      (9.25, (555, 1445, 1.48)), (9.85, (500, 1475, 1.52)), (10.5, (480, 1470, 1.5)), (11.15, (470, 1500, 1.6)),
      (11.9, (490, 1500, 1.58)), (12.55, (580, 1500, 1.55)), (14.4, (590, 1500, 1.58)), (14.8, (740, 1465, 1.6)),
      (16.2, (735, 1480, 1.62)), (17.0, (660, 1490, 1.52)), (17.9, (745, 1485, 1.6)), (18.55, (745, 1480, 1.62)),
      (19.4, (650, 1495, 1.55)), (DUR, (610, 1505, 1.62))]
SHAKES = [(T_TRIP, 6, 0.2), (T_GRAB, 6, 0.2), (T_SCREAM, 10, 0.3), (T_BUCKET, 8, 0.25), (T_BONG, 12, 0.35),
          (T_CHOMP[0], 5, 0.15), (T_CHOMP[1], 5, 0.15), (T_CHOMP[2], 6, 0.15), (T_GLAND, 10, 0.3), (T_BLOW, 6, 0.3),
          (T_CLOUD, 8, 1.8), (T_LEVUP, 16, 0.35), (T_SLIDE1, 6, 0.2), (T_DOWN, 8, 0.2), (T_CLOUD2, 9, 1.6)]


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
            amp = max(amp, a * (1 - (t - t0) / d) if d < 1 else a * 0.6)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    D = darkness(t)
    lit = 1 - D / DARK
    g, n = g_state(t), n_state(t)
    strobe_k = None
    if T_CLOUD <= t < T_FLING:
        for k, ts in enumerate(T_STROBE):
            if ts <= t < ts + 0.24:
                strobe_k = k
        if strobe_k is not None:
            g, n = strobe_poses(strobe_k, t)
    F = fl_state(t, g, n)

    L = [room(t, lit if t < T_TRIP or t >= T_LEVUP else 0.0)]
    # shelf (bucket on it until it falls)
    tip = seg(t, T_HOP + 0.05, T_BFALL)
    L.append(shelf_svg(t, t < T_BFALL, tip))
    # monster hand-shadow on the wall (big), then mini one behind Grumpo
    if T_HANDS0 <= t < T_YELP + 0.1:
        s = eout(seg(t, T_HANDS0, T_HANDS1)) * 1.0
        op = 0.92 * (1 - seg(t, T_YELP - 0.02, T_YELP + 0.1))
        L.append(monster_shadow(728, 1392, s, n.get("jaw") or 0.0, op))
    if T_MINI[0] - 0.1 <= t < T_MINI[1] + 0.25:
        j = max(bump(t, T_MINI[0], 0.18), bump(t, T_MINI[1], 0.18))
        L.append(f'<g transform="translate(200 1440) scale(-1 1)">{monster_shadow(0, 0, 0.42, j, 0.9)}</g>')
    L.append(crate_svg())
    # rake on the floor
    if t < T_RAKE:
        rk = 180
    elif t < T_UNB0 + 0.05:
        rk = lerp(180, 262, eout(seg(t, T_RAKE, T_BONG)))
    else:
        rk = lerp(262, 180, ein(seg(t, T_UNB0 + 0.05, T_UNB0 + 0.25)))
    rake_front = T_RAKE <= t < T_UNB0 + 0.25
    if not rake_front:
        L.append(rake_svg(rk))
    # characters
    for who, st in (("G", g), ("N", n)):
        if st["show"]:
            L.append(shadow(st["x"], GROUND, 120 if who == "G" else 100, 1.0 if st["y"] > GY - 30 else 0.5))
    if T_CLOUD <= t < T_FLING and strobe_k is None:
        L.append(fight_cloud(t, 600, 1600, T_CLOUD))
    if t >= T_CLOUD2 and t < T_FLARE + 1:
        L.append(fight_cloud(t, 600, 1600, T_CLOUD2))
    # flashlight on crate is behind the hands; held flashlight drawn after bodies
    if F["show"] and t < T_GRAB:
        L.append(flashlight_svg(F["x"], F["y"], F["ang"], F["on"]))
    if strobe_k == 0:
        L.append(draw_nibbo(ctx, n, t))
        L.append(draw_grumpo(ctx, g, t))
    else:
        L.append(draw_grumpo(ctx, g, t))
        L.append(draw_nibbo(ctx, n, t))
    if rake_front:
        L.append(rake_svg(rk))
    if F["show"] and t >= T_GRAB:
        if not (t >= T_PLACE and t < T_CLOUD2):
            L.append(flashlight_svg(F["x"], F["y"], F["ang"], F["on"]))
        else:
            L.append(flashlight_svg(F["x"], F["y"], F["ang"], F["on"]))
    # hands over the flashlight
    if T_GRAB <= t < T_SCREAM:
        L.append(hands_only(g["hands"], GFILL, 16) + hands_only(n["hands"], NB, 13))
    elif t >= T_CATCH and t < T_YELP:
        L.append(hands_only(g["hands"][:1], GFILL, 16))
    elif (T_TOSS1 <= t < T_LUNGE2) or (T_SLIDE0 <= t < T_PLACE + 0.02):
        L.append(hands_only(n["hands"][:1], NB, 13))
    elif strobe_k is not None:
        L.append(hands_only(g["hands"], GFILL, 16) + hands_only(n["hands"], NB, 13))
    elif T_LEVUP <= t < T_SLIDE0:
        L.append(hands_only(g["hands"], GFILL, 16) + hands_only(n["hands"][:1], NB, 13))
    # falling bucket
    if T_BFALL <= t < T_BUCKET:
        p = ein(seg(t, T_BFALL, T_BUCKET))
        L.append(bucket_svg(lerp(BUCK0[0] + 4, n["x"], p), lerp(BUCK0[1], NY - NR * 0.42 * 1.0, p), 18 + 162 * p, lerp(1.0, 1.28, p)))
    # bucket thrown away
    if T_UNB0 <= t < T_UNB0 + 0.7:
        p = seg(t, T_UNB0, T_UNB0 + 0.7)
        L.append(bucket_svg(lerp(662, 1060, p), NY - NR * 0.42 - 260 * math.sin(math.pi * p * 0.8) + 120 * p, 180 + 400 * p, 1.28))

    # ----- darkness overlay with light mask
    mask = ['<rect x="-2000" y="-2000" width="6000" height="6000" fill="#fff"/>']
    # moonlight shaft
    wx0, wx1, wy0, wy1 = WIN
    shaft = f"M{wx0+6} {wy1} L{wx1-6} {wy1} L985 1560 L800 1560Z"
    mask.append(f'<path d="{shaft}" fill="#000" opacity="0.42"/>')
    if F["show"] and F["on"] > 0.02:
        a, b, c, d = cone_pts(F)
        lx, ly = lens(F)
        ex, ey = lx + BEAM_L * math.cos(math.radians(F["ang"])), ly + BEAM_L * math.sin(math.radians(F["ang"]))
        gid = ctx.uid("bm")
        ctx.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{lx:.1f}" y1="{ly:.1f}" x2="{ex:.1f}" y2="{ey:.1f}">'
                        f'<stop offset="0" stop-color="#000" stop-opacity="{0.97*F["on"]:.2f}"/><stop offset="0.6" stop-color="#000" stop-opacity="{0.85*F["on"]:.2f}"/>'
                        f'<stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>')
        mask.append(f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f} L{c[0]:.1f} {c[1]:.1f} L{d[0]:.1f} {d[1]:.1f}Z" fill="url(#{gid})"/>')
        rr = 300 if T_CLICK <= t < T_SCREAM + 0.1 else 210
        mask.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="{rr}" fill="url(#lensglow)" opacity="{F["on"]:.2f}"/>')
    if D > 0.01:
        ctx.defs.append('<mask id="dk" maskUnits="userSpaceOnUse" x="-2000" y="-2000" width="6000" height="6000">' + "".join(mask) + '</mask>')
        L.append(f'<rect x="-2000" y="-2000" width="6000" height="6000" fill="#06081c" opacity="{D:.3f}" mask="url(#dk)"/>')
        # additive light
        L.append(f'<path d="{shaft}" fill="#9ab8ff" opacity="{0.07*D/DARK:.3f}"/>')
        if F["show"] and F["on"] > 0.02:
            a, b, c, d = cone_pts(F)
            lx, ly = lens(F)
            ex, ey = lx + BEAM_L * math.cos(math.radians(F["ang"])), ly + BEAM_L * math.sin(math.radians(F["ang"]))
            gid = ctx.uid("bg")
            ctx.defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{lx:.1f}" y1="{ly:.1f}" x2="{ex:.1f}" y2="{ey:.1f}">'
                            f'<stop offset="0" stop-color="#fff3c0" stop-opacity="0.32"/><stop offset="1" stop-color="#fff3c0" stop-opacity="0"/></linearGradient>')
            L.append(f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f} L{c[0]:.1f} {c[1]:.1f} L{d[0]:.1f} {d[1]:.1f}Z" fill="url(#{gid})" opacity="{F["on"]*D/DARK:.2f}"/>')
            L.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="60" fill="url(#glare)" opacity="{F["on"]:.2f}"/>')
        # glowing eyes for characters standing in the dark
        for who, st in (("G", g), ("N", n)):
            if strobe_k is not None:
                continue
            ey_ = st["y"] + (16 * GS if who == "G" else -9)
            de = D * (1 - light_at(F, st["x"], ey_))
            L.append(eyes_for(who, st, de))
        if T_CLOUD <= t < T_FLING and strobe_k is None:
            L.append(cloud_eyes(t, 600, 1600, T_CLOUD))
        if t >= T_CLOUD2:
            L.append(cloud_eyes(t, 600, 1600, T_CLOUD2))
        # flashlight glint in the dark
        L.append(glint(FL_REST[0] + 34, FL_REST[1] - 8, seg(t, T_GLINT, T_GLINT + 0.45), 0.8))
        L.append(glint(FL_REST[0] + 34, FL_REST[1] - 8, seg(t, T_GLINT2, T_GLINT2 + 0.45), 0.8))
        # moonlit lever outline hint (the viewer knows)
        if T_TRIP + 0.1 <= t < 1.6:
            p = seg(t, T_TRIP + 0.1, 1.6)
            L.append(f'<circle cx="{LEV[0]}" cy="{LEV[1] + LEVL}" r="{24 + 10*math.sin(p*math.pi*3):.1f}" fill="none" stroke="#ff6a5a" stroke-width="5" opacity="{0.8*math.sin(math.pi*p):.2f}"/>')

    # ----- FX (on top)
    FX = []
    FX.append(spark(LEV[0], LEV[1], seg(t, T_TRIP, T_TRIP + 0.4)))
    FX.append(symbol(G0X, GY - GR - 40, "!", seg(t, T_SPOT, T_SPOT + 0.5), "#ffd23a"))
    FX.append(symbol(N0X, NY - NR - 40, "!", seg(t, T_SPOT + 0.04, T_SPOT + 0.54), "#ffd23a"))
    FX.append(impact(FL_REST[0], FL_REST[1] - 10, seg(t, T_GRAB, T_GRAB + 0.25)))
    FX.append(impact(425, GY - 150, seg(t, T_SCREAM, T_SCREAM + 0.3), "#ffffff"))
    FX.append(impact(668, NY - 140, seg(t, T_SCREAM + 0.03, T_SCREAM + 0.33), "#ffffff"))
    if T_AWAY + 0.2 <= t < T_SWING0:
        FX.append(music_note(g["x"] + 60, g["y"] - 130, ((t - T_AWAY) * 1.4) % 1, "#ffffff"))
        FX.append(music_note(g["x"] + 20, g["y"] - 120, ((t - T_AWAY) * 1.4 + 0.5) % 1, "#ffd23c"))
    FX.append(impact(705, SHELF[2] + 10, seg(t, T_HOP + 0.08, T_HOP + 0.3), "#ffffff"))
    FX.append(impact(n["x"], NY - NR - 30, seg(t, T_BUCKET, T_BUCKET + 0.25)))
    FX.append(symbol(n["x"] + 40, NY - NR - 120, "?", seg(t, T_BUCKET + 0.12, T_SHUF0 + 0.1), "#ffb020"))
    FX.append(impact(662, NY - NR - 20, seg(t, T_BONG, T_BONG + 0.3)))
    FX.append(vib_lines(662, NY - 70, seg(t, T_BONG, T_BONG + 0.6), 90))
    if T_BONG + 0.2 <= t < T_UNB0:
        FX.append(stars_ring(662, NY - NR - 150, t, 62))
    FX.append(glint(n["x"] + 70, n["y"] - NR - 20, seg(t, T_IDEA, T_IDEA + 0.45), 1.0))
    FX.append(symbol(330, GY - GR - 60, "!", seg(t, T_GSHOCK, T_GSHOCK + 0.6)))
    FX.append(sweat(g["x"] - 90, g["y"] - 100, seg(t, T_CHOMP[1], T_CHOMP[1] + 0.6)))
    if T_GLAND <= t < T_UNCOVER:
        FX.append(sweat(g["x"] + 95, g["y"] - 95, ((t - T_GLAND) * 2.2) % 1, 0.9))
    if T_TWIRL0 <= t < T_REV:
        FX.append(music_note(n["x"] + 60, n["y"] - 120, ((t - T_TWIRL0) * 1.6) % 1, "#ffd23c"))
    FX.append(symbol(300, GY - GR - 60, "?", seg(t, T_UNCOVER + 0.05, T_MAD), "#ffb020"))
    if T_MAD <= t < T_PUFF0 + 0.2:
        for k in range(3):
            FX.append(f'<path d="M{300 - 40 + k*40} {GY - GR - 30 - 30*((t*3+k*0.3)%1):.1f} q8 -14 0 -26" fill="none" stroke="#ff5a3a" stroke-width="7" stroke-linecap="round" opacity="{1-((t*3+k*0.3)%1):.2f}"/>')
    FX.append(wind_lines(380, GY + 40, 560, NY - 20, seg(t, T_BLOW, T_WIND + 0.05)))
    if t >= T_WIND and F.get("show"):
        lx, ly = lens(F) if t < T_LUNGE2 else (0, 0)
        if t < T_LUNGE2:
            FX.append(smoke(lx, ly, seg(t, T_SNUFF, T_SNUFF + 0.6)))
    FX.append(symbol(300, GY - GR - 50, "!", seg(t, T_SEE, T_SEE + 0.45), "#ffd23a"))
    FX.append(symbol(662, NY - NR - 50, "!", seg(t, T_SEE + 0.03, T_SEE + 0.48), "#ffd23a"))
    FX.append(impact(LEV[0], LEV[1] + 20, seg(t, T_LEVUP, T_LEVUP + 0.3)))
    FX.append(spark(LEV[0], LEV[1], seg(t, T_LEVUP, T_LEVUP + 0.35), 5))
    if T_LEVUP + 0.2 <= t < T_LOOKUP:
        FX.append(stars_ring(890, 1555 - GR - 40, t, 80))
    FX.append(sweat(780, 1400, seg(t, T_LOOKEACH, T_LOOKEACH + 0.7), 0.9))
    FX.append(glint(BULB[0], BULB[1] + 20, seg(t, T_ON, T_ON + 0.5), 1.1))
    FX.append(glint(890 + 80, GY - GR - 20, seg(t, T_SLY, T_SLY + 0.45), 0.9))
    FX.append(spark(LEV[0], LEV[1], seg(t, T_DOWN, T_DOWN + 0.35), 9))
    FX.append(symbol(890, GY - GR - 40, "!", seg(t, T_EXCL, T_EXCL + 0.45), "#ffd23a"))
    FX.append(symbol(690, NY - NR - 40, "!", seg(t, T_EXCL + 0.03, T_EXCL + 0.48), "#ffd23a"))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    flare = ""
    if t >= T_FLARE:
        p = seg(t, T_FLARE, T_FLARE + 0.25)
        flare = f'<rect width="{W}" height="{H}" fill="#fffbe6" opacity="{p:.2f}"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/>{flare}</svg>')
    return overlay(svg, hook_title(t + 0.12, "Lights out! Who gets", "THE FLASHLIGHT?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "elec_hum", 0.9, 1.0)
    sfx(0.12, "zap", 0.35, 1.4); sfx(0.3, "zap", 0.4, 1.2)
    sfx(0.05, "gasp", 0.35, 1.6)
    sfx(T_TRIP, "zap", 1.0, 0.9); sfx(T_TRIP + 0.02, "breaker", 1.0, 1.0); sfx(T_TRIP + 0.05, "power_off", 0.6, 0.8)
    sfx(T_BLINK, "blip", 0.45, 1.8); sfx(T_BLINK + 0.05, "blip", 0.4, 1.5)
    sfx(1.12, "squeak", 0.3, 1.6); sfx(1.3, "squeak", 0.3, 1.3)
    sfx(T_GLINT, "shine", 0.8, 1.2)
    sfx(T_SPOT, "alert", 0.6, 1.2); sfx(T_SPOT + 0.04, "gasp", 0.5, 1.0); sfx(T_SPOT + 0.06, "gasp", 0.45, 1.6)
    sfx(T_LUNGE0, "whoosh", 0.8, 1.0); sfx(T_LUNGE0 + 0.03, "whoosh", 0.6, 1.4)
    sfx(T_GRAB, "slap", 1.0, 1.0); sfx(T_GRAB + 0.01, "slap", 0.8, 1.3)
    sfx(T_CLICK, "click", 1.0, 0.9); sfx(T_CLICK + 0.02, "power_up", 0.4, 1.6)
    sfx(T_SCREAM, "yelp", 1.0, 0.75); sfx(T_SCREAM + 0.02, "yelp", 0.9, 1.6); sfx(T_SCREAM, "gasp", 0.6, 0.8)
    sfx(T_FLY0, "whoosh", 0.7, 1.2)
    for k in range(4):
        sfx(T_FLY0 + 0.12 + k * 0.2, "whoosh", 0.35, 1.6 + 0.1 * k)
    sfx(T_CATCH, "thunk", 0.8, 1.3); sfx(T_CATCH + 0.02, "pop", 0.4, 1.4)
    sfx(T_DAZ0, "flash_whine", 0.6, 1.2); sfx(T_DAZ0 + 0.08, "yelp", 0.5, 1.8)
    sfx(T_DAZ0 + 0.3, "laugh", 0.5, 0.9)
    sfx(T_AWAY + 0.15, "innocent_whistle", 0.9, 1.0); sfx(T_AWAY + 0.85, "innocent_whistle", 0.8, 1.1)
    for k in range(4):
        sfx(T_SNEAK0 + k * 0.14, "tiptoe", 0.5, 1.1 + 0.1 * (k % 2))
    sfx(T_SNEAK0, "sneak", 0.5, 1.2)
    sfx(T_HOP + 0.08, "bonk", 0.7, 1.4)
    sfx(T_BFALL - 0.02, "creak", 0.4, 1.6)
    sfx(T_BFALL, "fall_whistle", 0.4, 1.8)
    sfx(T_BUCKET, "clank", 1.0, 0.9); sfx(T_BUCKET + 0.02, "metal_crash", 0.5, 1.3)
    sfx(T_BUCKET + 0.15, "blip", 0.4, 0.8)
    sfx(T_SHUF0, "drag", 0.4, 1.4)
    sfx(T_RAKE, "twang", 0.7, 1.0); sfx(T_RAKE + 0.02, "whoosh", 0.5, 1.6)
    sfx(T_BONG, "pan_bong", 1.1, 0.85); sfx(T_BONG + 0.02, "bonk", 0.6, 0.8)
    sfx(T_SWING0, "whoosh", 0.4, 1.3)
    sfx(T_LAUGH0, "laugh", 1.0, 0.8); sfx(T_LAUGH0 + 0.5, "laugh", 0.8, 0.85)
    sfx(T_UNB0, "pop", 0.7, 0.9); sfx(T_UNB0 + 0.02, "whoosh", 0.6, 1.1)
    sfx(T_UNB0 + 0.25, "clatter", 0.6, 1.2)
    sfx(T_UNB0 + 0.7, "clank", 0.5, 1.1)
    sfx(T_IDEA, "ding", 0.8, 1.3)
    sfx(T_HANDS0, "suspense", 0.5, 1.0)
    for tc in T_CHOMP:
        sfx(tc, "growl", 1.0, 1.0); sfx(tc + 0.08, "chomp", 0.7, 0.6)
    sfx(T_GSHOCK, "gasp", 0.8, 0.8)
    sfx(T_YELP, "yelp", 1.1, 0.8); sfx(T_YELP + 0.02, "whoosh", 0.6, 1.0)
    for k in range(3):
        sfx(T_YELP + 0.1 + k * 0.15, "whoosh", 0.3, 1.8)
    sfx(T_GLAND, "thud", 0.9, 0.9)
    sfx(T_TOSS1, "pop", 0.6, 1.5)
    sfx(T_GLAND + 0.15, "chatter", 0.5, 1.0)
    sfx(T_TWIRL0, "laugh", 0.7, 1.6); sfx(T_TWIRL0 + 0.1, "xylo", 0.5, 1.2)
    for tm in T_MINI:
        sfx(tm, "chomp", 0.6, 1.4)
    sfx(T_MINI[0] + 0.1, "laugh", 0.5, 1.8)
    sfx(T_UNCOVER, "blip", 0.5, 1.2)
    sfx(T_MAD, "grumble", 0.9, 1.0)
    sfx(T_PUFF0, "inhale", 1.0, 0.9); sfx(T_PUFF0 + 0.1, "balloon", 0.5, 1.0)
    sfx(T_BLOW, "blow", 1.0, 0.9); sfx(T_BLOW + 0.02, "fwoosh", 0.7, 1.1)
    sfx(T_WIND, "zap", 0.4, 1.8); sfx(T_WIND + 0.05, "power_off", 0.6, 1.4)
    sfx(T_SNUFF, "poof", 0.5, 1.6)
    sfx(T_SHAKE0, "shaker", 0.8, 1.1); sfx(T_SHAKE0 + 0.15, "click", 0.6, 1.0); sfx(T_SHAKE0 + 0.25, "click", 0.6, 1.1)
    sfx(T_SEE, "alert", 0.7, 1.0)
    sfx(T_LUNGE2, "whoosh", 0.8, 0.9)
    sfx(T_CLOUD, "scuffle", 1.0, 1.0); sfx(T_CLOUD + 1.1, "scuffle", 1.0, 1.05)
    for k, ts in enumerate(T_STROBE):
        sfx(ts, "click", 0.7, 1.0 + 0.1 * k); sfx(ts + 0.02, "shutter", 0.35, 1.2)
    sfx(T_STROBE[0] + 0.05, "squish", 0.6, 1.0)
    sfx(T_STROBE[1] + 0.05, "strain", 0.5, 1.4)
    sfx(T_STROBE[2] + 0.05, "stretch", 0.5, 1.0)
    sfx(T_STROBE[3] + 0.05, "yelp", 0.5, 1.5)
    sfx(T_FLING, "whoosh", 0.9, 0.8); sfx(T_FLING + 0.05, "yelp", 0.7, 0.8)
    sfx(T_LEVUP, "breaker", 1.1, 0.95); sfx(T_LEVUP, "bonk", 0.8, 0.8); sfx(T_LEVUP + 0.02, "zap", 0.6, 1.0)
    sfx(T_LEVUP + 0.04, "light_on", 0.9, 1.0)
    sfx(T_ON, "ding", 0.4, 1.6)
    sfx(T_LOOKUP, "blip", 0.4, 1.4)
    sfx(T_LOOKEACH, "blip", 0.4, 1.1); sfx(T_LOOKEACH + 0.05, "gulp", 0.6, 1.2)
    sfx(T_LOOKDOWN, "blip", 0.4, 0.9)
    sfx(T_SLIDE0, "squeak_slide", 0.9, 1.0); sfx(T_SLIDE1, "thud", 0.7, 1.1); sfx(T_SLIDE1 + 0.02, "plop", 0.5, 1.3)
    sfx(T_OFF, "click", 0.9, 1.1)
    sfx(T_PLACE0, "tiptoe", 0.4, 1.2); sfx(T_PLACE, "tink", 0.8, 1.2)
    sfx(T_NOD, "pop", 0.35, 1.2); sfx(T_NOD + 0.05, "pop", 0.3, 1.5)
    sfx(T_SLY, "sneak", 0.7, 1.0); sfx(T_SLY + 0.1, "shine", 0.4, 1.4)
    sfx(T_REACH0, "creak", 0.4, 1.4)
    sfx(T_DOWN, "breaker", 1.1, 1.0); sfx(T_DOWN + 0.03, "power_off", 0.6, 0.8)
    sfx(T_EYES + 0.15, "blip", 0.45, 1.8)
    sfx(T_GLINT2, "shine", 0.8, 1.2)
    sfx(T_SPOT2, "gasp", 0.6, 0.9)
    sfx(T_EXCL, "alert", 0.7, 1.2)
    sfx(T_LUNGE3, "whoosh", 0.9, 0.9)
    sfx(T_CLOUD2, "scuffle", 1.0, 1.1); sfx(T_CLOUD2 + 0.9, "scuffle", 0.9, 1.0)
    sfx(T_SPIN0, "click", 0.8, 1.0); sfx(T_SPIN0 + 0.05, "whirr", 0.5, 1.2)
    sfx(T_FLARE, "shine", 1.0, 1.0); sfx(T_FLARE, "fwoosh", 0.6, 1.3)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
