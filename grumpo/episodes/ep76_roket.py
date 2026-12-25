"""Grumpo & Nibbo — Episode 76: 10 Seconds to Midnight, 1 Firework Left (New Year's Eve balcony, 60 fps).

Front view of an apartment balcony on New Year's Eve: glass railing, night city skyline with a lit clock tower,
string lights, a sliding door on the left, a big potted plant on the right, a little bistro table in the middle
with ONE bottle rocket standing in an empty bottle (+ a matchbox, a bottle of sparkling cider and a lighter).
1 thing, 2 people — the countdown overlay runs 10 -> 0.
Structure: F countdown counter + O hot potato (everyone wants the rocket... until its fuse is lit).
Ending: unexpected twist — the rocket is a dud at midnight; Grumpo's angry flick knocks it over, it re-ignites,
pinballs around the balcony and goes up as the biggest firework over the whole city. Then its stick bonks Grumpo.
  0. t=0: both lunge and slap a hand on the rocket at the same time; glare bolt.
  1. Tug: the rocket comes out of the bottle, Nibbo's hand slips -> he is slingshotted into the potted plant.
  2. Grumpo (on his butt, rocket in hand) gets up smug, strikes a match and slooowly brings it to the fuse.
  3. Nibbo pops out of the leaves, shakes the cider bottle -> POP: cork bonks Grumpo, spray soaks him + the match.
     The wet match droops. Grumpo spits water.
  4. Nibbo clicks the lighter; Grumpo holds the rocket up high; Nibbo hops on his head and lights the fuse himself.
     Grumpo grins (it's lit and it's his!) ... then realises it is lit IN HIS HAND.
  5. Hot potato: the sparking rocket flies back and forth, faster and faster, the fuse getting shorter.
  6. Grumpo jams it back into the bottle; both dive behind the plant, ears covered. 0: the clock tower DONGs,
     the city sky explodes with fireworks... their rocket: 'pfft'. Dud.
  7. Sigh. Grumpo flicks it angrily: the bottle tips, the nose points at Nibbo -> FWOOSH. Nibbo flattens, the rocket
     pinballs (plant, floor, door frame — Grumpo flattens) and shoots up: the biggest purple-and-yellow burst with a
     heart. Jaws drop, high five. The spent stick falls back down and bonks Grumpo. Nibbo laughs, wink.
Hook: "10 seconds to 2027," / "1 FIREWORK LEFT!"  — counter: MIDNIGHT IN 10 -> 0 -> HAPPY 2027!
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 24.3
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

GROUND = 1730.0
GY = GROUND - GR + 4
NY = GROUND - NR + 4
TX = 530.0                       # table centre
TT = 1598.0                      # table top
RB_Y = 1420.0                    # rocket body centre when standing in the bottle
PX = 1025.0                       # plant centre
GX0, NX0 = 300.0, 770.0
TOWER = (700.0, 1395.0)          # clock face centre (far)

# ---------------------------------------------------------------- timeline
T_SLAP = 0.45
T_BOLT0, T_BOLT1 = 0.62, 1.05
T_TUG0 = 1.0
T_SLIP = 1.5
T_NPLANT = 1.9
T_GLAND = 1.75
T_GUP0, T_GUP1 = 1.9, 2.2
T_MREACH, T_MTAKE = 2.25, 2.45
T_STRIKE = 2.65
T_APP0, T_APP1 = 2.95, 4.4
T_NPOP = 2.6
T_NHOP0, T_NHOP1 = 3.0, 3.35
T_NGRAB = 3.45
T_SHAKE0, T_SHAKE1 = 3.55, 4.2
T_POP = 4.35
T_CORK = 4.5
T_SPRAY1 = 5.0
T_TSS = 4.52
T_SPIT = 5.15
T_DROOP0, T_DROOP1 = 5.35, 5.75
T_TOSS = 5.85
T_NPUT = 5.65
T_NLIGHTER = 5.95
T_CLICK = 6.15
T_RAISE0, T_RAISE1 = 6.25, 6.55
T_NJ0, T_NJ1 = 6.6, 7.05
T_LIT = 7.45
T_NOFF0, T_NOFF1 = 7.62, 8.05
T_REAL = 8.55
PASSES = [(9.35, 0.48, "G"), (10.05, 0.42, "N"), (10.7, 0.37, "G"), (11.25, 0.32, "N"),
          (11.75, 0.28, "G"), (12.2, 0.25, "N"), (12.6, 0.22, "G"), (12.95, 0.2, "N")]
T_LASTCATCH = PASSES[-1][0] + PASSES[-1][1]
T_JAM0, T_JAM = 13.22, 13.48
T_DASH0, T_DASH1 = 13.55, 13.95
T_ZERO = 14.8
T_DUD = 15.0
T_OUT0, T_OUT1 = 15.5, 16.0
T_LOOK2 = 16.3
T_SIGH = 16.45
T_FLICK = 17.0
T_TIP0, T_TIP1 = 17.04, 17.24
T_NSEE = 17.24
T_NFLAT0, T_NFLAT1 = 17.32, 17.78
T_FIRE = 17.45
PIN = [(17.45, (720.0, 1542.0)), (17.7, (1010.0, 1400.0)), (17.95, (640.0, 1726.0)), (18.3, (128.0, 1468.0)),
       (18.62, (520.0, 1270.0)), (19.05, (520.0, 640.0)), (19.25, (520.0, 380.0))]
T_GFLAT0, T_GFLAT1 = 18.02, 18.48
T_BOOM = 19.75
BURST = (520.0, 1150.0)
T_HI0, T_HI5 = 20.55, 20.9
T_STICK0, T_STICK1 = 21.5, 22.15
T_NLAUGH0, T_NLAUGH1 = 22.3, 23.2
T_WINK = 23.45

TICKS = [0.0, 1.55, 3.1, 4.65, 6.2, 7.75, 9.3, 10.75, 12.1, 13.45, T_ZERO]   # values 10..0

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


def hop(t, a, b, h):
    return h * math.sin(math.pi * seg(t, a, b))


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
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#05040f" stop-opacity="0"/><stop offset="1" stop-color="#05040f" stop-opacity="0.5"/></radialGradient>'
    '<linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070a24"/><stop offset="0.55" stop-color="#1a1a50"/><stop offset="0.85" stop-color="#3a2a6a"/><stop offset="1" stop-color="#6a3a7a"/></linearGradient>'
    '<radialGradient id="moonglow"><stop offset="0.3" stop-color="#fff6d8" stop-opacity="0.6"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="warm" cx="0.5" cy="0.4" r="0.7"><stop offset="0" stop-color="#ffe2a0"/><stop offset="1" stop-color="#e89a4a"/></radialGradient>'
    '<radialGradient id="fglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe9a0" stop-opacity="0.85"/><stop offset="0.5" stop-color="#ffc04a" stop-opacity="0.3"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="bulbglow"><stop offset="0" stop-color="#fff2b0" stop-opacity="0.7"/><stop offset="1" stop-color="#fff2b0" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="burstglow"><stop offset="0" stop-color="#fff0ff" stop-opacity="0.75"/><stop offset="0.45" stop-color="#c89aff" stop-opacity="0.25"/><stop offset="1" stop-color="#c89aff" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="fl_o" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe066"/><stop offset="1" stop-color="#ff7a1a"/></linearGradient>'
    '<linearGradient id="glassb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.5"/><stop offset="0.45" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'
)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = INK
    base = mix_hex("#9466e0", "#ff6a52", red)
    puffc = mix_hex("#b08af0", "#ff9a80", red)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed_happy = f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    squeeze = f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_angry = f'<path d="M-74 -36 L -18 -10 M74 -36 L 18 -10" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'

    def eyes(rx=21, ry=25, pr=8):
        return (f'<ellipse cx="-38" cy="16" rx="{rx}" ry="{ry}" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="{rx}" ry="{ry}" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                f'<circle cx="{-36+lx*9:.1f}" cy="{18+ly*9:.1f}" r="{pr}" fill="{ink}"/><circle cx="{36+lx*9:.1f}" cy="{18+ly*9:.1f}" r="{pr}" fill="{ink}"/>')
    if kind == "strain":
        o.append(cover + squeeze + brows_angry + f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "grin":
        o.append(eyes(22, 26, 9) + brows_up + f'<path d="M-46 54 q46 50 92 0z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-34 58 h68 v8 q-34 10 -68 0z" fill="#fff"/>')
    elif kind == "deflate":
        o.append(eyes(19, 22, 6) + brows_up + f'<path d="M-30 76 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "squeeze":
        o.append(cover + squeeze + brows_up + f'<path d="M-24 76 q12 -10 24 0 t24 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "wet":           # eyes shut, water in the face, mouth wobbly
        o.append(cover + f'<path d="M-56 16 h36 M20 16 h36" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>' + brows_up
                 + f'<ellipse cx="0" cy="74" rx="16" ry="12" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "puff":          # cheeks full of water
        o.append(eyes(19, 22, 7) + brows_angry + f'<ellipse cx="-70" cy="62" rx="34" ry="28" fill="{puffc}" stroke="{OL}" stroke-width="4"/>'
                 f'<ellipse cx="70" cy="62" rx="34" ry="28" fill="{puffc}" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M-12 76 h24" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "spit":
        o.append(cover + squeeze + brows_angry + f'<ellipse cx="0" cy="76" rx="14" ry="10" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "awe":
        o.append(eyes(24, 28, 7) + brows_up + f'<ellipse cx="0" cy="80" rx="24" ry="30" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>'
                 f'<circle cx="{-30+lx*9:.1f}" cy="{10+ly*9:.1f}" r="4" fill="#fff"/><circle cx="{42+lx*9:.1f}" cy="{10+ly*9:.1f}" r="4" fill="#fff"/>')
    elif kind == "laugh":
        o.append(cover + closed_happy + brows_up + f'<path d="M-36 60 q36 50 72 0z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-20 84 q20 12 40 0" fill="#ff7a9a"/>')
    elif kind == "smugshut":      # dramatic, eyes closed, smug grin
        o.append(cover + f'<path d="M-58 18 q20 10 38 0 M20 18 q20 10 38 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 + brows_flat + f'<path d="M-30 64 q34 24 64 -8" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "peek":          # wide suspicious eyes, flat mouth
        o.append(eyes(21, 25, 8) + brows_flat + f'<path d="M-20 78 h40" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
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
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    squeeze = f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    up_b = f'<path d="M-24 -20 q7 -5 14 -2 M24 -20 q-7 -5 -14 -2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(squeeze + det_b + cheeks + f'<rect x="-10" y="10" width="20" height="10" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>')
    elif kind == "sly":
        o.append(f'<path d="M-21 -2 h14 M7 -2 h14" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="{-14+lx*4:.1f}" cy="2" rx="5" ry="4" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="2" rx="5" ry="4" fill="{d}"/>'
                 + det_b + cheeks + f'<path d="M-12 12 q12 10 24 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "squeeze":
        o.append(squeeze + up_b + cheeks + f'<path d="M-8 16 q4 -4 8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wow":
        o.append(big + cheeks + up_b + f'<ellipse cx="0" cy="20" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "awe":
        o.append(big + cheeks + up_b + f'<ellipse cx="0" cy="20" rx="11" ry="14" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>'
                 f'<circle cx="{-16+lx*3:.1f}" cy="{-10+ly*3:.1f}" r="2" fill="#fff"/><circle cx="{12+lx*3:.1f}" cy="{-10+ly*3:.1f}" r="2" fill="#fff"/>')
    elif kind == "laugh":
        o.append(f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-14 8 q14 22 28 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "deflate":
        o.append(eyes + up_b + f'<path d="M-12 16 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wink":
        o.append(cheeks + f'<path d="M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "peek":
        o.append(big + cheeks + up_b + f'<path d="M-6 16 h12" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def stars_ring(x, y, t, r=70):
    return "".join(star_twinkle(x + r * math.cos(t * 6 + k * 2.1), y + 16 * math.sin(t * 6 + k * 2.1), 0.5) for k in range(3))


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


def heart(x, y, s, op, col="#ff5a7a", st=OL):
    if op <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            f'<path d="M0 14 C -30 -8 -26 -30 -12 -30 C -4 -30 0 -22 0 -18 C 0 -22 4 -30 12 -30 C 26 -30 30 -8 0 14Z" fill="{col}" stroke="{st}" stroke-width="4" stroke-linejoin="round"/></g>')


def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def sparks(x, y, t, n=7, r=34, seed=1, s=1.0):
    """fizzing fuse sparks around a point."""
    rnd = random.Random(seed)
    o = [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{38*s:.1f}" fill="url(#fglow)"/>']
    for k in range(n):
        ph = (t * (3.5 + rnd.random() * 2) + rnd.random()) % 1
        a = rnd.uniform(0, math.tau) + t * 3
        d = (6 + r * ph) * s
        px, py = x + d * math.cos(a), y + d * math.sin(a) + 10 * ph * ph
        L = 10 * (1 - ph) * s + 3
        o.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{px - L*math.cos(a):.1f}" y2="{py - L*math.sin(a):.1f}" stroke="#fff27a" stroke-width="{4*s:.1f}" stroke-linecap="round" opacity="{1-ph*0.7:.2f}"/>')
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7*s:.1f}" fill="#ffffff" stroke="#ffb020" stroke-width="3"/>')
    return "".join(o)


def puff(x, y, p, s=1.0, col="#d8d8e4", st="#9a9ab0"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(4):
        a = math.radians(-90 + (k - 1.5) * 40)
        d = 12 + 50 * eout(p)
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*s - 30*p:.1f}" r="{(10+16*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="3" opacity="{0.9*(1-p):.2f}"/>')
    return "".join(o)


def drops(x, y, t, n, spread, op, seed=3):
    """water drops falling from a soaked body."""
    if op <= 0:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        ph = (t * (1.6 + rnd.random()) + rnd.random()) % 1
        dx = rnd.uniform(-spread, spread)
        yy = y + 120 * ph * ph
        o.append(f'<path d="M{x+dx:.1f} {yy-12:.1f} q8 12 0 18 q-8 -6 0 -18z" fill="#9fdcff" stroke="#2a6a9a" stroke-width="3" opacity="{op*(1-ph):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- background
STARS = [(random.Random(k).uniform(-500, 1600), random.Random(k + 99).uniform(300, 1280), random.Random(k + 7).uniform(1.5, 3.5)) for k in range(90)]


def skyline():
    rnd = random.Random(21)
    o = []
    # far layer
    x = -500
    while x < 1700:
        w = rnd.uniform(90, 170)
        top = rnd.uniform(1400, 1470)
        o.append(f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="{GROUND-top:.0f}" fill="#2a2452"/>')
        for wy in range(int(top) + 14, 1720, 26):
            for wx in range(int(x) + 10, int(x + w) - 12, 22):
                if rnd.random() < 0.35:
                    o.append(f'<rect x="{wx}" y="{wy}" width="9" height="12" fill="#ffd77a" opacity="0.55"/>')
        x += w + rnd.uniform(4, 20)
    # near layer
    x = -520
    while x < 1700:
        w = rnd.uniform(130, 230)
        top = rnd.uniform(1450, 1520)
        if abs(x + w / 2 - TOWER[0]) < 160:
            x += w
            continue
        o.append(f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="{GROUND-top:.0f}" fill="#1f1a40"/>'
                 f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="6" fill="#3a3270"/>')
        for wy in range(int(top) + 18, 1720, 32):
            for wx in range(int(x) + 14, int(x + w) - 16, 28):
                if rnd.random() < 0.45:
                    c = rnd.choice(["#ffe08a", "#ffd06a", "#bfe6ff"])
                    o.append(f'<rect x="{wx}" y="{wy}" width="12" height="15" rx="2" fill="{c}" opacity="0.8"/>')
        x += w + rnd.uniform(6, 30)
    return "".join(o)


SKYLINE = skyline()


def clock_tower(t):
    cx, cy = TOWER
    o = [f'<path d="M{cx-48} {GROUND} V{cy+40} H{cx+48} V{GROUND}Z" fill="#2c2656" stroke="#151230" stroke-width="4"/>'
         f'<path d="M{cx-58} {cy+46} h116 v-92 h-116z" fill="#352e66" stroke="#151230" stroke-width="4"/>'
         f'<path d="M{cx-62} {cy-46} L{cx} {cy-150} L{cx+62} {cy-46}Z" fill="#2c2656" stroke="#151230" stroke-width="4"/>'
         f'<path d="M{cx} {cy-150} V{cy-178}" stroke="#151230" stroke-width="5"/>']
    for wy in range(int(cy) + 70, int(GROUND), 40):
        o.append(f'<rect x="{cx-10}" y="{wy}" width="20" height="24" rx="10" fill="#ffd77a" opacity="0.7"/>')
    glow = 0.0
    if t >= T_ZERO:
        glow = math.exp(-(t - T_ZERO) * 1.5)
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{60 + 40*glow:.1f}" fill="url(#moonglow)" opacity="{0.6+0.4*glow:.2f}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="38" fill="#fff3c8" stroke="#151230" stroke-width="5"/>')
    for k in range(12):
        a = math.radians(k * 30)
        o.append(f'<line x1="{cx + 30*math.sin(a):.1f}" y1="{cy - 30*math.cos(a):.1f}" x2="{cx + 35*math.sin(a):.1f}" y2="{cy - 35*math.cos(a):.1f}" stroke="#3a2a4a" stroke-width="3"/>')
    # minute hand creeps to 12 by T_ZERO
    m = -12 * (1 - seg(t, 0, T_ZERO))
    a = math.radians(m)
    o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + 30*math.sin(a):.1f}" y2="{cy - 30*math.cos(a):.1f}" stroke="#1a1028" stroke-width="4" stroke-linecap="round"/>'
             f'<line x1="{cx}" y1="{cy}" x2="{cx + 1.5:.1f}" y2="{cy - 20:.1f}" stroke="#1a1028" stroke-width="6" stroke-linecap="round"/>'
             f'<circle cx="{cx}" cy="{cy}" r="4" fill="#1a1028"/>')
    if t >= T_ZERO:
        for k in range(3):
            p = seg(t, T_ZERO + k * 0.25, T_ZERO + k * 0.25 + 1.1)
            if 0 < p < 1:
                o.append(f'<circle cx="{cx}" cy="{cy}" r="{40 + 120*p:.1f}" fill="none" stroke="#fff3c8" stroke-width="{6*(1-p):.1f}" opacity="{0.8*(1-p):.2f}"/>')
    return "".join(o)


FW_COLS = ["#ff5a7a", "#4ac8ff", "#7be08a", "#ffd23a", "#ff9a3a", "#b48af0", "#ffffff"]


def city_fireworks():
    rnd = random.Random(42)
    out = []
    t = T_ZERO + 0.05
    while t < DUR:
        out.append((t, rnd.uniform(-200, 1260), rnd.uniform(1180, 1360), rnd.choice(FW_COLS), rnd.uniform(55, 95)))
        t += rnd.uniform(0.28, 0.55)
    return out


CITY_FW = city_fireworks()


def fw_small(t, t0, x, y, col, r):
    o = []
    up = 0.45
    if t < t0 or t > t0 + up + 1.5:
        return ""
    if t < t0 + up:
        p = seg(t, t0, t0 + up)
        yy = lerp(1560, y, eout(p))
        o.append(f'<line x1="{x:.1f}" y1="{yy+40:.1f}" x2="{x:.1f}" y2="{yy:.1f}" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
        return "".join(o)
    p = seg(t, t0 + up, t0 + up + 1.5)
    rr = r * eout(min(1, p * 2.2))
    fall = 40 * p * p
    op = 1 - p
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr*1.4:.1f}" fill="{col}" opacity="{0.18*op:.2f}"/>')
    for k in range(14):
        a = math.radians(k * (360 / 14))
        x1, y1 = x + rr * math.cos(a), y + rr * math.sin(a) + fall
        x0_, y0_ = x + rr * 0.55 * math.cos(a), y + rr * 0.55 * math.sin(a) + fall * 0.6
        o.append(f'<line x1="{x0_:.1f}" y1="{y0_:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="4" stroke-linecap="round" opacity="{op:.2f}"/>'
                 f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="4" fill="#ffffff" opacity="{op:.2f}"/>')
    return "".join(o)


def string_lights(t):
    x0, y0, x1, y1 = 150.0, 1230.0, 1200.0, 1250.0
    o = [f'<path d="M{x0} {y0} Q {(x0+x1)/2} {y0+150} {x1} {y1}" fill="none" stroke="{OL}" stroke-width="4"/>']
    cols = ["#ff5a6e", "#ffd23a", "#4ac8ff", "#7be08a", "#ff9a3a"]
    n = 14
    for k in range(n):
        q = (k + 0.5) / n
        x = (1 - q) ** 2 * x0 + 2 * (1 - q) * q * (x0 + x1) / 2 + q * q * x1
        y = (1 - q) ** 2 * y0 + 2 * (1 - q) * q * (y0 + 150) + q * q * y1
        on = 0.55 + 0.45 * math.sin(t * 4 + k * 1.3)
        c = cols[k % 5]
        o.append(f'<circle cx="{x:.1f}" cy="{y+16:.1f}" r="30" fill="url(#bulbglow)" opacity="{on*0.7:.2f}"/>'
                 f'<rect x="{x-5:.1f}" y="{y-2:.1f}" width="10" height="10" fill="#3a3a44"/>'
                 f'<ellipse cx="{x:.1f}" cy="{y+18:.1f}" rx="9" ry="13" fill="{c}" stroke="{OL}" stroke-width="3" opacity="{0.6+0.4*on:.2f}"/>')
    return "".join(o)


def door_wall(t):
    o = [f'<rect x="-900" y="700" width="1040" height="{GROUND-700}" fill="#4a3a6a"/>',
         f'<path d="M-900 700 h1040" stroke="{OL}" stroke-width="6"/>']
    # brick texture
    for ry in range(720, int(GROUND), 46):
        off = 0 if (ry // 46) % 2 else 40
        for rx in range(-900 + off, 120, 80):
            o.append(f'<rect x="{rx}" y="{ry}" width="74" height="40" rx="4" fill="#55447a" opacity="0.55"/>')
    # sliding door
    dx0, dx1, dy0 = -110.0, 120.0, 1200.0
    o.append(f'<rect x="{dx0-14}" y="{dy0-14}" width="{dx1-dx0+28}" height="{GROUND-dy0+14}" fill="#2b2240" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{dx0}" y="{dy0}" width="{dx1-dx0}" height="{GROUND-dy0}" fill="url(#warm)"/>')
    # interior: lamp + curtain + party garland
    o.append(f'<path d="M{dx0+20} {dy0+260} h70 l-20 -60 h-30z" fill="#fff6d8" stroke="#a0603a" stroke-width="4"/>'
             f'<line x1="{dx0+55}" y1="{dy0+260}" x2="{dx0+55}" y2="{GROUND-40}" stroke="#a0603a" stroke-width="6"/>'
             f'<path d="M{dx1-70} {dy0} q-20 260 10 {GROUND-dy0} h60 V{dy0}z" fill="#c0504a" opacity="0.9"/>'
             f'<path d="M{dx0} {dy0+40} q{(dx1-dx0)/2} 60 {dx1-dx0} 0" fill="none" stroke="#ffd23a" stroke-width="6" stroke-dasharray="14 10"/>')
    o.append(f'<path d="M{(dx0+dx1)/2} {dy0} V{GROUND}" stroke="#2b2240" stroke-width="12"/>'
             f'<path d="M{dx0+18} {dy0+30} l60 -0 M{dx0+18} {dy0+60} l36 0" stroke="#ffffff" stroke-width="6" opacity="0.35"/>')
    return "".join(o)


def railing():
    o = []
    top = 1552.0
    posts = [x for x in range(150, 1500, 190)]
    o.append(f'<rect x="140" y="{top+14}" width="1500" height="{GROUND-top-14}" fill="#8fd0ff" opacity="0.13"/>')
    for k, x in enumerate(posts[:-1]):
        o.append(f'<path d="M{x+40} {top+40} l60 60 M{x+70} {top+40} l30 30" stroke="#ffffff" stroke-width="6" opacity="0.18" stroke-linecap="round"/>')
    for x in posts:
        o.append(f'<rect x="{x-8}" y="{top}" width="16" height="{GROUND-top}" fill="#5a5f74" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="130" y="{top-8}" width="1520" height="20" rx="8" fill="#b07a45" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="136" y="{top-4}" width="1508" height="5" rx="2" fill="#d6a06a"/>')
    return "".join(o)


def floor_and_below():
    o = [f'<rect x="-900" y="{GROUND}" width="3000" height="26" fill="#c48a58" stroke="{OL}" stroke-width="5"/>']
    for x in range(-880, 2000, 110):
        o.append(f'<path d="M{x} {GROUND+3} v22" stroke="#8a5a34" stroke-width="3"/>')
    o.append(f'<rect x="-900" y="{GROUND+26}" width="3000" height="46" fill="#8e8a9e" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-900" y="{GROUND+72}" width="3000" height="700" fill="#3a2f58"/>')
    # neighbour's lit window below + AC unit
    o.append(f'<rect x="260" y="{GROUND+150}" width="260" height="230" fill="url(#warm)" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M390 {GROUND+150} v230 M260 {GROUND+265} h260" stroke="#2b2240" stroke-width="10"/>'
             f'<rect x="700" y="{GROUND+170}" width="170" height="110" rx="10" fill="#cfd4de" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="785" cy="{GROUND+225}" r="38" fill="#9aa0ae" stroke="{OL}" stroke-width="4"/>')
    for k in range(6):
        o.append(f'<path d="M785 {GROUND+225} l{36*math.cos(k*1.05):.1f} {36*math.sin(k*1.05):.1f}" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def background(t):
    o = [f'<rect x="-900" y="-400" width="3000" height="{GROUND+400}" fill="url(#nsky)"/>']
    for x, y, r in STARS:
        tw = 0.5 + 0.5 * math.sin(t * 2 + x)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#ffffff" opacity="{0.35+0.5*tw:.2f}"/>')
    o.append('<circle cx="900" cy="1010" r="150" fill="url(#moonglow)"/><circle cx="900" cy="1010" r="58" fill="#fff3c8"/>'
             '<circle cx="925" cy="995" r="52" fill="#1a1a50" opacity="0.92"/>')
    o.append(clock_tower(t))
    o.append(SKYLINE)
    for c in CITY_FW:
        o.append(fw_small(t, *c))
    o.append(f'<rect x="-900" y="1600" width="3000" height="140" fill="#6a3a7a" opacity="0.25"/>')
    o.append(railing())
    o.append(door_wall(t))
    o.append(string_lights(t))
    o.append(floor_and_below())
    return "".join(o)


# ---------------------------------------------------------------- props
def plant_shake(t):
    s = 0.0
    for t0, a in ((T_NPLANT, 26), (T_NPOP, 12), (T_NHOP0, 10), (PIN[1][0], 30)):
        if t >= t0:
            s += a * math.sin((t - t0) * 22) * math.exp(-(t - t0) * 4)
    return s


LEAVES = [(-110, -150, -40, 1.0), (90, -170, 35, 1.0), (-40, -230, -12, 1.1), (40, -250, 10, 1.05), (-90, -20, -60, 0.75),
          (140, -80, 70, 0.85), (0, -300, 0, 1.0), (-90, -280, -30, 0.9), (95, -290, 28, 0.9)]


def plant_svg(t, back=False):
    """big potted monstera-ish plant. back=True: the leaves layer only (drawn behind Nibbo-in-the-plant)."""
    sh = plant_shake(t)
    o = []
    top = 1600.0
    for k, (dx, dy, ang, s) in enumerate(LEAVES):
        if back and k % 2:
            continue
        w = sh * (0.6 + 0.4 * (k % 3) / 2)
        lx, ly = PX + dx + w * 0.5, top + dy
        o.append(f'<path d="M{PX:.1f} {top:.1f} Q {PX + dx*0.4:.1f} {top + dy*0.5:.1f} {lx:.1f} {ly+40:.1f}" fill="none" stroke="#2e7a3a" stroke-width="7"/>')
        o.append(f'<g transform="translate({lx:.1f} {ly:.1f}) rotate({ang + w*0.4:.1f}) scale({s:.2f})">'
                 f'<path d="M0 60 C -70 40 -80 -40 0 -80 C 80 -40 70 40 0 60Z" fill="#3fae55" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 '<path d="M0 56 V-70" stroke="#2a7a3a" stroke-width="4"/>'
                 '<path d="M0 20 l-40 -24 M0 -10 l-36 -26 M0 20 l40 -24 M0 -10 l36 -26" stroke="#2a7a3a" stroke-width="3"/>'
                 '<path d="M-60 0 l18 -4 M60 0 l-18 -4" stroke="#1f1a3a" stroke-width="6" opacity="0.5"/>'
                 '<ellipse cx="-22" cy="-36" rx="14" ry="6" fill="#ffffff" opacity="0.25" transform="rotate(-40 -22 -36)"/></g>')
    if back:
        return "".join(o)
    # pot
    o.append(f'<path d="M{PX-95} {top} h190 l-22 {GROUND-top} h-146z" fill="#d0643a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<rect x="{PX-106}" y="{top-22}" width="212" height="34" rx="10" fill="#e07a4a" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{PX-70} {top+30} l-10 80" stroke="#f29a6a" stroke-width="10" stroke-linecap="round" opacity="0.7"/>')
    return "".join(o)


def leaf_burst(x, y, p, seed=5):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(6):
        a = rnd.uniform(-math.pi, 0)
        d = 60 + 220 * eout(p)
        lx, ly = x + d * math.cos(a), y + d * math.sin(a) + 260 * p * p
        o.append(f'<g transform="translate({lx:.1f} {ly:.1f}) rotate({rnd.uniform(0,360) + 500*p:.0f}) scale(0.35)" opacity="{1-p*0.6:.2f}">'
                 f'<path d="M0 60 C -70 40 -80 -40 0 -80 C 80 -40 70 40 0 60Z" fill="#3fae55" stroke="{OL}" stroke-width="10"/></g>')
    return "".join(o)


def table_svg():
    o = [f'<rect x="{TX-9}" y="{TT}" width="18" height="{GROUND-TT-8}" fill="#3a3a48" stroke="{OL}" stroke-width="4"/>',
         f'<ellipse cx="{TX}" cy="{GROUND-6}" rx="62" ry="12" fill="#3a3a48" stroke="{OL}" stroke-width="5"/>',
         f'<path d="M{TX-125} {TT} v12 a125 20 0 0 0 250 0 v-12z" fill="#6a6a7e" stroke="{OL}" stroke-width="5"/>',
         f'<ellipse cx="{TX}" cy="{TT}" rx="125" ry="20" fill="#9a9ab0" stroke="{OL}" stroke-width="5"/>',
         f'<ellipse cx="{TX-40}" cy="{TT-5}" rx="50" ry="6" fill="#ffffff" opacity="0.3"/>']
    return "".join(o)


def bottle_tilt(t):
    return 80 * eio(seg(t, T_TIP0, T_TIP1)) if t >= T_TIP0 else 0.0


PIV = (TX + 22, TT - 4)


def rocket_bottle(t):
    """the empty brown bottle (rocket stand) — tips over on the flick."""
    ang = bottle_tilt(t)
    o = [f'<g transform="rotate({ang:.1f} {PIV[0]} {PIV[1]})">'
         f'<path d="M{TX-22} {TT-4} v-70 q0 -16 12 -22 v-28 h20 v28 q12 6 12 22 v70z" fill="#a0602a" fill-opacity="0.85" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
         f'<rect x="{TX-16}" y="{TT-60}" width="32" height="26" rx="4" fill="#ffe6b0" stroke="{OL}" stroke-width="3"/>'
         f'<path d="M{TX-14} {TT-70} v50" stroke="#ffffff" stroke-width="5" opacity="0.4" stroke-linecap="round"/></g>']
    return "".join(o)


def rocket_svg(x, y, rot, fuse=1.0, burning=False, t=0.0, exhaust=0.0, dud=False):
    """bottle rocket; origin = body centre, pointing up at rot 0."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    if exhaust > 0:
        fl = 1 + 0.15 * math.sin(t * 60)
        o.append(f'<g transform="translate(0 44) scale({exhaust:.2f} {exhaust*fl:.2f})">'
                 '<path d="M-16 0 Q 0 120 16 0Z" fill="url(#fl_o)" stroke="#b8400a" stroke-width="4"/>'
                 '<path d="M-8 0 Q 0 60 8 0Z" fill="#fff6c8"/></g>')
    # stick
    o.append(f'<rect x="-4" y="40" width="8" height="122" rx="3" fill="#c89a5a" stroke="{OL}" stroke-width="3"/>')
    # body
    o.append(f'<rect x="-17" y="-42" width="34" height="84" rx="6" fill="#e8343a" stroke="{OL}" stroke-width="5"/>'
             '<rect x="-17" y="-20" width="34" height="12" fill="#ffffff"/><rect x="-17" y="10" width="34" height="12" fill="#ffffff"/>'
             '<rect x="-11" y="-36" width="6" height="72" rx="3" fill="#ff9a9a" opacity="0.7"/>'
             f'<path d="M-17 -20 h34 M-17 -8 h34 M-17 10 h34 M-17 22 h34" stroke="{OL}" stroke-width="2" opacity="0.4"/>')
    o.append(f'<path d="M-21 -40 L0 -82 L21 -40Z" fill="#ffd23a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             '<path d="M-8 -50 L0 -70" stroke="#fff6c8" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<rect x="-22" y="34" width="44" height="10" rx="4" fill="#3a3a48" stroke="{OL}" stroke-width="3"/>')
    # fuse
    if fuse > 0.02:
        fx, fy = fuse_tip_local(fuse)
        o.append(f'<path d="M-14 40 Q {-20 - 10*fuse:.1f} {44 + 10*fuse:.1f} {fx:.1f} {fy:.1f}" fill="none" stroke="#6a4a2a" stroke-width="5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def fuse_tip_local(f):
    return -16 - 34 * f, 42 + 20 * f


def fuse_tip(x, y, rot, f):
    lx, ly = fuse_tip_local(f)
    return rot_pt(x + lx, y + ly, x, y, rot)


def fuse_len(t):
    if t < T_LIT:
        return 1.0
    return max(0.0, 1 - seg(t, T_LIT, T_ZERO + 0.15))


def cider_svg(x, y, rot, cork=True, s=1.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
         f'<path d="M-24 60 v-64 q0 -24 14 -34 v-30 h20 v30 q14 10 14 34 v64z" fill="#2f8a4a" fill-opacity="0.92" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
         f'<path d="M-10 -68 v-26 h20 v26z" fill="#ffcf3a" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-20" y="4" width="40" height="34" rx="5" fill="#fff6d8" stroke="{OL}" stroke-width="3"/>'
         '<circle cx="0" cy="21" r="9" fill="#ffd23a" stroke="#a06a0a" stroke-width="3"/>'
         '<path d="M-16 -10 v60" stroke="#ffffff" stroke-width="5" opacity="0.35" stroke-linecap="round"/>']
    if cork:
        o.append(f'<rect x="-8" y="-108" width="16" height="16" rx="5" fill="#d8a868" stroke="{OL}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def cider_mouth(x, y, rot, s=1.0):
    return rot_pt(x, y - 100 * s, x, y, rot)


def lighter_svg(x, y, rot=0, flame=0.0, t=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
         f'<rect x="-11" y="-14" width="22" height="40" rx="5" fill="#3ac0ff" stroke="{OL}" stroke-width="4"/>'
         f'<rect x="-11" y="-24" width="22" height="12" rx="2" fill="#c8ccd8" stroke="{OL}" stroke-width="3"/>'
         f'<circle cx="5" cy="-18" r="4" fill="#5a5a68" stroke="{OL}" stroke-width="2"/>']
    if flame > 0:
        fl = 1 + 0.12 * math.sin(t * 40)
        o.append(f'<circle cx="-3" cy="-46" r="30" fill="url(#fglow)"/>'
                 f'<g transform="translate(-3 -26) scale({flame*0.6:.2f} {flame*0.6*fl:.2f})"><path d="M0 -62 Q 26 -26 20 -6 Q 14 10 0 10 Q -14 10 -20 -6 Q -26 -26 0 -62Z" fill="url(#fl_o)" stroke="#b8400a" stroke-width="4"/>'
                 '<path d="M0 -30 Q 10 -12 8 -2 Q 4 6 0 6 Q -4 6 -8 -2 Q -10 -12 0 -30Z" fill="#fff6c8"/></g>')
    o.append('</g>')
    return "".join(o)


def matchbox_svg(x, y):
    return (f'<g transform="translate({x:.1f} {y:.1f})"><rect x="-26" y="-16" width="52" height="20" rx="3" fill="#3a6ae8" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="-26" y="-16" width="52" height="6" fill="#7a4a2a"/><circle cx="0" cy="-3" r="5" fill="#ffd23a"/></g>')


def match_svg(x, y, rot, lit=0.0, droop=0.0, t=0.0, smoke=0.0):
    """match held at its base (x,y), pointing up. droop: wet match flops over."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale(1.5)">']
    bend = 70 * droop
    tipx, tipy = 4 + 22 * math.sin(math.radians(bend)) * 1.2, -40 + 30 * (1 - math.cos(math.radians(bend)))
    o.append(f'<path d="M0 0 Q 0 -24 {tipx:.1f} {tipy:.1f}" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
             f'<path d="M0 0 Q 0 -24 {tipx:.1f} {tipy:.1f}" fill="none" stroke="#f0d6a0" stroke-width="5" stroke-linecap="round"/>'
             f'<circle cx="{tipx:.1f}" cy="{tipy:.1f}" r="6" fill="{"#3a2a2a" if lit <= 0 or droop > 0 else "#d83a2a"}" stroke="{OL}" stroke-width="2"/>')
    if lit > 0:
        fl = 1 + 0.12 * math.sin(t * 37)
        o.append(f'<circle cx="0" cy="-60" r="34" fill="url(#fglow)"/>'
                 f'<g transform="translate(0 -46) scale({0.55*lit:.2f} {0.55*lit*fl:.2f})"><path d="M0 -62 Q 26 -26 20 -6 Q 14 10 0 10 Q -14 10 -20 -6 Q -26 -26 0 -62Z" fill="url(#fl_o)" stroke="#b8400a" stroke-width="4"/>'
                 '<path d="M0 -30 Q 10 -12 8 -2 Q 4 6 0 6 Q -4 6 -8 -2 Q -10 -12 0 -30Z" fill="#fff6c8"/></g>')
    if 0 < smoke < 1:
        o.append(f'<path d="M{tipx:.1f} {tipy-6:.1f} q 12 -16 0 -32 q -12 -16 0 -32" transform="translate({8*math.sin(smoke*6):.1f} {-60*smoke:.1f})" fill="none" stroke="#c8c8d4" stroke-width="{7*(1-smoke)+2:.1f}" stroke-linecap="round" opacity="{0.85*(1-smoke):.2f}"/>')
    o.append('</g>')
    return "".join(o)


def cork_pos(t):
    """cork flight: bottle mouth -> Grumpo's forehead -> bounces to the floor."""
    if t < T_POP or t > T_CORK + 0.9:
        return None
    if t < T_CORK:
        p = seg(t, T_POP, T_CORK)
        mx, my = cider_mouth(*cider_aim_pose())
        tx, ty = GX0 + 30, GY - 70
        return lerp(mx, tx, p), lerp(my, ty, p) - 30 * math.sin(math.pi * p), 720 * p
    p = seg(t, T_CORK, T_CORK + 0.6)
    x = lerp(GX0 + 30, GX0 + 210, p)
    y = lerp(GY - 70, GROUND - 10, p) - 180 * math.sin(math.pi * p)
    if t > T_CORK + 0.6:
        q = seg(t, T_CORK + 0.6, T_CORK + 0.9)
        x = GX0 + 210 + 40 * q
        y = GROUND - 10 - 50 * math.sin(math.pi * q)
    return x, y, 900 * p


def cork_svg(x, y, r):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({r:.1f})"><rect x="-9" y="-9" width="18" height="18" rx="5" fill="#d8a868" stroke="{OL}" stroke-width="4"/></g>'


def cider_aim_pose():
    """where Nibbo holds the bottle while aiming (centre x, y, rot)."""
    return NX_AIM - 90, NY - 40, -82


NX_AIM = 720.0


# ---------------------------------------------------------------- characters
def g_hold_hand(g):
    return g.get("hold")


def g_state(t):
    g = dict(x=GX0, y=GY, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(1, 0), hands=[None, None],
             red=0.0, wet=0.0, stars=False, hold=None, match=None, ears=False)
    x0 = GX0
    rk_grab = (TX - 16, RB_Y + 8)
    if t < T_SLAP:
        p = eout(seg(t, 0.0, 0.42))
        g["x"] = lerp(270, x0, p)
        p = 0.45 + 0.55 * p
        g["rot"] = 10 * p
        g["ex"], g["look"] = "angry", (1, -0.5)
        hx, hy = g["x"] + 90, g["y"] - 20
        g["hands"] = [None, (lerp(hx, rk_grab[0], p), lerp(hy, rk_grab[1], p))]
        return g
    if t < T_TUG0:
        g["rot"] = 10
        g["ex"], g["look"] = "angry", (1, 0)
        sxq, syq = squash(t, T_SLAP, 0.2, 0.08)
        g["sx"], g["sy"] = sxq, syq
        g["hands"] = [None, (rk_grab[0] + 2 * math.sin(t * 70), rk_grab[1])]
        return g
    if t < T_SLIP:
        p = eio(seg(t, T_TUG0, T_SLIP))
        g["x"] = x0 - 15 * p + 3 * math.sin(t * 50)
        g["rot"] = lerp(10, -14, p)
        g["face"] = "strain"
        g["red"] = 0.3 * p
        ry = RB_Y - 46 * p
        g["hands"] = [None, (TX - 16, ry + 8)]
        return g
    if t < T_GUP0:
        # falls back on his butt with the rocket
        p = seg(t, T_SLIP, T_GLAND)
        g["x"] = lerp(x0 - 15, x0 - 60, eout(p))
        g["rot"] = lerp(-14, -32, eout(p))
        g["y"] = GY - 60 * math.sin(math.pi * p) * (1 - p) if t < T_GLAND else GY + 6
        if t >= T_GLAND:
            g["sx"], g["sy"] = squash(t, T_GLAND, 0.25, 0.2)
        g["face"] = "awe" if t < T_GLAND else None
        g["ex"] = "shock"
        g["look"] = (1, -1)
        hx, hy = g["x"] + 70, g["y"] - 70
        g["hold"] = (hx, hy)
        g["hands"] = [None, (hx, hy)]
        return g
    if t < T_MREACH:
        p = eio(seg(t, T_GUP0, T_GUP1))
        g["x"] = lerp(x0 - 60, x0, p)
        g["rot"] = lerp(-32, 0, p)
        g["y"] = GY + 6 * (1 - p)
        g["ex"], g["look"] = "smug", (-1, -0.5)
        hx = lerp(g["x"] + 70, g["x"] - 95, p)
        hy = lerp(g["y"] - 70, g["y"] + 10, p)
        g["hold"] = (hx, hy)
        g["hands"] = [(hx, hy), None]
        return g
    # rocket in the LEFT hand from here until the throw
    lhx, lhy = g["x"] - 95, g["y"] + 10
    if t < T_STRIKE + 0.3:
        g["ex"], g["look"] = "smug", (1, 0.2)
        if t < T_MTAKE:
            p = eio(seg(t, T_MREACH, T_MTAKE))
            rh = (lerp(g["x"] + 90, 440, p), lerp(g["y"] + 10, TT - 18, p))
        elif t < T_STRIKE:
            p = eio(seg(t, T_MTAKE, T_STRIKE - 0.05))
            rh = (lerp(440, 470, p), lerp(TT - 18, TT - 40, p))
            g["match"] = (rh[0], rh[1], 70, 0.0)
        else:
            p = eout(seg(t, T_STRIKE, T_STRIKE + 0.3))
            rh = (lerp(470, g["x"] + 85, p), lerp(TT - 40, g["y"] - 20, p))
            g["match"] = (rh[0], rh[1], lerp(70, -10, p), eout(seg(t, T_STRIKE, T_STRIKE + 0.12)))
        g["hold"] = (lhx, lhy)
        g["hands"] = [(lhx, lhy), rh]
        return g
    if t < T_CORK:
        p = eio(seg(t, T_APP0, T_APP1))
        g["face"] = "smugshut" if t > T_APP0 + 0.1 else None
        g["ex"], g["look"] = "smug", (-1, 0)
        rhx, rhy = lerp(g["x"] + 85, g["x"] - 52, p), lerp(g["y"] - 20, g["y"] + 40, p)
        lhx2 = lerp(lhx, g["x"] - 112, p)
        g["rot"] = -6 * p
        g["hold"] = (lhx2, lhy)
        g["hands"] = [(lhx2, lhy), (rhx, rhy)]
        g["match"] = (rhx, rhy, lerp(-10, -40, p), 1.0)
        return g
    # cork + spray
    lhx2 = g["x"] - 112
    if t < T_SPRAY1:
        k = t - T_CORK
        g["x"] = x0 - 14 * math.sin(math.pi * seg(t, T_CORK, T_CORK + 0.3))
        g["rot"] = -12 * math.exp(-k * 5) - 6
        g["face"] = "wet"
        g["sx"], g["sy"] = squash(t, T_CORK, 0.3, 0.16)
        g["red"] = 0.2
        g["wet"] = eout(seg(t, T_POP + 0.05, T_CORK + 0.1))
        g["hold"] = (lhx2, lhy)
        g["hands"] = [(lhx2, lhy), (g["x"] - 52, g["y"] + 40)]
        g["match"] = (g["x"] - 52, g["y"] + 40, -40, 0.0, 0.0, seg(t, T_TSS, T_TSS + 0.9))
        return g
    g["wet"] = 1.0 - seg(t, 6.5, 10.0)
    if t < T_DROOP0:
        g["face"] = "puff" if t < T_SPIT else "spit"
        g["look"] = (1, 0)
        if t >= T_SPIT:
            g["sx"], g["sy"] = squash(t, T_SPIT, 0.25, -0.12)
        g["hold"] = (lhx2, lhy)
        g["hands"] = [(lhx2, lhy), (g["x"] - 52, g["y"] + 40)]
        g["match"] = (g["x"] - 52, g["y"] + 40, -40, 0.0, 0.0, seg(t, T_TSS, T_TSS + 0.9))
        return g
    if t < T_TOSS:
        p = seg(t, T_DROOP0, T_DROOP1)
        g["face"], g["look"] = "deflate", (-0.3, -1)
        rh = (lerp(g["x"] - 52, g["x"] + 20, eio(seg(t, T_DROOP0, T_DROOP0 + 0.2))), lerp(g["y"] + 40, g["y"] - 50, eio(seg(t, T_DROOP0, T_DROOP0 + 0.2))))
        g["hold"] = (lhx2, lhy)
        g["hands"] = [(lhx2, lhy), rh]
        g["match"] = (rh[0], rh[1], 0, 0.0, eout(p))
        return g
    if t < T_RAISE0:
        # tosses the wet match away, glares at Nibbo
        p = seg(t, T_TOSS, T_TOSS + 0.2)
        g["ex"], g["look"] = "angry", (1, 0)
        g["red"] = 0.35 * seg(t, T_TOSS, T_TOSS + 0.3)
        rh = (lerp(g["x"] + 20, g["x"] + 100, p), lerp(g["y"] - 50, g["y"] - 90, p))
        g["hold"] = (lhx2, lhy)
        g["hands"] = [(lhx2, lhy), rh if t < T_TOSS + 0.25 else None]
        return g
    raise_h = (x0 - 20, GY - GR - 20)
    if t < T_NJ1:
        p = eout(seg(t, T_RAISE0, T_RAISE1))
        g["ex"], g["look"] = "angry", (0.6, -1)
        g["red"] = 0.35
        g["rot"] = -6 * p
        hx, hy = lerp(lhx2, raise_h[0], p), lerp(lhy, raise_h[1], p)
        g["hold"] = (hx, hy)
        g["hands"] = [(hx, hy), None]
        return g
    if t < T_NOFF1:
        g["sx"], g["sy"] = squash(t, T_NJ1, 0.3, 0.2)
        if t < T_NJ1 + 0.3:
            g["face"] = "squeeze"
        else:
            g["ex"], g["look"] = "grumpy", (0, -1)
        g["red"] = 0.25
        g["rot"] = -6
        g["hold"] = raise_h
        g["hands"] = [raise_h, None]
        return g
    if t < T_REAL:
        g["face"], g["look"] = "grin", (-0.3, -1)
        g["rot"] = -4 + 4 * math.sin(t * 12)
        g["y"] = GY - 10 * abs(math.sin(t * 12))
        g["hold"] = (raise_h[0], raise_h[1] + g["y"] - GY)
        g["hands"] = [g["hold"], None]
        return g
    first = PASSES[0][0]
    if t < first:
        g["ex"], g["look"] = "shock", (-0.3, -1)
        if t > T_REAL + 0.5:
            g["look"] = (1, 0)
        g["red"] = 0.3 * seg(t, T_REAL, T_REAL + 0.4)
        j = 4 * math.sin(t * 80)
        g["x"] = x0 + j
        g["sx"], g["sy"] = squash(t, T_REAL, 0.25, -0.15)
        hx = raise_h[0] + j
        if t > first - 0.15:  # wind-up
            q = seg(t, first - 0.15, first)
            hx, hy = lerp(hx, x0 - 60, q), lerp(raise_h[1], GY - 60, q)
        else:
            hy = raise_h[1]
        g["hold"] = (hx, hy)
        g["hands"] = [(hx, hy), None]
        return g
    # hot potato
    if t < T_JAM0:
        held = holder(t)
        g["red"] = 0.25 + 0.25 * seg(t, first, T_JAM0)
        catch_hand = (x0 + 95, GY - 30)
        if held == "G":
            g["face"] = "awe"
            g["look"] = (0.4, -0.6)
            j = 5 * math.sin(t * 90)
            g["x"] = x0 + j
            hx, hy = catch_hand[0] + j, catch_hand[1] + 6 * math.sin(t * 70)
            g["hold"] = (hx, hy)
            g["hands"] = [None, (hx, hy)]
        else:
            g["ex"], g["look"] = "shock", (1, -0.3)
            g["hands"] = [None, (x0 + 80, GY - 50)]
        for ps, d, fr in PASSES:
            if fr == "N" and ps + d <= t < ps + d + 0.18:
                g["sx"], g["sy"] = squash(t, ps + d, 0.18, 0.12)
        return g
    if t < T_DASH0:
        p = eio(seg(t, T_JAM0, T_JAM))
        g["x"] = lerp(x0, 370, p)
        g["rot"] = 16 * p
        g["face"], g["look"] = "squeeze", (1, 0)
        g["red"] = 0.5
        hx, hy = lerp(x0 + 95, TX, p), lerp(GY - 30, RB_Y + 110, p)
        if t < T_JAM:
            g["hold"] = (hx, hy)
        g["hands"] = [None, (hx, hy)]
        return g
    hide = (930.0, GROUND - GR * 0.86 + 4)
    if t < T_DASH1:
        p = eio(seg(t, T_DASH0, T_DASH1))
        g["x"] = lerp(370, hide[0], p)
        g["y"] = lerp(GY, hide[1], p) - hop(t, T_DASH0, T_DASH1, 60)
        g["rot"] = 22 * math.sin(math.pi * p)
        g["face"], g["look"] = "squeeze", (1, 0)
        g["red"] = 0.4 * (1 - p)
        return g
    if t < T_OUT0:
        g["x"], g["y"] = hide
        g["sy"], g["sx"] = 0.86, 1.06
        g["ears"] = True
        if t < T_ZERO:
            g["face"], g["look"] = "squeeze", (-1, 0)
        elif t < T_ZERO + 0.35:
            g["face"] = "squeeze"
            sxq, syq = squash(t, T_ZERO, 0.3, 0.12)
            g["sx"], g["sy"] = 1.06 * sxq, 0.86 * syq
        else:
            g["face"], g["look"] = "peek", (-1, -0.2)
        return g
    gx_out = 400.0
    if t < T_OUT1:
        p = eio(seg(t, T_OUT0, T_OUT1))
        g["x"] = lerp(hide[0], gx_out, p)
        g["y"] = lerp(hide[1], GY, p) - 26 * abs(math.sin(math.pi * 3 * p))
        g["ex"], g["look"] = "suspicious", (-1, -0.2)
        return g
    g["x"] = gx_out
    if t < T_FLICK - 0.2:
        if t < T_LOOK2:
            g["ex"], g["look"] = "suspicious", (1, -0.6)
        elif t < T_SIGH:
            g["ex"], g["look"] = "grumpy", (1, 0)
        else:
            g["face"] = "deflate"
            s = 1 - 0.08 * math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.4))
            g["sx"], g["sy"] = 1 + 0.04 * (1 - s), s
        return g
    if t < T_FIRE:
        p = eio(seg(t, T_FLICK - 0.2, T_FLICK))
        g["ex"], g["look"] = "angry", (1, -0.5)
        g["red"] = 0.4
        hx, hy = lerp(gx_out + 90, TX - 22, p), lerp(GY - 10, RB_Y - 10, p)
        if t > T_FLICK:
            q = seg(t, T_FLICK, T_FLICK + 0.25)
            hx, hy = lerp(TX - 22, gx_out + 90, q), lerp(RB_Y - 10, GY - 10, q)
            if t > T_TIP1:
                g["ex"], g["look"] = "shock", (1, 0)
                g["red"] = 0.0
        g["hands"] = [None, (hx, hy)]
        return g
    rx, ry, _ = pin_pos(t)
    lk = (cl((rx - g["x"]) / 300, -1, 1), cl((ry - g["y"]) / 300, -1, 1))
    if t < T_GFLAT0:
        g["ex"], g["look"] = "shock", lk
        return g
    if t < T_GFLAT1 + 0.15:
        p = eout(seg(t, T_GFLAT0, T_GFLAT0 + 0.08))
        q = eio(seg(t, T_GFLAT1, T_GFLAT1 + 0.15))
        sy = lerp(1, 0.38, p) * (1 - q) + q
        g["sy"], g["sx"] = sy, 1 + (1 - sy) * 0.6
        g["y"] = GROUND - GR * sy + 4
        g["face"] = "squeeze"
        return g
    if t < T_BOOM:
        g["ex"], g["look"] = "shock", (lk[0] * 0.5, -1) if t > PIN[4][0] else lk
        if t > PIN[5][0]:
            g["face"], g["look"] = "peek", (0.3, -1)
        return g
    if t < T_HI0:
        g["face"], g["look"] = "awe", (0.4, -1)
        g["sx"], g["sy"] = squash(t, T_BOOM, 0.3, -0.12)
        return g
    hi_x = 410.0
    if t < T_STICK1:
        p = eio(seg(t, T_HI0, T_HI5))
        g["x"] = lerp(gx_out, hi_x, p)
        g["y"] = GY - hop(t, T_HI0, T_HI5, 80)
        g["face"] = "grin" if t < T_HI5 else "laugh"
        g["look"] = (1, -0.4)
        hh = (lerp(g["x"] + 90, hi_x + 112, p), lerp(GY - 20, GY - 150, p))
        if t > T_HI5 + 0.25:
            q = eio(seg(t, T_HI5 + 0.25, T_HI5 + 0.5))
            hh = (lerp(hi_x + 112, hi_x + 80, q), lerp(GY - 150, GY - 20, q))
            g["y"] = GY - 14 * abs(math.sin((t - T_HI5) * 12)) * (1 - seg(t, 21.6, 21.9))
        g["hands"] = [None, hh if t < T_HI5 + 0.5 else None]
        if t > 21.6:
            g["face"], g["look"] = None, (1, 0)
            g["ex"] = "smug"
        return g
    g["x"] = hi_x
    g["sx"], g["sy"] = squash(t, T_STICK1, 0.35, 0.25)
    g["stars"] = t < T_STICK1 + 1.2
    g["red"] = 0.45 * seg(t, T_STICK1 + 0.3, T_STICK1 + 0.7)
    if t < T_STICK1 + 0.3:
        g["face"] = "squeeze"
    else:
        g["ex"], g["look"] = "angry", (1, 0)
        if t > T_WINK:
            g["ex"] = "grumpy"
    return g


def holder(t):
    """who holds the rocket during the hot potato ('G', 'N', or None while flying)."""
    h = "G"
    for ps, d, fr in PASSES:
        if t >= ps:
            h = None if t < ps + d else ("N" if fr == "G" else "G")
    return h


def n_state(t):
    n = dict(x=NX0, y=NY, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(-1, 0), hands=[None, None],
             stars=False, hidden=False, leaf=False, cider=None, lighter=None, hold=None, front=False, ears=False, wave=0.0)
    x0 = NX0
    rk_grab = (TX + 16, RB_Y + 8)
    if t < T_SLAP:
        p = eout(seg(t, 0.0, 0.42))
        n["x"] = lerp(810, x0, p)
        p = 0.45 + 0.55 * p
        n["rot"] = -10 * p
        n["face"], n["look"] = "frown", (-1, -0.5)
        hx, hy = n["x"] - 80, n["y"] - 20
        n["hands"] = [(lerp(hx, rk_grab[0], p), lerp(hy, rk_grab[1], p)), None]
        return n
    if t < T_TUG0:
        n["rot"] = -10
        n["face"], n["look"] = "frown", (-1, 0)
        n["sx"], n["sy"] = squash(t, T_SLAP, 0.2, 0.08)
        n["hands"] = [(rk_grab[0] - 2 * math.sin(t * 70), rk_grab[1]), None]
        return n
    if t < T_SLIP:
        p = eio(seg(t, T_TUG0, T_SLIP))
        n["x"] = x0 + 15 * p - 3 * math.sin(t * 50)
        n["rot"] = lerp(-10, 14, p)
        n["face"] = "strain"
        ry = RB_Y - 46 * p
        hx = TX + 16 + 40 * seg(t, T_SLIP - 0.12, T_SLIP)
        n["hands"] = [(hx, ry + 8), None]
        return n
    if t < T_NPLANT:
        p = seg(t, T_SLIP, T_NPLANT)
        n["x"] = lerp(x0 + 15, PX, eout(p))
        n["y"] = lerp(NY, 1440, p) - 200 * math.sin(math.pi * p)
        n["rot"] = 540 * p
        n["face"] = "wow"
        return n
    inleaf = (PX, 1430.0)
    if t < T_NPOP:
        n["x"], n["y"] = inleaf
        n["hidden"] = True
        return n
    if t < T_NHOP0:
        p = eout(seg(t, T_NPOP, T_NPOP + 0.2))
        n["x"], n["y"] = PX - 10, lerp(1470, 1350, p)
        n["leaf"] = True
        n["ex"] = "dizzy" if t < T_NPOP + 0.2 else "happy"
        if t >= T_NPOP + 0.2:
            n["face"], n["look"] = "frown", (-1, 0.3)
        n["sx"], n["sy"] = squash(t, T_NPOP + 0.18, 0.2, -0.12)
        n["behind_leaves"] = True
        return n
    if t < T_NGRAB:
        p = seg(t, T_NHOP0, T_NHOP1)
        n["x"] = lerp(PX - 10, NX_AIM, eio(p))
        n["y"] = lerp(1350, NY, p) - 160 * math.sin(math.pi * p) if t < T_NHOP1 else NY
        n["rot"] = -20 * math.sin(math.pi * p)
        n["face"], n["look"] = "frown", (-1, 0)
        n["leaf"] = t < T_NHOP0 + 0.1
        if t >= T_NHOP1:
            n["sx"], n["sy"] = squash(t, T_NHOP1, 0.2, 0.15)
            q = eio(seg(t, T_NHOP1, T_NGRAB))
            n["hands"] = [(lerp(n["x"] - 70, 604, q), lerp(n["y"], TT - 50, q)), None]
        return n
    n["x"] = NX_AIM
    if t < T_POP:
        p = eio(seg(t, T_NGRAB, T_NGRAB + 0.12))
        cx, cy = lerp(600, NX_AIM - 80, p), lerp(TT - 64, NY - 20, p)
        rot = 0
        if T_SHAKE0 <= t < T_SHAKE1:
            cy += 34 * math.sin((t - T_SHAKE0) * 48)
            rot = 12 * math.sin((t - T_SHAKE0) * 48)
            n["face"] = "strain"
            n["y"] = NY + 6 * math.sin((t - T_SHAKE0) * 48)
        elif t >= T_SHAKE1:
            q = eio(seg(t, T_SHAKE1, T_SHAKE1 + 0.12))
            ax, ay, ar = cider_aim_pose()
            cx, cy, rot = lerp(cx, ax, q), lerp(cy, ay, q), lerp(0, ar, q)
            n["face"], n["look"] = "sly", (-1, 0)
        else:
            n["face"], n["look"] = "sly", (-1, 0)
        n["cider"] = (cx, cy, rot, True)
        n["hands"] = [(cx + 4, cy + 30), None]
        return n
    ax, ay, ar = cider_aim_pose()
    if t < T_SPRAY1:
        k = t - T_POP
        n["x"] = NX_AIM + 40 * eout(seg(t, T_POP, T_SPRAY1))
        sh = 5 * math.sin(t * 70)
        n["face"], n["look"] = ("wow", (-1, 0)) if t < T_POP + 0.25 else ("squeeze", (0, 0))
        n["cider"] = (ax + (n["x"] - NX_AIM) + sh, ay + sh, ar, False)
        n["hands"] = [(ax + (n["x"] - NX_AIM) + 20, ay + 8), None]
        n["sx"], n["sy"] = squash(t, T_POP, 0.2, -0.12)
        return n
    nxp = NX_AIM + 40
    if t < T_NPUT:
        n["x"] = nxp
        n["face"] = "laugh"
        n["y"] = NY - 14 * abs(math.sin((t - T_SPRAY1) * 14))
        n["rot"] = 8 * math.sin((t - T_SPRAY1) * 14)
        n["cider"] = (ax + 40, ay + 10, lerp(ar, -40, seg(t, T_SPRAY1, T_SPRAY1 + 0.2)), False)
        n["hands"] = [(ax + 60, ay + 40), (n["x"] + 30, n["y"] + 60)]
        return n
    if t < T_NJ0:
        n["x"] = nxp
        if t < T_NLIGHTER:
            p = eio(seg(t, T_NPUT, T_NLIGHTER))
            n["face"], n["look"] = "happy", (-1, 0)
            n["face"] = None
            n["hands"] = [(lerp(ax + 60, 640, p), lerp(ay + 40, TT - 20, p)), None]
            return n
        p = eio(seg(t, T_NLIGHTER, T_NLIGHTER + 0.15))
        lx, ly = lerp(640, nxp - 70, p), lerp(TT - 10, NY - 40, p)
        n["lighter"] = (lx, ly, 0, eout(seg(t, T_CLICK, T_CLICK + 0.1)) if t >= T_CLICK else 0.0)
        n["hands"] = [(lx, ly + 10), None]
        n["face"], n["look"] = "sly", (-1, -0.3)
        return n
    on_head = (GX0 + 26, GY - GR - NR + 24)
    if t < T_NJ1:
        p = seg(t, T_NJ0, T_NJ1)
        n["x"] = lerp(nxp, on_head[0], eio(p))
        n["y"] = lerp(NY, on_head[1], p) - 230 * math.sin(math.pi * p)
        n["rot"] = -360 * eio(p)
        n["face"] = "sly"
        n["front"] = True
        n["lighter"] = (n["x"] - 40, n["y"] - 10, n["rot"], 1.0)
        n["hands"] = [(n["x"] - 40, n["y"]), None]
        return n
    if t < T_NOFF0:
        n["x"], n["y"] = on_head
        n["front"] = True
        n["sx"], n["sy"] = squash(t, T_NJ1, 0.25, 0.2)
        fx, fy = fuse_tip(GX0 - 20, GY - GR - 130, -6, 1.0)
        p = eio(seg(t, T_NJ1 + 0.1, T_LIT - 0.05))
        lx, ly = lerp(n["x"] - 50, fx + 4, p), lerp(n["y"] + 10, fy + 26, p)
        n["rot"] = -18 * p
        n["lighter"] = (lx, ly, 0, 1.0)
        n["hands"] = [(lx, ly + 10), None]
        n["face"], n["look"] = ("sly", (-1, 0.6)) if t < T_LIT else ("laugh", (0, 0))
        return n
    if t < T_NOFF1:
        p = seg(t, T_NOFF0, T_NOFF1)
        n["x"] = lerp(on_head[0], x0, eio(p))
        n["y"] = lerp(on_head[1], NY, p) - 160 * math.sin(math.pi * p)
        n["rot"] = 360 * eio(p)
        n["front"] = True
        n["face"] = "laugh"
        return n
    first = PASSES[0][0]
    if t < first:
        n["sx"], n["sy"] = squash(t, T_NOFF1, 0.25, 0.18)
        n["face"], n["look"] = "sly", (-1, 0)
        if t > T_REAL:
            n["face"] = None
            n["ex"] = "joy"
            w = math.sin((t - T_REAL) * 18)
            n["hands"] = [(x0 - 60 + 20 * w, NY - 120), None]
        return n
    if t < T_JAM0 + 0.12:
        held = holder(t)
        catch_hand = (x0 - 85, NY - 20)
        if held == "N":
            n["face"] = "wow"
            n["look"] = (-0.4, -0.6)
            j = 5 * math.sin(t * 90)
            n["x"] = x0 + j
            hx, hy = catch_hand[0] + j, catch_hand[1] + 6 * math.sin(t * 70)
            n["hold"] = (hx, hy)
            n["hands"] = [(hx, hy), None]
        else:
            n["face"], n["look"] = "wow", (-1, -0.3)
            n["hands"] = [(x0 - 70, NY - 40), None]
        for ps, d, fr in PASSES:
            if fr == "G" and ps + d <= t < ps + d + 0.18:
                n["sx"], n["sy"] = squash(t, ps + d, 0.18, 0.12)
        return n
    hide = (790.0, GROUND - NR * 0.9 + 4)
    if t < T_DASH1:
        p = eio(seg(t, T_JAM0 + 0.12, T_DASH1))
        n["x"] = lerp(x0, hide[0], p)
        n["y"] = lerp(NY, hide[1], p) - hop(t, T_JAM0 + 0.12, T_DASH1, 50)
        n["face"] = "squeeze"
        return n
    if t < T_OUT0:
        n["x"], n["y"] = hide
        n["rot"] = -16
        n["sy"], n["sx"] = 0.9, 1.05
        n["ears"] = True
        if t < T_ZERO:
            n["face"] = "squeeze"
        elif t < T_ZERO + 0.35:
            n["face"] = "squeeze"
            sxq, syq = squash(t, T_ZERO, 0.3, 0.12)
            n["sx"], n["sy"] = 1.05 * sxq, 0.9 * syq
        else:
            n["face"], n["look"] = "peek", (-1, 0)
        return n
    nx_out = 830.0
    if t < T_OUT1:
        p = eio(seg(t, T_OUT0, T_OUT1))
        n["x"] = lerp(hide[0], nx_out, p)
        n["y"] = lerp(hide[1], NY, p) - 30 * abs(math.sin(math.pi * 3 * p))
        n["face"], n["look"] = "peek", (-1, 0)
        return n
    n["x"] = nx_out
    if t < T_NSEE:
        if t < T_LOOK2:
            n["face"], n["look"] = "peek", (-1, -0.6)
        elif t < T_SIGH:
            n["face"], n["look"] = "frown", (-1, 0)
        elif t < T_FLICK:
            n["face"] = "deflate"
            s = 1 - 0.1 * math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.4))
            n["sx"], n["sy"] = 1 + 0.05 * (1 - s), s
        else:
            n["face"], n["look"] = "frown", (-1, -0.4)
        return n
    if t < T_NFLAT0:
        n["face"], n["look"] = "wow", (-1, -0.4)
        n["sx"], n["sy"] = squash(t, T_NSEE, 0.12, -0.15)
        return n
    rx, ry, _ = pin_pos(t)
    lk = (cl((rx - n["x"]) / 300, -1, 1), cl((ry - n["y"]) / 300, -1, 1))
    if t < T_NFLAT1 + 0.15:
        p = eout(seg(t, T_NFLAT0, T_NFLAT0 + 0.08))
        q = eio(seg(t, T_NFLAT1, T_NFLAT1 + 0.15))
        sy = lerp(1, 0.32, p) * (1 - q) + q
        n["sy"], n["sx"] = sy, 1 + (1 - sy) * 0.7
        n["y"] = GROUND - NR * sy + 4
        n["face"] = "squeeze"
        return n
    if t < T_BOOM:
        n["face"], n["look"] = "wow", lk
        if PIN[2][0] - 0.05 <= t < PIN[2][0] + 0.3:
            n["y"] = NY - hop(t, PIN[2][0] - 0.05, PIN[2][0] + 0.3, 70)
        if t > PIN[5][0]:
            n["face"], n["look"] = "peek", (-0.3, -1)
        return n
    if t < T_HI0:
        n["face"], n["look"] = "awe", (-0.4, -1)
        n["sx"], n["sy"] = squash(t, T_BOOM, 0.3, -0.12)
        return n
    hi_x = 650.0
    if t < T_STICK1 + 0.15:
        p = eio(seg(t, T_HI0, T_HI5))
        n["x"] = lerp(nx_out, hi_x, p)
        n["y"] = NY - hop(t, T_HI0, T_HI5, 110)
        n["face"] = None
        n["ex"] = "joy"
        hh = (lerp(n["x"] - 80, hi_x - 108, p), lerp(NY - 20, NY - 150, p))
        if t > T_HI5 + 0.25:
            q = eio(seg(t, T_HI5 + 0.25, T_HI5 + 0.5))
            hh = (lerp(hi_x - 108, hi_x - 70, q), lerp(NY - 150, NY - 20, q))
            n["y"] = NY - 16 * abs(math.sin((t - T_HI5) * 13))
        n["hands"] = [hh if t < T_HI5 + 0.5 else None, None]
        if t > T_STICK1 - 0.3:
            n["ex"], n["face"], n["look"] = "happy", "wow", (-1, -0.8)
        return n
    n["x"] = hi_x
    if t < T_NLAUGH1:
        n["face"] = "laugh"
        n["y"] = NY - 12 * abs(math.sin((t - T_STICK1) * 14))
        n["rot"] = 8 * math.sin((t - T_STICK1) * 14)
        n["hands"] = [None, (n["x"] + 40, n["y"] + 70)]
        return n
    n["face"] = "wink" if t > T_WINK else "laugh"
    n["sx"], n["sy"] = squash(t, T_WINK, 0.25, 0.12)
    n["look"] = (0, 0)
    return n


