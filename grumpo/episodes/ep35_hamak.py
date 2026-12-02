"""Grumpo & Nibbo — Episode 35: 1 Hammock, 2 Nappers (tiny desert island, 60 fps).

Tiny desert island in the middle of the ocean (cross-section: sea surface + underwater with sand slope, rocks,
starfish, seaweed, fish). Two palm trees, ONE striped hammock between them. '1 thing, 2 people'.
Structure M (turn-taking loop: whoever naps in the hammock gets kicked out by the other in a new way),
ending: both lose (the hammock is ripped apart, both end up in the sea).
  0. Both see the hammock ("!"), leap at the same time, bonk heads mid-air, drop in together -> the hammock
     springs back like a catapult: Grumpo face-plants in the sand, Nibbo splashes into the sea.
  1. Grumpo hops in first, hands behind his head. Nibbo swims back and jumps up -> Grumpo stops his face with
     one palm without looking, then grabs the big red sand bucket and slams it over Nibbo (clonk). Grumpo naps.
  2. The bucket rises: Nibbo peeks, tosses it into the sea. Idea bulb. He grabs the hammock and pulls it down,
     down, down (strain) ... lets go -> sleeping Grumpo is launched sky-high (still snoring), wakes at the top,
     splashes into the sea far away. Nibbo hops in and naps.
  3. Grumpo surfaces with seaweed on his head and a fish in his mouth, spits it, sneaks dripping under the
     hammock to the left palm and unties the knot. The hammock swings down like a sack with Nibbo inside;
     Grumpo laughs, pointing... the sack swings back and scoops HIM in too.
  4. Both crammed in the sack, fighting (bulges, dents). The fabric rips: they drop in a stack. The last
     thread snaps, the rag flutters down. Both grab an end -> tug-of-war -> RIP in half -> each flies backwards
     into the sea. Two heads bob up, each with half a rag on top, glare, and sink (blub).
No counter. Hook: "1 hammock, 2 nappers:" / "WHO GETS IT?".
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud, sun
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 23.6
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"
SEA = 1450.0


def ground_y(x):
    return 1395.0 + 0.0003 * (x - 540.0) ** 2


# ---------------------------------------------------------------- times
T_SEE, T_EX = 0.12, 0.28
T_JUMP0, T_CLASH, T_LAND, T_FLING = 0.5, 0.92, 1.18, 1.38
T_GL, T_NL = 2.0, 2.1
T_GUP, T_GRUN0, T_GHOP, T_GIN = 2.3, 2.55, 2.85, 3.1
T_RELAX = 3.35
T_NSWIM0, T_NSWIM1, T_NOUT1, T_SHAKE1 = 2.45, 2.95, 3.25, 3.55
T_NHOP1, T_NJUMP, T_PALM, T_PUSH, T_NSIT = 3.85, 3.95, 4.1, 4.42, 4.62
T_GRAB, T_LIFT, T_SLAM = 4.72, 4.95, 5.12
T_GSLEEP = 5.45
T_BRISE0, T_BRISE1, T_TOSS, T_BSPLASH = 6.0, 6.35, 6.55, 7.05
T_IDEA = 6.8
T_NHOP2 = 7.0
T_PULL0, T_PULL1, T_REL = 7.2, 8.3, 8.42
T_APEX, T_GWAKE, T_GSPL = 9.15, 9.15, 9.75
T_NIN0, T_NIN, T_NREL, T_NSLEEP = 9.25, 9.55, 9.8, 10.5
T_GSURF, T_SPIT, T_FPLOP = 10.45, 10.9, 11.25
T_GOUT0, T_GOUT1, T_SNK1 = 11.55, 12.25, 13.35
T_REACH, T_UNTIE = 13.55, 14.05
T_NWAKE = 14.35
T_LAUGH0 = 14.4
T_HIT = 15.32
T_FIGHT0, T_RIP0, T_RIP = 15.7, 17.45, 17.8
T_GDROP, T_NDROP = 18.0, 18.15
T_SNAP, T_RAGL = 18.4, 19.15
T_LOOK2, T_EX2 = 19.2, 19.35
T_NOFF0, T_NOFF1 = 19.5, 19.8
T_TUG0, T_RIP2 = 19.95, 20.9
T_SPL2 = 21.45
T_POP = 22.0
T_SINK0, T_SINK1 = 22.9, 23.45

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
    return p * p * p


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


def kf(t, K):
    if t <= K[0][0]:
        return K[0][1]
    for (t0, v0), (t1, v1) in zip(K, K[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(a, b, p) for a, b in zip(v0, v1))
    return K[-1][1]


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def arm_c(x0, y0, cx, cy, x1, y1, col, w=12):
    return (f'<path d="M{x0:.1f} {y0:.1f} Q {cx:.1f} {cy:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="{w+6}" stroke-linecap="round"/>'
            f'<path d="M{x0:.1f} {y0:.1f} Q {cx:.1f} {cy:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')


def hand(x, y, fill, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{OL}" stroke-width="5"/>'


def qbez(p0, p1, p2, u):
    a = (1 - u) ** 2
    b = 2 * u * (1 - u)
    c = u * u
    return a * p0[0] + b * p1[0] + c * p2[0], a * p0[1] + b * p1[1] + c * p2[1]


# ---------------------------------------------------------------- defs
EXTRA_DEFS = (
    '<pattern id="hamstripe" width="96" height="40" patternUnits="userSpaceOnUse">'
    '<rect width="96" height="40" fill="#ff5a4e"/><rect x="24" width="24" height="40" fill="#fff4dc"/>'
    '<rect x="48" width="24" height="40" fill="#2fb6b0"/><rect x="72" width="24" height="40" fill="#fff4dc"/>'
    '<rect x="0" y="0" width="96" height="4" fill="#ffffff" opacity="0.15"/></pattern>'
    '<pattern id="hamstripe2" width="96" height="40" patternUnits="userSpaceOnUse">'
    '<rect width="96" height="40" fill="#c43a32"/><rect x="24" width="24" height="40" fill="#d8c8a8"/>'
    '<rect x="48" width="24" height="40" fill="#1f8a86"/><rect x="72" width="24" height="40" fill="#d8c8a8"/></pattern>'
    '<linearGradient id="seafar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fd8f0"/><stop offset="1" stop-color="#2fa8d8"/></linearGradient>'
    '<linearGradient id="deep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a9fd6" stop-opacity="0.55"/><stop offset="0.5" stop-color="#1a6fb0" stop-opacity="0.72"/><stop offset="1" stop-color="#103f7a" stop-opacity="0.88"/></linearGradient>'
    '<linearGradient id="sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe6a6"/><stop offset="1" stop-color="#f0c878"/></linearGradient>'
    '<linearGradient id="wetsand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8c27a"/><stop offset="1" stop-color="#b98c4e"/></linearGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.65" stop-color="#0a1830" stop-opacity="0"/><stop offset="1" stop-color="#0a1830" stop-opacity="0.28"/></radialGradient>'
)


# ---------------------------------------------------------------- palms (static geometry)
PALM_L = ((215.0, ground_y(215) + 6), (305.0, 1150.0), (205.0, 820.0))
PALM_R = ((865.0, ground_y(865) + 6), (775.0, 1150.0), (875.0, 820.0))


def trunk_at_y(P, y):
    best, bu = 1e9, 0
    for i in range(200):
        u = i / 199
        _, yy = qbez(*P, u)
        if abs(yy - y) < best:
            best, bu = abs(yy - y), u
    return qbez(*P, bu)


A = trunk_at_y(PALM_L, 1020)
B = trunk_at_y(PALM_R, 1020)
A = (A[0] + 20, A[1])
B = (B[0] - 20, B[1])
E1 = (A[0] + 52, A[1] + 30)
E2 = (B[0] - 52, B[1] + 30)
EMID = (E1[0] + E2[0]) / 2


def palm(P, t, side, sway=0.0):
    (x0, y0), (cx, cy), (x1, y1) = P
    o = []
    # trunk band: thick path with ring marks
    n = 16
    pts = [qbez(P[0], P[1], P[2], i / n) for i in range(n + 1)]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="64" stroke-linecap="round"/>')
    o.append(f'<path d="{d}" fill="none" stroke="#b07a45" stroke-width="52" stroke-linecap="round"/>')
    o.append(f'<path d="{d}" fill="none" stroke="#c99560" stroke-width="22" stroke-linecap="round" transform="translate({-8*side} 0)"/>')
    for i in range(1, n):
        x, y = pts[i]
        xa, ya = pts[i - 1]
        ang = math.degrees(math.atan2(y - ya, x - xa))
        o.append(f'<path d="M-24 0 Q 0 9 24 0" transform="translate({x:.1f} {y:.1f}) rotate({ang+90:.1f})" fill="none" stroke="#7a4f24" stroke-width="5" stroke-linecap="round"/>')
    # coconuts
    for k, (dx, dy) in enumerate([(-20, 26), (14, 30), (-2, 44)]):
        o.append(f'<circle cx="{x1+dx:.1f}" cy="{y1+dy:.1f}" r="22" fill="#7a4a24" stroke="{OL}" stroke-width="5"/>'
                 f'<circle cx="{x1+dx-7:.1f}" cy="{y1+dy-7:.1f}" r="6" fill="#a8703e"/>')
    # leaves
    angs = [-160, -125, -90, -55, -20, 15, -195]
    for k, a in enumerate(angs):
        a2 = a + 5 * math.sin(t * 1.6 + k) + sway
        L = 250 if k not in (2,) else 200
        rad = math.radians(a2)
        tx, ty = x1 + L * math.cos(rad), y1 + L * math.sin(rad) + 70
        mx, my = x1 + L * 0.5 * math.cos(rad), y1 + L * 0.5 * math.sin(rad) - 50
        nx, ny = -math.sin(rad), math.cos(rad)
        w = 46
        up = f"M{x1:.1f} {y1:.1f} Q {mx + nx*w:.1f} {my + ny*w - 30:.1f} {tx:.1f} {ty:.1f}"
        dn = f"Q {mx - nx*w*0.6:.1f} {my - ny*w*0.6 + 20:.1f} {x1:.1f} {y1:.1f}"
        o.append(f'<path d="{up} {dn}Z" fill="#3f9e48" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
        o.append(f'<path d="M{x1:.1f} {y1:.1f} Q {mx:.1f} {my-8:.1f} {tx:.1f} {ty:.1f}" fill="none" stroke="#7fd06a" stroke-width="6" stroke-linecap="round"/>')
        for j in range(1, 5):
            u = j / 5
            px, py = qbez((x1, y1), (mx, my - 8), (tx, ty), u)
            o.append(f'<path d="M{px:.1f} {py:.1f} l{nx*26*(1-u*0.5):.1f} {ny*26*(1-u*0.5)+8:.1f}" stroke="#2f7a36" stroke-width="4" stroke-linecap="round"/>')
    return "".join(o)


def knot(p, side, open_=0.0):
    x, y = p
    o = [f'<g transform="translate({x:.1f} {y:.1f})">',
         f'<ellipse cx="{-side*10}" cy="0" rx="34" ry="16" fill="none" stroke="{OL}" stroke-width="14"/>',
         f'<ellipse cx="{-side*10}" cy="0" rx="34" ry="16" fill="none" stroke="#e8d3a0" stroke-width="7"/>']
    if open_ < 1:
        o.append(f'<circle cx="0" cy="2" r="{13*(1-open_)+3:.1f}" fill="#e8d3a0" stroke="{OL}" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


def rope(p0, p1, slack=8.0):
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + slack
    d = f"M{p0[0]:.1f} {p0[1]:.1f} Q {mx:.1f} {my:.1f} {p1[0]:.1f} {p1[1]:.1f}"
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="11" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#e8d3a0" stroke-width="5" stroke-linecap="round"/>')


# ---------------------------------------------------------------- hammock (two anchors)
def ham_sag(t):
    """depth of the hammock's lowest point below E-line."""
    if t < T_LAND:
        return 70 + 3 * math.sin(t * 2.0)
    if t < T_LAND + 0.12:
        return lerp(70, 250, eout(seg(t, T_LAND, T_LAND + 0.12)))
    if t < T_FLING:
        return lerp(250, -60, ein(seg(t, T_LAND + 0.12, T_FLING)))
    if t < T_GIN:
        k = t - T_FLING
        return 70 - 130 * math.exp(-3.2 * k) * math.cos(11 * k)
    if t < T_PULL0:
        k = t - T_GIN
        v = 175 - 105 * math.exp(-4 * k) * math.cos(14 * k)
        if T_PALM <= t < T_PUSH + 0.2:
            v += 10 * math.sin((t - T_PALM) * 30) * (1 - seg(t, T_PALM, T_PUSH + 0.2))
        if T_GRAB <= t < T_SLAM + 0.3:
            v += 8 * math.sin(math.pi * seg(t, T_GRAB, T_SLAM + 0.3))
        return v
    if t < T_REL:
        p = eio(seg(t, T_PULL0, T_PULL1))
        return lerp(175, 300, p) + 4 * math.sin(t * 50) * p
    if t < T_REL + 0.1:
        return lerp(300, -120, ein(seg(t, T_REL, T_REL + 0.1)))
    if t < T_NIN:
        k = t - T_REL - 0.1
        return 70 - 190 * math.exp(-3.0 * k) * math.cos(11 * k)
    k = t - T_NIN
    return 155 - 85 * math.exp(-4 * k) * math.cos(14 * k)


