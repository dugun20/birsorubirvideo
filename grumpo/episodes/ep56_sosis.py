"""Grumpo & Nibbo — Episode 56: The Last Hot Dog (gas station mini-market at 2 AM, 60 fps).

Front view of a night-time gas-station shop: a window on the left (pump under the canopy light outside),
a chip shelf on the back wall, a slushie machine on the right, a hanging fluorescent lamp. In the middle a
counter with a stainless ROLLER GRILL: ONE hot dog rolling on it. A bun bag on the left end of the counter,
ketchup + mustard squeeze bottles on the right end. The grill's knob sets the roller speed.
'1 thing, 2 people': the last hot dog. Structure E (one gag that keeps escalating: every grab makes the other
crank the roller speed higher) + climbing counter SPIN x1 -> x2 -> x5 -> MAX. Ending: Grumpo wins (by accident).
  0. Both slide in and slap the hot dog at once: TSSS, it's HOT. Blowing on fingers, glare.
  1. Grumpo scoops with a bun -> Nibbo twists the knob (x2): the spinning dog flicks the bun up, it lands on
     Grumpo's head like a hat (he spins round).
  2. Nibbo hops ONTO the grill and tiptoes on the rollers -> Grumpo slaps the knob (x5): Nibbo spins like a
     hamster ball and is flung into the chip shelf: chip-bag avalanche.
  3. Grumpo sneaks a bare hand in -> Nibbo cranks the knob to MAX, it snaps off. The dog vibrates and LAUNCHES:
     ceiling lamp (bonk), slushie machine (clank), both scramble underneath, Nibbo wins the spot... the dog
     boings off his forehead straight into Grumpo's shocked open mouth. Chomp, slurp, gulp. Bliss.
  4. Nibbo squirts mustard on Grumpo's bun hat in revenge; Grumpo just licks it and winks.
Hook: "2 AM gas station:" / "LAST HOT DOG!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 17.4
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FLOOR = 1660.0
GROUND = 1730.0
GY = GROUND - GR + 4
NY = GROUND - NR + 4
GX0, NX0 = 302.0, 772.0
# counter + grill
C0, C1, CTOP = 330.0, 750.0, 1600.0
GL0, GL1 = 440.0, 640.0          # grill front x
DB, DF = 1502.0, 1546.0          # deck back / front y
GB1 = 1600.0                     # grill body bottom
KX, KY = 540.0, 1574.0           # knob
HDX, HDY = 540.0, 1521.0         # hot dog home
BAGX = 418.0
KETX, MUSX = 725.0, 748.0
SHX0, SHX1 = 410.0, 670.0
SHELVES = (1230.0, 1340.0, 1450.0)
LAMPY = 1108.0
SLX0, SLX1 = 760.0, 940.0

# ---------------------------------------------------------------- timeline
T_IN = 0.35
T_SLAP = 0.6
T_BLOW0, T_BLOW1 = 1.0, 1.55
T_GLARE0, T_GLARE1 = 1.62, 2.2
T_BAG, T_BUNOUT = 2.3, 2.55
T_SMUG = 2.75
T_SCOOP0, T_SCOOP1 = 2.95, 3.45
T_NSEE = 2.95
T_NHOP0, T_NHOP1 = 3.0, 3.28
T_KNOB1 = 3.36
T_FLICK = 3.5
T_BUNLAND = 4.25
T_LAUGH0, T_LAUGH1 = 4.32, 5.0
T_GRILLHOP0, T_GRILLHOP1 = 5.05, 5.55
T_GKNOB0, T_KNOB2 = 6.0, 6.35
T_FLING = 7.0
T_CRASH = 7.4
T_SHELF1 = 7.95
T_NLAND = 8.45
T_GLAUGH0, T_GLAUGH1 = 7.5, 8.4
T_SNEAK0, T_SNEAK1 = 8.9, 9.6
T_NANGRY = 8.95
T_NHOP2 = 9.1
T_CRANK0, T_SNAP = 9.36, 9.65
T_NSIT = 9.95
T_LAUNCH = 10.5
T_LAMP = 10.8
T_SLUSH = 11.15
T_RUN1 = 11.4
T_BUMP = 11.42
T_HEAD = 11.75
T_CHOMP = 12.15
T_SLURP0, T_SLURP1 = 12.42, 12.62
T_GULP = 12.68
T_NLOOK = 13.7
T_GRAB0, T_GRAB1 = 13.85, 14.15
T_AIM = 14.45
T_SQ0, T_SQ1 = 14.85, 15.45
T_LICK0, T_LICK1 = 15.55, 16.0
T_DROP = 16.0
T_WINK = 16.4

SPEEDS = [(0.0, 1.0), (T_KNOB1, 1.0), (T_KNOB1 + 0.2, 3.2), (T_KNOB2, 3.2), (T_KNOB2 + 0.2, 8.0),
          (T_SNAP, 8.0), (T_SNAP + 0.4, 30.0), (DUR, 30.0)]


def speed(t):
    for (t0, a), (t1, b) in zip(SPEEDS, SPEEDS[1:]):
        if t <= t1:
            return lerp(a, b, seg(t, t0, t1))
    return SPEEDS[-1][1]


def phase(t):
    """integral of roller speed (revolutions)."""
    n = int(t * 60)
    acc = 0.0
    for i in range(n):
        acc += speed((i + 0.5) / 60) / 60
    acc += speed(t) * (t - n / 60)
    return acc


def spin_label(t):
    if t < T_KNOB1:
        return "x1", None
    if t < T_KNOB2:
        return "x2", T_KNOB1
    if t < T_SNAP:
        return "x5", T_KNOB2
    return "MAX", T_SNAP


def knob_angle(t):
    a1, a2, a5, am = -70, -20, 35, 125
    if t < T_KNOB1 - 0.05:
        return a1
    if t < T_KNOB1 + 0.1:
        return lerp(a1, a2, eout(seg(t, T_KNOB1 - 0.05, T_KNOB1 + 0.1)))
    if t < T_KNOB2 - 0.03:
        return a2
    if t < T_KNOB2 + 0.08:
        return lerp(a2, a5, eout(seg(t, T_KNOB2 - 0.03, T_KNOB2 + 0.08)))
    if t < T_CRANK0:
        return a5
    return lerp(a5, am, eio(seg(t, T_CRANK0, T_SNAP)))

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


def arcp(p, a, b, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - h * 4 * p * (1 - p)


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



# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = INK
    base = mix_hex("#9466e0", "#ff6a52", red)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed = f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_sad = f'<path d="M-72 -22 Q -44 -40 -16 -46 M72 -22 Q 44 -40 16 -46" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    if kind == "chatter":
        j = 3 * math.sin(t * 70)
        o.append(f'<ellipse cx="-38" cy="16" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*7+j*0.5:.1f}" cy="{18+ly*6:.1f}" r="7" fill="{ink}"/><circle cx="{36+lx*7+j*0.5:.1f}" cy="{18+ly*6:.1f}" r="7" fill="{ink}"/>' + brows_sad +
                 f'<g transform="translate({j:.1f} 0)"><rect x="-42" y="58" width="84" height="{30 + 6*math.sin(t*90):.1f}" rx="10" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-40 {73 + 3*math.sin(t*90):.1f} h80 M-20 60 v26 M0 60 v26 M20 60 v26" stroke="{ink}" stroke-width="4"/></g>')
    elif kind == "content":
        o.append(cover + closed + brows_flat +
                 f'<path d="M-30 64 q32 26 62 -4" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 '<ellipse cx="-74" cy="52" rx="16" ry="9" fill="#ff7fa0" opacity="0.5"/><ellipse cx="74" cy="52" rx="16" ry="9" fill="#ff7fa0" opacity="0.5"/>')
    elif kind == "bliss":
        o.append(cover + closed + brows_up +
                 f'<ellipse cx="0" cy="74" rx="20" ry="16" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>'
                 '<ellipse cx="-74" cy="52" rx="18" ry="10" fill="#ff7fa0" opacity="0.6"/><ellipse cx="74" cy="52" rx="18" ry="10" fill="#ff7fa0" opacity="0.6"/>')
    elif kind == "oneeye":
        o.append(f'<ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 70 q30 -8 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "flat":
        o.append(brows_flat + f'<path d="M-30 72 h60" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 f'<path d="M-60 16 h44 v-24 h-44z M16 16 h44 v-24 h-44z" fill="{base}"/><path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>')
    elif kind == "dread":
        o.append(f'<ellipse cx="-38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*7:.1f}" cy="{16+ly*6:.1f}" r="6" fill="{ink}"/><circle cx="{36+lx*7:.1f}" cy="{16+ly*6:.1f}" r="6" fill="{ink}"/>' + brows_sad +
                 f'<path d="M-34 82 q8 -12 17 0 t17 0 t17 0 t17 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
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
    if kind == "chatter":
        j = 1.2 * math.sin(t * 70)
        o.append(eyes + sad_b + f'<g transform="translate({j:.1f} 0)"><rect x="-12" y="9" width="24" height="{11 + 2*math.sin(t*90):.1f}" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>'
                 f'<path d="M-12 {14.5+math.sin(t*90):.1f} h24 M-4 10 v10 M4 10 v10" stroke="{d}" stroke-width="1.8"/></g>')
    elif kind == "content":
        o.append(cheeks + closed + f'<path d="M-9 10 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "bliss":
        o.append(cheeks + closed + f'<ellipse cx="0" cy="14" rx="6" ry="5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 '<ellipse cx="-28" cy="10" rx="10" ry="6" fill="#ff7fa0" opacity="0.5"/><ellipse cx="28" cy="10" rx="10" ry="6" fill="#ff7fa0" opacity="0.5"/>')
    elif kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 + det_b + f'<rect x="-11" y="10" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wow":
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="-4" rx="7" ry="11" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="-4" rx="7" ry="11" fill="{d}"/>'
                 f'<circle cx="{-12+lx*3:.1f}" cy="-8" r="2.5" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="-8" r="2.5" fill="#fff"/>' + cheeks +
                 f'<ellipse cx="0" cy="20" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "oops":
        o.append(eyes + cheeks + sad_b + f'<path d="M-12 14 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M26 -26 q8 13 0 18 q-8 -5 0 -18z" fill="#bfefff" stroke="#3a6a8a" stroke-width="2.5"/>')
    elif kind == "splat":
        o.append(f'<path d="M-22 -8 l12 4 l-12 4 M22 -8 l-12 4 l12 4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="16" rx="14" ry="8" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>' + cheeks)
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)



# ---------------------------------------------------------------- FX
def dust(x, y, p, s=1.0, col="#ffffff", st="#b8c8dc"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(20 + 24*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def snow_burst(x, y, p, s=1.0, n=14, seed=1):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        v = rnd.uniform(120, 300) * s
        xx = x + math.cos(a) * v * p
        yy = y + math.sin(a) * v * p * 0.8 + 260 * p * p
        r = rnd.uniform(9, 22) * s * (1 - 0.5 * p)
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="#a8c8e0" stroke-width="3" opacity="{1-p*p:.2f}"/>')
    return "".join(o)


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


def steam_puffs(x, y, t, amt, s=1.0):
    if amt <= 0:
        return ""
    o = []
    for k, (dx, ph) in enumerate([(-0.5, 0), (0, 0.33), (0.5, 0.66)]):
        p = (t * 1.6 + ph) % 1
        yy = y - p * 150 * s
        rr = (16 + p * 30) * s
        o.append(f'<circle cx="{x + dx*80*s + math.sin(p*6+k)*12:.1f}" cy="{yy:.1f}" r="{rr:.1f}" fill="#f4f4f4" stroke="#bbb" stroke-width="4" opacity="{amt*(1-p)*0.9:.2f}"/>')
    return "".join(o)


def drip(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    yy = y + 130 * p * p
    return f'<path d="M{x:.1f} {yy-14:.1f} Q {x+9:.1f} {yy:.1f} {x:.1f} {yy+6:.1f} Q {x-9:.1f} {yy:.1f} {x:.1f} {yy-14:.1f}Z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p*0.5:.2f}"/>'


def heat_wave(x, y, t, op):
    if op <= 0:
        return ""
    o = []
    for k in range(3):
        q = (t * 0.8 + k / 3) % 1
        xx = x - q * 220
        yy = y - 40 * k + 20 * math.sin(q * 8)
        o.append(f'<path d="M{xx:.1f} {yy:.1f} q15 -16 30 0 t30 0 t30 0" fill="none" stroke="#ffcf7a" stroke-width="6" stroke-linecap="round" opacity="{op*math.sin(q*math.pi)*0.8:.2f}"/>')
    return "".join(o)


def spark(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = [impact(x, y, p, "#fff27a")]
    for k in range(6):
        a = math.radians(k * 60 + 15)
        d = 20 + 70 * p
        o.append(f'<line x1="{x+math.cos(a)*d*0.5:.1f}" y1="{y+math.sin(a)*d*0.5:.1f}" x2="{x+math.cos(a)*d:.1f}" y2="{y+math.sin(a)*d:.1f}" stroke="#ffd23a" stroke-width="6" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


def flames(x, y, w, h, t, seed=0):
    if h <= 1:
        return ""
    o = [f'<ellipse cx="{x:.1f}" cy="{y - h*0.4:.1f}" rx="{w*0.9:.1f}" ry="{h*1.1:.1f}" fill="url(#fireglow)"/>']
    n = max(1, int(w / 26))
    for k in range(n):
        fx = x - w / 2 + (k + 0.5) * w / n
        fh = h * (0.62 + 0.38 * math.sin(t * 11 + k * 2.1 + seed)) * (1.15 if k in (n // 2, n // 2 - 1) else 0.9)
        fw = w / n * 0.8
        o.append(f'<path d="M{fx-fw:.1f} {y:.1f} Q {fx-fw*1.1:.1f} {y-fh*0.5:.1f} {fx+6*math.sin(t*7+k):.1f} {y-fh:.1f} Q {fx+fw*1.1:.1f} {y-fh*0.5:.1f} {fx+fw:.1f} {y:.1f}Z" '
                 f'fill="#ff7a1a" stroke="#c23a0a" stroke-width="3" stroke-linejoin="round"/>'
                 f'<path d="M{fx-fw*0.55:.1f} {y:.1f} Q {fx-fw*0.55:.1f} {y-fh*0.38:.1f} {fx+3*math.sin(t*9+k):.1f} {y-fh*0.66:.1f} Q {fx+fw*0.55:.1f} {y-fh*0.38:.1f} {fx+fw*0.55:.1f} {y:.1f}Z" fill="#ffd23a"/>'
                 f'<path d="M{fx-fw*0.25:.1f} {y:.1f} Q {fx:.1f} {y-fh*0.3:.1f} {fx+fw*0.25:.1f} {y:.1f}Z" fill="#fff6c8"/>')
    return "".join(o)




EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#140c22" stop-opacity="0"/><stop offset="1" stop-color="#140c22" stop-opacity="0.42"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c4e0d4"/><stop offset="1" stop-color="#e2f1e8"/></linearGradient>'
    '<linearGradient id="nightg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141c48"/><stop offset="1" stop-color="#34407e"/></linearGradient>'
    '<linearGradient id="steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef2f6"/><stop offset="1" stop-color="#9aa6b4"/></linearGradient>'
    '<linearGradient id="steelh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#aab5c2"/><stop offset="0.5" stop-color="#f4f7fa"/><stop offset="1" stop-color="#aab5c2"/></linearGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9dfc8"/><stop offset="1" stop-color="#d4c6a8"/></linearGradient>'
    '<radialGradient id="lampglow" cx="0.5" cy="0.2" r="0.6"><stop offset="0" stop-color="#ffffff" stop-opacity="0.55"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="heatglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ff8a2a" stop-opacity="0.55"/><stop offset="1" stop-color="#ff8a2a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="canopyglow" cx="0.5" cy="0" r="0.9"><stop offset="0" stop-color="#fff6c0" stop-opacity="0.7"/><stop offset="1" stop-color="#fff6c0" stop-opacity="0"/></radialGradient>'
    '<clipPath id="winclip"><rect x="118" y="1098" width="224" height="334" rx="6"/></clipPath>'
)

MUST = "#f4c21a"
MUST_D = "#b8860a"


# ---------------------------------------------------------------- extra faces
def g_face2(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = INK
    base = mix_hex("#9466e0", "#ff6a52", red)
    lx, ly = look
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed = f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    happy_eyes = f'<path d="M-56 24 q18 -22 36 0 M20 24 q18 -22 36 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_pain = f'<path d="M-72 -26 Q -44 -34 -16 -50 M72 -26 Q 44 -34 16 -50" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    blush = '<ellipse cx="-74" cy="52" rx="17" ry="9" fill="#ff7fa0" opacity="0.55"/><ellipse cx="74" cy="52" rx="17" ry="9" fill="#ff7fa0" opacity="0.55"/>'
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    if kind == "ouch":
        o.append(cover + f'<path d="M-58 2 l30 14 l-30 14 M58 2 l-30 14 l30 14" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 + brows_pain + f'<rect x="-46" y="56" width="92" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-44 73 h88 M-16 58 v30 M14 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "laugh":
        j = 4 * math.sin(t * 34)
        o.append(cover + happy_eyes + brows_up + blush +
                 f'<path d="M-46 {50+j*0.3:.1f} Q 0 {128+j:.1f} 46 {50+j*0.3:.1f} Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-22 {92+j*0.7:.1f} q22 -16 44 0 q-22 14 -44 0z" fill="#ff6a7a"/>')
    elif kind == "chew":
        k = math.sin(t * 15)
        o.append(cover + closed + brows_up + blush +
                 f'<ellipse cx="-62" cy="{62-4*k:.1f}" rx="{20+5*k:.1f}" ry="{16+4*k:.1f}" fill="{base}" stroke="{ink}" stroke-width="5" opacity="0.9"/>'
                 f'<ellipse cx="62" cy="{62+4*k:.1f}" rx="{20-5*k:.1f}" ry="{16-4*k:.1f}" fill="{base}" stroke="{ink}" stroke-width="5" opacity="0.9"/>'
                 f'<path d="M-24 {70+5*k:.1f} q12 {-8-4*k:.1f} 24 0 t24 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "chomp":
        o.append(f'<ellipse cx="-38" cy="14" rx="23" ry="27" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="14" rx="23" ry="27" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*6:.1f}" cy="{14+ly*6:.1f}" r="7" fill="{ink}"/><circle cx="{36+lx*6:.1f}" cy="{14+ly*6:.1f}" r="7" fill="{ink}"/>' + brows_up +
                 f'<ellipse cx="-60" cy="66" rx="24" ry="20" fill="{base}" stroke="{ink}" stroke-width="5"/><ellipse cx="60" cy="66" rx="24" ry="20" fill="{base}" stroke="{ink}" stroke-width="5"/>'
                 f'<path d="M-30 80 q30 10 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "lick":
        q = math.sin(t * 9)
        o.append(cover + closed + brows_up + blush +
                 f'<path d="M-28 66 q30 26 60 -2" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 f'<path d="M18 72 Q 46 {92+6*q:.1f} 70 {60+8*q:.1f} Q 76 {44+8*q:.1f} 62 {46+6*q:.1f} Q 44 {60:.1f} 26 66Z" fill="#ff6a7a" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M40 74 q10 -4 18 -14" stroke="#c83a52" stroke-width="3" fill="none"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M20 20 q18 -16 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -44 Q -44 -58 -16 -44 M72 -26 Q 44 -18 16 -10" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-34 62 q36 30 70 -8" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>' + blush)
    elif kind == "blow":
        o.append(f'<path d="M-60 16 h44 v-24 h-44z M16 16 h44 v-24 h-44z" fill="{base}"/>'
                 f'<path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>' + brows_pain +
                 f'<ellipse cx="22" cy="76" rx="12" ry="14" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>'
                 '<ellipse cx="66" cy="58" rx="22" ry="17" fill="#9466e0" stroke="#1a0a2e" stroke-width="5"/>')
    elif kind == "flatup":
        o.append(f'<path d="M-60 6 h44 v-24 h-44z M16 6 h44 v-24 h-44z" fill="{base}"/>'
                 f'<path d="M-58 4 h40 M18 4 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-72 -34 Q -44 -26 -16 -18 M72 -34 Q 44 -26 16 -18" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 74 h60" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    else:
        o.append('</g>')
        return g_face(x, y, s, rot, sx, sy, kind, t, look, red)
    o.append('</g>')
    return "".join(o)


def n_face2(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    if kind == "blow":
        o.append(f'<path d="M-22 -4 h14 M8 -4 h14" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-24 -18 l12 -5 M24 -18 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="-8" cy="15" rx="4.5" ry="5.5" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>'
                 '<ellipse cx="-24" cy="12" rx="9" ry="7" fill="#ffd23c" stroke="#3d2a12" stroke-width="2"/>' + cheeks)
    elif kind == "flat":
        o.append(f'<path d="M-21 -3 h14 M7 -3 h14" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-22 -14 h14 M8 -14 h14" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-8 15 h16" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks)
    elif kind == "joy":
        j = 1.5 * math.sin(t * 34)
        o.append(f'<path d="M-21 -2 q7 -10 14 0 M7 -2 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-13 {7+j*0.3:.1f} q13 {20+j:.1f} 26 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>' + cheeks)
    elif kind == "gape":   # looking up, mouth wide open
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.2" fill="#fff"/>'
                 f'<ellipse cx="0" cy="17" rx="11" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/><ellipse cx="0" cy="22" rx="6" ry="4" fill="#ff6a7a"/>' + cheeks)
    else:
        o.append('</g>')
        return n_face(x, y, r, rot, sx, sy, kind, t, look)
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- props
def hotdog(x, y, rot, ph, s=1.0, blur=0.0, sizzle=0.0, cut=1.0):
    """sausage lying left-right; ph = roll phase (rev); cut = visible fraction (for slurp)."""
    L = 75 * cut
    cid = f"hd{int(x*7+y*3)%9973}"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    o.append(f'<clipPath id="{cid}"><rect x="{-L:.1f}" y="-17" width="{2*L:.1f}" height="34" rx="17"/></clipPath>')
    o.append(f'<rect x="{-L-4:.1f}" y="-6" width="8" height="12" rx="4" fill="#a8432a" stroke="{OL}" stroke-width="3"/>' if cut > 0.95 else "")
    o.append(f'<rect x="{L-4:.1f}" y="-6" width="8" height="12" rx="4" fill="#a8432a" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<g clip-path="url(#{cid})"><rect x="{-L-2:.1f}" y="-18" width="{2*L+4:.1f}" height="36" fill="#d2603c"/>'
             f'<rect x="{-L-2:.1f}" y="4" width="{2*L+4:.1f}" height="16" fill="#a9432a"/>')
    if blur < 0.6:
        off = (ph * 40) % 40
        for k in range(-4, 5):
            for row in (-1, 0, 1):
                yy = (row * 40 + off) - 20
                if -26 < yy < 26:
                    xx = k * 18
                    o.append(f'<path d="M{xx-6:.1f} {yy+5:.1f} l12 -10" stroke="#6a2414" stroke-width="5" stroke-linecap="round" opacity="{0.75*(1-blur):.2f}"/>')
    if blur > 0.2:
        for k in range(4):
            yy = -12 + k * 8
            o.append(f'<path d="M{-L+8:.1f} {yy:.1f} H{L-8:.1f}" stroke="#ffb08a" stroke-width="3" opacity="{0.6*blur:.2f}"/>')
    o.append(f'<ellipse cx="{-L*0.25:.1f}" cy="-9" rx="{L*0.45:.1f}" ry="4" fill="#ffd0b4" opacity="0.55"/></g>')
    o.append(f'<rect x="{-L:.1f}" y="-17" width="{2*L:.1f}" height="34" rx="17" fill="none" stroke="{OL}" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def bun(x, y, rot, s=1.0, open_=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    o.append(f'<path d="M-82 4 Q -86 30 -60 32 H60 Q 86 30 82 4 Z" fill="#d88c3e" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M-80 4 Q -84 -30 -40 -30 H40 Q 84 -30 80 4 Q 0 {16+10*open_:.1f} -80 4Z" fill="#eaa458" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append('<path d="M-50 -18 q30 -8 70 -4" stroke="#ffd59a" stroke-width="6" fill="none" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def bag(x, y, rot, col, s=1.0, icon="#ffd23a"):
    """chip bag, (x,y) = bottom centre."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    o.append(f'<path d="M-24 -70 l6 -5 l6 5 l6 -5 l6 5 l6 -5 l6 5 l6 -5 l6 5 Q 30 -36 24 0 l-6 5 l-6 -5 l-6 5 l-6 -5 l-6 5 l-6 -5 l-6 5 l-6 -5 Q -30 -36 -24 -70Z" '
             f'fill="{col}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    o.append(f'<circle cx="0" cy="-34" r="13" fill="#fff" stroke="{OL}" stroke-width="3"/><circle cx="0" cy="-34" r="8" fill="{icon}"/>'
             '<circle cx="-3" cy="-36" r="1.8" fill="#c88a10"/><circle cx="3" cy="-31" r="1.8" fill="#c88a10"/>')
    o.append('<path d="M-14 -60 q-4 22 0 46" stroke="#fff" stroke-width="5" opacity="0.4" fill="none" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def bottle(x, y, col, rot=0.0, s=1.0, squeeze=0.0):
    """squeeze bottle, (x,y) = bottom centre (local up = -y)."""
    sq = 1 - 0.18 * squeeze
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    o.append(f'<path d="M{-13*sq:.1f} 0 Q {-15*sq:.1f} -40 {-11:.1f} -62 H11 Q {15*sq:.1f} -40 {13*sq:.1f} 0Z" fill="{col}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    o.append(f'<path d="M-9 -62 H9 L4 -80 H-4Z" fill="#f4f4f4" stroke="{OL}" stroke-width="3.5" stroke-linejoin="round"/>'
             f'<rect x="-2" y="-94" width="4" height="15" fill="#f4f4f4" stroke="{OL}" stroke-width="2.5"/>')
    o.append('<path d="M-6 -52 q-3 18 0 40" stroke="#fff" stroke-width="4" opacity="0.45" fill="none" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def knob_svg(t):
    o = []
    # dial marks: green / yellow / red
    for ang, c in ((-70, "#5fd36a"), (-20, "#ffd23a"), (35, "#ff9a2a"), (125, "#e8453a")):
        a = math.radians(ang - 90)
        o.append(f'<circle cx="{KX+25*math.cos(a):.1f}" cy="{KY+25*math.sin(a):.1f}" r="4.5" fill="{c}" stroke="{OL}" stroke-width="2"/>')
    if t < T_SNAP:
        a = knob_angle(t)
        o.append(f'<g transform="translate({KX} {KY}) rotate({a:.1f})"><circle r="16" fill="#2a2a34" stroke="{OL}" stroke-width="4"/>'
                 '<rect x="-3" y="-15" width="6" height="12" rx="2" fill="#fff"/><circle cx="-5" cy="-6" r="3" fill="#5a5a6a"/></g>')
    else:
        o.append(f'<rect x="{KX-4}" y="{KY-4}" width="8" height="8" fill="#8a94a2" stroke="{OL}" stroke-width="2.5"/>')
    return "".join(o)


def knob_loose(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><circle r="16" fill="#2a2a34" stroke="{OL}" stroke-width="4"/>'
            '<rect x="-3" y="-15" width="6" height="12" rx="2" fill="#fff"/></g>')


# ---------------------------------------------------------------- room
def floor_svg():
    o = [f'<rect x="-300" y="{FLOOR}" width="1700" height="700" fill="url(#floorg)"/>']
    vx, vy = 540, 900
    rows = [FLOOR, 1700, 1760, 1850, 1980, 2160, 2400]
    for i in range(len(rows) - 1):
        y0, y1 = rows[i], rows[i + 1]
        for j in range(-12, 13):
            if (i + j) % 2:
                continue
            def xat(xx, yy):
                return vx + (xx - vx) * (yy - vy) / (FLOOR - vy)
            xa, xb = j * 110 + 540 - 55, j * 110 + 540 + 55
            o.append(f'<path d="M{xat(xa,y0):.1f} {y0} L{xat(xb,y0):.1f} {y0} L{xat(xb,y1):.1f} {y1} L{xat(xa,y1):.1f} {y1}Z" fill="#cbbd9e" opacity="0.55"/>')
    o.append(f'<rect x="-300" y="{FLOOR-22}" width="1700" height="24" fill="#7f9a8e" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def window_svg(t):
    o = [f'<rect x="106" y="1086" width="248" height="358" rx="10" fill="#e8eef2" stroke="{OL}" stroke-width="6"/>']
    o.append('<g clip-path="url(#winclip)"><rect x="110" y="1090" width="240" height="350" fill="url(#nightg)"/>')
    for (sx, sy) in ((140, 1120), (200, 1108), (300, 1132), (318, 1104), (166, 1150)):
        o.append(f'<circle cx="{sx}" cy="{sy}" r="2.6" fill="#fff" opacity="{0.6+0.4*math.sin(t*3+sx):.2f}"/>')
    o.append('<circle cx="292" cy="1150" r="16" fill="#fff6d0"/><circle cx="300" cy="1145" r="14" fill="url(#nightg)"/>')
    # canopy + light + pump
    o.append(f'<rect x="96" y="1196" width="270" height="24" fill="#e8453a" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="96" y="1214" width="270" height="8" fill="#f2f2f2"/>'
             '<path d="M110 1222 L350 1222 L380 1440 L80 1440Z" fill="url(#canopyglow)"/>'
             f'<rect x="224" y="1222" width="14" height="210" fill="#c8ccd4" stroke="{OL}" stroke-width="3"/>'
             f'<rect x="150" y="1318" width="58" height="96" rx="6" fill="#e8453a" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="160" y="1330" width="38" height="22" rx="3" fill="#1a2a1e" stroke="{OL}" stroke-width="2.5"/>'
             f'<rect x="164" y="1335" width="{12+10*abs(math.sin(t*1.3)):.1f}" height="5" fill="#5fe08a"/>'
             f'<path d="M206 1360 q22 4 20 40" fill="none" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="96" y="1412" width="270" height="30" fill="#3a3a48"/><path d="M96 1426 h270" stroke="#ffd23a" stroke-width="3" stroke-dasharray="20 18"/>')
    o.append('</g>')
    o.append(f'<path d="M230 1090 V1440 M110 1265 H350" stroke="#e8eef2" stroke-width="10"/><path d="M230 1090 V1440 M110 1265 H350" stroke="{OL}" stroke-width="3" opacity="0.4"/>')
    o.append('<path d="M128 1300 l40 -60 M146 1310 l50 -76" stroke="#fff" stroke-width="7" opacity="0.18" stroke-linecap="round"/>')
    return "".join(o)


SHELF_BAGS = []
_cols = ["#ff8a2a", "#e8453a", "#3a8ae8", "#5fbf5a", "#b45ae0"]
for si, sy in enumerate(SHELVES):
    for k in range(5):
        SHELF_BAGS.append((SHX0 + 30 + k * 50, sy, _cols[(k + si * 2) % 5], si * 5 + k))
FALLEN = {5, 6, 7, 8, 9, 1, 3}
# landing spots (x, y bottom, rot)
LAND = {5: (360, CTOP, -20), 6: (700, CTOP, 15), 7: (470, GROUND + 10, 80), 8: (950, GROUND + 6, -70), 9: (180, GROUND + 8, 95),
        1: (140, GROUND + 12, -100), 3: (900, GROUND + 14, 60)}


def bag_fall_pos(i, t):
    x0, y0 = SHELF_BAGS[i][0], SHELF_BAGS[i][1]
    tx, ty, tr = LAND[i]
    t0 = T_CRASH + 0.02 * (i % 5) + (0.08 if i < 5 else 0)
    d = 0.55 + 0.05 * (i % 3)
    p = seg(t, t0, t0 + d)
    x, y = arcp(p, (x0, y0), (tx, ty), 150 + 30 * (i % 2))
    rot = lerp(0, tr + 360 * (1 if i % 2 else -1), eout(p))
    s = lerp(1.0, 1.25, p)
    return x, y, rot, s, p


def shelf_svg(t):
    o = [f'<rect x="{SHX0}" y="1120" width="{SHX1-SHX0}" height="460" fill="#5a6c8a" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="{SHX0+10}" y="1150" width="{SHX1-SHX0-20}" height="420" fill="#4a5a76"/>'
         f'<rect x="{SHX0-8}" y="1104" width="{SHX1-SHX0+16}" height="36" rx="6" fill="#e8453a" stroke="{OL}" stroke-width="5"/>'
         f'<g transform="translate({(SHX0+SHX1)/2} 1122)">{bag(0, 14, 0, "#ffd23a", 0.36, "#ff8a2a")}</g>']
    shake = 0
    if T_CRASH <= t < T_CRASH + 0.5:
        shake = 5 * (1 - seg(t, T_CRASH, T_CRASH + 0.5)) * math.sin(t * 80)
    for (bx, sy, col, i) in SHELF_BAGS:
        if i in FALLEN and t >= T_CRASH:
            continue
        o.append(bag(bx + shake, sy, shake * 0.8, col))
    for sy in SHELVES:
        o.append(f'<rect x="{SHX0-4}" y="{sy}" width="{SHX1-SHX0+8}" height="14" fill="#c8d2de" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def slushie_svg(t):
    o = [f'<rect x="720" y="1470" width="320" height="{FLOOR-1470}" fill="#4a5d7a" stroke="{OL}" stroke-width="5"/>'
         f'<rect x="712" y="1460" width="336" height="18" rx="4" fill="#dfe5ec" stroke="{OL}" stroke-width="4"/>']
    o.append(f'<rect x="{SLX0}" y="1386" width="{SLX1-SLX0}" height="76" rx="8" fill="#e8453a" stroke="{OL}" stroke-width="5"/>')
    for k, (x0, col, colh) in enumerate(((SLX0 + 8, "#3fa8ff", "#8fd0ff"), (SLX0 + 94, "#ff4a6a", "#ff9aaa"))):
        o.append(f'<rect x="{x0}" y="1250" width="78" height="140" rx="20" fill="#eaf6ff" fill-opacity="0.55" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<path d="M{x0+4} 1300 Q {x0+39} {1292+6*math.sin(t*3+k)} {x0+74} 1300 V1372 Q {x0+74} 1386 {x0+60} 1386 H{x0+18} Q {x0+4} 1386 {x0+4} 1372Z" fill="{col}"/>')
        a = t * 4 + k
        o.append(f'<path d="M{x0+39+24*math.cos(a):.1f} {1340+8*math.sin(a):.1f} L{x0+39-24*math.cos(a):.1f} {1340-8*math.sin(a):.1f}" stroke="{colh}" stroke-width="6" stroke-linecap="round"/>')
        o.append(f'<path d="M{x0+14} 1264 q-4 50 4 100" stroke="#fff" stroke-width="6" opacity="0.5" fill="none" stroke-linecap="round"/>')
        o.append(f'<rect x="{x0+30}" y="1392" width="18" height="22" fill="#2a2a34" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<rect x="{SLX0-6}" y="1236" width="{SLX1-SLX0+12}" height="20" rx="8" fill="#dfe5ec" stroke="{OL}" stroke-width="5"/>')
    # cup stack
    o.append(f'<path d="M962 1460 L968 1376 H1004 L1010 1460Z" fill="#ffffff" stroke="{OL}" stroke-width="4"/><path d="M966 1400 H1006 M965 1420 H1007 M964 1440 H1008" stroke="#c8d2de" stroke-width="3"/>')
    return "".join(o)


def lamp_ang(t):
    if t < T_LAMP:
        return 0.0
    k = t - T_LAMP
    return 9 * math.exp(-k * 1.4) * math.sin(k * 7.5)


def lamp_svg(t):
    a = lamp_ang(t)
    o = [f'<g transform="rotate({a:.2f} 540 600)">']
    o.append(f'<path d="M430 600 V{LAMPY} M650 600 V{LAMPY}" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M380 {LAMPY+28} L700 {LAMPY+28} L860 {LAMPY+380} L220 {LAMPY+380}Z" fill="url(#lampglow)" opacity="0.6"/>')
    o.append(f'<rect x="400" y="{LAMPY}" width="280" height="30" rx="8" fill="#dfe5ec" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="412" y="{LAMPY+20}" width="256" height="12" rx="6" fill="#fffef0" stroke="{OL}" stroke-width="3"/>')
    o.append('</g>')
    return "".join(o)


def wall_svg(t):
    o = [f'<rect x="-300" y="300" width="1700" height="{FLOOR-300}" fill="url(#wallg)"/>']
    for x in range(-200, 1400, 160):
        o.append(f'<path d="M{x} 1040 V{FLOOR-22}" stroke="#b4d2c6" stroke-width="3"/>')
    o.append(f'<rect x="-300" y="990" width="1700" height="30" fill="#e8453a"/><rect x="-300" y="1020" width="1700" height="14" fill="#3a6ab8"/>')
    o.append(f'<path d="M-300 990 H1400 M-300 1034 H1400" stroke="{OL}" stroke-width="4" opacity="0.6"/>')
    return "".join(o)


def counter_svg():
    o = [f'<rect x="{C0}" y="{CTOP+14}" width="{C1-C0}" height="{GROUND-CTOP-10}" fill="#2f6fb8" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{C0+3}" y="{CTOP+48}" width="{C1-C0-6}" height="16" fill="#ffd23a"/>',
         f'<rect x="{C0+3}" y="{GROUND-14}" width="{C1-C0-6}" height="12" fill="#22508a"/>',
         f'<rect x="{C0-10}" y="{CTOP}" width="{C1-C0+20}" height="18" rx="5" fill="#eef2f6" stroke="{OL}" stroke-width="5"/>']
    return "".join(o)


def grill_svg(t, ph):
    sp = speed(t)
    vib = 0.0
    if t >= T_SNAP:
        vib = 2.2 * math.sin(t * 95)
    o = [f'<g transform="translate({vib:.2f} {vib*0.5:.2f})">']
    o.append(f'<ellipse cx="540" cy="{DB+20}" rx="{130 + 6*math.sin(t*5)}" ry="44" fill="url(#heatglow)" opacity="{min(1, 0.6 + sp/40):.2f}"/>')
    # body
    o.append(f'<rect x="{GL0-6}" y="{GB1-4}" width="20" height="8" rx="3" fill="#5a6472"/><rect x="{GL1-14}" y="{GB1-4}" width="20" height="8" rx="3" fill="#5a6472"/>')
    o.append(f'<rect x="{GL0}" y="{DF}" width="{GL1-GL0}" height="{GB1-DF-4}" rx="6" fill="url(#steel)" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{GL0+12} {DF+10} H{GL1-12}" stroke="#ffffff" stroke-width="4" opacity="0.7"/>')
    lit = 1.0 if t < T_SNAP else (0.5 + 0.5 * math.sin(t * 40))
    o.append(f'<circle cx="{GL1-26}" cy="{KY}" r="7" fill="#ff3a2a" stroke="{OL}" stroke-width="3" opacity="{0.4+0.6*lit:.2f}"/>')
    o.append(knob_svg(t))
    # deck (perspective tray)
    o.append(f'<path d="M{GL0+14} {DB} L{GL1-14} {DB} L{GL1} {DF} L{GL0} {DF}Z" fill="#3a3f4a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    n = 5
    for k in range(n):
        q = (k + 0.5) / n
        yy = lerp(DB + 4, DF - 4, q)
        inset = lerp(18, 6, q)
        h = lerp(6, 9, q)
        o.append(f'<rect x="{GL0+inset:.1f}" y="{yy-h/2:.1f}" width="{GL1-GL0-2*inset:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="url(#steelh)" stroke="#5a6472" stroke-width="1.5"/>')
        # shimmer ticks rotating
        m = int(ph * 6 + k * 0.5)
        for j in range(8):
            if (j + m) % 2:
                continue
            xx = GL0 + inset + 10 + j * (GL1 - GL0 - 2 * inset - 20) / 7
            o.append(f'<path d="M{xx:.1f} {yy-h/2+1:.1f} l4 {h-2:.1f}" stroke="#7a8492" stroke-width="2" opacity="{min(0.9, 0.3 + sp/12):.2f}"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- hot dog state
def hd_state(t):
    """returns (x, y, rot, layer, blur, vis, cut)."""
    sp = speed(t)
    blur = cl((sp - 4) / 10)
    if t < T_SNAP + 0.3:
        return HDX, HDY, 0.0, "grill", blur, True, 1.0
    if t < T_LAUNCH:
        p = seg(t, T_SNAP + 0.3, T_LAUNCH)
        j = 3 * math.sin(t * 90)
        return HDX + j, HDY - 16 * eio(p) + j * 0.6, 4 * math.sin(t * 60), "grill", blur, True, 1.0
    if t < T_LAMP:
        p = seg(t, T_LAUNCH, T_LAMP)
        return HDX, lerp(HDY - 16, LAMPY + 46, eout(p)), 900 * p, "air", 0.4, True, 1.0
    if t < T_SLUSH:
        p = seg(t, T_LAMP, T_SLUSH)
        x, y = arcp(p, (HDX, LAMPY + 46), (850, 1222), 40)
        return x, y, 900 + 700 * p, "air", 0.3, True, 1.0
    if t < T_HEAD:
        p = seg(t, T_SLUSH, T_HEAD)
        x, y = arcp(p, (850, 1222), (610, NY - NR - 14), 230)
        return x, y, 1600 + 520 * p, "air", 0.2, True, 1.0
    if t < T_CHOMP:
        p = seg(t, T_HEAD, T_CHOMP)
        x, y = arcp(p, (610, NY - NR - 14), (GXF + 64, GY + 70), 200)
        return x, y, lerp(2120, 2160, p), "air", 0.1, True, 1.0
    if t < T_SLURP1:
        cut = 1.0 if t < T_SLURP0 else 1 - eio(seg(t, T_SLURP0, T_SLURP1))
        return GXF + 50 + 70 * cut, GY + 74, 0.0, "mouth", 0.0, cut > 0.02, max(0.02, 0.55 * cut)
    return 0, 0, 0, "none", 0, False, 0


GXF = 360.0      # Grumpo's final x
NXF = 610.0      # Nibbo's final x


# ---------------------------------------------------------------- characters
def g_state(t):
    s = dict(x=GX0, y=GY, rot=0.0, sx=1.0, sy=1.0, face=None, ex="grumpy", look=(0, 0), red=0.0, steam=0.0,
             stars=False, scale=1.0, layer="front", vis=True, hands=None, burn=0.0, bunhand=None, hat=False, mustard=0.0, blob=0.0)
    x, y = GX0, GY
    rest = lambda xx, yy: [(xx - 118, yy + 52), (xx + 118, yy + 52)]
    if t < T_IN:
        x = lerp(GX0 - 150, GX0, eout(seg(t, 0, T_IN)))
    s["sx"], s["sy"] = squash(t, T_IN, 0.3, 0.16)
    hands = rest(x, y)
    if t < T_SLAP:
        s["ex"], s["look"] = "angry", (1, -0.4)
        p = eout(seg(t, 0.3, T_SLAP))
        hands[1] = (lerp(x + 118, 500, p), lerp(y + 52, HDY - 4, p))
    elif t < T_BLOW0:
        p = eout(seg(t, T_SLAP + 0.06, T_SLAP + 0.2))
        hands[1] = (lerp(500, 360, p), lerp(HDY - 4, 1560, p))
        s["face"] = "ouch"
        s["burn"] = 1.0
        s["red"] = 0.35 * (1 - seg(t, T_SLAP + 0.1, T_BLOW0))
        s["rot"] = 6 * math.sin(t * 40) * (1 - seg(t, T_SLAP, T_BLOW0))
    elif t < T_BLOW1:
        s["face"] = "blow"
        s["burn"] = 1 - seg(t, T_BLOW0, T_BLOW1)
        hands[1] = (x + 86 + 4 * math.sin(t * 50), y + 52 + 6 * math.sin(t * 37))
    elif t < T_BAG:
        s["ex"], s["look"] = "angry", (1, 0)
        p = eio(seg(t, T_BLOW1, T_BLOW1 + 0.15))
        hands[1] = (lerp(x + 86, x + 118, p), y + 52)
    elif t < T_SMUG:
        s["ex"], s["look"] = "suspicious", (1, 0.4)
        p = eio(seg(t, T_BAG, T_BUNOUT))
        q = eio(seg(t, T_BUNOUT, T_SMUG))
        hx = lerp(lerp(x + 118, BAGX, p), BAGX - 14, q)
        hy = lerp(lerp(y + 52, 1548, p), 1470, q)
        hands[1] = (hx, hy)
        if t >= T_BUNOUT:
            s["bunhand"] = (hx + 14, hy - 4, -10 * q, 0.62)
    elif t < T_FLICK:
        s["ex"] = "smug"
        s["look"] = (1, 0) if t < T_SCOOP0 else (1, -0.2)
        p = eio(seg(t, T_SCOOP0, T_SCOOP1))
        x = lerp(GX0, GX0 + 24, p)
        hx, hy = lerp(BAGX - 14, HDX - 62, p), lerp(1470, HDY - 10, p)
        hands = rest(x, y)
        hands[1] = (hx, hy)
        s["bunhand"] = (hx + 16, hy, lerp(-10, 0, p), 0.62)
    elif t < T_BUNLAND:
        p = eout(seg(t, T_FLICK, T_FLICK + 0.45))
        x = GX0 + 24 * (1 - seg(t, T_FLICK, T_BUNLAND))
        s["rot"] = 360 * p
        s["face"] = "chomp" if t < T_FLICK + 0.5 else "flatup"
        s["look"] = (0, -1)
        hands = rest(x, y)
        q = eout(seg(t, T_FLICK, T_FLICK + 0.15))
        hands[1] = (lerp(HDX - 62, x + 130, q), lerp(HDY - 10, y + 10, q))
    elif t < T_GRILLHOP0:
        s["face"] = "flatup"
        s["hat"] = True
        s["sx"], s["sy"] = squash(t, T_BUNLAND, 0.25, 0.12)
    elif t < T_GKNOB0:
        s["ex"], s["look"] = "suspicious", (1, -0.7)
    elif t < T_KNOB2 + 0.3:
        s["ex"] = "angry" if t < T_KNOB2 else "smug"
        s["look"] = (1, -0.5)
        p = eio(seg(t, T_GKNOB0, T_KNOB2 - 0.04))
        q = eio(seg(t, T_KNOB2 + 0.1, T_KNOB2 + 0.3))
        x = lerp(GX0, GX0 + 40, p) - 40 * q
        hands = rest(x, y)
        hx, hy = lerp(x + 118, KX - 14, p), lerp(y + 52, KY + 4, p)
        hands[1] = (lerp(hx, x + 118, q), lerp(hy, y + 52, q))
    elif t < T_GLAUGH0:
        s["ex"], s["look"] = "smug", (0.6, -1)
    elif t < T_GLAUGH1:
        s["face"] = "laugh"
        s["sy"] = 1 + 0.045 * math.sin(t * 34)
        s["sx"] = 1 - 0.03 * math.sin(t * 34)
        hands = [(x - 64, y + 84), (x + 64, y + 84)]
    elif t < T_SNEAK0:
        s["ex"], s["look"] = "smug", (1, -0.3)
    elif t < T_SNAP:
        s["ex"], s["look"] = "smug", (1, -0.4)
        p = eio(seg(t, T_SNEAK0, T_SNEAK1))
        x = lerp(GX0, GX0 + 30, p)
        hands = rest(x, y)
        hands[1] = (lerp(x + 118, HDX - 66, p), lerp(y + 52, HDY + 2, p))
    elif t < T_LAUNCH:
        x = GX0 + 30
        hands = rest(x, y)
        if t < T_SNAP + 0.15:
            hands[1] = (HDX - 66, HDY + 2)
            s["ex"], s["look"] = "smug", (1, -0.4)
        else:
            p = eout(seg(t, T_SNAP + 0.15, T_SNAP + 0.35))
            hands[1] = (lerp(HDX - 66, x + 130, p), lerp(HDY + 2, y + 20, p))
            s["face"] = "dread" if t > T_SNAP + 0.4 else None
            s["ex"] = "shock"
            s["look"] = (1, -0.5)
            x -= 10 * p
            hands = [hands[0], hands[1]]
            s["rot"] = 1.5 * math.sin(t * 50)
    elif t < T_SLUSH:
        x = GX0 + 20
        s["ex"] = "shock"
        s["look"] = (0.3, -1) if t < T_LAMP else (1, -1)
        hands = rest(x, y)
    elif t < T_HEAD:
        s["ex"] = "shock"
        s["look"] = (0.6, -1)
        if t < T_BUMP:
            p = eio(seg(t, T_SLUSH, T_RUN1))
            x = lerp(GX0 + 20, 420, p)
        else:
            p = eout(seg(t, T_BUMP, T_BUMP + 0.22))
            x = lerp(420, GXF, p)
            s["rot"] = -12 * math.sin(math.pi * p)
            s["sx"], s["sy"] = squash(t, T_BUMP, 0.25, 0.14)
        hands = rest(x, y)
        hands = [(x - 120, y - 10), (x + 120, y - 10)]
    elif t < T_CHOMP:
        x = GXF
        s["ex"] = "shock"
        p = seg(t, T_HEAD, T_CHOMP)
        s["look"] = (lerp(1, 0.6, p), lerp(-1, -0.3, p))
        hands = [(x - 120, y - 10), (x + 120, y - 10)]
    elif t < T_GULP:
        x = GXF
        s["face"] = "chomp"
        s["look"] = (0, 0)
        s["sx"], s["sy"] = squash(t, T_CHOMP, 0.25, 0.16)
        hands = rest(x, y)
    else:
        x = GXF
        hands = rest(x, y)
        a, b = squash(t, T_GULP, 0.3, -0.12)
        s["sx"], s["sy"] = a, b
        if t < T_LICK0:
            s["face"] = "chew"
            s["rot"] = 3 * math.sin(t * 2.5)
            hands = [(x - 64, y + 84), (x + 64, y + 84)]
        elif t < T_LICK1:
            s["face"] = "lick"
            hands = [(x - 64, y + 84), (x + 64, y + 84)]
        elif t < T_WINK:
            s["face"] = "chew"
            hands = [(x - 64, y + 84), (x + 64, y + 84)]
        else:
            s["face"] = "wink"
            hands = [(x - 64, y + 84), (x + 118, y + 20)]
    s["x"], s["y"], s["hands"] = x, y, hands
    if t >= T_BUNLAND:
        s["hat"] = True
    s["mustard"] = seg(t, T_SQ0 + 0.05, T_SQ1)
    s["blob"] = seg(t, T_SQ0 + 0.3, T_SQ0 + 0.45) * (1 - seg(t, T_LICK0 + 0.15, T_LICK0 + 0.35))
    return s


def n_state(t):
    s = dict(x=NX0, y=NY, rot=0.0, sx=1.0, sy=1.0, face=None, ex="happy", look=(0, 0), stars=False, scale=1.0,
             layer="front", vis=True, hands=None, burn=0.0, baghat=False, knob=None, bottle=None, squeeze=0.0)
    x, y = NX0, NY
    rest = lambda xx, yy: [(xx - 104, yy + 46), (xx + 104, yy + 46)]
    if t < T_IN:
        x = lerp(NX0 + 150, NX0, eout(seg(t, 0, T_IN)))
    s["sx"], s["sy"] = squash(t, T_IN + 0.02, 0.3, 0.18)
    hands = rest(x, y)
    if t < T_SLAP:
        s["face"], s["look"] = "frown", (-1, -0.4)
        p = eout(seg(t, 0.3, T_SLAP))
        hands[0] = (lerp(x - 104, 580, p), lerp(y + 46, HDY - 4, p))
    elif t < T_BLOW0:
        p = eout(seg(t, T_SLAP + 0.06, T_SLAP + 0.2))
        hands[0] = (lerp(580, 720, p), lerp(HDY - 4, 1560, p))
        s["face"] = "strain"
        s["burn"] = 1.0
        s["rot"] = -6 * math.sin(t * 43) * (1 - seg(t, T_SLAP, T_BLOW0))
    elif t < T_BLOW1:
        s["face"] = "blow"
        s["burn"] = 1 - seg(t, T_BLOW0, T_BLOW1)
        hands[0] = (x - 74 + 4 * math.sin(t * 47), y + 36 + 5 * math.sin(t * 33))
    elif t < T_NSEE:
        s["face"], s["look"] = "frown", (-1, 0.1 if t > T_BAG else 0)
    elif t < T_NHOP1:
        s["face"] = "wow" if t < T_NHOP0 + 0.05 else "sly"
        p = seg(t, T_NHOP0, T_NHOP1)
        x, y = arcp(eio(p), (NX0, NY), (650, NY), 90)
        hands = rest(x, y)
        s["sx"], s["sy"] = squash(t, T_NHOP1, 0.22, 0.14)
    elif t < T_GRILLHOP0:
        x = 650
        s["face"] = "sly"
        s["look"] = (-1, -0.3)
        hands = rest(x, y)
        if t < T_FLICK + 0.1:
            p = eout(seg(t, T_NHOP1, T_KNOB1 - 0.02))
            q = seg(t, T_KNOB1 - 0.02, T_KNOB1 + 0.1)
            a = math.radians(lerp(-70, -20, eout(q)) - 90 + 180)
            kx, ky = KX + 14 * math.cos(a), KY + 14 * math.sin(a)
            hands[0] = (lerp(x - 104, kx, p), lerp(y + 46, ky, p))
        elif t < T_LAUGH0:
            p = eio(seg(t, T_FLICK + 0.1, T_FLICK + 0.3))
            hands[0] = (lerp(KX + 14, x - 104, p), lerp(KY, y + 46, p))
            s["face"], s["look"] = "wow", (-1, -0.6)
        else:
            s["face"] = "joy"
            s["sy"] = 1 + 0.06 * math.sin(t * 34)
            s["rot"] = 4 * math.sin(t * 17)
            hands = [(x - 56, y + 76), (x + 56, y + 76)]
    elif t < T_FLING:
        if t < T_GRILLHOP1:
            p = seg(t, T_GRILLHOP0, T_GRILLHOP1)
            x, y = arcp(eio(p), (650, NY), (592, DB - NR + 14), 170)
            s["layer"] = "front" if p < 0.55 else "grill"
            s["face"] = "sly"
            hands = rest(x, y)
        else:
            x, y = 592, DB - NR + 14
            s["layer"] = "grill"
            if t < T_KNOB2:
                bob = abs(math.sin(t * 30))
                y -= 8 * bob
                x += 3 * math.sin(t * 15)
                s["face"] = "oops"
                s["look"] = (-1, 1)
                hands = [(HDX + 10 + 6 * math.sin(t * 30), HDY - 14), (HDX + 44, HDY - 10 + 4 * math.sin(t * 30 + 1))]
            else:
                p = seg(t, T_KNOB2, T_FLING)
                s["rot"] = -(p ** 1.6) * 1400
                x += 6 * math.sin(t * 70)
                y -= 10 * abs(math.sin(t * 40))
                s["face"] = "dizzy"
                hands = [(x - 100, y + 30), (x + 100, y + 30)]
    elif t < T_CRASH:
        p = seg(t, T_FLING, T_CRASH)
        x, y = arcp(eout(p), (592, DB - NR + 14), (560, 1296), 220)
        s["scale"] = lerp(1, 0.8, p)
        s["rot"] = -1400 - 600 * p
        s["face"] = "dizzy"
        s["layer"] = "grill"
        hands = [(x - 100, y - 30), (x + 100, y - 30)]
    elif t < T_SHELF1:
        x, y = 560, 1296
        s["scale"] = 0.8
        s["sx"], s["sy"] = 1.18, 0.84
        s["face"] = "splat"
        s["layer"] = "grill"
        hands = [(x - 110, y - 40), (x + 110, y - 40)]
    elif t < T_NLAND:
        p = seg(t, T_SHELF1, T_NLAND)
        x, y = arcp(ein(p), (560, 1296), (700, NY), 70)
        s["scale"] = lerp(0.8, 1.0, p)
        s["rot"] = 200 * p
        s["face"] = "splat"
        s["layer"] = "grill" if p < 0.6 else "front"
        hands = [(x - 100, y - 20), (x + 100, y - 20)]
    elif t < T_NHOP2:
        x = 700
        s["sx"], s["sy"] = squash(t, T_NLAND, 0.3, 0.2)
        s["baghat"] = True
        s["face"] = "dizzy" if t < T_NANGRY else "frown"
        s["stars"] = t < T_NANGRY
        s["look"] = (-1, -0.2)
        hands = rest(x, y)
    elif t < T_SNAP:
        s["baghat"] = True
        if t < T_CRANK0:
            p = seg(t, T_NHOP2, T_CRANK0)
            x, y = arcp(eio(p), (700, NY), (648, NY), 60)
            s["face"] = "frown"
            hands = rest(x, y)
            hands[0] = (lerp(x - 104, KX + 16, eio(p)), lerp(y + 46, KY - 6, eio(p)))
            hands[1] = (lerp(x + 104, KX + 14, eio(p)), lerp(y + 46, KY + 12, eio(p)))
        else:
            x = 648
            p = seg(t, T_CRANK0, T_SNAP)
            s["face"] = "strain"
            s["rot"] = -24 * eio(p)
            a = math.radians(knob_angle(t) - 90)
            hands = [(KX + 15 * math.cos(a + 2.6), KY + 15 * math.sin(a + 2.6)), (KX + 15 * math.cos(a - 0.4), KY + 15 * math.sin(a - 0.4))]
    elif t < T_SLUSH:
        if t < T_NSIT:
            p = seg(t, T_SNAP, T_NSIT)
            x, y = arcp(eout(p), (648, NY), (730, NY + 6), 60)
            s["rot"] = lerp(-24, 340, eout(p))
            s["face"] = "wow"
        else:
            x, y = 730, NY + 6
            s["rot"] = 360
            s["sx"], s["sy"] = squash(t, T_NSIT, 0.25, 0.16)
            if t < T_LAUNCH:
                s["face"], s["look"] = "oops", (-1, -0.5)
            else:
                s["face"] = "wow"
                s["look"] = (-0.3, -1) if t < T_LAMP else (1, -1)
        hands = rest(x, y)
        hands[1] = (x + 122, y - 50)
        s["knob"] = (x + 128, y - 70, 30 * t)
    elif t < T_HEAD:
        p = eio(seg(t, T_SLUSH, T_RUN1))
        x = lerp(730, 640, p)
        if t >= T_BUMP:
            x = lerp(640, NXF, eout(seg(t, T_BUMP, T_BUMP + 0.2)))
        s["face"] = "gape"
        s["look"] = (-0.2, -1)
        hands = [(x - 112, y - 30), (x + 112, y - 30)]
        s["sx"], s["sy"] = squash(t, T_BUMP, 0.22, 0.12)
    elif t < T_NLOOK:
        x = NXF
        s["sx"], s["sy"] = squash(t, T_HEAD, 0.35, 0.28)
        if t < T_HEAD + 0.5:
            s["face"] = "splat"
            s["stars"] = True
        elif t < 12.75:
            s["face"], s["look"] = "wow", (-1, 0)
        else:
            s["face"], s["look"] = "frown", (-1, 0)
        hands = rest(x, y)
    elif t < T_DROP:
        x = NXF
        hands = rest(x, y)
        if t < T_GRAB0:
            s["face"], s["look"] = "frown", (1, 0)
        elif t < T_AIM:
            s["face"], s["look"] = "sly", (1, -0.2) if t < T_GRAB1 else (-1, -0.4)
            p = eio(seg(t, T_GRAB0, T_GRAB1))
            q = eio(seg(t, T_GRAB1, T_AIM))
            hx = lerp(lerp(x + 104, MUSX, p), 522, q)
            hy = lerp(lerp(y + 46, CTOP - 44, p), 1468, q)
            hands[1] = (hx, hy)
            if t >= T_GRAB1:
                r = lerp(0, -100, q)
                a = math.radians(r)
                s["bottle"] = (hx - 55 * math.sin(a), hy + 55 * math.cos(a), r)
        else:
            sq = seg(t, T_SQ0, T_SQ1)
            s["face"] = "sly" if t < T_SQ1 else "wow"
            s["look"] = (-1, -0.4) if t < T_SQ1 else (-1, 0)
            sh = 3 * math.sin(t * 50) if T_SQ0 <= t < T_SQ1 else 0
            hx, hy = 522 + sh + lerp(0, -18, sq), 1468 + sh
            hands[1] = (hx, hy)
            hands[0] = (hx + 30, hy + 20) if T_SQ0 - 0.1 <= t < T_SQ1 else hands[0]
            a = math.radians(-100)
            s["bottle"] = (hx - 55 * math.sin(a), hy + 55 * math.cos(a), -100)
            s["squeeze"] = math.sin(math.pi * cl((t - T_SQ0) / 0.15)) if T_SQ0 <= t < T_SQ1 else 0
    else:
        x = NXF
        hands = rest(x, y)
        s["face"] = "flat"
        s["look"] = (0, 0)
    s["x"], s["y"], s["hands"] = x, y, hands
    return s


def squirt_nozzle(n):
    bx, by, br = n["bottle"]
    a = math.radians(br)
    # local nozzle tip at (0,-94) from bottom centre (bx,by)
    return bx + 122 * math.sin(a), by - 122 * math.cos(a)


# ---------------------------------------------------------------- drawing chars
def bun_hat_local(t, mustard, blob):
    o = ['<g transform="translate(8 -136) rotate(-8)">' + bun(0, 0, 0, 1.0, 0.3) + '</g>']
    if mustard > 0:
        pts = []
        for k in range(9):
            xx = 66 - k * 16.5
            yy = -150 + (12 if k % 2 else -8)
            pts.append(f"{xx:.1f},{yy:.1f}")
        pl = " ".join(pts)
        L = 9 * 26
        dash = f'stroke-dasharray="{L*mustard:.1f} 999"'
        o.append(f'<polyline points="{pl}" fill="none" stroke="{MUST_D}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round" {dash}/>')
        o.append(f'<polyline points="{pl}" fill="none" stroke="{MUST}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round" {dash}/>')
        if mustard > 0.8:
            q = seg(mustard, 0.8, 1.0)
            o.append(f'<path d="M-20 -104 q-6 {30*q:.1f} 2 {44*q:.1f} q8 -10 6 -{44*q:.1f}z" fill="{MUST}" stroke="{MUST_D}" stroke-width="4"/>')
    if blob > 0:
        o.append(f'<ellipse cx="72" cy="40" rx="{14*blob:.1f}" ry="{10*blob:.1f}" fill="{MUST}" stroke="{MUST_D}" stroke-width="4"/>')
    return "".join(o)


def draw_grumpo(ctx, g, t):
    if not g["vis"]:
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    o = []
    o.append(arms_only(x, y, GR, g["hands"], INK, 12))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, g["steam"], t))
    if g["face"]:
        o.append(g_face2(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    if g["hat"] or g["blob"] > 0:
        inner = (bun_hat_local(t, g["mustard"], g["blob"]) if g["hat"] else
                 f'<ellipse cx="72" cy="40" rx="{14*g["blob"]:.1f}" ry="{10*g["blob"]:.1f}" fill="{MUST}" stroke="{MUST_D}" stroke-width="4"/>')
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({GS*g["sx"]:.3f} {GS*g["sy"]:.3f})">{inner}</g>')
    if g["bunhand"]:
        bx, by, br, bs = g["bunhand"]
        o.append(bun(bx, by, br, bs, 0.6))
    fill = mix_hex(GFILL, "#ff5a3a", g["burn"])
    hs = g["hands"]
    o.append(hand(hs[0][0], hs[0][1], GFILL, 16))
    o.append(hand(hs[1][0], hs[1][1], fill, 16))
    if g["stars"]:
        o.append(stars_ring(x, y - 110, t, 80))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if not n["vis"]:
        return ""
    x, y, rot = n["x"], n["y"], n["rot"]
    sc = n["scale"]
    o = []
    if sc != 1.0:
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f}) translate({-x:.1f} {-y:.1f})">')
    o.append(arms_only(x, y, NR, n["hands"], NS, 9))
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face2(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["baghat"]:
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})">{bag(10, -84, 14, "#3a8ae8", 1.25)}</g>')
    if n["bottle"]:
        bx, by, br = n["bottle"]
        o.append(bottle(bx, by, MUST, br, 1.3, n["squeeze"]))
    fill = mix_hex(NB, "#ff5a3a", n["burn"])
    hs = n["hands"]
    o.append(hand(hs[0][0], hs[0][1], fill, 13))
    o.append(hand(hs[1][0], hs[1][1], NB, 13))
    if n["knob"]:
        kx, ky, kr = n["knob"]
        o.append(knob_loose(kx, ky, kr))
    if n["stars"]:
        o.append(stars_ring(x, y - 100, t, 74))
    if sc != 1.0:
        o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (540, 1300, 1.32)), (0.5, (540, 1310, 1.36)), (0.75, (540, 1330, 1.44)), (1.5, (540, 1310, 1.38)),
      (2.3, (500, 1320, 1.42)), (2.9, (500, 1320, 1.44)), (3.45, (530, 1310, 1.42)), (3.9, (480, 1270, 1.34)),
      (4.4, (460, 1300, 1.40)), (5.0, (540, 1300, 1.36)), (5.6, (550, 1300, 1.44)), (6.35, (545, 1300, 1.46)),
      (6.9, (560, 1280, 1.40)), (7.4, (570, 1250, 1.32)), (8.0, (560, 1280, 1.32)), (8.6, (540, 1300, 1.36)),
      (9.4, (540, 1340, 1.52)), (10.0, (550, 1320, 1.50)), (10.45, (540, 1300, 1.40)), (10.8, (580, 1170, 1.22)),
      (11.15, (640, 1210, 1.22)), (11.5, (520, 1300, 1.30)), (11.8, (480, 1320, 1.34)), (12.2, (420, 1360, 1.52)),
      (13.5, (430, 1350, 1.48)), (14.0, (520, 1310, 1.36)), (14.6, (480, 1310, 1.40)), (15.5, (450, 1330, 1.46)),
      (16.3, (440, 1350, 1.52)), (DUR, (420, 1360, 1.56))]
SHAKES = [(T_SLAP, 6, 0.2), (T_KNOB1, 3, 0.12), (T_BUNLAND, 4, 0.15), (T_KNOB2, 5, 0.15), (T_CRASH, 14, 0.4),
          (T_NLAND, 7, 0.2), (T_SNAP, 8, 0.25), (T_LAUNCH, 10, 0.25), (T_LAMP, 9, 0.25), (T_SLUSH, 7, 0.2),
          (T_BUMP, 6, 0.2), (T_HEAD, 7, 0.2), (T_CHOMP, 6, 0.18), (T_DROP, 3, 0.12)]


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
    if T_SNAP + 0.3 <= t < T_LAUNCH:
        amp = max(amp, 2.5)
    return cx + amp * math.sin(t * 93), cy - 55 + amp * math.cos(t * 79), z * 1.03


# ---------------------------------------------------------------- FX helpers
def puff(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(3):
        xx = x + (20 + 40 * p) * s * (k - 1) * 0.6
        yy = y - 30 * p - k * 6
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{(8 + 14*p)*s:.1f}" fill="#ffffff" stroke="#c8d2de" stroke-width="3" opacity="{0.9*(1-p):.2f}"/>')
    return "".join(o)


def motion_marks(t, sp):
    if sp < 2.5:
        return ""
    o = []
    op = min(0.9, (sp - 2) / 10)
    for k in range(3):
        q = (t * (1 + sp / 6) + k / 3) % 1
        yy = HDY - 30 - 20 * q
        o.append(f'<path d="M{HDX-90:.1f} {yy:.1f} q-14 16 0 34" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="{op*(1-q):.2f}"/>'
                 f'<path d="M{HDX+90:.1f} {yy:.1f} q14 16 0 34" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="{op*(1-q):.2f}"/>')
    return "".join(o)


def spin_swirl(x, y, r, op, t):
    if op <= 0:
        return ""
    a = t * 20
    return (f'<path d="M{x + r*math.cos(a):.1f} {y + r*math.sin(a)*0.5:.1f} A {r} {r*0.5} 0 0 1 {x + r*math.cos(a+2.2):.1f} {y + r*math.sin(a+2.2)*0.5:.1f}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{op:.2f}"/>'
            f'<path d="M{x + r*math.cos(a+3.14):.1f} {y + r*math.sin(a+3.14)*0.5:.1f} A {r} {r*0.5} 0 0 1 {x + r*math.cos(a+5.3):.1f} {y + r*math.sin(a+5.3)*0.5:.1f}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{op:.2f}"/>')


def stream(x0, y0, x1, y1, p):
    if p <= 0:
        return ""
    xm, ym = (x0 + x1) / 2 - 10, (y0 + y1) / 2 - 14
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {xm:.1f} {ym:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{MUST_D}" stroke-width="20" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {xm:.1f} {ym:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{MUST}" stroke-width="12" stroke-linecap="round"/>')


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    ph = phase(t)
    sp = speed(t)
    hx, hy, hrot, hlayer, hblur, hvis, hcut = hd_state(t)
    L = [wall_svg(t), window_svg(t), shelf_svg(t), slushie_svg(t), floor_svg(), lamp_svg(t)]
    L.append(shadow(540, GROUND + 4, 260, 1.0))
    L.append(counter_svg())
    # bun bag + bottles on the counter
    L.append(f'<path d="M{BAGX-20} {CTOP} L{BAGX-17} {CTOP-68} L{BAGX+17} {CTOP-68} L{BAGX+20} {CTOP}Z" fill="#e8d2a8" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<path d="M{BAGX-17} {CTOP-68} l5.7 -8 l5.7 8 l5.7 -8 l5.7 8 l5.7 -8 l5.7 8" fill="none" stroke="{OL}" stroke-width="3"/>'
             f'<rect x="{BAGX-12}" y="{CTOP-44}" width="24" height="18" rx="9" fill="#eaa458" stroke="{OL}" stroke-width="3"/>')
    L.append(bottle(KETX, CTOP + 2, "#e2362b"))
    if t < T_GRAB1:
        L.append(bottle(MUSX, CTOP + 2, MUST))
    if t >= T_DROP:
        p = seg(t, T_DROP, T_DROP + 0.3)
        bx, by = arcp(ein(p), (560, 1460), (540, GROUND + 6), -20)
        L.append(bottle(bx, by, MUST, lerp(-100, -270, p), 1.3))
    # back-layer Nibbo (flung into the shelf)
    L.append(grill_svg(t, ph))
    if n["layer"] == "grill":
        L.append(draw_nibbo(ctx, n, t))
    if hvis and hlayer == "grill":
        L.append(hotdog(hx, hy, hrot, ph, 1.0, hblur))
        L.append(motion_marks(t, sp))
    # fallen chip bags
    if t >= T_CRASH:
        for (bx, sy, col, i) in SHELF_BAGS:
            if i in FALLEN:
                x, y, r, s, p = bag_fall_pos(i, t)
                L.append(bag(x, y, r, col, s))
    # bun on the floor? (flying bun)
    if T_FLICK <= t < T_BUNLAND:
        p = seg(t, T_FLICK, T_BUNLAND)
        bx, by = arcp(p, (HDX - 46, HDY - 10), (g["x"] + 8, g["y"] - 136 * GS), 330)
        L.append(bun(bx, by, lerp(0, -368, p), 0.62 + 0.3 * p, 0.6))
    # bag hat flying off
    if T_SNAP <= t < T_SNAP + 0.6:
        p = seg(t, T_SNAP, T_SNAP + 0.6)
        bx, by = arcp(p, (660, NY - 100), (860, GROUND + 6), 160)
        L.append(bag(bx, by, lerp(14, 200, p), "#3a8ae8", 1.25))
    elif t >= T_SNAP + 0.6:
        L.append(bag(860, GROUND + 6, 200, "#3a8ae8", 1.25))
    # front characters
    for who, st in (("G", g), ("N", n)):
        if st["layer"] == "front":
            L.append(shadow(st["x"], GROUND, 120 if who == "G" else 100, 1.0))
    late = t >= T_GRAB0
    if n["layer"] == "front" and not late:
        L.append(draw_nibbo(ctx, n, t))
    L.append(draw_grumpo(ctx, g, t))
    if n["layer"] == "front" and late:
        L.append(draw_nibbo(ctx, n, t))
    if hvis and hlayer in ("air", "mouth"):
        L.append(hotdog(hx, hy, hrot, ph * 0.2, 1.0 if hlayer == "air" else 0.92, hblur, 0, hcut))

    FX = []
    if t < T_IN + 0.1:
        FX.append(speed_lines(g["x"] - 150, g["y"], 0, 0.8 * (1 - seg(t, 0.3, T_IN + 0.1))))
        FX.append(speed_lines(n["x"] + 140, n["y"], 180, 0.8 * (1 - seg(t, 0.3, T_IN + 0.1))))
    FX.append(impact(HDX, HDY - 6, seg(t, T_SLAP, T_SLAP + 0.3)))
    FX.append(steam_puffs(HDX, HDY - 20, t, 1.0 - seg(t, T_SLAP + 0.6, T_SLAP + 1.2) if t >= T_SLAP else 0, 0.8))
    FX.append(symbol(g["x"], GY - GR - 50, "!", seg(t, T_SLAP + 0.02, T_SLAP + 0.5), "#e8453a"))
    FX.append(symbol(n["x"], NY - NR - 50, "!", seg(t, T_SLAP + 0.05, T_SLAP + 0.53), "#e8453a"))
    for k in range(3):
        FX.append(puff(g["x"] + 100, g["y"] + 40, seg(t, T_BLOW0 + 0.05 + k * 0.17, T_BLOW0 + 0.35 + k * 0.17), 0.8))
        FX.append(puff(n["x"] - 80, n["y"] + 30, seg(t, T_BLOW0 + 0.1 + k * 0.17, T_BLOW0 + 0.4 + k * 0.17), 0.7))
    FX.append(bolt(g["x"] + 50, GY + 6, n["x"] - 30, NY - 2, seg(t, T_GLARE0, T_GLARE1), t))
    FX.append(glint(BAGX, CTOP - 80, seg(t, T_BAG - 0.1, T_BAG + 0.35), 0.8))
    FX.append(symbol(NX0, NY - NR - 50, "!", seg(t, T_NSEE, T_NSEE + 0.45), "#ffb020"))
    FX.append(spark(KX, KY, seg(t, T_KNOB1, T_KNOB1 + 0.25)))
    FX.append(impact(HDX - 50, HDY - 14, seg(t, T_FLICK, T_FLICK + 0.3)))
    if T_FLICK <= t < T_FLICK + 0.5:
        FX.append(spin_swirl(g["x"], g["y"], 150, 0.8 * (1 - seg(t, T_FLICK, T_FLICK + 0.5)), t))
    FX.append(dust(g["x"] + 8, g["y"] - 150, seg(t, T_BUNLAND, T_BUNLAND + 0.35), 0.5, "#ffe8c0", "#d8a868"))
    for k in range(3):
        FX.append(sweat(n["x"] + (50 if k % 2 else -60), n["y"] - 70, seg(t, T_GRILLHOP1 + 0.1 + k * 0.25, T_GRILLHOP1 + 0.55 + k * 0.25), 0.9) if t < T_KNOB2 else "")
    FX.append(impact(KX, KY, seg(t, T_KNOB2, T_KNOB2 + 0.25)))
    FX.append(spark(KX, KY, seg(t, T_KNOB2, T_KNOB2 + 0.25)))
    if T_KNOB2 <= t < T_FLING:
        FX.append(spin_swirl(n["x"], n["y"], 140, 0.85, t))
    if T_FLING <= t < T_CRASH:
        FX.append(speed_lines(n["x"], n["y"] + 110, 90, 0.8))
    FX.append(impact(560, 1290, seg(t, T_CRASH, T_CRASH + 0.35), "#ffffff"))
    FX.append(dust(700, GROUND - 10, seg(t, T_NLAND, T_NLAND + 0.4), 0.7, "#f4efe4", "#c8bc9e"))
    FX.append(symbol(700, NY - NR - 90, "!", seg(t, T_NANGRY, T_NANGRY + 0.45), "#e8453a"))
    # snap!
    FX.append(spark(KX, KY, seg(t, T_SNAP, T_SNAP + 0.35)))
    FX.append(impact(KX, KY, seg(t, T_SNAP, T_SNAP + 0.3)))
    if T_SNAP + 0.2 <= t < T_LAUNCH + 0.1:
        FX.append(steam_puffs(hx, hy - 20, t, 0.9, 0.7))
        for k in range(2):
            q = (t * 3 + k * 0.5) % 1
            FX.append(spark(HDX + (60 if k else -60), DF - 6, q) if q < 0.6 else "")
    FX.append(symbol(g["x"] + 40, GY - GR - 70, "!", seg(t, T_SNAP + 0.2, T_SNAP + 0.7), "#e8453a"))
    # launch trail
    if T_LAUNCH <= t < T_HEAD:
        FX.append(speed_lines(hx, hy + 60, 90, 0.7) if t < T_LAMP else "")
        FX.append(steam_puffs(hx, hy + 30, t, 0.6, 0.5))
    FX.append(impact(HDX, HDY - 20, seg(t, T_LAUNCH, T_LAUNCH + 0.3)))
    FX.append(impact(540, LAMPY + 34, seg(t, T_LAMP, T_LAMP + 0.3)))
    FX.append(impact(850, 1236, seg(t, T_SLUSH, T_SLUSH + 0.3)))
    FX.append(impact(NXF - 120, NY - 20, seg(t, T_BUMP, T_BUMP + 0.25)))
    FX.append(impact(NXF, NY - NR - 10, seg(t, T_HEAD, T_HEAD + 0.3), "#ffffff"))
    FX.append(impact(GXF + 40, GY + 70, seg(t, T_CHOMP, T_CHOMP + 0.25)))
    FX.append(symbol(NXF, NY - NR - 60, "?", seg(t, 12.25, 12.9), "#ffb020"))
    FX.append(glint(MUSX, CTOP - 70, seg(t, T_NLOOK, T_NLOOK + 0.4), 0.9))
    # mustard stream
    if T_SQ0 <= t < T_SQ1 and n["bottle"]:
        nx_, ny_ = squirt_nozzle(n)
        q = seg(t, T_SQ0, T_SQ1)
        tx = GXF + GS * (70 - 140 * q)
        ty = GY + GS * (-148)
        FX.append(stream(nx_, ny_, tx, ty, 1))
    if T_LICK1 <= t < T_LICK1 + 0.6:
        FX.append(symbol(GXF + 30, GY - GR - 90, "♥", seg(t, T_LICK1 - 0.1, T_LICK1 + 0.6), "#ff5a7a"))
    FX.append(symbol(NXF, NY - NR - 60, "!", seg(t, T_LICK0 + 0.1, T_LICK0 + 0.6), "#ffb020"))
    FX.append(star_twinkle(GXF + 70, GY - 30, seg(t, T_WINK, T_WINK + 0.5)))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    lab, bt = spin_label(t)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="#2a3a7a" opacity="0.05"/><rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "2 AM gas station:", "LAST HOT DOG!"),
                   counter(t, lab, "SPIN", y=560, bump_t=bt))


# ---------------------------------------------------------------- sound
def build_sfx():
    # roller grill hum, pitch follows speed
    tt = 0.0
    while tt < DUR - 0.2:
        sp = speed(tt + 0.45)
        pitch = 0.9 + 0.08 * sp if sp < 10 else 1.9
        gain = 0.22 if sp < 2 else (0.32 if sp < 9 else (0.42 if tt < 12.5 else 0.2))
        sfx(tt, "roller", gain, pitch)
        tt += 0.9
    sfx(0.0, "sizzle", 0.35, 1.0); sfx(2.0, "sizzle", 0.3, 1.1); sfx(4.0, "sizzle", 0.3, 1.0)
    sfx(0.0, "zoom", 0.8, 1.0); sfx(0.03, "zoom", 0.7, 1.4)
    sfx(0.02, "squeak_slide", 0.7, 0.8); sfx(0.06, "squeak_slide", 0.6, 1.3)
    sfx(T_IN, "thud", 0.5, 1.1)
    sfx(T_SLAP, "tap", 1.0, 0.8); sfx(T_SLAP + 0.01, "sizzle", 1.0, 1.4); sfx(T_SLAP + 0.03, "steam", 0.9, 1.2)
    sfx(T_SLAP + 0.08, "yelp", 0.8, 0.9); sfx(T_SLAP + 0.12, "yelp", 0.7, 1.5)
    sfx(T_BLOW0 + 0.05, "blow", 0.8, 0.9); sfx(T_BLOW0 + 0.1, "blow", 0.7, 1.4)
    sfx(T_BLOW0 + 0.27, "blow", 0.6, 0.95); sfx(T_BLOW0 + 0.32, "blow", 0.5, 1.45)
    sfx(T_GLARE0, "zap", 0.8, 1.0); sfx(T_GLARE0 + 0.05, "suspense", 0.45, 1.2)
    sfx(T_BAG, "rustle", 0.7, 1.3); sfx(T_BUNOUT, "squish", 0.4, 1.4); sfx(T_SMUG, "sneak", 0.6, 1.0)
    sfx(T_NSEE, "gasp", 0.5, 1.5); sfx(T_NHOP0, "hop", 0.6, 1.3); sfx(T_NHOP1, "thud", 0.4, 1.5)
    sfx(T_KNOB1 - 0.02, "dial", 0.9, 1.0); sfx(T_KNOB1 + 0.05, "spin_up", 0.6, 1.2)
    sfx(T_FLICK, "boing", 0.9, 1.3); sfx(T_FLICK + 0.02, "whoosh", 0.8, 1.2); sfx(T_FLICK + 0.05, "spin_up", 0.5, 1.6)
    sfx(T_FLICK + 0.1, "gasp", 0.6, 0.85)
    sfx(T_BUNLAND, "plop", 1.0, 0.9); sfx(T_BUNLAND + 0.02, "pillow", 0.6, 1.3)
    sfx(T_LAUGH0, "laugh", 0.8, 1.5)
    sfx(T_GRILLHOP0, "hop", 0.7, 1.2); sfx(T_GRILLHOP1, "clank", 0.6, 1.4)
    for k in range(8):
        sfx(T_GRILLHOP1 + 0.05 + k * 0.1, "tiptoe", 0.5, 1.3 + 0.1 * (k % 2))
    sfx(T_GKNOB0 + 0.1, "suspense", 0.4, 1.0)
    sfx(T_KNOB2 - 0.02, "dial", 1.0, 0.9); sfx(T_KNOB2, "tap", 0.7, 0.9); sfx(T_KNOB2 + 0.05, "spin_up", 0.8, 1.0)
    sfx(T_KNOB2 + 0.1, "whirr", 0.8, 1.2); sfx(T_KNOB2 + 0.12, "yelp", 0.6, 1.6)
    sfx(T_FLING, "whoosh", 1.0, 0.9); sfx(T_FLING + 0.04, "fall_whistle", 0.5, 1.4)
    sfx(T_CRASH, "crash_bush", 1.0, 1.0); sfx(T_CRASH, "thud", 0.9, 1.0); sfx(T_CRASH + 0.02, "crinkle", 1.0, 1.0)
    sfx(T_CRASH + 0.35, "crinkle", 0.8, 1.2); sfx(T_CRASH + 0.6, "thud", 0.4, 1.4); sfx(T_CRASH + 0.7, "thud", 0.3, 1.6)
    sfx(T_GLAUGH0, "laugh", 0.9, 0.85)
    sfx(T_SHELF1, "slide_down", 0.5, 1.2); sfx(T_NLAND, "thud", 0.9, 1.3); sfx(T_NLAND + 0.03, "crinkle", 0.5, 1.4)
    sfx(T_NLAND + 0.15, "tweet", 0.4, 1.4)
    sfx(T_SNEAK0, "sneak", 0.6, 0.9)
    sfx(T_NANGRY, "gasp", 0.5, 1.4); sfx(T_NHOP2, "hop", 0.6, 1.3)
    sfx(T_CRANK0, "strain", 0.8, 1.5); sfx(T_CRANK0 + 0.02, "dial", 1.0, 0.8); sfx(T_CRANK0 + 0.15, "dial", 1.0, 0.75)
    sfx(T_SNAP, "snap", 1.0, 1.0); sfx(T_SNAP + 0.01, "zap", 0.7, 1.3); sfx(T_SNAP + 0.05, "spin_up", 1.0, 0.8)
    sfx(T_SNAP + 0.3, "spin_up", 0.9, 1.3); sfx(T_SNAP + 0.1, "whoosh", 0.5, 1.4)
    sfx(T_NSIT, "thud", 0.6, 1.4)
    sfx(T_SNAP + 0.4, "shaker", 0.7, 1.0); sfx(T_SNAP + 0.5, "sizzle", 0.7, 1.6); sfx(T_SNAP + 0.55, "gasp", 0.6, 0.85)
    sfx(T_LAUNCH, "launch", 1.0, 1.0); sfx(T_LAUNCH, "pop", 0.7, 0.8)
    sfx(T_LAMP, "bonk", 1.0, 1.0); sfx(T_LAMP + 0.02, "clank", 0.7, 1.3); sfx(T_LAMP + 0.2, "creak", 0.5, 1.4)
    sfx(T_SLUSH, "clank", 1.0, 0.9); sfx(T_SLUSH + 0.02, "boing", 0.6, 1.2)
    sfx(T_SLUSH + 0.05, "zoom", 0.6, 1.0); sfx(T_SLUSH + 0.08, "zoom", 0.5, 1.4)
    for k in range(4):
        sfx(T_SLUSH + 0.05 + k * 0.06, "footfall", 0.5, 1.0 + 0.15 * (k % 2))
    sfx(T_BUMP, "thud", 0.8, 1.1); sfx(T_BUMP + 0.01, "boing", 0.7, 0.8)
    sfx(T_HEAD, "boing", 1.1, 1.0); sfx(T_HEAD + 0.01, "bonk", 0.8, 1.4)
    sfx(T_HEAD + 0.15, "whoosh", 0.5, 1.6)
    sfx(T_CHOMP, "chomp", 1.1, 1.0); sfx(T_CHOMP + 0.02, "gasp", 0.4, 0.8)
    sfx(T_SLURP0, "slurp", 1.0, 1.0); sfx(T_GULP, "gulp", 1.0, 0.9)
    for k in range(5):
        sfx(T_GULP + 0.2 + k * 0.42, "munch", 0.6, 0.9 + 0.05 * (k % 2))
    sfx(12.3, "gasp", 0.6, 1.5)
    sfx(T_NLOOK, "shine", 0.6, 1.2); sfx(T_GRAB1, "squish", 0.4, 1.2); sfx(T_GRAB1 + 0.05, "sneak", 0.6, 1.2)
    sfx(T_SQ0, "squirt", 1.0, 1.0); sfx(T_SQ0 + 0.25, "squirt", 0.9, 1.1)
    sfx(T_LICK0, "lick", 1.0, 0.9); sfx(T_LICK0 + 0.15, "gasp", 0.5, 1.5)
    sfx(T_LICK1 - 0.05, "slurp", 0.4, 1.4)
    sfx(T_DROP, "plop", 0.5, 1.2); sfx(T_DROP + 0.3, "thud", 0.5, 1.5)
    sfx(T_WINK, "ding", 0.8, 1.4); sfx(T_WINK + 0.05, "shine", 0.5, 1.5)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
