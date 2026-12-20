"""Grumpo & Nibbo — Episode 62: Star on Top (town-square Christmas tree at night, 60 fps).

Snowy town square at night: a giant 4-tier Christmas tree (dark bulbs, baubles, gold tinsel swags), a tall
aluminium ladder leaning on its left side, a snowbank on the right, ONE golden tree-topper star on a crate.
'1 thing, 2 people': ONE star, TWO people who want to put it on top. Structure G (race, two lanes: Grumpo on the
ladder, Nibbo hopping up the branch tiers). Ending: Grumpo wins.
  0. Both slap their hands on the star at once -> tug + glare. Grumpo hip-checks Nibbo into the snowbank,
     raises the star (glint) and starts climbing the ladder, star in one hand.
  1. Nibbo pops out and boing-hops tier to tier, overtaking slow Grumpo -> reaches the top first ... but has
     no star ('?'). Grumpo waves the star and laughs.
  2. Nibbo grabs the tinsel garland and zip-lines down across the tree, snatching the star from Grumpo's raised
     hand on the way (Grumpo spins), drops to the ground and waves it.
  3. Grumpo (red, steam) slides down the ladder rails firefighter-style while Nibbo hops back up the other
     side - they pass each other; Grumpo crashes at the bottom, then races up the ladder at full speed.
  4. FINAL: on the top tier Nibbo is too short - three jumps with the star, the tip is always just out of reach.
     At the top of the third jump Grumpo (now at the top of the ladder) plucks the star out of his hands and
     places it: CLICK - all the tree lights switch on. Grumpo blissful, laughs and points; wink. Nibbo huffs.
Hook: "Grumpo vs Nibbo:" / "STAR ON TOP!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 19.6
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
NB, NS = "#ffd23c", "#3d2a12"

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




# ================================================================ EPISODE 62 — scene
W, H, FPS, DUR = 1080, 1920, 60, 16.0
EV = []

G = 1560.0                      # snow surface (contact line)
GY = G - GR + 4
NY = G - NR + 4
TX = 600.0                      # tree axis
TIERS = [(1490.0, 330.0, 1170.0), (1320.0, 270.0, 1010.0), (1160.0, 210.0, 860.0), (1000.0, 150.0, 640.0)]  # bottom, half-width, apex
TIP = (600.0, 640.0)
STAR_ON = (600.0, 614.0)
CRATE = (600.0, G)              # star crate (center bottom)
STAR0 = (600.0, G - 104)        # star resting on crate
BANK_X = 1010.0                 # snowbank

# ladder (leans on the left side of the tree)
LB = (262.0, G + 4)
LT = (482.0, 800.0)
_LD = math.hypot(LT[0] - LB[0], LT[1] - LB[1])
LDIR = ((LT[0] - LB[0]) / _LD, (LT[1] - LB[1]) / _LD)
LPERP = (-LDIR[1], LDIR[0])     # points right/down
RAIL = 96.0
G_LAD0 = (258.0, GY)
G_LAD1 = (432.0, 792.0)

# ---------------------------------------------------------------- timeline
T_SLAP = 0.30
T_GLARE0, T_GLARE1 = 0.55, 0.98
T_HIP = 1.08
T_NFLY1 = 1.48                  # Nibbo lands in the snowbank
T_RAISE = 1.55
T_WALK0, T_WALK1 = 1.75, 2.15
T_CLIMB0 = 2.20
T_NPOP = 2.35
T_HOPS1 = [(2.70, 3.00), (3.15, 3.45), (3.60, 3.90), (4.05, 4.38)]
T_GSEE = 3.55
T_NTOP = 4.38
T_NFORGOT = 4.75
T_NLOOKD = 5.05
T_GLAUGH0, T_GLAUGH1 = 5.10, 5.80
T_IDEA = 5.62
T_GRABG = 5.85
T_ZIP0, T_ZIPB, T_ZIPC = 6.02, 6.50, 6.98
T_NLAND = 7.28
T_GEMPTY = 7.05
T_GQ = 7.25
T_NWAVE = 7.55
T_GRED = 7.75
T_SLIDE0, T_SLIDE1 = 8.35, 8.95
T_HOPS2 = [(8.45, 8.75), (8.90, 9.20), (9.35, 9.65), (9.80, 10.10)]
T_GUP = 9.18
T_FAST0, T_FAST1 = 9.45, 11.10
T_JUMPS = [(10.30, 10.60, 20.0), (10.75, 11.05, 34.0), (11.22, 11.66, 52.0)]
T_PLUCK = 11.44
T_NQ = 11.75
T_PLACE0, T_PLACE1 = 12.02, 12.72
T_LIGHTS = 12.88
T_GLAUGH2 = 13.65
T_WINK = 14.85
T_HUFF = 14.95

GLOW_AMB = "#fff2b0"


def tier_surface(i, d):
    b, hw, a = TIERS[i]
    return b - (b - a) * (1 - d / hw)


def nspot(i, side=1):
    b, hw, a = TIERS[i]
    d = hw - (55 if i < 3 else 30)
    return (TX + side * d, tier_surface(i, d) - NR + 18)


SPOTS_R = [nspot(i, 1) for i in range(4)]
BANK_POS = (BANK_X, G - 82)     # buried Nibbo


def ladder_x_at(y):
    u = (LB[1] - y) / (LB[1] - LT[1])
    return LB[0] + (LT[0] - LB[0]) * u


def g_lad(u):
    return (lerp(G_LAD0[0], G_LAD1[0], u), lerp(G_LAD0[1], G_LAD1[1], u))


def rail_pt(y, side):
    x = ladder_x_at(y)
    return (x + side * RAIL * LPERP[0] / abs(LPERP[0]) * 0 + side * RAIL, y)


# ---------------------------------------------------------------- garland (gold tinsel swags)
GAR = [(692.0, 742.0), (522.0, 872.0), (852.0, 1146.0), (352.0, 1318.0), (884.0, 1470.0)]
SAG = [46.0, 58.0, 62.0, 60.0]


def gar_pt(k, s):
    (x0, y0), (x1, y1) = GAR[k], GAR[k + 1]
    return (lerp(x0, x1, s), lerp(y0, y1, s) + SAG[k] * 4 * s * (1 - s))


# ---------------------------------------------------------------- climbing helpers
def climb_u(t):
    """Grumpo's position on the ladder (0 bottom .. 1 top)."""
    if t < T_CLIMB0:
        return 0.0
    if t < T_GLAUGH0:
        return 0.52 * seg(t, T_CLIMB0, T_GLAUGH0) ** 0.9
    if t < T_GLAUGH1:
        return 0.52
    if t < T_ZIPB:
        return lerp(0.52, 0.60, seg(t, T_GLAUGH1, T_ZIPB))
    if t < T_SLIDE0:
        return 0.60
    if t < T_SLIDE1:
        return 0.60 * (1 - ein(seg(t, T_SLIDE0, T_SLIDE1)))
    if t < T_FAST0:
        return 0.0
    if t < T_FAST1:
        p = seg(t, T_FAST0, T_FAST1)
        return eio(p) * 0.35 + p * 0.65
    return 1.0


def rung_phase(t):
    """phase used for the step bob + alternating hands."""
    if T_CLIMB0 <= t < T_GLAUGH0:
        return (t - T_CLIMB0) * 2.6
    if T_GLAUGH1 <= t < T_ZIPB:
        return (t - T_GLAUGH1) * 2.0
    if T_FAST0 <= t < T_FAST1:
        return (t - T_FAST0) * 7.0
    return 0.0


def climbing(t):
    return (T_CLIMB0 <= t < T_GLAUGH0) or (T_GLAUGH1 <= t < T_ZIPB) or (T_FAST0 <= t < T_FAST1)


def ladder_hands(x, y, t, phase, one=False):
    s = math.sin(phase * math.pi * 2)
    yl = y - 70 + 34 * s
    yr = y - 70 - 34 * s
    L = (ladder_x_at(yl) - RAIL, yl)
    R = (ladder_x_at(yr) + RAIL, yr)
    if one:
        return [L, None]
    return [L, R]


def hop_pos(t, hops, start, spots):
    """Nibbo hopping up branch tiers. returns (x, y, sx, sy, airborne, idx)"""
    pos = start
    for i, (a, b) in enumerate(hops):
        if t < a:
            sx, sy = squash(t, hops[i - 1][1], 0.22, 0.28) if i > 0 else (1.0, 1.0)
            return pos[0], pos[1], sx, sy, False, i - 1
        if t < b:
            p = seg(t, a, b)
            x, y = arcp(eio(p) * 0.3 + 0.7 * p, pos, spots[i], 120)
            st = 0.88 if p < 0.5 else 1.0
            return x, y, st, 2 - st, True, i
        pos = spots[i]
    sx, sy = squash(t, hops[-1][1], 0.24, 0.28)
    return pos[0], pos[1], sx, sy, False, len(hops) - 1


