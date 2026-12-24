"""Grumpo & Nibbo — Episode 75: 1 Candle, 2 Wishes (birthday party room, 60 fps).

Front view of a party room in the evening: teal wall with bunting + streamers, a red fire extinguisher on the
left wall, a balloon bunch tied to a chair on the right, a low round party table in the middle with ONE cake
and ONE striped candle. Both wear party hats. 1 thing, 2 people: whoever blows it out gets the wish.
Structure E (one gag that keeps escalating): the candle is a TRICK candle that keeps re-lighting itself.
Ending: they make peace and blow it out together (then a cheeky last snuff).
  0. t=0: both lean in from the two sides and take a huge breath at the same time; eyes slide -> glare.
  1. Both blow from opposite sides: the gusts cancel, the flame is pinched thin but survives; both deflate.
  2. Grumpo belly-bumps Nibbo into the balloon bunch, tiny smug 'pff' -> out. Wish pose... FWIP: it relights.
  3. Grumpo blows faster and faster: out-relight-out-relight... hyperventilates, gets dizzy, plops down.
  4. Nibbo's party blower BRRRT unrolls -> out. Wish pose... FWIP. Grumpo laughs on the floor.
  5. Grumpo grabs the fire extinguisher off the wall: FSSHHH, foam buries the cake, the table and Nibbo.
     Silence... the candle pushes up out of the foam and FWIP relights. The extinguisher coughs empty.
  6. Foam slides off Nibbo. Sigh. Nibbo hops onto Grumpo's head (squashing his hat), nod, nod, both blow the
     SAME way -> out... tick, tick, tick... it stays out, the smoke curls into a heart. Joint wish.
     The candle sneaks back on — Nibbo peeks with one eye and drops his party hat over it like a snuffer. Wink.
Hook: "1 candle, 2 wishes:" / "WHO BLOWS IT?"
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

FLOOR = 1585.0
GROUND = 1730.0
GY = GROUND - GR + 4
NY = GROUND - NR + 4
TX = 560.0                      # table / cake centre x
TTOP = 1662.0                   # table top (ellipse centre)
CB, CH, CW = 1652.0, 92.0, 224.0  # cake bottom, height, width
CTOP = CB - CH                  # 1560
WICK_Y0 = CTOP - 62             # candle top before the foam
GX0, NX0 = 350.0, 780.0
EXT = (150.0, 1450.0)           # extinguisher on the wall (centre)
BAL = (1000.0, 1600.0)          # balloon chair seat centre

# ---------------------------------------------------------------- timeline
T_NOTICE = 0.72
T_BOLT = 0.92
T_BB0, T_BB1 = 1.3, 2.3
T_GASP = 2.3
T_GLARE = 2.55
T_BUMP = 2.88
T_NHIT = 3.22
T_NSIT = 3.6
T_GPUFF = 3.62
T_OUT1 = 3.72
T_WISH0, T_WISH1 = 3.95, 4.7
T_RL1 = 4.78
T_GSEE = 4.98
T_NLOL0, T_NLOL1 = 5.1, 5.9
BLOWS = [5.85, 6.2, 6.5, 6.75, 6.95, 7.12]
T_DIZZY = 7.3
T_PLOP = 7.85
T_NUP = 7.45
T_NGRAB = 7.6
T_NHOP0, T_NHOP1 = 7.85, 8.35
T_HORN = 8.5
T_OUT_H = 8.66
T_HORN1 = 8.95
T_NWISH0, T_NWISH1 = 9.05, 9.6
T_RL_H = 9.7
T_GLOL0, T_GLOL1 = 9.9, 10.5
T_GIDEA = 10.6
T_GRUN0, T_GGRAB, T_GBACK = 10.85, 11.18, 11.55
T_NSEE = 11.45
T_BLAST0, T_BLAST1 = 11.75, 12.85
T_COVER = 12.0
T_POKE0, T_POKE1 = 13.3, 13.6
T_RL_F = 13.78
T_GSHOCK = 13.88
T_SPUT = 14.05
T_DROP = 14.45
T_NOUT0, T_NOUT1 = 14.35, 14.85
T_LOOK = 14.95
T_SIGH = 15.2
T_NJ0, T_NJ1 = 15.5, 16.05
T_NOD = (16.2, 16.45)
T_INH2 = 16.6
T_JB = 16.98
T_OUT_J = 17.1
T_TICK = (17.6, 17.95, 18.3)
T_HEART = 18.55
T_CHEER = 18.85
T_WISH2 = 19.15
T_RL_LAST = 20.0
T_NPEEK = 20.2
T_HAT0, T_HAT1 = 20.35, 20.62
T_WINK = 20.95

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


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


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
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#0c0a1e" stop-opacity="0"/><stop offset="1" stop-color="#0c0a1e" stop-opacity="0.45"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a6f86"/><stop offset="1" stop-color="#3f8fa6"/></linearGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b8784a"/><stop offset="1" stop-color="#8a5432"/></linearGradient>'
    '<radialGradient id="fglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe9a0" stop-opacity="0.75"/><stop offset="0.5" stop-color="#ffc04a" stop-opacity="0.25"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="fl_o" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe066"/><stop offset="1" stop-color="#ff7a1a"/></linearGradient>'
    '<linearGradient id="balg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.55"/><stop offset="0.4" stop-color="#ffffff" stop-opacity="0"/></linearGradient>'
)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = INK
    base = mix_hex("#9466e0", "#ff6a52", red)
    puffc = mix_hex("#b08af0", "#ff9a80", red)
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
    cheeks = (f'<ellipse cx="-72" cy="62" rx="34" ry="28" fill="{puffc}" stroke="{OL}" stroke-width="4"/>'
              f'<ellipse cx="72" cy="62" rx="34" ry="28" fill="{puffc}" stroke="{OL}" stroke-width="4"/>'
              '<ellipse cx="-80" cy="52" rx="10" ry="6" fill="#fff" opacity="0.5"/><ellipse cx="64" cy="52" rx="10" ry="6" fill="#fff" opacity="0.5"/>')
    if kind == "inhale":
        o.append(eyes_w + brows_up + cheeks + f'<path d="M-12 74 q12 -6 24 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "inhale_side":   # breath held, eyes slid to the right (toward Nibbo)
        o.append(eyes_w + brows_angry + cheeks + f'<path d="M-12 74 q12 -6 24 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "blow":
        o.append(cover + squeeze + brows_angry + cheeks + f'<ellipse cx="14" cy="74" rx="14" ry="12" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "puff":          # small smug one-cheek puff
        o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M-60 16 h44 v-24 h-44z" fill="{base}"/><path d="M-58 12 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><circle cx="{42+lx*6:.1f}" cy="{20+ly*6:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M-72 -30 Q -44 -22 -16 -12 M16 -40 Q 44 -50 72 -36" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<ellipse cx="70" cy="62" rx="26" ry="22" fill="{puffc}" stroke="{OL}" stroke-width="4"/>'
                 f'<ellipse cx="30" cy="72" rx="8" ry="7" fill="#4a0a14" stroke="{ink}" stroke-width="5"/>')
    elif kind == "deflate":
        o.append(eyes_w.replace('r="8"', 'r="6"') + brows_up + f'<path d="M-30 76 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "wish":
        o.append(cover + closed_calm + brows_flat + f'<path d="M-26 66 q28 22 54 -2" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "laugh":
        o.append(cover + closed_happy + brows_up + f'<path d="M-36 60 q36 50 72 0z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-20 84 q20 12 40 0" fill="#ff7a9a"/>')
    elif kind == "dizzy":
        o.append(cover + f'<path d="M-54 0 l32 32 M-22 0 l-32 32 M22 0 l32 32 M54 0 l-32 32" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 + brows_up + f'<path d="M-30 74 q10 -12 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "twitch":        # dead-eyed stare at the relit candle
        o.append(f'<ellipse cx="-38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="25" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*8:.1f}" cy="{18+ly*8:.1f}" r="5" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{18+ly*8:.1f}" r="5" fill="{ink}"/>'
                 f'<path d="M-60 16 h44 v-20 h-44z" fill="{base}"/><path d="M-58 12 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 + brows_flat + f'<path d="M-30 76 h60" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "content":
        o.append(cover + closed_happy + brows_flat + f'<path d="M-30 64 q32 26 62 -4" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "sigh":
        o.append(cover + closed_calm + brows_up + f'<ellipse cx="0" cy="74" rx="16" ry="10" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "hold":          # holding breath, staring at the wick
        o.append(eyes_w + brows_up + f'<ellipse cx="-72" cy="62" rx="22" ry="18" fill="{puffc}" stroke="{OL}" stroke-width="4"/><ellipse cx="72" cy="62" rx="22" ry="18" fill="{puffc}" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M-12 74 h24" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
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
    puff = ('<circle cx="-26" cy="14" r="11" fill="#ffe27a" stroke="#3d2a12" stroke-width="2.5"/><circle cx="26" cy="14" r="11" fill="#ffe27a" stroke="#3d2a12" stroke-width="2.5"/>'
            '<ellipse cx="-28" cy="15" rx="7" ry="4" fill="#ff7fa0" opacity="0.6"/><ellipse cx="28" cy="15" rx="7" ry="4" fill="#ff7fa0" opacity="0.6"/>')
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    calm = f'<path d="M-21 -5 q7 7 14 0 M7 -5 q7 7 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    squeeze = f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    up_b = f'<path d="M-24 -20 q7 -5 14 -2 M24 -20 q-7 -5 -14 -2" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "inhale":
        o.append(big + up_b + puff + f'<path d="M-5 17 h10" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "inhale_side":
        o.append(eyes + det_b + puff + f'<path d="M-5 17 h10" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "blow":
        o.append(squeeze + det_b + puff + f'<ellipse cx="-6" cy="17" rx="6" ry="5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "deflate":
        o.append(eyes + up_b + f'<path d="M-12 16 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "horn":          # mouthpiece in mouth, eyes squeezed
        o.append(squeeze + cheeks + puff)
    elif kind == "horn_open":
        o.append(eyes + cheeks + puff)
    elif kind == "wish":
        o.append(cheeks + calm + f'<path d="M-9 13 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "wow":
        o.append(big + cheeks + f'<ellipse cx="0" cy="20" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sigh":
        o.append(cheeks + calm + up_b + f'<ellipse cx="0" cy="16" rx="5" ry="4" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "hold":
        o.append(big + up_b + puff + f'<path d="M-5 17 h10" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "peek":          # one eye open (right), other closed, sly smile
        o.append(cheeks + f'<path d="M-21 -5 q7 7 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<ellipse cx="{14+lx*3:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><circle cx="{16+lx*3:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>'
                 f'<path d="M-12 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wink":
        o.append(cheeks + f'<path d="M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "eyes":          # just eyes (inside the foam)
        bl = 1.0 if (t * 1.7) % 1 > 0.1 else 0.15
        o.append(f'<ellipse cx="-14" cy="-4" rx="6" ry="{8*bl:.1f}" fill="{d}"/><ellipse cx="14" cy="-4" rx="6" ry="{8*bl:.1f}" fill="{d}"/>')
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


def dust(x, y, p, s=1.0, col="#f4e6d8", st="#b89a80"):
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


def gust(x0, y0, x1, y1, p, t, strength=1.0, seed=1):
    """breath stream from a mouth to a target: wavy wind lines with travelling dashes + little puffs."""
    if p <= 0 or strength <= 0:
        return ""
    o = []
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L, dx / L
    reach = min(1.0, p * 3.0)
    ex, ey = x0 + dx * reach, y0 + dy * reach
    for k in range(3):
        off = (k - 1) * 18 * strength
        w = 6 * strength + 2
        ph = t * 9 + k * 1.7
        mx = (x0 + ex) / 2 + nx * (off + 16 * math.sin(ph))
        my = (y0 + ey) / 2 + ny * (off + 16 * math.sin(ph))
        d = f"M{x0+nx*off*0.3:.1f} {y0+ny*off*0.3:.1f} Q {mx:.1f} {my:.1f} {ex+nx*off:.1f} {ey+ny*off:.1f}"
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="{w+5:.1f}" stroke-linecap="round" stroke-dasharray="46 30" stroke-dashoffset="{-t*420 - k*25:.0f}" opacity="0.55"/>'
                 f'<path d="{d}" fill="none" stroke="#ffffff" stroke-width="{w:.1f}" stroke-linecap="round" stroke-dasharray="46 30" stroke-dashoffset="{-t*420 - k*25:.0f}"/>')
    rnd = random.Random(seed)
    for k in range(4):
        q = ((t * 2.2 + rnd.random()) % 1) * reach
        px, py = x0 + dx * q + nx * rnd.uniform(-20, 20), y0 + dy * q + ny * rnd.uniform(-20, 20)
        o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{(8 + 12*q)*strength:.1f}" fill="#ffffff" stroke="{OL}" stroke-width="3" opacity="{0.8*(1-q):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- room
def bunting(y0, t):
    o = []
    cols = ["#ff5a6e", "#ffd23a", "#4ac8ff", "#7be08a", "#b48af0"]
    for side, (xa, xb) in enumerate(((-300, 560), (560, 1420))):
        n = 9
        o.append(f'<path d="M{xa} {y0} Q {(xa+xb)/2} {y0+110} {xb} {y0}" fill="none" stroke="{OL}" stroke-width="5"/>')
        for k in range(n):
            q = (k + 0.5) / n
            x = lerp(xa, xb, q)
            y = y0 + 110 * 4 * q * (1 - q) * 0.5 * 2 * 0.5 + 0 * t
            y = (1 - q) ** 2 * y0 + 2 * (1 - q) * q * (y0 + 110) + q * q * y0
            sw = 3 * math.sin(t * 2 + k + side)
            o.append(f'<path d="M{x-24:.1f} {y:.1f} L{x+24:.1f} {y:.1f} L{x+sw:.1f} {y+52:.1f}Z" fill="{cols[(k+side*2)%5]}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    return "".join(o)


def extinguisher_svg(x, y, rot=0.0, hose=None, s=1.0):
    """red fire extinguisher, centre (x, y). hose: (nx, ny) nozzle point in world coords (None = hose on its side)."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">']
    o.append(f'<rect x="-30" y="-70" width="60" height="150" rx="24" fill="#d8262e" stroke="{OL}" stroke-width="6"/>'
             '<rect x="-30" y="-10" width="60" height="44" fill="#f2f2f2" opacity="0.92"/>'
             f'<path d="M-30 -10 h60 M-30 34 h60" stroke="{OL}" stroke-width="3" opacity="0.5"/>'
             # flame icon on the label
             '<path d="M0 26 q-14 -4 -12 -16 q2 -8 8 -12 q-1 7 4 9 q2 -9 8 -12 q-1 8 4 12 q4 6 0 13 q-4 6 -12 6z" fill="#ff7a1a" stroke="#a3240a" stroke-width="2"/>'
             '<path d="M-20 -60 q-6 30 0 60" stroke="#ff8a8a" stroke-width="8" fill="none" stroke-linecap="round" opacity="0.7"/>'
             f'<rect x="-12" y="-92" width="24" height="24" rx="4" fill="#3a3a44" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-6 -92 l-26 -14 h-10" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
             f'<circle cx="14" cy="-84" r="9" fill="#ffffff" stroke="{OL}" stroke-width="4"/><path d="M14 -84 l5 -4" stroke="#d8262e" stroke-width="3"/>')
    o.append('</g>')
    if hose is None:
        hx0, hy0 = rot_pt(x + 12 * s, y - 88 * s, x, y, rot)
        o.append(f'<path d="M{hx0:.1f} {hy0:.1f} q 34 10 30 60 q -4 50 -24 70" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/>'
                 f'<path d="M{hx0:.1f} {hy0:.1f} q 34 10 30 60 q -4 50 -24 70" fill="none" stroke="#2a2a32" stroke-width="7" stroke-linecap="round"/>')
    else:
        hx0, hy0 = rot_pt(x + 12 * s, y - 88 * s, x, y, rot)
        nx, ny = hose
        o.append(f'<path d="M{hx0:.1f} {hy0:.1f} Q {hx0+40:.1f} {hy0-50:.1f} {nx:.1f} {ny:.1f}" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/>'
                 f'<path d="M{hx0:.1f} {hy0:.1f} Q {hx0+40:.1f} {hy0-50:.1f} {nx:.1f} {ny:.1f}" fill="none" stroke="#2a2a32" stroke-width="7" stroke-linecap="round"/>'
                 f'<g transform="translate({nx:.1f} {ny:.1f})"><path d="M-6 -12 L 30 -18 L 30 18 L -6 12Z" fill="#2a2a32" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')
    return "".join(o)


