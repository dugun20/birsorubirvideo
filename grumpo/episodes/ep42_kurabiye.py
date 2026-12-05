"""Grumpo & Nibbo — Episode 42: The Last Cookie, Perfectly Even (bakery counter, 60 fps).

Bakery after closing, front view: peach striped wall, wood wainscot, empty wicker baskets on the shelf,
a chalkboard (bread + croissant crossed out = sold out), a 9 o'clock wall clock, a pendant lamp. On the
butcher-block counter stands an old brass balance scale; in front of it a plate with ONE cookie.
The counter front is an EMPTY glass display case (doilies + crumbs).
'1 thing, 2 people'. Structure M (loop: every bite tips the scale, the other one 'evens it out' with a bite;
one detail changes each round — the cookie shrinks, cheeks grow, pace doubles) + counter (COOKIE 100%→0%).
Ending: both lose (they ate it all being 'fair', then bonk heads over the crumbs and fly off the counter).
  0. Both slap a hand on the last cookie at the same time. Lightning glare. Tug-of-war → SNAP: Grumpo gets
     the big piece, Nibbo the small one.
  1. Nibbo points at the scale. Pieces go on the pans: CLUNK, Grumpo's side drops.
  2. Grumpo rolls his eyes and bites HIS piece to even it… too much — now Nibbo's side is heavier.
     So he bites NIBBO's piece. Nibbo's jaw drops; Nibbo bites Grumpo's piece.
  3. Speed round: alternating bites, the scale see-saws faster, cheeks balloon (chipmunks), counter plunges.
  4. Two tiny crumbs: the scale wobbles… settles perfectly level. DING. Proud nod, GULP.
  5. 'Cheers' with the crumbs → they crumble into dust. The dust drifts into the right pan, it dips a hair.
     Both dive to lick it → BONK, both fly off the counter. Crash, crash. The scale settles level. DING.
  6. They climb up at the counter edge, dizzy with bumps, see each other → lightning glare again.
Hook: "Split the last cookie" / "PERFECTLY EVEN?". Counter: "COOKIE 100%" → "COOKIE 0%".
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 15.4
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
GSHADE = "#6a41ba"
NB, NS = "#ffd23c", "#3d2a12"

CT = 1500.0                     # counter top contact line (characters stand here)
CF = 1530.0                     # counter front edge
GHOME = (282.0, CT - GR)
NHOME = (816.0, CT - NR)
# scale
PX, PY = 545.0, 1205.0          # beam pivot
BL = 128.0                      # half beam length
HANG = 205.0                    # chain length (end -> pan rim)
RC = 80.0                       # whole cookie radius
PLATE = (545.0, CF - 4)
CHEERS = (545.0, 1300.0)

# ---------------------------------------------------------------- times
T_SLAP = 0.30
T_ZAP0, T_ZAP1 = 0.42, 1.02
T_TUG0, T_SNAP = 1.05, 1.45
T_SMUG = 1.62
T_COMPARE = 1.80
T_FROWN = 1.98
T_IDEA = 2.08
T_POINT0, T_POINT1 = 2.10, 2.40
T_PLB0, T_PLB = 2.40, 2.60       # nibbo places B
T_PLA0, T_PLA = 2.62, 2.85       # grumpo places A (clunk)
T_GLARE = 3.02
T_ROLL = 3.25
T_SIGH = 3.45
# bites: (chomp time, who, piece)
BITES = [(3.95, "G", "A"), (4.95, "G", "B"), (5.65, "N", "A"),
         (6.35, "G", "B"), (6.70, "N", "A"), (7.00, "G", "B"), (7.28, "N", "A"), (7.52, "G", "B"), (7.74, "N", "A")]
FRAC = {"A": [(0, 0.68), (3.95, 0.26), (5.65, 0.11), (6.70, 0.045), (7.28, 0.02), (7.74, 0.012)],
        "B": [(0, 0.32), (4.95, 0.14), (6.35, 0.06), (7.00, 0.03), (7.52, 0.012)]}
T_OOPS = 4.25
T_SCHEME = 4.42
T_JAW = 5.02
T_NANGRY = 5.28
T_GSHOCK = 5.72
T_DING1 = 8.80
T_NOD0, T_NOD1 = 8.95, 9.30
T_GULP = 9.42
T_REACH0, T_PICK = 9.62, 9.95
T_CLINK = 10.45
T_DUSTFALL0, T_DUSTFALL1 = 10.55, 11.12
T_DIP = 11.15
T_SLY = 11.40
T_DIVE0, T_BONK = 11.72, 11.95
T_FLY1 = 12.45
T_CRASHG, T_CRASHN = 12.52, 12.66
T_DING2 = 13.35
T_GPEEK0, T_GPEEK1 = 13.45, 13.85
T_NPEEK0, T_NPEEK1 = 13.58, 13.98
T_WAKE = 14.30
T_ZAP2 = 14.45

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


def kf(t, keys, ease=eio):
    """keys: [(t, value_tuple)] -> interpolated tuple."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = ease(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.65" stop-color="#1a1028" stop-opacity="0"/><stop offset="1" stop-color="#1a1028" stop-opacity="0.30"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f9dcc6"/><stop offset="1" stop-color="#f3c9ad"/></linearGradient>'
    '<pattern id="stripes" width="64" height="64" patternUnits="userSpaceOnUse"><rect width="64" height="64" fill="url(#wallg)"/>'
    '<rect x="0" width="22" height="64" fill="#f6d1b8"/><circle cx="43" cy="18" r="3" fill="#fbe8da"/><circle cx="43" cy="50" r="3" fill="#fbe8da"/></pattern>'
    '<linearGradient id="brass" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b9821f"/><stop offset="0.35" stop-color="#f6cf62"/><stop offset="0.6" stop-color="#e3ac35"/><stop offset="1" stop-color="#a8741a"/></linearGradient>'
    '<linearGradient id="brassv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8d673"/><stop offset="0.5" stop-color="#e3ac35"/><stop offset="1" stop-color="#a8741a"/></linearGradient>'
    '<radialGradient id="lampglow" cx="0.5" cy="0" r="1"><stop offset="0" stop-color="#fff3c4" stop-opacity="0.55"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6f7fb" stop-opacity="0.92"/><stop offset="1" stop-color="#bfe3ec" stop-opacity="0.92"/></linearGradient>'
    '<linearGradient id="block" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8b47a"/><stop offset="1" stop-color="#cf9358"/></linearGradient>'
)