# ---------------------------------------------------------------- character states
def base_g():
    return dict(x=0.0, y=0.0, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), red=0.0, steam=0.0,
                stars=False, hands=None)


def base_n():
    return dict(x=0.0, y=0.0, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0), stars=False, hands=None,
                buried=False, cap=0.0)


def rest_hands(x, y, k=1.0, r=GR):
    return [(x - r * 0.98 * k, y + r * 0.45), (x + r * 0.98 * k, y + r * 0.45)]


def flail(x, y, t, r=GR):
    return [(x - r * 1.1 + 14 * math.sin(t * 31), y - r * 0.5 + 18 * math.cos(t * 27)),
            (x + r * 1.1 + 14 * math.cos(t * 29), y - r * 0.6 + 18 * math.sin(t * 33))]


def n_zip(t):
    """Nibbo's grip point on the garland during the zip ride."""
    if t < T_ZIPB:
        return gar_pt(0, eio(seg(t, T_ZIP0, T_ZIPB)) * 0.4 + 0.6 * seg(t, T_ZIP0, T_ZIPB))
    return gar_pt(1, ein(seg(t, T_ZIPB, T_ZIPC)) * 0.4 + 0.6 * seg(t, T_ZIPB, T_ZIPC))


def g_state(t):
    s = base_g()
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        x = lerp(380, 455, p)
        y = GY - 30 * math.sin(math.pi * p)
        s.update(x=x, y=y, ex="angry", look=(1, 0), rot=8 * p,
                 hands=[(x - 100, y + 30), (lerp(x + 120, 575, p), lerp(y + 20, STAR0[1], p))])
        return s
    if t < T_HIP:
        k = t - T_SLAP
        tug = 18 * math.sin(k * 15)
        x, y = 455 - tug, GY
        sx_, sy_ = squash(t, T_SLAP, 0.25, 0.18)
        s.update(x=x, y=y, sx=sx_, sy=sy_, ex="angry", look=(1, 0), rot=-6 - 4 * math.sin(k * 15), red=0.25 * seg(t, 0.5, 0.9))
        sxs = star_xy(t)
        s["hands"] = [(sxs[0] - 30, sxs[1] + 16), (sxs[0] - 22, sxs[1] - 18)]
        if T_GLARE0 <= t < T_GLARE1:
            s["face"] = None
            s["ex"] = "angry"
        return s
    if t < T_RAISE:
        p = seg(t, T_HIP, T_HIP + 0.16)
        q = seg(t, T_HIP + 0.16, T_HIP + 0.42)
        x = 455 + 70 * eout(p) - 70 * eio(q)
        rot = 26 * eout(p) * (1 - eio(q))
        s.update(x=x, y=GY, rot=rot, ex="smug" if t > T_HIP + 0.2 else "angry", look=(1, 0))
        sxs = star_xy(t)
        s["hands"] = [(x - 110, GY + 50), (sxs[0] - 6, sxs[1] + 22)]
        return s
    if t < T_WALK0:
        x, y = 455, GY
        p = eback(seg(t, T_RAISE, T_RAISE + 0.25))
        s.update(x=x, y=y, face="content", look=(0, -1))
        sxs = star_xy(t)
        s["hands"] = [(x - 110, y + 50), (sxs[0], sxs[1] + 28)]
        return s
    if t < T_CLIMB0:
        p = seg(t, T_WALK0, T_WALK1)
        x = lerp(455, G_LAD0[0], eio(p))
        y = GY - 14 * abs(math.sin(math.pi * 3 * p))
        s.update(x=x, y=y, ex="smug", look=(-1, 0))
        sxs = star_xy(t)
        s["hands"] = [(x - 110, y + 40), (sxs[0], sxs[1] + 28)]
        return s
    u = climb_u(t)
    x, y = g_lad(u)
    if t < T_SLIDE0 or t >= T_FAST0:
        ph = rung_phase(t)
        if climbing(t):
            y -= 8 * abs(math.sin(ph * math.pi * 2))
    s["x"], s["y"] = x, y
    holding = star_owner(t) == "g"
    if t < T_GLAUGH0:
        s["ex"], s["look"] = "smug", (0, -0.4)
        if T_GSEE <= t < T_GSEE + 0.6:
            s["ex"], s["look"] = "shock", (1, -0.6)
        elif t >= T_GSEE + 0.6:
            s["ex"], s["look"] = "suspicious", (1, -0.8)
        s["hands"] = ladder_hands(x, y, t, rung_phase(t), one=True)
    elif t < T_GLAUGH1:
        s["face"] = "laugh"
        y += 4 * math.sin(t * 30)
        s["y"] = y
        s["hands"] = ladder_hands(x, y, t, 0.0, one=True)
    elif t < T_ZIPB:
        s["face"] = "content"
        s["look"] = (0, -1)
        s["hands"] = ladder_hands(x, y, t, rung_phase(t), one=True)
    elif t < T_SLIDE0:
        k = t - T_ZIPB
        s["rot"] = 30 * math.sin(2 * math.pi * 2.2 * k) * math.exp(-4 * k)
        if t < T_GEMPTY:
            s["ex"], s["look"] = "shock", (1, 0)
        elif t < T_NWAVE:
            s["face"] = "flat"
            s["look"] = (0.6, -0.6)
        elif t < T_GRED:
            s["ex"], s["look"] = "shock", (1, 1)
        else:
            s["ex"], s["look"] = "angry", (1, 1)
            s["red"] = 0.85 * seg(t, T_GRED, T_GRED + 0.3)
            s["steam"] = seg(t, T_GRED + 0.15, T_GRED + 0.35)
        hl = ladder_hands(x, y, t, 0.0, one=True)[0]
        if t < T_GEMPTY:
            hr = (x + 150, y - 110)
        elif t < T_NWAVE:
            hr = (x + 130, y - 60)            # stares at the empty hand
        else:
            hr = (x + 112, y + 40)
        s["hands"] = [hl, hr]
    elif t < T_SLIDE1:
        p = seg(t, T_SLIDE0, T_SLIDE1)
        s["ex"], s["look"] = "angry", (0.4, 1)
        s["red"] = 0.85
        s["steam"] = 1.0
        s["sx"], s["sy"] = 0.94, 1.08
        s["hands"] = [(ladder_x_at(y - 70) - RAIL, y - 70), (ladder_x_at(y - 70) + RAIL, y - 70)]
        if 8.55 <= t < 8.85:
            s["ex"], s["look"] = "shock", (1, -0.3)
    elif t < T_FAST0:
        sx_, sy_ = squash(t, T_SLIDE1, 0.3, 0.32)
        s["sx"], s["sy"] = sx_, sy_
        s["stars"] = t < T_SLIDE1 + 0.3
        if t < T_GUP:
            s["face"] = "ouch"
        else:
            s["ex"], s["look"] = "shock", (1, -1)
            s["red"] = 0.6 * seg(t, T_GUP + 0.1, T_FAST0)
        s["hands"] = rest_hands(x, y)
    elif t < T_FAST1:
        s["ex"], s["look"] = "angry", (0.6, -1)
        s["red"] = 0.6
        s["hands"] = ladder_hands(x, y, t, rung_phase(t))
    else:
        s["red"] = 0.6 * (1 - seg(t, T_FAST1, T_FAST1 + 0.6))
        hl = (ladder_x_at(y - 60) - RAIL, y - 60)
        if t < T_PLUCK - 0.22:
            s["ex"], s["look"] = "smug", (1, -0.4)
            hr = (ladder_x_at(y - 60) + RAIL, y - 60)
        elif t < T_PLUCK:
            p = eout(seg(t, T_PLUCK - 0.22, T_PLUCK))
            s["ex"], s["look"] = "smug", (1, -1)
            nx, ny = star_xy(T_PLUCK)
            hr = (lerp(x + 96, nx - 4, p), lerp(y - 60, ny + 22, p))
        elif t < T_PLACE0:
            s["face"] = "content" if t > T_PLUCK + 0.25 else None
            s["ex"], s["look"] = "smug", (0.5, -1)
            sxs = star_xy(t)
            hr = (sxs[0] - 4, sxs[1] + 24)
        elif t < T_LIGHTS:
            s["ex"], s["look"] = "smug", (0.6, -1)
            sxs = star_xy(t)
            hr = (sxs[0] - 8, sxs[1] + 26)
            if t > T_PLACE1:
                hr = (lerp(sxs[0] - 8, x + 110, seg(t, T_PLACE1 + 0.05, T_LIGHTS)), lerp(sxs[1] + 26, y + 10, seg(t, T_PLACE1 + 0.05, T_LIGHTS)))
        elif t < T_GLAUGH2:
            s["face"] = "bliss"
            hr = (x + 110, y + 20)
            s["sx"], s["sy"] = 1 + 0.03 * math.sin(t * 6), 1 - 0.03 * math.sin(t * 6)
        elif t < T_WINK:
            s["face"] = "laugh"
            y += 4 * math.sin(t * 30)
            s["y"] = y
            s["rot"] = 4 * math.sin(t * 14)
            hr = (x + 150, y - 10 + 6 * math.sin(t * 30))    # points at Nibbo
        else:
            s["face"] = "wink"
            hr = (x + 118, y - 20)
        s["hands"] = [hl, hr]
    if holding and t < T_ZIPB and t >= T_CLIMB0:
        sxs = star_xy(t)
        s["hands"][1] = (sxs[0] - 14, sxs[1] + 30)
    return s


