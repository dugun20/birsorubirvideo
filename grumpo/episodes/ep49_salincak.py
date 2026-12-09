"""Grumpo & Nibbo — Episode 49: The Only Swing (park playground, 60 fps).

Sunny park, side view of an A-frame swing set (bar seen end-on at the apex). Of the two swings only ONE works:
the other one's chains snapped — two chain stubs dangle from the bar, its seat leans against the right leg.
Grumpo is on the working swing and will NOT get off. '1 thing, 2 people'.
Structure N (fake help / backfiring 'favour'): Nibbo 'helps' by pushing, hoping Grumpo flies off — every push
just makes Grumpo happier, and the biggest one loops the swing over the bar until the chains wrap up tight.
Ending: Grumpo wins (keeps the swing; Nibbo ends up rocking on the broken seat in the dirt).
  0. Grumpo swings, smug. Nibbo looks at the broken seat, then at Grumpo: '?'. Grumpo: angry 'no' glare.
  1. Nibbo hops into the swing's path to grab the seat as it comes back — the seat (with Grumpo) bowls him
     straight into the park trash can, head first. He pops out with a banana peel on his head.
  2. Idea: he 'helps'. Push 1 → Grumpo grins. Push 2 → Grumpo giggles with joy. Run-up + body slam →
     the swing goes over the top, twice, and the chains wrap round the bar: Grumpo is stuck up high, still seated.
  3. Nibbo jumps — too short. Second jump: he grabs the seat and hangs on… his weight unwinds the chains,
     both spin round and round, and the swing flings Nibbo off — onto the broken seat on the ground.
  4. Grumpo swings on, smug. Nibbo sighs… and rocks back and forth on the broken seat in the dirt.
Hook: "Grumpo won't get off" / "THE ONLY SWING".
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, sky, cloud, hills, ground_strip, tree, tufts
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 20.0
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
GSHADE = "#6a41ba"
NB, NS = "#ffd23c", "#3d2a12"

GROUND = 1560
PX, PY = 540.0, 960.0          # bar (pivot), seen end-on
L0 = 480.0                     # chain length
LW = 250.0                     # wrapped chain length
DB = 102.0                     # seat -> grumpo body center
SEAT_W = 270
NY = GROUND - NR               # nibbo standing center y
BIN_X, BIN_TOP = 1000, 1390    # trash can
BSEAT = (905.0, GROUND - 12)   # broken seat lying flat (ending)

# ---------------------------------------------------------------- times
T_Q = 0.55                     # nibbo '?'
T_NO = 0.95                    # grumpo glare
T_HOP0, T_HOP1 = 1.35, 1.85    # nibbo hops into the path
T_HIT = 2.40
T_BIN = 2.95
T_POP = 3.55
T_OUT = 3.95
T_IDEA = 4.05
T_GO0, T_GO1 = 4.15, 4.5
T_PUSH1 = 4.675
T_PUSH2 = 6.475
T_BACK0, T_BACK1 = 6.75, 7.35
T_RUN = 7.7
T_SLAM = 8.375
T_LOOP1 = 10.4
T_J1, T_J1E = 11.55, 12.05
T_J2, T_GRAB = 12.12, 12.48
T_UN0, T_UN1 = 12.6, 14.9
T_REL = 14.62
T_SIT = 15.0
T_SIGH = 16.3
T_ROCK = 17.0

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




def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = GFILL
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    eyes = (f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
            f'<circle cx="{-34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/>')
    brows_angry = f'<path d="M-76 -36 L -20 -6 M76 -36 L 20 -6" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
    if kind == "proud":
        o.append(cover + f'<path d="M-56 20 q18 -16 36 0 M20 20 q18 -16 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -40 Q -44 -54 -16 -40 M72 -40 Q 44 -54 16 -40" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 64 q30 22 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 + brows_angry +
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "dizzy":
        o.append(cover)
        for cx in (-38, 38):
            o.append(f'<g transform="translate({cx} 16) rotate({t*400:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a7 7 0 1 1 -14 0 a11 11 0 1 1 22 0 a15 15 0 1 1 -30 0" fill="none" stroke="{ink}" stroke-width="5" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-30 74 q10 -10 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "awe":
        o.append(f'<ellipse cx="-38" cy="16" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*8:.1f}" cy="{18+ly*10:.1f}" r="8" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{18+ly*10:.1f}" r="8" fill="{ink}"/>'
                 f'<path d="M-72 -44 Q -40 -64 -10 -46 M10 -46 Q 40 -64 72 -44" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="78" rx="18" ry="24" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif kind == "tremble":
        w = math.sin(t * 60)
        o.append(f'<ellipse cx="-38" cy="16" rx="19" ry="21" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="19" ry="21" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*8:.1f}" cy="{22+ly*6:.1f}" r="11" fill="{ink}"/><circle cx="{36+lx*8:.1f}" cy="{22+ly*6:.1f}" r="11" fill="{ink}"/>'
                 f'<circle cx="{-40+lx*8:.1f}" cy="{17+ly*6:.1f}" r="4" fill="#fff"/><circle cx="{32+lx*8:.1f}" cy="{17+ly*6:.1f}" r="4" fill="#fff"/>'
                 f'<path d="M-36 36 q-14 2 -18 -8 M36 36 q14 2 18 -8" fill="none" stroke="#8fd4ff" stroke-width="7" stroke-linecap="round"/>'
                 f'<path d="M-70 -12 Q -44 -30 -16 -26 M70 -12 Q 44 -30 16 -26" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-32 {80+2*w:.1f} q8 {-8-4*w:.1f} 16 0 t16 0 t16 0 t16 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "cry":
        w = math.sin(t * 22)
        o.append(cover + f'<path d="M-60 6 l22 12 l22 -12 M16 6 l22 12 l22 -12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-72 -14 Q -44 -34 -16 -28 M72 -14 Q 44 -34 16 -28" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-46 {50-3*w:.1f} Q 0 {36-3*w:.1f} 46 {50-3*w:.1f} Q 40 {112+4*w:.1f} 0 {112+4*w:.1f} Q -40 {112+4*w:.1f} -46 {50-3*w:.1f}Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-20 {98+4*w:.1f} q20 -14 40 0 q-6 9 -20 9 q-14 0 -20 -9z" fill="#ff7a8a"/>'
                 f'<path d="M-30 54 h60" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    big_eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7.5" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-5+ly*3:.1f}" rx="7.5" ry="10" fill="{d}"/>'
                f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="3" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="3" fill="#fff"/>'
                f'<circle cx="{-16+lx*4:.1f}" cy="{-1+ly*3:.1f}" r="1.5" fill="#fff"/><circle cx="{12+lx*4:.1f}" cy="{-1+ly*3:.1f}" r="1.5" fill="#fff"/>')
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    squeezed = f'<path d="M-22 -9 l9 5 l-9 5 M22 -9 l-9 5 l9 5" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "tongue":
        o.append(big_eyes + cheeks + f'<path d="M-10 12 q10 6 20 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M4 13 Q 6 26 14 25 Q 19 22 13 12Z" fill="#ff7a8a" stroke="{d}" stroke-width="2.5"/>')
    elif kind == "jaw":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="24" rx="9" ry="17" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "awe":
        o.append(big_eyes + cheeks + f'<ellipse cx="0" cy="17" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "joy":
        o.append(cheeks + closed + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "strain":
        o.append(cheeks + squeezed + det_b + f'<rect x="-11" y="10" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>')
    elif kind == "puff":
        o.append(squeezed + f'<path d="M-24 -20 l12 -3 M24 -20 l-12 -3" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-5 16 h10" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<ellipse cx="-26" cy="10" rx="10" ry="6" fill="#ff7fa0" opacity="0.75"/><ellipse cx="26" cy="10" rx="10" ry="6" fill="#ff7fa0" opacity="0.75"/>')
    elif kind == "blow":
        o.append(squeezed + det_b + cheeks + f'<ellipse cx="-8" cy="15" rx="6" ry="7" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif kind == "tremble":
        w = math.sin(t * 60)
        o.append(big_eyes + cheeks + f'<path d="M-24 -16 l12 -5 M24 -16 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-10 {17+w:.1f} q5 {-4-2*w:.1f} 10 0 t10 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-20 4 q-4 6 -2 10" fill="none" stroke="#8fd4ff" stroke-width="3" stroke-linecap="round"/>')
    elif kind == "cry":
        w = math.sin(t * 24 + 1)
        o.append(cheeks + squeezed + f'<path d="M-24 -18 l12 -6 M24 -18 l-12 -6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-15 {9-w:.1f} Q 0 {5-w:.1f} 15 {9-w:.1f} Q 14 {32+2*w:.1f} 0 {32+2*w:.1f} Q -14 {32+2*w:.1f} -15 {9-w:.1f}Z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 f'<path d="M-7 {27+2*w:.1f} q7 -5 14 0" fill="#ff7a8a"/>')
    o.append('</g>')
    return "".join(o)




def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def dust(x, y, p, s=1.0, col="#efe6da", st="#b8a894"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(20 + 24*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)




def g_glee(x, y, s, rot, sx, sy, t, big=False):
    """closed happy crescent eyes + big open laugh (brows apart, raised)."""
    ink = INK
    base = GFILL
    w = math.sin(t * (30 if big else 18))
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">',
         f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>',
         f'<path d="M-58 24 q20 -26 40 0 M18 24 q20 -26 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>',
         f'<path d="M-74 -34 Q -46 -52 -18 -40 M74 -34 Q 46 -52 18 -40" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>',
         f'<path d="M-44 {52-2*w:.1f} Q 0 {44-2*w:.1f} 44 {52-2*w:.1f} Q 38 {104+(5 if big else 2)*w:.1f} 0 {106+(5 if big else 2)*w:.1f} Q -38 {104+(5 if big else 2)*w:.1f} -44 {52-2*w:.1f}Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>',
         f'<path d="M-18 {94+3*w:.1f} q18 -12 36 0 q-6 8 -18 8 q-12 0 -18 -8z" fill="#ff7a8a"/>',
         '<path d="M-30 56 h60" stroke="#fff" stroke-width="7" stroke-linecap="round"/>',
         '<ellipse cx="-64" cy="46" rx="16" ry="9" fill="#ff7fa0" opacity="0.5"/><ellipse cx="64" cy="46" rx="16" ry="9" fill="#ff7fa0" opacity="0.5"/>',
         '</g>']
    return "".join(o)


# ---------------------------------------------------------------- swing motion
SEGS = [(-0.425, 28, -28, .85), (0.425, -28, 28, .85), (1.275, 28, -28, .85), (2.125, -28, 28, .85),
        (2.975, 28, -28, .85), (3.825, -28, 28, .85), (4.675, 28, -48, .9), (5.575, -48, 48, .9),
        (6.475, 48, -72, .95), (7.425, -72, 72, .95)]
SEGS2 = [(14.9, 50, -34, .88), (15.78, -34, 16, .82), (16.6, 16, -15, .8), (17.4, -15, 15, .8),
         (18.2, 15, -15, .8), (19.0, -15, 15, .8), (19.8, 15, -15, .8)]
LOOP_TOT = 72 + 720


def _segs(t, segs):
    for t0, a, b, d in segs:
        if t < t0 + d:
            p = cl((t - t0) / d)
            return lerp(a, b, (1 - math.cos(math.pi * p)) / 2)
    return segs[-1][2]


def swing(t):
    """returns (theta deg, chain length). theta>0 = to the right."""
    if t < T_SLAM:
        return _segs(t, SEGS), L0
    if t < T_LOOP1:
        p = seg(t, T_SLAM, T_LOOP1)
        th = 72 - LOOP_TOT * (1 - (1 - p) ** 2.2)
        L = lerp(L0, LW, eio(seg(t, 9.25, T_LOOP1)))
        return th, L
    if t < T_UN0:
        k = t - T_LOOP1
        th = -720 + 10 * math.exp(-k * 2.5) * math.sin(k * 8)
        L = LW
        if t >= T_GRAB:
            q = t - T_GRAB
            th += 6 * math.sin(q * 14) * math.exp(-q * 6)
            L = LW + 10 * math.sin(math.pi * cl(q / 0.12))
        return th, L
    if t < T_UN1:
        p = seg(t, T_UN0, T_UN1)
        th = -720 + 770 * eio(p)
        if t < T_REL:
            L = lerp(LW, 290, eio(seg(t, T_UN0, 14.0)))
        else:
            L = lerp(290, L0, eio(seg(t, T_REL, 15.7)))
        return th, L
    L = lerp(290, L0, eio(seg(t, T_REL, 15.7)))
    return _segs(t, SEGS2), L


def dirv(th):
    a = math.radians(th)
    return math.sin(a), math.cos(a)


def seat_pos(t):
    th, L = swing(t)
    dx, dy = dirv(th)
    return PX + L * dx, PY + L * dy


def body_pos(t):
    th, L = swing(t)
    dx, dy = dirv(th)
    return PX + (L - DB) * dx, PY + (L - DB) * dy


# ---------------------------------------------------------------- world
def park():
    o = [sky(-500, 1600)]
    o.append(f'<circle cx="890" cy="640" r="160" fill="url(#sunglow)"/><circle cx="890" cy="640" r="56" fill="#fff6c8"/>')
    o.append(cloud(170, 700, 0.9) + cloud(760, 860, 0.65) + cloud(-160, 900, 0.7) + cloud(1220, 760, 0.8))
    o.append(hills(-500, 1600, GROUND))
    o.append(tree(-60, GROUND - 100, 3.0))
    o.append(tree(1210, GROUND - 90, 2.8))
    o.append(ground_strip(-500, 1600, GROUND))
    # sand pit under the swing (cut-away)
    o.append(f'<rect x="232" y="{GROUND-24}" width="616" height="104" fill="#f1d58e" stroke="{OL}" stroke-width="6"/>')
    rnd = random.Random(4)
    for k in range(40):
        x = 250 + rnd.uniform(0, 580)
        y = GROUND - 8 + rnd.uniform(0, 80)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(2,4):.1f}" fill="#c9a45a" opacity="0.7"/>')
    o.append(f'<path d="M236 {GROUND-20} H844" stroke="#fff3c4" stroke-width="7" opacity="0.8"/>')
    for x in (218, 848):
        o.append(f'<rect x="{x}" y="{GROUND-40}" width="26" height="126" rx="5" fill="#c98a52" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M{x+7} {GROUND-30} v100" stroke="#e8b07a" stroke-width="4"/>')
    o.append(tufts([60, 150, 900, 1100, 1180], GROUND))
    # flowers
    for x, c in ((110, "#ff6f8f"), (960, "#ffd23c"), (1130, "#ff6f8f"), (40, "#8fd0ff")):
        o.append(f'<path d="M{x} {GROUND-26} v-26" stroke="#3a8a3a" stroke-width="5"/>'
                 f'<circle cx="{x}" cy="{GROUND-56}" r="11" fill="{c}" stroke="{OL}" stroke-width="4"/><circle cx="{x}" cy="{GROUND-56}" r="4" fill="#fff6a8"/>')
    return "".join(o)


def frame_legs(back=True):
    if back:
        col, dx, dy = "#2a5ea3", 22, -10
    else:
        col, dx, dy = "#3a86e0", 0, 0
    o = []
    for fx in (175, 905):
        x0, y0, x1, y1 = PX + dx, PY + dy, fx + dx * 1.3, GROUND + 4
        o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{OL}" stroke-width="34" stroke-linecap="round"/>'
                 f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{col}" stroke-width="22" stroke-linecap="round"/>')
        if not back:
            o.append(f'<line x1="{x0 + (8 if fx < PX else -2)}" y1="{y0+20}" x2="{x1 + (8 if fx < PX else -2)}" y2="{y1-20}" stroke="#8cc4ff" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')
        # foot
        o.append(f'<rect x="{x1-34}" y="{GROUND-14}" width="68" height="22" rx="6" fill="#9aa4b2" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def bar_cap(t, wraps=0.0):
    o = [f'<circle cx="{PX}" cy="{PY}" r="34" fill="#c9d1dc" stroke="{OL}" stroke-width="7"/>'
         f'<circle cx="{PX}" cy="{PY}" r="18" fill="#9aa4b2" stroke="{OL}" stroke-width="4"/>'
         f'<circle cx="{PX-8}" cy="{PY-10}" r="6" fill="#fff" opacity="0.7"/>']
    if wraps > 0.01:
        rr = 40
        for k in range(int(math.ceil(wraps * 3))):
            a = cl(wraps * 3 - k)
            r = rr + k * 9
            o.append(f'<circle cx="{PX}" cy="{PY}" r="{r}" fill="none" stroke="{OL}" stroke-width="11" opacity="{a:.2f}"/>'
                     f'<circle cx="{PX}" cy="{PY}" r="{r}" fill="none" stroke="#b8c0cc" stroke-width="6" stroke-dasharray="11 6" opacity="{a:.2f}"/>')
    return "".join(o)


def chain(x0, y0, x1, y1, w=12, op=1.0):
    return (f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{OL}" stroke-width="{w}" stroke-linecap="round" opacity="{op:.2f}"/>'
            f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#c3cbd6" stroke-width="{w-5}" stroke-dasharray="11 6" opacity="{op:.2f}"/>')


def stub_chains(t):
    sw = 5 * math.sin(t * 2.1)
    o = []
    for side in (-1, 1):
        a = math.radians(sw + side * 9)
        L = 150 + side * 12
        x1, y1 = PX + 6 + L * math.sin(a), PY + L * math.cos(a)
        o.append(chain(PX + 6, PY, x1, y1, 9, 0.95))
        o.append(f'<path d="M{x1-7:.1f} {y1:.1f} l5 12 l4 -7 l5 10" fill="none" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    return "".join(o)


def seat_svg(x, y, rot, w=SEAT_W, col="#e8453a"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<rect x="{-w/2}" y="-16" width="{w}" height="32" rx="12" fill="{col}" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="{-w/2+14}" y="-9" width="{w-28}" height="7" rx="3" fill="#ff9a7a" opacity="0.8"/>'
            f'<circle cx="{-w/2+16}" cy="6" r="5" fill="#7a1a10"/><circle cx="{w/2-16}" cy="6" r="5" fill="#7a1a10"/></g>')


def swing_back(t):
    """chains (behind grumpo)."""
    th, L = swing(t)
    dx, dy = dirv(th)
    sx, sy = PX + L * dx, PY + L * dy
    px, py = math.cos(math.radians(th)), -math.sin(math.radians(th))
    hw = SEAT_W / 2 - 18
    return chain(PX, PY, sx - hw * px, sy - hw * py) + chain(PX, PY, sx + hw * px, sy + hw * py)


def swing_seat(t):
    th, L = swing(t)
    sx, sy = seat_pos(t)
    return seat_svg(sx, sy, -th)


def broken_seat(t):
    """the snapped swing seat lies flat on the ground (nibbo stands on it at first, sits on it at the end)."""
    k = t - T_SIT
    rk = 0.0
    if t >= T_ROCK:
        rk = nib_rock(t) * 0.35 * cl((t - T_ROCK) / 0.6)
    sq = 1 - 0.25 * math.sin(math.pi * cl(k / 0.2)) if 0 <= k < 0.2 else 1
    sq2 = 1 - 0.2 * math.sin(math.pi * cl((t - T_HOP0 + 0.25) / 0.3)) if T_HOP0 - 0.25 <= t < T_HOP0 + 0.05 else 1
    return (f'<g transform="translate({BSEAT[0]:.1f} {BSEAT[1]:.1f}) scale(1 {sq*sq2:.2f}) rotate({rk:.1f})">' + seat_svg(0, 0, 0, 250, "#d8603a") +
            f'<path d="M-118 -4 q-30 -30 -14 -70 l-8 -6 M118 -4 q34 -16 30 -56 l8 -8" fill="none" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-118 -4 q-30 -30 -14 -70 M118 -4 q34 -16 30 -56" fill="none" stroke="#c3cbd6" stroke-width="5" stroke-dasharray="10 6"/></g>')


def trash_back():
    return (f'<ellipse cx="{BIN_X}" cy="{BIN_TOP}" rx="72" ry="18" fill="#2a4a2a" stroke="{OL}" stroke-width="6"/>')


def trash_front(t):
    wb = wob(t, T_BIN, 0.6, 5, 40) + wob(t, T_POP, 0.4, 4, 40)
    if T_BIN <= t < T_POP:
        wb += 2.5 * math.sin(t * 50)
    return (f'<g transform="rotate({wb:.1f} {BIN_X} {GROUND})">'
            f'<path d="M{BIN_X-72} {BIN_TOP} L{BIN_X-62} {GROUND} H{BIN_X+62} L{BIN_X+72} {BIN_TOP}Z" fill="#3f8a4a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M{BIN_X-40} {BIN_TOP+30} V{GROUND-20} M{BIN_X} {BIN_TOP+30} V{GROUND-20} M{BIN_X+40} {BIN_TOP+30} V{GROUND-20}" stroke="#2f6e38" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{BIN_X-72} {BIN_TOP} a72 18 0 0 0 144 0" fill="#56a862" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="{BIN_X}" cy="{BIN_TOP+95}" r="22" fill="#fff" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M{BIN_X-9} {BIN_TOP+86} l18 0 l-3 20 h-12z M{BIN_X-12} {BIN_TOP+84} h24" fill="none" stroke="#3f8a4a" stroke-width="4" stroke-linejoin="round"/></g>')


def peel(x, y, rot, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<path d="M-6 -6 Q -40 -2 -50 34 Q -30 18 -14 10 Z" fill="#ffe35a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M6 -6 Q 40 -2 50 34 Q 30 18 14 10 Z" fill="#ffe35a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-2 0 Q 0 30 -8 46 Q 8 34 10 4 Z" fill="#f5cf3a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-14 -10 Q 0 -22 14 -10 Q 0 -2 -14 -10Z" fill="#fff0a0" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-5" y="-30" width="10" height="16" rx="3" fill="#7a5a2a" stroke="{OL}" stroke-width="4"/></g>')


# ---------------------------------------------------------------- nibbo rocking
def nib_rock(t):
    th, _ = swing(t)
    return 0.9 * th


# ---------------------------------------------------------------- characters
def g_state(t):
    th, L = swing(t)
    x, y = body_pos(t)
    g = dict(x=x, y=y, rot=-th, sx=1.0, sy=1.0, ex="smug", face=None, look=(1, 0.3))
    if t < T_NO:
        g["ex"], g["look"] = "smug", (0.6, 0.2)
    elif t < T_HOP0:
        g["ex"], g["look"] = "angry", (1, 0.4)
    elif t < T_HIT - 0.15:
        g["ex"], g["look"] = "suspicious", (1, 0.5)
    elif t < 3.0:
        g["ex"], g["look"] = "smug", (1, 0.3)
    elif t < T_PUSH1:
        g["face"] = "proud"
    elif t < T_PUSH1 + 0.2:
        g["ex"], g["look"] = "shock", (0, -0.5)
    elif t < T_PUSH2:
        g["face"] = "glee"
    elif t < T_SLAM:
        g["face"] = "glee2"
        g["sx"] = 1 + 0.03 * math.sin(t * 40)
        g["sy"] = 1 - 0.03 * math.sin(t * 40)
    elif t < 9.3:
        g["ex"], g["look"] = "shock", (0, -1)
    elif t < T_LOOP1:
        g["face"] = "awe"
    elif t < 11.0:
        g["face"] = "dizzy"
    elif t < T_GRAB:
        g["ex"], g["look"] = "smug", (0.2, 1)
        if T_J1 + 0.2 < t < T_J1E + 0.1:
            g["face"] = "glee"
    elif t < 13.0:
        g["ex"], g["look"] = "shock", (0, 1)
    elif t < 15.6:
        g["face"] = "dizzy"
    elif t < 17.6:
        g["ex"], g["look"] = "smug", (1, 0.6)
    elif t < 18.3:
        g["ex"], g["look"] = "suspicious", (1, 0.6)
    else:
        g["face"] = "proud"
    return g


def n_state(t):
    n = dict(x=930.0, y=NY - 28, r=NR, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(-1, 0), hands=[None, None],
             vis=True, inbin=False, peel=None)
    n["sy"] = 1 + 0.015 * math.sin(t * 3.3 + 1)
    if t < T_HOP0:
        if t < T_Q:
            n["face"], n["look"] = "frown", (0.7, 0.8)
        elif t < T_NO:
            n["face"], n["look"] = "awe", (-1, -0.3)
        else:
            n["face"], n["look"] = "sly", (-1, -0.2)
        if t > 1.12:
            p = seg(t, 1.12, T_HOP0)
            n["sy"], n["sx"] = 1 - 0.18 * math.sin(math.pi * p * 0.9), 1 + 0.1 * math.sin(math.pi * p * 0.9)
            n["y"] = NY - 28 + 16 * math.sin(math.pi * p * 0.9)
        return n
    if t < T_HOP1:
        p = seg(t, T_HOP0, T_HOP1)
        n["x"], n["y"] = arc(eio(p), (930, NY - 28), (650, NY), 210)
        n["face"], n["look"] = "tongue", (-1, 0)
        n["sx"], n["sy"] = lerp(0.9, 1, p), lerp(1.12, 1, p)
        return n
    if t < T_HIT:
        n["x"] = 650
        n["sx"], n["sy"] = squash(t, T_HOP1, 0.25, 0.18)
        if t < 2.2:
            n["face"] = "joy"
            n["y"] = NY - 18 * abs(math.sin((t - T_HOP1) * 12)) if t > T_HOP1 + 0.25 else NY
        else:
            n["face"], n["look"] = "jaw", (-1, -0.4)
        return n
    if t < T_BIN:
        p = seg(t, T_HIT, T_BIN)
        n["x"], n["y"] = arc(p, (650, NY), (BIN_X, BIN_TOP - 10), 330)
        n["rot"] = 180 * eio(p) + 360 * p
        n["ex"] = "wow"
        if p < 0.15:
            n["sx"], n["sy"] = 0.75, 1.2
        else:
            q = seg(p, 0.15, 1)
            n["sx"], n["sy"] = lerp(0.75, 0.62, q), lerp(1.2, 1.05, q)
        return n
    if t < T_POP:
        n["inbin"] = True
        n["x"] = BIN_X + 3 * math.sin(t * 50)
        n["y"] = BIN_TOP + 34 + 6 * math.sin(t * 23)
        n["rot"] = 180 + 6 * math.sin(t * 31)
        n["sx"], n["sy"] = 0.6, 1.05
        return n
    if t < T_OUT:
        p = seg(t, T_POP, T_OUT)
        n["x"], n["y"] = arc(eout(p), (BIN_X, BIN_TOP - 30), (880, NY), 230)
        n["rot"] = lerp(180, 360, eio(p))
        n["sx"], n["sy"] = lerp(0.7, 1, p), lerp(1.15, 1, p)
        n["ex"] = "dizzy"
        n["peel"] = 0
        return n
    n["peel"] = 0 if t < T_SLAM else None
    if t < T_GO0:
        n["x"] = 880
        n["sx"], n["sy"] = squash(t, T_OUT, 0.25, 0.2)
        n["face"], n["look"] = ("frown", (-0.4, -0.6)) if t < T_IDEA else ("sly", (-1, -0.4))
        return n
    if t < T_PUSH2 + 0.25:
        th, _ = swing(t)
        gx, gy = body_pos(t)
        if t < 5.6:
            n["x"] = lerp(880, 860, eio(seg(t, T_GO0, T_GO1)))
            n["face"], n["look"] = "sly", (-1, -0.5)
            if t > 4.4:
                p = eio(seg(t, 4.4, T_PUSH1))
                q = 1 - eout(seg(t, T_PUSH1 + 0.08, T_PUSH1 + 0.45))
                h = p * q
                n["hands"] = [(lerp(800, 822, h), lerp(1400, 1292, h)), (lerp(830, 838, h), lerp(1420, 1340, h))]
                n["rot"] = -8 * h
                n["x"] = 860 - 16 * h
                if h > 0.5:
                    n["face"] = "strain"
            if t > T_PUSH1 + 0.45:
                n["face"], n["look"] = "awe", (-1, -0.6)
            if t > 5.3:
                n["face"], n["look"] = "frown", (-1, -0.4)
            return n
        n["x"], n["y"] = arc(eio(seg(t, 5.6, 6.0)), (860, NY), (960, NY), 90)
        n["face"], n["look"] = "frown", (-1, -0.5)
        if t > 6.0:
            n["sx"], n["sy"] = squash(t, 6.0, 0.22, 0.14)
            n["face"] = "sly"
        if t > 6.2:
            p = eio(seg(t, 6.2, T_PUSH2))
            q = 1 - eout(seg(t, T_PUSH2 + 0.06, T_PUSH2 + 0.25))
            h = p * q
            n["hands"] = [(lerp(900, 922, h), lerp(1400, 1228, h)), (lerp(930, 944, h), lerp(1420, 1262, h))]
            n["rot"] = -6 * h
            n["y"] = NY - 30 * h
            if h > 0.5:
                n["face"] = "strain"
        return n
    if t < T_SLAM:
        if t < T_BACK0:
            n["x"] = 960
            n["face"], n["look"] = "jaw", (-1, -0.5)
            return n
        if t < T_BACK1:
            p = seg(t, T_BACK0, T_BACK1)
            n["x"] = lerp(960, 1010, eio(p))
            n["y"] = NY - 22 * abs(math.sin(p * math.pi * 3))
            n["face"], n["look"] = "frown", (-1, -0.2)
            return n
        if t < T_RUN:
            p = seg(t, T_BACK1, T_RUN)
            n["x"] = 1010 + 3 * math.sin(t * 60)
            n["sy"], n["sx"] = 1 - 0.16 * p, 1 + 0.1 * p
            n["y"] = NY + 14 * p
            n["face"], n["look"] = "strain", (-1, -0.4)
            return n
        p = seg(t, T_RUN, T_SLAM)
        n["x"], n["y"] = arc(p, (1010, NY + 14), (1030, 1110), 150)
        n["sx"], n["sy"] = 1.12, 0.9
        n["rot"] = -20 * p
        n["face"], n["look"] = "strain", (-1, -0.5)
        return n
    if t < 8.85:
        p = seg(t, T_SLAM, 8.85)
        n["x"], n["y"] = arc(p, (1040, 1120), (960, NY), -60)
        n["y"] = lerp(1120, NY, ein(p))
        n["rot"] = -20 + 380 * eout(p)
        n["face"] = "jaw"
        n["sx"], n["sy"] = squash(t, T_SLAM, 0.2, -0.15)
        return n
    if t < 11.0:
        n["x"] = 960
        n["sx"], n["sy"] = squash(t, 8.85, 0.3, 0.25)
        gx, gy = body_pos(t)
        n["face"] = "awe"
        n["look"] = (cl((gx - 960) / 300, -1, 1), cl((gy - NY) / 300, -1, 1))
        if t > T_LOOP1:
            n["face"], n["look"] = "frown", (-0.7, -1)
        return n
    if t < T_J1:
        p = seg(t, 11.0, T_J1 - 0.05)
        n["x"], n["y"] = arc(eio(p), (960, NY), (560, NY), 110)
        n["face"], n["look"] = "frown", (-0.5, -1)
        return n
    if t < T_J2:
        p = seg(t, T_J1, T_J1E)
        n["x"] = 560
        n["y"] = NY - 70 * math.sin(math.pi * p)
        n["face"], n["look"] = "strain", (0, -1)
        n["hands"] = [(505, n["y"] - 70 - 40 * math.sin(math.pi * p)), (615, n["y"] - 70 - 40 * math.sin(math.pi * p))] if 0.05 < p < 0.95 else [None, None]
        if p >= 1:
            n["sx"], n["sy"] = squash(t, T_J1E, 0.07, 0.25)
            n["face"] = "frown"
        return n
    if t < T_GRAB:
        p = seg(t, T_J2, T_GRAB)
        n["x"] = 560 - 20 * p
        n["y"] = lerp(NY + 10, seat_pos(T_GRAB)[1] + NR + 30, eout(p))
        n["sx"], n["sy"] = 0.88, 1.15
        n["face"], n["look"] = "strain", (0, -1)
        n["hands"] = [(n["x"] - 60, n["y"] - 140), (n["x"] + 60, n["y"] - 140)]
        return n
    if t < T_REL:
        th, L = swing(t)
        dx, dy = dirv(th)
        sx, sy = seat_pos(t)
        n["x"], n["y"] = sx + (NR + 30) * dx, sy + (NR + 30) * dy
        n["rot"] = -th
        px, py = math.cos(math.radians(th)), -math.sin(math.radians(th))
        n["hands"] = [(sx - 62 * px + 8 * dx, sy - 62 * py + 8 * dy), (sx + 62 * px + 8 * dx, sy + 62 * py + 8 * dy)]
        n["sy"] = 1.1
        n["sx"] = 0.92
        if t < 13.1:
            n["face"], n["look"] = "awe", (0, -1)
        else:
            n["ex"] = "dizzy"
        return n
    if t < T_SIT:
        th, L = swing(T_REL)
        dx, dy = dirv(th)
        sx, sy = seat_pos(T_REL)
        x0, y0 = sx + (NR + 30) * dx, sy + (NR + 30) * dy
        p = seg(t, T_REL, T_SIT)
        n["x"], n["y"] = arc(p, (x0, y0), (BSEAT[0], BSEAT[1] - 16 - NR), 170)
        n["rot"] = lerp(-th % 360, 360, eio(p))
        n["ex"] = "dizzy"
        return n
    n["x"], n["y"] = BSEAT[0], BSEAT[1] - 16 - NR
    n["sx"], n["sy"] = squash(t, T_SIT, 0.3, 0.25)
    if t < 15.9:
        n["ex"] = "dizzy"
        n["rot"] = 6 * math.sin(t * 9) * (1 - seg(t, T_SIT, 15.9))
    elif t < T_SIGH:
        n["face"], n["look"] = "frown", (-1, -0.6)
    elif t < T_ROCK:
        p = seg(t, T_SIGH, T_SIGH + 0.5)
        n["sy"] = 1 - 0.08 * math.sin(math.pi * p)
        n["sx"] = 1 + 0.05 * math.sin(math.pi * p)
        n["face"], n["look"] = "frown", (0, 1)
        if t > 16.75:
            n["face"], n["look"] = "sly", (-0.4, 0.6)
    else:
        n["rot"] = nib_rock(t) * cl((t - T_ROCK) / 0.6)
        n["face"] = "joy" if t > 17.4 else "sly"
    return n


def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    ex = g["ex"] if g["face"] is None else "none"
    o = [grumpo(ctx, x, y, GS, ex, 0.0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)]
    if g["face"] in ("glee", "glee2"):
        o.append(g_glee(x, y, GS, rot, g["sx"], g["sy"], t, g["face"] == "glee2"))
    elif g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    # hands gripping the chains
    a = math.radians(rot)
    for lx in (-112, 112):
        ly = -8
        hx = x + (lx * math.cos(a) - ly * math.sin(a)) * GS
        hy = y + (lx * math.sin(a) + ly * math.cos(a)) * GS
        o.append(hand(hx, hy, GFILL, 17))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    x, y, rot, r = n["x"], n["y"], n["rot"], n["r"]
    o = []
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, r, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, r, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["peel"] is not None:
        a = math.radians(rot)
        px, py = x + (r * 0.92) * math.sin(a), y - (r * 0.92) * math.cos(a) * n["sy"]
        o.append(peel(px, py, rot, 1.15))
    return "".join(o)


def flying_peel(t):
    if t < T_SLAM or t > 9.6:
        return ""
    p = seg(t, T_SLAM, 9.6)
    x, y = arc(p, (1040, 1010), (1180, GROUND - 30), 260)
    return peel(x, y, 720 * p, 1.15)


# ---------------------------------------------------------------- FX
def swoosh_arc(t, th, L, op):
    """motion trail behind grumpo along the arc."""
    if op <= 0:
        return ""
    th2, _ = swing(t - 0.08)
    th3, _ = swing(t - 0.16)
    R = L - DB
    pts = []
    for a in (th3, th2, th):
        dx, dy = dirv(a)
        pts.append((PX + (R + 90) * dx, PY + (R + 90) * dy))
    o = []
    for k, rr in enumerate((R + 130, R + 60, R - 10)):
        ds = []
        for a in (th3, (th3 + th2) / 2, th2, (th2 + th) / 2, th):
            dx, dy = dirv(a)
            ds.append(f"{PX + rr*dx:.1f} {PY + rr*dy:.1f}")
        o.append(f'<path d="M{" L".join(ds)}" fill="none" stroke="#ffffff" stroke-width="{9-k*2}" stroke-linecap="round" opacity="{op*0.85:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (640, 1049, 1.35)), (1.3, (630, 1049, 1.35)), (2.2, (640, 1060, 1.36)), (2.6, (720, 1080, 1.30)),
      (3.1, (740, 1095, 1.30)), (3.9, (700, 1075, 1.32)), (4.5, (660, 1060, 1.30)), (5.0, (610, 1040, 1.16)),
      (6.5, (610, 1030, 1.14)), (7.2, (600, 1020, 1.01)), (8.1, (595, 1005, 1.0)), (8.5, (575, 1010, 0.98)),
      (10.2, (560, 1010, 1.0)), (10.9, (580, 1120, 1.28)), (12.4, (570, 1130, 1.28)), (12.9, (560, 1030, 0.95)),
      (14.4, (570, 1030, 0.95)), (15.3, (670, 1050, 1.30)), (17.0, (690, 1055, 1.33)), (20.0, (700, 1070, 1.40))]
SHAKES = [(T_HIT, 14, 0.3), (T_BIN, 16, 0.35), (T_PUSH1, 4, 0.15), (T_PUSH2, 6, 0.2), (T_SLAM, 22, 0.4),
          (T_LOOP1, 14, 0.35), (T_GRAB, 6, 0.2), (T_SIT, 14, 0.3)]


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


EXTRA_DEFS = ('<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.65" stop-color="#1a1028" stop-opacity="0"/>'
              '<stop offset="1" stop-color="#1a1028" stop-opacity="0.26"/></radialGradient>')


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    th, L = swing(t)
    L_ = [park()]
    L_.append(frame_legs(True))
    L_.append(trash_back())
    # shadows
    gx, gy = g["x"], g["y"]
    hgt = GROUND - (gy + GR)
    L_.append(shadow(gx, GROUND - 10, 120, cl(1 - hgt / 700, 0.25, 1)))
    if not n["inbin"]:
        L_.append(shadow(n["x"], GROUND - 10, 100, cl(1 - (GROUND - n["y"] - NR) / 600, 0.25, 1)))
    L_.append(stub_chains(t))
    L_.append(frame_legs(False))
    wr = 0.0
    if t >= 9.25:
        _, Lc = swing(t)
        wr = cl((L0 - Lc) / (L0 - LW))
    L_.append(swing_back(t))
    L_.append(bar_cap(t, wr))
    # motion trail
    spd = abs(swing(t)[0] - swing(t - 1 / 60)[0]) * 60
    L_.append(swoosh_arc(t, th, L, cl((spd - 90) / 200) * 0.8))
    if n["inbin"]:
        L_.append(draw_nibbo(ctx, n, t))
        L_.append(trash_front(t))
        L_.append(broken_seat(t))
        L_.append(draw_grumpo(ctx, g, t))
        L_.append(swing_seat(t))
    else:
        L_.append(trash_front(t))
        L_.append(broken_seat(t))
        L_.append(draw_grumpo(ctx, g, t))
        L_.append(swing_seat(t))
        L_.append(arms_only(n["x"], n["y"], n["r"] * max(n["sx"], n["sy"]), n["hands"], NS, 9))
        L_.append(draw_nibbo(ctx, n, t))
        L_.append(hands_only(n["hands"], NB, 14))
    L_.append(flying_peel(t))

    FX = []
    FX.append(symbol(930 - 20, NY - NR - 40, "?", seg(t, T_Q, T_Q + 0.55), "#3a7ad8"))
    FX.append(symbol(gx + 20, gy - GR - 30, "!", seg(t, T_NO, T_NO + 0.4)))
    # hit
    FX.append(impact(600, 1390, seg(t, T_HIT, T_HIT + 0.3)))
    FX.append(speed_lines(n["x"] - 60, n["y"] + 20, -25, 0.9 if T_HIT < t < T_BIN - 0.1 else 0))
    FX.append(dust(BIN_X, BIN_TOP, seg(t, T_BIN, T_BIN + 0.5), 0.8, "#cfe8c4", "#6a9a5a"))
    FX.append(impact(BIN_X, BIN_TOP - 10, seg(t, T_BIN, T_BIN + 0.25)))
    if T_BIN < t < T_POP:
        for k in range(3):
            q = ((t - T_BIN) * 2 + k / 3) % 1
            FX.append(f'<g opacity="{1-q:.2f}"><circle cx="{BIN_X - 40 + k*40 + 10*math.sin(q*8):.1f}" cy="{BIN_TOP - 30 - 90*q:.1f}" r="{6+6*q:.1f}" fill="#b8e070" stroke="{OL}" stroke-width="3"/></g>')
    FX.append(impact(BIN_X, BIN_TOP - 30, seg(t, T_POP, T_POP + 0.25), "#ffe35a"))
    FX.append(symbol(880 + 10, NY - NR - 70, "!", seg(t, T_IDEA, T_IDEA + 0.5), "#ffb020"))
    # pushes
    FX.append(impact(826, 1300, seg(t, T_PUSH1, T_PUSH1 + 0.25)))
    FX.append(impact(928, 1240, seg(t, T_PUSH2, T_PUSH2 + 0.25)))
    for tt, sc in ((T_PUSH1 + 0.15, 0.7), (T_PUSH2 + 0.15, 1.0)):
        p = seg(t, tt, tt + 0.9)
        if 0 < p < 1:
            for k in range(3):
                FX.append(f'<g opacity="{(1-p):.2f}"><path transform="translate({gx - 140 + k*120:.1f} {gy - GR - 50 - 60*p - (k%2)*30:.1f}) scale({sc*(0.7+0.3*p):.2f})" d="M0 0 q-24 -26 0 -40 q24 14 0 40z" fill="#ff7fa0" stroke="{OL}" stroke-width="4"/></g>')
    FX.append(impact(1000, 1080, seg(t, T_SLAM, T_SLAM + 0.3)))
    FX.append(speed_lines(n["x"] + 60, n["y"], 200, 0.9 if T_RUN + 0.1 < t < T_SLAM else 0))
    if T_LOOP1 - 0.05 <= t < T_LOOP1 + 0.5:
        for k in range(6):
            a = math.radians(k * 60 + 15)
            r = 60 + 120 * eout(seg(t, T_LOOP1 - 0.05, T_LOOP1 + 0.5))
            FX.append(star_twinkle(PX + r * math.cos(a), PY + r * math.sin(a), seg(t, T_LOOP1 - 0.05, T_LOOP1 + 0.5)))
    if g["face"] == "dizzy":
        for k in range(3):
            a = t * 6 + k * 2.1
            FX.append(star_twinkle(gx + 80 * math.cos(a), gy - GR - 10 + 16 * math.sin(a), 0.5))
    FX.append(symbol(560 + 60, 1190, "?", seg(t, T_J1E, T_J1E + 0.4), "#3a7ad8") if False else "")
    FX.append(impact(BSEAT[0], BSEAT[1] - 20, seg(t, T_SIT, T_SIT + 0.3)))
    FX.append(dust(BSEAT[0], BSEAT[1], seg(t, T_SIT, T_SIT + 0.6), 0.9))
    if T_SIGH < t < T_SIGH + 0.8:
        p = seg(t, T_SIGH, T_SIGH + 0.8)
        FX.append(f'<path d="M{BSEAT[0]-60:.0f} {NY+10-40*p:.0f} q-30 -10 -40 -30 q20 0 30 10" fill="none" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    FX.append(star_twinkle(gx + 60, gy - 60, seg(t, 19.0, 19.6)))
    L_ += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L_)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Grumpo won't get off", "THE ONLY SWING"))


# ---------------------------------------------------------------- sound
def build_sfx():
    # birds / park ambience
    sfx(0.0, "tweet", 0.35, 1.0); sfx(3.2, "tweet", 0.25, 1.2); sfx(16.2, "tweet", 0.3, 1.1); sfx(19.0, "tweet", 0.25, 0.95)
    # chain creaks at each apex of the plain swings
    apex = [0.425, 1.275, 2.125, 2.975, 3.825]
    for k, ta in enumerate(apex):
        sfx(ta - 0.05, "creak", 0.35, 1.25 if k % 2 else 1.1)
    for ta in (0.0, 0.85, 1.7, 2.55, 3.4, 4.25):
        sfx(ta, "whoosh", 0.2, 1.6)
    sfx(T_Q, "blip", 0.5, 1.4)
    sfx(T_NO, "grumble", 0.7, 1.0); sfx(T_NO + 0.02, "error_beep", 0.35, 0.9)
    sfx(1.15, "sneak", 0.35, 1.3)
    sfx(T_HOP0, "hop", 0.6, 1.3); sfx(T_HOP1, "thud", 0.4, 1.5)
    sfx(T_HOP1 + 0.3, "hop", 0.3, 1.8); sfx(T_HOP1 + 0.55, "hop", 0.3, 1.9)
    sfx(2.22, "gasp", 0.6, 1.5)
    # hit -> trash can
    sfx(T_HIT - 0.1, "whoosh", 0.7, 1.0)
    sfx(T_HIT, "bonk", 1.1, 1.0); sfx(T_HIT + 0.01, "thud", 0.9, 1.2); sfx(T_HIT + 0.03, "yelp", 0.6, 1.3)
    sfx(T_HIT + 0.05, "zoom", 0.6, 1.3)
    sfx(T_BIN, "metal_crash", 0.9, 1.1); sfx(T_BIN + 0.02, "can", 0.8, 1.0); sfx(T_BIN + 0.05, "clatter", 0.7, 1.0)
    sfx(T_BIN + 0.3, "mff", 0.5, 1.2); sfx(T_BIN + 0.35, "rustle", 0.6, 1.0)
    sfx(T_BIN + 0.1, "laugh", 0.45, 0.85)
    sfx(T_POP, "cork_pop", 0.9, 1.0); sfx(T_POP + 0.05, "boing", 0.5, 1.3)
    sfx(T_OUT, "squish", 0.7, 1.1); sfx(T_OUT + 0.02, "plop", 0.5, 1.0)
    sfx(T_IDEA, "ding", 0.6, 1.4)
    # pushes
    sfx(T_GO0, "tiptoe", 0.4, 1.3)
    sfx(T_PUSH1 - 0.05, "strain", 0.5, 1.3); sfx(T_PUSH1, "pop", 0.8, 0.9); sfx(T_PUSH1 + 0.02, "thud", 0.5, 1.4)
    sfx(T_PUSH1 + 0.05, "whoosh", 0.6, 1.1); sfx(T_PUSH1 + 0.2, "cheer", 0.45, 1.4)
    sfx(5.125, "whoosh", 0.4, 1.3); sfx(5.575 - 0.05, "creak", 0.4, 1.0); sfx(6.025, "whoosh", 0.4, 1.3)
    sfx(5.6, "hop", 0.4, 1.4); sfx(6.0, "thud", 0.3, 1.6)
    sfx(T_PUSH2 - 0.05, "strain", 0.6, 1.2); sfx(T_PUSH2, "pop", 0.9, 0.8); sfx(T_PUSH2 + 0.02, "thud", 0.6, 1.2)
    sfx(T_PUSH2 + 0.05, "whoosh", 0.7, 0.95); sfx(T_PUSH2 + 0.15, "laugh", 0.6, 1.0)
    sfx(6.95, "whoosh", 0.5, 1.1); sfx(7.425 - 0.05, "creak", 0.5, 0.9); sfx(7.9, "whoosh", 0.5, 1.1)
    sfx(7.0, "laugh", 0.45, 1.05)
    for k in range(3):
        sfx(T_BACK0 + 0.1 + k * 0.2, "tiptoe", 0.35, 1.2)
    sfx(T_BACK1, "strain", 0.6, 1.0); sfx(T_BACK1 + 0.05, "rev", 0.35, 1.6)
    sfx(T_RUN, "zoom", 0.8, 1.0)
    # slam + loop
    sfx(T_SLAM, "thud", 1.2, 0.9); sfx(T_SLAM + 0.01, "bonk", 0.9, 0.9); sfx(T_SLAM + 0.02, "slap", 0.7, 1.0)
    sfx(T_SLAM + 0.05, "gasp", 0.6, 0.8); sfx(T_SLAM + 0.1, "whoosh", 0.9, 0.8)
    sfx(T_SLAM + 0.15, "flutter", 0.4, 1.4)
    sfx(8.85, "thud", 0.6, 1.3)
    for k, tt in enumerate((8.7, 9.0, 9.3, 9.6, 9.9, 10.15)):
        sfx(tt, "whoosh", 0.75 - k * 0.05, 0.9 + k * 0.1)
    sfx(8.6, "spin_up", 0.5, 0.9)
    sfx(9.3, "keys", 0.6, 0.8); sfx(9.7, "keys", 0.7, 0.9); sfx(10.05, "keys", 0.7, 1.0); sfx(10.25, "clank", 0.6, 1.1)
    sfx(T_LOOP1, "clank", 1.0, 0.9); sfx(T_LOOP1 + 0.02, "lock_click", 0.7, 0.8); sfx(T_LOOP1 + 0.05, "ding", 0.4, 1.6)
    sfx(T_LOOP1 + 0.1, "wobble", 0.5, 1.0)
    sfx(11.0, "hop", 0.4, 1.3); sfx(T_J1 - 0.05, "thud", 0.3, 1.5)
    # jumps
    sfx(T_J1, "boing", 0.8, 1.1); sfx(T_J1 + 0.25, "strain", 0.5, 1.4); sfx(T_J1E, "thud", 0.5, 1.4)
    sfx(T_J1 + 0.3, "laugh", 0.5, 0.85)
    sfx(T_J2, "boing", 1.0, 0.85); sfx(T_GRAB, "clank", 0.7, 1.2); sfx(T_GRAB + 0.02, "slap", 0.6, 1.3)
    sfx(T_GRAB + 0.05, "gasp", 0.7, 0.85)
    # unwinding
    sfx(T_UN0, "keys", 0.6, 0.9); sfx(T_UN0 + 0.05, "whirr", 0.6, 0.9); sfx(T_UN0 + 0.5, "spin_up", 0.6, 1.0)
    for k, tt in enumerate((13.05, 13.45, 13.75, 14.0, 14.25, 14.48)):
        sfx(tt, "whoosh", 0.55 + k * 0.05, 0.9 + k * 0.08)
    sfx(13.3, "yelp", 0.5, 1.5); sfx(13.9, "yelp", 0.45, 1.7)
    sfx(13.8, "keys", 0.5, 1.1)
    sfx(T_REL, "boing", 0.7, 1.4); sfx(T_REL + 0.02, "whoosh", 0.8, 1.2)
    sfx(T_SIT, "thud", 1.1, 1.0); sfx(T_SIT + 0.01, "creak", 0.7, 0.8); sfx(T_SIT + 0.02, "snap", 0.4, 1.2)
    sfx(T_SIT + 0.15, "squeak", 0.4, 1.4)
    # ending swings
    for ta in (14.9, 15.78, 16.6, 17.4, 18.2, 19.0, 19.8):
        sfx(ta - 0.05, "creak", 0.3, 1.15)
    sfx(15.35, "whoosh", 0.4, 1.2); sfx(16.25, "whoosh", 0.3, 1.3)
    sfx(T_SIGH, "mff", 0.5, 0.9); sfx(T_SIGH + 0.05, "deflate", 0.35, 1.3)
    for k, ta in enumerate((17.4, 18.2, 19.0, 19.8)):
        sfx(ta, "squeak", 0.3, 1.6 + 0.05 * k)
    sfx(17.5, "xylo", 0.35, 1.2)
    sfx(18.3, "cool", 0.4, 1.1)
    sfx(19.0, "shine", 0.45, 1.3)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
