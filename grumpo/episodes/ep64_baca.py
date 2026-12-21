"""Grumpo & Nibbo — Episode 64: Who Fits Down the Chimney? (snowy roof + cutaway house, Christmas Eve, 60 fps).

Vertical cutaway of a house at night: snowy roof with ONE brick chimney and a satellite dish on top, the chimney
shaft in section, and the warm living room below (tree, fireplace, a steaming mug of cocoa, front door).
'1 thing, 2 people' - two Santas, one chimney. Structure A (3 tries + final), ending: Nibbo wins.
  0. Both leap onto the rim at once, bonk, shove. Grumpo snatches Nibbo's Santa hat and flings it away; Nibbo dives after it.
  1. Grumpo cannonballs into the chimney: THOOMP - stuck like a cork. Nibbo comes back and laughs.
     Try 1: Nibbo pulls him out by the hat - it stretches like elastic, slips, TWANG over Grumpo's eyes; Nibbo lands in
     the satellite dish, which bends and catapults him onto Grumpo's head.
  2. Try 2: that pushed him a notch deeper! Stomp, stomp, STOMP - Grumpo squeaks down and jams halfway, sausage-shaped.
  3. Try 3: a giant snowball down the shaft - Grumpo's bottom pops out of the fireplace; his arm gropes for the cocoa,
     two centimetres short.
  4. Final: Nibbo simply uses the front door (it was open). He takes the cocoa from under the groping hand, the hand pats
     his face, Nibbo tickles the purple bottom - Grumpo giggles loose, WHUMP, soot-black, and the snowball gives him a
     white Santa beard. Cheers.
Hook: "Can Grumpo fit down" / "THE CHIMNEY?"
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


# ================================================================ EPISODE 64 — scene
W, H, FPS, DUR = 1080, 1920, 60, 20.0
EV = []

ROOF = 1180.0                   # snow top (contact)
CAP = 930.0                     # chimney rim top
CEIL = 1250.0
OPEN = 1420.0                   # firebox opening top
FLOOR = 1670.0
CX = 440.0                      # chimney centre
SW = 95.0                       # shaft half width
GY_R, NY_R = ROOF - GR + 6, ROOF - NR + 6
GY_C, NY_C = CAP - GR + 2, CAP - NR + 2
NY_F, GY_F = FLOOR - NR + 4, FLOOR - GR - 8
DISH = (880.0, ROOF)
MUG0 = (704.0, 1512.0)
NSX, NSY = 0.79, 1.26           # Grumpo squeezed in the shaft

# ---------------------------------------------------------------- timeline
T_BONK = 0.36
T_SNATCH = 1.05
T_FLING = 1.42
T_NDIVE0, T_NDIVE1 = 1.52, 2.00
T_GRUB = 1.75
T_GJ0, T_GJ1 = 2.30, 2.86        # cannonball
T_NBACK0, T_NBACK1 = 3.55, 3.95
T_LAUGH1 = 4.85
T_HOPR0, T_HOPR1 = 4.85, 5.15
T_PULL0, T_PULL1 = 5.30, 6.42
T_FLYD = 6.58                    # hits the dish
T_DISHR = 6.92                   # dish springs back
T_ST1 = 7.45
T_IDEA = 7.58
T_ST2 = 8.38
T_ST3 = 9.10
T_JAM1 = 9.42
T_NP = 9.45                      # Nibbo lands on the rim, peeks
T_NDN0, T_NDN1 = 10.30, 10.62    # down to roll a snowball
T_BALL0, T_BALL1 = 10.62, 11.16
T_UP0, T_UP1 = 11.24, 11.58
T_DROPB = 11.74
T_PLOP = 11.98
T_OUT = 12.36
T_ARM = 12.62
T_NOFF0, T_NOFF1 = 13.10, 13.62
T_DOOR0, T_DOOR1 = 13.98, 14.20
T_NIN0, T_NIN1 = 14.12, 14.46
T_TAKE = 14.80
T_SIP0, T_SIP1 = 15.05, 15.85
T_PATF = 16.05                   # the hand finds Nibbo's face
T_FREEZE = 16.55
T_TICK0, T_TICK1 = 16.80, 17.60
T_WHUMP = 17.86
T_CLEAR = 18.25
T_SNOWF = 18.72
T_CHEER = 19.05

DX = 660.0                      # Nibbo's standing spot on the roof


# ---------------------------------------------------------------- Santa hat
def santa(x, y, r, rot=0.0, sx=1.0, sy=1.0, tip=None, dy=0.0, soot=False, flat=1.0, k=1.0, wd=1.0):
    """tip: world coords of the stretched tip (then rot/sx/sy are ignored), dy: band pulled down, flat: height factor."""
    red, dk = ("#4a2a34", "#33202a") if soot else ("#e23b3b", "#b0232c")
    wh = "#b9b2c4" if soot else "#ffffff"
    wsh = "#8d869a" if soot else "#dfe6f4"
    by = -0.74 * r + dy
    hw = 0.68 * r * wd
    if tip is None:
        tx, ty = 0.86 * r, by - 0.50 * r * flat
        c = (f"M{-hw:.1f} {by:.1f} C {-hw*0.9:.1f} {by-0.62*r*flat:.1f} {-0.1*r:.1f} {by-1.02*r*flat:.1f} {0.34*r:.1f} {by-0.92*r*flat:.1f} "
             f"C {0.62*r:.1f} {by-0.88*r*flat:.1f} {0.82*r:.1f} {by-0.72*r*flat:.1f} {tx:.1f} {ty:.1f} "
             f"C {0.62*r:.1f} {by-0.62*r*flat:.1f} {0.55*r:.1f} {by-0.4*r*flat:.1f} {hw:.1f} {by:.1f}Z")
        fold = f'<path d="M{0.30*r:.1f} {by-0.86*r*flat:.1f} Q {0.24*r:.1f} {by-0.5*r*flat:.1f} {0.4*r:.1f} {by-0.2*r*flat:.1f}" fill="none" stroke="{dk}" stroke-width="7" stroke-linecap="round"/>'
        head = f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*k:.3f} {sy*k:.3f})">'
    else:
        tx, ty = tip[0] - x, tip[1] - y
        L = math.hypot(tx, ty - by)
        nx, ny = -(ty - by) / (L + 1e-6), tx / (L + 1e-6)
        ax, ay = 0.05 * r, by - 0.86 * r          # dome top, then a thin elastic strand to the tip
        qx, qy = 0.56 * r, by - 0.50 * r
        c = (f"M{-hw:.1f} {by:.1f} C {-hw*0.95:.1f} {by-0.55*r:.1f} {-0.4*r:.1f} {by-0.84*r:.1f} {ax:.1f} {ay:.1f} "
             f"C {ax+0.45*r:.1f} {ay-0.02*r:.1f} {lerp(ax,tx,0.4):.1f} {lerp(ay,ty,0.4)-6:.1f} {tx-nx*8:.1f} {ty-ny*8:.1f} L{tx+nx*8:.1f} {ty+ny*8:.1f} "
             f"C {lerp(qx,tx,0.35):.1f} {lerp(qy,ty,0.35)+4:.1f} {qx+0.05*r:.1f} {qy+0.05*r:.1f} {hw:.1f} {by:.1f}Z")
        L = 0
        fold = f'<path d="M{lerp(ax,tx,0.3):.1f} {lerp(ay,ty,0.34):.1f} L{lerp(ax,tx,0.9):.1f} {lerp(ay,ty,0.91):.1f}" stroke="{dk}" stroke-width="5" stroke-linecap="round" stroke-dasharray="26 18"/>'
        head = f'<g transform="translate({x:.1f} {y:.1f})">'
    band = (f'<path d="M{-hw-8:.1f} {by+4:.1f} Q 0 {by-0.24*r:.1f} {hw+8:.1f} {by+4:.1f}" fill="none" stroke="{OL}" stroke-width="{0.30*r:.1f}" stroke-linecap="round"/>'
            f'<path d="M{-hw-8:.1f} {by+4:.1f} Q 0 {by-0.24*r:.1f} {hw+8:.1f} {by+4:.1f}" fill="none" stroke="{wsh}" stroke-width="{0.30*r-10:.1f}" stroke-linecap="round"/>'
            f'<path d="M{-hw-8:.1f} {by+1:.1f} Q 0 {by-0.24*r-3:.1f} {hw+6:.1f} {by+1:.1f}" fill="none" stroke="{wh}" stroke-width="{0.30*r-18:.1f}" stroke-linecap="round"/>')
    pom = (f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{0.17*r:.1f}" fill="{wh}" stroke="{OL}" stroke-width="5"/>'
           f'<path d="M{tx-0.08*r:.1f} {ty+0.07*r:.1f} q{0.08*r:.1f} {0.05*r:.1f} {0.15*r:.1f} -{0.02*r:.1f}" fill="none" stroke="{wsh}" stroke-width="4" stroke-linecap="round"/>')
    return (head + f'<path d="{c}" fill="{red}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>' + fold + band + pom + '</g>')


# ---------------------------------------------------------------- Grumpo in the chimney
def chim_y(t):
    """body centre while Grumpo is in the chimney."""
    if t < T_GJ1:
        return GY_C
    if t < T_ST1:
        k = t - T_GJ1
        y = 846 + 22 * math.exp(-7 * k) * math.cos(26 * k)
        if T_PULL0 < t < T_PULL1:
            y -= 16 * eio(seg(t, T_PULL0, T_PULL1))
        return y
    if t < T_ST2:
        return lerp(846, 888, eout(seg(t, T_ST1, T_ST1 + 0.16)))
    if t < T_ST3:
        return lerp(888, 936, eout(seg(t, T_ST2, T_ST2 + 0.16)))
    if t < T_PLOP:
        return lerp(936, 1112, eback(seg(t, T_ST3, T_JAM1), 0.9))
    if t < T_WHUMP - 0.26:
        y = lerp(1112, 1286, eback(seg(t, T_PLOP, T_OUT), 0.9))
        if t > T_TICK0:
            y += 5 * math.sin(t * 46) + 12 * seg(t, T_TICK0 + 0.3, T_TICK1)
        return y
    return lerp(1298, GY_F, ein(seg(t, T_WHUMP - 0.26, T_WHUMP)))


def bulge_y(t):
    """centre of the wide bottom hanging out of the fireplace (Grumpo is stretched like a sausage)."""
    y = chim_y(t)
    return y + lerp(26, 112, cl((y - 1190) / 90))


def dish_ang(t):
    """how far the dish bends (deg, + = to the right)."""
    if t < T_FLYD:
        return 0.0
    if t < T_DISHR:
        p = seg(t, T_FLYD, T_DISHR)
        return 52 * math.sin(min(1, p * 1.7) * math.pi / 2)
    k = t - T_DISHR
    return 52 * math.exp(-6 * k) * math.cos(24 * k)


def dish_c(t):
    a = math.radians(dish_ang(t))
    return DISH[0] + 190 * math.sin(a), DISH[1] - 190 * math.cos(a)


def base_s():
    return dict(x=0.0, y=0.0, rot=0.0, sx=1.0, sy=1.0, ex="grumpy", face=None, look=(0, 0), red=0.0, steam=0.0, stars=False,
                hands=None, hat=True, tip=None, hdy=0.0, hflat=1.0, chim=False, soot=False, layer="front")


def rest_h(x, y, r, k=1.0):
    return [(x - r * 0.98 * k, y + r * 0.42), (x + r * 0.98 * k, y + r * 0.42)]


def flail(x, y, t, r):
    return [(x - r * 1.12 + 14 * math.sin(t * 31), y - r * 0.4 + 18 * math.cos(t * 27)),
            (x + r * 1.12 + 14 * math.cos(t * 29), y - r * 0.5 + 18 * math.sin(t * 33))]


def pom_xy(s, r):
    """world position of the hat tip for an un-stretched hat."""
    a = math.radians(s["rot"])
    lx, ly = 0.86 * r * s["sx"], (-0.74 * r - 0.5 * r) * s["sy"]
    return s["x"] + lx * math.cos(a) - ly * math.sin(a), s["y"] + lx * math.sin(a) + ly * math.cos(a)


GPX, NPX = CX - 116, CX + 116     # perched on the rim, side by side


def pull_tip(t):
    p = eio(seg(t, T_PULL0, T_PULL1))
    j = 5 * math.sin(t * 38) * p
    return lerp(620, 806, p) + j, lerp(824, 960, p) + j * 0.5


# ---------------------------------------------------------------- states
def g_state(t):
    s = base_s()
    if t < T_BONK:
        p = seg(t, -0.12, T_BONK)
        x, y = arcp(p, (150, GY_R), (GPX, GY_C), 90)
        s.update(x=x, y=y, ex="angry", look=(1, 0), rot=14 * (1 - p), hands=[(x - 118, y - 60), (x + 124, y - 40)])
        return s
    if t < T_GJ0:
        x, y = GPX, GY_C
        sq = squash(t, T_BONK, 0.28, 0.24)
        push = 9 * math.sin((t - T_BONK) * 19) * (1 - seg(t, 0.95, 1.05))
        s.update(x=x + push, y=y, sx=sq[1] if t < 0.5 else 1, sy=sq[0] if t < 0.5 else 1, ex="angry", look=(1, 0),
                 rot=-6 + push * 0.5, red=0.4 * seg(t, 0.5, 1.0), hands=[(x - 96, CAP + 4), (CX - 10 + push, y + 30)])
        if t < 0.52:
            s["face"] = "ouch"
        if t >= 0.95:
            nb = n_state_pom(T_SNATCH)
            if t < T_SNATCH:
                q = eio(seg(t, 0.95, T_SNATCH))
                hr = (lerp(CX - 10, nb[0], q), lerp(y + 30, nb[1], q))
            elif t < T_FLING:
                q = eio(seg(t, T_SNATCH, 1.28))
                hr = (lerp(nb[0], x + 104, q), lerp(nb[1], y - 128, q))
                if t > 1.28:
                    q = eio(seg(t, 1.28, T_FLING))
                    hr = (lerp(x + 104, x + 150, q), lerp(y - 128, y - 150, q))
            else:
                q = eout(seg(t, T_FLING, T_FLING + 0.2))
                hr = (lerp(x + 150, x + 112, q), lerp(y - 150, y + 40, q))
            s.update(ex="smug", look=(1, -0.4), red=0.0, rot=lerp(-6, 10, seg(t, 1.28, T_FLING)) if t < 1.6 else lerp(10, 0, seg(t, 1.6, 1.75)), x=x,
                     hands=[(x - 96, CAP + 4), hr])
        if t > T_GRUB:
            q = eio(seg(t, T_GRUB, T_GRUB + 0.12))
            j = 12 * math.sin(t * 34)
            s["hands"] = [(lerp(x - 96, x - 18, q) + j, lerp(CAP + 4, y + 84, q)), (lerp(x + 112, x + 18, q) - j, lerp(y + 40, y + 80, q))]
            s["look"] = (0.8, 1)
        return s
    if t < T_GJ1:
        p = seg(t, T_GJ0, T_GJ1)
        x = lerp(GPX, CX, eio(cl(p * 1.5)))
        y = lerp(GY_C, 868, p) - 172 * 4 * p * (1 - p)
        s.update(x=x, y=y, face="laugh", rot=360 * eio(p), hands=[(x - 70, y + 96), (x + 70, y + 96)])
        return s
    # ------------ in the chimney
    y = chim_y(t)
    s.update(chim=True, x=CX, y=y)
    if t < T_NBACK1:
        sq = squash(t, T_GJ1, 0.35, 0.2)
        k = t - T_GJ1
        s.update(sx=sq[0], sy=sq[1], ex="shock", look=(0, 1), hands=flail(CX, y, t, GR))
        if t > 3.2:
            w = math.sin(t * 24)
            s.update(ex="angry", look=(0.3 * w, 0.4), rot=5 * w, red=0.45 * seg(t, 3.2, 3.6),
                     hands=[(CX - 142, CAP + 2), (CX + 142, CAP + 2)])
        return s
    if t < T_PULL0:
        w = math.sin(t * 5)
        s.update(ex="grumpy", look=(1, 0.2), red=0.85 * seg(t, 4.1, 4.5), steam=seg(t, 4.25, 4.45) * (1 - seg(t, 4.95, 5.15)),
                 hands=[(CX - 142, CAP + 2), (CX + 142, CAP + 2)], rot=2 * w)
        if t > 4.3:
            s["ex"] = "angry"
        return s
    if t < T_PULL1:
        p = eio(seg(t, T_PULL0, T_PULL1))
        s.update(ex="shock", look=(1, -0.4), rot=9 * p, sx=1 - 0.05 * p, sy=1 + 0.10 * p, tip=pull_tip(t),
                 hands=[(CX - 142, CAP + 2), (CX + 142, CAP + 2)])
        if p > 0.45:
            s["face"] = "ouch"
        return s
    if t < T_ST1:
        k = t - T_PULL1
        s.update(ex="grumpy", hdy=104 * eout(seg(t, T_PULL1, T_PULL1 + 0.1)) * (1 - eio(seg(t, 7.15, 7.32))),
                 rot=8 * math.exp(-5 * k) * math.cos(30 * k), hands=[(CX - 142, CAP + 2), (CX + 142, CAP + 2)])
        if t < T_PULL1 + 0.1:
            px, py = pull_tip(T_PULL1)
            q = seg(t, T_PULL1, T_PULL1 + 0.1)
            s["tip"] = (lerp(px, CX + 95, q), lerp(py, y - 60, q))
        if 6.65 < t < 7.1:
            s["hands"] = [(CX - 62, y - 26 + 4 * math.sin(t * 25)), (CX + 62, y - 26 - 4 * math.sin(t * 25))]
        if t > 7.2:
            s.update(ex="shock", look=(0.8, -1))
        return s
    if t < T_ST3:
        t0 = T_ST1 if t < T_ST2 else T_ST2
        sq = squash(t, t0, 0.3, 0.26)
        s.update(sx=sq[0], sy=sq[1], hflat=0.32 if t < t0 + 0.45 else lerp(0.32, 1.0, seg(t, t0 + 0.45, t0 + 0.6)),
                 hands=[(CX - 142, CAP + 2 + 4 * math.sin(t * 40)), (CX + 142, CAP + 2)])
        if t < t0 + 0.32:
            s["face"] = "ouch"
        else:
            s.update(ex="shock", look=(0, -1))
        return s
    if t < T_PLOP:
        s.update(ex="shock", look=(0, -0.6), hflat=0.7)
        if t < T_ST3 + 0.3:
            s["hflat"] = 0.32
        if t > 9.7:
            s.update(ex="angry", look=(0, -1), red=0.8 * seg(t, 9.7, 9.95), rot=1.5 * math.sin(t * 40) * (1 - seg(t, 10.4, 10.6)))
        if t > 10.8:
            s.update(ex="suspicious", look=(0, -1), red=0.8 * (1 - seg(t, 10.8, 11.1)), rot=0)
        if t > T_DROPB:
            s.update(ex="shock", look=(0, -1), red=0)
        return s
    if t < T_WHUMP - 0.26:
        s.update(face="ouch", hflat=0.32)
        if t > T_OUT + 0.15:
            s["face"] = None
            s.update(ex="grumpy", look=(0.6, 1), hflat=0.32)
        if t > T_ARM:
            s.update(ex="suspicious", look=(1, 0.8))
        if T_PATF <= t < T_TICK0:
            s.update(ex="shock", look=(1, 1), face=None)
        if t >= T_TICK0:
            s.update(face="laugh", rot=3 * math.sin(t * 40))
        return s
    # ------------ falls out, soot
    s.update(chim=False, soot=t > T_WHUMP - 0.1, hflat=0.85, look=(0.6, 0), layer="firebox")
    sq = squash(t, T_WHUMP, 0.35, 0.3)
    s.update(sx=sq[0], sy=sq[1], hands=rest_h(CX, y, GR, 0.97))
    if t < T_WHUMP:
        s.update(ex="shock", sx=0.94, sy=1.06)
    s["blink"] = 18.45 < t < 18.53 or 19.35 < t < 19.42
    return s


_NP = {}


def n_state_pom(t0):
    """Nibbo's pompom position at the snatch (cached)."""
    if t0 not in _NP:
        _NP[t0] = pom_xy(n_state(t0 - 1e-3), NR)
    return _NP[t0]


