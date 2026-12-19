"""Grumpo & Nibbo — Episode 59: 1 Hole in the Ice, 2 Fishermen (frozen lake, ice fishing, 60 fps).

Side view of a frozen lake with a cross-section: thick ice on top, the water and the lake bed below, so the
viewer sees the fish under the ice. ONE fishing hole in the middle. Grumpo (left) and Nibbo (right) both want it.
'1 thing, 2 people'. Structure F (climbing counter: CATCH 0 -> 0.1 -> 3 -> 250 -> 0 KG). Ending: they share.
  0. Both hop in, rods cross over the hole like swords (CLACK), glare.
  1. Grumpo jumps and SLAMS the ice: a shock ring runs over the ice, Nibbo slips and spins away into a snowbank.
  2. Grumpo fishes alone: a tiny sardine (0.1 KG). Disgusted, he flicks it away — straight into Nibbo's mouth.
  3. Nibbo drops his own line into the same hole; Grumpo flicks it aside, it swings back. A trout takes Nibbo's
     hook; Nibbo yanks — the trout swings out and tail-SLAPS Grumpo's face (fish print) and lands in Nibbo's arms (3 KG).
  4. Grumpo snatches Nibbo's rod and fishes with BOTH. A giant pike rises and bites both hooks: Grumpo is dragged
     into the hole and gets stuck like a cork. Nibbo laughs, Grumpo begs, Nibbo pulls (taffy) — POP!
     The pike flies out after him and crashes on the ice (250 KG).
  5. High-five over the giant fish… the pike wakes up, slaps BOTH faces with its tail/head and dives back into
     the hole (0 KG). Two fish-printed faces look at each other, laugh; Grumpo gives the rod back, they fish
     the same hole together. Heart.
Hook: "1 hole in the ice," / "2 FISHERMEN!". Counter: CATCH.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS = 1080, 1920, 60
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

ICE = 1500.0        # ice top
ICE_B = 1588.0      # ice bottom
WATER = 1534.0      # water level inside the hole
HL, HR = 432.0, 648.0
HC = 540.0
BED = 1975.0        # lake bed
GX0, NX0 = 300.0, 790.0
GY0 = ICE - GR
NY0 = ICE - NR
SNOWB_X = 1045.0
BUCKET_X = 905.0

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


def kf(t, keys, e=eio):
    """keys: [(time, (a,b,..)), ...] piecewise eased interpolation."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            p = e(seg(t, t0, t1))
            return tuple(lerp(a, b, p) for a, b in zip(v0, v1))
    return keys[-1][1]


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


# ---------------------------------------------------------------- times
T_ARR = 0.32
T_GL0, T_GL1 = 0.42, 1.12
T_JMP0, T_SLAM = 1.14, 1.42
T_NSLIDE0, T_NHIT = 1.46, 2.02
T_NPOP0, T_NPOP1 = 2.85, 3.12
T_NSHK0, T_NSHK1 = 3.14, 3.42
T_NWALK0, T_NWALK1 = 3.44, 4.3
T_GSET = 1.75
T_CAST = 2.0
T_SBITE = 3.42
T_YANK1 = 3.72
CATCH1 = 3.98
T_LOOK0 = 4.02
T_FLICK = 4.78
T_GULP = 5.22
T_NCAST = 5.88
T_POKE0, T_POKE1 = 6.55, 6.85
T_TBITE = 7.52
T_NYANK = 7.82
T_TSLAP = 8.08
T_TCATCH = 8.48
CATCH2 = 8.48
T_BUCKET = 8.86
T_SNATCH0, T_SNATCH1 = 9.3, 9.58
T_GCAST = 9.72
T_PRISE0, T_PBITE = 10.0, 10.98
T_TUG = 11.08
T_DRAG0, T_STUCK = 11.38, 11.84
T_NLAUGH0, T_NLAUGH1 = 11.95, 13.0
T_PLEAD = 13.02
T_NSOFT = 13.32
T_NGO0, T_NGO1 = 13.58, 14.0
T_GRIP = 14.05
T_PULL0, T_POP = 14.12, 15.62
T_GLAND = 16.28
T_NLAND = 16.12
T_PAPEX = 16.42
T_PLAND = 16.98
CATCH3 = T_PLAND
T_STARE = 17.7
T_EACH = 18.55
T_GRIN = 18.85
T_HI0, T_HI5 = 19.05, 19.42
T_WAKE = 19.62
T_SLAPN = 19.86
T_SLAPG = 20.1
T_DIVE0, T_SPLASH = 20.32, 20.56
CATCH4 = T_SPLASH
T_SWIM1 = 21.5
T_LOOKB = 21.0
T_LAUGH2 = 21.55
T_GIVE0, T_GIVE1 = 21.95, 22.25
T_CAST2 = 22.35
T_HEART = 22.75
DUR = 24.0


