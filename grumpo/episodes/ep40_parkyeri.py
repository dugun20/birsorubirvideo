"""Grumpo & Nibbo — Episode 40: The LAST Parking Spot (city street, 60 fps).

Side view of a sunny shopping street. Back row along the curb: two parked sedans with ONE empty spot between them
(a parking sign with a car icon stands over it, an innocent little puddle sits in the middle of the spot).
Front lane: Grumpo's violet convertible arrives from the left, Nibbo's orange convertible from the right.
'1 thing, 2 people'. Structure K (guard + sneak: Grumpo guards the spot on foot, Nibbo fakes leaving and sneaks
back in). Ending: the prize is worthless (the puddle is a deep pothole that swallows Grumpo's car).
  0. Both screech to a stop at the spot, glare (spark between them), rev, lunge in at the same time: nose-to-nose CRASH,
     both bounce back dizzy.
  1. Grumpo jumps out of his car and stands in the spot, arms spread (a tiny crack + ripple when he lands).
     Nibbo honks — Grumpo shakes his head. Nibbo creeps in anyway (parking sensor beeps faster and faster);
     Grumpo grabs the front bumper and lifts the car's nose: wheels spin in the air. He drops it, it rolls back out.
  2. Nibbo sighs, waves bye and reverses away. Grumpo cheers, runs back and hops into his car, revs…
     Nibbo's car drifts back in from the right and slides into the spot first. Grumpo brakes. Nibbo chills.
  3. Grumpo hops out, lifts Nibbo's WHOLE car over his head, waddles over and sets it on top of the parked sedan
     (car alarm). Dusts his hands, hops back in and parks, smug, hands behind his head…
  4. Cracks, the puddle opens: the car sinks with glugs; only Grumpo's eyes stay above the water.
     Nibbo, up on the sedan roof, laughs and honks twice, then winks. A last bubble.
Hook: "Who gets the" / "PARKING SPOT?". No counter.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud, sun, sky
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 21.8
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

BR = 1470.0                 # back (parking) row ground line
FR = 1650.0                 # front lane ground line
SPOT = 540.0                # spot centre
PL_X, PR_X = 125.0, 955.0   # parked sedans
PUD = (470.0, BR + 4)       # puddle
ROOF = 226.0                # sedan roof height (local)
SEAT = (-40.0, -196.0)      # occupant centre (local, car facing right)
GCAR = ("#5a3aa8", "#3f2580", "#7c5fd0")
NCAR = ("#ff9f1c", "#d9740a", "#ffc25a")
PLC = ("#4cb8a8", "#2f8a7e", "#7fd6c9")
PRC = ("#7fa6c9", "#56809f", "#a9c6e0")
GSTAND = (565.0, BR - GR)
GLIFT_X0 = 540.0
GLG = 1592.0                # grumpo's ground while lifting (front of the spot)

# ---------------------------------------------------------------- times
T_ARR = 0.85
T_GLINT = 0.95
T_LOOK = 1.0
T_GLARE = 1.35
T_REV0, T_REV1 = 1.95, 2.4
T_CRASH = 2.75
T_BACK1 = 3.25
T_DIZ1 = 3.6
T_GJ0, T_GJ1 = 3.85, 4.35
T_SPREAD = 4.45
T_HONK1, T_HONK2 = 4.75, 5.0
T_NOPE0, T_NOPE1 = 5.15, 5.75
T_CREEP0, T_CREEP1 = 5.85, 7.0
T_GRAB = 7.2
T_LF0, T_LF1 = 7.3, 7.65
T_DROPF = 8.45
T_ROLL1 = 8.85
T_NSAD = 8.95
T_WAVE0, T_WAVE1 = 9.15, 9.65
T_NLV0, T_NLV1 = 9.6, 10.15
T_CHEER0, T_CHEER1 = 9.85, 10.4
T_GRUN0, T_GRUN1 = 10.45, 10.95
T_GREV = 11.0
T_GDR0, T_GBRAKE = 11.2, 11.62
GCAR_STOP = (255.0, 1624.0)
T_NIN0, T_NIN1 = 11.25, 11.68
T_GSHOCK = 11.8
T_NCHILL = 11.9
T_GANGRY = 12.25
T_GOUT0, T_GOUT1 = 12.5, 12.95
T_CROUCH0, T_CROUCH1 = 12.95, 13.2
T_LIFT0, T_LIFT1 = 13.2, 14.0
T_WALK0, T_WALK1 = 14.1, 15.0
T_PLACE0, T_PLACE1 = 15.0, 15.35
T_ALARM0, T_ALARM1 = 15.4, 16.6
T_CLAP0, T_CLAP1 = 15.5, 15.95
T_GBK0, T_GBK1 = 16.0, 16.5
T_PARK0, T_PARK1 = 16.6, 17.6
T_CHILL = 17.75
T_CRACK = 18.45
T_DROP = 18.7
T_SINK0, T_SINK1 = 18.9, 20.0
T_NLAUGH = 19.85
T_NH1, T_NH2 = 20.4, 20.62
T_WINK = 21.0
T_BUB = 21.25

LIFT_GY = 1338.0            # nibbo car ground while held overhead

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


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.65" stop-color="#1a1028" stop-opacity="0"/><stop offset="1" stop-color="#1a1028" stop-opacity="0.28"/></radialGradient>'
    '<linearGradient id="asph" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6d6a7a"/><stop offset="1" stop-color="#5a5768"/></linearGradient>'
    '<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8f7ff"/><stop offset="1" stop-color="#8fcdf0"/></linearGradient>'
    '<linearGradient id="pudg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fd6ff"/><stop offset="1" stop-color="#3f8fd0"/></linearGradient>'
    '<pattern id="brick" width="60" height="30" patternUnits="userSpaceOnUse"><rect width="60" height="30" fill="#d9785a"/>'
    '<path d="M0 0 H60 M0 15 H60 M30 0 V15 M0 15 V30 M60 15 V30" stroke="#b85a40" stroke-width="3"/></pattern>'
    '<pattern id="pave" width="90" height="70" patternUnits="userSpaceOnUse"><rect width="90" height="70" fill="#d9d3c8"/>'
    '<path d="M0 0 H90 M0 0 V70" stroke="#bdb5a8" stroke-width="4"/></pattern>'
)


# ---------------------------------------------------------------- faces (custom)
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
    elif kind == "laugh":
        o.append(cover + f'<path d="M-58 24 q18 -22 38 0 M20 24 q18 -22 38 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -30 Q -44 -20 -16 -12 M72 -30 Q 44 -20 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-40 52 Q 0 52 40 52 Q 34 104 0 104 Q -34 104 -40 52Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-22 88 q22 -14 44 0 q-6 14 -22 14 q-16 0 -22 -14z" fill="#ff7a8a"/>')
    elif kind == "bliss":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -26 Q -44 -18 -18 -14 M70 -26 Q 44 -18 18 -14" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-30 64 q30 24 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "dizzy":
        o.append(cover)
        for cx in (-38, 38):
            sp = t * 400
            o.append(f'<g transform="translate({cx} 16) rotate({sp:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a7 7 0 1 1 -14 0 a11 11 0 1 1 22 0 a15 15 0 1 1 -30 0" fill="none" stroke="{ink}" stroke-width="5" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-30 74 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "glum":
        o.append(f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-34+lx*8:.1f}" cy="{22+ly*6:.1f}" r="10" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{22+ly*6:.1f}" r="10" fill="{ink}"/>'
                 f'<path d="M-60 14 h44 v-22 h-44z M16 14 h44 v-22 h-44z" fill="{base}"/>'
                 f'<path d="M-58 12 h40 M18 12 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-70 -14 Q -44 -28 -16 -24 M70 -14 Q 44 -28 16 -24" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 80 q30 -16 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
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
    elif kind == "sad":
        o.append(eyes + cheeks + f'<path d="M-24 -14 l12 -5 M24 -14 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-8 17 q8 -7 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M-20 4 q4 8 0 12 q-4 -4 0 -12z" fill="#bfefff" stroke="#3a6a8a" stroke-width="1.5"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "wink":
        o.append(cheeks + f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 9 q10 11 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(cheeks + closed + f'<path d="M-12 8 q12 20 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 '<path d="M-6 15 q6 -5 12 0 q-2 5 -6 5 q-4 0 -6 -5z" fill="#ff7a8a"/>')
    elif kind == "chill":
        o.append(cheeks + closed + f'<path d="M-10 10 q10 10 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def dust(x, y, p, s=1.0, col="#e8e4dc", st="#a8a196"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(20 + 24*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def puff(x, y, p, s=1.0):
    """exhaust puff drifting back."""
    if p <= 0 or p >= 1:
        return ""
    r = (14 + 30 * p) * s
    return f'<circle cx="{x:.1f}" cy="{y - 30*p:.1f}" r="{r:.1f}" fill="#efecf2" stroke="#b5b0c0" stroke-width="4" opacity="{(1-p)*0.95:.2f}"/>'


def stars_ring(x, y, t, r=70):
    o = []
    for k in range(3):
        a = t * 6 + k * 2.1
        o.append(star_twinkle(x + r * math.cos(a), y + 16 * math.sin(a), 0.5))
    return "".join(o)


def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def honk_lines(x, y, p, d=1):
    """three curved 'sound' arcs in front of a car nose (d = direction)."""
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(3):
        r = 30 + 26 * k + 30 * p
        a = 1 - p
        o.append(f'<path d="M{x + d*r*0.5:.1f} {y - r*0.8:.1f} Q {x + d*r*1.05:.1f} {y:.1f} {x + d*r*0.5:.1f} {y + r*0.8:.1f}" fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{a:.2f}"/>'
                 f'<path d="M{x + d*r*0.5:.1f} {y - r*0.8:.1f} Q {x + d*r*1.05:.1f} {y:.1f} {x + d*r*0.5:.1f} {y + r*0.8:.1f}" fill="none" stroke="{OL}" stroke-width="3" stroke-linecap="round" opacity="{a*0.6:.2f}"/>')
    return "".join(o)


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


def bubble(x, y, r, op=1.0):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#d8f2ff" fill-opacity="0.5" stroke="#2a6fae" stroke-width="3.5" opacity="{op:.2f}"/>'
            f'<circle cx="{x - r*0.35:.1f}" cy="{y - r*0.35:.1f}" r="{r*0.25:.1f}" fill="#ffffff" opacity="{op:.2f}"/>')


# ---------------------------------------------------------------- the car
def car_xf(x, gy, d, rot, piv, sc, sy):
    return f'translate({x:.1f} {gy:.1f}) scale({d*sc:.3f} {sc*sy:.3f}) rotate({rot:.2f} {piv[0]:.1f} {piv[1]:.1f})'


def car_pt(px, py, x, gy, d, rot, piv, sc, sy):
    a = math.radians(rot)
    dx, dy = px - piv[0], py - piv[1]
    rx = piv[0] + dx * math.cos(a) - dy * math.sin(a)
    ry = piv[1] + dx * math.sin(a) + dy * math.cos(a)
    return x + d * sc * rx, gy + sc * sy * ry


def wheel(cx, wr, r=42):
    spokes = "".join(f'<path d="M0 0 L{19*math.cos(math.radians(wr + k*72)):.1f} {19*math.sin(math.radians(wr + k*72)):.1f}" stroke="{OL}" stroke-width="4"/>' for k in range(5))
    return (f'<g transform="translate({cx} -44)"><circle r="{r}" fill="#2b2935" stroke="{OL}" stroke-width="6"/>'
            f'<circle r="{r-10}" fill="none" stroke="#3d3a4a" stroke-width="5"/>'
            f'<circle r="21" fill="#d9dde6" stroke="{OL}" stroke-width="4"/>{spokes}<circle r="6" fill="#8a8fa0"/></g>')


def car_body(col, dark, light, kind, lights=0.0, d=1):
    o = []
    body = "M-192 -52 L-196 -112 Q -194 -136 -166 -138 L 96 -138 Q 150 -136 186 -114 Q 202 -100 200 -70 L 198 -54 Q 196 -40 182 -40 L -178 -40 Q -192 -40 -192 -52 Z"
    if kind == "sedan":
        o.append(f'<path d="M-140 -136 L-104 -222 Q -98 -232 -84 -232 L 52 -232 Q 66 -232 74 -222 L 120 -136 Z" fill="{col}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M-118 -140 L-92 -206 Q -88 -214 -78 -214 L -22 -214 L -22 -140 Z" fill="url(#glass)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M-4 -140 L-4 -214 L 46 -214 Q 56 -214 62 -206 L 96 -140 Z" fill="url(#glass)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 '<path d="M-80 -150 L-64 -200 M30 -150 L44 -196" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.6"/>')
    o.append(f'<path d="{body}" fill="{col}" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>')
    o.append(f'<path d="M-188 -78 L 199 -78 L 198 -54 Q 196 -42 182 -42 L -178 -42 Q -190 -42 -190 -54 Z" fill="{dark}" opacity="0.85"/>')
    o.append(f'<path d="M-170 -126 L 100 -126" stroke="{light}" stroke-width="9" stroke-linecap="round" opacity="0.9"/>')
    # wheel arches
    for cx in (-120, 120):
        o.append(f'<path d="M{cx-58} -40 A 58 58 0 0 1 {cx+58} -40 Z" fill="#26222f" stroke="{OL}" stroke-width="6"/>')
    # door line + handle
    o.append(f'<path d="M-12 -132 L-14 -48" stroke="{OL}" stroke-width="5" opacity="0.7"/>'
             f'<rect x="-52" y="-112" width="30" height="9" rx="4" fill="#e6e9f0" stroke="{OL}" stroke-width="3"/>')
    # lights + bumpers
    hl = mix_hex("#fff6c8", "#ffffff", lights)
    o.append(f'<ellipse cx="190" cy="-98" rx="10" ry="15" fill="{hl}" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="-202" y="-112" width="14" height="24" rx="4" fill="#ff5a4a" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="178" y="-66" width="32" height="20" rx="8" fill="#c9ced8" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-210" y="-66" width="32" height="20" rx="8" fill="#c9ced8" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-214" y="-50" width="20" height="9" rx="4" fill="#8a8fa0" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def car(x, gy, d, cols, kind="conv", rot=0.0, piv=(0.0, 0.0), sc=1.0, sy=1.0, wr=0.0, lights=0.0, alarm=0.0, t=0.0):
    """returns (back_svg, front_svg, seat_world, steer_world, ang_world)"""
    col, dark, light = cols
    xf = car_xf(x, gy, d, rot, piv, sc, sy)
    back = []
    if kind == "conv":
        back.append(f'<g transform="{xf}"><path d="M-150 -134 Q -156 -236 -104 -240 Q -56 -240 -52 -190 L -52 -134 Z" fill="{dark}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
                    f'<path d="M-136 -150 Q -138 -220 -104 -224" fill="none" stroke="{light}" stroke-width="7" stroke-linecap="round" opacity="0.6"/></g>')
    front = [f'<g transform="{xf}">', car_body(col, dark, light, kind, lights, d)]
    front.append(wheel(-120, wr))
    front.append(wheel(120, wr))
    if kind == "conv":
        front.append(f'<path d="M78 -136 L 46 -228 L 62 -228 L 98 -136 Z" fill="url(#glass)" fill-opacity="0.55" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                     '<path d="M70 -150 L 52 -206" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.7"/>'
                     f'<ellipse cx="52" cy="-160" rx="9" ry="30" fill="none" stroke="{OL}" stroke-width="8" transform="rotate(-18 52 -160)"/>')
    if alarm > 0:
        on = 1 if math.sin(t * 22) > 0 else 0
        if on:
            front.append('<ellipse cx="190" cy="-98" rx="30" ry="30" fill="#ffb020" opacity="0.6"/><ellipse cx="-196" cy="-100" rx="30" ry="30" fill="#ff7a20" opacity="0.6"/>')
    front.append('</g>')
    seat = car_pt(SEAT[0], SEAT[1], x, gy, d, rot, piv, sc, sy)
    steer = car_pt(52, -162, x, gy, d, rot, piv, sc, sy)
    return "".join(back), "".join(front), seat, steer, d * rot


# ---------------------------------------------------------------- world
def buildings():
    o = []
    top = 1360
    # far skyline
    for k, (x, w, h, c) in enumerate([(-420, 260, 520, "#b9c8e8"), (-160, 200, 600, "#c6d2ee"), (40, 240, 470, "#b4c4e6"), (300, 210, 640, "#c2cfec"),
                                       (520, 250, 520, "#b9c8e8"), (780, 200, 590, "#c6d2ee"), (990, 260, 500, "#b4c4e6"), (1250, 220, 620, "#c2cfec")]):
        o.append(f'<rect x="{x}" y="{top-h-260}" width="{w}" height="{h}" fill="{c}"/>')
        for yy in range(top - h - 220, top - 300, 70):
            for xx in range(x + 30, x + w - 30, 60):
                o.append(f'<rect x="{xx}" y="{yy}" width="26" height="34" fill="#dfe7f7"/>')
    # shop fronts
    shops = [(-460, 400, "url(#brick)", "#e2483a"), (-60, 360, "#a9dcc6", "#2f8a7e"), (300, 480, "#f7e1b0", "#3a8fd0"),
             (780, 380, "#f4c6d2", "#d2386a"), (1160, 420, "url(#brick)", "#e8a020")]
    for (x, w, fill, aw) in shops:
        o.append(f'<rect x="{x}" y="{top-520}" width="{w}" height="520" fill="{fill}" stroke="{OL}" stroke-width="7"/>')
        o.append(f'<rect x="{x-8}" y="{top-536}" width="{w+16}" height="24" fill="#f2efe8" stroke="{OL}" stroke-width="6"/>')
        # upper windows
        for k in range(2):
            wx = x + w * (0.22 + 0.42 * k)
            o.append(f'<rect x="{wx:.0f}" y="{top-470}" width="{w*0.22:.0f}" height="110" rx="10" fill="url(#glass)" stroke="{OL}" stroke-width="6"/>'
                     f'<path d="M{wx + w*0.11:.0f} {top-470} V{top-360}" stroke="{OL}" stroke-width="4"/>'
                     f'<rect x="{wx-8:.0f}" y="{top-364}" width="{w*0.22+16:.0f}" height="14" rx="4" fill="#f2efe8" stroke="{OL}" stroke-width="4"/>')
        # awning (stripes)
        ay = top - 320
        n = 6
        sw_ = (w + 30) / n
        for k in range(n):
            c = aw if k % 2 == 0 else "#ffffff"
            o.append(f'<path d="M{x-15 + k*sw_:.1f} {ay} h{sw_:.1f} l-4 60 q{-sw_/2+4:.1f} 22 {-sw_+8:.1f} 0z" fill="{c}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
        # shop window + door
        o.append(f'<rect x="{x + w*0.08:.0f}" y="{top-232}" width="{w*0.52:.0f}" height="200" rx="8" fill="url(#glass)" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M{x + w*0.14:.0f} {top-60} L{x + w*0.3:.0f} {top-220}" stroke="#ffffff" stroke-width="10" opacity="0.6" stroke-linecap="round"/>'
                 f'<rect x="{x + w*0.68:.0f}" y="{top-250}" width="{w*0.22:.0f}" height="250" rx="6" fill="#7a4d2e" stroke="{OL}" stroke-width="6"/>'
                 f'<circle cx="{x + w*0.72:.0f}" cy="{top-120}" r="7" fill="#ffd23c" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def street(t):
    o = []
    # sidewalk
    o.append(f'<rect x="-700" y="1352" width="2600" height="82" fill="url(#pave)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="-700" y="1430" width="2600" height="24" fill="#b9b2a6" stroke="{OL}" stroke-width="5"/>')
    # planters / trees on sidewalk
    for x in (-250, 1300):
        o.append(f'<rect x="{x-10}" y="1150" width="20" height="210" fill="#8a5a3a" stroke="{OL}" stroke-width="5"/>'
                 f'<g stroke="{OL}" stroke-width="6"><circle cx="{x-50}" cy="1130" r="62" fill="#5aa957"/><circle cx="{x+52}" cy="1124" r="58" fill="#5aa957"/><circle cx="{x}" cy="1080" r="76" fill="#5aa957"/></g>'
                 f'<circle cx="{x-50}" cy="1130" r="59" fill="#5aa957"/><circle cx="{x+52}" cy="1124" r="55" fill="#5aa957"/><circle cx="{x-20}" cy="1056" r="30" fill="#79c46d"/>'
                 f'<rect x="{x-46}" y="1330" width="92" height="30" rx="6" fill="#c27b4a" stroke="{OL}" stroke-width="5"/>')
    # road
    o.append(f'<rect x="-700" y="1454" width="2600" height="320" fill="url(#asph)"/>')
    # parking row marks (T marks at spot ends)
    for x in (318, 762):
        o.append(f'<path d="M{x} 1458 V1498 M{x-26} 1498 H{x+26}" stroke="#f4f0e0" stroke-width="7" stroke-linecap="round"/>')
    o.append('<path d="M-700 1512 H1900" stroke="#f4f0e0" stroke-width="5" opacity="0.7"/>')
    # lane dashes
    for x in range(-700, 1900, 220):
        o.append(f'<rect x="{x}" y="1690" width="120" height="12" rx="4" fill="#ffd84a"/>')
    # road cross-section edge
    o.append(f'<rect x="-700" y="1770" width="2600" height="26" fill="#45424f" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-700" y="1796" width="2600" height="700" fill="url(#dirt2)"/>')
    o.append(f'<rect x="-700" y="1796" width="2600" height="40" fill="#a8a196"/>')
    for k in range(40):
        rx = -600 + k * 66 + (k * 37) % 23
        o.append(f'<circle cx="{rx}" cy="{1812 + (k*13) % 18}" r="{6 + k % 4}" fill="#8f877a"/>')
    o.append(f'<path d="M-700 1930 H1900" stroke="{OL}" stroke-width="66"/><path d="M-700 1930 H1900" stroke="#aab4c0" stroke-width="52"/>'
             '<path d="M-700 1916 H1900" stroke="#dbe2ea" stroke-width="8"/>')
    for x in (60, 760, 1460):
        o.append(f'<rect x="{x}" y="1892" width="22" height="76" rx="4" fill="#8b96a4" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def parking_sign():
    x = SPOT
    return (f'<rect x="{x-8}" y="1110" width="16" height="250" fill="#9aa3ad" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{x-62}" y="1010" width="124" height="124" rx="16" fill="#2f7ae0" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="{x-52}" y="1020" width="104" height="104" rx="10" fill="none" stroke="#ffffff" stroke-width="5"/>'
            f'<g transform="translate({x} 1062) scale(0.2)">'
            f'<path d="M-180 -40 L-150 -110 Q -140 -130 -110 -130 L 110 -130 Q 140 -130 150 -110 L 180 -40 Q 200 -36 200 -10 L 200 40 L -200 40 L -200 -10 Q -200 -36 -180 -40Z" fill="#ffffff"/>'
            '<circle cx="-110" cy="50" r="40" fill="#ffffff"/><circle cx="110" cy="50" r="40" fill="#ffffff"/></g>'
            f'<path d="M{x} 1094 v20 M{x-12} 1104 l12 12 l12 -12" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')


def pool_x(t):
    return lerp(PUD[0], SPOT, eio(seg(t, T_CRACK + 0.1, T_DROP + 0.15)))


def puddle(t):
    x, y = pool_x(t), PUD[1]
    rx = 66
    if t >= T_CRACK:
        rx = lerp(66, 225, eout(seg(t, T_CRACK + 0.1, T_DROP + 0.15)))
    rip = 0
    o = []
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx:.1f}" ry="{11 + rx*0.03:.1f}" fill="url(#pudg)" stroke="#2a6fae" stroke-width="4"/>'
             f'<ellipse cx="{x - rx*0.3:.1f}" cy="{y-3}" rx="{rx*0.32:.1f}" ry="3" fill="#ffffff" opacity="0.7"/>')
    for t0 in (T_GJ1, T_CRACK):
        p = seg(t, t0, t0 + 0.8)
        if 0 < p < 1:
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="{30 + 60*p:.1f}" ry="{5 + 7*p:.1f}" fill="none" stroke="#ffffff" stroke-width="3" opacity="{1-p:.2f}"/>')
    # cracks
    crk = []
    if t >= T_GJ1:
        p = eout(seg(t, T_GJ1, T_GJ1 + 0.2))
        crk.append(f'<path d="M{x+60} {y+2} l{18*p:.1f} {4*p:.1f} l{10*p:.1f} {-6*p:.1f}" fill="none" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>')
    if t >= T_CRACK:
        p = eout(seg(t, T_CRACK, T_CRACK + 0.3))
        for k, (a, L) in enumerate([(-170, 150), (-10, 160), (190, 130), (10, 140), (160, 110)]):
            ang = math.radians(a)
            x1 = x + (rx * 0.9) * math.cos(ang)
            yy = y + 6 * math.sin(k)
            x2 = x1 + L * p * math.cos(ang)
            crk.append(f'<path d="M{x1:.1f} {yy:.1f} l{(x2-x1)*0.5:.1f} {8*(-1)**k:.1f} L{x2:.1f} {yy + 4*(-1)**k:.1f}" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(o + crk)


# ---------------------------------------------------------------- states
def gcar_state(t):
    """grumpo's car (faces right). returns dict"""
    s = dict(x=270.0, gy=FR, rot=0.0, piv=(0.0, 0.0), sc=1.0, wr=0.0, sink=0.0)
    if t < T_ARR:
        p = eout(seg(t, 0, T_ARR))
        s["x"] = lerp(-20, 270, p)
    elif t < T_REV1:
        s["x"] = 270
        s["rot"] = wob(t, T_ARR, 0.45, 5, 22)
        s["piv"] = (120, 0)
        if T_REV0 <= t < T_REV1:
            s["x"] = 270 + 4 * math.sin(t * 80)
            s["rot"] = -2.5 * abs(math.sin(t * 13))
            s["piv"] = (-120, 0)
    elif t < T_CRASH:
        p = ein(seg(t, T_REV1, T_CRASH)) * 0.4 + 0.6 * seg(t, T_REV1, T_CRASH) ** 2
        s["x"] = lerp(270, 350, p)
        s["gy"] = lerp(FR, 1570, p)
        s["sc"] = lerp(1, 0.97, p)
    elif t < T_GDR0:
        p = eout(seg(t, T_CRASH, T_BACK1))
        s["x"] = lerp(350, 230, p)
        s["gy"] = lerp(1570, FR, p)
        s["sc"] = lerp(0.97, 1.0, p)
        s["rot"] = wob(t, T_CRASH, 0.6, 8, 26)
        s["piv"] = (-120, 0)
        if T_GREV <= t < T_GDR0:
            s["x"] = 230 + 4 * math.sin(t * 80)
    elif t < T_GOUT0:
        p = eout(seg(t, T_GDR0, T_GBRAKE))
        s["x"] = lerp(230, GCAR_STOP[0], p)
        s["gy"] = lerp(FR, GCAR_STOP[1], p)
        s["rot"] = wob(t, T_GBRAKE, 0.5, 7, 24)
        s["piv"] = (120, 0)
    elif t < T_PARK0:
        s["x"], s["gy"] = GCAR_STOP
    else:
        p = eio(seg(t, T_PARK0, T_PARK1))
        s["x"] = lerp(GCAR_STOP[0], SPOT, p)
        s["gy"] = lerp(GCAR_STOP[1], BR, p)
        s["sc"] = lerp(1.0, 0.985, p)
        s["rot"] = -3 * math.sin(math.pi * p)
        s["piv"] = (0, 0)
        # sink
        if t >= T_DROP:
            s["sink"] = 34 * eout(seg(t, T_DROP, T_DROP + 0.15))
        if t >= T_SINK0:
            s["sink"] = lerp(34, 360, ein(seg(t, T_SINK0, T_SINK1)) * 0.5 + 0.5 * seg(t, T_SINK0, T_SINK1))
            s["rot"] = -4 * seg(t, T_SINK0, T_SINK1)
        s["gy"] += s["sink"]
    s["wr"] = s["x"] * 1.4
    return s