def rot_pt(x, y, cx, cy, ang):
    a = math.radians(ang)
    dx, dy = x - cx, y - cy
    return cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)


BALLOONS = [(-40, -330, "#ff5a6e", 62), (45, -360, "#4ac8ff", 58), (5, -440, "#ffd23a", 56), (85, -270, "#7be08a", 50), (-80, -250, "#b48af0", 48)]


def balloon_wob(t):
    if t < T_NHIT:
        return 0.0, 0.0
    k = t - T_NHIT
    return 46 * math.sin(k * 11) * math.exp(-k * 2.6), -30 * abs(math.sin(k * 9)) * math.exp(-k * 3)


def balloons_svg(t):
    bx, by = BAL
    wx, wy = balloon_wob(t)
    o = []
    # chair (side-on-ish front view)
    o.append(f'<rect x="{bx-70}" y="{by-170}" width="16" height="{GROUND-by+170+4}" rx="6" fill="#e07a4a" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{bx+54}" y="{by-170}" width="16" height="{GROUND-by+170+4}" rx="6" fill="#e07a4a" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{bx-76}" y="{by-180}" width="152" height="40" rx="12" fill="#f29a64" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{bx-86}" y="{by-14}" width="172" height="30" rx="10" fill="#f29a64" stroke="{OL}" stroke-width="5"/>')
    for k, (dx, dy, col, r) in enumerate(BALLOONS):
        f = 1 - 0.15 * k
        cx = bx + dx + wx * f + 6 * math.sin(t * 1.3 + k)
        cy = by + dy + wy * f + 5 * math.sin(t * 1.1 + k * 2)
        o.append(f'<path d="M{bx:.1f} {by-150:.1f} Q {(bx+cx)/2 + 20:.1f} {(by-150+cy+r)/2:.1f} {cx:.1f} {cy+r+10:.1f}" fill="none" stroke="#f4f4f4" stroke-width="3"/>')
    for k, (dx, dy, col, r) in enumerate(BALLOONS):
        f = 1 - 0.15 * k
        cx = bx + dx + wx * f + 6 * math.sin(t * 1.3 + k)
        cy = by + dy + wy * f + 5 * math.sin(t * 1.1 + k * 2)
        o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r*0.88:.1f}" ry="{r:.1f}" fill="{col}" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r*0.88:.1f}" ry="{r:.1f}" fill="url(#balg)"/>'
                 f'<path d="M{cx-7:.1f} {cy+r+10:.1f} l7 -12 l7 12z" fill="{col}" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>')
    return "".join(o)


def confetti_wall():
    rnd = random.Random(11)
    o = []
    cols = ["#ffd23a", "#ff8fb0", "#ffffff", "#9fe7ff"]
    for k in range(70):
        x = rnd.uniform(-300, 1400)
        y = rnd.uniform(900, FLOOR - 40)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(4,8):.1f}" fill="{cols[k%4]}" opacity="0.28"/>')
    return "".join(o)