# ---------------------------------------------------------------- faces (custom)
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), cheek=0.0):
    ink = INK
    base = GFILL
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    eyes = (f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
            f'<circle cx="{-34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/>')
    brows_angry = f'<path d="M-76 -36 L -20 -6 M76 -36 L 20 -6" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    if kind == "strain":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 + brows_angry +
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "chomp":
        o.append(eyes + brows_angry +
                 f'<path d="M-46 50 Q 0 40 46 50 Q 44 118 0 118 Q -44 118 -46 50Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 '<path d="M-36 52 l8 14 l8 -14 l8 14 l8 -14 l8 14 l8 -14 l8 14 l8 -14" fill="#fff" stroke="#221c2e" stroke-width="3" stroke-linejoin="round"/>'
                 '<path d="M-22 104 q22 -14 44 0 q-6 10 -22 10 q-16 0 -22 -10z" fill="#ff7a8a"/>')
    elif kind in ("chew", "chew_angry", "chew_happy", "chew_look"):
        w = math.sin(t * 34)
        if kind == "chew_happy":
            o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>' + brows_flat)
        else:
            o.append(eyes + (brows_angry if kind == "chew_angry" else brows_flat))
        mw = 26 + 6 * w
        o.append(f'<path d="M{-mw:.1f} 74 q{mw/2:.1f} {-8-6*w:.1f} {mw:.1f} 0 t{mw:.1f} 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
        # crumbs on the lips
        if cheek > 0.2:
            o.append(f'<circle cx="{30+4*w:.1f}" cy="86" r="5" fill="#c98a3c" stroke="{OL}" stroke-width="2"/><circle cx="-22" cy="88" r="4" fill="#5a2e14"/>')
    elif kind == "roll":
        o.append(f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-38 + 8*math.sin(t*9):.1f}" cy="4" r="9" fill="{ink}"/><circle cx="{38 + 8*math.sin(t*9):.1f}" cy="4" r="9" fill="{ink}"/>'
                 f'<path d="M-60 26 h44 v20 h-44z M16 26 h44 v20 h-44z" fill="{base}"/>'
                 f'<path d="M-58 26 h40 M18 26 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-72 -40 Q -44 -56 -16 -44 M72 -40 Q 44 -56 16 -44" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 76 h60" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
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
    elif kind == "tongue":
        o.append(eyes + f'<path d="M-72 -38 Q -44 -50 -16 -40 M72 -38 Q 44 -50 16 -40" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-34 58 Q 0 74 34 58 Q 30 92 0 92 Q -30 92 -34 58Z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M-18 74 Q -20 122 0 124 Q 20 122 18 74Z" fill="#ff7a8a" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/><path d="M0 84 v26" stroke="#d9465c" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0), cheek=0.0):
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
                 f'<path d="M-8 17 q8 -7 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "jaw":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="24" rx="9" ry="17" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "point":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 13 q8 -4 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "chomp":
        o.append(eyes + cheeks + det_b + f'<path d="M-15 8 Q 0 4 15 8 Q 14 34 0 34 Q -14 34 -15 8Z" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 '<path d="M-11 9 l3 5 l3 -5 l3 5 l3 -5 l3 5 l3 -5" fill="#fff" stroke="#2a1a10" stroke-width="1.2"/>')
    elif kind in ("chew", "chew_angry", "chew_happy", "chew_sly"):
        w = math.sin(t * 36 + 1.3)
        if kind == "chew_happy":
            o.append(cheeks + closed)
        elif kind == "chew_sly":
            o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                     f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
        else:
            o.append(eyes + cheeks + (det_b if kind == "chew_angry" else ""))
        mw = 8 + 2 * w
        o.append(f'<path d="M{-mw:.1f} 14 q{mw/2:.1f} {-3-2*w:.1f} {mw:.1f} 0 t{mw:.1f} 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
        if cheek > 0.2:
            o.append(f'<circle cx="{10+2*w:.1f}" cy="19" r="2.2" fill="#c98a3c"/><circle cx="-9" cy="20" r="1.8" fill="#5a2e14"/>')
    elif kind == "tongue":
        o.append(eyes + cheeks + f'<path d="M-24 -18 l12 -4 M24 -18 l-12 -4" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-11 8 Q 0 13 11 8 Q 10 18 0 18 Q -10 18 -11 8Z" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 f'<path d="M-6 13 Q -7 32 0 33 Q 7 32 6 13Z" fill="#ff7a8a" stroke="{d}" stroke-width="2.5"/>')
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def pouches(x, y, R, rot, sx, sy, a, fill, shade, st, sw):
    """puffed cheeks, drawn BEHIND the body so only the bulge outside the circle shows."""
    if a <= 0.01:
        return ""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">']
    for side in (-1, 1):
        cx = side * R * (0.62 + 0.12 * a)
        cy = R * 0.36
        rx = R * (0.30 + 0.22 * a)
        ry = R * (0.27 + 0.17 * a)
        o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>'
                 f'<ellipse cx="{cx + side*rx*0.25:.1f}" cy="{cy + ry*0.35:.1f}" rx="{rx*0.6:.1f}" ry="{ry*0.45:.1f}" fill="{shade}" opacity="0.6"/>')
    o.append('</g>')
    return "".join(o)


def pouch_hl(x, y, R, rot, sx, sy, a, fill="#9466e0", st=OL, sw=5):
    """front puffed cheeks (chipmunk), drawn over the body, under the face."""
    if a <= 0.05:
        return ""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">']
    for side in (-1, 1):
        cx = side * R * (0.64 + 0.05 * a)
        cy = R * 0.52
        rx = R * (0.12 + 0.19 * a)
        ry = R * (0.10 + 0.15 * a)
        o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>'
                 f'<ellipse cx="{cx - side*rx*0.2:.1f}" cy="{cy - ry*0.45:.1f}" rx="{rx*0.32:.1f}" ry="{ry*0.18:.1f}" fill="#ffffff" opacity="0.6"/>')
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


def crumbs_burst(x, y, p, n=7, spread=90, seed=1, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        v = rnd.uniform(0.5, 1.0) * spread
        r = rnd.uniform(4, 8) * s
        cx = x + math.cos(a) * v * p
        cy = y + math.sin(a) * v * p * 0.7 + 160 * p * p
        col = "#c98a3c" if k % 3 else "#5a2e14"
        o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{col}" stroke="{OL}" stroke-width="2" opacity="{1 - p*p:.2f}"/>')
    return "".join(o)


def lightning(x0, y0, x1, y1, t, op):
    if op <= 0:
        return ""
    rnd = random.Random(int(t * 30))
    pts = []
    n = 7
    for k in range(n + 1):
        p = k / n
        j = 0 if k in (0, n) else rnd.uniform(-22, 22)
        pts.append(f"{lerp(x0, x1, p):.1f},{lerp(y0, y1, p) + j:.1f}")
    pl = " ".join(pts)
    return (f'<g opacity="{op:.2f}"><polyline points="{pl}" fill="none" stroke="#ff9a20" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pl}" fill="none" stroke="#fff6a8" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/></g>')


# ---------------------------------------------------------------- cookie
CHIPS = [(-0.45, -0.35, 0.13), (0.2, -0.5, 0.11), (0.5, 0.05, 0.12), (-0.1, 0.1, 0.14), (-0.55, 0.35, 0.1), (0.25, 0.5, 0.12), (0.05, -0.15, 0.08)]


def cookie_svg(ctx, x, y, r, rot=0.0, brk=0, notches=(), sx=1.0, sy=1.0, crack=0.0):
    """upright cookie. brk: +1 broken edge on the right, -1 on the left, 0 whole. notches: list of sides (+1/-1) for bite marks."""
    if r <= 0.5:
        return ""
    mid = ctx.uid("ck")
    m = [f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-200" y="-200" width="400" height="400"><rect x="-200" y="-200" width="400" height="400" fill="#000"/><circle r="{r:.1f}" fill="#fff"/>']
    if brk:
        zx = brk * r * 0.62
        pts = [f"{zx:.1f},{-r-5:.1f}"]
        for k in range(1, 6):
            yy = -r + 2 * r * k / 6
            pts.append(f"{zx + brk*(10 if k % 2 else -6)*r/60:.1f},{yy:.1f}")
        pts.append(f"{zx:.1f},{r+5:.1f}")
        pts.append(f"{brk*(r+20):.1f},{r+5:.1f}")
        pts.append(f"{brk*(r+20):.1f},{-r-5:.1f}")
        m.append(f'<polygon points="{" ".join(pts)}" fill="#000"/>')
    for k, side in enumerate(notches[-2:]):
        ang = math.radians(-60 + 25 * k) if side < 0 else math.radians(-120 - 25 * k)
        # side<0: bitten from the left -> notch on the left-top; side>0 -> right-top
        ang = math.radians(-150 + 30 * k) if side < 0 else math.radians(-30 - 30 * k)
        bx, by = r * math.cos(ang), r * math.sin(ang)
        br = r * 0.34
        for j, (dx, dy) in enumerate([(-0.6, 0.0), (0.0, 0.25), (0.6, 0.0)]):
            ca, sa = math.cos(ang + math.pi / 2), math.sin(ang + math.pi / 2)
            m.append(f'<circle cx="{bx + (dx*ca)*br*0.9:.1f}" cy="{by + (dx*sa)*br*0.9:.1f}" r="{br*0.62:.1f}" fill="#000"/>')
    m.append('</mask>')
    ctx.defs.append("".join(m))
    sw = max(2.5, min(6, r * 0.075))
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">']
    o.append(f'<g mask="url(#{mid})">'
             f'<circle r="{r+sw:.1f}" fill="{OL}"/>'
             f'<circle r="{r:.1f}" fill="#d99a4e"/><circle cx="{-r*0.12:.1f}" cy="{-r*0.12:.1f}" r="{r*0.86:.1f}" fill="#eab468"/>')
    for (cx, cy, cr) in CHIPS:
        o.append(f'<ellipse cx="{cx*r:.1f}" cy="{cy*r:.1f}" rx="{cr*r*1.1:.1f}" ry="{cr*r*0.9:.1f}" fill="#5a2e14"/>')
    o.append(f'<ellipse cx="{-r*0.35:.1f}" cy="{-r*0.5:.1f}" rx="{r*0.22:.1f}" ry="{r*0.08:.1f}" fill="#fff6d8" opacity="0.6" transform="rotate(-30 {-r*0.35:.1f} {-r*0.5:.1f})"/>')
    o.append('</g>')
    # outline ring drawn inside mask via thicker dark circle; re-stroke edge for crispness
    o.append(f'<g mask="url(#{mid})"><circle r="{r-sw*0.5:.1f}" fill="none" stroke="{OL}" stroke-width="{sw:.1f}"/></g>')
    if crack > 0:
        L = r * crack
        o.append(f'<path d="M0 {-L:.1f} l8 {L*0.3:.1f} l-10 {L*0.35:.1f} l9 {L*0.35:.1f} l-8 {L*0.35:.1f} l6 {L*0.3:.1f}" fill="none" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def frac(piece, t):
    f = FRAC[piece][0][1]
    for tt, v in FRAC[piece]:
        if t >= tt:
            f = v
    return f


def piece_r(piece, t):
    return max(10.0, RC * math.sqrt(frac(piece, t)) * 1.05)


def notches(piece, t):
    o = []
    for tc, who, pc in BITES:
        if pc == piece and t >= tc:
            o.append(-1 if who == "G" else 1)
    return o


def bite_pop(piece, t):
    for tc, who, pc in BITES:
        if pc == piece and 0 <= t - tc < 0.18:
            k = (t - tc) / 0.18
            return 1 + 0.18 * math.sin(math.pi * k)
    return 1.0


# ---------------------------------------------------------------- scale physics
TARGETS = [(0, 0.0), (T_PLB, 20.0), (T_PLA, -21.0), (3.95, 14.0), (4.95, -15.0), (5.65, 13.0), (6.35, -12.0), (6.70, 10.0),
           (7.00, -8.0), (7.28, 6.0), (7.52, -4.5), (7.74, 0.0), (T_DIP, 4.0), (T_BONK, 22.0), (T_BONK + 0.1, 0.0)]
_DT = 1 / 600.0
_TH = []


def _sim():
    th, v = 0.0, 0.0
    k, c = 170.0, 6.5
    n = int((DUR + 1) / _DT)
    ti = 0
    for i in range(n):
        t = i * _DT
        while ti + 1 < len(TARGETS) and t >= TARGETS[ti + 1][0]:
            ti += 1
        tg = TARGETS[ti][1]
        a = -k * (th - tg) - c * v
        v += a * _DT
        th += v * _DT
        th = max(-26.0, min(26.0, th))
        _TH.append(th)


_sim()


def theta(t):
    i = int(t / _DT)
    return _TH[max(0, min(len(_TH) - 1, i))]


def beam_end(side, th):
    a = math.radians(th)
    return PX + side * BL * math.cos(a), PY + side * BL * math.sin(a)


def pan_pos(side, t):
    ex, ey = beam_end(side, theta(t))
    return ex, ey + HANG


def piece_on_pan(piece, t):
    side = -1 if piece == "A" else 1
    px, py = pan_pos(side, t)
    r = piece_r(piece, t)
    return px, py - r * 0.78


# ---------------------------------------------------------------- world
def room(t):
    o = []
    o.append(f'<rect x="-900" y="-400" width="2900" height="{CT+400}" fill="url(#stripes)"/>')
    # upper shelf with empty baskets
    o.append(f'<rect x="-900" y="1006" width="2900" height="20" fill="#a86c3c" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-900" y="1026" width="2900" height="10" fill="#1a1028" opacity="0.12"/>')
    for bx in (-60, 160, 930, 1150):
        o.append(f'<path d="M{bx-80} 948 h160 l-16 58 h-128z" fill="#d9a35c" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M{bx-74} 966 h148 M{bx-68} 986 h136" stroke="#b07a3a" stroke-width="5"/>'
                 f'<path d="M{bx-50} 950 v54 M{bx} 950 v54 M{bx+50} 950 v54" stroke="#b07a3a" stroke-width="4"/>'
                 f'<ellipse cx="{bx}" cy="948" rx="80" ry="10" fill="#8a5a2a" stroke="{OL}" stroke-width="4"/>')
    # pendant lamp + glow cone
    o.append(f'<path d="M455 1004 L635 1004 L780 {CT} L310 {CT}Z" fill="url(#lampglow)"/>')
    o.append(f'<path d="M545 600 V940" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M475 1004 Q 475 940 545 936 Q 615 940 615 1004Z" fill="#2f8a7a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M492 990 Q 496 954 530 948" fill="none" stroke="#5fc0ae" stroke-width="6" stroke-linecap="round"/>'
             f'<ellipse cx="545" cy="1006" rx="34" ry="12" fill="#fff6c8" stroke="{OL}" stroke-width="4"/>')
    # wall clock (9 o'clock = closing time)
    cx, cy = 128, 1150
    o.append(f'<circle cx="{cx}" cy="{cy}" r="62" fill="#ffffff" stroke="{OL}" stroke-width="7"/><circle cx="{cx}" cy="{cy}" r="52" fill="none" stroke="#e8b08a" stroke-width="4"/>')
    for k in range(12):
        a = math.radians(k * 30)
        o.append(f'<line x1="{cx+44*math.cos(a):.1f}" y1="{cy+44*math.sin(a):.1f}" x2="{cx+50*math.cos(a):.1f}" y2="{cy+50*math.sin(a):.1f}" stroke="{OL}" stroke-width="4"/>')
    sa = math.radians(-90 + (t * 36) % 360)
    o.append(f'<path d="M{cx} {cy} h-30" stroke="{OL}" stroke-width="8" stroke-linecap="round"/><path d="M{cx} {cy} v-40" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
             f'<line x1="{cx}" y1="{cy}" x2="{cx+42*math.cos(sa):.1f}" y2="{cy+42*math.sin(sa):.1f}" stroke="#e8453a" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="6" fill="{OL}"/>')
    # chalkboard (sold-out icons)
    bx0, by0 = 870, 1086
    o.append(f'<rect x="{bx0}" y="{by0}" width="250" height="176" rx="10" fill="#a8743f" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{bx0+14}" y="{by0+14}" width="222" height="148" rx="4" fill="#2f4a3e"/>')
    ch = "#eef3ea"
    # bread loaf
    o.append(f'<path d="M{bx0+34} {by0+62} q0 -26 34 -26 q34 0 34 26 v14 h-68z" fill="none" stroke="{ch}" stroke-width="4"/>'
             f'<path d="M{bx0+52} {by0+44} l-6 12 M{bx0+70} {by0+42} l-6 12 M{bx0+88} {by0+44} l-6 12" stroke="{ch}" stroke-width="3"/>')
    # croissant
    o.append(f'<path d="M{bx0+140} {by0+70} q8 -34 40 -34 q32 0 40 34 q-16 -10 -40 -10 q-24 0 -40 10z" fill="none" stroke="{ch}" stroke-width="4"/>')
    # red chalk X over both
    o.append(f'<path d="M{bx0+30} {by0+30} l76 56 M{bx0+106} {by0+30} l-76 56 M{bx0+136} {by0+28} l90 56 M{bx0+226} {by0+28} l-90 56" stroke="#ff7a6a" stroke-width="5" stroke-linecap="round"/>')
    # cookie icon (not crossed) + tiny heart
    o.append(f'<circle cx="{bx0+125}" cy="{by0+124}" r="24" fill="none" stroke="{ch}" stroke-width="4"/>'
             f'<circle cx="{bx0+116}" cy="{by0+118}" r="4" fill="{ch}"/><circle cx="{bx0+133}" cy="{by0+128}" r="4" fill="{ch}"/><circle cx="{bx0+122}" cy="{by0+134}" r="3" fill="{ch}"/>'
             f'<path d="M{bx0+170} {by0+120} q6 -10 12 0 q6 -10 12 0 q0 10 -12 18 q-12 -8 -12 -18z" fill="#ff9aa8"/>')
    # wainscot
    o.append(f'<rect x="-900" y="1330" width="2900" height="{CT-1330}" fill="#c98d5e" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="-900" y="1322" width="2900" height="16" fill="#e2a874" stroke="{OL}" stroke-width="5"/>')
    for x in range(-880, 1900, 190):
        o.append(f'<rect x="{x}" y="1356" width="160" height="{CT-1376}" rx="6" fill="none" stroke="#a86c3c" stroke-width="5"/>')
    return "".join(o)


def counter_top():
    o = [f'<rect x="-900" y="{CT-10}" width="2900" height="{CF-CT+12}" fill="url(#block)" stroke="{OL}" stroke-width="6"/>',
         f'<path d="M-900 {CT+4} H2000" stroke="#f3c890" stroke-width="5"/>']
    for x in range(-880, 1900, 96):
        o.append(f'<path d="M{x} {CT-6} v{CF-CT+4}" stroke="#c4874e" stroke-width="3" opacity="0.7"/>')
    return "".join(o)


def counter_front():
    o = []
    o.append(f'<rect x="-900" y="{CF}" width="2900" height="26" fill="#9a6236" stroke="{OL}" stroke-width="6"/>')
    # display case
    y0, y1 = CF + 26, 2300
    o.append(f'<rect x="-900" y="{y0}" width="2900" height="{y1-y0}" fill="#8a5a34" stroke="{OL}" stroke-width="6"/>')
    gx0, gx1, gy0, gy1 = -60, 1140, y0 + 30, y1
    o.append(f'<rect x="{gx0}" y="{gy0}" width="{gx1-gx0}" height="{gy1-gy0}" rx="14" fill="#c99f72" stroke="{OL}" stroke-width="7"/>'
             f'<rect x="{gx0+8}" y="{gy0+8}" width="{gx1-gx0-16}" height="40" fill="#ffe6b0" opacity="0.5"/>')
    # empty shelves with doilies + crumbs
    for sy in (1700, 1900):
        o.append(f'<rect x="{gx0+10}" y="{sy}" width="{gx1-gx0-20}" height="14" fill="#e9ddc8" stroke="{OL}" stroke-width="4"/>')
        for k, dx in enumerate((90, 330, 570, 810, 1050)):
            x = gx0 + dx
            pts = []
            for j in range(24):
                a = math.radians(j * 15)
                rr = 74 if j % 2 == 0 else 66
                pts.append(f"{x + rr*math.cos(a):.1f},{sy - 4 + rr*0.22*math.sin(a):.1f}")
            o.append(f'<polygon points="{" ".join(pts)}" fill="#ffffff" stroke="#d8c6ae" stroke-width="3"/>'
                     f'<ellipse cx="{x}" cy="{sy-4}" rx="40" ry="8" fill="none" stroke="#e8dccb" stroke-width="3"/>')
            rnd = random.Random(k * 7 + sy)
            for c in range(3):
                o.append(f'<circle cx="{x + rnd.uniform(-40, 40):.1f}" cy="{sy - 6 + rnd.uniform(-4, 4):.1f}" r="{rnd.uniform(3, 5):.1f}" fill="#c98a3c"/>')
    # glass tint + reflections
    o.append(f'<rect x="{gx0}" y="{gy0}" width="{gx1-gx0}" height="{gy1-gy0}" rx="14" fill="url(#glass)" opacity="0.28"/>')
    for x in (60, 700):
        o.append(f'<path d="M{x} {gy0+20} l90 150 M{x+36} {gy0+20} l46 76" stroke="#ffffff" stroke-width="12" stroke-linecap="round" opacity="0.35"/>')
    return "".join(o)


def plate():
    x, y = PLATE
    return (f'<ellipse cx="{x}" cy="{y}" rx="112" ry="20" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="{x}" cy="{y-3}" rx="74" ry="11" fill="#eef4fb" stroke="#c7d2e0" stroke-width="3"/>'
            f'<path d="M{x-100} {y+4} q100 22 200 0" fill="none" stroke="#9fb3cc" stroke-width="4" opacity="0.8"/>')


def plate_crumbs(t):
    if t < T_SNAP:
        return ""
    x, y = PLATE
    return (f'<circle cx="{x-30}" cy="{y-8}" r="5" fill="#c98a3c" stroke="{OL}" stroke-width="2"/><circle cx="{x+22}" cy="{y-6}" r="4" fill="#5a2e14"/>'
            f'<circle cx="{x+46}" cy="{y-10}" r="4" fill="#c98a3c" stroke="{OL}" stroke-width="2"/>')


# ---------------------------------------------------------------- the scale
def scale_back(t):
    th = theta(t)
    o = []
    # base plinth
    o.append(shadow(PX, CT + 6, 150, 1.0))
    o.append(f'<path d="M{PX-120} {CT+8} L{PX-104} {CT-34} H{PX+104} L{PX+120} {CT+8}Z" fill="#7a4a2a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M{PX-96} {CT-24} H{PX+96}" stroke="#a86c3c" stroke-width="6" stroke-linecap="round"/>'
             f'<ellipse cx="{PX}" cy="{CT-36}" rx="70" ry="16" fill="url(#brassv)" stroke="{OL}" stroke-width="6"/>')
    # post
    o.append(f'<rect x="{PX-13}" y="{PY}" width="26" height="{CT-36-PY}" fill="url(#brass)" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{PX-22}" y="{CT-70}" width="44" height="22" rx="6" fill="url(#brassv)" stroke="{OL}" stroke-width="5"/>')
    # dial (fixed) behind needle
    R1, R2 = 96, 72
    a0, a1 = math.radians(-90 - 38), math.radians(-90 + 38)
    o.append(f'<path d="M{PX + R1*math.cos(a0):.1f} {PY + R1*math.sin(a0):.1f} A {R1} {R1} 0 0 1 {PX + R1*math.cos(a1):.1f} {PY + R1*math.sin(a1):.1f} '
             f'L{PX + R2*math.cos(a1):.1f} {PY + R2*math.sin(a1):.1f} A {R2} {R2} 0 0 0 {PX + R2*math.cos(a0):.1f} {PY + R2*math.sin(a0):.1f}Z" '
             f'fill="#fff8e6" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    for k in range(-6, 7):
        a = math.radians(-90 + k * 5.5)
        col = "#3fae4a" if k == 0 else OL
        w = 7 if k == 0 else 3
        r0 = R2 + 4 if k else R2 + 1
        o.append(f'<line x1="{PX + r0*math.cos(a):.1f}" y1="{PY + r0*math.sin(a):.1f}" x2="{PX + (R1-6)*math.cos(a):.1f}" y2="{PY + (R1-6)*math.sin(a):.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    # beam (rotated)
    o.append(f'<g transform="rotate({th:.2f} {PX} {PY})">'
             f'<rect x="{PX-BL-6}" y="{PY-9}" width="{2*BL+12}" height="18" rx="9" fill="url(#brassv)" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{PX-BL+10} {PY-3} H{PX+BL-10}" stroke="#fff1b8" stroke-width="4" stroke-linecap="round" opacity="0.8"/>'
             f'<circle cx="{PX-BL}" cy="{PY}" r="11" fill="url(#brassv)" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="{PX+BL}" cy="{PY}" r="11" fill="url(#brassv)" stroke="{OL}" stroke-width="5"/>'
             # needle
             f'<path d="M{PX-7} {PY} L{PX} {PY-88} L{PX+7} {PY}Z" fill="#e8453a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             '</g>')
    o.append(f'<circle cx="{PX}" cy="{PY}" r="16" fill="url(#brassv)" stroke="{OL}" stroke-width="6"/><circle cx="{PX-4}" cy="{PY-4}" r="5" fill="#fff6c8"/>')
    # chains
    for side in (-1, 1):
        ex, ey = beam_end(side, th)
        rx, ry = ex, ey + HANG
        for dx in (-66, 66):
            o.append(f'<line x1="{ex:.1f}" y1="{ey+8:.1f}" x2="{rx+dx:.1f}" y2="{ry:.1f}" stroke="{OL}" stroke-width="7"/>'
                     f'<line x1="{ex:.1f}" y1="{ey+8:.1f}" x2="{rx+dx:.1f}" y2="{ry:.1f}" stroke="#e3ac35" stroke-width="3" stroke-dasharray="6 5"/>')
    return "".join(o)


def pan_back(side, t):
    x, y = pan_pos(side, t)
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="74" ry="14" fill="#a8741a" stroke="{OL}" stroke-width="5"/><ellipse cx="{x:.1f}" cy="{y+2:.1f}" rx="60" ry="8" fill="#8a5c14"/>'


def pan_front(side, t):
    x, y = pan_pos(side, t)
    return (f'<path d="M{x-76:.1f} {y:.1f} Q {x-70:.1f} {y+44:.1f} {x:.1f} {y+44:.1f} Q {x+70:.1f} {y+44:.1f} {x+76:.1f} {y:.1f} Q {x:.1f} {y+18:.1f} {x-76:.1f} {y:.1f}Z" '
            f'fill="url(#brassv)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M{x-54:.1f} {y+14:.1f} Q {x-40:.1f} {y+34:.1f} {x-10:.1f} {y+36:.1f}" fill="none" stroke="#fff1b8" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')


def pan_dust(side, t):
    if side != 1 or not (T_DUSTFALL1 <= t < T_BONK + 0.05):
        return ""
    x, y = pan_pos(1, t)
    a = seg(t, T_DUSTFALL1, T_DUSTFALL1 + 0.15)
    o = [f'<g opacity="{a:.2f}">']
    for k, (dx, dy, r) in enumerate([(-14, 3, 4), (-4, 1, 5), (8, 4, 4), (18, 2, 3), (2, 6, 3)]):
        o.append(f'<circle cx="{x+dx:.1f}" cy="{y+dy:.1f}" r="{r}" fill="#d9a35c"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- piece states
def held_offset(who, r):
    return (r * 0.72, -r * 0.1) if who == "G" else (-r * 0.72, -r * 0.1)


def piece_state(piece, t, g, n):
    """returns (x, y, r, rot, layer) layer: 'held' | 'pan' | 'crumb' | None."""
    who = "G" if piece == "A" else "N"
    st = g if who == "G" else n
    r = piece_r(piece, t)
    place = T_PLA if piece == "A" else T_PLB
    if t < T_SNAP:
        return None
    if t < place:
        hp = st["hands"][1] if who == "G" else st["hands"][0]
        if hp is None:
            return None
        ox, oy = held_offset(who, r)
        return (hp[0] + ox, hp[1] + oy, r, -8 if who == "G" else 8, "held")
    if t < T_PICK:
        x, y = piece_on_pan(piece, t)
        return (x, y, r * bite_pop(piece, t), 0, "pan")
    if t < T_CLINK:
        hp = st["hands"][1] if who == "G" else st["hands"][0]
        if hp is None:
            return None
        return (hp[0] + (10 if who == "G" else -10), hp[1] - 16, max(r, 14.0), 0, "crumb")
    return None


# ---------------------------------------------------------------- characters
def lunge(t, tc, home, target_mouth, mouth, side, t_out=0.17, hold=0.06, t_back=0.22, phi=28.0):
    """side: +1 target to the right, -1 to the left. returns (x, y, rot, sx, sy, phase) or None."""
    if not (tc - t_out <= t < tc + hold + t_back):
        return None
    rot = -side * phi
    a = math.radians(rot)
    mx, my = -mouth * math.sin(a), mouth * math.cos(a)
    tx, ty = target_mouth[0] - mx, target_mouth[1] - my
    if t < tc:
        p = eout(seg(t, tc - t_out, tc))
        x, y = arc(p, home, (tx, ty), 40)
        return x, y, rot * p, 0.96, 1.04, "out"
    if t < tc + hold:
        return tx, ty, rot, 1.03, 0.97, "hold"
    p = eio(seg(t, tc + hold, tc + hold + t_back))
    x, y = arc(p, (tx, ty), home, 30)
    return x, y, rot * (1 - p), 1.0, 1.0, "back"


def cheek_amt(who, t):
    k = sum(1 for tc, w, _ in BITES if w == who and t >= tc)
    a = min(1.35, k * (0.3 if who == "G" else 0.34))
    if t >= T_GULP:
        a *= 1 - eio(seg(t, T_GULP, T_GULP + 0.14))
    return a


def g_state(t):
    x0, y0 = GHOME
    g = dict(x=x0, y=y0, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(1, 0), hands=[None, None],
             stars=False, bump=False, vis=True, layer="counter", cheek=cheek_amt("G", t))
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        g["x"] = lerp(x0 - 30, x0 + 20, p)
        g["rot"] = 8 * p
        g["ex"], g["look"] = "angry", (1, 0.4)
        g["hands"] = [None, (lerp(x0 + 100, 470, p), lerp(y0 - 20, 1452, p))]
        return g
    if t < T_TUG0:
        g["x"] = x0 + 20 + 3 * math.sin(t * 50)
        g["rot"] = 8
        g["ex"], g["look"] = "angry", (1, -0.2)
        g["sx"], g["sy"] = squash(t, T_SLAP, 0.2, 0.1)
        g["hands"] = [None, (470, 1452)]
        return g
    if t < T_SNAP:
        p = eio(seg(t, T_TUG0, T_SNAP))
        g["x"] = lerp(x0 + 20, x0 - 25, p) + 3 * math.sin(t * 70)
        g["rot"] = lerp(8, -12, p)
        g["face"] = "strain"
        g["hands"] = [None, (lerp(470, 440, p), lerp(1452, 1420, p))]
        return g
    if t < T_PLA0:
        k = t - T_SNAP
        rec = 60 * math.exp(-k * 9) * math.sin(k * 18) if k < 0.6 else 0
        g["x"] = x0 - 25 * (1 - eio(seg(t, T_SNAP, T_SNAP + 0.3))) - rec * 0.3
        g["rot"] = -12 * (1 - eio(seg(t, T_SNAP, T_SNAP + 0.35)))
        g["sx"], g["sy"] = squash(t, T_SNAP, 0.3, 0.2)
        hp = kf(t, [(T_SNAP, (440, 1420)), (T_SNAP + 0.2, (360, 1300)), (T_SMUG, (345, 1240)), (T_PLA0, (350, 1250))], eout)
        hp = (hp[0], hp[1] + 6 * math.sin(t * 8) * (t > T_SMUG))
        g["hands"] = [None, hp]
        g["ex"], g["look"] = ("shock", (1, 0)) if t < T_SMUG else ("smug", (0.6, -0.4))
        if t >= T_POINT0 + 0.08:
            g["ex"], g["look"] = "suspicious", (1, -0.6)
        return g
    if t < T_GLARE:
        p = eio(seg(t, T_PLA0, T_PLA))
        A = piece_on_pan("A", T_PLA)
        ox, oy = held_offset("G", piece_r("A", t))
        g["hands"] = [None, (lerp(350, A[0] - ox, p), lerp(1250, A[1] - oy, p))] if t < T_PLA + 0.08 else [None, None]
        g["x"] = x0 + 30 * math.sin(math.pi * p)
        g["rot"] = -8 * math.sin(math.pi * p)
        g["ex"], g["look"] = "smug", (1, 0.6)
        if t >= T_PLA:
            g["face"] = None
            g["ex"], g["look"] = "smug", (0.8, 0.5)
            g["sx"], g["sy"] = squash(t, T_PLA, 0.25, 0.12)
        return g
    if t < 3.95 - 0.17:
        g["ex"], g["look"] = "smug", (1, 0)
        if t >= T_ROLL:
            g["face"] = "roll"
        if T_SIGH <= t < T_SIGH + 0.3:
            g["sy"] = 1 - 0.07 * math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.3))
            g["sx"] = 1 + 0.04 * math.sin(math.pi * seg(t, T_SIGH, T_SIGH + 0.3))
        return g
    # ---- bites
    for tc, who, pc in BITES:
        if who != "G":
            continue
        side = -1 if pc == "A" else 1
        tm = piece_on_pan(pc, tc - 0.001)
        tm = (tm[0], tm[1] - piece_r(pc, tc - 0.001) * 0.5)
        L = lunge(t, tc, GHOME, tm, 64, 1, t_out=0.17 if tc < 6 else 0.14, t_back=0.22 if tc < 6 else 0.14,
                  phi=24 if pc == "A" else 30)
        if L:
            g["x"], g["y"], g["rot"], g["sx"], g["sy"], ph = L
            g["face"] = "chomp" if ph == "out" else "chew_angry"
            if ph != "out":
                g["cheek"] = cheek_amt("G", t)
            g["layer"] = "lunge"
            return g
    if t < 7.9:
        g["face"] = "chew"
        g["look"] = (1, 0.4)
        if T_OOPS <= t < T_SCHEME:
            g["face"] = None
            g["ex"], g["look"] = "shock", (1, 0.4)
        elif T_SCHEME <= t < 4.78:
            g["face"] = None
            g["ex"], g["look"] = "suspicious", (1, 0.3)
        elif t >= T_GSHOCK and t < 6.18:
            g["face"] = None
            g["ex"], g["look"] = ("shock", (1, 0.2)) if t < 5.95 else ("angry", (1, 0.2))
        elif t >= 6.18:
            g["face"] = "chew_angry"
        return g
    # ---- stuffed, watching the needle
    if t < T_GULP:
        th = theta(t)
        g["face"] = "chew"
        g["look"] = (cl(th / 12, -1, 1) * 0.9 + 0.3, -0.7)
        if t >= T_DING1 + 0.05:
            g["face"] = "chew_happy"
            if T_NOD0 <= t < T_NOD1:
                g["rot"] = 6 * math.sin(math.pi * 2 * seg(t, T_NOD0, T_NOD1))
        return g
    if t < T_CLINK:
        g["sx"], g["sy"] = squash(t, T_GULP, 0.3, 0.22)
        g["ex"], g["look"] = ("shock", (0, -0.5)) if t < T_GULP + 0.25 else ("smug", (1, 0.4))
        A = piece_on_pan("A", T_PICK)
        if t >= T_REACH0:
            if t < T_PICK:
                hp = kf(t, [(T_REACH0, (x0 + 110, y0)), (T_PICK, (A[0] - 6, A[1] + 10))], eout)
            else:
                hp = kf(t, [(T_PICK, (A[0] - 6, A[1] + 10)), (T_CLINK, (CHEERS[0] - 22, CHEERS[1] + 14))], eio)
            g["hands"] = [None, hp]
            g["x"] = lerp(x0, x0 + 80, eio(seg(t, T_PICK, T_CLINK)))
            g["ex"], g["look"] = "smug", (1, -0.6) if t > T_PICK else (1, 0.6)
        return g
    if t < T_DIVE0:
        g["x"] = x0 + 80 * (1 - eio(seg(t, T_CLINK + 0.7, T_CLINK + 1.0)))
        hp = (CHEERS[0] - 22, CHEERS[1] + 14)
        if t > T_CLINK + 0.7:
            q = eio(seg(t, T_CLINK + 0.7, T_CLINK + 0.95))
            hp = (lerp(hp[0], x0 + 120, q), lerp(hp[1], y0 - 30, q))
            if q >= 1:
                hp = None
        g["hands"] = [None, hp]
        g["face"] = "glum"
        g["look"] = (1, -0.7)
        if t >= T_DIP - 0.1:
            g["face"] = "glum"
            g["look"] = (1, 0.6)
        if t >= T_SLY:
            g["face"] = None
            g["ex"], g["look"] = "suspicious", (1, 0.2)
        return g
    if t < T_BONK:
        p = eout(seg(t, T_DIVE0, T_BONK))
        g["x"], g["y"] = arc(p, GHOME, (558, 1300), 50)
        g["rot"] = -28 * p
        g["face"] = "tongue"
        g["sx"], g["sy"] = 0.94, 1.06
        g["layer"] = "lunge"
        return g
    if t < T_FLY1 + 0.2:
        p = seg(t, T_BONK, T_FLY1)
        g["x"], g["y"] = arc(p, (558, 1300), (-330, 1520), 260)
        g["rot"] = -28 - 600 * p
        g["face"] = "dizzy"
        g["stars"] = True
        g["layer"] = "lunge"
        return g
    if t < T_GPEEK0:
        g["vis"] = False
        return g
    # peek at counter edge
    g["layer"] = "front"
    p = eback(seg(t, T_GPEEK0, T_GPEEK1), 1.4)
    g["x"], g["y"] = 262, lerp(2200, 1620, p)
    g["hands"] = [(206, CF + 4), (318, CF + 4)] if g["y"] < 1760 else [None, None]
    g["bump"] = True
    g["face"] = "dizzy"
    g["stars"] = t < T_WAKE and g["y"] < 1760
    if t >= T_WAKE:
        g["face"] = None
        g["ex"], g["look"] = "angry", (1, -0.4)
        g["sx"], g["sy"] = squash(t, T_WAKE, 0.25, 0.12)
    return g


def n_state(t):
    x0, y0 = NHOME
    n = dict(x=x0, y=y0, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(-1, 0), hands=[None, None],
             stars=False, bump=False, vis=True, layer="counter", cheek=cheek_amt("N", t))
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        n["x"] = lerp(x0 + 30, x0 - 20, p)
        n["rot"] = -8 * p
        n["face"], n["look"] = "frown", (-1, 0.4)
        n["hands"] = [(lerp(x0 - 90, 620, p), lerp(y0 - 10, 1452, p)), None]
        return n
    if t < T_TUG0:
        n["x"] = x0 - 20 + 3 * math.sin(t * 47)
        n["rot"] = -8
        n["face"], n["look"] = "frown", (-1, -0.2)
        n["sx"], n["sy"] = squash(t, T_SLAP, 0.2, 0.1)
        n["hands"] = [(620, 1452), None]
        return n
    if t < T_SNAP:
        p = eio(seg(t, T_TUG0, T_SNAP))
        n["x"] = lerp(x0 - 20, x0 + 25, p) + 3 * math.sin(t * 66)
        n["rot"] = lerp(-8, 12, p)
        n["face"] = "strain"
        n["hands"] = [(lerp(620, 650, p), lerp(1452, 1420, p)), None]
        return n
    if t < T_GLARE:
        k = t - T_SNAP
        n["x"] = x0 + 25 * (1 - eio(seg(t, T_SNAP, T_SNAP + 0.3)))
        n["rot"] = 12 * (1 - eio(seg(t, T_SNAP, T_SNAP + 0.35)))
        n["sx"], n["sy"] = squash(t, T_SNAP, 0.3, 0.22)
        hp = kf(t, [(T_SNAP, (650, 1420)), (T_SNAP + 0.2, (740, 1300)), (T_COMPARE, (742, 1286))], eout)
        n["face"], n["look"] = "jaw", (-1, 0)
        if t >= T_COMPARE:
            # hold the small piece up next to his face, look left at Grumpo's big one
            n["look"] = (-1, -0.4)
            n["face"] = "sad"
        if t >= T_FROWN:
            n["face"] = "frown"
        pt = None
        if t >= T_POINT0:
            n["face"] = "point"
            n["look"] = (-1, -0.6)
            pt = kf(t, [(T_POINT0, (x0 - 60, y0 - 60)), (T_POINT0 + 0.15, (PX + 70, PY - 30))], eout)
            if t >= T_PLB0:
                pt = None
        if t >= T_PLB0:
            p = eio(seg(t, T_PLB0, T_PLB))
            B = piece_on_pan("B", T_PLB)
            ox, oy = held_offset("N", piece_r("B", t))
            hp = (lerp(742, B[0] - ox, p), lerp(1286, B[1] - oy, p))
            n["x"] = x0 - 30 * math.sin(math.pi * p)
            n["face"], n["look"] = "frown", (-1, 0.5)
            if t >= T_PLB + 0.08:
                hp = None
        if t >= T_PLA:
            n["face"], n["look"] = "jaw", (-1, 0.6)
        n["hands"] = [hp, pt]
        return n
    if t < 3.95:
        n["face"], n["look"] = "frown", (-1, 0)
        # stomps / points at the tilted scale
        n["hands"] = [kf(t, [(T_GLARE, (x0 - 60, y0 - 50)), (T_GLARE + 0.15, (PX - 60, PY + 60))], eout), None]
        n["sx"], n["sy"] = squash(t, T_GLARE, 0.25, 0.12)
        if t >= 3.6:
            n["hands"] = [None, None]
        return n
    # ---- bites
    for tc, who, pc in BITES:
        if who != "N":
            continue
        tm = piece_on_pan(pc, tc - 0.001)
        tm = (tm[0], tm[1] - piece_r(pc, tc - 0.001) * 0.5)
        L = lunge(t, tc, NHOME, tm, 30, -1, t_out=0.2 if tc < 6 else 0.14, t_back=0.24 if tc < 6 else 0.14, phi=30)
        if L:
            n["x"], n["y"], n["rot"], n["sx"], n["sy"], ph = L
            n["face"] = "chomp" if ph == "out" else "chew_angry"
            n["layer"] = "lunge"
            return n
    if t < 7.9:
        n["face"] = "chew" if n["cheek"] > 0 else "frown"
        n["look"] = (-1, 0.4)
        if t < 4.2:
            n["face"], n["look"] = "frown", (-1, 0.5)
        elif 4.2 <= t < 4.8:
            n["face"], n["look"] = "sly", (-1, 0.5)
        elif T_JAW <= t < T_NANGRY:
            n["face"], n["look"] = "jaw", (-1, 0.3)
        elif T_NANGRY <= t < 5.48:
            n["face"], n["look"] = "frown", (-1, 0.3)
        elif 5.95 <= t < 6.5:
            n["face"] = "chew_sly"
        elif t >= 6.5:
            n["face"] = "chew_angry"
        return n
    if t < T_GULP:
        th = theta(t)
        n["face"] = "chew"
        n["look"] = (cl(th / 12, -1, 1) * 0.9 - 0.3, -0.8)
        if t >= T_DING1 + 0.05:
            n["face"] = "chew_happy"
            if T_NOD0 <= t < T_NOD1:
                n["rot"] = -6 * math.sin(math.pi * 2 * seg(t, T_NOD0, T_NOD1))
        return n
    if t < T_CLINK:
        n["sx"], n["sy"] = squash(t, T_GULP + 0.03, 0.3, 0.24)
        n["face"], n["look"] = ("jaw", (0, -0.6)) if t < T_GULP + 0.25 else (None, (-1, 0.4))
        if n["face"] is None:
            n["ex"] = "happy"
        B = piece_on_pan("B", T_PICK)
        if t >= T_REACH0:
            if t < T_PICK:
                hp = kf(t, [(T_REACH0, (x0 - 100, y0)), (T_PICK, (B[0] + 6, B[1] + 10))], eout)
            else:
                hp = kf(t, [(T_PICK, (B[0] + 6, B[1] + 10)), (T_CLINK, (CHEERS[0] + 22, CHEERS[1] + 14))], eio)
            n["hands"] = [hp, None]
            n["x"] = lerp(x0, x0 - 80, eio(seg(t, T_PICK, T_CLINK)))
            n["face"], n["look"] = "chew_happy" if t > T_PICK + 0.1 else None, (-1, -0.6)
            if n["face"] == "chew_happy":
                n["cheek"] = 0
        return n
    if t < T_DIVE0:
        n["x"] = x0 - 80 * (1 - eio(seg(t, T_CLINK + 0.7, T_CLINK + 1.0)))
        hp = (CHEERS[0] + 22, CHEERS[1] + 14)
        if t > T_CLINK + 0.7:
            q = eio(seg(t, T_CLINK + 0.7, T_CLINK + 0.95))
            hp = (lerp(hp[0], x0 - 110, q), lerp(hp[1], y0 - 30, q))
            if q >= 1:
                hp = None
        n["hands"] = [hp, None]
        n["face"], n["look"] = "sad", (-1, -0.8)
        if t >= T_DIP - 0.1:
            n["look"] = (-1, 0.7)
        if t >= T_SLY:
            n["face"], n["look"] = "sly", (-1, 0.3)
        return n
    if t < T_BONK:
        p = eout(seg(t, T_DIVE0, T_BONK))
        n["x"], n["y"] = arc(p, NHOME, (790, 1300), 50)
        n["rot"] = 30 * p
        n["face"] = "tongue"
        n["sx"], n["sy"] = 0.94, 1.06
        n["layer"] = "lunge"
        return n
    if t < T_FLY1 + 0.2:
        p = seg(t, T_BONK, T_FLY1 + 0.1)
        n["x"], n["y"] = arc(p, (790, 1300), (1420, 1520), 280)
        n["rot"] = 30 + 640 * p
        n["face"] = "dizzy"
        n["stars"] = True
        n["layer"] = "lunge"
        return n
    if t < T_NPEEK0:
        n["vis"] = False
        return n
    n["layer"] = "front"
    p = eback(seg(t, T_NPEEK0, T_NPEEK1), 1.4)
    n["x"], n["y"] = 836, lerp(2200, 1628, p)
    n["hands"] = [(784, CF + 4), (888, CF + 4)] if n["y"] < 1760 else [None, None]
    n["bump"] = True
    n["face"] = "dizzy"
    n["stars"] = t < T_WAKE and n["y"] < 1760
    if t >= T_WAKE:
        n["face"], n["look"] = "frown", (-1, -0.4)
        n["sx"], n["sy"] = squash(t, T_WAKE, 0.25, 0.14)
    return n


def bump_svg(x, y, R, rot, sx, sy, fill):
    a = math.radians(rot - 12)
    bx, by = x + math.sin(a) * R * 0.96 * sx, y - math.cos(a) * R * 0.96 * sy
    s = R / 120
    return (f'<g transform="translate({bx:.1f} {by:.1f}) rotate({rot-12:.1f}) scale({s:.2f})"><path d="M-36 14 Q -34 -34 0 -34 Q 34 -34 36 14Z" fill="{fill}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<ellipse cx="-10" cy="-18" rx="10" ry="6" fill="#ffffff" opacity="0.55"/>'
            f'<path d="M-26 2 l52 -14 M-22 -12 l46 10" stroke="#f6d6a8" stroke-width="12" stroke-linecap="round"/></g>')


def draw_grumpo(ctx, g, t):
    if not g["vis"]:
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    o = [pouches(x, y, GR, rot, g["sx"], g["sy"], g["cheek"], GFILL, GSHADE, OL, 7)]
    o.append(arms_only(x, y, GR, g["hands"], INK, 12))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, 0.0, "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, 0, t))
    o.append(pouch_hl(x, y, GR, rot, g["sx"], g["sy"], g["cheek"], "#9d70e6", OL, 6))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["cheek"]))
    if g["bump"]:
        o.append(bump_svg(x, y, GR, rot, g["sx"], g["sy"], "#a678e8"))
    if g["stars"]:
        o.append(stars_ring(x, y - 130, t, 80))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if not n["vis"]:
        return ""
    x, y, rot = n["x"], n["y"], n["rot"]
    o = [pouches(x, y, NR, rot, n["sx"], n["sy"], n["cheek"], NB, "#f0a21c", NS, 6)]
    o.append(arms_only(x, y, NR, n["hands"], NS, 9))
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    o.append(pouch_hl(x, y, NR, rot, n["sx"], n["sy"], n["cheek"], "#ffd23c", NS, 5))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"], n["cheek"]))
    if n["bump"]:
        o.append(bump_svg(x, y, NR, rot, n["sx"], n["sy"], "#ffe27a"))
    if n["stars"]:
        o.append(stars_ring(x, y - NR - 20, t, 70))
    return "".join(o)


def whole_cookie(ctx, t):
    if t >= T_SNAP:
        return ""
    x, y = PLATE[0], PLATE[1] - RC - 6
    sx, crack = 1.0, 0.0
    rot = 0.0
    if T_SLAP <= t < T_TUG0:
        x += 3 * math.sin(t * 60)
        rot = 2 * math.sin(t * 40)
    if t >= T_TUG0:
        p = eio(seg(t, T_TUG0, T_SNAP))
        y -= 34 * p
        sx = 1 + 0.16 * p + 0.03 * math.sin(t * 80)
        crack = 1.6 * seg(t, T_TUG0 + 0.15, T_SNAP)
    return cookie_svg(ctx, x, y, RC, rot, 0, (), sx, 1 - 0.05 * (sx - 1), crack)


def draw_piece(ctx, piece, t, g, n, layer):
    s = piece_state(piece, t, g, n)
    if not s or s[4] != layer:
        return ""
    x, y, r, rot, _ = s
    brk = 1 if piece == "A" else -1
    if s[4] == "crumb":
        return cookie_svg(ctx, x, y, r, 0, 0, ())
    return cookie_svg(ctx, x, y, r, rot, brk if r > 16 else 0, notches(piece, t))


# ---------------------------------------------------------------- camera
CK = [(0.0, (548, 1215, 1.46)), (0.4, (548, 1205, 1.50)), (1.2, (548, 1205, 1.50)), (1.6, (548, 1197, 1.44)),
      (2.4, (548, 1197, 1.44)), (3.1, (548, 1193, 1.46)), (3.7, (515, 1193, 1.50)), (4.5, (530, 1193, 1.48)),
      (5.4, (565, 1193, 1.48)), (6.1, (548, 1187, 1.50)), (7.9, (548, 1187, 1.50)), (8.7, (548, 1175, 1.52)),
      (9.5, (548, 1185, 1.50)), (10.4, (548, 1150, 1.50)), (11.2, (570, 1175, 1.48)), (11.9, (620, 1185, 1.52)),
      (12.2, (548, 1210, 1.30)), (13.3, (548, 1260, 1.30)), (13.9, (548, 1345, 1.30)), (15.4, (548, 1352, 1.33))]
SHAKES = [(T_SLAP, 12, 0.25), (T_SNAP, 14, 0.3), (T_PLA, 12, 0.3), (T_BONK, 22, 0.4), (T_CRASHG, 14, 0.3), (T_CRASHN, 12, 0.3),
          (T_CLINK, 4, 0.15)] + [(tc, 7 if tc < 6 else 5, 0.18) for tc, _, _ in BITES]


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


def pct(t):
    tot = frac("A", t) + frac("B", t)
    if t >= T_CLINK:
        return 0, T_CLINK
    bt = None
    for tc, _, _ in BITES:
        if t >= tc:
            bt = tc
    return int(round(tot * 100)), bt


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    L = [room(t)]
    L.append(counter_top())
    L.append(scale_back(t))
    # pans: back halves
    L.append(pan_back(-1, t) + pan_back(1, t))
    # characters on the counter
    for st, R in ((g, GR), (n, NR)):
        if st["vis"] and st["layer"] == "counter":
            L.append(shadow(st["x"], CT + 2, R * 1.05, 1.0))
    if g["layer"] == "counter":
        L.append(draw_grumpo(ctx, g, t))
    if n["layer"] == "counter":
        L.append(draw_nibbo(ctx, n, t))
    # pieces on pans + pan fronts
    L.append(draw_piece(ctx, "A", t, g, n, "pan") + draw_piece(ctx, "B", t, g, n, "pan"))
    L.append(pan_dust(1, t))
    L.append(pan_front(-1, t) + pan_front(1, t))
    # lunging characters drawn above the pans, pieces get re-drawn above their mouths
    lungers = []
    if g["layer"] == "lunge":
        lungers.append(draw_grumpo(ctx, g, t))
    if n["layer"] == "lunge":
        lungers.append(draw_nibbo(ctx, n, t))
    if lungers:
        # who is lunging toward which piece: draw that piece again on top while mouth open
        L += lungers
        done = set()
        for tc, who, pc in BITES:
            if tc - 0.22 <= t < tc + 0.32 and pc not in done:
                done.add(pc)
                L.append(draw_piece(ctx, pc, t, g, n, "pan"))
                side = -1 if pc == "A" else 1
                L.append(pan_front(side, t))
    # plate + whole cookie (front of the scale)
    L.append(plate() + plate_crumbs(t))
    L.append(whole_cookie(ctx, t))
    # held pieces + hands (on top)
    L.append(draw_piece(ctx, "A", t, g, n, "held") + draw_piece(ctx, "B", t, g, n, "held"))
    L.append(draw_piece(ctx, "A", t, g, n, "crumb") + draw_piece(ctx, "B", t, g, n, "crumb"))
    if g["vis"] and g["layer"] != "front":
        L.append(hands_only(g["hands"], GFILL, 16))
    if n["vis"] and n["layer"] != "front":
        L.append(hands_only(n["hands"], NB, 13))
    L.append(counter_front())
    # peeking characters in front of the case
    if g["layer"] == "front" and g["vis"]:
        L.append(draw_grumpo(ctx, g, t) + hands_only(g["hands"], GFILL, 18))
    if n["layer"] == "front" and n["vis"]:
        L.append(draw_nibbo(ctx, n, t) + hands_only(n["hands"], NB, 15))

    FX = []
    FX.append(glint(PLATE[0] + 60, PLATE[1] - 150, seg(t, 0.02, 0.4), 1.0))
    FX.append(speed_lines(GHOME[0] - 120, GHOME[1], 0, 1 - seg(t, 0.1, T_SLAP)) if t < T_SLAP else "")
    FX.append(speed_lines(NHOME[0] + 120, NHOME[1], 180, 1 - seg(t, 0.1, T_SLAP)) if t < T_SLAP else "")
    FX.append(impact(PLATE[0], PLATE[1] - 90, seg(t, T_SLAP, T_SLAP + 0.3)))
    # lightning glare
    if T_ZAP0 <= t < T_ZAP1:
        op = min(1, seg(t, T_ZAP0, T_ZAP0 + 0.08) * 1) * (1 - seg(t, T_ZAP1 - 0.1, T_ZAP1))
        FX.append(lightning(g["x"] + 50, g["y"] + 8, n["x"] - 30, n["y"] - 6, t, op))
    if T_ZAP2 <= t:
        op = seg(t, T_ZAP2, T_ZAP2 + 0.08)
        FX.append(lightning(g["x"] + 45, g["y"] + 10, n["x"] - 30, n["y"] - 4, t, op))
    # snap
    FX.append(impact(PLATE[0], PLATE[1] - 120, seg(t, T_SNAP, T_SNAP + 0.3), "#ffffff"))
    FX.append(crumbs_burst(PLATE[0], PLATE[1] - 120, seg(t, T_SNAP, T_SNAP + 0.6), 10, 120, 3))
    # idea + pointing
    FX.append(symbol(NHOME[0] + 10, NHOME[1] - NR - 60, "!", seg(t, T_IDEA, T_IDEA + 0.45), "#ffb020"))
    FX.append(symbol(NHOME[0] + 10, NHOME[1] - NR - 60, "?", seg(t, T_GLARE, T_GLARE + 0.6), "#e8453a"))
    # clunk
    FX.append(impact(pan_pos(-1, t)[0], pan_pos(-1, t)[1] + 30, seg(t, T_PLA, T_PLA + 0.25), "#ffffff"))
    # bites
    for k, (tc, who, pc) in enumerate(BITES):
        p = seg(t, tc, tc + 0.5)
        if 0 < p < 1:
            mx, my = piece_on_pan(pc, tc - 0.001)
            q = seg(t, tc, tc + 0.18)
            if 0 < q < 1:
                rr = piece_r(pc, tc - 0.001) + 14
                for a_deg in (200, 165, -15, 20):
                    a = math.radians(a_deg)
                    FX.append(f'<line x1="{mx + rr*math.cos(a):.1f}" y1="{my + rr*math.sin(a):.1f}" x2="{mx + (rr+26+30*q)*math.cos(a):.1f}" y2="{my + (rr+26+30*q)*math.sin(a):.1f}" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{1-q:.2f}"/>')
            FX.append(crumbs_burst(mx, my, p, 7, 90, 10 + k, 0.9))
    FX.append(symbol(GHOME[0] - 10, GHOME[1] - GR - 60, "!", seg(t, T_OOPS, T_OOPS + 0.4)))
    FX.append(symbol(NHOME[0], NHOME[1] - NR - 60, "!", seg(t, T_JAW, T_JAW + 0.45)))
    FX.append(symbol(GHOME[0] - 10, GHOME[1] - GR - 60, "!", seg(t, T_GSHOCK, T_GSHOCK + 0.45)))
    # ding (level)
    for td in (T_DING1, T_DING2):
        if td <= t < td + 0.6:
            p = seg(t, td, td + 0.6)
            FX.append(f'<g opacity="{1-p:.2f}"><circle cx="{PX}" cy="{PY-70}" r="{30 + 110*p:.1f}" fill="none" stroke="#ffffff" stroke-width="8"/>'
                      f'<circle cx="{PX}" cy="{PY-70}" r="{14 + 70*p:.1f}" fill="none" stroke="#5fd36a" stroke-width="6"/></g>')
        FX.append(glint(PX + 40, PY - 110, seg(t, td, td + 0.5), 0.9))
    # gulp marks
    for k, (st, R) in enumerate(((g, GR), (n, NR))):
        p = seg(t, T_GULP + 0.03 * k, T_GULP + 0.03 * k + 0.4)
        if 0 < p < 1:
            FX.append(f'<circle cx="{st["x"]:.1f}" cy="{st["y"] + R*0.55 + 60*p:.1f}" r="{12*(1-p)+4:.1f}" fill="#ffffff" stroke="{OL}" stroke-width="3" opacity="{1-p:.2f}"/>')
    # clink: sparkle then dust puff
    FX.append(glint(CHEERS[0], CHEERS[1] - 10, seg(t, T_CLINK - 0.05, T_CLINK + 0.3), 0.8))
    if T_CLINK <= t < T_CLINK + 0.7:
        p = seg(t, T_CLINK, T_CLINK + 0.7)
        rnd = random.Random(42)
        for k in range(14):
            a = rnd.uniform(0, 2 * math.pi)
            v = rnd.uniform(20, 70)
            FX.append(f'<circle cx="{CHEERS[0] + math.cos(a)*v*eout(p):.1f}" cy="{CHEERS[1] + math.sin(a)*v*eout(p)*0.6 + 40*p:.1f}" r="{rnd.uniform(5, 11)*(1-0.5*p):.1f}" fill="#e7c38c" opacity="{(1-p)*0.9:.2f}"/>')
    # dust drift into right pan
    if T_DUSTFALL0 <= t < T_DUSTFALL1:
        p = seg(t, T_DUSTFALL0, T_DUSTFALL1)
        px, py = pan_pos(1, t)
        for k in range(6):
            q = cl(p * 1.3 - k * 0.05)
            x = lerp(CHEERS[0] + (k - 3) * 10, px + (k - 3) * 8, q) + 14 * math.sin(q * 9 + k)
            y = lerp(CHEERS[1] + 20, py, q)
            FX.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#d9a35c" opacity="0.95"/>')
    FX.append(glint(pan_pos(1, t)[0] + 10, pan_pos(1, t)[1] - 20, seg(t, T_DIP, T_DIP + 0.45), 0.6))
    FX.append(symbol(GHOME[0], GHOME[1] - GR - 60, "!", seg(t, T_DIP + 0.05, T_DIP + 0.5), "#ffb020"))
    FX.append(symbol(NHOME[0], NHOME[1] - NR - 60, "!", seg(t, T_DIP + 0.08, T_DIP + 0.53), "#ffb020"))
    # bonk
    FX.append(impact(676, 1290, seg(t, T_BONK, T_BONK + 0.35)))
    FX.append(dust(pan_pos(1, t)[0], pan_pos(1, t)[1], seg(t, T_BONK, T_BONK + 0.5), 0.6))
    # off-screen crash puffs at the frame edges
    FX.append(dust(120, 1560, seg(t, T_CRASHG, T_CRASHG + 0.55), 1.0))
    FX.append(dust(980, 1560, seg(t, T_CRASHN, T_CRASHN + 0.55), 1.0))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    v, bt = pct(t)
    return overlay(svg, hook_title(t + 0.12, "Split the last cookie", "PERFECTLY EVEN?"),
                   counter(t, f"{v}%", "COOKIE", bump_t=bt))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "zoom", 0.8, 1.0); sfx(0.04, "zoom", 0.7, 1.3)
    sfx(0.05, "shine", 0.5, 1.2)
    sfx(T_SLAP, "slap", 1.1, 0.9); sfx(T_SLAP + 0.015, "slap", 1.0, 1.3)
    sfx(T_SLAP + 0.02, "plate_spin", 0.3, 1.4)
    sfx(T_ZAP0, "zap", 0.9, 1.0); sfx(T_ZAP0 + 0.25, "buzz", 0.4, 1.4); sfx(T_ZAP0 + 0.05, "grumble", 0.6, 1.0)
    sfx(T_TUG0, "strain", 0.8, 0.9); sfx(T_TUG0 + 0.05, "strain", 0.7, 1.45); sfx(T_TUG0 + 0.12, "stretch", 0.7, 1.0)
    sfx(T_TUG0 + 0.25, "creak", 0.5, 1.4)
    sfx(T_SNAP, "snap", 1.1, 1.0); sfx(T_SNAP + 0.01, "crunch", 0.9, 1.1); sfx(T_SNAP + 0.03, "whoosh", 0.6, 1.0)
    sfx(T_SNAP + 0.08, "boing", 0.6, 1.2)
    sfx(T_SMUG, "cool", 0.6, 1.0)
    sfx(T_COMPARE + 0.05, "blip_down", 0.5, 1.0)
    sfx(T_FROWN, "grumble", 0.4, 1.6)
    sfx(T_IDEA, "ding", 0.6, 1.4); sfx(T_POINT0 + 0.1, "blip", 0.5, 1.3)
    sfx(T_PLB, "clank", 0.9, 1.2); sfx(T_PLB + 0.03, "creak", 0.6, 1.2)
    sfx(T_PLA, "clank", 1.1, 0.8); sfx(T_PLA, "thud", 0.9, 0.8); sfx(T_PLA + 0.04, "creak", 0.8, 0.9); sfx(T_PLA + 0.1, "boing", 0.5, 0.8)
    sfx(T_PLA + 0.2, "innocent_whistle", 0.4, 1.2)
    sfx(T_GLARE, "hop", 0.5, 1.4); sfx(T_GLARE + 0.05, "error_beep", 0.4, 1.2)
    sfx(T_ROLL, "slide_up", 0.4, 1.0); sfx(T_SIGH, "deflate", 0.7, 0.9)
    for k, (tc, who, pc) in enumerate(BITES):
        fast = tc > 6
        sfx(tc - (0.14 if fast else 0.17), "whoosh", 0.5 if fast else 0.7, 1.3 if who == "N" else 1.0)
        sfx(tc, "chomp", 1.0, 0.85 if who == "G" else 1.35)
        sfx(tc + 0.01, "crunch", 0.8, 1.0 + 0.1 * (k % 3))
        sfx(tc + 0.08, "clank", 0.6 if fast else 0.8, 1.1 + 0.08 * (k % 2))
        sfx(tc + 0.1, "creak", 0.5, 1.0 + 0.15 * (k % 2))
        sfx(tc + 0.15, "munch", 0.5, 0.9 if who == "G" else 1.4)
    sfx(T_OOPS, "gasp", 0.6, 0.9); sfx(T_SCHEME, "sneak", 0.5, 1.2)
    sfx(T_JAW, "gasp", 0.8, 1.6)
    sfx(T_NANGRY, "grumble", 0.5, 1.7)
    sfx(T_GSHOCK, "yelp", 0.7, 0.9)
    sfx(6.0, "munch", 0.4, 1.0); sfx(6.05, "munch", 0.4, 1.5)
    # wobble settle: tick-tock as it see-saws
    for k, tt in enumerate((7.95, 8.18, 8.4, 8.6)):
        sfx(tt, "tick", 0.5 - 0.08 * k, 1.0)
    sfx(7.9, "munch", 0.4, 0.95); sfx(8.2, "munch", 0.35, 1.5); sfx(8.5, "munch", 0.3, 1.0)
    sfx(T_DING1, "ding", 1.0, 1.0); sfx(T_DING1 + 0.02, "shine", 0.6, 1.2)
    sfx(T_NOD0, "hop", 0.3, 1.6); sfx(T_NOD0 + 0.17, "hop", 0.3, 1.8)
    sfx(T_GULP, "gulp", 1.0, 0.8); sfx(T_GULP + 0.03, "gulp", 0.9, 1.4)
    sfx(T_GULP + 0.2, "deflate", 0.4, 1.3)
    sfx(T_PICK, "tink", 0.5, 1.6); sfx(T_PICK + 0.02, "tink", 0.4, 2.0)
    sfx(T_CLINK, "tink", 0.9, 1.4); sfx(T_CLINK + 0.04, "poof", 0.8, 1.2); sfx(T_CLINK + 0.06, "crumple", 0.3, 1.8)
    sfx(T_CLINK + 0.35, "slide_down", 0.5, 1.0)
    sfx(T_DUSTFALL0 + 0.1, "flutter", 0.4, 1.6)
    sfx(T_DIP, "creak", 0.5, 1.6); sfx(T_DIP + 0.03, "tink", 0.4, 2.2)
    sfx(T_SLY, "suspense", 0.5, 1.3)
    sfx(T_DIVE0, "zoom", 0.9, 1.0); sfx(T_DIVE0 + 0.03, "zoom", 0.8, 1.35)
    sfx(T_DIVE0 + 0.05, "lick", 0.4, 1.0)
    sfx(T_BONK, "bonk", 1.2, 0.9); sfx(T_BONK + 0.01, "bonk", 1.0, 1.4); sfx(T_BONK + 0.02, "clank", 0.8, 0.9)
    sfx(T_BONK + 0.08, "yelp", 0.7, 0.8); sfx(T_BONK + 0.1, "yelp", 0.6, 1.5)
    sfx(T_BONK + 0.1, "whoosh", 0.8, 0.9); sfx(T_BONK + 0.14, "whoosh", 0.7, 1.3)
    sfx(T_CRASHG, "thud", 1.1, 0.75); sfx(T_CRASHG + 0.02, "metal_crash", 0.8, 1.0); sfx(T_CRASHG + 0.1, "clatter", 0.6, 1.0)
    sfx(T_CRASHN, "thud", 1.0, 1.0); sfx(T_CRASHN + 0.02, "can", 0.8, 1.1); sfx(T_CRASHN + 0.1, "pan_bong", 0.6, 1.3)
    sfx(12.9, "tweet", 0.5, 1.3)
    sfx(12.7, "creak", 0.5, 1.1); sfx(13.0, "creak", 0.4, 1.3)
    sfx(T_DING2, "ding", 0.9, 1.15)
    sfx(T_GPEEK0 + 0.1, "strain", 0.6, 0.9); sfx(T_NPEEK0 + 0.1, "strain", 0.5, 1.5)
    sfx(T_GPEEK1 - 0.1, "squeak", 0.4, 1.0); sfx(T_NPEEK1 - 0.1, "squeak", 0.4, 1.6)
    sfx(13.95, "tweet", 0.5, 1.5)
    sfx(T_WAKE, "hop", 0.5, 1.0); sfx(T_WAKE + 0.03, "hop", 0.5, 1.5)
    sfx(T_ZAP2, "zap", 1.0, 1.0); sfx(T_ZAP2 + 0.05, "grumble", 0.7, 0.9); sfx(T_ZAP2 + 0.1, "grumble", 0.5, 1.6)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