def ncar_state(t):
    """nibbo's car (faces left)."""
    s = dict(x=810.0, gy=FR, rot=0.0, piv=(0.0, 0.0), sc=1.0, wr=0.0, on_roof=False, held=False)
    if t < T_ARR:
        p = eout(seg(t, 0, T_ARR))
        s["x"] = lerp(1100, 810, p)
    elif t < T_REV1:
        s["rot"] = wob(t, T_ARR, 0.45, 5, 22)
        s["piv"] = (120, 0)
        if T_REV0 <= t < T_REV1:
            s["x"] = 810 + 4 * math.sin(t * 77)
            s["rot"] = -2.5 * abs(math.sin(t * 14))
            s["piv"] = (-120, 0)
    elif t < T_CRASH:
        p = ein(seg(t, T_REV1, T_CRASH)) * 0.4 + 0.6 * seg(t, T_REV1, T_CRASH) ** 2
        s["x"] = lerp(810, 730, p)
        s["gy"] = lerp(FR, 1570, p)
        s["sc"] = lerp(1, 0.97, p)
    elif t < T_CREEP0:
        p = eout(seg(t, T_CRASH, T_BACK1))
        s["x"] = lerp(730, 850, p)
        s["gy"] = lerp(1570, FR, p)
        s["sc"] = lerp(0.97, 1.0, p)
        s["rot"] = wob(t, T_CRASH, 0.6, 8, 26)
        s["piv"] = (-120, 0)
        if T_HONK1 <= t < T_HONK1 + 0.5:
            s["x"] = 850 + 2 * math.sin(t * 90)
    elif t < T_DROPF:
        p = eio(seg(t, T_CREEP0, T_CREEP1))
        s["x"] = lerp(850, 864, p)
        s["gy"] = lerp(FR, 1496, p)
        s["sc"] = lerp(1.0, 0.985, p)
        if t >= T_LF0:
            q = eout(seg(t, T_LF0, T_LF1))
            s["rot"] = -24 * q + 2 * math.sin(t * 30) * seg(t, T_LF1, T_LF1 + 0.2)
            s["piv"] = (-120, 0)
    elif t < T_NLV0:
        p = eout(seg(t, T_DROPF, T_ROLL1))
        s["x"] = lerp(864, 880, p)
        s["gy"] = lerp(1496, FR, p)
        s["sc"] = lerp(0.985, 1.0, p)
        s["rot"] = -24 * (1 - eout(seg(t, T_DROPF, T_DROPF + 0.12))) + wob(t, T_DROPF + 0.12, 0.5, 5, 26)
        s["piv"] = (-120, 0)
    elif t < T_NIN0:
        p = ein(seg(t, T_NLV0, T_NLV1))
        s["x"] = lerp(880, 1560, p)
    elif t < T_LIFT0:
        p = eout(seg(t, T_NIN0, T_NIN1))
        s["x"] = lerp(1560, SPOT, p)
        s["gy"] = lerp(FR, BR, eio(p))
        s["sc"] = lerp(1.0, 0.985, p)
        s["rot"] = 14 * math.sin(math.pi * p) + wob(t, T_NIN1, 0.45, 5, 24)
        s["piv"] = (0, 0)
    elif t < T_WALK0:
        p = eio(seg(t, T_LIFT0, T_LIFT1))
        s["x"] = SPOT
        s["gy"] = lerp(BR, LIFT_GY, p) + 5 * math.sin(t * 50) * (1 - p * 0.6)
        s["sc"] = 0.985
        s["held"] = p > 0.05
    elif t < T_PLACE0:
        gx = grumpo_lift_x(t)
        s["x"] = gx
        s["gy"] = LIFT_GY + 10 * abs(math.sin((t - T_WALK0) * math.pi * 4.4))
        s["rot"] = 4 * math.sin((t - T_WALK0) * math.pi * 4.4)
        s["sc"] = 0.985
        s["held"] = True
    else:
        p = eio(seg(t, T_PLACE0, T_PLACE1))
        s["x"] = PR_X
        s["gy"] = lerp(LIFT_GY, BR - ROOF, p)
        s["sc"] = 0.985
        s["held"] = p < 0.99
        s["on_roof"] = p >= 0.99
        if t >= T_PLACE1:
            sq = 1 - 0.06 * math.sin(math.pi * seg(t, T_PLACE1, T_PLACE1 + 0.3))
            s["gy"] = BR - ROOF * sq
            s["rot"] = wob(t, T_PLACE1, 0.5, 3, 26)
    s["wr"] = -s["x"] * 1.4
    if T_LF1 <= t < T_DROPF:
        s["wr"] = -t * 2600
    return s