def n_state(t):
    s = base_n()
    if t < T_SLAP:
        p = eout(seg(t, 0, T_SLAP))
        x = lerp(840, 748, p)
        y = NY - 40 * math.sin(math.pi * p)
        s.update(x=x, y=y, face="frown", look=(-1, 0), rot=-8 * p,
                 hands=[(lerp(x - 100, 625, p), lerp(y, STAR0[1], p)), (x + 96, y + 20)])
        return s
    if t < T_HIP + 0.06:
        k = t - T_SLAP
        tug = 18 * math.sin(k * 15)
        x, y = 748 - tug, NY
        s.update(x=x, y=y, face="strain", look=(-1, 0), rot=6 + 4 * math.sin(k * 15))
        sxs = star_xy(t)
        s["hands"] = [(sxs[0] + 30, sxs[1] + 16), (sxs[0] + 22, sxs[1] - 18)]
        if T_GLARE0 <= t < T_GLARE1:
            s["face"] = "frown"
        return s
    if t < T_NFLY1:
        p = seg(t, T_HIP + 0.06, T_NFLY1)
        x, y = arcp(p, (748, NY), BANK_POS, 300)
        s.update(x=x, y=y, rot=540 * p, ex="wow", hands=flail(x, y, t, NR))
        return s
    if t < T_NPOP:
        s.update(x=BANK_POS[0], y=BANK_POS[1], buried=True, face="eyes", look=(-1, -0.3))
        s["sx"], s["sy"] = squash(t, T_NFLY1, 0.25, 0.25)
        return s
    if t < T_HOPS1[0][0]:
        p = seg(t, T_NPOP, T_NPOP + 0.25)
        x, y = arcp(eout(p), BANK_POS, (BANK_X - 40, NY), 90)
        s.update(x=x, y=y, cap=1.0 - seg(t, 2.55, 2.68), ex="wow", look=(-1, -1))
        if t > T_NPOP + 0.25:
            s["sx"], s["sy"] = squash(t, T_NPOP + 0.25, 0.2, 0.25)
            s["face"] = "frown"
            s["ex"] = "happy"
        s["hands"] = [(x - 100, y + 30), (x + 100, y + 30)]
        return s
    if t < T_ZIP0:
        x, y, sx_, sy_, air, idx = hop_pos(t, T_HOPS1, (BANK_X - 40, NY), SPOTS_R)
        s.update(x=x, y=y, sx=sx_, sy=sy_)
        if air:
            s["face"] = "grin"
            s["look"] = (-0.6, -1)
            s["hands"] = [(x - 90, y - 70), (x + 90, y - 70)]
        elif t < T_NTOP:
            s["face"] = "grin"
        if t >= T_NTOP:
            if t < T_NFORGOT:
                s["face"] = "joy"
                s["hands"] = [(x - NR - 34, y - 86), (x + NR + 30, y - 70)]   # ta-da!
            elif t < T_NLOOKD:
                s["face"] = "oops"
                s["look"] = (0, 0.6)
                s["hands"] = [(x - 40, y + 70), (x + 40, y + 70)]           # empty hands
            elif t < T_IDEA:
                s["face"] = "frown"
                s["look"] = (-1, 1)
            elif t < T_GRABG:
                s["face"] = "sly"
                s["look"] = (-0.5, -0.6)
            else:
                p = eio(seg(t, T_GRABG, T_ZIP0))
                gx, gy = GAR[0]
                s["face"] = "grin"
                s["hands"] = [(lerp(x - 60, gx - 8, p), lerp(y - 60, gy, p)), (lerp(x + 60, gx + 8, p), lerp(y - 60, gy, p))]
        return s
    if t < T_ZIPC:
        gx, gy = n_zip(t)
        sw = 12 * math.sin((t - T_ZIP0) * 9)
        x, y = gx - sw * 0.6, gy + NR + 22
        s.update(x=x, y=y, rot=sw, face="joy" if t < T_ZIPB - 0.1 else "grin")
        if t < T_ZIPB - 0.06:
            s["hands"] = [(gx - 8, gy + 4), (gx + 8, gy + 4)]
        else:
            sxs = star_xy(t)
            s["hands"] = [(gx, gy + 4), (sxs[0] + 18, sxs[1] + 20)]
        return s
    if t < T_HOPS2[0][0]:
        if t < T_NLAND:
            p = seg(t, T_ZIPC, T_NLAND)
            gx, gy = gar_pt(1, 1.0)
            x, y = arcp(ein(p), (gx, gy + NR + 22), (900, NY), 30)
            s.update(x=x, y=y, face="wow", rot=10 * (1 - p))
            sxs = star_xy(t)
            s["hands"] = [(x - 90, y - 60), (sxs[0] + 14, sxs[1] + 22)]
        else:
            x, y = 900, NY
            s["sx"], s["sy"] = squash(t, T_NLAND, 0.25, 0.3)
            s.update(x=x, y=y, face="sly" if t < T_NWAVE else "wink", look=(-1, -1))
            sxs = star_xy(t)
            wv = 18 * math.sin((t - T_NWAVE) * 22) if t > T_NWAVE else 0
            s["hands"] = [(x - 100 + wv, y - 40 - abs(wv)), (sxs[0] + 14, sxs[1] + 22)]
        return s
    if t < T_PLUCK:
        x, y, sx_, sy_, air, idx = hop_pos(t, T_HOPS2, (900, NY), SPOTS_R)
        sxs = star_xy(t)
        s.update(x=x, y=y, sx=sx_, sy=sy_)
        if t < T_HOPS2[-1][1]:
            s["face"] = "grin"
            s["look"] = (-1, -0.3) if 8.55 < t < 8.95 else (0, -1)
            s["hands"] = [(x - 96, y - 30), (sxs[0] + 14, sxs[1] + 22)]
        else:
            for (a, b, h) in T_JUMPS:
                if a <= t < b:
                    p = seg(t, a, b)
                    y -= h * 4 * p * (1 - p)
                    x -= (h - 20) * 0.5 * math.sin(math.pi * p)
                    s["sx"], s["sy"] = (0.92, 1.1) if p < 0.6 else (1.0, 1.0)
                elif b <= t < b + 0.2:
                    s["sx"], s["sy"] = squash(t, b, 0.2, 0.22)
            s["x"], s["y"] = x, y
            s["face"] = "strain"
            s["look"] = (-1, -1)
            sxs = star_xy(t)
            s["hands"] = [(sxs[0] + 10, sxs[1] + 24), (x + NR + 6, y + 30)]
        return s
    # after the pluck: Nibbo falls back to the top branch
    x, y = SPOTS_R[3]
    a, b, h = T_JUMPS[2]
    if t < b:
        p = seg(t, a, b)
        y -= h * 4 * p * (1 - p)
        x -= (h - 20) * 0.5 * math.sin(math.pi * p)
    s["x"], s["y"] = x, y
    s["sx"], s["sy"] = squash(t, b, 0.24, 0.26)
    if t < T_NQ:
        s["face"] = "wow"
        s["look"] = (-1, -1)
        s["hands"] = [(x - NR - 30, y - 70), (x + NR + 24, y - 60)]
    elif t < 12.1:
        s["face"] = "oops"
        s["look"] = (0, 0.8)
        s["hands"] = [(x - 40, y + 66), (x + 40, y + 66)]
    elif t < T_LIGHTS:
        s["face"] = "frown"
        s["look"] = (-1, -1)
    elif t < 13.45:
        s["face"] = "gape"
        s["look"] = (-1, -1)
    elif t < T_HUFF:
        s["face"] = "frown"
        s["look"] = (-1, -0.4)
    else:
        s["face"] = "blow"
        s["sx"], s["sy"] = 1.06, 0.95
    return s


def star_owner(t):
    if t < T_RAISE - 0.05 and t < T_SLAP:
        return "box"
    if t < T_ZIPB:
        return "g" if t >= T_HIP else "tug"
    if t < T_PLUCK:
        return "n"
    if t < T_PLACE1:
        return "g"
    return "tree"


