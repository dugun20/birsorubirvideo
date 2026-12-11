"""Grumpo & Nibbo — Episode 54: Who Pays the Bill? (restaurant, night, 60 fps).

Front view of a cosy little restaurant at night: burgundy damask wallpaper, dark wood wainscot, two brass
wall sconces, a framed spaghetti painting, a green EXIT door on the left (pictogram only) and a swinging
kitchen door with a porthole on the right. In the middle a round table with a white tablecloth, two empty
plates and a tall candle. Grumpo sits on the left chair, Nibbo on the right.
Reverse '1 thing, 2 people': ONE bill, and NOBODY wants it (hot potato). Structure O (hot potato: the
unwanted thing keeps coming back, every pass sneakier). Ending: both humiliated.
  0. A waiter's gloved arm drops the bill on the table: $248. Both: shock.
  1. Ping-pong: they shove it back and forth faster and faster, then both push at once — it buckles,
     pops up and lands on Grumpo's head like a hat. Nibbo laughs.
  2. Grumpo fakes a huge yawn-stretch and "accidentally" sweeps it to Nibbo, then whistles.
     Nibbo folds it into a paper plane — it loops and flies right into Grumpo's whistling mouth.
     Grumpo spits it back to Nibbo's side.
  3. Grumpo tiptoes off to the EXIT door. Nibbo throws the bill like a ninja star: THUNK, it sticks in the
     door right in front of his face. Nibbo waves. Grumpo stomps back and slams it down at Nibbo's place.
  4. Both push at once again — it pops up and lands on the candle: FWOOSH, the bill burns to ash!
     An ember lights the tablecloth, they blow it out (a burnt hole stays). Relief: high five, chill.
  5. The waiter brings a NEW, much longer bill: + the burnt tablecloth = $1,248. Both faint off their chairs.
Hook: "Dinner for 2, but" / "WHO PAYS?"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 22.9
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

FLOOR = 1640.0
SEAT = 1394.0
GHOME = (272.0, SEAT - GR)
NHOME = (818.0, SEAT - NR)
GFLOOR_Y = FLOOR - GR + 8
NFLOOR_Y = FLOOR - NR + 8
TCX, TTOP, TRX, TRY = 545.0, 1350.0, 226.0, 44.0     # table top ellipse
RB = 1356.0                                          # receipt base y when standing on the table
RG, RN = 408.0, 684.0                                # receipt spots: Grumpo's side / Nibbo's side
CANDLE = (545.0, 1318.0)                             # holder base; candle body top at y 1180
FLAME_Y = 1176.0
DOOR_STICK = (64.0, 1462.0)                          # where the thrown bill sticks in the exit door
HOLE = (612.0, 1440.0)                               # burnt hole in the tablecloth

# ---------------------------------------------------------------- timeline
T_PLACE, T_ARMOUT = 0.48, 0.95
T_UNR0, T_UNR1 = 0.5, 0.78
T_SHOCK = 0.92
PONG = [(1.30, 1.72, "G", TCX, RN), (1.92, 2.22, "N", RN, RG), (2.32, 2.52, "G", RG, RN),
        (2.60, 2.74, "N", RN, RG), (2.80, 2.91, "G", RG, RN), (2.96, 3.05, "N", RN, RG),
        (3.10, 3.18, "G", RG, RN), (3.23, 3.36, "N", RN, TCX)]
T_DUEL1, T_POP1, T_HAT = 3.36, 4.05, 4.62
T_NLAUGH0, T_NLAUGH1 = 4.72, 5.45
T_GRAB, T_PUTD = 5.45, 5.85
T_YAWN0, T_YAWN1, T_SWEEP, T_SWEPT = 5.95, 6.55, 6.78, 7.05
T_WHIS0, T_WHIS1 = 7.05, 8.85
T_NFROWN, T_NSLY, T_FOLD0, T_FOLD = 7.12, 7.42, 7.58, 7.82
T_FLY0, T_GULP = 7.98, 8.85
T_SPIT, T_SPLAND = 9.2, 9.45
T_GLARE = 9.5
T_SNEAK, T_HOPDOWN = 9.85, 10.2
G_HOPS = [10.2, 10.5, 10.8, 11.1]
G_HOPX = [232.0, 212.0, 192.0, 176.0]
T_NSEE, T_NGRAB, T_THROW, T_STICK = 10.32, 10.48, 10.88, 11.38
T_GTURN, T_NWAVE0, T_NWAVE1 = 11.9, 11.95, 12.45
T_GYANK, T_GBACK0, T_GBACK1 = 12.3, 12.4, 12.95
T_SLAMN = 13.12
T_NPUSH0, T_DUEL2, T_POP2, T_APEX2, T_FIRE = 13.28, 13.45, 14.15, 14.48, 14.8
T_BURN1, T_EMBER, T_CLOTH, T_BLOW0, T_OUT = 15.5, 15.3, 15.55, 15.98, 16.4
T_GRIN, T_FIVE, T_CHILL0 = 16.62, 16.98, 17.3
T_ARM2, T_PLACE2, T_ARMOUT2 = 18.2, 18.68, 19.1
T_UNR2A, T_UNR2B, T_NEWROW, T_TOTAL = 18.75, 19.45, 19.3, 19.55
T_LEAN, T_GASP = 20.25, 20.6
T_FAINTG, T_FAINTN = 21.0, 21.1
T_FLOORG, T_FLOORN = 21.48, 21.58
T_SNUFF = 22.3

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
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#140c22" stop-opacity="0"/><stop offset="1" stop-color="#140c22" stop-opacity="0.4"/></radialGradient>'
    '<pattern id="damask" width="90" height="110" patternUnits="userSpaceOnUse"><rect width="90" height="110" fill="#8a2f3c"/>'
    '<path d="M45 14 q14 16 0 34 q-14 -18 0 -34z M45 62 q14 16 0 34 q-14 -18 0 -34z" fill="#9c3d4a"/>'
    '<path d="M0 55 q8 -10 0 -20 M90 55 q-8 -10 0 -20" fill="none" stroke="#9c3d4a" stroke-width="6"/>'
    '<circle cx="45" cy="55" r="5" fill="#a8505c"/></pattern>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4a2a"/><stop offset="1" stop-color="#5a321c"/></linearGradient>'
    '<linearGradient id="wains" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5e3520"/><stop offset="1" stop-color="#4a2816"/></linearGradient>'
    '<radialGradient id="sconceglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe3a0" stop-opacity="0.75"/><stop offset="1" stop-color="#ffe3a0" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="candleglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd27a" stop-opacity="0.55"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="fireglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ff9a2a" stop-opacity="0.6"/><stop offset="1" stop-color="#ff9a2a" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e4e2ee"/></linearGradient>'
    '<linearGradient id="chairw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a5643a"/><stop offset="1" stop-color="#83482a"/></linearGradient>'
)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = INK
    base = mix_hex("#9466e0", "#ff6a52", red)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    eyes = (f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
            f'<circle cx="{-34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/>')
    closed = f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    brows_angry = f'<path d="M-76 -36 L -20 -6 M76 -36 L 20 -6" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    if kind == "content":
        o.append(cover + closed + brows_flat +
                 f'<path d="M-30 64 q32 26 62 -4" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 '<ellipse cx="-74" cy="52" rx="16" ry="9" fill="#ff7fa0" opacity="0.5"/><ellipse cx="74" cy="52" rx="16" ry="9" fill="#ff7fa0" opacity="0.5"/>')
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 + brows_angry +
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "yawn":
        o.append(cover + closed + brows_up +
                 f'<ellipse cx="0" cy="76" rx="30" ry="34" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>'
                 '<ellipse cx="0" cy="94" rx="16" ry="9" fill="#ff7a8a"/>')
    elif kind == "whistle":
        o.append(eyes + f'<path d="M-60 16 h44 v-22 h-44z M16 16 h44 v-22 h-44z" fill="{base}"/>'
                 f'<path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>' + brows_up +
                 f'<circle cx="10" cy="72" r="13" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif kind == "puffed":
        o.append(f'<ellipse cx="-38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-38" cy="18" r="7" fill="{ink}"/><circle cx="38" cy="18" r="7" fill="{ink}"/>' + brows_up +
                 f'<ellipse cx="-62" cy="70" rx="30" ry="24" fill="{base}" stroke="{ink}" stroke-width="5"/><ellipse cx="62" cy="70" rx="30" ry="24" fill="{base}" stroke="{ink}" stroke-width="5"/>'
                 f'<path d="M-10 74 q10 -8 20 0 q-10 8 -20 0z" fill="#4a0a14" stroke="{ink}" stroke-width="5"/>')
    elif kind == "blow":
        o.append(cover + closed + brows_flat +
                 f'<ellipse cx="-58" cy="66" rx="24" ry="20" fill="{base}" stroke="{ink}" stroke-width="5"/><ellipse cx="58" cy="66" rx="24" ry="20" fill="{base}" stroke="{ink}" stroke-width="5"/>'
                 f'<ellipse cx="6" cy="72" rx="12" ry="10" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "evil":
        o.append(eyes + f'<path d="M-60 16 h44 v-22 h-44z M16 16 h44 v-22 h-44z" fill="{base}"/>'
                 f'<path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>' + brows_angry +
                 f'<path d="M-50 56 Q 0 76 50 56 Q 40 104 0 104 Q -40 104 -50 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 '<path d="M-44 60 Q 0 76 44 60 L40 72 Q 0 86 -40 72Z" fill="#fff"/>')
    elif kind == "grin":
        o.append(cover + closed + brows_flat +
                 f'<path d="M-50 56 Q 0 72 50 56 Q 40 104 0 104 Q -40 104 -50 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 '<path d="M-44 60 Q 0 74 44 60 L40 72 Q 0 86 -40 72Z" fill="#fff"/>')
    elif kind == "chill":
        o.append(cover + closed + brows_flat +
                 f'<path d="M-32 66 q34 24 66 -6" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "blast":
        o.append(f'<ellipse cx="-38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-38" cy="16" r="6" fill="{ink}"/><circle cx="38" cy="16" r="6" fill="{ink}"/>'
                 f'<path d="M-72 -44 Q -40 -66 -8 -46 M8 -46 Q 40 -66 72 -44" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-48 58 Q 0 50 48 58 Q 46 116 0 116 Q -46 116 -48 58Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-30 100 q30 -16 60 0 q-10 12 -30 12 q-20 0 -30 -12z" fill="#ff7a8a"/>')
    elif kind == "dizzy":
        o.append(cover + f'<path d="M-54 0 l32 32 M-22 0 l-32 32 M22 0 l32 32 M54 0 l-32 32" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 + brows_up + f'<path d="M-30 74 q10 -12 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def heart(x, y, s, col="#ff4f8f", op=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})" opacity="{op:.2f}">'
            f'<path d="M0 12 C -30 -8 -22 -34 0 -20 C 22 -34 30 -8 0 12Z" fill="{col}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')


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
    if kind == "content":
        o.append(cheeks + closed + f'<path d="M-9 10 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M6 14 q6 6 10 -2" fill="#ff7a8a" stroke="{d}" stroke-width="2.5"/>')
    elif kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 + det_b + f'<rect x="-11" y="10" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "jaw":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="24" rx="9" ry="17" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "innocent":
        o.append(cheeks + closed + f'<circle cx="2" cy="15" r="4.5" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>'
                 f'<path d="M-24 -16 l12 -4 M24 -16 l-12 -4" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "joy":
        o.append(cheeks + closed + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "laugh":
        sh = 2 * math.sin(t * 40)
        o.append(cheeks + f'<path d="M-22 -6 l10 -4 l-10 -4 M22 -6 l-10 -4 l10 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-15 {6+sh:.1f} q15 24 30 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>'
                 '<path d="M-30 -2 q-6 8 -2 12 M30 -2 q6 8 2 12" fill="none" stroke="#6fd0ff" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "wow":
        o.append(f'<ellipse cx="-14" cy="-4" rx="7" ry="11" fill="{d}"/><ellipse cx="14" cy="-4" rx="7" ry="11" fill="{d}"/>'
                 '<circle cx="-12" cy="-8" r="2.5" fill="#fff"/><circle cx="16" cy="-8" r="2.5" fill="#fff"/>' + cheeks +
                 f'<ellipse cx="0" cy="20" rx="11" ry="14" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "puffed":
        o.append(eyes + det_b + f'<circle cx="-20" cy="14" r="12" fill="#ffd23c" stroke="{d}" stroke-width="2.5"/><circle cx="20" cy="14" r="12" fill="#ffd23c" stroke="{d}" stroke-width="2.5"/>'
                 f'<ellipse cx="0" cy="16" rx="5" ry="4" fill="#7a2a1a"/>')
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def dust(x, y, p, s=1.0, col="#efe6da", st="#b8a894"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(20 + 24*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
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


def note(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    yy = y - 90 * p
    xx = x - 30 * math.sin(p * 6)
    return (f'<g transform="translate({xx:.1f} {yy:.1f}) rotate({-15+20*math.sin(p*8):.0f})" opacity="{1 - p:.2f}">'
            f'<ellipse cx="0" cy="0" rx="13" ry="10" fill="#fff" stroke="{OL}" stroke-width="4" transform="rotate(-20)"/>'
            f'<path d="M11 -3 V-46 q16 6 18 20" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
            '<path d="M11 -3 V-46 q16 6 18 20" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/></g>')


def puff(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = [f'<g opacity="{1-p:.2f}">']
    for k in range(7):
        a = k * 0.9
        d = (20 + 60 * p) * s
        o.append(f'<circle cx="{x + d*math.cos(a):.1f}" cy="{y + d*math.sin(a):.1f}" r="{(16 + 16*p)*s:.1f}" fill="#ffffff" stroke="#c8c4d6" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def wind(x, y, dirx, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(3):
        q = (p * 2.5 + k * 0.33) % 1
        xx = x + dirx * (20 + 120 * q)
        yy = y + (k - 1) * 22
        o.append(f'<path d="M{xx:.1f} {yy:.1f} q{dirx*20:.1f} -12 {dirx*40:.1f} 0" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="{(1-q)*0.9:.2f}"/>')
    return "".join(o)


def flames(x, y, w, h, t, seed=0):
    """little cartoon flame cluster sitting on (x, y), width w, height h."""
    if h <= 1:
        return ""
    o = [f'<ellipse cx="{x:.1f}" cy="{y - h*0.4:.1f}" rx="{w*1.6:.1f}" ry="{h*1.4:.1f}" fill="url(#fireglow)"/>']
    n = max(1, int(w / 22))
    for k in range(n):
        fx = x - w / 2 + (k + 0.5) * w / n
        fh = h * (0.7 + 0.3 * math.sin(t * 23 + k * 2.1 + seed))
        fw = w / n * 0.75
        o.append(f'<path d="M{fx-fw:.1f} {y:.1f} Q {fx-fw*1.1:.1f} {y-fh*0.5:.1f} {fx+3*math.sin(t*17+k):.1f} {y-fh:.1f} Q {fx+fw*1.1:.1f} {y-fh*0.5:.1f} {fx+fw:.1f} {y:.1f}Z" '
                 f'fill="#ff7a1a" stroke="#c23a0a" stroke-width="3" stroke-linejoin="round"/>'
                 f'<path d="M{fx-fw*0.5:.1f} {y:.1f} Q {fx-fw*0.5:.1f} {y-fh*0.35:.1f} {fx:.1f} {y-fh*0.6:.1f} Q {fx+fw*0.5:.1f} {y-fh*0.35:.1f} {fx+fw*0.5:.1f} {y:.1f}Z" fill="#ffe14a"/>')
    return "".join(o)


def smoke(x, y, t, t0, dur=2.0, s=1.0):
    k = t - t0
    if k < 0 or k > dur:
        return ""
    o = []
    for j in range(4):
        q = ((k * 0.9 + j * 0.25) % 1)
        a = (1 - k / dur) * (1 - q)
        o.append(f'<circle cx="{x + 18*math.sin(q*6 + j):.1f}" cy="{y - q*140*s:.1f}" r="{(10 + 22*q)*s:.1f}" fill="#9a96a8" opacity="{0.55*a:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- props
def icon(kind):
    if kind == "pasta":
        return ('<ellipse cx="0" cy="4" rx="13" ry="5" fill="#fff" stroke="#221c2e" stroke-width="2.5"/>'
                '<path d="M-8 2 q3 -8 6 0 q3 -8 6 0 q3 -8 6 0" fill="none" stroke="#f0b42a" stroke-width="3"/><circle cx="1" cy="-3" r="3" fill="#e0402a"/>')
    if kind == "drink":
        return ('<path d="M-7 -9 h14 l-2 17 h-10z" fill="#bfe8ff" stroke="#221c2e" stroke-width="2.5"/><path d="M2 -9 l5 -6" stroke="#ff5a6e" stroke-width="3"/>')
    if kind == "cake":
        return ('<path d="M-11 8 L11 8 L11 -2 L-11 -8Z" fill="#ffe0a0" stroke="#221c2e" stroke-width="2.5" stroke-linejoin="round"/>'
                '<path d="M-11 -8 L11 -2 L11 1 L-11 -4Z" fill="#ff8fc0"/><circle cx="2" cy="-9" r="3" fill="#e8243a"/>')
    if kind == "bread":
        return '<ellipse cx="0" cy="2" rx="12" ry="7" fill="#d9944a" stroke="#221c2e" stroke-width="2.5"/><path d="M-5 -1 l3 4 M1 -2 l3 4" stroke="#8a5222" stroke-width="2"/>'
    if kind == "cloth":
        return ('<rect x="-11" y="-9" width="22" height="18" rx="2" fill="#fff" stroke="#221c2e" stroke-width="2.5"/>'
                '<ellipse cx="2" cy="1" rx="6" ry="5" fill="#221c2e"/><path d="M8 -9 q6 -8 2 -14 q8 4 4 14z" fill="#ff7a1a" stroke="#c23a0a" stroke-width="1.5"/>')
    return ""


def receipt(x, yb, h, rot=0.0, sx=1.0, sy=1.0, kind="a", burn=0.0, t=0.0, flash=0.0, wid=None):
    """upright bill slip standing at (x, yb) (its bottom). kind a: $248, b: $1,248 (long, with burnt-cloth row)."""
    w = wid if wid is not None else (126 if kind == "a" else 152)
    hw = w / 2
    zz = 8
    top = " ".join(f"L{-hw + i*w/10:.1f} {-h + (zz if i % 2 else 0):.1f}" for i in range(11))
    bot = " ".join(f"L{hw - i*w/10:.1f} {(-zz if i % 2 else 0):.1f}" for i in range(11))
    path = f"M{-hw:.1f} {-h+0:.1f} {top} {bot}Z"
    cid = f"rc{int(x*7)%9973}_{int(yb)}_{kind}"
    o = [f'<g transform="translate({x:.1f} {yb:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">']
    clip = ""
    if burn > 0:
        ye = -h * burn
        o.append(f'<defs><clipPath id="{cid}"><rect x="{-hw-20:.1f}" y="{-h-20:.1f}" width="{w+40:.1f}" height="{h+20+ye:.1f}"/></clipPath></defs>')
        clip = f' clip-path="url(#{cid})"'
    o.append(f'<g{clip}>')
    o.append(f'<path d="{path}" fill="#fffdf4" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M{hw-10:.1f} {-h+14:.1f} V-14" stroke="#e8e2cc" stroke-width="6"/>')
    rows = ["pasta", "drink", "cake"] if kind == "a" else ["pasta", "drink", "cake", "bread", "pasta", "drink"]
    if h > 60:
        y = -h + 30
        for r in rows:
            if y > -52:
                break
            o.append(f'<g transform="translate({-hw+24:.1f} {y:.1f})">{icon(r)}</g>'
                     f'<path d="M{-hw+44:.1f} {y+4:.1f} H{hw-16:.1f}" stroke="#b8b2a0" stroke-width="3.5" stroke-dasharray="3 6" stroke-linecap="round"/>')
            y += 29
        if kind == "b" and h > 300:
            yy = -112
            fl = 0.5 + 0.5 * math.sin(t * 18) if flash > 0 else 0
            o.append(f'<rect x="{-hw+8:.1f}" y="{yy-18:.1f}" width="{w-16:.1f}" height="34" rx="8" fill="#ff5a4a" opacity="{0.25 + 0.5*flash*fl:.2f}"/>'
                     f'<g transform="translate({-hw+26:.1f} {yy:.1f}) scale(1.25)">{icon("cloth")}</g>'
                     f'<path d="M{-hw+48:.1f} {yy+4:.1f} H{hw-16:.1f}" stroke="#c0402a" stroke-width="4" stroke-dasharray="3 6" stroke-linecap="round"/>')
        tot_y = -24
        o.append(f'<path d="M{-hw+10:.1f} {tot_y-38:.1f} H{hw-10:.1f}" stroke="{OL}" stroke-width="3" stroke-dasharray="7 5"/>')
        txt = "$248" if kind == "a" else "$1,248"
        fs = 40 if kind == "a" else 37
        o.append(f'<text x="0" y="{tot_y:.1f}" font-family="Fredoka" font-weight="700" font-size="{fs}" text-anchor="middle" fill="#c8202a">{txt}</text>')
    o.append('</g>')
    if burn > 0:
        ye = -h * burn
        o.append(flames(0, ye + 4, w * 0.9, 34 + 20 * math.sin(t * 9), t))
        o.append(f'<path d="M{-hw:.1f} {ye:.1f} H{hw:.1f}" stroke="#3a2418" stroke-width="7" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def plane(x, y, rot, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M50 0 L-46 -30 L-26 0 L-46 30Z" fill="#fffdf4" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M50 0 L-26 0 L-40 10Z" fill="#e8e2cc" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            '<path d="M-20 -14 h22" stroke="#c8202a" stroke-width="4" stroke-linecap="round"/></g>')


# ---------------------------------------------------------------- room
def door_swing(t):
    k = max(seg(t, -0.2, 0.15) * (1 - seg(t, 0.95, 1.4)), seg(t, T_ARM2 - 0.15, T_ARM2 + 0.15) * (1 - seg(t, T_ARMOUT2, T_ARMOUT2 + 0.45)))
    wob = 0.0
    for t0 in (1.0, T_ARMOUT2 + 0.2):
        kk = t - t0
        if 0 <= kk < 0.8:
            wob += 0.18 * math.exp(-kk * 6) * math.sin(kk * 22)
    return cl(k + wob, -0.2, 1)


def room(t):
    o = []
    o.append(f'<rect x="-900" y="-600" width="2900" height="{FLOOR+600}" fill="url(#damask)"/>')
    # crown moulding
    o.append(f'<rect x="-900" y="-600" width="2900" height="{860+600}" fill="#5a2028"/>'
             f'<rect x="-900" y="852" width="2900" height="26" fill="#d9b46a" stroke="{OL}" stroke-width="6"/>')
    # wainscot
    o.append(f'<rect x="-900" y="1400" width="2900" height="{FLOOR-1400}" fill="url(#wains)"/>'
             f'<rect x="-900" y="1392" width="2900" height="20" fill="#7a4628" stroke="{OL}" stroke-width="5"/>')
    for x in range(-860, 2000, 190):
        o.append(f'<rect x="{x}" y="1436" width="150" height="{FLOOR-1470}" rx="8" fill="none" stroke="#3a1e10" stroke-width="5"/>')
    # sconces
    for sx in (360, 735):
        o.append(f'<circle cx="{sx}" cy="1010" r="150" fill="url(#sconceglow)"/>'
                 f'<rect x="{sx-10}" y="1020" width="20" height="40" rx="6" fill="#c9963a" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{sx-34} 1020 L{sx-22} 970 H{sx+22} L{sx+34} 1020Z" fill="#ffe6b0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # painting (spaghetti still life) between the sconces
    px0, py0 = 455, 950
    o.append(f'<rect x="{px0}" y="{py0}" width="180" height="140" rx="6" fill="#d9b46a" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{px0+14}" y="{py0+14}" width="152" height="112" fill="#2f5a46"/>'
             f'<ellipse cx="{px0+90}" cy="{py0+92}" rx="56" ry="18" fill="#fff" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M{px0+50} {py0+86} q10 -26 20 0 q10 -26 20 0 q10 -26 20 0 q10 -26 20 0" fill="none" stroke="#f0b42a" stroke-width="7"/>'
             f'<circle cx="{px0+82}" cy="{py0+70}" r="9" fill="#e0402a"/><circle cx="{px0+104}" cy="{py0+74}" r="8" fill="#e0402a"/>'
             f'<path d="M{px0+120} {py0+40} l20 -20" stroke="#cfd6de" stroke-width="6" stroke-linecap="round"/>')
    # EXIT door (left)
    o.append(f'<rect x="-40" y="1070" width="232" height="{FLOOR-1070}" rx="6" fill="#3b6e4f" stroke="{OL}" stroke-width="7"/>'
             f'<rect x="-20" y="1092" width="192" height="{FLOOR-1110}" rx="4" fill="#4b8460" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="-10" y="1330" width="172" height="26" rx="10" fill="#cfd6de" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="30" y="1130" width="90" height="120" rx="8" fill="#a8d8f0" stroke="{OL}" stroke-width="5" opacity="0.8"/>')
    # exit sign (pictogram: running figure + arrow)
    o.append(f'<rect x="10" y="990" width="140" height="62" rx="8" fill="#2fbf5a" stroke="{OL}" stroke-width="5"/>'
             f'<g transform="translate(48 1021)" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'
             '<circle cx="4" cy="-18" r="6" fill="#fff" stroke="none"/><path d="M0 -8 l-6 14 l-10 6 M0 -8 l10 6 l8 -4 M-6 6 l8 12 M-2 -4 l-12 2"/></g>'
             f'<path d="M84 1021 h40 m-14 -14 l14 14 l-14 14" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    # kitchen swing door (right)
    k = door_swing(t)
    dx0, dx1 = 930, 1150
    xw = lerp(dx0, dx1 - 30, k * 0.75)
    o.append(f'<rect x="{dx0-10}" y="1060" width="{dx1-dx0+20}" height="{FLOOR-1060}" fill="#ffd98a"/>'
             f'<rect x="{dx0-10}" y="1060" width="{dx1-dx0+20}" height="{FLOOR-1060}" fill="none" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<path d="M{xw:.1f} 1066 L{dx1-4} 1066 L{dx1-4} {FLOOR-4} L{xw:.1f} {FLOOR-4}Z" fill="#8a4a2a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    pcx = (xw + dx1) / 2
    prx = max(6, 42 * (dx1 - xw) / (dx1 - dx0))
    o.append(f'<ellipse cx="{pcx:.1f}" cy="1200" rx="{prx:.1f}" ry="42" fill="#ffe9a8" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="{pcx:.1f}" cy="1200" rx="{prx*0.7:.1f}" ry="30" fill="#fff6c8"/>')
    # floor
    o.append(f'<rect x="-900" y="{FLOOR}" width="2900" height="900" fill="url(#floorg)"/>')
    for kx in range(-12, 30):
        o.append(f'<path d="M{kx*100} {FLOOR} L{(kx*100-545)*1.9+545:.0f} 2500" stroke="#4a2812" stroke-width="4" opacity="0.5"/>')
    o.append(f'<rect x="-900" y="{FLOOR-10}" width="2900" height="16" fill="#3a1e10"/>')
    return "".join(o)


def chair_back(x, seat):
    o = [shadow(x, FLOOR + 6, 130, 1.0)]
    o.append(f'<g stroke="{OL}" stroke-width="7" stroke-linejoin="round">'
             f'<rect x="{x-104}" y="{seat-300}" width="26" height="{FLOOR-seat+300}" rx="10" fill="url(#chairw)"/>'
             f'<rect x="{x+78}" y="{seat-300}" width="26" height="{FLOOR-seat+300}" rx="10" fill="url(#chairw)"/>'
             f'<path d="M{x-116} {seat-284} Q {x} {seat-340} {x+116} {seat-284} L{x+116} {seat-244} Q {x} {seat-296} {x-116} {seat-244}Z" fill="#a5643a"/>'
             f'<rect x="{x-80}" y="{seat-200}" width="160" height="18" rx="8" fill="#94592c"/></g>')
    return "".join(o)


def chair_front(x, seat):
    return (f'<g stroke="{OL}" stroke-width="7" stroke-linejoin="round">'
            f'<rect x="{x-124}" y="{seat-4}" width="248" height="34" rx="12" fill="#a5643a"/>'
            f'<path d="M{x-96} {seat+30} L{x-104} {FLOOR+4} M{x+96} {seat+30} L{x+104} {FLOOR+4}" stroke-width="22" stroke-linecap="round"/></g>'
            f'<path d="M{x-96} {seat+30} L{x-104} {FLOOR+4} M{x+96} {seat+30} L{x+104} {FLOOR+4}" stroke="#94592c" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M{x-110} {seat+6} H{x+110}" stroke="#c98a56" stroke-width="6" stroke-linecap="round"/>')


def table_jump(t):
    j = 0.0
    for t0, a in ((T_SLAMN, 14), (T_PLACE, 4), (T_DUEL1, 6), (T_DUEL2, 6)):
        k = t - t0
        if 0 <= k < 0.35:
            j += a * math.sin(math.pi * k / 0.35)
    return j


def hole_state(t):
    return seg(t, T_OUT - 0.1, T_OUT + 0.2)


def table_svg(t, layer):
    o = []
    j = table_jump(t)
    if layer == "skirt":
        o.append(shadow(TCX, FLOOR + 10, 280, 1.0))
        hem = " ".join(f"Q {TCX - TRX - 16 + (i+0.5)*(2*TRX+32)/8:.1f} {1625 + 16:.1f} {TCX - TRX - 16 + (i+1)*(2*TRX+32)/8:.1f} 1620" for i in range(8))
        o.append(f'<path d="M{TCX-TRX:.1f} {TTOP:.1f} L{TCX-TRX-16:.1f} 1620 {hem} L{TCX+TRX:.1f} {TTOP:.1f}Z" fill="url(#cloth)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
        for k in range(5):
            xx = TCX - TRX + 60 + k * (2 * TRX - 120) / 4
            o.append(f'<path d="M{xx:.1f} {TTOP+46:.1f} Q {xx + (xx-TCX)*0.05:.1f} 1500 {xx + (xx-TCX)*0.08:.1f} 1618" fill="none" stroke="#d6d2e4" stroke-width="7" stroke-linecap="round"/>')
        # burnt hole + fire on the cloth front
        hp = hole_state(t)
        if hp > 0:
            hx, hy = HOLE
            o.append(f'<path d="M{hx-30} {hy} q4 -22 26 -24 q24 -2 32 16 q8 20 -12 30 q-22 10 -38 -4 q-10 -8 -8 -18z" fill="#3a2418" opacity="{hp:.2f}"/>'
                     f'<path d="M{hx-18} {hy+2} q4 -12 16 -12 q14 0 16 10 q2 12 -10 16 q-14 4 -20 -6z" fill="#120a08" opacity="{hp:.2f}"/>')
            o.append(smoke(hx, hy - 20, t, T_OUT, 2.2, 0.8))
        if T_CLOTH <= t < T_OUT:
            g = eout(seg(t, T_CLOTH, T_BLOW0)) * (1 - eio(seg(t, T_BLOW0 + 0.15, T_OUT)))
            o.append(flames(HOLE[0], HOLE[1] + 16, 60 + 30 * g, 70 * g, t, 3))
        return "".join(o)
    # top
    y = TTOP - j
    o.append(f'<ellipse cx="{TCX}" cy="{y:.1f}" rx="{TRX+6}" ry="{TRY+6}" fill="#ffffff" stroke="{OL}" stroke-width="7"/>'
             f'<ellipse cx="{TCX}" cy="{y-4:.1f}" rx="{TRX-20}" ry="{TRY-12}" fill="#f4f2fa"/>')
    # plates
    for px, sauce in ((RG + 6, "#e0402a"), (RN - 6, "#e0402a")):
        jp = j * 1.6
        o.append(f'<ellipse cx="{px}" cy="{y-6-jp:.1f}" rx="70" ry="17" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
                 f'<ellipse cx="{px}" cy="{y-8-jp:.1f}" rx="46" ry="10" fill="#eceaf4"/>'
                 f'<path d="M{px-24} {y-9-jp:.1f} q10 -6 22 0 q8 4 16 -2" fill="none" stroke="{sauce}" stroke-width="5" stroke-linecap="round"/>'
                 f'<circle cx="{px+20}" cy="{y-12-jp:.1f}" r="3" fill="#d9944a"/>')
    return "".join(o)


def candle_svg(t):
    x, yb = CANDLE
    j = table_jump(t) * 1.3
    o = [f'<g transform="translate(0 {-j:.1f})">']
    o.append(f'<path d="M{x-34} {yb+6} Q {x} {yb+18} {x+34} {yb+6} L{x+20} {yb-8} H{x-20}Z" fill="#d9b46a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<rect x="{x-8}" y="{yb-34}" width="16" height="30" fill="#d9b46a" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{x-26} {yb-34} h52 l-6 -12 h-40z" fill="#d9b46a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<rect x="{x-14}" y="1182" width="28" height="{yb-46-1182}" rx="5" fill="#fff4e0" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{x-14} 1192 q8 10 4 30" fill="none" stroke="#efe0c4" stroke-width="5"/>'
             f'<path d="M{x} 1182 v-10" stroke="{OL}" stroke-width="4"/>')
    lit = t < T_SNUFF
    if lit:
        fl = 1 + 0.12 * math.sin(t * 19) + 0.06 * math.sin(t * 41)
        lean = 0.0
        for t0, a in ((T_PLACE, -14), (T_PLACE2, -14), (T_BLOW0, 18), (T_FIVE, -8)):
            k = t - t0
            if 0 <= k < 0.6:
                lean += a * math.exp(-k * 6) * math.sin(k * 20 + 1.5)
        o.append(f'<circle cx="{x}" cy="{FLAME_Y-14}" r="120" fill="url(#candleglow)"/>'
                 f'<g transform="translate({x} {FLAME_Y}) rotate({lean:.1f}) scale(1 {fl:.3f})">'
                 '<path d="M0 -40 Q 14 -12 9 -2 Q 0 6 -9 -2 Q -14 -12 0 -40Z" fill="#ffb02a" stroke="#d45a0a" stroke-width="3"/>'
                 '<path d="M0 -22 Q 6 -8 3 -3 Q 0 0 -3 -3 Q -6 -8 0 -22Z" fill="#fff3a8"/></g>')
    else:
        o.append(smoke(x, FLAME_Y - 12, t, T_SNUFF, 1.4, 0.6))
    o.append('</g>')
    return "".join(o)


def waiter_arm(hx, hy, holding=None):
    """black sleeve from the kitchen door (right) + white cuff + white glove."""
    sx, sy = 1300, hy - 60
    o = [f'<path d="M{sx} {sy:.1f} Q {(sx+hx)/2:.1f} {hy-90:.1f} {hx+46:.1f} {hy-14:.1f}" fill="none" stroke="{OL}" stroke-width="58" stroke-linecap="round"/>'
         f'<path d="M{sx} {sy:.1f} Q {(sx+hx)/2:.1f} {hy-90:.1f} {hx+46:.1f} {hy-14:.1f}" fill="none" stroke="#2a2a36" stroke-width="46" stroke-linecap="round"/>'
         f'<path d="M{sx} {sy-14:.1f} Q {(sx+hx)/2:.1f} {hy-104:.1f} {hx+60:.1f} {hy-30:.1f}" fill="none" stroke="#44445a" stroke-width="8" stroke-linecap="round"/>'
         f'<g transform="translate({hx+46:.1f} {hy-14:.1f}) rotate(-28)"><rect x="-14" y="-26" width="26" height="52" rx="8" fill="#ffffff" stroke="{OL}" stroke-width="5"/></g>']
    if holding:
        o.append(holding)
    o.append(f'<g transform="translate({hx:.1f} {hy:.1f})">'
             f'<ellipse cx="14" cy="-2" rx="34" ry="26" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M-14 -16 q-12 6 -4 18 M-6 6 q-14 8 0 18" fill="#ffffff" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
             '<path d="M8 -12 q14 -4 24 4" fill="none" stroke="#d6d2e4" stroke-width="5" stroke-linecap="round"/></g>')
    return "".join(o)


# ---------------------------------------------------------------- bill state
def receipt_state(t):
    """returns dict(mode, x, y, rot, sx, sy, h, kind, burn) or None. modes: table, air, head, plane, door, hand, burn, gone."""
    h0 = 162.0
    r = dict(x=TCX, y=RB, rot=0.0, sx=1.0, sy=1.0, h=h0, kind="a", burn=0.0, mode="table", layer="front")
    if t < T_PLACE:
        hx, hy = arm_pos(t)
        r.update(x=hx, y=hy + h0 + 6, h=h0 * 0.35 + 0.65 * h0 * 0, mode="arm")
        r["h"] = h0 * 0.4
        r["y"] = hy + r["h"] + 4
        return r
    if t < T_UNR1 + 0.3:
        p = eback(seg(t, T_UNR0, T_UNR1), 2.0)
        r["h"] = lerp(h0 * 0.4, h0, p)
        return r
    # ping-pong
    if t < T_DUEL1:
        x = TCX
        for (a, b, who, xa, xb) in PONG:
            if t >= a:
                x = lerp(xa, xb, eout(seg(t, a, b)))
        r["x"] = x
        # tilt in the push direction
        for (a, b, who, xa, xb) in PONG:
            if a <= t < b + 0.12:
                d = 1 if xb > xa else -1
                r["rot"] = d * 10 * math.sin(math.pi * seg(t, a, b + 0.12))
        return r
    if t < T_POP1:
        p = seg(t, T_DUEL1, T_POP1)
        r["sx"] = lerp(1.0, 0.45, ein(p)) + 0.03 * math.sin(t * 70)
        r["sy"] = lerp(1.0, 1.12, p)
        return r
    if t < T_HAT:
        p = seg(t, T_POP1, T_HAT)
        x, y = arcp(p, (TCX, RB), (GHOME[0] + 6, GHOME[1] - GR + 8), 240)
        r.update(x=x, y=y, rot=720 * eout(p), mode="air", sx=lerp(0.6, 1, eout(seg(t, T_POP1, T_POP1 + 0.2))), sy=1.0)
        return r
    if t < T_GRAB:
        sx, sy = squash(t, T_HAT, 0.25, 0.25)
        r.update(x=GHOME[0] + 6, y=GHOME[1] - GR + 8, mode="head", sx=sx, sy=sy, rot=4 * math.sin((t - T_HAT) * 12) * math.exp(-(t - T_HAT) * 3))
        return r
    if t < T_PUTD:
        hp = g_hand_main(t)
        r.update(x=hp[0], y=hp[1] + h0 * 0.5, mode="hand")
        return r
    if t < T_SWEEP:
        r["x"] = RG
        return r
    if t < T_FOLD0:
        p = seg(t, T_SWEEP, T_SWEPT)
        r["x"] = lerp(RG, RN, eout(p))
        r["rot"] = 12 * math.sin(math.pi * p) + (5 * math.sin((t - T_SWEPT) * 25) * math.exp(-(t - T_SWEPT) * 6) if t > T_SWEPT else 0)
        return r
    if t < T_FOLD:
        hp = n_hand_main(t)
        r.update(x=hp[0], y=hp[1] + h0 * 0.5, mode="hand", sx=1 - 0.5 * seg(t, T_FOLD0 + 0.1, T_FOLD), rot=-8 * math.sin(t * 30))
        return r
    if t < T_GULP:
        if t < T_FLY0:
            hp = n_hand_main(t)
            r.update(x=hp[0] - 10, y=hp[1] - 20, mode="plane", rot=200)
            return r
        p = seg(t, T_FLY0, T_GULP)
        x, y, a = plane_path(p)
        r.update(x=x, y=y, rot=a, mode="plane")
        return r
    if t < T_SPIT:
        return None   # inside Grumpo's mouth
    if t < T_SPLAND:
        p = seg(t, T_SPIT, T_SPLAND)
        mx, my = GHOME[0] + 10, GHOME[1] + 68
        x, y = arcp(eout(p), (mx + 40, my), (RN, RB - 40), 120)
        r.update(x=x, y=y, rot=lerp(-10, 20, p), mode="plane")
        return r
    if t < T_NGRAB:
        sx, sy = squash(t, T_SPLAND, 0.3, 0.3)
        r.update(x=RN, sx=sx, sy=sy)
        return r
    if t < T_THROW:
        hp = n_hand_main(t)
        r.update(x=hp[0], y=hp[1] + h0 * 0.5, mode="hand", rot=-20 * seg(t, T_NGRAB + 0.15, T_THROW))
        return r
    if t < T_STICK:
        p = seg(t, T_THROW, T_STICK)
        hp0 = (NHOME[0] - 70, NHOME[1] - 150)
        x, y = arcp(p, hp0, DOOR_STICK, 260)
        r.update(x=x, y=y + h0 * 0.5, rot=-1080 * p, mode="air")
        return r
    if t < T_GYANK:
        k = t - T_STICK
        r.update(x=DOOR_STICK[0], y=DOOR_STICK[1] + h0 * 0.5, rot=-12 + 9 * math.exp(-k * 7) * math.sin(k * 40), mode="door")
        return r
    if t < T_SLAMN:
        hp = g_hand_main(t)
        r.update(x=hp[0], y=hp[1] + h0 * 0.5, mode="hand", rot=6 * math.sin(t * 10))
        return r
    if t < T_DUEL2:
        if t < T_NPUSH0:
            sx, sy = squash(t, T_SLAMN, 0.25, 0.35)
            r.update(x=RN, sx=sx, sy=sy)
            return r
        p = seg(t, T_NPUSH0, T_DUEL2)
        r["x"] = lerp(RN, TCX, eout(p))
        r["rot"] = -10 * math.sin(math.pi * p)
        return r
    if t < T_POP2:
        p = seg(t, T_DUEL2, T_POP2)
        r["sx"] = lerp(1.0, 0.45, ein(p)) + 0.03 * math.sin(t * 70)
        r["sy"] = lerp(1.0, 1.12, p)
        return r
    if t < T_FIRE:
        if t < T_APEX2:
            p = eout(seg(t, T_POP2, T_APEX2))
            y = lerp(RB, 1060, p)
        else:
            p = ein(seg(t, T_APEX2, T_FIRE))
            y = lerp(1060, FLAME_Y - 6, p)
        r.update(x=TCX + 30 * math.sin((t - T_POP2) * 5) * (1 - seg(t, T_APEX2, T_FIRE)), y=y, rot=540 * seg(t, T_POP2, T_FIRE),
                 mode="air", sx=lerp(0.6, 1, eout(seg(t, T_POP2, T_POP2 + 0.2))))
        return r
    if t < T_BURN1:
        p = seg(t, T_FIRE, T_BURN1)
        r.update(x=TCX, y=FLAME_Y - 6 + 8 * p, mode="burn", burn=eio(p) * 0.98, rot=3 * math.sin(t * 12))
        return r
    if t < T_ARM2:
        return None
    # second bill
    if t < T_PLACE2:
        hx, hy = arm_pos(t)
        h = h0 * 0.5
        r.update(x=hx, y=hy + h + 4, h=h, kind="b", mode="arm")
        return r
    p = eback(seg(t, T_UNR2A, T_UNR2B), 1.2)
    r.update(h=lerp(h0 * 0.5, 382, p), kind="b")
    if t > T_FAINTG:
        k = t - T_FAINTG
        r["rot"] = 3 * math.exp(-k * 4) * math.sin(k * 30)
    return r


def plane_path(p):
    """paper plane loop from Nibbo's hand to Grumpo's mouth."""
    q = eio(p)
    sx, sy = NHOME[0] - 70, NHOME[1] - 170
    ex, ey = GHOME[0] + 10, GHOME[1] + 66
    # base line + a loop in the middle
    bx, by = lerp(sx, ex, q), lerp(sy, ey, q) - 110 * math.sin(math.pi * q)
    loop = math.sin(math.pi * cl((q - 0.3) / 0.4))  # 0..1..0
    ang = 2 * math.pi * cl((q - 0.3) / 0.4)
    lx, ly = -70 * math.sin(ang) * (1 if 0.3 < q < 0.7 else 0), -70 * (1 - math.cos(ang)) * (1 if 0.3 < q < 0.7 else 0)
    x, y = bx + lx, by + ly
    q2 = min(1, q + 0.01)
    bx2, by2 = lerp(sx, ex, q2), lerp(sy, ey, q2) - 110 * math.sin(math.pi * q2)
    ang2 = 2 * math.pi * cl((q2 - 0.3) / 0.4)
    lx2, ly2 = -70 * math.sin(ang2) * (1 if 0.3 < q2 < 0.7 else 0), -70 * (1 - math.cos(ang2)) * (1 if 0.3 < q2 < 0.7 else 0)
    a = math.degrees(math.atan2((by2 + ly2) - y, (bx2 + lx2) - x)) if q < 0.995 else 200
    return x, y, a


def arm_pos(t):
    """waiter hand position (top of the bill)."""
    if t < 3:
        return kf(t, [(0.0, (880.0, 1110.0)), (T_PLACE, (TCX + 4, RB - 162 * 0.4 - 4)), (T_ARMOUT, (1260.0, 1060.0))], eout)
    return kf(t, [(T_ARM2, (1260.0, 1060.0)), (T_PLACE2, (TCX + 4, RB - 162 * 0.5 - 4)), (T_ARMOUT2, (1260.0, 1060.0))], eout)


# ---------------------------------------------------------------- characters
def g_hand_main(t):
    """Grumpo's (right) hand path for the bill-handling beats."""
    x0, y0 = GHOME
    if t < T_PUTD:
        return kf(t, [(T_GRAB - 0.2, (x0 + 100, y0 + 10)), (T_GRAB, (x0 + 20, y0 - GR - 10)), (T_GRAB + 0.12, (x0 + 30, y0 - GR - 40)),
                      (T_PUTD, (RG, RB - 81))], eio)
    # after the door: carry back and slam at Nibbo's place
    return kf(t, [(T_GYANK, (DOOR_STICK[0] + 6, DOOR_STICK[1])), (T_GBACK1, (x0 + 120, y0 - 120)), (T_SLAMN - 0.1, (RN - 30, RB - 200)),
                  (T_SLAMN, (RN, RB - 81))], eio)