# ---------------------------------------------------------------- rocket logic
def pin_pos(t):
    if t <= PIN[0][0]:
        return PIN[0][1][0], PIN[0][1][1], 90.0
    for (ta, a), (tb, b) in zip(PIN, PIN[1:]):
        if t <= tb:
            p = seg(t, ta, tb)
            x, y = lerp(a[0], b[0], p), lerp(a[1], b[1], p)
            ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) + 90
            return x, y, ang
    a = PIN[-1][1]
    return a[0], a[1], 0.0


def hand_rocket(hx, hy, rot=0.0):
    """rocket centre when held by the stick at hand (hx, hy)."""
    return rot_pt(hx, hy - 100, hx, hy, rot)


def rocket_state(t, g, n):
    """-> (x, y, rot, mode) mode: bottle / held / fly / pin / gone"""
    if t < T_TUG0:
        w = 5 * math.sin(t * 40) * seg(t, T_SLAP, T_SLAP + 0.1)
        return TX, RB_Y, w, "bottle"
    if t < T_SLIP:
        p = eio(seg(t, T_TUG0, T_SLIP))
        return TX, RB_Y - 46 * p, 6 * math.sin(t * 50), "bottle"
    if t < PASSES[0][0]:
        hx, hy = g["hold"]
        rot = g["rot"] * 0.5 if t < T_GUP1 else -4
        if t < T_GLAND:
            # pops out of the bottle into Grumpo's hand
            p = eout(seg(t, T_SLIP, T_SLIP + 0.12))
            cx, cy = hand_rocket(hx, hy)
            return lerp(TX, cx, p), lerp(RB_Y - 46, cy, p), lerp(0, -30, p), "held"
        if T_REAL < t:
            rot = 6 * math.sin(t * 60)
        x, y = hand_rocket(hx, hy, rot)
        return x, y, rot, "held"
    if t < T_JAM:
        h = holder(t)
        if h is None:
            for k, (ps, d, fr) in enumerate(PASSES):
                if ps <= t < ps + d:
                    p = seg(t, ps, ps + d)
                    if fr == "G":
                        a = (GX0 - 20, GY - GR - 130) if k == 0 else hand_rocket(GX0 + 95, GY - 30)
                        b = hand_rocket(NX0 - 85, NY - 20)
                    else:
                        a = hand_rocket(NX0 - 85, NY - 20)
                        b = hand_rocket(GX0 + 95, GY - 30)
                    x = lerp(a[0], b[0], p)
                    y = lerp(a[1], b[1], p) - (110 - 6 * k) * math.sin(math.pi * p)
                    rot = (360 if fr == "G" else -360) * p
                    return x, y, rot, "fly"
        src = g if h == "G" or t >= T_JAM0 else n
        if src.get("hold") is None:
            src = g
        hx, hy = src["hold"]
        x, y = hand_rocket(hx, hy, 8 * math.sin(t * 60))
        return x, y, 8 * math.sin(t * 60), "held"
    if t < T_FIRE:
        ang = bottle_tilt(t)
        x, y = rot_pt(TX, RB_Y, PIV[0], PIV[1], ang)
        w = 0.0
        if T_FLICK <= t < T_TIP0:
            w = 10 * math.sin((t - T_FLICK) * 60)
        return x, y, ang + w, "bottle"
    if t < PIN[-1][0]:
        x, y, ang = pin_pos(t)
        return x, y, ang, "pin"
    return 0, 0, 0, "gone"