def n_state(t):
    s = base_s()
    s["ex"] = "happy"
    if t < T_BONK:
        p = seg(t, -0.12, T_BONK)
        x, y = arcp(p, (750, NY_R), (NPX, NY_C), 90)
        s.update(x=x, y=y, face="frown", look=(-1, 0), rot=-14 * (1 - p), hands=[(x - 116, y - 40), (x + 108, y - 60)])
        return s
    if t < T_NDIVE0:
        x, y = NPX, NY_C
        push = 9 * math.sin((t - T_BONK) * 19) * (1 - seg(t, 0.95, 1.05))
        s.update(x=x + push, y=y, face="frown" if t > 0.52 else "splat", look=(-1, 0), rot=6 + push * 0.5,
                 hands=[(CX + 14 + push, y + 34), (x + 92, CAP + 4)])
        if 0.62 < t < T_SNATCH:
            s["face"] = "strain"
        if t >= T_SNATCH:
            s.update(hat=False, face="wow", look=(-0.8, -1), x=x, rot=4)
            s["hands"] = [(x - 70, y - 100 + 8 * math.sin(t * 30)), (x + 60, y - 104 + 8 * math.cos(t * 30))] if t < T_FLING else [(x - 100, y + 20), (x + 100, y - 50)]
        if t >= T_FLING:
            s["look"] = (1, -0.6)
        return s
    if t < T_NBACK0:
        p = seg(t, T_NDIVE0, T_NDIVE1)
        x, y = arcp(p, (NPX, NY_C), (1180, 1080), 120)
        s.update(x=x + (400 if p >= 1 else 0), y=y, hat=False, face="wow", look=(1, -0.3), rot=70 * p, hands=[(x + 90, y - 70), (x + 118, y + 10)])
        return s
    if t < T_HOPR0:
        p = seg(t, T_NBACK0, T_NBACK1)
        x = lerp(1130, DX, eout(p))
        y = NY_R - 70 * abs(math.sin(math.pi * 2 * p))
        s.update(x=x, y=y, face="grin", look=(-1, -0.6), hands=[(x - 104, y - 20), (x + 104, y + 10)])
        if t > T_NBACK1:
            s.update(face="wow", look=(-1, -0.8))
        if t > T_NBACK1 + 0.22:
            j = abs(math.sin((t - T_NBACK1) * 19))
            s.update(face="joy", y=NY_R - 10 * j, rot=6 * math.sin(t * 19), hands=[(x - 128, y - 56), (x + 40, y + 74)])
        return s
    if t < T_PULL0:
        p = seg(t, T_HOPR0, T_HOPR1)
        x, y = lerp(DX, DX + 28, p), NY_R - 60 * math.sin(math.pi * cl(p))
        q = eio(seg(t, T_HOPR0, T_PULL0))
        tx, ty = pull_tip(T_PULL0)
        s.update(x=x, y=y, face="sly", look=(-1, -0.7), hands=[(lerp(x - 90, tx, q), lerp(y - 20, ty, q)), (lerp(x + 40, tx + 22, q), lerp(y + 60, ty + 12, q))])
        return s
    if t < T_PULL1:
        p = eio(seg(t, T_PULL0, T_PULL1))
        x = lerp(DX + 28, 842, p) + 3 * math.sin(t * 38)
        tx, ty = pull_tip(t)
        y = NY_R - 7 * abs(math.sin(t * 16))
        s.update(x=x, y=y, face="strain", look=(-1, 0), rot=16 * p, hands=[(tx - 6, ty - 8), (tx + 16, ty + 12)])
        return s
    if t < T_FLYD:
        p = seg(t, T_PULL1, T_FLYD)
        cx, cy = dish_c(T_FLYD)
        x, y = lerp(842, cx - 70, p), lerp(NY_R, cy, eout(p))
        s.update(x=x, y=y, face="wow", look=(-1, 0), rot=-30 * p, hands=flail(x, y, t, NR))
        return s
    if t < T_DISHR:
        cx, cy = dish_c(t)
        a = dish_ang(t)
        ar = math.radians(a)
        x, y = cx - 74 * math.cos(ar), cy - 74 * math.sin(ar)
        s.update(x=x, y=y, face="splat", rot=a - 20, sx=0.84, sy=1.1, hands=[(x - 40, y - 118), (x - 46, y + 112)])
        return s
    top = lambda tt: chim_y(tt) - GR - NR + 16
    if t < T_ST1:
        p = seg(t, T_DISHR, T_ST1)
        a = (dish_c(T_DISHR)[0] - 60, dish_c(T_DISHR)[1] - 50)
        x, y = arcp(p, a, (CX, top(T_ST1)), 150)
        s.update(x=x, y=y, face="wow", look=(-1, 0.3), rot=-360 * p, hands=flail(x, y, t, NR))
        return s
    if t < T_ST2:
        J0 = T_ST1 + 0.42
        sq = squash(t, T_ST1, 0.3, 0.3)
        if t < J0:
            x, y = CX, top(t) + 6
            s.update(x=x, y=y, sx=sq[0], sy=sq[1], face="wow" if t < T_IDEA else "sly", look=(0, 1), hands=rest_h(x, y, NR))
            if t > T_IDEA:
                s["hands"] = [(x - 24 + 8 * math.sin(t * 30), y + 50), (x + 24 - 8 * math.sin(t * 30), y + 54)]
        else:
            p = seg(t, J0, T_ST2)
            x, y = CX, lerp(top(J0), top(T_ST2), p) - 80 * 4 * p * (1 - p)
            s.update(x=x, y=y, face="grin", look=(0, 1), sx=1 - 0.08 * math.sin(math.pi * p), sy=1 + 0.1 * math.sin(math.pi * p), hands=[(x - 112, y - 50), (x + 112, y - 50)])
        return s
    if t < T_ST3:
        J0 = T_ST2 + 0.12
        if t < J0:
            sq = squash(t, T_ST2, 0.24, 0.3)
            s.update(x=CX, y=top(t) + 6, sx=sq[0], sy=sq[1], face="joy", hands=rest_h(CX, top(t), NR))
        else:
            p = seg(t, J0, T_ST3)
            x, y = CX, lerp(top(J0), top(T_ST3), p) - 150 * 4 * p * (1 - p)
            s.update(x=x, y=y, face="frown" if p > 0.5 else "joy", look=(0, 1), hands=[(x - 112, y - 56), (x + 112, y - 56)],
                     sx=1.0 if p < 0.6 else 0.92, sy=1.0 if p < 0.6 else 1.12)
        return s
    if t < T_NP:
        p = seg(t, T_ST3, T_NP)
        x, y = arcp(p, (CX, top(T_ST3)), (NPX + 18, NY_C), 60)
        s.update(x=x, y=y, face="joy", rot=20 * p, hands=[(x - 110, y - 40), (x + 110, y - 50)])
        return s
    if t < T_NDN0:
        x, y = NPX + 18, NY_C
        q = eio(seg(t, T_NP, T_NP + 0.2))
        s.update(x=x - 26 * q, y=y + 4 * q, rot=-26 * q, face="grin", look=(-1, 1), hands=[(CX + 62, CAP - 4), (x + 92, CAP + 6)])
        if t > 9.95:
            s["face"] = "sly"
        return s
    if t < T_NDN1:
        p = seg(t, T_NDN0, T_NDN1)
        x, y = arcp(p, (NPX - 8, NY_C), (DX + 30, NY_R), 60)
        s.update(x=x, y=y, face="grin", rot=-26 * (1 - p), hands=[(x - 100, y - 50), (x + 110, y - 50)])
        return s
    if t < T_UP0:
        x, y = DX + 30, NY_R
        b = ball_xy(t)
        s.update(x=x, y=y + (8 if t > T_BALL1 else 0), sx=1.0 if t < T_BALL1 else 1.05, sy=1.0 if t < T_BALL1 else 0.92, face="strain" if t > T_BALL1 - 0.1 else "grin", look=(0.6, 1) if t < 10.95 else (0, -1),
                 hands=[(b[0] - b[2] * 0.75, b[1] + b[2] * 0.6), (b[0] + b[2] * 0.75, b[1] + b[2] * 0.6)])
        return s
    if t < T_UP1:
        p = seg(t, T_UP0, T_UP1)
        x, y = arcp(p, (DX + 30, NY_R), (NPX + 24, NY_C), 70)
        b = ball_xy(t)
        s.update(x=x, y=y, face="strain", hands=[(b[0] - 66, b[1] + 54), (b[0] + 66, b[1] + 54)])
        return s
    if t < T_NOFF0:
        x, y = NPX + 24, NY_C
        s.update(x=x, y=y, face="grin", look=(-1, 1), rot=-12)
        if t < T_DROPB:
            b = ball_xy(t)
            s["hands"] = [(b[0] - 20, b[1] + 84), (b[0] + 74, b[1] + 44)]
        else:
            q = eio(seg(t, T_DROPB, T_DROPB + 0.2))
            s["hands"] = [(lerp(CX + 20, CX + 66, q), lerp(y - 60, CAP - 4, q)), (x + 90, CAP + 6)]
        if t > 12.75:
            s.update(face="sly", look=(1, 0.6), rot=0, hands=rest_h(x, y, NR))
        return s
    if t < T_DOOR0:
        p = seg(t, T_NOFF0, T_NOFF1)
        x, y = arcp(p, (NPX + 24, NY_C), (1130, 1190), 130)
        s.update(x=x + (400 if p >= 1 else 0), y=y, face="grin", rot=30 * p, hands=[(x - 90, y - 70), (x + 90, y - 70)])
        return s
    # ------------ in the room
    ctr = (815.0, NY_F)
    if t < T_NIN1:
        p = seg(t, T_NIN0, T_NIN1)
        x = lerp(1010, ctr[0], eio(p))
        s.update(x=x, y=ctr[1] - 40 * math.sin(math.pi * p), face="grin", look=(-1, 0), hands=[(x - 90, ctr[1] - 60), (x + 104, ctr[1] + 20)], layer="door" if x > 850 else "front")
        return s
    x, y = ctr
    s.update(x=x, y=y, face="sly", look=(-1, 0.1), hands=rest_h(x, y, NR))
    if t < T_TAKE + 0.2:
        q = eio(seg(t, T_NIN1 + 0.06, T_TAKE))
        m = mug_xy(t)
        s["hands"] = [(lerp(x - 108, m[0] + 34, q), lerp(y + 46, m[1] + 4, q)), (x + 108, y + 46)]
        return s
    m = mug_xy(t)
    s["hands"] = [(m[0] - 40, m[1] + 8), (m[0] + 42, m[1] + 8)]
    if t < T_PATF:
        s.update(face="bliss", rot=0)
        if T_SIP0 <= t < T_SIP1:
            s.update(face="content", rot=-5)
        return s
    if t < T_TICK0:
        s.update(face="eyes" if t > T_FREEZE - 0.25 else "splat", look=(-1, 0), sx=0.97)
        if t > T_FREEZE + 0.08:
            s.update(face="sly", look=(-1, -0.2))
        return s
    if t < T_TICK1:
        q = eio(seg(t, T_TICK0, T_TICK0 + 0.14))
        s.update(x=lerp(x, x - 46, q), face="joy" if t > T_TICK0 + 0.25 else "sly", look=(-1, 0))
        s["hands"] = [(lerp(m[0] - 40, CX + 80 + 8 * math.sin(t * 44), q), lerp(m[1], 1496 + 10 * math.cos(t * 38), q)), (m[0] + 36, m[1] + 8)]
        return s
    q = eio(seg(t, T_TICK1, T_TICK1 + 0.15))
    s.update(x=lerp(x - 46, x, q), face="wow", look=(-1, 0), hands=[(x - 104, y + 40), (m[0] + 36, m[1] + 8)])
    if t > T_CLEAR:
        s.update(face="grin", look=(-1, 0))
    if t > T_CHEER - 0.1:
        s.update(face="wink", rot=-6 * eio(seg(t, T_CHEER - 0.1, T_CHEER + 0.1)), hands=[(x - 104, y + 40), (m[0] + 38, m[1] + 8)])
    return s


