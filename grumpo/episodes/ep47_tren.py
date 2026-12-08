"""Grumpo & Nibbo — Episode 47: Window Seat War (8-hour train ride, 60 fps).

One train row, ONE window seat. Structure L (time jumps in one place: the view outside changes
10 AM fields -> 1 PM mountains -> 4 PM sunset sea), clock badge on top.
  0. Both dive for the window seat at once, bonk mid-air: Grumpo lands in it, Nibbo bounces to the aisle seat.
  1. 10 AM: Grumpo enjoys the cows. Nibbo leans over to peek -> palm in the face. Nibbo fakes a yawn, 'falls asleep'
     on Grumpo's shoulder and sleep-rolls right over him; Grumpo squeezes out into the aisle seat. Wink.
  2. 1 PM: mountains. Grumpo pulls the roller blind down on Nibbo's view; up-down tug war, faster and faster;
     Grumpo lets go -> the blind SNAPS up, Nibbo (still holding it) is launched across the aisle into the luggage
     rack, suitcases tumble onto him. Grumpo slides into the window seat.
  3. 4 PM: a perfect sunset. Nibbo stretches thin, slips between Grumpo and the window and POPS wide -> both wedged,
     fight cloud... outside the sun sets, stars, night. Brakes. Cloud clears: they finally look out together:
     the train has arrived — the window shows a grey concrete wall with a sunset POSTER. Deflate. Glare. Facepalm.
Ending: the prize was worthless (they fought through the whole view).
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 21.6
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FLOOR = 1760
CUSH = 1430
WX, AX = 470.0, 760.0        # window seat / aisle seat centres
GY, NY = 1325.0, 1335.0
ARM_X = 615
SEATS = [(325, 610), (620, 905)]
VP = (1010, 1170)
WIN_X0, WIN_X1 = -80, 440
TAB_X = 250
TOWER = (1100, 1380)
N_FLOOR = (1240.0, FLOOR - 4 - NR)
AISLE = (925, 1095)

# ---------------------------------------------------------------- timeline
T_COL = 0.36
T_GLAND, T_NLAND = 0.66, 0.86
T_ZAP0, T_ZAP1 = 0.95, 1.55
T_ENJOY = 1.6
T_PEEK0, T_PEEK1 = 2.15, 2.55
T_PALM = 2.7
T_PUSHED = 3.15
T_IDEA = 3.4
T_YAWN0, T_YAWN1 = 3.7, 4.25
T_LEAN0, T_LEAN1 = 4.3, 4.85
T_SUSP = 4.6
T_ROLL0, T_ROLL1 = 5.2, 5.55
T_OOZE0, T_OOZE1 = 5.6, 6.05
T_WINK = 6.25
T_SKIP1 = 7.15             # 10 AM -> 1 PM
T_GLINT = 8.25
T_REACH0, T_REACH1 = 8.6, 8.95
BLIND_K = [(8.95, 0.0), (9.22, 1.0), (9.55, 0.0), (9.85, 1.0), (10.1, 0.0), (10.3, 1.0), (10.47, 0.0), (10.62, 1.0)]
T_NGRAB = 9.3
T_LETGO = 10.78
T_SNAP1 = 10.9
T_TOWER = 11.28
T_FLOOR = 11.48
T_SLIDE0, T_SLIDE1 = 11.4, 11.85
T_POPUP = 12.15
T_NGLARE = 12.45
T_SKIP2 = 12.7             # 1 PM -> 4 PM
T_NBACK0, T_NBACK1 = 12.85, 13.3
T_SLY = 13.95
T_SNEAK0, T_SNEAK1 = 14.15, 14.7
T_POP = 14.95
T_SHOVE = 15.3
T_CL0, T_CL1 = 15.5, 17.75
T_BRAKE = 17.5
T_STOP = 17.95
T_REVEAL = 18.05
T_Q = 18.5
T_DEFL = 19.0
T_TURN = 19.55
T_POINT = 19.95
T_FACEPALM = 20.45
T_CHIME = 20.7

CLOCKS = [(0.0, "10:00 AM"), (T_SKIP1 + 0.25, "1:00 PM"), (T_SKIP2 + 0.25, "4:00 PM"), (16.1, "5:00 PM"), (17.05, "6:00 PM")]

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


def kf(t, keys, ease=eio):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            p = ease(seg(t, t0, t1))
            return lerp(v0, v1, p)
    return keys[-1][1]


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


# ---------------------------------------------------------------- window geometry (left wall, perspective)
def top_y(x):
    return 800 + 100 * (x + 80) / 520


def bot_y(x):
    return 1480 - 120 * (x + 80) / 520


def wall_top(x):
    return 560 + 260 * (x + 800) / 1270


def wall_bot(x):
    return 2050 - 360 * (x + 800) / 1270


def bar_y(x, b):
    return lerp(top_y(x) + 18, bot_y(x) - 8, b)


def tab_pos(b):
    return TAB_X, bar_y(TAB_X, b) + 30


def blind_b(t):
    if t < BLIND_K[0][0]:
        return 0.0
    if t < T_LETGO:
        return kf(t, BLIND_K)
    if t < T_SNAP1:
        return 1 - ein(seg(t, T_LETGO, T_SNAP1))
    return 0.0


# ---------------------------------------------------------------- travel (speed 1, brakes at the end)
def travel(t):
    if t < T_BRAKE:
        return t
    u = min(t, T_STOP) - T_BRAKE
    D = T_STOP - T_BRAKE
    return T_BRAKE + u - u * u / (2 * D)


D_END = travel(DUR)

EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#0c0a20" stop-opacity="0"/><stop offset="1" stop-color="#0c0a20" stop-opacity="0.36"/></radialGradient>'
    '<linearGradient id="skyM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4aa2f0"/><stop offset="1" stop-color="#c9ecff"/></linearGradient>'
    '<linearGradient id="skyN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f7fe0"/><stop offset="1" stop-color="#a9dcff"/></linearGradient>'
    '<linearGradient id="skyS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a4aa8"/><stop offset="0.45" stop-color="#ff6f7e"/><stop offset="1" stop-color="#ffc35a"/></linearGradient>'
    '<linearGradient id="skyK" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1238"/><stop offset="1" stop-color="#2c3c7a"/></linearGradient>'
    '<linearGradient id="seaS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8a6a"/><stop offset="1" stop-color="#7a4a9a"/></linearGradient>'
    '<linearGradient id="seaK" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#24306a"/><stop offset="1" stop-color="#121a44"/></linearGradient>'
    '<radialGradient id="sunG"><stop offset="0.35" stop-color="#fff6c8" stop-opacity="0.95"/><stop offset="1" stop-color="#fff0a0" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="sunS"><stop offset="0.3" stop-color="#ffe08a" stop-opacity="0.9"/><stop offset="1" stop-color="#ff7a3a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="lampG"><stop offset="0" stop-color="#fff2c0" stop-opacity="0.85"/><stop offset="1" stop-color="#fff2c0" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="wallT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1e9d6"/><stop offset="1" stop-color="#ddd1b6"/></linearGradient>'
    '<linearGradient id="wallL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e4d8bd"/><stop offset="1" stop-color="#efe6d2"/></linearGradient>'
    '<linearGradient id="seatG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d6544a"/><stop offset="0.7" stop-color="#c2433b"/><stop offset="1" stop-color="#a8352f"/></linearGradient>'
    '<linearGradient id="floorG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5c6a7e"/><stop offset="1" stop-color="#465266"/></linearGradient>'
    '<linearGradient id="concrete" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9aa0ad"/><stop offset="1" stop-color="#7c8290"/></linearGradient>'
    f'<clipPath id="winC"><polygon points="{WIN_X0},{top_y(WIN_X0):.0f} {WIN_X1},{top_y(WIN_X1):.0f} {WIN_X1},{bot_y(WIN_X1):.0f} {WIN_X0},{bot_y(WIN_X0):.0f}"/></clipPath>'
    '<clipPath id="posterC"><rect x="-70" y="-50" width="140" height="100"/></clipPath>'
)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = GFILL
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
                 f'<path d="M-30 64 q30 24 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 '<ellipse cx="-66" cy="50" rx="16" ry="8" fill="#ff8fb0" opacity="0.6"/><ellipse cx="66" cy="50" rx="16" ry="8" fill="#ff8fb0" opacity="0.6"/>')
    elif kind == "laugh":
        o.append(cover + f'<path d="M-58 22 q20 -20 40 0 M18 22 q20 -20 40 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -30 Q -44 -40 -16 -26 M72 -30 Q 44 -40 16 -26" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-40 52 Q 0 {110 + 6*math.sin(t*40):.0f} 40 52Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<ellipse cx="0" cy="78" rx="16" ry="8" fill="#ff7a90"/>')
    elif kind == "evil":
        o.append(f'<path d="M-60 6 h44 v-18 h-44z M16 6 h44 v-18 h-44z" fill="{base}"/>'
                 f'<path d="M-78 -30 L -18 -2 M78 -30 L 18 -2" fill="none" stroke="{ink}" stroke-width="17" stroke-linecap="round"/>'
                 f'<path d="M-44 58 Q 0 96 44 58 Q 0 74 -44 58Z" fill="#fff" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M-20 64 v14 M0 66 v16 M20 64 v14" stroke="{ink}" stroke-width="3"/>')
    elif kind == "sad":
        o.append(f'<path d="M-72 -28 Q -46 -36 -16 -54 M16 -54 Q 46 -36 72 -28" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 84 q30 -24 60 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "excited":
        o.append(f'<path d="M-72 -44 Q -46 -66 -16 -50 M16 -50 Q 46 -66 72 -44" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-34 58 Q 0 100 34 58Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<ellipse cx="0" cy="80" rx="12" ry="6" fill="#ff7a90"/>')
    elif kind == "squish":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-72 -40 Q -40 -64 -8 -44 M8 -44 Q 40 -64 72 -40" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-24 78 q8 -10 16 0 t16 0 t16 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "smirk":
        o.append(f'<path d="M-60 16 h44 v-24 h-44z M16 16 h44 v-24 h-44z" fill="{base}"/>'
                 f'<path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-72 -30 Q -44 -20 -16 -8 M72 -30 Q 44 -20 16 -8" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-30 66 q34 22 64 -10" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*5:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*5:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*5:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*5:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    sleepy = f'<path d="M-21 -4 q7 6 14 0 M7 -4 q7 6 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "look":
        o.append(eyes + cheeks + f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "squish":
        o.append(f'<path d="M-22 -4 l12 -4 M22 -4 l-12 -4" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 + cheeks + f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(cheeks + closed + f'<path d="M-12 8 q12 20 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>')
    elif kind == "chill":
        o.append(cheeks + closed + f'<path d="M-10 10 q10 10 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "excited":
        o.append(eyes + cheeks + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>')
    elif kind == "push":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-10 14 h20" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "yawn":
        o.append(cheeks + sleepy + f'<ellipse cx="0" cy="15" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "sleep":
        o.append(cheeks + sleepy + f'<ellipse cx="0" cy="14" rx="4" ry="3" fill="#7a2a1a"/>')
    elif kind == "wink":
        o.append(cheeks + f'<path d="M-21 -4 q7 -8 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<ellipse cx="{14+lx*4:.1f}" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="{16+lx*4:.1f}" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M-10 10 q10 12 22 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "nervous":
        o.append(eyes + cheeks + f'<path d="M-12 14 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M26 -26 q8 13 0 18 q-8 -5 0 -18z" fill="#bfefff" stroke="#3a6a8a" stroke-width="2.5"/>')
    elif kind == "sad":
        o.append(eyes + cheeks + f'<path d="M-24 -16 l12 -5 M24 -16 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-9 17 q9 -8 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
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


def zap(x0, x1, y0, y1, t, op):
    if op <= 0:
        return ""
    rnd = random.Random(int(t * 30))
    pts = []
    n = 9
    for k in range(n + 1):
        x = lerp(x0, x1, k / n)
        yy = lerp(y0, y1, k / n) + (0 if k in (0, n) else rnd.uniform(-30, 30))
        pts.append(f"{x:.1f},{yy:.1f}")
    pl = " ".join(pts)
    return (f'<g opacity="{op:.2f}"><polyline points="{pl}" fill="none" stroke="{OL}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#fff36a" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/></g>')


def zzz(x, y, t, op=1.0):
    o = []
    for k in range(3):
        p = (t * 0.7 + k / 3) % 1
        xx = x + 40 * p + 8 * math.sin(p * 9)
        yy = y - 90 * p
        sz = 22 + 24 * p
        o.append(f'<text x="{xx:.0f}" y="{yy:.0f}" font-family="Fredoka" font-weight="700" font-size="{sz:.0f}" text-anchor="middle" '
                 f'fill="#ffffff" stroke="{OL}" stroke-width="6" paint-order="stroke" opacity="{op*min(1, (1-p)*2.2, p*6):.2f}">Z</text>')
    return "".join(o)


def sweat(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    yy = y + 40 * p
    return f'<path d="M{x:.0f} {yy:.0f} q{9*s:.0f} {14*s:.0f} 0 {22*s:.0f} q{-9*s:.0f} {-8*s:.0f} 0 {-22*s:.0f}z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p:.2f}"/>'


def fight_cloud(cx, cy, t, s=1.0, op=1.0):
    o = [f'<g opacity="{op:.2f}">']
    rnd = random.Random(int(t * 14))
    for k in range(10):
        a = k * 0.63 + t * 3
        r = 70 + 24 * math.sin(t * 9 + k)
        o.append(f'<circle cx="{cx + 150*s*math.cos(a):.1f}" cy="{cy + 80*s*math.sin(a*1.3):.1f}" r="{r*s:.1f}" fill="#f0eef6" stroke="#a9a3bd" stroke-width="5"/>')
    o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{185*s:.1f}" ry="{105*s:.1f}" fill="#f0eef6"/>')
    for k in range(5):
        px, py = cx + rnd.uniform(-160, 160) * s, cy + rnd.uniform(-80, 80) * s
        if k % 2 == 0:
            o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{32*s:.1f}" fill="{GFILL}" stroke="{OL}" stroke-width="5"/>')
        else:
            o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{26*s:.1f}" fill="{NB}" stroke="{NS}" stroke-width="5"/>')
    for k in range(2):
        o.append(star_twinkle(cx + rnd.uniform(-140, 140) * s, cy + rnd.uniform(-70, 70) * s, 0.5))
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- scenery inside the window
def pole(x, y0, y1):
    return (f'<rect x="{x-9:.0f}" y="{y0:.0f}" width="18" height="{y1-y0:.0f}" fill="#4a3a30"/>'
            f'<rect x="{x-34:.0f}" y="{y0+20:.0f}" width="68" height="10" fill="#4a3a30"/>')


def cow(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
            f'<rect x="-30" y="0" width="8" height="22" fill="{OL}"/><rect x="18" y="0" width="8" height="22" fill="{OL}"/>'
            f'<ellipse cx="0" cy="-4" rx="40" ry="22" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
            f'<ellipse cx="-10" cy="-10" rx="10" ry="8" fill="{OL}"/><ellipse cx="16" cy="0" rx="8" ry="6" fill="{OL}"/>'
            f'<ellipse cx="-44" cy="-16" rx="14" ry="12" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
            f'<ellipse cx="-50" cy="-10" rx="8" ry="5" fill="#ffb3c0"/><path d="M-48 -28 l-6 -8 M-38 -28 l4 -8" stroke="{OL}" stroke-width="4" stroke-linecap="round"/></g>')


def wrap(v, period, lo):
    return lo + (v - lo) % period


def scenery_morning(D):
    o = ['<rect x="-100" y="770" width="580" height="740" fill="url(#skyM)"/>']
    o.append('<circle cx="70" cy="900" r="110" fill="url(#sunG)"/><circle cx="70" cy="900" r="36" fill="#fffbe0"/>')
    for k, (ph, yy, s) in enumerate([(0, 1010, 0.32), (260, 1060, 0.26)]):
        o.append(cloud(wrap(ph - D * 25, 680, -160), yy, s))
    o.append('<path d="M-80 1190 Q 20 1130 120 1180 Q 220 1140 340 1185 Q 420 1150 500 1180 V1560 H-80Z" fill="#a8d9b4"/>')
    o.append('<rect x="-80" y="1215" width="580" height="345" fill="#8cc46f"/>')
    off = (D * 160) % 60
    for k in range(-2, 12):
        x = -80 + k * 60 - off
        o.append(f'<path d="M{x:.0f} 1230 L{x-60:.0f} 1560" stroke="#7ab35e" stroke-width="10"/>')
    for ph in (0, 310):
        o.append(cow(wrap(ph + 40 - D * 230, 720, -160), 1262, 0.9))
    for k in range(10):
        x = wrap(k * 70 - D * 700, 700, -120)
        o.append(f'<rect x="{x:.0f}" y="1320" width="12" height="70" fill="#a07448" stroke="{OL}" stroke-width="3"/>')
    o.append('<rect x="-80" y="1335" width="580" height="8" fill="#a07448"/><rect x="-80" y="1362" width="580" height="8" fill="#a07448"/>')
    o.append(pole(wrap(100 - D * 1500, 1000, -200), 770, 1560))
    return "".join(o)


def scenery_noon(D):
    o = ['<rect x="-100" y="770" width="580" height="740" fill="url(#skyN)"/>']
    o.append(cloud(wrap(200 - D * 20, 680, -160), 990, 0.3))
    for ph, h, w in [(0, 230, 200), (240, 300, 240), (480, 200, 190)]:
        x = wrap(ph - D * 45, 720, -220)
        o.append(f'<path d="M{x-w:.0f} 1250 L{x:.0f} {1250-h:.0f} L{x+w:.0f} 1250Z" fill="#8a8fb8" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<path d="M{x-w*0.3:.0f} {1250-h*0.7:.0f} L{x:.0f} {1250-h:.0f} L{x+w*0.3:.0f} {1250-h*0.7:.0f} L{x+w*0.12:.0f} {1250-h*0.62:.0f} L{x:.0f} {1250-h*0.72:.0f} L{x-w*0.14:.0f} {1250-h*0.6:.0f}Z" fill="#ffffff"/>')
    o.append('<rect x="-80" y="1245" width="580" height="320" fill="#6fae64"/>')
    for k in range(11):
        x = wrap(k * 62 - D * 420, 682, -120)
        y = 1300 + (k % 3) * 14
        o.append(f'<path d="M{x:.0f} {y-110:.0f} L{x+34:.0f} {y:.0f} L{x-34:.0f} {y:.0f}Z" fill="#2f7a4a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<rect x="{x-6:.0f}" y="{y:.0f}" width="12" height="16" fill="#6a4a30"/>')
    o.append('<rect x="-80" y="1400" width="580" height="160" fill="#5d9a56"/>')
    o.append(pole(wrap(300 - D * 1500, 1000, -200), 770, 1560))
    return "".join(o)


def scenery_sunset(D, dark):
    o = ['<rect x="-100" y="770" width="580" height="740" fill="url(#skyS)"/>']
    if dark > 0:
        o.append(f'<rect x="-100" y="770" width="580" height="740" fill="url(#skyK)" opacity="{dark:.2f}"/>')
    if dark > 0.45:
        op = seg(dark, 0.45, 0.8)
        rnd = random.Random(7)
        for k in range(18):
            x, y = rnd.uniform(-70, 440), rnd.uniform(800, 1150)
            o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(2,4.5):.1f}" fill="#fffbe0" opacity="{op*rnd.uniform(0.5,1):.2f}"/>')
        o.append(f'<g opacity="{seg(dark, 0.55, 0.9):.2f}"><circle cx="70" cy="900" r="34" fill="#fff8dc"/><circle cx="84" cy="891" r="30" fill="#1a2250"/></g>')
    sy = lerp(1135, 1290, eio(dark))
    o.append(f'<circle cx="200" cy="{sy:.0f}" r="150" fill="url(#sunS)" opacity="{1-dark:.2f}"/><circle cx="200" cy="{sy:.0f}" r="62" fill="#ffd25a" stroke="#ff8a3a" stroke-width="5"/>')
    o.append('<rect x="-80" y="1215" width="580" height="345" fill="url(#seaS)"/>')
    if dark > 0:
        o.append(f'<rect x="-80" y="1215" width="580" height="345" fill="url(#seaK)" opacity="{dark:.2f}"/>')
    for k in range(7):
        x = wrap(k * 80 - D * 90, 580, -80)
        y = 1235 + k * 22
        o.append(f'<path d="M{x:.0f} {y} h{40 + k*6}" stroke="#ffe2a0" stroke-width="5" stroke-linecap="round" opacity="{0.8*(1-dark):.2f}"/>')
    bx = wrap(120 - D * 60, 660, -140)
    boat_c = mix_hex("#4a2a5a", "#0a0e26", dark)
    o.append(f'<path d="M{bx-40:.0f} 1232 h80 l-12 16 h-56z" fill="{boat_c}"/><path d="M{bx:.0f} 1228 V1150 L{bx+34:.0f} 1222Z" fill="{boat_c}"/>')
    # near shore rocks + poles
    o.append(f'<path d="M-80 1470 Q 40 1440 160 1468 Q 260 1450 340 1470 Q 420 1452 500 1466 V1560 H-80Z" fill="{mix_hex("#7a4a5a", "#141a3a", dark)}"/>')
    o.append(pole(wrap(500 - D * 1500, 1000, -200), 770, 1560))
    return "".join(o)


def poster(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})">'
            f'<rect x="-82" y="-62" width="164" height="124" rx="6" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
            '<g clip-path="url(#posterC)"><rect x="-70" y="-50" width="140" height="100" fill="url(#skyS)"/>'
            '<circle cx="0" cy="8" r="22" fill="#ffd25a" stroke="#ff8a3a" stroke-width="3"/>'
            '<rect x="-70" y="10" width="140" height="40" fill="url(#seaS)"/>'
            '<path d="M-50 22 h30 M10 30 h40 M-30 40 h24" stroke="#ffe2a0" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M30 10 h26 l-6 7 h-16z M42 8 V-18 L56 8Z" fill="#4a2a5a"/></g>'
            f'<circle cx="-70" cy="-50" r="5" fill="#e83a2e" stroke="{OL}" stroke-width="2"/><circle cx="70" cy="-50" r="5" fill="#e83a2e" stroke="{OL}" stroke-width="2"/></g>')


def scenery_station(D):
    off = (D_END - D) * 900
    o = [f'<g transform="translate({off:.1f} 0)">']
    o.append('<rect x="-100" y="840" width="1400" height="720" fill="url(#concrete)"/>')
    for k in range(10):
        o.append(f'<path d="M{-100 + k*140} 840 V1560" stroke="#6e7482" stroke-width="5"/>')
    for yy in (1000, 1180, 1360):
        o.append(f'<path d="M-100 {yy} H1300" stroke="#6e7482" stroke-width="4"/>')
    o.append('<rect x="-100" y="1440" width="1400" height="120" fill="#5c6270"/><rect x="-100" y="1436" width="1400" height="14" fill="#ffd23a"/>')
    o.append(poster(215, 1150, 1.55))
    o.append('<path d="M330 860 h46 v20 h-46z" fill="#2a2e38"/><ellipse cx="353" cy="890" rx="60" ry="40" fill="url(#lampG)"/>')
    o.append('</g>')
    return "".join(o)


def scenery(t):
    D = travel(t)
    # phases: (start, end, fn)
    layers = []
    if t < T_SKIP1 + 0.5:
        layers.append((1.0 if t < T_SKIP1 + 0.25 else 1 - seg(t, T_SKIP1 + 0.25, T_SKIP1 + 0.5), scenery_morning(D)))
    if T_SKIP1 + 0.25 <= t < T_SKIP2 + 0.5:
        op = seg(t, T_SKIP1 + 0.25, T_SKIP1 + 0.5) if t < T_SKIP2 else (1.0 if t < T_SKIP2 + 0.25 else 1 - seg(t, T_SKIP2 + 0.25, T_SKIP2 + 0.5))
        layers.append((op, scenery_noon(D)))
    if t >= T_SKIP2 + 0.25:
        dark = eio(seg(t, T_CL0 + 0.2, 17.4))
        layers.append((seg(t, T_SKIP2 + 0.25, T_SKIP2 + 0.5), scenery_sunset(D, dark)))
    if t >= T_BRAKE - 0.15:
        layers.append((1.0, scenery_station(D)))
    o = ['<g clip-path="url(#winC)">']
    for op, svg in layers:
        o.append(f'<g opacity="{op:.2f}">{svg}</g>' if op < 0.999 else svg)
    # time-skip blur streaks
    for ts in (T_SKIP1, T_SKIP2):
        if ts <= t < ts + 0.5:
            q = seg(t, ts, ts + 0.5)
            k = math.sin(math.pi * q)
            o.append(f'<rect x="-100" y="770" width="580" height="740" fill="#ffffff" opacity="{0.55*k:.2f}"/>')
            rnd = random.Random(int(t * 60))
            for i in range(9):
                yy = rnd.uniform(820, 1460)
                xx = rnd.uniform(-80, 420)
                o.append(f'<path d="M{xx:.0f} {yy:.0f} h{rnd.uniform(80,200):.0f}" stroke="#ffffff" stroke-width="{rnd.uniform(4,10):.0f}" stroke-linecap="round" opacity="{0.9*k:.2f}"/>')
    # glass glare
    o.append(f'<path d="M0 1280 L160 880 M100 1400 L300 950" stroke="#ffffff" stroke-width="16" opacity="0.16" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- carriage
def carriage(t):
    o = []
    # back (far) interior + ceiling
    o.append('<rect x="-800" y="-200" width="3200" height="2600" fill="url(#wallT)"/>')
    vx, vy = VP
    # ceiling
    o.append(f'<path d="M-800 -200 H2400 V{wall_top(2400):.0f} L{vx} {vy-230} Z" fill="#d9cfb8"/>')
    o.append(f'<path d="M-700 {wall_top(-700):.0f} L{vx-60} {vy-200} H{vx+60} L2400 {wall_top(-700):.0f} V-200 H-700Z" fill="#e6dcc4" stroke="{OL}" stroke-width="5"/>')
    lamp_on = seg(t, 16.6, 17.2)
    for k in range(5):
        f = k / 5
        x0 = lerp(300, vx - 30, f ** 0.8)
        x1 = lerp(980, vx + 30, f ** 0.8)
        y = lerp(760, vy - 190, f ** 0.8)
        h = lerp(26, 6, f)
        o.append(f'<rect x="{x0:.0f}" y="{y:.0f}" width="{x1-x0:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="{mix_hex("#fff7da", "#fffbe8", lamp_on)}" stroke="{OL}" stroke-width="{4-2.5*f:.1f}"/>')
        if lamp_on > 0:
            o.append(f'<ellipse cx="{(x0+x1)/2:.0f}" cy="{y+h:.0f}" rx="{(x1-x0)*0.7:.0f}" ry="{60*(1-f)+10:.0f}" fill="url(#lampG)" opacity="{0.6*lamp_on:.2f}"/>')
    # far end door at vanishing point
    o.append(f'<rect x="{vx-70}" y="{vy-200}" width="140" height="270" fill="#c9bfa6" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{vx-42}" y="{vy-170}" width="84" height="240" rx="6" fill="#8a9bb0" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{vx-28}" y="{vy-150}" width="56" height="70" rx="6" fill="#bfe4ff" stroke="{OL}" stroke-width="3"/>')
    # aisle floor
    o.append(f'<path d="M925 {FLOOR} L{vx-46} {vy+70} L{vx+46} {vy+70} L1095 {FLOOR}Z" fill="#6c7890"/>')
    for k in range(7):
        f = k / 7
        y = lerp(FLOOR, vy + 70, f ** 0.7)
        xl = lerp(925, vx - 46, f ** 0.7)
        xr = lerp(1095, vx + 46, f ** 0.7)
        o.append(f'<path d="M{xl:.0f} {y:.0f} H{xr:.0f}" stroke="#5a657c" stroke-width="{5*(1-f)+1:.1f}"/>')
    # receding seat tops (rows behind ours) on the left of aisle
    for k in range(4):
        f = 0.82 - k * 0.18
        ylo = lerp(vy + 60, CUSH + 40, f)
        ytop = lerp(vy - 70, 1060, f)
        xl = lerp(vx - 50, 925, f)
        w = 70 * f + 20
        o.append(f'<rect x="{xl-w:.0f}" y="{ytop:.0f}" width="{w:.0f}" height="{ylo-ytop:.0f}" rx="{10*f+6:.0f}" fill="{mix_hex("#c2433b", "#d8b8a8", 1-f)}" stroke="{OL}" stroke-width="{2+3*f:.1f}"/>'
                 f'<rect x="{xl-w+4:.0f}" y="{ytop+4:.0f}" width="{w-8:.0f}" height="{(ylo-ytop)*0.16:.0f}" rx="5" fill="#f7f2e6" opacity="0.95"/>')
    # right wall (solid, no window) behind the luggage tower
    o.append(f'<path d="M2400 {wall_top(-700):.0f} L{vx+60} {vy-200} L{vx+60} {vy+70} L2400 2400Z" fill="url(#wallL)" stroke="{OL}" stroke-width="5"/>')
    # left wall with the big window
    o.append(f'<polygon points="-800,{wall_top(-800):.0f} 470,{wall_top(470):.0f} 470,{wall_bot(470):.0f} -800,{wall_bot(-800):.0f}" fill="url(#wallL)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M-800 {wall_top(-800)+150:.0f} L470 {wall_top(470)+75:.0f}" stroke="#c9b993" stroke-width="10"/>')
    o.append(f'<path d="M-800 {wall_bot(-800)-140:.0f} L470 {wall_bot(470)-70:.0f}" stroke="#c9b993" stroke-width="12"/>')
    # window frame (outer)
    pts = [(WIN_X0 - 26, top_y(WIN_X0) - 26), (WIN_X1 + 22, top_y(WIN_X1) - 22), (WIN_X1 + 22, bot_y(WIN_X1) + 22), (WIN_X0 - 26, bot_y(WIN_X0) + 26)]
    o.append('<polygon points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + f'" fill="#b8bcc6" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(scenery(t))
    o.append(f'<polygon points="{WIN_X0},{top_y(WIN_X0):.0f} {WIN_X1},{top_y(WIN_X1):.0f} {WIN_X1},{bot_y(WIN_X1):.0f} {WIN_X0},{bot_y(WIN_X0):.0f}" fill="none" stroke="{OL}" stroke-width="5"/>')
    # sill
    o.append(f'<polygon points="{WIN_X0-30},{bot_y(WIN_X0)+24:.0f} {WIN_X1+26},{bot_y(WIN_X1)+20:.0f} {WIN_X1+40},{bot_y(WIN_X1)+46:.0f} {WIN_X0-30},{bot_y(WIN_X0)+58:.0f}" fill="#d9dde6" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # floor
    o.append(f'<path d="M-800 {wall_bot(-800):.0f} L470 {wall_bot(470):.0f} L925 {FLOOR} V2400 H-800Z" fill="url(#floorG)"/>')
    o.append(f'<rect x="-800" y="{FLOOR}" width="3200" height="700" fill="url(#floorG)"/>')
    o.append(f'<path d="M-800 {FLOOR} H2400" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="925" y="{FLOOR}" width="170" height="700" fill="#6c7890"/>')
    return "".join(o)


def blind(t):
    b = blind_b(t)
    o = []
    if b > 0.01:
        ptsT = [(x, top_y(x) + 14) for x in (WIN_X0, WIN_X1)]
        ptsB = [(x, bar_y(x, b)) for x in (WIN_X1, WIN_X0)]
        poly = " ".join(f"{x:.0f},{y:.0f}" for x, y in ptsT + ptsB)
        o.append(f'<polygon points="{poly}" fill="#f0a64a" stroke="{OL}" stroke-width="4"/>')
        for k in range(1, 6):
            f = k / 6 * b
            o.append(f'<path d="M{WIN_X0} {lerp(top_y(WIN_X0)+14, bot_y(WIN_X0)-8, f):.0f} L{WIN_X1} {lerp(top_y(WIN_X1)+14, bot_y(WIN_X1)-8, f):.0f}" stroke="#d8803a" stroke-width="10"/>')
    # bottom bar + tab
    o.append(f'<path d="M{WIN_X0-6} {bar_y(WIN_X0, b):.0f} L{WIN_X1+6} {bar_y(WIN_X1, b):.0f}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M{WIN_X0-6} {bar_y(WIN_X0, b):.0f} L{WIN_X1+6} {bar_y(WIN_X1, b):.0f}" stroke="#e9ecf2" stroke-width="8" stroke-linecap="round"/>')
    tx, ty = tab_pos(b)
    o.append(f'<path d="M{tx} {ty-30:.0f} V{ty-12:.0f}" stroke="{OL}" stroke-width="5"/><circle cx="{tx}" cy="{ty:.0f}" r="13" fill="none" stroke="{OL}" stroke-width="9"/>'
             f'<circle cx="{tx}" cy="{ty:.0f}" r="13" fill="none" stroke="#ff8a3a" stroke-width="4"/>')
    # housing (roller box)
    spin = 0
    if T_LETGO <= t < T_SNAP1 + 0.4:
        spin = (t - T_LETGO) * 3000
    hp = [(WIN_X0 - 30, top_y(WIN_X0) - 30), (WIN_X1 + 26, top_y(WIN_X1) - 26), (WIN_X1 + 26, top_y(WIN_X1) + 16), (WIN_X0 - 30, top_y(WIN_X0) + 18)]
    o.append('<polygon points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in hp) + f'" fill="#e9ecf2" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    cx, cy = WIN_X1 + 2, top_y(WIN_X1) - 5
    o.append(f'<g transform="translate({cx:.0f} {cy:.0f}) rotate({spin:.0f})"><circle r="15" fill="#b8bcc6" stroke="{OL}" stroke-width="4"/><path d="M-10 0 H10 M0 -10 V10" stroke="{OL}" stroke-width="4"/></g>')
    return "".join(o)


def backrest(x0, x1):
    cx = (x0 + x1) / 2
    w = x1 - x0 - 20
    return (f'<rect x="{x0+10}" y="1010" width="{w}" height="450" rx="50" fill="url(#seatG)" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x0+42} 1150 V1400" stroke="#e8746a" stroke-width="12" stroke-linecap="round" opacity="0.6"/>'
            f'<rect x="{x0+34}" y="1022" width="{w-48}" height="84" rx="20" fill="#f7f2e6" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M{x0+50} 1090 H{x1-50}" stroke="#d8cfb8" stroke-width="5"/>'
            f'<path d="M{cx-36} 1062 h72" stroke="#d8cfb8" stroke-width="5" stroke-linecap="round"/>')


def cushion_front(x0, x1):
    return (f'<path d="M{x0+4} {CUSH+10} Q {(x0+x1)/2} {CUSH-6} {x1-4} {CUSH+10} L{x1-10} {CUSH+84} Q {(x0+x1)/2} {CUSH+98} {x0+10} {CUSH+84}Z" fill="#b13a33" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x0+24} {CUSH+18} Q {(x0+x1)/2} {CUSH+6} {x1-24} {CUSH+18}" fill="none" stroke="#e0665c" stroke-width="7" stroke-linecap="round"/>'
            f'<rect x="{x0+30}" y="{CUSH+94}" width="{x1-x0-60}" height="{FLOOR-CUSH-94}" fill="#2a2638" opacity="0.5"/>'
            f'<rect x="{x0+40}" y="{CUSH+90}" width="22" height="{FLOOR-CUSH-90}" fill="#8a93a8" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="{x1-62}" y="{CUSH+90}" width="22" height="{FLOOR-CUSH-90}" fill="#8a93a8" stroke="{OL}" stroke-width="4"/>')


def armrest(x):
    return (f'<rect x="{x-17}" y="1430" width="34" height="96" rx="8" fill="#5a4a48" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{x-26}" y="1408" width="52" height="34" rx="12" fill="#7a6460" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{x-19}" y="1413" width="38" height="8" rx="4" fill="#9a8480"/>')


def rack():
    """overhead luggage rack above our seats (with a backpack and a duffel)."""
    o = [f'<path d="M320 925 H930" stroke="{OL}" stroke-width="16" stroke-linecap="round"/><path d="M320 925 H930" stroke="#c7ccd6" stroke-width="8" stroke-linecap="round"/>',
         f'<path d="M335 880 H915" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M335 880 H915" stroke="#c7ccd6" stroke-width="5" stroke-linecap="round"/>']
    o.append(f'<path d="M390 918 V860 Q 390 830 422 830 H500 Q 530 830 530 860 V918Z" fill="#7a4fc4" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="410" y="862" width="100" height="40" rx="10" fill="#9466e0" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="700" y="850" width="160" height="68" rx="30" fill="#ffc22e" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M720 880 H840" stroke="#e0951a" stroke-width="7"/>')
    return "".join(o)


SUITS = [  # rest pos on tower (x, y, w, h, col), fall target (x, y, rot)
    ((1150, 1050, 150, 110, "#3a8fd8"), (1170, 1520, -24)),
    ((1300, 1060, 120, 120, "#ff6a5a"), (1300, 1545, 30)),
    ((1240, 1200, 150, 120, "#5fc06a"), (1240, 1470, 8)),
    ((1160, 1345, 110, 100, "#ffb02a"), None),
    ((1305, 1340, 110, 110, "#b07ad8"), None),
    ((1240, 1500, 220, 120, "#6a7488"), None),
]


def suitcase(x, y, w, h, col, rot=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<path d="M{-w*0.18:.0f} {-h/2-16:.0f} v-8 h{w*0.36:.0f} v8" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="{-w/2:.0f}" y="{-h/2:.0f}" width="{w}" height="{h}" rx="16" fill="{col}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{-w/2+16:.0f} {-h/2+12:.0f} V{h/2-12:.0f} M{w/2-16:.0f} {-h/2+12:.0f} V{h/2-12:.0f}" stroke="#ffffff" stroke-width="5" opacity="0.4"/>'
            f'<rect x="{-w*0.1:.0f}" y="{-h*0.12:.0f}" width="{w*0.2:.0f}" height="{h*0.24:.0f}" rx="4" fill="#e9ecf2" stroke="{OL}" stroke-width="3"/></g>')


def tower_back():
    x0, x1 = TOWER
    o = [f'<rect x="{x0}" y="980" width="{x1-x0}" height="{FLOOR-980}" fill="#cfc4aa" stroke="{OL}" stroke-width="5"/>']
    for y in (1120, 1410):
        o.append(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="16" fill="#9aa2b4" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def tower_front():
    x0, x1 = TOWER
    return (f'<rect x="{x0-12}" y="970" width="24" height="{FLOOR-970}" fill="#9aa2b4" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{x1-12}" y="970" width="24" height="{FLOOR-970}" fill="#9aa2b4" stroke="{OL}" stroke-width="5"/>')


def suitcases(t):
    o = []
    for k, (rest, fall) in enumerate(SUITS):
        x, y, w, h, col = rest
        rot = 0
        if fall and t >= T_TOWER:
            t0 = T_TOWER + 0.08 + k * 0.12
            p = seg(t, t0, t0 + 0.32)
            fx, fy, fr = fall
            x, y = lerp(x, fx, p), lerp(y, fy, ein(p))
            rot = fr * p
            if t > T_POPUP - 0.05:     # slide off when nibbo pops up
                q = eout(seg(t, T_POPUP - 0.05, T_POPUP + 0.35))
                x += (k - 1) * 90 * q
                y += 60 * q
                rot += (k - 1) * 30 * q
        elif not fall:
            x += wob(t, T_TOWER, 0.4, 5, 40)
        o.append(suitcase(x, y, w, h, col, rot))
    return "".join(o)


# ---------------------------------------------------------------- states
def g_state(t):
    g = dict(x=WX, y=GY, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), hl=None, hr=None, red=0.0)
    # dive + collision
    if t < T_GLAND:
        if t < T_COL:
            p = seg(t, 0, T_COL)
            g["x"], g["y"] = arc(p, (900, 1260), (600, 1180), 50)
            g["rot"] = -25
            g["ex"] = "angry"
            g["look"] = (-1, 0)
            g["sx"], g["sy"] = 1.1, 0.92
        else:
            p = seg(t, T_COL, T_GLAND)
            g["x"], g["y"] = lerp(600, WX, eio(p)), lerp(1180, GY, ein(p)) - 60 * math.sin(math.pi * p)
            g["rot"] = lerp(-25, 0, p) + 20 * math.sin(p * 9)
            g["face"] = "dizzy"
        return g
    if t < T_ENJOY:
        g["sx"], g["sy"] = squash(t, T_GLAND, 0.3, 0.2)
        g["face"] = "dizzy" if t < T_ZAP0 - 0.05 else "glare"
        if t >= T_ZAP0:
            g["rot"] = 6
        return g
    # 10 AM: enjoys the view, hands behind head
    if t < T_ROLL0:
        g["ex"], g["look"] = "smug", (-1, -0.1)
        g["rot"] = -4
        if T_PALM - 0.15 <= t < T_PUSHED + 0.2:
            q = seg(t, T_PALM - 0.15, T_PALM)
            nx = n_state(t)["x"]
            g["hr"] = (lerp(g["x"] + 110, nx - 40, q), lerp(g["y"] + 40, NY - 10, q))
            if t > T_PUSHED:
                r = seg(t, T_PUSHED, T_PUSHED + 0.2)
                g["hr"] = (lerp(nx - 40, g["x"] + 110, r), lerp(NY - 10, g["y"] + 40, r))
        if t >= T_SUSP:
            g["ex"], g["look"] = "suspicious", (1, 0)
            g["hl"], g["hr"] = None, None
        if t >= T_LEAN1:
            g["face"] = "glare"
            g["rot"] = 6
        return g
    # Nibbo rolls over him -> squeezed out to the aisle seat
    if t < T_OOZE0:
        p = seg(t, T_ROLL0, T_ROLL1)
        g["face"] = "squish"
        g["sx"], g["sy"] = lerp(1, 1.12, p), lerp(1, 0.84, p)
        g["y"] = GY + 20 * p
        return g
    if t < T_SKIP1:
        p = seg(t, T_OOZE0, T_OOZE1)
        g["x"] = lerp(WX, AX, eio(p))
        g["y"] = lerp(GY + 20, GY, p) - 50 * math.sin(math.pi * p)
        g["sx"], g["sy"] = lerp(1.12, 1, p) - 0.25 * math.sin(math.pi * p), lerp(0.84, 1, p) + 0.25 * math.sin(math.pi * p)
        g["face"] = "squish"
        if t >= T_OOZE1:
            a, b = squash(t, T_OOZE1, 0.3, 0.2)
            g["sx"], g["sy"] = a, b
            g["face"], g["ex"] = None, "shock"
            g["look"] = (-1, 0)
            if t >= T_WINK + 0.2:
                g["face"] = "glare"
                g["red"] = 0.0
        return g
    # 1 PM
    g["x"] = AX
    if t < T_REACH0:
        g["face"] = "glare"
        g["hl"], g["hr"] = (AX - 60, GY + 60), (AX + 60, GY + 60)   # arms crossed-ish
        if t >= T_GLINT:
            g["face"] = "evil"
            g["look"] = (-1, -0.6)
            g["ex"] = "none"
        return g
    if t < T_LETGO + 0.05:
        p = eio(seg(t, T_REACH0, T_REACH1))
        g["x"] = lerp(AX, 690, p)
        g["rot"] = lerp(0, -22, p)
        g["face"] = "evil"
        g["ex"] = "none"
        g["look"] = (-1, -0.3)
        tx, ty = tab_pos(blind_b(t))
        if t < T_REACH1:
            g["hl"] = (lerp(g["x"] - 100, tx + 12, p), lerp(GY, ty, p))
        else:
            g["hl"] = (tx + 12, ty + 6)
            if t >= T_NGRAB:
                g["face"] = "strain"
                g["rot"] = -22 + 3 * math.sin(t * 30)
        return g
    if t < T_SLIDE0:
        p = seg(t, T_LETGO, T_LETGO + 0.3)
        g["x"] = lerp(690, AX, eout(p))
        g["rot"] = lerp(-22, 4, eout(p))
        g["face"] = "laugh" if t > T_SNAP1 + 0.1 else "evil"
        g["ex"] = "none"
        return g
    if t < T_SKIP2 + 0.3:
        p = seg(t, T_SLIDE0, T_SLIDE1)
        g["x"] = lerp(AX, WX, eio(p))
        g["y"] = GY - 70 * math.sin(math.pi * p)
        g["rot"] = -10 * math.sin(math.pi * p)
        g["face"] = "laugh" if p < 0.5 else None
        g["ex"] = "smug"
        g["look"] = (-1, -0.1)
        if t >= T_SLIDE1:
            g["sx"], g["sy"] = squash(t, T_SLIDE1, 0.3, 0.15)
            g["rot"] = -4
        return g
    # 4 PM: sunset bliss
    g["x"] = WX
    if t < T_POP:
        g["face"] = "bliss"
        g["rot"] = -6 + 2 * math.sin(t * 2)
        return g
    if t < T_CL0:
        p = eout(seg(t, T_POP, T_POP + 0.18))
        g["x"] = lerp(WX, 600, p)
        g["sx"], g["sy"] = lerp(1, 0.86, p), lerp(1, 1.06, p)
        g["rot"] = lerp(-6, 8, p)
        g["face"] = "squish" if t < T_SHOVE else "strain"
        if t >= T_SHOVE:
            g["x"] = 600 - 30 * seg(t, T_SHOVE, T_SHOVE + 0.15) + 4 * math.sin(t * 40)
        return g
    if t < T_REVEAL:
        g["x"], g["hide"] = 560, True
        return g
    # reveal: wedged in the window seat with Nibbo on his head
    g["x"] = WX + 30
    g["y"] = GY + 6
    g["sx"], g["sy"] = squash(t, T_REVEAL, 0.3, 0.12)
    g["face"] = "excited"
    g["ex"] = "none"
    g["look"] = (-1, -0.1)
    if t >= T_Q:
        g["face"], g["ex"] = None, "shock"
    if t >= T_DEFL:
        p = eout(seg(t, T_DEFL, T_DEFL + 0.45))
        g["sy"] = lerp(1, 0.86, p)
        g["sx"] = lerp(1, 1.08, p)
        g["y"] = GY + 6 + 18 * p
        g["face"], g["ex"] = "sad", "none"
        g["look"] = (-0.6, 0.5)
    if t >= T_TURN:
        g["face"], g["ex"] = "glare", "none"
        g["rot"] = lerp(0, 8, seg(t, T_TURN, T_TURN + 0.3))
        g["look"] = (0.4, -1)
    if t >= T_FACEPALM:
        p = eio(seg(t, T_FACEPALM, T_FACEPALM + 0.2))
        g["face"] = "sad"
        g["hr"] = (lerp(g["x"] + 140, g["x"] + 20, p), lerp(g["y"] + 60, g["y"] + 6, p))
        g["rot"] = 8 - 4 * p
    return g


def n_state(t):
    n = dict(x=AX, y=NY, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0), hands=[])
    if t < T_NLAND:
        if t < T_COL:
            p = seg(t, 0, T_COL)
            n["x"], n["y"] = arc(p, (770, 1200), (550, 1150), 50)
            n["rot"] = -20
            n["face"] = "frown"
            n["look"] = (-1, 0)
        else:
            p = seg(t, T_COL, T_NLAND)
            n["x"], n["y"] = arc(p, (550, 1150), (AX, NY), 140)
            n["rot"] = 360 * eio(p)
            n["ex"] = "dizzy"
        return n
    if t < T_PEEK0:
        n["sx"], n["sy"] = squash(t, T_NLAND, 0.3, 0.25)
        n["ex"] = "dizzy" if t < T_ZAP0 - 0.05 else None
        if t >= T_ZAP0 - 0.05:
            n["face"] = "frown"
            n["look"] = (-1, 0)
        return n
    if t < T_IDEA:
        p = eio(seg(t, T_PEEK0, T_PEEK1))
        back = eout(seg(t, T_PALM, T_PUSHED))
        n["x"] = lerp(AX, 700, p) + (AX - 700) * back
        n["rot"] = lerp(0, -20, p) * (1 - back)
        n["face"] = "look"
        n["look"] = (-1, -0.3)
        if t >= T_PALM:
            n["face"] = "squish"
            n["sx"], n["sy"] = 0.9 + 0.1 * back, 1.06 - 0.06 * back
        if t >= T_PUSHED:
            n["face"] = "frown"
            n["sx"], n["sy"] = squash(t, T_PUSHED, 0.3, 0.15)
        return n
    if t < T_ROLL0:
        n["face"] = "sly"
        n["look"] = (-0.5, 0)
        if t >= T_YAWN0:
            p = seg(t, T_YAWN0, T_YAWN1)
            n["face"] = "yawn"
            s = math.sin(math.pi * p)
            n["sy"] = 1 + 0.08 * s
            n["hands"] = [(AX - 120 - 40 * s, NY - 20 - 50 * s), (AX + 120 + 40 * s, NY - 20 - 50 * s)]
        if t >= T_YAWN1:
            n["hands"] = []
            p = eio(seg(t, T_LEAN0, T_LEAN1))
            n["face"] = "sleep"
            n["x"] = lerp(AX, 690, p)
            n["rot"] = lerp(0, -32, p)
            n["y"] = NY - 30 * p
        return n
    if t < T_OOZE1:
        p = eio(seg(t, T_ROLL0, T_ROLL1))
        n["face"] = "sleep"
        n["x"], n["y"] = arc(p, (690, NY - 30), (560, GY - 40), 60)
        n["rot"] = lerp(-32, -100, p)
        if t >= T_OOZE0:
            q = eio(seg(t, T_OOZE0, T_OOZE1))
            n["x"], n["y"] = lerp(560, WX, q), lerp(GY - 40, NY, q)
            n["rot"] = lerp(-100, -360, q)
        return n
    if t < T_SKIP1 + 0.3:
        n["x"] = WX
        n["sx"], n["sy"] = squash(t, T_OOZE1, 0.3, 0.2)
        n["face"] = "sleep"
        if t >= T_WINK:
            n["face"] = "wink"
            n["look"] = (1, 0)
        if t >= T_WINK + 0.6:
            n["face"] = "chill"
            n["rot"] = -4
        return n
    # 1 PM: enjoys mountains, then blind war
    n["x"] = WX
    if t < T_NGRAB - 0.15:
        n["face"] = "excited"
        n["look"] = (-1, -0.2)
        n["rot"] = -6
        if t >= 9.0:
            n["face"] = "gasp"
        return n
    if t < T_LETGO:
        b = blind_b(t)
        tx, ty = tab_pos(b)
        p = seg(t, T_NGRAB - 0.15, T_NGRAB)
        n["hands"] = [(lerp(WX - 80, tx - 10, p), lerp(NY - 40, ty + 4, p))]
        n["face"] = "push"
        n["rot"] = -10 + 3 * math.sin(t * 34)
        n["y"] = NY - 30 * (1 - b)
        return n
    if t < T_SNAP1:
        b = blind_b(t)
        tx, ty = tab_pos(b)
        n["hands"] = [(tx - 6, ty + 6)]
        n["x"], n["y"] = tx + 70, ty + 100
        n["face"] = "gasp"
        n["rot"] = -30
        n["sx"], n["sy"] = 0.85, 1.2
        return n
    if t < T_TOWER:
        p = seg(t, T_SNAP1, T_TOWER)
        tx, ty = tab_pos(0)
        n["x"], n["y"] = arc(p, (tx + 70, ty + 100), (1215, 1250), 200)
        n["rot"] = 720 * p
        n["ex"] = "wow"
        return n
    if t < T_FLOOR:
        p = seg(t, T_TOWER, T_FLOOR)
        n["x"], n["y"] = lerp(1215, N_FLOOR[0], p), lerp(1250, N_FLOOR[1], ein(p))
        n["sx"], n["sy"] = 0.8, 1.15
        n["ex"] = "dizzy"
        return n
    if t < T_POPUP:
        n["x"], n["y"] = N_FLOOR
        n["ex"] = "dizzy"
        n["sx"], n["sy"] = squash(t, T_FLOOR, 0.3, 0.3)
        return n
    if t < T_NBACK0:
        p = eback(seg(t, T_POPUP, T_POPUP + 0.25))
        n["x"], n["y"] = N_FLOOR[0], N_FLOOR[1] - 30 * p
        n["ex"] = "dizzy"
        if t >= T_NGLARE:
            n["ex"], n["face"] = None, "frown"
            n["look"] = (-1, -0.2)
        return n
    if t < T_NBACK1:
        p = seg(t, T_NBACK0, T_NBACK1)
        n["x"], n["y"] = arc(p, (N_FLOOR[0], N_FLOOR[1] - 30), (AX, NY), 220)
        n["face"] = "frown"
        n["look"] = (-1, 0)
        return n
    # 4 PM: back in aisle seat, sneaks in
    if t < T_SNEAK0:
        n["sx"], n["sy"] = squash(t, T_NBACK1, 0.3, 0.2)
        n["face"] = "frown" if t < T_SLY else "sly"
        n["look"] = (-1, 0)
        return n
    if t < T_POP:
        p = eio(seg(t, T_SNEAK0, T_SNEAK1))
        n["x"], n["y"] = arc(p, (AX, NY), (345, NY - 10), 260)
        n["sx"], n["sy"] = lerp(1, 0.42, eout(seg(t, T_SNEAK0, T_SNEAK0 + 0.2))), lerp(1, 1.3, eout(seg(t, T_SNEAK0, T_SNEAK0 + 0.2)))
        n["face"] = "sly"
        n["rot"] = -10 * math.sin(math.pi * p)
        n["behind"] = 0.15 < p < 0.85
        return n
    if t < T_CL0:
        p = eback(seg(t, T_POP, T_POP + 0.18), 2.5)
        n["x"] = lerp(345, 390, p)
        n["y"] = NY - 10
        n["sx"], n["sy"] = lerp(0.42, 1, p), lerp(1.3, 1, p)
        n["face"] = "push"
        if t >= T_SHOVE:
            n["x"] = 390 - 12 * seg(t, T_SHOVE, T_SHOVE + 0.15) + 4 * math.sin(t * 40 + 1)
            n["sx"], n["sy"] = 0.82, 1.08
            n["face"] = "squish"
        return n
    if t < T_REVEAL:
        n["hide"] = True
        return n
    # on Grumpo's head
    n["x"] = WX + 20
    n["y"] = GY - GR - NR + 30
    n["sx"], n["sy"] = squash(t, T_REVEAL, 0.3, 0.2)
    n["face"] = "excited"
    n["look"] = (-1, 0)
    if t >= T_Q:
        n["face"] = "gasp"
    if t >= T_DEFL:
        p = eout(seg(t, T_DEFL, T_DEFL + 0.45))
        n["y"] += 30 * p
        n["sy"] = lerp(1, 0.86, p)
        n["sx"] = lerp(1, 1.08, p)
        n["face"] = "sad"
        n["look"] = (-0.6, 0.5)
    if t >= T_TURN + 0.25:
        n["face"] = "nervous"
        n["look"] = (0.6, 0.6)
    if t >= T_POINT:
        p = eio(seg(t, T_POINT, T_POINT + 0.25))
        n["hands"] = [(lerp(n["x"] - 80, 250, p), lerp(n["y"] + 40, 1180, p))]
        n["face"] = "nervous"
        n["look"] = (-1, 0.4)
        if t >= T_POINT + 0.3:
            n["face"] = "excited"
    if t >= T_FACEPALM + 0.3:
        n["face"] = "nervous"
        n["look"] = (0.5, 0.8)
    return n


# ---------------------------------------------------------------- draw helpers
def draw_grumpo(ctx, g, t):
    if g.get("hide"):
        return ""
    o = []
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, g["x"], g["y"], GS, ex, g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(g["x"], g["y"], GS, g["rot"], g["sx"], g["sy"], g["face"], t, g["look"]))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if n.get("hide"):
        return ""
    o = []
    ex = n["ex"] if n["face"] is None else "none"
    if ex is None:
        ex = "none"
    o.append(nibbo(ctx, n["x"], n["y"], NR, ex, rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"]))
    return "".join(o)


def g_arms(g):
    if g.get("hide"):
        return ""
    o = []
    gx, gy = g["x"], g["y"]
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        if hp[1] < gy - 60:
            o.append(arm(gx + side * GR * 0.72, gy - 46, hp[0], hp[1], INK, 12, -10))
        else:
            o.append(arm(gx + side * GR * 0.86, gy + 30, hp[0], hp[1], INK, 12, 14))
    for hp in (g["hl"], g["hr"]):
        if hp is not None:
            o.append(hand(hp[0], hp[1], GFILL, 17))
    return "".join(o)


def n_arms(n):
    if not n["hands"] or n.get("hide"):
        return ""
    o = []
    for (hx, hy) in n["hands"]:
        side = -1 if hx < n["x"] else 1
        o.append(arm(n["x"] + side * NR * 0.8, n["y"] + 10, hx, hy, NS, 9, -6 if hy < n["y"] else 10))
    for (hx, hy) in n["hands"]:
        o.append(hand(hx, hy, NB, 14))
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (600, 1250, 1.48)), (0.8, (540, 1270, 1.54)), (1.6, (520, 1280, 1.56)), (2.6, (540, 1285, 1.58)),
      (3.3, (520, 1280, 1.56)), (4.4, (540, 1280, 1.58)), (5.4, (520, 1275, 1.62)), (6.3, (525, 1280, 1.56)),
      (T_SKIP1, (500, 1270, 1.52)), (T_SKIP1 + 0.6, (430, 1250, 1.50)), (8.2, (470, 1265, 1.52)),
      (9.0, (440, 1240, 1.50)), (10.7, (440, 1230, 1.54)), (11.05, (620, 1220, 1.42)), (11.45, (990, 1300, 1.42)),
      (12.5, (1000, 1320, 1.46)), (T_SKIP2 + 0.4, (520, 1275, 1.52)), (13.5, (440, 1255, 1.52)), (14.2, (520, 1255, 1.50)),
      (15.0, (500, 1275, 1.58)), (T_BRAKE, (500, 1270, 1.54)), (T_REVEAL + 0.3, (430, 1215, 1.50)),
      (19.4, (440, 1210, 1.54)), (DUR, (445, 1205, 1.58))]
SHAKES = [(T_COL, 10, 0.25), (T_GLAND, 6, 0.2), (T_NLAND, 5, 0.2), (T_ROLL1, 5, 0.2), (T_OOZE1, 6, 0.2), (T_SNAP1, 8, 0.2),
          (T_TOWER, 14, 0.3), (T_FLOOR, 8, 0.25), (T_SLIDE1, 5, 0.2), (T_POP, 10, 0.25), (T_BRAKE + 0.2, 14, 0.5), (T_REVEAL, 6, 0.2)]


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
    if T_CL0 <= t < T_CL1:
        amp = max(amp, 4)
    rumble = 1.5 * math.sin(t * 17) if t < T_STOP else 0
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79) + rumble, z


def clock_val(t):
    val, bt = None, None
    for (tt, v) in CLOCKS:
        if t >= tt:
            val, bt = v, tt
    return val, bt


def tint(t):
    """warm sunset light, then blue night."""
    warm = seg(t, T_SKIP2 + 0.25, T_SKIP2 + 0.6) * (1 - seg(t, 16.0, 17.2))
    night = seg(t, 16.0, 17.2)
    o = ""
    if warm > 0:
        o += f'<rect width="{W}" height="{H}" fill="#ff8a3a" opacity="{0.13*warm:.3f}"/>'
    if night > 0:
        o += f'<rect width="{W}" height="{H}" fill="#2a3a8a" opacity="{0.16*night:.3f}"/>'
    return o


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g = g_state(t)
    n = n_state(t)
    L = [carriage(t)]
    L.append(blind(t))
    L.append(rack())
    L.append(tower_back())
    for x0, x1 in SEATS:
        L.append(backrest(x0, x1))
    # nibbo sneaking behind grumpo (arc over/behind) drawn before grumpo
    if n.get("behind"):
        L.append(draw_nibbo(ctx, n, t))
    L.append(draw_grumpo(ctx, g, t))
    if not n.get("behind") and not (T_FLOOR <= t < T_NBACK0):
        L.append(draw_nibbo(ctx, n, t))
    for x0, x1 in SEATS:
        L.append(cushion_front(x0, x1))
    L.append(armrest(SEATS[0][0] + 6))
    L.append(armrest(ARM_X))
    L.append(armrest(SEATS[1][1] - 4))
    # nibbo under the suitcase pile (aisle floor)
    if T_FLOOR <= t < T_NBACK0:
        L.append(draw_nibbo(ctx, n, t))
    L.append(suitcases(t))
    L.append(tower_front())
    L.append(g_arms(g))
    L.append(n_arms(n))

    # ---- FX
    L.append(impact(580, 1170, seg(t, T_COL, T_COL + 0.25)))
    if T_COL <= t < T_GLAND + 0.6:
        L.append(stars_ring(g["x"], g["y"] - 130, t, 80))
    if T_ZAP0 <= t < T_ZAP1:
        op = seg(t, T_ZAP0, T_ZAP0 + 0.1) * (1 - seg(t, T_ZAP1 - 0.15, T_ZAP1))
        L.append(zap(g["x"] + 60, n["x"] - 40, g["y"] + 10, n["y"], t, op))
    L.append(impact(n["x"] - 50, NY - 10, seg(t, T_PALM, T_PALM + 0.2), "#ffffff"))
    L.append(symbol(n["x"] + 10, n["y"] - 160, "!", seg(t, T_IDEA, T_IDEA + 0.55), "#ffb02a"))
    if T_LEAN1 - 0.2 <= t < T_ROLL1:
        L.append(zzz(n["x"] + 30, n["y"] - 110, t))
    L.append(symbol(g["x"] + 40, g["y"] - 170, "?", seg(t, T_SUSP, T_SUSP + 0.6), "#7a4fc4"))
    L.append(glint(TAB_X, tab_pos(0)[1], seg(t, T_GLINT, T_GLINT + 0.45), 1.1))
    if T_NGRAB <= t < T_LETGO:
        for k in range(2):
            p = ((t - T_NGRAB) * 2.4 + k / 2) % 1
            L.append(sweat(g["x"] + 80, g["y"] - 100, p))
            L.append(sweat(n["x"] + 60, n["y"] - 70, (p + 0.3) % 1, 0.8))
    if T_LETGO <= t < T_SNAP1 + 0.2:
        L.append(speed_lines(n["x"], n["y"] + 60, -80, 0.8))
    L.append(impact(WIN_X1 - 30, top_y(WIN_X1) + 10, seg(t, T_SNAP1, T_SNAP1 + 0.22)))
    if T_SNAP1 <= t < T_TOWER:
        L.append(speed_lines(n["x"] - 40, n["y"], 10, 0.8))
    L.append(impact(1225, 1230, seg(t, T_TOWER, T_TOWER + 0.28)))
    if T_POPUP <= t < T_NGLARE:
        L.append(stars_ring(n["x"], n["y"] - 120, t, 60))
    L.append(symbol(n["x"], n["y"] - 170, "!", seg(t, T_SLY, T_SLY + 0.5), "#ffb02a"))
    L.append(impact(n["x"] - 30, n["y"], seg(t, T_POP, T_POP + 0.22), "#ffffff"))
    if T_CL0 - 0.05 <= t < T_CL1 + 0.35:
        op = seg(t, T_CL0 - 0.05, T_CL0 + 0.1) * (1 - seg(t, T_CL1, T_CL1 + 0.35))
        lean = -40 * eout(seg(t, T_BRAKE, T_BRAKE + 0.3)) * (1 - seg(t, T_STOP, T_STOP + 0.3))
        L.append(fight_cloud(560 + lean, 1290, t, 1.0, op))
    if t >= T_Q:
        L.append(symbol(g["x"] + 120, g["y"] - 60, "?", seg(t, T_Q, T_Q + 0.6), "#7a4fc4"))
        L.append(symbol(n["x"] + 90, n["y"] - 110, "?", seg(t, T_Q + 0.08, T_Q + 0.68), "#ffb02a"))
    if t >= T_TURN + 0.1:
        L.append(zap(g["x"] + 20, n["x"] + 10, g["y"] - 40, n["y"] + 20, t, seg(t, T_TURN + 0.1, T_TURN + 0.2) * (1 - seg(t, T_POINT - 0.1, T_POINT))))
    if T_FACEPALM <= t:
        L.append(impact(g["x"] + 20, g["y"] + 6, seg(t, T_FACEPALM + 0.15, T_FACEPALM + 0.35), "#ffffff"))

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'{tint(t)}<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    val, bt = clock_val(t)
    return overlay(svg, hook_title(t + 0.12, "8-hour train ride:", "WINDOW SEAT WAR"),
                   counter(t, val, "", bump_t=bt, y=575))


def build_sfx():
    k = 0.0
    while k < T_STOP - 0.5:
        sfx(k, "train_run", 0.45, 1.0)
        k += 1.8
    sfx(0.0, "whoosh", 0.7, 1.2)
    sfx(0.05, "whoosh", 0.5, 1.5)
    sfx(T_COL, "bonk", 1.0, 0.9)
    sfx(T_COL + 0.02, "thud", 0.6, 1.0)
    sfx(T_GLAND, "plop", 0.8, 0.8)
    sfx(T_NLAND, "boing", 0.6, 1.4)
    sfx(T_ZAP0, "zip", 0.7, 1.4)
    sfx(T_ZAP0 + 0.3, "zip", 0.6, 1.6)
    sfx(T_ENJOY, "cool", 0.5, 1.0)
    sfx(T_PEEK0 + 0.1, "squeak_slide", 0.4, 1.3)
    sfx(T_PALM, "slap", 0.9, 1.0)
    sfx(T_PALM + 0.05, "squish", 0.6, 1.2)
    sfx(T_PUSHED, "boing", 0.5, 1.2)
    sfx(T_IDEA, "ding", 0.6, 1.3)
    sfx(T_YAWN0, "yawn", 0.8, 1.3)
    sfx(T_LEAN0 + 0.2, "snore", 0.5, 1.4)
    sfx(T_SUSP, "blip", 0.4, 0.9)
    sfx(T_ROLL0, "slide_down", 0.6, 1.0)
    sfx(T_ROLL1, "squish", 0.9, 0.8)
    sfx(T_OOZE0, "stretch", 0.7, 1.1)
    sfx(T_OOZE1 - 0.05, "cork_pop", 0.8, 1.0)
    sfx(T_OOZE1, "thud", 0.5, 1.1)
    sfx(T_WINK, "pop", 0.4, 1.6)
    sfx(T_WINK + 0.25, "grumble", 0.7, 0.9)
    sfx(T_SKIP1, "ffwd", 0.7, 1.0)
    sfx(T_SKIP1 + 0.25, "tick", 0.6, 1.0)
    sfx(T_GLINT, "shine", 0.6, 1.2)
    sfx(T_GLINT + 0.1, "sneak", 0.4, 1.2)
    for k, (tt, v) in enumerate(BLIND_K[1:]):
        sfx(tt - 0.12, "blind_pull", 0.8, 1.0 + 0.08 * k)
    sfx(T_NGRAB, "gasp", 0.5, 1.2)
    sfx(T_NGRAB + 0.3, "strain", 0.6, 1.2)
    sfx(T_LETGO - 0.02, "blind_snap", 1.0, 1.0)
    sfx(T_SNAP1, "bonk", 0.8, 1.3)
    sfx(T_SNAP1 + 0.02, "whoosh", 0.8, 1.0)
    sfx(T_TOWER, "crash_bush", 0.4, 1.0)
    sfx(T_TOWER, "thud", 1.0, 0.8)
    sfx(T_TOWER + 0.1, "clatter", 0.9, 0.9)
    for k in range(3):
        sfx(T_TOWER + 0.4 + k * 0.12, "box_knock", 0.8, 0.8 + 0.1 * k)
    sfx(T_SNAP1 + 0.15, "laugh", 0.7, 0.8)
    sfx(T_SLIDE0, "slide_up", 0.5, 1.0)
    sfx(T_SLIDE1, "plop", 0.6, 0.9)
    sfx(T_SLIDE1 + 0.1, "cool", 0.5, 1.0)
    sfx(T_POPUP, "pop", 0.7, 1.0)
    sfx(T_POPUP + 0.05, "clatter", 0.5, 1.2)
    sfx(T_NGLARE, "grumble", 0.4, 1.6)
    sfx(T_SKIP2, "ffwd", 0.7, 1.05)
    sfx(T_SKIP2 + 0.25, "tick", 0.6, 1.0)
    sfx(T_NBACK0, "hop", 0.6, 1.1)
    sfx(T_NBACK1, "plop", 0.5, 1.1)
    sfx(13.5, "wave", 0.35, 1.0)
    sfx(T_SLY, "sneak", 0.5, 1.3)
    sfx(T_SNEAK0, "stretch", 0.6, 1.4)
    sfx(T_SNEAK1, "squeak", 0.5, 1.5)
    sfx(T_POP, "cork_pop", 1.0, 0.9)
    sfx(T_POP + 0.02, "squish", 0.7, 1.0)
    sfx(T_SHOVE, "strain", 0.6, 0.9)
    k = T_CL0
    while k < T_CL1 - 0.3:
        sfx(k, "scuffle", 0.9, 1.0)
        k += 1.1
    sfx(16.1, "tick", 0.5, 1.1)
    sfx(17.05, "tick", 0.5, 1.2)
    sfx(T_BRAKE, "brake_squeal", 1.0, 1.0)
    sfx(T_BRAKE + 0.2, "thud", 0.7, 0.8)
    sfx(T_REVEAL, "poof", 0.6, 1.0)
    sfx(T_Q, "blip", 0.5, 1.2)
    sfx(T_Q + 0.08, "blip", 0.4, 1.5)
    sfx(T_DEFL, "deflate", 0.9, 0.9)
    sfx(T_TURN, "zip", 0.6, 1.2)
    sfx(T_POINT, "innocent_whistle", 0.5, 1.2)
    sfx(T_FACEPALM + 0.15, "slap", 0.8, 0.9)
    sfx(T_CHIME, "metro_chime", 0.8, 1.0)
    sfx(T_CHIME + 0.5, "metro_door", 0.6, 1.0)