# ---------------------------------------------------------------- big burst
def big_burst(t):
    if t < T_BOOM:
        return ""
    bx, by = BURST
    p = seg(t, T_BOOM, T_BOOM + 0.8)
    fade = 1 - seg(t, T_BOOM + 2.0, T_BOOM + 3.6)
    if fade <= 0:
        return ""
    R = 270 * eout(p)
    fall = 70 * max(0, t - T_BOOM - 0.6) ** 2
    o = [f'<circle cx="{bx}" cy="{by}" r="{R*1.6+40:.1f}" fill="url(#burstglow)" opacity="{fade:.2f}"/>']
    n = 32
    for k in range(n):
        a = math.radians(k * 360 / n + 4)
        col = "#c08aff" if k % 2 == 0 else "#ffd23a"
        r1 = R * (1.0 if k % 2 == 0 else 0.8)
        x1, y1 = bx + r1 * math.cos(a), by + r1 * math.sin(a) + fall
        x0_, y0_ = bx + r1 * 0.45 * math.cos(a), by + r1 * 0.45 * math.sin(a) + fall * 0.4
        o.append(f'<line x1="{x0_:.1f}" y1="{y0_:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="7" stroke-linecap="round" opacity="{fade*0.9:.2f}"/>')
        tw = 0.6 + 0.4 * math.sin(t * 30 + k)
        o.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="{9*tw:.1f}" fill="#ffffff" opacity="{fade:.2f}"/>'
                 f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="{15*tw:.1f}" fill="{col}" opacity="{0.35*fade:.2f}"/>')
    # inner ring of sparkles
    for k in range(16):
        a = math.radians(k * 22.5 + t * 20)
        rr = R * 0.32
        o.append(f'<circle cx="{bx + rr*math.cos(a):.1f}" cy="{by + rr*math.sin(a) + fall*0.3:.1f}" r="5" fill="#ffe6ff" opacity="{fade:.2f}"/>')
    # sparkly heart in the middle
    hs = 2.6 * eout(seg(t, T_BOOM + 0.15, T_BOOM + 0.8))
    if hs > 0:
        o.append(heart(bx, by + 10 + fall * 0.3, hs, fade, "#ff6aa8", "#ffffff"))
    # falling glitter
    rnd = random.Random(77)
    for k in range(30):
        a = rnd.uniform(0, math.tau)
        d = R * rnd.uniform(0.3, 1.1)
        yy = by + d * math.sin(a) + fall * 1.3 + 40 * max(0, t - T_BOOM - 1.0)
        o.append(f'<circle cx="{bx + d*math.cos(a):.1f}" cy="{yy:.1f}" r="3" fill="#fff6c8" opacity="{fade*(0.5+0.5*math.sin(t*25+k)):.2f}"/>')
    return "".join(o)