def star_xy(t):
    if t < T_SLAP:
        return STAR0
    if t < T_HIP:
        k = t - T_SLAP
        return (STAR0[0] - 18 * math.sin(k * 15), STAR0[1] - 10 * abs(math.sin(k * 15)))
    if t < T_RAISE:
        p = eout(seg(t, T_HIP, T_RAISE))
        return (lerp(STAR0[0] - 20, 605, p), lerp(STAR0[1], GY - 110, p) - 60 * math.sin(math.pi * p))
    if t < T_CLIMB0:
        if t < T_WALK0:
            return (455 + 150, GY - 110 - 20 * eback(seg(t, T_RAISE, T_RAISE + 0.25)) + 20)
        p = eio(seg(t, T_WALK0, T_WALK1))
        x = lerp(455, G_LAD0[0], p)
        y = GY - 14 * abs(math.sin(math.pi * 3 * seg(t, T_WALK0, T_WALK1)))
        return (x + 150, y - 110)
    if t < T_ZIPB:
        u = climb_u(t)
        x, y = g_lad(u)
        if climbing(t) and t < T_SLIDE0:
            y -= 8 * abs(math.sin(rung_phase(t) * math.pi * 2))
        if T_GLAUGH0 <= t < T_GLAUGH1:
            y += 4 * math.sin(t * 30)
            return (x + 158, y - 118 - 14 * abs(math.sin(t * 9)))   # waves it at Nibbo
        return (x + 150, y - 110)
    if t < T_ZIPC:
        gx, gy = n_zip(t)
        sw = 12 * math.sin((t - T_ZIP0) * 9)
        x, y = gx - sw * 0.6, gy + NR + 22
        return (x + 120, y - 10)
    if t < T_HOPS2[0][0]:
        if t < T_NLAND:
            p = seg(t, T_ZIPC, T_NLAND)
            gx, gy = gar_pt(1, 1.0)
            x, y = arcp(ein(p), (gx, gy + NR + 22), (900, NY), 30)
            return (x + 120 + 8 * p, y - 10 - 86 * p)
        return (900 + 128, NY - 96)
    if t < T_PLUCK:
        x, y, sx_, sy_, air, idx = hop_pos(t, T_HOPS2, (900, NY), SPOTS_R)
        if t < T_HOPS2[-1][1]:
            return (x + 128, y - 96)
        for (a, b, h) in T_JUMPS:
            if a <= t < b:
                p = seg(t, a, b)
                y -= h * 4 * p * (1 - p)
                x -= (h - 20) * 0.5 * math.sin(math.pi * p)
        lift = eio(seg(t, T_HOPS2[-1][1], T_HOPS2[-1][1] + 0.25))
        return (lerp(x + 128, x - 104, lift), lerp(y - 96, y - 112, lift))
    if t < T_PLACE0:
        g = g_lad(1.0)
        p = eout(seg(t, T_PLUCK, T_PLUCK + 0.35))
        nx, ny = star_xy(T_PLUCK - 1e-4)
        return (lerp(nx, g[0] + 70, p), lerp(ny, g[1] - 210, p) - 10 * math.sin(math.pi * p))
    if t < T_PLACE1:
        g = g_lad(1.0)
        p = eio(seg(t, T_PLACE0, T_PLACE1))
        return (lerp(g[0] + 70, STAR_ON[0], p), lerp(g[1] - 210, STAR_ON[1], p) - 36 * math.sin(math.pi * p))
    return STAR_ON


# ================================================================ drawing: props
def star_poly(R=46, r=20):
    pts = []
    for k in range(10):
        a = math.radians(k * 36 - 90)
        rr = R if k % 2 == 0 else r
        pts.append(f"{rr*math.cos(a):.1f},{rr*math.sin(a):.1f}")
    return " ".join(pts)


STAR_PTS = star_poly(48, 21)
STAR_PTS_IN = star_poly(30, 13)


def star_svg(x, y, t, rot=0.0, sc=1.0, glow=0.35):
    o = []
    if glow > 0:
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{(70 + 10*math.sin(t*5) + 80*max(0, glow-0.4))*sc:.1f}" fill="url(#starglow)" opacity="{min(1, glow):.2f}"/>')
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sc:.3f})">'
             f'<polygon points="{STAR_PTS}" fill="#ffc21a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<polygon points="{STAR_PTS_IN}" fill="#ffe46a"/>'
             '<polygon points="0,-40 7,-12 -3,-10" fill="#fffbe0"/>'
             f'<rect x="-9" y="36" width="18" height="18" rx="3" fill="#c9a43a" stroke="{OL}" stroke-width="4"/></g>')
    return "".join(o)


def crate_svg():
    x, y = CRATE
    return (f'<ellipse cx="{x}" cy="{y+6}" rx="96" ry="14" fill="url(#shadowe)"/>'
            f'<rect x="{x-74}" y="{y-70}" width="148" height="70" rx="6" fill="#b9814e" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-74}" y="{y-70}" width="148" height="14" fill="#d79c63" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x-62} {y-50} L{x+62} {y-8} M{x+62} {y-50} L{x-62} {y-8}" stroke="#8a5a32" stroke-width="7"/>'
            f'<rect x="{x-74}" y="{y-70}" width="148" height="70" rx="6" fill="none" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x-50} {y-72} q-6 -12 6 -18 q10 6 16 -2 q8 10 22 2" fill="none" stroke="#e8d46a" stroke-width="6" stroke-linecap="round"/>')


BULB_COLS = ["#ff4a4a", "#ffd23c", "#4ad66a", "#4ab0ff", "#ff8a2a", "#ff6ad0"]


def bulb(x, y, col, glow, rot=0):
    o = []
    if glow > 0:
        o.append(f'<circle cx="{x:.1f}" cy="{y+14:.1f}" r="{24+10*glow:.1f}" fill="{col}" opacity="{0.32*glow:.2f}"/>')
    fill = col if glow > 0 else mix_hex(col, "#3a4466", 0.62)
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><rect x="-5" y="-2" width="10" height="8" rx="2" fill="#3a4a3a" stroke="{OL}" stroke-width="3"/>'
             f'<ellipse cx="0" cy="15" rx="8.5" ry="12" fill="{fill}" stroke="{OL}" stroke-width="3.5"/>'
             f'<ellipse cx="-3" cy="11" rx="2.6" ry="4.5" fill="#fff" opacity="{0.3 + 0.6*glow:.2f}"/></g>')
    return "".join(o)


def bauble(x, y, col, s=1.0, sw=0.0):
    hi = mix_hex(col, "#ffffff", 0.5)
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({sw:.1f}) scale({s:.2f})">'
            f'<path d="M0 -30 v-14" stroke="{OL}" stroke-width="3"/>'
            f'<rect x="-7" y="-32" width="14" height="10" rx="2" fill="#e8c24a" stroke="{OL}" stroke-width="3"/>'
            f'<circle cx="0" cy="0" r="24" fill="{col}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-22 2 q22 10 44 0" stroke="{hi}" stroke-width="4" fill="none"/>'
            f'<ellipse cx="-8" cy="-9" rx="6.5" ry="4" fill="#fff" opacity="0.7"/></g>')


BAUBLES = [(430, 1440, "#e8302a"), (760, 1405, "#3a8ff0"), (560, 1380, "#c64ad8"), (690, 1268, "#e8302a"),
           (470, 1250, "#ffb020"), (610, 1130, "#3a8ff0"), (520, 1080, "#e8302a"), (690, 1050, "#c64ad8"),
           (570, 940, "#ffb020"), (640, 840, "#e8302a"), (560, 760, "#3a8ff0")]

BULBS = []
for _i, (_b, _hw, _a) in enumerate(TIERS):
    for _row in range(2 if _i < 3 else 2):
        _yy = _b - 34 - _row * (_b - _a) * 0.42
        _w = _hw * (1 - (_b - _yy) / (_b - _a)) * 0.86
        _n = max(3, int(_w / 46))
        for _j in range(_n + 1):
            _u = _j / _n
            BULBS.append((TX - _w + 2 * _w * _u, _yy + 14 * math.sin(math.pi * _u) - 8))


def tier_path(i):
    b, hw, a = TIERS[i]
    n = max(4, int(hw / 55))
    pts = [f"M{TX:.1f} {a:.1f}", f"L{TX-hw:.1f} {b:.1f}"]
    for k in range(n):
        x0 = TX - hw + 2 * hw * k / n
        x1 = TX - hw + 2 * hw * (k + 1) / n
        pts.append(f"Q {(x0+x1)/2:.1f} {b+30:.1f} {x1:.1f} {b:.1f}")
    pts.append("Z")
    return " ".join(pts)


