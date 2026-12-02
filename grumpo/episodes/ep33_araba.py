"""Grumpo & Nibbo — Episode 33: Only 1 Car Charger… Part 2 (road trip, 60 fps).

Sequel to the hit #21 (Only 1 Outlet). Camera sits on the dashboard looking back at the two front seats of a car
on a highway (rear window shows the road running away, side windows stream past). Grumpo drives; his GPS phone sits
in a dash mount, plugged into the ONE USB port in the middle of the dashboard. Nibbo's phone is red-low.
The audience can see a SECOND little USB port down by Nibbo's glove box (it twinkles now and then) — the
characters never notice it (structure I: the viewer knows something they don't).
  0. Nibbo reaches for the port — Grumpo, eyes on the road, slaps his hand away without looking.
  1. Nibbo yanks Grumpo's plug and plugs in his own. Grumpo lets go of the WHEEL with both hands to yank it back
     -> the car swerves (tyre squeal, horn), Nibbo is flung and squished against his door, slides down it.
     Grumpo plugs himself back in, smug.
  2. TUNNEL: darkness, only eyes + phone screens; a wild fight heard in the dark, lamp flashes give glimpses.
     Out of the tunnel both sit smug... their two plugs are jammed tip-to-tip into EACH OTHER. The port is empty.
     Both lunge for it — heads bonk.
  3. POTHOLE: both hit the roof; Nibbo slips down behind the dash, face to face with the hidden 2nd port. Plugs in,
     pops up charging. Grumpo double-takes, Nibbo covers the port and whistles. Grumpo leans over to look —
     2nd pothole: his own plug pops out and lands in his soda. He fishes it out, plugs it in dripping -> ZAP,
     sparks, soot, smoking port. Nibbo hits 100% and winks.
Ending: Nibbo wins. No counter. Hook: "Part 2: Only 1" / "CAR CHARGER!".
"""
import math, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 18.7
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"
GC_COL, NC_COL = "#b48cff", "#ffd84a"

G0 = (350.0, 1170.0)        # grumpo seated
N0 = (730.0, 1180.0)        # nibbo seated
DASH = 1330                 # dashboard top edge
WC, WR = (345.0, 1448.0), 135.0   # steering wheel
PORT = (540, 1410)          # main USB slot centre
PLUG_IN = (540.0, 1374.0)   # plug centre when inserted (rot 180)
HPORT = (812, 1422)         # hidden USB slot
HPLUG_IN = (812.0, 1386.0)
MOUNT = (540.0, 1290.0)     # grumpo's GPS phone in the dash mount
MPH_S = 0.8
CUP = (672.0, 1344.0)       # soda cup (bottom centre)
DOOR_R = 962                # right door trim (nibbo squish plane)
DANG_G = (497.0, 1408.0)    # grumpo's plug dangling from the mount phone

# ---- times
T_SLAP = 0.45
T_TW = [1.25, 4.9, 11.95]
T_GRAB1 = 1.6
T_YANK1 = 1.85
T_NPLUG1 = 2.1
T_GSEE = 2.3
T_GREACH0, T_GREACH1 = 2.6, 2.92
T_YANK2 = 2.95
T_SW0, T_SW1 = 3.08, 4.35
T_SQUISH = 3.36
T_SLD0, T_SLD1 = 3.6, 4.25
T_PEEL0, T_PEEL1 = 4.38, 4.78
T_GRE0, T_GRE1 = 4.3, 4.62
T_TUN0, T_TUN1 = 5.85, 6.15
T_FIGHT0, T_FIGHT1 = 6.5, 8.75
T_OUT0, T_OUT1 = 8.95, 9.25
T_BEEP = 9.95
T_Q = 10.15
T_LOOKPLUG = 10.3
T_LOOKPORT = 10.75
T_LUNGE0, T_BONK = 11.0, 11.28
T_BACK1 = 11.68
T_POT1 = 12.3
T_ROOF = 12.5
T_LAND = 12.85
T_SEE = 13.0
T_HPLUG = 13.32
T_POP0, T_POP1 = 13.38, 13.75
T_GPLUG2 = 13.55
T_GLANCE = 14.05
T_DOUBLE = 14.25
T_COVER0, T_COVER1 = 14.5, 14.72
T_LEAN0, T_LEAN1 = 14.85, 15.25
T_POT2 = 15.35
T_CUP = 15.68
T_FISH0, T_FISH1, T_FISH2 = 15.85, 16.1, 16.38
T_ZAP = 16.55
T_SOOT = 16.9
T_FULL = 16.95
T_WINK = 17.45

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
    """keyframes [(t, (a, b, ...)), ...] with smoothstep easing."""
    if t <= K[0][0]:
        return K[0][1]
    for (t0, v0), (t1, v1) in zip(K, K[1:]):
        if t <= t1:
            p = eio(seg(t, t0, t1))
            return tuple(lerp(a, b, p) for a, b in zip(v0, v1))
    return K[-1][1]


def arm(x0, y0, x1, y1, col, w=12, sag=20):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag
    return f'<path d="M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


def hand(x, y, fill, stroke, r=15):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="5"/>'


def rotp(dx, dy, rot):
    a = math.radians(rot)
    return dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)


def catmull(pts, n=10):
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            u = k / n
            u2, u3 = u * u, u * u * u
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * u + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * u2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * u3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * u + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * u2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * u3)
            out.append((x, y))
    out.append(pts[-1])
    return out


def cable_svg(samples, col, w=8):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in samples)
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="{w+7}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


def cable(a, b, col, sag=40, side=0.0):
    mid = ((a[0] + b[0]) / 2 + side, max(a[1], b[1]) + sag)
    return cable_svg(catmull([a, mid, b]), col)


# ---------------------------------------------------------------- props
def usb(x, y, rot, col, s=1.0):
    """USB plug; metal tip points local -y; cable exits local +y. returns svg, exit point."""
    svg = (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
           f'<rect x="-12" y="-42" width="24" height="20" rx="2" fill="#d8dde6" stroke="{OL}" stroke-width="4"/>'
           f'<rect x="-6" y="-37" width="4" height="5" fill="{OL}"/><rect x="2" y="-37" width="4" height="5" fill="{OL}"/>'
           f'<rect x="-17" y="-24" width="34" height="42" rx="8" fill="#f4f2f8" stroke="{OL}" stroke-width="5"/>'
           f'<rect x="-17" y="4" width="34" height="8" fill="{col}" stroke="{OL}" stroke-width="3"/>'
           f'<path d="M-9 -16 v12" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.9"/>'
           f'<path d="M-5 18 h10 l-2 9 h-6z" fill="#e0dde8" stroke="{OL}" stroke-width="3"/></g>')
    ex, ey = rotp(0, 27 * s, rot)
    return svg, (x + ex, y + ey)


def phone(x, y, rot=0.0, state="on", t=0.0, s=1.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">',
         f'<rect x="-34" y="-60" width="68" height="120" rx="13" fill="#2b2a3c" stroke="{OL}" stroke-width="6"/>']
    if state == "dead":
        o.append('<rect x="-28" y="-52" width="56" height="102" rx="7" fill="#0b0b12"/>'
                 '<path d="M-20 -40 L4 -48 L-20 20Z" fill="#ffffff" opacity="0.08"/>')
    elif state == "map":
        sh = (t * 18) % 40
        o.append('<rect x="-28" y="-52" width="56" height="102" rx="7" fill="#bfe8a8"/>'
                 f'<g opacity="0.9"><path d="M-28 {-30+sh:.0f} h56 M-28 {10+sh:.0f} h56 M-28 {50+sh-80:.0f} h56" stroke="#ffffff" stroke-width="6"/>'
                 '<path d="M-14 -52 v102 M16 -52 v102" stroke="#ffffff" stroke-width="5"/></g>'
                 '<rect x="-28" y="20" width="56" height="30" fill="#8fd0f0" opacity="0.7"/>'
                 '<path d="M0 50 V-10 Q0 -26 16 -30 V-52" fill="none" stroke="#2f7ae0" stroke-width="9" stroke-linecap="round"/>'
                 f'<path d="M0 34 l-11 12 h22z" fill="#ff5a4a" stroke="{OL}" stroke-width="2.5"/>'
                 '<path d="M-24 -50 L-10 -50 L-24 -20Z" fill="#ffffff" opacity="0.35"/>')
    else:
        o.append('<rect x="-28" y="-52" width="56" height="102" rx="7" fill="#7fd0ff"/>'
                 '<rect x="-28" y="-52" width="56" height="16" fill="#ffffff" opacity="0.5"/>'
                 f'<rect x="-22" y="-30" width="44" height="34" rx="5" fill="#ff7aa8" stroke="{OL}" stroke-width="2.5"/>'
                 '<path d="M-6 -22 l12 9 l-12 9z" fill="#ffffff"/>'
                 '<rect x="-22" y="12" width="44" height="7" rx="3" fill="#ffffff" opacity="0.8"/>'
                 '<rect x="-22" y="24" width="30" height="7" rx="3" fill="#ffffff" opacity="0.6"/>'
                 '<path d="M-24 -50 L-10 -50 L-24 -20Z" fill="#ffffff" opacity="0.35"/>')
    o.append('<rect x="-9" y="52" width="18" height="4" rx="2" fill="#111"/></g>')
    px, py = rotp(0, 60 * s, rot)
    return "".join(o), (x + px, y + py)


def screen_glow(x, y, s, state):
    col = "#bfe8a8" if state == "map" else "#9fdcff"
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{90*s:.0f}" ry="{110*s:.0f}" fill="{col}" opacity="0.22"/>'
            f'<rect x="{x-28*s:.1f}" y="{y-52*s:.1f}" width="{56*s:.1f}" height="{102*s:.1f}" rx="{7*s:.1f}" fill="{col}" opacity="0.9"/>')