def stick_pos(t):
    """spent stick falling back down after the burst."""
    if t < T_STICK0:
        return None
    if t < T_STICK1:
        p = seg(t, T_STICK0, T_STICK1)
        return lerp(500, 410, p), lerp(700, GY - GR - 20, ein(p) * 0.4 + p * 0.6), 900 * p
    p = seg(t, T_STICK1, T_STICK1 + 0.45)
    if p < 1:
        return lerp(410, 270, p), lerp(GY - GR - 20, GROUND - 8, p) - 150 * math.sin(math.pi * p), 900 + 600 * p
    return 270, GROUND - 8, 90


def stick_svg(x, y, r):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({r:.1f})"><rect x="-4" y="-60" width="8" height="120" rx="3" fill="#c89a5a" stroke="{OL}" stroke-width="3"/>'
            f'<rect x="-9" y="-70" width="18" height="16" rx="4" fill="#3a3a48" stroke="{OL}" stroke-width="3"/></g>')


# ---------------------------------------------------------------- drawing chars
def draw_grumpo_body(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    hs = [h for h in g["hands"] if h is not None]
    if g["ears"]:
        hs = [(x - 118 * g["sx"], y - 10), (x + 118 * g["sx"], y - 10)]
    o = [arms_only(x, y, GR, hs, INK, 12)]
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    if g["wet"] > 0.02:
        w = g["wet"]
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({GS*g["sx"]:.3f} {GS*g["sy"]:.3f})" opacity="{w:.2f}">'
                 '<path d="M-96 -70 q-8 40 2 70 M-70 -100 q-6 30 0 50 M92 -60 q6 40 -4 74" stroke="#cfefff" stroke-width="8" fill="none" stroke-linecap="round"/>'
                 '<path d="M-40 -118 q6 14 0 20 q-6 -6 0 -20z M30 -124 q6 14 0 20 q-6 -6 0 -20z M70 -96 q6 14 0 20 q-6 -6 0 -20z" fill="#9fdcff" stroke="#2a6a9a" stroke-width="3"/></g>')
        o.append(drops(x, y + GR * 0.75, t, 6, 80, w))
    return "".join(o), hs