def tree_svg(t, lights):
    o = []
    # warm glow when lit
    if lights > 0:
        o.append(f'<ellipse cx="{TX}" cy="1150" rx="520" ry="640" fill="url(#treeglow)" opacity="{lights:.2f}"/>')
    o.append(f'<rect x="{TX-34}" y="{G-110}" width="68" height="116" fill="#7a4a2a" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{TX+4}" y="{G-104}" width="22" height="104" fill="#5e3820"/>')
    # stand
    o.append(f'<path d="M{TX-90} {G+4} L{TX-70} {G-34} L{TX+70} {G-34} L{TX+90} {G+4}Z" fill="#c8302e" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{TX-80} {G-14} h160" stroke="#8e1e1e" stroke-width="6"/>')
    for i in range(4):
        b, hw, a = TIERS[i]
        cid = f"tc{i}"
        p = tier_path(i)
        o.append(f'<clipPath id="{cid}"><path d="{p}"/></clipPath>')
        o.append(f'<path d="{p}" fill="url(#needle)"/>')
        o.append(f'<g clip-path="url(#{cid})"><path d="M{TX+6} {a} L{TX+hw+40} {b+40} L{TX+30} {b+40}Z" fill="#1f6a3a" opacity="0.55"/>'
                 f'<path d="M{TX-hw} {b-20} Q {TX} {b+8} {TX+hw} {b-20} V{b+40} H{TX-hw}Z" fill="#1b5e34" opacity="0.6"/>'
                 + "".join(f'<path d="M{TX - hw*0.8 + k*hw*0.4:.0f} {b-60 - (k%2)*30:.0f} l16 -18 l16 18" fill="none" stroke="#5cc47a" stroke-width="5" stroke-linecap="round" opacity="0.5"/>' for k in range(5)) +
                 '</g>')
        # snow on the tier edge
        o.append(f'<path d="M{TX-hw-6:.1f} {b-2:.1f} Q {TX-hw*0.5:.1f} {b-22:.1f} {TX:.1f} {b-14:.1f} Q {TX+hw*0.5:.1f} {b-24:.1f} {TX+hw+6:.1f} {b-2:.1f} '
                 f'Q {TX+hw*0.5:.1f} {b+6:.1f} {TX:.1f} {b+2:.1f} Q {TX-hw*0.5:.1f} {b+8:.1f} {TX-hw-6:.1f} {b-2:.1f}Z" fill="url(#snowg)" stroke="#9fb3d4" stroke-width="3" opacity="0.95"/>')
        if lights < 1:
            o.append(f'<path d="{p}" fill="#0a1030" opacity="{0.3*(1-lights):.2f}"/>')
        o.append(f'<path d="{p}" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    # bulbs
    for k, (x, y) in enumerate(BULBS):
        gl = lights * (0.7 + 0.3 * math.sin(t * 5 + k * 1.9))
        o.append(bulb(x, y, BULB_COLS[k % 6], gl))
    # baubles
    for k, (x, y, c) in enumerate(BAUBLES):
        sw = 6 * math.sin(t * 2 + k)
        o.append(bauble(x, y, c, 0.9, sw))
    return "".join(o)


def garland_svg(t, ride_k=None):
    o = []
    for k in range(4):
        pts = [gar_pt(k, i / 24) for i in range(25)]
        if ride_k is not None and ride_k[0] == k:
            # the swag dips under Nibbo's weight
            s0 = ride_k[1]
            pts = [(x, y + 40 * math.exp(-((i / 24 - s0) ** 2) / 0.02)) for i, (x, y) in enumerate(pts)]
        d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="#e8b830" stroke-width="12" stroke-linecap="round"/>'
                 f'<path d="{d}" fill="none" stroke="#fff3a0" stroke-width="4" stroke-dasharray="6 14" stroke-linecap="round"/>')
    return "".join(o)


