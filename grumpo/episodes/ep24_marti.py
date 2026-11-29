"""Grumpo & Nibbo — Episode 24: Hide Your Fries (fishing pier, common enemy, 60 fps).

A wooden fishing pier by the sea. One big carton of fries sits between Grumpo and Nibbo; a seagull watches from a
twig nest on top of the tall mooring piling. Grumpo lifts a fry -> the gull swoops and snatches it, Grumpo chomps
air. Nibbo laughs... and loses hers too (spins like a top). The gull cackles. They team up (fist bump):
Nibbo dangles a decoy fry on a fishing rod, the gull dives, Nibbo yanks it away and the gull plants its beak in the
planks (boing). High five! — and right under their raised hands the gull pops free and steals the WHOLE carton.
Grumpo stomps over, Nibbo headbutts the piling, the gull calmly drops one fry into its nest... and a GIANT fluffy
baby gull rises out of it and SQUAWKS them flat. The baby looks at them and dreams of a bunch of grapes and a lemon
(= purple Grumpo and yellow Nibbo), licks its beak. They dive off the pier; only their eyes peek out of the water.
Mom tosses the carton to the baby, it swallows it whole, burps the empty carton onto Grumpo's head, dreams again;
the two sink with bubbles. Mom winks.
Ending: unexpected twist (the thief was just feeding a giant baby). Structure: D common enemy. No counter.
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud, sun
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 18.0
GS = 0.92
GR = 130 * GS
NR = 112
PY = 1555                       # deck surface (characters stand here)
WATER = 1730                    # front water line
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"
GHOME, NHOME = 470, 740
GY0, NY0 = PY - GR, PY - NR
GX2, NX2 = 620, 862             # positions at the piling
CART = (610, PY)                # carton on the deck
PX = 1010                       # piling x
PTOP = 1262
NEST_Y = 1244
GULL_HOME = (1010, 1196)
BABY = (1010, 1135)
HOVER = (1185, 1060)
ROD_BASE_REST = (858, PY)
FRY_HOOK = (965, 1296)

# ---- times
T_G1_GO, T_G1_SNATCH, T_G1_BACK = 0.22, 0.6, 1.35
T_CHOMP = 0.7
T_G1_GULP = 1.48
T_G1_SQ = 1.62
T_NLAUGH0, T_NLAUGH1 = 1.55, 2.1
T_G2_GO, T_G2_SNATCH, T_G2_BACK = 2.2, 2.5, 3.1
T_G2_GULP = 3.2
T_CACKLE0, T_CACKLE1 = 3.3, 3.95
T_GLARE = 3.45
T_LOOKEACH = 3.98
T_NOD = 4.12
T_BUMP = 4.32
T_IDEA = 4.5
T_GRAB_ROD = 4.62
T_ROD_UP = 4.9
T_FLICK0, T_FLICK1 = 4.95, 5.25
T_EYE = 5.3
T_HOP = 5.5
T_DIVE0, T_STUCK = 5.58, 5.95
T_YANK0, T_YANK1 = 5.72, 5.86
T_ROD_DROP = 6.15
T_HI5_0, T_HI5 = 6.55, 6.82
T_FREE = 6.72
T_ZIP = 6.97
T_NEST2 = 7.62
T_NOTICE = 7.3
T_NEST_LOOK = 7.62
T_PUT = 7.72
T_G_EAT = 7.95
T_STOMP0, T_STOMP1 = 7.95, 8.55
T_BUTT = 8.72
T_FIST0, T_FIST1 = 8.9, 9.5
T_DROP = 9.32
T_NEST_GULP = 9.55
T_RUMBLE0 = 9.62
T_HOPOFF = 9.82
T_RISE0, T_RISE1 = 10.0, 10.6
T_SQ0, T_SQ1 = 10.72, 11.65
T_BUB1 = 12.0
T_LICK0, T_LICK1 = 12.3, 12.75
T_SELF = 12.68
T_REAL = 12.95
T_LEAP0, T_LEAP1 = 13.2, 13.55
T_TOSS0, T_TOSS1 = 14.35, 14.62
T_SWALLOW = 14.72
T_BURP = 15.2
T_HAT = 15.75
T_BUB2 = 16.05
T_SINK0, T_SINK1 = 16.45, 16.85
T_WINK = 17.05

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


def eback(p):
    p = cl(p)
    c = 1.70158
    return 1 + (c + 1) * (p - 1) ** 3 + c * (p - 1) ** 2


def arc(p, a, b, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - h * 4 * p * (1 - p)


def bez2(p, a, c, b):
    return ((1 - p) ** 2 * a[0] + 2 * (1 - p) * p * c[0] + p * p * b[0],
            (1 - p) ** 2 * a[1] + 2 * (1 - p) * p * c[1] + p * p * b[1])


def bez3(p, a, c1, c2, b):
    q = 1 - p
    return (q ** 3 * a[0] + 3 * q * q * p * c1[0] + 3 * q * p * p * c2[0] + p ** 3 * b[0],
            q ** 3 * a[1] + 3 * q * q * p * c1[1] + 3 * q * p * p * c2[1] + p ** 3 * b[1])


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def h01(i, k=0):
    v = math.sin(i * 127.1 + k * 311.7) * 43758.5453
    return v - math.floor(v)


def pulse(t, t0, w=0.06):
    return math.exp(-((t - t0) / w) ** 2)


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


def hand(x, y, fill, stroke, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="5"/>'


# ---------------------------------------------------------------- props
def fry(x, y, rot=0, s=1.0, bite=0.0):
    L = 64 * (1 - bite)
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<rect x="-7" y="{-L/2:.1f}" width="14" height="{L:.1f}" rx="4" fill="#ffd54a" stroke="#a8650a" stroke-width="3.5"/>'
            f'<path d="M-2 {-L/2+6:.1f} V{L/2-6:.1f}" stroke="#fff3a0" stroke-width="3" stroke-linecap="round"/></g>')


def carton(x, y, rot=0.0, s=1.0, n=7, crumple=0.0):
    """red fries carton; (x,y) = bottom centre."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    if n > 0 and crumple < 0.5:
        for k in range(n):
            fx = -38 + k * 76 / max(1, n - 1)
            fr = -14 + 28 * h01(k, 7)
            fy = -96 - 22 * h01(k, 9)
            o.append(fry(fx, fy, fr, 1.0))
    if crumple > 0:
        c = crumple
        o.append(f'<path d="M{-44+10*c:.0f} -100 L{-30+8*c:.0f} -60 L{-36:.0f} -30 L-30 0 H30 L36 -30 L{30-6*c:.0f} -62 L{44-12*c:.0f} -100 '
                 f'L{20:.0f} {-86+20*c:.0f} L0 {-104+26*c:.0f} L-20 {-84+18*c:.0f}Z" fill="#e8343a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M-24 -70 l14 22 M14 -78 l-6 30 M-8 -40 l20 10" stroke="#a81a20" stroke-width="5" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M-50 -104 L-34 0 H34 L50 -104 Q 0 -86 -50 -104Z" fill="#e8343a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M-42 -76 Q 0 -60 42 -76" fill="none" stroke="#ffd23c" stroke-width="10"/>'
                 f'<path d="M-38 -60 L-28 -8" stroke="#ff7a7a" stroke-width="7" stroke-linecap="round" opacity="0.7"/>'
                 f'<path d="M-50 -104 Q 0 -86 50 -104" fill="none" stroke="{OL}" stroke-width="6"/>')
    o.append('</g>')
    return "".join(o)


def rod(bx, by, ang, L=330, line=116, item=True, swing=0.0):
    """fishing rod from (bx,by) at angle ang (deg). Returns svg and hook point."""
    a = math.radians(ang)
    tx, ty = bx + L * math.cos(a), by + L * math.sin(a)
    hx, hy = tx + line * math.sin(math.radians(swing)), ty + line * math.cos(math.radians(swing))
    o = [f'<path d="M{tx:.1f} {ty:.1f} L{hx:.1f} {hy:.1f}" stroke="#f4f4f4" stroke-width="3"/>',
         f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{OL}" stroke-width="15" stroke-linecap="round"/>',
         f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#d9a05a" stroke-width="7" stroke-linecap="round"/>',
         f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{bx+70*math.cos(a):.1f}" y2="{by+70*math.sin(a):.1f}" stroke="#3a3f4a" stroke-width="11" stroke-linecap="round"/>',
         f'<circle cx="{bx+40*math.cos(a)+12*math.sin(a):.1f}" cy="{by+40*math.sin(a)-12*math.cos(a):.1f}" r="13" fill="#8a929e" stroke="{OL}" stroke-width="4"/>']
    o.append(f'<path d="M{hx:.1f} {hy:.1f} q0 12 -8 12" fill="none" stroke="#8a929e" stroke-width="3"/>')
    if item:
        o.append(fry(hx, hy + 30, 8 * math.sin(swing / 10), 1.0))
    return "".join(o), (hx, hy + 30)