def draw_nibbo_body(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    hs = [h for h in n["hands"] if h is not None]
    if n["ears"]:
        hs = [(x - 100 * n["sx"], y - 6), (x + 100 * n["sx"], y - 6)]
    o = [arms_only(x, y, NR, hs, NS, 9)]
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["leaf"]:
        o.append(f'<g transform="translate({x+10:.1f} {y-NR+6:.1f}) rotate(30) scale(0.5)">'
                 f'<path d="M0 60 C -70 40 -80 -40 0 -80 C 80 -40 70 40 0 60Z" fill="#3fae55" stroke="{OL}" stroke-width="9"/>'
                 '<path d="M0 56 V-70" stroke="#2a7a3a" stroke-width="6"/></g>')
    return "".join(o), hs


# ---------------------------------------------------------------- camera
CK = [(0.0, (560, 1435, 1.54)), (0.9, (548, 1430, 1.66)), (1.45, (560, 1430, 1.59)), (1.85, (660, 1420, 1.36)),
      (2.3, (450, 1430, 1.49)), (2.9, (440, 1440, 1.59)), (3.1, (520, 1430, 1.44)), (4.2, (520, 1435, 1.46)),
      (4.55, (420, 1445, 1.64)), (5.8, (450, 1440, 1.59)), (6.2, (500, 1410, 1.46)), (6.6, (450, 1370, 1.49)),
      (7.2, (360, 1340, 1.59)), (7.7, (360, 1340, 1.64)), (8.3, (380, 1370, 1.64)), (9.2, (450, 1390, 1.49)),
      (9.5, (540, 1400, 1.42)), (12.6, (540, 1400, 1.46)), (13.3, (520, 1410, 1.49)), (13.9, (700, 1410, 1.36)),
      (14.6, (720, 1400, 1.42)), (14.85, (700, 1360, 1.34)), (15.6, (650, 1390, 1.34)), (16.1, (590, 1415, 1.49)),
      (17.0, (600, 1410, 1.54)), (17.4, (620, 1400, 1.46)), (17.6, (580, 1390, 1.31)), (18.4, (560, 1350, 1.30)),
      (18.9, (540, 1250, 1.26)), (19.7, (530, 1230, 1.24)), (21.2, (530, 1250, 1.26)), (22.0, (500, 1340, 1.42)),
      (23.2, (510, 1370, 1.52)), (DUR, (515, 1375, 1.56))]


def shakes():
    return [(T_SLAP, 6, 0.2), (T_SLIP, 8, 0.25), (T_GLAND, 9, 0.3), (T_NPLANT, 8, 0.3), (T_POP, 10, 0.3), (T_CORK, 8, 0.25),
            (T_NJ1, 7, 0.25), (T_REAL, 5, 0.25), (T_JAM, 7, 0.2), (T_ZERO, 10, 0.5), (T_FIRE, 10, 0.4), (PIN[1][0], 6, 0.2),
            (PIN[2][0], 8, 0.25), (PIN[3][0], 9, 0.25), (T_BOOM, 16, 0.7), (T_HI5, 5, 0.2), (T_STICK1, 8, 0.3)]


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
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    L = [background(t)]
    L.append(shadow(g["x"], GROUND, 120, 1.0 if g["y"] > GY - 80 else 0.6))
    if not n.get("hidden") and not n.get("behind_leaves") and n["y"] > NY - 220:
        L.append(shadow(n["x"], GROUND, 100, 1.0))
    L.append(table_svg())
    L.append(matchbox_svg(440, TT - 2))
    # leaves layer behind Nibbo while he is inside the plant
    if n.get("hidden") or n.get("behind_leaves"):
        L.append(plant_svg(t, back=True))
    # props standing on the table (behind the characters)
    rx, ry, rr, mode = rocket_state(t, g, n)
    fl = fuse_len(t)
    if t < T_JAM or t >= T_FIRE:
        L.append(rocket_bottle(t))
    if mode == "bottle":
        L.append(rocket_svg(rx, ry, rr, fl, False, t, 0.0))
    if T_JAM <= t < T_FIRE:
        L.append(rocket_bottle(t))
    if t < T_NGRAB:
        L.append(cider_svg(600, TT - 64, 0, True))
    elif t >= T_NPUT and not n["cider"]:
        L.append(cider_svg(604, TT - 64, 0, False))
    if t < T_NLIGHTER:
        L.append(lighter_svg(642, TT - 22))
    gb, ghs = draw_grumpo_body(ctx, g, t)
    nb, nhs = ("", []) if n.get("hidden") else draw_nibbo_body(ctx, n, t)
    if n["front"]:
        L += [gb, nb]
    else:
        L += [nb, gb]
    # held / flying props
    if mode in ("held", "fly", "pin"):
        L.append(rocket_svg(rx, ry, rr, fl, False, t, 1.0 if mode == "pin" else 0.0))
    if n["cider"]:
        cx_, cy_, cr_, ck = n["cider"]
        L.append(cider_svg(cx_, cy_, cr_, ck))
    if n["lighter"]:
        lx, ly, lr, lf = n["lighter"]
        L.append(lighter_svg(lx, ly, lr, lf, t))
    if g["match"]:
        mm = g["match"]
        L.append(match_svg(mm[0], mm[1], mm[2], mm[3], mm[4] if len(mm) > 4 else 0.0, t, mm[5] if len(mm) > 5 else 0.0))
    # tossed match flying away
    if T_TOSS + 0.2 <= t < T_TOSS + 0.9:
        p = seg(t, T_TOSS + 0.2, T_TOSS + 0.9)
        L.append(match_svg(lerp(g["x"] + 100, g["x"] - 260, p), lerp(g["y"] - 90, GROUND - 10, p) - 200 * math.sin(math.pi * p), 720 * p, 0.0, 1.0, t))
    cp = cork_pos(t)
    if cp:
        L.append(cork_svg(*cp))
    L.append(hands_only(ghs, GFILL, 16))
    L.append(hands_only(nhs, NB, 13))
    # plant (front)
    L.append(plant_svg(t))
    if n.get("hidden"):
        # Nibbo's eyes blinking between the leaves
        bl = 1.0 if (t * 2.2) % 1 > 0.12 else 0.15
        L.append(f'<g transform="translate({PX-6:.1f} {1450:.1f})"><ellipse cx="-16" cy="0" rx="9" ry="{12*bl:.1f}" fill="#2a1a10"/><ellipse cx="16" cy="0" rx="9" ry="{12*bl:.1f}" fill="#2a1a10"/>'
                 '<circle cx="-13" cy="-4" r="3" fill="#fff"/><circle cx="19" cy="-4" r="3" fill="#fff"/></g>')
        L.append(stars_ring(PX, 1380, t, 60))

    FX = []
    # fuse sparks
    if T_LIT <= t < T_DUD and mode != "pin":
        fx, fy = fuse_tip(rx, ry, rr, fl)
        FX.append(sparks(fx, fy, t, 8, 36, 3, 1.0 + 0.25 * seg(t, T_LIT, T_ZERO)))
    if T_LIT <= t < T_LIT + 0.5:
        fx, fy = fuse_tip(rx, ry, rr, fl)
        FX.append(glint(fx, fy, seg(t, T_LIT, T_LIT + 0.5), 1.2))
    if T_DUD <= t < T_DUD + 1.0:
        bx_, by_ = rot_pt(rx - 16, ry + 42, rx, ry, rr)
        FX.append(puff(bx_, by_, seg(t, T_DUD, T_DUD + 1.0), 0.8))
        q = seg(t, T_DUD, T_DUD + 0.7)
        if 0 < q < 1:
            FX.append(f'<circle cx="{bx_ - 10*q:.1f}" cy="{by_ + 140*q*q:.1f}" r="4" fill="#ffd23a" opacity="{1-q:.2f}"/>')
    # pinball exhaust trail
    if mode == "pin":
        for k in range(1, 16):
            tt = t - k * 0.018
            if tt < T_FIRE:
                break
            px_, py_, pa = pin_pos(tt)
            ex_, ey_ = rot_pt(px_, py_ + 60, px_, py_, pa)
            FX.append(f'<circle cx="{ex_:.1f}" cy="{ey_:.1f}" r="{12 - 0.6*k:.1f}" fill="{"#fff27a" if k % 2 else "#ff9a3a"}" opacity="{1 - k/16:.2f}"/>')
        for (tp, pt) in PIN[1:4]:
            q = seg(t, tp, tp + 0.3)
            FX.append(impact(pt[0], pt[1], q, "#fff6a8"))
    # big ignition flash on the table
    FX.append(impact(PIN[0][1][0] - 40, PIN[0][1][1] + 30, seg(t, T_FIRE, T_FIRE + 0.3), "#ffe08a"))
    FX.append(leaf_burst(PX, 1420, seg(t, T_NPLANT, T_NPLANT + 0.9), 5))
    FX.append(leaf_burst(PIN[1][1][0] - 20, PIN[1][1][1], seg(t, PIN[1][0], PIN[1][0] + 0.9), 9))
    # rocket ascent trail into the sky
    if PIN[-2][0] <= t < T_BOOM:
        top = pin_pos(min(t, PIN[-1][0]))[1] if t < PIN[-1][0] else 380
        fade = 1 - seg(t, PIN[-1][0], T_BOOM)
        FX.append(f'<line x1="520" y1="{max(top, 380)+60:.0f}" x2="520" y2="1270" stroke="#ffd27a" stroke-width="6" stroke-dasharray="4 14" opacity="{0.7*fade:.2f}"/>')
    FX.append(big_burst(t))
    # glare + slap
    FX.append(bolt(g["x"] + 80, g["y"] - 20, n["x"] - 70, n["y"] - 20, seg(t, T_BOLT0, T_BOLT1), t))
    FX.append(impact(TX, RB_Y + 10, seg(t, T_SLAP, T_SLAP + 0.25)))
    FX.append(sweat(n["x"] - 60, n["y"] - 90, seg(t, T_SLIP - 0.3, T_SLIP + 0.2)))
    if T_SLIP <= t < T_NPLANT:
        FX.append(speed_lines(n["x"] - 60, n["y"], 200, 0.8))
    FX.append(impact(g["x"] - 40, GROUND - 10, seg(t, T_GLAND, T_GLAND + 0.25), "#ffffff"))
    FX.append(symbol(n["x"] - 10, n["y"] - NR - 80, "!", seg(t, T_NPOP + 0.25, T_NPOP + 0.65)))
    FX.append(glint(445, TT - 30, seg(t, T_STRIKE - 0.05, T_STRIKE + 0.3), 0.9))
    # cider spray
    if T_POP <= t < T_SPRAY1 + 0.1 and n["cider"]:
        cx_, cy_, cr_, _ = n["cider"]
        mx, my = cider_mouth(cx_, cy_, cr_)
        fx_, fy_ = g["x"] + 40, g["y"] - 10
        q = seg(t, T_POP, T_POP + 0.12)
        st = 1 - seg(t, T_SPRAY1 - 0.3, T_SPRAY1 + 0.1)
        ex_, ey_ = lerp(mx, fx_, q), lerp(my, fy_, q)
        w = 22 * st + 4
        FX.append(f'<path d="M{mx:.1f} {my:.1f} Q {(mx+ex_)/2:.1f} {(my+ey_)/2 - 20 + 10*math.sin(t*40):.1f} {ex_:.1f} {ey_:.1f}" fill="none" stroke="#2a6a9a" stroke-width="{w+8:.1f}" stroke-linecap="round" opacity="0.8"/>'
                  f'<path d="M{mx:.1f} {my:.1f} Q {(mx+ex_)/2:.1f} {(my+ey_)/2 - 20 + 10*math.sin(t*40):.1f} {ex_:.1f} {ey_:.1f}" fill="none" stroke="#e8f8ff" stroke-width="{w:.1f}" stroke-linecap="round"/>')
        rnd = random.Random(int(t * 60))
        for k in range(10):
            a = rnd.uniform(-math.pi, math.pi)
            d = rnd.uniform(20, 120)
            FX.append(f'<circle cx="{ex_ + d*math.cos(a):.1f}" cy="{ey_ + d*math.sin(a)*0.7:.1f}" r="{rnd.uniform(5,11):.1f}" fill="#cfefff" stroke="#2a6a9a" stroke-width="2" opacity="{0.9*st:.2f}"/>')
        FX.append(impact(mx, my, seg(t, T_POP, T_POP + 0.25), "#ffffff"))
    FX.append(impact(g["x"] + 30, g["y"] - 70, seg(t, T_CORK, T_CORK + 0.25), "#ffffff"))
    if T_SPIT <= t < T_SPIT + 0.5:
        p = seg(t, T_SPIT, T_SPIT + 0.5)
        mx, my = g["x"] + 10, g["y"] + 60
        for k in range(7):
            a = math.radians(-60 + k * 12)
            d = 30 + 170 * eout(p)
            FX.append(f'<circle cx="{mx + d*math.cos(a):.1f}" cy="{my + d*math.sin(a) + 120*p*p:.1f}" r="{9 - 4*p:.1f}" fill="#9fdcff" stroke="#2a6a9a" stroke-width="2" opacity="{1-p:.2f}"/>')
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 90, "?", seg(t, T_DROOP0 + 0.1, T_DROOP1 + 0.2), "#4a8aff"))
    FX.append(glint(642, TT - 50, seg(t, T_CLICK - 0.1, T_CLICK + 0.3), 0.8))
    FX.append(impact(n["x"], n["y"] + NR - 10, seg(t, T_NJ1, T_NJ1 + 0.25), "#ffffff"))
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 230, "!", seg(t, T_REAL, T_REAL + 0.7)))
    FX.append(sweat(g["x"] - 80, g["y"] - 80, seg(t, T_REAL + 0.1, T_REAL + 0.7)))
    FX.append(sweat(g["x"] + 90, g["y"] - 90, seg(t, T_REAL + 0.4, T_REAL + 1.0), 0.8))
    # hot potato: sweat + catch marks
    for k, (ps, d, fr) in enumerate(PASSES):
        catch = ps + d
        if fr == "G":
            FX.append(symbol(NX0, NY - NR - 70, "!", seg(t, catch, catch + 0.3)))
            FX.append(sweat(NX0 + 60, NY - 80, seg(t, catch, catch + 0.4), 0.7))
        else:
            FX.append(symbol(GX0, GY - GR - 70, "!", seg(t, catch, catch + 0.3)))
            FX.append(sweat(GX0 - 80, GY - 90, seg(t, catch, catch + 0.4), 0.8))
        if ps <= t < ps + d:
            FX.append(speed_lines(rx, ry, 0 if fr == "G" else 180, 0.6))
    FX.append(impact(TX, RB_Y + 60, seg(t, T_JAM, T_JAM + 0.25), "#ffffff"))
    if T_DASH0 <= t < T_DASH1:
        FX.append(speed_lines(g["x"] - 90, g["y"], 0, 0.9))
    FX.append(symbol(TX, RB_Y - 130, "?", seg(t, T_DUD + 0.15, T_DUD + 0.85), "#4a8aff"))
    FX.append(impact(TX - 26, RB_Y - 10, seg(t, T_FLICK, T_FLICK + 0.2), "#ffffff"))
    FX.append(symbol(n["x"], n["y"] - NR - 80, "!", seg(t, T_NSEE, T_NSEE + 0.4)))
    FX.append(impact(532, GY - 152, seg(t, T_HI5, T_HI5 + 0.3), "#fff6a8"))
    if T_HI5 - 0.1 <= t < T_HI5 + 0.5:
        FX.append(hands_only(ghs, GFILL, 16) + hands_only(nhs, NB, 13))
    if T_HI5 <= t < T_HI5 + 0.8:
        for k in range(3):
            FX.append(star_twinkle(470 + k * 55, GY - 200 - (k % 2) * 30, seg(t, T_HI5 + k * 0.08, T_HI5 + k * 0.08 + 0.6)))
    sp = stick_pos(t)
    if sp:
        FX.append(stick_svg(*sp))
    FX.append(impact(410, GY - GR - 10, seg(t, T_STICK1, T_STICK1 + 0.25), "#ffffff"))
    if g["stars"]:
        FX.append(stars_ring(g["x"], g["y"] - GR - 20, t, 80))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    flash = ""
    if T_BOOM <= t < T_BOOM + 0.5:
        flash = f'<rect width="{W}" height="{H}" fill="#fff0ff" opacity="{0.55*(1-seg(t, T_BOOM, T_BOOM+0.5)):.2f}"/>'
    tint = ""
    if T_BOOM <= t < T_BOOM + 3.2:
        q = 1 - seg(t, T_BOOM + 0.3, T_BOOM + 3.2)
        tint = f'<rect width="{W}" height="{H}" fill="#c08aff" opacity="{0.12*q:.2f}"/>'
    if T_FIRE <= t < T_FIRE + 0.25:
        flash += f'<rect width="{W}" height="{H}" fill="#fff2c0" opacity="{0.35*(1-seg(t, T_FIRE, T_FIRE+0.25)):.2f}"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'{tint}<rect width="{W}" height="{H}" fill="url(#vig)"/>{flash}</svg>')
    return overlay(svg, hook_title(t + 0.12, "10 seconds to 2027,", "1 FIREWORK LEFT!"), counter_layer(t))