def battery(x, y, lvl, charging, t, vis=1.0, sparkle=0.0, s=1.0, bad=False):
    if vis <= 0.01:
        return ""
    sc = s * vis
    col = "#ff3b3b" if lvl < 0.15 else ("#ffc21a" if lvl < 0.45 else "#4fd65a")
    blink = 1.0
    if lvl < 0.15 and not charging:
        blink = 0.35 + 0.65 * (0.5 + 0.5 * math.copysign(1, math.sin(t * 9)))
    fw = max(6, 104 * lvl)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f})">',
         f'<ellipse cx="0" cy="0" rx="104" ry="66" fill="#ffffff" stroke="{OL}" stroke-width="7"/>',
         f'<path d="M-26 58 L-38 92 L4 62" fill="#ffffff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>',
         '<ellipse cx="0" cy="0" rx="100" ry="62" fill="#ffffff"/>',
         f'<rect x="-66" y="-32" width="120" height="64" rx="12" fill="#efeef4" stroke="{OL}" stroke-width="7"/>',
         f'<rect x="56" y="-14" width="14" height="28" rx="4" fill="{OL}"/>',
         f'<rect x="-58" y="-24" width="{fw:.1f}" height="48" rx="7" fill="{col}" opacity="{blink:.2f}"/>']
    if charging:
        pul = 1 + 0.12 * math.sin(t * 10)
        o.append(f'<g transform="scale({pul:.3f})"><path d="M6 -40 L-20 6 L-2 6 L-10 40 L22 -8 L2 -8 L12 -40Z" fill="#fff36a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')
    if bad:
        o.append(f'<path d="M-34 -30 L34 30 M34 -30 L-34 30" stroke="#ff3b3b" stroke-width="16" stroke-linecap="round"/>'
                 f'<path d="M-34 -30 L34 30 M34 -30 L-34 30" stroke="{OL}" stroke-width="4" stroke-linecap="round" opacity="0.4"/>')
    if sparkle > 0:
        for k in range(8):
            a = math.radians(k * 45 + 10)
            r0, r1 = 110 + 20 * sparkle, 140 + 40 * sparkle
            o.append(f'<path d="M{r0*math.cos(a):.0f} {r0*math.sin(a)*0.7:.0f} L{r1*math.cos(a):.0f} {r1*math.sin(a)*0.7:.0f}" stroke="#ffe24a" stroke-width="9" stroke-linecap="round" opacity="{1-sparkle:.2f}"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- the car
def outside_rear(t, tk, shift):
    """what the rear window shows: the road running away (or the tunnel)."""
    o = []
    vp = (540 + shift * 0.4, 985)
    if tk < 0.5:
        o.append('<rect x="150" y="840" width="780" height="260" fill="url(#rsky)"/>')
        o.append(f'<circle cx="{770+shift*0.2:.0f}" cy="920" r="60" fill="#fff6c8" opacity="0.5"/><circle cx="{770+shift*0.2:.0f}" cy="920" r="30" fill="#fffbe6"/>')
        for k, (cx, cy, s) in enumerate([(300, 905, 0.5), (640, 890, 0.4)]):
            x = cx + ((t * 6 + k * 90) % 60) + shift * 0.3
            o.append(f'<g fill="#ffffff" opacity="0.95"><circle cx="{x-30*s*2:.0f}" cy="{cy}" r="{26*s*2:.0f}"/><circle cx="{x:.0f}" cy="{cy-14*s*2:.0f}" r="{32*s*2:.0f}"/><circle cx="{x+34*s*2:.0f}" cy="{cy}" r="{24*s*2:.0f}"/></g>')
        o.append(f'<path d="M150 {vp[1]+6} Q 260 950 380 975 Q 470 945 560 978 Q 680 940 800 972 Q 880 955 930 975 V1100 H150Z" fill="#9fd3a8"/>')
        o.append(f'<path d="M150 {vp[1]+10} H930 V1100 H150Z" fill="#7cc06a"/>')
        # road
        o.append(f'<path d="M{vp[0]-10:.0f} {vp[1]} L{vp[0]+10:.0f} {vp[1]} L{vp[0]+330:.0f} 1100 L{vp[0]-330:.0f} 1100Z" fill="#6b6a78"/>')
        o.append(f'<path d="M{vp[0]-10:.0f} {vp[1]} L{vp[0]-330:.0f} 1100 M{vp[0]+10:.0f} {vp[1]} L{vp[0]+330:.0f} 1100" stroke="#f4f0e0" stroke-width="5"/>')
        for k in range(6):
            s = ((k + t * 1.8) % 6) / 6.0          # 0 near, 1 far (moving away)
            n = (1 - s) ** 2
            y = vp[1] + 115 * n
            h = 4 + 26 * n
            w = 2 + 10 * n
            o.append(f'<rect x="{vp[0]-w/2:.1f}" y="{y-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#ffd84a"/>')
            # roadside posts
            for sd in (-1, 1):
                px = vp[0] + sd * (20 + 380 * n)
                ph = 6 + 70 * n
                o.append(f'<rect x="{px-2-3*n:.1f}" y="{y-ph:.1f}" width="{4+6*n:.1f}" height="{ph:.1f}" fill="#f4f0e0" stroke="{OL}" stroke-width="{1+2*n:.1f}"/>'
                         f'<rect x="{px-2-3*n:.1f}" y="{y-ph:.1f}" width="{4+6*n:.1f}" height="{ph*0.2:.1f}" fill="#ff5a4a"/>')
        # a little car far behind
        o.append(f'<g transform="translate({vp[0]+40:.0f} 1010)"><rect x="-26" y="-14" width="52" height="20" rx="7" fill="#3ac0ff" stroke="{OL}" stroke-width="3"/>'
                 f'<rect x="-16" y="-24" width="32" height="14" rx="5" fill="#bfe8ff" stroke="{OL}" stroke-width="3"/>'
                 '<circle cx="-14" cy="-4" r="4" fill="#fff6a8"/><circle cx="14" cy="-4" r="4" fill="#fff6a8"/></g>')
    else:
        o.append('<rect x="150" y="840" width="780" height="260" fill="#2c2838"/>')
        for k in range(6):
            s = ((k + t * 2.4) % 6) / 6.0
            n = (1 - s) ** 2
            r = 30 + 420 * n
            o.append(f'<path d="M{vp[0]-r:.0f} 1100 V{vp[1]+20-r*0.25:.0f} Q {vp[0]-r:.0f} {vp[1]-r*0.6:.0f} {vp[0]:.0f} {vp[1]-r*0.6:.0f} Q {vp[0]+r:.0f} {vp[1]-r*0.6:.0f} {vp[0]+r:.0f} {vp[1]+20-r*0.25:.0f} V1100" fill="none" stroke="#3e394e" stroke-width="{2+10*n:.0f}"/>')
            o.append(f'<circle cx="{vp[0]-r*0.75:.0f}" cy="{vp[1]-r*0.38:.0f}" r="{2+9*n:.0f}" fill="#ffb03a"/><circle cx="{vp[0]+r*0.75:.0f}" cy="{vp[1]-r*0.38:.0f}" r="{2+9*n:.0f}" fill="#ffb03a"/>')
        o.append(f'<path d="M{vp[0]-8:.0f} {vp[1]+10} L{vp[0]+8:.0f} {vp[1]+10} L{vp[0]+300:.0f} 1100 L{vp[0]-300:.0f} 1100Z" fill="#45404f"/>')
    return "".join(o)


def side_window(t, tk, side, shift):
    """side window glass with scenery streaming past."""
    o = []
    if side < 0:
        pts = "-300,880 168,872 196,1180 -300,1230"
        x0, x1 = -300, 200
    else:
        pts = "912,872 1380,880 1380,1230 884,1180"
        x0, x1 = 880, 1380
    cid = f"sw{'l' if side < 0 else 'r'}"
    o.append(f'<defs><clipPath id="{cid}"><polygon points="{pts}"/></clipPath></defs>')
    g = []
    if tk < 0.5:
        g.append(f'<rect x="{x0}" y="860" width="{x1-x0}" height="400" fill="url(#rsky)"/>')
        g.append(f'<rect x="{x0}" y="1080" width="{x1-x0}" height="200" fill="#7cc06a"/>')
        for k in range(5):
            u = ((k * 0.2 + t * 1.3) % 1.0)
            x = (lerp(200, -300, u) if side < 0 else lerp(880, 1380, u)) + shift
            g.append(f'<rect x="{x-7:.0f}" y="1030" width="14" height="70" fill="#8a5a3a"/>'
                     f'<circle cx="{x:.0f}" cy="1010" r="52" fill="#5aa957" stroke="{OL}" stroke-width="4"/><circle cx="{x-14:.0f}" cy="990" r="18" fill="#79c46d"/>')
        for k in range(4):
            y = 930 + k * 60
            off = ((t * 900 + k * 170) % 600)
            xx = (200 - off) if side < 0 else (880 + off)
            g.append(f'<path d="M{xx:.0f} {y} h{-90*side:.0f}" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.45"/>')
    else:
        g.append(f'<rect x="{x0}" y="860" width="{x1-x0}" height="400" fill="#2a2636"/>')
        off = (t * 1400) % 300
        for k in range(3):
            xx = (200 - off - k * 300) if side < 0 else (880 + off + k * 300)
            g.append(f'<path d="M{xx:.0f} 950 h{-120*side:.0f}" stroke="#ffb03a" stroke-width="10" stroke-linecap="round" opacity="0.85"/>')
    o.append(f'<g clip-path="url(#{cid})">{"".join(g)}</g>')
    o.append(f'<polygon points="{pts}" fill="#ffffff" opacity="0.08"/>'
             f'<polygon points="{pts}" fill="none" stroke="{OL}" stroke-width="7"/>')
    return "".join(o)


def car_back(t, tk, shift):
    o = []
    # roof / headliner
    o.append('<rect x="-400" y="300" width="1900" height="600" fill="#d9d2c6"/>')
    for x in range(-380, 1500, 120):
        o.append(f'<path d="M{x} 300 V860" stroke="#cec6b8" stroke-width="6"/>')
    o.append('<rect x="460" y="826" width="160" height="34" rx="14" fill="#f4efe6" stroke="#221c2e" stroke-width="5"/>'
             '<rect x="478" y="834" width="124" height="16" rx="8" fill="#fff6c8"/>')
    # rear window
    o.append('<defs><clipPath id="rwin"><path d="M190 1072 L214 900 Q 220 878 246 878 H834 Q 860 878 866 900 L890 1072Z"/></clipPath></defs>')
    o.append(f'<g clip-path="url(#rwin)">{outside_rear(t, tk, shift)}</g>')
    o.append('<path d="M190 1072 L214 900 Q 220 878 246 878 H834 Q 860 878 866 900 L890 1072Z" fill="#ffffff" opacity="0.07"/>'
             f'<path d="M190 1072 L214 900 Q 220 878 246 878 H834 Q 860 878 866 900 L890 1072Z" fill="none" stroke="{OL}" stroke-width="8"/>'
             '<path d="M246 1060 L300 900 M300 1060 L330 960" stroke="#ffffff" stroke-width="10" opacity="0.18" stroke-linecap="round"/>')
    # c-pillars
    o.append(f'<path d="M190 1072 L214 900 Q 220 878 246 878 L196 860 L150 1090Z" fill="#cfc7ba" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M890 1072 L866 900 Q 860 878 834 878 L884 860 L930 1090Z" fill="#cfc7ba" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    # rear seat
    o.append(f'<path d="M140 1068 H940 V1400 H140Z" fill="#2a5260" stroke="{OL}" stroke-width="6"/>')
    for x in (300, 540, 780):
        o.append(f'<rect x="{x-110}" y="1084" width="220" height="300" rx="34" fill="#336171" stroke="#244854" stroke-width="5"/>')
    # side windows + doors
    o.append(side_window(t, tk, -1, shift))
    o.append(side_window(t, tk, 1, shift))
    o.append(f'<path d="M-300 1230 L196 1180 L210 1500 L-300 1500Z" fill="#2f5d6b" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M1380 1230 L884 1180 L{DOOR_R} 1190 L{DOOR_R+8} 1500 L1380 1500Z" fill="#2f5d6b" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{DOOR_R} 1190 L{DOOR_R+8} 1500" stroke="#3f7584" stroke-width="10"/>'
             f'<rect x="120" y="1250" width="56" height="18" rx="8" fill="#c9d3dc" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{DOOR_R+14}" y="1250" width="56" height="18" rx="8" fill="#c9d3dc" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def seat(cx, top):
    return (f'<rect x="{cx-70}" y="{top-92}" width="140" height="96" rx="34" fill="#e0703a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{cx-50}" y="{top-80}" width="100" height="18" rx="9" fill="#f08a52"/>'
            f'<rect x="{cx-22}" y="{top-6}" width="12" height="22" fill="#9aa3ad" stroke="{OL}" stroke-width="3"/><rect x="{cx+10}" y="{top-6}" width="12" height="22" fill="#9aa3ad" stroke="{OL}" stroke-width="3"/>'
            f'<path d="M{cx-140} {DASH+60} V{top+70} Q {cx-140} {top+10} {cx-80} {top+10} H{cx+80} Q {cx+140} {top+10} {cx+140} {top+70} V{DASH+60}Z" fill="#e0703a" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M{cx-108} {DASH+60} V{top+80} Q {cx-108} {top+40} {cx-70} {top+40} H{cx+70} Q {cx+108} {top+40} {cx+108} {top+80} V{DASH+60}" fill="#c85a2a" opacity="0.55"/>'
            f'<path d="M{cx-60} {top+60} V{DASH} M{cx+60} {top+60} V{DASH}" stroke="#b44e22" stroke-width="5" stroke-dasharray="10 9"/>')


def port_svg(x, y, glow, t, hidden=False, dead=0.0):
    o = []
    w, h = (64, 50) if hidden else (84, 58)
    o.append(f'<rect x="{x-w/2}" y="{y-14}" width="{w}" height="{h}" rx="10" fill="#26242f" stroke="{OL}" stroke-width="5"/>')
    if glow > 0 and dead < 0.5:
        pul = 0.6 + 0.4 * math.sin(t * 5 + x)
        o.append(f'<rect x="{x-22}" y="{y-9}" width="44" height="18" rx="5" fill="none" stroke="#5ff0ff" stroke-width="6" opacity="{glow*pul:.2f}"/>')
    o.append(f'<rect x="{x-16}" y="{y-6}" width="32" height="12" rx="3" fill="#0c0b12" stroke="#7a7890" stroke-width="2"/>'
             f'<rect x="{x-10}" y="{y-5}" width="20" height="4" fill="#9aa0b0"/>')
    ic = "#5ff0ff" if dead < 0.5 else "#5a5868"
    s = 0.7 if hidden else 1.0
    o.append(f'<g transform="translate({x} {y+24}) scale({s})"><path d="M3 -10 L-7 2 L-1 2 L-4 11 L7 -2 L1 -2Z" fill="{ic}"/></g>')
    if dead > 0:
        o.append(f'<rect x="{x-w/2}" y="{y-14}" width="{w}" height="{h}" rx="10" fill="#111" opacity="{0.35*dead:.2f}"/>'
                 f'<path d="M{x-30} {y-10} q10 14 4 30 M{x+20} {y-12} q-8 16 6 32" stroke="#111" stroke-width="5" opacity="{0.6*dead:.2f}" fill="none"/>')
    return "".join(o)


def dashboard(t, dead=0.0):
    o = []
    o.append(f'<path d="M-400 {DASH+20} Q -300 {DASH-6} 0 {DASH-10} H1080 Q 1380 {DASH-6} 1480 {DASH+20} V2300 H-400Z" fill="#3b3948" stroke="{OL}" stroke-width="8"/>')
    o.append(f'<path d="M-380 {DASH+12} Q -300 {DASH+2} 0 {DASH-1} H1080 Q 1360 {DASH+2} 1460 {DASH+12}" fill="none" stroke="#5a5770" stroke-width="12" stroke-linecap="round"/>')
    o.append(f'<rect x="-400" y="{DASH+150}" width="1900" height="12" fill="#2f2d3a"/>')
    # vents
    for vx in (170, 905):
        o.append(f'<rect x="{vx-48}" y="{DASH+40}" width="96" height="52" rx="12" fill="#26242f" stroke="{OL}" stroke-width="5"/>')
        for k in range(4):
            o.append(f'<path d="M{vx-38} {DASH+52+k*10} h76" stroke="#55526a" stroke-width="4"/>')
    # centre console + main port
    o.append(f'<rect x="458" y="{DASH+40}" width="164" height="190" rx="18" fill="#302e3b" stroke="{OL}" stroke-width="6"/>')
    o.append(port_svg(PORT[0], PORT[1], 1.0, t, dead=dead))
    for k, c in enumerate(("#ff6a52", "#5fd36a", "#3ac0ff")):
        o.append(f'<circle cx="{500+k*40}" cy="{DASH+180}" r="11" fill="{c}" stroke="{OL}" stroke-width="4"/>')
    # glove box + hidden port
    o.append(f'<rect x="690" y="{DASH+150}" width="300" height="150" rx="20" fill="#34323f" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="800" y="{DASH+200}" width="80" height="20" rx="8" fill="#55526a" stroke="{OL}" stroke-width="4"/>')
    o.append(port_svg(HPORT[0], HPORT[1], 0.75, t, hidden=True))
    return "".join(o)


def wheel(wa):
    cx, cy = WC
    o = [f'<rect x="{cx-26}" y="{cy}" width="52" height="400" fill="#2c2a36" stroke="{OL}" stroke-width="6"/>',
         f'<g transform="translate({cx} {cy}) rotate({wa:.1f})">',
         f'<path d="M-{WR-10} 0 H{WR-10} M0 0 V{WR-10}" stroke="{OL}" stroke-width="36" stroke-linecap="round"/>',
         f'<path d="M-{WR-10} 0 H{WR-10} M0 0 V{WR-10}" stroke="#4a4758" stroke-width="24" stroke-linecap="round"/>',
         f'<circle r="{WR}" fill="none" stroke="{OL}" stroke-width="38"/>',
         f'<circle r="{WR}" fill="none" stroke="#3a3846" stroke-width="26"/>',
         f'<path d="M{-WR*0.7:.0f} {-WR*0.7:.0f} A {WR} {WR} 0 0 1 {WR*0.7:.0f} {-WR*0.7:.0f}" fill="none" stroke="#6a6680" stroke-width="7" stroke-linecap="round"/>',
         f'<circle r="48" fill="#2c2a36" stroke="{OL}" stroke-width="6"/><circle r="20" fill="#6a6680" stroke="{OL}" stroke-width="4"/>',
         '</g>']
    return "".join(o)


def wheel_hand(wa, ang):
    a = math.radians(ang + wa)
    return WC[0] + WR * math.cos(a), WC[1] + WR * math.sin(a)


def soda(x, y, t, fizz=0.0):
    o = [f'<ellipse cx="{x}" cy="{y}" rx="40" ry="12" fill="#26242f" stroke="{OL}" stroke-width="5"/>',
         f'<path d="M{x-30} {y-78} h60 l-6 80 h-48z" fill="#ff5a6e" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>',
         f'<path d="M{x-30} {y-54} h60 l-1 14 h-58z" fill="#ffffff"/>',
         f'<ellipse cx="{x}" cy="{y-80}" rx="33" ry="9" fill="#f4f2f8" stroke="{OL}" stroke-width="5"/>',
         f'<path d="M{x+6} {y-82} L{x+16} {y-140} h14" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="M{x+6} {y-82} L{x+16} {y-140} h14" fill="none" stroke="#ffd23a" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
         f'<path d="M{x-20} {y-70} v54" stroke="#ffffff" stroke-width="6" opacity="0.4" stroke-linecap="round"/>']
    if fizz > 0:
        for k in range(9):
            p = ((t * 2.2 + k * 0.37) % 1)
            bx = x - 24 + (k * 13) % 48 + 6 * math.sin(t * 12 + k)
            by = y - 86 - 90 * p
            o.append(f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{4+5*(1-p):.1f}" fill="#ffffff" stroke="#c84a8a" stroke-width="2" opacity="{fizz*(1-p):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- faces
def grumpo_extra(x, y, s, rot, sx, sy, kind, t, red=0.0):
    ink = mix_hex(INK, "#3a0505", red)
    base = mix_hex("#9466e0", "#ff6a52", red)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    if kind == "flat":
        o.append(f'<path d="M-72 -28 Q -44 -22 -16 -16 M72 -28 Q 44 -22 16 -16" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-26 74 h52" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "twitch":
        tw = 6 * math.sin(t * 60)
        o.append(f'<path d="M-80 -40 L -20 {-6+tw:.1f} M80 -40 L 20 -6" fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="round"/>'
                 f'<path d="M-40 70 q10 -10 20 0 q10 10 20 0 q10 -10 20 0 q10 10 20 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "dizzy":
        sp = t * 600
        for ex_ in (-38, 38):
            o.append(f'<ellipse cx="{ex_}" cy="16" rx="21" ry="23" fill="#ffffff" stroke="{OL}" stroke-width="3"/>'
                     f'<g transform="translate({ex_} 16) rotate({sp:.0f})"><path d="M0 0 m-3 0 a3 3 0 1 1 6 0 a7 7 0 1 1 -14 0 a11 11 0 1 1 22 0" fill="none" stroke="{ink}" stroke-width="4.5" stroke-linecap="round"/></g>')
        o.append(f'<path d="M-72 -30 Q -44 -38 -16 -28 M72 -30 Q 44 -38 16 -28" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-24 72 q8 -8 16 0 t16 0 t16 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "zap":
        o.append(f'<path d="M-76 -54 L -16 -26 M76 -54 L 16 -26" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<rect x="-48" y="54" width="96" height="40" rx="14" fill="#ffffff" stroke="{ink}" stroke-width="8"/>'
                 f'<path d="M-44 74 h88 M-16 56 v36 M16 56 v36" stroke="{ink}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def soot(x, y, s, rot, sx, sy, k):
    if k <= 0:
        return ""
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})" opacity="{k:.2f}">']
    for (dx, dy, rx, ry) in [(-70, -60, 34, 22), (60, -76, 30, 18), (84, 40, 22, 16), (-92, 50, 20, 14), (0, -104, 26, 14)]:
        o.append(f'<ellipse cx="{dx}" cy="{dy}" rx="{rx}" ry="{ry}" fill="#2a2430" opacity="0.75"/>')
    # frazzled tuft on top
    o.append(f'<path d="M-30 -124 l-14 -40 l20 18 l6 -44 l14 40 l14 -36 l4 46 l22 -22 l-14 42" fill="#2a2430" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def nib_face(x, y, r, rot, sx, sy, kind, look=(0, 0)):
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
    elif kind == "sad":
        o.append(eyes + cheeks + f'<path d="M-24 -16 l12 -5 M24 -16 l-12 -5" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-8 18 q8 -7 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "smug":
        o.append(cheeks + f'<path d="M-21 -4 h14 M7 -4 h14" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-21 -10 q7 -4 14 0 M7 -10 q7 -4 14 0" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round"/>'
                 f'<path d="M-8 12 q10 6 18 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wink":
        o.append(cheeks + f'<ellipse cx="-14" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="-12" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -3 q7 -8 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-10 10 q10 12 20 0" fill="#7a2a1a" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>')
    elif kind == "whistle":
        o.append(eyes + cheeks + f'<ellipse cx="6" cy="15" rx="5" ry="6" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>'
                 f'<path d="M-22 -20 q6 -5 12 0 M10 -20 q6 -5 12 0" fill="none" stroke="{d}" stroke-width="3" stroke-linecap="round"/>')
    elif kind == "squish":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
                 f'<path d="M-10 16 q10 -8 20 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def eyes_dark(g, n):
    """glowing eyes for the tunnel darkness."""
    o = []
    gx, gy, s = g["x"], g["y"], GS
    lx, ly = g["look"]
    o.append(f'<g transform="translate({gx:.1f} {gy:.1f}) rotate({g["rot"]:.1f}) scale({s*g["sx"]:.3f} {s*g["sy"]:.3f})">'
             f'<ellipse cx="-38" cy="16" rx="18" ry="20" fill="#ffffff"/><ellipse cx="38" cy="16" rx="18" ry="20" fill="#ffffff"/>'
             f'<circle cx="{-34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{INK}"/><circle cx="{34+lx*8:.1f}" cy="{20+ly*8:.1f}" r="10" fill="{INK}"/>'
             f'<path d="M-62 -8 L-18 6 M62 -8 L18 6" stroke="#9466e0" stroke-width="9" stroke-linecap="round" opacity="0.8"/></g>')
    f = NR / 48 * 1.05
    nx, ny = n["x"], n["y"]
    lx, ly = n["look"]
    o.append(f'<g transform="translate({nx:.1f} {ny:.1f}) rotate({n["rot"]:.1f}) scale({f*n["sx"]:.3f} {f*n["sy"]:.3f})">'
             f'<ellipse cx="-14" cy="-4" rx="9" ry="11" fill="#ffffff"/><ellipse cx="14" cy="-4" rx="9" ry="11" fill="#ffffff"/>'
             f'<circle cx="{-14+lx*3:.1f}" cy="{-3+ly*3:.1f}" r="4.5" fill="{NS}"/><circle cx="{14+lx*3:.1f}" cy="{-3+ly*3:.1f}" r="4.5" fill="{NS}"/></g>')
    return "".join(o)


# ---------------------------------------------------------------- global car motion
def swerve(t):
    if T_SW0 <= t < T_SW1:
        p = (t - T_SW0)
        return 7.5 * math.sin(2 * math.pi * p / 0.7) * (1 - seg(t, T_SW0, T_SW1)) ** 1.2
    return 0.0


def wheel_angle(t):
    if T_SW0 <= t < T_SW1 + 0.2:
        p = t - T_SW0
        return 75 * math.sin(2 * math.pi * p / 0.6) * (1 - seg(t, T_SW0, T_SW1 + 0.2))
    if T_POT2 <= t < T_POT2 + 0.5:
        return 25 * math.sin(2 * math.pi * (t - T_POT2) / 0.25) * (1 - seg(t, T_POT2, T_POT2 + 0.5))
    return 2.5 * math.sin(t * 1.3)


def jolt(t):
    """car body vertical offset (bumps)."""
    dy = 2.0 * math.sin(t * 17) * 0.6
    for t0, a in ((T_POT1, 34), (T_POT2, 26)):
        if t0 <= t < t0 + 0.5:
            k = t - t0
            dy += -a * math.sin(k * 2 * math.pi / 0.25) * (1 - k / 0.5)
    return dy


def tunnel_k(t):
    if t < T_TUN0 or t > T_OUT1:
        return 0.0
    if t < T_TUN1:
        return seg(t, T_TUN0, T_TUN1)
    if t < T_OUT0:
        return 1.0
    return 1 - seg(t, T_OUT0, T_OUT1)


# ---------------------------------------------------------------- fight poses in the dark
FIGHT = [(6.5, (350, 1170, 0, 730, 1180, 0)), (6.75, (420, 1150, 14, 650, 1150, -20)), (7.0, (470, 1120, 24, 560, 1050, -40)),
         (7.25, (380, 1190, -10, 470, 1000, 200)), (7.5, (560, 1150, 28, 790, 1200, 10)), (7.75, (330, 1160, -15, 420, 1110, -30)),
         (8.0, (500, 1130, 10, 640, 1120, -10)), (8.25, (300, 1180, -20, 820, 1200, 25)), (8.5, (450, 1150, 12, 600, 1140, -15)),
         (8.75, (350, 1170, 0, 730, 1180, 0))]
LOOKS = [(-1, 0.3), (1, -0.5), (0.5, 1), (-0.8, -1), (1, 0.6), (-1, -0.2), (0.2, 1), (1, 0), (-0.6, 0.8)]


# ---------------------------------------------------------------- grumpo
def grumpo_state(t):
    g = dict(x=G0[0], y=G0[1], ex="grumpy", kind=None, sx=1.0, sy=1.0, rot=0.0, look=(0.0, 0.0), red=0.0,
             hl=None, hr=None, soot=0.0, shock=False)
    wa = wheel_angle(t)
    g["hl"] = wheel_hand(wa, -150)
    g["hr"] = wheel_hand(wa, -30)
    hr_wheel = g["hr"]
    # ---- 0: slap without looking
    if t < T_GSEE:
        g["ex"] = "smug"
        g["look"] = (0.15, 0.1)
        if 0.28 <= t < 0.8:
            if t < T_SLAP:
                q = eio(seg(t, 0.28, T_SLAP))
            else:
                q = 1 - eio(seg(t, T_SLAP + 0.08, 0.8))
            g["hr"] = (lerp(hr_wheel[0], 590, q), lerp(hr_wheel[1], 1332, q))
        if T_YANK1 <= t:
            g["ex"] = "shock"
            g["look"] = (1, 1)
            a, b = squash(t, T_YANK1, 0.25, 0.12)
            g["sx"], g["sy"] = b, a
        return g
    # ---- 1: sees, reaches with both hands, swerve
    if t < T_SW0:
        g["ex"] = "angry"
        g["look"] = (1, 1)
        g["red"] = 0.55 * seg(t, T_GSEE, T_GREACH0)
        if t >= T_GREACH0:
            q = eio(seg(t, T_GREACH0, T_GREACH1))
            g["x"] = lerp(G0[0], 380, q)
            g["rot"] = 10 * q
            tgt_l, tgt_r = (522, 1352), (558, 1356)
            if t >= T_YANK2:
                k = eout(seg(t, T_YANK2, T_SW0))
                tgt_l, tgt_r = (lerp(522, 500, k), lerp(1352, 1262, k)), (lerp(558, 534, k), lerp(1356, 1268, k))
            g["hl"] = (lerp(g["hl"][0], tgt_l[0], q), lerp(g["hl"][1], tgt_l[1], q))
            g["hr"] = (lerp(g["hr"][0], tgt_r[0], q), lerp(g["hr"][1], tgt_r[1], q))
        return g
    if t < T_GRE0:
        sw = swerve(t)
        g["ex"] = "shock"
        g["look"] = (0, 0)
        g["red"] = 0.0
        g["x"] = lerp(380, G0[0], eout(seg(t, T_SW0, T_SW0 + 0.3))) - sw * 3
        g["rot"] = -sw * 2.2
        q = eout(seg(t, T_SW0, T_SW0 + 0.17))
        g["hl"] = (lerp(500, g["hl"][0], q), lerp(1262, g["hl"][1], q))
        g["hr"] = (lerp(534, g["hr"][0], q), lerp(1268, g["hr"][1], q))
        g["y"] = G0[1] - 8 * abs(math.sin(t * 20)) * (1 - seg(t, T_SW0, T_SW1))
        return g
    # ---- grabs his dangling plug back, smug
    if t < T_TUN0 + 0.2:
        g["ex"] = "smug" if t >= T_GRE1 + 0.05 else "grumpy"
        g["look"] = (0.6, 0.8) if t < T_GRE1 + 0.15 else ((0.9, 0.1) if 5.0 <= t < 5.5 else (0.1, 0))
        if t < T_GRE1 + 0.3:
            if t < T_GRE1:
                q = eio(seg(t, T_GRE0, T_GRE0 + 0.15))
                h0 = (lerp(hr_wheel[0], DANG_G[0] + 4, q), lerp(hr_wheel[1], DANG_G[1] - 6, q))
                q2 = eio(seg(t, T_GRE0 + 0.15, T_GRE1))
                g["hr"] = (lerp(h0[0], PLUG_IN[0] + 2, q2), lerp(h0[1], PLUG_IN[1] - 6, q2))
            else:
                q = eio(seg(t, T_GRE1 + 0.05, T_GRE1 + 0.3))
                g["hr"] = (lerp(PLUG_IN[0] + 2, hr_wheel[0], q), lerp(PLUG_IN[1] - 6, hr_wheel[1], q))
        if t >= T_TUN1:
            g["ex"] = "suspicious"
            g["look"] = (1, 0)
        return g
    # ---- tunnel fight (mostly dark)
    if t < T_OUT0:
        x, y, r, _, _, _ = kf(t, FIGHT)
        g["x"], g["y"], g["rot"] = x, y, r
        g["ex"] = "angry"
        k = int((t - T_FIGHT0) / 0.25) % len(LOOKS) if t >= T_FIGHT0 else 0
        g["look"] = LOOKS[k] if t >= T_FIGHT0 else (1, 0)
        g["hl"] = (x - 110 + 40 * math.sin(t * 23), y + 90)
        g["hr"] = (x + 120 + 30 * math.sin(t * 19), y + 60 + 30 * math.cos(t * 21))
        return g
    # ---- out of the tunnel: plugs tip to tip
    if t < T_LUNGE0:
        g["hr"] = (486, 1224)
        g["ex"] = "smug"
        g["look"] = (1, 0.1)
        if t >= T_BEEP - 0.1:
            g["ex"], g["kind"] = "blank", "flat"
            g["look"] = (-0.7, -1)
        if t >= T_LOOKPLUG:
            g["look"] = (1, 1)
        if t >= T_LOOKPORT:
            g["ex"], g["kind"] = "shock", None
            g["look"] = (1, 1)
            a, b = squash(t, T_LOOKPORT, 0.25, 0.12)
            g["sx"], g["sy"] = b, a
        return g
    if t < T_BONK:
        q = eio(seg(t, T_LUNGE0, T_BONK))
        g["x"] = lerp(G0[0], 428, q)
        g["rot"] = 22 * q
        g["ex"] = "angry"
        g["look"] = (1, 1)
        g["hr"] = (lerp(486, 545, q), lerp(1224, 1380, q))
        return g
    if t < T_POT1:
        if t < T_BACK1:
            p = seg(t, T_BONK, T_BACK1)
            g["x"], g["y"] = arc(eout(p), (428, G0[1]), G0, 50)
            g["rot"] = lerp(22, -10, eout(p))
            a, b = squash(t, T_BONK, 0.25, 0.25)
            g["sx"], g["sy"] = b, a
        else:
            g["rot"] = -10 + 10 * seg(t, T_BACK1, T_POT1)
        g["ex"], g["kind"] = "blank", "dizzy"
        g["dizzy"] = True
        return g
    # ---- pothole 1: roof
    if t < T_LAND:
        g["ex"], g["kind"] = "shock", None
        if t < T_ROOF:
            g["y"] = lerp(G0[1], 1005, eout(seg(t, T_POT1, T_ROOF)))
            g["sy"], g["sx"] = 1.12, 0.92
        else:
            g["y"] = lerp(1005, G0[1], seg(t, T_ROOF, T_LAND) ** 2)
            a, b = squash(t, T_ROOF, 0.2, 0.3)
            g["sx"], g["sy"] = a, b
        g["hl"] = (g["x"] - 140, g["y"] - 40)
        g["hr"] = (g["x"] + 140, g["y"] - 50)
        return g
    a, b = squash(t, T_LAND, 0.25, 0.18)
    g["sx"], g["sy"] = a, b
    if t < 13.15:
        g["ex"], g["kind"] = "blank", "dizzy"
        g["dizzy"] = True
        return g
    # ---- plugs back in, smug, double take, lean
    if t < T_LEAN0:
        g["ex"] = "grumpy"
        g["look"] = (1, 1)
        if t < T_GPLUG2 + 0.3:
            if t < T_GPLUG2:
                q = eio(seg(t, 13.15, 13.35))
                h0 = (lerp(hr_wheel[0], 518, q), lerp(hr_wheel[1], 1318, q))
                q2 = eio(seg(t, 13.35, T_GPLUG2))
                g["hr"] = (lerp(h0[0], PLUG_IN[0] + 2, q2), lerp(h0[1], PLUG_IN[1] - 6, q2))
            else:
                q = eio(seg(t, T_GPLUG2 + 0.05, T_GPLUG2 + 0.3))
                g["hr"] = (lerp(PLUG_IN[0] + 2, hr_wheel[0], q), lerp(PLUG_IN[1] - 6, hr_wheel[1], q))
        if t >= T_GPLUG2:
            g["ex"] = "smug"
            g["look"] = (0, 0)
        if t >= T_GLANCE:
            g["look"] = (1, 0)
        if t >= T_DOUBLE:
            g["ex"] = "shock"
            g["look"] = (1, 0.1)
            a, b = squash(t, T_DOUBLE, 0.25, 0.14)
            g["sx"], g["sy"] = b, a
        if t >= 14.45:
            g["ex"] = "suspicious"
            g["look"] = (1, lerp(0.1, 1, eio(seg(t, 14.45, 14.75))))
        return g
    if t < T_POT2:
        q = eio(seg(t, T_LEAN0, T_LEAN1))
        g["x"] = lerp(G0[0], 412, q)
        g["rot"] = 16 * q
        g["ex"] = "suspicious"
        g["look"] = (1, 1)
        g["hr"] = (lerp(hr_wheel[0], 690, q), lerp(hr_wheel[1], 1360, q))
        return g
    # ---- pothole 2 -> plug into soda -> fish -> zap
    if t < T_FISH0:
        p = seg(t, T_POT2, T_POT2 + 0.4)
        g["x"] = lerp(412, G0[0], eio(seg(t, T_POT2 + 0.1, T_FISH0)))
        g["y"] = G0[1] - 60 * math.sin(math.pi * p)
        g["rot"] = lerp(16, -6, eio(p))
        g["ex"] = "shock"
        g["look"] = (1, 1)
        g["hr"] = (g["x"] + 150 + 30 * math.sin(t * 30), g["y"] - 60 + 20 * math.cos(t * 26))
        return g
    if t < T_ZAP:
        g["ex"] = "grumpy"
        g["look"] = (1, 1)
        if t < T_FISH1:
            q = eio(seg(t, T_FISH0, T_FISH1))
            g["hr"] = (lerp(hr_wheel[0], CUP[0] - 6, q), lerp(hr_wheel[1], CUP[1] - 92, q))
        elif t < T_FISH2:
            q = eio(seg(t, T_FISH1, T_FISH2))
            g["hr"] = (lerp(CUP[0] - 6, 560, q), lerp(CUP[1] - 92, 1300, q))
            g["ex"] = "smug"
        else:
            q = eio(seg(t, T_FISH2, T_ZAP))
            g["hr"] = (lerp(560, PLUG_IN[0] + 2, q), lerp(1300, PLUG_IN[1] - 6, q))
            g["ex"] = "smug"
        return g
    if t < T_SOOT:
        g["ex"], g["kind"] = "blank", "zap"
        g["shock"] = True
        g["x"] = G0[0] + 6 * math.sin(t * 90)
        g["sx"], g["sy"] = 1 + 0.06 * math.sin(t * 70), 1 - 0.06 * math.sin(t * 70)
        g["hr"] = (PLUG_IN[0] + 2 + 6 * math.sin(t * 80), PLUG_IN[1] - 6)
        return g
    g["soot"] = seg(t, T_SOOT, T_SOOT + 0.1)
    q = eio(seg(t, T_SOOT, T_SOOT + 0.35))
    g["hr"] = (lerp(PLUG_IN[0] + 2, hr_wheel[0], q), lerp(PLUG_IN[1] - 6, hr_wheel[1], q))
    g["ex"], g["kind"] = "blank", "flat"
    g["red"] = 0.25 * seg(t, T_FULL, T_WINK)
    a, b = squash(t, T_SOOT, 0.3, 0.12)
    g["sx"], g["sy"] = b, a
    if t >= T_WINK:
        g["kind"] = "twitch"
        g["look"] = (1, 0)
    return g


# ---------------------------------------------------------------- nibbo
def nibbo_state(t):
    n = dict(x=N0[0], y=N0[1], rot=0.0, sx=1.0, sy=1.0, face="frown", ex="none", look=(-1, 0.5),
             ph=None, ph_rot=0.0, hl=None, behind=False)
    n["ph"] = (N0[0] + 112, N0[1] + 22)
    if t < 1.5:
        if t < T_SLAP:
            q = eio(seg(t, 0, T_SLAP))
            n["x"] = lerp(N0[0], 700, q)
            n["rot"] = -10 * q
            n["hl"] = (lerp(652, 590, q), lerp(1300, 1342, q))
            n["look"] = (-1, 1)
        else:
            q = eout(seg(t, T_SLAP, T_SLAP + 0.2))
            n["x"] = lerp(700, N0[0], q)
            n["rot"] = -10 * (1 - q)
            n["hl"] = (lerp(590, 672, q), lerp(1342, 1300, q))
            if t > T_SLAP + 0.2:
                n["hl"] = (672 + 8 * math.sin(t * 40) * (1 - seg(t, 0.8, 1.3)), 1300)
            a, b = squash(t, T_SLAP, 0.25, 0.18)
            n["sx"], n["sy"] = a, b
            n["face"], n["ex"] = (None, "uhoh") if t < 0.85 else ("sad", "none")
            n["look"] = (-0.6, 0.4)
        n["ph"] = (n["x"] + 112, n["y"] + 22)
        return n
    if t < T_SW0:
        n["face"] = "frown"
        n["look"] = (-1, 1)
        if t < T_NPLUG1:
            if t < T_YANK1:
                q = eio(seg(t, T_GRAB1, T_YANK1))
                n["hl"] = (lerp(672, PLUG_IN[0] + 14, q), lerp(1300, PLUG_IN[1] - 12, q))
            else:
                q = eio(seg(t, T_YANK1, T_NPLUG1))
                n["hl"] = (lerp(PLUG_IN[0] + 30, PLUG_IN[0] + 14, q), lerp(PLUG_IN[1] - 44, PLUG_IN[1] - 10, q))
            n["x"] = lerp(N0[0], 704, eio(seg(t, T_GRAB1, T_YANK1)))
            n["rot"] = -8 * eio(seg(t, T_GRAB1, T_YANK1))
        else:
            q = eio(seg(t, T_NPLUG1 + 0.05, T_NPLUG1 + 0.3))
            n["x"] = lerp(704, N0[0], q)
            n["rot"] = -8 * (1 - q)
            n["hl"] = (lerp(PLUG_IN[0] + 14, 690, q), lerp(PLUG_IN[1] - 10, 1310, q))
            n["face"] = "smug"
            n["look"] = (0, 0)
            if t >= T_YANK2:
                n["face"], n["ex"] = None, "wow"
        n["ph"] = (n["x"] + 112, n["y"] + 22)
        return n
    if t < T_PEEL1:
        sq_x = DOOR_R - NR * 0.72
        if t < T_SQUISH:
            q = seg(t, T_SW0, T_SQUISH) ** 2
            n["x"] = lerp(N0[0], sq_x, q)
            n["rot"] = 25 * q
            n["face"], n["ex"] = None, "wow"
        elif t < T_PEEL0:
            n["x"] = sq_x
            k = seg(t, T_SQUISH, T_SQUISH + 0.12)
            n["sx"], n["sy"] = lerp(1, 0.72, k), lerp(1, 1.12, k)
            n["y"] = N0[1] + 72 * eio(seg(t, T_SLD0, T_SLD1))
            n["rot"] = 4 * math.sin(t * 9) * (t >= T_SLD0)
            n["face"] = "squish"
        else:
            p = seg(t, T_PEEL0, T_PEEL1)
            n["x"], n["y"] = arc(eio(p), (sq_x, N0[1] + 72), N0, 70)
            n["sx"], n["sy"] = lerp(0.72, 1, eback(min(1, p * 1.6))), lerp(1.12, 1, eback(min(1, p * 1.6)))
            n["face"], n["ex"] = None, "dizzy"
        n["hl"] = (n["x"] - 70, n["y"] + 70)
        n["ph"] = (n["x"] + 30, n["y"] + 70)
        n["ph_rot"] = 30
        if T_SQUISH <= t < T_PEEL0:
            n["hl"] = (n["x"] - 60, n["y"] - 40)
            n["ph"] = (n["x"] - 20, n["y"] + 90)
        return n
    if t < T_TUN0 + 0.2:
        a, b = squash(t, T_PEEL1, 0.3, 0.18)
        n["sx"], n["sy"] = a, b
        n["face"] = "frown"
        n["look"] = (-1, 0)
        n["hl"] = (664, 1306)
        if t >= T_TUN1:
            n["look"] = (-1, 0)
        n["ph"] = (n["x"] + 112, n["y"] + 22)
        return n
    if t < T_OUT0:
        _, _, _, x, y, r = kf(t, FIGHT)
        n["x"], n["y"], n["rot"] = x, y, r
        n["face"] = "frown"
        k = int((t - T_FIGHT0) / 0.25 + 4) % len(LOOKS) if t >= T_FIGHT0 else 0
        n["look"] = LOOKS[k] if t >= T_FIGHT0 else (-1, 0)
        n["hl"] = (x - 100 + 30 * math.sin(t * 17), y + 70)
        n["ph"] = (x + 112 + 20 * math.sin(t * 15), y + 22)
        return n
    if t < T_LUNGE0:
        n["hl"] = (596, 1224)
        n["face"] = "smug"
        n["look"] = (-1, 0)
        if t >= T_BEEP:
            n["face"] = "sad"
            n["look"] = (1, -1)
        if t >= T_LOOKPLUG:
            n["look"] = (-1, 1)
        if t >= T_LOOKPORT:
            n["face"], n["ex"] = None, "wow"
            a, b = squash(t, T_LOOKPORT, 0.25, 0.14)
            n["sx"], n["sy"] = b, a
        n["ph"] = (n["x"] + 112, n["y"] + 22)
        return n
    if t < T_POT1:
        if t < T_BONK:
            q = eio(seg(t, T_LUNGE0, T_BONK))
            n["x"] = lerp(N0[0], 652, q)
            n["rot"] = -22 * q
            n["face"] = "frown"
            n["look"] = (-1, 1)
            n["hl"] = (lerp(596, 556, q), lerp(1224, 1384, q))
        else:
            if t < T_BACK1:
                p = seg(t, T_BONK, T_BACK1)
                n["x"], n["y"] = arc(eout(p), (652, N0[1]), N0, 60)
                n["rot"] = lerp(-22, 12, eout(p))
                a, b = squash(t, T_BONK, 0.25, 0.25)
                n["sx"], n["sy"] = b, a
            else:
                n["rot"] = 12 * (1 - seg(t, T_BACK1, T_POT1))
            n["face"], n["ex"] = None, "dizzy"
            n["hl"] = (664, 1306)
        n["ph"] = (n["x"] + 112, n["y"] + 22)
        return n
    if t < T_POP0:
        SUNK = 1300
        if t < T_ROOF:
            n["y"] = lerp(N0[1], 1000, eout(seg(t, T_POT1, T_ROOF)))
            n["sy"], n["sx"] = 1.12, 0.92
            n["face"], n["ex"] = None, "wow"
            n["hl"] = (n["x"] - 120, n["y"] - 40)
            n["ph"] = (n["x"] + 120, n["y"] - 40)
        elif t < T_LAND:
            p = seg(t, T_ROOF, T_LAND)
            n["y"] = lerp(1000, SUNK, p ** 2)
            n["x"] = lerp(N0[0], 790, p)
            a, b = squash(t, T_ROOF, 0.2, 0.3)
            n["sx"], n["sy"] = a, b
            n["face"], n["ex"] = None, "wow"
            n["hl"] = (n["x"] - 120, n["y"] - 60)
            n["ph"] = (n["x"] + 120, n["y"] - 70)
        else:
            n["x"], n["y"] = 790, SUNK
            n["behind"] = True
            n["face"] = "sad"
            n["look"] = (0.5, 1)
            if t >= T_SEE:
                n["face"], n["ex"] = None, "wow"
            if t >= T_SEE + 0.15:
                n["face"], n["ex"] = None, "joy"
            q = eio(seg(t, T_SEE + 0.1, T_HPLUG))
            n["hl"] = (lerp(720, HPLUG_IN[0] + 14, q), lerp(1330, HPLUG_IN[1] - 10, q))
            n["ph"] = (n["x"] + 100, n["y"] - 90)
        n["behind"] = t >= T_LAND - 0.12
        return n
    if t < T_COVER0:
        p = seg(t, T_POP0, T_POP1)
        if t < T_POP1:
            n["x"], n["y"] = arc(eout(p), (790, 1300), N0, 60)
            n["behind"] = p < 0.35
        else:
            a, b = squash(t, T_POP1, 0.25, 0.18)
            n["sx"], n["sy"] = a, b
        n["face"], n["ex"] = None, "joy"
        if t >= 14.0:
            n["face"], n["ex"] = "smug", "none"
            n["look"] = (0.3, -0.2)
        if t >= T_DOUBLE + 0.1:
            n["face"], n["ex"] = None, "nervous"
        n["hl"] = (lerp(HPLUG_IN[0] + 14, 664, eio(p)), lerp(HPLUG_IN[1] - 10, 1306, eio(p)))
        n["ph"] = (n["x"] + 112, n["y"] - lerp(0, 60, eout(p)))
        return n
    # cover the port + whistle, then watch, then win
    q = eio(seg(t, T_COVER0, T_COVER1))
    n["hl"] = (lerp(664, HPORT[0] - 4, q), lerp(1306, HPORT[1] - 30, q))
    n["face"] = "whistle"
    n["look"] = (0.3, -1)
    n["ph"] = (n["x"] + 112, n["y"] - 60)
    n["y"] = N0[1] + 8 * eio(seg(t, T_COVER0, T_COVER1))
    if t >= T_POT2:
        p = seg(t, T_POT2, T_POT2 + 0.4)
        n["y"] = N0[1] + 8 - 40 * math.sin(math.pi * p)
        n["face"], n["ex"] = None, "wow"
    if t >= T_CUP + 0.1:
        n["face"] = "smug"
        n["look"] = (-1, 0.6)
    if t >= T_ZAP:
        n["face"], n["ex"] = None, "uhoh"
    if t >= T_FULL:
        n["face"], n["ex"] = None, "joy"
        up = eback(seg(t, T_FULL, T_FULL + 0.3))
        n["ph"] = (n["x"] + 112 - 10 * up, n["y"] - 60 - 70 * up)
        a, b = squash(t, T_FULL, 0.3, 0.16)
        n["sx"], n["sy"] = a, b
    if t >= T_WINK:
        n["face"], n["ex"] = "wink", "none"
        n["look"] = (0, 0)
    return n


# ---------------------------------------------------------------- plugs
def g_plug(t, g):
    """grumpo's plug: (x, y, rot) or ('cup',)"""
    if t < T_YANK1:
        return PLUG_IN + (180.0,)
    if t < T_GRE0 + 0.15:
        sw = 18 * math.sin(t * 9) * math.exp(-(t - T_YANK1) * 1.2)
        if t < T_YANK1 + 0.25:
            p = seg(t, T_YANK1, T_YANK1 + 0.25)
            x, y = arc(eout(p), (PLUG_IN[0], PLUG_IN[1]), DANG_G, 70)
            return (x, y, lerp(180, 160, p))
        return (DANG_G[0] + 6 * math.sin(t * 9), DANG_G[1], 165 + sw)
    if t < T_GRE1:
        q = eio(seg(t, T_GRE0 + 0.15, T_GRE1))
        return (lerp(DANG_G[0], PLUG_IN[0], q), lerp(DANG_G[1] - 6, PLUG_IN[1], q), lerp(165, 180, q))
    if t < T_FIGHT0:
        return PLUG_IN + (180.0,)
    if t < T_OUT0:
        k = int((t - T_FIGHT0) / 0.25)
        return (520 + 40 * math.sin(k * 2.1), 1320 + 20 * math.cos(k * 1.7), 180 + 60 * math.sin(k))
    if t < T_BONK:
        return (500.0, 1215.0, 90.0)
    if t < 13.35:
        p = seg(t, T_BONK, T_BONK + 0.3)
        x, y = arc(p, (500, 1215), (518, 1322), 60)
        return (x, y, lerp(90, 150, p))
    if t < T_GPLUG2:
        q = eio(seg(t, 13.35, T_GPLUG2))
        return (lerp(518, PLUG_IN[0], q), lerp(1322, PLUG_IN[1], q), lerp(150, 180, q))
    if t < T_POT2 + 0.05:
        return PLUG_IN + (180.0,)
    if t < T_CUP:
        p = seg(t, T_POT2 + 0.05, T_CUP)
        x, y = arc(p, PLUG_IN, (CUP[0] - 4, CUP[1] - 60), 140)
        return (x, y, lerp(180, 180 + 540, p))
    if t < T_FISH1:
        return ("cup",)
    if t < T_FISH2:
        q = eio(seg(t, T_FISH1, T_FISH2))
        return (lerp(CUP[0] - 4, 560, q), lerp(CUP[1] - 96, 1306, q), 180.0)
    if t < T_ZAP:
        q = eio(seg(t, T_FISH2, T_ZAP))
        return (lerp(560, PLUG_IN[0], q), lerp(1306, PLUG_IN[1], q), 180.0)
    return PLUG_IN + (180.0,)


def n_plug(t, n):
    """nibbo's plug follows his left hand except when plugged in."""
    hl = n["hl"]
    if T_NPLUG1 <= t < T_YANK2:
        return PLUG_IN + (180.0,)
    if T_YANK2 <= t < T_SW0 + 0.05:
        k = eout(seg(t, T_YANK2, T_SW0))
        return (lerp(PLUG_IN[0], 530, k), lerp(PLUG_IN[1], 1262, k), 180.0)
    if T_SW0 + 0.05 <= t < T_PEEL1:
        ph = n["ph"]
        return (ph[0] - 30 + 10 * math.sin(t * 8), ph[1] + 120, 170 + 12 * math.sin(t * 8))
    if T_OUT0 <= t < T_BONK:
        return (580.0, 1215.0, -90.0)
    if T_BONK <= t < T_SEE + 0.1:
        p = seg(t, T_BONK, T_BONK + 0.3)
        x, y = arc(p, (580, 1215), (720, 1340), 60)
        return (x, y, lerp(-90, 200, p))
    if T_SEE + 0.1 <= t < T_HPLUG:
        q = eio(seg(t, T_SEE + 0.1, T_HPLUG))
        return (lerp(720, HPLUG_IN[0], q), lerp(1340, HPLUG_IN[1], q), lerp(200, 180, q))
    if t >= T_HPLUG:
        return HPLUG_IN + (180.0,)
    if hl is None:
        return (n["x"] - 80, n["y"] + 100, 190.0)
    return (hl[0] - 6, hl[1] - 8, 200.0)


# ---------------------------------------------------------------- battery levels
def g_level(t):
    lv = 0.32 + 0.05 * seg(t, 0, T_YANK1) + 0.05 * seg(t, T_GRE1, T_TUN0) + 0.06 * seg(t, T_GPLUG2, T_POT2)
    return lv


def n_level(t):
    if t < T_HPLUG:
        return 0.02 + 0.03 * seg(t, T_NPLUG1, T_YANK2)
    return lerp(0.05, 1.0, eio(seg(t, T_HPLUG + 0.1, T_FULL)))


def win(t, a, b, fade=0.15):
    if t < a or t > b:
        return 0.0
    return min(1.0, eback(seg(t, a, a + 0.25)), 1 - seg(t, b - fade, b))


# ---------------------------------------------------------------- camera
CK = [(0.0, (540, 1090, 1.55)), (0.35, (560, 1150, 1.68)), (0.9, (560, 1150, 1.68)), (1.3, (560, 1100, 1.58)),
      (1.7, (550, 1200, 1.7)), (2.4, (540, 1150, 1.62)), (2.9, (560, 1120, 1.55)), (3.3, (620, 1070, 1.34)),
      (4.4, (620, 1070, 1.34)), (5.0, (560, 1090, 1.52)), (6.2, (540, 1100, 1.56)), (8.9, (540, 1100, 1.56)),
      (9.4, (540, 1130, 1.66)), (10.25, (540, 1160, 1.78)), (10.9, (540, 1130, 1.66)), (11.4, (540, 1100, 1.56)),
      (12.25, (540, 1060, 1.45)), (12.9, (560, 1150, 1.5)), (13.35, (565, 1180, 1.55)), (13.9, (570, 1110, 1.55)),
      (14.4, (600, 1110, 1.55)), (15.3, (580, 1100, 1.52)), (15.9, (580, 1130, 1.58)), (16.6, (520, 1150, 1.66)),
      (17.1, (580, 1110, 1.56)), (DUR, (600, 1110, 1.62))]
SHAKES = [(T_SLAP, 6, 0.2), (T_YANK1, 5, 0.2), (T_SW0, 12, 1.1), (T_SQUISH, 9, 0.3), (T_BONK, 10, 0.3),
          (T_POT1, 16, 0.45), (T_ROOF, 10, 0.3), (T_POT2, 14, 0.45), (T_ZAP, 12, 0.35)]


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
    tk = tunnel_k(t)
    sw = swerve(t)
    shift = -sw * 20
    dy = jolt(t)
    wa = wheel_angle(t)
    dead = seg(t, T_ZAP, T_SOOT)
    L = []
    L.append(car_back(t, 1.0 if T_TUN1 - 0.15 < t < T_OUT0 + 0.15 else 0.0, shift))
    L.append(seat(G0[0], 1030) + seat(N0[0], 1040))

    # ---- grumpo
    gx, gy = g["x"], g["y"]
    gcol_flash = g["shock"] and int(t * 30) % 2 == 0
    L.append(grumpo(ctx, gx, gy, GS, g["ex"], g["red"], "none", g["look"], g["rot"], g["sx"], g["sy"], False, 0, None, 0, t))
    if g["kind"]:
        L.append(grumpo_extra(gx, gy, GS, g["rot"], g["sx"], g["sy"], g["kind"], t, g["red"]))
    L.append(soot(gx, gy, GS, g["rot"], g["sx"], g["sy"], g["soot"]))
    if gcol_flash:
        L.append(f'<circle cx="{gx:.0f}" cy="{gy:.0f}" r="{GR+4:.0f}" fill="#fff36a" opacity="0.55"/>')

    # ---- nibbo (behind the dash when sunk)
    def draw_nibbo():
        o = []
        nx, ny = n["x"], n["y"]
        ex = n["ex"] if n["face"] is None else "none"
        o.append(nibbo(ctx, nx, ny, NR, ex, rot=n["rot"], sx=n["sx"], sy=n["sy"]))
        if n["face"]:
            o.append(nib_face(nx, ny, NR, n["rot"], n["sx"], n["sy"], n["face"], n["look"]))
        return "".join(o)
    L.append(draw_nibbo())
    if n["face"] == "squish":
        # glass/door smear
        L.append(f'<ellipse cx="{DOOR_R-6}" cy="{n["y"]:.0f}" rx="16" ry="{NR*0.9:.0f}" fill="#ffffff" opacity="0.25"/>')
        if t >= T_SLD0:
            L.append(f'<path d="M{DOOR_R-10} {N0[1]-60} V{n["y"]-40:.0f}" stroke="#ffffff" stroke-width="10" opacity="0.3" stroke-linecap="round"/>')

    # ---- dashboard, wheel, cup, mount
    L.append(dashboard(t, dead))
    L.append(wheel(wa))
    gp = g_plug(t, g)
    mph_state = "map"
    msvg, mport = phone(MOUNT[0], MOUNT[1], 0, mph_state, t, MPH_S)
    L.append(f'<rect x="{MOUNT[0]-40}" y="{MOUNT[1]-14}" width="80" height="60" rx="10" fill="#3b3948" stroke="{OL}" stroke-width="5"/>')
    L.append(msvg)
    L.append(f'<rect x="{MOUNT[0]-42}" y="{MOUNT[1]+26}" width="84" height="16" rx="6" fill="#55526a" stroke="{OL}" stroke-width="5"/>')

    # ---- cables + plugs
    if gp[0] == "cup":
        L.append(cable(mport, (CUP[0] - 4, CUP[1] - 82), GC_COL, 30, 20))
    else:
        gsvg, gex = usb(gp[0], gp[1], gp[2], GC_COL, 1.0 if gp[2] == 90.0 else 0.9)
        if gp[2] == 90.0:
            gc = cable_svg(catmull([mport, (mport[0] - 60, mport[1] + 10), (gex[0] - 20, gex[1] + 40), gex]), GC_COL)
        else:
            gc = cable(mport, gex, GC_COL, 26, -20)
        L.append(gc + gsvg)
        if T_FISH1 <= t < T_ZAP:
            for k in range(3):
                p = ((t * 3 + k * 0.33) % 1)
                L.append(f'<path d="M{gp[0]-8+k*8:.0f} {gp[1]+40+60*p:.0f} q-5 8 0 12 q5 -4 0 -12z" fill="#ff8fa8" stroke="{OL}" stroke-width="2" opacity="{1-p:.2f}"/>')
    nx, ny = n["x"], n["y"]
    npl = n_plug(t, n)
    nsvg, nex = usb(npl[0], npl[1], npl[2], NC_COL, 1.0 if npl[2] == -90.0 else 0.9)
    nph_svg, nport = phone(n["ph"][0], n["ph"][1], n["ph_rot"], "on", t, 0.72)
    if npl[2] == -90.0:
        nc = cable_svg(catmull([nport, (nport[0] - 60, nport[1] + 50), (nex[0] + 40, nex[1] + 50), nex]), NC_COL)
    else:
        nc = cable(nport, nex, NC_COL, 40, 10)
    L.append(nc + nsvg)
    L.append(soda(CUP[0], CUP[1], t, seg(t, T_CUP, T_CUP + 0.1) * (1 - seg(t, 16.6, 17.4))))
    # nibbo's phone + arms
    L.append(arm(nx + 70 * n["sx"], ny + 20, n["ph"][0] - 12, n["ph"][1] + 14, NS, 10, 10))
    L.append(nph_svg)
    L.append(hand(n["ph"][0] - 18, n["ph"][1] + 20, NB, NS, 13))
    if n["hl"] is not None:
        hx, hy = n["hl"]
        L.append(arm(nx - 70 * n["sx"], ny + 20, hx, hy, NS, 10, 12) + hand(hx, hy, NB, NS, 13))

    # ---- grumpo arms (in front of the wheel)
    ink = mix_hex(INK, "#3a0505", g["red"])
    gfill = mix_hex(GFILL, "#ff6a52", g["red"])
    for side, hp in ((-1, g["hl"]), (1, g["hr"])):
        sx0 = gx + side * 98 * GS * g["sx"]
        sy0 = gy + 40 * GS
        L.append(arm(sx0, sy0, hp[0], hp[1], ink, 13, 18) + hand(hp[0], hp[1], gfill, OL, 16))

    # ---- bubbles
    gb = (gx - 30, gy - 196)
    nb = (nx + 40, ny - 190)
    gvis = max(win(t, -0.3, 2.7), win(t, T_GRE1, 5.6), win(t, 9.6, 10.55), win(t, T_GPLUG2, 14.2), win(t, T_ZAP + 0.1, 17.6))
    nvis = max(win(t, -0.3, 3.0), win(t, 9.6, 10.6), win(t, T_POP1, DUR + 1))
    gch = (t < T_YANK1) or (T_GRE1 <= t < T_TUN0) or (T_GPLUG2 <= t < T_POT2)
    nch = (T_NPLUG1 <= t < T_YANK2) or (T_HPLUG <= t < T_FULL)
    L.append(battery(gb[0], gb[1], g_level(t), gch, t, gvis, 0, 0.58, bad=t >= T_ZAP))
    L.append(battery(nb[0], nb[1], n_level(t), nch, t, nvis, seg(t, T_FULL, T_FULL + 0.5) if T_FULL <= t < T_FULL + 0.5 else 0, 0.58))

    # ---- effects
    L.append(impact(600, 1330, seg(t, T_SLAP, T_SLAP + 0.2), "#ffffff"))
    L.append(impact(PLUG_IN[0], PLUG_IN[1] - 30, seg(t, T_YANK1, T_YANK1 + 0.2), "#ffffff"))
    L.append(impact(PLUG_IN[0], PLUG_IN[1] - 30, seg(t, T_YANK2, T_YANK2 + 0.2), "#ffffff"))
    L.append(impact(DOOR_R - 10, N0[1], seg(t, T_SQUISH, T_SQUISH + 0.22), "#ffffff"))
    L.append(impact(540, 1170, seg(t, T_BONK, T_BONK + 0.25)))
    L.append(impact(gx, 900, seg(t, T_ROOF, T_ROOF + 0.2), "#ffffff"))
    L.append(impact(nx, 900, seg(t, T_ROOF + 0.02, T_ROOF + 0.22), "#ffffff"))
    for tt in (T_NPLUG1, T_GRE1, T_HPLUG, T_GPLUG2):
        if tt <= t < tt + 0.3:
            q = seg(t, tt, tt + 0.3)
            px = HPORT[0] if tt == T_HPLUG else PORT[0]
            for k in range(6):
                a = math.radians(-160 + k * 28)
                L.append(f'<path d="M{px+40*math.cos(a):.0f} {DASH+40+40*math.sin(a):.0f} l{40*q*math.cos(a):.0f} {40*q*math.sin(a):.0f}" stroke="#fff36a" stroke-width="7" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    # hidden port twinkles (only the viewer notices)
    for tt in T_TW:
        L.append(star_twinkle(HPORT[0] + 34, HPORT[1] - 16, seg(t, tt, tt + 0.6)))
    if T_SEE <= t < T_SEE + 0.7:
        L.append(star_twinkle(HPORT[0] - 30, HPORT[1] - 20, seg(t, T_SEE, T_SEE + 0.7)))
        L.append(star_twinkle(HPORT[0] + 40, HPORT[1] - 10, seg(t, T_SEE + 0.1, T_SEE + 0.7)))
    # swerve speed lines + dizzy stars
    if T_SW0 <= t < T_SQUISH:
        L.append(speed_lines(nx - 140, ny, 0, 1.0))
    for who, (cx_, cy_) in (("g", (gx, gy - 140)), ("n", (nx, ny - 130))):
        on = (T_BONK + 0.15 <= t < T_POT1) or (who == "g" and T_LAND <= t < 13.15) or (who == "n" and T_PEEL0 <= t < T_PEEL1 + 0.3)
        if on:
            for k in range(3):
                a = t * 5 + k * 2.09
                L.append(f'<g transform="translate({cx_+60*math.cos(a):.0f} {cy_+16*math.sin(a):.0f}) scale(0.35)">' + star_twinkle(0, 0, 0.5) + '</g>')
    # symbols
    L.append(symbol(gx + 20, gy - 175, "!", seg(t, T_GSEE, T_GSEE + 0.55)))
    L.append(symbol(gx + 90, gy - 140, "?", seg(t, T_Q, T_Q + 0.55), "#3a7ad6"))
    L.append(symbol(nx - 90, ny - 130, "?", seg(t, T_Q + 0.05, T_Q + 0.6), "#3a7ad6"))
    L.append(symbol(gx - 20, gy - 180, "!", seg(t, T_LOOKPORT, T_LOOKPORT + 0.5)))
    L.append(symbol(nx - 10, ny - 170, "!", seg(t, T_LOOKPORT + 0.03, T_LOOKPORT + 0.53)))
    L.append(symbol(nx + 60, 1190, "!", seg(t, T_SEE, T_SEE + 0.5), "#ffb02a"))
    L.append(symbol(gx + 30, gy - 185, "?", seg(t, T_DOUBLE, T_DOUBLE + 0.6), "#3a7ad6"))
    if T_COVER1 <= t < T_POT2:
        for k in range(2):
            p = ((t - T_COVER1) * 1.6 + k * 0.5) % 1
            L.append(f'<g transform="translate({nx+70+30*p:.0f} {ny-40-70*p:.0f}) scale(0.5)" opacity="{1-p:.2f}"><ellipse rx="10" ry="8" fill="{NS}"/><path d="M9 0 V-36 q12 4 16 14" fill="none" stroke="{NS}" stroke-width="5"/></g>')
    # soda splash
    if T_CUP <= t < T_CUP + 0.4:
        q = seg(t, T_CUP, T_CUP + 0.4)
        for k in range(6):
            a = math.radians(-150 + k * 24)
            L.append(f'<circle cx="{CUP[0]+60*q*math.cos(a):.0f}" cy="{CUP[1]-84+70*q*math.sin(a)+80*q*q:.0f}" r="7" fill="#ff8fa8" stroke="{OL}" stroke-width="2.5" opacity="{1-q:.2f}"/>')
    # ZAP
    if T_ZAP <= t < T_SOOT + 0.1:
        for k in range(7):
            a = math.radians(k * 51 + t * 400)
            r0, r1 = 40, 90 + 30 * math.sin(t * 60 + k)
            x0, y0 = PLUG_IN[0] + r0 * math.cos(a), PLUG_IN[1] - 20 + r0 * math.sin(a)
            x1, y1 = PLUG_IN[0] + r1 * math.cos(a), PLUG_IN[1] - 20 + r1 * math.sin(a)
            mx, my = (x0 + x1) / 2 + 14 * math.sin(t * 90 + k), (y0 + y1) / 2 + 14 * math.cos(t * 80 + k)
            L.append(f'<path d="M{x0:.0f} {y0:.0f} L{mx:.0f} {my:.0f} L{x1:.0f} {y1:.0f}" stroke="#fff36a" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        for k in range(6):
            a = math.radians(k * 60 + t * 200)
            r0, r1 = GR * 1.05, GR * 1.35
            x0, y0 = gx + r0 * math.cos(a), gy + r0 * math.sin(a)
            x1, y1 = gx + r1 * math.cos(a), gy + r1 * math.sin(a)
            L.append(f'<path d="M{x0:.0f} {y0:.0f} L{(x0+x1)/2+12:.0f} {(y0+y1)/2-12:.0f} L{x1:.0f} {y1:.0f}" stroke="#fff36a" stroke-width="9" fill="none" stroke-linecap="round"/>')
    if t >= T_SOOT:
        for k in range(3):
            p = ((t - T_SOOT) * 0.7 + k * 0.33) % 1
            L.append(f'<circle cx="{PLUG_IN[0]-10+20*math.sin(p*6+k):.0f}" cy="{PLUG_IN[1]-60-150*p:.0f}" r="{14+30*p:.0f}" fill="#8a8698" opacity="{0.55*(1-p):.2f}"/>')
            L.append(f'<circle cx="{gx-40+40*k+16*math.sin(p*5+k):.0f}" cy="{gy-140-120*p:.0f}" r="{10+22*p:.0f}" fill="#6a6678" opacity="{0.5*(1-p):.2f}"/>')
    if T_SOOT <= t < T_SOOT + 0.4:
        L.append(f'<circle cx="{PLUG_IN[0]}" cy="{PLUG_IN[1]-30}" r="{40+90*seg(t, T_SOOT, T_SOOT+0.4):.0f}" fill="#8a8698" opacity="{0.8*(1-seg(t, T_SOOT, T_SOOT+0.4)):.2f}"/>')
    if T_FULL <= t < T_FULL + 0.6:
        L.append(star_twinkle(nb[0] + 70, nb[1] - 40, seg(t, T_FULL, T_FULL + 0.6)))

    inner = "".join(L)
    car_tr = f"translate(0 {dy:.2f}) rotate({sw:.2f} 540 1350)"
    body = f'<g transform="{car_tr}">{inner}</g>'

    # ---- tunnel darkness
    dark = ""
    if tk > 0:
        op = 0.86
        for tl in (6.9, 7.45, 8.0, 8.55):
            if tl <= t < tl + 0.16:
                op = min(op, 0.86 - 0.36 * math.sin(math.pi * (t - tl) / 0.16))
        if t < T_TUN1:
            yb = lerp(300, 2000, eio(seg(t, T_TUN0, T_TUN1)))
            dark = f'<rect x="-600" y="-600" width="2400" height="{yb+600:.0f}" fill="#0b0816" opacity="{op}"/>'
        elif t >= T_OUT0:
            yb = lerp(300, 2000, eio(seg(t, T_OUT0, T_OUT1)))
            dark = f'<rect x="-600" y="{yb:.0f}" width="2400" height="{2600-yb:.0f}" fill="#0b0816" opacity="{op}"/>'
        else:
            dark = f'<rect x="-600" y="-600" width="2400" height="3200" fill="#0b0816" opacity="{op:.2f}"/>'
            # orange lamp sweep
            p = ((t - T_TUN1) / 0.55) % 1
            bx = lerp(-300, 1400, p)
            dark += f'<path d="M{bx:.0f} 600 l160 0 l-260 1400 l-160 0z" fill="#ffb03a" opacity="0.13"/>'
        if T_TUN1 - 0.05 <= t < T_OUT0 + 0.1:
            dark += f'<g transform="{car_tr}">' + eyes_dark(g, n)
            dark += screen_glow(MOUNT[0], MOUNT[1], MPH_S, "map") + screen_glow(n["ph"][0], n["ph"][1], 0.72, "on")
            dark += f'<circle cx="{PORT[0]}" cy="{PORT[1]}" r="26" fill="#5ff0ff" opacity="0.35"/>'
            for tz in (7.25, 8.15):
                if tz <= t < tz + 0.25:
                    dark += impact(PORT[0], PORT[1] - 30, seg(t, tz, tz + 0.25), "#fff36a")
            for tb in (6.85, 7.75, 8.4):
                if tb <= t < tb + 0.2:
                    dark += impact(540 + 80 * math.sin(tb * 7), 1150, seg(t, tb, tb + 0.2), "#ffffff")
            dark += '</g>'

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{"".join(ctx.defs)}'
           '<linearGradient id="rsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fa2ee"/><stop offset="1" stop-color="#cdeeff"/></linearGradient>'
           '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.78"><stop offset="0.6" stop-color="#1a0f20" stop-opacity="0"/><stop offset="1" stop-color="#1a0f20" stop-opacity="0.35"/></radialGradient>'
           f'</defs><g transform="{tr}">{body}{dark}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Part 2: Only 1", "CAR CHARGER!"))


def build_sfx():
    for k in range(10):
        sfx(k * 1.9, "road", 0.55, 1.0)
    sfx(0.0, "error_beep", 0.45, 1.0)
    sfx(0.15, "whoosh", 0.4, 1.4)
    sfx(T_SLAP, "slap", 1.0, 1.0)
    sfx(T_SLAP + 0.03, "squeak", 0.4, 1.3)
    sfx(0.9, "deflate", 0.3, 1.5)
    sfx(T_TW[0], "shine", 0.25, 1.6)
    sfx(T_YANK1, "pop", 0.9, 1.0)
    sfx(T_YANK1 + 0.05, "boing", 0.4, 1.5)
    sfx(T_NPLUG1, "click", 0.9, 1.0)
    sfx(T_NPLUG1 + 0.02, "zap", 0.5, 1.1)
    sfx(T_NPLUG1 + 0.12, "charge_ok", 0.7, 1.1)
    sfx(T_YANK1 + 0.1, "gasp", 0.6, 0.85)
    sfx(T_GSEE, "grumble", 0.7, 0.9)
    sfx(T_GREACH0, "whoosh", 0.5, 1.2)
    sfx(T_YANK2, "pop", 0.9, 0.9)
    sfx(T_SW0, "brake_squeal", 0.9, 0.8)
    sfx(T_SW0 + 0.1, "gasp", 0.7, 0.8)
    sfx(T_SW0 + 0.2, "honk", 0.55, 1.35)
    sfx(T_SW0 + 0.25, "whoosh", 0.7, 0.8)
    sfx(T_SW0 + 0.55, "brake_squeal", 0.5, 1.0)
    sfx(T_SQUISH, "splat", 0.8, 1.2)
    sfx(T_SQUISH + 0.02, "bonk", 0.6, 1.1)
    sfx(T_SLD0, "squeak_slide", 0.8, 1.0)
    sfx(T_GRE0, "whoosh", 0.3, 1.6)
    sfx(T_GRE1, "click", 0.9, 0.95)
    sfx(T_GRE1 + 0.12, "charge_ok", 0.6, 1.0)
    sfx(T_PEEL0, "suck", 0.6, 1.2)
    sfx(T_PEEL1, "plop", 0.6, 1.1)
    sfx(T_TW[1], "shine", 0.22, 1.6)
    sfx(5.25, "grumble", 0.4, 1.2)
    # tunnel
    sfx(T_TUN0 - 0.05, "whoosh", 0.9, 0.6)
    sfx(T_TUN0, "wind", 0.5, 0.8)
    fight = [(6.62, "rustle", 0.8), (6.85, "bonk", 0.8), (7.0, "slap", 0.9), (7.13, "boing", 0.6), (7.25, "zap", 0.7),
             (7.42, "squeak", 0.5), (7.58, "pop", 0.7), (7.75, "thud", 0.7), (7.9, "slap", 0.9), (8.05, "bonk", 0.8),
             (8.15, "zap", 0.7), (8.32, "boing", 0.6), (8.45, "rustle", 0.6), (8.6, "click", 0.7), (8.7, "click", 0.7)]
    for tt, nm, gn in fight:
        sfx(tt, nm, gn, 0.9 + 0.2 * ((tt * 7) % 1))
    sfx(7.3, "grumble", 0.5, 1.1)
    sfx(8.2, "squeak", 0.4, 1.5)
    sfx(T_OUT0, "whoosh", 0.8, 0.7)
    sfx(T_OUT1, "shine", 0.4, 1.2)
    sfx(T_BEEP, "error_beep", 0.7, 1.0)
    sfx(T_BEEP + 0.12, "error_beep", 0.7, 1.2)
    sfx(T_Q, "blip_down", 0.5, 1.0)
    sfx(T_LOOKPLUG, "slide_down", 0.35, 1.3)
    sfx(T_LOOKPORT, "gasp", 0.7, 1.0)
    sfx(T_LUNGE0, "zoom", 0.7, 1.2)
    sfx(T_BONK, "bonk", 1.0, 0.85)
    sfx(T_BONK + 0.02, "boing", 0.8, 1.0)
    sfx(T_BONK + 0.3, "tweet", 0.4, 1.2)
    sfx(T_TW[2], "shine", 0.22, 1.6)
    sfx(T_POT1, "pothole", 1.0, 1.0)
    sfx(T_POT1 + 0.04, "whoosh", 0.5, 1.3)
    sfx(T_ROOF, "bonk", 0.9, 1.0)
    sfx(T_ROOF + 0.02, "bonk", 0.8, 1.3)
    sfx(T_LAND, "thud", 0.7, 1.0)
    sfx(T_LAND + 0.05, "squeak_slide", 0.5, 1.5)
    sfx(T_SEE, "ding", 0.8, 1.5)
    sfx(T_SEE + 0.05, "shine", 0.6, 1.2)
    sfx(T_HPLUG, "click", 0.9, 1.1)
    sfx(T_HPLUG + 0.02, "zap", 0.4, 1.2)
    sfx(T_HPLUG + 0.12, "charge_ok", 0.8, 1.15)
    sfx(T_POP0, "boing", 0.6, 1.4)
    sfx(T_POP1, "plop", 0.5, 1.2)
    sfx(T_GPLUG2, "click", 0.9, 0.95)
    sfx(T_GPLUG2 + 0.1, "charge_ok", 0.5, 1.0)
    sfx(T_DOUBLE, "gasp", 0.6, 0.9)
    sfx(T_DOUBLE + 0.05, "blip", 0.4, 1.2)
    sfx(T_COVER1 - 0.1, "tap", 0.6, 1.0)
    sfx(T_COVER1, "innocent_whistle", 0.8, 1.0)
    sfx(T_LEAN0, "creak", 0.5, 1.1)
    sfx(T_POT2, "pothole", 1.0, 1.1)
    sfx(T_POT2 + 0.05, "pop", 0.8, 1.0)
    sfx(T_POT2 + 0.1, "whoosh", 0.5, 1.5)
    sfx(T_CUP, "plop", 0.9, 1.0)
    sfx(T_CUP + 0.03, "fizz", 0.9, 1.0)
    sfx(T_CUP + 0.1, "gasp", 0.5, 0.85)
    sfx(T_FISH1, "splash_small", 0.6, 1.3)
    sfx(T_FISH1 + 0.1, "drip", 0.6, 1.0)
    sfx(T_FISH1 + 0.3, "drip", 0.5, 1.2)
    sfx(T_ZAP, "zap", 1.0, 0.9)
    sfx(T_ZAP + 0.02, "shock", 1.0, 1.0)
    sfx(T_ZAP + 0.1, "crackle", 0.6, 1.1)
    sfx(T_SOOT, "poof", 0.8, 0.9)
    sfx(T_SOOT + 0.05, "power_off", 0.6, 1.0)
    sfx(T_FULL, "ding", 0.9, 1.0)
    sfx(T_FULL + 0.05, "shine", 0.6, 1.3)
    sfx(T_FULL + 0.1, "cheer", 0.25, 1.4)
    sfx(T_WINK, "pop", 0.5, 1.6)
    sfx(T_WINK + 0.1, "grumble", 0.7, 0.75)
