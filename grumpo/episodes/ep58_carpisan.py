"""Grumpo & Nibbo — Episode 58: Only 1 Bumper Car (amusement park bumper-car arena at night, 60 fps).

Side view of a bumper-car arena: striped canopy with a steel ceiling mesh, rubber end walls, a diamond-plate
floor; in the background a Ferris wheel and string lights. ONE red bumper car works (headlight, sparks at the
ceiling). A faded blue one by the right wall is BROKEN (drooping pole, X tape, cobweb).
'1 thing, 2 people': ONE working bumper car, TWO riders. Structure A (3 tries + final). Ending: Nibbo wins.
  0. Both leap at the car, BONK in mid-air; Grumpo drops into the seat, Nibbo bounces off. Glare. Grumpo drives.
  1. Nibbo grabs the rear bumper and is dragged like a water-skier; Grumpo shakes him (forward, REVERSE squash,
     forward) and brakes hard -> Nibbo is flung over Grumpo (who ducks) right into the broken car.
  2. In the broken car Nibbo rows with his hands on the floor and bumps Grumpo from behind (whiplash!).
     Grumpo turns red, turns around, RAMS: the broken car slams into the wall, Nibbo pops out like a cork and
     falls back into his seat upside-down.
  3. FINAL: while Grumpo laughs with his eyes shut, Nibbo tiptoes past and pulls Grumpo's pole off the ceiling
     -> power OFF. Pedal does nothing. Tug of war on the pole -> Nibbo lets go, the pole springs back (power ON),
     Grumpo is flung over the front ... into the BROKEN car. Nibbo hops into the working one.
     Grumpo stomps the dead pedal, the droopy pole snaps and bonks his head. Nibbo honks, waves, winks.
Hook: "Only 1 bumper car" / "WHO DRIVES?"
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


# ---------------------------------------------------------------- props




EV = []


def sfx(t, name, gain=1.0, pitch=1.0):
    EV.append({"t": round(t, 3), "name": name, "gain": gain, "pitch": pitch})


# ================================================================ world constants
GROUND = 1500.0                 # floor front edge (characters' contact line)
MESH = 740.0                    # ceiling mesh underside (pole contact)
WL, WR = 80.0, 1520.0           # inner faces of the rubber end walls
GY = GROUND - GR + 4
NY = GROUND - NR + 4
CX0 = 600.0                     # working car start
BX = 1300.0                     # broken car rest
POLE_BX, POLE_BY = -168.0, -210.0   # pole base (car-local, front = +x)
L0 = GROUND + POLE_BY - MESH         # pole length when vertical & connected
G_SEAT = (-15.0, -262.0)
N_SEAT = (-12.0, -250.0)
WHEEL_H = [(84.0, -252.0), (114.0, -208.0)]
NB_ = NB

# ---------------------------------------------------------------- timeline
T_LEAP = 0.40
T_BONK = 0.70
T_GSEAT = 1.02
T_NLAND = 1.18
T_GLARE0, T_GLARE1 = 1.28, 1.85
T_GO = 1.95
T_NRUN = 2.15
T_DIVE = 2.48
T_GRAB = 2.75
T_LOOKB = 2.85
T_FWD1 = 2.95
T_REV = 3.40
T_FWD2 = 3.75
T_BRAKE = 4.20
T_NFLY1 = 4.95
T_DUCK0, T_DUCK1 = 4.30, 4.66
T_NUP = 5.20
T_GTURN0, T_GTURN1 = 5.25, 5.55
T_GDRV1 = 6.30
T_NREAL = 5.65
T_NSTOMP = 5.95
T_NLOOKUP = 6.15
T_ROW0 = 6.45
T_HIT = 7.70
T_CHEER0, T_CHEER1 = 7.80, 8.40
T_GSLOW = 8.30
T_GTURN2A, T_GTURN2B = 8.70, 8.95
T_GULP = 8.80
T_FLOOR = 9.10
T_RAM = 9.25
T_PUSH1 = 9.45
T_WALL = 9.55
T_CORK = 9.58
T_CORKTOP = 9.95
T_UPSIDE = 10.35
T_FLIP = 11.00
T_SLY = 11.42
T_IDEA = 11.68
T_HOPOUT0, T_HOPOUT1 = 11.85, 12.15
T_TIP1 = 12.85
T_PULL0, T_PULL1 = 12.88, 13.08
T_OFF = 13.02
T_ST1, T_ST2 = 13.22, 13.47
T_QUES = 13.62
T_LOOKB2 = 13.90
T_WHISTLE = 13.95
T_TUG0 = 14.38
T_REL = 15.25
T_ON = 15.33
T_GIN = 16.05
T_NJUMP0, T_NJUMP1 = 15.38, 15.78
T_GSMUG = 16.45
T_GST1, T_GST2, T_GST3 = 16.70, 16.92, 17.12
T_SNAP = 17.14
T_BONK2 = 17.30
T_DON0, T_DON1 = 16.60, 17.20
T_NDRV0, T_NDRV1 = 17.40, 18.25
T_HONK1, T_HONK2 = 18.42, 18.62
T_WAVE = 18.75
T_WINK = 18.95


# ================================================================ defs / background
EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#0a0618" stop-opacity="0"/><stop offset="1" stop-color="#0a0618" stop-opacity="0.42"/></radialGradient>'
    '<linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#10143c"/><stop offset="0.55" stop-color="#2a2a6c"/><stop offset="1" stop-color="#5e3f82"/></linearGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6c7488"/><stop offset="1" stop-color="#a3abbd"/></linearGradient>'
    '<linearGradient id="under" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2338"/><stop offset="1" stop-color="#3b2c3a"/></linearGradient>'
    '<linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5c3c"/><stop offset="1" stop-color="#6a4129"/></linearGradient>'
    '<linearGradient id="fenceg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f8f8f"/><stop offset="1" stop-color="#1f6a72"/></linearGradient>'
    '<radialGradient id="hglow"><stop offset="0" stop-color="#fff6b0" stop-opacity="0.9"/><stop offset="1" stop-color="#fff6b0" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="bulbglow"><stop offset="0" stop-color="#fff2c0" stop-opacity="0.6"/><stop offset="1" stop-color="#fff2c0" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="sparkglow"><stop offset="0" stop-color="#bfe8ff" stop-opacity="0.95"/><stop offset="0.4" stop-color="#7fc8ff" stop-opacity="0.45"/><stop offset="1" stop-color="#7fc8ff" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="floorglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffcf6a" stop-opacity="0.35"/><stop offset="1" stop-color="#ffcf6a" stop-opacity="0"/></radialGradient>'
)

_R = random.Random(58)
STARS = [(_R.uniform(-300, 1900), _R.uniform(760, 1180), _R.uniform(1.5, 3.6), _R.uniform(0, 6)) for _ in range(70)]
BULB_COLS = ["#ff5a5a", "#ffd23a", "#5fd36a", "#4aa8ff", "#ff8ad8"]


def bg_static():
    o = [f'<rect x="-700" y="-300" width="3000" height="{GROUND+60+300}" fill="url(#nsky)"/>']
    # far city/park silhouette
    o.append('<path d="M-700 1200 Q -400 1150 -100 1190 Q 200 1140 520 1185 Q 820 1150 1100 1190 Q 1400 1150 1700 1185 Q 2000 1160 2300 1190 V1300 H-700Z" fill="#3c2f66"/>')
    # roller coaster lattice (left background)
    track = "M-260 1240 Q -150 860 40 940 Q 180 1010 250 1180 Q 300 1000 420 1060"
    for x in range(-240, 420, 46):
        o.append(f'<path d="M{x} 1260 L{x+20} 980" stroke="#4d3f80" stroke-width="5"/>')
    o.append(f'<path d="{track}" fill="none" stroke="#4d3f80" stroke-width="16"/><path d="{track}" fill="none" stroke="#7a68b8" stroke-width="5"/>')
    # circus tent (center-left background)
    tx = 520
    o.append(f'<path d="M{tx-150} 1250 L{tx-130} 1120 Q {tx} 1020 {tx+130} 1120 L{tx+150} 1250Z" fill="#c8384a" stroke="{OL}" stroke-width="5"/>')
    for k in range(-3, 4):
        o.append(f'<path d="M{tx+k*40} 1250 L{tx+k*40} 1150 Q {tx+k*12} 1060 {tx} 1040" fill="none" stroke="#f4e6d8" stroke-width="14" opacity="0.85"/>')
    o.append(f'<path d="M{tx} 1040 V990" stroke="{OL}" stroke-width="6"/><path d="M{tx} 992 l34 12 l-34 12z" fill="#ffd23a" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def ferris(t):
    cx, cy, R = 1180.0, 1000.0, 215.0
    ang = t * 9.0
    o = [f'<path d="M{cx-170} 1260 L{cx} {cy} L{cx+170} 1260" fill="none" stroke="#4d3f80" stroke-width="16" stroke-linejoin="round"/>']
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#5c4c96" stroke-width="10"/>'
             f'<circle cx="{cx}" cy="{cy}" r="{R-26}" fill="none" stroke="#5c4c96" stroke-width="5"/>')
    for k in range(12):
        a = math.radians(ang + k * 30)
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+R*math.cos(a):.1f}" y2="{cy+R*math.sin(a):.1f}" stroke="#5c4c96" stroke-width="4"/>')
    for k in range(12):
        a = math.radians(ang + k * 30 + 15)
        gx, gy = cx + R * math.cos(a), cy + R * math.sin(a)
        c = BULB_COLS[k % 5]
        o.append(f'<path d="M{gx:.1f} {gy:.1f} v14" stroke="#5c4c96" stroke-width="4"/>'
                 f'<rect x="{gx-17:.1f}" y="{gy+12:.1f}" width="34" height="26" rx="9" fill="{c}" opacity="0.85" stroke="#2a2148" stroke-width="3"/>')
    for k in range(36):
        a = math.radians(ang + k * 10)
        on = (int(t * 8) + k) % 3 == 0
        c = "#fff6b0" if on else "#ffb64a"
        o.append(f'<circle cx="{cx+R*math.cos(a):.1f}" cy="{cy+R*math.sin(a):.1f}" r="{6 if on else 4.5}" fill="{c}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="#ffd23a" stroke="#2a2148" stroke-width="5"/>')
    return "".join(o)


def sky_stars(t):
    return "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r*(0.75+0.25*math.sin(t*2.6+ph)):.1f}" fill="#fff8d8" opacity="0.8"/>' for x, y, r, ph in STARS)


def canopy(t):
    o = []
    # roof fascia (stripes)
    o.append(f'<rect x="-700" y="480" width="3000" height="196" fill="#f4ece0"/>')
    for x in range(-700, 2300, 80):
        o.append(f'<rect x="{x}" y="480" width="40" height="196" fill="#e8453a"/>')
    o.append(f'<rect x="-700" y="480" width="3000" height="196" fill="none" stroke="{OL}" stroke-width="7"/>')
    o.append(f'<rect x="-700" y="560" width="3000" height="44" fill="#2a2148" stroke="{OL}" stroke-width="5"/>')
    for k, x in enumerate(range(-680, 2300, 60)):
        on = (int(t * 6) + k) % 2 == 0
        c = BULB_COLS[k % 5]
        o.append(f'<circle cx="{x}" cy="582" r="22" fill="url(#bulbglow)" opacity="{0.9 if on else 0.35}"/>'
                 f'<circle cx="{x}" cy="582" r="10" fill="{c if on else "#7a6a8a"}" stroke="{OL}" stroke-width="3"/>')
    # scallops
    for k, x in enumerate(range(-700, 2300, 80)):
        c = "#ffd23a" if k % 2 else "#e8453a"
        o.append(f'<path d="M{x} 676 a40 40 0 0 0 80 0z" fill="{c}" stroke="{OL}" stroke-width="5"/>')
    # ceiling mesh band
    o.append(f'<rect x="-700" y="{MESH-26}" width="3000" height="26" fill="#3a3f52" stroke="{OL}" stroke-width="5"/>')
    o.append('<path d="' + " ".join(f"M{x} {MESH-24} l20 22 M{x+20} {MESH-24} l-20 22" for x in range(-700, 2300, 20)) + '" stroke="#5f6680" stroke-width="2.5"/>')
    # under-canopy garland
    pts = " ".join(f"M{x} {MESH+6} Q {x+45} {MESH+44} {x+90} {MESH+6}" for x in range(-700, 2300, 90))
    o.append(f'<path d="{pts}" fill="none" stroke="#2c2440" stroke-width="4"/>')
    for k, x in enumerate(range(-655, 2300, 90)):
        on = 0.7 + 0.3 * math.sin(t * 3.4 + k * 1.3)
        c = BULB_COLS[(k + 2) % 5]
        o.append(f'<circle cx="{x}" cy="{MESH+30}" r="16" fill="{c}" opacity="{0.25*on:.2f}"/><ellipse cx="{x}" cy="{MESH+30}" rx="7" ry="9" fill="{c}" stroke="{OL}" stroke-width="2.5"/>')
    return "".join(o)


def columns():
    o = []
    for x in (30.0, 1570.0):
        o.append(f'<rect x="{x-30}" y="{MESH}" width="60" height="{GROUND-MESH}" fill="#ffd23a" stroke="{OL}" stroke-width="6"/>')
        o.append('<path d="' + " ".join(f"M{x-30} {y} l60 -40" for y in range(int(MESH) + 40, int(GROUND), 70)) + f'" stroke="#e8453a" stroke-width="20" clip-path="url(#colclip{int(x)})"/>')
    return "".join(o)


def fence():
    o = [f'<rect x="-700" y="{GROUND-240}" width="3000" height="200" fill="url(#fenceg)" stroke="{OL}" stroke-width="6"/>']
    for x in range(-680, 2300, 160):
        o.append(f'<rect x="{x}" y="{GROUND-222}" width="140" height="100" rx="12" fill="#3aa0a0" stroke="#1a5560" stroke-width="4"/>'
                 f'<path d="M{x+70} {GROUND-200} l10 22 l24 2 l-18 16 l6 24 l-22 -13 l-22 13 l6 -24 l-18 -16 l24 -2z" fill="#ffd23a" opacity="0.55"/>')
    o.append(f'<rect x="-700" y="{GROUND-252}" width="3000" height="18" rx="9" fill="#ffd23a" stroke="{OL}" stroke-width="5"/>')
    # rubber strip along the back fence
    o.append(f'<rect x="-700" y="{GROUND-110}" width="3000" height="56" rx="20" fill="#2b2b35" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-700 {GROUND-96} H2300" stroke="#55556a" stroke-width="6"/>')
    return "".join(o)


def floor_and_under():
    o = []
    # floor top surface (perspective strip)
    o.append(f'<rect x="-700" y="{GROUND-46}" width="3000" height="46" fill="url(#floorg)"/>')
    o.append('<path d="' + " ".join(f"M{x} {GROUND-36+(x//30%2)*16} l12 -6" for x in range(-700, 2300, 30)) + '" stroke="#c7cedc" stroke-width="4" stroke-linecap="round"/>')
    o.append(f'<path d="M-700 {GROUND-46} H2300" stroke="{OL}" stroke-width="5"/>')
    # front edge hazard stripes
    o.append(f'<rect x="-700" y="{GROUND}" width="3000" height="38" fill="#ffd23a" stroke="{OL}" stroke-width="5"/>')
    o.append('<path d="' + " ".join(f"M{x} {GROUND+38} l30 -38 h24 l-30 38z" for x in range(-700, 2300, 60)) + '" fill="#2b2238"/>')
    # under-structure
    o.append(f'<rect x="-700" y="{GROUND+38}" width="3000" height="230" fill="url(#under)"/>')
    for x in range(-600, 2300, 300):
        o.append(f'<rect x="{x-14}" y="{GROUND+38}" width="28" height="230" fill="#6a6f86" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="{x-30}" y="{GROUND+38}" width="60" height="14" fill="#7d839c" stroke="{OL}" stroke-width="4"/>'
                 f'<path d="M{x+14} {GROUND+60} L{x+150} {GROUND+250} M{x+286} {GROUND+60} L{x+150} {GROUND+250}" stroke="#4e5268" stroke-width="10"/>')
    # power cable + junction box
    o.append(f'<path d="M-700 {GROUND+140} C 200 {GROUND+190} 600 {GROUND+110} 1000 {GROUND+150} S 1800 {GROUND+120} 2300 {GROUND+160}" fill="none" stroke="{OL}" stroke-width="26"/>'
             f'<path d="M-700 {GROUND+140} C 200 {GROUND+190} 600 {GROUND+110} 1000 {GROUND+150} S 1800 {GROUND+120} 2300 {GROUND+160}" fill="none" stroke="#1d1d26" stroke-width="16"/>')
    o.append(f'<rect x="900" y="{GROUND+110}" width="110" height="84" rx="10" fill="#8d93a8" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M962 {GROUND+124} l-22 32 h18 l-10 28 l28 -38 h-18 l10 -22z" fill="#ffd23a" stroke="{OL}" stroke-width="3" stroke-linejoin="round"/>')
    # soil
    o.append(f'<rect x="-700" y="{GROUND+268}" width="3000" height="700" fill="url(#soil)" stroke="{OL}" stroke-width="5"/>')
    rnd = random.Random(7)
    for k in range(60):
        x = rnd.uniform(-600, 2200)
        y = rnd.uniform(GROUND + 300, GROUND + 900)
        o.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(8,18):.0f}" ry="{rnd.uniform(5,10):.0f}" fill="#5e3a24" opacity="0.6"/>')
    for (x, y, rx, ry) in [(260, GROUND + 380, 46, 28), (1340, GROUND + 420, 58, 34), (760, GROUND + 560, 36, 22)]:
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8d8f9c" stroke="{OL}" stroke-width="5"/><ellipse cx="{x-rx*0.3:.0f}" cy="{y-ry*0.35:.0f}" rx="{rx*0.35:.0f}" ry="{ry*0.25:.0f}" fill="#c3c6d0"/>')
    return "".join(o)


STATIC_BACK = bg_static()
STATIC_FENCE = fence()
STATIC_FLOOR = floor_and_under()
COLCLIP = "".join(f'<clipPath id="colclip{int(x)}"><rect x="{x-27}" y="{MESH}" width="54" height="{GROUND-MESH}"/></clipPath>' for x in (30.0, 1570.0))


def end_wall(x_inner, side, bulge, t):
    """rubber end wall. side=-1 left wall (padding faces +x), +1 right wall. bulge 0..1 pushes the pad outward."""
    top, bot = GROUND - 300, GROUND
    depth = 26 * bulge
    if side < 0:
        x0, x1 = x_inner - 130, x_inner
        pad = (f'M{x1-36} {top} Q {x1+10} {top} {x1+4} {top+40} L{x1+4-depth*0.4:.1f} {(top+bot)/2:.1f} '
               f'L{x1+4} {bot-30} Q {x1+10} {bot} {x1-36} {bot}Z')
    else:
        x0, x1 = x_inner, x_inner + 130
        pad = (f'M{x0+36} {top} Q {x0-10} {top} {x0-4} {top+40} L{x0-4+depth*0.4:.1f} {(top+bot)/2:.1f} '
               f'L{x0-4} {bot-30} Q {x0-10} {bot} {x0+36} {bot}Z')
    o = [f'<rect x="{x0}" y="{top}" width="{x1-x0}" height="{bot-top}" fill="#2b2b35" stroke="{OL}" stroke-width="6"/>',
         f'<path d="{pad}" fill="#3a3a48" stroke="{OL}" stroke-width="6"/>']
    for y in range(int(top) + 50, int(bot), 62):
        o.append(f'<path d="M{x0+14} {y} H{x1-14}" stroke="#55556a" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<rect x="{x0-6}" y="{top-22}" width="{x1-x0+12}" height="24" rx="8" fill="#ffd23a" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


# ================================================================ car drawing (local coords, front = +x)
def car_back(col, dark, broken=False):
    seat = "#7a1a24" if not broken else "#3a4c6a"
    return (f'<path d="M-212 -172 L-212 -252 Q -212 -280 -184 -280 L-150 -280 Q -124 -280 -124 -252 L-124 -172Z" fill="{seat}" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-200 -258 Q -168 -266 -136 -258" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.25"/>'
            f'<path d="M-168 -246 V-180" stroke="{OL}" stroke-width="3" stroke-dasharray="6 6" opacity="0.4"/>')


def car_front(col, dark, light, powered, t, broken=False, face_ok=True):
    o = []
    # rubber ring
    o.append(f'<rect x="-224" y="-88" width="448" height="54" rx="26" fill="#2b2b35" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M-200 -74 H200" stroke="#5a5a6e" stroke-width="7" stroke-linecap="round"/>')
    # base + casters
    o.append(f'<rect x="-176" y="-38" width="352" height="30" rx="8" fill="#4a4f5e" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="-128" cy="-8" r="10" fill="#22222c"/><circle cx="128" cy="-8" r="10" fill="#22222c"/>')
    if powered:
        o.append('<ellipse cx="0" cy="-4" rx="210" ry="16" fill="url(#floorglow)"/>')
    # tub
    tub = "M-198 -86 L-202 -150 Q -202 -178 -176 -178 L140 -178 Q 176 -178 190 -152 L206 -100 Q 210 -86 196 -86Z"
    o.append(f'<path d="{tub}" fill="{col}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M-199 -112 L203 -112 L206 -100 Q 210 -88 196 -88 L-198 -88Z" fill="{dark}"/>')
    o.append(f'<path d="M-201 -136 L195 -136 L199 -124 L-200 -124Z" fill="{"#ffd23a" if not broken else "#c8c09a"}"/>')
    o.append(f'<path d="M-186 -168 L130 -168" stroke="{light}" stroke-width="7" stroke-linecap="round" opacity="0.8"/>')
    o.append(f'<path d="{tub}" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    # star decal
    st = []
    for k in range(10):
        a = math.radians(k * 36 - 90)
        rr = 20 if k % 2 == 0 else 8.5
        st.append(f"{-40+rr*math.cos(a):.1f},{-130+rr*math.sin(a):.1f}")
    o.append(f'<circle cx="-40" cy="-130" r="28" fill="#ffffff" stroke="{OL}" stroke-width="4"/><polygon points="{" ".join(st)}" fill="{col}" stroke="{OL}" stroke-width="2.5"/>')
    # rim cushion
    o.append(f'<rect x="-210" y="-194" width="364" height="24" rx="12" fill="#2b2b35" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-196 -186 H140" stroke="#5a5a6e" stroke-width="4" stroke-linecap="round"/>')
    # headlight
    if powered:
        o.append('<circle cx="196" cy="-140" r="46" fill="url(#hglow)"/>')
    o.append(f'<ellipse cx="192" cy="-140" rx="11" ry="15" fill="{"#fff6b0" if powered else "#6a6a78"}" stroke="{OL}" stroke-width="4"/>')
    # steering column + wheel
    o.append(f'<path d="M150 -176 L106 -222" stroke="{OL}" stroke-width="18" stroke-linecap="round"/><path d="M150 -176 L106 -222" stroke="#5a5f6e" stroke-width="9" stroke-linecap="round"/>'
             f'<g transform="translate(100 -228) rotate(-18)"><ellipse rx="12" ry="40" fill="none" stroke="{OL}" stroke-width="15"/><ellipse rx="12" ry="40" fill="none" stroke="#34384a" stroke-width="8"/>'
             f'<circle r="8" fill="#e8453a" stroke="{OL}" stroke-width="3"/></g>')
    if not powered and not broken:
        o.append(f'<path d="{tub}" fill="#140c22" opacity="0.3"/><rect x="-224" y="-88" width="448" height="54" rx="26" fill="#140c22" opacity="0.25"/>')
    if broken:
        # X tape across the side + cobweb on the rear corner
        o.append(f'<path d="M-150 -170 L60 -92 M60 -170 L-150 -92" stroke="{OL}" stroke-width="24" stroke-linecap="round"/>'
                 f'<path d="M-150 -170 L60 -92 M60 -170 L-150 -92" stroke="#ffd23a" stroke-width="15" stroke-linecap="round"/>'
                 '<path d="M-150 -170 L60 -92 M60 -170 L-150 -92" stroke="#2b2238" stroke-width="15" stroke-dasharray="12 12" opacity="0.8"/>'
                 '<g stroke="#e8e8f0" stroke-width="2" fill="none" opacity="0.75"><path d="M-202 -150 L-160 -178 M-202 -150 L-170 -150 M-202 -150 L-182 -126"/>'
                 '<path d="M-192 -156 Q -184 -162 -176 -170 M-194 -146 Q -184 -150 -176 -150 M-196 -138 Q -188 -138 -184 -130"/></g>')
    return "".join(o)


def pole_svg(a_deg, L, powered, t, spark_amt=0.0):
    """pole from base (local), a_deg + = lean toward front."""
    a = math.radians(a_deg)
    bx, by = POLE_BX, POLE_BY
    tx, ty = bx + L * math.sin(a), by - L * math.cos(a)
    o = [f'<path d="M{bx-10} {by+30} q20 -6 0 -10 q-20 -4 0 -10 q20 -4 0 -10" fill="none" stroke="{OL}" stroke-width="7"/>',
         f'<line x1="{bx}" y1="{by}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="{OL}" stroke-width="16" stroke-linecap="round"/>',
         f'<line x1="{bx}" y1="{by}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#c6ccd8" stroke-width="8" stroke-linecap="round"/>',
         f'<g transform="translate({tx:.1f} {ty:.1f}) rotate({a_deg:.1f})"><rect x="-26" y="-8" width="52" height="14" rx="5" fill="#8a909e" stroke="{OL}" stroke-width="4"/></g>']
    if powered and spark_amt > 0:
        k = int(t * 30)
        r = random.Random(k)
        o.append(f'<circle cx="{tx:.1f}" cy="{ty-8:.1f}" r="{38+20*spark_amt:.0f}" fill="url(#sparkglow)" opacity="{min(1,0.5+0.5*spark_amt):.2f}"/>')
        for j in range(3 + int(4 * spark_amt)):
            aa = r.uniform(0, math.pi)
            ll = r.uniform(16, 40) * (0.6 + spark_amt)
            o.append(f'<line x1="{tx:.1f}" y1="{ty-8:.1f}" x2="{tx+math.cos(aa)*ll:.1f}" y2="{ty-8+math.sin(aa)*ll:.1f}" stroke="#eaf8ff" stroke-width="4" stroke-linecap="round"/>')
    return "".join(o)


def broken_pole_svg(t, snapped=False):
    bx, by = POLE_BX, POLE_BY
    o = [f'<path d="M{bx-10} {by+30} q20 -6 0 -10 q-20 -4 0 -10 q20 -4 0 -10" fill="none" stroke="{OL}" stroke-width="7"/>']
    if not snapped:
        sw = 3 * math.sin(t * 1.7)
        d = f"M{bx} {by} L{bx} {by-200} Q {bx+6} {by-300} {bx+90} {by-290} Q {bx+150+sw} {by-280} {bx+160+sw} {by-250}"
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#9aa0ae" stroke-width="8" stroke-linecap="round"/>')
        o.append(f'<rect x="{bx-12}" y="{by-236}" width="24" height="30" rx="4" fill="#d8d2c4" stroke="{OL}" stroke-width="3"/>'
                 f'<g transform="translate({bx+160+sw:.1f} {by-246}) rotate(96)"><rect x="-22" y="-7" width="44" height="13" rx="5" fill="#6a6f7e" stroke="{OL}" stroke-width="4"/></g>')
    else:
        d = f"M{bx} {by} L{bx} {by-200}"
        o.append(f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#9aa0ae" stroke-width="8" stroke-linecap="round"/>'
                 f'<path d="M{bx-8} {by-200} l5 -12 l6 9 l5 -10 l4 12" fill="none" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    return "".join(o)


def place(svg, x, y, sx, sy=1.0, rot=0.0):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.2f}) scale({sx:.3f} {sy:.3f})">{svg}</g>'


def to_world(cs, lx, ly):
    """car-local point -> world (ignores pitch)."""
    return cs["x"] + cs["sx"] * lx, GROUND + cs["bob"] + ly * cs["sy"]


# ================================================================ motion helpers
def osc(t, t0, amp, f=5.0, decay=6.0):
    if t < t0:
        return 0.0
    k = t - t0
    return amp * math.sin(2 * math.pi * f * k) * math.exp(-decay * k)


def bump(t, t0, amp, d=0.25):
    """single smooth 0->amp->0 pulse."""
    if t0 <= t < t0 + d:
        return amp * math.sin(math.pi * (t - t0) / d)
    return 0.0


def turn_sx(p, a, b):
    """squash-turn from direction a to b (each +1/-1)."""
    if a == b:
        return float(a)
    v = a * math.cos(math.pi * eio(p))
    if abs(v) < 0.06:
        v = math.copysign(0.06, a if p < 0.5 else b)
    return v


# ================================================================ cars
def car_x(t):
    if t < T_GO:
        return CX0
    if t < T_GRAB:
        return lerp(CX0, 720, eio(seg(t, T_GO, T_GRAB)) * 0.6 + 0.4 * seg(t, T_GO, T_GRAB))
    if t < T_FWD1:
        return lerp(720, 735, seg(t, T_GRAB, T_FWD1))
    if t < T_REV:
        return lerp(735, 830, eio(seg(t, T_FWD1, T_REV)))
    if t < T_FWD2:
        return lerp(830, 615, eio(seg(t, T_REV, T_FWD2)))
    if t < T_BRAKE:
        return lerp(615, 840, seg(t, T_FWD2, T_BRAKE) ** 1.5)
    if t < T_GTURN0:
        return lerp(840, 852, eout(seg(t, T_BRAKE, T_BRAKE + 0.14)))
    if t < 5.6:
        return 852
    if t < T_GDRV1:
        return lerp(852, 700, eio(seg(t, 5.6, T_GDRV1)))
    if t < T_HIT:
        return 700
    if t < T_FLOOR:
        return lerp(700, 640, eout(seg(t, T_HIT, T_HIT + 0.25)))
    if t < T_RAM:
        return lerp(640, 716, seg(t, T_FLOOR, T_RAM) ** 1.6)
    if t < T_DON0:
        return lerp(716, 790, eout(seg(t, T_RAM, T_PUSH1)))
    if t < T_DON1:
        return 790 + 18 * math.sin(math.pi * 2 * seg(t, T_DON0, T_DON1))
    return lerp(790, 850, eio(seg(t, T_NDRV0, T_NDRV1)))


def car_dir(t):
    if t < T_GTURN0:
        return 1.0
    if t < T_GTURN1:
        return turn_sx(seg(t, T_GTURN0, T_GTURN1), 1, -1)
    if t < T_GTURN2A:
        return -1.0
    if t < T_GTURN2B:
        return turn_sx(seg(t, T_GTURN2A, T_GTURN2B), -1, 1)
    if T_DON0 <= t < T_DON1:
        m = (T_DON0 + T_DON1) / 2
        if t < m:
            return turn_sx(seg(t, T_DON0, m), 1, -1)
        return turn_sx(seg(t, m, T_DON1), -1, 1)
    return 1.0


def powered(t):
    return not (T_OFF <= t < T_ON)


def car_state(t):
    x = car_x(t)
    v = (car_x(t + 0.01) - car_x(t - 0.01)) / 0.02
    sx = car_dir(t)
    sgn = 1 if sx >= 0 else -1
    bob = (osc(t, T_GSEAT, 16, 4.5, 6) + osc(t, T_BRAKE, 8, 4, 6) + osc(t, T_HIT, 9, 5, 7) + osc(t, T_RAM, 10, 5, 7)
           + osc(t, T_ST1, 8, 6, 9) + osc(t, T_ST2, 10, 6, 9) + osc(t, T_REL, -8, 5, 8) + osc(t, T_NJUMP1, 12, 5, 7)
           + osc(t, T_GO, -4, 4, 6))
    if powered(t) and abs(v) > 20:
        bob += 1.6 * math.sin(t * 61) * min(1, abs(v) / 300)
    pitch = (osc(t, T_GO, -4, 2.5, 4) + osc(t, T_FWD1, -3, 2.5, 4) + osc(t, T_REV, 4, 2.5, 4) + osc(t, T_FWD2, -5, 2.5, 4)
             + osc(t, T_BRAKE, 9, 2.2, 4) + osc(t, 5.6, -3, 2.5, 4) + osc(t, T_HIT, -6, 3, 5) + osc(t, T_FLOOR, -5, 2.5, 4)
             + osc(t, T_RAM, 7, 3, 5) + osc(t, T_ST2, 3, 4, 7) + osc(t, T_NDRV0, -3, 2.5, 4) + osc(t, T_GSEAT, 3, 3, 6))
    rot = pitch * sgn
    # pole
    fwd_v = v * sgn
    lean = -max(-14, min(14, fwd_v * 0.03))
    connected = True
    if t < T_PULL0:
        a = lean
    elif t < T_PULL1:
        a = lerp(lean, -62, eout(seg(t, T_PULL0, T_PULL1)))
    elif t < T_TUG0:
        a = -62
    elif t < T_REL:
        a = -62 + 10 * math.sin(2 * math.pi * 1.7 * (t - T_TUG0)) * seg(t, T_TUG0, T_TUG0 + 0.3)
        a += 6 * seg(t, T_REL - 0.3, T_REL)
    elif t < T_ON:
        a = lerp(-56, 0, eout(seg(t, T_REL, T_ON)))
    else:
        a = lean + 7 * math.sin(2 * math.pi * 6 * (t - T_ON)) * math.exp(-6 * (t - T_ON))
    if T_PULL0 + 0.05 <= t < T_ON:
        connected = False
    L = L0 / math.cos(math.radians(a)) if connected else L0 / math.cos(math.radians(lean if t < T_PULL0 else 0))
    if not connected:
        L = L0 * 1.02
    spark = 0.25 + min(1.0, abs(v) / 380) if connected and powered(t) else 0.0
    if T_ON <= t < T_ON + 0.3:
        spark = 1.6
    return dict(x=x, v=v, sx=sx, sy=1.0, bob=bob, rot=rot, pole=a, L=L, connected=connected, spark=spark, pw=powered(t))


def bcar_x(t):
    if t < T_ROW0:
        return BX
    if t < T_HIT:
        return lerp(BX, 1144, seg(t, T_ROW0, T_HIT) ** 1.8)
    if t < T_RAM:
        return lerp(1144, 1160, eout(seg(t, T_HIT, T_HIT + 0.2)))
    if t < T_WALL:
        return lerp(1160, BX + 6, seg(t, T_RAM, T_WALL) ** 0.85)
    return lerp(BX + 6, BX, eout(seg(t, T_WALL, T_WALL + 0.2)))


def bcar_state(t):
    x = bcar_x(t)
    bob = (osc(t, T_NFLY1, 16, 4.5, 6) + osc(t, T_NSTOMP, 7, 6, 9) + osc(t, T_HIT, 8, 5, 7) + osc(t, T_RAM, 9, 5, 7)
           + osc(t, T_WALL, 12, 5, 6) + osc(t, T_CORK, -10, 4, 7) + osc(t, T_UPSIDE, 12, 5, 7) + osc(t, T_FLIP, 6, 6, 8)
           + osc(t, T_HOPOUT0, -6, 5, 8) + osc(t, T_GIN, 18, 4.5, 6) + osc(t, T_GST1, 7, 6, 9) + osc(t, T_GST2, 9, 6, 9)
           + osc(t, T_GST3, 14, 6, 8) + osc(t, T_BONK2, 4, 6, 9))
    if T_ROW0 <= t < T_HIT:
        bob += 2 * math.sin(t * 40) * seg(t, T_ROW0, T_HIT)
    pitch = osc(t, T_WALL, -8, 3, 5) + osc(t, T_HIT, 5, 3, 5) + osc(t, T_RAM, -6, 3, 5) + osc(t, T_GST3, 4, 4, 7) + osc(t, T_NFLY1, -4, 3, 6)
    sq = bump(t, T_WALL, 1.0, 0.18)
    return dict(x=x, v=0.0, sx=-1.0 * (1 - 0.1 * sq), sy=1 + 0.06 * sq, bob=bob, rot=-pitch, pw=False)


def to_world(cs, lx, ly):
    a = math.radians(cs["rot"])
    px, py = cs["sx"] * lx, cs["sy"] * ly
    return (cs["x"] + px * math.cos(a) - py * math.sin(a), GROUND + cs["bob"] + px * math.sin(a) + py * math.cos(a))


def pole_point(cs, d):
    a = math.radians(cs["pole"])
    return to_world(cs, POLE_BX + d * math.sin(a), POLE_BY - d * math.cos(a))


def pole_tip(cs):
    return pole_point(cs, cs["L"])


def draw_car(cs, t, mid_body, mid_hands, broken=False, snap=None):
    if not broken:
        col, dark, light = "#ef4a3c", "#b82a22", "#ff8a70"
        back = car_back(col, dark) + pole_svg(cs["pole"], cs["L"], cs["connected"] and cs["pw"], t, cs["spark"])
        front = car_front(col, dark, light, cs["pw"], t)
    else:
        col, dark, light = "#6f9ccc", "#4a6c96", "#9cc0e4"
        back = car_back(col, dark, True) + broken_pole_svg(t, snapped=snap is not None)
        front = car_front(col, dark, light, False, t, broken=True)
    o = [shadow(cs["x"], GROUND - 4, 240, 1.0)]
    o.append(place(back, cs["x"], GROUND + cs["bob"], cs["sx"], cs["sy"], cs["rot"]))
    o.append(mid_body)
    o.append(place(front, cs["x"], GROUND + cs["bob"], cs["sx"], cs["sy"], cs["rot"]))
    if snap is not None:
        o.append(place(snap, cs["x"], GROUND + cs["bob"], cs["sx"], cs["sy"], cs["rot"]))
    o.append(mid_hands)
    return "".join(o)


def snapped_piece(t):
    """the droopy upper part of the broken pole, in car-local coords, falling onto the driver's head."""
    if t < T_SNAP:
        return None
    bx, by = POLE_BX, POLE_BY
    p = seg(t, T_SNAP, T_BONK2)
    dy = 78 * ein(p) if t < T_BONK2 else 78 - 10 * abs(math.sin(math.pi * seg(t, T_BONK2, T_BONK2 + 0.25))) * (1 if t < T_BONK2 + 0.25 else 0)
    rot = 0 if t < T_BONK2 else 6 * math.sin(math.pi * seg(t, T_BONK2, T_BONK2 + 0.4)) * (1 - seg(t, T_BONK2, T_BONK2 + 0.4))
    d = f"M{bx} {by-200} Q {bx+6} {by-300} {bx+90} {by-290} Q {bx+150} {by-280} {bx+160} {by-250}"
    return (f'<g transform="translate(0 {dy:.1f}) rotate({rot:.1f} {bx+160} {by-250})">'
            f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="16" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#9aa0ae" stroke-width="8" stroke-linecap="round"/>'
            f'<rect x="{bx-12}" y="{by-236}" width="24" height="30" rx="4" fill="#d8d2c4" stroke="{OL}" stroke-width="3" transform="translate(0 -6)"/>'
            f'<g transform="translate({bx+160} {by-246}) rotate(96)"><rect x="-22" y="-7" width="44" height="13" rx="5" fill="#6a6f7e" stroke="{OL}" stroke-width="4"/></g></g>')