# ---------------------------------------------------------------- props over time
def mug_xy(t):
    """mug centre + tilt."""
    if t < T_TAKE:
        return MUG0[0], MUG0[1], 0
    hold = (815.0, NY_F + 78)
    if t < T_SIP0:
        p = eio(seg(t, T_TAKE, T_SIP0 - 0.05))
        x, y = arcp(p, MUG0, hold, 30)
        return x, y, 0
    if t < T_SIP1:
        p = math.sin(math.pi * cl(seg(t, T_SIP0, T_SIP1) * 1.0))
        return hold[0] - 6 * p, hold[1] - 36 * min(1, p * 1.6), 16 * min(1, p * 1.6)
    if t < T_TICK0:
        return hold[0], hold[1], 0
    q = eio(seg(t, T_TICK0, T_TICK0 + 0.14))
    side = (870.0, NY_F + 60)
    x, y = lerp(hold[0], side[0], q), lerp(hold[1], side[1], q)
    if t > T_CHEER - 0.1:
        k = eback(seg(t, T_CHEER - 0.1, T_CHEER + 0.15))
        x, y = lerp(x, 884, k), lerp(y, NY_F - 40, k)
    return x, y, 0


def ball_xy(t):
    """big snowball: (x, y, r) or None."""
    if t < T_BALL0:
        return None
    if t < T_BALL1:
        p = seg(t, T_BALL0, T_BALL1)
        r = lerp(22, 88, eout(cl(p * 1.5)))
        q = eio(seg(p, 0.55, 1))
        return lerp(DX + 140 - 50 * p, DX + 30, q), lerp(ROOF - r + 4, NY_R - NR - r + 14, q), r
    if t < T_UP0:
        return DX + 30, NY_R - NR - 74 + 6 * math.sin(t * 40), 88
    if t < T_UP1:
        p = seg(t, T_UP0, T_UP1)
        x, y = arcp(p, (DX + 30, NY_R - NR - 74), (CX + 34, CAP - 200), 40)
        return x, y, 88
    if t < T_DROPB:
        p = eio(seg(t, T_UP1, T_DROPB))
        return lerp(CX + 34, CX, p), CAP - 200, 88
    if t < T_PLOP:
        p = ein(seg(t, T_DROPB, T_PLOP)) * 0.5 + seg(t, T_DROPB, T_PLOP) * 0.5
        return CX, lerp(CAP - 200, bally(T_PLOP), p), 88
    if t < T_TICK1 + 0.55:
        return CX, bally(t), 88
    if t < T_SNOWF:
        p = ein(seg(t, T_TICK1 + 0.55, T_SNOWF))
        return CX, lerp(bally(T_TICK1), GY_F - GR - 40, p), 88
    return None


def bally(t):
    return chim_y(min(t, T_TICK1)) - 150 - 74


def nhat_fly(t):
    """Nibbo's hat after the snatch: (x, y, rot) of an imaginary head centre."""
    if not (T_SNATCH <= t < T_NBACK0):
        return None
    if t < T_FLING:
        h = g_state(t)["hands"][1]
        return h[0] + 14, h[1] + 66, 12 * math.sin(t * 22), "held"
    p = seg(t, T_FLING, T_FLING + 0.55)
    x, y = arcp(p, (GPX + 164, GY_C - 84), (1250, 860), 90)
    return x, y, 620 * p, "fly"