def n_hand_main(t):
    x0, y0 = NHOME
    if t < T_FLY0 + 0.01:
        return kf(t, [(T_FOLD0 - 0.15, (x0 - 100, y0 + 20)), (T_FOLD0, (RN, RB - 90)), (T_FOLD0 + 0.12, (x0 - 70, y0 - 120)),
                      (T_FLY0 - 0.1, (x0 - 30, y0 - 150)), (T_FLY0, (x0 - 70, y0 - 170))], eio)
    return kf(t, [(T_NGRAB - 0.1, (x0 - 100, y0 + 20)), (T_NGRAB, (RN, RB - 90)), (T_NGRAB + 0.15, (x0 - 40, y0 - 120)),
                  (T_THROW - 0.15, (x0 + 60, y0 - 140)), (T_THROW, (x0 - 70, y0 - 150))], eio)


def g_state(t):
    x0, y0 = GHOME
    g = dict(x=x0, y=y0, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(1, 0), hands=[None, None],
             stars=False, vis=True, red=0.0, layer="seat")
    # content opener: patting belly
    if t < T_SHOCK:
        g["face"] = "content"
        g["hands"] = [None, (x0 + 40 + 16 * math.sin(t * 14), y0 + 70 + 10 * math.cos(t * 14))]
        g["rot"] = -4
        return g
    if t < 1.25:
        g["ex"], g["look"] = "shock", (1, 0.6)
        g["sx"], g["sy"] = squash(t, T_SHOCK, 0.3, -0.15)
        return g
    if t < T_DUEL1:
        g["ex"] = "suspicious"
        g["look"] = ((lerp(-1, 1, (receipt_state(t)["x"] - RG) / (RN - RG))) * 1.0, 0.7)
        # hand: pushes during G beats
        hp = None
        for (a, b, who, xa, xb) in PONG:
            if who == "G" and a - 0.12 <= t < b + 0.05:
                rx = receipt_state(t)["x"]
                hp = (rx - 62, RB - 60)
            if who == "N" and a <= t < b:
                hp = None
        g["hands"] = [None, hp]
        g["rot"] = 6 if hp else 0
        if t > 2.3:
            g["ex"] = "angry"
        return g
    if t < T_POP1:
        g["face"] = "strain"
        g["red"] = 0.4 * seg(t, T_DUEL1, T_POP1)
        g["x"] = x0 + 14 + 3 * math.sin(t * 60)
        g["rot"] = 12
        g["hands"] = [(TCX - 64, RB - 110), (TCX - 64, RB - 50)]
        return g
    if t < T_GRAB - 0.2:
        g["ex"], g["look"] = "shock", (0, -1)
        if t > T_HAT + 0.25:
            g["ex"] = "angry"
            g["red"] = 0.5 * seg(t, T_HAT + 0.25, T_HAT + 0.6)
        g["sx"], g["sy"] = squash(t, T_HAT, 0.25, 0.12)
        return g
    if t < T_YAWN0:
        g["ex"], g["look"] = "angry", (0.5, -0.5)
        g["red"] = 0.5 * (1 - seg(t, T_GRAB, T_YAWN0))
        g["hands"] = [None, g_hand_main(t)]
        return g
    if t < T_SWEPT + 0.1:
        # big fake yawn and stretch
        p = eout(seg(t, T_YAWN0, T_YAWN0 + 0.35))
        down = eio(seg(t, T_YAWN1, T_SWEEP))
        g["face"] = "yawn"
        g["sy"] = 1 + 0.08 * p * (1 - down)
        g["sx"] = 1 - 0.05 * p * (1 - down)
        lh = (lerp(x0 - 120, x0 - 170, p), lerp(y0 + 20, y0 - 210, p))
        rh = (lerp(x0 + 120, x0 + 170, p), lerp(y0 + 20, y0 - 210, p))
        if t >= T_YAWN1:
            # right arm swings down across the table, sweeping the bill
            sw = eio(seg(t, T_YAWN1, T_SWEPT))
            ang = lerp(-60, 10, sw)
            rr = lerp(270, 520, sw)
            rh = (x0 + rr * math.cos(math.radians(ang)) * 0.9, y0 + 40 + rr * math.sin(math.radians(ang)) * 0.55)
            rh = (lerp(x0 + 170, RN - 70, sw), lerp(y0 - 210, RB - 60, sw) if sw < 0.7 else RB - 60)
            if t >= T_SWEEP:
                rx = receipt_state(t)["x"]
                rh = (rx - 66, RB - 60)
            lh = (lerp(x0 - 170, x0 - 110, down), lerp(y0 - 210, y0 + 30, down))
            g["face"] = "yawn" if t < T_SWEEP - 0.05 else None
            g["ex"], g["look"] = "smug", (-0.6, -1)
        g["hands"] = [lh, rh]
        return g
    if t < T_GULP:
        g["face"] = "whistle"
        g["look"] = (-0.8, -1)
        g["rot"] = -6 + 3 * math.sin(t * 4)
        back = eio(seg(t, T_SWEPT + 0.1, T_SWEPT + 0.4))
        g["hands"] = [None, (lerp(RN - 66, x0 + 110, back), lerp(RB - 60, y0 + 40, back))]
        if back >= 1:
            g["hands"] = [None, None]
        return g
    if t < T_SPIT:
        g["face"] = "puffed"
        g["sx"], g["sy"] = squash(t, T_GULP, 0.25, -0.18)
        g["red"] = 0.3 * seg(t, T_GULP, T_SPIT)
        g["rot"] = -6
        return g
    if t < T_SNEAK:
        k = t - T_SPIT
        g["rot"] = 10 * math.exp(-k * 6) * math.sin(k * 20)
        g["ex"], g["look"] = ("shock", (1, 0)) if t < T_SPIT + 0.15 else ("angry", (1, 0))
        g["red"] = 0.55
        g["sx"], g["sy"] = squash(t, T_SPIT, 0.2, -0.2)
        return g
    if t < T_GBACK0:
        # sneaking off to the exit
        g["ex"], g["look"] = "smug", (-1, 0.2)
        g["red"] = 0.55 * (1 - seg(t, T_SNEAK, T_HOPDOWN))
        if t < T_HOPDOWN:
            p = seg(t, T_SNEAK + 0.05, T_HOPDOWN)
            x, y = arcp(p, (x0, y0), (G_HOPX[0], GFLOOR_Y), 70)
            g["x"], g["y"] = x, y
            g["layer"] = "floor"
            if p < 0.01:
                g["layer"] = "seat"
            return g
        g["layer"] = "floor"
        hx, hy = G_HOPX[-1], GFLOOR_Y
        for i in range(len(G_HOPS) - 1):
            if G_HOPS[i] <= t < G_HOPS[i + 1]:
                p = seg(t, G_HOPS[i], G_HOPS[i + 1])
                hx, hy = arcp(p, (G_HOPX[i], GFLOOR_Y), (G_HOPX[i + 1], GFLOOR_Y), 34)
                g["sx"], g["sy"] = (0.96, 1.05)
        g["x"], g["y"] = hx, hy
        if t >= G_HOPS[-1]:
            g["sx"], g["sy"] = squash(t, G_HOPS[-1], 0.25, 0.1)
        g["rot"] = -6
        if t >= T_STICK:
            g["ex"], g["look"] = "shock", (-1, -0.2)
            g["sx"], g["sy"] = squash(t, T_STICK, 0.25, -0.2)
            g["x"] = hx + 10 * eout(seg(t, T_STICK, T_STICK + 0.2))
        if t >= T_GTURN:
            g["ex"], g["look"] = "suspicious", (1, -0.3)
            g["rot"] = 0
        if t >= T_GYANK - 0.15:
            g["ex"], g["look"] = "angry", (-1, 0)
            g["red"] = 0.6 * seg(t, T_GYANK - 0.15, T_GYANK + 0.2)
            g["hands"] = [None, g_hand_main(t) if t >= T_GYANK else (lerp(hx - 60, DOOR_STICK[0] + 6, seg(t, T_GYANK - 0.15, T_GYANK)), lerp(GFLOOR_Y, DOOR_STICK[1], seg(t, T_GYANK - 0.15, T_GYANK)))]
        return g
    if t < T_DUEL2:
        g["red"] = 0.6
        g["ex"], g["look"] = "angry", (1, 0.3)
        if t < T_GBACK1:
            p = seg(t, T_GBACK0, T_GBACK1)
            x, y = arcp(eio(p), (G_HOPX[-1] + 10, GFLOOR_Y), (x0, y0), 140)
            g["x"], g["y"] = x, y
            g["layer"] = "floor" if p < 0.6 else "seat"
            g["hands"] = [None, g_hand_main(t)]
            return g
        g["sx"], g["sy"] = squash(t, T_GBACK1, 0.25, 0.15)
        if t < T_SLAMN + 0.15:
            g["hands"] = [None, g_hand_main(t)]
            g["rot"] = 14 * seg(t, T_SLAMN - 0.25, T_SLAMN)
        else:
            rx = receipt_state(t)["x"]
            p = seg(t, T_NPUSH0, T_DUEL2)
            g["hands"] = [None, (lerp(x0 + 120, rx - 64, eout(p)), lerp(y0 + 30, RB - 60, eout(p)))]
            g["rot"] = 14 * (1 - p) + 10 * p
        return g
    if t < T_POP2:
        g["face"] = "strain"
        g["red"] = 0.6
        g["x"] = x0 + 14 + 3 * math.sin(t * 60)
        g["rot"] = 12
        g["hands"] = [(TCX - 64, RB - 110), (TCX - 64, RB - 50)]
        return g
    if t < T_EMBER:
        g["ex"], g["look"] = "shock", (0.8, -1 if t < T_FIRE else -0.4)
        g["red"] = 0.6 * (1 - seg(t, T_POP2, T_FIRE))
        if t >= T_FIRE:
            g["face"] = "grin" if t > T_FIRE + 0.25 else None
        return g
    if t < T_OUT + 0.1:
        g["ex"], g["look"] = "shock", (1, 1)
        if t >= T_BLOW0:
            g["face"] = "blow"
            p = eout(seg(t, T_BLOW0 - 0.15, T_BLOW0))
            g["x"] = x0 + 60 * p
            g["y"] = y0 + 30 * p
            g["rot"] = 24 * p
        else:
            g["sx"], g["sy"] = squash(t, T_CLOTH, 0.3, -0.15)
        return g
    if t < T_CHILL0:
        p = 1 - eio(seg(t, T_OUT + 0.1, T_OUT + 0.4))
        g["x"], g["y"], g["rot"] = x0 + 60 * p, y0 + 30 * p, 24 * p
        g["ex"], g["look"] = "smug", (1, 0)
        if t >= T_GRIN:
            g["face"] = "grin"
            fp = eout(seg(t, T_GRIN + 0.1, T_FIVE))
            g["hands"] = [None, (lerp(x0 + 110, TCX - 16, fp), lerp(y0, 1150, fp))]
            g["rot"] = 10 * fp
        return g
    if t < T_ARM2 + 0.4:
        g["face"] = "chill"
        p = eio(seg(t, T_CHILL0, T_CHILL0 + 0.4))
        g["rot"] = lerp(10, -10, p)
        g["hands"] = [(x0 - 70, y0 - 120 * p), (x0 + 70, y0 - 120 * p)]
        return g
    if t < T_FAINTG:
        g["ex"], g["look"] = "shock", (1, -1)
        g["hands"] = [None, None]
        if t >= T_LEAN:
            g["look"] = (1, -0.6)
            g["x"] = x0 + 30 * eout(seg(t, T_LEAN, T_LEAN + 0.3))
        if t >= T_GASP:
            g["face"] = "blast"
            g["sx"], g["sy"] = squash(t, T_GASP, 0.3, -0.18)
        return g
    # faint: tip backwards off the chair to the left
    p = seg(t, T_FAINTG, T_FLOORG)
    a = (x0 + 30, y0)
    b = (x0 - 50, GFLOOR_Y + 4)
    x, y = arcp(ein(p), a, b, 110)
    g["x"], g["y"] = x, y
    g["rot"] = -100 * ein(p)
    g["face"] = "dizzy" if t > T_FLOORG else "blast"
    g["layer"] = "floor" if p > 0.5 else "seat"
    if t > T_FLOORG:
        g["sx"], g["sy"] = squash(t, T_FLOORG, 0.3, 0.2)
        g["stars"] = True
    return g


