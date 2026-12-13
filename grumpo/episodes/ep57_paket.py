"""Grumpo & Nibbo — Episode 57: Who Ordered This Package? (twin-house front porch, winter day, 60 fps).

Front view of a twin house porch: LEFT a purple front door (Grumpo's), RIGHT a yellow front door with a brass
mail slot (Nibbo's), each with a wreath, a doormat and a doorbell. Between the doors a small window with a
flower-box sill where an orange cat sits and watches the whole time. A delivery box (label with a PAW icon)
is tossed onto the porch exactly between the two doors.
'1 thing, 2 people': ONE package, TWO neighbours. Structure M (loop: the box changes hands door to door,
every round ends with a door SLAM, every round a new trick). Ending: a third one wins (the cat).
  0. Box lands between the doors, both doorbells ding-dong, both doors fly open, two hands slap the box. Glare.
  1. Tug of war -> Grumpo yanks, Nibbo belly-slides into Grumpo's door as it SLAMS in his face.
  2. Nibbo rings Grumpo's bell and hides UNDER Grumpo's doormat. Grumpo peeks out (box under arm), sees nobody,
     steps onto the 'mat' -> Nibbo springs up, Grumpo is launched, the box flies into Nibbo's arms. SLAM #2.
  3. Grumpo reaches his arm through Nibbo's mail slot and pulls the box out FLAT like paper from a printer,
     shakes it -> POP, it's a box again. Laugh.
  4. Nibbo bursts out, final tug -> the box RIPS: packing-peanut explosion, both splat on their own doors and
     get buried to the eyes. A toy fish boings out of the box, the cat leaps into the box and takes it.
     Close-up: the label has a PAW on it. It was the cat's package all along. Cat winks.
Hook: "Who ordered" / "THIS PACKAGE?"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title

W, H, FPS, DUR = 1080, 1920, 60, 21.2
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


# ================================================================ EPISODE 57
WB = 1690.0                      # wall base (doors stand on it)
GROUND = 1740.0                  # characters' floor line
GY = GROUND - GR + 4
NY = GROUND - NR + 4
DW, DH = 200.0, 420.0
DTOP = WB - DH
GDX, NDX = 320.0, 760.0
GIN_Y = WB - GR * 0.85 + 2
NIN_Y = WB - NR * 0.85 + 2
BX0 = 540.0
BOXW, BOXH = 150.0, 112.0
WINX, WINY0, WINY1 = 540.0, 1290.0, 1430.0
SILL = 1440.0
GBELL = (446.0, 1470.0)
NBELL = (634.0, 1470.0)
SLOT = (NDX, 1586.0)
GXT, NXT = 382.0, 698.0          # tug positions

# ---------------------------------------------------------------- timeline
T_LAND = 0.38
T_BELL = 0.42
T_OPEN0, T_OPEN1 = 0.5, 0.64
T_DASH0, T_DASH1 = 0.62, 0.95
T_SLAP = 0.95
T_GLARE0, T_GLARE1 = 1.15, 1.75
T_TUG0, T_YANK = 1.8, 3.25
T_NLAND1 = 3.6
T_GIN = 3.72
T_SLAM1 = 4.0
T_PEEL = 4.3
T_IDEA = 5.05
T_NHOP0, T_BELL2 = 5.2, 5.45
T_UNDER0, T_UNDER1 = 5.62, 6.0
T_GOPEN0, T_GOPEN1 = 6.2, 6.38
T_LOOKL, T_LOOKR = 6.5, 6.85
T_STEP0, T_STEP1 = 7.15, 7.45
T_SPRING = 7.6
T_NLAND2 = 8.0
T_NCATCH = 8.3
T_GLAND2 = 8.55
T_NRUN0, T_NIN = 8.45, 8.85
T_SLAM2 = 9.05
T_GDOORC0, T_GDOORC1 = 9.2, 9.5
T_UPRIGHT0, T_UPRIGHT1 = 9.1, 9.35
T_GLINT = 9.9
T_TIP0, T_TIP1 = 10.2, 10.75
T_REACH0, T_REACH1 = 10.8, 11.1
T_PULL0, T_FWIP = 11.75, 12.95
T_POP = 13.35
T_LAUGH0, T_LAUGH1 = 13.45, 14.0
T_BURST = 14.05
T_GRAB = 14.4
T_FT0, T_RIP = 14.62, 15.8
T_SPLAT = 16.05
T_FISH0, T_FISH1 = 17.15, 17.6
T_LEAP0, T_LEAP1 = 17.6, 18.0
T_CATUP = 18.2
T_WINK = 20.55

EV = []


def sfx(t, name, gain=1.0, pitch=1.0):
    EV.append({"t": round(t, 3), "name": name, "gain": gain, "pitch": pitch})


# ---------------------------------------------------------------- scene
EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#140c22" stop-opacity="0"/><stop offset="1" stop-color="#140c22" stop-opacity="0.38"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9ec0dc"/><stop offset="1" stop-color="#bcd6ea"/></linearGradient>'
    '<linearGradient id="inner" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a2c3c"/><stop offset="0.7" stop-color="#7a4a3a"/><stop offset="1" stop-color="#a8683e"/></linearGradient>'
    '<radialGradient id="innerglow" cx="0.5" cy="0.25" r="0.6"><stop offset="0" stop-color="#ffd890" stop-opacity="0.55"/><stop offset="1" stop-color="#ffd890" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="deck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b88a5e"/><stop offset="1" stop-color="#d4a674"/></linearGradient>'
    '<linearGradient id="wing" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb6e8"/><stop offset="1" stop-color="#cfe8fb"/></linearGradient>'
    '<radialGradient id="porchlight" cx="0.5" cy="0" r="0.9"><stop offset="0" stop-color="#fff4c8" stop-opacity="0.45"/><stop offset="1" stop-color="#fff4c8" stop-opacity="0"/></radialGradient>'
    f'<clipPath id="gdoorclip"><rect x="{GDX-DW/2+2}" y="{DTOP+2}" width="{DW-4}" height="{DH-2}"/></clipPath>'
    f'<clipPath id="ndoorclip"><rect x="{NDX-DW/2+2}" y="{DTOP+2}" width="{DW-4}" height="{DH-2}"/></clipPath>'
    f'<clipPath id="winclip"><rect x="{WINX-62}" y="{WINY0+4}" width="124" height="{WINY1-WINY0-8}" rx="58"/></clipPath>'
)

SNOWFLAKES = [(random.Random(k).uniform(-300, 1400), random.Random(k + 99).uniform(0, 1), random.Random(k + 7).uniform(3, 7)) for k in range(40)]


def wall_svg(t):
    o = [f'<rect x="-400" y="900" width="1900" height="{WB-900+4}" fill="url(#wallg)"/>']
    for y in range(930, int(WB), 36):
        o.append(f'<path d="M-400 {y} H1500" stroke="#86a8c6" stroke-width="4"/><path d="M-400 {y+4} H1500" stroke="#cfe2f2" stroke-width="3" opacity="0.7"/>')
    # porch posts
    for px in (108.0, 972.0):
        o.append(f'<rect x="{px-26}" y="1100" width="52" height="{WB-1100+8}" fill="#f4f1ea" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{px-14}" y="1110" width="10" height="{WB-1120}" fill="#ffffff" opacity="0.8"/>'
                 f'<rect x="{px-34}" y="{WB-30}" width="68" height="38" rx="4" fill="#e6e0d4" stroke="{OL}" stroke-width="5"/>')
    # eave + string lights
    o.append(f'<rect x="-400" y="1150" width="1900" height="46" fill="#f4f1ea" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="-400" y="1190" width="1900" height="12" fill="#d8d2c4"/>')
    pts = []
    for k in range(-6, 30):
        x0 = k * 70
        pts.append(f"M{x0} 1204 Q {x0+35} 1236 {x0+70} 1204")
    o.append(f'<path d="{" ".join(pts)}" fill="none" stroke="#2c3a2c" stroke-width="4"/>')
    cols = ["#ff5a5a", "#ffd23a", "#5fd36a", "#4aa8ff", "#ff8ad8"]
    for k in range(-6, 30):
        x = k * 70 + 35
        on = 0.75 + 0.25 * math.sin(t * 3 + k * 1.7)
        c = cols[k % 5]
        o.append(f'<circle cx="{x}" cy="1222" r="16" fill="{c}" opacity="{0.22*on:.2f}"/>'
                 f'<rect x="{x-4}" y="1212" width="8" height="6" fill="#3a4a3a"/>'
                 f'<ellipse cx="{x}" cy="1226" rx="7" ry="10" fill="{c}" stroke="{OL}" stroke-width="2.5" opacity="{0.85+0.15*on:.2f}"/>')
    return "".join(o)


def window_svg(t):
    o = [f'<rect x="{WINX-74}" y="{WINY0-8}" width="148" height="{WINY1-WINY0+16}" rx="70" fill="#f4f1ea" stroke="{OL}" stroke-width="6"/>',
         '<g clip-path="url(#winclip)">',
         f'<rect x="{WINX-70}" y="{WINY0}" width="140" height="{WINY1-WINY0}" fill="url(#inner)"/>',
         f'<rect x="{WINX-70}" y="{WINY0}" width="140" height="{WINY1-WINY0}" fill="url(#innerglow)"/>',
         f'<circle cx="{WINX+22}" cy="{WINY0+56}" r="22" fill="#ffe7a0" opacity="0.65"/>'
         f'<path d="M{WINX+10} {WINY0+40} h24 l-6 22 h-12z" fill="#e8b84a" stroke="{OL}" stroke-width="3"/>',
         '<path d="M{0} {1} l60 -80 M{2} {3} l50 -66" stroke="#fff" stroke-width="9" opacity="0.22"/>'.format(WINX - 50, WINY1 - 10, WINX - 20, WINY1 - 4),
         '</g>',
         f'<path d="M{WINX} {WINY0} V{WINY1} M{WINX-70} {(WINY0+WINY1)/2+10} H{WINX+70}" stroke="#f4f1ea" stroke-width="9"/>',
         f'<rect x="{WINX-74}" y="{WINY0-8}" width="148" height="{WINY1-WINY0+16}" rx="70" fill="none" stroke="{OL}" stroke-width="6"/>']
    # flower box / sill
    o.append(f'<rect x="{WINX-92}" y="{SILL}" width="184" height="18" rx="5" fill="#f4f1ea" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{WINX-80} {SILL+18} L{WINX+80} {SILL+18} L{WINX+70} {SILL+62} L{WINX-70} {SILL+62}Z" fill="#c8583a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{WINX-74} {SILL+30} H{WINX+74}" stroke="#e8805a" stroke-width="5"/>')
    return "".join(o)


def wreath(x, y, s=1.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">',
         f'<circle r="40" fill="none" stroke="{OL}" stroke-width="28"/><circle r="40" fill="none" stroke="#3f8f4a" stroke-width="19"/>']
    for k in range(12):
        a = math.radians(k * 30)
        o.append(f'<circle cx="{40*math.cos(a):.1f}" cy="{40*math.sin(a):.1f}" r="7" fill="#5fb064"/>')
    for k in range(5):
        a = math.radians(k * 72 + 20)
        o.append(f'<circle cx="{40*math.cos(a):.1f}" cy="{40*math.sin(a):.1f}" r="5.5" fill="#e83a3a" stroke="{OL}" stroke-width="2"/>')
    o.append(f'<path d="M0 34 l-22 -12 v24z M0 34 l22 -12 v24z" fill="#e83a3a" stroke="{OL}" stroke-width="3.5" stroke-linejoin="round"/>'
             f'<circle cx="0" cy="34" r="7" fill="#c8242a" stroke="{OL}" stroke-width="3"/>'
             f'<path d="M-4 40 l-10 26 M4 40 l10 26" stroke="#c8242a" stroke-width="7" stroke-linecap="round"/></g>')
    return "".join(o)


def door_panel(x, col, dark, hinge, op, shake, slot=False, bulge=0.0):
    """closed door panel when op=0, swinging inward (narrowing toward hinge) as op->1. hinge=-1 left, +1 right."""
    k = max(0.05, 1 - 0.86 * op)
    hx = x + hinge * DW / 2
    sh = mix_hex(col, "#1a1020", 0.35 * op)
    o = [f'<g transform="translate({shake:.1f} 0) translate({hx:.1f} 0) scale({k:.3f} 1) translate({-hx:.1f} 0)">']
    o.append(f'<rect x="{x-DW/2}" y="{DTOP}" width="{DW}" height="{DH}" fill="{sh}" stroke="{OL}" stroke-width="6"/>')
    # raised panels
    for (py, ph) in ((DTOP + 150, 110), (DTOP + 282, 112)):
        for px in (x - 74, x + 8):
            o.append(f'<rect x="{px}" y="{py}" width="66" height="{ph}" rx="6" fill="{mix_hex(sh, dark, 0.3)}" stroke="{OL}" stroke-width="3.5"/>'
                     f'<path d="M{px+6} {py+6} h54" stroke="#ffffff" stroke-width="4" opacity="0.3"/>')
    o.append(wreath(x, DTOP + 84, 0.92))
    if slot:
        o.append(f'<rect x="{SLOT[0]-40}" y="{SLOT[1]-12}" width="80" height="26" rx="6" fill="#e0b040" stroke="{OL}" stroke-width="4"/>'
                 f'<rect x="{SLOT[0]-30}" y="{SLOT[1]-3}" width="60" height="8" rx="3" fill="#3a2410"/>'
                 f'<path d="M{SLOT[0]-34} {SLOT[1]-7} h22" stroke="#fff6c0" stroke-width="3" opacity="0.8"/>')
    # knob on the free side
    kx = x - hinge * (DW / 2 - 26)
    o.append(f'<circle cx="{kx}" cy="{DTOP+250}" r="13" fill="#e0b040" stroke="{OL}" stroke-width="4"/><circle cx="{kx-4}" cy="{DTOP+246}" r="4" fill="#fff6c0"/>')
    if bulge > 0:
        o.append(f'<ellipse cx="{x}" cy="{DTOP+300}" rx="{60*bulge:.1f}" ry="{70*bulge:.1f}" fill="#000" opacity="{0.12*bulge:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def door_back(x, clipid):
    return (f'<rect x="{x-DW/2-16}" y="{DTOP-16}" width="{DW+32}" height="{DH+16}" fill="#f4f1ea" stroke="{OL}" stroke-width="6"/>'
            f'<g clip-path="url(#{clipid})"><rect x="{x-DW/2}" y="{DTOP}" width="{DW}" height="{DH}" fill="url(#inner)"/>'
            f'<rect x="{x-DW/2}" y="{DTOP}" width="{DW}" height="{DH}" fill="url(#innerglow)"/>'
            f'<rect x="{x-46}" y="{DTOP+70}" width="56" height="44" rx="4" fill="#e8c88a" stroke="#3a2010" stroke-width="4"/>'
            f'<path d="M{x-38} {DTOP+106} l14 -18 l10 10 l8 -8 l12 16z" fill="#6aa86a"/>'
            f'<rect x="{x-DW/2}" y="{WB-40}" width="{DW}" height="40" fill="#5a3424" opacity="0.6"/></g>')


def door_front(x):
    return (f'<rect x="{x-DW/2-16}" y="{DTOP-16}" width="{DW+32}" height="{DH+16}" fill="none" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-DW/2-10}" y="{DTOP-10}" width="{DW+20}" height="10" fill="#ffffff" opacity="0.6"/>'
            f'<rect x="{x-DW/2-22}" y="{WB-8}" width="{DW+44}" height="14" rx="4" fill="#d8d2c4" stroke="{OL}" stroke-width="4"/>')


def bell_svg(x, y, press=0.0):
    return (f'<rect x="{x-17}" y="{y-26}" width="34" height="52" rx="10" fill="#e0b040" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="{x}" cy="{y}" r="{9 - 2*press:.1f}" fill="{mix_hex("#fff6d0", "#ffd23a", press)}" stroke="{OL}" stroke-width="3"/>')


def deck_svg():
    o = [f'<rect x="-400" y="{WB}" width="1900" height="{1890-WB}" fill="url(#deck)"/>']
    for y in (1712, 1740, 1772, 1810, 1852):
        o.append(f'<path d="M-400 {y} H1500" stroke="#8a5e3a" stroke-width="4" opacity="0.8"/>')
    o.append(f'<rect x="-400" y="{WB-4}" width="1900" height="10" fill="#7a5234" opacity="0.5"/>')
    # steps
    for k, (y0, x0, x1) in enumerate(((1890, 160, 920), (1950, 200, 880), (2010, 240, 840))):
        o.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="60" fill="#c99868" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="14" fill="#e2b886"/>')
    o.append(f'<rect x="-400" y="1884" width="560" height="300" fill="#ffffff"/><rect x="920" y="1884" width="580" height="300" fill="#ffffff"/>'
             f'<path d="M-400 1884 Q 0 1868 160 1886 M920 1886 Q 1100 1866 1500 1884" fill="none" stroke="#b8d0e6" stroke-width="6"/>'
             f'<rect x="-400" y="2070" width="1900" height="200" fill="#f4f8fc"/>')
    o.append(f'<path d="M-400 1886 H1500" stroke="{OL}" stroke-width="5"/>')
    for bx, s_ in ((70, 1.0), (1010, 1.05)):
        pts = [(-80, -20, 56), (-20, -60, 70), (54, -40, 60), (100, -6, 40), (-120, 6, 36)]
        o.append(f'<g stroke="{OL}" stroke-width="6">' + "".join(f'<circle cx="{bx+dx*s_:.1f}" cy="{2010+dy*s_:.1f}" r="{r*s_:.1f}" fill="#3f8a4a"/>' for dx, dy, r in pts) + '</g>')
        o.append("".join(f'<circle cx="{bx+dx*s_:.1f}" cy="{2010+dy*s_:.1f}" r="{(r-3)*s_:.1f}" fill="#3f8a4a"/>' for dx, dy, r in pts))
        o.append("".join(f'<ellipse cx="{bx+dx*s_:.1f}" cy="{2010+(dy-r*0.6)*s_:.1f}" rx="{r*0.8*s_:.1f}" ry="{r*0.38*s_:.1f}" fill="#ffffff" stroke="#b8d0e6" stroke-width="3"/>' for dx, dy, r in pts[:4]))
        o.append(f'<circle cx="{bx-30}" cy="1980" r="7" fill="#e83a3a" stroke="{OL}" stroke-width="2.5"/><circle cx="{bx+40}" cy="2000" r="7" fill="#e83a3a" stroke="{OL}" stroke-width="2.5"/>')
    o.append(f'<rect x="-400" y="2140" width="1900" height="400" fill="#f4f8fc"/>')
    return "".join(o)


def mat_svg(x, hump=0.0, t=0.0):
    y0, y1 = GROUND - 14, GROUND + 18
    if hump <= 0.01:
        return (f'<path d="M{x-98} {y0} H{x+98} L{x+112} {y1} H{x-112}Z" fill="#8a5a2e" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                f'<path d="M{x-84} {y0+8} H{x+84} L{x+94} {y1-7} H{x-94}Z" fill="none" stroke="#c8904e" stroke-width="4"/>')
    h = 70 * hump
    w = 1 + 0.02 * math.sin(t * 9) * hump
    return (f'<path d="M{x-112} {y1} Q {x-104} {y0-h*0.2:.1f} {x-70} {y0-h*0.9:.1f} Q {x} {y0-h*1.25*w:.1f} {x+70} {y0-h*0.9:.1f} Q {x+104} {y0-h*0.2:.1f} {x+112} {y1}Z" '
            f'fill="#8a5a2e" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x-92} {y1-8} Q {x-80} {y0-h*0.7:.1f} {x} {y0-h*1.0:.1f} Q {x+80} {y0-h*0.7:.1f} {x+92} {y1-8}" fill="none" stroke="#c8904e" stroke-width="4"/>')


# ---------------------------------------------------------------- props
LBL = "#fbf7ee"


def paw(x, y, s=1.0, col="#e86a8a"):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.3f})">'
            f'<ellipse cx="0" cy="6" rx="10" ry="8" fill="{col}"/>'
            f'<circle cx="-11" cy="-6" r="4.5" fill="{col}"/><circle cx="-4" cy="-12" r="4.5" fill="{col}"/>'
            f'<circle cx="4" cy="-12" r="4.5" fill="{col}"/><circle cx="11" cy="-6" r="4.5" fill="{col}"/></g>')


def box_front(x, yb, rot=0.0, sx=1.0, sy=1.0, opened=0.0, strain=0.0, t=0.0):
    """delivery box, (x,yb) = bottom centre. opened 0..1 flaps burst. strain = tug strain lines."""
    w, h = BOXW / 2, BOXH
    o = [f'<g transform="translate({x:.1f} {yb:.1f}) rotate({rot:.1f}) scale({sx:.3f} {sy:.3f})">']
    # right side face (3D)
    o.append(f'<path d="M{w} {-h} L{w+22} {-h-14} L{w+22} -14 L{w} 0Z" fill="#a8703c" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    if opened <= 0:
        o.append(f'<path d="M{-w} {-h} L{-w+22} {-h-14} L{w+22} {-h-14} L{w} {-h}Z" fill="#dcae74" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M{-w+11} {-h-7} H{w+11}" stroke="#e8d0a4" stroke-width="10"/>')
    o.append(f'<rect x="{-w}" y="{-h}" width="{2*w}" height="{h}" fill="#c98f52" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<rect x="-11" y="{-h}" width="22" height="34" fill="#e8d0a4" opacity="0.9"/>')
    # label
    o.append(f'<rect x="{-w+16}" y="{-h+44}" width="92" height="52" rx="5" fill="{LBL}" stroke="{OL}" stroke-width="3.5"/>')
    o.append(paw(-w + 40, -h + 72, 0.95))
    for k in range(7):
        bx = -w + 62 + k * 5.6
        o.append(f'<rect x="{bx:.1f}" y="{-h+54}" width="{2.6 if k % 2 else 1.6}" height="34" fill="#2a2a34"/>')
    # this-side-up arrows (icon)
    o.append(f'<path d="M{w-30} {-h+40} v-18 m-8 8 l8 -10 l8 10 M{w-14} {-h+40} v-18 m-8 8 l8 -10 l8 10" fill="none" stroke="#5a3418" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    if strain > 0:
        for k in range(3):
            q = (t * 5 + k / 3) % 1
            o.append(f'<path d="M{-w+20+k*40} {-h+8} l6 {10+8*q:.1f} l-8 8 l6 10" fill="none" stroke="#5a3418" stroke-width="3" opacity="{strain*0.8:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def box_open_back(x, yb, t=0.0, sy=1.0):
    """inside + back flaps of the burst-open box (drawn before contents)."""
    w, h = BOXW / 2, BOXH * sy
    return (f'<g transform="translate({x:.1f} {yb:.1f})">'
            f'<path d="M{-w+10} {-h-26} L{-w+40} {-h-64} L{w+2} {-h-64} L{w+30} {-h-26}Z" fill="#dcae74" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{-w} {-h} L{-w+22} {-h-14} L{w+22} {-h-14} L{w} {-h}Z" fill="#5a3418" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            '</g>')


def box_open_front(x, yb, t=0.0, sy=1.0):
    w, h = BOXW / 2, BOXH * sy
    o = [f'<g transform="translate({x:.1f} {yb:.1f})">']
    o.append(f'<path d="M{w} {-h} L{w+22} {-h-14} L{w+22} -14 L{w} 0Z" fill="#a8703c" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M{w+22} {-h-14} L{w+58} {-h-40} L{w+44} {-h+10} L{w} {-h}Z" fill="#c98f52" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<rect x="{-w}" y="{-h}" width="{2*w}" height="{h}" fill="#c98f52" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M{-w} {-h} L{-w-38} {-h-30} L{-w-30} {-h+16} Z" fill="#dcae74" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    o.append(f'<path d="M{-w+10} {-h} l12 -10 l10 12 l12 -12 l10 10" fill="none" stroke="#e8d0a4" stroke-width="6" stroke-linecap="round"/>')
    o.append(f'<rect x="{-w+16}" y="{-h+44*sy:.1f}" width="92" height="{52*sy:.1f}" rx="5" fill="{LBL}" stroke="{OL}" stroke-width="3.5"/>')
    o.append(paw(-w + 40, -h + 72 * sy, 0.95))
    for k in range(7):
        bx = -w + 62 + k * 5.6
        o.append(f'<rect x="{bx:.1f}" y="{-h+54*sy:.1f}" width="{2.6 if k % 2 else 1.6}" height="{34*sy:.1f}" fill="#2a2a34"/>')
    o.append('</g>')
    return "".join(o)


def sheet(pts, wdt=84):
    """flattened cardboard strip along a polyline (with the paw label riding on it)."""
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    k = len(pts) // 2
    (ax, ay), (bx, by) = pts[k - 1], pts[k + 1]
    ang = math.degrees(math.atan2(by - ay, bx - ax))
    lab = (f'<g transform="translate({pts[k][0]:.1f} {pts[k][1]:.1f}) rotate({ang:.1f})">'
           f'<rect x="-30" y="-24" width="60" height="48" rx="4" fill="{LBL}" stroke="{OL}" stroke-width="3"/>'
           + paw(-10, 2, 0.75) + ''.join(f'<rect x="{8+j*4}" y="-14" width="{2 if j % 2 else 1.4}" height="28" fill="#2a2a34"/>' for j in range(5)) + '</g>')
    return lab_wrap(d, wdt, lab)


def lab_wrap(d, wdt, lab):
    return (f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="{wdt+10}" stroke-linejoin="round" stroke-linecap="butt"/>'
            f'<path d="{d}" fill="none" stroke="#c98f52" stroke-width="{wdt}" stroke-linejoin="round" stroke-linecap="butt"/>'
            f'<path d="{d}" fill="none" stroke="#a8703c" stroke-width="4" stroke-dasharray="30 22" opacity="0.9"/>'
            f'<path d="{d}" fill="none" stroke="#e8d0a4" stroke-width="10" stroke-dasharray="8 70" opacity="0.9"/>' + lab)


def fish_toy(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M26 0 L48 -18 L44 0 L48 18Z" fill="#ff8a2a" stroke="{OL}" stroke-width="4" stroke-linejoin="round"/>'
            f'<ellipse cx="0" cy="0" rx="32" ry="20" fill="#4ab0f0" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M-6 -18 q8 18 0 36 M6 -16 q8 16 0 32" fill="none" stroke="#ffd23a" stroke-width="5"/>'
            f'<circle cx="-18" cy="-4" r="5" fill="#fff" stroke="{OL}" stroke-width="2"/><circle cx="-19" cy="-4" r="2.3" fill="{OL}"/>'
            f'<path d="M-30 6 q4 3 8 0" fill="none" stroke="{OL}" stroke-width="2.5"/></g>')


# ---------------------------------------------------------------- cat
CAT, CATD, CATC = "#f4a23c", "#d47a1e", "#ffe4bc"


def cat_head(look=(0, 0), eyes="open", mouth="w", fish=False, t=0.0):
    lx, ly = look
    o = [f'<path d="M-34 -14 L-30 -56 L-6 -30Z M34 -14 L30 -56 L6 -30Z" fill="{CAT}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
         '<path d="M-28 -22 L-27 -46 L-14 -30Z M28 -22 L27 -46 L14 -30Z" fill="#ffb0b8"/>',
         f'<ellipse cx="0" cy="0" rx="42" ry="36" fill="{CAT}" stroke="{OL}" stroke-width="5"/>',
         f'<path d="M-8 -34 l2 12 M0 -36 v13 M8 -34 l-2 12" stroke="{CATD}" stroke-width="5" stroke-linecap="round"/>',
         f'<ellipse cx="0" cy="16" rx="22" ry="14" fill="{CATC}"/>']
    if eyes == "open" or eyes == "wide":
        ry = 11 if eyes == "open" else 14
        o.append(f'<ellipse cx="-16" cy="-4" rx="10" ry="{ry}" fill="#c8f06a" stroke="{OL}" stroke-width="3"/><ellipse cx="16" cy="-4" rx="10" ry="{ry}" fill="#c8f06a" stroke="{OL}" stroke-width="3"/>'
                 f'<ellipse cx="{-16+lx*4:.1f}" cy="{-4+ly*4:.1f}" rx="{3.2 if eyes=="open" else 6}" ry="9" fill="{OL}"/><ellipse cx="{16+lx*4:.1f}" cy="{-4+ly*4:.1f}" rx="{3.2 if eyes=="open" else 6}" ry="9" fill="{OL}"/>'
                 f'<circle cx="{-13+lx*4:.1f}" cy="-9" r="2.2" fill="#fff"/><circle cx="{19+lx*4:.1f}" cy="-9" r="2.2" fill="#fff"/>')
    elif eyes == "closed":
        o.append(f'<path d="M-25 -2 q9 8 18 0 M7 -2 q9 8 18 0" fill="none" stroke="{OL}" stroke-width="4" stroke-linecap="round"/>')
    elif eyes == "wink":
        o.append(f'<ellipse cx="-16" cy="-4" rx="10" ry="11" fill="#c8f06a" stroke="{OL}" stroke-width="3"/><ellipse cx="{-16+lx*4:.1f}" cy="-4" rx="3.2" ry="9" fill="{OL}"/>'
                 f'<circle cx="-13" cy="-9" r="2.2" fill="#fff"/><path d="M7 -2 q9 -9 18 0" fill="none" stroke="{OL}" stroke-width="4.5" stroke-linecap="round"/>')
    o.append(f'<path d="M-5 9 h10 l-5 6z" fill="#ff7a9a" stroke="{OL}" stroke-width="2.5" stroke-linejoin="round"/>')
    if mouth == "w" and not fish:
        o.append(f'<path d="M-10 19 q5 6 10 0 q5 6 10 0" fill="none" stroke="{OL}" stroke-width="3" stroke-linecap="round"/>')
    elif mouth == "o" and not fish:
        o.append(f'<ellipse cx="0" cy="22" rx="6" ry="7" fill="#7a2a1a" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<path d="M-22 14 l-30 -4 M-22 19 l-30 4 M22 14 l30 -4 M22 19 l30 4" stroke="{OL}" stroke-width="2.5" stroke-linecap="round"/>')
    o.append('<ellipse cx="-30" cy="10" rx="6" ry="3.5" fill="#ff7fa0" opacity="0.5"/><ellipse cx="30" cy="10" rx="6" ry="3.5" fill="#ff7fa0" opacity="0.5"/>')
    if fish:
        o.append(fish_toy(10, 26, -12, 0.75))
    return "".join(o)


def cat_sit(x, yb, look=(0, 0), eyes="open", t=0.0, tail=0.0, crouch=0.0, mouth="w"):
    sy = 1 - 0.18 * crouch
    sw = 30 * math.sin(t * 2.4) + tail
    tx, ty = 44 + 30 * math.cos(math.radians(sw)), -40 - 34 * math.sin(math.radians(60 + sw * 0.3))
    o = [f'<g transform="translate({x:.1f} {yb:.1f}) scale(1 {sy:.3f})">']
    o.append(f'<path d="M28 -10 Q 60 -6 {tx:.1f} {ty:.1f}" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
             f'<path d="M28 -10 Q 60 -6 {tx:.1f} {ty:.1f}" fill="none" stroke="{CAT}" stroke-width="12" stroke-linecap="round"/>')
    o.append(f'<path d="M-36 0 Q -44 -60 -12 -78 L12 -78 Q 44 -60 36 0Z" fill="{CAT}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M-14 -4 Q -18 -46 0 -60 Q 18 -46 14 -4Z" fill="{CATC}"/>'
             f'<path d="M-34 -30 h12 M-36 -46 h12 M34 -30 h-12 M36 -46 h-12" stroke="{CATD}" stroke-width="5" stroke-linecap="round"/>'
             f'<ellipse cx="-14" cy="-3" rx="12" ry="7" fill="{CATC}" stroke="{OL}" stroke-width="4"/><ellipse cx="14" cy="-3" rx="12" ry="7" fill="{CATC}" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<g transform="translate(0 {-100 + 8*crouch:.1f})">' + cat_head(look, eyes, mouth, False, t) + '</g>')
    o.append('</g>')
    return "".join(o)


def cat_leap(x, y, rot, t=0.0):
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">']
    o.append(f'<path d="M-50 4 Q -90 0 -110 -24" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
             f'<path d="M-50 4 Q -90 0 -110 -24" fill="none" stroke="{CAT}" stroke-width="12" stroke-linecap="round"/>')
    o.append(f'<path d="M-40 10 l-28 22 M-26 14 l-22 26 M36 12 l28 20 M24 14 l20 26" stroke="{OL}" stroke-width="18" stroke-linecap="round"/>'
             f'<path d="M-40 10 l-28 22 M-26 14 l-22 26 M36 12 l28 20 M24 14 l20 26" stroke="{CAT}" stroke-width="10" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="0" cy="0" rx="62" ry="30" fill="{CAT}" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M-30 -24 v14 M-12 -29 v14 M6 -29 v14" stroke="{CATD}" stroke-width="5" stroke-linecap="round"/>')
    o.append(f'<g transform="translate(58 -18) scale(0.95)">' + cat_head((1, 0.6), "wide", "o", False, t) + '</g>')
    o.append('</g>')
    return "".join(o)


def cat_inbox(x, ytop, rise, look=(0, 0), eyes="open", fish=False, t=0.0):
    """cat head + front paws over the top edge of the box; rise 0..1 (0 = hidden inside)."""
    y = ytop + 60 - 100 * rise
    o = [f'<g transform="translate({x:.1f} {y:.1f})">' + cat_head(look, eyes, "w", fish, t) + '</g>']
    if rise > 0.6:
        o.append(f'<ellipse cx="{x-34}" cy="{ytop+2}" rx="15" ry="9" fill="{CAT}" stroke="{OL}" stroke-width="4"/>'
                 f'<ellipse cx="{x+34}" cy="{ytop+2}" rx="15" ry="9" fill="{CAT}" stroke="{OL}" stroke-width="4"/>')
    return "".join(o)


# ---------------------------------------------------------------- peanuts
def peanut(x, y, rot, s=1.0, op=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.0f}) scale({s:.2f})" opacity="{op:.2f}">'
            f'<path d="M-14 -6 Q -18 -14 -8 -14 Q 0 -14 0 -6 Q 0 -14 8 -14 Q 18 -14 14 -6 Q 20 4 10 8 Q 0 10 0 4 Q 0 10 -10 8 Q -20 4 -14 -6Z" '
            f'fill="#fffaf0" stroke="#b8a888" stroke-width="3" stroke-linejoin="round"/></g>')


def pile_h(x):
    g = lambda c, w: math.exp(-((x - c) / w) ** 2)
    return 42 + 76 * g(330, 140) + 94 * g(770, 140) + 8 * math.sin(x / 23) - 44 * g(545, 95)


PRND = random.Random(57)
PILE_PTS = []
for k in range(190):
    px = PRND.uniform(110, 980)
    PILE_PTS.append((px, PRND.uniform(0.05, 1.0), PRND.uniform(0, 360), PRND.uniform(0.85, 1.25)))
FLY = []
for k in range(70):
    a = PRND.uniform(-2.4, -0.7)
    v = PRND.uniform(700, 1500)
    FLY.append((math.cos(a) * v * 0.75, math.sin(a) * v, PRND.uniform(0, 0.55), PRND.uniform(0, 360), PRND.uniform(-700, 700)))


def pile_svg(p, t):
    if p <= 0:
        return ""
    base = GROUND + 42
    xs = list(range(100, 990, 15))
    top = [(x, base - pile_h(x) * p) for x in xs]
    d = f"M{xs[0]-30} {base+30} " + " ".join(f"L{x} {y:.1f}" for x, y in top) + f" L{xs[-1]+30} {base+30}Z"
    o = [f'<path d="{d}" fill="#fffaf0" stroke="#b8a888" stroke-width="5" stroke-linejoin="round"/>']
    for (px, dep, r, s) in PILE_PTS:
        surf = base - pile_h(px) * p
        y = surf + dep * (base + 26 - surf)
        if y < base + 24 and (base - surf) > 8:
            o.append(peanut(px, y + 6, r, s * 0.9))
    for (px, dep, r, s) in PILE_PTS[:70]:
        surf = base - pile_h(px) * p
        if base - surf > 10:
            o.append(peanut(px, surf + 4, r + 40, s))
    return "".join(o)


def flying_peanuts(t):
    if not (T_RIP <= t < T_RIP + 1.6):
        return ""
    o = []
    x0, y0 = BX0, GROUND - BOXH - 10
    for (vx, vy, dl, r, w) in FLY:
        k = t - T_RIP - dl * 0.6
        if k < 0:
            continue
        x = x0 + vx * k
        y = y0 + vy * k + 1500 * k * k
        landy = GROUND + 42 - pile_h(min(980, max(100, x))) * pile_p(t)
        if y > landy:
            continue
        o.append(peanut(x, y, r + w * k, 1.1))
    return "".join(o)


def pile_p(t):
    return eout(seg(t, T_RIP + 0.15, T_RIP + 1.3))


# ---------------------------------------------------------------- generic helpers
def wrap_scale(svg, x, y, sc):
    if abs(sc - 1) < 1e-3:
        return svg
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({sc:.3f}) translate({-x:.1f} {-y:.1f})">{svg}</g>'


def door_open_g(t):
    if t < T_OPEN0:
        return 0.0
    if t < T_SLAM1 - 0.22:
        return eout(seg(t, T_OPEN0, T_OPEN1))
    if t < T_GOPEN0:
        return 1 - ein(seg(t, T_SLAM1 - 0.22, T_SLAM1))
    if t < T_GDOORC0:
        return eout(seg(t, T_GOPEN0, T_GOPEN1))
    return 1 - eio(seg(t, T_GDOORC0, T_GDOORC1))


def door_open_n(t):
    if t < T_OPEN0:
        return 0.0
    if t < T_SLAM2 - 0.2:
        return eout(seg(t, T_OPEN0 + 0.03, T_OPEN1 + 0.03))
    if t < T_BURST:
        return 1 - ein(seg(t, T_SLAM2 - 0.2, T_SLAM2))
    if t < T_BURST + 0.12:
        return eout(seg(t, T_BURST, T_BURST + 0.1))
    # rebounds shut
    return 1 - eio(seg(t, T_BURST + 0.14, T_BURST + 0.34))


def door_shake_n(t):
    a = 0.0
    if T_SLAM2 <= t < T_SLAM2 + 0.25:
        a = 4 * math.sin(t * 90) * (1 - seg(t, T_SLAM2, T_SLAM2 + 0.25))
    if T_REACH1 <= t < T_PULL0:
        a = 2.5 * math.sin(t * 55)
    if T_PULL0 <= t < T_FWIP:
        a = 6 * math.sin(t * 70)
    if T_FWIP <= t < T_FWIP + 0.2:
        a = 8 * math.sin(t * 90) * (1 - seg(t, T_FWIP, T_FWIP + 0.2))
    if T_SPLAT <= t < T_SPLAT + 0.25:
        a = 5 * math.sin(t * 90) * (1 - seg(t, T_SPLAT, T_SPLAT + 0.25))
    return a


def door_shake_g(t):
    a = 0.0
    for t0 in (T_SLAM1, T_SPLAT):
        if t0 <= t < t0 + 0.25:
            a = 5 * math.sin(t * 90) * (1 - seg(t, t0, t0 + 0.25))
    if T_GDOORC1 <= t < T_GDOORC1 + 0.15:
        a = 2 * math.sin(t * 90)
    return a


# ---------------------------------------------------------------- tug offset
def tug_dx(t):
    if T_TUG0 <= t < T_YANK:
        k = t - T_TUG0
        return 28 * math.sin(2 * math.pi * 1.7 * k) * (0.5 + 0.5 * seg(t, T_TUG0, T_YANK))
    if T_FT0 <= t < T_RIP:
        k = t - T_FT0
        f = 1.8 + 1.6 * seg(t, T_FT0, T_RIP)
        return 30 * math.sin(2 * math.pi * f * k) * (0.6 + 0.4 * seg(t, T_FT0, T_RIP))
    return 0.0


def carry_g(x, y, sc=1.0):
    """box bottom-centre when Grumpo carries it under his right arm."""
    return x + 102 * sc, y + 74 * sc


def over_n(x, y, sc=1.0):
    return x, y - 100 * sc


# ---------------------------------------------------------------- GRUMPO
def g_state(t):
    s = dict(x=GDX, y=GIN_Y, sc=0.85, layer="inside", rot=0.0, sx=1.0, sy=1.0, face=None, ex="angry", look=(1, 0),
             red=0.0, steam=0.0, stars=False, hands=None, handvis=(True, True), sheet=None)
    x, y, sc = GDX, GIN_Y, 0.85
    rest = lambda xx, yy, k=1.0: [(xx - 118 * k, yy + 52 * k), (xx + 118 * k, yy + 52 * k)]
    boxL = lambda bx: [(bx - BOXW / 2 - 4, GROUND - 58), (bx - BOXW / 2 + 30, GROUND - 92)]
    hands = rest(x, y, sc)
    if t < T_DASH0:
        s["ex"], s["look"] = ("grumpy", (0.5, 0)) if t < T_OPEN0 else ("angry", (1, 0.3))
    elif t < T_DASH1:
        p = eout(seg(t, T_DASH0, T_DASH1))
        x, y, sc = lerp(GDX, GXT, p), lerp(GIN_Y, GY, p), lerp(0.85, 1.0, p)
        s["layer"] = "inside" if p < 0.3 else "front"
        bl = boxL(BX0)
        r0 = rest(x, y, sc)
        hands = [(lerp(r0[0][0], bl[0][0], p), lerp(r0[0][1], bl[0][1], p)), (lerp(r0[1][0], bl[1][0], p), lerp(r0[1][1], bl[1][1], p))]
        s["ex"], s["look"] = "angry", (1, 0.4)
        s["rot"] = 8 * math.sin(math.pi * p)
    elif t < T_YANK:
        dx = tug_dx(t)
        x, y, sc = GXT + dx, GY, 1.0
        s["layer"] = "front"
        hands = boxL(BX0 + dx)
        s["look"] = (1, 0)
        if t < T_TUG0:
            s["ex"] = "angry"
            s["sx"], s["sy"] = squash(t, T_SLAP, 0.25, 0.12)
        else:
            s["face"] = "ouch" if int((t - T_TUG0) * 3) % 2 == 0 else None
            s["ex"] = "angry"
            s["rot"] = -6 - 4 * math.sin(2 * math.pi * 1.7 * (t - T_TUG0))
            s["red"] = 0.25 * seg(t, T_TUG0, T_YANK)
    elif t < T_GIN + 0.05:
        p = eout(seg(t, T_YANK, T_YANK + 0.22))
        q = eio(seg(t, T_YANK + 0.18, T_GIN))
        x = lerp(lerp(GXT, GXT - 26, p), GDX, q)
        y = lerp(GY, GIN_Y, q)
        sc = lerp(1.0, 0.85, q)
        s["layer"] = "front" if q < 0.55 else "inside"
        s["rot"] = -14 * p * (1 - q)
        s["ex"], s["look"] = "smug", (1, 0)
        bx, by = carry_g(x, y, sc)
        hands = [(bx - 62 * sc, by - 40 * sc), (bx + 52 * sc, by - 60 * sc)]
    elif t < T_STEP0:
        s["layer"] = "inside"
        s["ex"], s["look"] = "smug", (1, 0)
        if t >= T_GOPEN0 - 0.1:
            s["ex"] = "suspicious"
            s["look"] = (-1, 0.2) if T_LOOKL <= t < T_LOOKR else ((1, 0.2) if T_LOOKR <= t < 7.0 else (0, 0.6))
            if t >= 7.0:
                s["ex"] = "smug"
        bx, by = carry_g(x, y, sc)
        hands = [(bx - 62 * sc, by - 40 * sc), (bx + 52 * sc, by - 60 * sc)]
    elif t < T_SPRING:
        p = eio(seg(t, T_STEP0, T_STEP1))
        x = GDX
        y = lerp(GIN_Y, GY - 66, p) - 30 * math.sin(math.pi * p)
        sc = lerp(0.85, 1.0, p)
        s["layer"] = "inside" if p < 0.45 else "front"
        s["ex"], s["look"] = "smug", (0.3, -0.2)
        if t >= T_STEP1:
            s["face"] = "content"
            y += 3 * math.sin(t * 20)
        bx, by = carry_g(x, y, sc)
        hands = [(bx - 62 * sc, by - 40 * sc), (bx + 52 * sc, by - 60 * sc)]
    elif t < T_GLAND2:
        p = seg(t, T_SPRING, T_GLAND2)
        x, y = arcp(p, (GDX, GY - 66), (262, GY + 4), 330)
        sc = 1.0
        s["layer"] = "front"
        s["rot"] = -540 * eout(p)
        s["ex"], s["look"] = "shock", (0, -1)
        s["sx"], s["sy"] = (0.9, 1.12) if p < 0.15 else (1, 1)
        hands = [(x - 130, y - 70), (x + 130, y - 70)]
    elif t < T_UPRIGHT0:
        x, y, sc = 262, GY + 4, 1.0
        s["layer"] = "front"
        s["rot"] = -540
        s["sx"], s["sy"] = squash(t, T_GLAND2, 0.3, 0.2)
        s["face"] = "dizzy"
        s["stars"] = True
        hands = [(x - 120, y - 40), (x + 120, y - 40)]
    elif t < T_TIP0:
        x, y, sc = 262, GY, 1.0
        s["layer"] = "front"
        if t < T_UPRIGHT1:
            p = eio(seg(t, T_UPRIGHT0, T_UPRIGHT1))
            s["rot"] = lerp(-540, -720, p)
            y = GY - 60 * math.sin(math.pi * p)
            s["face"] = "dizzy"
        elif t < T_GLINT:
            s["ex"], s["look"] = "angry", (1, 0)
            s["red"] = eio(seg(t, T_UPRIGHT1, T_UPRIGHT1 + 0.3))
            s["steam"] = seg(t, T_UPRIGHT1 + 0.15, T_UPRIGHT1 + 0.35)
            x += 4 * math.sin(t * 70) * s["red"]
            s["sx"], s["sy"] = squash(t, T_UPRIGHT1, 0.25, 0.12)
        else:
            s["red"] = 1 - seg(t, T_GLINT, T_GLINT + 0.3)
            s["ex"], s["look"] = "smug", (1, 0.3)
        hands = rest(x, y)
    elif t < T_REACH0:
        p = seg(t, T_TIP0, T_TIP1)
        x = lerp(262, 566, eio(p))
        y = GY - 26 * abs(math.sin(p * math.pi * 4))
        sc = 1.0
        s["layer"] = "front"
        s["ex"], s["look"] = "smug", (1, 0.2)
        s["rot"] = 5 * math.sin(p * math.pi * 4)
        hands = [(x - 100, y + 10 - 20 * abs(math.sin(p * 12))), (x + 104, y + 6 - 20 * abs(math.cos(p * 12)))]
    elif t < T_PULL0:
        x, y, sc = 566, GY, 1.0
        s["layer"] = "front"
        p = eio(seg(t, T_REACH0, T_REACH1))
        r = rest(x, y)
        hands = [r[0], (lerp(r[1][0], SLOT[0] - 14, p), lerp(r[1][1], SLOT[1], p))]
        s["ex"], s["look"] = "smug", (1, 0)
        if t >= T_REACH1:
            s["handvis"] = (True, False)
            s["ex"] = "suspicious"
            s["rot"] = 5 + 3 * math.sin(t * 22)
            x += 6
            hands = [r[0], (SLOT[0] - 4, SLOT[1])]
    elif t < T_POP:
        s["layer"] = "front"
        if t < T_FWIP:
            p = seg(t, T_PULL0, T_FWIP)
            x = lerp(572, 442, eio(p))
            y = GY
            s["face"] = "ouch"
            s["rot"] = -9 - 3 * math.sin(t * 30)
            s["red"] = 0.3 * p
            hx = lerp(SLOT[0] - 4, x + 118, eout(seg(t, T_PULL0, T_PULL0 + 0.35)))
            hy = lerp(SLOT[1], y + 20, eout(seg(t, T_PULL0, T_PULL0 + 0.35)))
            hands = [(x + 70, hy + 30), (hx, hy)]
            # sheet from slot to hand
            sx0, sy0 = SLOT[0], SLOT[1] + 6
            pts = []
            for k in range(9):
                q = k / 8
                px = lerp(sx0, hx, q)
                py = lerp(sy0, hy, q) + 70 * math.sin(math.pi * q) * (1 - 0.6 * p) + 6 * math.sin(t * 40 + q * 6)
                pts.append((px, py))
            s["sheet"] = pts
        else:
            p = seg(t, T_FWIP, T_POP)
            x = lerp(442, 420, eout(seg(t, T_FWIP, T_FWIP + 0.15)))
            y = GY
            s["ex"], s["look"] = "smug", (1, 0.4)
            hx, hy = x + 118, y + 4 - 30 * eio(seg(t, T_FWIP, T_FWIP + 0.2))
            wav = math.sin((t - T_FWIP) * 34) * seg(t, T_FWIP + 0.1, T_FWIP + 0.2)
            hands = [(x - 116, y + 50), (hx, hy + 14 * wav)]
            L0 = 300 * (1 - 0.15 * eout(seg(t, T_FWIP, T_FWIP + 0.2)))
            pts = []
            for k in range(9):
                q = k / 8
                ang = math.radians(80 + 30 * wav * q * q)
                px = hx + 10 * q + 40 * wav * q * q
                py = hy + 6 + L0 * q
                pts.append((px, py))
            s["sheet"] = pts
        hands = hands
    elif t < T_GRAB:
        x, y, sc = 420, GY, 1.0
        s["layer"] = "front"
        if t < T_LAUGH0:
            s["ex"], s["look"] = "shock", (1, 0.3)
            s["sx"], s["sy"] = squash(t, T_POP, 0.2, 0.12)
            hands = [(x + 40, y + 40), (x + 170, y + 30)]
        elif t < T_BURST:
            p = eout(seg(t, T_LAUGH0, T_LAUGH0 + 0.2))
            s["face"] = "laugh"
            y -= 10 * abs(math.sin(t * 16))
            hands = [(lerp(x + 40, x - 58, p), lerp(y + 40, y - 150, p)), (lerp(x + 170, x + 58, p), lerp(y + 30, y - 150, p))]
        else:
            s["ex"], s["look"] = "shock", (1, -0.6)
            hands = [(x - 58, y - 150), (x + 58, y - 150)]
    elif t < T_FT0:
        p = eio(seg(t, T_GRAB, T_FT0))
        x, y, sc = lerp(420, GXT, p), GY, 1.0
        s["layer"] = "front"
        s["ex"], s["look"] = "angry", (1, -0.3 + 0.3 * p)
        bl = boxL(BX0)
        hands = [(lerp(x - 58, bl[0][0], p), lerp(y - 150, bl[0][1], p)), (lerp(x + 58, bl[1][0], p), lerp(y - 150, bl[1][1], p))]
    elif t < T_RIP:
        dx = tug_dx(t)
        p = seg(t, T_FT0, T_RIP)
        x, y, sc = GXT + dx - 18 * p, GY, 1.0
        s["layer"] = "front"
        hands = boxL(BX0 + dx)
        hands = [(hands[0][0] - 10 * p, hands[0][1]), (hands[1][0] - 10 * p, hands[1][1])]
        s["face"] = "ouch" if int((t - T_FT0) * 4) % 2 == 0 else "chatter"
        s["rot"] = -8 - 5 * math.sin(2 * math.pi * 2.5 * (t - T_FT0))
        s["red"] = 0.6 * p
        s["sx"] = 1 + 0.08 * p
        s["sy"] = 1 - 0.05 * p
    elif t < T_SPLAT:
        p = seg(t, T_RIP, T_SPLAT)
        x, y = arcp(eout(p), (GXT - 18, GY), (334, GY - 50), 40)
        s["layer"] = "front"
        s["ex"], s["look"] = "shock", (1, -0.5)
        s["rot"] = -25 * p
        hands = [(x - 130, y - 80), (x + 120, y - 90)]
    else:
        x = 334
        k = t - T_SPLAT
        s["layer"] = "front"
        if k < 0.35:
            y = GY - 50
            s["sx"], s["sy"] = 0.76 + 0.24 * seg(t, T_SPLAT + 0.2, T_SPLAT + 0.35), 1.14 - 0.14 * seg(t, T_SPLAT + 0.2, T_SPLAT + 0.35)
            s["face"] = "dizzy"
        else:
            y = lerp(GY - 50, GY, eio(seg(t, T_SPLAT + 0.35, T_SPLAT + 0.7)))
            s["face"] = "dizzy" if t < 17.0 else None
            s["stars"] = t < 17.0
            s["ex"] = "grumpy"
            s["look"] = (1, 0.3)
            if t >= T_LEAP0:
                s["ex"], s["look"] = "shock", (1, -0.2)
            if t >= T_CATUP + 0.2:
                s["ex"], s["look"], s["face"] = "grumpy", (1, 0), "flat"
            if t >= 20.0:
                s["face"], s["look"] = None, (1, 0)
                s["ex"] = "suspicious"
            if t >= 20.4:
                s["face"] = "flat"
        hands = rest(x, y)
    s.update(x=x, y=y, sc=sc, hands=s["hands"] or hands)
    return s


# ---------------------------------------------------------------- NIBBO
def n_state(t):
    s = dict(x=NDX, y=NIN_Y, sc=0.85, layer="inside", rot=0.0, sx=1.0, sy=1.0, face=None, ex="happy", look=(-1, 0),
             stars=False, hands=None, peek=False)
    x, y, sc = NDX, NIN_Y, 0.85
    rest = lambda xx, yy, k=1.0: [(xx - 104 * k, yy + 46 * k), (xx + 104 * k, yy + 46 * k)]
    boxR = lambda bx: [(bx + BOXW / 2 + 26, GROUND - 92), (bx + BOXW / 2 + 6, GROUND - 56)]
    up = lambda xx, yy, k=1.0: [(xx - 54 * k, yy - 100 * k), (xx + 54 * k, yy - 100 * k)]
    hands = rest(x, y, sc)
    if t < T_DASH0:
        s["face"] = "frown"
    elif t < T_DASH1:
        p = eout(seg(t, T_DASH0 + 0.02, T_DASH1))
        x, y, sc = lerp(NDX, NXT, p), lerp(NIN_Y, NY, p), lerp(0.85, 1.0, p)
        s["layer"] = "inside" if p < 0.3 else "front"
        br = boxR(BX0)
        r0 = rest(x, y, sc)
        hands = [(lerp(r0[0][0], br[1][0] - 10, p), lerp(r0[0][1], br[1][1], p)), (lerp(r0[1][0], br[0][0], p), lerp(r0[1][1], br[0][1], p))]
        hands = [hands[1], hands[0]] if False else hands
        s["face"] = "frown"
        s["rot"] = -8 * math.sin(math.pi * p)
    elif t < T_YANK:
        dx = tug_dx(t)
        x, y, sc = NXT + dx, NY, 1.0
        s["layer"] = "front"
        br = boxR(BX0 + dx)
        hands = [br[1], br[0]]
        if t < T_TUG0:
            s["face"] = "frown"
            s["sx"], s["sy"] = squash(t, T_SLAP + 0.02, 0.25, 0.14)
        else:
            s["face"] = "strain"
            s["rot"] = 6 + 4 * math.sin(2 * math.pi * 1.7 * (t - T_TUG0))
    elif t < T_NLAND1:
        p = seg(t, T_YANK, T_NLAND1)
        x, y = arcp(eout(p), (NXT + tug_dx(T_YANK - 0.001), NY), (468, GROUND - NR * 0.62), 70)
        sc = 1.0
        s["layer"] = "front"
        s["face"] = "wow"
        s["look"] = (-1, 0)
        s["rot"] = -70 * p
        hands = [(x - 120, y - 30), (x - 90, y + 40)]
    elif t < T_SLAM1:
        p = eout(seg(t, T_NLAND1, T_SLAM1))
        x = lerp(468, 404, p)
        y = GROUND - NR * 0.62 + 2
        s["layer"] = "front"
        s["sx"], s["sy"] = 1.25, 0.62
        s["rot"] = -6
        s["face"] = "splat"
        hands = [(x - 150, y + 20), (x + 120, y + 30)]
    elif t < T_PEEL:
        x, y = 400, NY - 4
        s["layer"] = "front"
        s["sx"], s["sy"] = 0.8, 1.08
        s["face"] = "splat"
        hands = [(x - 96, y - 20), (x + 90, y - 30)]
    elif t < T_NHOP0:
        p = eio(seg(t, T_PEEL, T_PEEL + 0.25))
        x, y = lerp(400, 432, p), NY - 40 * math.sin(math.pi * p)
        s["layer"] = "front"
        if t < T_IDEA - 0.2:
            s["face"], s["stars"] = "dizzy", True
        elif t < T_IDEA:
            s["face"], s["look"] = "frown", (-1, 0.4)
        else:
            s["face"], s["look"] = "sly", (-1, -0.3)
        s["sx"], s["sy"] = squash(t, T_PEEL + 0.25, 0.25, 0.15)
        hands = rest(x, y)
    elif t < T_UNDER0:
        p = seg(t, T_NHOP0, T_UNDER0)
        x, y = arcp(p, (432, NY), (472, NY), 150)
        s["layer"] = "front"
        s["face"], s["look"] = "sly", (-1, -0.4)
        hands = rest(x, y)
        if 0.3 < p < 0.75:
            q = math.sin(math.pi * (p - 0.3) / 0.45)
            hands[0] = (lerp(x - 104, GBELL[0] + 8, q), lerp(y + 46, GBELL[1], q))
    elif t < T_SPRING:
        p = eio(seg(t, T_UNDER0, T_UNDER1))
        x = lerp(472, GDX, p)
        y = lerp(NY, GROUND - 26, p)
        s["sx"], s["sy"] = lerp(1, 1.15, p), lerp(1, 0.36, p)
        s["layer"] = "under" if p > 0.5 else "front"
        s["face"] = "sly"
        s["look"] = (-1, 0)
        hands = [(x - 100 * s["sx"], y + 10), (x + 100 * s["sx"], y + 10)]
        if t >= T_UNDER1:
            s["peek"] = True
    elif t < T_NLAND2:
        p = seg(t, T_SPRING, T_NLAND2)
        x, y = arcp(p, (GDX, GROUND - 26), (472, NY), 220)
        s["layer"] = "front"
        s["face"] = "joy"
        s["sx"], s["sy"] = (0.85, 1.2) if p < 0.3 else (1, 1)
        s["rot"] = 20 * math.sin(math.pi * p)
        hands = up(x, y)
    elif t < T_NRUN0:
        x, y = 472, NY
        s["layer"] = "front"
        s["face"] = "wow" if t < T_NCATCH else None
        s["ex"] = "joy"
        s["look"] = (-0.6, -1)
        if t < T_NCATCH:
            s["sx"], s["sy"] = squash(t, T_NLAND2, 0.22, 0.15)
        else:
            s["sx"], s["sy"] = squash(t, T_NCATCH, 0.22, 0.2)
        hands = up(x, y)
    elif t < T_BURST:
        p = eio(seg(t, T_NRUN0, T_NIN))
        x = lerp(472, NDX, p)
        y = lerp(NY, NIN_Y, p) - 30 * abs(math.sin(p * math.pi * 3)) * (p < 1)
        sc = lerp(1.0, 0.85, p)
        s["layer"] = "front" if p < 0.6 else "inside"
        s["face"] = "sly"
        s["look"] = (-1, 0)
        hands = up(x, y, sc)
    elif t < T_GRAB:
        p = seg(t, T_BURST, T_GRAB)
        gx = 420
        tx, ty = gx + BOXW / 2 + 70, GY - 150 - BOXH / 2 - 20
        x, y = arcp(eout(p), (NDX, NIN_Y), (tx, ty), 120)
        sc = lerp(0.85, 1.0, p)
        s["layer"] = "inside" if p < 0.15 else "front"
        s["face"] = "frown"
        s["look"] = (-1, 0)
        s["rot"] = -30 * p
        hands = [(x - 110, y - 20), (x - 90, y + 30)]
    elif t < T_FT0:
        p = eio(seg(t, T_GRAB, T_FT0))
        x = lerp(420 + BOXW / 2 + 70, NXT, p)
        y = lerp(GY - 150 - BOXH / 2 - 20, NY, p)
        s["layer"] = "front"
        s["face"] = "frown"
        s["rot"] = -30 * (1 - p)
        bxp = lerp(420, BX0, p)
        byb = lerp(GY - 150, GROUND, p)
        hands = [(bxp + BOXW / 2 + 6, byb - 70), (bxp + BOXW / 2 + 26, byb - 100)]
    elif t < T_RIP:
        dx = tug_dx(t)
        p = seg(t, T_FT0, T_RIP)
        x, y = NXT + dx + 18 * p, NY
        s["layer"] = "front"
        br = boxR(BX0 + dx)
        hands = [(br[1][0] + 10 * p, br[1][1]), (br[0][0] + 10 * p, br[0][1])]
        s["face"] = "strain"
        s["rot"] = 8 + 5 * math.sin(2 * math.pi * 2.5 * (t - T_FT0))
        s["sx"], s["sy"] = 1 + 0.08 * p, 1 - 0.05 * p
    elif t < T_SPLAT:
        p = seg(t, T_RIP, T_SPLAT)
        x, y = arcp(eout(p), (NXT + 18, NY), (768, NY - 50), 40)
        s["layer"] = "front"
        s["face"] = "wow"
        s["look"] = (-1, -0.4)
        s["rot"] = 25 * p
        hands = [(x - 110, y - 90), (x + 120, y - 70)]
    else:
        x = 768
        k = t - T_SPLAT
        s["layer"] = "front"
        if k < 0.35:
            y = NY - 50
            s["sx"], s["sy"] = 0.78 + 0.22 * seg(t, T_SPLAT + 0.2, T_SPLAT + 0.35), 1.12 - 0.12 * seg(t, T_SPLAT + 0.2, T_SPLAT + 0.35)
            s["face"] = "splat"
        else:
            y = lerp(NY - 50, NY, eio(seg(t, T_SPLAT + 0.35, T_SPLAT + 0.7)))
            s["face"] = "dizzy" if t < 17.0 else "frown"
            s["stars"] = t < 17.0
            s["look"] = (-1, 0.3)
            if t >= T_LEAP0:
                s["face"], s["look"] = "wow", (-1, -0.2)
            if t >= T_CATUP + 0.2:
                s["face"], s["look"] = "flat", (-1, 0)
            if t >= 20.0:
                s["face"], s["look"] = "frown", (-1, 0)
            if t >= 20.4:
                s["face"] = "flat"
        hands = rest(x, y)
    s.update(x=x, y=y, sc=sc, hands=s["hands"] or hands)
    return s


# ---------------------------------------------------------------- BOX
def box_state(t, g, n):
    """returns (mode, x, yb, rot, scale, sx, sy, layer, extra)."""
    if t < T_LAND:
        p = seg(t, 0, T_LAND)
        x, y = arcp(p, (1080, 1160), (BX0, GROUND), -60)
        y = lerp(1160, GROUND, ein(p))
        return dict(mode="box", x=x, yb=y, rot=-200 * (1 - p), sc=1.0, sx=1, sy=1, layer="front")
    if t < T_YANK:
        sx, sy = squash(t, T_LAND, 0.3, 0.25)
        if T_LAND + 0.3 <= t < T_LAND + 0.5:
            pass
        return dict(mode="box", x=BX0 + tug_dx(t), yb=GROUND, rot=0, sc=1.0, sx=sx, sy=sy, layer="front",
                    strain=0.5 * seg(t, T_TUG0, T_YANK))
    if t < T_SPRING:
        bx, by = carry_g(g["x"], g["y"], g["sc"])
        if t < T_YANK + 0.2:
            p = eout(seg(t, T_YANK, T_YANK + 0.2))
            bx, by = lerp(BX0, bx, p), lerp(GROUND, by, p)
        return dict(mode="box", x=bx, yb=by, rot=-8, sc=0.9 * g["sc"], sx=1, sy=1, layer=g["layer"], held="g")
    if t < T_NCATCH:
        p = seg(t, T_SPRING, T_NCATCH)
        a = carry_g(GDX, GY - 66, 1.0)
        b = over_n(472, NY)
        x, y = arcp(p, a, b, 300)
        return dict(mode="box", x=x, yb=y, rot=-8 - 352 * eout(p), sc=0.9, sx=1, sy=1, layer="front")
    if t < T_SLAM2 + 0.05:
        bx, by = over_n(n["x"], n["y"], n["sc"])
        sq = squash(t, T_NCATCH, 0.22, 0.2)
        return dict(mode="box", x=bx, yb=by + 10 * (1 - sq[1]) * 4, rot=0, sc=0.85 * n["sc"], sx=sq[0], sy=sq[1], layer=n["layer"], held="n")
    if t < T_POP:
        return dict(mode="none", layer="none")
    if t < T_GRAB:
        x, y = g["x"], g["y"]
        if t < T_LAUGH0:
            p = eback(seg(t, T_POP, T_POP + 0.18))
            return dict(mode="box", x=x + 104, yb=y + 70, rot=-6, sc=0.9 * max(0.05, p), sx=1, sy=1, layer="front", held="g")
        p = eout(seg(t, T_LAUGH0, T_LAUGH0 + 0.2))
        bx, by = lerp(x + 104, x, p), lerp(y + 70, y - 140, p)
        if t >= T_LAUGH0 + 0.2 and t < T_BURST:
            by -= 10 * abs(math.sin(t * 16))
        return dict(mode="box", x=bx, yb=by, rot=lerp(-6, 0, p), sc=0.9, sx=1, sy=1, layer="front", held="g")
    if t < T_FT0:
        p = eio(seg(t, T_GRAB, T_FT0))
        return dict(mode="box", x=lerp(420, BX0, p), yb=lerp(GY - 150, GROUND, p), rot=8 * math.sin(math.pi * p), sc=lerp(0.9, 1.0, p),
                    sx=1, sy=1, layer="front")
    if t < T_RIP:
        p = seg(t, T_FT0, T_RIP)
        j = math.sin(t * 60) * p
        return dict(mode="box", x=BX0 + tug_dx(t), yb=GROUND, rot=0, sc=1.0, sx=1 + 0.22 * p + 0.02 * j, sy=1 - 0.1 * p, layer="front",
                    strain=0.4 + 0.6 * p)
    k = t - T_RIP
    hop = 70 * math.sin(math.pi * min(1, k / 0.3)) if k < 0.3 else 0
    sq = squash(t, T_RIP + 0.3, 0.3, 0.2)
    return dict(mode="open", x=BX0, yb=GROUND - hop, rot=0, sc=1.0, sx=sq[0], sy=sq[1], layer="front")


# ---------------------------------------------------------------- drawing chars
def draw_box(b, t):
    if b["mode"] != "box":
        return ""
    sc = b["sc"]
    inner = box_front(0, 0, 0, b["sx"], b["sy"], 0, b.get("strain", 0.0), t)
    return f'<g transform="translate({b["x"]:.1f} {b["yb"]:.1f}) rotate({b["rot"]:.1f}) scale({sc:.3f})">{inner}</g>'


def draw_grumpo(ctx, g, t, mid=""):
    x, y, rot = g["x"], g["y"], g["rot"]
    o = [shadow(x, GROUND + 2, 120 * g["sc"], 1.0) if g["layer"] == "front" and y > GY - 90 else ""]
    body = []
    hs = g["hands"]
    body.append(arms_only(x, y, GR, hs, INK, 12))
    ex = g["ex"] if g["face"] is None else "none"
    body.append(grumpo(ctx, x, y, GS, ex, g["red"], "none", g["look"], rot, g["sx"], g["sy"], False, 0, None, g["steam"], t))
    if g["face"]:
        body.append(g_face2(x, y, GS, rot, g["sx"], g["sy"], g["face"], t, g["look"], g["red"]))
    body.append(mid)
    if g["handvis"][0]:
        body.append(hand(hs[0][0], hs[0][1], GFILL, 16))
    if g["handvis"][1]:
        body.append(hand(hs[1][0], hs[1][1], GFILL, 16))
    if g["stars"]:
        body.append(stars_ring(x, y - 120, t, 80))
    o.append(wrap_scale("".join(body), x, y + GR, g["sc"]) if g["sc"] != 1.0 else "".join(body))
    return "".join(o)


def draw_nibbo(ctx, n, t, mid=""):
    x, y, rot = n["x"], n["y"], n["rot"]
    o = [shadow(x, GROUND + 2, 100 * n["sc"], 1.0) if n["layer"] == "front" and y > NY - 90 else ""]
    body = []
    hs = n["hands"]
    body.append(arms_only(x, y, NR, hs, NS, 9))
    ex = n["ex"] if n["face"] is None else "none"
    body.append(nibbo(ctx, x, y, NR, ex, rot=rot, sx=n["sx"], sy=n["sy"]))
    if n["face"]:
        body.append(n_face2(x, y, NR, rot, n["sx"], n["sy"], n["face"], t, n["look"]))
    body.append(mid)
    body.append(hand(hs[0][0], hs[0][1], NB, 13))
    body.append(hand(hs[1][0], hs[1][1], NB, 13))
    if n["stars"]:
        body.append(stars_ring(x, y - 100, t, 74))
    o.append(wrap_scale("".join(body), x, y + NR, n["sc"]) if n["sc"] != 1.0 else "".join(body))
    return "".join(o)


def peek_eyes(t):
    lx = 0.6 * math.sin(t * 2.5)
    x, y = GDX + 98, GROUND + 2
    return (f'<ellipse cx="{x+14}" cy="{y+4}" rx="30" ry="18" fill="{NB}" stroke="{NS}" stroke-width="4"/>'
            f'<ellipse cx="{x+4+lx*3:.1f}" cy="{y}" rx="5" ry="7" fill="#2a1a10"/><ellipse cx="{x+24+lx*3:.1f}" cy="{y}" rx="5" ry="7" fill="#2a1a10"/>'
            f'<circle cx="{x+6+lx*3:.1f}" cy="{y-3}" r="1.8" fill="#fff"/><circle cx="{x+26+lx*3:.1f}" cy="{y-3}" r="1.8" fill="#fff"/>')


# ---------------------------------------------------------------- camera
CK = [(0.0, (560, 1440, 1.40)), (0.4, (540, 1462, 1.45)), (0.95, (540, 1500, 1.56)), (1.75, (540, 1500, 1.58)),
      (2.0, (540, 1480, 1.48)), (3.25, (540, 1480, 1.50)), (3.6, (460, 1490, 1.52)), (4.0, (420, 1500, 1.64)),
      (4.9, (420, 1500, 1.62)), (5.35, (430, 1470, 1.50)), (6.1, (390, 1480, 1.52)), (7.4, (370, 1484, 1.58)),
      (7.65, (420, 1440, 1.40)), (8.4, (460, 1440, 1.38)), (9.0, (560, 1470, 1.42)), (9.8, (420, 1486, 1.52)),
      (10.5, (560, 1490, 1.50)), (11.2, (650, 1500, 1.62)), (12.9, (610, 1490, 1.56)), (13.4, (520, 1462, 1.48)),
      (14.0, (560, 1450, 1.42)), (14.6, (540, 1480, 1.50)), (15.75, (540, 1494, 1.62)), (16.15, (540, 1470, 1.40)),
      (17.1, (540, 1480, 1.44)), (17.6, (540, 1520, 1.56)), (18.3, (540, 1600, 1.86)), (18.9, (540, 1664, 2.40)),
      (19.75, (540, 1664, 2.40)), (20.35, (540, 1530, 1.50)), (DUR, (540, 1530, 1.53))]
SHAKES = [(T_LAND, 6, 0.18), (T_SLAP, 6, 0.2), (T_YANK, 4, 0.15), (T_SLAM1, 11, 0.3), (T_SPRING, 9, 0.3),
          (T_GLAND2, 9, 0.25), (T_SLAM2, 10, 0.3), (T_POP, 5, 0.2), (T_BURST, 10, 0.3), (T_RIP, 18, 0.5),
          (T_SPLAT, 9, 0.25), (T_LEAP1, 4, 0.15)]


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
    if T_FT0 + 0.6 <= t < T_RIP:
        amp = max(amp, 2.5)
    if z < 2.0:
        cy -= 70
        z *= 1.04
    else:
        cy -= 30
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- cat state
def cat_layer(t, box):
    """returns (svg_on_sill, svg_in_box_mid) — the in-box part is drawn between box back and front."""
    look = (0, 0)
    eyes = "open"
    if t < T_LAND:
        look = (0.6, 0.6 * seg(t, 0, T_LAND))
    elif t < T_PULL0:
        look = (0, 1)
    if 0.95 <= t < 3.25 or T_FT0 <= t < T_RIP:
        look = (tug_dx(t) / 30, 1)
    if T_SLAM1 <= t < T_SLAM1 + 0.25 or T_SLAM2 <= t < T_SLAM2 + 0.25:
        eyes = "closed"
    if T_SPRING <= t < T_NCATCH:
        look = (0.3, -0.2)
        eyes = "wide"
    if T_PULL0 <= t < T_POP + 0.4:
        look = (1, 0.8)
    if T_RIP <= t < T_FISH0:
        eyes = "wide"
        look = (0, -0.6)
    if t >= T_FISH0:
        eyes = "wide"
        look = (0, 0.8)
    blink = (t % 3.1) < 0.12 and eyes == "open"
    if blink:
        eyes = "closed"
    sill = ""
    inbox = ""
    if t < T_LEAP0:
        crouch = eio(seg(t, T_FISH1 - 0.25, T_LEAP0))
        tail = 30 if T_FISH0 <= t else 0
        sill = cat_sit(WINX, SILL, look, eyes, t, tail, crouch, "o" if t >= T_RIP and t < T_FISH0 else "w")
    elif t < T_LEAP1:
        p = seg(t, T_LEAP0, T_LEAP1)
        x, y = arcp(p, (WINX, SILL - 60), (BX0, GROUND - BOXH - 20), 90)
        sill = cat_leap(x, y, lerp(-20, 70, p), t)
    else:
        rise = eout(seg(t, T_CATUP - 0.15, T_CATUP + 0.15))
        e = "closed" if 18.5 <= t < 19.9 else "open"
        if t >= T_WINK:
            e = "wink"
        lk = (0, 0.3)
        inbox = cat_inbox(BX0, GROUND - BOXH * box["sy"] - 4, rise, lk, e, True, t)
    return sill, inbox


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    b = box_state(t, g, n)
    L = [wall_svg(t), window_svg(t)]
    sill_cat, inbox_cat = cat_layer(t, b)
    L.append(sill_cat if t < T_LEAP0 else "")
    L.append(bell_svg(*GBELL, press=1.0 if (T_BELL <= t < T_BELL + 0.2 or T_BELL2 - 0.05 <= t < T_BELL2 + 0.2) else 0.0))
    L.append(bell_svg(*NBELL, press=1.0 if T_BELL <= t < T_BELL + 0.2 else 0.0))

    # doors with interiors + inside characters
    for (dx, clip, col, dark, hinge, op, sh, slot, who) in (
            (GDX, "gdoorclip", "#7a52c8", "#4a2c90", -1, door_open_g(t), door_shake_g(t), False, "g"),
            (NDX, "ndoorclip", "#f2c230", "#c8901a", 1, door_open_n(t), door_shake_n(t), True, "n")):
        L.append(door_back(dx, clip))
        inside = []
        if who == "g" and g["layer"] == "inside":
            mid = draw_box(b, t) if b.get("held") == "g" and b["layer"] == "inside" else ""
            inside.append(draw_grumpo(ctx, g, t, mid))
        if who == "n" and n["layer"] == "inside":
            mid = draw_box(b, t) if b.get("held") == "n" and b["layer"] == "inside" else ""
            inside.append(draw_nibbo(ctx, n, t, mid))
        if inside:
            L.append(f'<g clip-path="url(#{clip})">{"".join(inside)}</g>')
        L.append(door_panel(dx, col, dark, hinge, op, sh, slot))
        L.append(door_front(dx))

    L.append(deck_svg())
    # mats
    hump = 0.0
    if T_UNDER0 + 0.15 <= t < T_SPRING:
        hump = eout(seg(t, T_UNDER0 + 0.15, T_UNDER1))
        if T_STEP1 - 0.1 <= t:
            hump *= 0.8
    if n["layer"] == "under" and t < T_SPRING:
        L.append(draw_nibbo(ctx, n, t))
    if t < T_SPRING:
        L.append(mat_svg(GDX, hump, t))
    else:
        p = seg(t, T_SPRING, T_SPRING + 0.7)
        if p < 1:
            mx, my = arcp(p, (GDX, GROUND - 30), (150, GROUND), 260)
            L.append(f'<g transform="translate({mx-GDX:.1f} {my-GROUND:.1f}) rotate({-400*p:.1f} {GDX} {GROUND})">{mat_svg(GDX, 0, t)}</g>')
        else:
            L.append(f'<g transform="translate({150-GDX} 0)">{mat_svg(GDX, 0, t)}</g>')
    L.append(mat_svg(NDX, 0, t))
    if n.get("peek") and t < T_SPRING:
        L.append(peek_eyes(t))

    # open box back (before contents/cat)
    if b["mode"] == "open":
        L.append(box_open_back(b["x"], b["yb"], t, b["sy"]))
        # fish toy
        if T_FISH0 <= t < T_LEAP1 + 0.05:
            p = seg(t, T_FISH0, T_FISH1)
            fy = GROUND - BOXH - 60 - 140 * math.sin(math.pi * min(1, p))
            if p >= 1:
                fy = GROUND - BOXH - 30
            L.append(fish_toy(BX0 + 10, fy, 360 * p, 1.0))
        L.append(inbox_cat)
        L.append(box_open_front(b["x"], b["yb"], t, b["sy"]))
    elif b["mode"] == "box" and b.get("held") is None and b["layer"] == "front":
        L.append(shadow(b["x"], GROUND + 2, 90, 1.0) if b["yb"] > GROUND - 60 else "")
        L.append(draw_box(b, t))

    # front characters (box held drawn between body and hands)
    gm = draw_box(b, t) if b.get("held") == "g" and b["layer"] == "front" else ""
    nm = draw_box(b, t) if b.get("held") == "n" and b["layer"] == "front" else ""
    if g["sheet"]:
        gm += sheet(g["sheet"])
    order = [("n", n), ("g", g)]
    if T_BURST <= t < T_RIP:
        order = [("g", g), ("n", n)]
    for who, st in order:
        if st["layer"] != "front":
            continue
        if who == "g":
            L.append(draw_grumpo(ctx, g, t, gm))
        else:
            L.append(draw_nibbo(ctx, n, t, nm))
    # mail-slot arm on top of the door when reaching in
    # peanuts pile + flying
    L.append(flying_peanuts(t))
    L.append(pile_svg(pile_p(t), t))
    if b["mode"] == "open" and t >= T_RIP + 0.4:
        # keep the box (and the cat) readable above the pile
        L.append(box_open_front(b["x"], b["yb"], t, b["sy"]) if False else "")
    if t >= T_LEAP0 and t < T_LEAP1:
        L.append(sill_cat)

    FX = []
    FX.append(speed_lines(b["x"] + 80, b["yb"] - 60, 160, 0.8 * (1 - seg(t, 0.2, T_LAND))) if t < T_LAND else "")
    FX.append(impact(BX0, GROUND - 20, seg(t, T_LAND, T_LAND + 0.25), "#ffffff"))
    for (bx, by) in (GBELL, NBELL):
        FX.append(symbol(bx, by - 70, "♪", seg(t, T_BELL, T_BELL + 0.7), "#ffb020"))
    FX.append(symbol(GBELL[0], GBELL[1] - 70, "♪", seg(t, T_BELL2, T_BELL2 + 0.7), "#ffb020"))
    FX.append(impact(BX0, GROUND - 60, seg(t, T_SLAP, T_SLAP + 0.25)))
    FX.append(bolt(g["x"] + 40, g["y"] + 10, n["x"] - 30, n["y"] - 8, seg(t, T_GLARE0, T_GLARE1), t))
    for k in range(3):
        FX.append(sweat(n["x"] + (50 if k % 2 else -60), n["y"] - 70, seg(t, T_TUG0 + 0.3 + k * 0.4, T_TUG0 + 0.7 + k * 0.4), 0.9))
    FX.append(impact(GDX + 70, 1560, seg(t, T_SLAM1, T_SLAM1 + 0.3)))
    FX.append(dust(GDX, WB - 40, seg(t, T_SLAM1, T_SLAM1 + 0.45), 0.8, "#ffffff", "#c8d2de"))
    FX.append(symbol(n["x"], n["y"] - NR - 60, "!", seg(t, T_IDEA, T_IDEA + 0.55), "#ffb020"))
    FX.append(symbol(g["x"], g["y"] - GR - 40, "?", seg(t, T_LOOKL, T_LOOKR + 0.4), "#ffb020") if T_GOPEN0 <= t < 7.4 else "")
    FX.append(impact(GDX, GROUND - 40, seg(t, T_SPRING, T_SPRING + 0.3)))
    FX.append(impact(262, GY + 60, seg(t, T_GLAND2, T_GLAND2 + 0.3)))
    FX.append(impact(NDX, 1560, seg(t, T_SLAM2, T_SLAM2 + 0.3)))
    FX.append(dust(NDX, WB - 40, seg(t, T_SLAM2, T_SLAM2 + 0.45), 0.8, "#ffffff", "#c8d2de"))
    FX.append(glint(SLOT[0], SLOT[1], seg(t, T_GLINT, T_GLINT + 0.45), 1.0))
    FX.append(impact(SLOT[0], SLOT[1] + 30, seg(t, T_FWIP, T_FWIP + 0.25)))
    FX.append(impact(g["x"] + 104, g["y"] + 20, seg(t, T_POP, T_POP + 0.28), "#ffe8c0"))
    FX.append(impact(NDX, 1560, seg(t, T_BURST, T_BURST + 0.3)))
    FX.append(symbol(g["x"], g["y"] - GR - 200, "!", seg(t, T_BURST + 0.05, T_BURST + 0.5), "#e8453a"))
    FX.append(impact(BX0, GROUND - 130, seg(t, T_RIP, T_RIP + 0.35), "#ffffff"))
    FX.append(impact(334 - 60, GY - 60, seg(t, T_SPLAT, T_SPLAT + 0.25)))
    FX.append(impact(768 + 60, NY - 60, seg(t, T_SPLAT, T_SPLAT + 0.25)))
    FX.append(impact(BX0, GROUND - BOXH - 30, seg(t, T_LEAP1, T_LEAP1 + 0.25), "#ffffff"))
    if T_CATUP + 0.1 <= t < 19.9:
        for k in range(3):
            q = ((t - T_CATUP) * 0.8 + k / 3) % 1
            FX.append(f'<text x="{BX0 + 70 + 30*math.sin(q*6+k):.1f}" y="{GROUND - BOXH - 110 - 120*q:.1f}" font-family="DejaVu Sans" font-size="{40+20*q:.0f}" fill="#ff5a7a" stroke="#fff" stroke-width="4" paint-order="stroke" opacity="{(1-q):.2f}" text-anchor="middle">♥</text>')
    FX.append(star_twinkle(BX0 + 30, GROUND - BOXH - 90, seg(t, T_WINK, T_WINK + 0.5)))
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    return overlay(svg, hook_title(t + 0.12, "Who ordered", "THIS PACKAGE?"))


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "whoosh", 0.8, 1.0); sfx(0.02, "fall_whistle", 0.4, 1.6)
    sfx(T_LAND, "thud", 1.0, 1.0); sfx(T_LAND + 0.01, "box_knock", 0.3, 1.4)
    sfx(T_BELL, "doorbell", 0.9, 1.0); sfx(T_BELL + 0.03, "doorbell", 0.7, 1.12)
    sfx(T_OPEN0, "creak", 0.6, 1.4); sfx(T_OPEN0 + 0.03, "creak", 0.5, 1.7)
    sfx(T_DASH0, "zoom", 0.8, 1.0); sfx(T_DASH0 + 0.03, "zoom", 0.7, 1.4)
    sfx(T_SLAP, "slap", 1.0, 1.0); sfx(T_SLAP + 0.02, "slap", 0.8, 1.3)
    sfx(T_GLARE0, "zap", 0.8, 1.0); sfx(T_GLARE0 + 0.05, "suspense", 0.45, 1.2)
    for k in range(5):
        sfx(T_TUG0 + k * 0.29, "strain", 0.5, 1.0 + 0.1 * (k % 2))
        sfx(T_TUG0 + 0.1 + k * 0.29, "squeak", 0.35, 0.9 + 0.2 * (k % 3))
    sfx(T_YANK, "whoosh", 0.9, 0.9); sfx(T_YANK + 0.02, "yelp", 0.7, 1.6)
    sfx(T_NLAND1, "splat", 0.8, 1.3); sfx(T_NLAND1 + 0.05, "squeak_slide", 0.8, 1.2)
    sfx(T_GIN - 0.1, "laugh", 0.5, 0.9)
    sfx(T_SLAM1, "door_slam", 1.1, 1.0); sfx(T_SLAM1 + 0.01, "bonk", 0.9, 1.3)
    sfx(T_PEEL, "slide_down", 0.6, 1.2); sfx(T_PEEL + 0.25, "thud", 0.5, 1.4); sfx(T_PEEL + 0.3, "tweet", 0.4, 1.4)
    sfx(T_IDEA, "ding", 0.8, 1.3)
    sfx(T_NHOP0, "hop", 0.6, 1.3); sfx(T_BELL2, "doorbell", 1.0, 1.0)
    sfx(T_UNDER0, "sneak", 0.6, 1.0); sfx(T_UNDER0 + 0.25, "rustle", 0.7, 1.0)
    sfx(5.95, "grumble", 0.5, 1.1)
    sfx(T_GOPEN0, "creak", 0.8, 1.1)
    sfx(T_LOOKL, "tiptoe", 0.5, 1.0); sfx(T_LOOKR, "tiptoe", 0.5, 1.1)
    sfx(T_STEP0, "suspense", 0.5, 1.0)
    sfx(T_STEP1, "squish", 0.6, 0.9)
    sfx(T_SPRING, "boing", 1.1, 0.9); sfx(T_SPRING + 0.02, "launch", 0.6, 1.2); sfx(T_SPRING + 0.05, "gasp", 0.6, 0.85)
    sfx(T_SPRING + 0.1, "whoosh", 0.6, 1.3)
    sfx(T_NLAND2, "hop", 0.5, 1.4)
    sfx(T_NCATCH, "plop", 0.8, 1.0); sfx(T_NCATCH + 0.05, "cheer", 0.4, 1.5)
    sfx(T_GLAND2, "thud", 1.0, 0.8); sfx(T_GLAND2 + 0.1, "tweet", 0.5, 1.2)
    for k in range(4):
        sfx(T_NRUN0 + k * 0.1, "tiptoe", 0.5, 1.3 + 0.1 * (k % 2))
    sfx(T_SLAM2, "door_slam", 1.1, 1.05); sfx(T_SLAM2 + 0.1, "laugh", 0.4, 1.6)
    sfx(T_GDOORC1, "lock_click", 0.5, 1.0)
    sfx(T_UPRIGHT0, "boing", 0.5, 1.4)
    sfx(T_UPRIGHT1, "grumble", 1.0, 1.0); sfx(T_UPRIGHT1 + 0.15, "steam", 0.9, 1.0)
    sfx(T_GLINT, "shine", 0.8, 1.2)
    for k in range(6):
        sfx(T_TIP0 + k * 0.09, "tiptoe", 0.55, 1.0 + 0.1 * (k % 2))
    sfx(T_REACH0, "sneak", 0.6, 1.0)
    sfx(T_REACH1, "click", 0.5, 1.2); sfx(T_REACH1 + 0.1, "clatter", 0.5, 1.2); sfx(T_REACH1 + 0.35, "rustle", 0.6, 1.0)
    sfx(T_PULL0, "strain", 0.9, 0.9); sfx(T_PULL0 + 0.05, "printer", 0.8, 1.0); sfx(T_PULL0 + 0.6, "printer", 0.7, 1.05)
    sfx(T_PULL0 + 0.4, "box_knock", 0.5, 1.2)
    sfx(T_FWIP, "paper_slide", 1.0, 1.0); sfx(T_FWIP + 0.02, "zip", 0.6, 1.2)
    sfx(T_FWIP + 0.15, "flutter", 0.6, 1.0)
    sfx(T_POP, "pop", 1.0, 0.7); sfx(T_POP + 0.01, "cork_pop", 0.6, 1.0)
    sfx(T_LAUGH0, "laugh", 1.0, 0.85)
    sfx(T_BURST, "door_slam", 1.0, 1.25); sfx(T_BURST + 0.02, "whoosh", 0.8, 1.2)
    sfx(T_BURST + 0.34, "door_slam", 0.5, 1.4)
    sfx(T_GRAB, "slap", 0.9, 1.1); sfx(T_GRAB + 0.05, "gasp", 0.5, 0.85)
    for k in range(6):
        sfx(T_FT0 + k * 0.2, "strain", 0.55 + 0.05 * k, 1.0 + 0.08 * k)
    sfx(T_FT0 + 0.2, "creak", 0.6, 1.0); sfx(T_FT0 + 0.7, "creak", 0.7, 1.2)
    sfx(T_RIP - 0.05, "rip", 1.0, 0.9); sfx(T_RIP, "poof", 1.0, 1.0); sfx(T_RIP + 0.02, "pop", 0.8, 0.6)
    sfx(T_RIP + 0.05, "peanuts", 1.0, 1.0); sfx(T_RIP + 0.6, "peanuts", 0.8, 1.1); sfx(T_RIP + 1.0, "peanuts", 0.5, 1.2)
    sfx(T_SPLAT, "splat", 0.9, 1.0); sfx(T_SPLAT + 0.02, "door_slam", 0.6, 1.3); sfx(T_SPLAT + 0.04, "splat", 0.8, 1.4)
    sfx(T_SPLAT + 0.4, "slide_down", 0.6, 1.1)
    sfx(T_SPLAT + 0.75, "tweet", 0.4, 1.3)
    sfx(T_FISH0, "boing", 0.8, 1.5); sfx(T_FISH0 + 0.05, "squeak", 0.5, 1.4)
    sfx(T_FISH1 - 0.05, "plop", 0.5, 1.4)
    sfx(T_LEAP0 - 0.1, "meow", 0.8, 1.0); sfx(T_LEAP0, "whoosh", 0.6, 1.5)
    sfx(T_LEAP1, "plop", 0.8, 1.1); sfx(T_LEAP1 + 0.05, "peanuts", 0.4, 1.3)
    sfx(T_CATUP, "pop", 0.4, 1.5)
    sfx(T_CATUP + 0.2, "purr", 0.9, 1.0); sfx(T_CATUP + 1.2, "purr", 0.9, 1.0); sfx(T_CATUP + 2.2, "purr", 0.7, 1.0)
    sfx(20.0, "deflate", 0.6, 1.0)
    sfx(T_WINK, "ding", 0.8, 1.4); sfx(T_WINK + 0.05, "meow", 0.6, 1.25)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
