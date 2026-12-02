"""Grumpo & Nibbo — Episode 34: 1 Blanket for 2? (igloo night, 60 fps).

Cut-away igloo at night (aurora + stars outside, ice-block dome, arched entrance on the right, frozen fish
in the ice under the floor). It is freezing; ONE tartan blanket lies folded between the two fur mats.
Structure K (sneak/infiltration while the other one sleeps), ending: a third one wins (a penguin).
  0. Both shiver, see the blanket ("!"), dive, tug-of-war. Grumpo yanks: Nibbo flies with it, splats on the
     dome, drops onto Grumpo's head (bonk) and bounces off. Grumpo spins himself into a cozy burrito.
  1. Nibbo shivers, an icicle grows on his chin. Grumpo falls asleep. Idea bulb -> Nibbo tiptoes over
     (freezes when Grumpo snorts), pinches the corner and runs: sleeping Grumpo spins like a rolling pin,
     unrolling. Nibbo spins himself into the burrito and dozes off.
  2. Sleeping Grumpo frosts over; an icicle grows on the ceiling right above him and drops -> BONK, awake.
     He tiptoes over, finds a loose thread on Nibbo's burrito and pulls... the whole blanket UNRAVELS.
     Nibbo wakes and holds on, Grumpo pulls harder -> blanket gone, Grumpo just stands in a heap of yarn.
  3. A penguin waddles in, takes the yarn end and walks out: Grumpo spins as it unwinds off him (dizzy).
     Knitting clatter outside... the penguin pops back in the doorway in a cozy tartan sweater + bobble hat,
     waves, leaves -> a gust of snow blows in and buries both. Only angry/sad eyes blink out of two snow mounds.
No counter. Hook: "Freezing igloo night:" / "1 BLANKET FOR 2?".
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 24.8
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"
YARN = "#d8323a"

FLOOR = 1460
DC = (540.0, 1460.0)        # dome centre (base)
RIN, ROUT = 470.0, 532.0
GM = (350.0, FLOOR - GR)    # grumpo mat
NM = (730.0, FLOOR - NR)    # nibbo mat
BLK = (540.0, 1440.0)       # folded blanket
DOOR_X0, DOOR_X1, DOOR_TOP = 948.0, 1092.0, 1300.0
ICE_X = 318.0               # ceiling icicle above grumpo
ICE_Y = DC[1] - math.sqrt(RIN ** 2 - (ICE_X - DC[0]) ** 2)
THREAD = (NM[0] - 67.0, 1452.0)    # loose thread on nibbo's burrito

# ---- times
T_LOOK, T_EXCL = 0.3, 0.42
T_DIVE0, T_GRAB = 0.75, 1.12
T_TUG0, T_YANK = 1.2, 2.9
T_LET = 3.06
T_SPLAT = 3.25
T_PEEL = 3.55
T_HEAD = 3.75
T_LAND = 4.2
T_WR0, T_WR1 = 4.15, 4.8
T_HOP0, T_HOP1 = 4.75, 5.3
T_ICN0, T_ICN1 = 5.4, 6.0
T_SLEEP = 6.0
T_IDEA = 6.55
T_SNK0, T_SNORT, T_SNK_RES, T_SNK1 = 7.0, 7.5, 7.9, 8.15
T_PINCH = 8.28
T_RUN0, T_RUN1 = 8.45, 9.3
T_NWR0, T_NWR1 = 9.4, 10.0
T_NSLEEP = 10.4
T_FROST0, T_FROST1 = 9.8, 11.6
T_ICG0, T_ICG1 = 10.3, 11.35
T_ICFALL, T_ICBONK = 11.6, 11.88
T_GLARE = 12.3
T_CRACK = 12.55
T_GS0, T_GS1 = 12.95, 13.95
T_SPARK = 14.0
T_REACH = 14.2
T_PULL0 = 14.4
T_NWAKE, T_NGRAB = 15.3, 15.5
T_LAST = 17.3
T_HEAP_Q = 17.6
T_EYE = 17.95
T_P0, T_P1 = 18.2, 19.1
T_PGRAB = 19.2
T_POUT0, T_POUT1 = 19.35, 20.45
T_SPIN0, T_SPIN1 = 19.35, 20.6
T_KNIT0, T_KNIT1 = 20.5, 21.35
T_PBACK = 21.4
T_WAVE0, T_WAVE1 = 21.6, 22.3
T_PGONE = 22.55
T_GUST = 22.6
T_MOUND0, T_MOUND1 = 22.75, 23.3
T_BLINK = 23.95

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
    return p * p * p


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


def kf(t, K):
    if t <= K[0][0]:
        return K[0][1]
    for (t0, v0), (t1, v1) in zip(K, K[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(a, b, p) for a, b in zip(v0, v1))
    return K[-1][1]


def win(t, a, b, fade=0.15):
    if t < a or t > b:
        return 0.0
    return min(1.0, eback(seg(t, a, a + 0.25)), 1 - seg(t, b - fade, b))


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


def catmull(pts, n=10):
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            u = k / n
            u2, u3 = u * u, u * u * u
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * u + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * u2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * u3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * u + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * u2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * u3)
            out.append((x, y))
    out.append(pts[-1])
    return out


def yarn_line(pts, w=7):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in catmull(pts, 8))
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="{w+5}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{YARN}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


# ---------------------------------------------------------------- defs
EXTRA_DEFS = (
    '<pattern id="tartan" width="52" height="52" patternUnits="userSpaceOnUse">'
    f'<rect width="52" height="52" fill="{YARN}"/>'
    '<rect x="0" y="18" width="52" height="15" fill="#1f6b4a" opacity="0.8"/><rect x="18" y="0" width="15" height="52" fill="#1f6b4a" opacity="0.55"/>'
    '<path d="M0 8 H52 M8 0 V52" stroke="#ffd23c" stroke-width="3"/><path d="M0 43 H52 M43 0 V52" stroke="#ffffff" stroke-width="2" opacity="0.55"/></pattern>'
    '<pattern id="tartan2" width="52" height="52" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
    '<rect width="52" height="52" fill="#b8242c"/>'
    '<rect x="0" y="18" width="52" height="15" fill="#174f37" opacity="0.8"/><rect x="18" y="0" width="15" height="52" fill="#174f37" opacity="0.55"/>'
    '<path d="M0 8 H52 M8 0 V52" stroke="#e8b828" stroke-width="3"/></pattern>'
    '<linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a1230"/><stop offset="0.6" stop-color="#1a2f5e"/><stop offset="1" stop-color="#2f5288"/></linearGradient>'
    '<linearGradient id="aur1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5dffb0" stop-opacity="0"/><stop offset="0.3" stop-color="#5dffb0" stop-opacity="0.55"/><stop offset="0.7" stop-color="#7ae8ff" stop-opacity="0.45"/><stop offset="1" stop-color="#b98cff" stop-opacity="0"/></linearGradient>'
    '<linearGradient id="aur2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c58cff" stop-opacity="0"/><stop offset="0.4" stop-color="#c58cff" stop-opacity="0.4"/><stop offset="1" stop-color="#5dffb0" stop-opacity="0"/></linearGradient>'
    '<radialGradient id="room" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stop-color="#fff2d6"/><stop offset="0.35" stop-color="#d8ecf8"/><stop offset="1" stop-color="#8fbde0"/></radialGradient>'
    '<linearGradient id="shell" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4fbff"/><stop offset="1" stop-color="#cfe6f6"/></linearGradient>'
    '<linearGradient id="icefloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6f4ff"/><stop offset="1" stop-color="#9cc8e8"/></linearGradient>'
    '<radialGradient id="lampglow"><stop offset="0" stop-color="#ffe9a8" stop-opacity="0.75"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#0a0f20" stop-opacity="0"/><stop offset="1" stop-color="#0a0f20" stop-opacity="0.4"/></radialGradient>'
)


# ---------------------------------------------------------------- world
STARS = [(60 + (k * 137) % 1300 - 120, 380 + (k * 251) % 560, 2 + k % 3) for k in range(46)]


def sky(t):
    o = ['<rect x="-400" y="-200" width="1900" height="1700" fill="url(#night)"/>']
    for k, (x, y, r) in enumerate(STARS):
        tw = 0.5 + 0.5 * math.sin(t * 3 + k * 1.7)
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffbe0" opacity="{0.35 + 0.6 * tw:.2f}"/>')
    # aurora ribbons
    for k, (y0, amp, grad, ph) in enumerate([(560, 70, "aur1", 0.0), (650, 50, "aur2", 1.7)]):
        pts = []
        for i in range(15):
            x = -300 + i * 120
            pts.append((x, y0 + amp * math.sin(i * 0.7 + t * 0.9 + ph)))
        top = " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        bot = " L".join(f"{x:.0f} {y + 170 + 30 * math.sin(i + t):.0f}" for i, (x, y) in reversed(list(enumerate(pts))))
        o.append(f'<path d="M{top} L{bot} Z" fill="url(#{grad})"/>')
    # far snowy hills
    o.append('<path d="M-400 1180 Q -150 1010 120 1150 Q 380 1040 640 1160 Q 900 1020 1180 1140 Q 1350 1060 1500 1120 V1500 H-400Z" fill="#c9def2" stroke="#9fbede" stroke-width="5"/>')
    o.append('<path d="M-400 1300 Q 0 1200 400 1290 Q 800 1210 1500 1290 V1500 H-400Z" fill="#e3effa"/>')
    # falling snow outside
    for k in range(40):
        x = (k * 97 + t * (18 + k % 5 * 6)) % 1700 - 300
        y = (k * 173 + t * (60 + k % 4 * 20)) % 1100 + 300
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3 + k % 3}" fill="#ffffff" opacity="0.8"/>')
    return "".join(o)


def ground():
    o = [f'<rect x="-400" y="{FLOOR}" width="1900" height="900" fill="url(#icefloor)"/>',
         f'<path d="M-400 {FLOOR} H1500" stroke="{OL}" stroke-width="7"/>',
         f'<rect x="-400" y="{FLOOR+4}" width="1900" height="28" fill="#ffffff" opacity="0.7"/>']
    # strata + ice pockets
    for y, c in ((1600, "#b9d9f0"), (1740, "#a6cceb"), (1880, "#93bfe4")):
        o.append(f'<path d="M-400 {y} Q 0 {y-24} 400 {y} T 1200 {y} T 1600 {y}" fill="none" stroke="{c}" stroke-width="14"/>')
    for (x, y, rx, ry) in [(120, 1680, 70, 34), (900, 1650, 90, 40), (520, 1830, 60, 28), (1180, 1820, 50, 24)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#dff1ff" stroke="#7fb0d8" stroke-width="5"/><ellipse cx="{x-rx*0.35:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.3:.0f}" ry="{ry*0.2:.0f}" fill="#fff" opacity="0.8"/>')
    # frozen fish in the ice
    o.append('<g transform="translate(700 1700) rotate(-8)"><rect x="-120" y="-60" width="240" height="120" rx="18" fill="#e9f7ff" stroke="#7fb0d8" stroke-width="5" opacity="0.9"/>'
             f'<path d="M-70 0 Q -20 -44 50 0 Q -20 44 -70 0Z" fill="#ff9a4a" stroke="{OL}" stroke-width="5"/><path d="M50 0 L84 -26 L80 0 L84 26Z" fill="#ff9a4a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<circle cx="-46" cy="-6" r="6" fill="#fff" stroke="{OL}" stroke-width="3"/><circle cx="-46" cy="-6" r="2.5" fill="{OL}"/><path d="M-10 -20 q8 20 0 40" stroke="#d8682a" stroke-width="4" fill="none"/>'
             '<path d="M-100 -44 l40 0 M70 40 l30 0" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.8"/></g>')
    return "".join(o)


def dome_pt(r, a):
    return DC[0] + r * math.cos(math.radians(a)), DC[1] - r * math.sin(math.radians(a))


def igloo_back(t, glow=1.0):
    o = []
    # interior
    o.append(f'<path d="M{DC[0]-RIN} {FLOOR} A{RIN} {RIN} 0 0 1 {DC[0]+RIN} {FLOOR} Z" fill="url(#room)"/>')
    # lamp glow
    fl = 1 + 0.05 * math.sin(t * 13) + 0.03 * math.sin(t * 31)
    o.append(f'<circle cx="540" cy="1090" r="{300*fl:.0f}" fill="url(#lampglow)" opacity="{glow:.2f}"/>')
    # inner faint block joints
    for a in range(10, 171, 16):
        x0, y0 = dome_pt(RIN - 2, a)
        x1, y1 = dome_pt(RIN - 60, a)
        o.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#a9cde8" stroke-width="4" opacity="0.6"/>')
    o.append(f'<path d="M{DC[0]-RIN+60} {FLOOR} A{RIN-60} {RIN-60} 0 0 1 {DC[0]+RIN-60} {FLOOR}" fill="none" stroke="#a9cde8" stroke-width="4" opacity="0.5"/>')
    # thermometer on the back wall
    o.append(f'<g transform="translate(540 1175)"><rect x="-17" y="-92" width="34" height="150" rx="17" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="-7" y="10" width="14" height="40" rx="5" fill="#3a8be8"/><circle cx="0" cy="62" r="26" fill="#3a8be8" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M-17 -60 h10 M-17 -30 h10 M-17 0 h10 M-17 30 h10" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="-8" cy="54" r="6" fill="#bfe2ff"/></g>')
    # snowflake icon next to thermometer
    o.append('<g transform="translate(612 1110)" stroke="#5aa6e8" stroke-width="7" stroke-linecap="round">'
             '<path d="M0 -30 V30 M-26 -15 L26 15 M-26 15 L26 -15"/><path d="M-8 -22 L0 -30 L8 -22 M-8 22 L0 30 L8 22" fill="none"/></g>')
    # lantern hanging from the dome top
    o.append(f'<line x1="540" y1="{DC[1]-RIN:.0f}" x2="540" y2="1040" stroke="{OL}" stroke-width="5"/>'
             f'<g transform="translate(540 1066)"><path d="M-22 -26 h44 l-6 52 h-32z" fill="#3a3550" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-14 -18 h28 l-4 38 h-20z" fill="#ffe08a"/><path d="M0 {12-10*fl:.1f} q-8 10 0 18 q8 -8 0 -18z" fill="#ff9a2a"/>'
             f'<path d="M-26 -26 h52" stroke="{OL}" stroke-width="7" stroke-linecap="round"/></g>')
    # fur mats
    for (x, rx) in ((GM[0], 160), (NM[0], 150)):
        o.append(f'<ellipse cx="{x}" cy="{FLOOR-2}" rx="{rx}" ry="24" fill="#a8743f" stroke="{OL}" stroke-width="6"/>')
        fr = " ".join(f"M{x - rx + 14 + i * 22} {FLOOR + 14} l6 12" for i in range(int(rx * 2 / 22) - 1))
        o.append(f'<path d="{fr}" stroke="#7a4f24" stroke-width="5" stroke-linecap="round"/>'
                 f'<ellipse cx="{x-30}" cy="{FLOOR-10}" rx="{rx*0.5:.0f}" ry="7" fill="#c89260" opacity="0.8"/>')
    return "".join(o)


def igloo_shell(t):
    o = []
    # outer shell ring (cut-away band)
    d = (f"M{DC[0]-ROUT} {FLOOR} A{ROUT} {ROUT} 0 0 1 {DC[0]+ROUT} {FLOOR} H{DC[0]+RIN} "
         f"A{RIN} {RIN} 0 0 0 {DC[0]-RIN} {FLOOR} Z")
    o.append(f'<path d="{d}" fill="url(#shell)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    rm = (RIN + ROUT) / 2
    o.append(f'<path d="M{DC[0]-rm} {FLOOR} A{rm} {rm} 0 0 1 {DC[0]+rm} {FLOOR}" fill="none" stroke="#9cc3e2" stroke-width="4"/>')
    for k, a in enumerate(range(6, 180, 12)):
        r0, r1 = (RIN, rm) if k % 2 == 0 else (rm, ROUT)
        x0, y0 = dome_pt(r0, a)
        x1, y1 = dome_pt(r1, a)
        o.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#9cc3e2" stroke-width="4"/>')
        a2 = a + 6
        x0, y0 = dome_pt(rm, a2)
        x1, y1 = dome_pt(r1 if k % 2 == 0 else RIN, a2)
        o.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#9cc3e2" stroke-width="4"/>')
    # snow cap on top
    o.append(f'<path d="M{DC[0]-220} {DC[1]-ROUT+52} Q {DC[0]-120} {DC[1]-ROUT-26} {DC[0]} {DC[1]-ROUT-18} Q {DC[0]+130} {DC[1]-ROUT-24} {DC[0]+230} {DC[1]-ROUT+56} '
             f'Q {DC[0]+150} {DC[1]-ROUT+30} {DC[0]+90} {DC[1]-ROUT+44} Q {DC[0]+30} {DC[1]-ROUT+20} {DC[0]-40} {DC[1]-ROUT+40} Q {DC[0]-130} {DC[1]-ROUT+22} {DC[0]-220} {DC[1]-ROUT+52}Z" '
             f'fill="#ffffff" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    # entrance arch (right side) — opening to the outside
    ax0, ax1, top = DOOR_X0, DOOR_X1, DOOR_TOP
    rr = (ax1 - ax0) / 2
    o.append(f'<path d="M{ax0-26} {FLOOR} V{top} A{rr+26} {rr+26} 0 0 1 {ax1+26} {top} V{FLOOR}Z" fill="#e8f5ff" stroke="{OL}" stroke-width="7"/>')
    for k in range(5):
        a = 180 - k * 45
        x0 = (ax0 + ax1) / 2 + rr * math.cos(math.radians(a))
        y0 = top - rr * math.sin(math.radians(a))
        x1 = (ax0 + ax1) / 2 + (rr + 26) * math.cos(math.radians(a))
        y1 = top - (rr + 26) * math.sin(math.radians(a))
        o.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#9cc3e2" stroke-width="4"/>')
    hole = f"M{ax0} {FLOOR} V{top} A{rr} {rr} 0 0 1 {ax1} {top} V{FLOOR}Z"
    o.append(f'<path d="{hole}" fill="#10204a"/>')
    # outside through the door: aurora sliver + snow ground + falling snow
    o.append(f'<clipPath id="doorclip"><path d="{hole}"/></clipPath>')
    inner = [f'<path d="M{ax0} {top-40} Q {ax0+70} {top-90+20*math.sin(t)} {ax1} {top-50}" stroke="#5dffb0" stroke-width="30" opacity="0.35" fill="none"/>',
             f'<path d="M{ax0} {FLOOR-40} Q {ax0+70} {FLOOR-70} {ax1} {FLOOR-46} V{FLOOR} H{ax0}Z" fill="#dcecf8"/>']
    for k in range(8):
        x = ax0 + (k * 41 + t * 30) % (ax1 - ax0)
        y = top - 60 + (k * 67 + t * 90) % 220
        inner.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4" fill="#fff"/>')
    o.append(f'<g clip-path="url(#doorclip)">{"".join(inner)}</g>')
    o.append(f'<path d="{hole}" fill="none" stroke="{OL}" stroke-width="7"/>')
    # icicles on the outer rim of the door
    for k, x in enumerate((ax0 - 20, ax0 + 10, ax1 - 4, ax1 + 22)):
        y = top - rr * 0.15 if k in (1, 2) else top + 10
        o.append(f'<path d="M{x-7} {y} L{x} {y+26+k%2*10} L{x+7} {y}Z" fill="#cfefff" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


# ---------------------------------------------------------------- blanket
def folded_blanket(x, y, glow=0.0, t=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale(0.74)">']
    if glow > 0:
        o.append(f'<ellipse cx="0" cy="-20" rx="{140+10*math.sin(t*8):.0f}" ry="70" fill="#fff6a8" opacity="{0.45*glow:.2f}"/>')
    for k in range(3):
        yy = -k * 24
        o.append(f'<rect x="{-92+k*3}" y="{yy-24}" width="{184-k*6}" height="28" rx="12" fill="url(#tartan)" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M-80 -68 h40" stroke="#fff" stroke-width="5" opacity="0.6" stroke-linecap="round"/>')
    o.append(f'<path d="M-92 -10 l-10 6 m10 -6 l-8 12 M92 -10 l10 6 m-10 -6 l8 12" stroke="{YARN}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def strip(p0, p1, w, t, slack=0.0):
    """blanket stretched between two points (tartan band with wavy edges + fringe)."""
    x0, y0 = p0
    x1, y1 = p1
    L = math.hypot(x1 - x0, y1 - y0) + 1e-6
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    n = 14
    top, bot = [], []
    for i in range(n + 1):
        u = i / n
        sag = slack * 4 * u * (1 - u)
        wav = 7 * math.sin(u * 9 + t * 14)
        cx, cy = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + sag
        ww = w * (0.75 + 0.25 * math.sin(math.pi * u))
        top.append((cx + nx * (ww / 2 + wav), cy + ny * (ww / 2 + wav)))
        bot.append((cx - nx * (ww / 2 - wav), cy - ny * (ww / 2 - wav)))
    pts = top + bot[::-1]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    o = [f'<path d="{d}" fill="url(#tartan)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>']
    # folds
    for u in (0.3, 0.55, 0.8):
        i = int(u * n)
        a, b = top[i], bot[i]
        o.append(f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="#8a1a22" stroke-width="4" opacity="0.45"/>')
    return "".join(o)


def bundle(x, y, s=1.0, rot=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M-62 -20 Q -70 -52 -30 -50 Q -6 -70 22 -50 Q 66 -54 60 -16 Q 78 14 46 34 Q 10 52 -26 38 Q -72 30 -62 -20Z" fill="url(#tartan)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M-36 -20 q20 14 46 -4 M-20 16 q24 6 40 -12" stroke="#8a1a22" stroke-width="5" fill="none" opacity="0.5"/>'
            f'<path d="M46 34 l10 14 M36 40 l4 16" stroke="{YARN}" stroke-width="4" stroke-linecap="round"/></g>')


def wrap_svg(ctx, x, y, r, rot, sx, sy, amount, u=0.0, oy=0.15, rxf=0.72, ryf=0.5, t=0.0, flap=True):
    """cozy burrito wrap around a character, face peeking out. amount: wrapping progress (sector),
    u: unravel progress (eaten away from the bottom)."""
    if amount <= 0.001 or u >= 0.999:
        return ""
    R = r * 1.13
    fy = r * oy
    frx, fry = r * rxf, r * ryf
    body = (f"M{-R:.1f} 0 A{R:.1f} {R:.1f} 0 1 0 {R:.1f} 0 A{R:.1f} {R:.1f} 0 1 0 {-R:.1f} 0Z "
            f"M{-frx:.1f} {fy:.1f} A{frx:.1f} {fry:.1f} 0 1 1 {frx:.1f} {fy:.1f} A{frx:.1f} {fry:.1f} 0 1 1 {-frx:.1f} {fy:.1f}Z")
    inner = [f'<path d="{body}" fill="url(#tartan)" fill-rule="evenodd" stroke="{OL}" stroke-width="7"/>',
             f'<ellipse cx="0" cy="{fy:.1f}" rx="{frx+6:.1f}" ry="{fry+6:.1f}" fill="none" stroke="#8a1a22" stroke-width="7" opacity="0.6"/>',
             f'<path d="M{-R*0.75:.1f} {-R*0.62:.1f} Q 0 {-R*1.02:.1f} {R*0.75:.1f} {-R*0.62:.1f}" fill="none" stroke="#ffffff" stroke-width="7" opacity="0.25"/>']
    if flap:
        inner.append(f'<path d="M{-R*0.98:.1f} {R*0.18:.1f} Q {-R*0.2:.1f} {R*0.5:.1f} {R*0.78:.1f} {R*0.62:.1f} L{R*0.62:.1f} {R*0.84:.1f} Q {-R*0.25:.1f} {R*0.78:.1f} {-R*0.9:.1f} {R*0.44:.1f}Z" '
                     f'fill="url(#tartan2)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
        for k in range(4):
            fx = R * 0.66 + k * 5
            fyy = R * 0.66 + k * 6
            inner.append(f'<path d="M{fx:.1f} {fyy:.1f} l{12+k*2} {8+k}" stroke="{YARN}" stroke-width="4" stroke-linecap="round"/>')
    g = "".join(inner)
    if amount < 0.999:
        cid = ctx.uid("ws")
        a0 = 90.0
        a1 = a0 + 360 * amount
        pts = ["0 0"]
        for i in range(25):
            a = math.radians(lerp(a0, a1, i / 24))
            pts.append(f"{R*1.6*math.cos(a):.1f} {R*1.6*math.sin(a):.1f}")
        ctx.defs.append(f'<clipPath id="{cid}"><path d="M{" L".join(pts)}Z"/></clipPath>')
        g = f'<g clip-path="url(#{cid})">{g}</g>'
    if u > 0.001:
        cid = ctx.uid("wu")
        cut = R - u * 2 * R
        zz = " ".join(f"L{-R*1.2 + i*R*0.2:.1f} {cut + (10 if i % 2 else -10):.1f}" for i in range(13))
        ctx.defs.append(f'<clipPath id="{cid}"><path d="M{-R*1.3:.1f} {-R*1.3:.1f} H{R*1.3:.1f} V{cut:.1f} {zz} Z"/></clipPath>')
        g = f'<g clip-path="url(#{cid})">{g}</g>'
        # raw knit edge
        xs = math.sqrt(max(0.0, R * R - cut * cut))
        if xs > 4:
            pts = []
            for i in range(17):
                px = -xs + 2 * xs * i / 16
                pts.append(f"{px:.1f} {cut + 7 * math.sin(i * 1.9 + t * 20):.1f}")
            g += f'<path d="M{" L".join(pts)}" fill="none" stroke="{YARN}" stroke-width="7" stroke-linecap="round"/>'
            for i in range(5):
                px = -xs * 0.8 + 1.6 * xs * i / 4
                g += f'<path d="M{px:.1f} {cut:.1f} q6 14 0 20 q-6 -6 0 -20" fill="none" stroke="{YARN}" stroke-width="4"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">{g}</g>'


def yarn_heap(x, y, h, rot, t):
    """yarn wound round grumpo + pile at his feet (h 0..1)."""
    if h <= 0.001:
        return ""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    n = int(1 + 6 * h)
    for i in range(n):
        yy = GR * 0.97 - i * 13
        rx = math.sqrt(max(0.0, (GR * 1.06) ** 2 - yy ** 2)) + 6
        if rx < 20:
            continue
        tilt = 8 * math.sin(i * 2.1)
        d = f"M{-rx:.1f} {yy:.1f} A{rx:.1f} 16 {tilt:.1f} 0 0 {rx:.1f} {yy:.1f}"
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="{YARN}" stroke-width="7" stroke-linecap="round"/>')
    o.append('</g>')
    # pile at the feet (not rotating)
    ph = 10 + 50 * h
    pw = 80 + 120 * h
    o.append(f'<g transform="translate({x:.1f} {FLOOR})">')
    o.append(f'<path d="M{-pw:.1f} 0 Q {-pw*0.8:.1f} {-ph*1.4:.1f} 0 {-ph*1.2:.1f} Q {pw*0.8:.1f} {-ph*1.4:.1f} {pw:.1f} 0Z" fill="{YARN}" stroke="{OL}" stroke-width="6"/>')
    for i in range(int(3 + 9 * h)):
        cx = -pw * 0.75 + (i * 53) % (pw * 1.5)
        cy = -ph * (0.3 + 0.5 * ((i * 7) % 5) / 5)
        o.append(f'<path d="M{cx-16:.1f} {cy:.1f} a16 11 0 1 1 30 4" fill="none" stroke="#8a1a22" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, red=0.0, look=(0, 0)):
    ink = mix_hex(INK, "#3a0505", red)
    base = mix_hex("#9466e0", "#ff6a52", red)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    if kind == "sleep":
        o.append(cover + f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -18 Q -44 -10 -18 -8 M70 -18 Q 44 -10 18 -8" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="62" rx="{9+3*math.sin(t*3):.1f}" ry="{11+4*math.sin(t*3):.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "cozy":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -22 Q -44 -14 -18 -10 M70 -22 Q 44 -14 18 -10" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-26 58 q26 18 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 '<ellipse cx="-74" cy="46" rx="16" ry="8" fill="#ff7fa0" opacity="0.55"/><ellipse cx="74" cy="46" rx="16" ry="8" fill="#ff7fa0" opacity="0.55"/>')
    elif kind == "chatter":
        tw = 4 * math.sin(t * 70)
        o.append(f'<path d="M-70 -40 Q -40 -56 -12 -34 M12 -34 Q 40 -56 70 -40" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<rect x="-36" y="{56+tw:.1f}" width="72" height="{26-tw:.1f}" rx="8" fill="#ffffff" stroke="{ink}" stroke-width="6"/>'
                 f'<path d="M-36 {69:.1f} h72 M-12 {56+tw:.1f} v{26-tw:.1f} M12 {56+tw:.1f} v{26-tw:.1f}" stroke="{ink}" stroke-width="3"/>')
    elif kind == "dizzy":
        sp = t * 600
        for ex_ in (-38, 38):
            o.append(f'<ellipse cx="{ex_}" cy="16" rx="21" ry="23" fill="#ffffff" stroke="{OL}" stroke-width="3"/>'
                     f'<g transform="translate({ex_} 16) rotate({sp:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a7 7 0 1 1 -14 0 a11 11 0 1 1 22 0" fill="none" stroke="{ink}" stroke-width="4.5" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-72 -30 Q -44 -38 -16 -28 M72 -30 Q 44 -38 16 -28" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-24 72 q8 -8 16 0 t16 0 t16 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "sad":
        o.append(f'<path d="M-70 -20 Q -44 -34 -16 -46 M70 -20 Q 44 -34 16 -46" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-26 80 q26 -22 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 8 l20 10 l-20 10 M58 8 l-20 10 l20 10" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-78 -36 L -20 -8 M78 -36 L 20 -8" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<rect x="-44" y="54" width="88" height="36" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/><path d="M-40 72 h80 M-14 56 v32 M14 56 v32" stroke="{ink}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def g_frost(x, y, s, rot, sx, sy, k, t):
    if k <= 0.01:
        return ""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})" opacity="{k:.2f}">',
         '<circle r="130" fill="#bfe8ff" opacity="0.5"/>',
         '<path d="M-110 -60 Q -100 -118 -40 -128 Q 20 -136 70 -112 Q 104 -96 116 -58 Q 90 -78 60 -70 Q 30 -96 0 -84 Q -30 -100 -60 -76 Q -90 -84 -110 -60Z" fill="#ffffff" stroke="#9fd2f2" stroke-width="5"/>']
    for (ix, L) in ((-64, 30), (-46, 22), (-28, 34), (24, 28), (44, 36), (62, 22)):
        o.append(f'<path d="M{ix-7} -20 L{ix} {-20+L} L{ix+7} -20Z" fill="#dff4ff" stroke="#6fb4e0" stroke-width="3"/>')
    for (sx_, sy_) in ((-80, 60), (90, 40), (40, -60)):
        tw = 0.5 + 0.5 * math.sin(t * 6 + sx_)
        o.append(f'<path d="M{sx_} {sy_-12} V{sy_+12} M{sx_-12} {sy_} H{sx_+12}" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="{tw:.2f}"/>')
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
    if kind == "frown":
        o.append(eyes + cheeks + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sad":
        o.append(eyes + cheeks + f'<path d="M-24 -16 l12 -5 M24 -16 l-12 -5" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-8 18 q8 -7 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "chatter":
        tw = 2 * math.sin(t * 70)
        o.append(eyes + cheeks + f'<path d="M-24 -18 l12 -4 M24 -18 l-12 -4" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<rect x="-10" y="{10+tw:.1f}" width="20" height="{10-tw:.1f}" rx="3" fill="#fff" stroke="{d}" stroke-width="2.5"/>'
                 f'<path d="M-10 15 h20 M0 {10+tw:.1f} v{10-tw:.1f}" stroke="{d}" stroke-width="1.8"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="-3" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="-3" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-6 12 q10 7 18 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sleep":
        o.append(cheeks + f'<path d="M-20 -2 q6 5 12 0 M8 -2 q6 5 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="15" rx="{3.5+1*math.sin(t*3):.1f}" ry="{4.5+1.2*math.sin(t*3):.1f}" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>')
    elif kind == "cozy":
        o.append(cheeks + '<ellipse cx="-28" cy="10" rx="9" ry="5" fill="#ff7fa0" opacity="0.5"/><ellipse cx="28" cy="10" rx="9" ry="5" fill="#ff7fa0" opacity="0.5"/>'
                 f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-9 10 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "squish":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-10 16 q10 -8 20 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="-5" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="-5" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="-9" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="-9" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    o.append('</g>')
    return "".join(o)


def n_icicle(x, y, r, k):
    if k <= 0.01:
        return ""
    L = 18 + 46 * k
    yy = y + r * 0.42
    return (f'<path d="M{x-12:.1f} {yy:.1f} L{x+2:.1f} {yy+L:.1f} L{x+12:.1f} {yy:.1f}Z" fill="#dff4ff" stroke="#3a7ab0" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M{x-4:.1f} {yy+4:.1f} L{x+0:.1f} {yy+L*0.6:.1f}" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')


def puff(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    r = (14 + 22 * p) * s
    return (f'<g opacity="{0.8*(1-p):.2f}"><circle cx="{x+30*p*s:.1f}" cy="{y-40*p*s:.1f}" r="{r:.1f}" fill="#ffffff"/>'
            f'<circle cx="{x+50*p*s:.1f}" cy="{y-30*p*s:.1f}" r="{r*0.6:.1f}" fill="#ffffff"/></g>')


def zzz(x, y, t, s=1.0):
    o = []
    for k in range(3):
        p = ((t * 0.7) + k / 3) % 1
        sz = (34 + 26 * p) * s
        o.append(f'<text x="{x + 60*p*s + 20*math.sin(p*6):.1f}" y="{y - 140*p*s:.1f}" font-family="DejaVu Sans" font-weight="bold" font-size="{sz:.0f}" '
                 f'fill="#ffffff" stroke="{OL}" stroke-width="5" paint-order="stroke" opacity="{min(1, (1-p)*2):.2f}">Z</text>')
    return "".join(o)


def bulb(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    sc = eback(min(1, p * 4)) * (1 if p < 0.8 else (1 - p) / 0.2)
    rays = "".join(f'<path d="M{46*math.cos(math.radians(a)):.1f} {-10+46*math.sin(math.radians(a)):.1f} l{14*math.cos(math.radians(a)):.1f} {14*math.sin(math.radians(a)):.1f}" stroke="#ffcf2a" stroke-width="6" stroke-linecap="round"/>'
                   for a in range(-160, 0, 32))
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})">{rays}'
            f'<circle cx="0" cy="-10" r="30" fill="#fff6a0" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-14" y="16" width="28" height="22" rx="5" fill="#b8b8c8" stroke="{OL}" stroke-width="5"/>'
            '<path d="M-8 -6 q8 -12 16 0" stroke="#ffb020" stroke-width="4" fill="none"/></g>')


def sweat(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    return f'<path d="M{x:.1f} {y+10*p:.1f} q10 16 0 24 q-10 -8 0 -24z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p*0.6:.2f}"/>'


def sparkle(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f}) rotate({p*90:.0f})">'
            '<path d="M0 -30 L7 -7 L30 0 L7 7 L0 30 L-7 7 L-30 0 L-7 -7Z" fill="#fffbe0" stroke="#ffb020" stroke-width="4" stroke-linejoin="round"/></g>')


# ---------------------------------------------------------------- penguin
def penguin(x, y, s=1.0, rot=0.0, flip=1, face="happy", sweater=0.0, needles=False, wave=0.0, t=0.0, look=(0, 0), pull=False):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*flip:.3f} {s:.3f})">']
    # feet
    o.append(f'<ellipse cx="-22" cy="-4" rx="22" ry="9" fill="#ff9a2a" stroke="{OL}" stroke-width="5"/><ellipse cx="22" cy="-4" rx="22" ry="9" fill="#ff9a2a" stroke="{OL}" stroke-width="5"/>')
    # back flipper
    o.append(f'<path d="M-46 -110 Q -78 -70 -66 -40 Q -52 -60 -44 -80Z" fill="#2a2f45" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # body
    o.append(f'<ellipse cx="0" cy="-82" rx="56" ry="80" fill="#2a2f45" stroke="{OL}" stroke-width="6"/>')
    o.append('<ellipse cx="-14" cy="-120" rx="16" ry="9" fill="#ffffff" opacity="0.25" transform="rotate(-30 -14 -120)"/>')
    o.append(f'<ellipse cx="6" cy="-66" rx="38" ry="58" fill="#ffffff" stroke="#d6dbe6" stroke-width="3"/>')
    if sweater > 0:
        o.append(f'<g opacity="{sweater:.2f}"><path d="M-56 -100 Q 0 -86 56 -100 Q 62 -40 50 -12 Q 0 0 -50 -12 Q -62 -40 -56 -100Z" fill="url(#tartan)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M-52 -98 Q 0 -80 52 -98" fill="none" stroke="#1f6b4a" stroke-width="12"/>'
                 f'<path d="M-48 -20 Q 0 -8 48 -20" fill="none" stroke="#1f6b4a" stroke-width="9"/></g>')
    # face
    lx, ly = look
    if face == "wink":
        o.append(f'<circle cx="-8" cy="-126" r="9" fill="#fff" stroke="{OL}" stroke-width="3"/><circle cx="{-6+lx*3:.1f}" cy="-125" r="4.5" fill="{OL}"/>'
                 f'<path d="M14 -126 q8 -8 16 0" fill="none" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="-8" cy="-126" r="9" fill="#fff" stroke="{OL}" stroke-width="3"/><circle cx="22" cy="-126" r="9" fill="#fff" stroke="{OL}" stroke-width="3"/>'
                 f'<circle cx="{-6+lx*3:.1f}" cy="{-125+ly*3:.1f}" r="4.5" fill="{OL}"/><circle cx="{24+lx*3:.1f}" cy="{-125+ly*3:.1f}" r="4.5" fill="{OL}"/>')
    o.append('<ellipse cx="-22" cy="-108" rx="7" ry="4" fill="#ff7fa0" opacity="0.6"/><ellipse cx="34" cy="-108" rx="7" ry="4" fill="#ff7fa0" opacity="0.6"/>')
    o.append(f'<path d="M0 -114 L24 -106 L0 -98Z" fill="#ffb02a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    if pull:
        o.append(f'<path d="M22 -106 L4 -104" stroke="{YARN}" stroke-width="5"/>')
    # front flipper (waves)
    fa = -70 * wave if wave > 0 else 0
    o.append(f'<g transform="translate(44 -110) rotate({fa:.1f})"><path d="M0 0 Q 30 30 22 70 Q 6 50 -4 20Z" fill="#2a2f45" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             + (f'<path d="M2 6 Q 26 30 20 60" fill="none" stroke="#1f6b4a" stroke-width="0"/>' if sweater else "") + '</g>')
    if needles:
        sp = math.sin(t * 50) * 14
        o.append(f'<g transform="translate(20 -60)"><line x1="-40" y1="{-30+sp:.1f}" x2="40" y2="{30-sp:.1f}" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
                 f'<line x1="-40" y1="{-30+sp:.1f}" x2="40" y2="{30-sp:.1f}" stroke="#c8d0dc" stroke-width="5" stroke-linecap="round"/>'
                 f'<line x1="-40" y1="{30-sp:.1f}" x2="40" y2="{-30+sp:.1f}" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
                 f'<line x1="-40" y1="{30-sp:.1f}" x2="40" y2="{-30+sp:.1f}" stroke="#c8d0dc" stroke-width="5" stroke-linecap="round"/>'
                 f'<circle cx="-40" cy="{-30+sp:.1f}" r="7" fill="#ffd23c" stroke="{OL}" stroke-width="3"/><circle cx="-40" cy="{30-sp:.1f}" r="7" fill="#ffd23c" stroke="{OL}" stroke-width="3"/></g>')
    if sweater > 0:
        # bobble hat
        o.append(f'<g opacity="{sweater:.2f}"><path d="M-46 -140 Q -44 -196 4 -198 Q 50 -196 50 -140Z" fill="url(#tartan)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<rect x="-52" y="-150" width="108" height="20" rx="10" fill="#1f6b4a" stroke="{OL}" stroke-width="5"/>'
                 f'<circle cx="4" cy="-206" r="18" fill="#ffffff" stroke="{OL}" stroke-width="5"/></g>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- characters
def tiptoe(t, a, b, x0, x1, hop=14, steps=6):
    p = seg(t, a, b)
    x = lerp(x0, x1, eio(p))
    ph = p * steps
    yb = -hop * abs(math.sin(ph * math.pi))
    rot = 6 * math.sin(ph * math.pi)
    return x, yb, rot


def grumpo_state(t):
    g = dict(x=GM[0], y=GM[1], ex="grumpy", face=None, sx=1.0, sy=1.0, rot=0.0, look=(0.0, 0.0), red=0.0,
             hl=None, hr=None, wrap=0.0, frost=0.0, hold=None, heap=0.0, puff=True)
    # ---- 0: shiver, see blanket, dive
    if t < T_DIVE0:
        g["face"] = "chatter"
        g["x"] += 3 * math.sin(t * 80)
        if t >= T_LOOK:
            g["face"] = None
            g["ex"] = "shock"
            g["look"] = (0.9, 0.7)
            a, b = squash(t, T_LOOK, 0.25, 0.1)
            g["sx"], g["sy"] = a, b
        return g
    if t < T_GRAB:
        q = eout(seg(t, T_DIVE0, T_GRAB))
        g["x"] = lerp(GM[0], 375, q)
        g["y"] = GM[1] - 30 * math.sin(math.pi * q)
        g["rot"] = 12 * math.sin(math.pi * q)
        g["ex"] = "angry"
        g["look"] = (1, 0.8)
        g["hr"] = (lerp(GM[0] + 100, 452, q), lerp(GM[1] + 40, 1420, q))
        return g
    # ---- tug
    if t < T_YANK:
        k = t - T_TUG0
        d = 22 * math.sin(k * 7.5) * seg(t, T_TUG0, T_TUG0 + 0.2)
        g["x"] = 372 - d
        g["rot"] = -8 - 4 * math.sin(k * 7.5)
        g["face"] = "strain"
        g["red"] = 0.15 + 0.45 * seg(t, T_TUG0, T_YANK)
        g["hr"] = (g["x"] + 118, 1372)
        g["hl"] = (g["x"] + 84, 1400)
        g["puff"] = False
        return g
    # ---- yank, gets hit by falling nibbo
    if t < T_WR0:
        q = eout(seg(t, T_YANK, T_YANK + 0.15))
        g["x"] = lerp(372, GM[0], q)
        g["rot"] = lerp(-8, -16, q) * (1 - seg(t, T_YANK + 0.2, T_YANK + 0.5))
        g["ex"] = "smug"
        g["look"] = (-0.4, -0.8)
        g["red"] = 0.6 * (1 - seg(t, T_YANK, T_YANK + 0.5))
        g["hold"] = "bundle"
        if t >= T_HEAD:
            g["ex"] = "shock"
            g["look"] = (0, -1)
            a, b = squash(t, T_HEAD, 0.3, 0.25)
            g["sx"], g["sy"] = a, b
        g["puff"] = False
        return g
    # ---- spin wrap
    if t < T_WR1:
        q = eio(seg(t, T_WR0, T_WR1))
        g["rot"] = 360 * q
        g["wrap"] = q
        g["face"] = "cozy" if q > 0.6 else None
        g["ex"] = "smug"
        g["hold"] = "bundle_shrink"
        g["hs"] = 1 - q
        g["puff"] = False
        return g
    # ---- cozy / asleep
    if t < T_RUN0:
        g["wrap"] = 1.0
        g["face"] = "cozy" if t < T_SLEEP else "sleep"
        g["puff"] = False
        if T_SNORT <= t < T_SNORT + 0.35:
            a, b = squash(t, T_SNORT, 0.35, 0.18)
            g["sx"], g["sy"] = b, a
        if t >= T_SLEEP:
            g["rot"] = 4 * math.sin((t - T_SLEEP) * 2.2)
        return g
    # ---- unrolled by nibbo
    if t < T_RUN1 + 0.3:
        q = eio(seg(t, T_RUN0, T_RUN1))
        g["wrap"] = 1 - q
        g["rot"] = -720 * q
        g["face"] = "sleep"
        g["puff"] = False
        if t >= T_RUN1:
            a, b = squash(t, T_RUN1, 0.3, 0.12)
            g["sx"], g["sy"] = a, b
        return g
    # ---- asleep, freezing; icicle bonk
    if t < T_ICBONK:
        g["face"] = "sleep"
        f = seg(t, T_FROST0, T_FROST1)
        g["frost"] = f
        g["x"] += (1 + 5 * f) * math.sin(t * 70)
        g["rot"] = 3 * math.sin((t - T_SLEEP) * 2.2) * (1 - f)
        return g
    if t < T_GS0:
        g["ex"] = "shock"
        g["look"] = (0, -1)
        a, b = squash(t, T_ICBONK, 0.3, 0.25)
        g["sx"], g["sy"] = a, b
        g["frost"] = 1 - seg(t, T_CRACK, T_CRACK + 0.15)
        if t >= T_GLARE:
            g["ex"] = "angry"
            g["look"] = (1, 0.2)
            g["red"] = 0.7 * seg(t, T_GLARE, T_GLARE + 0.3)
        if t >= T_CRACK:
            a, b = squash(t, T_CRACK, 0.25, 0.15)
            g["sx"], g["sy"] = a, b
        return g
    # ---- grumpo sneaks over
    if t < T_REACH:
        x, yb, r = tiptoe(t, T_GS0, T_GS1, GM[0], 470, 16, 6)
        g["x"], g["y"], g["rot"] = x, GM[1] + yb, r
        g["ex"] = "suspicious"
        g["look"] = (1, 0.4)
        g["red"] = 0.7 * (1 - seg(t, T_GS0, T_GS0 + 0.4))
        if t >= T_SPARK:
            g["ex"] = "smug"
            g["look"] = (1, 1)
        g["hl"] = (x - 112, GM[1] + 30 + yb)
        g["hr"] = (x + 112, GM[1] + 30 + yb)
        return g
    if t < T_LAST:
        g["x"] = 470
        g["ex"] = "smug" if t < T_NGRAB else None
        g["face"] = None if t < T_NGRAB else "strain"
        g["look"] = (1, 1)
        g["red"] = 0.45 * seg(t, T_NGRAB, T_NGRAB + 0.4)
        if t < T_PULL0:
            q = eio(seg(t, T_REACH, T_PULL0))
            g["hr"] = (lerp(470 + 112, THREAD[0] - 18, q), lerp(GM[1] + 30, THREAD[1] - 8, q))
            g["hl"] = (470 - 112, GM[1] + 30)
        else:
            fr = 2.6 if t < T_NGRAB else 6.0
            ph = (t - T_PULL0) * fr
            a = 0.5 + 0.5 * math.sin(ph * math.pi * 2)
            b = 0.5 + 0.5 * math.sin(ph * math.pi * 2 + math.pi)
            g["hr"] = (lerp(640, 585, a), lerp(1420, 1330, a))
            g["hl"] = (lerp(635, 580, b), lerp(1430, 1340, b))
            g["rot"] = -4 * math.sin(ph * math.pi * 2)
        g["heap"] = unravel_u(t)
        g["puff"] = False
        return g
    # ---- after: heap of yarn
    g["x"] = 470
    g["heap"] = 1.0
    g["puff"] = False
    if t < T_SPIN0:
        g["ex"] = "shock"
        g["look"] = (0.3, 1)
        if t >= T_HEAP_Q + 0.25:
            g["ex"] = "grumpy"
            g["look"] = (1, 0)
        if t >= T_P0 + 0.2:
            g["look"] = (1, 0.6)
            g["ex"] = "suspicious"
        return g
    if t < T_SPIN1 + 0.8:
        q = seg(t, T_SPIN0, T_SPIN1)
        g["rot"] = 1080 * eio(q)
        g["heap"] = 1 - eio(q)
        g["face"] = "dizzy" if t > T_SPIN0 + 0.2 else None
        g["ex"] = "shock"
        if t >= T_SPIN1:
            g["rot"] = 1080 + 10 * math.sin((t - T_SPIN1) * 14) * (1 - seg(t, T_SPIN1, T_SPIN1 + 0.8))
        return g
    g["heap"] = 0.0
    g["puff"] = True
    g["ex"] = "shock" if t < T_WAVE0 + 0.3 else "angry"
    g["look"] = (1, -0.2)
    g["x"] += 3 * math.sin(t * 80)
    return g


def unravel_u(t):
    if t < T_PULL0:
        return 0.0
    if t < T_NGRAB:
        return 0.2 * seg(t, T_PULL0, T_NGRAB)
    return 0.2 + 0.8 * ein(seg(t, T_NGRAB, T_LAST)) ** 0.6


def nibbo_state(t):
    n = dict(x=NM[0], y=NM[1], ex="happy", face=None, sx=1.0, sy=1.0, rot=0.0, look=(0.0, 0.0),
             hl=None, hr=None, wrap=0.0, u=0.0, icicle=0.0, puff=True)
    if t < T_DIVE0:
        n["face"] = "chatter"
        n["x"] += 3 * math.sin(t * 77 + 1)
        if t >= T_LOOK:
            n["face"] = "gasp"
            n["look"] = (-1, 0.6)
        return n
    if t < T_GRAB:
        q = eout(seg(t, T_DIVE0, T_GRAB))
        n["x"] = lerp(NM[0], 712, q)
        n["y"] = NM[1] - 30 * math.sin(math.pi * q)
        n["rot"] = -12 * math.sin(math.pi * q)
        n["face"] = "frown"
        n["look"] = (-1, 0.6)
        n["hl"] = (lerp(NM[0] - 90, 628, q), lerp(NM[1] + 40, 1420, q))
        return n
    if t < T_YANK:
        k = t - T_TUG0
        d = 22 * math.sin(k * 7.5) * seg(t, T_TUG0, T_TUG0 + 0.2)
        n["x"] = 712 - d
        n["rot"] = 8 - 4 * math.sin(k * 7.5)
        n["face"] = "frown"
        n["look"] = (-1, 0.3)
        n["hl"] = (n["x"] - 100, 1380)
        n["hr"] = (n["x"] - 80, 1404)
        n["puff"] = False
        return n
    if t < T_SPLAT:
        q = seg(t, T_YANK, T_SPLAT)
        x, y = arc(eout(q), (712, NM[1]), (357, 1095), 150)
        n["x"], n["y"] = x, y
        n["rot"] = -400 * q
        n["face"] = "gasp"
        if t < T_LET:
            n["hl"] = (x - 90, y + 20)
        n["puff"] = False
        return n
    if t < T_PEEL:
        n["x"], n["y"] = 357, 1095
        n["rot"] = 63
        k = seg(t, T_SPLAT, T_SPLAT + 0.12)
        n["sx"], n["sy"] = lerp(1, 0.55, eout(k)), lerp(1, 1.22, eout(k))
        n["face"] = "squish"
        n["puff"] = False
        return n
    if t < T_HEAD:
        q = seg(t, T_PEEL, T_HEAD)
        n["x"] = lerp(357, 360, q)
        n["y"] = lerp(1095, GM[1] - GR - NR * 0.85, ein(q))
        n["rot"] = lerp(63, 0, eout(q))
        n["sx"], n["sy"] = lerp(0.55, 1, eout(q)), lerp(1.22, 1, eout(q))
        n["face"] = "squish"
        n["puff"] = False
        return n
    if t < T_LAND:
        q = seg(t, T_HEAD, T_LAND)
        x, y = arc(q, (360, GM[1] - GR - NR * 0.85), (595, NM[1]), 170)
        n["x"], n["y"] = x, y
        n["rot"] = 360 * q
        n["ex"] = "dizzy"
        if t < T_HEAD + 0.1:
            n["sx"], n["sy"] = 1.2, 0.8
        n["puff"] = False
        return n
    if t < T_HOP0:
        n["x"] = 595
        a, b = squash(t, T_LAND, 0.3, 0.25)
        n["sx"], n["sy"] = a, b
        n["ex"] = "dizzy"
        n["puff"] = False
        return n
    if t < T_HOP1:
        q = seg(t, T_HOP0, T_HOP1)
        x, y = arc(eio(q), (595, NM[1]), (NM[0], NM[1]), 70)
        n["x"], n["y"] = x, y
        n["face"] = "sad"
        n["look"] = (-1, 0)
        return n
    # ---- shivering, icicle, idea
    if t < T_SNK0:
        n["face"] = "chatter" if t < T_ICN1 else "sad"
        n["look"] = (-1, 0)
        n["x"] += 4 * math.sin(t * 77)
        n["icicle"] = seg(t, T_ICN0, T_ICN1)
        if t >= T_IDEA:
            n["face"] = "sly"
            n["look"] = (-1, 0)
        return n
    # ---- sneak
    if t < T_PINCH:
        n["icicle"] = 1.0
        n["face"] = "sly"
        n["look"] = (-1, 0.3)
        if t < T_SNORT:
            x, yb, r = tiptoe(t, T_SNK0, T_SNORT, NM[0], 655, 12, 4)
        elif t < T_SNK_RES:
            x, yb, r = 655, 0, 0
            n["face"] = "gasp"
            n["sx"], n["sy"] = 0.94, 1.06
        else:
            x, yb, r = tiptoe(t, T_SNK_RES, T_SNK1, 655, 592, 12, 2)
        n["x"], n["y"], n["rot"] = x, NM[1] + yb, -r
        n["hl"] = (x - 96, NM[1] + 10 + yb)
        n["hr"] = (x + 96, NM[1] + 10 + yb)
        if t >= T_SNK1:
            q = eio(seg(t, T_SNK1, T_PINCH))
            n["hl"] = (lerp(x - 96, 474, q), lerp(NM[1] + 10, 1404, q))
        n["puff"] = False
        return n
    if t < T_RUN1:
        q = eio(seg(t, T_RUN0, T_RUN1))
        x = lerp(592, NM[0], q)
        n["x"] = x
        n["y"] = NM[1] - 10 * abs(math.sin(q * math.pi * 4))
        n["rot"] = -8
        n["icicle"] = 1.0
        n["face"] = "sly"
        n["look"] = (-1, 0)
        n["hl"] = (x - 98, NM[1] + 30)
        n["puff"] = False
        return n
    # ---- nibbo wraps himself
    if t < T_NWR1:
        q = eio(seg(t, T_NWR0, T_NWR1))
        n["wrap"] = q
        n["rot"] = 360 * q
        n["icicle"] = 1 - seg(t, T_NWR0, T_NWR0 + 0.3)
        n["face"] = "cozy"
        if t < T_NWR0:
            n["hl"] = (NM[0] - 98, NM[1] + 30)
        n["puff"] = False
        return n
    if t < T_NWAKE:
        n["wrap"] = 1.0
        n["face"] = "cozy" if t < T_NSLEEP else "sleep"
        n["u"] = unravel_u(t)
        n["puff"] = False
        n["rot"] = 3 * math.sin((t - T_NSLEEP) * 2.0) if t > T_NSLEEP else 0
        return n
    if t < T_LAST:
        n["wrap"] = 1.0
        n["u"] = unravel_u(t)
        n["face"] = "gasp" if t < T_NGRAB + 0.2 else "frown"
        n["look"] = (-1, 0.5)
        if t >= T_NGRAB:
            k = seg(t, T_NGRAB, T_LAST)
            n["x"] = NM[0] - 30 * k + 4 * math.sin(t * 40)
            n["rot"] = -6 * k
            R = NR * 1.13
            c = R - n["u"] * 2 * R
            xs = math.sqrt(max(0.0, R * R - c * c))
            yh = n["y"] + c - 6
            if xs < 40:
                xs, yh = 40, n["y"] - R * 0.85
            n["hl"] = (n["x"] - xs * 0.75, yh)
            n["hr"] = (n["x"] + xs * 0.75, yh)
        n["puff"] = False
        return n
    # ---- blanket gone
    n["x"] = NM[0] - 30 + 4 * math.sin(t * 77)
    if t < T_EYE:
        n["face"] = "gasp"
        n["look"] = (0, 1)
        n["hl"] = (n["x"] - 40, n["y"] + 50)
        n["hr"] = (n["x"] + 40, n["y"] + 50)
    elif t < T_P0 + 0.15:
        n["face"] = "frown"
        n["look"] = (-1, 0)
    elif t < T_PBACK:
        n["face"] = "gasp"
        n["look"] = (0.6, 0.8) if t < T_PGRAB else (1, 0.4)
    else:
        n["face"] = "gasp" if t < T_WAVE0 + 0.3 else "sad"
        n["look"] = (1, -0.2)
        n["icicle"] = seg(t, T_WAVE0, T_WAVE1)
    return n


def penguin_state(t):
    if t < T_P0 or t > T_PGONE + 0.6:
        return None
    p = dict(x=1150, y=FLOOR, flip=-1, rot=0.0, face="happy", sweater=0.0, needles=False, wave=0.0, look=(0, 0), pull=False)
    if t < T_P1:
        q = seg(t, T_P0, T_P1)
        p["x"] = lerp(1150, 650, q)
        p["rot"] = 10 * math.sin(q * math.pi * 7)
        p["y"] = FLOOR - 6 * abs(math.sin(q * math.pi * 7))
        p["needles"] = True
        p["t"] = 0
        return p
    if t < T_POUT0:
        p["x"] = 650
        p["look"] = (-1, 0.5)
        p["needles"] = t < T_PGRAB
        p["pull"] = t >= T_PGRAB
        if t >= T_PGRAB:
            p["flip"] = 1
        return p
    if t < T_POUT1:
        q = seg(t, T_POUT0, T_POUT1)
        p["x"] = lerp(650, 1170, q)
        p["flip"] = 1
        p["rot"] = 10 * math.sin(q * math.pi * 9)
        p["y"] = FLOOR - 6 * abs(math.sin(q * math.pi * 9))
        p["pull"] = True
        return p
    if t < T_PBACK:
        return None
    # back in the doorway, sweater + hat, waves, leaves
    q = eout(seg(t, T_PBACK, T_PBACK + 0.25))
    p["x"] = lerp(1110, 1020, q)
    p["flip"] = -1
    p["sweater"] = 1.0
    p["wave"] = (0.5 + 0.5 * math.sin((t - T_WAVE0) * 18)) if T_WAVE0 <= t < T_WAVE1 else 0.0
    p["face"] = "wink" if T_WAVE0 + 0.2 <= t < T_WAVE1 else "happy"
    if t >= T_WAVE1:
        q2 = seg(t, T_WAVE1, T_PGONE)
        p["x"] = lerp(1020, 1160, eio(q2))
        p["flip"] = 1
        p["rot"] = 8 * math.sin(q2 * math.pi * 5)
    return p


# ---------------------------------------------------------------- camera
CK = [(0.0, (540, 1125, 1.6)), (0.6, (540, 1135, 1.68)), (1.2, (540, 1150, 1.78)), (2.8, (540, 1150, 1.78)),
      (3.15, (480, 1085, 1.52)), (4.2, (470, 1100, 1.58)), (4.9, (410, 1160, 1.9)), (5.35, (410, 1160, 1.9)),
      (5.75, (700, 1170, 1.95)), (6.5, (680, 1160, 1.85)), (7.1, (560, 1130, 1.65)), (8.2, (490, 1150, 1.8)),
      (8.6, (540, 1120, 1.6)), (9.6, (600, 1125, 1.62)), (10.2, (690, 1170, 1.9)), (10.6, (420, 1090, 1.62)),
      (11.9, (400, 1120, 1.7)), (12.8, (480, 1125, 1.62)), (13.9, (560, 1145, 1.72)), (14.4, (600, 1160, 1.85)),
      (15.2, (600, 1140, 1.7)), (17.2, (600, 1140, 1.7)), (17.9, (600, 1150, 1.78)), (18.6, (700, 1120, 1.6)),
      (19.3, (650, 1125, 1.62)), (20.6, (620, 1120, 1.58)), (21.45, (820, 1165, 1.9)), (22.3, (820, 1165, 1.9)), (22.75, (640, 1135, 1.62)),
      (23.2, (590, 1150, 1.72)), (DUR, (580, 1160, 1.8))]
SHAKES = [(T_GRAB, 5, 0.2), (T_YANK, 8, 0.3), (T_SPLAT, 12, 0.35), (T_HEAD, 10, 0.3), (T_LAND, 6, 0.2),
          (T_ICBONK, 12, 0.35), (T_CRACK, 6, 0.25), (T_LAST, 8, 0.3), (T_GUST, 6, 0.8)]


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
def g_arms(g):
    o = []
    gx, gy = g["x"], g["y"]
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        sx = gx + side * GR * 0.8
        sy = gy + 34
        o.append(arm(sx, sy, hp[0], hp[1], INK, 12, 16) + hand(hp[0], hp[1], GFILL, 16))
    return "".join(o)


def n_arms(n):
    o = []
    nx, ny = n["x"], n["y"]
    for side, hp in ((-1, n["hl"]), (1, n["hr"])):
        if hp is None:
            continue
        sx = nx + side * NR * 0.78
        sy = ny + 30
        o.append(arm(sx, sy, hp[0], hp[1], NS, 9, 14) + hand(hp[0], hp[1], NB, 13))
    return "".join(o)


def draw_grumpo(ctx, g, t):
    o = []
    gx, gy = g["x"], g["y"]
    o.append(shadow(gx, FLOOR + 4, 140, 1.0 - min(0.6, (GM[1] - gy) / 200)))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, gx, gy, GS, ex, g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(gx, gy, GS, g["rot"], g["sx"], g["sy"], g["face"], t, g["red"], g["look"]))
    o.append(g_frost(gx, gy, GS, g["rot"], g["sx"], g["sy"], g["frost"], t))
    o.append(wrap_svg(ctx, gx, gy, GR, g["rot"], g["sx"], g["sy"], g["wrap"], 0.0, 0.17, 0.7, 0.5, t))
    if g["heap"] > 0:
        o.append(yarn_heap(gx, gy, g["heap"], g["rot"], t))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    o = []
    nx, ny = n["x"], n["y"]
    o.append(shadow(nx, FLOOR + 4, 120, 1.0 - min(0.7, max(0, NM[1] - ny) / 200)))
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, nx, ny, NR, ex, rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(nx, ny, NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"]))
    o.append(n_icicle(nx, ny, NR, n["icicle"]))
    o.append(wrap_svg(ctx, nx, ny, NR, n["rot"], n["sx"], n["sy"], n["wrap"], n["u"], 0.07, 0.74, 0.5, t))
    return "".join(o)


def mound(x, w, h, t, seed=0):
    if h <= 0:
        return ""
    top = FLOOR - h
    d = (f"M{x-w-34:.1f} {FLOOR+4} C {x-w-24:.1f} {top+h*0.25:.1f} {x-w*0.7:.1f} {top-8:.1f} {x-w*0.25:.1f} {top+4:.1f} "
         f"Q {x:.1f} {top-14-6*seed:.1f} {x+w*0.3:.1f} {top+2:.1f} C {x+w*0.75:.1f} {top-6:.1f} {x+w+24:.1f} {top+h*0.3:.1f} {x+w+34:.1f} {FLOOR+4}Z")
    return (f'<path d="{d}" fill="#ffffff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M{x-w*0.75:.1f} {top+h*0.35:.1f} q{w*0.25:.1f} -{h*0.22:.1f} {w*0.6:.1f} -{h*0.26:.1f}" stroke="#d6ebf8" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x-w*0.6:.1f} {FLOOR-6:.1f} q{w*0.6:.1f} -26 {w*1.2:.1f} 0" stroke="#cfe6f6" stroke-width="8" fill="none" stroke-linecap="round"/>')


def frame(t):
    ctx = Ctx()
    g = grumpo_state(t)
    n = nibbo_state(t)
    pg = penguin_state(t)
    L = [sky(t), ground(), igloo_back(t)]

    # folded blanket on the floor
    if t < T_GRAB:
        L.append(folded_blanket(BLK[0], BLK[1], seg(t, T_LOOK, T_LOOK + 0.2) * (1 - seg(t, T_DIVE0, T_GRAB)), t))

    # falling icicle from the ceiling
    ic_len = 0.0
    if T_ICG0 <= t < T_ICBONK + 0.01:
        ic_len = 20 + 90 * eio(seg(t, T_ICG0, T_ICG1))
        ix, iy = ICE_X, ICE_Y - 6
        if t >= T_ICG1 and t < T_ICFALL:
            ix += 3 * math.sin(t * 90)
        if t >= T_ICFALL:
            iy += (GM[1] - GR - ic_len - ICE_Y + 10) * ein(seg(t, T_ICFALL, T_ICBONK))
        L.append(f'<path d="M{ix-18:.1f} {iy:.1f} L{ix+2:.1f} {iy+ic_len:.1f} L{ix+18:.1f} {iy:.1f}Z" fill="#dff4ff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M{ix-6:.1f} {iy+6:.1f} L{ix-1:.1f} {iy+ic_len*0.6:.1f}" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')
        if T_ICG0 + 0.3 <= t < T_ICG1:
            dp = ((t - T_ICG0) * 1.6) % 1
            L.append(f'<circle cx="{ix+2:.1f}" cy="{iy+ic_len+dp*160:.1f}" r="5" fill="#9fd8ff" opacity="{1-dp:.2f}"/>')
    if t >= T_ICBONK:
        # shards on the floor
        k = seg(t, T_ICBONK, T_ICBONK + 0.5)
        for j, (dx, h) in enumerate(((-150, 60), (-90, 90), (120, 70), (170, 50))):
            x = ICE_X + dx * eout(k)
            y = (GM[1] - GR) + (FLOOR - 8 - (GM[1] - GR)) * k - h * 4 * k * (1 - k)
            L.append(f'<path d="M{x-12:.1f} {y:.1f} l12 -8 l12 8 l-8 6z" fill="#dff4ff" stroke="{OL}" stroke-width="3" transform="rotate({j*40+k*300:.0f} {x:.1f} {y:.1f})"/>')
        if t < T_ICBONK + 0.35:
            L.append(impact(GM[0] - 20, GM[1] - GR, seg(t, T_ICBONK, T_ICBONK + 0.35), "#dff4ff"))

    # ---- strips / yarn behind characters
    if T_GRAB <= t < T_LET:
        L_strip = strip(g["hr"] if g["hr"] else (g["x"] + 100, g["y"]), n["hl"] if n["hl"] else (n["x"] - 90, n["y"]), 70, t, 20)
    else:
        L_strip = ""
    if T_RUN0 <= t < T_NWR0 + 0.1:
        q = eio(seg(t, T_RUN0, T_RUN1))
        p0 = (GM[0] + GR * 0.8, GM[1] + 30)
        p1 = n["hl"] if n["hl"] else (NM[0] - 98, NM[1] + 30)
        k = 1 - seg(t, T_NWR0 - 0.05, T_NWR0 + 0.15)
        if k > 0:
            p0 = (lerp(p1[0], p0[0], k), lerp(p1[1], p0[1], k))
            L_strip += strip(p0, p1, 64 * max(0.4, k), t, 30)

    # ---- characters: nibbo drawn behind grumpo when on the wall/head
    nib_back = T_YANK <= t < T_LAND
    if nib_back:
        L.append(L_strip)
        L.append(draw_nibbo(ctx, n, t) + n_arms(n))
        L.append(draw_grumpo(ctx, g, t) + g_arms(g))
    else:
        L.append(draw_grumpo(ctx, g, t))
        L.append(L_strip)
        L.append(draw_nibbo(ctx, n, t))
        L.append(g_arms(g) + n_arms(n))
    if T_PEEL <= t < T_HEAD:
        pass
    if T_HEAD <= t < T_HEAD + 0.3:
        L.append(impact(GM[0] + 10, GM[1] - GR - 10, seg(t, T_HEAD, T_HEAD + 0.3)))
    if T_SPLAT <= t < T_SPLAT + 0.3:
        L.append(impact(330, 1060, seg(t, T_SPLAT, T_SPLAT + 0.3), "#ffffff"))
    if T_HEAD + 0.1 <= t < T_LAND + 0.5:
        for k in range(3):
            a = t * 6 + k * 2.1
            L.append(star_twinkle(GM[0] + 70 * math.cos(a), GM[1] - GR - 30 + 18 * math.sin(a), 0.5))

    # bundle held by grumpo
    if g.get("hold") == "bundle":
        L.append(bundle(g["x"] + 40, g["y"] + 70, 1.0, g["rot"]))
    elif g.get("hold") == "bundle_shrink" and g.get("hs", 0) > 0.05:
        L.append(bundle(g["x"] + 40 * g["hs"], g["y"] + 70, g["hs"], g["rot"]))
    if T_WR0 <= t < T_WR1:
        for k in range(3):
            L.append(speed_lines(g["x"] - 150 + k * 10, g["y"] - 60 + k * 60, 180, 0.6 * (1 - seg(t, T_WR1 - 0.15, T_WR1))))
    if T_NWR0 <= t < T_NWR1:
        L.append(speed_lines(n["x"] + 150, n["y"], 0, 0.6))
    if T_RUN0 <= t < T_RUN1:
        L.append(speed_lines(GM[0] - 150, GM[1] - 40, 180, 0.6))
        L.append(speed_lines(GM[0] + 30, GM[1] - GR - 30, 270, 0.5))

    # yarn from nibbo to grumpo's hand while unravelling
    if T_PULL0 <= t < T_LAST:
        u = unravel_u(t)
        R = NR * 1.13
        c = R - u * 2 * R
        xs = math.sqrt(max(0.0, R * R - c * c))
        src = (n["x"] - max(20, xs * 0.95), min(FLOOR - 10, n["y"] + c + 4))
        hp = g["hr"]
        mid = ((src[0] + hp[0]) / 2, max(src[1], hp[1]) + 30 + 10 * math.sin(t * 20))
        L.append(yarn_line([src, mid, hp]))
        # flying loops
        for k in range(4):
            p = ((t * 3 + k / 4) % 1)
            x = lerp(src[0], hp[0], p)
            y = lerp(src[1], hp[1], p) - 40 * math.sin(p * math.pi)
            L.append(f'<path d="M{x:.1f} {y:.1f} q10 -16 20 0 q-10 16 -20 0" fill="none" stroke="{YARN}" stroke-width="5"/>')
    if T_LAST <= t < T_LAST + 0.4:
        L.append(impact(NM[0] - 30, NM[1], seg(t, T_LAST, T_LAST + 0.4), "#ffd0d4"))
    # thread sparkle on nibbo's burrito
    if T_NWR1 <= t < T_PULL0:
        L.append(f'<path d="M{THREAD[0]+8:.1f} {THREAD[1]-14:.1f} q-12 10 -6 18 q8 6 -2 14" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M{THREAD[0]+8:.1f} {THREAD[1]-14:.1f} q-12 10 -6 18 q8 6 -2 14" fill="none" stroke="{YARN}" stroke-width="5" stroke-linecap="round"/>')
        L.append(sparkle(THREAD[0] - 4, THREAD[1] + 6, seg(t, T_SPARK, T_SPARK + 0.5), 1.2))

    # penguin + yarn it pulls
    if pg:
        if pg["pull"] and t < T_SPIN1:
            bx = pg["x"] + 20 * pg["flip"]
            by = pg["y"] - 104
            src = (g["x"] + 60, FLOOR - 30)
            L.append(yarn_line([src, ((src[0] + bx) / 2, FLOOR - 8), (bx, by)]))
    elif T_POUT1 <= t < T_SPIN1:
        src = (g["x"] + 60, FLOOR - 30)
        L.append(yarn_line([src, (800, FLOOR - 6), (1110, FLOOR - 60)]))
    # knitting outside: flurry at the door
    if T_KNIT0 <= t < T_KNIT1:
        for k in range(5):
            p = ((t - T_KNIT0) * 3 + k / 5) % 1
            L.append(f'<path d="M{1000 + 60*math.cos(k*1.3+t*9):.1f} {1360 - 120*p:.1f} q10 -14 20 0 q-10 14 -20 0" fill="none" stroke="{YARN}" stroke-width="6" opacity="{1-p:.2f}"/>')
        L.append(sparkle(1020, 1300, ((t - T_KNIT0) * 2.5) % 1, 1.0))
        L.append(sparkle(990, 1390, ((t - T_KNIT0) * 2.5 + 0.5) % 1, 0.8))
    if T_PBACK <= t < T_PBACK + 0.6:
        L.append(sparkle(1030, 1240, seg(t, T_PBACK, T_PBACK + 0.6), 1.6))

    # breath puffs
    for who, st, mx, my in ((g, 0.0, g["x"] + 20, g["y"] + 50), (n, 0.4, n["x"] + 10, n["y"] + 20)):
        if who["puff"] and t < T_MOUND0:
            p = ((t + st) / 0.9) % 1
            L.append(puff(mx, my, p, 1.0))

    # Zzz
    if T_SLEEP + 0.2 <= t < T_ICBONK:
        L.append(zzz(GM[0] + 60, GM[1] - GR - 10, t))
    if T_NSLEEP + 0.2 <= t < T_NWAKE:
        L.append(zzz(NM[0] + 50, NM[1] - NR - 10, t + 0.3, 0.85))
    if T_SNORT <= t < T_SNORT + 0.4:
        L.append(puff(GM[0] + 10, GM[1] + 10, seg(t, T_SNORT, T_SNORT + 0.4), 2.0))

    # symbols
    L.append(symbol(GM[0] + 20, GM[1] - GR - 40, "!", seg(t, T_EXCL, T_EXCL + 0.6)))
    L.append(symbol(NM[0] - 10, NM[1] - NR - 40, "!", seg(t, T_EXCL + 0.05, T_EXCL + 0.65)))
    L.append(bulb(NM[0], NM[1] - NR - 70, seg(t, T_IDEA, T_IDEA + 0.6)))
    L.append(sweat(n["x"] + 70, n["y"] - 90, seg(t, T_SNORT, T_SNK_RES)))
    L.append(symbol(g["x"], g["y"] - GR - 40, "!", seg(t, T_ICBONK + 0.05, T_ICBONK + 0.5)))
    L.append(symbol(g["x"] + 10, g["y"] - GR - 40, "?", seg(t, T_HEAP_Q, T_HEAP_Q + 0.6), "#3a7ad0"))
    L.append(symbol(n["x"], n["y"] - NR - 40, "?", seg(t, T_HEAP_Q + 0.1, T_HEAP_Q + 0.7), "#3a7ad0"))
    L.append(symbol(n["x"], n["y"] - NR - 40, "!", seg(t, T_PBACK + 0.15, T_PBACK + 0.7)))
    L.append(symbol(g["x"], g["y"] - GR - 40, "!", seg(t, T_PBACK + 0.2, T_PBACK + 0.75)))
    if T_CRACK <= t < T_CRACK + 0.45:
        k = seg(t, T_CRACK, T_CRACK + 0.45)
        for j in range(8):
            a = math.radians(j * 45 + 20)
            x = g["x"] + (GR + 70 * k) * math.cos(a)
            y = g["y"] + (GR + 70 * k) * math.sin(a) + 120 * k * k
            L.append(f'<path d="M{x:.1f} {y:.1f} l10 -14 l10 14z" fill="#dff4ff" stroke="#6fb4e0" stroke-width="3" opacity="{1-k:.2f}"/>')

    # ---- snow gust + mounds
    if t >= T_GUST:
        k = seg(t, T_GUST, T_GUST + 0.9)
        for j in range(16):
            p = ((t - T_GUST) * 1.8 + j / 16) % 1
            if t > T_GUST + 1.2 and p < 0.3:
                continue
            x = lerp(1060, 60, p)
            y = 1180 + (j * 37) % 260 + 20 * math.sin(p * 8 + j)
            L.append(f'<path d="M{x:.1f} {y:.1f} h{60+40*(j%3)}" stroke="#ffffff" stroke-width="{5+j%3*2}" stroke-linecap="round" opacity="{0.8*(1-seg(t, T_GUST+1.0, T_GUST+1.6)):.2f}"/>')
            L.append(f'<circle cx="{x-10:.1f}" cy="{y+8:.1f}" r="{4+j%3}" fill="#ffffff"/>')
        mh = eout(seg(t, T_MOUND0, T_MOUND1))
        if mh > 0:
            L.append(mound(g["x"], 128, 270 * mh, t, 0))
            L.append(mound(n["x"], 114, 250 * mh, t, 1))
        if t >= T_MOUND1 - 0.1:
            bl = 1.0 if not (T_BLINK <= t < T_BLINK + 0.12) else 0.15
            # grumpo eyes in the snow
            gx, gy = g["x"], FLOOR - 270 * mh + 70
            L.append(f'<g transform="translate({gx:.1f} {gy:.1f}) scale(0.92 {0.92*bl:.2f})">'
                     f'<ellipse cx="-38" cy="0" rx="18" ry="20" fill="#fff" stroke="{OL}" stroke-width="3"/><ellipse cx="38" cy="0" rx="18" ry="20" fill="#fff" stroke="{OL}" stroke-width="3"/>'
                     f'<circle cx="-30" cy="4" r="9" fill="{INK}"/><circle cx="30" cy="4" r="9" fill="{INK}"/></g>'
                     f'<path d="M{gx-74:.1f} {gy-44:.1f} L{gx-20:.1f} {gy-18:.1f} M{gx+74:.1f} {gy-44:.1f} L{gx+20:.1f} {gy-18:.1f}" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>')
            nx, ny = n["x"], FLOOR - 250 * mh + 78
            L.append(f'<g transform="translate({nx:.1f} {ny:.1f}) scale(2.45 {2.45*bl:.2f})">'
                     f'<ellipse cx="-14" cy="0" rx="6" ry="8" fill="#2a1a10"/><ellipse cx="14" cy="0" rx="6" ry="8" fill="#2a1a10"/>'
                     f'<circle cx="-12" cy="-3" r="2.2" fill="#fff"/><circle cx="16" cy="-3" r="2.2" fill="#fff"/></g>'
                     f'<path d="M{nx-58:.1f} {ny-34:.1f} l28 -10 M{nx+58:.1f} {ny-34:.1f} l-28 -10" stroke="#2a1a10" stroke-width="8" stroke-linecap="round"/>')
            # tiny icicles + chatter shake on mounds
            for (mx_, my_) in ((g["x"] + 90, FLOOR - 270 * mh + 150), (n["x"] - 80, FLOOR - 250 * mh + 140)):
                L.append(f'<path d="M{mx_-8:.1f} {my_:.1f} L{mx_:.1f} {my_+30:.1f} L{mx_+8:.1f} {my_:.1f}Z" fill="#dff4ff" stroke="{OL}" stroke-width="3"/>')

    # foreground: shell + door over everything (cut-away rim) — drawn last so penguin passes "through" the door
    shell = igloo_shell(t)
    inner = "".join(L)
    # penguin should appear in front of the door frame: redraw it after the shell
    pen = ""
    if pg:
        pen = penguin(pg["x"], pg["y"], 1.15 if t >= T_PBACK else 1.0, pg["rot"], pg["flip"], pg["face"], pg["sweater"], pg["needles"], pg["wave"], t, pg["look"], pg["pull"])
    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{inner}{shell}{pen}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Freezing igloo night:", "1 BLANKET FOR 2?"))


def build_sfx():
    sfx(0.0, "wind", 0.45, 0.8)
    sfx(0.0, "chatter", 0.8, 1.0)
    sfx(0.05, "chatter", 0.6, 0.7)
    sfx(T_LOOK, "shine", 0.6, 1.3)
    sfx(T_EXCL, "gasp", 0.7, 0.9)
    sfx(T_EXCL + 0.05, "gasp", 0.5, 1.3)
    sfx(T_DIVE0, "zoom", 0.7, 1.0)
    sfx(T_GRAB, "rustle", 0.9, 1.0)
    sfx(T_GRAB + 0.02, "thud", 0.5, 1.2)
    sfx(T_TUG0 + 0.1, "strain", 0.8, 0.9)
    sfx(T_TUG0 + 0.3, "stretch", 0.6, 1.0)
    sfx(T_TUG0 + 0.9, "strain", 0.7, 1.2)
    sfx(T_TUG0 + 1.1, "stretch", 0.6, 0.9)
    sfx(T_TUG0 + 0.6, "grumble", 0.6, 1.0)
    sfx(T_YANK, "whoosh", 1.0, 0.8)
    sfx(T_YANK + 0.02, "rip", 0.3, 1.6)
    sfx(T_YANK + 0.1, "gasp", 0.6, 1.4)
    sfx(T_SPLAT, "splat", 1.0, 1.0)
    sfx(T_SPLAT + 0.02, "bonk", 0.6, 1.2)
    sfx(T_PEEL, "suck", 0.6, 1.2)
    sfx(T_HEAD, "bonk", 1.0, 0.85)
    sfx(T_HEAD + 0.02, "boing", 0.8, 1.0)
    sfx(T_HEAD + 0.2, "tweet", 0.5, 1.2)
    sfx(T_LAND, "thud", 0.7, 1.2)
    sfx(T_WR0, "whirr", 0.6, 1.4)
    sfx(T_WR0 + 0.05, "whoosh", 0.7, 1.3)
    sfx(T_WR1, "rustle", 0.7, 1.1)
    sfx(T_WR1 + 0.1, "cool", 0.6, 1.0)
    sfx(T_HOP0, "hop", 0.5, 1.2)
    sfx(T_HOP1, "plop", 0.5, 1.1)
    sfx(T_HOP1 + 0.1, "chatter", 0.8, 1.15)
    sfx(T_ICN0, "freeze", 0.6, 1.4)
    sfx(T_ICN1 - 0.1, "tink", 0.6, 1.2)
    sfx(5.9, "wind", 0.35, 1.0)
    sfx(T_SLEEP + 0.1, "snore", 0.7, 0.85)
    sfx(T_SLEEP + 1.0, "snore", 0.6, 0.85)
    sfx(T_IDEA, "ding", 0.8, 1.3)
    sfx(T_SNK0, "sneak", 0.8, 1.0)
    sfx(T_SNORT, "snore", 1.0, 0.7)
    sfx(T_SNORT + 0.05, "gasp", 0.5, 1.4)
    sfx(T_SNK_RES, "tiptoe", 0.6, 1.2)
    sfx(T_PINCH, "tap", 0.6, 1.4)
    sfx(T_RUN0, "zip", 0.7, 0.9)
    sfx(T_RUN0 + 0.05, "whirr", 0.8, 1.0)
    sfx(T_RUN0 + 0.4, "whirr", 0.6, 1.2)
    sfx(T_RUN0 + 0.2, "snore", 0.5, 0.9)
    sfx(T_RUN1, "thud", 0.5, 1.0)
    sfx(T_NWR0, "whoosh", 0.6, 1.5)
    sfx(T_NWR1, "rustle", 0.6, 1.3)
    sfx(T_NWR1 + 0.1, "kiss", 0.4, 1.2)
    sfx(T_FROST0 + 0.2, "chatter", 0.7, 0.8)
    sfx(T_FROST0 + 0.4, "freeze", 0.7, 1.0)
    sfx(T_FROST0 + 1.1, "chatter", 0.8, 0.75)
    sfx(T_NSLEEP + 0.4, "snore", 0.4, 1.3)
    sfx(T_ICG0, "crackle", 0.4, 1.4)
    sfx(T_ICG0 + 0.45, "drip", 0.5, 1.2)
    sfx(T_ICG0 + 1.0, "drip", 0.5, 1.3)
    sfx(T_ICG1 + 0.02, "creak", 0.6, 1.5)
    sfx(T_ICFALL, "slide_down", 0.6, 1.3)
    sfx(T_ICBONK, "bonk", 1.0, 0.9)
    sfx(T_ICBONK + 0.02, "ice_shatter", 0.8, 1.2)
    sfx(T_ICBONK + 0.1, "gasp", 0.6, 0.8)
    sfx(T_GLARE, "grumble", 0.8, 0.85)
    sfx(T_CRACK, "ice_shatter", 0.7, 1.0)
    sfx(T_GS0, "sneak", 0.8, 0.85)
    sfx(T_SPARK, "shine", 0.7, 1.3)
    sfx(T_REACH + 0.1, "innocent_whistle", 0.4, 0.9)
    sfx(T_PULL0, "unravel", 0.8, 1.0)
    sfx(T_PULL0 + 0.4, "unravel", 0.7, 1.1)
    sfx(T_NWAKE, "gasp", 0.8, 1.3)
    sfx(T_NGRAB, "rustle", 0.7, 1.0)
    for k in range(9):
        sfx(T_NGRAB + 0.1 + k * 0.2, "unravel", 0.7 + 0.03 * k, 1.0 + 0.06 * k)
    sfx(T_NGRAB + 0.3, "strain", 0.6, 1.2)
    sfx(T_NGRAB + 0.9, "strain", 0.6, 0.9)
    sfx(T_LAST, "pop", 1.0, 0.9)
    sfx(T_LAST + 0.05, "boing", 0.4, 1.4)
    sfx(T_LAST + 0.25, "chatter", 0.7, 1.15)
    sfx(T_HEAP_Q, "blip_down", 0.6, 1.0)
    sfx(T_EYE, "slide_down", 0.4, 1.2)
    sfx(T_P0, "penguin", 0.8, 1.0)
    for k in range(6):
        sfx(T_P0 + 0.1 + k * 0.15, "tap", 0.35, 1.6 + 0.1 * (k % 2))
    sfx(T_PGRAB, "penguin", 0.7, 1.15)
    sfx(T_POUT0, "zip", 0.8, 0.8)
    sfx(T_SPIN0 + 0.05, "whirr", 0.9, 0.9)
    sfx(T_SPIN0 + 0.45, "whirr", 0.9, 1.05)
    sfx(T_SPIN0 + 0.85, "whirr", 0.7, 1.2)
    sfx(T_SPIN0 + 0.2, "unravel", 0.7, 0.9)
    sfx(T_SPIN0 + 0.7, "unravel", 0.6, 1.1)
    sfx(T_SPIN1, "tweet", 0.5, 1.1)
    sfx(T_KNIT0, "knit", 1.0, 1.0)
    sfx(T_KNIT0 + 0.45, "knit", 0.8, 1.1)
    sfx(T_PBACK, "shine", 0.8, 1.2)
    sfx(T_PBACK + 0.05, "penguin", 0.8, 1.2)
    sfx(T_PBACK + 0.15, "gasp", 0.6, 1.3)
    sfx(T_PBACK + 0.2, "gasp", 0.5, 0.8)
    sfx(T_WAVE0 + 0.25, "kiss", 0.6, 1.3)
    sfx(T_WAVE1, "penguin", 0.6, 1.3)
    sfx(T_GUST - 0.1, "wind", 1.0, 0.9)
    sfx(T_GUST, "whoosh", 0.9, 0.6)
    sfx(T_MOUND0 + 0.1, "poof", 0.8, 0.8)
    sfx(T_MOUND1, "thud", 0.5, 0.9)
    sfx(T_MOUND1 + 0.3, "chatter", 0.9, 0.9)
    sfx(T_BLINK, "blip", 0.4, 1.3)
    sfx(T_BLINK + 0.25, "chatter", 0.7, 1.2)
