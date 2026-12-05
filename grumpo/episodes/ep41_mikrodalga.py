"""Grumpo & Nibbo — Episode 41: 1 Microwave, 2 Lunches (office kitchenette, 60 fps).

Front view of an office kitchenette: teal cabinets, white tiled backsplash, ONE microwave on the counter
(hinge left, control panel right: display, keypad, green START, grey DOOR-open button). A tiny mouse hole
sits in the backsplash to the right. Grumpo has a frozen lasagna, Nibbo a frozen bowl of soup.
'1 thing, 2 people'. Structure J (teamwork that backfires). Ending: a third party wins (the mouse).
  0. Both slide in along the counter and shove their dishes into the open microwave at the same time: CLANG, jam.
  1. Grumpo hops and slams the counter: Nibbo is launched into the upper cabinet, falls flat as a pancake.
     Grumpo shuts the door, hops ONTO flat Nibbo (squeak) to reach the keypad, START. Smug guard pose.
     (A mouse sniffs from its hole — only the viewer sees it.)
  2. Nibbo pokes the DOOR button: the door springs open and whacks Grumpo off the counter (off-screen crash).
     Nibbo grabs his bowl off the microwave roof, yanks the lasagna out and flings it off-screen (BONK + yelp),
     puts his soup in, START, chills.
  3. Grumpo climbs back (bump on head, lasagna in hand). Glare… both stomachs GROWL. Sigh. Grumpo mimes an idea:
     stack both! They stack lasagna + bowl, the door won't latch, they push it shut together, START. Teamwork.
  4. Waiting… sidelong glances. DING! Both lunge for the door → fight cloud tumbles off the counter and rolls
     across the floor. The mouse (napkin bib) jumps on the DOOR button, hops in and eats EVERYTHING.
  5. They climb back: the mouse sits between empty dishes with a huge belly. BURP. It waddles home, gets stuck
     in its hole, POP. Both stomachs growl in duet, they sag. The mouse peeks out and winks.
Hook: "1 microwave, 2 lunches" / "WHO EATS FIRST?". No counter.
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 21.8
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

CT = 1486.0                  # counter top contact line
FL = 1884.0                  # floor line
GHOME = (300.0, CT - GR)
BIN = (300.0, 1626.0)          # trash bin centre x, rim y
BIN_G = 1578.0                 # grumpo centre y while sitting in the bin
NHOME = (870.0, CT - NR)
FLAT = 0.42                  # nibbo flattened sy
NFLAT_Y = CT - NR * FLAT
# microwave
MX0, MX1, MY0, MY1 = 340.0, 800.0, 1215.0, 1478.0
HX = 352.0                   # door hinge x
DW = 300.0                   # door width
DT, DB = 1228.0, 1466.0      # door top / bottom
CAV = (366.0, 1240.0, 640.0, 1456.0)
TURN = (503.0, 1446.0)       # turntable centre (food bottom line ~ 1450)
FOODY = 1450.0
BTN_DOOR = (725.0, 1444.0)
BTN_START = (725.0, 1401.0)
KEYS = [(682.0, 1305.0), (768.0, 1335.0), (725.0, 1365.0)]
HOLE = (700.0, FL)

# ---------------------------------------------------------------- times
T_IN = 0.55
T_JAM = 0.70
T_HOP, T_LAND = 1.55, 1.92
T_BONK = 2.18
T_NFLAT = 2.48
T_DGRAB = 2.0
T_SHUT0, T_SHUT1 = 2.15, 2.30
T_GH0, T_GH1 = 2.36, 2.62
T_TAPS = (2.70, 2.80, 2.90)
T_START1 = 3.02
T_GB0, T_GB1 = 3.08, 3.36
T_NPOP = 3.40
T_PEEK0, T_PEEK1 = 3.45, 4.35
T_NSHAKE = 3.85
T_GLINT = 4.08
T_REL = 4.48
T_DOPEN0, T_DOPEN1 = 4.50, 4.66
T_WHACK = 4.56
T_BINLAND = 4.98
T_NREACH0, T_NREACH1 = 4.85, 5.02
T_NH0, T_NH1 = 5.05, 5.28
T_YANK0, T_YANK1 = 5.30, 5.45
T_FLING1 = 5.78
T_LASHIT = 5.78
T_BOWLIN0, T_BOWLIN1 = 5.48, 5.66
T_NSHUT0, T_NSHUT1 = 5.70, 5.82
T_NHB0, T_NHB1 = 5.86, 6.12
T_START2 = 6.20
T_CLIMB0, T_CLIMB1, T_CLIMB2 = 6.5, 6.85, 7.15
T_STOMP = 7.25
T_GROWL1, T_GROWL2 = 7.5, 7.78
T_LOOKB = 8.0
T_SIGH = 8.2
T_IDEA = 8.45
T_BUB0, T_BUB1 = 8.55, 9.3
T_NOD0, T_NOD1 = 8.95, 9.25
T_NDOOR = 9.3
T_D3O0, T_D3O1 = 9.32, 9.52
T_LIFT0, T_LIFT1 = 9.56, 9.7
T_LIN0, T_LIN1 = 9.7, 9.9
T_BSET0, T_BSET1 = 9.9, 10.05
T_GSH0, T_GSH1, T_GSHB = 10.12, 10.25, 10.38
T_PUSH0, T_CLICK = 10.45, 10.75
T_START3 = 10.9
T_DING = 12.8
T_LUNGE0, T_LUNGE1 = 12.86, 13.0
CL_PTS = [(13.0, 560.0, 1380.0), (13.3, 560.0, 1380.0), (13.55, 540.0, 1750.0), (14.35, 460.0, 1750.0),
          (15.3, 840.0, 1750.0), (16.15, 620.0, 1750.0)]
T_CLEND = 16.15
T_REVEAL = 16.3
T_MEM0, T_MEM1 = 13.2, 13.4
T_MUP0 = 13.52
T_MRUN1 = 13.8
T_MBTN = 13.9
T_D4O0, T_D4O1 = 13.95, 14.15
T_MIN0, T_MIN1 = 14.2, 14.45
T_CHOMPS = (14.62, 14.87, 15.12)
T_SLURP0, T_SLURP1 = 15.3, 15.8
T_LOOKUP = 16.55
T_UP0, T_UP1 = 16.8, 17.15
T_BURP = 17.35
T_WIPE0, T_WIPE1 = 17.6, 17.95
T_MOUT0, T_MOUT1 = 18.0, 18.25
T_MDOWN = 18.5
T_WAD1 = 18.85
T_POP = 19.3
T_DUET = 19.5
T_SAG0, T_SAG1 = 19.6, 20.2
T_FPEEK0 = 20.35
T_WINK = 20.75
T_FBURP = 21.05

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


def arms_to(cx, cy, r, hands, col, fill, w=12, hr=15, sag=14):
    """arms from the body edge toward each hand position (None = no arm)."""
    o = []
    for hp in hands:
        if hp is None:
            continue
        dx, dy = hp[0] - cx, hp[1] - cy
        d = math.hypot(dx, dy) + 1e-6
        sx, sy = cx + dx / d * r * 0.8, cy + dy / d * r * 0.8
        o.append(arm(sx, sy, hp[0], hp[1], col, w, sag if hp[1] > cy - 40 else -sag))
    for hp in hands:
        if hp is not None:
            o.append(hand(hp[0], hp[1], fill, hr))
    return "".join(o)


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.65" stop-color="#1a1028" stop-opacity="0"/><stop offset="1" stop-color="#1a1028" stop-opacity="0.28"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbeccb"/><stop offset="1" stop-color="#f3dcae"/></linearGradient>'
    '<pattern id="tiles" width="64" height="34" patternUnits="userSpaceOnUse"><rect width="64" height="34" fill="#f7fbfb"/>'
    '<path d="M0 0.5 H64 M0 17 H64 M0.5 0 V17 M32 17 V34" stroke="#c9d6d8" stroke-width="3"/></pattern>'
    '<pattern id="floort" width="120" height="120" patternUnits="userSpaceOnUse"><rect width="120" height="120" fill="#e9e3f5"/>'
    '<rect width="60" height="60" fill="#d4cbe6"/><rect x="60" y="60" width="60" height="60" fill="#d4cbe6"/></pattern>'
    '<radialGradient id="mwlight" cx="0.5" cy="0.4" r="0.7"><stop offset="0" stop-color="#fff6c8"/><stop offset="1" stop-color="#ffd877"/></radialGradient>'
    '<linearGradient id="mwdark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a566a"/><stop offset="1" stop-color="#3a3648"/></linearGradient>'
    '<linearGradient id="glassd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2c2a3a" stop-opacity="0.72"/><stop offset="1" stop-color="#151422" stop-opacity="0.82"/></linearGradient>'
    '<pattern id="mesh" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="1.6" fill="#0c0b14" opacity="0.55"/></pattern>'
)


# ---------------------------------------------------------------- faces (custom)
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = INK
    base = mix_hex("#9466e0", "#ff6a52", red)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    if kind == "strain":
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
    elif kind == "drool":
        o.append(cover + f'<ellipse cx="{-38+lx*6:.1f}" cy="14" rx="20" ry="23" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="{38+lx*6:.1f}" cy="14" rx="20" ry="23" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-34+lx*10:.1f}" cy="{16+ly*8:.1f}" r="12" fill="{ink}"/><circle cx="{34+lx*10:.1f}" cy="{16+ly*8:.1f}" r="12" fill="{ink}"/>'
                 f'<circle cx="{-30+lx*10:.1f}" cy="{11+ly*8:.1f}" r="4" fill="#fff"/><circle cx="{38+lx*10:.1f}" cy="{11+ly*8:.1f}" r="4" fill="#fff"/>'
                 f'<path d="M-66 -34 Q -44 -48 -18 -36 M66 -34 Q 44 -48 18 -36" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-30 62 Q 0 92 30 62" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M14 78 q4 26 -2 34 q-8 -6 2 -34z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3"/>')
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
    elif kind == "strain":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 + det_b + f'<rect x="-11" y="10" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>'
                 '<path d="M26 -26 q8 13 0 18 q-8 -5 0 -18z" fill="#bfefff" stroke="#3a6a8a" stroke-width="2.5"/>')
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
    elif kind == "jaw":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="22" rx="9" ry="16" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "wink":
        o.append(cheeks + f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 9 q10 11 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(cheeks + closed + f'<path d="M-12 8 q12 20 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 '<path d="M-6 15 q6 -5 12 0 q-2 5 -6 5 q-4 0 -6 -5z" fill="#ff7a8a"/>')
    elif kind == "chill":
        o.append(cheeks + closed + f'<path d="M-10 10 q10 10 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "drool":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="9" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7" ry="9" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="3" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="3" fill="#fff"/>'
                 + cheeks + f'<path d="M-10 8 q10 14 20 0z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 '<path d="M6 14 q3 12 -1 16 q-4 -4 1 -16z" fill="#bfefff" stroke="#3a6a8a" stroke-width="1.5"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def dust(x, y, p, s=1.0, col="#efeaf4", st="#b0a8c0"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(20 + 24*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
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


def bubble(x, y, r, op=1.0):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#f4fbff" fill-opacity="0.55" stroke="#6a7a9a" stroke-width="3" opacity="{op:.2f}"/>'
            f'<circle cx="{x - r*0.35:.1f}" cy="{y - r*0.35:.1f}" r="{r*0.25:.1f}" fill="#ffffff" opacity="{op:.2f}"/>')


def rumble(x, y, p, s=1.0, side=1):
    """stomach growl marks: three wobbly arcs beside the belly."""
    if p <= 0 or p >= 1:
        return ""
    o = []
    a = math.sin(p * math.pi)
    for k in range(3):
        r = (34 + 22 * k) * s
        xx = x + side * (10 + 18 * k) * s
        o.append(f'<path d="M{xx:.1f} {y - r*0.6:.1f} q{side*18*s:.1f} {r*0.3:.1f} 0 {r*0.6:.1f} t0 {r*0.6:.1f}" fill="none" stroke="#ffffff" stroke-width="{15*s:.1f}" stroke-linecap="round" opacity="{a:.2f}"/>'
                 f'<path d="M{xx:.1f} {y - r*0.6:.1f} q{side*18*s:.1f} {r*0.3:.1f} 0 {r*0.6:.1f} t0 {r*0.6:.1f}" fill="none" stroke="{OL}" stroke-width="{8*s:.1f}" stroke-linecap="round" opacity="{a:.2f}"/>')
    return "".join(o)


def steam_wisps(x, y, t, op, n=3, s=1.0):
    if op <= 0:
        return ""
    o = []
    for k in range(n):
        p = (t * 0.9 + k / n) % 1
        xx = x + (k - (n - 1) / 2) * 38 * s + 10 * math.sin(p * 7 + k)
        yy = y - p * 120 * s
        o.append(f'<path d="M{xx:.1f} {yy:.1f} q12 -16 0 -32 q-12 -16 0 -32" fill="none" stroke="#ffffff" stroke-width="{9*s:.1f}" stroke-linecap="round" opacity="{op*(1-p)*0.9:.2f}"/>')
    return "".join(o)


def smell(x0, y0, x1, y1, t, op):
    """wavy aroma ribbons drifting from the microwave vent toward the hole."""
    if op <= 0:
        return ""
    o = []
    for k in range(3):
        p = (t * 0.55 + k / 3) % 1
        x = lerp(x0, x1, p)
        y = lerp(y0, y1, p) - 30 * math.sin(p * math.pi)
        a = op * math.sin(p * math.pi)
        o.append(f'<path d="M{x-40:.1f} {y:.1f} q10 -14 20 0 t20 0 t20 0 t20 0" fill="none" stroke="#ffb347" stroke-width="7" stroke-linecap="round" opacity="{a*0.85:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- food
def lasagna(x, y, food=1.0, frost=0.0, rot=0.0, turn=0.0, sc=1.0, steam_t=None, steam_op=0.0):
    """x = centre, y = bottom. food = fraction left (bitten from the right). turn = turntable angle (rad)."""
    k = abs(math.cos(turn)) * 0.75 + 0.25
    w = 150 * k
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sc:.3f})">']
    # food block (sits in tray)
    if food > 0.01:
        fw = (w - 12) * food
        fx0 = -w / 2 + 6
        o.append(f'<rect x="{fx0:.1f}" y="-50" width="{fw:.1f}" height="36" rx="6" fill="#f2b84b" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{fx0+4:.1f} -38 H{fx0+fw-4:.1f}" stroke="#d9472b" stroke-width="7"/>'
                 f'<path d="M{fx0+4:.1f} -26 H{fx0+fw-4:.1f}" stroke="#fff1c8" stroke-width="5"/>'
                 f'<path d="M{fx0:.1f} -46 q{fw*0.25:.1f} -10 {fw*0.5:.1f} -2 t{fw*0.5:.1f} 0" fill="none" stroke="#e85a2a" stroke-width="6" stroke-linecap="round"/>')
        if food < 0.99:   # bite marks
            bx = fx0 + fw
            o.append(f'<path d="M{bx:.1f} -52 a7 7 0 0 0 0 12 a7 7 0 0 0 0 12 a7 7 0 0 0 0 12" fill="#ffffff" stroke="{OL}" stroke-width="4"/>')
        if frost > 0:
            o.append(f'<rect x="{fx0:.1f}" y="-50" width="{fw:.1f}" height="36" rx="6" fill="#cfefff" opacity="{0.75*frost:.2f}"/>'
                     f'<path d="M{fx0+12:.1f} -44 l8 8 M{fx0+fw*0.5:.1f} -40 l6 6 M{fx0+fw-20:.1f} -46 l7 7" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="{frost:.2f}"/>')
    elif food > -1:
        # crumbs
        o.append(f'<circle cx="{-w*0.2:.1f}" cy="-20" r="4" fill="#f2b84b"/><circle cx="{w*0.15:.1f}" cy="-19" r="3" fill="#d9472b"/>')
    # tray
    o.append(f'<path d="M{-w/2-6:.1f} -20 H{w/2+6:.1f} L{w/2-4:.1f} 0 H{-w/2+4:.1f} Z" fill="#b78cf0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{-w/2+2:.1f} -12 H{w/2-2:.1f}" stroke="#d8c2fb" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    if steam_t is not None and steam_op > 0:
        o.append(steam_wisps(x, y - 60, steam_t, steam_op, 3, 0.8))
    return "".join(o)


def bowl(x, y, soup=1.0, frost=0.0, rot=0.0, sc=1.0, turn=0.0):
    """x = centre, y = bottom. soup = level 0..1."""
    k = abs(math.cos(turn)) * 0.12 + 0.88
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sc*k:.3f} {sc:.3f})">']
    # soup surface (ellipse at rim, lowered by level)
    o.append(f'<ellipse cx="0" cy="-58" rx="62" ry="12" fill="#7a5a16" stroke="{OL}" stroke-width="5"/>')
    if soup > 0.02:
        sy = -58 + (1 - soup) * 26
        rx = 58 - (1 - soup) * 16
        col = mix_hex("#ff9d3a", "#cfefff", frost)
        o.append(f'<ellipse cx="0" cy="{sy:.1f}" rx="{rx:.1f}" ry="{9:.1f}" fill="{col}"/>')
        if frost < 0.5:
            o.append(f'<circle cx="-18" cy="{sy-1:.1f}" r="5" fill="#7bc75a"/><circle cx="14" cy="{sy+2:.1f}" r="4" fill="#e85a2a"/>')
        else:
            o.append(f'<path d="M-30 {sy-2:.1f} l10 4 M8 {sy-3:.1f} l9 5" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<path d="M-64 -58 Q -60 0 0 0 Q 60 0 64 -58 Q 0 -44 -64 -58Z" fill="#ffd23c" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M-46 -40 Q -36 -14 -10 -10" fill="none" stroke="#fff3a8" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M-30 -2 h60 v6 h-60z" fill="#f0a21c" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="26" cy="-30" r="6" fill="#ff7fa0" opacity="0.6"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- mouse
def mouse(x, y, s=1.0, belly=1.0, face="happy", rot=0.0, look=(0, 0), paw=None, bib=False, back=False, sx=1.0, sy=1.0, op=1.0):
    """tiny grey mouse ball. x, y = bottom centre. paw: 'pat' | 'wipe' | 'rub' | None."""
    r = 37 * s
    bw = belly
    cy = -r * (0.9 + 0.35 * (bw - 1))
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})" opacity="{op:.2f}">']
    # tail
    o.append(f'<path d="M{r*0.7*bw:.1f} {-r*0.3:.1f} q{r*1.2:.1f} 0 {r*1.1:.1f} {-r*0.9:.1f} q0 {-r*0.5:.1f} {-r*0.4:.1f} {-r*0.6:.1f}" fill="none" stroke="{OL}" stroke-width="{7*s:.1f}" stroke-linecap="round"/>'
             f'<path d="M{r*0.7*bw:.1f} {-r*0.3:.1f} q{r*1.2:.1f} 0 {r*1.1:.1f} {-r*0.9:.1f} q0 {-r*0.5:.1f} {-r*0.4:.1f} {-r*0.6:.1f}" fill="none" stroke="#f4a3b8" stroke-width="{3*s:.1f}" stroke-linecap="round"/>')
    # feet
    o.append(f'<ellipse cx="{-r*0.45:.1f}" cy="-3" rx="{r*0.32:.1f}" ry="{r*0.16:.1f}" fill="#f4a3b8" stroke="{OL}" stroke-width="{3.5*s:.1f}"/>'
             f'<ellipse cx="{r*0.45:.1f}" cy="-3" rx="{r*0.32:.1f}" ry="{r*0.16:.1f}" fill="#f4a3b8" stroke="{OL}" stroke-width="{3.5*s:.1f}"/>')
    # ears
    er = r * 0.55
    for ex in (-1, 1):
        ecx, ecy = ex * r * 0.72, cy - r * 0.95 * (1 if not back else 0.9)
        o.append(f'<circle cx="{ecx:.1f}" cy="{ecy:.1f}" r="{er:.1f}" fill="#a9a6b8" stroke="{OL}" stroke-width="{4.5*s:.1f}"/>')
        if not back:
            o.append(f'<circle cx="{ecx:.1f}" cy="{ecy+2:.1f}" r="{er*0.6:.1f}" fill="#f4a3b8"/>')
    # body
    o.append(f'<ellipse cx="0" cy="{cy:.1f}" rx="{r*bw:.1f}" ry="{r*(1+0.3*(bw-1)):.1f}" fill="#a9a6b8" stroke="{OL}" stroke-width="{5*s:.1f}"/>'
             f'<ellipse cx="{-r*0.3:.1f}" cy="{cy - r*0.45:.1f}" rx="{r*0.28:.1f}" ry="{r*0.14:.1f}" fill="#ffffff" opacity="0.45" transform="rotate(-30 {-r*0.3:.1f} {cy - r*0.45:.1f})"/>')
    if not back:
        # belly patch
        o.append(f'<ellipse cx="0" cy="{cy + r*0.38*bw:.1f}" rx="{r*0.62*bw:.1f}" ry="{r*0.5*(0.8+0.2*bw):.1f}" fill="#dcd8e6"/>')
        lx, ly = look
        fy = cy - r * 0.18
        if face in ("happy", "sniff", "chew", "slurp"):
            o.append(f'<circle cx="{-r*0.3+lx*3:.1f}" cy="{fy+ly*3:.1f}" r="{r*0.14:.1f}" fill="{OL}"/><circle cx="{r*0.3+lx*3:.1f}" cy="{fy+ly*3:.1f}" r="{r*0.14:.1f}" fill="{OL}"/>'
                     f'<circle cx="{-r*0.26+lx*3:.1f}" cy="{fy-3+ly*3:.1f}" r="{r*0.05:.1f}" fill="#fff"/><circle cx="{r*0.34+lx*3:.1f}" cy="{fy-3+ly*3:.1f}" r="{r*0.05:.1f}" fill="#fff"/>')
        elif face in ("content", "wink"):
            if face == "content":
                o.append(f'<path d="M{-r*0.42:.1f} {fy:.1f} q{r*0.12:.1f} {-r*0.16:.1f} {r*0.24:.1f} 0" fill="none" stroke="{OL}" stroke-width="{3.5*s:.1f}" stroke-linecap="round"/>')
            else:
                o.append(f'<circle cx="{-r*0.3:.1f}" cy="{fy:.1f}" r="{r*0.14:.1f}" fill="{OL}"/><circle cx="{-r*0.26:.1f}" cy="{fy-3:.1f}" r="{r*0.05:.1f}" fill="#fff"/>')
            o.append(f'<path d="M{r*0.18:.1f} {fy:.1f} q{r*0.12:.1f} {-r*0.16:.1f} {r*0.24:.1f} 0" fill="none" stroke="{OL}" stroke-width="{3.5*s:.1f}" stroke-linecap="round"/>')
        # nose + whiskers
        tw = 2 * math.sin(x * 0.3 + y) if face == "sniff" else 0
        ny = cy + r * 0.12
        o.append(f'<path d="M{-r*0.2:.1f} {ny+2:.1f} l{-r*0.6:.1f} {-4+tw:.1f} M{-r*0.2:.1f} {ny+6:.1f} l{-r*0.6:.1f} {6-tw:.1f} M{r*0.2:.1f} {ny+2:.1f} l{r*0.6:.1f} {-4+tw:.1f} M{r*0.2:.1f} {ny+6:.1f} l{r*0.6:.1f} {6-tw:.1f}" stroke="{OL}" stroke-width="{2.2*s:.1f}" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="{ny+tw*0.5:.1f}" rx="{r*0.14:.1f}" ry="{r*0.11:.1f}" fill="#ff7fa0" stroke="{OL}" stroke-width="{2.5*s:.1f}"/>')
        if face == "chew":
            o.append(f'<path d="M{-r*0.16:.1f} {ny+r*0.22:.1f} q{r*0.16:.1f} {r*0.14:.1f} {r*0.32:.1f} 0" fill="#7a2a1a" stroke="{OL}" stroke-width="{2.5*s:.1f}"/>')
        elif face == "slurp":
            o.append(f'<ellipse cx="0" cy="{ny+r*0.28:.1f}" rx="{r*0.1:.1f}" ry="{r*0.08:.1f}" fill="#7a2a1a" stroke="{OL}" stroke-width="{2*s:.1f}"/>')
        else:
            o.append(f'<path d="M{-r*0.16:.1f} {ny+r*0.2:.1f} q{r*0.08:.1f} {r*0.1:.1f} {r*0.16:.1f} 0 q{r*0.08:.1f} {r*0.1:.1f} {r*0.16:.1f} 0" fill="none" stroke="{OL}" stroke-width="{2.5*s:.1f}" stroke-linecap="round"/>')
        o.append(f'<ellipse cx="{-r*0.55:.1f}" cy="{ny+2:.1f}" rx="{r*0.12:.1f}" ry="{r*0.07:.1f}" fill="#ff7fa0" opacity="0.6"/><ellipse cx="{r*0.55:.1f}" cy="{ny+2:.1f}" rx="{r*0.12:.1f}" ry="{r*0.07:.1f}" fill="#ff7fa0" opacity="0.6"/>')
        if bib:
            by = ny + r * 0.42
            o.append(f'<path d="M{-r*0.42:.1f} {by:.1f} L{r*0.42:.1f} {by:.1f} L0 {by + r*0.62:.1f}Z" fill="#ffffff" stroke="{OL}" stroke-width="{3*s:.1f}" stroke-linejoin="round"/>'
                     f'<path d="M{-r*0.2:.1f} {by+6:.1f} h{r*0.4:.1f}" stroke="#e85a5a" stroke-width="{3*s:.1f}"/>')
        # paws
        pw = r * 0.2
        if paw == "pat":
            k = math.sin(x * 0.0 + y * 0.0 + paw_phase[0] * 14)
            o.append(f'<circle cx="{r*0.4*bw:.1f}" cy="{cy + r*0.4 + 6*k:.1f}" r="{pw:.1f}" fill="#f4a3b8" stroke="{OL}" stroke-width="{3*s:.1f}"/>')
        elif paw == "wipe":
            k = math.sin(paw_phase[0] * 18)
            o.append(f'<circle cx="{r*0.3*k:.1f}" cy="{ny + r*0.2:.1f}" r="{pw:.1f}" fill="#f4a3b8" stroke="{OL}" stroke-width="{3*s:.1f}"/>'
                     f'<path d="M{r*0.3*k - 12:.1f} {ny + r*0.3:.1f} l14 18 l12 -16z" fill="#ffffff" stroke="{OL}" stroke-width="{2.5*s:.1f}"/>')
        elif paw == "rub":
            k = math.sin(paw_phase[0] * 24) * 4
            o.append(f'<circle cx="{-pw*0.9 + k:.1f}" cy="{cy + r*0.15:.1f}" r="{pw:.1f}" fill="#f4a3b8" stroke="{OL}" stroke-width="{3*s:.1f}"/>'
                     f'<circle cx="{pw*0.9 - k:.1f}" cy="{cy + r*0.15:.1f}" r="{pw:.1f}" fill="#f4a3b8" stroke="{OL}" stroke-width="{3*s:.1f}"/>')
    o.append('</g>')
    return "".join(o)


paw_phase = [0.0]


# ---------------------------------------------------------------- world
def room():
    o = []
    o.append(f'<rect x="-800" y="-400" width="2800" height="1700" fill="url(#wallg)"/>')
    # upper cabinets
    o.append(f'<rect x="-800" y="760" width="2800" height="300" fill="#5bb3a6" stroke="{OL}" stroke-width="7"/>')
    for k, x in enumerate(range(-780, 1900, 230)):
        o.append(f'<rect x="{x}" y="778" width="206" height="262" rx="10" fill="#6cc4b4" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{x+16}" y="794" width="174" height="230" rx="8" fill="none" stroke="#4f9e92" stroke-width="4"/>'
                 f'<rect x="{x+(178 if k % 2 == 0 else 14)}" y="980" width="14" height="40" rx="6" fill="#f2efe8" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="-800" y="1052" width="2800" height="16" fill="#3f8d82" opacity="0.6"/>')
    # under-cabinet light glow
    o.append('<rect x="-800" y="1068" width="2800" height="60" fill="#fff9de" opacity="0.5"/>')
    # backsplash
    o.append(f'<rect x="-800" y="1150" width="2800" height="324" fill="url(#tiles)"/>')
    o.append(f'<rect x="-800" y="1150" width="2800" height="10" fill="#9fd8cf"/>')
    # wall outlet + microwave cord
    o.append(f'<rect x="818" y="1236" width="46" height="66" rx="8" fill="#f4f4f0" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="841" cy="1256" r="5" fill="{OL}"/><circle cx="841" cy="1282" r="5" fill="{OL}"/>'
             f'<path d="M800 1440 Q 830 1440 834 1380 Q 838 1310 841 1286" fill="none" stroke="{OL}" stroke-width="11" stroke-linecap="round"/>'
             f'<path d="M800 1440 Q 830 1440 834 1380 Q 838 1310 841 1286" fill="none" stroke="#e8e8ee" stroke-width="5" stroke-linecap="round"/>'
             f'<rect x="830" y="1272" width="22" height="26" rx="4" fill="#e8e8ee" stroke="{OL}" stroke-width="4"/>')
    # cactus pot right
    o.append(f'<path d="M1170 {CT} l-10 -52 h84 l-10 52z" fill="#e07a4a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<rect x="1156" y="{CT-62}" width="92" height="16" rx="5" fill="#f0915e" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M1190 {CT-62} v-80 q0 -18 12 -18 q12 0 12 18 v80 M1214 {CT-110} h14 q10 0 10 -12 v-18" fill="#6dbb5f" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    return "".join(o)


def counter_front():
    o = []
    # counter slab
    o.append(f'<rect x="-800" y="{CT-14}" width="2800" height="20" fill="#f3efe6" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-800" y="{CT+4}" width="2800" height="38" fill="#d9d2c4" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="-800" y="{CT+8}" width="2800" height="8" fill="#ece7dc"/>')
    # lower cabinets
    o.append(f'<rect x="-800" y="{CT+42}" width="2800" height="{FL-CT-82}" fill="#5bb3a6" stroke="{OL}" stroke-width="6"/>')
    for k, x in enumerate(range(-780, 1900, 230)):
        o.append(f'<rect x="{x}" y="{CT+58}" width="206" height="70" rx="8" fill="#6cc4b4" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{x+78}" y="{CT+86}" width="50" height="12" rx="6" fill="#f2efe8" stroke="{OL}" stroke-width="3.5"/>'
                 f'<rect x="{x}" y="{CT+142}" width="206" height="{FL-CT-198}" rx="8" fill="#6cc4b4" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{x+16}" y="{CT+158}" width="174" height="{FL-CT-232}" rx="6" fill="none" stroke="#4f9e92" stroke-width="4"/>'
                 f'<circle cx="{x+(186 if k % 2 == 0 else 20)}" cy="{CT+190}" r="9" fill="#f2efe8" stroke="{OL}" stroke-width="3.5"/>')
    # kick plate + floor
    o.append(f'<rect x="-800" y="{FL-40}" width="2800" height="40" fill="#3f6f69" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-800" y="{FL}" width="2800" height="900" fill="url(#floort)"/>')
    o.append(f'<rect x="-800" y="{FL}" width="2800" height="34" fill="#1a1028" opacity="0.12"/>')
    hx, hy = HOLE
    o.append(f'<path d="{hole_path(56, 80)}" fill="#2a2234" stroke="{OL}" stroke-width="6"/>'
             f'<path d="{hole_path(46, 70)}" fill="#151020"/>'
             f'<path d="M{hx-58} {hy-50} l-14 -10 M{hx+56} {hy-60} l14 -8" stroke="#3f8d82" stroke-width="5" stroke-linecap="round"/>')
    return "".join(o)


def hole_path(w, h):
    hx, hy = HOLE
    return f"M{hx-w} {hy} V{hy-h+w*0.9:.1f} A {w} {w*0.9:.1f} 0 0 1 {hx+w} {hy-h+w*0.9:.1f} V{hy}Z"


def bin_lid(t):
    """lid flap angle (0 closed, 1 open)."""
    if t < T_BINLAND - 0.06:
        return 0.0
    if t < T_CLIMB1 + 0.1:
        return eout(seg(t, T_BINLAND - 0.06, T_BINLAND + 0.05))
    return 1 - ein(seg(t, T_CLIMB1 + 0.1, T_CLIMB1 + 0.22))


def bin_rot(t):
    return wob(t, 14.3, 0.7, 7, 22)


def bin_back(t):
    x, y = BIN
    o = [shadow(x, FL + 4, 120, 1.0), f'<g transform="rotate({bin_rot(t):.2f} {x} {FL})">']
    o.append(f'<ellipse cx="{x}" cy="{y}" rx="100" ry="20" fill="#2c2838" stroke="{OL}" stroke-width="6"/>')
    lo = bin_lid(t)
    if lo > 0.02:
        # lid flipped up behind the rim (seen from inside)
        h = 110 * lo
        o.append(f'<path d="M{x-100} {y-4} Q {x-100} {y-4-h} {x} {y-4-h*1.05} Q {x+100} {y-4-h} {x+100} {y-4}Z" fill="#7fa6c9" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M{x-70} {y-14} Q {x} {y-h*0.8} {x+70} {y-14}" fill="none" stroke="#a9c6e0" stroke-width="6" opacity="{lo:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def bin_front(t):
    x, y = BIN
    o = [f'<g transform="rotate({bin_rot(t):.2f} {x} {FL})">', f'<path d="M{x-100} {y} L{x-84} {FL-8} Q {x-82} {FL} {x-70} {FL} H{x+70} Q {x+82} {FL} {x+84} {FL-8} L{x+100} {y}Z" fill="#7fa6c9" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>',
         f'<path d="M{x-62} {y+30} L{x-54} {FL-30} M{x} {y+30} V{FL-30} M{x+62} {y+30} L{x+54} {FL-30}" stroke="#5f86a9" stroke-width="8" stroke-linecap="round"/>',
         f'<path d="M{x-84} {y+20} L{x-74} {FL-40}" stroke="#bcd6ec" stroke-width="8" stroke-linecap="round" opacity="0.8"/>',
         f'<path d="M{x-104} {y} Q {x} {y+30} {x+104} {y}" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>',
         f'<path d="M{x-104} {y} Q {x} {y+30} {x+104} {y}" fill="none" stroke="#a9c6e0" stroke-width="5" stroke-linecap="round"/>',
         f'<rect x="{x-30}" y="{FL-16}" width="60" height="14" rx="6" fill="#4a4658" stroke="{OL}" stroke-width="4"/>']
    if bin_lid(t) <= 0.02:
        o.append(f'<ellipse cx="{x}" cy="{y-6}" rx="106" ry="22" fill="#7fa6c9" stroke="{OL}" stroke-width="6"/>'
                 f'<ellipse cx="{x-20}" cy="{y-12}" rx="50" ry="8" fill="#bcd6ec" opacity="0.8"/>'
                 f'<rect x="{x-16}" y="{y-30}" width="32" height="14" rx="6" fill="#5f86a9" stroke="{OL}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- microwave
def door_angle(t):
    a = 100.0
    if t < T_SHUT0:
        a = 100 + wob(t, T_JAM, 0.6, 4, 30)
    elif t < T_SHUT1:
        a = lerp(100, 0, ein(seg(t, T_SHUT0, T_SHUT1)))
    elif t < T_DOPEN0:
        a = 0
    elif t < T_DOPEN1:
        a = lerp(0, 162, eout(seg(t, T_DOPEN0, T_DOPEN1)))
    elif t < T_NSHUT0:
        p = seg(t, T_DOPEN1, T_DOPEN1 + 0.25)
        a = lerp(162, 104, eout(p)) + wob(t, T_DOPEN1 + 0.25, 0.4, 4, 28)
    elif t < T_NSHUT1:
        a = lerp(104, 0, ein(seg(t, T_NSHUT0, T_NSHUT1)))
    elif t < T_D3O0:
        a = 0
    elif t < T_GSH0:
        a = lerp(0, 100, eout(seg(t, T_D3O0, T_D3O1)))
    elif t < T_GSH1:
        a = lerp(100, 0, ein(seg(t, T_GSH0, T_GSH1)))
    elif t < T_PUSH0:
        a = 16 * eout(seg(t, T_GSH1, T_GSHB)) + wob(t, T_GSHB, 0.3, 3, 30)
    elif t < T_CLICK:
        a = lerp(16, 0, eio(seg(t, T_PUSH0, T_CLICK)))
    elif t < T_D4O0:
        a = 0
    else:
        a = lerp(0, 100, eout(seg(t, T_D4O0, T_D4O1))) + wob(t, T_D4O1, 0.5, 5, 26)
    return a


def mw_jolt(t):
    """microwave hop when grumpo slams the counter."""
    k = t - T_LAND
    if 0 <= k < 0.32:
        return -26 * math.sin(math.pi * k / 0.32)
    return 0.0


def running(t):
    return (T_START1 <= t < T_DOPEN0) or (T_START2 <= t < T_D3O0) or (T_START3 <= t < T_DING)


def light_on(t):
    return running(t) or (door_angle(t) > 20 and t > T_SHUT0)


def display(t):
    if T_START1 <= t < T_DOPEN0:
        s = 30 - int(t - T_START1)
        return f"0:{s:02d}", True
    if T_START2 <= t < T_D3O0:
        s = 30 - int(t - T_START2)
        return f"0:{s:02d}", True
    if T_START3 <= t < T_DING:
        s = max(0, int(30 * (1 - seg(t, T_START3, T_DING - 0.05))))
        return f"0:{s:02d}", True
    if T_DING <= t < T_DING + 1.2:
        return ("0:00", True) if int((t - T_DING) * 6) % 2 == 0 else ("", True)
    return "12:00", False


def door_quad(a, u0, u1, v0, v1):
    """points of a sub-rectangle of the door (u: 0 hinge..1 edge, v: 0 top..1 bottom) in world coords."""
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    h = DB - DT
    yc = (DT + DB) / 2

    def P(u, v):
        x = HX + u * DW * ca
        k = 1 + 0.16 * sa * u
        y = yc + (v - 0.5) * h * k
        return f"{x:.1f},{y:.1f}"
    return " ".join([P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)])


def door_edge(a, v=0.5):
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    h = DB - DT
    k = 1 + 0.16 * sa
    return HX + DW * ca, (DT + DB) / 2 + (v - 0.5) * h * k


def mw_body(t, jy, contents):
    """body + cavity (with contents svg) — door drawn separately."""
    o = [f'<g transform="translate(0 {jy:.1f})">']
    o.append(shadow((MX0 + MX1) / 2, CT + 2 - jy, 260, 1.0))
    # body
    o.append(f'<rect x="{MX0}" y="{MY0}" width="{MX1-MX0}" height="{MY1-MY0}" rx="22" fill="#e9ecf2" stroke="{OL}" stroke-width="8"/>'
             f'<rect x="{MX0+10}" y="{MY0+8}" width="{MX1-MX0-20}" height="10" rx="5" fill="#ffffff" opacity="0.8"/>'
             f'<path d="M{MX0+8} {MY1-16} H{MX1-8}" stroke="#c4c9d4" stroke-width="8" stroke-linecap="round"/>')
    for fx in (MX0 + 40, MX1 - 40):
        o.append(f'<rect x="{fx-18}" y="{MY1-4}" width="36" height="12" rx="4" fill="#4a4658" stroke="{OL}" stroke-width="4"/>')
    # vent slots top right
    for k in range(5):
        o.append(f'<path d="M{690 + k*20} {MY0+26} v22" stroke="#9aa0ad" stroke-width="5" stroke-linecap="round"/>')
    # cavity
    x0, y0, x1, y1 = CAV
    lit = light_on(t)
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="10" fill="{"url(#mwlight)" if lit else "url(#mwdark)"}" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M{x0+14} {y0+12} L{x0+34} {y0+30} L{x1-34} {y0+30} L{x1-14} {y0+12} M{x0+34} {y0+30} V{y1-26} M{x1-34} {y0+30} V{y1-26}" fill="none" stroke="{"#e8c46a" if lit else "#2e2b3a"}" stroke-width="4"/>')
    # turntable
    tx, ty = TURN
    o.append(f'<ellipse cx="{tx}" cy="{ty}" rx="112" ry="15" fill="{"#fff4d0" if lit else "#6d6980"}" fill-opacity="0.85" stroke="{OL}" stroke-width="4"/>'
             f'<ellipse cx="{tx}" cy="{ty-2}" rx="86" ry="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.6"/>')
    o.append(contents)
    if lit:
        o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="10" fill="#fff2b0" opacity="{0.10 + 0.04*math.sin(t*30):.2f}"/>')
    # panel
    o.append(f'<rect x="662" y="{MY0+14}" width="126" height="{MY1-MY0-34}" rx="10" fill="#d7dbe4" stroke="{OL}" stroke-width="5"/>')
    txt, on = display(t)
    o.append(f'<rect x="672" y="1240" width="106" height="44" rx="8" fill="#1d2a24" stroke="{OL}" stroke-width="4"/>')
    if txt:
        col = "#6dff9a" if on else "#3fae68"
        o.append(f'<text x="725" y="1275" font-family="DejaVu Sans Mono" font-weight="bold" font-size="32" text-anchor="middle" fill="{col}">{txt}</text>')
    for row in range(3):
        for c in range(3):
            bx, by = 682 + c * 43, 1305 + row * 30
            pr = 0
            for tt, (kx, ky) in zip(T_TAPS, KEYS):
                if abs(kx - bx) < 1 and abs(ky - by) < 1 and 0 <= t - tt < 0.1:
                    pr = 3
            o.append(f'<rect x="{bx-16}" y="{by-10+pr}" width="32" height="20" rx="6" fill="#f6f7fa" stroke="{OL}" stroke-width="3.5"/>')
    # start (green)
    prs = 0
    for tt in (T_START1, T_START2, T_START3):
        if 0 <= t - tt < 0.12:
            prs = 4
    sx_, sy_ = BTN_START
    o.append(f'<rect x="{sx_-44}" y="{sy_-13+prs}" width="88" height="26" rx="9" fill="#5fd36a" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M{sx_-7} {sy_-7+prs} l14 7 l-14 7z" fill="#ffffff"/>')
    # door-open button (grey, door icon)
    prd = 0
    for tt in (T_REL, T_NDOOR, T_MBTN):
        if 0 <= t - tt < 0.14:
            prd = 4
    dx_, dy_ = BTN_DOOR
    o.append(f'<rect x="{dx_-44}" y="{dy_-17+prd}" width="88" height="32" rx="9" fill="#9aa0ad" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{dx_-10}" y="{dy_-10+prd}" width="16" height="20" fill="none" stroke="#ffffff" stroke-width="3.5"/>'
             f'<path d="M{dx_+10} {dy_+prd} h14 m-6 -6 l6 6 l-6 6" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def mw_door(t, jy, contents_seen):
    a = door_angle(t)
    o = [f'<g transform="translate(0 {jy:.1f})">']
    lit = light_on(t)
    if a < 90:
        # outer face: frame + window (interior seen through tinted glass)
        o.append(f'<polygon points="{door_quad(a, 0, 1, 0, 1)}" fill="#f4f6fa" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
        if a < 3:
            o.append(f'<polygon points="{door_quad(a, 0.06, 0.94, 0.08, 0.92)}" fill="{"#ffe9a0" if lit else "#3a3648"}"/>')
            o.append(contents_seen)
        o.append(f'<polygon points="{door_quad(a, 0.06, 0.94, 0.08, 0.92)}" fill="url(#glassd)" opacity="{0.55 if lit else 1:.2f}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
        o.append(f'<polygon points="{door_quad(a, 0.06, 0.94, 0.08, 0.92)}" fill="url(#mesh)" opacity="0.6"/>')
        o.append(f'<polygon points="{door_quad(a, 0.12, 0.22, 0.14, 0.5)}" fill="#ffffff" opacity="0.25"/>')
        # handle bar at the edge
        o.append(f'<polygon points="{door_quad(a, 0.955, 0.99, 0.12, 0.88)}" fill="#c4c9d4" stroke="{OL}" stroke-width="4"/>')
    else:
        # inner face (seen when swung past 90)
        o.append(f'<polygon points="{door_quad(a, 0, 1, 0, 1)}" fill="#cfd4de" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
        o.append(f'<polygon points="{door_quad(a, 0.08, 0.92, 0.1, 0.9)}" fill="#9aa0ad" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
        o.append(f'<polygon points="{door_quad(a, 0.16, 0.84, 0.2, 0.8)}" fill="url(#mesh)" opacity="0.7"/>')
    # door thickness near-edge strip when roughly edge-on
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- food states
def turn_ang(t):
    a = 0.0
    for t0, t1 in ((T_START1, T_DOPEN0), (T_START2, T_D3O0), (T_START3, T_DING)):
        a += max(0.0, min(t, t1) - t0) * 2.6
    return a


def las_state(t):
    """returns dict(x, y, rot, layer('cav'|'front'|'none'), food, frost, turn)."""
    s = dict(x=0.0, y=0.0, rot=0.0, layer="front", food=1.0, frost=1.0, turn=0.0, sc=1.0)
    if t < T_IN:
        g = g_state(t)
        s["x"], s["y"] = g["x"], g["y"] - GR - 34
        s["rot"] = -6
    elif t < T_JAM:
        p = eio(seg(t, T_IN, T_JAM))
        s["x"], s["y"] = lerp(GHOME[0], 441, p), lerp(GHOME[1] - GR - 34, FOODY, p)
        s["rot"] = lerp(-6, 0, p)
        s["layer"] = "front"
    elif t < T_LAND:
        s["x"], s["y"] = 441 + 3 * math.sin(t * 70) * (t < T_HOP), FOODY
        if t >= T_HOP:
            s["x"] = lerp(441, 425, eout(seg(t, T_HOP, T_HOP + 0.15)))
        s["layer"] = "cav"
    elif t < T_YANK0:
        p = eout(seg(t, T_LAND, T_LAND + 0.25))
        s["x"], s["y"] = lerp(425, TURN[0], p), FOODY - 30 * math.sin(math.pi * p)
        s["layer"] = "cav"
        s["turn"] = turn_ang(t)
    elif t < T_YANK1:
        p = eio(seg(t, T_YANK0, T_YANK1))
        s["x"], s["y"] = lerp(TURN[0], 420, p), lerp(FOODY, 1330, p)
        s["layer"] = "front"
        s["turn"] = turn_ang(t) * (1 - p)
    elif t < T_FLING1:
        p = seg(t, T_YANK1, T_FLING1)
        s["x"], s["y"] = arc(p, (420, 1330), (BIN[0], BIN_G - GR - 4), 200)
        s["rot"] = -560 * p
        s["layer"] = "front"
    elif t < T_CLIMB0:
        k = t - T_FLING1
        if k < 0.35:
            q = k / 0.35
            s["x"], s["y"] = BIN[0] - 40 * q, BIN_G - GR - 4 - 140 * 4 * q * (1 - q) + 60 * q
            s["rot"] = -200 * q
        else:
            s["x"], s["y"] = BIN[0], BIN[1] + 6
        s["layer"] = "binfront"
    elif t < T_LIN0:
        # in grumpo's left hand
        g = g_state(t)
        hp = g["hands"][0]
        if t < T_CLIMB1:
            s["x"], s["y"] = g["x"], g["y"] + 150
            s["layer"] = "binfront"
            return s
        if hp is None:
            s["layer"] = "none"
            return s
        s["x"], s["y"] = hp[0] - 10, hp[1] + 26
        s["rot"] = 0 if t > T_CLIMB2 else -10
        s["layer"] = "front"
        s["frost"] = 1.0
    elif t < T_LIN1:
        p = eio(seg(t, T_LIN0, T_LIN1))
        s["x"], s["y"] = lerp(230, TURN[0], p), lerp(1430, FOODY, p)
        s["layer"] = "front" if p < 0.75 else "cav"
    else:
        s["x"], s["y"] = TURN[0], FOODY
        s["layer"] = "cav"
        s["turn"] = turn_ang(t) - turn_ang(T_START3) + 0.0
        if t >= T_START3:
            s["frost"] = 1 - seg(t, T_START3, T_DING)
        if t >= T_DING:
            s["frost"] = 0.0
        f = 1.0
        for k, tc in enumerate(T_CHOMPS):
            if t >= tc:
                f = 1 - (k + 1) / 3
        s["food"] = f if f > 0.01 else 0.0
        if t >= T_CHOMPS[-1]:
            s["food"] = 0.0
    if t < T_START3 and t >= T_START1:
        # thaw a bit in rounds 1-2 (never fully)
        s["frost"] = min(s["frost"], 1 - 0.25 * seg(t, T_START1, T_DOPEN0))
    return s


def bowl_state(t):
    s = dict(x=0.0, y=0.0, rot=0.0, layer="front", soup=1.0, frost=1.0, turn=0.0)
    if t < T_IN:
        n = n_state(t)
        s["x"], s["y"] = n["x"], n["y"] - NR - 30
        s["rot"] = 6
    elif t < T_JAM:
        p = eio(seg(t, T_IN, T_JAM))
        s["x"], s["y"] = lerp(NHOME[0], 576, p), lerp(NHOME[1] - NR - 30, FOODY, p)
        s["rot"] = lerp(6, 0, p)
    elif t < T_LAND:
        s["x"], s["y"] = 576 - 3 * math.sin(t * 70) * (t < T_HOP), FOODY
        if t >= T_HOP:
            s["x"] = lerp(576, 560, eout(seg(t, T_HOP, T_HOP + 0.15)))
        s["layer"] = "cav"
    elif t < 2.7:
        p = seg(t, T_LAND + 0.02, 2.7)
        s["x"], s["y"] = arc(p, (560, FOODY), (585, MY0 + 2), 330)
        s["y"] = min(s["y"], lerp(FOODY, MY0 + 2, p) - 330 * 4 * p * (1 - p))
        s["rot"] = 720 * eout(p)
        s["layer"] = "front"
    elif t < T_NREACH1:
        s["x"], s["y"] = 585, MY0 + 2
        s["rot"] = wob(t, 2.7, 0.5, 8, 30)
        s["layer"] = "front"
        s["mw"] = True
    elif t < T_BOWLIN0:
        n = n_state(t)
        s["x"], s["y"] = n["x"], n["y"] - NR - 24
        s["layer"] = "front"
    elif t < T_BOWLIN1:
        p = eio(seg(t, T_BOWLIN0, T_BOWLIN1))
        s["x"], s["y"] = lerp(NHOME[0] * 0 + 320, TURN[0], p), lerp(GHOME[1] - NR - 24, FOODY, p)
        s["layer"] = "front" if p < 0.8 else "cav"
    elif t < T_LIFT0:
        s["x"], s["y"] = TURN[0], FOODY
        s["layer"] = "cav"
        s["turn"] = turn_ang(t)
        s["frost"] = 1 - 0.25 * seg(t, T_START2, T_D3O0)
    elif t < T_LIFT1:
        p = eio(seg(t, T_LIFT0, T_LIFT1))
        s["x"], s["y"] = TURN[0], lerp(FOODY, 1330, p)
        s["layer"] = "cav"
        s["frost"] = 0.75
    elif t < T_BSET0:
        s["x"], s["y"] = TURN[0], 1330
        s["layer"] = "cav"
        s["frost"] = 0.75
    elif t < T_BSET1:
        p = eio(seg(t, T_BSET0, T_BSET1))
        s["x"], s["y"] = TURN[0], lerp(1330, FOODY - 50, p)
        s["layer"] = "cav"
        s["frost"] = 0.75
    else:
        s["layer"] = "cav"
        s["x"] = TURN[0]
        las = las_state(t)
        base = FOODY - 50 if las["food"] > 0.01 else FOODY - 20
        s["y"] = base
        if t >= T_CHOMPS[-1]:
            p = eout(seg(t, T_CHOMPS[-1], T_CHOMPS[-1] + 0.12))
            s["y"] = lerp(FOODY - 50, FOODY - 20, p)
        s["turn"] = turn_ang(t) - turn_ang(T_START3)
        s["frost"] = 0.75 * (1 - seg(t, T_START3, T_DING))
        s["soup"] = 1 - eio(seg(t, T_SLURP0, T_SLURP1))
    return s


# ---------------------------------------------------------------- character states
def g_state(t):
    g = dict(x=GHOME[0], y=GHOME[1], rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), red=0.0,
             hands=[None, None], stars=False, vis=True, bump=False, layer="counter")
    x0, y0 = GHOME
    if t < T_IN:
        p = eout(seg(t, 0, T_IN))
        g["x"] = lerp(230, x0, p)
        g["rot"] = -10 * (1 - p)
        g["ex"], g["look"] = "angry", (1, -0.2)
        g["hands"] = [(g["x"] - 70, g["y"] - GR - 10), (g["x"] + 70, g["y"] - GR - 10)]
        return g
    if t < T_HOP:
        las = (441, FOODY)
        if t < T_JAM:
            p = eio(seg(t, T_IN, T_JAM))
            g["x"] = lerp(x0, 318, p)
            g["rot"] = 10 * p
            g["ex"] = "angry"
        else:
            g["x"] = 318 + 3 * math.sin(t * 70)
            g["rot"] = 10 + 2 * math.sin(t * 50)
            g["face"] = "strain"
            g["red"] = 0.35 * seg(t, T_JAM, T_HOP)
            if t >= T_HOP - 0.14:
                g["face"] = None
                g["ex"], g["look"] = "smug", (0, 1)
        lx = las[0] - 75
        g["hands"] = [(lx + 6, las[1] - 40), (lx + 10, las[1] - 12)] if t >= T_JAM - 0.05 else \
                     [(lerp(g["x"] - 70, lx + 6, seg(t, T_IN, T_JAM)), lerp(g["y"] - GR - 10, las[1] - 40, seg(t, T_IN, T_JAM))),
                      (lerp(g["x"] + 70, lx + 10, seg(t, T_IN, T_JAM)), lerp(g["y"] - GR - 10, las[1] - 12, seg(t, T_IN, T_JAM)))]
        return g
    if t < T_LAND:
        p = seg(t, T_HOP, T_LAND)
        h = 170 * math.sin(math.pi * min(1, p * 1.15)) if p < 0.87 else 0
        g["x"] = 310
        g["y"] = y0 - h
        g["ex"], g["look"] = "smug", (1, 0.4)
        g["sx"], g["sy"] = (0.92, 1.08) if p < 0.5 else (1.0, 1.0)
        return g
    if t < T_GH0:
        g["x"] = 310
        g["sx"], g["sy"] = squash(t, T_LAND, 0.3, 0.25)
        g["ex"], g["look"] = "smug", (1, -0.3)
        if t >= T_DGRAB:
            a = door_angle(t)
            ex_, ey_ = door_edge(a)
            hp = (lerp(g["x"] + 90, ex_, eout(seg(t, T_DGRAB, T_SHUT0))), lerp(g["y"], ey_, eout(seg(t, T_DGRAB, T_SHUT0))))
            g["hands"] = [None, hp]
        return g
    if t < T_GB0:
        if t < T_GH1:
            p = seg(t, T_GH0, T_GH1)
            g["x"], g["y"] = arc(eio(p), (310, y0), (860, NFLAT_Y - NR * FLAT - GR + 8), 150)
            g["rot"] = 20 * math.sin(math.pi * p)
            g["ex"] = "smug"
            return g
        g["x"], g["y"] = 860, NFLAT_Y - NR * FLAT - GR + 8
        g["sx"], g["sy"] = squash(t, T_GH1, 0.25, 0.15)
        g["ex"], g["look"] = "smug", (-1, 0.3)
        hp = None
        for tt, kp in zip(T_TAPS + (T_START1,), KEYS + [BTN_START]):
            if tt - 0.08 <= t < tt + 0.1:
                hp = (kp[0] + 6, kp[1] + 6)
        if hp is None and t < T_START1 + 0.1:
            hp = (760, 1340)
        g["hands"] = [hp, None]
        return g
    if t < T_GB1:
        p = seg(t, T_GB0, T_GB1)
        g["x"], g["y"] = arc(eio(p), (860, NFLAT_Y - NR * FLAT - GR + 8), (x0, y0), 120)
        g["rot"] = -18 * math.sin(math.pi * p)
        g["ex"] = "smug"
        return g
    if t < T_WHACK:
        g["sx"], g["sy"] = squash(t, T_GB1, 0.3, 0.18)
        g["rot"] = -5
        g["face"] = "bliss"
        g["hands"] = [(x0 - 34, y0 + 46), (x0 + 38, y0 + 52)]
        if t >= T_REL:
            g["face"] = None
            g["ex"], g["look"] = "shock", (1, -0.2)
        return g
    if t < T_CLIMB0:
        g["layer"] = "bin"
        p = seg(t, T_WHACK, T_BINLAND)
        if p < 1:
            g["x"], g["y"] = arc(p, (x0, y0), (BIN[0], BIN_G - 40), 230)
            g["rot"] = -540 * p
            g["ex"] = "shock"
            return g
        k = t - T_BINLAND
        g["x"] = BIN[0]
        g["y"] = BIN_G + 30 * math.exp(-k * 9) * math.cos(k * 30)
        g["face"] = "dizzy"
        g["stars"] = True
        if t >= T_LASHIT:
            g["face"] = None
            g["stars"] = t < T_LASHIT + 0.6
            g["ex"], g["look"] = ("shock", (0, -1)) if t < T_LASHIT + 0.5 else ("angry", (1, -0.6))
            g["red"] = 0.2 * seg(t, T_LASHIT + 0.5, T_LASHIT + 0.8)
            g["bump"] = True
            hy = BIN_G - GR - 20 if t < T_LASHIT + 0.35 else BIN[1] - 20
            g["hands"] = [(BIN[0] - 70, hy), (BIN[0] + 70, hy)]
        return g
    # climbing back
    g["bump"] = True
    if t < T_CLIMB2:
        g["layer"] = "bin" if t < T_CLIMB1 else "counter"
        if t < T_CLIMB1:
            p = eout(seg(t, T_CLIMB0, T_CLIMB1))
            g["x"], g["y"] = BIN[0], lerp(BIN_G, BIN_G - 150, p)
        else:
            p = seg(t, T_CLIMB1, T_CLIMB2)
            g["x"], g["y"] = arc(eio(p), (BIN[0], BIN_G - 150), (x0, y0), 120)
        g["ex"], g["red"] = "angry", 0.2
        g["look"] = (1, -0.6)
        g["hands"] = [(g["x"] - 80, g["y"] + 118), (g["x"] + 80, g["y"] + 118)] if t < T_CLIMB1 else [(g["x"] - 130, g["y"] + 10), None]
        return g
    g["ex"], g["red"] = "angry", 0.2 * (1 - seg(t, T_GROWL1, T_GROWL1 + 0.3))
    g["look"] = (1, -0.2)
    g["sx"], g["sy"] = squash(t, T_CLIMB2, 0.3, 0.2)
    lhand = (x0 - 128, y0 + 20)
    g["hands"] = [lhand, None]
    if T_STOMP <= t < T_STOMP + 0.2:
        g["sx"], g["sy"] = squash(t, T_STOMP, 0.2, 0.12)
    if t >= T_GROWL1:
        k = t - T_GROWL1
        if k < 0.6:
            g["sx"] = 1 + 0.05 * math.sin(k * 40) * (1 - k / 0.6)
            g["sy"] = 1 - 0.05 * math.sin(k * 40) * (1 - k / 0.6)
            g["ex"], g["look"] = "shock", (0, 1)
    if t >= T_LOOKB:
        g["face"], g["ex"] = "glum", "grumpy"
        g["look"] = (0, 1) if t < T_SIGH + 0.15 else (1, 0)
        if T_SIGH <= t < T_SIGH + 0.3:
            g["sy"] = 1 - 0.06 * math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.3))
    if t >= T_IDEA:
        g["face"] = None
        g["ex"], g["look"] = "smug", (1, -0.3)
        g["hands"] = [lhand, (x0 + 60, y0 - GR - 40 + 6 * math.sin(t * 20))] if t < T_BUB1 else [lhand, None]
    if t >= T_LIFT0:
        g["ex"], g["look"] = "smug", (1, 0)
        if t < T_LIN0:
            g["hands"] = [lhand, (TURN[0], 1338 + 30 * (1 - eio(seg(t, T_LIFT0, T_LIFT1))))]
        elif t < T_BSET1:
            las = las_state(t)
            g["hands"] = [(las["x"] - 75, las["y"] - 26), (TURN[0], 1338)]
            if t >= T_BSET0:
                b = bowl_state(t)
                g["hands"] = [None, (b["x"], b["y"] - 10)]
        elif t < T_GSH1:
            a = door_angle(t)
            ex_, ey_ = door_edge(a)
            g["hands"] = [None, (ex_, ey_)]
            g["ex"] = "smug"
        elif t < T_PUSH0:
            g["ex"], g["look"] = "suspicious", (1, 0)
            g["hands"] = [None, None]
        elif t < T_START3:
            g["face"] = "strain" if t < T_CLICK else None
            g["ex"] = "smug"
            g["x"] = x0 + 14 * seg(t, T_PUSH0, T_PUSH0 + 0.1)
            g["hands"] = [(430, 1320), (436, 1404)]
            g["rot"] = 8 if t < T_CLICK else 0
        else:
            g["hands"] = [None, None]
            g["x"] = x0 + 14 + 26 * eio(seg(t, 11.6, 12.6))
            g["face"] = "drool"
            g["look"] = (1, 0)
            if 11.4 <= t < 12.1:
                g["face"] = None
                g["ex"], g["look"] = "suspicious", (1, -0.2)
            if t >= 12.1:
                g["face"] = None
                g["ex"], g["look"] = "suspicious", (1, 0.2)
            if t >= T_DING:
                g["face"] = None
                g["ex"], g["look"] = "shock", (1, -0.2)
            if t >= T_LUNGE0:
                p = eio(seg(t, T_LUNGE0, T_LUNGE1))
                g["x"] = lerp(x0 + 40, 470, p)
                g["ex"] = "angry"
                g["hands"] = [None, (g["x"] + 140, g["y"] - 20)]
            if t >= T_LUNGE1:
                g["vis"] = False
    if t >= T_REVEAL:
        g["vis"] = True
        g["hands"] = [None, None]
        g["layer"] = "front"
        if t < T_UP0:
            g["x"], g["y"] = 550, FL - GR
            g["rot"] = -14
            g["ex"], g["look"] = "angry", (1, 0)
            g["hands"] = [None, (670, FL - NR - 30)]
            g["red"] = 0.25
            g["sx"], g["sy"] = squash(t, T_REVEAL, 0.25, -0.12)
            if t >= T_LOOKUP:
                g["ex"], g["look"] = "suspicious", (0.6, -1)
                g["rot"] = -6
        elif t < T_UP1:
            p = seg(t, T_UP0, T_UP1)
            g["x"], g["y"] = arc(eio(p), (550, FL - GR), (x0 + 10, y0), 150)
            g["ex"], g["look"] = "suspicious", (1, -0.6)
        else:
            g["x"], g["y"] = x0 + 10, y0
            g["layer"] = "counter"
            g["sx"], g["sy"] = squash(t, T_UP1, 0.3, 0.2)
            g["ex"], g["look"] = "suspicious", (1, 0)
            if t >= T_BURP:
                g["ex"], g["look"] = "shock", (1, 0.3)
                mx = mouse_state(t)["x"]
                g["look"] = (cl((mx - g["x"]) / 300, -1, 1), 0.3)
            if t >= T_DUET:
                k = t - T_DUET
                if k < 0.5:
                    g["sx"] = 1 + 0.05 * math.sin(k * 40) * (1 - k / 0.5)
                    g["sy"] = 1 - 0.05 * math.sin(k * 40) * (1 - k / 0.5)
            if t >= T_SAG0:
                p = eout(seg(t, T_SAG0, T_SAG1))
                g["face"] = "glum"
                g["look"] = (0.3, 1)
                g["sy"] = 1 - 0.13 * p
                g["sx"] = 1 + 0.08 * p
                g["y"] = y0 + GR * 0.13 * p
    return g


def n_state(t):
    n = dict(x=NHOME[0], y=NHOME[1], rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0),
             hands=[None, None], stars=False, vis=True, layer="counter")
    x0, y0 = NHOME
    if t < T_IN:
        p = eout(seg(t, 0, T_IN))
        n["x"] = lerp(990, x0, p)
        n["rot"] = 10 * (1 - p)
        n["face"], n["look"] = "frown", (-1, -0.2)
        n["hands"] = [(n["x"] - 62, n["y"] - NR - 6), (n["x"] + 62, n["y"] - NR - 6)]
        return n
    if t < T_LAND:
        b = (576, FOODY)
        rx = b[0] + 64
        if t < T_JAM:
            p = eio(seg(t, T_IN, T_JAM))
            n["x"] = lerp(x0, 850, p)
            n["rot"] = -10 * p
            n["face"] = "frown"
            n["hands"] = [(lerp(n["x"] - 62, rx - 4, p), lerp(n["y"] - NR - 6, b[1] - 44, p)),
                          (lerp(n["x"] + 62, rx + 2, p), lerp(n["y"] - NR - 6, b[1] - 14, p))]
        else:
            n["x"] = 850 - 3 * math.sin(t * 70)
            n["rot"] = -10 - 2 * math.sin(t * 50)
            n["face"] = "strain"
            if t >= T_HOP:
                p = eout(seg(t, T_HOP, T_HOP + 0.15))
                n["x"] = lerp(850, 826, p)
                n["face"] = "gasp"
                n["look"] = (-1, 0)
                rx -= 16 * p
            n["hands"] = [(rx - 4, b[1] - 44), (rx + 2, b[1] - 14)]
        return n
    if t < T_BONK:
        p = eout(seg(t, T_LAND, T_BONK))
        n["x"], n["y"] = lerp(826, 860, p), lerp(y0, 1060 + NR * 0.85, p)
        n["rot"] = 160 * p
        n["face"], n["look"] = "gasp", (0, -1)
        n["sx"], n["sy"] = (0.9, 1.12)
        return n
    if t < T_NFLAT:
        p = ein(seg(t, T_BONK, T_NFLAT))
        n["x"], n["y"] = 860, lerp(1060 + NR * 0.8, y0, p)
        n["rot"] = 160 + 200 * p
        n["sx"], n["sy"] = squash(t, T_BONK, 0.18, 0.25)
        n["ex"] = "dizzy"
        n["stars"] = True
        return n
    if t < T_NPOP:
        n["x"] = 860
        sy = FLAT
        if T_GH1 <= t < T_GB0:
            sy = FLAT * (0.82 if t < T_GH1 + 0.2 else 0.88)
        k = t - T_NFLAT
        if k < 0.25:
            sy = lerp(0.7, sy, eout(k / 0.25))
        n["sy"] = sy
        n["sx"] = 1 + (1 - sy) * 0.95
        n["y"] = CT - NR * sy
        n["ex"] = "dizzy"
        n["stars"] = t < T_GH1 or t >= T_GB0
        return n
    if t < T_NREACH0:
        n["x"] = 860
        k = t - T_NPOP
        if k < 0.35:
            q = eback(k / 0.35, 2.4)
            n["sy"] = lerp(FLAT, 1.0, q)
            n["sx"] = 1 + (1 - n["sy"]) * 0.6
            n["y"] = CT - NR * n["sy"]
        n["ex"] = "dizzy"
        n["stars"] = t < T_NSHAKE
        if t >= T_NSHAKE:
            n["ex"] = "happy"
            n["face"], n["look"] = "frown", (-1, 0)
            n["rot"] = 14 * math.sin((t - T_NSHAKE) * 30) * (1 - seg(t, T_NSHAKE, T_NSHAKE + 0.22))
        if t >= T_GLINT:
            n["face"], n["look"] = "frown", (-1, 0.6)
        if t >= T_GLINT + 0.15:
            n["face"] = "sly"
        if T_REL - 0.12 <= t < T_REL + 0.12:
            n["hands"] = [(BTN_DOOR[0] + 30, BTN_DOOR[1]), None]
        if t >= T_WHACK:
            n["face"], n["look"] = "laugh", (-1, 0)
            n["sy"] = 1 + 0.05 * abs(math.sin(t * 24))
        return n
    if t < T_NH0:
        p = eout(seg(t, T_NREACH0, T_NREACH1))
        n["x"] = 860
        n["face"], n["look"] = "sly", (-1, -1)
        n["hands"] = [(lerp(800, 600, p), lerp(1330, MY0 - 30, p)), None]
        return n
    if t < T_NH1:
        p = seg(t, T_NH0, T_NH1)
        n["x"], n["y"] = arc(eio(p), (860, y0), (320, y0), 90)
        n["rot"] = -14 * math.sin(math.pi * p)
        n["face"] = "sly"
        n["hands"] = [(n["x"] - 50, n["y"] - NR - 20), (n["x"] + 50, n["y"] - NR - 20)]
        return n
    if t < T_NHB0:
        n["x"], n["y"] = 320, y0
        n["sx"], n["sy"] = squash(t, T_NH1, 0.22, 0.15)
        n["face"], n["look"] = "sly", (1, 0)
        bh = [(n["x"] - 50, n["y"] - NR - 20), (n["x"] + 50, n["y"] - NR - 20)]
        if t < T_YANK1:
            p = eio(seg(t, T_YANK0 - 0.05, T_YANK0 + 0.06))
            n["hands"] = [bh[0], (lerp(bh[1][0], TURN[0] - 60, p), lerp(bh[1][1], 1420, p))]
            if t >= T_YANK0:
                las = las_state(t)
                n["hands"] = [bh[0], (las["x"] - 70, las["y"] - 24)]
        elif t < T_BOWLIN0:
            n["face"] = "laugh"
            n["hands"] = [bh[0], (lerp(250, 220, seg(t, T_YANK1, T_BOWLIN0)), 1250)]
        elif t < T_BOWLIN1:
            b = bowl_state(t)
            n["hands"] = [(b["x"] - 66, b["y"] - 30), (b["x"] + 66, b["y"] - 30)]
        elif t < T_NSHUT1 + 0.02:
            a = door_angle(t)
            ex_, ey_ = door_edge(a)
            n["hands"] = [None, (ex_, ey_)]
            n["face"] = "sly"
        return n
    if t < T_NHB1:
        p = seg(t, T_NHB0, T_NHB1)
        n["x"], n["y"] = arc(eio(p), (320, y0), (x0, y0), 80)
        n["face"] = "sly"
        return n
    # right side again
    n["x"], n["y"] = x0, y0
    n["sx"], n["sy"] = squash(t, T_NHB1, 0.22, 0.15)
    if t < T_START2 + 0.15:
        n["face"], n["look"] = "sly", (-1, 0.4)
        if t >= T_START2 - 0.1:
            n["hands"] = [(BTN_START[0] + 30, BTN_START[1]), None]
        return n
    if t < T_CLIMB1:
        n["face"] = "chill"
        n["rot"] = 4 * math.sin(t * 4)
        n["hands"] = [(x0 - 80, y0 - 88), (x0 + 80, y0 - 88)]
        return n
    if t < T_GROWL2:
        n["face"], n["look"] = "frown", (-1, 0)
        if t >= T_GROWL1:
            n["face"], n["look"] = "gasp", (-1, 0.6)
        return n
    if t < T_LOOKB:
        k = t - T_GROWL2
        n["sx"] = 1 + 0.06 * math.sin(k * 44) * max(0, 1 - k / 0.5)
        n["sy"] = 1 - 0.06 * math.sin(k * 44) * max(0, 1 - k / 0.5)
        n["face"], n["look"] = "gasp", (0, 1)
        return n
    if t < T_IDEA:
        n["face"], n["look"] = "sad", (0, 1) if t < T_SIGH + 0.15 else (-1, 0)
        if T_SIGH <= t < T_SIGH + 0.3:
            n["sy"] = 1 - 0.07 * math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.3))
        return n
    if t < T_NDOOR - 0.12:
        n["face"], n["look"] = "frown", (-1, -0.3)
        if t >= T_NOD0:
            n["ex"], n["face"] = "joy", None
            q = seg(t, T_NOD0, T_NOD1)
            n["y"] = y0 + 14 * abs(math.sin(q * math.pi * 2))
            n["sy"] = 1 - 0.06 * abs(math.sin(q * math.pi * 2))
        return n
    if t < T_PUSH0 - 0.1:
        n["ex"], n["look"] = "happy", (-1, 0.2)
        if t < T_NDOOR + 0.14:
            n["hands"] = [(BTN_DOOR[0] + 30, BTN_DOOR[1]), None]
        return n
    if t < T_START3 + 0.15:
        if t < T_CLICK + 0.05:
            n["face"] = "strain"
            n["x"] = x0 - 20 * seg(t, T_PUSH0 - 0.1, T_PUSH0)
            n["hands"] = [(632, 1320), (632, 1404)]
            n["rot"] = -8
        else:
            n["x"] = x0 - 20
            n["ex"], n["look"] = "joy", (0, 0)
            if t >= T_START3 - 0.1:
                n["ex"] = "happy"
                n["hands"] = [(BTN_START[0] + 30, BTN_START[1]), None]
        return n
    if t < T_LUNGE0:
        n["x"] = x0 - 20 - 25 * eio(seg(t, 11.6, 12.6))
        n["face"], n["look"] = "drool", (-1, 0)
        if 11.4 <= t < 12.1:
            n["face"], n["look"] = "sly", (-1, 0)
        if 12.1 <= t:
            n["face"], n["look"] = "sly", (-1, 0.4)
        if t >= T_DING:
            n["face"], n["look"] = "gasp", (-1, -0.3)
        return n
    if t < T_REVEAL:
        p = eio(seg(t, T_LUNGE0, T_LUNGE1))
        n["x"] = lerp(x0 - 45, 640, p)
        n["face"], n["look"] = "frown", (-1, 0)
        n["hands"] = [(n["x"] - 120, n["y"] - 20), None]
        if t >= T_LUNGE1:
            n["vis"] = False
        return n
    n["layer"] = "front"
    if t < T_UP0:
        n["x"], n["y"] = 690, FL - NR
        n["rot"] = 12
        n["sx"], n["sy"] = 1.06, 0.9
        n["face"], n["look"] = "frown", (-1, 0)
        n["hands"] = [(580, FL - GR - 10), None]
        if t >= T_LOOKUP:
            n["face"], n["look"] = "gasp", (-0.6, -1)
            n["rot"] = 4
        return n
    if t < T_UP1:
        p = seg(t, T_UP0, T_UP1)
        n["x"], n["y"] = arc(eio(p), (690, FL - NR), (x0, y0), 140)
        n["face"], n["look"] = "gasp", (-1, -0.6)
        return n
    n["layer"] = "counter"
    n["x"], n["y"] = x0, y0
    n["sx"], n["sy"] = squash(t, T_UP1, 0.3, 0.2)
    n["face"], n["look"] = "frown", (-1, 0)
    if t >= T_BURP:
        mx = mouse_state(t)["x"]
        n["face"], n["look"] = "jaw", (cl((mx - n["x"]) / 250, -1, 1), 0.4)
    if t >= T_DUET + 0.12:
        k = t - T_DUET - 0.12
        if k < 0.5:
            n["sx"] = 1 + 0.06 * math.sin(k * 44) * (1 - k / 0.5)
            n["sy"] = 1 - 0.06 * math.sin(k * 44) * (1 - k / 0.5)
    if t >= T_SAG0:
        p = eout(seg(t, T_SAG0 + 0.05, T_SAG1))
        n["face"], n["look"] = "sad", (0.2, 0.8)
        n["sy"] = 1 - 0.14 * p
        n["sx"] = 1 + 0.08 * p
        n["y"] = y0 + NR * 0.14 * p
    return n


def mouse_state(t):
    """mouse: x, y (bottom), layer in {'hole','floor','counter','cav','none'}."""
    m = dict(x=HOLE[0], y=HOLE[1] - 4, s=1.15, belly=1.0, face="happy", rot=0.0, look=(0, 0), paw=None, bib=False,
             back=False, sx=1.0, sy=1.0, op=1.0, layer="none")
    if T_PEEK0 <= t < T_PEEK1:
        p = seg(t, T_PEEK0, T_PEEK1)
        a = eout(seg(t, T_PEEK0, T_PEEK0 + 0.2)) * (1 - eio(seg(t, T_PEEK1 - 0.2, T_PEEK1)))
        m["layer"] = "hole"
        m["op"] = a
        m["face"] = "sniff" if p < 0.6 else "happy"
        m["look"] = (0, -1)
        m["y"] = HOLE[1] - 4 + 14 * (1 - a)
        return m
    if 11.45 <= t < 12.45:
        a = eout(seg(t, 11.45, 11.65)) * (1 - eio(seg(t, 12.25, 12.45)))
        m["layer"] = "hole"
        m["op"] = a
        m["bib"] = True
        m["paw"] = "rub"
        m["look"] = (0.5, -1)
        return m
    if T_MEM0 <= t < T_MIN1:
        m["bib"] = True
        m["layer"] = "floor"
        RX = 905.0
        if t < T_MEM1:
            p = eout(seg(t, T_MEM0, T_MEM1))
            m["x"], m["y"] = HOLE[0], HOLE[1] - 4
            m["s"] = lerp(0.8, 1.15, p)
            m["look"] = (1, -0.5)
        elif t < T_MUP0:
            p = seg(t, T_MEM1, T_MUP0)
            m["x"] = lerp(HOLE[0], RX, eio(p))
            m["y"] = FL - 4 - 12 * abs(math.sin(p * math.pi * 4))
            m["look"] = (1, 0)
        elif t < T_MRUN1:
            p = seg(t, T_MUP0, T_MRUN1)
            m["x"] = RX + 8
            m["y"] = lerp(FL - 4, CT + 30, eio(p))
            m["rot"] = -90
            m["look"] = (1, 0)
            if p > 0.92:
                m["layer"] = "counter"
        elif t < T_MBTN + 0.12:
            m["layer"] = "counter"
            p = seg(t, T_MRUN1, T_MBTN)
            m["x"], m["y"] = arc(p, (RX, CT), (BTN_DOOR[0] + 30, BTN_DOOR[1] + 34), 50)
            m["sx"], m["sy"] = squash(t, T_MBTN, 0.12, -0.2)
            m["look"] = (-1, 0)
        elif t < T_MIN0:
            m["layer"] = "counter"
            m["x"], m["y"] = 770, CT
            m["look"] = (-1, -0.5)
        else:
            p = seg(t, T_MIN0, T_MIN1)
            m["x"], m["y"] = arc(eio(p), (770, CT), (603, FOODY - 2), 90)
            m["layer"] = "cav" if p > 0.6 else "counter"
        return m
    if T_MIN1 <= t < T_MOUT0:
        m["bib"] = True
        m["layer"] = "cav"
        m["x"], m["y"] = 603, FOODY - 2
        b = 1.0
        for k, tc in enumerate(T_CHOMPS):
            if t >= tc:
                b = 1 + 0.12 * (k + 1)
        if t >= T_SLURP0:
            b = 1.36 + 0.44 * eio(seg(t, T_SLURP0, T_SLURP1))
        m["belly"] = b
        m["look"] = (-1, 0)
        for tc in T_CHOMPS:
            if tc - 0.08 <= t < tc + 0.12:
                m["face"] = "chew"
                m["rot"] = -12
                m["x"] = 595
        if T_SLURP0 <= t < T_SLURP1:
            m["face"] = "slurp"
            m["y"] = FOODY - 2 - 34
            m["x"] = 586
            m["rot"] = -20
        if t >= T_SLURP1 + 0.05:
            m["face"] = "content"
            m["paw"] = "pat"
        if t >= T_BURP:
            m["face"] = "content"
            m["paw"] = None
            k = t - T_BURP
            if k < 0.3:
                m["sy"] = 1 + 0.12 * math.sin(math.pi * k / 0.3)
        if T_WIPE0 <= t < T_WIPE1:
            m["paw"] = "wipe"
        if t >= T_WIPE1:
            m["bib"] = False
            m["face"] = "happy"
            m["look"] = (1, 0)
        return m
    if T_MOUT0 <= t < T_POP:
        m["belly"] = 1.8
        if t < T_MOUT1:
            p = seg(t, T_MOUT0, T_MOUT1)
            m["x"], m["y"] = arc(eio(p), (603, FOODY - 2), (720, CT), 70)
            m["layer"] = "counter"
            m["look"] = (1, 0)
        elif t < T_MDOWN:
            p = seg(t, T_MOUT1, T_MDOWN)
            m["x"], m["y"] = arc(p, (720, CT), (780, FL - 4), 60)
            m["y"] = lerp(CT, FL - 4, ein(p)) - 60 * 4 * p * (1 - p)
            m["layer"] = "counter" if p < 0.1 else "floor"
            m["face"] = "content"
            m["sx"], m["sy"] = (0.95, 1.08)
        elif t < T_WAD1:
            p = seg(t, T_MDOWN, T_WAD1)
            m["layer"] = "floor"
            m["x"] = lerp(780, HOLE[0], p)
            m["y"] = FL - 4
            m["sx"], m["sy"] = squash(t, T_MDOWN, 0.15, 0.3)
            m["rot"] = 10 * math.sin(p * math.pi * 5)
            m["face"], m["look"] = "content", (-1, 0)
        else:
            m["layer"] = "floor"
            m["x"], m["y"] = HOLE[0], FL - 4
            m["back"] = True
            k = t - T_WAD1
            m["sx"] = 1 + 0.08 * math.sin(k * 34)
            m["sy"] = 1 - 0.06 * math.sin(k * 34)
            m["rot"] = 6 * math.sin(k * 26)
        return m
    if T_FPEEK0 <= t:
        p = eout(seg(t, T_FPEEK0, T_FPEEK0 + 0.3))
        m["layer"] = "floor"
        m["s"] = 1.3
        m["belly"] = 1.25
        m["x"], m["y"] = HOLE[0] + 70 * p, FL - 4
        m["sx"], m["sy"] = squash(t, T_FPEEK0 + 0.3, 0.2, 0.15)
        m["face"] = "wink" if t >= T_WINK else "happy"
        m["look"] = (-0.6, -1)
        m["paw"] = "pat" if t >= T_FPEEK0 + 0.3 else None
        if T_FBURP <= t < T_FBURP + 0.25:
            m["sy"] = 1 + 0.1 * math.sin(math.pi * (t - T_FBURP) / 0.25)
        return m
    return m


# ---------------------------------------------------------------- drawing
def draw_grumpo(ctx, g, t):
    if not g["vis"]:
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    o = []
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    if g["bump"]:
        a = math.radians(rot - 12)
        bx, by = x + math.sin(a) * GR * 0.96 * g["sx"], y - math.cos(a) * GR * 0.96 * g["sy"]
        o.append(f'<g transform="translate({bx:.1f} {by:.1f}) rotate({rot-12:.1f})"><path d="M-36 14 Q -34 -34 0 -34 Q 34 -34 36 14Z" fill="{mix_hex("#a678e8", "#ff7a5a", g["red"])}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<ellipse cx="-10" cy="-18" rx="10" ry="6" fill="#ffffff" opacity="0.55"/>'
                 f'<path d="M-26 2 l52 -14 M-22 -12 l46 10" stroke="#f6d6a8" stroke-width="12" stroke-linecap="round"/>'
                 f'<path d="M-26 2 l52 -14 M-22 -12 l46 10" stroke="{OL}" stroke-width="2" stroke-linecap="round" opacity="0.4"/></g>')
    if g["stars"]:
        o.append(stars_ring(x, y - 130, t, 80))
    o.append(arms_to(x, y, GR, g["hands"], INK, GFILL, 12, 16))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if not n["vis"]:
        return ""
    x, y, rot = n["x"], n["y"], n["rot"]
    o = []
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["stars"]:
        o.append(stars_ring(x, y - NR * n["sy"] - 20, t, 70))
    o.append(arms_to(x, y, NR, n["hands"], NS, NB, 9, 13))
    return "".join(o)


def draw_las(t, layer):
    s = las_state(t)
    if s["layer"] != layer:
        return ""
    steam_op = 0.0
    if T_DING <= t < T_CHOMPS[-1]:
        steam_op = 1.0
    elif T_START3 <= t < T_DING:
        steam_op = seg(t, T_START3 + 1.0, T_DING)
    return lasagna(s["x"], s["y"], s["food"], s["frost"], s["rot"], s["turn"], 1.0, t, steam_op)


def draw_bowl(t, layer):
    s = bowl_state(t)
    if s["layer"] != layer:
        return ""
    o = bowl(s["x"], s["y"], s["soup"], s["frost"], s["rot"], 1.0, s["turn"])
    if T_DING <= t < T_SLURP1:
        o += steam_wisps(s["x"], s["y"] - 70, t + 0.3, 1.0 - seg(t, T_SLURP0, T_SLURP1), 2, 0.8)
    return o


def draw_mouse(ctx, t, layer):
    m = mouse_state(t)
    if m["layer"] != layer:
        return ""
    paw_phase[0] = t
    svg = mouse(m["x"], m["y"], m["s"], m["belly"], m["face"], m["rot"], m["look"], m["paw"], m["bib"], m["back"], m["sx"], m["sy"], m["op"])
    if layer == "hole":
        cid = ctx.uid("hc")
        hx, hy = HOLE
        ctx.defs.append(f'<clipPath id="{cid}"><path d="{hole_path(46, 70)}"/></clipPath>')
        svg = f'<g clip-path="url(#{cid})">{svg}<path d="{hole_path(46, 70)}" fill="#151020" opacity="0.25"/></g>'
    if layer == "floor" and T_WAD1 <= t < T_POP:
        hx, hy = HOLE
        k = t - T_WAD1
        for sd in (-1, 1):
            svg += f'<path d="M{hx + sd*70:.1f} {hy-60:.1f} l{sd*16} -8 M{hx + sd*72:.1f} {hy-36:.1f} l{sd*18} 0" stroke="{OL}" stroke-width="5" stroke-linecap="round" opacity="{0.6 + 0.4*math.sin(k*30):.2f}"/>'
    return svg


def fight_cloud(t):
    if not (T_LUNGE1 <= t < T_CLEND + 0.3):
        return ""
    # position along path
    x, y = CL_PTS[0][1], CL_PTS[0][2]
    for a, b in zip(CL_PTS[:-1], CL_PTS[1:]):
        if a[0] <= t < b[0]:
            p = eio(seg(t, a[0], b[0]))
            x, y = lerp(a[1], b[1], p), lerp(a[2], b[2], p)
            if b[2] > a[2]:  # falling
                p2 = seg(t, a[0], b[0])
                y = lerp(a[2], b[2], ein(p2))
            break
    else:
        x, y = CL_PTS[-1][1], CL_PTS[-1][2]
    op = 1.0 - seg(t, T_CLEND, T_CLEND + 0.3)
    sc = eback(seg(t, T_LUNGE1, T_LUNGE1 + 0.15), 2.0) * (1 + 0.3 * seg(t, T_CLEND, T_CLEND + 0.3))
    o = [f'<g opacity="{op:.2f}" transform="translate({x:.1f} {y:.1f}) scale({sc:.3f})">']
    rnd = random.Random(int(t * 12))
    ang = t * 520
    # flailing limbs behind
    for k in range(4):
        a = math.radians(ang * (1 if k % 2 else -1) * 0.7 + k * 90 + rnd.uniform(-20, 20))
        L = 170 + rnd.uniform(0, 40)
        col, fill = (INK, GFILL) if k % 2 == 0 else (NS, NB)
        ex, ey = L * math.cos(a), L * math.sin(a) * 0.8
        o.append(arm(0.5 * ex, 0.5 * ey, ex, ey, col, 12 if k % 2 == 0 else 9, 0))
        o.append(hand(ex, ey, fill, 20 if k % 2 == 0 else 16))
    # puffs
    for k in range(11):
        a = math.radians(ang * 0.6 + k * 33)
        rr = 70 + 40 * math.sin(k * 1.7 + t * 9)
        r = 62 + 18 * math.sin(k * 2.3 + t * 13)
        cx, cy = rr * math.cos(a) * 1.25, rr * math.sin(a) * 0.85
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#f3eff7" stroke="{OL}" stroke-width="6"/>')
    for k in range(11):
        a = math.radians(ang * 0.6 + k * 33)
        rr = 70 + 40 * math.sin(k * 1.7 + t * 9)
        r = 62 + 18 * math.sin(k * 2.3 + t * 13)
        cx, cy = rr * math.cos(a) * 1.25, rr * math.sin(a) * 0.85
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r-4:.1f}" fill="#f3eff7"/>')
    o.append('<ellipse cx="-30" cy="-30" rx="80" ry="40" fill="#ffffff" opacity="0.7"/>')
    # glimpses: grumpo angry eye+brow, nibbo eyes, stars, swirls
    pick = int(t * 9) % 4
    gx, gy = rnd.uniform(-90, 30), rnd.uniform(-50, 30)
    if pick in (0, 2):
        o.append(f'<g transform="translate({gx:.1f} {gy:.1f})"><circle r="44" fill="{GFILL}" stroke="{OL}" stroke-width="6"/>'
                 f'<ellipse cx="0" cy="6" rx="16" ry="18" fill="#fff" stroke="{OL}" stroke-width="3"/><circle cx="4" cy="10" r="8" fill="{INK}"/>'
                 f'<path d="M-26 -20 L 20 -4" stroke="{INK}" stroke-width="14" stroke-linecap="round"/></g>')
    nx, ny = rnd.uniform(-20, 90), rnd.uniform(-40, 40)
    if pick in (1, 2, 3):
        o.append(f'<g transform="translate({nx:.1f} {ny:.1f})"><circle r="38" fill="{NB}" stroke="{NS}" stroke-width="5"/>'
                 f'<path d="M-18 -8 l10 6 l-10 6 M18 -8 l-10 6 l10 6" fill="none" stroke="#2a1a10" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<ellipse cx="0" cy="16" rx="7" ry="8" fill="#7a2a1a"/></g>')
    o.append(star_twinkle(rnd.uniform(-120, 120), rnd.uniform(-90, -20), 0.5))
    o.append(f'<g transform="translate({rnd.uniform(-100,100):.1f} {rnd.uniform(-60,60):.1f}) rotate({t*700:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a8 8 0 1 1 -16 0 a13 13 0 1 1 26 0" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/></g>')
    o.append('</g>')
    # dust behind
    o.append(dust(x, y + 120, (t * 2.5) % 1, 0.9))
    return "".join(o)


def think_bubble(t):
    if not (T_BUB0 <= t < T_BUB1):
        return ""
    p = seg(t, T_BUB0, T_BUB1)
    sc = eback(min(1, p * 5), 2.0) * (1 - eio(seg(p, 0.85, 1)))
    if sc <= 0.01:
        return ""
    bx, by = 520, 1310
    o = []
    for k, (cx, cy, r) in enumerate([(392, 1264, 10), (420, 1290, 16)]):
        if p * 5 > k * 0.4:
            o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<g transform="translate({bx} {by}) scale({sc:.3f})">'
             f'<ellipse rx="118" ry="88" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    o.append(lasagna(0, 54, 1.0, 0.0, 0, 0, 0.72))
    o.append(bowl(0, 20, 1.0, 0.0, 0, 0.62))
    o.append(f'<path d="M64 -34 l10 12 l22 -28" fill="none" stroke="#3fae4a" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (600, 1350, 1.3)), (0.6, (590, 1352, 1.44)), (1.5, (590, 1352, 1.46)), (1.85, (620, 1320, 1.34)),
      (2.6, (640, 1345, 1.36)), (3.35, (640, 1360, 1.32)), (4.35, (640, 1360, 1.32)), (4.6, (560, 1400, 1.3)),
      (5.1, (500, 1440, 1.3)), (5.5, (520, 1420, 1.3)), (6.2, (560, 1400, 1.3)), (6.6, (520, 1420, 1.3)),
      (7.3, (600, 1352, 1.38)), (8.4, (600, 1350, 1.4)), (9.4, (570, 1340, 1.46)), (10.8, (580, 1340, 1.46)),
      (11.3, (610, 1360, 1.36)), (12.7, (610, 1360, 1.4)), (13.15, (600, 1440, 1.22)), (14.4, (570, 1335, 1.56)),
      (15.9, (570, 1335, 1.6)), (16.3, (600, 1430, 1.26)), (16.9, (590, 1370, 1.3)), (18.2, (590, 1360, 1.3)),
      (18.9, (620, 1440, 1.3)), (19.4, (610, 1400, 1.3)), (20.3, (600, 1380, 1.3)), (20.8, (630, 1440, 1.42)), (21.8, (640, 1450, 1.46))]
SHAKES = [(T_JAM, 8, 0.2), (T_LAND, 18, 0.35), (T_BONK, 8, 0.2), (T_NFLAT, 6, 0.2), (T_SHUT1, 6, 0.15),
          (T_WHACK, 14, 0.3), (T_BINLAND, 10, 0.25), (T_LASHIT, 6, 0.2), (T_NSHUT1, 5, 0.15), (T_STOMP, 6, 0.2),
          (T_CLICK, 4, 0.12), (T_LUNGE1, 12, 0.3), (13.55, 10, 0.25), (T_POP, 5, 0.15)]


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
    if T_LUNGE1 <= t < T_CLEND:
        amp = max(amp, 3)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    L = [room()]
    jy = mw_jolt(t)
    # cavity contents
    cav = draw_las(t, "cav") + draw_bowl(t, "cav") + draw_mouse(ctx, t, "cav")
    if door_angle(t) < 3:
        cavity = ""
        seen = cav
    else:
        cavity, seen = cav, ""
    L.append(mw_body(t, jy, cavity))
    L.append(mw_door(t, jy, seen))
    # bowl on top of the microwave
    bs = bowl_state(t)
    if bs.get("mw"):
        L.append(f'<g transform="translate(0 {jy:.1f})">' + draw_bowl(t, "front") + '</g>')
    # mouse on counter
    L.append(draw_mouse(ctx, t, "counter"))
    g, n = g_state(t), n_state(t)
    # counter-level characters (behind the counter front edge)
    if g["layer"] == "counter":
        L.append(shadow(g["x"], CT + 2, 130, 1.0 if abs(g["y"] - GHOME[1]) < 40 else 0.5))
    if n["layer"] == "counter" and n["vis"]:
        L.append(shadow(n["x"], CT + 2, 110 * n["sx"], 1.0))
    if g["layer"] == "counter":
        L.append(draw_grumpo(ctx, g, t))
    if n["layer"] == "counter":
        L.append(draw_nibbo(ctx, n, t))
    # held food in front
    if not bs.get("mw"):
        L.append(draw_bowl(t, "front"))
    L.append(draw_las(t, "front"))
    L.append(counter_front())
    L.append(draw_mouse(ctx, t, "hole"))
    L.append(draw_mouse(ctx, t, "floor"))
    L.append(bin_back(t))
    if g["layer"] == "bin":
        L.append(draw_grumpo(ctx, g, t))
    L.append(bin_front(t))
    L.append(draw_las(t, "binfront"))
    if g["layer"] == "bin":
        hh = g["hands"]
        if any(h is not None for h in hh):
            L.append("".join(hand(h[0], h[1], GFILL, 16) for h in hh if h is not None))
    # front-layer characters (climbing / on the floor)
    if g["layer"] == "front":
        if t >= T_REVEAL:
            L.append(shadow(g["x"], FL + 4, 140, 1.0 if t < T_UP0 else 0.4))
        L.append(draw_grumpo(ctx, g, t))
        if T_CLIMB0 <= t < T_CLIMB2:
            L.append(draw_las(t, "front"))
    if n["layer"] == "front":
        if t >= T_REVEAL:
            L.append(shadow(n["x"], FL + 4, 120, 1.0 if t < T_UP0 else 0.4))
        L.append(draw_nibbo(ctx, n, t))
    L.append(fight_cloud(t))

    FX = []
    # arrival speed lines
    FX.append(speed_lines(g["x"] - 150, GHOME[1], 0, 1 - seg(t, 0.25, T_IN)) if t < T_IN else "")
    FX.append(speed_lines(n["x"] + 140, NHOME[1], 180, 1 - seg(t, 0.25, T_IN)) if t < T_IN else "")
    # 1-thing glint
    FX.append(glint(570, 1250, seg(t, 0.15, 0.6), 1.1))
    # jam
    FX.append(impact(508, 1420, seg(t, T_JAM, T_JAM + 0.3)))
    if T_JAM <= t < T_HOP:
        rnd = random.Random(int(t * 20))
        for k in range(3):
            FX.append(f'<circle cx="{508 + rnd.uniform(-14,14):.1f}" cy="{1410 + rnd.uniform(-30,10):.1f}" r="{rnd.uniform(4,8):.1f}" fill="#fff36a" stroke="#ff9a20" stroke-width="2"/>')
    # landing slam: impact under grumpo + counter shock lines
    FX.append(impact(330, CT - 10, seg(t, T_LAND, T_LAND + 0.3)))
    FX.append(dust(330, CT - 10, seg(t, T_LAND, T_LAND + 0.45), 0.8))
    FX.append(impact(860, 1066, seg(t, T_BONK, T_BONK + 0.25)))
    FX.append(dust(860, CT - 6, seg(t, T_NFLAT, T_NFLAT + 0.4), 0.8))
    FX.append(impact(HX + 30, 1300, seg(t, T_SHUT1, T_SHUT1 + 0.2), "#ffffff"))
    # whack
    FX.append(impact(370, 1330, seg(t, T_WHACK, T_WHACK + 0.3)))
    FX.append(speed_lines(GHOME[0] - 20, GHOME[1] - 40, 200, 1 - seg(t, T_WHACK, T_WHACK + 0.4)) if t >= T_WHACK else "")
    # off-screen crash: dust puffs at the left edge + stars
    FX.append(impact(BIN[0], BIN[1] - 10, seg(t, T_BINLAND, T_BINLAND + 0.3)))
    FX.append(impact(BIN[0], BIN_G - GR - 10, seg(t, T_LASHIT, T_LASHIT + 0.25), "#ffffff"))
    # glint on DOOR button
    FX.append(glint(BTN_DOOR[0] + 30, BTN_DOOR[1] - 16, seg(t, T_GLINT, T_GLINT + 0.45), 0.8))
    # smell to the hole (rounds 1)
    FX.append(smell(800, 1440, HOLE[0] + 40, HOLE[1] - 80, t, seg(t, T_START1 + 0.1, T_START1 + 0.5) * (1 - seg(t, T_PEEK1 - 0.2, T_PEEK1))))
    FX.append(smell(800, 1440, HOLE[0] + 40, HOLE[1] - 80, t + 0.4, seg(t, 11.2, 11.5) * (1 - seg(t, T_DING + 0.3, T_DING + 0.6))))
    # nibbo slams door
    FX.append(impact(HX + 30, 1300, seg(t, T_NSHUT1, T_NSHUT1 + 0.2), "#ffffff"))
    # stomp
    FX.append(dust(GHOME[0], CT - 10, seg(t, T_STOMP, T_STOMP + 0.4), 0.6))
    # growls
    FX.append(rumble(GHOME[0] + GR - 10, GHOME[1] + 40, seg(t, T_GROWL1, T_GROWL1 + 0.7), 1.0, 1))
    FX.append(rumble(NHOME[0] - NR + 10, NHOME[1] + 30, seg(t, T_GROWL2, T_GROWL2 + 0.7), 0.85, -1))
    FX.append(symbol(GHOME[0] + 20, GHOME[1] - GR - 60, "!", seg(t, T_IDEA, T_IDEA + 0.5), "#ffb020"))
    FX.append(think_bubble(t))
    FX.append(impact(HX + 40, 1340, seg(t, T_GSH1, T_GSH1 + 0.2), "#ffffff"))
    FX.append(impact(520, 1300, seg(t, T_CLICK, T_CLICK + 0.2), "#ffffff"))
    # ding
    if T_DING <= t < T_DING + 0.5:
        p = seg(t, T_DING, T_DING + 0.5)
        FX.append(f'<g opacity="{1-p:.2f}"><circle cx="725" cy="1262" r="{40 + 110*p:.1f}" fill="none" stroke="#ffffff" stroke-width="8"/>'
                  f'<circle cx="725" cy="1262" r="{20 + 70*p:.1f}" fill="none" stroke="#ffd23c" stroke-width="6"/></g>')
    FX.append(symbol(GHOME[0] + 40, GHOME[1] - GR - 50, "!", seg(t, T_DING, T_DING + 0.4)))
    FX.append(symbol(NHOME[0] - 40, NHOME[1] - NR - 50, "!", seg(t, T_DING, T_DING + 0.4)))
    FX.append(impact(560, 1380, seg(t, T_LUNGE1, T_LUNGE1 + 0.3)))
    # mouse button hit
    FX.append(impact(BTN_DOOR[0] + 20, BTN_DOOR[1], seg(t, T_MBTN, T_MBTN + 0.25), "#ffffff"))
    # chomp crumbs
    for tc in T_CHOMPS:
        p = seg(t, tc, tc + 0.35)
        if 0 < p < 1:
            for k in range(4):
                a = math.radians(200 + k * 35)
                FX.append(f'<circle cx="{575 + 50*p*math.cos(a):.1f}" cy="{1410 + 50*p*math.sin(a) + 60*p*p:.1f}" r="5" fill="#f2b84b" stroke="{OL}" stroke-width="2" opacity="{1-p:.2f}"/>')
    # burp
    if T_BURP <= t < T_BURP + 0.6:
        p = seg(t, T_BURP, T_BURP + 0.6)
        FX.append(bubble(603 - 10 - 40 * p, 1360 - 50 * p, 14 + 30 * p, 1 - p))
        for k in range(3):
            FX.append(f'<path d="M{560 - 30*p - k*14:.1f} {1350 - k*18:.1f} q-12 6 -24 0" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    FX.append(symbol(GHOME[0] + 40, GHOME[1] - GR - 50, "!", seg(t, T_BURP + 0.05, T_BURP + 0.6)))
    FX.append(symbol(NHOME[0] - 30, NHOME[1] - NR - 50, "!", seg(t, T_BURP + 0.1, T_BURP + 0.65)))
    # pop into the hole
    FX.append(impact(HOLE[0], HOLE[1] - 40, seg(t, T_POP, T_POP + 0.3), "#ffffff"))
    FX.append(dust(HOLE[0], HOLE[1] - 10, seg(t, T_POP, T_POP + 0.45), 0.5))
    # duet growl
    FX.append(rumble(GHOME[0] + GR, GHOME[1] + 40, seg(t, T_DUET, T_DUET + 0.7), 1.0, 1))
    FX.append(rumble(NHOME[0] - NR + 10, NHOME[1] + 30, seg(t, T_DUET + 0.12, T_DUET + 0.82), 0.85, -1))
    # final wink sparkle + tiny burp bubble
    FX.append(glint(HOLE[0] + 110, FL - 150, seg(t, T_WINK, T_WINK + 0.45), 0.7))
    if T_FBURP - 0.35 <= t < T_FBURP:
        p = seg(t, T_FBURP - 0.35, T_FBURP)
        FX.append(bubble(HOLE[0] + 60, FL - 80 - 50 * p, 8 + 16 * p))
    FX.append(impact(HOLE[0] + 60, FL - 130, seg(t, T_FBURP, T_FBURP + 0.2), "#ffffff"))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "1 microwave, 2 lunches", "WHO EATS FIRST?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "zoom", 0.8, 1.0); sfx(0.03, "zoom", 0.7, 1.25)
    sfx(0.05, "skate_glide", 0.6, 1.2); sfx(0.08, "skate_glide", 0.5, 1.5)
    sfx(0.2, "shine", 0.5, 1.2)
    sfx(T_JAM, "clank", 1.0, 1.0); sfx(T_JAM + 0.01, "pan_bong", 0.6, 1.4)
    sfx(T_JAM + 0.1, "strain", 0.7, 0.9); sfx(T_JAM + 0.15, "strain", 0.6, 1.4)
    sfx(T_JAM + 0.3, "squeak_slide", 0.5, 0.9); sfx(T_JAM + 0.6, "squeak_slide", 0.5, 1.1)
    sfx(T_HOP - 0.12, "blip", 0.4, 0.8)
    sfx(T_HOP, "hop", 0.8, 0.85); sfx(T_HOP + 0.05, "whoosh", 0.5, 0.8)
    sfx(T_LAND, "thud", 1.2, 0.7); sfx(T_LAND, "clatter", 0.7, 1.0); sfx(T_LAND + 0.01, "clank", 0.6, 0.8)
    sfx(T_LAND + 0.03, "boing", 0.7, 1.2); sfx(T_LAND + 0.06, "gasp", 0.6, 1.6)
    sfx(T_BONK, "bonk", 1.0, 1.1); sfx(T_BONK + 0.02, "door_slam", 0.4, 1.4)
    sfx(T_BONK + 0.1, "tweet", 0.5, 1.4)
    sfx(T_NFLAT, "splat", 0.9, 1.1); sfx(T_NFLAT + 0.02, "squish", 0.6, 1.2)
    sfx(2.7, "cup_plunk", 0.7, 1.2); sfx(2.72, "clank", 0.4, 1.6)
    sfx(T_SHUT1, "door_slam", 0.9, 1.3); sfx(T_SHUT1 + 0.02, "click", 0.6, 1.0)
    sfx(T_GH0, "hop", 0.7, 0.9); sfx(T_GH1, "squeak", 1.0, 0.9); sfx(T_GH1 + 0.02, "squish", 0.6, 0.9)
    for tt in T_TAPS:
        sfx(tt, "beep", 0.8, 1.0)
    sfx(T_START1, "beep", 0.9, 1.3); sfx(T_START1 + 0.05, "micro_hum", 0.8, 1.0); sfx(T_START1 + 1.0, "micro_hum", 0.7, 1.0)
    sfx(T_GB0, "hop", 0.6, 0.95); sfx(T_GB1, "plop", 0.7, 0.8)
    sfx(T_GB1 + 0.1, "squeak", 0.4, 1.1)
    sfx(T_NPOP, "boing", 0.9, 1.4); sfx(T_NPOP + 0.02, "pop", 0.6, 1.2)
    sfx(T_GB1 + 0.25, "cool", 0.5, 0.9)
    sfx(T_PEEK0 + 0.1, "squeak", 0.5, 2.2); sfx(T_PEEK0 + 0.3, "inhale", 0.4, 2.0); sfx(T_PEEK0 + 0.55, "inhale", 0.35, 2.2)
    sfx(T_NSHAKE, "shaker", 0.4, 1.4)
    sfx(T_GLINT, "tink", 0.6, 1.4)
    sfx(T_REL, "click", 0.8, 0.9); sfx(T_REL + 0.03, "pop", 0.5, 1.2)
    sfx(T_DOPEN0, "whoosh", 0.8, 1.2)
    sfx(T_WHACK, "slap", 1.1, 0.9); sfx(T_WHACK, "bonk", 0.9, 0.8); sfx(T_WHACK + 0.05, "yelp", 0.8, 0.8)
    sfx(T_WHACK + 0.08, "whoosh", 0.7, 0.8)
    sfx(T_WHACK + 0.1, "laugh", 0.6, 1.5)
    sfx(T_BINLAND, "thud", 1.0, 0.75); sfx(T_BINLAND + 0.01, "can", 0.9, 0.8); sfx(T_BINLAND + 0.03, "metal_crash", 0.6, 1.1); sfx(T_BINLAND + 0.1, "clatter", 0.5, 0.9)
    sfx(T_NREACH0, "stretch", 0.4, 1.4); sfx(T_NREACH1, "cup_plunk", 0.5, 1.3)
    sfx(T_NH0, "hop", 0.6, 1.3); sfx(T_NH1, "plop", 0.6, 1.3)
    sfx(T_YANK0, "suck", 0.5, 1.4); sfx(T_YANK1, "whoosh", 0.8, 1.1)
    sfx(T_LASHIT, "bonk", 1.0, 0.8); sfx(T_LASHIT + 0.05, "yelp", 0.9, 0.75)
    sfx(T_BOWLIN1, "cup_plunk", 0.6, 1.2)
    sfx(T_NSHUT1, "door_slam", 0.9, 1.35); sfx(T_NSHUT1 + 0.02, "click", 0.6, 1.1)
    sfx(T_NHB0, "hop", 0.6, 1.3); sfx(T_NHB1, "plop", 0.6, 1.3)
    sfx(T_START2, "beep", 0.9, 1.3); sfx(T_START2 + 0.05, "micro_hum", 0.8, 1.05)
    sfx(T_START2 + 1.05, "micro_hum", 0.7, 1.05)
    sfx(T_START2 + 0.25, "innocent_whistle", 0.5, 1.3)
    sfx(T_CLIMB0, "strain", 0.7, 0.85); sfx(T_CLIMB0 + 0.1, "clank", 0.4, 1.0)
    sfx(T_CLIMB1 + 0.15, "door_slam", 0.5, 1.6)
    sfx(T_CLIMB1, "hop", 0.6, 0.85); sfx(T_CLIMB2, "thud", 0.8, 0.85)
    sfx(T_STOMP, "thud", 0.9, 0.7); sfx(T_STOMP + 0.05, "grumble", 0.6, 1.0)
    sfx(T_GROWL1, "tummy", 1.0, 0.75)
    sfx(T_GROWL2, "tummy", 0.9, 1.35)
    sfx(T_SIGH, "deflate", 0.6, 0.9); sfx(T_SIGH + 0.05, "deflate", 0.5, 1.35)
    sfx(T_IDEA, "ding", 0.6, 1.3); sfx(T_BUB0, "pop", 0.5, 1.4)
    sfx(T_NOD0, "hop", 0.4, 1.6); sfx(T_NOD0 + 0.15, "hop", 0.4, 1.7)
    sfx(T_NDOOR, "click", 0.7, 1.0); sfx(T_D3O0, "creak", 0.4, 1.6)
    sfx(T_LIFT0, "cup_plunk", 0.4, 1.4); sfx(T_LIN1, "slide_down", 0.5, 1.3); sfx(T_BSET1, "cup_plunk", 0.7, 1.1)
    sfx(T_GSH1, "door_slam", 0.7, 1.4); sfx(T_GSH1 + 0.08, "boing", 0.6, 1.5)
    sfx(T_PUSH0, "strain", 0.7, 1.0); sfx(T_PUSH0 + 0.05, "strain", 0.6, 1.5); sfx(T_PUSH0 + 0.1, "creak", 0.5, 1.3)
    sfx(T_CLICK, "lock_click", 0.9, 1.0)
    sfx(T_START3 - 0.12, "beep", 0.9, 1.3); sfx(T_START3, "micro_hum", 0.9, 1.0)
    sfx(T_START3 + 0.95, "micro_hum", 0.8, 1.0)
    sfx(11.3, "slurp", 0.4, 1.4)
    sfx(11.6, "squeak", 0.45, 2.3); sfx(11.75, "squeak", 0.35, 2.5)
    sfx(12.1, "suspense", 0.5, 1.2)
    sfx(T_DING, "ding", 1.1, 1.0); sfx(T_DING + 0.02, "oven_bell", 0.5, 1.2)
    sfx(T_LUNGE0, "zoom", 0.8, 1.1)
    sfx(T_LUNGE1, "bonk", 1.0, 0.9); sfx(T_LUNGE1 + 0.02, "slap", 0.8, 1.0)
    for k in range(6):
        sfx(T_LUNGE1 + 0.05 + k * 0.53, "scuffle", 0.85, 1.0 + 0.05 * (k % 3))
    sfx(13.55, "thud", 1.0, 0.8); sfx(14.3, "can", 0.8, 0.9); sfx(14.32, "clank", 0.5, 0.8)
    sfx(T_MEM0 + 0.05, "squeak", 0.5, 2.4)
    for k in range(6):
        sfx(T_MEM1 + 0.05 + k * 0.07, "tiptoe", 0.5, 1.6)
    sfx(T_MBTN, "click", 0.9, 1.0); sfx(T_MBTN + 0.02, "squeak", 0.5, 2.2)
    sfx(T_D4O0, "whoosh", 0.5, 1.4)
    sfx(T_MIN0, "hop", 0.4, 2.0); sfx(T_MIN1, "tink", 0.5, 1.8)
    for tc in T_CHOMPS:
        sfx(tc, "chomp", 0.9, 1.4); sfx(tc + 0.04, "munch", 0.5, 1.6)
    sfx(T_SLURP0, "slurp", 1.0, 1.3); sfx(T_SLURP0 + 0.25, "slurp", 0.9, 1.5)
    sfx(T_SLURP1 + 0.1, "balloon", 0.4, 1.6)
    sfx(T_CLEND, "poof", 0.8, 1.0)
    sfx(T_LOOKUP, "blip", 0.4, 1.0)
    sfx(T_UP0, "hop", 0.6, 0.9); sfx(T_UP0 + 0.05, "hop", 0.6, 1.3)
    sfx(T_UP1, "thud", 0.7, 0.9); sfx(T_UP1 + 0.03, "plop", 0.5, 1.3)
    sfx(T_BURP, "burp", 0.9, 1.8)
    sfx(T_BURP + 0.08, "gasp", 0.7, 0.85); sfx(T_BURP + 0.12, "gasp", 0.6, 1.5)
    sfx(T_WIPE0, "rustle", 0.4, 1.5)
    sfx(T_MOUT0, "hop", 0.4, 2.0); sfx(T_MOUT1, "plop", 0.5, 1.8)
    for k in range(5):
        sfx(T_MOUT1 + 0.06 + k * 0.12, "squish", 0.3, 1.8 + 0.1 * (k % 2))
    sfx(T_WAD1, "strain", 0.5, 2.0); sfx(T_WAD1 + 0.15, "squeak_slide", 0.5, 1.8)
    sfx(T_POP, "cork_pop", 1.0, 1.0); sfx(T_POP + 0.02, "poof", 0.5, 1.3)
    sfx(T_DUET, "tummy", 1.0, 0.7); sfx(T_DUET + 0.12, "tummy", 0.9, 1.4)
    sfx(T_SAG0 + 0.05, "deflate", 0.7, 0.85); sfx(T_SAG0 + 0.12, "deflate", 0.6, 1.3)
    sfx(T_FPEEK0 + 0.05, "squeak", 0.4, 2.3)
    sfx(T_WINK, "kiss", 0.4, 1.6); sfx(T_WINK + 0.04, "tink", 0.4, 1.7)
    sfx(T_FBURP, "burp", 0.35, 2.6); sfx(T_FBURP + 0.02, "pop", 0.5, 1.6)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