# ---------------------------------------------------------------- defs
EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#0c1430" stop-opacity="0"/><stop offset="1" stop-color="#0c1430" stop-opacity="0.30"/></radialGradient>'
    '<linearGradient id="wsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a8fdc"/><stop offset="0.55" stop-color="#93c4f0"/><stop offset="1" stop-color="#e6f3ff"/></linearGradient>'
    '<radialGradient id="wsun"><stop offset="0.25" stop-color="#fffbe6" stop-opacity="0.95"/><stop offset="0.55" stop-color="#fff2b8" stop-opacity="0.35"/><stop offset="1" stop-color="#fff2b8" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="farmt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9bde6"/><stop offset="1" stop-color="#d6e3f7"/></linearGradient>'
    '<linearGradient id="lakesurf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe3f6"/><stop offset="1" stop-color="#eef6ff"/></linearGradient>'
    '<linearGradient id="icecut" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9f0ff"/><stop offset="0.5" stop-color="#9edcf5"/><stop offset="1" stop-color="#76c4ea"/></linearGradient>'
    '<linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3e9fd6"/><stop offset="0.5" stop-color="#2a76b8"/><stop offset="1" stop-color="#17497f"/></linearGradient>'
    '<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d4e1f5"/></linearGradient>'
    '<linearGradient id="ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.28"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'
    '<linearGradient id="sandb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9b07a"/><stop offset="1" stop-color="#8a7348"/></linearGradient>'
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
    elif kind == "laugh":
        o.append(cover + f'<path d="M-58 20 q20 -22 40 0 M18 20 q20 -22 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -34 Q -44 -48 -18 -32 M72 -34 Q 44 -48 18 -32" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-44 52 Q 0 58 44 52 Q 36 110 0 110 Q -36 110 -44 52Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-20 92 q20 -14 40 0 q-6 14 -20 14 q-14 0 -20 -14z" fill="#ff7a8a"/>'
                 '<path d="M-36 56 h72 v10 q-36 6 -72 0z" fill="#ffffff"/>')
    elif kind == "disgust":
        # one eye squeezed, tongue out, wavy brows
        o.append(cover + f'<ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><circle cx="{34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/>'
                 f'<path d="M-58 14 l14 -8 l12 8 l12 -8" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-76 -28 Q -50 -44 -20 -22 M16 -36 Q 44 -54 74 -40" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-36 70 q12 -10 24 0 t24 0 t24 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 '<path d="M-4 74 q2 34 16 34 q14 0 14 -30z" fill="#ff7a8a" stroke="#221c2e" stroke-width="6" stroke-linejoin="round"/>'
                 '<path d="M11 80 v18" stroke="#c84a5a" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "please":
        o.append(cover + f'<ellipse cx="-38" cy="16" rx="24" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="24" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-36" cy="22" r="15" fill="{ink}"/><circle cx="36" cy="22" r="15" fill="{ink}"/>'
                 '<circle cx="-42" cy="14" r="6" fill="#fff"/><circle cx="30" cy="14" r="6" fill="#fff"/><circle cx="-31" cy="28" r="3" fill="#fff"/><circle cx="41" cy="28" r="3" fill="#fff"/>'
                 f'<path d="M-72 -26 Q -50 -46 -22 -44 M72 -26 Q 50 -46 22 -44" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-24 80 q8 -10 16 -2 q8 -10 16 0 q8 -10 16 2" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-62 44 q-6 14 0 22 q6 -8 0 -22z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{0.6 + 0.4*math.sin(t*6):.2f}"/>')
    elif kind == "smile":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -26 Q -44 -34 -18 -28 M70 -26 Q 44 -34 18 -28" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-30 64 q30 24 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 '<ellipse cx="-66" cy="52" rx="14" ry="7" fill="#ff7fa0" opacity="0.5"/><ellipse cx="66" cy="52" rx="14" ry="7" fill="#ff7fa0" opacity="0.5"/>')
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
    elif kind == "pout":
        o.append(eyes + cheeks + f'<path d="M-24 -14 l12 -6 M24 -14 l-12 -6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-9 18 q9 -8 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 '<ellipse cx="-30" cy="12" rx="10" ry="7" fill="#ff7fa0" opacity="0.7"/><ellipse cx="30" cy="12" rx="10" ry="7" fill="#ff7fa0" opacity="0.7"/>')
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "open":   # wide open mouth (catching)
        o.append(eyes + cheeks + f'<ellipse cx="0" cy="16" rx="13" ry="14" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>'
                 '<path d="M-7 22 q7 -6 14 0 q-3 6 -7 6 q-4 0 -7 -6z" fill="#ff7a8a"/>')
    elif kind == "munch":
        k = abs(math.sin(t * 22))
        o.append(cheeks + closed + f'<ellipse cx="0" cy="{14 + 2*k:.1f}" rx="{8 - 3*k:.1f}" ry="{3 + 4*k:.1f}" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 f'<ellipse cx="24" cy="12" rx="{10 + 3*k:.1f}" ry="{8 + 2*k:.1f}" fill="#ffc22a" opacity="0.8"/>')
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
    elif kind == "joy":
        o.append(cheeks + closed + f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "whistle":
        o.append(f'<ellipse cx="-12" cy="-9" rx="6" ry="8" fill="{d}"/><ellipse cx="16" cy="-9" rx="6" ry="8" fill="{d}"/>'
                 '<circle cx="-10" cy="-12" r="2.2" fill="#fff"/><circle cx="18" cy="-12" r="2.2" fill="#fff"/>'
                 + cheeks + f'<circle cx="6" cy="15" r="5" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "soft":
        o.append(eyes + cheeks + f'<path d="M-24 -16 l12 -6 M24 -16 l-12 -6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-7 16 q7 -5 14 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def fish_print(x, y, rot, s, side, k):
    """red tail-fin print on a cheek (side -1 left / +1 right), local to the face."""
    if k <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f}) translate({side*64} 46) rotate({side*-20})" opacity="{0.75*k:.2f}">'
            '<path d="M-26 -4 Q 0 -22 22 -6 L40 -22 L36 0 L40 22 L22 6 Q 0 22 -26 4Z" fill="#ff4a5a"/>'
            '<path d="M-14 -6 v12 M-4 -9 v18 M6 -8 v16" stroke="#d42a3a" stroke-width="3"/></g>')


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


def chunks(x, y, p, n=12, s=1.0, seed=3, spread=(190, 350), col="#ffffff", st="#9fb3d4"):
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
        r = rnd.uniform(10, 22) * s
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1 - p*0.6:.2f}"/>')
    return "".join(o)


def drops(x, y, p, n=14, s=1.0, seed=7, spread=(200, 340)):
    """water splash droplets."""
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = math.radians(rnd.uniform(*spread))
        v = rnd.uniform(300, 640) * s
        tt = p * 0.95
        cx = x + v * math.cos(a) * tt
        cy = y + v * math.sin(a) * tt + 1300 * tt * tt
        r = rnd.uniform(8, 17) * s
        o.append(f'<path d="M{cx:.1f} {cy - r*1.6:.1f} Q {cx + r:.1f} {cy:.1f} {cx:.1f} {cy + r:.1f} Q {cx - r:.1f} {cy:.1f} {cx:.1f} {cy - r*1.6:.1f}Z" fill="#9fe0ff" stroke="#2a6a9a" stroke-width="3.5" opacity="{1 - p*0.5:.2f}"/>')
    return "".join(o)


def splash_crown(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    h = 150 * math.sin(math.pi * p) * s
    w = 90 * s * (0.7 + 0.5 * p)
    return (f'<path d="M{x-w:.1f} {y:.1f} Q {x-w*0.9:.1f} {y-h*0.6:.1f} {x-w*0.7:.1f} {y-h:.1f} Q {x-w*0.45:.1f} {y-h*0.5:.1f} {x-w*0.25:.1f} {y-h*0.9:.1f} '
            f'Q {x:.1f} {y-h*0.45:.1f} {x+w*0.25:.1f} {y-h*0.95:.1f} Q {x+w*0.45:.1f} {y-h*0.5:.1f} {x+w*0.7:.1f} {y-h:.1f} Q {x+w*0.9:.1f} {y-h*0.6:.1f} {x+w:.1f} {y:.1f}Z" '
            f'fill="#bdeeff" stroke="#2a6a9a" stroke-width="5" stroke-linejoin="round" opacity="{1 - p*0.4:.2f}"/>')


def bubbles(x, y, t, op=1.0, n=5, seed=1):
    if op <= 0:
        return ""
    o = []
    for k in range(n):
        p = (t * 0.9 + k / n + seed * 0.13) % 1
        bx = x + 18 * math.sin(p * 9 + k * 2) + (k - n / 2) * 10
        by = y - p * 220
        if by < ICE_B + 8:
            continue
        o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{5 + 5*p + (k % 2) * 3:.1f}" fill="none" stroke="#e8fbff" stroke-width="3" opacity="{op*(1-p*0.6):.2f}"/>')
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


def heart(x, y, p, s=1.0):
    if p <= 0:
        return ""
    sc = eback(cl(p * 3)) * s
    yy = y - 40 * p
    return (f'<g transform="translate({x:.1f} {yy:.1f}) scale({sc:.2f})" opacity="{1 - cl((p-0.7)/0.3):.2f}">'
            f'<path d="M0 26 C -50 -6 -34 -46 0 -22 C 34 -46 50 -6 0 26Z" fill="#ff5a8a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            '<ellipse cx="-16" cy="-14" rx="8" ry="5" fill="#fff" opacity="0.6"/></g>')


def shock_ring(x, y, p):
    """flat shock wave racing over the ice."""
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k, d in enumerate((0, 0.12)):
        q = cl(p - d)
        if q <= 0:
            continue
        rx = 60 + 620 * eout(q)
        o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{18 + 26*q:.1f}" fill="none" stroke="#ffffff" stroke-width="{10 - 6*q:.1f}" opacity="{(1-q)*0.9:.2f}"/>')
    return "".join(o)


def ice_cracks(x, p):
    if p <= 0:
        return ""
    op = 1 - cl((p - 0.6) / 0.4)
    return (f'<g opacity="{op:.2f}"><path d="M{x} {ICE+4} l-40 12 l-30 -6 l-50 14 M{x} {ICE+4} l36 10 l40 -8 l46 12 M{x-70} {ICE+10} l-10 30 M{x+76} {ICE+6} l14 34" '
            f'fill="none" stroke="#5a8fb8" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>')


# ---------------------------------------------------------------- props
def fish(x, y, s, rot, kind, flip=1, mouth=0.0, eye="norm", tail=0.0):
    """cartoon fish, head toward +x (flip=-1 mirrors). (x,y) centre."""
    if kind == "sardine":
        body, back, belly, fin = "#a9cdea", "#5d89bd", "#eef7ff", "#7fa8d8"
    elif kind == "trout":
        body, back, belly, fin = "#9cc46e", "#5f8f3e", "#f4f0c8", "#7aa850"
    else:  # pike
        body, back, belly, fin = "#7da84e", "#4f7a32", "#ece2a4", "#5f8f3a"
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*flip:.3f} {s:.3f})">']
    tw = 10 * math.sin(tail)
    o.append(f'<path d="M-52 0 L-96 {-30+tw:.1f} Q -88 0 -96 {30+tw:.1f}Z" fill="{fin}" stroke="{OL}" stroke-width="{5/s*1.0 if s < 1 else 5:.1f}" stroke-linejoin="round"/>')
    sw = 5 if s >= 1 else 5 / s * 0.7
    o.append(f'<path d="M-8 -30 Q 6 -52 30 -30Z" fill="{fin}" stroke="{OL}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>')
    if kind == "pike":
        o.append(f'<path d="M-60 0 Q -40 -36 20 -32 Q 70 -28 84 -8 L 94 2 Q 70 30 20 30 Q -40 34 -60 0Z" fill="{body}" stroke="{OL}" stroke-width="{sw:.1f}" stroke-linejoin="round"/>'
                 f'<path d="M-56 -4 Q -36 -32 20 -30 Q 66 -26 82 -10 Q 30 -14 -56 -4Z" fill="{back}"/>'
                 f'<path d="M-50 10 Q 0 30 60 18 Q 20 32 -40 22Z" fill="{belly}"/>')
        for (sx_, sy_) in ((-30, -8), (-10, 4), (12, -12), (34, -2), (-44, 6), (50, -14)):
            o.append(f'<ellipse cx="{sx_}" cy="{sy_}" rx="5" ry="3" fill="#e6efb0" opacity="0.8"/>')
        mo = 8 + 14 * mouth
        o.append(f'<path d="M64 2 L 94 {2 - mo*0.3:.1f} L 94 {2 + mo*0.7:.1f} Z" fill="#5a1020" stroke="{OL}" stroke-width="3"/>')
        o.append(f'<path d="M66 1 l5 6 l4 -6 l5 6 l4 -6 l5 6" fill="#ffffff" stroke="{OL}" stroke-width="1.6" stroke-linejoin="round"/>')
        ex, ey = 56, -12
    else:
        o.append(f'<ellipse cx="0" cy="0" rx="60" ry="32" fill="{body}" stroke="{OL}" stroke-width="{sw:.1f}"/>'
                 f'<path d="M-56 -8 Q -20 -32 30 -28 Q 54 -22 58 -6 Q 0 -14 -56 -8Z" fill="{back}"/>'
                 f'<path d="M-46 14 Q 0 32 50 12 Q 10 28 -40 22Z" fill="{belly}"/>')
        if kind == "trout":
            o.append('<path d="M-50 2 Q 0 -6 54 2" fill="none" stroke="#ff8aa6" stroke-width="7" stroke-linecap="round" opacity="0.85"/>')
            for (sx_, sy_) in ((-30, -14), (-10, -18), (12, -14), (-20, 12), (6, 10)):
                o.append(f'<circle cx="{sx_}" cy="{sy_}" r="3" fill="#3a5a22"/>')
        mo = 4 + 8 * mouth
        o.append(f'<ellipse cx="58" cy="6" rx="5" ry="{mo:.1f}" fill="#5a1020" stroke="{OL}" stroke-width="2.5"/>')
        ex, ey = 34, -8
    o.append(f'<path d="M-6 8 Q 8 24 20 10" fill="{fin}" stroke="{OL}" stroke-width="{sw*0.7:.1f}"/>')
    if eye == "x":
        o.append(f'<path d="M{ex-7} {ey-7} l14 14 M{ex+7} {ey-7} l-14 14" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>')
    elif eye == "smug":
        o.append(f'<circle cx="{ex}" cy="{ey}" r="10" fill="#fff" stroke="{OL}" stroke-width="3"/><circle cx="{ex+3}" cy="{ey+2}" r="5" fill="{OL}"/>'
                 f'<path d="M{ex-11} {ey-1} h22" stroke="{OL}" stroke-width="4"/><path d="M{ex-12} {ey-4} Q {ex} {ey-10} {ex+12} {ey-4} L{ex+12} {ey-1} L{ex-12} {ey-1}Z" fill="{body}"/>'
                 f'<path d="M{ex-14} {ey-16} L{ex+12} {ey-10}" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="{ex}" cy="{ey}" r="10" fill="#fff" stroke="{OL}" stroke-width="3"/><circle cx="{ex+3}" cy="{ey+1}" r="5" fill="{OL}"/><circle cx="{ex+1}" cy="{ey-2}" r="1.8" fill="#fff"/>')
    o.append('</g>')
    return "".join(o)


def fish_mouth(x, y, s, rot, kind, flip=1):
    lx = 94 if kind == "pike" else 60
    ly = 4
    a = math.radians(rot)
    return x + (lx * flip * s) * math.cos(a) - ly * s * math.sin(a), y + (lx * flip * s) * math.sin(a) + ly * s * math.cos(a)


def fish_tail(x, y, s, rot, flip=1):
    a = math.radians(rot)
    lx = -92 * flip * s
    return x + lx * math.cos(a), y + lx * math.sin(a)


def rod(hx, hy, tx, ty, col, bend=0.0):
    mx, my = (hx + tx) / 2, (hy + ty) / 2
    dx, dy = tx - hx, ty - hy
    L = math.hypot(dx, dy) or 1
    nx, ny = -dy / L, dx / L
    cx, cy = mx + nx * bend, my + ny * bend
    d = f"M{hx:.1f} {hy:.1f} Q {cx:.1f} {cy:.1f} {tx:.1f} {ty:.1f}"
    rx_, ry_ = lerp(hx, tx, 0.18), lerp(hy, ty, 0.18)
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{rx_:.1f}" cy="{ry_:.1f}" r="13" fill="#d9dde6" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="{rx_:.1f}" cy="{ry_:.1f}" r="4" fill="{OL}"/>'
            f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="5" fill="#ffffff" stroke="{OL}" stroke-width="3"/>')


def line(pts, sag=0.0):
    if len(pts) == 2 and sag:
        (x0, y0), (x1, y1) = pts
        d = f"M{x0:.1f} {y0:.1f} Q {(x0+x1)/2:.1f} {max(y0, y1)+sag:.1f} {x1:.1f} {y1:.1f}"
    else:
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="#2a2a3a" stroke-width="3" stroke-linecap="round" opacity="0.9"/>'


def bobber(x, y, rot=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><circle r="13" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M-13 0 A13 13 0 0 1 13 0Z" fill="#e8302a" stroke="{OL}" stroke-width="4"/><path d="M0 -13 v-9" stroke="{OL}" stroke-width="4"/></g>')


def hook_svg(x, y):
    return (f'<path d="M{x:.1f} {y-10:.1f} v16 q0 9 -8 9 q-7 0 -7 -7" fill="none" stroke="#7a8090" stroke-width="3.5" stroke-linecap="round"/>'
            f'<circle cx="{x:.1f}" cy="{y+2:.1f}" r="6" fill="#ff7a4a" stroke="{OL}" stroke-width="2.5"/>')


def bucket(x, y, fill=0.0, tail_t=None):
    o = [f'<g transform="translate({x:.1f} {y:.1f})">']
    if tail_t is not None:
        tw = 12 * math.sin(tail_t * 18)
        o.append(f'<path d="M-6 -60 L-26 {-108+tw:.1f} Q 0 -96 22 {-112-tw:.1f} L8 -60Z" fill="#7aa850" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M-46 -64 H46 L38 0 H-38Z" fill="#3a7ad0" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             '<path d="M-40 -50 H40" stroke="#6aa6f0" stroke-width="6"/><path d="M-32 -40 L-28 -6" stroke="#ffffff" stroke-width="5" opacity="0.45" stroke-linecap="round"/>'
             f'<path d="M-46 -64 Q 0 -120 46 -64" fill="none" stroke="{OL}" stroke-width="5"/>'
             f'<ellipse cx="0" cy="-64" rx="46" ry="9" fill="#1d3f74" stroke="{OL}" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def snowbank(x, base, w, h, bulge=0.0):
    hh = h * (1 + bulge)
    return (f'<path d="M{x-w} {base+4} Q {x-w*0.8} {base-hh*0.7:.1f} {x-w*0.35} {base-hh*0.95:.1f} Q {x} {base-hh*1.1:.1f} {x+w*0.4} {base-hh*0.9:.1f} Q {x+w*0.85} {base-hh*0.6:.1f} {x+w} {base+4}Z" '
            f'fill="url(#snowg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x-w*0.45} {base-hh*0.82:.1f} Q {x} {base-hh*1.0:.1f} {x+w*0.35} {base-hh*0.82:.1f}" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{x+w*0.3} {base-hh*0.4:.1f} q30 22 70 14" fill="none" stroke="#c2d2ec" stroke-width="7" stroke-linecap="round"/>')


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


def hut(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-70" y="-110" width="140" height="110" fill="#c8483a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-62 -90 h124 M-62 -64 h124 M-62 -38 h124 M-62 -12 h124" stroke="#a83a2e" stroke-width="4"/>'
            f'<path d="M-90 -106 L0 -170 L90 -106Z" fill="#6a4a3a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-96 -104 Q -40 -150 0 -174 Q 40 -150 96 -104 Q 50 -118 0 -150 Q -50 -118 -96 -104Z" fill="#ffffff" stroke="#9fb3d4" stroke-width="3"/>'
            f'<rect x="-22" y="-74" width="44" height="74" fill="#7a2a20" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="30" y="-90" width="30" height="26" fill="#ffe08a" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="40" y="-200" width="14" height="44" fill="#5a5a66" stroke="{OL}" stroke-width="4"/></g>')


# ---------------------------------------------------------------- world
def backdrop(cx, cy):
    o = [f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#wsky)"/>']
    o.append('<circle cx="840" cy="700" r="220" fill="url(#wsun)"/><circle cx="840" cy="700" r="60" fill="#fff8d8"/><circle cx="840" cy="700" r="47" fill="#fffcef"/>')
    px, py = -(cx - 560) * 0.05, -(cy - 1390) * 0.08
    o.append(f'<g transform="translate({px:.1f} {py:.1f})">')
    o.append('<g opacity="0.95">' + "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff"/>' for (x, y, r) in [(140, 760, 42), (190, 742, 56), (250, 765, 40), (-40, 800, 36)]) + '</g>')
    pk = [(-700, 1100), (-560, 820), (-430, 900), (-260, 760), (-60, 900), (120, 790), (300, 910), (470, 740), (650, 880),
          (820, 800), (1000, 920), (1180, 770), (1380, 900), (1560, 820), (1760, 950), (1900, 1100)]
    d = "M" + " L".join(f"{x} {y}" for x, y in pk) + " L1900 2400 L-700 2400Z"
    o.append(f'<path d="{d}" fill="url(#farmt)"/>')
    for i in range(1, len(pk) - 1):
        x, y = pk[i]
        if y < pk[i - 1][1] and y < pk[i + 1][1]:
            o.append(f'<path d="M{x} {y} L{x+56} {y+64} L{x+28} {y+56} L{x+8} {y+78} L{x-18} {y+56} L{x-42} {y+68}Z" fill="#ffffff"/>')
    o.append('</g>')
    return "".join(o)


def world_back(t):
    """far shore, lake surface (behind the characters)."""
    o = []
    # far shore band + pines (world space, slight parallax handled by camera)
    o.append('<path d="M-900 1170 Q -500 1120 -100 1150 Q 400 1185 800 1135 Q 1300 1100 2100 1160 L2100 1300 L-900 1300Z" fill="#e4edf9"/>')
    for k, x in enumerate(range(-800, 2100, 70)):
        yy = 1160 + 18 * math.sin(x / 260.0) + 10 * math.cos(k * 1.3)
        o.append(pine(x, yy + 26, 0.42 + 0.1 * ((k * 7) % 3), far=True))
    o.append('<path d="M-900 1200 Q -400 1185 100 1200 Q 600 1215 1100 1195 Q 1600 1180 2100 1200 L2100 1240 L-900 1240Z" fill="#f2f6fd"/>')
    # frozen lake surface receding
    o.append(f'<rect x="-900" y="1215" width="3000" height="{ICE-1215+2}" fill="url(#lakesurf)"/>')
    for (x, y, w) in [(-300, 1260, 260), (200, 1290, 180), (700, 1250, 300), (1250, 1300, 220), (-100, 1350, 340), (980, 1380, 260), (420, 1420, 200)]:
        o.append(f'<path d="M{x} {y} h{w}" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.8"/>')
        o.append(f'<path d="M{x+30} {y+12} h{w*0.5:.0f}" stroke="#bcd3ec" stroke-width="4" stroke-linecap="round" opacity="0.7"/>')
    o.append(hut(-120, 1268, 0.62))
    o.append(pine(-560, 1300, 0.9))
    o.append(pine(1420, 1300, 1.0))
    o.append(pine(1600, 1310, 0.8))
    return "".join(o)


def world_water(t):
    """cross-section water + lake bed (drawn before fish)."""
    o = [f'<rect x="-900" y="{WATER}" width="3000" height="{BED - WATER + 900}" fill="url(#water)"/>']
    # light rays from the hole
    o.append(f'<path d="M{HL+20} {ICE_B} L{HL-160} {BED} L{HR+180} {BED} L{HR-20} {ICE_B}Z" fill="url(#ray)" opacity="{0.8 + 0.2*math.sin(t*2):.2f}"/>')
    # weeds
    for (x, h, c) in [(60, 190, "#3f8a5a"), (110, 140, "#4f9e5c"), (820, 220, "#3f8a5a"), (880, 150, "#4f9e5c"), (1180, 200, "#3f8a5a"), (-120, 170, "#4f9e5c"), (360, 120, "#4f9e5c")]:
        sw = 14 * math.sin(t * 1.6 + x * 0.01)
        o.append(f'<path d="M{x} {BED+10} Q {x-18+sw:.1f} {BED-h*0.5:.1f} {x+sw*1.6:.1f} {BED-h:.1f} Q {x+18+sw:.1f} {BED-h*0.5:.1f} {x+16} {BED+10}Z" fill="{c}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    # bed
    o.append(f'<path d="M-900 {BED} Q -500 {BED-30} -100 {BED} Q 300 {BED+26} 700 {BED-10} Q 1100 {BED-36} 2100 {BED} L2100 {BED+900} L-900 {BED+900}Z" fill="url(#sandb)" stroke="{OL}" stroke-width="5"/>')
    for (x, dy, rx, ry) in [(-60, 30, 56, 32), (250, 40, 40, 24), (690, 24, 62, 36), (1010, 36, 44, 26), (1300, 30, 58, 32)]:
        y = BED + dy
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    # an old boot on the bed (lake detail)
    o.append(f'<g transform="translate(150 {BED+6}) rotate(-8)"><path d="M-30 0 V-50 H0 V-20 Q 40 -20 44 0Z" fill="#6a4a36" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/><path d="M-30 -40 H0" stroke="#4a3426" stroke-width="4"/></g>')
    return "".join(o)


def world_ice(t):
    o = []
    # ice slabs with the hole
    for (x0, x1) in ((-900, HL), (HR, 2100)):
        o.append(f'<rect x="{x0}" y="{ICE}" width="{x1-x0}" height="{ICE_B-ICE}" fill="url(#icecut)"/>')
    o.append(f'<path d="M-900 {ICE} H{HL} Q {HL+8} {ICE+40} {HL} {ICE_B} H-900" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M2100 {ICE} H{HR} Q {HR-8} {ICE+40} {HR} {ICE_B} H2100" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    # ice highlights + trapped bubbles
    for (x, y) in [(-200, 1530), (60, 1555), (300, 1528), (760, 1550), (980, 1530), (1200, 1560)]:
        o.append(f'<path d="M{x} {y} l40 -14" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.7"/>')
    for (x, y, r) in [(120, 1566, 5), (140, 1552, 3), (860, 1568, 4), (700, 1540, 3), (-60, 1545, 4)]:
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#ffffff" stroke-width="2.5" opacity="0.8"/>')
    # snow dusting on top
    o.append(f'<path d="M-900 {ICE+2} H{HL-6} M{HR+6} {ICE+2} H2100" stroke="#ffffff" stroke-width="12" stroke-linecap="round"/>')
    for k in range(9):
        x = -700 + k * 250
        if HL - 60 < x < HR + 60:
            continue
        o.append(f'<ellipse cx="{x}" cy="{ICE-2}" rx="40" ry="8" fill="#ffffff" stroke="#c2d2ec" stroke-width="3"/>')
    # water surface in the hole
    rip = 4 * math.sin(t * 5)
    o.append(f'<path d="M{HL+4} {WATER} Q {HC-50} {WATER-6+rip:.1f} {HC} {WATER} Q {HC+50} {WATER+6-rip:.1f} {HR-4} {WATER}" fill="none" stroke="#e8fbff" stroke-width="6" stroke-linecap="round"/>')
    return "".join(o)


def water_tint():
    return f'<rect x="-900" y="{WATER+2}" width="3000" height="{BED - WATER}" fill="#1f6aa8" opacity="0.18"/>'


# ---------------------------------------------------------------- characters
def g_state(t):
    g = dict(x=GX0, y=GY0, ex="grumpy", face=None, look=(1, 0), rot=0.0, sx=1.0, sy=1.0,
             hl=None, hr=None, prints=0.0, prints2=0.0, hidden=False, stuck=False, wet=0.0)
    g["prints"] = 1.0 if t >= T_TSLAP else 0.0
    g["prints2"] = 1.0 if t >= T_SLAPG else 0.0
    x, y = GX0, GY0
    if t < T_ARR:
        p = eout(seg(t, 0, T_ARR))
        g["x"], g["y"] = arc(p, (150, GY0), (GX0, GY0), 70)
        g["rot"] = 12 * math.sin(math.pi * p)
        g["ex"] = "angry"
        g["hr"] = (g["x"] + 102, g["y"] + 30)
        g["hl"] = (g["x"] - 118, g["y"] + 14)
        return g
    if t < T_JMP0:
        g["sx"], g["sy"] = squash(t, T_ARR, 0.25, 0.14)
        g["hr"] = (x + 102, y + 30)
        g["hl"] = (x - 118, y + 14)
        if T_GL0 <= t < T_GL1:
            g["face"] = "glare"
        else:
            g["ex"] = "angry"
        return g
    if t < T_SLAM + 0.3:
        if t < T_SLAM:
            p = seg(t, T_JMP0, T_SLAM)
            g["y"] = y - 140 * (1 - ein((p - 0.6) / 0.4))
            if p < 0.6:
                g["y"] = y - 140 * eout(p / 0.6)
            g["rot"] = -10 * math.sin(math.pi * p)
            g["ex"] = "angry"
            g["hr"] = (x + 120, g["y"] - 60)
            g["hl"] = (x - 150, g["y"] - 60)
        else:
            g["sx"], g["sy"] = squash(t, T_SLAM, 0.3, 0.3)
            g["y"] = y + GR * (1 - g["sy"])
            g["ex"] = "angry"
            g["hr"] = (x + 112, y + 46)
            g["hl"] = (x - 140, y + 50)
        return g
    # ---- fishing alone
    if t < T_NCAST:
        g["hr"] = (x + 102, y + 30)
        g["hl"] = (x - 118, y + 14)
        if t < T_SBITE:
            g["ex"], g["look"] = "smug", (1, 0.3)
            g["sx"], g["sy"] = squash(t, T_GSET - 0.05, 0.3, 0.1)
            if t > T_NPOP0:
                g["look"] = (1, -0.1)
        elif t < T_YANK1:
            g["ex"], g["look"] = "shock", (1, 1)
            g["hl"] = (x - 118, y + 14 + 18 * seg(t, T_SBITE, T_YANK1 - 0.05))
        elif t < T_LOOK0:
            k = eback(seg(t, T_YANK1 - 0.05, T_YANK1 + 0.15))
            g["ex"], g["look"] = "angry", (1, -1)
            g["rot"] = -10 * k
            g["hl"] = (x - 118 + 10 * k, y + 14 - 50 * k)
        elif t < T_FLICK:
            g["face"], g["look"] = "disgust", (1, -0.6)
            g["rot"] = -6
            g["hl"] = (x - 104, y - 30)
        elif t < T_FLICK + 0.35:
            k = seg(t, T_FLICK, T_FLICK + 0.15)
            g["ex"], g["look"] = "smug", (1, -0.4)
            g["rot"] = lerp(-6, 8, eout(k))
            g["hl"] = (x - 104 + 30 * eout(k), y - 30 - 30 * math.sin(math.pi * k))
        else:
            g["ex"], g["look"] = "smug", (1, 0.3)
            if t > T_GULP:
                g["ex"], g["look"] = "suspicious", (1, 0)
        return g
    # ---- Nibbo fishes too
    if t < T_SNATCH0:
        g["hr"] = (x + 102, y + 30)
        g["hl"] = (x - 118, y + 14)
        if t < T_POKE0:
            g["ex"], g["look"] = "suspicious", (1, 0)
        elif t < T_POKE1 + 0.25:
            k = math.sin(math.pi * seg(t, T_POKE0, T_POKE1))
            g["ex"], g["look"] = "angry", (1, -0.3)
            # left hand reaches over to flick the line
            g["hr"] = (lerp(x + 102, 592, k), lerp(y + 30, 1330, k))
            g["rot"] = 10 * k
        elif t < T_TSLAP:
            g["ex"], g["look"] = "smug", (1, 0.3)
            if t > T_TBITE:
                g["ex"], g["look"] = "shock", (1, 0.6)
        elif t < T_TSLAP + 0.7:
            k = t - T_TSLAP
            g["rot"] = -28 * math.exp(-k * 5) * math.cos(k * 16)
            g["x"] = x - 18 * math.exp(-k * 6)
            g["face"] = "dizzy" if k < 0.4 else None
            g["ex"], g["look"] = "shock", (1, 0)
        else:
            g["ex"], g["look"] = "angry", (1, 0)
            g["rot"] = wob(t, T_TSLAP + 0.7, 0.4, 6, 40)
        return g
    # ---- snatch + both rods
    if t < T_DRAG0:
        if t < T_SNATCH1:
            k = math.sin(math.pi * seg(t, T_SNATCH0, T_SNATCH1))
            g["ex"], g["look"] = "smug", (1, 0)
            g["hl"] = (x - 118, y + 14)
            g["hr"] = (lerp(x + 102, 690, k), lerp(y + 30, 1405, k))
        else:
            g["ex"], g["look"] = "smug", (1, 0.4)
            g["hr"] = (x + 102, y + 30)
            g["hl"] = (x - 118, y + 14)
            if t >= T_PBITE - 0.4:
                g["look"] = (1, 1)
            if t >= T_TUG:
                k = seg(t, T_TUG, T_TUG + 0.25)
                g["ex"] = "shock"
                g["rot"] = 18 * math.sin(math.pi * k)
                g["x"] = x + 30 * math.sin(math.pi * k)
        return g
    if t < T_STUCK:
        p = seg(t, T_DRAG0, T_STUCK)
        g["x"] = lerp(x, HC, eio(cl(p / 0.7)))
        g["y"] = GY0 - 40 * math.sin(math.pi * cl(p / 0.7)) if p < 0.7 else lerp(GY0, ICE + 4, ein((p - 0.7) / 0.3))
        g["rot"] = 30 * math.sin(math.pi * p)
        g["ex"] = "shock"
        g["sx"] = lerp(1, 0.86, seg(p, 0.7, 1))
        g["sy"] = lerp(1, 1.1, seg(p, 0.7, 1))
        g["hl"] = (g["x"] - 60, g["y"] - 180)
        g["hr"] = (g["x"] + 60, g["y"] - 180)
        return g
    # ---- stuck in the hole
    if t < T_POP:
        g["stuck"] = True
        g["x"] = HC
        g["y"] = ICE + 4 + 8 * math.sin(t * 9)
        g["sx"], g["sy"] = 0.86, 1.1
        g["wet"] = 1.0
        b = math.sin(t * 9)
        if t < T_PLEAD:
            g["face"] = "strain"
            g["rot"] = 4 * b
            g["hl"] = (g["x"] - 150, g["y"] - 130 + 10 * b)
            g["hr"] = (g["x"] + 150, g["y"] - 130 - 10 * b)
        elif t < T_GRIP:
            g["face"] = "please"
            g["rot"] = 3 * b
            g["hl"] = (g["x"] - 150, g["y"] - 120)
            k = seg(t, T_NGO0, T_GRIP)
            g["hr"] = (lerp(g["x"] + 150, g["x"] + 130, k), lerp(g["y"] - 120, g["y"] - 150, k))
        else:
            k = seg(t, T_PULL0, T_POP)
            tug = abs(math.sin(k * math.pi * 3))
            g["face"] = "strain"
            g["sy"] = 1.1 + 0.32 * eio(k) * (0.6 + 0.4 * tug)
            g["sx"] = 0.86 - 0.12 * eio(k)
            g["y"] = ICE + 4 - 40 * eio(k) * (0.6 + 0.4 * tug)
            g["rot"] = 10 * eio(k)
            g["hl"] = (g["x"] - 150, g["y"] - 120)
            nn = n_state(t)
            g["hr"] = (nn["hands"][0][0], nn["hands"][0][1]) if nn["hands"] else (g["x"] + 150, g["y"] - 140)
        return g
    # ---- popped out, flight, landing
    if t < T_GLAND:
        p = seg(t, T_POP, T_GLAND)
        g["x"], g["y"] = arc(eout(p) if p < 0.5 else p, (HC, ICE - 60), (250, GY0), 150)
        g["rot"] = -540 * eout(p)
        g["sy"] = lerp(1.35, 1.0, eout(cl(p * 3)))
        g["sx"] = lerp(0.8, 1.0, eout(cl(p * 3)))
        g["ex"] = "shock"
        g["hl"] = (g["x"] - 150, g["y"] - 60)
        g["hr"] = (g["x"] + 150, g["y"] - 60)
        g["wet"] = 1 - p * 0.5
        return g
    x = 250.0
    g["x"] = x
    g["wet"] = 0.5 * (1 - seg(t, T_GLAND, T_GLAND + 1.2))
    g["sx"], g["sy"] = squash(t, T_GLAND, 0.3, 0.25)
    if t < T_PLAND:
        g["ex"], g["look"] = "shock", (1, -1)
        g["hr"] = (x + 102, y + 30)
        g["hl"] = (x - 118, y + 14)
        return g
    if t < T_HI0:
        g["hr"] = (x + 102, y + 30)
        g["hl"] = (x - 118, y + 14)
        g["y"] = y - 50 * math.sin(math.pi * seg(t, T_PLAND, T_PLAND + 0.3))
        if t < T_EACH:
            g["ex"], g["look"] = "shock", (1, 0.2)
        elif t < T_GRIN:
            g["ex"], g["look"] = "shock", (1, -0.4)
        else:
            g["face"] = "laugh"
        return g
    if t < T_WAKE:
        p = seg(t, T_HI0, T_HI5)
        g["face"] = "laugh"
        g["y"] = y - 90 * math.sin(math.pi * cl(p))
        k = eback(cl(p))
        g["hr"] = (lerp(x + 102, 520, k), lerp(y + 30, 1140, k))
        g["hl"] = (x - 118, g["y"] + 14)
        if t > T_HI5 + 0.15:
            k2 = seg(t, T_HI5 + 0.15, T_WAKE)
            g["hr"] = (lerp(520, x + 102, eio(k2)), lerp(1140, y + 30, eio(k2)))
        return g
    if t < T_SPLASH:
        g["hr"] = (x + 102, y + 30)
        g["hl"] = (x - 118, y + 14)
        if t < T_SLAPG:
            g["ex"], g["look"] = "shock", (1, 0)
            if t > T_SLAPN:
                g["ex"], g["look"] = "smug", (1, 0)
        else:
            k = t - T_SLAPG
            g["rot"] = 28 * math.exp(-k * 5) * math.cos(k * 16)
            g["x"] = x - 18 * math.exp(-k * 6)
            g["ex"] = "shock"
        return g
    g["hr"] = (x + 102, y + 30)
    g["hl"] = (x - 118, y + 14)
    g["wet"] = 1.0 - seg(t, T_SPLASH + 0.3, T_SPLASH + 1.6) * 0.6
    if t < T_LOOKB:
        g["ex"], g["look"] = "shock", (1, -0.5)
        g["rot"] = wob(t, T_SPLASH + 0.15, 0.5, 8, 40)
    elif t < T_LAUGH2:
        g["ex"], g["look"] = "suspicious", (1, 0)
    elif t < T_GIVE0:
        g["face"] = "laugh"
        g["y"] = y + 5 * math.sin(t * 30)
        g["rot"] = 4 * math.sin(t * 15)
    elif t < T_CAST2:
        k = math.sin(math.pi * seg(t, T_GIVE0, T_GIVE1 + 0.08))
        g["face"] = "smile"
        g["hr"] = (lerp(x + 102, 548, k), lerp(y + 30, 1335, k))
    else:
        g["face"] = "smile"
        g["sx"], g["sy"] = squash(t, T_CAST2, 0.25, 0.08)
    return g


def n_state(t):
    n = dict(x=NX0, y=NY0, face="frown", look=(-1, 0), rot=0.0, sx=1.0, sy=1.0, hands=[], hidden=False,
             snow=0.0, prints=0.0, has_rod=True, wet=0.0, hug=False)
    n["prints"] = 1.0 if t >= T_SLAPN else 0.0
    x, y = NX0, NY0
    if t < T_ARR:
        p = eout(seg(t, 0, T_ARR))
        n["x"], n["y"] = arc(p, (950, NY0), (NX0, NY0), 70)
        n["rot"] = -12 * math.sin(math.pi * p)
        n["hands"] = [(n["x"] - 92, n["y"] + 18)]
        return n
    if t < T_SLAM:
        n["sx"], n["sy"] = squash(t, T_ARR, 0.25, 0.14)
        n["hands"] = [(x - 92, y + 18)]
        n["face"] = "frown"
        if t > T_JMP0:
            n["face"], n["look"] = "gasp", (-1, -0.6)
        return n
    if t < T_NHIT:
        # bounced up by the shock, slips and spins away
        p = seg(t, T_SLAM, T_NHIT)
        n["x"] = lerp(x, SNOWB_X - 30, ein(p) * 0.35 + eio(p) * 0.65)
        n["y"] = y - 90 * math.sin(math.pi * cl(p / 0.3)) if p < 0.3 else y
        n["rot"] = -900 * p
        n["face"] = "gasp"
        n["has_rod"] = False
        return n
    if t < T_NPOP0:
        n["hidden"] = True
        n["x"] = SNOWB_X
        n["has_rod"] = False
        return n
    if t < T_NPOP1:
        p = eout(seg(t, T_NPOP0, T_NPOP1))
        n["x"], n["y"] = arc(p, (SNOWB_X, NY0 - 20), (SNOWB_X - 60, NY0), 160)
        n["snow"] = 1.0
        n["face"] = "squish"
        n["rot"] = 20 * (1 - p)
        n["hands"] = [(n["x"] - 92, n["y"] + 18)]
        return n
    if t < T_NWALK0:
        n["x"] = SNOWB_X - 60
        k = seg(t, T_NSHK0, T_NSHK1)
        n["snow"] = 1 - eio(k)
        n["rot"] = 16 * math.sin(k * 40) * (1 - k) if t >= T_NSHK0 else 0
        n["face"] = "squish" if k < 0.8 else "frown"
        n["hands"] = [(n["x"] - 92, n["y"] + 18)]
        return n
    if t < T_FLICK:
        if t < T_NWALK1:
            p = seg(t, T_NWALK0, T_NWALK1)
            n["x"] = lerp(SNOWB_X - 60, x, eio(p))
            n["y"] = y - 24 * abs(math.sin(p * math.pi * 4))
            n["rot"] = 6 * math.sin(p * math.pi * 4)
            n["face"] = "frown"
        else:
            n["face"], n["look"] = "frown", (-1, -0.5)
        n["hands"] = [(n["x"] - 92, n["y"] + 18)]
        return n
    if t < T_NCAST:
        n["hands"] = [(x - 92, y + 18)]
        if t < T_GULP:
            n["face"], n["look"] = "open", (-1, -0.6)
            n["sy"] = 1 + 0.05 * math.sin(t * 30)
        else:
            n["face"] = "munch"
            n["sx"], n["sy"] = squash(t, T_GULP, 0.25, 0.15)
            if t > T_GULP + 0.45:
                n["face"] = "joy"
        return n
    if t < T_TCATCH:
        if t < T_NCAST + 0.25:
            k = math.sin(math.pi * seg(t, T_NCAST, T_NCAST + 0.25))
            n["face"] = "happy"
            n["rot"] = -8 * k
            n["hands"] = [(x - 92 + 10 * k, y + 18 - 60 * k)]
        elif t < T_POKE0:
            n["face"], n["look"] = "whistle", (-1, 0)
            n["hands"] = [(x - 92, y + 18)]
        elif t < T_TBITE:
            n["face"], n["look"] = "frown", (-1, 0)
            n["hands"] = [(x - 92, y + 18)]
        elif t < T_NYANK:
            n["face"], n["look"] = "excited", (-1, 1)
            n["hands"] = [(x - 92, y + 18 + 16 * seg(t, T_TBITE, T_NYANK))]
        else:
            k = eback(seg(t, T_NYANK - 0.04, T_NYANK + 0.14))
            n["face"], n["look"] = "excited", (-1, -1)
            n["rot"] = 14 * k
            n["hands"] = [(x - 92 + 20 * k, y + 18 - 70 * k)]
            if t > T_TSLAP - 0.05:
                n["face"] = "gasp"
        return n
    if t < T_SNATCH0:
        n["hug"] = t < T_BUCKET
        if t < T_BUCKET:
            n["face"] = "joy"
            n["hands"] = [(x - 70, y + 6), (x + 50, y + 26)]
            n["sx"], n["sy"] = squash(t, T_TCATCH, 0.25, 0.15)
        else:
            p = seg(t, T_BUCKET, T_SNATCH0)
            n["face"] = "joy"
            n["y"] = y - 40 * abs(math.sin(p * math.pi * 2))
            n["rot"] = 8 * math.sin(p * math.pi * 2)
            n["hands"] = [(n["x"] - 92, n["y"] + 18)]
        return n
    if t < T_DRAG0:
        if t < T_SNATCH1:
            n["face"], n["look"] = "gasp", (-1, 0)
            n["hands"] = [(x - 92, y + 18)]
            n["has_rod"] = t < (T_SNATCH0 + T_SNATCH1) / 2
        else:
            n["face"], n["look"] = "pout", (-1, 0.2)
            n["has_rod"] = False
            n["hands"] = [(x - 70, y + 60), (x + 70, y + 60)]
            if t > T_PBITE:
                n["face"], n["look"] = "gasp", (-1, 0.6)
        return n
    n["has_rod"] = False
    if t < T_NGO0:
        if t < T_NLAUGH0:
            n["face"], n["look"] = "gasp", (-1, 0.3)
        elif t < T_NLAUGH1:
            k = t - T_NLAUGH0
            n["face"] = "laugh"
            n["rot"] = 30 * math.sin(k * 8)
            n["y"] = y + 6 * math.sin(k * 30)
            n["hands"] = [(x - 30, y + 50), (x + 30, y + 50)]
        elif t < T_NSOFT:
            n["face"], n["look"] = "happy", (-1, 0)
        else:
            n["face"], n["look"] = "soft", (-1, 0)
        return n
    if t < T_POP:
        if t < T_NGO1:
            p = seg(t, T_NGO0, T_NGO1)
            n["x"] = lerp(x, 720, eio(p))
            n["y"] = y - 20 * abs(math.sin(p * math.pi * 2))
            n["face"] = "soft"
            n["hands"] = [(n["x"] - 92, n["y"] + 10)]
            return n
        n["x"] = 720
        if t < T_PULL0:
            n["face"] = "happy"
            g = HC + 130, ICE - 150
            k = seg(t, T_NGO1, T_GRIP)
            n["hands"] = [(lerp(n["x"] - 92, g[0], k), lerp(n["y"] + 10, g[1], k))]
            return n
        k = seg(t, T_PULL0, T_POP)
        tug = abs(math.sin(k * math.pi * 3))
        n["face"] = "squish"
        n["rot"] = 18 * eio(k) + 6 * tug
        n["x"] = 720 + 22 * eio(k) * tug
        gx, gy_ = HC + 130, ICE - 150 - 50 * eio(k) * (0.6 + 0.4 * tug)
        n["hands"] = [(gx + 10 * tug, gy_)]
        return n
    if t < T_NLAND:
        p = seg(t, T_POP, T_NLAND)
        n["x"], n["y"] = arc(p, (720, NY0), (885, NY0), 140)
        n["rot"] = 400 * eout(p)
        n["face"] = "gasp"
        n["hands"] = [(n["x"] - 100, n["y"] - 70), (n["x"] + 100, n["y"] - 70)]
        return n
    x = 885
    n["x"] = x
    n["sx"], n["sy"] = squash(t, T_NLAND, 0.3, 0.25)
    if t < T_PLAND:
        n["face"], n["look"] = "gasp", (-1, -1)
        return n
    if t < T_HI0:
        n["y"] = y - 50 * math.sin(math.pi * seg(t, T_PLAND + 0.02, T_PLAND + 0.32))
        if t < T_EACH:
            n["face"], n["look"] = "gasp", (-1, 0.2)
        elif t < T_GRIN:
            n["face"], n["look"] = "gasp", (-1, -0.3)
        else:
            n["face"] = "excited"
        return n
    if t < T_SLAPN:
        p = seg(t, T_HI0, T_HI5)
        n["face"] = "excited" if t < T_HI5 else "joy"
        n["x"] = lerp(885, 835, eio(cl(p)))
        n["y"] = y - 90 * math.sin(math.pi * cl(p))
        k = eback(cl(p))
        n["hands"] = [(lerp(n["x"] - 92, 560, k), lerp(n["y"] + 18, 1140, k))]
        if t > T_HI5 + 0.15:
            k2 = seg(t, T_HI5 + 0.15, T_WAKE)
            n["hands"] = [(lerp(560, n["x"] - 92, eio(k2)), lerp(1140, y + 18, eio(k2)))]
        if t > T_WAKE:
            n["face"], n["look"] = "gasp", (-1, 0.4)
            n["hands"] = []
        return n
    x = 835
    n["x"] = x
    if t < T_SPLASH:
        k = t - T_SLAPN
        n["rot"] = -360 * eout(cl(k / 0.35))
        n["x"] = x + 24 * math.exp(-k * 6)
        n["face"] = "gasp" if k < 0.35 else "frown"
        return n
    n["wet"] = 1.0 - seg(t, T_SPLASH + 0.3, T_SPLASH + 1.6) * 0.6
    if t < T_LOOKB:
        n["face"], n["look"] = "gasp", (-1, -0.5)
        n["rot"] = wob(t, T_SPLASH + 0.15, 0.5, 10, 40)
    elif t < T_LAUGH2:
        n["face"], n["look"] = "gasp", (-1, 0)
    elif t < T_GIVE0:
        k = t - T_LAUGH2
        n["face"] = "laugh"
        n["rot"] = 18 * math.sin(k * 9)
        n["y"] = y + 5 * math.sin(k * 30)
    elif t < T_CAST2:
        k = math.sin(math.pi * seg(t, T_GIVE0, T_GIVE1 + 0.08))
        n["face"] = "happy"
        n["hands"] = [(lerp(x - 92, 572, k), lerp(y + 18, 1335, k))]
        n["has_rod"] = t >= T_GIVE1
        return n
    else:
        n["face"] = "joy" if t < T_HEART + 0.5 else "happy"
        n["has_rod"] = True
        n["sx"], n["sy"] = squash(t, T_CAST2, 0.25, 0.08)
    if n["has_rod"] or t >= T_CAST2:
        n["has_rod"] = True
        n["hands"] = [(n["x"] - 92, n["y"] + 18)]
    return n


# ---------------------------------------------------------------- fish states
SAR_S, TRO_S, PIK_S = 0.55, 0.95, 2.1


def sardine_state(t):
    """returns (x, y, rot, flip, mouth, attached_to_hook)."""
    if t < 1.9:
        return None
    if t < T_SBITE:
        p = seg(t, 1.9, T_SBITE)
        x = lerp(140, 506, eio(p))
        y = 1760 + 20 * math.sin(t * 5) - 40 * p
        return dict(x=x, y=y, rot=4 * math.sin(t * 7), flip=1, mouth=0.5 + 0.5 * math.sin(t * 12), tail=t * 14)
    return None  # handled by the hook once bitten


def trout_free(t):
    if t < 6.3 or t >= T_TBITE:
        return None
    p = seg(t, 6.3, T_TBITE)
    x = lerp(1000, 640, eio(p))
    y = 1860 - 140 * eio(p) + 15 * math.sin(t * 4)
    return dict(x=x, y=y, rot=-6 * math.sin(t * 5), flip=-1, mouth=0.4 + 0.6 * max(0, math.sin(t * 10)), tail=t * 14)


TROUT_KEYS = [(T_NYANK, (600, 1600)), (T_NYANK + 0.12, (560, 1290)), (T_TSLAP, (395, 1330)), (T_TSLAP + 0.2, (580, 1150)), (T_TCATCH, (728, 1392))]


def pike_state(t):
    """big pike: dict or None. mode 'w' world."""
    if t < T_PRISE0:
        return None
    if t < T_PBITE:
        p = seg(t, T_PRISE0, T_PBITE)
        x = lerp(820, 640, eio(p))
        y = lerp(2100, 1780, eout(p))
        return dict(x=x, y=y, rot=-8 + 4 * math.sin(t * 3), flip=-1, mouth=0.3 + 0.7 * eio(seg(t, T_PBITE - 0.35, T_PBITE - 0.12)) * (1 - seg(t, T_PBITE - 0.1, T_PBITE)), eye="smug", tail=t * 6)
    if t < T_POP:
        k = seg(t, T_PBITE, T_PBITE + 0.4)
        x = lerp(640, 690, eio(k)) + 14 * math.sin(t * 7)
        y = lerp(1800, 1880, eio(k)) + 10 * math.sin(t * 9)
        rot = 16 + 6 * math.sin(t * 8)
        if t > T_PULL0:
            kk = seg(t, T_PULL0, T_POP)
            y = lerp(1880, 1790, eio(kk)) + 10 * math.sin(t * 11)
            rot = lerp(16, 30, eio(kk)) + 8 * math.sin(t * 12)
        return dict(x=x, y=y, rot=rot, flip=-1, mouth=0.15, eye="norm", tail=t * 16)
    if t < T_PAPEX:
        p = seg(t, T_POP + 0.06, T_PAPEX)
        x = lerp(640, HC, eio(p))
        y = lerp(1790, 1290, eout(p))
        rot = lerp(30, 90, eout(cl(p * 1.6)))
        return dict(x=x, y=y, rot=rot, flip=-1, mouth=0.6, eye="norm", tail=t * 30)
    if t < T_PLAND:
        p = ein(seg(t, T_PAPEX, T_PLAND))
        return dict(x=HC, y=lerp(1290, ICE - 46, p), rot=lerp(90, 0, eio(seg(t, T_PAPEX, T_PLAND))), flip=-1, mouth=0.6, eye="norm", tail=t * 30)
    LY = ICE - 46
    if t < T_WAKE:
        k = t - T_PLAND
        hop = abs(math.sin(k * 9)) * 60 * math.exp(-k * 2.6) if k < 0.9 else 0
        rot = 10 * math.sin(k * 18) * math.exp(-k * 3)
        eye = "x" if k > 0.6 else "norm"
        return dict(x=HC, y=LY - hop, rot=rot, flip=-1, mouth=0.5, eye=eye, tail=t * 20 * math.exp(-k * 2), dizzy=k > 0.6)
    if t < T_SLAPN + 0.12:
        k = seg(t, T_WAKE, T_SLAPN)
        # tail swings up and over toward Nibbo (tail at +x)
        rot = lerp(0, 34, eio(k)) if t < T_SLAPN else 34 - 40 * seg(t, T_SLAPN, T_SLAPN + 0.12)
        return dict(x=HC, y=LY - 40 * math.sin(math.pi * cl(k)), rot=rot, flip=-1, mouth=0.2, eye="smug", tail=t * 30)
    if t < T_SLAPG + 0.12:
        k = seg(t, T_SLAPN + 0.12, T_SLAPG)
        rot = lerp(-6, -32, eio(k)) if t < T_SLAPG else -32 + 30 * seg(t, T_SLAPG, T_SLAPG + 0.12)
        return dict(x=HC - 10 * k, y=LY - 30 * math.sin(math.pi * cl(k)), rot=rot, flip=-1, mouth=0.2, eye="smug", tail=t * 30)
    if t < T_SPLASH + 0.25:
        p = seg(t, T_DIVE0, T_SPLASH + 0.25)
        if t < T_DIVE0:
            return dict(x=HC, y=LY, rot=-2, flip=-1, mouth=0.2, eye="smug", tail=t * 30)
        x = HC
        y = LY - 170 * math.sin(math.pi * cl(p / 0.45)) if p < 0.45 else lerp(LY, 1760, ein((p - 0.45) / 0.55))
        rot = lerp(0, -90, eio(cl(p / 0.5)))
        return dict(x=x, y=y, rot=rot, flip=-1, mouth=0.4, eye="smug", tail=t * 30)
    if t < T_SWIM1 + 0.6:
        p = seg(t, T_SPLASH + 0.25, T_SWIM1 + 0.6)
        x = lerp(HC, 1250, ein(p))
        y = lerp(1760, 1860, eio(p))
        rot = lerp(-90, 0, eout(cl(p * 2.5)))
        return dict(x=x, y=y, rot=rot, flip=1, mouth=0.2, eye="smug", tail=t * 22)
    return None


# ---------------------------------------------------------------- rods & lines
G_ROD_C, N_ROD_C = "#c8483a", "#2a8ad8"
RL1, RL2 = 340.0, 236.0


def rods_and_lines(t, g, n):
    """returns (svg_behind_water_tint, svg_front, fish_on_lines_svg)"""
    out = []
    fishes = []
    # ---- tips
    if g["stuck"]:
        hl = g["hl"]
        b = math.sin(t * 9)
        tip1 = (HC - 70, WATER + 30 + 6 * b)
        tip2 = (HC - 40, WATER + 40 - 6 * b)
        bases = [(hl, tip1, G_ROD_C, -60), (hl, tip2, N_ROD_C, -50)]
        for (h_, tp, c, bd) in bases:
            out.append(rod(h_[0], h_[1], tp[0], tp[1], c, bd))
        pk = pike_state(t)
        mx, my = fish_mouth(pk["x"], pk["y"], PIK_S, pk["rot"], "pike", pk["flip"])
        out.append(line([tip1, (mx, my)]) + line([tip2, (mx + 4, my + 4)]))
        return "".join(out), fishes
    # R1 (Grumpo's rod) holder: always Grumpo
    hr = g["hr"]
    two = T_SNATCH1 <= t < T_GIVE1 + 0.01
    pk = pike_state(t)
    aim = None
    if T_POP <= t < T_DIVE0 and pk:
        aim = fish_mouth(pk["x"], pk["y"], PIK_S, pk["rot"], "pike", pk["flip"])
    if two and t >= T_POP:
        # both rods in the left hand, aimed at the pike
        hl = g["hl"]
        if aim and t < T_PLAND:
            a = math.atan2(aim[1] - hl[1], aim[0] - hl[0])
            a = max(min(a, math.radians(-15)), math.radians(-150))
        else:
            a = math.radians(-30)
        tipA = (hl[0] + RL1 * math.cos(a), hl[1] + RL1 * math.sin(a))
        tipB = (hl[0] + RL2 * math.cos(a - 0.12), hl[1] + RL2 * math.sin(a - 0.12))
        bend = 26 if aim and t < T_PLAND else 0
        out.append(rod(hl[0], hl[1], tipA[0], tipA[1], G_ROD_C, bend))
        if t >= T_GIVE0:
            h2 = g["hr"]
            a2 = math.radians(lerp(-62, -100, seg(t, T_GIVE0, T_GIVE1)))
            tipB = (h2[0] + RL2 * math.cos(a2), h2[1] + RL2 * math.sin(a2))
            out.append(rod(h2[0], h2[1], tipB[0], tipB[1], N_ROD_C, 0))
        else:
            out.append(rod(hl[0] + 6, hl[1] + 4, tipB[0], tipB[1], N_ROD_C, bend))
        if aim and t < T_PLAND:
            out.append(line([tipA, aim]) + line([tipB, (aim[0] + 4, aim[1] + 3)]))
        elif aim:
            out.append(line([tipA, aim], 90) + line([tipB, (aim[0] + 4, aim[1] + 3)], 80))
        else:
            out.append(line([tipA, (tipA[0] + 4, tipA[1] + 70)], 0) + line([tipB, (tipB[0] + 3, tipB[1] + 60)], 0))
        return "".join(out), fishes
    # ---- R1 normal (Grumpo's left hand)
    if t >= T_GIVE1:
        return r2_part(t, g, n, out, fishes, two)
    hr = g["hl"]
    if t < T_JMP0:
        a1 = math.radians(lerp(-80, -34, eout(seg(t, 0, T_ARR)))) if t < T_ARR else math.radians(-34 + wob(t, T_ARR, 0.4, 6, 40))
    else:
        a1 = math.radians(-34)
        if T_JMP0 <= t < T_SLAM + 0.2:
            a1 = math.radians(-55)
        if T_YANK1 - 0.05 <= t < T_FLICK + 0.35:
            a1 = math.radians(-55)
            if t >= T_FLICK:
                a1 = math.radians(lerp(-55, -12, eout(seg(t, T_FLICK, T_FLICK + 0.15))))
        if T_DRAG0 <= t < T_STUCK:
            a1 = math.radians(lerp(-34, 40, seg(t, T_DRAG0, T_STUCK)))
    tip1 = (hr[0] + RL1 * math.cos(a1), hr[1] + RL1 * math.sin(a1))
    bend1 = 0
    if T_SBITE <= t < T_YANK1:
        bend1 = 18 * seg(t, T_SBITE, T_SBITE + 0.1)
        tip1 = (tip1[0] + 4, tip1[1] + 26 * seg(t, T_SBITE, T_SBITE + 0.1))
    if T_PBITE <= t < T_STUCK:
        bend1 = 40
        tip1 = (tip1[0] + 10, tip1[1] + 50)
    out.append(rod(hr[0], hr[1], tip1[0], tip1[1], G_ROD_C, bend1))
    # R1 line
    if t < T_CAST:
        out.append(line([tip1, (tip1[0] + 2, tip1[1] + 60)]))
        out.append(hook_svg(tip1[0] + 2, tip1[1] + 64))
    elif t < T_YANK1:
        hy = lerp(tip1[1] + 60, 1720, eout(seg(t, T_CAST, T_CAST + 0.45)))
        by = min(WATER, hy - 10)
        dip = 0
        if T_SBITE <= t:
            dip = 22 * abs(math.sin((t - T_SBITE) * 18))
            hy += 30
        out.append(line([tip1, (tip1[0], by + dip), (tip1[0], hy)]))
        if hy > WATER + 20:
            out.append(bobber(tip1[0], WATER - 4 + dip))
        out.append(hook_svg(tip1[0], hy))
        if T_SBITE <= t:
            fishes.append(fish(tip1[0] + 2, hy + 18, SAR_S, -80 + 10 * math.sin(t * 30), "sardine", 1, 0.8, "norm", t * 30))
    elif t < T_FLICK:
        p = seg(t, T_YANK1, T_YANK1 + 0.28)
        hy = lerp(1740, tip1[1] + 90, eout(p))
        hx = tip1[0] + 6 * math.sin(t * 8)
        out.append(line([tip1, (hx, hy)]))
        fishes.append(fish(hx + 2, hy + 18, SAR_S, -90 + 14 * math.sin(t * 22), "sardine", 1, 0.8, "norm", t * 40))
    elif t < T_GCAST:
        out.append(line([tip1, (tip1[0] + 2, tip1[1] + 60)]))
        out.append(hook_svg(tip1[0] + 2, tip1[1] + 64))
        if t < T_GULP:
            p = seg(t, T_FLICK, T_GULP)
            fx, fy = arc(p, (tip1[0], tip1[1] + 90), (NX0 - 4, NY0 + 14), 140)
            fishes.append(fish(fx, fy, SAR_S, -720 * p, "sardine", 1, 0.8, "norm", t * 40))
    elif t < T_DRAG0:
        hy = lerp(tip1[1] + 60, 1720, eout(seg(t, T_GCAST, T_GCAST + 0.45)))
        if t >= T_PBITE:
            pk = pike_state(t)
            mx, my = fish_mouth(pk["x"], pk["y"], PIK_S, pk["rot"], "pike", pk["flip"])
            out.append(line([tip1, (tip1[0] + 4, WATER), (mx, my)]))
        else:
            out.append(line([tip1, (tip1[0], min(WATER, hy - 10)), (tip1[0], hy)]))
            if hy > WATER + 20:
                out.append(bobber(tip1[0], WATER - 4 + 3 * math.sin(t * 4)))
            out.append(hook_svg(tip1[0], hy))
    else:  # dragging
        pk = pike_state(t)
        mx, my = fish_mouth(pk["x"], pk["y"], PIK_S, pk["rot"], "pike", pk["flip"])
        out.append(line([tip1, (mx, my)]))
    return r2_part(t, g, n, out, fishes, two)


def r2_part(t, g, n, out, fishes, two):
    # ---- R2 (Nibbo's rod)
    if T_SNATCH0 <= t < T_SNATCH1:
        k = seg(t, T_SNATCH0, T_SNATCH1)
        if k < 0.5:
            h2 = n["hands"][0] if n["hands"] else (NX0 - 92, NY0 + 18)
        else:
            h2 = g["hr"]
        a2 = math.radians(lerp(-118, -62, eio(k)))
        tip2 = (h2[0] + RL2 * math.cos(a2), h2[1] + RL2 * math.sin(a2))
        out.append(rod(h2[0], h2[1], tip2[0], tip2[1], N_ROD_C, 0))
        out.append(line([tip2, (tip2[0], tip2[1] + 60)]))
    elif two:
        h2 = g["hr"]
        a2 = math.radians(-62)
        if T_DRAG0 <= t < T_STUCK:
            a2 = math.radians(lerp(-62, 20, seg(t, T_DRAG0, T_STUCK)))
        tip2 = (h2[0] + RL2 * math.cos(a2), h2[1] + RL2 * math.sin(a2))
        bend2 = 0
        if T_PBITE <= t < T_STUCK:
            bend2 = -30
            tip2 = (tip2[0] + 10, tip2[1] + 40)
        out.append(rod(h2[0], h2[1], tip2[0], tip2[1], N_ROD_C, bend2))
        if t < T_GCAST:
            out.append(line([tip2, (tip2[0], tip2[1] + 60)]))
        elif t < T_PBITE:
            hy = lerp(tip2[1] + 60, 1740, eout(seg(t, T_GCAST + 0.06, T_GCAST + 0.5)))
            out.append(line([tip2, (tip2[0], min(WATER, hy - 10)), (tip2[0], hy)]))
            if hy > WATER + 20:
                out.append(bobber(tip2[0], WATER - 4 + 3 * math.sin(t * 4 + 1)))
            out.append(hook_svg(tip2[0], hy))
        else:
            pk = pike_state(t)
            mx, my = fish_mouth(pk["x"], pk["y"], PIK_S, pk["rot"], "pike", pk["flip"])
            out.append(line([tip2, (tip2[0], WATER), (mx + 4, my + 4)]))
    elif n["has_rod"] and not n["hidden"] and n["hands"]:
        h2 = n["hands"][0]
        if t < T_ARR:
            a2 = math.radians(lerp(-90, -118, eout(seg(t, 0, T_ARR))))
        elif t < T_NCAST:
            a2 = math.radians(-118 + wob(t, T_ARR, 0.4, 6, 40))
            if t > T_NPOP0:
                a2 = math.radians(-100)
        elif t < T_NCAST + 0.25:
            a2 = math.radians(lerp(-80, -118, eout(seg(t, T_NCAST, T_NCAST + 0.25))))
        elif t < T_NYANK:
            a2 = math.radians(-118)
        elif t < T_TCATCH:
            a2 = math.radians(lerp(-118, -88, eout(seg(t, T_NYANK - 0.04, T_NYANK + 0.12))))
        elif t >= T_GIVE1:
            a2 = math.radians(-118)
        else:
            a2 = math.radians(-100)
        if n["hug"]:
            h2 = (n["x"] - 70, n["y"] + 6)
            a2 = math.radians(-100)
        tip2 = (h2[0] + RL2 * math.cos(a2), h2[1] + RL2 * math.sin(a2))
        bend2 = 0
        if T_TBITE <= t < T_NYANK:
            bend2 = -16
            tip2 = (tip2[0] - 4, tip2[1] + 22)
        out.append(rod(h2[0], h2[1], tip2[0], tip2[1], N_ROD_C, bend2))
        # line
        if t < T_NCAST or (T_TCATCH <= t < T_CAST2 and t >= T_BUCKET):
            out.append(line([tip2, (tip2[0] - 2, tip2[1] + 60)]))
            out.append(hook_svg(tip2[0] - 2, tip2[1] + 64))
        elif T_NCAST <= t < T_NYANK:
            hy = lerp(tip2[1] + 60, 1700, eout(seg(t, T_NCAST + 0.1, T_NCAST + 0.55)))
            lx = tip2[0]
            # Grumpo flicks the line aside; it swings back
            if T_POKE0 <= t < T_POKE1 + 0.6:
                k = t - (T_POKE0 + 0.18)
                sw = 0 if k < 0 else 110 * math.exp(-k * 4) * math.cos(k * 14)
            else:
                sw = 0
            by = min(WATER, hy - 10)
            dip = 0
            if t >= T_TBITE:
                dip = 22 * abs(math.sin((t - T_TBITE) * 18))
                hy += 24
            pts = [tip2, (lx + sw * 0.6, by + dip), (lx + sw, hy)]
            out.append(line(pts))
            if hy > WATER + 20:
                out.append(bobber(lx + sw * 0.6, WATER - 4 + dip))
            out.append(hook_svg(lx + sw, hy))
            if t >= T_TBITE:
                fishes.append(fish(lx + 6, hy + 30, TRO_S, -70 + 10 * math.sin(t * 30), "trout", -1, 0.8, "norm", t * 30))
        elif T_NYANK <= t < T_TCATCH:
            fx, fy = kf(t, TROUT_KEYS, lambda p: p)
            out.append(line([tip2, (fx, fy - 20)]))
            p = seg(t, T_NYANK, T_TCATCH)
            fishes.append(fish(fx, fy, TRO_S, -90 + 300 * p, "trout", -1, 0.9, "norm", t * 40))
        elif T_TCATCH <= t < T_BUCKET:
            fx, fy = (n["x"] - 10, n["y"] + 14)
            out.append(line([tip2, (fx - 50, fy)], 30))
        elif t >= T_CAST2:
            hy = lerp(tip2[1] + 60, 1700, eout(seg(t, T_CAST2 + 0.06, T_CAST2 + 0.5)))
            out.append(line([tip2, (tip2[0], min(WATER, hy - 10)), (tip2[0], hy)]))
            if hy > WATER + 20:
                out.append(bobber(tip2[0], WATER - 4 + 3 * math.sin(t * 4 + 1)))
            out.append(hook_svg(tip2[0], hy))
    # R1 recast at the end (Grumpo alone holds R1 again in the right hand after the give)
    return "".join(out), fishes


def r1_end_line(t, g):
    """after the give: Grumpo's single rod in the right hand + cast."""
    hr = g["hl"]
    a1 = math.radians(-34)
    tip1 = (hr[0] + RL1 * math.cos(a1), hr[1] + RL1 * math.sin(a1))
    o = [rod(hr[0], hr[1], tip1[0], tip1[1], G_ROD_C, 0)]
    if t < T_CAST2:
        o.append(line([tip1, (tip1[0] + 2, tip1[1] + 60)]))
        o.append(hook_svg(tip1[0] + 2, tip1[1] + 64))
    else:
        hy = lerp(tip1[1] + 60, 1720, eout(seg(t, T_CAST2, T_CAST2 + 0.45)))
        o.append(line([tip1, (tip1[0], min(WATER, hy - 10)), (tip1[0], hy)]))
        if hy > WATER + 20:
            o.append(bobber(tip1[0], WATER - 4 + 3 * math.sin(t * 4)))
        o.append(hook_svg(tip1[0], hy))
    return "".join(o)


# ---------------------------------------------------------------- drawing characters
def wet_drips(x, y, rot, k, t, r):
    if k <= 0:
        return ""
    o = []
    for j, dx in enumerate((-0.6, 0.1, 0.7)):
        p = (t * 1.4 + j * 0.37) % 1
        px = x + dx * r
        py = y + r * 0.75 + p * 70
        o.append(f'<path d="M{px:.1f} {py-12:.1f} q8 12 0 18 q-8 -6 0 -18z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{k*(1-p):.2f}"/>')
    o.append(f'<path d="M{x - r*0.7:.1f} {y - r*0.55:.1f} q{r*0.3:.1f} -{r*0.25:.1f} {r*0.6:.1f} -{r*0.1:.1f}" fill="none" stroke="#e8fbff" stroke-width="6" stroke-linecap="round" opacity="{0.7*k:.2f}"/>')
    return "".join(o)


def draw_grumpo(ctx, g, t):
    if g.get("hidden"):
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    o = []
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, 0.0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    o.append(fish_print(x, y, rot, GS, -1, g["prints"]))
    o.append(fish_print(x, y, rot, GS, 1, g["prints2"]))
    o.append(wet_drips(x, y, rot, g.get("wet", 0), t, GR))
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
    o = [nibbo(ctx, x, y, NR, "none", rot=rot, sx=n["sx"], sy=n["sy"])]
    o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n.get("snow", 0) > 0:
        k = n["snow"]
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})" opacity="{cl(k*1.4):.2f}">'
                 '<circle cx="-30" cy="0" r="30" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/><circle cx="20" cy="18" r="34" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/>'
                 '<circle cx="34" cy="-22" r="24" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/><circle cx="-6" cy="38" r="22" fill="#ffffff" stroke="#9fb3d4" stroke-width="4"/>'
                 '<path d="M-90 -70 Q -96 -120 -40 -118 Q -10 -146 26 -126 Q 76 -132 86 -96 Q 104 -78 88 -60 Q 40 -78 0 -66 Q -40 -80 -90 -70Z" fill="#ffffff" stroke="#9fb3d4" stroke-width="5"/></g>')
    if n.get("prints", 0) > 0:
        o.append(fish_print(x, y, rot, NR / 120 * 0.95, 1, n["prints"]))
    o.append(wet_drips(x, y, rot, n.get("wet", 0), t, NR))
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


# ---------------------------------------------------------------- camera
CK = [(0.0, (545, 1392, 1.30)), (1.2, (545, 1392, 1.30)), (1.5, (640, 1372, 1.16)), (2.1, (700, 1368, 1.13)),
      (3.3, (690, 1368, 1.13)), (3.7, (560, 1385, 1.30)), (4.1, (440, 1385, 1.42)), (4.7, (450, 1385, 1.42)),
      (5.05, (600, 1385, 1.34)), (5.9, (600, 1388, 1.32)), (6.3, (560, 1420, 1.30)), (7.4, (560, 1430, 1.30)),
      (7.9, (520, 1392, 1.30)), (8.3, (470, 1380, 1.42)), (8.8, (560, 1390, 1.32)), (9.8, (545, 1400, 1.30)),
      (10.4, (560, 1480, 1.26)), (11.0, (560, 1480, 1.26)), (11.5, (545, 1420, 1.30)), (12.3, (580, 1430, 1.36)),
      (13.0, (560, 1430, 1.48)), (13.5, (580, 1430, 1.42)), (15.5, (600, 1420, 1.36)), (15.9, (560, 1330, 1.12)),
      (16.9, (565, 1370, 1.15)), (17.6, (565, 1385, 1.15)), (18.8, (565, 1388, 1.16)), (19.6, (565, 1390, 1.16)),
      (20.5, (565, 1410, 1.15)), (21.2, (565, 1400, 1.17)), (22.2, (565, 1392, 1.19)), (24.0, (565, 1392, 1.22))]
SHAKES = [(T_ARR, 6, 0.2), (T_SLAM, 22, 0.45), (T_NHIT, 8, 0.25), (T_YANK1, 5, 0.2), (T_TSLAP, 12, 0.3), (T_TUG, 8, 0.2),
          (T_STUCK, 14, 0.35), (T_POP, 14, 0.3), (T_PLAND, 30, 0.6), (T_SLAPN, 10, 0.25), (T_SLAPG, 10, 0.25), (T_SPLASH, 10, 0.3)]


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
    for t0, a_, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a_ * (1 - (t - t0) / d))
    cy -= 84
    z *= 1.07
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- counter
def catch_counter(t):
    if t < CATCH1:
        return counter(t, "0 KG", "CATCH", 0, 3)
    if t < CATCH2:
        return counter(t, "0.1 KG", "CATCH", 1, 3, bump_t=CATCH1)
    if t < CATCH3:
        return counter(t, "3 KG", "CATCH", 2, 3, bump_t=CATCH2)
    if t < CATCH4:
        return counter(t, "250 KG", "CATCH", 3, 3, bump_t=CATCH3)
    return counter(t, "0 KG", "CATCH", 0, 3, bump_t=CATCH4)


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    g = g_state(t)
    n = n_state(t)

    L = [world_back(t)]
    # snowbanks
    bulge = 0.0
    if T_NHIT <= t < T_NPOP1:
        bulge = 0.18 * math.exp(-(t - T_NHIT) * 4) + (0.12 * math.sin(math.pi * seg(t, T_NPOP0 - 0.15, T_NPOP0)) if t > T_NPOP0 - 0.15 else 0)
    L.append(snowbank(-80, ICE, 170, 120))
    # buckets
    tail_t = t if t >= T_BUCKET else None
    L.append(bucket(150, ICE))

    # underwater
    L.append(world_water(t))
    rodsvg, fishes = rods_and_lines(t, g, n)
    # free fish
    sd = sardine_state(t)
    if sd:
        L.append(fish(sd["x"], sd["y"], SAR_S, sd["rot"], "sardine", sd["flip"], sd["mouth"], "norm", sd["tail"]))
    tf = trout_free(t)
    if tf:
        L.append(fish(tf["x"], tf["y"], TRO_S, tf["rot"], "trout", tf["flip"], tf["mouth"], "norm", tf["tail"]))
    pk = pike_state(t)
    pike_svg = ""
    if pk:
        pike_svg = fish(pk["x"], pk["y"], PIK_S, pk["rot"], "pike", pk["flip"], pk["mouth"], pk.get("eye", "norm"), pk["tail"])
    under_pike = pk is not None and pk["y"] > WATER + 60 and not (T_POP <= t < T_SPLASH + 0.1 and pk["y"] < 1700)
    if under_pike:
        L.append(pike_svg)
        L.append(bubbles(pk["x"] - 120, pk["y"] - 30, t, 0.9, 4, 3))
    # Grumpo's lower half in the water when stuck: drawn now, top half later with clip
    stuck_svg = ""
    if g["stuck"]:
        stuck_svg = draw_grumpo(ctx, g, t)
        L.append(stuck_svg)
        L.append(bubbles(HC + 40, ICE + 160, t, 1.0, 5, 7))
    # fish on lines (underwater parts)
    under_f = [f for f in fishes]
    L.append(water_tint())
    L.append(world_ice(t))
    L.append(ice_cracks(HC - 230, seg(t, T_SLAM, T_SLAM + 0.9)))
    if g["stuck"]:
        cid = ctx.uid("abv")
        ctx.defs.append(f'<clipPath id="{cid}"><rect x="-900" y="-2000" width="3000" height="{2000 + ICE + 30}"/></clipPath>')
        L.append(f'<g clip-path="url(#{cid})">{draw_grumpo(ctx, g, t)}</g>')
        L.append(f'<path d="M{HC-112} {ICE+20} Q {HC} {ICE+46} {HC+112} {ICE+20}" fill="none" stroke="#e8fbff" stroke-width="7" stroke-linecap="round" opacity="0.9"/>')
    # snowbank right (Nibbo crashes into it)
    L.append(snowbank(SNOWB_X + 40, ICE, 150, 150, bulge))
    L.append(bucket(BUCKET_X, ICE, tail_t=tail_t))

    # rods + lines (behind the bodies; hands are drawn on top)
    L.append(rodsvg)
    if t >= T_GIVE1:
        L.append(r1_end_line(t, g))
    # characters
    if not g["stuck"]:
        L.append(shadow(g["x"], ICE + 4, 140, cl(1 - (GY0 - g["y"]) / 400)))
        L.append(draw_grumpo(ctx, g, t))
    if not n.get("hidden"):
        L.append(shadow(n["x"], ICE + 4, 120, cl(1 - (NY0 - n["y"]) / 400)))
        L.append(draw_nibbo(ctx, n, t))
    # pike above water
    if pk and not under_pike:
        if T_PLAND <= t < T_WAKE:
            L.append(shadow(pk["x"], ICE + 4, 260, 1.0))
        L.append(pike_svg)
        if pk.get("dizzy") and t < T_WAKE:
            L.append(stars_ring(pk["x"] - 150, pk["y"] - 70, t, 50))
    L += fishes
    # trout hug
    if n.get("hug"):
        L.append(fish(n["x"] - 6, n["y"] + 62, TRO_S * 0.85, -8 + 6 * math.sin(t * 20), "trout", -1, 0.6, "norm", t * 30))
    L.append(g_arms(g) if not g["stuck"] else g_arms(g))
    L.append(n_arms(n))
    # trout flying into bucket
    if T_BUCKET - 0.001 <= t < T_BUCKET + 0.3:
        p = seg(t, T_BUCKET, T_BUCKET + 0.3)
        fx, fy = arc(p, (n["x"] - 12, NY0 + 18), (BUCKET_X, ICE - 80), 120)
        L.append(fish(fx, fy, TRO_S * 0.8, 90 * p - 90, "trout", -1, 0.6, "norm", t * 30))

    # ---- FX
    FX = []
    FX.append(impact(HC + 20, 1180, seg(t, T_ARR, T_ARR + 0.25)))
    FX.append(glint(HC + 20, 1180, seg(t, T_ARR, T_ARR + 0.35), 1.1))
    if T_GL0 + 0.05 <= t < T_GL1:
        FX.append(zap(GX0 + 70, NX0 - 60, 1350, t, 1 - seg(t, T_GL1 - 0.15, T_GL1)))
    FX.append(shock_ring(GX0, ICE, seg(t, T_SLAM, T_SLAM + 0.55)))
    FX.append(impact(GX0, ICE - 10, seg(t, T_SLAM, T_SLAM + 0.3), "#ffffff"))
    FX.append(chunks(GX0, ICE - 10, seg(t, T_SLAM, T_SLAM + 0.6), 10, 0.7, 4))
    FX.append(symbol(NX0, 1180, "!", seg(t, T_SLAM - 0.05, T_SLAM + 0.5)))
    if T_SLAM + 0.1 <= t < T_NHIT:
        nn = n
        FX.append(speed_lines(nn["x"] - 120, nn["y"], 0, 0.9))
        FX.append(chunks(nn["x"] - 60, ICE - 6, ((t - T_SLAM) * 3) % 1, 4, 0.4, int((t - T_SLAM) * 3) + 20))
    FX.append(snowpuff(SNOWB_X, ICE - 70, seg(t, T_NHIT, T_NHIT + 0.6), 1.5))
    FX.append(chunks(SNOWB_X, ICE - 120, seg(t, T_NHIT, T_NHIT + 0.8), 16, 1.0, 9))
    if T_NHIT + 0.2 <= t < T_NPOP0:
        # Nibbo's eyes peeking out of the snowbank
        k = seg(t, T_NHIT + 0.3, T_NHIT + 0.5)
        if k > 0:
            ex_ = SNOWB_X + 10
            FX.append(f'<g opacity="{k:.2f}"><ellipse cx="{ex_-16}" cy="{ICE-118}" rx="8" ry="11" fill="#2a1a10"/><ellipse cx="{ex_+16}" cy="{ICE-118}" rx="8" ry="11" fill="#2a1a10"/>'
                      f'<circle cx="{ex_-13}" cy="{ICE-122}" r="3" fill="#fff"/><circle cx="{ex_+19}" cy="{ICE-122}" r="3" fill="#fff"/></g>')
        FX.append(stars_ring(SNOWB_X + 10, ICE - 190, t, 60))
    FX.append(snowpuff(SNOWB_X, ICE - 100, seg(t, T_NPOP0, T_NPOP0 + 0.45), 1.0))
    FX.append(chunks(SNOWB_X - 60, NY0 - 60, seg(t, T_NSHK0, T_NSHK0 + 0.5), 10, 0.6, 11))
    # sardine
    FX.append(drops(tip_x1(t), WATER, seg(t, T_YANK1, T_YANK1 + 0.5), 8, 0.6, 13))
    FX.append(symbol(GX0 + 30, 1160, "?", seg(t, T_LOOK0 + 0.2, T_LOOK0 + 0.9), "#ffffff"))
    FX.append(heart(NX0 + 40, NY0 - 150, seg(t, T_GULP + 0.2, T_GULP + 1.1), 0.8))
    # trout
    FX.append(drops(590, WATER, seg(t, T_NYANK, T_NYANK + 0.55), 12, 0.8, 17))
    FX.append(impact(GX0 + 40, GY0 - 10, seg(t, T_TSLAP, T_TSLAP + 0.25)))
    FX.append(drops(GX0 + 40, GY0, seg(t, T_TSLAP, T_TSLAP + 0.5), 8, 0.5, 19))
    if T_TSLAP <= t < T_TSLAP + 0.5:
        FX.append(stars_ring(GX0 - 10, GY0 - 150, t, 60))
    FX.append(symbol(NX0, 1180, "!", seg(t, T_TBITE, T_TBITE + 0.5), "#ffcf3a"))
    # pike
    if T_PRISE0 + 0.2 <= t < T_PBITE:
        FX.append(symbol(GX0 + 20, 1170, "!", seg(t, T_PBITE - 0.6, T_PBITE + 0.1)))
    FX.append(impact(pike_mouth_x(t), 1730, seg(t, T_PBITE, T_PBITE + 0.25), "#ffffff"))
    if T_DRAG0 <= t < T_STUCK:
        FX.append(speed_lines(g["x"] - 140, g["y"], 0, 0.9))
    FX.append(splash_crown(HC, WATER, seg(t, T_STUCK - 0.02, T_STUCK + 0.45), 1.5))
    FX.append(drops(HC, WATER - 10, seg(t, T_STUCK, T_STUCK + 0.7), 16, 1.0, 23))
    if T_PULL0 <= t < T_POP:
        FX.append(sweat(HC + 110, ICE - 260, ((t - T_PULL0) * 1.6) % 1))
        FX.append(sweat(720 + 90, NY0 - 110, ((t - T_PULL0) * 1.6 + 0.5) % 1))
    FX.append(impact(HC, ICE - 10, seg(t, T_POP, T_POP + 0.3), "#ffffff"))
    FX.append(splash_crown(HC, WATER, seg(t, T_POP, T_POP + 0.5), 1.6))
    FX.append(drops(HC, WATER - 20, seg(t, T_POP, T_POP + 0.8), 18, 1.2, 29))
    FX.append(drops(HC, WATER - 20, seg(t, T_POP + 0.15, T_POP + 0.95), 14, 1.4, 31))
    if T_POP + 0.08 <= t < T_PLAND and pk:
        FX.append(speed_lines(pk["x"] - 40, pk["y"] + 160, 90 if t < T_PAPEX else -90, 0.8))
    FX.append(impact(HC, ICE - 30, seg(t, T_PLAND, T_PLAND + 0.35), "#ffffff"))
    FX.append(chunks(HC, ICE - 20, seg(t, T_PLAND, T_PLAND + 0.8), 18, 1.2, 37))
    FX.append(shock_ring(HC, ICE, seg(t, T_PLAND, T_PLAND + 0.6)))
    FX.append(symbol(GX0 - 20, 1140, "!", seg(t, T_PLAND + 0.05, T_PLAND + 0.65)))
    FX.append(symbol(880, 1160, "!", seg(t, T_PLAND + 0.1, T_PLAND + 0.7)))
    if T_HI5 - 0.02 <= t < T_HI5 + 0.5:
        hx, hy = 540, 1140
        FX.append(impact(hx, hy, seg(t, T_HI5, T_HI5 + 0.4), "#fff6a8"))
        FX.append(star_twinkle(hx - 60, hy - 60, seg(t, T_HI5, T_HI5 + 0.5)))
        FX.append(star_twinkle(hx + 70, hy - 30, seg(t, T_HI5 + 0.08, T_HI5 + 0.5)))
    FX.append(symbol(HC + 120, 1220, "!", seg(t, T_WAKE, T_WAKE + 0.5), "#ffcf3a"))
    FX.append(impact(820, NY0 - 10, seg(t, T_SLAPN, T_SLAPN + 0.25)))
    FX.append(impact(GX0 - 10, GY0 - 10, seg(t, T_SLAPG, T_SLAPG + 0.25)))
    FX.append(splash_crown(HC, WATER, seg(t, T_SPLASH - 0.02, T_SPLASH + 0.5), 1.7))
    FX.append(drops(HC, WATER - 20, seg(t, T_SPLASH, T_SPLASH + 0.85), 22, 1.3, 41, (195, 345)))
    FX.append(drops(HC, WATER - 20, seg(t, T_SPLASH + 0.1, T_SPLASH + 0.95), 16, 1.5, 43, (200, 340)))
    if T_SPLASH + 0.3 <= t < T_SWIM1 + 0.6:
        pk2 = pike_state(t)
        if pk2:
            FX.append(bubbles(pk2["x"] - 140, pk2["y"], t, 0.9, 4, 5))
    FX.append(heart(HC, 1170, seg(t, T_HEART, T_HEART + 1.25), 1.1))
    L += FX

    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'{backdrop(cx, cy)}'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "1 hole in the ice,", "2 FISHERMEN!"), catch_counter(t))


def tip_x1(t):
    return GX0 - 118 + RL1 * math.cos(math.radians(-34))


def pike_mouth_x(t):
    pk = pike_state(max(t, T_PRISE0))
    if not pk:
        return HC
    return fish_mouth(pk["x"], pk["y"], PIK_S, pk["rot"], "pike", pk["flip"])[0]


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "wind", 0.35, 1.1)
    sfx(0.02, "whoosh", 0.6, 1.1)
    for k in range(3):
        sfx(0.03 + k * 0.09, "snow_crunch", 0.5, 1.0 + 0.12 * k)
    sfx(T_ARR, "blade_clack", 1.0, 1.0); sfx(T_ARR + 0.01, "clack", 0.8, 1.2); sfx(T_ARR + 0.03, "shine", 0.4, 1.4)
    sfx(T_GL0, "shock", 0.5, 1.2); sfx(T_GL0 + 0.05, "zap", 0.5, 1.2); sfx(T_GL0 + 0.3, "grumble", 0.7, 0.95)
    sfx(T_JMP0, "hop", 0.8, 0.85); sfx(T_JMP0 + 0.05, "rise", 0.5, 1.0)
    sfx(T_SLAM, "snow_thump", 1.2, 0.6); sfx(T_SLAM + 0.01, "ice_crack", 1.0, 0.9); sfx(T_SLAM + 0.03, "goo_boom", 0.5, 0.9)
    sfx(T_SLAM + 0.06, "yelp", 0.6, 1.7); sfx(T_SLAM + 0.08, "skate_glide", 0.9, 1.1); sfx(T_SLAM + 0.15, "spin_up", 0.5, 1.4)
    sfx(T_SLAM + 0.3, "ice_spray", 0.5, 1.2)
    sfx(T_NHIT, "snow_thump", 1.1, 1.1); sfx(T_NHIT + 0.02, "poof", 0.8, 1.1); sfx(T_NHIT + 0.05, "mff", 0.6, 1.4)
    sfx(T_NHIT + 0.3, "tweet", 0.35, 1.3)
    sfx(T_CAST, "zip", 0.7, 1.2); sfx(T_CAST + 0.42, "plop", 0.6, 1.4)
    sfx(T_GSET, "cool", 0.4, 0.9)
    sfx(T_NPOP0, "pop", 0.7, 1.3); sfx(T_NPOP0 + 0.02, "poof", 0.6, 1.2)
    sfx(T_NSHK0, "rustle", 0.6, 1.4)
    for k in range(4):
        sfx(T_NWALK0 + 0.1 + k * 0.22, "snow_crunch", 0.55, 1.3 + 0.04 * k)
    sfx(T_SBITE - 0.4, "bubbles", 0.4, 1.5)
    sfx(T_SBITE, "blip", 0.5, 1.6); sfx(T_SBITE + 0.12, "blip", 0.5, 1.7)
    sfx(T_YANK1 - 0.04, "whoosh", 0.7, 1.4); sfx(T_YANK1, "splash_small", 0.8, 1.4)
    sfx(CATCH1, "ding", 0.45, 1.8); sfx(CATCH1 + 0.05, "squeak", 0.4, 1.8)
    sfx(T_LOOK0 + 0.05, "bleh", 0.7, 0.9)
    sfx(T_FLICK, "whoosh", 0.6, 1.6); sfx(T_FLICK + 0.02, "boing", 0.4, 1.6)
    sfx(T_GULP, "gulp", 0.9, 1.3); sfx(T_GULP + 0.15, "munch", 0.7, 1.4); sfx(T_GULP + 0.4, "munch", 0.6, 1.5)
    sfx(T_GULP + 0.5, "shine", 0.35, 1.5)
    sfx(T_NCAST, "whoosh", 0.5, 1.3); sfx(T_NCAST + 0.12, "zip", 0.6, 1.4); sfx(T_NCAST + 0.5, "plop", 0.5, 1.6)
    sfx(T_NCAST + 0.6, "innocent_whistle", 0.6, 1.1)
    sfx(T_POKE0 + 0.18, "twang", 0.6, 1.6); sfx(T_POKE0 + 0.4, "boing", 0.4, 1.4)
    sfx(T_TBITE - 0.6, "bubbles", 0.4, 1.3)
    sfx(T_TBITE, "blip", 0.5, 1.4); sfx(T_TBITE + 0.12, "blip", 0.5, 1.5); sfx(T_TBITE + 0.05, "gasp", 0.4, 1.7)
    sfx(T_NYANK, "whoosh", 0.8, 1.2); sfx(T_NYANK + 0.02, "splash", 0.7, 1.3)
    sfx(T_TSLAP, "slap", 1.2, 0.9); sfx(T_TSLAP + 0.01, "splat", 0.6, 1.2); sfx(T_TSLAP + 0.05, "squish", 0.5, 1.0)
    sfx(T_TSLAP + 0.12, "tweet", 0.35, 1.3)
    sfx(T_TCATCH, "squish", 0.6, 1.3); sfx(CATCH2, "ding", 0.5, 1.5)
    sfx(T_TCATCH + 0.1, "laugh", 0.6, 1.7)
    sfx(T_BUCKET + 0.28, "splash_small", 0.6, 1.2); sfx(T_BUCKET + 0.3, "clank", 0.4, 1.3)
    sfx(T_TSLAP + 0.75, "grumble", 0.9, 0.9)
    sfx(T_SNATCH0 + 0.1, "zip", 0.6, 1.0); sfx(T_SNATCH0 + 0.2, "gasp", 0.5, 1.7)
    sfx(T_GCAST, "whoosh", 0.6, 1.0); sfx(T_GCAST + 0.4, "plop", 0.5, 1.2); sfx(T_GCAST + 0.5, "plop", 0.5, 1.4)
    sfx(T_PRISE0, "suspense", 0.6, 0.8); sfx(T_PRISE0 + 0.2, "bubbles", 0.6, 0.7); sfx(T_PRISE0 + 0.5, "rumble", 0.4, 1.2)
    sfx(T_PBITE, "chomp", 1.1, 0.7); sfx(T_PBITE + 0.02, "metal_crash", 0.25, 1.8)
    sfx(T_TUG, "strain", 0.6, 0.9); sfx(T_TUG + 0.02, "creak", 0.6, 0.9); sfx(T_TUG + 0.05, "gasp", 0.5, 0.85)
    sfx(T_DRAG0, "zoom", 0.7, 1.0); sfx(T_DRAG0 + 0.03, "skate_glide", 0.6, 0.8)
    sfx(T_STUCK, "splash", 1.1, 0.8); sfx(T_STUCK + 0.02, "cork_pop", 0.4, 0.7); sfx(T_STUCK + 0.05, "squish", 0.7, 0.8)
    sfx(T_STUCK + 0.3, "bubbles", 0.6, 0.9)
    sfx(T_STUCK + 0.4, "strain", 0.7, 0.85); sfx(T_STUCK + 1.1, "strain", 0.6, 0.9)
    sfx(T_NLAUGH0, "laugh", 0.9, 1.6); sfx(T_NLAUGH0 + 0.45, "laugh", 0.8, 1.75)
    sfx(T_PLEAD + 0.05, "blip_down", 0.5, 0.8); sfx(T_PLEAD + 0.2, "squeak", 0.4, 1.1)
    sfx(T_NSOFT, "blip", 0.3, 1.3)
    for k in range(2):
        sfx(T_NGO0 + 0.05 + k * 0.2, "snow_crunch", 0.5, 1.3)
    sfx(T_GRIP, "clap", 0.5, 1.4)
    for k in range(3):
        tk = T_PULL0 + (k + 0.5) * (T_POP - T_PULL0) / 3
        sfx(tk, "strain", 0.8, 1.2 + 0.1 * k); sfx(tk + 0.02, "stretch", 0.7, 0.9 + 0.1 * k)
    sfx(T_PULL0 + 0.3, "creak", 0.6, 0.9)
    sfx(T_POP, "cork_pop", 1.3, 0.8); sfx(T_POP + 0.02, "splash", 1.0, 0.9); sfx(T_POP + 0.04, "launch", 0.6, 1.1)
    sfx(T_POP + 0.1, "yelp", 0.5, 1.7); sfx(T_POP + 0.15, "zoom", 0.6, 1.1)
    sfx(T_NLAND, "thud", 0.7, 1.3); sfx(T_GLAND, "thud", 0.8, 0.9); sfx(T_GLAND + 0.02, "snow_crunch", 0.5, 0.9)
    sfx(T_PAPEX - 0.05, "fall_whistle", 0.8, 1.0)
    sfx(T_PLAND, "goo_boom", 0.7, 0.7); sfx(T_PLAND, "snow_thump", 1.3, 0.55); sfx(T_PLAND + 0.02, "splat", 0.9, 0.7)
    sfx(T_PLAND + 0.04, "ice_crack", 0.6, 1.2); sfx(CATCH3, "ka_ching", 0.6, 1.0)
    for k in range(3):
        sfx(T_PLAND + 0.18 + k * 0.2, "squish", 0.6, 0.8 + 0.08 * k)
    sfx(T_PLAND + 0.7, "tweet", 0.35, 1.2)
    sfx(T_STARE, "gasp", 0.5, 0.9); sfx(T_STARE + 0.05, "gasp", 0.5, 1.7)
    sfx(T_GRIN, "laugh", 0.7, 1.0); sfx(T_GRIN + 0.03, "laugh", 0.6, 1.65)
    sfx(T_HI0, "hop", 0.6, 1.0); sfx(T_HI0 + 0.02, "hop", 0.6, 1.5)
    sfx(T_HI5, "clap", 1.1, 1.0); sfx(T_HI5 + 0.02, "shine", 0.6, 1.2); sfx(T_HI5 + 0.05, "cheer", 0.5, 1.3)
    sfx(T_WAKE, "blip", 0.6, 0.7); sfx(T_WAKE + 0.05, "alert", 0.4, 1.0)
    sfx(T_SLAPN - 0.08, "whoosh", 0.6, 1.3)
    sfx(T_SLAPN, "slap", 1.1, 1.1); sfx(T_SLAPN + 0.01, "splat", 0.5, 1.3); sfx(T_SLAPN + 0.05, "yelp", 0.5, 1.8)
    sfx(T_SLAPG - 0.08, "whoosh", 0.6, 1.1)
    sfx(T_SLAPG, "slap", 1.2, 0.85); sfx(T_SLAPG + 0.01, "splat", 0.5, 1.0); sfx(T_SLAPG + 0.06, "grumble", 0.5, 1.0)
    sfx(T_DIVE0, "boing", 0.5, 0.9); sfx(T_DIVE0 + 0.08, "whoosh", 0.6, 0.9)
    sfx(T_SPLASH, "splash", 1.3, 0.75); sfx(T_SPLASH + 0.03, "splash", 0.8, 1.1); sfx(T_SPLASH + 0.2, "rain", 0.4, 1.2)
    sfx(CATCH4, "blip_down", 0.6, 0.8); sfx(CATCH4 + 0.12, "error_beep", 0.35, 1.0)
    sfx(T_SPLASH + 0.4, "bubbles", 0.6, 1.0)
    sfx(T_LOOKB, "blip", 0.4, 1.2)
    sfx(T_LAUGH2, "laugh", 0.9, 1.0); sfx(T_LAUGH2 + 0.04, "laugh", 0.8, 1.65); sfx(T_LAUGH2 + 0.45, "laugh", 0.7, 1.05)
    sfx(T_GIVE0 + 0.1, "zip", 0.4, 1.4)
    sfx(T_CAST2, "whoosh", 0.6, 1.2); sfx(T_CAST2 + 0.4, "plop", 0.5, 1.3); sfx(T_CAST2 + 0.48, "plop", 0.5, 1.6)
    sfx(T_HEART, "shine", 0.5, 1.3); sfx(T_HEART + 0.05, "kiss", 0.4, 1.2)
    sfx(T_HEART + 0.4, "wind", 0.4, 1.1)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events", "DUR", DUR)