# ================================================================ extra Nibbo faces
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


# ================================================================ character states
def base_g():
    return dict(x=0.0, y=0.0, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), red=0.0, steam=0.0,
                stars=False, hands=None, behind=False, layer="free")


def base_n():
    return dict(x=0.0, y=0.0, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0), stars=False, hands=None,
                behind=False, layer="free", hvis=True)


def wheel_hands(cs, jig=0.0):
    return [to_world(cs, WHEEL_H[0][0] + jig, WHEEL_H[0][1]), to_world(cs, WHEEL_H[1][0] - jig, WHEEL_H[1][1])]


def rest_hands(x, y, k=1.0, r=GR):
    return [(x - r * 0.98 * k, y + r * 0.45), (x + r * 0.98 * k, y + r * 0.45)]


def flail(x, y, t, r=GR):
    return [(x - r * 1.1 + 14 * math.sin(t * 31), y - r * 0.5 + 18 * math.cos(t * 27)),
            (x + r * 1.1 + 14 * math.cos(t * 29), y - r * 0.6 + 18 * math.sin(t * 33))]


def g_state(t, cs, bs):
    s = base_g()
    if t < T_LEAP:
        p = seg(t, 0, T_LEAP)
        x = lerp(880, 830, p)
        y = GY - 26 * abs(math.sin(math.pi * 2.5 * p))
        s.update(x=x, y=y, ex="angry", look=(-1, 0), rot=-6, hands=[(x - 100, y + 40 + 20 * math.sin(t * 30)), (x + 112, y + 50 - 20 * math.sin(t * 30))])
        return s
    if t < T_BONK:
        p = eout(seg(t, T_LEAP, T_BONK))
        x, y = arcp(p, (830, GY), (720, 1030), 140)
        s.update(x=x, y=y, ex="angry", look=(-1, -0.3), rot=-10 * p, hands=[(x - 130, y - 30), (x - 96, y + 50)])
        s["sx"], s["sy"] = (1.0, 1.0) if p > 0.2 else (0.9, 1.12)
        return s
    if t < T_GSEAT:
        p = seg(t, T_BONK, T_GSEAT)
        sx_, sy_ = to_world(cs, *G_SEAT)
        x, y = arcp(ein(p) * 0.7 + 0.3 * p, (720, 1030), (sx_, sy_), 40)
        s.update(x=x, y=y, face="ouch" if t < T_BONK + 0.18 else None, ex="shock", look=(0, -0.6), rot=-10 * (1 - p), hands=flail(x, y, t))
        s["stars"] = t < T_BONK + 0.3
        return s
    if t < T_REL:
        x, y = to_world(cs, *G_SEAT)
        s["layer"] = "car"
        s["hands"] = wheel_hands(cs)
        s["ex"], s["look"] = "smug", (1, 0)
        sx_, sy_ = squash(t, T_GSEAT, 0.3, 0.22)
        s["sx"], s["sy"] = sx_, sy_
        d = 1 if cs["sx"] >= 0 else -1
        if t < 1.18:
            s["ex"], s["look"] = "shock", (0, -0.4)
            s["hands"] = rest_hands(x, y - 30)
        elif t < T_GLARE0:
            s["ex"], s["look"] = "smug", (-1, 0)
            s["hands"] = rest_hands(x, y - 20)
        elif t < 1.88:
            s["ex"], s["look"] = "smug", (-1, 0.1)
            s["hands"] = rest_hands(x, y - 20)
        elif t < T_LOOKB:
            s["ex"], s["look"] = "smug", (1, 0)
        elif t < T_REV:
            s["ex"] = "suspicious" if t < 3.02 else "smug"
            s["look"] = (-1, 0.2)
            s["rot"] = -4
        elif t < T_FWD2:
            s["ex"], s["look"], s["red"] = "angry", (-1, 0.3), 0.15
            s["rot"] = 6
        elif t < T_BRAKE:
            s["ex"], s["look"], s["red"] = "angry", (1, 0), 0.2
            s["rot"] = -8
        elif t < T_DUCK0:
            s["ex"], s["look"] = "shock", (-1, -0.6)
            s["rot"] = 12 * math.sin(math.pi * seg(t, T_BRAKE, T_DUCK0))
        elif t < T_DUCK1:
            p = bump(t, T_DUCK0, 1.0, T_DUCK1 - T_DUCK0)
            y += 40 * p
            s["sx"], s["sy"] = 1 + 0.18 * p, 1 - 0.3 * p
            s["ex"], s["look"] = "shock", (0.4, -1)
        elif t < T_GTURN0:
            s["face"] = "laugh"
            s["look"] = (1, 0)
            y += 3 * math.sin(t * 30)
            s["hands"] = [(x + 70, y + 80), (x + 125, y + 30 + 8 * math.sin(t * 28))]
        elif t < 5.6:
            s["ex"] = "smug"
            s["look"] = (d, 0)
        elif t < T_GDRV1:
            s["ex"], s["look"] = "smug", (-1, 0)
        elif t < T_HIT:
            s["face"] = "content"
            p = eio(seg(t, T_GDRV1, T_GDRV1 + 0.35))
            hb = [(x - 116, y - 66), (x + 116, y - 66)]
            wh = wheel_hands(cs)
            s["hands"] = [(lerp(wh[i][0], hb[i][0], p), lerp(wh[i][1], hb[i][1], p)) for i in range(2)]
            s["behind"] = p > 0.6
        elif t < 8.0:
            k = t - T_HIT
            s["rot"] = -18 * math.sin(2 * math.pi * 4 * k) * math.exp(-6 * k)
            y -= 26 * math.sin(math.pi * min(1, k / 0.2))
            s["ex"], s["look"] = "shock", (0, -0.5)
            s["hands"] = flail(x, y, t)
        elif t < T_GSLOW:
            s["face"] = "flat"
            s["hands"] = rest_hands(x, y - 20)
        elif t < T_GTURN2A:
            p = eio(seg(t, T_GSLOW, T_GTURN2A))
            s["ex"] = "angry"
            s["look"] = (lerp(-1, 1, p), 0.1)
            s["red"] = 0.85 * p
            s["steam"] = seg(t, 8.45, 8.7)
            s["hands"] = rest_hands(x, y - 20)
        elif t < T_PUSH1:
            s["ex"], s["look"], s["red"], s["steam"] = "angry", (1, 0), 0.85, 1.0
            if t >= T_FLOOR:
                s["rot"] = -8
        elif t < T_OFF:
            s["face"] = "laugh"
            s["red"] = 0.85 * (1 - seg(t, T_PUSH1, 9.95))
            s["steam"] = 1 - seg(t, T_PUSH1, 9.8)
            y += 4 * math.sin(t * 30)
            s["rot"] = 3 * math.sin(t * 15)
            s["hands"] = [(x - 80 + 6 * math.sin(t * 30), y + 86), (x + 84 - 6 * math.sin(t * 30), y + 86)]
        elif t < T_ST1:
            s["face"] = "flat"
        elif t < T_QUES:
            s["ex"], s["look"] = "angry", (1, 0.4)
            q = squash(t, T_ST1, 0.2, 0.2) if t < T_ST2 else squash(t, T_ST2, 0.22, 0.26)
            s["sx"], s["sy"] = q
            s["hands"] = wheel_hands(cs, 8 * math.sin(t * 50))
        elif t < T_LOOKB2:
            s["ex"], s["look"] = "suspicious", (0.3, -0.5)
        elif t < T_TUG0:
            s["ex"] = "suspicious" if t < 14.15 else "angry"
            s["look"] = (-1, 0)
            s["red"] = 0.5 * seg(t, 14.1, T_TUG0)
            s["hands"] = rest_hands(x, y - 20)
        else:
            p = eout(seg(t, T_TUG0, T_TUG0 + 0.2))
            x += -56 * p
            y += -36 * p
            s["rot"] = -20 * p
            s["ex"], s["look"], s["red"] = "angry", (-1, 0.1), 0.5
            if int((t - T_TUG0) * 3.4) % 2 == 1:
                s["face"] = "ouch"
            s["hands"] = [pole_point(cs, 40), pole_point(cs, 92)]
            s["sx"], s["sy"] = 1 + 0.05 * math.sin(t * 20), 1 - 0.05 * math.sin(t * 20)
        s["x"], s["y"] = x, y
        return s
    if t < T_GIN:
        p = seg(t, T_REL, T_GIN)
        st = car_state(T_REL - 1e-3)
        x0, y0 = to_world(st, *G_SEAT)
        x0, y0 = x0 - 56, y0 - 36
        bst = bcar_state(T_GIN)
        x1, y1 = to_world(bst, *G_SEAT)
        x, y = arcp(eio(p) * 0.5 + 0.5 * p, (x0, y0), (x1, y1), 190)
        s.update(x=x, y=y, rot=-20 + 380 * eio(p), ex="shock", look=(0, -0.3), hands=flail(x, y, t))
        if p > 0.85:
            s["layer"] = "bcar"
        return s
    # in the broken car
    x, y = to_world(bs, *G_SEAT)
    s["layer"] = "bcar"
    s["hands"] = wheel_hands(bs)
    sx_, sy_ = squash(t, T_GIN, 0.32, 0.24)
    s["sx"], s["sy"] = sx_, sy_
    if t < 16.3:
        s["face"] = "dizzy"
        s["hands"] = rest_hands(x, y - 20)
    elif t < T_GSMUG:
        s["face"] = "flat"
        s["hands"] = rest_hands(x, y - 20)
    elif t < T_GST1:
        s["ex"], s["look"] = "smug", (-1, 0)
    elif t < T_GST3:
        s["ex"], s["look"] = ("suspicious", (-0.4, 0.5)) if t < T_GST2 else ("angry", (-0.5, 0.5))
        q = squash(t, T_GST1, 0.2, 0.2) if t < T_GST2 else squash(t, T_GST2, 0.2, 0.24)
        s["sx"], s["sy"] = q
        s["red"] = 0.3 * seg(t, T_GST2, T_GST3)
        s["hands"] = wheel_hands(bs, 8 * math.sin(t * 50))
    elif t < T_BONK2:
        s["ex"], s["look"], s["red"] = "angry", (0, 0.6), 0.6
        k = bump(t, T_GST3, 1.0, 0.16)
        y -= 30 * k
        s["sx"], s["sy"] = 1 + 0.12 * k, 1 - 0.12 * k
        s["hands"] = wheel_hands(bs, 10 * math.sin(t * 50))
    elif t < 17.55:
        s["face"] = "ouch"
        k = bump(t, T_BONK2, 1.0, 0.2)
        s["sx"], s["sy"] = 1 + 0.16 * k, 1 - 0.2 * k
        y += 16 * k
        s["red"] = 0.4 * (1 - seg(t, T_BONK2, 17.55))
        s["hands"] = rest_hands(x, y - 30)
    else:
        s["face"] = "flatup" if t >= 18.4 else "dizzy"
        s["stars"] = t < 18.5
        s["look"] = (-1, 0)
        s["hands"] = rest_hands(x, y - 20)
    s["x"], s["y"] = x, y
    return s


