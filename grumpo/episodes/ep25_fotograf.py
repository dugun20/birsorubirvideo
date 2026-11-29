"""Grumpo & Nibbo — Episode 25: One Serious Photo (photo studio, reverse role, 60 fps).

A small photo studio: teal paper backdrop on a roller, two softboxes, an instant camera on a tripod with a
10-second-style self timer (countdown bubble 3-2-1 + blinking red LED), a cork board on the left wall,
a door with a round window, a prop trunk and a little bin.
Grumpo (red bow tie) wants ONE serious, dignified solo portrait. Every time the timer fires, Nibbo ruins it:
  1. Nibbo tiptoes behind him and pops up at the flash with bunny-ear fingers over Grumpo's head.
  2. Grumpo shoos him off; at the flash Nibbo slides in on the floor and reclines in front with a wink.
  3. Grumpo stuffs Nibbo into the prop trunk, locks it, drags it onto the spot and SITS on it. The trunk rattles,
     goes quiet... and at the exact flash the lid bursts open: Nibbo pops up 'ta-da', Grumpo is launched mid-air.
  4. Grumpo carries Nibbo to the door, throws him out, slams and locks it. The perfect solo photo finally comes out.
Each instant photo pops out of the camera, fills the screen, then gets pinned on the cork board.
Ending (make up): Grumpo holds his perfect photo... it is boring next to the three funny ones on the board, and
Nibbo's sad eyes are in the door window. He sighs, opens the door, waves Nibbo in and bins the solo photo.
Nibbo starts the timer and climbs onto the trunk; at the last second BOTH give each other bunny ears — the
final photo is the two of them laughing. Grumpo winks.
Structure: C reverse role (Grumpo wants, Nibbo blocks). Ending: they make up. No counter.
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 30.0
GS = 0.92
GR = 130 * GS
NR = 112
FLOOR = 1700
GY = FLOOR - GR
NY = FLOOR - NR
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

POSE = 880                    # Grumpo's photo spot
CAMX = 1230                   # tripod x
CAMG = 1345                   # where grumpo stands to press the button
BTN = (1270, 1428)            # shutter / timer button on top of the camera
TRX0 = 640                    # trunk start x
TRX1 = 880                    # trunk on the photo spot
TRX2 = 990  
POSE5 = 790                  # trunk after the kick
TRTOP = 1560                  # trunk body top
LIDTOP = TRTOP - 40
GSEAT = LIDTOP - GR * 0.95
NSEAT = LIDTOP - NR * 0.97
NIN = TRTOP + 85              # nibbo hidden inside trunk
DX = 210                      # door centre x
DTOP = 1250
WIN = (DX + 10, 1365, 52)     # round window in the door
BINX = 650
BOARD = (450, 1205, 240, 190)
SLOTS = [(388, 1196, -7), (452, 1214, 5), (517, 1194, -4)]
CARD_W = 62

T_PRESS = [0.15, 5.8, 12.0, 18.5, 25.6]
T_FLASH = [p + 2.4 for p in T_PRESS]
CAPS = [(880, 1460), (840, 1500), (880, 1330), (890, 1470), (890, 1430)]
CS = 560

# S3 timings
T_THROW0, T_THROW1 = 10.0, 10.35
T_SLAM = 10.62
T_LOCK = 10.78
T_DRAG0, T_DRAG1 = 10.85, 11.5
T_SIT0, T_SIT1 = 12.12, 12.55
T_RATTLE0, T_RATTLE1 = 12.6, 13.45
T_BURST = 14.36
T_LAUNCH = 14.36
T_GLAND = 15.2
T_GRAB = 16.05
T_KICK = 16.3
T_WALK0, T_WALK1 = 16.5, 17.0
T_DOOR0 = 17.0
T_TOSS0, T_TOSS1 = 17.15, 17.4
T_DSLAM = 17.45
T_DLOCK = 17.62
T_ZIP0, T_ZIP1 = 17.98, 18.32
# ending
T_HAND0, T_HAND1 = 22.4, 22.7
T_LOOKB = 22.95
T_LOOKD = 23.75
T_SIGH = 24.05
T_GO0, T_GO1 = 24.35, 24.8
T_OPEN = 24.85
T_WAVE = 25.0
T_BIN0, T_BIN1 = 25.1, 25.45
T_NZIP0, T_NZIP1 = 25.15, 25.45
T_G5_0, T_G5_1 = 25.5, 26.15
T_N5_0, T_N5_1 = 25.72, 26.15
T_EARS = 27.55
T_WINK = 29.25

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


def arc(p, a, b, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - h * 4 * p * (1 - p)


def squash(t, t0, d=0.28, a=0.2):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d) * (1 - k / d)
        return 1 + a * 0.7 * s, 1 - a * s
    return 1.0, 1.0


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


def hand(x, y, fill, stroke, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="5"/>'


def vfingers(x, y, fill, stroke, s=1.0, rot=0):
    """bunny-ear V fingers sticking up from a hand."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">']
    for dx in (-13, 13):
        o.append(f'<path d="M{dx*0.4:.1f} -6 L{dx:.1f} -46" stroke="{stroke}" stroke-width="17" stroke-linecap="round"/>'
                 f'<path d="M{dx*0.4:.1f} -6 L{dx:.1f} -46" stroke="{fill}" stroke-width="9" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def kf(t, keys):
    """piecewise eased interpolation of tuples."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


# ---------------------------------------------------------------- faces
def grumpo_extra(x, y, s, rot, sx, sy, kind, t, red=0.0):
    ink = mix_hex(INK, "#3a0505", red)
    base = mix_hex("#9466e0", "#ff6a52", red)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="28" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="28" fill="{base}"/>'
    if kind == "proud":       # eyes closed, chin up, satisfied
        o.append(cover + f'<path d="M-58 20 q20 -12 40 0 M18 20 q20 -12 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -36 Q -44 -40 -16 -26 M72 -36 Q 44 -40 16 -26" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-26 70 q26 12 52 -4" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "pleased":   # happy closed eyes + smile
        o.append(cover + f'<path d="M-58 24 q20 -24 40 0 M18 24 q20 -24 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -30 Q -44 -38 -16 -24 M72 -30 Q 44 -38 16 -24" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-34 60 Q 0 100 34 60" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<ellipse cx="-70" cy="52" rx="16" ry="9" fill="#ff8ab0" opacity="0.6"/><ellipse cx="70" cy="52" rx="16" ry="9" fill="#ff8ab0" opacity="0.6"/>')
    elif kind == "laugh":
        o.append(cover + f'<path d="M-56 22 q18 -22 36 0 M20 22 q18 -22 36 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -34 Q -44 -24 -16 -14 M72 -34 Q 44 -24 16 -14" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-40 52 Q 0 {112+8*abs(math.sin(t*22)):.0f} 40 52Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-32 56 h64" stroke="#ffffff" stroke-width="9"/>')
    elif kind == "worried":
        o.append(f'<path d="M-72 -28 Q -46 -36 -16 -54 M16 -54 Q 46 -36 72 -28" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-26 76 q8 -8 16 0 t16 0 t16 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 '<path d="M96 -40 q12 18 0 28 q-12 -10 0 -28z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3"/>')
    elif kind == "soft":      # guilty / softened
        o.append(f'<path d="M-72 -26 Q -46 -34 -16 -48 M16 -48 Q 46 -34 72 -26" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-22 76 q22 -10 44 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "flat":
        o.append(f'<path d="M-72 -28 Q -44 -22 -16 -16 M72 -28 Q 44 -22 16 -16" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-26 74 h52" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "twitch":
        tw = 6 * math.sin(t * 60)
        o.append(f'<path d="M-80 -40 L -20 {-6+tw:.1f} M80 -40 L 20 -6" fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="round"/>'
                 f'<path d="M-40 70 q10 -10 20 0 q10 10 20 0 q10 -10 20 0 q10 10 20 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="38" cy="16" rx="25" ry="28" fill="{base}"/>'
                 f'<path d="M20 20 q18 -16 36 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -34 Q -44 -40 -16 -24 M72 -24 Q 44 -20 16 -14" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 60 Q 4 96 36 56" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def nib_face(x, y, r, rot, sx, sy, kind, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    if kind == "sneak":
        o.append(eyes + f'<path d="M-10 13 q10 6 20 -2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-22 -16 h14 M8 -16 h14" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "sad":
        o.append(eyes + f'<path d="M-24 -16 l12 -5 M24 -16 l-12 -5" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-8 18 q8 -7 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M-20 4 q-4 10 0 14 q4 -4 0 -14z" fill="#9be6ff" stroke="#2a86cf" stroke-width="1.5"/>')
    elif kind == "whistle":
        o.append(eyes + f'<circle cx="6" cy="16" r="5" fill="none" stroke="{d}" stroke-width="4"/>'
                 f'<path d="M-22 -18 q7 -5 14 -2 M8 -20 q7 -3 14 2" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -3 q7 -8 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 10 q10 12 20 0" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "frown":
        o.append(eyes + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def bowtie(x, y, s, rot, sx, sy, wob=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f}) translate(0 108) rotate({wob:.1f})">'
            f'<path d="M0 0 L-46 -24 Q -54 0 -46 24Z M0 0 L46 -24 Q 54 0 46 24Z" fill="#e8243a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-38 -12 L-14 -2 M38 -12 L14 -2" stroke="#ff8a9a" stroke-width="5" stroke-linecap="round"/>'
            f'<rect x="-13" y="-14" width="26" height="28" rx="8" fill="#c01a2e" stroke="{OL}" stroke-width="6"/></g>')


# ---------------------------------------------------------------- props / room
def softbox(x, top, flip=1, t=0.0):
    hx = x
    o = [f'<path d="M{x} {top+60} V{FLOOR-4} M{x} {FLOOR-6} l-60 10 M{x} {FLOOR-6} l60 10 M{x} {FLOOR-6} l0 12" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>',
         f'<path d="M{x} {top+60} V{FLOOR-4} M{x} {FLOOR-6} l-60 10 M{x} {FLOOR-6} l60 10" stroke="#5a5470" stroke-width="5" stroke-linecap="round"/>',
         f'<g transform="translate({hx} {top}) rotate({-16*flip})">',
         f'<path d="M{-30*flip} 40 L{60*flip} -80 L{60*flip} 120 Z" fill="#2e2a3c" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>',
         f'<rect x="{min(50*flip, 80*flip)}" y="-86" width="30" height="212" rx="6" fill="#fffbe8" stroke="{OL}" stroke-width="6"/>',
         f'<circle cx="{-30*flip}" cy="40" r="14" fill="#5a5470" stroke="{OL}" stroke-width="5"/></g>',
         f'<ellipse cx="{x+90*flip}" cy="{top+30}" rx="120" ry="150" fill="#fff6d0" opacity="0.10"/>']
    return "".join(o)


def backdrop():
    x0, x1, y0 = 615, 1145, 1066
    o = ['<defs><linearGradient id="paper" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fc9c0"/><stop offset="0.75" stop-color="#9ee0d6"/><stop offset="1" stop-color="#b9ece4"/></linearGradient>'
         '<radialGradient id="pglow" cx="0.5" cy="0.62" r="0.6"><stop offset="0" stop-color="#ffffff" stop-opacity="0.35"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient></defs>',
         f'<path d="M{x0} {y0} H{x1} V{FLOOR} Q {x1+10} {FLOOR+50} {x1+30} {FLOOR+70} H{x0-30} Q {x0-10} {FLOOR+50} {x0} {FLOOR}Z" fill="url(#paper)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>',
         f'<path d="M{x0} {y0} H{x1} V{FLOOR} Q {x1+10} {FLOOR+50} {x1+30} {FLOOR+70} H{x0-30} Q {x0-10} {FLOOR+50} {x0} {FLOOR}Z" fill="url(#pglow)"/>',
         f'<path d="M{x0+30} {y0+20} V{FLOOR-40}" stroke="#ffffff" stroke-width="10" opacity="0.25" stroke-linecap="round"/>',
         f'<rect x="{x0-30}" y="{y0-26}" width="{x1-x0+60}" height="34" rx="17" fill="#3a3550" stroke="{OL}" stroke-width="6"/>',
         f'<path d="M{x0-10} {y0-16} H{x1+10}" stroke="#7a7496" stroke-width="6" stroke-linecap="round"/>',
         f'<circle cx="{x0-36}" cy="{y0-9}" r="22" fill="#5a5470" stroke="{OL}" stroke-width="6"/><circle cx="{x1+36}" cy="{y0-9}" r="22" fill="#5a5470" stroke="{OL}" stroke-width="6"/>']
    return "".join(o)


def walls_floor():
    o = [f'<rect x="-1200" y="-900" width="4400" height="{FLOOR+900}" fill="#5e4f84"/>']
    for x in range(-1200, 3200, 120):
        o.append(f'<rect x="{x}" y="-900" width="56" height="{FLOOR+900}" fill="#665790"/>')
    o.append(f'<rect x="-1200" y="{FLOOR-34}" width="4400" height="34" fill="#3e3460" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-1200" y="{FLOOR}" width="4400" height="1200" fill="#b9825a"/>')
    for k, y in enumerate(range(FLOOR + 50, FLOOR + 1200, 64)):
        o.append(f'<path d="M-1200 {y} H3200" stroke="#9d6a46" stroke-width="5"/>')
        for x in range(-1200 + (k % 2) * 160, 3200, 320):
            o.append(f'<path d="M{x} {y-64} V{y}" stroke="#9d6a46" stroke-width="4"/>')
    o.append(f'<path d="M-1200 {FLOOR} H3200" stroke="{OL}" stroke-width="7"/>')
    # framed picture frames (sample shots) on the right wall
    for (x, y, c) in [(1470, 1160, "#ffb02a"), (1600, 1260, "#ff7aa8")]:
        o.append(f'<rect x="{x-60}" y="{y-75}" width="120" height="150" rx="6" fill="#f4efe6" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="{x-44}" y="{y-59}" width="88" height="96" fill="{c}"/><circle cx="{x}" cy="{y-14}" r="26" fill="#ffffff" opacity="0.7"/>')
    return "".join(o)


def board(t, pins):
    x, y, w, h = BOARD
    o = [f'<rect x="{x-w/2-14}" y="{y-h/2-14}" width="{w+28}" height="{h+28}" rx="10" fill="#a8703e" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="4" fill="#d6a46a"/>']
    for k in range(26):
        px = x - w / 2 + 12 + (k * 37) % (w - 24)
        py = y - h / 2 + 12 + (k * 53) % (h - 24)
        o.append(f'<circle cx="{px}" cy="{py}" r="3" fill="#b58250"/>')
    o.append(pins)
    return "".join(o)


def trashbin(x):
    return (shadow(x, FLOOR + 4, 60) +
            f'<path d="M{x-44} {FLOOR-110} H{x+44} L{x+36} {FLOOR} H{x-36}Z" fill="#8fa3b8" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x-24} {FLOOR-96} L{x-20} {FLOOR-12} M{x} {FLOOR-96} V{FLOOR-12} M{x+24} {FLOOR-96} L{x+20} {FLOOR-12}" stroke="#6a7d92" stroke-width="5"/>'
            f'<rect x="{x-50}" y="{FLOOR-122}" width="100" height="16" rx="6" fill="#a9bacb" stroke="{OL}" stroke-width="5"/>')


def door_layer(t, open_p, nib_svg):
    x0, x1 = DX - 105, DX + 105
    o = [f'<defs><clipPath id="dclip"><rect x="{x0}" y="{DTOP}" width="210" height="{FLOOR-DTOP}"/></clipPath></defs>',
         f'<rect x="{x0}" y="{DTOP}" width="210" height="{FLOOR-DTOP}" fill="#2c2440"/>',
         f'<rect x="{x0}" y="{FLOOR-60}" width="210" height="60" fill="#3a3052"/>',
         f'<g clip-path="url(#dclip)">{nib_svg}</g>']
    c = math.cos(math.radians(80 * open_p))
    pw = 210 * c
    wx, wy, wr = WIN
    # panel hinged at x0: local coords scaled in x
    o.append(f'<g transform="translate({x0} 0) scale({max(0.02, c):.3f} 1)">'
             f'<path d="M0 {DTOP} H210 V{FLOOR} H0Z M{wx-x0-wr} {wy} a{wr} {wr} 0 1 0 {2*wr} 0 a{wr} {wr} 0 1 0 {-2*wr} 0Z" fill="#e09a52" fill-rule="evenodd" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="22" y="{DTOP+160}" width="166" height="110" rx="8" fill="none" stroke="#b9743a" stroke-width="6"/>'
             f'<rect x="22" y="{DTOP+300}" width="166" height="120" rx="8" fill="none" stroke="#b9743a" stroke-width="6"/>'
             f'<circle cx="{wx-x0}" cy="{wy}" r="{wr}" fill="#bfe8ff" opacity="0.22"/>'
             f'<circle cx="{wx-x0}" cy="{wy}" r="{wr}" fill="none" stroke="{OL}" stroke-width="7"/><circle cx="{wx-x0}" cy="{wy}" r="{wr+8}" fill="none" stroke="#c8c2d8" stroke-width="7"/>'
             f'<path d="M{wx-x0-22} {wy-10} l18 -18" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.6"/>'
             f'<circle cx="180" cy="{DTOP+250}" r="14" fill="#ffd23a" stroke="{OL}" stroke-width="5"/></g>')
    o.append(f'<path d="M{x0-14} {FLOOR} V{DTOP-14} H{x1+14} V{FLOOR}" fill="none" stroke="{OL}" stroke-width="22" stroke-linejoin="round"/>'
             f'<path d="M{x0-14} {FLOOR} V{DTOP-14} H{x1+14} V{FLOOR}" fill="none" stroke="#efe6d6" stroke-width="12" stroke-linejoin="round"/>')
    del pw
    return "".join(o)


def trunk(x, lid_open, shake, t):
    """returns (back, front). lid hinged at the left top corner."""
    jx = 5 * math.sin(t * 61) * shake
    jr = 3 * math.sin(t * 47) * shake
    lid = (f'<g transform="rotate({-112*lid_open:.1f} {x-118} {TRTOP})">'
           f'<path d="M{x-118} {TRTOP} V{TRTOP-26} Q {x-118} {TRTOP-46} {x-96} {TRTOP-46} H{x+96} Q {x+118} {TRTOP-46} {x+118} {TRTOP-26} V{TRTOP}Z" fill="#c0703a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
           f'<path d="M{x-96} {TRTOP-34} H{x+80}" stroke="#e0965a" stroke-width="6" stroke-linecap="round"/>'
           f'<rect x="{x-118}" y="{TRTOP-12}" width="236" height="12" fill="#e8b84a" stroke="{OL}" stroke-width="4"/></g>')
    back = [f'<g transform="translate({jx:.1f} 0) rotate({jr:.1f} {x} {FLOOR})">']
    if lid_open > 0.02:
        back.append(lid)
        back.append(f'<rect x="{x-106}" y="{TRTOP-8}" width="212" height="22" rx="6" fill="#3a2418"/>')
    back.append('</g>')
    front = [shadow(x, FLOOR + 4, 150),
             f'<g transform="translate({jx:.1f} 0) rotate({jr:.1f} {x} {FLOOR})">',
             f'<rect x="{x-114}" y="{TRTOP}" width="228" height="{FLOOR-TRTOP}" rx="8" fill="#a85a2c" stroke="{OL}" stroke-width="6"/>',
             f'<path d="M{x-114} {TRTOP+44} H{x+114} M{x-114} {TRTOP+96} H{x+114}" stroke="#8a4520" stroke-width="5"/>',
             f'<rect x="{x-60}" y="{TRTOP}" width="18" height="{FLOOR-TRTOP}" fill="#e8b84a" stroke="{OL}" stroke-width="4"/>',
             f'<rect x="{x+42}" y="{TRTOP}" width="18" height="{FLOOR-TRTOP}" fill="#e8b84a" stroke="{OL}" stroke-width="4"/>',
             f'<rect x="{x-17}" y="{TRTOP-4}" width="34" height="38" rx="6" fill="#ffd23a" stroke="{OL}" stroke-width="5"/>',
             f'<circle cx="{x}" cy="{TRTOP+12}" r="5" fill="{OL}"/><path d="M{x} {TRTOP+12} v10" stroke="{OL}" stroke-width="4"/>',
             f'<path d="M{x+80} {TRTOP+60} l8 -18 l8 18 l18 2 l-14 12 l4 18 l-16 -10 l-16 10 l4 -18 l-14 -12z" fill="#ffe24a" stroke="{OL}" stroke-width="3"/>']
    if lid_open <= 0.02:
        front.append(lid)
    front.append('</g>')
    return "".join(back), "".join(front)


def camera_rig(t, led_on, flash_p, digit, eject):
    x = CAMX
    o = [f'<g stroke="{OL}" stroke-linecap="round">',
         f'<path d="M{x} 1545 L{x-90} 1790 M{x} 1545 L{x+95} 1790 M{x} 1545 L{x+8} 1805" stroke-width="20" fill="none"/>',
         f'<path d="M{x} 1545 L{x-90} 1790 M{x} 1545 L{x+95} 1790 M{x} 1545 L{x+8} 1805" stroke="#4a4560" stroke-width="10" fill="none"/>',
         '</g>',
         shadow(x, 1800, 140), '<g transform="translate(0 90)">',
         f'<rect x="{x-24}" y="1440" width="48" height="26" rx="6" fill="#3a3550" stroke="{OL}" stroke-width="5"/>']
    # ejecting photo (behind body top)
    if eject is not None and eject > 0:
        o.append(f'<rect x="{x+4}" y="{1352-74*eject:.1f}" width="56" height="70" rx="3" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="{x+10}" y="{1358-74*eject:.1f}" width="44" height="44" fill="#3a3248"/>')
    o += [f'<rect x="{x-70}" y="1346" width="150" height="104" rx="18" fill="#f4f0ea" stroke="{OL}" stroke-width="7"/>',
          f'<rect x="{x-70}" y="1406" width="150" height="44" rx="10" fill="#4fb8d8" stroke="{OL}" stroke-width="6"/>',
          f'<path d="M{x-56} 1360 h70" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>',
          # lens pointing left
          f'<rect x="{x-118}" y="1364" width="56" height="70" rx="12" fill="#3a3550" stroke="{OL}" stroke-width="7"/>',
          f'<ellipse cx="{x-118}" cy="1399" rx="14" ry="33" fill="#6aa8e0" stroke="{OL}" stroke-width="6"/>',
          f'<ellipse cx="{x-120}" cy="1388" rx="5" ry="10" fill="#ffffff" opacity="0.7"/>',
          # flash unit
          f'<rect x="{x-66}" y="1318" width="58" height="32" rx="6" fill="#d8d2e6" stroke="{OL}" stroke-width="6"/>',
          f'<rect x="{x-60}" y="1324" width="46" height="20" rx="4" fill="{"#ffffff" if flash_p > 0 else "#fff6c8"}"/>',
          # button
          f'<rect x="{BTN[0]-20}" y="{BTN[1]-100}" width="40" height="16" rx="7" fill="#e8243a" stroke="{OL}" stroke-width="5"/>',
          # timer led
          f'<circle cx="{x-50}" cy="1380" r="11" fill="{"#ff2a2a" if led_on else "#7a2a30"}" stroke="{OL}" stroke-width="4"/>']
    if led_on:
        o.append(f'<circle cx="{x-50}" cy="1380" r="26" fill="#ff4a4a" opacity="0.35"/>')
    # side screen with digit
    o.append(f'<rect x="{x+2}" y="1366" width="62" height="34" rx="6" fill="#1e2a2c" stroke="{OL}" stroke-width="4"/>')
    if digit:
        o.append(f'<text x="{x+33}" y="1395" font-family="Fredoka" font-weight="700" font-size="30" text-anchor="middle" fill="#ff5a5a">{digit}</text>')
    if flash_p > 0:
        q = flash_p
        for k in range(10):
            a = math.radians(k * 36)
            r0, r1 = 40 + 30 * q, 90 + 160 * q
            o.append(f'<path d="M{x-37+r0*math.cos(a):.0f} {1334+r0*math.sin(a):.0f} L{x-37+r1*math.cos(a):.0f} {1334+r1*math.sin(a):.0f}" stroke="#fffbd0" stroke-width="12" stroke-linecap="round" opacity="{1-q:.2f}"/>')
        o.append(f'<circle cx="{x-37}" cy="1334" r="{60+60*q:.0f}" fill="#ffffff" opacity="{0.9*(1-q):.2f}"/>')
    o.append('</g>')
    return "".join(o)


def countdown_bubble(t, i):
    tp, tf = T_PRESS[i], T_FLASH[i]
    if not (tp + 0.05 <= t < tf):
        return ""
    k = int((t - tp) / 0.8)
    digit = 3 - k
    loc = (t - tp) - 0.8 * k
    sc = eback(min(1, loc / 0.18))
    x, y = CAMX - 10, 1300
    return (f'<g transform="translate({x} {y}) scale({sc:.3f})">'
            f'<circle r="58" fill="#ffffff" stroke="{OL}" stroke-width="7"/><path d="M-14 52 L-4 92 L16 52" fill="#ffffff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle r="54" fill="#ffffff"/>'
            f'<circle r="44" fill="none" stroke="#ff5a5a" stroke-width="8" stroke-dasharray="{276*(1-loc/0.8):.0f} 400" transform="rotate(-90)" opacity="0.5"/>'
            f'<text x="0" y="24" font-family="Fredoka" font-weight="700" font-size="70" text-anchor="middle" fill="#e8243a" stroke="{OL}" stroke-width="3">{digit}</text></g>')


# ---------------------------------------------------------------- state: grumpo
def hop(t, t0, t1, a, b, h=110):
    p = seg(t, t0, t1)
    x, y = arc(eio(p), a, b, h)
    sx, sy = 1, 1
    if p < 0.15:
        q = p / 0.15
        sx, sy = lerp(1.15, 1, q), lerp(0.85, 1, q)
    return x, y, sx, sy


def press_arm(t, tp, gx, gy):
    q = math.sin(math.pi * seg(t, tp - 0.15, tp + 0.15))
    return ("L", (BTN[0] + 4, BTN[1] - 30 + 26 * q), "press")


def grumpo_state(t):
    g = dict(x=POSE, y=GY, ex="none", kind="flat", rot=0.0, sx=1.0, sy=1.0, red=0.0, look=(0, 0), arms=[],
             seated=False, vis=True, held=None, bow=0.0)
    tp = T_PRESS
    tf = T_FLASH

    # ---------------- shot 1
    if t < 0.33:
        g.update(x=CAMG, ex="smug", kind=None, look=(-0.7, -0.5))
        g["arms"] = [press_arm(t, tp[0], CAMG, GY)]
    elif t < 0.8:
        x, y, sx, sy = hop(t, 0.33, 0.8, (CAMG, GY), (POSE, GY), 120)
        g.update(x=x, y=y, sx=sx, sy=sy, ex="smug", kind=None, look=(-0.6, 0))
    elif t < tf[0] + 0.15:
        sx, sy = squash(t, 0.8)
        g.update(sx=sx, sy=sy, ex="smug", kind=None, look=(0.5, -0.1), rot=-4 * seg(t, 1.1, 1.3))
        if 0.85 <= t < 1.25:
            w = 8 * math.sin((t - 0.85) * 30)
            g["arms"] = [("R", (POSE + 30, GY + 92 + 0.4 * w)), ("L", (POSE - 30, GY + 92 - 0.4 * w))]
            g["bow"] = w
        if t >= 1.3:
            g.update(ex="none", kind="proud", rot=-4)
            g["arms"] = [("R", (POSE + 150, GY + 70)), ("L", (POSE - 150, GY + 70))]   # hands on hips
    elif t < 3.15:
        g.update(ex="shock", kind=None, look=(0, -1))
    elif t < 4.15:
        g.update(ex="angry", kind=None, look=(0.2, -1), red=0.45 * seg(t, 3.15, 3.6))
        g["x"] += 3 * math.sin(t * 70) * g["red"]
    elif t < 4.45:
        g.update(ex="suspicious", kind=None, look=(-1, 0), red=0.45)
    elif t < 5.15:
        g.update(ex="angry", kind=None, look=(-1, 0.1), red=0.45 * (1 - seg(t, 4.8, 5.15)))
        if t >= 4.55:
            k = eback(seg(t, 4.55, 4.75))
            g["arms"] = [("L", (POSE - 100 - 80 * k, GY - 120 - 130 * k), "point")]
    # ---------------- shot 2
    elif t < 5.6:
        x, y, sx, sy = hop(t, 5.15, 5.6, (POSE, GY), (CAMG, GY), 90)
        g.update(x=x, y=y, sx=sx, sy=sy, ex="grumpy", kind=None, look=(1, -0.3))
    elif t < 5.98:
        g.update(x=CAMG, ex="grumpy", kind=None, look=(-0.7, -0.5))
        g["arms"] = [press_arm(t, tp[1], CAMG, GY)]
    elif t < 6.45:
        x, y, sx, sy = hop(t, 5.98, 6.45, (CAMG, GY), (POSE, GY), 120)
        g.update(x=x, y=y, sx=sx, sy=sy, ex="smug", kind=None, look=(-0.6, 0))
    elif t < tf[1] + 0.12:
        sx, sy = squash(t, 6.45)
        g.update(sx=sx, sy=sy, ex="none", kind="proud", rot=-7 * seg(t, 6.6, 6.9), look=(0, 0))
        k = seg(t, 6.6, 6.9)
        g["arms"] = [("R", (POSE + 30, GY + 96)), ("L", (POSE - 150 + 40 * (1 - k), GY + 60 - 140 * k))]  # chin on fist pose
        if t >= 6.9:
            g["arms"] = [("R", (POSE + 150, GY + 70)), ("L", (POSE - 70, GY + 60))]
    elif t < 8.55:
        g.update(ex="shock", kind=None, look=(-0.6, -1))
    elif t < 9.75:
        g.update(ex="none", kind="twitch", look=(-0.4, -0.6), red=0.6 * seg(t, 8.55, 9.0))
        if t >= 9.45:
            g["look"] = (-1, 0.8)
    # ---------------- shot 3: trunk
    elif t < T_THROW1:
        g.update(ex="angry", kind=None, look=(-1, 0.6), red=0.6)
        if t < T_THROW0:
            k = eio(seg(t, 9.75, T_THROW0))
            g["arms"] = [("L", (lerp(POSE - 120, 790, k), lerp(GY + 40, NY - 20, k)))]
            g["rot"] = -8 * k
        else:
            k = seg(t, T_THROW0, T_THROW1)
            g["arms"] = [("L", (lerp(790, POSE - 200, k), lerp(NY - 20, GY - 160, k)))]
            g["rot"] = lerp(-8, 10, k)
    elif t < T_SLAM + 0.05:
        x, y, sx, sy = hop(t, T_THROW1, T_SLAM - 0.05, (POSE, GY), (TRX0 + 175, GY), 70)
        g.update(x=x, y=y, sx=sx, sy=sy, ex="angry", kind=None, look=(-1, 0.4), red=0.6)
        k = seg(t, T_SLAM - 0.2, T_SLAM)
        g["arms"] = [("L", (TRX0 + 40, lerp(LIDTOP - 160, LIDTOP - 10, ein(k))))]
    elif t < T_DRAG0:
        g.update(x=TRX0 + 175, ex="smug", kind=None, look=(-1, 0.6), red=0.6 * (1 - seg(t, T_SLAM, T_DRAG0)))
        g["arms"] = [("L", (TRX0 + 50, LIDTOP + 10))]
    elif t < T_DRAG1:
        p = eio(seg(t, T_DRAG0, T_DRAG1))
        tx = lerp(TRX0, TRX1, p)
        g.update(x=tx + 175, y=GY - 6 * abs(math.sin(t * 18)), ex="angry", kind=None, look=(-1, 0.3), rot=8)
        g["arms"] = [("L", (tx + 100, TRTOP + 30))]
    elif t < 11.9:
        x, y, sx, sy = hop(t, T_DRAG1 + 0.05, 11.9, (TRX1 + 175, GY), (CAMG, GY), 50)
        g.update(x=x, y=y, sx=sx, sy=sy, ex="smug", kind=None, look=(1, -0.4))
    elif t < T_SIT0:
        g.update(x=CAMG, ex="smug", kind=None, look=(-0.7, -0.5))
        g["arms"] = [press_arm(t, tp[2], CAMG, GY)]
    elif t < T_SIT1:
        x, y, sx, sy = hop(t, T_SIT0, T_SIT1, (CAMG, GY), (TRX1, GSEAT), 130)
        g.update(x=x, y=y, sx=sx, sy=sy, ex="smug", kind=None, look=(-0.6, 0.3))
    elif t < T_LAUNCH:
        sx, sy = squash(t, T_SIT1)
        g.update(x=TRX1, y=GSEAT, sx=sx, sy=sy, seated=True)
        if T_RATTLE0 <= t < T_RATTLE1:
            g["y"] -= 14 * abs(math.sin(t * 26))
            g.update(ex="none", kind="worried", look=(0, 1))
            g["arms"] = [("L", (TRX1 - 120, LIDTOP - 10)), ("R", (TRX1 + 120, LIDTOP - 10))]
        elif t < T_RATTLE0:
            g.update(ex="smug", kind=None)
            g["arms"] = [("R", (TRX1 + 150, GSEAT + 70)), ("L", (TRX1 - 150, GSEAT + 70))]
        else:
            k = seg(t, T_RATTLE1, T_RATTLE1 + 0.3)
            g.update(ex="none" if t > 13.75 else "smug", kind="proud" if t > 13.75 else None, rot=-5 * seg(t, 13.75, 13.95))
            g["arms"] = [("R", (TRX1 + 150, GSEAT + 70)), ("L", (TRX1 - 150, GSEAT + 70))]
            g["sy"] *= 1 - 0.06 * math.sin(math.pi * k)
    elif t < T_GLAND:
        # launched: up then falls to the floor left of the trunk
        up = seg(t, T_LAUNCH, 14.85)
        if t < 14.85:
            y = GSEAT - 1700 * eout(up)
            x = lerp(TRX1, 760, up)
        else:
            dn = seg(t, 14.85, T_GLAND)
            y = lerp(GSEAT - 1700, GY, ein(dn))
            x = lerp(760, 700, dn)
        g.update(x=x, y=y, ex="shock", kind=None, rot=-30 * up, sy=1.12, sx=0.92, look=(0, -1))
        g["arms"] = [("L", (x - 170, y - 90)), ("R", (x + 170, y - 90))]
    elif t < T_GRAB:
        sx, sy = squash(t, T_GLAND, 0.4, 0.4)
        g.update(x=700, sx=sx, sy=sy, ex="none" if t < 15.6 else "angry", kind="flat" if t < 15.6 else None,
                 look=(1, 0), red=0.7 * seg(t, 15.6, 15.95))
        g["y"] = GY + GR * (1 - sy)
        g["x"] += 3 * math.sin(t * 70) * g["red"]
        if t >= T_GRAB - 0.2:
            k = eio(seg(t, T_GRAB - 0.2, T_GRAB))
            g["arms"] = [("R", (lerp(790, TRX1 - 118, k), lerp(GY, NSEAT + 20, k)))]
    elif t < T_WALK0:
        g.update(x=700, ex="angry", kind=None, look=(1, -0.2), red=0.7)
        if t >= T_KICK - 0.05:
            k = math.sin(math.pi * seg(t, T_KICK - 0.05, T_KICK + 0.2))
            g["x"] += 40 * k
            g["rot"] = 10 * k
        if t >= T_GRAB + 0.3:
            g["arms"] = [("L", (g["x"] - 110, GY + 10))]
    elif t < T_DOOR0:
        p = seg(t, T_WALK0, T_WALK1)
        g.update(x=lerp(700, 470, eio(p)), y=GY - 16 * abs(math.sin(p * math.pi * 3)), ex="angry", kind=None, look=(-1, 0), red=0.7)
    elif t < T_ZIP0:
        g.update(x=470, ex="angry", kind=None, look=(-1, 0), red=0.7 * (1 - seg(t, T_DLOCK, T_ZIP0)))
        if t < T_TOSS0:
            k = math.sin(math.pi * seg(t, T_DOOR0 - 0.05, T_TOSS0))   # rams the door open with nibbo
            g["x"] -= 45 * k
            g["arms"] = [("L", (g["x"] - 110, GY + 10))]
        elif t < T_DSLAM:
            k = seg(t, T_TOSS0, T_DSLAM)
            g["arms"] = [("L", (lerp(330, 250, k), lerp(1560, 1440, k)))]
            g["rot"] = -10 * math.sin(math.pi * k)
        elif t < T_DLOCK + 0.1:
            g["arms"] = [("L", (300, 1500))]
        else:
            g.update(ex="smug", kind=None, look=(0.3, -0.2))
            c = math.sin((t - T_DLOCK) * 40)
            g["arms"] = [("L", (470 - 30 + 18 * c, GY + 70)), ("R", (470 + 30 - 18 * c, GY + 74))]
    # ---------------- shot 4
    elif t < T_ZIP1:
        p = seg(t, T_ZIP0, T_ZIP1)
        g.update(x=lerp(470, CAMG, eio(p)), y=GY - 40 * math.sin(math.pi * p), ex="smug", kind=None, look=(1, 0), zip=True)
    elif t < 18.65:
        g.update(x=CAMG, ex="smug", kind=None, look=(-0.7, -0.5))
        g["arms"] = [press_arm(t, tp[3], CAMG, GY)]
    elif t < 19.1:
        x, y, sx, sy = hop(t, 18.65, 19.1, (CAMG, GY), (POSE, GY), 120)
        g.update(x=x, y=y, sx=sx, sy=sy, ex="smug", kind=None, look=(-0.6, 0))
    elif t < tf[3] + 0.1:
        sx, sy = squash(t, 19.1)
        g.update(sx=sx, sy=sy, ex="smug", kind=None, look=(0.4, -0.1), rot=-4 * seg(t, 19.4, 19.6))
        if 19.12 <= t < 19.45:
            w = 8 * math.sin((t - 19.12) * 30)
            g["arms"] = [("R", (POSE + 30, GY + 92 + 0.4 * w)), ("L", (POSE - 30, GY + 92 - 0.4 * w))]
            g["bow"] = w
        if t >= 19.5:
            g.update(ex="none", kind="proud", rot=-4)
            g["arms"] = [("R", (POSE + 150, GY + 70)), ("L", (POSE - 150, GY + 70))]
    elif t < T_HAND0:
        g.update(ex="none", kind="pleased", look=(0, -1))
    elif t < T_HAND1 + 0.25:
        g.update(ex="none", kind="pleased")
        k = eio(seg(t, T_HAND0, T_HAND1))
        g["arms"] = [("L", (POSE - 150, GY + 10 - 30 * k))]
    elif t < T_LOOKD:
        g.update(ex="none" if t < T_LOOKB else "none", kind="flat", look=(-1, -0.3) if t < T_LOOKB else (-1, -1))
        g["arms"] = [("L", (POSE - 150, GY - 20))]
        g["held"] = (POSE - 165, GY - 70)
    elif t < T_GO0:
        g.update(ex="none", kind="soft", look=(-1, -0.6))
        g["arms"] = [("L", (POSE - 150, GY - 20))]
        g["held"] = (POSE - 165, GY - 70)
        k = math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.35))
        g["sy"], g["sx"] = 1 - 0.12 * k, 1 + 0.06 * k
        g["y"] = GY + GR * 0.12 * k
    elif t < T_OPEN:
        p = seg(t, T_GO0, T_GO1)
        g.update(x=lerp(POSE, 470, eio(p)), y=GY - 16 * abs(math.sin(p * math.pi * 3)), ex="none", kind="soft", look=(-1, 0))
        g["arms"] = [("R", (lerp(POSE, 470, eio(p)) + 120, GY - 20))]
        g["held"] = (g["x"] + 135, GY - 70)
        if t >= T_GO1:
            k = eio(seg(t, T_GO1, T_OPEN))
            g["arms"].append(("L", (lerp(400, 300, k), 1500)))
    elif t < T_G5_0:
        g.update(x=470, ex="none", kind="soft" if t < T_WAVE else "pleased", look=(-1, 0))
        if t < T_BIN0:
            g["arms"] = [("R", (590, GY - 20)), ("L", (300, 1500))]
            g["held"] = (605, GY - 70)
        else:
            k = seg(t, T_BIN0, T_BIN0 + 0.15)
            g["arms"] = [("R", (lerp(590, 520, k), lerp(GY - 20, GY - 190, k)))]
            w = math.sin((t - T_WAVE) * 18)
            g["arms"].append(("L", (330 + 30 * w, GY - 110)))
    elif t < T_G5_1:
        x, y, sx, sy = hop(t, T_G5_0, T_G5_1, (470, GY), (POSE5, GY), 90)
        g.update(x=x, y=y, sx=sx, sy=sy, ex="none", kind="pleased", look=(1, 0))
    else:
        sx, sy = squash(t, T_G5_1)
        g.update(x=POSE5, sx=sx, sy=sy, ex="none", kind="pleased", look=(0.6, -0.4))
        if t < T_EARS:
            g["arms"] = [("R", (POSE5 + 150, GY + 70)), ("L", (POSE5 - 150, GY + 70))]
            if t > 26.9:
                g.update(ex="smug", kind=None, look=(1, -1))   # sly glance at nibbo
        else:
            k = eback(seg(t, T_EARS, T_EARS + 0.25))
            g["arms"] = [("R", (lerp(POSE5 + 150, TRX2 + 20, k), lerp(GY + 70, NSEAT - 135, k)), "V"), ("L", (POSE5 - 150, GY + 70))]
            g.update(ex="none", kind="laugh" if t < T_WINK else "wink", look=(1, -1))
            if T_FLASH[4] - 0.05 <= t < T_WINK:
                g["kind"] = "pleased" if t < T_FLASH[4] + 0.25 else "laugh"
    return g


# ---------------------------------------------------------------- state: nibbo
def nibbo_state(t):
    n = dict(x=-400.0, y=NY, ex="happy", face=None, rot=0.0, sx=1.0, sy=1.0, look=(0, 0), arms=[], layer="front",
             vis=True, shadow=True)
    tf = T_FLASH
    if t < 1.0:
        # peeking from behind the trunk
        k = eback(seg(t, 0.0, 0.25)) if t > 0 else 1
        n.update(x=TRX0 + 40, y=LIDTOP - 20 * k + 70 * (1 - k), face="sneak", ex="none", look=(1, 0), layer="trunk", shadow=False)
        if t > 0.75:
            n["y"] = LIDTOP - 20 - 120 * eio(seg(t, 0.75, 1.0))
    elif t < 1.9:
        p = seg(t, 1.0, 1.9)
        n.update(x=lerp(TRX0 + 40, POSE + 10, eio(p)), y=NY - 30 * abs(math.sin(p * math.pi * 4)), face="sneak", ex="none", look=(1, 0),
                 layer="behind")
        if p < 0.3:
            n["y"] = lerp(LIDTOP - 140, NY, eio(p / 0.3)) - 30 * math.sin(math.pi * p / 0.3)
    elif t < 2.2:
        n.update(x=POSE + 10, y=NY, face="sneak", ex="none", layer="behind")
    elif t < 3.05:
        up = eback(seg(t, 2.2, 2.42))
        dn = eio(seg(t, 2.78, 3.05))
        n.update(x=POSE + 10, y=lerp(NY, GY - 165, up) + (NY - GY + 165) * dn, ex="joy", layer="behind")
        if t < 2.85:
            k = eback(seg(t, 2.25, 2.42))
            n["arms"] = [("L", (POSE - 45, lerp(n["y"], GY - 128, k)), "V"), ("R", (POSE + 45, lerp(n["y"], GY - 128, k)), "V")]
    elif t < 4.1:
        n.update(x=POSE + 10, y=NY, ex="happy", layer="behind")
    elif t < 4.9:
        p = eio(seg(t, 4.1, 4.4))
        n.update(x=lerp(POSE + 10, 620, p), y=NY - 40 * math.sin(math.pi * p), face="whistle", ex="none", look=(0.3, -1), layer="behind" if p < 0.5 else "front")
        if t >= 4.6:
            n.update(face=None, ex="nervous")
    elif t < 5.5:
        p = seg(t, 4.9, 5.5)
        n.update(x=lerp(620, 250, p), y=NY - 70 * abs(math.sin(p * math.pi * 2)), face="sad", ex="none", look=(-1, 0))
    elif t < 7.75:
        n.update(x=-400)
    elif t < tf[1] - 0.12:
        p = eout(seg(t, 7.75, tf[1] - 0.12))
        n.update(x=lerp(260, 760, p), y=FLOOR - NR * 0.86, sx=1.14, sy=0.86, face="wink", ex="none", rot=-14 * p, zip=p < 0.9)
        n["arms"] = [("L", (n["x"] - 80, FLOOR - 70 - 80 * p))]
    elif t < 9.8:
        n.update(x=760, y=FLOOR - NR * 0.86, sx=1.14, sy=0.86, face="wink", ex="none", rot=-14)
        if t > 9.0:
            n.update(face=None, ex="uhoh", rot=-8)
        n["arms"] = [("L", (690, FLOOR - 150)), ("R", (860, FLOOR - 70))]
    elif t < T_THROW0:
        k = eio(seg(t, 9.8, T_THROW0))
        n.update(x=lerp(760, 790, k), y=lerp(FLOOR - NR * 0.86, NY - 60, k), ex="uhoh", rot=-8 * (1 - k))
    elif t < T_THROW1 + 0.1:
        p = seg(t, T_THROW0, T_THROW1 + 0.1)
        if p < 0.78:
            x, y = arc(p / 0.78, (790, NY - 60), (TRX0, LIDTOP - 120), 260)
        else:
            q = (p - 0.78) / 0.22
            x, y = TRX0, lerp(LIDTOP - 120, NIN, ein(q))
        n.update(x=x, y=y, ex="wow", rot=-540 * p, layer="trunk", shadow=False)
    elif t < T_BURST:
        n.update(x=TRX0 if t < T_DRAG0 else lerp(TRX0, TRX1, eio(seg(t, T_DRAG0, T_DRAG1))), y=NIN, ex="happy", layer="trunk", vis=False)
    elif t < T_GRAB:
        k = eback(seg(t, T_BURST, T_BURST + 0.05), 2.5)
        n.update(x=TRX1, y=lerp(NIN, NSEAT - 40, k), ex="joy", layer="trunk", shadow=False)
        a = eback(seg(t, T_BURST, T_BURST + 0.06))
        n["arms"] = [("L", (TRX1 - 40 - 90 * a, n["y"] - 30 - 120 * a)), ("R", (TRX1 + 40 + 90 * a, n["y"] - 30 - 120 * a))]
        if t > 15.5:
            n.update(face="sneak", ex="none", look=(-1, 0))
    elif t < T_GRAB + 0.3:
        p = eio(seg(t, T_GRAB, T_GRAB + 0.3))
        x, y = arc(p, (TRX1, NSEAT - 40), (700 - 175, GY - 20), 260)
        n.update(x=x, y=y, ex="uhoh", rot=-360 * p, layer="front", shadow=False)
    elif t < T_TOSS0:
        g = grumpo_state(t)
        n.update(x=g["x"] - 175, y=g["y"] - 20, ex="none", face="frown", look=(-1, 0), shadow=False)
        n["rot"] = 6 * math.sin(t * 9)
    elif t < T_TOSS1:
        p = seg(t, T_TOSS0, T_TOSS1)
        x, y = arc(p, (295, GY - 20), (150, 1520), 120)
        n.update(x=x, y=y, ex="wow", rot=-400 * p, layer="door", sx=1 - 0.25 * p, sy=1 - 0.25 * p, shadow=False)
    elif t < T_OPEN:
        # outside the door; shows up in the round window at times
        n.update(x=WIN[0] + 8, y=WIN[1] + 40, face="sad", ex="none", look=(0.4, -0.2), layer="door", shadow=False, sx=0.95, sy=0.95)
        win = max(seg(t, 18.9, 19.15) * (1 - seg(t, 20.55, 20.8)), seg(t, 23.5, 23.75))
        n["y"] = WIN[1] + 40 + 200 * (1 - eout(win))
    elif t < T_NZIP0:
        n.update(x=DX, y=NY, face="sad" if t < T_WAVE + 0.05 else None, ex="none" if t < T_WAVE + 0.05 else "joy", look=(1, 0), layer="door_open")
        if t >= T_WAVE + 0.05:
            n["sy"], n["sx"] = squash(t, T_WAVE + 0.05)[::-1]
    elif t < T_NZIP1:
        p = eio(seg(t, T_NZIP0, T_NZIP1))
        n.update(x=lerp(DX, CAMG - 10, p), y=NY - 30 * math.sin(math.pi * p), ex="joy", zip=True)
    elif t < T_N5_0:
        k = math.sin(math.pi * seg(t, T_NZIP1, T_N5_0))
        n.update(x=CAMG - 10, y=NY - 150 * k, ex="happy", look=(1, -1))
        n["arms"] = [("L", (BTN[0] + 4, lerp(NY - 20, BTN[1] - 6, k)), "press")]
    elif t < T_N5_1:
        x, y, sx, sy = hop(t, T_N5_0, T_N5_1, (CAMG - 10, NY), (TRX2, NSEAT), 150)
        n.update(x=x, y=y, sx=sx, sy=sy, ex="joy", shadow=False)
    else:
        sx, sy = squash(t, T_N5_1)
        n.update(x=TRX2, y=NSEAT, sx=sx, sy=sy, ex="happy", look=(-1, 0), shadow=False)
        if t < T_EARS:
            n["arms"] = [("L", (TRX2 - 110, NSEAT + 40)), ("R", (TRX2 + 110, NSEAT + 40))]
            if t > 26.9:
                n.update(face="sneak", ex="none", look=(-1, 0.4))
        else:
            k = eback(seg(t, T_EARS, T_EARS + 0.25))
            n["arms"] = [("L", (lerp(TRX2 - 110, POSE5 - 5, k), lerp(NSEAT + 40, GY - 150, k)), "V"), ("R", (TRX2 + 110, NSEAT + 40))]
            n.update(ex="joy", face=None)
    return n


def trunk_state(t):
    x = TRX0
    lid = 0.0
    shake = 0.0
    if T_THROW1 - 0.25 <= t < T_SLAM:
        lid = eout(seg(t, T_THROW1 - 0.25, T_THROW1 - 0.1)) * (1 - ein(seg(t, T_SLAM - 0.12, T_SLAM)))
    if T_DRAG0 <= t:
        x = lerp(TRX0, TRX1, eio(seg(t, T_DRAG0, T_DRAG1)))
    if T_SLAM <= t < T_SLAM + 0.25:
        shake = 1 - seg(t, T_SLAM, T_SLAM + 0.25)
    if T_RATTLE0 <= t < T_RATTLE1:
        shake = 1.6
    if T_DRAG0 <= t < T_DRAG1:
        shake = 0.6
    if t >= T_BURST:
        lid = eback(seg(t, T_BURST, T_BURST + 0.06), 2.0) if t < T_KICK else 1 - eout(seg(t, T_KICK, T_KICK + 0.12))
    if t >= T_KICK:
        x = lerp(TRX1, TRX2, eout(seg(t, T_KICK, T_KICK + 0.35)))
        if t < T_KICK + 0.35:
            shake = max(shake, 0.6)
    if t < 0.25:
        shake = 0.3 * (1 - t / 0.25)
    return x, lid, shake


# ---------------------------------------------------------------- actors
def draw_arm_g(ctx, g, side, tgt, mode=None):
    ink = mix_hex(INK, "#3a0505", g["red"])
    gfill = mix_hex(GFILL, "#ff6a52", g["red"])
    sx_ = g["x"] + (95 if side == "R" else -95) * GS * g["sx"]
    sy_ = g["y"] + 28 * GS * g["sy"]
    tx, ty = tgt
    sag = 18 if ty > sy_ - 40 else -16
    o = arm(sx_, sy_, tx, ty, ink, 13, sag)
    if mode == "V":
        o += vfingers(tx, ty, gfill, OL, 1.0)
    if mode == "point":
        o += (f'<path d="M{tx:.1f} {ty:.1f} l-26 -24" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
              f'<path d="M{tx:.1f} {ty:.1f} l-26 -24" stroke="{gfill}" stroke-width="8" stroke-linecap="round"/>')
    o += hand(tx, ty, gfill, OL, 16)
    return o


def draw_arm_n(ctx, n, side, tgt, mode=None):
    sx_ = n["x"] + (80 if side == "R" else -80) * n["sx"]
    sy_ = n["y"] + 10
    tx, ty = tgt
    sag = 12 if ty > sy_ - 30 else -12
    o = arm(sx_, sy_, tx, ty, NS, 10, sag)
    if mode == "V":
        o += vfingers(tx, ty, NB, NS, 0.85)
    o += hand(tx, ty, NB, NS, 13)
    return o


def draw_nibbo(ctx, n):
    o = []
    if n["shadow"]:
        o.append(shadow(n["x"], FLOOR + 6, 100, 0.9))
    o.append(nibbo(ctx, n["x"], n["y"], NR, n["ex"], rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(nib_face(n["x"], n["y"], NR, n["rot"], n["sx"], n["sy"], n["face"], n["look"]))
    if n.get("zip"):
        o.append(speed_lines(n["x"] - 150, n["y"], 0, 0.9))
    return "".join(o)


def draw_grumpo(ctx, g, t):
    o = []
    if not g["seated"] and g["y"] > GY - 200:
        o.append(shadow(g["x"], FLOOR + 6, 120, 1 - cl((GY - g["y"]) / 400)))
    o.append(grumpo(ctx, g["x"], g["y"], GS, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["kind"] and g["ex"] == "none":
        o.append(grumpo_extra(g["x"], g["y"], GS, g["rot"], g["sx"], g["sy"], g["kind"], t, g["red"]))
    o.append(bowtie(g["x"], g["y"], GS, g["rot"], g["sx"], g["sy"], g["bow"]))
    if g.get("zip"):
        o.append(speed_lines(g["x"] - 160, g["y"], 0, 0.9))
    return "".join(o)


def actors(ctx, t, g=None, n=None):
    g = g or grumpo_state(t)
    n = n or nibbo_state(t)
    tx, lid, shake = trunk_state(t)
    back, front = trunk(tx, lid, shake, t)
    o = [back]
    if n["layer"] == "trunk" and n["vis"]:
        o.append(draw_nibbo(ctx, n))
    o.append(front)
    if n["layer"] == "behind":
        o.append(draw_nibbo(ctx, n))
    o.append(draw_grumpo(ctx, g, t))
    for a in g["arms"]:
        if len(a) > 2 and a[2] == "V":
            o.append(draw_arm_g(ctx, g, a[0], a[1], "V"))
    if n["layer"] == "front":
        o.append(draw_nibbo(ctx, n))
    for a in g["arms"]:
        if len(a) > 2 and a[2] in ("press", "V"):
            continue
        o.append(draw_arm_g(ctx, g, a[0], a[1], a[2] if len(a) > 2 else None))
    for a in n["arms"]:
        if len(a) > 2 and a[2] == "press":
            continue
        o.append(draw_arm_n(ctx, n, a[0], a[1], a[2] if len(a) > 2 else None))
    return "".join(o)


# ---------------------------------------------------------------- photos
class PCtx(Ctx):
    def __init__(self, tag):
        super().__init__()
        self.tag = tag

    def uid(self, p="i"):
        self.n += 1
        return f"{self.tag}{p}{self.n}"


PHOTO = {}


def photo_content(i):
    """(defs, body) of photo i, drawn in world coords."""
    if i not in PHOTO:
        pc = PCtx(f"ph{i}_")
        tf = T_FLASH[i]
        body = walls_floor() + backdrop() + actors(pc, tf)
        body = body.replace('id="paper"', f'id="paper{i}"').replace('url(#paper)', f'url(#paper{i})')
        body = body.replace('id="pglow"', f'id="pglow{i}"').replace('url(#pglow)', f'url(#pglow{i})')
        PHOTO[i] = ("".join(pc.defs), body)
    return PHOTO[i]


def polaroid(ctx, i, cx, cy, w, rot, dev=1.0, pin=False):
    defs, body = photo_content(i)
    if defs not in ctx.defs:
        ctx.defs.append(defs)
    h = w * 1.2
    m = w * 0.06
    pic = w - 2 * m
    capx, capy = CAPS[i]
    k = pic / CS
    cid = ctx.uid("pc")
    ctx.defs.append(f'<clipPath id="{cid}"><rect x="{-pic/2:.2f}" y="{-h/2+m:.2f}" width="{pic:.2f}" height="{pic:.2f}"/></clipPath>')
    sw = max(1.5, w * 0.012)
    o = [f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.1f})">',
         f'<rect x="{-w/2+w*0.03:.1f}" y="{-h/2+w*0.04:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w*0.02:.1f}" fill="#1a1028" opacity="0.3"/>',
         f'<rect x="{-w/2:.1f}" y="{-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w*0.02:.1f}" fill="#fbf9f4" stroke="{OL}" stroke-width="{sw*2:.1f}"/>',
         f'<g clip-path="url(#{cid})"><g transform="translate({-pic/2:.2f} {-h/2+m:.2f}) scale({k:.5f}) translate({-(capx-CS/2):.1f} {-(capy-CS/2):.1f})">{body}</g>',
         f'<rect x="{-pic/2:.2f}" y="{-h/2+m:.2f}" width="{pic:.2f}" height="{pic:.2f}" fill="#ffffff" opacity="0.08"/>',
         f'<rect x="{-pic/2:.2f}" y="{-h/2+m:.2f}" width="{pic:.2f}" height="{pic:.2f}" fill="#2a2238" opacity="{0.95*(1-dev):.2f}"/></g>',
         f'<rect x="{-pic/2:.2f}" y="{-h/2+m:.2f}" width="{pic:.2f}" height="{pic:.2f}" fill="none" stroke="#d8d2c8" stroke-width="{sw:.1f}"/>',
         f'<path d="M{-pic/2+pic*0.1:.1f} {-h/2+m+pic*0.9:.1f} L{-pic/2+pic*0.6:.1f} {-h/2+m+pic*0.1:.1f}" stroke="#ffffff" stroke-width="{pic*0.06:.1f}" opacity="0.12" stroke-linecap="round"/>']
    if pin:
        o.append(f'<circle cx="0" cy="{-h/2+m*0.5:.1f}" r="{w*0.09:.1f}" fill="#e8243a" stroke="{OL}" stroke-width="{sw*1.6:.1f}"/>'
                 f'<circle cx="{-w*0.03:.1f}" cy="{-h/2+m*0.5-w*0.03:.1f}" r="{w*0.03:.1f}" fill="#ffffff" opacity="0.7"/>')
    o.append('</g>')
    return "".join(o)


# card overlay (screen coords): returns (screen_svg, pinned_on_board)
CARD_C = (540, 1010)
CARD_W_BIG = 480


def card_phase(t, i):
    """returns ('none'|'eject'|'fly'|'hold'|'away'|'pinned'|'hand', p)."""
    tf = T_FLASH[i]
    e0, f0, f1 = tf + 0.08, tf + 0.25, tf + 0.55
    hold1 = {0: 4.1, 1: 9.6, 2: 15.95, 3: T_HAND0, 4: 99}[i]
    if t < e0:
        return "none", 0
    if t < f0:
        return "eject", seg(t, e0, f0)
    if t < f1:
        return "fly", eio(seg(t, f0, f1))
    if t < hold1:
        return "hold", seg(t, f1, f1 + 0.35)
    if i == 3:
        if t < T_HAND1:
            return "tohand", eio(seg(t, T_HAND0, T_HAND1))
        if t < T_BIN0:
            return "hand", 1
        if t < T_BIN1:
            return "bin", seg(t, T_BIN0, T_BIN1)
        return "binned", 1
    if t < hold1 + 0.3:
        return "away", eio(seg(t, hold1, hold1 + 0.3))
    return "pinned", 1


def world_to_screen(cam, x, y):
    cx, cy, z = cam
    return 540 + (x - cx) * z, 960 + (y - cy) * z


# ---------------------------------------------------------------- camera
CK = [(0.0, (1040, 1345, 1.27)), (0.8, (900, 1330, 1.38)), (2.0, (885, 1320, 1.46)), (2.6, (885, 1300, 1.4)),
      (4.0, (870, 1300, 1.4)), (4.4, (800, 1320, 1.4)), (5.1, (880, 1330, 1.36)), (5.6, (1090, 1330, 1.3)),
      (6.0, (1090, 1330, 1.3)), (6.5, (870, 1340, 1.42)), (7.6, (850, 1345, 1.46)), (8.25, (840, 1320, 1.42)),
      (9.7, (830, 1320, 1.44)), (10.1, (720, 1330, 1.36)), (10.85, (720, 1330, 1.36)), (11.5, (900, 1330, 1.34)),
      (12.05, (1090, 1330, 1.3)), (12.6, (900, 1330, 1.46)), (13.45, (890, 1320, 1.5)), (14.25, (880, 1300, 1.36)),
      (15.2, (830, 1320, 1.36)), (16.1, (800, 1330, 1.38)), (17.0, (560, 1330, 1.36)), (17.95, (560, 1330, 1.36)),
      (18.4, (1090, 1330, 1.3)), (18.8, (1040, 1330, 1.3)), (19.3, (600, 1330, 1.25)), (20.6, (600, 1330, 1.25)),
      (20.95, (840, 1320, 1.36)), (T_HAND0, (840, 1310, 1.42)), (T_LOOKB, (650, 1290, 1.6)), (T_LOOKD - 0.1, (650, 1290, 1.6)),
      (T_LOOKD + 0.25, (560, 1330, 1.4)), (T_GO1, (520, 1330, 1.36)), (T_BIN1, (600, 1330, 1.3)),
      (T_NZIP1 + 0.1, (1060, 1330, 1.28)), (25.8, (1060, 1330, 1.28)), (26.4, (900, 1330, 1.4)), (T_FLASH[4], (900, 1310, 1.44)), (DUR, (900, 1300, 1.5))]
SHAKES = [(T_SLAM, 8, 0.25), (T_BURST, 12, 0.35), (T_GLAND, 14, 0.35), (T_KICK, 6, 0.2), (T_DSLAM, 10, 0.3),
          (T_SIT1, 6, 0.2)]


def camera(t):
    cx, cy, z = kf(t, CK)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    cam = camera(t)
    g = grumpo_state(t)
    n = nibbo_state(t)
    L = [walls_floor()]
    # board with pinned photos
    pins = []
    for i in range(3):
        ph, p = card_phase(t, i)
        if ph == "pinned":
            sx, sy, sr = SLOTS[i]
            pins.append(polaroid(ctx, i, sx, sy, CARD_W, sr, 1.0, True))
    L.append(board(t, "".join(pins)))
    # door
    dopen = 0.0
    if T_DOOR0 <= t < T_DSLAM:
        dopen = eout(seg(t, T_DOOR0, T_DOOR0 + 0.15)) * (1 - ein(seg(t, T_DSLAM - 0.08, T_DSLAM)))
    if t >= T_OPEN - 0.05:
        dopen = eout(seg(t, T_OPEN - 0.05, T_OPEN + 0.15))
    nib_door = draw_nibbo(ctx, n) if n["layer"] in ("door", "door_open") and n["layer"] == "door" else ""
    L.append(door_layer(t, dopen, nib_door))
    L.append(trashbin(BINX))
    L.append(softbox(660, 1150, 1, t))
    L.append(backdrop())
    L.append(softbox(1180, 1130, -1, t))
    if n["layer"] == "door_open":
        L.append(draw_nibbo(ctx, n))
        for a in n["arms"]:
            L.append(draw_arm_n(ctx, n, a[0], a[1], a[2] if len(a) > 2 else None))
    # photo flying to bin (world, behind actors)
    ph, p = card_phase(t, 3)
    if ph in ("tohand", "hand", "bin"):
        if ph == "hand":
            hx, hy = g["held"] if g["held"] else (POSE - 165, GY - 70)
            L.append(polaroid(ctx, 3, hx, hy, 112, -6, 1.0))
        elif ph == "bin":
            x, y = arc(p, (605, GY - 230), (BINX, FLOOR - 120), 160)
            sc = 1 - 0.75 * seg(p, 0.0, 0.5)
            L.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({-600*p:.1f})">'
                     f'<circle r="{20+40*(1-sc):.0f}" fill="#f4f0ea" stroke="{OL}" stroke-width="5" opacity="{1 if sc < 0.6 else 0}"/></g>')
            if sc >= 0.6:
                L.append(polaroid(ctx, 3, x, y, 112 * sc, -600 * p, 1.0))
    # bin re-drawn front rim so the ball sinks in
    if T_BIN1 - 0.08 <= t < T_BIN1 + 0.5:
        L.append(f'<rect x="{BINX-50}" y="{FLOOR-122}" width="100" height="16" rx="6" fill="#a9bacb" stroke="{OL}" stroke-width="5"/>')
        if t < T_BIN1 + 0.4:
            q = seg(t, T_BIN1, T_BIN1 + 0.4)
            L.append(f'<circle cx="{BINX}" cy="{FLOOR-130}" r="{20+60*q:.0f}" fill="none" stroke="#ffffff" stroke-width="6" opacity="{1-q:.2f}"/>')

    L.append(actors(ctx, t, g, n))

    # camera rig
    led, digit, fl = False, "", 0.0
    eject = None
    for i, (tp, tf) in enumerate(zip(T_PRESS, T_FLASH)):
        if tp <= t < tf:
            el = t - tp
            rate = 2.5 if el < 1.6 else 7
            led = math.sin(el * rate * 2 * math.pi) > 0
            digit = str(3 - int(el / 0.8))
        if tf <= t < tf + 0.35:
            fl = seg(t, tf, tf + 0.35)
        if tf + 0.08 <= t < tf + 0.25:
            eject = seg(t, tf + 0.08, tf + 0.25)
    L.append(camera_rig(t, led, fl, digit, eject))
    for a in g["arms"]:
        if len(a) > 2 and a[2] == "press":
            L.append(draw_arm_g(ctx, g, a[0], a[1]))
    for a in n["arms"]:
        if len(a) > 2 and a[2] == "press":
            L.append(draw_arm_n(ctx, n, a[0], a[1]))
    for i in range(5):
        L.append(countdown_bubble(t, i))

    # effects
    L.append(symbol(g["x"] + 20, g["y"] - 190, "!", seg(t, T_FLASH[0] + 0.3, T_FLASH[0] + 0.85)))
    L.append(symbol(g["x"] + 20, g["y"] - 190, "!", seg(t, T_FLASH[1] + 0.3, T_FLASH[1] + 0.85)))
    L.append(symbol(g["x"] - 40, g["y"] - 190, "?", seg(t, 4.15, 4.6), "#3a7ad6"))
    L.append(symbol(TRX1 - 160, LIDTOP - 160, "?", seg(t, T_RATTLE1, T_RATTLE1 + 0.5), "#3a7ad6"))
    L.append(impact(TRX0, LIDTOP - 20, seg(t, T_SLAM, T_SLAM + 0.22), "#ffffff"))
    L.append(impact(TRX1, LIDTOP - 40, seg(t, T_BURST, T_BURST + 0.25)))
    L.append(impact(700, FLOOR - 10, seg(t, T_GLAND, T_GLAND + 0.25), "#ffffff"))
    L.append(impact(DX + 100, 1450, seg(t, T_DSLAM, T_DSLAM + 0.22), "#ffffff"))
    L.append(impact(TRX1 + 140, FLOOR - 60, seg(t, T_KICK, T_KICK + 0.2), "#ffffff"))
    if T_LOCK <= t < T_LOCK + 0.4:
        L.append(star_twinkle(TRX0, TRTOP + 12, seg(t, T_LOCK, T_LOCK + 0.4)))
    if T_DLOCK <= t < T_DLOCK + 0.4:
        L.append(star_twinkle(DX + 75, 1500, seg(t, T_DLOCK, T_DLOCK + 0.4)))
    if T_RATTLE0 <= t < T_RATTLE1:
        for k in range(3):
            q = ((t - T_RATTLE0) * 2.2 + k / 3) % 1
            sd = -1 if k % 2 else 1
            L.append(f'<path d="M{TRX1 + sd*(130+30*q):.0f} {TRTOP+30+k*30:.0f} l{sd*30:.0f} {-8:.0f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    if T_GLAND + 0.1 <= t < T_GLAND + 0.9:
        for k in range(3):
            a = t * 7 + k * 2.1
            L.append(star_twinkle(700 + 80 * math.cos(a), GY - 150 + 20 * math.sin(a), 0.5))
    if t >= T_FLASH[4] + 0.6:
        # little hearts of friendship around the pair
        for k in range(3):
            q = ((t - T_FLASH[4] - 0.6) * 0.7 + k / 3) % 1
            x = 890 + (k - 1) * 200 + 20 * math.sin(q * 6 + k)
            y = 1350 - 220 * q
            L.append(f'<path d="M{x:.0f} {y:.0f} c-14 -20 -40 -4 -20 16 l20 18 l20 -18 c20 -20 -6 -36 -20 -16z" fill="#ff6a8a" stroke="{OL}" stroke-width="4" opacity="{(1-q)*0.9:.2f}"/>')
    if T_SIGH <= t < T_SIGH + 0.6:
        q = seg(t, T_SIGH, T_SIGH + 0.6)
        L.append(f'<g opacity="{1-q:.2f}"><circle cx="{POSE+60+40*q:.0f}" cy="{GY+40-30*q:.0f}" r="{16+20*q:.0f}" fill="#ffffff" stroke="#c8c2d8" stroke-width="4"/>'
                 f'<circle cx="{POSE+100+70*q:.0f}" cy="{GY+30-40*q:.0f}" r="{10+14*q:.0f}" fill="#ffffff" stroke="#c8c2d8" stroke-width="4"/></g>')

    cx, cy, z = cam
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"

    # ---------------- screen-space: photo cards + flash
    S = []
    for i in range(5):
        ph, p = card_phase(t, i)
        dev = cl((t - T_FLASH[i] - 0.25) / 0.5)
        src = world_to_screen(cam, CAMX + 32, 1390)
        if ph == "fly":
            x, y = lerp(src[0], CARD_C[0], p), lerp(src[1], CARD_C[1], p)
            w = lerp(56 * z, CARD_W_BIG, p)
            S.append(polaroid(ctx, i, x, y, w, lerp(-20, 3 if i % 2 else -3, p), dev))
        elif ph == "hold":
            wob = 3 if i % 2 else -3
            S.append(polaroid(ctx, i, CARD_C[0], CARD_C[1] + 6 * math.sin(t * 2), CARD_W_BIG * (1 + 0.04 * math.sin(math.pi * p)), wob, dev))
        elif ph == "away":
            sx, sy, sr = SLOTS[i]
            tx, ty = world_to_screen(cam, sx, sy)
            x, y = lerp(CARD_C[0], tx, p), lerp(CARD_C[1], ty, p)
            S.append(polaroid(ctx, i, x, y, lerp(CARD_W_BIG, CARD_W * z, p), lerp(0, sr, p), 1.0))
        elif ph == "tohand":
            tx, ty = world_to_screen(cam, POSE - 165, GY - 70)
            x, y = lerp(CARD_C[0], tx, p), lerp(CARD_C[1], ty, p)
            S.append(polaroid(ctx, i, x, y, lerp(CARD_W_BIG, 112 * z, p), lerp(-3, -6, p), 1.0))
    flash = ""
    for tf in T_FLASH:
        if tf <= t < tf + 0.3:
            flash = f'<rect width="{W}" height="{H}" fill="#ffffff" opacity="{0.92*(1-seg(t, tf, tf+0.3)):.2f}"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#1a0f20" stop-opacity="0"/><stop offset="1" stop-color="#1a0f20" stop-opacity="0.35"/></radialGradient>'
           f'{"".join(ctx.defs)}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/>{"".join(S)}{flash}</svg>')
    return overlay(svg, hook_title(t + 0.12, "Grumpo wants ONE", "SERIOUS PHOTO"))


# ---------------------------------------------------------------- sound
def timer_sfx(i):
    tp, tf = T_PRESS[i], T_FLASH[i]
    sfx(tp, "click", 0.9, 1.0)
    for k in range(3):
        sfx(tp + 0.05 + 0.8 * k, "beep", 0.55, 1.0 + 0.05 * k)
    for k in range(4):
        sfx(tp + 1.75 + 0.13 * k, "beep", 0.4, 1.25)
    sfx(tf - 0.6, "flash_whine", 0.7, 1.0)
    sfx(tf, "shutter", 1.1, 0.85)
    sfx(tf + 0.01, "pop", 0.4, 1.6)
    sfx(tf + 0.08, "polaroid", 0.8, 1.0)
    sfx(tf + 0.27, "whoosh", 0.45, 1.5)


def build_sfx():
    for i in range(5):
        timer_sfx(i)
    # shot 1
    sfx(0.33, "hop", 0.5, 0.9)
    sfx(0.8, "squish", 0.5, 1.0)
    sfx(0.85, "squeak", 0.3, 1.5)
    for k in range(6):
        sfx(1.05 + k * 0.15, "tiptoe", 0.55, 1.0 + 0.05 * (k % 2))
    sfx(1.0, "sneak", 0.45, 1.1)
    sfx(2.22, "slide_up", 0.5, 1.5)
    sfx(2.3, "boing", 0.4, 1.7)
    sfx(T_FLASH[0] + 0.3, "gasp", 0.6, 1.0)
    sfx(3.2, "grumble", 0.8, 0.9)
    sfx(4.1 + 0.3, "pushpin", 0.9)
    sfx(4.15, "alert", 0.4, 1.3)
    sfx(4.3, "innocent_whistle", 0.8, 1.0)
    sfx(4.6, "whoosh", 0.4, 0.8)
    for k in range(2):
        sfx(4.95 + k * 0.3, "hop", 0.4, 1.3)
    # shot 2
    sfx(5.15, "hop", 0.5, 0.9)
    sfx(5.98, "hop", 0.5, 0.9)
    sfx(6.45, "squish", 0.5, 1.0)
    sfx(6.7, "cool", 0.4, 1.0)
    sfx(7.75, "squeak_slide", 0.9, 1.1)
    sfx(7.78, "whoosh", 0.5, 1.4)
    sfx(T_FLASH[1] - 0.1, "click", 0.4, 1.6)
    sfx(T_FLASH[1] + 0.3, "gasp", 0.6, 0.9)
    sfx(8.6, "grumble", 0.9, 0.8)
    sfx(9.6 + 0.3, "pushpin", 0.9)
    # shot 3
    sfx(9.8, "slide_up", 0.5, 1.2)
    sfx(T_THROW0, "whoosh", 0.7, 1.0)
    sfx(T_THROW1 - 0.2, "creak", 0.6, 1.2)
    sfx(T_THROW1 + 0.08, "thud", 0.6, 1.3)
    sfx(T_SLAM, "door_slam", 0.8, 1.3)
    sfx(T_LOCK, "lock_click", 0.9, 1.0)
    sfx(T_DRAG0, "drag", 0.8, 1.0)
    sfx(T_DRAG1 + 0.05, "hop", 0.4, 1.0)
    sfx(T_SIT0, "hop", 0.5, 0.9)
    sfx(T_SIT1, "squish", 0.7, 0.8)
    sfx(T_RATTLE0, "box_knock", 1.0, 1.0)
    sfx(T_RATTLE0 + 0.45, "box_knock", 0.9, 0.9)
    sfx(T_RATTLE1 + 0.1, "blip_down", 0.3, 1.0)
    sfx(13.6, "deflate", 0.35, 1.3)
    sfx(T_BURST, "cork_pop", 1.1, 0.8)
    sfx(T_BURST + 0.01, "boing", 1.0, 0.7)
    sfx(T_LAUNCH, "slide_up", 0.8, 0.8)
    sfx(T_BURST + 0.15, "cheer", 0.3, 1.4)
    sfx(14.85, "slide_down", 0.7, 0.9)
    sfx(T_GLAND, "thud", 1.1, 0.8)
    sfx(T_GLAND + 0.03, "bonk", 0.6, 0.8)
    sfx(15.95 + 0.3, "pushpin", 0.9)
    sfx(15.6, "grumble", 1.0, 0.75)
    sfx(T_GRAB, "whoosh", 0.5, 1.2)
    sfx(T_KICK, "thunk", 0.8, 1.0)
    sfx(T_KICK + 0.02, "drag", 0.5, 1.4)
    for k in range(3):
        sfx(T_WALK0 + k * 0.17, "footfall", 0.6, 0.9)
    sfx(T_DOOR0, "creak", 0.8, 1.0)
    sfx(T_DOOR0 - 0.02, "bonk", 0.6, 1.2)
    sfx(T_TOSS0, "whoosh", 0.7, 1.1)
    sfx(T_TOSS0 + 0.05, "gasp", 0.4, 1.6)
    sfx(T_DSLAM, "door_slam", 1.1, 1.0)
    sfx(T_DLOCK, "lock_click", 0.9, 0.9)
    sfx(T_DLOCK + 0.1, "tap", 0.5, 0.8)
    sfx(T_DLOCK + 0.22, "tap", 0.5, 0.85)
    sfx(T_ZIP0, "zoom", 0.7, 1.3)
    # shot 4
    sfx(18.65, "hop", 0.5, 0.9)
    sfx(19.1, "squish", 0.5, 1.0)
    sfx(19.15, "squeak", 0.3, 1.5)
    sfx(19.0, "squeak", 0.35, 0.7)
    sfx(20.4, "blip_down", 0.25, 0.8)
    sfx(T_FLASH[3] + 0.7, "ding", 0.7, 1.2)
    sfx(T_FLASH[3] + 0.75, "shine", 0.5, 1.2)
    sfx(T_HAND1, "pop", 0.4, 1.3)
    sfx(T_LOOKB, "blip_down", 0.3, 0.9)
    sfx(T_LOOKD, "squeak", 0.25, 0.6)
    sfx(T_SIGH, "deflate", 0.8, 0.8)
    for k in range(3):
        sfx(T_GO0 + k * 0.15, "footfall", 0.5, 1.0)
    sfx(T_OPEN - 0.05, "creak", 0.8, 1.1)
    sfx(T_WAVE + 0.05, "gasp", 0.5, 1.5)
    sfx(T_WAVE + 0.1, "ding", 0.6, 1.4)
    sfx(T_BIN0, "crumple", 0.9, 1.0)
    sfx(T_BIN1, "tink", 0.6, 0.7)
    sfx(T_NZIP0, "zoom", 0.7, 1.5)
    sfx(T_G5_0, "hop", 0.4, 0.9)
    sfx(T_N5_0, "boing", 0.5, 1.5)
    sfx(T_N5_1, "squish", 0.4, 1.3)
    sfx(26.9, "sneak", 0.4, 1.3)
    sfx(T_EARS, "slide_up", 0.6, 1.4)
    sfx(T_EARS + 0.05, "boing", 0.4, 1.6)
    sfx(T_FLASH[4] + 0.35, "laugh", 0.6, 1.0)
    sfx(T_FLASH[4] + 0.4, "cheer", 0.35, 1.3)
    sfx(T_FLASH[4] + 1.5, "laugh", 0.45, 1.1)
    sfx(T_WINK, "shine", 0.6, 1.4)