def glove(t):
    """Grumpo's groping hand in the room: (x, y) or None."""
    if t < T_ARM or t > T_WHUMP - 0.2:
        return None
    rx, ry = CX + 105, 1486
    if t < T_ARM + 0.3:
        p = eout(seg(t, T_ARM, T_ARM + 0.3))
        return lerp(rx, 596, p), lerp(ry, 1478, p)
    if t < T_TAKE + 0.1:
        k = t - T_ARM - 0.3
        reach = eio(seg(t, 13.0, 13.4)) * 34 - 12 * eio(seg(t, 13.5, 13.7)) + 22 * eio(seg(t, 14.5, 14.75))
        return 596 + reach + 9 * math.sin(k * 9), 1486 + 22 * math.sin(k * 6.5)
    if t < 15.95:
        # pats the empty table
        k = t - T_TAKE - 0.1
        q = eout(seg(k, 0, 0.12))
        return lerp(640, 684 + 22 * math.sin(k * 6), q), 1531 - 34 * abs(math.sin(k * 11))
    if t < T_FREEZE:
        q = eio(seg(t, 15.95, T_PATF + 0.05))
        k = max(0, t - T_PATF)
        return lerp(690, 742 + 10 * abs(math.sin(k * 20)), q), lerp(1520, 1556 - 22 * math.sin(k * 14), q)
    if t < T_TICK0:
        return 744, 1548
    q = eout(seg(t, T_TICK0, T_TICK0 + 0.15))
    return lerp(744, 640 + 26 * math.sin(t * 36), q), lerp(1548, 1500 + 40 * math.cos(t * 31), q)


# ================================================================ drawing: outside
rnd0 = random.Random(9)
STARS = [(rnd0.uniform(-150, 1200), rnd0.uniform(180, 1000), rnd0.uniform(1.6, 4), rnd0.uniform(0, 6)) for _ in range(70)]
FLAKES = [(rnd0.uniform(-100, 1180), rnd0.uniform(0, 1), rnd0.uniform(3, 8), rnd0.uniform(60, 130), rnd0.uniform(0, 6)) for _ in range(75)]


def sky_svg(t):
    o = [f'<rect x="-500" y="-600" width="2100" height="{ROOF+650:.0f}" fill="url(#skyn)"/>']
    for x, y, r, ph in STARS:
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff6cf" opacity="{0.55+0.4*math.sin(t*2.4+ph):.2f}"/>')
    o.append('<circle cx="835" cy="730" r="210" fill="url(#moonglow)"/><circle cx="835" cy="730" r="82" fill="#fff4c4" stroke="#e6cf8a" stroke-width="4"/>'
             '<circle cx="808" cy="708" r="15" fill="#eedc9c"/><circle cx="862" cy="752" r="21" fill="#eedc9c"/><circle cx="848" cy="694" r="9" fill="#eedc9c"/>')
    # distant snowy roofs with lit windows
    for k, (x, w, h, c) in enumerate([(-120, 230, 190, "#34406f"), (110, 190, 130, "#3b4a7e"), (560, 200, 150, "#34406f"), (740, 210, 105, "#3b4a7e"), (930, 260, 185, "#34406f")]):
        y = ROOF - h
        o.append(f'<rect x="{x}" y="{y:.0f}" width="{w}" height="{h+60}" fill="{c}"/><path d="M{x-22} {y+8:.0f} L{x+w/2:.0f} {y-88:.0f} L{x+w+22} {y+8:.0f}Z" fill="#c4d4f2"/>'
                 f'<path d="M{x-22} {y+8:.0f} L{x+w/2:.0f} {y-60:.0f} L{x+w+22} {y+8:.0f}Z" fill="#a9bbe2"/>')
        for q in range(2):
            on = (k + q) % 3 != 0
            o.append(f'<rect x="{x+w*0.22+q*w*0.36:.0f}" y="{y+34:.0f}" width="32" height="40" rx="3" fill="{"#ffd877" if on else "#26305a"}"/>')
    return "".join(o)


def snowfall(t):
    o = []
    for x, ph, r, v, w in FLAKES:
        y = 300 + ((ph * 900 + t * v) % 900)
        if y < ROOF - 6:
            o.append(f'<circle cx="{x + 18*math.sin(t*1.3+w):.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#ffffff" opacity="0.85"/>')
    return "".join(o)