def foreground(t):
    o = []
    rnd = random.Random(7)
    cols = ["#ffd23a", "#ff5a6e", "#4ac8ff", "#7be08a", "#ffffff", "#b48af0"]
    for k in range(60):
        x = rnd.uniform(-200, 1300)
        y = rnd.uniform(GROUND + 60, 2250)
        o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="14" height="7" rx="3" fill="{cols[k%6]}" transform="rotate({rnd.uniform(0,180):.0f} {x:.0f} {y:.0f})" opacity="0.9"/>')
    # wrapped gifts in the front corners
    for gx, gy, w, h, col, rib in ((150.0, 1990.0, 210, 150, "#ff5a6e", "#ffd23a"), (330.0, 2020.0, 130, 100, "#4ac8ff", "#ffffff"),
                                   (960.0, 1985.0, 190, 170, "#7be08a", "#ff5a6e"), (790.0, 2030.0, 120, 90, "#ffd23a", "#b48af0")):
        o.append(f'<ellipse cx="{gx}" cy="{gy+4}" rx="{w*0.62:.0f}" ry="18" fill="#1a1028" opacity="0.25"/>'
                 f'<rect x="{gx-w/2}" y="{gy-h}" width="{w}" height="{h}" rx="8" fill="{col}" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="{gx-w/2-8}" y="{gy-h-24}" width="{w+16}" height="30" rx="8" fill="{col}" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="{gx-12}" y="{gy-h-24}" width="24" height="{h+24}" fill="{rib}" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{gx} {gy-h-24} q-40 -40 -50 -6 q10 22 50 6 q40 16 50 -6 q-10 -34 -50 6z" fill="{rib}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<rect x="{gx-w/2+10}" y="{gy-h+8}" width="{w*0.18:.0f}" height="{h-20}" rx="5" fill="#ffffff" opacity="0.22"/>')
    # a party cup on its side
    o.append(f'<path d="M560 1905 l70 -22 l14 44 l-70 22z" fill="#ff8fb0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<ellipse cx="637" cy="1905" rx="12" ry="24" transform="rotate(-18 637 1905)" fill="#fff2f6" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def room(t):
    o = [f'<rect x="-900" y="-600" width="2900" height="{FLOOR+600}" fill="url(#wallg)"/>']
    # wainscot stripes
    for x in range(-880, 2000, 90):
        o.append(f'<path d="M{x} -600 V{FLOOR}" stroke="#4b9cb2" stroke-width="30" opacity="0.28"/>')
    o.append(confetti_wall())
    # window with evening sky (behind the table, high)
    wx0, wx1, wy0, wy1 = 420.0, 700.0, 1060.0, 1300.0
    o.append(f'<rect x="{wx0-18}" y="{wy0-18}" width="{wx1-wx0+36}" height="{wy1-wy0+36}" rx="10" fill="#f4e6cc" stroke="{OL}" stroke-width="7"/>'
             f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="#3a3f8a"/>'
             f'<rect x="{wx0}" y="{wy1-90}" width="{wx1-wx0}" height="90" fill="#ff9a6a" opacity="0.55"/>'
             f'<circle cx="{wx0+70}" cy="{wy0+70}" r="26" fill="#fff6d6"/>'
             f'<path d="M{wx0} {wy1-40} l40 -50 l30 30 l40 -60 l50 70 l40 -30 l40 40 l40 -20 V{wy1} H{wx0}Z" fill="#20245a"/>'
             f'<path d="M{(wx0+wx1)/2} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2} H{wx1}" stroke="#f4e6cc" stroke-width="12"/>')
    for k in range(5):
        o.append(f'<circle cx="{wx0+40+k*52:.0f}" cy="{wy0+30+ (k%2)*90:.0f}" r="3" fill="#ffffff" opacity="{0.5+0.5*math.sin(t*3+k):.2f}"/>')
    o.append(bunting(980.0, t))
    # streamers from the top corners
    for sx_, col in ((60.0, "#ff8fb0"), (1020.0, "#ffd23a")):
        o.append(f'<path d="M{sx_} 900 q 30 60 0 120 q -30 60 0 120 q 30 60 0 120" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M{sx_} 900 q 30 60 0 120 q -30 60 0 120 q 30 60 0 120" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round"/>')
    # extinguisher bracket + flame-icon sign on the left wall
    ex, ey = EXT
    o.append(f'<rect x="{ex-40}" y="{ey-30}" width="80" height="16" rx="5" fill="#8a8f9c" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{ex-40}" y="{ey+44}" width="80" height="16" rx="5" fill="#8a8f9c" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<g transform="translate({ex} {ey-170})"><rect x="-46" y="-40" width="92" height="74" rx="10" fill="#d8262e" stroke="{OL}" stroke-width="5"/>'
             '<path d="M-6 22 q-20 -6 -16 -24 q4 -12 10 -16 q-1 10 6 12 q2 -12 10 -16 q-1 10 6 16 q6 10 0 18 q-6 10 -16 10z" fill="#ffd23a" stroke="#7a1010" stroke-width="3"/>'
             '<path d="M20 -24 l14 0 l0 30" stroke="#ffffff" stroke-width="6" fill="none" stroke-linecap="round"/></g>')
    if t < T_GGRAB:
        o.append(extinguisher_svg(ex, ey + 14))
    # floor
    o.append(f'<rect x="-900" y="{FLOOR}" width="2900" height="900" fill="url(#floorg)"/>')
    for kx in range(-12, 30):
        o.append(f'<path d="M{kx*100} {FLOOR} L{(kx*100-540)*1.9+540:.0f} 2500" stroke="#6a3c20" stroke-width="4" opacity="0.4"/>')
    o.append(f'<rect x="-900" y="{FLOOR-12}" width="2900" height="20" fill="#f4e6cc"/><rect x="-900" y="{FLOOR+6}" width="2900" height="6" fill="{OL}" opacity="0.5"/>')
    # rug
    o.append(f'<ellipse cx="{TX}" cy="{GROUND+8}" rx="470" ry="74" fill="#e8a23a" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{TX}" cy="{GROUND+8}" rx="410" ry="56" fill="none" stroke="#fff2c8" stroke-width="6" stroke-dasharray="20 14"/>')
    o.append(foreground(t))
    o.append(balloons_svg(t))
    return "".join(o)


# ---------------------------------------------------------------- table + cake + candle
def table_svg():
    o = []
    o.append(f'<rect x="{TX-22}" y="{TTOP}" width="44" height="{GROUND-TTOP-6}" fill="#c58a52" stroke="{OL}" stroke-width="5"/>'
             f'<ellipse cx="{TX}" cy="{GROUND-4}" rx="90" ry="16" fill="#c58a52" stroke="{OL}" stroke-width="5"/>')
    # tablecloth: top + scalloped drape
    sc = []
    n = 9
    x0, x1 = TX - 190, TX + 190
    sc.append(f"M{x0} {TTOP}")
    for k in range(n):
        xa = lerp(x0, x1, k / n)
        xb = lerp(x0, x1, (k + 1) / n)
        sc.append(f"L{xa:.1f} {TTOP+52} Q {(xa+xb)/2:.1f} {TTOP+78} {xb:.1f} {TTOP+52}")
    sc.append(f"L{x1} {TTOP} Z")
    o.append(f'<path d="{" ".join(sc)}" fill="#ff8fb0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    for k in range(n):
        xm = lerp(x0, x1, (k + 0.5) / n)
        o.append(f'<circle cx="{xm:.1f}" cy="{TTOP+40}" r="7" fill="#ffffff" opacity="0.85"/>')
    o.append(f'<ellipse cx="{TX}" cy="{TTOP}" rx="192" ry="26" fill="#ffb0c8" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def cake_svg():
    x0, x1 = TX - CW / 2, TX + CW / 2
    o = []
    # plate
    o.append(f'<ellipse cx="{TX}" cy="{CB+2}" rx="{CW/2+26}" ry="16" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    # sponge
    o.append(f'<path d="M{x0} {CTOP+8} V{CB-8} Q {x0} {CB+6} {TX} {CB+6} Q {x1} {CB+6} {x1} {CB-8} V{CTOP+8}Z" fill="#8a4a2a" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{x0+4} {CTOP+50} Q {TX} {CTOP+62} {x1-4} {CTOP+50}" stroke="#ffe0a0" stroke-width="8" fill="none"/>')
    # pink drip frosting
    d = [f"M{x0-6} {CTOP+10}"]
    drips = [(0.06, 26), (0.18, 44), (0.31, 22), (0.45, 38), (0.6, 18), (0.72, 46), (0.86, 24), (0.96, 30)]
    for q, L in drips:
        xx = lerp(x0, x1, q)
        d.append(f"L{xx-10:.1f} {CTOP+16} Q {xx-10:.1f} {CTOP+16+L} {xx:.1f} {CTOP+16+L} Q {xx+10:.1f} {CTOP+16+L} {xx+10:.1f} {CTOP+16}")
    d.append(f"L{x1+6} {CTOP+10} Q {x1+6} {CTOP-16} {TX} {CTOP-16} Q {x0-6} {CTOP-16} {x0-6} {CTOP+10}Z")
    o.append(f'<path d="{" ".join(d)}" fill="#ff7fb0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<ellipse cx="{TX}" cy="{CTOP-4}" rx="{CW/2-6}" ry="11" fill="#ffa0c8"/>')
    rnd = random.Random(3)
    cols = ["#ffd23a", "#4ac8ff", "#7be08a", "#ffffff", "#b48af0"]
    for k in range(14):
        sx_, sy_ = TX + rnd.uniform(-CW / 2 + 16, CW / 2 - 16), CTOP + rnd.uniform(-8, 6)
        o.append(f'<rect x="{sx_-5:.1f}" y="{sy_-2:.1f}" width="10" height="4" rx="2" fill="{cols[k%5]}" transform="rotate({rnd.uniform(0,180):.0f} {sx_:.1f} {sy_:.1f})"/>')
    for cx_ in (TX - 72, TX + 72):
        o.append(f'<circle cx="{cx_}" cy="{CTOP-14}" r="13" fill="#e8243a" stroke="{OL}" stroke-width="4"/><circle cx="{cx_-4}" cy="{CTOP-18}" r="4" fill="#fff" opacity="0.7"/>')
    return "".join(o)


def candle_top(t):
    """candle top y (it gets pushed up out of the foam after the blast)."""
    if t < T_POKE0:
        return WICK_Y0
    return lerp(CTOP + 20, WICK_Y0 - 64, eout(seg(t, T_POKE0, T_POKE1)))


def candle_svg(t):
    top = candle_top(t)
    bot = CTOP + 4 if t < T_COVER else top + 66
    o = [f'<rect x="{TX-11}" y="{top:.1f}" width="22" height="{bot-top:.1f}" rx="5" fill="#ffffff" stroke="{OL}" stroke-width="5"/>']
    # spiral stripes
    k = 0
    yy = top + 6
    while yy < bot - 4:
        o.append(f'<path d="M{TX-9} {yy+10:.1f} L{TX+9} {yy:.1f}" stroke="#4ac8ff" stroke-width="6" stroke-linecap="round"/>')
        yy += 18
        k += 1
    # wick
    burnt = flame_level(t) < 0.2
    o.append(f'<path d="M{TX} {top:.1f} q 3 -8 0 -14" stroke="{"#1a1a1a" if burnt else "#3a2a1a"}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    return "".join(o)


# flame events: (time, level) steps — level 1 lit, 0 out
def flame_events():
    ev = [(0.0, 1), (T_OUT1, 0), (T_RL1, 1)]
    for k, b in enumerate(BLOWS):
        ev.append((b + 0.06, 0))
        nxt = BLOWS[k + 1] if k + 1 < len(BLOWS) else b + 0.3
        ev.append((b + min(0.2, 0.62 * (nxt - b)), 1))
    ev += [(T_OUT_H, 0), (T_RL_H, 1), (T_COVER, 0), (T_RL_F, 1), (T_OUT_J, 0), (T_RL_LAST, 1), (T_HAT1, 0)]
    return sorted(ev)


FEV = flame_events()
RELIGHTS = [tt for tt, lv in FEV if lv == 1 and tt > 0.1]
OUTS = [tt for tt, lv in FEV if lv == 0 and tt != T_COVER and tt != T_HAT1]


def flame_level(t):
    lvl, t0 = 1, 0.0
    for tt, lv in FEV:
        if t >= tt:
            lvl, t0 = lv, tt
    if lvl == 1:
        q = seg(t, t0, t0 + 0.16) if t0 > 0.05 else 1.0
        return eout(q) * (1 + 0.35 * math.sin(math.pi * q)) if q < 1 else 1.0
    return max(0.0, 1 - seg(t, t0, t0 + 0.07))


def flame_wind(t):
    """horizontal lean of the flame (+ = pushed right) and pinch (both blowing)."""
    lean, pinch = 0.0, 0.0
    if T_BB0 + 0.1 <= t < T_BB1:
        pinch = eio(seg(t, T_BB0 + 0.1, T_BB0 + 0.3))
    if T_GPUFF <= t < T_OUT1 + 0.05:
        lean = 0.8
    for b in BLOWS:
        if b - 0.03 <= t < b + 0.08:
            lean = 1.0
    if T_HORN + 0.05 <= t < T_OUT_H + 0.05:
        lean = -1.0
    if T_JB <= t < T_OUT_J + 0.05:
        lean = 1.0
    return lean, pinch


def flame_svg(t):
    lv = flame_level(t)
    top = candle_top(t)
    fx, fy = TX, top - 14
    o = []
    if lv > 0.01:
        lean, pinch = flame_wind(t)
        fl = 1 + 0.08 * math.sin(t * 31) + 0.05 * math.sin(t * 47)
        sx = lv * (1 - 0.65 * pinch) * (1 + 0.1 * math.sin(t * 23))
        sy = lv * fl * (1 + 0.5 * pinch)
        rot = 40 * lean
        small = 0.75 if t >= T_RL_LAST else 1.0
        sx *= small
        sy *= small
        o.append(f'<circle cx="{fx}" cy="{fy-24:.1f}" r="{110*lv*small:.1f}" fill="url(#fglow)"/>')
        o.append(f'<g transform="translate({fx} {fy:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">'
                 f'<path d="M0 -62 Q 26 -26 20 -6 Q 14 10 0 10 Q -14 10 -20 -6 Q -26 -26 0 -62Z" fill="url(#fl_o)" stroke="#b8400a" stroke-width="4" stroke-linejoin="round"/>'
                 '<path d="M0 -30 Q 10 -12 8 -2 Q 4 6 0 6 Q -4 6 -8 -2 Q -10 -12 0 -30Z" fill="#fff6c8"/></g>')
    # relight sparkle burst
    for tr in RELIGHTS:
        p = seg(t, tr, tr + 0.45)
        if 0 < p < 1:
            o.append(star_twinkle(fx, fy - 30, p))
            for k in range(8):
                a = math.radians(k * 45 + 22)
                d = 20 + 90 * eout(p)
                o.append(f'<circle cx="{fx + d*math.cos(a):.1f}" cy="{fy - 30 + d*math.sin(a):.1f}" r="{7*(1-p):.1f}" fill="#fff27a" stroke="#ff9a20" stroke-width="2"/>')
    # smoke curls after each blow-out
    for to in OUTS:
        p = seg(t, to, to + 1.0)
        if 0 < p < 1 and not (to == T_OUT_J):
            yy = fy - 10 - 120 * p
            o.append(f'<path d="M{fx} {fy-6:.1f} q 14 -20 0 -40 q -14 -20 0 -40" transform="translate({10*math.sin(p*5):.1f} {-120*p:.1f})" fill="none" stroke="#c8c8d4" stroke-width="{8*(1-p)+2:.1f}" stroke-linecap="round" opacity="{0.85*(1-p):.2f}"/>')
    # joint blow-out: smoke rises and curls into a heart
    if t >= T_OUT_J:
        p = seg(t, T_OUT_J, T_HEART)
        q = seg(t, T_HEART, T_HEART + 0.5)
        fade = 1 - seg(t, T_HEART + 1.1, T_HEART + 1.8)
        if fade > 0:
            if q <= 0:
                o.append(f'<path d="M{fx} {fy-6:.1f} q 14 -20 0 -40 q -14 -20 0 -40" transform="translate({6*math.sin(t*4):.1f} {-60*p:.1f})" fill="none" stroke="#c8c8d4" stroke-width="7" stroke-linecap="round" opacity="0.85"/>')
            else:
                hy = fy - 100 - 30 * seg(t, T_HEART, T_HEART + 1.8)
                o.append(heart(fx, hy, 1.6 + 1.0 * eout(q), fade, "#e4e4ee", "#9a9ab0"))
    return "".join(o)


# ---------------------------------------------------------------- foam
def foam_amount(t):
    return eout(seg(t, T_BLAST0 + 0.15, T_BLAST1 - 0.2))


FOAM_BLOBS = [(-120, -6, 62), (-80, -56, 74), (-10, -88, 88), (70, -92, 84), (150, -60, 78), (200, -12, 64),
              (-40, -16, 84), (100, -22, 88), (30, -40, 92)]


def foam_mound(t):
    a = foam_amount(t)
    if a <= 0:
        return ""
    cx, cy = TX + 10, TTOP + 10
    o = []
    jig = 1 + 0.02 * math.sin(t * 6)
    for k, (dx, dy, r) in enumerate(FOAM_BLOBS):
        o.append(f'<circle cx="{cx+dx*a:.1f}" cy="{cy+dy*a:.1f}" r="{r*a*jig + 6:.1f}" fill="#ffffff" stroke="{OL}" stroke-width="12"/>')
    for k, (dx, dy, r) in enumerate(FOAM_BLOBS):
        o.append(f'<circle cx="{cx+dx*a:.1f}" cy="{cy+dy*a:.1f}" r="{r*a*jig:.1f}" fill="#ffffff"/>')
    for k, (dx, dy, r) in enumerate(FOAM_BLOBS[:6]):
        o.append(f'<circle cx="{cx+dx*a - r*0.3*a:.1f}" cy="{cy+dy*a - r*0.35*a:.1f}" r="{r*0.22*a:.1f}" fill="#e6f2ff"/>')
    # bubbles
    for k in range(10):
        bx = cx + (k - 4.5) * 40 * a
        by = cy - 40 * a + 50 * math.sin(k * 2.3) * a
        o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{6+3*(k%3):.1f}" fill="none" stroke="#b8d4ee" stroke-width="3"/>')
    return "".join(o)


def foam_spray(t, noz):
    if not (T_BLAST0 <= t < T_BLAST1):
        return ""
    o = []
    nx, ny = noz
    rnd = random.Random(int(t * 60))
    tx_, ty_ = 760.0, 1580.0
    for k in range(26):
        q = rnd.random()
        x = lerp(nx + 30, tx_, q) + rnd.uniform(-30, 30) * q
        y = lerp(ny, ty_, q) + rnd.uniform(-60, 60) * q
        r = 10 + 30 * q
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#ffffff" stroke="{OL}" stroke-width="4" opacity="0.95"/>')
    o.append(f'<path d="M{nx+30:.1f} {ny:.1f} L{tx_:.1f} {ty_-70:.1f} L{tx_:.1f} {ty_+70:.1f}Z" fill="#ffffff" opacity="0.55"/>')
    return "".join(o)


def nibbo_foam(t, n):
    """white foam blob over Nibbo after the blast, sliding off at T_NOUT."""
    a = seg(t, T_BLAST0 + 0.35, T_BLAST1 - 0.1)
    if a <= 0:
        return ""
    x, y = n["x"], n["y"]
    slide = eio(seg(t, T_NOUT0, T_NOUT1))
    o = []
    if slide < 1:
        yy = y + 160 * slide
        k = eout(a) * (1 - 0.35 * slide)
        sq = 1 - 0.55 * slide
        o.append(f'<g transform="translate({x:.1f} {yy:.1f}) scale({k*(1+0.4*slide):.3f} {k*sq:.3f})">')
        blobs = [(0, -10, 128), (-80, 40, 70), (86, 36, 72), (-40, -90, 64), (50, -86, 62), (0, 70, 80)]
        o.append("".join(f'<circle cx="{dx}" cy="{dy}" r="{r+6}" fill="#ffffff" stroke="{OL}" stroke-width="12"/>' for dx, dy, r in blobs))
        o.append("".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#ffffff"/>' for dx, dy, r in blobs))
        o.append('<circle cx="-50" cy="-60" r="24" fill="#e6f2ff"/></g>')
        if slide < 0.05:
            o.append(n_face(x, y - 10, NR, 0, 1.35, 1.35, "eyes", t))
    else:
        # foam puddle around his base + a dollop on his hat tip
        o.append(f'<ellipse cx="{NX0+20:.1f}" cy="{GROUND-4}" rx="150" ry="26" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    return "".join(o)


# ---------------------------------------------------------------- party hats
def party_hat(x, y, rot, s=1.0, sq=1.0, col="#3ac0ff", band="#ffd23a", dollop=False):
    """cone hat; (x, y) = centre of the base."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f} {s*sq:.3f})">'
         f'<path d="M-46 0 L0 -130 L46 0Z" fill="{col}" stroke="#123a5c" stroke-width="7" stroke-linejoin="round"/>'
         f'<path d="M-34 -32 L34 -32 M-22 -66 L22 -66 M-11 -98 L11 -98" stroke="{band}" stroke-width="11"/>'
         '<circle cx="0" cy="-134" r="16" fill="#ff5a6e" stroke="#123a5c" stroke-width="6"/>']
    if dollop:
        o.append('<path d="M-22 -140 q-6 -22 12 -26 q6 -16 20 -6 q16 4 8 22 q-10 16 -40 10z" fill="#ffffff" stroke="#221c2e" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- characters
def hop(t, t0, t1, h):
    p = seg(t, t0, t1)
    return 4 * h * p * (1 - p)


def g_state(t):
    g = dict(x=GX0, y=GY, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), hands=[None, None],
             stars=False, red=0.0, ext=None, hat_sq=1.0, hat_rot=10.0, wish=False)
    x0 = GX0
    if t < T_NOTICE:
        p = eio(seg(t, 0.0, 0.6))
        g["x"] = lerp(270, x0, p)
        g["rot"] = 14 * p
        g["y"] = GY - 30 * p
        g["face"], g["look"] = "inhale", (0.6, -0.6)
        s = 1 + 0.12 * eout(seg(t, 0.05, 0.6))
        g["sx"], g["sy"] = s, s
        return g
    if t < T_BB0:
        g["x"], g["rot"], g["y"] = x0, 14, GY - 30
        g["sx"] = g["sy"] = 1.12
        g["face"], g["look"] = "inhale_side", (1, 0)
        return g
    if t < T_GASP:
        p = seg(t, T_BB0, T_BB1)
        g["x"], g["rot"] = x0 + 4 * math.sin(t * 60), 16
        g["y"] = GY - 30
        s = lerp(1.12, 0.9, p)
        g["sx"], g["sy"] = s + 0.03 * math.sin(t * 40), s
        g["face"] = "blow"
        g["red"] = 0.35 * math.sin(math.pi * p)
        return g
    if t < T_GLARE:
        p = seg(t, T_GASP, T_GLARE)
        g["x"], g["rot"] = x0, lerp(16, 4, p)
        g["y"] = GY - 30 * (1 - p)
        g["sx"], g["sy"] = lerp(0.9, 1.0, p), lerp(0.88, 1.0, p)
        g["face"] = "deflate"
        return g
    if t < T_BUMP + 0.25:
        # wind-up then belly bump to the right
        if t < T_BUMP - 0.12:
            p = eio(seg(t, T_GLARE, T_BUMP - 0.12))
            g["x"] = lerp(x0, x0 - 40, p)
            g["rot"] = -10 * p
            g["ex"], g["look"] = "angry", (1, 0)
        else:
            p = eout(seg(t, T_BUMP - 0.12, T_BUMP))
            g["x"] = lerp(x0 - 40, 600, p) if t < T_BUMP else lerp(600, 520, seg(t, T_BUMP, T_BUMP + 0.25))
            g["rot"] = 12
            g["ex"], g["look"] = "angry", (1, 0)
            g["sx"], g["sy"] = squash(t, T_BUMP, 0.25, -0.18)
        return g
    if t < T_GPUFF:
        p = eio(seg(t, T_BUMP + 0.25, T_GPUFF - 0.05))
        g["x"] = lerp(520, x0, p)
        g["rot"] = lerp(12, 14, p)
        g["y"] = GY - 24 * p
        g["ex"], g["look"] = "smug", (1, -0.3)
        g["hands"] = [None, (g["x"] + 60, g["y"] + 60)]
        return g
    if t < T_WISH0:
        g["x"], g["rot"], g["y"] = x0, 14, GY - 24
        g["face"], g["look"] = "puff", (1, -0.6)
        return g
    if t < T_RL1 + 0.15:
        p = eio(seg(t, T_WISH0, T_WISH0 + 0.25))
        g["x"], g["rot"] = x0, lerp(14, 0, p)
        g["y"] = GY - 24 * (1 - p)
        g["face"] = "wish"
        g["wish"] = True
        hx = g["x"] + 20
        g["hands"] = [(hx - 12, g["y"] + 20), (hx + 12, g["y"] + 20)]
        g["sx"], g["sy"] = 1.0 + 0.02 * math.sin(t * 8), 1.0
        return g
    if t < BLOWS[0] - 0.12:
        g["x"] = x0
        if t < T_GSEE:
            g["face"] = "wish"
            g["hands"] = [(g["x"] + 8, g["y"] + 20), (g["x"] + 32, g["y"] + 20)]
        else:
            g["ex"], g["look"] = "shock", (1, -0.8)
            g["sx"], g["sy"] = squash(t, T_GSEE, 0.25, -0.15)
            if t > T_GSEE + 0.45:
                g["ex"] = "angry"
                g["rot"] = 10 * seg(t, T_GSEE + 0.45, BLOWS[0] - 0.12)
        return g
    if t < T_DIZZY:
        # rapid blowing, accelerating, getting red
        g["x"], g["y"] = x0, GY - 20
        g["rot"] = 14
        prog = seg(t, BLOWS[0], BLOWS[-1] + 0.15)
        g["red"] = 0.5 * prog
        ph = 0.0
        for k, b in enumerate(BLOWS):
            if t >= b - 0.12:
                ph = k
        cur = BLOWS[int(ph)]
        q = seg(t, cur - 0.12, cur + 0.1)
        if t < cur:
            g["face"] = "inhale"
            g["look"] = (1, -0.6)
            s = 1 + 0.1 * eout(seg(t, cur - 0.12, cur))
        else:
            g["face"] = "blow"
            s = 1.1 - 0.12 * seg(t, cur, cur + 0.1)
        g["sx"], g["sy"] = s, s
        return g
    if t < T_PLOP:
        p = seg(t, T_DIZZY, T_PLOP)
        g["x"] = x0 - 40 * eio(p) + 14 * math.sin(t * 14)
        g["y"] = GY - 20 * (1 - p) + 10 * ein(p)
        g["rot"] = 20 * math.sin(t * 9) - 25 * ein(p)
        g["face"] = "dizzy"
        g["red"] = 0.5 * (1 - p)
        g["stars"] = True
        return g
    if t < T_GIDEA:
        g["x"], g["y"] = x0 - 40, GY + 26
        sxq, syq = squash(t, T_PLOP, 0.35, 0.3)
        g["sx"], g["sy"] = 1.08 * sxq, 0.84 * syq
        g["rot"] = -14
        if t < T_GLOL0:
            g["face"] = "dizzy"
            g["stars"] = t < 9.2
            if t > 9.2:
                g["face"], g["ex"] = None, "grumpy"
                g["look"] = (1, -0.6)
        elif t < T_GLOL1:
            g["face"] = "laugh"
            g["rot"] = -14 + 6 * math.sin((t - T_GLOL0) * 26)
            g["y"] = GY + 26 - 6 * abs(math.sin((t - T_GLOL0) * 26))
            g["hands"] = [(g["x"] + 20, g["y"] + 70), None]
        else:
            g["ex"], g["look"] = "suspicious", (-1, -0.4)
        return g
    if t < T_GRUN0:
        g["x"], g["y"] = x0 - 40, GY + 26 * (1 - eio(seg(t, T_GIDEA, T_GRUN0)))
        g["sx"], g["sy"] = lerp(1.08, 1, seg(t, T_GIDEA, T_GRUN0)), lerp(0.84, 1, seg(t, T_GIDEA, T_GRUN0))
        g["rot"] = lerp(-14, -6, seg(t, T_GIDEA, T_GRUN0))
        g["ex"], g["look"] = "smug", (-1, -0.6)
        return g
    if t < T_GGRAB:
        p = eio(seg(t, T_GRUN0, T_GGRAB))
        g["x"] = lerp(x0 - 40, 230, p)
        g["y"] = GY - hop(t, T_GRUN0, T_GGRAB, 40)
        g["rot"] = -12
        g["ex"], g["look"] = "smug", (-1, -0.4)
        g["hands"] = [(lerp(g["x"] - 90, EXT[0] + 30, p), lerp(g["y"] - 20, EXT[1], p)), None]
        return g
    if t < T_BLAST0:
        p = eio(seg(t, T_GGRAB, T_GBACK))
        g["x"] = lerp(230, x0, p)
        g["y"] = GY - hop(t, T_GGRAB, T_GBACK, 30)
        g["rot"] = lerp(-12, 6, p)
        g["ex"], g["look"] = "angry", (1, -0.2)
        g["ext"] = "hold"
        return g
    if t < T_BLAST1:
        g["x"] = x0 - 30 * eout(seg(t, T_BLAST0, T_BLAST0 + 0.2)) + 5 * math.sin(t * 70)
        g["rot"] = 6 - 4 * math.sin(t * 50)
        g["ex"], g["look"] = "angry", (1, 0)
        g["ext"] = "fire"
        return g
    if t < T_DROP - 0.15:
        g["x"] = x0 - 30
        g["ext"] = "hold"
        if t < T_RL_F:
            g["face"], g["look"] = None, (1, 0)
            g["ex"] = "smug"
        elif t < T_SPUT:
            g["ex"], g["look"] = "shock", (1, -0.8)
            g["sx"], g["sy"] = squash(t, T_GSHOCK, 0.25, -0.15)
        else:
            g["face"], g["look"] = "twitch", (1, -0.7)
            g["ext"] = "sputter"
        return g
    if t < T_NJ0:
        g["x"] = x0 - 30
        if t < T_SIGH:
            g["face"], g["look"] = "twitch", (1, -0.7)
        elif t < T_SIGH + 0.5:
            g["face"] = "sigh"
            s = 1 - 0.08 * math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.5))
            g["sx"], g["sy"] = 1 + 0.04 * (1 - s), s
        else:
            g["ex"], g["look"] = "grumpy", (1, -0.2)
        return g
    # final: Nibbo on his head
    g["x"] = lerp(x0 - 30, x0, seg(t, T_NJ0, T_NJ1))
    land = T_NJ1
    sxq, syq = squash(t, land, 0.35, 0.22)
    g["sx"], g["sy"] = sxq, syq
    g["hat_sq"] = 1.0 if t < land else lerp(1.0, 0.32, eout(seg(t, land, land + 0.12)))
    g["hat_rot"] = 10 if t < land else 28
    if t < land:
        g["ex"], g["look"] = "grumpy", (1, -0.8)
        return g
    nod = sum(math.sin(math.pi * seg(t, tn, tn + 0.22)) for tn in T_NOD)
    if t < T_INH2:
        g["ex"], g["look"] = "grumpy", (1, -0.6)
        g["rot"] = 10 * nod
        return g
    if t < T_JB:
        g["face"], g["look"] = "inhale", (1, -0.7)
        s = 1 + 0.1 * eout(seg(t, T_INH2, T_JB))
        g["sx"], g["sy"] = s, s
        g["rot"] = 12
        return g
    if t < T_JB + 0.45:
        g["face"] = "blow"
        s = 1.1 - 0.12 * seg(t, T_JB, T_JB + 0.45)
        g["sx"], g["sy"] = s, s
        g["rot"] = 12
        return g
    if t < T_HEART:
        g["face"], g["look"] = "hold", (1, -0.7)
        g["rot"] = 8
        return g
    if t < T_WISH2:
        g["face"] = "laugh"
        g["y"] = GY - 10 * abs(math.sin((t - T_CHEER) * 14)) * (t > T_CHEER)
        g["rot"] = 4 * math.sin(t * 10)
        return g
    g["face"] = "wish"
    g["wish"] = True
    g["hands"] = [(g["x"] + 8, g["y"] + 20), (g["x"] + 32, g["y"] + 20)]
    if t > T_WINK:
        g["face"] = "content"
    return g


def n_state(t):
    n = dict(x=NX0, y=NY, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0), hands=[None, None],
             stars=False, horn=None, hat=True, hat_pos=None, dollop=False, wish=False, layer="front")
    x0 = NX0
    if t < T_NOTICE:
        p = eio(seg(t, 0.0, 0.6))
        n["x"] = lerp(860, x0, p)
        n["rot"] = -14 * p
        n["y"] = NY - 34 * p
        n["face"], n["look"] = "inhale", (-0.6, -0.6)
        s = 1 + 0.14 * eout(seg(t, 0.05, 0.6))
        n["sx"], n["sy"] = s, s
        return n
    if t < T_BB0:
        n["x"], n["rot"], n["y"] = x0, -14, NY - 34
        n["sx"] = n["sy"] = 1.14
        n["face"], n["look"] = "inhale_side", (-1, 0)
        return n
    if t < T_GASP:
        p = seg(t, T_BB0, T_BB1)
        n["x"], n["rot"] = x0 + 4 * math.sin(t * 61 + 1), -16
        n["y"] = NY - 34
        s = lerp(1.14, 0.9, p)
        n["sx"], n["sy"] = s + 0.03 * math.sin(t * 41), s
        n["face"] = "blow"
        return n
    if t < T_BUMP:
        p = seg(t, T_GASP, T_GLARE)
        n["x"], n["rot"] = x0, lerp(-16, -4, p)
        n["y"] = NY - 34 * (1 - p)
        n["sx"], n["sy"] = lerp(0.9, 1.0, p), lerp(0.88, 1.0, p)
        n["face"] = "deflate" if t < T_GLARE + 0.1 else "frown"
        n["look"] = (-1, 0)
        return n
    if t < T_NHIT:
        p = seg(t, T_BUMP, T_NHIT)
        n["x"] = lerp(x0, 975, eout(p))
        n["y"] = NY - 160 * math.sin(math.pi * p) - 120 * p
        n["rot"] = 420 * p
        n["face"] = "wow"
        return n
    if t < T_NSIT:
        p = seg(t, T_NHIT, T_NSIT)
        n["x"] = lerp(975, 955, p)
        n["y"] = lerp(NY - 120, NY + 14, ein(p))
        n["rot"] = 420 + 30 * p
        n["face"] = "dizzy"
        n["sx"], n["sy"] = squash(t, T_NHIT, 0.15, 0.25)
        return n
    if t < T_NUP:
        n["x"], n["y"] = 955, NY + 14
        n["rot"] = 0
        n["sx"], n["sy"] = squash(t, T_NSIT, 0.3, 0.28)
        if t < T_NLOL0:
            n["face"] = "dizzy"
            n["stars"] = t < 4.6
            if t > 4.6:
                n["face"], n["look"] = "frown", (-1, -0.4)
        elif t < T_NLOL1:
            n["face"] = None
            n["ex"] = "joy"
            n["y"] = NY + 14 - 12 * abs(math.sin((t - T_NLOL0) * 14))
            n["rot"] = 7 * math.sin((t - T_NLOL0) * 14)
            n["hands"] = [(n["x"] - 50, n["y"] + 80), None]
        else:
            n["ex"] = "happy"
            n["look"] = (-1, -0.4)
            n["face"] = "frown" if t > 6.8 else None
        return n
    if t < T_NHOP1:
        if t < T_NHOP0:
            n["x"], n["y"] = 955, NY + 14 * (1 - seg(t, T_NUP, T_NGRAB))
            n["face"], n["look"] = "frown", (-1, 0)
            q = seg(t, T_NGRAB - 0.1, T_NGRAB + 0.1)
            n["hands"] = [(lerp(n["x"] + 60, BAL[0] + 30, q), lerp(n["y"], BAL[1] - 20, q)), None] if t < T_NGRAB + 0.1 else [None]
            if t > T_NGRAB:
                n["horn"] = 0.0
            return n
        p = seg(t, T_NHOP0, T_NHOP1)
        n["x"] = lerp(955, x0, eio(p))
        n["y"] = NY - hop(t, T_NHOP0, T_NHOP1, 120) - 34 * eio(p)
        n["rot"] = -14 * p
        n["face"], n["look"] = "horn_open", (-1, 0)
        n["horn"] = 0.0
        return n
    if t < T_NWISH0:
        n["x"], n["y"], n["rot"] = x0, NY - 34, -14
        n["face"] = "horn"
        if t < T_HORN:
            n["face"] = "inhale_side"
            n["face"] = "horn_open"
            s = 1 + 0.1 * seg(t, T_NHOP1, T_HORN)
            n["sx"], n["sy"] = s, s
            n["horn"] = 0.0
        else:
            u = eout(seg(t, T_HORN, T_HORN + 0.15)) * (1 - eio(seg(t, T_HORN1, T_HORN1 + 0.1)))
            n["horn"] = u
        return n
    if t < T_RL_H + 0.1:
        p = eio(seg(t, T_NWISH0, T_NWISH0 + 0.2))
        n["x"], n["rot"] = x0, lerp(-14, 0, p)
        n["y"] = NY - 34 * (1 - p)
        n["face"] = "wish"
        n["wish"] = True
        n["hands"] = [(n["x"] - 30, n["y"] + 30), (n["x"] - 8, n["y"] + 30)]
        n["horn"] = None
        n["y"] -= 8 * abs(math.sin((t - T_NWISH0) * 9))
        return n
    if t < T_NSEE:
        n["x"] = x0
        if t < T_RL_H + 0.5:
            n["face"], n["look"] = "wow", (-1, -1)
            n["sx"], n["sy"] = squash(t, T_RL_H + 0.1, 0.25, -0.15)
        else:
            n["face"], n["look"] = "frown", (-1, -0.6)
            if t > T_GIDEA:
                n["look"] = (-1, 0.2)
        return n
    if t < T_BLAST0 + 0.3:
        n["x"] = x0
        n["face"], n["look"] = "wow", (-1, 0)
        n["sx"], n["sy"] = squash(t, T_NSEE, 0.3, -0.18)
        if t > T_BLAST0 - 0.15:
            n["face"] = "blow"
            n["face"] = "wow"
            n["sx"], n["sy"] = 1.1, 0.88
        return n
    if t < T_NOUT0:
        n["x"] = x0 + 20 * eout(seg(t, T_BLAST0, T_BLAST0 + 0.4))
        n["face"] = None
        n["ex"] = "none"
        return n
    if t < T_NJ0:
        n["x"] = x0 + 20
        n["dollop"] = True
        if t < T_NOUT1:
            n["face"], n["look"] = "wow", (0, -0.5)
            n["sx"], n["sy"] = 1 + 0.06 * math.sin(t * 30), 1 - 0.06 * math.sin(t * 30)
        elif t < T_SIGH:
            n["face"], n["look"] = "frown", (-1, 0)
        elif t < T_SIGH + 0.5:
            n["face"] = "sigh"
        else:
            n["ex"], n["look"] = "happy", (-1, -0.2)
            n["face"] = None
        return n
    # hop onto Grumpo's head
    gtop_x, gtop_y = GX0, GY - GR - NR + 34
    n["dollop"] = True
    if t < T_NJ1:
        p = seg(t, T_NJ0, T_NJ1)
        n["x"] = lerp(x0 + 20, gtop_x, eio(p))
        n["y"] = lerp(NY, gtop_y, p) - 260 * math.sin(math.pi * p)
        n["rot"] = -360 * eio(p)
        n["face"] = "wow" if p < 0.5 else None
        n["ex"] = "happy"
        return n
    n["x"], n["y"] = gtop_x + 8, gtop_y
    sxq, syq = squash(t, T_NJ1, 0.3, 0.2)
    n["sx"], n["sy"] = sxq, syq
    nod = sum(math.sin(math.pi * seg(t, tn, tn + 0.22)) for tn in T_NOD)
    if t < T_INH2:
        n["rot"] = 14 * nod
        n["ex"], n["look"] = "happy", (1, 0)
        n["face"] = None
        n["y"] += 6 * nod
        return n
    if t < T_JB:
        n["face"], n["look"] = "inhale", (1, 0.6)
        s = 1 + 0.12 * eout(seg(t, T_INH2, T_JB))
        n["sx"], n["sy"] = s, s
        n["rot"] = 18
        return n
    if t < T_JB + 0.45:
        n["face"] = "blow"
        s = 1.12 - 0.14 * seg(t, T_JB, T_JB + 0.45)
        n["sx"], n["sy"] = s, s
        n["rot"] = 18
        return n
    if t < T_HEART:
        n["face"], n["look"] = "hold", (1, 0.6)
        n["rot"] = 12
        return n
    if t < T_WISH2:
        n["face"] = None
        n["ex"] = "joy"
        n["y"] -= 26 * abs(math.sin((t - T_CHEER) * 14)) * (t > T_CHEER)
        n["rot"] = 6 * math.sin(t * 11)
        return n
    n["wish"] = True
    n["face"] = "wish"
    n["hands"] = [(n["x"] + 6, n["y"] + 34), (n["x"] + 28, n["y"] + 34)]
    if t >= T_NPEEK:
        n["face"], n["look"] = "peek", (1, 0.6)
    if t >= T_HAT0 - 0.1:
        # reaches up, takes the hat off and drops it over the candle
        n["hands"] = [None]
        hx0, hy0 = n["x"] + 10, n["y"] - NR + 14
        fx, fy = TX, candle_top(t) - 6
        p = eio(seg(t, T_HAT0, T_HAT1))
        hx = lerp(hx0, fx, p)
        hy = lerp(hy0, fy, p) - 110 * math.sin(math.pi * p)
        n["hat"] = False
        n["hat_pos"] = (hx, hy, lerp(-10, 0, p))
        if t < T_HAT1 + 0.05:
            n["hands"] = [(hx - 10, hy - 50)]
        n["rot"] = 10 * seg(t, T_HAT0 - 0.1, T_HAT0 + 0.1) * (1 - seg(t, T_HAT1, T_HAT1 + 0.25))
    if t >= T_WINK:
        n["face"] = "wink"
        n["look"] = (0, 0)
    return n


def horn_svg(x, y, rot, u, t):
    """party blower in Nibbo's mouth pointing left. u: 0 rolled .. 1 fully unrolled."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    o.append(f'<rect x="-30" y="-8" width="34" height="16" rx="6" fill="#ff5a6e" stroke="{OL}" stroke-width="4"/>')
    L = 20 + 210 * u
    # unrolled straight part
    o.append(f'<path d="M-30 -9 L{-30-L:.1f} -9 L{-30-L:.1f} 9 L-30 9Z" fill="#ffd23a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    for k in range(int(L // 26)):
        xx = -40 - k * 26
        o.append(f'<path d="M{xx} -9 l-10 18" stroke="#ff5a6e" stroke-width="5"/>')
    # remaining coil at the tip
    cr = 22 * (1 - u) + 3
    o.append(f'<circle cx="{-30-L:.1f}" cy="{-cr+9:.1f}" r="{cr:.1f}" fill="#ffd23a" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="{-30-L:.1f}" cy="{-cr+9:.1f}" r="{cr*0.55:.1f}" fill="none" stroke="#ff5a6e" stroke-width="3"/>')
    if u > 0.85:
        for k in range(3):
            o.append(f'<path d="M{-30-L:.1f} {-6+k*6} l-16 {(k-1)*10}" stroke="#ff5a6e" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def g_hat_base(g):
    x, y, rot = g["x"], g["y"], g["rot"]
    bx, by = rot_pt(x + 30 * GS, y - 118 * GS * g["sy"], x, y, rot)
    return bx, by


def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    o = []
    hs = [h for h in g["hands"] if h is not None]
    ext = g["ext"]
    noz = None
    if ext:
        ex_x, ex_y = x + 150, y + 40
        kick = -14 * math.sin(t * 70) if ext == "fire" else 0
        noz = (x + 205 + kick, y - 40)
        hs = [(ex_x - 24, ex_y - 30), (noz[0] - 10, noz[1] + 6)]
    o.append(arms_only(x, y, GR, hs, INK, 12))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    bx, by = g_hat_base(g)
    o.append(party_hat(bx, by, rot + g["hat_rot"], 0.95, g["hat_sq"], "#b48af0", "#ffd23a"))
    if ext:
        o.append(extinguisher_svg(x + 150, y + 40, -8, noz))
    o.append(hands_only(hs, GFILL, 16))
    if g["stars"]:
        o.append(stars_ring(x, y - 130, t, 86))
    return "".join(o), noz


def draw_nibbo(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    o = []
    hs = [h for h in n["hands"] if h is not None]
    o.append(arms_only(x, y, NR, hs, NS, 9))
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["hat"]:
        bx, by = rot_pt(x - 18, y - (NR - 12) * n["sy"], x, y, rot)
        o.append(party_hat(bx, by, rot - 14, 0.8, 1.0, "#3ac0ff", "#ff8fb0", n["dollop"]))
    if n["horn"] is not None:
        mx, my = rot_pt(x - 12, y + 22 * n["sy"], x, y, rot)
        o.append(horn_svg(mx, my, rot * 0.5 - 6, n["horn"], t))
    o.append(hands_only(hs, NB, 13))
    if n["stars"]:
        o.append(stars_ring(x, y - 110, t, 74))
    return "".join(o)


def mouth_pt(st, who):
    x, y, rot = st["x"], st["y"], st["rot"]
    if who == "G":
        return rot_pt(x + 14 * GS, y + 74 * GS * st["sy"], x, y, rot)
    return rot_pt(x - 6, y + 20 * st["sy"], x, y, rot)


# ---------------------------------------------------------------- camera
CK = [(0.0, (565, 1565, 1.62)), (1.2, (565, 1565, 1.68)), (2.3, (565, 1570, 1.75)),
      (2.7, (620, 1570, 1.5)), (3.3, (730, 1560, 1.36)), (3.6, (650, 1565, 1.42)),
      (4.0, (490, 1560, 1.72)), (4.75, (500, 1560, 1.72)), (5.05, (650, 1560, 1.42)), (5.75, (520, 1565, 1.65)),
      (7.2, (500, 1570, 1.7)), (7.95, (590, 1565, 1.38)), (8.45, (640, 1560, 1.6)), (9.6, (600, 1560, 1.55)),
      (10.4, (520, 1560, 1.45)), (10.95, (430, 1555, 1.36)), (11.55, (500, 1560, 1.36)), (11.8, (580, 1560, 1.36)),
      (12.9, (590, 1555, 1.4)), (13.35, (560, 1520, 1.75)), (13.9, (560, 1530, 1.7)), (14.3, (560, 1545, 1.5)),
      (15.4, (550, 1540, 1.45)), (16.1, (460, 1500, 1.5)), (16.9, (460, 1490, 1.55)), (17.5, (470, 1490, 1.6)),
      (18.6, (470, 1485, 1.62)), (19.9, (470, 1490, 1.55)), (20.5, (480, 1485, 1.6)), (DUR, (480, 1485, 1.63))]


def shakes():
    s = [(T_BUMP, 10, 0.25), (T_NHIT, 8, 0.25), (T_PLOP, 9, 0.3), (T_HORN, 4, 0.2), (T_BLAST0, 10, 1.0),
         (T_BLAST0 + 0.2, 14, 0.4), (T_GSHOCK, 5, 0.2), (T_DROP, 6, 0.2), (T_NJ1, 8, 0.25), (T_CHEER, 4, 0.2)]
    for r in RELIGHTS:
        s.append((r, 3, 0.12))
    return s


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
    g, n = g_state(t), n_state(t)
    L = [room(t)]
    L.append(shadow(g["x"], GROUND, 120, 1.0 if g["y"] > GY - 60 else 0.6))
    if n["y"] > NY - 200:
        L.append(shadow(n["x"], GROUND, 100, 1.0))
    L.append(table_svg())
    L.append(cake_svg())
    covered = foam_amount(t) > 0.55
    if not covered or t >= T_POKE0:
        pass
    # candle + flame behind the foam until it pokes out
    if t < T_COVER or t >= T_POKE0:
        if t < T_POKE0:
            L.append(candle_svg(t))
            L.append(flame_svg(t))
    L.append(foam_mound(t))
    if t >= T_POKE0:
        L.append(candle_svg(t))
        L.append(flame_svg(t))
    # dropped extinguisher (left of Grumpo, on the floor)
    if t >= T_DROP - 0.15:
        p = seg(t, T_DROP - 0.15, T_DROP)
        L.append(extinguisher_svg(lerp(g["x"] - 60, g["x"] - 175, p), lerp(GY + 20, GROUND - 34, ein(p)), -90 * p))
    gsvg, noz = draw_grumpo(ctx, g, t)
    L.append(gsvg)
    L.append(draw_nibbo(ctx, n, t))
    L.append(nibbo_foam(t, n))
    # Nibbo's hat in flight / on the candle
    if n["hat_pos"]:
        hx, hy, hr = n["hat_pos"]
        L.append(party_hat(hx, hy, hr, 0.8, 1.0, "#3ac0ff", "#ff8fb0", True))
        if t >= T_HAT1:
            p = seg(t, T_HAT1, T_HAT1 + 0.8)
            if 0 < p < 1:
                L.append(f'<circle cx="{hx:.1f}" cy="{hy-120 - 60*p:.1f}" r="{10+18*p:.1f}" fill="#d8d8e4" stroke="#9a9ab0" stroke-width="3" opacity="{0.9*(1-p):.2f}"/>')
    if n["hands"] and t >= T_HAT0 - 0.1 and n["hands"][0] is not None:
        L.append(hands_only(n["hands"], NB, 13))

    FX = []
    flame_xy = (TX, candle_top(t) - 40)
    # breath gusts
    if T_BB0 <= t < T_BB1:
        st = 1.0 - 0.3 * seg(t, T_BB0, T_BB1)
        FX.append(gust(*mouth_pt(g, "G"), TX - 4, flame_xy[1] + 10, seg(t, T_BB0, T_BB0 + 1.0), t, st, 1))
        FX.append(gust(*mouth_pt(n, "N"), TX + 4, flame_xy[1] + 10, seg(t, T_BB0, T_BB0 + 1.0), t, st * 0.8, 2))
        # clash puffs in the middle
        for k in range(3):
            q = (t * 3 + k / 3) % 1
            FX.append(f'<circle cx="{TX + (k-1)*16:.1f}" cy="{flame_xy[1] - 20 - 90*q:.1f}" r="{10+16*q:.1f}" fill="#ffffff" stroke="{OL}" stroke-width="3" opacity="{0.8*(1-q):.2f}"/>')
    if T_GPUFF <= t < T_OUT1 + 0.12:
        FX.append(gust(*mouth_pt(g, "G"), TX + 10, flame_xy[1] + 10, seg(t, T_GPUFF, T_GPUFF + 0.2), t, 0.45, 3))
    for b in BLOWS:
        if b <= t < b + 0.13:
            FX.append(gust(*mouth_pt(g, "G"), TX + 30, flame_xy[1], seg(t, b, b + 0.1), t, 1.0, 4))
    if T_JB <= t < T_JB + 0.45:
        FX.append(gust(*mouth_pt(g, "G"), TX + 30, flame_xy[1] + 10, seg(t, T_JB, T_JB + 0.25), t, 0.9, 5))
        FX.append(gust(*mouth_pt(n, "N"), TX + 30, flame_xy[1] - 10, seg(t, T_JB, T_JB + 0.25), t, 0.8, 6))
    # glare
    FX.append(bolt(g["x"] + 80, g["y"] - 10, n["x"] - 70, n["y"] - 10, seg(t, T_BOLT, T_BB0), t))
    FX.append(symbol(g["x"] - 10, g["y"] - GR - 80, "!", seg(t, T_NOTICE, T_NOTICE + 0.45)))
    FX.append(symbol(n["x"] + 10, n["y"] - NR - 90, "!", seg(t, T_NOTICE + 0.03, T_NOTICE + 0.48)))
    # gasp sweat
    FX.append(sweat(g["x"] - 70, g["y"] - 100, seg(t, T_GASP, T_GASP + 0.6)))
    FX.append(sweat(n["x"] + 60, n["y"] - 80, seg(t, T_GASP + 0.05, T_GASP + 0.65)))
    # bump
    FX.append(impact(680, 1600, seg(t, T_BUMP, T_BUMP + 0.28)))
    if T_BUMP <= t < T_NHIT:
        FX.append(speed_lines(n["x"] - 70, n["y"], 0, 0.8))
    FX.append(impact(965, 1420, seg(t, T_NHIT, T_NHIT + 0.3), "#ffffff"))
    FX.append(dust(955, GROUND, seg(t, T_NSIT, T_NSIT + 0.45)))
    # wish sparkles
    if g["wish"]:
        if t < T_NJ0:
            for k in range(3):
                FX.append(star_twinkle(g["x"] - 60 + k * 70, g["y"] - GR - 40 - (k % 2) * 30, ((t * 1.3 + k * 0.33) % 1)))
        else:
            for k, dx_ in enumerate((-160, 150)):
                FX.append(star_twinkle(g["x"] + dx_, g["y"] - 60 - 40 * k, ((t * 1.3 + k * 0.5) % 1)))
    if n["wish"]:
        for k in range(2):
            FX.append(star_twinkle(n["x"] - 40 + k * 80, n["y"] - NR - 60 - k * 20, ((t * 1.4 + k * 0.5) % 1)))
    # relight surprise marks
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 90, "!", seg(t, T_GSEE, T_GSEE + 0.5)))
    FX.append(symbol(n["x"], n["y"] - NR - 100, "!", seg(t, T_RL_H + 0.1, T_RL_H + 0.6)))
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 90, "!", seg(t, T_GSHOCK, T_GSHOCK + 0.5)))
    # rapid blowing sweat
    for k, b in enumerate(BLOWS[2:]):
        FX.append(sweat(g["x"] - 80 + 20 * k, g["y"] - 90, seg(t, b, b + 0.5), 0.8))
    FX.append(dust(g["x"], GROUND, seg(t, T_PLOP, T_PLOP + 0.45)))
    # blower grab glint
    FX.append(glint(BAL[0] + 20, BAL[1] - 30, seg(t, T_NGRAB - 0.1, T_NGRAB + 0.35), 0.8))
    # idea: glint on the extinguisher
    FX.append(glint(EXT[0] + 20, EXT[1] - 40, seg(t, T_GIDEA + 0.1, T_GIDEA + 0.5), 1.0))
    FX.append(symbol(n["x"], n["y"] - NR - 100, "!", seg(t, T_NSEE, T_NSEE + 0.4)))
    # foam spray
    if noz:
        FX.append(foam_spray(t, noz))
        if g["ext"] == "sputter":
            for k in range(3):
                q = seg(t, T_SPUT + k * 0.12, T_SPUT + k * 0.12 + 0.35)
                if 0 < q < 1:
                    FX.append(f'<circle cx="{noz[0]+30+40*q:.1f}" cy="{noz[1]+30*q*q:.1f}" r="{8+4*k:.1f}" fill="#ffffff" stroke="{OL}" stroke-width="3" opacity="{1-q:.2f}"/>')
    FX.append(impact(TX + 120, 1560, seg(t, T_BLAST0 + 0.1, T_BLAST0 + 0.4), "#ffffff"))
    FX.append(sweat(g["x"] - 80, g["y"] - 100, seg(t, T_SPUT, T_SPUT + 0.7)))
    FX.append(impact(g["x"] - 175, GROUND - 20, seg(t, T_DROP, T_DROP + 0.25), "#ffffff"))
    # tense wait
    for k, tk in enumerate(T_TICK):
        FX.append(sweat(g["x"] - 80 + k * 10, g["y"] - 60, seg(t, tk, tk + 0.45), 0.8))
    if T_HEART + 0.3 <= t < T_WISH2 + 0.6:
        for k in range(3):
            q = ((t - T_HEART) * 1.2 + k / 3) % 1
            FX.append(heart(g["x"] + 140 + 30 * k, g["y"] - 120 - 160 * q, 1.0, 1 - q))
    FX.append(impact(n["x"], n["y"] + NR - 10, seg(t, T_NJ1, T_NJ1 + 0.25), "#ffffff"))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    dark = 0.12 * (1 - seg(t, 0, 0.01))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="#ff9a4a" opacity="0.04"/><rect width="{W}" height="{H}" fill="url(#vig)"/>'
           + (f'<rect width="{W}" height="{H}" fill="#ffffff" opacity="{0.55*(1-seg(t, T_BLAST0+0.05, T_BLAST0+0.35)):.2f}"/>' if T_BLAST0 + 0.05 <= t < T_BLAST0 + 0.35 else "")
           + '</svg>')
    return overlay(svg, hook_title(t + 0.12, "1 candle, 2 wishes:", "WHO BLOWS IT?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.5, 1.4)
    sfx(0.05, "inhale", 1.0, 0.8); sfx(0.08, "inhale", 0.8, 1.4); sfx(0.3, "inhale", 0.6, 0.9)
    sfx(T_NOTICE, "blip", 0.6, 1.2); sfx(T_NOTICE + 0.04, "blip", 0.5, 1.6)
    sfx(T_BOLT, "zap", 0.8, 1.0)
    # both blow
    sfx(T_BB0, "blow", 1.0, 0.7); sfx(T_BB0 + 0.02, "blow", 0.8, 1.1)
    sfx(T_BB0 + 0.35, "blow", 0.9, 0.75); sfx(T_BB0 + 0.37, "blow", 0.7, 1.15)
    sfx(T_BB0 + 0.7, "blow", 0.8, 0.8); sfx(T_BB0 + 0.72, "blow", 0.6, 1.2)
    sfx(T_BB0 + 0.1, "wind", 0.5, 1.3)
    sfx(T_BB0 + 0.2, "strain", 0.5, 1.0); sfx(T_BB0 + 0.25, "strain", 0.45, 1.6)
    sfx(T_GASP, "deflate", 0.7, 1.0); sfx(T_GASP + 0.03, "deflate", 0.55, 1.6)
    sfx(T_GASP + 0.05, "sproing", 0.6, 1.6); sfx(T_GASP + 0.2, "pant", 0.6, 1.0)
    # belly bump into balloons
    sfx(T_GLARE, "grumble", 0.6, 1.0)
    sfx(T_BUMP - 0.12, "whoosh", 0.6, 1.0)
    sfx(T_BUMP, "rubber_bump", 1.0, 1.0); sfx(T_BUMP, "boing", 0.7, 0.8); sfx(T_BUMP + 0.03, "yelp", 0.6, 1.6)
    sfx(T_BUMP + 0.05, "fall_whistle", 0.4, 1.5)
    sfx(T_NHIT, "balloon", 0.9, 1.0); sfx(T_NHIT + 0.03, "squeak", 0.6, 1.0); sfx(T_NHIT + 0.08, "boing", 0.6, 1.4)
    sfx(T_NHIT + 0.3, "balloon", 0.5, 1.3)
    sfx(T_NSIT, "thud", 0.7, 1.2)
    # smug puff -> out -> wish -> relight
    sfx(T_GPUFF - 0.1, "inhale", 0.4, 1.3)
    sfx(T_GPUFF, "blow", 0.6, 1.4); sfx(T_OUT1, "snuff", 1.0, 1.0)
    sfx(T_WISH0, "shine", 0.6, 1.0); sfx(T_WISH0 + 0.3, "ahh", 0.5, 0.9)
    sfx(T_RL1, "relight", 1.0, 1.0)
    sfx(T_GSEE, "gasp", 0.7, 0.9)
    sfx(T_NLOL0, "laugh", 0.9, 1.5)
    # rapid blows
    for k, b in enumerate(BLOWS):
        sfx(b - 0.1, "inhale", 0.4, 1.1 + 0.08 * k)
        sfx(b, "blow", 0.9, 0.8 + 0.06 * k)
        sfx(b + 0.06, "snuff", 0.6, 1.0 + 0.05 * k)
    for r in RELIGHTS:
        if BLOWS[0] < r < T_DIZZY + 0.2:
            sfx(r, "relight", 0.6, 1.1 + 0.05 * (r - BLOWS[0]))
    sfx(T_DIZZY, "wobble", 0.7, 1.0); sfx(T_DIZZY + 0.1, "tweet", 0.5, 1.2)
    sfx(T_PLOP, "thud", 1.0, 0.9); sfx(T_PLOP + 0.02, "squish", 0.5, 0.8)
    # party blower
    sfx(T_NGRAB, "pop", 0.5, 1.5); sfx(T_NHOP0, "hop", 0.6, 1.3); sfx(T_NHOP1, "plop", 0.5, 1.5)
    sfx(T_HORN - 0.15, "inhale", 0.5, 1.5)
    sfx(T_HORN, "party_horn", 1.0, 1.0); sfx(T_OUT_H, "snuff", 0.9, 1.1)
    sfx(T_HORN1, "crinkle", 0.4, 1.3)
    sfx(T_NWISH0, "shine", 0.6, 1.2)
    sfx(T_RL_H, "relight", 1.0, 0.95)
    sfx(T_RL_H + 0.1, "gasp", 0.6, 1.5)
    sfx(T_GLOL0, "laugh", 0.9, 0.9)
    # extinguisher
    sfx(T_GIDEA, "ding", 0.6, 1.0); sfx(T_GIDEA + 0.1, "shine", 0.6, 1.0)
    for k in range(4):
        sfx(T_GRUN0 + k * 0.17, "footfall", 0.5, 1.0 + 0.1 * (k % 2))
    sfx(T_GGRAB, "clank", 0.8, 1.1)
    sfx(T_GBACK - 0.1, "footfall", 0.5, 1.0)
    sfx(T_NSEE, "gasp", 0.7, 1.6)
    sfx(T_BLAST0, "foam_blast", 1.2, 1.0); sfx(T_BLAST0 + 0.02, "foam_blast", 0.6, 0.8)
    sfx(T_BLAST0 + 0.3, "splat", 0.7, 0.8); sfx(T_BLAST0 + 0.5, "squish", 0.6, 0.7)
    sfx(T_BLAST0 + 0.25, "bubbles", 0.4, 1.2)
    sfx(T_POKE0 - 0.15, "tick", 0.35, 1.2)
    sfx(T_POKE0, "squish", 0.6, 1.4); sfx(T_POKE0 + 0.05, "slide_up", 0.5, 1.4)
    sfx(T_RL_F, "relight", 1.1, 0.9)
    sfx(T_GSHOCK, "gasp", 0.6, 0.85)
    sfx(T_SPUT, "sputter", 0.8, 1.2)
    sfx(T_DROP, "clank", 0.9, 0.9); sfx(T_DROP + 0.03, "metal_crash", 0.4, 1.3)
    sfx(T_NOUT0, "squish", 0.7, 1.0); sfx(T_NOUT1 - 0.05, "splat", 0.7, 1.2)
    sfx(T_SIGH, "deflate", 0.6, 0.8); sfx(T_SIGH + 0.04, "deflate", 0.5, 1.4)
    # team-up
    sfx(T_NJ0, "hop", 0.7, 1.2); sfx(T_NJ0 + 0.05, "whoosh", 0.4, 1.5)
    sfx(T_NJ1, "squish", 0.8, 1.0); sfx(T_NJ1 + 0.02, "crinkle", 0.5, 0.9); sfx(T_NJ1 + 0.05, "grumble", 0.4, 1.1)
    for tn in T_NOD:
        sfx(tn, "blip", 0.5, 1.0); sfx(tn + 0.02, "blip", 0.4, 1.5)
    sfx(T_INH2, "inhale", 0.9, 0.85); sfx(T_INH2 + 0.03, "inhale", 0.7, 1.4)
    sfx(T_JB, "blow", 1.0, 0.8); sfx(T_JB + 0.02, "blow", 0.8, 1.25); sfx(T_JB + 0.05, "wind", 0.4, 1.4)
    sfx(T_OUT_J, "snuff", 1.0, 0.95)
    for tk in T_TICK:
        sfx(tk, "tick", 0.8, 1.0)
    sfx(T_TICK[0] + 0.1, "suspense", 0.4, 1.2)
    sfx(T_HEART, "shine", 0.8, 1.0); sfx(T_HEART + 0.05, "kiss", 0.5, 1.2)
    sfx(T_CHEER, "cheer", 0.7, 1.3); sfx(T_CHEER + 0.05, "laugh", 0.6, 1.5); sfx(T_CHEER + 0.1, "laugh", 0.5, 0.9)
    sfx(T_WISH2, "shine", 0.6, 1.2); sfx(T_WISH2 + 0.1, "ahh", 0.5, 1.0); sfx(T_WISH2 + 0.15, "ahh", 0.4, 1.6)
    sfx(T_RL_LAST, "relight", 0.6, 1.2)
    sfx(T_NPEEK, "blip", 0.5, 1.4)
    sfx(T_HAT0, "whoosh", 0.4, 1.6)
    sfx(T_HAT1, "pop", 0.6, 1.1); sfx(T_HAT1 + 0.04, "snuff", 0.7, 1.2)
    sfx(T_WINK, "ding", 0.6, 1.5)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
