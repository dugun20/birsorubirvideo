"""Grumpo & Nibbo — Episode 77: Finders Keepers — the free $20 bill (bank ATM sidewalk at dusk, 60 fps).

Front view of a bank facade at dusk: sandstone wall, a through-the-wall ATM, a closed dark window, a street
lamp; the sidewalk in front, the curb, and a storm-drain grate in the gutter. Below it, a cut-away of the
drain chamber: a RACCOON sits on a crate in the sewer, holding a fishing line that runs up through the grate
to a single $20 bill lying on the sidewalk. The viewer sees the trap from frame 1 — the characters don't.
1 thing, 2 people. Structure I (viewer knows). Ending: a third party wins (the raccoon).
  0. Both roll in, spot the bill, dive -> the bill zips away, heads BONK in mid-air. Suspicious glares.
  1. Grumpo hip-checks Nibbo away and SITS on the bill, smug whistle. Two tugs fail... a mighty yank rips it
     out: friction-hot bottom, Grumpo hops around smoking. The raccoon recoils into the sewer water.
  2. Nibbo zips in and hugs the bill -> the next yank drags him face-first onto the grate: his face bulges
     through the bars, nose to nose with the raccoon (boop).
  3. Grumpo snatches the bill, holds it up... and sees the line. Follows it down: the raccoon waves bye-bye.
  4. Tug of war: Grumpo (+ Nibbo hugging his back) vs the raccoon, whose tail is wrapped round a pipe.
     The raccoon looks at us and simply lets go: both fly back into the ATM (error, a receipt prints onto
     Grumpo's head). The bill flutters down; both reach for it and grab each other's hands instead. Awkward.
  5. The bill drifts into the grate; the raccoon kisses it and adds it to a whole hoard of loot. He ties a
     NEW bill and pokes it up onto the sidewalk. They see it, glare, dive... yank: belly-flop on nothing.
     Raccoon wink.
Hook: "Finders keepers:" / "FREE $20 BILL!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 21.9
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

WALL_BOT = 1480.0
GROUND = 1690.0
GY = GROUND - GR + 4
NY = GROUND - NR + 4
CURB_TOP, CURB_FACE, ROAD, SLAB_BOT = 1745.0, 1768.0, 1800.0, 1830.0
GRX, GRW = 560.0, 230.0
CH_X0, CH_X1, CH_BOT = 380.0, 880.0, 2330.0
WATER_Y = 2135.0
CRATE_TOP = 2040.0
RX = 560.0
RY = CRATE_TOP - 58            # raccoon centre sitting on the crate
PILE = (735.0, 2030.0)         # loot pile on the right ledge
ATM = (430.0, 1150.0, 190.0)   # centre x, top y, width
B0 = (560.0, 1600.0)
B1 = (560.0, 1662.0)
B2 = (560.0, 1738.0)
GWALL = (520.0, 1444.0)
NWALL = (250.0, 1452.0)

# ---------------------------------------------------------------- timeline
T_SPOT, T_EXCL = 0.32, 0.48
T_DIVE0, T_YANK1, T_BONK, T_FALL1 = 0.78, 1.1, 1.28, 1.62
T_Q, T_SUS = 2.2, 2.5
T_HIP0, T_HIP, T_SIT, T_NLAND = 2.85, 3.05, 3.38, 3.45
T_TUG_A, T_TUG_B = 3.75, 4.15
T_RIP, T_HOT, T_HOP_END = 4.7, 4.86, 5.9
T_RSPLASH, T_RUP0, T_RUP1 = 4.95, 5.25, 6.2
T_NSEE, T_NZIP0, T_NGRAB = 5.45, 5.6, 5.95
T_YANK3, T_SMUSH = 6.7, 6.98
T_RSTR0, T_BLINK, T_BOOP = 7.3, 7.7, 8.0
T_GWALK0, T_GSNATCH, T_NPEEL = 8.05, 8.45, 8.8
T_NPOINT, T_GSEE, T_FOL0, T_FOL1 = 9.3, 9.5, 9.7, 10.3
T_WAVE0, T_WAVE1, T_GRED = 10.2, 10.9, 10.6
T_TUG0, T_RUP, T_TAIL, T_NRUN, T_NJOIN = 11.0, 11.15, 11.35, 11.85, 12.05
T_GLANCE, T_LETGO, T_CRASH, T_ERR = 12.8, 13.2, 13.75, 13.85
T_RCPT0, T_RCPT1 = 14.1, 14.65
T_BTOP = 14.0
T_REACH, T_CLASP, T_AWK, T_LETH = 15.75, 16.15, 16.4, 16.9
T_SLOT, T_CATCH, T_KISS0, T_KISS1 = 17.2, 17.35, 17.5, 17.95
T_STASH, T_GRABNEW, T_TIE0, T_TIE1, T_PUSH, T_LAND = 18.3, 18.65, 18.75, 19.05, 19.2, 19.7
T_NOTICE2, T_LOOK2, T_DIVE2, T_YANK4, T_FLOP, T_GONE, T_WINK = 19.95, 20.2, 20.55, 20.72, 20.98, 21.02, 21.25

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


def hop(t, t0, t1, h):
    p = seg(t, t0, t1)
    return 4 * h * p * (1 - p)


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def rot_pt(x, y, cx, cy, ang):
    a = math.radians(ang)
    dx, dy = x - cx, y - cy
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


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


def path_pts(t, keys):
    """piecewise eased interpolation through (time, (x, y)) keys."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return lerp(a[0], b[0], p), lerp(a[1], b[1], p)
    return keys[-1][1]


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#0c0a1e" stop-opacity="0"/><stop offset="1" stop-color="#0c0a1e" stop-opacity="0.45"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c79a6c"/><stop offset="1" stop-color="#e2bd8a"/></linearGradient>'
    '<linearGradient id="walkg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a7a3b4"/><stop offset="1" stop-color="#c9c5d2"/></linearGradient>'
    '<linearGradient id="soilg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a5236"/><stop offset="1" stop-color="#4e3322"/></linearGradient>'
    '<linearGradient id="chg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3c4256"/><stop offset="1" stop-color="#23283a"/></linearGradient>'
    '<linearGradient id="sewg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fa39a" stop-opacity="0.95"/><stop offset="1" stop-color="#1f5a5e"/></linearGradient>'
    '<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1b0" stop-opacity="0.34"/><stop offset="1" stop-color="#fff1b0" stop-opacity="0"/></linearGradient>'
    '<radialGradient id="lampg" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#fff3c0" stop-opacity="0.8"/><stop offset="0.45" stop-color="#ffd27a" stop-opacity="0.25"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="scrg" cx="0.5" cy="0.4" r="0.7"><stop offset="0" stop-color="#bff2ff"/><stop offset="1" stop-color="#4ab4e6"/></radialGradient>'
    '<linearGradient id="skyg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b3a7a"/><stop offset="1" stop-color="#e88a6a"/></linearGradient>'
)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = INK
    base = mix_hex("#9466e0", "#ff6a52", red)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed_happy = f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    closed_calm = f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    squeeze = f'<path d="M-58 4 l30 12 l-30 12 M58 4 l-30 12 l30 12" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_angry = f'<path d="M-74 -36 L -18 -10 M74 -36 L 18 -10" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
    eyes_w = (f'<ellipse cx="-38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
              f'<circle cx="{-36+lx*8:.1f}" cy="{18+ly*8:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{18+ly*8:.1f}" r="8" fill="{ink}"/>')
    blush = '<ellipse cx="-70" cy="58" rx="22" ry="11" fill="#ff7fa0" opacity="0.65"/><ellipse cx="70" cy="58" rx="22" ry="11" fill="#ff7fa0" opacity="0.65"/>'
    if kind == "dizzy":
        o.append(cover + f'<path d="M-54 0 l32 32 M-22 0 l-32 32 M22 0 l32 32 M54 0 l-32 32" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 + brows_up + f'<path d="M-30 74 q10 -12 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "whistle":       # smug, eyes closed, little O mouth
        o.append(cover + closed_calm + brows_flat + f'<ellipse cx="18" cy="70" rx="10" ry="10" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "ouch":
        o.append(cover + squeeze + brows_up + f'<path d="M-30 58 q30 -16 60 0 q-6 40 -30 40 q-24 0 -30 -40z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 '<path d="M-16 86 q16 10 32 0" fill="#ff7a9a"/>')
    elif kind == "strain":
        o.append(cover + squeeze + brows_angry + f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "laugh":
        o.append(cover + closed_happy + brows_up + f'<path d="M-36 60 q36 50 72 0z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-20 84 q20 12 40 0" fill="#ff7a9a"/>')
    elif kind == "joy":
        o.append(cover + closed_happy + brows_up + f'<path d="M-34 58 q34 40 68 0z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>')
    elif kind == "awkward":
        o.append(eyes_w + brows_up + blush + f'<path d="M-30 76 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "flat":          # face-plant squashed: eyes squeezed
        o.append(cover + squeeze + brows_up + f'<path d="M-24 74 h48" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "hope":          # eyes up, small smile
        o.append(eyes_w + brows_up + f'<path d="M-24 66 q24 16 48 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    big = (f'<ellipse cx="{-14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="7" ry="11" fill="{d}"/>'
           f'<circle cx="{-12+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="2.5" fill="#fff"/>')
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    blush = ('<ellipse cx="-27" cy="10" rx="10" ry="6" fill="#ff5a7a" opacity="0.8"/>'
             '<ellipse cx="27" cy="10" rx="10" ry="6" fill="#ff5a7a" opacity="0.8"/>')
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    squeeze = f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    up_b = f'<path d="M-24 -20 q7 -5 14 -2 M24 -20 q-7 -5 -14 -2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sulk":          # pout: puffed cheeks, eyes side
        o.append(eyes + det_b + '<circle cx="-24" cy="12" r="10" fill="#ffe27a" stroke="#3d2a12" stroke-width="2.5"/><circle cx="24" cy="12" r="10" fill="#ffe27a" stroke="#3d2a12" stroke-width="2.5"/>'
                 + f'<path d="M-6 18 q6 -4 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "hug":
        o.append(closed + blush + f'<path d="M-10 10 q10 12 20 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "squish":
        o.append(squeeze + cheeks + f'<ellipse cx="0" cy="17" rx="8" ry="6" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "wow":
        o.append(big + cheeks + f'<ellipse cx="0" cy="20" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "laugh":
        o.append(closed + cheeks + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "awkward":
        o.append(eyes + blush + up_b + f'<path d="M-12 16 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(squeeze + det_b + cheeks + f'<path d="M-10 16 h20" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "hope":
        o.append(big + up_b + cheeks + f'<path d="M-8 13 q8 7 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "flat":
        o.append(squeeze + up_b + f'<path d="M-8 16 h16" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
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


def dust(x, y, p, s=1.0, col="#e8e4ee", st="#9a96aa"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(18 + 22*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def heart(x, y, s, op, col="#ff5a7a", st=OL):
    if op <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            f'<path d="M0 14 C -30 -8 -26 -30 -12 -30 C -4 -30 0 -22 0 -18 C 0 -22 4 -30 12 -30 C 26 -30 30 -8 0 14Z" fill="{col}" stroke="{st}" stroke-width="4" stroke-linejoin="round"/></g>')


def note(x, y, op, s=1.0):
    if op <= 0:
        return ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" opacity="{op:.2f}">'
            f'<path d="M0 0 V-44 L26 -52 V-10" fill="none" stroke="{OL}" stroke-width="11" stroke-linejoin="round"/>'
            f'<path d="M0 0 V-44 L26 -52 V-10" fill="none" stroke="#ffffff" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="-8" cy="0" rx="12" ry="9" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="18" cy="-10" rx="12" ry="9" fill="#ffffff" stroke="{OL}" stroke-width="5"/></g>')


def steam_puffs(x, y, t, amt, seed=1):
    if amt <= 0:
        return ""
    o = []
    for k in range(4):
        q = (t * 2.4 + k / 4) % 1
        px = x + (k - 1.5) * 30 + 12 * math.sin(q * 6 + k)
        py = y - q * 110
        o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{12 + 20*q:.1f}" fill="#eeeeee" stroke="#a8a8b4" stroke-width="3" opacity="{amt*(1-q)*0.9:.2f}"/>')
    return "".join(o)


def splash_fx(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(7):
        a = math.radians(200 + k * 23)
        d = 30 + 120 * eout(p)
        hx = x + d * math.cos(a) * s
        hy = y + d * math.sin(a) * s + 160 * p * p
        o.append(f'<path d="M{hx:.1f} {hy-14:.1f} q10 10 0 20 q-10 -10 0 -20z" fill="#9fe6dc" stroke="#1f5a5e" stroke-width="3" opacity="{1-p:.2f}"/>')
    o.append(f'<ellipse cx="{x:.1f}" cy="{y+4:.1f}" rx="{(40+90*p)*s:.1f}" ry="{(10+14*p)*s:.1f}" fill="none" stroke="#bff3ea" stroke-width="5" opacity="{1-p:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- scenery
def facade(t):
    o = [f'<rect x="-900" y="-800" width="2900" height="{WALL_BOT+800}" fill="url(#wallg)"/>']
    # stone blocks
    for row, y in enumerate(range(-780, int(WALL_BOT), 70)):
        o.append(f'<path d="M-900 {y} H2000" stroke="#b5875c" stroke-width="4" opacity="0.55"/>')
        off = 0 if row % 2 else 70
        for x in range(-900 + off, 2000, 140):
            o.append(f'<path d="M{x} {y} v70" stroke="#b5875c" stroke-width="4" opacity="0.45"/>')
    # pilasters
    for px in (110.0, 780.0, 1080.0):
        o.append(f'<rect x="{px-40}" y="-800" width="80" height="{WALL_BOT+800}" fill="#ecd2a6" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{px-28}" y="-800" width="12" height="{WALL_BOT+800}" fill="#fff2d6" opacity="0.6"/>'
                 f'<rect x="{px-52}" y="{WALL_BOT-60}" width="104" height="60" fill="#d9b88a" stroke="{OL}" stroke-width="5"/>')
    # closed bank window (right)
    wx0, wx1, wy0, wy1 = 830.0, 1040.0, 1000.0, 1360.0
    o.append(f'<path d="M{wx0-18} {wy1+18} V{wy0+70} Q {(wx0+wx1)/2} {wy0-80} {wx1+18} {wy0+70} V{wy1+18}Z" fill="#ecd2a6" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{wx0} {wy1} V{wy0+70} Q {(wx0+wx1)/2} {wy0-56} {wx1} {wy0+70} V{wy1}Z" fill="#26305a"/>')
    for k in range(9):
        yy = wy0 + 40 + k * 36
        o.append(f'<path d="M{wx0+4} {yy} H{wx1-4}" stroke="#3b4a80" stroke-width="10"/>')
    o.append(f'<path d="M{wx0} {wy1} V{wy0+70} Q {(wx0+wx1)/2} {wy0-56} {wx1} {wy0+70} V{wy1}Z" fill="none" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{wx0-30}" y="{wy1+14}" width="{wx1-wx0+60}" height="22" rx="4" fill="#d9b88a" stroke="{OL}" stroke-width="5"/>')
    # bank emblem: coin with $ (icon) above the ATM
    ax, ay, aw = ATM
    o.append(f'<g transform="translate({ax} {ay-120})"><circle r="56" fill="#ffd23a" stroke="{OL}" stroke-width="6"/><circle r="42" fill="none" stroke="#c78a10" stroke-width="5"/>'
             f'<text x="0" y="22" font-family="DejaVu Sans" font-weight="bold" font-size="64" text-anchor="middle" fill="#8a5a08">$</text>'
             '<ellipse cx="-20" cy="-26" rx="12" ry="6" fill="#fff" opacity="0.6" transform="rotate(-30 -20 -26)"/></g>')
    # street lamp (left, behind)
    lx = 230.0
    o.append(f'<circle cx="{lx}" cy="960" r="260" fill="url(#lampg)"/>'
             f'<rect x="{lx-9}" y="980" width="18" height="{WALL_BOT+120-980}" fill="#3a3550" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M{lx-40} 990 h80 l-14 -46 h-52z" fill="#3a3550" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<ellipse cx="{lx}" cy="994" rx="34" ry="12" fill="#fff3c0"/>'
             f'<rect x="{lx-26}" y="{WALL_BOT+90}" width="52" height="34" rx="6" fill="#3a3550" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def atm_svg(t):
    ax, ay, aw = ATM
    x0, x1 = ax - aw / 2, ax + aw / 2
    o = []
    # surround
    o.append(f'<rect x="{x0-26}" y="{ay-24}" width="{aw+52}" height="{WALL_BOT-ay+24}" rx="10" fill="#3d4256" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{x0}" y="{ay}" width="{aw}" height="{WALL_BOT-ay}" rx="8" fill="#6f7c9c" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{x0+8}" y="{ay+6}" width="16" height="{WALL_BOT-ay-12}" rx="5" fill="#9aa6c4" opacity="0.6"/>')
    # canopy
    o.append(f'<path d="M{x0-36} {ay-24} h{aw+72} l-16 -30 h{-aw-40}z" fill="#2c3146" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # screen
    sx0, sy0, sw, sh = x0 + 28, ay + 30, aw - 56, 96
    err = T_ERR <= t < T_ERR + 1.6
    flick = err and (int((t - T_ERR) * 8) % 2 == 0)
    o.append(f'<rect x="{sx0-8}" y="{sy0-8}" width="{sw+16}" height="{sh+16}" rx="8" fill="#22263a" stroke="{OL}" stroke-width="4"/>')
    if err:
        o.append(f'<rect x="{sx0}" y="{sy0}" width="{sw}" height="{sh}" rx="4" fill="{"#ff5a5a" if flick else "#c81e2e"}"/>'
                 f'<path d="M{sx0+sw/2-26} {sy0+sh/2-26} l52 52 M{sx0+sw/2+26} {sy0+sh/2-26} l-52 52" stroke="#ffffff" stroke-width="14" stroke-linecap="round"/>')
    else:
        o.append(f'<rect x="{sx0}" y="{sy0}" width="{sw}" height="{sh}" rx="4" fill="url(#scrg)"/>')
        # card icon + coin icon
        o.append(f'<rect x="{sx0+16}" y="{sy0+28}" width="52" height="36" rx="6" fill="#ffffff" stroke="#1f5a8a" stroke-width="4"/><rect x="{sx0+16}" y="{sy0+36}" width="52" height="8" fill="#1f5a8a"/>'
                 f'<circle cx="{sx0+sw-40}" cy="{sy0+46}" r="20" fill="#ffd23a" stroke="#8a5a08" stroke-width="4"/>'
                 f'<path d="M{sx0+sw-88} {sy0+46} l14 0 m-6 -8 l8 8 l-8 8" stroke="#1f5a8a" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<rect x="{sx0}" y="{sy0}" width="{sw}" height="{sh*0.35:.0f}" rx="4" fill="#ffffff" opacity="0.18"/>')
    # keypad + slots
    ky = sy0 + sh + 26
    for r_ in range(4):
        for c_ in range(3):
            col = "#e8e8f0"
            if c_ == 2 and r_ == 3:
                col = "#5fd36a"
            elif c_ == 2 and r_ == 2:
                col = "#ff6a6a"
            o.append(f'<rect x="{x0+34+c_*30}" y="{ky+r_*22}" width="24" height="16" rx="4" fill="{col}" stroke="{OL}" stroke-width="3"/>')
    # card slot + receipt slot
    o.append(f'<rect x="{x1-58}" y="{ky}" width="34" height="10" rx="3" fill="#111" stroke="{OL}" stroke-width="3"/>'
             f'<circle cx="{x1-41}" cy="{ky+22}" r="4" fill="#5fd36a"/>'
             f'<rect x="{x1-62}" y="{ky+48}" width="42" height="8" rx="3" fill="#111" stroke="{OL}" stroke-width="3"/>')
    # cash dispenser
    o.append(f'<rect x="{x0+30}" y="{ky+100}" width="{aw-60}" height="22" rx="6" fill="#151520" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{x0+40}" y="{ky+108}" width="{aw-80}" height="5" rx="2" fill="#5fd36a" opacity="0.8"/>')
    return "".join(o)


def receipt_svg(t, gpos):
    """receipt prints from the ATM receipt slot, then drops onto Grumpo's head."""
    if t < T_RCPT0:
        return ""
    ax, ay, aw = ATM
    x1 = ax + aw / 2
    sx_, sy_ = x1 - 41, ay + 30 + 96 + 26 + 56
    if t < T_RCPT1:
        L = 150 * eout(seg(t, T_RCPT0, T_RCPT1 - 0.12))
        cur = 26 * math.sin(L / 40)
        return (f'<path d="M{sx_-16} {sy_} h32 l{cur*0.3:.1f} {L:.1f} h-32z" fill="#ffffff" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                + "".join(f'<path d="M{sx_-10+cur*0.3*(k*20+20)/max(L,1):.1f} {sy_+k*20+20} h20" stroke="#9a9ab0" stroke-width="3"/>' for k in range(int(L // 20)) if k * 20 + 20 < L))
    # draped on Grumpo's head
    gx, gy, grot = gpos
    hx, hy = rot_pt(gx - 10, gy - GR + 6, gx, gy, grot)
    p = eout(seg(t, T_RCPT1, T_RCPT1 + 0.25))
    yy = lerp(sy_ + 80, hy, p)
    xx = lerp(sx_, hx, p)
    d = "M-70 34 Q -64 -26 0 -28 Q 62 -26 70 30 Q 76 70 58 104"
    return (f'<g transform="translate({xx:.1f} {yy:.1f}) rotate({grot*0.6:.1f})">'
            f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="36" stroke-linecap="butt"/>'
            f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="27" stroke-linecap="butt"/>'
            f'<path d="{d}" fill="none" stroke="#9a9ab0" stroke-width="4" stroke-dasharray="14 12"/></g>')


def sidewalk(t):
    o = [f'<rect x="-900" y="{WALL_BOT}" width="2900" height="{CURB_TOP-WALL_BOT}" fill="url(#walkg)"/>',
         f'<rect x="-900" y="{WALL_BOT}" width="2900" height="10" fill="{OL}" opacity="0.35"/>']
    # paving joints (front view perspective)
    for k in range(-14, 30):
        x = k * 110
        o.append(f'<path d="M{x} {WALL_BOT} L{(x-560)*1.25+560:.0f} {CURB_TOP}" stroke="#8f8b9e" stroke-width="4" opacity="0.6"/>')
    for y in (1560.0, 1650.0):
        o.append(f'<path d="M-900 {y} H2000" stroke="#8f8b9e" stroke-width="4" opacity="0.55"/>')
    # a crack + gum dot detail
    o.append('<path d="M880 1600 l20 14 l-8 16 l24 18" fill="none" stroke="#7a768a" stroke-width="3"/>'
             '<ellipse cx="250" cy="1712" rx="9" ry="4" fill="#ff8fb0" opacity="0.7"/>')
    # planter with shrub on the right (back)
    px = 1010.0
    o.append(f'<rect x="{px-70}" y="{WALL_BOT-20}" width="140" height="80" rx="8" fill="#a85a3a" stroke="{OL}" stroke-width="5"/>'
             f'<g stroke="{OL}" stroke-width="5"><circle cx="{px-40}" cy="{WALL_BOT-50}" r="44" fill="#4f9e4c"/><circle cx="{px+36}" cy="{WALL_BOT-56}" r="48" fill="#4f9e4c"/><circle cx="{px}" cy="{WALL_BOT-96}" r="50" fill="#4f9e4c"/></g>'
             f'<circle cx="{px-40}" cy="{WALL_BOT-50}" r="41" fill="#4f9e4c"/><circle cx="{px+36}" cy="{WALL_BOT-56}" r="45" fill="#4f9e4c"/><circle cx="{px}" cy="{WALL_BOT-96}" r="47" fill="#4f9e4c"/>'
             f'<circle cx="{px-12}" cy="{WALL_BOT-116}" r="18" fill="#6dbb5f"/><circle cx="{px+44}" cy="{WALL_BOT-70}" r="12" fill="#6dbb5f"/>')
    # lamp light pool on the pavement
    o.append(f'<ellipse cx="230" cy="1620" rx="260" ry="60" fill="#fff1b0" opacity="0.16"/>')
    return "".join(o)


def curb_and_road():
    o = []
    o.append(f'<rect x="-900" y="{CURB_TOP}" width="2900" height="{CURB_FACE-CURB_TOP}" fill="#e2dfea" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-900" y="{CURB_FACE}" width="2900" height="{ROAD-CURB_FACE}" fill="#9a97a8" stroke="{OL}" stroke-width="5"/>')
    # road / gutter slab (cut)
    o.append(f'<rect x="-900" y="{ROAD}" width="2900" height="{SLAB_BOT-ROAD}" fill="#3a3a48" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-900 {ROAD+8} H2000" stroke="#555566" stroke-width="4"/>')
    # grate (iron bars with slots) — cut through
    x0 = GRX - GRW / 2
    o.append(f'<rect x="{x0-8}" y="{ROAD-4}" width="{GRW+16}" height="{SLAB_BOT-ROAD+8}" rx="4" fill="#2a2d38" stroke="{OL}" stroke-width="5"/>')
    n = 9
    gap = GRW / n
    for k in range(n):
        bx = x0 + k * gap + gap * 0.18
        o.append(f'<rect x="{bx:.1f}" y="{ROAD}" width="{gap*0.64:.1f}" height="{SLAB_BOT-ROAD}" fill="#5a6070" stroke="{OL}" stroke-width="3"/>'
                 f'<rect x="{bx+3:.1f}" y="{ROAD+3}" width="{gap*0.2:.1f}" height="8" fill="#8a90a0"/>')
    return "".join(o)


def slots():
    x0 = GRX - GRW / 2
    n = 9
    gap = GRW / n
    return [x0 + k * gap + gap * 0.82 + gap * 0.18 for k in range(n - 1)]   # slot centres (approx)


def section(t):
    """soil cut + drain chamber + sewer water + crate + loot pile."""
    o = [f'<rect x="-900" y="{SLAB_BOT}" width="2900" height="900" fill="url(#soilg)"/>']
    rnd = random.Random(9)
    for k in range(60):
        x, y = rnd.uniform(-300, 1400), rnd.uniform(SLAB_BOT + 30, 2650)
        if CH_X0 - 20 < x < CH_X1 + 20 and y < CH_BOT + 20:
            continue
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(8,20):.0f}" ry="{rnd.uniform(5,11):.0f}" fill="#5e3e2a" opacity="0.8"/>')
    for (x, y, rx, ry) in [(180, 2000, 50, 30), (1000, 2180, 60, 34), (240, 2300, 36, 22), (950, 1930, 34, 20)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    # roots
    o.append('<path d="M150 1840 q-20 60 10 110 q20 40 -10 80" fill="none" stroke="#3e2818" stroke-width="7" stroke-linecap="round"/>'
             '<path d="M1010 1840 q30 40 0 90" fill="none" stroke="#3e2818" stroke-width="6" stroke-linecap="round"/>')
    # chamber concrete walls
    o.append(f'<rect x="{CH_X0-30}" y="{SLAB_BOT}" width="{CH_X1-CH_X0+60}" height="{CH_BOT-SLAB_BOT+30}" fill="#7d8296" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{CH_X0}" y="{SLAB_BOT}" width="{CH_X1-CH_X0}" height="{CH_BOT-SLAB_BOT}" fill="url(#chg)"/>')
    for y in range(int(SLAB_BOT) + 60, int(CH_BOT), 80):
        o.append(f'<path d="M{CH_X0} {y} H{CH_X1}" stroke="#4a5068" stroke-width="3" opacity="0.6"/>')
    # light beams from the grate slots
    for sx_ in slots():
        o.append(f'<path d="M{sx_-6:.1f} {SLAB_BOT} L{sx_+6:.1f} {SLAB_BOT} L{sx_+40:.1f} {WATER_Y} L{sx_+10:.1f} {WATER_Y}Z" fill="url(#beam)"/>')
    # ladder rungs on the left wall
    for k in range(5):
        y = SLAB_BOT + 50 + k * 56
        o.append(f'<path d="M{CH_X0} {y} h46 v-18" fill="none" stroke="{OL}" stroke-width="11" stroke-linecap="round"/>'
                 f'<path d="M{CH_X0} {y} h46 v-18" fill="none" stroke="#9aa0b4" stroke-width="5" stroke-linecap="round"/>')
    # pipe outlet (left wall) with trickle
    o.append(f'<circle cx="{CH_X0+8}" cy="{WATER_Y-70}" r="42" fill="#2a2d38" stroke="{OL}" stroke-width="6"/><circle cx="{CH_X0+8}" cy="{WATER_Y-70}" r="30" fill="#14161f"/>'
             f'<path d="M{CH_X0+30} {WATER_Y-50} q14 20 10 52" fill="none" stroke="#7ad0c4" stroke-width="10" stroke-dasharray="14 10" stroke-dashoffset="{-t*120:.0f}" stroke-linecap="round"/>')
    # right ledge with loot pile
    lx0 = PILE[0] - 110
    o.append(f'<rect x="{lx0}" y="{PILE[1]}" width="{CH_X1-lx0}" height="40" fill="#8a8fa4" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{lx0}" y="{PILE[1]+40}" width="{CH_X1-lx0}" height="{WATER_Y-PILE[1]-40}" fill="#4a5068" stroke="{OL}" stroke-width="5"/>')
    o.append(loot_pile(t))
    # sewer water
    wave = " ".join(f"L{x} {WATER_Y + 6*math.sin(x/36 + t*3.2):.1f}" for x in range(int(CH_X0), int(CH_X1) + 1, 14))
    o.append(f'<path d="M{CH_X0} {CH_BOT} L{CH_X0} {WATER_Y} {wave} L{CH_X1} {CH_BOT}Z" fill="url(#sewg)"/>'
             f'<path d="M{CH_X0} {WATER_Y} {wave}" fill="none" stroke="#bff3ea" stroke-width="6" stroke-linecap="round"/>')
    for k in range(6):
        x = CH_X0 + ((60 + k * 90 + t * 70) % (CH_X1 - CH_X0))
        y = WATER_Y + 50 + (k % 3) * 50
        o.append(f'<path d="M{x:.0f} {y:.0f} q24 -8 48 0" fill="none" stroke="#9fe6dc" stroke-width="4" stroke-linecap="round" opacity="0.5"/>')
    # floating rubber duck (detail)
    dx = CH_X0 + 60 + 10 * math.sin(t * 1.3)
    dy = WATER_Y - 4 + 4 * math.sin(t * 2.6)
    o.append(f'<g transform="translate({dx:.1f} {dy:.1f})"><ellipse cx="0" cy="0" rx="22" ry="14" fill="#ffd23a" stroke="{OL}" stroke-width="4"/><circle cx="12" cy="-16" r="11" fill="#ffd23a" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M21 -16 l10 3 l-10 3z" fill="#ff8a1a" stroke="{OL}" stroke-width="2"/><circle cx="14" cy="-19" r="2.5" fill="{OL}"/></g>')
    return "".join(o)


def crate_svg():
    x0, x1 = RX - 62, RX + 62
    y0, y1 = CRATE_TOP, WATER_Y + 30
    return (f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="5" fill="#b07a45" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x0} {y0+30} H{x1} M{x0} {y0+62} H{x1} M{x0+8} {y0+4} L{x1-8} {y1-4}" stroke="#7a4d2a" stroke-width="5"/>'
            f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="10" fill="#d49a5a" opacity="0.8"/>')


def bill_svg(x, y, rot=0.0, sx=1.0, sy=1.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">'
            f'<rect x="-46" y="-22" width="92" height="44" rx="5" fill="#8fd18a" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-38" y="-15" width="76" height="30" rx="3" fill="none" stroke="#3f8a4a" stroke-width="3"/>'
            f'<ellipse cx="0" cy="0" rx="15" ry="12" fill="#c8ecc0" stroke="#3f8a4a" stroke-width="3"/>'
            f'<text x="0" y="6" font-family="DejaVu Sans" font-weight="bold" font-size="16" text-anchor="middle" fill="#2f6a3a">$</text>'
            f'<text x="-28" y="-3" font-family="DejaVu Sans" font-weight="bold" font-size="11" text-anchor="middle" fill="#2f6a3a">20</text>'
            f'<text x="28" y="12" font-family="DejaVu Sans" font-weight="bold" font-size="11" text-anchor="middle" fill="#2f6a3a">20</text></g>')


def loot_pile(t):
    x, y = PILE
    o = []
    # stacked bills, coins, wallet, watch, phone
    o.append(f'<rect x="{x-80}" y="{y-56}" width="64" height="56" rx="8" fill="#8a5a3a" stroke="{OL}" stroke-width="5"/><path d="M{x-80} {y-36} h64" stroke="#5a3a20" stroke-width="4"/>'
             f'<circle cx="{x-30}" cy="{y-28}" r="5" fill="#ffd23a" stroke="{OL}" stroke-width="2"/>')
    o.append(f'<rect x="{x+40}" y="{y-70}" width="40" height="66" rx="8" fill="#26283a" stroke="{OL}" stroke-width="5"/><rect x="{x+46}" y="{y-62}" width="28" height="44" rx="3" fill="#6fd0ff"/>')
    for k in range(4):
        o.append(bill_svg(x - 10 + (k % 2) * 6, y - 14 - k * 13, -4 + 6 * (k % 2), 1, 0.45, 0.95))
    n_extra = 1 if t >= T_STASH else 0
    if t >= T_STASH:
        p = eout(seg(t, T_STASH, T_STASH + 0.2))
        o.append(bill_svg(x - 6, y - 14 - 4 * 13 - 6 * p, 3, 1, 0.45, 0.95))
    if T_STASH <= t < T_GRABNEW:
        pass
    for k, (cx, cy) in enumerate([(-50, -8), (-30, -6), (8, -6), (30, -8), (-40, -20), (20, -20), (0, -30)]):
        o.append(f'<ellipse cx="{x+cx}" cy="{y+cy}" rx="15" ry="7" fill="#ffd23a" stroke="#8a5a08" stroke-width="3"/>')
    # gold watch
    o.append(f'<circle cx="{x+12}" cy="{y-82 - 13*n_extra}" r="16" fill="#ffe27a" stroke="#8a5a08" stroke-width="4"/><path d="M{x+12} {y-82-13*n_extra} v-9 M{x+12} {y-82-13*n_extra} h7" stroke="#8a5a08" stroke-width="3"/>')
    # sparkle
    q = (t * 0.8) % 1
    o.append(star_twinkle(x + 50, y - 100, q) if t > 17.9 else "")
    return "".join(o)


# ---------------------------------------------------------------- raccoon
def raccoon(x, y, s=1.0, expr="grin", rot=0.0, sx=1.0, sy=1.0, paws=None, tail=None, wet=0.0, t=0.0, look=(0, 0)):
    """round grey raccoon, centre (x, y), r ~ 60*s. paws: list of world points (or None)."""
    r = 60 * s
    o = []
    # tail (behind) : default curls to the right; tail=(tx, ty) stretches to an anchor
    if tail is None:
        tp = [(x + 40 * s, y + 30 * s), (x + 100 * s, y + 20 * s), (x + 120 * s, y - 30 * s)]
        d = f"M{tp[0][0]:.1f} {tp[0][1]:.1f} Q {tp[1][0]:.1f} {tp[1][1]:.1f} {tp[2][0]:.1f} {tp[2][1]:.1f}"
        ln = 130 * s
    else:
        tx, ty = tail
        d = f"M{x:.1f} {y+30*s:.1f} Q {x+60*s:.1f} {(y+ty)/2:.1f} {tx:.1f} {ty:.1f}"
        ln = math.hypot(tx - x, ty - y) + 40
    tw = 30 * s
    o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="{tw+10:.1f}" stroke-linecap="round"/>'
             f'<path d="{d}" fill="none" stroke="#9a9fb0" stroke-width="{tw:.1f}" stroke-linecap="round"/>'
             f'<path d="{d}" fill="none" stroke="#3a3d4a" stroke-width="{tw:.1f}" stroke-dasharray="{14*s:.1f} {16*s:.1f}" stroke-dashoffset="{6*s:.1f}"/>')
    paws = paws or []
    # arms (behind body)
    for p in paws:
        if p is None:
            continue
        o.append(arm(x + (12 * s if p[0] > x else -12 * s), y + 6 * s, p[0], p[1], "#7f8496", 9 * s, 6))
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">')
    # ears
    for ex_ in (-1, 1):
        o.append(f'<circle cx="{ex_*36*s:.1f}" cy="{-44*s:.1f}" r="{18*s:.1f}" fill="#8a8fa2" stroke="{OL}" stroke-width="5"/>'
                 f'<circle cx="{ex_*36*s:.1f}" cy="{-44*s:.1f}" r="{9*s:.1f}" fill="#3a3d4a"/>')
    # body
    o.append(f'<circle r="{r:.1f}" fill="#7f8496" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{-8*s:.1f}" cy="{-10*s:.1f}" rx="{r*0.86:.1f}" ry="{r*0.82:.1f}" fill="#9a9fb0"/>'
             f'<ellipse cx="0" cy="{30*s:.1f}" rx="{34*s:.1f}" ry="{24*s:.1f}" fill="#d8dae4"/>'
             f'<ellipse cx="{-26*s:.1f}" cy="{-34*s:.1f}" rx="{12*s:.1f}" ry="{6*s:.1f}" fill="#fff" opacity="0.4" transform="rotate(-35 {-26*s:.1f} {-34*s:.1f})"/>')
    # white brow patches + bandit mask
    o.append(f'<path d="M{-40*s:.1f} {-18*s:.1f} q20 -18 40 -4 q20 -14 40 4" fill="none" stroke="#f4f4f8" stroke-width="{9*s:.1f}" stroke-linecap="round"/>'
             f'<path d="M{-52*s:.1f} {-2*s:.1f} Q {-30*s:.1f} {-22*s:.1f} 0 {-6*s:.1f} Q {30*s:.1f} {-22*s:.1f} {52*s:.1f} {-2*s:.1f} Q {40*s:.1f} {18*s:.1f} {14*s:.1f} {10*s:.1f} Q 0 {16*s:.1f} {-14*s:.1f} {10*s:.1f} Q {-40*s:.1f} {18*s:.1f} {-52*s:.1f} {-2*s:.1f}Z" fill="#2a2c38"/>')
    lx, ly = look
    ek = s
    if expr in ("grin", "wow", "angry", "look", "strain_open"):
        ery = 9 if expr == "wow" else 7
        o.append(f'<circle cx="{-20*ek:.1f}" cy="{-2*ek:.1f}" r="{10*ek:.1f}" fill="#fff"/><circle cx="{20*ek:.1f}" cy="{-2*ek:.1f}" r="{10*ek:.1f}" fill="#fff"/>'
                 f'<ellipse cx="{(-20+lx*4)*ek:.1f}" cy="{(-1+ly*4)*ek:.1f}" rx="{5*ek:.1f}" ry="{ery*ek:.1f}" fill="#120e18"/><ellipse cx="{(20+lx*4)*ek:.1f}" cy="{(-1+ly*4)*ek:.1f}" rx="{5*ek:.1f}" ry="{ery*ek:.1f}" fill="#120e18"/>'
                 f'<circle cx="{(-18+lx*4)*ek:.1f}" cy="{(-4+ly*4)*ek:.1f}" r="{2*ek:.1f}" fill="#fff"/><circle cx="{(22+lx*4)*ek:.1f}" cy="{(-4+ly*4)*ek:.1f}" r="{2*ek:.1f}" fill="#fff"/>')
        if expr == "angry":
            o.append(f'<path d="M{-32*s:.1f} {-16*s:.1f} l20 8 M{32*s:.1f} {-16*s:.1f} l-20 8" stroke="#f4f4f8" stroke-width="{6*s:.1f}" stroke-linecap="round"/>')
    elif expr in ("snicker", "kiss", "wink", "strain", "blink", "happy"):
        if expr == "wink":
            o.append(f'<circle cx="{-20*ek:.1f}" cy="{-2*ek:.1f}" r="{10*ek:.1f}" fill="#fff"/><ellipse cx="{-20*ek:.1f}" cy="{-1*ek:.1f}" rx="{5*ek:.1f}" ry="{7*ek:.1f}" fill="#120e18"/>'
                     f'<path d="M{12*ek:.1f} {-2*ek:.1f} q8 -9 16 0" fill="none" stroke="#fff" stroke-width="{4*ek:.1f}" stroke-linecap="round"/>')
        elif expr == "strain":
            o.append(f'<path d="M{-28*ek:.1f} {-8*ek:.1f} l12 6 l-12 6 M{28*ek:.1f} {-8*ek:.1f} l-12 6 l12 6" fill="none" stroke="#fff" stroke-width="{4*ek:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
        else:
            o.append(f'<path d="M{-28*ek:.1f} {-2*ek:.1f} q8 -9 16 0 M{12*ek:.1f} {-2*ek:.1f} q8 -9 16 0" fill="none" stroke="#fff" stroke-width="{4*ek:.1f}" stroke-linecap="round"/>')
    # muzzle + nose
    o.append(f'<ellipse cx="0" cy="{14*s:.1f}" rx="{20*s:.1f}" ry="{13*s:.1f}" fill="#f4f4f8" stroke="{OL}" stroke-width="3"/>'
             f'<ellipse cx="0" cy="{8*s:.1f}" rx="{7*s:.1f}" ry="{5*s:.1f}" fill="#120e18"/>')
    if expr in ("grin", "snicker", "wink", "happy"):
        o.append(f'<path d="M{-12*s:.1f} {16*s:.1f} q12 12 24 0" fill="none" stroke="#120e18" stroke-width="{3.5*s:.1f}" stroke-linecap="round"/>'
                 f'<path d="M{-3*s:.1f} {21*s:.1f} h6 v4 h-6z" fill="#fff" stroke="#120e18" stroke-width="1.5"/>')
    elif expr in ("wow",):
        o.append(f'<ellipse cx="0" cy="{22*s:.1f}" rx="{6*s:.1f}" ry="{6*s:.1f}" fill="#4a0a14"/>')
    elif expr == "kiss":
        o.append(f'<ellipse cx="0" cy="{20*s:.1f}" rx="{5*s:.1f}" ry="{4*s:.1f}" fill="#ff5a7a" stroke="#120e18" stroke-width="2"/>')
    elif expr in ("angry", "strain"):
        o.append(f'<path d="M{-10*s:.1f} {22*s:.1f} q10 -6 20 0" fill="none" stroke="#120e18" stroke-width="{3.5*s:.1f}" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M{-8*s:.1f} {20*s:.1f} h16" stroke="#120e18" stroke-width="{3*s:.1f}" stroke-linecap="round"/>')
    # whiskers
    o.append(f'<path d="M{-18*s:.1f} {12*s:.1f} l-24 -4 M{-18*s:.1f} {16*s:.1f} l-24 4 M{18*s:.1f} {12*s:.1f} l24 -4 M{18*s:.1f} {16*s:.1f} l24 4" stroke="#2a2c38" stroke-width="2"/>')
    # feet
    o.append(f'<ellipse cx="{-24*s:.1f}" cy="{r-4:.1f}" rx="{14*s:.1f}" ry="{8*s:.1f}" fill="#3a3d4a" stroke="{OL}" stroke-width="4"/><ellipse cx="{24*s:.1f}" cy="{r-4:.1f}" rx="{14*s:.1f}" ry="{8*s:.1f}" fill="#3a3d4a" stroke="{OL}" stroke-width="4"/>')
    if wet > 0:
        o.append(f'<path d="M{-r:.1f} {-6*s:.1f} q8 10 0 20 M{r-6:.1f} {-10*s:.1f} q8 10 0 20" fill="none" stroke="#bff3ea" stroke-width="4" opacity="{wet:.2f}"/>')
    o.append('</g>')
    for p in paws:
        if p is None:
            continue
        o.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{9*s:.1f}" fill="#3a3d4a" stroke="{OL}" stroke-width="4"/>')
    if wet > 0:
        for k in range(3):
            q = (t * 1.8 + k / 3) % 1
            o.append(sweat(x - 40 * s + k * 40 * s, y + 20 * s, q, 0.55 * wet))
    return "".join(o)


# ---------------------------------------------------------------- bill state
FLUTTER = [(T_LETGO, None), (T_BTOP, (600.0, 1260.0)), (14.7, (700.0, 1300.0)), (15.4, (500.0, 1290.0)),
           (16.0, (385.0, 1285.0)), (16.7, (460.0, 1580.0)), (T_SLOT, (GRX, 1806.0))]


def bill_state(t, g, n, r):
    """returns dict(x, y, rot, sx, sy, vis, end) — end = string end point (raccoon paw) or None (free)."""
    b = dict(x=B0[0], y=B0[1], rot=0.0, sx=1.0, sy=0.5, vis=True, front=False, free=False)
    if t < T_YANK1:
        return b
    if t < T_SIT:
        p = eout(seg(t, T_YANK1, T_YANK1 + 0.18))
        b["x"], b["y"] = lerp(B0[0], B1[0], p), lerp(B0[1], B1[1], p)
        b["rot"] = 8 * math.sin(math.pi * p)
        return b
    if t < T_RIP:
        b["x"], b["y"] = B1
        return b
    if t < T_NGRAB:
        p = eout(seg(t, T_RIP, T_RIP + 0.16))
        b["x"], b["y"] = lerp(B1[0], B2[0], p), lerp(B1[1], B2[1], p)
        b["rot"] = -10 * math.sin(math.pi * p)
        return b
    if t < T_GSNATCH:
        hx, hy = n["hands"][0] if n["hands"] and n["hands"][0] else (n["x"], n["y"])
        hx2, hy2 = n["hands"][1] if len(n["hands"]) > 1 and n["hands"][1] else (hx, hy)
        b["x"], b["y"] = (hx + hx2) / 2, (hy + hy2) / 2
        b["sy"] = 0.85
        b["rot"] = 8 * math.sin(t * 9) if t < T_YANK3 else 0
        b["front"] = True
        if t >= T_SMUSH - 0.05:
            b["vis"] = False
        return b
    if t < T_LETGO:
        hx, hy = g["hands"][0]
        b["x"], b["y"] = hx, hy - 30
        b["sy"] = 1.0
        b["rot"] = -6 + 6 * math.sin(t * 5)
        b["front"] = True
        return b
    if t < T_SLOT:
        b["free"] = True
        b["sy"] = 1.0
        if t < T_BTOP:
            hx, hy = g["hands"][0] if g["hands"][0] else (g["x"], g["y"])
            p = eout(seg(t, T_LETGO, T_BTOP))
            b["x"], b["y"] = lerp(470, 600, p), lerp(1340, 1260, p) - 60 * math.sin(math.pi * p)
            b["rot"] = 400 * p
            return b
        keys = [(tt, pt) for tt, pt in FLUTTER[1:]]
        b["x"], b["y"] = path_pts(t, keys)
        sway = math.sin((t - T_BTOP) * 4.2)
        b["rot"] = 32 * sway
        b["sx"] = 0.55 + 0.45 * abs(math.cos((t - T_BTOP) * 4.2))
        b["front"] = True
        return b
    if t < T_CATCH:
        p = seg(t, T_SLOT, T_CATCH)
        b["x"], b["y"] = GRX, lerp(1806, r["paws"][0][1] - 10, p)
        b["rot"] = 90 * (1 - p) + 0
        b["sy"] = lerp(0.3, 1, p)
        b["free"] = True
        return b
    if t < T_STASH:
        px, py = r["paws"][0]
        b["x"], b["y"] = px + 10, py - 14
        b["rot"] = -10
        b["free"] = True
        b["front"] = True
        b["sy"] = 0.9
        return b
    if t < T_GRABNEW:
        b["vis"] = False
        return b
    if t < T_PUSH:
        px, py = r["paws"][0]
        b["x"], b["y"] = px, py - 18
        b["rot"] = 4 * math.sin(t * 20) if T_TIE0 <= t < T_TIE1 else 0
        b["front"] = True
        b["sy"] = 0.9
        return b
    if t < T_LAND:
        if t < T_PUSH + 0.15:
            p = seg(t, T_PUSH, T_PUSH + 0.15)
            b["x"], b["y"] = GRX, lerp(1880, 1720, p)
            b["rot"] = 90
            b["sy"] = 0.6
        else:
            p = seg(t, T_PUSH + 0.15, T_LAND)
            b["x"] = lerp(GRX, B0[0], p)
            b["y"] = lerp(1720, B0[1], p) - 220 * math.sin(math.pi * p)
            b["rot"] = 90 + 630 * eout(p)
            b["sy"] = lerp(1.0, 0.5, ein(p))
        b["front"] = t < T_PUSH + 0.15
        return b
    if t < T_YANK4:
        b["x"], b["y"] = B0
        sxq, syq = squash(t, T_LAND, 0.25, 0.3)
        b["sx"], b["sy"] = sxq, 0.5 * syq
        return b
    if t < T_GONE:
        p = seg(t, T_YANK4, T_GONE)
        b["x"], b["y"] = lerp(B0[0], GRX, p), lerp(B0[1], 1806, ein(p))
        b["rot"] = 20 * math.sin(math.pi * p)
        return b
    px, py = r["paws"][0]
    b["x"], b["y"] = px + 10, py - 14
    b["rot"] = -10
    b["sy"] = 0.9
    b["front"] = True
    return b


# ---------------------------------------------------------------- character states
def g_state(t):
    g = dict(x=340.0, y=GY, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), hands=[None, None],
             stars=False, red=0.0, smoke=0.0, hot=0.0, layer=1)
    if t < T_EXCL:
        p = eio(seg(t, 0.0, 0.45))
        g["x"] = lerp(240, 340, p)
        g["y"] = GY - hop(t, 0.0, 0.45, 30)
        g["rot"] = -12 * math.sin(math.pi * p)
        g["look"] = (1, 0.4)
        return g
    if t < T_DIVE0:
        g["ex"], g["look"] = "shock", (1, 0.6)
        sxq, syq = squash(t, T_EXCL, 0.25, -0.12)
        cr = seg(t, T_DIVE0 - 0.15, T_DIVE0)
        g["sx"], g["sy"] = sxq * (1 + 0.08 * cr), syq * (1 - 0.12 * cr)
        g["y"] = GY + 10 * cr
        return g
    if t < T_BONK:
        p = seg(t, T_DIVE0, T_BONK)
        g["x"] = lerp(340, 446, eout(p))
        g["y"] = lerp(GY, 1540, p) - 90 * math.sin(math.pi * p)
        g["rot"] = 28 * p
        g["ex"], g["look"] = "angry", (1, 0.6)
        g["hands"] = [(g["x"] + 120, g["y"] + 40), (g["x"] + 110, g["y"] + 70)]
        return g
    if t < T_FALL1:
        p = seg(t, T_BONK, T_FALL1)
        g["x"] = lerp(446, 400, p)
        g["y"] = lerp(1540, GY + 12, ein(p)) - 40 * math.sin(math.pi * p)
        g["rot"] = lerp(28, -30, p)
        g["face"] = "dizzy"
        g["stars"] = True
        return g
    if t < T_HIP0:
        g["x"], g["y"] = 400, GY + 12
        sxq, syq = squash(t, T_FALL1, 0.3, 0.25)
        g["sx"], g["sy"] = 1.04 * sxq, 0.94 * syq
        g["rot"] = -30 * (1 - eout(seg(t, T_FALL1, T_FALL1 + 0.35)))
        if t < T_Q:
            g["face"], g["stars"] = "dizzy", True
        elif t < T_SUS:
            g["ex"], g["look"] = "shock", (1, 0.7)
        else:
            g["ex"], g["look"] = "suspicious", (1, -0.1)
        return g
    if t < T_HIP + 0.12:
        if t < T_HIP:
            p = ein(seg(t, T_HIP0, T_HIP))
            g["x"] = lerp(400, 612, p)
            g["rot"] = 20 * p
        else:
            g["x"] = 612 - 20 * seg(t, T_HIP, T_HIP + 0.12)
            g["rot"] = 20
            g["sx"], g["sy"] = squash(t, T_HIP, 0.15, -0.15)
        g["y"] = GY
        g["ex"], g["look"] = "angry", (1, 0)
        return g
    if t < T_SIT:
        p = seg(t, T_HIP + 0.12, T_SIT)
        g["x"] = lerp(592, 560, p)
        g["y"] = lerp(GY, B1[1] + 6 - GR, p) - 110 * math.sin(math.pi * p)
        g["rot"] = lerp(20, 0, p)
        g["ex"], g["look"] = "smug", (0, 0.5)
        return g
    sit_y = B1[1] + 6 - GR
    if t < T_RIP:
        g["x"], g["y"] = 560, sit_y
        sxq, syq = squash(t, T_SIT, 0.3, 0.2)
        g["sx"], g["sy"] = sxq, syq
        g["face"] = "whistle"
        g["hands"] = [(g["x"] - 30, g["y"] + 56), (g["x"] + 30, g["y"] + 50)]
        for tt in (T_TUG_A, T_TUG_B):
            k = seg(t, tt, tt + 0.22)
            if 0 < k < 1:
                g["y"] += 8 * math.sin(math.pi * k)
                g["x"] += 6 * math.sin(k * 30)
        if T_TUG_B + 0.05 <= t < T_TUG_B + 0.55:
            g["face"], g["ex"], g["look"] = None, "suspicious", (0, 1)
            g["hands"] = [None, None]
        return g
    if t < T_HOT:
        g["x"], g["y"] = 560, sit_y + 8 * seg(t, T_RIP, T_RIP + 0.06)
        g["ex"], g["look"] = "shock", (0, 0)
        g["smoke"] = 1.0
        g["hot"] = seg(t, T_RIP, T_HOT)
        return g
    if t < T_HOP_END:
        p = seg(t, T_HOT, T_HOP_END)
        g["x"] = lerp(560, 380, eio(p))
        hops = [(T_HOT, 5.12, 200), (5.12, 5.36, 110), (5.36, 5.58, 70), (5.58, 5.78, 40), (5.78, T_HOP_END, 16)]
        hh = 0
        for a, b_, h_ in hops:
            if a <= t < b_:
                hh = hop(t, a, b_, h_)
        g["y"] = lerp(sit_y, GY, eio(seg(t, T_HOT, 5.0))) - hh
        g["rot"] = 14 * math.sin(t * 16)
        g["face"] = "ouch"
        g["red"] = 0.8 * (1 - 0.6 * p)
        g["smoke"] = 1 - 0.7 * p
        g["hot"] = 1 - 0.8 * p
        g["hands"] = [(g["x"] - 70, g["y"] + 100), (g["x"] + 70, g["y"] + 100)]
        return g
    if t < T_GWALK0:
        g["x"], g["y"] = 380, GY
        g["red"] = 0.32 * (1 - seg(t, T_HOP_END, 6.8))
        g["smoke"] = 0.3 * (1 - seg(t, T_HOP_END, 6.6))
        g["hands"] = [(g["x"] - 70, g["y"] + 100), (g["x"] + 70, g["y"] + 100)]
        g["rot"] = 3 * math.sin(t * 22) * (1 - seg(t, T_HOP_END, 6.4))
        if t < T_NGRAB:
            g["ex"], g["look"] = "grumpy", (1, 0.2)
        elif t < T_SMUSH + 0.1:
            g["ex"], g["look"] = "shock", (1, 0.4)
        else:
            g["face"] = "laugh"
            g["rot"] = 6 * math.sin((t - T_SMUSH) * 24)
            g["y"] = GY - 8 * abs(math.sin((t - T_SMUSH) * 24))
            g["hands"] = [(g["x"] - 70, g["y"] + 90), (g["x"] + 140, g["y"] + 30)]
        return g
    if t < T_GSNATCH + 0.1:
        p = eio(seg(t, T_GWALK0, T_GSNATCH))
        g["x"] = lerp(380, 450, p)
        g["y"] = GY - hop(t, T_GWALK0, T_GSNATCH, 24)
        g["ex"], g["look"] = "smug", (1, 1)
        g["rot"] = 10 * p
        g["hands"] = [(lerp(g["x"] + 90, 525, p), lerp(g["y"] + 40, 1745, p)), None]
        return g
    if t < T_GSEE:
        p = eout(seg(t, T_GSNATCH + 0.1, T_GSNATCH + 0.45))
        g["x"], g["y"] = 450, GY
        g["rot"] = lerp(10, -4, p)
        g["face"] = "joy" if t < 9.15 else None
        g["ex"], g["look"] = "smug", (0.3, -1)
        g["hands"] = [(lerp(525, 500, p), lerp(1745, 1350, p)), None]
        g["y"] -= 10 * abs(math.sin((t - T_GSNATCH) * 10)) * (t > T_GSNATCH + 0.45)
        return g
    if t < T_TUG0:
        g["x"], g["y"] = 450, GY
        g["hands"] = [(500, 1350), None]
        if t < T_FOL0:
            g["ex"], g["look"] = "shock", (0.4, -1)
            g["sx"], g["sy"] = squash(t, T_GSEE, 0.25, -0.15)
        elif t < T_FOL1:
            q = eio(seg(t, T_FOL0, T_FOL1))
            g["ex"], g["look"] = "shock", (lerp(0.4, 0.8, q), lerp(-1, 1, q))
            g["rot"] = 10 * q
        else:
            g["ex"], g["look"] = "angry", (0.8, 1)
            g["rot"] = 10
            g["red"] = 0.7 * seg(t, T_GRED, T_GRED + 0.3)
        return g
    if t < T_LETGO:
        # tug of war: lean back to the left, both hands on the line
        osc = math.sin((t - T_TUG0) * 7) * 0.5 + 0.5
        k = eout(seg(t, T_TUG0, T_TUG0 + 0.3))
        g["x"] = lerp(450, 430, k) - 12 * osc
        g["y"] = GY
        g["rot"] = lerp(10, -22, k) - 6 * osc
        g["face"] = "strain"
        g["red"] = 0.7 + 0.2 * osc
        hx, hy = g["x"] + 95, g["y"] - 10
        g["hands"] = [(hx, hy), (hx + 30, hy + 30)]
        return g
    if t < T_CRASH:
        p = seg(t, T_LETGO, T_CRASH)
        g["x"] = lerp(418, GWALL[0], p)
        g["y"] = lerp(GY, 1400, p) - 150 * math.sin(math.pi * p)
        g["rot"] = lerp(-22, -200, p)
        g["ex"], g["look"] = "shock", (0, 0)
        g["red"] = 0.3
        return g
    if t < T_NOTICE2:
        if t < T_CRASH + 0.35:
            p = seg(t, T_CRASH, T_CRASH + 0.35)
            g["x"], g["y"] = GWALL[0], lerp(1400, GWALL[1], eio(p))
            g["sx"], g["sy"] = lerp(1.25, 1.0, p), lerp(0.78, 1.0, p)
            g["rot"] = 0
            g["face"] = "dizzy"
            g["stars"] = True
            return g
        g["x"], g["y"] = GWALL
        if t < 14.9:
            g["face"], g["stars"] = "dizzy", True
        elif t < T_REACH:
            bx = path_pts(t, [(tt, pt) for tt, pt in FLUTTER[1:]])[0]
            g["face"], g["look"] = "hope", (cl((bx - 520) / 200, -1, 1), -1)
        elif t < T_CLASP:
            g["face"], g["look"] = "hope", (-0.8, -1)
            p = eout(seg(t, T_REACH, T_CLASP))
            g["hands"] = [(lerp(g["x"] - 80, 398, p), lerp(g["y"] + 20, 1268, p)), None]
        elif t < T_LETH:
            g["hands"] = [(398, 1268), None]
            if t < T_AWK:
                g["ex"], g["look"] = "shock", (-0.4, 1)
            else:
                g["face"], g["look"] = "awkward", (-1, 0)
        elif t < T_LETH + 0.4:
            g["ex"], g["look"] = "grumpy", (-1, 0)
            q = seg(t, T_LETH, T_LETH + 0.4)
            g["hands"] = [(g["x"] - 100 + 20 * math.sin(q * 30), g["y"] + 10), None]
        else:
            g["ex"], g["look"] = "grumpy", (0.6, 1)
        return g
    if t < T_DIVE2:
        g["x"], g["y"] = GWALL
        if t < T_LOOK2:
            g["ex"], g["look"] = "shock", (0.7, 1)
            g["sx"], g["sy"] = squash(t, T_NOTICE2, 0.25, -0.15)
        else:
            g["ex"], g["look"] = "angry", (-1, 0)
            cr = seg(t, T_DIVE2 - 0.15, T_DIVE2)
            g["sy"], g["sx"] = 1 - 0.1 * cr, 1 + 0.08 * cr
        return g
    if t < T_FLOP:
        p = seg(t, T_DIVE2, T_FLOP)
        g["x"] = lerp(GWALL[0], 660, eout(p))
        g["y"] = lerp(GWALL[1], 1640, p) - 160 * math.sin(math.pi * p)
        g["rot"] = lerp(0, 60, p)
        g["ex"], g["look"] = "angry", (0, 1)
        g["hands"] = [(g["x"] - 40, g["y"] + 120), (g["x"] + 40, g["y"] + 120)]
        return g
    g["x"], g["y"] = 660, 1652
    g["rot"] = 0
    sxq, syq = squash(t, T_FLOP, 0.3, 0.2)
    g["sx"], g["sy"] = 1.32 * sxq, 0.62 * syq
    g["face"] = "flat"
    if t > 21.45:
        g["face"], g["ex"], g["look"] = None, "grumpy", (-1, 0.5)
    return g


def n_state(t):
    n = dict(x=780.0, y=NY, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0), hands=[None, None],
             stars=False, waffle=0.0, smush=False, layer=1)
    if t < T_EXCL:
        p = eio(seg(t, 0.0, 0.45))
        n["x"] = lerp(960, 780, p)
        n["y"] = NY - hop(t, 0.0, 0.45, 40)
        n["rot"] = 12 * math.sin(math.pi * p)
        n["look"] = (-1, 0.4)
        return n
    if t < T_DIVE0:
        n["face"], n["look"] = "wow", (-1, 0.6)
        sxq, syq = squash(t, T_EXCL + 0.03, 0.25, -0.12)
        cr = seg(t, T_DIVE0 - 0.15, T_DIVE0)
        n["sx"], n["sy"] = sxq * (1 + 0.08 * cr), syq * (1 - 0.12 * cr)
        n["y"] = NY + 10 * cr
        return n
    if t < T_BONK:
        p = seg(t, T_DIVE0, T_BONK)
        n["x"] = lerp(780, 676, eout(p))
        n["y"] = lerp(NY, 1550, p) - 90 * math.sin(math.pi * p)
        n["rot"] = -28 * p
        n["face"], n["look"] = "frown", (-1, 0.6)
        n["hands"] = [(n["x"] - 105, n["y"] + 40), (n["x"] - 95, n["y"] + 66)]
        return n
    if t < T_FALL1:
        p = seg(t, T_BONK, T_FALL1)
        n["x"] = lerp(676, 730, p)
        n["y"] = lerp(1550, NY + 12, ein(p)) - 50 * math.sin(math.pi * p)
        n["rot"] = lerp(-28, 40, p)
        n["face"] = "dizzy"
        n["stars"] = True
        return n
    if t < T_HIP:
        n["x"], n["y"] = 730, NY + 12
        sxq, syq = squash(t, T_FALL1, 0.3, 0.25)
        n["sx"], n["sy"] = 1.04 * sxq, 0.94 * syq
        n["rot"] = 40 * (1 - eout(seg(t, T_FALL1, T_FALL1 + 0.35)))
        if t < T_Q:
            n["face"], n["stars"] = "dizzy", True
        elif t < T_SUS:
            n["face"], n["look"] = "wow", (-1, 0.7)
        else:
            n["face"], n["look"] = "frown", (-1, -0.1)
        if t > T_HIP - 0.08:
            n["face"] = "wow"
        return n
    if t < T_NLAND:
        p = seg(t, T_HIP, T_NLAND)
        n["x"] = lerp(730, 910, eout(p))
        n["y"] = lerp(NY + 12, NY + 12, p) - 120 * math.sin(math.pi * p)
        n["rot"] = 400 * p
        n["face"] = "wow"
        return n
    if t < T_NZIP0:
        n["x"], n["y"] = 910, NY + 12
        sxq, syq = squash(t, T_NLAND, 0.3, 0.28)
        n["sx"], n["sy"] = sxq, syq
        if t < 3.85:
            n["face"], n["stars"] = "dizzy", True
        elif t < T_RIP:
            n["face"], n["look"] = "sulk", (-1, 0)
            n["hands"] = [(n["x"] - 30, n["y"] + 40), (n["x"] + 30, n["y"] + 46)]
        elif t < T_RIP + 0.2:
            n["face"], n["look"] = "wow", (-1, 0)
        elif t < T_NSEE:
            n["face"] = "laugh"
            n["rot"] = 8 * math.sin((t - T_RIP) * 26)
            n["y"] = NY + 12 - 10 * abs(math.sin((t - T_RIP) * 26))
            n["hands"] = [(n["x"] - 60, n["y"] + 60), None]
        else:
            n["face"], n["look"] = "wow", (-1, 1)
            n["sx"], n["sy"] = squash(t, T_NSEE, 0.25, -0.15)
        return n
    grab = (575.0, B2[1] - NR + 4 - 10)
    if t < T_NGRAB:
        p = seg(t, T_NZIP0, T_NGRAB)
        n["x"] = lerp(910, grab[0], eio(p))
        n["y"] = lerp(NY + 12, grab[1], p) - 30 * math.sin(math.pi * p)
        n["rot"] = -18 * math.sin(math.pi * p)
        n["face"], n["look"] = "wow", (-1, 1)
        n["hands"] = [(n["x"] - 60, n["y"] + 70), (n["x"] - 30, n["y"] + 86)]
        return n
    if t < T_YANK3:
        n["x"], n["y"] = grab
        n["face"] = "hug"
        n["rot"] = 6 * math.sin((t - T_NGRAB) * 10)
        n["hands"] = [(n["x"] - 30, n["y"] + 64), (n["x"] + 20, n["y"] + 64)]
        return n
    smush = (GRX, ROAD - 46)
    if t < T_SMUSH:
        p = seg(t, T_YANK3, T_SMUSH)
        n["x"] = lerp(grab[0], smush[0], p)
        n["y"] = lerp(grab[1], smush[1], ein(p)) - 70 * math.sin(math.pi * p)
        n["rot"] = 0
        n["face"] = "wow"
        n["sx"], n["sy"] = lerp(1, 1.2, p), lerp(1, 0.8, p)
        n["hands"] = [(n["x"] - 30, n["y"] + 70), (n["x"] + 20, n["y"] + 70)]
        return n
    if t < T_NPEEL:
        n["x"], n["y"] = smush
        sxq, syq = squash(t, T_SMUSH, 0.25, 0.2)
        jig = 0.04 * math.sin((t - T_BOOP) * 40) * math.exp(-(t - T_BOOP) * 6) if t >= T_BOOP else 0
        n["sx"], n["sy"] = 1.5 * sxq + jig, 0.5 * syq - jig
        n["face"] = "squish"
        n["smush"] = True
        n["hands"] = [(n["x"] - 40, n["y"] + 10), (n["x"] + 10, n["y"] + 14)] if t < T_GSNATCH else [None, None]
        return n
    stand = (690.0, NY)
    if t < T_NPEEL + 0.4:
        p = seg(t, T_NPEEL, T_NPEEL + 0.4)
        n["x"] = lerp(smush[0], stand[0], eio(p))
        n["y"] = lerp(smush[1], stand[1], p) - 90 * math.sin(math.pi * p)
        n["sx"], n["sy"] = lerp(1.5, 1, eout(p)), lerp(0.5, 1, eout(p))
        n["face"] = "dizzy"
        n["waffle"] = 1.0
        return n
    if t < T_NRUN:
        n["x"], n["y"] = stand
        n["waffle"] = 1.0
        if t < T_NPOINT:
            n["face"] = "dizzy"
        elif t < T_FOL1:
            n["face"], n["look"] = "wow", (-1, -1)
            n["hands"] = [(n["x"] - 110, n["y"] - 60), None]
            n["sx"], n["sy"] = squash(t, T_NPOINT, 0.25, -0.15)
        elif t < T_TUG0:
            n["face"], n["look"] = "frown", (-0.6, 1)
        else:
            n["face"], n["look"] = "wow", (-1, 0.2)
        return n
    behind = (300.0, NY)
    if t < T_NJOIN:
        p = seg(t, T_NRUN, T_NJOIN)
        n["x"] = lerp(stand[0], behind[0], eio(p))
        n["y"] = NY - hop(t, T_NRUN, T_NJOIN, 60)
        n["face"], n["look"] = "frown", (-1, 0)
        n["waffle"] = 1.0
        n["layer"] = 0
        return n
    if t < T_LETGO:
        g = g_state(t)
        n["x"] = g["x"] - 190
        n["y"] = NY + 6
        n["rot"] = -18
        n["face"] = "strain"
        n["waffle"] = 1 - seg(t, 12.6, 13.2)
        n["hands"] = [(g["x"] - 70, g["y"] + 10), (g["x"] - 60, g["y"] + 60)]
        n["layer"] = 0
        return n
    if t < T_CRASH:
        p = seg(t, T_LETGO, T_CRASH)
        n["x"] = lerp(240, NWALL[0], p)
        n["y"] = lerp(NY + 6, 1410, p) - 150 * math.sin(math.pi * p)
        n["rot"] = lerp(-18, -260, p)
        n["face"] = "wow"
        n["layer"] = 0
        return n
    if t < T_NOTICE2:
        if t < T_CRASH + 0.35:
            p = seg(t, T_CRASH, T_CRASH + 0.35)
            n["x"], n["y"] = NWALL[0], lerp(1410, NWALL[1], eio(p))
            n["sx"], n["sy"] = lerp(1.3, 1.0, p), lerp(0.74, 1.0, p)
            n["face"], n["stars"] = "dizzy", True
            return n
        n["x"], n["y"] = NWALL
        if t < 14.9:
            n["face"], n["stars"] = "dizzy", True
        elif t < T_REACH:
            bx = path_pts(t, [(tt, pt) for tt, pt in FLUTTER[1:]])[0]
            n["face"], n["look"] = "hope", (cl((bx - 250) / 200, -1, 1), -1)
        elif t < T_CLASP:
            n["face"], n["look"] = "hope", (0.8, -1)
            p = eout(seg(t, T_REACH, T_CLASP))
            n["hands"] = [(lerp(n["x"] + 70, 374, p), lerp(n["y"] + 20, 1274, p)), None]
        elif t < T_LETH:
            n["hands"] = [(374, 1274), None]
            if t < T_AWK:
                n["face"], n["look"] = "wow", (0.4, 1)
            else:
                n["face"], n["look"] = "awkward", (1, 0)
        elif t < T_LETH + 0.4:
            n["face"], n["look"] = "frown", (1, 0)
            q = seg(t, T_LETH, T_LETH + 0.4)
            n["hands"] = [(n["x"] + 90 + 18 * math.sin(q * 30), n["y"] + 20), None]
        else:
            n["face"], n["look"] = "frown", (1, 1)
        return n
    if t < T_DIVE2:
        n["x"], n["y"] = NWALL
        if t < T_LOOK2:
            n["face"], n["look"] = "wow", (1, 1)
            n["sx"], n["sy"] = squash(t, T_NOTICE2 + 0.03, 0.25, -0.15)
        else:
            n["face"], n["look"] = "frown", (1, 0)
        return n
    if t < T_FLOP:
        p = seg(t, T_DIVE2, T_FLOP)
        n["x"] = lerp(NWALL[0], 450, eout(p))
        n["y"] = lerp(NWALL[1], 1655, p) - 170 * math.sin(math.pi * p)
        n["rot"] = lerp(0, 60, p)
        n["face"] = "frown"
        n["hands"] = [(n["x"] - 30, n["y"] + 100), (n["x"] + 30, n["y"] + 100)]
        return n
    n["x"], n["y"] = 450, 1666
    sxq, syq = squash(t, T_FLOP, 0.3, 0.2)
    n["sx"], n["sy"] = 1.34 * sxq, 0.6 * syq
    n["face"] = "flat"
    if t > 21.45:
        n["face"], n["look"] = "frown", (1, 0.5)
    return n


def r_state(t):
    r = dict(x=RX, y=RY, rot=0.0, sx=1.0, sy=1.0, ex="grin", paws=[(RX - 14, RY - 70), (RX + 14, RY - 62)],
             tail=None, wet=0.0, look=(0, -1), vis=True)
    hold = [(RX - 14, RY - 70), (RX + 14, RY - 62)]
    if t < T_YANK1:
        r["paws"] = hold
        r["y"] = RY - 3 * abs(math.sin(t * 5))
        r["ex"] = "grin"
        return r
    if t < T_YANK1 + 0.3:
        p = math.sin(math.pi * seg(t, T_YANK1, T_YANK1 + 0.3))
        r["rot"] = 12 * p
        r["paws"] = [(RX - 20, RY - 70 + 50 * p), (RX + 8, RY - 62 + 50 * p)]
        r["ex"] = "strain"
        return r
    if t < T_TUG_A:
        r["paws"] = hold
        if 1.55 < t < 3.1:
            r["ex"] = "snicker"
            r["paws"] = [hold[0], (RX + 6, RY + 12)]
            r["y"] = RY - 4 * abs(math.sin(t * 20))
        else:
            r["ex"], r["look"] = "grin", (0, -1)
        return r
    if t < T_RIP:
        # two tugs that fail, then a winding strain
        r["ex"] = "strain"
        k = 0
        for tt in (T_TUG_A, T_TUG_B):
            k = max(k, math.sin(math.pi * seg(t, tt, tt + 0.22)))
        r["rot"] = 10 * k + 6 * seg(t, 4.4, T_RIP)
        r["paws"] = [(RX - 20, RY - 70 + 26 * k), (RX + 8, RY - 62 + 26 * k)]
        if T_TUG_A + 0.25 < t < T_TUG_B or T_TUG_B + 0.25 < t < 4.4:
            r["ex"], r["look"] = "angry", (0, -1)
        return r
    if t < T_RSPLASH:
        p = seg(t, T_RIP, T_RSPLASH)
        r["x"] = lerp(RX, 650, p)
        r["y"] = lerp(RY, WATER_Y + 10, ein(p)) - 70 * math.sin(math.pi * p)
        r["rot"] = 220 * p
        r["ex"] = "wow"
        r["paws"] = [(r["x"] - 40, r["y"] - 50), (r["x"] + 40, r["y"] - 40)]
        return r
    if t < T_RUP0:
        r["x"], r["y"] = 650, WATER_Y + 40 - 20 * seg(t, T_RSPLASH + 0.1, T_RUP0)
        r["ex"], r["wet"] = "wow", 1.0
        r["paws"] = []
        return r
    if t < T_RUP1:
        p = seg(t, T_RUP0, T_RUP1)
        r["x"] = lerp(650, RX, eio(p))
        r["y"] = lerp(WATER_Y + 20, RY, eio(p)) - 30 * math.sin(math.pi * p)
        r["ex"], r["wet"] = "angry", 1.0
        r["paws"] = [(r["x"] - 50, r["y"] - 20), (r["x"] + 50, r["y"] - 30)]
        return r
    if t < T_YANK3 + 0.3:
        r["wet"] = 1 - seg(t, T_RUP1, 9.0)
        r["ex"], r["look"] = "angry", (0, -1)
        r["paws"] = hold
        if t >= T_YANK3:
            p = math.sin(math.pi * seg(t, T_YANK3, T_YANK3 + 0.3))
            r["rot"] = 14 * p
            r["paws"] = [(RX - 20, RY - 70 + 50 * p), (RX + 8, RY - 62 + 50 * p)]
            r["ex"] = "strain"
        return r
    if t < T_GSNATCH:
        r["wet"] = 1 - seg(t, T_RUP1, 9.0)
        # look up at Nibbo's face in the grate; stretch up nose to nose; blink; boop
        up = eio(seg(t, T_RSTR0, T_RSTR0 + 0.3)) * (1 - eio(seg(t, 8.3, 8.45)))
        r["sy"] = 1 + 0.32 * up
        r["sx"] = 1 - 0.1 * up
        r["y"] = RY - 34 * up
        r["ex"] = "blink" if T_BLINK <= t < T_BLINK + 0.12 else "look"
        r["look"] = (0, -1)
        if T_BOOP - 0.12 <= t < T_BOOP + 0.2:
            r["paws"] = [(RX + 4, RY - 140 * 1 - 0), None]
            r["paws"] = [(RX + 6, lerp(RY - 70, 1872, math.sin(math.pi * seg(t, T_BOOP - 0.12, T_BOOP + 0.2)))), (RX + 30, RY - 40)]
            r["ex"] = "grin"
        else:
            r["paws"] = [(RX - 26, RY - 40), (RX + 26, RY - 40)]
        return r
    if t < T_WAVE0:
        r["ex"], r["look"] = "look", (0, -1)
        r["paws"] = hold
        return r
    if t < T_TUG0 + 0.15:
        r["ex"] = "grin"
        r["paws"] = [hold[0], (RX + 60 + 18 * math.sin((t - T_WAVE0) * 18), RY - 70)]
        return r
    if t < T_LETGO:
        # yanked up against the grate, tail wraps the crate
        up = eout(seg(t, T_RUP, T_RUP + 0.12))
        osc = math.sin((t - T_TUG0) * 7) * 0.5 + 0.5
        top = SLAB_BOT + 50
        r["y"] = lerp(RY, top + 8 * osc, up)
        r["sy"] = lerp(1, 0.84, up)
        r["sx"] = lerp(1, 1.1, up)
        r["paws"] = [(RX - 10, r["y"] - 54), (RX + 10, r["y"] - 50)]
        r["ex"] = "strain" if t < T_GLANCE else "grin"
        r["look"] = (0, 0)
        if T_GLANCE <= t:
            r["ex"], r["look"] = ("grin", (0, 0.3))
        if t >= T_TAIL:
            q = eout(seg(t, T_TAIL, T_TAIL + 0.2))
            r["tail"] = (lerp(RX + 100, RX + 40, q), lerp(r["y"], CRATE_TOP + 40, q))
        return r
    if t < T_LETGO + 0.3:
        p = seg(t, T_LETGO, T_LETGO + 0.3)
        r["y"] = lerp(SLAB_BOT + 50, RY, eout(p))
        r["sy"], r["sx"] = lerp(1.25, 1, p), lerp(0.85, 1, p)
        r["paws"] = [(RX - 60, r["y"] - 30), (RX + 60, r["y"] - 30)]
        r["ex"] = "happy"
        r["tail"] = (RX + 40, CRATE_TOP + 40) if p < 0.5 else None
        return r
    if t < T_SLOT - 0.15:
        r["ex"], r["look"] = "grin", (0, -1)
        if t < 13.9:
            sxq, syq = squash(t, T_LETGO + 0.3, 0.25, 0.2)
            r["sx"], r["sy"] = sxq, syq
        r["paws"] = [(RX - 30 + 6 * math.sin(t * 14), RY - 20), (RX + 30 - 6 * math.sin(t * 14), RY - 20)] if t < 14.6 else [(RX - 26, RY - 30), (RX + 26, RY - 30)]
        return r
    if t < T_STASH:
        r["ex"], r["look"] = "grin", (0, -1)
        reach = eout(seg(t, T_SLOT - 0.15, T_SLOT))
        r["paws"] = [(RX + 4, lerp(RY - 30, RY - 80, reach)), (RX + 30, RY - 40)]
        if T_CATCH <= t:
            q = eio(seg(t, T_CATCH, T_KISS0))
            r["paws"] = [(RX + 4 + 10 * q, lerp(RY - 80, RY - 6, q)), (RX + 30, RY - 10)]
            if T_KISS0 <= t < T_KISS1:
                r["ex"] = "kiss"
            elif t >= T_KISS1:
                r["ex"] = "happy"
                q2 = eio(seg(t, T_KISS1, T_STASH))
                r["paws"] = [(lerp(RX + 14, PILE[0] - 40, q2), lerp(RY - 6, PILE[1] - 60, q2)), (RX + 30, RY - 10)]
                r["rot"] = 12 * q2
        return r
    if t < T_GRABNEW:
        r["ex"] = "happy"
        r["rot"] = 12
        r["paws"] = [(PILE[0] - 40, PILE[1] - 60), (RX + 30, RY - 10)]
        return r
    if t < T_PUSH:
        q = eio(seg(t, T_GRABNEW, T_TIE0))
        r["rot"] = 12 * (1 - q)
        r["ex"] = "grin"
        r["paws"] = [(lerp(PILE[0] - 40, RX - 6, q), lerp(PILE[1] - 60, RY - 40, q)), (RX + 20, RY - 36)]
        if T_TIE0 <= t < T_TIE1:
            r["paws"] = [(RX - 10 + 8 * math.sin(t * 30), RY - 40), (RX + 18 - 8 * math.sin(t * 30), RY - 36)]
        if t >= T_TIE1:
            q2 = eout(seg(t, T_TIE1, T_PUSH))
            r["sy"] = 1 + 0.28 * q2
            r["y"] = RY - 30 * q2
            r["paws"] = [(RX, lerp(RY - 40, 1880, q2)), (RX + 20, RY - 40)]
        return r
    if t < T_YANK4:
        q = seg(t, T_PUSH, T_PUSH + 0.3)
        r["sy"] = lerp(1.28, 1, q)
        r["y"] = lerp(RY - 30, RY, q)
        r["ex"], r["look"] = "grin", (0, -1)
        r["paws"] = [(RX - 14 + 4 * math.sin(t * 16), RY - 64), (RX + 14 - 4 * math.sin(t * 16), RY - 60)]
        return r
    if t < T_GONE + 0.1:
        p = math.sin(math.pi * seg(t, T_YANK4, T_GONE + 0.1))
        r["rot"] = 14 * p
        r["paws"] = [(RX - 20, RY - 70 + 50 * p), (RX + 8, RY - 62 + 50 * p)]
        r["ex"] = "strain"
        return r
    r["paws"] = [(RX + 4, RY - 6), (RX + 30, RY - 10)]
    r["ex"] = "kiss" if t < T_WINK else "wink"
    r["look"] = (0, 0)
    return r


# ---------------------------------------------------------------- drawing characters
def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    o = []
    hs = [h for h in g["hands"] if h is not None]
    o.append(arms_only(x, y, GR, hs, INK, 12))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    if g["hot"] > 0:
        bx, by = rot_pt(x, y + GR * 0.85 * g["sy"], x, y, rot)
        o.append(f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="{70*g["sx"]:.1f}" ry="22" fill="#ff5a2a" opacity="{0.75*g["hot"]:.2f}"/>'
                 f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="{40*g["sx"]:.1f}" ry="12" fill="#ffd23a" opacity="{0.8*g["hot"]:.2f}"/>')
    o.append(hands_only(hs, GFILL, 16))
    if g["stars"]:
        o.append(stars_ring(x, y - 130, t, 86))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    o = []
    hs = [h for h in n["hands"] if h is not None]
    o.append(arms_only(x, y, NR, hs, NS, 9))
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["waffle"] > 0:
        cid = ctx.uid("wf")
        ctx.defs.append(f'<clipPath id="{cid}"><circle r="{NR-4}"/></clipPath>')
        lines = "".join(f'<path d="M{k*26} -100 V100" stroke="#e8543a" stroke-width="7" opacity="0.55"/>' for k in range(-4, 5))
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({n["sx"]:.3f} {n["sy"]:.3f})" opacity="{n["waffle"]:.2f}"><g clip-path="url(#{cid})"><g transform="translate(0 20)">{lines}</g></g></g>')
    o.append(hands_only(hs, NB, 13))
    if n["stars"]:
        o.append(stars_ring(x, y - 110, t, 74))
    return "".join(o)


def nibbo_bulges(n, t):
    """Nibbo's yellow face bulging down through the grate slots while he's smushed on top."""
    if not n["smush"]:
        return ""
    o = []
    sl = slots()
    jig = 1.0
    if t >= T_BOOP:
        jig = 1 + 0.25 * math.sin((t - T_BOOP) * 40) * math.exp(-(t - T_BOOP) * 6)
    grow = eout(seg(t, T_SMUSH, T_SMUSH + 0.2))
    for k, sx_ in enumerate(sl):
        if abs(sx_ - GRX) > 110:
            continue
        depth = (34 - 0.0018 * (sx_ - GRX) ** 2) * grow
        if depth <= 4:
            continue
        dd = depth * (jig if abs(sx_ - GRX) < 30 else 1)
        o.append(f'<path d="M{sx_-11:.1f} {SLAB_BOT-2} Q {sx_-12:.1f} {SLAB_BOT+dd:.1f} {sx_:.1f} {SLAB_BOT+dd:.1f} Q {sx_+12:.1f} {SLAB_BOT+dd:.1f} {sx_+11:.1f} {SLAB_BOT-2}Z" fill="#ffd23c" stroke="#3d2a12" stroke-width="4"/>')
    # eyes + cheeks on the two central bulges, nose bump
    cs = sorted(sl, key=lambda s: abs(s - GRX))[:4]
    cs.sort()
    if len(cs) >= 4 and grow > 0.5:
        ex1, ex2 = cs[0], cs[3]
        blink = 0.2 if T_BLINK + 0.05 <= t < T_BLINK + 0.17 else 1.0
        for ex_ in (ex1, ex2):
            o.append(f'<ellipse cx="{ex_:.1f}" cy="{SLAB_BOT+14:.1f}" rx="5" ry="{8*blink:.1f}" fill="#2a1a10"/><circle cx="{ex_+1.5:.1f}" cy="{SLAB_BOT+10:.1f}" r="2" fill="#fff"/>')
        o.append(f'<ellipse cx="{cs[1]:.1f}" cy="{SLAB_BOT+24:.1f}" rx="6" ry="4" fill="#ff7fa0" opacity="0.7"/><ellipse cx="{cs[2]:.1f}" cy="{SLAB_BOT+24:.1f}" rx="6" ry="4" fill="#ff7fa0" opacity="0.7"/>')
    return "".join(o)


def line_svg(pts, taut=True):
    if len(pts) < 2:
        return ""
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for a, b in zip(pts, pts[1:]):
        if taut:
            d += f" L{b[0]:.1f} {b[1]:.1f}"
        else:
            mx, my = (a[0] + b[0]) / 2, max(a[1], b[1]) + 30
            d += f" Q {mx:.1f} {my:.1f} {b[0]:.1f} {b[1]:.1f}"
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity="0.7"/>'
            f'<path d="{d}" fill="none" stroke="#f6f6ff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')


def fishing_line(t, b, r):
    """from the bill to the grate to the raccoon's paw."""
    if not b["vis"] and not (T_SMUSH <= t < T_GSNATCH):
        if not (T_STASH <= t < T_GRABNEW):
            pass
    paw = r["paws"][0] if r["paws"] and r["paws"][0] else (r["x"], r["y"] - 60)
    gtop, gbot = (GRX, ROAD + 2), (GRX, SLAB_BOT)
    if b["free"]:
        if T_LETGO <= t < T_SLOT:
            # dangling tail under the fluttering bill
            x, y = b["x"], b["y"]
            sw = 30 * math.sin((t - T_LETGO) * 5)
            return line_svg([(x, y + 10), (x - sw * 0.5, y + 70), (x + sw, y + 140)], taut=False)
        return ""
    if T_STASH <= t < T_GRABNEW:
        return ""
    if T_GONE <= t:
        return ""
    bx, by = b["x"], b["y"]
    if T_SMUSH - 0.05 <= t < T_GSNATCH:
        return line_svg([gbot, paw])
    if T_GRABNEW <= t < T_PUSH + 0.15:
        return ""
    slack = (T_RSPLASH - 0.1 <= t < T_YANK3) or (T_LETGO <= t)
    if T_LETGO > t >= T_GSNATCH:
        slack = False
    if T_PUSH + 0.15 <= t < T_LAND:
        slack = True
    pts = [(bx, by + 4), gtop, gbot, paw]
    if by > ROAD - 10:
        pts = [(bx, by), gbot, paw]
    return line_svg(pts, taut=not slack)


# ---------------------------------------------------------------- camera
CK = [(0.0, (560, 1690, 1.32)), (0.8, (560, 1665, 1.36)), (1.3, (560, 1640, 1.44)), (2.0, (560, 1700, 1.3)),
      (2.6, (570, 1690, 1.38)), (3.4, (620, 1690, 1.3)), (4.55, (580, 1700, 1.38)), (5.15, (540, 1700, 1.3)),
      (5.9, (600, 1700, 1.36)), (6.65, (580, 1730, 1.45)), (7.15, (560, 1880, 1.75)), (8.2, (560, 1880, 1.8)),
      (8.6, (540, 1660, 1.38)), (9.4, (520, 1640, 1.42)), (9.8, (540, 1700, 1.35)), (10.45, (560, 1840, 1.5)),
      (11.0, (500, 1720, 1.3)), (12.4, (480, 1730, 1.3)), (13.2, (480, 1730, 1.32)), (13.8, (430, 1600, 1.3)),
      (14.6, (430, 1560, 1.4)), (15.3, (470, 1520, 1.3)), (16.2, (400, 1440, 1.55)), (16.85, (430, 1520, 1.4)),
      (17.35, (570, 1880, 1.6)), (18.3, (610, 1930, 1.75)), (19.05, (580, 1880, 1.62)), (19.5, (540, 1690, 1.3)),
      (20.4, (520, 1660, 1.3)), (21.0, (550, 1710, 1.32)), (DUR, (555, 1730, 1.36))]


def shakes():
    return [(T_BONK, 12, 0.3), (T_HIP, 6, 0.2), (T_SIT, 8, 0.25), (T_RIP, 7, 0.25), (T_RSPLASH, 5, 0.2),
            (T_SMUSH, 10, 0.3), (T_LETGO, 4, 0.2), (T_CRASH, 14, 0.35), (T_FLOP, 9, 0.3)]


SHAKES = shakes()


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
def frame(t):
    ctx = Ctx()
    g, n, r = g_state(t), n_state(t), r_state(t)
    b = bill_state(t, g, n, r)
    L = [facade(t), atm_svg(t), sidewalk(t)]
    # underground section first (it sits below the sidewalk), then curb/road slab on top of it
    L.append(section(t))
    L.append(crate_svg())
    # raccoon (tail anchor drawn first)
    L.append(raccoon(r["x"], r["y"], 1.0, r["ex"], r["rot"], r["sx"], r["sy"], r["paws"], r["tail"], r["wet"], t, r["look"]))
    L.append(curb_and_road())
    L.append(nibbo_bulges(n, t))
    # shadows
    if g["y"] > GY - 80 and g["y"] < 1700:
        L.append(shadow(g["x"], min(GROUND, g["y"] + GR - 4), 120, 1.0))
    if n["y"] > NY - 90 and not n["smush"] and n["y"] < 1700:
        L.append(shadow(n["x"], min(GROUND, n["y"] + NR - 4), 100, 1.0))
    # bill on the floor (behind the characters) + line
    if b["vis"] and not b["front"]:
        L.append(bill_svg(b["x"], b["y"], b["rot"], b["sx"], b["sy"], 1.5))
    L.append(fishing_line(t, b, r))
    chars = [(n["layer"], "n"), (g["layer"], "g")]
    if n["smush"] or (T_YANK3 <= t < T_SMUSH):
        chars = [(0, "n"), (1, "g")]
    for _, who in sorted(chars):
        if who == "g":
            L.append(draw_grumpo(ctx, g, t))
        else:
            L.append(draw_nibbo(ctx, n, t))
    if b["vis"] and b["front"]:
        L.append(bill_svg(b["x"], b["y"], b["rot"], b["sx"], b["sy"], 1.25))
        # re-draw holding hands over the bill
        if T_NGRAB <= t < T_SMUSH and n["hands"]:
            L.append(hands_only([h for h in n["hands"] if h], NB, 13))
        if T_GSNATCH <= t < T_LETGO and g["hands"][0]:
            L.append(hands_only([g["hands"][0]], GFILL, 16))
        if (T_CATCH <= t < T_STASH or T_GRABNEW <= t < T_PUSH or t >= T_GONE) and r["paws"]:
            p0 = r["paws"][0]
            L.append(f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="9" fill="#3a3d4a" stroke="{OL}" stroke-width="4"/>')
    L.append(receipt_svg(t, (g["x"], g["y"], g["rot"])))

    FX = []
    FX.append(glint(B0[0] + 20, B0[1] - 10, seg(t, T_SPOT - 0.1, T_SPOT + 0.4), 0.9))
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 70, "!", seg(t, T_EXCL, T_EXCL + 0.45)))
    FX.append(symbol(n["x"] - 10, n["y"] - NR - 80, "!", seg(t, T_EXCL + 0.03, T_EXCL + 0.48)))
    if T_DIVE0 <= t < T_BONK:
        FX.append(speed_lines(g["x"] - 60, g["y"], 200, 0.8))
        FX.append(speed_lines(n["x"] + 60, n["y"], -20, 0.8))
    if T_YANK1 <= t < T_YANK1 + 0.2:
        FX.append(speed_lines(b["x"], b["y"] - 40, 90, 0.8))
    FX.append(impact(561, 1500, seg(t, T_BONK, T_BONK + 0.3)))
    FX.append(symbol(g["x"], g["y"] - GR - 70, "?", seg(t, T_Q, T_Q + 0.5)))
    FX.append(symbol(n["x"], n["y"] - NR - 80, "?", seg(t, T_Q + 0.05, T_Q + 0.55)))
    FX.append(bolt(g["x"] + 90, g["y"] - 20, n["x"] - 80, n["y"] - 10, seg(t, T_SUS, T_HIP0), t))
    FX.append(impact(700, 1590, seg(t, T_HIP, T_HIP + 0.25), "#ffffff"))
    FX.append(dust(560, B1[1] + 4, seg(t, T_SIT, T_SIT + 0.4)))
    FX.append(dust(910, GROUND, seg(t, T_NLAND, T_NLAND + 0.4)))
    if T_SIT + 0.2 <= t < T_RIP:
        for k in range(3):
            q = ((t - T_SIT) * 0.9 + k / 3) % 1
            FX.append(note(g["x"] + 90 + 40 * q + 20 * math.sin(q * 8), g["y"] - 40 - 150 * q, (1 - q) * 0.95, 0.85))
    if T_RIP <= t < T_RIP + 0.2:
        FX.append(speed_lines(b["x"], b["y"] - 30, 90, 0.9))
    if g["smoke"] > 0:
        bx, by = rot_pt(g["x"], g["y"] + GR * 0.8, g["x"], g["y"], g["rot"])
        FX.append(steam_puffs(bx, by, t, g["smoke"]))
    FX.append(splash_fx(650, WATER_Y, seg(t, T_RSPLASH, T_RSPLASH + 0.6)))
    FX.append(glint(B2[0] + 20, B2[1] - 20, seg(t, T_NSEE - 0.05, T_NSEE + 0.4), 0.9))
    FX.append(symbol(n["x"], n["y"] - NR - 80, "!", seg(t, T_NSEE, T_NSEE + 0.4)))
    if T_NZIP0 <= t < T_NGRAB:
        FX.append(speed_lines(n["x"] + 60, n["y"], 180, 0.8))
    if T_NGRAB + 0.1 <= t < T_YANK3:
        for k in range(3):
            q = ((t - T_NGRAB) * 1.4 + k / 3) % 1
            FX.append(heart(n["x"] - 60 + 60 * k, n["y"] - 110 - 120 * q, 1.0, 1 - q))
    FX.append(impact(GRX, ROAD - 10, seg(t, T_SMUSH, T_SMUSH + 0.3), "#ffffff"))
    FX.append(symbol(RX + 70, RY - 130, "!", seg(t, T_RSTR0, T_RSTR0 + 0.4), "#ffd23a"))
    FX.append(glint(GRX, SLAB_BOT + 30, seg(t, T_BOOP, T_BOOP + 0.3), 0.6))
    FX.append(glint(500, 1320, seg(t, T_GSNATCH + 0.3, T_GSNATCH + 0.8), 1.1))
    FX.append(symbol(n["x"] - 30, n["y"] - NR - 80, "!", seg(t, T_NPOINT, T_NPOINT + 0.5)))
    FX.append(symbol(g["x"], g["y"] - GR - 80, "!", seg(t, T_GSEE, T_GSEE + 0.5)))
    if T_TUG0 + 0.2 <= t < T_LETGO:
        FX.append(sweat(g["x"] - 80, g["y"] - 90, ((t - T_TUG0) * 1.6) % 1, 0.9))
        FX.append(sweat(RX + 60, r["y"] - 30, ((t - T_TUG0) * 1.7 + 0.5) % 1, 0.6))
    FX.append(impact(RX, SLAB_BOT + 10, seg(t, T_RUP, T_RUP + 0.25), "#ffffff"))
    if T_LETGO <= t < T_CRASH:
        FX.append(speed_lines(g["x"] + 60, g["y"] + 40, -60, 0.8))
        FX.append(speed_lines(n["x"] + 50, n["y"] + 40, -70, 0.8))
    FX.append(impact(GWALL[0], 1400, seg(t, T_CRASH, T_CRASH + 0.35)))
    FX.append(impact(NWALL[0], 1410, seg(t, T_CRASH + 0.03, T_CRASH + 0.38), "#ffffff"))
    FX.append(heart(386, 1215, 1.0 + 0.4 * seg(t, T_CLASP, T_CLASP + 0.3), seg(t, T_CLASP, T_CLASP + 0.15) * (1 - seg(t, T_AWK + 0.3, T_LETH))))
    if T_CLASP <= t < T_LETH:
        FX.append(f'<circle cx="374" cy="1274" r="21" fill="{NB}" stroke="{OL}" stroke-width="5"/><circle cx="396" cy="1268" r="24" fill="{GFILL}" stroke="{OL}" stroke-width="5"/>'
                  f'<path d="M384 1252 q6 14 0 30" fill="none" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>')
    if T_AWK <= t < T_LETH:
        FX.append(sweat(g["x"] + 70, g["y"] - 100, seg(t, T_AWK, T_LETH), 0.9))
        FX.append(sweat(n["x"] - 60, n["y"] - 80, seg(t, T_AWK + 0.1, T_LETH), 0.8))
    if T_KISS0 <= t < T_STASH + 0.3:
        for k in range(3):
            q = ((t - T_KISS0) * 1.4 + k / 3) % 1
            FX.append(heart(RX - 50 + 50 * k, RY - 90 - 90 * q, 0.8, 1 - q))
    FX.append(glint(PILE[0], PILE[1] - 90, seg(t, T_STASH, T_STASH + 0.45), 1.0))
    FX.append(glint(B0[0] + 20, B0[1] - 10, seg(t, T_LAND, T_LAND + 0.45), 1.0))
    FX.append(symbol(g["x"], g["y"] - GR - 70, "!", seg(t, T_NOTICE2, T_NOTICE2 + 0.45)))
    FX.append(symbol(n["x"], n["y"] - NR - 80, "!", seg(t, T_NOTICE2 + 0.03, T_NOTICE2 + 0.48)))
    FX.append(bolt(n["x"] + 80, n["y"] - 10, g["x"] - 90, g["y"] - 10, seg(t, T_LOOK2, T_DIVE2), t))
    if T_YANK4 <= t < T_GONE:
        FX.append(speed_lines(b["x"], b["y"] - 30, 70, 0.9))
    FX.append(dust(560, 1700, seg(t, T_FLOP, T_FLOP + 0.5), 1.4))
    if T_DIVE2 <= t < T_FLOP:
        FX.append(speed_lines(g["x"] - 70, g["y"], 210, 0.8))
        FX.append(speed_lines(n["x"] - 70, n["y"], 200, 0.8))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="#ff9a4a" opacity="0.05"/><rect width="{W}" height="{H}" fill="url(#vig)"/>'
           + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "Finders keepers:", "FREE $20 BILL!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.5, 1.3)
    sfx(0.05, "hop", 0.5, 0.9); sfx(0.1, "hop", 0.5, 1.4)
    sfx(T_SPOT, "shine", 0.8, 1.0)
    sfx(T_EXCL, "blip", 0.6, 1.1); sfx(T_EXCL + 0.04, "blip", 0.5, 1.6)
    sfx(T_DIVE0, "whoosh", 0.8, 1.0); sfx(T_DIVE0 + 0.02, "whoosh", 0.6, 1.5)
    sfx(T_YANK1, "zip", 0.9, 1.2); sfx(T_YANK1 + 0.02, "paper_slide", 0.6, 1.2)
    sfx(T_BONK, "bonk", 1.1, 0.9); sfx(T_BONK + 0.02, "bonk", 0.7, 1.4)
    sfx(T_BONK + 0.1, "tweet", 0.5, 1.2)
    sfx(T_FALL1, "thud", 0.8, 1.0); sfx(T_FALL1 + 0.04, "thud", 0.6, 1.4)
    sfx(1.6, "laugh", 0.45, 2.0)
    sfx(T_Q, "blip_down", 0.5, 1.0)
    sfx(T_SUS, "zap", 0.7, 1.0); sfx(T_SUS + 0.05, "grumble", 0.5, 1.0)
    sfx(T_HIP0, "whoosh", 0.6, 1.1)
    sfx(T_HIP, "rubber_bump", 1.0, 1.0); sfx(T_HIP + 0.02, "yelp", 0.6, 1.6); sfx(T_HIP + 0.05, "fall_whistle", 0.4, 1.6)
    sfx(T_SIT, "thud", 1.0, 0.8); sfx(T_SIT + 0.03, "squish", 0.5, 0.9)
    sfx(T_NLAND, "plop", 0.7, 1.2)
    sfx(T_SIT + 0.25, "innocent_whistle", 0.6, 1.0)
    sfx(T_TUG_A, "strain", 0.5, 1.8); sfx(T_TUG_A, "paper_slide", 0.4, 0.9)
    sfx(T_TUG_B, "strain", 0.6, 1.7); sfx(T_TUG_B, "paper_slide", 0.4, 0.8)
    sfx(T_TUG_B + 0.1, "blip", 0.3, 0.8)
    sfx(4.45, "grumble", 0.4, 1.8)
    sfx(T_RIP, "zip", 1.1, 0.9); sfx(T_RIP, "rip", 0.6, 1.4)
    sfx(T_RIP + 0.04, "sizzle", 0.9, 1.0)
    sfx(T_HOT, "yelp", 0.9, 0.8); sfx(T_HOT + 0.05, "boing", 0.6, 0.8)
    for k, tt in enumerate((5.12, 5.36, 5.58, 5.78)):
        sfx(tt, "hop", 0.5, 1.0 + 0.1 * k); sfx(tt + 0.02, "yelp", 0.35, 1.0 + 0.1 * k)
    sfx(T_RIP + 0.05, "whoosh", 0.4, 1.8)
    sfx(T_RSPLASH, "splash", 0.9, 1.3); sfx(T_RSPLASH + 0.2, "bubbles", 0.4, 1.4)
    sfx(4.95, "laugh", 0.7, 1.5)
    sfx(T_RUP0 + 0.2, "drip", 0.5, 1.2); sfx(T_RUP0 + 0.6, "drip", 0.4, 1.4)
    sfx(T_NSEE - 0.02, "shine", 0.6, 1.1)
    sfx(T_NZIP0, "zoom", 0.7, 1.4)
    sfx(T_NGRAB, "crinkle", 0.6, 1.2); sfx(T_NGRAB + 0.1, "kiss", 0.5, 1.4)
    sfx(T_YANK3 - 0.25, "grumble", 0.4, 2.0)
    sfx(T_YANK3, "zip", 1.0, 0.8); sfx(T_YANK3 + 0.03, "yelp", 0.6, 1.7)
    sfx(T_SMUSH, "squish", 1.0, 1.0); sfx(T_SMUSH + 0.02, "clank", 0.7, 1.0); sfx(T_SMUSH + 0.05, "metal_crash", 0.3, 1.4)
    sfx(T_SMUSH + 0.1, "laugh", 0.7, 0.9)
    sfx(T_RSTR0, "stretch", 0.5, 1.5)
    sfx(T_BLINK + 0.05, "blip", 0.4, 1.8)
    sfx(T_BOOP, "squeak", 0.9, 1.2); sfx(T_BOOP + 0.02, "boing", 0.4, 1.8)
    sfx(T_GWALK0, "footfall", 0.4, 1.0); sfx(T_GWALK0 + 0.2, "footfall", 0.4, 1.1)
    sfx(T_GSNATCH, "crinkle", 0.7, 1.0); sfx(T_GSNATCH + 0.3, "shine", 0.7, 1.0); sfx(T_GSNATCH + 0.35, "cheer", 0.4, 1.4)
    sfx(T_NPEEL, "squish", 0.6, 1.3); sfx(T_NPEEL + 0.05, "pop", 0.6, 1.0)
    sfx(T_NPOINT, "blip", 0.6, 1.6)
    sfx(T_GSEE, "gasp", 0.7, 0.9)
    sfx(T_FOL0, "slide_down", 0.5, 1.0)
    sfx(T_WAVE0 + 0.05, "laugh", 0.6, 1.9)
    sfx(T_GRED, "grumble", 0.8, 0.8); sfx(T_GRED + 0.05, "steam", 0.5, 1.0)
    sfx(T_TUG0, "strain", 0.8, 0.9)
    sfx(T_RUP, "zip", 0.7, 0.7); sfx(T_RUP + 0.02, "clank", 0.8, 1.2); sfx(T_RUP + 0.04, "squish", 0.5, 1.6)
    sfx(T_TAIL, "stretch", 0.7, 1.0); sfx(T_TAIL + 0.1, "squeak", 0.4, 0.8)
    for k in range(5):
        sfx(T_TUG0 + 0.3 + k * 0.45, "strain", 0.45, 0.9 + 0.1 * (k % 2))
    sfx(T_NRUN, "zoom", 0.5, 1.6); sfx(T_NJOIN, "plop", 0.5, 1.4)
    sfx(T_NJOIN + 0.1, "strain", 0.5, 1.7)
    sfx(T_GLANCE, "blip", 0.5, 1.3); sfx(T_GLANCE + 0.15, "tink", 0.4, 1.2)
    sfx(T_LETGO, "twang", 1.0, 1.0); sfx(T_LETGO + 0.02, "boing", 0.6, 0.9)
    sfx(T_LETGO + 0.03, "yelp", 0.6, 0.9); sfx(T_LETGO + 0.05, "yelp", 0.5, 1.6)
    sfx(T_LETGO + 0.08, "whoosh", 0.8, 0.9)
    sfx(T_CRASH, "metal_crash", 1.0, 1.0); sfx(T_CRASH, "bonk", 0.9, 0.8); sfx(T_CRASH + 0.03, "clank", 0.7, 1.3)
    for k in range(3):
        sfx(T_ERR + k * 0.25, "error_beep", 0.6, 1.0)
    sfx(T_CRASH + 0.2, "tweet", 0.5, 1.1)
    sfx(T_RCPT0, "printer", 0.7, 1.0)
    sfx(T_RCPT1, "paper_fold", 0.6, 1.1); sfx(T_RCPT1 + 0.2, "plop", 0.3, 1.8)
    sfx(T_BTOP, "flutter", 0.6, 1.0); sfx(15.0, "flutter", 0.5, 1.1); sfx(15.9, "flutter", 0.5, 1.0)
    sfx(T_CLASP, "clap", 0.8, 1.0)
    sfx(T_AWK, "blip_down", 0.5, 0.8)
    sfx(T_LETH, "whoosh", 0.4, 1.6); sfx(T_LETH + 0.05, "shaker", 0.3, 1.2)
    sfx(16.75, "flutter", 0.4, 1.2)
    sfx(T_SLOT, "paper_slide", 0.7, 1.3); sfx(T_SLOT + 0.02, "zip", 0.4, 1.6)
    sfx(T_CATCH, "crinkle", 0.6, 1.2)
    sfx(T_KISS0 + 0.1, "kiss", 0.8, 1.2); sfx(T_KISS0 + 0.25, "kiss", 0.6, 1.4)
    sfx(T_STASH, "ka_ching", 0.9, 1.0); sfx(T_STASH + 0.05, "coin", 0.6, 1.2); sfx(T_STASH + 0.15, "coin", 0.5, 1.5)
    sfx(T_STASH + 0.3, "laugh", 0.6, 1.9)
    sfx(T_GRABNEW, "crinkle", 0.5, 1.4)
    sfx(T_TIE0, "knit", 0.5, 1.4)
    sfx(T_PUSH, "stretch", 0.4, 1.8); sfx(T_PUSH + 0.15, "pop", 0.6, 1.2)
    sfx(T_PUSH + 0.2, "flutter", 0.5, 1.3)
    sfx(T_LAND, "paper_slide", 0.5, 1.6); sfx(T_LAND + 0.02, "shine", 0.8, 1.1)
    sfx(T_NOTICE2, "blip", 0.6, 1.1); sfx(T_NOTICE2 + 0.04, "blip", 0.5, 1.6)
    sfx(T_LOOK2, "zap", 0.7, 1.0)
    sfx(T_DIVE2, "whoosh", 0.8, 1.0); sfx(T_DIVE2 + 0.02, "whoosh", 0.6, 1.5)
    sfx(T_YANK4, "zip", 1.0, 1.1); sfx(T_YANK4 + 0.15, "paper_slide", 0.5, 1.5)
    sfx(T_FLOP, "thud", 1.0, 0.8); sfx(T_FLOP + 0.02, "thud", 0.8, 1.3); sfx(T_FLOP + 0.04, "squish", 0.5, 0.9)
    sfx(T_GONE + 0.05, "crinkle", 0.5, 1.3)
    sfx(T_WINK - 0.15, "kiss", 0.5, 1.3)
    sfx(T_WINK, "ding", 0.6, 1.5); sfx(T_WINK + 0.1, "laugh", 0.5, 2.0)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