def bricks(x0, y0, x1, y1, seed=1, bw=54, bh=26):
    rnd = random.Random(seed)
    o = [f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#8d3f35"/>']
    r = 0
    y = y0
    while y < y1:
        x = x0 - (bw / 2 if r % 2 else 0)
        while x < x1:
            a, b = max(x, x0), min(x + bw, x1)
            c = rnd.choice(["#c25a48", "#b85041", "#cb6a54", "#bd5646"])
            if b - a > 7:
                o.append(f'<rect x="{a+2:.1f}" y="{y+2:.1f}" width="{b-a-4:.1f}" height="{min(bh, y1-y)-4:.1f}" rx="4" fill="{c}"/>')
            x += bw
        y += bh
        r += 1
    return "".join(o)


def shaft_back():
    o = [f'<rect x="{CX-SW-4}" y="{CAP+10}" width="{2*SW+8}" height="{OPEN-CAP+6}" fill="url(#shaftg)"/>']
    y = CAP + 40
    r = 0
    while y < OPEN:
        o.append(f'<path d="M{CX-SW} {y:.0f} H{CX+SW}" stroke="#4d3b46" stroke-width="3"/>')
        for q in range(3):
            xx = CX - SW + 30 + q * 66 + (33 if r % 2 else 0)
            if xx < CX + SW - 4:
                o.append(f'<path d="M{xx:.0f} {y:.0f} v30" stroke="#4d3b46" stroke-width="3"/>')
        y += 30
        r += 1
    return "".join(o)


def chimney_front(t):
    o = []
    L, R = CX - SW, CX + SW
    for a, b, s in ((L - 40, L, 3), (R, R + 40, 4)):
        o.append(bricks(a, CAP + 20, b, OPEN, s, 40, 26))
        o.append(f'<rect x="{a}" y="{CAP+20}" width="{b-a}" height="{OPEN-CAP-20}" fill="none" stroke="{OL}" stroke-width="6"/>')
    # soft inner shade
    o.append(f'<rect x="{L+3}" y="{CAP+40}" width="16" height="{OPEN-CAP-40}" fill="#120c1a" opacity="0.28"/><rect x="{R-19}" y="{CAP+40}" width="16" height="{OPEN-CAP-40}" fill="#120c1a" opacity="0.28"/>')
    # rim cap (solid front lip) + snow on it
    o.append(f'<rect x="{L-60}" y="{CAP}" width="{2*SW+120}" height="44" rx="8" fill="#a9adbd" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{L-52}" y="{CAP+27}" width="{2*SW+104}" height="12" rx="5" fill="#858aa0"/>')
    for a, b in ((L - 64, L - 8), (R + 8, R + 64)):
        o.append(f'<path d="M{a} {CAP+9} Q {a-4} {CAP-11} {a+18} {CAP-10} Q {(a+b)/2} {CAP-18} {b-14} {CAP-9} Q {b+4} {CAP-8} {b} {CAP+8} q-9 11 -18 0 q-10 13 -20 0 q-9 8 -18 1Z" fill="#ffffff" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>')
    return "".join(o)


BULBS = ["#ff5a5a", "#ffd23c", "#5fd36a", "#5ab4ff", "#ff8fd0"]


def roof_svg(t):
    """snow + roof slab in section, with the gap for the chimney."""
    o = []
    gl, gr = CX - SW - 40, CX + SW + 40
    for a, b in ((-400, gl), (gr, 1500)):
        o.append(f'<rect x="{a}" y="{ROOF+20}" width="{b-a}" height="{CEIL-ROOF-14}" fill="#7d5138" stroke="{OL}" stroke-width="6"/>')
        o.append(f'<rect x="{a+3}" y="{ROOF+24}" width="{b-a-6}" height="12" fill="#5b6aa0"/>')
        x = a + 24
        while x < b - 20:
            o.append(f'<path d="M{x:.0f} {ROOF+42} v26" stroke="#5e3a28" stroke-width="6"/>')
            x += 68
        # snow blanket
        pts = [f"M{a} {ROOF+30}", f"L{a} {ROOF-2}"]
        x = a
        while x < b:
            n = min(x + 70, b)
            pts.append(f"Q {(x+n)/2:.0f} {ROOF-14 + 6*math.sin(x):.0f} {n:.0f} {ROOF-2}")
            x = n
        pts.append(f"L{b} {ROOF+26}")
        x = b
        while x > a:
            n = max(x - 46, a)
            pts.append(f"Q {(x+n)/2:.0f} {ROOF+44 + 9*math.sin(x*1.7):.0f} {n:.0f} {ROOF+26}")
            x = n
        o.append(f'<path d="{" ".join(pts)}Z" fill="#ffffff" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
        o.append(f'<rect x="{a+6}" y="{ROOF+12}" width="{b-a-12}" height="12" rx="6" fill="#d5e2f7"/>')
    return "".join(o)


def dish_svg(t):
    a = dish_ang(t)
    bx, by = DISH
    cx, cy = dish_c(t)
    pull = a / 52
    return (f'<path d="M{bx} {by+6} Q {bx} {by-100} {cx:.1f} {cy:.1f}" fill="none" stroke="{OL}" stroke-width="24" stroke-linecap="round"/>'
            f'<path d="M{bx} {by+6} Q {bx} {by-100} {cx:.1f} {cy:.1f}" fill="none" stroke="#98a2b8" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="M{bx-44} {by+8} q44 -34 88 0Z" fill="#6f7a92" stroke="{OL}" stroke-width="5"/>'
            f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({a-14:.1f}) scale(1.3)">'
            f'<path d="M-40 -112 Q {46+20*pull:.0f} 0 -40 112 Q {-6} 0 -40 -112Z" fill="#dfe5f0" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-40 -112 Q -72 0 -40 112 Q -6 0 -40 -112Z" fill="#b9c4da" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-44 60 L-112 4 M-44 -60 L-112 4" stroke="{OL}" stroke-width="7" stroke-linecap="round"/><circle cx="-112" cy="4" r="13" fill="#e23b3b" stroke="{OL}" stroke-width="5"/></g>')


# ================================================================ drawing: room
def room_back(t):
    o = [f'<rect x="-400" y="{CEIL}" width="1900" height="{FLOOR-CEIL+6}" fill="url(#roomg)"/>']
    for k in range(24):
        x = -380 + k * 78
        o.append(f'<rect x="{x}" y="{CEIL}" width="30" height="{FLOOR-CEIL}" fill="#c9584f" opacity="0.35"/>')
    o.append(f'<rect x="-400" y="{FLOOR-88}" width="1900" height="90" fill="#8c4a3a" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-400" y="{FLOOR-88}" width="1900" height="12" fill="#b0644c"/>')
    for k in range(16):
        o.append(f'<rect x="{-380+k*120}" y="{FLOOR-66}" width="96" height="50" rx="5" fill="none" stroke="#6e372b" stroke-width="4"/>')
    # string lights under the ceiling
    for k in range(9):
        x0 = -10 + k * 125
        if 230 < x0 + 60 < 640:
            continue
        o.append(f'<path d="M{x0} {CEIL+4} q62 46 125 0" fill="none" stroke="#2f5a3a" stroke-width="5"/>')
        for q in range(3):
            xx = x0 + 22 + q * 40
            yy = CEIL + 20 + (9 if q == 1 else 3)
            c = BULBS[(k * 3 + q) % 5]
            on = 0.5 + 0.5 * math.sin(t * 5 + k * 3 + q * 2.1)
            o.append(f'<circle cx="{xx}" cy="{yy+8}" r="22" fill="{c}" opacity="{0.28*on:.2f}"/><ellipse cx="{xx}" cy="{yy+8}" rx="7" ry="10" fill="{c}" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


def tree_svg(t):
    x = 118
    o = [f'<circle cx="{x}" cy="1480" r="210" fill="url(#lampglow)"/>',
         f'<rect x="{x-14}" y="1610" width="28" height="60" fill="#7a4a30" stroke="{OL}" stroke-width="5"/>']
    for y0, y1, w in ((1500, 1625, 128), (1400, 1530, 100), (1310, 1430, 70)):
        o.append(f'<path d="M{x} {y0} L{x+w} {y1} Q {x+w*0.66:.0f} {y1+16} {x+w*0.36:.0f} {y1} Q {x} {y1+18} {x-w*0.36:.0f} {y1} Q {x-w*0.66:.0f} {y1+16} {x-w} {y1}Z" fill="#2f8a55" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
                 f'<path d="M{x-8} {y0+26} L{x-w*0.66:.0f} {y1-12}" stroke="#4fb374" stroke-width="7" stroke-linecap="round"/>')
    for k, (dx, y) in enumerate([(-20, 1395), (26, 1418), (-46, 1486), (8, 1500), (56, 1506), (-78, 1592), (-24, 1600), (34, 1588), (88, 1604)]):
        c = BULBS[k % 5]
        on = 0.5 + 0.5 * math.sin(t * 4 + k * 1.9)
        o.append(f'<circle cx="{x+dx}" cy="{y}" r="20" fill="{c}" opacity="{0.35*on:.2f}"/><circle cx="{x+dx}" cy="{y}" r="10" fill="{c}" stroke="{OL}" stroke-width="3.5"/>')
    o.append(f'<g transform="translate({x} 1306)"><polygon points="{star_pts(30, 13)}" fill="#ffd23c" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')
    # presents
    for px, w, h, c, rb in ((172, 74, 56, "#5a86e0", "#ffd23c"), (40, 62, 44, "#9a5ad0", "#ffffff")):
        y = FLOOR - h
        o.append(f'<rect x="{px}" y="{y}" width="{w}" height="{h}" rx="5" fill="{c}" stroke="{OL}" stroke-width="5"/><rect x="{px+w/2-7}" y="{y+2}" width="14" height="{h-4}" fill="{rb}"/>'
                 f'<path d="M{px+w/2} {y} q-24 -26 -28 -6 q4 10 28 6 q24 -26 28 -6 q-4 10 -28 6" fill="{rb}" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>')
    return "".join(o)


def star_pts(R, r):
    pts = []
    for k in range(10):
        a = math.radians(k * 36 - 90)
        rr = R if k % 2 == 0 else r
        pts.append(f"{rr*math.cos(a):.1f},{rr*math.sin(a):.1f}")
    return " ".join(pts)


FB = (CX - 135, OPEN, 270, FLOOR - OPEN)       # firebox rect


def breast_svg():
    x0, x1 = CX - 200, CX + 200
    return (bricks(x0, CEIL, x1, FLOOR, 7) + f'<rect x="{x0}" y="{CEIL}" width="{x1-x0}" height="{FLOOR-CEIL}" fill="none" stroke="{OL}" stroke-width="6"/>')


def firebox_svg(t):
    x, y, w, h = FB
    o = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#2a1f2b" stroke="{OL}" stroke-width="7"/>',
         f'<rect x="{x+22}" y="{y}" width="{w-44}" height="{h-26}" fill="#3a2b38"/>',
         f'<path d="M{x+4} {y+h-4} L{x+22} {y+h-26} H{x+w-22} L{x+w-4} {y+h-4}Z" fill="#4b3a44"/>']
    for lx, ly, r in ((CX - 40, FLOOR - 24, 17), (CX + 40, FLOOR - 24, 17)):
        o.append(f'<rect x="{lx-52}" y="{ly-r}" width="104" height="{2*r}" rx="{r}" fill="#8a5a3c" stroke="{OL}" stroke-width="5"/><circle cx="{lx+38}" cy="{ly}" r="{r-3}" fill="#d9a87a" stroke="{OL}" stroke-width="3"/><circle cx="{lx+38}" cy="{ly}" r="6" fill="none" stroke="#a87248" stroke-width="3"/>')
    return "".join(o)


def mantel_svg(t):
    x0 = CX - 226
    o = [f'<rect x="{x0}" y="{OPEN-34}" width="452" height="34" rx="7" fill="#a86a42" stroke="{OL}" stroke-width="6"/><rect x="{x0+8}" y="{OPEN-28}" width="436" height="8" rx="4" fill="#cf8f5e"/>']
    # garland on the mantel, both sides
    for a, b in ((x0 + 6, CX - 100), (CX + 100, x0 + 446)):
        n = 7
        for k in range(n):
            xx = lerp(a, b, (k + 0.5) / n)
            o.append(f'<circle cx="{xx:.0f}" cy="{OPEN-4+ (4 if k%2 else -2)}" r="14" fill="#2f8a55" stroke="{OL}" stroke-width="4"/>')
        for k in range(3):
            xx = lerp(a, b, (k + 0.5) / 3)
            o.append(f'<circle cx="{xx:.0f}" cy="{OPEN+2}" r="7" fill="{BULBS[k]}" stroke="{OL}" stroke-width="3"/>')
    return "".join(o)


DOOR = (776.0, 1338.0, 184.0)     # x, top, width


def door_back(t):
    """doorway: snowy night outside when open."""
    x, y, w = DOOR
    return (f'<rect x="{x-16}" y="{y-16}" width="{w+32}" height="{FLOOR-y+16}" rx="6" fill="#7a4a30" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{FLOOR-y}" fill="#2a3a72"/>'
            + "".join(f'<circle cx="{x+14+(k*53)%(w-28):.0f}" cy="{y+20+((k*71+t*90)%230):.1f}" r="{4+k%3}" fill="#fff"/>' for k in range(9))
            + f'<path d="M{x} {FLOOR-46} Q {x+60} {FLOOR-72} {x+110} {FLOOR-50} T {x+w} {FLOOR-44} V{FLOOR} H{x}Z" fill="#eaf2ff"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{FLOOR-y}" fill="none" stroke="{OL}" stroke-width="5"/>')


def door_open(t):
    p = eback(seg(t, T_DOOR0, T_DOOR1), 1.2)
    if t > T_NIN1 + 0.5:
        p = 1 - eio(seg(t, T_NIN1 + 0.5, T_NIN1 + 0.8))
    return p


def door_panel(t):
    x, y, w = DOOR
    p = door_open(t)
    k = lerp(1.0, 0.12, cl(p, 0, 1.05))
    h = FLOOR - y
    kn = 0
    if T_DOOR0 - 0.16 < t < T_DOOR0:
        kn = 18 * math.sin(math.pi * seg(t, T_DOOR0 - 0.16, T_DOOR0))
    return (f'<g transform="translate({x+w} {y}) scale({k:.3f} 1)"><rect x="{-w}" y="0" width="{w}" height="{h}" rx="4" fill="#2f7a5e" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{-w+20}" y="{h-128}" width="{w-40}" height="100" rx="6" fill="#266650" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="{-w+12}" y="10" width="8" height="{h-24}" rx="4" fill="#58a585"/>'
            f'<g transform="translate({-w/2} 104)"><circle r="56" fill="none" stroke="{OL}" stroke-width="34"/><circle r="56" fill="none" stroke="#3fa565" stroke-width="24"/>'
            + "".join(f'<circle cx="{56*math.cos(a):.0f}" cy="{56*math.sin(a):.0f}" r="7" fill="{BULBS[i%3]}" stroke="{OL}" stroke-width="2.5"/>' for i, a in enumerate([k2 * math.pi / 4 for k2 in range(8)]))
            + f'<path d="M0 52 q-34 -20 -34 6 q4 18 34 -2 q30 20 34 2 q0 -26 -34 -6 M-4 60 l-14 34 M6 60 l14 34" fill="#e23b3b" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/></g>'
            f'<g transform="translate({-w+26} {h*0.6:.0f}) rotate({kn:.1f})"><circle r="13" fill="#ffd23c" stroke="{OL}" stroke-width="5"/><rect x="0" y="-5" width="28" height="10" rx="5" fill="#ffd23c" stroke="{OL}" stroke-width="4"/></g></g>')


def table_svg():
    x = MUG0[0]
    return (f'<path d="M{x-6} 1556 L{x-10} {FLOOR-8} M{x+6} 1556 L{x+10} {FLOOR-8}" stroke="{OL}" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="M{x} 1556 V{FLOOR-10}" stroke="#a86a42" stroke-width="18"/><path d="M{x-36} {FLOOR-2} Q {x} {FLOOR-34} {x+36} {FLOOR-2}Z" fill="#8a5636" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{x-56}" y="1546" width="112" height="20" rx="9" fill="#c98a58" stroke="{OL}" stroke-width="5"/>')


def mug_svg(t):
    x, y, a = mug_xy(t)
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})">',
         f'<path d="M36 -14 q32 -2 28 20 q-4 22 -32 18" fill="none" stroke="{OL}" stroke-width="18"/><path d="M36 -14 q32 -2 28 20 q-4 22 -32 18" fill="none" stroke="#e23b3b" stroke-width="8"/>',
         f'<path d="M-40 -34 H40 L35 28 Q 33 36 24 36 H-24 Q -33 36 -35 28Z" fill="#e23b3b" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>',
         '<path d="M-27 -20 L-24 20" stroke="#ff8a7a" stroke-width="7" stroke-linecap="round"/>',
         '<path d="M6 -16 v34 M-9 -8 l30 18 M21 -8 l-30 18" stroke="#fff" stroke-width="5" stroke-linecap="round"/>',
         f'<ellipse cx="0" cy="-35" rx="40" ry="10" fill="#6b3b28" stroke="{OL}" stroke-width="5"/>']
    if t < T_SIP1:
        o.append(f'<rect x="-24" y="-50" width="20" height="16" rx="5" fill="#fff" stroke="{OL}" stroke-width="3.5"/><rect x="2" y="-52" width="20" height="17" rx="5" fill="#ffe4ee" stroke="{OL}" stroke-width="3.5"/>')
    o.append('</g>')
    # steam
    for k in range(3 if t < T_SIP0 or t > T_CHEER + 0.2 else 0):
        q = (t * 0.9 + k / 3) % 1
        xx = x - 18 + k * 18 + 8 * math.sin(q * 7 + k)
        o.append(f'<path d="M{xx:.1f} {y-50-70*q:.1f} q10 -12 0 -24 t0 -24" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity="{0.8*math.sin(q*math.pi):.2f}"/>')
    return "".join(o)


SCENT = [(704, 1450), (640, 1470), (560, 1520), (470, 1500), (440, 1400), (440, 1200), (440, 1000), (440, 880)]


def scent_svg(t):
    """delicious smell drifting from the mug into the fireplace and up the shaft."""
    op = 1 - seg(t, 2.6, 2.9)
    if op <= 0:
        return ""
    segl = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(SCENT, SCENT[1:])]
    T = sum(segl)
    o = []
    for k, (ph, off) in enumerate(((0.0, -12), (0.5, 14))):
        q0 = (t * 0.55 + ph) % 1.0
        for piece in range(16):            # a ribbon that fades at both ends, travelling along the path
            fr = q0 - 0.42 * piece / 16
            if fr < 0:
                fr += 1
            pts = []
            for u in range(4):
                f2 = fr - 0.42 / 16 * u / 3
                if f2 < 0:
                    continue
                d = f2 * T
                for (a, b, l) in zip(SCENT, SCENT[1:], segl):
                    if d <= l:
                        x, y = lerp(a[0], b[0], d / l), lerp(a[1], b[1], d / l)
                        w = 20 * math.sin(f2 * 34)
                        ux, uy = (b[0] - a[0]) / l, (b[1] - a[1]) / l
                        pts.append(f"{x - uy*w + off*abs(uy):.1f},{y + ux*w + off*abs(ux):.1f}")
                        break
                    d -= l
            if len(pts) > 1:
                e = math.sin(math.pi * (piece + 0.5) / 16)
                o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#ffe3b0" stroke-width="{5+9*e:.1f}" stroke-linecap="round" stroke-linejoin="round" opacity="{0.85*op*e:.2f}"/>')
    return "".join(o)


