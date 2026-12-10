"""Grumpo & Nibbo — Episode 52: 1 Christmas Tree Left… XMAS TREE WAR! (snowy Christmas tree lot at night, 60 fps).

Front view of a snowy Christmas-tree lot at night: string lights between two posts, a sold-out board (5 crossed-out
tree icons + 1), empty stands, a wooden fence, snowy hills with village lights. ONE fir tree left in its stand.
'1 thing, 2 people'. Structure F (climbing counter BRANCHES 10 -> 0 -> 10). Ending: Nibbo wins.
  0. Both lunge in and slap the trunk at the same moment, glare (spark).
  1. Tug of war: Nibbo yanks, Grumpo mega-yanks back -> the tree whips over like a spring, dumps its snow on
     Grumpo's face and flings 2 branches off.                                                   (10 -> 8)
  2. Grumpo rips the tree out of the stand and shakes it overhead; Nibbo dangles from a branch tip.
     Branches fly off, Nibbo's branch snaps -> Nibbo flies into the snowbank (only eyes).      (8 -> 5)
  3. Nibbo leaps onto the treetop and bends the whole tree down like a fishing rod. Grumpo yanks it back ->
     TWANG, it slingshots Nibbo into the sky; the recoil flings 3 more branches.               (5 -> 2)
  4. Grumpo raises his 'victory' tree: one branch drops, then the last one lands on his head.  (2 -> 0)
  5. Nibbo falls from the sky into the pile of branches; then zips around at blur speed and rebuilds a
     perfect tree from the fallen branches (0 -> 10), even snatching the one off Grumpo's head; throws the
     spare string of lights on it -> it lights up.
  6. Grumpo stares at his bare stick. Nibbo kindly hangs one red bauble on it -> the stick slowly bends and
     the bauble lands 'tink' on Grumpo's head. Nibbo giggles, wink.
Hook: "1 tree left, 2 buyers:" / "XMAS TREE WAR!". Counter: BRANCHES.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL
from hook import overlay, hook_title, counter

W, H, FPS = 1080, 1920, 60
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

G = 1500.0                 # snow surface
GY = G - GR
NY = G - NR
TX, TB = 540.0, 1488.0     # tree base in the stand
HT = 440.0                 # trunk length
HB = (470.0, 1300.0)       # tree base while held overhead
PB = (470.0, 1488.0)       # tree base when Grumpo plants it
CONE_X = 740.0
POST_R = 1040.0
HOOK = (1040.0, 1262.0)    # spare light coil hook on right post
BAUB0 = (1040.0, 1336.0)   # spare red bauble hanging on the post

TIERS = [(95, 160, 130), (170, 134, 120), (240, 108, 110), (305, 82, 100), (365, 56, 95)]   # (attach h, half width, height)
KEYS = [f"{i}{s}" for i in range(5) for s in "LR"]


def tier_of(key):
    return TIERS[int(key[0])], (-1 if key[1] == "L" else 1)


# ---------------------------------------------------------------- times
T_GRAB = 0.28
T_GL0, T_GL1 = 0.40, 1.08
T_TUG0, T_TUG1 = 1.08, 2.20
T_NYANK = 2.40
T_WHIP = 2.62
T_SNOW = 2.66
T_SHAKEH0, T_SHAKEH1 = 3.28, 3.62
T_NLAUGH0, T_NLAUGH1 = 2.95, 3.62
T_CROUCH = 3.62
T_LIFT0, T_LIFT1 = 3.78, 4.12
T_SHK0, T_SHK1 = 4.12, 5.30
T_NSNAP = 5.10
T_NBANK = 5.48
T_PLANT0, T_PLANT1 = 5.32, 5.62
T_NPOP = 6.02
T_NRUN0, T_NJUMP0, T_NGRAB = 6.55, 6.85, 7.25
T_BEND1 = 7.90
T_YANK = 8.32
T_VIC0, T_VIC1 = 8.95, 9.22
T_WIG = 9.30
T_SHOCK = 9.55
T_LAST = 9.90
T_HEAD = 10.15
T_LOWER0, T_LOWER1 = 10.28, 10.5
T_NFALL0, T_NPILE = 10.30, 10.72
T_BUILD0, STEP = 11.0, 0.24
T_BUILD1 = T_BUILD0 + STEP * 10
T_COIL = 13.90
T_THROW0, T_THROW1 = 14.05, 14.40
T_LIGHTS = 14.62
T_BAUB = 15.50
T_HOP0, T_HOP1 = 15.62, 15.95
T_UP1 = 16.28
T_DOWN1 = 16.60
T_BEND_E0, T_BEND_E1 = 16.62, 17.42
T_GIG0 = 17.55
T_WINK = 18.20
DUR = 19.0

ORDER = ["0L", "0R", "1L", "1R", "2L", "2R", "3L", "3R", "4L", "4R"]

# detach schedule: key -> (t_detach, rest centroid (x, y, rot), flight dur, arc height)
DET = {
    "4L": (2.60, (175, G - 30, -14), 0.75, 280),
    "3L": (2.63, (232, G - 34, 16), 0.80, 320),
    "1L": (4.50, (158, G - 40, 24), 0.70, 240),
    "2R": (4.82, (880, G - 30, 14), 0.65, 250),
    "0R": (T_NSNAP, (898, 1414, -38), T_NBANK - T_NSNAP, 210),
    "1R": (8.40, (676, G - 36, -10), 0.72, 400),
    "2L": (8.47, (800, G - 34, 12), 0.76, 440),
    "0L": (8.54, (872, G - 40, -6), 0.82, 380),
    "3R": (9.40, (548, G - 32, 22), 0.40, 30),
    "4R": (T_LAST, None, T_HEAD - T_LAST, 60),   # lands on Grumpo's head
}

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


def damp(t, t0, amp, f=2.6, decay=4.0):
    k = t - t0
    if k < 0:
        return amp
    return amp * math.cos(2 * math.pi * f * k) * math.exp(-decay * k)


def rotp(x, y, deg):
    a = math.radians(deg)
    return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#050818" stop-opacity="0"/><stop offset="1" stop-color="#050818" stop-opacity="0.38"/></radialGradient>'
    '<linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1438"/><stop offset="0.5" stop-color="#22306e"/><stop offset="1" stop-color="#4a5fa8"/></linearGradient>'
    '<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f8ff"/><stop offset="1" stop-color="#c3d2ee"/></linearGradient>'
    '<linearGradient id="snowbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6eefc"/><stop offset="1" stop-color="#a9bde2"/></linearGradient>'
    '<linearGradient id="frozen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e5444"/><stop offset="1" stop-color="#47352c"/></linearGradient>'
    '<linearGradient id="hillfar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ea6d8"/><stop offset="1" stop-color="#6d86c0"/></linearGradient>'
    '<linearGradient id="hillmid" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b8c9ec"/><stop offset="1" stop-color="#93aad8"/></linearGradient>'
    '<radialGradient id="moonglow"><stop offset="0.3" stop-color="#fff8d8" stop-opacity="0.55"/><stop offset="1" stop-color="#fff8d8" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="warm"><stop offset="0" stop-color="#ffd98a" stop-opacity="0.85"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="treeglow"><stop offset="0.2" stop-color="#ffe9a0" stop-opacity="0.55"/><stop offset="1" stop-color="#ffc85a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="shadowe"><stop offset="0" stop-color="#1a1440" stop-opacity="0.35"/><stop offset="1" stop-color="#1a1440" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="needle" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3aa860"/><stop offset="1" stop-color="#257a44"/></linearGradient>'
)
BULB_COLS = ["#ff4a4a", "#ffd23c", "#4ad66a", "#4ab0ff", "#ff8a2a", "#ff6ad0"]


# ---------------------------------------------------------------- faces (custom expressions)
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
    elif kind == "bliss":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -26 Q -44 -18 -18 -14 M70 -26 Q 44 -18 18 -14" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-30 64 q30 24 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "evil":
        o.append(f'<path d="M-60 14 h44 v-18 h-44z M16 14 h44 v-18 h-44z" fill="{base}"/>'
                 f'<path d="M-80 -38 L -18 -2 M80 -38 L 18 -2" fill="none" stroke="{ink}" stroke-width="19" stroke-linecap="round"/>'
                 f'<path d="M-44 56 Q 0 62 44 56 Q 34 104 0 104 Q -34 104 -44 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-38 60 h76 v9 q-38 6 -76 0z" fill="#ffffff"/>')
    elif kind == "sulk":
        o.append(cover + f'<ellipse cx="-38" cy="22" rx="16" ry="14" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="22" rx="16" ry="14" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*6:.1f}" cy="{28+ly*4:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*6:.1f}" cy="{28+ly*4:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M-60 12 h44 v-14 h-44z M16 12 h44 v-14 h-44z" fill="{base}"/><path d="M-58 10 h40 M18 10 h40" stroke="{ink}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-70 -20 Q -44 -34 -18 -40 M70 -20 Q 44 -34 18 -40" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-24 84 q12 -14 24 -6 q12 -8 24 6" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "flat":   # deadpan: half-lidded, flat mouth
        o.append(cover + f'<ellipse cx="-38" cy="18" rx="18" ry="16" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="18" rx="18" ry="16" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*7:.1f}" cy="{22+ly*6:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*7:.1f}" cy="{22+ly*6:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M-60 14 h44 v-18 h-44z M16 14 h44 v-18 h-44z" fill="{base}"/><path d="M-58 12 h40 M18 12 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-72 -26 L -18 -20 M72 -26 L 18 -20" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-26 78 h52" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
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
    elif kind == "grit":
        o.append(eyes + cheeks + det_b + f'<rect x="-11" y="9" width="22" height="10" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/><path d="M-11 14 h22" stroke="{d}" stroke-width="2"/>')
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
    elif kind == "nervous":
        o.append(eyes + cheeks + f'<path d="M-12 14 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M26 -26 q8 13 0 18 q-8 -5 0 -18z" fill="#bfefff" stroke="#3a6a8a" stroke-width="2.5"/>')
    elif kind == "soft":
        o.append(eyes + cheeks + f'<path d="M-24 -16 l12 -6 M24 -16 l-12 -6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-7 16 q7 -5 14 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -3 q7 -8 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-10 10 q10 12 20 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 '<path d="M2 15 q4 8 8 2" fill="#ff7a8a" stroke="#2a1a10" stroke-width="2.5"/>')
    elif kind == "eyes":   # just eyes (buried)
        o.append(eyes)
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


def chunks(x, y, p, n=12, s=1.0, seed=3, spread=(190, 350), col="#ffffff"):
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
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" stroke="#9fb3d4" stroke-width="4" opacity="{1 - p*0.6:.2f}"/>')
    return "".join(o)


def needles(x, y, p, n=14, seed=1, s=1.0):
    """little green needle sticks bursting out."""
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = math.radians(rnd.uniform(0, 360))
        v = rnd.uniform(180, 420) * s
        tt = p * 0.7
        cx = x + v * math.cos(a) * tt
        cy = y + v * math.sin(a) * tt + 700 * tt * tt
        r0 = rnd.uniform(0, 360) + p * 600
        o.append(f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({r0:.0f})" opacity="{1-p:.2f}"><path d="M-11 0 h22" stroke="{OL}" stroke-width="8" stroke-linecap="round"/><path d="M-10 0 h20" stroke="#3aa860" stroke-width="4" stroke-linecap="round"/></g>')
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


def heart(x, y, s, op=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}"><path d="M0 14 C -30 -6 -22 -30 0 -16 C 22 -30 30 -6 0 14Z" '
            f'fill="#ff5a7a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/><ellipse cx="-9" cy="-14" rx="5" ry="3" fill="#fff" opacity="0.7"/></g>')


def snow_face(x, y, rot, k, s=GS):
    """big snow splat covering Grumpo's whole face."""
    if k <= 0:
        return ""
    spots = [(0, 20, 62), (-62, 0, 40), (62, 4, 42), (-40, 62, 42), (40, 66, 44), (0, 98, 34), (-30, -36, 34), (34, -34, 36),
             (-84, 44, 26), (86, 46, 26), (0, -56, 30)]
    n = int(math.ceil(len(spots) * k))
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    for (dx, dy, r) in spots[:n]:
        o.append(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#9fb3d4"/>')
    for (dx, dy, r) in spots[:n]:
        o.append(f'<circle cx="{dx}" cy="{dy}" r="{r-4}" fill="#ffffff"/>')
    if k >= 1:
        o.append('<ellipse cx="-24" cy="-10" rx="22" ry="9" fill="#e6eefc"/>')
    o.append('</g>')
    return "".join(o)


def snow_cap(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">'
            '<path d="M-60 0 Q -64 -40 -24 -44 Q -6 -66 20 -52 Q 56 -54 60 -20 Q 66 -4 60 0 Q 30 -8 0 -2 Q -30 -8 -60 0Z" fill="url(#snowg)" stroke="#9fb3d4" stroke-width="5" stroke-linejoin="round"/></g>')


# ---------------------------------------------------------------- tree geometry
def tree_frame(pose):
    """sample the trunk centreline: list of (x, y, theta) at every 10 px of height."""
    bx, by, ang, bend = pose["x"], pose["y"], pose["ang"], pose["bend"]
    pts = [(bx, by, ang)]
    x, y = bx, by
    n = int(HT / 10)
    for i in range(n):
        u = (i + 0.5) / n
        th = ang + bend * u * u
        r = math.radians(th)
        x += 10 * math.sin(r)
        y -= 10 * math.cos(r)
        pts.append((x, y, ang + bend * ((i + 1) / n) ** 2))
    return pts


def tpoint(fr, h):
    k = cl(h / 10, 0, len(fr) - 1.001)
    i = int(k)
    f = k - i
    a, b = fr[i], fr[i + 1]
    return lerp(a[0], b[0], f), lerp(a[1], b[1], f), lerp(a[2], b[2], f)


def branch_local_pts(w, h, s):
    P = [(0, -h), (0.38 * w, -0.56 * h), (0.27 * w, -0.53 * h), (0.72 * w, -0.24 * h), (0.58 * w, -0.21 * h),
         (w, 4), (0.8 * w, -5), (0.62 * w, 9), (0.4 * w, -3), (0.2 * w, 9), (-8, 3), (-8, -h + 12)]
    return [(s * x, y) for (x, y) in P]


def branch_svg(key, ox, oy, rot, snow=1.0, sc=1.0):
    (yb, w, h), s = tier_of(key)
    P = branch_local_pts(w, h, s)
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in P) + "Z"
    shade = [(-8, 3), (0.2 * w * s, 9), (0.4 * w * s, -3), (0.62 * w * s, 9), (0.8 * w * s, -5), (w * s, 4),
             (0.62 * w * s, -0.16 * h), (0.3 * w * s, -0.12 * h), (-8, -0.2 * h)]
    ds = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in shade) + "Z"
    o = [f'<g transform="translate({ox:.1f} {oy:.1f}) rotate({rot:.1f}) scale({sc:.3f})">',
         f'<path d="{d}" fill="url(#needle)" stroke="{OL}" stroke-width="5.5" stroke-linejoin="round"/>',
         f'<path d="{ds}" fill="#1f6a3a" opacity="0.75"/>']
    # needle texture dashes
    for (fx, fy) in ((0.25, -0.35), (0.45, -0.3), (0.6, -0.12), (0.15, -0.7), (0.35, -0.16)):
        x, y = fx * w * s, fy * h
        o.append(f'<path d="M{x:.1f} {y:.1f} l{8*s:.1f} -8" stroke="#5cc47a" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
    if snow > 0:
        sp = [(0, -h + 4), (0.36 * w * s, -0.55 * h + 2)], [(0.3 * w * s, -0.5 * h + 3), (0.7 * w * s, -0.23 * h + 2)], [(0.62 * w * s, -0.19 * h + 3), (0.95 * w * s, 2)]
        for (a, b) in sp:
            o.append(f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="#ffffff" stroke-width="{11*snow:.1f}" stroke-linecap="round" opacity="{min(1, snow*1.5):.2f}"/>')
    o.append('</g>')
    return "".join(o)


def branch_centroid_local(key):
    (yb, w, h), s = tier_of(key)
    return s * w * 0.34, -h * 0.33


def attached_pose(fr, key):
    """branch origin (x, y) and rotation when attached to the trunk sampled in fr."""
    (yb, w, h), s = tier_of(key)
    x, y, th = tpoint(fr, yb)
    return x, y, th


def centroid_from_origin(key, ox, oy, rot):
    cx, cy = branch_centroid_local(key)
    rx, ry = rotp(cx, cy, rot)
    return ox + rx, oy + ry


def origin_from_centroid(key, cx_, cy_, rot):
    cx, cy = branch_centroid_local(key)
    rx, ry = rotp(cx, cy, rot)
    return cx_ - rx, cy_ - ry


def cone_slot(key):
    (yb, w, h), s = tier_of(key)
    return CONE_X, G - 4 - (yb - 95) * 0.92, 0.0


def trunk_svg(fr, missing=()):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y, _ in fr)
    o = [f'<polyline points="{pts}" fill="none" stroke="{OL}" stroke-width="36" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<polyline points="{pts}" fill="none" stroke="#8a5a3a" stroke-width="25" stroke-linecap="round" stroke-linejoin="round"/>']
    pts2 = " ".join(f"{x - 5*math.cos(math.radians(th)):.1f},{y - 5*math.sin(math.radians(th)):.1f}" for x, y, th in fr[:-2])
    o.append(f'<polyline points="{pts2}" fill="none" stroke="#a8764e" stroke-width="7" stroke-linecap="round"/>')
    for key in missing:   # broken-off stubs
        (yb, w, h), s = tier_of(key)
        x, y, th = tpoint(fr, yb - 6)
        dx, dy = rotp(s * 26, -10, th)
        o.append(f'<path d="M{x:.1f} {y:.1f} L{x+dx:.1f} {y+dy:.1f}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M{x:.1f} {y:.1f} L{x+dx:.1f} {y+dy:.1f}" stroke="#7a4a2c" stroke-width="8" stroke-linecap="round"/>'
                 f'<circle cx="{x+dx:.1f}" cy="{y+dy:.1f}" r="4" fill="#e8c89a"/>')
    return "".join(o)


# ---------------------------------------------------------------- tree pose (the original tree)
def tree_pose(t):
    p = dict(x=TX, y=TB, ang=0.0, bend=0.0)
    if t < T_TUG0:
        p["ang"] = wob(t, T_GRAB, 0.45, 5, 34)
        p["bend"] = wob(t, T_GRAB + 0.03, 0.45, 8, 34)
        return p
    if t < T_TUG1:
        k = seg(t, T_TUG0, T_TUG1)
        a = 9 * math.sin(2 * math.pi * 2.0 * (t - T_TUG0)) * (0.5 + 0.5 * k)
        p["ang"], p["bend"] = a, -a * 0.6
        return p
    if t < T_NYANK:
        k = eout(seg(t, T_TUG1, T_NYANK))
        p["ang"], p["bend"] = lerp(0, 22, k), lerp(0, -14, k)
        return p
    if t < T_WHIP:
        k = ein(seg(t, T_NYANK, T_WHIP))
        p["ang"], p["bend"] = lerp(22, -34, k), lerp(-14, -70, k)
        return p
    if t < T_LIFT0:
        p["ang"] = damp(t, T_WHIP, -34, 2.4, 5.0)
        p["bend"] = damp(t, T_WHIP + 0.05, -70, 2.4, 4.5)
        if t > T_CROUCH:
            p["ang"] += wob(t, T_CROUCH, 0.2, 3, 50)
        return p
    if t < T_LIFT1:
        k = eback(seg(t, T_LIFT0, T_LIFT1), 1.2)
        p["x"], p["y"] = lerp(TX, HB[0], k), lerp(TB, HB[1], k)
        p["bend"] = -10 * math.sin(math.pi * seg(t, T_LIFT0, T_LIFT1))
        return p
    if t < T_SHK1:
        k = seg(t, T_SHK0, T_SHK1)
        A = 25 * min(1, k * 3)
        a = A * math.sin(2 * math.pi * 4.2 * (t - T_SHK0))
        p["x"], p["y"] = HB[0] - a * 0.6, HB[1] + abs(a) * 0.4
        p["ang"], p["bend"] = a, -a * 0.7
        return p
    if t < T_PLANT1:
        k = eio(seg(t, T_PLANT0, T_PLANT1))
        p["x"], p["y"] = lerp(HB[0], PB[0], k), lerp(HB[1], PB[1], k)
        return p
    p["x"], p["y"] = PB
    if t < T_NGRAB:
        p["ang"] = wob(t, T_PLANT1, 0.4, 4, 30)
        return p
    if t < T_BEND1:
        k = eout(seg(t, T_NGRAB, T_BEND1))
        p["ang"], p["bend"] = 14 * k, 118 * k + wob(t, T_NGRAB, 0.3, 8, 30)
        return p
    if t < T_YANK:
        p["ang"], p["bend"] = 14 + 2 * math.sin(t * 40), 118 + 3 * math.sin(t * 33)
        p["x"] += 4 * math.sin(t * 50)
        return p
    if t < T_VIC0:
        p["ang"] = damp(t, T_YANK, 14, 2.8, 4.2) - 6 * math.exp(-6 * (t - T_YANK))
        p["bend"] = damp(t, T_YANK, 118, 2.8, 4.2)
        return p
    if t < T_LOWER0:
        k = eback(seg(t, T_VIC0, T_VIC1), 1.4)
        p["y"] = lerp(PB[1], 1330, k)
        p["x"] = lerp(PB[0], 455, k)
        p["ang"] = damp(t, T_YANK, 14, 2.8, 4.2) * (1 - k) + 7 * math.sin(2 * math.pi * 5 * (t - T_WIG)) * (T_WIG <= t < T_WIG + 0.3)
        return p
    if t < T_LOWER1:
        k = eio(seg(t, T_LOWER0, T_LOWER1))
        p["x"], p["y"] = lerp(455, PB[0], k), lerp(1330, PB[1], k)
        return p
    if t < T_BEND_E0:
        return p
    k = eio(seg(t, T_BEND_E0, T_BEND_E1))
    p["bend"] = -BEND_END * k + (wob(t, T_BEND_E1, 0.5, -6, 24) if t >= T_BEND_E1 else 0)
    p["ang"] = 20 * k
    return p


BEND_END = 140.0


def detached(key, t):
    d = DET[key]
    return t >= d[0]


def missing_now(t):
    return [k for k in KEYS if detached(k, t)]


def branch_count(t):
    if t < T_BUILD0:
        return 10 - len(missing_now(t))
    return sum(1 for i in range(10) if t >= T_BUILD0 + STEP * (i + 1))


# ---------------------------------------------------------------- character states
def g_base():
    return dict(x=300.0, y=GY, ex="grumpy", face=None, look=(1, 0), rot=0.0, sx=1.0, sy=1.0,
                hl=None, hr=None, snow=0.0, red=0.0, hidden=False)


def trunk_hands(t, h1=48, h2=88, side=-1, off=14):
    fr = tree_frame(tree_pose(t))
    a = tpoint(fr, h1)
    b = tpoint(fr, h2)
    return (a[0] + side * off, a[1]), (b[0] + side * off, b[1])


def g_state(t):
    g = g_base()
    if t < T_GRAB:
        p = eout(seg(t, 0, T_GRAB))
        g["x"] = lerp(170, 300, p)
        g["rot"] = 14 * math.sin(math.pi * p)
        g["ex"] = "angry"
        a, b = trunk_hands(T_GRAB)
        g["hr"] = (lerp(g["x"] + 120, a[0], p), lerp(GY, a[1], p))
        g["hl"] = (lerp(g["x"] + 100, b[0], p), lerp(GY - 60, b[1], p))
        return g
    if t < T_LIFT0:
        x = 300.0
        tp = tree_pose(t)
        if T_TUG0 <= t < T_TUG1:
            x = 300 - tp["ang"] * 1.6
            g["face"] = "strain"
            g["rot"] = -6 - tp["ang"] * 0.4
        elif T_TUG1 <= t < T_NYANK:
            k = eout(seg(t, T_TUG1, T_NYANK))
            x = 300 + 40 * k
            g["rot"] = 12 * k
            g["ex"], g["look"] = "shock", (1, 0)
        elif T_NYANK <= t < T_WHIP:
            k = ein(seg(t, T_NYANK, T_WHIP))
            x = 340 - 80 * k
            g["rot"] = lerp(12, -16, k)
            g["face"] = "strain"
        elif t >= T_WHIP:
            x = 260 + 40 * eout(seg(t, T_WHIP + 0.6, T_CROUCH))
            g["sx"], g["sy"] = squash(t, T_SNOW, 0.3, 0.2)
            g["ex"], g["look"] = "angry", (1, 0)
            if t < T_SHAKEH1:
                g["snow"] = 1.0 if t < T_SHAKEH0 else 1 - seg(t, T_SHAKEH0, T_SHAKEH1)
                g["ex"] = "grumpy"
            if T_SHAKEH0 <= t < T_SHAKEH1:
                g["rot"] = 16 * math.sin((t - T_SHAKEH0) * 50)
            if t >= T_CROUCH:
                k = seg(t, T_CROUCH, T_LIFT0)
                g["sy"], g["sx"] = 1 - 0.12 * k, 1 + 0.06 * k
                g["y"] = GY + 0.12 * GR * k
                g["face"] = "strain"
        else:
            if T_GL0 <= t < T_GL1:
                g["face"] = "glare"
            g["sx"], g["sy"] = squash(t, T_GRAB, 0.22, 0.12)
        g["x"] = x
        if t < T_WHIP + 0.05 or t >= T_CROUCH:
            a, b = trunk_hands(t)
            g["hr"], g["hl"] = a, b
        else:
            g["hl"], g["hr"] = (g["x"] - 135, g["y"] + 30), (g["x"] + 135, g["y"] + 30)
            if T_SHAKEH0 <= t < T_SHAKEH1:
                g["hl"], g["hr"] = (g["x"] - 140, g["y"] - 10), (g["x"] + 140, g["y"] - 10)
        return g
    # tree held overhead (base at tree pose)
    g["x"] = 330.0
    if t < T_LIFT1:
        k = eout(seg(t, T_LIFT0, T_LIFT1))
        g["x"] = lerp(300, 330, k)
        g["y"] = GY - 30 * math.sin(math.pi * k)
        g["sx"], g["sy"] = 1 - 0.06 * math.sin(math.pi * k), 1 + 0.1 * math.sin(math.pi * k)
        g["face"] = "strain"
    elif t < T_SHK1:
        tp = tree_pose(t)
        g["x"] = 330 - tp["ang"] * 0.5
        g["rot"] = tp["ang"] * 0.35
        g["face"] = "evil"
        g["sx"], g["sy"] = 1 + 0.03 * math.sin(t * 52), 1 - 0.03 * math.sin(t * 52)
    elif t < T_NGRAB:
        g["sx"], g["sy"] = squash(t, T_PLANT1, 0.25, 0.12)
        if t < T_PLANT1 + 0.2:
            g["ex"], g["look"] = "smug", (1, 0)
        elif t < T_NPOP + 0.1:
            g["face"] = "bliss"
        elif t < T_NJUMP0:
            g["ex"], g["look"] = "suspicious", (1, 0)
        else:
            g["ex"], g["look"] = "shock", (1, -0.6)
    elif t < T_YANK:
        k = eout(seg(t, T_NGRAB, T_BEND1))
        g["x"] = 330 + 34 * k + 3 * math.sin(t * 45)
        g["rot"] = 10 * k
        g["face"] = "strain"
        if t > T_BEND1:
            k2 = seg(t, T_BEND1, T_YANK)
            g["rot"] = 10 - 24 * eio(k2)
            g["x"] = 364 - 30 * eio(k2)
    elif t < T_VIC0:
        k = eout(seg(t, T_YANK, T_YANK + 0.2))
        g["x"] = lerp(334, 330, k)
        g["rot"] = lerp(-14, 0, eback(seg(t, T_YANK, T_YANK + 0.4)))
        g["sx"], g["sy"] = squash(t, T_YANK, 0.3, 0.18)
        g["ex"], g["look"] = ("smug", (0.4, -1)) if t > T_YANK + 0.25 else ("angry", (1, 0))
    elif t < T_LOWER0:
        if t < T_SHOCK:
            g["face"] = "bliss"
            g["y"] = GY - 14 * abs(math.sin((t - T_VIC0) * 9))
        elif t < T_HEAD:
            g["ex"], g["look"] = "shock", (0.5, -1)
        else:
            g["face"], g["look"] = "sulk", (0, -1)
            g["sx"], g["sy"] = squash(t, T_HEAD, 0.25, 0.16)
    else:
        g["face"], g["look"] = "sulk", (1, 0)
        if T_BUILD0 + STEP * 9 <= t < T_BUILD1 + 0.3:     # head branch snatched
            g["face"] = None
            g["ex"], g["look"] = "shock", (1, -0.5)
        elif T_BUILD1 + 0.3 <= t < T_LIGHTS:
            g["face"], g["look"] = "sulk", (1, 0)
        elif T_LIGHTS <= t < T_BAUB:
            g["face"] = None
            g["ex"], g["look"] = "shock", (1, 0)
            g["y"] = GY - 30 * math.sin(math.pi * seg(t, T_LIGHTS, T_LIGHTS + 0.3))
            if t > T_LIGHTS + 0.55:
                g["face"], g["ex"], g["look"] = "sulk", "grumpy", (0.6, -1)
        elif T_BAUB <= t < T_BEND_E0:
            g["face"], g["look"] = "flat", (1, -0.6)
        elif t >= T_BEND_E0:
            fr = tree_frame(tree_pose(t))
            tx_, ty_, _ = fr[-1]
            g["face"] = "flat"
            g["look"] = (cl((tx_ - 330) / 120, -1, 1), cl((ty_ - 1300) / 160, -1, 1))
            g["sx"], g["sy"] = squash(t, T_BEND_E1, 0.28, 0.14)
    # hands on trunk (held)
    if t < T_VIC0 or t >= T_LOWER0:
        a, b = trunk_hands(t, 30 if t < T_PLANT0 else 40, 74 if t < T_PLANT0 else 86)
        g["hr"], g["hl"] = a, b
    else:
        a, b = trunk_hands(t, 24, 70)
        g["hr"], g["hl"] = a, b
    return g


def n_base():
    return dict(x=780.0, y=NY, ex="happy", face=None, look=(-1, 0), rot=0.0, sx=1.0, sy=1.0,
                hands=None, hidden=False, cap=0.0, blur=None, buried=False)


def branch_tip(t, key):
    fr = tree_frame(tree_pose(t))
    ox, oy, th = attached_pose(fr, key)
    (yb, w, h), s = tier_of(key)
    dx, dy = rotp(s * (w - 10), 0, th)
    return ox + dx, oy + dy


def tree_top(t):
    fr = tree_frame(tree_pose(t))
    x, y, th = fr[-1]
    return x, y, th


def n_hang_pos(t):
    """Nibbo hanging below the tip of branch 0R."""
    hx, hy = branch_tip(t, "0R")
    ang = tree_pose(t)["ang"]
    sw = -ang * 0.9
    cx = hx + math.sin(math.radians(sw)) * 115
    cy = hy + math.cos(math.radians(sw)) * 115
    return hx, hy, cx, cy, sw


def n_top_pos(t):
    """Nibbo holding the tree top (bend phase)."""
    x, y, th = tree_top(t)
    cx, cy = x + 6, y + 112
    if cy > NY:
        cy = NY
    return x, y, cx, cy


def build_seg(t):
    """which branch Nibbo is working on: (index, phase 0..1) or None."""
    if not (T_BUILD0 <= t < T_BUILD1):
        return None
    i = int((t - T_BUILD0) / STEP)
    return i, (t - T_BUILD0 - i * STEP) / STEP


def rest_pos(key, t):
    """resting centroid of a detached branch (x, y, rot)."""
    if key == "4R":
        g = g_state(min(t, T_BUILD0 + STEP * 9))
        return g["x"] + 6, g["y"] - GR * g["sy"] - 22, -8 + g["rot"]
    return DET[key][1]


def n_state(t):
    n = n_base()
    if t < T_GRAB:
        p = eout(seg(t, 0, T_GRAB))
        n["x"] = lerp(910, 780, p)
        n["rot"] = -14 * math.sin(math.pi * p)
        n["face"] = "frown"
        a, _ = trunk_hands(T_GRAB, 56, 56, side=1, off=14)
        n["hands"] = [(lerp(n["x"] - 100, a[0], p), lerp(NY, a[1], p))]
        return n
    if t < T_LIFT0:
        tp = tree_pose(t)
        x = 780.0
        n["face"] = "frown"
        if T_TUG0 <= t < T_TUG1:
            x = 780 - tp["ang"] * 1.6
            n["face"] = "grit"
            n["rot"] = 6 - tp["ang"] * 0.4
        elif T_TUG1 <= t < T_NYANK:
            k = eout(seg(t, T_TUG1, T_NYANK))
            x = 780 + 30 * k
            n["rot"] = 16 * k
            n["face"] = "grit"
        elif T_NYANK <= t < T_WHIP:
            k = ein(seg(t, T_NYANK, T_WHIP))
            x = 810 - 120 * k
            n["rot"] = lerp(16, -18, k)
            n["face"] = "gasp"
        elif t >= T_WHIP:
            k = eout(seg(t, T_WHIP, T_WHIP + 0.3))
            x = lerp(690, 720, k)
            n["rot"] = lerp(-18, 0, k)
            n["face"], n["look"] = "gasp", (-1, -0.5)
            if T_NLAUGH0 <= t < T_NLAUGH1:
                n["face"] = "laugh"
                n["y"] = NY - 16 * abs(math.sin((t - T_NLAUGH0) * 14))
                n["rot"] = 8 * math.sin((t - T_NLAUGH0) * 14)
            elif t >= T_NLAUGH1:
                n["face"], n["look"] = "gasp", (-1, 0)
        n["x"] = x
        if t < T_WHIP + 0.1 or t >= T_NLAUGH1:
            a, _ = trunk_hands(t, 56, 56, side=1, off=14)
            n["hands"] = [a, (a[0] + 6, a[1] + 34)]
        else:
            n["hands"] = [(n["x"] - 95, n["y"] + 40), (n["x"] + 95, n["y"] + 40)]
        return n
    if t < T_LIFT1:
        hx, hy, cx, cy, sw = n_hang_pos(t)
        k = eout(seg(t, T_LIFT0, T_LIFT1))
        n["x"], n["y"] = lerp(720, cx, k), lerp(NY, cy, k)
        n["face"] = "gasp"
        n["hands"] = [(hx - 8, hy), (hx + 8, hy)]
        return n
    if t < T_NSNAP:
        hx, hy, cx, cy, sw = n_hang_pos(t)
        n["x"], n["y"], n["rot"] = cx, cy, sw
        n["face"], n["look"] = "nervous", (-1, -0.4)
        n["hands"] = [(hx - 10, hy), (hx + 10, hy)]
        return n
    if t < T_NBANK:
        p = seg(t, T_NSNAP, T_NBANK)
        hx, hy, cx, cy, sw = n_hang_pos(T_NSNAP)
        n["x"], n["y"] = arc(eio(p), (cx, cy), (930, 1456), 210)
        n["rot"] = sw + 540 * p
        n["face"] = "squish"
        return n
    if t < T_NPOP:
        n["x"], n["y"] = 930, 1456
        n["buried"] = True
        n["face"], n["look"] = "eyes", (-1, 0)
        return n
    if t < T_NRUN0:
        p = seg(t, T_NPOP, T_NPOP + 0.32)
        n["x"], n["y"] = arc(eout(p), (930, 1456), (830, NY), 120)
        n["sx"], n["sy"] = squash(t, T_NPOP + 0.32, 0.25, 0.18)
        n["cap"] = 1.0
        n["face"], n["look"] = ("squish", (0, 0)) if t < T_NPOP + 0.35 else ("frown", (-1, -0.6))
        if t > T_NPOP + 0.36:
            n["rot"] = 10 * math.sin((t - T_NPOP) * 40) * (t < T_NPOP + 0.6)
            n["cap"] = 0 if t > T_NPOP + 0.42 else 1
        return n
    if t < T_NJUMP0:
        p = seg(t, T_NRUN0, T_NJUMP0)
        n["x"] = lerp(830, 720, eio(p))
        n["y"] = NY - 20 * abs(math.sin(p * math.pi * 3))
        n["rot"] = -10
        n["face"], n["look"] = "frown", (-1, -1)
        return n
    if t < T_NGRAB:
        p = seg(t, T_NJUMP0, T_NGRAB)
        hx, hy, cx, cy = n_top_pos(T_NGRAB)
        n["x"], n["y"] = arc(eout(p), (720, NY), (cx, cy), 240)
        n["rot"] = -20 * math.sin(math.pi * p)
        n["face"] = "excited"
        n["hands"] = [(n["x"] - 30, n["y"] - 110), (n["x"] + 20, n["y"] - 110)]
        return n
    if t < T_YANK:
        hx, hy, cx, cy = n_top_pos(t)
        n["x"], n["y"] = cx, cy
        n["face"], n["look"] = ("grit", (0, -1)) if t < T_BEND1 else ("excited", (-1, 0))
        n["hands"] = [(hx - 10, hy), (hx + 10, hy)]
        n["rot"] = 6 * math.sin(t * 20) * (t < T_BEND1)
        return n
    if t < T_NFALL0:
        hx, hy, cx, cy = n_top_pos(T_YANK)
        k = t - T_YANK
        n["x"] = cx - 300 * k
        n["y"] = cy - 3600 * k + 900 * k * k
        n["rot"] = -720 * k
        n["face"] = "gasp"
        n["hidden"] = n["y"] < 200
        return n
    if t < T_NPILE:
        p = seg(t, T_NFALL0, T_NPILE)
        n["x"] = lerp(820, 790, p)
        n["y"] = lerp(500, 1440, ein(p))
        n["rot"] = 300 * p
        n["face"] = "squish"
        return n
    if t < T_BUILD0:
        n["hidden"] = True
        return n
    bs = build_seg(t)
    if bs is not None:
        i, ph = bs
        key = ORDER[i]
        rx, ry, _ = rest_pos(key, T_BUILD0 + STEP * i)
        sx_, sy_, _ = cone_slot(key)
        prev = (CONE_X + 40, NY - 30) if i == 0 else (cone_slot(ORDER[i - 1])[0] + 60, min(NY, cone_slot(ORDER[i - 1])[1] - 20))
        if ph < 0.45:
            q = eio(ph / 0.45)
            n["x"], n["y"] = lerp(prev[0], rx + 30, q), lerp(prev[1], min(NY, ry), q)
            vx = rx + 30 - prev[0]
        else:
            q = eio((ph - 0.45) / 0.55)
            n["x"], n["y"] = lerp(rx + 30, sx_ + 60, q), lerp(min(NY, ry), min(NY, sy_ - 20), q)
            vx = sx_ + 60 - rx - 30
        n["blur"] = math.copysign(1, vx) if abs(vx) > 1 else 1
        n["face"] = "excited"
        n["sx"], n["sy"] = 1.35, 0.8
        return n
    if t < T_COIL:
        p = seg(t, T_BUILD1, T_BUILD1 + 0.25)
        lx_ = cone_slot("4R")[0] + 60
        n["x"], n["y"] = arc(eout(p), (lx_, cone_slot("4R")[1] - 20), (922, NY), 100)
        n["sx"], n["sy"] = squash(t, T_BUILD1 + 0.25, 0.25, 0.2)
        n["face"], n["look"] = "happy", (-1, -0.4)
        if t > T_BUILD1 + 0.3:
            n["face"] = "excited"
            n["y"] = NY - 10 * abs(math.sin((t - T_BUILD1) * 10))
        return n
    if t < T_LIGHTS + 0.9:
        n["x"] = 922
        n["face"], n["look"] = "excited", (1, -0.6)
        if t < T_THROW0:
            k = seg(t, T_COIL - 0.1, T_THROW0)
            n["hands"] = [(lerp(1000, HOOK[0] - 10, k), lerp(1360, HOOK[1] + 20, k))]
        elif t < T_THROW1:
            k = seg(t, T_THROW0, T_THROW0 + 0.15)
            n["rot"] = -18 * math.sin(math.pi * k)
            n["look"] = (-1, -0.6)
            n["hands"] = [(lerp(HOOK[0] - 10, 870, eout(k)), lerp(HOOK[1] + 20, 1240, eout(k)))] if k < 1 else None
        else:
            n["look"] = (-1, -0.4)
            if t >= T_LIGHTS:
                n["face"] = "laugh" if t < T_LIGHTS + 0.5 else "happy"
                n["y"] = NY - 34 * abs(math.sin((t - T_LIGHTS) * 7))
        return n
    if t < T_HOP0:
        n["x"] = 922
        n["face"], n["look"] = "soft", (-1, 0)
        if t > T_BAUB - 0.15:
            k = seg(t, T_BAUB - 0.15, T_BAUB)
            n["hands"] = [(lerp(1000, BAUB0[0] - 6, k), lerp(1380, BAUB0[1] - 30, k))]
        return n
    if t < T_HOP1:
        p = seg(t, T_HOP0, T_HOP1)
        n["x"], n["y"] = arc(eio(p), (922, NY), (610, NY), 130)
        n["face"], n["look"] = "happy", (-1, -0.3)
        n["hands"] = [(n["x"] - 60, n["y"] - 60)]
        return n
    if t < T_UP1:
        p = seg(t, T_HOP1, T_UP1)
        tx_, ty_, _ = tree_top(t)
        n["x"], n["y"] = arc(eout(p), (610, NY), (tx_ + 70, ty_ + 70), 90)
        n["face"], n["look"] = "happy", (-1, -1)
        n["hands"] = [(lerp(n["x"] - 60, tx_ + 6, p), lerp(n["y"] - 60, ty_ + 4, p))]
        return n
    if t < T_DOWN1:
        p = seg(t, T_UP1, T_DOWN1)
        tx_, ty_, _ = tree_top(T_UP1)
        n["x"], n["y"] = lerp(tx_ + 70, 600, p), lerp(ty_ + 70, NY, ein(p))
        n["face"], n["look"] = "happy", (-1, -0.5)
        n["sx"], n["sy"] = 1, 1
        return n
    n["x"] = 600
    n["sx"], n["sy"] = squash(t, T_DOWN1, 0.25, 0.2)
    n["face"], n["look"] = "soft", (-1, -1)
    if t >= T_BEND_E1 - 0.1:
        n["face"], n["look"] = "gasp", (-1, -0.4)
    if t >= T_GIG0:
        n["face"] = "laugh"
        n["y"] = NY - 12 * abs(math.sin((t - T_GIG0) * 13))
        n["rot"] = 6 * math.sin((t - T_GIG0) * 13)
    if t >= T_WINK:
        n["face"], n["look"] = "wink", (0, 0)
        n["y"] = NY
        n["rot"] = -8 * eback(seg(t, T_WINK, T_WINK + 0.3))
    return n


# ---------------------------------------------------------------- drawing characters
def draw_grumpo(ctx, g, t):
    if g.get("hidden"):
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    o = [f'<ellipse cx="{x:.1f}" cy="{G+6:.1f}" rx="{GR*0.95:.1f}" ry="{GR*0.18:.1f}" fill="url(#shadowe)"/>']
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g.get("red", 0.0), "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    o.append(snow_face(x, y, rot, g.get("snow", 0)))
    return "".join(o)


def g_arms(g):
    o = []
    gx, gy_ = g["x"], g["y"]
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        sd = 1 if hp[0] > gx else -1
        if hp[1] < gy_ - 60:
            o.append(arm(gx + sd * GR * 0.72, gy_ - 46, hp[0], hp[1], INK, 12, -10))
        else:
            o.append(arm(gx + sd * GR * 0.86, gy_ + 30, hp[0], hp[1], INK, 12, 14))
    for hp in (g["hl"], g["hr"]):
        if hp is not None:
            o.append(hand(hp[0], hp[1], GFILL, 16))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if n.get("hidden"):
        return ""
    x, y, rot = n["x"], n["y"], n["rot"]
    o = []
    if n.get("blur"):
        d = n["blur"]
        for k in range(4, 0, -1):
            o.append(f'<circle cx="{x - d*k*46:.1f}" cy="{y:.1f}" r="{NR*(1-k*0.08):.1f}" fill="#ffd23c" opacity="{0.16*(5-k)/4:.2f}"/>')
        o.append(speed_lines(x - d * 90, y, 0 if d > 0 else 180, 0.9))
    if not n.get("buried") and y > NY - 60:
        o.append(f'<ellipse cx="{x:.1f}" cy="{G+6:.1f}" rx="{NR*0.9:.1f}" ry="{NR*0.17:.1f}" fill="url(#shadowe)"/>')
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex or "none", rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n.get("cap", 0) > 0:
        o.append(snow_cap(x, y - NR + 18, 1.0))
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


# ---------------------------------------------------------------- scenery
def stars_bg(t):
    rnd = random.Random(21)
    o = []
    for k in range(60):
        x = rnd.uniform(-300, 1400)
        y = rnd.uniform(300, 1150)
        r = rnd.uniform(1.5, 4)
        tw = 0.55 + 0.45 * math.sin(t * rnd.uniform(1.5, 4) + k)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#ffffff" opacity="{tw:.2f}"/>')
    return "".join(o)


def moon():
    x, y = 880, 900
    return (f'<circle cx="{x}" cy="{y}" r="150" fill="url(#moonglow)"/>'
            f'<circle cx="{x}" cy="{y}" r="58" fill="#fff6d6"/><circle cx="{x+26}" cy="{y-14}" r="50" fill="#24336f"/>')


def pine_sil(x, y, s, col):
    return (f'<path d="M{x:.0f} {y-120*s:.0f} L{x+34*s:.0f} {y-60*s:.0f} L{x+20*s:.0f} {y-60*s:.0f} L{x+48*s:.0f} {y:.0f} L{x-48*s:.0f} {y:.0f} '
            f'L{x-20*s:.0f} {y-60*s:.0f} L{x-34*s:.0f} {y-60*s:.0f}Z" fill="{col}"/>'
            f'<path d="M{x:.0f} {y-120*s:.0f} L{x+14*s:.0f} {y-94*s:.0f} L{x-14*s:.0f} {y-94*s:.0f}Z" fill="#e8f0ff" opacity="0.8"/>')


def house(x, y, s, t, k):
    w, h = 90 * s, 70 * s
    fl = 0.75 + 0.25 * math.sin(t * 3 + k)
    return (f'<rect x="{x-w/2:.0f}" y="{y-h:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#4a5a92"/>'
            f'<path d="M{x-w/2-10*s:.0f} {y-h:.0f} L{x:.0f} {y-h-48*s:.0f} L{x+w/2+10*s:.0f} {y-h:.0f}Z" fill="#e8f0ff"/>'
            f'<circle cx="{x-18*s:.0f}" cy="{y-h*0.5:.0f}" r="{34*s:.0f}" fill="url(#warm)" opacity="{fl:.2f}"/>'
            f'<rect x="{x-28*s:.0f}" y="{y-h*0.66:.0f}" width="{20*s:.0f}" height="{20*s:.0f}" fill="#ffd27a"/>'
            f'<rect x="{x+8*s:.0f}" y="{y-h*0.66:.0f}" width="{20*s:.0f}" height="{20*s:.0f}" fill="#ffd27a"/>')


def light_string(x0, x1, y0, sag, t, on=True, n=19, phase=0.0):
    o = []
    pts = []
    for i in range(41):
        u = i / 40
        pts.append((lerp(x0, x1, u), y0 + sag * 4 * u * (1 - u)))
    o.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{OL}" stroke-width="5"/>')
    for i in range(1, n):
        u = i / n
        x, y = lerp(x0, x1, u), y0 + sag * 4 * u * (1 - u)
        col = BULB_COLS[i % len(BULB_COLS)]
        b = 0.65 + 0.35 * math.sin(t * 4 + i * 1.7 + phase) if on else 0
        o.append(bulb(x, y, col, b))
    return "".join(o)


def bulb(x, y, col, glow, rot=0):
    o = []
    if glow > 0:
        o.append(f'<circle cx="{x:.1f}" cy="{y+16:.1f}" r="{26+10*glow:.1f}" fill="{col}" opacity="{0.28*glow:.2f}"/>')
    fill = col if glow > 0 else mix_hex(col, "#55607a", 0.6)
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><rect x="-5" y="-2" width="10" height="9" rx="2" fill="#3a4a3a" stroke="{OL}" stroke-width="3"/>'
             f'<ellipse cx="0" cy="17" rx="9" ry="13" fill="{fill}" stroke="{OL}" stroke-width="3.5"/>'
             f'<ellipse cx="-3" cy="13" rx="3" ry="5" fill="#fff" opacity="{0.4 + 0.5*glow:.2f}"/></g>')
    return "".join(o)