def n_hold(cs):
    rx, ry = to_world(cs, -226, -60)
    return rx, ry


def n_state(t, cs, bs):
    s = base_n()
    if t < T_LEAP:
        p = seg(t, 0, T_LEAP)
        x = lerp(320, 380, p)
        y = NY - 26 * abs(math.sin(math.pi * 2.5 * p))
        s.update(x=x, y=y, face="frown", look=(1, 0), rot=6, hands=[(x - 100, y + 40 - 18 * math.sin(t * 30)), (x + 96, y + 40 + 18 * math.sin(t * 30))])
        return s
    if t < T_BONK:
        p = eout(seg(t, T_LEAP, T_BONK))
        x, y = arcp(p, (380, NY), (488, 1040), 140)
        s.update(x=x, y=y, face="frown", look=(1, -0.3), rot=10 * p, hands=[(x + 118, y - 20), (x + 92, y + 46)])
        return s
    if t < T_NLAND:
        p = seg(t, T_BONK, T_NLAND)
        x, y = arcp(p, (488, 1040), (250, NY), 150)
        s.update(x=x, y=y, face="dizzy", rot=-360 * eio(p), hands=flail(x, y, t, NR))
        return s
    if t < T_NRUN:
        x, y = 250, NY
        s.update(x=x, y=y, hands=rest_hands(x, y, 1, NR))
        s["sx"], s["sy"] = squash(t, T_NLAND, 0.3, 0.25)
        if t < T_GLARE0:
            s["face"] = "dizzy"
        elif t < T_GO:
            s["face"], s["look"] = "frown", (1, 0)
        else:
            s["ex"] = "wow"
            s["hands"] = [(x - 100, y - 40), (x + 100, y - 40)]
        return s
    if t < T_DIVE:
        p = seg(t, T_NRUN, T_DIVE)
        x = lerp(250, 320, p)
        y = NY - 22 * abs(math.sin(math.pi * 2 * p))
        s.update(x=x, y=y, face="frown", look=(1, 0), rot=8, hands=[(x - 96, y + 30 - 16 * math.sin(t * 34)), (x + 96, y + 30 + 16 * math.sin(t * 34))])
        return s
    if t < T_GRAB:
        p = seg(t, T_DIVE, T_GRAB)
        hx, hy = n_hold(car_state(T_GRAB))
        x, y = arcp(eio(p), (320, NY), (hx - 92, GROUND - 96), 60)
        s.update(x=x, y=y, face="frown", look=(1, 0), rot=lerp(8, 30, p), hands=[(x + 110, y - 6), (x + 104, y + 30)])
        return s
    if t < T_BRAKE:
        hx, hy = n_hold(cs)
        if T_REV <= t < T_FWD2:
            x = hx - 76
            y = GROUND - 104
            s.update(x=x, y=y, sx=0.74, sy=1.16, face="splat", rot=0)
        else:
            x = hx - 94
            y = GROUND - 92 - 6 * abs(math.sin(t * 26))
            s.update(x=x, y=y, sx=1.08, sy=0.9, face="strain", rot=-16 - 6 * math.sin(t * 19))
        s["hands"] = [(hx + 4, hy - 10), (hx + 4, hy + 16)]
        return s
    if t < T_NFLY1:
        p = seg(t, T_BRAKE, T_NFLY1)
        st = car_state(T_BRAKE - 1e-3)
        hx, hy = n_hold(st)
        x1, y1 = to_world(bcar_state(T_NFLY1), *N_SEAT)
        x, y = arcp(p, (hx - 94, GROUND - 92), (x1, y1), 330)
        s.update(x=x, y=y, ex="wow", look=(1, -0.4), rot=540 * eio(p), hands=flail(x, y, t, NR))
        if p > 0.85:
            s["layer"] = "bcar"
        return s
    if t < T_HOPOUT0:
        x, y = to_world(bs, *N_SEAT)
        s["layer"] = "bcar"
        s["hands"] = wheel_hands(bs)
        s["sx"], s["sy"] = squash(t, T_NFLY1, 0.3, 0.24)
        if t < T_NREAL:
            s["face"] = "dizzy"
            s["stars"] = t < 5.55
            s["hands"] = rest_hands(x, y - 10, 1, NR)
        elif t < T_NSTOMP:
            s["ex"] = "wow" if t < 5.8 else "joy"
            s["look"] = (-1, 0.4)
        elif t < T_NLOOKUP:
            s["ex"] = "happy"
            s["look"] = (-1, 0.5)
            s["sx"], s["sy"] = squash(t, T_NSTOMP, 0.2, 0.22)
        elif t < T_ROW0:
            s["face"], s["look"] = "frown", (0.3, -1)
            s["hands"] = rest_hands(x, y - 10, 1, NR)
        elif t < T_HIT:
            ph = 2 * math.pi * (1.3 * (t - T_ROW0) + 0.6 * (t - T_ROW0) ** 2)
            s["face"], s["rot"] = "strain", -10
            x -= 14
            hs = []
            for k in range(2):
                f = ph + k * math.pi
                hs.append((x - 70 + 90 * math.cos(f), GROUND - 46 - 60 * max(0.0, math.sin(f))))
            s["hands"] = hs
        elif t < T_CHEER0:
            s["ex"], s["look"] = "wow", (-1, 0)
            s["sx"], s["sy"] = 1.12, 0.88
        elif t < T_CHEER1:
            s["ex"] = "joy"
            y -= 16 * abs(math.sin((t - T_CHEER0) * 14))
            s["hands"] = [(x - 100 + 10 * math.sin(t * 30), y - 120), (x + 100 - 10 * math.sin(t * 30), y - 120)]
        elif t < T_GULP:
            s["face"], s["look"] = "sly", (-1, 0)
        elif t < T_RAM:
            s["face"], s["look"] = "oops", (-1, 0)
            s["hands"] = wheel_hands(bs, 5 * math.sin(t * 60))
        elif t < T_CORK:
            s["ex"], s["look"] = "wow", (-1, -0.2)
            s["rot"] = -14
            s["sx"], s["sy"] = 1.1, 0.92
        elif t < T_UPSIDE:
            sxw, syw = to_world(bs, *N_SEAT)
            if t < T_CORKTOP:
                p = eout(seg(t, T_CORK, T_CORKTOP))
                y = lerp(syw, 990, p)
            else:
                p = ein(seg(t, T_CORKTOP, T_UPSIDE))
                y = lerp(990, to_world(bs, 0, -212)[1], p)
            s["layer"] = "free" if t < 10.2 else "bcar"
            s["rot"] = 180 * eio(seg(t, T_CORK, 10.25))
            s["ex"], s["look"] = "wow", (0, -0.6)
            s["hands"] = flail(x, y, t, NR)
            if t < T_CORK + 0.12:
                s["sx"], s["sy"] = 0.8, 1.25
        elif t < T_FLIP:
            x, y = to_world(bs, 0, -212)
            x += 8
            s["rot"] = 180 + 16 * math.sin((t - T_UPSIDE) * 13)
            s["ex"] = "wow"
            s["hands"] = [(x - 128 + 16 * math.sin(t * 26), y - 96 + 16 * math.cos(t * 31)), (x + 128 + 16 * math.cos(t * 24), y - 90 + 16 * math.sin(t * 29))]
            s["hvis"] = True
        elif t < T_SLY:
            p = seg(t, T_FLIP, T_FLIP + 0.18)
            s["rot"] = 180 + 180 * eout(p)
            s["face"] = "dizzy"
            s["stars"] = True
            s["sx"], s["sy"] = squash(t, T_FLIP + 0.18, 0.25, 0.22)
            s["hands"] = rest_hands(x, y - 10, 1, NR)
        else:
            s["face"], s["look"] = "sly", (-1, 0)
            s["hands"] = rest_hands(x, y - 10, 1, NR)
        s["x"], s["y"] = x, y
        return s
    if t < T_HOPOUT1:
        p = seg(t, T_HOPOUT0, T_HOPOUT1)
        x0, y0 = to_world(bcar_state(T_HOPOUT0), *N_SEAT)
        x, y = arcp(p, (x0, y0), (1060, NY), 130)
        s.update(x=x, y=y, face="sly", look=(-1, 0), hands=[(x - 96, y - 30), (x + 96, y - 30)])
        return s
    if t < T_PULL0:
        p = seg(t, T_HOPOUT1, T_TIP1)
        x = lerp(1060, 452, eio(p))
        y = NY - 16 * abs(math.sin(math.pi * 7 * p))
        s.update(x=x, y=y, face="sly", look=(-1, 0), rot=-6 * math.sin(math.pi * 7 * p),
                 hands=[(x - 82, y - 46 - 8 * math.sin(t * 22)), (x + 70, y - 66 + 8 * math.sin(t * 22))])
        s["sx"], s["sy"] = 1.0, 1.0 - 0.06 * abs(math.sin(math.pi * 7 * p))
        return s
    if t < T_NJUMP0:
        x, y = 452, NY
        hands = [pole_point(cs, 250), pole_point(cs, 205)]
        if t < T_PULL1:
            s["face"] = "strain"
            s["sy"] = 1.06
        elif t < T_WHISTLE:
            s["face"], s["look"] = "sly", (1, -0.3)
        elif t < T_TUG0:
            s["face"], s["look"] = "blow", (-1, -0.6)
        elif t < T_REL:
            s["face"] = "strain"
            x += -10 * math.sin(2 * math.pi * 1.7 * (t - T_TUG0))
            s["rot"] = -8
            s["sx"], s["sy"] = 0.96, 1.06
        else:
            s["face"] = None
            s["ex"] = "joy"
            hands = [(x - 100, y - 70), (x + 100, y - 70)]
        if t < T_REL:
            s["hands"] = hands
        else:
            s["hands"] = hands
        s.update(x=x, y=y)
        return s
    if t < T_NJUMP1:
        p = seg(t, T_NJUMP0, T_NJUMP1)
        x1, y1 = to_world(car_state(T_NJUMP1), *N_SEAT)
        x, y = arcp(p, (452, NY), (x1, y1), 200)
        s.update(x=x, y=y, ex="joy", rot=200 * eio(p) if False else 0, hands=[(x - 100, y - 80), (x + 100, y - 80)])
        if p > 0.85:
            s["layer"] = "car"
        return s
    x, y = to_world(cs, *N_SEAT)
    s["layer"] = "car"
    d = 1 if cs["sx"] >= 0 else -1
    s["hands"] = wheel_hands(cs)
    s["sx"], s["sy"] = squash(t, T_NJUMP1, 0.3, 0.24)
    s["look"] = (d, 0)
    if t < T_DON0:
        s["face"] = "grin" if t > 16.0 else None
        s["ex"] = "joy"
    elif t < T_NDRV1:
        s["ex"] = "joy"
        y -= 6 * abs(math.sin(t * 12))
    elif t < T_WAVE:
        s["ex"] = "happy"
        if T_HONK1 - 0.05 <= t < T_HONK2 + 0.15:
            hub = to_world(cs, 100, -228)
            s["hands"] = [hub, wheel_hands(cs)[1]]
    else:
        s["face"] = "wink" if t >= T_WINK else "grin"
        s["look"] = (1, 0)
        wv = math.sin((t - T_WAVE) * 16)
        s["hands"] = [wheel_hands(cs)[1], (x - 120 + 16 * wv, y - 110)]
    s["x"], s["y"] = x, y
    return s


