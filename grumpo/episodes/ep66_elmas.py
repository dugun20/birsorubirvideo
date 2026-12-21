"""Grumpo & Nibbo - Episode 66: Midnight museum heist, 1 diamond (60 fps).

Night gallery, two masked thieves, ONE diamond. Structure K (stealth). Ending: both lose (they become the exhibit).
  0. Nibbo dangles upside down on a rope, Grumpo tiptoes in: both grab the same diamond, glare.
  1. Grumpo uses Nibbo as a yo-yo and lifts the gem (the pedestal button pops up, only we notice); the yo-yo comes back: BONK.
  2. The pedestal sinks, red LASERS: frozen poses, a sweat drop goes TSS, the beam burns the rope through.
  3. Tug-of-war while dodging sweeping beams in perfect sync: hop, pancake, hover flat between two beams.
  4. A guard with a flashlight: they turn into marble statues (the gem is Nibbo's torch); Grumpo cheats, light snaps back.
  5. The gem flies up and lands in a laser beam: rainbow! They sway, amazed ... a ray hits the alarm.
  6. The floor lifts them up, a glass dome drops, the gem lands on top, out of reach. Morning: they are the new exhibit;
     everybody films them, somebody hangs a cap on the diamond. Fine: they pose. FLASH.
Hook: "Midnight museum heist:" / "1 DIAMOND!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 19.9
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"
MASK = "#454c6e"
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


def dust(x, y, p, s=1.0, col="#ffffff", st="#b8c8dc"):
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


def steam_puffs(x, y, t, amt, s=1.0):
    if amt <= 0:
        return ""
    o = []
    for k, (dx, ph) in enumerate([(-0.5, 0), (0, 0.33), (0.5, 0.66)]):
        p = (t * 1.6 + ph) % 1
        yy = y - p * 150 * s
        rr = (16 + p * 30) * s
        o.append(f'<circle cx="{x + dx*80*s + math.sin(p*6+k)*12:.1f}" cy="{yy:.1f}" r="{rr:.1f}" fill="#f4f4f4" stroke="#bbb" stroke-width="4" opacity="{amt*(1-p)*0.9:.2f}"/>')
    return "".join(o)


def spark(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = [impact(x, y, p, "#fff27a")]
    for k in range(6):
        a = math.radians(k * 60 + 15)
        d = 20 + 70 * p
        o.append(f'<line x1="{x+math.cos(a)*d*0.5:.1f}" y1="{y+math.sin(a)*d*0.5:.1f}" x2="{x+math.cos(a)*d:.1f}" y2="{y+math.sin(a)*d:.1f}" stroke="#ffd23a" stroke-width="6" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


def sparkle_burst(x, y, p, n=8, R=160):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.radians(k * 360 / n + 10)
        d = 50 + R * eout(p)
        o.append(glint(x + d * math.cos(a), y + d * math.sin(a) * 0.9, min(0.99, p * 1.2), 0.5 + 0.2 * (k % 2)))
    return "".join(o)


# ================================================================ timeline
T_GRAB = 0.45
T_GLARE0, T_GLARE1 = 0.6, 1.25
T_PULL0, T_PULL1, T_REL = 1.35, 1.78, 1.92
T_LIFT0, T_LIFT1 = 2.35, 2.58
T_BONK = 2.95
T_NBACK = 3.2
T_SINK0, T_SINK1 = 3.2, 3.6
T_LASER = 3.7
T_DROP0, T_TSS = 4.25, 4.5
T_GULP = 4.62
T_SNAP, T_NLAND = 4.95, 5.35
T_TUG = 5.6
T_HOP, T_DUCK, T_SQZ0, T_SQZ1 = 6.0, 6.68, 7.36, 7.86
T_LAND = 8.05
T_OFF = 8.2
T_ZIP0, T_ZIP1 = 8.45, 8.75
T_GL0, T_GL1 = 9.0, 9.5
T_NL0, T_NL1 = 9.75, 10.35
T_BACK0, T_BACK1 = 10.48, 11.0
T_GONE = 11.3
T_LON = 12.06
T_DIVE, T_HIT = 11.42, 11.66
T_RAIN = 12.5
T_ALARM = 13.95
T_HUG = 14.15
T_RISE0, T_RISE1 = 14.4, 14.62
T_DOME0, T_DOME = 14.62, 14.92
T_TINK = 15.12
T_LOOK2 = 15.55
T_DAY0, T_DAY1 = 15.95, 16.4
T_CROWD = 16.4
FLASHES = [16.95, 17.2, 17.38, 17.75, 18.1, 18.72]
T_HAT0, T_HAT1 = 17.75, 18.15
T_POSE = 18.95
T_FLASH = 19.28

CX = 550.0
GND = 1640.0
GY = GND - GR
NY = GND - NR
PTOP = 1430.0                  # pedestal top
PL = {"g": 270.0, "n": 836.0}  # plinths
PLT = 1556.0                   # plinth top
PLAT = 1528.0                  # risen platform top
DOME = (278.0, 822.0, 1118.0)
BEAMY = 1300.0                 # single beam in the rainbow part
LAMP = (880.0, 1150.0)


def bump(t, a, d):
    k = seg(t, a, a + d)
    return math.sin(math.pi * k)


# ================================================================ characters
def g_draw(ctx, s, t):
    x, y, rot, sx, sy = s["x"], s["y"], s["rot"], s["sx"], s["sy"]
    lx, ly = s["look"]
    red = s["red"]
    base = mix_hex("#9466e0", "#ff6a52", red)
    o = [grumpo(ctx, x, y, GS, "none", red, "none", s["look"], rot, sx, sy, False, 0, None, s["steam"], t)]
    cid = ctx.uid("mk")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="126"/></clipPath>')
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({GS*sx:.3f} {GS*sy:.3f})">')
    o.append(f'<g clip-path="url(#{cid})"><path fill-rule="evenodd" d="M-134 -12 Q -64 -34 0 -8 Q 64 -34 134 -12 V 44 Q 68 68 0 32 Q -68 68 -134 44Z '
             'M-64 16 a26 28 0 1 0 52 0 a26 28 0 1 0 -52 0Z M12 16 a26 28 0 1 0 52 0 a26 28 0 1 0 -52 0Z" '
             f'fill="{MASK}" stroke="{OL}" stroke-width="5"/><path d="M-120 -8 Q -64 -24 -14 -6" fill="none" stroke="#6c759c" stroke-width="5" stroke-linecap="round"/></g>')
    eyes, brow, mouth = s["face"]
    cover = f'<ellipse cx="-38" cy="16" rx="23" ry="25" fill="{base}"/><ellipse cx="38" cy="16" rx="23" ry="25" fill="{base}"/>'
    if eyes == "wide":
        o.append(f'<ellipse cx="-38" cy="14" rx="25" ry="29" fill="#fff" stroke="{OL}" stroke-width="4"/><ellipse cx="38" cy="14" rx="25" ry="29" fill="#fff" stroke="{OL}" stroke-width="4"/>'
                 f'<circle cx="{-38+lx*11:.1f}" cy="{14+ly*13:.1f}" r="8" fill="{INK}"/><circle cx="{38+lx*11:.1f}" cy="{14+ly*13:.1f}" r="8" fill="{INK}"/>')
    elif eyes == "star":
        for ex in (-38, 38):
            pts = " ".join(f"{ex + (25 if k % 2 == 0 else 11)*math.cos(math.radians(k*36-90)):.1f},{15 + (25 if k % 2 == 0 else 11)*math.sin(math.radians(k*36-90)):.1f}" for k in range(10))
            o.append(f'<ellipse cx="{ex}" cy="14" rx="25" ry="29" fill="#fff" stroke="{OL}" stroke-width="4"/><polygon points="{pts}" fill="#ffb020" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    elif eyes == "closed":
        o.append(cover + f'<path d="M-56 16 q18 14 36 0 M20 16 q18 14 36 0" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>')
    elif eyes == "happy":
        o.append(cover + f'<path d="M-56 24 q18 -22 36 0 M20 24 q18 -22 36 0" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    elif eyes == "tight":
        o.append(cover + f'<path d="M-54 2 l28 14 l-28 14 M54 2 l-28 14 l28 14" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    elif eyes == "x":
        o.append(cover + f'<path d="M-52 2 l28 28 M-24 2 l-28 28 M24 2 l28 28 M52 2 l-28 28" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    elif eyes == "half":
        o.append(f'<path d="M-62 12 a24 26 0 0 1 48 0z M14 12 a24 26 0 0 1 48 0z" fill="{base}"/><path d="M-60 12 h44 M16 12 h44" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
    elif eyes == "wink":
        o.append(f'<ellipse cx="38" cy="16" rx="23" ry="25" fill="{base}"/><path d="M20 20 q18 -16 36 0" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    b = {"mad": "M-80 -46 Q -50 -34 -20 -18 M80 -46 Q 50 -34 20 -18", "up": "M-74 -48 Q -44 -64 -16 -48 M74 -48 Q 44 -64 16 -48",
         "sad": "M-74 -30 Q -46 -44 -18 -56 M74 -30 Q 46 -44 18 -56", "flat": "M-74 -40 Q -44 -36 -18 -30 M74 -40 Q 44 -36 18 -30",
         "sly": "M-78 -30 Q -48 -26 -18 -20 M74 -52 Q 44 -64 16 -44"}[brow]
    o.append(f'<path d="{b}" fill="none" stroke="{INK}" stroke-width="17" stroke-linecap="round"/>')
    j = math.sin(t * 34)
    m = {"frown": f'<path d="M-32 84 q32 -24 64 0" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>',
         "flat": f'<path d="M-28 78 h56" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>',
         "smirk": f'<path d="M-28 72 q34 22 62 -10" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>',
         "o": f'<ellipse cx="0" cy="84" rx="20" ry="24" fill="#4a0a14" stroke="{INK}" stroke-width="8"/>',
         "oo": f'<ellipse cx="0" cy="80" rx="11" ry="12" fill="#4a0a14" stroke="{INK}" stroke-width="7"/>',
         "grit": f'<rect x="-42" y="62" width="84" height="34" rx="12" fill="#fff" stroke="{INK}" stroke-width="8"/><path d="M-40 79 h80 M-14 64 v30 M14 64 v30" stroke="{INK}" stroke-width="4"/>',
         "wavy": f'<path d="M-34 82 q8 -12 17 0 t17 0 t17 0 t17 0" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>',
         "laugh": f'<path d="M-46 {58+j:.1f} Q 0 {132+4*j:.1f} 46 {58+j:.1f} Z" fill="#4a0a14" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/><path d="M-20 {96+2*j:.1f} q20 -14 40 0 q-20 12 -40 0z" fill="#ff6a7a"/>',
         "grin": f'<path d="M-46 60 Q 0 122 46 60 Z" fill="#fff" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/><path d="M-34 78 h68" stroke="{INK}" stroke-width="4"/>'}[mouth]
    o.append(m)
    if s["blush"]:
        o.append('<ellipse cx="-82" cy="66" rx="17" ry="9" fill="#ff7fa0" opacity="0.6"/><ellipse cx="82" cy="66" rx="17" ry="9" fill="#ff7fa0" opacity="0.6"/>')
    o.append('</g>')
    return "".join(o)


def n_draw(ctx, s, t):
    x, y, rot, sx, sy = s["x"], s["y"], s["rot"], s["sx"], s["sy"]
    lx, ly = s["look"]
    f = NR / 48 * 1.05
    d = "#2a1a10"
    o = [nibbo(ctx, x, y, NR, "none", rot=rot, sx=sx, sy=sy)]
    cid = ctx.uid("mk")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="44"/></clipPath>')
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({f*sx:.3f} {f*sy:.3f})">')
    if s["harness"]:
        o.append(f'<g clip-path="url(#{cid})"><path d="M-50 30 Q 0 42 50 30" fill="none" stroke="{OL}" stroke-width="9"/><path d="M-50 30 Q 0 42 50 30" fill="none" stroke="#d8553a" stroke-width="5.5"/></g>')
    o.append(f'<g clip-path="url(#{cid})"><path fill-rule="evenodd" d="M-48 -15 Q -22 -21 0 -12 Q 22 -21 48 -15 V 6 Q 22 13 0 3 Q -22 13 -48 6Z '
             'M-24 -4.5 a10 11 0 1 0 20 0 a10 11 0 1 0 -20 0Z M4 -4.5 a10 11 0 1 0 20 0 a10 11 0 1 0 -20 0Z" '
             f'fill="{MASK}" stroke="{OL}" stroke-width="2"/><path d="M-42 -14 Q -22 -18 -6 -12" fill="none" stroke="#6c759c" stroke-width="2" stroke-linecap="round"/></g>')
    eyes, brow, mouth = s["face"]
    if eyes in ("open", "wide", "wink"):
        ry = 9.5 if eyes == "wide" else 7.5
        for k, ex in enumerate((-14, 14)):
            if eyes == "wink" and k == 1:
                o.append(f'<path d="M7 -3 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
                continue
            o.append(f'<ellipse cx="{ex+lx*3.4:.1f}" cy="{-4.5+ly*3:.1f}" rx="5.6" ry="{ry}" fill="{d}"/><circle cx="{ex+2+lx*3.4:.1f}" cy="{-7.5+ly*3:.1f}" r="2.2" fill="#fff"/>')
    elif eyes == "star":
        for ex in (-14, 14):
            pts = " ".join(f"{ex + (10 if k % 2 == 0 else 4.4)*math.cos(math.radians(k*36-90)):.1f},{-4 + (10 if k % 2 == 0 else 4.4)*math.sin(math.radians(k*36-90)):.1f}" for k in range(10))
            o.append(f'<polygon points="{pts}" fill="#fff" stroke="{d}" stroke-width="2" stroke-linejoin="round"/>')
    elif eyes == "closed":
        o.append(f'<path d="M-21 -5 q7 6 14 0 M7 -5 q7 6 14 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif eyes == "happy":
        o.append(f'<path d="M-21 -1 q7 -10 14 0 M7 -1 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif eyes == "tight":
        o.append(f'<path d="M-20 -10 l10 6 l-10 6 M20 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    elif eyes == "half":
        o.append(f'<ellipse cx="{-14+lx*3.4:.1f}" cy="-3" rx="5.6" ry="5" fill="{d}"/><ellipse cx="{14+lx*3.4:.1f}" cy="-3" rx="5.6" ry="5" fill="{d}"/><path d="M-22 -7 h16 M6 -7 h16" stroke="{d}" stroke-width="3.6" stroke-linecap="round"/>')
    bb = {"mad": "M-25 -24 l15 7 M25 -24 l-15 7", "sad": "M-24 -19 l12 -6 M24 -19 l-12 -6", "up": "M-22 -24 q7 -5 13 -1 M22 -24 q-7 -5 -13 -1", None: None}[brow]
    if bb:
        o.append(f'<path d="{bb}" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    j = math.sin(t * 34)
    o.append({"smile": f'<path d="M-9 14 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>',
              "open": f'<path d="M-13 12 q13 {20+j:.1f} 26 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>',
              "o": f'<ellipse cx="0" cy="20" rx="8" ry="10" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>',
              "oo": f'<ellipse cx="0" cy="17" rx="4.5" ry="5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>',
              "wavy": f'<path d="M-12 17 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>',
              "frown": f'<path d="M-8 20 q8 -6 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>',
              "flat": f'<path d="M-8 17 h16" stroke="{d}" stroke-width="4" stroke-linecap="round"/>',
              "grit": f'<rect x="-11" y="12" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/><path d="M-10 17.5 h20 M0 13 v9" stroke="{d}" stroke-width="1.6"/>'}[mouth])
    o.append('<ellipse cx="-29" cy="15" rx="7.5" ry="4.5" fill="#ff7fa0" opacity="0.6"/><ellipse cx="29" cy="15" rx="7.5" ry="4.5" fill="#ff7fa0" opacity="0.6"/></g>')
    return "".join(o)


def base_state(x, y, face, hands=()):
    return dict(x=x, y=y, rot=0.0, sx=1.0, sy=1.0, face=face, hands=list(hands), look=(0.0, 0.0), red=0.0, steam=0.0,
                blush=False, harness=False, marble=False, stars=False)


# ================================================================ beams that move in the dodge part
def low_beam(t):
    y = 1652.0
    y -= 150 * bump(t, T_HOP - 0.17, 0.44)
    if T_SQZ0 - 0.2 <= t < T_SQZ1 + 0.2:
        y = lerp(1652, 1484, eio(seg(t, T_SQZ0 - 0.2, T_SQZ0)) * (1 - eio(seg(t, T_SQZ1, T_SQZ1 + 0.16))))
    return y


def high_beam(t):
    y = 1090.0
    y += 420 * (eio(seg(t, T_DUCK - 0.2, T_DUCK)) * (1 - eio(seg(t, T_DUCK + 0.22, T_DUCK + 0.42))))
    y += 236 * (eio(seg(t, T_SQZ0 - 0.2, T_SQZ0)) * (1 - eio(seg(t, T_SQZ1, T_SQZ1 + 0.16))))
    return y


def dodge(t):
    """(dy, sx, sy, mode) shared body motion while dodging; feet stay on GND when dy = 0."""
    if T_HOP - 0.2 <= t < T_HOP + 0.42:
        h = bump(t, T_HOP - 0.16, 0.46)
        a = bump(t, T_HOP - 0.24, 0.1)
        return -188 * h, 1 + 0.12 * a - 0.06 * h, 1 - 0.16 * a + 0.08 * h, "hop"
    if T_DUCK - 0.2 <= t < T_DUCK + 0.45:
        k = eio(seg(t, T_DUCK - 0.16, T_DUCK - 0.02)) * (1 - eback(seg(t, T_DUCK + 0.24, T_DUCK + 0.44)))
        return 0, 1 + 0.36 * k, 1 - 0.62 * k, "duck"
    if T_SQZ0 - 0.24 <= t < T_LAND + 0.2:
        k = eout(seg(t, T_SQZ0 - 0.22, T_SQZ0)) * (1 - ein(seg(t, T_SQZ1, T_LAND)))
        f = eio(seg(t, T_SQZ0 - 0.14, T_SQZ0)) * (1 - eio(seg(t, T_SQZ1, T_SQZ1 + 0.12)))
        sq = bump(t, T_LAND, 0.2)
        return -180 * k, 1 + 0.34 * f + 0.14 * sq, 1 - 0.54 * f - 0.2 * sq, "sqz"
    return 0, 1.0, 1.0, None


# ================================================================ gem
def gem_state(t):
    """x, y, rot, scale"""
    if t < T_LIFT0:
        return CX, PTOP - 44, 0, 1.0
    if t < T_BONK:
        p = eio(seg(t, T_LIFT0, T_LIFT1))
        return lerp(CX, 330, p), lerp(PTOP - 44, 1352, p) - 30 * math.sin(math.pi * p) + 5 * math.sin(t * 14) * p, 6 * math.sin(t * 9) * p, 1.0
    if t < T_TUG:
        n = n_state(t)
        a = math.radians(n["rot"])
        q = eout(seg(t, T_BONK, T_BONK + 0.1))
        w = eio(seg(t, T_TUG - 0.2, T_TUG))
        gx, gy = n["x"] - math.sin(a) * 66, n["y"] + math.cos(a) * 66
        return lerp(lerp(330, gx, q), 520, w), lerp(lerp(1352, gy, q), 1500, w), n["rot"] - 180 if t < T_SNAP else n["rot"], 0.9
    if t < T_ZIP0:
        dy, sx, sy, m = dodge(t)
        w = 26 * math.sin(t * 11) if m != "sqz" else 6 * math.sin(t * 20)
        y = 1500 + dy * 1.02
        if m == "duck":
            y = lerp(1500, 1592, (1 - sy) / 0.62)
        if m == "sqz":
            y = lerp(1500, 1404, min(1, -dy / 180))
        return 545 + w, y, 14 * math.sin(t * 11), 1.0 if m not in ("duck", "sqz") else 0.86
    if t < T_HIT:
        n = n_state(t)
        h = n["hands"][1]
        q = eio(seg(t, T_ZIP0, T_ZIP0 + 0.12))
        return lerp(545, h[0], q), lerp(1500, h[1] - 44, q), 0, 1.0
    if t < T_RAIN:
        p = seg(t, T_HIT, T_RAIN)
        x = lerp(PL["n"] + 78, CX, eout(p) * 0.6 + p * 0.4)
        y0, y1 = 1236, BEAMY
        y = lerp(y0, y1, p) - 4 * 215 * p * (1 - p)
        return x, y, 720 * p, 1.0
    if t < T_ALARM:
        sw = math.sin((t - T_RAIN) * 6.0) * seg(t, T_RAIN, T_RAIN + 0.3)
        return CX + 10 * sw, BEAMY, 12 * sw, 1.08
    if t < T_RISE1 - 0.05:
        p = eio(seg(t, T_ALARM + 0.05, T_HUG))
        return CX, lerp(BEAMY, 1440, p) - 110 * eout(seg(t, T_RISE0, T_RISE1)), 0, 1.0
    top = DOME[2] - 40
    if t < T_TINK:
        p = seg(t, T_RISE1 - 0.05, T_TINK)
        return CX, lerp(1330, top, p) - 4 * 250 * p * (1 - p) * (1 - 0.35 * p), 360 * p, 1.0
    b = 16 * abs(math.sin((t - T_TINK) * 14)) * (1 - seg(t, T_TINK, T_TINK + 0.4))
    return CX, top - b, 5 * math.sin(t * 24) * (1 - seg(t, T_TINK, T_TINK + 0.45)), 1.0


def gem_svg(x, y, rot=0, s=1.0, glow=1.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f})"><circle r="{120*s:.0f}" fill="url(#gemglow)" opacity="{glow:.2f}"/></g>',
         f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">',
         f'<path d="M-34 -40 H34 L60 -8 L0 46 L-60 -8Z" fill="#5fd8f5" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>',
         '<path d="M-34 -40 L-60 -8 H-26Z" fill="#c9f6ff"/><path d="M-34 -40 L-26 -8 L0 -40Z" fill="#8fe8fb"/><path d="M0 -40 L-26 -8 H26Z" fill="#e8fcff"/>'
         '<path d="M0 -40 L26 -8 L34 -40Z" fill="#8fe8fb"/><path d="M34 -40 L60 -8 H26Z" fill="#43bfe6"/>'
         '<path d="M-60 -8 H-26 L0 46Z" fill="#8fe8fb"/><path d="M-26 -8 H26 L0 46Z" fill="#b8f2ff"/><path d="M26 -8 H60 L0 46Z" fill="#2fa3d2"/>',
         '<path d="M-60 -8 H60 M-34 -40 L-26 -8 L0 -40 L26 -8 L34 -40 M-26 -8 L0 46 L26 -8" fill="none" stroke="#1f7fae" stroke-width="2.5" stroke-linejoin="round"/>'
         '<path d="M-24 -32 h20" stroke="#fff" stroke-width="5" stroke-linecap="round"/></g>']
    return "".join(o)


# ================================================================ states
def g_state(t):
    X0 = 288.0
    if t < T_GRAB + 0.1:                      # tiptoe in, reach
        p = eio(seg(t, -0.25, T_GRAB))
        x = lerp(262, X0 + 6, p)
        s = base_state(x, GY - 14 * abs(math.sin(t * 14)) * (1 - p), ("open", "sly", "smirk"),
                       [(x - 60, GY - 60 + 6 * math.sin(t * 14)), (lerp(x + 170, CX - 52, p), lerp(1420, 1392, p))])
        s["rot"], s["look"] = 5, (1, -0.4)
        return s
    if t < T_PULL0:                           # glare
        w = 3 * math.sin(t * 42) * seg(t, T_GLARE0, T_GLARE0 + 0.2)
        s = base_state(X0 + 6 + w, GY, ("open", "mad", "grit" if t > 0.8 else "frown"), [(190, 1490), (CX - 52, 1392)])
        s["rot"], s["look"] = 5, (0.8, -1)
        return s
    if t < T_REL:                             # pull the yo-yo
        p = eio(seg(t, T_PULL0, T_PULL0 + 0.14))
        n = n_state(t)
        s = base_state(X0, GY + 4, ("open", "sly", "smirk"), [(n["x"] - 96, n["y"] + 34), (n["x"] - 20, n["y"] + 104)])
        s["look"], s["rot"] = (0.8, -1), -8 * p
        k = seg(t, T_PULL0 + 0.1, T_PULL1)
        s["sx"], s["sy"] = 1 + 0.06 * k, 1 - 0.08 * k
        if t > T_PULL1 - 0.1:
            s["face"] = ("open", "mad", "grin")
        return s
    if t < T_BONK:                            # laugh, take the gem, hold it up
        p = eio(seg(t, T_REL + 0.2, T_LIFT0))
        x = lerp(X0, 372, p) if t < T_LIFT0 else lerp(372, 330, eio(seg(t, T_LIFT0, T_LIFT1)))
        s = base_state(x, GY, ("happy", "up", "laugh"))
        if t < T_REL + 0.2:
            s["face"], s["look"] = ("open", "up", "grin"), (0.7, -1)
            s["hands"] = [(x - 110, 1430), (x + 110, 1400)]
        elif t < T_LIFT0:
            s["face"], s["look"] = ("open", "sly", "smirk"), (1, -0.5)
            s["hands"] = [(lerp(x, CX - 52, p) - 20 * (1 - p), 1400), (lerp(x + 110, CX + 40, p), lerp(1400, 1412, p))]
        else:
            gx, gy, _, _ = gem_state(t)
            s["hands"] = [(gx - 58, gy + 8), (gx + 58, gy + 8)]
            s["y"] = GY - 16 * abs(math.sin((t - T_LIFT0) * 12)) * (t > T_LIFT1)
            s["look"] = (0, -1)
            s["blush"] = True
        return s
    if t < T_LASER:                           # bonked, dizzy, then notices
        p = eout(seg(t, T_BONK, T_BONK + 0.3))
        x = lerp(330, X0 - 26, p)
        s = base_state(x, GY, ("tight", "sad", "grit"), [(x - 120, 1470), (x + 95, 1440)])
        s["sx"], s["sy"] = squash(t, T_BONK, 0.28, 0.34)
        s["rot"] = -12 * math.sin(math.pi * seg(t, T_BONK, T_BONK + 0.4))
        s["y"] = GND - GR * s["sy"]
        if t > T_SINK0 + 0.08:
            s["face"], s["look"] = ("wide", "up", "oo"), (1, 0.3)
            s["hands"] = [(x - 100, 1560), (x + 110, 1545)]
        return s
    if t < T_SNAP:                            # frozen between lasers
        j = 1.6 * math.sin(t * 60)
        s = base_state(X0 - 6 + j, GY + 1, ("wide", "up", "grit"), [(184 + j, 1424), (362, 1404)])
        s["rot"], s["look"] = -13, (0.9, -0.5)
        s["sx"], s["sy"] = 0.96, 1.0
        if t > T_GULP:
            s["face"] = ("wide", "sad", "wavy")
            s["sy"] = 1 - 0.05 * bump(t, T_GULP, 0.2)
        return s
    if t < T_ZIP0:                            # tug + synchronous dodging
        x = X0 + 24
        if t < T_TUG:
            p = eio(seg(t, T_NLAND - 0.05, T_TUG))
            s = base_state(lerp(X0 - 6, x, p), GY, ("open", "mad", "frown"), [(200, 1500), (lerp(400, 590, p), lerp(1460, 1500, p))])
            s["look"], s["rot"] = (1, 0.1), lerp(-13, 4, p)
            if t < T_NLAND:
                s["face"] = ("wide", "up", "oo")
            return s
        dy, sx, sy, m = dodge(t)
        gx, gy, _, _ = gem_state(t)
        w = 10 * math.sin(t * 11) if m not in ("sqz",) else 0
        s = base_state(x + w - (24 if m in ("duck", "sqz") else 0) * (sx - 1) * 3, GND - GR * sy + dy, ("open", "mad", "grit"),
                       [(gx - 46, gy - 14), (gx - 34, gy + 18)])
        s["sx"], s["sy"], s["rot"] = sx, sy, (-5 + 4 * math.sin(t * 11)) if not m else 0
        s["look"] = (1, 0)
        if m == "hop":
            s["face"], s["look"] = ("wide", "up", "oo"), (0.2, 1)
        elif m == "duck" and sy < 0.8:
            s["face"], s["look"] = ("wide", "up", "flat"), (0.1, -1)
        elif m == "sqz" and sy < 0.8:
            s["face"], s["look"] = ("wide", "up", "wavy"), (1 if t > T_SQZ0 + 0.2 else 0, 0)
        elif t > T_LAND:
            s["face"], s["look"] = ("wide", "up", "oo"), (-1, 0) if t > T_OFF + 0.05 else (1, 0)
        return s
    if t < T_DIVE:                            # statue
        p = eio(seg(t, T_ZIP0, T_ZIP1))
        x, y = lerp(X0 + 24, PL["g"], p), lerp(GY, PLT - GR, p) - 90 * math.sin(math.pi * p)
        s = base_state(x, y, ("wide", "up", "oo"), [(x - 100, y + 60), (x + 100, y + 60)])
        if t < T_ZIP1:
            s["rot"] = -360 * p
            return s
        cheat = eio(seg(t, T_NL0 + 0.15, T_NL1 + 0.05)) if t < T_BACK0 else 1.0
        if t > T_GONE - 0.1:
            cheat = 1.0
        s = base_state(PL["g"], PLT - GR, ("closed", "flat", "flat"))
        s["hands"] = [(PL["g"] - 118, PLT - 70), (PL["g"] + 44, PLT - 40)]
        s["marble"] = True
        if t < T_ZIP1 + 0.12:
            s["sx"], s["sy"] = squash(t, T_ZIP1, 0.14, 0.2)
        if cheat > 0:
            lean = cheat
            s["x"] = PL["g"] + 74 * lean
            s["rot"] = 17 * lean
            s["hands"] = [(PL["g"] - 90, lerp(PLT - 70, PLT - 190, lean)), (lerp(PL["g"] + 44, 700, lean), lerp(PLT - 40, 1290, lean) + (4 * math.sin(t * 30) if t < T_BACK0 else 0))]
            s["face"], s["look"] = ("open", "sly", "smirk"), (1, -0.6)
            s["marble"] = t >= T_BACK0 and t < T_GONE - 0.12
            if s["marble"]:
                s["face"] = ("half", "flat", "flat")
        elif t > T_GL1 + 0.1:
            s["marble"] = False
            s["face"], s["look"] = ("open", "sly", "flat"), (1, -0.4)
        return s
    if t < T_RAIN:                            # dive, bonk, then look up from the floor
        if t < T_HIT:
            p = ein(seg(t, T_DIVE, T_HIT)) * 0.6 + 0.4 * seg(t, T_DIVE, T_HIT)
            x, y = lerp(PL["g"] + 74, 668, p), lerp(PLT - GR, 1400, p) - 40 * math.sin(math.pi * p)
            s = base_state(x, y, ("open", "mad", "grin"), [(x + 120, y - 50), (x + 126, y + 20)])
            s["rot"], s["look"], s["sx"], s["sy"] = 24, (1, -0.6), 1.1, 0.92
            return s
        p = seg(t, T_HIT, T_HIT + 0.36)
        x = lerp(668, 380, eout(p))
        y = lerp(1400, GY, ein(p) * 0.7 + 0.3 * p) - 40 * math.sin(math.pi * p)
        gx, gy, _, _ = gem_state(t)
        s = base_state(x, y, ("wide", "up", "o"), [(x - 70, y - 160), (x + 80, y - 150)])
        s["rot"] = -30 * math.sin(math.pi * p)
        s["look"] = (cl((gx - x) / 200, -1, 1), -1)
        q = eio(seg(t, T_RAIN - 0.35, T_RAIN))
        s["hands"] = [(lerp(x - 70, CX - 62, q), lerp(y - 160, BEAMY + 46, q)), (lerp(x + 80, CX - 16, q), lerp(y - 150, BEAMY + 66, q))]
        sx, sy = squash(t, T_HIT + 0.36, 0.22, 0.24)
        s["sx"], s["sy"] = sx, sy
        s["y"] += GR * (1 - sy)
        return s
    if t < T_ALARM:                           # rainbow
        sw = math.sin((t - T_RAIN) * 6.0)
        gx, gy, _, _ = gem_state(t)
        s = base_state(380 + 12 * sw, GY - 10 * abs(sw), ("star" if t > T_RAIN + 0.25 else "wide", "up", "laugh" if t > T_RAIN + 0.5 else "o"),
                       [(gx - 62, gy + 40), (gx - 18, gy + 60)])
        s["rot"], s["look"], s["blush"] = 9 * sw, (0.6, -1), True
        return s
    lift = (GND - PLAT) * eback(seg(t, T_RISE0, T_RISE1)) if t >= T_RISE0 else 0
    if t < T_DAY0 + 0.25:
        p = eio(seg(t, T_ALARM + 0.03, T_HUG))
        x = lerp(380, 440, p)
        if t > T_DOME - 0.25:
            x = lerp(440, 418, eio(seg(t, T_DOME - 0.25, T_DOME)))
        s = base_state(x + 2 * math.sin(t * 50) * (t < T_DOME), GY - lift, ("wide", "sad", "wavy"), [(CX - 46, 1440 - lift), (CX - 20, 1476 - lift)])
        s["look"] = (0.3 * math.sin(t * 20), -0.2)
        s["sx"], s["sy"] = squash(t, T_RISE1, 0.24, 0.2)
        s["y"] += GR * (1 - s["sy"])
        if t > T_RISE1:
            s["look"], s["face"] = (0.3, -1), ("wide", "up", "o")
            s["hands"] = [(x - 70, PLAT - 250), (x + 86, PLAT - 262)]
        if t > T_DOME:
            jm = 5 * abs(math.sin(t * 22)) if t < T_LOOK2 - 0.1 else 0
            s["hands"] = [(x - 62, PLAT - 292 - jm), (x + 74, PLAT - 300 + jm)]
        if t > T_LOOK2:
            s["face"], s["look"] = ("half", "flat", "flat"), (1, 0)
            s["hands"] = [(x - 96, PLAT - 60), (x + 60, PLAT - 40)]
        return s
    # ---- day: exhibit
    x, y = 418, PLAT - GR
    s = base_state(x, y, ("closed", "flat", "flat"), [(x - 96, PLAT - 60), (x + 70, PLAT - 46)])
    if t > T_CROWD + 0.2:
        s["face"], s["look"] = ("wide", "up", "oo"), (0, 1)
    if t > FLASHES[0]:
        k = seg(t, FLASHES[0], FLASHES[0] + 0.5)
        s["face"], s["look"] = ("open", "mad", "grit"), (0, 0.8)
        s["red"], s["steam"] = 0.75 * k, 0.8 * k
        s["hands"] = [(x - 100, y - 30), (x + 98, y - 20)]
        s["x"] += 2 * math.sin(t * 40)
        tt = t * 15
        s["hands"] = [(x - 84, y - 60 + 14 * math.sin(tt)), (x + 84, y - 60 - 14 * math.sin(tt))]
    if t > T_HAT1 + 0.05:
        s["face"], s["look"] = ("wide", "up", "o"), (0.6, -1)
        s["red"], s["steam"] = 0.75 * (1 - seg(t, T_HAT1, T_HAT1 + 0.25)), 0
        s["hands"] = [(x - 96, PLAT - 60), (x + 80, PLAT - 50)]
        s["x"] = x
    if t > T_HAT1 + 0.42:
        s["face"], s["look"] = ("half", "flat", "flat"), (0, 0)
    if t > T_POSE:
        k = eback(seg(t, T_POSE, T_POSE + 0.14))
        s["face"], s["look"], s["blush"] = ("wink", "sly", "grin"), (0, 0.2), True
        s["rot"] = 9 * k
        s["hands"] = [(x - 90, y - 70 * k), (x + 40, y + 96)]
        s["sx"], s["sy"] = squash(t, T_POSE, 0.24, 0.14)
        s["y"] = PLAT - GR * s["sy"]
    return s


def n_state(t):
    if t < T_REL:                             # dangling upside down
        y = lerp(1120, 1192, eout(seg(t, -0.1, 0.35))) + 4 * math.sin(t * 5)
        s = base_state(CX, y, ("open", None, "open"), [(CX - 26, 1376), (CX + 46, 1382)])
        s["rot"], s["harness"], s["look"] = 180 + 3 * math.sin(t * 4), True, (0, -1)
        if t > T_GRAB + 0.1:
            w = 3 * math.sin(t * 38)
            s["x"] += w
            s["face"], s["look"] = ("open", "mad", "frown"), (0.9, -0.9)
        if t > T_PULL0:
            p = eio(seg(t, T_PULL0 + 0.05, T_PULL1))
            s["x"], s["y"] = lerp(CX, 474, p), lerp(1192, 1306, p) + 3 * math.sin(t * 50) * p
            s["face"], s["look"] = ("wide", "sad", "wavy"), (0.4, 0.5)
            s["sx"], s["sy"] = 1 - 0.1 * p, 1 + 0.12 * p
            s["hands"] = [(s["x"] + 116, s["y"] + 50), (s["x"] + 122, s["y"] - 30)]
        return s
    if t < T_BONK:                            # yo-yo
        if t < 2.45:
            p = eout(seg(t, T_REL, 2.3))
            x, y = lerp(474, CX, p), lerp(1306, 330, p)
        else:
            p = ein(seg(t, 2.62, T_BONK))
            x, y = lerp(CX, 400, p), lerp(330, 1222, p)
        s = base_state(x, y, ("wide", "up", "o"), [(x - 60, y + 150), (x + 60, y + 150)])
        s["rot"], s["harness"], s["sx"], s["sy"] = 180, True, 0.86, 1.18
        if t > 2.45:
            s["face"], s["hands"] = ("open", "mad", "open"), [(x - 60, y + 130), (x + 50, y + 130)]
            s["look"] = (0, -1)
        return s
    if t < T_SNAP:                            # back up with the gem
        p = eback(seg(t, T_BONK + 0.04, T_NBACK + 0.05))
        x, y = lerp(400, CX, p), lerp(1222, 1250, p)
        s = base_state(x, y, ("happy", None, "open"))
        s["rot"], s["harness"] = 180 + 14 * math.sin((t - T_BONK) * 9) * (1 - seg(t, T_BONK, T_LASER)), True
        a = math.radians(s["rot"])
        gx, gy = x - math.sin(a) * 66, y + math.cos(a) * 66
        s["hands"] = [(gx - 56, gy + 6), (gx + 56, gy + 6)]
        s["sx"], s["sy"] = squash(t, T_BONK, 0.25, 0.3)
        if t > T_SINK0 + 0.12:
            s["face"], s["look"] = ("wide", "up", "oo"), (0, -1)
        if t >= T_LASER:
            s["x"] += 1.3 * math.sin(t * 63)
            s["face"], s["look"] = ("wide", "sad", "grit"), (math.sin(t * 7) * 0.8, 0)
        if t > T_GULP:
            s["face"], s["look"] = ("wide", "sad", "wavy"), (0, 1)
        return s
    if t < T_TUG:                             # rope burnt through: fall + flip
        p = seg(t, T_SNAP + 0.04, T_NLAND)
        x, y = lerp(CX, 752, p), lerp(1250, NY, ein(p) * 0.75 + 0.25 * p) - 60 * math.sin(math.pi * p)
        s = base_state(x, y, ("wide", "up", "o"))
        s["rot"], s["harness"] = 180 + 180 * eio(p), True
        sx, sy = squash(t, T_NLAND, 0.24, 0.3)
        s["sx"], s["sy"] = sx, sy
        s["y"] += NR * (1 - sy)
        a = math.radians(s["rot"])
        gx, gy = s["x"] - math.sin(a) * 66, s["y"] + math.cos(a) * 66
        s["hands"] = [(gx - 54, gy + 6), (gx + 54, gy + 6)]
        if t > T_NLAND + 0.06:
            s["face"], s["look"] = ("open", None, "smile"), (-1, 0.2)
        return s
    if t < T_ZIP0:
        x = 752
        dy, sx, sy, m = dodge(t)
        gx, gy, _, _ = gem_state(t)
        w = 10 * math.sin(t * 11) if m != "sqz" else 0
        s = base_state(x + w + (24 if m in ("duck", "sqz") else 0) * (sx - 1) * 3, GND - NR * sy + dy, ("tight", "mad", "grit"),
                       [(gx + 46, gy - 14), (gx + 34, gy + 18)])
        s["sx"], s["sy"], s["rot"], s["harness"] = sx, sy, (5 + 4 * math.sin(t * 11)) if not m else 0, True
        if m == "hop":
            s["face"], s["look"] = ("wide", "up", "oo"), (0, 1)
        elif m == "duck" and sy < 0.8:
            s["face"], s["look"] = ("wide", "up", "flat"), (0, -1)
        elif m == "sqz" and sy < 0.8:
            s["face"], s["look"] = ("wide", "sad", "wavy"), (-1 if t > T_SQZ0 + 0.2 else 0, 0)
        elif t > T_LAND:
            s["face"], s["look"] = ("wide", "up", "oo"), (-1, 0)
        return s
    if t < T_HIT:                             # statue with the gem as a torch
        p = eio(seg(t, T_ZIP0, T_ZIP1))
        x, y = lerp(752, PL["n"], p), lerp(NY, PLT - NR, p) - 90 * math.sin(math.pi * p)
        s = base_state(x, y, ("closed", None, "flat"), [(lerp(x - 90, x - 104, p), y + 30), (lerp(x - 160, x + 78, p), lerp(1540, 1280, p))])
        if t < T_ZIP1:
            s["face"], s["rot"] = ("wide", "up", "oo"), 360 * p
            return s
        s["marble"] = t < T_GONE - 0.12
        if t < T_ZIP1 + 0.14:
            s["sx"], s["sy"] = squash(t, T_ZIP1, 0.14, 0.2)
        if not s["marble"]:
            s["face"], s["look"] = ("open", None, "smile"), (0.7, 0)
            s["sy"] = 1 - 0.04 * bump(t, T_GONE - 0.1, 0.25)
        return s
    if t < T_RAIN:
        p = seg(t, T_HIT, T_HIT + 0.4)
        x = PL["n"] + 26 * math.sin(math.pi * p) - 112 * eio(p)
        y = lerp(PLT - NR, NY, ein(p)) - 70 * math.sin(math.pi * p)
        gx, gy, _, _ = gem_state(t)
        s = base_state(x, y, ("wide", "up", "o"), [(x - 80, y - 150), (x + 70, y - 160)])
        s["rot"], s["look"] = 34 * math.sin(math.pi * p), (cl((gx - x) / 200, -1, 1), -1)
        q = eio(seg(t, T_RAIN - 0.35, T_RAIN))
        s["hands"] = [(lerp(x - 80, CX + 16, q), lerp(y - 150, BEAMY + 66, q)), (lerp(x + 70, CX + 62, q), lerp(y - 160, BEAMY + 46, q))]
        sx, sy = squash(t, T_HIT + 0.4, 0.22, 0.24)
        s["sx"], s["sy"] = sx, sy
        s["y"] += NR * (1 - sy)
        return s
    if t < T_ALARM:
        sw = math.sin((t - T_RAIN) * 6.0)
        gx, gy, _, _ = gem_state(t)
        s = base_state(724 + 12 * sw, NY - 10 * abs(sw), ("star" if t > T_RAIN + 0.25 else "wide", "up", "open" if t > T_RAIN + 0.5 else "o"),
                       [(gx + 18, gy + 60), (gx + 62, gy + 40)])
        s["rot"], s["look"] = 9 * sw, (-0.6, -1)
        return s
    lift = (GND - PLAT) * eback(seg(t, T_RISE0, T_RISE1)) if t >= T_RISE0 else 0
    if t < T_DAY0 + 0.25:
        p = eio(seg(t, T_ALARM + 0.03, T_HUG))
        x = lerp(724, 660, p)
        if t > T_DOME - 0.25:
            x = lerp(660, 684, eio(seg(t, T_DOME - 0.25, T_DOME)))
        s = base_state(x + 2 * math.sin(t * 47) * (t < T_DOME), NY - lift, ("wide", "sad", "wavy"), [(CX + 20, 1476 - lift), (CX + 46, 1440 - lift)])
        s["look"] = (0.4 * math.sin(t * 17), -0.2)
        s["sx"], s["sy"] = squash(t, T_RISE1, 0.24, 0.2)
        s["y"] += NR * (1 - s["sy"])
        if t > T_RISE1:
            s["look"], s["face"] = (-0.4, -1), ("wide", "up", "o")
            s["hands"] = [(x - 84, PLAT - 250), (x + 66, PLAT - 240)]
        if t > T_DOME:
            jm = 5 * abs(math.sin(t * 22)) if t < T_LOOK2 - 0.1 else 0
            s["hands"] = [(x - 74, PLAT - 296 + jm), (x + 60, PLAT - 286 - jm)]
        if t > T_LOOK2:
            s["face"], s["look"] = ("open", "sad", "wavy"), (-1, 0)
            s["hands"] = [(x - 58, PLAT - 40), (x + 90, PLAT - 60)]
        return s
    x, y = 684, PLAT - NR
    s = base_state(x, y, ("closed", None, "flat"), [(x - 60, PLAT - 40), (x + 90, PLAT - 60)])
    if t > T_CROWD + 0.25:
        s["face"], s["look"] = ("wide", "up", "oo"), (0, 1)
    if t > FLASHES[1] + 0.05:                 # loves it
        k = math.sin((t - FLASHES[1]) * 9)
        s["face"] = ("happy", None, "open")
        s["rot"] = 7 * k
        s["y"] = y - 16 * abs(k)
        s["hands"] = [(x - 84, y - 60 - 20 * k), (x + 84, y - 64 + 24 * k)]
    if T_HAT1 + 0.25 < t < T_POSE:            # nudges Grumpo
        q = bump(t, T_HAT1 + 0.45, 0.3)
        s["x"], s["y"], s["rot"] = x - 22 * q, y, -6 * q
        s["face"], s["look"] = ("open", None, "open"), (-1, 0)
        s["hands"] = [(x - 100 - 40 * q, y + 20), (x + 84, y + 60)]
    if t > T_POSE:
        k = eback(seg(t, T_POSE, T_POSE + 0.14))
        s["face"], s["rot"] = ("wink", None, "open"), -9 * k
        s["hands"] = [(x - 40, y + 90), (x + 84, y - 84 * k)]
        s["sx"], s["sy"] = squash(t, T_POSE, 0.24, 0.14)
        s["y"] = PLAT - NR * s["sy"]
    return s


# ================================================================ set
def dayf(t):
    return eio(seg(t, T_DAY0, T_DAY1))


def painting(x, y, w, h, kind, d):
    fr = mix_hex("#a8762f", "#e0a848", d)
    bg = {"a": mix_hex("#28507a", "#7cc4e8", d), "b": mix_hex("#6a3a5e", "#f2a0a8", d)}[kind]
    o = [f'<rect x="{x-14}" y="{y-14}" width="{w+28}" height="{h+28}" rx="6" fill="{fr}" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}" stroke="{OL}" stroke-width="4"/>']
    cx = x + w / 2
    if kind == "a":     # mountain landscape
        o.append(f'<circle cx="{x+w*0.72:.0f}" cy="{y+h*0.28:.0f}" r="15" fill="{mix_hex("#c8b878", "#fff0a0", d)}"/>'
                 f'<path d="M{x+3} {y+h-4} L{x+w*0.36:.0f} {y+h*0.4:.0f} L{x+w*0.6:.0f} {y+h*0.74:.0f} L{x+w*0.75:.0f} {y+h*0.56:.0f} L{x+w-3} {y+h-4}Z" fill="{mix_hex("#2f6a5a", "#5fae7a", d)}"/>')
    else:               # solemn pear with a ruff collar
        c = mix_hex("#8a9a3a", "#c8d85a", d)
        o.append(f'<path d="M{cx-14} {y+h*0.24:.0f} q14 -16 28 0 q2 24 20 44 q14 40 -34 42 q-48 -2 -34 -42 q18 -20 20 -44z" fill="{c}" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{cx} {y+h*0.18:.0f} q2 -12 12 -14" stroke="{OL}" stroke-width="5" fill="none" stroke-linecap="round"/>'
                 f'<circle cx="{cx-9}" cy="{y+h*0.5:.0f}" r="3.5" fill="{OL}"/><circle cx="{cx+9}" cy="{y+h*0.5:.0f}" r="3.5" fill="{OL}"/><path d="M{cx-7} {y+h*0.61:.0f} h14" stroke="{OL}" stroke-width="3.5" stroke-linecap="round"/>'
                 + "".join(f'<ellipse cx="{cx-36+k*12}" cy="{y+h*0.87:.0f}" rx="8" ry="11" fill="{mix_hex("#b8bcd0", "#ffffff", d)}" stroke="{OL}" stroke-width="2.5"/>' for k in range(7)))
    return "".join(o)


def column(x, d):
    a, b, c = mix_hex("#59638c", "#efe6d6", d), mix_hex("#434b72", "#d2c4ac", d), mix_hex("#7480ac", "#fffaf0", d)
    o = [f'<rect x="{x-44}" y="380" width="88" height="1200" fill="{a}" stroke="{OL}" stroke-width="6"/>',
         f'<rect x="{x+14}" y="383" width="27" height="1194" fill="{b}"/><rect x="{x-32}" y="383" width="12" height="1194" fill="{c}"/>',
         f'<path d="M{x-6} 383 V1577" stroke="{b}" stroke-width="5"/>',
         f'<rect x="{x-60}" y="1546" width="120" height="44" rx="6" fill="{a}" stroke="{OL}" stroke-width="6"/><rect x="{x-56}" y="1549" width="112" height="9" fill="{c}"/>']
    return "".join(o)


def room(t):
    d = dayf(t)
    w1, w2 = mix_hex("#2b3a6b", "#a9d2c8", d), mix_hex("#233059", "#93c2b8", d)
    o = [f'<rect x="-400" y="-200" width="1900" height="1800" fill="{w1}"/>']
    for k in range(-2, 12):                   # damask stripes
        o.append(f'<rect x="{k*130-20}" y="-200" width="62" height="1700" fill="{w2}" opacity="0.55"/>')
    # skylight
    sky = mix_hex("#101a45", "#9ddcff", d)
    fr = mix_hex("#56608a", "#fff6e6", d)
    o.append(f'<path d="M330 400 H770 L830 600 H270Z" fill="{sky}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    if d < 1:
        for k, (sx, sy) in enumerate([(372, 560), (440, 520), (650, 575), (716, 530), (770, 580)]):
            o.append(f'<circle cx="{sx}" cy="{sy}" r="{3.4+1.2*math.sin(t*4+k):.1f}" fill="#fff" opacity="{1-d:.2f}"/>')
    o.append(f'<path d="M330 400 H770 L830 600 H270Z M477 400 L460 600 M623 400 L640 600" fill="none" stroke="{fr}" stroke-width="12" stroke-linejoin="round"/>'
             f'<rect x="250" y="594" width="600" height="20" rx="6" fill="{fr}" stroke="{OL}" stroke-width="5"/>')
    # paintings + picture lamps
    o.append(painting(196, 1104, 160, 170, "b", d))
    o.append(painting(690, 1118, 120, 132, "a", d))
    # alarm lamp
    on = t >= T_ALARM and t < T_DAY0
    fl = 0.5 + 0.5 * math.sin((t - T_ALARM) * 20)
    lc = mix_hex("#8a2430", "#ff4a3a", fl if on else 0.0)
    o.append(f'<rect x="{LAMP[0]-24}" y="{LAMP[1]+6}" width="48" height="26" rx="6" fill="#aab4c8" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{LAMP[0]-18} {LAMP[1]+6} v-18 a18 20 0 0 1 36 0 v18z" fill="{lc}" stroke="{OL}" stroke-width="5"/><path d="M{LAMP[0]-9} {LAMP[1]-14} v10" stroke="#ffb0a0" stroke-width="4" stroke-linecap="round"/>')
    # wainscot
    wa, wb = mix_hex("#3b3458", "#c98f5c", d), mix_hex("#4c446e", "#e2ad78", d)
    o.append(f'<rect x="-400" y="1420" width="1900" height="170" fill="{wa}"/><rect x="-400" y="1408" width="1900" height="20" fill="{wb}" stroke="{OL}" stroke-width="5"/>')
    for k in range(-1, 9):
        o.append(f'<rect x="{k*142+12}" y="1452" width="112" height="100" rx="6" fill="none" stroke="{wb}" stroke-width="6"/>')
    # floor
    f1, f2 = mix_hex("#333a62", "#efe2c8", d), mix_hex("#272d52", "#d9c5a0", d)
    o.append(f'<rect x="-400" y="1586" width="1900" height="900" fill="{f1}"/>')
    ys = [1586, 1626, 1682, 1762, 1876, 2040, 2280]
    vx, vy = 550, 1180
    for r in range(len(ys) - 1):
        ya, yb = ys[r], ys[r + 1]
        for k in range(-12, 12):
            if (k + r) % 2:
                continue
            def px(u, y):
                return vx + u * 118 * (y - vy) / (1640 - vy)
            o.append(f'<path d="M{px(k,ya):.0f} {ya} H{px(k+1,ya):.0f} L{px(k+1,yb):.0f} {yb} H{px(k,yb):.0f}Z" fill="{f2}"/>')
    o.append(f'<rect x="-400" y="1578" width="1900" height="14" fill="{wb}" stroke="{OL}" stroke-width="5"/>')
    o.append(column(106, d) + column(994, d))
    # light shaft
    o.append(f'<path d="M290 612 H810 L930 1700 H170Z" fill="url(#shaft{"D" if d > 0.5 else "N"})" opacity="{abs(2*d-1)*0.95:.2f}"/>')
    for k in range(9):
        q = (t * 0.05 + k * 0.113) % 1
        o.append(f'<circle cx="{330 + (k*197) % 440 + 14*math.sin(t+k):.0f}" cy="{700 + 860*q:.0f}" r="{2.5 + k%3}" fill="#fff" opacity="{0.35*math.sin(math.pi*q):.2f}"/>')
    # plinths
    p1, p2, p3 = mix_hex("#8e97bd", "#f6efe2", d), mix_hex("#6a739c", "#d8cbb4", d), mix_hex("#b4bcdc", "#ffffff", d)
    for x in PL.values():
        o.append(shadow(x, 1642, 130) + f'<rect x="{x-88}" y="{PLT+16}" width="176" height="66" fill="{p1}" stroke="{OL}" stroke-width="6"/><rect x="{x+44}" y="{PLT+19}" width="41" height="60" fill="{p2}"/>'
                 f'<rect x="{x-102}" y="{PLT-2}" width="204" height="24" rx="5" fill="{p1}" stroke="{OL}" stroke-width="6"/><rect x="{x-97}" y="{PLT+1}" width="194" height="7" fill="{p3}"/>'
                 f'<rect x="{x-24}" y="{PLT+34}" width="48" height="26" rx="4" fill="#d8b04a" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def pedestal(t):
    """small pedestal with cushion + hidden button; sinks into the floor."""
    if t >= T_SINK1 + 0.1:
        op = 1 if t < T_RISE0 else 0
        if not op:
            return ""
        return f'<ellipse cx="{CX}" cy="1650" rx="112" ry="20" fill="#1c2144" stroke="{OL}" stroke-width="5"/><path d="M{CX} 1631 v38" stroke="#4a5486" stroke-width="4"/>'
    dy = 240 * ein(seg(t, T_SINK0, T_SINK1))
    j = 3 * math.sin(t * 90) if t >= T_SINK0 else 0
    pop = eback(seg(t, T_LIFT0 + 0.14, T_LIFT0 + 0.26)) if t >= T_LIFT0 + 0.14 else 0
    y = PTOP + dy
    o = [f'<ellipse cx="{CX}" cy="1650" rx="112" ry="20" fill="#1c2144" stroke="{OL}" stroke-width="5"/>',
         '<g clip-path="url(#pedclip)">', f'<g transform="translate({CX+j:.1f} 0)">',
         f'<rect x="-9" y="{y-14*pop-6:.1f}" width="18" height="24" fill="#aab4c8" stroke="{OL}" stroke-width="4"/>',
         f'<rect x="-24" y="{y-14*pop-16:.1f}" width="48" height="16" rx="7" fill="#ff4a3a" stroke="{OL}" stroke-width="5"/>' if pop > 0 else "",
         f'<rect x="-66" y="{y+22:.1f}" width="132" height="230" fill="#8e97bd" stroke="{OL}" stroke-width="6"/><rect x="28" y="{y+25:.1f}" width="35" height="224" fill="#6a739c"/><rect x="-54" y="{y+40:.1f}" width="12" height="190" fill="#b4bcdc"/>',
         f'<rect x="-86" y="{y+8:.1f}" width="172" height="26" rx="6" fill="#8e97bd" stroke="{OL}" stroke-width="6"/><rect x="-80" y="{y+11:.1f}" width="160" height="7" fill="#b4bcdc"/>',
         f'<rect x="-70" y="{y-8:.1f}" width="140" height="22" rx="11" fill="#c8324a" stroke="{OL}" stroke-width="5"/><path d="M-56 {y-2:.1f} h70" stroke="#ff7a8a" stroke-width="4" stroke-linecap="round"/>', '</g></g>']
    return "".join(o)


def platform(t):
    if t < T_RISE0:
        return ""
    k = eback(seg(t, T_RISE0, T_RISE1))
    y = GND - (GND - PLAT) * k
    d = dayf(t)
    p1, p2, p3 = mix_hex("#8e97bd", "#f6efe2", d), mix_hex("#6a739c", "#d8cbb4", d), mix_hex("#b4bcdc", "#ffffff", d)
    h = 1668 - y
    o = [shadow(CX, 1668, 340), f'<rect x="248" y="{y+18:.1f}" width="604" height="{max(0,h-18):.1f}" fill="{p1}" stroke="{OL}" stroke-width="6"/><rect x="760" y="{y+21:.1f}" width="89" height="{max(0,h-24):.1f}" fill="{p2}"/>',
         f'<rect x="230" y="{y-2:.1f}" width="640" height="30" rx="7" fill="{p1}" stroke="{OL}" stroke-width="6"/><rect x="237" y="{y+1:.1f}" width="626" height="8" fill="{p3}"/>']
    if k > 0.6:                                # plaque: purple + yellow icon
        cy = y + 72
        o.append(f'<rect x="{CX-88}" y="{cy-30:.1f}" width="176" height="60" rx="8" fill="#e8bc50" stroke="{OL}" stroke-width="5"/>'
                 f'<circle cx="{CX-34}" cy="{cy:.1f}" r="20" fill="#9466e0" stroke="{OL}" stroke-width="5"/><path d="M{CX-46} {cy-8:.1f} l9 4 M{CX-22} {cy-8:.1f} l-9 4" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
                 f'<circle cx="{CX+34}" cy="{cy:.1f}" r="20" fill="#ffd23c" stroke="{OL}" stroke-width="5"/><circle cx="{CX+27}" cy="{cy-3:.1f}" r="3.4" fill="{INK}"/><circle cx="{CX+41}" cy="{cy-3:.1f}" r="3.4" fill="{INK}"/>')
    return "".join(o)


def dome(t):
    if t < T_DOME0:
        return ""
    x0, x1, y0 = DOME
    off = -900 * (1 - ein(seg(t, T_DOME0, T_DOME)))
    j = 6 * math.sin(t * 70) * (1 - seg(t, T_DOME, T_DOME + 0.3)) if t > T_DOME else 0
    y0 += off
    yb = PLAT + off
    sh = (t * 0.5) % 1
    return (f'<g transform="translate({j:.1f} 0)"><path d="M{x0} {yb:.1f} V{y0+90:.1f} Q {x0} {y0:.1f} {x0+100} {y0:.1f} H{x1-100} Q {x1} {y0:.1f} {x1} {y0+90:.1f} V{yb:.1f}Z" fill="#c8f0ff" fill-opacity="0.16" stroke="{OL}" stroke-width="13"/>'
            f'<path d="M{x0} {yb:.1f} V{y0+90:.1f} Q {x0} {y0:.1f} {x0+100} {y0:.1f} H{x1-100} Q {x1} {y0:.1f} {x1} {y0+90:.1f} V{yb:.1f}" fill="none" stroke="#d8f4ff" stroke-width="6"/>'
            f'<path d="M{x0+34} {yb-60:.1f} V{y0+110:.1f} Q {x0+36} {y0+44:.1f} {x0+92} {y0+34:.1f}" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity="0.75"/>'
            f'<path d="M{x1-90} {y0+40:.1f} l-70 150 M{x1-56} {y0+66:.1f} l-50 108" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity="0.4"/>'
            f'<rect x="{x0-10}" y="{yb-14:.1f}" width="{x1-x0+20}" height="18" rx="6" fill="#d8b04a" stroke="{OL}" stroke-width="5"/></g>')


def laser(x0, y0, x1, y1, t, op=1.0, grow=1.0, em=True):
    if op <= 0 or grow <= 0:
        return ""
    xe, ye = lerp(x0, x1, grow), lerp(y0, y1, grow)
    f = 0.85 + 0.15 * math.sin(t * 47 + x0)
    o = []
    for w, c, a in ((34, "#ff2a3a", 0.16), (20, "#ff2a3a", 0.34), (10, "#ff4a5a", 0.95), (4, "#ffe0e0", 1.0)):
        o.append(f'<path d="M{x0:.1f} {y0:.1f} L{xe:.1f} {ye:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="{a*op*f:.2f}"/>')
    if em:
        for (x, y) in ((x0, y0), (x1, y1)):
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="#2a2f4c" stroke="{OL}" stroke-width="5"/><circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="#ff5a5a"/>')
    return "".join(o)


def lasers(t):
    XL, XR = 152, 948
    o = []
    if T_LASER <= t < T_OFF:
        g = eout(seg(t, T_LASER, T_LASER + 0.12))
        k = 1 - seg(t, T_SNAP + 0.02, T_SNAP + 0.12)
        o.append(laser(XL, 1348, XR, 1436, t, k, g))
        o.append(laser(424, 1010, 424, 1636, t, k, g, False))
        o.append(laser(452, 1660, XR, 1216, t, k, g))
        o.append(laser(XL, 1056, XR, 1108, t, k, g))
        if t > T_SNAP + 0.12:
            q = seg(t, T_SNAP + 0.12, T_SNAP + 0.22) * (1 - seg(t, T_OFF - 0.08, T_OFF))
            ly, hy = low_beam(t), high_beam(t)
            o.append(laser(XL, ly, XR, ly, t, q))
            o.append(laser(XL, hy, XR, hy, t, q))
    if T_LON <= t < T_ALARM + 0.2:
        g = eout(seg(t, T_LON, T_LON + 0.12))
        k = 1 - seg(t, T_ALARM + 0.08, T_ALARM + 0.18)
        if t < T_RAIN:
            o.append(laser(XL, BEAMY, XR, BEAMY, t, k, g))
        else:
            gx = gem_state(t)[0]
            o.append(laser(XL, BEAMY, gx - 40, BEAMY, t, k, 1.0, False))
            o.append(f'<circle cx="{XL}" cy="{BEAMY}" r="19" fill="#2a2f4c" stroke="{OL}" stroke-width="5"/><circle cx="{XL}" cy="{BEAMY}" r="8" fill="#ff5a5a"/>')
    return "".join(o)


RCOL = ["#ff4a5a", "#ff9a3a", "#ffe14a", "#5fe07a", "#4ad0ff", "#6a7aff", "#d06aff"]


def rainbow(t):
    if not (T_RAIN <= t < T_ALARM + 0.18):
        return ""
    gx, gy, _, _ = gem_state(t)
    op = seg(t, T_RAIN, T_RAIN + 0.1) * (1 - seg(t, T_ALARM + 0.08, T_ALARM + 0.18))
    o = []
    grow = eout(seg(t, T_RAIN, T_RAIN + 0.2))
    la = math.degrees(math.atan2(LAMP[1] - gy, LAMP[0] - gx))
    sweep_ = la + 26 * math.cos(math.pi * seg(t, T_RAIN, T_ALARM)) + 26 - 78 * (1 - seg(t, T_RAIN, T_ALARM)) * 0.3
    for k, c in enumerate(RCOL):                # main fan (red edge ends on the lamp) + mirrored disco fan
        for base, sp, wd, a in ((sweep_, -9.5, 3.4, 0.62), (150 + 46 * math.sin((t - T_RAIN) * 3), 12, 2.4, 0.36)):
            ang = base + sp * k
            L = 1100 * grow
            a0, a1 = math.radians(ang - wd), math.radians(ang + wd)
            o.append(f'<path d="M{gx:.1f} {gy:.1f} L{gx+L*math.cos(a0):.1f} {gy+L*math.sin(a0):.1f} L{gx+L*math.cos(a1):.1f} {gy+L*math.sin(a1):.1f}Z" fill="{c}" opacity="{a*op:.2f}"/>')
    for k in range(16):                         # disco dots
        c = RCOL[k % 7]
        a = k * 1.31 + (t - T_RAIN) * 1.5
        rx = 550 + (190 + 24 * (k % 6) * 1.4) * math.cos(a) * 1.15
        ry = 1240 + (150 + 32 * (k % 5)) * math.sin(a)
        o.append(f'<ellipse cx="{rx:.0f}" cy="{ry:.0f}" rx="17" ry="13" fill="{c}" opacity="{0.6*op:.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- guard (foreground silhouette) + flashlight spot
SPOT = [(8.55, (60, 1330)), (T_GL0 - 0.12, (PL["g"], 1430)), (T_GL1, (PL["g"], 1430)), (T_NL0 - 0.08, (PL["n"] + 10, 1400)), (T_NL1, (PL["n"] + 10, 1400)),
        (T_BACK0, (PL["g"] + 80, 1420)), (T_BACK1, (PL["g"] + 80, 1420)), (T_GONE + 0.05, (1330, 1400))]


def guard(t):
    """svg for (darkness+cone, silhouette)"""
    if not (T_OFF + 0.2 <= t < T_GONE + 0.25):
        return "", ""
    sx, sy = kf(t, SPOT)
    gx = kf(t, [(T_OFF + 0.2, (-60, 0)), (T_GL0, (330, 0)), (T_GL1, (400, 0)), (T_NL0, (600, 0)), (T_NL1, (640, 0)), (T_BACK1, (640, 0)), (T_GONE + 0.2, (1330, 0))], lambda p: p)[0]
    moving = not (T_NL0 < t < T_BACK1)
    by = 12 * abs(math.sin(t * 9)) if moving else 2 * math.sin(t * 5)
    y = 1960 - by
    ox, oy = gx + 40, y - 150
    ang = math.atan2(sy - oy, sx - ox)
    lx, ly = ox + 78 * math.cos(ang), oy + 78 * math.sin(ang)
    R = 188
    nx, ny = -math.sin(ang), math.cos(ang)
    op = 0.55 * seg(t, T_OFF + 0.2, T_OFF + 0.5) * (1 - seg(t, T_GONE, T_GONE + 0.2))
    cone = f'M{lx+nx*16:.1f} {ly+ny*16:.1f} L{sx+nx*R*0.98:.1f} {sy+ny*R*0.98:.1f} L{sx-nx*R*0.98:.1f} {sy-ny*R*0.98:.1f} L{lx-nx*16:.1f} {ly-ny*16:.1f}Z'
    dark = ('<mask id="gm" maskUnits="userSpaceOnUse" x="-500" y="-300" width="2200" height="3000"><rect x="-500" y="-300" width="2200" height="3000" fill="#fff"/>'
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{R}" fill="#000"/></mask>'
            f'<rect x="-500" y="-300" width="2200" height="3000" fill="#060920" opacity="{op:.2f}" mask="url(#gm)"/>'
            f'<path d="{cone}" fill="#fff3c0" opacity="0.13"/><circle cx="{sx:.1f}" cy="{sy:.1f}" r="{R}" fill="#fff3c0" opacity="0.2"/>')
    da = math.degrees(ang)
    c = "#0b0e24"
    hl = "#2c3566"
    tilt = 7 * bump(t, T_BACK0 + 0.12, 0.36)
    sil = (f'<g transform="rotate({tilt:.1f} {gx:.1f} {y:.1f})">'
           f'<circle cx="{gx:.1f}" cy="{y:.1f}" r="138" fill="{c}" stroke="{hl}" stroke-width="7"/>'
           f'<path d="M{gx-112:.1f} {y-96:.1f} q-10 -64 112 -70 q122 6 112 70 q-112 -34 -224 0z" fill="{c}" stroke="{hl}" stroke-width="7" stroke-linejoin="round"/>'
           f'<circle cx="{gx+0:.1f}" cy="{y-140:.1f}" r="11" fill="{hl}"/>'
           f'<g transform="translate({ox:.1f} {oy:.1f}) rotate({da:.1f})"><rect x="-26" y="-17" width="78" height="34" rx="8" fill="{c}" stroke="{hl}" stroke-width="6"/><path d="M48 -17 L80 -28 V28 L48 17Z" fill="{c}" stroke="{hl}" stroke-width="6" stroke-linejoin="round"/>'
           f'<ellipse cx="80" cy="0" rx="8" ry="27" fill="#fff6d0"/></g><circle cx="{ox-6:.1f}" cy="{oy+8:.1f}" r="27" fill="{c}" stroke="{hl}" stroke-width="6"/></g>')
    return dark, sil


# ---------------------------------------------------------------- visitors
VIS = [(196, 1950, 118, "#3f9f9a", 0.0, 250), (474, 1994, 112, "#e0705a", 0.12, 214), (716, 1978, 116, "#6f8fd8", 0.22, 224), (944, 1950, 112, "#7fae5a", 0.34, 246)]


def visitors(t):
    if t < T_CROWD:
        return ""
    o = []
    for k, (x, y, r, c, dl, ph) in enumerate(VIS):
        p = eback(seg(t, T_CROWD + dl, T_CROWD + dl + 0.24))
        yy = y + 420 * (1 - p) - 7 * abs(math.sin(t * 5 + k * 1.3))
        dk = mix_hex(c, "#1a1430", 0.3)
        py = yy - ph
        o.append(arm(x - r * 0.75, yy - 30, x - 40, py + 34, dk, 15, 10) + arm(x + r * 0.75, yy - 30, x + 40, py + 34, dk, 15, 10))
        o.append(f'<g transform="translate({x:.1f} {py:.1f}) rotate({3*math.sin(t*3+k):.1f})"><rect x="-66" y="-42" width="132" height="84" rx="12" fill="#20243c" stroke="{OL}" stroke-width="6"/>'
                 '<rect x="-54" y="-32" width="108" height="64" rx="5" fill="#bfe8f4"/>'
                 f'<rect x="-40" y="16" width="80" height="16" fill="#efe2c8"/><circle cx="-19" cy="0" r="17" fill="#9466e0" stroke="{OL}" stroke-width="4"/><circle cx="20" cy="0" r="16" fill="#ffd23c" stroke="{OL}" stroke-width="4"/>'
                 f'<circle cx="46" cy="-23" r="4.5" fill="#ff4a4a" opacity="{1 if (t*3+k*0.4)%1 < 0.6 else 0.2}"/></g>')
        o.append(hand(x - 58, py + 32, c, 17) + hand(x + 58, py + 32, c, 17))
        cid = f"vc{k}"
        o.append(f'<clipPath id="{cid}"><circle cx="{x}" cy="{yy:.1f}" r="{r}"/></clipPath><circle cx="{x}" cy="{yy:.1f}" r="{r}" fill="{dk}"/>'
                 f'<g clip-path="url(#{cid})"><circle cx="{x-14}" cy="{yy-16:.1f}" r="{r}" fill="{c}"/></g><circle cx="{x}" cy="{yy:.1f}" r="{r}" fill="none" stroke="{OL}" stroke-width="8"/>')
        top = yy - r
        o.append([f'<path d="M{x-4} {top+4:.1f} q-22 -34 -2 -52 M{x+4} {top+4:.1f} q6 -36 30 -40" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>',
                  f'<g transform="translate({x+34} {top+16:.1f}) rotate(20)"><path d="M0 0 L-40 -24 V24Z M0 0 L40 -24 V24Z" fill="#ffe08a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/><circle r="11" fill="#ffc23a" stroke="{OL}" stroke-width="6"/></g>',
                  f'<path d="M{x-r*0.86:.1f} {yy-r*0.5:.1f} Q {x-r*0.7:.1f} {top-34:.1f} {x} {top-36:.1f} Q {x+r*0.7:.1f} {top-34:.1f} {x+r*0.86:.1f} {yy-r*0.5:.1f} Q {x} {yy-r*0.2:.1f} {x-r*0.86:.1f} {yy-r*0.5:.1f}Z" fill="#f0c25a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/><circle cx="{x}" cy="{top-40:.1f}" r="17" fill="#fff" stroke="{OL}" stroke-width="6"/>',
                  f'<path d="M{x-46} {top+16:.1f} l10 -36 l20 22 l16 -34 l16 34 l20 -22 l10 36z" fill="{dk}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'][k])
    return "".join(o)


def hat(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><path d="M-62 14 Q -64 -52 0 -54 Q 64 -52 62 14 Q 0 28 -62 14Z" fill="#e2503a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-22 -48 Q -34 -14 -28 20 M22 -48 Q 34 -14 28 20" fill="none" stroke="#a8301e" stroke-width="4"/><circle cx="0" cy="-54" r="8" fill="#fff" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M20 16 Q 74 2 112 24 Q 70 36 20 24Z" fill="#f6efe2" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/></g>')


def cam_flash(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    r = 60 + 90 * p
    return (f'<circle cx="{x}" cy="{y}" r="{r*1.5:.0f}" fill="#fff" opacity="{0.4*(1-p):.2f}"/><path d="M{x} {y-r:.0f} L{x+14} {y-14} L{x+r:.0f} {y} L{x+14} {y+14} L{x} {y+r:.0f} L{x-14} {y+14} L{x-r:.0f} {y} L{x-14} {y-14}Z" fill="#fff" opacity="{1-p:.2f}"/>')


# ================================================================ camera
CAM = [(0.0, (505, 1300, 1.32)), (0.5, (515, 1300, 1.36)), (1.2, (520, 1330, 1.55)), (1.4, (520, 1330, 1.5)), (T_PULL1, (480, 1350, 1.46)), (2.15, (500, 1310, 1.32)), (2.6, (470, 1310, 1.4)),
       (T_BONK, (440, 1310, 1.44)), (3.3, (500, 1320, 1.36)), (3.65, (545, 1300, 1.3)), (4.1, (500, 1320, 1.36)), (4.6, (490, 1320, 1.42)), (T_SNAP, (540, 1290, 1.3)), (5.4, (545, 1340, 1.32)),
       (6.3, (545, 1350, 1.27)), (7.3, (545, 1370, 1.27)), (7.6, (545, 1375, 1.33)), (8.1, (548, 1350, 1.29)), (8.7, (550, 1370, 1.27)), (T_GONE, (550, 1370, 1.27)), (T_HIT, (580, 1320, 1.3)), (12.4, (550, 1320, 1.33)),
       (13.7, (550, 1330, 1.42)), (T_ALARM + 0.1, (560, 1320, 1.3)), (T_RISE0, (550, 1360, 1.36)), (T_DOME, (550, 1310, 1.29)), (15.5, (550, 1310, 1.33)), (T_DAY0, (550, 1310, 1.33)), (T_CROWD + 0.2, (550, 1395, 1.24)),
       (18.0, (550, 1395, 1.25)), (18.6, (550, 1375, 1.32)), (DUR, (550, 1372, 1.36))]
SHAKES = [(T_GRAB, 6, 0.15), (T_REL, 9, 0.25), (T_BONK, 18, 0.3), (T_SINK0, 5, 0.4), (T_LASER, 8, 0.2), (T_NLAND, 11, 0.25), (T_LAND, 9, 0.2), (T_HIT, 18, 0.3), (T_RAIN, 7, 0.2),
          (T_ALARM, 9, 0.5), (T_RISE0, 13, 0.3), (T_DOME, 22, 0.35)]


def camera(t):
    cx, cy, z = kf(t, CAM)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


EXTRA_DEFS = (
    '<radialGradient id="gemglow"><stop offset="0.2" stop-color="#bff6ff" stop-opacity="0.55"/><stop offset="1" stop-color="#bff6ff" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="shaftN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8c4ff" stop-opacity="0.34"/><stop offset="1" stop-color="#a8c4ff" stop-opacity="0.06"/></linearGradient>'
    '<linearGradient id="shaftD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c8" stop-opacity="0.65"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0.08"/></linearGradient>'
    '<radialGradient id="vig" cx="0.5" cy="0.6" r="0.8"><stop offset="0.55" stop-color="#05061a" stop-opacity="0"/><stop offset="1" stop-color="#05061a" stop-opacity="0.6"/></radialGradient>'
    '<filter id="marble" x="-0.2" y="-0.2" width="1.4" height="1.4"><feColorMatrix type="saturate" values="0.04"/><feComponentTransfer><feFuncR type="linear" slope="0.72" intercept="0.24"/><feFuncG type="linear" slope="0.72" intercept="0.26"/><feFuncB type="linear" slope="0.74" intercept="0.31"/></feComponentTransfer></filter>'
    '<clipPath id="pedclip"><path d="M0 0 H1100 V1650 H662 A112 20 0 0 1 438 1650 H0Z"/></clipPath>')


def draw_char(ctx, s, t, who):
    b = g_draw(ctx, s, t) if who == "g" else n_draw(ctx, s, t)
    r, col, w, fill, hr = (GR, INK, 12, GFILL, 17) if who == "g" else (NR, NS, 10, NB, 15)
    a = arms_only(s["x"], s["y"], r * min(s["sx"], s["sy"] * 1.2), s["hands"], col, w)
    h = hands_only(s["hands"], fill, hr)
    if s["marble"]:
        return f'<g filter="url(#marble)">{b}{a}</g>', f'<g filter="url(#marble)">{h}</g>'
    return b + a, h


def rope(t, n):
    if t >= T_SNAP + 0.5:
        return ""
    def ln(x0, y0, x1, y1):
        return (f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>'
                f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="#e0b878" stroke-width="9"/><path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="#a87c40" stroke-width="9" stroke-dasharray="5 13"/>')
    cut = 1082
    if t < T_SNAP:
        o = ln(CX, 380, n["x"], n["y"] - NR * n["sy"] + 4)
        if t > T_LASER + 0.1:
            k = seg(t, T_LASER, T_SNAP)
            o += f'<circle cx="{CX}" cy="{cut}" r="{8+15*k+3*math.sin(t*50):.1f}" fill="#ffb03a" opacity="0.9"/><circle cx="{CX}" cy="{cut}" r="{4+7*k:.1f}" fill="#fff6c8"/>'
            o += steam_puffs(CX, cut - 20, t, 0.7 * k, 0.45)
        return o
    p = seg(t, T_SNAP, T_SNAP + 0.5)
    return ln(CX, 380, CX + 30 * math.sin(p * 9), cut - 30 - 500 * ein(p))


def smooth_hands(f, t):
    """state with hands averaged over the last 6 frames (relative to the body) so pose changes never pop."""
    s = f(t)
    if not s["hands"]:
        return s
    acc = [[0.0, 0.0] for _ in s["hands"]]
    m = 0
    for k in range(6):
        q = f(max(0.0, t - k / 60))
        if len(q["hands"]) != len(acc):
            break
        m += 1
        for a, h in zip(acc, q["hands"]):
            a[0] += h[0] - q["x"]
            a[1] += h[1] - q["y"]
    s["hands"] = [(s["x"] + a[0] / m, s["y"] + a[1] / m) for a in acc]
    return s


# ================================================================ frame
def frame(t):
    ctx = Ctx()
    g, n = smooth_hands(g_state, t), smooth_hands(n_state, t)
    L = [room(t), pedestal(t), platform(t)]
    gy_ = PLAT if t >= T_RISE1 else GND
    if t < T_RISE0 or t >= T_RISE1:
        for s, r in ((g, 128), (n, 118)):
            onpl = T_ZIP1 <= t < T_DIVE
            base = PLT if onpl else gy_
            hh = base - s["y"] - 110
            k = cl(1 - hh / 420, 0, 1)
            if hh < 330:
                L.append(shadow(s["x"], base + 2, r * (0.72 if onpl else 1), k))
    L.append(rope(t, n))
    L.append(rainbow(t))
    gx, gy, gr, gs = gem_state(t)
    if t < T_LIFT0:
        L.append(gem_svg(gx, gy, gr, gs))
    gb, gh = draw_char(ctx, g, t, "g")
    nb, nh = draw_char(ctx, n, t, "n")
    order = (gb, nb) if not (T_DIVE <= t < T_HIT) else (nb, gb)
    if T_RAIN <= t < T_ALARM:
        L.append(lasers(t))
    L += order
    if t >= T_LIFT0 and t < T_TINK - 0.3:
        L.append(gem_svg(gx, gy, gr, gs))
    if t < T_DAY0 or True:
        L += [gh, nh]
    if not (T_RAIN <= t < T_ALARM):
        L.append(lasers(t))
    L.append(dome(t))
    if t >= T_TINK - 0.3:
        L.append(gem_svg(gx, gy, gr, gs, 1 - 0.7 * dayf(t)))
    # hat on the diamond
    if t >= T_HAT0:
        p = seg(t, T_HAT0, T_HAT1)
        hx, hy = lerp(260, CX, p), lerp(1760, DOME[2] - 66, p) - 4 * 120 * p * (1 - p)
        L.append(hat(hx, hy - 9 * bump(t, T_HAT1, 0.2), 720 * (1 - p) * -1 + (0 if p < 1 else 7 * math.sin((t - T_HAT1) * 22) * (1 - seg(t, T_HAT1, T_HAT1 + 0.4)))))
    # ----- FX
    F = []
    F.append(glint(CX + 34, PTOP - 78, seg(t, 0.02, 0.4), 1.1))
    F.append(impact(CX, PTOP - 48, seg(t, T_GRAB, T_GRAB + 0.24)))
    F.append(bolt(g["x"] + 74, g["y"] - 78, n["x"] - 58, n["y"] + 58, seg(t, T_GLARE0, T_GLARE1), t))
    F.append(sparkle_burst(330, 1352, seg(t, T_LIFT1, T_LIFT1 + 0.5), 7, 110))
    if T_LIFT0 + 0.14 <= t < T_LIFT0 + 0.6:
        q = seg(t, T_LIFT0 + 0.14, T_LIFT0 + 0.6)
        F.append(f'<circle cx="{CX}" cy="{PTOP-22}" r="{36+40*q:.0f}" fill="none" stroke="#ff5a4a" stroke-width="7" opacity="{1-q:.2f}"/>')
    if T_REL <= t < T_REL + 0.35:
        q = seg(t, T_REL, T_REL + 0.35)
        for k in (-60, 0, 60):
            F.append(f'<path d="M{480+k} {1330-120*q:.0f} v-130" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity="{1-q:.2f}"/>')
    F.append(impact(380, 1330, seg(t, T_BONK, T_BONK + 0.3)))
    if T_BONK + 0.1 <= t < T_SINK0 + 0.1:
        F.append(stars_ring(g["x"], g["y"] - 150, t, 74))
    F.append(dust(CX, 1650, seg(t, T_SINK0 + 0.1, T_SINK1 + 0.3), 0.8, "#cfd6f0", "#8a94c0"))
    F.append(symbol(g["x"] + 10, g["y"] - 160, "!", seg(t, T_LASER, T_LASER + 0.45)))
    # sweat drop hits the beam
    if T_LASER + 0.2 <= t < T_TSS:
        k = seg(t, T_LASER + 0.2, T_DROP0)
        y = 1366 + 30 * ein(seg(t, T_DROP0, T_TSS))
        F.append(f'<path d="M596 {y-26*k:.1f} q {11*k:.1f} {18*k:.1f} 0 {26*k:.1f} q {-11*k:.1f} {-8*k:.1f} 0 {-26*k:.1f}z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3.5"/>')
    F.append(spark(596, 1396, seg(t, T_TSS, T_TSS + 0.22)))
    if T_TSS <= t < T_TSS + 0.5:
        q = seg(t, T_TSS, T_TSS + 0.5)
        for k in (-1, 0, 1):
            F.append(f'<circle cx="{596+k*24*q:.1f}" cy="{1384-70*q:.1f}" r="{9+15*q:.1f}" fill="#f2f6ff" opacity="{0.85*(1-q):.2f}"/>')
    F.append(spark(CX, 1082, seg(t, T_SNAP, T_SNAP + 0.3)))
    F.append(dust(752, 1642, seg(t, T_NLAND, T_NLAND + 0.4), 0.9, "#cfd6f0", "#8a94c0"))
    F.append(impact(545, 1500, seg(t, T_TUG, T_TUG + 0.2)))
    for xx in (330, 752):
        F.append(dust(xx, 1642, seg(t, T_LAND, T_LAND + 0.4), 0.8, "#cfd6f0", "#8a94c0"))
        F.append(sweat(xx + (-110 if xx < 500 else 110), g["y"] - 40, seg(t, T_SQZ0 + 0.1, T_SQZ0 + 0.6), 0.9))
    F.append(symbol(g["x"], g["y"] - 150, "!", seg(t, T_OFF + 0.02, T_ZIP0 + 0.1)))
    F.append(symbol(n["x"], n["y"] - 150, "!", seg(t, T_OFF + 0.05, T_ZIP0 + 0.1)))
    for px in PL.values():
        F.append(dust(px, PLT, seg(t, T_ZIP1, T_ZIP1 + 0.35), 0.7, "#cfd6f0", "#8a94c0"))
    if T_NL0 + 0.1 <= t < T_NL1:
        F.append(sweat(PL["n"] - 92, PLT - 190, seg(t, T_NL0 + 0.1, T_NL1), 0.9))
        F.append(glint(gx + 30, gy - 30, seg(t, T_NL0 + 0.1, T_NL0 + 0.5), 1.2))
    F.append(impact(780, 1390, seg(t, T_HIT, T_HIT + 0.3)))
    if T_HIT <= t < T_RAIN:
        F.append(glint(gx, gy, ((t - T_HIT) * 2.6) % 1, 0.9))
    if T_RAIN <= t < T_ALARM:
        F.append(glint(gx, gy, ((t - T_RAIN) * 2.2) % 1, 1.7))
        F.append(sparkle_burst(gx, gy, seg(t, T_RAIN, T_RAIN + 0.6), 9, 210))
    F.append(spark(LAMP[0], LAMP[1], seg(t, T_ALARM, T_ALARM + 0.35)))
    if T_ALARM <= t < T_HUG + 0.4:
        for s in (g, n):
            F.append(symbol(s["x"], s["y"] - 145, "!", seg(t, T_ALARM + 0.04, T_ALARM + 0.5)))
    for xx in (240, 860):
        F.append(dust(xx, 1666, seg(t, T_RISE0, T_RISE0 + 0.45), 0.9, "#cfd6f0", "#8a94c0"))
        F.append(dust(xx, PLAT, seg(t, T_DOME, T_DOME + 0.4), 0.6, "#ffffff", "#a8b4d8"))
    F.append(impact(CX, DOME[2] - 8, seg(t, T_TINK, T_TINK + 0.22)))
    F.append(glint(CX + 30, DOME[2] - 70, seg(t, T_TINK + 0.08, T_TINK + 0.5), 1.2))
    F.append(impact(CX, DOME[2] - 60, seg(t, T_HAT1, T_HAT1 + 0.2), "#ffffff"))
    L += F
    dk, sil = guard(t)
    if dk:
        L.append(dk + sil)
        F2 = symbol(610, 1742, "?", seg(t, T_BACK0 + 0.08, T_BACK1), "#ffd23a")
        L.append(F2)
    L.append(visitors(t))
    for k, tf in enumerate(FLASHES):
        v = VIS[(k * 2 + 1) % 4 if k < 4 else k % 4]
        L.append(cam_flash(v[0] + 40, v[1] - v[5] - 20, seg(t, tf, tf + 0.22)))

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    scr = f'<rect width="{W}" height="{H}" fill="url(#vig)" opacity="{1-0.85*dayf(t):.2f}"/>'
    if T_ALARM <= t < T_DAY0 + 0.2:
        a = (0.5 + 0.5 * math.sin((t - T_ALARM) * 20)) * 0.24 * (1 - seg(t, T_DAY0 - 0.1, T_DAY0 + 0.2)) * (1 - 0.45 * seg(t, T_DOME, T_LOOK2))
        scr += f'<rect width="{W}" height="{H}" fill="#ff1a1a" opacity="{a:.3f}"/>'
    if t >= T_CROWD:
        a = max([0.0] + [0.28 * (1 - seg(t, tf, tf + 0.16)) for tf in FLASHES if t >= tf])
        if t >= T_FLASH:
            a = 0.2 + 0.8 * seg(t, T_FLASH, T_FLASH + 0.08) if t < T_FLASH + 0.1 else 1 - seg(t, T_FLASH + 0.1, T_FLASH + 0.42)
        scr += f'<rect width="{W}" height="{H}" fill="#ffffff" opacity="{a:.3f}"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs><g transform="{tr}">{"".join(L)}</g>{scr}</svg>')
    return overlay(svg, hook_title(t + 0.14, "Midnight museum heist:", "1 DIAMOND!"))


# ================================================================ sound
def build_sfx():
    sfx(0.0, "zip", 0.7, 0.9); sfx(0.03, "tiptoe", 0.8, 1.1); sfx(0.2, "tiptoe", 0.8, 1.2); sfx(0.05, "shine", 0.7, 1.3)
    sfx(T_GRAB, "tink", 1.0, 0.9); sfx(T_GRAB, "slap", 0.7, 1.2)
    sfx(T_GLARE0, "zap", 0.7, 0.9); sfx(T_GLARE0 + 0.1, "grumble", 0.7, 1.1); sfx(T_GLARE0 + 0.35, "zap", 0.6, 1.1)
    sfx(T_PULL0, "whoosh", 0.5, 1.5); sfx(T_PULL0 + 0.06, "stretch", 1.0, 1.0)
    sfx(T_REL, "twang", 1.0, 1.0); sfx(T_REL + 0.02, "launch", 0.8, 1.2); sfx(T_REL + 0.05, "yelp", 0.8, 1.6)
    sfx(T_REL + 0.18, "laugh", 0.7, 0.85)
    sfx(T_LIFT0, "pop", 0.6, 1.2); sfx(T_LIFT0 + 0.14, "click", 1.1, 0.8); sfx(T_LIFT0 + 0.2, "error_beep", 0.4, 1.2); sfx(T_LIFT1, "shine", 0.9, 1.0)
    sfx(2.66, "fall_whistle", 0.6, 3.6); sfx(T_BONK, "bonk", 1.1, 0.8); sfx(T_BONK + 0.02, "slap", 0.7, 0.8); sfx(T_BONK + 0.1, "laugh", 0.6, 1.6)
    sfx(T_SINK0, "stone_grind", 1.1, 1.0); sfx(T_SINK0 + 0.1, "blip", 0.5, 1.4); sfx(T_SINK1, "thunk", 0.9, 0.7)
    sfx(T_LASER, "laser_on", 1.1, 1.0); sfx(T_LASER + 0.02, "gasp", 0.8, 0.9); sfx(T_LASER + 0.05, "gasp", 0.7, 1.6)
    for k in range(5):
        sfx(T_LASER + 0.1 + k * 0.9, "laser_hum", 0.55, 1.0)
    sfx(T_LASER + 0.25, "chatter", 0.35, 1.2)
    sfx(T_DROP0, "drip", 0.9, 1.0); sfx(T_TSS, "sizzle", 1.0, 1.5); sfx(T_GULP, "gulp", 1.0, 0.9); sfx(T_GULP + 0.08, "gulp", 0.7, 1.4)
    sfx(T_LASER + 0.6, "crackle", 0.5, 1.4)
    sfx(T_SNAP, "snap", 1.1, 1.0); sfx(T_SNAP + 0.03, "yelp", 0.9, 1.5); sfx(T_SNAP + 0.05, "slide_down", 0.6, 1.4)
    sfx(T_NLAND, "thud", 1.0, 1.0); sfx(T_NLAND + 0.02, "boing", 0.6, 1.2)
    sfx(T_TUG - 0.12, "whoosh", 0.6, 1.2); sfx(T_TUG, "slap", 0.9, 1.0); sfx(T_TUG + 0.08, "strain", 0.8, 1.0)
    sfx(T_HOP - 0.17, "laser_sweep", 0.9, 1.0); sfx(T_HOP - 0.14, "hop", 1.0, 1.0); sfx(T_HOP - 0.12, "hop", 0.8, 1.3); sfx(T_HOP + 0.3, "thud", 0.6, 1.4)
    sfx(T_HOP + 0.36, "strain", 0.6, 1.2)
    sfx(T_DUCK - 0.2, "laser_sweep", 0.9, 0.8); sfx(T_DUCK - 0.12, "squish", 1.1, 1.0); sfx(T_DUCK + 0.26, "pop", 0.9, 0.9); sfx(T_DUCK + 0.29, "pop", 0.8, 1.2)
    sfx(T_SQZ0 - 0.2, "laser_sweep", 1.0, 1.15); sfx(T_SQZ0 - 0.2, "slide_up", 0.6, 1.3); sfx(T_SQZ0 - 0.04, "squish", 0.9, 1.3); sfx(T_SQZ0 + 0.16, "chatter", 0.7, 1.4)
    sfx(T_LAND, "thud", 1.0, 0.9); sfx(T_LAND + 0.03, "thud", 0.7, 1.3)
    sfx(T_OFF - 0.06, "power_off", 0.8, 1.0); sfx(T_OFF + 0.03, "alert", 0.8, 1.1)
    for k, ts in enumerate([8.32, 8.6, 8.88, 9.16, 9.44, 9.72]):
        sfx(ts, "footstep", 0.7 + 0.06 * k, 1.0 + 0.05 * (k % 2))
    sfx(T_ZIP0, "zoom", 0.8, 1.2); sfx(T_ZIP0 + 0.03, "zoom", 0.7, 1.5); sfx(T_ZIP1, "stone_tock", 1.0, 0.9); sfx(T_ZIP1 + 0.05, "stone_tock", 1.0, 1.2)
    sfx(T_GL0 - 0.1, "suspense", 0.6, 1.0); sfx(T_GL0, "click", 0.5, 1.4)
    sfx(T_NL0, "whoosh", 0.35, 1.6); sfx(T_NL0 + 0.12, "tink", 0.9, 1.4); sfx(T_NL0 + 0.18, "creak", 0.8, 1.3); sfx(T_NL0 + 0.4, "stretch", 0.6, 1.3)
    sfx(T_BACK0 - 0.02, "whoosh", 0.7, 1.4); sfx(T_BACK0, "stone_tock", 1.1, 1.0); sfx(T_BACK0 + 0.12, "blip", 0.6, 0.8); sfx(T_BACK0 + 0.24, "blip", 0.5, 1.1)
    for k, ts in enumerate([10.96, 11.12, 11.28, 11.44]):
        sfx(ts, "footstep", 0.7 - 0.14 * k, 1.05)
    sfx(T_GONE - 0.1, "poof", 0.6, 1.4)
    sfx(T_LON, "laser_on", 0.8, 1.2); sfx(T_DIVE, "whoosh", 0.9, 0.9); sfx(T_HIT, "bonk", 1.1, 0.9); sfx(T_HIT + 0.02, "yelp", 0.7, 1.6); sfx(T_HIT + 0.02, "tink", 0.8, 1.0)
    sfx(T_HIT + 0.05, "slide_up", 0.6, 1.0); sfx(T_HIT + 0.36, "thud", 0.8, 1.0); sfx(T_HIT + 0.4, "thud", 0.7, 1.3); sfx(T_HIT + 0.45, "slide_down", 0.6, 1.0); sfx(T_HIT + 0.42, "gasp", 0.7, 1.2)
    sfx(T_RAIN, "prism", 1.2, 1.0); sfx(T_RAIN + 0.02, "tink", 0.9, 1.2); sfx(T_RAIN + 0.5, "cheer", 0.4, 1.2); sfx(T_RAIN + 0.75, "prism", 0.7, 1.12)
    for k in range(4):
        sfx(T_RAIN + 0.26 + k * 0.32, "squeak", 0.4, 1.0 + 0.2 * (k % 2))
    sfx(T_ALARM, "zap", 0.9, 1.0)
    for k in range(4):
        sfx(T_ALARM + 0.05 + k * 0.5, "siren", 0.9 - 0.2 * max(0, k - 1), 1.0)
    sfx(T_ALARM + 0.06, "yelp", 0.9, 0.8); sfx(T_ALARM + 0.1, "yelp", 0.8, 1.6); sfx(T_HUG, "squish", 0.6, 1.2)
    sfx(T_RISE0, "stone_grind", 1.0, 1.4); sfx(T_RISE1, "thunk", 1.0, 0.8); sfx(T_RISE1 - 0.04, "pop", 0.7, 1.5)
    sfx(T_DOME0, "whoosh", 0.9, 0.8); sfx(T_DOME, "glass_clang", 1.2, 1.0); sfx(T_DOME, "thud", 1.0, 0.7)
    sfx(T_TINK, "tink", 1.1, 1.0); sfx(T_TINK + 0.22, "tink", 0.6, 1.2); sfx(T_TINK + 0.1, "squeak", 0.5, 1.2); sfx(T_TINK + 0.26, "squeak", 0.5, 1.4)
    sfx(T_LOOK2, "blip", 0.5, 0.9); sfx(T_LOOK2 + 0.12, "deflate", 0.6, 1.2)
    sfx(T_DAY0, "ffwd", 0.7, 1.6); sfx(T_DAY1 - 0.05, "tweet", 0.9, 1.0); sfx(T_DAY1 + 0.3, "tweet", 0.6, 1.2)
    for k, v in enumerate(VIS):
        sfx(T_CROWD + v[4], "pop", 0.7, 0.8 + 0.12 * k)
    for k, tf in enumerate(FLASHES):
        sfx(tf, "shutter", 1.0, 1.0 + 0.08 * (k % 3))
    sfx(FLASHES[0] + 0.1, "grumble", 0.9, 1.0); sfx(FLASHES[1] + 0.1, "laugh", 0.6, 1.7); sfx(FLASHES[0] + 0.35, "steam", 0.6, 1.2)
    sfx(T_HAT0, "whoosh", 0.7, 1.4); sfx(T_HAT1, "tink", 0.8, 0.8); sfx(T_HAT1 + 0.01, "pillow", 0.8, 1.4)
    sfx(T_HAT1 + 0.1, "gasp", 0.8, 0.8); sfx(T_HAT1 + 0.45, "deflate", 0.5, 1.5); sfx(T_HAT1 + 0.55, "squeak", 0.5, 1.5)
    sfx(T_POSE, "ding", 0.9, 1.3); sfx(T_POSE + 0.02, "boing", 0.5, 1.5)
    sfx(T_FLASH - 0.2, "flash_whine", 0.5, 2.0); sfx(T_FLASH, "shutter", 1.3, 0.85); sfx(T_FLASH + 0.01, "poof", 0.6, 1.2)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