def counter_layer(t):
    if t >= T_BOOM - 0.2:
        op = 1 - seg(t, T_BOOM - 0.2, T_BOOM)
        if op <= 0:
            return ""
    else:
        op = 1.0
    if t < T_ZERO:
        k = 0
        for i, tk in enumerate(TICKS):
            if t >= tk:
                k = i
        c = counter(t, 10 - k, "MIDNIGHT IN", bump_t=TICKS[k] if k > 0 else None)
    else:
        c = counter(t, "2027!", "HAPPY", bump_t=T_ZERO)
    return f'<g opacity="{op:.2f}">{c}</g>'


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.6, 1.1); sfx(0.03, "whoosh", 0.5, 1.5)
    sfx(T_SLAP, "slap", 1.0, 1.0); sfx(T_SLAP + 0.02, "slap", 0.8, 1.3)
    sfx(T_BOLT0, "zap", 0.8, 1.0); sfx(T_BOLT0 + 0.1, "grumble", 0.5, 1.0)
    for k, tk in enumerate(TICKS[1:]):
        sfx(tk, "tick", 0.55 + 0.03 * k, 1.0 + 0.02 * k)
    # tug + slip
    sfx(T_TUG0, "strain", 0.7, 0.9); sfx(T_TUG0 + 0.05, "strain", 0.6, 1.6); sfx(T_TUG0 + 0.1, "squeak", 0.5, 1.2)
    sfx(T_SLIP, "cork_pop", 0.7, 0.8); sfx(T_SLIP, "sproing", 0.8, 1.0); sfx(T_SLIP + 0.03, "yelp", 0.7, 1.6)
    sfx(T_SLIP + 0.05, "fall_whistle", 0.5, 1.4)
    sfx(T_GLAND, "thud", 0.9, 0.9); sfx(T_GLAND + 0.02, "squish", 0.5, 0.8)
    sfx(T_NPLANT, "crash_bush", 1.0, 1.0); sfx(T_NPLANT + 0.05, "rustle", 0.8, 1.0); sfx(T_NPLANT + 0.4, "rustle", 0.4, 1.3)
    sfx(T_GUP0 + 0.1, "grumble", 0.5, 1.2)
    sfx(T_MTAKE, "click", 0.5, 1.2)
    sfx(T_STRIKE, "match_strike", 1.0, 1.0)
    sfx(T_NPOP, "rustle", 0.6, 1.4); sfx(T_NPOP + 0.02, "pop", 0.6, 1.2); sfx(T_NPOP + 0.3, "blip", 0.5, 1.3)
    sfx(T_APP0, "suspense", 0.45, 1.1)
    sfx(T_NHOP0, "hop", 0.6, 1.3); sfx(T_NHOP1, "plop", 0.6, 1.4)
    sfx(T_NGRAB, "tink", 0.6, 1.0)
    sfx(T_SHAKE0, "shaker", 0.9, 1.1); sfx(T_SHAKE0 + 0.3, "fizz", 0.5, 1.2)
    sfx(T_POP, "cork_pop", 1.2, 1.0); sfx(T_POP + 0.02, "spray", 1.0, 1.0); sfx(T_POP + 0.05, "fizz", 0.6, 1.0)
    sfx(T_CORK, "bonk", 1.0, 1.1); sfx(T_TSS, "snuff", 0.8, 1.2); sfx(T_CORK + 0.08, "splash_small", 0.7, 1.0)
    sfx(T_CORK + 0.6, "tink", 0.4, 1.5); sfx(T_CORK + 0.85, "tink", 0.3, 1.8)
    sfx(T_POP + 0.45, "laugh", 0.8, 1.6)
    sfx(T_SPIT, "spit", 0.9, 1.0); sfx(T_SPIT + 0.1, "splash_small", 0.5, 1.4)
    sfx(T_DROOP0, "slide_down", 0.6, 1.3); sfx(T_DROOP0 + 0.4, "drip", 0.6, 1.0)
    sfx(T_TOSS, "whoosh", 0.5, 1.4); sfx(T_TOSS + 0.1, "grumble", 0.6, 0.9)
    sfx(T_NLIGHTER, "tink", 0.5, 1.3)
    sfx(T_CLICK, "lighter", 1.0, 1.0)
    sfx(T_RAISE0, "whoosh", 0.5, 1.2); sfx(T_RAISE0 + 0.05, "grumble", 0.5, 1.0)
    sfx(T_NJ0, "hop", 0.7, 1.2); sfx(T_NJ0 + 0.05, "whoosh", 0.4, 1.5)
    sfx(T_NJ1, "squish", 0.8, 1.0); sfx(T_NJ1 + 0.03, "grumble", 0.5, 1.2)
    sfx(T_LIT - 0.1, "strain", 0.4, 1.8)
    sfx(T_LIT, "fwoosh", 0.7, 1.4); sfx(T_LIT + 0.03, "fuse", 0.55, 1.0)
    # continuous fuse hiss (gets louder)
    k = 0
    tt = T_LIT + 1.4
    while tt < T_ZERO:
        sfx(tt, "fuse", 0.45 + 0.04 * k, 1.0 + 0.02 * k)
        tt += 1.4
        k += 1
    sfx(T_NOFF0, "hop", 0.6, 1.4); sfx(T_NOFF0 + 0.1, "laugh", 0.6, 1.5); sfx(T_NOFF1, "plop", 0.5, 1.4)
    sfx(T_NOFF1 + 0.1, "ahh", 0.4, 1.0)
    sfx(T_REAL, "gasp", 0.9, 0.85); sfx(T_REAL + 0.05, "alert", 0.4, 1.2)
    for k, (ps, d, fr) in enumerate(PASSES):
        sfx(ps, "whoosh", 0.7, 1.0 + 0.08 * k)
        sfx(ps + d, "yelp" if fr == "N" else "gasp", 0.6, (0.9 if fr == "N" else 1.6) + 0.04 * k)
        sfx(ps + d, "tap", 0.5, 1.0 + 0.05 * k)
    sfx(T_JAM0, "whoosh", 0.6, 1.1)
    sfx(T_JAM, "thunk", 1.0, 1.0); sfx(T_JAM + 0.02, "clank", 0.5, 1.3)
    sfx(T_DASH0, "zoom", 0.7, 1.0); sfx(T_DASH0 + 0.05, "whoosh", 0.6, 1.3)
    sfx(T_DASH1, "rustle", 0.6, 1.2); sfx(T_DASH1 + 0.02, "plop", 0.5, 1.0)
    sfx(T_ZERO - 0.4, "suspense", 0.5, 1.4)
    sfx(T_ZERO, "clock_dong", 1.1, 1.0); sfx(T_ZERO + 0.8, "clock_dong", 0.6, 1.0)
    for c in CITY_FW:
        sfx(c[0] + 0.45, "fw_far", 0.45, 0.8 + 0.4 * ((c[1] + 200) / 1460))
    sfx(T_DUD, "dud", 1.0, 1.0)
    sfx(T_DUD + 0.5, "blip_down", 0.5, 0.8)
    sfx(T_OUT0, "hop", 0.4, 1.0); sfx(T_OUT0 + 0.17, "hop", 0.4, 1.2); sfx(T_OUT0 + 0.34, "hop", 0.4, 1.0)
    sfx(T_SIGH, "deflate", 0.7, 0.8); sfx(T_SIGH + 0.04, "deflate", 0.55, 1.5)
    sfx(T_FLICK - 0.1, "grumble", 0.6, 1.0)
    sfx(T_FLICK, "flick", 1.0, 0.9); sfx(T_FLICK + 0.01, "tink", 0.8, 1.0)
    sfx(T_TIP0 + 0.1, "clack", 0.7, 1.0); sfx(T_TIP1, "clatter", 0.5, 1.2)
    sfx(T_NSEE, "gasp", 0.7, 1.7)
    sfx(T_FIRE - 0.08, "fuse", 0.5, 1.3)
    sfx(T_FIRE, "fwoosh", 1.0, 1.0); sfx(T_FIRE, "launch", 0.8, 1.0); sfx(T_FIRE + 0.05, "rocket_zip", 0.9, 1.0)
    sfx(T_NFLAT0, "squish", 0.7, 1.2)
    sfx(PIN[1][0], "crash_bush", 0.8, 1.2); sfx(PIN[1][0] + 0.02, "rocket_zip", 0.7, 1.15)
    sfx(PIN[2][0], "clank", 0.8, 1.0); sfx(PIN[2][0] + 0.02, "rocket_zip", 0.7, 1.3); sfx(PIN[2][0] + 0.03, "yelp", 0.5, 1.7)
    sfx(T_GFLAT0, "squish", 0.8, 0.8)
    sfx(PIN[3][0], "clank", 0.9, 0.8); sfx(PIN[3][0] + 0.02, "rocket_zip", 0.7, 1.1)
    sfx(PIN[4][0], "launch", 0.9, 1.1)
    sfx(PIN[5][0], "launch", 0.5, 1.6)
    sfx(T_BOOM, "fw_boom", 1.3, 1.0); sfx(T_BOOM + 0.02, "fw_boom", 0.7, 0.7)
    sfx(T_BOOM + 0.3, "shine", 0.6, 1.0)
    sfx(T_BOOM + 0.25, "ahh", 0.6, 0.85); sfx(T_BOOM + 0.28, "ahh", 0.5, 1.5)
    sfx(T_HI0, "hop", 0.6, 1.0); sfx(T_HI0 + 0.02, "hop", 0.5, 1.4)
    sfx(T_HI5, "slap", 1.0, 1.1); sfx(T_HI5 + 0.05, "cheer", 0.8, 1.2); sfx(T_HI5 + 0.1, "laugh", 0.6, 1.5); sfx(T_HI5 + 0.12, "laugh", 0.5, 0.9)
    sfx(T_STICK0 + 0.1, "fall_whistle", 0.6, 1.3)
    sfx(T_STICK1, "bonk", 1.1, 0.9); sfx(T_STICK1 + 0.02, "tink", 0.6, 0.8)
    sfx(T_STICK1 + 0.45, "clatter", 0.5, 1.3)
    sfx(T_STICK1 + 0.1, "tweet", 0.5, 1.2)
    sfx(T_NLAUGH0, "laugh", 0.9, 1.6)
    sfx(T_STICK1 + 0.5, "grumble", 0.8, 0.9)
    sfx(T_WINK, "ding", 0.6, 1.5)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