def n_state(t):
    x0, y0 = NHOME
    n = dict(x=x0, y=y0, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(-1, 0), hands=[None, None],
             stars=False, vis=True, layer="seat")
    if t < T_SHOCK:
        n["face"] = "content"
        n["rot"] = 4 * math.sin(t * 6)
        return n
    if t < 1.25:
        n["face"] = "wow"
        n["sx"], n["sy"] = squash(t, T_SHOCK + 0.04, 0.3, -0.18)
        return n
    if t < T_DUEL1:
        rx = receipt_state(t)["x"]
        n["face"] = "frown"
        n["look"] = (lerp(-1, 1, (rx - RG) / (RN - RG)), 0.7)
        hp = None
        for (a, b, who, xa, xb) in PONG:
            if who == "N" and a - 0.12 <= t < b + 0.05:
                hp = (rx + 62, RB - 60)
        n["hands"] = [hp, None]
        n["rot"] = -6 if hp else 0
        return n
    if t < T_POP1:
        n["face"] = "strain"
        n["x"] = x0 - 12 + 3 * math.sin(t * 63)
        n["rot"] = -12
        n["hands"] = [(TCX + 64, RB - 110), (TCX + 64, RB - 50)]
        return n
    if t < T_NLAUGH0:
        n["face"] = "wow"
        n["look"] = (-1, -1)
        return n
    if t < T_NLAUGH1:
        n["face"] = "laugh"
        n["rot"] = 8 * math.sin(t * 30)
        n["sx"], n["sy"] = 1 + 0.04 * math.sin(t * 30), 1 - 0.04 * math.sin(t * 30)
        n["hands"] = [(x0 - 60, y0 + 60 + 6 * math.sin(t * 30)), (x0 + 60, y0 + 60 + 6 * math.sin(t * 30))]
        return n
    if t < T_SWEPT:
        n["face"] = "innocent" if t < T_YAWN0 else "frown"
        n["look"] = (-1, 0)
        return n
    if t < T_NFROWN + 0.3:
        n["face"] = "wow"
        n["sx"], n["sy"] = squash(t, T_SWEPT, 0.25, 0.15)
        return n
    if t < T_NSLY:
        n["face"] = "frown"
        return n
    if t < T_FLY0 + 0.15:
        n["face"] = "sly"
        hp = n_hand_main(t)
        n["hands"] = [hp, None]
        n["rot"] = -6
        return n
    if t < T_GULP:
        n["face"] = "sly"
        n["look"] = (-1, -0.5)
        back = eio(seg(t, T_FLY0 + 0.15, T_FLY0 + 0.4))
        n["hands"] = [(lerp(x0 - 70, x0 - 90, back), lerp(y0 - 170, y0 + 20, back)), None]
        return n
    if t < T_SPLAND + 0.05:
        n["face"] = "joy" if t < T_SPIT else "wow"
        if t < T_SPIT:
            n["rot"] = 6 * math.sin(t * 30)
        return n
    if t < T_NSEE:
        n["face"] = "frown"
        return n
    if t < T_STICK + 0.2:
        n["face"] = "sly" if t > T_NSEE + 0.15 else "wow"
        n["look"] = (-1, 0)
        if t >= T_NGRAB - 0.1:
            n["hands"] = [n_hand_main(t) if t < T_THROW else (lerp(x0 - 70, x0 - 90, seg(t, T_THROW, T_THROW + 0.3)), lerp(y0 - 150, y0 + 20, seg(t, T_THROW, T_THROW + 0.3))), None]
            n["rot"] = 10 * seg(t, T_NGRAB + 0.3, T_THROW) if t < T_THROW else -14 * (1 - seg(t, T_THROW, T_THROW + 0.3))
        return n
    if t < T_GBACK0:
        n["face"] = "innocent" if t > T_NWAVE0 else "joy"
        n["look"] = (-1, 0)
        if T_NWAVE0 <= t < T_NWAVE1 + 0.2:
            n["hands"] = [(x0 - 80 + 18 * math.sin(t * 22), y0 - 130), None]
        return n
    if t < T_DUEL2:
        n["face"] = "wow" if t < T_SLAMN + 0.15 else "frown"
        n["look"] = (-1, 0.5)
        n["sx"], n["sy"] = squash(t, T_SLAMN, 0.3, -0.2)
        if t >= T_NPUSH0 - 0.1:
            rx = receipt_state(t)["x"]
            n["hands"] = [(rx + 62, RB - 60), None]
            n["rot"] = -10
        return n
    if t < T_POP2:
        n["face"] = "strain"
        n["x"] = x0 - 12 + 3 * math.sin(t * 63)
        n["rot"] = -12
        n["hands"] = [(TCX + 64, RB - 110), (TCX + 64, RB - 50)]
        return n
    if t < T_EMBER:
        n["face"] = "wow" if t < T_FIRE + 0.25 else "joy"
        n["look"] = (-1, -1)
        return n
    if t < T_OUT + 0.1:
        n["face"] = "wow"
        n["look"] = (-1, 1)
        if t >= T_BLOW0:
            n["face"] = "puffed"
            p = eout(seg(t, T_BLOW0 - 0.15, T_BLOW0))
            n["x"] = x0 - 70 * p
            n["y"] = y0 + 30 * p
            n["rot"] = -24 * p
        else:
            n["sx"], n["sy"] = squash(t, T_CLOTH + 0.05, 0.3, -0.18)
        return n
    if t < T_CHILL0:
        p = 1 - eio(seg(t, T_OUT + 0.1, T_OUT + 0.4))
        n["x"], n["y"], n["rot"] = x0 - 70 * p, y0 + 30 * p, -24 * p
        n["face"] = "joy" if t >= T_GRIN else "innocent"
        if t >= T_GRIN:
            fp = eout(seg(t, T_GRIN + 0.1, T_FIVE))
            n["hands"] = [(lerp(x0 - 100, TCX + 16, fp), lerp(y0, 1150, fp)), None]
            n["rot"] = -10 * fp
        return n
    if t < T_ARM2 + 0.4:
        n["face"] = "content"
        p = eio(seg(t, T_CHILL0, T_CHILL0 + 0.4))
        n["rot"] = lerp(-10, 10, p)
        n["hands"] = [(x0 - 62, y0 - 100 * p), (x0 + 62, y0 - 100 * p)]
        return n
    if t < T_FAINTN:
        n["face"] = "wow"
        n["look"] = (-1, -1)
        if t >= T_LEAN:
            n["x"] = x0 - 30 * eout(seg(t, T_LEAN, T_LEAN + 0.3))
            n["look"] = (-1, -0.6)
        if t >= T_GASP:
            n["face"] = "jaw"
            n["sx"], n["sy"] = squash(t, T_GASP + 0.03, 0.3, -0.18)
        return n
    p = seg(t, T_FAINTN, T_FLOORN)
    x, y = arcp(ein(p), (x0 - 30, y0), (x0 + 38, NFLOOR_Y + 4), 110)
    n["x"], n["y"] = x, y
    n["rot"] = 100 * ein(p)
    n["face"] = "dizzy" if t > T_FLOORN else "jaw"
    n["layer"] = "floor" if p > 0.5 else "seat"
    if t > T_FLOORN:
        n["sx"], n["sy"] = squash(t, T_FLOORN, 0.3, 0.2)
        n["stars"] = True
    return n


