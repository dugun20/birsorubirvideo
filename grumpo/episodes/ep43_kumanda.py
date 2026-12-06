"""Grumpo & Nibbo — Episode 43: Only 1 Remote (living room, evening, 60 fps).

Front view of a cosy living room at night: striped wallpaper, window with the moon, a floor lamp, a framed
picture, a ceiling fan turning slowly. Left: a flat TV on a low wooden cabinet. Right: a two-seat couch
(Grumpo left cushion, Nibbo right cushion). In front: a coffee table with a bowl of popcorn — and ONE remote.
'1 thing, 2 people'. Structure I (the viewer knows: Grumpo SITS on the remote to guard it, and every time he
moves his own bottom presses a button — he blames Nibbo). Ending: Grumpo wins.
  0. Both slap a hand on the remote at once, tug — Grumpo yanks it, Nibbo spins on his cushion.
     Grumpo clicks: FOOTBALL.
  1. Nibbo reaches, Grumpo holds it out of reach. Then — idea — he puts it on his seat and sits on it.
     CLICK (his bottom): LOVE-STORY channel. Nibbo is delighted. Grumpo glares at Nibbo.
  2. He leans to glare → CLICK: cooking show. He frisks Nibbo: empty hands. He thumps back → VOLUME MAX,
     both are blasted flat. Furious bouncing → channels flip.
  3. Nibbo spots the remote under Grumpo. Sly grin: he bounces on his cushion, the couch springs
     launch Grumpo, every landing = LOVE channel.
  4. Mid-air Grumpo finally sees the remote under him. Evil grin: huge jump + BUTT SLAM → GOAL!
     The couch catapults Nibbo up onto the ceiling fan; he spins round and round.
     Grumpo leans back, catches a flying popcorn, winks.
Hook: "Only 1 remote." / "WHO WATCHES?"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 17.0
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
GSHADE = "#6a41ba"
NB, NS = "#ffd23c", "#3d2a12"

SEAT = 1400.0                 # seat cushion top (characters' bottom)
FLOOR = 1500.0                # wall/floor line behind the couch
GHOME = (630.0, SEAT - GR)
NHOME = (905.0, SEAT - NR)
TV = (250.0, 1000.0, 474.0, 1176.0)        # frame x0 y0 x1 y1
SCR = (263.0, 1013.0, 461.0, 1163.0)       # screen inner
TVC = ((SCR[0] + SCR[2]) / 2, (SCR[1] + SCR[3]) / 2)
TABLE_Y = 1590.0              # coffee table top
REMOTE_T = (752.0, TABLE_Y - 12)
REM_SEAT = (752.0, SEAT - 22)  # remote lying in the seam, its left end under Grumpo's bottom
FAN = (765.0, 884.0)          # fan hub
FRX, FRY, FBY = 236.0, 24.0, 900.0   # blade ellipse
BOWL = (905.0, TABLE_Y)

# ---------------------------------------------------------------- times
T_SLAPG, T_SLAPN = 0.24, 0.32
T_TUG0, T_YANK = 0.40, 0.92
T_SPIN1 = 1.42
T_CLICK1 = 1.30
T_REACH0, T_REACH1 = 1.72, 2.72
T_IDEA = 2.80
T_PUT0, T_PUT = 2.92, 3.08
T_HOP0, T_SIT = 3.10, 3.40
T_NJOY = 3.55
T_GSHOCK = 3.62
T_GSUS = 4.02
T_LEAN0, T_LEANC = 4.28, 4.52
T_FRISK0, T_FRISK1 = 4.82, 5.55
T_THUMP = 5.86
T_VOL1 = 6.85
FURY = [7.22, 7.54, 7.86]          # Grumpo's angry landings (clicks)
T_NSEE = 8.22
T_NSLY = 8.62
NB_LAND = [9.05, 9.60, 10.15, 10.70]   # Nibbo's bounce landings
GB_LAND = [9.36, 9.91, 10.46, 11.34]   # Grumpo's landings (clicks: LOVE)
T_GSEE = 10.92
T_EVIL = 11.48
T_CROUCH, T_LIFT, T_PEAK, T_SLAM = 11.78, 11.98, 12.32, 12.62
T_CATCH = 13.22
T_CHILL = 13.70
T_POPFLY0, T_POPCATCH = 13.95, 14.55
T_WINK = 15.85

# channel schedule
CH = [(0.0, "off"), (T_CLICK1, "foot"), (T_SIT, "love"), (T_LEANC, "cook"), (T_THUMP, "vol"), (T_VOL1, "foot"),
      (FURY[0], "weather"), (FURY[1], "static"), (FURY[2], "foot")] + [(t, "love") for t in GB_LAND] + \
     [(T_SLAM, "goal"), (14.6, "foot")]
CLICKS = [T_CLICK1, T_SIT, T_LEANC, T_THUMP] + FURY + GB_LAND + [T_SLAM]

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


def kf(t, keys, ease=eio):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = ease(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


def channel(t):
    c = CH[0][1]
    t0 = 0.0
    for tt, name in CH:
        if t >= tt:
            c, t0 = name, tt
    return c, t0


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
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#140c22" stop-opacity="0"/><stop offset="1" stop-color="#140c22" stop-opacity="0.38"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4f6b8f"/><stop offset="1" stop-color="#5f7ea3"/></linearGradient>'
    '<pattern id="wallp" width="80" height="80" patternUnits="userSpaceOnUse"><rect width="80" height="80" fill="url(#wallg)"/>'
    '<rect x="0" width="30" height="80" fill="#59769b"/><path d="M55 22 l6 10 l-6 10 l-6 -10z" fill="#6c8ab0"/><path d="M55 62 l6 10 l-6 10 l-6 -10z" fill="#6c8ab0"/></pattern>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a6438"/><stop offset="1" stop-color="#7a4a28"/></linearGradient>'
    '<radialGradient id="lampglow2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffe9a8" stop-opacity="0.55"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="nightsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2550"/><stop offset="1" stop-color="#3a4a86"/></linearGradient>'
    '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9763e"/><stop offset="1" stop-color="#94592c"/></linearGradient>'
    '<linearGradient id="couchg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8795a"/><stop offset="1" stop-color="#cf5a3e"/></linearGradient>'
    f'<clipPath id="scrclip"><rect x="{SCR[0]}" y="{SCR[1]}" width="{SCR[2]-SCR[0]}" height="{SCR[3]-SCR[1]}" rx="6"/></clipPath>'
)

TVGLOW = {"off": None, "foot": "#7cf08a", "love": "#ff7ac0", "cook": "#ffb04a", "vol": "#ffffff", "weather": "#7ac8ff",
          "static": "#e0e0e0", "goal": "#ffe14a"}


# ---------------------------------------------------------------- faces (custom)
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0)):
    ink = INK
    base = GFILL
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    eyes = (f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
            f'<circle cx="{-34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/><circle cx="{34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{ink}"/>')
    brows_angry = f'<path d="M-76 -36 L -20 -6 M76 -36 L 20 -6" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    if kind == "strain":
        o.append(cover + f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 + brows_angry +
                 f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "evil":
        o.append(eyes + f'<path d="M-60 16 h44 v-22 h-44z M16 16 h44 v-22 h-44z" fill="{base}"/>'
                 f'<path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>' + brows_angry +
                 f'<path d="M-50 56 Q 0 76 50 56 Q 40 104 0 104 Q -40 104 -50 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 '<path d="M-44 60 Q 0 76 44 60 L40 72 Q 0 86 -40 72Z" fill="#fff"/>')
    elif kind == "chill":
        o.append(cover + f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>' + brows_flat +
                 f'<path d="M-32 66 q34 24 66 -6" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="34" cy="20" r="10" fill="{ink}"/>'
                 f'<path d="M-58 18 q20 -14 40 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>' + brows_flat +
                 f'<path d="M-32 62 q36 30 70 -8" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "chomp":
        o.append(cover + f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>' + brows_up +
                 f'<ellipse cx="0" cy="78" rx="26" ry="26" fill="#4a0a14" stroke="{ink}" stroke-width="8"/>')
    elif kind == "munch":
        w = math.sin(t * 30)
        o.append(cover + f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>' + brows_flat)
        mw = 24 + 5 * w
        o.append(f'<path d="M{-mw:.1f} 72 q{mw/2:.1f} {-8-6*w:.1f} {mw:.1f} 0 t{mw:.1f} 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "blast":
        o.append(f'<ellipse cx="-38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="-38" cy="16" r="6" fill="{ink}"/><circle cx="38" cy="16" r="6" fill="{ink}"/>'
                 f'<path d="M-72 -44 Q -40 -66 -8 -46 M8 -46 Q 40 -66 72 -44" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-48 58 Q 0 50 48 58 Q 46 116 0 116 Q -46 116 -48 58Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-30 100 q30 -16 60 0 q-10 12 -30 12 q-20 0 -30 -12z" fill="#ff7a8a"/>')
    o.append('</g>')
    return "".join(o)


def heart(x, y, s, col="#ff4f8f", op=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})" opacity="{op:.2f}">'
            f'<path d="M0 12 C -30 -8 -22 -34 0 -20 C 22 -34 30 -8 0 12Z" fill="{col}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            '<ellipse cx="-9" cy="-14" rx="5" ry="3" fill="#fff" opacity="0.7" transform="rotate(-30 -9 -14)"/></g>')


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
                 f'<path d="M-8 17 q8 -7 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "jaw":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-10+ly*3:.1f}" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="24" rx="9" ry="17" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "love":
        pul = 1 + 0.15 * math.sin(t * 14)
        o.append(cheeks + heart(-14, -2, 0.42 * pul, "#ff3f7f") + heart(14, -2, 0.42 * pul, "#ff3f7f") +
                 f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "innocent":
        o.append(cheeks + closed + f'<circle cx="2" cy="15" r="4.5" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>'
                 f'<path d="M-24 -16 l12 -4 M24 -16 l-12 -4" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "joy":
        o.append(cheeks + closed + f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif kind == "wow":
        o.append(f'<ellipse cx="-14" cy="-4" rx="7" ry="11" fill="{d}"/><ellipse cx="14" cy="-4" rx="7" ry="11" fill="{d}"/>'
                 '<circle cx="-12" cy="-8" r="2.5" fill="#fff"/><circle cx="16" cy="-8" r="2.5" fill="#fff"/>' + cheeks +
                 f'<ellipse cx="0" cy="20" rx="11" ry="14" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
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


def click_flash(x, y, p, s=1.0):
    """little button-press burst."""
    if p <= 0 or p >= 1:
        return ""
    o = [f'<g opacity="{1-p:.2f}">']
    for k in range(6):
        a = math.radians(k * 60 + 30)
        r0, r1 = (14 + 30 * p) * s, (30 + 46 * p) * s
        o.append(f'<line x1="{x + r0*math.cos(a):.1f}" y1="{y + r0*math.sin(a):.1f}" x2="{x + r1*math.cos(a):.1f}" y2="{y + r1*math.sin(a):.1f}" stroke="#fff6a8" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{(10 + 16*p)*s:.1f}" fill="none" stroke="#ffffff" stroke-width="5"/></g>')
    return "".join(o)


def ir_beam(x0, y0, x1, y1, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(3):
        q = cl(p * 1.6 - k * 0.25)
        if 0 < q < 1:
            x, y = lerp(x0, x1, q), lerp(y0, y1, q)
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{12 - 3*k}" fill="#ff4a4a" opacity="{0.85*(1-q):.2f}"/>')
    return "".join(o)


def speed_v(x, y, op, n=4, L=110):
    if op <= 0:
        return ""
    o = []
    for k in range(n):
        dx = (k - (n - 1) / 2) * 46
        o.append(f'<line x1="{x+dx:.1f}" y1="{y - 40 - (k % 2)*30:.1f}" x2="{x+dx:.1f}" y2="{y - 40 - L - (k % 2)*30:.1f}" stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{op:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- remote
def remote_svg(x, y, rot=0.0, s=1.0, glow=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">',
         '<rect x="-78" y="-22" width="156" height="44" rx="20" fill="#2c2f3d" stroke="#221c2e" stroke-width="6"/>',
         '<rect x="-70" y="-17" width="140" height="10" rx="5" fill="#454a5e"/>',
         '<circle cx="-54" cy="2" r="9" fill="#e8453a" stroke="#221c2e" stroke-width="3"/>']
    cols = ["#5fd36a", "#ffd23a", "#3ac0ff", "#ff7ac0"]
    for k, c in enumerate(cols):
        o.append(f'<circle cx="{-28 + k*20}" cy="2" r="6.5" fill="{c}" stroke="#221c2e" stroke-width="2.5"/>')
    o.append('<rect x="54" y="-8" width="16" height="20" rx="5" fill="#8a90a8" stroke="#221c2e" stroke-width="2.5"/>')
    o.append('<rect x="72" y="-6" width="6" height="12" rx="2" fill="#ff4a4a"/>')
    if glow > 0:
        o.append(f'<circle cx="78" cy="0" r="16" fill="#ff4a4a" opacity="{0.5*glow:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def remote_state(t, g, n):
    """(x, y, rot, layer) layer: 'table'|'held'|'seat'."""
    if t < T_SLAPG:
        return REMOTE_T[0], REMOTE_T[1], -6, "table"
    if t < T_YANK:
        p = eio(seg(t, T_TUG0, T_YANK))
        w = 6 * math.sin(t * 60) * (t > T_TUG0)
        return REMOTE_T[0] + w, REMOTE_T[1] - 40 * p, -6 + 8 * math.sin(t * 40) * (t > T_TUG0), "table"
    if t < T_PUT:
        hp = g["hands"][0] if g["hands"][0] is not None else g["hands"][1]
        if hp is None:
            hp = (g["x"] - 60, g["y"])
        return hp[0] - 8, hp[1] - 4, g.get("rrot", 180.0), "held"
    return REM_SEAT[0], REM_SEAT[1] + 0.5 * (seat_dip("G", t) + seat_dip("N", t)), -6, "seat"


# ---------------------------------------------------------------- room
def room(t):
    o = []
    o.append(f'<rect x="-900" y="-600" width="2900" height="{FLOOR+600}" fill="url(#wallp)"/>')
    # ceiling
    o.append(f'<rect x="-900" y="-600" width="2900" height="{620+600}" fill="#3f5677"/>'
             f'<rect x="-900" y="612" width="2900" height="26" fill="#e9d6b4" stroke="{OL}" stroke-width="6"/>')
    # window with moon (right)
    wx0, wy0, wx1, wy1 = 1060, 760, 1310, 1150
    o.append(f'<rect x="{wx0-14}" y="{wy0-14}" width="{wx1-wx0+28}" height="{wy1-wy0+28}" rx="8" fill="#e9d6b4" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="url(#nightsky)" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="{wx0+70}" cy="{wy0+80}" r="36" fill="#fff6c8"/><circle cx="{wx0+84}" cy="{wy0+70}" r="30" fill="#3a4a86" opacity="0.0"/>'
             f'<circle cx="{wx0+60}" cy="{wy0+72}" r="6" fill="#f0e3a8"/><circle cx="{wx0+82}" cy="{wy0+94}" r="5" fill="#f0e3a8"/>')
    for (sx, sy) in [(wx0 + 150, wy0 + 60), (wx0 + 200, wy0 + 180), (wx0 + 40, wy0 + 240), (wx0 + 120, wy0 + 300)]:
        o.append(f'<circle cx="{sx}" cy="{sy}" r="{3 + 1.5*math.sin(t*5 + sx)}" fill="#fff"/>')
    o.append(f'<path d="M{(wx0+wx1)/2} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2} H{wx1}" stroke="#e9d6b4" stroke-width="12"/>'
             f'<path d="M{(wx0+wx1)/2} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2} H{wx1}" stroke="{OL}" stroke-width="3" opacity="0.4"/>')
    # framed picture (above couch)
    px0, py0 = 700, 730
    o.append(f'<rect x="{px0}" y="{py0}" width="200" height="140" rx="6" fill="#c99a5b" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{px0+14}" y="{py0+14}" width="172" height="112" fill="#bfe6ff"/>'
             f'<path d="M{px0+14} {py0+126} L{px0+70} {py0+60} L{px0+110} {py0+100} L{px0+140} {py0+74} L{px0+186} {py0+126}Z" fill="#6dbb5f"/>'
             f'<circle cx="{px0+150}" cy="{py0+42}" r="14" fill="#ffd23a"/>')
    # floor lamp (behind couch, far right) glow
    o.append(f'<circle cx="1110" cy="1180" r="260" fill="url(#lampglow2)"/>')
    # TV glow on the wall
    c, t0 = channel(t)
    gc = TVGLOW.get(c)
    if gc:
        flick = 0.85 + 0.15 * math.sin(t * 23) * math.sin(t * 7)
        if c in ("vol", "goal"):
            flick = 0.8 + 0.2 * (int(t * 12) % 2)
        o.append(f'<ellipse cx="{TVC[0]}" cy="{TVC[1]}" rx="330" ry="260" fill="{gc}" opacity="{0.20*flick:.2f}"/>'
                 f'<ellipse cx="{TVC[0]}" cy="{TVC[1]}" rx="220" ry="170" fill="{gc}" opacity="{0.16*flick:.2f}"/>')
    # baseboard + floor
    o.append(f'<rect x="-900" y="{FLOOR}" width="2900" height="900" fill="url(#floorg)"/>')
    for k in range(-10, 30):
        o.append(f'<path d="M{k*110} {FLOOR} L{k*150 - 640} 2400" stroke="#6e4224" stroke-width="4" opacity="0.5"/>')
    o.append(f'<rect x="-900" y="{FLOOR-22}" width="2900" height="26" fill="#e9d6b4" stroke="{OL}" stroke-width="5"/>')
    # rug
    o.append(f'<ellipse cx="700" cy="1720" rx="560" ry="120" fill="#3fa39a" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="700" cy="1720" rx="470" ry="92" fill="none" stroke="#ffd98a" stroke-width="8" stroke-dasharray="26 14"/>')
    return "".join(o)


def fan_hub():
    x, y = FAN
    return (f'<rect x="{x-7}" y="620" width="14" height="{y-640}" fill="#c9b08a" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M{x-42} {y-8} Q {x-40} {y-40} {x} {y-40} Q {x+40} {y-40} {x+42} {y-8}Z" fill="#c9b08a" stroke="{OL}" stroke-width="6"/>')


def blade_pos(phi):
    return FAN[0] + FRX * math.cos(phi), FBY + FRY * math.sin(phi)


def fan_phi(t):
    # slow idle spin, faster after Nibbo catches a blade
    base = 0.9 * t
    if t > T_CATCH:
        k = t - T_CATCH
        base += 1.9 * k * k / (k + 0.6)
    return base + 1.666


def fan_blades(t, front):
    """blades with sin>0 are 'front'."""
    o = []
    ph = fan_phi(t)
    for k in range(4):
        a = ph + k * math.pi / 2
        s = math.sin(a)
        if (s >= 0) != front:
            continue
        tx, ty = blade_pos(a)
        bx, by = FAN[0] + 50 * math.cos(a), FBY + 6 * math.sin(a)
        wv = 24 + 10 * abs(math.sin(a))
        nx, ny = -math.sin(a) * wv * 0.35, math.cos(a) * wv * 0.35 * 0.3 + wv * 0.5
        o.append(f'<path d="M{bx:.1f} {by-wv*0.35:.1f} L{tx:.1f} {ty-wv*0.45:.1f} Q {tx+12*math.cos(a):.1f} {ty:.1f} {tx:.1f} {ty+wv*0.45:.1f} L{bx:.1f} {by+wv*0.35:.1f}Z" '
                 f'fill="#a9764a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    if front:
        x, y = FAN[0], FBY
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="44" ry="18" fill="#e0c79c" stroke="{OL}" stroke-width="6"/>'
                 f'<ellipse cx="{x}" cy="{y+14}" rx="20" ry="10" fill="#fff3c4" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def tv(t):
    x0, y0, x1, y1 = TV
    c, t0 = channel(t)
    sh = 0.0
    if c == "vol":
        sh = 6 * math.sin(t * 90)
    o = [f'<g transform="translate({sh:.1f} {abs(sh)*0.3:.1f})">']
    # cabinet
    o.append(f'<rect x="226" y="1270" width="258" height="220" rx="10" fill="url(#wood)" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="242" y="1300" width="106" height="160" rx="6" fill="#a8693a" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="362" y="1300" width="106" height="160" rx="6" fill="#a8693a" stroke="{OL}" stroke-width="4"/>'
             f'<circle cx="336" cy="1380" r="7" fill="#e9c58a" stroke="{OL}" stroke-width="3"/><circle cx="374" cy="1380" r="7" fill="#e9c58a" stroke="{OL}" stroke-width="3"/>'
             f'<path d="M236 1490 v22 M474 1490 v22" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>')
    # potted plant on the cabinet (left)
    o.append(f'<path d="M418 1270 l6 -40 h40 l6 40z" fill="#d9774a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<g stroke="{OL}" stroke-width="4"><ellipse cx="432" cy="1206" rx="12" ry="28" fill="#4fae5a" transform="rotate(-24 432 1206)"/>'
             f'<ellipse cx="458" cy="1202" rx="12" ry="30" fill="#5fc46a" transform="rotate(18 458 1202)"/></g>')
    # stand
    o.append(f'<rect x="{(x0+x1)/2-12}" y="{y1}" width="24" height="70" fill="#2c2f3d" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{(x0+x1)/2-70}" y="{y1+62}" width="140" height="16" rx="6" fill="#2c2f3d" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="12" fill="#1b1d26" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<g clip-path="url(#scrclip)">{screen(t, c, t0)}</g>')
    # glass sheen
    o.append(f'<path d="M{SCR[0]+14} {SCR[1]+8} l50 0 l-40 70 l-30 0z" fill="#ffffff" opacity="0.10"/>')
    o.append(f'<circle cx="{x1-14}" cy="{y1-8}" r="3" fill="{"#5fd36a" if c != "off" else "#e8453a"}"/>')
    o.append('</g>')
    return "".join(o)


def screen(t, c, t0):
    x0, y0, x1, y1 = SCR
    cx, cy = TVC
    w, h = x1 - x0, y1 - y0
    k = t - t0
    o = []
    if c == "off":
        o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#232633"/>')
        o.append(f'<path d="M{x0+20} {y0+30} l60 0 l-50 80 l-30 0z" fill="#ffffff" opacity="0.06"/>')
        return "".join(o)
    if c in ("foot", "goal"):
        o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#3fae4a"/>')
        for j in range(6):
            o.append(f'<rect x="{x0 + j*w/6:.1f}" y="{y0}" width="{w/12:.1f}" height="{h}" fill="#4cbf57"/>')
        o.append(f'<rect x="{x0+8}" y="{y0+8}" width="{w-16}" height="{h-16}" fill="none" stroke="#ffffff" stroke-width="3"/>'
                 f'<path d="M{cx} {y0+8} V{y1-8}" stroke="#fff" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="22" fill="none" stroke="#fff" stroke-width="3"/>')
        # goal on the right
        o.append(f'<rect x="{x1-22}" y="{cy-30}" width="16" height="60" fill="#ffffff" opacity="0.5" stroke="#fff" stroke-width="3"/>'
                 f'<path d="M{x1-22} {cy-30} l16 8 M{x1-22} {cy-10} l16 8 M{x1-22} {cy+10} l16 8" stroke="#fff" stroke-width="1.5"/>')
        # players (tiny)
        for j, (px, py, col) in enumerate([(0.3, 0.35, "#e8453a"), (0.62, 0.62, "#3a7ae8"), (0.45, 0.7, "#e8453a"), (0.75, 0.3, "#3a7ae8")]):
            xx = x0 + w * px + 8 * math.sin(t * 3 + j)
            yy = y0 + h * py + 4 * math.cos(t * 4 + j)
            o.append(f'<circle cx="{xx:.1f}" cy="{yy-10:.1f}" r="5" fill="#f2c79a"/><rect x="{xx-5:.1f}" y="{yy-5:.1f}" width="10" height="14" rx="3" fill="{col}"/>')
        if c == "foot":
            bx = cx + 60 * math.sin(t * 2.3)
            by = cy + 22 * math.sin(t * 3.1) - abs(16 * math.sin(t * 7))
        else:
            q = eout(seg(k, 0, 0.35))
            bx, by = lerp(cx, x1 - 14, q), lerp(cy + 10, cy, q)
        o.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="8" fill="#ffffff" stroke="#221c2e" stroke-width="2.5"/><circle cx="{bx-2:.1f}" cy="{by-2:.1f}" r="2.5" fill="#221c2e"/>')
        if c == "goal":
            fl = int(t * 10) % 2
            o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#fff36a" opacity="{0.25 + 0.2*fl:.2f}"/>')
            rnd = random.Random(int(t * 12))
            for j in range(14):
                o.append(f'<rect x="{x0 + rnd.uniform(0, w):.1f}" y="{y0 + rnd.uniform(0, h):.1f}" width="7" height="12" fill="{rnd.choice(["#ff4f8f", "#3ac0ff", "#ffd23a", "#ffffff"])}" transform="rotate({rnd.uniform(0,90):.0f} {x0+w/2} {y0+h/2})"/>')
            # big flashing star-burst with a ball icon
            sc = 1 + 0.12 * math.sin(t * 20)
            pts = []
            for j in range(16):
                a = math.radians(j * 22.5)
                rr = 58 if j % 2 == 0 else 34
                pts.append(f"{cx + rr*math.cos(a)*sc:.1f},{cy + rr*math.sin(a)*sc:.1f}")
            o.append(f'<polygon points="{" ".join(pts)}" fill="#ffd23a" stroke="#221c2e" stroke-width="4"/>'
                     f'<circle cx="{cx}" cy="{cy}" r="20" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                     f'<path d="M{cx} {cy-8} l8 6 l-3 9 h-10 l-3 -9z" fill="#221c2e"/>')
    elif c == "love":
        o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#ffb3cf"/>'
                 f'<rect x="{x0}" y="{y0+h*0.72:.1f}" width="{w}" height="{h*0.3:.1f}" fill="#ff8fb8"/>'
                 f'<circle cx="{x0+w*0.78:.1f}" cy="{y0+h*0.28:.1f}" r="26" fill="#ffe0ec"/>')
        # two silhouettes leaning in
        lean = 4 * math.sin(t * 2)
        for side, col in ((-1, "#7a2a5a"), (1, "#5a1a4a")):
            xx = cx + side * (34 - lean)
            o.append(f'<circle cx="{xx:.1f}" cy="{cy-18:.1f}" r="16" fill="{col}"/><path d="M{xx-20:.1f} {y1} q2 -52 {20:.1f} -56 q18 4 20 56z" fill="{col}"/>')
        for j in range(4):
            q = ((t * 0.8 + j * 0.25) % 1)
            o.append(heart(cx + (j - 1.5) * 26 + 6 * math.sin(q * 8), cy - 10 - q * 60, 0.5 + 0.2 * q, "#ff3f7f", 1 - q))
    elif c == "cook":
        o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#ffd9a0"/>'
                 f'<rect x="{x0}" y="{y0+h*0.7:.1f}" width="{w}" height="{h*0.3:.1f}" fill="#c98d5e"/>')
        o.append(f'<ellipse cx="{cx}" cy="{cy+28}" rx="58" ry="14" fill="#3a3a44" stroke="#221c2e" stroke-width="4"/>'
                 f'<path d="M{cx+56} {cy+26} h46" stroke="#221c2e" stroke-width="9" stroke-linecap="round"/>'
                 f'<ellipse cx="{cx}" cy="{cy+22}" rx="32" ry="8" fill="#ffe27a"/><circle cx="{cx}" cy="{cy+20}" r="9" fill="#ffb02a"/>')
        for j in range(3):
            q = ((t * 1.2 + j * 0.33) % 1)
            o.append(f'<circle cx="{cx + (j-1)*24 + 6*math.sin(q*9):.1f}" cy="{cy + 6 - q*60:.1f}" r="{8 + 10*q:.1f}" fill="#ffffff" opacity="{0.8*(1-q):.2f}"/>')
        # chef hat
        o.append(f'<rect x="{x0+20}" y="{y0+40}" width="34" height="18" fill="#fff" stroke="#221c2e" stroke-width="3"/><circle cx="{x0+28}" cy="{y0+36}" r="12" fill="#fff" stroke="#221c2e" stroke-width="3"/><circle cx="{x0+46}" cy="{y0+34}" r="13" fill="#fff" stroke="#221c2e" stroke-width="3"/>')
    elif c == "weather":
        o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#5aa8e8"/>'
                 f'<path d="M{x0} {y1} L{x0+60} {y0+90} L{x0+120} {y0+110} L{x0+170} {y0+70} L{x1} {y0+100} V{y1}Z" fill="#7cc65c"/>'
                 f'<circle cx="{cx-30}" cy="{cy-20}" r="26" fill="#ffd23a" stroke="#e89a1a" stroke-width="4"/>')
        o.append(f'<g transform="translate({cx+20} {cy-6}) scale(0.5)">' + "".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#fff"/>' for dx, dy, r in [(-40, 6, 30), (0, -14, 40), (40, 4, 30)]) + '</g>')
        for j in range(4):
            q = ((t * 2 + j * 0.25) % 1)
            o.append(f'<line x1="{cx + j*12:.1f}" y1="{cy + 14 + q*40:.1f}" x2="{cx - 4 + j*12:.1f}" y2="{cy + 26 + q*40:.1f}" stroke="#3a6ae8" stroke-width="4" stroke-linecap="round"/>')
    elif c == "static":
        rnd = random.Random(int(t * 30))
        o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#8a8a96"/>')
        for j in range(40):
            yy = y0 + rnd.uniform(0, h)
            o.append(f'<rect x="{x0 + rnd.uniform(-20, w):.1f}" y="{yy:.1f}" width="{rnd.uniform(20, 120):.1f}" height="{rnd.uniform(2, 6):.1f}" fill="{rnd.choice(["#ffffff", "#2a2a33", "#c8c8d4"])}"/>')
    elif c == "vol":
        # whatever is on (football) + giant volume bar
        o.append(screen(t, "foot", t0))
        o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#000" opacity="0.35"/>')
        sc = 1 + 0.08 * math.sin(t * 40)
        o.append(f'<g transform="translate({cx} {cy}) scale({sc:.3f})">'
                 '<path d="M-92 -16 h20 l26 -24 v80 l-26 -24 h-20z" fill="#fff" stroke="#221c2e" stroke-width="4" stroke-linejoin="round" transform="translate(0 -8)"/>')
        for j in range(7):
            hh = 14 + j * 8
            fill = "#5fd36a" if j < 3 else ("#ffd23a" if j < 5 else "#e8453a")
            o.append(f'<rect x="{-30 + j*17}" y="{20 - hh}" width="12" height="{hh}" fill="{fill}" stroke="#221c2e" stroke-width="2.5"/>')
        o.append('</g>')
    # scan-line flash at the start of each channel
    if k < 0.12 and c != "off":
        q = k / 0.12
        o.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#ffffff" opacity="{0.8*(1-q):.2f}"/>'
                 f'<rect x="{x0}" y="{cy - 3 + (1-q)*0:.1f}" width="{w}" height="{6 + h*q:.1f}" fill="#ffffff" opacity="{0.5*(1-q):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- couch
CX0, CX1 = 486.0, 1050.0
CMID = 768.0


def seat_dip(who, t):
    """vertical dip of a cushion (positive = pressed down)."""
    d = 0.0
    if who == "G":
        for tl, amp in [(T_SIT, 22), (T_THUMP, 16)] + [(x, 18) for x in FURY] + [(x, 20) for x in GB_LAND] + [(T_SLAM, 46)]:
            k = t - tl
            if 0 <= k < 0.5:
                d += amp * math.exp(-k * 9) * math.cos(k * 26)
        for tl in NB_LAND:      # sympathetic: when Nibbo lands, Grumpo's cushion pops UP
            k = t - tl
            if 0 <= k < 0.4:
                d -= 12 * math.exp(-k * 9) * math.sin(k * 26)
    else:
        for tl in NB_LAND:
            k = t - tl
            if 0 <= k < 0.5:
                d += 24 * math.exp(-k * 9) * math.cos(k * 26)
        k = t - T_SLAM
        if 0 <= k < 0.5:
            d -= 40 * math.exp(-k * 8) * math.sin(k * 24 + 0.3)
    return d


def couch_back(t):
    o = []
    o.append(shadow((CX0 + CX1) / 2, FLOOR + 8, 320, 1.0))
    # base + backrest frame
    o.append(f'<path d="M{CX0} {SEAT+90} V1170 Q {CX0} 1120 {CX0+50} 1120 H{CX1-50} Q {CX1} 1120 {CX1} 1170 V{SEAT+90}Z" fill="#b8472e" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    # back cushions
    for (a, b) in ((CX0 + 40, CMID), (CMID, CX1 - 40)):
        dip = seat_dip("G" if a < CMID - 1 else "N", t) * 0.25
        o.append(f'<rect x="{a+6}" y="{1150+dip:.1f}" width="{b-a-12}" height="{SEAT-1130:.0f}" rx="34" fill="url(#couchg)" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M{a+40} {1180+dip:.1f} q{(b-a)/2-40:.1f} -14 {b-a-80:.1f} 0" fill="none" stroke="#f39a7e" stroke-width="7" stroke-linecap="round"/>')
    return "".join(o)


def couch_front(t):
    o = []
    for who, (a, b) in (("G", (CX0 + 46, CMID)), ("N", (CMID, CX1 - 46))):
        d = seat_dip(who, t)
        y = SEAT + d * 0.5
        o.append(f'<rect x="{a+2}" y="{y-8:.1f}" width="{b-a-4}" height="{SEAT+78-y+8:.1f}" rx="20" fill="#e06a4c" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M{a+24} {y+10:.1f} H{b-24}" stroke="#f39a7e" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M{a+30} {y+56:.1f} H{b-30}" stroke="#b8472e" stroke-width="5" stroke-linecap="round" opacity="0.6"/>')
    # front rail
    o.append(f'<rect x="{CX0+30}" y="{SEAT+76}" width="{CX1-CX0-60}" height="26" rx="10" fill="#b8472e" stroke="{OL}" stroke-width="6"/>')
    # arms
    for x in (CX0, CX1 - 66):
        o.append(f'<rect x="{x}" y="1290" width="66" height="{SEAT+102-1290}" rx="30" fill="url(#couchg)" stroke="{OL}" stroke-width="7"/>'
                 f'<path d="M{x+18} 1310 v40" stroke="#f39a7e" stroke-width="7" stroke-linecap="round"/>')
    # legs
    for x in (CX0 + 40, CX1 - 40):
        o.append(f'<path d="M{x} {SEAT+102} l-6 {FLOOR-SEAT-96} M{x} {SEAT+102} l6 {FLOOR-SEAT-96}" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>')
    # throw pillow on the right arm side
    return "".join(o)


def table_svg(t):
    o = []
    y = TABLE_Y
    o.append(shadow(770, 1770, 300, 1.0))
    o.append(f'<path d="M570 {y+30} l-14 150 M970 {y+30} l14 150 M610 {y+30} l-6 120 M930 {y+30} l6 120" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M570 {y+30} l-14 150 M970 {y+30} l14 150" stroke="#94592c" stroke-width="8" stroke-linecap="round"/>')
    o.append(f'<rect x="540" y="{y}" width="460" height="36" rx="12" fill="url(#wood)" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M560 {y+8} H980" stroke="#d99a5c" stroke-width="5" stroke-linecap="round"/>')
    return "".join(o)


def bowl_svg(t):
    x, y = BOWL
    jump = 0.0
    k = t - T_SLAM
    if 0 <= k < 0.5:
        jump = 30 * math.sin(math.pi * k / 0.5) * (1 - k)
    o = []
    # popcorn heap
    rnd = random.Random(7)
    for j in range(11):
        px = x + rnd.uniform(-60, 60)
        py = y - 44 - rnd.uniform(0, 26) - jump * rnd.uniform(0.5, 1.5)
        o.append(f'<g transform="translate({px:.1f} {py:.1f})">' + popcorn() + '</g>')
    o.append(f'<path d="M{x-80} {y-46} Q {x-74} {y} {x} {y} Q {x+74} {y} {x+80} {y-46}Z" fill="#e8453a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{x-56} {y-40} v30 M{x-20} {y-44} v40 M{x+20} {y-44} v40 M{x+56} {y-40} v30" stroke="#ffffff" stroke-width="12" opacity="0.9"/>'
             f'<ellipse cx="{x}" cy="{y-46}" rx="80" ry="10" fill="none" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def popcorn(s=1.0):
    return (f'<g transform="scale({s:.2f})"><circle cx="-6" cy="0" r="10" fill="#fff8e6" stroke="{OL}" stroke-width="3"/>'
            f'<circle cx="6" cy="-4" r="10" fill="#fff8e6" stroke="{OL}" stroke-width="3"/><circle cx="2" cy="7" r="9" fill="#fff8e6" stroke="{OL}" stroke-width="3"/>'
            '<circle cx="1" cy="0" r="7" fill="#fff8e6"/><circle cx="3" cy="2" r="3" fill="#ffd36a"/></g>')


# ---------------------------------------------------------------- characters
def bounce_y(t, lands, h):
    """parabolic hops between consecutive landing times (h = peak height)."""
    for a, b in zip(lands, lands[1:]):
        if a <= t < b:
            p = (t - a) / (b - a)
            return -h * 4 * p * (1 - p)
    return 0.0


def g_state(t):
    x0, y0 = GHOME
    g = dict(x=x0, y=y0 + seat_dip("G", t) * 0.6, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(-1, 0),
             hands=[None, None], stars=False, vis=True, red=0.0, steam=0.0, rrot=180.0)
    if t < T_SLAPG:
        p = eout(seg(t, 0, T_SLAPG))
        g["rot"] = 14 * p
        g["x"] = x0 + 18 * p
        g["ex"], g["look"] = "angry", (0.6, 1)
        g["hands"] = [None, (lerp(x0 + 110, REMOTE_T[0] - 22, p), lerp(y0 + 20, REMOTE_T[1] - 6, p))]
        return g
    if t < T_YANK:
        tug = eio(seg(t, T_TUG0, T_YANK))
        g["rot"] = 14 - 6 * tug
        g["x"] = x0 + 18 - 14 * tug + 3 * math.sin(t * 60)
        g["sx"], g["sy"] = squash(t, T_SLAPG, 0.2, 0.1)
        g["ex"], g["look"] = "angry", (0.6, 1)
        if t >= T_TUG0:
            g["face"] = "strain"
        rx, ry, _, _ = remote_state(t, g, None)
        g["hands"] = [None, (rx - 22, ry - 4)]
        return g
    if t < T_REACH0:
        k = t - T_YANK
        g["rot"] = -10 * math.exp(-k * 6) * math.cos(k * 14)
        g["sx"], g["sy"] = squash(t, T_YANK, 0.3, 0.18)
        hp = kf(t, [(T_YANK, (REMOTE_T[0] - 22, REMOTE_T[1] - 46)), (T_YANK + 0.16, (x0 + 80, y0 - 150)),
                    (T_CLICK1 - 0.08, (x0 - 60, y0 - 170)), (T_CLICK1 + 0.25, (x0 - 70, y0 - 160)), (T_REACH0, (x0 - 30, y0 - 40))], eout)
        g["hands"] = [hp, None]
        g["rrot"] = 180 if t > T_YANK + 0.1 else 0
        g["ex"], g["look"] = ("shock", (0.6, -1)) if t < T_YANK + 0.18 else ("smug", (-1, -0.2))
        return g
    if t < T_IDEA:
        p = eio(seg(t, T_REACH0, T_REACH0 + 0.3))
        g["rot"] = -12 * p
        g["x"] = x0 - 10 * p
        wig = 14 * math.sin(t * 9) * (t > T_REACH0 + 0.3)
        g["hands"] = [(lerp(x0 - 30, 505, p) + wig, lerp(y0 - 40, 1080, p)), None]
        g["ex"], g["look"] = "smug", (1, -0.3)
        if t > T_REACH1:
            g["rot"] = -12 * (1 - eio(seg(t, T_REACH1, T_IDEA)))
        return g
    if t < T_HOP0:
        g["ex"], g["look"] = "smug", (-0.6, 1)
        hp = kf(t, [(T_IDEA, (505, 1080)), (T_PUT0, (x0 + 40, y0 - 170)), (T_PUT, (REM_SEAT[0] + 18, REM_SEAT[1] - 8))], eio)
        g["hands"] = [hp, None]
        g["rrot"] = 180 - 176 * eio(seg(t, T_PUT0, T_PUT))
        return g
    if t < T_SIT:
        p = seg(t, T_HOP0, T_SIT)
        g["y"] = y0 - 120 * 4 * p * (1 - p)
        g["sx"], g["sy"] = (0.94, 1.08) if p < 0.85 else (1.0, 1.0)
        g["ex"], g["look"] = "smug", (-0.5, 1)
        return g
    if t < T_LEAN0:
        g["sx"], g["sy"] = squash(t, T_SIT, 0.3, 0.2)
        g["ex"], g["look"] = "smug", (-1, -0.2)
        if t >= T_GSHOCK:
            g["ex"], g["look"] = "shock", (-1, -0.2)
        if t >= T_GSUS:
            g["ex"], g["look"] = "suspicious", (1, 0)
        return g
    if t < T_FRISK0:
        p = eout(seg(t, T_LEAN0, T_LEANC))
        g["rot"] = 16 * p
        g["x"] = x0 + 22 * p
        g["ex"], g["look"] = "angry", (1, 0)
        if t >= T_LEANC:
            g["ex"], g["look"] = "shock", (-1, -0.3)
        return g
    if t < T_THUMP - 0.18:
        p = eio(seg(t, T_FRISK0, T_FRISK0 + 0.2))
        g["rot"] = 16 + 8 * p
        g["x"] = x0 + 22 + 20 * p
        g["ex"], g["look"] = "suspicious", (1, -0.6 + 0.8 * math.sin(t * 6))
        pat = (NHOME[0] - 60 + 30 * math.sin(t * 16), NHOME[1] + 20 + 20 * math.cos(t * 13))
        g["hands"] = [None, pat if T_FRISK0 + 0.15 < t < T_FRISK1 else None]
        if t >= T_FRISK1:
            back = eio(seg(t, T_FRISK1, T_THUMP - 0.18))
            g["rot"] = 24 * (1 - back)
            g["x"] = x0 + 42 * (1 - back)
            g["ex"], g["look"] = "angry", (-1, 0)
        return g
    if t < T_VOL1:
        if t < T_THUMP:
            p = seg(t, T_THUMP - 0.18, T_THUMP)
            g["y"] = y0 - 40 * math.sin(math.pi * p)
            g["ex"], g["look"] = "angry", (-1, 0)
            return g
        k = t - T_THUMP
        g["sx"], g["sy"] = 1.12 + 0.03 * math.sin(t * 50), 0.86
        g["y"] = y0 + 8 - 20 * min(1, k * 8)
        g["face"] = "blast"
        g["x"] = x0 + 5 * math.sin(t * 70)
        if t > T_VOL1 - 0.25:
            g["sx"], g["sy"] = squash(t, T_VOL1 - 0.25, 0.25, 0.15)
            g["face"] = None
            g["ex"], g["look"] = "shock", (-1, 0)
        return g
    if t < T_NSEE:
        g["red"] = 0.75 * eio(seg(t, T_VOL1, FURY[0]))
        g["steam"] = seg(t, FURY[0], FURY[0] + 0.2)
        g["ex"], g["look"] = "angry", (-1, 0)
        lands = [FURY[0] - 0.3] + FURY
        g["y"] = y0 + bounce_y(t, lands, 70) + seat_dip("G", t) * 0.6
        if t > FURY[-1]:
            g["sx"], g["sy"] = squash(t, FURY[-1], 0.3, 0.16)
        else:
            g["sx"], g["sy"] = (0.95, 1.06) if any(a < t < b - 0.04 for a, b in zip(lands, lands[1:])) else (1.08, 0.92)
        g["hands"] = [(x0 - 110, y0 - 70 + 20 * math.sin(t * 20)), (x0 + 110, y0 - 70 + 20 * math.cos(t * 20))]
        return g
    if t < NB_LAND[0]:
        g["red"] = 0.75 - 0.5 * seg(t, T_NSEE, NB_LAND[0])
        g["steam"] = 1 - seg(t, T_NSEE, T_NSEE + 0.6)
        g["ex"], g["look"] = "grumpy", (-1, 0)
        return g
    if t < GB_LAND[-1]:
        # launched by the couch springs
        lands = [NB_LAND[0]] + GB_LAND
        hs = [90, 90, 90, 230]
        idx = 0
        for i, (a, b) in enumerate(zip(lands, lands[1:])):
            if a <= t < b:
                idx = i
        h = hs[idx]
        g["y"] = y0 + bounce_y(t, lands, h) + seat_dip("G", t) * 0.6
        g["rot"] = 10 * math.sin(t * 11)
        air = any(a + 0.03 < t < b - 0.03 for a, b in zip(lands, lands[1:]))
        g["sx"], g["sy"] = (0.95, 1.06) if air else (1.1, 0.9)
        g["ex"], g["look"] = "angry", (-1, 0)
        if air:
            g["hands"] = [(x0 - 130, y0 - 100 + 30 * math.sin(t * 25)), (x0 + 130, y0 - 100 + 30 * math.cos(t * 25))]
        if t >= GB_LAND[-2] + 0.05:
            g["ex"], g["look"] = "shock", (-0.3, 1)
            if t >= T_GSEE:
                g["ex"], g["look"] = "suspicious", (-0.6, 1)
        return g
    if t < T_CROUCH:
        g["sx"], g["sy"] = squash(t, GB_LAND[-1], 0.3, 0.2)
        g["face"] = "evil" if t >= T_EVIL else None
        g["ex"], g["look"] = "smug", (1, 0)
        return g
    if t < T_SLAM:
        if t < T_LIFT:
            p = eio(seg(t, T_CROUCH, T_LIFT))
            g["sx"], g["sy"] = 1 + 0.14 * p, 1 - 0.16 * p
            g["y"] = y0 + 18 * p
        elif t < T_PEAK:
            p = eout(seg(t, T_LIFT, T_PEAK))
            g["y"] = lerp(y0 + 18, y0 - 235, p)
            g["sx"], g["sy"] = 0.9, 1.12
            g["rot"] = -10 * p
        else:
            p = ein(seg(t, T_PEAK, T_SLAM))
            g["y"] = lerp(y0 - 235, y0, p)
            g["sx"], g["sy"] = 0.92, 1.1
            g["rot"] = -10 * (1 - p)
        g["face"] = "evil"
        g["hands"] = [(g["x"] - 120, g["y"] - 120), (g["x"] + 120, g["y"] - 120)] if t > T_LIFT else None
        if g["hands"] is None:
            g["hands"] = [None, None]
        return g
    # after the slam: win
    k = t - T_SLAM
    g["sx"], g["sy"] = squash(t, T_SLAM, 0.45, 0.3)
    g["face"] = "evil" if t < T_CHILL else "chill"
    if t >= T_CHILL:
        p = eio(seg(t, T_CHILL, T_CHILL + 0.35))
        g["rot"] = -8 * p
        g["y"] = y0 + seat_dip("G", t) * 0.6 + 6 * p
        g["hands"] = [(lerp(x0 - 100, x0 - 70, p), lerp(y0, y0 - 128, p)), (lerp(x0 + 100, x0 + 70, p), lerp(y0, y0 - 128, p))]
    if T_POPCATCH - 0.3 <= t < T_POPCATCH:
        g["face"] = "chomp"
    elif T_POPCATCH <= t < T_POPCATCH + 0.9:
        g["face"] = "munch"
    if t >= T_WINK:
        g["face"] = "wink"
        g["sx"], g["sy"] = squash(t, T_WINK, 0.25, 0.08)
    return g


def n_catch_pos(t):
    a = fan_phi(t)
    tx, ty = blade_pos(a)
    return tx, ty + 82, a


def n_state(t):
    x0, y0 = NHOME
    n = dict(x=x0, y=y0 + seat_dip("N", t) * 0.6, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(-1, 0), hands=[None, None],
             stars=False, vis=True, hearts=0.0, layer="couch")
    if t < T_SLAPN:
        p = eout(seg(t, 0, T_SLAPN))
        n["rot"] = -14 * p
        n["x"] = x0 - 16 * p
        n["face"], n["look"] = "frown", (-0.6, 1)
        n["hands"] = [(lerp(x0 - 100, REMOTE_T[0] + 6, p), lerp(y0 + 20, REMOTE_T[1] - 22, p)), None]
        return n
    if t < T_YANK:
        tug = eio(seg(t, T_TUG0, T_YANK))
        n["rot"] = -14 + 6 * tug
        n["x"] = x0 - 16 + 12 * tug + 3 * math.sin(t * 57)
        n["sx"], n["sy"] = squash(t, T_SLAPN, 0.2, 0.1)
        n["face"] = "strain" if t >= T_TUG0 else "frown"
        rx, ry = REMOTE_T[0] + 0, REMOTE_T[1] - 40 * tug - 22
        n["hands"] = [(rx + 6 * math.sin(t * 60), ry), None]
        return n
    if t < T_REACH0:
        p = seg(t, T_YANK, T_SPIN1)
        n["rot"] = 360 * eout(p)
        n["sx"], n["sy"] = squash(t, T_SPIN1, 0.25, 0.14)
        n["face"] = "dizzy" if t < T_SPIN1 + 0.12 else "frown"
        n["look"] = (-1, -0.3)
        return n
    if t < T_REACH1:
        p = eout(seg(t, T_REACH0, T_REACH0 + 0.25))
        n["rot"] = -18 * p
        n["x"] = x0 - 22 * p
        n["face"], n["look"] = "strain", (-1, -0.5)
        st = 0.5 + 0.5 * math.sin(t * 11)
        n["hands"] = [(lerp(x0 - 90, 672 - 40 * st, p), lerp(y0 - 20, 1120 + 20 * st, p)), None]
        return n
    if t < T_SIT:
        p = eio(seg(t, T_REACH1, T_REACH1 + 0.25))
        n["rot"] = -18 * (1 - p)
        n["x"] = x0 - 22 * (1 - p)
        n["face"], n["look"] = "sad", (-1, 0.2)
        n["sy"] = 1 - 0.06 * p
        if t >= T_PUT0:
            n["face"], n["look"] = "frown", (-1, 0.5)
        return n
    if t < T_LEANC:
        n["face"], n["look"] = ("jaw", (-1, -0.3)) if t < T_NJOY else ("love", (-1, -0.3))
        n["hearts"] = seg(t, T_NJOY, T_NJOY + 0.2)
        if t >= T_NJOY:
            n["sx"], n["sy"] = squash(t, T_NJOY, 0.3, 0.12)
            n["y"] += -10 * abs(math.sin((t - T_NJOY) * 9))
        return n
    if t < T_FRISK0:
        n["face"], n["look"] = "jaw", (-1, -0.3)
        return n
    if t < T_THUMP:
        n["face"] = "innocent"
        p = eout(seg(t, T_FRISK0, T_FRISK0 + 0.2))
        n["hands"] = [(lerp(x0 - 60, x0 - 150, p), lerp(y0, y0 - 110, p)), (lerp(x0 + 60, x0 + 132, p), lerp(y0, y0 - 118, p))]
        if t > T_FRISK1:
            q = eio(seg(t, T_FRISK1, T_FRISK1 + 0.2))
            n["hands"] = [None, None] if q >= 1 else [(lerp(x0 - 150, x0 - 60, q), lerp(y0 - 110, y0, q)), (lerp(x0 + 132, x0 + 60, q), lerp(y0 - 118, y0, q))]
            n["face"], n["look"] = "frown", (-1, 0)
        return n
    if t < T_VOL1:
        n["sx"], n["sy"] = 1.12 + 0.03 * math.sin(t * 47), 0.86
        n["face"] = "wow"
        n["x"] = x0 + 5 * math.sin(t * 66)
        n["y"] -= 14 * min(1, (t - T_THUMP) * 8)
        return n
    if t < T_NSEE:
        n["face"], n["look"] = "frown", (-1, -0.2)
        if t > FURY[0] - 0.1:
            n["face"], n["look"] = "jaw", (-1, -0.2)
        return n
    if t < NB_LAND[0] - 0.3:
        n["face"], n["look"] = "jaw", (-1, 1)
        if t >= T_NSLY:
            n["face"], n["look"] = "sly", (-1, 0.6)
        return n
    if t < T_SLAM:
        lands = [NB_LAND[0] - 0.3] + NB_LAND
        n["y"] = y0 + bounce_y(t, lands, 80) + seat_dip("N", t) * 0.6
        air = any(a + 0.03 < t < b - 0.03 for a, b in zip(lands, lands[1:]))
        if t < NB_LAND[-1]:
            n["sx"], n["sy"] = (0.95, 1.06) if air else (1.1, 0.9)
            n["face"] = "joy"
            n["hands"] = [(x0 - 100, y0 - 110 + 20 * math.sin(t * 20)), (x0 + 100, y0 - 110 + 20 * math.cos(t * 20))] if air else [None, None]
        else:
            n["sx"], n["sy"] = squash(t, NB_LAND[-1], 0.3, 0.14)
            n["face"], n["look"] = "love", (-1, -0.3)
        n["hearts"] = 1.0 if t > NB_LAND[0] else 0.0
        if t > T_SLAM - 0.25:
            n["face"], n["look"] = "wow", (0, 0)
        return n
    # catapulted to the fan
    if t < T_CATCH:
        p = seg(t, T_SLAM, T_CATCH)
        cx, cy, _ = n_catch_pos(T_CATCH)
        q = eout(p)
        n["x"] = lerp(x0, cx, q)
        n["y"] = lerp(y0, cy, q) - 160 * math.sin(math.pi * p) * (1 - p)
        n["rot"] = 540 * eout(p)
        n["face"] = "wow"
        n["sx"], n["sy"] = 0.92, 1.08
        n["layer"] = "air"
        if p > 0.8:
            tx, ty = blade_pos(fan_phi(t))
            n["hands"] = [(tx - 12, ty + 4), (tx + 12, ty + 4)]
        return n
    cx, cy, a = n_catch_pos(t)
    tx, ty = blade_pos(a)
    n["x"], n["y"] = cx, cy
    vx = -math.sin(a)
    n["rot"] = -14 * vx * min(1, (t - T_CATCH) * 3)
    n["hands"] = [(tx - 14, ty + 6), (tx + 14, ty + 6)]
    n["face"] = "wow" if t < T_CATCH + 0.6 else "dizzy"
    n["stars"] = t > T_CATCH + 1.0
    n["sx"], n["sy"] = squash(t, T_CATCH, 0.3, 0.14)
    n["layer"] = "fan_front" if math.sin(a) >= 0 else "fan_back"
    return n


def draw_grumpo(ctx, g, t):
    if not g["vis"]:
        return ""
    x, y, rot = g["x"], g["y"], g["rot"]
    o = [arms_only(x, y, GR, g["hands"], INK, 12)]
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, g["steam"], t))
    if g["face"]:
        o.append(g_face(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"]))
    if g["stars"]:
        o.append(stars_ring(x, y - 130, t, 80))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if not n["vis"]:
        return ""
    x, y, rot = n["x"], n["y"], n["rot"]
    o = [arms_only(x, y, NR, n["hands"], NS, 9)]
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["stars"]:
        o.append(stars_ring(x, y - NR + 8, t, 74))
    return "".join(o)


def hearts_float(x, y, t, a):
    if a <= 0:
        return ""
    o = []
    for j in range(3):
        q = (t * 0.9 + j / 3) % 1
        o.append(heart(x + (j - 1) * 46 + 10 * math.sin(q * 7 + j), y - q * 120, 0.8 + 0.4 * q, "#ff4f8f", a * (1 - q)))
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (645, 1268, 1.46)), (0.5, (650, 1275, 1.48)), (1.0, (632, 1252, 1.40)), (1.6, (632, 1252, 1.40)),
      (2.9, (632, 1252, 1.40)), (3.3, (640, 1262, 1.44)), (4.4, (660, 1262, 1.44)), (5.6, (660, 1262, 1.44)),
      (6.0, (640, 1252, 1.40)), (7.0, (640, 1252, 1.40)), (8.05, (640, 1252, 1.40)), (8.35, (720, 1330, 1.66)),
      (8.75, (722, 1330, 1.66)), (9.05, (640, 1245, 1.40)), (10.6, (640, 1245, 1.40)), (10.9, (650, 1270, 1.48)),
      (11.4, (650, 1268, 1.46)), (11.9, (640, 1235, 1.40)), (12.6, (640, 1215, 1.40)), (13.4, (660, 1182, 1.38)),
      (15.0, (655, 1176, 1.40)), (17.0, (650, 1180, 1.44))]
SHAKES = [(T_SLAPG, 10, 0.25), (T_YANK, 10, 0.25), (T_SIT, 10, 0.25), (T_THUMP, 18, 1.0), (T_SLAM, 30, 0.55)] + \
         [(x, 8, 0.2) for x in FURY] + [(x, 5, 0.15) for x in GB_LAND]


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
    L.append(tv(t))
    L.append(fan_hub())
    L.append(couch_back(t))
    if n["layer"] == "fan_back":
        L.append(draw_nibbo(ctx, n, t))
    L.append(fan_blades(t, False))
    # remote on the seat sits behind Grumpo (= under him)
    rs = remote_state(t, g, n)
    if rs[3] == "seat":
        L.append(remote_svg(rs[0], rs[1], rs[2], 0.9))
    L.append(draw_grumpo(ctx, g, t))
    if n["layer"] == "couch":
        L.append(draw_nibbo(ctx, n, t))
    L.append(couch_front(t))
    # hearts above nibbo
    L.append(hearts_float(n["x"], n["y"] - NR - 30, t, n["hearts"] * (1 - seg(t, T_SLAM - 0.3, T_SLAM)) if n["layer"] == "couch" else 0))
    L.append(table_svg(t))
    if rs[3] == "table":
        L.append(remote_svg(rs[0], rs[1], rs[2], 1.0))
    L.append(bowl_svg(t))
    # hands on top (reaching to the table)
    if rs[3] == "held":
        L.append(remote_svg(rs[0], rs[1], rs[2], 0.9, glow=1 - seg(t, T_CLICK1, T_CLICK1 + 0.3) if t >= T_CLICK1 else 0))
    L.append(hands_only(g["hands"], GFILL, 16))
    if n["layer"] == "couch" or n["layer"] == "air":
        if n["layer"] == "air":
            L.append(draw_nibbo(ctx, n, t))
        L.append(hands_only(n["hands"], NB, 13))
    L.append(fan_blades(t, True))
    if n["layer"] == "fan_front":
        L.append(draw_nibbo(ctx, n, t) + hands_only(n["hands"], NB, 13))
    elif n["layer"] == "fan_back":
        L.append(hands_only(n["hands"], NB, 13))

    FX = []
    FX.append(glint(REMOTE_T[0] + 50, REMOTE_T[1] - 50, seg(t, 0.0, 0.35), 0.9))
    FX.append(speed_lines(GHOME[0] - 140, GHOME[1], 0, 1 - seg(t, 0.05, T_SLAPG)) if t < T_SLAPG else "")
    FX.append(speed_lines(NHOME[0] + 140, NHOME[1], 180, 1 - seg(t, 0.05, T_SLAPN)) if t < T_SLAPN else "")
    FX.append(impact(REMOTE_T[0], REMOTE_T[1] - 20, seg(t, T_SLAPG, T_SLAPG + 0.3)))
    FX.append(impact(REMOTE_T[0], REMOTE_T[1] - 60, seg(t, T_YANK, T_YANK + 0.3), "#ffffff"))
    # IR beam of the first click
    if t >= T_CLICK1 - 0.02 and rs[3] == "held":
        FX.append(ir_beam(rs[0] - 70, rs[1], TVC[0] + 60, TVC[1], seg(t, T_CLICK1 - 0.02, T_CLICK1 + 0.25)))
    FX.append(symbol(NHOME[0], NHOME[1] - NR - 50, "?", seg(t, T_SPIN1 + 0.1, T_SPIN1 + 0.6), "#e8453a"))
    FX.append(symbol(GHOME[0] - 20, GHOME[1] - GR - 60, "!", seg(t, T_IDEA, T_IDEA + 0.45), "#ffb020"))
    # butt clicks: flash where the remote pokes out
    for tc in CLICKS[1:]:
        FX.append(click_flash(REM_SEAT[0] - 52, REM_SEAT[1] - 4 + seat_dip("G", t), seg(t, tc, tc + 0.3), 0.8 if tc != T_SLAM else 1.6))
    FX.append(symbol(GHOME[0] - 10, GHOME[1] - GR - 60, "?", seg(t, T_GSHOCK, T_GSHOCK + 0.5), "#e8453a"))
    FX.append(symbol(GHOME[0] + 10, GHOME[1] - GR - 60, "!", seg(t, T_LEANC + 0.02, T_LEANC + 0.45), "#e8453a"))
    FX.append(symbol(GHOME[0] + 40, GHOME[1] - GR - 60, "?", seg(t, T_FRISK0 + 0.3, T_FRISK1), "#e8453a"))
    # volume blast waves
    if T_THUMP <= t < T_VOL1:
        k = t - T_THUMP
        for j in range(4):
            q = ((k * 2.4 + j * 0.25) % 1)
            r = 90 + q * 520
            FX.append(f'<path d="M{SCR[2]+10 + r*0.15:.1f} {TVC[1]-r*0.55:.1f} Q {SCR[2]+10 + r*0.55:.1f} {TVC[1]:.1f} {SCR[2]+10 + r*0.15:.1f} {TVC[1]+r*0.55:.1f}" '
                      f'fill="none" stroke="#ffffff" stroke-width="{12*(1-q)+3:.1f}" stroke-linecap="round" opacity="{0.9*(1-q):.2f}"/>')
    # nibbo sees the remote
    FX.append(symbol(NHOME[0] + 10, NHOME[1] - NR - 60, "!", seg(t, T_NSEE, T_NSEE + 0.5), "#ffb020"))
    if T_NSEE - 0.1 <= t < NB_LAND[0] - 0.3:
        p = seg(t, T_NSEE - 0.1, T_NSEE + 0.1)
        FX.append(f'<circle cx="{REM_SEAT[0]-20}" cy="{REM_SEAT[1]}" r="{lerp(170, 100, eout(p)):.1f}" fill="none" stroke="#ffd23a" stroke-width="8" stroke-dasharray="20 12" opacity="{p:.2f}"/>')
    FX.append(symbol(GHOME[0] - 10, g["y"] - GR - 50, "!", seg(t, T_GSEE, T_GSEE + 0.5), "#ffb020"))
    # spring dust on landings
    for tl in NB_LAND:
        FX.append(dust(NHOME[0], SEAT + 20, seg(t, tl, tl + 0.4), 0.5))
    # slam
    if T_PEAK <= t < T_SLAM:
        FX.append(speed_v(g["x"], g["y"] - GR, 0.9))
    FX.append(impact(GHOME[0], SEAT, seg(t, T_SLAM, T_SLAM + 0.4)))
    FX.append(dust(GHOME[0], SEAT + 40, seg(t, T_SLAM, T_SLAM + 0.6), 1.1))
    FX.append(dust(NHOME[0], SEAT + 40, seg(t, T_SLAM + 0.02, T_SLAM + 0.6), 0.9))
    if T_SLAM <= t < T_CATCH:
        FX.append(speed_lines(n["x"], n["y"] + 80, -70, 0.9))
    FX.append(impact(*blade_pos(fan_phi(T_CATCH))[:2], seg(t, T_CATCH, T_CATCH + 0.3), "#ffffff"))
    # popcorn flying to grumpo's mouth
    if T_POPFLY0 <= t < T_POPCATCH:
        p = seg(t, T_POPFLY0, T_POPCATCH)
        gx, gy = g["x"], g["y"] + 70
        x, y = arc(p, (BOWL[0] - 20, BOWL[1] - 60), (gx, gy), 260)
        FX.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*720:.0f})">' + popcorn(1.3) + '</g>')
    # popcorn jumping out of the bowl at the slam
    if T_SLAM <= t < T_SLAM + 0.9:
        p = seg(t, T_SLAM, T_SLAM + 0.9)
        rnd = random.Random(11)
        for j in range(7):
            vx = rnd.uniform(-160, 160)
            h = rnd.uniform(160, 300)
            x = BOWL[0] + vx * p
            y = BOWL[1] - 60 - h * 4 * p * (1 - p) + 60 * p
            FX.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*400 + j*50:.0f})">' + popcorn(1.1) + '</g>')
    FX.append(glint(g["x"] + 70, g["y"] - 70, seg(t, T_WINK, T_WINK + 0.5), 0.9))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Only 1 remote.", "WHO WATCHES?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "zoom", 0.8, 1.0); sfx(0.04, "zoom", 0.7, 1.3); sfx(0.05, "shine", 0.5, 1.2)
    sfx(T_SLAPG, "slap", 1.1, 0.9); sfx(T_SLAPN, "slap", 1.0, 1.4); sfx(T_SLAPN + 0.02, "clack", 0.6, 1.2)
    sfx(T_TUG0, "strain", 0.8, 0.9); sfx(T_TUG0 + 0.05, "strain", 0.7, 1.45); sfx(T_TUG0 + 0.1, "creak", 0.5, 1.3)
    sfx(T_YANK, "whoosh", 0.9, 1.0); sfx(T_YANK + 0.02, "pop", 0.7, 1.0)
    sfx(T_YANK + 0.05, "spin_up", 0.6, 1.4); sfx(T_SPIN1, "boing", 0.5, 1.3)
    sfx(T_CLICK1 - 0.02, "click", 0.9, 1.2); sfx(T_CLICK1, "tv_static", 0.8, 1.0); sfx(T_CLICK1 + 0.1, "crowd_roar", 0.25, 1.0)
    sfx(T_CLICK1 + 0.2, "cool", 0.5, 1.0)
    sfx(T_REACH0, "stretch", 0.7, 1.2); sfx(T_REACH0 + 0.4, "strain", 0.6, 1.5); sfx(T_REACH0 + 0.7, "stretch", 0.5, 1.4)
    sfx(T_REACH1, "deflate", 0.5, 1.4)
    sfx(T_IDEA, "ding", 0.7, 1.3)
    sfx(T_PUT, "clack", 0.6, 1.0)
    sfx(T_HOP0, "hop", 0.7, 0.9)
    sfx(T_SIT, "sofa_spring", 0.9, 0.9); sfx(T_SIT, "click", 1.0, 1.0); sfx(T_SIT + 0.02, "tv_static", 0.8, 1.1)
    sfx(T_NJOY, "kiss", 0.5, 1.2); sfx(T_NJOY + 0.05, "shine", 0.5, 1.4)
    sfx(T_GSHOCK, "gasp", 0.6, 0.9); sfx(T_GSUS, "suspense", 0.5, 1.2)
    sfx(T_LEANC, "click", 1.0, 1.1); sfx(T_LEANC + 0.02, "tv_static", 0.8, 0.95); sfx(T_LEANC + 0.15, "sizzle", 0.4, 1.0)
    sfx(T_FRISK0, "rustle", 0.6, 1.2); sfx(T_FRISK0 + 0.3, "rustle", 0.5, 1.4); sfx(T_FRISK0 + 0.15, "innocent_whistle", 0.5, 1.3)
    sfx(T_THUMP - 0.18, "hop", 0.5, 0.8)
    sfx(T_THUMP, "sofa_spring", 0.8, 0.8); sfx(T_THUMP, "click", 1.0, 0.9); sfx(T_THUMP + 0.02, "tv_blare", 1.0, 1.0)
    sfx(T_THUMP + 0.04, "blast", 0.7, 1.2); sfx(T_THUMP + 0.4, "tv_blare", 0.8, 1.05)
    sfx(T_VOL1, "click", 0.9, 1.0); sfx(T_VOL1 + 0.02, "power_off", 0.5, 1.4)
    sfx(T_VOL1 + 0.1, "grumble", 0.8, 0.9)
    for k, tl in enumerate(FURY):
        sfx(tl, "sofa_spring", 0.8, 0.9 + 0.1 * k); sfx(tl, "click", 0.9, 1.0 + 0.1 * k); sfx(tl + 0.02, "tv_static", 0.7, 1.0 + 0.1 * k)
    sfx(FURY[0], "steam", 0.6, 1.0)
    sfx(T_NSEE, "ding", 0.7, 1.5); sfx(T_NSLY, "sneak", 0.6, 1.2)
    for k, tl in enumerate(NB_LAND):
        sfx(tl, "sofa_spring", 0.9, 1.25); sfx(tl + 0.02, "boing", 0.6, 1.4)
    for k, tl in enumerate(GB_LAND):
        sfx(tl, "sofa_spring", 0.8, 0.85); sfx(tl, "click", 0.9, 1.1); sfx(tl + 0.02, "tv_static", 0.6, 1.2); sfx(tl + 0.05, "kiss", 0.4, 1.3)
    sfx(NB_LAND[0] + 0.1, "yelp", 0.5, 0.9); sfx(NB_LAND[2] + 0.1, "yelp", 0.5, 0.85)
    sfx(T_GSEE, "gasp", 0.6, 0.9); sfx(T_EVIL, "laugh", 0.5, 0.75)
    sfx(T_CROUCH, "strain", 0.6, 0.8)
    sfx(T_LIFT, "zoom", 0.9, 0.8); sfx(T_PEAK, "rise", 0.5, 1.0); sfx(T_PEAK + 0.05, "whoosh", 0.8, 0.8)
    sfx(T_SLAM, "thud", 1.2, 0.7); sfx(T_SLAM, "sofa_spring", 1.0, 0.7); sfx(T_SLAM + 0.01, "click", 1.0, 0.9)
    sfx(T_SLAM + 0.03, "crowd_roar", 0.9, 1.0); sfx(T_SLAM + 0.05, "boing", 0.9, 0.8); sfx(T_SLAM + 0.1, "zoom", 0.8, 1.4)
    sfx(T_SLAM + 0.08, "popcorn", 0.6, 1.0)
    sfx(T_CATCH, "clank", 0.8, 1.2); sfx(T_CATCH + 0.05, "yelp", 0.6, 1.5)
    sfx(T_CATCH + 0.1, "fan_spin", 0.8, 1.0); sfx(T_CATCH + 1.5, "fan_spin", 0.8, 1.15)
    sfx(T_CATCH + 3.0, "fan_spin", 0.7, 1.25)
    sfx(T_CHILL, "cool", 0.6, 0.9)
    sfx(T_POPFLY0, "pop", 0.6, 1.4); sfx(T_POPCATCH, "chomp", 0.8, 0.9); sfx(T_POPCATCH + 0.15, "munch", 0.6, 0.9)
    sfx(T_WINK, "shine", 0.7, 1.3); sfx(T_WINK + 0.05, "tweet", 0.4, 1.5)
    sfx(16.4, "yelp", 0.3, 1.6)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
