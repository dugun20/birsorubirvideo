"""Grumpo & Nibbo — Episode 44: The Last Coffee Pod (kitchen, 7 AM, 60 fps).

Front view of a kitchen at sunrise: mint wall, window with the rising sun, a wall clock at 7:00, upper
cabinets, mugs on hooks. On the counter (left → right): a chrome toaster with bread, a red capsule coffee
machine (lid open, waiting), a tiny box with the LAST coffee pod, a sink with a pull-out sprayer.
Grumpo stands behind the counter on the left, Nibbo on the right — both half asleep (heavy lids, eye bags).
'1 thing, 2 people'. Structure E (one escalating chain: every move of the fight wakes them up a bit more,
so the fight gets faster) + counter AWAKE 5% → 25% → 60% → 100% → 300%. Ending: they share (then over-caffeinated).
  0. Zombie-slow, both hands land on the pod. Sleepy glare.               AWAKE 5%
  1. Slow-motion tug — both doze off mid-tug, snore bubbles grow,
     touch above the pod and POP. Both jolt.                              AWAKE 25%
  2. Grumpo yanks the pod and holds it high; Nibbo hops twice, misses;
     Nibbo grabs the sink sprayer and blasts Grumpo's face. Grumpo drops
     the pod (it lands in the toaster) and shakes like a wet dog.         AWAKE 60%
  3. Both slap the toaster lever together; tick-tick… POP! A toast slaps
     each face, the pod rockets up and drops straight into the coffee
     machine, the lid snaps shut. Toasts peeled off: eyes WIDE open.      AWAKE 100%
  4. Fully awake now, they stretch and laugh. The cup is ready: 'you
     first' — 'no, you'. Two straws, one cup, shared sip …               AWAKE 300%
     … both vibrate like phones, eyes huge, mugs rattling.
Hook: "7 AM, two zombies vs" / "LAST COFFEE POD"
"""
import math, sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit"))
from chars2 import *
from env2 import OL, DEFS2, shadow
from hook import overlay, hook_title, counter

W, H, FPS, DUR = 1080, 1920, 60, 17.4
GS = 0.92
GR = 130 * GS
NR = 112
INK = "#1a0a2e"
GFILL = "#9466e0"
GSHADE = "#6a41ba"
NB, NS = "#ffd23c", "#3d2a12"
ND = "#2a1a10"

COUNTER = 1420.0
GHOME = (430.0, 1302.0)
NHOME = (790.0, 1314.0)
TOAST = (330.0, 1420.0)          # toaster base centre
TSL = [(307.0, 1322.0), (353.0, 1322.0)]   # slot tops (left, right)
LEVER = (392.0, 1342.0)
MX = 610.0                        # coffee machine centre x
MSLOT = (610.0, 1178.0)           # pod slot (lid open)
SPOUT = (610.0, 1302.0)
CUP0 = (610.0, 1404.0)            # cup on the drip tray (bottom centre)
PODBOX = (470.0, 1420.0)
POD0 = (470.0, 1380.0)
SPRAY_HOME = (906.0, 1196.0)
FAUCET_TIP = (918.0, 1166.0)
CLOCK = (330.0, 1010.0)
PODUP = (556.0, 1268.0)          # where the tug lifts the pod

# ---------------------------------------------------------------- times
T_GRAB = 0.80
T_GLARE = 1.15
T_TUG0, T_TUG1 = 1.65, 2.55
T_DOZE = 2.60
T_SN1, T_SN2 = 2.85, 3.45
T_POP = 4.05
T_AW25 = 4.12
T_YANK = 4.45
HOPS = [(4.95, 5.35), (5.42, 5.82)]
T_IDEA = 5.98
T_GRABSP, T_AIM = 6.20, 6.42
T_SPRAY0, T_SPRAY1 = 6.52, 7.08
T_DROP, T_PODTOAST = 6.68, 7.06
T_SHAKE0, T_SHAKE1 = 7.16, 7.78
T_AW60 = 7.50
T_SEE = 7.98
T_LEVER = 8.42
T_POPT = 9.40
T_HITG, T_HITN = 9.58, 9.68
T_PEELG, T_PEELN = 10.12, 10.24
T_AW100 = 10.24
T_PODIN = 10.56
T_BREW0, T_BREW1 = 10.74, 12.24
T_LOOKEACH = 10.86
T_STR0, T_STR1 = 11.30, 11.95
T_DONE = 12.30
T_PUSHG0, T_PUSHG1 = 12.48, 12.78
T_PUSHN0, T_PUSHN1 = 12.94, 13.24
T_STRAW0, T_STRAW1 = 13.36, 13.62
T_SIP0, T_SIP1 = 13.74, 14.54
T_KICK = 14.64
T_MUG0, T_MUG1 = 16.05, 16.40

AWAKE = [(0.35, "5%"), (T_AW25, "25%"), (T_AW60, "60%"), (T_AW100, "100%"), (T_KICK, "300%")]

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


def squash(t, t0, d=0.3, a=0.22):
    k = t - t0
    if 0 <= k < d:
        s = math.sin(math.pi * k / d)
        return 1 + a * 0.6 * s, 1 - a * s
    return 1.0, 1.0


def arc(p, a, b, h):
    return lerp(a[0], b[0], p), lerp(a[1], b[1], p) - h * 4 * p * (1 - p)


def kf(t, keys, ease=eio):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            p = ease(seg(t, t0, t1))
            return tuple(lerp(x, y, p) for x, y in zip(a, b))
    return keys[-1][1]


def sway(t, amp, f=1.3, ph=0.0):
    return amp * math.sin(t * f * 2 * math.pi + ph)


def vib(t, k=1.0):
    return 7 * k * math.sin(t * 157), 5 * k * math.cos(t * 131)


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


EXTRA_DEFS = (
    '<radialGradient id="vig" cx="0.5" cy="0.55" r="0.8"><stop offset="0.62" stop-color="#140c22" stop-opacity="0"/><stop offset="1" stop-color="#140c22" stop-opacity="0.34"/></radialGradient>'
    '<linearGradient id="wallg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fd3bd"/><stop offset="1" stop-color="#b6e0cc"/></linearGradient>'
    '<pattern id="tiles" width="70" height="36" patternUnits="userSpaceOnUse"><rect width="70" height="36" fill="#f2f7f6"/>'
    '<rect x="1.5" y="1.5" width="67" height="15" rx="3" fill="#ffffff" stroke="#cfdedd" stroke-width="2"/>'
    '<rect x="-33.5" y="19.5" width="67" height="15" rx="3" fill="#ffffff" stroke="#cfdedd" stroke-width="2"/>'
    '<rect x="36.5" y="19.5" width="67" height="15" rx="3" fill="#ffffff" stroke="#cfdedd" stroke-width="2"/></pattern>'
    '<linearGradient id="sunrise" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fa8e8"/><stop offset="0.5" stop-color="#ffb38a"/><stop offset="1" stop-color="#ffdf8a"/></linearGradient>'
    '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d79a5e"/><stop offset="1" stop-color="#b9783e"/></linearGradient>'
    '<linearGradient id="cab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f8fae"/><stop offset="1" stop-color="#33789a"/></linearGradient>'
    '<linearGradient id="chrome" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9aa8b8"/><stop offset="0.35" stop-color="#eef3f8"/><stop offset="0.7" stop-color="#c3cfdb"/><stop offset="1" stop-color="#8f9cad"/></linearGradient>'
    '<linearGradient id="mred" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e8564a"/><stop offset="0.6" stop-color="#d23e33"/><stop offset="1" stop-color="#a92a22"/></linearGradient>'
    '<linearGradient id="coffee" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5226"/><stop offset="1" stop-color="#5a3014"/></linearGradient>'
    '<radialGradient id="sunglow3" cx="0.5" cy="0.5" r="0.5"><stop offset="0.25" stop-color="#fff6c8" stop-opacity="0.95"/><stop offset="1" stop-color="#ffd88a" stop-opacity="0"/></radialGradient>'
    '<radialGradient id="heatglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ff7a2a" stop-opacity="0.9"/><stop offset="1" stop-color="#ff7a2a" stop-opacity="0"/></radialGradient>'
)