def ladder_svg():
    o = []
    for side in (-1, 1):
        x0, y0 = LB[0] + side * RAIL, LB[1]
        x1, y1 = LT[0] + side * RAIL, LT[1]
        o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{OL}" stroke-width="26" stroke-linecap="round"/>'
                 f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#c9d2dc" stroke-width="15" stroke-linecap="round"/>'
                 f'<line x1="{x0-4:.1f}" y1="{y0:.1f}" x2="{x1-4:.1f}" y2="{y1:.1f}" stroke="#eef3f8" stroke-width="4" stroke-linecap="round"/>')
    y = LB[1] - 50
    while y > LT[1] + 20:
        x = ladder_x_at(y)
        o.append(f'<line x1="{x-RAIL:.1f}" y1="{y:.1f}" x2="{x+RAIL:.1f}" y2="{y:.1f}" stroke="{OL}" stroke-width="18" stroke-linecap="round"/>'
                 f'<line x1="{x-RAIL:.1f}" y1="{y:.1f}" x2="{x+RAIL:.1f}" y2="{y:.1f}" stroke="#aab4c0" stroke-width="9" stroke-linecap="round"/>')
        y -= 86
    # rubber feet
    for side in (-1, 1):
        o.append(f'<rect x="{LB[0]+side*RAIL-18:.1f}" y="{LB[1]-12:.1f}" width="36" height="16" rx="5" fill="#2a2a34" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


# ================================================================ drawing: scenery
_R = random.Random(62)
SKYSTARS = [(_R.uniform(-300, 1500), _R.uniform(150, 1100), _R.uniform(1.5, 3.8), _R.uniform(0, 6)) for _ in range(80)]
WIN = [[_R.random() < 0.72 for _ in range(12)] for _ in range(8)]


def building(x, w, h, col, roof, k, t, lights):
    yb = G - 60
    o = [f'<rect x="{x}" y="{yb-h}" width="{w}" height="{h+60}" fill="{col}" stroke="{OL}" stroke-width="5"/>',
         f'<rect x="{x+w-22}" y="{yb-h}" width="22" height="{h+60}" fill="#000" opacity="0.18"/>']
    if roof == "gable":
        o.append(f'<path d="M{x-14} {yb-h} L{x+w/2} {yb-h-w*0.42} L{x+w+14} {yb-h}Z" fill="#5a3a5e" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M{x-8} {yb-h-4} L{x+w/2} {yb-h-w*0.42+8} L{x+w+8} {yb-h-4} L{x+w-10} {yb-h-4} L{x+w/2} {yb-h-w*0.42+30} L{x+10} {yb-h-4}Z" fill="#eef4ff"/>')
    else:
        o.append(f'<rect x="{x-10}" y="{yb-h-16}" width="{w+20}" height="18" rx="4" fill="#eef4ff" stroke="{OL}" stroke-width="4"/>')
    cols = max(2, int(w / 58))
    rows = max(2, int(h / 92))
    for r in range(rows):
        for c in range(cols):
            on = WIN[(k + r) % 8][(c + k) % 12]
            wx = x + 18 + c * (w - 36) / cols + 6
            wy = yb - h + 26 + r * 92
            ww = (w - 36) / cols - 14
            if on:
                fl = 0.85 + 0.15 * math.sin(t * 2 + r + c + k)
                o.append(f'<rect x="{wx-8:.0f}" y="{wy-8:.0f}" width="{ww+16:.0f}" height="70" rx="8" fill="url(#warm)" opacity="{fl*0.7:.2f}"/>')
            o.append(f'<rect x="{wx:.0f}" y="{wy:.0f}" width="{ww:.0f}" height="54" rx="4" fill="{"#ffd27a" if on else "#2a3266"}" stroke="{OL}" stroke-width="4"/>'
                     f'<path d="M{wx+ww/2:.0f} {wy} v54" stroke="{OL}" stroke-width="3"/>'
                     f'<rect x="{wx-4:.0f}" y="{wy+50:.0f}" width="{ww+8:.0f}" height="9" rx="3" fill="#eef4ff"/>')
    return "".join(o)


def lamp(x, t, lights):
    top = G - 420
    return (f'<circle cx="{x}" cy="{top+30}" r="130" fill="url(#warm)" opacity="0.75"/>'
            f'<rect x="{x-9}" y="{top+40}" width="18" height="{G-top-40}" fill="#2e2a44" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="{x-22}" y="{G-24}" width="44" height="26" rx="5" fill="#2e2a44" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M{x-30} {top+44} L{x-20} {top} L{x+20} {top} L{x+30} {top+44}Z" fill="#ffe08a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-36} {top+2} L{x} {top-22} L{x+36} {top+2}Z" fill="#2e2a44" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M{x-34} {top-2} Q {x} {top-34} {x+34} {top-2}Z" fill="#eef4ff"/>')


def backdrop(t, lights):
    o = [f'<rect x="-900" y="-600" width="2900" height="2700" fill="url(#nsky)"/>']
    for (x, y, r, ph) in SKYSTARS:
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#ffffff" opacity="{0.55 + 0.45*math.sin(t*2.5 + ph):.2f}"/>')
    mx, my = 930, 560
    o.append(f'<circle cx="{mx}" cy="{my}" r="170" fill="url(#moonglow)"/><circle cx="{mx}" cy="{my}" r="62" fill="#fff6d6"/>'
             f'<circle cx="{mx+28}" cy="{my-16}" r="54" fill="#1a2458"/>')
    # far rooftops silhouette
    o.append(f'<path d="M-700 {G-360} h160 v-70 h120 v40 h140 v-120 l60 -50 l60 50 v120 h160 v-60 h180 v90 h140 v-40 h160 v-80 h200 v110 h220 v-50 h240 V{G} H-700Z" fill="#2c3a78" opacity="0.9"/>')
    # buildings around the square
    o.append(building(-330, 300, 620, "#7a5a9e", "gable", 0, t, lights))
    o.append(building(-10, 210, 520, "#4a6aa8", "flat", 2, t, lights))
    o.append(building(930, 230, 560, "#a85a6a", "gable", 4, t, lights))
    o.append(building(1180, 300, 640, "#5a7a9e", "flat", 6, t, lights))
    # string lights across the square (far)
    pts = []
    for i in range(31):
        u = i / 30
        pts.append((lerp(150, 1060, u), G - 520 + 70 * 4 * u * (1 - u)))
    o.append('<polyline points="' + " ".join(f"{x:.0f},{y:.0f}" for x, y in pts) + f'" fill="none" stroke="{OL}" stroke-width="4"/>')
    for i in range(1, 15):
        u = i / 15
        o.append(bulb(lerp(150, 1060, u), G - 520 + 70 * 4 * u * (1 - u), BULB_COLS[i % 6], 0.75 + 0.25 * math.sin(t * 4 + i)))
    o.append(lamp(150, t, lights))
    o.append(lamp(1060, t, lights))
    return "".join(o)


def ground_svg():
    o = [f'<rect x="-900" y="{G-40}" width="2900" height="1000" fill="url(#frozen)"/>',
         f'<path d="M-900 {G-12} Q -200 {G-26} 540 {G-14} Q 1200 {G-4} 2000 {G-16} V{G+120} H-900Z" fill="url(#snowbody)" stroke="{OL}" stroke-width="5"/>',
         f'<path d="M-900 {G+120} H2000" stroke="#8aa0cc" stroke-width="6"/>']
    rnd = random.Random(9)
    # cobblestones under the snow (cross-section)
    for r in range(5):
        for c in range(-8, 30):
            x = c * 96 + (48 if r % 2 else 0) + rnd.uniform(-8, 8)
            y = G + 160 + r * 64
            o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="84" height="50" rx="14" fill="#5a4a5e" stroke="{OL}" stroke-width="3" opacity="0.85"/>')
    for k in range(16):
        x = rnd.uniform(-300, 1400)
        o.append(f'<ellipse cx="{x:.0f}" cy="{G+40+rnd.uniform(0,60):.0f}" rx="{rnd.uniform(20,50):.0f}" ry="6" fill="#ffffff" opacity="0.6"/>')
    return "".join(o)


def snowbank(front=False):
    x, y = BANK_X, G + 2
    if not front:
        return (f'<path d="M{x-150} {y} Q {x-140} {y-80} {x-70} {y-110} Q {x} {y-140} {x+70} {y-108} Q {x+140} {y-76} {x+150} {y}Z" fill="url(#snowg)" stroke="#8ea4cf" stroke-width="5"/>'
                f'<ellipse cx="{x-40}" cy="{y-112}" rx="44" ry="10" fill="#ffffff"/>')
    return (f'<path d="M{x-136} {y} Q {x-120} {y-40} {x-72} {y-52} Q {x-30} {y-70} {x} {y-58} Q {x+40} {y-72} {x+76} {y-52} Q {x+120} {y-40} {x+136} {y}Z" fill="url(#snowg)" stroke="#8ea4cf" stroke-width="5"/>'
            f'<circle cx="{x-60}" cy="{y-44}" r="9" fill="#ffffff"/><circle cx="{x+54}" cy="{y-48}" r="7" fill="#ffffff"/>')


def falling_snow(t):
    o = []
    rnd = random.Random(4)
    for k in range(54):
        sp = rnd.uniform(60, 130)
        x0 = rnd.uniform(-200, 1400)
        y0 = rnd.uniform(0, 1600)
        y = 300 + (y0 + t * sp) % 1500
        x = x0 + 30 * math.sin(t * 0.8 + k)
        r = rnd.uniform(3, 8)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#ffffff" opacity="{rnd.uniform(0.45, 0.9):.2f}"/>')
    return "".join(o)


# ================================================================ characters
def draw_g(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    body = []
    if y > GY - 140:
        body.append(f'<ellipse cx="{x:.1f}" cy="{G+6:.1f}" rx="{GR*0.95*(1-(GY-y)/300):.1f}" ry="{GR*0.18:.1f}" fill="url(#shadowe)"/>')
    hs = g["hands"] or rest_hands(x, y)
    hs = [h if h is not None else (x - GR * 0.98, y + GR * 0.45) for h in hs]
    arms = arms_only(x, y, GR, hs, INK, 12)
    hh = hand(hs[0][0], hs[0][1], GFILL, 16) + hand(hs[1][0], hs[1][1], GFILL, 16)
    ex = g["ex"] if g["face"] is None else "none"
    body.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, g["steam"], t))
    if g["face"]:
        body.append(g_face2(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    if g["stars"]:
        body.append(stars_ring(x, y - 128, t, 84))
    return "".join(body), arms + hh


def n_face4(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    if kind == "eyes":
        f = r / 48 * 1.05
        d = "#2a1a10"
        lx, ly = look
        return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">'
                f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
                f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>'
                f'<path d="M-24 -18 l12 -5 M24 -18 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/></g>')
    return n_face3(x, y, r, rot, sx, sy, kind, t, look)


def draw_n(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    body = []
    if not n["buried"] and y > NY - 140:
        body.append(f'<ellipse cx="{x:.1f}" cy="{G+6:.1f}" rx="{NR*0.9*(1-(NY-y)/300):.1f}" ry="{NR*0.17:.1f}" fill="url(#shadowe)"/>')
    ex = n["ex"] if n["face"] is None else "none"
    body.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        body.append(n_face4(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["cap"] > 0:
        body.append(f'<path d="M{x-70:.1f} {y-NR+30:.1f} Q {x-60:.1f} {y-NR-30:.1f} {x:.1f} {y-NR-34:.1f} Q {x+60:.1f} {y-NR-30:.1f} {x+70:.1f} {y-NR+30:.1f} Q {x:.1f} {y-NR+6:.1f} {x-70:.1f} {y-NR+30:.1f}Z" '
                    f'fill="url(#snowg)" stroke="#9fb3d4" stroke-width="4" opacity="{n["cap"]:.2f}"/>')
    hands = ""
    if n["hands"] and not n["buried"]:
        hands = arms_only(x, y, NR, n["hands"], NS, 9) + "".join(hand(h[0], h[1], NB, 13) for h in n["hands"])
    return "".join(body), hands


# ================================================================ camera
CK = [(0.0, (600, 1215, 1.46)), (0.9, (600, 1215, 1.52)), (1.25, (700, 1222, 1.40)), (1.7, (660, 1222, 1.40)),
      (2.3, (620, 1170, 1.32)), (3.2, (620, 1080, 1.27)), (4.2, (610, 1000, 1.28)), (4.9, (600, 940, 1.34)),
      (5.6, (580, 950, 1.34)), (6.1, (590, 960, 1.30)), (6.9, (640, 1060, 1.26)), (7.5, (640, 1110, 1.28)),
      (8.3, (610, 1100, 1.25)), (9.0, (575, 1110, 1.26)), (9.6, (585, 1060, 1.26)), (10.3, (590, 940, 1.30)),
      (11.0, (590, 890, 1.36)), (11.6, (590, 872, 1.40)), (12.6, (590, 876, 1.36)), (13.2, (600, 990, 1.25)),
      (13.7, (590, 905, 1.32)), (15.0, (590, 880, 1.38)), (DUR, (590, 876, 1.40))]
SHAKES = [(T_SLAP, 8, 0.22), (T_HIP, 10, 0.25), (T_NFLY1, 12, 0.3), (T_ZIPB, 9, 0.25), (T_NLAND, 6, 0.2),
          (T_SLIDE1, 16, 0.35), (T_PLUCK, 5, 0.15), (T_PLACE1, 6, 0.2), (T_LIGHTS, 4, 0.2)]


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


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#050818" stop-opacity="0"/><stop offset="1" stop-color="#050818" stop-opacity="0.38"/></radialGradient>'
    '<linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1438"/><stop offset="0.5" stop-color="#22306e"/><stop offset="1" stop-color="#4a5fa8"/></linearGradient>'
    '<linearGradient id="snowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f8ff"/><stop offset="1" stop-color="#c3d2ee"/></linearGradient>'
    '<linearGradient id="snowbody" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6eefc"/><stop offset="1" stop-color="#a9bde2"/></linearGradient>'
    '<linearGradient id="frozen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3e52"/><stop offset="1" stop-color="#2e2636"/></linearGradient>'
    '<radialGradient id="moonglow"><stop offset="0.3" stop-color="#fff8d8" stop-opacity="0.55"/><stop offset="1" stop-color="#fff8d8" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="warm"><stop offset="0" stop-color="#ffd98a" stop-opacity="0.85"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="treeglow"><stop offset="0.2" stop-color="#ffe9a0" stop-opacity="0.5"/><stop offset="1" stop-color="#ffc85a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="starglow"><stop offset="0.15" stop-color="#fff6c0" stop-opacity="0.95"/><stop offset="0.5" stop-color="#ffd84a" stop-opacity="0.4"/><stop offset="1" stop-color="#ffd84a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="shadowe"><stop offset="0" stop-color="#1a1440" stop-opacity="0.35"/><stop offset="1" stop-color="#1a1440" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="needle" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3aa860"/><stop offset="1" stop-color="#257a44"/></linearGradient>'
)


# ================================================================ extra FX
def needle_puff(x, y, p, seed=1):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(9):
        a = rnd.uniform(math.pi * 1.05, math.pi * 1.95)
        v = rnd.uniform(60, 140)
        xx = x + math.cos(a) * v * p
        yy = y + math.sin(a) * v * p * 0.6 + 160 * p * p
        rr = rnd.uniform(0, 180)
        col = "#ffffff" if k % 3 == 0 else "#3aa860"
        o.append(f'<g transform="translate({xx:.1f} {yy:.1f}) rotate({rr + 300*p:.0f})" opacity="{1-p:.2f}"><rect x="-9" y="-2.5" width="18" height="5" rx="2.5" fill="{col}" stroke="{OL}" stroke-width="1.5"/></g>')
    return "".join(o)


def friction(x, y, t, amt):
    if amt <= 0:
        return ""
    rnd = random.Random(int(t * 40))
    o = []
    for k in range(5):
        a = math.radians(rnd.uniform(-160, -20))
        ll = rnd.uniform(16, 44)
        o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+math.cos(a)*ll:.1f}" y2="{y+math.sin(a)*ll:.1f}" stroke="#ffe27a" stroke-width="4" stroke-linecap="round" opacity="{amt:.2f}"/>')
    return "".join(o)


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


# ================================================================ frame
def frame(t):
    ctx = Ctx()
    lights = seg(t, T_LIGHTS, T_LIGHTS + 0.12)
    g, n = g_state(t), n_state(t)
    gb, gh = draw_g(ctx, g, t)
    nb, nh = draw_n(ctx, n, t)
    ride = None
    if T_ZIP0 <= t < T_ZIPB:
        ride = (0, eio(seg(t, T_ZIP0, T_ZIPB)) * 0.4 + 0.6 * seg(t, T_ZIP0, T_ZIPB))
    elif T_ZIPB <= t < T_ZIPC:
        ride = (1, ein(seg(t, T_ZIPB, T_ZIPC)) * 0.4 + 0.6 * seg(t, T_ZIPB, T_ZIPC))

    L = [backdrop(t, lights), ground_svg(), snowbank(False)]
    # the star crate (empty after the grab)
    L.append(crate_svg())
    L.append(tree_svg(t, lights))
    L.append(garland_svg(t, ride))
    # star on the tree (after placement)
    owner = star_owner(t)
    if owner == "tree":
        pop = 1 + 0.35 * math.sin(math.pi * seg(t, T_PLACE1, T_PLACE1 + 0.25))
        L.append(star_svg(STAR_ON[0], STAR_ON[1], t, 0, pop, 0.45 + 0.9 * lights))
    if n["buried"]:
        L.append(nb)
        L.append(snowbank(True))
    else:
        L.append(snowbank(True))
    L.append(ladder_svg())
    # characters
    zipping = T_ZIP0 <= t < T_NLAND
    if not n["buried"] and not zipping:
        L.append(nb)
    L.append(gb)
    if zipping:
        L.append(nb)
    if owner != "tree":
        sxs = star_xy(t)
        rot = 0
        if owner in ("tug",):
            rot = 8 * math.sin((t - T_SLAP) * 15)
        if T_ZIP0 <= t < T_ZIPC:
            rot = -12 * math.sin((t - T_ZIP0) * 9)
        L.append(star_svg(sxs[0], sxs[1], t, rot, 1.0, 0.4))
    L.append(gh)
    L.append(nh)

    FX = []
    if t < 0.32:
        FX.append(speed_lines(g["x"] - 120, g["y"], 0, 0.8))
        FX.append(speed_lines(n["x"] + 110, n["y"], 180, 0.8))
    FX.append(impact(STAR0[0], STAR0[1], seg(t, T_SLAP, T_SLAP + 0.25)))
    FX.append(bolt(g["x"] + 80, g["y"] - 20, n["x"] - 60, n["y"] - 20, seg(t, T_GLARE0, T_GLARE1), t))
    FX.append(impact(n["x"] - 60, n["y"], seg(t, T_HIP + 0.05, T_HIP + 0.3)))
    FX.append(snowpuff(BANK_X, G - 70, seg(t, T_NFLY1, T_NFLY1 + 0.5), 1.2))
    FX.append(snow_burst(BANK_X, G - 90, seg(t, T_NFLY1, T_NFLY1 + 0.6), 1.0, 14, 3))
    FX.append(glint(star_xy(t)[0] + 30, star_xy(t)[1] - 30, seg(t, T_RAISE + 0.05, T_RAISE + 0.45), 1.2))
    FX.append(snowpuff(BANK_X, G - 80, seg(t, T_NPOP, T_NPOP + 0.45), 0.9))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "!", seg(t, T_NPOP + 0.3, T_NPOP + 0.75), "#ffb020"))
    for k, (a, b) in enumerate(T_HOPS1 + T_HOPS2):
        sp = (SPOTS_R[k % 4])
        FX.append(needle_puff(sp[0], sp[1] + NR - 10, seg(t, b, b + 0.4), 10 + k))
    FX.append(symbol(g["x"] + 20, g["y"] - GR - 60, "!", seg(t, T_GSEE, T_GSEE + 0.5), "#e8453a"))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "?", seg(t, T_NFORGOT + 0.05, T_NLOOKD + 0.3), "#ffb020"))
    FX.append(symbol(n["x"] + 10, n["y"] - NR - 60, "!", seg(t, T_IDEA, T_IDEA + 0.45), "#ffb020"))
    FX.append(glint(GAR[0][0], GAR[0][1], seg(t, T_IDEA, T_IDEA + 0.4), 1.0))
    if T_ZIP0 <= t < T_ZIPC:
        ang = 160 if t < T_ZIPB else 30
        FX.append(speed_lines(n["x"] + (60 if t < T_ZIPB else -60), n["y"], ang, 0.85))
    FX.append(impact(g["x"] + 90, g["y"] - 150, seg(t, T_ZIPB, T_ZIPB + 0.25)))
    FX.append(symbol(g["x"] + 70, g["y"] - GR - 70, "?", seg(t, T_GQ, T_GQ + 0.55), "#ffb020"))
    FX.append(impact(900, G - 10, seg(t, T_NLAND, T_NLAND + 0.22), "#ffffff"))
    if T_SLIDE0 <= t < T_SLIDE1:
        FX.append(up_lines(g["x"], g["y"] - 260, 0.85))
        FX.append(friction(g["hands"][0][0], g["hands"][0][1] + 10, t, 1.0))
        FX.append(friction(g["hands"][1][0], g["hands"][1][1] + 10, t + 0.3, 1.0))
    FX.append(impact(g["x"], G - 10, seg(t, T_SLIDE1, T_SLIDE1 + 0.3), "#ffffff"))
    FX.append(snowpuff(g["x"], G - 20, seg(t, T_SLIDE1, T_SLIDE1 + 0.5), 1.1))
    FX.append(symbol(g["x"], g["y"] - GR - 60, "!", seg(t, T_GUP, T_GUP + 0.45), "#e8453a"))
    if T_FAST0 <= t < T_FAST1:
        FX.append(speed_lines(g["x"] - 40, g["y"] + 140, 270 + 18, 0.7))
        for k in range(3):
            FX.append(sweat(g["x"] + (60 if k % 2 else -70), g["y"] - 80, seg(t, T_FAST0 + 0.2 + k * 0.45, T_FAST0 + 0.6 + k * 0.45), 0.9))
    for k, (a, b, h) in enumerate(T_JUMPS):
        FX.append(sweat(n["x"] + 60, n["y"] - 70, seg(t, b, b + 0.35), 0.8))
    FX.append(impact(star_xy(T_PLUCK)[0], star_xy(T_PLUCK)[1], seg(t, T_PLUCK, T_PLUCK + 0.22), "#fff6c8"))
    FX.append(symbol(n["x"] + 6, n["y"] - NR - 70, "?", seg(t, T_NQ, T_NQ + 0.6), "#ffb020"))
    FX.append(sparkle_burst(STAR_ON[0], STAR_ON[1], seg(t, T_PLACE1, T_PLACE1 + 0.7), 6, 110))
    FX.append(sparkle_burst(STAR_ON[0], STAR_ON[1] + 300, seg(t, T_LIGHTS, T_LIGHTS + 1.0), 10, 380))
    FX.append(star_twinkle(g["x"] + 60, g["y"] - 60, seg(t, T_WINK, T_WINK + 0.5)))
    if t >= T_HUFF:
        FX.append(steam_puffs(n["x"], n["y"] - NR, t, 0.8 * seg(t, T_HUFF, T_HUFF + 0.2), 0.7))
    L += FX
    L.append(falling_snow(t))

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Grumpo vs Nibbo:", "STAR ON TOP!"))


