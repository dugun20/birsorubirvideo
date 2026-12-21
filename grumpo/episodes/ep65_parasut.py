"""Grumpo & Nibbo — Episode 65: 2 Skydivers, 1 Parachute (free fall, 60 fps).

Sky, thousands of feet up: two skydivers, ONE backpack parachute. '1 thing, 2 people'.
Structure F (counter ALTITUDE 10,000 FT -> 0 -> back up to 10,000). Ending: a third one wins (a goose, who can fly anyway).
  0. Already falling: tug-of-war on the pack, glare; Grumpo hip-checks Nibbo away and straps it on, smug.
  1. Nibbo folds into a torpedo and dives: BONK, the pack pops off. Both SWIM through the air after it; Nibbo wins.
  2. Both grab the rip-cord handle: tug -> SNAP. They raise the handle like a trophy ... while the empty pack drifts up.
  3. A passing goose flies into the straps: HONK - FWOOMP. The goose floats away. They look at the handle, at each other,
     down: "!!" - panic, then they flap their arms like the goose. It does not help.
  4. They crash into a bouncy castle (0 FT) ... BOING - all the way back up, past the calm goose, to 10,000 FT.
     Weightless pause, gulp, and down again.
  5. The goose lands on the castle and naps. Whistling, two growing shadows: it takes one step aside, eyes closed. BOING.
Hook: "2 skydivers," / "1 PARACHUTE!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow, cloud, tree, hills, tufts, ground_strip
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 19.7
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"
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



# ---------------------------------------------------------------- faces
def g_face(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = INK
    base = mix_hex("#9466e0", "#ff6a52", red)
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed = f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    brows_flat = f'<path d="M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_sad = f'<path d="M-72 -22 Q -44 -40 -16 -46 M72 -22 Q 44 -40 16 -46" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    if kind == "chatter":
        j = 3 * math.sin(t * 70)
        o.append(f'<ellipse cx="-38" cy="16" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="21" ry="24" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*7+j*0.5:.1f}" cy="{18+ly*6:.1f}" r="7" fill="{ink}"/><circle cx="{36+lx*7+j*0.5:.1f}" cy="{18+ly*6:.1f}" r="7" fill="{ink}"/>' + brows_sad +
                 f'<g transform="translate({j:.1f} 0)"><rect x="-42" y="58" width="84" height="{30 + 6*math.sin(t*90):.1f}" rx="10" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-40 {73 + 3*math.sin(t*90):.1f} h80 M-20 60 v26 M0 60 v26 M20 60 v26" stroke="{ink}" stroke-width="4"/></g>')
    elif kind == "content":
        o.append(cover + closed + brows_flat +
                 f'<path d="M-30 64 q32 26 62 -4" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 '<ellipse cx="-74" cy="52" rx="16" ry="9" fill="#ff7fa0" opacity="0.5"/><ellipse cx="74" cy="52" rx="16" ry="9" fill="#ff7fa0" opacity="0.5"/>')
    elif kind == "bliss":
        o.append(cover + closed + brows_up +
                 f'<ellipse cx="0" cy="74" rx="20" ry="16" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>'
                 '<ellipse cx="-74" cy="52" rx="18" ry="10" fill="#ff7fa0" opacity="0.6"/><ellipse cx="74" cy="52" rx="18" ry="10" fill="#ff7fa0" opacity="0.6"/>')
    elif kind == "oneeye":
        o.append(f'<ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -30 Q 44 -22 16 -12" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 70 q30 -8 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "flat":
        o.append(brows_flat + f'<path d="M-30 72 h60" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 f'<path d="M-60 16 h44 v-24 h-44z M16 16 h44 v-24 h-44z" fill="{base}"/><path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>')
    elif kind == "dread":
        o.append(f'<ellipse cx="-38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="16" rx="22" ry="26" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*7:.1f}" cy="{16+ly*6:.1f}" r="6" fill="{ink}"/><circle cx="{36+lx*7:.1f}" cy="{16+ly*6:.1f}" r="6" fill="{ink}"/>' + brows_sad +
                 f'<path d="M-34 82 q8 -12 17 0 t17 0 t17 0 t17 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif kind == "dizzy":
        o.append(cover + f'<path d="M-54 0 l32 32 M-22 0 l-32 32 M22 0 l32 32 M54 0 l-32 32" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
                 + brows_up + f'<path d="M-30 74 q10 -12 20 0 t20 0 t20 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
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
    closed = f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
    det_b = f'<path d="M-24 -20 l14 6 M24 -20 l-14 6" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    sad_b = f'<path d="M-24 -16 l12 -5 M24 -16 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    if kind == "chatter":
        j = 1.2 * math.sin(t * 70)
        o.append(eyes + sad_b + f'<g transform="translate({j:.1f} 0)"><rect x="-12" y="9" width="24" height="{11 + 2*math.sin(t*90):.1f}" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>'
                 f'<path d="M-12 {14.5+math.sin(t*90):.1f} h24 M-4 10 v10 M4 10 v10" stroke="{d}" stroke-width="1.8"/></g>')
    elif kind == "content":
        o.append(cheeks + closed + f'<path d="M-9 10 q9 9 18 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif kind == "bliss":
        o.append(cheeks + closed + f'<ellipse cx="0" cy="14" rx="6" ry="5" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>'
                 '<ellipse cx="-28" cy="10" rx="10" ry="6" fill="#ff7fa0" opacity="0.5"/><ellipse cx="28" cy="10" rx="10" ry="6" fill="#ff7fa0" opacity="0.5"/>')
    elif kind == "frown":
        o.append(eyes + cheeks + det_b + f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "strain":
        o.append(cheeks + f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
                 + det_b + f'<rect x="-11" y="10" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>')
    elif kind == "sly":
        o.append(cheeks + f'<ellipse cx="{-12+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/><ellipse cx="{16+lx*4:.1f}" cy="{-3+ly*3:.1f}" rx="6" ry="5" fill="{d}"/>'
                 f'<path d="M-22 -9 h18 M8 -9 h18" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif kind == "wow":
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="-4" rx="7" ry="11" fill="{d}"/><ellipse cx="{14+lx*3:.1f}" cy="-4" rx="7" ry="11" fill="{d}"/>'
                 f'<circle cx="{-12+lx*3:.1f}" cy="-8" r="2.5" fill="#fff"/><circle cx="{16+lx*3:.1f}" cy="-8" r="2.5" fill="#fff"/>' + cheeks +
                 f'<ellipse cx="0" cy="20" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/>')
    elif kind == "oops":
        o.append(eyes + cheeks + sad_b + f'<path d="M-12 14 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 '<path d="M26 -26 q8 13 0 18 q-8 -5 0 -18z" fill="#bfefff" stroke="#3a6a8a" stroke-width="2.5"/>')
    elif kind == "splat":
        o.append(f'<path d="M-22 -8 l12 4 l-12 4 M22 -8 l-12 4 l12 4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="0" cy="16" rx="14" ry="8" fill="#7a2a1a" stroke="{d}" stroke-width="3.5"/>' + cheeks)
    elif kind == "dizzy":
        o.append(f'<path d="M-20 -10 l12 12 M-8 -10 l-12 12 M8 -10 l12 12 M20 -10 l-12 12" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-10 14 q5 -6 10 0 t10 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)



# ---------------------------------------------------------------- FX
def dust(x, y, p, s=1.0, col="#ffffff", st="#b8c8dc"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(20 + 24*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def snow_burst(x, y, p, s=1.0, n=14, seed=1):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        v = rnd.uniform(120, 300) * s
        xx = x + math.cos(a) * v * p
        yy = y + math.sin(a) * v * p * 0.8 + 260 * p * p
        r = rnd.uniform(9, 22) * s * (1 - 0.5 * p)
        o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="#ffffff" stroke="#a8c8e0" stroke-width="3" opacity="{1-p*p:.2f}"/>')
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


def drip(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    yy = y + 130 * p * p
    return f'<path d="M{x:.1f} {yy-14:.1f} Q {x+9:.1f} {yy:.1f} {x:.1f} {yy+6:.1f} Q {x-9:.1f} {yy:.1f} {x:.1f} {yy-14:.1f}Z" fill="#bfefff" stroke="#3a6a8a" stroke-width="3" opacity="{1-p*0.5:.2f}"/>'


def heat_wave(x, y, t, op):
    if op <= 0:
        return ""
    o = []
    for k in range(3):
        q = (t * 0.8 + k / 3) % 1
        xx = x - q * 220
        yy = y - 40 * k + 20 * math.sin(q * 8)
        o.append(f'<path d="M{xx:.1f} {yy:.1f} q15 -16 30 0 t30 0 t30 0" fill="none" stroke="#ffcf7a" stroke-width="6" stroke-linecap="round" opacity="{op*math.sin(q*math.pi)*0.8:.2f}"/>')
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


def flames(x, y, w, h, t, seed=0):
    if h <= 1:
        return ""
    o = [f'<ellipse cx="{x:.1f}" cy="{y - h*0.4:.1f}" rx="{w*0.9:.1f}" ry="{h*1.1:.1f}" fill="url(#fireglow)"/>']
    n = max(1, int(w / 26))
    for k in range(n):
        fx = x - w / 2 + (k + 0.5) * w / n
        fh = h * (0.62 + 0.38 * math.sin(t * 11 + k * 2.1 + seed)) * (1.15 if k in (n // 2, n // 2 - 1) else 0.9)
        fw = w / n * 0.8
        o.append(f'<path d="M{fx-fw:.1f} {y:.1f} Q {fx-fw*1.1:.1f} {y-fh*0.5:.1f} {fx+6*math.sin(t*7+k):.1f} {y-fh:.1f} Q {fx+fw*1.1:.1f} {y-fh*0.5:.1f} {fx+fw:.1f} {y:.1f}Z" '
                 f'fill="#ff7a1a" stroke="#c23a0a" stroke-width="3" stroke-linejoin="round"/>'
                 f'<path d="M{fx-fw*0.55:.1f} {y:.1f} Q {fx-fw*0.55:.1f} {y-fh*0.38:.1f} {fx+3*math.sin(t*9+k):.1f} {y-fh*0.66:.1f} Q {fx+fw*0.55:.1f} {y-fh*0.38:.1f} {fx+fw*0.55:.1f} {y:.1f}Z" fill="#ffd23a"/>'
                 f'<path d="M{fx-fw*0.25:.1f} {y:.1f} Q {fx:.1f} {y-fh*0.3:.1f} {fx+fw*0.25:.1f} {y:.1f}Z" fill="#fff6c8"/>')
    return "".join(o)




# ---------------------------------------------------------------- extra faces
def g_face2(x, y, s, rot, sx, sy, kind, t, look=(0, 0), red=0.0):
    ink = INK
    base = mix_hex("#9466e0", "#ff6a52", red)
    lx, ly = look
    cover = f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
    closed = f'<path d="M-56 18 q18 14 36 0 M20 18 q18 14 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
    happy_eyes = f'<path d="M-56 24 q18 -22 36 0 M20 24 q18 -22 36 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>'
    brows_up = f'<path d="M-72 -40 Q -44 -54 -16 -42 M72 -40 Q 44 -54 16 -42" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    brows_pain = f'<path d="M-72 -26 Q -44 -34 -16 -50 M72 -26 Q 44 -34 16 -50" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
    blush = '<ellipse cx="-74" cy="52" rx="17" ry="9" fill="#ff7fa0" opacity="0.55"/><ellipse cx="74" cy="52" rx="17" ry="9" fill="#ff7fa0" opacity="0.55"/>'
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    if kind == "ouch":
        o.append(cover + f'<path d="M-58 2 l30 14 l-30 14 M58 2 l-30 14 l30 14" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
                 + brows_pain + f'<rect x="-46" y="56" width="92" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-44 73 h88 M-16 58 v30 M14 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif kind == "laugh":
        j = 4 * math.sin(t * 34)
        o.append(cover + happy_eyes + brows_up + blush +
                 f'<path d="M-46 {50+j*0.3:.1f} Q 0 {128+j:.1f} 46 {50+j*0.3:.1f} Z" fill="#4a0a14" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-22 {92+j*0.7:.1f} q22 -16 44 0 q-22 14 -44 0z" fill="#ff6a7a"/>')
    elif kind == "chew":
        k = math.sin(t * 15)
        o.append(cover + closed + brows_up + blush +
                 f'<ellipse cx="-62" cy="{62-4*k:.1f}" rx="{20+5*k:.1f}" ry="{16+4*k:.1f}" fill="{base}" stroke="{ink}" stroke-width="5" opacity="0.9"/>'
                 f'<ellipse cx="62" cy="{62+4*k:.1f}" rx="{20-5*k:.1f}" ry="{16-4*k:.1f}" fill="{base}" stroke="{ink}" stroke-width="5" opacity="0.9"/>'
                 f'<path d="M-24 {70+5*k:.1f} q12 {-8-4*k:.1f} 24 0 t24 0" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round"/>')
    elif kind == "chomp":
        o.append(f'<ellipse cx="-38" cy="14" rx="23" ry="27" fill="#fff" stroke="#221c2e" stroke-width="3"/><ellipse cx="38" cy="14" rx="23" ry="27" fill="#fff" stroke="#221c2e" stroke-width="3"/>'
                 f'<circle cx="{-36+lx*6:.1f}" cy="{14+ly*6:.1f}" r="7" fill="{ink}"/><circle cx="{36+lx*6:.1f}" cy="{14+ly*6:.1f}" r="7" fill="{ink}"/>' + brows_up +
                 f'<ellipse cx="-60" cy="66" rx="24" ry="20" fill="{base}" stroke="{ink}" stroke-width="5"/><ellipse cx="60" cy="66" rx="24" ry="20" fill="{base}" stroke="{ink}" stroke-width="5"/>'
                 f'<path d="M-30 80 q30 10 60 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif kind == "lick":
        q = math.sin(t * 9)
        o.append(cover + closed + brows_up + blush +
                 f'<path d="M-28 66 q30 26 60 -2" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>'
                 f'<path d="M18 72 Q 46 {92+6*q:.1f} 70 {60+8*q:.1f} Q 76 {44+8*q:.1f} 62 {46+6*q:.1f} Q 44 {60:.1f} 26 66Z" fill="#ff6a7a" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M40 74 q10 -4 18 -14" stroke="#c83a52" stroke-width="3" fill="none"/>')
    elif kind == "wink":
        o.append(f'<ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>'
                 f'<path d="M20 20 q18 -16 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M-72 -44 Q -44 -58 -16 -44 M72 -26 Q 44 -18 16 -10" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-34 62 q36 30 70 -8" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>' + blush)
    elif kind == "blow":
        o.append(f'<path d="M-60 16 h44 v-24 h-44z M16 16 h44 v-24 h-44z" fill="{base}"/>'
                 f'<path d="M-58 14 h40 M18 14 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>' + brows_pain +
                 f'<ellipse cx="22" cy="76" rx="12" ry="14" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>'
                 '<ellipse cx="66" cy="58" rx="22" ry="17" fill="#9466e0" stroke="#1a0a2e" stroke-width="5"/>')
    elif kind == "flatup":
        o.append(f'<path d="M-60 6 h44 v-24 h-44z M16 6 h44 v-24 h-44z" fill="{base}"/>'
                 f'<path d="M-58 4 h40 M18 4 h40" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>'
                 f'<path d="M-72 -34 Q -44 -26 -16 -18 M72 -34 Q 44 -26 16 -18" fill="none" stroke="{ink}" stroke-width="15" stroke-linecap="round"/>'
                 f'<path d="M-30 74 h60" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    else:
        o.append('</g>')
        return g_face(x, y, s, rot, sx, sy, kind, t, look, red)
    o.append('</g>')
    return "".join(o)


def n_face2(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    if kind == "blow":
        o.append(f'<path d="M-22 -4 h14 M8 -4 h14" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>'
                 f'<path d="M-24 -18 l12 -5 M24 -18 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                 f'<ellipse cx="-8" cy="15" rx="4.5" ry="5.5" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>'
                 '<ellipse cx="-24" cy="12" rx="9" ry="7" fill="#ffd23c" stroke="#3d2a12" stroke-width="2"/>' + cheeks)
    elif kind == "flat":
        o.append(f'<path d="M-21 -3 h14 M7 -3 h14" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-22 -14 h14 M8 -14 h14" stroke="{d}" stroke-width="3.5" stroke-linecap="round"/>'
                 f'<path d="M-8 15 h16" stroke="{d}" stroke-width="4" stroke-linecap="round"/>' + cheeks)
    elif kind == "joy":
        j = 1.5 * math.sin(t * 34)
        o.append(f'<path d="M-21 -2 q7 -10 14 0 M7 -2 q7 -10 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-13 {7+j*0.3:.1f} q13 {20+j:.1f} 26 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>' + cheeks)
    elif kind == "gape":   # looking up, mouth wide open
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-6+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-9+ly*3:.1f}" r="2.2" fill="#fff"/>'
                 f'<ellipse cx="0" cy="17" rx="11" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="4"/><ellipse cx="0" cy="22" rx="6" ry="4" fill="#ff6a7a"/>' + cheeks)
    else:
        o.append('</g>')
        return n_face(x, y, r, rot, sx, sy, kind, t, look)
    o.append('</g>')
    return "".join(o)


def n_face3(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    f = r / 48 * 1.05
    d = "#2a1a10"
    lx, ly = look
    cheeks = ('<ellipse cx="-28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>'
              '<ellipse cx="28" cy="10" rx="8" ry="4.5" fill="#ff7fa0" opacity="0.55"/>')
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    if kind == "wink":
        o.append(f'<ellipse cx="{-14+lx*3:.1f}" cy="-4" rx="6" ry="8" fill="{d}"/><circle cx="{-12+lx*3:.1f}" cy="-7" r="2.2" fill="#fff"/>'
                 f'<path d="M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>' + cheeks)
    elif kind == "grin":
        o.append(f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
                 f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>'
                 f'<path d="M-14 8 q14 16 28 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<path d="M-10 9 h20" stroke="#fff" stroke-width="3"/>' + cheeks)
    else:
        o.append('</g>')
        return n_face2(x, y, r, rot, sx, sy, kind, t, look)
    o.append('</g>')
    return "".join(o)



# ================================================================ EPISODE 65 — scene
Z = 1.30                       # character zoom (pivot 540,1230)
PX, PY = 540.0, 1230.0

def up_lines(x, y, op):
    if op <= 0:
        return ""
    o = []
    for k in range(4):
        xx = x - 60 + k * 40
        o.append(f'<line x1="{xx:.1f}" y1="{y + 40 + (k%2)*30:.1f}" x2="{xx:.1f}" y2="{y + 130 + (k%2)*30:.1f}" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{op:.2f}"/>')
    return "".join(o)


def sparkle_burst(x, y, p, n=8, R=160):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(n):
        a = math.radians(k * 360 / n + 10)
        d = 40 + R * eout(p)
        o.append(star_twinkle(x + d * math.cos(a), y + d * math.sin(a), min(0.99, p * 1.2)))
    return "".join(o)


# ---------------------------------------------------------------- timeline
T_GLARE0, T_GLARE1 = 0.55, 1.25
T_HIP = 1.62
T_DON0, T_DON1 = 1.85, 2.2
T_NSEE = 2.35
T_DIVE0, T_BONK = 3.0, 3.42
T_SWIM0 = 3.95
T_GRAB = 5.05
T_NDON0, T_NDON1 = 5.2, 5.5
T_REACH = 5.95
T_GCORD = 6.2
T_SNAP = 7.2
T_TROPHY = 7.55
T_HONK = 8.3
T_CHUTE = 8.62
T_GONE = 9.35
T_LOOKH = 9.15
T_LOOK2 = 9.75
T_PANIC = 10.15
T_FLAP = 10.95
T_CUT1 = 11.95
T_HIT = 12.45
T_LAUNCH = 12.85
T_CUT2 = 13.2
T_PASS0, T_PASS1 = 13.45, 14.5
T_APEX = 14.9
T_GULP = 15.55
T_DROP = 15.95
T_CUT3 = 16.45
T_GLAND = 17.0
T_LIE = 17.25
T_STEP0, T_STEP1 = 18.0, 18.25
T_HIT2 = 18.42
T_LAUNCH2 = 18.74

PACK0 = (540.0, 1240.0)
MAT = 1490.0                   # bouncy mat surface (world y)
GND = 1625.0


def scene(t):
    if t < T_CUT1:
        return "sky"
    if t < T_CUT2:
        return "castle"
    if t < T_CUT3:
        return "sky"
    return "castle"


ALT = [(0.0, 10000), (2.2, 8800), (5.05, 6200), (T_SNAP, 4600), (T_CHUTE, 3300), (T_PANIC, 1900), (T_CUT1, 500), (T_HIT, 0),
       (T_LAUNCH, 0), (T_CUT2, 900)]
ALT2 = [(T_DROP, 10000), (T_CUT3, 9400), (17.4, 5200), (T_HIT2, 0), (T_LAUNCH2, 0), (T_LAUNCH2 + 0.35, 900), (DUR, 5600)]


def alt(t):
    if T_CUT2 <= t < T_DROP:
        return 900 + 9100 * (1 - (1 - seg(t, T_CUT2, T_APEX)) ** 2.0)
    keys = ALT if t < T_CUT2 else ALT2
    for (a, u), (b, v) in zip(keys, keys[1:]):
        if t <= b:
            return lerp(u, v, seg(t, a, b))
    return keys[-1][1]


def vel(t):
    """scroll speed: + = falling (clouds go up)."""
    if t < T_CUT1:
        return 1.0 + 0.5 * seg(t, T_PANIC, T_CUT1)
    if t < T_CUT2:
        return 0.0
    if t < T_APEX:
        return -2.6 * (1 - seg(t, T_CUT2, T_APEX)) ** 1.0
    if t < T_DROP:
        return 0.0
    return 1.6 * seg(t, T_DROP, T_CUT3)


_SC = [0.0]
for _i in range(int(DUR * 120) + 4):
    _SC.append(_SC[-1] + vel(_i / 120) / 120)


def scroll(t):
    k = t * 120
    i = int(k)
    return lerp(_SC[i], _SC[i + 1], k - i)


# ================================================================ backgrounds
FIELD = ["#8fce6a", "#b9dc72", "#e8d678", "#74bd67", "#a4d86e", "#d9c46a", "#5fae5e", "#c8e08a"]


def ground_far(t):
    a = alt(t) / 10000
    hy = 1235 + 440 * a ** 0.55
    S = 1.0 + 1.3 * (1 - a) ** 3
    o = ['<g>']
    # hazy mountains
    for k in range(9):
        x = -60 + k * 150
        h = (70 + 46 * math.sin(k * 2.3)) * (0.8 + 0.5 * (1 - a))
        o.append(f'<path d="M{x-130} {hy+8:.1f} L{x} {hy-h:.1f} L{x+130} {hy+8:.1f}Z" fill="{"#a9cbe6" if k%2 else "#9cc0df"}"/>'
                 f'<path d="M{x-28} {hy-h*0.78:.1f} L{x} {hy-h:.1f} L{x+28} {hy-h*0.78:.1f} L{x+8} {hy-h*0.7:.1f} L{x-8} {hy-h*0.74:.1f}Z" fill="#eef7ff"/>')
    o.append(f'<rect x="-20" y="{hy:.1f}" width="1120" height="{1960-hy:.1f}" fill="#8fce6a"/>')
    fr = [0, 0.045, 0.11, 0.2, 0.33, 0.52, 0.8, 1.25]
    HH = 640 * S

    def pt(i, f):
        return 540 + (i - 0.35) * (70 + 560 * f) * S, hy + HH * f
    for j in range(len(fr) - 1):
        for i in range(-7, 8):
            sh = 0.5 * (j % 2)
            x0, y0 = pt(i + sh, fr[j]); x1, _ = pt(i + 1 + sh, fr[j]); x2, y1 = pt(i + 1 + sh, fr[j + 1]); x3, _ = pt(i + sh, fr[j + 1])
            if max(x1, x2) < -20 or min(x0, x3) > 1100 or y0 > 1930:
                continue
            c = FIELD[(i * 5 + j * 3 + i * j) % len(FIELD)]
            c = mix_hex(c, "#cfe9f8", max(0, 0.55 - fr[j] * 1.8) + 0.12 * a)
            o.append(f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y0:.1f} L{x2:.1f} {y1:.1f} L{x3:.1f} {y1:.1f}Z" fill="{c}" stroke="#6aa65c" stroke-width="{2+5*fr[j]:.1f}" stroke-opacity="0.7"/>')
            if (i + 2 * j) % 4 == 0 and j >= 2:   # furrows
                for q in (0.25, 0.5, 0.75):
                    o.append(f'<path d="M{lerp(x0,x1,q):.1f} {y0:.1f} L{lerp(x3,x2,q):.1f} {y1:.1f}" stroke="#5d9a50" stroke-width="{2+3*fr[j]:.1f}" opacity="0.4"/>')
            if (i * 3 + j) % 5 == 1 and j >= 1:   # tree clumps
                xx, yy, r = lerp(x3, x2, 0.4), lerp(y0, y1, 0.6), (6 + 40 * fr[j]) * S ** 0.5
                o.append(f'<circle cx="{xx:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="#4f9e4c"/><circle cx="{xx+r*1.1:.1f}" cy="{yy+r*0.2:.1f}" r="{r*0.8:.1f}" fill="#5aa957"/><circle cx="{xx-r*0.2:.1f}" cy="{yy-r*0.4:.1f}" r="{r*0.45:.1f}" fill="#79c46d"/>')
    # river
    d1, d2 = [], []
    for k in range(13):
        f = k / 12 * 1.2
        cx = 540 + (0.95 + 0.55 * math.sin(f * 6 + 0.6)) * (70 + 400 * f) * S
        w = (5 + 52 * f) * S
        d1.append(f"{cx-w:.1f} {hy+HH*f:.1f}"); d2.append(f"{cx+w:.1f} {hy+HH*f:.1f}")
    o.append(f'<path d="M{" L".join(d1)} L{" L".join(reversed(d2))}Z" fill="#6cc3ee" stroke="#4a9fd0" stroke-width="4" stroke-linejoin="round"/>')
    # tiny castle marker, growing
    s = 0.05 + 0.17 * (1 - a) ** 1.6
    o.append(f'<g transform="translate(400 {hy+HH*0.40:.1f}) scale({s:.3f}) translate(-540 {-GND})">{castle_back(0)}{castle_front(0)}</g>')
    o.append(f'<rect x="-20" y="{hy-130:.1f}" width="1120" height="240" fill="url(#hz)"/></g>')
    return "".join(o)


CL = [(150, 0, 1.15, 0.55), (930, 420, 1.35, 0.55), (420, 900, 0.95, 0.5), (860, 1300, 1.0, 0.5), (90, 1650, 1.3, 0.55), (650, 1950, 1.1, 0.5)]
CF = [(40, 300, 2.3), (1060, 1500, 2.6), (30, 2700, 2.4), (1050, 3700, 2.2)]


def sky_bg(t):
    a = alt(t) / 10000
    s = scroll(t)
    o = [f'<rect width="{W}" height="{H}" fill="url(#skyhi)"/>', '<circle cx="880" cy="720" r="210" fill="url(#sunglow)"/><circle cx="880" cy="720" r="62" fill="#fffbe6"/>']
    o.append(ground_far(t))
    for (x, y0, sc, sp) in CL:
        y = (y0 - s * 900 * sp) % 2300 - 190
        o.append(cloud(x, y, sc))
    for (x, y0, sc) in CF:         # fast, close wisps (behind the characters)
        y = (y0 - s * 2300) % 4600 - 500
        if y < 2200:
            o.append(f'<g opacity="0.6">{cloud(x, y, sc)}</g>')
    return "".join(o)


def sky_fg(t):
    """close wisps + wind streaks (screen space)."""
    s = scroll(t)
    v = vel(t)
    o = []
    k = min(1.0, abs(v))
    if k > 0.08:
        rnd = random.Random(7)
        for i in range(16):
            x = rnd.uniform(20, 1060)
            y0 = rnd.uniform(0, 2300)
            sp = rnd.uniform(2600, 3800)
            y = (y0 - s * sp) % 2300 - 200
            L = (90 + rnd.uniform(0, 120)) * min(1.6, abs(v))
            o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y+L:.1f}" stroke="#ffffff" stroke-width="{rnd.uniform(6,10):.1f}" stroke-linecap="round" opacity="{0.55*k:.2f}"/>')
    return "".join(o)


def plane(x, y, s, t):
    pr = 34 * abs(math.sin(t * 60))
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate(-5) scale({s:.3f})">'
            f'<path d="M-150 -10 L-205 -78 L-168 -78 L-110 -22Z" fill="#e8453a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-170 -12 Q -60 -48 70 -46 Q 150 -40 158 0 Q 150 34 60 36 Q -80 34 -170 -2Z" fill="#fff4dc" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-165 -4 Q -60 22 156 8 Q 146 34 60 36 Q -80 34 -165 -4Z" fill="#e8453a"/>'
            f'<path d="M70 -44 Q 112 -40 122 -14 L70 -14Z" fill="#9fdcf7" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-40" y="-34" width="62" height="58" rx="8" fill="#3a3350" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-60 -52 L96 -52 Q 104 -62 92 -68 L-50 -68 Q -66 -62 -60 -52Z" fill="#ffc83a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="20" cy="52" r="16" fill="#3a3350" stroke="{OL}" stroke-width="5"/><circle cx="84" cy="50" r="14" fill="#3a3350" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="166" cy="-2" rx="6" ry="{20+pr:.1f}" fill="#ffffff" opacity="0.75" stroke="{OL}" stroke-width="3"/><circle cx="162" cy="-2" r="9" fill="#ffc83a" stroke="{OL}" stroke-width="5"/></g>')


# ---------------------------------------------------------------- bouncy castle
def tower(x, lean, s=1.0):
    o = [f'<g transform="translate({x:.1f} {GND-60}) rotate({lean:.2f}) scale({s:.3f})">']
    o.append(f'<path d="M-52 20 Q -64 -70 -52 -160 Q -58 -250 -48 -330 H48 Q 58 -250 52 -160 Q 64 -70 52 20Z" fill="#3fa7e8" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M20 18 Q 40 -70 28 -160 Q 34 -250 26 -328 H46 Q 56 -250 50 -160 Q 62 -70 50 18Z" fill="#2b86c8"/>')
    for yy in (-70, -160, -250):
        o.append(f'<path d="M-56 {yy} Q 0 {yy+16} 56 {yy}" fill="none" stroke="#1f6ea8" stroke-width="5"/>')
    o.append('<path d="M-36 -20 Q -44 -60 -38 -110 M-38 -190 Q -42 -220 -36 -240" stroke="#a8dcf8" stroke-width="10" stroke-linecap="round" fill="none"/>')
    o.append(f'<path d="M-74 -322 Q 0 -300 74 -322 Q 34 -400 0 -470 Q -34 -400 -74 -322Z" fill="#ff5a4a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M20 -312 Q 50 -314 72 -322 Q 34 -400 0 -468 Q 22 -390 20 -312Z" fill="#d23a30"/>'
             f'<path d="M0 -468 v-46" stroke="{OL}" stroke-width="7" stroke-linecap="round"/><path d="M2 -512 L52 -496 L2 -480Z" fill="#ffd23c" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


def castle_back(sag, wob=0.0):
    lean = sag * 0.06 + wob
    o = [tower(236, lean), tower(844, -lean)]
    top = GND - 330 + sag * 0.25
    o.append(f'<path d="M256 {GND-40} V{top:.1f} ' + " ".join(f"q 47 -52 94.7 0" for _ in range(6)) + f' V{GND-40}Z" fill="#ffd34a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    for k in range(1, 6):
        x = 256 + k * 94.7
        o.append(f'<path d="M{x:.1f} {top+6:.1f} V{GND-50}" stroke="#e0a21c" stroke-width="6"/>')
    for k in range(6):
        x = 256 + k * 94.7 + 22
        o.append(f'<path d="M{x:.1f} {top+4:.1f} V{top+70:.1f}" stroke="#fff0a8" stroke-width="10" stroke-linecap="round"/>')
    # mat (back surface), sagging
    o.append(f'<path d="M248 {MAT-34} H832 L846 {MAT+20} Q {846-60} {MAT+20+sag*0.5:.1f} 540 {MAT+20+sag*0.95:.1f} Q 294 {MAT+20+sag*0.5:.1f} 234 {MAT+20}Z" fill="#c2402f"/>')
    o.append(f'<path d="M248 {MAT-34} Q 330 {MAT-34+sag*0.7:.1f} 540 {MAT-34+sag:.1f} Q 750 {MAT-34+sag*0.7:.1f} 832 {MAT-34} L850 {MAT+40} V{min(MAT+sag+60, GND-14):.1f} H230 V{MAT+40}Z" fill="#ff6a55" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    return "".join(o)


def castle_front(sag, wob=0.0):
    o = []
    y = MAT + 34
    o.append(f'<path d="M206 {y:.1f} Q 360 {y+sag*0.55:.1f} 540 {y+sag*0.62:.1f} Q 720 {y+sag*0.55:.1f} 874 {y:.1f} Q 910 {y+50:.1f} 874 {GND+4} H206 Q 170 {y+50:.1f} 206 {y:.1f}Z" fill="#3fa7e8" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M206 {GND-24} Q 540 {GND-8} 874 {GND-24} L874 {GND} H206Z" fill="#2b86c8"/>')
    for k in range(1, 8):
        x = 206 + k * 83.5
        b = sag * 0.6 * math.sin(math.pi * k / 8)
        o.append(f'<path d="M{x:.1f} {y+b+4:.1f} V{GND}" stroke="#1f6ea8" stroke-width="5"/>')
    o.append(f'<path d="M224 {y+18:.1f} Q 360 {y+18+sag*0.55:.1f} 540 {y+18+sag*0.62:.1f} Q 720 {y+18+sag*0.55:.1f} 850 {y+18:.1f}" fill="none" stroke="#a8dcf8" stroke-width="9" stroke-linecap="round" stroke-dasharray="54 30"/>')
    return "".join(o)


def meadow(t):
    o = [f'<rect x="-700" y="-700" width="2600" height="3000" fill="url(#skylo)"/>', sun(830, 700)]
    for (x, y, s) in [(200, 760, 1.0), (640, 900, 0.8), (1000, 960, 1.0), (60, 1040, 0.8)]:
        o.append(cloud(x + 12 * t, y, s))
    o.append(hills(0, 1080, int(GND)))
    o.append(tree(80, GND - 20, 1.25) + tree(1010, GND - 24, 1.35))
    o.append(ground_strip(0, 1080, int(GND)))
    return "".join(o)


def sun(x, y):
    return f'<circle cx="{x}" cy="{y}" r="190" fill="url(#sunglow)"/><circle cx="{x}" cy="{y}" r="56" fill="#fffbe6"/>'


def sag_at(t):
    s, w = 0.0, 0.0
    for h, l, A in ((T_HIT, T_LAUNCH, 118), (T_HIT2, T_LAUNCH2, 104)):
        if h <= t < l:
            p = seg(t, h, l)
            s = A * (eout(min(1, p / 0.45)) if p < 0.45 else 1 + 0.06 * math.sin((p - .45) * 20))
        elif l <= t < l + 1.2:
            d = t - l
            s = A * math.exp(-4.2 * d) * math.cos(24 * d)
            w = 3 * math.exp(-3 * d) * math.sin(22 * d)
    if T_GLAND <= t < T_HIT2:
        d = t - T_GLAND
        s = 26 * math.exp(-4 * d) * math.cos(16 * d) + 10
    return s, w


# ================================================================ props
def pack_art(rot=0, handle=True):
    o = [f'<path d="M-62 -72 Q 0 -96 62 -72 Q 78 0 68 72 Q 0 94 -68 72 Q -78 0 -62 -72Z" fill="#ff8a2a" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>',
         '<path d="M26 -82 Q 52 -80 60 -70 Q 74 0 66 70 Q 44 82 22 84 Q 40 0 26 -82Z" fill="#dd6410"/>',
         f'<path d="M-64 -50 Q 0 -8 64 -50 Q 66 -76 58 -72 Q 0 -94 -60 -72 Q -68 -70 -64 -50Z" fill="#ffb14a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>',
         f'<rect x="-44" y="10" width="88" height="54" rx="14" fill="#ffb14a" stroke="{OL}" stroke-width="5"/>'
         # little canopy icon
         f'<path d="M-22 38 Q -20 18 0 18 Q 20 18 22 38Z" fill="#ffffff" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/><path d="M-20 39 L0 56 L20 39" fill="none" stroke="{OL}" stroke-width="3.5"/>',
         f'<circle cx="0" cy="-26" r="8" fill="#ffe08a" stroke="{OL}" stroke-width="4"/>']
    return "".join(o)


def handle_art(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.2f})"><rect x="-26" y="-18" width="52" height="36" rx="14" fill="none" stroke="{OL}" stroke-width="20"/>'
            '<rect x="-26" y="-18" width="52" height="36" rx="14" fill="none" stroke="#ff2f3f" stroke-width="10"/></g>')


def pack_loose(x, y, rot, t, s=1.0, handle=True, sy=1.0):
    fl = 10 * math.sin(t * 24)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f} {s*sy:.3f})">']
    for sx in (-1, 1):
        d = f"M{sx*44} -64 Q {sx*(118+fl):.1f} {-70+fl:.1f} {sx*(104-fl):.1f} 4 Q {sx*98} 52 {sx*52} 60"
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="24" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#2fb5a8" stroke-width="13" stroke-linecap="round"/>')
    o.append(pack_art())
    if handle:
        o.append(handle_art(100, 8, 80, 0.8))
    o.append('</g>')
    return "".join(o)


def worn_back(x, y, rot, sx, sy):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f}) translate(0 -46) scale(1.52 1.42)">{pack_art()}</g>'


def worn_front(x, y, rot, sx, sy, r, handle=True):
    k = r / 120
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*k:.3f} {sy*k:.3f})">']
    for s in (-1, 1):
        d = f"M{s*72} -97 Q {s*122} -10 {s*80} 90"
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="26" stroke-linecap="butt"/><path d="{d}" fill="none" stroke="#2fb5a8" stroke-width="15" stroke-linecap="butt"/>')
    if handle:
        o.append(handle_art(-94, 44, 90, 0.85))
    o.append('</g>')
    return "".join(o)


def goggles(x, y, rot, sx, sy, r, lens):
    k = r / 120
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*k:.3f} {sy*k:.3f})">'
            f'<path d="M-94 -76 Q 0 -112 94 -76" fill="none" stroke="{OL}" stroke-width="24"/><path d="M-93 -76 Q 0 -112 93 -76" fill="none" stroke="#6b4a3a" stroke-width="13"/>'
            f'<rect x="-58" y="-114" width="54" height="42" rx="19" fill="{lens}" stroke="{OL}" stroke-width="8"/><rect x="4" y="-114" width="54" height="42" rx="19" fill="{lens}" stroke="{OL}" stroke-width="8"/>'
            '<path d="M-46 -100 l12 -6 M16 -100 l12 -6" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>')


CAN = ["#ff5a4a", "#ffffff", "#3fa7e8", "#ffffff", "#ff5a4a", "#ffffff", "#3fa7e8"]


def canopy(cx, cy, w, h, px, py, op=1.0, lines=True):
    """dome with bottom centre at (cx,cy); lines to (px,py)."""
    o = []
    n = 7
    xs = [cx - w + 2 * w * k / n for k in range(n + 1)]
    if lines:
        for k in range(0, n + 1):
            o.append(f'<path d="M{xs[k]:.1f} {cy:.1f} L{px + (k-3.5)*8:.1f} {py:.1f}" stroke="{OL}" stroke-width="4"/>')
    for k in range(n):
        x0, x1 = xs[k], xs[k + 1]
        u0, u1 = (x0 - cx) * 0.62, (x1 - cx) * 0.62
        o.append(f'<path d="M{x0:.1f} {cy:.1f} C {x0:.1f} {cy-h*0.75:.1f} {cx+u0:.1f} {cy-h:.1f} {cx:.1f} {cy-h:.1f} C {cx+u1:.1f} {cy-h:.1f} {x1:.1f} {cy-h*0.75:.1f} {x1:.1f} {cy:.1f} Q {(x0+x1)/2:.1f} {cy-h*0.14:.1f} {x0:.1f} {cy:.1f}Z" fill="{CAN[k]}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M{cx-w*0.62:.1f} {cy-h*0.62:.1f} Q {cx-w*0.4:.1f} {cy-h*0.88:.1f} {cx-w*0.12:.1f} {cy-h*0.93:.1f}" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="0.6"/>')
    return "".join(o)


# ---------------------------------------------------------------- goose (faces right)
def goose(x, y, t, rot=0, s=1.0, mode="fly", eye="calm", beak=0.0, pack=False, look=0.0, wave=0.0, sy=1.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f} {s*sy:.3f})">']
    WH, SH = "#ffffff", "#d5dfec"

    def wing(back):
        if mode == "fly":
            f = math.sin(t * 17)
            tipy = -150 * f - 10
            dx = 26 if back else 0
            c = SH if back else "#eef3fa"
            return (f'<path d="M{-34+dx} -22 Q {-60+dx} {tipy*0.7:.1f} {-96+dx} {tipy:.1f} Q {-60+dx} {tipy*0.92+18:.1f} {-46+dx} {tipy*0.75+22:.1f} Q {-20+dx} {tipy*0.72+24:.1f} {-10+dx} {tipy*0.55+26:.1f} Q {18+dx} {tipy*0.5+20:.1f} {38+dx} -14Z" '
                    f'fill="{c}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
        if back:
            return ""
        if wave > 0:
            a = 52 + 24 * math.sin(t * 20)
            return f'<g transform="translate(-6 -8) rotate({a*wave:.1f})"><path d="M-24 12 Q -56 -50 -34 -122 Q -14 -104 -6 -84 Q 6 -60 26 6 Q 0 26 -24 12Z" fill="#eef3fa" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/></g>'
        return (f'<path d="M34 -20 Q 6 -36 -44 -20 Q -86 -6 -112 14 Q -60 40 -10 28 Q 32 16 34 -20Z" fill="#eef3fa" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
                f'<path d="M-88 14 Q -60 12 -40 4 M-66 26 Q -40 22 -20 12" fill="none" stroke="{SH}" stroke-width="6" stroke-linecap="round"/>')
    o.append(wing(True))
    # legs
    if mode == "fly":
        o.append(f'<path d="M-62 30 L-122 44 M-50 36 L-108 58" stroke="{OL}" stroke-width="15" stroke-linecap="round"/><path d="M-62 30 L-122 44 M-50 36 L-108 58" stroke="#ff9a2a" stroke-width="7" stroke-linecap="round"/>')
    elif mode == "hang":
        q = 8 * math.sin(t * 5)
        for lx in (-26, 12):
            o.append(f'<path d="M{lx} 40 L{lx+q:.1f} 92 L{lx+26+q:.1f} 98" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><path d="M{lx} 40 L{lx+q:.1f} 92 L{lx+26+q:.1f} 98" fill="none" stroke="#ff9a2a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    elif mode == "lie":
        o.append(f'<path d="M40 36 L92 30 L104 8 M20 44 L78 48 L94 28" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/><path d="M40 36 L92 30 L104 8 M20 44 L78 48 L94 28" fill="none" stroke="#ff9a2a" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    # neck path + head position
    if mode == "fly":
        hx, hy = 146, -62
        nk = f"M58 -10 Q 96 -14 {hx-6} {hy+6}"
    elif mode == "hang":
        hx, hy = 92 + 6 * look, -118
        nk = f"M54 -4 Q 104 -40 {hx-6} {hy+8}"
    else:
        hx, hy = -52, -112
        nk = f"M-46 0 Q -78 -50 {hx} {hy+8}"
    # tail + body
    if mode != "lie":
        o.append(f'<path d="M-78 -18 L-136 -40 L-124 -14 L-138 4 L-78 22Z" fill="{WH}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="{nk}" fill="none" stroke="{OL}" stroke-width="50" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="0" cy="4" rx="92" ry="50" fill="{WH}" stroke="{OL}" stroke-width="7"/><path d="M-84 20 Q 0 58 84 20 Q 50 54 0 52 Q -50 54 -84 20Z" fill="{SH}"/>')
    o.append(f'<path d="{nk}" fill="none" stroke="{WH}" stroke-width="37" stroke-linecap="round"/>')
    if pack:
        if mode == "lie":
            pass
        else:
            d = "M34 -44 Q 66 4 30 50"
            o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="24"/><path d="{d}" fill="none" stroke="#2fb5a8" stroke-width="13"/>')
            o.append(f'<g transform="translate(-22 -74) rotate(-90) scale(0.66)">{pack_art()}</g>')
    o.append(wing(False))
    # head
    hr = 0
    fl = 1
    if mode == "lie":
        hr = -14
    if look < 0:
        hr = 0
    o.append(f'<g transform="translate({hx:.1f} {hy:.1f}) rotate({hr}) scale({fl} 1)">')
    o.append(f'<circle r="34" fill="{WH}" stroke="{OL}" stroke-width="7"/>')
    if beak > 0:
        o.append(f'<path d="M24 6 L{74-8*beak:.1f} {14+26*beak:.1f} Q 50 {26+16*beak:.1f} 20 22Z" fill="#e06f10" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
        o.append(f'<path d="M26 -14 Q 58 {-20-10*beak:.1f} 84 {-4-14*beak:.1f} Q 60 8 26 10Z" fill="#ff9a2a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    else:
        o.append(f'<path d="M26 -14 Q 58 -18 84 0 Q 62 18 24 16Z" fill="#ff9a2a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/><path d="M30 5 Q 56 6 74 3" stroke="{OL}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    if eye == "closed":
        o.append(f'<path d="M-8 -6 q9 8 18 0" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>')
    elif eye == "wide":
        o.append(f'<circle cx="2" cy="-8" r="13" fill="#fff" stroke="{OL}" stroke-width="4"/><circle cx="4" cy="-8" r="5" fill="{OL}"/>')
    else:   # calm, half-lidded
        o.append(f'<circle cx="2" cy="-7" r="12" fill="#fff" stroke="{OL}" stroke-width="4"/><circle cx="{4+3*look:.1f}" cy="{-4+(4*look if look>0 else 0):.1f}" r="6" fill="{OL}"/><path d="M-12 -9 A 14 14 0 0 1 16 -9Z" fill="{SH}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    o.append('</g></g>')
    return "".join(o)


# ================================================================ character states
def flut(x, y, t, ph=0.0, r=120, k=1.0):
    """arms blown upwards by the wind."""
    a = 10 * math.sin(t * 27 + ph)
    b = 10 * math.cos(t * 31 + ph)
    return [(x - r * 1.18 + a, y - r * 0.62 + b), (x + r * 1.18 + b, y - r * 0.62 - a)]


def flap_hands(x, y, t, ph, r=120):
    f = math.sin(t * 34 + ph)
    return [(x - r * 1.45, y - 10 - 100 * f), (x + r * 1.45, y - 10 - 100 * f)]


def jit(t, ph):
    return 5 * math.sin(t * 19 + ph), 7 * math.sin(t * 13 + ph * 2), 2.6 * math.sin(t * 16 + ph)


def base(x, y):
    return dict(x=x, y=y, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), red=0.0, steam=0.0, hands=None, stars=False, vis=True, pack=False, front=True)


def cord_handle(t):
    """rip-cord handle while both pull."""
    if t < T_GCORD:
        return 610.0 - 60, 1300.0
    p = seg(t, T_GCORD, T_SNAP)
    w = 26 * math.sin((t - T_GCORD) * 15) * (1 - 0.5 * p)
    return lerp(545, 500, p) + w, 1300 + 8 * math.sin(t * 40)


def trophy_xy(t):
    p = eback(seg(t, T_SNAP + 0.1, T_TROPHY))
    y = lerp(1300, 1395, p)
    if T_TROPHY <= t < T_HONK:
        y -= 26 * abs(math.sin((t - T_TROPHY) * 9))
    return lerp(480, 540, cl(p)), y


def g_state(t):
    j = jit(t, 0.0)
    s = base(300, 1245)
    x, y = s["x"], s["y"]
    if t < T_HIP:
        w = 30 * math.sin(t * 13)
        s.update(x=292 + w, y=1245, ex="angry", rot=-8 + 6 * math.sin(t * 13), look=(1, 0), red=0.25 * seg(t, 0.4, 1.2))
        px = 540 + w
        s["hands"] = [(px - 92, 1212 + 8 * math.sin(t * 30)), (px - 84, 1276)]
        if t > T_HIP - 0.16:
            q = seg(t, T_HIP - 0.16, T_HIP)
            s["x"] += 150 * ein(q); s["rot"] = 26 * q
    elif t < T_DIVE0 + 0.2:
        q = eout(seg(t, T_HIP, T_HIP + 0.4))
        s.update(x=lerp(440, 420, q), y=lerp(1245, 1330, q), rot=lerp(26, 0, q), ex="smug" if t > T_HIP + 0.2 else "angry")
        x, y = s["x"], s["y"]
        s["pack"] = t >= T_DON1
        if t < T_DON1:
            p = eio(seg(t, T_DON0, T_DON1))
            h = (lerp(560, x + 20, p), lerp(1240, y - 150, p))
            s["hands"] = [(h[0] - 70, h[1] + 20), (h[0] + 70, h[1] + 20)]
        else:
            pat = 14 * abs(math.sin((t - T_DON1) * 16))
            s["hands"] = [(x - 104 - pat, y + 30), (x + 104 + pat, y + 30)]
            if t > 2.6:
                s["face"] = "laugh"; s["ex"] = "none"
                s["hands"] = [(x - 104, y + 30), (x + 172, y - 110 + 26 * math.sin(t * 20))]
                s["look"] = (0.6, -1)
    elif t < T_BONK:
        s.update(x=420, y=1330, face="laugh", ex="none", pack=True); x, y = 420, 1330
        s["hands"] = [(x - 104, y + 30), (x + 172, y - 110 + 26 * math.sin(t * 20))]
    elif t < T_SWIM0:
        q = seg(t, T_BONK, T_SWIM0)
        s.update(x=lerp(420, 250, eout(q)), y=1330 + 130 * math.sin(math.pi * min(1, q * 1.1)) * 0.9 - 40 * q, rot=-360 * eout(q), face="dizzy", ex="none")
        k = math.exp(-8 * q) * math.cos(16 * q)
        s["sx"], s["sy"] = 1 + 0.35 * k, 1 - 0.4 * k
        s["stars"] = q > 0.3
        s["hands"] = flut(s["x"], s["y"], t)
    elif t < T_GRAB:
        q = seg(t, T_SWIM0, T_GRAB)
        ph = (t - T_SWIM0) * 14
        stroke = 0.5 + 0.5 * math.sin(ph)
        s.update(x=lerp(250, 415, q ** 1.3) + 10 * math.cos(ph), y=lerp(1310, 1400, q), rot=18 + 5 * math.sin(ph), ex="angry", look=(1, 0.4), red=0.2)
        x, y = s["x"], s["y"]
        s["hands"] = [(x + lerp(-120, 110, stroke), y - 105), (x + lerp(60, 185, stroke), y + 60 - 30 * stroke)]
        if t > T_GRAB - 0.2:
            r = seg(t, T_GRAB - 0.2, T_GRAB)
            s["hands"] = [(x + 130 + 60 * r, y - 40), (x + 130 + 60 * r, y + 50)]
    elif t < T_GCORD:
        q = seg(t, T_GRAB, T_GRAB + 0.3)
        s.update(x=lerp(415, 330, eout(seg(t, T_GRAB, T_REACH))), y=lerp(1400, 1320, eout(seg(t, T_GRAB, T_REACH))), ex="shock" if t < T_REACH - 0.2 else "angry", look=(1, -0.2), red=0.5 * seg(t, 5.5, 6))
        x, y = s["x"], s["y"]
        s["hands"] = [(x + 100, y - 50), (x + 120, y + 60)] if t < T_GRAB + 0.4 else flut(x, y, t)
        if t > T_REACH - 0.05:
            r = eio(seg(t, T_REACH - 0.05, T_GCORD))
            hx, hy = cord_handle(t)
            s["x"] = lerp(330, 335, r)
            s["hands"] = [(lerp(x + 120, hx - 26, r), lerp(y - 60, hy - 12, r)), (lerp(x + 120, hx - 26, r), lerp(y + 30, hy + 14, r))]
    elif t < T_SNAP:
        hx, hy = cord_handle(t)
        p = seg(t, T_GCORD, T_SNAP)
        s.update(x=lerp(335, 292, p) + (hx - 520) * 0.4, y=1320, rot=-14 - 8 * p, ex="angry", red=0.4 + 0.4 * p, look=(1, 0), steam=0.0)
        s["hands"] = [(hx - 28, hy - 14), (hx - 28, hy + 14)]
    elif t < T_LOOKH:
        q = eout(seg(t, T_SNAP, T_TROPHY))
        s.update(x=lerp(290, 336, q), y=lerp(1320, 1500, q), rot=-30 * math.sin(math.pi * q), face="laugh" if t < T_HONK + 0.1 else None, ex="none" if t < T_HONK + 0.1 else "shock")
        if t < T_HONK:
            s["y"] -= 26 * abs(math.sin((t - T_TROPHY) * 9)) * seg(t, T_TROPHY, T_TROPHY + .1)
        hx, hy = trophy_xy(t)
        s["look"] = (0.8, -1)
        s["hands"] = [(s["x"] - 140, s["y"] - 60 + 10 * math.sin(t * 25)), (hx - 28, hy)]
    elif t < T_PANIC:
        s.update(x=336, y=1500, ex="suspicious" if t < T_LOOK2 else "none", face=None if t < T_LOOK2 else "flat", look=(1, -0.6) if t < T_LOOK2 else (1, 0))
        hx, hy = trophy_xy(t)
        s["hands"] = [(196, 1450 + 8 * math.sin(t * 25)), (hx - 28, hy)]
    elif t < T_FLAP:
        q = eback(seg(t, T_PANIC + 0.12, T_PANIC + 0.42))
        x = lerp(336, 428, q)
        y = 1400 - 0 * q + lerp(100, 0, q)
        s.update(x=x + 4 * math.sin(t * 70), y=y, ex="shock", look=(0.2, 1))
        s["hands"] = flut(x, y, t * 1.6) if t < T_PANIC + 0.3 else [(x - 40, y - 135), (x + 200, y - 30)]
        s["sy"] = 1.05 + 0.03 * math.sin(t * 60); s["sx"] = 0.97
    elif t < T_CUT1:
        q = eio(seg(t, T_FLAP, T_FLAP + 0.25))
        x = lerp(428, 300, q); y = 1400 - 10 * math.sin(t * 34)
        s.update(x=x, y=y, ex="none", face="ouch", red=0.4, hands=flap_hands(x, y, t, 0))
        if t > T_CUT1 - 0.25:
            s.update(ex="shock", face=None, look=(0, 1))
    elif t < T_CUT2:
        return castle_pos(t, s, 424, GR, T_HIT, T_LAUNCH, "g")
    elif t < T_CUT3:
        up = 1 - seg(t, T_CUT2, T_APEX)
        x = lerp(270, 335, eio(seg(t, T_PASS1 - 0.1, T_APEX + 0.2))) + 10 * math.sin(t * 9) * up
        y = 1330 + 26 * math.sin(t * 2.4)
        s.update(x=x, y=y, ex="shock", look=(0, -1))
        s["sy"] = 1 + 0.2 * up; s["sx"] = 1 - 0.13 * up
        s["hands"] = [(x - 100 + 6 * math.sin(t * 40), y + 150 * up + 40 * (1 - up)), (x + 100, y + 150 * up + 40 * (1 - up))]
        if T_PASS0 + 0.1 < t < T_PASS1:
            s["look"] = (0.9, lerp(-1, 1, seg(t, T_PASS0, T_PASS1)))
        if t >= T_APEX:
            s.update(ex="suspicious", look=(0, 0.2), rot=8 * math.sin((t - T_APEX) * 3))
            s["hands"] = [(x - 150, y - 10 + 12 * math.sin(t * 6)), (x + 150, y + 6 - 12 * math.sin(t * 6))]
            if t > T_APEX + 0.3:
                s.update(ex="none", face="flat", look=(1, 0))
            if t > T_GULP:
                s.update(ex="none", face="dread", look=(0.1, 1))
        if t >= T_DROP:
            q = seg(t, T_DROP, T_CUT3)
            s.update(ex="shock", face=None, look=(0, 1), y=y - 60 * math.sin(math.pi * min(1, q * 2) / 2) + 900 * ein(cl(q * 1.15)))
            s["sy"] = 1 + 0.2 * q; s["hands"] = flut(x, s["y"], t)
    else:
        return castle_pos(t, s, 556, GR, T_HIT2, T_LAUNCH2, "g")
    if t < T_CUT1:
        k = 1.0
        s["x"] += j[0] * k; s["y"] += j[1] * k; s["rot"] += j[2] * k
    if s["hands"] is None:
        s["hands"] = flut(s["x"], s["y"], t)
    return s


def castle_pos(t, s, x, r, hit, lau, who):
    sag, _ = sag_at(t)
    top = MAT - r + 26
    fall0 = hit - 0.42
    if t < hit:
        q = seg(t, fall0, hit)
        if t < fall0:
            s["vis"] = False
        y = lerp(480, top, q)
        s.update(x=x, y=y, sy=1.16, sx=0.9, look=(0, 1))
        if who == "g":
            s["ex"] = "shock"
        else:
            s.update(ex="none", face="wow")
        s["hands"] = flut(x, y, t)
    elif t < lau:
        p = seg(t, hit, lau)
        c = eout(min(1, p / 0.4))
        s.update(x=x, y=top + sag * 0.8 + r * 0.26 * c, sx=1 + 0.26 * c, sy=1 - 0.3 * c)
        s.update(ex="none", face="ouch" if who == "g" else "splat")
        s["hands"] = [(x - r * 1.3, s["y"] - 40), (x + r * 1.3, s["y"] - 40)]
    else:
        q = (t - lau) / 0.36
        y = top + 60 - 1150 * q
        s.update(x=x, y=y, sy=1.24, sx=0.85, ex="shock", face=None, look=(0, -1))
        if who == "n":
            s.update(ex="none", face="wow")
        s["hands"] = [(x - 60, y + r * 1.35), (x + 60, y + r * 1.35)]
        if q > 1.4:
            s["vis"] = False
    return s


def n_state(t):
    j = jit(t, 2.0)
    s = base(780, 1245)
    s["ex"] = "happy"
    if t < T_HIP:
        w = 30 * math.sin(t * 13)
        s.update(x=786 + w, y=1245, ex="none", face="strain", rot=8 + 6 * math.sin(t * 13), look=(-1, 0))
        px = 540 + w
        s["hands"] = [(px + 84, 1212 - 8 * math.sin(t * 30)), (px + 92, 1276)]
    elif t < T_NSEE - 0.1:
        q = seg(t, T_HIP, T_NSEE - 0.1)
        s.update(x=lerp(786, 850, eout(q)), y=1245 - 640 * eout(q) , rot=540 * eout(q), ex="none", face="wow")
        s["hands"] = flut(s["x"], s["y"], t)
        if q > 0.7:
            s["vis"] = False
    elif t < T_DIVE0:
        q = eout(seg(t, T_NSEE - 0.1, T_NSEE + 0.25))
        s.update(x=800, y=lerp(560, 930, q), ex="none", face="wow" if t < 2.62 else "sly", look=(-0.8, 0.8))
        s["hands"] = flut(s["x"], s["y"], t, 1, NR)
        if t > 2.7:
            r = eio(seg(t, 2.7, T_DIVE0))
            s["y"] -= 40 * r; s["rot"] = -30 * r
            s["face"] = "frown" if r < .5 else "strain"
    elif t < T_BONK:
        q = seg(t, T_DIVE0, T_BONK)
        e = ein(q) * 0.6 + q * 0.4
        x, y = lerp(800, 490, e), lerp(890, 1180, e)
        s.update(x=x, y=y, rot=-44, sx=0.84, sy=1.2, ex="none", face="strain")
        s["hands"] = [(x + 60, y - 100), (x + 100, y - 60)]
    elif t < T_SWIM0:
        q = seg(t, T_BONK, T_SWIM0)
        s.update(x=lerp(490, 820, eout(q)), y=lerp(1180, 1170, q) - 90 * math.sin(math.pi * q), rot=300 * eout(q) + 60 * q, ex="none", face="splat" if q < 0.5 else "grin", look=(-0.6, 1))
        k = math.exp(-8 * q) * math.cos(16 * q)
        s["sx"], s["sy"] = 1 + 0.3 * k, 1 - 0.35 * k
    elif t < T_GRAB:
        q = seg(t, T_SWIM0, T_GRAB)
        ph = (t - T_SWIM0) * 26
        s.update(x=lerp(820, 690, q ** 1.4), y=lerp(1170, 1370, q) + 8 * math.sin(ph), rot=-20 + 6 * math.sin(ph), ex="none", face="strain" if q < 0.8 else "grin", look=(-1, 0.4))
        x, y = s["x"], s["y"]
        R = 150
        s["hands"] = [(x - 40 + R * math.cos(-ph), y + R * 0.95 * math.sin(-ph)), (x - 40 + R * math.cos(-ph + math.pi), y + R * 0.95 * math.sin(-ph + math.pi))]
        if t > T_GRAB - 0.12:
            s["hands"] = [(x - 130, y - 20), (x - 120, y + 50)]
    elif t < T_REACH:
        q = eback(seg(t, T_GRAB, T_NDON0))
        s.update(x=lerp(690, 745, q), y=lerp(1370, 1290, q), ex="joy" if t < 5.7 else "none", face=None if t < 5.7 else "sly", look=(-0.7, 0.3))
        x, y = s["x"], s["y"]
        s["pack"] = t >= T_NDON1
        if t < T_NDON1:
            p = eio(seg(t, T_NDON0, T_NDON1))
            hx, hy = lerp(x - 120, x, p), lerp(y + 30, y - 160, p)
            s["hands"] = [(hx - 66, hy + 20), (hx + 66, hy + 20)]
        else:
            s["hands"] = [(x - 100, y + 44), (x + 104, y + 40)]
    elif t < T_SNAP:
        hx, hy = cord_handle(t)
        p = seg(t, T_GCORD, T_SNAP)
        s.update(x=lerp(745, 800, p) + (hx - 520) * 0.4, y=1290, pack=True, rot=lerp(0, 16, p), ex="none", face="frown" if t < T_GCORD + 0.25 else "strain", look=(-1, 0))
        r = eio(seg(t, T_REACH, T_GCORD))
        s["hands"] = [(lerp(645, hx + 28, r), lerp(1334, hy, r)), (s["x"] + 100, s["y"] + 40)]
    elif t < T_LOOKH:
        q = eout(seg(t, T_SNAP, T_TROPHY))
        s.update(x=lerp(800, 744, q), y=lerp(1290, 1506, q), rot=30 * math.sin(math.pi * q), ex="joy" if t < T_HONK + 0.1 else "none", face=None if t < T_HONK + 0.1 else "gape")
        if t < T_HONK:
            s["y"] -= 26 * abs(math.sin((t - T_TROPHY) * 9)) * seg(t, T_TROPHY, T_TROPHY + .1)
        hx, hy = trophy_xy(t)
        s["look"] = (-0.8, -1)
        s["hands"] = [(hx + 28, hy), (s["x"] + 132, s["y"] - 60 + 10 * math.sin(t * 25))]
    elif t < T_PANIC:
        s.update(x=744, y=1506, ex="none", face="oops" if t < T_LOOK2 else "flat", look=(-1, -0.6) if t < T_LOOK2 else (-1, 0))
        hx, hy = trophy_xy(t)
        s["hands"] = [(hx + 28, hy), (876, 1450 + 8 * math.sin(t * 25))]
    elif t < T_FLAP:
        q = eback(seg(t, T_PANIC + 0.12, T_PANIC + 0.42))
        x = lerp(744, 652, q); y = 1406 + lerp(100, 0, q)
        s.update(x=x + 4 * math.sin(t * 74), y=y, ex="none", face="wow", look=(0, 1))
        s["hands"] = flut(x, y, t * 1.6, 1, NR) if t < T_PANIC + 0.3 else [(x - 190, y + 30), (x + 40, y - 130)]
        s["sy"] = 1.05 + 0.03 * math.sin(t * 60 + 1); s["sx"] = 0.97
    elif t < T_CUT1:
        q = eio(seg(t, T_FLAP, T_FLAP + 0.25))
        x = lerp(652, 784, q); y = 1400 - 10 * math.sin(t * 34 + 1)
        s.update(x=x, y=y, ex="none", face="strain", hands=flap_hands(x, y, t, 1.0, NR))
        if t > T_CUT1 - 0.25:
            s.update(face="wow", look=(0, 1))
    elif t < T_CUT2:
        return castle_pos(t, s, 656, NR, T_HIT, T_LAUNCH, "n")
    elif t < T_CUT3:
        up = 1 - seg(t, T_CUT2, T_APEX)
        x = lerp(812, 745, eio(seg(t, T_PASS1 - 0.1, T_APEX + 0.2))) + 10 * math.sin(t * 9 + 2) * up
        y = 1370 + 26 * math.sin(t * 2.4 + 1.5)
        s.update(x=x, y=y, ex="none", face="wow", look=(0, -1))
        s["sy"] = 1 + 0.2 * up; s["sx"] = 1 - 0.13 * up
        s["hands"] = [(x - 95 + 6 * math.sin(t * 40), y + 140 * up + 40 * (1 - up)), (x + 95, y + 140 * up + 40 * (1 - up))]
        if T_PASS0 + 0.1 < t < T_PASS1 + 0.1:
            s.update(face="gape", look=(-0.9, lerp(-1, 1, seg(t, T_PASS0, T_PASS1))))
        if t >= T_APEX:
            s.update(ex="happy", face=None, rot=-8 * math.sin((t - T_APEX) * 3))
            s["hands"] = [(x - 140, y - 10 - 12 * math.sin(t * 6)), (x + 140, y + 6 + 12 * math.sin(t * 6))]
            if t > T_APEX + 0.35:
                s.update(ex="none", face="flat", look=(-1, 0))
            if t > T_GULP:
                s.update(ex="none", face="oops", look=(0, 1))
        if t >= T_DROP:
            q = seg(t, T_DROP + 0.08, T_CUT3)
            s.update(ex="none", face="wow", y=y - 60 * math.sin(math.pi * min(1, q * 2) / 2) + 900 * ein(cl(q * 1.15)))
            s["sy"] = 1 + 0.2 * q; s["hands"] = flut(x, s["y"], t, 1, NR)
    else:
        return castle_pos(t, s, 744, NR, T_HIT2 + 0.0, T_LAUNCH2, "n")
    if t < T_CUT1:
        s["x"] += j[0]; s["y"] += j[1]; s["rot"] += j[2]
    if s["hands"] is None:
        s["hands"] = flut(s["x"], s["y"], t, 1, NR)
    return s


def pack_state(t):
    """loose pack (x, y, rot, scale, handle) or None when worn."""
    if t < T_HIP:
        w = 30 * math.sin(t * 13)
        return 540 + w, 1244, 8 * math.sin(t * 13), 1.0 + 0.05 * math.sin(t * 26), True
    if t < T_DON1:
        p = eio(seg(t, T_DON0, T_DON1))
        return lerp(560, 440, p), lerp(1240, 1170, p) - 30 * math.sin(math.pi * p), lerp(0, 0, p), lerp(1, 1.2, p), True
    if T_BONK <= t < T_NDON1:
        if t < T_GRAB:
            q = eout(seg(t, T_BONK, T_SWIM0))
            x, y = lerp(420, 556, q), lerp(1250, 1420, q) - 330 * math.sin(math.pi * seg(t, T_BONK, T_SWIM0)) * 0.7
            return x + 6 * math.sin(t * 7), y + 10 * math.sin(t * 5), 380 * q + 16 * math.sin(t * 6), 1.0, True
        n = n_state(t)
        p = eio(seg(t, T_NDON0, T_NDON1))
        q = seg(t, T_GRAB, T_GRAB + 0.1)
        return lerp(lerp(556, n["x"] - 120, q), n["x"], p), lerp(lerp(1420, n["y"] + 30, q), n["y"] - 100, p), 0, lerp(1, 1.25, p), True
    if T_SNAP <= t < T_HONK:
        p = eio(seg(t, T_SNAP, T_HONK - 0.05))
        return lerp(800, 548, p), lerp(1240, 1096, p) - 50 * math.sin(math.pi * p), -360 * p, lerp(1.3, 0.9, p), False
    return None


def goose_state(t):
    """dict for goose() + canopy or None"""
    if T_SNAP + 0.1 <= t < T_CHUTE:
        p = seg(t, T_SNAP + 0.1, T_HONK)
        x = lerp(-60, 540, p) if t < T_HONK else 540
        y = 1190 + 16 * math.sin(t * 8)
        hk = math.sin(math.pi * seg(t, T_HONK + 0.03, T_HONK + 0.3))
        return dict(x=x, y=y, rot=-6, s=1.05, mode="fly", eye="calm" if t < T_HONK else "wide", beak=max(hk, 0), pack=t >= T_HONK, can=None)
    if T_CHUTE <= t < T_GONE + 0.1:
        k = eback(seg(t, T_CHUTE, T_CHUTE + 0.18))
        up = seg(t, T_CHUTE + 0.1, T_GONE)
        y = 1200 + 26 * math.sin(math.pi * seg(t, T_CHUTE, T_CHUTE + 0.15)) - 1150 * ein(up) - 60 * up
        return dict(x=540, y=y, rot=-4, s=1.05, mode="hang", eye="wide" if t < T_CHUTE + 0.28 else "calm", beak=0, pack=True, look=1.0,
                    can=(540, y - 185 - 60 * cl(k), 235 * k, 175 * k))
    if T_PASS0 <= t < T_PASS1:
        p = seg(t, T_PASS0, T_PASS1)
        y = lerp(560, 2120, p)
        return dict(x=540, y=y, rot=3 * math.sin(t * 4), s=0.86, mode="hang", eye="calm", beak=0, pack=True, look=lerp(1, -1, p),
                    can=(540, y - 235, 200, 160))
    if t >= T_CUT3:
        sag, _ = sag_at(t)
        if t < T_GLAND:
            q = seg(t, T_CUT3 - 0.25, T_GLAND)
            y = lerp(880, MAT - 70, q)
            return dict(x=540, y=y, rot=3 * math.sin(t * 4), s=1.0, mode="hang", eye="calm", beak=0, pack=True, look=1.0, can=(540, y - 235, 225, 170))
        q = eio(seg(t, T_GLAND, T_GLAND + 0.6))
        can = (lerp(540, 800, q), lerp(MAT - 305, MAT - 62, q), lerp(225, 170, q), lerp(170, 64, q), q < 0.5)
        st = eio(seg(t, T_STEP0, T_STEP1))
        x = lerp(540, 296, st)
        hop = -40 * math.sin(math.pi * seg(t, T_STEP0, T_STEP1))
        y = MAT - 46 + (sag * 0.8 if t < T_HIT2 else sag * 0.35) + hop
        lie = t >= T_LIE and not (T_STEP0 <= t < T_STEP1)
        d = dict(x=x, y=y - (20 if not lie else 0), rot=0, s=1.0, mode="lie" if lie else "hang", eye="closed", beak=0, pack=False, look=0, can=can)
        if t < T_LIE:
            d["eye"] = "calm"
        if T_LAUNCH2 + 0.12 <= t < T_LAUNCH2 + 0.72:
            d["wave"] = 1.0
        d["sy"] = 1 - 0.12 * math.sin(math.pi * seg(t, T_LIE, T_LIE + 0.2))
        return d
    return None


def draw_goose(d, t):
    kw = {k: v for k, v in d.items() if k != "can"}
    x, y = kw.pop("x"), kw.pop("y")
    return goose(x, y, t, **kw)


def draw_char(ctx, s, t, who):
    if not s["vis"]:
        return "", ""
    x, y, rot = s["x"], s["y"], s["rot"]
    r = GR if who == "g" else NR
    b = []
    if s["pack"]:
        b.append(worn_back(x, y, rot, s["sx"], s["sy"]))
    ex = s["ex"] if s["face"] is None else "none"
    if who == "g":
        b.append(grumpo(ctx, x, y, GS, ex, s["red"], "none", s["look"], rot, s["sx"], s["sy"], False, 0, None, s["steam"], t))
        if s["face"]:
            b.append(g_face2(x, y, GS, rot, s["sx"], s["sy"], s["face"], t, s["look"], s["red"]))
        arms = arms_only(x, y, GR, s["hands"], INK, 12) + hands_only(s["hands"], GFILL, 17)
    else:
        b.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=s["sx"], sy=s["sy"]))
        if s["face"]:
            b.append(n_face3(x, y, NR, rot, s["sx"], s["sy"], s["face"], t, s["look"]))
        arms = arms_only(x, y, NR, s["hands"], NS, 10) + hands_only(s["hands"], NB, 15)
    b.append(goggles(x, y, rot, s["sx"], s["sy"], r, "#ff9a5a" if who == "g" else "#7fd6f5"))
    if s["pack"]:
        b.append(worn_front(x, y, rot, s["sx"], s["sy"], r, not (T_REACH <= t)))
    if s["stars"]:
        b.append(stars_ring(x, y - 140, t, 84))
    return "".join(b), arms


# ================================================================ camera
SHAKES = [(T_HIP, 12, 0.25), (T_BONK, 18, 0.35), (T_GRAB, 6, 0.15), (T_SNAP, 14, 0.3), (T_CHUTE, 14, 0.3), (T_PANIC, 10, 0.3),
          (T_HIT, 24, 0.35), (T_LAUNCH, 16, 0.3), (T_HIT2, 16, 0.3), (T_LAUNCH2, 12, 0.3)]
CAM = [(0.0, (540, 1240, 1.34)), (1.3, (540, 1245, 1.36)), (1.62, (560, 1230, 1.36)), (2.3, (560, 1200, 1.28)), (T_DIVE0, (560, 1200, 1.28)),
       (T_BONK, (500, 1240, 1.42)), (3.95, (540, 1290, 1.28)), (5.0, (550, 1320, 1.34)), (5.6, (560, 1300, 1.32)), (6.2, (540, 1300, 1.32)), (7.2, (545, 1300, 1.42)),
       (7.6, (540, 1330, 1.26)), (8.6, (540, 1310, 1.26)), (9.2, (540, 1320, 1.27)), (9.5, (540, 1400, 1.42)), (T_PANIC, (540, 1410, 1.46)), (10.5, (540, 1350, 1.42)),
       (11.2, (540, 1340, 1.28)), (T_CUT1, (540, 1340, 1.3))]
CAM_C = [(T_CUT1, (540, 1262, 1.24)), (T_HIT, (540, 1270, 1.26)), (T_LAUNCH, (540, 1350, 1.40)), (T_CUT2, (540, 1250, 1.22))]
CAM_U = [(T_CUT2, (540, 1300, 1.28)), (T_APEX, (540, 1310, 1.28)), (T_GULP, (540, 1330, 1.38)), (T_CUT3, (540, 1320, 1.3))]
CAM_E = [(T_CUT3, (540, 1240, 1.22)), (17.3, (540, 1275, 1.27)), (18.0, (530, 1290, 1.32)), (T_HIT2, (540, 1285, 1.28)), (T_LAUNCH2, (540, 1300, 1.32)), (19.2, (520, 1300, 1.30)), (DUR, (490, 1330, 1.42))]


def camera(t):
    keys = CAM if t < T_CUT1 else CAM_C if t < T_CUT2 else CAM_U if t < T_CUT3 else CAM_E
    cx, cy, z = kf(t, keys)
    amp = 0
    for t0, a, d in SHAKES:
        if t0 <= t < t0 + d:
            amp = max(amp, a * (1 - (t - t0) / d))
    if T_PANIC + .3 <= t < T_CUT1:
        amp = max(amp, 4)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


EXTRA_DEFS = (
    '<linearGradient id="skyhi" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f6fd6"/><stop offset="0.45" stop-color="#4fa6f0"/><stop offset="0.8" stop-color="#a6dcfa"/><stop offset="1" stop-color="#d6f1ff"/></linearGradient>'
    '<linearGradient id="skylo" x1="0" y1="0" x2="0" y2="1"><stop offset="0.3" stop-color="#3f93ea"/><stop offset="0.6" stop-color="#78bdf5"/><stop offset="0.78" stop-color="#cdeeff"/></linearGradient>'
    '<linearGradient id="hz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2f5ff" stop-opacity="0"/><stop offset="0.55" stop-color="#e2f5ff" stop-opacity="0.75"/><stop offset="1" stop-color="#e2f5ff" stop-opacity="0"/></linearGradient>')


def cord_svg(x0, y0, x1, y1, sag=0, wave=0.0, t=0.0):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + sag + wave * math.sin(t * 30)
    d = f"M{x0:.1f} {y0:.1f} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}"
    return f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#ffe08a" stroke-width="6" stroke-linecap="round"/>'


def swim_ripple(x, y, p, col="#ffffff"):
    if p <= 0 or p >= 1:
        return ""
    return "".join(f'<path d="M{x-40-k*26-60*p:.1f} {y-30+k*30:.1f} q -18 16 0 32" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round" opacity="{(1-p)*0.9:.2f}"/>' for k in range(3))


# ================================================================ frame
def frame(t):
    ctx = Ctx()
    sc = scene(t)
    g, n = g_state(t), n_state(t)
    gb, gh = draw_char(ctx, g, t, "g")
    nb, nh = draw_char(ctx, n, t, "n")
    gs = goose_state(t)
    L = []
    FX = []
    if sc == "sky":
        if t < 1.6:
            q = seg(t, 0, 1.6)
            L.append(plane(330 + 420 * q, 960 - 190 * eout(q), 0.95 - 0.5 * q, t))
        if t >= T_APEX - 0.25:
            q = seg(t, T_APEX - 0.25, T_CUT3)
            L.append(plane(60 + 1000 * q, 1130 - 60 * q, 0.75, t))
        if gs:
            if gs["can"]:
                c = gs["can"]
                L.append(canopy(c[0], c[1], c[2], c[3], gs["x"] - 22, gs["y"] - 118))
            L.append(draw_goose(gs, t))
        ps = pack_state(t)
        pk = pack_loose(ps[0], ps[1], ps[2], t, ps[3], ps[4]) if ps else ""
        dive = T_DIVE0 <= t < T_BONK
        if T_SNAP <= t < T_HONK:
            L.append(pk); pk = ""
        if t < T_HIP:
            L += [gb, nb, pk, gh, nh]
        elif T_HIP <= t < T_DON1:
            L += [nb, nh, pk, gb, gh]
        elif T_BONK <= t < T_NDON0:
            L += [gb, nb, pk, gh, nh]
        elif T_NDON0 <= t < T_NDON1:
            L += [gb, gh, pk, nb, nh]
        elif T_PANIC <= t < T_FLAP:
            L += [gb, nb, gh, nh]
        elif T_REACH <= t < T_SNAP:
            hx, hy = cord_handle(t)
            a = math.radians(n["rot"])
            ax, ay = n["x"] - 88 * math.cos(a) - 41 * math.sin(a), n["y"] - 88 * math.sin(a) + 41 * math.cos(a)
            r = eio(seg(t, T_REACH, T_GCORD))
            L += [gb, nb]
            L.append(cord_svg(ax, ay, lerp(ax, hx, r) + 24, lerp(ay, hy, r), 0, 5, t))
            L.append(handle_art(lerp(ax, hx, r), lerp(ay, hy, r), 90))
            L += [gh, nh]
        elif T_SNAP <= t < T_PANIC + 0.6:
            hx, hy = trophy_xy(t)
            if t >= T_PANIC:
                q = seg(t, T_PANIC, T_PANIC + 0.6)
                hy -= 900 * q * q; hx += 40 * math.sin(q * 9)
            wv = 40 * math.sin(t * 17)
            L += [gb, nb]
            L.append(f'<path d="M{hx:.1f} {hy-20:.1f} q {30+wv*0.5:.1f} -50 {-wv*0.3:.1f} -100 q {-30-wv*0.4:.1f} -40 {wv*0.4:.1f} -80" fill="none" stroke="{OL}" stroke-width="13" stroke-linecap="round"/>'
                     f'<path d="M{hx:.1f} {hy-20:.1f} q {30+wv*0.5:.1f} -50 {-wv*0.3:.1f} -100 q {-30-wv*0.4:.1f} -40 {wv*0.4:.1f} -80" fill="none" stroke="#ffe08a" stroke-width="6" stroke-linecap="round"/>')
            L.append(handle_art(hx, hy, 0, 1.15))
            L += [gh, nh]
        else:
            L += [gb, gh, nb, nh]
        # fx
        FX.append(bolt(g["x"] + 90, g["y"] - 60, n["x"] - 90, n["y"] - 60, seg(t, T_GLARE0, T_GLARE1), t))
        FX.append(impact(640, 1240, seg(t, T_HIP, T_HIP + 0.28)))
        FX.append(glint(g["x"] + 70, g["y"] - 130, seg(t, T_DON1, T_DON1 + 0.45), 1.3))
        FX.append(symbol(800, 760, "!", seg(t, T_NSEE + 0.12, T_NSEE + 0.62), "#ffb020"))
        if dive:
            FX.append(speed_lines(n["x"] + 90, n["y"] - 100, 137, 0.95))
        FX.append(impact(455, 1240, seg(t, T_BONK, T_BONK + 0.32)))
        for k in range(4):
            a = T_SWIM0 + 0.12 + k * 0.24
            FX.append(swim_ripple(n["x"] + 210, n["y"], seg(t, a, a + 0.24)))
            FX.append(swim_ripple(g["x"] - 90, g["y"], seg(t, a + 0.1, a + 0.34)))
        FX.append(impact(570, 1400, seg(t, T_GRAB, T_GRAB + 0.22)))
        FX.append(symbol(g["x"] + 20, g["y"] - 190, "?", seg(t, T_GRAB + 0.12, T_GRAB + 0.6), "#ffb020"))
        FX.append(glint(n["x"] - 90, n["y"] + 40, seg(t, 5.62, 6.0), 1.2))
        if T_GCORD <= t < T_SNAP:
            for k in range(2):
                FX.append(sweat(g["x"] - 80, g["y"] - 110, seg(t, 6.35 + k * .4, 6.75 + k * .4), 1.0))
                FX.append(sweat(n["x"] + 90, n["y"] - 90, seg(t, 6.5 + k * .35, 6.9 + k * .35), 0.9))
        FX.append(impact(600, 1300, seg(t, T_SNAP, T_SNAP + 0.28)))
        FX.append(sparkle_burst(540, 1390, seg(t, T_TROPHY, T_TROPHY + 0.6), 7, 150))
        FX.append(impact(540, 1010, seg(t, T_CHUTE, T_CHUTE + 0.25), "#ffffff"))
        FX.append(symbol(g["x"], g["y"] - 180, "!", seg(t, T_PANIC, T_PANIC + 0.45)))
        FX.append(symbol(n["x"], n["y"] - 180, "!", seg(t, T_PANIC + 0.06, T_PANIC + 0.5)))
        if T_FLAP <= t < T_CUT1:
            for s, k in ((g, 0), (n, 1)):
                FX.append(sweat(s["x"] + 90, s["y"] - 100, (t * 3 + k * 0.4) % 1, 0.9))
        if T_CUT2 <= t < T_APEX - 0.6:
            FX.append(up_lines(g["x"], g["y"] + 130, 0.9)); FX.append(up_lines(n["x"], n["y"] + 130, 0.9))
        FX.append(sweat(g["x"] - 90, g["y"] - 100, seg(t, T_GULP, T_DROP), 1.1))
        FX.append(symbol(g["x"] + 10, g["y"] - 180, "!", seg(t, T_DROP, T_DROP + 0.3)))
    else:
        sag, wob = sag_at(t)
        L.append(meadow(t))
        L.append(shadow(540, GND + 2, 420))
        L.append(castle_back(sag, wob))
        c = gs["can"] if gs else None
        if c:
            ln = c[4] if len(c) > 4 else True
            L.append(canopy(c[0], c[1] + (sag * 0.4 if t > T_GLAND else 0), c[2], c[3], gs["x"] - 22, gs["y"] - 118, 1, ln))
        # growing shadows on the mat
        if T_LIE + 0.1 <= t < T_HIT2:
            q = seg(t, T_LIE + 0.1, T_HIT2)
            for xx in (556, 744):
                L.append(f'<ellipse cx="{xx}" cy="{MAT+2+sag:.1f}" rx="{30+86*q:.1f}" ry="{8+14*q:.1f}" fill="#7a1a12" opacity="{0.15+0.4*q:.2f}"/>')
        if gs:
            L.append(draw_goose(gs, t))
        L += [gb, gh, nb, nh]
        L.append(castle_front(sag, wob))
        L.append(tufts([150, 930, 1000, 60], GND))
        for h in (T_HIT, T_HIT2):
            for xx in (190, 890):
                FX.append(dust(xx, GND - 6, seg(t, h, h + 0.4), 0.8, "#ffffff", "#b9cfe4"))
        for l, xx in ((T_LAUNCH, (424, 656)), (T_LAUNCH2, (556, 744))):
            if l <= t < l + 0.4:
                for x in xx:
                    FX.append(up_lines(x, MAT - 330 * seg(t, l, l + 0.4) - 60, 1 - seg(t, l, l + 0.4)))
                    FX.append(impact(x, MAT, seg(t, l, l + 0.3), "#ffffff"))
        for h, xx in ((T_HIT, (424, 656)), (T_HIT2, (556, 744))):
            if h - 0.42 <= t < h:
                for s in (g, n):
                    if s["vis"]:
                        FX.append(f'<g opacity="0.8">{up_lines(s["x"], s["y"] - 330, 0.9)}</g>')
        if gs and gs["mode"] == "lie" and (T_LIE + .2 < t < T_STEP0 or t > T_LAUNCH2 + 0.75):
            for k in range(2):
                p = (t * 1.1 + k * 0.5) % 1
                FX.append(f'<text x="{gs["x"]-10+50*p:.1f}" y="{gs["y"]-150-90*p:.1f}" font-family="Fredoka" font-weight="700" font-size="{34+24*p:.0f}" fill="#ffffff" stroke="{OL}" stroke-width="9" paint-order="stroke" opacity="{math.sin(math.pi*p):.2f}">z</text>')
    L += FX
    cx, cy, z = camera(t)
    tr = f"translate(540 1230) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    bg = sky_bg(t) if sc == "sky" else ""
    fg = sky_fg(t) if sc == "sky" else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>{bg}<g transform="{tr}">{"".join(L)}</g>{fg}</svg>')
    a = alt(t)
    a = int(round(a / 10) * 10) if a < 10000 else 10000
    bump = T_HIT if t < T_LAUNCH else (T_APEX if t < T_CUT3 else T_HIT2)
    return overlay(svg, hook_title(t + 0.12, "2 skydivers,", "1 PARACHUTE!"), counter(t, f"{a:,} FT", "", bump_t=bump if t >= bump else None))


# ================================================================ sound
def build_sfx():
    k = 0.0
    while k < T_CUT1 - 0.2:
        sfx(k, "freefall", 0.30 + 0.2 * seg(k, 9.5, 11), 1.0 + 0.12 * seg(k, 9.5, 11)); k += 1.5
    sfx(0.0, "jet", 0.35, 1.3); sfx(0.0, "whoosh", 0.7, 0.9)
    for i in range(4):
        sfx(0.05 + i * 0.36, "strain", 0.6, 1.0 + 0.25 * (i % 2)); sfx(0.15 + i * 0.36, "stretch", 0.35, 1.2)
    sfx(T_GLARE0, "zap", 0.8)
    sfx(T_HIP - 0.12, "whoosh", 0.6, 0.9); sfx(T_HIP, "bonk", 1.0, 0.85); sfx(T_HIP + 0.05, "yelp", 0.6, 1.5); sfx(T_HIP + 0.1, "slide_up", 0.6, 1.1)
    sfx(T_DON0, "zip", 0.7, 1.0); sfx(T_DON1, "buckle", 0.9, 1.0); sfx(T_DON1 + 0.05, "shine", 0.6, 1.3)
    sfx(2.3, "tap", 0.5, 0.9); sfx(2.42, "tap", 0.5, 1.0)
    sfx(T_NSEE + 0.12, "gasp", 0.6, 1.5); sfx(2.6, "laugh", 0.9, 0.85); sfx(3.0, "laugh", 0.7, 0.8)
    sfx(2.72, "ding", 0.5, 1.4)
    sfx(T_DIVE0, "zoom", 1.0, 1.2); sfx(T_DIVE0, "fall_whistle", 0.5, 3.4)
    sfx(T_BONK, "bonk", 1.2, 0.75); sfx(T_BONK + 0.01, "thud", 1.0, 1.0); sfx(T_BONK + 0.04, "cork_pop", 0.8, 1.0); sfx(T_BONK + 0.3, "tweet", 0.5, 1.2)
    for i in range(8):
        sfx(T_SWIM0 + i * 0.13, "splash_small", 0.55, 1.3 + 0.15 * (i % 2))
    for i in range(3):
        sfx(T_SWIM0 + 0.1 + i * 0.36, "whoosh", 0.45, 0.8)
    sfx(T_GRAB, "slap", 1.0, 1.1); sfx(T_GRAB + 0.05, "clap", 0.7, 0.9); sfx(T_GRAB + 0.14, "blip_down", 0.6)
    sfx(T_NDON0, "cheer", 0.5, 1.8); sfx(T_NDON1, "buckle", 0.9, 1.15); sfx(5.62, "ding", 0.7, 1.3)
    sfx(T_REACH, "gasp", 0.7, 0.85); sfx(T_GCORD, "slap", 0.9, 1.0)
    for i in range(4):
        sfx(T_GCORD + 0.05 + i * 0.23, "stretch", 0.6 + 0.08 * i, 1.0 + 0.16 * i); sfx(T_GCORD + 0.1 + i * 0.23, "strain", 0.5, 1.0 + 0.3 * (i % 2))
    sfx(T_SNAP, "snap", 1.1, 1.0); sfx(T_SNAP + 0.01, "twang", 0.9, 1.2); sfx(T_SNAP + 0.1, "whoosh", 0.6, 1.2)
    sfx(T_TROPHY, "shine", 0.8, 1.2); sfx(T_TROPHY, "cheer", 0.7, 1.4); sfx(T_TROPHY + 0.05, "laugh", 0.7, 0.9)
    for i in range(4):
        sfx(7.45 + i * 0.22, "wingflap", 0.55, 1.0)
    sfx(T_HONK + 0.02, "goose_honk", 1.1, 1.0)
    sfx(T_CHUTE - 0.06, "zip", 0.7, 1.2); sfx(T_CHUTE, "chute_open", 1.2, 1.0); sfx(T_CHUTE + 0.2, "slide_up", 0.6, 0.9); sfx(T_CHUTE + 0.45, "goose_honk", 0.4, 1.15)
    sfx(T_LOOKH + 0.05, "tink", 0.6, 0.9); sfx(T_LOOK2, "tick", 0.7, 0.8); sfx(T_LOOK2 + 0.2, "tick", 0.7, 0.8)
    sfx(T_PANIC, "alert", 0.8); sfx(T_PANIC + 0.1, "yelp", 1.0, 0.9); sfx(T_PANIC + 0.18, "yelp", 0.9, 1.4); sfx(T_PANIC + 0.5, "chatter", 0.6, 1.2)
    sfx(T_PANIC + 0.2, "fall_whistle", 0.8, 0.85)
    k = T_FLAP + 0.05
    while k < T_CUT1 - 0.1:
        sfx(k, "wingflap", 0.8, 1.3); k += 0.19
    sfx(T_CUT1 - 0.25, "yelp", 0.9, 1.1)
    sfx(T_CUT1, "tweet", 0.4, 1.2)
    sfx(T_HIT, "castle_squash", 1.2, 1.0); sfx(T_HIT, "thud", 0.9, 0.7); sfx(T_HIT + 0.12, "stretch", 0.8, 0.7)
    sfx(T_LAUNCH, "sproing", 1.0, 0.8); sfx(T_LAUNCH, "boing", 1.2, 0.7); sfx(T_LAUNCH + 0.02, "launch", 0.9, 1.0); sfx(T_LAUNCH + 0.1, "yelp", 0.7, 1.3)
    sfx(T_CUT2, "whoosh", 0.9, 0.7); sfx(T_CUT2 + 0.05, "slide_up", 0.6, 0.6); sfx(T_CUT2, "freefall", 0.5, 1.3); sfx(T_CUT2 + 1.0, "freefall", 0.22, 0.8)
    sfx(T_PASS0 + 0.4, "goose_honk", 0.7, 1.1); sfx(T_PASS0 + 0.35, "whoosh", 0.6, 1.2)
    sfx(T_APEX, "ding", 0.5, 0.9); sfx(T_APEX + 0.1, "jet", 0.3, 1.4)
    sfx(T_APEX + 0.35, "tick", 0.7, 0.8)
    sfx(T_GULP + 0.05, "gulp", 1.0); sfx(T_DROP, "yelp", 1.0, 1.0); sfx(T_DROP + 0.06, "yelp", 0.8, 1.5); sfx(T_DROP + 0.05, "slide_down", 0.7, 0.9)
    sfx(T_CUT3 + 0.05, "tweet", 0.4, 1.2); sfx(T_GLAND, "squish", 0.6, 1.0); sfx(T_GLAND + 0.03, "boing", 0.35, 1.3); sfx(T_GLAND + 0.25, "flutter", 0.4, 0.8)
    sfx(T_LIE, "plop", 0.5, 1.1); sfx(T_LIE + 0.1, "snore", 0.45, 1.4)
    sfx(T_HIT2 - 1.05, "fall_whistle", 0.85, 1.5)
    sfx(T_STEP0, "tiptoe", 0.8, 1.0); sfx(T_STEP0 + 0.12, "tiptoe", 0.8, 1.2); sfx(T_STEP1, "plop", 0.6, 1.3)
    sfx(T_HIT2, "castle_squash", 1.1, 1.1); sfx(T_HIT2, "thud", 0.8, 0.8)
    sfx(T_LAUNCH2, "sproing", 0.9, 0.95); sfx(T_LAUNCH2, "boing", 1.1, 0.8); sfx(T_LAUNCH2 + 0.03, "launch", 0.8, 1.1); sfx(T_LAUNCH2 + 0.08, "yelp", 0.6, 1.5)
    sfx(T_LAUNCH2 + 0.3, "goose_honk", 0.6, 1.2)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