def floor_svg():
    o = [f'<rect x="-400" y="{FLOOR}" width="1900" height="96" fill="url(#floorg)" stroke="{OL}" stroke-width="6"/>']
    for y in (FLOOR + 26, FLOOR + 56):
        o.append(f'<path d="M-400 {y} H1500" stroke="#5a3324" stroke-width="3" opacity="0.7"/>')
    for k in range(16):
        o.append(f'<path d="M{-380+k*120} {FLOOR+26} l-14 30 M{-330+k*120} {FLOOR+56} l-18 38" stroke="#5a3324" stroke-width="3" opacity="0.6"/>')
    o.append(f'<ellipse cx="690" cy="{FLOOR+46}" rx="250" ry="30" fill="#3f7fae" stroke="{OL}" stroke-width="5"/><ellipse cx="690" cy="{FLOOR+46}" rx="220" ry="21" fill="none" stroke="#ffe9c4" stroke-width="4" stroke-dasharray="16 11"/>')
    # foundation + earth
    y = FLOOR + 96
    o.append(f'<rect x="-400" y="{y}" width="1900" height="66" fill="#7b7f92" stroke="{OL}" stroke-width="6"/>')
    rnd = random.Random(4)
    x = -390
    while x < 1480:
        w = rnd.uniform(70, 120)
        o.append(f'<rect x="{x:.0f}" y="{y+8}" width="{w-8:.0f}" height="50" rx="12" fill="{rnd.choice(["#969bb0","#8a8fa4","#a2a7ba"])}"/>')
        x += w
    o.append(f'<rect x="-400" y="{y+66}" width="1900" height="700" fill="url(#dirt2)"/>')
    for k in range(40):
        o.append(f'<ellipse cx="{rnd.uniform(-100,1200):.0f}" cy="{y+90+rnd.uniform(0,300):.0f}" rx="{rnd.uniform(7,18):.0f}" ry="{rnd.uniform(5,10):.0f}" fill="#6e4429" opacity="0.65"/>')
    return "".join(o)


def snowball_svg(b, t):
    if b is None:
        return ""
    x, y, r = b
    ro = t * 90 if t < T_BALL1 else 30
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ro:.0f})"><circle r="{r:.1f}" fill="#ffffff" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{-r*0.2:.1f} {r*0.82:.1f} A{r*0.86:.1f} {r*0.86:.1f} 0 0 0 {r*0.82:.1f} {-r*0.1:.1f} Q {r*0.5:.1f} {r*0.5:.1f} {-r*0.2:.1f} {r*0.82:.1f}Z" fill="#cfdff6"/>'
            f'<path d="M{-r*0.45:.1f} {-r*0.3:.1f} q8 -9 17 -3 M{r*0.1:.1f} {r*0.2:.1f} q9 -8 18 -1 M{-r*0.3:.1f} {r*0.35:.1f} q7 -7 14 -1" fill="none" stroke="#a8c0e0" stroke-width="5" stroke-linecap="round"/></g>')