def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    o = [arms_only(x, y, GR, g["hands"], INK, 12)]
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0.0, t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    if g["stars"]:
        o.append(stars_ring(x, y - 110, t, 80))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    o = [arms_only(x, y, NR, n["hands"], NS, 9)]
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["stars"]:
        o.append(stars_ring(x, y - 100, t, 74))
    return "".join(o)


def draw_receipt(r, t):
    if r is None:
        return ""
    if r["mode"] == "plane":
        return plane(r["x"], r["y"], r["rot"], 1.0)
    flash = seg(t, T_NEWROW, T_NEWROW + 0.2) * (1 - seg(t, T_TOTAL + 1.5, T_TOTAL + 2.0)) if r["kind"] == "b" else 0
    return receipt(r["x"], r["y"], r["h"], r["rot"], r["sx"], r["sy"], r["kind"], r["burn"], t, flash)


# ---------------------------------------------------------------- camera
CK = [(0.0, (548, 1222, 1.34)), (0.9, (548, 1232, 1.30)), (3.3, (548, 1236, 1.30)), (3.6, (500, 1250, 1.40)),
      (4.0, (500, 1250, 1.42)), (4.5, (450, 1200, 1.38)), (5.5, (470, 1215, 1.32)), (7.0, (548, 1230, 1.28)),
      (9.6, (548, 1230, 1.28)), (10.4, (430, 1290, 1.22)), (11.3, (420, 1300, 1.22)), (11.5, (330, 1360, 1.40)),
      (12.15, (330, 1360, 1.40)), (12.5, (430, 1290, 1.22)), (12.9, (548, 1240, 1.28)), (13.4, (548, 1236, 1.30)),
      (14.1, (548, 1230, 1.34)), (14.5, (548, 1170, 1.34)), (14.9, (548, 1210, 1.40)), (15.6, (565, 1280, 1.40)),
      (16.5, (548, 1236, 1.30)), (18.1, (548, 1236, 1.30)), (18.8, (548, 1220, 1.30)), (19.3, (545, 1185, 1.62)),
      (20.2, (545, 1185, 1.66)), (20.55, (548, 1232, 1.28)), (21.0, (548, 1250, 1.26)), (21.6, (545, 1290, 1.22)),
      (DUR, (545, 1285, 1.25))]
