"""Grumpo & Nibbo — Episode 63: Only 1 Pillow (bedroom at night, 60 fps).

Night bedroom, front view: a wide double bed (carved wooden headboard, white sheet, starry blue quilt), moonlit
window, framed picture, wooden floor + rug. ONE fluffy pillow, TWO sleepy guys.
'1 thing, 2 people'. Structure E (one escalating chain joke): every grab is bigger than the last and every round
the pillow loses more feathers - on-screen counter PILLOW 100% -> 85% -> 60% -> 30% -> 0%.
Ending: the prize turns worthless (an empty, flat pillowcase).
  0. Both hop onto the bed and slap a hand on the pillow at once -> glare + tug of war, the seam rips (85%).
     Grumpo yanks it free (Nibbo back-rolls) and plops down on it, blissful.
  1. Nibbo tiptoes over and does the tablecloth trick: whips the pillow out from under Grumpo (60%),
     Grumpo drops flat (stars), Nibbo sits on it hugging it.
  2. Grumpo (red, steam) rips it away and WHUMPS Nibbo over the head (30%) - Nibbo spins like a top.
     Grumpo sits on it again, smug.
  3. Nibbo turns the mattress into a trampoline: bigger and bigger bounces until both of them are launched
     into the air; mid-air tug -> the pillow EXPLODES into a feather blizzard (0%).
  4. Feathers snow down, the empty case flutters down flat. Grumpo shakes it: ONE last feather floats out,
     both heads follow it down... it lands. Both flop back onto the flat case: CLONK, CLONK on the headboard.
Hook: "Bedtime, but there's" / "ONLY 1 PILLOW!"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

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






def n_face4(x, y, r, rot, sx, sy, kind, t=0.0, look=(0, 0)):
    if kind == "eyes":
        f = r / 48 * 1.05
        d = "#2a1a10"
        lx, ly = look
        return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">'
                f'<ellipse cx="{-14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/><ellipse cx="{14+lx*4:.1f}" cy="{-4+ly*3:.1f}" rx="6" ry="8" fill="{d}"/>'
                f'<circle cx="{-12+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/><circle cx="{16+lx*4:.1f}" cy="{-7+ly*3:.1f}" r="2.2" fill="#fff"/>'
                f'<path d="M-24 -18 l12 -5 M24 -18 l-12 -5" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
                f'<path d="M-6 15 q6 -4 12 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/></g>')
    return n_face3(x, y, r, rot, sx, sy, kind, t, look)


# ================================================================ EPISODE 63 — scene
W, H, FPS, DUR = 1080, 1920, 60, 17.3
EV = []

MY = 1440.0                     # mattress top (contact line)
FY = 1722.0                     # floor line
BX0, BX1 = 96.0, 994.0          # bed extent
GYs = MY - GR + 8
NYs = MY - NR + 8
PW = 250.0                      # pillow width
PCX = 545.0                     # pillow rest x

# ---------------------------------------------------------------- timeline
T_LAND = 0.32
T_SLAP = 0.55
T_GL0, T_GL1 = 0.68, 1.02
T_RIP1 = 1.72
T_SNAP = 1.86
T_GHOP0, T_GHOP1 = 2.02, 2.40
T_NIDEA = 2.95
T_TIP0, T_TIP1 = 3.18, 3.80
T_GRAB = 3.90
T_YANK = 4.05
T_GDROP = 4.20
T_NHOP0, T_NHOP1 = 4.25, 4.48
T_HEART = 4.62
T_GRED = 4.95
T_STOMP0, T_STOMP1 = 5.42, 5.88
T_WHIP0 = 5.95
T_WHIPTOP = 6.12
T_WHUMP = 6.32
T_SPIN1 = 7.30
T_GBACK0, T_GBACK1 = 6.52, 6.88
T_GSIT0, T_GSIT1 = 6.90, 7.20
T_NANG = 7.70
J1 = (7.95, 8.35, 170.0)
J2 = (8.35, 8.90, 300.0)
T_LAUNCH = 8.90
T_TOP = 9.32
T_BURST = 9.95
T_FALL1 = 10.45
T_CASE_LAND = 12.35
T_PICK0, T_PICK1 = 12.55, 12.95
T_SHAKE0, T_SHAKE1 = 13.25, 13.80
T_FL_LAND = 15.15
T_LOOK = 15.28
T_DROP = 15.48
T_FLOP = 15.64
T_CLONK_G = 15.84
T_CLONK_N = 15.97

GX0, NX0 = 330.0, 760.0         # landing spots
GT, NT = 335.0, 755.0           # tug spots
GSX = 360.0                     # Grumpo on pillow (round 1)
NSX = 720.0                     # Nibbo on pillow (round 2)
GST = 520.0                     # Grumpo stomps here (round 3)
GSX3 = 380.0                    # Grumpo on pillow again
GAIR, NAIR = 360.0, 735.0       # mid-air spots
GEND, NEND = 370.0, 730.0       # after the burst
CASE_X = 548.0


def pill_h(p):
    return 34 + 56 * p


def puff_at(t):
    lv = [(T_RIP1, 0.85), (T_YANK, 0.6), (T_WHUMP, 0.3), (T_BURST, 0.0)]
    v = 1.0
    for t0, val in lv:
        if t >= t0:
            p = eout(seg(t, t0, t0 + 0.2))
            v = lerp(v, val, p)
    return v


def pct_at(t):
    v, bt = "100%", None
    for t0, s in [(T_RIP1, "85%"), (T_YANK, "60%"), (T_WHUMP, "30%"), (T_BURST, "0%")]:
        if t >= t0:
            v, bt = s, t0
    return v, bt


def sit_y(R, p):
    return MY - pill_h(p) * 0.82 - R + 12


def under_y(p):
    return MY - pill_h(p) * 0.41 + 2


# mattress dips (x0, t0, amp)
DIPS = [(GX0, T_LAND, 14), (NX0, T_LAND, 12), (GSX, T_GHOP1, 10), (GSX, T_GDROP, 18), (NSX, T_NHOP1, 10),
        (NSX, T_WHUMP, 16), (GSX3, T_GSIT1, 10), (NSX, J1[0], 10), (NSX, J1[1], 30), (NSX, J2[1], 58),
        (GEND, T_FALL1, 24), (NEND, T_FALL1 + 0.03, 22)]


def dip(x, t):
    d = 0.0
    for x0, t0, a in DIPS:
        k = t - t0
        if 0 <= k < 0.9:
            d += a * math.exp(-((x - x0) / 160.0) ** 2) * math.exp(-5 * k) * math.cos(17 * k)
    return d


# ---------------------------------------------------------------- pillow
def pill(t):
    """pillow pose: dict(x, y, w, h, rot, layer) or None after the burst."""
    pf = puff_at(t)
    h = pill_h(pf)
    if t < T_SLAP:
        return dict(x=PCX, y=MY - 62, w=PW, h=h, rot=0, layer="back")
    if t < T_SNAP:
        k = t - T_SLAP
        st = 0.06 + 0.34 * eio(seg(t, 0.7, T_RIP1)) + 0.03 * math.sin(k * 16)
        if t >= T_RIP1:
            st = 0.4 - 0.25 * eout(seg(t, T_RIP1, T_SNAP))
        y = MY - 62 - 52 * eout(seg(t, T_SLAP, 0.75))
        return dict(x=PCX + 8 * math.sin(k * 15), y=y, w=PW * (1 + st), h=h / (1 + st * 0.7), rot=3 * math.sin(k * 15), layer="back")
    if t < T_GHOP0:
        p = eout(seg(t, T_SNAP, T_GHOP0))
        return dict(x=lerp(PCX, 420, p), y=lerp(MY - 88, MY - 96, p), w=lerp(PW * 1.15, PW, p), h=h, rot=-10 * (1 - p), layer="back")
    if t < T_GHOP1:
        p = eio(seg(t, T_GHOP0, T_GHOP1))
        return dict(x=lerp(420, GSX, p), y=lerp(MY - 96, under_y(pf), p), w=PW, h=lerp(h, h * 0.82, p), rot=0,
                    layer="back" if t < T_GHOP0 + 0.1 else "under")
    if t < T_YANK:
        sq = squash(t, T_GHOP1, 0.3, 0.25)
        return dict(x=GSX, y=under_y(pf) + dip(GSX, t), w=PW * sq[0], h=h * 0.82 * sq[1], rot=0, layer="under")
    if t < T_NHOP1:
        p = eout(seg(t, T_YANK, T_YANK + 0.2))
        return dict(x=lerp(GSX, NSX, p), y=under_y(pf) - 18 * math.sin(math.pi * p), w=PW, h=h * 0.82, rot=-10 * math.sin(math.pi * p), layer="under")
    if t < T_WHIP0:
        sq = squash(t, T_NHOP1, 0.3, 0.25)
        return dict(x=NSX, y=under_y(pf) + dip(NSX, t), w=PW * sq[0], h=h * 0.82 * sq[1], rot=0, layer="under")
    if t < T_WHIPTOP:
        p = eio(seg(t, T_WHIP0, T_WHIPTOP))
        x, y = arcp(p, (NSX - 40, under_y(pf)), (GST + 10, 1070), 60)
        return dict(x=x, y=y, w=PW * 0.92, h=h, rot=-100 * p, layer="front")
    if t < T_WHUMP:
        p = ein(seg(t, T_WHIPTOP, T_WHUMP))
        x, y = arcp(p, (GST + 10, 1070), (NSX - 6, NYs - NR - 18), 50)
        return dict(x=x, y=y, w=PW * 0.92, h=h, rot=lerp(-100, 12, p), layer="front")
    if t < T_GSIT0:
        gx = GST if t < T_GBACK0 else lerp(GST, GSX3, eio(seg(t, T_GBACK0, T_GBACK1)))
        p = eout(seg(t, T_WHUMP, T_WHUMP + 0.18))
        x = lerp(NSX - 6, gx + 6, p)
        y = lerp(NYs - NR - 18, GYs + 40, p)
        return dict(x=x, y=y, w=PW * 0.82, h=h, rot=12 * (1 - p), layer="front")
    if t < T_GSIT1:
        p = eio(seg(t, T_GSIT0, T_GSIT1))
        return dict(x=GSX3, y=lerp(GYs + 40, under_y(pf), p), w=lerp(PW * 0.82, PW, p), h=lerp(h, h * 0.82, p), rot=0,
                    layer="front" if p < 0.3 else "under")
    if t < T_LAUNCH:
        g = g_state(t)
        sq = squash(t, T_GSIT1, 0.3, 0.25)
        y = under_y(pf) + (g["y"] - sit_y(GR, pf))
        return dict(x=GSX3, y=y, w=PW * sq[0], h=h * 0.82 * sq[1], rot=0, layer="under")
    if t < T_TOP:
        g = g_state(t)
        p = seg(t, T_LAUNCH, T_TOP)
        return dict(x=g["x"] + 40 * p, y=g["y"] + GR + 20 - 30 * p, w=PW, h=h, rot=-8 * p, layer="under")
    if t < T_BURST:
        p = seg(t, T_TOP, T_BURST)
        gy = sit_y(GR, 0.3) - 330 + 12 * p + 3 * math.sin(t * 30)
        ny = NYs - 360 + 12 * p + 3 * math.cos(t * 30)
        g, n = dict(x=GAIR, y=gy), dict(x=NAIR, y=ny)
        st = 0.1 + 0.6 * ein(p) + 0.04 * math.sin(t * 40) * p
        return dict(x=(g["x"] + n["x"]) / 2 + 4 * math.sin(t * 30), y=(g["y"] + n["y"]) / 2 + 6, w=PW * (1 + st), h=h / (1 + st * 0.6),
                    rot=3 * math.sin(t * 25), layer="back")
    return None


BURST_Y = None   # filled lazily


def burst_xy():
    global BURST_Y
    if BURST_Y is None:
        p = pill(T_BURST - 1e-3)
        BURST_Y = (p["x"], p["y"])
    return BURST_Y


def pillow_svg(pl, t):
    x, y, w, h, rot = pl["x"], pl["y"], pl["w"], pl["h"], pl["rot"]
    pf = puff_at(t)
    hw, hh = w / 2, h / 2
    b = 6 + 16 * pf
    b2 = 4 + 10 * pf
    wob = 2.5 * math.sin(t * 9)
    d = (f"M{-hw:.1f} {-hh:.1f} Q {-hw*0.5:.1f} {-hh-b:.1f} 0 {-hh-b*0.6+wob:.1f} Q {hw*0.5:.1f} {-hh-b:.1f} {hw:.1f} {-hh:.1f} "
         f"Q {hw+b2:.1f} 0 {hw:.1f} {hh:.1f} Q {hw*0.5:.1f} {hh+b:.1f} 0 {hh+b*0.6:.1f} Q {-hw*0.5:.1f} {hh+b:.1f} {-hw:.1f} {hh:.1f} "
         f"Q {-hw-b2:.1f} 0 {-hw:.1f} {-hh:.1f}Z")
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">',
         f'<path d="{d}" fill="url(#pillowg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>',
         # lower shade + seam piping
         f'<path d="M{-hw*0.86:.1f} {hh*0.55:.1f} Q 0 {hh+b*0.5:.1f} {hw*0.86:.1f} {hh*0.55:.1f}" fill="none" stroke="#c9c2ea" stroke-width="{6+6*pf:.1f}" stroke-linecap="round" opacity="0.8"/>',
         f'<path d="M{-hw*0.62:.1f} {-hh*0.55:.1f} Q {-hw*0.3:.1f} {-hh-b*0.4:.1f} {-hw*0.05:.1f} {-hh*0.6:.1f}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="0.9"/>',
         # corner tufts
         f'<path d="M{-hw:.1f} {-hh:.1f} l-9 -8 M{hw:.1f} {-hh:.1f} l9 -8 M{-hw:.1f} {hh:.1f} l-9 8 M{hw:.1f} {hh:.1f} l9 8" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>',
         f'<circle cx="0" cy="{hh*0.1:.1f}" r="{4+2*pf:.1f}" fill="#b9b0e4" stroke="{OL}" stroke-width="2.5"/>']
    if pf < 0.8:   # wrinkles
        k = 1 - pf
        o.append(f'<path d="M{-hw*0.45:.1f} {-hh*0.1:.1f} l14 8 M{hw*0.3:.1f} {hh*0.05:.1f} l-12 9 M{hw*0.55:.1f} {-hh*0.35:.1f} l-10 6" stroke="#8f86b8" stroke-width="3" stroke-linecap="round" opacity="{min(1, k*1.6):.2f}"/>')
    if t >= T_RIP1:   # torn seam with a feather poking out
        o.append(f'<path d="M-26 {-hh-b*0.55:.1f} l8 -7 l7 8 l8 -8 l7 7 l8 -7" fill="#ffffff" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
                 f'<g transform="translate(4 {-hh-b*0.6-10:.1f}) rotate({-20 + 10*math.sin(t*6):.0f}) scale(0.8)">' + FEATHER + '</g>')
    if t >= T_YANK:
        o.append(f'<path d="M{hw*0.52:.1f} {hh*0.8:.1f} l7 6 l6 -6 l7 6" fill="none" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- empty case
def case_pose(t):
    """('flat', x, y, rot, w) | ('hang', hx, hy, sway) | None"""
    if t < T_BURST:
        return None
    bx, by = burst_xy()
    if t < T_CASE_LAND:
        p = seg(t, T_BURST, T_CASE_LAND)
        k = t - T_BURST
        x = CASE_X + (bx - CASE_X) * (1 - p) + 110 * math.sin(k * 2.6) * (1 - p * 0.9)
        y = lerp(by - 40, MY - 16, eio(p) * 0.3 + p * 0.7)
        rot = 28 * math.cos(k * 2.6) * (1 - p)
        return ("flat", x, y, rot, 250)
    if t < T_PICK0 + 0.18:
        return ("flat", CASE_X, MY - 16 + dip(CASE_X, t), 0, 250)
    if t < T_DROP:
        g = g_state(t)
        hx, hy = g["hands"][1]
        sway = 0.0
        if T_SHAKE0 <= t < T_SHAKE1:
            sway = 1.0
        return ("hang", hx, hy, sway)
    if t < T_DROP + 0.16:
        p = seg(t, T_DROP, T_DROP + 0.16)
        return ("flat", lerp(GEND + 172, CASE_X, p), lerp(1270, MY - 16, ein(p)), 20 * (1 - p), 250)
    return ("flat", CASE_X, MY - 16, 0, 250)


def case_svg(cp, t):
    if cp is None:
        return ""
    if cp[0] == "flat":
        _, x, y, rot, w = cp
        hw = w / 2
        air = 1.0 if t < T_CASE_LAND else 0.25
        wv = [air * 14 * math.sin(t * 6 + k * 1.7) for k in range(5)]
        th = 16 if t < T_CASE_LAND else 10
        d = (f"M{-hw:.1f} {-th+wv[4]:.1f} Q {-hw*0.5:.1f} {-th-12+wv[0]:.1f} 0 {-th+wv[1]:.1f} Q {hw*0.5:.1f} {-th-12+wv[2]:.1f} {hw:.1f} {-th+wv[3]:.1f} "
             f"L {hw+6:.1f} {th+wv[3]:.1f} Q {hw*0.5:.1f} {th+12+wv[2]:.1f} 0 {th+wv[1]:.1f} Q {-hw*0.5:.1f} {th+12+wv[0]:.1f} {-hw-6:.1f} {th+wv[4]:.1f}Z")
        return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})"><path d="{d}" fill="#f6f3ff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M{-hw*0.6:.1f} {wv[0]*0.5:.1f} l26 4 M{hw*0.2:.1f} {wv[2]*0.5-2:.1f} l28 5 M{-hw*0.1:.1f} {wv[1]*0.5+5:.1f} l16 -3" stroke="#9f97c8" stroke-width="3" stroke-linecap="round"/>'
                f'<path d="M{hw-6:.1f} {-th+wv[3]+6:.1f} l-10 7 l9 7 l-10 7" fill="none" stroke="{OL}" stroke-width="3.5" stroke-linejoin="round"/></g>')
    _, hx, hy, sway = cp
    L, Wd = 190, 150
    a = sway * 22 * math.sin(t * 40) + 6 * math.sin(t * 3)
    fl = sway * 14 * math.sin(t * 52)
    d = (f"M-14 0 Q 14 -6 18 4 L {Wd*0.5+fl:.1f} {L*0.9:.1f} Q {Wd*0.2:.1f} {L+12+fl:.1f} 0 {L-4:.1f} "
         f"Q {-Wd*0.25:.1f} {L+16-fl:.1f} {-Wd*0.45-fl:.1f} {L*0.92:.1f}Z")
    return (f'<g transform="translate({hx:.1f} {hy+6:.1f}) rotate({a:.1f})"><path d="{d}" fill="#f6f3ff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M-4 30 Q 10 90 6 150 M20 40 Q 34 100 44 150 M-20 60 Q -30 110 -40 150" fill="none" stroke="#a9a1d2" stroke-width="3.5" stroke-linecap="round"/>'
            f'<path d="M-50 {L*0.9:.1f} l10 9 l9 -8 l10 9 l9 -8 l10 9" fill="none" stroke="{OL}" stroke-width="3.5"/></g>')


# ---------------------------------------------------------------- feathers
FEATHER = ('<path d="M0 -19 Q 11 -6 6 10 Q 3 16 0 19 Q -3 16 -6 10 Q -11 -6 0 -19Z" fill="#ffffff" stroke="#9c95c9" stroke-width="2.4"/>'
           '<path d="M0 -13 L0 24" stroke="#a7a0d2" stroke-width="2.2" stroke-linecap="round"/>'
           '<path d="M0 -5 l5 -4 M0 3 l-5 -4 M0 10 l5 -3" stroke="#d8d4ef" stroke-width="1.6"/>')

BURSTS = []   # (t0, x, y, n, vmin, vmax, seed, spread_lo, spread_hi)


def make_bursts():
    BURSTS.extend([
        (T_RIP1, PCX, MY - 112, 12, 260, 700, 11, 200, 340),
        (T_GHOP1, GSX, MY - 40, 6, 200, 500, 12, 180, 360),
        (T_YANK, 520, MY - 46, 16, 300, 900, 13, 190, 350),
        (T_WHUMP, NSX - 6, NYs - NR - 20, 28, 400, 1300, 14, 0, 360),
    ])
    bx, by = burst_xy()
    BURSTS.append((T_BURST, bx, by, 120, 500, 1500, 15, 0, 360))


FEATHERS = []


def feather_pos(f, tau):
    dd = f["v"] / 5.0 * (1 - math.exp(-5 * tau))
    x = f["x0"] + math.cos(f["a"]) * dd + f["amp"] * math.sin(f["fr"] * tau + f["ph"]) * min(1, tau / 0.5)
    y = f["y0"] + math.sin(f["a"]) * dd + f["fall"] * (tau * tau / (tau + 0.35))
    r = f["r0"] + 40 * math.sin(f["fr"] * 0.9 * tau + f["ph"])
    return x, y, r


def build_feathers():
    make_bursts()
    for (t0, x0, y0, n, v0, v1, seed, a0, a1) in BURSTS:
        rnd = random.Random(seed)
        for k in range(n):
            a = math.radians(rnd.uniform(a0, a1))
            f = dict(t0=t0, x0=x0 + rnd.uniform(-20, 20), y0=y0 + rnd.uniform(-10, 10), a=a, v=rnd.uniform(v0, v1),
                     fall=rnd.uniform(110, 190) if t0 < T_BURST else rnd.uniform(240, 330), amp=rnd.uniform(16, 42), fr=rnd.uniform(2.4, 4.2), ph=rnd.uniform(0, 6.28),
                     r0=rnd.uniform(-60, 60), s=rnd.uniform(0.8, 1.35))
            # settle: find landing time
            on_bed_y = MY - 20 + rnd.uniform(-8, 12)
            floor_y = FY + 30 + rnd.uniform(0, 90)
            tau = 0.0
            rest = None
            while tau < 9:
                x, y, r = feather_pos(f, tau)
                ry = on_bed_y if BX0 + 10 < x < BX1 - 10 else floor_y
                if tau > 0.25 and y >= ry:
                    rest = (tau, x, ry, 80 + rnd.uniform(-14, 14) if rnd.random() < 0.5 else -80 + rnd.uniform(-14, 14))
                    break
                tau += 1 / 60
            f["rest"] = rest
            FEATHERS.append(f)


def feathers_svg(t, settled):
    o = []
    for f in FEATHERS:
        tau = t - f["t0"]
        if tau < 0:
            continue
        rs = f["rest"]
        if rs and tau >= rs[0]:
            if settled:
                o.append(f'<g transform="translate({rs[1]:.1f} {rs[2]:.1f}) rotate({rs[3]:.0f}) scale({f["s"]:.2f})">{FEATHER}</g>')
            continue
        if settled:
            continue
        x, y, r = feather_pos(f, tau)
        if -200 < x < 1300 and y < 2000:
            o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({r:.0f}) scale({f["s"]:.2f})">{FEATHER}</g>')
    return "".join(o)


def last_feather(t):
    """the single feather shaken out of the empty case: (x, y, rot) or None."""
    t0 = T_SHAKE1 - 0.05
    if t < t0:
        return None
    if t < t0 + 0.3:
        p = eout(seg(t, t0, t0 + 0.3))
        return lerp(GEND + 172, CASE_X, p * 0.3), lerp(1250, 1040, p), -30 * p
    if t < T_FL_LAND:
        p = seg(t, t0 + 0.3, T_FL_LAND)
        k = t - t0 - 0.3
        x = CASE_X - 20 + 95 * math.sin(k * 3.6)
        y = lerp(1030, MY - 20, p)
        return x, y, 50 * math.cos(k * 3.6)
    return CASE_X - 20 + 95 * math.sin((T_FL_LAND - t0 - 0.3) * 3.6), MY - 20, 82


# ---------------------------------------------------------------- character states
def base_g():
    return dict(x=0.0, y=0.0, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), red=0.0, steam=0.0,
                stars=False, hands=None, hat=False)


def base_n():
    return dict(x=0.0, y=0.0, rot=0.0, sx=1.0, sy=1.0, ex="happy", face=None, look=(0, 0), stars=False, hands=None,
                hat=False, steam=0.0)


def rest_hands(x, y, k=1.0, r=GR):
    return [(x - r * 0.98 * k, y + r * 0.45), (x + r * 0.98 * k, y + r * 0.45)]


def flail(x, y, t, r=GR):
    return [(x - r * 1.1 + 14 * math.sin(t * 31), y - r * 0.5 + 18 * math.cos(t * 27)),
            (x + r * 1.1 + 14 * math.cos(t * 29), y - r * 0.6 + 18 * math.sin(t * 33))]


def pends(pl, k=0.36):
    """inner grip points left/right on the pillow (in world)."""
    a = math.radians(pl["rot"])
    dx = pl["w"] * k
    return ((pl["x"] - dx * math.cos(a), pl["y"] - dx * math.sin(a)), (pl["x"] + dx * math.cos(a), pl["y"] + dx * math.sin(a)))


def jump_y(t, j, base):
    a, b, h = j
    p = seg(t, a, b)
    return base - h * 4 * p * (1 - p)


def g_state(t):
    s = base_g()
    if t < T_LAND:
        p = seg(t, 0, T_LAND)
        x = lerp(190, GX0, eout(p))
        y = lerp(GYs + 70, GYs, p) - 150 * 4 * p * (1 - p)
        s.update(x=x, y=y, ex="angry", look=(1, 0), rot=10 * (1 - p), hands=[(x - 130, y - 40), (x + 130, y - 60)])
        return s
    if t < T_SLAP:
        p = eout(seg(t, T_LAND, T_SLAP))
        x = lerp(GX0, GT, p)
        sq = squash(t, T_LAND, 0.25, 0.22)
        y = GYs + dip(x, t)
        L, R = pends(pill(T_SLAP))
        s.update(x=x, y=y, sx=sq[0], sy=sq[1], ex="angry", look=(1, 0.3), rot=8 * p,
                 hands=[(x - 110, y + 50), (lerp(x + 115, L[0], p), lerp(y + 40, L[1] - 4, p))])
        return s
    if t < T_SNAP:
        k = t - T_SLAP
        tug = 12 * math.sin(k * 15) * seg(t, T_SLAP, 0.75)
        x, y = GT - tug, GYs + dip(GT, t)
        sq = squash(t, T_SLAP, 0.22, 0.15)
        L, R = pends(pill(t))
        s.update(x=x, y=y, sx=sq[0], sy=sq[1], ex="angry", look=(1, 0), rot=-7 - 4 * math.sin(k * 15), red=0.35 * seg(t, 0.9, 1.6),
                 hands=[(L[0] - 8, L[1] - 18), (L[0] + 4, L[1] + 18)])
        if t >= T_RIP1:
            s["ex"], s["look"], s["red"] = "shock", (1, -0.5), 0.0
        return s
    if t < T_GHOP0:
        p = eout(seg(t, T_SNAP, T_GHOP0))
        x = lerp(GT, GSX - 10, p)
        pl = pill(t)
        s.update(x=x, y=GYs, ex="smug", look=(1, 0), rot=-10 * (1 - p),
                 hands=[(pl["x"] - 70, pl["y"] + 6), (pl["x"] + 70, pl["y"] + 6)])
        return s
    if t < T_GHOP1:
        p = seg(t, T_GHOP0, T_GHOP1)
        x = lerp(GSX - 10, GSX, p)
        y = lerp(GYs, sit_y(GR, puff_at(t)), eio(p)) - 110 * 4 * p * (1 - p)
        s.update(x=x, y=y, ex="smug", look=(0, 0.6), hands=[(x - 130, y - 30), (x + 130, y - 40)])
        return s
    if t < T_YANK:
        pf = puff_at(t)
        sq = squash(t, T_GHOP1, 0.3, 0.2)
        x = GSX
        y = sit_y(GR, pf) + dip(x, t) + 3 * math.sin(t * 4)
        s.update(x=x, y=y, sx=sq[0], sy=sq[1], hands=[(x - 118, y + 74), (x + 118, y + 74)])
        if t < T_GHOP1 + 0.2:
            s["ex"] = "smug"
        elif t < 3.15:
            s["face"] = "content"
        else:
            s["face"] = "bliss"
            s["sx"], s["sy"] = 1 + 0.025 * math.sin(t * 5), 1 - 0.025 * math.sin(t * 5)
        return s
    if t < T_GDROP:
        p = ein(seg(t, T_YANK, T_GDROP))
        x = GSX
        y = lerp(sit_y(GR, 0.85), GYs, p)
        s.update(x=x, y=y, ex="shock", look=(0, -0.5), hands=flail(x, y, t))
        return s
    if t < T_STOMP0:
        x = GSX
        sq = squash(t, T_GDROP, 0.45, 0.38)
        y = GYs + dip(x, t)
        s.update(x=x, y=y, sx=sq[0], sy=sq[1])
        if t < T_GRED:
            s["face"] = "ouch"
            s["stars"] = True
            s["hands"] = rest_hands(x, y, 1.05)
        else:
            s.update(ex="angry", look=(1, 0), red=0.9 * seg(t, T_GRED, T_GRED + 0.3), steam=seg(t, T_GRED + 0.15, T_GRED + 0.35))
            s["hands"] = [(x - 112, y + 40 + 4 * math.sin(t * 30)), (x + 112, y + 40 + 4 * math.cos(t * 30))]
        return s
    if t < T_WHIP0:
        p = seg(t, T_STOMP0, T_STOMP1)
        x = lerp(GSX, GST, eio(p))
        y = GYs - 22 * abs(math.sin(math.pi * 3 * p))
        s.update(x=x, y=y, ex="angry", look=(1, 0.3), red=0.9, steam=1.0, rot=6 * math.sin(math.pi * 3 * p),
                 hands=[(x - 110, y + 36), (x + 112, y + 36)])
        if t >= T_STOMP1:
            L, R = pends(pill(T_WHIP0), 0.42)
            q = seg(t, T_STOMP1, T_WHIP0)
            s["hands"] = [(x - 110, y + 36), (lerp(x + 112, L[0], q), lerp(y + 36, L[1], q))]
        return s
    if t < T_WHUMP:
        x, y = GST, GYs
        pl = pill(t)
        L, R = pends(pl, 0.42)
        p = seg(t, T_WHIP0, T_WHUMP)
        s.update(x=x, y=y, ex="angry", look=(0.6, -0.6) if t < T_WHIPTOP else (1, 0), red=0.9, steam=1.0,
                 rot=lerp(-14, 22, eio(p)), hands=[(L[0] - 6, L[1] - 10), (L[0] + 10, L[1] + 12)])
        return s
    if t < T_GSIT0:
        gx = GST if t < T_GBACK0 else lerp(GST, GSX3, eio(seg(t, T_GBACK0, T_GBACK1)))
        y = GYs - (14 * abs(math.sin(math.pi * 2 * seg(t, T_GBACK0, T_GBACK1))) if t >= T_GBACK0 else 0)
        pl = pill(t)
        s.update(x=gx, y=y, red=0.9 * (1 - seg(t, T_WHUMP, T_WHUMP + 0.5)), steam=1 - seg(t, T_WHUMP, T_WHUMP + 0.3),
                 hands=[(pl["x"] - 92, pl["y"] - 4), (pl["x"] + 92, pl["y"] - 4)], rot=22 * (1 - eout(seg(t, T_WHUMP, T_WHUMP + 0.25))))
        if t < T_GBACK0 + 0.1:
            s["face"] = "laugh"
            s["y"] += 4 * math.sin(t * 30)
        else:
            s["ex"], s["look"] = "smug", (-1, 0)
        return s
    if t < T_GSIT1:
        p = seg(t, T_GSIT0, T_GSIT1)
        x = GSX3
        y = lerp(GYs, sit_y(GR, 0.3), eio(p)) - 90 * 4 * p * (1 - p)
        s.update(x=x, y=y, ex="smug", look=(0, 0.5), hands=[(x - 130, y - 30), (x + 130, y - 40)])
        return s
    if t < T_LAUNCH:
        x = GSX3
        base = sit_y(GR, 0.3) + dip(x, t)
        sq = squash(t, T_GSIT1, 0.3, 0.2)
        s.update(x=x, y=base, sx=sq[0], sy=sq[1], hands=[(x - 118, base + 70), (x + 118, base + 70)])
        a = J1[1]
        if t < a:
            s["face"] = "content"
            if t > J1[0]:
                s["face"] = None
                s["ex"], s["look"] = "suspicious", (1, 0)
        elif t < a + 0.3:
            p = seg(t, a, a + 0.3)
            s["y"] = base - 60 * math.sin(math.pi * p)
            s["ex"], s["look"] = "shock", (1, -0.4)
            s["hands"] = flail(x, s["y"], t)
        else:
            s["ex"], s["look"] = "shock", (1, -0.8)
            s["hands"] = [(x - 120, base + 60), (x + 120, base + 60)]
        return s
    top_g = sit_y(GR, 0.3) - 330
    if t < T_TOP:
        p = eout(seg(t, T_LAUNCH, T_TOP))
        x = lerp(GSX3, GAIR, p)
        y = lerp(sit_y(GR, 0.3), top_g, p)
        s.update(x=x, y=y, ex="shock", look=(0, 1), sx=lerp(0.9, 1, p), sy=lerp(1.12, 1, p), hands=flail(x, y, t))
        return s
    if t < T_BURST:
        x = GAIR
        y = top_g + 12 * seg(t, T_TOP, T_BURST) + 3 * math.sin(t * 30)
        pl = pill(t)
        L, R = pends(pl, 0.36)
        s.update(x=x, y=y, ex="angry", look=(1, 0), rot=-8 - 4 * math.sin(t * 25), red=0.5 * seg(t, T_TOP, T_BURST),
                 hands=[(L[0] - 8, L[1] - 18), (L[0] + 4, L[1] + 18)])
        return s
    if t < T_FALL1:
        p = ein(seg(t, T_BURST, T_FALL1))
        x = lerp(GAIR, GEND, p)
        y = lerp(top_g + 12, GYs, p)
        s.update(x=x, y=y, ex="shock", look=(0, -1), hands=flail(x, y, t), hat=t > T_BURST + 0.25)
        return s
    # ---- after the burst
    x = GEND
    y = GYs + dip(x, t)
    sq = squash(t, T_FALL1, 0.4, 0.3)
    s.update(x=x, y=y, sx=sq[0], sy=sq[1], hat=True, hands=rest_hands(x, y))
    if t < T_PICK0:
        s["face"] = "flat"
        if t < T_CASE_LAND - 0.4:
            s["face"] = None
            s["ex"], s["look"] = "shock", (0.3, -1)
        return s
    hup = (x + 172, y - 140)
    if t < T_PICK1:
        p = seg(t, T_PICK0, T_PICK1)
        if p < 0.45:
            q = eio(p / 0.45)
            hr = (lerp(x + 117, CASE_X - 90, q), lerp(y + 54, MY - 20, q))
        else:
            q = eio((p - 0.45) / 0.55)
            hr = (lerp(CASE_X - 90, hup[0], q), lerp(MY - 20, hup[1], q))
        s.update(ex="suspicious", look=(1, 0.4), hands=[(x - 117, y + 54), hr])
        return s
    if t < T_SHAKE0:
        s.update(ex="suspicious", look=(1, -0.8), hands=[(x - 117, y + 54), hup])
        return s
    if t < T_SHAKE1:
        j = 24 * math.sin(t * 46)
        s.update(ex="angry", look=(1, -0.6), rot=5 * math.sin(t * 46), red=0.3,
                 hands=[(x - 117, y + 54), (hup[0] + j, hup[1] + 0.4 * j)])
        return s
    if t < T_LOOK:
        lf = last_feather(t)
        lx = cl((lf[0] - x) / 180, -1, 1) if lf else 1
        ly = cl((lf[1] - y) / 200, -1, 1) if lf else -1
        s.update(ex="grumpy" if t > T_SHAKE1 + 0.35 else "shock", look=(lx, ly), hands=[(x - 117, y + 54), hup])
        return s
    if t < T_DROP:
        s.update(face="flat", look=(1, 0), hands=[(x - 117, y + 54), hup])
        return s
    if t < T_FLOP:
        p = seg(t, T_DROP, T_FLOP)
        s.update(face="flat", hands=[(x - 117, y + 54), (lerp(hup[0], x + 117, p), lerp(hup[1], y + 54, p))])
        return s
    p = eio(seg(t, T_FLOP, T_CLONK_G))
    s["y"] = y - 30 * p
    s["sy"] = 1 - 0.05 * p
    s["rot"] = -12 * p
    s["hands"] = [(x - 125, s["y"] + 30 - 40 * p), (x + 125, s["y"] + 30 - 40 * p)]
    if t < T_CLONK_G:
        s["face"] = "content"
    else:
        sq = squash(t, T_CLONK_G, 0.3, 0.22)
        s["sx"], s["sy"] = sq
        s["face"] = "ouch" if t < 16.45 else "dizzy"
        s["stars"] = True
    return s


def n_state(t):
    s = base_n()
    if t < T_LAND:
        p = seg(t, 0, T_LAND)
        x = lerp(910, NX0, eout(p))
        y = lerp(NYs + 70, NYs, p) - 150 * 4 * p * (1 - p)
        s.update(x=x, y=y, face="frown", look=(-1, 0), rot=-10 * (1 - p), hands=[(x - 120, y - 50), (x + 120, y - 40)])
        return s
    if t < T_SLAP:
        p = eout(seg(t, T_LAND, T_SLAP))
        x = lerp(NX0, NT, p)
        sq = squash(t, T_LAND, 0.25, 0.22)
        y = NYs + dip(x, t)
        L, R = pends(pill(T_SLAP))
        s.update(x=x, y=y, sx=sq[0], sy=sq[1], face="frown", look=(-1, 0.3), rot=-8 * p,
                 hands=[(lerp(x - 105, R[0], p), lerp(y + 40, R[1] - 4, p)), (x + 105, y + 50)])
        return s
    if t < T_SNAP:
        k = t - T_SLAP
        tug = 12 * math.sin(k * 15) * seg(t, T_SLAP, 0.75)
        x, y = NT - tug, NYs + dip(NT, t)
        sq = squash(t, T_SLAP, 0.22, 0.15)
        L, R = pends(pill(t))
        s.update(x=x, y=y, sx=sq[0], sy=sq[1], face="strain" if not (T_GL0 <= t < T_GL1) else "frown", look=(-1, 0),
                 rot=7 + 4 * math.sin(k * 15), hands=[(R[0] - 4, R[1] - 16), (R[0] + 8, R[1] + 16)])
        if t >= T_RIP1:
            s["face"], s["look"] = "wow", (-1, -0.5)
        return s
    if t < 2.22:
        p = seg(t, T_SNAP, 2.22)
        x = lerp(NT, NX0 + 20, eout(p))
        y = NYs - 70 * math.sin(math.pi * p)
        s.update(x=x, y=y, rot=360 * eout(p), face="oops", hands=flail(x, y, t, NR))
        return s
    if t < T_TIP0:
        x = NX0 + 20
        sq = squash(t, 2.22, 0.3, 0.25)
        y = NYs + dip(x, t)
        s.update(x=x, y=y, sx=sq[0], sy=sq[1], face="frown", look=(-1, 0), hands=rest_hands(x, y, 1.0, NR))
        if t >= T_NIDEA + 0.1:
            s["face"], s["look"] = "sly", (-1, 0)
            s["hands"] = [(x - 60, y + 10), (x - 20, y + 30)]   # rubbing hands
        return s
    if t < T_GRAB:
        p = seg(t, T_TIP0, T_TIP1)
        x = lerp(NX0 + 20, 600, eio(p))
        y = NYs - 18 * abs(math.sin(math.pi * 4 * p))
        s.update(x=x, y=y, face="sly", look=(-1, 0.2), rot=-6 * math.sin(math.pi * 4 * p),
                 hands=[(x - 80, y - 40), (x + 60, y - 70)])
        if t >= T_TIP1:
            q = eio(seg(t, T_TIP1, T_GRAB))
            pl = pill(t)
            ex_ = pl["x"] + pl["w"] / 2
            s["x"], s["y"] = 600, NYs
            s["hands"] = [(lerp(600 - 80, ex_ - 6, q), lerp(NYs - 40, pl["y"] - 8, q)), (lerp(660, ex_ + 10, q), lerp(NYs - 70, pl["y"] + 14, q))]
        return s
    if t < T_YANK:
        pl = pill(t)
        ex_ = pl["x"] + pl["w"] / 2
        x, y = 600, NYs
        s.update(x=x, y=y, face="grin", look=(1, 0), hands=[(ex_ - 6, pl["y"] - 8), (ex_ + 10, pl["y"] + 14)], rot=4)
        return s
    if t < T_NHOP0:
        p = eout(seg(t, T_YANK, T_YANK + 0.2))
        x = lerp(600, NSX + 40, p)
        pl = pill(t)
        ex_ = pl["x"] + pl["w"] / 2
        s.update(x=x, y=NYs, face="grin", rot=-16 * math.sin(math.pi * p), hands=[(ex_ - 6, pl["y"] - 8), (ex_ + 10, pl["y"] + 14)])
        return s
    if t < T_NHOP1:
        p = seg(t, T_NHOP0, T_NHOP1)
        x = lerp(NSX + 40, NSX, p)
        y = lerp(NYs, sit_y(NR, puff_at(t)), eio(p)) - 80 * 4 * p * (1 - p)
        s.update(x=x, y=y, face="joy", hands=[(x - 110, y - 40), (x + 110, y - 50)])
        return s
    if t < T_WHIP0:
        pf = puff_at(t)
        x = NSX
        y = sit_y(NR, pf) + dip(x, t) + 2.5 * math.sin(t * 4.5)
        sq = squash(t, T_NHOP1, 0.3, 0.22)
        s.update(x=x, y=y, sx=sq[0], sy=sq[1], face="bliss", hands=[(x - 104, y + 70), (x + 104, y + 70)])
        if t > T_STOMP1 - 0.1:
            s["face"], s["look"] = "eyes", (-1, 0)
        return s
    if t < T_WHUMP:
        x = NSX
        if t < T_WHIPTOP:
            p = ein(seg(t, T_WHIP0, T_WHIPTOP))
            y = lerp(sit_y(NR, 0.6), NYs, p)
            s.update(face="wow", look=(-1, 0), hands=flail(x, y, t, NR))
        else:
            y = NYs
            s.update(face="gape", look=(-0.6, -1), hands=[(x - 108, y - 30), (x + 108, y - 20)])
        s.update(x=x, y=y)
        return s
    if t < T_SPIN1:
        p = eout(seg(t, T_WHUMP, T_SPIN1))
        x = lerp(NSX, NSX + 10, p)
        sq = squash(t, T_WHUMP, 0.3, 0.42)
        y = NYs + dip(x, t)
        s.update(x=x, y=y, sx=sq[0], sy=sq[1], rot=1080 * p, face="dizzy", hands=[(x - 125, y - 10), (x + 125, y - 10)])
        return s
    if t < J1[0]:
        x = NSX + 10
        y = NYs
        if t < T_NANG:
            s.update(x=x, y=y, rot=10 * math.sin(t * 14), face="dizzy", hands=rest_hands(x, y, 1.05, NR))
        else:
            sq = (1.12, 0.86) if t > J1[0] - 0.12 else (1, 1)
            s.update(x=x, y=y + (8 if t > J1[0] - 0.12 else 0), sx=sq[0], sy=sq[1], face="frown", look=(-1, 0),
                     steam=seg(t, T_NANG, T_NANG + 0.15), hands=[(x - 100, y + 40), (x + 100, y + 40)])
        return s
    if t < T_LAUNCH:
        x = NSX + 10
        j = J1 if t < J1[1] else J2
        y = jump_y(t, j, NYs)
        sq = squash(t, j[0], 0.22, 0.3)
        s.update(x=x, y=y, sx=sq[0], sy=sq[1], face="grin" if t < J1[1] else "frown", look=(-1, 0),
                 hands=[(x - 110, y - 50), (x + 110, y - 50)], steam=0.6)
        return s
    top_n = NYs - 360
    if t < T_TOP:
        p = eout(seg(t, T_LAUNCH, T_TOP))
        x = lerp(NSX + 10, NAIR, p)
        y = lerp(NYs, top_n, p)
        s.update(x=x, y=y, face="wow", look=(-1, 0), sx=lerp(0.88, 1, p), sy=lerp(1.14, 1, p), hands=flail(x, y, t, NR))
        return s
    if t < T_BURST:
        x = NAIR
        y = top_n + 12 * seg(t, T_TOP, T_BURST) + 3 * math.cos(t * 30)
        pl = pill(t)
        L, R = pends(pl, 0.36)
        s.update(x=x, y=y, face="strain", rot=8 + 4 * math.sin(t * 25), hands=[(R[0] - 4, R[1] - 16), (R[0] + 8, R[1] + 16)])
        return s
    if t < T_FALL1:
        p = ein(seg(t, T_BURST, T_FALL1))
        x = lerp(NAIR, NEND, p)
        y = lerp(top_n + 12, NYs, p)
        s.update(x=x, y=y, face="wow", look=(0, -1), hands=flail(x, y, t, NR), hat=t > T_BURST + 0.25)
        return s
    x = NEND
    y = NYs + dip(x, t)
    sq = squash(t, T_FALL1 + 0.03, 0.4, 0.3)
    s.update(x=x, y=y, sx=sq[0], sy=sq[1], hat=True, hands=rest_hands(x, y, 1.0, NR))
    if t < T_PICK0:
        s["face"], s["look"] = ("eyes", (-0.3, -1)) if t < T_CASE_LAND - 0.4 else ("flat", (0, 0))
        return s
    if t < T_SHAKE1:
        s["face"], s["look"] = "eyes", (-1, -0.4)
        return s
    if t < T_LOOK:
        lf = last_feather(t)
        lx = cl((lf[0] - x) / 180, -1, 1) if lf else -1
        ly = cl((lf[1] - y) / 200, -1, 1) if lf else -1
        s["face"], s["look"] = "eyes", (lx, ly)
        return s
    if t < T_FLOP:
        s["face"] = "flat"
        return s
    p = eio(seg(t, T_FLOP + 0.08, T_CLONK_N))
    s["y"] = y - 28 * p
    s["sy"] = 1 - 0.05 * p
    s["rot"] = 12 * p
    s["hands"] = [(x - 115, s["y"] + 20 - 40 * p), (x + 115, s["y"] + 20 - 40 * p)]
    if t < T_CLONK_N:
        s["face"] = "content"
    else:
        sq = squash(t, T_CLONK_N, 0.3, 0.22)
        s["sx"], s["sy"] = sq
        s["face"] = "splat" if t < 16.5 else "dizzy"
        s["stars"] = True
    return s


# ================================================================ drawing: room
def wall_svg(t):
    o = [f'<rect x="-400" y="-300" width="1900" height="{FY+300:.0f}" fill="url(#wallg)"/>']
    # wallpaper: little crescent + dot rows
    for r in range(9):
        y = 260 + r * 150
        for c in range(9):
            x = -120 + c * 170 + (85 if r % 2 else 0)
            if r % 2:
                o.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#4a4f96" opacity="0.6"/>')
            else:
                o.append(f'<path d="M{x-8} {y-12} a14 14 0 1 0 14 20 a11 11 0 1 1 -14 -20z" fill="#4a4f96" opacity="0.55"/>')
    # moonlight patch on the wall
    o.append('<path d="M180 1020 L470 1020 L560 1400 L130 1400Z" fill="#cfe0ff" opacity="0.07"/>')
    # baseboard
    o.append(f'<rect x="-400" y="{FY-34:.0f}" width="1900" height="34" fill="#3a2a4a" stroke="{OL}" stroke-width="5"/>')
    return "".join(o)


def window_svg(t):
    x0, y0, x1, y1 = 140, 600, 420, 930
    cx = (x0 + x1) / 2
    o = [f'<path d="M{x0} {y1} V{y0+80} Q {x0} {y0} {cx} {y0} Q {x1} {y0} {x1} {y0+80} V{y1}Z" fill="#6b4a3a" stroke="{OL}" stroke-width="7"/>',
         f'<path d="M{x0+18} {y1-14} V{y0+86} Q {x0+18} {y0+18} {cx} {y0+18} Q {x1-18} {y0+18} {x1-18} {y0+86} V{y1-14}Z" fill="url(#nightg)" stroke="{OL}" stroke-width="4"/>']
    # stars + moon
    rnd = random.Random(7)
    for k in range(10):
        sx, sy = rnd.uniform(x0 + 30, x1 - 30), rnd.uniform(y0 + 40, y1 - 40)
        tw = 0.5 + 0.5 * math.sin(t * 3 + k * 1.7)
        o.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{2.2 + 1.6*tw:.1f}" fill="#fff8d0" opacity="{0.5+0.5*tw:.2f}"/>')
    o.append(f'<circle cx="{cx+50}" cy="{y0+120}" r="70" fill="url(#moonglow)"/>'
             f'<path d="M{cx+70} {y0+78} a46 46 0 1 0 22 74 a36 36 0 1 1 -22 -74z" fill="#fff6c8" stroke="#e8c870" stroke-width="3"/>')
    o.append(f'<path d="M{cx} {y0+18} V{y1-14} M{x0+18} {(y0+y1)/2+30} H{x1-18}" stroke="#6b4a3a" stroke-width="12"/>'
             f'<path d="M{cx} {y0+18} V{y1-14} M{x0+18} {(y0+y1)/2+30} H{x1-18}" stroke="{OL}" stroke-width="3" opacity="0.4"/>')
    o.append(f'<rect x="{x0-22}" y="{y1-6}" width="{x1-x0+44}" height="24" rx="6" fill="#8a5e46" stroke="{OL}" stroke-width="5"/>')
    # curtains
    for side in (-1, 1):
        bx = x0 - 10 if side < 0 else x1 + 10
        sw = 6 * math.sin(t * 1.3 + side)
        o.append(f'<path d="M{bx} {y0-30} Q {bx+side*-70:.0f} {y0+150} {bx+side*-34+sw:.0f} {y1+60} '
                 f'L {bx+side*22+sw:.0f} {y1+64} Q {bx+side*30:.0f} {y0+160} {bx+side*40:.0f} {y0-30}Z" fill="#7a3f8f" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
        o.append(f'<path d="M{bx+side*-10:.0f} {y0+20} Q {bx+side*-30:.0f} {y0+200} {bx+side*-12+sw:.0f} {y1+40}" fill="none" stroke="#9a5ab0" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<rect x="{x0-80}" y="{y0-44}" width="{x1-x0+160}" height="16" rx="8" fill="#c8a060" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


def picture_svg(t):
    x, y, w, h = 690, 700, 210, 170
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#d8a84a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h-32}" fill="#1f2a5c" stroke="{OL}" stroke-width="3"/>'
            f'<path d="M{x+16} {y+h-40} Q {x+70} {y+h-80} {x+120} {y+h-48} Q {x+160} {y+h-70} {x+w-16} {y+h-46} V{y+h-16} H{x+16}Z" fill="#3b4f8a"/>'
            f'<path d="M{x+120} {y+44} a28 28 0 1 0 16 46 a22 22 0 1 1 -16 -46z" fill="#fff2b0"/>'
            f'<path d="M{x+108} {y+50} l-26 -14 l10 26z" fill="#4a7ad8" stroke="{OL}" stroke-width="2"/><circle cx="{x+80}" cy="{y+34}" r="6" fill="#fff"/>'
            f'<text x="{x+150}" y="{y+56}" font-family="DejaVu Sans" font-weight="bold" font-size="22" fill="#cfe0ff">z</text>'
            f'<text x="{x+164}" y="{y+40}" font-family="DejaVu Sans" font-weight="bold" font-size="16" fill="#cfe0ff">z</text></g>')


def floor_svg():
    o = [f'<rect x="-400" y="{FY:.0f}" width="1900" height="600" fill="url(#floorg)"/>']
    for k in range(8):
        y = FY + 30 + k * 46
        o.append(f'<path d="M-400 {y:.0f} H1500" stroke="#4a2e24" stroke-width="3" opacity="0.6"/>')
        for c in range(7):
            xx = -300 + c * 260 + (130 if k % 2 else 0)
            o.append(f'<path d="M{xx} {y:.0f} v46" stroke="#4a2e24" stroke-width="3" opacity="0.5"/>')
    o.append(f'<ellipse cx="545" cy="{FY+120:.0f}" rx="560" ry="80" fill="#a84a5a" stroke="{OL}" stroke-width="5"/>'
             f'<ellipse cx="545" cy="{FY+120:.0f}" rx="500" ry="62" fill="none" stroke="#e8c07a" stroke-width="5" stroke-dasharray="18 12"/>')
    return "".join(o)


def headboard_svg(t):
    wob = 0.0
    for t0 in (T_CLONK_G, T_CLONK_N):
        k = t - t0
        if 0 <= k < 0.8:
            wob += 1.6 * math.exp(-6 * k) * math.sin(32 * k)
    o = [f'<g transform="rotate({wob:.2f} 545 {MY:.0f})">']
    o.append(f'<path d="M160 {MY:.0f} V1062 Q 545 900 930 1062 V{MY:.0f}Z" fill="url(#woodg)" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<path d="M200 {MY-30:.0f} V1086 Q 545 950 890 1086 V{MY-30:.0f}Z" fill="none" stroke="#c48a58" stroke-width="6" opacity="0.8"/>')
    o.append(f'<path d="M520 1010 a26 26 0 1 0 16 44 a20 20 0 1 1 -16 -44z" fill="#c48a58" stroke="{OL}" stroke-width="3"/>')
    for px in (118, 930):
        o.append(f'<rect x="{px}" y="1000" width="44" height="{MY-1000+10:.0f}" rx="8" fill="#8a5636" stroke="{OL}" stroke-width="6"/>'
                 f'<rect x="{px+8}" y="1010" width="10" height="{MY-1030:.0f}" rx="5" fill="#b57a4e"/>'
                 f'<circle cx="{px+22}" cy="986" r="25" fill="#9a6440" stroke="{OL}" stroke-width="6"/><circle cx="{px+14}" cy="978" r="7" fill="#c89262"/>')
    o.append('</g>')
    return "".join(o)


def bed_svg(t):
    # sheet top (with dips), front quilt, frame + legs
    xs = [BX0 + k * (BX1 - BX0) / 30 for k in range(31)]
    top = " ".join(f"L{x:.1f} {MY-26+dip(x,t)*0.6:.1f}" for x in xs)
    front = " ".join(f"L{x:.1f} {MY+16+dip(x,t):.1f}" for x in reversed(xs))
    o = [f'<rect x="{BX0+30:.0f}" y="{MY+150:.0f}" width="{BX1-BX0-60:.0f}" height="{FY-MY-140:.0f}" fill="#141024"/>']
    for lx in (BX0 + 14, BX1 - 54):
        o.append(f'<rect x="{lx:.0f}" y="{MY+150:.0f}" width="40" height="{FY-MY-130:.0f}" rx="6" fill="#7a4a30" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<path d="M{BX0:.1f} {MY-26:.1f} {top} L{BX1+14:.1f} {MY+16:.1f} {front} L{BX0-14:.1f} {MY+16:.1f}Z" fill="url(#sheetg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    # quilt front
    qy0 = MY + 14
    qy1 = MY + 196
    scal = " ".join(f"Q {x+18:.1f} {qy1+22:.1f} {x+36:.1f} {qy1:.1f}" for x in [BX0 - 16 + k * 36 for k in range(int((BX1 - BX0 + 32) / 36))])
    xe = BX0 - 16 + int((BX1 - BX0 + 32) / 36) * 36
    o.append(f'<path d="M{BX0-16:.1f} {qy0:.1f} H{xe:.1f} V{qy1:.1f} H{xe:.1f} '
             f'M{BX0-16:.1f} {qy0:.1f} V{qy1:.1f} {scal} V{qy0:.1f}Z" fill="url(#quiltg)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<rect x="{BX0-16:.1f}" y="{qy0:.1f}" width="{xe-BX0+16:.1f}" height="34" fill="#5a86e0" stroke="{OL}" stroke-width="5"/>')
    rnd = random.Random(3)
    for r in range(3):
        for c in range(9):
            sx = BX0 + 40 + c * 100 + (50 if r % 2 else 0)
            sy = qy0 + 72 + r * 46
            if sx > BX1 - 20:
                continue
            o.append(f'<g transform="translate({sx:.0f} {sy:.0f}) rotate({rnd.uniform(-20,20):.0f})"><polygon points="{STAR_SMALL}" fill="#ffd23c" stroke="#8a6a10" stroke-width="2"/></g>')
    return "".join(o)


def _star_pts(R, r):
    pts = []
    for k in range(10):
        a = math.radians(k * 36 - 90)
        rr = R if k % 2 == 0 else r
        pts.append(f"{rr*math.cos(a):.1f},{rr*math.sin(a):.1f}")
    return " ".join(pts)


STAR_SMALL = _star_pts(12, 5)


# ================================================================ characters
def hat_feathers(x, y, r, rot, which):
    o = []
    for dx, dy, a, s in ([(-30, -0.98, -30, 1.1), (20, -1.0, 40, 1.0), (60, -0.82, 70, 0.9)] if which == "g" else [(-18, -1.0, -25, 0.95), (24, -0.96, 50, 0.9)]):
        o.append(f'<g transform="translate({x+dx:.1f} {y+dy*r:.1f}) rotate({a+rot:.0f}) scale({s})">{FEATHER}</g>')
    return "".join(o)


def draw_g(ctx, g, t):
    x, y, rot = g["x"], g["y"], g["rot"]
    body = []
    if y > GYs - 200:
        k = max(0.2, 1 - (GYs - y) / 400)
        body.append(f'<ellipse cx="{x:.1f}" cy="{MY+4:.1f}" rx="{GR*0.95*k:.1f}" ry="{GR*0.16:.1f}" fill="url(#shadowe)"/>')
    hs = g["hands"] or rest_hands(x, y)
    arms = arms_only(x, y, GR, hs, INK, 12)
    hh = hand(hs[0][0], hs[0][1], GFILL, 16) + hand(hs[1][0], hs[1][1], GFILL, 16)
    ex = g["ex"] if g["face"] is None else "none"
    body.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, g["steam"], t))
    if g["face"]:
        body.append(g_face2(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    if g["hat"]:
        body.append(hat_feathers(x, y, GR * g["sy"], rot, "g"))
    if g["stars"]:
        body.append(stars_ring(x, y - 128, t, 84))
    return "".join(body), arms + hh


def draw_n(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    body = []
    if y > NYs - 200:
        k = max(0.2, 1 - (NYs - y) / 400)
        body.append(f'<ellipse cx="{x:.1f}" cy="{MY+4:.1f}" rx="{NR*0.9*k:.1f}" ry="{NR*0.16:.1f}" fill="url(#shadowe)"/>')
    ex = n["ex"] if n["face"] is None else "none"
    body.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        body.append(n_face4(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if n["hat"]:
        body.append(hat_feathers(x, y, NR * n["sy"], rot, "n"))
    if n["steam"] > 0:
        body.append(steam_puffs(x, y - NR, t, n["steam"], 0.7))
    if n["stars"]:
        body.append(stars_ring(x, y - 118, t, 70))
    hands = ""
    if n["hands"]:
        hands = arms_only(x, y, NR, n["hands"], NS, 9) + "".join(hand(h[0], h[1], NB, 13) for h in n["hands"])
    return "".join(body), hands


# ================================================================ camera
CK = [(0.0, (545, 1317, 1.56)), (0.6, (545, 1317, 1.60)), (1.4, (545, 1323, 1.68)), (1.9, (520, 1317, 1.58)), (2.6, (470, 1305, 1.64)), (3.2, (500, 1305, 1.62)), (3.9, (520, 1307, 1.60)), (4.3, (540, 1317, 1.56)), (5.2, (480, 1313, 1.64)), (5.9, (580, 1305, 1.56)), (6.3, (600, 1295, 1.52)), (7.0, (560, 1310, 1.56)), (7.9, (560, 1305, 1.54)), (8.5, (560, 1200, 1.38)), (8.95, (550, 1130, 1.34)), (9.3, (548, 1050, 1.36)), (9.9, (548, 1040, 1.40)), (10.2, (548, 1090, 1.30)), (10.7, (548, 1275, 1.46)), (12.2, (548, 1295, 1.54)), (13.0, (548, 1280, 1.58)), (13.9, (548, 1235, 1.54)), (15.2, (548, 1295, 1.58)), (16.0, (548, 1305, 1.64)), (DUR, (548, 1307, 1.68))]
SHAKES = [(T_LAND, 7, 0.2), (T_SLAP, 8, 0.2), (T_RIP1, 6, 0.2), (T_GDROP, 12, 0.3), (T_YANK, 6, 0.15),
          (T_WHUMP, 14, 0.3), (J1[1], 8, 0.2), (J2[1], 16, 0.3), (T_BURST, 18, 0.4), (T_FALL1, 12, 0.3),
          (T_CLONK_G, 9, 0.2), (T_CLONK_N, 9, 0.2)]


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
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.6" stop-color="#050818" stop-opacity="0"/><stop offset="1" stop-color="#050818" stop-opacity="0.4"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#262a5a"/><stop offset="1" stop-color="#3a3f80"/></linearGradient>'
    '<linearGradient id="nightg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e1640"/><stop offset="1" stop-color="#2c3f8a"/></linearGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e4838"/><stop offset="1" stop-color="#4e3026"/></linearGradient>'
    '<linearGradient id="woodg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a86e46"/><stop offset="1" stop-color="#7a4a2e"/></linearGradient>'
    '<linearGradient id="sheetg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd2ff"/><stop offset="1" stop-color="#e6eeff"/></linearGradient>'
    '<linearGradient id="quiltg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f68c8"/><stop offset="1" stop-color="#2a4796"/></linearGradient>'
    '<linearGradient id="pillowg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#e2dcf6"/></linearGradient>'
    '<radialGradient id="moonglow"><stop offset="0.3" stop-color="#fff8d8" stop-opacity="0.55"/><stop offset="1" stop-color="#fff8d8" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="lampglow"><stop offset="0" stop-color="#ffd98a" stop-opacity="0.22"/><stop offset="1" stop-color="#ffb04a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="shadowe"><stop offset="0" stop-color="#1a1440" stop-opacity="0.35"/><stop offset="1" stop-color="#1a1440" stop-opacity="0"/></radialGradient>'
)


def heart(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    sc = min(1, p * 5) * (1 + 0.2 * math.sin(p * 20))
    op = 1 if p < 0.75 else (1 - p) / 0.25
    return (f'<g transform="translate({x:.1f} {y - 50*p:.1f}) scale({sc:.2f})" opacity="{op:.2f}">'
            f'<path d="M0 18 C -30 -2 -26 -28 -10 -28 C -2 -28 0 -20 0 -16 C 0 -20 2 -28 10 -28 C 26 -28 30 -2 0 18Z" fill="#ff5a7e" stroke="{OL}" stroke-width="4"/></g>')


def zzz(x, y, t, op):
    if op <= 0:
        return ""
    o = []
    for k in range(2):
        q = (t * 0.9 + k * 0.5) % 1
        o.append(f'<text x="{x + 30*q + k*10:.1f}" y="{y - 70*q:.1f}" font-family="DejaVu Sans" font-weight="bold" font-size="{34+16*q:.0f}" '
                 f'fill="#cfe0ff" stroke="{OL}" stroke-width="5" paint-order="stroke" opacity="{op*math.sin(q*math.pi):.2f}">z</text>')
    return "".join(o)


def white_flash(p):
    if p <= 0 or p >= 1:
        return ""
    return f'<rect width="{W}" height="{H}" fill="#ffffff" opacity="{0.75*(1-p)**2:.2f}"/>'


# ================================================================ frame
_BUILT = []


def frame(t):
    if not _BUILT:
        build_feathers()
        _BUILT.append(1)
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    gb, gh = draw_g(ctx, g, t)
    nb, nh = draw_n(ctx, n, t)
    pl = pill(t)
    cp = case_pose(t)

    L = [wall_svg(t), window_svg(t), picture_svg(t), floor_svg(), headboard_svg(t)]
    if pl and pl["layer"] == "back":
        L.append(pillow_svg(pl, t))
    L.append(bed_svg(t))
    L.append(feathers_svg(t, True))
    if cp and cp[0] == "flat" and t >= T_CASE_LAND - 0.05:
        L.append(case_svg(cp, t))
    lf = last_feather(t)
    if lf and t >= T_FL_LAND:
        L.append(f'<g transform="translate({lf[0]:.1f} {lf[1]:.1f}) rotate({lf[2]:.0f}) scale(1.8)">{FEATHER}</g>')
    if pl and pl["layer"] == "under":
        L.append(pillow_svg(pl, t))
    # order: who is in front
    if T_WHIP0 <= t < T_GSIT0:
        L += [nb, gb]
    else:
        L += [gb, nb]
    if pl and pl["layer"] == "front":
        L.append(pillow_svg(pl, t))
    if cp and (cp[0] == "hang" or (cp[0] == "flat" and t < T_CASE_LAND - 0.05)):
        L.append(case_svg(cp, t))
    L += [gh, nh]
    L.append(feathers_svg(t, False))
    if lf and t < T_FL_LAND:
        L.append(f'<circle cx="{lf[0]:.1f}" cy="{lf[1]:.1f}" r="46" fill="url(#moonglow)"/>')
        L.append(f'<g transform="translate({lf[0]:.1f} {lf[1]:.1f}) rotate({lf[2]:.0f}) scale(1.8)">{FEATHER}</g>')
        L.append(glint(lf[0] + 20, lf[1] - 20, seg(t, T_SHAKE1, T_SHAKE1 + 0.4), 0.8))

    FX = []
    if t < 0.3:
        FX.append(speed_lines(g["x"] - 120, g["y"], 0, 0.8))
        FX.append(speed_lines(n["x"] + 110, n["y"], 180, 0.8))
    FX.append(impact(PCX, MY - 88, seg(t, T_SLAP, T_SLAP + 0.24)))
    FX.append(bolt(g["x"] + 70, g["y"] - 10, n["x"] - 50, n["y"] - 10, seg(t, T_GL0, T_GL1), t))
    FX.append(impact(PCX, MY - 130, seg(t, T_RIP1, T_RIP1 + 0.22), "#ffffff"))
    FX.append(dust(GSX, MY - 20, seg(t, T_GHOP1, T_GHOP1 + 0.4), 0.8))
    if T_GHOP1 + 0.3 < t < T_YANK:
        FX.append(zzz(g["x"] + 80, g["y"] - 120, t, seg(t, 3.15, 3.35)))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "!", seg(t, T_NIDEA, T_NIDEA + 0.5), "#ffb020"))
    if T_YANK <= t < T_YANK + 0.22:
        FX.append(speed_lines(pill(t)["x"] - 140, pill(t)["y"], 0, 0.9))
    FX.append(impact(GSX, MY - 10, seg(t, T_GDROP, T_GDROP + 0.26), "#ffffff"))
    FX.append(heart(n["x"] + 70, n["y"] - NR - 10, seg(t, T_HEART, T_HEART + 0.8)))
    if T_WHIP0 <= t < T_WHUMP:
        FX.append(speed_lines(pill(t)["x"], pill(t)["y"] - 40, 60 if t > T_WHIPTOP else -60, 0.8))
    FX.append(impact(NSX, NYs - NR - 10, seg(t, T_WHUMP, T_WHUMP + 0.26)))
    if T_WHUMP < t < T_SPIN1:
        FX.append(speed_lines(n["x"] - 120, n["y"] + 40, 200, 0.6 * (1 - seg(t, T_WHUMP, T_SPIN1))))
        FX.append(speed_lines(n["x"] + 120, n["y"] - 30, 20, 0.6 * (1 - seg(t, T_WHUMP, T_SPIN1))))
    for j in (J1, J2):
        FX.append(dust(NSX + 10, MY - 10, seg(t, j[1], j[1] + 0.35), 0.8, "#e6eeff", "#9fb0d8"))
    if T_LAUNCH <= t < T_TOP:
        FX.append(speed_lines(g["x"], g["y"] + 150, 270, 0.8))
        FX.append(speed_lines(n["x"], n["y"] + 140, 270, 0.8))
    if T_TOP <= t < T_BURST:
        FX.append(sweat(g["x"] - 60, g["y"] - 80, seg(t, T_TOP + 0.1, T_TOP + 0.5), 0.9))
        FX.append(sweat(n["x"] + 50, n["y"] - 70, seg(t, T_TOP + 0.25, T_TOP + 0.65), 0.8))
    bx, by = burst_xy()
    FX.append(impact(bx, by, seg(t, T_BURST, T_BURST + 0.35), "#ffffff"))
    FX.append(dust(bx, by + 20, seg(t, T_BURST, T_BURST + 0.6), 2.0, "#ffffff", "#c9c2ea"))
    FX.append(impact(GEND, MY - 10, seg(t, T_FALL1, T_FALL1 + 0.25), "#ffffff"))
    FX.append(impact(NEND, MY - 10, seg(t, T_FALL1 + 0.03, T_FALL1 + 0.28), "#ffffff"))
    FX.append(symbol(n["x"] + 6, n["y"] - NR - 60, "?", seg(t, T_CASE_LAND + 0.1, T_CASE_LAND + 0.7), "#ffb020"))
    FX.append(symbol(g["x"] + 40, g["y"] - GR - 50, "!", seg(t, T_SHAKE1, T_SHAKE1 + 0.45), "#e8453a"))
    FX.append(impact(g["x"] - 40, g["y"] - GR + 10, seg(t, T_CLONK_G, T_CLONK_G + 0.22)))
    FX.append(impact(n["x"] + 34, n["y"] - NR + 10, seg(t, T_CLONK_N, T_CLONK_N + 0.22)))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    pct, bt = pct_at(t)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/>{white_flash(seg(t, T_BURST, T_BURST + 0.3))}</svg>')
    return overlay(svg, hook_title(t + 0.12, "Bedtime, but there's", "ONLY 1 PILLOW!"),
                   counter(t, pct, "PILLOW", y=575, bump_t=bt))


# ================================================================ sound
def build_sfx():
    sfx(0.0, "whoosh", 0.7, 1.1); sfx(0.03, "zoom", 0.45, 1.2)
    sfx(T_LAND, "sofa_spring", 0.9, 1.0); sfx(T_LAND + 0.03, "sofa_spring", 0.7, 1.25)
    sfx(T_SLAP, "slap", 1.0, 1.0); sfx(T_SLAP + 0.02, "slap", 0.8, 1.3); sfx(T_SLAP + 0.03, "pillow", 0.5, 1.3)
    sfx(T_GL0, "zap", 0.8, 1.0); sfx(T_GL0 + 0.05, "suspense", 0.35, 1.2)
    for k in range(5):
        sfx(T_SLAP + 0.15 + k * 0.21, "strain", 0.4 + 0.06 * k, 1.0 + 0.15 * (k % 2))
    sfx(1.2, "stretch", 0.6, 1.0)
    sfx(T_RIP1, "seam_rip", 1.0, 1.0); sfx(T_RIP1 + 0.02, "poof", 0.7, 1.2); sfx(T_RIP1 + 0.05, "flutter", 0.5, 1.2)
    sfx(T_SNAP, "whoosh", 0.6, 1.2); sfx(T_SNAP + 0.04, "yelp", 0.5, 1.7)
    sfx(2.0, "squeak", 0.4, 1.4); sfx(2.22, "thud", 0.6, 1.4)
    sfx(T_GHOP0, "hop", 0.6, 0.9); sfx(T_GHOP1, "pillow", 1.0, 1.0); sfx(T_GHOP1 + 0.02, "poof", 0.4, 1.4)
    sfx(2.6, "yawn", 0.5, 0.9); sfx(3.2, "snore", 0.45, 1.0)
    sfx(T_NIDEA, "ding", 0.8, 1.45)
    for k in range(4):
        sfx(T_TIP0 + k * 0.155, "tiptoe", 0.55, 1.2 + 0.1 * (k % 2))
    sfx(T_GRAB, "crinkle", 0.4, 1.2)
    sfx(T_YANK, "whoosh", 0.9, 1.4); sfx(T_YANK + 0.01, "zip", 0.7, 1.2); sfx(T_YANK + 0.03, "poof", 0.6, 1.1); sfx(T_YANK + 0.05, "flutter", 0.5, 1.0)
    sfx(T_GDROP, "thud", 1.1, 0.8); sfx(T_GDROP + 0.02, "sofa_spring", 0.7, 0.8); sfx(T_GDROP + 0.1, "tweet", 0.5, 1.3)
    sfx(T_NHOP0, "hop", 0.5, 1.4); sfx(T_NHOP1, "pillow", 0.8, 1.3)
    sfx(T_HEART, "pop", 0.5, 1.5); sfx(T_HEART + 0.05, "kiss", 0.4, 1.2)
    sfx(T_GRED, "grumble", 1.0, 1.0); sfx(T_GRED + 0.15, "steam", 0.9, 1.0)
    for k in range(3):
        sfx(T_STOMP0 + 0.05 + k * 0.153, "thud", 0.5, 1.1 + 0.05 * k)
    sfx(T_WHIP0, "whoosh", 0.9, 0.8); sfx(T_WHIP0 + 0.02, "gasp", 0.5, 1.6); sfx(T_WHIPTOP, "whoosh", 0.8, 1.0)
    sfx(T_WHUMP, "pillow", 1.2, 0.85); sfx(T_WHUMP + 0.01, "bonk", 0.5, 1.2); sfx(T_WHUMP + 0.03, "poof", 0.8, 0.9)
    sfx(T_WHUMP + 0.06, "flutter", 0.6, 0.9); sfx(T_WHUMP + 0.08, "spin_up", 0.6, 1.4); sfx(T_WHUMP + 0.3, "plate_spin", 0.5, 1.3)
    sfx(6.45, "laugh", 0.9, 0.85); sfx(6.8, "laugh", 0.6, 0.8)
    sfx(T_GSIT1, "pillow", 0.7, 1.1); sfx(7.35, "tweet", 0.4, 1.5)
    sfx(T_NANG, "grumble", 0.5, 1.7); sfx(T_NANG + 0.1, "steam", 0.4, 1.6)
    sfx(J1[0], "hop", 0.7, 1.3); sfx(J1[1], "sofa_spring", 1.0, 1.1); sfx(J1[1] + 0.02, "boing", 0.7, 1.0); sfx(J1[1] + 0.05, "gasp", 0.4, 0.9)
    sfx(J2[1], "sofa_spring", 1.1, 0.8); sfx(J2[1] + 0.01, "boing", 1.0, 0.7); sfx(J2[1] + 0.03, "sproing", 0.8, 0.9)
    sfx(T_LAUNCH + 0.05, "launch", 0.8, 1.0); sfx(T_LAUNCH + 0.08, "yelp", 0.5, 1.5); sfx(T_LAUNCH + 0.1, "whoosh", 0.6, 0.9)
    sfx(T_TOP, "slap", 0.7, 1.2); sfx(T_TOP + 0.02, "slap", 0.6, 1.4)
    for k in range(3):
        sfx(T_TOP + 0.1 + k * 0.18, "strain", 0.5 + 0.1 * k, 1.1 + 0.1 * k)
    sfx(T_TOP + 0.2, "stretch", 0.7, 1.2)
    sfx(T_BURST, "feather_burst", 1.3, 1.0); sfx(T_BURST + 0.01, "blast", 0.5, 1.4); sfx(T_BURST + 0.02, "seam_rip", 0.6, 1.3)
    sfx(T_BURST + 0.1, "flutter", 0.6, 0.9)
    sfx(T_BURST + 0.15, "fall_whistle", 0.5, 1.2)
    sfx(T_FALL1, "thud", 1.1, 0.8); sfx(T_FALL1 + 0.03, "sofa_spring", 0.8, 0.9); sfx(T_FALL1 + 0.05, "thud", 0.7, 1.2)
    for k in range(4):
        sfx(10.8 + k * 0.42, "flutter", 0.22, 0.8 + 0.1 * k)
    sfx(T_CASE_LAND, "paper_slide", 0.4, 1.3); sfx(T_CASE_LAND + 0.12, "blip_down", 0.5, 1.0)
    sfx(T_PICK1 - 0.1, "crinkle", 0.4, 1.0)
    sfx(T_SHAKE0, "flutter", 0.8, 1.1); sfx(T_SHAKE0 + 0.25, "flutter", 0.8, 1.2)
    sfx(T_SHAKE1 - 0.05, "pop", 0.6, 1.6); sfx(T_SHAKE1 + 0.05, "shine", 0.5, 1.6)
    for k in range(3):
        sfx(T_SHAKE1 + 0.5 + k * 0.4, "flutter", 0.15, 1.6)
    sfx(T_FL_LAND, "tink", 0.35, 1.8)
    sfx(T_LOOK, "blip_down", 0.5, 0.8)
    sfx(T_DROP + 0.14, "paper_slide", 0.35, 1.2)
    sfx(T_FLOP, "whoosh", 0.5, 0.9)
    sfx(T_CLONK_G, "bonk", 1.1, 0.75); sfx(T_CLONK_G + 0.01, "clank", 0.5, 0.6)
    sfx(T_CLONK_N, "bonk", 1.0, 1.05); sfx(T_CLONK_N + 0.01, "clank", 0.4, 0.8)
    sfx(T_CLONK_N + 0.15, "tweet", 0.6, 1.2); sfx(16.6, "tweet", 0.4, 1.4)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