# ================================================================ characters
def soot_body(ctx, g, t):
    x, y = g["x"], g["y"]
    cid = ctx.uid("sb")
    ctx.defs.append(f'<clipPath id="{cid}"><circle r="130"/></clipPath>')
    lx, ly = g["look"]
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({GS*g["sx"]:.3f} {GS*g["sy"]:.3f})">',
         f'<g clip-path="url(#{cid})"><rect x="-140" y="-140" width="280" height="280" fill="#2b2634"/><circle cx="-16" cy="-18" r="128" fill="#453e52"/>'
         '<ellipse cx="-70" cy="60" rx="34" ry="20" fill="#362f42"/><ellipse cx="66" cy="-58" rx="30" ry="18" fill="#362f42"/><ellipse cx="80" cy="70" rx="24" ry="15" fill="#7a55b8" opacity="0.55"/></g>',
         '<circle r="130" fill="none" stroke="#17121f" stroke-width="8"/>']
    if g.get("blink"):
        o.append('<path d="M-56 18 h36 M20 18 h36" stroke="#0e0a14" stroke-width="9" stroke-linecap="round"/>')
    else:
        o.append(f'<ellipse cx="-38" cy="16" rx="21" ry="24" fill="#fff" stroke="#0e0a14" stroke-width="4"/><ellipse cx="38" cy="16" rx="21" ry="24" fill="#fff" stroke="#0e0a14" stroke-width="4"/>'
                 f'<circle cx="{-36+lx*9:.1f}" cy="{18+ly*8:.1f}" r="9" fill="#0e0a14"/><circle cx="{36+lx*9:.1f}" cy="{18+ly*8:.1f}" r="9" fill="#0e0a14"/>')
    o.append('<path d="M-74 -26 Q -44 -18 -16 -10 M74 -26 Q 44 -18 16 -10" fill="none" stroke="#0e0a14" stroke-width="17" stroke-linecap="round"/>')
    if t < T_SNOWF:
        o.append('<path d="M-30 78 q30 -18 60 0" fill="none" stroke="#0e0a14" stroke-width="10" stroke-linecap="round"/>')
    else:   # white snow beard + brows
        p = eback(seg(t, T_SNOWF, T_SNOWF + 0.18), 2.2)
        o.append(f'<g transform="translate(0 54) scale({p:.2f})"><path d="M-104 -30 Q -98 6 -84 4 Q -92 42 -62 42 Q -58 74 -30 66 Q -16 96 6 78 Q 30 90 40 62 Q 70 66 68 36 Q 98 34 88 4 Q 102 0 104 -30 Q 74 -2 44 -10 Q 20 -22 0 -8 Q -20 -22 -44 -10 Q -74 -2 -104 -30Z" fill="#ffffff" stroke="#17121f" stroke-width="6" stroke-linejoin="round"/>'
                 '<path d="M-60 18 q10 12 22 6 M-14 44 q12 10 24 0 M34 24 q12 8 22 -4" fill="none" stroke="#bcd0ec" stroke-width="6" stroke-linecap="round"/>'
                 '<path d="M-20 18 q20 -12 40 0" fill="none" stroke="#0e0a14" stroke-width="8" stroke-linecap="round"/></g>'
                 f'<g opacity="{cl(p):.2f}"><path d="M-74 -28 Q -44 -20 -18 -12 M74 -28 Q 44 -20 18 -12" fill="none" stroke="#17121f" stroke-width="25" stroke-linecap="round"/><path d="M-74 -28 Q -44 -20 -18 -12 M74 -28 Q 44 -20 18 -12" fill="none" stroke="#ffffff" stroke-width="15" stroke-linecap="round"/></g>')
    o.append('</g>')
    o.append(santa(x, y, GR, 0, g["sx"], g["sy"], flat=0.62, soot=True))
    if t >= T_SNOWF:
        yy = y - GR * 1.04
        o.append(f'<path d="M{x-66} {yy+8} Q {x-70} {yy-22} {x-34} {yy-24} Q {x-6} {yy-48} {x+26} {yy-26} Q {x+64} {yy-26} {x+60} {yy+6} q-14 14 -28 0 q-16 16 -32 0 q-16 12 -30 0 q-18 10 -36 2Z" fill="#fff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    return "".join(o)


def draw_g(ctx, g, t):
    """returns (body, hands)"""
    x, y, rot = g["x"], g["y"], g["rot"]
    ex = g["ex"] if g["face"] is None else "none"

    def one(yy, sx, sy, rr, hat=True, plain=False):
        q = grumpo(ctx, x, yy, GS, "none" if plain else ex, g["red"], "none", g["look"], rr, sx, sy, False)
        if g["face"] and not plain:
            q += g_face2(x, yy, GS, rr, sx, sy, g["face"], t, g["look"], g["red"])
        if hat:
            if g["tip"]:
                q += santa(x, yy, GR, tip=g["tip"])
            else:
                q += santa(x, yy, GR, rr, sx, sy, dy=g["hdy"], flat=g["hflat"] + 0.35 * cl(g["hdy"] / 100), wd=1 + 0.52 * cl(g["hdy"] / 100))
        return q

    hs = g["hands"]
    hands = ""
    if hs:
        fill = "#453e52" if g["soot"] else mix_hex(GFILL, "#ff6a52", g["red"])
        hands = arms_only(x, y, GR, hs, INK, 12) + "".join(hand(h[0], h[1], fill, 17) for h in hs)
    if g["soot"]:
        return soot_body(ctx, g, t), hands
    if not g["chim"]:
        body = one(y, g["sx"], g["sy"], rot)
        return body, hands
    parts = []
    c1, c2, c3 = ctx.uid("ct"), ctx.uid("cs"), ctx.uid("cb")
    ctx.defs.append(f'<clipPath id="{c1}"><rect x="-300" y="-500" width="1700" height="{CAP+520:.0f}"/></clipPath>'
                    f'<clipPath id="{c2}"><rect x="{CX-SW-2}" y="{CAP+16}" width="{2*SW+4}" height="{OPEN-CAP-26}"/></clipPath>'
                    f'<clipPath id="{c3}"><rect x="{FB[0]+4}" y="{OPEN-12}" width="{FB[2]-8}" height="{FB[3]+6}"/></clipPath>')
    if y - GR < CAP + 20:                       # wide top part above the rim
        parts.append(f'<g clip-path="url(#{c1})">{one(y, g["sx"], g["sy"], rot)}</g>')
        inner = one(y + 34, NSX, NSY, 0, False, plain=y < 872)
    else:
        inner = one(y, NSX, NSY, rot * 0.4)
    parts.insert(0, f'<g clip-path="url(#{c2})">{inner}</g>')
    if bulge_y(t) + GR > OPEN - 10:                     # bottom bulging out of the fireplace
        yb = bulge_y(t)
        wob = 8 * math.sin(t * 9) if t < T_PATF else (0 if t < T_TICK0 else 9 * math.sin(t * 40))
        sx = 0.98 + 0.03 * math.sin(t * 9)
        bun = (grumpo(ctx, CX, yb, GS, "none", 0, "none", (0, 0), wob, sx, 1.0, False)
               + f'<g transform="translate({CX} {yb}) rotate({wob:.1f})"><ellipse cx="-35" cy="15" rx="24" ry="25" fill="{GFILL}"/><ellipse cx="35" cy="15" rx="24" ry="25" fill="{GFILL}"/><path d="M0 {GR-34:.0f} V{GR-10:.0f}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
               + f'<path d="M-62 {GR*0.62:.0f} q14 14 30 14 M62 {GR*0.62:.0f} q-14 14 -30 14" fill="none" stroke="#6a41ba" stroke-width="7" stroke-linecap="round"/></g>')
        parts.append(f'<g clip-path="url(#{c3})">{bun}</g>')
    return "".join(parts), (hands if y < 1000 else "")


def draw_n(ctx, n, t):
    x, y, rot = n["x"], n["y"], n["rot"]
    ex = n["ex"] if n["face"] is None else "none"
    o = [nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"])]
    if n["face"]:
        o.append(n_face4(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    if T_SIP1 - 0.1 < t < T_WHUMP:     # cocoa moustache
        o.append(f'<g transform="translate({x:.1f} {y+20:.1f})"><path d="M-30 2 Q -18 -12 0 -3 Q 18 -12 30 2 Q 16 9 0 4 Q -16 9 -30 2Z" fill="#fff" stroke="#8a5a3a" stroke-width="3"/></g>')
    if n["hat"]:
        o.append(santa(x, y, NR, rot, n["sx"], n["sy"]))
    hands = ""
    if n["hands"]:
        hands = arms_only(x, y, NR, n["hands"], NS, 9) + "".join(hand(h[0], h[1], NB, 14) for h in n["hands"])
    return "".join(o), hands


def glove_svg(t):
    g = glove(t)
    if g is None:
        return ""
    x, y = g
    rx, ry = CX + 98, bulge_y(t) + 66
    o = [arm(rx, ry, x, y, INK, 13, 18 if y > ry else -12)]
    # little mitten with wiggling fingers
    a = math.degrees(math.atan2(y - ry, x - rx))
    w = 14 * math.sin(t * 22) if t < T_TAKE else 5 * math.sin(t * 30)
    if T_FREEZE <= t < T_TICK0:
        w = 0
    fs = "".join(f'<g transform="rotate({ang + w * sg:.0f})"><rect x="8" y="-7.5" width="29" height="15" rx="7.5" fill="{GFILL}" stroke="{OL}" stroke-width="4.5"/></g>' for ang, sg in ((-38, 1), (0, -0.7), (36, 0.9)))
    o.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.0f})">{fs}<circle r="19" fill="{GFILL}" stroke="{OL}" stroke-width="5"/><circle r="15" cx="2" fill="{GFILL}"/></g>')
    return "".join(o)


# ================================================================ camera
CK = [(0.0, (470, 1000, 1.26)), (0.35, (460, 985, 1.30)), (1.0, (450, 900, 1.48)), (1.45, (470, 890, 1.46)), (2.0, (490, 900, 1.36)), (2.45, (450, 860, 1.36)),
      (2.9, (442, 950, 1.42)), (3.45, (450, 935, 1.56)), (4.0, (540, 960, 1.38)), (4.9, (545, 965, 1.42)), (5.3, (560, 960, 1.40)), (6.35, (620, 975, 1.36)),
      (6.6, (715, 980, 1.30)), (6.95, (700, 965, 1.30)), (7.4, (500, 830, 1.32)), (8.0, (470, 760, 1.34)), (8.75, (460, 730, 1.30)), (9.15, (450, 900, 1.32)), (9.6, (450, 1000, 1.50)),
      (10.25, (460, 1000, 1.50)), (10.65, (560, 985, 1.36)), (11.2, (570, 975, 1.36)), (11.65, (480, 960, 1.32)), (12.0, (490, 1010, 1.28)), (12.4, (515, 1050, 1.27)),
      (13.2, (540, 1050, 1.27)), (13.75, (600, 1240, 1.46)), (14.4, (610, 1260, 1.50)), (15.0, (640, 1300, 1.56)), (16.0, (640, 1310, 1.60)), (16.7, (625, 1310, 1.60)),
      (17.6, (600, 1290, 1.54)), (18.3, (590, 1300, 1.56)), (19.1, (610, 1310, 1.58)), (DUR, (620, 1320, 1.62))]
SHAKES = [(T_BONK, 12, 0.25), (T_GJ1, 14, 0.3), (T_FLYD, 12, 0.25), (T_PULL1 + 0.08, 9, 0.2), (T_ST1, 11, 0.25), (T_ST2, 12, 0.25), (T_ST3, 18, 0.35),
          (T_PLOP, 12, 0.3), (T_OUT, 9, 0.2), (T_DOOR1, 5, 0.15), (T_WHUMP, 20, 0.4), (T_SNOWF, 9, 0.2)]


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
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#050818" stop-opacity="0"/><stop offset="1" stop-color="#050818" stop-opacity="0.32"/></radialGradient>'
    '<linearGradient id="skyn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#111a45"/><stop offset="0.6" stop-color="#26397c"/><stop offset="1" stop-color="#5a74b8"/></linearGradient>'
    '<linearGradient id="roomg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9675a"/><stop offset="1" stop-color="#f0a070"/></linearGradient>'
    '<linearGradient id="floorg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a5663f"/><stop offset="1" stop-color="#844b2e"/></linearGradient>'
    '<linearGradient id="shaftg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2c3c"/><stop offset="1" stop-color="#2a1f2b"/></linearGradient>'
    '<radialGradient id="moonglow"><stop offset="0.3" stop-color="#fff8d8" stop-opacity="0.5"/><stop offset="1" stop-color="#fff8d8" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="lampglow"><stop offset="0" stop-color="#fff0b0" stop-opacity="0.55"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>'
)


def soot_cloud(x, y, p, s=1.0, seed=3):
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    o = []
    for k in range(20):
        a = rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(20, 210) * (0.35 + 0.65 * eout(p)) * s
        r = rnd.uniform(46, 84) * s * (0.5 + 0.7 * eout(min(1, p * 2))) * (1 - 0.35 * p)
        c = rnd.choice(["#3a3344", "#4d4559", "#5f566d"])
        o.append(f'<circle cx="{x+math.cos(a)*d*1.2:.1f}" cy="{y+math.sin(a)*d*0.62-40*p:.1f}" r="{r:.1f}" fill="{c}" stroke="#221c2e" stroke-width="4" opacity="{min(1, (1-p)*1.7):.2f}"/>')
    return "".join(o)


def crumbs(x, y, t, t0, n=9, d=0.6, seed=1, col="#3a3344"):
    """soot crumbs raining."""
    p = seg(t, t0, t0 + d)
    if p <= 0 or p >= 1:
        return ""
    rnd = random.Random(seed)
    return "".join(f'<circle cx="{x+rnd.uniform(-85,85):.1f}" cy="{y+rnd.uniform(-10,30)+260*p*p*rnd.uniform(0.6,1.2):.1f}" r="{rnd.uniform(4,10):.1f}" fill="{col}" opacity="{1-p:.2f}"/>' for _ in range(n))


def heart(x, y, p):
    if p <= 0 or p >= 1:
        return ""
    sc = min(1, p * 5) * (1 + 0.2 * math.sin(p * 20))
    op = 1 if p < 0.75 else (1 - p) / 0.25
    return (f'<g transform="translate({x:.1f} {y - 50*p:.1f}) scale({sc:.2f})" opacity="{op:.2f}">'
            f'<path d="M0 18 C -30 -2 -26 -28 -10 -28 C -2 -28 0 -20 0 -16 C 0 -20 2 -28 10 -28 C 26 -28 30 -2 0 18Z" fill="#ff5a7e" stroke="{OL}" stroke-width="4"/></g>')


def smooth_hands(fn, s, t, n=6):
    """ease hand pose changes: average the body-relative hand offsets of the last few frames."""
    if not s["hands"]:
        return
    acc = [[0.0, 0.0], [0.0, 0.0]]
    k = 0
    for i in range(n):
        q = fn(max(0.0, t - i / 60)) if i else s
        if not q["hands"] or q["chim"] != s["chim"] or abs(q["x"] - s["x"]) > 250:
            break
        for h in range(2):
            acc[h][0] += q["hands"][h][0] - q["x"]
            acc[h][1] += q["hands"][h][1] - q["y"]
        k += 1
    s["hands"] = [(s["x"] + a[0] / k, s["y"] + a[1] / k) for a in acc]


# ================================================================ frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    smooth_hands(g_state, g, t)
    smooth_hands(n_state, n, t)
    gb, gh = draw_g(ctx, g, t)
    nb, nh = draw_n(ctx, n, t)
    b = ball_xy(t)
    bs = snowball_svg(b, t)
    ball_in = b is not None and t >= T_DROPB
    nroom = t >= T_DOOR0

    L = [sky_svg(t), room_back(t), tree_svg(t), door_back(t)]
    if nroom and n["layer"] == "door":
        c = ctx.uid("dc")
        ctx.defs.append(f'<clipPath id="{c}"><rect x="{-400}" y="{DOOR[1]}" width="{DOOR[0]+DOOR[2]+400}" height="{FLOOR-DOOR[1]}"/></clipPath>')
        L.append(f'<g clip-path="url(#{c})">{nb}{nh}</g>')
    L.append(door_panel(t))
    L += [breast_svg(), firebox_svg(t), shaft_back(), scent_svg(t)]
    if ball_in:
        L.append(bs)
    if g["chim"] or g["layer"] == "firebox":
        L.append(gb)
    L += [chimney_front(t), mantel_svg(t), roof_svg(t)]
    L.append(dish_svg(t))
    L += [floor_svg(), table_svg()]
    if t < T_TAKE:
        L.append(mug_svg(t))
    # ground shadows
    for s, r, gy in ((g, GR, GY_R), (n, NR, NY_R)):
        if not s["chim"] and s["layer"] != "firebox" and not nroom and abs(s["x"] - CX) > 135 and s["y"] > 700:
            k = max(0.25, 1 - max(0, gy - s["y"]) / 420)
            L.append(shadow(s["x"], ROOF + 2, r * 1.05, k))
    if nroom and t >= T_NIN1:
        L.append(shadow(n["x"], FLOOR + 4, NR * 1.05))
    if not g["chim"] and g["layer"] != "firebox":
        L.append(gb)
    if not (nroom and n["layer"] == "door"):
        L.append(nb)
    if b is not None and not ball_in:
        L.append(bs)
    fh = nhat_fly(t)
    if fh:
        L.append(santa(fh[0], fh[1], NR, fh[2]))
    if t >= T_TAKE:
        L.append(mug_svg(t))
    L.append(gh)
    if not (nroom and n["layer"] == "door"):
        L.append(nh)
    L.append(glove_svg(t))
    L.append(snowfall(t))

    F = []
    if t < 0.3:
        F.append(speed_lines(g["x"] - 100, g["y"] + 40, -50, 0.8)); F.append(speed_lines(n["x"] + 100, n["y"] + 40, 230, 0.8))
    F.append(impact(CX, GY_C - 30, seg(t, T_BONK, T_BONK + 0.26)))
    F.append(steam_puffs(CX, CAP - 230, t, 0.0))
    F.append(impact(*n_state_pom(T_SNATCH), seg(t, T_SNATCH, T_SNATCH + 0.18), "#ffffff"))
    F.append(symbol(NPX + 165, NY_C - 60, "!", seg(t, T_SNATCH + 0.05, T_SNATCH + 0.45), "#ffb020"))
    if T_FLING < t < T_FLING + 0.4 and fh:
        F.append(speed_lines(fh[0] - 60, fh[1] - 60, 0, 0.8))
    F.append(glint(GPX + 62, GY_C - 40, seg(t, 1.85, 2.2), 0.8))
    F.append(dust(CX, CAP + 4, seg(t, T_GJ1, T_GJ1 + 0.45), 1.1)); F.append(impact(CX, CAP - 10, seg(t, T_GJ1, T_GJ1 + 0.24), "#ffffff"))
    F.append(crumbs(CX, 1010, t, T_GJ1, 12, 0.7, 1))
    F.append(sweat(CX - 80, 770, seg(t, 3.0, 3.4))); F.append(sweat(CX + 84, 776, seg(t, 3.3, 3.7)))
    if g["steam"] > 0:
        F.append(steam_puffs(CX - 10, g["y"] - 170, t, g["steam"]))
    F.append(symbol(CX, 640, "!", seg(t, 2.94, 3.4)))
    if T_PULL0 < t < T_PULL1:
        F.append(sweat(n["x"] + 60, n["y"] - 110, seg((t * 2) % 1, 0, 1), 0.9))
    F.append(impact(CX + 20, 800, seg(t, T_PULL1 + 0.08, T_PULL1 + 0.32), "#ffffff"))
    if T_PULL1 < t < T_FLYD:
        F.append(speed_lines(n["x"] - 110, n["y"], 0, 0.9))
    cxd, cyd = dish_c(T_FLYD)
    F.append(impact(cxd - 20, cyd, seg(t, T_FLYD, T_FLYD + 0.24)))
    if T_DISHR < t < T_ST1:
        F.append(speed_lines(n["x"] + 90, n["y"] - 20, 200, 0.75))
    for k, (t0, yy) in enumerate(((T_ST1, 740), (T_ST2, 790), (T_ST3, 830))):
        F.append(impact(CX, yy, seg(t, t0, t0 + 0.24))); F.append(dust(CX, CAP + 4, seg(t, t0, t0 + 0.4), 0.9 + 0.15 * k)); F.append(crumbs(CX, 1080, t, t0, 10, 0.6, 5 + k))
    F.append(symbol(n["x"] + 6, n["y"] - NR - 120, "!", seg(t, T_IDEA, T_IDEA + 0.38), "#ffb020"))
    F.append(dust(CX, 1256, seg(t, T_JAM1 - 0.1, T_JAM1 + 0.3), 0.55, "#6a6078", "#3a3344"))
    F.append(snow_burst(DX + 150, ROOF - 8, seg(t, T_BALL0, T_BALL0 + 0.45), 0.6, 12, 4))
    F.append(snow_burst(CX, 900, seg(t, T_PLOP, T_PLOP + 0.4), 0.6, 10, 6))
    F.append(impact(CX, OPEN + 90, seg(t, T_OUT - 0.06, T_OUT + 0.2), "#ffffff")); F.append(dust(CX, 1560, seg(t, T_OUT - 0.06, T_OUT + 0.45), 0.9, "#6a6078", "#3a3344")); F.append(crumbs(CX, 1470, t, T_OUT - 0.1, 14, 0.7, 9))
    if T_ARM + 0.4 < t < T_TAKE:
        F.append(glint(MUG0[0] - 26, MUG0[1] - 24, ((t - T_ARM) * 1.1) % 1 if (t - T_ARM) % 1.8 < 0.9 else 0, 0.6))
    F.append(symbol(n["x"] + 160, n["y"] - 50, "!", seg(t, 12.78, 13.12), "#ffb020"))
    if T_DOOR0 < t < T_NIN1 + 0.5:
        F.append(snow_burst(DOOR[0] + 60, FLOOR - 160, seg(t, T_DOOR0 + 0.05, T_DOOR0 + 0.6), 0.6, 12, 8))
    F.append(symbol(640, 1440, "?", seg(t, T_TAKE + 0.25, T_TAKE + 0.85), "#9466e0"))
    F.append(heart(n["x"] + 60, n["y"] - NR - 70, seg(t, T_SIP1 - 0.1, T_SIP1 + 0.5)))
    if T_TICK0 + 0.15 < t < T_TICK1:
        for k in range(3):
            q = ((t - T_TICK0) * 2.4 + k / 3) % 1
            F.append(f'<path d="M{CX+120+30*k} {1470-60*q:.0f} q12 -12 24 0" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" opacity="{1-q:.2f}"/>')
        F.append(crumbs(CX, 1440, t, T_TICK0 + 0.3, 12, 0.6, 12)); F.append(crumbs(CX, 1440, t, T_TICK0 + 0.6, 12, 0.6, 13))
    F.append(soot_cloud(CX + 10, FLOOR - 90, seg(t, T_WHUMP - 0.02, T_WHUMP + 0.75), 1.0))
    F.append(impact(CX, FLOOR - 40, seg(t, T_WHUMP, T_WHUMP + 0.22), "#ffffff"))
    F.append(snow_burst(CX, GY_F - 90, seg(t, T_SNOWF, T_SNOWF + 0.5), 0.9, 20, 10))
    F.append(glint(884 - 30, NY_F - 86, seg(t, T_CHEER + 0.1, T_CHEER + 0.5), 0.9))
    p = seg(t, 19.3, 19.8)
    if 0 < p < 1:      # little soot cough
        F.append(f'<circle cx="{CX+80+70*p:.0f}" cy="{GY_F+58-20*p:.0f}" r="{10+22*p:.0f}" fill="#5f566d" stroke="{OL}" stroke-width="4" opacity="{1-p:.2f}"/>')
    L += F

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Can Grumpo fit down", "THE CHIMNEY?"))


# ================================================================ sound
def build_sfx():
    sfx(0.0, "whoosh", 0.7, 1.1); sfx(0.02, "hop", 0.6, 1.0); sfx(0.05, "wind", 0.25, 0.9)
    sfx(T_BONK, "bonk", 1.0, 0.9); sfx(T_BONK + 0.02, "thud", 0.6, 1.2)
    for k in range(3):
        sfx(0.56 + k * 0.14, "strain", 0.45, 1.0 + 0.2 * (k % 2))
    sfx(0.62, "squeak", 0.35, 0.9)
    sfx(T_SNATCH, "pop", 0.9, 1.1); sfx(T_SNATCH + 0.04, "gasp", 0.5, 1.5)
    sfx(1.28, "whoosh", 0.7, 1.0); sfx(T_FLING, "whoosh", 0.8, 1.3); sfx(T_FLING + 0.03, "flutter", 0.45, 1.3)
    sfx(T_NDIVE0, "yelp", 0.6, 1.5); sfx(T_NDIVE0 + 0.02, "slide_down", 0.5, 1.2); sfx(T_NDIVE1 + 0.1, "snow_thump", 0.7, 1.0)
    sfx(T_GRUB, "sneak", 0.5, 1.0); sfx(1.86, "ding", 0.4, 1.7)
    sfx(T_GJ0, "hop", 0.8, 0.8); sfx(T_GJ0 + 0.05, "slide_up", 0.6, 1.1)
    sfx(T_GJ1, "thud", 1.2, 0.7); sfx(T_GJ1 + 0.01, "plunger", 1.0, 0.8); sfx(T_GJ1 + 0.08, "soot_fall", 0.4, 1.4)
    for k in range(5):
        sfx(3.12 + k * 0.17, "rub_squeak", 0.5, 0.9 + 0.12 * (k % 3))
    sfx(3.25, "strain", 0.6, 0.8)
    for k in range(3):
        sfx(T_NBACK0 + 0.02 + k * 0.15, "snow_crunch", 0.6, 1.1)
    sfx(T_NBACK1 + 0.03, "blip", 0.5, 1.2)
    sfx(T_NBACK1 + 0.22, "laugh", 0.8, 1.35); sfx(4.5, "laugh", 0.6, 1.45)
    sfx(4.25, "grumble", 0.7, 1.0); sfx(4.32, "steam", 0.6, 1.0)
    sfx(T_HOPR0, "hop", 0.5, 1.3); sfx(T_PULL0 - 0.03, "squeak", 0.5, 1.2)
    sfx(T_PULL0, "stretch", 0.9, 1.0); sfx(5.62, "stretch", 0.9, 1.2); sfx(6.0, "stretch", 1.0, 1.45)
    for k in range(4):
        sfx(5.4 + k * 0.25, "snow_crunch", 0.45, 1.2)
    sfx(5.7, "strain", 0.5, 1.5); sfx(6.1, "strain", 0.6, 1.7)
    sfx(T_PULL1, "twang", 1.1, 1.0); sfx(T_PULL1 + 0.09, "slap", 1.0, 1.0); sfx(T_PULL1 + 0.02, "yelp", 0.6, 1.6)
    sfx(T_FLYD, "pan_bong", 0.75, 1.25); sfx(T_FLYD + 0.02, "clank", 0.6, 0.9); sfx(T_FLYD + 0.08, "creak", 0.7, 1.1)
    sfx(6.72, "grumble", 0.35, 1.3)
    sfx(T_DISHR, "sproing", 1.0, 1.0); sfx(T_DISHR + 0.03, "whoosh", 0.8, 1.1); sfx(7.2, "pop", 0.4, 1.3)
    sfx(T_ST1, "bonk", 1.0, 0.8); sfx(T_ST1 + 0.02, "rub_squeak", 0.9, 0.8); sfx(T_ST1 + 0.05, "soot_fall", 0.35, 1.4)
    sfx(T_IDEA, "ding", 0.8, 1.45); sfx(T_ST1 + 0.42, "hop", 0.6, 1.3)
    sfx(T_ST2, "thud", 1.0, 0.95); sfx(T_ST2 + 0.02, "rub_squeak", 1.0, 0.95); sfx(T_ST2 + 0.05, "squish", 0.6, 1.0)
    sfx(T_ST2 + 0.12, "boing", 0.7, 1.1); sfx(T_ST2 + 0.3, "slide_up", 0.4, 1.3)
    sfx(T_ST3, "thud", 1.3, 0.7); sfx(T_ST3 + 0.02, "rub_squeak", 1.0, 1.1); sfx(T_ST3 + 0.12, "rub_squeak", 1.0, 1.35); sfx(T_ST3 + 0.22, "rub_squeak", 0.9, 1.6)
    sfx(T_JAM1, "plunger", 0.8, 1.0); sfx(T_JAM1 + 0.03, "soot_fall", 0.5, 1.2); sfx(T_NP, "snow_crunch", 0.6, 1.0)
    sfx(9.72, "grumble", 0.9, 0.85); sfx(9.98, "pipe_rattle", 0.5, 1.1)
    sfx(T_NDN0, "hop", 0.6, 1.3); sfx(T_NDN1, "snow_thump", 0.6, 1.2)
    for k in range(4):
        sfx(T_BALL0 + k * 0.11, "snow_crunch", 0.7, 0.9 + 0.08 * k)
    sfx(T_BALL1 - 0.1, "strain", 0.6, 1.5); sfx(T_UP0, "hop", 0.6, 1.0); sfx(T_UP1, "snow_thump", 0.5, 1.4)
    sfx(T_DROPB, "slide_down", 0.7, 1.3); sfx(T_PLOP, "snow_thump", 1.2, 0.8); sfx(T_PLOP + 0.01, "thud", 0.8, 0.8)
    for k in range(3):
        sfx(T_PLOP + 0.05 + k * 0.1, "rub_squeak", 0.9, 1.0 + 0.2 * k)
    sfx(T_OUT - 0.05, "cork_pop", 1.1, 0.8); sfx(T_OUT, "soot_fall", 0.6, 1.0)
    sfx(T_ARM, "slide_up", 0.4, 1.5)
    for k in range(4):
        sfx(T_ARM + 0.4 + k * 0.42, "tiptoe", 0.4, 1.3 + 0.1 * (k % 2))
    sfx(13.05, "strain", 0.45, 0.8)
    sfx(12.78, "ding", 0.7, 1.5); sfx(T_NOFF0, "hop", 0.6, 1.3); sfx(T_NOFF0 + 0.05, "whoosh", 0.5, 1.2); sfx(T_NOFF1 + 0.02, "snow_thump", 0.6, 1.1)
    sfx(T_DOOR0 - 0.15, "lock_click", 0.9, 1.0); sfx(T_DOOR0, "door_creak", 0.9, 1.0); sfx(T_DOOR0 + 0.05, "wind", 0.45, 1.1)
    sfx(T_NIN1, "hop", 0.6, 1.2); sfx(T_NIN1 + 0.78, "seat_clack", 0.4, 0.8)
    sfx(T_TAKE, "tink", 0.8, 1.0); sfx(T_TAKE + 0.03, "whoosh", 0.4, 1.5)
    for k in range(4):
        sfx(T_TAKE + 0.2 + k * 0.285, "tap", 0.6, 0.9 + 0.05 * k)
    sfx(T_SIP0 + 0.1, "slurp", 0.9, 1.1); sfx(T_SIP1 - 0.12, "gulp", 0.6, 1.2); sfx(T_SIP1, "kiss", 0.35, 1.3)
    for k in range(3):
        sfx(T_PATF + 0.02 + k * 0.156, "squish", 0.55, 1.3 + 0.1 * k)
    sfx(T_FREEZE, "blip_down", 0.6, 1.0); sfx(T_FREEZE + 0.1, "ding", 0.5, 1.8)
    for k in range(7):
        sfx(T_TICK0 + 0.1 + k * 0.115, "squeak", 0.4, 1.4 + 0.15 * (k % 2))
    sfx(T_TICK0 + 0.16, "laugh", 0.9, 0.85); sfx(T_TICK0 + 0.5, "laugh", 0.9, 0.95); sfx(T_TICK0 + 0.3, "pipe_rattle", 0.6, 1.0)
    sfx(T_WHUMP - 0.24, "whoosh", 0.8, 0.8); sfx(T_WHUMP, "soot_fall", 1.4, 0.8); sfx(T_WHUMP + 0.01, "thud", 1.3, 0.6)
    sfx(T_CLEAR, "blip", 0.4, 0.8); sfx(18.46, "tick", 0.5, 1.4)
    sfx(T_SNOWF, "snow_thump", 1.2, 0.9); sfx(T_SNOWF + 0.02, "splat", 0.7, 1.1); sfx(T_SNOWF + 0.08, "jingle", 0.5, 1.2)
    sfx(T_CHEER, "tink", 0.7, 1.2); sfx(T_CHEER + 0.1, "shine", 0.45, 1.5); sfx(T_CHEER + 0.12, "laugh", 0.45, 1.5)
    sfx(19.3, "mff", 0.6, 1.1)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