def grumpo_lift_x(t):
    return lerp(GLIFT_X0, PR_X, eio(seg(t, T_WALK0, T_WALK1)))


def g_state(t):
    """grumpo: in car ('car') or free ('free')."""
    g = dict(mode="car", x=0.0, y=0.0, ex="grumpy", face=None, look=(0, 0), rot=0.0, sx=1.0, sy=1.0,
             hl=None, hr=None, steer=True, stars=False)
    # --- in car phases
    if t < T_GJ0:
        g["mode"] = "car"
        if t < T_LOOK:
            g["ex"], g["look"] = "grumpy", (1, 0.2)
        elif t < T_GLARE:
            g["ex"], g["look"] = "suspicious", (1, -0.3)
        elif t < T_CRASH:
            g["face"] = "glare"
        elif t < T_DIZ1:
            g["face"] = "dizzy"
            g["stars"] = True
        else:
            g["ex"] = "angry"
        return g
    if t < T_GRUN1 and t >= T_GJ0:
        g["mode"] = "free"
        g["steer"] = False
        if t < T_GJ1:
            p = seg(t, T_GJ0, T_GJ1)
            start = car_seat_world(gcar_state(T_GJ0))
            g["x"], g["y"] = arc(p, start, GSTAND, 260)
            g["rot"] = 20 * math.sin(math.pi * p)
            g["ex"] = "angry"
            g["hl"] = (g["x"] - 140, g["y"] - 60)
            g["hr"] = (g["x"] + 140, g["y"] - 60)
            return g
        g["x"], g["y"] = GSTAND
        g["sx"], g["sy"] = squash(t, T_GJ1, 0.3, 0.2)
        g["ex"], g["look"] = "smug", (1, 0)
        sp = eback(seg(t, T_GJ1, T_SPREAD + 0.1))
        g["hl"] = (g["x"] - lerp(110, 196, sp), g["y"] + lerp(40, -30, sp))
        g["hr"] = (g["x"] + lerp(110, 196, sp), g["y"] + lerp(40, -30, sp))
        if T_NOPE0 <= t < T_NOPE1:
            g["rot"] = 9 * math.sin((t - T_NOPE0) * 22) * (1 - seg(t, T_NOPE1 - 0.15, T_NOPE1))
            g["ex"] = "grumpy"
            g["look"] = (0, 0)
        if t >= T_CREEP0:
            g["ex"], g["look"] = "suspicious", (1, 0.4)
        if t >= T_CREEP1:
            # bumped
            g["sx"], g["sy"] = squash(t, T_CREEP1, 0.25, -0.12)
            g["ex"] = "shock" if t < T_GRAB else "angry"
            g["look"] = (1, 0.6)
            p = eout(seg(t, T_CREEP1 + 0.05, T_GRAB))
            nose = ncar_nose(t)
            g["hl"] = (lerp(g["hl"][0], g["x"] + 40, p), lerp(g["hl"][1], nose[1] + 10, p))
            g["hr"] = (lerp(g["hr"][0], nose[0], p), lerp(g["hr"][1], nose[1], p))
            if t >= T_GRAB:
                nose = ncar_nose(t)
                g["hl"] = (nose[0] - 34, nose[1] + 6)
                g["hr"] = (nose[0] + 4, nose[1] - 4)
            if T_LF0 <= t < T_DROPF:
                g["face"] = "strain" if t < T_LF1 + 0.25 else None
                g["ex"] = "smug"
                g["look"] = (1, -0.5)
                g["sy"] = 1 - 0.06 * seg(t, T_LF0, T_LF1)
                g["sx"] = 1 + 0.04 * seg(t, T_LF0, T_LF1)
        if t >= T_DROPF:
            p = eout(seg(t, T_DROPF, T_DROPF + 0.3))
            g["hl"] = (lerp(g["x"] - 10, g["x"] - 150, p), lerp(g["y"] - 20, g["y"] + 40, p))
            g["hr"] = (lerp(g["x"] + 120, g["x"] + 150, p), lerp(g["y"] - 40, g["y"] + 40, p))
            g["ex"], g["look"] = "smug", (1, 0)
            g["face"] = None
        if t >= T_CHEER0:
            p = seg(t, T_CHEER0, T_CHEER1)
            hop = abs(math.sin(p * math.pi * 2))
            g["y"] = GSTAND[1] - 90 * hop
            g["face"] = "laugh"
            g["hl"] = (g["x"] - 120, g["y"] - 150)
            g["hr"] = (g["x"] + 120, g["y"] - 150)
        if t >= T_GRUN0:
            p = seg(t, T_GRUN0, T_GRUN1)
            dst = car_seat_world(gcar_state(T_GRUN1))
            g["x"], g["y"] = arc(eio(p), GSTAND, dst, 220)
            g["rot"] = -30 * math.sin(math.pi * p)
            g["face"] = None
            g["ex"] = "smug"
            g["hl"] = g["hr"] = None
        return g
    if t < T_GOUT0:
        g["mode"] = "car"
        g["sx"], g["sy"] = squash(t, T_GRUN1, 0.3, 0.18)
        if t < T_GDR0:
            g["ex"], g["look"] = "smug", (1, 0)
        elif t < T_GSHOCK:
            g["ex"], g["look"] = "smug", (1, -0.2)
        elif t < T_GANGRY:
            g["ex"], g["look"] = "shock", (1, -0.3)
        else:
            g["ex"], g["look"] = "angry", (1, -0.3)
        return g
    if t < T_GBK1:
        g["mode"] = "free"
        g["steer"] = False
        lg = (GLIFT_X0, GLG - GR)
        if t < T_GOUT1:
            p = seg(t, T_GOUT0, T_GOUT1)
            g["x"], g["y"] = arc(eio(p), car_seat_world(gcar_state(T_GOUT0)), lg, 200)
            g["rot"] = 20 * math.sin(math.pi * p)
            g["ex"] = "angry"
            return g
        g["x"], g["y"] = lg
        nc = ncar_state(t)
        if t < T_LIFT0:
            p = eio(seg(t, T_CROUCH0, T_CROUCH1))
            g["sx"], g["sy"] = 1 + 0.08 * p, 1 - 0.1 * p
            g["y"] += 10 * p
            g["ex"] = "angry"
            g["hl"] = (g["x"] - 150, lerp(g["y"], nc["gy"] - 52, p))
            g["hr"] = (g["x"] + 150, lerp(g["y"], nc["gy"] - 52, p))
            return g
        if t < T_PLACE1:
            g["face"] = "strain"
            g["x"] = grumpo_lift_x(t) if t >= T_WALK0 else GLIFT_X0
            if t >= T_WALK0:
                ph = (t - T_WALK0) * math.pi * 4.4
                g["y"] = lg[1] - 14 * abs(math.sin(ph))
                g["rot"] = 7 * math.sin(ph)
            g["sx"], g["sy"] = 1.04, 0.96
            g["hl"] = (nc["x"] - 130, nc["gy"] - 40)
            g["hr"] = (nc["x"] + 130, nc["gy"] - 40)
            if t >= T_PLACE0:
                g["face"] = None
                g["ex"] = "smug"
                g["look"] = (0, -1)
            return g
        g["x"] = PR_X
        if t < T_CLAP1:
            p = seg(t, T_PLACE1, T_PLACE1 + 0.2)
            nc = ncar_state(T_PLACE1)
            hy = lerp(nc["gy"] - 40, g["y"] - 10, eio(p))
            if t >= T_CLAP0:
                k = abs(math.sin((t - T_CLAP0) * 20))
                g["hl"] = (g["x"] - 30 - 40 * k, g["y"] - 10)
                g["hr"] = (g["x"] + 30 + 40 * k, g["y"] - 10)
            else:
                g["hl"] = (g["x"] - 130, hy)
                g["hr"] = (g["x"] + 130, hy)
            g["face"] = "laugh"
            return g
        p = seg(t, T_GBK0, T_GBK1)
        dst = car_seat_world(gcar_state(T_GBK1))
        g["x"], g["y"] = arc(eio(p), (PR_X, lg[1]), dst, 260)
        g["rot"] = -25 * math.sin(math.pi * p)
        g["ex"] = "smug"
        return g
    # parked, smug, sinking
    g["mode"] = "car"
    g["sx"], g["sy"] = squash(t, T_GBK1, 0.3, 0.18)
    if t < T_PARK1:
        g["ex"], g["look"] = "smug", (1, 0)
    elif t < T_CRACK:
        g["face"] = "bliss"
        g["steer"] = False
        p = eback(seg(t, T_CHILL - 0.15, T_CHILL + 0.15))
        g["hands_up"] = p
        g["rot"] = -6 * p
    elif t < T_DROP + 0.1:
        g["ex"], g["look"] = "shock", (0, 0.6)
        g["steer"] = False
    else:
        g["ex"], g["look"] = "shock", (0, 0.4)
        g["steer"] = False
        if t >= T_SINK0 + 0.6:
            g["face"] = "glum"
            g["look"] = (1, -0.2) if t < T_NLAUGH + 0.3 else (1, -0.8)
    return g