def post(x, top):
    return (f'<rect x="{x-14}" y="{top}" width="28" height="{G-top+6}" rx="6" fill="#7a5236" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-8}" y="{top+10}" width="7" height="{G-top-14}" fill="#9a6c48"/>'
            f'<path d="M{x-24} {top+4} Q {x-26} {top-24} {x} {top-24} Q {x+26} {top-24} {x+24} {top+4}Z" fill="url(#snowg)" stroke="#9fb3d4" stroke-width="4"/>')


def empty_stand(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})"><ellipse cx="0" cy="2" rx="80" ry="12" fill="#c89a5a" opacity="0.55"/>'
            f'<path d="M-46 0 L-36 -34 L36 -34 L46 0Z" fill="#d23a3a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-40 -18 h80" stroke="#9a1e1e" stroke-width="5"/><ellipse cx="0" cy="-34" rx="36" ry="7" fill="#5a1414" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M-44 0 l-26 6 M44 0 l26 6" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M-44 0 l-26 6 M44 0 l26 6" stroke="#2f8a4a" stroke-width="6" stroke-linecap="round"/></g>')


def tree_icon(x, y, s, sold):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
         f'<path d="M0 -30 L18 -2 L10 -2 L22 20 L-22 20 L-10 -2 L-18 -2Z" fill="#2f9a55" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
         f'<rect x="-4" y="20" width="8" height="8" fill="#8a5a3a" stroke="{OL}" stroke-width="3"/>']
    if sold:
        o.append(f'<path d="M-22 -24 L22 24 M22 -24 L-22 24" stroke="#e8302a" stroke-width="8" stroke-linecap="round"/>')
    else:
        o.append('<circle cx="0" cy="-34" r="6" fill="#ffd23c" stroke="#221c2e" stroke-width="3"/>')
    o.append('</g>')
    return "".join(o)