# ---------------------------------------------------------------- faces
def g_face(ctx, x, y, s, rot, sx, sy, lid=0.0, look=(0, 0), brows="flat", mouth="frown", bags=0.0, eyes="open", t=0.0):
    ink = INK
    base = GFILL
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s*sx:.3f} {s*sy:.3f})">']
    o.append(f'<ellipse cx="-38" cy="16" rx="25" ry="27" fill="{base}"/><ellipse cx="38" cy="16" rx="25" ry="27" fill="{base}"/>')
    if bags > 0:
        o.append(f'<path d="M-58 44 q20 12 40 0 M18 44 q20 12 40 0" fill="none" stroke="#5b2fa6" stroke-width="6" stroke-linecap="round" opacity="{bags:.2f}"/>')
    if eyes in ("open", "huge"):
        rx, ry, pr = (18, 20, 10) if eyes == "open" else (26, 29, 5)
        for ex in (-38, 38):
            o.append(f'<ellipse cx="{ex}" cy="16" rx="{rx}" ry="{ry}" fill="#fff" stroke="#221c2e" stroke-width="3"/>')
            o.append(f'<circle cx="{ex + 4*math.copysign(1, ex) * (eyes == "open") + lx*8:.1f}" cy="{20 + ly*8 - 4*(eyes == "huge"):.1f}" r="{pr}" fill="{ink}"/>')
            if eyes == "huge":
                o.append(f'<circle cx="{ex + 3 + lx*8:.1f}" cy="{12 + ly*8:.1f}" r="2.5" fill="#fff"/>')
            if lid > 0.01:
                cid = ctx.uid("lc")
                ctx.defs.append(f'<clipPath id="{cid}"><ellipse cx="{ex}" cy="16" rx="{rx+2}" ry="{ry+2}"/></clipPath>')
                yl = 16 - ry - 2 + (2 * ry + 4) * lid
                o.append(f'<g clip-path="url(#{cid})"><rect x="{ex-rx-4}" y="{16-ry-6}" width="{2*rx+8}" height="{yl-(16-ry-6):.1f}" fill="{GSHADE}"/></g>')
                hw = rx * math.sqrt(max(0.0, 1 - ((yl - 16) / (ry + 2)) ** 2)) if abs(yl - 16) < ry + 2 else 0
                if hw > 1:
                    o.append(f'<path d="M{ex-hw:.1f} {yl:.1f} H{ex+hw:.1f}" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>')
    elif eyes == "closed":       # sleeping (U)
        o.append(f'<path d="M-56 18 q18 12 36 0 M20 18 q18 12 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif eyes == "happy":        # ^ ^
        o.append(f'<path d="M-56 22 q18 -18 36 0 M20 22 q18 -18 36 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif eyes == "squeeze":
        o.append(f'<path d="M-58 4 l26 12 l-26 12 M58 4 l-26 12 l26 12" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    # brows (always two separate strokes)
    B = {"flat": "M-72 -30 Q -44 -22 -16 -12 M72 -30 Q 44 -22 16 -12",
         "angry": "M-76 -36 L -20 -6 M76 -36 L 20 -6",
         "up": "M-72 -42 Q -44 -58 -16 -44 M72 -42 Q 44 -58 16 -44",
         "droopy": "M-70 -12 Q -46 -26 -18 -22 M70 -12 Q 46 -26 18 -22",
         "high": "M-74 -52 Q -42 -74 -10 -54 M10 -54 Q 42 -74 74 -52"}
    if brows in B:
        o.append(f'<path d="{B[brows]}" fill="none" stroke="{ink}" stroke-width="{18 if brows == "angry" else 15}" stroke-linecap="round"/>')
    # mouths
    if mouth == "frown":
        o.append(f'<path d="M-34 76 q34 -26 68 0" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif mouth == "flat":
        o.append(f'<path d="M-24 72 h48" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif mouth == "o":
        o.append(f'<ellipse cx="0" cy="78" rx="16" ry="18" fill="#4a0a14" stroke="{ink}" stroke-width="7"/>')
    elif mouth == "snore":
        k = 0.7 + 0.3 * math.sin(t * 5)
        o.append(f'<ellipse cx="6" cy="76" rx="{10*k:.1f}" ry="{12*k:.1f}" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>')
    elif mouth == "smile":
        o.append(f'<path d="M-32 64 q34 26 66 -6" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif mouth == "smug":
        o.append(f'<path d="M-30 66 q34 22 64 -10" fill="none" stroke="{ink}" stroke-width="10" stroke-linecap="round"/>')
    elif mouth == "laugh":
        o.append(f'<path d="M-44 56 Q 0 64 44 56 Q 40 106 0 106 Q -40 106 -44 56Z" fill="#4a0a14" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
                 f'<path d="M-26 94 q26 -14 52 0 q-8 10 -26 10 q-18 0 -26 -10z" fill="#ff7a8a"/>')
    elif mouth == "teeth":
        o.append(f'<rect x="-40" y="56" width="80" height="34" rx="12" fill="#fff" stroke="{ink}" stroke-width="7"/>'
                 f'<path d="M-36 73 h72 M-12 58 v30 M12 58 v30" stroke="{ink}" stroke-width="4"/>')
    elif mouth == "grin":       # huge hyper grin
        o.append(f'<path d="M-58 52 Q 0 64 58 52 Q 52 116 0 116 Q -52 116 -58 52Z" fill="#fff" stroke="{ink}" stroke-width="8" stroke-linejoin="round"/>'
                 f'<path d="M-54 82 Q 0 92 54 82 M-28 56 v56 M0 60 v56 M28 56 v56" stroke="{ink}" stroke-width="4" fill="none"/>')
    elif mouth == "sip":
        o.append(f'<circle cx="0" cy="74" r="10" fill="#4a0a14" stroke="{ink}" stroke-width="6"/>'
                 f'<ellipse cx="-58" cy="62" rx="20" ry="16" fill="{GSHADE}" opacity="0.6"/><ellipse cx="58" cy="62" rx="20" ry="16" fill="{GSHADE}" opacity="0.6"/>')
    elif mouth == "wavy":
        o.append(f'<path d="M-36 76 q9 -9 18 0 t18 0 t18 0 t18 0" fill="none" stroke="{ink}" stroke-width="8" stroke-linecap="round"/>')
    elif mouth == "yawn":
        o.append(f'<ellipse cx="0" cy="80" rx="26" ry="32" fill="#4a0a14" stroke="{ink}" stroke-width="7"/><ellipse cx="0" cy="96" rx="14" ry="9" fill="#ff7a8a"/>')
    o.append('</g>')
    return "".join(o)


def n_face(ctx, x, y, r, rot, sx, sy, lid=0.0, look=(0, 0), brows="none", mouth="smile", bags=0.0, eyes="open", t=0.0):
    f = r / 48 * 1.05
    d = ND
    lx, ly = look
    o = [f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({sx*f:.3f} {sy*f:.3f})">']
    if bags > 0:
        o.append(f'<path d="M-22 9 q8 5 16 0 M6 9 q8 5 16 0" fill="none" stroke="#c08a2a" stroke-width="3" stroke-linecap="round" opacity="{bags:.2f}"/>')
    if eyes == "open":
        for ex in (-14, 14):
            cx, cy = ex + lx * 4, -4 + ly * 3
            o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="6" ry="8" fill="{d}"/><circle cx="{cx+2:.1f}" cy="{cy-3:.1f}" r="2.2" fill="#fff"/>')
            if lid > 0.01:
                cid = ctx.uid("nl")
                ctx.defs.append(f'<clipPath id="{cid}"><ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="7.5" ry="9.5"/></clipPath>')
                yl = cy - 9.5 + 19 * lid
                o.append(f'<g clip-path="url(#{cid})"><rect x="{cx-9:.1f}" y="{cy-11:.1f}" width="18" height="{yl-(cy-11):.1f}" fill="#f2b62a"/></g>')
                hw = 7.5 * math.sqrt(max(0.0, 1 - ((yl - cy) / 9.5) ** 2))
                if hw > 0.5:
                    o.append(f'<path d="M{cx-hw-1:.1f} {yl:.1f} H{cx+hw+1:.1f}" stroke="{d}" stroke-width="3" stroke-linecap="round"/>')
    elif eyes == "huge":
        for ex in (-15, 15):
            o.append(f'<circle cx="{ex}" cy="-5" r="12" fill="#fff" stroke="{d}" stroke-width="3"/><circle cx="{ex + lx*3:.1f}" cy="{-5 + ly*3:.1f}" r="4" fill="{d}"/>')
    elif eyes == "closed":
        o.append(f'<path d="M-21 -6 q7 7 14 0 M7 -6 q7 7 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif eyes == "happy":
        o.append(f'<path d="M-21 -2 q7 -9 14 0 M7 -2 q7 -9 14 0" fill="none" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    elif eyes == "squeeze":
        o.append(f'<path d="M-22 -10 l10 6 l-10 6 M22 -10 l-10 6 l10 6" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    B = {"angry": "M-24 -20 l14 6 M24 -20 l-14 6", "worried": "M-24 -16 l12 -5 M24 -16 l-12 -5",
         "up": "M-23 -22 q8 -6 14 -2 M23 -22 q-8 -6 -14 -2", "droopy": "M-24 -14 q8 -5 14 -4 M24 -14 q-8 -5 -14 -4"}
    if brows in B:
        o.append(f'<path d="{B[brows]}" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    if mouth == "smile":
        o.append(f'<path d="M-9 12 q9 9 18 0" fill="none" stroke="{d}" stroke-width="5" stroke-linecap="round"/>')
    elif mouth == "frown":
        o.append(f'<path d="M-8 16 q8 -5 16 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif mouth == "flat":
        o.append(f'<path d="M-7 14 h14" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif mouth == "o":
        o.append(f'<ellipse cx="0" cy="16" rx="6" ry="8" fill="#7a2a1a" stroke="{d}" stroke-width="3"/>')
    elif mouth == "snore":
        k = 0.7 + 0.3 * math.sin(t * 5 + 1)
        o.append(f'<ellipse cx="-2" cy="15" rx="{4.5*k:.1f}" ry="{5.5*k:.1f}" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>')
    elif mouth == "joy":
        o.append(f'<path d="M-12 8 q12 18 24 0z" fill="#7a2a1a" stroke="{d}" stroke-width="4" stroke-linejoin="round"/>')
    elif mouth == "strain":
        o.append(f'<rect x="-11" y="10" width="22" height="11" rx="4" fill="#fff" stroke="{d}" stroke-width="3"/>')
    elif mouth == "sly":
        o.append(f'<path d="M-14 12 q10 9 22 -4" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif mouth == "wavy":
        o.append(f'<path d="M-12 14 q4 -5 8 0 t8 0 t8 0" fill="none" stroke="{d}" stroke-width="4" stroke-linecap="round"/>')
    elif mouth == "grin":
        o.append(f'<path d="M-20 6 Q 0 10 20 6 Q 18 28 0 28 Q -18 28 -20 6Z" fill="#fff" stroke="{d}" stroke-width="3.5" stroke-linejoin="round"/>'
                 f'<path d="M-19 16 Q 0 19 19 16 M-8 7 v20 M8 7 v20" stroke="{d}" stroke-width="2" fill="none"/>')
    elif mouth == "sip":
        o.append(f'<circle cx="0" cy="14" r="4" fill="#7a2a1a" stroke="{d}" stroke-width="2.5"/>'
                 '<ellipse cx="-22" cy="10" rx="8" ry="6" fill="#ffb02a" opacity="0.7"/><ellipse cx="22" cy="10" rx="8" ry="6" fill="#ffb02a" opacity="0.7"/>')
    elif mouth == "yawn":
        o.append(f'<ellipse cx="0" cy="17" rx="9" ry="12" fill="#7a2a1a" stroke="{d}" stroke-width="3"/><ellipse cx="0" cy="23" rx="5" ry="3.5" fill="#ff8a9a"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- FX
def dust(x, y, p, s=1.0, col="#efe6da", st="#b8a894"):
    if p <= 0 or p >= 1:
        return ""
    o = []
    for k in range(6):
        a = math.radians(150 + k * 48)
        d = 40 + 140 * p
        o.append(f'<circle cx="{x + d*math.cos(a)*s:.1f}" cy="{y + d*math.sin(a)*0.3 - 24*p:.1f}" r="{(20 + 24*p)*s:.1f}" fill="{col}" stroke="{st}" stroke-width="4" opacity="{1-p:.2f}"/>')
    return "".join(o)


def glint(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    sc = math.sin(p * math.pi) * s
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({p*90:.0f}) scale({sc:.2f})">'
            '<path d="M0 -46 L9 -9 L46 0 L9 9 L0 46 L-9 9 L-46 0 L-9 -9Z" fill="#ffffff" stroke="#ffcf5a" stroke-width="4" stroke-linejoin="round"/></g>')


def bubble(x, y, r, op=1.0):
    if r <= 1:
        return ""
    return (f'<g opacity="{op:.2f}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#bfe9ff" fill-opacity="0.45" stroke="#ffffff" stroke-width="{max(2, r*0.08):.1f}"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="#6ab8e0" stroke-width="2" opacity="0.6"/>'
            f'<ellipse cx="{x - r*0.38:.1f}" cy="{y - r*0.42:.1f}" rx="{r*0.22:.1f}" ry="{r*0.12:.1f}" fill="#fff" opacity="0.9" transform="rotate(-35 {x - r*0.38:.1f} {y - r*0.42:.1f})"/></g>')


def pop_burst(x, y, p, s=1.0):
    if p <= 0 or p >= 1:
        return ""
    o = [f'<g opacity="{1-p:.2f}">']
    for k in range(10):
        a = math.radians(k * 36 + 10)
        r0, r1 = (30 + 90 * p) * s, (50 + 120 * p) * s
        o.append(f'<line x1="{x + r0*math.cos(a):.1f}" y1="{y + r0*math.sin(a):.1f}" x2="{x + r1*math.cos(a):.1f}" y2="{y + r1*math.sin(a):.1f}" stroke="#bfe9ff" stroke-width="8" stroke-linecap="round"/>')
        o.append(f'<circle cx="{x + (r1+14)*math.cos(a+0.2):.1f}" cy="{y + (r1+14)*math.sin(a+0.2):.1f}" r="{6*(1-p)+2:.1f}" fill="#ffffff" stroke="#6ab8e0" stroke-width="2"/>')
    o.append('</g>')
    return "".join(o)


def zap(x0, y0, x1, y1, t, op=1.0):
    pts = []
    n = 7
    rnd = random.Random(int(t * 20))
    for k in range(n + 1):
        q = k / n
        px, py = lerp(x0, x1, q), lerp(y0, y1, q)
        if 0 < k < n:
            py += rnd.uniform(-16, 16)
        pts.append(f"{px:.1f},{py:.1f}")
    return (f'<polyline points="{" ".join(pts)}" fill="none" stroke="#fff36a" stroke-width="10" stroke-linejoin="round" opacity="{op:.2f}"/>'
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" opacity="{op:.2f}"/>')


def drop(x, y, s=1.0, op=1.0):
    return (f'<path transform="translate({x:.1f} {y:.1f}) scale({s:.2f})" d="M0 -14 Q 10 0 0 8 Q -10 0 0 -14Z" fill="#8fd8ff" stroke="#2a7ab0" stroke-width="2.5" opacity="{op:.2f}"/>')


def steam_puffs(x, y, t, a=1.0, w=30, n=3):
    if a <= 0:
        return ""
    o = []
    for k in range(n):
        q = (t * 0.9 + k / n) % 1
        o.append(f'<path d="M{x + (k-1)*w*0.6 + 10*math.sin(q*7+k):.1f} {y - q*110:.1f} q -12 -16 0 -32 q 12 -16 0 -32" fill="none" stroke="#ffffff" stroke-width="{8*(1-q)+2:.1f}" stroke-linecap="round" opacity="{a*0.8*(1-q):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- props
def pod_svg(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M-24 -10 L24 -10 L16 20 Q 0 28 -16 20Z" fill="#c43a2c" stroke="{OL}" stroke-width="4.5" stroke-linejoin="round"/>'
            '<path d="M-14 -6 L-10 16" stroke="#ff8a6a" stroke-width="5" stroke-linecap="round" opacity="0.8"/>'
            f'<ellipse cx="0" cy="-12" rx="28" ry="8" fill="#ffd23a" stroke="{OL}" stroke-width="4.5"/>'
            '<ellipse cx="-6" cy="-14" rx="12" ry="3" fill="#fff6c8"/></g>')


def toast_svg(x, y, rot=0.0, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale({s:.3f})">'
            f'<path d="M-50 54 L-50 -14 Q -72 -24 -62 -44 Q -50 -66 0 -64 Q 50 -66 62 -44 Q 72 -24 50 -14 L50 54Z" fill="#b8742e" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            '<path d="M-40 46 L-40 -18 Q -58 -26 -50 -40 Q -40 -54 0 -54 Q 40 -54 50 -40 Q 58 -26 40 -18 L40 46Z" fill="#e8b46a"/>'
            '<path d="M-28 34 L-28 -14 Q -40 -22 -34 -32 Q -26 -42 0 -42 Q 26 -42 34 -32 Q 40 -22 28 -14 L28 34Z" fill="#d48f45" opacity="0.7"/>'
            '<path d="M-20 -24 l8 4 M10 0 l6 -6 M-8 18 l8 2" stroke="#a86a2a" stroke-width="4" stroke-linecap="round"/></g>')


def toaster_svg(t, lever_down, heat, toasts_in, pod_in):
    x, yb = TOAST
    o = []
    # bread tops in the slots (behind the body)
    if toasts_in:
        sink = 26 * lever_down
        for sx, sy in TSL:
            o.append(f'<path d="M{sx-18} {sy+30} V{sy-14+sink:.1f} Q {sx-18} {sy-26+sink:.1f} {sx} {sy-26+sink:.1f} Q {sx+18} {sy-26+sink:.1f} {sx+18} {sy-14+sink:.1f} V{sy+30}Z" '
                     f'fill="#e8b46a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    if pod_in:
        sx, sy = TSL[1]
        o.append(pod_svg(sx + 6, sy - 8 + 26 * lever_down, 12, 0.8))
    o.append(shadow(x, yb + 2, 80, 0.8))
    o.append(f'<rect x="{x-58}" y="{yb-100}" width="116" height="100" rx="26" fill="url(#chrome)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{x-48}" y="{yb-26}" width="96" height="14" rx="6" fill="#7a8696" opacity="0.6"/>')
    for sx, sy in TSL:
        o.append(f'<rect x="{sx-20}" y="{sy-4}" width="40" height="12" rx="6" fill="#2a2a33" stroke="{OL}" stroke-width="3"/>')
        if heat > 0:
            o.append(f'<ellipse cx="{sx}" cy="{sy+2}" rx="26" ry="14" fill="url(#heatglow)" opacity="{heat:.2f}"/>')
    o.append(f'<path d="M{x-40} {yb-86} q10 -6 22 0" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="0.8"/>')
    # dial + lever
    o.append(f'<circle cx="{x-26}" cy="{yb-50}" r="11" fill="#2c2f3d" stroke="{OL}" stroke-width="3"/><path d="M{x-26} {yb-50} l0 -9" stroke="#ffd23a" stroke-width="4" stroke-linecap="round"/>')
    if heat > 0:
        o.append(f'<circle cx="{x+20}" cy="{yb-50}" r="7" fill="#ff5a2a" opacity="{0.5 + 0.5*heat*(0.6 + 0.4*math.sin(t*20)):.2f}"/>')
    else:
        o.append(f'<circle cx="{x+20}" cy="{yb-50}" r="7" fill="#6a2a22"/>')
    ly = lerp(LEVER[1], LEVER[1] + 46, lever_down)
    o.append(f'<rect x="{x+56}" y="{yb-88}" width="10" height="70" rx="4" fill="#2a2a33"/>'
             f'<rect x="{x+54}" y="{ly-10:.1f}" width="26" height="20" rx="6" fill="#2c2f3d" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<path d="M{x-58} {yb-4} h116" stroke="{OL}" stroke-width="5"/>')
    for k in (-40, 40):
        o.append(f'<rect x="{x+k-10}" y="{yb-6}" width="20" height="8" rx="3" fill="#2c2f3d"/>')
    return "".join(o)


def cup_svg(x, yb, fill=0.0, steam=0.0, t=0.0, rot=0.0):
    """mug standing on yb (bottom)."""
    o = [f'<g transform="translate({x:.1f} {yb:.1f}) rotate({rot:.1f})">']
    o.append(f'<path d="M30 -46 q26 0 26 20 q0 20 -26 20" fill="none" stroke="{OL}" stroke-width="16"/><path d="M30 -46 q26 0 26 20 q0 20 -26 20" fill="none" stroke="#fff6ea" stroke-width="8"/>')
    o.append(f'<path d="M-34 -60 L34 -60 L30 -4 Q 30 0 26 0 L-26 0 Q -30 0 -30 -4Z" fill="#fff6ea" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append('<path d="M-22 -50 v36" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>')
    o.append('<path d="M-30 -30 h60" stroke="#ff7a5a" stroke-width="7"/>')
    if fill > 0:
        o.append(f'<ellipse cx="0" cy="{-60 + 6:.1f}" rx="30" ry="7" fill="url(#coffee)" stroke="{OL}" stroke-width="3" opacity="{min(1, fill*3):.2f}"/>')
        o.append(f'<ellipse cx="-8" cy="-55" rx="10" ry="2.5" fill="#c8915a" opacity="{min(1, fill*3)*0.7:.2f}"/>')
    else:
        o.append(f'<ellipse cx="0" cy="-58" rx="31" ry="7" fill="#d8cfc4" stroke="{OL}" stroke-width="3"/>')
    o.append('</g>')
    if steam > 0:
        o.append(steam_puffs(x, yb - 76, t, steam, 30))
    return "".join(o)


def machine_svg(t, lid, light, brew, cupx, cupfill, cup_steam, vibk=0.0):
    x = MX
    o = []
    o.append(shadow(x, COUNTER + 2, 90, 0.9))
    # water tank (back)
    o.append(f'<rect x="{x+44}" y="1198" width="30" height="200" rx="10" fill="#9fdcff" fill-opacity="0.6" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{x+48}" y="1270" width="22" height="124" rx="7" fill="#5ab8f0" opacity="0.7"/>')
    # column + base
    o.append(f'<rect x="{x+6}" y="1196" width="52" height="210" rx="14" fill="url(#mred)" stroke="{OL}" stroke-width="6"/>')
    o.append(f'<rect x="{x-66}" y="{COUNTER-22}" width="134" height="22" rx="8" fill="#3a3d4a" stroke="{OL}" stroke-width="5"/>'
             f'<path d="M{x-56} {COUNTER-14} h110" stroke="#6a6e80" stroke-width="3" stroke-dasharray="8 6"/>')
    # head
    o.append(f'<path d="M{x-66} 1300 L{x-66} 1214 Q {x-66} 1190 {x-40} 1190 L{x+50} 1190 Q {x+64} 1190 {x+64} 1214 L{x+64} 1300 Q {x+64} 1310 {x+52} 1310 L{x-54} 1310 Q {x-66} 1310 {x-66} 1300Z" fill="url(#mred)" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M{x-52} 1206 q10 -6 30 -6" stroke="#ff9a8a" stroke-width="7" stroke-linecap="round" opacity="0.9"/>')
    # spout
    o.append(f'<rect x="{x-12}" y="1306" width="24" height="16" rx="5" fill="#3a3d4a" stroke="{OL}" stroke-width="4"/>')
    # button + light
    lc = "#5fd36a" if light >= 1 else ("#ff5a3a" if light > 0 else "#8a3a32")
    o.append(f'<circle cx="{x-34}" cy="1262" r="16" fill="#3a3d4a" stroke="{OL}" stroke-width="4"/><circle cx="{x-34}" cy="1262" r="9" fill="{lc}"/>')
    if light > 0:
        o.append(f'<circle cx="{x-34}" cy="1262" r="22" fill="{lc}" opacity="{0.25 + 0.15*math.sin(t*12):.2f}"/>')
    # brew stream
    if brew > 0:
        wob = 2 * math.sin(t * 40)
        top = SPOUT[1] + 18
        bot = CUP0[1] - 56
        o.append(f'<path d="M{x-4+wob:.1f} {top} L{x+4+wob:.1f} {top} L{x+3:.1f} {bot} L{x-3:.1f} {bot}Z" fill="#6a3a18" opacity="{brew:.2f}"/>')
    # lid (hinge at back right on top)
    hx, hy = x + 50, 1190
    ang = -lerp(0, 78, lid)
    if lid > 0.05:
        o.append(f'<ellipse cx="{MSLOT[0]}" cy="{MSLOT[1]+12}" rx="34" ry="9" fill="#1b1d26" stroke="{OL}" stroke-width="4"/>')
    o.append(f'<g transform="rotate({ang:.1f} {hx} {hy})"><path d="M{x-58} {hy} Q {x-58} {hy-26} {x-30} {hy-26} L{x+40} {hy-26} Q {hx+6} {hy-26} {hx+6} {hy}Z" fill="#b93228" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M{x-40} {hy-16} h50" stroke="#ff8a7a" stroke-width="5" stroke-linecap="round"/></g>')
    o.append(cup_svg(cupx, CUP0[1], cupfill, cup_steam, t))
    return "".join(o)


def podbox_svg(x, yb, has_pod, glow):
    o = [f'<g transform="translate({x:.1f} {yb:.1f})">']
    o.append(f'<path d="M-46 0 L-46 -34 L46 -34 L46 0Z" fill="#c99a5b" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M-46 -34 L-58 -54 L34 -54 L46 -34" fill="#e6bd84" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>')
    for k in range(3):
        o.append(f'<ellipse cx="{-34 + k*26}" cy="-42" rx="9" ry="4" fill="#7a5530"/>')
    # pod icon on the box
    o.append(f'<g transform="translate(0 -16) scale(0.5)"><path d="M-24 -10 L24 -10 L16 20 Q 0 28 -16 20Z" fill="#c43a2c"/><ellipse cx="0" cy="-12" rx="28" ry="8" fill="#ffd23a"/></g>')
    o.append('</g>')
    return "".join(o)


def faucet_svg(t, spray_held):
    x = 950.0
    o = []
    # sink basin rim (cut into the counter)
    o.append(f'<path d="M{x-90} {COUNTER-2} h150" stroke="#b9c4cf" stroke-width="10" stroke-linecap="round"/>')
    o.append(f'<path d="M{x} {COUNTER} V1188 Q {x} 1150 {x-30} 1150 Q {x-46} 1150 {x-46} 1168" fill="none" stroke="{OL}" stroke-width="26" stroke-linecap="round"/>'
             f'<path d="M{x} {COUNTER} V1188 Q {x} 1150 {x-30} 1150 Q {x-46} 1150 {x-46} 1168" fill="none" stroke="#dfe6ee" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M{x-5} {COUNTER-6} V1192" stroke="#ffffff" stroke-width="5" opacity="0.8"/>')
    o.append(f'<rect x="{x+10}" y="1340" width="34" height="14" rx="6" fill="#dfe6ee" stroke="{OL}" stroke-width="4"/>')
    if not spray_held:
        o.append(sprayer(SPRAY_HOME[0], SPRAY_HOME[1], 90))
    return "".join(o)


def sprayer(x, y, rot):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<rect x="-14" y="-12" width="44" height="24" rx="10" fill="#dfe6ee" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-24" y="-15" width="14" height="30" rx="5" fill="#b9c4cf" stroke="{OL}" stroke-width="5"/></g>')


def hose(x1, y1):
    x0, y0 = FAUCET_TIP
    mx, my = (x0 + x1) / 2, max(y0, y1) + 50
    return (f'<path d="M{x0} {y0} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M{x0} {y0} Q {mx:.1f} {my:.1f} {x1:.1f} {y1:.1f}" fill="none" stroke="#9aa6b4" stroke-width="6" stroke-linecap="round"/>')


# ---------------------------------------------------------------- room
def kitchen(t, vibk):
    o = []
    o.append('<rect x="-900" y="-600" width="2900" height="2100" fill="url(#wallg)"/>')
    # window with sunrise (behind the machine)
    wx0, wy0, wx1, wy1 = 480, 860, 740, 1150
    o.append(f'<rect x="{wx0-16}" y="{wy0-16}" width="{wx1-wx0+32}" height="{wy1-wy0+32}" rx="10" fill="#fff3dc" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{wx0}" y="{wy0}" width="{wx1-wx0}" height="{wy1-wy0}" fill="url(#sunrise)" stroke="{OL}" stroke-width="5"/>')
    sy = 1090 - 30 * seg(t, 0, DUR)
    o.append(f'<circle cx="{wx0+150}" cy="{sy:.1f}" r="120" fill="url(#sunglow3)"/><circle cx="{wx0+150}" cy="{sy:.1f}" r="46" fill="#fff1a8"/>')
    o.append(f'<path d="M{wx0} {wy1-36} Q {wx0+60} {wy1-70} {wx0+120} {wy1-40} Q {wx0+190} {wy1-80} {wx1} {wy1-44} V{wy1} H{wx0}Z" fill="#6e7fb8"/>')
    o.append(f'<path d="M{(wx0+wx1)/2} {wy0} V{wy1} M{wx0} {(wy0+wy1)/2} H{wx1}" stroke="#fff3dc" stroke-width="12"/>')
    # curtain swag
    o.append(f'<path d="M{wx0-30} {wy0-24} H{wx1+30} V{wy0+20} Q {(wx0+wx1)/2} {wy0+70} {wx0-30} {wy0+20}Z" fill="#ff8a7a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{wx0-10} {wy0+8} Q {(wx0+wx1)/2} {wy0+52} {wx1+10} {wy0+8}" fill="none" stroke="#ffffff" stroke-width="5" stroke-dasharray="14 10"/>')
    # upper cabinets
    for (a, b) in ((-400, 400), (820, 1500)):
        o.append(f'<rect x="{a}" y="560" width="{b-a}" height="300" rx="8" fill="url(#cab)" stroke="{OL}" stroke-width="6"/>')
        for k in range(int((b - a) / 190)):
            dx = a + 14 + k * 190
            o.append(f'<rect x="{dx}" y="576" width="172" height="268" rx="8" fill="#4a9cbc" stroke="{OL}" stroke-width="4"/>'
                     f'<circle cx="{dx+152 if k % 2 == 0 else dx+20}" cy="820" r="8" fill="#ffd23a" stroke="{OL}" stroke-width="3"/>')
    # backsplash tiles
    o.append(f'<rect x="-900" y="1150" width="2900" height="{COUNTER-1150}" fill="url(#tiles)"/>'
             f'<path d="M-900 1150 H2000" stroke="#7fbfa6" stroke-width="6"/>')
    # wall clock 7:00 (hands spin when they vibrate)
    cx, cy = CLOCK
    jx, jy = vib(t, vibk * 0.6)
    cx, cy = cx + jx * 0.5, cy + jy * 0.5
    o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="64" fill="#ffffff" stroke="{OL}" stroke-width="8"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="64" fill="none" stroke="#ff7a5a" stroke-width="5" opacity="0.9" transform="scale(1)"/>')
    for k in range(12):
        a = math.radians(k * 30)
        o.append(f'<line x1="{cx + 50*math.sin(a):.1f}" y1="{cy - 50*math.cos(a):.1f}" x2="{cx + 42*math.sin(a):.1f}" y2="{cy - 42*math.cos(a):.1f}" stroke="{OL}" stroke-width="{5 if k % 3 == 0 else 3}"/>')
    spin = 0.0
    if t > T_KICK:
        spin = (t - T_KICK) * 900
    ah = math.radians(210 + spin / 12)   # 7 o'clock
    am = math.radians(0 + spin)
    o.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx + 26*math.sin(ah):.1f}" y2="{cy - 26*math.cos(ah):.1f}" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
             f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx + 42*math.sin(am):.1f}" y2="{cy - 42*math.cos(am):.1f}" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
             f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="7" fill="#ff7a5a" stroke="{OL}" stroke-width="3"/>')
    # mug hooks + mugs (rattle at the end)
    o.append(f'<path d="M800 920 H990" stroke="#8a5a3a" stroke-width="10" stroke-linecap="round"/>')
    for k, (mx, col) in enumerate([(830, "#ffd23a"), (890, "#ff7ac0"), (950, "#5fd3c0")]):
        if k == 1 and t >= T_MUG0:
            continue
        sw = 0.0
        if t > T_KICK:
            sw = 18 * math.sin(t * 40 + k * 1.7)
        o.append(f'<g transform="rotate({sw:.1f} {mx} 920)"><path d="M{mx} 920 v14" stroke="{OL}" stroke-width="5"/>'
                 f'<path d="M{mx-22} 934 h44 l-4 46 q0 6 -6 6 h-24 q-6 0 -6 -6z" fill="{col}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                 f'<path d="M{mx+20} 944 q16 0 16 12 q0 12 -18 12" fill="none" stroke="{OL}" stroke-width="5"/></g>')
    return "".join(o)


def counter_front():
    o = []
    o.append(f'<rect x="-900" y="{COUNTER-2}" width="2900" height="34" rx="6" fill="url(#wood)" stroke="{OL}" stroke-width="6"/>'
             f'<path d="M-900 {COUNTER+8} H2000" stroke="#f0c08a" stroke-width="5"/>')
    o.append(f'<rect x="-900" y="{COUNTER+32}" width="2900" height="420" fill="url(#cab)" stroke="{OL}" stroke-width="6"/>')
    top = COUNTER + 46
    # drawers row + doors, oven in the middle
    for (a, b) in ((-300, 500), (720, 1400)):
        k = 0
        x = a
        while x < b:
            w = 190
            o.append(f'<rect x="{x}" y="{top}" width="{w-14}" height="70" rx="8" fill="#4a9cbc" stroke="{OL}" stroke-width="5"/>'
                     f'<rect x="{x + w/2 - 34:.0f}" y="{top+28}" width="54" height="12" rx="6" fill="#ffd23a" stroke="{OL}" stroke-width="3"/>'
                     f'<rect x="{x}" y="{top+84}" width="{w-14}" height="250" rx="10" fill="#4a9cbc" stroke="{OL}" stroke-width="5"/>'
                     f'<rect x="{x+18}" y="{top+102}" width="{w-50}" height="214" rx="8" fill="none" stroke="#2f7090" stroke-width="4"/>'
                     f'<circle cx="{x + (w-30 if k % 2 == 0 else 16)}" cy="{top+140}" r="8" fill="#ffd23a" stroke="{OL}" stroke-width="3"/>')
            x += w
            k += 1
    # oven
    ox0, ox1 = 512, 708
    o.append(f'<rect x="{ox0}" y="{top}" width="{ox1-ox0}" height="334" rx="10" fill="#e9eef3" stroke="{OL}" stroke-width="6"/>'
             f'<rect x="{ox0+12}" y="{top+10}" width="{ox1-ox0-24}" height="44" rx="8" fill="#2c2f3d" stroke="{OL}" stroke-width="4"/>')
    for k in range(4):
        o.append(f'<circle cx="{ox0+40+k*40}" cy="{top+32}" r="11" fill="#cfd6de" stroke="{OL}" stroke-width="3"/>')
    o.append(f'<rect x="{ox0+20}" y="{top+70}" width="{ox1-ox0-40}" height="16" rx="8" fill="#b9c4cf" stroke="{OL}" stroke-width="4"/>'
             f'<rect x="{ox0+26}" y="{top+104}" width="{ox1-ox0-52}" height="190" rx="14" fill="#3a3040" stroke="{OL}" stroke-width="5"/>'
             f'<rect x="{ox0+40}" y="{top+118}" width="{ox1-ox0-80}" height="162" rx="10" fill="#ff9a4a" opacity="0.18"/>'
             f'<path d="M{ox0+48} {top+124} l40 0 l-30 60 l-30 0z" fill="#ffffff" opacity="0.12"/>')
    # striped dish towel on the oven handle
    o.append(f'<path d="M{ox0+120} {top+72} h54 l6 120 q-33 10 -66 0z" fill="#ffffff" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
             f'<path d="M{ox0+118} {top+110} h60 M{ox0+117} {top+150} h62" stroke="#ff5a5a" stroke-width="9"/>')
    # floor
    fy = COUNTER + 452
    o.append(f'<rect x="-900" y="{fy}" width="2900" height="500" fill="#f2e2c4"/>')
    for k in range(-10, 30):
        for r in range(4):
            if (k + r) % 2 == 0:
                o.append(f'<rect x="{k*80}" y="{fy + r*60}" width="80" height="60" fill="#d9c49e"/>')
    o.append(f'<path d="M-900 {fy} H2000" stroke="{OL}" stroke-width="6"/>')
    return "".join(o)


# ---------------------------------------------------------------- states
def g_state(t):
    x0, y0 = GHOME
    g = dict(x=x0, y=y0, rot=0.0, sx=1.0, sy=1.0, lid=0.62, look=(0.6, 0.6), brows="droopy", mouth="flat", bags=1.0,
             eyes="open", hands=[None, None], toast=0.0, wet=0.0, vis=True)
    if t < T_GRAB:
        p = eio(seg(t, 0.0, T_GRAB))
        g["rot"] = 6 * p + sway(t, 3, 0.8)
        g["y"] = y0 + sway(t, 5, 0.8, 1)
        g["hands"] = [None, (lerp(x0 + 130, POD0[0] - 18, p), lerp(y0 - 30, POD0[1] - 4, p))]
        g["look"] = (0.8, 0.9)
        g["mouth"] = "yawn" if 0.05 < t < 0.6 else "flat"
        return g
    if t < T_TUG0:
        g["rot"] = 6
        g["hands"] = [None, (POD0[0] - 18, POD0[1] - 4)]
        p = eio(seg(t, T_GLARE - 0.25, T_GLARE))
        g["look"] = (lerp(0.8, 1, p), lerp(0.9, 0, p))
        if t >= T_GLARE - 0.05:
            g["brows"], g["lid"], g["mouth"] = "angry", 0.55, "frown"
        return g
    if t < T_POP:
        tug = eio(seg(t, T_TUG0, T_TUG1))
        px, py = lerp(POD0[0], PODUP[0], tug), lerp(POD0[1], PODUP[1], tug)
        g["rot"] = 6 - 10 * tug + sway(t, 2, 0.7)
        g["x"] = x0 - 10 * tug
        g["hands"] = [None, (px - 20, py)]
        g["brows"], g["lid"], g["mouth"] = "angry", 0.55, "teeth"
        g["look"] = (1, 0)
        if t >= T_DOZE:
            d = eio(seg(t, T_DOZE, T_DOZE + 0.3))
            g["lid"] = lerp(0.55, 1.0, d)
            g["rot"] = lerp(g["rot"], 16, d) + sway(t, 2.5, 0.5)
            g["y"] = y0 + 14 * d + 4 * math.sin(t * 5)
            g["brows"] = "droopy"
            g["mouth"] = "snore" if d > 0.6 else "flat"
            if d >= 1:
                g["eyes"] = "closed"
        return g
    if t < T_YANK:
        k = t - T_POP
        g["y"] = y0 - 50 * math.sin(math.pi * cl(k / 0.3))
        g["sx"], g["sy"] = (0.92, 1.1) if k < 0.3 else squash(t, T_POP + 0.3, 0.2, 0.12)
        g["hands"] = [None, (PODUP[0] - 20, PODUP[1])]
        g["eyes"], g["lid"], g["brows"], g["mouth"] = "open", 0.25, "up", "o"
        g["look"] = (0.5, -0.5)
        g["bags"] = 0.8
        return g
    # --- phase 2: yank, hold high
    if t < T_SPRAY0:
        p = eout(seg(t, T_YANK, T_YANK + 0.25))
        hp = (lerp(PODUP[0] - 20, 330, p), lerp(PODUP[1], 1046, p))
        dodge = 0.0
        for a, b in HOPS:
            q = seg(t, a, b)
            if 0 < q < 1:
                dodge = math.sin(math.pi * q)
        hp = (hp[0] - 40 * dodge, hp[1] + 10 * dodge)
        g["hands"] = [hp, None]
        g["rot"] = -8 * p - 6 * dodge
        g["x"] = x0 - 6 * dodge
        g["sx"], g["sy"] = squash(t, T_YANK, 0.25, 0.1)
        g["lid"], g["brows"], g["mouth"] = 0.38, "flat", "smug"
        g["look"] = (1, -0.2)
        g["bags"] = 0.7
        return g
    if t < T_SHAKE0:
        # sprayed in the face
        k = t - T_SPRAY0
        g["rot"] = -14 + 3 * math.sin(t * 50)
        g["x"] = x0 - 12
        g["sx"], g["sy"] = 1.06, 0.95
        g["eyes"], g["brows"], g["mouth"] = "squeeze", "up", "wavy"
        g["wet"] = 1.0
        g["bags"] = 0.6
        if t < T_DROP:
            g["hands"] = [(330 - 30 * eout(seg(t, T_SPRAY0, T_DROP)), 1046 + 20 * seg(t, T_SPRAY0, T_DROP)), None]
        else:
            q = eout(seg(t, T_DROP, T_DROP + 0.2))
            g["hands"] = [(lerp(300, x0 - 150, q), lerp(1066, y0 - 120, q)), (x0 + 150, y0 - 120 + 10 * math.sin(t * 30))]
        return g
    if t < T_SEE:
        # dog shake
        p = seg(t, T_SHAKE0, T_SHAKE1)
        g["wet"] = 1.0 - 0.6 * p
        if t < T_SHAKE1:
            amp = math.sin(math.pi * p)
            g["rot"] = 22 * amp * math.sin(t * 42)
            g["x"] = x0 + 12 * amp * math.sin(t * 42)
            g["sx"], g["sy"] = 1.05, 0.96
            g["eyes"], g["brows"], g["mouth"] = "squeeze", "up", "wavy"
        else:
            g["sx"], g["sy"] = squash(t, T_SHAKE1, 0.25, 0.1)
            g["lid"], g["brows"], g["mouth"] = 0.18, "angry", "frown"
            g["look"] = (1, 0)
        g["bags"] = 0.45
        return g
    # --- phase 3: toaster
    if t < T_POPT:
        g["bags"] = 0.35
        g["lid"] = 0.12
        if t < T_LEVER:
            p = eout(seg(t, T_SEE, T_SEE + 0.15))
            g["look"] = (1, 0.8)
            g["brows"], g["mouth"] = "up", "o"
            g["sx"], g["sy"] = squash(t, T_SEE, 0.25, 0.12)
            q = eio(seg(t, T_LEVER - 0.25, T_LEVER))
            g["hands"] = [None, (lerp(x0 + 110, LEVER[0] + 12, q), lerp(y0 - 40, LEVER[1] - 30, q) - 60 * math.sin(math.pi * q))]
            g["rot"] = 12 * q
            return g
        k = t - T_LEVER
        g["rot"] = 12 + 3 * math.sin(t * 3)
        g["x"] = x0 + 14
        g["hands"] = [None, (LEVER[0] + 12, LEVER[1] + 46 - 6)]
        g["look"] = (1, 0.9)
        g["brows"], g["mouth"] = "angry", "teeth"
        g["sx"], g["sy"] = squash(t, T_LEVER, 0.25, 0.12)
        return g
    if t < T_PEELG + 0.2:
        g["bags"] = 0.2
        g["lid"] = 0.0
        g["eyes"], g["brows"], g["mouth"] = "open", "high", "o"
        g["look"] = (0.6, -1)
        if t >= T_HITG:
            k = t - T_HITG
            g["rot"] = -10 * math.exp(-k * 6) * math.cos(k * 18)
            g["sx"], g["sy"] = squash(t, T_HITG, 0.3, 0.14)
            g["toast"] = 1.0
            if t >= T_PEELG:
                q = seg(t, T_PEELG, T_PEELG + 0.2)
                g["toast"] = 0.0
                g["hands"] = [(lerp(x0 - 40, x0 - 160, q), lerp(y0 + 10, y0 + 80, q)), None]
        else:
            g["rot"] = 4
        return g
    # --- awake
    g["bags"] = 0.0
    g["lid"] = 0.0
    g["eyes"], g["brows"], g["mouth"] = "open", "flat", "o"
    g["look"] = (1, -0.6)
    if t >= T_PODIN - 0.1:
        g["look"] = (1, -0.2)
        g["brows"] = "high"
    if T_LOOKEACH <= t < T_STR0:
        g["look"] = (1, 0)
        g["mouth"] = "smile"
        g["brows"] = "high"
    if T_STR0 <= t < T_STR1 + 0.35:
        p = seg(t, T_STR0, T_STR1)
        up = math.sin(math.pi * p) if t < T_STR1 else 0.0
        g["sy"] = 1 + 0.12 * up
        g["sx"] = 1 - 0.06 * up
        g["y"] = y0 - 16 * up
        g["hands"] = [(x0 - 90 - 30 * up, y0 - 120 - 120 * up), (x0 + 90 + 30 * up, y0 - 120 - 120 * up)] if t < T_STR1 else [None, None]
        g["eyes"], g["mouth"] = ("happy", "laugh") if p > 0.3 else ("open", "yawn")
        g["brows"] = "up"
        if t >= T_STR1:
            g["eyes"], g["mouth"] = "happy", "laugh"
            g["y"] = y0 + 4 * math.sin((t - T_STR1) * 30)
    if t >= T_STR1 + 0.35:
        g["eyes"], g["mouth"], g["brows"] = "open", "smile", "flat"
        g["look"] = (1, 0.4)
    if T_PUSHG0 - 0.15 <= t < T_PUSHG1 + 0.15:
        q = eio(seg(t, T_PUSHG0 - 0.15, T_PUSHG0))
        cx = cup_x(t)
        g["hands"] = [None, (lerp(x0 + 110, cx - 40, q), lerp(y0, CUP0[1] - 30, q))]
        g["rot"] = 10 * q
        g["mouth"] = "smile"
    if T_PUSHN0 <= t < T_STRAW1:
        g["eyes"], g["mouth"], g["brows"] = "happy", "laugh", "up"
        g["y"] = y0 + 4 * math.sin(t * 28)
    if t >= T_STRAW1:
        q = eio(seg(t, T_STRAW1, T_SIP0))
        g["rot"] = 18 * q
        g["x"] = x0 + 50 * q
        g["y"] = y0 + 14 * q
        g["eyes"], g["mouth"], g["brows"] = "happy", "sip", "up"
        if t >= T_SIP0:
            g["sx"] = 1 + 0.03 * math.sin(t * 20)
    if t >= T_KICK:
        k = t - T_KICK
        p = eout(seg(t, T_KICK, T_KICK + 0.2))
        g["rot"] = 18 * (1 - p)
        g["x"] = x0 + 50 * (1 - p)
        g["y"] = y0 + 14 * (1 - p) - 30 * math.sin(math.pi * cl(k / 0.25))
        g["eyes"], g["mouth"], g["brows"] = "huge", "grin", "high"
        g["look"] = (0, 0)
        g["sx"], g["sy"] = (1.08, 1.08) if k < 0.25 else (1.0, 1.0)
        g["hands"] = [(x0 - 150, y0 - 40), (x0 + 150, y0 - 40)]
    return g


def n_state(t):
    x0, y0 = NHOME
    n = dict(x=x0, y=y0, rot=0.0, sx=1.0, sy=1.0, lid=0.62, look=(-0.6, 0.6), brows="droopy", mouth="flat", bags=1.0,
             eyes="open", hands=[None, None], toast=0.0, vis=True, spray=None, wet=0.0)
    if t < T_GRAB:
        p = eio(seg(t, 0.0, T_GRAB))
        n["rot"] = -6 * p + sway(t, 3, 0.8, 2)
        n["y"] = y0 + sway(t, 5, 0.8, 2.5)
        n["hands"] = [(lerp(x0 - 120, POD0[0] + 16, p), lerp(y0 - 30, POD0[1] - 8, p)), None]
        n["look"] = (-0.8, 0.9)
        n["mouth"] = "yawn" if 0.25 < t < 0.75 else "flat"
        return n
    if t < T_TUG0:
        n["rot"] = -6
        n["hands"] = [(POD0[0] + 16, POD0[1] - 8), None]
        p = eio(seg(t, T_GLARE - 0.2, T_GLARE + 0.05))
        n["look"] = (lerp(-0.8, -1, p), lerp(0.9, 0, p))
        if t >= T_GLARE:
            n["brows"], n["lid"], n["mouth"] = "angry", 0.55, "frown"
        return n
    if t < T_POP:
        tug = eio(seg(t, T_TUG0, T_TUG1))
        px, py = lerp(POD0[0], PODUP[0], tug), lerp(POD0[1], PODUP[1], tug)
        n["rot"] = -6 + 10 * tug + sway(t, 2, 0.7, 1)
        n["x"] = x0 + 8 * tug
        n["hands"] = [(px + 20, py - 4), None]
        n["brows"], n["lid"], n["mouth"] = "angry", 0.55, "strain"
        n["look"] = (-1, 0)
        if t >= T_DOZE + 0.08:
            d = eio(seg(t, T_DOZE + 0.08, T_DOZE + 0.38))
            n["lid"] = lerp(0.55, 1.0, d)
            n["rot"] = lerp(n["rot"], -16, d) + sway(t, 2.5, 0.55, 1)
            n["y"] = y0 + 12 * d + 4 * math.sin(t * 5 + 1)
            n["brows"] = "droopy"
            n["mouth"] = "snore" if d > 0.6 else "flat"
            if d >= 1:
                n["eyes"] = "closed"
        return n
    if t < T_YANK:
        k = t - T_POP
        n["y"] = y0 - 46 * math.sin(math.pi * cl(k / 0.3))
        n["sx"], n["sy"] = (0.92, 1.1) if k < 0.3 else squash(t, T_POP + 0.3, 0.2, 0.12)
        n["hands"] = [(PODUP[0] + 20, PODUP[1] - 4), None]
        n["eyes"], n["lid"], n["brows"], n["mouth"] = "open", 0.25, "up", "o"
        n["look"] = (-0.5, -0.5)
        n["bags"] = 0.8
        return n
    if t < HOPS[0][0]:
        p = eout(seg(t, T_YANK, T_YANK + 0.2))
        n["hands"] = [(lerp(PODUP[0] + 20, x0 - 100, p), lerp(PODUP[1] - 4, y0 - 20, p)), None]
        n["rot"] = 14 * math.exp(-(t - T_YANK) * 6) * math.sin((t - T_YANK) * 20)
        n["lid"], n["brows"], n["mouth"] = 0.38, "angry", "frown"
        n["look"] = (-1, -0.6)
        n["bags"] = 0.7
        return n
    if t < HOPS[-1][1] + 0.12:
        n["lid"], n["brows"], n["mouth"] = 0.38, "angry", "strain"
        n["bags"] = 0.7
        n["look"] = (-1, -0.8)
        for a, b in HOPS:
            if a <= t < b:
                q = (t - a) / (b - a)
                n["x"] = x0 - 90 * math.sin(math.pi * q)
                n["y"] = y0 - 150 * 4 * q * (1 - q)
                n["rot"] = -14 * math.sin(math.pi * q)
                n["sx"], n["sy"] = (0.94, 1.08)
                n["hands"] = [(n["x"] - 120 - 60 * math.sin(math.pi * q), n["y"] - 110 - 40 * math.sin(math.pi * q)), None]
                return n
        tl = HOPS[0][1] if t < HOPS[1][0] else HOPS[1][1]
        n["sx"], n["sy"] = squash(t, tl, 0.12, 0.16)
        n["mouth"] = "frown"
        return n
    if t < T_SPRAY0:
        # idea → grab the sprayer → aim
        n["bags"] = 0.6
        n["lid"], n["brows"], n["mouth"] = 0.3, "angry", "sly"
        n["look"] = (1, -0.5) if t < T_GRABSP + 0.05 else (-1, -0.2)
        if t < T_GRABSP:
            q = eio(seg(t, T_IDEA, T_GRABSP))
            n["hands"] = [None, (lerp(x0 + 100, SPRAY_HOME[0] - 4, q), lerp(y0 - 10, SPRAY_HOME[1] + 4, q))]
            n["rot"] = 10 * q
        else:
            q = eio(seg(t, T_GRABSP, T_AIM))
            hp = (lerp(SPRAY_HOME[0] - 4, 712, q), lerp(SPRAY_HOME[1] + 4, 1236, q))
            n["hands"] = [None, hp]
            n["spray"] = (hp[0] - 22, hp[1], lerp(90, 180, q))
            n["rot"] = 10 - 18 * q
        return n
    if t < T_SEE:
        n["bags"] = 0.5
        if t < T_SPRAY1 + 0.1:
            n["lid"], n["brows"], n["mouth"] = 0.3, "angry", "sly"
            n["look"] = (-1, 0)
            hp = (712 + 4 * math.sin(t * 60), 1236 + 3 * math.cos(t * 50))
            n["hands"] = [None, hp]
            n["spray"] = (hp[0] - 22, hp[1], 180)
            n["rot"] = -8
            n["x"] = x0 + 6 * math.sin(t * 60) * (t < T_SPRAY1)
            return n
        # gets splashed by the dog shake
        q = eout(seg(t, T_SPRAY1 + 0.1, T_SPRAY1 + 0.3))
        hp = (lerp(712, SPRAY_HOME[0] - 4, q), lerp(1236, SPRAY_HOME[1] + 4, q))
        n["hands"] = [None, hp] if q < 1 else [None, None]
        n["spray"] = (hp[0] - 22, hp[1], lerp(180, 90, q)) if q < 1 else None
        if T_SHAKE0 + 0.1 <= t < T_SHAKE1 + 0.1:
            n["eyes"], n["brows"], n["mouth"] = "squeeze", "worried", "wavy"
            n["x"] = x0 + 5 * math.sin(t * 70)
            n["wet"] = 1.0
        else:
            n["lid"], n["brows"], n["mouth"] = 0.18, "angry", "frown"
            n["look"] = (-1, 0)
            n["wet"] = 0.6 if t > T_SHAKE1 else 0.0
        return n
    if t < T_POPT:
        n["bags"] = 0.35
        n["lid"] = 0.12
        if t < T_LEVER:
            n["look"] = (-1, 0.8)
            n["brows"], n["mouth"] = "up", "o"
            n["sx"], n["sy"] = squash(t, T_SEE, 0.25, 0.12)
            q = eio(seg(t, T_LEVER - 0.25, T_LEVER))
            n["hands"] = [(lerp(x0 - 100, LEVER[0] + 18, q), lerp(y0 - 30, LEVER[1] - 20, q) - 70 * math.sin(math.pi * q)), None]
            n["rot"] = -18 * q
            n["x"] = x0 - 30 * q
            return n
        n["rot"] = -18 + 3 * math.sin(t * 3 + 1)
        n["x"] = x0 - 30
        n["hands"] = [(LEVER[0] + 18, LEVER[1] + 46 - 14), None]
        n["look"] = (-1, 0.9)
        n["brows"], n["mouth"] = "angry", "strain"
        n["sx"], n["sy"] = squash(t, T_LEVER, 0.25, 0.12)
        return n
    if t < T_PEELN + 0.2:
        n["bags"] = 0.2
        n["lid"] = 0.0
        n["eyes"], n["brows"], n["mouth"] = "open", "up", "o"
        n["look"] = (-0.6, -1)
        q0 = eout(seg(t, T_POPT, T_POPT + 0.2))
        n["x"] = x0 - 30 * (1 - q0)
        n["rot"] = -18 * (1 - q0)
        if t >= T_HITN:
            k = t - T_HITN
            n["rot"] = 10 * math.exp(-k * 6) * math.cos(k * 18)
            n["sx"], n["sy"] = squash(t, T_HITN, 0.3, 0.14)
            n["toast"] = 1.0
            if t >= T_PEELN:
                q = seg(t, T_PEELN, T_PEELN + 0.2)
                n["toast"] = 0.0
                n["hands"] = [None, (lerp(x0 + 40, x0 + 150, q), lerp(y0 + 10, y0 + 80, q))]
        return n
    # awake
    n["bags"] = 0.0
    n["lid"] = 0.0
    n["eyes"], n["brows"], n["mouth"] = "open", "up", "o"
    n["look"] = (-1, -0.6)
    if t >= T_PODIN - 0.1:
        n["look"] = (-1, -0.2)
    if T_LOOKEACH <= t < T_STR0:
        n["look"] = (-1, 0)
        n["mouth"] = "smile"
    if T_STR0 <= t < T_STR1 + 0.35:
        p = seg(t, T_STR0 + 0.05, T_STR1 + 0.05)
        up = math.sin(math.pi * p) if t < T_STR1 + 0.05 else 0.0
        n["sy"] = 1 + 0.12 * up
        n["sx"] = 1 - 0.06 * up
        n["y"] = y0 - 16 * up
        n["hands"] = [(x0 - 90 - 30 * up, y0 - 110 - 120 * up), (x0 + 90 + 30 * up, y0 - 110 - 120 * up)] if t < T_STR1 + 0.05 else [None, None]
        n["eyes"], n["mouth"] = ("happy", "joy") if p > 0.3 else ("open", "yawn")
        if t >= T_STR1 + 0.05:
            n["eyes"], n["mouth"] = "happy", "joy"
            n["y"] = y0 + 4 * math.sin((t - T_STR1) * 30)
    if t >= T_STR1 + 0.35:
        n["eyes"], n["mouth"], n["brows"] = "open", "smile", "none"
        n["look"] = (-1, 0.4)
    if T_PUSHG1 <= t < T_PUSHN1 + 0.15:
        n["eyes"], n["mouth"] = "happy", "smile"
        if t >= T_PUSHN0 - 0.15:
            q = eio(seg(t, T_PUSHN0 - 0.15, T_PUSHN0))
            cx = cup_x(t)
            n["hands"] = [(lerp(x0 - 100, cx + 40, q), lerp(y0, CUP0[1] - 30, q)), None]
            n["rot"] = -12 * q
    if T_PUSHN1 + 0.15 <= t < T_STRAW1:
        q = eio(seg(t, T_PUSHN1 + 0.15, T_STRAW0))
        n["hands"] = [(lerp(x0 - 100, cup_x(t) + 10, q), lerp(y0 - 40, CUP0[1] - 110, q)), None]
        n["eyes"], n["mouth"] = "happy", "joy"
        n["rot"] = -8 * q
    if t >= T_STRAW1:
        q = eio(seg(t, T_STRAW1, T_SIP0))
        n["rot"] = -16 * q
        n["x"] = x0 - 46 * q
        n["y"] = y0 + 14 * q
        n["eyes"], n["mouth"], n["brows"] = "happy", "sip", "none"
        if t >= T_SIP0:
            n["sx"] = 1 + 0.03 * math.sin(t * 20 + 1)
    if t >= T_KICK:
        k = t - T_KICK
        p = eout(seg(t, T_KICK, T_KICK + 0.2))
        n["rot"] = -16 * (1 - p)
        n["x"] = x0 - 46 * (1 - p)
        n["y"] = y0 + 14 * (1 - p) - 36 * math.sin(math.pi * cl(k / 0.25))
        n["eyes"], n["mouth"], n["brows"] = "huge", "grin", "up"
        n["look"] = (0, 0)
        n["hands"] = [(x0 - 140, y0 - 40), (x0 + 140, y0 - 40)]
    return n


def cup_x(t):
    return kf(t, [(T_PUSHG0, (CUP0[0],)), (T_PUSHG1, (706.0,)), (T_PUSHN0, (706.0,)), (T_PUSHN1, (574.0,))], eout)[0]


def cup_fill(t):
    if t < T_BREW0:
        return 0.0
    if t < T_SIP0:
        return seg(t, T_BREW0, T_BREW1)
    return 1 - seg(t, T_SIP0, T_SIP1)


def pod_state(t):
    """(x, y, rot, layer)  layer: front|toaster|machine|none"""
    if t < T_GRAB:
        return POD0[0], POD0[1], 0.0, "box"
    if t < T_TUG0:
        return POD0[0], POD0[1] - 6, 0.0, "front"
    if t < T_YANK:
        tug = eio(seg(t, T_TUG0, T_TUG1))
        w = 3 * math.sin(t * 30) * (T_TUG0 < t < T_DOZE)
        return lerp(POD0[0], PODUP[0], tug) + w, lerp(POD0[1] - 6, PODUP[1], tug), 0.0, "front"
    if t < T_DROP:
        g = g_state(t)
        hp = g["hands"][0] if g["hands"][0] is not None else (PODUP[0] - 20, PODUP[1])
        if t < T_YANK + 0.02:
            hp = (PODUP[0] - 20, PODUP[1])
        return hp[0], hp[1] - 24, -10.0, "front"
    if t < T_PODTOAST:
        p = seg(t, T_DROP, T_PODTOAST)
        x, y = arc(p, (300, 1040), (TSL[1][0] + 6, TSL[1][1] - 8), 150)
        return x, y, 720 * p, "front"
    if t < T_POPT:
        return 0, 0, 0, "toaster"
    if t < T_PODIN:
        p = seg(t, T_POPT, T_PODIN)
        x, y = arc(ein(p) * 0.35 + p * 0.65, (TSL[1][0], TSL[1][1] - 10), (MSLOT[0], MSLOT[1] - 4), 220)
        return x, y, 900 * p, "front"
    return 0, 0, 0, "none"


def toast_state(t, which):
    """flying toast: (x, y, rot) or None. which 0 → Grumpo, 1 → Nibbo."""
    if t < T_POPT:
        return None
    if which == 0:
        th, face = T_HITG, (GHOME[0] + 14, GHOME[1] + 20)
        src = (TSL[0][0], TSL[0][1] - 20)
        h = 260
        peel = T_PEELG
    else:
        th, face = T_HITN, (NHOME[0], NHOME[1] + 8)
        src = (TSL[1][0], TSL[1][1] - 20)
        h = 300
        peel = T_PEELN
    if t < th:
        p = seg(t, T_POPT, th)
        x, y = arc(p, src, face, h)
        return x, y, (-1 if which == 0 else 1) * 540 * p
    return None


def draw_grumpo(ctx, g, t, op=1.0, dx=0.0, dy=0.0):
    x, y, rot = g["x"] + dx, g["y"] + dy, g["rot"]
    hands = [(h[0] + dx, h[1] + dy) if h else None for h in g["hands"]]
    o = [f'<g opacity="{op:.2f}">', arms_only(x, y, GR, hands, INK, 12)]
    o.append(grumpo(ctx, x, y, GS, "none", 0.0, "none", (0, 0), rot, g["sx"], g["sy"], False, 0, None, 0, t))
    o.append(g_face(ctx, x, y, GS, rot, g["sx"], g["sy"], g["lid"], g["look"], g["brows"], g["mouth"], g["bags"], g["eyes"], t))
    if g["wet"] > 0:
        rnd = random.Random(3)
        for k in range(6):
            q = ((t * 1.6 + k / 6) % 1)
            px = x + rnd.uniform(-90, 90)
            py = y - 60 + rnd.uniform(-40, 60) + q * 90
            o.append(drop(px, py, 1.1, g["wet"] * (1 - q)))
    if g["toast"] > 0:
        o.append(toast_svg(x + 8, y + 22, rot - 8, 1.25))
    o.append('</g>')
    return "".join(o)


def draw_nibbo(ctx, n, t, op=1.0, dx=0.0, dy=0.0):
    x, y, rot = n["x"] + dx, n["y"] + dy, n["rot"]
    hands = [(h[0] + dx, h[1] + dy) if h else None for h in n["hands"]]
    o = [f'<g opacity="{op:.2f}">', arms_only(x, y, NR, hands, NS, 9)]
    o.append(nibbo(ctx, x, y, NR, "none", rot=rot, sx=n["sx"], sy=n["sy"]))
    o.append(n_face(ctx, x, y, NR, rot, n["sx"], n["sy"], n["lid"], n["look"], n["brows"], n["mouth"], n["bags"], n["eyes"], t))
    if n["wet"] > 0:
        rnd = random.Random(8)
        for k in range(4):
            q = ((t * 1.7 + k / 4) % 1)
            o.append(drop(x + rnd.uniform(-70, 70), y - 50 + rnd.uniform(-30, 40) + q * 80, 1.0, n["wet"] * (1 - q)))
    if n["toast"] > 0:
        o.append(toast_svg(x - 4, y + 16, rot + 8, 1.12))
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- camera
CK = [(0.0, (610, 1183, 1.68)), (1.5, (610, 1177, 1.62)), (2.4, (600, 1205, 1.80)), (3.9, (600, 1203, 1.84)),
      (4.35, (600, 1160, 1.58)), (5.9, (600, 1160, 1.58)), (6.3, (620, 1170, 1.62)), (6.9, (540, 1185, 1.70)),
      (7.8, (540, 1187, 1.70)), (8.2, (590, 1177, 1.62)), (9.0, (470, 1217, 1.82)), (9.35, (465, 1221, 1.88)),
      (9.6, (590, 1153, 1.56)), (10.6, (610, 1165, 1.60)), (11.2, (610, 1175, 1.62)), (12.4, (620, 1187, 1.66)),
      (13.5, (612, 1211, 1.80)), (14.5, (612, 1211, 1.82)), (15.0, (610, 1183, 1.64)), (DUR, (610, 1183, 1.68))]
SHAKES = [(T_GRAB, 4, 0.2), (T_POP, 12, 0.3), (T_YANK, 6, 0.2), (T_SPRAY0, 6, 0.5), (T_LEVER, 10, 0.25),
          (T_POPT, 20, 0.4), (T_HITG, 8, 0.2), (T_PODIN, 8, 0.25), (T_KICK, 16, 0.5)]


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
    if t > T_KICK + 0.3:
        amp = max(amp, 4)
    return cx + amp * math.sin(t * 93), cy + amp * math.cos(t * 79), z


# ---------------------------------------------------------------- frame
def frame(t):
    ctx = Ctx()
    g, n = g_state(t), n_state(t)
    vibk = 1.0 if t > T_KICK + 0.2 else 0.0
    L = [kitchen(t, vibk)]
    # characters (behind the counter)
    if vibk > 0:
        gx, gy = vib(t, 1.4)
        nx, ny = vib(t + 0.37, 1.5)
        L.append(draw_grumpo(ctx, g, t, 0.35, -gx * 2.2, gy * 1.5))
        L.append(draw_nibbo(ctx, n, t, 0.35, -nx * 2.2, ny * 1.5))
        L.append(draw_grumpo(ctx, g, t, 1.0, gx, gy))
        L.append(draw_nibbo(ctx, n, t, 1.0, nx, ny))
    else:
        L.append(draw_grumpo(ctx, g, t))
        L.append(draw_nibbo(ctx, n, t))
    # counter items
    held = n["spray"] is not None
    L.append(faucet_svg(t, held))
    pod = pod_state(t)
    lever_down = 0.0
    if t >= T_LEVER:
        lever_down = 1.0 if t < T_POPT else 1 - eout(seg(t, T_POPT, T_POPT + 0.08))
    heat = seg(t, T_LEVER + 0.1, T_LEVER + 0.5) if T_LEVER <= t < T_POPT else 0.0
    L.append(toaster_svg(t, lever_down, heat, t < T_POPT, pod[3] == "toaster"))
    lid = 1.0 if t < T_PODIN else 1 - eout(seg(t, T_PODIN, T_PODIN + 0.1))
    light = 0.0
    if t >= T_PODIN:
        light = 0.5 if t < T_DONE else 1.0
    brew = 1.0 if T_BREW0 + 0.05 <= t < T_BREW1 else 0.0
    cf = cup_fill(t)
    csteam = seg(t, T_BREW0 + 0.4, T_BREW0 + 0.8) * (1 - seg(t, T_SIP1 - 0.2, T_SIP1))
    jx = 0.0
    if vibk > 0:
        jx = 3 * math.sin(t * 120)
    L.append(machine_svg(t, lid, light, brew, cup_x(t) + jx, cf, csteam))
    L.append(podbox_svg(PODBOX[0], PODBOX[1], t < T_GRAB, 0))
    if pod[3] in ("box", "front"):
        L.append(pod_svg(pod[0], pod[1], pod[2], 1.15))
    # straws
    if t >= T_STRAW0 and t < T_KICK + 0.3:
        cx = cup_x(t)
        q = eout(seg(t, T_STRAW0, T_STRAW1))
        top = CUP0[1] - 58
        gl = (g["x"] + 40, g["y"] + 70)
        nl = (n["x"] - 14, n["y"] + 34)
        for (mx, my), col, sgn in ((gl, "#ff5a6e", -1), (nl, "#3ac0ff", 1)):
            ex, ey = lerp(cx + sgn * 6, mx, q), lerp(top - 60, my, q)
            if t >= T_KICK:
                f = seg(t, T_KICK, T_KICK + 0.3)
                ex, ey = lerp(mx, cx + sgn * 80, f), lerp(my, top - 160, f)
            path = f"M{cx + sgn*8:.1f} {top + 30:.1f} L{cx + sgn*8:.1f} {top - 30:.1f} Q {cx + sgn*10:.1f} {top - 90:.1f} {ex:.1f} {ey:.1f}"
            L.append(f'<path d="{path}" fill="none" stroke="{OL}" stroke-width="15" stroke-linecap="round"/>'
                     f'<path d="{path}" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
                     f'<path d="{path}" fill="none" stroke="#ffffff" stroke-width="8" stroke-dasharray="6 10" stroke-linecap="round"/>')
        # redraw the cup front rim over the straw bottoms
        L.append(f'<path d="M{cx-34:.1f} {top:.1f} L{cx+34:.1f} {top:.1f}" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>')
    L.append(counter_front())
    # hands on top of counter items
    L.append(hands_only([(h[0] + (vib(t, 1.4)[0] if vibk else 0), h[1]) if h else None for h in g["hands"]], GFILL, 16))
    L.append(hands_only([(h[0] + (vib(t + 0.37, 1.5)[0] if vibk else 0), h[1]) if h else None for h in n["hands"]], NB, 13))
    if held:
        sx, sy, srot = n["spray"]
        L.append(hose(sx + 20 * math.cos(math.radians(srot + 180)), sy))
        L.append(sprayer(sx, sy, srot))
        L.append(hand(n["hands"][1][0], n["hands"][1][1], NB, 13))

    FX = []
    FX.append(glint(POD0[0] + 30, POD0[1] - 30, seg(t, 0.0, 0.45), 1.0))
    FX.append(glint(POD0[0] - 26, POD0[1] - 10, seg(t, 0.35, 0.8), 0.6))
    # sleepy glare lightning
    if T_GLARE <= t < T_TUG0:
        FX.append(zap(g["x"] + 60, g["y"] + 10, n["x"] - 50, n["y"] + 2, t, 1 - seg(t, T_TUG0 - 0.15, T_TUG0)))
    # snore bubbles
    if T_DOZE + 0.2 <= t < T_POP + 0.02:
        p = seg(t, T_DOZE + 0.2, T_POP)
        br = 1 + 0.08 * math.sin(t * 6)
        r = 62 * eio(p) * br
        gx0, gy0 = g["x"] + 50, g["y"] + 72
        nx0, ny0 = n["x"] - 36, n["y"] + 36
        FX.append(bubble(lerp(gx0, PODUP[0] - 60, eio(p)), lerp(gy0, 1236, eio(p)), r))
        FX.append(bubble(lerp(nx0, PODUP[0] + 60, eio(p)), lerp(ny0, 1236, eio(p)), r * 0.95))
    FX.append(pop_burst(PODUP[0], 1236, seg(t, T_POP, T_POP + 0.35), 1.0))
    FX.append(symbol(GHOME[0], GHOME[1] - GR - 70, "!", seg(t, T_POP + 0.02, T_POP + 0.45), "#ffb020"))
    FX.append(symbol(NHOME[0], NHOME[1] - NR - 70, "!", seg(t, T_POP + 0.05, T_POP + 0.45), "#ffb020"))
    FX.append(impact(PODUP[0], 1260, seg(t, T_YANK, T_YANK + 0.25), "#ffffff"))
    # idea
    FX.append(symbol(NHOME[0] - 10, NHOME[1] - NR - 70, "!", seg(t, T_IDEA - 0.05, T_IDEA + 0.4), "#ffb020"))
    if T_IDEA - 0.05 <= t < T_GRABSP:
        FX.append(glint(SPRAY_HOME[0] - 10, SPRAY_HOME[1] - 20, seg(t, T_IDEA - 0.05, T_GRABSP), 0.8))
    # water jet
    if T_SPRAY0 <= t < T_SPRAY1:
        sx, sy, _ = n["spray"]
        ex, ey = g["x"] + 30, g["y"] + 10
        p0 = seg(t, T_SPRAY0, T_SPRAY0 + 0.08)
        ex, ey = lerp(sx - 30, ex, p0), lerp(sy, ey, p0)
        wob = " ".join(f"L{lerp(sx-30, ex, k/8):.1f} {lerp(sy, ey, k/8) + 6*math.sin(t*50 + k):.1f}" for k in range(1, 9))
        FX.append(f'<path d="M{sx-30:.1f} {sy:.1f} {wob}" fill="none" stroke="#2a7ab0" stroke-width="30" stroke-linecap="round" opacity="0.6"/>'
                  f'<path d="M{sx-30:.1f} {sy:.1f} {wob}" fill="none" stroke="#8fd8ff" stroke-width="22" stroke-linecap="round"/>'
                  f'<path d="M{sx-30:.1f} {sy:.1f} {wob}" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" stroke-dasharray="20 18" stroke-dashoffset="{t*900:.0f}"/>')
        if p0 >= 1:
            rnd = random.Random(int(t * 30))
            for k in range(8):
                a = math.radians(rnd.uniform(-120, 120))
                d = rnd.uniform(30, 110)
                FX.append(drop(ex + d * math.cos(a), ey + d * math.sin(a), 1.2))
    # dog-shake drops flying out
    if T_SHAKE0 <= t < T_SHAKE1 + 0.2:
        p = seg(t, T_SHAKE0, T_SHAKE1 + 0.2)
        rnd = random.Random(21)
        for k in range(16):
            a = math.radians(rnd.uniform(-160, -10)) if k % 2 else math.radians(rnd.uniform(-40, 40))
            q = ((p * 3 + k / 16) % 1)
            d = 120 + q * rnd.uniform(200, 420)
            FX.append(drop(GHOME[0] + d * math.cos(a), GHOME[1] + d * math.sin(a) + 60 * q * q, 1.3, 1 - q))
    # see the pod in the toaster
    FX.append(symbol(GHOME[0] + 10, GHOME[1] - GR - 70, "!", seg(t, T_SEE, T_SEE + 0.45), "#e8453a"))
    FX.append(symbol(NHOME[0] - 10, NHOME[1] - NR - 70, "!", seg(t, T_SEE + 0.04, T_SEE + 0.45), "#e8453a"))
    if T_SEE <= t < T_LEVER:
        p = seg(t, T_SEE, T_SEE + 0.2)
        FX.append(f'<circle cx="{TSL[1][0]+4}" cy="{TSL[1][1]-10}" r="{lerp(130, 60, eout(p)):.1f}" fill="none" stroke="#ffd23a" stroke-width="7" stroke-dasharray="18 10" opacity="{p:.2f}"/>')
    FX.append(impact(LEVER[0] + 14, LEVER[1] + 30, seg(t, T_LEVER, T_LEVER + 0.25)))
    # heating: sweat + anticipation
    if T_LEVER + 0.3 <= t < T_POPT:
        for k, (xx, yy) in enumerate(((GHOME[0] + 70, GHOME[1] - 90), (NHOME[0] - 60, NHOME[1] - 80))):
            q = ((t * 1.5 + k * 0.5) % 1)
            FX.append(drop(xx, yy + q * 50, 1.2, 1 - q))
    # toaster pop
    FX.append(impact(TOAST[0], TSL[0][1] - 20, seg(t, T_POPT, T_POPT + 0.3)))
    for w in (0, 1):
        ts = toast_state(t, w)
        if ts:
            FX.append(toast_svg(ts[0], ts[1], ts[2], 1.0))
    if pod[3] == "front" and t >= T_POPT:
        FX.append(speed_lines(pod[0], pod[1] + 40, 90 if t < (T_POPT + T_PODIN) / 2 else -90, 0.7))
        FX.append(pod_svg(pod[0], pod[1], pod[2], 1.15))
    FX.append(impact(GHOME[0] + 14, GHOME[1] + 20, seg(t, T_HITG, T_HITG + 0.25), "#ffe9b0"))
    FX.append(impact(NHOME[0], NHOME[1] + 8, seg(t, T_HITN, T_HITN + 0.25), "#ffe9b0"))
    # falling peeled toasts
    for w, tp, x0, y0 in ((0, T_PEELG, GHOME[0] - 150, GHOME[1] + 70), (1, T_PEELN, NHOME[0] + 150, NHOME[1] + 70)):
        if tp + 0.18 <= t < tp + 0.6:
            q = seg(t, tp + 0.18, tp + 0.6)
            FX.append(toast_svg(x0 + (-40 if w == 0 else 40) * q, y0 + 260 * q * q, (-1 if w == 0 else 1) * 160 * q, 1.0))
    # pod lands in machine
    FX.append(impact(MSLOT[0], MSLOT[1] - 10, seg(t, T_PODIN, T_PODIN + 0.3)))
    FX.append(glint(MX - 34, 1240, seg(t, T_DONE, T_DONE + 0.5), 0.8))
    # wide-awake sparkle
    FX.append(glint(GHOME[0] + 80, GHOME[1] - 60, seg(t, T_PEELG + 0.15, T_PEELG + 0.55), 0.7))
    FX.append(glint(NHOME[0] - 70, NHOME[1] - 60, seg(t, T_PEELN + 0.15, T_PEELN + 0.55), 0.7))
    # mug drops off the hook onto Nibbo's head
    if t >= T_MUG0:
        nvx, nvy = vib(t + 0.37, 1.5) if vibk else (0, 0)
        hx, hy = n["x"] + nvx, n["y"] + nvy - NR + 6
        if t < T_MUG1:
            p = seg(t, T_MUG0, T_MUG1)
            mx, my = lerp(890, hx, p), lerp(960, hy, ein(p))
            rot = 200 * p
        else:
            mx, my, rot = hx, hy + 4 * math.sin(t * 60), 180 + 6 * math.sin(t * 50)
        FX.append(f'<g transform="translate({mx:.1f} {my:.1f}) rotate({rot:.1f})">'
                  f'<path d="M-22 -26 h44 l-4 46 q0 6 -6 6 h-24 q-6 0 -6 -6z" fill="#ff7ac0" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
                  f'<path d="M20 -16 q16 0 16 12 q0 12 -18 12" fill="none" stroke="{OL}" stroke-width="5"/></g>')
        FX.append(impact(hx, hy - 20, seg(t, T_MUG1, T_MUG1 + 0.25), "#ffffff"))
    # caffeine kick
    if t >= T_KICK:
        k = t - T_KICK
        FX.append(impact(GHOME[0], GHOME[1], seg(t, T_KICK, T_KICK + 0.35), "#fff6a8"))
        FX.append(impact(NHOME[0], NHOME[1], seg(t, T_KICK + 0.03, T_KICK + 0.38), "#fff6a8"))
        if k > 0.2:
            for cx0, cy0, rr in ((GHOME[0], GHOME[1], GR), (NHOME[0], NHOME[1], NR)):
                for side in (-1, 1):
                    for j in range(3):
                        ph = (t * 6 + j * 0.33) % 1
                        xx = cx0 + side * (rr + 24 + j * 22)
                        FX.append(f'<path d="M{xx:.1f} {cy0 - 40 + j*6:.1f} q{side*10} 20 0 40 q{-side*10} 20 0 40" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" opacity="{0.9*(1-ph):.2f}"/>')
    L += FX

    cx, cy, z = camera(t)
    tr = f"translate(540 960) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{DEFS2}{EXTRA_DEFS}{"".join(ctx.defs)}</defs>'
           f'<g transform="{tr}">{"".join(L)}</g>'
           f'<rect width="{W}" height="{H}" fill="url(#vig)"/></svg>')
    val, bt = AWAKE[0][1], AWAKE[0][0]
    for tt, v in AWAKE:
        if t >= tt:
            val, bt = v, tt
    layers = [hook_title(t + 0.12, "7 AM, two zombies vs", "LAST COFFEE POD")]
    if t >= AWAKE[0][0]:
        layers.append(counter(t, val, "AWAKE", bump_t=bt))
    return overlay(svg, *layers)


# ---------------------------------------------------------------- sound
def build_sfx():
    sfx(0.0, "zoom", 0.7, 1.0); sfx(0.04, "shine", 0.5, 1.2)
    sfx(0.08, "yawn", 0.8, 0.8); sfx(0.3, "yawn", 0.6, 1.35)
    sfx(T_GRAB, "slap", 0.6, 0.7); sfx(T_GRAB + 0.03, "slap", 0.55, 1.1)
    sfx(T_GLARE, "zap", 0.35, 1.4); sfx(T_GLARE + 0.02, "buzz", 0.15, 0.5)
    sfx(T_TUG0, "strain", 0.6, 0.6); sfx(T_TUG0 + 0.1, "strain", 0.5, 0.9); sfx(T_TUG0 + 0.2, "creak", 0.4, 0.7)
    sfx(T_SN1, "snore", 0.9, 0.85); sfx(T_SN1 + 0.15, "snore", 0.7, 1.35)
    sfx(T_SN2, "snore", 0.9, 0.8); sfx(T_SN2 + 0.12, "snore", 0.7, 1.3)
    sfx(T_SN2 + 0.2, "balloon", 0.35, 1.0)
    sfx(T_POP, "pop", 1.1, 0.8); sfx(T_POP + 0.01, "cork_pop", 0.6, 1.0); sfx(T_POP + 0.05, "gasp", 0.6, 1.0)
    sfx(T_POP + 0.08, "gasp", 0.5, 1.5)
    sfx(T_AW25, "blip", 0.5, 1.0)
    sfx(T_YANK, "whoosh", 0.8, 1.1); sfx(T_YANK + 0.02, "pop", 0.5, 1.3)
    for a, b in HOPS:
        sfx(a, "hop", 0.7, 1.3); sfx((a + b) / 2, "whoosh", 0.4, 1.6); sfx(b, "thunk", 0.5, 1.4)
    sfx(HOPS[0][0] + 0.1, "laugh", 0.4, 0.8)
    sfx(T_IDEA, "ding", 0.7, 1.4)
    sfx(T_GRABSP, "clack", 0.6, 1.2); sfx(T_GRABSP + 0.05, "stretch", 0.4, 1.3)
    sfx(T_AIM, "sneak", 0.5, 1.2)
    sfx(T_SPRAY0, "shower", 1.0, 1.1); sfx(T_SPRAY0 + 0.02, "splash_small", 0.8, 1.0); sfx(T_SPRAY0 + 0.1, "gasp", 0.6, 0.85)
    sfx(T_SPRAY0 + 0.3, "splash_small", 0.6, 1.2)
    sfx(T_DROP, "whoosh", 0.5, 1.6); sfx(T_PODTOAST, "tink", 0.8, 1.0); sfx(T_PODTOAST + 0.02, "clank", 0.4, 1.6)
    sfx(T_SHAKE0, "shaker", 0.9, 1.0); sfx(T_SHAKE0 + 0.1, "wobble", 0.6, 1.2); sfx(T_SHAKE0 + 0.2, "splash_small", 0.6, 1.4)
    sfx(T_SHAKE0 + 0.25, "yelp", 0.4, 1.5)
    sfx(T_AW60, "blip", 0.5, 1.15)
    sfx(T_SEE, "ding", 0.6, 1.0); sfx(T_SEE + 0.04, "gasp", 0.5, 1.3)
    sfx(T_LEVER - 0.2, "whoosh", 0.5, 1.2)
    sfx(T_LEVER, "clack", 1.0, 0.8); sfx(T_LEVER + 0.02, "slap", 0.6, 1.0)
    sfx(T_LEVER + 0.1, "tick_tock", 0.8, 1.0); sfx(T_LEVER + 0.1, "sizzle", 0.3, 1.0)
    sfx(T_LEVER + 0.55, "suspense", 0.4, 1.2)
    sfx(T_POPT, "toaster_pop", 1.2, 1.0); sfx(T_POPT + 0.01, "boing", 0.7, 1.2); sfx(T_POPT + 0.05, "zoom", 0.6, 1.4)
    sfx(T_HITG, "splat", 0.8, 1.3); sfx(T_HITN, "splat", 0.7, 1.6)
    sfx(T_HITG + 0.15, "mff", 0.6, 0.9); sfx(T_HITN + 0.12, "mff", 0.5, 1.4)
    sfx(T_PEELG, "rip", 0.5, 1.4); sfx(T_PEELN, "rip", 0.45, 1.7)
    sfx(T_AW100, "shine", 0.7, 1.0); sfx(T_AW100 + 0.02, "blip", 0.5, 1.3)
    sfx(T_PODIN, "clank", 0.8, 1.3); sfx(T_PODIN + 0.06, "clack", 0.9, 1.0)
    sfx(T_PODIN + 0.12, "beep", 0.5, 1.2)
    sfx(T_BREW0, "brew", 1.0, 1.0); sfx(T_BREW0 + 0.6, "pour", 0.5, 1.2); sfx(T_BREW0 + 1.4, "brew", 0.8, 1.05)
    sfx(T_STR0, "yawn", 0.5, 0.95); sfx(T_STR0 + 0.4, "stretch", 0.6, 1.0); sfx(T_STR1, "laugh", 0.6, 1.0); sfx(T_STR1 + 0.05, "laugh", 0.5, 1.5)
    sfx(T_DONE, "ding", 0.9, 1.2)
    sfx(T_PUSHG0, "drag", 0.5, 1.3); sfx(T_PUSHN0, "drag", 0.5, 1.5)
    sfx(T_PUSHN0 + 0.2, "laugh", 0.4, 1.6); sfx(T_PUSHG1 + 0.05, "laugh", 0.4, 0.9)
    sfx(T_STRAW0, "pop", 0.6, 1.5); sfx(T_STRAW1, "pop", 0.6, 1.8)
    sfx(T_SIP0, "slurp", 1.0, 0.9); sfx(T_SIP0 + 0.35, "slurp", 0.9, 1.3); sfx(T_SIP1 - 0.25, "gulp", 0.8, 1.0)
    sfx(T_KICK, "zap", 0.8, 0.9); sfx(T_KICK, "boing", 0.8, 0.8); sfx(T_KICK + 0.02, "blast", 0.5, 1.4)
    sfx(T_KICK + 0.05, "blip", 0.6, 1.6)
    for k in range(3):
        sfx(T_KICK + 0.2 + k * 0.85, "vibrate", 0.9, 1.0 + 0.05 * k)
        sfx(T_KICK + 0.3 + k * 0.85, "clatter", 0.35, 1.4 + 0.1 * k)
    sfx(T_KICK + 0.6, "laugh", 0.5, 1.8); sfx(T_KICK + 1.4, "laugh", 0.4, 1.3)
    sfx(T_MUG0, "whoosh", 0.5, 1.5); sfx(T_MUG1, "clank", 0.9, 1.5); sfx(T_MUG1 + 0.02, "bonk", 0.6, 1.4)
    sfx(T_MUG1 + 0.15, "laugh", 0.6, 1.7); sfx(T_MUG1 + 0.2, "vibrate", 0.7, 1.1)


if __name__ == "__main__":
    build_sfx()
    print(len(EV), "events")