def snowpuff(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(8):
        a = math.radians(160 + k * 30)
        d = 30 + 150 * eout(p)
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.5*s - 40*p*s:.1f}" r="{(22 + 26*p)*s:.1f}" fill="#ffffff" stroke="#b8c8e2" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


# ================================================================ sound
def build_sfx():
    sfx(0.0, "whoosh", 0.7, 1.1); sfx(0.02, "zoom", 0.5, 1.2); sfx(0.0, "jingle", 0.35, 1.2)
    for k in range(3):
        sfx(0.03 + k * 0.09, "tiptoe", 0.5, 1.2 + 0.1 * (k % 2))
    sfx(T_SLAP, "slap", 1.0, 1.0); sfx(T_SLAP + 0.02, "slap", 0.8, 1.3); sfx(T_SLAP + 0.04, "tink", 0.5, 1.2)
    for k in range(4):
        sfx(T_SLAP + 0.12 + k * 0.2, "strain", 0.45 + 0.05 * k, 1.0 + 0.15 * (k % 2))
    sfx(T_GLARE0, "zap", 0.8, 1.0); sfx(T_GLARE0 + 0.05, "suspense", 0.4, 1.2)
    sfx(T_HIP, "whoosh", 0.6, 0.9); sfx(T_HIP + 0.06, "bonk", 1.0, 0.85); sfx(T_HIP + 0.08, "launch", 0.7, 1.2)
    sfx(T_HIP + 0.1, "yelp", 0.6, 1.7); sfx(T_HIP + 0.15, "fall_whistle", 0.4, 1.5)
    sfx(T_NFLY1, "snow_thump", 1.1, 0.9); sfx(T_NFLY1 + 0.02, "poof", 0.7, 1.0)
    sfx(T_RAISE, "shine", 0.8, 1.2); sfx(T_RAISE + 0.05, "laugh", 0.45, 0.85)
    for k in range(4):
        sfx(T_WALK0 + k * 0.12, "snow_crunch", 0.5, 0.9 + 0.1 * (k % 2))
    # first climb: one creak per rung
    k = 0
    while T_CLIMB0 + k * 0.385 < T_GLAUGH0:
        sfx(T_CLIMB0 + 0.1 + k * 0.385, "creak", 0.32, 0.9 + 0.12 * (k % 3))
        sfx(T_CLIMB0 + 0.1 + k * 0.385, "clank", 0.18, 1.6)
        k += 1
    sfx(T_NPOP, "poof", 0.8, 1.2); sfx(T_NPOP + 0.02, "pop", 0.6, 1.3); sfx(T_NPOP + 0.3, "ding", 0.6, 1.3)
    sfx(2.6, "sniff", 0.3, 1.5)
    for i, (a, b) in enumerate(T_HOPS1):
        sfx(a, "hop", 0.6, 1.3 + 0.06 * i)
        sfx(b, "boing", 0.75, 1.1 + 0.12 * i); sfx(b + 0.02, "rustle", 0.5, 1.2); sfx(b + 0.04, "needles", 0.35, 1.2)
    sfx(T_GSEE, "gasp", 0.6, 0.85)
    sfx(T_NTOP + 0.05, "cheer", 0.5, 1.7)
    sfx(T_NFORGOT, "blip_down", 0.6, 1.0); sfx(T_NFORGOT + 0.15, "tap", 0.4, 1.3); sfx(T_NFORGOT + 0.3, "tap", 0.4, 1.4)
    sfx(T_GLAUGH0, "laugh", 1.0, 0.85); sfx(T_GLAUGH0 + 0.35, "laugh", 0.8, 0.8)
    sfx(T_IDEA, "ding", 0.9, 1.45)
    sfx(T_GRABG, "jingle", 0.5, 1.4)
    sfx(T_ZIP0, "zip", 0.9, 0.9); sfx(T_ZIP0 + 0.05, "whoosh", 0.7, 1.2); sfx(T_ZIP0 + 0.1, "cheer", 0.4, 1.8)
    sfx(T_ZIPB, "slap", 0.9, 1.2); sfx(T_ZIPB + 0.01, "shine", 0.7, 1.5); sfx(T_ZIPB + 0.03, "whoosh", 0.7, 0.8)
    sfx(T_ZIPB + 0.06, "zip", 0.8, 1.1); sfx(T_ZIPB + 0.1, "squeak", 0.5, 0.8)
    sfx(T_ZIPC, "pop", 0.6, 1.1)
    sfx(T_NLAND, "plop", 0.8, 1.2); sfx(T_NLAND + 0.02, "snow_crunch", 0.6, 1.2)
    sfx(T_GEMPTY, "blip_down", 0.5, 0.8)
    sfx(T_GQ, "tick", 0.4, 1.0)
    sfx(T_NWAVE, "innocent_whistle", 0.8, 1.0)
    sfx(T_GRED, "grumble", 1.0, 1.0); sfx(T_GRED + 0.15, "steam", 0.9, 1.0)
    sfx(T_SLIDE0, "squeak_slide", 0.9, 0.8); sfx(T_SLIDE0 + 0.02, "whoosh", 0.7, 0.8); sfx(T_SLIDE0 + 0.3, "squeak_slide", 0.7, 1.0)
    for i, (a, b) in enumerate(T_HOPS2):
        sfx(a, "hop", 0.5, 1.4 + 0.05 * i)
        sfx(b, "boing", 0.7, 1.15 + 0.1 * i); sfx(b + 0.02, "rustle", 0.45, 1.3)
    sfx(8.7, "whoosh", 0.4, 1.6)
    sfx(T_SLIDE1, "thud", 1.2, 0.8); sfx(T_SLIDE1 + 0.01, "clank", 0.7, 0.8); sfx(T_SLIDE1 + 0.02, "snow_thump", 0.8, 0.8)
    sfx(T_SLIDE1 + 0.15, "tweet", 0.5, 1.3)
    sfx(T_GUP, "alert", 0.4, 1.0); sfx(T_GUP + 0.1, "gasp", 0.6, 0.8)
    sfx(T_FAST0 - 0.1, "grumble", 0.7, 1.2)
    k = 0
    while T_FAST0 + k * 0.143 < T_FAST1:
        sfx(T_FAST0 + k * 0.143, "clank", 0.3, 1.3 + 0.1 * (k % 3))
        if k % 2 == 0:
            sfx(T_FAST0 + k * 0.143, "creak", 0.25, 1.2)
        k += 1
    sfx(T_FAST0, "zoom", 0.5, 1.0)
    for i, (a, b, h) in enumerate(T_JUMPS):
        sfx(a, "strain", 0.5, 1.4 + 0.1 * i); sfx(a + 0.02, "hop", 0.6, 1.3 + 0.05 * i)
        sfx(b, "rustle", 0.5, 1.3); sfx(b + 0.01, "thud", 0.35, 1.5)
    sfx(T_PLUCK, "pop", 0.9, 1.3); sfx(T_PLUCK + 0.02, "shine", 0.6, 1.6); sfx(T_PLUCK + 0.05, "whoosh", 0.5, 1.4)
    sfx(T_NQ, "blip_down", 0.6, 1.1)
    sfx(T_PLACE0, "suspense", 0.5, 1.1)
    sfx(T_PLACE1, "click", 1.0, 1.0); sfx(T_PLACE1 + 0.02, "ding", 0.9, 1.2)
    sfx(T_LIGHTS, "light_on", 1.0, 1.0); sfx(T_LIGHTS + 0.03, "power_up", 0.7, 1.2); sfx(T_LIGHTS + 0.06, "jingle", 0.8, 1.0)
    sfx(T_LIGHTS + 0.1, "shine", 0.8, 1.0)
    sfx(13.1, "gasp", 0.4, 1.6)
    sfx(T_GLAUGH2, "laugh", 1.0, 0.85); sfx(T_GLAUGH2 + 0.45, "laugh", 0.9, 0.82); sfx(T_GLAUGH2 + 0.9, "laugh", 0.7, 0.88)
    sfx(T_WINK, "ding", 0.8, 1.45)
    sfx(T_HUFF, "blow", 0.8, 1.3); sfx(T_HUFF + 0.05, "steam", 0.5, 1.5)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