def car_seat_world(cs, d=1):
    return car_pt(SEAT[0], SEAT[1], cs["x"], cs["gy"], d, cs["rot"], cs["piv"], cs["sc"], 1.0)


def ncar_nose(t):
    s = ncar_state(t)
    return car_pt(196, -70, s["x"], s["gy"], -1, s["rot"], s["piv"], s["sc"], 1.0)


def n_state(t):
    """nibbo always in his car."""
    n = dict(ex="happy", face=None, look=(0, 0), rot=0.0, sx=1.0, sy=1.0, steer=True, hand=None, stars=False, dy=0.0)
    if t < T_LOOK:
        n["ex"], n["look"] = "happy", (-1, 0)
    elif t < T_GLARE:
        n["face"], n["look"] = "sly", (-1, 0.5)
    elif t < T_CRASH:
        n["face"] = "frown"
        n["look"] = (-1, 0)
    elif t < T_DIZ1 + 0.1:
        n["ex"] = "dizzy"
        n["stars"] = True
    elif t < T_HONK1:
        n["face"], n["look"] = "frown", (-1, 0)
    elif t < T_CREEP0:
        n["face"], n["look"] = "frown", (-1, 0)
        n["sy"] = 1 + 0.05 * abs(math.sin(t * 25)) if t < T_HONK2 + 0.2 else 1
    elif t < T_LF0:
        n["face"], n["look"] = "sly", (-1, 0.2)
    elif t < T_DROPF:
        n["face"], n["look"] = "gasp", (-1, 0.5)
        n["rot"] = 8 * math.sin(t * 25)
    elif t < T_NSAD:
        n["ex"] = "dizzy"
    elif t < T_NLV0 + 0.2:
        n["face"], n["look"] = "sad", (-1, 0.3)
        if T_WAVE0 <= t < T_WAVE1:
            n["hand"] = "wave"
    elif t < T_NIN1:
        n["face"], n["look"] = "sly", (-1, 0)
    elif t < T_LIFT0:
        n["face"] = "chill"
        n["steer"] = False
        n["hand"] = "behind"
    elif t < T_PLACE1:
        n["face"], n["look"] = "gasp", (0, 1)
        n["steer"] = False
        n["hand"] = "grip"
    elif t < T_PLACE1 + 0.7:
        n["ex"] = "dizzy"
        n["steer"] = False
    elif t < T_NLAUGH:
        n["face"], n["look"] = "frown", (-1, 0.7)
        if t >= T_CRACK:
            n["face"] = "gasp"
    elif t < T_WINK:
        n["face"], n["look"] = "laugh", (-1, 0.7)
        n["sy"] = 1 + 0.06 * abs(math.sin(t * 22))
    else:
        n["face"] = "wink"
    return n


