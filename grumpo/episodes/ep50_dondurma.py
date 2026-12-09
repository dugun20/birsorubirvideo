"""Grumpo & Nibbo — Episode 50: Scoop War (ice cream cart in the park, 60 fps).

Sunny park path. A little ice cream cart with a striped umbrella; ONE last cone of strawberry ice cream.
'1 thing, 2 people'. Structure E (one chain gag that grows): every fight launches the scoop HIGHER —
cone → Grumpo's head → umbrella top → the sky. Ending: a third one wins (the sleepy dog under the cart).
  0. Both already grip the cone and tug. One big yank — the scoop pops off and lands on Grumpo's HEAD.
  1. Grumpo's tongue stretches up the side of his head… and falls just short. Nibbo laughs.
  2. Nibbo jumps on Grumpo's head to get it: Grumpo squashes like a spring and the scoop shoots onto the
     umbrella top. Grumpo bucks Nibbo off.
  3. Grumpo ground-pounds: the cart hops, the scoop slides down the umbrella… toward Nibbo! Grumpo dives,
     Nibbo jumps, belly meets belly — BOING — the scoop is fired straight into the sky.
  4. Truce: they hold the empty cone up together and shuffle under the growing shadow…
     the dog under the cart wakes up, sniffs, jumps and catches the scoop right above the cone. Gulp. Burp.
  5. They snap the empty cone in half and crunch it. The dog wags.
Hook: "The last ice cream" / "SCOOP WAR!".
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, sky, cloud, hills, ground_strip, tree, tufts
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 17.0
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

GROUND = 1560
GX0, GY0 = 280.0, GROUND - GR
NX0, NY0 = 800.0, GROUND - NR
CX = 540.0                     # cone holder x
HOLD_Y = 1232.0                # cone top y when sitting in the holder
TUG_Y = 1212.0
UX, UAPEX, URIM = 640.0, 962.0, 1040.0
UL, UR = 430.0, 850.0
POLE_BASE = 1318.0
SC_R = 34                      # scoop radius
MEET = (726.0, 1262.0)
G_MEET = (606.0, 1300.0)
N_MEET = (838.0, 1300.0)
DOG_LIE = (548.0, 1532.0)
DOG_SIT = (540.0, 1500.0)

# ---------------------------------------------------------------- times
T_BRACE = 1.55
T_POP = 1.8
T_HOLD = 2.05
T_HEAD = 2.45
T_TNG0, T_TNG1 = 2.9, 3.7
T_IDEA = 3.75
T_NJ0, T_NJ1 = 3.95, 4.45
T_L2 = 4.5
T_BUCK = 4.8
T_UMB = 5.2
T_NBACK = 5.35
T_HOP0, T_STOMP = 5.95, 6.25
T_SL0, T_SL1 = 6.35, 6.8
T_DIVE = 6.8
T_NJ2 = 6.88
T_MEET = 7.3
T_UP1 = 7.85
T_NL, T_GL = 7.85, 7.9
T_LOOKUP = 8.55
T_NOD = 9.0
T_STEP0, T_STEP1 = 9.15, 9.55
T_LIFT0, T_LIFT1 = 9.55, 9.95
T_FALL0 = 11.25
T_DWAKE = 10.3
T_DOUT = 10.6
T_DCROUCH = 11.5
T_DJ = 11.75
T_CATCH = 12.1
T_GULP = 12.3
T_DLAND = 12.55
T_BURP = 13.2
T_LOOK = 13.6
T_LOWER = 13.85
T_SNAP = 14.2
BITES = (14.75, 15.3, 15.85)
T_END = 16.35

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


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = GFILL
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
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
    elif kind == "munch":
        w = math.sin(t * 26)
        o.append(cover + f'<path d="M-58 22 q20 -22 40 0 M18 22 q20 -22 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -36 Q -44 -52 -16 -40 M72 -36 Q 44 -52 16 -40" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<ellipse cx="-62" cy="{58+3*w:.1f}" rx="{30+3*w:.1f}" ry="{24+2*w:.1f}" fill="#a77ae8" stroke="{ink}" stroke-width="5"/>'
                 f'<ellipse cx="62" cy="{58-3*w:.1f}" rx="{30-3*w:.1f}" ry="{24-2*w:.1f}" fill="#a77ae8" stroke="{ink}" stroke-width="5"/>'
                 f'<path d="M-22 {70+4*w:.1f} q11 {-8-6*w:.1f} 22 0 t22 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 '<ellipse cx="-62" cy="48" rx="12" ry="7" fill="#ff7fa0" opacity="0.55"/><ellipse cx="62" cy="48" rx="12" ry="7" fill="#ff7fa0" opacity="0.55"/>')
    o.append('</g>')
    return "".join(o)


def g_glee(x, y, s, rot, sx, sy, t, big=False):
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
         '</g>']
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
        o.append(big_eyes + cheeks + f'<ellipse cx="0" cy="16" rx="11" ry="10" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>'
                 f'<path d="M-7 18 Q -8 40 0 42 Q 8 40 7 18Z" fill="#ff7a8a" stroke="{d}" stroke-width="3"/>')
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
    elif kind == "munch":
        w = math.sin(t * 24 + 1)
        o.append(closed + f'<ellipse cx="-24" cy="{13+w:.1f}" rx="{11+w:.1f}" ry="8" fill="#ffc21a" stroke="{d}" stroke-width="2.5"/>'
                 f'<ellipse cx="24" cy="{13-w:.1f}" rx="{11-w:.1f}" ry="8" fill="#ffc21a" stroke="{d}" stroke-width="2.5"/>'
                 '<ellipse cx="-26" cy="10" rx="7" ry="4" fill="#ff7fa0" opacity="0.7"/><ellipse cx="26" cy="10" rx="7" ry="4" fill="#ff7fa0" opacity="0.7"/>'
                 f'<path d="M-7 {16+2*w:.1f} q3.5 {-3-2*w:.1f} 7 0 t7 0" fill="none" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def dust(x, y, p, s=1.0, col="#efe6da", st="#b8a894"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(20 + 24*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def splat_drops(x, y, p, n=7, R=110, s=1.0):
    """pink ice-cream droplets flying out radially."""
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.radians(-160 + k * (140 / max(1, n - 1)))
        d = 30 + R * eout(p)
        r = (11 - 5 * p) * s * (1.0 if k % 2 else 0.75)
        o.append(f'<circle cx="{x + d*math.cos(a):.1f}" cy="{y + d*math.sin(a) + 90*p*p:.1f}" r="{r:.1f}" fill="#ff8fb4" stroke="{OL}" stroke-width="3" opacity="{1-p*0.6:.2f}"/>')
    return "".join(o)


def sweat(x, y, t, side=1):
    q = (t * 2.2) % 1
    return (f'<path transform="translate({x + side*12*q:.1f} {y + 40*q:.1f}) scale({0.8+0.2*q:.2f})" d="M0 -18 Q 12 0 0 8 Q -12 0 0 -18Z" '
            f'fill="#8fd4ff" stroke="{OL}" stroke-width="3" opacity="{1-q:.2f}"/>')


def heart(x, y, s, op):
    return (f'<g opacity="{op:.2f}"><path transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" '
            f'd="M0 14 C -30 -8 -20 -30 0 -16 C 20 -30 30 -8 0 14Z" fill="#ff5a7e" stroke="{OL}" stroke-width="4"/></g>')


# ---------------------------------------------------------------- props
def scoop_svg(x, y, rot=0.0, s=1.0, sq=1.0):
    r = SC_R
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*(2-sq):.3f} {s*sq:.3f})">',
         f'<circle r="{r}" fill="#ff8fb4" stroke="{OL}" stroke-width="6"/>',
         f'<path d="M{-r+4} 6 q8 16 16 4 q8 18 18 2 q8 16 18 2 q8 14 {r-14} -4" fill="#ff8fb4" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>',
         f'<path d="M{-r+8} 4 q8 10 14 2 q8 12 18 2 q8 10 18 2 q8 8 {r-18} -4" fill="none" stroke="#ffc4d8" stroke-width="4" stroke-linecap="round" opacity="0.8"/>',
         '<ellipse cx="-11" cy="-15" rx="10" ry="6" fill="#fff" opacity="0.7" transform="rotate(-30 -11 -15)"/>',
         '<rect x="4" y="-20" width="9" height="4" rx="2" fill="#6fd0ff" transform="rotate(30 8 -18)"/>',
         '<rect x="-20" y="-4" width="9" height="4" rx="2" fill="#7be08a" transform="rotate(-20 -16 -2)"/>',
         '<rect x="12" y="-4" width="9" height="4" rx="2" fill="#ffd23a" transform="rotate(60 16 -2)"/>',
         '<rect x="-4" y="-27" width="9" height="4" rx="2" fill="#fff6c8" transform="rotate(-50 0 -25)"/>',
         '</g>']
    return "".join(o)


def cone_svg(x, y, rot=0.0, part="full", bite=0.0, s=1.0):
    """(x,y) = centre of the cone's open top. Points down, 100 tall, 66 wide. part: full / L / R. bite eats from the top."""
    hw, hh = 33.0, 100.0
    top = hh * bite
    w_at = hw * (1 - bite)
    if bite > 0.75:
        return ""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f}) translate(0 {-top:.1f})">']
    if part == "full":
        pts = f"M{-w_at:.1f} {top:.1f} L0 {hh} L{w_at:.1f} {top:.1f}Z"
    elif part == "L":
        pts = f"M{-w_at:.1f} {top:.1f} L0 {hh} L2 {top+8:.1f} L-6 {top+18:.1f} L-{w_at*0.4:.1f} {top+6:.1f}Z"
    else:
        pts = f"M{w_at:.1f} {top:.1f} L0 {hh} L-2 {top+12:.1f} L6 {top+20:.1f} L{w_at*0.4:.1f} {top+4:.1f}Z"
    o.append(f'<path d="{pts}" fill="#e8b062" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    cid = f"cn{int(abs(x)*7+abs(y)*3)%99991}{part}"
    o.append(f'<clipPath id="{cid}"><path d="{pts}"/></clipPath><g clip-path="url(#{cid})" stroke="#b87a34" stroke-width="4">')
    for k in range(-3, 4):
        o.append(f'<path d="M{k*20-40} 0 l80 100 M{k*20+40} 0 l-80 100" fill="none"/>')
    o.append('</g>')
    if bite <= 0.01 and part == "full":
        o.append(f'<path d="M{-hw-3} 0 Q 0 10 {hw+3} 0 Q {hw+3} -10 0 -10 Q {-hw-3} -10 {-hw-3} 0Z" fill="#f3c98a" stroke="{OL}" stroke-width="5"/>')
    elif bite > 0.01:
        o.append(f'<path d="M{-w_at:.1f} {top:.1f} l6 7 l6 -7 l6 7 l6 -7 l6 7 l6 -7 l6 7 l6 -7" fill="none" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def dog_svg(x, y, pose, t, eyes="open", mouth="smile", tail=0.0, ears=0.0, sq=1.0):
    """little cream dog with a brown ear patch. 'lie' = side view (sleeping), others front view."""
    C, P, D = "#f6ecd8", "#c98a4a", "#2a1a10"
    o = []
    if pose == "lie":
        br = 1 + 0.035 * math.sin(t * 3.2)
        o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale(-1 1)">')
        o.append(f'<path d="M-60 -6 q-30 -10 -34 -38" fill="none" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-60 -6 q-30 -10 -34 -38" fill="none" stroke="{C}" stroke-width="7" stroke-linecap="round"/>')
        o.append(f'<ellipse cx="0" cy="0" rx="66" ry="{26*br:.1f}" fill="{C}" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<ellipse cx="-22" cy="-8" rx="20" ry="12" fill="{P}" opacity="0.85"/>')
        o.append(f'<ellipse cx="58" cy="20" rx="22" ry="9" fill="{C}" stroke="{OL}" stroke-width="4"/>')
        hy = -14 - 4 * ears
        o.append(f'<circle cx="64" cy="{hy:.1f}" r="31" fill="{C}" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<ellipse cx="76" cy="{hy-6:.1f}" rx="13" ry="11" fill="{P}" opacity="0.9"/>')
        o.append(f'<ellipse cx="96" cy="{hy+4:.1f}" rx="7" ry="5.5" fill="{D}"/>')
        ear_rot = -20 - 70 * ears
        o.append(f'<path transform="translate(52 {hy-18:.1f}) rotate({ear_rot:.1f})" d="M0 0 q-28 4 -26 30 q14 4 26 -30Z" fill="{P}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
        if eyes == "open":
            o.append(f'<ellipse cx="78" cy="{hy-4:.1f}" rx="5" ry="6.5" fill="{D}"/><circle cx="80" cy="{hy-6:.1f}" r="1.8" fill="#fff"/>')
        else:
            o.append(f'<path d="M72 {hy-2:.1f} q6 5 12 0" fill="none" stroke="{D}" stroke-width="3.5" stroke-linecap="round"/>')
        o.append('</g>')
        return "".join(o)
    # front view
    jump = pose == "jump"
    sy = (1.18 if jump else 1.0) * sq
    sx = (0.9 if jump else 1.0) * (2 - sq)
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({sx:.3f} {sy:.3f})">')
    # tail behind body
    ta = tail
    o.append(f'<g transform="translate(26 30) rotate({ta:.1f})"><path d="M0 0 q34 -10 40 -44" fill="none" stroke="{OL}" stroke-width="15" stroke-linecap="round"/>'
             f'<path d="M0 0 q34 -10 40 -44" fill="none" stroke="{C}" stroke-width="8" stroke-linecap="round"/></g>')
    # body
    o.append(f'<ellipse cx="0" cy="22" rx="44" ry="48" fill="{C}" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<ellipse cx="0" cy="34" rx="24" ry="28" fill="#fffaf0"/>')
    if jump:
        o.append(f'<ellipse cx="-34" cy="-30" rx="13" ry="18" fill="{C}" stroke="{OL}" stroke-width="4" transform="rotate(-25 -34 -30)"/>'
                 f'<ellipse cx="34" cy="-30" rx="13" ry="18" fill="{C}" stroke="{OL}" stroke-width="4" transform="rotate(25 34 -30)"/>'
                 f'<ellipse cx="-18" cy="72" rx="12" ry="16" fill="{C}" stroke="{OL}" stroke-width="4"/><ellipse cx="18" cy="72" rx="12" ry="16" fill="{C}" stroke="{OL}" stroke-width="4"/>')
    else:
        o.append(f'<ellipse cx="-20" cy="66" rx="17" ry="10" fill="{C}" stroke="{OL}" stroke-width="4"/><ellipse cx="20" cy="66" rx="17" ry="10" fill="{C}" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M-24 62 v6 M-16 62 v6 M16 62 v6 M24 62 v6" stroke="{OL}" stroke-width="2.5" stroke-linecap="round"/>')
    # head
    hy = -46
    o.append(f'<circle cx="0" cy="{hy}" r="42" fill="{C}" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<ellipse cx="16" cy="{hy-12}" rx="18" ry="16" fill="{P}" opacity="0.9"/>')
    for side in (-1, 1):
        er = side * (18 - 40 * ears)
        o.append(f'<path transform="translate({side*34} {hy-24}) rotate({er:.1f})" d="M0 0 q{side*26} 2 {side*24} 40 q{-side*16} 6 {-side*22} -32Z" fill="{P}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    # muzzle
    o.append(f'<ellipse cx="0" cy="{hy+18}" rx="22" ry="15" fill="#fffaf0" stroke="{OL}" stroke-width="3.5"/>')
    o.append(f'<ellipse cx="0" cy="{hy+9}" rx="9" ry="6.5" fill="{D}"/><ellipse cx="-3" cy="{hy+7}" rx="3" ry="2" fill="#fff" opacity="0.7"/>')
    if eyes == "open":
        o.append(f'<ellipse cx="-16" cy="{hy-6}" rx="6" ry="7.5" fill="{D}"/><ellipse cx="16" cy="{hy-6}" rx="6" ry="7.5" fill="{D}"/>'
                 f'<circle cx="-14" cy="{hy-9}" r="2.2" fill="#fff"/><circle cx="18" cy="{hy-9}" r="2.2" fill="#fff"/>')
    elif eyes == "up":
        o.append(f'<ellipse cx="-15" cy="{hy-10}" rx="6" ry="7.5" fill="{D}"/><ellipse cx="15" cy="{hy-10}" rx="6" ry="7.5" fill="{D}"/>'
                 f'<circle cx="-13" cy="{hy-14}" r="2.2" fill="#fff"/><circle cx="17" cy="{hy-14}" r="2.2" fill="#fff"/>')
    else:
        o.append(f'<path d="M-22 {hy-4} q6 -7 12 0 M10 {hy-4} q6 -7 12 0" fill="none" stroke="{D}" stroke-width="4" stroke-linecap="round"/>')
    if mouth == "open":
        o.append(f'<ellipse cx="0" cy="{hy+26}" rx="12" ry="11" fill="#7a2a1a" stroke="{OL}" stroke-width="3"/>')
    elif mouth == "lick":
        w = math.sin(t * 18)
        o.append(f'<path d="M-9 {hy+22} q9 7 18 0" fill="none" stroke="{D}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M{2+6*w:.1f} {hy+24} q8 16 {14+6*w:.1f} 2 q-4 -4 -8 -4z" fill="#ff7a8a" stroke="{OL}" stroke-width="3"/>')
    elif mouth == "full":
        o.append(f'<ellipse cx="-10" cy="{hy+22}" rx="9" ry="7" fill="#ffd6e4" stroke="{OL}" stroke-width="3"/><ellipse cx="10" cy="{hy+22}" rx="9" ry="7" fill="#ffd6e4" stroke="{OL}" stroke-width="3"/>')
    else:
        o.append(f'<path d="M-10 {hy+22} q5 6 10 0 q5 6 10 0" fill="none" stroke="{D}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-4 {hy+26} q4 12 8 0z" fill="#ff7a8a" stroke="{OL}" stroke-width="2.5"/>')
    o.append(f'<ellipse cx="-30" cy="{hy+12}" rx="7" ry="4" fill="#ff9fb4" opacity="0.6"/><ellipse cx="30" cy="{hy+12}" rx="7" ry="4" fill="#ff9fb4" opacity="0.6"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- world
def park():
    o = [sky(-500, 1600)]
    o.append(f'<circle cx="180" cy="700" r="170" fill="url(#sunglow)"/><circle cx="180" cy="700" r="58" fill="#fff6c8"/>')
    o.append(cloud(760, 680, 0.85) + cloud(420, 860, 0.6) + cloud(-120, 920, 0.7) + cloud(1180, 880, 0.75))
    o.append(hills(-500, 1600, GROUND))
    o.append(tree(-40, GROUND - 110, 2.9))
    o.append(tree(1140, GROUND - 100, 2.7))
    # lamp post
    o.append(f'<rect x="985" y="{GROUND-520}" width="18" height="500" rx="6" fill="#3a4a5a" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M960 {GROUND-520} h68 l-10 -44 h-48z" fill="#3a4a5a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<rect x="972" y="{GROUND-560}" width="44" height="34" rx="6" fill="#fff6c8" stroke="{OL}" stroke-width="4"/>')
    o.append(ground_strip(-500, 1600, GROUND))
    # paved path in front
    o.append(f'<rect x="-600" y="{GROUND-6}" width="2400" height="40" fill="#d9d2c4" stroke="{OL}" stroke-width="5"/>')
    for k in range(-6, 22):
        o.append(f'<path d="M{k*110} {GROUND-4} v36" stroke="#b9b0a0" stroke-width="4"/>')
    o.append(tufts([60, 180, 940, 1080], GROUND))
    for x, c in ((120, "#ff6f8f"), (1060, "#ffd23c"), (30, "#8fd0ff"), (940, "#ff6f8f")):
        o.append(f'<path d="M{x} {GROUND-26} v-26" stroke="#3a8a3a" stroke-width="5"/>'
                 f'<circle cx="{x}" cy="{GROUND-56}" r="11" fill="{c}" stroke="{OL}" stroke-width="4"/><circle cx="{x}" cy="{GROUND-56}" r="4" fill="#fff6a8"/>')
    return "".join(o)


def cart_hop(t):
    k = t - T_STOMP
    if 0 <= k < 0.45:
        return -26 * math.sin(math.pi * cl(k / 0.22)) if k < 0.22 else -8 * math.sin(math.pi * cl((k - 0.22) / 0.23))
    return 0.0


def cart_wheels(t):
    dy = cart_hop(t)
    o = []
    for wx in (432, 648):
        wy = 1522 + dy * 0.6
        o.append(f'<path d="M{wx-10} {1468+dy:.1f} L{wx} {wy:.1f} L{wx+10} {1468+dy:.1f}" fill="#9aa4b2" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<circle cx="{wx}" cy="{wy:.1f}" r="36" fill="#3a3340" stroke="{OL}" stroke-width="6"/>'
                 f'<circle cx="{wx}" cy="{wy:.1f}" r="16" fill="#c9d1dc" stroke="{OL}" stroke-width="4"/>'
                 f'<circle cx="{wx-5}" cy="{wy-5:.1f}" r="4" fill="#fff" opacity="0.7"/>')
    return "".join(o)


def cart_body(t):
    dy = cart_hop(t)
    o = [f'<g transform="translate(0 {dy:.1f})">']
    o.append(f'<rect x="395" y="1338" width="290" height="134" rx="18" fill="#9fe0f2" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<path d="M398 1440 H682 V1454 Q682 1469 667 1469 H413 Q398 1469 398 1454Z" fill="#ff8fb8"/>')
    o.append(f'<path d="M398 1440 H682" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M404 1352 q18 14 36 0 q18 14 36 0 q18 14 36 0 q18 14 36 0 q18 14 36 0 q18 14 36 0 q18 14 36 0 q18 14 18 0" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<rect x="402" y="1346" width="12" height="80" rx="6" fill="#ffffff" opacity="0.45"/>')
    # sticker: cone icon
    o.append(f'<circle cx="540" cy="1400" r="36" fill="#fffaf0" stroke="{OL}" stroke-width="5"/>')
    o.append(cone_svg(540, 1392, 0, "full", 0, 0.42))
    o.append(scoop_svg(540, 1384, 0, 0.42))
    # lid
    o.append(f'<rect x="384" y="1316" width="312" height="28" rx="12" fill="#f4f6fa" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M398 1324 H520" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def holder_back(t):
    dy = cart_hop(t)
    return (f'<g transform="translate(0 {dy:.1f})"><rect x="{CX-5}" y="1290" width="10" height="30" fill="#9aa4b2" stroke="{OL}" stroke-width="4"/>'
            f'<ellipse cx="{CX}" cy="1262" rx="31" ry="8" fill="none" stroke="{OL}" stroke-width="9"/></g>')


def holder_front(t):
    dy = cart_hop(t)
    return (f'<g transform="translate(0 {dy:.1f})"><path d="M{CX-31} 1262 a31 8 0 0 0 62 0" fill="none" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M{CX-31} 1262 a31 8 0 0 0 62 0" fill="none" stroke="#c9d1dc" stroke-width="4"/>'
            f'<path d="M{CX-26} 1266 L{CX-3} 1292 M{CX+26} 1266 L{CX+3} 1292" stroke="{OL}" stroke-width="5"/></g>')


def uang(t):
    return wob(t, T_UMB, 0.6, 3, 22) + wob(t, T_STOMP, 1.0, 9, 16) + wob(t, T_MEET, 0.5, 2, 30)


def rot_about(px, py, ox, oy, deg):
    a = math.radians(deg)
    dx, dy = px - ox, py - oy
    return ox + dx * math.cos(a) - dy * math.sin(a), oy + dx * math.sin(a) + dy * math.cos(a)


def umbrella(t):
    dy = cart_hop(t)
    a = uang(t)
    o = [f'<g transform="translate(0 {dy:.1f}) rotate({a:.2f} {UX} {POLE_BASE})">']
    o.append(f'<rect x="{UX-7}" y="{UAPEX}" width="14" height="{POLE_BASE-UAPEX}" rx="5" fill="#e9edf2" stroke="{OL}" stroke-width="5"/>')
    dome = f"M{UL} {URIM} Q {UL+40} {UAPEX+13} {UX} {UAPEX} Q {UR-40} {UAPEX+13} {UR} {URIM}Z"
    o.append(f'<clipPath id="udome"><path d="{dome}"/></clipPath>')
    o.append(f'<path d="{dome}" fill="#fff6f0"/>')
    o.append('<g clip-path="url(#udome)">')
    n = 6
    for k in range(n):
        if k % 2 == 0:
            x0 = UL + (UR - UL) * k / n
            x1 = UL + (UR - UL) * (k + 1) / n
            o.append(f'<path d="M{UX} {UAPEX-20} L{x0-20:.1f} {URIM+10} L{x1-10:.1f} {URIM+10}Z" fill="#ff5a6e"/>')
    o.append(f'<path d="M{UL} {URIM-6} Q {UX} {URIM-40} {UR} {URIM-6}" fill="none" stroke="#ffffff" stroke-width="10" opacity="0.35"/>')
    o.append('</g>')
    o.append(f'<path d="{dome}" fill="none" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    # scallops
    sw = (UR - UL) / n
    for k in range(n):
        x0 = UL + sw * k
        col = "#ff5a6e" if k % 2 == 0 else "#fff6f0"
        o.append(f'<path d="M{x0:.1f} {URIM} a{sw/2:.1f} 18 0 0 0 {sw:.1f} 0Z" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<circle cx="{UX}" cy="{UAPEX-6}" r="10" fill="#ffd23c" stroke="{OL}" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def canopy_pt(s):
    """point on the right half of the canopy top (s 0 apex .. 1 rim) + outward normal."""
    p0, p1, p2 = (UX, UAPEX), (UR - 40, UAPEX + 13), (UR, URIM)
    x = (1 - s) ** 2 * p0[0] + 2 * (1 - s) * s * p1[0] + s * s * p2[0]
    y = (1 - s) ** 2 * p0[1] + 2 * (1 - s) * s * p1[1] + s * s * p2[1]
    dx = 2 * (1 - s) * (p1[0] - p0[0]) + 2 * s * (p2[0] - p1[0])
    dy = 2 * (1 - s) * (p1[1] - p0[1]) + 2 * s * (p2[1] - p1[1])
    d = math.hypot(dx, dy) + 1e-6
    return x, y, dy / d, -dx / d


# ---------------------------------------------------------------- shuffle under the falling scoop
def sh(t):
    return kf(t, [(9.95, (0,)), (10.32, (-70,)), (10.78, (80,)), (11.22, (4,)), (11.6, (8,))])[0]


SH_X = [(9.85, (712,)), (10.2, (468,)), (10.64, (628,)), (11.08, (548,))]


def tug(t):
    return kf(t, [(0, (-20,)), (0.3, (-62,)), (0.6, (46,)), (0.9, (-70,)), (1.2, (56,)), (1.45, (-12,)), (1.6, (0,))])[0]


# ---------------------------------------------------------------- cone + scoop
def cone_state(t):
    """returns dict: x, y (top centre), rot, mode"""
    if t < T_POP:
        off = tug(t)
        sh_ = 3 * math.sin(t * 55) if t > T_BRACE else 0
        return dict(x=CX + off + sh_, y=TUG_Y + 4 * math.sin(t * 9), rot=off * 0.15, mode="full")
    if t < T_HOLD:
        p = seg(t, T_POP, T_HOLD)
        return dict(x=CX, y=lerp(TUG_Y, HOLD_Y, ein(p)), rot=wob(t, T_POP, 0.25, 8, 40), mode="full")
    if t < T_LIFT0:
        return dict(x=CX, y=HOLD_Y + cart_hop(t) - 4 * math.sin(math.pi * seg(t, T_HOLD, T_HOLD + 0.15)), rot=0, mode="full")
    if t < T_LIFT1:
        p = eio(seg(t, T_LIFT0, T_LIFT1))
        return dict(x=CX, y=lerp(HOLD_Y, 1150, p), rot=0, mode="full")
    if t < T_LOWER:
        return dict(x=CX + sh(t), y=1150 + 3 * math.sin(t * 7), rot=2 * math.sin(t * 5), mode="full")
    if t < T_SNAP:
        p = eio(seg(t, T_LOWER, T_SNAP - 0.05))
        return dict(x=CX + sh(t), y=lerp(1150, 1236, p), rot=0, mode="full")
    return dict(x=CX, y=1236, rot=0, mode="split")


def scoop_state(t):
    """x, y, rot, sq, vis"""
    if t < T_POP:
        c = cone_state(t)
        return dict(x=c["x"] + math.sin(math.radians(c["rot"])) * 30, y=c["y"] - 28, rot=c["rot"], sq=1.0, vis=True)
    if t < T_HEAD:
        p = seg(t, T_POP, T_HEAD)
        g = g_base(T_HEAD)
        x, y = arc(p, (CX, TUG_Y - 28), (g[0], g[1] - GR - 24), 300)
        return dict(x=x, y=y, rot=540 * p, sq=1.15 if p < 0.2 else 1.0, vis=True)
    if t < T_L2:
        gx, gy, gsx, gsy, grot = g_head(t)
        sq = 1 - 0.3 * math.sin(math.pi * seg(t, T_HEAD, T_HEAD + 0.18))
        if T_NJ1 <= t:
            sq = 0.6
        return dict(x=gx, y=gy - GR * gsy - 24 * sq, rot=grot, sq=sq, vis=True)
    if t < T_UMB:
        p = seg(t, T_L2, T_UMB)
        gx, gy, gsx, gsy, grot = g_head(T_L2)
        x, y = arc(p, (gx, gy - GR * gsy - 20), (UX, UAPEX - 16 - SC_R), 300)
        return dict(x=x, y=y, rot=-720 * p, sq=lerp(1.25, 1.0, cl(p * 3)), vis=True)
    if t < T_SL1:
        s = ein(seg(t, T_SL0, T_SL1)) if t >= T_SL0 else 0.0
        if s <= 0.0:
            x, y = UX, UAPEX - 16 - SC_R
        else:
            px, py, nx, ny = canopy_pt(s)
            x, y = px + nx * (SC_R + 4), py + ny * (SC_R + 4)
        x, y = rot_about(x, y, UX, POLE_BASE, uang(t))
        y += cart_hop(t)
        sq = 1 - 0.3 * math.sin(math.pi * seg(t, T_UMB, T_UMB + 0.16))
        return dict(x=x, y=y, rot=s * 420, sq=sq, vis=True)
    if t < T_MEET:
        p = seg(t, T_SL1, T_MEET)
        px, py, nx, ny = canopy_pt(1.0)
        x0, y0 = px + nx * (SC_R + 4), py + ny * (SC_R + 4)
        return dict(x=lerp(x0, MEET[0], eio(p)), y=lerp(y0, MEET[1], ein(p) * 0.7 + p * 0.3), rot=420 + 300 * p, sq=1.0, vis=True)
    if t < T_UP1:
        p = seg(t, T_MEET, T_UP1)
        sq = lerp(0.55, 1.35, cl(p * 4))
        return dict(x=MEET[0], y=lerp(MEET[1], -900, eout(p) * 0.4 + p * 0.6), rot=0, sq=sq, vis=True)
    if T_FALL0 <= t < T_CATCH:
        p = seg(t, T_FALL0, T_CATCH)
        return dict(x=lerp(560, 548, p), y=lerp(-420, 1088, p ** 2.2), rot=200 * p, sq=lerp(1.2, 1.0, p), vis=True)
    return dict(x=0, y=0, rot=0, sq=1, vis=False)


# ---------------------------------------------------------------- grumpo
def g_base(t):
    """x, y of grumpo centre (no squash)."""
    if t < T_POP:
        return GX0 + 0.45 * tug(t) - (14 * eio(seg(t, T_BRACE, T_POP))), GY0
    if t < T_DIVE:
        x = GX0 - 26
        y = GY0
        if T_HOP0 <= t < T_STOMP:
            p = seg(t, T_HOP0, T_STOMP)
            y = GY0 - 110 * math.sin(math.pi * p ** 0.8) if p < 1 else GY0
        return x, y
    if t < T_MEET:
        p = seg(t, T_DIVE, T_MEET)
        return arc(eio(p), (GX0 - 26, GY0), G_MEET, 70)
    if t < T_MEET + 0.08:
        return G_MEET
    if t < T_GL:
        p = seg(t, T_MEET + 0.08, T_GL)
        return arc(p, G_MEET, (GX0 + 10, GY0), 170)
    if t < T_STEP0:
        return GX0 + 10, GY0
    if t < T_STEP1:
        p = seg(t, T_STEP0, T_STEP1)
        return lerp(GX0 + 10, 395, eio(p)), GY0 - 26 * abs(math.sin(p * math.pi * 2))
    if t < T_SNAP:
        return 395 + sh(t), GY0 - (10 * abs(math.sin((t - 9.95) * 9)) if 9.95 < t < 11.6 else 0)
    return 395, GY0


def g_head(t):
    """centre + squash, used to place the scoop on his head."""
    x, y = g_base(t)
    sx, sy, rot = 1.0, 1.0, 0.0
    if T_HEAD <= t < T_HEAD + 0.2:
        sx, sy = squash(t, T_HEAD, 0.2, 0.12)
    if T_NJ1 <= t < T_NJ1 + 0.55:
        k = t - T_NJ1
        if k < 0.1:
            sy = 1 - 0.3 * eout(k / 0.1)
        elif k < 0.25:
            sy = 0.7 + 0.4 * eout((k - 0.1) / 0.15)
        else:
            sy = 1.1 - 0.1 * eio((k - 0.25) / 0.3)
        sx = 1 + (1 - sy) * 0.6
    if T_BUCK - 0.1 <= t < T_BUCK + 0.25:
        k = t - (T_BUCK - 0.1)
        sy = 1 - 0.14 * math.sin(math.pi * cl(k / 0.1)) if k < 0.1 else 1 + 0.12 * math.sin(math.pi * cl((k - 0.1) / 0.25))
        sx = 2 - sy
    return x, y, sx, sy, rot


def g_state(t):
    x, y, sx, sy, rot = g_head(t)
    g = dict(x=x, y=y, sx=sx, sy=sy, rot=rot, ex="grumpy", face=None, look=(1, 0), hands=[None, None], tongue=0.0)
    c = cone_state(t)
    if t < T_POP:
        g["face"] = "strain"
        g["rot"] = tug(t) * 0.06
        g["hands"] = [(c["x"] - 36, c["y"] + 22), (c["x"] - 26, c["y"] + 56)]
        if t > T_BRACE:
            g["sx"], g["sy"] = 1.06, 0.95
        return g
    if t < T_HEAD:
        p = seg(t, T_POP, T_POP + 0.25)
        g["rot"] = -10 * math.sin(math.pi * p)
        g["ex"], g["look"] = "shock", (0.2, -1)
        return g
    if t < T_TNG0:
        g["ex"], g["look"] = "shock", (0, -1)
        if t > T_HEAD + 0.25:
            g["face"] = "proud"
        return g
    if t < T_TNG1:
        g["ex"], g["look"] = "shock", (0.6, -1)
        p = eout(seg(t, T_TNG0, T_TNG0 + 0.45))
        if t > T_TNG1 - 0.2:
            p *= 1 - eio(seg(t, T_TNG1 - 0.2, T_TNG1))
        g["tongue"] = p
        return g
    if t < T_NJ0:
        g["ex"], g["look"] = "angry", (1, -0.2)
        return g
    if t < T_NJ1:
        g["ex"], g["look"] = "shock", (1, -1)
        return g
    if t < T_BUCK + 0.15:
        g["face"] = "strain"
        return g
    if t < T_NBACK:
        g["ex"], g["look"] = "angry", (1, -0.4)
        return g
    if t < T_HOP0:
        g["face"], g["look"] = "awe", (1, -1)
        return g
    if t < T_STOMP:
        g["face"] = "strain"
        p = seg(t, T_HOP0, T_STOMP)
        g["sx"], g["sy"] = (0.92, 1.1) if p > 0.2 else (1.1, 0.9)
        return g
    if t < T_DIVE:
        g["sx"], g["sy"] = squash(t, T_STOMP, 0.25, 0.25)
        if t < T_SL0 + 0.15:
            g["ex"], g["look"] = "smug", (1, -1)
        else:
            g["ex"], g["look"] = "shock", (1, -1)
        return g
    if t < T_MEET:
        g["face"] = "strain"
        g["sx"], g["sy"] = 1.14, 0.9
        g["rot"] = 12
        return g
    if t < T_MEET + 0.08:
        g["sx"], g["sy"] = 0.76, 1.16
        g["face"] = "strain"
        return g
    if t < T_GL:
        p = seg(t, T_MEET + 0.08, T_GL)
        g["rot"] = -360 * eout(p)
        g["ex"] = "shock"
        return g
    if t < T_LOOKUP:
        g["sx"], g["sy"] = squash(t, T_GL, 0.3, 0.22)
        g["face"] = "dizzy"
        return g
    if t < T_NOD - 0.1:
        g["face"], g["look"] = "awe", (0.4, -1)
        return g
    if t < T_STEP0:
        g["ex"], g["look"] = "suspicious", (1, 0)
        p = seg(t, T_NOD, T_NOD + 0.15)
        g["y"] += 14 * math.sin(math.pi * p)
        return g
    if t < T_LIFT0:
        g["ex"], g["look"] = "grumpy", (1, -0.2)
        return g
    if t < T_CATCH:
        g["hands"] = [(c["x"] - 30, c["y"] + 30), (c["x"] - 22, c["y"] + 62)]
        g["face"], g["look"] = "awe", (0.2, -1)
        if t < T_LIFT1:
            g["face"] = "strain"
        return g
    if t < T_LOOK:
        g["hands"] = [(c["x"] - 30, c["y"] + 30), (c["x"] - 22, c["y"] + 62)]
        g["ex"], g["look"] = "shock", (0.6, -0.8) if t < 12.6 else (0.7, 0.8)
        return g
    if t < T_SNAP:
        g["hands"] = [(c["x"] - 30, c["y"] + 30), (c["x"] - 22, c["y"] + 62)]
        g["ex"], g["look"] = "suspicious", (1, 0)
        if t > T_LOWER:
            g["ex"], g["look"] = "grumpy", (1, 0.5)
        return g
    # snap + munch
    p = eout(seg(t, T_SNAP, T_SNAP + 0.3))
    hx, hy = lerp(CX - 22, x - 16, p), lerp(1290, y + 116, p)
    g["hands"] = [(hx, hy), None] if bite_amt(t) < 0.75 else [None, None]
    g["halfcone"] = (lerp(CX - 6, x + 30, p), lerp(1236, y + 60, p), lerp(0, 40, p))
    if t < BITES[0] - 0.1:
        g["ex"], g["look"] = "suspicious", (1, 0.3)
    elif t < T_END:
        g["face"] = "munch"
    else:
        g["face"] = "proud"
    return g


# ---------------------------------------------------------------- nibbo
def n_state(t):
    n = dict(x=NX0, y=NY0, r=NR, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(-1, 0), hands=[None, None])
    n["sy"] = 1 + 0.015 * math.sin(t * 3.3 + 1)
    c = cone_state(t)
    if t < T_POP:
        n["x"] = NX0 + 0.45 * tug(t) + 14 * eio(seg(t, T_BRACE, T_POP))
        n["face"] = "strain"
        n["rot"] = tug(t) * 0.06
        n["hands"] = [(c["x"] + 36, c["y"] + 22), (c["x"] + 26, c["y"] + 56)]
        if t > T_BRACE:
            n["sx"], n["sy"] = 1.06, 0.95
        return n
    n["x"] = NX0 + 25
    if t < T_HEAD:
        p = seg(t, T_POP, T_POP + 0.25)
        n["rot"] = 10 * math.sin(math.pi * p)
        sc = scoop_state(t)
        n["face"], n["look"] = "awe", (cl((sc["x"] - n["x"]) / 300, -1, 1), -1)
        return n
    if t < T_TNG0 - 0.05:
        n["face"], n["look"] = "jaw", (-1, -0.6)
        return n
    if t < T_IDEA:
        n["face"] = "joy"
        n["y"] = NY0 - 10 * abs(math.sin((t - T_TNG0) * 14))
        n["rot"] = 4 * math.sin(t * 20)
        return n
    if t < T_NJ0:
        n["face"], n["look"] = "sly", (-1, -0.4)
        p = seg(t, T_IDEA + 0.05, T_NJ0)
        n["sy"], n["sx"] = 1 - 0.16 * math.sin(math.pi * p * 0.9), 1 + 0.08 * math.sin(math.pi * p * 0.9)
        return n
    if t < T_NJ1:
        p = seg(t, T_NJ0, T_NJ1)
        gx, gy, gsx, gsy, _ = g_head(T_NJ1)
        n["x"], n["y"] = arc(eio(p), (NX0 + 25, NY0), (gx + 6, gy - GR - NR + 30), 240)
        n["face"], n["look"] = "tongue", (-1, 1)
        n["sx"], n["sy"] = 0.9, 1.12
        n["rot"] = -20 * p
        return n
    if t < T_BUCK:
        gx, gy, gsx, gsy, _ = g_head(t)
        n["x"], n["y"] = gx + 6, gy - GR * gsy - NR + 24
        n["sx"], n["sy"] = squash(t, T_NJ1, 0.25, 0.25)
        n["face"], n["look"] = ("jaw", (0.5, -1))
        return n
    if t < T_NBACK:
        p = seg(t, T_BUCK, T_NBACK)
        gx, gy, gsx, gsy, _ = g_head(T_BUCK)
        n["x"], n["y"] = arc(p, (gx + 6, gy - GR - NR + 24), (NX0 + 25, NY0), 280)
        n["rot"] = 400 * eout(p)
        n["ex"] = "wow"
        return n
    if t < T_STOMP:
        n["sx"], n["sy"] = squash(t, T_NBACK, 0.3, 0.25)
        n["face"], n["look"] = ("awe", (-0.8, -1)) if t > T_NBACK + 0.3 else ("frown", (-1, -0.3))
        if t > T_HOP0:
            n["face"], n["look"] = "frown", (-1, 0)
        return n
    if t < T_NJ2:
        k = t - T_STOMP
        n["y"] = NY0 - 50 * math.sin(math.pi * cl(k / 0.3))
        n["face"], n["look"] = "awe", (-0.5, -1)
        if t > T_SL0 + 0.15:
            n["face"] = "joy"
            n["x"] = lerp(NX0 + 25, N_MEET[0], eio(seg(t, T_SL0 + 0.15, T_NJ2)))
        return n
    if t < T_MEET:
        p = seg(t, T_NJ2, T_MEET)
        n["x"] = N_MEET[0]
        n["y"] = lerp(NY0, N_MEET[1], eout(p))
        n["sx"], n["sy"] = 0.9, 1.12
        n["face"], n["look"] = "jaw", (-0.6, -1)
        return n
    if t < T_MEET + 0.08:
        n["x"], n["y"] = N_MEET
        n["sx"], n["sy"] = 0.76, 1.16
        n["face"] = "strain"
        return n
    if t < T_NL:
        p = seg(t, T_MEET + 0.08, T_NL)
        n["x"], n["y"] = arc(p, N_MEET, (NX0 + 40, NY0), 140)
        n["rot"] = 360 * eout(p)
        n["ex"] = "wow"
        return n
    n["x"] = NX0 + 40
    if t < T_LOOKUP:
        n["sx"], n["sy"] = squash(t, T_NL, 0.3, 0.22)
        n["ex"] = "dizzy"
        return n
    if t < T_NOD - 0.1:
        n["face"], n["look"] = "awe", (-0.4, -1)
        return n
    if t < T_STEP0:
        n["face"], n["look"] = "frown", (-1, 0)
        p = seg(t, T_NOD, T_NOD + 0.15)
        n["y"] += 14 * math.sin(math.pi * p)
        return n
    if t < T_STEP1:
        p = seg(t, T_STEP0, T_STEP1)
        n["x"] = lerp(NX0 + 40, 685, eio(p))
        n["y"] = NY0 - 26 * abs(math.sin(p * math.pi * 2))
        n["face"], n["look"] = "frown", (-1, -0.3)
        return n
    n["x"] = 685 + (sh(t) if t < T_SNAP else 0)
    if 9.95 < t < 11.6:
        n["y"] = NY0 - 10 * abs(math.sin((t - 9.95) * 9 + 0.6))
    if t < T_CATCH:
        n["hands"] = [(c["x"] + 30, c["y"] + 30), (c["x"] + 22, c["y"] + 62)]
        n["face"], n["look"] = ("strain", (0, 0)) if t < T_LIFT1 else ("awe", (-0.2, -1))
        return n
    if t < T_LOOK:
        n["hands"] = [(c["x"] + 30, c["y"] + 30), (c["x"] + 22, c["y"] + 62)]
        n["face"], n["look"] = ("jaw", (-0.6, -1)) if t < 12.6 else ("jaw", (-0.8, 1))
        return n
    if t < T_SNAP:
        n["hands"] = [(c["x"] + 30, c["y"] + 30), (c["x"] + 22, c["y"] + 62)]
        n["face"], n["look"] = "frown", (-1, 0)
        if t > T_LOWER:
            n["face"], n["look"] = "sly", (-1, 0.4)
        return n
    p = eout(seg(t, T_SNAP, T_SNAP + 0.3))
    hx, hy = lerp(CX + 22, n["x"] + 18, p), lerp(1290, n["y"] + 96, p)
    n["hands"] = [(hx, hy), None] if bite_amt(t, 0.12) < 0.75 else [None, None]
    n["halfcone"] = (lerp(CX + 6, n["x"] - 28, p), lerp(1236, n["y"] + 40, p), lerp(0, -40, p))
    if t < BITES[0] - 0.05:
        n["face"], n["look"] = "frown", (-1, 0.4)
    elif t < T_END:
        n["face"] = "munch"
    else:
        n["face"] = "joy"
    return n


def bite_amt(t, offset=0.0):
    b = 0.0
    for k, tb in enumerate(BITES):
        b += 0.27 * eout(seg(t, tb + offset, tb + offset + 0.08))
    return b


# ---------------------------------------------------------------- dog
def dog_state(t):
    if t < T_DOUT:
        ears = eback(seg(t, T_DWAKE, T_DWAKE + 0.25)) if t > T_DWAKE else 0.0
        eyes = "open" if t > T_DWAKE else "closed"
        x, y = DOG_LIE
        if t > T_DWAKE + 0.1:
            y += -3 * abs(math.sin(t * 30))
        return dict(x=x, y=y, pose="lie", eyes=eyes, mouth="smile", tail=0, ears=ears, sq=1.0, front=t >= T_DWAKE)
    if t < T_DJ:
        p = seg(t, T_DOUT, T_DOUT + 0.35)
        y = lerp(DOG_SIT[1] + 14, DOG_SIT[1], eback(p))
        sq = 1.0
        if t > T_DCROUCH:
            sq = 1 - 0.2 * eout(seg(t, T_DCROUCH, T_DJ))
            y += 18 * (1 - sq) / 0.2
        return dict(x=lerp(DOG_LIE[0] - 60, DOG_SIT[0], eio(p)), y=y, pose="sit", eyes="up", mouth="smile", tail=25 * math.sin(t * 22), ears=0.6, sq=sq, front=True)
    if t < T_CATCH:
        p = eout(seg(t, T_DJ, T_CATCH))
        return dict(x=lerp(540, 548, p), y=lerp(DOG_SIT[1], 1194, p), pose="jump", eyes="up", mouth="open", tail=30, ears=0.9, sq=1.0, front=True)
    if t < T_DLAND:
        p = seg(t, T_CATCH, T_DLAND)
        return dict(x=lerp(548, 540, p), y=lerp(1194, DOG_SIT[1], ein(p)), pose="jump", eyes="closed", mouth="full" if t < T_GULP else "smile",
                    tail=30 * math.sin(t * 30), ears=lerp(0.9, -0.4, p), sq=1.0, front=True)
    sq = 1 - 0.22 * math.sin(math.pi * seg(t, T_DLAND, T_DLAND + 0.2)) if t < T_DLAND + 0.2 else 1.0
    mouth = "lick" if t < T_BURP else "smile"
    if T_BURP <= t < T_BURP + 0.35:
        mouth = "open"
    eyes = "closed" if t < 13.0 or (T_BURP <= t < T_BURP + 0.4) else "open"
    return dict(x=DOG_SIT[0], y=DOG_SIT[1], pose="sit", eyes=eyes, mouth=mouth, tail=30 * math.sin(t * 24), ears=0.2, sq=sq, front=True)


DOG_S = 1.22


def draw_dog(t):
    d = dog_state(t)
    k = DOG_S if d["front"] else 1.1
    gy = GROUND - 4
    return (f'<g transform="translate({d["x"]:.1f} {gy}) scale({k}) translate({-d["x"]:.1f} {-gy})">'
            + dog_svg(d["x"], d["y"], d["pose"], t, d["eyes"], d["mouth"], d["tail"], d["ears"], d["sq"]) + '</g>')


# ---------------------------------------------------------------- characters
def draw_grumpo(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    ex = g["ex"] if g["face"] is None else "none"
    o = [grumpo(ctx, x, y, GS, ex, 0.0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t)]
    if g["face"] in ("glee", "glee2"):
        o.append(g_glee(x, y, GS, rot, g["sx"], g["sy"], t, g["face"] == "glee2"))
    elif g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    if g["tongue"] > 0.01:
        p = g["tongue"]
        wig = 6 * math.sin(t * 30) * p
        mx, my = x + 4, y + 80 * GS
        ex_, ey_ = x + 100 + wig, y + 40 - 196 * p
        c1x, c1y = x + 210 * p + 20, y + 110
        d = f"M{mx:.1f} {my:.1f} Q {c1x:.1f} {c1y:.1f} {ex_:.1f} {ey_:.1f}"
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="34" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="#ff6f8a" stroke-width="24" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="#d8435e" stroke-width="4" stroke-linecap="round" opacity="0.7"/>')
    return "".join(o)


def draw_nibbo(ctx, n, t):
    x, y, rot, r = n["x"], n["y"], n["rot"], n["r"]
    ex = n["ex"] if n["face"] is None else "none"
    o = [nibbo(ctx, x, y, r, ex, rot=rot, sx=n["sx"], sy=n["sy"])]
    if n["face"]:
        o.append(n_face(x, y, r, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    return "".join(o)


# ---------------------------------------------------------------- camera
def _ck(x, z, gy=1565):
    return (x, gy - 600 / z, z)


CK = [(0.0, _ck(540, 1.36)), (1.7, _ck(540, 1.36)), (2.4, _ck(500, 1.4)), (3.8, _ck(505, 1.38)),
      (4.4, _ck(520, 1.3)), (5.1, _ck(585, 1.22)), (5.9, _ck(590, 1.22)), (6.6, _ck(620, 1.2)),
      (7.3, _ck(600, 1.18)), (7.9, _ck(565, 1.25)), (8.6, _ck(560, 1.3)), (9.6, _ck(540, 1.32)),
      (11.5, _ck(540, 1.3)), (12.6, _ck(540, 1.4)), (14.0, _ck(540, 1.5)), (17.0, _ck(540, 1.56))]
SHAKES = [(T_POP, 6, 0.2), (T_HEAD, 6, 0.2), (T_NJ1, 12, 0.3), (T_UMB, 4, 0.15), (T_STOMP, 20, 0.4), (T_MEET, 22, 0.4),
          (T_GL, 10, 0.25), (T_CATCH, 5, 0.15), (T_DLAND, 4, 0.12), (T_SNAP, 5, 0.15)]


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
    c = cone_state(t)
    sc = scoop_state(t)
    d = dog_state(t)
    L_ = [park()]
    L_.append(umbrella(t))
    L_.append(cart_wheels(t))
    if not d["front"]:
        L_.append(draw_dog(t))
    L_.append(holder_back(t))
    in_holder = T_POP <= t < T_LIFT0
    if in_holder:
        L_.append(cone_svg(c["x"], c["y"], c["rot"]))
    L_.append(cart_body(t))
    L_.append(holder_front(t))
    # shadows
    L_.append(shadow(g["x"], GROUND - 8, 125, cl(1 - (GROUND - g["y"] - GR) / 600, 0.25, 1)))
    L_.append(shadow(n["x"], GROUND - 8, 105, cl(1 - (GROUND - n["y"] - NR) / 600, 0.25, 1)))
    # falling scoop shadow
    if 9.85 <= t < T_CATCH:
        k = eio(seg(t, 9.85, T_CATCH))
        sx_ = kf(t, SH_X)[0]
        L_.append(f'<ellipse cx="{sx_:.1f}" cy="{GROUND+4}" rx="{14+46*k:.1f}" ry="{5+12*k:.1f}" fill="#1a1028" opacity="{0.15+0.3*k:.2f}"/>')
    # scoop behind characters when on umbrella (drawn with umbrella layer order: after umbrella)
    sc_svg = scoop_svg(sc["x"], sc["y"], sc["rot"], 1.0, sc["sq"]) if sc["vis"] else ""
    # characters
    L_.append(arms_only(g["x"], g["y"], GR * max(g["sx"], g["sy"]), g["hands"], INK, 12))
    L_.append(draw_grumpo(ctx, g, t))
    L_.append(arms_only(n["x"], n["y"], n["r"] * max(n["sx"], n["sy"]), n["hands"], NS, 9))
    L_.append(draw_nibbo(ctx, n, t))
    if d["front"]:
        L_.append(draw_dog(t))
    # held cone in front of the characters (lifted together)
    if c["mode"] == "full" and not in_holder:
        L_.append(cone_svg(c["x"], c["y"], c["rot"]))
    if c["mode"] == "split":
        if "halfcone" in g:
            hx, hy, hr = g["halfcone"]
            L_.append(cone_svg(hx, hy, hr, "L", bite_amt(t), lerp(1.0, 1.45, seg(t, T_SNAP, T_SNAP + 0.3))))
        if "halfcone" in n:
            hx, hy, hr = n["halfcone"]
            L_.append(cone_svg(hx, hy, hr, "R", bite_amt(t, 0.12), lerp(1.0, 1.45, seg(t, T_SNAP, T_SNAP + 0.3))))
    L_.append(sc_svg)
    L_.append(hands_only(g["hands"], GFILL, 16))
    L_.append(hands_only(n["hands"], NB, 14))

    FX = []
    if t < T_POP:
        FX.append(sweat(g["x"] - 70, g["y"] - GR + 10, t, -1))
        FX.append(sweat(n["x"] + 60, n["y"] - NR + 6, t + 0.4, 1))
    FX.append(impact(CX, TUG_Y - 30, seg(t, T_POP, T_POP + 0.25)))
    gb = g_base(T_HEAD)
    FX.append(splat_drops(gb[0], gb[1] - GR - 20, seg(t, T_HEAD, T_HEAD + 0.5)))
    FX.append(symbol(n["x"] + 10, NY0 - NR - 60, "!", seg(t, T_IDEA, T_IDEA + 0.45), "#ffb020"))
    FX.append(impact(GX0 - 20, GY0 - GR - 30, seg(t, T_NJ1, T_NJ1 + 0.3)))
    FX.append(splat_drops(GX0 - 20, GY0 - GR - 40, seg(t, T_NJ1, T_NJ1 + 0.5), 8, 140))
    FX.append(speed_lines(sc["x"] - 40, sc["y"] + 40, -60, 0.9 if T_L2 < t < T_UMB - 0.15 else 0))
    FX.append(splat_drops(UX, UAPEX - 30, seg(t, T_UMB, T_UMB + 0.45), 6, 90, 0.8))
    FX.append(speed_lines(n["x"] + 50, n["y"] - 40, 200, 0.85 if T_BUCK < t < T_BUCK + 0.3 else 0))
    # stomp
    FX.append(impact(GX0 - 26, GROUND - 10, seg(t, T_STOMP, T_STOMP + 0.3)))
    FX.append(dust(GX0 - 26, GROUND - 6, seg(t, T_STOMP, T_STOMP + 0.6), 1.0))
    FX.append(speed_lines(g["x"] - 80, g["y"], 0, 0.9 if T_DIVE + 0.05 < t < T_MEET else 0))
    # meet
    FX.append(impact(MEET[0], MEET[1] + 30, seg(t, T_MEET, T_MEET + 0.35)))
    if T_MEET < t < T_UP1:
        p = seg(t, T_MEET, T_UP1)
        for k in range(5):
            FX.append(f'<line x1="{MEET[0]-40+k*20}" y1="{sc["y"]+60+k%2*30:.1f}" x2="{MEET[0]-40+k*20}" y2="{sc["y"]+220+k%2*60:.1f}" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity="{0.9*(1-p):.2f}"/>')
    FX.append(dust(GX0 + 10, GROUND - 6, seg(t, T_GL, T_GL + 0.5), 0.8))
    FX.append(dust(NX0 + 40, GROUND - 6, seg(t, T_NL, T_NL + 0.5), 0.7))
    if g["face"] == "dizzy":
        for k in range(3):
            a = t * 6 + k * 2.1
            FX.append(star_twinkle(g["x"] + 80 * math.cos(a), g["y"] - GR - 10 + 16 * math.sin(a), 0.5))
    if n["ex"] == "dizzy":
        for k in range(3):
            a = -t * 6 + k * 2.1
            FX.append(star_twinkle(n["x"] + 70 * math.cos(a), n["y"] - NR - 6 + 14 * math.sin(a), 0.5))
    FX.append(star_twinkle(MEET[0] - 10, 880, seg(t, 8.2, 8.75)))
    # dog wakes
    FX.append(symbol(DOG_LIE[0] - 80, DOG_LIE[1] - 90, "!", seg(t, T_DWAKE, T_DWAKE + 0.45), "#ffb020"))
    if t < T_DWAKE:
        q = (t * 0.7) % 1
        FX.append(f'<circle cx="{DOG_LIE[0]-112:.1f}" cy="{DOG_LIE[1]-20:.1f}" r="{4+12*math.sin(math.pi*q):.1f}" fill="#dff4ff" stroke="{OL}" stroke-width="2.5" opacity="0.85"/>')
    # catch
    FX.append(impact(548, 1088, seg(t, T_CATCH, T_CATCH + 0.3), "#ffd6e4"))
    FX.append(symbol(g["x"] + 10, g["y"] - GR - 70, "!", seg(t, T_CATCH + 0.05, T_CATCH + 0.5)))
    FX.append(symbol(n["x"] - 10, n["y"] - NR - 70, "!", seg(t, T_CATCH + 0.1, T_CATCH + 0.55)))
    for k in range(3):
        p = seg(t, 12.75 + k * 0.25, 13.75 + k * 0.25)
        if 0 < p < 1:
            FX.append(heart(DOG_SIT[0] - 40 + k * 40 + 10 * math.sin(p * 8), DOG_SIT[1] - 120 - 110 * p, 1.0 + 0.3 * p, 1 - p))
    p = seg(t, T_BURP, T_BURP + 0.7)
    if 0 < p < 1:
        FX.append(f'<circle cx="{DOG_SIT[0]+10:.1f}" cy="{DOG_SIT[1]-50-60*p:.1f}" r="{10+26*p:.1f}" fill="#ffd6e4" stroke="{OL}" stroke-width="3" opacity="{1-p:.2f}"/>')
    # snap crumbs
    if T_SNAP <= t < T_SNAP + 0.5:
        p = seg(t, T_SNAP, T_SNAP + 0.5)
        for k in range(7):
            a = math.radians(-150 + k * 20)
            FX.append(f'<rect x="{CX + 120*p*math.cos(a):.1f}" y="{1270 + 120*p*math.sin(a) + 160*p*p:.1f}" width="9" height="9" fill="#e8b062" stroke="{OL}" stroke-width="2" opacity="{1-p:.2f}" transform="rotate({k*40+p*300:.0f} {CX + 120*p*math.cos(a):.1f} {1270 + 120*p*math.sin(a) + 160*p*p:.1f})"/>')
    for tb in BITES:
        for who, off in ((g, 0.0), (n, 0.12)):
            p = seg(t, tb + off, tb + off + 0.45)
            if 0 < p < 1 and "halfcone" in who:
                hx, hy, _ = who["halfcone"]
                for k in range(4):
                    FX.append(f'<circle cx="{hx - 20 + k*14:.1f}" cy="{hy + 10 + 140*p*p + k*6:.1f}" r="4.5" fill="#e8b062" stroke="{OL}" stroke-width="2" opacity="{1-p:.2f}"/>')
    L_ += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L_)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "The last ice cream", "SCOOP WAR!"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "tweet", 0.3, 1.0); sfx(5.6, "tweet", 0.2, 1.2); sfx(15.5, "tweet", 0.25, 1.1)
    # tug
    sfx(0.0, "strain", 0.6, 1.0); sfx(0.02, "strain", 0.5, 1.5)
    for tt in (0.3, 0.6, 0.9, 1.2):
        sfx(tt, "squeak", 0.45, 1.2 + 0.1 * (tt * 3 % 2)); sfx(tt + 0.02, "scuffle", 0.25, 1.2)
    sfx(0.95, "grumble", 0.5, 1.0)
    sfx(T_BRACE, "strain", 0.7, 0.9)
    sfx(T_POP, "cork_pop", 1.0, 1.0); sfx(T_POP + 0.02, "boing", 0.5, 1.5); sfx(T_POP + 0.05, "whoosh", 0.6, 1.3)
    sfx(T_POP + 0.1, "gasp", 0.5, 1.4)
    sfx(T_HOLD, "tink", 0.5, 1.2)
    sfx(T_HEAD, "splat", 0.9, 1.1); sfx(T_HEAD + 0.02, "squish", 0.5, 1.3)
    sfx(T_HEAD + 0.25, "shine", 0.3, 1.4)
    # tongue
    sfx(T_TNG0, "stretch", 0.7, 1.2); sfx(T_TNG0 + 0.35, "lick", 0.5, 1.2); sfx(T_TNG0 + 0.6, "strain", 0.5, 1.3)
    sfx(T_TNG0 + 0.05, "laugh", 0.6, 1.25); sfx(T_TNG0 + 0.45, "laugh", 0.5, 1.35)
    sfx(T_TNG1 - 0.2, "slide_down", 0.25, 1.6)
    sfx(T_IDEA, "ding", 0.6, 1.4)
    sfx(T_NJ0, "boing", 0.8, 1.1); sfx(T_NJ0 + 0.05, "whoosh", 0.5, 1.2)
    sfx(T_NJ1, "squish", 0.9, 0.9); sfx(T_NJ1 + 0.01, "bonk", 0.6, 1.1); sfx(T_NJ1 + 0.02, "splat", 0.6, 1.3)
    sfx(T_L2, "boing", 0.9, 0.8); sfx(T_L2 + 0.03, "zoom", 0.6, 1.3)
    sfx(T_BUCK, "boing", 0.7, 1.3); sfx(T_BUCK + 0.03, "yelp", 0.5, 1.4); sfx(T_BUCK + 0.05, "whoosh", 0.6, 1.1)
    sfx(T_UMB, "splat", 0.7, 1.4); sfx(T_UMB + 0.02, "umbrella", 0.4, 1.2)
    sfx(T_NBACK, "thud", 0.8, 1.3); sfx(T_NBACK + 0.02, "squeak", 0.3, 1.6)
    sfx(T_NBACK + 0.35, "gasp", 0.4, 1.5)
    # stomp
    sfx(T_HOP0, "hop", 0.6, 0.9); sfx(T_HOP0 + 0.05, "strain", 0.4, 1.0)
    sfx(T_STOMP, "thud", 1.2, 0.7); sfx(T_STOMP + 0.01, "rumble", 0.7, 1.0); sfx(T_STOMP + 0.03, "clatter", 0.6, 1.0)
    sfx(T_STOMP + 0.05, "creak", 0.5, 1.1); sfx(T_STOMP + 0.08, "metal_crash", 0.3, 1.3)
    sfx(T_SL0, "slide_down", 0.5, 1.3); sfx(T_SL0 + 0.25, "gasp", 0.6, 0.85)
    sfx(T_SL0 + 0.2, "cheer", 0.3, 1.5)
    sfx(T_DIVE, "zoom", 0.8, 0.95); sfx(T_NJ2, "boing", 0.6, 1.2)
    # meet
    sfx(T_MEET, "boing", 1.2, 0.7); sfx(T_MEET + 0.01, "bonk", 0.8, 0.8); sfx(T_MEET + 0.02, "squish", 0.7, 0.9)
    sfx(T_MEET + 0.06, "slide_up", 0.8, 1.0); sfx(T_MEET + 0.04, "blast", 0.35, 1.4)
    sfx(T_MEET + 0.1, "whoosh", 0.7, 0.9)
    sfx(T_NL, "thud", 0.8, 1.3); sfx(T_GL, "thud", 1.0, 0.9)
    sfx(T_GL + 0.1, "wobble", 0.4, 1.1)
    sfx(8.2, "tink", 0.6, 1.8); sfx(8.22, "shine", 0.4, 1.6)
    sfx(T_NOD, "blip", 0.4, 1.2); sfx(T_NOD + 0.03, "blip", 0.35, 0.9)
    for k in range(4):
        sfx(T_STEP0 + 0.05 + k * 0.1, "tiptoe", 0.4, 1.2)
    sfx(T_LIFT0, "rise", 0.4, 1.3)
    # falling whistle + shuffle
    sfx(9.85, "fall_whistle", 0.55, 1.0); sfx(10.65, "fall_whistle", 0.45, 0.9)
    for k, tt in enumerate((10.0, 10.15, 10.3, 10.45, 10.6, 10.75, 10.9, 11.05, 11.2)):
        sfx(tt, "tiptoe", 0.35, 1.1 + 0.1 * (k % 2))
    # dog
    sfx(T_DWAKE, "sniff", 0.7, 1.0); sfx(T_DWAKE + 0.05, "blip", 0.4, 1.6)
    sfx(T_DOUT, "hop", 0.4, 1.6); sfx(T_DOUT + 0.2, "bark", 0.6, 1.1)
    sfx(11.2, "sniff", 0.5, 1.1)
    sfx(T_DJ, "boing", 0.9, 1.4); sfx(T_DJ + 0.02, "whoosh", 0.5, 1.5)
    sfx(T_CATCH, "chomp", 1.0, 1.0); sfx(T_CATCH + 0.02, "squish", 0.4, 1.4)
    sfx(T_CATCH + 0.08, "gasp", 0.7, 1.0)
    sfx(T_GULP, "gulp", 0.9, 1.2)
    sfx(T_DLAND, "thud", 0.5, 1.6); sfx(T_DLAND + 0.15, "lick", 0.6, 1.4); sfx(T_DLAND + 0.65, "lick", 0.5, 1.5)
    sfx(12.85, "xylo", 0.35, 1.3)
    sfx(T_BURP, "burp", 0.8, 1.6)
    sfx(13.7, "bark", 0.6, 1.2); sfx(13.95, "bark", 0.5, 1.3)
    sfx(T_LOOK, "blip", 0.3, 1.0)
    # snap + munch
    sfx(T_SNAP, "cone_snap", 1.0, 1.0); sfx(T_SNAP + 0.01, "snap", 0.5, 1.4)
    for tb in BITES:
        sfx(tb, "crunch", 0.8, 1.0); sfx(tb + 0.12, "crunch", 0.6, 1.25)
        sfx(tb + 0.15, "munch", 0.4, 1.1)
    sfx(T_END, "cool", 0.35, 1.1); sfx(T_END + 0.1, "bark", 0.5, 1.25)
    sfx(16.5, "shine", 0.35, 1.3)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