# ================================================================ character drawing
def draw_g(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    body, hands = [], []
    if g["layer"] == "free" and y > GY - 160:
        body.append(shadow(x, GROUND - 4, 120 * (1 - (GY - y) / 400), 1.0))
    hs = g["hands"] or rest_hands(x, y)
    arms = arms_only(x, y, GR, hs, INK, 12)
    hh = hand(hs[0][0], hs[0][1], GFILL, 16) + hand(hs[1][0], hs[1][1], GFILL, 16)
    if g["behind"]:
        body.append(arms + hh)
    ex = g["ex"] if g["face"] is None else "none"
    body.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, g["steam"], t))
    if g["face"]:
        body.append(g_face2(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    if g["stars"]:
        body.append(stars_ring(x, y - 128, t, 84))
    if not g["behind"]:
        hands.append(arms + hh)
    return "".join(body), "".join(hands)


def draw_n(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    body, hands = [], []
    if n["layer"] == "free" and y > NY - 160:
        body.append(shadow(x, GROUND - 4, 100 * (1 - (NY - y) / 400), 1.0))
    hs = n["hands"] or rest_hands(x, y, 1, NR)
    ex = n["ex"] if n["face"] is None else "none"
    body.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        body.append(n_face3(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["stars"]:
        body.append(stars_ring(x, y - 118, t, 76))
    hands.append(arms_only(x, y, NR, hs, NS, 9) + hand(hs[0][0], hs[0][1], NB, 13) + hand(hs[1][0], hs[1][1], NB, 13))
    return "".join(body), "".join(hands)


# ================================================================ camera
CK = [(0.0, (620, 1250, 1.30)), (0.7, (610, 1236, 1.33)), (1.2, (520, 1262, 1.38)), (1.9, (520, 1270, 1.40)),
      (2.75, (600, 1272, 1.36)), (3.4, (700, 1272, 1.38)), (3.75, (640, 1272, 1.40)), (4.2, (780, 1262, 1.33)),
      (4.9, (1010, 1250, 1.30)), (5.5, (1080, 1270, 1.44)), (6.3, (1040, 1270, 1.38)), (6.9, (985, 1270, 1.30)),
      (7.7, (945, 1270, 1.28)), (8.15, (950, 1266, 1.30)), (8.55, (850, 1258, 1.44)), (8.95, (870, 1258, 1.38)), (9.3, (930, 1262, 1.29)),
      (9.6, (1090, 1236, 1.28)), (10.4, (1150, 1262, 1.42)), (11.45, (1110, 1270, 1.42)), (12.1, (960, 1270, 1.32)),
      (12.85, (650, 1272, 1.36)), (13.6, (690, 1258, 1.46)), (14.4, (660, 1258, 1.40)), (15.25, (760, 1250, 1.34)),
      (16.1, (1040, 1258, 1.30)), (16.6, (1130, 1268, 1.42)), (17.4, (1150, 1266, 1.44)), (18.0, (1090, 1262, 1.32)),
      (DUR, (1055, 1262, 1.33))]
SHAKES = [(T_BONK, 8, 0.25), (T_GSEAT, 5, 0.2), (T_BRAKE, 8, 0.25), (T_NFLY1, 6, 0.2), (T_HIT, 11, 0.3), (T_RAM, 14, 0.35),
          (T_WALL, 16, 0.4), (T_UPSIDE, 6, 0.2), (T_OFF, 3, 0.2), (T_ST2, 4, 0.15), (T_ON, 9, 0.25), (T_GIN, 8, 0.25),
          (T_GST3, 5, 0.15), (T_BONK2, 8, 0.25)]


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


# ================================================================ FX
def floor_sparks(x, y, t, amt, seed=0):
    if amt <= 0:
        return ""
    r = random.Random(int(t * 30) + seed)
    o = []
    for k in range(int(3 + 5 * amt)):
        a = math.radians(r.uniform(190, 260))
        ll = r.uniform(20, 60) * amt
        xx = x + r.uniform(-14, 14)
        o.append(f'<line x1="{xx:.1f}" y1="{y:.1f}" x2="{xx+math.cos(a)*ll:.1f}" y2="{y+math.sin(a)*ll:.1f}" stroke="#ffe27a" stroke-width="4" stroke-linecap="round"/>')
    return "".join(o)


def puffs(x, y, t, amt, dirx=-1, seed=0):
    if amt <= 0:
        return ""
    o = []
    for k in range(3):
        q = (t * 2.4 + k / 3 + seed * 0.17) % 1
        o.append(f'<circle cx="{x + dirx*q*90:.1f}" cy="{y - q*30:.1f}" r="{(10 + q*22):.1f}" fill="#e8e4f0" stroke="#a8a0c0" stroke-width="3" opacity="{amt*(1-q)*0.9:.2f}"/>')
    return "".join(o)


def notes(x, y, t, t0, t1):
    if not (t0 <= t < t1):
        return ""
    o = []
    for k in range(2):
        q = ((t - t0) * 1.6 + k * 0.5) % 1
        o.append(f'<text x="{x - 40 - 50*q + 10*math.sin(q*9):.1f}" y="{y - 60*q:.1f}" font-family="DejaVu Sans" font-size="{46+10*q:.0f}" '
                 f'fill="#7fd0ff" stroke="#ffffff" stroke-width="5" paint-order="stroke" opacity="{1-q:.2f}" text-anchor="middle">♪</text>')
    return "".join(o)


def horn_lines(x, y, p, d=1):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in (-1, 0, 1):
        a = math.radians(k * 28)
        l0, l1 = 20 + 40 * p, 50 + 60 * p
        o.append(f'<line x1="{x + d*l0*math.cos(a):.1f}" y1="{y + l0*math.sin(a):.1f}" x2="{x + d*l1*math.cos(a):.1f}" y2="{y + l1*math.sin(a):.1f}" '
                 f'stroke="#ffffff" stroke-width="8" stroke-linecap="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


def zap_burst(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    o = [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{60 + 120*p:.0f}" fill="url(#sparkglow)" opacity="{1-p:.2f}"/>']
    for k in range(8):
        a = math.radians(k * 45 + 10)
        pts = []
        for j in range(4):
            rr = (20 + j * 26) * (0.6 + p)
            pts.append(f"{x + rr*math.cos(a) + (9 if j % 2 else -9):.1f},{y + rr*math.sin(a):.1f}")
        o.append(f'<polyline points="{x:.1f},{y:.1f} {" ".join(pts)}" fill="none" stroke="#eaf8ff" stroke-width="5" stroke-linejoin="round" opacity="{1-p:.2f}"/>')
    return "".join(o)


# ================================================================ frame
def frame(t):
    ctx = Ctx()
    cs, bs = car_state(t), bcar_state(t)
    g, n = g_state(t, cs, bs), n_state(t, cs, bs)
    L = [STATIC_BACK, sky_stars(t), ferris(t), canopy(t), columns(), STATIC_FENCE, STATIC_FLOOR,
         end_wall(WL, -1, 0.0, t), end_wall(WR, 1, bump(t, T_WALL, 1.0, 0.3), t)]
    gb, gh = draw_g(ctx, g, t)
    nb, nh = draw_n(ctx, n, t)
    # broken car (+ whoever sits in it)
    mb = (nb if n["layer"] == "bcar" else "") + (gb if g["layer"] == "bcar" else "")
    mh = (nh if n["layer"] == "bcar" else "") + (gh if g["layer"] == "bcar" else "")
    L.append(draw_car(bs, t, mb, mh, broken=True, snap=snapped_piece(t)))
    # working car
    mb = (gb if g["layer"] == "car" else "") + (nb if n["layer"] == "car" else "")
    mh = (gh if g["layer"] == "car" else "") + (nh if n["layer"] == "car" else "")
    L.append(draw_car(cs, t, mb, mh))
    # free characters
    if n["layer"] == "free":
        L.append(nb + nh)
    if g["layer"] == "free":
        L.append(gb + gh)

    FX = []
    if t < 0.6:
        FX.append(glint(CX0 + 150, 1318, seg(t, 0.0, 0.55), 1.1))
        FX.append(speed_lines(n["x"] - 120, n["y"], 0, 0.8 * (1 - seg(t, 0.3, 0.5))))
        FX.append(speed_lines(g["x"] + 130, g["y"], 180, 0.8 * (1 - seg(t, 0.3, 0.5))))
    FX.append(impact(604, 1035, seg(t, T_BONK, T_BONK + 0.3)))
    FX.append(bolt(g["x"] - 90, g["y"] + 6, n["x"] + 70, n["y"] - 6, seg(t, T_GLARE0, T_GLARE1), t))
    if cs["pw"]:
        amt = min(1.0, abs(cs["v"]) / 380)
        bx, by = to_world(cs, -150, -6)
        FX.append(floor_sparks(bx, by, t, amt * 0.8, 1))
    if T_GRAB <= t < T_BRAKE and not (T_REV <= t < T_FWD2):
        FX.append(floor_sparks(n["x"] - 10, GROUND - 10, t, 0.9, 3))
        FX.append(puffs(n["x"] - 60, GROUND - 30, t, 0.9, -1))
    FX.append(impact(n["x"] + 100, GROUND - 60, seg(t, T_GRAB, T_GRAB + 0.22)))
    FX.append(impact(n_hold(cs)[0], GROUND - 70, seg(t, T_REV + 0.12, T_REV + 0.36)))
    fx_, fy_ = to_world(cs, 222, -60)
    FX.append(impact(fx_, fy_, seg(t, T_BRAKE, T_BRAKE + 0.25)))
    FX.append(floor_sparks(fx_, GROUND - 6, t, 1.0 - seg(t, T_BRAKE, T_BRAKE + 0.35), 5) if T_BRAKE <= t < T_BRAKE + 0.35 else "")
    FX.append(impact(1312, 1240, seg(t, T_NFLY1, T_NFLY1 + 0.25), "#ffffff"))
    FX.append(symbol(n["x"], n["y"] - NR - 70, "!", seg(t, T_NREAL, T_NREAL + 0.5), "#ffb020"))
    FX.append(symbol(n["x"] + 10, n["y"] - NR - 70, "?", seg(t, T_NSTOMP + 0.08, T_ROW0), "#ffb020"))
    if T_ROW0 <= t < T_HIT:
        FX.append(puffs(n["x"] + 60, GROUND - 24, t, 0.7 * seg(t, T_ROW0, T_ROW0 + 0.5), 1, 2))
    FX.append(impact(922, 1440, seg(t, T_HIT, T_HIT + 0.3)))
    FX.append(symbol(g["x"], g["y"] - GR - 50, "!", seg(t, T_HIT, T_HIT + 0.45), "#e8453a"))
    for k in range(3):
        FX.append(sweat(n["x"] + (52 if k % 2 else -60), n["y"] - 70, seg(t, T_GULP + k * 0.12, T_GULP + 0.4 + k * 0.12), 0.9))
    FX.append(impact(938, 1440, seg(t, T_RAM, T_RAM + 0.32)))
    FX.append(impact(WR - 10, 1420, seg(t, T_WALL, T_WALL + 0.35)))
    FX.append(dust(WR - 40, GROUND - 20, seg(t, T_WALL, T_WALL + 0.5), 0.9, "#e8e4f0", "#a8a0c0"))
    FX.append(impact(1312, 1240, seg(t, T_CORK, T_CORK + 0.25), "#fff6c8"))
    FX.append(impact(1312, 1250, seg(t, T_UPSIDE, T_UPSIDE + 0.22), "#ffffff"))
    FX.append(symbol(n["x"], n["y"] - NR - 70, "!", seg(t, T_IDEA, T_IDEA + 0.5), "#ffb020"))
    if T_PULL0 + 0.04 <= t < T_PULL0 + 0.4:
        tx, ty = pole_tip(car_state(T_PULL0 + 0.05))
        FX.append(spark(tx, MESH, seg(t, T_PULL0 + 0.04, T_PULL0 + 0.36)))
    FX.append(symbol(g["x"], g["y"] - GR - 60, "?", seg(t, T_QUES, T_QUES + 0.55), "#ffb020"))
    FX.append(notes(n["x"] - 40, n["y"] - 60, t, T_WHISTLE, T_TUG0))
    if T_TUG0 <= t < T_REL:
        for k in range(2):
            FX.append(sweat(g["x"] - 70 + k * 120, g["y"] - 90, seg(t, T_TUG0 + 0.2 + k * 0.3, T_TUG0 + 0.6 + k * 0.3), 0.9))
    if t >= T_REL - 0.01:
        tx, ty = pole_tip(car_state(T_ON + 0.01))
        FX.append(zap_burst(tx, MESH - 6, seg(t, T_ON, T_ON + 0.4)))
    FX.append(impact(1315, 1240, seg(t, T_GIN, T_GIN + 0.25), "#ffffff"))
    FX.append(symbol(g["x"], g["y"] - GR - 60, "?", seg(t, T_GST2 + 0.05, T_GST3), "#ffb020"))
    FX.append(impact(1312, 1112, seg(t, T_BONK2, T_BONK2 + 0.26)))
    hx, hy = to_world(cs, 226, -128)
    FX.append(horn_lines(hx, hy, seg(t, T_HONK1, T_HONK1 + 0.25)))
    FX.append(horn_lines(hx, hy, seg(t, T_HONK2, T_HONK2 + 0.25)))
    FX.append(star_twinkle(n["x"] + 70, n["y"] - 70, seg(t, T_WINK, T_WINK + 0.5)))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{COLCLIP}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Only 1 bumper car", "WHO DRIVES?"))


# ================================================================ sound
def build_sfx():
    # ambience: soft arena hum under everything while the car is powered
    for k in range(10):
        t0 = k * 1.9
        if t0 < DUR:
            sfx(t0, "bumper_hum", 0.22 if not (T_OFF <= t0 < T_ON) else 0.0, 1.0)
    sfx(0.0, "whoosh", 0.7, 1.1); sfx(0.02, "zoom", 0.5, 1.2)
    for k in range(4):
        sfx(0.04 + k * 0.1, "tiptoe", 0.5, 1.2 + 0.1 * (k % 2))
    sfx(0.0, "shine", 0.6, 1.3)
    sfx(T_LEAP, "hop", 0.7, 1.0); sfx(T_LEAP + 0.02, "hop", 0.6, 1.4)
    sfx(T_BONK, "bonk", 1.1, 1.0); sfx(T_BONK + 0.02, "bonk", 0.8, 1.35); sfx(T_BONK + 0.1, "tweet", 0.5, 1.3)
    sfx(T_GSEAT, "thud", 0.9, 0.9); sfx(T_GSEAT + 0.02, "squeak", 0.5, 0.8)
    sfx(T_NLAND, "plop", 0.7, 1.2)
    sfx(T_GLARE0, "zap", 0.7, 1.0); sfx(T_GLARE0 + 0.05, "suspense", 0.45, 1.2)
    sfx(T_GO - 0.08, "zap", 0.6, 1.3); sfx(T_GO, "power_up", 0.6, 1.0); sfx(T_GO + 0.05, "zoom", 0.5, 0.8)
    sfx(T_NRUN, "tiptoe", 0.5, 1.3); sfx(T_NRUN + 0.15, "tiptoe", 0.5, 1.4)
    sfx(T_DIVE, "whoosh", 0.6, 1.4)
    sfx(T_GRAB, "slap", 0.8, 1.2); sfx(T_GRAB + 0.03, "clank", 0.4, 1.3)
    sfx(T_GRAB + 0.1, "drag", 0.7, 1.0); sfx(T_GRAB + 0.4, "squeak_slide", 0.5, 1.1)
    sfx(T_LOOKB + 0.1, "laugh", 0.4, 0.9)
    sfx(T_FWD1, "zoom", 0.6, 0.9); sfx(T_FWD1 + 0.05, "drag", 0.6, 1.1)
    sfx(T_REV, "tire_screech", 0.5, 1.3); sfx(T_REV + 0.12, "splat", 0.9, 1.1); sfx(T_REV + 0.14, "rubber_bump", 0.6, 1.2)
    sfx(T_FWD2, "rev", 0.6, 1.2); sfx(T_FWD2 + 0.05, "zoom", 0.8, 1.0); sfx(T_FWD2 + 0.1, "drag", 0.7, 1.3)
    sfx(T_BRAKE, "tire_screech", 0.9, 1.0); sfx(T_BRAKE + 0.02, "rubber_bump", 0.5, 1.0)
    sfx(T_BRAKE + 0.05, "launch", 0.7, 1.2); sfx(T_BRAKE + 0.08, "yelp", 0.5, 1.7)
    sfx(T_DUCK0, "gasp", 0.5, 0.85); sfx(T_DUCK0 + 0.1, "whoosh", 0.7, 1.3)
    sfx(T_NFLY1, "plop", 0.9, 1.0); sfx(T_NFLY1 + 0.02, "thud", 0.6, 1.3); sfx(T_NFLY1 + 0.1, "creak", 0.4, 1.3)
    sfx(T_NFLY1 + 0.25, "tweet", 0.45, 1.4)
    sfx(4.75, "laugh", 0.7, 0.9)
    sfx(T_GTURN0, "squeak", 0.5, 0.8); sfx(T_GTURN0 + 0.05, "whoosh", 0.4, 1.1)
    sfx(T_NREAL, "ding", 0.8, 1.3)
    sfx(5.62, "zoom", 0.4, 0.8)
    sfx(T_NSTOMP, "click", 0.7, 1.0); sfx(T_NSTOMP + 0.15, "click", 0.6, 1.1); sfx(T_NSTOMP + 0.2, "error_beep", 0.35, 0.8)
    sfx(T_NLOOKUP, "creak", 0.4, 1.6)
    sfx(T_GDRV1 + 0.1, "yawn", 0.4, 1.0)
    for k in range(9):
        tt = T_ROW0 + 0.15 + k * (0.15 - 0.006 * k)
        if tt < T_HIT - 0.05:
            sfx(tt, "slap", 0.25 + 0.03 * k, 1.5 + 0.03 * k)
    sfx(T_ROW0 + 0.2, "drag", 0.5, 0.9); sfx(T_ROW0 + 0.7, "drag", 0.5, 1.1)
    sfx(T_HIT, "rubber_bump", 1.1, 1.0); sfx(T_HIT + 0.01, "bonk", 0.6, 1.1); sfx(T_HIT + 0.05, "gasp", 0.6, 0.8)
    sfx(T_CHEER0, "cheer", 0.6, 1.5)
    sfx(T_GSLOW, "grumble", 1.0, 1.0); sfx(8.45, "steam", 0.9, 1.0)
    sfx(T_GTURN2A, "squeak", 0.5, 0.8)
    sfx(T_GULP, "gulp", 0.9, 1.2)
    sfx(T_FLOOR - 0.1, "rev", 0.9, 0.9); sfx(T_FLOOR, "zap", 0.6, 1.0); sfx(T_FLOOR + 0.03, "zoom", 0.8, 0.8)
    sfx(T_RAM, "rubber_bump", 1.2, 0.85); sfx(T_RAM + 0.01, "metal_crash", 0.5, 1.2); sfx(T_RAM + 0.05, "yelp", 0.6, 1.6)
    sfx(T_WALL, "rubber_bump", 1.0, 0.7); sfx(T_WALL + 0.01, "thud", 1.0, 0.8); sfx(T_WALL + 0.02, "clank", 0.6, 1.0)
    sfx(T_CORK, "cork_pop", 1.0, 0.9); sfx(T_CORK + 0.02, "whoosh", 0.6, 1.5)
    sfx(T_CORKTOP - 0.05, "fall_whistle", 0.6, 1.3)
    sfx(T_UPSIDE, "plop", 0.9, 0.8); sfx(T_UPSIDE + 0.02, "squish", 0.6, 1.1)
    sfx(T_PUSH1 + 0.1, "laugh", 1.0, 0.85); sfx(10.9, "laugh", 0.9, 0.82); sfx(12.0, "laugh", 0.8, 0.88)
    sfx(T_FLIP, "pop", 0.7, 1.2); sfx(T_FLIP + 0.2, "tweet", 0.4, 1.5)
    sfx(T_IDEA, "ding", 0.9, 1.4)
    sfx(T_HOPOUT0, "hop", 0.6, 1.3)
    sfx(T_HOPOUT1 - 0.02, "sneak", 0.7, 1.0)
    for k in range(7):
        sfx(T_HOPOUT1 + 0.05 + k * 0.1, "tiptoe", 0.45, 1.1 + 0.1 * (k % 2))
    sfx(T_PULL0, "strain", 0.6, 1.3); sfx(T_PULL0 + 0.05, "zap", 0.8, 0.9); sfx(T_PULL0 + 0.06, "pop", 0.5, 1.4)
    sfx(T_OFF, "power_off", 1.0, 0.8)
    sfx(T_ST1, "click", 0.8, 0.9); sfx(T_ST1 + 0.02, "thud", 0.4, 1.4)
    sfx(T_ST2, "click", 0.9, 0.85); sfx(T_ST2 + 0.02, "thud", 0.5, 1.3)
    sfx(T_QUES, "blip_down", 0.5, 1.0)
    sfx(T_LOOKB2, "suspense", 0.5, 1.0)
    sfx(T_WHISTLE, "innocent_whistle", 0.9, 1.0)
    sfx(T_TUG0, "grumble", 0.7, 1.1)
    for k in range(5):
        sfx(T_TUG0 + 0.05 + k * 0.18, "strain", 0.5 + 0.06 * k, 1.0 + 0.1 * (k % 2))
        sfx(T_TUG0 + 0.12 + k * 0.18, "creak", 0.35, 1.1 + 0.1 * (k % 3))
    sfx(T_REL, "boing", 1.0, 0.9); sfx(T_REL + 0.02, "launch", 0.7, 1.1)
    sfx(T_ON, "zap", 1.0, 0.8); sfx(T_ON + 0.01, "power_up", 0.9, 1.0); sfx(T_ON + 0.03, "shock", 0.5, 1.2)
    sfx(T_REL + 0.08, "yelp", 0.7, 1.0); sfx(T_REL + 0.15, "whoosh", 0.7, 1.0)
    sfx(T_NJUMP0, "hop", 0.6, 1.4); sfx(T_NJUMP1, "plop", 0.7, 1.3); sfx(T_NJUMP1 + 0.05, "cheer", 0.5, 1.6)
    sfx(T_GIN, "thud", 1.0, 0.85); sfx(T_GIN + 0.02, "plop", 0.6, 0.8); sfx(T_GIN + 0.05, "creak", 0.5, 1.0)
    sfx(T_GSMUG, "innocent_whistle", 0.0, 1.0)
    sfx(T_GST1, "click", 0.7, 0.9); sfx(T_GST2, "click", 0.8, 0.85); sfx(T_GST2 + 0.15, "error_beep", 0.3, 0.7)
    sfx(T_GST3, "thud", 0.9, 0.9); sfx(T_GST3 + 0.01, "clank", 0.6, 0.8)
    sfx(T_SNAP, "snap", 0.9, 1.0)
    sfx(T_BONK2, "bonk", 1.1, 0.9); sfx(T_BONK2 + 0.02, "clank", 0.5, 1.2); sfx(T_BONK2 + 0.25, "tweet", 0.5, 1.3)
    sfx(T_DON0, "zoom", 0.7, 1.2); sfx(T_DON0 + 0.1, "tire_screech", 0.4, 1.4); sfx(T_DON0 + 0.4, "tire_screech", 0.35, 1.5)
    sfx(T_DON0 + 0.2, "cheer", 0.5, 1.7)
    sfx(T_NDRV0, "zoom", 0.5, 1.0)
    sfx(T_HONK1, "car_horn", 0.9, 1.25); sfx(T_HONK2, "car_horn", 0.9, 1.35)
    sfx(18.45, "deflate", 0.4, 1.0)
    sfx(T_WINK, "ding", 0.8, 1.45)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