# ---------------------------------------------------------------- draw helpers
def draw_grumpo(ctx, g, t, x, y, rot):
    o = []
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, 0.0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    if g.get("stars"):
        o.append(stars_ring(x, y - 130, t, 80))
    return "".join(o)


def draw_nibbo(ctx, n, t, x, y, rot):
    o = []
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n.get("stars"):
        o.append(stars_ring(x, y - 125, t, 70))
    return "".join(o)


def g_arms(g):
    o = []
    gx, gy = g["x"], g["y"]
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        if hp[1] < gy - 60:
            o.append(arm(gx + side * GR * 0.72, gy - 46, hp[0], hp[1], INK, 12, -10))
        else:
            o.append(arm(gx + side * GR * 0.86, gy + 30, hp[0], hp[1], INK, 12, 14))
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is not None:
            o.append(hand(hp[0], hp[1], GFILL, 16))
    return "".join(o)


# ---------------------------------------------------------------- entities
def ent_gcar(ctx, t):
    cs = gcar_state(t)
    g = g_state(t)
    back, front, seat, steer, ang = car(cs["x"], cs["gy"], 1, GCAR, "conv", cs["rot"], cs["piv"], cs["sc"], 1.0, cs["wr"], t=t)
    o = [shadow(cs["x"], cs["gy"] - cs.get("sink", 0) + 2, 210, 1.0 if cs.get("sink", 0) < 5 else 0)]
    inner = [back]
    if g["mode"] == "car":
        gx, gy = seat
        if cs["sink"] > 0:
            # grumpo floats up out of the sinking car; never below the waterline
            gy = min(gy, BR - 46 + 6 * math.sin(t * 3.0)) if t >= T_SINK0 + 0.3 else gy
        gxy_rot = ang + g["rot"]
        inner.append(draw_grumpo(ctx, g, t, gx, gy, gxy_rot))
        hu = g.get("hands_up", 0)
        if hu > 0 and t < T_CRACK:
            # hands behind head
            for side in (-1, 1):
                hx, hy = gx + side * 92, gy - 70 - 30 * hu
                inner.append(arm(gx + side * 100, gy - 10, hx, hy, INK, 12, -30))
                inner.append(hand(hx, hy, GFILL, 16))
        elif t >= T_CRACK and t < T_SINK0 + 0.5:
            for side in (-1, 1):
                hx, hy = gx + side * (175 + 14 * math.sin(t * 24 + side)), gy - 70 - 26 * math.sin(t * 20 + side)
                inner.append(arm(gx + side * 100, gy - 10, hx, hy, INK, 12, -8))
                inner.append(hand(hx, hy, GFILL, 16))
    inner.append(front)
    if g["mode"] == "car" and g.get("steer", True) and cs["sink"] == 0:
        gx, gy = seat
        inner.append(arm(gx + 80, gy + 40, steer[0] - 6, steer[1] + 6, INK, 12, 18))
        inner.append(hand(steer[0] - 6, steer[1] + 6, GFILL, 15))
    if cs["sink"] > 0:
        cid = ctx.uid("sk")
        ctx.defs.append(f'<clipPath id="{cid}"><rect x="-600" y="-600" width="2400" height="{BR + 9 + 600:.0f}"/></clipPath>')
        o.append(f'<g clip-path="url(#{cid})">{"".join(inner)}</g>')
    else:
        o += inner
    # exhaust puffs while revving
    for t0 in (T_REV0, T_REV0 + 0.18, T_REV0 + 0.36, T_GREV, T_GREV + 0.18):
        o.append(puff(cs["x"] - 230 - 60 * seg(t, t0, t0 + 0.6), cs["gy"] - 46, seg(t, t0, t0 + 0.6)))
    return cs["gy"], "".join(o)