def sold_board(t):
    x0, y0 = 150, 1118
    o = [f'<rect x="{x0+20}" y="{y0+100}" width="14" height="{G-y0-96}" fill="#7a5236" stroke="{OL}" stroke-width="5"/>',
         f'<rect x="{x0+166}" y="{y0+100}" width="14" height="{G-y0-96}" fill="#7a5236" stroke="{OL}" stroke-width="5"/>',
         f'<rect x="{x0}" y="{y0}" width="200" height="112" rx="10" fill="#c98e54" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x0+8}" y="{y0+8}" width="184" height="96" rx="6" fill="#e0a868"/>',
         f'<path d="M{x0-6} {y0+4} Q {x0+100} {y0-34} {x0+206} {y0+4} Q {x0+100} {y0-10} {x0-6} {y0+4}Z" fill="url(#snowg)" stroke="#9fb3d4" stroke-width="4"/>']
    for i in range(6):
        cx = x0 + 34 + (i % 3) * 66
        cy = y0 + 34 + (i // 3) * 48
        sold = i < 5 or t >= T_LIFT0   # last icon gets crossed when the tree leaves the stand
        if i == 5 and t < T_LIFT0:
            sold = False
        o.append(tree_icon(cx, cy, 0.62, sold))
    return "".join(o)


def fence():
    o = []
    for x in range(-260, 1360, 46):
        o.append(f'<path d="M{x} {G} V{1388} L{x+17} {1370} L{x+34} {1388} V{G}Z" fill="#b98652" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<path d="M{x+4} {1384} L{x+17} {1372} L{x+30} {1384} L{x+30} {1392} L{x+4} {1392}Z" fill="#f4f8ff"/>')
    o.append(f'<rect x="-280" y="1410" width="1660" height="18" fill="#9a6c40" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="-280" y="1456" width="1660" height="18" fill="#9a6c40" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def backdrop(t):
    o = [f'<rect x="-800" y="-400" width="2700" height="2400" fill="url(#nsky)"/>', stars_bg(t), moon()]
    # far hills
    o.append(f'<path d="M-500 1240 Q -200 1120 120 1200 Q 420 1110 700 1190 Q 1000 1100 1300 1180 Q 1500 1150 1700 1200 V1500 H-500Z" fill="url(#hillfar)"/>')
    for k, x in enumerate(range(-300, 1500, 110)):
        yy = 1215 + 18 * math.sin(k * 1.3)
        o.append(pine_sil(x + 20 * math.sin(k * 2.1), yy, 0.55 + 0.1 * (k % 3), "#3a4f86"))
    o.append(f'<path d="M-500 1320 Q -100 1250 300 1300 Q 700 1240 1100 1300 Q 1400 1260 1700 1300 V1500 H-500Z" fill="url(#hillmid)"/>')
    for k, (x, y, s) in enumerate([(30, 1310, 0.8), (430, 1296, 0.7), (650, 1290, 0.85), (1120, 1300, 0.75)]):
        o.append(house(x, y, s, t, k))
    o.append(fence())
    o.append(sold_board(t))
    o.append(empty_stand(690, 1376, 0.55))
    o.append(empty_stand(1010, 1384, 0.6))
    o.append(post(40, 1010) + post(POST_R, 1010))
    o.append(light_string(40, POST_R, 1016, 90, t))
    return "".join(o)


def ground(t):
    o = [f'<rect x="-800" y="{G}" width="2700" height="900" fill="url(#frozen)"/>',
         f'<path d="M-800 {G-8} Q 0 {G-18} 540 {G-10} Q 1100 {G-2} 1900 {G-12} V{G+130} H-800Z" fill="url(#snowbody)" stroke="{OL}" stroke-width="5"/>',
         f'<path d="M-800 {G+130} H1900" stroke="#8aa0cc" stroke-width="6"/>']
    rnd = random.Random(8)
    for k in range(30):
        x = rnd.uniform(-300, 1400)
        y = rnd.uniform(G + 170, G + 560)
        rx = rnd.uniform(10, 26)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{rx*0.6:.0f}" fill="#5a4436" stroke="{OL}" stroke-width="3" opacity="0.8"/>')
    for k in range(14):
        x = rnd.uniform(-300, 1400)
        o.append(f'<ellipse cx="{x:.0f}" cy="{G+40+rnd.uniform(0,60):.0f}" rx="{rnd.uniform(20,50):.0f}" ry="6" fill="#ffffff" opacity="0.6"/>')
    # roots / frost lines
    o.append(f'<path d="M120 {G+200} q30 60 -10 120 q-20 40 20 80 M960 {G+220} q-30 50 10 100" fill="none" stroke="#3a2a22" stroke-width="6" stroke-linecap="round"/>')
    return "".join(o)


def snowbank(front=False):
    x, y = 930, G + 2
    if not front:
        return (f'<path d="M790 {y} Q 800 {y-70} 870 {y-96} Q 930 {y-120} 1000 {y-92} Q 1060 {y-60} 1070 {y}Z" fill="url(#snowg)" stroke="#8ea4cf" stroke-width="5"/>'
                f'<ellipse cx="900" cy="{y-92}" rx="40" ry="10" fill="#ffffff"/>')
    return (f'<path d="M804 {y} Q 820 {y-30} 862 {y-36} Q 896 {y-50} 928 {y-40} Q 966 {y-52} 1000 {y-36} Q 1042 {y-30} 1058 {y}Z" fill="url(#snowg)" stroke="#8ea4cf" stroke-width="5"/>'
            f'<circle cx="875" cy="{y-30}" r="9" fill="#ffffff"/><circle cx="980" cy="{y-34}" r="7" fill="#ffffff"/>')


def stand(t):
    return empty_stand(TX, G + 2, 1.0)


def coil_svg(x, y, s=1.0, t=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">']
    for k in range(3):
        o.append(f'<ellipse cx="{(k-1)*6}" cy="{30+k*4}" rx="34" ry="44" fill="none" stroke="{OL}" stroke-width="5"/>')
    for k in range(7):
        a = math.radians(k * 51 + 20)
        o.append(bulb(34 * math.cos(a), 34 + 40 * math.sin(a) - 12, BULB_COLS[k % 6], 0, rot=k * 40))
    o.append('</g>')
    return "".join(o)


def bauble(x, y, s=1.0, string=True):
    o = []
    if string:
        o.append(f'<path d="M{x:.1f} {y-34*s:.1f} v{-22*s:.1f}" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<rect x="{x-7*s:.1f}" y="{y-36*s:.1f}" width="{14*s:.1f}" height="{10*s:.1f}" rx="2" fill="#e8c24a" stroke="{OL}" stroke-width="3"/>'
             f'<circle cx="{x:.1f}" cy="{y-6*s:.1f}" r="{26*s:.1f}" fill="#e8302a" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{x-24*s:.1f} {y-4*s:.1f} q{24*s:.1f} 10 {48*s:.1f} 0" stroke="#ffd23c" stroke-width="{5*s:.1f}" fill="none"/>'
             f'<ellipse cx="{x-9*s:.1f}" cy="{y-16*s:.1f}" rx="{7*s:.1f}" ry="{4.5*s:.1f}" fill="#fff" opacity="0.7"/>')
    return "".join(o)


def garland(t, k_on):
    """lights draped on the rebuilt cone tree."""
    if t < T_THROW1:
        return ""
    unf = eout(seg(t, T_THROW1, T_THROW1 + 0.22))
    o = []
    swags = [(70, 0.95), (170, 0.95), (265, 0.92)]
    idx = 0
    for j, (hy, wk) in enumerate(swags):
        yb = G - 4 - hy
        hw = (160 - hy * 0.33) * wk
        x0, x1 = CONE_X - hw, CONE_X + hw
        y0, y1 = (yb - 26, yb + 18) if j % 2 == 0 else (yb + 18, yb - 26)
        pts = []
        for i in range(21):
            u = i / 20
            if u > unf:
                break
            pts.append((lerp(x0, x1, u), lerp(y0, y1, u) + 22 * math.sin(math.pi * u)))
        if len(pts) > 1:
            o.append('<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{OL}" stroke-width="5"/>')
        for i in range(1, 7):
            u = i / 7
            if u > unf:
                continue
            x = lerp(x0, x1, u)
            y = lerp(y0, y1, u) + 22 * math.sin(math.pi * u)
            g = k_on * (0.7 + 0.3 * math.sin(t * 5 + idx * 1.9))
            o.append(bulb(x, y - 6, BULB_COLS[idx % 6], g))
            idx += 1
    return "".join(o)


def cone_star(t, k_on):
    if t < T_THROW1:
        return ""
    x, y = CONE_X, G - 4 - (365 - 95) * 0.92 - 95 - 6
    sc = eback(seg(t, T_THROW1 + 0.1, T_THROW1 + 0.35))
    if sc <= 0:
        return ""
    pts = []
    for k in range(10):
        a = math.radians(k * 36 - 90)
        rr = 36 if k % 2 == 0 else 15
        pts.append(f"{rr*math.cos(a):.1f},{rr*math.sin(a):.1f}")
    o = []
    if k_on > 0:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{70+8*math.sin(t*6):.1f}" fill="#fff2a0" opacity="{0.45*k_on:.2f}"/>')
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f}) rotate({8*math.sin(t*3):.1f})"><polygon points="{" ".join(pts)}" fill="#ffd23c" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             '<polygon points="0,-24 6,-8 -2,-6" fill="#fff6c0"/></g>')
    return "".join(o)


# ---------------------------------------------------------------- branch positions over time
def branch_world(key, t, fr_now):
    """returns (state, origin x, origin y, rot) ; state in attached / flying / rest / carry / slot / head."""
    td, rest, dur, hgt = DET[key]
    if t < td:
        ox, oy, th = attached_pose(fr_now, key)
        return "attached", ox, oy, th
    # leaving the tree
    fr0 = tree_frame(tree_pose(td))
    ox0, oy0, th0 = attached_pose(fr0, key)
    c0 = centroid_from_origin(key, ox0, oy0, th0)
    bi = ORDER.index(key)
    tb0 = T_BUILD0 + STEP * bi
    tpick = tb0 + STEP * 0.45
    tslot = tb0 + STEP
    if t < td + dur:
        p = seg(t, td, td + dur)
        if key == "4R":
            hx, hy, hr = rest_pos(key, td + dur)
            cx, cy = arc(eio(p), c0, (hx, hy), hgt)
            rot = lerp(th0, hr, eio(p))
        elif key == "0R":
            cx, cy = arc(eio(p), c0, rest[:2], hgt)
            rot = lerp(th0, rest[2] + 540, p)
        else:
            cx, cy = arc(p, c0, rest[:2], hgt)
            cy = c0[1] + (rest[1] - c0[1]) * p - hgt * 4 * p * (1 - p)
            spin = 360 if key[0] in "01" else -360
            rot = lerp(th0, rest[2] + spin, eout(p))
        ox, oy = origin_from_centroid(key, cx, cy, rot)
        return "flying", ox, oy, rot
    if t < tpick:
        rx, ry, rr = rest_pos(key, t)
        bounce = 0
        if key != "4R" and t < td + dur + 0.25:
            bounce = 14 * math.sin(math.pi * seg(t, td + dur, td + dur + 0.25))
        if key not in ("0R", "3R", "4R") and T_NPILE <= t < T_NPILE + 0.4 and abs(rx - 790) < 140:
            q = seg(t, T_NPILE, T_NPILE + 0.4)
            bounce += 60 * math.sin(math.pi * q)
        if T_NPILE + 0.4 <= t < T_BUILD0 and abs(rx - 790) < 140:
            bounce += 5 * abs(math.sin(t * 30 + rx))
        ox, oy = origin_from_centroid(key, rx, ry - bounce, rr)
        return ("head" if key == "4R" else "rest"), ox, oy, rr
    if t < tslot:
        p = eio(seg(t, tpick, tslot))
        rx, ry, rr = rest_pos(key, tpick)
        sx_, sy_, sr = cone_slot(key)
        cs = centroid_from_origin(key, sx_, sy_, sr)
        cx, cy = lerp(rx, cs[0], p), lerp(ry, cs[1], p) - 120 * math.sin(math.pi * p)
        rot = lerp(rr, 0, p)
        ox, oy = origin_from_centroid(key, cx, cy, rot)
        return "carry", ox, oy, rot
    sx_, sy_, sr = cone_slot(key)
    pop = 1 + 0.12 * math.sin(math.pi * seg(t, tslot, tslot + 0.18))
    return "slot", sx_, sy_ + 0 * pop, sr


# ---------------------------------------------------------------- camera
CK = [(0.0, (560, 1300, 1.46)), (1.1, (556, 1300, 1.50)), (2.3, (540, 1296, 1.44)), (2.9, (510, 1300, 1.50)),
      (3.6, (520, 1296, 1.46)), (4.1, (570, 1240, 1.36)), (5.0, (600, 1244, 1.34)), (5.6, (640, 1262, 1.30)),
      (6.4, (630, 1262, 1.30)), (7.0, (590, 1226, 1.32)), (7.9, (560, 1252, 1.36)), (8.4, (540, 1236, 1.32)),
      (9.0, (470, 1262, 1.46)), (10.0, (460, 1270, 1.50)), (10.5, (600, 1286, 1.36)), (11.0, (560, 1290, 1.32)),
      (13.4, (590, 1290, 1.32)), (13.8, (640, 1278, 1.30)), (14.6, (640, 1278, 1.30)), (15.4, (600, 1280, 1.34)),
      (16.0, (480, 1250, 1.44)), (17.3, (470, 1262, 1.48)), (18.0, (520, 1272, 1.40)), (19.0, (530, 1272, 1.40))]
SHAKES = [(T_GRAB, 8, 0.2), (T_WHIP, 14, 0.35), (T_LIFT1, 8, 0.25), (T_NBANK, 10, 0.3), (T_PLANT1, 8, 0.2),
          (T_YANK, 14, 0.35), (T_HEAD, 5, 0.2), (T_NPILE, 12, 0.3), (T_LIGHTS, 4, 0.2), (T_BEND_E1, 6, 0.2)]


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
    if T_SHK0 + 0.2 <= t < T_SHK1:
        amp = max(amp, 4)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


def falling_snow(t, cx, cy, z):
    o = []
    rnd = random.Random(4)
    for k in range(46):
        sp = rnd.uniform(60, 130)
        x0 = rnd.uniform(-200, 1300)
        y0 = rnd.uniform(0, 1400)
        y = 500 + (y0 + t * sp) % 1300
        x = x0 + 30 * math.sin(t * 0.8 + k)
        r = rnd.uniform(3, 8)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#ffffff" opacity="{rnd.uniform(0.5, 0.9):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    g = g_state(t)
    n = n_state(t)
    tp = tree_pose(t)
    fr = tree_frame(tp)
    miss = missing_now(t)
    k_on = seg(t, T_LIGHTS, T_LIGHTS + 0.08)

    L = [backdrop(t), ground(t), snowbank(False)]
    # coil + bauble on the right post
    if t < T_COIL:
        L.append(f'<path d="M{HOOK[0]-14} {HOOK[1]-8} q-14 -2 -14 10" fill="none" stroke="{OL}" stroke-width="5"/>')
        L.append(coil_svg(HOOK[0] - 26, HOOK[1] - 4, 0.8, t))
    if t < T_BAUB:
        L.append(f'<path d="M{BAUB0[0]-14} {BAUB0[1]-60} v8" stroke="{OL}" stroke-width="3"/>' + bauble(BAUB0[0] - 14, BAUB0[1], 0.8))

    # resting / slot branches (behind characters)
    front = []
    head_branch = ""
    if t >= T_THROW1:
        L.append(f'<circle cx="{CONE_X}" cy="{G-170}" r="{260*k_on:.1f}" fill="url(#treeglow)"/>' if k_on > 0 else "")
    for key in KEYS:
        stt, ox, oy, rot = branch_world(key, t, fr)
        if stt == "attached":
            continue
        snow = 0.0 if key in ("4L", "3L") else 0.6
        if stt in ("rest", "slot"):
            L.append(branch_svg(key, ox, oy, rot, snow))
        elif stt == "head":
            head_branch = branch_svg(key, ox, oy, rot, 0.4, 0.85)
        else:
            front.append(branch_svg(key, ox, oy, rot, snow))
    L.append(garland(t, k_on))
    L.append(cone_star(t, k_on))
    L.append(stand(t))

    # the original tree (behind characters)
    tree = [trunk_svg(fr, miss)]
    for key in KEYS:
        if key in miss:
            continue
        ox, oy, th = attached_pose(fr, key)
        snow = 1.0 if t < T_WHIP else (0.4 if key in ("3R", "4R") else 0.7)
        tree.append(branch_svg(key, ox, oy, th, snow))
    tree_front = T_NGRAB <= t < T_VIC0
    if not tree_front:
        L.append("".join(tree))
    # bauble on Grumpo's stick
    if t >= T_UP1:
        x, y, th = fr[-1]
        L.append(f'<path d="M{x:.1f} {y:.1f} v26" stroke="{OL}" stroke-width="3"/>' + bauble(x, y + 60, 0.8, string=False))

    # characters
    L.append(draw_grumpo(ctx, g, t))
    if tree_front:
        L.append("".join(tree))
    L.append(head_branch)
    buried_front = n.get("buried")
    L.append(draw_nibbo(ctx, n, t))
    if buried_front:
        L.append(snowbank(True))
    L.append(g_arms(g))
    L.append(n_arms(n))
    # coil in flight
    if T_COIL <= t < T_THROW1:
        if t < T_THROW0 + 0.1:
            hx, hy = n["hands"][0] if n["hands"] else (HOOK[0], HOOK[1])
            L.append(coil_svg(hx - 30, hy - 10, 0.8, t))
        else:
            p = seg(t, T_THROW0 + 0.1, T_THROW1)
            x, y = arc(p, (870, 1240), (CONE_X, G - 200), 160)
            L.append(coil_svg(x - 30, y - 30, 0.8, t))
    # bauble carried by Nibbo
    if T_BAUB <= t < T_UP1 and n["hands"]:
        hx, hy = n["hands"][0]
        L.append(bauble(hx, hy + 46, 0.8, string=True))
    L.extend(front)

    # ---------------- FX
    fx = []
    if T_GL0 <= t < T_GL1:
        fx.append(zap(g["x"] + 56, n["x"] - 20, (g["y"] + n["y"]) / 2 + 8, t, min(1, seg(t, T_GL0, T_GL0 + 0.1)) * (1 - seg(t, T_GL1 - 0.1, T_GL1))))
    if t < T_GRAB + 0.3:
        fx.append(impact(TX, TB - 50, seg(t, T_GRAB, T_GRAB + 0.3)))
        fx.append(chunks(TX, TB - 300, seg(t, T_GRAB, T_GRAB + 0.6), 8, 0.6, 2, (250, 290)))
    if T_WHIP <= t < T_WHIP + 0.7:
        fx.append(chunks(g["x"], g["y"] - 40, seg(t, T_WHIP, T_WHIP + 0.7), 14, 0.9, 4, (200, 340)))
        fx.append(snowpuff(g["x"], g["y"] + 10, seg(t, T_SNOW, T_SNOW + 0.45), 0.9))
        fx.append(needles(TX - 200, 1080, seg(t, T_WHIP, T_WHIP + 0.6), 16, 2))
    if T_SHAKEH0 <= t < T_SHAKEH1 + 0.4:
        fx.append(chunks(g["x"], g["y"], seg(t, T_SHAKEH0, T_SHAKEH1 + 0.4), 12, 0.8, 6, (180, 360)))
    if T_NLAUGH0 + 0.1 <= t < T_NLAUGH1:
        fx.append(symbol(n["x"] + 90, n["y"] - 130, "!", seg(t, T_NLAUGH0, T_NLAUGH1), "#ffd23c") if False else "")
    if T_LIFT0 <= t < T_LIFT0 + 0.35:
        fx.append(impact(TX, TB - 20, seg(t, T_LIFT0, T_LIFT0 + 0.35)))
    if T_SHK0 + 0.3 <= t < T_SHK1:
        fx.append(speed_lines(tp["x"] + 220, tp["y"] - 260, 90 + tp["ang"], 0.7))
        fx.append(speed_lines(tp["x"] - 220, tp["y"] - 260, 90 - tp["ang"], 0.7))
    for key in ("1L", "2R", "0R", "1R", "2L", "0L", "3R", "4L", "3L"):
        td = DET[key][0]
        if td <= t < td + 0.6:
            fr0 = tree_frame(tree_pose(td))
            ox, oy, th = attached_pose(fr0, key)
            fx.append(needles(ox, oy - 40, seg(t, td, td + 0.6), 10, hash(key) % 97))
    if T_NBANK <= t < T_NBANK + 0.5:
        fx.append(snowpuff(930, 1430, seg(t, T_NBANK, T_NBANK + 0.5), 1.0))
    if T_NBANK + 0.1 <= t < T_NPOP:
        fx.append(symbol(1010, 1300, "?", seg(t, T_NBANK + 0.1, T_NPOP), "#ffd23c"))
    if T_NPOP <= t < T_NPOP + 0.5:
        fx.append(snowpuff(930, 1440, seg(t, T_NPOP, T_NPOP + 0.5), 0.8))
    if T_NPOP + 0.42 <= t < T_NPOP + 0.9:
        fx.append(chunks(n["x"], n["y"] - 90, seg(t, T_NPOP + 0.42, T_NPOP + 0.9), 8, 0.6, 9, (200, 340)))
    if T_PLANT1 <= t < T_PLANT1 + 0.3:
        fx.append(snowpuff(PB[0], G, seg(t, T_PLANT1, T_PLANT1 + 0.3), 0.6))
    if T_NJUMP0 - 0.3 <= t < T_NGRAB:
        fx.append(symbol(g["x"] + 40, g["y"] - 170, "!", seg(t, T_NJUMP0 - 0.3, T_NGRAB + 0.3), "#d62d20"))
    if T_NGRAB <= t < T_YANK:
        fx.append(sweat(g["x"] - 100, g["y"] - 80, (t - T_NGRAB) % 0.5 / 0.5))
    if T_YANK <= t < T_YANK + 0.4:
        x, y, _ = tree_top(T_YANK)
        fx.append(impact(x, y, seg(t, T_YANK, T_YANK + 0.4), "#ffffff"))
        fx.append(speed_lines(n["x"], n["y"] + 150, -100, 1 - seg(t, T_YANK, T_YANK + 0.4)))
    if T_YANK + 0.5 <= t < T_YANK + 1.2:
        p = seg(t, T_YANK + 0.5, T_YANK + 1.2)
        fx.append(star_twinkle(690, 760, p))
    if T_SHOCK <= t < T_LAST + 0.2:
        fx.append(symbol(g["x"] - 110, g["y"] - 160, "!", seg(t, T_SHOCK, T_LAST + 0.3), "#d62d20"))
    if T_HEAD <= t < T_HEAD + 0.6:
        fx.append(needles(g["x"], g["y"] - GR, seg(t, T_HEAD, T_HEAD + 0.6), 10, 7, 0.7))
    if T_NFALL0 <= t < T_NPILE:
        fx.append(speed_lines(n["x"], n["y"] - 130, -90, 0.8))
    if T_NPILE <= t < T_NPILE + 0.55:
        fx.append(snowpuff(790, G - 20, seg(t, T_NPILE, T_NPILE + 0.55), 1.1))
        fx.append(needles(790, G - 90, seg(t, T_NPILE, T_NPILE + 0.55), 18, 3))
    if T_NPILE + 0.4 <= t < T_BUILD0:
        fx.append(symbol(790, G - 230, "?", seg(t, T_NPILE + 0.4, T_BUILD0 + 0.1), "#ffd23c"))
    if T_BUILD0 <= t < T_BUILD1:
        i = int((t - T_BUILD0) / STEP)
        p = ((t - T_BUILD0) % STEP) / STEP
        if p > 0.85 or p < 0.15:
            sx_, sy_, _ = cone_slot(ORDER[max(0, i - (1 if p < 0.15 else 0))])
        fx.append(glint(CONE_X + 120 * math.sin(t * 9), G - 160 - 120 * abs(math.sin(t * 7)), (t * 4) % 1, 0.6))
    if T_BUILD1 <= t < T_BUILD1 + 0.6:
        fx.append(glint(CONE_X, G - 200, seg(t, T_BUILD1, T_BUILD1 + 0.6), 1.3))
    if T_LIGHTS <= t < T_LIGHTS + 1.2:
        for k in range(3):
            fx.append(star_twinkle(CONE_X - 150 + 150 * k, G - 380 + 60 * (k % 2), seg(t, T_LIGHTS + 0.1 * k, T_LIGHTS + 0.7 + 0.1 * k)))
    if T_LIGHTS + 0.15 <= t < T_LIGHTS + 1.0:
        fx.append(symbol(g["x"] + 20, g["y"] - 170, "!", seg(t, T_LIGHTS + 0.1, T_LIGHTS + 1.0), "#d62d20"))
    if T_LIGHTS + 0.3 <= t < T_BAUB:
        for k in range(3):
            q = ((t - T_LIGHTS - 0.3) * 0.9 + k / 3) % 1
            fx.append(heart(n["x"] - 40 + 40 * k, n["y"] - 130 - 120 * q, 0.9, 1 - q))
    if T_BEND_E1 <= t < T_BEND_E1 + 0.35:
        x, y, _ = fr[-1]
        fx.append(impact(x, y + 30, seg(t, T_BEND_E1, T_BEND_E1 + 0.35)))
    if T_BEND_E1 + 0.1 <= t < T_BEND_E1 + 1.0:
        x, y, _ = fr[-1]
        fx.append(stars_ring(g["x"], g["y"] - GR - 30, t, 60) if False else "")
    if T_WINK <= t:
        fx.append(star_twinkle(n["x"] + 70, n["y"] - 70, seg(t, T_WINK + 0.05, T_WINK + 0.6)))
    L.append("".join(fx))
    L.append(falling_snow(t, cx, cy, z))

    tr = f"translate(540 1250) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{EXTRA_DEFS}{"".join(ctx.defs)}</defs><rect width="{W}" height="{H}" fill="#0d1438"/>'
           f'<g transform="{tr}">{"".join(L)}</g><rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    # counter
    cnt = branch_count(t)
    bump = None
    for key in KEYS:
        td = DET[key][0]
        if td <= t < td + 0.25:
            bump = td
    if T_BUILD0 <= t < T_BUILD1 + 0.25:
        i = int((t - T_BUILD0) / STEP)
        bump = T_BUILD0 + STEP * i
    return overlay(svg, hook_title(t, "1 tree left, 2 buyers:", "XMAS TREE WAR!"),
                   counter(t, f"{cnt}", "BRANCHES", y=575, bump_t=bump))


def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.7, 1.0); sfx(0.03, "whoosh", 0.6, 1.3); sfx(0.0, "wind", 0.3, 1.1)
    for k in range(3):
        sfx(0.04 + k * 0.08, "snow_crunch", 0.5, 1.0 + 0.15 * k)
    sfx(T_GRAB, "slap", 1.0, 0.95); sfx(T_GRAB + 0.03, "slap", 0.9, 1.25); sfx(T_GRAB + 0.05, "rustle", 0.6, 1.2)
    sfx(T_GRAB + 0.12, "snow_thump", 0.5, 1.5)
    sfx(T_GL0, "zap", 0.6, 1.1); sfx(T_GL0 + 0.05, "grumble", 0.6, 0.9); sfx(T_GL0 + 0.3, "shock", 0.4, 1.4)
    sfx(T_TUG0, "strain", 0.8, 0.9); sfx(T_TUG0 + 0.1, "strain", 0.6, 1.6)
    for k in range(4):
        sfx(T_TUG0 + 0.12 + k * 0.25, "creak", 0.6, 0.9 + 0.08 * k)
        sfx(T_TUG0 + 0.2 + k * 0.25, "rustle", 0.4, 1.0 + 0.05 * k)
    sfx(T_TUG1, "stretch", 0.7, 1.0); sfx(T_TUG1 + 0.05, "yelp", 0.5, 1.6)
    sfx(T_NYANK, "strain", 0.9, 0.8); sfx(T_NYANK + 0.08, "whoosh", 0.8, 0.8)
    sfx(T_WHIP - 0.04, "twang", 0.8, 0.8); sfx(T_WHIP, "needles", 1.0, 1.0); sfx(T_WHIP + 0.03, "needles", 0.8, 1.2)
    sfx(T_SNOW, "snow_thump", 1.2, 0.8); sfx(T_SNOW + 0.04, "splat", 0.6, 1.1); sfx(T_SNOW + 0.1, "mff", 0.7, 0.8)
    sfx(T_WHIP + 0.7, "plop", 0.4, 1.4); sfx(T_WHIP + 0.75, "plop", 0.4, 1.2)
    sfx(T_NLAUGH0, "laugh", 0.9, 1.6); sfx(T_NLAUGH0 + 0.35, "laugh", 0.7, 1.75)
    sfx(T_SHAKEH0, "rustle", 0.6, 0.9); sfx(T_SHAKEH0 + 0.02, "grumble", 0.9, 0.85)
    sfx(T_SHAKEH0 + 0.1, "snow_thump", 0.5, 1.4)
    sfx(T_CROUCH, "inhale", 0.6, 0.9)
    sfx(T_LIFT0, "strain", 0.8, 0.8); sfx(T_LIFT0 + 0.1, "cork_pop", 1.0, 0.8); sfx(T_LIFT0 + 0.12, "poof", 0.5, 1.0)
    sfx(T_LIFT0 + 0.12, "gasp", 0.6, 1.6); sfx(T_LIFT1, "whoosh", 0.6, 0.9)
    for k in range(10):
        tk = T_SHK0 + 0.06 + k * 0.119
        sfx(tk, "whoosh", 0.45, 0.9 + 0.04 * (k % 3)); sfx(tk + 0.02, "rustle", 0.45, 1.1)
    sfx(T_SHK0 + 0.1, "yelp", 0.6, 1.7); sfx(T_SHK0 + 0.5, "yelp", 0.5, 1.8)
    sfx(T_SHK0 + 0.3, "grumble", 0.6, 0.8)
    for key in ("1L", "2R"):
        sfx(DET[key][0], "needles", 0.9, 1.1)
    sfx(T_NSNAP, "snap", 1.0, 1.0); sfx(T_NSNAP + 0.01, "needles", 0.8, 0.9); sfx(T_NSNAP + 0.04, "yelp", 0.7, 1.6)
    sfx(T_NSNAP + 0.05, "whoosh", 0.8, 1.1)
    for key in ("1L", "2R"):
        sfx(DET[key][0] + DET[key][2], "plop", 0.6, 1.2)
    sfx(T_NBANK, "snow_thump", 1.2, 0.9); sfx(T_NBANK + 0.02, "poof", 0.7, 1.0); sfx(T_NBANK + 0.05, "mff", 0.6, 1.5)
    sfx(T_PLANT1, "thunk", 0.8, 0.9); sfx(T_PLANT1 + 0.02, "snow_crunch", 0.5, 0.9)
    sfx(T_PLANT1 + 0.25, "cool", 0.5, 0.9)
    sfx(T_NBANK + 0.3, "blip", 0.4, 1.4)
    sfx(T_NPOP, "pop", 0.9, 1.3); sfx(T_NPOP + 0.02, "poof", 0.6, 1.2); sfx(T_NPOP + 0.32, "plop", 0.6, 1.3)
    sfx(T_NPOP + 0.42, "rustle", 0.6, 1.4)
    for k in range(3):
        sfx(T_NRUN0 + k * 0.1, "hop", 0.4, 1.5 + 0.1 * k)
    sfx(T_NJUMP0 - 0.3, "alert", 0.5, 1.1)
    sfx(T_NJUMP0, "hop", 0.8, 1.3); sfx(T_NJUMP0 + 0.03, "rise", 0.6, 1.3)
    sfx(T_NGRAB, "rustle", 0.8, 1.2); sfx(T_NGRAB + 0.04, "creak", 0.9, 0.8); sfx(T_NGRAB + 0.1, "stretch", 0.9, 0.85)
    sfx(T_NGRAB + 0.2, "creak", 0.8, 0.7); sfx(T_NGRAB + 0.4, "creak", 0.8, 0.65)
    sfx(T_NGRAB + 0.1, "strain", 0.9, 0.8)
    sfx(T_BEND1, "strain", 1.0, 0.75); sfx(T_BEND1 + 0.05, "snow_crunch", 0.5, 1.2)
    sfx(T_YANK, "twang", 1.3, 0.8); sfx(T_YANK + 0.02, "twang", 0.8, 1.2); sfx(T_YANK + 0.04, "zoom", 1.0, 1.2)
    sfx(T_YANK + 0.06, "yelp", 0.8, 1.7); sfx(T_YANK + 0.06, "whoosh", 0.9, 0.9)
    for key in ("1R", "2L", "0L"):
        sfx(DET[key][0], "needles", 0.9, 0.95 + 0.1 * "1R2L0L".index(key) / 2)
    sfx(T_YANK + 0.85, "tink", 0.5, 1.6)
    for key in ("1R", "2L", "0L"):
        sfx(DET[key][0] + DET[key][2], "plop", 0.5, 1.1)
    sfx(T_VIC0, "rise", 0.5, 1.0); sfx(T_VIC0 + 0.1, "cheer", 0.4, 0.8); sfx(T_VIC0 + 0.1, "laugh", 0.6, 0.85)
    sfx(T_WIG, "rustle", 0.6, 1.2)
    sfx(DET["3R"][0], "needles", 0.7, 1.2); sfx(DET["3R"][0] + 0.4, "plop", 0.6, 1.1)
    sfx(T_SHOCK, "gasp", 0.7, 0.9)
    sfx(T_LAST, "creak", 0.6, 1.3); sfx(T_LAST + 0.02, "slide_down", 0.5, 1.4)
    sfx(T_HEAD, "plop", 0.8, 1.0); sfx(T_HEAD + 0.02, "rustle", 0.5, 1.3); sfx(T_HEAD + 0.25, "blip_down", 0.6, 0.9)
    sfx(T_LOWER1, "thunk", 0.5, 1.1)
    sfx(T_NFALL0, "fall_whistle", 0.9, 1.0)
    sfx(T_NPILE, "snow_thump", 1.2, 0.8); sfx(T_NPILE + 0.02, "needles", 0.9, 0.8); sfx(T_NPILE + 0.05, "poof", 0.7, 0.9)
    sfx(T_NPILE + 0.45, "rustle", 0.6, 1.2); sfx(T_NPILE + 0.7, "rustle", 0.5, 1.4)
    for i in range(10):
        tb = T_BUILD0 + STEP * i
        sfx(tb, "zoom", 0.45, 1.6 + 0.05 * (i % 3)); sfx(tb + STEP * 0.45, "rustle", 0.45, 1.5)
        sfx(tb + STEP - 0.02, "pop", 0.55, 1.0 + 0.06 * i)
    sfx(T_BUILD0 + STEP * 9 + 0.05, "gasp", 0.5, 0.9)
    sfx(T_BUILD1 + 0.02, "ding", 0.6, 1.3); sfx(T_BUILD1 + 0.05, "shine", 0.6, 1.0)
    sfx(T_BUILD1 + 0.3, "hop", 0.5, 1.5)
    sfx(T_COIL, "jingle", 0.6, 1.1); sfx(T_THROW0, "whoosh", 0.6, 1.3)
    sfx(T_THROW1, "jingle", 0.9, 1.0); sfx(T_THROW1 + 0.25, "pop", 0.5, 1.6)
    sfx(T_LIGHTS - 0.05, "click", 0.8, 1.0); sfx(T_LIGHTS, "shine", 0.9, 1.0); sfx(T_LIGHTS + 0.05, "cheer", 0.5, 1.5)
    sfx(T_LIGHTS + 0.1, "laugh", 0.6, 1.7)
    sfx(T_LIGHTS + 0.15, "gasp", 0.7, 0.85)
    sfx(T_BAUB, "tink", 0.6, 1.3)
    sfx(T_HOP0, "hop", 0.6, 1.4); sfx(T_HOP1, "plop", 0.4, 1.4); sfx(T_HOP1 + 0.02, "hop", 0.6, 1.6)
    sfx(T_UP1, "tink", 0.7, 1.5); sfx(T_UP1 + 0.05, "ding", 0.4, 1.8)
    sfx(T_DOWN1, "plop", 0.5, 1.4)
    sfx(T_BEND_E0 + 0.05, "creak", 0.8, 0.9); sfx(T_BEND_E0 + 0.35, "creak", 0.8, 0.8); sfx(T_BEND_E0 + 0.6, "creak", 0.7, 0.7)
    sfx(T_BEND_E1, "tink", 1.0, 1.0); sfx(T_BEND_E1 + 0.01, "bonk", 0.5, 1.4); sfx(T_BEND_E1 + 0.05, "boing", 0.5, 1.4)
    sfx(T_GIG0, "laugh", 0.9, 1.6); sfx(T_GIG0 + 0.35, "laugh", 0.7, 1.75)
    sfx(T_WINK, "shine", 0.5, 1.5); sfx(T_WINK + 0.02, "blip", 0.4, 1.6)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events", "DUR", DUR)
