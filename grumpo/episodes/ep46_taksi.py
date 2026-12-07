"""Grumpo & Nibbo — Episode 46: The LAST Taxi Home (snowy city night, 60 fps).

Side view of a snowy street at night: lit windows, a street lamp, falling snow, snowbanks on both curbs.
ONE amber robotaxi (roof lamp lit, sliding door, nobody driving) stops between Grumpo (left) and Nibbo (right).
'1 thing, 2 people'. Structure F (climbing counter): the moment the sliding door opens the meter starts —
an on-screen FARE counter climbs with every round of the fight ($3 → $999); the characters never notice it.
Ending: unexpected twist (they finally push the stuck taxi free… it zooms off EMPTY, and only the $999 receipt
flutters back onto Grumpo).
  0. Both wave the taxi down, it skids to a stop, they glare (spark), the sliding door opens by itself: FARE $3.
  1. Both dash; Grumpo stiff-arms Nibbo's face and shoves — Nibbo spins away on the icy road into the right
     snowbank (buried). Grumpo hops in; the taxi sags under him; door slides shut. Smug, hands behind head.
  2. Nibbo bursts up on top of the snowbank as a giant snowball, rolls down and slams into the taxi: the taxi
     tips, Grumpo pops out of the sunroof like a cork and lands upside-down in the left snowbank; Nibbo bounces
     in through the door that jolted open. Chill.
  3. Grumpo digs out wearing a snow cap, stomps over, yanks the door and squeezes in: fight cloud INSIDE the taxi,
     the whole car bounces and bulges, fists pop out of the sunroof.
  4. Ding — the taxi tries to go: wheels spin, stuck in the snow. Both climb out and push (Nibbo standing on
     Grumpo's head); the rear wheel sprays snow into Grumpo's face… the taxi breaks free and ZOOMS off empty.
     Both faceplant. A long receipt flutters back onto Grumpo: $999. Grumpo's eyes bulge; Nibbo tiptoes away.
Hook: "Grumpo vs Nibbo:" / "LAST TAXI HOME". Counter: FARE $3 → $999.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 19.0
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FY = 1640.0          # front (snowy curb) ground
TY = 1490.0          # taxi lane ground
TXS = 540.0          # taxi stop x
TC, TD, TL = "#ffad14", "#d9800a", "#ffd36a"
G_SEAT = (95.0, -275.0)     # grumpo seat (taxi local)
N_SEAT = (88.0, -262.0)     # nibbo rear seat (local)
N_FRONT = (-118.0, -272.0)  # nibbo squeezed to the front seat (local)
G_SEAT2 = (100.0, -272.0)
SUNROOF = (100.0, -405.0)

# ---------------------------------------------------------------- times
T_ARR = 1.0
T_GLARE0, T_GLARE1 = 1.15, 1.7
T_DOOR0, T_DOOR1 = 1.72, 1.95
T_DASH0, T_MEET = 2.0, 2.42
T_PUSH = 2.85
T_SLIDE1 = 3.6
T_CLAP = 3.25
T_GJ0, T_GJ1 = 3.75, 4.22
T_DC0, T_DC1 = 4.32, 4.52
T_NPEEK = 4.75
T_SB0, T_SB1 = 5.05, 5.45
T_ROLL0, T_HIT = 5.8, 6.55
T_CORK = 6.6
T_LAND = 7.45
T_NIN0, T_NIN1 = 6.72, 7.1
T_DC2_0, T_DC2_1 = 7.25, 7.45
T_GOUT0, T_GOUT1 = 7.95, 8.3
T_STOMP0, T_STOMP1 = 8.4, 9.0
T_YANK = 9.0
T_SQ0, T_SQ1 = 9.12, 9.52
T_BANG1, T_BANG2 = 9.62, 9.82
T_DC3 = 9.95
T_F0, T_F1 = 10.05, 11.6
T_DING = 11.75
T_SPIN0, T_SPIN1 = 11.9, 12.55
T_DO4 = 12.6
T_HOP0, T_HOP1 = 12.7, 13.12
T_P0, T_P1 = 13.15, 14.4
T_ZOOM0, T_ZOOM1 = 14.4, 15.0
T_FALL1 = 14.72
T_RC0, T_RC1 = 14.5, 15.55
T_GUP0, T_GUP1 = 15.95, 16.25
T_UNROLL0, T_UNROLL1 = 16.15, 16.6
T_SHOCK = 16.55
T_NUP0, T_NUP1 = 16.85, 17.1
T_NGASP = 17.1
T_NSLY = 17.4
T_TIP0, T_TIP1 = 17.6, 18.7
T_GLOOK = 18.2
T_GANG = 18.55

FARES = [(T_DOOR0 + 0.2, "$3"), (T_SLIDE1 + 0.05, "$12"), (T_DC1 + 0.1, "$25"), (T_DC2_1 + 0.05, "$80"),
         (T_F0 + 0.35, "$240"), (T_F0 + 1.0, "$480"), (T_P0 + 0.45, "$700"), (T_RC1, "$999")]

GSTART = (255.0, FY - GR)
NSTART = (840.0, FY - NR)
NBURY = (1015.0, FY - 96.0)
SB_TOP = (1262.0, 1440.0)       # right snowbank peak (surface point)
SB_HIT = (1040.0, FY - 188.0)   # snowball centre at impact
GBURY = (110.0, FY - 60.0)
GSTAND2 = (200.0, FY - GR)
G_DOORSTAND = (560.0, FY - GR)
G_PUSH = (1000.0, FY - GR)
N_PUSH = (958.0, FY - GR * 2 - NR + 26)
G_FALL = (935.0, FY - GR)
N_FALL = (800.0, FY - NR)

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
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#0c0a20" stop-opacity="0"/><stop offset="1" stop-color="#0c0a20" stop-opacity="0.38"/></radialGradient>'
    '<linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#16193f"/><stop offset="0.6" stop-color="#2c3a78"/><stop offset="1" stop-color="#4d5fa6"/></linearGradient>'
    '<radialGradient id="moonglow"><stop offset="0.35" stop-color="#fff8dc" stop-opacity="0.55"/><stop offset="1" stop-color="#fff8dc" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="lampglow"><stop offset="0" stop-color="#ffe9a8" stop-opacity="0.75"/><stop offset="0.5" stop-color="#ffd27a" stop-opacity="0.25"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="taxiglow"><stop offset="0" stop-color="#fff3a0" stop-opacity="0.8"/><stop offset="1" stop-color="#fff3a0" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="beam" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff6c8" stop-opacity="0.55"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></linearGradient>'
    '<linearGradient id="glass2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8f7ff"/><stop offset="1" stop-color="#8fcdf0"/></linearGradient>'
    '<linearGradient id="asph2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4c4a63"/><stop offset="1" stop-color="#3c3a52"/></linearGradient>'
    '<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d6e2f5"/></linearGradient>'
    '<linearGradient id="frozen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e5444"/><stop offset="1" stop-color="#4c3a32"/></linearGradient>'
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
    elif kind == "bulge":   # eyes popping at the bill
        o.append(cover + f'<ellipse cx="-38" cy="10" rx="30" ry="34" fill="#fff" stroke="#221c2e" stroke-width="4"/><ellipse cx="38" cy="10" rx="30" ry="34" fill="#fff" stroke="#221c2e" stroke-width="4"/>'
                 f'<circle cx="-36" cy="14" r="6" fill="{ink}"/><circle cx="36" cy="14" r="6" fill="{ink}"/>'
                 f'<path d="M-74 -52 Q -40 -76 -8 -54 M8 -54 Q 40 -76 74 -52" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="84" rx="18" ry="24" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>')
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
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "squish":   # face mashed by a palm
        o.append(f'<path d="M-22 -4 l12 -4 M22 -4 l-12 -4" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(cheeks + closed + f'<path d="M-12 8 q12 20 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 '<path d="M-6 15 q6 -5 12 0 q-2 5 -6 5 q-4 0 -6 -5z" fill="#ff7a8a"/>')
    elif kind == "chill":
        o.append(cheeks + closed + f'<path d="M-10 10 q10 10 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "excited":
        o.append(eyes + cheeks + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>')
    elif kind == "push":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-10 14 h20" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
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


def chunks(x, y, p, n=12, s=1.0, seed=3):
    """snow chunks flying out ballistically."""
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = math.radians(rnd.uniform(190, 350))
        v = rnd.uniform(260, 520) * s
        tt = p * 0.9
        cx = x + v * math.cos(a) * tt
        cy = y + v * math.sin(a) * tt + 900 * tt * tt
        r = rnd.uniform(12, 26) * s
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="#9fb3d4" stroke-width="4" opacity="{1 - p*0.6:.2f}"/>')
    return "".join(o)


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


def ice_spray(x, y, t, op, d=-1):
    if op <= 0:
        return ""
    o = []
    for k in range(7):
        p = (t * 3.2 + k / 7) % 1
        o.append(f'<circle cx="{x + d*(20 + 120*p):.1f}" cy="{y - 60*p + 70*p*p:.1f}" r="{9 - 5*p:.1f}" fill="#e6f4ff" stroke="#8fb3dc" stroke-width="3" opacity="{op*(1-p):.2f}"/>')
    return "".join(o)


def snow_cap(x, y, rot, s=1.0, k=1.0):
    if k <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*k:.3f})">'
            '<path d="M-96 -86 Q -104 -150 -40 -150 Q -20 -186 20 -166 Q 70 -176 84 -136 Q 112 -120 96 -86 Q 60 -100 30 -92 Q 10 -80 -16 -94 Q -50 -76 -96 -86Z" fill="url(#snowg)" stroke="#9fb3d4" stroke-width="6" stroke-linejoin="round"/>'
            '<ellipse cx="-30" cy="-140" rx="22" ry="8" fill="#ffffff"/></g>')


def snow_face(x, y, rot, k):
    """snow splats stuck to grumpo's face (k 0..1)."""
    if k <= 0:
        return ""
    spots = [(-60, 60, 30), (-20, 92, 34), (30, 86, 36), (70, 54, 28), (-84, 20, 22), (88, 10, 20), (0, 116, 26), (-42, -40, 20), (50, -30, 18)]
    n = int(math.ceil(len(spots) * k))
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({GS:.3f})">']
    for (dx, dy, r) in spots[:n]:
        o.append(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def receipt(x, y, L, rot=0.0, curl=0.0):
    """paper bill hanging from (x, y) downward, length L."""
    w = 96
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    o.append(f'<path d="M{-w/2} 0 H{w/2} V{L:.1f} Q {w/2} {L+18:.1f} {w/2 - 14} {L+10:.1f} L {w/2 - 30} {L+20:.1f} L {w/2 - 48} {L+8:.1f} L {w/2-66} {L+20:.1f} L {-w/2} {L+6:.1f}Z" fill="#fbfbf4" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M{-w/2+14} 14 h{w-28}" stroke="#ff6a3a" stroke-width="8" stroke-linecap="round"/>')
    yy = 34
    k = 0
    while yy < L - 34:
        ln = (w - 28) * (0.55 + 0.4 * ((k * 37) % 10) / 10)
        o.append(f'<path d="M{-w/2+14} {yy} h{ln:.0f}" stroke="#a8a8b8" stroke-width="6" stroke-linecap="round"/>')
        yy += 20
        k += 1
    if L > 90:
        o.append(f'<path d="M{-w/2+14} {L-22:.1f} h{w-28}" stroke="#e8302a" stroke-width="10" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def fight_cloud(cx, cy, t, s=1.0):
    o = []
    rnd = random.Random(int(t * 14))
    for k in range(9):
        a = k * 0.7 + t * 3
        r = 60 + 22 * math.sin(t * 9 + k)
        o.append(f'<circle cx="{cx + 120*s*math.cos(a):.1f}" cy="{cy + 60*s*math.sin(a*1.3):.1f}" r="{r*s:.1f}" fill="#f0eef6" stroke="#a9a3bd" stroke-width="5"/>')
    o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{150*s:.1f}" ry="{80*s:.1f}" fill="#f0eef6"/>')
    for k in range(4):
        px, py = cx + rnd.uniform(-130, 130) * s, cy + rnd.uniform(-60, 60) * s
        if k % 2 == 0:
            o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{30*s:.1f}" fill="{GFILL}" stroke="{OL}" stroke-width="5"/>')
        else:
            o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{24*s:.1f}" fill="{NB}" stroke="{NS}" stroke-width="5"/>')
    for k in range(2):
        o.append(star_twinkle(cx + rnd.uniform(-120, 120) * s, cy + rnd.uniform(-50, 50) * s, 0.5))
    return "".join(o)


# ---------------------------------------------------------------- taxi
def taxi_state(t):
    s = dict(x=TXS, gy=TY, rot=0.0, piv=(0.0, 0.0), sx=1.0, sy=1.0, sag=0.0, door=0.0, wr=0.0, lid=0.0, buzz=0.0)
    if t < T_ARR:
        p = eout(seg(t, 0, T_ARR))
        s["x"] = lerp(1250, TXS, p)
    s["rot"] = wob(t, T_ARR, 0.5, 4, 22)
    s["piv"] = (-245.0, 0.0)
    # door
    if t < T_DOOR0:
        d = 0.0
    elif t < T_DC0:
        d = eout(seg(t, T_DOOR0, T_DOOR1))
    elif t < T_HIT:
        d = 1 - eio(seg(t, T_DC0, T_DC1))
    elif t < T_DC2_0:
        d = eout(seg(t, T_HIT, T_HIT + 0.1))
    elif t < T_YANK:
        d = 1 - eio(seg(t, T_DC2_0, T_DC2_1))
    elif t < T_BANG1:
        d = eout(seg(t, T_YANK, T_YANK + 0.12))
    elif t < T_DO4:
        d1 = 1 - 0.55 * math.sin(math.pi * seg(t, T_BANG1, T_BANG1 + 0.18))
        d2 = 1 - 0.55 * math.sin(math.pi * seg(t, T_BANG2, T_BANG2 + 0.13))
        d = min(d1, d2) if t < T_DC3 else 1 - eio(seg(t, T_DC3, T_DC3 + 0.15))
        if t >= T_DC3:
            d = 1 - eio(seg(t, T_DC3, T_DC3 + 0.15))
        elif t >= T_BANG2 + 0.13:
            d = 1.0
    elif t < T_ZOOM0:
        d = eout(seg(t, T_DO4, T_DO4 + 0.15))
    else:
        d = 1 - eio(seg(t, T_ZOOM0, T_ZOOM0 + 0.2))
    s["door"] = d
    # sag (who sits inside)
    if T_GJ1 <= t < T_HIT:
        s["sag"] = 12 * eout(seg(t, T_GJ1, T_GJ1 + 0.15)) + wob(t, T_GJ1, 0.5, 10, 28)
    elif T_NIN1 <= t < T_SQ1:
        s["sag"] = 4 + wob(t, T_NIN1, 0.4, 6, 30)
    elif T_SQ1 <= t < T_DO4:
        s["sag"] = 18 + wob(t, T_SQ1, 0.5, 10, 28)
    # the hit: lurch + tip
    if T_HIT <= t < T_HIT + 0.9:
        k = seg(t, T_HIT, T_HIT + 0.9)
        s["rot"] = -10 * math.sin(math.pi * min(1, k * 2.2)) * (1 if k < 0.45 else 0) + wob(t, T_HIT + 0.4, 0.5, 3, 24)
        s["piv"] = (-300.0, 0.0)
        s["x"] = TXS - 26 * math.sin(math.pi * seg(t, T_HIT, T_HIT + 0.35))
    # sunroof lid: pops at the cork, stays open
    if t >= T_CORK - 0.03:
        s["lid"] = eout(seg(t, T_CORK - 0.03, T_CORK + 0.12))
    # fight bounce
    if T_F0 <= t < T_F1:
        k = (t - T_F0)
        s["sag"] = 18 + 10 * math.sin(k * 34)
        s["rot"] = 3.5 * math.sin(k * 19) + 2 * math.sin(k * 31)
        s["piv"] = (0.0, 0.0)
        b = 0.5 + 0.5 * math.sin(k * 26)
        s["sx"] = 1 + 0.035 * b
        s["sy"] = 1 + 0.05 * (1 - b)
        s["x"] = TXS + 6 * math.sin(k * 23)
    # stuck: spinning wheels + vibration
    if T_SPIN0 <= t < T_SPIN1 or T_P0 <= t < T_ZOOM0:
        s["wr"] = -t * 2400
        s["buzz"] = 3.0
        s["x"] += 2.5 * math.sin(t * 90)
    if T_P0 <= t < T_ZOOM0:
        s["x"] = TXS - 18 * eio(seg(t, T_P0, T_P1)) + 2.5 * math.sin(t * 90)
    if t >= T_ZOOM0:
        p = seg(t, T_ZOOM0, T_ZOOM1)
        s["x"] = TXS - 18 - 1700 * (0.6 * ein(p) + 0.4 * p * p)
        s["rot"] = 4 * math.sin(math.pi * seg(t, T_ZOOM0, T_ZOOM0 + 0.3))
        s["piv"] = (300.0, 0.0)
        s["wr"] = -t * 2400
    if t < T_ARR:
        s["wr"] = s["x"] * 1.1
    return s


def tw(px, py, s):
    """taxi local -> world (body point incl. sag)."""
    qx, qy = px * s["sx"], (py + s["sag"]) * s["sy"]
    a = math.radians(s["rot"])
    dx, dy = qx - s["piv"][0], qy - s["piv"][1]
    rx = s["piv"][0] + dx * math.cos(a) - dy * math.sin(a)
    ry = s["piv"][1] + dx * math.sin(a) + dy * math.cos(a)
    return s["x"] + rx, s["gy"] + ry


BODY_OUT = ("M-340 -70 L-346 -172 Q -342 -214 -292 -222 L -214 -230 L -160 -380 Q -150 -405 -118 -405 L 232 -405 "
            "Q 272 -405 288 -370 L 332 -230 Q 346 -214 346 -176 L 342 -70 Q 340 -50 318 -50 L -318 -50 Q -340 -50 -340 -70 Z")
WIN_F = "M-196 -236 L-150 -368 Q -146 -380 -132 -380 L -34 -380 L -34 -236 Z"
DOORWAY = "M-14 -64 L-14 -386 L 170 -386 L 170 -64 Z"
WIN_R = "M188 -236 L188 -380 L 258 -380 Q 270 -378 274 -366 L 314 -236 Z"
CABIN = "M-214 -230 L -160 -380 Q -150 -405 -118 -405 L 232 -405 Q 272 -405 288 -370 L 332 -230 L 332 -60 L -214 -60 Z"


def wheel(cx, wr, r=56):
    spokes = "".join(f'<path d="M0 0 L{22*math.cos(math.radians(wr + k*72)):.1f} {22*math.sin(math.radians(wr + k*72)):.1f}" stroke="{OL}" stroke-width="4"/>' for k in range(5))
    return (f'<g transform="translate({cx} -58)"><circle r="{r}" fill="#2b2935" stroke="{OL}" stroke-width="6"/>'
            f'<circle r="{r-11}" fill="none" stroke="#3d3a4a" stroke-width="5"/>'
            f'<circle r="25" fill="#d9dde6" stroke="{OL}" stroke-width="4"/>{spokes}<circle r="7" fill="#8a8fa0"/>'
            f'<path d="M{-r+6} -14 A {r-6} {r-6} 0 0 1 {-14} {-r+6}" fill="none" stroke="#ffffff" stroke-width="7" opacity="0.5" stroke-linecap="round"/></g>')


def checker(x0, x1, y, h=22):
    o = []
    n = int((x1 - x0) // h)
    for k in range(n):
        for r in range(2):
            c = "#1f1b2a" if (k + r) % 2 == 0 else "#ffffff"
            o.append(f'<rect x="{x0 + k*h:.1f}" y="{y + r*h/2:.1f}" width="{h}" height="{h/2:.1f}" fill="{c}"/>')
    return "".join(o) + f'<rect x="{x0}" y="{y}" width="{n*h}" height="{h}" fill="none" stroke="{OL}" stroke-width="3"/>'


def draw_taxi(ctx, s, t, inside="", over_roof="", fight=False):
    """inside: svg in taxi local (occupants), drawn behind body. over_roof: local svg drawn on top (fists, lid)."""
    o = [shadow(s["x"], s["gy"] + 2, 330, 1.0)]
    # headlight beam (world, behind)
    hx, hy = tw(-344, -172, s)
    o.append(f'<path d="M{hx:.1f} {hy-14:.1f} L{hx-420:.1f} {hy-60:.1f} L{hx-420:.1f} {hy+90:.1f} L{hx:.1f} {hy+14:.1f}Z" fill="url(#beam)"/>')
    xf = f'translate({s["x"]:.1f} {s["gy"]:.1f}) rotate({s["rot"]:.2f} {s["piv"][0]:.1f} {s["piv"][1]:.1f}) scale({s["sx"]:.3f} {s["sy"]:.3f})'
    o.append(f'<g transform="{xf}">')
    # body group (sagged)
    o.append(f'<g transform="translate(0 {s["sag"]:.1f})">')
    # interior
    cid = ctx.uid("cab")
    ctx.defs.append(f'<clipPath id="{cid}"><path d="{CABIN}"/></clipPath>')
    o.append(f'<path d="{CABIN}" fill="#2c2842"/>')
    o.append(f'<g clip-path="url(#{cid})">'
             '<path d="M-90 -60 L-96 -250 Q -96 -300 -60 -300 L -20 -300 L -20 -60Z" fill="#46406a"/>'
             '<path d="M180 -60 L178 -270 Q 178 -320 214 -320 L 260 -320 L 300 -230 L 300 -60Z" fill="#46406a"/>'
             '<ellipse cx="-150" cy="-250" rx="12" ry="40" fill="none" stroke="#151222" stroke-width="10" transform="rotate(-20 -150 -250)"/>'
             f'{inside}')
    if fight:
        o.append(fight_cloud(40, -270, t, 0.95))
    o.append('</g>')
    # body shell with holes
    o.append(f'<path d="{BODY_OUT} {WIN_F} {DOORWAY} {WIN_R}" fill="{TC}" fill-rule="evenodd" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>')
    o.append(f'<path d="M-340 -100 L 344 -100 L 342 -70 Q 340 -52 318 -52 L -318 -52 Q -338 -52 -340 -70 Z" fill="{TD}" opacity="0.85"/>')
    o.append(f'<path d="M-200 -212 L -30 -212 M 186 -212 L 330 -212" stroke="{TL}" stroke-width="9" stroke-linecap="round" opacity="0.9"/>')
    o.append(checker(-330, -24, -170) + checker(180, 334, -170))
    # wheel arches
    for cx in (-245, 245):
        o.append(f'<path d="M{cx-74} -52 A 74 74 0 0 1 {cx+74} -52 Z" fill="#26222f" stroke="{OL}" stroke-width="6"/>')
    # glass
    o.append(f'<path d="{WIN_F}" fill="url(#glass2)" opacity="0.28" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             '<path d="M-150 -250 L-122 -340 M-96 -250 L-80 -300" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="0.55"/>')
    o.append(f'<path d="{WIN_R}" fill="url(#glass2)" opacity="0.3" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # lights + bumpers
    o.append(f'<ellipse cx="-338" cy="-172" rx="12" ry="18" fill="#fff6c8" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="-338" cy="-172" r="40" fill="url(#taxiglow)"/>'
             f'<rect x="334" y="-196" width="16" height="30" rx="5" fill="#ff4a3a" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="-358" y="-96" width="40" height="24" rx="9" fill="#c9ced8" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="324" y="-96" width="40" height="24" rx="9" fill="#c9ced8" stroke="{OL}" stroke-width="5"/>')
    # snow on the roof
    o.append('<path d="M-150 -400 Q -130 -428 -96 -418 Q -60 -436 -20 -420 L 30 -420 Q 60 -436 100 -420 Q 150 -434 190 -418 Q 240 -432 276 -396 Q 250 -404 232 -404 L -118 -404 Q -140 -404 -150 -400Z" fill="url(#snowg)" stroke="#9fb3d4" stroke-width="4"/>')
    # roof lamp
    o.append('<circle cx="-40" cy="-438" r="90" fill="url(#taxiglow)"/>'
             f'<path d="M-104 -418 L -96 -462 Q -94 -470 -84 -470 L 4 -470 Q 14 -470 16 -462 L 24 -418Z" fill="#fff3a0" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             + "".join(f'<rect x="{-84 + k*20}" y="{-458 + (k%2)*12}" width="12" height="12" fill="#1f1b2a"/>' for k in range(5)))
    # sunroof lid (hinge at x=40)
    la = -110 * s["lid"]
    o.append(f'<g transform="rotate({la:.1f} 40 -410)"><rect x="40" y="-418" width="120" height="14" rx="6" fill="{TD}" stroke="{OL}" stroke-width="5"/></g>')
    o.append(over_roof)
    # sliding door (slides back along the body)
    dx = 176 * s["door"]
    o.append(f'<g transform="translate({dx:.1f} 0)">'
             f'<path d="M-14 -70 L-14 -380 Q -14 -386 -8 -386 L 164 -386 Q 170 -386 170 -380 L 170 -70 Q 170 -64 164 -64 L -8 -64 Q -14 -64 -14 -70Z '
             f'M2 -236 L2 -370 L 154 -370 L 154 -236Z" fill="{TC}" fill-rule="evenodd" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M2 -236 L2 -370 L 154 -370 L 154 -236Z" fill="url(#glass2)" opacity="0.28" stroke="{OL}" stroke-width="4"/>'
             '<path d="M30 -250 L 60 -350 M70 -250 L 88 -310" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="0.5"/>'
             f'<path d="M-14 -100 L 170 -100 L 170 -70 Q 170 -64 164 -64 L -8 -64 Q -14 -64 -14 -70Z" fill="{TD}" opacity="0.85"/>'
             + checker(-10, 168, -170) +
             f'<rect x="120" y="-206" width="34" height="12" rx="5" fill="#e6e9f0" stroke="{OL}" stroke-width="3"/></g>')
    o.append('</g>')   # end sag group
    o.append(wheel(-245, s["wr"]))
    o.append(wheel(245, s["wr"]))
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- world
def backdrop(t):
    o = [f'<rect x="-900" y="-800" width="3200" height="3000" fill="url(#nsky)"/>']
    rnd = random.Random(11)
    for k in range(60):
        x, y = rnd.uniform(-700, 1900), rnd.uniform(0, 900)
        tw_ = 0.5 + 0.5 * math.sin(t * 3 + k)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(1.5, 3.5):.1f}" fill="#ffffff" opacity="{0.35 + 0.5*tw_:.2f}"/>')
    o.append('<circle cx="880" cy="640" r="170" fill="url(#moonglow)"/><circle cx="880" cy="640" r="62" fill="#fff6d6"/>'
             '<circle cx="860" cy="625" r="12" fill="#efe2b8"/><circle cx="900" cy="660" r="8" fill="#efe2b8"/>')
    # far skyline
    for (x, w, h, c) in [(-600, 240, 520, "#27305e"), (-360, 200, 640, "#2c366a"), (-160, 260, 470, "#27305e"), (100, 210, 610, "#2c366a"),
                         (310, 250, 520, "#27305e"), (560, 200, 680, "#2c366a"), (760, 260, 500, "#27305e"), (1020, 220, 600, "#2c366a"),
                         (1240, 260, 540, "#27305e"), (1500, 240, 620, "#2c366a")]:
        top = 1380 - h
        o.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{c}"/>')
        o.append(f'<path d="M{x-6} {top+4} q{w/4:.0f} -22 {w/2:.0f} -6 q{w/4:.0f} -18 {w/2+12:.0f} 2 v10 h{-w-12}z" fill="#dfe8fb"/>')
        r2 = random.Random(x)
        for yy in range(top + 40, 1280, 64):
            for xx in range(x + 24, x + w - 30, 52):
                if r2.random() < 0.45:
                    o.append(f'<rect x="{xx}" y="{yy}" width="24" height="32" rx="3" fill="#ffd77a" opacity="0.9"/>')
                else:
                    o.append(f'<rect x="{xx}" y="{yy}" width="24" height="32" rx="3" fill="#3a4580"/>')
    return "".join(o)


def street():
    o = []
    # back sidewalk with snow
    o.append(f'<rect x="-900" y="1376" width="3200" height="46" fill="url(#snowg)" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-900" y="1418" width="3200" height="14" fill="#a9b6cc" stroke="{OL}" stroke-width="4"/>')
    # lamp post
    lx = 300
    o.append(f'<circle cx="{lx+40}" cy="1000" r="230" fill="url(#lampglow)"/>'
             f'<path d="M{lx+40} 1012 L{lx-60} 1390 L{lx+140} 1390Z" fill="#ffe9a8" opacity="0.12"/>'
             f'<rect x="{lx-9}" y="990" width="18" height="400" fill="#3c3f58" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{lx} 1000 Q {lx} 960 {lx+40} 962" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M{lx} 1000 Q {lx} 960 {lx+40} 962" fill="none" stroke="#3c3f58" stroke-width="8" stroke-linecap="round"/>'
             f'<path d="M{lx+18} 962 h44 l10 30 h-64z" fill="#ffe9a8" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{lx+12} 958 q28 -16 56 0" fill="#dfe8fb" stroke="#9fb3d4" stroke-width="3"/>'
             f'<rect x="{lx-24}" y="1380" width="48" height="14" rx="4" fill="#3c3f58" stroke="{OL}" stroke-width="4"/>')
    # road
    o.append(f'<rect x="-900" y="1432" width="3200" height="130" fill="url(#asph2)"/>')
    for y in (1458, 1520):
        o.append(f'<path d="M-900 {y} H2300" stroke="#e8eef8" stroke-width="10" opacity="0.35" stroke-dasharray="70 30"/>')
    # front snow curb
    o.append(f'<path d="M-900 1572 Q -400 1556 100 1568 Q 600 1580 1100 1564 Q 1600 1552 2300 1568 V{FY+6} H-900Z" fill="url(#snowg)" stroke="{OL}" stroke-width="6"/>')
    rnd = random.Random(4)
    for k in range(26):
        x = -800 + k * 120 + rnd.uniform(-30, 30)
        o.append(f'<ellipse cx="{x:.0f}" cy="{1600 + rnd.uniform(-10, 24):.0f}" rx="{rnd.uniform(16, 34):.0f}" ry="5" fill="#c9d7ee" opacity="0.8"/>')
    # cross-section below
    o.append(f'<rect x="-900" y="{FY}" width="3200" height="600" fill="url(#frozen)"/>')
    o.append(f'<rect x="-900" y="{FY-4}" width="3200" height="30" fill="#e8f0fb" stroke="{OL}" stroke-width="5"/>')
    for k in range(40):
        rx = -800 + k * 80 + (k * 37) % 23
        o.append(f'<ellipse cx="{rx}" cy="{FY + 70 + (k*53) % 200}" rx="{9 + k % 5}" ry="{5 + k % 3}" fill="#3e2f28" opacity="0.7"/>')
    o.append(f'<path d="M-900 {FY+170} H2300" stroke="{OL}" stroke-width="62"/><path d="M-900 {FY+170} H2300" stroke="#aab4c0" stroke-width="48"/>'
             f'<path d="M-900 {FY+157} H2300" stroke="#dbe2ea" stroke-width="7"/>')
    for x in (-200, 500, 1200):
        o.append(f'<rect x="{x}" y="{FY+134}" width="22" height="72" rx="4" fill="#8b96a4" stroke="{OL}" stroke-width="5"/>')
    # icicle-ish frost line
    return "".join(o)


def bank_left():
    return (f'<path d="M-700 {FY} Q -520 {FY-60} -330 {FY-120} Q -120 {FY-178} 40 {FY-150} Q 190 {FY-120} 300 {FY} Z" fill="url(#snowg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-300 {FY-112} Q -120 {FY-164} 30 {FY-140}" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>')


def bank_right():
    return (f'<path d="M930 {FY} Q 1040 {FY-70} 1120 {FY-150} Q 1200 {FY-206} 1290 {FY-200} Q 1400 {FY-190} 1500 {FY-120} Q 1640 {FY-40} 1800 {FY} Z" fill="url(#snowg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M1140 {FY-160} Q 1210 {FY-196} 1290 {FY-190}" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>')


def lip(x, y, rx, ry):
    return (f'<path d="M{x-rx} {FY+2} Q {x-rx*0.8} {y} {x} {y} Q {x+rx*0.8} {y} {x+rx} {FY+2}Z" fill="url(#snowg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x-rx*0.5} {y+12} Q {x} {y+2} {x+rx*0.45} {y+12}" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>')


def snowfall(t, front=False):
    rnd = random.Random(21 if not front else 22)
    o = []
    n = 90 if not front else 14
    for k in range(n):
        x0, y0 = rnd.uniform(-700, 1900), rnd.uniform(0, 2000)
        v = rnd.uniform(70, 140) * (1.8 if front else 1)
        y = (y0 + t * v) % 1900 + 200
        x = x0 + 30 * math.sin(t * 1.3 + k) - t * 20
        r = rnd.uniform(3, 7) * (2.2 if front else 1)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#ffffff" opacity="{0.55 if front else 0.85}"/>')
    return "".join(o)


# ---------------------------------------------------------------- grumpo
def g_state(t):
    g = dict(mode="out", x=GSTART[0], y=GSTART[1], ex="grumpy", face=None, look=(1, 0), rot=0.0, sx=1.0, sy=1.0,
             hl=None, hr=None, cap=0.0, snow=0.0, depth=2000, rc=None)
    ts = taxi_state(t)
    if t < T_DASH0:
        g["x"] += 2.5 * math.sin(t * 60) * (1 if t < T_GLARE0 else 0)
        k = math.sin(t * 16)
        g["hr"] = (g["x"] + 120 + 26 * k, g["y"] - 175)
        g["hl"] = (g["x"] - 132, g["y"] + 40)
        if t < T_ARR:
            g["look"] = (1, -0.2)
        elif t < T_GLARE0:
            g["look"] = (1, 0.1)
        elif t < T_GLARE1:
            g["face"] = "glare"
        else:
            g["ex"], g["look"] = "suspicious", (1, 0)
            g["hr"] = (g["x"] + 140, g["y"] - 40)
        return g
    if t < T_MEET:
        p = eout(seg(t, T_DASH0, T_MEET))
        g["x"] = lerp(GSTART[0], 445, p)
        g["rot"] = 12 * math.sin(math.pi * p)
        g["y"] = GSTART[1] - 30 * abs(math.sin(p * math.pi * 2))
        g["ex"], g["look"] = "angry", (1, 0)
        g["hr"] = (g["x"] + 150, g["y"] - 30 + 10 * math.sin(t * 40))
        g["hl"] = (g["x"] - 140, g["y"] + 20)
        return g
    if t < T_GJ0:
        g["x"] = 445
        g["hl"] = (g["x"] - 132, g["y"] + 40)
        n = n_state(t)
        if t < T_PUSH:
            g["face"] = None
            g["ex"], g["look"] = "smug", (1, 0)
            g["hr"] = (n["x"] - 92, n["y"] - 4)
            g["sx"], g["sy"] = squash(t, T_MEET, 0.25, -0.1)
        elif t < T_PUSH + 0.25:
            p = seg(t, T_PUSH, T_PUSH + 0.25)
            g["ex"] = "angry"
            g["hr"] = (lerp(n_state(T_PUSH)["x"] - 92, 760, eout(p)), g["y"] - 4)
            g["rot"] = 8 * math.sin(math.pi * p)
        else:
            g["ex"], g["look"] = "smug", (1, 0)
            if T_CLAP <= t < T_CLAP + 0.4:
                k = abs(math.sin((t - T_CLAP) * math.pi * 5))
                g["hl"] = (g["x"] - 40 - 50 * k, g["y"] + 20)
                g["hr"] = (g["x"] + 40 + 50 * k, g["y"] + 20)
            else:
                g["hr"] = (g["x"] + 132, g["y"] + 40)
            if t >= T_SLIDE1:
                g["face"] = "bliss"
        return g
    if t < T_GJ1:
        p = seg(t, T_GJ0, T_GJ1)
        dst = tw(G_SEAT[0], G_SEAT[1], taxi_state(T_GJ1))
        g["x"], g["y"] = arc(eio(p), (445, GSTART[1]), dst, 200)
        g["rot"] = 25 * math.sin(math.pi * p)
        g["ex"] = "smug"
        g["depth"] = 2000
        return g
    if t < T_CORK:
        g["mode"] = "in"
        g["x"], g["y"] = G_SEAT
        g["sx"], g["sy"] = squash(t, T_GJ1, 0.3, 0.2)
        g["ex"], g["look"] = "smug", (-1, 0)
        if t >= T_DC1:
            g["face"] = "bliss"
            hu = eback(seg(t, T_DC1, T_DC1 + 0.3))
            g["hl"] = (G_SEAT[0] - 92, G_SEAT[1] - 40 - 40 * hu)
            g["hr"] = (G_SEAT[0] + 92, G_SEAT[1] - 40 - 40 * hu)
        if t >= T_HIT - 0.05:
            g["face"] = None
            g["ex"], g["look"] = "shock", (1, 0)
            g["hl"] = g["hr"] = None
        return g
    if t < T_LAND:
        p = seg(t, T_CORK, T_LAND)
        st = tw(SUNROOF[0], SUNROOF[1] + 40, taxi_state(T_CORK))
        g["x"], g["y"] = arc(p, st, GBURY, 250)
        g["rot"] = -540 * eio(p) - 180 * 0 + 0
        g["rot"] = -180 - 360 * eio(p) + 360  # ends at 180 (upside down)
        g["ex"] = "shock"
        g["depth"] = 2500
        g["hl"] = (g["x"] - 150, g["y"] - 60 * math.sin(t * 30))
        g["hr"] = (g["x"] + 150, g["y"] + 60 * math.sin(t * 30))
        return g
    if t < T_GOUT0:
        g["x"], g["y"] = GBURY
        g["y"] += 6 * math.sin(t * 30) * (1 if t > T_LAND + 0.2 else 0)
        g["rot"] = 180 + 6 * math.sin(t * 25)
        g["ex"] = "angry"
        g["buried"] = True
        g["depth"] = 2500
        return g
    if t < T_GOUT1:
        p = seg(t, T_GOUT0, T_GOUT1)
        g["x"], g["y"] = arc(eout(p), GBURY, GSTAND2, 160)
        g["rot"] = 180 + 180 * eout(p)
        g["ex"] = "shock"
        g["cap"] = 1.0
        return g
    if t < T_STOMP0:
        g["x"], g["y"] = GSTAND2
        g["sx"], g["sy"] = squash(t, T_GOUT1, 0.3, 0.2)
        g["ex"] = "shock" if t < T_GOUT1 + 0.15 else "angry"
        g["look"] = (1, 0)
        g["cap"] = 1.0
        g["hl"] = (g["x"] - 132, g["y"] + 40)
        g["hr"] = (g["x"] + 132, g["y"] + 40)
        return g
    if t < T_SQ0:
        p = seg(t, T_STOMP0, T_STOMP1)
        g["x"] = lerp(GSTAND2[0], G_DOORSTAND[0], p)
        g["y"] = GSTAND2[1] - 22 * abs(math.sin(p * math.pi * 3))
        g["rot"] = 6 * math.sin(p * math.pi * 3)
        g["ex"], g["look"] = "angry", (1, -0.3)
        g["cap"] = 1.0
        g["hl"] = (g["x"] - 130, g["y"] + 30)
        g["hr"] = (g["x"] + 130, g["y"] + 30)
        if t >= T_STOMP1:
            g["x"], g["y"] = G_DOORSTAND
            dpos = tw(-14 + 176 * ts["door"], -200, ts)
            g["hr"] = (dpos[0] + 12, dpos[1])
        return g
    if t < T_SQ1:
        p = seg(t, T_SQ0, T_SQ1)
        dst = tw(G_SEAT2[0], G_SEAT2[1], taxi_state(T_SQ1))
        g["x"], g["y"] = arc(eio(p), G_DOORSTAND, dst, 140)
        g["sx"], g["sy"] = 1 - 0.1 * math.sin(math.pi * p), 1 + 0.08 * math.sin(math.pi * p)
        g["ex"] = "angry"
        g["cap"] = 1.0
        g["depth"] = 2000
        return g
    if t < T_F0:
        g["mode"] = "in"
        g["x"], g["y"] = G_SEAT2
        sq = 0.0
        for tb in (T_BANG1, T_BANG2):
            sq = max(sq, math.sin(math.pi * seg(t, tb, tb + 0.15)) if tb <= t < tb + 0.15 else 0)
        g["sx"], g["sy"] = 0.92 - 0.06 * sq, 1.06 + 0.05 * sq
        g["ex"], g["look"] = "angry", (-1, 0)
        g["cap"] = 1.0
        return g
    if t < T_F1:
        g["mode"] = "hidden"
        return g
    if t < T_DO4 + 0.1:
        g["mode"] = "in"
        g["x"], g["y"] = G_SEAT2
        g["sx"], g["sy"] = 0.92, 1.06
        g["rot"] = -8
        g["face"] = "dizzy" if t < T_DING else None
        g["ex"], g["look"] = ("suspicious", (0, 1)) if t < T_SPIN0 + 0.3 else ("shock", (0, 1))
        return g
    if t < T_HOP1:
        p = seg(t, T_HOP0, T_HOP1)
        st = tw(G_SEAT2[0], G_SEAT2[1], taxi_state(T_HOP0))
        g["x"], g["y"] = arc(eio(p), st, G_PUSH, 160)
        g["rot"] = -20 * math.sin(math.pi * p)
        g["ex"] = "angry"
        g["depth"] = 2000
        return g
    if t < T_ZOOM0:
        g["x"], g["y"] = G_PUSH
        g["x"] += 3 * math.sin(t * 50)
        g["rot"] = -12
        g["sx"], g["sy"] = squash(t, T_HOP1, 0.25, 0.18)
        g["face"] = "strain" if t >= T_P0 else None
        g["ex"] = "angry"
        bump = tw(346, -86, ts)
        g["hl"] = (bump[0] + 6, bump[1] + 4)
        g["hr"] = (bump[0] + 16, bump[1] + 40)
        g["snow"] = seg(t, T_P0 + 0.2, T_P1 - 0.1)
        return g
    if t < T_GUP0:
        p = eout(seg(t, T_ZOOM0, T_FALL1))
        g["x"] = lerp(G_PUSH[0], G_FALL[0], p)
        g["y"] = G_PUSH[1]
        g["rot"] = lerp(-12, -95, ein(seg(t, T_ZOOM0, T_FALL1)))
        g["ex"] = "shock"
        g["snow"] = 1.0
        g["hl"] = (g["x"] - 160 * p - 30, g["y"] - 40 + 60 * p)
        g["hr"] = (g["x"] - 100 * p + 40, g["y"] - 120 + 120 * p)
        if t >= T_FALL1:
            g["hl"] = (g["x"] - 170, g["y"] + 70)
            g["hr"] = (g["x"] + 30, g["y"] - 130)
        if t >= T_RC1:
            g["rc"] = ("lay",)
        return g
    # get up with the bill
    p = eout(seg(t, T_GUP0, T_GUP1))
    g["x"], g["y"] = G_FALL
    g["rot"] = lerp(-95, 0, p)
    g["snow"] = lerp(1.0, 0.45, p)
    g["ex"] = "shock" if t < T_SHOCK else "grumpy"
    g["look"] = (0, 1)
    L = lerp(40, 250, eout(seg(t, T_UNROLL0, T_UNROLL1)))
    g["rc"] = ("hold", L)
    g["hl"] = (g["x"] - 50, g["y"] + 36)
    g["hr"] = (g["x"] + 50, g["y"] + 36)
    if t >= T_SHOCK:
        g["face"] = "bulge"
        g["sy"] = 1 + 0.08 * math.sin(math.pi * seg(t, T_SHOCK, T_SHOCK + 0.25))
    if t >= T_GLOOK:
        g["face"] = None
        g["ex"], g["look"] = ("suspicious", (-1, 0)) if t < T_GANG else ("angry", (-1, 0))
    return g


# ---------------------------------------------------------------- nibbo
def n_state(t):
    n = dict(mode="out", x=NSTART[0], y=NSTART[1], ex="happy", face=None, look=(-1, 0), rot=0.0, sx=1.0, sy=1.0,
             hands=None, ball=0.0, depth=2000, snow=0.0)
    if t < T_DASH0:
        hop = abs(math.sin(t * 9)) if t < T_GLARE0 else 0
        n["y"] = NSTART[1] - 40 * hop
        k = math.sin(t * 18)
        n["hands"] = [(n["x"] - 100 + 16 * k, n["y"] - 150), (n["x"] + 100 - 16 * k, n["y"] - 150)]
        n["face"] = "excited"
        if T_GLARE0 <= t < T_GLARE1:
            n["face"] = "frown"
            n["hands"] = None
        elif t >= T_GLARE1:
            n["face"] = "frown"
            n["hands"] = None
            n["look"] = (-1, -0.3)
        return n
    if t < T_MEET:
        p = eout(seg(t, T_DASH0, T_MEET))
        n["x"] = lerp(NSTART[0], 730, p)
        n["y"] = NSTART[1] - 26 * abs(math.sin(p * math.pi * 2))
        n["rot"] = -12 * math.sin(math.pi * p)
        n["face"] = "frown"
        n["hands"] = [(n["x"] - 110, n["y"] - 40), (n["x"] + 90, n["y"] + 10)]
        return n
    if t < T_PUSH:
        n["x"] = 730 + 14 * seg(t, T_MEET, T_PUSH)
        n["depth"] = 1990
        n["face"] = "squish"
        n["sx"], n["sy"] = 1.14, 0.9
        n["hands"] = [(n["x"] - 120 + 10 * math.sin(t * 40), n["y"] - 30), (n["x"] + 110, n["y"] - 60 + 14 * math.sin(t * 34))]
        return n
    if t < T_SLIDE1:
        p = seg(t, T_PUSH, T_SLIDE1)
        n["x"] = lerp(744, NBURY[0] - 40, eout(p))
        n["rot"] = 900 * eout(p)
        n["ex"] = "dizzy"
        return n
    if t < T_SB0:
        n["x"], n["y"] = NBURY
        n["buried"] = True
        n["ex"] = "dizzy"
        if t >= T_NPEEK:
            n["ex"] = None
            n["face"] = "sly" if t > T_NPEEK + 0.15 else "frown"
            n["look"] = (-1, -0.4)
        n["depth"] = 2600
        return n
    if t < T_HIT:
        # giant snowball
        if t < T_SB1:
            p = eback(seg(t, T_SB0, T_SB1))
            R = 150
            n["x"], n["y"] = lerp(NBURY[0], SB_TOP[0], seg(t, T_SB0, T_SB1)), lerp(NBURY[1] + 40, SB_TOP[1] - R + 20, p)
        elif t < T_ROLL0:
            R = 150
            n["x"], n["y"] = SB_TOP[0] + 5 * math.sin(t * 30), SB_TOP[1] - R + 20
        else:
            p = seg(t, T_ROLL0, T_HIT)
            R = lerp(150, 188, p)
            q = ein(p) * 0.5 + 0.5 * p * p
            n["x"] = lerp(SB_TOP[0], SB_HIT[0], q)
            n["y"] = lerp(SB_TOP[1] - 150 + 20, SB_HIT[1], q) - 50 * math.sin(math.pi * q) * 0.3
        n["ball"] = R
        n["face"] = "frown"
        n["look"] = (-1, 0.2)
        n["depth"] = 2600
        return n
    if t < T_NIN1:
        p = seg(t, T_NIN0 - 0.15, T_NIN1)
        dst = tw(N_SEAT[0], N_SEAT[1], taxi_state(T_NIN1))
        n["x"], n["y"] = arc(eio(p), SB_HIT, dst, 140)
        n["rot"] = -360 * eio(p)
        n["ex"] = "joy"
        n["depth"] = 2000
        return n
    if t < T_SQ0:
        n["mode"] = "in"
        n["x"], n["y"] = N_SEAT
        n["sx"], n["sy"] = squash(t, T_NIN1, 0.3, 0.2)
        n["face"] = "chill"
        if t >= T_STOMP1 - 0.2:
            n["face"], n["look"] = "gasp", (-1, 0.4)
        return n
    if t < T_F0:
        n["mode"] = "in"
        p = eio(seg(t, T_SQ0, T_SQ1))
        n["x"], n["y"] = lerp(N_SEAT[0], N_FRONT[0], p), lerp(N_SEAT[1], N_FRONT[1], p)
        n["sx"], n["sy"] = lerp(1, 0.88, p), lerp(1, 1.1, p)
        n["face"], n["look"] = ("gasp", (1, 0)) if t < T_SQ1 else ("frown", (1, 0))
        return n
    if t < T_F1:
        n["mode"] = "hidden"
        return n
    if t < T_DO4 + 0.1:
        n["mode"] = "in"
        n["x"], n["y"] = N_FRONT
        n["sx"], n["sy"] = 0.88, 1.1
        n["rot"] = 10
        n["ex"] = "dizzy" if t < T_DING else None
        n["face"] = None if t < T_DING else "gasp"
        n["look"] = (0, 1)
        return n
    if t < T_HOP1:
        p = seg(t, T_HOP0 + 0.05, T_HOP1)
        st = tw(N_FRONT[0], N_FRONT[1], taxi_state(T_HOP0))
        n["x"], n["y"] = arc(eio(p), st, N_PUSH, 170)
        n["rot"] = 30 * math.sin(math.pi * p)
        n["face"] = "frown"
        n["depth"] = 2100
        return n
    if t < T_ZOOM0:
        n["x"], n["y"] = N_PUSH
        n["x"] += 3 * math.sin(t * 50 + 1)
        n["y"] += 3 * math.sin(t * 50 + 1)
        n["rot"] = -14
        n["face"] = "push" if t >= T_P0 else "frown"
        n["look"] = (-1, 0)
        ts = taxi_state(t)
        a = tw(320, -300, ts)
        n["hands"] = [(a[0] + 10, a[1]), (a[0] + 20, a[1] + 40)]
        n["depth"] = 2100
        return n
    if t < T_NUP0:
        p = seg(t, T_ZOOM0 + 0.05, T_FALL1 + 0.1)
        n["x"], n["y"] = arc(eio(p), N_PUSH, N_FALL, 30)
        n["rot"] = lerp(-14, -95, eio(p))
        n["ex"] = "dizzy" if t > T_FALL1 + 0.1 else None
        n["face"] = None if t > T_FALL1 + 0.1 else "gasp"
        n["depth"] = 2100
        return n
    if t < T_TIP0:
        p = eout(seg(t, T_NUP0, T_NUP1))
        n["x"], n["y"] = N_FALL
        n["rot"] = lerp(-95, 0, p)
        n["face"], n["look"] = "gasp", (1, 0.2)
        if t >= T_NSLY:
            n["face"], n["look"] = "sly", (1, 0)
        return n
    p = seg(t, T_TIP0, T_TIP1)
    n["x"] = lerp(N_FALL[0], 260, p)
    n["y"] = N_FALL[1] - 26 * abs(math.sin(p * math.pi * 6))
    n["rot"] = 8 * math.sin(p * math.pi * 6)
    n["face"], n["look"] = "sly", (1, 0)
    n["hands"] = [(n["x"] - 60, n["y"] - 110), (n["x"] + 70, n["y"] - 100)]
    return n


# ---------------------------------------------------------------- draw helpers
def draw_grumpo(ctx, g, t, x, y, rot):
    o = []
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, 0.0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    o.append(snow_face(x, y, rot, g.get("snow", 0)))
    o.append(snow_cap(x, y, rot, GS, g.get("cap", 0)))
    return "".join(o)


def draw_nibbo(ctx, n, t, x, y, rot):
    o = []
    ex = n["ex"] if n["face"] is None else "none"
    if ex is None:
        ex = "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    return "".join(o)


def g_arms(g, x=None, y=None):
    o = []
    gx = g["x"] if x is None else x
    gy = g["y"] if y is None else y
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


def n_arms(n):
    if not n["hands"]:
        return ""
    o = []
    for k, (hx, hy) in enumerate(n["hands"]):
        side = -1 if hx < n["x"] else 1
        o.append(arm(n["x"] + side * NR * 0.8, n["y"] + 10, hx, hy, NS, 9, -6 if hy < n["y"] else 10))
    for (hx, hy) in n["hands"]:
        o.append(hand(hx, hy, NB, 13))
    return "".join(o)


def snowball(ctx, n, t):
    R = n["ball"]
    x, y = n["x"], n["y"]
    spin = -(x - SB_TOP[0]) / R * 57.3
    o = [shadow(x, (FY if x < 1150 else FY - 150) + 2, R * 0.9, 1.0) if t >= T_SB1 else ""]
    o.append(f'<g transform="translate({x:.1f} {y:.1f})"><circle r="{R:.1f}" fill="url(#snowg)" stroke="{OL}" stroke-width="7"/>'
             f'<g transform="rotate({spin:.1f})">'
             + "".join(f'<circle cx="{R*0.7*math.cos(k*1.3):.1f}" cy="{R*0.7*math.sin(k*1.3):.1f}" r="{R*0.12:.1f}" fill="#d3def2"/>' for k in range(6)) +
             f'</g><ellipse cx="{-R*0.45:.1f}" cy="{-R*0.5:.1f}" rx="{R*0.22:.1f}" ry="{R*0.1:.1f}" fill="#ffffff" transform="rotate(-35 {-R*0.45:.1f} {-R*0.5:.1f})"/></g>')
    # nibbo's face peeking out of a hole in front
    o.append(f'<circle cx="{x - R*0.1:.1f}" cy="{y + R*0.05:.1f}" r="{NR*0.82:.1f}" fill="#cfdcf0" stroke="#9fb3d4" stroke-width="6"/>')
    o.append(draw_nibbo(ctx, dict(n, sx=0.8, sy=0.8), t, x - R * 0.1, y + R * 0.05, 3 * math.sin(t * 20)))
    # snow crumbs on the rim of the hole
    for k in range(7):
        a = k * 0.9 + 0.3
        o.append(f'<circle cx="{x - R*0.1 + NR*0.8*math.cos(a):.1f}" cy="{y + R*0.05 + NR*0.8*math.sin(a):.1f}" r="16" fill="#ffffff" stroke="#9fb3d4" stroke-width="3"/>')
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (545, 1225, 1.30)), (1.0, (545, 1225, 1.30)), (1.9, (560, 1230, 1.32)), (2.45, (580, 1240, 1.38)),
      (2.9, (640, 1240, 1.34)), (3.6, (720, 1235, 1.28)), (4.3, (620, 1230, 1.34)), (4.9, (800, 1215, 1.24)),
      (5.8, (840, 1215, 1.22)), (6.5, (720, 1220, 1.22)), (7.0, (500, 1215, 1.22)), (7.6, (420, 1235, 1.28)),
      (8.3, (430, 1240, 1.30)), (9.1, (560, 1230, 1.32)), (10.0, (560, 1220, 1.40)), (11.6, (560, 1222, 1.40)),
      (12.6, (620, 1230, 1.32)), (13.2, (800, 1240, 1.32)), (14.4, (810, 1240, 1.34)), (15.2, (830, 1270, 1.32)),
      (16.6, (880, 1320, 1.45)), (17.5, (760, 1320, 1.36)), (19.0, (780, 1320, 1.40))]
SHAKES = [(T_ARR, 6, 0.2), (T_MEET, 6, 0.2), (T_SLIDE1, 10, 0.25), (T_GJ1, 8, 0.2), (T_HIT, 22, 0.45), (T_LAND, 12, 0.3),
          (T_NIN1, 6, 0.2), (T_YANK, 6, 0.15), (T_BANG1, 8, 0.15), (T_BANG2, 8, 0.15), (T_FALL1, 10, 0.25), (T_RC1, 4, 0.15)]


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
    if T_F0 <= t < T_F1:
        amp = max(amp, 4)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


def fare(t):
    val, bt = None, None
    for (tt, v) in FARES:
        if t >= tt:
            val, bt = v, tt
    return val, bt


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    L = [backdrop(t), snowfall(t), street()]
    L.append(bank_left())
    L.append(bank_right())
    ts = taxi_state(t)
    g = g_state(t)
    n = n_state(t)

    # occupants (taxi local)
    inside = []
    if n["mode"] == "in":
        inside.append(draw_nibbo(ctx, n, t, n["x"], n["y"], n["rot"]))
    if g["mode"] == "in":
        inside.append(draw_grumpo(ctx, g, t, g["x"], g["y"], g["rot"]))
        inside.append(g_arms(g))
    over = ""
    if T_F0 <= t < T_F1:
        # fists popping out of the open sunroof
        o = []
        for k in range(3):
            ph = (t * 2.6 + k * 0.37) % 1
            if ph < 0.5:
                h = math.sin(ph * 2 * math.pi) * 90
                fx = 70 + 40 * k
                col, stc = (GFILL, OL) if k != 1 else (NB, NS)
                o.append(arm(fx, -400, fx + 10 * math.sin(t * 30 + k), -400 - h, INK if k != 1 else NS, 12 if k != 1 else 9, 0))
                o.append(f'<circle cx="{fx + 10*math.sin(t*30+k):.1f}" cy="{-400 - h:.1f}" r="{20 if k != 1 else 16}" fill="{col}" stroke="{stc}" stroke-width="5"/>')
        over = "".join(o)
    ents = [(TY, draw_taxi(ctx, ts, t, "".join(inside), over, fight=(T_F0 <= t < T_F1)))]

    # grumpo outside
    if g["mode"] == "out":
        s = ""
        if g["depth"] < 2400 and abs(g["y"] - (FY - GR)) < 40 and not g.get("buried"):
            s += shadow(g["x"], FY + 2, 140, 1.0)
        s += draw_grumpo(ctx, g, t, g["x"], g["y"], g["rot"])
        s += g_arms(g)
        if g.get("buried"):
            s += lip(GBURY[0], FY - 70, 200, 0)
        ents.append((g["depth"], s))
    # nibbo outside
    if n["mode"] == "out":
        s = ""
        if n["ball"] > 0:
            s = snowball(ctx, n, t)
        else:
            if not n.get("buried") and abs(n["y"] - (FY - NR)) < 40:
                s += shadow(n["x"], FY + 2, 120, 1.0)
            s += draw_nibbo(ctx, n, t, n["x"], n["y"], n["rot"])
            s += n_arms(n)
            if n.get("buried"):
                s += lip(NBURY[0], FY - 78, 170, 0)
        ents.append((n["depth"], s))
    ents.sort(key=lambda e: e[0])
    L += [e[1] for e in ents]

    # receipt
    if g.get("rc"):
        if g["rc"][0] == "lay":
            L.append(receipt(g["x"] - 10, g["y"] - 120, 120, -80))
        else:
            L.append(receipt(g["x"], g["y"] + 26, g["rc"][1], 0))
            L.append(hand(g["x"] - 50, g["y"] + 36, GFILL, 16) + hand(g["x"] + 50, g["y"] + 36, GFILL, 16))
    elif T_RC0 <= t < T_RC1:
        p = seg(t, T_RC0, T_RC1)
        st = tw(330, -300, taxi_state(T_RC0))
        dst = (G_FALL[0] - 10, G_FALL[1] - 120)
        x, y = arc(eout(p), st, dst, 260)
        x += 40 * math.sin(p * 14) * (1 - p)
        L.append(receipt(x, y, 120, -80 * p + 40 * math.sin(p * 12) * (1 - p)))

    FX = []
    # arrival skid
    FX.append(snowpuff(TXS + 300, TY - 20, seg(t, T_ARR - 0.2, T_ARR + 0.5), 0.8))
    FX.append(speed_lines(TXS + 380, TY - 200, 180, 1 - seg(t, 0.5, T_ARR)))
    FX.append(glint(TXS - 40, TY - 470, seg(t, T_ARR, T_ARR + 0.5), 1.2))
    # glare
    if T_GLARE0 + 0.05 <= t < T_GLARE1:
        FX.append(zap(GSTART[0] + 110, NSTART[0] - 100, FY - 150, t, 1 - seg(t, T_GLARE1 - 0.15, T_GLARE1)))
    FX.append(glint(TXS + 80, TY - 230, seg(t, T_DOOR1, T_DOOR1 + 0.5), 1.0))
    # stiff arm + shove
    FX.append(impact(730 - 80, FY - NR - 4, seg(t, T_MEET, T_MEET + 0.25)))
    if T_PUSH <= t < T_SLIDE1:
        nn = n_state(t)
        FX.append(ice_spray(nn["x"] - 60, FY - 10, t, 1 - seg(t, T_SLIDE1 - 0.2, T_SLIDE1), -1))
        FX.append(speed_lines(nn["x"] - 120, nn["y"], 0, 0.8 * (1 - seg(t, T_SLIDE1 - 0.3, T_SLIDE1))))
    FX.append(snowpuff(NBURY[0], FY - 60, seg(t, T_SLIDE1 - 0.05, T_SLIDE1 + 0.5), 1.1))
    FX.append(chunks(NBURY[0], FY - 80, seg(t, T_SLIDE1, T_SLIDE1 + 0.6), 8, 0.8, 5))
    # grumpo lands in the seat
    FX.append(snowpuff(TXS + 80, TY - 40, seg(t, T_GJ1, T_GJ1 + 0.4), 0.6))
    # snowball emerges
    FX.append(snowpuff(SB_TOP[0], SB_TOP[1] - 40, seg(t, T_SB0 + 0.1, T_SB0 + 0.6), 1.2))
    FX.append(chunks(NBURY[0], FY - 80, seg(t, T_SB0, T_SB0 + 0.6), 10, 0.8, 9))
    FX.append(symbol(SB_TOP[0] - 20, SB_TOP[1] - 360, "!", seg(t, T_SB1 - 0.1, T_SB1 + 0.5)))
    if T_ROLL0 <= t < T_HIT:
        nn = n_state(t)
        FX.append(speed_lines(nn["x"] + nn["ball"] + 30, nn["y"], 180, 0.8))
    # the hit
    FX.append(impact(SB_HIT[0] - 170, SB_HIT[1] - 20, seg(t, T_HIT, T_HIT + 0.35)))
    FX.append(chunks(SB_HIT[0] - 60, SB_HIT[1], seg(t, T_HIT, T_HIT + 0.9), 18, 1.2, 13))
    FX.append(snowpuff(SB_HIT[0] - 40, SB_HIT[1] + 60, seg(t, T_HIT, T_HIT + 0.6), 1.4))
    sr = tw(SUNROOF[0], SUNROOF[1], taxi_state(T_CORK))
    FX.append(impact(sr[0], sr[1] - 20, seg(t, T_CORK, T_CORK + 0.25), "#ffffff"))
    if T_CORK <= t < T_LAND:
        gg = g_state(t)
        FX.append(speed_lines(gg["x"] + 90, gg["y"] + 90, -130, 0.7))
    FX.append(snowpuff(GBURY[0], FY - 80, seg(t, T_LAND - 0.03, T_LAND + 0.5), 1.4))
    FX.append(chunks(GBURY[0], FY - 100, seg(t, T_LAND, T_LAND + 0.7), 12, 1.0, 17))
    FX.append(chunks(GBURY[0], FY - 100, seg(t, T_GOUT0, T_GOUT0 + 0.6), 10, 0.9, 19))
    FX.append(symbol(GSTAND2[0] + 10, GSTAND2[1] - 230, "!", seg(t, T_GOUT1 - 0.05, T_GOUT1 + 0.55)))
    # door bangs
    for tb in (T_BANG1, T_BANG2):
        bp = tw(-14, -230, ts)
        FX.append(impact(bp[0] + 176 * ts["door"], bp[1], seg(t, tb + 0.06, tb + 0.3)))
    # stuck
    FX.append(glint(TXS - 40, TY - 480, seg(t, T_DING, T_DING + 0.5), 1.1))
    if T_SPIN0 <= t < T_SPIN1 or T_P0 <= t < T_ZOOM0:
        wpos = tw(245, 0, ts)
        rnd = random.Random(int(t * 30))
        for k in range(10):
            p = ((t * 2.8) + k / 10) % 1
            ang = math.radians(rnd.uniform(-40, -5))
            d = 40 + 300 * p
            FX.append(f'<circle cx="{wpos[0] + 60 + d*math.cos(ang):.1f}" cy="{TY - 50 + d*math.sin(ang)*0.6 + 120*p*p:.1f}" r="{14 - 6*p:.1f}" fill="#ffffff" stroke="#9fb3d4" stroke-width="3" opacity="{1-p:.2f}"/>')
    gs = tw(G_SEAT2[0], G_SEAT2[1], ts)
    FX.append(symbol(gs[0] - 110, gs[1] - 230, "?", seg(t, T_SPIN0 + 0.25, T_SPIN1 + 0.2), "#ffffff"))
    # zoom away
    if T_ZOOM0 <= t < T_ZOOM1:
        FX.append(speed_lines(ts["x"] + 380, TY - 200, 180, 1.0))
        FX.append(speed_lines(ts["x"] + 380, TY - 120, 180, 1.0))
    FX.append(snowpuff(TXS + 280, TY - 30, seg(t, T_ZOOM0, T_ZOOM0 + 0.6), 1.2))
    FX.append(snowpuff(G_FALL[0] - 120, FY - 30, seg(t, T_FALL1 - 0.05, T_FALL1 + 0.45), 1.0))
    FX.append(snowpuff(N_FALL[0] - 80, FY - 30, seg(t, T_FALL1 + 0.05, T_FALL1 + 0.55), 0.8))
    FX.append(symbol(G_FALL[0] + 20, G_FALL[1] - 230, "!", seg(t, T_SHOCK, T_SHOCK + 0.7)))
    FX.append(symbol(G_FALL[0] - 130, G_FALL[1] - 200, "?", seg(t, T_GLOOK, T_GLOOK + 0.5), "#ffffff"))
    L += FX
    L.append(snowfall(t, True))

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    layers = [hook_title(t + 0.12, "Grumpo vs Nibbo:", "LAST TAXI HOME")]
    val, bt = fare(t)
    if val:
        layers.append(counter(t, val, "FARE", bump_t=bt))
    return overlay(svg, *layers)


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "zoom", 0.7, 1.0); sfx(0.02, "wind", 0.5, 1.0)
    sfx(0.05, "engine", 0.5, 1.3)
    sfx(0.1, "whistle_tune", 0.25, 1.6)
    sfx(0.15, "hop", 0.3, 1.4); sfx(0.5, "hop", 0.3, 1.5)
    sfx(T_ARR - 0.35, "tire_screech", 0.8, 1.1); sfx(T_ARR - 0.05, "snow_crunch", 0.8, 0.8)
    sfx(T_ARR, "shine", 0.5, 1.1)
    sfx(T_GLARE0, "shock", 0.6, 1.2); sfx(T_GLARE0 + 0.25, "shock", 0.5, 1.4)
    sfx(T_DOOR0, "metro_door", 0.8, 1.2); sfx(T_DOOR1, "ding", 0.6, 1.4)
    for k in range(4):
        sfx(T_DASH0 + 0.05 + k * 0.1, "snow_crunch", 0.6, 1.0 + 0.1 * k)
    sfx(T_DASH0, "whoosh", 0.6, 1.1)
    sfx(T_MEET, "slap", 1.0, 1.0); sfx(T_MEET + 0.02, "squish", 0.7, 1.2); sfx(T_MEET + 0.1, "mff", 0.6, 1.4)
    sfx(T_PUSH, "whoosh", 0.8, 1.0); sfx(T_PUSH + 0.05, "skate_glide", 0.8, 1.2); sfx(T_PUSH + 0.1, "ice_spray", 0.6, 1.2)
    sfx(T_PUSH + 0.2, "yelp", 0.6, 1.5)
    sfx(T_CLAP, "clap", 0.6, 1.0); sfx(T_CLAP + 0.16, "clap", 0.6, 1.05)
    sfx(T_SLIDE1, "snow_thump", 1.1, 1.0); sfx(T_SLIDE1 + 0.02, "poof", 0.6, 0.9)
    sfx(T_SLIDE1 + 0.05, "coin", 0.3, 1.2)
    sfx(T_GJ0, "hop", 0.8, 0.9); sfx(T_GJ0 + 0.05, "whoosh", 0.5, 0.9)
    sfx(T_GJ1, "plop", 0.9, 0.8); sfx(T_GJ1 + 0.03, "creak", 0.7, 0.8); sfx(T_GJ1 + 0.06, "sofa_spring", 0.5, 0.9)
    sfx(T_DC0, "metro_door", 0.8, 1.1)
    sfx(T_DC1 + 0.1, "coin", 0.3, 1.25)
    sfx(T_DC1 + 0.1, "cool", 0.5, 0.9)
    sfx(T_NPEEK, "blip", 0.4, 1.5); sfx(T_NPEEK + 0.15, "sneak", 0.5, 1.2)
    sfx(T_SB0 + 0.05, "snow_thump", 0.9, 1.3); sfx(T_SB0 + 0.1, "poof", 0.7, 1.0); sfx(T_SB0 + 0.15, "rise", 0.6, 1.1)
    sfx(T_SB1, "alert", 0.5, 1.1)
    sfx(T_ROLL0, "rumble", 1.0, 1.0); sfx(T_ROLL0 + 0.1, "ball_roll", 0.8, 0.7)
    sfx(T_HIT, "crunch", 1.1, 0.8); sfx(T_HIT, "snow_thump", 1.2, 0.7); sfx(T_HIT + 0.02, "clank", 0.7, 0.9)
    sfx(T_HIT + 0.04, "metro_door", 0.5, 1.6)
    sfx(T_CORK, "cork_pop", 1.2, 0.8); sfx(T_CORK + 0.03, "whoosh", 0.8, 0.8); sfx(T_CORK + 0.1, "gasp", 0.6, 0.85)
    sfx(T_NIN0, "boing", 0.6, 1.2); sfx(T_NIN1, "plop", 0.7, 1.2)
    sfx(T_LAND, "snow_thump", 1.2, 0.8); sfx(T_LAND + 0.03, "poof", 0.7, 0.8)
    sfx(T_DC2_0, "metro_door", 0.7, 1.2); sfx(T_DC2_1 + 0.05, "coin", 0.3, 1.3)
    sfx(T_DC2_1 + 0.15, "cool", 0.5, 1.3)
    sfx(T_LAND + 0.3, "mff", 0.6, 0.8)
    sfx(T_GOUT0, "poof", 0.8, 0.9); sfx(T_GOUT0 + 0.02, "snow_crunch", 0.8, 0.8); sfx(T_GOUT1, "thud", 0.8, 0.85)
    sfx(T_GOUT1 + 0.1, "grumble", 0.9, 0.85)
    for k in range(3):
        sfx(T_STOMP0 + 0.05 + k * 0.2, "snow_crunch", 0.9, 0.8)
        sfx(T_STOMP0 + 0.05 + k * 0.2, "thud", 0.5, 0.9)
    sfx(T_YANK, "metro_door", 1.0, 1.3)
    sfx(T_SQ0, "strain", 0.8, 0.9); sfx(T_SQ0 + 0.15, "squish", 0.9, 0.8); sfx(T_SQ1, "creak", 0.8, 0.8)
    sfx(T_SQ0 + 0.1, "gasp", 0.5, 1.5)
    sfx(T_BANG1 + 0.06, "door_slam", 0.8, 1.2); sfx(T_BANG1 + 0.08, "bonk", 0.6, 1.0)
    sfx(T_BANG2 + 0.06, "door_slam", 0.8, 1.25); sfx(T_BANG2 + 0.08, "bonk", 0.6, 1.1)
    sfx(T_DC3, "metro_door", 0.6, 1.3)
    sfx(T_F0, "scuffle", 1.0, 1.0); sfx(T_F0 + 0.5, "scuffle", 0.9, 1.1); sfx(T_F0 + 1.0, "scuffle", 0.8, 0.95)
    sfx(T_F0 + 0.2, "sofa_spring", 0.5, 1.0); sfx(T_F0 + 0.7, "sofa_spring", 0.5, 1.2)
    sfx(T_F0 + 0.35, "coin", 0.3, 1.3); sfx(T_F0 + 1.0, "coin", 0.3, 1.35)
    sfx(T_DING, "ding", 0.9, 1.2); sfx(T_DING + 0.1, "robot_beep", 0.5, 1.3)
    sfx(T_SPIN0, "rev", 0.9, 1.0); sfx(T_SPIN0 + 0.05, "whirr", 0.8, 1.0)
    sfx(T_DO4, "metro_door", 0.6, 1.3)
    sfx(T_HOP0, "hop", 0.6, 0.9); sfx(T_HOP0 + 0.08, "hop", 0.6, 1.3)
    sfx(T_HOP1, "snow_crunch", 0.7, 0.9)
    sfx(T_P0, "strain", 0.9, 0.85); sfx(T_P0 + 0.02, "rev", 0.9, 1.05); sfx(T_P0 + 0.1, "whirr", 0.8, 1.1)
    sfx(T_P0 + 0.45, "coin", 0.3, 1.3)
    for k in range(5):
        sfx(T_P0 + 0.3 + k * 0.2, "splat", 0.5, 1.2 + 0.05 * k)
    sfx(T_P0 + 0.7, "strain", 0.8, 0.95); sfx(T_P0 + 0.8, "rev", 0.8, 1.15)
    sfx(T_ZOOM0, "zoom", 1.1, 0.9); sfx(T_ZOOM0 + 0.02, "tire_screech", 0.8, 1.2); sfx(T_ZOOM0 + 0.05, "rev", 0.9, 1.3)
    sfx(T_ZOOM0 + 0.1, "metro_door", 0.5, 1.4)
    sfx(T_FALL1, "snow_thump", 1.0, 0.85); sfx(T_FALL1 + 0.1, "snow_thump", 0.8, 1.2)
    sfx(T_RC0, "printer", 0.8, 1.0); sfx(T_RC0 + 0.3, "flutter", 0.6, 1.0)
    sfx(T_RC1, "ka_ching", 1.0, 1.0); sfx(T_RC1 + 0.02, "plop", 0.4, 1.6)
    sfx(T_GUP0, "snow_crunch", 0.6, 1.0)
    sfx(T_UNROLL0, "unravel", 0.8, 1.2)
    sfx(T_SHOCK, "shock", 0.8, 0.9); sfx(T_SHOCK + 0.02, "gasp", 0.8, 0.8); sfx(T_SHOCK + 0.1, "boing", 0.5, 1.3)
    sfx(T_NUP0, "snow_crunch", 0.5, 1.3); sfx(T_NGASP, "gasp", 0.6, 1.6)
    sfx(T_NSLY, "blip", 0.4, 1.4)
    for k in range(6):
        sfx(T_TIP0 + k * (T_TIP1 - T_TIP0) / 6, "tiptoe", 0.6, 1.1 + 0.03 * k)
    sfx(T_GLOOK, "blip", 0.4, 1.0)
    sfx(T_GANG, "grumble", 1.0, 0.85)
    sfx(T_GANG + 0.15, "wind", 0.5, 1.1)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
