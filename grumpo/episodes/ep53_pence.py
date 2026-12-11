"""Grumpo & Nibbo — Episode 53: Last coin, 1 claw machine (arcade at night, 60 fps).

Front view of an arcade: dark purple wall with neon stripes, two glowing background cabinets, confetti carpet.
In the middle a big pink claw machine: bulb marquee, glass box (claw on a rail, pile of plush balls, a pink teddy
bear, acrylic drop-hole on the left), control panel (joystick, red button, LED timer), base with coin slot,
coin-return cup and a big prize flap (left). ONE coin on the floor. '1 thing, 2 people'.
Structure C (reverse role: Grumpo plays, Nibbo sabotages -> then roles swap). Ending: unexpected twist —
Nibbo's claw wins GRUMPO himself as the prize.
  0. Both lunge and slap the single coin at the same moment, glare (spark).
  1. Tug: the coin squirts up, lands in Grumpo's open mouth; he spits it straight into the slot -> machine on.
  2. Grumpo steers the claw to the bear; Nibbo hip-bumps the cabinet -> the claw swings wildly.
     Grumpo glares, slaps the button: claw grabs the bear and lifts it (Grumpo bounces with joy).
  3. On the way to the hole Nibbo body-slams the glass -> claw opens, bear drops. A coin pops out of the
     coin-return and rolls away (only the viewer sees it). Timer hits 0, lights out.
  4. Grumpo fumes, gets an idea, dives head-first into the prize flap -> stuck, butt wiggling. Nibbo gives
     a 'helpful' shove -> he shoots up the chute and erupts inside the glass from the drop hole, plush flying.
     He hugs the bear and sticks his tongue out at Nibbo through the glass.
  5. Nibbo spots the glinting coin, sly grin, inserts it. Grumpo looks up: the claw. He dodges twice, the claw
     follows; Nibbo slaps the button: BONK, the claw grabs Grumpo by the head, lifts him, drops him in the hole.
  6. The flap bursts open, Grumpo rolls out dizzy, bear in arms. Nibbo lifts GRUMPO overhead as his prize
     (jackpot lights); the bear falls to the floor. Grumpo sulks with a blush; Nibbo winks.
Hook: "Grumpo vs Nibbo:" / "LAST COIN!". No counter (in-scene LED timer only).
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL
from hook import overlay, hook_title

W, H, FPS = 1080, 1920, 60
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

G = 1560.0
GY = G - GR
NY = G - NR

# machine geometry (world)
MX = 560.0
CAB_L, CAB_R = 330.0, 790.0
MARQ_Y0, MARQ_Y1 = 690.0, 800.0
GL_X0, GL_X1, GL_Y0, GL_Y1 = 350.0, 770.0, 808.0, 1250.0
RAIL_Y = 826.0
PAN_Y0, PAN_Y1 = 1250.0, 1322.0
JOY = (520.0, 1262.0)
BTN = (612.0, 1272.0)
LED = (700.0, 1288.0)
SLOT = (722.0, 1352.0)
RET = (722.0, 1408.0)
FLAP = (352.0, 528.0, 1392.0, 1540.0)     # x0 x1 y0 y1
FLAP_C = ((FLAP[0] + FLAP[1]) / 2, (FLAP[2] + FLAP[3]) / 2)
HOLE_X0, HOLE_X1, HOLE_TOP = 358.0, 500.0, 1150.0
HOLE_C = (HOLE_X0 + HOLE_X1) / 2
CLAW_HOME = HOLE_C
HUB_UP = 862.0
COIN0 = (600.0, 1550.0)
GY_IN = 1080.0
BEAR_X0, BEAR_Y0 = 650.0, 1160.0

# ---------------------------------------------------------------- timeline
T_SLAP = 0.40
T_GL0, T_GL1 = 0.50, 1.05
T_SQ = 1.55
T_MOUTH = 2.15
T_SPIT = 2.48
T_SLOT = 2.76
T_ON = 2.84
T_WALK0, T_WALK1 = 2.86, 3.14
T_C1A, T_C1B = 3.15, 3.85          # claw -> bear
T_BUMP = 3.55
T_GGLARE0, T_GGLARE1 = 3.75, 4.35
T_BTN = 4.50
T_DROP1A, T_DROP1B = 4.55, 4.98
T_CLOSE1 = 5.12
T_LIFT1A, T_LIFT1B = 5.22, 5.66
T_CARRY1A = 5.74
T_NJUMP = 5.92
T_SLAM = 6.14
T_BEARLAND = 6.46
T_COINOUT = 6.20
T_COINFLOOR = 6.48
T_COINSTOP = 7.05
T_OFF = 6.90
T_HOME1A, T_HOME1B = 6.60, 7.20
T_ANG0, T_ANG1 = 6.55, 7.95
T_IDEA = 8.05
T_DIVE0, T_DIVE1 = 8.62, 8.98
T_NWALK0, T_NWALK1 = 9.25, 9.75
T_PUSH = 10.00
T_GONE = 10.22
T_ERUPT0, T_ERUPT1 = 10.70, 11.00
T_HOP0, T_HOP1 = 11.15, 11.55
T_HUG = 11.70
T_TAUNT0, T_TAUNT1 = 11.95, 12.95
T_SPOT = 12.50
T_NHOP0, T_NHOP1 = 12.70, 13.00
T_PICK = 13.05
T_SLY0, T_SLY1 = 13.10, 13.40
T_NSLOT0, T_NSLOT1 = 13.40, 13.62
T_INS = 13.66
T_ON2 = 13.72
T_NPAN0, T_NPAN1 = 13.76, 14.00
T_LOOKUP = 13.80
T_C2A, T_C2B = 13.95, 14.30
T_DODGE1A, T_DODGE1B = 14.34, 14.54
T_C3A, T_C3B = 14.56, 14.86
T_DODGE2A, T_DODGE2B = 14.92, 15.12
T_C4A, T_C4B = 15.12, 15.30
T_BTN2 = 15.36
T_DROP2B = 15.56
T_CLOSE2 = 15.70
T_LIFT2A, T_LIFT2B = 15.86, 16.46
T_CARRY2A, T_CARRY2B = 16.54, 17.10
T_REL = 17.22
T_FALLEND = 17.50
T_OUT = 18.16
T_ROLL1 = 18.56
T_DIZZY1 = 19.10
T_NLIFT0, T_NLIFT1 = 19.05, 19.45
T_BEARDROP = 19.50
T_BEARFLOOR = 19.78
T_JACK = 19.40
T_BLUSH = 20.30
T_WINK = 20.90
DUR = 21.8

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
        return 0.0
    return amp * math.sin(2 * math.pi * f * k) * math.exp(-decay * k)


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#05030f" stop-opacity="0"/><stop offset="1" stop-color="#05030f" stop-opacity="0.42"/></radialGradient>'
    '<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1236"/><stop offset="0.6" stop-color="#2e1d58"/><stop offset="1" stop-color="#3f2775"/></linearGradient>'
    '<linearGradient id="carpet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1c52"/><stop offset="1" stop-color="#160f30"/></linearGradient>'
    '<linearGradient id="cab" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff5fa8"/><stop offset="0.5" stop-color="#ff8cc4"/><stop offset="1" stop-color="#e2448e"/></linearGradient>'
    '<linearGradient id="cabdark" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c93a7e"/><stop offset="1" stop-color="#a42c66"/></linearGradient>'
    '<linearGradient id="inside" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b2a7a"/><stop offset="1" stop-color="#6a4bb8"/></linearGradient>'
    '<linearGradient id="insideoff" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#231a48"/><stop offset="1" stop-color="#3a2a68"/></linearGradient>'
    '<linearGradient id="panel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b3a8c"/><stop offset="1" stop-color="#2e2260"/></linearGradient>'
    '<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f6fa"/><stop offset="0.5" stop-color="#b8c2d0"/><stop offset="1" stop-color="#8a96a8"/></linearGradient>'
    '<radialGradient id="glowp"><stop offset="0" stop-color="#ff7ac0" stop-opacity="0.55"/><stop offset="1" stop-color="#ff7ac0" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="glowc"><stop offset="0" stop-color="#5ae8ff" stop-opacity="0.5"/><stop offset="1" stop-color="#5ae8ff" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="glowy"><stop offset="0" stop-color="#fff2a0" stop-opacity="0.9"/><stop offset="1" stop-color="#ffd24a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="shadowe"><stop offset="0" stop-color="#05030f" stop-opacity="0.45"/><stop offset="1" stop-color="#05030f" stop-opacity="0"/></radialGradient>'
    f'<clipPath id="glassclip"><rect x="{GL_X0}" y="{GL_Y0}" width="{GL_X1-GL_X0}" height="{GL_Y1-GL_Y0}"/></clipPath>'
    f'<clipPath id="flapclip"><rect x="{FLAP[0]+8}" y="{FLAP[2]+8}" width="{FLAP[1]-FLAP[0]-16}" height="{FLAP[3]-FLAP[2]-16}" rx="16"/></clipPath>'
)
BULB_COLS = ["#ff4a6a", "#ffd23c", "#5ae8ff", "#7dff8a", "#ff9a3a", "#d07aff"]


# ---------------------------------------------------------------- faces
def gbase_col(red):
    return mix_hex("#9466e0", "#ff6a52", red)


def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = mix_hex(INK, "#3a0505", red)
    base = gbase_col(red)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    eyes = (f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
            f'<circle cx="{-34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/>')
    if kind == "glare":
        o.append(f'<path d="M-60 14 h44 v-16 h-44z M16 14 h44 v-16 h-44z" fill="{base}"/>'
                 f'<path d="M-78 -36 L -20 -4 M78 -36 L 20 -4" fill="none" stroke="{ink}" stroke-width="19" stroke-linecap="round"/>'
                 f'<path d="M-30 80 q30 -16 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-76 -40 L -20 -10 M76 -40 L 20 -10" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "catch":   # looking up, mouth wide open
        o.append(cover + f'<ellipse cx="-38" cy="12" rx="20" ry="22" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="12" rx="20" ry="22" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*8:.1f}" cy="{6+ly*6:.1f}" r="9" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{6+ly*6:.1f}" r="9" fill="{ink}"/>'
                 f'<path d="M-72 -36 Q -40 -54 -10 -38 M10 -38 Q 40 -54 72 -36" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="76" rx="30" ry="32" fill="#4a0a14" stroke="{ink}" stroke-width="8"/><ellipse cx="0" cy="92" rx="16" ry="9" fill="#ff7a8a"/>')
    elif kind == "cheeks":  # mouth closed on the coin, cheeks puffed
        o.append(cover + eyes +
                 f'<path d="M-72 -30 Q -44 -20 -16 -8 M72 -30 Q 44 -20 16 -8" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<circle cx="-70" cy="66" r="26" fill="{base}" stroke="#221c2e" stroke-width="4"/><circle cx="70" cy="66" r="26" fill="{base}" stroke="#221c2e" stroke-width="4"/>'
                 f'<circle cx="0" cy="74" r="12" fill="{ink}"/>')
    elif kind == "spit":
        o.append(cover + eyes +
                 f'<path d="M-72 -30 Q -44 -20 -16 -8 M72 -30 Q 44 -20 16 -8" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<ellipse cx="22" cy="72" rx="18" ry="14" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif kind == "focus":   # tongue out, concentrating, eyes on the machine
        o.append(cover + f'<ellipse cx="-38" cy="16" rx="18" ry="16" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="16" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-34+lx*8:.1f}" cy="{18+ly*6:.1f}" r="9" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{18+ly*6:.1f}" r="9" fill="{ink}"/>'
                 f'<path d="M-60 12 h44 v-14 h-44z M16 12 h44 v-14 h-44z" fill="{base}"/>'
                 f'<path d="M-74 -24 L -18 -12 M74 -30 L 18 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-28 70 q28 -6 56 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M12 70 q4 26 18 22 q10 -4 4 -24z" fill="#ff7a8a" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/>')
    elif kind == "joy":
        o.append(cover + f'<path d="M-56 22 q18 -22 36 0 M20 22 q18 -22 36 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-70 -34 Q -44 -48 -18 -36 M70 -34 Q 44 -48 18 -36" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-42 54 Q 0 60 42 54 Q 34 102 0 102 Q -34 102 -42 54Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-36 58 h72 v8 q-36 6 -72 0z" fill="#ffffff"/><ellipse cx="0" cy="90" rx="16" ry="8" fill="#ff7a8a"/>')
    elif kind == "evil":
        o.append(f'<path d="M-60 14 h44 v-18 h-44z M16 14 h44 v-18 h-44z" fill="{base}"/>'
                 f'<path d="M-80 -38 L -18 -2 M80 -38 L 18 -2" fill="none" stroke="{ink}" stroke-width="19" stroke-linecap="round"/>'
                 f'<path d="M-44 56 Q 0 62 44 56 Q 34 104 0 104 Q -34 104 -44 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-38 60 h76 v9 q-38 6 -76 0z" fill="#ffffff"/>')
    elif kind == "taunt":   # smug half-lids, tongue out
        o.append(cover + f'<ellipse cx="-38" cy="16" rx="18" ry="18" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="18" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-34+lx*8:.1f}" cy="{20+ly*6:.1f}" r="9" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{20+ly*6:.1f}" r="9" fill="{ink}"/>'
                 f'<path d="M-60 16 h44 v-22 h-44z M16 16 h44 v-22 h-44z" fill="{base}"/><path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-72 -28 Q -44 -40 -18 -30 M72 -28 Q 44 -40 18 -30" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-30 64 q30 14 60 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-14 68 q-4 38 14 40 q18 -2 14 -40z" fill="#ff7a8a" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/><path d="M0 74 v22" stroke="#d24a5a" stroke-width="4"/>')
    elif kind == "shock":
        o.append(cover + f'<ellipse cx="-38" cy="14" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="14" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*8:.1f}" cy="{16+ly*9:.1f}" r="7" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{16+ly*9:.1f}" r="7" fill="{ink}"/>'
                 f'<path d="M-72 -40 Q -40 -64 -8 -44 M8 -44 Q 40 -64 72 -40" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="80" rx="20" ry="24" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>')
    elif kind == "dizzy":
        o.append(cover + f'<path d="M-52 4 l28 24 M-24 4 l-28 24 M24 4 l28 24 M52 4 l-28 24" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -28 Q -44 -16 -18 -16 M70 -28 Q 44 -16 18 -16" fill="none" stroke="{ink}" stroke-width="13" stroke-linecap="round"/>'
                 f'<path d="M-30 76 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "sulk":
        o.append(cover + f'<ellipse cx="-38" cy="22" rx="16" ry="14" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="22" rx="16" ry="14" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*6:.1f}" cy="{28+ly*4:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*6:.1f}" cy="{28+ly*4:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M-60 12 h44 v-14 h-44z M16 12 h44 v-14 h-44z" fill="{base}"/><path d="M-58 10 h40 M18 10 h40" stroke="{ink}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-70 -20 Q -44 -34 -18 -40 M70 -20 Q 44 -34 18 -40" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-24 84 q12 -14 24 -6 q12 -8 24 6" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "blush":   # sulky but secretly pleased: blush + tiny wobbly smile
        o.append(cover + f'<ellipse cx="-38" cy="22" rx="16" ry="14" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="22" rx="16" ry="14" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*6:.1f}" cy="{28+ly*4:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*6:.1f}" cy="{28+ly*4:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M-60 12 h44 v-14 h-44z M16 12 h44 v-14 h-44z" fill="{base}"/><path d="M-58 10 h40 M18 10 h40" stroke="{ink}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-70 -22 Q -44 -32 -18 -34 M70 -22 Q 44 -32 18 -34" fill="none" stroke="{ink}" stroke-width="13" stroke-linecap="round"/>'
                 '<ellipse cx="-70" cy="56" rx="20" ry="11" fill="#ff7fa0" opacity="0.75"/><ellipse cx="70" cy="56" rx="20" ry="11" fill="#ff7fa0" opacity="0.75"/>'
                 f'<path d="M-20 80 q10 8 20 2 q10 6 20 -4" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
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
    elif kind == "innocent":   # eyes up, small 'o' mouth
        o.append(f'<ellipse cx="-14" cy="-8" rx="6" ry="8" fill="{d}"/><ellipse cx="14" cy="-8" rx="6" ry="8" fill="{d}"/>'
                 '<circle cx="-12" cy="-12" r="2.2" fill="#fff"/><circle cx="16" cy="-12" r="2.2" fill="#fff"/>'
                 + cheeks + f'<circle cx="4" cy="15" r="5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "sly":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="-2" rx="6" ry="6" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="-2" rx="6" ry="6" fill="{d}"/>'
                 f'<path d="M-24 -8 h20 M4 -8 h20" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-24 -20 l14 4 M24 -20 l-14 4" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-12 10 q14 12 26 -4" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -3 q7 -8 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-10 10 q10 12 20 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 '<path d="M2 15 q4 8 8 2" fill="#ff7a8a" stroke="#2a1a10" stroke-width="2.5"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def zap(x0, x1, y, t, op):
    if op <= 0:
        return ""
    pts = []
    n = 7
    for k in range(n + 1):
        x = lerp(x0, x1, k / n)
        yy = y + (0 if k in (0, n) else (18 if k % 2 else -18) * (1 + 0.4 * math.sin(t * 60 + k)))
        pts.append(f"{x:.1f},{yy:.1f}")
    p = " ".join(pts)
    return (f'<g opacity="{op:.2f}"><polyline points="{p}" fill="none" stroke="#fff6a8" stroke-width="14" stroke-linejoin="round"/>'
            f'<polyline points="{p}" fill="none" stroke="#ffb020" stroke-width="6" stroke-linejoin="round"/></g>')


def stars_ring(x, y, t, r=70):
    o = []
    for k in range(4):
        a = t * 5 + k * math.pi / 2
        px, py = x + r * math.cos(a), y + r * 0.35 * math.sin(a)
        o.append(f'<g transform="translate({px:.1f} {py:.1f}) rotate({t*200:.0f}) scale(0.5)"><polygon points="0,-30 9,-9 30,0 9,9 0,30 -9,9 -30,0 -9,-9" fill="#fff6a8" stroke="#ffb020" stroke-width="5"/></g>')
    return "".join(o)


def sweat(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    return f'<path d="M{x:.1f} {y+30*p:.1f} q10 16 0 22 q-10 -6 0 -22z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p:.2f}"/>'


def heart(x, y, s, op=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}"><path d="M0 14 C -30 -6 -18 -30 0 -16 C 18 -30 30 -6 0 14Z" '
            f'fill="#ff4a7a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')


def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def motion_marks(x, y, op, side=1):
    if op <= 0:
        return ""
    return (f'<g opacity="{op:.2f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round" fill="none">'
            f'<path d="M{x+side*20:.0f} {y-30:.0f} q{side*16} 10 0 22 M{x+side*44:.0f} {y-44:.0f} q{side*20} 14 0 34"/></g>')


# ---------------------------------------------------------------- props
def coin_svg(x, y, s=1.0, spin=0.0):
    sx = max(0.12, abs(math.cos(spin)))
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s*sx:.3f} {s:.3f})">'
            '<circle r="20" fill="#ffc83a" stroke="#7a4a08" stroke-width="5"/><circle r="12" fill="none" stroke="#e09a1a" stroke-width="3"/>'
            '<path d="M-3 -7 h6 v14 h-6z" fill="#e09a1a"/><ellipse cx="-7" cy="-9" rx="5" ry="3" fill="#fff" opacity="0.7"/></g>')


def bear(x, y, s=1.0, rot=0.0, sq=(1, 1), face="happy"):
    """pink teddy, origin = body centre; ~70 wide, ~130 tall at s=1."""
    sx, sy = sq
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    pk, pd, ol = "#ff9fc8", "#e27aa8", "#5a1a3a"
    # legs / arms
    o.append(f'<ellipse cx="-26" cy="38" rx="18" ry="14" fill="{pk}" stroke="{ol}" stroke-width="5"/><ellipse cx="26" cy="38" rx="18" ry="14" fill="{pk}" stroke="{ol}" stroke-width="5"/>')
    o.append(f'<ellipse cx="-40" cy="2" rx="13" ry="20" fill="{pk}" stroke="{ol}" stroke-width="5" transform="rotate(25 -40 2)"/><ellipse cx="40" cy="2" rx="13" ry="20" fill="{pk}" stroke="{ol}" stroke-width="5" transform="rotate(-25 40 2)"/>')
    o.append(f'<ellipse cx="0" cy="12" rx="36" ry="34" fill="{pk}" stroke="{ol}" stroke-width="5"/>')
    o.append(f'<ellipse cx="0" cy="18" rx="20" ry="18" fill="#ffd6e8"/>')
    o.append(f'<path d="M0 26 C -14 14 -8 4 0 12 C 8 4 14 14 0 26Z" fill="#ff4a7a"/>')
    # head
    o.append(f'<circle cx="-28" cy="-62" r="14" fill="{pk}" stroke="{ol}" stroke-width="5"/><circle cx="28" cy="-62" r="14" fill="{pk}" stroke="{ol}" stroke-width="5"/>'
             f'<circle cx="-28" cy="-62" r="6" fill="{pd}"/><circle cx="28" cy="-62" r="6" fill="{pd}"/>')
    o.append(f'<circle cx="0" cy="-40" r="36" fill="{pk}" stroke="{ol}" stroke-width="5"/>')
    o.append('<ellipse cx="-12" cy="-54" rx="9" ry="5" fill="#fff" opacity="0.55" transform="rotate(-30 -12 -54)"/>')
    o.append(f'<ellipse cx="0" cy="-28" rx="15" ry="11" fill="#ffe2ee"/><ellipse cx="0" cy="-32" rx="6" ry="4" fill="{ol}"/>')
    if face == "happy":
        o.append(f'<circle cx="-13" cy="-44" r="4.5" fill="{ol}"/><circle cx="13" cy="-44" r="4.5" fill="{ol}"/>'
                 f'<path d="M-6 -24 q6 6 12 0" fill="none" stroke="{ol}" stroke-width="3" stroke-linecap="round"/>')
    else:   # x eyes
        o.append(f'<path d="M-18 -49 l9 9 M-9 -49 l-9 9 M9 -49 l9 9 M18 -49 l-9 9" stroke="{ol}" stroke-width="3.5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def plush_ball(x, y, r, col, k=0):
    dk = mix_hex(col, "#221c2e", 0.35)
    face = ""
    if k % 3 == 0:
        face = (f'<circle cx="{x-r*0.28:.1f}" cy="{y-r*0.05:.1f}" r="{r*0.09:.1f}" fill="#221c2e"/><circle cx="{x+r*0.28:.1f}" cy="{y-r*0.05:.1f}" r="{r*0.09:.1f}" fill="#221c2e"/>'
                f'<path d="M{x-r*0.14:.1f} {y+r*0.2:.1f} q{r*0.14:.1f} {r*0.14:.1f} {r*0.28:.1f} 0" fill="none" stroke="#221c2e" stroke-width="2.5" stroke-linecap="round"/>')
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{dk}" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="{x-r*0.12:.1f}" cy="{y-r*0.14:.1f}" r="{r*0.86:.1f}" fill="{col}"/>'
            f'<ellipse cx="{x-r*0.38:.1f}" cy="{y-r*0.42:.1f}" rx="{r*0.22:.1f}" ry="{r*0.12:.1f}" fill="#fff" opacity="0.55" transform="rotate(-35 {x-r*0.38:.1f} {y-r*0.42:.1f})"/>' + face)


PCOLS = ["#7ad0ff", "#ffd23c", "#7dff8a", "#ff9a3a", "#c88aff", "#ff6a8a", "#5ae8c8"]


def _pile():
    rnd = random.Random(11)
    back, front = [], []
    k = 0
    for row, (y, r0) in enumerate([(1236, 34), (1206, 32), (1182, 30)]):
        x = HOLE_X1 + 26 + (row % 2) * 18
        while x < GL_X1 - 8:
            r = r0 + rnd.uniform(-4, 4)
            item = (x, y + rnd.uniform(-5, 5), r, PCOLS[k % len(PCOLS)], k)
            (front if row == 0 else back).append(item)
            x += r * 1.55
            k += 1
    return back, front


PILE_BACK, PILE_FRONT = _pile()


def pile_svg(items, hide_near=None):
    o = []
    for (x, y, r, c, k) in items:
        o.append(plush_ball(x, y, r, c, k))
    return "".join(o)


def flying_plush(t):
    if not (T_ERUPT0 <= t < T_ERUPT0 + 1.1):
        return ""
    o = []
    rnd = random.Random(3)
    for k in range(7):
        p = seg(t, T_ERUPT0 + 0.02 * k, T_ERUPT0 + 0.9 + 0.02 * k)
        if p <= 0 or p >= 1:
            continue
        a = math.radians(rnd.uniform(-150, -30))
        sp = rnd.uniform(260, 420)
        x = HOLE_C + math.cos(a) * sp * p * 1.2
        y = HOLE_TOP - 10 + math.sin(a) * sp * p * 1.6 + 900 * p * p
        x = cl(x, GL_X0 + 25, GL_X1 - 25)
        o.append(plush_ball(x, min(y, 1215), 22, PCOLS[(k * 2) % len(PCOLS)], k))
    return "".join(o)


# ---------------------------------------------------------------- claw
def claw_state(t):
    """returns dict x, hub (y of hub top), open (0..1), swing (deg), on."""
    x, hub, op, sw = CLAW_HOME, HUB_UP, 0.55, 0.0
    if t < T_C1A:
        pass
    elif t < T_C1B:
        x = lerp(CLAW_HOME, BEAR_X0, eio(seg(t, T_C1A, T_C1B)))
    elif t < T_CARRY1A:
        x = BEAR_X0
    if T_C1B <= t < T_CARRY1A:
        x = BEAR_X0
        if t < T_DROP1A:
            pass
        elif t < T_DROP1B:
            hub = lerp(HUB_UP, 1000.0, eio(seg(t, T_DROP1A, T_DROP1B)))
        elif t < T_LIFT1A:
            hub = 1000.0
            op = lerp(0.55, 0.0, eout(seg(t, T_DROP1B + 0.04, T_CLOSE1)))
        else:
            hub = lerp(1000.0, HUB_UP, eio(seg(t, T_LIFT1A, T_LIFT1B)))
            op = 0.0
    if T_BUMP <= t < T_BTN:
        sw = damp(t, T_BUMP, 26, 1.6, 2.2)
    if T_CARRY1A <= t < T_HOME1A:
        p = seg(t, T_CARRY1A, T_CARRY1A + 0.85)
        x = lerp(BEAR_X0, CLAW_HOME, eio(p))
        if t >= T_SLAM:
            x = lerp(BEAR_X0, CLAW_HOME, eio(seg(T_SLAM, T_CARRY1A, T_CARRY1A + 0.85)))
        op = 0.0 if t < T_SLAM + 0.03 else lerp(0, 0.8, eout(seg(t, T_SLAM + 0.03, T_SLAM + 0.12)))
        if t >= T_SLAM:
            sw = damp(t, T_SLAM, -30, 2.2, 3.0)
    if t >= T_HOME1A:
        xs = lerp(BEAR_X0, CLAW_HOME, eio(seg(T_SLAM, T_CARRY1A, T_CARRY1A + 0.85)))
        x = lerp(xs, CLAW_HOME, eio(seg(t, T_HOME1A, T_HOME1B)))
        op = lerp(0.8, 0.55, seg(t, T_HOME1A, T_HOME1B))
        sw = damp(t, T_SLAM, -30, 2.2, 3.0)
    # second game
    if t >= T_C2A:
        gx = grumpo_inside_x(t)
        op, sw, hub = 0.55, 0.0, HUB_UP
        if t < T_C2B:
            x = lerp(CLAW_HOME, 520, eio(seg(t, T_C2A, T_C2B)))
        elif t < T_C3A:
            x = 520
        elif t < T_DODGE2A:
            x = lerp(520, 660, eio(seg(t, T_C3A, T_C3B)))
        elif t < T_C4A:
            x = 660
        elif t < T_REL:
            x = lerp(660, 470, eio(seg(t, T_C4A, T_C4B)))
            if t >= T_CARRY2A:
                x = lerp(470, CLAW_HOME + 6, eio(seg(t, T_CARRY2A, T_CARRY2B)))
        else:
            x = CLAW_HOME + 6
        sw = wob(t, T_C3B, 0.4, 6, 18) + wob(t, T_C4B, 0.4, -7, 18)
        top_g = GY_IN - GR   # Grumpo standing top
        grab_hub = top_g - 30
        if T_BTN2 <= t < T_LIFT2A:
            hub = lerp(HUB_UP, grab_hub, ein(seg(t, T_BTN2, T_DROP2B)))
            op = 0.55 if t < T_DROP2B else lerp(0.55, 0.05, eout(seg(t, T_DROP2B + 0.02, T_CLOSE2)))
        elif T_LIFT2A <= t < T_REL:
            hub = lerp(grab_hub, HUB_UP - 6, eio(seg(t, T_LIFT2A, T_LIFT2B)))
            op = 0.05
            sw = wob(t, T_LIFT2A, 0.6, 3, 24) + wob(t, T_CARRY2B, 0.5, -5, 14)
        elif t >= T_REL:
            hub = HUB_UP - 6
            op = lerp(0.05, 0.9, eout(seg(t, T_REL, T_REL + 0.1)))
            x = CLAW_HOME + 6
    return dict(x=x, hub=hub, open=op, swing=sw)


def claw_svg(c):
    x, hub, op, sw = c["x"], c["hub"], c["open"], c["swing"]
    car_y = RAIL_Y
    o = []
    # carriage
    o.append(f'<rect x="{x-34:.1f}" y="{car_y-18:.1f}" width="68" height="30" rx="8" fill="url(#chrome)" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="{x-18:.1f}" cy="{car_y-18:.1f}" r="7" fill="#5a6274" stroke="{OL}" stroke-width="3"/><circle cx="{x+18:.1f}" cy="{car_y-18:.1f}" r="7" fill="#5a6274" stroke="{OL}" stroke-width="3"/>')
    L = hub - car_y
    o.append(f'<g transform="translate({x:.1f} {car_y+8:.1f}) rotate({sw:.2f})">')
    o.append(f'<line x1="0" y1="0" x2="0" y2="{L:.1f}" stroke="{OL}" stroke-width="9"/><line x1="0" y1="0" x2="0" y2="{L:.1f}" stroke="#c8ccd6" stroke-width="4"/>')
    o.append(f'<g transform="translate(0 {L:.1f})">')
    # prongs (behind hub): left, right, centre
    for side in (-1, 1):
        a = side * (8 + 38 * op)
        o.append(f'<g transform="rotate({-a:.1f} 0 26)"><path d="M{side*10} 24 C {side*26} 50 {side*30} 74 {side*12} 96 L {side*4} 90 C {side*18} 72 {side*14} 52 {side*2} 34Z" '
                 f'fill="url(#chrome)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/><circle cx="{side*12}" cy="96" r="6" fill="#ff5fa8" stroke="{OL}" stroke-width="3"/></g>')
    o.append(f'<path d="M-30 30 Q -32 0 0 0 Q 32 0 30 30Z" fill="url(#chrome)" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<rect x="-34" y="24" width="68" height="14" rx="6" fill="#ff5fa8" stroke="{OL}" stroke-width="4"/>'
             '<ellipse cx="-12" cy="10" rx="9" ry="4" fill="#fff" opacity="0.6"/>')
    o.append('</g></g>')
    return "".join(o)


def claw_tip(c):
    """world point under the hub where things hang (grip point)."""
    x, hub, sw = c["x"], c["hub"], c["swing"]
    L = hub - RAIL_Y + 60
    a = math.radians(sw)
    return x - L * math.sin(a), RAIL_Y + 8 + L * math.cos(a)


# ---------------------------------------------------------------- bear state
def bear_state(t):
    """x, y, rot, s, where ('in' glass / 'out' floor / 'held')"""
    c = claw_state(t)
    if t < T_CLOSE1:
        return dict(x=BEAR_X0, y=BEAR_Y0, rot=0, s=1.0, where="in", sq=(1, 1))
    if t < T_SLAM + 0.04:
        tx, ty = claw_tip(c)
        return dict(x=tx, y=min(BEAR_Y0, ty + 92), rot=c["swing"] * 0.6, s=1.0, where="in", sq=(1, 1))
    if t < T_HUG:
        c0 = claw_state(T_SLAM + 0.03)
        tx, ty = claw_tip(c0)
        x0, y0 = tx, ty + 92
        x1 = x0 + 10
        if t < T_BEARLAND:
            p = ein(seg(t, T_SLAM + 0.04, T_BEARLAND))
            return dict(x=lerp(x0, x1, p), y=lerp(y0, BEAR_Y0 + 4, p), rot=lerp(0, 20, p), s=1.0, where="in", sq=(1, 1))
        sq = squash(t, T_BEARLAND, 0.3, 0.25)
        y = BEAR_Y0 + 4 - 30 * math.sin(math.pi * seg(t, T_BEARLAND, T_BEARLAND + 0.3)) if t < T_BEARLAND + 0.3 else BEAR_Y0 + 4
        return dict(x=x1, y=y, rot=20, s=1.0, where="in", sq=sq, face="happy")
    # hugged by Grumpo
    g = g_state(t)
    if t < T_BEARDROP:
        rot = 0
        return dict(x=g["x"] + 92 * g["sx"], y=g["y"] + 52, rot=g["rot"] - 12, s=0.78, where=g.get("where", "out"), sq=(1, 1))
    p = ein(seg(t, T_BEARDROP, T_BEARFLOOR))
    g0 = g_state(T_BEARDROP)
    x = lerp(g0["x"] - 30, 380, p)
    y = lerp(g0["y"] + 44, G - 60, p)
    sq = squash(t, T_BEARFLOOR, 0.3, 0.3)
    return dict(x=x, y=y, rot=lerp(0, -70, p), s=0.9, where="out", sq=sq)


# ---------------------------------------------------------------- Grumpo
def g_base():
    return dict(x=330.0, y=GY, ex="grumpy", face=None, look=(1, 0), rot=0.0, sx=1.0, sy=1.0,
                hl=None, hr=None, red=0.0, hidden=False, where="out", back=False)


def grumpo_inside_x(t):
    if t < T_ERUPT0:
        return HOLE_C
    if t < T_HOP0:
        return HOLE_C
    if t < T_HOP1:
        return lerp(HOLE_C, 520, eio(seg(t, T_HOP0, T_HOP1)))
    if t < T_DODGE1A:
        return 520
    if t < T_DODGE2A:
        return lerp(520, 660, eio(seg(t, T_DODGE1A, T_DODGE1B)))
    if t < T_LIFT2A:
        return lerp(660, 470, eio(seg(t, T_DODGE2A, T_DODGE2B)))
    return 470


def g_state(t):
    g = g_base()
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        g["x"] = lerp(360, 450, p)
        g["rot"] = 16 * p
        g["face"] = "glare"
        g["look"] = (0.6, 0.6)
        g["hr"] = (lerp(400, 584, p), lerp(1500, 1540, p))
        return g
    if t < T_SQ:
        g["x"], g["rot"], g["face"], g["look"] = 450, 16, "glare", (1, 0)
        hx, hy = 584, 1540
        if t >= T_GL1:
            k = t - T_GL1
            g["face"] = "strain"
            g["x"] = 450 - 10 * seg(t, T_GL1, T_GL1 + 0.15) + 5 * math.sin(k * 40)
            g["rot"] = 16 - 10 * seg(t, T_GL1, T_GL1 + 0.15)
            hx = 584 - 6 * seg(t, T_GL1, T_GL1 + 0.15) + 4 * math.sin(k * 40)
        g["hr"] = (hx, hy)
        g["red"] = 0.15 * seg(t, T_GL1, T_SQ)
        return g
    if t < T_MOUTH:
        p = eout(seg(t, T_SQ, T_SQ + 0.25))
        g["x"] = lerp(440, 425, p)
        g["rot"] = lerp(6, -8, p)
        g["face"] = "catch"
        cp_ = coin_pos(t) or (g["x"], 1000)
        g["look"] = (cl((cp_[0] - g["x"]) / 120, -1, 1), -1)
        g["hr"] = (g["x"] + 120, g["y"] - 30) if t < T_SQ + 0.3 else None
        return g
    if t < T_SPIT + 0.12:
        g["x"] = 425
        sx, sy = squash(t, T_MOUTH, 0.25, 0.2)
        g["sx"], g["sy"] = sx, sy
        g["face"] = "cheeks"
        g["look"] = (1, -0.4)
        g["rot"] = lerp(-8, 8, eio(seg(t, T_MOUTH + 0.1, T_SPIT)))
        if t >= T_SPIT:
            g["face"] = "spit"
            g["rot"] = 8 - 10 * seg(t, T_SPIT, T_SPIT + 0.08)
        return g
    if t < T_WALK0:
        g["x"] = 425
        g["face"] = "glare" if t < T_SLOT else "smug"
        if t >= T_SLOT:
            g["face"] = None
            g["ex"] = "smug"
        g["look"] = (1, -0.3)
        return g
    # walk to panel and play
    if t < T_ANG0:
        p = eio(seg(t, T_WALK0, T_WALK1))
        g["x"] = lerp(425, 470, p)
        g["y"] = GY - 30 * math.sin(math.pi * p)
        g["face"] = "focus"
        g["look"] = (0.3, -1)
        stick = joy_tilt(t)
        g["hl"] = (JOY[0] + stick * 22, JOY[1] - 64)
        if t < T_WALK1:
            g["hl"] = (lerp(g["x"] - 80, JOY[0], p), lerp(g["y"] + 40, JOY[1] - 64, p))
        if T_GGLARE0 <= t < T_GGLARE1:
            g["face"], g["look"] = "glare", (1, 0)
            g["red"] = 0.2
        # button slap
        if T_BTN - 0.18 <= t < T_BTN + 0.25:
            p2 = seg(t, T_BTN - 0.18, T_BTN)
            hy = lerp(BTN[1] - 110, BTN[1] - 14, ein(p2)) if t < T_BTN else BTN[1] - 14 - 40 * seg(t, T_BTN, T_BTN + 0.25)
            g["hr"] = (BTN[0], hy)
            g["face"] = "focus"
        if T_BTN + 0.25 <= t < T_LIFT1A:
            g["hr"] = (BTN[0] + 10, BTN[1] - 60)
        if T_LIFT1A <= t < T_SLAM:
            k = t - T_LIFT1A
            g["face"] = "joy"
            g["y"] = GY - 34 * abs(math.sin(k * 11))
            g["hl"] = (g["x"] - 130, g["y"] - 120)
            g["hr"] = (g["x"] + 130, g["y"] - 120)
            g["look"] = (0.5, -1)
        if T_SLAM <= t < T_ANG0:
            g["face"] = "shock"
            g["look"] = (0.4, -1)
            g["hl"] = (g["x"] - 140, g["y"] - 90)
            g["hr"] = (g["x"] + 140, g["y"] - 90)
        return g
    if t < T_IDEA:
        k = t - T_ANG0
        g["x"] = 470 + 6 * math.sin(k * 50) * (1 if t < T_ANG1 - 0.3 else 0)
        g["red"] = 0.55 * seg(t, T_ANG0, T_ANG0 + 0.4)
        g["face"] = None
        g["ex"] = "angry"
        g["look"] = (1, 0)
        g["hl"] = (g["x"] - 150, g["y"] - 40 + 12 * math.sin(k * 30))
        g["hr"] = (g["x"] + 150, g["y"] - 40 - 12 * math.sin(k * 30))
        if t >= T_ANG1 - 0.3:
            g["red"] = 0.55 * (1 - seg(t, T_ANG1 - 0.3, T_ANG1))
            g["ex"] = "grumpy"
            g["look"] = (0.4, -1)
            g["hl"] = g["hr"] = None
        return g
    if t < T_DIVE0:
        g["x"] = 470
        g["face"] = None
        g["ex"] = "suspicious"
        g["look"] = (0.4, -1)
        if t >= T_IDEA + 0.3:
            g["look"] = (-0.8, 0.8)
        if t >= T_IDEA + 0.42:
            g["face"] = "evil"
            g["look"] = (-1, 0.6)
            g["y"] = GY + 10 * seg(t, T_IDEA + 0.42, T_DIVE0)
            g["sy"] = 1 - 0.1 * seg(t, T_IDEA + 0.42, T_DIVE0)
            g["sx"] = 1 + 0.06 * seg(t, T_IDEA + 0.42, T_DIVE0)
        return g
    if t < T_DIVE1:
        p = seg(t, T_DIVE0, T_DIVE1)
        x, y = arc(eio(p), (470, GY), (FLAP_C[0], FLAP_C[1] - 6), 120)
        g["x"], g["y"] = x, y
        g["rot"] = -70 * p
        g["face"] = "evil"
        g["look"] = (-1, 0.5)
        return g
    if t < T_GONE:
        g["x"], g["y"] = FLAP_C[0], FLAP_C[1] - 4
        g["back"] = True
        k = t - T_DIVE1
        g["rot"] = 10 * math.sin(k * 16)
        g["sx"], g["sy"] = 0.74 + 0.05 * math.sin(k * 32), 0.66 - 0.03 * math.sin(k * 32)
        if t >= T_PUSH:
            p = seg(t, T_PUSH, T_GONE)
            g["sx"], g["sy"] = lerp(0.74, 0.2, ein(p)), lerp(0.66, 0.2, ein(p))
            g["rot"] = 0
        return g
    if t < T_ERUPT0:
        g["hidden"] = True
        return g
    # inside the glass
    g["where"] = "in"
    gy_in = GY_IN
    if t < T_HOP0:
        p = eout(seg(t, T_ERUPT0, T_ERUPT1))
        g["x"] = HOLE_C
        g["y"] = lerp(1330, gy_in - 40, p) if t < T_ERUPT1 else gy_in - 40 + 40 * eio(seg(t, T_ERUPT1, T_HOP0))
        g["face"] = "joy"
        g["hl"] = (g["x"] - 140, g["y"] - 110)
        g["hr"] = (g["x"] + 140, g["y"] - 110)
        g["sx"], g["sy"] = squash(t, T_ERUPT1 + 0.1, 0.25, 0.15)
        return g
    if t < T_HUG:
        p = seg(t, T_HOP0, T_HOP1)
        g["x"] = grumpo_inside_x(t)
        g["y"] = gy_in - 70 * math.sin(math.pi * p) if t < T_HOP1 else gy_in
        g["face"] = None
        g["ex"] = "smug"
        g["look"] = (1, 0.5)
        if t >= T_HOP1:
            g["sx"], g["sy"] = squash(t, T_HOP1, 0.22, 0.15)
            g["hl"] = (lerp(g["x"] - 110, g["x"] + 62, seg(t, T_HOP1, T_HUG)), g["y"] + 100)
            g["hr"] = (lerp(g["x"] + 160, g["x"] + 130, seg(t, T_HOP1, T_HUG)), g["y"] + 40)
        return g
    if t < T_LOOKUP:
        g["x"], g["y"] = 520, gy_in
        g["face"] = None
        g["ex"] = "smug"
        g["look"] = (1, 0)
        g["hl"] = (g["x"] + 62, g["y"] + 100)
        g["hr"] = (g["x"] + 142, g["y"] + 44)
        if T_TAUNT0 <= t < T_TAUNT1:
            k = t - T_TAUNT0
            g["face"] = "taunt"
            g["look"] = (1, 0)
            g["rot"] = 7 * math.sin(k * 9)
        elif t >= T_TAUNT1:
            g["face"] = "bliss"
            g["face"] = None
            g["ex"] = "smug"
            g["look"] = (0, 0)
        return g
    # chase
    g["x"] = grumpo_inside_x(t)
    g["y"] = gy_in
    g["face"] = "shock"
    g["look"] = (0, -1)
    g["hl"] = (g["x"] + 62, g["y"] + 100)
    g["hr"] = (g["x"] + 142, g["y"] + 44)
    if T_DODGE1A <= t < T_DODGE1B or T_DODGE2A <= t < T_DODGE2B:
        p = seg(t, T_DODGE1A, T_DODGE1B) if t < T_DODGE1B else seg(t, T_DODGE2A, T_DODGE2B)
        g["y"] = gy_in - 50 * math.sin(math.pi * p)
        g["rot"] = (14 if t < T_DODGE1B else -14) * math.sin(math.pi * p)
    if T_DODGE1B <= t < T_DODGE2A or T_C4B <= t < T_BTN2 + 0.1:
        g["face"] = None
        g["ex"] = "smug"
        g["look"] = (0, -1)
    if T_BTN2 + 0.1 <= t < T_DROP2B:
        g["face"], g["look"] = "shock", (0, -1)
    if T_DROP2B <= t < T_REL:
        g["face"], g["look"] = "shock", (0, -1)
        g["sx"], g["sy"] = squash(t, T_DROP2B, 0.25, 0.22)
        c = claw_state(t)
        if t >= T_LIFT2A:
            tx, ty = claw_tip(c)
            g["x"] = tx
            g["y"] = ty + 82
            g["sy"] = 1.08
            g["sx"] = lerp(1.0, 0.9, seg(t, T_CARRY2A, T_CARRY2B))
            g["rot"] = c["swing"] * 0.8
            g["face"] = "shock"
        g["hl"] = (g["x"] + 62, g["y"] + 100)
        g["hr"] = (g["x"] + 142, g["y"] + 44)
    if T_REL <= t < T_OUT:
        p = ein(seg(t, T_REL, T_FALLEND))
        c0 = claw_state(T_REL - 0.01)
        tx, ty = claw_tip(c0)
        y0 = ty + 82
        g["x"] = tx
        g["y"] = lerp(y0, 1420, p)
        g["sx"], g["sy"] = 0.9, 1.1
        g["rot"] = 0
        g["face"] = "shock"
        g["look"] = (0, -1)
        g["hl"] = (g["x"] + 62, g["y"] + 100)
        g["hr"] = (g["x"] + 142, g["y"] + 44)
        if t >= T_FALLEND:
            g["hidden"] = True
        return g
    if t >= T_OUT:
        g["where"] = "out"
        if t < T_ROLL1:
            p = seg(t, T_OUT, T_ROLL1)
            x, y = arc(eout(p), (FLAP_C[0], FLAP_C[1]), (470, GY), 60)
            g["x"], g["y"] = x, y
            g["rot"] = 360 * eout(p)
            g["face"] = "dizzy"
            g["sx"], g["sy"] = 0.8 + 0.2 * p, 0.8 + 0.2 * p
        else:
            g["x"], g["y"] = 470, GY
            g["sx"], g["sy"] = squash(t, T_ROLL1, 0.25, 0.2)
            g["face"] = "dizzy"
            g["rot"] = 6 * math.sin((t - T_ROLL1) * 6) * (1 - seg(t, T_ROLL1, T_DIZZY1))
        g["hl"] = (g["x"] + 62, g["y"] + 100)
        g["hr"] = (g["x"] + 142, g["y"] + 44)
        if t >= T_NLIFT0:
            p = eio(seg(t, T_NLIFT0, T_NLIFT1))
            nx = lerp(650, 540, p)
            g["x"] = lerp(470, nx, p)
            g["y"] = lerp(GY, NY - NR - GR + 22, p) + (wob(t, T_NLIFT1, 0.5, 8, 20))
            g["y"] += -10 * abs(math.sin((t - T_NLIFT1) * 5)) if t > T_NLIFT1 + 0.4 else 0
            g["rot"] = 0
            g["face"] = "shock" if t < T_NLIFT1 + 0.25 else "sulk"
            g["look"] = (0, 1) if t < T_BLUSH else (0.6, 1)
            if t >= T_BLUSH:
                g["face"] = "blush"
            if t >= T_BEARDROP:
                g["hl"] = (g["x"] - 140, g["y"] + 20)
                g["hr"] = (g["x"] + 140, g["y"] + 20)
            else:
                g["hl"] = (g["x"] + 62, g["y"] + 100)
                g["hr"] = (g["x"] + 142, g["y"] + 44)
            if t >= T_BLUSH:
                g["hl"] = (g["x"] - 60, g["y"] + 70)
                g["hr"] = (g["x"] + 60, g["y"] + 70)
        return g
    return g


def joy_tilt(t):
    """-1..1 stick tilt (x)."""
    v = 0.0
    if T_C1A <= t < T_C1B:
        v = 1.0
    if T_C2A <= t < T_C2B or T_C3A <= t < T_C3B:
        v = 1.0
    if T_C4A <= t < T_C4B or T_CARRY2A <= t < T_CARRY2B:
        v = -1.0
    if T_CARRY1A <= t < T_SLAM:
        v = -1.0
    return v


# ---------------------------------------------------------------- Nibbo
def n_base():
    return dict(x=880.0, y=NY, ex="happy", face=None, look=(-1, 0), rot=0.0, sx=1.0, sy=1.0,
                hands=None, hidden=False)


def n_state(t):
    n = n_base()
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        n["x"] = lerp(845, 735, p)
        n["rot"] = -18 * p
        n["face"] = "frown"
        n["look"] = (-1, 0.6)
        n["hands"] = [(lerp(800, 610, p), lerp(1500, 1532, p))]
        return n
    if t < T_SQ:
        n["x"], n["rot"], n["face"], n["look"] = 735, -18, "frown", (-1, 0)
        hx = 610
        if t >= T_GL1:
            k = t - T_GL1
            n["face"] = "grit"
            n["x"] = 735 + 12 * seg(t, T_GL1, T_GL1 + 0.15) - 5 * math.sin(k * 40)
            n["rot"] = -18 + 12 * seg(t, T_GL1, T_GL1 + 0.15)
            hx = 610 + 8 * seg(t, T_GL1, T_GL1 + 0.15) - 4 * math.sin(k * 40)
        n["hands"] = [(hx, 1532)]
        return n
    if t < T_BUMP - 0.3:
        p = eout(seg(t, T_SQ, T_SQ + 0.5))
        n["x"] = lerp(745, 905, p)
        n["rot"] = 360 * p
        n["face"] = "gasp"
        n["look"] = (-1, -1)
        n["sx"], n["sy"] = squash(t, T_SQ + 0.5, 0.25, 0.2)
        if t >= T_SQ + 0.5:
            n["rot"] = 0
            n["face"] = "gasp"
            n["look"] = (-1, -0.6 if t < T_SLOT else -0.2)
            if t > T_SLOT + 0.2:
                n["face"] = "frown"
        return n
    if t < T_NJUMP:
        # hip bump
        x = 905
        if t < T_BUMP:
            x = lerp(905, 960, eout(seg(t, T_BUMP - 0.3, T_BUMP - 0.12))) if t < T_BUMP - 0.12 else lerp(960, CAB_R + NR * 0.88, ein(seg(t, T_BUMP - 0.12, T_BUMP)))
            n["face"] = "sly"
            n["look"] = (-1, 0)
            n["rot"] = 20 * seg(t, T_BUMP - 0.3, T_BUMP - 0.12) if t < T_BUMP - 0.12 else lerp(20, -20, seg(t, T_BUMP - 0.12, T_BUMP))
        else:
            x = lerp(CAB_R + NR * 0.88, 905, eout(seg(t, T_BUMP, T_BUMP + 0.35)))
            n["sx"], n["sy"] = squash(t, T_BUMP, 0.25, -0.18)
            n["face"] = "laugh" if t < T_GGLARE0 + 0.1 else "innocent"
            n["rot"] = lerp(-20, 0, seg(t, T_BUMP, T_BUMP + 0.3))
            if t >= T_GGLARE1:
                n["face"] = "frown"
                n["look"] = (-1, -0.8)
            if t >= T_BTN + 0.3:
                n["face"] = "sly"
                n["look"] = (-1, -1)
        n["x"] = x
        return n
    if t < T_NWALK0:
        if t < T_SLAM:
            p = seg(t, T_NJUMP, T_SLAM)
            x, y = arc(eio(p), (905, NY), (CAB_R + NR * 0.72, 1060), 70)
            n["x"], n["y"] = x, y
            n["face"] = "grit"
            n["rot"] = -30 * p
        elif t < T_SLAM + 0.45:
            n["x"], n["y"] = CAB_R + NR * 0.66, 1060 + 40 * ein(seg(t, T_SLAM + 0.1, T_SLAM + 0.45))
            n["sx"], n["sy"] = 0.72, 1.12
            n["face"] = "squish"
        else:
            p = seg(t, T_SLAM + 0.45, T_SLAM + 0.75)
            n["x"] = lerp(CAB_R + NR * 0.72, 905, eout(p))
            n["y"] = lerp(1100, NY, ein(p))
            n["sx"], n["sy"] = squash(t, T_SLAM + 0.75, 0.25, 0.2)
            n["face"] = "laugh" if t < T_ANG0 + 0.3 else "innocent"
            if T_ANG0 + 0.3 <= t:
                n["y"] = NY - 6 * abs(math.sin(t * 5))
                n["face"] = "innocent"
            if t >= T_IDEA:
                n["face"] = "happy"
                n["look"] = (-1, 0.3)
            if t >= T_DIVE0:
                n["face"] = "gasp"
                n["look"] = (-1, 0.5)
        return n
    if t < T_SPOT:
        p = eio(seg(t, T_NWALK0, T_NWALK1))
        n["x"] = lerp(905, 650, p)
        n["y"] = NY - 30 * abs(math.sin(p * math.pi * 2))
        n["face"] = "happy"
        n["look"] = (-1, 0.4)
        if T_NWALK1 <= t < T_PUSH + 0.3:
            n["face"] = "sly"
            p2 = seg(t, T_PUSH - 0.18, T_PUSH)
            hx = lerp(560, 535, eback(p2)) if t < T_PUSH else 535
            n["hands"] = [(hx, 1440), (hx + 6, 1490)]
            n["rot"] = -10 * p2
            if t < T_PUSH - 0.18:
                n["hands"] = [(lerp(600, 560, seg(t, T_NWALK1, T_PUSH - 0.18)), 1440), (lerp(600, 566, seg(t, T_NWALK1, T_PUSH - 0.18)), 1490)]
        if t >= T_PUSH + 0.3:
            n["face"] = "laugh" if t < T_ERUPT0 else "gasp"
            n["look"] = (-1, -1)
        if t >= T_ERUPT0 + 0.3:
            n["face"] = "frown"
            n["look"] = (-1, -1)
        if t >= T_TAUNT0 + 0.2:
            n["face"] = "frown"
            n["look"] = (-1, -0.6)
            n["sx"], n["sy"] = 1.0, 1.0
        return n
    if t < T_NSLOT0:
        if t < T_NHOP0:
            n["x"] = 650
            n["face"] = "gasp"
            n["look"] = (1, 1)
            return n
        if t < T_NHOP1:
            p = seg(t, T_NHOP0, T_NHOP1)
            n["x"] = lerp(650, 880, eio(p))
            n["y"] = NY - 60 * math.sin(math.pi * p)
            n["face"] = "excited"
            n["look"] = (1, 1)
            return n
        n["x"] = 880
        n["face"] = "excited"
        n["look"] = (1, 1)
        if t >= T_PICK:
            n["face"] = "sly"
            n["look"] = (-1, -0.8)
            n["hands"] = [(n["x"] + 60, lerp(1540, 1420, eout(seg(t, T_PICK, T_PICK + 0.2))))]
        else:
            n["hands"] = [(lerp(n["x"] + 40, COIN_STOP[0], seg(t, T_NHOP1, T_PICK)), lerp(1480, 1546, seg(t, T_NHOP1, T_PICK)))]
        return n
    if t < T_NLIFT0:
        if t < T_NPAN0:
            p = seg(t, T_NSLOT0, T_NSLOT1)
            n["x"] = lerp(880, 850, eio(p))
            n["face"] = "sly"
            n["look"] = (-1, -0.6)
            hp = (lerp(n["x"] - 40, SLOT[0] + 4, eio(seg(t, T_NSLOT0, T_INS))), lerp(1420, SLOT[1], eio(seg(t, T_NSLOT0, T_INS))))
            n["hands"] = [hp]
            return n
        p = eio(seg(t, T_NPAN0, T_NPAN1))
        n["x"] = lerp(850, 650, p)
        n["y"] = NY - 30 * math.sin(math.pi * p)
        n["face"] = "excited"
        n["look"] = (-1, -1)
        stick = joy_tilt(t)
        n["hands"] = [(JOY[0] + stick * 22, JOY[1] - 64)]
        if T_BTN2 - 0.15 <= t < T_BTN2 + 0.3:
            p2 = seg(t, T_BTN2 - 0.15, T_BTN2)
            hy = lerp(BTN[1] - 100, BTN[1] - 14, ein(p2)) if t < T_BTN2 else BTN[1] - 14
            n["hands"].append((BTN[0], hy))
            n["face"] = "grit"
        if T_LIFT2A <= t < T_OUT:
            n["face"] = "excited"
            n["y"] = NY - 20 * abs(math.sin((t - T_LIFT2A) * 9))
        if T_FALLEND <= t < T_OUT:
            n["face"] = "gasp"
            n["look"] = (-1, 1)
            n["y"] = NY
            n["hands"] = None
        if t >= T_OUT:
            n["face"] = "gasp" if t < T_ROLL1 else "excited"
            n["look"] = (-1, 0.5)
            n["hands"] = None
        return n
    # lift Grumpo
    p = eio(seg(t, T_NLIFT0, T_NLIFT1))
    n["x"] = lerp(650, 540, p)
    n["face"] = "excited" if t < T_NLIFT1 else "laugh"
    n["look"] = (0, -1)
    if t >= T_NLIFT1:
        n["y"] = NY - 10 * abs(math.sin((t - T_NLIFT1) * 5)) if t > T_NLIFT1 + 0.4 else NY
        n["sx"], n["sy"] = squash(t, T_NLIFT1, 0.3, 0.18)
    g = g_state(t)
    n["hands"] = [(g["x"] - 70, g["y"] + 80), (g["x"] + 70, g["y"] + 80)] if t >= T_NLIFT0 + 0.1 else None
    if t >= T_WINK:
        n["face"] = "wink"
        n["look"] = (0, 0)
    return n


# ---------------------------------------------------------------- coins
COIN_STOP = (935.0, 1548.0)


def coin_pos(t):
    """the first coin (floor -> mouth -> slot)."""
    if t < T_SQ:
        x = 600 + (wob(t, T_GL1, 0.5, 4, 40) if t >= T_GL1 else 0)
        return x, 1540.0
    if t < T_MOUTH:
        g_mouth = (425 + 8, GY + 70)
        p = seg(t, T_SQ, T_MOUTH)
        x, y = arc(p, (600, 1540), g_mouth, 520)
        return x, y
    if t < T_SPIT:
        return None
    if t < T_SLOT:
        p = seg(t, T_SPIT, T_SLOT)
        return arc(p, (450, GY + 66), (SLOT[0], SLOT[1]), 140)
    return None


def coin2_pos(t):
    """coin that pops out of the coin return."""
    if t < T_COINOUT:
        return None
    if t < T_COINFLOOR:
        p = seg(t, T_COINOUT, T_COINFLOOR)
        x, y = arc(p, RET, (790.0, 1548.0), 80)
        return x, y, p * 8
    if t < T_COINSTOP:
        p = eout(seg(t, T_COINFLOOR, T_COINSTOP))
        x = lerp(790, COIN_STOP[0], p)
        return x, 1548.0, 0.0
    if t < T_PICK:
        return COIN_STOP[0], COIN_STOP[1], 0.0
    if t < T_INS:
        n = n_state(t)
        if n["hands"]:
            hx, hy = n["hands"][0]
            return hx, hy - 6, 0.0
        return None
    return None


# ---------------------------------------------------------------- machine
def lights_on(t):
    if t < T_ON:
        return 0.25
    if t < T_OFF:
        return 1.0
    if t < T_INS + 0.06:
        return lerp(1.0, 0.25, seg(t, T_OFF, T_OFF + 0.15))
    return 1.0


def led_value(t):
    if T_ON <= t < T_OFF:
        return str(max(0, 5 - int((t - T_ON) / 0.81)))
    if T_OFF <= t < T_ON2:
        return "0"
    if t < T_ON:
        return "0"
    if T_ON2 <= t < T_JACK:
        return str(max(1, 5 - int((t - T_ON2) / 0.81)))
    return "★"


def bulb_row(x0, x1, y, t, on, n=9, phase=0.0, jack=False):
    o = []
    for k in range(n):
        x = lerp(x0, x1, k / (n - 1))
        col = BULB_COLS[k % len(BULB_COLS)]
        lit = on > 0.5 and ((int(t * 8 + phase) + k) % 3 != 0)
        if jack:
            lit = (int(t * 16) + k) % 2 == 0
        if on < 0.5:
            lit = False
        if lit:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="22" fill="url(#glowy)"/>')
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{col if lit else mix_hex(col, "#221c2e", 0.6)}" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def machine_wobble(t):
    return damp(t, T_BUMP, 2.6, 3.2, 4.5) + damp(t, T_SLAM, -2.2, 3.2, 4.5) + damp(t, T_PUSH, 1.2, 4, 6) + \
        damp(t, T_ERUPT0, 1.0, 4, 6) + damp(t, T_OUT, 1.6, 4, 6) + damp(t, T_DROP2B, 0.8, 4, 6)


def machine_back(t, on):
    o = []
    # glow behind machine
    o.append(f'<ellipse cx="{MX}" cy="1100" rx="420" ry="520" fill="url(#glowp)" opacity="{0.5 + 0.5*on:.2f}"/>')
    # cabinet body
    o.append(f'<path d="M{CAB_L} {MARQ_Y1} H{CAB_R} V{G} H{CAB_L}Z" fill="url(#cab)" stroke="{OL}" stroke-width="7"/>')
    # marquee
    o.append(f'<path d="M{CAB_L-14} {MARQ_Y1} V{MARQ_Y0+30} Q {CAB_L-14} {MARQ_Y0} {CAB_L+20} {MARQ_Y0} H{CAB_R-20} Q {CAB_R+14} {MARQ_Y0} {CAB_R+14} {MARQ_Y0+30} V{MARQ_Y1}Z" '
             f'fill="#ff5fa8" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<rect x="{CAB_L+30}" y="{MARQ_Y0+26}" width="{CAB_R-CAB_L-60}" height="{MARQ_Y1-MARQ_Y0-46}" rx="20" fill="#2e1d58" stroke="{OL}" stroke-width="5"/>')
    # marquee icons (claw + heart + star) instead of words
    cx = MX
    yy = (MARQ_Y0 + MARQ_Y1) / 2 - 8
    o.append(heart(cx - 120, yy + 6, 1.3, 0.95))
    o.append(f'<g transform="translate({cx} {yy-10}) scale(0.55)"><line x1="0" y1="-30" x2="0" y2="0" stroke="#c8ccd6" stroke-width="8"/>'
             f'<path d="M-28 28 Q -30 0 0 0 Q 30 0 28 28Z" fill="#c8ccd6" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M-20 24 C -40 50 -36 70 -14 84 M20 24 C 40 50 36 70 14 84" fill="none" stroke="#c8ccd6" stroke-width="12" stroke-linecap="round"/></g>')
    o.append(f'<g transform="translate({cx+120} {yy+4}) scale(0.9)"><polygon points="0,-26 8,-8 27,-8 12,4 18,23 0,12 -18,23 -12,4 -27,-8 -8,-8" fill="#ffd23c" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')
    o.append(bulb_row(CAB_L + 4, CAB_R - 4, MARQ_Y0 + 8, t, on, 11, jack=t >= T_JACK))
    # glass interior
    o.append(f'<rect x="{GL_X0}" y="{GL_Y0}" width="{GL_X1-GL_X0}" height="{GL_Y1-GL_Y0}" fill="url(#inside)" opacity="{0.35+0.65*on:.2f}"/>')
    o.append(f'<rect x="{GL_X0}" y="{GL_Y0}" width="{GL_X1-GL_X0}" height="{GL_Y1-GL_Y0}" fill="url(#insideoff)" opacity="{1-on:.2f}"/>')
    # back wall pattern (stars)
    for k, (sx_, sy_) in enumerate([(410, 900), (700, 930), (560, 1000), (460, 1070), (720, 1060)]):
        o.append(f'<g transform="translate({sx_} {sy_}) scale(0.45)" opacity="{0.25+0.35*on:.2f}"><polygon points="0,-26 8,-8 27,-8 12,4 18,23 0,12 -18,23 -12,4 -27,-8 -8,-8" fill="#ff9fe0"/></g>')
    # inner light strip
    o.append(f'<rect x="{GL_X0+10}" y="{GL_Y0+4}" width="{GL_X1-GL_X0-20}" height="8" rx="4" fill="#fff6c8" opacity="{0.2+0.7*on:.2f}"/>')
    # rail
    o.append(f'<rect x="{GL_X0+6}" y="{RAIL_Y-24}" width="{GL_X1-GL_X0-12}" height="14" rx="6" fill="url(#chrome)" stroke="{OL}" stroke-width="4"/>')
    # drop hole (back part)
    o.append(f'<rect x="{HOLE_X0}" y="{HOLE_TOP}" width="{HOLE_X1-HOLE_X0}" height="{GL_Y1-HOLE_TOP}" fill="#1a1236" opacity="0.85"/>')
    o.append(pile_svg(PILE_BACK))
    return "".join(o)


def hole_front():
    return (f'<rect x="{HOLE_X0}" y="{HOLE_TOP}" width="{HOLE_X1-HOLE_X0}" height="{GL_Y1-HOLE_TOP}" fill="#bfefff" opacity="0.22" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{HOLE_X0} {HOLE_TOP} H{HOLE_X1}" stroke="#ffffff" stroke-width="5" opacity="0.8"/>'
            f'<path d="M{HOLE_X0+16} {HOLE_TOP+16} v70" stroke="#ffffff" stroke-width="6" opacity="0.45" stroke-linecap="round"/>'
            f'<g transform="translate({HOLE_C} {HOLE_TOP+50}) scale(0.9)"><path d="M0 26 L-20 0 H-8 V-24 H8 V0 H20Z" fill="#ffd23c" stroke="{OL}" stroke-width="4" stroke-linejoin="round" opacity="0.9"/></g>')


def glass_front(t, on):
    o = []
    o.append(f'<path d="M{GL_X0+30} {GL_Y0+20} L{GL_X0+90} {GL_Y0+20} L{GL_X0+10} {GL_Y0+180} L{GL_X0+10} {GL_Y0+80}Z" fill="#ffffff" opacity="0.18"/>')
    o.append(f'<path d="M{GL_X1-120} {GL_Y1-20} L{GL_X1-60} {GL_Y1-20} L{GL_X1-10} {GL_Y1-130} L{GL_X1-10} {GL_Y1-190}Z" fill="#ffffff" opacity="0.12"/>')
    # glass frame
    o.append(f'<rect x="{GL_X0}" y="{GL_Y0}" width="{GL_X1-GL_X0}" height="{GL_Y1-GL_Y0}" fill="none" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<rect x="{CAB_L}" y="{GL_Y0-8}" width="{GL_X0-CAB_L}" height="{GL_Y1-GL_Y0+16}" fill="url(#cabdark)" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{GL_X1}" y="{GL_Y0-8}" width="{CAB_R-GL_X1}" height="{GL_Y1-GL_Y0+16}" fill="url(#cabdark)" stroke="{OL}" stroke-width="5"/>')
    # side bulbs
    for k in range(6):
        y = GL_Y0 + 30 + k * 72
        col = BULB_COLS[(k + 2) % 6]
        lit = on > 0.5 and ((int(t * 8) + k) % 2 == 0)
        if t >= T_JACK:
            lit = (int(t * 16) + k) % 2 == 0
        for xx in ((CAB_L + GL_X0) / 2, (GL_X1 + CAB_R) / 2):
            if lit:
                o.append(f'<circle cx="{xx}" cy="{y}" r="18" fill="url(#glowy)"/>')
            o.append(f'<circle cx="{xx}" cy="{y}" r="7" fill="{col if lit else mix_hex(col, "#221c2e", 0.6)}" stroke="{OL}" stroke-width="2.5"/>')
    return "".join(o)


def panel(t, on):
    o = []
    o.append(f'<path d="M{CAB_L-24} {PAN_Y0+6} L{CAB_L-6} {PAN_Y0-12} H{CAB_R+6} L{CAB_R+24} {PAN_Y0+6} V{PAN_Y1} H{CAB_L-24}Z" fill="url(#panel)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M{CAB_L-2} {PAN_Y0-4} H{CAB_R+2}" stroke="#8a78d8" stroke-width="5"/>')
    # joystick
    tilt = joy_tilt(t) * 22
    jx, jy = JOY
    o.append(f'<ellipse cx="{jx}" cy="{jy+8}" rx="34" ry="12" fill="#1a1236" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<line x1="{jx}" y1="{jy+6}" x2="{jx+tilt:.1f}" y2="{jy-48}" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
             f'<line x1="{jx}" y1="{jy+6}" x2="{jx+tilt:.1f}" y2="{jy-48}" stroke="#c8ccd6" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<circle cx="{jx+tilt:.1f}" cy="{jy-56}" r="22" fill="#ff4a6a" stroke="{OL}" stroke-width="5"/><ellipse cx="{jx+tilt-7:.1f}" cy="{jy-63}" rx="7" ry="4" fill="#fff" opacity="0.7"/>')
    # button
    bx, by = BTN
    press = 0
    for tb in (T_BTN, T_BTN2):
        if tb <= t < tb + 0.2:
            press = 8
    o.append(f'<ellipse cx="{bx}" cy="{by+8}" rx="34" ry="14" fill="#1a1236" stroke="{OL}" stroke-width="4"/>'
             f'<ellipse cx="{bx}" cy="{by-6+press}" rx="28" ry="14" fill="#ff3a4a" stroke="{OL}" stroke-width="5"/>'
             f'<ellipse cx="{bx-8}" cy="{by-10+press}" rx="9" ry="4" fill="#fff" opacity="0.6"/>')
    if on > 0.5:
        o.append(f'<ellipse cx="{bx}" cy="{by-6+press}" rx="44" ry="24" fill="url(#glowy)" opacity="{0.4+0.3*math.sin(t*12):.2f}"/>')
    # LED timer
    lx, ly = LED
    o.append(f'<rect x="{lx-36}" y="{ly-26}" width="72" height="50" rx="8" fill="#120a1e" stroke="{OL}" stroke-width="5"/>')
    val = led_value(t)
    col = "#ff4a4a" if on > 0.5 else "#5a2a2a"
    if val == "★":
        o.append(f'<g transform="translate({lx} {ly-1}) scale(0.7)"><polygon points="0,-26 8,-8 27,-8 12,4 18,23 0,12 -18,23 -12,4 -27,-8 -8,-8" fill="{"#ffd23c" if int(t*8)%2 else "#ff9a3a"}"/></g>')
    else:
        o.append(f'<text x="{lx}" y="{ly+15}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="44" text-anchor="middle" fill="{col}">{val}</text>')
    return "".join(o)


def base(t, on, flap_ang):
    o = []
    # base front panel shading
    o.append(f'<rect x="{CAB_L}" y="{PAN_Y1}" width="{CAB_R-CAB_L}" height="{G-PAN_Y1}" fill="url(#cab)" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<path d="M{CAB_L+10} {G-28} H{CAB_R-10}" stroke="#a42c66" stroke-width="10"/>')
    for k in range(3):   # stripes
        o.append(f'<path d="M{CAB_L} {PAN_Y1+40+k*16} H{CAB_R}" stroke="#ffd6ea" stroke-width="5" opacity="0.55"/>')
    # coin slot
    sx_, sy_ = SLOT
    o.append(f'<rect x="{sx_-34}" y="{sy_-30}" width="68" height="60" rx="10" fill="#c8ccd6" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{sx_-5}" y="{sy_-20}" width="10" height="34" rx="3" fill="#120a1e"/>'
             f'<circle cx="{sx_+20}" cy="{sy_-16}" r="5" fill="{"#7dff8a" if on > 0.5 else "#ff4a4a"}" stroke="{OL}" stroke-width="2"/>')
    o.append(coin_svg(sx_ - 20, sy_ + 14, 0.45))
    # coin return
    rx_, ry_ = RET
    o.append(f'<rect x="{rx_-30}" y="{ry_-14}" width="60" height="40" rx="8" fill="#8a96a8" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{rx_-20}" y="{ry_-4}" width="40" height="22" rx="5" fill="#120a1e"/>')
    # prize flap
    x0, x1, y0, y1 = FLAP
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="20" fill="#c8ccd6" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{x0+8}" y="{y0+8}" width="{x1-x0-16}" height="{y1-y0-16}" rx="16" fill="#120a1e"/>')
    k = math.cos(math.radians(flap_ang))
    fh = (y1 - y0 - 16) * k
    if abs(fh) > 2:
        yy = y0 + 8 if fh > 0 else y0 + 8 + fh
        o.append(f'<rect x="{x0+8}" y="{yy:.1f}" width="{x1-x0-16}" height="{abs(fh):.1f}" rx="14" fill="{"#ff8cc4" if fh > 0 else "#c93a7e"}" stroke="{OL}" stroke-width="5"/>')
        if fh > 30:
            cyy = y0 + 8 + fh * 0.55
            o.append(f'<g transform="translate({(x0+x1)/2} {cyy:.1f}) scale(1 {k:.2f})"><path d="M-30 -6 h60" stroke="#a42c66" stroke-width="6" stroke-linecap="round"/>'
                     f'<path d="M0 22 L-20 -2 H-8 V-26 H8 V-2 H20Z" fill="#ffd23c" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')
    return "".join(o)


def flap_angle(t):
    a = 0.0
    if T_DIVE1 - 0.04 <= t < T_GONE + 0.7:
        a = 88 if t < T_GONE + 0.05 else 88 * math.cos((t - T_GONE - 0.05) * 14) * math.exp(-(t - T_GONE - 0.05) * 4)
        a = abs(a)
    if T_OUT - 0.02 <= t:
        k = t - T_OUT + 0.02
        a = -95 * (1 if k < 0.35 else math.exp(-(k - 0.35) * 5) * abs(math.cos((k - 0.35) * 12)))
    return a


# ---------------------------------------------------------------- background
def background(t, on):
    o = [f'<rect x="-800" y="-400" width="2700" height="{G+400}" fill="url(#wall)"/>']
    # neon stripes
    for k, (y, col) in enumerate([(820, "#ff5fa8"), (860, "#5ae8ff")]):
        fl = 0.75 + 0.25 * math.sin(t * 3 + k)
        o.append(f'<path d="M-800 {y} H1900" stroke="{col}" stroke-width="22" opacity="{0.18*fl:.2f}"/><path d="M-800 {y} H1900" stroke="{col}" stroke-width="6" opacity="{0.9*fl:.2f}"/>')
    # neon zig-zag lightning on wall + star
    o.append(f'<path d="M80 980 l40 -60 l-10 50 l50 -70" fill="none" stroke="#ffd23c" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity="0.85"/>')
    o.append(f'<g transform="translate(990 960) rotate({8*math.sin(t):.1f})"><polygon points="0,-40 12,-12 42,-12 18,6 27,36 0,18 -27,36 -18,6 -42,-12 -12,-12" fill="none" stroke="#5ae8ff" stroke-width="7" stroke-linejoin="round"/></g>')
    # background cabinets
    for (x, mir, scol) in [(60, 1, "#5ae8ff"), (1060, -1, "#7dff8a")]:
        o.append(f'<ellipse cx="{x}" cy="1180" rx="220" ry="300" fill="url(#glowc)" opacity="0.6"/>')
        o.append(f'<path d="M{x-120} {G} V1030 L{x-100} 960 H{x+100} L{x+120} 1030 V{G}Z" fill="#3a2c78" stroke="{OL}" stroke-width="6"/>')
        o.append(f'<rect x="{x-96}" y="1040" width="192" height="150" rx="14" fill="#120a1e" stroke="{OL}" stroke-width="5"/>')
        # screen content: simple bouncing shapes
        for kk in range(3):
            px = x - 60 + kk * 60
            py = 1110 + 30 * math.sin(t * 3 + kk + x)
            o.append(f'<rect x="{px-14:.0f}" y="{py-14:.0f}" width="28" height="28" rx="6" fill="{scol}" opacity="0.85"/>')
        o.append(f'<path d="M{x-130} 1210 H{x+130} V1260 H{x-130}Z" fill="#4b3a8c" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<circle cx="{x-40}" cy="1232" r="12" fill="#ff4a6a" stroke="{OL}" stroke-width="3"/><circle cx="{x+20}" cy="1232" r="12" fill="#ffd23c" stroke="{OL}" stroke-width="3"/>')
    # floor (carpet)
    o.append(f'<rect x="-800" y="{G}" width="2700" height="900" fill="url(#carpet)"/>')
    o.append(f'<path d="M-800 {G} H1900" stroke="{OL}" stroke-width="7"/>')
    rnd = random.Random(7)
    for k in range(60):
        x = rnd.uniform(-300, 1400)
        y = rnd.uniform(G + 40, G + 600)
        col = BULB_COLS[k % 6]
        kind = k % 3
        if kind == 0:
            o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(6,11):.0f}" fill="{col}" opacity="0.55"/>')
        elif kind == 1:
            o.append(f'<path d="M{x:.0f} {y:.0f} l16 -12 l-4 18" fill="none" stroke="{col}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>')
        else:
            o.append(f'<path d="M{x-10:.0f} {y:.0f} q10 -14 20 0 q10 14 20 0" fill="none" stroke="{col}" stroke-width="5" opacity="0.5" stroke-linecap="round"/>')
    return "".join(o)


# ---------------------------------------------------------------- character drawing
def draw_grumpo(ctx, g, t, shadow=True):
    if g.get("hidden"):
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    o = []
    if shadow and g["where"] == "out":
        k = cl(1 - (GY - y) / 400, 0.3, 1)
        o.append(f'<ellipse cx="{x:.1f}" cy="{G+6:.1f}" rx="{GR*0.95*k:.1f}" ry="{GR*0.18*k:.1f}" fill="url(#shadowe)"/>')
    if g.get("back"):
        o.append(g_back(ctx, x, y, GS, rot, g["sx"], g["sy"]))
        return "".join(o)
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g.get("red", 0.0), "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g.get("red", 0.0)))
    return "".join(o)


def g_back(ctx, x, y, s, rot, sx, sy):
    cid = ctx.uid("gb")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="130"/></clipPath>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">'
            f'<g clip-path="url(#{cid})"><rect x="-140" y="-140" width="280" height="280" fill="#6a41ba"/><circle cx="-16" cy="-18" r="130" fill="#9466e0"/></g>'
            f'<circle r="130" fill="none" stroke="#221c2e" stroke-width="8"/>'
            '<ellipse cx="-60" cy="-66" rx="28" ry="13" fill="#fff" opacity="0.42" transform="rotate(-38 -60 -66)"/>'
            '<path d="M-4 60 q4 40 0 70" stroke="#5b2fa6" stroke-width="7" fill="none" stroke-linecap="round"/></g>')


def g_arms(g):
    if g.get("hidden") or g.get("back"):
        return ""
    o = []
    gx, gy_ = g["x"], g["y"]
    for hp in (g["hl"], g["hr"]):
        if hp is None:
            continue
        sd = 1 if hp[0] > gx else -1
        if hp[1] < gy_ - 60:
            o.append(arm(gx + sd * GR * 0.72, gy_ - 46, hp[0], hp[1], INK, 12, -10))
        elif abs(hp[0] - gx) < 90:
            o.append(arm(gx + sd * GR * 0.8, gy_ + 40, hp[0], hp[1], INK, 12, 8))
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
    if y > NY - 80:
        o.append(f'<ellipse cx="{x:.1f}" cy="{G+6:.1f}" rx="{NR*0.9:.1f}" ry="{NR*0.17:.1f}" fill="url(#shadowe)"/>')
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex or "none", rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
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
CK = [(0.0, (610, 1290, 1.50)), (1.0, (590, 1300, 1.56)), (1.6, (590, 1230, 1.42)), (2.3, (600, 1250, 1.42)),
      (2.9, (630, 1215, 1.36)), (4.3, (630, 1210, 1.36)), (5.6, (600, 1200, 1.38)), (6.6, (620, 1215, 1.38)),
      (7.8, (620, 1260, 1.42)), (8.5, (560, 1280, 1.46)), (9.4, (580, 1300, 1.48)), (10.4, (590, 1220, 1.40)),
      (11.2, (580, 1120, 1.50)), (11.9, (590, 1130, 1.58)), (12.55, (600, 1150, 1.52)), (12.9, (680, 1220, 1.42)), (13.2, (720, 1250, 1.42)), (13.9, (630, 1180, 1.38)),
      (14.4, (580, 1110, 1.50)), (16.2, (570, 1100, 1.50)), (17.3, (580, 1200, 1.40)), (18.3, (560, 1260, 1.44)),
      (19.5, (560, 1230, 1.46)), (21.8, (560, 1225, 1.50))]
SHAKES = [(T_SLAP, 8, 0.2), (T_BUMP, 10, 0.3), (T_SLAM, 14, 0.35), (T_PUSH, 6, 0.2), (T_ERUPT0, 10, 0.3),
          (T_DROP2B, 8, 0.25), (T_OUT, 12, 0.3), (T_ROLL1, 6, 0.2), (T_NLIFT1, 5, 0.2), (T_FALLEND, 6, 0.3)]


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
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cx, cy, z = camera(t)
    on = lights_on(t)
    g = g_state(t)
    n = n_state(t)
    b = bear_state(t)
    c = claw_state(t)

    L = [background(t, on)]
    wb = machine_wobble(t)
    M = [machine_back(t, on)]
    inside = []
    if b["where"] == "in" and not (g["where"] == "in" and t >= T_HUG):
        inside.append(bear(b["x"], b["y"], b["s"], b["rot"], b.get("sq", (1, 1)), b.get("face", "happy")))
    if g["where"] == "in":
        inside.append(g_arms(g) if False else "")
        inside.append(draw_grumpo(ctx, g, t, shadow=False))
        if t >= T_HUG:
            inside.append(bear(b["x"], b["y"], b["s"], b["rot"], b.get("sq", (1, 1))))
        inside.append(g_arms(g))
    inside.append(pile_svg(PILE_FRONT))
    inside.append(flying_plush(t))
    inside.append(claw_svg(c))
    inside.append(hole_front())
    M.append(f'<g clip-path="url(#glassclip)">{"".join(inside)}</g>')
    M.append(glass_front(t, on))
    M.append(panel(t, on))
    M.append(base(t, on, flap_angle(t)))
    # stuck Grumpo (back view) in the flap
    if g.get("back") and not g.get("hidden"):
        if t >= T_PUSH:
            M.append(f'<g clip-path="url(#flapclip)">{draw_grumpo(ctx, g, t, shadow=False)}</g>')
        else:
            M.append(draw_grumpo(ctx, g, t, shadow=False))
        M.append(f'<rect x="{FLAP[0]}" y="{FLAP[2]}" width="{FLAP[1]-FLAP[0]}" height="{FLAP[3]-FLAP[2]}" rx="20" fill="none" stroke="#c8ccd6" stroke-width="10"/>'
                 f'<rect x="{FLAP[0]-5}" y="{FLAP[2]-5}" width="{FLAP[1]-FLAP[0]+10}" height="{FLAP[3]-FLAP[2]+10}" rx="24" fill="none" stroke="{OL}" stroke-width="5"/>')
    L.append(f'<ellipse cx="{MX}" cy="{G+10}" rx="270" ry="34" fill="url(#shadowe)"/>')
    L.append(f'<g transform="rotate({wb:.2f} {MX} {G})">{"".join(M)}</g>')

    # coins
    cp = coin_pos(t)
    if cp:
        spin = t * 18 if t >= T_SQ else 0
        big = 1.0 + 0.6 * seg(t, T_SQ, T_SQ + 0.15) * (1 - seg(t, T_MOUTH - 0.12, T_MOUTH)) if t < T_SPIT else 1.4
        L.append(coin_svg(cp[0], cp[1], big, spin))
        if T_SQ < t < T_MOUTH or T_SPIT < t < T_SLOT:
            L.append(f'<circle cx="{cp[0]:.1f}" cy="{cp[1]:.1f}" r="46" fill="url(#glowy)" opacity="0.7"/>')
        if t < T_SLAP + 0.1:
            L.append(glint(cp[0] + 16, cp[1] - 16, (t * 2.2) % 1, 0.9))
    c2 = coin2_pos(t)
    if c2:
        L.append(coin_svg(c2[0], c2[1], 1.0, c2[2] + (t * 14 if t < T_COINSTOP else 0)))
        if T_COINSTOP <= t < T_PICK:
            pp = ((t - T_COINSTOP) * 1.4) % 1
            L.append(glint(c2[0] + 14, c2[1] - 18, pp, 1.2))

    # characters outside
    if g["where"] == "out" and not g.get("back"):
        if t >= T_NLIFT0:
            L.append(draw_nibbo(ctx, n, t))
            L.append(draw_grumpo(ctx, g, t))
            L.append(g_arms(g))
            L.append(n_arms(n))
        else:
            L.append(draw_grumpo(ctx, g, t))
            L.append(g_arms(g))
            L.append(draw_nibbo(ctx, n, t))
            L.append(n_arms(n))
    else:
        L.append(draw_nibbo(ctx, n, t))
        L.append(n_arms(n))
    # bear on the floor (outside)
    if b["where"] == "out" and t >= T_BEARDROP:
        L.append(bear(b["x"], b["y"], b["s"], b["rot"], b.get("sq", (1, 1)), "x" if t >= T_BEARFLOOR else "happy"))
    elif b["where"] == "out" and t >= T_OUT:
        L.append(bear(b["x"], b["y"], b["s"], b["rot"]))
        L.append(g_arms(g))

    # FX
    fx = []
    if T_SLAP <= t < T_SLAP + 0.35:
        fx.append(impact(592, 1536, seg(t, T_SLAP, T_SLAP + 0.35)))
    if T_GL0 <= t < T_GL1:
        fx.append(zap(g["x"] + 60, n["x"] - 30, 1430, t, 1.0 - 0.6 * seg(t, T_GL1 - 0.1, T_GL1)))
    if T_GL1 <= t < T_SQ:
        fx.append(sweat(g["x"] - 80, g["y"] - 100, ((t - T_GL1) * 2) % 1))
        fx.append(sweat(n["x"] + 60, n["y"] - 80, ((t - T_GL1) * 2 + 0.5) % 1))
    if T_SQ <= t < T_SQ + 0.3:
        fx.append(impact(600, 1520, seg(t, T_SQ, T_SQ + 0.3), "#ffe27a"))
    if T_MOUTH <= t < T_MOUTH + 0.3:
        fx.append(star_twinkle(g["x"] + 70, g["y"] + 20, seg(t, T_MOUTH, T_MOUTH + 0.3)))
    if T_SLOT <= t < T_SLOT + 0.4:
        fx.append(star_twinkle(SLOT[0], SLOT[1] - 30, seg(t, T_SLOT, T_SLOT + 0.4)))
    if T_ON <= t < T_ON + 0.5:
        fx.append(symbol(MX, 760, "!", seg(t, T_ON, T_ON + 0.5), "#ffd23c") if False else "")
    if T_BUMP <= t < T_BUMP + 0.3:
        fx.append(impact(CAB_R + 6, 1440, seg(t, T_BUMP, T_BUMP + 0.3)))
    if T_GGLARE0 <= t < T_GGLARE1:
        fx.append(zap(g["x"] + 70, n["x"] - 40, 1430, t, 1.0))
    if T_BUMP + 0.3 <= t < T_GGLARE1 + 0.3:
        fx.append(symbol(n["x"] + 40, n["y"] - 150, "♪", seg(t, T_BUMP + 0.3, T_GGLARE1 + 0.3), "#5ae8ff"))
    if T_LIFT1A <= t < T_SLAM:
        for k in range(3):
            q = ((t - T_LIFT1A) * 1.3 + k / 3) % 1
            fx.append(heart(g["x"] - 60 + 60 * k, g["y"] - 150 - 100 * q, 0.9, 1 - q))
    if T_SLAM <= t < T_SLAM + 0.35:
        fx.append(impact(CAB_R + 4, 1060, seg(t, T_SLAM, T_SLAM + 0.35)))
    if T_SLAM + 0.05 <= t < T_SLAM + 0.8:
        fx.append(symbol(g["x"], g["y"] - 180, "!", seg(t, T_SLAM + 0.05, T_SLAM + 0.8)))
    if T_COINOUT <= t < T_COINOUT + 0.3:
        fx.append(star_twinkle(RET[0], RET[1], seg(t, T_COINOUT, T_COINOUT + 0.3)))
    if T_ANG0 + 0.2 <= t < T_ANG1 - 0.3:
        fx.append(motion_marks(g["x"] - 100, g["y"] - 120, 0.9, -1) + motion_marks(g["x"] + 100, g["y"] - 120, 0.9, 1))
    if T_ANG0 + 0.3 <= t < T_ANG1:
        fx.append(symbol(n["x"] + 50, n["y"] - 150, "♪", seg(t, T_ANG0 + 0.3, T_ANG1), "#5ae8ff"))
    if T_IDEA + 0.3 <= t < T_DIVE0:
        fx.append(symbol(g["x"] - 20, g["y"] - 175, "!", seg(t, T_IDEA + 0.3, T_DIVE0 + 0.1)))
    if T_DIVE1 <= t < T_PUSH:
        k = t - T_DIVE1
        fx.append(motion_marks(FLAP_C[0] - 80, FLAP_C[1] - 60, 0.8, -1) + motion_marks(FLAP_C[0] + 80, FLAP_C[1] - 60, 0.8, 1))
        if (int(k * 3) % 2) == 0:
            fx.append(f'<text x="{FLAP_C[0]:.0f}" y="{FLAP_C[1]-130:.0f}" font-family="DejaVu Sans" font-weight="bold" font-size="54" text-anchor="middle" fill="#ffffff" stroke="{OL}" stroke-width="6" paint-order="stroke">#@!</text>' if False else "")
    if T_DIVE1 + 0.35 <= t < T_PUSH - 0.1:
        fx.append(sweat(FLAP_C[0] + 70, FLAP_C[1] - 80, ((t - T_DIVE1) * 2) % 1))
    if T_PUSH <= t < T_PUSH + 0.3:
        fx.append(impact(FLAP_C[0] + 60, FLAP_C[1], seg(t, T_PUSH, T_PUSH + 0.3)))
    if T_ERUPT0 <= t < T_ERUPT0 + 0.35:
        fx.append(impact(HOLE_C, HOLE_TOP, seg(t, T_ERUPT0, T_ERUPT0 + 0.35)))
    if T_HUG <= t < T_HUG + 0.9:
        for k in range(2):
            q = ((t - T_HUG) * 1.6 + k / 2) % 1
            fx.append(heart(g["x"] - 30 + 70 * k, g["y"] - 150 - 80 * q, 0.8, 1 - q))
    if T_SPOT <= t < T_SPOT + 0.6:
        fx.append(symbol(n["x"] + 10, n["y"] - 150, "!", seg(t, T_SPOT, T_SPOT + 0.6)))
    if T_INS <= t < T_INS + 0.4:
        fx.append(star_twinkle(SLOT[0], SLOT[1] - 30, seg(t, T_INS, T_INS + 0.4)))
    if T_LOOKUP <= t < T_LOOKUP + 0.6:
        fx.append(symbol(g["x"] + 70, g["y"] - 160, "!", seg(t, T_LOOKUP, T_LOOKUP + 0.6)))
    if T_DROP2B <= t < T_DROP2B + 0.3:
        fx.append(impact(c["x"], GY_IN - GR - 10, seg(t, T_DROP2B, T_DROP2B + 0.3)))
    if T_ROLL1 <= t < T_DIZZY1 + 0.1:
        fx.append(stars_ring(g["x"], g["y"] - GR - 10, t, 70))
    if T_OUT <= t < T_OUT + 0.3:
        fx.append(impact(FLAP_C[0], FLAP_C[1], seg(t, T_OUT, T_OUT + 0.3)))
    if T_JACK <= t:
        for k in range(3):
            fx.append(star_twinkle(MX - 180 + 180 * k, 740 + 30 * (k % 2), seg(t, T_JACK + 0.12 * k, T_JACK + 0.7 + 0.12 * k)))
    if T_NLIFT1 <= t:
        for k in range(3):
            q = ((t - T_NLIFT1) * 0.9 + k / 3) % 1
            fx.append(heart(n["x"] + 130 + 30 * math.sin(q * 6 + k), n["y"] - 60 - 160 * q, 0.9, 1 - q))
    if T_WINK <= t:
        fx.append(star_twinkle(n["x"] + 70, n["y"] - 30, seg(t, T_WINK + 0.05, T_WINK + 0.6)))
    L.append("".join(fx))

    tr = f"translate(540 1250) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{EXTRA_DEFS}{"".join(ctx.defs)}</defs><rect width="{W}" height="{H}" fill="#1a1236"/>'
           f'<g transform="{tr}">{"".join(L)}</g><rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t, "Grumpo vs Nibbo:", "LAST COIN!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.7, 1.0); sfx(0.03, "whoosh", 0.6, 1.3)
    sfx(0.05, "shine", 0.4, 1.4)
    sfx(T_SLAP, "slap", 1.0, 0.95); sfx(T_SLAP + 0.03, "slap", 0.9, 1.25); sfx(T_SLAP + 0.02, "coin", 0.4, 1.2)
    sfx(T_GL0, "zap", 0.6, 1.1); sfx(T_GL0 + 0.05, "grumble", 0.6, 0.9)
    sfx(T_GL1, "strain", 0.8, 0.9); sfx(T_GL1 + 0.1, "strain", 0.6, 1.6)
    sfx(T_SQ, "cork_pop", 0.9, 1.3); sfx(T_SQ + 0.02, "zoom", 0.6, 1.5)
    sfx(T_SQ + 0.05, "yelp", 0.6, 1.7); sfx(T_SQ + 0.5, "thud", 0.6, 1.3)
    for k in range(5):
        sfx(T_SQ + 0.05 + k * 0.11, "tink", 0.25, 1.6 + 0.08 * k)
    sfx(T_SQ + 0.25, "gasp", 0.5, 0.9)
    sfx(T_MOUTH, "gulp", 0.8, 1.2); sfx(T_MOUTH + 0.02, "clank", 0.4, 1.6)
    sfx(T_SPIT - 0.08, "inhale", 0.4, 1.3); sfx(T_SPIT, "spit", 0.9, 1.0)
    sfx(T_SLOT, "coin", 1.0, 1.0); sfx(T_SLOT + 0.06, "coin_roll", 0.5, 1.3)
    sfx(T_ON, "ding", 0.8, 1.0); sfx(T_ON + 0.05, "jingle", 0.4, 1.2); sfx(T_ON + 0.1, "robot_beep", 0.5, 1.2)
    sfx(T_WALK0, "hop", 0.5, 1.0)
    sfx(T_C1A, "whirr", 0.7, 1.2)
    sfx(T_BUMP - 0.12, "whoosh", 0.5, 1.3); sfx(T_BUMP, "thud", 0.9, 1.0); sfx(T_BUMP + 0.02, "clank", 0.6, 0.9)
    sfx(T_BUMP + 0.05, "wobble", 0.7, 1.0); sfx(T_BUMP + 0.15, "laugh", 0.6, 1.7)
    sfx(T_GGLARE0, "zap", 0.5, 1.2); sfx(T_GGLARE0 + 0.05, "grumble", 0.7, 0.85)
    sfx(T_GGLARE0 + 0.15, "innocent_whistle", 0.6, 1.0)
    sfx(T_BTN, "click", 1.0, 0.8); sfx(T_BTN + 0.02, "blip", 0.5, 1.0)
    sfx(T_DROP1A, "slide_down", 0.6, 1.1); sfx(T_DROP1B, "clack", 0.6, 1.2); sfx(T_CLOSE1 - 0.08, "clank", 0.6, 1.4)
    sfx(T_LIFT1A, "whirr", 0.7, 1.0); sfx(T_LIFT1A + 0.1, "cheer", 0.6, 0.85)
    sfx(T_LIFT1A + 0.05, "hop", 0.5, 1.1); sfx(T_LIFT1A + 0.32, "hop", 0.5, 1.2)
    sfx(T_CARRY1A, "whirr", 0.6, 0.9)
    sfx(T_NJUMP, "hop", 0.7, 1.4); sfx(T_NJUMP + 0.03, "rise", 0.5, 1.3)
    sfx(T_SLAM, "splat", 0.9, 1.1); sfx(T_SLAM + 0.01, "thud", 1.1, 0.9); sfx(T_SLAM + 0.03, "clank", 0.8, 1.1)
    sfx(T_SLAM + 0.05, "clack", 0.7, 1.3); sfx(T_SLAM + 0.1, "gasp", 0.7, 0.9)
    sfx(T_COINOUT, "tink", 0.8, 1.3); sfx(T_COINFLOOR, "coin", 0.5, 1.4); sfx(T_COINFLOOR + 0.05, "coin_roll", 0.7, 1.2)
    sfx(T_BEARLAND, "boing", 0.7, 1.3); sfx(T_BEARLAND + 0.03, "plop", 0.6, 1.0)
    sfx(T_SLAM + 0.45, "squeak_slide", 0.6, 1.2); sfx(T_SLAM + 0.75, "plop", 0.6, 1.3)
    sfx(T_OFF, "power_off", 0.9, 1.0); sfx(T_OFF + 0.05, "blip_down", 0.5, 0.8)
    sfx(T_ANG0, "grumble", 1.0, 0.8); sfx(T_ANG0 + 0.3, "rumble", 0.5, 1.2); sfx(T_ANG0 + 0.5, "grumble", 0.8, 0.7)
    sfx(T_ANG0 + 0.4, "innocent_whistle", 0.6, 1.1)
    sfx(T_IDEA + 0.3, "alert", 0.5, 1.0); sfx(T_IDEA + 0.45, "sneak", 0.5, 1.0)
    sfx(T_DIVE0, "whoosh", 0.8, 0.9); sfx(T_DIVE1, "thud", 0.9, 0.9); sfx(T_DIVE1 + 0.02, "clank", 0.7, 0.8)
    sfx(T_DIVE1 + 0.05, "squish", 0.6, 0.9)
    for k in range(4):
        sfx(T_DIVE1 + 0.15 + k * 0.22, "mff", 0.5, 0.8 + 0.06 * k)
        sfx(T_DIVE1 + 0.2 + k * 0.22, "squeak", 0.25, 1.4)
    sfx(T_NWALK0, "hop", 0.4, 1.5); sfx(T_NWALK0 + 0.25, "hop", 0.4, 1.6)
    sfx(T_PUSH, "slap", 0.8, 1.3); sfx(T_PUSH + 0.02, "suck", 0.9, 1.0); sfx(T_PUSH + 0.05, "yelp", 0.6, 0.9)
    sfx(T_PUSH + 0.1, "flap", 0.6, 1.0)
    for k, tk in enumerate((10.3, 10.45, 10.58)):
        sfx(tk, "clank", 0.7, 0.8 + 0.15 * k); sfx(tk + 0.02, "bonk", 0.4, 1.0 + 0.1 * k)
    sfx(T_PUSH + 0.35, "laugh", 0.7, 1.6)
    sfx(T_ERUPT0, "poof", 0.9, 1.0); sfx(T_ERUPT0 + 0.02, "cork_pop", 0.8, 0.9); sfx(T_ERUPT0 + 0.05, "cheer", 0.5, 0.8)
    for k in range(5):
        sfx(T_ERUPT0 + 0.3 + k * 0.08, "plop", 0.35, 1.3 + 0.1 * k)
    sfx(T_HOP0, "hop", 0.6, 1.0); sfx(T_HOP1, "squish", 0.5, 1.1)
    sfx(T_HUG, "squeak", 0.6, 1.0); sfx(T_HUG + 0.05, "kiss", 0.4, 0.9)
    sfx(T_TAUNT0, "bleh", 0.8, 0.85); sfx(T_TAUNT0 + 0.45, "bleh", 0.6, 0.8)
    sfx(T_SPOT - 0.05, "shine", 0.6, 1.3); sfx(T_SPOT, "alert", 0.6, 1.3)
    sfx(T_NHOP0, "hop", 0.6, 1.5); sfx(T_NHOP1, "hop", 0.4, 1.6)
    sfx(T_PICK, "coin", 0.6, 1.3); sfx(T_SLY0, "sneak", 0.5, 1.3)
    sfx(T_INS, "coin", 1.0, 1.0); sfx(T_INS + 0.06, "coin_roll", 0.5, 1.3)
    sfx(T_ON2, "ding", 0.8, 1.0); sfx(T_ON2 + 0.05, "jingle", 0.4, 1.2); sfx(T_ON2 + 0.1, "robot_beep", 0.5, 1.2)
    sfx(T_LOOKUP, "gasp", 0.8, 0.85)
    sfx(T_C2A, "whirr", 0.7, 1.2)
    sfx(T_DODGE1A, "whoosh", 0.6, 1.1); sfx(T_DODGE1B, "squish", 0.4, 1.2); sfx(T_C3A, "whirr", 0.7, 1.3)
    sfx(T_DODGE2A, "whoosh", 0.6, 1.0); sfx(T_DODGE2B, "squish", 0.4, 1.1); sfx(T_C4A, "whirr", 0.8, 1.5)
    sfx(T_BTN2, "click", 1.0, 0.8); sfx(T_BTN2 + 0.02, "slide_down", 0.6, 1.3)
    sfx(T_DROP2B, "bonk", 1.1, 1.0); sfx(T_DROP2B + 0.02, "clank", 0.7, 1.0); sfx(T_CLOSE2 - 0.05, "clack", 0.7, 1.2)
    sfx(T_DROP2B + 0.05, "yelp", 0.6, 0.9)
    sfx(T_LIFT2A, "strain", 0.8, 0.7); sfx(T_LIFT2A + 0.02, "whirr", 0.8, 0.8); sfx(T_LIFT2A + 0.2, "creak", 0.6, 0.8)
    sfx(T_LIFT2A + 0.3, "cheer", 0.6, 1.4)
    sfx(T_CARRY2A, "whirr", 0.7, 0.85)
    sfx(T_REL, "clack", 0.8, 1.1); sfx(T_REL + 0.03, "fall_whistle", 0.6, 1.4)
    sfx(T_FALLEND, "thud", 0.9, 0.9)
    for k, tk in enumerate((17.62, 17.8, 17.96)):
        sfx(tk, "clank", 0.7, 1.1 - 0.12 * k); sfx(tk + 0.02, "bonk", 0.4, 1.2 - 0.1 * k)
    sfx(T_OUT, "door_slam", 0.7, 1.2); sfx(T_OUT + 0.02, "flap", 0.6, 1.0); sfx(T_OUT + 0.05, "whoosh", 0.6, 1.0)
    sfx(T_ROLL1, "thud", 0.9, 1.0); sfx(T_ROLL1 + 0.05, "boing", 0.5, 1.1)
    sfx(T_ROLL1 + 0.1, "tweet", 0.4, 1.2)
    sfx(T_ROLL1 + 0.1, "gasp", 0.5, 1.5)
    sfx(T_NLIFT0, "hop", 0.6, 1.4); sfx(T_NLIFT0 + 0.1, "strain", 0.6, 1.6); sfx(T_NLIFT1, "cheer", 0.9, 1.4)
    sfx(T_JACK, "ding", 0.8, 1.0); sfx(T_JACK + 0.15, "ding", 0.7, 1.25); sfx(T_JACK + 0.3, "ding", 0.7, 1.5)
    sfx(T_JACK + 0.05, "jingle", 0.7, 1.0); sfx(T_JACK + 0.2, "shine", 0.6, 1.0)
    sfx(T_BEARDROP + 0.02, "whoosh", 0.4, 1.4); sfx(T_BEARFLOOR, "squish", 0.7, 1.0); sfx(T_BEARFLOOR + 0.02, "squeak", 0.5, 0.8)
    sfx(T_NLIFT1 + 0.4, "laugh", 0.7, 1.6)
    sfx(T_BLUSH, "grumble", 0.5, 1.0); sfx(T_BLUSH + 0.3, "blip", 0.3, 1.8)
    sfx(T_WINK, "shine", 0.5, 1.5); sfx(T_WINK + 0.02, "blip", 0.4, 1.6)


if __name__ == "__main__":
    build_sfx()
    import json
    from sfx import SOUNDS  # noqa
    missing = sorted({e["name"] for e in EV if e["name"] not in SOUNDS})
    print(len(EV), "events", "DUR", DUR, "missing:", missing)