def ent_ncar(ctx, t):
    cs = ncar_state(t)
    n = n_state(t)
    back, front, seat, steer, ang = car(cs["x"], cs["gy"], -1, NCAR, "conv", cs["rot"], cs["piv"], cs["sc"], 1.0, cs["wr"], t=t)
    o = []
    if not cs["held"] and not cs["on_roof"]:
        o.append(shadow(cs["x"], cs["gy"] + 2, 210, 1.0))
    o.append(back)
    nx, ny = seat
    o.append(draw_nibbo(ctx, n, t, nx, ny + n["dy"], ang + n["rot"]))
    o.append(front)
    if n["steer"]:
        o.append(arm(nx - 70, ny + 40, steer[0] + 6, steer[1] + 6, NS, 9, 16))
        o.append(hand(steer[0] + 6, steer[1] + 6, NB, 13))
    if n["hand"] == "wave":
        k = math.sin((t - T_WAVE0) * 22)
        hx, hy = nx + 40 + 24 * k, ny - 120
        o.append(arm(nx + 60, ny - 30, hx, hy, NS, 9, -10))
        o.append(hand(hx, hy, NB, 13))
    elif n["hand"] == "behind":
        for side in (-1, 1):
            hx, hy = nx + side * 80, ny - 86
            o.append(arm(nx + side * 92, ny - 10, hx, hy, NS, 9, -26))
            o.append(hand(hx, hy, NB, 13))
    elif n["hand"] == "grip":
        for side in (-1, 1):
            hx, hy = nx + side * 120, ny + 60
            o.append(arm(nx + side * 84, ny + 20, hx, hy, NS, 9, 6))
            o.append(hand(hx, hy, NB, 13))
    # exhaust puffs (car faces left: exhaust at right)
    for t0 in (T_REV0 + 0.05, T_REV0 + 0.23, T_REV0 + 0.41, T_NLV0 - 0.1):
        o.append(puff(cs["x"] + 230 + 60 * seg(t, t0, t0 + 0.6), cs["gy"] - 46, seg(t, t0, t0 + 0.6)))
    if cs["on_roof"]:
        depth = BR + 0.5
    elif cs["held"]:
        depth = GLG - 0.5
    else:
        depth = cs["gy"]
    return depth, "".join(o)


def ent_parked(ctx, t, x, cols, alarm=False):
    sq = 1.0
    if x == PR_X and t >= T_PLACE1:
        sq = 1 - 0.07 * math.sin(math.pi * seg(t, T_PLACE1, T_PLACE1 + 0.3))
    al = 1.0 if (alarm and T_ALARM0 <= t < T_ALARM1) else 0.0
    back, front, _, _, _ = car(x, BR, 1 if x < SPOT else -1, cols, "sedan", 0, (0, 0), 0.985, sq, 0, alarm=al, t=t)
    return BR - 0.2, shadow(x, BR + 2, 210, 1.0) + back + front


# ---------------------------------------------------------------- camera
CK = [(0.0, (540, 1260, 1.28)), (0.9, (540, 1260, 1.30)), (1.3, (540, 1270, 1.34)), (2.4, (540, 1275, 1.36)),
      (2.8, (540, 1260, 1.30)), (3.7, (540, 1260, 1.30)), (4.3, (600, 1222, 1.42)), (5.6, (640, 1230, 1.40)),
      (6.9, (680, 1250, 1.42)), (8.4, (680, 1250, 1.42)), (8.9, (640, 1250, 1.32)), (10.2, (600, 1240, 1.30)),
      (10.9, (420, 1260, 1.36)), (11.3, (520, 1270, 1.26)), (12.4, (520, 1270, 1.28)), (13.0, (560, 1240, 1.38)),
      (14.0, (580, 1200, 1.40)), (15.0, (800, 1160, 1.36)), (16.0, (780, 1170, 1.32)), (16.6, (600, 1220, 1.26)),
      (17.6, (620, 1200, 1.32)), (18.5, (650, 1180, 1.36)), (20.0, (745, 1170, 1.38)), (21.8, (750, 1170, 1.40))]
