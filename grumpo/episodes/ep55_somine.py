"""Grumpo & Nibbo — Episode 55: The Cozy Chair by the Fire (ski lodge, 60 fps).

Front view of a log-cabin ski lodge: plank door on the left (blizzard outside), ONE plush red armchair in the
middle on a rug, and a stone fireplace on the right with a roaring fire behind 'glass'. A thin black bezel,
a tiny LED and a power cord running to a wall outlet are visible from the start (the viewer can catch it):
the "fireplace" is actually a TV playing a fireplace video.
'1 thing, 2 people': ONE cozy armchair in front of the fire, both frozen. Structure I (viewer can know).
Ending: the prize is worthless (fake fire; once they know, they freeze again).
  0. The door bursts open, two snow-covered blobs belly-slide in, shake the snow off: blue, teeth chattering.
  1. They spot the fire + armchair, glare. Race: Grumpo hip-bumps Nibbo, who flies into the fireplace and
     SPLATS on the glass (the fire doesn't care), slides down. Grumpo flops into the chair and thaws (steam).
  2. Nibbo yanks the rug (tablecloth trick): the chair spins, Grumpo is flung out of the door into the
     blizzard. Door slams. Nibbo hops into the chair, thaws.
  3. The door bursts again: a giant snowball smashes into the chair. Grumpo lands in the seat, Nibbo is
     catapulted across the room and lands on the cord: the plug pops out of the wall.
  4. The fire switches OFF like a TV (line -> dot). Black glass, their reflections. Nibbo holds the plug.
     Realisation: instant frost, icicles, chattering. Nibbo plugs it back in: a buffering spinner.
     They huddle in the one chair, shivering, staring at the spinner.
Hook: "Frozen! Who gets the" / "COZY CHAIR?"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 18.2
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FLOOR = 1620.0          # wall bottom
GROUND = 1730.0         # contact line for characters / chair feet
GY = GROUND - GR + 4    # Grumpo standing centre y
NY = GROUND - NR + 4
AX = 495.0              # armchair centre x
CSEAT_G = 1418.0        # Grumpo centre when sitting
CSEAT_N = 1436.0
DOOR0, DOOR1, DTOP = 82.0, 282.0, 1100.0
FP0, FP1 = 660.0, 960.0          # fireplace stone surround
SX0, SX1, SY0, SY1 = 704.0, 916.0, 1300.0, 1560.0   # screen (inside bezel)
SCX, SCY = (SX0 + SX1) / 2, (SY0 + SY1) / 2
OUTLET = (1000.0, 1586.0)

# ---------------------------------------------------------------- timeline
T_DSLAM = 0.72
T_SHAKE0, T_SHAKE1 = 0.82, 1.22
T_SEE = 1.85
T_GLARE0, T_GLARE1 = 2.3, 2.75
T_RUN0, T_RUN = 2.78, 2.92
T_BUMP = 3.22
T_SPLAT = 3.6
T_SLIDE0, T_SLIDE1 = 3.95, 4.5
T_NDROP = 4.75
T_GJUMP, T_GSIT = 3.3, 3.66
T_THAW0, T_THAW1 = 3.75, 5.0
T_NFROWN, T_NSLY = 5.35, 5.75
T_NWALK0, T_NWALK1 = 5.95, 6.25
T_GRAB, T_YANK = 6.3, 6.72
T_SPIN0, T_SPIN1 = 6.74, 7.35
T_FLING, T_DOORHIT = 6.86, 7.22
T_GOUT = 7.45
T_DSLAM2 = 7.7
T_NROLL1 = 7.15
T_NHOP0, T_NSIT = 7.75, 8.15
T_NTHAW0, T_NTHAW1 = 8.2, 9.0
T_DOPEN3 = 9.15
T_HIT = 9.5
T_GSIT2 = 9.95
T_NLAND = 10.4
T_UNPLUG = 10.48
T_OFF = 11.1
T_GEYE = 11.55
T_NPICK = 11.75
T_PUSH0, T_PUSH1 = 11.6, 12.7
T_GLOOKN = 12.6
T_REAL = 13.3
T_FROST0, T_FROST1 = 13.75, 14.3
T_TINKG, T_TINKN = 14.25, 14.4
T_NHOPOUT0, T_PLUGIN = 14.55, 14.95
T_ON = 15.1
T_HUD0, T_HUD1 = 15.6, 16.05
T_LAST = 17.4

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


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#140c22" stop-opacity="0"/><stop offset="1" stop-color="#140c22" stop-opacity="0.42"/></radialGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5532"/><stop offset="1" stop-color="#5e3820"/></linearGradient>'
    '<radialGradient id="fireglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ff9a2a" stop-opacity="0.55"/><stop offset="1" stop-color="#ff9a2a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="roomglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffb24a" stop-opacity="0.38"/><stop offset="1" stop-color="#ffb24a" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="velvet" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d8404e"/><stop offset="1" stop-color="#a8243a"/></linearGradient>'
    '<linearGradient id="velvetd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b42e40"/><stop offset="1" stop-color="#861a2c"/></linearGradient>'
    '<linearGradient id="firebox" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1410"/><stop offset="1" stop-color="#5a2a14"/></linearGradient>'
    '<linearGradient id="glassoff" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c1c26"/><stop offset="1" stop-color="#08080c"/></linearGradient>'
    '<linearGradient id="outside" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ec4e8"/><stop offset="1" stop-color="#e8f4ff"/></linearGradient>'
    f'<clipPath id="scr"><rect x="{SX0}" y="{SY0}" width="{SX1-SX0}" height="{SY1-SY0}" rx="4"/></clipPath>'
    f'<clipPath id="doorclip"><rect x="{DOOR0}" y="{DTOP}" width="{DOOR1-DOOR0}" height="{FLOOR-DTOP}"/></clipPath>'
)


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


# ---------------------------------------------------------------- overlays: frost / snow coat
def frost_over(x, y, R, f, rot=0, sx=1, sy=1, t=0.0, seed=0):
    """blue tint + snow cap with icicles. R = body radius in world px."""
    if f <= 0.01:
        return ""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">']
    o.append(f'<circle r="{R-2:.1f}" fill="#8fd0ff" opacity="{0.42*f:.2f}"/>')
    o.append(f'<circle r="{R-6:.1f}" fill="none" stroke="#ffffff" stroke-width="{R*0.05:.1f}" stroke-dasharray="{R*0.25:.1f} {R*0.35:.1f}" opacity="{0.55*f:.2f}"/>')
    # snow cap
    cw = R * 0.82
    cy0 = -R * 0.62
    cap = (f'M{-cw:.1f} {cy0:.1f} Q {-R*0.75:.1f} {-R*1.12:.1f} 0 {-R*1.1:.1f} Q {R*0.75:.1f} {-R*1.12:.1f} {cw:.1f} {cy0:.1f} '
           f'Q {R*0.55:.1f} {cy0+R*0.12:.1f} {R*0.3:.1f} {cy0+R*0.02:.1f} Q {R*0.1:.1f} {cy0+R*0.14:.1f} {-R*0.12:.1f} {cy0+R*0.03:.1f} '
           f'Q {-R*0.4:.1f} {cy0+R*0.15:.1f} {-cw:.1f} {cy0:.1f}Z')
    o.append(f'<g opacity="{cl(f*1.6):.2f}"><path d="{cap}" fill="#ffffff" stroke="#9ec4e0" stroke-width="{R*0.04:.1f}" stroke-linejoin="round"/>'
             f'<path d="M{-R*0.45:.1f} {-R*0.95:.1f} q{R*0.2:.1f} -{R*0.08:.1f} {R*0.38:.1f} -{R*0.03:.1f}" fill="none" stroke="#e4f2ff" stroke-width="{R*0.05:.1f}" stroke-linecap="round"/></g>')
    # icicles
    for k, (ix, L) in enumerate(((-0.42, 0.26), (0.02, 0.2), (0.38, 0.3))):
        Lk = R * L * cl(f * 1.4 - 0.2 * k)
        if Lk > 2:
            xx = R * ix
            yy = cy0 + R * (0.06 if k != 1 else 0.12)
            o.append(f'<path d="M{xx-R*0.06:.1f} {yy:.1f} L{xx:.1f} {yy+Lk:.1f} L{xx+R*0.06:.1f} {yy:.1f}Z" fill="#dff4ff" stroke="#6aa8d0" stroke-width="{R*0.025:.1f}" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def snow_coat(x, y, R, c, band, rot=0, sx=1, sy=1):
    """lumpy snow layer with an eye band left open. band=(y0, y1) in local px (already scaled)."""
    if c <= 0.01:
        return ""
    pts = []
    rnd = random.Random(int(R))
    n = 18
    for k in range(n):
        a = 2 * math.pi * k / n
        rr = R * (1.1 + 0.07 * math.sin(k * 2.7) + rnd.uniform(-0.03, 0.03))
        pts.append((rr * math.cos(a), rr * math.sin(a)))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f} " + " ".join(
        f"Q {pts[k][0]*1.06:.1f} {pts[k][1]*1.06:.1f} {(pts[k][0]+pts[(k+1)%n][0])/2:.1f} {(pts[k][1]+pts[(k+1)%n][1])/2:.1f}" for k in range(n)) + "Z"
    b0, b1 = band
    hw = R * 0.78
    hole = f"M{-hw:.1f} {b0:.1f} Q 0 {b0-R*0.1:.1f} {hw:.1f} {b0:.1f} Q {hw+R*0.08:.1f} {(b0+b1)/2:.1f} {hw:.1f} {b1:.1f} Q 0 {b1+R*0.1:.1f} {-hw:.1f} {b1:.1f} Q {-hw-R*0.08:.1f} {(b0+b1)/2:.1f} {-hw:.1f} {b0:.1f}Z"
    sc = 0.6 + 0.4 * c
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*sc:.3f} {sy*sc:.3f})" opacity="{cl(c*1.5):.2f}">'
            f'<path d="{d} {hole}" fill="#ffffff" fill-rule="evenodd" stroke="#a8c8e0" stroke-width="{R*0.05:.1f}" stroke-linejoin="round"/>'
            f'<path d="M{-R*0.5:.1f} {R*0.55:.1f} q{R*0.3:.1f} {R*0.2:.1f} {R*0.6:.1f} {R*0.05:.1f}" fill="none" stroke="#dbe9f6" stroke-width="{R*0.06:.1f}" stroke-linecap="round"/></g>')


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


# ---------------------------------------------------------------- room
def door_open(t):
    k = 1 - eio(seg(t, T_DSLAM - 0.2, T_DSLAM))
    k = max(k, eout(seg(t, T_DOORHIT - 0.03, T_DOORHIT + 0.08)) * (1 - eio(seg(t, T_DSLAM2 - 0.2, T_DSLAM2))))
    k = max(k, eout(seg(t, T_DOPEN3 - 0.04, T_DOPEN3 + 0.06)) * (1 - eio(seg(t, T_HIT + 0.25, T_HIT + 0.6))))
    wob = 0.0
    for t0 in (T_DSLAM, T_DSLAM2, T_HIT + 0.6):
        kk = t - t0
        if 0 <= kk < 0.7:
            wob += 0.08 * math.exp(-kk * 7) * math.sin(kk * 30)
    return cl(k + wob, 0, 1)


def blizzard(t, k, x0, x1, y0, y1, n=26, spread=1.0):
    """snow streaks blowing to the right out of the door."""
    if k <= 0.02:
        return ""
    rnd = random.Random(9)
    o = []
    for j in range(n):
        ph = rnd.random()
        sp = rnd.uniform(0.7, 1.3)
        q = (t * 1.4 * sp + ph) % 1
        x = lerp(x0, x1, q)
        y = lerp(y0, y1, rnd.random()) + 30 * math.sin(q * 7 + j) + q * 60
        r = rnd.uniform(5, 11)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#ffffff" opacity="{k*(1-q)*0.95:.2f}"/>'
                 f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x-30*sp:.1f}" y2="{y-4:.1f}" stroke="#ffffff" stroke-width="{r*0.8:.1f}" stroke-linecap="round" opacity="{k*(1-q)*0.45:.2f}"/>')
    return "".join(o)


def logs_wall():
    o = [f'<rect x="-900" y="-600" width="2900" height="{FLOOR+600}" fill="#a86a3c"/>']
    y = FLOOR
    k = 0
    while y > -600:
        h = 62
        col = "#b5763f" if k % 2 == 0 else "#a8693a"
        o.append(f'<rect x="-900" y="{y-h:.0f}" width="2900" height="{h}" fill="{col}"/>'
                 f'<path d="M-900 {y-h+8:.0f} H2000" stroke="#c98a52" stroke-width="5" opacity="0.6"/>'
                 f'<path d="M-900 {y:.0f} H2000" stroke="#5a3418" stroke-width="7"/>')
        for x in range(-880 + (k % 3) * 140, 2000, 420):
            o.append(f'<ellipse cx="{x}" cy="{y-h/2:.0f}" rx="14" ry="9" fill="none" stroke="#7a4826" stroke-width="4" opacity="0.7"/>')
        y -= h
        k += 1
    return "".join(o)


def room(t, onv):
    o = [logs_wall()]
    # framed mountain picture above the chair
    px0, py0 = AX - 95, 930
    o.append(f'<rect x="{px0}" y="{py0}" width="190" height="140" rx="6" fill="#6a3e1c" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{px0+14}" y="{py0+14}" width="162" height="112" fill="#bfe2ff"/>'
             f'<path d="M{px0+14} {py0+126} L{px0+70} {py0+52} L{px0+100} {py0+88} L{px0+128} {py0+44} L{px0+176} {py0+126}Z" fill="#6a8fb8" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<path d="M{px0+58} {py0+68} L{px0+70} {py0+52} L{px0+82} {py0+68} L{px0+74} {py0+64} L{px0+66} {py0+70}Z M{px0+116} {py0+60} L{px0+128} {py0+44} L{px0+142} {py0+62} L{px0+130} {py0+58}Z" fill="#fff"/>'
             f'<path d="M{px0+14} {py0+116} h162" stroke="#fff" stroke-width="10"/>')
    # crossed skis above the mantel
    mx = (FP0 + FP1) / 2
    for ang, col in ((-22, "#e8453a"), (22, "#2a8fd8")):
        o.append(f'<g transform="translate({mx} 1060) rotate({ang})"><rect x="-13" y="-140" width="26" height="280" rx="13" fill="{col}" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M-6 -120 v240" stroke="#fff" stroke-width="5" opacity="0.6"/><rect x="-16" y="-14" width="32" height="34" rx="6" fill="#3a3a46" stroke="{OL}" stroke-width="5"/></g>')
    # outlet on the wall right of the fireplace
    ox, oy = OUTLET
    o.append(f'<rect x="{ox-20}" y="{oy-30}" width="40" height="60" rx="7" fill="#f2ede4" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{ox-9}" y="{oy-16}" width="5" height="12" rx="2" fill="{OL}"/><rect x="{ox+4}" y="{oy-16}" width="5" height="12" rx="2" fill="{OL}"/>'
             f'<rect x="{ox-9}" y="{oy+6}" width="5" height="12" rx="2" fill="{OL}"/><rect x="{ox+4}" y="{oy+6}" width="5" height="12" rx="2" fill="{OL}"/>')
    # door (left)
    k = door_open(t)
    o.append(f'<rect x="{DOOR0-16}" y="{DTOP-16}" width="{DOOR1-DOOR0+32}" height="{FLOOR-DTOP+16}" rx="6" fill="#6a3e1c" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<g clip-path="url(#doorclip)"><rect x="{DOOR0}" y="{DTOP}" width="{DOOR1-DOOR0}" height="{FLOOR-DTOP}" fill="url(#outside)"/>'
             f'<path d="M{DOOR0-20} {FLOOR-60} Q {DOOR0+80} {FLOOR-120} {DOOR1+20} {FLOOR-70} V{FLOOR} H{DOOR0-20}Z" fill="#ffffff"/>'
             f'<path d="M{DOOR0+40} {FLOOR-110} l30 -90 l30 90z M{DOOR0+120} {FLOOR-120} l24 -70 l24 70z" fill="#4a7a6a" opacity="0.5"/>'
             + blizzard(t, 1.0, DOOR0 - 30, DOOR1 + 30, DTOP + 20, FLOOR - 40, 14) + '</g>')
    xw = lerp(DOOR1, DOOR0 + 24, k)
    if k < 0.97:
        o.append(f'<path d="M{DOOR0:.1f} {DTOP:.1f} L{xw:.1f} {DTOP + 14*k:.1f} L{xw:.1f} {FLOOR - 14*k:.1f} L{DOOR0:.1f} {FLOOR:.1f}Z" fill="#8a5228" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
        ww = (xw - DOOR0)
        if ww > 40:
            for pk in range(1, 4):
                px = DOOR0 + ww * pk / 4
                o.append(f'<path d="M{px:.1f} {DTOP+20:.1f} V{FLOOR-20:.1f}" stroke="#6a3e1c" stroke-width="5"/>')
            wx0, wx1 = DOOR0 + ww * 0.25, DOOR0 + ww * 0.75
            o.append(f'<rect x="{wx0:.1f}" y="{DTOP+50}" width="{wx1-wx0:.1f}" height="110" rx="8" fill="#cfe8ff" stroke="{OL}" stroke-width="5"/>'
                     f'<path d="M{(wx0+wx1)/2:.1f} {DTOP+50} v110 M{wx0:.1f} {DTOP+105} H{wx1:.1f}" stroke="{OL}" stroke-width="4"/>'
                     f'<circle cx="{DOOR0 + ww*0.85:.1f}" cy="{(DTOP+FLOOR)/2+20:.1f}" r="11" fill="#e0b44a" stroke="{OL}" stroke-width="4"/>')
    # floor
    o.append(f'<rect x="-900" y="{FLOOR}" width="2900" height="900" fill="url(#floorg)"/>')
    for kx in range(-12, 30):
        o.append(f'<path d="M{kx*100} {FLOOR} L{(kx*100-540)*1.9+540:.0f} 2500" stroke="#4a2812" stroke-width="4" opacity="0.45"/>')
    for yy in (1700, 1800, 1930, 2090):
        o.append(f'<path d="M-900 {yy} H2000" stroke="#4a2812" stroke-width="3" opacity="0.25"/>')
    o.append(f'<rect x="-900" y="{FLOOR-10}" width="2900" height="16" fill="#3a1e10"/>')
    # warm glow when the 'fire' is on
    if onv > 0:
        o.append(f'<ellipse cx="{SCX}" cy="{FLOOR}" rx="620" ry="420" fill="url(#roomglow)" opacity="{onv:.2f}"/>')
    return "".join(o)


def fire_video(t):
    """what the 'fireplace' screen shows: a brick firebox with logs and flames."""
    o = [f'<rect x="{SX0}" y="{SY0}" width="{SX1-SX0}" height="{SY1-SY0}" fill="url(#firebox)"/>']
    for r in range(5):
        y = SY0 + 20 + r * 46
        off = 0 if r % 2 == 0 else 36
        for c in range(-1, 4):
            x = SX0 + off + c * 72
            o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="66" height="40" rx="4" fill="#4a2418" opacity="0.8"/>')
    o.append(f'<ellipse cx="{SCX}" cy="{SY1-30}" rx="110" ry="40" fill="#ff6a1a" opacity="0.35"/>')
    o.append(flames(SCX, SY1 - 46, 170, 150, t, 1))
    # logs
    o.append(f'<g stroke="{OL}" stroke-width="5"><rect x="{SCX-96}" y="{SY1-58}" width="120" height="30" rx="15" fill="#7a4a26" transform="rotate(-10 {SCX-36} {SY1-43})"/>'
             f'<rect x="{SCX-24}" y="{SY1-58}" width="120" height="30" rx="15" fill="#8a5630" transform="rotate(10 {SCX+36} {SY1-43})"/></g>'
             f'<circle cx="{SCX-90}" cy="{SY1-50}" r="10" fill="#d9a05a" stroke="{OL}" stroke-width="4"/><circle cx="{SCX+92}" cy="{SY1-50}" r="10" fill="#d9a05a" stroke="{OL}" stroke-width="4"/>')
    o.append(flames(SCX, SY1 - 44, 120, 70, t * 1.3, 4))
    # embers
    for k in range(5):
        q = (t * 0.7 + k * 0.2) % 1
        o.append(f'<circle cx="{SCX - 60 + k*30 + 14*math.sin(q*8+k):.1f}" cy="{SY1 - 60 - q*170:.1f}" r="4" fill="#ffd23a" opacity="{1-q:.2f}"/>')
    return "".join(o)


def screen_svg(t, refl):
    """screen contents: fire video / CRT switch-off / black glass with reflections / buffering spinner."""
    o = [f'<g clip-path="url(#scr)">']
    if t < T_OFF:
        o.append(fire_video(t))
        # splat ripple on glass
        p = seg(t, T_SPLAT, T_SPLAT + 0.5)
        if 0 < p < 1:
            o.append(f'<ellipse cx="{SCX}" cy="1430" rx="{60+160*p:.1f}" ry="{50+120*p:.1f}" fill="none" stroke="#ffffff" stroke-width="6" opacity="{(1-p)*0.7:.2f}"/>')
    else:
        o.append(f'<rect x="{SX0}" y="{SY0}" width="{SX1-SX0}" height="{SY1-SY0}" fill="url(#glassoff)"/>')
        p1 = seg(t, T_OFF, T_OFF + 0.13)
        p2 = seg(t, T_OFF + 0.13, T_OFF + 0.27)
        if p1 < 1:
            hh = lerp(SY1 - SY0, 6, ein(p1))
            o.append(f'<rect x="{SX0}" y="{SCY-hh/2:.1f}" width="{SX1-SX0}" height="{hh:.1f}" fill="#ffe6b0" opacity="{0.4+0.6*p1:.2f}"/>')
        elif p2 < 1:
            ww = lerp(SX1 - SX0, 8, ein(p2))
            o.append(f'<rect x="{SCX-ww/2:.1f}" y="{SCY-3}" width="{ww:.1f}" height="6" fill="#ffffff"/>'
                     f'<circle cx="{SCX}" cy="{SCY}" r="{6+10*p2:.1f}" fill="#ffffff" opacity="{0.6*p2:.2f}"/>')
        else:
            dot = 1 - seg(t, T_OFF + 0.27, T_OFF + 0.6)
            if dot > 0:
                o.append(f'<circle cx="{SCX}" cy="{SCY}" r="{8*dot:.1f}" fill="#ffffff" opacity="{dot:.2f}"/>')
            # reflections of the two (dim, slightly squashed)
            o.append(refl)
            # glossy sheen
            o.append(f'<path d="M{SX0+20} {SY1} L{SX0+120} {SY0} L{SX0+160} {SY0} L{SX0+60} {SY1}Z" fill="#ffffff" opacity="0.07"/>'
                     f'<path d="M{SX0+180} {SY1} L{SX0+250} {SY0} L{SX0+266} {SY0} L{SX0+196} {SY1}Z" fill="#ffffff" opacity="0.05"/>')
        if t >= T_ON:
            # buffering spinner
            a = (t - T_ON) * 360 * 1.1
            pp = eout(seg(t, T_ON, T_ON + 0.25))
            o.append(f'<g transform="translate({SCX} {SCY-10}) rotate({a:.1f}) scale({pp:.3f})">')
            for k in range(8):
                ang = math.radians(k * 45)
                o.append(f'<line x1="{26*math.cos(ang):.1f}" y1="{26*math.sin(ang):.1f}" x2="{48*math.cos(ang):.1f}" y2="{48*math.sin(ang):.1f}" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity="{0.15 + 0.85*k/7:.2f}"/>')
            o.append('</g>')
    o.append('</g>')
    return "".join(o)


def fireplace(t, refl, plugged, onv):
    o = []
    # glow on the wall
    if onv > 0:
        o.append(f'<ellipse cx="{SCX}" cy="{SCY}" rx="300" ry="260" fill="url(#roomglow)" opacity="{onv:.2f}"/>')
    # stone surround
    o.append(f'<rect x="{FP0}" y="1210" width="{FP1-FP0}" height="{FLOOR-1210+10}" rx="10" fill="#8f8a94" stroke="{OL}" stroke-width="7"/>')
    rnd = random.Random(3)
    for r in range(7):
        y = 1222 + r * 58
        x = FP0 + 8 - (r % 2) * 40
        while x < FP1 - 8:
            w = rnd.uniform(70, 110)
            x0, x1 = max(FP0 + 8, x), min(FP1 - 8, x + w - 8)
            if x1 - x0 > 16 and not (SX0 - 22 < x1 and x0 < SX1 + 22 and y + 50 > SY0 - 22 and y < SY1 + 22):
                c = rnd.choice(["#a29ca8", "#9a94a2", "#b0aab6"])
                o.append(f'<rect x="{x0:.0f}" y="{y}" width="{x1-x0:.0f}" height="50" rx="12" fill="{c}" stroke="#5e5866" stroke-width="4"/>')
            x += w
    # bezel + screen
    o.append(f'<rect x="{SX0-20}" y="{SY0-20}" width="{SX1-SX0+40}" height="{SY1-SY0+40}" rx="12" fill="#4a4652" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{SX0-10}" y="{SY0-10}" width="{SX1-SX0+20}" height="{SY1-SY0+20}" rx="8" fill="#141418" stroke="{OL}" stroke-width="4"/>')
    o.append(screen_svg(t, refl))
    led = "#ff3a3a" if (t >= T_OFF and t < T_ON) or not plugged else "#5fe36a"
    if t >= T_UNPLUG and t < T_PLUGIN:
        led = "#3a3a40"
    o.append(f'<circle cx="{SX1-6}" cy="{SY1+5}" r="3.5" fill="{led}"/>')
    # mantel
    o.append(f'<rect x="{FP0-28}" y="1180" width="{FP1-FP0+56}" height="40" rx="8" fill="#6a3e1c" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M{FP0-20} 1192 H{FP1+20}" stroke="#8a5228" stroke-width="6"/>')
    # pine garland + berries on the mantel
    for k in range(9):
        gx = FP0 - 6 + k * (FP1 - FP0 + 12) / 8
        o.append(f'<circle cx="{gx:.1f}" cy="{1172 + 6*math.sin(k*1.7):.1f}" r="20" fill="#3f8a52" stroke="{OL}" stroke-width="4"/>')
    for k in range(5):
        gx = FP0 + 30 + k * 60
        o.append(f'<circle cx="{gx}" cy="1166" r="7" fill="#e8243a" stroke="{OL}" stroke-width="3"/>')
    # hearth slab
    o.append(f'<rect x="{FP0-30}" y="{FLOOR-6}" width="{FP1-FP0+60}" height="40" rx="8" fill="#6e6874" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{FP0-22} {FLOOR+4} H{FP1+22}" stroke="#8f8a94" stroke-width="5"/>')
    return "".join(o)


def cord_svg(t, plugx, plugy, snag):
    """power cord from the screen corner down the side to the outlet / to the loose plug."""
    x0, y0 = SX1 + 16, SY1 + 10
    tx, ty = FP1 + 6, FLOOR + 20
    if snag > 0:
        # pulled taut under Nibbo's landing
        mx, my = lerp(tx + 10, 950, snag), lerp(GROUND - 6, GROUND + 8, snag)
    else:
        mx, my = tx + 12, GROUND - 6
    d = f"M{x0:.1f} {y0:.1f} Q {x0+30:.1f} {y0+40:.1f} {tx:.1f} {ty:.1f} Q {mx:.1f} {my:.1f} {(mx+plugx)/2:.1f} {(my+plugy)/2+10:.1f} T {plugx:.1f} {plugy:.1f}"
    o = [f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>',
         f'<path d="{d}" fill="none" stroke="#2c2c34" stroke-width="6" stroke-linecap="round"/>']
    return "".join(o)


def plug_svg(x, y, rot, plugged):
    if plugged:
        return (f'<g transform="translate({x:.1f} {y:.1f}) scale(1.35)"><rect x="-18" y="-16" width="36" height="34" rx="8" fill="#2c2c34" stroke="{OL}" stroke-width="5"/>'
                f'<path d="M-8 -8 h16" stroke="#5a5a66" stroke-width="4" stroke-linecap="round"/></g>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale(1.5)"><rect x="-18" y="-16" width="36" height="34" rx="8" fill="#2c2c34" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-10" y="-34" width="6" height="20" rx="2" fill="#d9c26a" stroke="{OL}" stroke-width="3"/><rect x="4" y="-34" width="6" height="20" rx="2" fill="#d9c26a" stroke="{OL}" stroke-width="3"/>'
            f'<path d="M-8 -6 h16" stroke="#5a5a66" stroke-width="4" stroke-linecap="round"/></g>')


# ---------------------------------------------------------------- armchair + rug
def rug_svg(x, y, rot=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<ellipse rx="270" ry="40" fill="#2f6a8a" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse rx="230" ry="30" fill="none" stroke="#f2d27a" stroke-width="7"/>'
            f'<ellipse rx="160" ry="20" fill="#3f8aa8"/>'
            f'<path d="M-120 0 l20 -10 l20 10 l-20 10z M100 0 l20 -10 l20 10 l-20 10z M-20 0 l20 -12 l20 12 l-20 12z" fill="#f2d27a"/>'
            + "".join(f'<path d="M{270*math.cos(math.radians(a)):.1f} {40*math.sin(math.radians(a)):.1f} l{14*math.cos(math.radians(a)):.1f} {8*math.sin(math.radians(a)):.1f}" stroke="#f2d27a" stroke-width="5" stroke-linecap="round"/>' for a in range(-30, 31, 10))
            + "".join(f'<path d="M{-270*math.cos(math.radians(a)):.1f} {40*math.sin(math.radians(a)):.1f} l{-14*math.cos(math.radians(a)):.1f} {8*math.sin(math.radians(a)):.1f}" stroke="#f2d27a" stroke-width="5" stroke-linecap="round"/>' for a in range(-30, 31, 10))
            + '</g>')


def chair_tf(st):
    x, ty, rot, sx = st["x"], st["ty"], st["rot"], st["sx"]
    return f'translate({x:.1f} {GROUND - ty:.1f}) rotate({rot:.1f} 0 0) scale({sx:.3f} 1)'


def chair_back(st):
    # coordinates relative to (x, GROUND)
    back = st["sx"] < 0
    fill = "url(#velvetd)" if back else "url(#velvet)"
    o = [f'<g transform="{chair_tf(st)}">']
    o.append(f'<path d="M-150 -170 L-150 -470 Q -150 -560 -60 -566 Q 0 -590 60 -566 Q 150 -560 150 -470 L150 -170Z" fill="{fill}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    if not back:
        o.append('<path d="M-118 -200 V-460 Q -112 -520 -50 -528 Q 0 -548 50 -528 Q 112 -520 118 -460 V-200" fill="none" stroke="#e86070" stroke-width="7" opacity="0.6"/>')
        for bx, by in ((-60, -470), (0, -490), (60, -470), (-60, -380), (0, -400), (60, -380), (-60, -290), (0, -310), (60, -290)):
            o.append(f'<circle cx="{bx}" cy="{by}" r="7" fill="#8a1a2c" stroke="{OL}" stroke-width="3"/>')
    # wings
    o.append(f'<path d="M-150 -460 Q -205 -460 -205 -380 L-200 -270 L-150 -260Z" fill="{fill}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M150 -460 Q 205 -460 205 -380 L200 -270 L150 -260Z" fill="{fill}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def chair_front(st):
    back = st["sx"] < 0
    fill = "url(#velvetd)" if back else "url(#velvet)"
    o = [f'<g transform="{chair_tf(st)}">']
    o.append(shadow(0, 2, 230, 1.0))
    # feet
    o.append(f'<path d="M-175 -50 L-182 0 M175 -50 L182 0 M-80 -50 L-82 -2 M80 -50 L82 -2" stroke="{OL}" stroke-width="22" stroke-linecap="round"/>'
             f'<path d="M-175 -50 L-182 0 M175 -50 L182 0 M-80 -50 L-82 -2 M80 -50 L82 -2" stroke="#6a3e1c" stroke-width="11" stroke-linecap="round"/>')
    # base / skirt
    o.append(f'<rect x="-210" y="-150" width="420" height="104" rx="22" fill="{fill}" stroke="{OL}" stroke-width="7"/>')
    if not back:
        o.append('<path d="M-190 -64 H190" stroke="#8a1a2c" stroke-width="5" opacity="0.6"/>')
        # front cushion
        o.append(f'<rect x="-150" y="-228" width="300" height="86" rx="30" fill="#e04a5a" stroke="{OL}" stroke-width="7"/>'
                 '<path d="M-120 -212 Q 0 -226 120 -212" fill="none" stroke="#f27a86" stroke-width="7" stroke-linecap="round"/>')
    # arms (front rolls)
    for sgn in (-1, 1):
        o.append(f'<path d="M{sgn*150} -320 L{sgn*150} -140 L{sgn*212} -140 L{sgn*212} -300 Q {sgn*212} -350 {sgn*180} -352 Q {sgn*150} -350 {sgn*150} -320Z" fill="{fill}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<ellipse cx="{sgn*181}" cy="-326" rx="33" ry="28" fill="#e04a5a" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M{sgn*181 - 14} -326 q14 -14 28 0" fill="none" stroke="#8a1a2c" stroke-width="5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def chair_state(t):
    c = dict(x=AX, ty=0.0, rot=0.0, sx=1.0, cush=1.0)
    if T_SPIN0 <= t < T_SPIN1:
        p = eout(seg(t, T_SPIN0, T_SPIN1))
        c["sx"] = math.cos(p * 4 * math.pi)
        if abs(c["sx"]) < 0.08:
            c["sx"] = 0.08 if c["sx"] >= 0 else -0.08
        c["ty"] = 10 * math.sin(p * math.pi)
    # rock when hit by the snowball / sits
    for t0, a, d in ((T_HIT, 9.0, 0.9), (T_GSIT, 3.0, 0.4), (T_NSIT, 2.0, 0.35), (T_GSIT2, 4.0, 0.5), (T_HUD1, 2.0, 0.4)):
        k = t - t0
        if 0 <= k < d:
            c["rot"] += a * math.exp(-k * 5) * math.sin(k * 22)
    if T_HIT <= t < T_HIT + 0.5:
        c["x"] = AX + 40 * math.sin(math.pi * seg(t, T_HIT, T_HIT + 0.5)) * (1 - seg(t, T_HIT, T_HIT + 0.5))
    return c


def rug_state(t):
    if t < T_YANK:
        k = t - T_GRAB
        jig = 6 * math.sin(t * 50) if T_GRAB + 0.15 <= t < T_YANK else 0
        return AX + (jig if k > 0 else 0), 0.0, True
    p = seg(t, T_YANK, T_YANK + 0.45)
    if p < 1:
        return AX + 900 * eout(p), -10 * p, True
    return 0, 0, False


# ---------------------------------------------------------------- characters
def seat_pos_g(cs):
    return cs["x"] + 0, GROUND - cs["ty"] - (GROUND - CSEAT_G)


def seat_pos_n(cs):
    return cs["x"] + 0, GROUND - cs["ty"] - (GROUND - CSEAT_N)


def g_state(t):
    cs = chair_state(t)
    g = dict(x=690.0, y=GY, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), hands=[None, None],
             stars=False, vis=True, red=0.0, frost=0.0, coat=0.0, steam=0.0, layer="front", scale=1.0, snowball=0.0)
    # 0: belly-slide in from the door
    if t < T_SHAKE0:
        p = eout(seg(t, -0.05, 0.75))
        g["x"] = lerp(390, 690, p)
        g["y"] = GY + 22
        g["rot"] = -16 * (1 - p)
        g["sx"], g["sy"] = 1.12, 0.84
        if p >= 1:
            g["sx"], g["sy"] = squash(t, 0.75, 0.2, -0.1)
            g["y"] = GY
        g["coat"] = 1.0
        g["frost"] = 1.0
        g["face"] = "chatter"
        g["look"] = (-1, 0)
        return g
    if t < T_SHAKE1:
        p = seg(t, T_SHAKE0, T_SHAKE1)
        g["x"] = 690 + 22 * math.sin(t * 60) * (1 - p)
        g["rot"] = 10 * math.sin(t * 60) * (1 - p)
        g["coat"] = 1 - eout(p)
        g["frost"] = 1.0
        g["face"] = "chatter"
        return g
    if t < T_SEE:
        g["frost"] = 1.0
        g["face"] = "chatter"
        g["x"] = 690 + 3 * math.sin(t * 70)
        g["hands"] = [(650, GY + 40), (730, GY + 40)]
        return g
    if t < T_GLARE0:
        g["frost"] = 1.0
        g["ex"], g["look"] = "shock", (-1, 0)
        g["sx"], g["sy"] = squash(t, T_SEE, 0.3, -0.12)
        g["x"] = 690 + 2 * math.sin(t * 70)
        return g
    if t < T_RUN0:
        g["frost"] = 1.0
        g["ex"], g["look"] = "angry", (-1, 0)
        g["x"] = 690 + 2 * math.sin(t * 70)
        return g
    if t < T_RUN:
        g["frost"] = 1.0
        g["ex"], g["look"] = "angry", (-1, 0)
        g["sx"], g["sy"] = 1.1, 0.88
        g["rot"] = 8
        return g
    if t < T_GJUMP:
        p = eio(seg(t, T_RUN, T_BUMP))
        g["x"] = lerp(690, 548, p)
        g["y"] = GY - 30 * abs(math.sin(p * math.pi * 3))
        g["rot"] = -10 if t < T_BUMP else 18 * math.sin(math.pi * seg(t, T_BUMP - 0.05, T_GJUMP))
        g["frost"] = 1.0
        g["ex"], g["look"] = "angry", (-1, 0)
        g["hands"] = [(g["x"] - 150, g["y"] - 10), (g["x"] + 140, g["y"] - 30)]
        return g
    if t < T_GSIT:
        p = seg(t, T_GJUMP, T_GSIT)
        sx_, sy_ = seat_pos_g(cs)
        g["x"], g["y"] = arcp(eio(p), (548, GY), (sx_, sy_), 150)
        g["rot"] = lerp(18, 0, p)
        g["frost"] = 1.0
        g["ex"] = "smug"
        g["layer"] = "seat"
        return g
    # sitting & thawing
    if t < T_FLING:
        sx_, sy_ = seat_pos_g(cs)
        g["x"], g["y"] = sx_, sy_
        g["sx"], g["sy"] = squash(t, T_GSIT, 0.3, 0.2)
        g["layer"] = "seat"
        th = eio(seg(t, T_THAW0, T_THAW1))
        g["frost"] = 1 - th
        g["steam"] = math.sin(math.pi * seg(t, T_THAW0, T_THAW1 + 0.4)) * 0.9
        if t < T_THAW0:
            g["face"] = "chatter"
        elif t < T_THAW0 + 0.6:
            g["face"] = "bliss"
        else:
            g["face"] = "content"
            g["hands"] = [(sx_ - 120, sy_ - 120), (sx_ + 120, sy_ - 120)]
        if t >= T_YANK - 0.08:
            g["face"] = None
            g["ex"], g["look"] = "shock", (0, 1)
            g["hands"] = [None, None]
        return g
    # flung out the door
    if t < T_DOORHIT:
        p = seg(t, T_FLING, T_DOORHIT)
        sx_, sy_ = seat_pos_g(chair_state(T_FLING))
        g["x"], g["y"] = arcp(p, (sx_, sy_), (180, 1390), 180)
        g["rot"] = -540 * p
        g["ex"] = "shock"
        g["hands"] = [(g["x"] - 140 * math.cos(t * 20), g["y"] - 140 * math.sin(t * 20)), None]
        g["layer"] = "front"
        return g
    if t < T_GOUT:
        p = seg(t, T_DOORHIT, T_GOUT)
        g["x"], g["y"] = lerp(180, 175, p), lerp(1390, 1330, p)
        g["scale"] = lerp(1.0, 0.25, eio(p))
        g["rot"] = -540 - 200 * p
        g["ex"] = "shock"
        g["layer"] = "door"
        return g
    if t < T_DOPEN3 - 0.02:
        g["vis"] = False
        return g
    # comes back as a giant snowball
    if t < T_HIT:
        p = seg(t, T_DOPEN3 - 0.02, T_HIT)
        g["x"], g["y"] = arcp(eio(p), (190, 1420), (330, GROUND - 165), 60)
        g["scale"] = lerp(0.55, 1.0, eout(p))
        g["snowball"] = 1.0
        g["rot"] = 360 * p
        g["ex"], g["look"] = "angry", (1, 0)
        g["layer"] = "front"
        return g
    if t < T_GSIT2:
        p = seg(t, T_HIT, T_GSIT2)
        sx_, sy_ = seat_pos_g(cs)
        g["x"], g["y"] = arcp(eout(p), (340, GROUND - 165), (sx_, sy_), 170)
        g["rot"] = lerp(-30, 0, p)
        g["coat"] = 1 - eout(seg(t, T_HIT, T_HIT + 0.35))
        g["frost"] = 1.0
        g["ex"] = "shock" if p < 0.5 else "smug"
        g["layer"] = "seat"
        return g
    sx_, sy_ = seat_pos_g(cs)
    g["x"], g["y"] = sx_, sy_
    g["layer"] = "seat"
    if t < T_OFF:
        th = eio(seg(t, T_GSIT2, T_GSIT2 + 0.8))
        g["frost"] = 1 - th
        g["steam"] = 0.8 * math.sin(math.pi * seg(t, T_GSIT2, T_OFF + 0.2))
        g["sx"], g["sy"] = squash(t, T_GSIT2, 0.3, 0.2)
        g["face"] = "content" if t > T_GSIT2 + 0.15 else None
        g["ex"] = "smug"
        if t > T_GSIT2 + 0.35:
            g["hands"] = [(sx_ - 120, sy_ - 120), (sx_ + 120, sy_ - 120)]
        return g
    if t < T_GEYE:
        g["face"] = "content"
        g["hands"] = [(sx_ - 120, sy_ - 120), (sx_ + 120, sy_ - 120)]
        return g
    if t < T_GLOOKN:
        g["face"] = "oneeye" if t < T_GEYE + 0.35 else None
        g["ex"], g["look"] = "suspicious", (1, 0)
        g["hands"] = [(sx_ - 120, sy_ - 120), (sx_ + 120, sy_ - 120)]
        return g
    if t < T_REAL:
        g["face"] = "flat"
        g["look"] = (1, 0.4)
        return g
    if t < T_FROST0:
        g["ex"], g["look"] = "shock", (1, 0)
        g["sx"], g["sy"] = squash(t, T_REAL, 0.3, -0.15)
        return g
    # instant frost + chattering
    f = eout(seg(t, T_FROST0, T_FROST1))
    g["frost"] = f
    g["face"] = "chatter" if t > T_FROST0 + 0.2 else "dread"
    g["look"] = (1, 0)
    g["x"] = sx_ + 2.5 * math.sin(t * 70) * f
    g["sx"], g["sy"] = squash(t, T_FROST0, 0.25, -0.12)
    if t >= T_HUD1:
        g["hands"] = [(sx_ - 60, sy_ + 50), (sx_ + 150, sy_ - 40)]
        g["look"] = (0.4, 1)
    return g


def n_state(t):
    cs = chair_state(t)
    n = dict(x=260.0, y=NY, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0), hands=[None, None],
             stars=False, vis=True, frost=0.0, coat=0.0, steam=0.0, layer="front", scale=1.0)
    if t < T_SHAKE0:
        p = eout(seg(t, 0.05, 0.7))
        n["x"] = lerp(150, 290, p)
        n["y"] = NY + 20
        n["rot"] = -14 * (1 - p)
        n["sx"], n["sy"] = 1.12, 0.84
        if p >= 1:
            n["sx"], n["sy"] = squash(t, 0.7, 0.2, -0.1)
            n["y"] = NY
        n["coat"] = 1.0
        n["frost"] = 1.0
        n["face"] = "chatter"
        n["look"] = (1, 0)
        return n
    if t < T_SHAKE1:
        p = seg(t, T_SHAKE0 + 0.04, T_SHAKE1 + 0.04)
        n["x"] = 290 + 18 * math.sin(t * 64) * (1 - p)
        n["rot"] = 12 * math.sin(t * 64) * (1 - p)
        n["coat"] = 1 - eout(p)
        n["frost"] = 1.0
        n["face"] = "chatter"
        return n
    n["x"] = 290
    if t < T_SEE:
        n["frost"] = 1.0
        n["face"] = "chatter"
        n["x"] = 290 + 2.5 * math.sin(t * 72)
        n["hands"] = [(250, NY + 40), (330, NY + 40)]
        return n
    if t < T_GLARE0:
        n["frost"] = 1.0
        n["face"] = "wow"
        n["look"] = (1, 0)
        n["sx"], n["sy"] = squash(t, T_SEE + 0.05, 0.3, -0.15)
        return n
    if t < T_RUN0:
        n["frost"] = 1.0
        n["face"] = "frown"
        n["look"] = (1, 0)
        return n
    if t < T_RUN:
        n["frost"] = 1.0
        n["face"] = "frown"
        n["look"] = (1, 0)
        n["sx"], n["sy"] = 1.1, 0.88
        n["rot"] = -8
        return n
    if t < T_BUMP:
        p = eio(seg(t, T_RUN, T_BUMP))
        n["x"] = lerp(290, 412, p)
        n["y"] = NY - 34 * abs(math.sin(p * math.pi * 4))
        n["rot"] = 10
        n["frost"] = 1.0
        n["face"] = "frown"
        n["look"] = (1, 0)
        n["hands"] = [(n["x"] - 120, n["y"] - 20), (n["x"] + 110, n["y"] - 40)]
        return n
    # bumped: flies into the fireplace glass
    if t < T_SPLAT:
        p = seg(t, T_BUMP, T_SPLAT)
        n["x"], n["y"] = arcp(p, (412, NY), (SCX, 1430), 230)
        n["rot"] = 600 * p
        n["scale"] = lerp(1.0, 0.6, p)
        n["face"] = "wow"
        n["frost"] = 1.0
        n["layer"] = "glass"
        return n
    if t < T_SLIDE1:
        n["layer"] = "glass"
        n["frost"] = 1.0
        n["face"] = "splat"
        k = t - T_SPLAT
        wob = math.exp(-k * 6) * math.sin(k * 30) * 0.12
        if t < T_SLIDE0:
            n["x"], n["y"] = SCX, 1430
            n["sx"], n["sy"] = 1.3 + wob, 1.25 - wob
        else:
            p = ein(seg(t, T_SLIDE0, T_SLIDE1))
            n["x"], n["y"] = SCX, lerp(1430, 1478, p)
            n["sx"], n["sy"] = lerp(1.3, 1.15, p), lerp(1.25, 1.45, p)
        n["scale"] = 0.6
        return n
    if t < T_NDROP:
        p = seg(t, T_SLIDE1, T_NDROP)
        n["x"], n["y"] = arcp(p, (SCX, 1478), (790, NY), 40)
        n["scale"] = lerp(0.6, 1.0, p)
        n["face"] = "dizzy"
        n["frost"] = 1.0
        n["rot"] = 30 * (1 - p)
        n["layer"] = "front"
        return n
    if t < T_NWALK0:
        n["x"] = 790
        n["frost"] = 1.0
        n["sx"], n["sy"] = squash(t, T_NDROP, 0.3, 0.25)
        if t < T_NFROWN:
            n["face"] = "dizzy"
            n["stars"] = True
        elif t < T_NSLY:
            n["face"] = "frown"
            n["look"] = (-1, -0.5)
            n["x"] = 790 + 2 * math.sin(t * 70)
        else:
            n["face"] = "sly"
            n["look"] = (-1, 1)
        return n
    if t < T_GRAB:
        p = seg(t, T_NWALK0, T_NWALK1)
        n["x"] = lerp(790, 812, p)
        n["y"] = NY - 30 * math.sin(math.pi * p)
        n["face"] = "sly"
        n["look"] = (-1, 1)
        n["frost"] = 1.0
        return n
    if t < T_YANK:
        p = seg(t, T_GRAB, T_YANK)
        n["x"] = 812 + 18 * eio(p) + 3 * math.sin(t * 60) * (p > 0.3)
        n["rot"] = 16 * eio(p)
        n["face"] = "strain"
        n["frost"] = 1.0
        rx, _, _ = rug_state(t)
        n["hands"] = [(rx + 250, GROUND - 30), (rx + 262, GROUND - 10)]
        return n
    if t < T_NROLL1:
        p = seg(t, T_YANK, T_NROLL1)
        n["x"] = lerp(830, 940, eout(p))
        n["y"] = NY - 60 * math.sin(math.pi * p)
        n["rot"] = 360 * eout(p)
        n["face"] = "joy" if False else "wow"
        n["frost"] = 1.0
        return n
    if t < T_NHOP0:
        n["x"] = 940
        n["frost"] = 1.0
        n["sx"], n["sy"] = squash(t, T_NROLL1, 0.3, 0.2)
        n["face"] = "wow" if t < T_DOORHIT + 0.2 else "sly"
        n["look"] = (-1, 0)
        return n
    if t < T_NSIT:
        p = seg(t, T_NHOP0, T_NSIT)
        sx_, sy_ = seat_pos_n(cs)
        n["x"], n["y"] = arcp(eio(p), (940, NY), (sx_, sy_), 200)
        n["rot"] = -360 * eio(p)
        n["face"] = "sly"
        n["frost"] = 1.0
        n["layer"] = "seat"
        return n
    if t < T_HIT:
        sx_, sy_ = seat_pos_n(cs)
        n["x"], n["y"] = sx_, sy_
        n["layer"] = "seat"
        n["sx"], n["sy"] = squash(t, T_NSIT, 0.3, 0.22)
        th = eio(seg(t, T_NTHAW0, T_NTHAW1))
        n["frost"] = 1 - th
        n["steam"] = 0.85 * math.sin(math.pi * seg(t, T_NTHAW0, T_NTHAW1 + 0.3))
        n["face"] = "bliss" if t < T_NTHAW0 + 0.4 else "content"
        if t > T_NTHAW0 + 0.4:
            n["hands"] = [(sx_ - 100, sy_ - 100), (sx_ + 100, sy_ - 100)]
        if t > T_DOPEN3:
            n["face"] = "wow"
            n["look"] = (-1, 0)
            n["hands"] = [None, None]
        return n
    # catapulted onto the cord
    if t < T_NLAND:
        p = seg(t, T_HIT, T_NLAND)
        sx_, sy_ = seat_pos_n(chair_state(T_HIT))
        n["x"], n["y"] = arcp(p, (sx_, sy_), (950, NY), 300)
        n["rot"] = 720 * p
        n["face"] = "wow"
        return n
    if t < T_NPICK:
        n["x"] = 950
        n["sx"], n["sy"] = squash(t, T_NLAND, 0.35, 0.3)
        n["face"] = "dizzy"
        n["stars"] = t > T_NLAND + 0.15
        return n
    if t < T_FROST0:
        n["x"] = 950
        n["face"] = "oops" if t > T_GLOOKN + 0.15 else "wow"
        n["look"] = (-1, 0)
        n["hands"] = [(950 - 96, NY - 70), None]
        if t > T_REAL:
            n["face"] = "wow"
            n["sx"], n["sy"] = squash(t, T_REAL + 0.05, 0.3, -0.15)
        return n
    f = eout(seg(t, T_FROST0, T_FROST1))
    n["frost"] = f
    n["face"] = "chatter" if t > T_FROST0 + 0.25 else "wow"
    if t < T_NHOPOUT0:
        n["x"] = 950 + 2 * math.sin(t * 72) * f
        n["hands"] = [(950 - 96, NY - 70), None]
        return n
    if t < T_PLUGIN:
        p = seg(t, T_NHOPOUT0, T_PLUGIN)
        n["x"] = lerp(950, 985, eio(p))
        n["y"] = NY - 50 * math.sin(math.pi * p)
        n["hands"] = [None, (lerp(950 - 96, OUTLET[0] - 2, eio(p)), lerp(NY - 70, OUTLET[1] + 2, eio(p)))]
        return n
    if t < T_HUD0:
        n["x"] = 985
        n["sx"], n["sy"] = squash(t, T_PLUGIN, 0.25, 0.2)
        n["hands"] = [None, (OUTLET[0] - 2, OUTLET[1] + 2)] if t < T_PLUGIN + 0.25 else [None, None]
        n["look"] = (-1, -0.6)
        return n
    if t < T_HUD1:
        p = seg(t, T_HUD0, T_HUD1)
        gx, gy = seat_pos_g(cs)
        n["x"], n["y"] = arcp(eio(p), (985, NY), (gx + 176, 1318), 160)
        n["rot"] = -20 * p
        n["layer"] = "lap"
        return n
    gx, gy = seat_pos_g(cs)
    n["x"], n["y"] = gx + 176 + 2 * math.sin(t * 72), 1318
    n["rot"] = -10
    n["layer"] = "lap"
    n["look"] = (-0.8, 0.6)
    n["hands"] = [(gx + 95, gy - 30), None]
    return n


def plug_state(t):
    """returns (x, y, rot, plugged)."""
    ox, oy = OUTLET
    if t < T_UNPLUG:
        return ox, oy, 0, True
    if t < T_UNPLUG + 0.4:
        p = seg(t, T_UNPLUG, T_UNPLUG + 0.4)
        x, y = arcp(p, (ox, oy), (900, GROUND - 4), 120)
        return x, y, -400 * p, False
    if t < T_NPICK + 0.15:
        return 900, GROUND - 4, -40, False
    if t < T_NHOPOUT0:
        n = n_state(t)
        hx, hy = n["hands"][0] if n["hands"][0] else (900, GROUND)
        return hx, hy - 30, -20, False
    if t < T_PLUGIN:
        n = n_state(t)
        hx, hy = n["hands"][1]
        return hx, hy, lerp(-20, 0, seg(t, T_NHOPOUT0, T_PLUGIN)), False
    return ox, oy, 0, True


def draw_grumpo(ctx, g, t):
    if not g["vis"]:
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    sc = g["scale"]
    o = []
    if sc != 1.0:
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f}) translate({-x:.1f} {-y:.1f})">')
    if g.get("snowball", 0) > 0:
        o.append(snowball_svg(x, y, rot, t, g["look"]))
    else:
        o.append(arms_only(x, y, GR, g["hands"], INK, 12))
        ex = g["ex"] if g["face"] is None else "none"
        o.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, g["steam"], t))
        if g["face"]:
            o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
        o.append(frost_over(x, y, GR, g["frost"], rot, g["sx"], g["sy"], t))
        o.append(snow_coat(x, y, GR, g["coat"], (-22 * GS, 46 * GS), rot, g["sx"], g["sy"]))
        o.append(hands_only(g["hands"], GFILL, 16))
        if g["stars"]:
            o.append(stars_ring(x, y - 110, t, 80))
    if sc != 1.0:
        o.append('</g>')
    return "".join(o)


def snowball_svg(x, y, rot, t, look):
    R = 165
    o = [f'<g transform="translate({x:.1f} {y:.1f})">']
    o.append(f'<circle r="{R}" fill="#ffffff" stroke="#9ec4e0" stroke-width="8"/>')
    o.append(f'<g transform="rotate({rot:.1f})">' + "".join(
        f'<circle cx="{R*0.6*math.cos(k*1.3):.1f}" cy="{R*0.6*math.sin(k*1.3):.1f}" r="{18+6*(k%3):.1f}" fill="#e4f0fa"/>' for k in range(7)) + '</g>')
    # Grumpo's angry eyes peeking + a purple bit
    o.append(f'<ellipse cx="0" cy="-8" rx="92" ry="40" fill="#9466e0" stroke="{OL}" stroke-width="5"/>'
             f'<ellipse cx="-34" cy="-6" rx="17" ry="19" fill="#fff" stroke="{OL}" stroke-width="3"/><ellipse cx="34" cy="-6" rx="17" ry="19" fill="#fff" stroke="{OL}" stroke-width="3"/>'
             f'<circle cx="-28" cy="-2" r="9" fill="{INK}"/><circle cx="40" cy="-2" r="9" fill="{INK}"/>'
             f'<path d="M-66 -40 L -18 -14 M66 -40 L 18 -14" stroke="{INK}" stroke-width="15" stroke-linecap="round"/>')
    o.append('</g>')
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
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    o.append(frost_over(x, y, NR, n["frost"], rot, n["sx"], n["sy"], t))
    o.append(snow_coat(x, y, NR, n["coat"], (-32, 12), rot, n["sx"], n["sy"]))
    o.append(steam_puffs(x, y - NR, t, n["steam"], 0.8))
    o.append(hands_only(n["hands"], NB, 13))
    if n["stars"]:
        o.append(stars_ring(x, y - 100, t, 74))
    if sc != 1.0:
        o.append('</g>')
    return "".join(o)


def reflections(g, n):
    """dim reflections of the characters in the switched-off glass."""
    o = ['<g opacity="0.42">']
    # Grumpo in the chair (left part of the glass), Nibbo near the right
    gx = lerp(SX0, SX1, cl((g["x"] - 300) / 800))
    nx = lerp(SX0, SX1, cl((n["x"] - 300) / 800))
    o.append(f'<path d="M{gx-70:.1f} {SY1} V{SY1-120} Q {gx:.1f} {SY1-170} {gx+70:.1f} {SY1-120} V{SY1}Z" fill="#c8344a"/>')
    o.append(f'<circle cx="{gx:.1f}" cy="{SY1-95:.1f}" r="56" fill="#9466e0"/>'
             f'<circle cx="{gx-18:.1f}" cy="{SY1-90:.1f}" r="10" fill="#fff"/><circle cx="{gx+18:.1f}" cy="{SY1-90:.1f}" r="10" fill="#fff"/>')
    o.append(f'<circle cx="{nx:.1f}" cy="{SY1-55:.1f}" r="46" fill="#ffd23c"/>'
             f'<circle cx="{nx-10:.1f}" cy="{SY1-58:.1f}" r="5" fill="#2a1a10"/><circle cx="{nx+10:.1f}" cy="{SY1-58:.1f}" r="5" fill="#2a1a10"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (450, 1265, 1.38)), (0.8, (470, 1265, 1.37)), (1.7, (500, 1260, 1.37)), (2.25, (500, 1260, 1.38)),
      (2.8, (520, 1265, 1.37)), (3.3, (590, 1265, 1.38)), (3.7, (640, 1260, 1.42)), (4.6, (640, 1265, 1.40)),
      (5.3, (630, 1265, 1.38)), (6.3, (640, 1265, 1.37)), (6.8, (640, 1265, 1.36)), (7.1, (440, 1260, 1.34)), (7.5, (440, 1260, 1.35)),
      (8.2, (600, 1265, 1.36)), (8.9, (560, 1265, 1.38)), (9.2, (460, 1260, 1.34)), (9.7, (560, 1260, 1.32)),
      (10.4, (660, 1265, 1.33)), (11.1, (700, 1265, 1.36)), (11.6, (710, 1270, 1.37)), (12.3, (760, 1315, 1.56)),
      (12.9, (760, 1315, 1.56)), (13.4, (700, 1265, 1.38)), (14.4, (710, 1265, 1.38)), (15.0, (760, 1275, 1.42)),
      (15.5, (680, 1265, 1.38)), (16.2, (640, 1260, 1.42)), (DUR, (620, 1260, 1.37))]
SHAKES = [(0.02, 8, 0.25), (T_DSLAM, 7, 0.2), (T_BUMP, 7, 0.2), (T_SPLAT, 12, 0.3), (T_GSIT, 6, 0.2),
          (T_YANK, 6, 0.25), (T_DOORHIT, 10, 0.3), (T_DSLAM2, 7, 0.2), (T_DOPEN3, 8, 0.25), (T_HIT, 18, 0.4),
          (T_NLAND, 8, 0.25), (T_UNPLUG, 5, 0.15), (T_PLUGIN, 4, 0.15)]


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


def on_level(t):
    """1 = fire on (warm), 0 = off (cold)."""
    return 1 - eio(seg(t, T_OFF, T_OFF + 0.35))


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    cs = chair_state(t)
    onv = on_level(t)
    px, py, prot, plugged = plug_state(t)
    L = [room(t, onv)]
    L.append(fireplace(t, reflections(g, n), plugged, onv))
    # cord + plug
    snag = 0.0
    if T_NLAND - 0.05 <= t < T_UNPLUG + 0.2:
        snag = math.sin(math.pi * seg(t, T_NLAND - 0.05, T_UNPLUG + 0.2))
    L.append(cord_svg(t, px, py + 10, snag))
    L.append(plug_svg(px, py, prot, plugged))
    # Nibbo splatted on the glass (behind the room's front objects)
    if n["layer"] == "glass":
        L.append(draw_nibbo(ctx, n, t))
    # door-level Grumpo (flying out)
    if g["layer"] == "door":
        L.append(draw_grumpo(ctx, g, t))
        # snow gust in front of the doorway
    rx, rrot, rvis = rug_state(t)
    if rvis:
        L.append(rug_svg(rx, GROUND - 14, rrot))
    L.append(chair_back(cs))
    if g["layer"] == "seat":
        L.append(draw_grumpo(ctx, g, t))
    if n["layer"] == "seat":
        L.append(draw_nibbo(ctx, n, t))
    L.append(chair_front(cs))
    if n["layer"] == "lap":
        L.append(draw_nibbo(ctx, n, t))
    for who, st in (("G", g), ("N", n)):
        if st["layer"] == "front":
            sh_x = st["x"]
            L.append(shadow(sh_x, GROUND, 120 if who == "G" else 100, 1.0))
            L.append(draw_grumpo(ctx, g, t) if who == "G" else draw_nibbo(ctx, n, t))

    FX = []
    # blizzard blowing in at the start and whenever the door is open
    k = door_open(t)
    FX.append(blizzard(t, k, DOOR1 - 40, 760, DTOP + 120, GROUND - 40, 22))
    FX.append(speed_lines(g["x"] - 150, g["y"] + 20, 0, 0.8 * (1 - seg(t, 0.4, 0.75))) if t < 0.75 else "")
    FX.append(speed_lines(n["x"] - 130, n["y"] + 20, 0, 0.8 * (1 - seg(t, 0.35, 0.7))) if t < 0.7 else "")
    FX.append(snow_burst(690, GY - 20, seg(t, T_SHAKE0, T_SHAKE0 + 0.7), 1.0, 14, 2))
    FX.append(snow_burst(290, NY - 20, seg(t, T_SHAKE0 + 0.04, T_SHAKE0 + 0.74), 0.8, 12, 3))
    # notice the fire
    FX.append(glint(AX, 1290, seg(t, T_SEE, T_SEE + 0.5), 1.2))
    FX.append(symbol(690, GY - GR - 60, "!", seg(t, T_SEE, T_SEE + 0.55), "#e8453a"))
    FX.append(symbol(290, NY - NR - 60, "!", seg(t, T_SEE + 0.05, T_SEE + 0.6), "#e8453a"))
    FX.append(bolt(330, NY - 10, 650, GY - 8, seg(t, T_GLARE0, T_GLARE1), t))
    FX.append(speed_lines(g["x"] + 140, g["y"], 180, 0.7) if T_RUN <= t < T_BUMP else "")
    FX.append(speed_lines(n["x"] - 120, n["y"], 0, 0.7) if T_RUN <= t < T_BUMP else "")
    FX.append(impact(480, NY - 30, seg(t, T_BUMP, T_BUMP + 0.3)))
    FX.append(impact(SCX, 1430, seg(t, T_SPLAT, T_SPLAT + 0.3), "#ffffff"))
    FX.append(dust(AX, CSEAT_G + 60, seg(t, T_GSIT, T_GSIT + 0.4), 0.7, "#ffe0e4", "#e8a0aa"))
    # thaw drips from Grumpo
    sxg, syg = seat_pos_g(cs)
    for j, t0 in enumerate((T_THAW0 + 0.2, T_THAW0 + 0.55, T_THAW0 + 0.9, T_GSIT2 + 0.3, T_GSIT2 + 0.6)):
        FX.append(drip(sxg + (-40 if j % 2 else 50), syg - 50, seg(t, t0, t0 + 0.5)))
    FX.append(heat_wave(SX0 - 10, 1420, t, 0.9 * onv * (1 if t > 2 else 0)))
    # rug idea + yank
    FX.append(symbol(790, NY - NR - 60, "!", seg(t, T_NSLY, T_NSLY + 0.5), "#ffb020"))
    FX.append(glint(AX + 262, GROUND - 14, seg(t, T_NSLY + 0.1, T_NSLY + 0.5), 0.8))
    if T_YANK <= t < T_YANK + 0.4:
        FX.append(speed_lines(rug_state(t)[0] + 100, GROUND - 14, 0, 0.9))
    if T_SPIN0 <= t < T_SPIN1:
        FX.append(f'<path d="M{AX-240} {GROUND-300} q240 -60 480 0" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="{0.8*(1-seg(t, T_SPIN0, T_SPIN1)):.2f}"/>'
                  f'<path d="M{AX+240} {GROUND-160} q-240 60 -480 0" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round" opacity="{0.8*(1-seg(t, T_SPIN0, T_SPIN1)):.2f}"/>')
    if T_FLING <= t < T_DOORHIT:
        FX.append(speed_lines(g["x"] + 120, g["y"], 180, 0.8))
    FX.append(impact(190, 1390, seg(t, T_DOORHIT, T_DOORHIT + 0.3)))
    FX.append(snow_burst(250, 1500, seg(t, T_DSLAM2, T_DSLAM2 + 0.6), 0.6, 10, 5))
    # snowball smash
    FX.append(impact(350, GROUND - 200, seg(t, T_HIT, T_HIT + 0.35), "#ffffff"))
    FX.append(snow_burst(360, GROUND - 180, seg(t, T_HIT, T_HIT + 0.9), 1.4, 24, 7))
    if T_HIT <= t < T_NLAND:
        FX.append(speed_lines(n["x"] - 110, n["y"], 0, 0.7))
    FX.append(impact(950, GROUND - 20, seg(t, T_NLAND, T_NLAND + 0.3)))
    FX.append(spark(OUTLET[0], OUTLET[1], seg(t, T_UNPLUG, T_UNPLUG + 0.35)))
    # off: question + realisation
    FX.append(symbol(sxg, syg - GR - 60, "?", seg(t, T_GEYE + 0.3, T_GEYE + 1.0), "#ffb020"))
    FX.append(glint(px, py - 20, seg(t, T_NPICK + 0.4, T_NPICK + 0.9), 0.7))
    FX.append(symbol(sxg, syg - GR - 60, "!", seg(t, T_REAL, T_REAL + 0.55), "#e8453a"))
    FX.append(symbol(950, NY - NR - 60, "!", seg(t, T_REAL + 0.05, T_REAL + 0.6), "#e8453a"))
    FX.append(sweat(sxg + 100, syg - 70, seg(t, T_REAL + 0.1, T_REAL + 0.8)))
    FX.append(spark(OUTLET[0], OUTLET[1], seg(t, T_PLUGIN, T_PLUGIN + 0.3)))
    # final: a falling snowflake + icicle tink
    if t > T_LAST - 0.6:
        q = seg(t, T_LAST - 0.6, T_LAST)
        FX.append(f'<circle cx="{sxg + 30 + 10*math.sin(q*8):.1f}" cy="{lerp(1080, syg - GR - 10, q):.1f}" r="9" fill="#ffffff" stroke="#9ec4e0" stroke-width="3" opacity="{1 - seg(t, T_LAST, T_LAST + 0.2):.2f}"/>')
    FX.append(star_twinkle(sxg + 30, syg - GR + 10, seg(t, T_LAST, T_LAST + 0.4)))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    cold = 0.24 * (1 - onv)
    grade = (f'<rect width="{W}" height="{H}" fill="#3a6aa8" opacity="{cold:.3f}"/>' if cold > 0 else
             f'<rect width="{W}" height="{H}" fill="#ff9a3a" opacity="0.05"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'{grade}<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Frozen! Who gets the", "COZY CHAIR?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "door_slam", 0.8, 1.3); sfx(0.0, "wind", 0.9, 1.0); sfx(0.02, "whoosh", 0.8, 0.9)
    sfx(0.05, "squeak_slide", 0.7, 0.8); sfx(0.1, "squeak_slide", 0.6, 1.3)
    sfx(T_DSLAM, "door_slam", 1.1, 1.0); sfx(T_DSLAM + 0.02, "snow_thump", 0.6, 1.2)
    sfx(T_SHAKE0, "shaker", 0.8, 1.0); sfx(T_SHAKE0 + 0.05, "shaker", 0.6, 1.4); sfx(T_SHAKE0 + 0.1, "snow_crunch", 0.6, 1.2)
    sfx(T_SHAKE1, "chatter", 0.9, 1.0); sfx(T_SHAKE1 + 0.05, "chatter", 0.7, 1.4)
    sfx(1.0, "crackle", 0.5, 1.0); sfx(2.5, "crackle", 0.45, 1.1)
    sfx(T_SEE, "shine", 0.8, 1.0); sfx(T_SEE + 0.05, "gasp", 0.6, 0.9); sfx(T_SEE + 0.1, "gasp", 0.5, 1.5)
    sfx(T_GLARE0, "zap", 0.8, 1.0); sfx(T_GLARE0 + 0.05, "suspense", 0.5, 1.2)
    sfx(T_RUN, "zoom", 0.8, 1.0); sfx(T_RUN + 0.02, "zoom", 0.6, 1.4)
    for k in range(5):
        sfx(T_RUN + 0.06 + k * 0.06, "footfall", 0.5, 1.0 + 0.1 * (k % 2))
    sfx(T_BUMP, "boing", 0.9, 0.8); sfx(T_BUMP, "thud", 0.8, 1.1); sfx(T_BUMP + 0.04, "whoosh", 0.8, 1.3)
    sfx(T_SPLAT, "splat", 1.0, 1.1); sfx(T_SPLAT + 0.01, "tink", 0.8, 0.8); sfx(T_SPLAT + 0.02, "bonk", 0.6, 1.2)
    sfx(T_SLIDE0, "squeak_slide", 0.8, 1.5)
    sfx(T_GSIT, "pillow", 1.0, 0.9); sfx(T_GSIT + 0.02, "poof", 0.5, 1.2)
    sfx(T_THAW0, "sizzle", 0.6, 1.2); sfx(T_THAW0 + 0.05, "steam", 0.6, 1.0); sfx(T_THAW0 + 0.3, "cool", 0.7, 0.9)
    sfx(T_THAW0 + 0.4, "drip", 0.6, 1.2); sfx(T_THAW0 + 0.75, "drip", 0.5, 1.4); sfx(T_THAW0 + 1.1, "drip", 0.5, 1.1)
    sfx(T_NDROP, "thud", 0.7, 1.4); sfx(T_NDROP + 0.1, "tweet", 0.4, 1.4)
    sfx(T_NFROWN, "chatter", 0.6, 1.5); sfx(T_NSLY, "sneak", 0.7, 1.2); sfx(T_NSLY + 0.05, "ding", 0.5, 1.5)
    sfx(T_NWALK0, "hop", 0.6, 1.3); sfx(T_GRAB, "rustle", 0.7, 1.1); sfx(T_GRAB + 0.12, "strain", 0.7, 1.5)
    sfx(T_YANK, "whoosh", 1.0, 1.0); sfx(T_YANK, "rip", 0.6, 0.9); sfx(T_YANK + 0.02, "drag", 0.7, 1.4)
    sfx(T_SPIN0 + 0.02, "spin_up", 0.9, 1.0); sfx(T_SPIN0 + 0.05, "gasp", 0.6, 0.85)
    sfx(T_FLING, "whoosh", 0.9, 0.8); sfx(T_FLING + 0.05, "fall_whistle", 0.5, 1.2)
    sfx(T_DOORHIT, "door_slam", 0.9, 1.4); sfx(T_DOORHIT + 0.02, "wind", 0.9, 1.1)
    sfx(T_GOUT, "snow_thump", 0.9, 0.9)
    sfx(T_DSLAM2, "door_slam", 1.1, 1.0); sfx(T_DSLAM2 + 0.05, "snow_thump", 0.5, 1.4)
    sfx(T_NROLL1, "thud", 0.6, 1.4); sfx(T_NROLL1 + 0.5, "laugh", 0.6, 1.5)
    sfx(T_NHOP0, "hop", 0.7, 1.2); sfx(T_NSIT, "pillow", 0.9, 1.2)
    sfx(T_NTHAW0, "sizzle", 0.5, 1.4); sfx(T_NTHAW0 + 0.05, "steam", 0.5, 1.3); sfx(T_NTHAW0 + 0.2, "cool", 0.6, 1.3)
    sfx(T_DOPEN3, "door_slam", 1.1, 0.9); sfx(T_DOPEN3, "wind", 1.0, 0.9); sfx(T_DOPEN3 + 0.03, "rumble", 0.9, 1.1)
    sfx(T_HIT, "snow_thump", 1.2, 0.7); sfx(T_HIT, "crash_bush", 0.6, 1.2); sfx(T_HIT + 0.02, "boing", 0.8, 1.2)
    sfx(T_HIT + 0.05, "whoosh", 0.8, 1.4); sfx(T_HIT + 0.1, "yelp", 0.5, 1.4)
    sfx(T_GSIT2, "pillow", 1.0, 0.85); sfx(T_GSIT2 + 0.1, "sizzle", 0.5, 1.1); sfx(T_GSIT2 + 0.3, "cool", 0.6, 0.85)
    sfx(T_NLAND, "thud", 0.9, 1.3); sfx(T_NLAND + 0.03, "twang", 0.6, 1.1)
    sfx(T_UNPLUG, "pop", 1.0, 1.0); sfx(T_UNPLUG + 0.01, "zap", 0.7, 1.4); sfx(T_UNPLUG + 0.35, "clack", 0.5, 1.2)
    sfx(T_OFF, "power_off", 1.2, 1.0); sfx(T_OFF + 0.3, "wind", 0.5, 1.2)
    sfx(T_GEYE, "creak", 0.4, 1.3); sfx(T_GEYE + 0.3, "suspense", 0.5, 1.0)
    sfx(T_NPICK, "rustle", 0.5, 1.4)
    sfx(T_PUSH0 + 0.3, "rise", 0.4, 0.8)
    sfx(T_GLOOKN, "blip", 0.5, 1.0)
    sfx(T_REAL, "gasp", 0.9, 0.85); sfx(T_REAL + 0.05, "gasp", 0.7, 1.5)
    sfx(T_FROST0, "freeze", 1.1, 1.0); sfx(T_FROST0 + 0.05, "ice_crack", 0.6, 1.3)
    sfx(T_TINKG, "tink", 1.0, 1.0); sfx(T_TINKN, "tink", 0.9, 1.4)
    sfx(T_FROST0 + 0.25, "chatter", 0.9, 0.95); sfx(T_FROST0 + 0.3, "chatter", 0.8, 1.45)
    sfx(T_NHOPOUT0, "hop", 0.6, 1.4); sfx(T_PLUGIN, "click", 0.9, 1.0); sfx(T_PLUGIN + 0.02, "zap", 0.5, 1.6)
    sfx(T_ON, "beep", 0.6, 1.0); sfx(T_ON + 0.25, "tick_tock", 0.4, 1.2)
    sfx(T_HUD0, "hop", 0.6, 1.3); sfx(T_HUD1, "pillow", 0.7, 1.3)
    sfx(T_HUD1 + 0.1, "chatter", 0.9, 1.0); sfx(T_HUD1 + 0.15, "chatter", 0.8, 1.5)
    sfx(T_HUD1 + 1.0, "wind", 0.5, 1.3); sfx(T_HUD1 + 1.1, "chatter", 0.7, 1.1)
    sfx(T_LAST, "tink", 1.0, 1.6)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
