"""Grumpo & Nibbo — Episode 45: The Bathroom Is Busy — Who's Next? (apartment hallway, 60 fps).

Front view of an apartment hallway: cream striped wallpaper, wood wainscot, plank floor with a red runner,
a blue bathroom door with a frosted window (a reader's silhouette behind it), a toilet-icon plaque and a
red 'occupied' lamp above the frame. A water cooler stands on the right.
'1 thing, 2 people' (the next turn for the only bathroom; both are desperate).
Structure A (3 tries + final). Ending: Nibbo wins.
  0. Both rush to the door and collide, squirming. Grumpo hip-bumps Nibbo into the water cooler.
  1. Try 1: Nibbo squeezes thin into the gap between Grumpo and the door frame; Grumpo leans and Nibbo
     squirts out like a soap bar.
  2. Try 2: Nibbo pours water from cup to cup right next to Grumpo (torture) … then it gets to him too.
     Cups drop, puddle, both hop.
  3. Try 3: both knock; behind the frosted glass the reader just turns a page. Despair.
  F. FLUSH! Lamp turns green, the door opens … out comes a VERY slow tortoise with a newspaper.
     Grumpo carries it aside — Nibbo zips in, SLAM, lamp red. Yellow silhouette opens the newspaper.
     Grumpo knocks: page turn. The cooler goes 'glug' — Grumpo's eyes cross.
Hook: "The bathroom is busy:" / "WHO'S NEXT?"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 21.4
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
GSHADE = "#6a41ba"
NB, NS = "#ffd23c", "#3d2a12"
ND = "#2a1a10"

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


def sway(t, amp, f=1.3, ph=0.0):
    return amp * math.sin(t * f * 2 * math.pi + ph)


def vib(t, k=1.0):
    return 7 * k * math.sin(t * 157), 5 * k * math.cos(t * 131)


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
def g_face(ctx, x, y, s, rot, sx, sy, lid=0.0, look=(0, 0), brows="flat", mouth="frown", bags=0.0, eyes="open", t=0.0):
    ink = INK
    base = GFILL
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>')
    if bags > 0:
        o.append(f'<path d="M-58 44 q20 12 40 0 M18 44 q20 12 40 0" fill="none" stroke="#5b2fa6" stroke-width="6" stroke-linecap="round" opacity="{bags:.2f}"/>')
    if eyes in ("open", "huge"):
        rx, ry, pr = (18, 20, 10) if eyes == "open" else (26, 29, 5)
        for ex in (-38, 38):
            o.append(f'<ellipse cx="{ex}" cy="16" rx="{rx}" ry="{ry}" fill="#fff" stroke="#221c2e" stroke-width="3"/>')
            o.append(f'<circle cx="{ex + 4*math.copysign(1, ex) * (eyes == "open") + lx*8:.1f}" cy="{20 + ly*8 - 4*(eyes == "huge"):.1f}" r="{pr}" fill="{ink}"/>')
            if eyes == "huge":
                o.append(f'<circle cx="{ex + 3 + lx*8:.1f}" cy="{12 + ly*8:.1f}" r="2.5" fill="#fff"/>')
            if lid > 0.01:
                cid = ctx.uid("lc")
                ctx.defs.append(f'<clipPath id="{cid}"><ellipse cx="{ex}" cy="16" rx="{rx+2}" ry="{ry+2}"/></clipPath>')
                yl = 16 - ry - 2 + (2 * ry + 4) * lid
                o.append(f'<g clip-path="url(#{cid})"><rect x="{ex-rx-4}" y="{16-ry-6}" width="{2*rx+8}" height="{yl-(16-ry-6):.1f}" fill="{GSHADE}"/></g>')
                hw = rx * math.sqrt(max(0.0, 1 - ((yl - 16) / (ry + 2)) ** 2)) if abs(yl - 16) < ry + 2 else 0
                if hw > 1:
                    o.append(f'<path d="M{ex-hw:.1f} {yl:.1f} H{ex+hw:.1f}" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>')
    elif eyes == "closed":       # sleeping (U)
        o.append(f'<path d="M-56 18 q18 12 36 0 M20 18 q18 12 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif eyes == "happy":        # ^ ^
        o.append(f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif eyes == "squeeze":
        o.append(f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    # brows (always two separate strokes)
    B = {"flat": "M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12",
         "angry": "M-76 -36 L -20 -6 M76 -36 L 20 -6",
         "up": "M-72 -42 Q -44 -58 -16 -44 M72 -42 Q 44 -58 16 -44",
         "droopy": "M-70 -12 Q -46 -26 -18 -22 M70 -12 Q 46 -26 18 -22",
         "high": "M-74 -52 Q -42 -74 -10 -54 M10 -54 Q 42 -74 74 -52"}
    if brows in B:
        o.append(f'<path d="{B[brows]}" fill="none" stroke="{ink}" stroke-width="{18 if brows == "angry" else 15}" stroke-linecap="round"/>')
    # mouths
    if mouth == "frown":
        o.append(f'<path d="M-34 76 q34 -26 68 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif mouth == "flat":
        o.append(f'<path d="M-24 72 h48" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif mouth == "o":
        o.append(f'<ellipse cx="0" cy="78" rx="16" ry="18" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif mouth == "snore":
        k = 0.7 + 0.3 * math.sin(t * 5)
        o.append(f'<ellipse cx="6" cy="76" rx="{10*k:.1f}" ry="{12*k:.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif mouth == "smile":
        o.append(f'<path d="M-32 64 q34 26 66 -6" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif mouth == "smug":
        o.append(f'<path d="M-30 66 q34 22 64 -10" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif mouth == "laugh":
        o.append(f'<path d="M-44 56 Q 0 64 44 56 Q 40 106 0 106 Q -40 106 -44 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M-26 94 q26 -14 52 0 q-8 10 -26 10 q-18 0 -26 -10z" fill="#ff7a8a"/>')
    elif mouth == "teeth":
        o.append(f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif mouth == "grin":       # huge hyper grin
        o.append(f'<path d="M-58 52 Q 0 64 58 52 Q 52 116 0 116 Q -52 116 -58 52Z" fill="#fff" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-54 82 Q 0 92 54 82 M-28 56 v56 M0 60 v56 M28 56 v56" stroke="{ink}" stroke-width="4" fill="none"/>')
    elif mouth == "sip":
        o.append(f'<circle cx="0" cy="74" r="10" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>'
                 f'<ellipse cx="-58" cy="62" rx="20" ry="16" fill="{GSHADE}" opacity="0.6"/><ellipse cx="58" cy="62" rx="20" ry="16" fill="{GSHADE}" opacity="0.6"/>')
    elif mouth == "wavy":
        o.append(f'<path d="M-36 76 q9 -9 18 0 t18 0 t18 0 t18 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif mouth == "yawn":
        o.append(f'<ellipse cx="0" cy="80" rx="26" ry="32" fill="#4a0a14" stroke="{ink}" stroke-width="7"/><ellipse cx="0" cy="96" rx="14" ry="9" fill="#ff7a8a"/>')
    o.append('</g>')
    return "".join(o)


def n_face(ctx, x, y, r, rot, sx, sy, lid=0.0, look=(0, 0), brows="none", mouth="smile", bags=0.0, eyes="open", t=0.0):
    f = r / 48 * 1.05
    d = ND
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    if bags > 0:
        o.append(f'<path d="M-22 9 q8 5 16 0 M6 9 q8 5 16 0" fill="none" stroke="#c08a2a" stroke-width="3" stroke-linecap="round" opacity="{bags:.2f}"/>')
    if eyes == "open":
        for ex in (-14, 14):
            cx, cy = ex + lx * 4, -4 + ly * 3
            o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="6" ry="8" fill="{d}"/><circle cx="{cx+2:.1f}" cy="{cy-3:.1f}" r="2.2" fill="#fff"/>')
            if lid > 0.01:
                cid = ctx.uid("nl")
                ctx.defs.append(f'<clipPath id="{cid}"><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="7.5" ry="9.5"/></clipPath>')
                yl = cy - 9.5 + 19 * lid
                o.append(f'<g clip-path="url(#{cid})"><rect x="{cx-9:.1f}" y="{cy-11:.1f}" width="18" height="{yl-(cy-11):.1f}" fill="#f2b62a"/></g>')
                hw = 7.5 * math.sqrt(max(0.0, 1 - ((yl - cy) / 9.5) ** 2))
                if hw > 0.5:
                    o.append(f'<path d="M{cx-hw-1:.1f} {yl:.1f} H{cx+hw+1:.1f}" stroke="{d}" stroke-width="3" stroke-linecap="round"/>')
    elif eyes == "huge":
        for ex in (-15, 15):
            o.append(f'<circle cx="{ex}" cy="-5" r="12" fill="#fff" stroke="{d}" stroke-width="3"/><circle cx="{ex + lx*3:.1f}" cy="{-5 + ly*3:.1f}" r="4" fill="{d}"/>')
    elif eyes == "closed":
        o.append(f'<path d="M-21 -6 q7 7 14 0 M7 -6 q7 7 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif eyes == "happy":
        o.append(f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif eyes == "squeeze":
        o.append(f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    B = {"angry": "M-24 -20 l14 6 M24 -20 l-14 6", "worried": "M-24 -16 l12 -5 M24 -16 l-12 -5",
         "up": "M-23 -22 q8 -6 14 -2 M23 -22 q-8 -6 -14 -2", "droopy": "M-24 -14 q8 -5 14 -4 M24 -14 q-8 -5 -14 -4"}
    if brows in B:
        o.append(f'<path d="{B[brows]}" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    if mouth == "smile":
        o.append(f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif mouth == "frown":
        o.append(f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif mouth == "flat":
        o.append(f'<path d="M-7 14 h14" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif mouth == "o":
        o.append(f'<ellipse cx="0" cy="16" rx="6" ry="8" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif mouth == "snore":
        k = 0.7 + 0.3 * math.sin(t * 5 + 1)
        o.append(f'<ellipse cx="-2" cy="15" rx="{4.5*k:.1f}" ry="{5.5*k:.1f}" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>')
    elif mouth == "joy":
        o.append(f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif mouth == "strain":
        o.append(f'<rect x="-11" y="10" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>')
    elif mouth == "sly":
        o.append(f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif mouth == "wavy":
        o.append(f'<path d="M-12 14 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif mouth == "grin":
        o.append(f'<path d="M-20 6 Q 0 10 20 6 Q 18 28 0 28 Q -18 28 -20 6Z" fill="#fff" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 f'<path d="M-19 16 Q 0 19 19 16 M-8 7 v20 M8 7 v20" stroke="{d}" stroke-width="2" fill="none"/>')
    elif mouth == "sip":
        o.append(f'<circle cx="0" cy="14" r="4" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>'
                 '<ellipse cx="-22" cy="10" rx="8" ry="6" fill="#ffb02a" opacity="0.7"/><ellipse cx="22" cy="10" rx="8" ry="6" fill="#ffb02a" opacity="0.7"/>')
    elif mouth == "yawn":
        o.append(f'<ellipse cx="0" cy="17" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="3"/><ellipse cx="0" cy="23" rx="5" ry="3.5" fill="#ff8a9a"/>')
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


def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def bubble(x, y, r, op=1.0):
    if r <= 1:
        return ""
    return (f'<g opacity="{op:.2f}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#bfe9ff" fill-opacity="0.45" stroke="#ffffff" stroke-width="{max(2, r*0.08):.1f}"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="#6ab8e0" stroke-width="2" opacity="0.6"/>'
            f'<ellipse cx="{x - r*0.38:.1f}" cy="{y - r*0.42:.1f}" rx="{r*0.22:.1f}" ry="{r*0.12:.1f}" fill="#fff" opacity="0.9" transform="rotate(-35 {x - r*0.38:.1f} {y - r*0.42:.1f})"/></g>')


def pop_burst(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = [f'<g opacity="{1-p:.2f}">']
    for k in range(10):
        a = math.radians(k * 36 + 10)
        r0, r1 = (30 + 90 * p) * s, (50 + 120 * p) * s
        o.append(f'<line x1="{x + r0*math.cos(a):.1f}" y1="{y + r0*math.sin(a):.1f}" x2="{x + r1*math.cos(a):.1f}" y2="{y + r1*math.sin(a):.1f}" stroke="#bfe9ff" stroke-width="8" stroke-linecap="round"/>')
        o.append(f'<circle cx="{x + (r1+14)*math.cos(a+0.2):.1f}" cy="{y + (r1+14)*math.sin(a+0.2):.1f}" r="{6*(1-p)+2:.1f}" fill="#ffffff" stroke="#6ab8e0" stroke-width="2"/>')
    o.append('</g>')
    return "".join(o)


def zap(x0, y0, x1, y1, t, op=1.0):
    pts = []
    n = 7
    rnd = random.Random(int(t * 20))
    for k in range(n + 1):
        q = k / n
        px, py = lerp(x0, x1, q), lerp(y0, y1, q)
        if 0 < k < n:
            py += rnd.uniform(-16, 16)
        pts.append(f"{px:.1f},{py:.1f}")
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="#fff36a" stroke-width="10" stroke-linejoin="round" opacity="{op:.2f}"/>'
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" opacity="{op:.2f}"/>')


def drop(x, y, s=1.0, op=1.0):
    return (f'<path transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" d="M0 -14 Q 10 0 0 8 Q -10 0 0 -14Z" fill="#8fd8ff" stroke="#2a7ab0" stroke-width="2.5" opacity="{op:.2f}"/>')


def steam_puffs(x, y, t, a=1.0, w=30, n=3):
    if a <= 0:
        return ""
    o = []
    for k in range(n):
        q = (t * 0.9 + k / n) % 1
        o.append(f'<path d="M{x + (k-1)*w*0.6 + 10*math.sin(q*7+k):.1f} {y - q*110:.1f} q -12 -16 0 -32 q 12 -16 0 -32" fill="none" stroke="#ffffff" stroke-width="{8*(1-q)+2:.1f}" stroke-linecap="round" opacity="{a*0.8*(1-q):.2f}"/>')
    return "".join(o)




# ---------------------------------------------------------------- layout
FLOOR = 1500.0
GY = FLOOR - GR
NY = FLOOR - NR
DX0, DX1, DTOP = 290.0, 570.0, 870.0
DC = (DX0 + DX1) / 2
WX0, WX1, WY0, WY1 = 345.0, 515.0, 930.0, 1080.0
LAMP = (430.0, 812.0)
HANDLE = (536.0, 1215.0)
CX = 880.0            # water cooler centre
TAP = (862.0, 1292.0)
CUPS = (962.0, 1250.0)

# ---------------------------------------------------------------- times
T_COL = 0.45
T_WIND, T_HIP, T_HIT = 1.18, 1.35, 1.62
T_SQ0, T_SQ1 = 2.70, 3.05
T_LEAN, T_POPN, T_LAND1 = 3.52, 3.74, 4.48
T_IDEA = 5.05
T_HOP1 = (5.25, 5.55)
T_CUPGRAB = 5.70
T_TAP0, T_TAP1 = 5.92, 6.62
T_HEAR = 6.12
T_HOP2 = (6.66, 6.96)
T_POUR0, T_POUR1 = 7.02, 8.40
T_OWN = 8.30
T_DROP = 8.62
T_SPLASH = 8.80
T_NOD = 9.72
T_KN0, T_KN1 = 10.02, 10.72
T_PAGE1 = 11.05
T_SIGH = 11.92
T_FLUSH = 12.50
T_GREEN = 13.00
T_BACK = (13.15, 13.40)
T_OPEN0, T_OPEN1 = 13.42, 13.78
T_TUR0 = 13.80
T_BUMPT = 14.25
T_TAPPY0, T_TAPPY1 = 14.60, 15.38
T_GHOP = (15.38, 15.64)
T_LIFT0, T_LIFT1 = 15.82, 16.02
T_WALK0, T_WALK1 = 16.04, 16.60
T_SET = 16.80
T_NZIP0, T_NZIP1, T_NIN = 15.98, 16.22, 16.42
T_CLOSE0, T_SLAM = 16.44, 16.58
T_DUST0, T_DUST1 = 16.84, 17.06
T_TURN = 17.08
T_SHOCK = 17.20
T_NPAPER = 17.30
T_GHOP2 = (17.62, 17.98)
T_KN2a, T_KN2b = 18.02, 18.52
T_PAGE2 = 18.70
T_GLUG = 19.12
T_END = 20.30


def urg_wobble(t, u, ph=0.0):
    """urgency squirm: (dy, sx, sy, rot)"""
    if u <= 0:
        return 0.0, 1.0, 1.0, 0.0
    a = abs(math.sin(t * 19 + ph))
    return -7 * u * a, 1 + 0.035 * u * math.sin(t * 38 + ph), 1 - 0.035 * u * math.sin(t * 38 + ph), 3 * u * math.sin(t * 13 + ph)


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#140c22" stop-opacity="0"/><stop offset="1" stop-color="#140c22" stop-opacity="0.34"/></radialGradient>'
    '<pattern id="paper" width="64" height="64" patternUnits="userSpaceOnUse"><rect width="64" height="64" fill="#f4dcae"/>'
    '<rect x="0" width="22" height="64" fill="#efd29e"/><circle cx="43" cy="16" r="4" fill="#e8c48a"/><circle cx="43" cy="48" r="4" fill="#e8c48a"/></pattern>'
    '<linearGradient id="wains" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b97848"/><stop offset="1" stop-color="#9c6238"/></linearGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a56a3e"/><stop offset="1" stop-color="#8a5530"/></linearGradient>'
    '<linearGradient id="doorg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4b8cc4"/><stop offset="1" stop-color="#3a76ad"/></linearGradient>'
    '<linearGradient id="frost" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdf7e0"/><stop offset="1" stop-color="#f2e6bc"/></linearGradient>'
    '<filter id="blur8" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4.5"/></filter>'
    '<linearGradient id="bottle" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7cc6f0" stop-opacity="0.85"/><stop offset="0.4" stop-color="#c9ecff" stop-opacity="0.9"/><stop offset="1" stop-color="#5fb0e0" stop-opacity="0.85"/></linearGradient>'
    '<linearGradient id="tilesg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe3e6"/><stop offset="1" stop-color="#9ccfd4"/></linearGradient>'
    '<radialGradient id="lampR"><stop offset="0" stop-color="#ff6a5a" stop-opacity="0.75"/><stop offset="1" stop-color="#ff6a5a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="lampG"><stop offset="0" stop-color="#5fe08a" stop-opacity="0.75"/><stop offset="1" stop-color="#5fe08a" stop-opacity="0"/></radialGradient>'
)


# ---------------------------------------------------------------- props
def toilet_icon(x, y, s=1.0, col="#ffffff", st=OL):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">'
            f'<rect x="-22" y="-34" width="18" height="34" rx="4" fill="{col}" stroke="{st}" stroke-width="4"/>'
            f'<path d="M-6 -4 H 26 Q 26 22 4 26 L 6 36 H -14 L -12 22 Q -20 14 -20 -4Z" fill="{col}" stroke="{st}" stroke-width="4" stroke-linejoin="round"/></g>')


def cup_svg(x, y, rot=0.0, fill=0.0, s=1.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})">']
    if fill > 0:
        h = 34 * fill
        o.append(f'<path d="M{-17+4*(1-fill)*0:.1f} {20-h:.1f} L17 {20-h:.1f} L14 20 L-14 20Z" fill="#8fd8ff"/>')
    o.append(f'<path d="M-19 -18 L19 -18 L14 22 L-14 22Z" fill="#ffffff" fill-opacity="{0.55 if fill>0 else 1:.2f}" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>'
             '<path d="M-17 -6 L17 -6" stroke="#4ab0e8" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def cooler_svg(t, wob=0.0, glug=0.0):
    x = CX
    o = []
    o.append(shadow(x, FLOOR + 4, 90))
    # cabinet
    o.append(f'<rect x="{x-62}" y="1205" width="124" height="{FLOOR-1205}" rx="12" fill="#e9eef3" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{x+30}" y="1211" width="26" height="{FLOOR-1217}" rx="6" fill="#cfd8e2"/>')
    o.append(f'<rect x="{x-44}" y="1250" width="88" height="70" rx="10" fill="#d6dee7" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<rect x="{x-46}" y="1352" width="92" height="16" rx="5" fill="#9aa6b4" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M{x-40} 1400 h80 M{x-40} 1430 h80" stroke="#c3ccd6" stroke-width="5"/>')
    # taps
    for k, (tx, col) in enumerate(((TAP[0], "#3a8fe0"), (x + 22, "#e8453a"))):
        o.append(f'<rect x="{tx-9}" y="1276" width="18" height="26" rx="5" fill="{col}" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="{tx-5}" y="1300" width="10" height="10" rx="2" fill="#9aa6b4" stroke="{OL}" stroke-width="3"/>')
    # cup dispenser
    o.append(f'<rect x="{x+62}" y="1226" width="34" height="150" rx="8" fill="#dfe8ef" fill-opacity="0.9" stroke="{OL}" stroke-width="5"/>')
    for k in range(5):
        o.append(f'<path d="M{x+66} {1360-k*24} h26" stroke="#ffffff" stroke-width="10"/><path d="M{x+66} {1356-k*24} h26" stroke="#4ab0e8" stroke-width="3"/>')
    # bottle (wobble)
    rot = wob * 6 * math.sin(t * 30)
    o.append(f'<g transform="rotate({rot:.2f} {x} 1205)">')
    o.append(f'<path d="M{x-16} 1205 L{x-16} 1180 Q {x-60} 1172 {x-60} 1130 L{x-60} 1030 Q {x-60} 1000 {x-30} 996 L{x+30} 996 Q {x+60} 1000 {x+60} 1030 L{x+60} 1130 Q {x+60} 1172 {x+16} 1180 L{x+16} 1205Z" fill="url(#bottle)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    wl = 1020 + 3 * math.sin(t * 4) + wob * 8 * math.sin(t * 25)
    o.append(f'<path d="M{x-54} {wl:.1f} Q {x} {wl+8:.1f} {x+54} {wl:.1f}" stroke="#ffffff" stroke-width="5" fill="none" opacity="0.8"/>')
    o.append(f'<path d="M{x-60} 1070 h120 M{x-60} 1112 h120" stroke="#3a8fd0" stroke-width="4" opacity="0.5"/>')
    o.append(f'<rect x="{x-44}" y="1030" width="12" height="90" rx="6" fill="#ffffff" opacity="0.55"/>')
    if glug > 0:
        for k in range(5):
            q = (glug * 1.6 + k / 5) % 1
            bx = x + 12 * math.sin(k * 2.1 + q * 5)
            o.append(f'<circle cx="{bx:.1f}" cy="{1176 - q*150:.1f}" r="{7 + 9*q:.1f}" fill="#ffffff" fill-opacity="0.5" stroke="#2a7ab0" stroke-width="3" opacity="{min(1, glug*4)*(1-q*0.6):.2f}"/>')
    o.append('</g>')
    return "".join(o)


def turtle(x, yb, s=1.0, dirn=1, legs=0.0, lid=0.55, look=(0, 0), paper="back", blink=0.0, head_out=1.0, op=1.0):
    o = [f'<g transform="translate({x:.1f} {yb:.1f}) scale({s*dirn:.3f} {s:.3f})" opacity="{op:.2f}">']
    # legs
    for k, lx in enumerate((-46, -16, 22, 50)):
        ph = math.sin(legs * 2 * math.pi + k * 1.6)
        o.append(f'<ellipse cx="{lx + 6*ph:.1f}" cy="-8" rx="14" ry="12" fill="#9cc860" stroke="{OL}" stroke-width="4.5"/>')
    # head + neck
    hx, hy = 64 + 14 * head_out, -30
    o.append(f'<path d="M40 -22 Q {hx-10:.1f} {hy+6:.1f} {hx:.1f} {hy:.1f}" stroke="{OL}" stroke-width="28" stroke-linecap="round" fill="none"/>'
             f'<path d="M40 -22 Q {hx-10:.1f} {hy+6:.1f} {hx:.1f} {hy:.1f}" stroke="#a6cf6a" stroke-width="18" stroke-linecap="round" fill="none"/>')
    o.append(f'<ellipse cx="{hx+6:.1f}" cy="{hy-6:.1f}" rx="28" ry="24" fill="#a6cf6a" stroke="{OL}" stroke-width="5"/>')
    ex, ey = hx + 14 + look[0] * 3, hy - 12 + look[1] * 3
    if blink > 0.5:
        o.append(f'<path d="M{ex-8:.1f} {ey:.1f} q8 6 16 0" stroke="{ND}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    else:
        o.append(f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="7" ry="9" fill="#fff" stroke="{OL}" stroke-width="2.5"/><circle cx="{ex+2:.1f}" cy="{ey+1:.1f}" r="4" fill="{ND}"/>')
        if lid > 0:
            yl = ey - 9 + 18 * lid
            o.append(f'<path d="M{ex-9:.1f} {ey-11:.1f} H{ex+9:.1f} V{yl:.1f} H{ex-9:.1f}Z" fill="#8cbc55"/><path d="M{ex-8:.1f} {yl:.1f} H{ex+8:.1f}" stroke="{ND}" stroke-width="3" stroke-linecap="round"/>')
    o.append(f'<path d="M{hx+10:.1f} {hy+6:.1f} q10 5 20 -2" stroke="{ND}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    # shell
    o.append(f'<path d="M-74 -8 Q -78 -96 0 -100 Q 78 -96 74 -8Z" fill="#5d9e45" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append('<path d="M-22 -70 L22 -70 L34 -40 L14 -16 L-14 -16 L-34 -40Z" fill="#78b85a" stroke="#3f7a33" stroke-width="4" stroke-linejoin="round"/>'
             '<path d="M-34 -40 L-62 -46 M34 -40 L62 -46 M-22 -70 L-36 -88 M22 -70 L36 -88 M-14 -16 L-22 -8 M14 -16 L22 -8" stroke="#3f7a33" stroke-width="4"/>'
             '<ellipse cx="-30" cy="-78" rx="16" ry="7" fill="#fff" opacity="0.35" transform="rotate(-25 -30 -78)"/>')
    o.append(f'<rect x="-82" y="-14" width="164" height="16" rx="8" fill="#8cc05a" stroke="{OL}" stroke-width="5"/>')
    if paper == "back":
        o.append(f'<g transform="translate(-6 -100) rotate(-8)"><rect x="-38" y="-12" width="76" height="22" rx="3" fill="#f4f1ea" stroke="{OL}" stroke-width="4"/>'
                 '<path d="M-30 -4 h26 M-30 3 h40 M8 -4 h20" stroke="#9a96a8" stroke-width="3"/></g>')
    elif paper == "read":
        o.append(f'<g transform="translate({hx+30:.1f} {hy-14:.1f})"><rect x="-6" y="-46" width="62" height="70" rx="3" fill="#f4f1ea" stroke="{OL}" stroke-width="4"/>'
                 '<path d="M2 -36 h44 M2 -26 h44 M2 -16 h30 M2 -4 h44 M2 6 h38" stroke="#9a96a8" stroke-width="3.5"/></g>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- set
def hallway(t):
    o = []
    o.append(f'<rect x="-900" y="300" width="2900" height="{FLOOR-300+4}" fill="url(#paper)"/>')
    # crown shade
    o.append(f'<rect x="-900" y="300" width="2900" height="60" fill="#e4c48e" opacity="0.6"/>')
    # wainscot
    o.append(f'<rect x="-900" y="1238" width="2900" height="{FLOOR-1238}" fill="url(#wains)"/>')
    for x in range(-880, 2000, 170):
        o.append(f'<rect x="{x+16}" y="1272" width="138" height="{FLOOR-1272-34}" rx="6" fill="none" stroke="#86522c" stroke-width="5"/>'
                 f'<path d="M{x+20} 1276 h130" stroke="#d59a64" stroke-width="3" opacity="0.7"/>')
    o.append(f'<rect x="-900" y="1226" width="2900" height="22" fill="#d9965c" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-900" y="{FLOOR-26}" width="2900" height="26" fill="#f2ead8" stroke="{OL}" stroke-width="5"/>')
    # floor
    o.append(f'<rect x="-900" y="{FLOOR}" width="2900" height="900" fill="url(#floorg)" stroke="{OL}" stroke-width="5"/>')
    for k in range(9):
        y = FLOOR + 30 + k * 46
        off = (k % 2) * 120
        o.append(f'<path d="M-900 {y} H2000" stroke="#7a4826" stroke-width="3" opacity="0.6"/>')
        for x in range(-900 + off, 2000, 240):
            o.append(f'<path d="M{x} {y-46} V{y}" stroke="#7a4826" stroke-width="3" opacity="0.5"/>')
    # runner rug
    o.append(f'<path d="M-900 {FLOOR+40} H2000 V{FLOOR+150} H-900Z" fill="#c8443c" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-900 {FLOOR+58} H2000 M-900 {FLOOR+132} H2000" stroke="#f2c14e" stroke-width="5" stroke-dasharray="26 14"/>')
    # picture frame (mountain)
    o.append(f'<g transform="translate(110 1010)"><rect x="-86" y="-70" width="172" height="130" rx="6" fill="#d9965c" stroke="{OL}" stroke-width="6"/>'
             '<rect x="-70" y="-54" width="140" height="98" fill="#a8dcf5"/>'
             '<path d="M-70 44 L-20 -18 L6 14 L30 -8 L70 44Z" fill="#6aa86a" stroke="#3f6a3f" stroke-width="3"/>'
             '<path d="M-28 -8 L-20 -18 L-12 -8Z" fill="#fff"/><circle cx="40" cy="-30" r="12" fill="#fff3b0"/></g>')
    o.append(f'<path d="M110 940 L80 900 M110 940 L140 900" stroke="{OL}" stroke-width="3"/><circle cx="110" cy="898" r="6" fill="#d9965c" stroke="{OL}" stroke-width="3"/>')
    # plant far left
    o.append(f'<g transform="translate(-60 {FLOOR})"><path d="M-40 0 L-34 -80 L34 -80 L40 0Z" fill="#d86a3c" stroke="{OL}" stroke-width="6"/>'
             '<path d="M0 -80 Q -60 -160 -50 -230 M0 -80 Q 10 -190 -4 -260 M0 -80 Q 50 -170 64 -220" stroke="#3f8a3f" stroke-width="10" fill="none" stroke-linecap="round"/>'
             '<ellipse cx="-50" cy="-230" rx="22" ry="34" fill="#5aa957" stroke="{OL}" stroke-width="4" transform="rotate(-20 -50 -230)"/>'
             '<ellipse cx="-4" cy="-262" rx="22" ry="36" fill="#5aa957" stroke="{OL}" stroke-width="4"/>'
             '<ellipse cx="64" cy="-222" rx="22" ry="34" fill="#5aa957" stroke="{OL}" stroke-width="4" transform="rotate(24 64 -222)"/></g>'.replace("{OL}", OL))
    # wall clock right
    o.append(f'<g transform="translate(1080 980)"><circle r="56" fill="#fff" stroke="{OL}" stroke-width="7"/>'
             f'<path d="M0 0 V-36 M0 0 L26 10" stroke="{OL}" stroke-width="6" stroke-linecap="round"/></g>')
    return "".join(o)


def lamp_svg(state):
    x, y = LAMP
    col = {"red": "#ff4a3a", "green": "#3fd06a"}[state]
    glow = "lampR" if state == "red" else "lampG"
    return (f'<circle cx="{x}" cy="{y}" r="110" fill="url(#{glow})"/>'
            f'<rect x="{x-60}" y="{y-30}" width="120" height="58" rx="14" fill="#2c2838" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-48}" y="{y-20}" width="96" height="38" rx="9" fill="{col}"/>'
            f'<rect x="{x-44}" y="{y-17}" width="40" height="8" rx="4" fill="#fff" opacity="0.4"/>'
            + toilet_icon(x + 2, y + 2, 0.5, "#ffffff", "#ffffff"))


def interior(t):
    o = [f'<rect x="{DX0}" y="{DTOP}" width="{DX1-DX0}" height="{FLOOR-DTOP}" fill="url(#tilesg)"/>']
    for y in range(int(DTOP) + 40, 1440, 40):
        o.append(f'<path d="M{DX0} {y} H{DX1}" stroke="#ffffff" stroke-width="3" opacity="0.7"/>')
    for x in range(int(DX0) + 40, int(DX1), 40):
        o.append(f'<path d="M{x} {DTOP} V1440" stroke="#ffffff" stroke-width="3" opacity="0.7"/>')
    o.append(f'<rect x="{DX0}" y="1440" width="{DX1-DX0}" height="{FLOOR-1440}" fill="#7fb8c0"/>')
    o.append(f'<path d="M{DX0} 1440 H{DX1}" stroke="{OL}" stroke-width="4"/>')
    # toilet (back)
    tx = 470
    o.append(f'<rect x="{tx-42}" y="1240" width="84" height="84" rx="10" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{tx-30}" y="1252" width="20" height="8" rx="3" fill="#c9d3dc"/>'
             f'<path d="M{tx-62} 1330 H{tx+62} Q {tx+60} 1388 {tx+20} 1398 L{tx+24} 1440 H{tx-24} L{tx-20} 1398 Q {tx-60} 1388 {tx-62} 1330Z" fill="#ffffff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<rect x="{tx-66}" y="1322" width="132" height="14" rx="7" fill="#eef3f7" stroke="{OL}" stroke-width="4"/>')
    # roll holder
    o.append(f'<path d="M330 1250 h26" stroke="#9aa6b4" stroke-width="6"/><rect x="326" y="1252" width="34" height="34" rx="8" fill="#ffffff" stroke="{OL}" stroke-width="4"/>')
    # inner shadow
    o.append(f'<rect x="{DX0}" y="{DTOP}" width="{DX1-DX0}" height="{FLOOR-DTOP}" fill="#0e2030" opacity="0.18"/>')
    return "".join(o)


def silhouette(t, who, paper_up, flip):
    """frosted window content."""
    if who is None:
        return ""
    o = [f'<g filter="url(#blur8)">']
    cx = (WX0 + WX1) / 2
    if who == "turtle":
        o.append(f'<path d="M{cx-70} 1110 Q {cx-70} 1030 {cx} 1026 Q {cx+70} 1030 {cx+70} 1110Z" fill="#2f6a2a" opacity="0.92"/>')
        o.append(f'<ellipse cx="{cx+56}" cy="1010" rx="24" ry="22" fill="#3f7a33" opacity="0.92"/>')
    else:
        o.append(f'<circle cx="{cx-4}" cy="1060" r="62" fill="#e0a810" opacity="0.95"/>')
    if paper_up > 0:
        py = lerp(1110, 990, paper_up)
        o.append(f'<g transform="translate({cx+6:.1f} {py:.1f}) scale({flip:.2f} 1)"><rect x="-58" y="-34" width="116" height="78" fill="#6a6578" opacity="0.92"/>'
                 '<path d="M0 -34 V44" stroke="#6a6578" stroke-width="5" opacity="0.8"/></g>')
    o.append('</g>')
    return "".join(o)


def door_svg(t, op, who, paper_up, flip, lamp):
    o = []
    # frame
    o.append(f'<rect x="{DX0-28}" y="{DTOP-28}" width="{DX1-DX0+56}" height="{FLOOR-DTOP+28}" rx="6" fill="#f7f2e8" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{DX0-28}" y="{DTOP-28}" width="12" height="{FLOOR-DTOP+28}" fill="#e2d9c6"/>')
    if op > 0:
        o.append(interior(t))
    o.append(f'<rect x="{DX0}" y="{DTOP}" width="{DX1-DX0}" height="{FLOOR-DTOP}" fill="none" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def door_panel(t, op, who, paper_up, flip):
    o = []
    if op <= 0.001:
        o.append(f'<rect x="{DX0+3}" y="{DTOP+3}" width="{DX1-DX0-6}" height="{FLOOR-DTOP-6}" fill="url(#doorg)" stroke="{OL}" stroke-width="5"/>')
        o.append(f'<rect x="{DX0+3}" y="{DTOP+3}" width="16" height="{FLOOR-DTOP-6}" fill="#6aa6d8" opacity="0.6"/>')
        # window
        o.append(f'<rect x="{WX0}" y="{WY0}" width="{WX1-WX0}" height="{WY1-WY0}" rx="12" fill="url(#frost)"/>')
        cid = "winclip"
        o.append(f'<clipPath id="{cid}"><rect x="{WX0}" y="{WY0}" width="{WX1-WX0}" height="{WY1-WY0}" rx="12"/></clipPath>')
        o.append(f'<g clip-path="url(#{cid})">{silhouette(t, who, paper_up, flip)}'
                 + "".join(f'<path d="M{WX0 + k*30 - 40} {WY1} L{WX0 + k*30 + 20} {WY0}" stroke="#ffffff" stroke-width="6" opacity="0.35"/>' for k in range(8))
                 + '</g>')
        o.append(f'<rect x="{WX0}" y="{WY0}" width="{WX1-WX0}" height="{WY1-WY0}" rx="12" fill="none" stroke="{OL}" stroke-width="6"/>')
        # lower panels
        o.append(f'<rect x="{DX0+40}" y="1250" width="{DX1-DX0-80}" height="210" rx="10" fill="none" stroke="#2c5f8c" stroke-width="6"/>'
                 f'<rect x="{DX0+52}" y="1262" width="{DX1-DX0-104}" height="186" rx="8" fill="#4383bb"/>')
        # plaque
        o.append(f'<rect x="{DC-34}" y="1110" width="68" height="74" rx="12" fill="#f7f2e8" stroke="{OL}" stroke-width="5"/>' + toilet_icon(DC + 2, 1148, 0.85, "#4b8cc4"))
        # handle
        hx, hy = HANDLE
        o.append(f'<rect x="{hx-12}" y="{hy-40}" width="24" height="80" rx="10" fill="#d8b04a" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{hx} {hy-8} h-52" stroke="{OL}" stroke-width="18" stroke-linecap="round"/><path d="M{hx} {hy-8} h-52" stroke="#f2cc5a" stroke-width="9" stroke-linecap="round"/>'
                 f'<circle cx="{hx}" cy="{hy+22}" r="7" fill="{ "#e8453a" if who else "#3fd06a"}" stroke="{OL}" stroke-width="3"/>')
    else:
        xr = lerp(DX1, DX0 + 56, op)
        d = 34 * op
        col = mix_hex("#4b8cc4", "#2f6696", op)
        o.append(f'<path d="M{DX0} {DTOP} L{xr:.1f} {DTOP+d:.1f} L{xr:.1f} {FLOOR-d:.1f} L{DX0} {FLOOR}Z" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
        wx0 = lerp(WX0, DX0 + 14, op)
        wx1 = lerp(WX1, DX0 + 46, op)
        o.append(f'<path d="M{wx0:.1f} {WY0+d*0.3:.1f} L{wx1:.1f} {WY0+d*0.8:.1f} L{wx1:.1f} {WY1-d*0.6:.1f} L{wx0:.1f} {WY1-d*0.2:.1f}Z" fill="#f2e6bc" stroke="{OL}" stroke-width="4"/>')
        hx = lerp(HANDLE[0], xr - 12, op)
        o.append(f'<rect x="{hx-6:.1f}" y="{HANDLE[1]-30}" width="12" height="60" rx="5" fill="#d8b04a" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


# ---------------------------------------------------------------- characters
def g_state(t):
    g = dict(x=DC, y=GY, rot=0.0, sx=1.0, sy=1.0, lid=0.0, look=(0, 0), brows="flat", mouth="frown", eyes="open",
             hands=[None, None], u=0.5, sweat=0.0, back=False)
    if t < T_COL:
        p = eout(seg(t, 0.0, T_COL))
        g["x"] = lerp(240, 318, p)
        g["rot"] = 12 * (1 - p)
        g["brows"], g["mouth"], g["look"] = "angry", "teeth", (1, 0)
        g["u"] = 0.8
        return g
    if t < T_HIP:
        k = t - T_COL
        g["x"] = 318 + 5 * math.sin(t * 34) - 14 * eio(seg(t, T_WIND, T_HIP))
        g["sx"], g["sy"] = squash(t, T_COL, 0.3, 0.2)
        g["rot"] = -10 * eio(seg(t, T_WIND, T_HIP))
        g["brows"], g["mouth"], g["look"] = "angry", "teeth", (1, 0)
        g["u"] = 0.6
        return g
    if t < 1.6:
        p = eout(seg(t, T_HIP, 1.55))
        g["x"] = lerp(304, DC, p)
        g["rot"] = lerp(-10, 14, p) if p < 0.6 else lerp(14, 0, (p - 0.6) / 0.4)
        g["brows"], g["mouth"], g["look"] = "angry", "smug", (1, 0)
        g["u"] = 0.3
        return g
    if t < T_SQ0:
        g["brows"], g["mouth"], g["lid"], g["look"] = "flat", "smug", 0.4, (1, 0)
        g["hands"] = [(DC - GR - 6, GY + 34), (DC + GR + 6, GY + 34)]
        g["u"] = 0.35
        return g
    if t < T_LEAN:
        g["brows"], g["mouth"], g["lid"] = "flat", "flat", 0.35
        g["look"] = (1, 0) if t > T_SQ0 + 0.2 else (0.5, 0)
        if t > T_SQ1 + 0.15:
            g["look"], g["lid"], g["brows"] = (1, 0.1), 0.5, "angry"
        g["hands"] = [(DC - GR - 6, GY + 34), (DC + GR + 6, GY + 34)]
        g["u"] = 0.35
        return g
    if t < T_LAND1:
        p = eio(seg(t, T_LEAN, T_POPN)) * (1 - eio(seg(t, T_POPN + 0.05, T_POPN + 0.3)))
        g["x"] = DC + 24 * p
        g["rot"] = 10 * p
        g["mouth"], g["brows"], g["lid"] = "smug", "flat", 0.4
        g["look"] = (1, -1) if t > T_POPN else (1, 0)
        if t > T_POPN + 0.3:
            q = seg(t, T_POPN + 0.3, T_LAND1)
            g["look"] = (lerp(0.6, 1, q), lerp(-1, 0.3, q))
        g["u"] = 0.35
        return g
    if t < T_HEAR:
        g["hands"] = [(DC - GR - 6, GY + 34), (DC + GR + 6, GY + 34)]
        if t < T_LAND1 + 0.55:
            g["eyes"], g["mouth"], g["brows"] = "happy", "laugh", "flat"
            g["y"] = GY + 4 * math.sin(t * 40)
        else:
            g["mouth"], g["brows"], g["lid"], g["look"] = "smug", "flat", 0.4, (1, 0)
        g["u"] = 0.35
        return g
    if t < T_POUR0:
        g["eyes"], g["brows"], g["mouth"], g["look"] = "huge", "high", "wavy", (1, 0)
        g["u"] = lerp(0.6, 0.9, seg(t, T_HEAR, T_POUR0))
        g["sweat"] = 1.0
        return g
    if t < T_DROP + 0.1:
        g["eyes"], g["brows"], g["mouth"] = "squeeze", "up", "wavy"
        g["hands"] = [(DX0 + 8, GY - 30), (DX1 - 8, GY - 30)]
        g["u"] = 1.2
        g["sweat"] = 1.0
        return g
    if t < T_NOD:
        g["eyes"], g["brows"], g["mouth"], g["look"] = "huge", "high", "wavy", (0.4, 1)
        hop = abs(math.sin((t - T_DROP) * 2 * math.pi * 2.2))
        g["y"] = GY - 34 * hop
        g["sx"], g["sy"] = 1 - 0.05 * hop, 1 + 0.05 * hop
        g["u"] = 0.8
        g["sweat"] = 1.0
        return g
    if t < T_KN0:
        g["look"] = (1, 0)
        g["brows"], g["mouth"] = "flat", "flat"
        g["y"] = GY + 14 * math.sin(math.pi * seg(t, T_NOD + 0.05, T_NOD + 0.25))
        g["u"] = 0.6
        return g
    if t < 10.8:
        g["back"] = True
        k = (t - T_KN0) * 9
        g["hands"] = [(DC - 78, 1236 - 24 * abs(math.sin(k * math.pi + 1.2))), (DC + 78, 1230 - 24 * abs(math.sin(k * math.pi)))]
        g["y"] = GY - 8 * abs(math.sin(k * math.pi))
        g["u"] = 0.8
        return g
    if t < T_SIGH:
        g["look"] = (0.2, -1)
        g["brows"], g["mouth"] = "up", "flat"
        if t > T_PAGE1 + 0.3:
            g["lid"] = 0.35 + 0.1 * math.sin(t * 40)
            g["brows"] = "flat"
        g["u"] = 0.6
        return g
    if t < T_FLUSH:
        p = eio(seg(t, T_SIGH, T_SIGH + 0.3))
        g["sy"], g["sx"] = 1 - 0.1 * p, 1 + 0.05 * p
        g["y"] = GY + GR * 0.1 * p
        g["brows"], g["mouth"], g["lid"], g["look"] = "droopy", "frown", 0.5, (0, 1)
        g["u"] = 0.4
        return g
    if t < T_GREEN:
        k = t - T_FLUSH
        g["y"] = GY - 40 * math.sin(math.pi * cl(k / 0.3))
        g["eyes"], g["brows"], g["mouth"], g["look"] = "huge", "high", "o", (0.3, -1)
        g["u"] = 0.5
        return g
    if t < T_BACK[0]:
        g["eyes"], g["mouth"], g["brows"] = "happy", "laugh", "up"
        g["y"] = GY - 30 * math.sin(math.pi * seg(t, T_GREEN, T_BACK[0]))
        g["u"] = 0.3
        return g
    if t < T_GHOP[0]:
        p = eio(seg(t, *T_BACK))
        g["x"] = lerp(DC, 300, p)
        g["y"] = GY - 30 * math.sin(math.pi * p)
        rub = math.sin(t * 30) * 8
        g["hands"] = [(g["x"] + 50 + rub, GY + 70), (g["x"] + 90 - rub, GY + 74)]
        g["eyes"], g["mouth"], g["look"], g["brows"] = "open", "smile", (0.8, 0.3), "up"
        if t > T_TUR0 + 0.1:
            g["look"] = (1, 0.9)
            g["mouth"] = "o"
        if t > T_BUMPT:
            g["mouth"], g["lid"], g["brows"] = "flat", 0.4, "flat"
            g["hands"] = [None, None]
        if T_TAPPY0 <= t < T_TAPPY1:
            g["brows"] = "angry"
            g["y"] = GY - 14 * abs(math.sin((t - T_TAPPY0) * 2 * math.pi * 2.5))
            if 14.95 < t < 15.3:
                g["look"], g["lid"] = (0, 0), 0.45
        g["u"] = 0.6
        return g
    if t < T_WALK0:
        p = eio(seg(t, *T_GHOP))
        tx = turtle_x(t)
        g["x"] = lerp(300, tx - 150, p)
        g["y"] = GY - 70 * math.sin(math.pi * p)
        g["brows"], g["mouth"], g["look"] = "angry", "teeth", (1, 1)
        if t >= T_GHOP[1]:
            q = seg(t, T_GHOP[1], T_LIFT0)
            g["sy"], g["sx"] = 1 - 0.06 * q, 1 + 0.03 * q
            lf = 50 * eio(seg(t, T_LIFT0, T_LIFT1))
            g["hands"] = [(tx - 52, 1452 - lf), (tx + 50, 1440 - lf)]
        g["u"] = 0.6
        return g
    if t < T_DUST0:
        tx = turtle_x(t)
        g["x"] = tx - 150
        step = abs(math.sin((t - T_WALK0) * math.pi * 5)) if t < T_WALK1 else 0
        g["y"] = GY - 18 * step
        down = eio(seg(t, T_WALK1, T_SET))
        g["hands"] = [(tx - 52, 1402 + 50 * down), (tx + 50, 1390 + 50 * down)]
        g["brows"], g["mouth"], g["look"] = "flat", "smug", (1, 0.6)
        g["lid"] = 0.3
        g["u"] = 0.5
        return g
    if t < T_SHOCK:
        g["x"] = turtle_x(t) - 150
        clap = abs(math.sin((t - T_DUST0) * math.pi * 6))
        g["hands"] = [(g["x"] - 20 - 26 * clap, GY + 70), (g["x"] + 20 + 26 * clap, GY + 70)] if t < T_DUST1 else [None, None]
        g["eyes"], g["mouth"] = ("happy", "smug") if t < T_TURN else ("open", "smug")
        g["look"] = (1, 0)
        g["u"] = 0.5
        return g
    if t < T_GHOP2[0]:
        g["x"] = turtle_x(t) - 150
        k = t - T_SHOCK
        g["y"] = GY - 30 * math.sin(math.pi * cl(k / 0.25))
        g["eyes"], g["brows"], g["mouth"], g["look"] = "huge", "high", "o", (1, -0.3)
        g["u"] = 0.7
        return g
    if t < T_KN2a:
        p = eio(seg(t, *T_GHOP2))
        g["x"] = lerp(turtle_x(t) - 150, DC, p)
        g["y"] = GY - 260 * math.sin(math.pi * p)
        g["rot"] = 20 * math.sin(math.pi * p)
        g["eyes"], g["brows"], g["mouth"], g["look"] = "open", "angry", "teeth", (1, 0)
        g["sx"], g["sy"] = squash(t, T_GHOP2[1], 0.2, 0.15)
        return g
    if t < T_PAGE2:
        g["look"] = (0.4, -1)
        g["brows"], g["mouth"] = "angry", "teeth"
        if t < T_KN2b:
            g["back"] = True
            k = (t - T_KN2a) * 12
            g["hands"] = [(DC - 78, 1236 - 24 * abs(math.sin(k * math.pi + 1))), (DC + 78, 1230 - 24 * abs(math.sin(k * math.pi)))]
        g["u"] = 0.9
        return g
    if t < T_GLUG:
        g["look"] = (0.2, -1)
        g["brows"], g["mouth"] = "flat", "flat"
        g["lid"] = 0.4 + 0.12 * math.sin(t * 45)
        g["u"] = 0.7
        return g
    # glug → eyes cross, desperate hopping
    g["eyes"], g["brows"], g["mouth"] = "squeeze", "up", "wavy"
    g["look"] = (0, 0)
    hop = abs(math.sin((t - T_GLUG - 0.15) * 2 * math.pi * 1.8)) if t > T_GLUG + 0.15 else 0
    g["y"] = GY - 30 * hop
    g["sx"], g["sy"] = 1 - 0.04 * hop, 1 + 0.04 * hop
    if t > T_END:
        g["eyes"] = "huge"
    g["u"] = 1.3
    g["sweat"] = 1.0
    return g


def n_state(t):
    n = dict(x=690.0, y=NY, rot=0.0, sx=1.0, sy=1.0, lid=0.0, look=(0, 0), brows="none", mouth="smile", eyes="open",
             hands=[None, None], u=0.5, sweat=0.0, vis=True, inside=False, sc=1.0, cups=None)
    if t < T_COL:
        p = eout(seg(t, 0.0, T_COL))
        n["x"] = lerp(680, 550, p)
        n["rot"] = -12 * (1 - p)
        n["brows"], n["mouth"], n["look"] = "angry", "strain", (-1, 0)
        n["u"] = 0.8
        return n
    if t < T_HIP:
        n["x"] = 550 - 5 * math.sin(t * 34)
        n["sx"], n["sy"] = squash(t, T_COL, 0.3, 0.25)
        n["brows"], n["mouth"], n["look"] = "angry", "strain", (-1, 0)
        n["u"] = 0.6
        return n
    if t < T_HIT:
        p = seg(t, T_HIP, T_HIT)
        n["x"], n["y"] = arc(p, (550, NY), (712, NY - 20), 80)
        n["rot"] = 300 * p
        n["eyes"], n["mouth"], n["brows"] = "huge", "o", "worried"
        n["u"] = 0
        return n
    if t < 2.4:
        p = eio(seg(t, T_HIT, 2.0))
        n["x"] = lerp(712, 690, p)
        n["y"] = lerp(NY - 20, NY, p)
        n["rot"] = lerp(300, 360, p)
        n["sx"], n["sy"] = squash(t, T_HIT, 0.3, -0.25) if t < T_HIT + 0.3 else (1, 1)
        if t < T_HIT + 0.3:
            n["sx"], n["sy"] = 0.72, 1.18
        n["eyes"], n["mouth"] = "squeeze", "wavy"
        n["u"] = 0.2
        return n
    if t < T_SQ0:
        n["brows"], n["mouth"], n["look"] = "angry", "frown", (-1, 0)
        if t > 2.5:
            n["mouth"], n["look"] = "sly", (-1, 0)
        n["u"] = 0.5
        return n
    if t < T_POPN:
        p = eio(seg(t, T_SQ0, T_SQ1))
        sx = lerp(1, 0.46, p)
        sy = lerp(1, 1.3, p)
        if t > T_LEAN:
            q = seg(t, T_LEAN, T_POPN)
            sx, sy = lerp(0.46, 0.34, q), lerp(1.3, 1.42, q)
        n["x"] = lerp(690, 590, p) - 6 * seg(t, T_LEAN, T_POPN)
        n["sx"], n["sy"] = sx, sy
        n["y"] = FLOOR - NR * sy
        n["mouth"], n["look"] = "sly", (-1, 0)
        if T_SQ1 < t < T_LEAN:
            n["rot"] = 4 * math.sin(t * 30)
        if t > T_LEAN:
            n["eyes"], n["mouth"] = "squeeze", "strain"
        n["u"] = 0.2
        return n
    if t < T_LAND1:
        p = seg(t, T_POPN, T_LAND1)
        x, y = arc(p, (590, FLOOR - NR * 1.42), (700, NY), 560)
        n["x"], n["y"] = x, y
        n["rot"] = -540 * eout(p)
        st = 1 - p
        n["sx"], n["sy"] = lerp(1, 0.7, st * st), lerp(1, 1.35, st * st)
        n["eyes"], n["mouth"], n["brows"] = "huge", "o", "worried"
        n["u"] = 0
        return n
    if t < T_IDEA:
        n["sx"], n["sy"] = squash(t, T_LAND1, 0.3, 0.3)
        n["x"] = 700
        n["brows"], n["mouth"], n["look"] = "angry", "frown", (-1, 0)
        n["u"] = 0.6
        return n
    if t < T_HOP1[0]:
        n["x"] = 700
        n["look"], n["mouth"], n["brows"] = (1, -0.3), "sly", "up"
        n["u"] = 0.4
        return n
    if t < T_TAP0:
        p = eio(seg(t, *T_HOP1))
        n["x"] = lerp(700, 744, p)
        n["y"] = NY - 50 * math.sin(math.pi * p)
        n["look"], n["mouth"] = (1, 0), "sly"
        if t > T_CUPGRAB - 0.15:
            q = eio(seg(t, T_CUPGRAB - 0.15, T_CUPGRAB))
            r = eio(seg(t, T_CUPGRAB, T_TAP0))
            n["hands"] = [None, (lerp(800, CUPS[0] - 10, q) if r == 0 else lerp(CUPS[0] - 10, TAP[0], r), lerp(1380, CUPS[1] + 10, q) if r == 0 else lerp(CUPS[1] + 10, 1352, r))]
            if t >= T_CUPGRAB:
                n["cups"] = [None, (n["hands"][1][0], n["hands"][1][1] - 10, 0, 0.0)]
        n["u"] = 0.4
        return n
    if t < T_HOP2[0]:
        n["x"] = 744
        fill = seg(t, T_TAP0 + 0.05, T_TAP1)
        n["hands"] = [(TAP[0] + 4, TAP[1] - 8), (TAP[0], 1352)]
        n["cups"] = [None, (TAP[0], 1342, 0, fill)]
        n["look"], n["mouth"] = (1, 0.5), "sly"
        if t > 6.3:
            n["look"], n["lid"] = (-1, 0), 0.35
        n["u"] = 0.4
        return n
    if t < T_POUR0:
        p = eio(seg(t, *T_HOP2))
        n["x"] = lerp(744, 680, p)
        n["y"] = NY - 50 * math.sin(math.pi * p)
        n["hands"] = [(n["x"] - 40, NY + 40), (n["x"] + 70, NY - 20)]
        n["cups"] = [(n["x"] - 40, NY + 30, 0, 0.0), (n["x"] + 70, NY - 30, 0, 1.0)]
        n["look"], n["mouth"], n["lid"] = (-1, 0), "sly", 0.35
        n["u"] = 0.4
        return n
    if t < T_DROP:
        n["x"] = 680
        p = eout(seg(t, T_POUR0, T_POUR0 + 0.3))
        hi = (lerp(750, 634, p), lerp(1358, 1112, p))
        lo = (lerp(640, 598, p), lerp(1388, 1262, p))
        n["hands"] = [lo, hi]
        tilt = lerp(0, -118, p)
        filled = seg(t, T_POUR0 + 0.3, T_POUR1)
        n["cups"] = [(lo[0], lo[1] - 10, 0, filled), (hi[0], hi[1] - 10, tilt, 1 - filled)]
        n["look"], n["mouth"], n["lid"] = (-1, 0), "sly", 0.35
        if t > T_OWN:
            n["eyes"], n["mouth"], n["lid"], n["look"] = "huge", "wavy", 0, (0, 1)
            n["u"] = 1.1
            n["sweat"] = 1.0
        else:
            n["u"] = 0.3
        return n
    if t < T_NOD:
        n["x"] = 680
        n["eyes"], n["mouth"], n["brows"], n["look"] = "huge", "wavy", "worried", (-0.4, 1)
        hop = abs(math.sin((t - T_DROP) * 2 * math.pi * 2.2 + 0.4))
        n["y"] = NY - 40 * hop
        n["sx"], n["sy"] = 1 - 0.06 * hop, 1 + 0.06 * hop
        n["u"] = 0.8
        n["sweat"] = 1.0
        return n
    n["x"] = 680
    if t < T_KN0:
        n["look"], n["brows"], n["mouth"] = (-1, 0), "angry", "flat"
        n["y"] = NY + 12 * math.sin(math.pi * seg(t, T_NOD + 0.05, T_NOD + 0.25))
        n["u"] = 0.6
        return n
    if t < 10.8:
        n["look"], n["brows"], n["mouth"] = (-0.6, -1), "angry", "strain"
        k = (t - T_KN0) * 9
        n["y"] = NY - 30
        n["hands"] = [(560, 1190 + 22 * abs(math.sin(k * math.pi + 1.3))), None]
        n["u"] = 0.8
        return n
    if t < T_SIGH:
        n["look"], n["brows"], n["mouth"] = (-0.5, -1), "worried", "flat"
        n["u"] = 0.6
        return n
    if t < T_FLUSH:
        p = eio(seg(t, T_SIGH, T_SIGH + 0.3))
        n["sy"], n["sx"] = 1 - 0.12 * p, 1 + 0.06 * p
        n["y"] = NY + NR * 0.12 * p
        n["brows"], n["mouth"], n["lid"], n["look"] = "droopy", "frown", 0.5, (0, 1)
        n["u"] = 0.4
        return n
    if t < T_GREEN:
        k = t - T_FLUSH
        n["y"] = NY - 44 * math.sin(math.pi * cl((k - 0.04) / 0.3))
        n["eyes"], n["mouth"], n["look"] = "huge", "o", (-0.3, -1)
        n["u"] = 0.5
        return n
    if t < T_NZIP0:
        n["x"] = lerp(680, 664, eio(seg(t, *T_BACK)))
        n["eyes"], n["mouth"] = ("happy", "joy") if t < T_BACK[1] else ("open", "smile")
        if t < T_BACK[1]:
            n["y"] = NY - 30 * math.sin(math.pi * seg(t, T_GREEN, T_BACK[1]))
        n["look"] = (-0.8, 0.3)
        if t > T_TUR0 + 0.1:
            n["look"], n["mouth"] = (-0.8, 0.9), "o"
        if t > T_BUMPT:
            n["mouth"], n["lid"] = "flat", 0.4
        if T_TAPPY0 <= t < T_TAPPY1:
            n["brows"] = "angry"
            n["y"] = NY - 12 * abs(math.sin((t - T_TAPPY0) * 2 * math.pi * 2.5 + 1))
        if t > T_GHOP[0]:
            n["look"], n["lid"], n["brows"] = (-1, 0.4), 0.0, "none"
            n["eyes"], n["mouth"] = "open", "o"
        if t > T_GHOP[1] + 0.15:
            n["mouth"], n["look"], n["brows"] = "sly", (-1, -0.3), "up"
        n["u"] = 0.5
        return n
    if t < T_NIN:
        if t < T_NZIP1:
            p = ein(seg(t, T_NZIP0, T_NZIP1))
            n["x"] = lerp(664, DC, p)
            n["y"] = NY - 150 * math.sin(math.pi * seg(t, T_NZIP0, T_NZIP1))
            n["sx"], n["sy"] = 1.2, 0.88
            n["rot"] = -12
        else:
            q = eio(seg(t, T_NZIP1, T_NIN))
            n["x"] = DC + 30 * q
            n["sc"] = lerp(1, 0.78, q)
            n["y"] = lerp(NY, 1440 - NR * 0.78, q)
            n["inside"] = True
        n["mouth"], n["eyes"] = "joy", "happy"
        n["u"] = 0
        return n
    n["vis"] = False
    return n


def turtle_x(t):
    if t < T_LIFT0:
        p = seg(t, T_TUR0, T_GHOP[1])
        # tiny steps
        k = p * 7
        steps = math.floor(k) + eio(k - math.floor(k))
        return 470 + 50 * steps / 7
    if t < T_WALK0:
        return 520.0
    if t < T_WALK1:
        return lerp(520, 250, eio(seg(t, T_WALK0, T_WALK1)))
    return 250.0


def turtle_state(t):
    if t < T_TUR0:
        return None
    x = turtle_x(t)
    yb = FLOOR
    s = lerp(0.8, 1.0, eio(seg(t, T_TUR0, T_TUR0 + 0.5)))
    if t < T_TUR0 + 0.5:
        yb = lerp(1450, FLOOR, eio(seg(t, T_TUR0, T_TUR0 + 0.5)))
    legs = (t - T_TUR0) * 1.2 if t < T_LIFT0 else ((t - T_LIFT0) * 4 if t < T_SET else 0)
    look = (0, 0)
    lid = 0.55
    blink = 0.0
    paper = "back"
    if T_LIFT0 <= t < T_SET:
        yb = FLOOR - 50 * eio(seg(t, T_LIFT0, T_LIFT1)) + 50 * eio(seg(t, T_WALK1, T_SET))
    if t > T_BUMPT and t < T_BUMPT + 0.6:
        look = (0, -1)
    if t > T_SET + 0.4:
        paper = "read"
    if t > 19.9:
        look = (0.5, 0)
        blink = 1.0 if 20.5 < t < 20.85 else 0.0
    return dict(x=x, yb=yb, s=s, legs=legs, look=look, lid=lid, blink=blink, paper=paper)


def g_back(ctx, x, y, rot, sx, sy):
    cid = ctx.uid("gb")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="130"/></clipPath>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({GS*sx:.3f} {GS*sy:.3f})">'
            f'<g clip-path="url(#{cid})"><rect x="-140" y="-140" width="280" height="280" fill="{GSHADE}"/><circle cx="16" cy="-18" r="130" fill="{GFILL}"/></g>'
            f'<circle r="130" fill="none" stroke="{OL}" stroke-width="8"/>'
            '<ellipse cx="60" cy="-66" rx="28" ry="13" fill="#fff" opacity="0.42" transform="rotate(38 60 -66)"/>'
            f'<path d="M-30 96 q30 10 60 0" stroke="{GSHADE}" stroke-width="6" fill="none" opacity="0.7"/></g>')


def draw_grumpo(ctx, g, t):
    dy, wsx, wsy, wrot = urg_wobble(t, g["u"], 0.0)
    x, y, rot = g["x"], g["y"] + dy, g["rot"] + wrot
    sx, sy = g["sx"] * wsx, g["sy"] * wsy
    hands = g["hands"]
    o = [arms_only(x, y, GR, hands, INK, 12)]
    o.append(shadow(x, FLOOR + 4, 110, cl(1 - (GY - g["y"]) / 400)))
    if g["back"]:
        o.append(hands_only(hands, GFILL, 16))
        o.append(g_back(ctx, x, y, rot, sx, sy))
        return "".join(o)
    o.append(grumpo(ctx, x, y, GS, "none", 0.0, "none", (0, 0), rot, sx, sy, False, 0, None, 0, t))
    o.append(g_face(ctx, x, y, GS, rot, sx, sy, g["lid"], g["look"], g["brows"], g["mouth"], 0.0, g["eyes"], t))
    o.append(hands_only(hands, GFILL, 16))
    if g["sweat"] > 0:
        for k in range(3):
            q = ((t * 1.4 + k / 3) % 1)
            o.append(drop(x + (-95 if k % 2 else 95) + 6 * k, y - 70 + k * 18 + q * 70, 1.3, g["sweat"] * (1 - q)))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    if not n["vis"]:
        return ""
    dy, wsx, wsy, wrot = urg_wobble(t, n["u"], 1.7)
    sc = n["sc"]
    x, y, rot = n["x"], n["y"] + dy, n["rot"] + wrot
    r = NR * sc
    sx, sy = n["sx"] * wsx, n["sy"] * wsy
    hands = n["hands"]
    o = [arms_only(x, y, r, hands, NS, 9)]
    if not n["inside"]:
        o.append(shadow(x, FLOOR + 4, 100, cl(1 - (NY - n["y"]) / 400)))
    o.append(nibbo(ctx, x, y, r, "none", rot=rot, sx=sx, sy=sy))
    o.append(n_face(ctx, x, y, r, rot, sx, sy, n["lid"], n["look"], n["brows"], n["mouth"], 0.0, n["eyes"], t))
    if n["cups"]:
        for c in n["cups"]:
            if c:
                o.append(cup_svg(c[0], c[1], c[2], c[3], 1.35))
    o.append(hands_only(hands, NB, 13))
    if n["sweat"] > 0:
        for k in range(2):
            q = ((t * 1.5 + k / 2) % 1)
            o.append(drop(x + (80 if k else -80), y - 60 + q * 60, 1.1, n["sweat"] * (1 - q)))
    return "".join(o)


# ---------------------------------------------------------------- camera
def _k(t, cx, z, cy=None, base=845.0):
    return (t, (cx, FLOOR - base / z if cy is None else cy, z))


CK = [_k(0.0, 440, 1.78), _k(0.5, 440, 1.95), _k(1.2, 480, 1.9), _k(1.5, 580, 1.8), _k(2.4, 560, 1.85),
      _k(3.0, 560, 2.0), _k(3.6, 560, 2.0), _k(3.9, 590, 1.55, 1000), _k(4.6, 600, 1.8),
      _k(5.4, 640, 1.62), _k(6.6, 640, 1.62), _k(7.1, 540, 2.05), _k(8.4, 540, 2.1),
      _k(8.9, 530, 1.85), _k(9.7, 520, 1.85), _k(10.3, 480, 1.75, 1010), _k(12.3, 480, 1.75, 1010),
      _k(12.9, 480, 1.72, 980), _k(13.9, 450, 2.0), _k(15.3, 460, 2.05), _k(15.7, 420, 1.8),
      _k(16.3, 320, 1.55), _k(17.2, 310, 1.55), _k(17.7, 440, 1.8), _k(18.6, 450, 1.8, 1010),
      _k(19.1, 540, 1.5), _k(20.2, 470, 1.8), _k(DUR, 440, 2.1)]
SHAKES = [(T_COL, 10, 0.3), (T_HIT, 10, 0.3), (T_POPN, 8, 0.25), (T_LAND1, 6, 0.2), (T_SPLASH, 6, 0.25),
          (T_KN0, 5, 0.7), (T_FLUSH, 6, 0.4), (T_SLAM, 16, 0.35), (T_GHOP2[1], 8, 0.2), (T_KN2a, 6, 0.5), (T_GLUG, 4, 0.4)]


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
def door_open(t):
    if t < T_OPEN0:
        return 0.0
    if t < T_CLOSE0:
        return eout(seg(t, T_OPEN0, T_OPEN1))
    return 1 - ein(seg(t, T_CLOSE0, T_SLAM))


def window_state(t):
    """who, paper_up, flip"""
    if t < T_FLUSH + 0.1:
        who = "turtle"
        up = 1.0
        flip = 1.0
        if T_PAGE1 <= t < T_PAGE1 + 0.5:
            flip = math.cos(math.pi * seg(t, T_PAGE1, T_PAGE1 + 0.5))
        return who, up, flip
    if t < T_FLUSH + 0.45:
        return "turtle", 1 - seg(t, T_FLUSH + 0.1, T_FLUSH + 0.45), 1.0
    if t < T_SLAM:
        return None, 0, 1
    up = eio(seg(t, T_NPAPER, T_NPAPER + 0.35))
    flip = 1.0
    if T_PAGE2 <= t < T_PAGE2 + 0.5:
        flip = math.cos(math.pi * seg(t, T_PAGE2, T_PAGE2 + 0.5))
    return "nibbo", up, flip


def frame(t):
    ctx = Ctx()
    g, n, tu = g_state(t), n_state(t), turtle_state(t)
    op = door_open(t)
    who, pup, flip = window_state(t)
    lampst = "green" if T_GREEN <= t < T_SLAM else "red"
    L = [hallway(t)]
    wob = max(1 - seg(t, T_HIT, T_HIT + 0.8), 0) if t >= T_HIT else 0
    glug = seg(t, T_GLUG, T_GLUG + 1.4) if t >= T_GLUG and t < T_GLUG + 1.4 else 0
    L.append(cooler_svg(t, wob, glug))
    L.append(lamp_svg(lampst))
    L.append(door_svg(t, op, who, pup, flip, lampst))
    # turtle coming out from inside: drawn before the panel only while deep inside
    if n["inside"] and n["vis"]:
        L.append(draw_nibbo(ctx, n, t))
    L.append(door_panel(t, op, who, pup, flip))
    # puddle
    if t >= T_SPLASH:
        pw = 120 * eout(seg(t, T_SPLASH, T_SPLASH + 0.25))
        L.append(f'<ellipse cx="560" cy="{FLOOR+14}" rx="{pw:.1f}" ry="{pw*0.16:.1f}" fill="#8fd8ff" stroke="#2a7ab0" stroke-width="4" opacity="0.9"/>'
                 f'<ellipse cx="530" cy="{FLOOR+10}" rx="{pw*0.3:.1f}" ry="{pw*0.04:.1f}" fill="#ffffff" opacity="0.7"/>')
    if not n["inside"]:
        L.append(draw_nibbo(ctx, n, t))
    L.append(draw_grumpo(ctx, g, t))
    if tu:
        if t < T_LIFT0:
            L.append(shadow(tu["x"], FLOOR + 4, 80))
        L.append(turtle(tu["x"], tu["yb"], tu["s"], 1, tu["legs"], tu["lid"], tu["look"], tu["paper"], tu["blink"]))
        if T_GHOP[1] <= t < T_DUST0:
            L.append(hands_only(g["hands"], GFILL, 16))

    FX = []
    FX.append(impact((g["x"] + n["x"]) / 2, GY, seg(t, T_COL, T_COL + 0.3)))
    if T_COL + 0.1 <= t < T_WIND:
        FX.append(zap(g["x"] + 70, g["y"] - 10, n["x"] - 50, n["y"] - 10, t, 1 - seg(t, T_WIND - 0.15, T_WIND)))
    FX.append(impact(DC + 120, GY + 10, seg(t, T_HIP + 0.08, T_HIP + 0.35)))
    if T_HIP <= t < T_HIT:
        FX.append(speed_lines(n["x"] - 40, n["y"], 0, 0.8))
    FX.append(impact(812, NY - 30, seg(t, T_HIT, T_HIT + 0.3), "#ffffff"))
    if T_HIT + 0.2 <= t < 2.5:
        for k in range(3):
            a = t * 6 + k * 2.1
            FX.append(star_twinkle(690 + 70 * math.cos(a), NY - NR - 20 + 16 * math.sin(a), ((t - T_HIT) * 1.4 + k / 3) % 1))
    FX.append(glint(DX1 + 18, GY, seg(t, 2.45, 2.85), 0.8))
    if T_POPN <= t < T_POPN + 0.35:
        FX.append(pop_burst(590, FLOOR - NR * 1.4, seg(t, T_POPN, T_POPN + 0.35), 0.8))
    if T_POPN <= t < T_LAND1 - 0.1:
        FX.append(speed_lines(n["x"], n["y"] + 60, -90 if t < (T_POPN + T_LAND1) / 2 else 90, 0.6))
    FX.append(impact(700, FLOOR - 10, seg(t, T_LAND1, T_LAND1 + 0.25), "#ffffff"))
    FX.append(symbol(700, NY - NR - 80, "!", seg(t, T_IDEA, T_IDEA + 0.45), "#ffb020"))
    FX.append(symbol(DC, GY - GR - 70, "!", seg(t, T_HEAR, T_HEAR + 0.5), "#e8453a"))
    # tap stream
    if T_TAP0 <= t < T_TAP1:
        FX.append(f'<path d="M{TAP[0]} {TAP[1]+18} V1330" stroke="#2a7ab0" stroke-width="12" stroke-linecap="round" opacity="0.6"/>'
                  f'<path d="M{TAP[0]} {TAP[1]+18} V1330" stroke="#8fd8ff" stroke-width="7" stroke-linecap="round"/>')
    # pour stream
    if T_POUR0 + 0.3 <= t < T_DROP:
        hx, hy = n["hands"][1]
        lx, ly = n["hands"][0]
        x0, y0 = hx - 22, hy - 6
        x1, y1 = lx, ly - 34
        wob2 = 10 * seg(t, T_OWN, T_DROP)
        pts = " ".join(f"L{lerp(x0, x1, k/10) + wob2*math.sin(t*40 + k):.1f} {lerp(y0, y1, k/10):.1f}" for k in range(1, 11))
        FX.append(f'<path d="M{x0:.1f} {y0:.1f} {pts}" stroke="#2a7ab0" stroke-width="11" fill="none" stroke-linecap="round" opacity="0.55"/>'
                  f'<path d="M{x0:.1f} {y0:.1f} {pts}" stroke="#8fd8ff" stroke-width="7" fill="none" stroke-linecap="round"/>'
                  f'<path d="M{x0:.1f} {y0:.1f} {pts}" stroke="#ffffff" stroke-width="3" fill="none" stroke-dasharray="10 14" stroke-dashoffset="{-t*400:.0f}"/>')
    # falling cups
    if T_DROP <= t < T_SPLASH + 0.6:
        p = seg(t, T_DROP, T_SPLASH)
        FX.append(cup_svg(lerp(598, 560, p), lerp(1252, FLOOR - 18, ein(p)), 160 * p, 0.6 * (1 - p)))
        FX.append(cup_svg(lerp(634, 620, p), lerp(1102, FLOOR - 18, ein(p)), -118 + 200 * p, 0))
    if T_SPLASH <= t < T_SPLASH + 0.5:
        q = seg(t, T_SPLASH, T_SPLASH + 0.5)
        rnd = random.Random(7)
        for k in range(10):
            a = math.radians(rnd.uniform(-170, -10))
            d = 40 + 160 * q
            FX.append(drop(560 + d * math.cos(a), FLOOR + d * math.sin(a) * 0.8 + 200 * q * q, 1.2, 1 - q))
    # knocks
    if T_KN0 <= t < 10.75:
        k = (t - T_KN0) * 9
        if abs(math.sin(k * math.pi)) < 0.25:
            FX.append(impact(DC + 78, 1200, 0.35, "#ffffff"))
        if abs(math.sin(k * math.pi + 1.3)) < 0.25:
            FX.append(impact(560, 1200, 0.35, "#ffffff"))
    if T_KN2a <= t < T_KN2b:
        k = (t - T_KN2a) * 12
        if abs(math.sin(k * math.pi)) < 0.3:
            FX.append(impact(DC + 78, 1200, 0.35, "#ffffff"))
        if abs(math.sin(k * math.pi + 1)) < 0.3:
            FX.append(impact(DC - 78, 1205, 0.35, "#ffffff"))
    # page turn highlight
    for tp in (T_PAGE1, T_PAGE2):
        if tp <= t < tp + 0.7:
            p = seg(t, tp, tp + 0.7)
            FX.append(f'<circle cx="{(WX0+WX1)/2}" cy="{(WY0+WY1)/2}" r="{lerp(140, 100, eout(p)):.1f}" fill="none" stroke="#ffd23a" stroke-width="7" stroke-dasharray="18 10" opacity="{(1-p):.2f}"/>')
    # despair cloud
    # flush: swirl lines from door
    if T_FLUSH <= t < T_FLUSH + 0.8:
        p = seg(t, T_FLUSH, T_FLUSH + 0.8)
        for k in range(3):
            FX.append(f'<path d="M{DC-120+k*120} {DTOP+60 - 30*p} q 20 -30 0 -60" stroke="#ffffff" stroke-width="8" fill="none" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    FX.append(symbol(DC - 40, GY - GR - 70, "!", seg(t, T_FLUSH + 0.05, T_FLUSH + 0.5), "#3fb05a"))
    FX.append(symbol(650 + 10, NY - NR - 70, "!", seg(t, T_FLUSH + 0.1, T_FLUSH + 0.55), "#3fb05a"))
    FX.append(glint(LAMP[0] + 60, LAMP[1] - 20, seg(t, T_GREEN, T_GREEN + 0.5), 1.0))
    FX.append(glint(LAMP[0] - 64, LAMP[1] + 10, seg(t, T_GREEN + 0.1, T_GREEN + 0.6), 0.7))
    # turtle bump
    FX.append(symbol(DC - 140, GY - GR - 60, "?", seg(t, T_BUMPT + 0.2, T_BUMPT + 0.8), "#4a90e2"))
    # impatient clock tick marks near grumpo
    # nibbo zip
    if T_NZIP0 <= t < T_NZIP1 + 0.05:
        FX.append(speed_lines(n["x"] + 120, n["y"], 180, 0.9))
    FX.append(impact(DX1 - 10, 1180, seg(t, T_SLAM, T_SLAM + 0.3), "#ffffff"))
    FX.append(symbol(turtle_x(t) - 150, GY - GR - 70, "!", seg(t, T_SHOCK, T_SHOCK + 0.6), "#e8453a"))
    FX.append(impact(DC, GY + 30, seg(t, T_GHOP2[1], T_GHOP2[1] + 0.2), "#ffffff"))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "The bathroom is busy:", "WHO'S NEXT?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "zoom", 0.7, 1.0); sfx(0.02, "whoosh", 0.6, 1.0); sfx(0.08, "whoosh", 0.5, 1.4)
    sfx(T_COL, "bonk", 0.9, 0.9); sfx(T_COL + 0.01, "boing", 0.6, 1.1)
    sfx(T_COL + 0.15, "zap", 0.35, 1.3); sfx(T_COL + 0.2, "strain", 0.6, 0.7); sfx(T_COL + 0.3, "strain", 0.5, 1.2)
    sfx(T_WIND, "whoosh", 0.4, 0.8)
    sfx(T_HIP, "thud", 1.0, 0.9); sfx(T_HIP + 0.02, "boing", 0.6, 0.9); sfx(T_HIP + 0.05, "yelp", 0.5, 1.5)
    sfx(T_HIT, "bonk", 0.9, 1.2); sfx(T_HIT + 0.03, "glug", 0.9, 1.0); sfx(T_HIT + 0.1, "wobble", 0.5, 1.1)
    sfx(T_HIT + 0.35, "tweet", 0.3, 1.3)
    sfx(2.5, "shine", 0.4, 1.3)
    sfx(T_SQ0, "squeak_slide", 0.7, 1.2); sfx(T_SQ0 + 0.15, "squish", 0.6, 1.3)
    sfx(T_SQ1 + 0.1, "innocent_whistle", 0.45, 1.2)
    sfx(T_LEAN, "strain", 0.5, 0.8); sfx(T_LEAN + 0.05, "squish", 0.8, 1.0)
    sfx(T_POPN, "cork_pop", 1.0, 1.1); sfx(T_POPN + 0.02, "zoom", 0.6, 1.5)
    sfx(T_LAND1, "thud", 0.8, 1.3); sfx(T_LAND1 + 0.05, "boing", 0.4, 1.5)
    sfx(T_LAND1 + 0.05, "laugh", 0.7, 0.85)
    sfx(T_IDEA, "ding", 0.7, 1.4)
    sfx(T_HOP1[0], "hop", 0.6, 1.4); sfx(T_HOP1[1], "tap", 0.4, 1.4)
    sfx(T_CUPGRAB, "click", 0.5, 1.4)
    sfx(T_TAP0, "click", 0.5, 1.0); sfx(T_TAP0 + 0.03, "pour", 0.9, 1.4); sfx(T_TAP0 + 0.35, "glug", 0.6, 1.3)
    sfx(T_HEAR, "gasp", 0.6, 0.9); sfx(T_HEAR + 0.05, "squeak", 0.4, 0.8)
    sfx(T_HOP2[0], "hop", 0.6, 1.5); sfx(T_HOP2[1], "tap", 0.4, 1.5)
    sfx(T_POUR0 + 0.3, "pour", 1.0, 1.15); sfx(T_POUR0 + 0.75, "pour", 0.9, 1.2); sfx(T_POUR0 + 1.15, "drip", 0.5, 1.2)
    sfx(T_POUR0 + 0.4, "strain", 0.5, 0.7); sfx(T_POUR0 + 0.9, "wobble", 0.5, 0.8)
    sfx(T_OWN, "gasp", 0.6, 1.5); sfx(T_OWN + 0.1, "wobble", 0.5, 1.5)
    sfx(T_DROP, "whoosh", 0.5, 1.6); sfx(T_SPLASH, "splash_small", 1.0, 1.0)
    for k in range(4):
        sfx(T_SPLASH + 0.05 + k * 0.227, "hop", 0.45, 1.2 + 0.1 * (k % 2))
    sfx(T_NOD, "tap", 0.4, 1.0); sfx(T_NOD + 0.02, "tap", 0.4, 1.4)
    for k in range(6):
        sfx(T_KN0 + k * 0.111, "box_knock", 0.8, 1.0 + 0.1 * (k % 2))
    sfx(T_KN0 + 0.05, "box_knock", 0.6, 1.4); sfx(T_KN0 + 0.4, "box_knock", 0.6, 1.5)
    sfx(T_PAGE1, "rustle", 1.0, 0.9); sfx(T_PAGE1 + 0.3, "rustle", 0.6, 0.8)
    sfx(T_SIGH, "deflate", 0.6, 1.0); sfx(T_SIGH + 0.05, "deflate", 0.5, 1.5)
    sfx(T_FLUSH, "flush", 1.1, 1.0); sfx(T_FLUSH + 0.1, "gasp", 0.6, 1.0); sfx(T_FLUSH + 0.15, "gasp", 0.5, 1.5)
    sfx(T_GREEN, "ding", 1.0, 1.2); sfx(T_GREEN + 0.05, "cheer", 0.4, 1.3)
    sfx(T_BACK[0], "hop", 0.5, 1.0)
    sfx(T_OPEN0, "creak", 0.9, 1.0)
    sfx(T_TUR0 + 0.2, "suspense", 0.4, 1.0)
    for k in range(7):
        sfx(T_TUR0 + 0.1 + k * (T_GHOP[1] - T_TUR0) / 7, "tick", 0.5, 0.7)
    sfx(T_BUMPT + 0.2, "squeak", 0.3, 1.6)
    for k in range(6):
        sfx(T_TAPPY0 + k * 0.2, "tap", 0.55, 0.9 + 0.1 * (k % 2))
    sfx(T_GHOP[0], "hop", 0.6, 0.9); sfx(T_GHOP[1], "thud", 0.5, 1.2)
    sfx(T_LIFT0, "rise", 0.5, 1.2); sfx(T_LIFT0 + 0.05, "strain", 0.4, 1.0)
    sfx(T_WALK0, "tiptoe", 0.6, 0.9)
    sfx(T_NZIP0, "zoom", 0.9, 1.5); sfx(T_NZIP0 + 0.02, "whoosh", 0.7, 1.7)
    sfx(T_SET, "thunk", 0.5, 1.2)
    sfx(T_SLAM, "door_slam", 1.1, 1.0); sfx(T_SLAM + 0.12, "lock_click", 0.9, 1.0)
    sfx(T_DUST0, "clap", 0.6, 1.1)
    sfx(T_SHOCK, "gasp", 0.8, 0.85); sfx(T_SHOCK + 0.02, "alert", 0.4, 1.0)
    sfx(T_NPAPER, "rustle", 0.8, 1.2)
    sfx(T_NPAPER + 0.1, "laugh", 0.35, 1.8)
    sfx(T_GHOP2[0], "boing", 0.6, 0.9); sfx(T_GHOP2[1], "thud", 0.8, 1.0)
    for k in range(6):
        sfx(T_KN2a + k * 0.083, "box_knock", 0.9, 1.0 + 0.1 * (k % 2))
    sfx(T_PAGE2, "rustle", 1.0, 1.1); sfx(T_PAGE2 + 0.3, "rustle", 0.6, 1.0)
    sfx(T_PAGE2 + 0.2, "innocent_whistle", 0.4, 1.5)
    sfx(T_GLUG, "glug", 1.2, 0.9); sfx(T_GLUG + 0.35, "glug", 1.0, 0.85); sfx(T_GLUG + 0.7, "glug", 0.9, 0.9)
    sfx(T_GLUG + 0.12, "gasp", 0.7, 0.8)
    for k in range(4):
        sfx(T_GLUG + 0.3 + k * 0.278, "hop", 0.5, 0.9 + 0.1 * (k % 2))
    sfx(T_GLUG + 0.4, "wobble", 0.6, 0.9)
    sfx(20.5, "pop", 0.3, 1.8)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