SHAKES = [(T_ARR, 6, 0.2), (T_CRASH, 18, 0.4), (T_GJ1, 10, 0.25), (T_CREEP1, 4, 0.15), (T_DROPF, 10, 0.25),
          (T_NIN1, 6, 0.2), (T_GBRAKE, 5, 0.15), (T_PLACE1, 12, 0.3), (T_GBK1, 6, 0.2), (T_DROP, 12, 0.3)]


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
    if T_LIFT0 <= t < T_PLACE1:
        amp = max(amp, 2)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    L = [sky(-600, 1800), sun(1050, 560)]
    for (cx0, cy0, s) in [(200, 640, 0.9), (900, 500, 0.7), (1500, 700, 0.8)]:
        L.append(cloud((cx0 + t * 12 * s + 600) % 2400 - 600, cy0, s))
    L.append(buildings())
    L.append(street(t))
    L.append(parking_sign())
    L.append(puddle(t))
    # glint over the empty spot
    L.append(glint(SPOT - 30, 1400, seg(t, T_GLINT, T_GLINT + 0.5), 1.4))
    L.append(glint(SPOT + 60, 1380, seg(t, T_GLINT + 0.15, T_GLINT + 0.6), 0.9))

    ents = [ent_parked(ctx, t, PL_X, PLC), ent_parked(ctx, t, PR_X, PRC, alarm=True)]
    ents.append(ent_gcar(ctx, t))
    ents.append(ent_ncar(ctx, t))
    g = g_state(t)
    if g["mode"] == "free":
        gx, gy = g["x"], g["y"]
        gground = BR if (T_GJ1 <= t < T_GRUN0) else (GLG if (T_GOUT1 <= t < T_GBK0) else 9999)
        s = ""
        if gground < 9999:
            s += shadow(gx, gground + 2, 140, 1.0)
        s += draw_grumpo(ctx, g, t, gx, gy, g["rot"])
        depth = BR + 1 if t < T_GRUN0 else (GLG if t < T_GBK0 else 2000)
        if T_GJ0 <= t < T_GJ1:
            depth = 2000
        ents.append((depth, s))
        adepth = depth + 0.1
        if T_CREEP1 - 0.1 <= t < T_DROPF + 0.35:
            adepth = 1600
        ents.append((adepth, g_arms(g)))
    ents.sort(key=lambda e: e[0])
    L += [e[1] for e in ents]

    FX = []
    # arrival skid dust
    FX.append(dust(270 - 200, FR - 10, seg(t, T_ARR - 0.15, T_ARR + 0.45), 0.9))
    FX.append(dust(810 + 200, FR - 10, seg(t, T_ARR - 0.15, T_ARR + 0.45), 0.9))
    FX.append(speed_lines(270 - 230, FR - 120, 0, 1 - seg(t, 0.4, T_ARR)))
    FX.append(speed_lines(810 + 230, FR - 120, 180, 1 - seg(t, 0.4, T_ARR)))
    # glare zap
    if T_GLARE + 0.05 <= t < T_REV0:
        FX.append(zap(300, 790, 1440, t, 1 - seg(t, T_REV0 - 0.15, T_REV0)))
    # crash
    FX.append(impact(SPOT, 1500, seg(t, T_CRASH, T_CRASH + 0.35)))
    FX.append(impact(SPOT, 1500, seg(t, T_CRASH + 0.05, T_CRASH + 0.45), "#ffffff"))
    # honks
    for th in (T_HONK1, T_HONK2):
        FX.append(honk_lines(850 - 210, FR - 90, seg(t, th, th + 0.35), -1))
    # parking sensor beeps: tiny blue arcs from nibbo's nose
    if T_CREEP0 + 0.2 <= t < T_CREEP1 + 0.15:
        nose = ncar_nose(t)
        k = (t * (4 + 14 * seg(t, T_CREEP0, T_CREEP1))) % 1
        FX.append(honk_lines(nose[0] - 10, nose[1], 0.2 + 0.6 * k, -1).replace("#ffffff", "#7fd6ff"))
    # bump + drop
    FX.append(impact(ncar_nose(T_CREEP1)[0], ncar_nose(T_CREEP1)[1], seg(t, T_CREEP1, T_CREEP1 + 0.25)))
    if T_LF1 <= t < T_DROPF:
        nose = ncar_nose(t)
        FX.append(speed_lines(nose[0] + 40, nose[1] + 20, 200, 0.6))
    FX.append(dust(864 - 120, 1496, seg(t, T_DROPF + 0.05, T_DROPF + 0.5), 0.9))
    # nibbo sneaks back in: drift smoke
    FX.append(speed_lines(ncar_state(t)["x"] + 230, ncar_state(t)["gy"] - 110, 180, 1 - seg(t, T_NIN0 + 0.2, T_NIN1)) if T_NIN0 <= t < T_NIN1 else "")
    FX.append(dust(SPOT + 200, BR - 10, seg(t, T_NIN1 - 0.15, T_NIN1 + 0.45), 1.1))
    FX.append(dust(GCAR_STOP[0] + 180, GCAR_STOP[1] - 10, seg(t, T_GBRAKE - 0.1, T_GBRAKE + 0.4), 0.7))
    # !
    FX.append(symbol(SPOT + 90, 1180, "!", seg(t, T_CREEP1, T_CREEP1 + 0.6)))
    gs = car_seat_world(gcar_state(min(t, T_GOUT0 - 0.01)))
    FX.append(symbol(gs[0], gs[1] - 150, "!", seg(t, T_GSHOCK, T_GSHOCK + 0.6)))
    # place on roof: impact
    FX.append(impact(PR_X, BR - ROOF, seg(t, T_PLACE1, T_PLACE1 + 0.3)))
    # alarm wail lines
    if T_ALARM0 <= t < T_ALARM1:
        k = (t * 3) % 1
        FX.append(honk_lines(PR_X - 210, BR - 100, k, -1).replace("#ffffff", "#ffb020"))
        FX.append(honk_lines(PR_X + 214, BR - 100, (k + 0.5) % 1, 1).replace("#ffffff", "#ffb020"))
    # clap dust
    FX.append(dust(PR_X, GLG - GR - 10, seg(t, T_CLAP0 + 0.1, T_CLAP1 + 0.2), 0.5))
    # puddle splash when parking (rear wheel)
    if T_PARK1 - 0.25 <= t < T_PARK1 + 0.4:
        p = seg(t, T_PARK1 - 0.25, T_PARK1 + 0.4)
        for k in range(7):
            a = math.radians(200 + k * 20)
            r = 30 + 110 * p
            FX.append(f'<circle cx="{PUD[0] - 60 + r*math.cos(a):.1f}" cy="{PUD[1] - 10 + r*math.sin(a)*0.9 + 140*p*p:.1f}" r="{9 - 4*p:.1f}" fill="#8fd6ff" stroke="#2a6fae" stroke-width="3" opacity="{1-p:.2f}"/>')
    # sinking: water surface over the hole + bubbles + ripples
    if t >= T_DROP:
        rx = 225
        FX.append(f'<path d="M{SPOT-rx} {PUD[1]+2} A {rx} 22 0 0 0 {SPOT+rx} {PUD[1]+2}" fill="#5cc4f2" fill-opacity="0.65" stroke="#2a6fae" stroke-width="5"/>')
        for k in range(3):
            p = ((t - T_DROP) * 0.8 + k / 3) % 1
            FX.append(f'<ellipse cx="{SPOT}" cy="{PUD[1]+4}" rx="{80 + 160*p:.1f}" ry="{8 + 12*p:.1f}" fill="none" stroke="#ffffff" stroke-width="4" opacity="{(1-p)*0.7:.2f}"/>')
        if t < T_SINK1 + 0.4:
            rnd = random.Random(7)
            for k in range(10):
                t0 = T_DROP + rnd.uniform(0, T_SINK1 - T_DROP)
                p = seg(t, t0, t0 + 0.6)
                if 0 < p < 1:
                    bx = SPOT + rnd.uniform(-180, 180)
                    FX.append(bubble(bx + 8 * math.sin(p * 9), PUD[1] - 10 - 70 * p, 10 + 10 * rnd.random(), 1 - p * 0.5))
        # last bubble near grumpo
        p = seg(t, T_BUB - 0.4, T_BUB)
        if 0 < p < 1:
            FX.append(bubble(SPOT + 64, PUD[1] - 16 - 30 * p, 12 + 16 * p))
        if T_BUB <= t < T_BUB + 0.25:
            FX.append(impact(SPOT + 64, PUD[1] - 50, seg(t, T_BUB, T_BUB + 0.25), "#d8f2ff"))
        FX.append(symbol(SPOT, 1180, "!", seg(t, T_DROP, T_DROP + 0.6)))
    # nibbo final honks from the roof
    if t >= T_NH1:
        nc = ncar_state(t)
        for th in (T_NH1, T_NH2):
            FX.append(honk_lines(nc["x"] - 210, nc["gy"] - 90, seg(t, th, th + 0.35), -1))
    if t >= T_WINK:
        nc = ncar_state(t)
        FX.append(glint(nc["x"] + 20, nc["gy"] - 300, seg(t, T_WINK, T_WINK + 0.5), 0.8))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Who gets the", "PARKING SPOT?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "zoom", 0.8, 1.0); sfx(0.03, "zoom", 0.7, 1.2)
    sfx(0.05, "rev", 0.5, 1.1)
    sfx(T_ARR - 0.3, "tire_screech", 0.9, 1.0); sfx(T_ARR - 0.27, "tire_screech", 0.8, 1.15)
    sfx(T_GLINT, "shine", 0.6, 1.1); sfx(T_GLINT + 0.05, "ding", 0.4, 1.5)
    sfx(T_LOOK + 0.05, "blip", 0.4, 1.2)
    sfx(T_GLARE, "shock", 0.6, 1.2); sfx(T_GLARE + 0.25, "shock", 0.5, 1.4)
    sfx(T_REV0, "rev", 0.9, 1.0); sfx(T_REV0 + 0.05, "rev", 0.8, 1.35)
    sfx(T_REV1 - 0.05, "tire_screech", 0.6, 1.3); sfx(T_REV1, "zoom", 0.7, 1.1)
    sfx(T_CRASH, "crunch", 1.1, 0.8); sfx(T_CRASH, "bonk", 1.0, 0.8); sfx(T_CRASH + 0.02, "clank", 0.8, 0.9)
    sfx(T_CRASH + 0.1, "clatter", 0.5, 1.2)
    sfx(T_CRASH + 0.35, "tweet", 0.5, 1.3)
    sfx(T_DIZ1, "grumble", 0.7, 0.95)
    sfx(T_GJ0, "hop", 0.8, 0.9); sfx(T_GJ0 + 0.05, "whoosh", 0.5, 0.9)
    sfx(T_GJ1, "thud", 1.1, 0.8); sfx(T_GJ1 + 0.02, "splash_small", 0.4, 1.4); sfx(T_GJ1 + 0.05, "creak", 0.35, 1.3)
    sfx(T_SPREAD, "zip", 0.4, 1.4)
    sfx(T_HONK1, "car_horn", 1.0, 1.0); sfx(T_HONK2, "car_horn", 1.0, 1.0)
    sfx(T_NOPE0, "grumble", 0.6, 1.1); sfx(T_NOPE0 + 0.1, "shaker", 0.4, 1.2)
    # parking sensor beeps accelerating
    tb = T_CREEP0 + 0.2
    gap = 0.34
    while tb < T_CREEP1 - 0.05:
        sfx(tb, "blip", 0.5, 1.9)
        tb += gap
        gap = max(0.07, gap * 0.78)
    sfx(T_CREEP1 - 0.1, "robot_beep", 0.5, 1.6)
    sfx(T_CREEP1, "bonk", 0.5, 1.4)
    sfx(T_GRAB, "strain", 0.7, 1.0)
    sfx(T_LF0, "creak", 0.8, 0.9); sfx(T_LF1, "gasp", 0.6, 1.5)
    sfx(T_LF1 + 0.05, "whirr", 0.8, 1.2); sfx(T_LF1 + 0.4, "whirr", 0.6, 1.3)
    sfx(T_LF1 + 0.15, "laugh", 0.5, 0.85)
    sfx(T_DROPF + 0.1, "thud", 1.0, 0.8); sfx(T_DROPF + 0.12, "clank", 0.6, 1.0)
    sfx(T_DROPF + 0.15, "drag", 0.5, 1.2)
    sfx(T_NSAD, "deflate", 0.6, 1.3)
    sfx(T_NLV0, "blip", 0.4, 1.0); sfx(T_NLV0 + 0.3, "blip", 0.4, 1.0); sfx(T_NLV0 + 0.1, "zoom", 0.5, 0.9)
    sfx(T_CHEER0, "laugh", 0.9, 0.8); sfx(T_CHEER0 + 0.05, "hop", 0.5, 0.9); sfx(T_CHEER0 + 0.3, "hop", 0.5, 1.0)
    sfx(T_GRUN0, "hop", 0.7, 0.9); sfx(T_GRUN0 + 0.05, "whoosh", 0.6, 0.9)
    sfx(T_GRUN1, "plop", 0.9, 0.8); sfx(T_GRUN1 + 0.02, "squish", 0.5, 0.9)
    sfx(T_GREV, "rev", 1.0, 0.95)
    sfx(T_NIN0, "zoom", 1.0, 1.25)
    sfx(T_NIN0 + 0.15, "tire_screech", 1.0, 1.1); sfx(T_NIN1 - 0.1, "tire_screech", 0.7, 0.95)
    sfx(T_GBRAKE - 0.15, "tire_screech", 0.7, 0.8)
    sfx(T_NIN1, "thud", 0.6, 1.3)
    sfx(T_GSHOCK, "alert", 0.7, 0.9); sfx(T_GSHOCK + 0.05, "gasp", 0.7, 0.85)
    sfx(T_NCHILL, "cool", 0.5, 1.2)
    sfx(T_GANGRY, "grumble", 0.9, 0.85)
    sfx(T_GOUT0, "hop", 0.7, 0.85); sfx(T_GOUT1, "thud", 1.0, 0.8)
    sfx(T_CROUCH0 + 0.05, "strain", 0.7, 0.9)
    sfx(T_LIFT0, "strain", 0.9, 0.8); sfx(T_LIFT0 + 0.1, "creak", 0.7, 0.8); sfx(T_LIFT0 + 0.2, "gasp", 0.6, 1.5)
    sfx(T_LIFT0 + 0.5, "strain", 0.7, 0.75)
    for k in range(4):
        sfx(T_WALK0 + 0.06 + k * (T_WALK1 - T_WALK0) / 4, "thud", 0.7, 0.9 + 0.05 * k)
    sfx(T_WALK0 + 0.3, "creak", 0.5, 1.1)
    sfx(T_PLACE1, "clank", 1.1, 0.75); sfx(T_PLACE1 + 0.01, "thud", 0.9, 0.8); sfx(T_PLACE1 + 0.05, "boing", 0.4, 0.8)
    sfx(T_ALARM0, "car_alarm", 0.9, 1.0)
    sfx(T_CLAP0, "clap", 0.7, 1.0); sfx(T_CLAP0 + 0.16, "clap", 0.7, 1.05)
    sfx(T_CLAP0 + 0.05, "laugh", 0.8, 0.8)
    sfx(T_GBK0, "hop", 0.7, 0.85); sfx(T_GBK1, "plop", 0.9, 0.8)
    sfx(T_PARK0, "rev", 0.8, 0.95)
    sfx(T_PARK1 - 0.2, "splash_small", 0.7, 1.1)
    sfx(T_CHILL, "cool", 0.6, 0.9)
    sfx(T_CHILL + 0.2, "innocent_whistle", 0.4, 0.9)
    sfx(T_CRACK, "creak", 1.0, 0.7); sfx(T_CRACK + 0.05, "ice_crack", 0.8, 0.8)
    sfx(T_CRACK + 0.1, "bubbles", 0.6, 0.9)
    sfx(T_DROP, "thunk", 1.0, 0.7); sfx(T_DROP + 0.02, "splash", 0.8, 0.9); sfx(T_DROP + 0.05, "gasp", 0.7, 0.85)
    sfx(T_SINK0, "glug", 1.0, 1.0); sfx(T_SINK0 + 0.6, "glug", 0.9, 0.9); sfx(T_SINK0 + 0.2, "bubbles", 0.8, 0.8)
    sfx(T_SINK1 - 0.2, "glug", 0.7, 0.8)
    sfx(T_NLAUGH, "laugh", 0.8, 1.5)
    sfx(T_NH1, "car_horn", 1.0, 1.05); sfx(T_NH2, "car_horn", 1.0, 1.05)
    sfx(T_WINK, "kiss", 0.4, 1.4); sfx(T_WINK + 0.05, "tink", 0.4, 1.6)
    sfx(T_BUB - 0.3, "bubbles", 0.4, 1.2); sfx(T_BUB, "pop", 0.8, 0.8)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