SHAKES = [(T_PLACE, 5, 0.2), (T_DUEL1, 6, 0.3), (T_HAT, 6, 0.2), (T_STICK, 12, 0.3), (T_SLAMN, 16, 0.35),
          (T_DUEL2, 6, 0.3), (T_FIRE, 10, 0.4), (T_FIVE, 8, 0.2), (T_TOTAL, 10, 0.3), (T_FLOORG, 16, 0.4), (T_FLOORN, 12, 0.35)]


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
    r = receipt_state(t)
    L = [room(t)]
    L.append(chair_back(GHOME[0], SEAT))
    L.append(chair_back(NHOME[0], SEAT))
    # characters sitting (behind the table) or on the floor
    for who, st in (("G", g), ("N", n)):
        if st["layer"] == "seat":
            L.append(draw_grumpo(ctx, st, t) if who == "G" else draw_nibbo(ctx, st, t))
    L.append(chair_front(GHOME[0], SEAT))
    L.append(chair_front(NHOME[0], SEAT))
    L.append(table_svg(t, "skirt"))
    L.append(table_svg(t, "top"))
    if r is not None and r["mode"] == "burn":
        L.append(draw_receipt(r, t))
    L.append(candle_svg(t))
    if r is not None and r["mode"] in ("table", "door", "head", "air", "plane", "hand", "arm") and r["mode"] not in ("arm",):
        L.append(draw_receipt(r, t))
    for who, st in (("G", g), ("N", n)):
        if st["layer"] == "floor":
            L.append(draw_grumpo(ctx, st, t) if who == "G" else draw_nibbo(ctx, st, t))
    if r is not None and r["mode"] == "door":
        L.append(draw_receipt(r, t))
    # hands on top
    L.append(hands_only(g["hands"], GFILL, 16))
    L.append(hands_only(n["hands"], NB, 13))
    if r is not None and r["mode"] == "hand":
        L.append(draw_receipt(r, t))
        L.append(hands_only([h for h in g["hands"] + n["hands"] if h is not None][:0], GFILL))
    # waiter arm
    if t < T_ARMOUT + 0.05 or (T_ARM2 <= t < T_ARMOUT2 + 0.05):
        hx, hy = arm_pos(t)
        hold = draw_receipt(r, t) if (r is not None and r["mode"] == "arm") else None
        L.append(waiter_arm(hx, hy, hold))

    FX = []
    FX.append(glint(TCX + 50, RB - 150, seg(t, T_UNR1 - 0.1, T_UNR1 + 0.35), 1.0))
    FX.append(symbol(GHOME[0] - 10, GHOME[1] - GR - 60, "!", seg(t, T_SHOCK, T_SHOCK + 0.5), "#e8453a"))
    FX.append(symbol(NHOME[0] + 10, NHOME[1] - NR - 60, "!", seg(t, T_SHOCK + 0.05, T_SHOCK + 0.55), "#e8453a"))
    FX.append(sweat(GHOME[0] + 100, GHOME[1] - 80, seg(t, T_SHOCK + 0.1, T_SHOCK + 0.9)))
    FX.append(sweat(NHOME[0] - 90, NHOME[1] - 70, seg(t, T_SHOCK + 0.15, T_SHOCK + 0.95), 0.8))
    # ping-pong speed lines
    for (a, b, who, xa, xb) in PONG:
        if a <= t < b + 0.06 and r is not None:
            d = 1 if xb > xa else -1
            FX.append(speed_lines(r["x"] - d * 70, RB - 80, 0 if d > 0 else 180, 0.8 * (1 - seg(t, b, b + 0.06))))
    FX.append(impact(TCX, RB - 80, seg(t, T_DUEL1, T_DUEL1 + 0.3), "#ffffff"))
    FX.append(impact(TCX, RB - 80, seg(t, T_POP1, T_POP1 + 0.3)))
    FX.append(impact(GHOME[0], GHOME[1] - GR, seg(t, T_HAT, T_HAT + 0.3), "#ffffff"))
    # yawn arc + whistle notes
    if T_SWEEP <= t < T_SWEPT + 0.05:
        FX.append(speed_lines(receipt_state(t)["x"] - 70, RB - 80, 0, 0.9))
    for k in range(4):
        t0 = T_WHIS0 + 0.1 + k * 0.42
        FX.append(note(GHOME[0] - 30, GHOME[1] + 20, seg(t, t0, t0 + 0.9)))
    FX.append(symbol(NHOME[0] + 10, NHOME[1] - NR - 60, "!", seg(t, T_NSLY - 0.05, T_NSLY + 0.4), "#ffb020"))
    FX.append(puff(*(n_hand_main(T_FOLD)), seg(t, T_FOLD - 0.05, T_FOLD + 0.35), 0.8))
    FX.append(puff(RN, RB - 80, seg(t, T_SPLAND - 0.02, T_SPLAND + 0.35), 0.9))
    if T_FLY0 <= t < T_GULP and r is not None:
        FX.append(speed_lines(r["x"], r["y"], r["rot"], 0.6))
    FX.append(impact(GHOME[0] + 10, GHOME[1] + 66, seg(t, T_GULP, T_GULP + 0.3), "#ffffff"))
    FX.append(impact(GHOME[0] + 40, GHOME[1] + 66, seg(t, T_SPIT, T_SPIT + 0.25)))
    # sneak
    FX.append(symbol(NHOME[0] + 10, NHOME[1] - NR - 60, "!", seg(t, T_NSEE, T_NSEE + 0.5), "#ffb020"))
    if T_THROW <= t < T_STICK and r is not None:
        FX.append(speed_lines(r["x"] + 60, r["y"] - 80, 180, 0.8))
    FX.append(impact(DOOR_STICK[0], DOOR_STICK[1], seg(t, T_STICK, T_STICK + 0.3)))
    FX.append(symbol(G_HOPX[-1], GFLOOR_Y - GR - 60, "!", seg(t, T_STICK + 0.05, T_STICK + 0.55), "#e8453a"))
    FX.append(sweat(G_HOPX[-1] - 90, GFLOOR_Y - 90, seg(t, T_STICK + 0.1, T_STICK + 0.9)))
    FX.append(impact(RN, RB - 60, seg(t, T_SLAMN, T_SLAMN + 0.3)))
    FX.append(dust(RN, RB, seg(t, T_SLAMN, T_SLAMN + 0.4), 0.5))
    FX.append(impact(TCX, RB - 80, seg(t, T_DUEL2, T_DUEL2 + 0.3), "#ffffff"))
    FX.append(impact(TCX, RB - 80, seg(t, T_POP2, T_POP2 + 0.3)))
    # fire: flash + ash
    FX.append(impact(TCX, FLAME_Y - 40, seg(t, T_FIRE, T_FIRE + 0.35), "#ffd27a"))
    if T_FIRE < t < T_BURN1 + 1.0:
        rnd = random.Random(5)
        for j in range(9):
            t0 = T_FIRE + 0.1 + j * 0.08
            q = seg(t, t0, t0 + 1.2)
            if 0 < q < 1:
                ax = TCX + rnd.uniform(-50, 50) + 30 * math.sin(q * 6 + j)
                ay = FLAME_Y - 60 + 140 * q - 40 * math.sin(q * 3)
                FX.append(f'<rect x="{ax:.1f}" y="{ay:.1f}" width="10" height="7" rx="2" fill="#3a3440" opacity="{1-q:.2f}" transform="rotate({q*300+j*40:.0f} {ax:.1f} {ay:.1f})"/>')
    if T_EMBER <= t < T_CLOTH:
        q = seg(t, T_EMBER, T_CLOTH)
        ex_, ey_ = arcp(q, (TCX + 20, FLAME_Y + 10), (HOLE[0], HOLE[1]), 40)
        FX.append(f'<circle cx="{ex_:.1f}" cy="{ey_:.1f}" r="9" fill="#ff8a1a" stroke="#c23a0a" stroke-width="3"/>')
    FX.append(symbol(GHOME[0] - 10, GHOME[1] - GR - 60, "!", seg(t, T_CLOTH, T_CLOTH + 0.5), "#e8453a"))
    FX.append(symbol(NHOME[0] + 10, NHOME[1] - NR - 60, "!", seg(t, T_CLOTH + 0.05, T_CLOTH + 0.55), "#e8453a"))
    FX.append(wind(GHOME[0] + 160, GHOME[1] + 100, 1, seg(t, T_BLOW0, T_OUT)))
    FX.append(wind(NHOME[0] - 150, NHOME[1] + 100, -1, seg(t, T_BLOW0, T_OUT)))
    FX.append(impact(TCX, 1150, seg(t, T_FIVE, T_FIVE + 0.3)))
    FX.append(glint(TCX, RB - 395, seg(t, T_UNR2B - 0.1, T_UNR2B + 0.4), 1.2))
    FX.append(glint(TCX + 92, RB - 62, seg(t, T_TOTAL, T_TOTAL + 0.5), 0.9))
    FX.append(glint(TCX - 92, RB - 40, seg(t, T_TOTAL + 0.1, T_TOTAL + 0.6), 0.7))
    FX.append(dust(GHOME[0] - 50, FLOOR, seg(t, T_FLOORG, T_FLOORG + 0.5), 0.9))
    FX.append(dust(NHOME[0] + 50, FLOOR, seg(t, T_FLOORN, T_FLOORN + 0.5), 0.8))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Dinner for 2, but", "WHO PAYS?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "zoom", 0.8, 1.0); sfx(0.04, "zoom", 0.7, 1.3); sfx(0.0, "creak", 0.5, 1.2)
    sfx(0.1, "burp", 0.35, 1.3)
    sfx(T_PLACE, "tap", 0.9, 1.0); sfx(T_PLACE + 0.02, "ding", 0.7, 1.4)
    sfx(T_UNR0, "printer", 0.8, 1.1)
    sfx(1.0, "creak", 0.4, 1.4)
    sfx(T_SHOCK, "gasp", 0.7, 0.9); sfx(T_SHOCK + 0.05, "gasp", 0.5, 1.5)
    for k, (a, b, who, xa, xb) in enumerate(PONG):
        sfx(a, "paper_slide", 0.9, 0.9 + 0.08 * k)
        sfx(a, "tap", 0.5, 1.0 + 0.1 * k)
    sfx(T_DUEL1, "slap", 1.0, 1.0); sfx(T_DUEL1 + 0.02, "slap", 0.9, 1.4)
    sfx(T_DUEL1 + 0.1, "strain", 0.8, 0.9); sfx(T_DUEL1 + 0.15, "strain", 0.7, 1.45); sfx(T_DUEL1 + 0.3, "crumple", 0.5, 1.2)
    sfx(T_POP1, "pop", 0.9, 1.0); sfx(T_POP1 + 0.02, "whoosh", 0.7, 1.2)
    sfx(T_HAT, "tap", 0.9, 0.8); sfx(T_HAT + 0.02, "boing", 0.5, 1.5)
    sfx(T_NLAUGH0, "laugh", 0.8, 1.35)
    sfx(T_GRAB, "rustle", 0.6, 1.2); sfx(T_PUTD, "tap", 0.5, 1.0)
    sfx(T_YAWN0, "yawn", 0.9, 0.85); sfx(T_YAWN0 + 0.05, "stretch", 0.5, 1.0)
    sfx(T_SWEEP - 0.12, "whoosh", 0.8, 1.0); sfx(T_SWEEP, "paper_slide", 1.0, 0.8); sfx(T_SWEPT, "tap", 0.6, 1.2)
    sfx(T_WHIS0 + 0.1, "innocent_whistle", 0.8, 1.0); sfx(T_WHIS0 + 0.9, "innocent_whistle", 0.7, 1.1)
    sfx(T_NSLY, "sneak", 0.6, 1.2)
    sfx(T_FOLD0 + 0.02, "paper_fold", 0.9, 1.0); sfx(T_FOLD, "poof", 0.5, 1.4)
    sfx(T_FLY0, "whoosh", 0.8, 1.4); sfx(T_FLY0 + 0.35, "zoom", 0.5, 1.6); sfx(T_FLY0 + 0.6, "whoosh", 0.6, 1.2)
    sfx(T_GULP, "gulp", 0.6, 1.3); sfx(T_GULP, "thunk", 0.6, 1.6); sfx(T_GULP + 0.1, "squish", 0.5, 1.2)
    sfx(T_SPIT, "spit", 1.0, 1.0); sfx(T_SPIT + 0.03, "whoosh", 0.6, 1.3)
    sfx(T_SPLAND, "tap", 0.6, 1.1); sfx(T_SPLAND + 0.02, "poof", 0.5, 1.5)
    sfx(T_GLARE, "grumble", 0.6, 1.0)
    sfx(T_SNEAK + 0.05, "hop", 0.6, 0.9); sfx(T_HOPDOWN, "thud", 0.5, 1.2)
    for k, th in enumerate(G_HOPS[1:]):
        sfx(th - 0.15, "tiptoe", 0.7, 1.0 + 0.05 * k)
    sfx(T_NSEE, "ding", 0.6, 1.5); sfx(T_NGRAB, "rustle", 0.6, 1.3)
    sfx(T_THROW - 0.05, "whoosh", 0.9, 1.1); sfx(T_THROW + 0.1, "spin_up", 0.5, 1.6)
    sfx(T_STICK, "thunk", 1.1, 1.0); sfx(T_STICK + 0.02, "twang", 0.6, 1.3)
    sfx(T_STICK + 0.05, "gasp", 0.6, 0.85)
    sfx(T_GTURN, "suspense", 0.4, 1.2); sfx(T_NWAVE0, "innocent_whistle", 0.5, 1.4)
    sfx(T_GYANK, "rip", 0.6, 1.4); sfx(T_GYANK + 0.05, "grumble", 0.7, 0.9)
    sfx(T_GBACK0 + 0.05, "hop", 0.6, 0.8); sfx(T_GBACK1, "thud", 0.6, 1.0)
    sfx(T_SLAMN, "thud", 1.2, 0.8); sfx(T_SLAMN, "slap", 0.9, 0.8); sfx(T_SLAMN + 0.03, "clatter", 0.5, 1.2)
    sfx(T_NPUSH0, "paper_slide", 1.0, 1.1)
    sfx(T_DUEL2, "slap", 1.0, 1.0); sfx(T_DUEL2 + 0.02, "slap", 0.9, 1.4)
    sfx(T_DUEL2 + 0.1, "strain", 0.8, 0.85); sfx(T_DUEL2 + 0.15, "strain", 0.7, 1.4); sfx(T_DUEL2 + 0.35, "crumple", 0.5, 1.1)
    sfx(T_POP2, "pop", 0.9, 0.9); sfx(T_POP2 + 0.02, "rise", 0.5, 1.2)
    sfx(T_APEX2 + 0.05, "fall_whistle", 0.5, 1.4)
    sfx(T_FIRE, "fwoosh", 1.2, 1.0); sfx(T_FIRE + 0.1, "crackle", 0.7, 1.2)
    sfx(T_FIRE + 0.3, "laugh", 0.4, 1.4)
    sfx(T_CLOTH, "fwoosh", 0.8, 1.3); sfx(T_CLOTH + 0.05, "gasp", 0.6, 1.0)
    sfx(T_BLOW0, "blow", 1.0, 0.9); sfx(T_BLOW0 + 0.02, "blow", 0.8, 1.3)
    sfx(T_OUT, "sizzle", 0.6, 1.2); sfx(T_OUT + 0.05, "poof", 0.4, 1.2)
    sfx(T_GRIN, "sneak", 0.4, 1.4)
    sfx(T_FIVE, "clap", 1.0, 1.0); sfx(T_FIVE + 0.03, "shine", 0.5, 1.3)
    sfx(T_CHILL0 + 0.1, "cool", 0.6, 0.9); sfx(T_CHILL0 + 0.3, "creak", 0.4, 1.0)
    sfx(T_ARM2 - 0.05, "creak", 0.6, 1.1); sfx(T_ARM2, "zoom", 0.5, 1.0)
    sfx(T_PLACE2, "tap", 0.9, 0.9); sfx(T_PLACE2 + 0.02, "ding", 0.7, 1.3)
    sfx(T_UNR2A, "printer", 0.9, 1.0); sfx(T_UNR2A + 0.45, "printer", 0.9, 0.95); sfx(T_UNR2A + 0.15, "rise", 0.5, 0.9)
    sfx(T_NEWROW, "alert", 0.5, 1.2)
    sfx(T_TOTAL, "ka_ching", 1.1, 1.0)
    sfx(T_LEAN, "suspense", 0.5, 1.0)
    sfx(T_GASP, "gasp", 0.9, 0.85); sfx(T_GASP + 0.05, "gasp", 0.7, 1.5)
    sfx(T_FAINTG, "fall_whistle", 0.6, 0.9); sfx(T_FAINTN, "fall_whistle", 0.5, 1.3)
    sfx(T_FLOORG, "thud", 1.2, 0.75); sfx(T_FLOORN, "thud", 1.0, 1.1)
    sfx(T_FLOORG + 0.1, "creak", 0.4, 0.9)
    sfx(T_FLOORN + 0.3, "tweet", 0.4, 1.5)
    sfx(T_SNUFF, "blow", 0.3, 1.6)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