def ham_ctrl_dx(t):
    if T_PULL0 <= t < T_REL + 0.1:
        return 70 * eio(seg(t, T_PULL0, T_PULL1)) * (1 - seg(t, T_REL, T_REL + 0.1))
    return 0.0


def ham_bottom(t, x):
    sag = ham_sag(t)
    c = (EMID + ham_ctrl_dx(t), E1[1] + 2 * sag)
    # solve u for x on bezier (monotone in x)
    lo, hi = 0.0, 1.0
    for _ in range(26):
        m = (lo + hi) / 2
        if qbez(E1, c, E2, m)[0] < x:
            lo = m
        else:
            hi = m
    return qbez(E1, c, E2, (lo + hi) / 2)[1]


def ham_curves(t):
    sag = ham_sag(t)
    dx = ham_ctrl_dx(t)
    bot = (EMID + dx, E1[1] + 2 * sag)
    rim = (EMID + dx * 0.8, E1[1] + 2 * max(sag * 0.36, sag - 105))
    back = (EMID + dx * 0.7, E1[1] + 2 * sag * 0.22)
    return bot, rim, back


def ham_back(t):
    bot, rim, back = ham_curves(t)
    o = [rope(A, E1, 6), rope(B, E2, 6)]
    # spreader ropes fan
    for k in (-1, 1):
        o.append(rope(A, (E1[0] + 6, E1[1] + 16 * k + 4), 4))
        o.append(rope(B, (E2[0] - 6, E2[1] + 16 * k + 4), 4))
    d = (f"M{E1[0]:.1f} {E1[1]:.1f} Q {back[0]:.1f} {back[1]:.1f} {E2[0]:.1f} {E2[1]:.1f} "
         f"Q {bot[0]:.1f} {bot[1]:.1f} {E1[0]:.1f} {E1[1]:.1f}Z")
    o.append(f'<path d="{d}" fill="url(#hamstripe2)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    return "".join(o)


def ham_front(t):
    bot, rim, back = ham_curves(t)
    d = (f"M{E1[0]:.1f} {E1[1]:.1f} Q {rim[0]:.1f} {rim[1]:.1f} {E2[0]:.1f} {E2[1]:.1f} "
         f"Q {bot[0]:.1f} {bot[1]:.1f} {E1[0]:.1f} {E1[1]:.1f}Z")
    o = [f'<path d="{d}" fill="url(#hamstripe)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>',
         f'<path d="M{E1[0]+10:.1f} {E1[1]+4:.1f} Q {rim[0]:.1f} {rim[1]+10:.1f} {E2[0]-10:.1f} {E2[1]+4:.1f}" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.35"/>']
    # fringe tassels along the bottom
    for i in range(1, 12):
        u = i / 12
        x, y = qbez(E1, bot, E2, u)
        o.append(f'<path d="M{x:.1f} {y:.1f} l-4 22 M{x:.1f} {y:.1f} l5 20" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
                 f'<path d="M{x:.1f} {y:.1f} l-4 22 M{x:.1f} {y:.1f} l5 20" stroke="#ffd86a" stroke-width="3.5" stroke-linecap="round"/>')
    o.append(knot(A, -1, 0.0))
    o.append(knot(B, 1, 0.0))
    return "".join(o)


# ---------------------------------------------------------------- sack (after untie)
def sack_theta(t):
    K = [(T_UNTIE, -68.0), (14.8, 50.0), (T_HIT, -42.0), (15.62, -54.0), (16.25, 34.0), (16.85, -24.0),
         (17.4, 14.0), (T_RIP + 0.05, -6.0), (18.4, 3.0), (19.0, -1.0)]
    if t <= K[0][0]:
        return K[0][1]
    for (t0, v0), (t1, v1) in zip(K, K[1:]):
        if t <= t1:
            p = seg(t, t0, t1)
            # pendulum-like ease (fast at bottom)
            return lerp(v0, v1, 0.5 - 0.5 * math.cos(math.pi * p))
    return K[-1][1]


def sack_len(t):
    if t < T_UNTIE + 0.35:
        return lerp(292, 250, eio(seg(t, T_UNTIE, T_UNTIE + 0.35)))
    if t < T_HIT:
        return 250
    return lerp(250, 232, eio(seg(t, T_HIT, T_HIT + 0.3)))


def sack_center(t):
    th = math.radians(sack_theta(t))
    L = sack_len(t)
    return B[0] + L * math.sin(th), B[1] + L * math.cos(th)


def sack_svg(ctx, t, inner_svg, R, rip=0.0, bumps=None, ragmode=False):
    """bag hanging from pivot B, rotated by theta. inner_svg is drawn in LOCAL coords (bag centre = 0,0)."""
    th = sack_theta(t)
    L = sack_len(t)
    o = [f'<g transform="translate({B[0]:.1f} {B[1]:.1f}) rotate({-th:.2f}) translate(0 {L:.1f})">']
    mouth_y = -R * 0.55
    mw = R * 0.95
    # ropes from pivot to mouth corners
    for sx_ in (-1, 1):
        o.append(rope((0, -L), (sx_ * mw, mouth_y), 4))
    # loose free end rope dangling from left corner
    sw = 10 * math.sin(t * 7)
    o.append(rope((-mw, mouth_y), (-mw - 40 + sw, mouth_y + 120), 30))
    o.append(f'<path d="M{-mw-40+sw:.1f} {mouth_y+120:.1f} l-10 18 M{-mw-40+sw:.1f} {mouth_y+120:.1f} l2 20 M{-mw-40+sw:.1f} {mouth_y+120:.1f} l12 16" stroke="#e8d3a0" stroke-width="5" stroke-linecap="round"/>')
    if ragmode:
        # torn, empty rag hanging from the rope
        zz = " ".join(f"L{-mw + i*mw*2/10:.1f} {R*0.35 + (18 if i % 2 else -10) + 6*math.sin(t*9+i):.1f}" for i in range(11))
        d = f"M{-mw:.1f} {mouth_y:.1f} Q 0 {mouth_y+30:.1f} {mw:.1f} {mouth_y:.1f} L{mw:.1f} {R*0.35:.1f} {zz} Z"
        o.append(f'<path d="{d}" fill="url(#hamstripe)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
        o.append('</g>')
        return "".join(o)
    # back of the bag
    o.append(f'<path d="M{-mw:.1f} {mouth_y:.1f} Q 0 {mouth_y-26:.1f} {mw:.1f} {mouth_y:.1f} Q {R*1.1:.1f} {R*0.9:.1f} 0 {R:.1f} Q {-R*1.1:.1f} {R*0.9:.1f} {-mw:.1f} {mouth_y:.1f}Z" fill="url(#hamstripe2)" stroke="{OL}" stroke-width="6"/>')
    o.append(inner_svg)
    # front of the bag (covers the lower part of the contents); bumps = list of (angle_deg, strength)
    pts = []
    n = 28
    for i in range(n + 1):
        u = i / n
        # front contour from left mouth, down around bottom, up to right mouth
        a = math.radians(200 - 220 * u)   # 200deg (left-up) -> -20deg (right-up)
        rx, ry = R * 1.04, R * 1.0
        x = rx * math.cos(a)
        y = -ry * math.sin(a) * 0.98 + R * 0.06
        if bumps:
            for (ba, bs) in bumps:
                da = (math.degrees(a) - ba + 540) % 360 - 180
                k = math.exp(-(da / 16) ** 2) * bs
                x += math.cos(a) * k
                y -= math.sin(a) * k
        pts.append((x, max(y, mouth_y + 34) if 0.12 < u < 0.88 else y))
    rimL = (-mw, mouth_y + 34)
    rimR = (mw, mouth_y + 34)
    d = f"M{rimL[0]:.1f} {rimL[1]:.1f} " + " ".join(f"L{x:.1f} {y:.1f}" for x, y in pts[3:-3]) + f" L{rimR[0]:.1f} {rimR[1]:.1f} Q 0 {mouth_y+64:.1f} {rimL[0]:.1f} {rimL[1]:.1f}Z"
    o.append(f'<path d="{d}" fill="url(#hamstripe)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M{rimL[0]+10:.1f} {rimL[1]+6:.1f} Q 0 {mouth_y+58:.1f} {rimR[0]-10:.1f} {rimR[1]+6:.1f}" fill="none" stroke="#fff" stroke-width="6" opacity="0.35"/>')
    if rip > 0:
        # zig-zag tear opening at the bottom
        w = R * 0.9 * rip
        zz = " ".join(f"L{-w + i*2*w/8:.1f} {R*0.9 + (16 if i % 2 else -4)*rip:.1f}" for i in range(9))
        o.append(f'<path d="M{-w:.1f} {R*0.9:.1f} {zz}" fill="none" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>')
        o.append(f'<path d="M{-w:.1f} {R*0.9:.1f} {zz}" fill="none" stroke="#fff4dc" stroke-width="4" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def sack_local(t, x, y):
    """world -> sack-local helper isn't needed; inverse: local -> world"""
    th = math.radians(-sack_theta(t))
    L = sack_len(t)
    c, s = math.cos(th), math.sin(th)
    lx, ly = x, y + L
    return B[0] + lx * c - ly * s, B[1] + lx * s + ly * c


# ---------------------------------------------------------------- props
def bucket(x, y, rot=0.0, s=1.0, upside=False):
    """y = resting base line (bottom of the bucket as drawn)."""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    if not upside:
        o.append(f'<path d="M-112 -246 Q 0 -360 112 -246" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-112 -246 Q 0 -360 112 -246" fill="none" stroke="#ffd23a" stroke-width="8" stroke-linecap="round"/>')
        o.append(f'<path d="M-100 0 L-132 -246 H132 L100 0Z" fill="#ff4d4d" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-100 0 L-132 -246 H-90 L-66 0Z" fill="#d62d2d"/>'
                 f'<rect x="-142" y="-262" width="284" height="34" rx="12" fill="#ff6a5e" stroke="{OL}" stroke-width="8"/>'
                 f'<path d="M-60 -150 h120" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity="0.4"/>'
                 '<g transform="translate(16 -120)"><path d="M0 -40 L11 -12 L42 -12 L17 6 L26 36 L0 18 L-26 36 L-17 6 L-42 -12 L-11 -12Z" fill="#ffe14a" stroke="#221c2e" stroke-width="5" stroke-linejoin="round"/></g>')
    else:
        o.append(f'<path d="M-132 0 L-100 -246 H100 L132 0Z" fill="#ff4d4d" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-132 0 L-100 -246 H-60 L-86 0Z" fill="#d62d2d"/>'
                 f'<rect x="-142" y="-22" width="284" height="34" rx="12" fill="#ff6a5e" stroke="{OL}" stroke-width="8"/>'
                 f'<path d="M-50 -150 h100" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity="0.4"/>'
                 '<g transform="translate(-10 -110) rotate(180)"><path d="M0 -40 L11 -12 L42 -12 L17 6 L26 36 L0 18 L-26 36 L-17 6 L-42 -12 L-11 -12Z" fill="#ffe14a" stroke="#221c2e" stroke-width="5" stroke-linejoin="round"/></g>'
                 f'<path d="M-112 -6 Q -150 60 -90 80" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-112 -6 Q -150 60 -90 80" fill="none" stroke="#ffd23a" stroke-width="8" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def fish(x, y, rot=0.0, s=1.0, flap=0.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M44 0 L78 {-24+flap*10:.1f} L72 0 L78 {24+flap*10:.1f}Z" fill="#ff9a2a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-46 0 Q 0 -40 50 0 Q 0 40 -46 0Z" fill="#ffb03a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-4 -24 q8 24 0 48" stroke="#e8802a" stroke-width="4" fill="none"/>'
            f'<circle cx="-24" cy="-6" r="8" fill="#fff" stroke="{OL}" stroke-width="3"/><circle cx="-25" cy="-6" r="3.5" fill="{OL}"/>'
            f'<path d="M-46 4 q6 4 10 0" stroke="{OL}" stroke-width="3" fill="none"/></g>')


def seaweed_hat(x, y, s, rot, t):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">']
    for k, (dx, L, ph) in enumerate([(-96, 150, 0.0), (-58, 70, 1.3), (56, 60, 2.1), (98, 140, 0.7)]):
        sw = 10 * math.sin(t * 5 + ph)
        d = f"M{dx} -118 Q {dx - 40 + sw} {-118 + L*0.4} {dx - 10 + sw} {-118 + L*0.7} Q {dx + 20 + sw} {-118 + L*0.9} {dx - 6 + sw*1.5} {-118 + L}"
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="24" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="#3fa45a" stroke-width="14" stroke-linecap="round"/>')
    o.append(f'<path d="M-96 -96 Q 0 -150 96 -96 Q 60 -118 0 -122 Q -60 -118 -96 -96Z" fill="#3fa45a" stroke="{OL}" stroke-width="7"/>')
    o.append('</g>')
    return "".join(o)


def drops(x, y, t, n=5, spread=110, rate=1.3):
    o = []
    for k in range(n):
        p = (t * rate + k / n) % 1
        dx = (k - n / 2) * spread / n
        o.append(f'<path d="M{x+dx:.1f} {y + p*140:.1f} q8 14 0 20 q-8 -6 0 -20z" fill="#bff0ff" stroke="#2a86cf" stroke-width="3" opacity="{1-p:.2f}"/>')
    return "".join(o)


def splash_col(x, p, h=700, w=220):
    if p <= 0 or p >= 1:
        return ""
    hh = h * math.sin(min(1, p / 0.4) * math.pi / 2) * (1 - seg(p, 0.5, 1.0))
    wd = w * (1 + 1.2 * p)
    op = 1 - 0.6 * seg(p, 0.5, 1)
    o = [f'<path d="M{x-wd:.0f} {SEA} Q {x-wd*0.4:.0f} {SEA-hh*0.9:.0f} {x-40:.0f} {SEA-hh:.0f} Q {x:.0f} {SEA-hh-50:.0f} {x+40:.0f} {SEA-hh:.0f} Q {x+wd*0.4:.0f} {SEA-hh*0.9:.0f} {x+wd:.0f} {SEA}Z" fill="#bff0ff" stroke="#2a86cf" stroke-width="7" opacity="{op:.2f}"/>']
    for k in range(10):
        a = math.radians(200 + k * 14)
        d = 80 + 420 * p
        xx = x + d * math.cos(a) * (1 if k % 2 else -1) * 0.8
        yy = SEA - 60 - hh * 0.6 * math.sin(math.pi * p) + 900 * p * p * 0.5 - k * 8
        o.append(f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="{16 - 8*p:.1f}" fill="#bff0ff" stroke="#2a86cf" stroke-width="4" opacity="{op:.2f}"/>')
    return "".join(o)


def ripple(x, p, w=160):
    if p <= 0 or p >= 1:
        return ""
    return (f'<ellipse cx="{x:.0f}" cy="{SEA+4}" rx="{w*(0.4+p):.0f}" ry="{14*(0.4+p):.0f}" fill="none" stroke="#e8fbff" stroke-width="6" opacity="{1-p:.2f}"/>'
            f'<ellipse cx="{x:.0f}" cy="{SEA+4}" rx="{w*(0.2+p*0.6):.0f}" ry="{8*(0.4+p):.0f}" fill="none" stroke="#e8fbff" stroke-width="4" opacity="{1-p:.2f}"/>')


def bubbles(x, y, t, n=5, rate=1.2, spread=60):
    o = []
    for k in range(n):
        p = (t * rate + k / n) % 1
        o.append(f'<circle cx="{x + spread*math.sin(p*7+k):.0f}" cy="{y - p*200:.0f}" r="{6+k*2}" fill="none" stroke="#e8fbff" stroke-width="4" opacity="{(1-p)*0.9:.2f}"/>')
    return "".join(o)


def zzz(x, y, t, s=1.0):
    o = []
    for k in range(3):
        p = ((t * 0.7) + k / 3) % 1
        sz = (34 + 26 * p) * s
        o.append(f'<text x="{x + 60*p*s + 20*math.sin(p*6):.1f}" y="{y - 140*p*s:.1f}" font-family="DejaVu Sans" font-weight="bold" font-size="{sz:.0f}" '
                 f'fill="#ffffff" stroke="{OL}" stroke-width="5" paint-order="stroke" opacity="{min(1, (1-p)*2):.2f}">Z</text>')
    return "".join(o)


def bulb(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    sc = eback(min(1, p * 4)) * (1 if p < 0.8 else (1 - p) / 0.2)
    rays = "".join(f'<path d="M{46*math.cos(math.radians(a)):.1f} {-10+46*math.sin(math.radians(a)):.1f} l{14*math.cos(math.radians(a)):.1f} {14*math.sin(math.radians(a)):.1f}" stroke="#ffcf2a" stroke-width="6" stroke-linecap="round"/>'
                   for a in range(-160, 0, 32))
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.2f})">{rays}'
            f'<circle cx="0" cy="-10" r="30" fill="#fff6a0" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-14" y="16" width="28" height="22" rx="5" fill="#b8b8c8" stroke="{OL}" stroke-width="5"/>'
            '<path d="M-8 -6 q8 -12 16 0" stroke="#ffb020" stroke-width="4" fill="none"/></g>')


def sweat(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    return f'<path d="M{x:.1f} {y+10*p:.1f} q10 16 0 24 q-10 -8 0 -24z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p*0.6:.2f}"/>'


def dust(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(22 + 26*p)*s:.1f}" fill="#fff0c8" stroke="#d8b878" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def sand_spray(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(9):
        a = math.radians(200 + k * 17)
        d = 30 + 200 * p
        o.append(f'<circle cx="{x + d*math.cos(a):.0f}" cy="{y + d*math.sin(a) + 300*p*p:.0f}" r="{9-5*p:.1f}" fill="#f0c878" stroke="#b98c4e" stroke-width="3" opacity="{1-p:.2f}"/>')
    return "".join(o)


def stars_ring(x, y, t, r=70):
    o = []
    for k in range(3):
        a = t * 6 + k * 2.1
        o.append(star_twinkle(x + r * math.cos(a), y + 16 * math.sin(a), 0.5))
    return "".join(o)


# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, red=0.0, look=(0, 0)):
    ink = mix_hex(INK, "#3a0505", red)
    base = mix_hex("#9466e0", "#ff6a52", red)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    if kind == "sleep":
        o.append(cover + f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -18 Q -44 -10 -18 -8 M70 -18 Q 44 -10 18 -8" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="62" rx="{9+3*math.sin(t*3):.1f}" ry="{11+4*math.sin(t*3):.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif kind == "cozy":
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-70 -22 Q -44 -14 -18 -10 M70 -22 Q 44 -14 18 -10" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-26 58 q26 18 52 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "laugh":
        bob = 4 * math.sin(t * 30)
        o.append(cover + f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -28 Q -44 -40 -16 -26 M72 -28 Q 44 -40 16 -26" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<path d="M-40 {50+bob:.1f} Q 0 {112+bob:.1f} 40 {50+bob:.1f}Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-30 {54+bob:.1f} h60" stroke="#fff" stroke-width="8"/>'
                 '<path d="M74 0 q10 16 0 24 q-10 -8 0 -24z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3"/>')
    elif kind == "dizzy":
        sp = t * 600
        for ex_ in (-38, 38):
            o.append(f'<ellipse cx="{ex_}" cy="16" rx="21" ry="23" fill="#ffffff" stroke="{OL}" stroke-width="3"/>'
                     f'<g transform="translate({ex_} 16) rotate({sp:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a7 7 0 1 1 -14 0 a11 11 0 1 1 22 0" fill="none" stroke="{ink}" stroke-width="4.5" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-72 -30 Q -44 -38 -16 -28 M72 -30 Q 44 -38 16 -28" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-24 72 q8 -8 16 0 t16 0 t16 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cover + f'<path d="M-58 8 l20 10 l-20 10 M58 8 l-20 10 l20 10" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-78 -36 L -20 -8 M78 -36 L 20 -8" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<rect x="-44" y="54" width="88" height="36" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/><path d="M-40 72 h80 M-14 56 v32 M14 56 v32" stroke="{ink}" stroke-width="4"/>')
    elif kind == "fishmouth":
        o.append(f'<path d="M-72 -40 Q -40 -56 -12 -34 M12 -34 Q 40 -56 72 -40" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round"/>'
                 f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="{OL}" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="{OL}" stroke-width="3"/>'
                 f'<circle cx="-36" cy="18" r="8" fill="{ink}"/><circle cx="36" cy="18" r="8" fill="{ink}"/>'
                 f'<ellipse cx="0" cy="74" rx="26" ry="18" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif kind == "puffed":
        o.append(f'<path d="M-78 -40 L -20 -6 M78 -40 L 20 -6" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>'
                 f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#fff" stroke="{OL}" stroke-width="3"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#fff" stroke="{OL}" stroke-width="3"/>'
                 f'<circle cx="-34" cy="22" r="9" fill="{ink}"/><circle cx="34" cy="22" r="9" fill="{ink}"/>'
                 f'<path d="M-20 76 q20 -10 40 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 f'<circle cx="-70" cy="60" r="22" fill="{base}" stroke="{ink}" stroke-width="4" opacity="0.8"/><circle cx="70" cy="60" r="22" fill="{base}" stroke="{ink}" stroke-width="4" opacity="0.8"/>')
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
    if kind == "frown":
        o.append(eyes + cheeks + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="-3" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="-3" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-6 12 q10 7 18 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "sleep":
        o.append(cheeks + f'<path d="M-20 -2 q6 5 12 0 M8 -2 q6 5 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="15" rx="{3.5+1*math.sin(t*3):.1f}" ry="{4.5+1.2*math.sin(t*3):.1f}" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>')
    elif kind == "cozy":
        o.append(cheeks + f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-9 10 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "squish":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-10 16 q10 -8 20 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<rect x="-11" y="9" width="22" height="10" rx="3" fill="#fff" stroke="{d}" stroke-width="2.5"/><path d="M-11 14 h22 M0 9 v10" stroke="{d}" stroke-width="1.8"/>')
    elif kind == "gasp":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="-5" rx="7" ry="10" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="-5" rx="7" ry="10" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="-9" r="2.5" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="-9" r="2.5" fill="#fff"/>'
                 + cheeks + f'<ellipse cx="0" cy="15" rx="7" ry="9" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>')
    elif kind == "puffed":
        o.append(eyes + f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<circle cx="-28" cy="12" r="10" fill="#ff9aa8" opacity="0.8"/><circle cx="28" cy="12" r="10" fill="#ff9aa8" opacity="0.8"/>'
                 f'<path d="M-6 14 q6 -3 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- character states
def G0():
    return dict(x=300.0, y=ground_y(300) - GR, ex="grumpy", face=None, sx=1.0, sy=1.0, rot=0.0, look=(0.0, 0.0), red=0.0,
                hl=None, hr=None, elbows=False, inham=False, show=True, weed=0.0, fishm=False, wet=0.0, insack=False, under=False, rag=None)


def N0():
    return dict(x=780.0, y=ground_y(780) - NR, ex="happy", face=None, sx=1.0, sy=1.0, rot=0.0, look=(0.0, 0.0),
                hl=None, hr=None, elbows=False, inham=False, show=True, wet=0.0, inbucket=False, insack=False, under=False, rag=None)


def gy_ground(x, sy=1.0):
    return ground_y(x) - GR * sy


def ny_ground(x, sy=1.0):
    return ground_y(x) - NR * sy


G_HAMX = 540.0
N_HAMX = 545.0


def grumpo_state(t):
    g = G0()
    # ---- 0: see + leap + clash + land + fling
    if t < T_JUMP0:
        g["ex"] = "suspicious"
        g["look"] = (1, -0.8)
        if t >= T_SEE:
            g["ex"] = "shock"
            g["look"] = (0.8, -0.6)
            g["sx"], g["sy"] = squash(t, T_SEE, 0.25, 0.12)
        g["y"] = gy_ground(g["x"], g["sy"])
        return g
    if t < T_LAND:
        if t < T_CLASH:
            p = seg(t, T_JUMP0, T_CLASH)
            g["x"], g["y"] = arc(p, (300, gy_ground(300)), (450, 980), 200)
            g["rot"] = 20 * p
            g["ex"] = "angry"
            g["look"] = (1, -0.4)
            g["hr"] = (g["x"] + 150, g["y"] - 60)
        else:
            p = seg(t, T_CLASH, T_LAND)
            g["x"] = lerp(450, 470, p)
            g["y"] = lerp(980, ham_bottom(t, 470) - GR * 0.9, ein(p))
            g["rot"] = lerp(20, -30, p)
            g["face"] = "dizzy"
        return g
    if t < T_FLING:
        g["x"] = 470
        g["y"] = ham_bottom(t, 470) - GR * 0.9
        g["inham"] = True
        g["face"] = "dizzy"
        g["rot"] = -20
        return g
    if t < T_GL:
        p = seg(t, T_FLING, T_GL)
        g["x"], g["y"] = arc(p, (470, 1050), (280, gy_ground(280, 0.75)), 240)
        g["rot"] = -340 * p
        g["ex"] = "shock"
        return g
    if t < T_GRUN0:
        g["x"] = 280
        k = t - T_GL
        if t < T_GUP:
            # face-plant: flattened, face down
            g["sx"], g["sy"] = 1.25, 0.75
            g["rot"] = 180 if k < 0.05 else 180
            g["y"] = gy_ground(280, 0.75)
            g["face"] = "dizzy"
        else:
            p = seg(t, T_GUP, T_GUP + 0.18)
            g["rot"] = lerp(180, 360, eout(p)) % 360
            g["sx"], g["sy"] = lerp(1.25, 1, p), lerp(0.75, 1, p)
            g["y"] = gy_ground(280, g["sy"]) - 40 * math.sin(math.pi * p)
            g["ex"] = "suspicious" if p >= 1 else "grumpy"
            g["look"] = (1, -0.5)
        return g
    if t < T_GIN:
        if t < T_GHOP:
            p = seg(t, T_GRUN0, T_GHOP)
            g["x"] = lerp(280, 420, eio(p))
            g["y"] = gy_ground(g["x"]) - 18 * abs(math.sin(p * math.pi * 3))
            g["rot"] = 8 * math.sin(p * math.pi * 3)
        else:
            p = seg(t, T_GHOP, T_GIN)
            g["x"], g["y"] = arc(p, (420, gy_ground(420)), (G_HAMX, ham_bottom(t, G_HAMX) - GR * 0.9), 260)
            g["rot"] = -20 * math.sin(math.pi * p)
        g["ex"] = "smug"
        g["look"] = (1, -0.6)
        return g
    if t < T_UNTIE + 99 and t < T_REL:
        # in hammock
        g["inham"] = True
        g["x"] = G_HAMX
        g["y"] = ham_bottom(t, G_HAMX) - GR * 0.95
        sx, sy = squash(t, T_GIN, 0.3, 0.2)
        g["sx"], g["sy"] = sx, sy
        g["rot"] = -6
        if t >= T_RELAX:
            g["elbows"] = True
        g["ex"] = "smug"
        g["look"] = (0.6, -0.3)
        if T_SHAKE1 <= t < T_NJUMP:
            g["look"] = (1, 0)
        if T_NJUMP <= t < T_PUSH + 0.1:
            # stop face with palm without looking
            g["elbows"] = False
            g["hl"] = (g["x"] - 70, g["y"] - 100)
            nx, ny = nibbo_pos_palm(t)
            g["hr"] = (nx - NR * 0.75, ny + 4)
            g["face"] = "cozy"
        if T_PUSH + 0.1 <= t < T_SLAM + 0.3:
            g["elbows"] = False
            g["hl"] = (g["x"] - 70, g["y"] - 100)
            g["ex"] = "smug"
            g["look"] = (1, 0.8)
            bx, by = bucket_handle(t)
            g["hr"] = (bx, by)
        if T_SLAM + 0.3 <= t < T_GSLEEP:
            g["elbows"] = True
            g["face"] = "cozy"
        if t >= T_GSLEEP:
            g["elbows"] = True
            g["face"] = "sleep"
        return g
    # ---- launch
    if t < T_GSPL:
        if t < T_APEX:
            p = seg(t, T_REL, T_APEX)
            y0 = ham_bottom(T_REL, G_HAMX) - GR * 0.95
            g["x"] = lerp(G_HAMX, 760, p)
            g["y"] = lerp(y0, 760, eout(p))
            g["face"] = "sleep"
            g["elbows"] = True
        else:
            p = seg(t, T_APEX, T_GSPL)
            g["x"] = lerp(760, 1010, p)
            g["y"] = lerp(760, SEA + 60, ein(p))
            g["ex"] = "shock"
            g["look"] = (0, 1)
            g["hl"] = (g["x"] - 160, g["y"] - 120 + 20 * math.sin(t * 40))
            g["hr"] = (g["x"] + 160, g["y"] - 120 - 20 * math.sin(t * 40))
        g["rot"] = -400 * seg(t, T_REL, T_GSPL)
        return g
    if t < T_GSURF:
        p = seg(t, T_GSPL, T_GSURF)
        g["x"] = 1010
        g["y"] = SEA + 60 + 120 * math.sin(math.pi * p * 0.9)
        g["ex"] = "shock"
        g["under"] = True
        return g
    if t < T_GOUT0:
        g["x"] = 995
        g["y"] = SEA - 70 + 8 * math.sin(t * 5)
        g["weed"] = 1.0
        g["wet"] = 1.0
        if t < T_SPIT:
            g["face"] = "fishmouth"
            g["fishm"] = True
        else:
            g["face"] = "puffed" if t < T_SPIT + 0.25 else None
            g["ex"] = "angry"
            g["red"] = eio(seg(t, T_SPIT + 0.3, T_GOUT0))
            g["sx"], g["sy"] = squash(t, T_SPIT, 0.25, 0.15)
        return g
    if t < T_REACH:
        g["weed"], g["wet"] = 1.0, 1.0
        g["red"] = 1 - eio(seg(t, T_GOUT0, T_GOUT1))
        if t < T_GOUT1:
            p = seg(t, T_GOUT0, T_GOUT1)
            g["x"] = lerp(995, 880, p)
            gy = min(gy_ground(g["x"]), SEA - 70)
            g["y"] = lerp(SEA - 70, gy_ground(880), eio(p)) - 14 * abs(math.sin(p * math.pi * 3))
            g["ex"] = "angry"
            g["look"] = (-1, -0.6)
        elif t < T_SNK1:
            p = seg(t, T_GOUT1, T_SNK1)
            g["x"] = lerp(880, 330, eio(p))
            duck = math.sin(math.pi * seg(p, 0.15, 0.85))
            g["sy"] = 1 - 0.14 * duck
            g["sx"] = 1 + 0.06 * duck
            g["y"] = gy_ground(g["x"], g["sy"]) - 12 * abs(math.sin(p * math.pi * 6))
            g["rot"] = 5 * math.sin(p * math.pi * 6)
            g["ex"] = "suspicious"
            g["look"] = (0.2, -1)
        else:
            g["x"] = 330
            g["y"] = gy_ground(330)
            g["ex"] = "suspicious"
            g["look"] = (-0.6, -1)
        return g
    if t < T_UNTIE + 0.15:
        g["x"] = 330
        g["y"] = gy_ground(330)
        g["weed"], g["wet"] = 1.0, 1.0
        g["ex"] = "smug"
        g["look"] = (-0.6, -1)
        jig = 10 * math.sin(t * 40) * seg(t, T_REACH + 0.15, T_REACH + 0.3)
        g["hl"] = (A[0] + 6 + jig, A[1] + 22)
        if t >= T_UNTIE:
            g["hl"] = (A[0] + 40, A[1] + 60)
        return g
    if t < T_HIT:
        g["weed"], g["wet"] = 1.0, 0.6
        p = seg(t, T_UNTIE + 0.15, T_LAUGH0 + 0.35)
        g["x"] = lerp(330, 395, eio(p))
        g["y"] = gy_ground(g["x"]) - 10 * abs(math.sin(p * math.pi * 2))
        if t < T_LAUGH0:
            g["ex"] = "smug"
            g["look"] = (1, -0.3)
        else:
            g["face"] = "laugh"
            g["y"] += -10 * abs(math.sin(t * 15))
            g["hr"] = (g["x"] + 175, g["y"] - 40)    # pointing
            g["hl"] = (g["x"] - 120, g["y"] + 90)    # holding belly
        return g
    if t < T_RIP:
        g["insack"] = True
        g["weed"] = 1.0
        return g
    if t < T_RAGL + 0.2:
        # drop from the sack and land, then sit stunned with nibbo on head
        x0, y0 = sack_local(T_RIP, 55, 10)
        if t < T_GDROP:
            p = seg(t, T_RIP, T_GDROP)
            g["x"] = lerp(x0, 820, p)
            g["y"] = lerp(y0, gy_ground(820), ein(p))
            g["ex"] = "shock"
        else:
            g["x"] = 820
            sx, sy = squash(t, T_GDROP, 0.35, 0.3)
            sx2, sy2 = squash(t, T_NDROP, 0.3, 0.2)
            g["sx"], g["sy"] = sx * sx2, sy * sy2
            g["y"] = gy_ground(820, g["sy"])
            g["face"] = "dizzy" if t < T_SNAP + 0.3 else None
            g["ex"] = "grumpy"
            g["look"] = (-0.5, 0.6)
        g["weed"] = 1.0
        return g
    if t < T_RIP2:
        g["x"] = 820
        g["weed"] = 1.0
        if t < T_TUG0:
            g["ex"] = "shock" if t >= T_EX2 else "grumpy"
            g["look"] = (-1, 0.7)
            g["y"] = gy_ground(820)
            if t >= T_TUG0 - 0.25:
                p = seg(t, T_TUG0 - 0.25, T_TUG0)
                g["hl"] = (lerp(g["x"] - 100, 735, p), lerp(g["y"] + 90, 1385, p))
        else:
            p = seg(t, T_TUG0, T_RIP2)
            g["x"] = lerp(820, 860, eio(p)) + 5 * math.sin(t * 45)
            g["rot"] = 14 * eio(p)
            g["y"] = gy_ground(g["x"])
            g["face"] = "strain"
            g["red"] = 0.6 * p
            g["hl"] = (rag_ends(t)[1][0], rag_ends(t)[1][1])
        return g
    if t < T_SPL2:
        p = seg(t, T_RIP2, T_SPL2)
        g["x"], g["y"] = arc(p, (860, gy_ground(860)), (975, SEA + 40), 330)
        g["rot"] = 300 * p
        g["ex"] = "shock"
        g["weed"] = 1.0
        g["rag"] = "half"
        g["hl"] = (g["x"] - 150, g["y"] - 60)
        return g
    # final: in the sea
    g["x"] = 975
    g["weed"] = 1.0
    if t < T_POP:
        g["under"] = True
        g["y"] = SEA + 90
        g["ex"] = "shock"
        return g
    sink = eio(seg(t, T_SINK0, T_SINK1))
    pp = eback(seg(t, T_POP, T_POP + 0.3))
    g["y"] = SEA + 90 - 175 * pp + 6 * math.sin(t * 4) + 150 * sink
    g["ex"] = "angry"
    g["red"] = 0.4
    g["look"] = (-1, 0)
    g["rag"] = "hat"
    return g


def nibbo_pos_palm(t):
    if t < T_PALM:
        p = seg(t, T_NJUMP, T_PALM)
        return arc(p, (720, ny_ground(720)), (700, 1150), 70)
    if t < T_PUSH:
        return 700 + 3 * math.sin(t * 40), 1150
    p = seg(t, T_PUSH, T_NSIT)
    return lerp(700, 770, p), lerp(1150, ny_ground(770, 0.8), ein(p)) - 80 * math.sin(math.pi * p)


def bucket_state(t):
    """returns (x, base_y, rot, upside, visible) for the bucket."""
    bx0 = 890.0
    by0 = ground_y(bx0) + 6
    if t < T_GRAB:
        return bx0, by0, 0.0, False, True
    if t < T_LIFT:
        p = seg(t, T_GRAB, T_LIFT)
        return bx0 - 30 * p, by0 - 240 * eout(p), -30 * p, False, True
    if t < T_SLAM:
        p = seg(t, T_LIFT, T_SLAM)
        # flip over and come down on nibbo (at 770)
        x = lerp(bx0 - 30, 770, p)
        y = lerp(by0 - 240, ground_y(770) + 4, ein(p)) - 120 * math.sin(math.pi * p)
        return x, y, lerp(-30, 0, p), p > 0.35, True
    if t < T_BRISE0:
        k = t - T_SLAM
        jit = 0
        if 0.2 < k < 0.8:
            jit = 6 * math.sin(k * 60)
        hop = 0
        if T_SLAM + 0.55 <= t < T_SLAM + 0.75:
            hop = -26 * math.sin(math.pi * seg(t, T_SLAM + 0.55, T_SLAM + 0.75))
        return 770 + jit, ground_y(770) + 4 + hop, 3 * math.sin(k * 40) * (k < 0.8), True, True
    if t < T_TOSS:
        p = eout(seg(t, T_BRISE0, T_BRISE1))
        return 770 + 3 * math.sin(t * 30), ground_y(770) + 4 - 170 * p, 0.0, True, True
    if t < T_BSPLASH:
        p = seg(t, T_TOSS, T_BSPLASH)
        x, y = arc(p, (770, ground_y(770) - 166), (1020, SEA + 70), 320)
        return x, y, 420 * p, True, True
    # floating upside-down in the sea, drifting
    k = t - T_BSPLASH
    return 1020 + 110 * k, SEA + 95 + 6 * math.sin(t * 4), 15 * math.sin(t * 3), False, True


def bucket_handle(t):
    x, y, rot, up, vis = bucket_state(t)
    if up:
        return x - 72, y - 10
    return x + 0, y - 270


def nibbo_state(t):
    n = N0()
    if t < T_JUMP0:
        n["look"] = (-1, -1)
        n["face"] = "sly"
        if t >= T_SEE:
            n["face"] = None
            n["ex"] = "wow"
            n["sx"], n["sy"] = squash(t, T_SEE, 0.25, 0.12)
            n["look"] = (-1, -1)
        n["y"] = ny_ground(780, n["sy"])
        return n
    if t < T_LAND:
        if t < T_CLASH:
            p = seg(t, T_JUMP0, T_CLASH)
            n["x"], n["y"] = arc(p, (780, ny_ground(780)), (640, 990), 210)
            n["rot"] = -25 * p
            n["ex"] = "joy"
        else:
            p = seg(t, T_CLASH, T_LAND)
            n["x"] = lerp(640, 620, p)
            n["y"] = lerp(990, ham_bottom(t, 620) - NR * 0.9, ein(p))
            n["ex"] = "dizzy"
            n["rot"] = lerp(-25, 30, p)
        return n
    if t < T_FLING:
        n["x"] = 620
        n["y"] = ham_bottom(t, 620) - NR * 0.9
        n["inham"] = True
        n["ex"] = "dizzy"
        n["rot"] = 20
        return n
    if t < T_NL:
        p = seg(t, T_FLING, T_NL)
        n["x"], n["y"] = arc(p, (620, 1050), (990, SEA + 30), 260)
        n["rot"] = 420 * p
        n["ex"] = "wow"
        return n
    if t < T_NOUT1:
        k = t - T_NL
        if t < T_NSWIM0:
            n["x"] = 1010
            n["y"] = SEA + 30 - 70 * eout(seg(t, T_NL + 0.1, T_NSWIM0)) + 4 * math.sin(t * 6)
            n["ex"] = "dizzy" if k < 0.25 else "frown"
        elif t < T_NSWIM1:
            p = seg(t, T_NSWIM0, T_NSWIM1)
            n["x"] = lerp(1010, 930, p)
            n["y"] = SEA - 40 + 8 * math.sin(t * 14)
            n["face"] = "frown"
            n["rot"] = 8 * math.sin(t * 14)
            n["hl"] = (n["x"] - 120, SEA + 10 * math.sin(t * 14))
            n["hr"] = (n["x"] + 110, SEA - 10 * math.sin(t * 14))
        else:
            p = seg(t, T_NSWIM1, T_NOUT1)
            n["x"] = lerp(930, 880, p)
            n["y"] = lerp(SEA - 40, ny_ground(880), eout(p)) - 30 * math.sin(math.pi * p)
            n["face"] = "frown"
        n["wet"] = 1.0
        return n
    if t < T_NHOP1:
        n["wet"] = 1.0
        if t < T_SHAKE1:
            n["x"] = 880 + 14 * math.sin(t * 60)
            n["rot"] = 10 * math.sin(t * 60)
            n["face"] = "squish"
            n["y"] = ny_ground(880)
        else:
            p = seg(t, T_SHAKE1, T_NHOP1)
            n["x"] = lerp(880, 720, p)
            n["y"] = ny_ground(n["x"]) - 50 * math.sin(math.pi * ((p * 2) % 1))
            n["face"] = "frown"
            n["look"] = (-1, -0.5)
        return n
    if t < T_NSIT + 0.01:
        if t < T_NJUMP:
            n["x"] = 720
            n["y"] = ny_ground(720)
            n["face"] = "frown"
        else:
            n["x"], n["y"] = nibbo_pos_palm(t)
            n["face"] = "squish" if t >= T_PALM else "frown"
            n["sx"] = 0.9 if T_PALM <= t < T_PUSH else 1.0
            n["rot"] = 10 if t >= T_PALM else 0
        return n
    if t < T_SLAM:
        n["x"] = 770
        sx, sy = squash(t, T_NSIT, 0.3, 0.25)
        n["sx"], n["sy"] = sx, sy
        n["y"] = ny_ground(770, sy)
        n["face"] = "frown"
        n["look"] = (-1, -0.8)
        if t > T_LIFT:
            n["face"] = "gasp"
            n["look"] = (0, -1)
        return n
    if t < T_TOSS:
        n["x"] = 770 + (3 * math.sin(t * 30) if t >= T_BRISE0 else 0)
        n["y"] = ny_ground(770)
        n["inbucket"] = t < T_BRISE0
        n["face"] = "frown"
        n["look"] = (-1, -0.4)
        if t >= T_BRISE0:
            n["face"] = "sly" if t >= T_BRISE1 else "frown"
        return n
    if t < T_REL:
        if t < T_NHOP2:
            n["x"] = 770
            n["y"] = ny_ground(770)
            n["face"] = "sly"
            n["look"] = (-1, -0.6)
            if t < T_TOSS + 0.2:
                n["hl"] = (n["x"] - 60, n["y"] - 150)
                n["hr"] = (n["x"] + 60, n["y"] - 150)
        elif t < T_PULL0:
            p = seg(t, T_NHOP2, T_PULL0)
            n["x"] = lerp(770, 660, eio(p))
            n["y"] = ny_ground(n["x"]) - 50 * math.sin(math.pi * p)
            n["face"] = "sly"
            n["look"] = (-1, -1)
        else:
            p = eio(seg(t, T_PULL0, T_PULL1))
            n["x"] = 660 + 3 * math.sin(t * 50) * p
            n["sy"] = 1 - 0.18 * p
            n["sx"] = 1 + 0.1 * p
            n["y"] = ny_ground(660, n["sy"])
            n["face"] = "strain"
            n["rot"] = 10 * p
            hy = ham_bottom(t, 610) + 6
            n["hl"] = (612, hy)
            n["hr"] = (650, ham_bottom(t, 650) + 6)
        return n
    if t < T_NIN0:
        k = t - T_REL
        if k < 0.35:
            p = seg(t, T_REL, T_REL + 0.25)
            n["x"] = lerp(660, 720, p)
            sx, sy = squash(t, T_REL + 0.2, 0.3, 0.3)
            n["sx"], n["sy"] = sx, sy
            n["y"] = ny_ground(n["x"], sy) - 40 * math.sin(math.pi * p)
            n["rot"] = -20 * (1 - p)
            n["ex"] = "wow"
            n["look"] = (0, -1)
        else:
            n["x"] = 720
            n["y"] = ny_ground(720)
            n["ex"] = "joy"
            n["hr"] = (n["x"] + 70 + 20 * math.sin(t * 22), n["y"] - 170)   # bye-bye wave
        return n
    if t < T_NIN:
        p = seg(t, T_NIN0, T_NIN)
        n["x"], n["y"] = arc(p, (720, ny_ground(720)), (N_HAMX, ham_bottom(t, N_HAMX) - NR * 0.86), 200)
        n["rot"] = -360 * p
        n["ex"] = "joy"
        return n
    if t < T_UNTIE:
        n["inham"] = True
        n["x"] = N_HAMX
        n["y"] = ham_bottom(t, N_HAMX) - NR * 0.95
        n["sx"], n["sy"] = squash(t, T_NIN, 0.3, 0.2)
        n["rot"] = 6
        n["face"] = "cozy"
        if t >= T_NREL:
            n["elbows"] = True
        if t >= T_NSLEEP:
            n["face"] = "sleep"
        return n
    if t < T_RIP:
        n["insack"] = True
        return n
    if t < T_NOFF0:
        x0, y0 = sack_local(T_RIP, -50, 0)
        land_y = gy_ground(820) - GR - NR + 10
        if t < T_NDROP:
            p = seg(t, T_RIP + 0.05, T_NDROP)
            n["x"] = lerp(x0, 820, p)
            n["y"] = lerp(y0, land_y, ein(p))
            n["ex"] = "wow"
        else:
            n["x"] = 820
            sx, sy = squash(t, T_NDROP, 0.3, 0.25)
            n["sx"], n["sy"] = sx, sy
            gsx, gsy = squash(t, T_GDROP, 0.35, 0.3)
            gsx2, gsy2 = squash(t, T_NDROP, 0.3, 0.2)
            n["y"] = ground_y(820) - 2 * GR * gsy * gsy2 - NR * sy + 12
            n["ex"] = "dizzy" if t < T_SNAP + 0.2 else "happy"
            n["look"] = (-1, 1)
            if t >= T_EX2:
                n["ex"] = "wow"
        return n
    if t < T_RIP2:
        if t < T_NOFF1:
            p = seg(t, T_NOFF0, T_NOFF1)
            y0 = ground_y(820) - 2 * GR - NR + 12
            n["x"], n["y"] = arc(p, (820, y0), (520, ny_ground(520)), 120)
            n["rot"] = -300 * p
            n["ex"] = "joy"
        elif t < T_TUG0:
            n["x"] = 520
            n["y"] = ny_ground(520)
            n["face"] = "frown"
            n["look"] = (1, 0.6)
            p = seg(t, T_TUG0 - 0.25, T_TUG0)
            n["hr"] = (lerp(n["x"] + 90, 605, p), lerp(n["y"] + 60, 1385, p))
        else:
            p = seg(t, T_TUG0, T_RIP2)
            n["x"] = lerp(520, 480, eio(p)) + 5 * math.sin(t * 47)
            n["rot"] = -14 * eio(p)
            n["y"] = ny_ground(n["x"])
            n["face"] = "strain"
            n["hr"] = rag_ends(t)[0]
        return n
    if t < T_SPL2:
        p = seg(t, T_RIP2, T_SPL2)
        n["x"], n["y"] = arc(p, (480, ny_ground(480)), (105, SEA + 30), 380)
        n["rot"] = -360 * p
        n["ex"] = "wow"
        n["rag"] = "half"
        n["hr"] = (n["x"] + 140, n["y"] - 60)
        return n
    n["x"] = 105
    if t < T_POP:
        n["under"] = True
        n["y"] = SEA + 80
        n["ex"] = "wow"
        return n
    sink = eio(seg(t, T_SINK0 + 0.08, T_SINK1 + 0.05))
    pp = eback(seg(t, T_POP + 0.06, T_POP + 0.36))
    n["y"] = SEA + 80 - 165 * pp + 6 * math.sin(t * 4 + 1) + 140 * sink
    n["face"] = "frown"
    n["look"] = (1, 0)
    n["rag"] = "hat"
    return n


# ---------------------------------------------------------------- rag
def rag_ends(t):
    if t < T_TUG0:
        return (605, 1385), (735, 1385)
    p = eio(seg(t, T_TUG0, T_RIP2))
    l = (lerp(605, 575, p), lerp(1385, 1320, p))
    r = (lerp(735, 770, p), lerp(1385, 1318, p))
    return l, r


def rag_strip(l, r, t, thin=0.0):
    x0, y0 = l
    x1, y1 = r
    n = 10
    top, bot = [], []
    for i in range(n + 1):
        u = i / n
        cx, cy = lerp(x0, x1, u), lerp(y0, y1, u) + 16 * math.sin(math.pi * u) * (1 - thin)
        w = (70 - 40 * thin * math.sin(math.pi * u)) / 2
        wav = 4 * math.sin(u * 10 + t * 20)
        top.append((cx, cy - w + wav))
        bot.append((cx, cy + w + wav))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in top + bot[::-1]) + "Z"
    o = [f'<path d="{d}" fill="url(#hamstripe)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>']
    if thin > 0.3:
        for i in (4, 5, 6):
            a, b = top[i], bot[i]
            o.append(f'<path d="M{a[0]:.1f} {a[1]+8:.1f} L{b[0]:.1f} {b[1]-8:.1f}" stroke="{OL}" stroke-width="3" opacity="{(thin-0.3):.2f}" stroke-dasharray="6 6"/>')
    return "".join(o)


def rag_half(x, y, rot, s=1.0, flip=1):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({flip*s:.2f} {s:.2f})">'
            f'<path d="M-70 -30 L50 -34 L40 -18 L58 -6 L42 6 L56 20 L40 30 L-70 34 Q -84 0 -70 -30Z" fill="url(#hamstripe)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/></g>')


def rag_hat(x, y, s, flip, t):
    sw = 4 * math.sin(t * 3)
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({flip*s:.2f} {s:.2f})">'
            f'<path d="M-110 -40 Q -60 -150 20 -140 L60 -150 L50 -120 L80 -110 L60 -90 L96 -70 Q 120 -20 112 20 Q 90 -40 0 -50 Q -70 -50 -110 {10+sw:.1f}Z" fill="url(#hamstripe)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/></g>')


def falling_rag(t):
    """rag after the last thread snaps: flutters from pivot area down to the sand."""
    p = seg(t, T_SNAP, T_RAGL)
    x0, y0 = sack_local(T_SNAP, 0, 0)
    x = lerp(x0, 670, p) + 60 * math.sin(p * 9) * (1 - p)
    y = lerp(y0 - 40, 1392, eio(p))
    rot = 30 * math.sin(p * 9) * (1 - p)
    return x, y, rot, p


# ---------------------------------------------------------------- world
CLOUDS = [(160, 640, 0.9), (720, 560, 1.1), (1250, 700, 0.8), (-250, 720, 0.85), (1500, 560, 1.0)]
FISHES = [(0.0, 1640, 1.0, 1), (0.37, 1760, 0.8, -1), (0.66, 1700, 0.7, 1)]


def world_back(t):
    o = [f'<rect x="-800" y="-900" width="2700" height="2500" fill="url(#sky2)"/>', sun(260, 520)]
    for (x0, y0, s) in CLOUDS:
        o.append(cloud((x0 + t * 12 * s + 600) % 2400 - 600, y0, s))
    # far sea to horizon
    HZ = 1060
    o.append(f'<rect x="-800" y="{HZ}" width="2700" height="{SEA-HZ+10}" fill="url(#seafar)"/>')
    o.append(f'<path d="M-800 {HZ} H1900" stroke="#ffffff" stroke-width="5" opacity="0.6"/>')
    # distant island + sailboat
    o.append(f'<path d="M-120 {HZ+2} Q -40 {HZ-40} 40 {HZ+2}Z" fill="#7cc6a0" stroke="#5aa88a" stroke-width="3"/>')
    bx = 1180 - t * 9
    o.append(f'<g transform="translate({bx:.0f} {HZ-2})"><path d="M-40 0 h80 l-12 16 h-56z" fill="#ffffff" stroke="#6a8aa8" stroke-width="3"/><path d="M0 -6 V-80 L40 -10Z" fill="#ffffff" stroke="#6a8aa8" stroke-width="3"/><path d="M-4 -12 L-4 -66 L-34 -12Z" fill="#ff8a6e" stroke="#6a8aa8" stroke-width="3"/></g>')
    # sparkles on sea
    for k in range(18):
        x = (k * 173 + t * 20) % 2200 - 600
        y = HZ + 30 + (k * 71) % (SEA - HZ - 60)
        op = 0.3 + 0.3 * math.sin(t * 3 + k)
        o.append(f'<path d="M{x:.0f} {y} h{30+k%3*12}" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="{op:.2f}"/>')
    # underwater (cross-section) back layer: seabed + island slope
    o.append(f'<rect x="-800" y="{SEA}" width="2700" height="1200" fill="#2c97d0"/>')
    o.append(f'<path d="M-800 1860 Q -300 1820 100 1850 Q 540 1880 1000 1845 Q 1500 1820 1900 1860 V2700 H-800Z" fill="#e6c27a" stroke="{OL}" stroke-width="6"/>')
    # submerged island slope
    o.append(f'<path d="M60 {SEA} Q -40 1700 -160 1870 H1240 Q 1120 1700 1020 {SEA}Z" fill="url(#wetsand)" opacity="0.85"/>')
    for (x, y, rx, ry) in [(140, 1720, 50, 30), (930, 1760, 64, 34), (520, 1810, 40, 24), (-60, 1890, 70, 30), (1200, 1900, 60, 30)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    # starfish + shells
    o.append(f'<g transform="translate(700 1700) rotate(14)"><path d="M0 -34 L10 -10 L34 -8 L14 8 L22 32 L0 18 L-22 32 L-14 8 L-34 -8 L-10 -10Z" fill="#ff7a5a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')
    o.append(f'<path d="M320 1760 q20 -36 40 0z" fill="#ffd8e4" stroke="{OL}" stroke-width="4"/>')
    # seaweed
    for k, (x, h) in enumerate([(-100, 210), (40, 160), (1100, 230), (1180, 170), (250, 120)]):
        sw = 18 * math.sin(t * 1.8 + k)
        base = 1870 if x < 100 or x > 1050 else 1830
        d = f"M{x} {base} Q {x - 30 + sw} {base - h*0.5} {x + sw} {base - h}"
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="22" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#3fa45a" stroke-width="12" stroke-linecap="round"/>')
    # fish swimming
    for (ph, y, s, dirn) in FISHES:
        p = (t * 0.06 + ph) % 1
        x = -300 + p * 1700 if dirn > 0 else 1400 - p * 1700
        o.append(fish(x, y + 14 * math.sin(t * 2 + ph * 6), 180 if dirn > 0 else 0, s * 0.8, math.sin(t * 9)))
    return "".join(o)


def island(t):
    o = []
    pts = []
    for i in range(41):
        x = 100 + i * (880 / 40)
        pts.append((x, min(SEA + 4, ground_y(x))))
    d = f"M60 {SEA+6} " + " ".join(f"L{x:.1f} {y:.1f}" for x, y in pts) + f" L1020 {SEA+6}Z"
    o.append(f'<path d="{d}" fill="url(#sand)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    # sand texture
    for k in range(26):
        x = 170 + (k * 97) % 740
        y = ground_y(x) + 14 + (k * 13) % 30
        if y < SEA - 4:
            o.append(f'<ellipse cx="{x}" cy="{y:.0f}" rx="{5+k%3*2}" ry="3" fill="#d8a85a" opacity="0.55"/>')
    # shells
    o.append(f'<path d="M420 {ground_y(420)+18:.0f} q16 -26 32 0z" fill="#ffd8e4" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<circle cx="960" cy="{SEA-14}" r="0" />')
    return "".join(o)


def sea_front(t):
    """semi-transparent water body over submerged parts + animated surface line + foam at island."""
    pts = " ".join(f"L{x} {SEA + 6*math.sin(x/60 + t*2.6):.1f}" for x in range(-800, 1901, 30))
    o = [f'<path d="M-800 {SEA} {pts} L1900 2700 L-800 2700Z" fill="url(#deep)"/>']
    o.append(f'<path d="M-800 {SEA} {pts}" fill="none" stroke="#e8fbff" stroke-width="7" stroke-linecap="round" opacity="0.9"/>')
    # foam where the island meets the water
    for x0 in (108, 972):
        for k in range(4):
            xx = x0 + (k - 1.5) * 22 + 8 * math.sin(t * 3 + k)
            o.append(f'<circle cx="{xx:.0f}" cy="{SEA-2}" r="{12+4*math.sin(t*4+k):.1f}" fill="#ffffff" opacity="0.85"/>')
    # light rays underwater
    for k in range(5):
        x = 100 + k * 240 + 30 * math.sin(t * 0.7 + k)
        o.append(f'<path d="M{x:.0f} {SEA+10} l60 0 l90 420 l-60 0Z" fill="#ffffff" opacity="0.06"/>')
    return "".join(o)


# ---------------------------------------------------------------- character drawing
def elbows_behind(x, y, r, col_out, s=1.0, rot=0):
    """arms folded behind the head: only elbows poke out of the silhouette."""
    o = []
    for side in (-1, 1):
        x0, y0 = x + side * r * 0.85, y + r * 0.05
        hx, hy = x + side * r * 0.35, y - r * 0.85
        cx, cy = x + side * r * 1.45, y - r * 0.55
        o.append(arm_c(x0, y0, cx, cy, hx, hy, col_out, 12 if r > 115 else 9))
    return "".join(o)


def draw_grumpo(ctx, g, t, with_shadow=True):
    o = []
    gx, gy = g["x"], g["y"]
    if with_shadow and not g["inham"] and not g["under"] and gy < SEA - 60:
        o.append(shadow(gx, ground_y(gx) + 4, 140, max(0.3, 1.0 - (ground_y(gx) - GR - gy) / 400)))
    if g["elbows"]:
        o.append(elbows_behind(gx, gy, GR, INK))
    ex = g["ex"] if g["face"] is None else "none"
    o.append(grumpo(ctx, gx, gy, GS, ex, g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["face"]:
        o.append(g_face(gx, gy, GS, g["rot"], g["sx"], g["sy"], g["face"], t, g["red"], g["look"]))
    if g["fishm"]:
        o.append(fish(gx + 10, gy + 66 * GS, -10, 0.75, math.sin(t * 25)))
    if g["weed"] > 0:
        o.append(seaweed_hat(gx, gy, GS * g["sx"], g["rot"], t))
    if g["wet"] > 0 and not g["under"] and not g["inham"]:
        o.append(drops(gx, gy + 40, t, 5, 200))
    if g["rag"] == "hat":
        o.append(rag_hat(gx, gy - 8, 0.95, 1, t))
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        if hp is None:
            continue
        sx_ = gx + side * GR * 0.8
        sy_ = gy + 34
        o.append(arm(sx_, sy_, hp[0], hp[1], INK, 12, 16) + hand(hp[0], hp[1], GFILL, 16))
    if g["rag"] == "half" and g["hl"]:
        o.append(rag_half(g["hl"][0] - 40, g["hl"][1], 30 * math.sin(t * 20), 1.0, -1))
    return "".join(o)


def draw_nibbo(ctx, n, t, with_shadow=True):
    o = []
    nx, ny = n["x"], n["y"]
    if with_shadow and not n["inham"] and not n["under"] and ny < SEA - 40:
        o.append(shadow(nx, ground_y(nx) + 4, 118, max(0.3, 1.0 - (ground_y(nx) - NR - ny) / 400)))
    if n["elbows"]:
        o.append(elbows_behind(nx, ny, NR, NS))
    ex = n["ex"] if n["face"] is None else "none"
    o.append(nibbo(ctx, nx, ny, NR, ex, rot=n["rot"], sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        o.append(n_face(nx, ny, NR, n["rot"], n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["wet"] > 0 and ny < SEA - 60:
        o.append(drops(nx, ny + 30, t, 4, 170))
    if n["rag"] == "hat":
        o.append(rag_hat(nx, ny - 4, 0.85, -1, t))
    for side, hp in ((-1, n["hl"]), (1, n["hr"])):
        if hp is None:
            continue
        sx_ = nx + side * NR * 0.78
        sy_ = ny + 30
        o.append(arm(sx_, sy_, hp[0], hp[1], NS, 9, 14) + hand(hp[0], hp[1], NB, 13))
    if n["rag"] == "half" and n["hr"]:
        o.append(rag_half(n["hr"][0] + 40, n["hr"][1], 30 * math.sin(t * 20), 0.9, 1))
    return "".join(o)


def sack_contents(ctx, t):
    """characters inside the sack, in local sack coords."""
    o = []
    n = N0()
    if t < T_HIT:
        R = 125
        k = t - T_UNTIE
        ex = "sleep" if t < T_NWAKE else "gasp"
        o.append(nibbo(ctx, 0, -18, NR, "none", rot=10 * math.sin(k * 6)))
        o.append(n_face(0, -18, NR, 10 * math.sin(k * 6), 1, 1, ex, t, (0, 1)))
        return "".join(o), R, None
    R = 178
    # both crammed in, fighting
    k = t - T_HIT
    fight = seg(t, T_FIGHT0 - 0.2, T_FIGHT0) * (1 - seg(t, T_RIP0 + 0.15, T_RIP))
    jx = 18 * math.sin(t * 23) * fight
    jy = 12 * math.cos(t * 19) * fight
    gx, gy = 62 + jx, -30 + jy
    nx, ny = -66 - jx * 0.8, -22 - jy
    rotg = 8 * math.sin(t * 17) * fight - 8
    rotn = -8 * math.sin(t * 21) * fight + 8
    o.append(grumpo(ctx, gx, gy, GS * 0.9, "none", 0.25 * fight, "none", (-1, 0), rotg, 0.8, 1.04, False, 0, None, 0, t))
    gface = "strain" if fight > 0.3 else "dizzy"
    if t < T_HIT + 0.35:
        gface = "dizzy"
    o.append(g_face(gx, gy, GS * 0.9, rotg, 0.8, 1.04, gface, t, 0.25 * fight, (-1, 0)))
    o.append(seaweed_hat(gx, gy, GS * 0.9 * 0.8, rotg, t))
    o.append(nibbo(ctx, nx, ny, NR * 0.9, "none", rot=rotn, sx=0.8, sy=1.04))
    nface = "strain" if fight > 0.3 else "gasp"
    o.append(n_face(nx, ny, NR * 0.9, rotn, 0.8, 1.04, nface, t, (1, 0)))
    if t >= T_RIP0:
        o_ = "".join(o)
        return o_, R, None
    bumps = None
    if fight > 0.2:
        bumps = []
        for j in range(3):
            ph = (t * 4.2 + j * 0.37) % 1
            ang = [235, 300, 265][j] + 30 * math.sin(t * 3 + j)
            bumps.append((ang, 46 * math.sin(math.pi * ph)))
    return "".join(o), R, bumps


# ---------------------------------------------------------------- camera
CK = [(0.0, (540, 1185, 1.45)), (0.45, (540, 1175, 1.48)), (1.0, (560, 1150, 1.55)), (1.45, (610, 1180, 1.12)),
      (2.2, (615, 1180, 1.12)), (2.6, (560, 1190, 1.45)), (3.3, (640, 1195, 1.5)), (3.9, (640, 1185, 1.62)),
      (5.3, (650, 1190, 1.66)), (6.0, (660, 1200, 1.68)), (6.9, (680, 1200, 1.55)), (7.4, (600, 1195, 1.68)),
      (8.3, (600, 1195, 1.72)), (8.5, (620, 1150, 1.45)), (8.95, (690, 1000, 1.08)), (9.45, (770, 1140, 1.25)),
      (9.95, (830, 1230, 1.5)), (10.5, (870, 1235, 1.75)), (11.4, (860, 1235, 1.75)), (12.2, (700, 1200, 1.5)),
      (13.3, (450, 1170, 1.6)), (13.6, (400, 1140, 1.82)), (14.1, (400, 1150, 1.75)), (14.5, (580, 1160, 1.45)),
      (15.2, (560, 1170, 1.45)), (15.6, (620, 1160, 1.55)), (17.4, (700, 1180, 1.62)), (17.9, (740, 1180, 1.62)),
      (18.5, (760, 1180, 1.58)), (19.4, (700, 1200, 1.6)), (20.0, (680, 1200, 1.6)), (20.85, (680, 1205, 1.66)),
      (21.25, (545, 1215, 0.97)), (21.9, (545, 1250, 0.98)), (DUR, (545, 1265, 1.0))]
SHAKES = [(T_CLASH, 10, 0.3), (T_FLING, 8, 0.3), (T_GL, 10, 0.3), (T_SLAM, 12, 0.35), (T_REL, 10, 0.3),
          (T_GSPL, 14, 0.4), (T_HIT, 14, 0.35), (T_RIP, 8, 0.3), (T_GDROP, 12, 0.3), (T_RIP2, 10, 0.3), (T_SPL2, 8, 0.4)]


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
    L = [world_back(t)]
    g = grumpo_state(t)
    n = nibbo_state(t)

    # characters under water (drawn before the water overlay so they get tinted)
    if g["under"]:
        L.append(draw_grumpo(ctx, g, t, False))
        L.append(bubbles(g["x"], g["y"] - 100, t, 5))
    if n["under"]:
        L.append(draw_nibbo(ctx, n, t, False))
        L.append(bubbles(n["x"], n["y"] - 90, t + 0.3, 4))
    # floating bucket (after toss) is partly under water
    bxs = bucket_state(t)
    if t >= T_BSPLASH:
        L.append(bucket(bxs[0], bxs[1], bxs[2], 0.62, False))
    L.append(island(t))
    L.append(palm(PALM_L, t, -1, 3 * math.sin(t * 1.3)))
    L.append(palm(PALM_R, t, 1, -3 * math.sin(t * 1.3 + 1)))

    two_anchor = t < T_UNTIE
    # hammock back layer
    if two_anchor:
        L.append(ham_back(t))
    # bucket on the sand (before toss)
    if T_TOSS <= t < T_BSPLASH:
        L.append(bucket(*bxs[:3], 0.9, True))

    # characters
    def put_g():
        if not g["under"] and not g["insack"] and g["show"]:
            L.append(draw_grumpo(ctx, g, t))

    def put_n():
        if not n["under"] and not n["insack"] and not n["inbucket"] and n["show"]:
            L.append(draw_nibbo(ctx, n, t))

    if two_anchor:
        # inside the hammock first, then the front fabric, then outside characters
        if g["inham"]:
            put_g()
        if n["inham"]:
            put_n()
        L.append(ham_front(t))
        # bucket upright on sand before slam / during lift (behind characters?) -> drawn here
        if t < T_TOSS:
            bx, by, br, up, vis = bxs
            if t < T_SLAM:
                L.append(bucket(bx, by, br, 0.9, up))
        if not n["inham"]:
            put_n()
        if T_SLAM <= t < T_TOSS:
            bx, by, br, up, vis = bxs
            L.append(bucket(bx, by, br, 0.9, True))
        if not g["inham"]:
            put_g()
    else:
        # knot left side opened (rope stub on palm)
        L.append(knot(A, -1, 1.0))
        L.append(knot(B, 1, 0.0))
        if t < T_RIP:
            inner, R, bumps = sack_contents(ctx, t)
            rip = seg(t, T_RIP0, T_RIP)
            L.append(sack_svg(ctx, t, inner, R, rip, bumps))
        elif t < T_SNAP:
            L.append(sack_svg(ctx, t, "", 150, 1.0, None, ragmode=True))
        put_g()
        put_n()

    # ---------------- effects layer
    FX = []
    # see "!"
    FX.append(symbol(300, gy_ground(300) - 190, "!", seg(t, T_EX, T_EX + 0.55)))
    FX.append(symbol(780, ny_ground(780) - 175, "!", seg(t, T_EX + 0.05, T_EX + 0.6), "#ffb020"))
    FX.append(impact(545, 975, seg(t, T_CLASH, T_CLASH + 0.28)))
    if T_CLASH <= t < T_LAND + 0.3:
        FX.append(stars_ring(540, 860, t))
    FX.append(sand_spray(280, ground_y(280), seg(t, T_GL, T_GL + 0.5)))
    FX.append(dust(280, ground_y(280) - 20, seg(t, T_GL, T_GL + 0.6)))
    FX.append(splash_col(1010, seg(t, T_NL, T_NL + 0.9), 380, 140))
    FX.append(ripple(1010, seg(t, T_NL + 0.2, T_NL + 1.2)))
    if T_GL <= t < T_GUP:
        FX.append(stars_ring(280, gy_ground(280, 0.75) - 110, t))
    # palm stop impact
    FX.append(impact(700 - NR * 0.75, 1150, seg(t, T_PALM, T_PALM + 0.22), "#ffe0f0"))
    FX.append(dust(770, ground_y(770) - 10, seg(t, T_NSIT, T_NSIT + 0.5), 0.8))
    FX.append(impact(770, ground_y(770) - 240, seg(t, T_SLAM, T_SLAM + 0.25)))
    FX.append(dust(770, ground_y(770) - 6, seg(t, T_SLAM, T_SLAM + 0.6), 1.2))
    # muffled thumps from inside bucket (little marks)
    if T_SLAM + 0.2 <= t < T_BRISE0:
        for j in range(2):
            ph = (t * 3 + j * 0.5) % 1
            FX.append(f'<path d="M{790 + (j*2-1)*150:.0f} {1230 - ph*40:.0f} l{(j*2-1)*30} -10 M{790 + (j*2-1)*150:.0f} {1260 - ph*40:.0f} l{(j*2-1)*34} 4" stroke="{OL}" stroke-width="7" stroke-linecap="round" opacity="{1-ph:.2f}"/>')
    FX.append(splash_col(1020, seg(t, T_BSPLASH, T_BSPLASH + 0.8), 300, 110))
    FX.append(f'<g transform="translate(770 {ny_ground(770) - 175:.0f}) scale(1.7)">{bulb(0, 0, seg(t, T_IDEA, T_IDEA + 0.6))}</g>')
    if T_PULL0 + 0.2 <= t < T_REL:
        FX.append(sweat(n["x"] + 70, n["y"] - 90, (t * 2.2) % 1))
        FX.append(sweat(n["x"] - 80, n["y"] - 70, (t * 2.2 + 0.5) % 1))
    # sleeping grumpo Z's
    if T_GSLEEP <= t < T_GWAKE:
        FX.append(zzz(g["x"] + 80, g["y"] - 70, t, 0.75))
    FX.append(impact(G_HAMX, ham_bottom(T_REL, G_HAMX), seg(t, T_REL, T_REL + 0.25), "#ffffff"))
    if T_REL <= t < T_APEX:
        FX.append(speed_lines(g["x"], g["y"] + 120, -80, 0.9))
    FX.append(symbol(g["x"], g["y"] - 180, "!", seg(t, T_GWAKE, T_GWAKE + 0.5)))
    FX.append(splash_col(1010, seg(t, T_GSPL, T_GSPL + 1.0), 760, 220))
    FX.append(ripple(1010, seg(t, T_GSPL + 0.3, T_GSPL + 1.4), 220))
    # fish spit
    if T_SPIT <= t < T_FPLOP:
        p = seg(t, T_SPIT, T_FPLOP)
        fx, fy = arc(p, (1005, SEA - 10), (1160, SEA + 10), 230)
        FX.append(fish(fx, fy, -60 + 400 * p, 0.75, math.sin(t * 30)))
        FX.append(f'<path d="M1030 {SEA-14} q40 -30 {60+80*p:.0f} -10" fill="none" stroke="#bff0ff" stroke-width="{12*(1-p):.1f}" stroke-linecap="round"/>')
    FX.append(splash_col(1160, seg(t, T_FPLOP, T_FPLOP + 0.5), 140, 60))
    if T_GSURF <= t < T_GSURF + 0.6:
        FX.append(ripple(995, seg(t, T_GSURF, T_GSURF + 0.6), 170))
    # nibbo Z's in hammock
    if T_NSLEEP <= t < T_UNTIE:
        FX.append(zzz(n["x"] + 70, n["y"] - 60, t, 0.65))
    # knot untie puff
    FX.append(dust(A[0], A[1], seg(t, T_UNTIE, T_UNTIE + 0.45), 0.6))
    if T_UNTIE <= t < T_HIT:
        cxs, cys = sack_center(t)
        FX.append(symbol(cxs, cys - 230, "!", seg(t, T_NWAKE, T_NWAKE + 0.5), "#ffb020"))
        if t >= T_LAUGH0:
            for j in range(3):
                ph = (t * 3 + j / 3) % 1
                ax = g["x"] + (j - 1) * 70
                FX.append(f'<path d="M{ax:.0f} {g["y"] - 140 - 60*ph:.0f} l{(j-1)*14:.0f} -26" stroke="#ffffff" stroke-width="9" stroke-linecap="round" opacity="{1-ph:.2f}"/>')
    if T_HIT <= t < T_HIT + 0.3:
        hx, hy = sack_local(T_HIT, 140, 0)
        FX.append(impact(hx, hy, seg(t, T_HIT, T_HIT + 0.3)))
    # fight sparks
    if T_FIGHT0 <= t < T_RIP0:
        for j in range(3):
            ph = (t * 3.1 + j / 3) % 1
            ang = j * 2.1 + t
            lx, ly = 150 * math.cos(ang), 80 * math.sin(ang) + 40
            wx, wy = sack_local(t, lx, ly)
            FX.append(impact(wx, wy, ph, "#fff6a8"))
    FX.append(impact(*sack_local(T_RIP, 0, 150), seg(t, T_RIP, T_RIP + 0.3), "#ffffff"))
    FX.append(dust(820, ground_y(820) - 10, seg(t, T_GDROP, T_GDROP + 0.6), 1.2))
    if T_GDROP + 0.1 <= t < T_SNAP + 0.3:
        FX.append(stars_ring(820, n["y"] - 110, t))
    # falling rag (after snap) / rag on sand / rag tug
    if T_SNAP <= t < T_RAGL:
        x, y, rot, p = falling_rag(t)
        FX.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">{rag_strip((-70, 0), (70, 0), t, 0)}</g>')
    elif T_RAGL <= t < T_TUG0:
        FX.append(rag_strip((605, 1385), (735, 1385), 0, 0) if t >= T_TUG0 - 0.25 else rag_strip((605, 1392), (735, 1392), 0, 0))
    elif T_TUG0 <= t < T_RIP2:
        l, r = rag_ends(t)
        FX.append(rag_strip(l, r, t, seg(t, T_TUG0, T_RIP2)))
    FX.append(symbol(g["x"] + 170, g["y"] - 40, "!", seg(t, T_EX2, T_EX2 + 0.5)))
    FX.append(symbol(n["x"] + 150, n["y"] - 110, "!", seg(t, T_EX2 + 0.04, T_EX2 + 0.5), "#ffb020"))
    FX.append(impact(672, 1318, seg(t, T_RIP2, T_RIP2 + 0.3), "#ffffff"))
    FX.append(splash_col(105, seg(t, T_SPL2, T_SPL2 + 0.9), 520, 160))
    FX.append(splash_col(975, seg(t, T_SPL2 + 0.03, T_SPL2 + 0.95), 560, 170))
    if t >= T_SINK0:
        FX.append(bubbles(g["x"], SEA - 10, t, 4, 1.6, 50))
        FX.append(bubbles(n["x"], SEA - 10, t + 0.4, 4, 1.6, 40))

    L += FX
    L.append(sea_front(t))
    # characters bobbing at the surface: draw upper half above the water overlay
    surf = []
    for who, st in (("g", g), ("n", n)):
        if st["under"] or st["insack"] or st.get("inbucket"):
            continue
        r = GR if who == "g" else NR
        if st["y"] + r * st["sy"] > SEA:
            cid = ctx.uid("aw")
            ctx.defs.append(f'<clipPath id="{cid}"><rect x="-800" y="-900" width="2700" height="{SEA + 900 + 4}"/></clipPath>')
            body = draw_grumpo(ctx, st, t, False) if who == "g" else draw_nibbo(ctx, st, t, False)
            surf.append(f'<g clip-path="url(#{cid})">{body}</g>')
    # bucket floating: top part above water
    if t >= T_BSPLASH:
        cid = ctx.uid("bw")
        ctx.defs.append(f'<clipPath id="{cid}"><rect x="-800" y="-900" width="2700" height="{SEA + 900 + 2}"/></clipPath>')
        surf.append(f'<g clip-path="url(#{cid})">{bucket(bxs[0], bxs[1], bxs[2], 0.62, False)}</g>')
    L += surf

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "1 hammock, 2 nappers:", "WHO GETS IT?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "wave", 0.25, 1.3)
    sfx(0.05, "tweet", 0.3, 1.2)
    sfx(T_SEE, "squeak", 0.6, 1.1)
    sfx(T_EX, "ding", 0.6, 1.2); sfx(T_EX + 0.05, "alert", 0.5, 1.1)
    sfx(T_JUMP0, "hop", 0.8, 0.9); sfx(T_JUMP0 + 0.02, "hop", 0.7, 1.3)
    sfx(T_JUMP0 + 0.05, "whoosh", 0.6)
    sfx(T_CLASH, "bonk", 1.2); sfx(T_CLASH + 0.02, "bonk", 0.8, 1.4)
    sfx(T_CLASH + 0.1, "tink", 0.5, 1.3)
    sfx(T_LAND, "creak", 0.9, 0.8); sfx(T_LAND + 0.02, "stretch", 0.8, 0.9)
    sfx(T_FLING, "boing", 1.1, 0.7); sfx(T_FLING + 0.03, "whoosh", 0.7, 0.9)
    sfx(T_GL, "thud", 1.1, 0.9); sfx(T_GL + 0.02, "crunch", 0.5, 0.7)
    sfx(T_NL, "splash", 0.9, 1.2)
    sfx(T_GUP, "grumble", 0.6, 1.1)
    for k in range(5):
        sfx(T_GRUN0 + k * 0.06, "tiptoe", 0.55, 0.9 + 0.05 * k)
    sfx(T_GHOP, "hop", 0.7, 0.8)
    sfx(T_GIN, "creak", 0.8, 0.9); sfx(T_GIN + 0.02, "boing", 0.5, 1.4)
    sfx(T_RELAX, "cool", 0.5)
    sfx(T_NSWIM0, "surf", 0.6, 1.3)
    sfx(T_NSWIM1 + 0.1, "splash_small", 0.6, 1.2)
    sfx(T_NOUT1 + 0.05, "shaker", 0.6, 1.3); sfx(T_NOUT1 + 0.1, "drip", 0.5)
    sfx(T_SHAKE1 + 0.05, "hop", 0.5, 1.4); sfx(T_SHAKE1 + 0.2, "hop", 0.5, 1.5)
    sfx(T_NJUMP, "hop", 0.6, 1.3)
    sfx(T_PALM, "slap", 1.0, 1.0); sfx(T_PALM + 0.03, "squish", 0.6, 1.3)
    sfx(T_PUSH, "whoosh", 0.5, 1.2)
    sfx(T_NSIT, "thud", 0.7, 1.3)
    sfx(T_GRAB, "click", 0.5, 0.8)
    sfx(T_LIFT, "whoosh", 0.6, 0.8)
    sfx(T_SLAM, "pan_bong", 1.1, 0.8); sfx(T_SLAM + 0.01, "thud", 0.7)
    for k in range(4):
        sfx(T_SLAM + 0.25 + k * 0.16, "box_knock", 0.6, 1.1 + 0.05 * k)
    sfx(T_SLAM + 0.55, "hop", 0.4, 1.2)
    sfx(T_GSLEEP, "snore", 0.8)
    sfx(T_GSLEEP + 1.1, "snore", 0.7, 0.95)
    sfx(T_BRISE0, "slide_up", 0.5, 1.2)
    sfx(T_BRISE1, "sneak", 0.4)
    sfx(T_TOSS, "whoosh", 0.7, 1.0)
    sfx(T_BSPLASH, "splash_small", 0.8, 0.9)
    sfx(T_IDEA, "ding", 0.8, 1.4)
    sfx(T_NHOP2, "tiptoe", 0.5, 1.2); sfx(T_NHOP2 + 0.1, "tiptoe", 0.5, 1.3)
    sfx(T_PULL0, "strain", 0.8, 1.2)
    sfx(T_PULL0 + 0.1, "stretch", 0.9, 0.8)
    sfx(T_PULL0 + 0.6, "stretch", 0.9, 0.7)
    sfx(T_PULL0 + 0.4, "snore", 0.6, 0.9)
    sfx(T_REL, "twang", 1.0, 0.8); sfx(T_REL + 0.02, "boing", 1.0, 0.6)
    sfx(T_REL + 0.05, "slide_up", 0.8, 0.9)
    sfx(T_REL + 0.22, "thud", 0.6, 1.4)
    sfx(T_REL + 0.4, "snore", 0.6, 1.1)
    sfx(T_REL + 0.55, "laugh", 0.5, 1.4)
    sfx(T_GWAKE, "gasp", 0.9); sfx(T_GWAKE + 0.03, "alert", 0.6, 0.9)
    sfx(T_GWAKE + 0.1, "slide_down", 0.9)
    sfx(T_NIN0, "hop", 0.6, 1.3)
    sfx(T_NIN, "creak", 0.6, 1.1); sfx(T_NIN + 0.02, "boing", 0.4, 1.6)
    sfx(T_GSPL, "wave", 1.0, 1.0); sfx(T_GSPL + 0.02, "splash", 1.0, 0.8)
    sfx(T_GSPL + 0.3, "bubbles", 0.6)
    sfx(T_NREL, "cool", 0.4, 1.2)
    sfx(T_GSURF, "splash_small", 0.7, 1.0)
    sfx(T_GSURF + 0.1, "drip", 0.5)
    sfx(T_SPIT, "spit", 1.0); sfx(T_SPIT + 0.02, "pop", 0.5, 0.8)
    sfx(T_FPLOP, "plop", 0.8, 1.2)
    sfx(T_SPIT + 0.35, "grumble", 0.9, 0.9)
    sfx(T_NSLEEP, "snore", 0.4, 1.6)
    for k in range(6):
        sfx(T_GOUT0 + k * 0.12, "splash_small", 0.25, 1.4 + 0.05 * k)
    for k in range(9):
        sfx(T_GOUT1 + k * 0.12, "tiptoe", 0.5, 1.0 + 0.04 * (k % 3))
    sfx(T_GOUT1 + 0.4, "sneak", 0.5)
    sfx(T_REACH, "creak", 0.5, 1.4)
    sfx(T_REACH + 0.2, "drag", 0.5, 1.3)
    sfx(T_UNTIE, "zip", 0.9, 0.9); sfx(T_UNTIE + 0.02, "snap", 0.6, 1.2)
    sfx(T_UNTIE + 0.1, "whoosh", 0.8, 0.7)
    sfx(T_NWAKE, "gasp", 0.6, 1.4)
    sfx(T_LAUGH0, "laugh", 1.0, 0.85)
    sfx(14.8, "whoosh", 0.5, 0.8)
    sfx(T_HIT - 0.15, "whoosh", 0.8, 0.7)
    sfx(T_HIT, "bonk", 1.3, 0.7); sfx(T_HIT + 0.02, "thud", 0.8, 0.9)
    sfx(T_HIT + 0.06, "creak", 0.7, 0.8)
    for k in range(9):
        nm = ["slap", "bonk", "squeak", "slap", "thud"][k % 5]
        sfx(T_FIGHT0 + k * 0.19, nm, 0.55, 0.9 + 0.12 * (k % 3))
    sfx(T_FIGHT0 + 0.5, "grumble", 0.6, 1.0)
    sfx(16.3, "creak", 0.5, 0.9)
    sfx(T_RIP0, "rip", 1.0, 0.8); sfx(T_RIP0 + 0.25, "rip", 1.0, 0.7)
    sfx(T_RIP, "gasp", 0.7, 1.2)
    sfx(T_GDROP, "thud", 1.2, 0.8)
    sfx(T_NDROP, "boing", 0.8, 1.3)
    sfx(T_SNAP, "snap", 0.8, 1.3)
    sfx(T_SNAP + 0.1, "flutter", 0.7)
    sfx(T_EX2, "ding", 0.6, 1.1); sfx(T_EX2 + 0.04, "alert", 0.5, 1.2)
    sfx(T_NOFF0, "hop", 0.6, 1.3)
    sfx(T_NOFF1, "thud", 0.4, 1.5)
    sfx(T_TUG0, "stretch", 1.0, 0.9); sfx(T_TUG0 + 0.45, "stretch", 1.0, 0.8)
    sfx(T_TUG0 + 0.1, "strain", 0.7, 1.0)
    sfx(T_RIP2, "rip", 1.2, 0.6); sfx(T_RIP2 + 0.02, "twang", 0.6, 1.0)
    sfx(T_RIP2 + 0.05, "whoosh", 0.8, 0.8)
    sfx(T_SPL2, "splash", 1.0, 1.1); sfx(T_SPL2 + 0.03, "splash", 1.0, 0.85)
    sfx(T_POP, "pop", 0.6, 0.9); sfx(T_POP + 0.06, "pop", 0.6, 1.3)
    sfx(T_POP + 0.15, "drip", 0.5)
    sfx(T_POP + 0.4, "grumble", 0.8, 0.9)
    sfx(T_SINK0, "bubbles", 0.9, 1.0)
    sfx(T_SINK0 + 0.25, "bubbles", 0.7, 1.3)


if __name__ == "__main__":
    import json
    build_sfx()
    print(len(EV), "events")