# ---------------------------------------------------------------- seagull
def gull(x, y, d=-1, rot=0.0, pose="stand", flap=0.0, beak=0.0, look=(0, 0), brow=1.0, item=None, sx=1.0, sy=1.0, wink=False, s=1.0):
    """seagull, drawn facing right then flipped by d. (x,y) body centre."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({d*sx*s:.3f} {sy*s:.3f})">']
    grey, greyd = "#9aa8b8", "#6f7e90"
    # far wing
    if pose == "fly":
        a = 50 * math.sin(flap * 2 * math.pi)
        o.append(f'<g transform="translate(-4 -18) rotate({-a-12:.1f})"><path d="M0 0 Q -30 -70 -96 -96 Q -70 -40 -20 8Z" fill="{greyd}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')
    # tail
    o.append(f'<path d="M-40 -6 L-86 -20 L-80 4 L-90 18 L-40 16Z" fill="#ffffff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M-80 -18 L-86 -20 L-80 4 L-90 18 L-82 16" fill="none" stroke="#2a2a33" stroke-width="7" stroke-linejoin="round"/>')
    # legs
    if pose in ("stand", "laugh"):
        o.append(f'<path d="M-8 30 V54 M14 30 V54" stroke="#e88a2a" stroke-width="7" stroke-linecap="round"/>'
                 f'<path d="M-20 56 h22 M2 56 h24" stroke="#e88a2a" stroke-width="7" stroke-linecap="round"/>')
    else:
        o.append(f'<path d="M-30 26 L-56 34 M-24 30 L-50 42" stroke="#e88a2a" stroke-width="6" stroke-linecap="round"/>')
    # body
    o.append(f'<ellipse cx="0" cy="0" rx="52" ry="36" fill="#dfe6ef" stroke="{OL}" stroke-width="6"/>'
             f'<ellipse cx="4" cy="-6" rx="44" ry="26" fill="#ffffff"/>')
    # head
    hx, hy = 42, -32
    tilt = -28 if pose == "laugh" else 0
    o.append(f'<g transform="translate({hx} {hy}) rotate({tilt})">')
    o.append(f'<circle r="28" fill="#ffffff" stroke="{OL}" stroke-width="6"/>')
    # beak (upper + lower; lower opens)
    ob = beak
    o.append(f'<g transform="rotate({-6*ob:.1f} 22 2)"><path d="M20 -6 L60 0 Q 64 4 58 6 L20 6Z" fill="#ffc21a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>'
             f'<g transform="rotate({26*ob:.1f} 22 6)"><path d="M20 6 L56 7 Q 50 16 20 14Z" fill="#ffb01a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<circle cx="46" cy="10" r="3.5" fill="#e8343a"/></g>')
    if item == "fry":
        o.append(f'<g transform="rotate({26*ob*0.3:.1f} 22 6)">{fry(62, 10, 72, 0.9)}</g>')
    # eye + brow
    lx, ly = look
    if wink:
        o.append(f'<path d="M4 -8 q8 6 16 0" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    else:
        o.append(f'<circle cx="{12+lx*3:.1f}" cy="{-8+ly*3:.1f}" r="6.5" fill="#1a1a22"/><circle cx="{14+lx*3:.1f}" cy="{-10+ly*3:.1f}" r="2.2" fill="#fff"/>')
    if brow > 0:
        o.append(f'<path d="M0 {-20-4*brow:.1f} L26 {-14+2*brow:.1f}" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>')
    o.append('</g>')
    # near wing
    if pose == "fly":
        a = 50 * math.sin(flap * 2 * math.pi)
        o.append(f'<g transform="translate(-2 -14) rotate({-a:.1f})"><path d="M0 0 Q -24 -76 -104 -96 Q -92 -80 -98 -70 Q -60 -36 -22 12Z" fill="{grey}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M-104 -96 Q -92 -80 -98 -70 L-84 -66 Q -82 -84 -104 -96Z" fill="#2a2a33"/></g>')
    elif pose == "dive":
        o.append(f'<path d="M24 -16 Q -20 -40 -96 -26 Q -60 -2 20 8Z" fill="{grey}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M-96 -26 L-70 -14 L-74 -26Z" fill="#2a2a33"/>')
    elif pose == "laugh":
        wob = 10 * math.sin(flap * 2 * math.pi)
        o.append(f'<g transform="rotate({wob:.1f} 10 -10)"><path d="M16 -14 Q -18 -26 -40 -6 Q -14 26 30 18 Q 40 6 16 -14Z" fill="{grey}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')
    else:
        o.append(f'<path d="M22 -16 Q -20 -26 -62 -8 Q -30 18 18 12Z" fill="{grey}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M-62 -8 L-40 -2 L-44 -12Z" fill="#2a2a33"/>')
    if item == "carton":
        # carton hangs from the beak tip
        bx, by = hx + 58, hy + 10
        o.append(f'<g transform="translate({bx} {by}) scale(0.62)">{carton(0, 112, 0, 1.0, 7)}</g>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- baby gull
def fluff_path(rx, ry, n=22, amp=14, seed=0):
    pts = []
    for k in range(n):
        a0 = 2 * math.pi * k / n
        a1 = 2 * math.pi * (k + 0.5) / n
        a2 = 2 * math.pi * (k + 1) / n
        r = 1 + 0.06 * h01(k, seed)
        x0, y0 = rx * math.cos(a0), ry * math.sin(a0)
        cx, cy = (rx + amp) * r * math.cos(a1), (ry + amp) * r * math.sin(a1)
        x2, y2 = rx * math.cos(a2), ry * math.sin(a2)
        if k == 0:
            pts.append(f"M{x0:.1f} {y0:.1f}")
        pts.append(f"Q {cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}")
    return " ".join(pts) + "Z"


def baby(ctx, t, grow, mouth=0.0, look=(0, 0), lick=0.0, lean=0.0, cheeks=0.0, item=False, blink=False):
    if grow <= 0.01:
        return ""
    bx, by = BABY
    s = grow
    cy = lerp(NEST_Y + 30, by, min(1.0, grow))
    breathe = 1 + 0.015 * math.sin(t * 3)
    cid = ctx.uid("bb")
    ctx.defs.append(f'<clipPath id="{cid}"><rect x="500" y="600" width="1000" height="{NEST_Y + 20 - 600}"/></clipPath>')
    o = [f'<g clip-path="url(#{cid})"><g transform="translate({bx:.1f} {cy:.1f}) rotate({lean:.1f}) scale({s*breathe:.3f} {s/breathe:.3f})">']
    fp = fluff_path(220, 178, 24, 16, 3)
    o.append(f'<path d="{fp}" fill="#a9b2bf" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="{fluff_path(190, 150, 20, 12, 5)}" transform="translate(-14 -16)" fill="#c3cad4"/>')
    o.append(f'<path d="{fluff_path(80, 56, 10, 10, 8)}" transform="translate(40 40)" fill="#d8dde4"/>')
    # tuft on top
    o.append(f'<path d="M-10 -186 q-10 -40 14 -54 q-4 26 10 40 q6 -30 30 -34 q-14 24 -8 48z" fill="#a9b2bf" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    # wing nubs
    o.append(f'<path d="M150 20 q50 10 56 60 q-40 6 -66 -20z" fill="#949eab" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    # eyes
    lx, ly = look
    for ex, ey, er in ((-82, -62, 34), (6, -70, 30)):
        if blink:
            o.append(f'<path d="M{ex-er} {ey} q{er} 18 {2*er} 0" fill="none" stroke="#1a1a22" stroke-width="8" stroke-linecap="round"/>')
            continue
        o.append(f'<circle cx="{ex}" cy="{ey}" r="{er+8}" fill="#ffffff" stroke="{OL}" stroke-width="5"/>'
                 f'<circle cx="{ex+lx*10:.1f}" cy="{ey+ly*10:.1f}" r="{er-6}" fill="#1a1a22"/>'
                 f'<circle cx="{ex+lx*10-9:.1f}" cy="{ey+ly*10-10:.1f}" r="8" fill="#fff"/><circle cx="{ex+lx*10+8:.1f}" cy="{ey+ly*10+8:.1f}" r="4" fill="#fff"/>')
    # cheeks bulge (after swallowing)
    if cheeks > 0:
        o.append(f'<ellipse cx="-60" cy="40" rx="{50+30*cheeks:.0f}" ry="{36+20*cheeks:.0f}" fill="#b7c0cc" stroke="{OL}" stroke-width="5" opacity="{cheeks:.2f}"/>')
    # beak: pivot at (-120, 6) (local), pointing left
    px, pyy = -118, -4
    o.append(f'<g transform="translate({px} {pyy})">')
    if mouth > 0.02:
        o.append(f'<path d="M10 -20 L-200 4 L-176 {20+110*mouth:.0f} L10 40Z" fill="#8a1a2a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<ellipse cx="-60" cy="{20+50*mouth:.0f}" rx="{40+20*mouth:.0f}" ry="{10+20*mouth:.0f}" fill="#ff6a8a"/>')
        if item:
            o.append(f'<g transform="translate(-90 {20+40*mouth:.0f}) rotate(-20)">{carton(0, 40, 0, 0.7, 7)}</g>')
    # lower jaw
    o.append(f'<g transform="rotate({-28*mouth:.1f} 0 12)"><path d="M10 12 L-200 16 Q -110 64 10 56Z" fill="#ff9a1a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M-30 46 Q -110 50 -170 26" fill="none" stroke="#e8701a" stroke-width="8" stroke-linecap="round"/></g>')
    # tongue lick
    if lick > 0:
        q = lick
        tx = lerp(-200, -40, q)
        o.append(f'<path d="M-170 10 Q {tx-40:.0f} {-30-20*math.sin(q*math.pi):.0f} {tx:.0f} {-20-24*math.sin(q*math.pi):.0f}" fill="none" stroke="{OL}" stroke-width="26" stroke-linecap="round"/>'
                 f'<path d="M-170 10 Q {tx-40:.0f} {-30-20*math.sin(q*math.pi):.0f} {tx:.0f} {-20-24*math.sin(q*math.pi):.0f}" fill="none" stroke="#ff6a8a" stroke-width="16" stroke-linecap="round"/>')
    # upper jaw
    o.append(f'<g transform="rotate({10*mouth:.1f} 0 0)"><path d="M10 -40 Q -110 -44 -224 12 Q -120 22 10 16Z" fill="#ffc21a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M-40 -26 Q -120 -24 -180 4" fill="none" stroke="#fff3a0" stroke-width="8" stroke-linecap="round" opacity="0.8"/>'
             f'<ellipse cx="-180" cy="6" rx="10" ry="7" fill="#e8343a"/>'
             f'<ellipse cx="-36" cy="-18" rx="7" ry="5" fill="{OL}"/></g>')
    o.append('</g>')
    o.append('</g></g>')
    return "".join(o)


def baby_beak_tip(mouth=0.0):
    # world coords of the (upper) beak opening point, used for aiming
    bx, by = BABY
    return bx - 118 - 190, by - 4 + 30 + 60 * mouth


def bubble(x, y, p, t):
    if p <= 0.01:
        return ""
    s = eback(p)
    o = [f'<g opacity="{min(1, p*3):.2f}">']
    for k, (dx, dy, r) in enumerate(((210, 150, 12), (160, 110, 18))):
        o.append(f'<circle cx="{x+dx:.0f}" cy="{y+dy:.0f}" r="{r*s:.1f}" fill="#ffffff" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">')
    pts = [(-70, 0, 46), (-30, -40, 52), (30, -44, 50), (78, -6, 44), (40, 36, 46), (-30, 38, 46)]
    o.append('<g stroke="#221c2e" stroke-width="10">' + "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fff"/>' for a, b, r in pts) + '</g>')
    o.append("".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#fff"/>' for a, b, r in pts))
    # grapes (purple) + lemon (yellow)
    wob = 3 * math.sin(t * 6)
    o.append(f'<g transform="translate(-34 {wob:.1f})">')
    for gx, gy in ((-18, -24), (6, -24), (-30, -4), (-6, -4), (18, -4), (-18, 16), (6, 16), (-6, 36)):
        o.append(f'<circle cx="{gx}" cy="{gy}" r="13" fill="#9466e0" stroke="{OL}" stroke-width="3.5"/><circle cx="{gx-4}" cy="{gy-4}" r="3.5" fill="#d0b8ff"/>')
    o.append(f'<path d="M-6 -36 q2 -14 12 -18" stroke="#3a7a2a" stroke-width="5" fill="none" stroke-linecap="round"/>'
             f'<path d="M4 -46 q16 -10 22 4 q-14 6 -22 -4z" fill="#5fd36a" stroke="{OL}" stroke-width="3"/></g>')
    o.append(f'<g transform="translate(52 {6-wob:.1f}) rotate(-20)"><path d="M-36 0 Q -30 -26 0 -26 Q 30 -26 36 0 Q 30 26 0 26 Q -30 26 -36 0Z M-36 0 l-8 -2 l8 -4 M36 0 l8 2 l-8 4" fill="#ffd23c" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<ellipse cx="-8" cy="-10" rx="10" ry="5" fill="#fff6b0"/></g>')
    o.append('</g></g>')
    return "".join(o)


# ---------------------------------------------------------------- environment
def scene_back(t):
    o = []
    o.append('<rect x="-600" y="-400" width="2400" height="1760" fill="url(#sky2)"/>')
    o.append(sun(240, 860))
    drift = t * 8
    o.append(cloud(760 + drift, 880, 0.9))
    o.append(cloud(1350 - drift * 0.5, 980, 0.7))
    o.append(cloud(180 + drift * 0.6, 1060, 0.6))
    # far sea
    o.append(f'<rect x="-600" y="1290" width="2400" height="800" fill="url(#sea24)"/>')
    o.append(f'<path d="M-600 1290 H1800" stroke="#e9f7ff" stroke-width="6" opacity="0.8"/>')
    for k in range(14):
        x = -500 + k * 170 + 30 * math.sin(t * 0.8 + k)
        y = 1320 + (k % 4) * 34
        o.append(f'<path d="M{x:.0f} {y} q18 -8 36 0 q18 -8 36 0" fill="none" stroke="#bfe8ff" stroke-width="4" stroke-linecap="round" opacity="0.7"/>')
    # island + lighthouse
    o.append(f'<path d="M100 1294 Q 170 1240 250 1250 Q 330 1240 400 1294Z" fill="#7cc66a" stroke="{OL}" stroke-width="4"/>'
             f'<g transform="translate(260 1250)"><path d="M-16 0 L-11 -96 H11 L16 0Z" fill="#ffffff" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M-14 -30 H14 M-12 -62 H12" stroke="#e8343a" stroke-width="12"/>'
             f'<rect x="-14" y="-118" width="28" height="22" rx="4" fill="#fff3a0" stroke="{OL}" stroke-width="4"/>'
             f'<path d="M-18 -118 L0 -136 L18 -118Z" fill="#e8343a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')
    # sailboat
    bxp = 1380 - t * 14
    o.append(f'<g transform="translate({bxp:.0f} {1300+3*math.sin(t*2):.1f})"><path d="M-40 0 L40 0 L28 18 H-28Z" fill="#e8434a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<path d="M0 0 V-80" stroke="{OL}" stroke-width="4"/><path d="M4 -76 L36 -6 H4Z" fill="#ffffff" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
             f'<path d="M-4 -62 L-28 -6 H-4Z" fill="#ffe08a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>')
    return "".join(o)


def railing():
    o = []
    for x in range(-300, 1400, 190):
        if 960 < x < 1060:
            continue
        o.append(f'<rect x="{x-11}" y="1392" width="22" height="{PY-1392}" rx="4" fill="#a8703f" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-320" y="1386" width="1740" height="20" rx="8" fill="#c48a52" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-320" y="1466" width="1740" height="14" rx="6" fill="#b07a45" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def lamp():
    x = 300
    return (f'<rect x="{x-9}" y="1060" width="18" height="{PY-1060}" fill="#3a4a5a" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{x-20}" y="{PY-40}" width="40" height="40" rx="6" fill="#3a4a5a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x-34} 1062 H{x+34} L{x+22} 1000 H{x-22}Z" fill="#fff6c0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-40} 1000 L{x} 970 L{x+40} 1000Z" fill="#3a4a5a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x} 1004 V1060" stroke="#3a4a5a" stroke-width="4"/>')


def barrel(x):
    return (f'<g transform="translate({x} {PY})"><path d="M-60 0 Q -74 -80 -60 -160 H60 Q 74 -80 60 0Z" fill="#b5773e" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-68 -40 H68 M-68 -120 H68" stroke="#5a5f6a" stroke-width="12"/>'
            f'<path d="M-30 -150 V-10 M10 -152 V-8" stroke="#9a6030" stroke-width="5"/>'
            f'<ellipse cx="0" cy="-160" rx="60" ry="12" fill="#c98a4f" stroke="{OL}" stroke-width="5"/></g>')


def rope_coil(x):
    return (f'<g transform="translate({x} {PY})"><ellipse cx="0" cy="-16" rx="62" ry="18" fill="#e0c07a" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="-22" rx="44" ry="12" fill="none" stroke="#b8954a" stroke-width="5"/>'
            f'<ellipse cx="0" cy="-26" rx="24" ry="6" fill="#8a6a2a"/></g>')


def deck(t):
    o = []
    # legs into the water (behind fascia)
    for x in range(-260, 1400, 210):
        o.append(f'<rect x="{x-16}" y="{PY+50}" width="32" height="420" fill="#6a4a30" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<path d="M-400 {PY-14} H1500 V{PY} H-400Z" fill="#c9915a" stroke="{OL}" stroke-width="5"/>')
    o.append(f'<rect x="-400" y="{PY}" width="1900" height="58" fill="#9a6538" stroke="{OL}" stroke-width="5"/>')
    for x in range(-380, 1500, 120):
        o.append(f'<path d="M{x} {PY+4} V{PY+54}" stroke="#7a4c28" stroke-width="5"/>'
                 f'<circle cx="{x+60}" cy="{PY+18}" r="4" fill="#5a3a20"/><circle cx="{x+60}" cy="{PY+40}" r="4" fill="#5a3a20"/>')
    o.append(f'<path d="M-400 {PY+30} H1500" stroke="#b07a45" stroke-width="4" opacity="0.6"/>')
    return "".join(o)


def piling(t, shake=0.0):
    dx = shake
    o = [f'<g transform="translate({dx:.1f} 0)">']
    o.append(f'<rect x="{PX-36}" y="{PTOP}" width="72" height="{2000-PTOP}" rx="10" fill="#8a5a34" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M{PX-18} {PTOP+20} V2000 M{PX+12} {PTOP+40} V2000" stroke="#6a4224" stroke-width="5"/>'
             f'<ellipse cx="{PX}" cy="{PTOP}" rx="36" ry="9" fill="#a8703f" stroke="{OL}" stroke-width="5"/>')
    for y in (1420, 1446):
        o.append(f'<path d="M{PX-40} {y} Q {PX} {y+14} {PX+40} {y}" fill="none" stroke="#e0c07a" stroke-width="12"/>'
                 f'<path d="M{PX-40} {y} Q {PX} {y+14} {PX+40} {y}" fill="none" stroke="{OL}" stroke-width="3" opacity="0.5"/>')
    o.append('</g>')
    return "".join(o)


def nest_back(shake=0.0):
    x = PX + shake
    return f'<ellipse cx="{x:.1f}" cy="{NEST_Y-2}" rx="88" ry="20" fill="#5a3a1e" stroke="{OL}" stroke-width="5"/>'


def nest_front(t, shake=0.0, rumble=0.0):
    x = PX + shake + rumble * 6 * math.sin(t * 70)
    y = NEST_Y
    o = [f'<path d="M{x-96:.1f} {y-4} Q {x-90:.1f} {y+40} {x:.1f} {y+44} Q {x+90:.1f} {y+40} {x+96:.1f} {y-4} Q {x:.1f} {y+14} {x-96:.1f} {y-4}Z" fill="#a8743a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>']
    for k in range(9):
        a = -70 + k * 18
        sx0 = x - 80 + k * 20
        o.append(f'<path d="M{sx0:.0f} {y+4+10*h01(k,1):.0f} l{30*math.cos(math.radians(a))+26:.0f} {14*math.sin(math.radians(a))+10:.0f}" stroke="#7a4c22" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<path d="M{x-104:.0f} {y-2} l24 6 M{x+100:.0f} {y-6} l-26 10 M{x-60:.0f} {y+30} l-30 10 M{x+64:.0f} {y+30} l30 8" stroke="#7a4c22" stroke-width="6" stroke-linecap="round"/>')
    return "".join(o)


def water_front(t):
    pts = " ".join(f"L{x} {WATER + 8*math.sin(x/60 + t*3):.1f}" for x in range(-400, 1520, 20))
    o = [f'<path d="M-400 2400 L-400 {WATER} {pts} L1500 2400Z" fill="url(#sea24f)"/>',
         f'<path d="M-400 {WATER} {pts}" fill="none" stroke="#e9fbff" stroke-width="8" stroke-linecap="round"/>']
    for k, (fx0, fy, sp, col) in enumerate(((200, 1900, 40, "#ff9a3a"), (1100, 1990, -30, "#ffd23c"), (650, 2080, 26, "#ff6a8a"))):
        fx = fx0 + sp * t
        dd = 1 if sp > 0 else -1
        wag = 8 * math.sin(t * 9 + k)
        o.append(f'<g transform="translate({fx:.0f} {fy + 6*math.sin(t*2+k):.0f}) scale({dd} 1)" opacity="0.75">'
                 f'<path d="M-40 0 L-62 {-16+wag:.0f} L-62 {16+wag:.0f}Z" fill="{col}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<ellipse rx="40" ry="22" fill="{col}" stroke="{OL}" stroke-width="4"/><circle cx="20" cy="-5" r="4.5" fill="{OL}"/></g>')
    for k in range(4):
        x = 100 + k * 330 + 30 * math.sin(t * 0.7 + k)
        o.append(f'<path d="M{x:.0f} {WATER+20} L{x-60:.0f} 2300 L{x+20:.0f} 2300 L{x+40:.0f} {WATER+20}Z" fill="#ffffff" opacity="0.07"/>')
    for k in range(10):
        x = -300 + k * 180 + 20 * math.sin(t + k)
        y = WATER + 60 + (k % 3) * 70
        o.append(f'<path d="M{x:.0f} {y:.0f} q30 -10 60 0" fill="none" stroke="#bff0ff" stroke-width="5" stroke-linecap="round" opacity="0.5"/>')
    return "".join(o)


def splash(x, t, t0, big=1.0):
    q = seg(t, t0, t0 + 0.7)
    if q <= 0 or q >= 1:
        return ""
    o = []
    for k in range(9):
        a = math.radians(-160 + k * 17.5)
        v = (260 + 160 * h01(k, 5)) * big
        px = x + v * q * math.cos(a)
        py = WATER - 10 + v * q * math.sin(a) + 900 * q * q
        o.append(f'<path d="M{px:.0f} {py-14:.0f} q12 18 0 26 q-12 -8 0 -26z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-q:.2f}"/>')
    o.append(f'<ellipse cx="{x}" cy="{WATER}" rx="{60+200*q*big:.0f}" ry="{10+20*q:.0f}" fill="none" stroke="#ffffff" stroke-width="{8*(1-q):.1f}" opacity="{1-q:.2f}"/>')
    sp = math.sin(math.pi * min(1, q * 1.6))
    o.append(f'<path d="M{x-70*big:.0f} {WATER} Q {x-40*big:.0f} {WATER-160*sp*big:.0f} {x:.0f} {WATER-190*sp*big:.0f} Q {x+40*big:.0f} {WATER-160*sp*big:.0f} {x+70*big:.0f} {WATER}Z" fill="#dff6ff" stroke="#3a6a8a" stroke-width="4" opacity="{0.9*(1-q):.2f}"/>')
    return "".join(o)


def bubbles(x, y, t, t0, n=6):
    q = t - t0
    if q < 0 or q > 1.4:
        return ""
    o = []
    for k in range(n):
        p = q - k * 0.12
        if p <= 0 or p > 0.9:
            continue
        yy = y - p * 120
        xx = x + 20 * math.sin(p * 9 + k) + (k - n / 2) * 10
        o.append(f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{8+4*(k%3)}" fill="#e9fbff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p/0.9:.2f}"/>')
    return "".join(o)


def wind_blast(t, amt):
    if amt <= 0.02:
        return ""
    o = []
    for k in range(9):
        p = (t * 2.6 + k * 0.137) % 1
        y0 = 1150 + k * 34
        x0 = 780 - p * 640
        yy = y0 + p * 200
        o.append(f'<path d="M{x0:.0f} {yy:.0f} q-60 {16+6*(k%3)} -140 {30+10*(k%2)}" fill="none" stroke="#ffffff" stroke-width="{10-k%3*2}" stroke-linecap="round" opacity="{amt*0.85*math.sin(p*math.pi):.2f}"/>')
    return "".join(o)


def sweat_drop(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    return f'<path d="M{x:.0f} {y-20+30*p:.0f} q14 20 0 30 q-14 -10 0 -30z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p*p:.2f}"/>'


def dust(x, y, t, t0):
    q = seg(t, t0, t0 + 0.5)
    if q <= 0 or q >= 1:
        return ""
    return "".join(f'<circle cx="{x+60*q*(k-1):.0f}" cy="{y-20*q:.0f}" r="{16+26*q:.0f}" fill="#f2e2c0" stroke="#c8b08a" stroke-width="3" opacity="{0.8*(1-q):.2f}"/>' for k in range(3))


# ---------------------------------------------------------------- character extras
def g_extra(x, y, s, rot, sx, sy, kind, t, red=0.0):
    ink = mix_hex(INK, "#3a0505", red)
    base = mix_hex("#9466e0", "#ff6a52", red)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    if kind == "open":       # blissful, about to eat
        o.append(cover + f'<path d="M-56 20 q18 -16 36 0 M20 20 q18 -16 36 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-70 -24 Q -46 -34 -20 -26 M20 -26 Q 46 -34 70 -24" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 58 Q 0 50 30 58 Q 28 104 0 106 Q -28 104 -30 58Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<ellipse cx="0" cy="92" rx="16" ry="8" fill="#ff6a8a"/>')
    elif kind == "chomp":    # bites the air
        o.append(cover + f'<path d="M-58 8 l20 10 l-20 10 M58 8 l-20 10 l20 10" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-74 -30 L -20 -8 M74 -30 L 20 -8" fill="none" stroke="{ink}" stroke-width="17" stroke-linecap="round"/>'
                 f'<rect x="-44" y="62" width="88" height="30" rx="10" fill="#fff" stroke="{ink}" stroke-width="8"/>'
                 f'<path d="M-44 77 h88 M-22 62 v30 M0 62 v30 M22 62 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "laugh":
        o.append(cover + f'<path d="M-56 22 q18 -16 36 0 M20 22 q18 -16 36 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M-72 -28 Q -44 -20 -16 -8 M72 -28 Q 44 -20 16 -8" fill="none" stroke="{ink}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-40 56 Q 0 64 40 56 Q 34 100 0 102 Q -34 100 -40 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-34 60 Q 0 68 34 60 L30 72 Q 0 78 -30 72Z" fill="#fff"/>')
    elif kind == "wind":     # cheeks flapping in the blast
        w = 10 * math.sin(t * 70)
        o.append(f'<path d="M-100 40 q-20 {w:.0f} -40 0 M-100 70 q-22 {-w:.0f} -44 0" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round" opacity="0.8"/>')
    o.append('</g>')
    return "".join(o)


def n_face(x, y, r, rot, sx, sy, kind, t, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    blush = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
             '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    eyes = (f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
            f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>')
    if kind == "smug":
        o.append(blush + f'<path d="M-21 -4 h14 M7 -4 h14" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-21 -10 q7 -4 14 0 M7 -10 q7 -4 14 0" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-8 12 q10 6 18 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "frown":
        o.append(eyes + blush + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(f'<path d="M-21 -8 l12 5 l-12 5 M21 -8 l-12 5 l12 5" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<rect x="-14" y="8" width="28" height="12" rx="3" fill="#fff" stroke="{d}" stroke-width="3.5"/><path d="M-14 14 h28" stroke="{d}" stroke-width="2.5"/>' + blush)
    elif kind == "uhoh":
        o.append(eyes + blush + f'<path d="M-24 -18 l12 -5 M24 -18 l-12 -5" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="15" rx="6" ry="8" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "look":
        o.append(eyes + blush + f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif kind == "open":
        o.append(f'<path d="M-21 -2 q7 -10 14 0 M7 -2 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>' + blush +
                 f'<ellipse cx="0" cy="15" rx="9" ry="10" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "peek":      # only eyes (in the water), worried brows
        o.append(eyes + f'<path d="M-24 -18 l12 -5 M24 -18 l-12 -5" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- gull state
def tangent_rot(p0, p1, d):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    if abs(dx) + abs(dy) < 1e-6:
        return 0.0
    a = math.degrees(math.atan2(dy, dx))     # world angle of motion
    if d < 0:                               # facing left: rot maps (-1,0) to motion
        a = a - 180
        while a < -180:
            a += 360
        while a > 180:
            a -= 360
    return max(-80, min(80, a))


def path_pose(fn, t, a, b, dt=0.01):
    q = seg(t, a, b)
    p0 = fn(q)
    p1 = fn(min(1, q + dt))
    if q >= 1:
        p1 = p0
        p0 = fn(1 - dt)
    d = 1 if p1[0] >= p0[0] else -1
    return p0, d, tangent_rot(p0, p1, d)


STUCK = (906, 1460)
PICK = (708, 1486)


def gull_state(t):
    s = dict(x=GULL_HOME[0], y=GULL_HOME[1], d=-1, rot=0.0, pose="stand", flap=0.0, beak=0.0, look=(-1, 0.3), brow=1.0,
             item=None, sx=1.0, sy=1.0, wink=False, vis=True)
    gh = GULL_HOME
    if t < T_G1_GO:
        s["rot"] = -6 * seg(t, 0.05, T_G1_GO)
        return s
    if t < T_G1_SNATCH:
        f = lambda q: bez2(eio(q) * 0.4 + q * 0.6, gh, (760, 1180), (548, 1470))
        (x, y), d, r = path_pose(f, t, T_G1_GO, T_G1_SNATCH)
        s.update(x=x, y=y, d=d, rot=r, pose="dive", look=(1, 0))
        return s
    if t < T_G1_BACK:
        f = lambda q: bez3(q, (548, 1470), (360, 1420), (560, 1040), gh)
        (x, y), d, r = path_pose(f, t, T_G1_SNATCH, T_G1_BACK)
        s.update(x=x, y=y, d=d, rot=r * 0.6, pose="fly", flap=(t - T_G1_SNATCH) * 5.5, item="fry", look=(1, 0))
        return s
    if t < T_G2_GO:
        sx, sy = squash(t, T_G1_BACK, 0.22, 0.25)
        s.update(sx=sx, sy=sy)
        if t < T_G1_GULP:
            s["item"] = "fry"
            s["beak"] = 0.2
        elif t < T_G1_GULP + 0.12:
            s["beak"] = 0.6
            s["rot"] = 18
        if T_G1_SQ <= t < T_G1_SQ + 0.32:
            s["beak"] = 0.9 * math.sin(math.pi * (t - T_G1_SQ) / 0.32)
            s["rot"] = -10
        s["look"] = (-1, 0.4) if t > T_G1_SQ + 0.3 else (-1, 0.2)
        return s
    if t < T_G2_SNATCH:
        f = lambda q: bez2(eio(q) * 0.4 + q * 0.6, gh, (920, 1330), (716, 1474))
        (x, y), d, r = path_pose(f, t, T_G2_GO, T_G2_SNATCH)
        s.update(x=x, y=y, d=d, rot=r, pose="dive", look=(1, 0))
        return s
    if t < T_G2_BACK:
        f = lambda q: bez3(q, (716, 1474), (560, 1440), (700, 1060), gh)
        (x, y), d, r = path_pose(f, t, T_G2_SNATCH, T_G2_BACK)
        s.update(x=x, y=y, d=d, rot=r * 0.6, pose="fly", flap=(t - T_G2_SNATCH) * 5.5, item="fry", look=(1, 0))
        return s
    if t < T_EYE:
        sx, sy = squash(t, T_G2_BACK, 0.22, 0.25)
        s.update(sx=sx, sy=sy)
        if t < T_G2_GULP:
            s["item"], s["beak"] = "fry", 0.2
        elif t < T_G2_GULP + 0.12:
            s["beak"], s["rot"] = 0.6, 18
        if T_CACKLE0 <= t < T_CACKLE1:
            q = (t - T_CACKLE0)
            s["pose"] = "laugh"
            s["flap"] = q * 6
            s["beak"] = 0.5 + 0.4 * abs(math.sin(q * 22))
            s["rot"] = 6 * math.sin(q * 22)
            s["y"] = gh[1] - 6 * abs(math.sin(q * 22))
            s["brow"] = 0.6
        s["look"] = (-1, 0.5)
        if t > T_GRAB_ROD:
            s["look"] = (-1, 0.6)
        return s
    if t < T_HOP:
        # eyes the dangling fry, leans in
        q = eio(seg(t, T_EYE, T_HOP))
        s["rot"] = -20 * q
        s["look"] = (-1, 1)
        s["x"] = gh[0] - 6 * q
        s["brow"] = 1.4
        return s
    if t < T_DIVE0:
        q = seg(t, T_HOP, T_DIVE0)
        s.update(x=lerp(gh[0], 1022, q), y=lerp(gh[1], 1150, eout(q)), pose="fly", flap=q * 0.8, rot=-10, look=(-1, 1))
        return s
    if t < T_STUCK:
        q = ein(seg(t, T_DIVE0, T_STUCK)) * 0.7 + seg(t, T_DIVE0, T_STUCK) * 0.3
        s.update(x=lerp(1022, STUCK[0], q), y=lerp(1150, STUCK[1], q), pose="dive", rot=lerp(-60, -90, q), look=(-1, 0), brow=1.4)
        return s
    if t < T_FREE:
        k = t - T_STUCK
        wob = 16 * math.sin(k * 30) * math.exp(-k * 4)
        s.update(x=STUCK[0] - wob * 0.8, y=STUCK[1], pose="dive", rot=-90 + wob, look=(0.5, -1), brow=0.0)
        s["sx"], s["sy"] = squash(t, T_STUCK, 0.2, 0.3)
        return s
    if t < T_ZIP:
        q = seg(t, T_FREE, T_ZIP)
        if q < 0.3:
            qq = eout(q / 0.3)
            s.update(x=lerp(STUCK[0], 880, qq), y=lerp(STUCK[1], 1400, qq), rot=lerp(-90, 0, qq), pose="fly", flap=q * 3, look=(-1, 0.5))
        else:
            qq = eio((q - 0.3) / 0.7)
            s.update(x=lerp(880, PICK[0], qq), y=lerp(1400, PICK[1], qq), rot=-8, pose="dive", look=(-1, 0.5), brow=1.4)
        return s
    if t < T_NEST2:
        f = lambda q: bez2(q, PICK, (840, 1200), gh)
        (x, y), d, r = path_pose(f, t, T_ZIP, T_NEST2)
        s.update(x=x, y=y, d=d, rot=r * 0.5, pose="fly", flap=(t - T_ZIP) * 6, item="carton", look=(1, 0))
        return s
    if t < T_HOPOFF:
        sx, sy = squash(t, T_NEST2, 0.22, 0.25)
        s.update(sx=sx, sy=sy, look=(-1, 0.4))
        if t < T_PUT:
            s["item"] = "carton"
        if T_G_EAT - 0.15 <= t < T_G_EAT:
            s["rot"] = -30
            s["look"] = (-1, 1)
        elif T_G_EAT <= t < T_G_EAT + 0.2:
            s["item"], s["beak"], s["rot"] = "fry", 0.2, 10
        elif T_G_EAT + 0.2 <= t < T_G_EAT + 0.32:
            s["beak"], s["rot"] = 0.6, 18
        if t >= T_BUTT:
            k = t - T_BUTT
            s["x"] += 10 * math.sin(k * 40) * math.exp(-k * 6)
            s["rot"] += 8 * math.sin(k * 30) * math.exp(-k * 6)
            s["look"], s["brow"] = (-1, 1), 1.5
        if T_DROP - 0.2 <= t < T_DROP:
            s["rot"], s["look"] = -30, (-1, 1)
        elif T_DROP <= t < T_DROP + 0.15:
            s["item"], s["rot"] = "fry", 25
        elif t >= T_DROP + 0.15:
            s["look"], s["brow"], s["rot"] = (0, 1), 0.3, 0
        return s
    # hop off and hover with the carton
    q = seg(t, T_HOPOFF, T_RISE0 + 0.2)
    x, y = arc(eio(q), gh, HOVER, 60)
    s.update(x=x + 6 * math.sin(t * 2.2) * q, y=y + 10 * math.sin(t * 3.1) * q, pose="fly", flap=t * 4.8, item="carton", look=(-1, 0.3), brow=0.6)
    if t < T_TOSS0 - 0.3:
        s["look"] = (-1, 0.2)
    if T_TOSS0 - 0.15 <= t < T_TOSS0 + 0.15:
        s["rot"] = 25 * math.sin(math.pi * seg(t, T_TOSS0 - 0.15, T_TOSS0 + 0.15))
    if t >= T_TOSS0:
        s["item"] = None
    if t >= T_WINK:
        s["wink"] = True
        s["brow"] = 0.3
    return s


# ---------------------------------------------------------------- grumpo state
def g_hand_rest(gx, gy):
    return None


def grumpo_state(t):
    g = dict(x=GHOME, y=GY0, sx=1.0, sy=1.0, rot=0.0, ex="smug", kind=None, kind2=None, red=0.0, look=(0.6, 0.2),
             rh=None, lh=None, item=None, item_rot=0, vis=True, hat=None, water=False, sweat=0.0)
    if t < T_STOMP0:
        g["x"], g["y"] = GHOME, GY0
    shR = lambda: (g["x"] + 98 * GS * g["sx"], g["y"] + 20 * GS * g["sy"])
    mouth = (GHOME + 44, GY0 + 62)
    cart_top = (CART[0] - 18, CART[1] - 118)
    # --- B1: lift fry, chomp air
    if t < T_G1_SNATCH:
        q = eio(seg(t, 0.0, 0.42))
        g["rh"] = (lerp(cart_top[0], mouth[0] + 34, q), lerp(cart_top[1], mouth[1] - 10, q))
        g["item"], g["item_rot"] = "fry", lerp(10, -40, q)
        g["ex"], g["kind"] = ("smug", None) if t < 0.28 else ("none", "open")
        g["look"] = (0.8, 0.4)
    elif t < T_CHOMP + 0.18:
        g["rh"] = (mouth[0] + 34, mouth[1] - 10)
        if t < T_CHOMP:
            g["ex"], g["kind"] = "none", "open"
        else:
            g["ex"], g["kind"] = "none", "chomp"
            g["sx"], g["sy"] = squash(t, T_CHOMP, 0.18, 0.12)
    elif t < 1.42:
        g["ex"], g["look"] = "shock", (0.8, 0.8)
        q = seg(t, T_CHOMP + 0.18, T_CHOMP + 0.35)
        g["rh"] = (mouth[0] + 34 + 20 * q, mouth[1] - 10 + 10 * q)
    elif t < T_NLAUGH0:
        g["ex"], g["look"], g["red"] = "angry", (1, -1), 0.15
    elif t < T_G2_GO + 0.2:
        g["ex"], g["look"], g["red"] = "angry", (1, 0), 0.25
    elif t < T_G2_SNATCH + 0.1:
        g["ex"], g["look"] = "grumpy", (1, 0.2)
    elif t < 3.15:
        g["ex"], g["kind"] = "none", "laugh"
        k = t - (T_G2_SNATCH + 0.1)
        g["y"] = GY0 - 8 * abs(math.sin(k * 16))
    elif t < T_GLARE:
        g["ex"], g["look"] = "suspicious", (1, -1)
    elif t < T_LOOKEACH:
        g["ex"], g["look"], g["red"] = "angry", (1, -1), 0.3
    elif t < T_BUMP + 0.22:
        g["ex"], g["look"] = "grumpy", (1, 0)
        nod = pulse(t, T_NOD + 0.05, 0.07)
        g["y"] = GY0 + 14 * nod
        g["sy"] = 1 - 0.05 * nod
        if t > T_NOD + 0.1:
            g["ex"] = "smug"
        q = eout(seg(t, T_NOD + 0.02, T_BUMP))
        sh = shR()
        g["rh"] = (lerp(sh[0] + 10, 604, q), lerp(sh[1] + 30, 1430, q))
    elif t < T_IDEA + 0.1:
        g["ex"], g["look"] = "smug", (1, 0)
    elif t < T_FLICK0:
        g["ex"], g["look"] = "smug", (1, -0.5)
        q = eio(seg(t, T_IDEA + 0.1, T_FLICK0 - 0.1))
        q2 = eio(seg(t, T_FLICK0 - 0.25, T_FLICK0))
        hx = lerp(cart_top[0], 560, q2)
        hy = lerp(cart_top[1], 1420, q2)
        g["rh"] = (lerp(shR()[0] + 10, hx, eout(seg(t, T_IDEA + 0.1, T_IDEA + 0.3))), lerp(shR()[1] + 30, hy, eout(seg(t, T_IDEA + 0.1, T_IDEA + 0.3))))
        if t > T_IDEA + 0.3:
            g["item"], g["item_rot"] = "fry", 0
    elif t < T_FLICK0 + 0.25:
        q = eout(seg(t, T_FLICK0, T_FLICK0 + 0.12))
        g["rh"] = (lerp(560, 640, q), lerp(1420, 1360, q))
        g["ex"], g["look"] = "smug", (1, -1)
    elif t < T_STUCK:
        g["ex"], g["look"] = "suspicious", (1, -1)
        if t > T_DIVE0:
            g["ex"] = "shock"
            g["look"] = (1, -0.3)
    elif t < T_HI5_0:
        g["ex"], g["kind"] = "none", "laugh"
        k = t - T_STUCK
        g["y"] = GY0 - 10 * abs(math.sin(k * 15))
    elif t < T_NOTICE:
        g["ex"], g["kind"] = "none", "laugh"
        q = eout(seg(t, T_HI5_0, T_HI5))
        sh = shR()
        g["rh"] = (lerp(sh[0] + 20, 596, q), lerp(sh[1], 1292, q))
        if t > T_HI5:
            g["rh"] = (596, 1292)
            g["sx"], g["sy"] = squash(t, T_HI5, 0.2, 0.1)
    elif t < T_NEST_LOOK:
        g["ex"], g["look"] = "shock", (1, 1)
        if t < T_NOTICE + 0.12:
            g["rh"] = (596, 1292 + 40 * eio(seg(t, T_NOTICE, T_NOTICE + 0.12)))
    elif t < T_STOMP0:
        g["ex"], g["look"], g["red"] = "angry", (1, -1), 0.35
    elif t < T_STOMP1:
        q = seg(t, T_STOMP0, T_STOMP1)
        g["x"] = lerp(GHOME, GX2, eio(q))
        hop = abs(math.sin(q * math.pi * 2))
        g["y"] = GY0 - 28 * hop
        g["rot"] = 6 * math.sin(q * math.pi * 2)
        g["ex"], g["look"], g["red"] = "angry", (1, -1), 0.35
    elif t < T_FIST0:
        g["x"], g["y"] = GX2, GY0
        g["sx"], g["sy"] = squash(t, T_STOMP1, 0.25, 0.2)
        g["ex"], g["look"], g["red"] = "angry", (1, -1), 0.35
    elif t < T_FIST1:
        g["x"], g["y"] = GX2, GY0
        g["ex"], g["look"], g["red"] = "angry", (1, -1), 0.4
        sh = shR()
        w = math.sin((t - T_FIST0) * 26)
        q = eout(seg(t, T_FIST0, T_FIST0 + 0.12))
        g["rh"] = (lerp(sh[0], sh[0] + 40 + 10 * w, q), lerp(sh[1], sh[1] - 170 + 14 * w, q))
        g["fist"] = True
    else:
        g["x"], g["y"] = GX2, GY0
        if t < T_RISE0:
            g["ex"], g["look"] = "suspicious", (1, -0.6)
        elif t < T_SQ0:
            g["ex"], g["look"] = "shock", (1, -1)
            g["y"] = GY0 + 10 * eout(seg(t, T_RISE0, T_RISE0 + 0.3))
        elif t < T_SQ1:
            k = (t - T_SQ0)
            g["ex"], g["kind"], g["look"] = "shock", "wind", (1, -1)
            g["rot"] = -14 * eout(seg(t, T_SQ0, T_SQ0 + 0.15)) + 2 * math.sin(k * 50)
            g["sx"], g["sy"] = 1.08 + 0.03 * math.sin(k * 60), 0.92
            g["x"] = GX2 - 24 * eout(seg(t, T_SQ0, T_SQ0 + 0.2))
            g["y"] = GY0 + 9
        elif t < T_LEAP0:
            g["x"] = GX2 - 24
            g["y"] = GY0
            g["rot"] = -14 * (1 - eout(seg(t, T_SQ1, T_SQ1 + 0.3)))
            g["ex"], g["look"] = "shock", (1, -1)
            if t > 12.35:
                g["ex"], g["look"] = "suspicious", (1, -1)
            if t > T_SELF:
                g["ex"], g["look"] = "grumpy", (0, 1)
            if t > T_REAL:
                g["ex"], g["look"] = "shock", (1, -1)
                g["sweat"] = seg(t, T_REAL, T_REAL + 0.5)
        else:
            # leap into the water in front of the pier, then peek
            if t < T_LEAP1:
                q = seg(t, T_LEAP0, T_LEAP1)
                g["x"], g["y"] = arc(q, (GX2 - 24, GY0), (585, 1688), 120)
                g["rot"] = -40 * q
                g["ex"], g["look"] = "shock", (0, -1)
                g["sx"], g["sy"] = 0.95, 1.08
            else:
                g["water"] = True
                k = t - T_LEAP1
                base = 1688 + 40 * math.exp(-k * 6) * math.cos(k * 14)
                sink = ein(seg(t, T_SINK0, T_SINK1)) * 260
                g["x"], g["y"] = 585, base + 5 * math.sin(t * 3) + sink
                g["ex"], g["look"] = "grumpy", (1, -1)
                if T_SWALLOW - 0.1 < t < T_BURP:
                    g["look"] = (1, -0.6)
                if t >= T_BURP:
                    g["ex"], g["look"] = "shock", (1, -1)
                if t >= T_HAT:
                    g["hat"] = True
                    g["ex"], g["look"] = "angry", (0, -1)
                if t >= T_BUB2 + 0.1:
                    g["ex"], g["look"] = "shock", (1, -1)
    return g


def nibbo_state(t):
    n = dict(x=NHOME, y=NY0, sx=1.0, sy=1.0, rot=0.0, ex="none", face="look", look=(-1, 0), lh=None, rh=None,
             item=None, vis=True, water=False, rod=None)
    cart_top = (CART[0] + 16, CART[1] - 118)
    mouthN = (NHOME - 20, NY0 + 20)
    shL = lambda: (n["x"] - 70 * n["sx"], n["y"] + 10)
    shRr = lambda: (n["x"] + 70 * n["sx"], n["y"] + 10)
    if t < T_NLAUGH0:
        n["face"], n["look"] = "look", (-1, 0)
        if t > T_CHOMP:
            n["face"], n["look"] = "look", (-1, 0.3)
        if t > 1.2:
            n["ex"], n["face"] = "joy", None
    elif t < T_NLAUGH1:
        n["ex"], n["face"] = "joy", None
        k = t - T_NLAUGH0
        n["y"] = NY0 - 22 * abs(math.sin(k * 14))
        n["rot"] = 6 * math.sin(k * 14)
    elif t < T_G2_SNATCH:
        q = eio(seg(t, T_NLAUGH1, T_NLAUGH1 + 0.3))
        n["lh"] = (lerp(cart_top[0], mouthN[0] - 26, q), lerp(cart_top[1], mouthN[1] - 6, q))
        n["item"] = "fry"
        n["face"] = "open" if t > T_NLAUGH1 + 0.18 else "look"
        n["look"] = (-1, 0.5)
    elif t < 3.0:
        q = seg(t, T_G2_SNATCH, 3.0)
        n["rot"] = -400 * eout(q)
        n["ex"], n["face"] = "wow", None
        n["sx"] = 1 + 0.06 * math.sin(q * 20)
    elif t < 3.2:
        n["ex"], n["face"] = "dizzy", None
    elif t < T_GLARE:
        n["face"], n["look"] = "uhoh", (1, -1)
    elif t < T_LOOKEACH:
        n["face"], n["look"] = "frown", (1, -1)
    elif t < T_BUMP + 0.22:
        n["face"], n["look"] = "frown", (-1, 0)
        nod = pulse(t, T_NOD + 0.05, 0.07)
        n["y"] = NY0 + 14 * nod
        if t > T_NOD + 0.1:
            n["face"] = "smug"
        q = eout(seg(t, T_NOD + 0.02, T_BUMP))
        sh = shL()
        n["lh"] = (lerp(sh[0], 618, q), lerp(sh[1] + 20, 1432, q))
    elif t < T_GRAB_ROD:
        n["ex"], n["face"] = ("wow", None) if t > T_IDEA else ("none", "smug")
    elif t < T_YANK0:
        n["ex"], n["face"], n["look"] = "none", "look", (1, -1)
        if t > T_ROD_UP + 0.4:
            n["face"] = "smug"
        q = eout(seg(t, T_GRAB_ROD, T_GRAB_ROD + 0.15))
        q2 = eio(seg(t, T_GRAB_ROD + 0.12, T_ROD_UP))
        hx, hy = lerp(858, 830, q2), lerp(1440, 1480, q2)
        sh = shRr()
        n["rh"] = (lerp(sh[0], hx, q), lerp(sh[1] + 20, hy, q))
        ang = lerp(-81, -65.8, q2)
        if t < T_GRAB_ROD + 0.12:
            ang = -81
        n["rod"] = (n["rh"][0], n["rh"][1], ang, 4 * math.sin(t * 5))
    elif t < T_ROD_DROP:
        q = eout(seg(t, T_YANK0, T_YANK1))
        n["face"] = "strain" if t < T_STUCK else "smug"
        if t >= T_STUCK:
            n["ex"], n["face"] = "joy", None
        n["rh"] = (830 - 20 * q, 1480 - 20 * q)
        n["rod"] = (n["rh"][0], n["rh"][1], lerp(-65.8, -128, q), -30 * q + 10 * math.sin(t * 9) * q)
        n["x"] = NHOME - 10 * q
    elif t < T_HI5_0:
        n["ex"], n["face"] = "joy", None
        n["x"] = NHOME - 10
        k = t - T_ROD_DROP
        n["y"] = NY0 - 20 * abs(math.sin(k * 15))
    elif t < T_NOTICE:
        n["ex"], n["face"] = "joy", None
        n["x"] = NHOME - 10
        q = eout(seg(t, T_HI5_0, T_HI5))
        sh = shL()
        n["lh"] = (lerp(sh[0], 616, q), lerp(sh[1], 1292, q))
        if t > T_HI5:
            n["lh"] = (616, 1292)
            n["sx"], n["sy"] = squash(t, T_HI5, 0.2, 0.15)
    elif t < T_NEST_LOOK:
        n["x"] = NHOME - 10
        n["face"], n["look"] = "uhoh", (-1, 1)
        if t < T_NOTICE + 0.12:
            n["lh"] = (616, 1292 + 40 * eio(seg(t, T_NOTICE, T_NOTICE + 0.12)))
    elif t < T_STOMP0:
        n["x"] = NHOME - 10
        n["face"], n["look"] = "frown", (1, -1)
    elif t < T_BUTT - 0.12:
        q = seg(t, T_STOMP0, T_BUTT - 0.25)
        n["x"] = lerp(NHOME - 10, NX2 - 30, eio(q))
        n["y"] = NY0 - 40 * abs(math.sin(q * math.pi * 3))
        n["face"], n["look"] = "frown", (1, -1)
    elif t < T_RISE0:
        q = seg(t, T_BUTT - 0.12, T_BUTT)
        back = seg(t, T_BUTT, T_BUTT + 0.25)
        n["x"] = lerp(NX2 - 30, NX2, ein(q)) - 22 * math.sin(math.pi * back)
        n["face"], n["look"] = "frown", (1, -1)
        if t >= T_BUTT:
            n["sx"], n["sy"] = squash(t, T_BUTT, 0.25, -0.25)
            n["face"] = "strain" if t < T_BUTT + 0.25 else "frown"
        if t > T_NEST_GULP:
            n["face"], n["look"] = "uhoh", (1, -1)
    elif t < T_SQ0:
        n["x"] = NX2
        n["ex"], n["face"] = "wow", None
    elif t < T_SQ1:
        q = seg(t, T_SQ0, T_SQ0 + 0.5)
        n["x"] = NX2 - 92 * eout(q)
        n["rot"] = -260 * eout(q)
        n["face"], n["look"] = "uhoh", (1, -1)
        n["y"] = NY0 + 3 * math.sin(t * 60)
    elif t < T_LEAP0:
        n["x"] = NX2 - 92
        n["rot"] = -260 + 20 * math.sin(math.pi * seg(t, T_SQ1, T_SQ1 + 0.3))
        n["rot"] = -260 * (1 - eout(seg(t, T_SQ1, T_SQ1 + 0.35))) - 360 * eout(seg(t, T_SQ1, T_SQ1 + 0.35)) * 0
        n["face"], n["look"] = "uhoh", (1, -1)
        if t > 12.45:
            n["face"], n["look"] = "look", (1, -1)
        if t > T_SELF + 0.1:
            n["face"], n["look"] = "uhoh", (-1, 0)
        if t > T_REAL:
            n["ex"], n["face"] = "wow", None
    else:
        if t < T_LEAP1 + 0.05:
            q = seg(t, T_LEAP0, T_LEAP1 + 0.05)
            n["x"], n["y"] = arc(q, (NX2 - 92, NY0), (790, 1708), 150)
            n["rot"] = 60 * q
            n["ex"], n["face"] = "wow", None
        else:
            n["water"] = True
            k = t - T_LEAP1 - 0.05
            base = 1708 + 40 * math.exp(-k * 6) * math.cos(k * 14)
            sink = ein(seg(t, T_SINK0 + 0.05, T_SINK1 + 0.05)) * 260
            n["x"], n["y"] = 790, base + 4 * math.sin(t * 3 + 1) + sink
            n["face"], n["look"] = "peek", (1, -1)
            if T_BURP <= t < T_HAT + 0.3:
                n["look"] = (-1, -0.5)
    return n


# ---------------------------------------------------------------- drawing
def draw_grumpo(ctx, g, t):
    o = []
    gx, gy = g["x"], g["y"]
    if not g["water"]:
        o.append(shadow(gx, PY + 2, 110 * (1 - (GY0 - gy) / 500)))
    o.append(grumpo(ctx, gx, gy, GS, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    for kind in (g["kind"], g["kind2"]):
        if kind:
            o.append(g_extra(gx, gy, GS, g["rot"], g["sx"], g["sy"], kind, t, g["red"]))
    ink = mix_hex(INK, "#3a0505", g["red"])
    gfill = mix_hex(GFILL, "#ff6a52", g["red"])
    shR = (gx + 98 * GS * g["sx"], gy + 20 * GS * g["sy"])
    if g["rh"] is not None:
        hx, hy = g["rh"]
        o.append(arm(shR[0], shR[1], hx, hy, ink, 13, 8))
        if g.get("item") == "fry":
            o.append(fry(hx - 4, hy - 26, g["item_rot"], 1.0))
        if g.get("fist"):
            o.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="21" fill="{gfill}" stroke="{OL}" stroke-width="5"/>'
                     f'<path d="M{hx-12:.1f} {hy-6:.1f} h18 M{hx-12:.1f} {hy+4:.1f} h18" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>')
        else:
            o.append(hand(hx, hy, gfill, OL, 16))
    if g["hat"]:
        o.append(carton(gx + 6, gy - 110, 172, 1.05, 0, crumple=1.0))
    o.append(sweat_drop(gx + 110, gy - 90, (g["sweat"] * 1.6) % 1 if g["sweat"] > 0 else 0))
    return "".join(o)


def draw_nibbo(ctx, n, t):
    o = []
    nx, ny = n["x"], n["y"]
    if not n["water"]:
        o.append(shadow(nx, PY + 2, 95 * (1 - (NY0 - ny) / 400)))
    if n["rod"] is not None:
        bx, by, ang, sw = n["rod"]
        r_svg, _ = rod(bx, by, ang, swing=sw, item=t >= T_FLICK1)
        o.append(r_svg)
    o.append(nibbo(ctx, nx, ny, NR, n["ex"], rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(nx, ny, NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"]))
    for key in ("lh", "rh"):
        if n[key] is not None:
            hx, hy = n[key]
            sh = (nx + (70 if key == "rh" else -70) * n["sx"], ny + 10)
            o.append(arm(sh[0], sh[1], hx, hy, NS, 10, 6))
            if key == "lh" and n["item"] == "fry":
                o.append(fry(hx + 4, hy - 24, 30, 1.0))
            o.append(hand(hx, hy, NB, NS, 13))
    return "".join(o)


def rod_on_deck(t):
    """rod leaning on the railing (before grab) / lying on the deck (after drop)."""
    if t < T_GRAB_ROD + 0.12:
        s, _ = rod(ROD_BASE_REST[0], ROD_BASE_REST[1] - 6, -81, L=330, line=40, item=False, swing=0)
        return s
    if t >= T_ROD_DROP:
        q = eout(seg(t, T_ROD_DROP, T_ROD_DROP + 0.25))
        ang = lerp(-128, -172, q)
        bx = lerp(810, 880, q)
        by = lerp(1460, PY - 8, q)
        s, _ = rod(bx, by, ang, L=330, line=lerp(116, 20, q), item=False, swing=-20 * (1 - q))
        return s
    return ""


# ---------------------------------------------------------------- camera
CK = [(0.0, (722, 1415, 1.46)), (0.55, (660, 1425, 1.56)), (0.95, (660, 1425, 1.58)), (1.35, (760, 1405, 1.46)),
      (1.7, (735, 1415, 1.48)), (2.35, (750, 1420, 1.56)), (2.8, (760, 1410, 1.50)), (3.3, (790, 1400, 1.48)),
      (3.85, (790, 1400, 1.48)), (4.05, (650, 1430, 1.62)), (4.4, (660, 1425, 1.60)), (4.9, (800, 1400, 1.48)),
      (5.45, (860, 1390, 1.50)), (5.95, (840, 1425, 1.55)), (6.4, (730, 1420, 1.50)), (6.85, (660, 1410, 1.56)),
      (7.2, (690, 1410, 1.52)), (7.65, (780, 1395, 1.46)), (8.6, (790, 1400, 1.44)), (9.2, (820, 1390, 1.42)),
      (9.7, (870, 1355, 1.40)), (10.5, (900, 1295, 1.32)), (11.6, (890, 1300, 1.33)), (12.5, (860, 1300, 1.34)),
      (13.1, (850, 1300, 1.33)), (13.7, (880, 1280, 1.32)), (16.0, (885, 1280, 1.33)), (DUR, (885, 1280, 1.35))]
SHAKES = [(T_CHOMP, 4, 0.2), (T_STUCK, 9, 0.3), (T_HI5, 4, 0.2), (T_STOMP1, 5, 0.2), (T_BUTT, 8, 0.35),
          (T_RUMBLE0, 3, 0.4), (T_RISE0 + 0.3, 6, 0.4), (T_SQ0, 12, T_SQ1 - T_SQ0), (T_LEAP1, 6, 0.3), (T_BURP, 6, 0.3)]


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
    g = grumpo_state(t)
    n = nibbo_state(t)
    gs = gull_state(t)
    shake = 0.0
    if t >= T_BUTT:
        k = t - T_BUTT
        shake = 8 * math.sin(k * 40) * math.exp(-k * 6)
    rumble = seg(t, T_RUMBLE0, T_RUMBLE0 + 0.1) * (1 - seg(t, T_RISE1, T_RISE1 + 0.2))
    L = [scene_back(t), railing(), lamp(), barrel(200), rope_coil(1140)]
    L.append(rod_on_deck(t) if t < T_GRAB_ROD + 0.12 else "")
    L.append(piling(t, shake))
    L.append(nest_back(shake))
    # baby
    grow = eback(seg(t, T_RISE0, T_RISE1)) if t >= T_RISE0 else 0
    mouth = 0.0
    if T_SQ0 <= t < T_SQ1:
        mouth = eout(seg(t, T_SQ0, T_SQ0 + 0.12)) * (1 - seg(t, T_SQ1 - 0.12, T_SQ1)) * (0.92 + 0.08 * math.sin(t * 50))
    if T_TOSS0 - 0.1 <= t < T_SWALLOW:
        mouth = 0.8 * eout(seg(t, T_TOSS0 - 0.1, T_TOSS0 + 0.1)) * (1 - seg(t, T_TOSS1, T_SWALLOW))
    if T_BURP <= t < T_BURP + 0.45:
        mouth = 0.7 * math.sin(math.pi * seg(t, T_BURP, T_BURP + 0.45))
    blook = (-0.6, 0.5)
    if t > T_SQ1 + 0.2:
        blook = (-1, 0.8)
    if T_TOSS0 - 0.4 <= t < T_SWALLOW + 0.3:
        blook = (0.6, -0.5)
    if t > T_BURP + 0.3:
        blook = (-1, 1)
    lick = 0.0
    if T_LICK0 <= t < T_LICK1:
        lick = seg(t, T_LICK0, T_LICK1)
    if T_BUB2 + 0.2 <= t < T_BUB2 + 0.65:
        lick = seg(t, T_BUB2 + 0.2, T_BUB2 + 0.65)
    cheeks = 0.0
    if t >= T_SWALLOW:
        cheeks = math.sin(math.pi * seg(t, T_SWALLOW, T_BURP))
    lean = 0.0
    if T_SQ0 <= t < T_SQ1:
        lean = -6 * eout(seg(t, T_SQ0, T_SQ0 + 0.15))
    if T_BURP <= t < T_BURP + 0.45:
        lean = 8 * math.sin(math.pi * seg(t, T_BURP, T_BURP + 0.45))
    blink = (11.85 < t < 11.95) or (14.1 < t < 14.2)
    L.append(baby(ctx, t, grow, mouth, blook, lick, lean, cheeks, item=(T_TOSS1 - 0.02 <= t < T_SWALLOW), blink=blink))
    # carton on the nest rim (before the gull lifts it again)
    if T_PUT <= t < T_HOPOFF:
        L.append(carton(PX - 62 + shake, NEST_Y + 8, -8, 0.62, 5))
    # fry dropped into the nest
    if T_DROP <= t < T_NEST_GULP:
        q = seg(t, T_DROP, T_NEST_GULP)
        fx, fy = arc(q, (GULL_HOME[0] - 80, GULL_HOME[1] - 30), (PX + 10, NEST_Y + 4), 50)
        L.append(fry(fx, fy, 200 * q, 0.9))
    L.append(nest_front(t, shake, rumble))
    if T_RUMBLE0 < t < T_RISE0 + 0.2:
        for k in range(4):
            q = ((t - T_RUMBLE0) * 2.5 + k * 0.25) % 1
            L.append(f'<path d="M{PX-60+k*40:.0f} {NEST_Y-10-60*q:.0f} l{14-k*8} -10" stroke="#7a4c22" stroke-width="5" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    L.append(deck(t))
    L.append(rod_on_deck(t) if t >= T_ROD_DROP else "")
    # carton on the deck
    if t < T_ZIP:
        nfr = 7
        L.append(carton(CART[0], CART[1], 0, 1.0, nfr))
    # gull (behind characters while it's on the nest; in front while swooping)
    gull_svg = ""
    if gs["vis"]:
        gull_svg = gull(gs["x"], gs["y"], gs["d"], gs["rot"], gs["pose"], gs["flap"], gs["beak"], gs["look"], gs["brow"],
                        gs["item"], gs["sx"], gs["sy"], gs["wink"])
    front_gull = (T_G1_GO < t < T_G1_BACK) or (T_G2_GO < t < T_G2_BACK) or (T_DIVE0 < t < T_FREE + 0.05)
    if not front_gull:
        L.append(gull_svg)
    L.append(draw_nibbo(ctx, n, t))
    L.append(draw_grumpo(ctx, g, t))
    if front_gull:
        L.append(gull_svg)
    # stuck beak: plank splinters over the tip
    if T_STUCK <= t < T_FREE + 0.1:
        L.append(f'<path d="M846 {PY-14} H914 V{PY}" fill="none" stroke="none"/>'
                 f'<rect x="858" y="{PY-12}" width="44" height="12" fill="#c9915a"/><path d="M852 {PY} H908" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M854 {PY-10} l-16 -14 M906 {PY-10} l16 -16 M880 {PY-14} l0 -12" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    if T_FREE <= t < T_FREE + 0.6:
        L.append(f'<path d="M866 {PY-6} l14 -8 l14 8" fill="none" stroke="{OL}" stroke-width="5"/>')
    # flicked fry to the hook
    if T_FLICK0 + 0.06 <= t < T_FLICK1:
        q = seg(t, T_FLICK0 + 0.06, T_FLICK1)
        fx, fy = arc(q, (640, 1340), FRY_HOOK, 160)
        L.append(fry(fx, fy, 720 * q, 1.0))
    # water front (characters in the water are behind it)
    L.append(water_front(t))
    if T_LEAP1 - 0.05 <= t:
        L.append(splash(585, t, T_LEAP1, 1.1))
        L.append(splash(790, t, T_LEAP1 + 0.08, 0.8))
    if g["water"] and g["y"] < 1900:
        pass
    # floating carton hat after they sink
    if t >= T_SINK0 + 0.25:
        q = seg(t, T_SINK0 + 0.25, T_SINK0 + 0.6)
        L.append(carton(585, WATER - 62 + 4 * math.sin(t * 3), 172 + 6 * math.sin(t * 2), 0.8, 0, crumple=1.0))
    L.append(bubbles(585, WATER - 10, t, T_SINK0 + 0.1, 7))
    L.append(bubbles(790, WATER - 10, t, T_SINK0 + 0.2, 5))
    # tossed carton (mom -> baby)
    if T_TOSS0 <= t < T_TOSS1:
        q = seg(t, T_TOSS0, T_TOSS1)
        fx, fy = arc(q, (HOVER[0] - 40, HOVER[1] + 70), (BABY[0] - 220, BABY[1] + 20), 40)
        L.append(carton(fx, fy + 50, -300 * q, 0.62, 5))
    # burped carton -> Grumpo's head
    if T_BURP + 0.08 <= t < T_HAT:
        q = seg(t, T_BURP + 0.08, T_HAT)
        fx, fy = arc(q, (BABY[0] - 300, BABY[1] + 30), (591, 1688 - 110 * GS + 20), 220)
        L.append(carton(fx, fy, 172 * q + 300 * q, 0.8, 0, crumple=1.0))
    # ---- effects
    L.append(wind_blast(t, (1 - seg(t, T_SQ1 - 0.2, T_SQ1)) if T_SQ0 <= t < T_SQ1 else 0))
    if T_BURP <= t < T_BURP + 0.6:
        q = seg(t, T_BURP, T_BURP + 0.6)
        L.append(f'<circle cx="{BABY[0]-330-80*q:.0f}" cy="{BABY[1]+30+40*q:.0f}" r="{30+70*q:.0f}" fill="#eef2f5" stroke="#b8c0ca" stroke-width="4" opacity="{0.8*(1-q):.2f}"/>')
    # speed lines for swoops
    if T_G1_GO + 0.1 < t < T_G1_SNATCH + 0.1:
        L.append(speed_lines(gs["x"] + 90, gs["y"] - 60, 210, 0.8))
    if T_G2_GO + 0.1 < t < T_G2_SNATCH + 0.1:
        L.append(speed_lines(gs["x"] + 90, gs["y"] - 60, 230, 0.8))
    if T_DIVE0 + 0.1 < t < T_STUCK:
        L.append(speed_lines(gs["x"] + 40, gs["y"] - 120, 250, 0.9))
    if T_FREE + 0.08 < t < T_ZIP:
        L.append(speed_lines(gs["x"] + 120, gs["y"], 180, 0.9))
    if T_LEAP0 < t < T_LEAP1:
        L.append(speed_lines(g["x"] + 40, g["y"] - 150, 250, 0.7))
    # impacts
    L.append(impact(GHOME + 44, GY0 + 68, seg(t, T_CHOMP, T_CHOMP + 0.18), "#ffffff"))
    L.append(impact(604, 1430, seg(t, T_BUMP, T_BUMP + 0.22), "#fff6a8"))
    L.append(impact(STUCK[0] - 26, PY - 8, seg(t, T_STUCK, T_STUCK + 0.25), "#fff6a8"))
    L.append(impact(606, 1290, seg(t, T_HI5, T_HI5 + 0.25), "#fff6a8"))
    L.append(impact(PX - 38, 1440, seg(t, T_BUTT, T_BUTT + 0.25), "#ffffff"))
    L.append(impact(591, 1688 - 110 * GS, seg(t, T_HAT, T_HAT + 0.2), "#ffffff"))
    L.append(impact(FRY_HOOK[0], FRY_HOOK[1], seg(t, T_FLICK1, T_FLICK1 + 0.15), "#ffffff"))
    L.append(dust(GX2 - 40, PY, t, T_STOMP0 + 0.3))
    L.append(dust(GX2, PY, t, T_STOMP1))
    L.append(dust(GX2 - 24, PY, t, T_LEAP0))
    # symbols
    L.append(symbol(GHOME + 20, GY0 - 175, "?", seg(t, 0.95, 1.35), "#3a7ad6"))
    L.append(symbol(NHOME, NY0 - 160, "!", seg(t, T_IDEA, T_IDEA + 0.4), "#3a7ad6"))
    L.append(symbol(GHOME + 20, GY0 - 175, "!", seg(t, T_NOTICE, T_NOTICE + 0.4)))
    L.append(symbol(NHOME - 10, NY0 - 160, "!", seg(t, T_NOTICE + 0.05, T_NOTICE + 0.45), "#3a7ad6"))
    L.append(symbol(GX2 - 10, GY0 - 175, "?", seg(t, T_RUMBLE0, T_RUMBLE0 + 0.4), "#3a7ad6"))
    L.append(symbol(GX2 - 60, GY0 - 175, "!", seg(t, T_REAL, T_REAL + 0.35)))
    L.append(symbol(NX2 - 92, NY0 - 160, "!", seg(t, T_REAL + 0.03, T_REAL + 0.38), "#3a7ad6"))
    # dream bubble (grapes + lemon)
    b1 = seg(t, T_BUB1, T_BUB1 + 0.35) * (1 - seg(t, T_LEAP0, T_LEAP0 + 0.15))
    b2 = seg(t, T_BUB2, T_BUB2 + 0.35)
    L.append(bubble(640, 1010, max(b1, b2), t))
    L.append(star_twinkle(HOVER[0] - 60, HOVER[1] - 70, seg(t, T_WINK, T_WINK + 0.6)))

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    defs = (DEFS2 + "".join(ctx.defs)
            + '<linearGradient id="sea24" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fb0e8"/><stop offset="1" stop-color="#2a7fc4"/></linearGradient>'
            + '<linearGradient id="sea24f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a9ad8" stop-opacity="0.96"/><stop offset="1" stop-color="#1f5f9a"/></linearGradient>'
            + '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#1a0f20" stop-opacity="0"/><stop offset="1" stop-color="#1a0f20" stop-opacity="0.32"/></radialGradient>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{defs}</defs><g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Rule #1 at the pier:", "HIDE YOUR FRIES"))


# ---------------------------------------------------------------- sound
def build_sfx():
    tt = 0.0
    while tt < DUR:
        sfx(tt, "harbor", 0.7, 1.0)
        tt += 2.7
    sfx(0.05, "squawk", 0.35, 1.2)
    # B1
    sfx(0.1, "rustle", 0.3, 1.4)
    sfx(T_G1_GO, "wingflap", 0.6, 1.0)
    sfx(T_G1_GO + 0.12, "whoosh", 0.8, 1.2)
    sfx(T_G1_SNATCH, "pop", 0.6, 1.4)
    sfx(T_CHOMP, "clack", 1.0, 0.7)
    sfx(T_CHOMP + 0.01, "bonk", 0.4, 1.6)
    sfx(T_G1_SNATCH + 0.2, "wingflap", 0.5, 1.1)
    sfx(1.0, "gasp", 0.5, 0.9)
    sfx(T_G1_BACK, "flap", 0.4, 1.3)
    sfx(T_G1_GULP, "gulp", 0.7, 1.5)
    sfx(T_G1_SQ, "squawk", 0.8, 1.0)
    sfx(1.45, "grumble", 0.5, 0.95)
    # B2
    sfx(T_NLAUGH0, "laugh", 0.6, 1.6)
    sfx(T_NLAUGH1, "rustle", 0.3, 1.6)
    sfx(T_G2_GO, "wingflap", 0.6, 1.05)
    sfx(T_G2_GO + 0.1, "whoosh", 0.8, 1.3)
    sfx(T_G2_SNATCH, "pop", 0.6, 1.5)
    sfx(T_G2_SNATCH + 0.02, "zip", 0.5, 1.4)
    sfx(T_G2_SNATCH + 0.05, "spin_up", 0.4, 1.6)
    sfx(T_G2_SNATCH + 0.15, "laugh", 0.6, 0.85)
    sfx(T_G2_BACK, "flap", 0.4, 1.3)
    sfx(T_G2_GULP, "gulp", 0.7, 1.5)
    sfx(T_CACKLE0, "gull_laugh", 0.9, 1.0)
    sfx(T_CACKLE0 + 0.12, "wingflap", 0.4, 1.3)
    sfx(T_GLARE, "grumble", 0.6, 0.85)
    # team up
    sfx(T_NOD, "pop", 0.3, 0.9)
    sfx(T_BUMP, "tap", 0.9, 0.8)
    sfx(T_BUMP, "clank", 0.3, 1.6)
    sfx(T_BUMP + 0.05, "cool", 0.5, 1.0)
    # decoy
    sfx(T_IDEA, "ding", 0.5, 1.3)
    sfx(T_GRAB_ROD, "rustle", 0.4, 1.2)
    sfx(T_ROD_UP - 0.15, "whoosh", 0.4, 1.5)
    sfx(T_FLICK0 + 0.05, "flap", 0.5, 1.6)
    sfx(T_FLICK1, "tink", 0.8, 1.0)
    sfx(T_EYE + 0.05, "suspense", 0.5, 1.1)
    sfx(T_HOP, "wingflap", 0.6, 1.0)
    sfx(T_DIVE0 + 0.02, "squawk", 0.7, 1.15)
    sfx(T_DIVE0 + 0.05, "zoom", 0.7, 1.2)
    sfx(T_YANK0, "whoosh", 0.7, 1.4)
    sfx(T_STUCK, "thunk", 1.0, 1.1)
    sfx(T_STUCK + 0.02, "wobble", 0.8, 1.2)
    sfx(T_STUCK + 0.05, "boing", 0.6, 1.4)
    sfx(T_STUCK + 0.2, "laugh", 0.7, 0.85)
    sfx(T_STUCK + 0.25, "laugh", 0.6, 1.6)
    sfx(T_ROD_DROP + 0.2, "clatter", 0.5, 1.2)
    sfx(T_HI5, "slap", 1.0, 1.0)
    sfx(T_HI5 + 0.02, "cheer", 0.3, 1.2)
    sfx(T_FREE, "cork_pop", 0.8, 1.0)
    sfx(T_FREE + 0.1, "zip", 0.7, 1.0)
    sfx(T_ZIP - 0.02, "whoosh", 0.7, 1.1)
    sfx(T_ZIP, "rustle", 0.5, 1.0)
    sfx(T_ZIP + 0.1, "wingflap", 0.6, 0.95)
    sfx(T_NOTICE, "gasp", 0.7, 0.9)
    sfx(T_NOTICE + 0.05, "gasp", 0.5, 1.4)
    sfx(T_NEST2, "flap", 0.4, 1.2)
    sfx(T_PUT, "thud", 0.4, 1.4)
    sfx(T_G_EAT + 0.2, "gulp", 0.6, 1.4)
    sfx(T_G_EAT + 0.4, "squawk", 0.5, 1.2)
    # stomp + butt
    sfx(T_STOMP0 + 0.3, "thud", 0.8, 0.8)
    sfx(T_STOMP1, "thud", 0.9, 0.75)
    for k in range(3):
        sfx(T_STOMP0 + 0.05 + k * 0.22, "hop", 0.4, 1.3)
    sfx(T_STOMP0 + 0.1, "grumble", 0.6, 0.85)
    sfx(T_BUTT, "bonk", 1.0, 1.0)
    sfx(T_BUTT + 0.02, "creak", 0.6, 1.0)
    sfx(T_BUTT + 0.15, "squawk", 0.6, 1.0)
    for k in range(4):
        sfx(T_FIST0 + k * 0.14, "whoosh", 0.25, 1.8)
    sfx(T_FIST0 + 0.05, "grumble", 0.7, 0.8)
    sfx(T_DROP, "flap", 0.4, 1.5)
    sfx(T_NEST_GULP, "gulp", 0.9, 0.55)
    sfx(T_RUMBLE0, "rumble", 0.8, 1.0)
    sfx(T_RUMBLE0 + 0.1, "rustle", 0.5, 0.9)
    sfx(T_HOPOFF, "wingflap", 0.6, 1.0)
    sfx(T_RISE0, "rise", 0.8, 0.6)
    sfx(T_RISE0 + 0.15, "boing", 0.7, 0.45)
    sfx(T_RISE0 + 0.2, "gasp", 0.6, 0.85)
    sfx(T_RISE0 + 0.25, "gasp", 0.5, 1.45)
    sfx(T_RISE1 - 0.05, "poof", 0.6, 0.8)
    # big squawk
    sfx(T_SQ0, "big_squawk", 1.0, 1.0)
    sfx(T_SQ0 + 0.02, "wind", 0.9, 0.9)
    sfx(T_SQ0 + 0.1, "wind", 0.6, 1.2)
    sfx(T_SQ0 + 0.15, "squeak_slide", 0.5, 1.3)
    # dream + lick
    sfx(T_BUB1, "pop", 0.7, 1.2)
    sfx(T_BUB1 + 0.05, "shine", 0.4, 1.1)
    sfx(T_LICK0, "slurp", 0.8, 0.8)
    sfx(T_SELF, "tick", 0.3, 1.0)
    sfx(T_REAL, "gasp", 0.8, 0.85)
    sfx(T_REAL + 0.03, "gasp", 0.6, 1.5)
    sfx(T_REAL + 0.15, "gulp", 0.7, 0.9)
    # leap
    sfx(T_LEAP0, "zoom", 0.8, 1.0)
    sfx(T_LEAP0 + 0.05, "whoosh", 0.6, 1.1)
    sfx(T_LEAP1, "splash", 1.0, 0.95)
    sfx(T_LEAP1 + 0.08, "splash_small", 0.8, 1.3)
    sfx(T_LEAP1 + 0.5, "bubbles", 0.4, 1.0)
    # feed
    sfx(T_TOSS0 - 0.1, "squawk", 0.5, 1.2)
    sfx(T_TOSS0, "whoosh", 0.5, 1.4)
    sfx(T_TOSS1, "pop", 0.5, 0.9)
    sfx(T_SWALLOW, "gulp", 1.0, 0.45)
    sfx(T_SWALLOW + 0.2, "gulp", 0.6, 0.6)
    sfx(T_BURP, "burp", 1.0, 1.0)
    sfx(T_BURP + 0.1, "whoosh", 0.5, 1.2)
    sfx(T_HAT, "plop", 0.9, 1.0)
    sfx(T_HAT + 0.02, "squish", 0.4, 1.2)
    sfx(T_BUB2, "pop", 0.7, 1.25)
    sfx(T_BUB2 + 0.2, "slurp", 0.7, 0.85)
    sfx(T_SINK0, "bubbles", 0.9, 0.9)
    sfx(T_SINK0 + 0.2, "bubbles", 0.6, 1.2)
    sfx(T_WINK, "ding", 0.8, 1.2)
    sfx(T_WINK + 0.05, "shine", 0.5, 1.3)
    sfx(T_WINK + 0.2, "squawk", 0.4, 1.3)
