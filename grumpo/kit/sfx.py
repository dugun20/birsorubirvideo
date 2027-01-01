"""Cartoon SFX synthesizer + mixer. Usage: python3 sfx.py events.json out.wav duration"""
import json, sys
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 44100
rng = np.random.default_rng(3)


def T(d):
    return np.arange(int(SR * d)) / SR


def env(n, a=0.005, r=None, curve=3.0):
    t = np.arange(n) / SR
    d = n / SR
    e = np.minimum(1, t / max(a, 1e-4))
    rr = (1 - t / d) ** curve
    return e * rr


def sweep(f0, f1, d, kind="exp", wave="sine"):
    t = T(d)
    if kind == "exp":
        f = f0 * (f1 / f0) ** (t / d)
    else:
        f = f0 + (f1 - f0) * t / d
    ph = 2 * np.pi * np.cumsum(f) / SR
    if wave == "sine":
        return np.sin(ph)
    if wave == "tri":
        return 2 / np.pi * np.arcsin(np.sin(ph))
    if wave == "sq":
        return np.tanh(4 * np.sin(ph))
    if wave == "saw":
        return 2 * ((ph / (2 * np.pi)) % 1) - 1


def noise(d):
    return rng.standard_normal(int(SR * d))


def filt(x, lo=None, hi=None, order=2):
    if lo and hi:
        sos = butter(order, [lo, hi], "bandpass", fs=SR, output="sos")
    elif lo:
        sos = butter(order, lo, "highpass", fs=SR, output="sos")
    else:
        sos = butter(order, hi, "lowpass", fs=SR, output="sos")
    return sosfilt(sos, x)


def norm(x, peak=0.9):
    m = np.max(np.abs(x)) + 1e-9
    return x / m * peak


def cat(*xs):
    return np.concatenate(xs)


# ------------------------------------------------------------------ sounds
def s_pop():
    d = 0.09
    return norm(sweep(900, 250, d) * env(int(SR * d), 0.001, curve=2) + 0.3 * filt(noise(d), 1500, 6000) * env(int(SR * d), 0.001, curve=8))


def s_ding():
    t = T(0.9)
    x = sum(a * np.sin(2 * np.pi * f * t) for f, a in [(1568, 1), (3136, 0.4), (4700, 0.2), (2350, 0.3)])
    return norm(x * np.exp(-t * 5) * np.minimum(1, t / 0.003)) * 0.8


def s_slurp():
    d = 0.6
    t = T(d)
    n = filt(noise(d), 600, 3500)
    am = 0.5 + 0.5 * np.sin(2 * np.pi * 14 * t) ** 2
    f = filt(noise(d), 200, 900) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t))
    x = (n * am + 0.6 * f) * env(len(t), 0.05, curve=0.8)
    end = s_pop() * 0.0
    return norm(x) * 0.7


def s_squeak():
    d = 0.16
    return norm(sweep(1400, 2600, d, wave="tri") * env(int(SR * d), 0.01, curve=1.5)) * 0.6


def s_tiptoe():
    d = 0.07
    x = sweep(1300, 700, d, wave="tri") * env(int(SR * d), 0.001, curve=4)
    x += 0.4 * filt(noise(d), 2000, 7000) * env(int(SR * d), 0.0005, curve=10)
    return norm(x) * 0.6


def s_suspense():
    d = 0.5
    t = T(d)
    x = sum(np.sin(2 * np.pi * f * t) for f in (220, 233, 330)) * np.exp(-t * 3) * np.minimum(1, t / 0.005)
    x += 0.5 * sweep(110, 108, d, wave="saw") * np.exp(-t * 4)
    return norm(filt(x, hi=2500)) * 0.7


def s_whistle_tune():
    notes = [(1175, 0.14), (1568, 0.14), (1319, 0.14), (1568, 0.22)]
    out = []
    for f, d in notes:
        t = T(d)
        vib = 1 + 0.01 * np.sin(2 * np.pi * 6 * t)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR
        x = np.sin(ph) + 0.15 * filt(noise(d), 1000, 3000)
        out.append(x * env(len(t), 0.02, curve=0.5))
    return norm(cat(*out)) * 0.5


def s_whoosh():
    d = 0.32
    n = noise(d)
    t = T(d)
    out = np.zeros_like(n)
    for i, (lo, hi) in enumerate([(300, 900), (600, 1800), (1200, 3600)]):
        w = np.exp(-((t - d * (0.3 + 0.15 * i)) / (d * 0.22)) ** 2)
        out += filt(n, lo, hi) * w
    return norm(out) * 0.75


def s_thunk():
    d = 0.22
    t = T(d)
    x = np.sin(2 * np.pi * np.cumsum(180 * np.exp(-t * 12) + 70) / SR) * np.exp(-t * 18)
    x += 0.5 * filt(noise(d), 200, 1500) * np.exp(-t * 40)
    return norm(x)


def s_rise():
    d = 0.4
    return norm(sweep(300, 900, d, wave="tri") * env(int(SR * d), 0.05, curve=0.7)) * 0.5


def s_gulp():
    a = sweep(500, 260, 0.12, wave="sine") * env(int(SR * 0.12), 0.005, curve=1)
    gap = np.zeros(int(SR * 0.04))
    b = sweep(420, 180, 0.16, wave="sine") * env(int(SR * 0.16), 0.005, curve=1.5)
    return norm(cat(a, gap, b)) * 0.8


def s_bonk():
    d = 0.35
    t = T(d)
    hit = filt(noise(0.05), 300, 4000) * env(int(SR * 0.05), 0.0005, curve=6)
    body = sweep(620, 260, d, wave="tri") * np.exp(-t * 9)
    body2 = sweep(930, 390, d) * np.exp(-t * 12) * 0.5
    x = body + body2
    x[: len(hit)] += hit * 1.2
    return norm(x)


def s_slide_up():
    d = 0.7
    t = T(d)
    f = 400 * (2000 / 400) ** (t / d)
    vib = 1 + 0.02 * np.sin(2 * np.pi * 7 * t)
    x = np.sin(2 * np.pi * np.cumsum(f * vib) / SR) + 0.1 * filt(noise(d), 800, 4000)
    return norm(x * env(len(t), 0.02, curve=0.6)) * 0.55


def s_slide_down():
    return s_slide_up()[::-1].copy() * 1.0


def s_click():
    d = 0.05
    x = filt(noise(d), 2000, 9000) * env(int(SR * d), 0.0005, curve=12)
    x2 = np.zeros(int(SR * 0.06))
    return norm(cat(x, x2, x * 0.7))


def s_cool():
    t = T(0.5)
    x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 6) for f in (2093, 2637, 3136))
    sh = filt(noise(0.5), 4000, 12000) * np.exp(-t * 8) * 0.4
    return norm(x * np.minimum(1, t / 0.002) + sh) * 0.6


def s_boing():
    d = 0.45
    t = T(d)
    f = 180 + 260 * np.exp(-t * 6) * (1 + 0.35 * np.sin(2 * np.pi * 22 * t))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    x += 0.4 * np.sin(2 * np.pi * np.cumsum(2 * f) / SR)
    return norm(x * np.exp(-t * 6) * np.minimum(1, t / 0.003)) * 0.8


def s_zip():
    d = 0.25
    return norm(sweep(2200, 500, d, wave="tri") * env(int(SR * d), 0.003, curve=1.2) + 0.2 * filt(noise(d), 3000, 8000) * env(int(SR * d), 0.003, curve=3)) * 0.6


def s_clank():
    d = 0.5
    t = T(d)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in [(523, 1, 8), (1247, 0.7, 10), (1873, 0.5, 14), (2970, 0.3, 18)])
    x += filt(noise(d), 1000, 6000) * np.exp(-t * 60) * 0.8
    return norm(x * np.minimum(1, t / 0.0005)) * 0.8


def s_hop():
    d = 0.12
    return norm(sweep(350, 900, d, wave="sine") * env(int(SR * d), 0.003, curve=1.5)) * 0.6


def s_plop():
    d = 0.18
    t = T(d)
    x = sweep(260, 1100, d, wave="sine") * np.exp(-t * 14) * np.minimum(1, t / 0.002)
    x += 0.3 * filt(noise(d), 800, 3000) * np.exp(-t * 30)
    return norm(x) * 0.85


def s_pipe_rattle():
    d = 1.4
    t = T(d)
    x = np.zeros(len(t))
    for k in range(18):
        st = int(rng.uniform(0, d - 0.08) * SR)
        n = int(0.06 * SR)
        tt = np.arange(n) / SR
        f = rng.uniform(300, 700)
        x[st:st + n] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 50) * rng.uniform(0.4, 1)
    x += filt(noise(d), 100, 400) * 0.25
    return norm(x * env(len(t), 0.05, curve=0.5)) * 0.6


def s_bubbles():
    d = 1.0
    x = np.zeros(int(SR * d))
    for k in range(9):
        st = int(rng.uniform(0, d - 0.08) * SR)
        b = s_plop() * rng.uniform(0.3, 0.8)
        b = b[: len(x) - st]
        x[st:st + len(b)] += b
    return norm(x) * 0.6


def s_alert():
    a = sweep(880, 880, 0.08, wave="sq") * env(int(SR * 0.08), 0.002, curve=0.5)
    b = sweep(1320, 1320, 0.14, wave="sq") * env(int(SR * 0.14), 0.002, curve=1)
    return norm(filt(cat(a, b), hi=4000)) * 0.45


def s_squish():
    d = 0.25
    t = T(d)
    x = filt(noise(d), 200, 1200) * np.exp(-t * 10) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * t))
    x += sweep(300, 160, d) * np.exp(-t * 12) * 0.6
    return norm(x) * 0.7


def s_rumble():
    d = 2.2
    t = T(d)
    x = filt(noise(d), 30, 160, order=3) * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t))
    x += 0.4 * filt(noise(d), 160, 500) * (0.5 + 0.5 * np.sin(2 * np.pi * 11 * t))
    return norm(x * env(len(t), 0.4, curve=0.6))


def s_laugh():
    out = []
    for i in range(5):
        d = 0.11
        t = T(d)
        f = 210 - i * 8
        x = sweep(f * 1.3, f, d, wave="saw")
        x = filt(x, 300, 1800)
        out.append(x * env(len(t), 0.01, curve=1.2))
        out.append(np.zeros(int(SR * 0.05)))
    return norm(cat(*out)) * 0.7


def s_cork_pop():
    d = 0.14
    t = T(d)
    x = filt(noise(0.02), 500, 5000)
    body = sweep(700, 1500, d) * np.exp(-t * 25)
    body[: len(x)] += x * 1.5
    return norm(body) * 0.85


def s_thud():
    d = 0.35
    t = T(d)
    x = np.sin(2 * np.pi * np.cumsum(55 + 90 * np.exp(-t * 20)) / SR) * np.exp(-t * 9)
    x += 0.5 * filt(noise(d), 80, 600) * np.exp(-t * 25)
    return norm(x)


def s_gasp():
    d = 0.35
    t = T(d)
    x = filt(noise(d), 700, 2600) * env(len(t), 0.02, curve=1.5)
    x += 0.4 * sweep(500, 800, d, wave="saw") * env(len(t), 0.02, curve=2)
    return norm(filt(x, hi=3500)) * 0.6


def s_cheer():
    d = 1.4
    x = np.zeros(int(SR * d))
    for k in range(26):
        st = int(rng.uniform(0, d - 0.3) * SR)
        dd = rng.uniform(0.12, 0.28)
        f0 = rng.uniform(700, 1300)
        y = sweep(f0, f0 * rng.uniform(1.2, 1.7), dd, wave="tri") * env(int(SR * dd), 0.01, curve=1)
        y = y[: len(x) - st]
        x[st:st + len(y)] += y * rng.uniform(0.3, 0.8)
    return norm(x * env(len(x), 0.05, curve=0.7)) * 0.6


def s_splash():
    d = 1.6
    t = T(d)
    x = filt(noise(d), 300, 6000) * np.exp(-t * 3.2) * np.minimum(1, t / 0.01)
    x += 1.2 * filt(noise(d), 60, 300) * np.exp(-t * 6)
    drops = np.zeros(len(t))
    for k in range(20):
        st = int(rng.uniform(0.15, 1.2) * SR)
        b = s_plop() * rng.uniform(0.15, 0.45)
        b = b[: len(t) - st]
        drops[st:st + len(b)] += b
    return norm(x + drops)


def s_grumble():
    d = 1.1
    t = T(d)
    f = 95 + 15 * np.sin(2 * np.pi * 3 * t)
    x = sweep(1, 1, d)  # placeholder
    ph = 2 * np.pi * np.cumsum(f) / SR
    saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
    x = filt(saw, 80, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t))
    x += 0.3 * filt(noise(d), 100, 500)
    return norm(x * env(len(t), 0.05, curve=0.6)) * 0.9


def s_zoom():
    d = 0.3
    n = filt(noise(d), 500, 5000)
    t = T(d)
    return norm(n * (t / d) ** 2 * np.minimum(1, (d - t) / 0.02)) * 0.6


def s_steam():
    d = 1.6
    t = T(d)
    x = filt(noise(d), 2500, 10000) * env(len(t), 0.05, curve=0.8)
    w = np.sin(2 * np.pi * np.cumsum(1900 + 300 * np.sin(2 * np.pi * 4 * t)) / SR) * 0.35 * env(len(t), 0.2, curve=1)
    return norm(x + w) * 0.7


def s_balloon():
    d = 0.5
    t = T(d)
    f = 520 + 160 * np.sin(2 * np.pi * 3 * t) + 60 * np.sin(2 * np.pi * 23 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 17 * t) ** 2)
    return norm(filt(x, 300, 3000) * env(len(t), 0.05, curve=1)) * 0.5


def s_shaker():
    d = 0.75
    x = np.zeros(int(SR * d))
    for k in range(14):
        st = int(k * 0.05 * SR)
        n = int(0.04 * SR)
        y = filt(noise(0.04), 3000, 10000) * env(n, 0.002, curve=3)
        x[st:st + n] += y * (0.6 + 0.4 * (k % 2))
    return norm(x) * 0.7


def s_inhale():
    d = 0.28
    t = T(d)
    x = filt(noise(d), 800, 3000) * (t / d) ** 1.5
    x += 0.5 * sweep(300, 520, d, wave="saw") * (t / d) ** 2
    return norm(filt(x, hi=3500) * np.minimum(1, (d - t) / 0.02)) * 0.6


def s_achoo():
    a = s_inhale()[: int(SR * 0.12)] * 0.5
    d = 0.45
    t = T(d)
    burst = filt(noise(d), 500, 5000) * np.exp(-t * 7) * np.minimum(1, t / 0.004)
    vox = sweep(620, 260, d, wave="saw") * np.exp(-t * 6)
    vox = filt(vox, 200, 2500)
    return norm(cat(a, burst + 0.7 * vox)) * 0.95


def s_dig():
    d = 1.6
    x = np.zeros(int(SR * d))
    for k in range(30):
        st = int(rng.uniform(0, d - 0.06) * SR)
        n = int(rng.uniform(0.03, 0.06) * SR)
        y = filt(rng.standard_normal(n), 300, 2500) * env(n, 0.002, curve=2)
        x[st:st + n] += y * rng.uniform(0.4, 1)
    return norm(x * env(len(x), 0.05, curve=0.4)) * 0.6


def s_creak():
    d = 0.6
    t = T(d)
    f = 140 + 60 * (t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sign(np.sin(ph)) * (np.sin(2 * np.pi * 35 * t) > 0)
    return norm(filt(x, 200, 2500) * env(len(t), 0.05, curve=0.6)) * 0.5


def s_splat():
    d = 0.7
    t = T(d)
    x = filt(noise(d), 150, 2500) * np.exp(-t * 7) * np.minimum(1, t / 0.003)
    x += 0.8 * np.sin(2 * np.pi * np.cumsum(90 + 200 * np.exp(-t * 25)) / SR) * np.exp(-t * 10)
    sq = filt(noise(d), 1000, 4000) * np.exp(-((t - 0.15) / 0.08) ** 2) * 0.5
    return norm(x + sq)


def s_munch():
    d = 1.4
    x = np.zeros(int(SR * d))
    for k in range(10):
        st = int((k * 0.13 + rng.uniform(0, 0.03)) * SR)
        n = int(0.07 * SR)
        y = filt(noise(0.07), 600, 3500) * env(n, 0.003, curve=2) + 0.5 * sweep(260, 180, 0.07) * env(n, 0.003, curve=2)
        x[st:st + n] += y[: len(x) - st]
    return norm(x) * 0.6


def s_crash_bush():
    d = 0.8
    t = T(d)
    x = filt(noise(d), 1500, 8000) * np.exp(-t * 6) * (0.6 + 0.4 * np.sin(2 * np.pi * 37 * t) ** 2)
    x += 0.6 * filt(noise(d), 200, 900) * np.exp(-t * 10)
    return norm(x * np.minimum(1, t / 0.003)) * 0.9


def s_splash_small():
    d = 0.6
    t = T(d)
    x = filt(noise(d), 400, 5000) * np.exp(-t * 7) * np.minimum(1, t / 0.005)
    x += 0.6 * filt(noise(d), 80, 400) * np.exp(-t * 12)
    return norm(x) * 0.85


def s_sneak():
    notes = [196, 0, 233, 0, 262, 0, 233, 0, 196, 0, 175, 0, 196, 0, 0, 0]
    out = []
    for f in notes:
        d = 0.13
        tt = T(d)
        if f:
            y = (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 28)
        else:
            y = np.zeros(len(tt))
        out.append(y)
    return norm(cat(*out)) * 0.55


def s_pour():
    d = 0.75
    t = T(d)
    x = np.zeros(len(t))
    for k in range(16):
        st = int(k * 0.045 * SR)
        n = int(0.06 * SR)
        f0 = 380 + 30 * (k % 4)
        y = sweep(f0, f0 * 1.6, 0.06) * env(n, 0.003, curve=2)
        x[st:st + n] += y[: len(x) - st]
    x += 0.3 * filt(noise(d), 600, 3000) * env(len(t), 0.05, curve=0.5)
    return norm(x) * 0.7


def s_spit():
    d = 0.5
    t = T(d)
    x = filt(noise(d), 600, 5000) * np.exp(-t * 6) * np.minimum(1, t / 0.004)
    x += 0.5 * sweep(500, 200, d, wave="saw") * np.exp(-t * 8)
    return norm(filt(x, hi=6000)) * 0.85


def s_drag():
    d = 1.0
    t = T(d)
    x = filt(noise(d), 200, 1500) * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * t) ** 2)
    return norm(x * env(len(t), 0.05, curve=0.5)) * 0.6


def s_umbrella():
    a = s_whoosh()[: int(SR * 0.18)] * 0.7
    d = 0.12
    t = T(d)
    p = filt(noise(d), 800, 6000) * np.exp(-t * 40) + 0.6 * sweep(300, 120, d) * np.exp(-t * 30)
    return norm(cat(a, p))


def s_squeak_slide():
    d = 0.9
    t = T(d)
    f = 1500 - 700 * (t / d) + 120 * np.sin(2 * np.pi * 9 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t) ** 2)
    return norm(filt(x, 600, 4000) * env(len(t), 0.03, curve=0.6)) * 0.5


def s_error_beep():
    a = sweep(420, 420, 0.14, wave="sq") * env(int(SR * 0.14), 0.003, curve=0.6)
    b = sweep(300, 300, 0.22, wave="sq") * env(int(SR * 0.22), 0.003, curve=1.2)
    return norm(filt(cat(a, np.zeros(int(SR * 0.04)), b), hi=3000)) * 0.5


def s_blip():
    d = 0.09
    return norm(sweep(900, 1400, d, wave="sq") * env(int(SR * d), 0.002, curve=1.5)) * 0.35


def s_blip_down():
    out = [sweep(f, f * 0.8, 0.08, wave="sq") * env(int(SR * 0.08), 0.002, curve=1.5) for f in (1200, 900, 600)]
    return norm(filt(cat(*out), hi=4000)) * 0.4


def s_lock_click():
    d = 0.12
    t = T(d)
    x = filt(noise(d), 2000, 8000) * np.exp(-t * 80) + 0.5 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 60)
    return norm(cat(x, np.zeros(int(SR * 0.05)), x * 0.7)) * 0.6


def s_typing():
    d = 0.04
    t = T(d)
    x = filt(noise(d), 1500, 7000) * np.exp(-t * 120)
    return norm(cat(x, np.zeros(int(SR * 0.07)), x * 0.8, np.zeros(int(SR * 0.06)), x * 0.9)) * 0.45


def s_scan():
    d = 0.8
    t = T(d)
    f = 1200 + 300 * np.sin(2 * np.pi * 5 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4 + 0.2 * filt(noise(d), 3000, 8000)
    return norm(x * env(len(t), 0.03, curve=0.4)) * 0.35


def s_sizzle():
    d = 1.0
    t = T(d)
    x = filt(noise(d), 2500, 9000) * (0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 3.3 * t)))
    for k in range(40):
        st = int(rng.uniform(0, d - 0.01) * SR)
        n = int(0.006 * SR)
        x[st:st + n] += rng.uniform(1.5, 3.0) * filt(noise(0.006), 3000, 10000)[:n]
    return norm(x * env(len(t), 0.05, curve=0.7)) * 0.45


def s_flap():
    """pancake flip: airy 'fwup' with a soft flap."""
    d = 0.22
    t = T(d)
    x = filt(noise(d), 500, 2500) * np.sin(np.pi * t / d) ** 2
    x += 0.5 * sweep(180, 420, d) * np.exp(-t * 14)
    return norm(x) * 0.6


def s_pancake():
    """soft 'thwap' of a pancake landing."""
    d = 0.2
    t = T(d)
    x = filt(noise(d), 250, 1800) * np.exp(-t * 28) * np.minimum(1, t / 0.001)
    x += 0.7 * np.sin(2 * np.pi * np.cumsum(140 + 160 * np.exp(-t * 40)) / SR) * np.exp(-t * 22)
    return norm(x) * 0.75


def s_strain():
    """effort grunt-like low wobble (no voice)."""
    d = 0.9
    t = T(d)
    f = 95 + 15 * np.sin(2 * np.pi * 9 * t)
    x = filt(np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 80, 900)
    return norm(x * env(len(t), 0.08, curve=0.8)) * 0.5


def s_wobble():
    """tall stack swaying: rubbery wah."""
    d = 1.2
    t = T(d)
    f = 220 + 90 * np.sin(2 * np.pi * 2.2 * t)
    x = sweep(1, 1, d)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 2.2 * t))
    return norm(filt(x, 150, 1500) * env(len(t), 0.05, curve=0.8)) * 0.45


def s_whirr():
    """vending machine spiral motor: buzzy rising-falling whirr."""
    d = 0.9
    t = T(d)
    f = 110 + 25 * np.sin(np.pi * t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(3 * np.sin(ph)) + 0.4 * np.sin(3 * ph) + 0.15 * filt(noise(d), 800, 3000)
    x *= 0.75 + 0.25 * np.sin(2 * np.pi * 14 * t)
    return norm(filt(x, 70, 2500) * env(len(t), 0.04, curve=0.5)) * 0.45


def s_coin():
    """metallic coin clink."""
    d = 0.5
    t = T(d)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in [(2900, 1, 9), (4300, 0.6, 12), (6100, 0.35, 16), (1900, 0.3, 14)])
    x += 0.4 * filt(noise(d), 4000, 10000) * np.exp(-t * 90)
    return norm(x) * 0.5


def s_tap():
    """knuckle tap on glass."""
    d = 0.08
    t = T(d)
    x = np.sin(2 * np.pi * 1300 * t) * np.exp(-t * 70) + 0.6 * filt(noise(d), 1500, 6000) * np.exp(-t * 120)
    return norm(x) * 0.5


def s_clatter():
    """a few cans/bags tumbling down."""
    d = 0.7
    out = np.zeros(int(SR * d))
    for k in range(7):
        st = int((k * 0.085 + rng.uniform(0, 0.03)) * SR)
        n = int(0.12 * SR)
        tt = np.arange(n) / SR
        f = rng.uniform(500, 1400)
        h = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 35) + 0.7 * filt(noise(0.12), 800, 5000)[:n] * np.exp(-tt * 60)
        out[st:st + n] += h[: len(out) - st] * rng.uniform(0.6, 1.0)
    return norm(out) * 0.7


def s_vacuum():
    """robot vacuum hum (whiny motor + air)."""
    d = 1.6
    t = T(d)
    f = 520 + 30 * np.sin(2 * np.pi * 3 * t)
    x = 0.5 * sweep(1, 1, d) * 0 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35 + 0.6 * filt(noise(d), 1500, 6000)
    return norm(x * env(len(t), 0.15, curve=0.6)) * 0.35


def s_suck():
    """quick suction 'shloop'."""
    d = 0.22
    t = T(d)
    x = filt(noise(d), 800, 5000) * np.sin(np.pi * t / d) + 0.7 * sweep(300, 1400, d) * env(len(t), 0.01, curve=1.2)
    return norm(x) * 0.55


def s_robot_beep():
    """happy little robot chirp: 3 rising notes."""
    out = [sweep(f, f * 1.05, 0.07, wave="sq") * env(int(SR * 0.07), 0.002, curve=1.2) for f in (880, 1175, 1568)]
    gap = np.zeros(int(SR * 0.025))
    return norm(filt(cat(out[0], gap, out[1], gap, out[2]), hi=5000)) * 0.4


def s_twang():
    """plucked rubber band / stretched wishbone: low wobbly decaying tone."""
    d = 0.7
    t = T(d)
    f = 150 * (1 + 0.5 * np.exp(-t * 18)) * (1 + 0.04 * np.sin(2 * np.pi * 11 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (2 * ((ph / (2 * np.pi)) % 1) - 1) * 0.6 + np.sin(ph * 2) * 0.4
    x = filt(x, hi=1800) * env(len(t), 0.002, curve=2.2)
    return norm(x) * 0.8


def s_snap():
    """dry bone crack: sharp noise burst + low knock."""
    d = 0.32
    n = filt(noise(d), lo=1500) * env(int(SR * d), 0.0008, curve=14)
    k = sweep(220, 70, d) * env(int(SR * d), 0.001, curve=6)
    c = filt(noise(0.05), lo=3000) * env(int(SR * 0.05), 0.0005, curve=4)
    c = np.pad(c, (int(SR * 0.03), len(n) - len(c) - int(SR * 0.03)))
    return norm(n * 0.9 + k * 0.7 + c * 0.6) * 0.95


def s_stretch():
    """rubbery creak while something stretches."""
    d = 0.8
    t = T(d)
    f = 90 + 70 * t / d
    ph = 2 * np.pi * np.cumsum(f) / SR
    am = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 9 * t))
    x = filt((2 * ((ph / (2 * np.pi)) % 1) - 1), 120, 1400) * am * env(len(t), 0.05, curve=1.0)
    return norm(x) * 0.6


def s_alarm_ring():
    """old bell alarm clock ringing (1.2 s, hammer ~22 Hz)."""
    d = 1.2
    t = T(d)
    x = sum(a * np.sin(2 * np.pi * f * t) for f, a in [(2100, 1), (2630, 0.6), (4200, 0.3), (5300, 0.2)])
    ham = (np.sin(2 * np.pi * 22 * t) > 0).astype(float)
    ham = filt(ham, hi=200)
    x = x * (0.35 + 0.65 * np.abs(ham)) + 0.15 * filt(noise(d), 3000, 8000)
    return norm(x * env(len(t), 0.005, curve=0.4)) * 0.7


def s_honk():
    """air horn blast."""
    d = 0.9
    t = T(d)
    x = sum(np.tanh(3 * np.sin(2 * np.pi * f * t)) for f in (415, 523, 622))
    x = filt(x, 200, 5000) * env(len(t), 0.01, curve=0.6)
    return norm(x) * 0.85


def s_gong():
    """soft gong 'dong'."""
    d = 2.0
    t = T(d)
    x = sum(a * np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 3 * t)) for f, a in [(110, 1), (167, 0.6), (233, 0.4), (391, 0.25)])
    return norm(x * np.exp(-t * 1.6) * np.minimum(1, t / 0.01)) * 0.8


def s_snore():
    """one snore: rough inhale + whistle exhale."""
    d1, d2 = 0.6, 0.5
    a = filt(noise(d1), 80, 600) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 28 * T(d1)))) * env(int(SR * d1), 0.2, curve=1.2)
    b = 0.5 * sweep(900, 1300, d2, wave="sine") * env(int(SR * d2), 0.05, curve=1.5) + 0.2 * filt(noise(d2), 1500, 4000) * env(int(SR * d2), 0.05, curve=2)
    return norm(cat(a, b)) * 0.55


def s_chicken():
    """rubber chicken squawk."""
    d = 0.45
    t = T(d)
    f = 700 + 500 * np.sin(np.pi * t / d) + 60 * np.sin(2 * np.pi * 30 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(2.5 * np.sin(ph)) + 0.3 * filt(noise(d), 1500, 5000)
    return norm(filt(x, 300, 6000) * env(len(t), 0.02, curve=0.8)) * 0.75


def s_seat_clack():
    """spring-loaded cinema seat snapping up: short creak + hard wooden clack + rattle."""
    d = 0.32
    t = T(d)
    cr = filt(noise(0.06), 900, 3000) * np.sin(2 * np.pi * 34 * T(0.06)) ** 2
    hit = np.sin(2 * np.pi * np.cumsum(420 * np.exp(-t * 30) + 160) / SR) * np.exp(-t * 28)
    hit += 0.8 * filt(noise(d), 1200, 7000) * np.exp(-t * 70)
    rat = 0.25 * filt(noise(d), 2500, 8000) * np.exp(-t * 14) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 26 * t)))
    return norm(cat(cr * 0.5, hit + rat))


def s_popcorn():
    """a shower of popcorn puffs: light dry patter."""
    d = 0.9
    out = np.zeros(int(SR * d))
    for k in range(22):
        st = int(rng.uniform(0, d - 0.05) * SR)
        n = int(0.025 * SR)
        y = filt(noise(0.025), 1800, 9000) * env(n, 0.0008, curve=6) * rng.uniform(0.3, 1.0)
        out[st:st + n] += y[: len(out) - st]
    return norm(out * env(len(out), 0.02, curve=1.2)) * 0.7


def s_rain():
    """3 s of steady rain: soft hiss + random droplet ticks (layer back to back for a bed)."""
    d = 3.0
    t = T(d)
    x = 0.5 * filt(noise(d), 1200, 9000) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.7 * t))
    x += 0.25 * filt(noise(d), 200, 900)
    n = int(0.012 * SR)
    for k in range(160):
        st = int(rng.uniform(0, d - 0.02) * SR)
        f = rng.uniform(1800, 4200)
        y = np.sin(2 * np.pi * f * np.arange(n) / SR) * env(n, 0.0005, curve=5) * rng.uniform(0.1, 0.35)
        x[st:st + n] += y
    e = np.minimum(1, np.minimum(t / 0.05, (d - t) / 0.05))
    return norm(x * e) * 0.6


def s_wind():
    """a gust of wind: swelling band-passed whoosh with a whistle."""
    d = 1.4
    t = T(d)
    sw = np.sin(np.pi * t / d) ** 1.5
    x = filt(noise(d), 300, 2500) * sw
    x += 0.25 * sweep(700, 1100, d, kind="lin") * sw * (0.6 + 0.4 * np.sin(2 * np.pi * 5 * t))
    return norm(x) * 0.8


def s_bus_horn():
    """big low two-note bus horn."""
    d = 0.7
    t = T(d)
    x = sum(np.tanh(2.5 * np.sin(2 * np.pi * f * t)) for f in (196, 247))
    x = filt(x, 120, 3000) * env(len(t), 0.02, curve=0.4)
    return norm(x) * 0.8


def s_engine():
    """bus driving past: low diesel rumble swelling then fading, slight pitch drop."""
    d = 2.6
    t = T(d)
    f = 55 - 12 * (t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(2 * np.sin(ph)) + 0.5 * np.tanh(2 * np.sin(2 * ph))
    x = filt(x, 40, 900) + 0.35 * filt(noise(d), 80, 600)
    sw = np.exp(-((t - 1.0) / 0.7) ** 2)
    return norm(x * sw) * 0.85


def s_wave():
    """huge water crash: low boom + roaring noise + dripping tail."""
    d = 2.2
    t = T(d)
    x = 1.2 * filt(noise(d), 40, 260) * np.exp(-t * 3.0) * np.minimum(1, t / 0.03)
    x += filt(noise(d), 300, 7000) * np.exp(-t * 2.2) * np.minimum(1, t / 0.06)
    drops = np.zeros(len(t))
    for k in range(30):
        st = int(rng.uniform(0.3, 1.9) * SR)
        b = s_plop() * rng.uniform(0.1, 0.4)
        b = b[: len(t) - st]
        drops[st:st + len(b)] += b
    return norm(x + drops)


def s_stream():
    """water gushing off an umbrella edge onto someone (1.1 s)."""
    d = 1.1
    t = T(d)
    x = filt(noise(d), 500, 4500) * (0.75 + 0.25 * np.sin(2 * np.pi * 17 * t))
    x += 0.4 * filt(noise(d), 120, 400)
    return norm(x * env(len(t), 0.04, curve=0.5)) * 0.75


def s_tweet():
    """small bird chirp (2 quick upward whistles)."""
    out = []
    for f0 in (2600, 3100):
        d = 0.09
        out.append(sweep(f0, f0 * 1.5, d) * env(int(SR * d), 0.005, curve=1.5))
        out.append(np.zeros(int(SR * 0.05)))
    return norm(cat(*out)) * 0.5


def s_keys():
    """keyring jingle (several small metallic clinks)."""
    d = 0.45
    out = np.zeros(int(SR * d))
    for k, (st, f) in enumerate([(0.0, 3300), (0.05, 4100), (0.11, 2800), (0.18, 3700), (0.27, 4500)]):
        dd = 0.18
        t = T(dd)
        x = sum(a * np.sin(2 * np.pi * f * m * t) for m, a in [(1, 1), (1.51, 0.5), (2.3, 0.25)]) * np.exp(-t * 28)
        i = int(st * SR)
        out[i:i + len(x)] += x[: len(out) - i] * (1 - 0.12 * k)
    out += 0.15 * filt(noise(d), 5000, 12000) * np.exp(-T(d) * 20)
    return norm(out) * 0.5


def s_tink():
    """single tiny metal tink (keys hitting shaft wall)."""
    d = 0.35
    t = T(d)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in [(3600, 1, 14), (5400, 0.5, 20), (7900, 0.25, 30)])
    return norm(x) * 0.45


def s_lift_door():
    """elevator door slide: soft mechanical rumble with a clunk at the end (0.55 s)."""
    d = 0.55
    t = T(d)
    x = filt(noise(d), 150, 900) * (0.6 + 0.4 * np.sin(np.pi * t / d))
    x += 0.4 * np.sin(2 * np.pi * np.cumsum(90 + 30 * t / d) / SR)
    x *= env(len(t), 0.05, curve=0.6)
    tail = int(0.47 * SR)
    k = T(d - 0.47)
    x[tail:] += 0.9 * np.sin(2 * np.pi * 140 * k) * np.exp(-k * 40)
    return norm(x) * 0.6


def s_lift_hum():
    """elevator motor hum while travelling (1.0 s)."""
    d = 1.0
    t = T(d)
    f = 70 + 40 * np.minimum(1, t / 0.3)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.2 * filt(noise(d), 200, 1200)
    x *= np.minimum(1, t / 0.1) * np.minimum(1, (d - t) / 0.2)
    return norm(filt(x, 50, 1800)) * 0.4


def s_deflate():
    """balloon letting air out (raspberry whistle, 0.8 s)."""
    d = 0.8
    t = T(d)
    f = 700 - 450 * t / d + 120 * np.sin(2 * np.pi * 9 * t)
    x = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.6 + 0.4 * np.sin(2 * np.pi * 37 * t))
    x += 0.3 * filt(noise(d), 1000, 5000)
    return norm(filt(x, 200, 6000) * env(len(t), 0.02, curve=0.7)) * 0.55


def s_pant():
    """quick tired panting (4 breaths, 0.9 s)."""
    d = 0.9
    out = np.zeros(int(SR * d))
    for k in range(4):
        dd = 0.13
        t = T(dd)
        x = filt(noise(dd), 600 + 300 * (k % 2), 3000) * np.sin(np.pi * t / dd) ** 2
        i = int(k * 0.22 * SR)
        out[i:i + len(x)] += x[: len(out) - i]
    return norm(out) * 0.45


def s_surf():
    """gentle beach wave washing in and out (2.8 s ambience)."""
    d = 2.8
    t = T(d)
    sw = np.sin(np.pi * np.minimum(1, t / 1.1)) ** 2 * np.exp(-np.maximum(0, t - 1.1) * 1.4)
    x = filt(noise(d), 200, 3500) * sw + 0.5 * filt(noise(d), 60, 300) * sw
    x *= np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.5)
    return norm(x) * 0.5


def s_ffwd():
    """cartoon time-lapse fast-forward: chirpy rising warble (1.5 s)."""
    d = 1.5
    t = T(d)
    f = 500 * (2.2 ** (t / d)) * (1 + 0.18 * np.sign(np.sin(2 * np.pi * 16 * t)))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = 0.6 * np.tanh(2 * np.sin(ph)) + 0.25 * filt(noise(d), 2000, 7000) * (0.5 + 0.5 * np.sin(2 * np.pi * 16 * t))
    x *= np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.15)
    return norm(filt(x, 200, 8000)) * 0.4


def s_coconut():
    """hollow coconut knock on a head: woody 'tok' with resonance."""
    d = 0.4
    t = T(d)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in [(420, 1, 22), (980, 0.55, 30), (1650, 0.3, 45)])
    x += 0.5 * filt(noise(d), 1200, 5000) * np.exp(-t * 160)
    return norm(x) * 0.85


def s_crab():
    """tiny pincer clicks (3 quick snips)."""
    d = 0.35
    out = np.zeros(int(SR * d))
    for k in range(3):
        n = int(0.03 * SR)
        tt = np.arange(n) / SR
        h = np.sin(2 * np.pi * 3200 * tt) * np.exp(-tt * 260) + 0.6 * filt(noise(0.03), 3000, 9000)[:n] * np.exp(-tt * 300)
        i = int(k * 0.1 * SR)
        out[i:i + n] += h[: len(out) - i]
    return norm(out) * 0.4


def s_rustle():
    """palm fronds rustling/whipping (0.6 s)."""
    d = 0.6
    t = T(d)
    x = filt(noise(d), 1500, 9000) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 13 * t))) * env(len(t), 0.02, curve=1.5)
    return norm(x) * 0.55


def s_crunch():
    """loud crisp celery crunch: sharp noisy snap + a few crackly fragments."""
    d = 0.45
    t = T(d)
    x = filt(noise(d), 1800, 9000) * np.exp(-t * 30) * np.minimum(1, t / 0.001)
    for k in range(5):
        st = int((0.04 + k * 0.05 + rng.uniform(0, 0.02)) * SR)
        n = int(0.025 * SR)
        y = filt(noise(0.025), 2500, 10000)[:n] * np.exp(-np.arange(n) / SR * 200)
        x[st:st + n] += 0.6 * y[: len(x) - st]
    x += 0.5 * sweep(300, 120, d) * np.exp(-t * 25)
    return norm(x) * 0.9


def s_fridge_hum():
    """small fridge compressor hum (1.2 s): low buzzy 50 Hz-ish drone."""
    d = 1.2
    t = T(d)
    x = sweep(58, 58, d, wave="saw") * 0.5 + 0.3 * np.sin(2 * np.pi * 116 * t)
    x = filt(x, hi=600) * env(len(t), 0.15, curve=0.6)
    return norm(x) * 0.35


def s_shine():
    """fridge light / treasure glow: airy shimmering rise (0.9 s)."""
    d = 0.9
    t = T(d)
    x = np.zeros(len(t))
    for k, f in enumerate((1320, 1760, 2090, 2640, 3520)):
        st = k * 0.09
        e = np.clip((t - st) / 0.01, 0, 1) * np.exp(-np.clip(t - st, 0, None) * 5)
        x += np.sin(2 * np.pi * f * t) * e
    x += 0.25 * filt(noise(d), 4000, 12000) * env(len(t), 0.2, curve=1.5)
    return norm(x) * 0.5


def s_can():
    """empty tin can clink."""
    d = 0.3
    t = T(d)
    x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * dk) for f, dk in ((1850, 18), (2730, 25), (4100, 35)))
    x += 0.5 * filt(noise(d), 3000, 9000) * np.exp(-t * 120)
    return norm(x) * 0.6


def s_cabin_hum():
    """airplane cabin: steady jet-engine air roar, 2.4 s with soft edges (overlap copies every ~2 s)."""
    d = 2.4
    t = T(d)
    x = filt(noise(d), 60, 700) + 0.25 * filt(noise(d), 700, 2200)
    x += 0.15 * np.sin(2 * np.pi * 118 * t) + 0.08 * np.sin(2 * np.pi * 236 * t)
    e = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)
    return norm(x * e) * 0.35


def s_plane_chime():
    """cabin PA chime: soft two-tone 'bing-bong'."""
    def tone(f, d):
        t = T(d)
        y = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t) + 0.1 * np.sin(2 * np.pi * 3 * f * t)
        return y * np.exp(-t * 3.2) * np.minimum(1, t / 0.004)
    a = tone(1175, 1.2)
    b = tone(880, 1.4)
    x = np.zeros(int(SR * 1.9))
    x[:len(a)] += a
    st = int(0.42 * SR)
    x[st:st + len(b)] += b[: len(x) - st]
    return norm(x) * 0.75


def s_buckle():
    """seatbelt buckle unlatching: metallic double click + strap slither."""
    d = 0.35
    t = T(d)
    c1 = filt(noise(0.02), 2500, 9000) * env(int(0.02 * SR), 0.001, curve=2)
    ring = sum(np.sin(2 * np.pi * f * T(0.12)) * np.exp(-T(0.12) * 40) for f in (2900, 4300))
    x = np.zeros(len(t))
    x[:len(c1)] += c1
    st = int(0.06 * SR)
    x[st:st + len(ring)] += ring * 0.6
    sl = filt(noise(0.15), 1500, 6000) * env(int(0.15 * SR), 0.02, curve=1.5) * 0.3
    st = int(0.18 * SR)
    x[st:st + len(sl)] += sl
    return norm(x) * 0.7


def s_sneeze_build():
    """'ah... ah...' wordless pre-sneeze: two rising breathy hums."""
    out = []
    for k, (f0, f1, d) in enumerate([(240, 330, 0.32), (300, 470, 0.42)]):
        t = T(d)
        v = filt(sweep(f0, f1, d, wave="saw"), 250, 2200) * (t / d) ** 0.6
        br = filt(noise(d), 900, 3500) * (t / d) ** 1.4 * 0.6
        x = (v + br) * np.minimum(1, (d - t) / 0.03)
        out.append(x)
        out.append(np.zeros(int(SR * 0.08)))
    return norm(cat(*out)) * 0.55


def s_mff():
    """muffled sneeze behind a hand: low 'mfff' thump + cheek puff."""
    d = 0.4
    t = T(d)
    burst = filt(noise(d), 120, 700) * np.exp(-t * 9) * np.minimum(1, t / 0.006)
    thump = np.sin(2 * np.pi * np.cumsum(140 * np.exp(-t * 6) + 60) / SR) * np.exp(-t * 10)
    vox = filt(sweep(300, 160, d, wave="saw"), 100, 600) * np.exp(-t * 8) * 0.6
    return norm(burst + thump + vox) * 0.85


def s_big_achoo():
    """the huge final sneeze: long inhale tail + roaring blast + rumble."""
    a = s_inhale() * 0.5
    d = 1.1
    t = T(d)
    burst = filt(noise(d), 300, 6000) * np.exp(-t * 3.2) * np.minimum(1, t / 0.004)
    vox = filt(sweep(700, 180, d, wave="saw"), 150, 2600) * np.exp(-t * 3.5)
    rum = filt(noise(d), 30, 200) * np.exp(-t * 2.5) * 1.6
    return norm(cat(a, burst + 0.8 * vox + rum)) * 1.0


def s_book_thud():
    """hardcover book landing: papery slap + low knock."""
    d = 0.18
    t = T(d)
    slap = filt(noise(d), 400, 3000) * np.exp(-t * 55)
    knock = np.sin(2 * np.pi * np.cumsum(220 * np.exp(-t * 18) + 90) / SR) * np.exp(-t * 26)
    return norm(slap + knock) * 0.75


def s_flutter():
    """pages fluttering (fast rustly flaps)."""
    d = 0.6
    t = T(d)
    am = 0.5 + 0.5 * np.sin(2 * np.pi * 24 * t) ** 2
    x = filt(noise(d), 1500, 7000) * am * np.sin(np.pi * t / d)
    return norm(x) * 0.5


def s_tick():
    """quiet library clock tick-tock."""
    d = 0.55
    x = np.zeros(int(SR * d))
    for k, f in enumerate((2600, 2100)):
        tt = T(0.04)
        h = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 160) + 0.4 * filt(noise(0.04), 2000, 8000) * np.exp(-tt * 200)
        st = int(k * 0.5 * SR)
        x[st:st + len(h)] += h[: len(x) - st]
    return norm(x) * 0.4


def s_poof():
    """soft dust puff."""
    d = 0.35
    t = T(d)
    x = filt(noise(d), 300, 2000) * np.exp(-t * 9) * np.minimum(1, t / 0.01)
    return norm(x) * 0.5


def s_buzz():
    """mosquito whine (1.2 s, wobbling pitch)."""
    d = 1.2
    t = T(d)
    f = 620 + 60 * np.sin(2 * np.pi * 3.3 * t) + 25 * np.sin(2 * np.pi * 11 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(3 * np.sin(ph)) + 0.35 * np.sin(2 * ph)
    am = 0.6 + 0.4 * np.sin(2 * np.pi * 5 * t)
    x = filt(x, 400, 5000) * am * np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.15)
    return norm(x) * 0.45


def s_slap():
    """sharp cartoon slap."""
    d = 0.22
    t = T(d)
    x = filt(noise(d), 900, 7000) * np.exp(-t * 45) + 0.6 * np.sin(2 * np.pi * 180 * t) * np.exp(-t * 30)
    return norm(x) * 0.95


def s_crackle():
    """campfire crackle bed (2 s)."""
    d = 2.0
    x = 0.25 * filt(noise(d), 80, 600) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * T(d)))
    r = np.random.default_rng(11)
    for _ in range(26):
        st = int(r.uniform(0, d - 0.03) * SR)
        tt = T(r.uniform(0.004, 0.02))
        nz = filt(rng.standard_normal(len(tt)), 1500, 8000)
        x[st:st + len(tt)] += r.uniform(0.4, 1.0) * nz * np.exp(-tt * 300)
    return norm(x) * 0.5


def s_blow():
    """puffed-cheek blowing."""
    d = 0.5
    t = T(d)
    x = filt(noise(d), 500, 3000) * np.sin(np.pi * t / d) ** 0.6
    return norm(x) * 0.6


def s_washer():
    """washing machine churn (1.5 s)."""
    d = 1.5
    t = T(d)
    x = filt(noise(d), 120, 900) * (0.55 + 0.45 * np.sin(2 * np.pi * 1.6 * t) ** 2)
    x += 0.5 * np.sin(2 * np.pi * 55 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 1.6 * t))
    return norm(x * np.minimum(1, t / 0.1) * np.minimum(1, (d - t) / 0.1)) * 0.55


def s_spin_up():
    """motor winding up."""
    d = 0.9
    x = sweep(120, 900, d, wave="saw") * 0.5 + 0.4 * filt(noise(d), 300, 3000)
    return norm(filt(x, 80, 4000) * env(int(SR * d), 0.05, curve=0.8)) * 0.7


def s_dial():
    """ratchet dial clicks."""
    d = 0.35
    x = np.zeros(int(SR * d))
    for k in range(6):
        tt = T(0.02)
        st = int(k * 0.055 * SR)
        h = filt(noise(0.02), 2000, 9000) * np.exp(-tt * 260)
        x[st:st + len(h)] += h[: len(x) - st]
    return norm(x) * 0.6


def s_rip():
    """cardboard / paper tearing: crackly noise with jittery amplitude (0.45 s)."""
    d = 0.45
    n = int(SR * d)
    x = filt(noise(d), 700, 7000)
    jit = np.repeat(rng.uniform(0.2, 1.0, n // 300 + 1), 300)[:n]
    e = np.minimum(1, np.arange(n) / (0.03 * SR)) * (1 - np.arange(n) / n) ** 0.6
    return norm(x * jit * e) * 0.8


def s_cart_rattle():
    """shopping cart rolling fast: rattly wire clatter + wheel rumble (0.8 s)."""
    d = 0.8
    n = int(SR * d)
    tt = np.arange(n) / SR
    rattle = filt(noise(d), 2000, 7000) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 23 * tt)))
    rumble = filt(noise(d), 60, 300) * 1.5
    e = np.minimum(1, tt / 0.05) * np.minimum(1, (d - tt) / 0.2)
    return norm((rattle * 0.6 + rumble) * e) * 0.7


def s_metal_crash():
    """cart crashing into a display: metallic clangs + clatter tail (1.0 s)."""
    d = 1.0
    out = np.zeros(int(SR * d))
    for k in range(9):
        st = int((k * 0.07 + rng.uniform(0, 0.04)) * SR)
        m = int(0.3 * SR)
        tt = np.arange(m) / SR
        f = rng.uniform(300, 1800)
        h = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * (12 + 4 * k))
        h += 0.8 * filt(noise(0.3), 1000, 8000)[:m] * np.exp(-tt * 40)
        out[st:st + m] += h[: len(out) - st] * (1.0 if k == 0 else rng.uniform(0.4, 0.8))
    boom = filt(noise(0.25), 40, 200) * np.exp(-T(0.25) * 14) * 3
    out[: len(boom)] += boom
    return norm(out) * 0.85


def s_tube():
    """hollow cardboard tube 'tok' on a head."""
    d = 0.25
    tt = T(d)
    x = np.sin(2 * np.pi * 420 * tt) * np.exp(-tt * 30) + 0.6 * np.sin(2 * np.pi * 630 * tt) * np.exp(-tt * 45)
    x += 0.4 * filt(noise(d), 800, 3000) * np.exp(-tt * 80)
    return norm(x) * 0.7


def s_clack():
    """wooden chopsticks clacking together: bright dry double click."""
    d = 0.12
    out = np.zeros(int(SR * d))
    for st_t, f in ((0.0, 2400), (0.035, 2900)):
        tt = T(0.05)
        h = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 140) + 0.5 * filt(noise(0.05), 2500, 9000) * np.exp(-tt * 200)
        st = int(st_t * SR)
        out[st:st + len(h)] += h[: len(out) - st]
    return norm(out) * 0.7


def s_purr():
    """cat purring: low rumbly amplitude-modulated noise (1.2 s)."""
    d = 1.2
    tt = T(d)
    x = filt(noise(d), 40, 260) * (0.55 + 0.45 * np.sin(2 * np.pi * 24 * tt)) * (0.7 + 0.3 * np.sin(2 * np.pi * 1.6 * tt))
    e = np.minimum(1, tt / 0.1) * np.minimum(1, (d - tt) / 0.2)
    return norm(x * e) * 0.6


def s_plate_spin():
    """a plate spinning down on a counter: accelerating ceramic rattle (1.0 s)."""
    d = 1.0
    out = np.zeros(int(SR * d))
    tk = 0.0
    gap = 0.12
    while tk < d - 0.05:
        tt = T(0.04)
        h = np.sin(2 * np.pi * 3100 * tt) * np.exp(-tt * 160) + 0.4 * filt(noise(0.04), 3000, 9000) * np.exp(-tt * 220)
        st = int(tk * SR)
        out[st:st + len(h)] += h[: len(out) - st] * (0.4 + 0.6 * tk / d)
        tk += gap
        gap = max(0.018, gap * 0.82)
    return norm(out) * 0.6


def s_belt():
    """sushi conveyor hum (2 s, loopable bed)."""
    d = 2.0
    tt = T(d)
    x = 0.5 * np.sin(2 * np.pi * 95 * tt) + 0.3 * np.sin(2 * np.pi * 190 * tt) + 0.4 * filt(noise(d), 100, 600)
    x *= 0.8 + 0.2 * np.sin(2 * np.pi * 3 * tt)
    e = np.minimum(1, tt / 0.2) * np.minimum(1, (d - tt) / 0.2)
    return norm(x * e) * 0.3


def s_zap():
    """short electric zap / spark crackle (plug going in, energy blip)."""
    d = 0.22
    tt = T(d)
    buzz = np.sign(np.sin(2 * np.pi * 120 * tt)) * 0.4 + filt(noise(d), 1500, 7000)
    gate = (rng.random(len(tt)) > 0.55).astype(float)
    gate = filt(gate, hi=400)
    x = buzz * (0.4 + gate) * np.exp(-tt * 14)
    return norm(x) * 0.55


def s_power_off():
    """phone dying: descending sine 'pwoo' + tiny click at the end."""
    a = sweep(900, 110, 0.55, wave="tri") * env(int(SR * 0.55), 0.005, curve=0.8)
    c = filt(noise(0.03), 2000, 8000) * np.exp(-T(0.03) * 120)
    return norm(cat(a, np.zeros(int(SR * 0.04)), c * 0.6)) * 0.6


def s_shutter():
    """phone camera shutter: two quick clicks with a soft swish."""
    k = filt(noise(0.025), 1500, 9000) * np.exp(-T(0.025) * 160)
    sw = filt(noise(0.06), 800, 4000) * env(int(SR * 0.06), 0.01, curve=2)
    return norm(cat(k, sw * 0.4, k * 0.8)) * 0.7


def s_charge_ok():
    """'charging connected' chime: two quick rising soft notes."""
    out = []
    for f in (880, 1320):
        d = 0.12
        out.append((np.sin(2 * np.pi * f * T(d)) + 0.3 * np.sin(4 * np.pi * f * T(d))) * env(int(SR * d), 0.004, curve=2))
    return norm(cat(*out)) * 0.45


def s_beep():
    """thermostat button beep: short clean square-ish tone."""
    d = 0.07
    x = np.tanh(2.5 * np.sin(2 * np.pi * 1900 * T(d))) * env(int(SR * d), 0.002, curve=1.5)
    return norm(filt(x, 300, 6000)) * 0.4


def s_chatter():
    """teeth chattering from cold: fast irregular tiny clicks (0.9 s)."""
    d = 0.9
    x = np.zeros(int(SR * d))
    r = np.random.default_rng(21)
    tt = 0.0
    while tt < d - 0.03:
        st = int(tt * SR)
        k = filt(r.standard_normal(int(SR * 0.012)), 1800, 6000) * np.exp(-T(0.012) * 400)
        x[st:st + len(k)] += k * r.uniform(0.6, 1.0)
        tt += r.uniform(0.035, 0.055)
    return norm(x) * 0.5


def s_freeze():
    """things freezing over: rising glassy shimmer + crystalline crackle (0.9 s)."""
    d = 0.9
    t = T(d)
    sh = sum(a * np.sin(2 * np.pi * f * t * (1 + 0.6 * t / d)) for f, a in [(1800, 0.5), (2700, 0.35), (4100, 0.2)])
    sh *= np.minimum(1, t / 0.25) * (1 - t / d) ** 1.2
    cr = np.zeros(len(t))
    r = np.random.default_rng(5)
    for _ in range(30):
        st = int(r.uniform(0, d - 0.02) * SR)
        k = filt(r.standard_normal(int(SR * 0.008)), 3000, 9000) * np.exp(-T(0.008) * 500)
        cr[st:st + len(k)] += k * r.uniform(0.3, 1.0)
    return norm(sh * 0.6 + cr) * 0.6


def s_ice_shatter():
    """ice block cracking and shattering: crack + tinkly shards."""
    c = filt(noise(0.12), lo=1200) * env(int(SR * 0.12), 0.0006, curve=10)
    d = 0.7
    t = T(d)
    tk = np.zeros(len(t))
    r = np.random.default_rng(8)
    for _ in range(14):
        st = int(r.uniform(0.02, 0.5) * SR)
        f = r.uniform(2500, 6500)
        tt = T(0.15)
        k = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 30)
        tk[st:st + len(k)] += k[: len(tk) - st] * r.uniform(0.3, 0.8)
    return norm(np.concatenate([c, np.zeros(len(t) - len(c))]) + tk * 0.5) * 0.8


def s_ac_hum():
    """air conditioner running: airy fan hiss + low motor hum (2 s, loopable bed)."""
    d = 2.0
    t = T(d)
    x = 0.6 * filt(noise(d), 200, 1800) + 0.35 * np.sin(2 * np.pi * 100 * t) + 0.15 * np.sin(2 * np.pi * 200 * t)
    e = np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.15)
    return norm(x * e) * 0.35


def s_blast():
    """huge cold air blast: big low whoomp + roaring noise burst."""
    d = 1.3
    t = T(d)
    lo = sweep(90, 35, d) * np.exp(-t * 3)
    nz = filt(noise(d), 150, 3000) * np.minimum(1, t / 0.02) * np.exp(-t * 2.2)
    return norm(lo * 0.9 + nz) * 0.95


def s_drip():
    """single water drip 'plink'."""
    d = 0.25
    x = sweep(900, 1700, d) * np.exp(-T(d) * 22)
    return norm(x) * 0.45


def s_treadmill():
    """treadmill motor + belt whine (1 s, loopable bed; repitch for speed)."""
    d = 1.0
    t = T(d)
    x = (0.45 * np.sin(2 * np.pi * 180 * t) + 0.25 * np.sin(2 * np.pi * 360 * t) + 0.12 * np.sin(2 * np.pi * 540 * t)
         + 0.35 * filt(noise(d), 300, 2500))
    x *= 0.85 + 0.15 * np.sin(2 * np.pi * 8 * t)
    e = np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.08)
    return norm(x * e) * 0.28


def s_footfall():
    """soft rubbery 'thup' of a bounce on a treadmill belt."""
    d = 0.09
    t = T(d)
    x = np.sin(2 * np.pi * sweep_f(140, 70, t, d)) * np.exp(-t * 45) + 0.3 * filt(noise(d), 200, 1200) * np.exp(-t * 70)
    return norm(x) * 0.5


def s_squawk():
    """seagull squawk: harsh nasal 'kyaa' (sawtooth + vibrato + noisy band)."""
    d = 0.32
    t = T(d)
    f = 1100 + 500 * np.sin(np.pi * t / d) - 300 * t / d
    f = f * (1 + 0.04 * np.sin(2 * np.pi * 38 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (2 * ((ph / (2 * np.pi)) % 1) - 1) * 0.7 + 0.3 * np.sin(2 * ph)
    x = filt(x, 700, 4500) + 0.25 * filt(noise(d), 1500, 4000)
    return norm(x * env(len(t), 0.015, curve=1.2)) * 0.6


def s_gull_laugh():
    """mocking gull cackle: 4 short squawks, falling pitch."""
    out = []
    base = s_squawk()
    for k, p in enumerate((1.25, 1.15, 1.05, 0.95)):
        n = int(len(base) / p)
        y = np.interp(np.arange(n) * p, np.arange(len(base)), base)[: int(SR * 0.13)]
        y = y * np.linspace(1, 0.3, len(y))
        out.append(y)
        out.append(np.zeros(int(SR * 0.04)))
    return norm(cat(*out)) * 0.6


def s_big_squawk():
    """giant baby bird SQUAAAWK: low, loud, long, with roaring wind."""
    d = 1.1
    t = T(d)
    f = 330 + 160 * np.sin(np.pi * np.minimum(1, t / 0.5)) - 60 * t
    f = f * (1 + 0.05 * np.sin(2 * np.pi * 22 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (2 * ((ph / (2 * np.pi)) % 1) - 1) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
    x = filt(x, 150, 3800) + 0.5 * filt(noise(d), 200, 2500)
    x = np.tanh(2.5 * x)
    return norm(x * env(len(t), 0.03, curve=0.7)) * 0.95


def s_wingflap():
    """quick feathery wing flaps (3)."""
    out = []
    for k in range(3):
        d = 0.08
        tt = T(d)
        out.append(filt(noise(d), 300, 2200) * np.sin(np.pi * tt / d) ** 2)
        out.append(np.zeros(int(SR * 0.035)))
    return norm(cat(*out)) * 0.55


def s_burp():
    """big cartoon burp."""
    d = 0.6
    t = T(d)
    f = 95 + 25 * np.sin(2 * np.pi * 3 * t) - 30 * t
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (2 * ((ph / (2 * np.pi)) % 1) - 1) * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * t))
    x = filt(x, 60, 1400) + 0.2 * filt(noise(d), 100, 800)
    return norm(x * env(len(t), 0.03, curve=1.0)) * 0.85


def s_harbor():
    """harbour ambience bed (3 s): soft water lapping + distant gentle wash."""
    d = 3.0
    t = T(d)
    x = filt(noise(d), 150, 900) * (0.55 + 0.45 * np.sin(2 * np.pi * 0.5 * t - 1.2) ** 2)
    x += 0.4 * filt(noise(d), 900, 3000) * (0.3 + 0.7 * np.sin(2 * np.pi * 0.33 * t) ** 4)
    e = np.minimum(1, t / 0.3) * np.minimum(1, (d - t) / 0.3)
    return norm(x * e) * 0.22


def s_flash_whine():
    """camera flash charging: thin rising whine (0.6 s)."""
    d = 0.6
    t = T(d)
    x = np.sin(2 * np.pi * sweep_f(1800, 7200, t, d)) * np.minimum(1, t / 0.05) * (0.3 + 0.7 * t / d)
    return norm(x * np.minimum(1, (d - t) / 0.02)) * 0.16


def s_polaroid():
    """instant camera ejecting a photo: short buzzy motor + paper slide."""
    d = 0.5
    t = T(d)
    ph = 2 * np.pi * np.cumsum(260 + 40 * np.sin(np.pi * t / d)) / SR
    m = (np.tanh(3 * np.sin(ph)) + 0.3 * np.sin(2 * ph)) * env(len(t), 0.02, curve=0.6)
    p = filt(noise(d), 2000, 7000) * np.sin(np.pi * t / d) ** 2
    return norm(filt(m, 120, 3000) * 0.8 + p * 0.35) * 0.4


def s_crumple():
    """paper crumpled into a ball: crackly bursts (0.45 s)."""
    d = 0.45
    out = np.zeros(int(SR * d))
    for k in range(14):
        st = int(rng.uniform(0, d - 0.05) * SR)
        n = int(rng.uniform(0.01, 0.03) * SR)
        tt = np.arange(n) / SR
        h = filt(noise(n / SR + 0.01), 1500, 9000)[:n] * np.exp(-tt * 140)
        out[st:st + n] += h[: len(out) - st] * rng.uniform(0.4, 1.0)
    return norm(out) * 0.55


def s_door_slam():
    """heavy door slam: low thump + rattling latch."""
    d = 0.5
    t = T(d)
    th = np.sin(2 * np.pi * sweep_f(140, 55, t, d)) * np.exp(-t * 14)
    nz = filt(noise(d), 80, 900) * np.exp(-t * 22)
    la = filt(noise(d), 2500, 8000) * np.exp(-((t - 0.08) ** 2) / 0.0004) * 0.5
    return norm(th + 0.7 * nz + la) * 0.9


def s_pushpin():
    """push pin into cork: tiny dull tock."""
    d = 0.09
    t = T(d)
    x = np.sin(2 * np.pi * 700 * t) * np.exp(-t * 90) + 0.5 * filt(noise(d), 600, 3000) * np.exp(-t * 160)
    return norm(x) * 0.45


def s_box_knock():
    """muffled knocks from inside a wooden trunk (0.8 s, 4 knocks)."""
    d = 0.8
    out = np.zeros(int(SR * d))
    for k in range(4):
        st = int((0.05 + k * 0.18 + rng.uniform(0, 0.03)) * SR)
        n = int(0.12 * SR)
        tt = np.arange(n) / SR
        h = np.sin(2 * np.pi * rng.uniform(150, 210) * tt) * np.exp(-tt * 40) + 0.5 * filt(noise(0.12), 100, 700)[:n] * np.exp(-tt * 50)
        out[st:st + n] += h[: len(out) - st]
    return norm(filt(out, 60, 1200)) * 0.7


def s_innocent_whistle():
    """short two-note innocent whistle 'fwee-fwoo' (not a tune)."""
    out = []
    for f0, f1, d in ((1400, 1900, 0.18), (1700, 1250, 0.22)):
        t = T(d)
        x = np.sin(2 * np.pi * sweep_f(f0, f1, t, d)) * env(len(t), 0.02, curve=1.2)
        out.append(x + 0.05 * filt(noise(d), 1000, 4000))
        out.append(np.zeros(int(0.05 * SR)))
    return norm(cat(*out)) * 0.35



def s_pump():
    """bike pump stroke: squeaky piston + air push (0.35 s)."""
    d = 0.35
    t = T(d)
    sq = np.sin(2 * np.pi * np.cumsum(900 + 500 * t / d) / SR) * np.exp(-t * 18) * 0.4
    air = filt(noise(d), 800, 5000) * np.sin(np.pi * np.minimum(1, t / 0.3)) ** 2
    return norm(sq + air * 0.9) * 0.6


def s_kiss():
    """cartoon smooch (0.25 s)."""
    d = 0.25
    t = T(d)
    x = sweep(1400, 500, d, wave="sine") * np.exp(-t * 30)
    x += 0.5 * filt(noise(d), 1500, 6000) * np.exp(-t * 60)
    return norm(x) * 0.55


def s_goo_boom():
    """big wet pumpkin explosion: low boom + splattery noise (1.4 s)."""
    d = 1.4
    t = T(d)
    lo = sweep(120, 30, d) * np.exp(-t * 3.5)
    nz = filt(noise(d), 100, 2500) * np.minimum(1, t / 0.01) * np.exp(-t * 4)
    x = lo * 1.0 + nz * 0.8
    for k in range(10):
        st = int(rng.uniform(0.15, 1.1) * SR)
        n = int(0.07 * SR)
        x[st:st + n] += filt(rng.standard_normal(n), 200, 1800) * env(n, 0.002, curve=3) * 0.5
    return norm(x) * 0.95

def s_printer():
    """thermal ticket printer: buzzy stepper 'brrrrt' + paper tear-off tick (0.55 s)."""
    d = 0.5
    t = T(d)
    step = np.sign(np.sin(2 * np.pi * 180 * t)) * (0.5 + 0.5 * np.sin(2 * np.pi * 34 * t) ** 2)
    x = filt(step, 300, 3000) * 0.5 + filt(noise(d), 2000, 6000) * 0.25
    x *= env(len(t), 0.01, curve=0.5)
    tick = filt(noise(0.05), 1500, 6000) * env(int(0.05 * SR), 0.001, curve=4)
    return norm(cat(x, tick)) * 0.5


def s_sour():
    """sour pucker: tight squeaky wobble pinching upward, then a shivery trill (1.1 s)."""
    d = 1.1
    t = T(d)
    f = 700 + 900 * (1 - np.exp(-t * 6)) + 60 * np.sin(2 * np.pi * 23 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 11 * t))
    x += 0.25 * filt(noise(d), 2500, 7000) * np.exp(-t * 3)
    x *= env(len(t), 0.02, curve=1.2)
    return norm(filt(x, 200, 6000)) * 0.55


def s_tray():
    """plastic tray sliding over steel counter (0.4 s)."""
    d = 0.4
    t = T(d)
    x = filt(noise(d), 400, 2500) * (0.5 + 0.5 * np.sin(2 * np.pi * 30 * t)) * env(len(t), 0.02, curve=0.8)
    x += 0.3 * np.sin(2 * np.pi * 140 * t) * np.exp(-((t - d + 0.05) ** 2) / 0.0004)
    return norm(x) * 0.5


def s_coin_roll():
    """coin bouncing then rolling/spinning down on tiles (0.9 s)."""
    d = 0.9
    x = np.zeros(int(SR * d))
    for k, tt in enumerate([0.0, 0.16, 0.27, 0.34]):
        st = int(tt * SR)
        n = int(0.06 * SR)
        tk = T(0.06)
        y = (np.sin(2 * np.pi * 3400 * tk) + 0.6 * np.sin(2 * np.pi * 5100 * tk)) * np.exp(-tk * 70) * (1 - 0.18 * k)
        x[st:st + n] += y
    st = int(0.38 * SR)
    tt = T(d - 0.38)
    rate = 18 + 40 * tt / (d - 0.38)
    x[st:] += 0.35 * np.sin(2 * np.pi * 3000 * tt) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * np.cumsum(rate) / SR))) * np.exp(-tt * 3)
    return norm(x) * 0.45


def s_ball_roll():
    """bowling ball rolling down a wooden lane: low rumbling roar with board ticks (1.4 s)."""
    d = 1.4
    t = T(d)
    x = filt(noise(d), 40, 260) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t))
    x += 0.5 * np.sin(2 * np.pi * np.cumsum(62 + 8 * np.sin(2 * np.pi * 3 * t)) / SR)
    ticks = (np.sin(2 * np.pi * np.cumsum(14 + 10 * t) / SR) > 0.97).astype(float)
    x += 0.4 * filt(ticks * noise(d), 300, 1500)
    x *= np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.25)
    return norm(x) * 0.6


def s_pin_tok():
    """single wooden bowling pin knock: hollow 'tok' (0.18 s)."""
    d = 0.18
    t = T(d)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in [(980, 1, 38), (1610, 0.6, 45), (2450, 0.35, 60), (420, 0.5, 30)])
    x += 0.4 * filt(noise(d), 1500, 6000) * np.exp(-t * 120)
    return norm(x) * 0.55


def s_strike():
    """bowling strike: ball smash + cascade of clattering pins (1.1 s)."""
    d = 1.1
    x = np.zeros(int(SR * d))
    tt = T(0.25)
    x[:len(tt)] += 0.9 * np.sin(2 * np.pi * np.cumsum(90 * np.exp(-tt * 8) + 50) / SR) * np.exp(-tt * 14)
    x[:len(tt)] += 0.7 * filt(noise(0.25), 400, 5000) * np.exp(-tt * 18)
    pin = s_pin_tok()
    r = np.random.default_rng(11)
    for k in range(16):
        st = int((0.01 + r.uniform(0, 0.55) * (k / 16) ** 0.6) * SR)
        p = r.uniform(0.75, 1.35)
        y = np.interp(np.arange(int(len(pin) / p)) * p, np.arange(len(pin)), pin) * r.uniform(0.4, 1.0)
        x[st:st + len(y)] += y[: len(x) - st]
    x *= np.minimum(1, (d - T(d)) / 0.3)
    return norm(x) * 0.75


def s_pinsetter():
    """pinsetter rack: mechanical hum down + clunk (0.6 s)."""
    d = 0.6
    t = T(d)
    x = 0.5 * np.tanh(3 * np.sin(2 * np.pi * np.cumsum(110 - 40 * t) / SR)) * (0.6 + 0.4 * np.sin(2 * np.pi * 25 * t))
    x = filt(x, 60, 1500) * np.minimum(1, t / 0.05)
    k0 = int(0.42 * SR)
    tk = T(d - 0.42)
    x[k0:] += 0.9 * np.sin(2 * np.pi * 140 * tk) * np.exp(-tk * 25) + 0.4 * filt(noise(d - 0.42), 300, 3000) * np.exp(-tk * 40)
    return norm(x) * 0.5



def s_train_run():
    """metro running in a tunnel: low roar + rhythmic double rail clacks (2.0 s, soft edges, overlap copies)."""
    d = 2.0
    t = T(d)
    x = filt(noise(d), 50, 500) * 0.8 + 0.25 * filt(noise(d), 500, 1800)
    x += 0.25 * np.sin(2 * np.pi * np.cumsum(62 + 6 * np.sin(2 * np.pi * 0.7 * t)) / SR)
    for k, c in enumerate((0.18, 0.31, 1.18, 1.31)):
        st = int(c * SR)
        tt = T(0.09)
        h = (np.sin(2 * np.pi * 180 * tt) + 0.6 * filt(noise(0.09), 300, 2500)) * np.exp(-tt * 45)
        x[st:st + len(h)] += 1.4 * h[: len(x) - st]
    e = np.minimum(1, t / 0.3) * np.minimum(1, (d - t) / 0.3)
    return norm(x * e) * 0.5


def s_brake_squeal():
    """train brakes: wobbling high metal squeal + friction hiss, fading out (0.9 s)."""
    d = 0.9
    t = T(d)
    f = 2600 + 180 * np.sin(2 * np.pi * 9 * t) - 500 * t / d
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.35 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    x = x * 0.6 + 0.5 * filt(noise(d), 1500, 6000)
    x += 0.5 * filt(noise(d), 60, 400)
    e = np.minimum(1, t / 0.04) * (1 - t / d) ** 1.4
    return norm(x * e) * 0.7


def s_metro_door():
    """pneumatic metro door: air hiss + slide rumble + rubber thunk (0.6 s)."""
    d = 0.6
    t = T(d)
    hiss = filt(noise(d), 2500, 9000) * np.exp(-t * 7) * 0.9
    slide = filt(noise(d), 120, 800) * np.sin(np.pi * np.minimum(1, t / 0.5)) * 0.7
    x = hiss + slide
    st = int(0.48 * SR)
    k = T(d - 0.48)
    x[st:] += 1.1 * np.sin(2 * np.pi * 95 * k) * np.exp(-k * 35)
    return norm(x) * 0.65


def s_metro_chime():
    """metro 'doors' chime: three bright tones going up (ding-ding-DING)."""
    def tone(f, d):
        t = T(d)
        y = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)
        return y * np.exp(-t * 4.5) * np.minimum(1, t / 0.004)
    x = np.zeros(int(SR * 1.2))
    for k, f in enumerate((784, 988, 1319)):
        a = tone(f, 0.7)
        st = int(k * 0.16 * SR)
        x[st:st + len(a)] += a[: len(x) - st]
    return norm(x) * 0.6



def s_jet():
    """airplane passing outside the terminal window: filtered roar swelling then fading (2.4 s)."""
    d = 2.4
    t = T(d)
    n = noise(d)
    x = filt(n, 150, 1800) * 0.7 + filt(n, 2500, 6000) * 0.25
    whine = np.sin(2 * np.pi * np.cumsum(1900 - 500 * t / d) / SR) * 0.12
    e = np.exp(-((t - 1.0) / 0.55) ** 2)
    return norm((x + whine) * e) * 0.55


def s_pan_bong():
    """cast-iron frying pan hitting a head: bright metallic BONG with long ring (1.2 s)."""
    d = 1.2
    t = T(d)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-k * t) for f, a, k in
            ((523, 1.0, 3.0), (1187, 0.6, 4.5), (1903, 0.4, 6.0), (2810, 0.25, 9.0)))
    hit = filt(noise(0.03), 800, 6000) * env(int(0.03 * SR), 0.001, curve=3)
    x[: len(hit)] += hit * 1.5
    return norm(x * np.minimum(1, t / 0.002)) * 0.6

def sweep_f(f0, f1, t, d):
    return np.cumsum(f0 * (f1 / f0) ** (t / d)) / SR



def s_golf_hit():
    """crisp golf driver 'tik-THOCK': hard click + hollow body + air."""
    d = 0.22
    t = T(d)
    x = 0.9 * filt(noise(d), 2500, 9000) * np.exp(-t * 260)
    x += sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in [(1850, 0.8, 70), (2900, 0.45, 90), (760, 0.6, 40)])
    return norm(x) * 0.75


def s_quack():
    """grumpy duck 'QUACK': nasal buzzy tone, quick fall."""
    d = 0.26
    t = T(d)
    f = 520 * (1 + 0.5 * np.exp(-t * 18)) * (1 - 0.25 * t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(3 * np.sin(ph)) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
    x = filt(x, 500, 3800) * (1 + 0.3 * np.sin(2 * np.pi * 55 * t))
    return norm(x * env(len(t), 0.01, curve=0.9)) * 0.6


def s_clap():
    """one hand clap (use several in a row)."""
    d = 0.09
    t = T(d)
    x = filt(noise(d), 800, 5000) * np.exp(-t * 70)
    return norm(x) * 0.5


def s_cup_plunk():
    """ball drops into the cup: tok + hollow rattle."""
    out = np.zeros(int(SR * 0.4))
    for k, (dt, a, f) in enumerate([(0.0, 1.0, 1250), (0.09, 0.55, 1100), (0.15, 0.35, 1050), (0.19, 0.2, 1000)]):
        d = 0.12
        t = T(d)
        y = a * (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.7 * t)) * np.exp(-t * 45)
        y += a * 0.3 * filt(noise(d), 1500, 6000) * np.exp(-t * 150)
        st = int(dt * SR)
        out[st:st + len(y)] += y[: len(out) - st]
    return norm(out) * 0.6


def s_skip():
    """stone-skip water slap: short wet 'plip'."""
    d = 0.16
    t = T(d)
    x = filt(noise(d), 900, 5000) * np.exp(-t * 40)
    x += 0.7 * sweep(1400, 2600, d) * np.exp(-t * 35)
    return norm(x) * 0.5


def s_skate_glide():
    """ice-skate blade gliding: airy metallic swish (0.7 s)."""
    d = 0.7
    t = T(d)
    x = filt(noise(d), 2500, 7500) * (np.sin(np.pi * t / d) ** 1.5)
    x += 0.25 * filt(noise(d), 600, 1500) * np.sin(np.pi * t / d)
    return norm(x) * 0.55


def s_ice_spray():
    """hockey stop: bright crunchy spray of ice shavings (0.4 s)."""
    d = 0.4
    t = T(d)
    x = filt(noise(d), 3000, 11000) * np.minimum(1, t / 0.02) * np.exp(-t * 7)
    r = np.random.default_rng(11)
    for _ in range(18):
        st = int(r.uniform(0, d - 0.03) * SR)
        k = filt(r.standard_normal(int(SR * 0.01)), 2000, 8000) * np.exp(-T(0.01) * 300)
        x[st:st + len(k)] += k * r.uniform(0.4, 1.0)
    return norm(x) * 0.7


def s_blade_clack():
    """skate blade hitting ice: short metallic tick."""
    d = 0.12
    t = T(d)
    x = (np.sin(2 * np.pi * 3100 * t) + 0.6 * np.sin(2 * np.pi * 4630 * t)) * np.exp(-t * 60)
    x += 0.5 * filt(noise(d), 1500, 6000) * np.exp(-t * 120)
    return norm(x) * 0.6


def s_ice_crack():
    """big ice crack: sharp snap + low boom + spreading creaks (0.9 s)."""
    d = 0.9
    t = T(d)
    snap = filt(noise(d), lo=1500) * np.exp(-t * 60)
    boom = np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t * 4) + 40) / SR) * np.exp(-t * 6)
    cr = np.zeros(len(t))
    r = np.random.default_rng(21)
    for _ in range(22):
        st = int(r.uniform(0.03, 0.7) * SR)
        f = r.uniform(900, 2600)
        tt = T(0.04)
        k = np.sin(2 * np.pi * f * tt * (1 - 2 * tt)) * np.exp(-tt * 90)
        cr[st:st + len(k)] += k[: len(cr) - st] * r.uniform(0.2, 0.6)
    return norm(snap * 0.9 + boom * 0.9 + cr * 0.6) * 0.9


def s_road():
    """car interior road hum: low tyre rumble + soft wind, 2.4 s with soft edges (overlap copies every ~2 s)."""
    d = 2.4
    t = T(d)
    x = filt(noise(d), 40, 260) + 0.35 * filt(noise(d), 300, 1400)
    x += 0.2 * np.sin(2 * np.pi * 48 * t) * (1 + 0.3 * np.sin(2 * np.pi * 3 * t))
    e = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)
    return norm(x * e) * 0.3


def s_fizz():
    """soda fizz: dense tiny bubble pops + hiss, fading (1.0 s)."""
    d = 1.0
    t = T(d)
    x = 0.4 * filt(noise(d), 3000, 9000) * np.exp(-t * 3)
    r = np.random.default_rng(33)
    for _ in range(70):
        st = int(r.uniform(0, 0.85) * SR)
        f = r.uniform(1800, 4200)
        tt = T(0.015)
        k = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 300)
        x[st:st + len(k)] += k[: len(x) - st] * r.uniform(0.2, 0.6) * (1 - st / len(x))
    return norm(x) * 0.6


def s_shock():
    """cartoon electric shock: buzzing 60 Hz square + crackle, 0.5 s."""
    d = 0.5
    t = T(d)
    x = np.sign(np.sin(2 * np.pi * 120 * t)) * 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 183 * t))
    x = filt(x, 100, 4000) + 0.6 * filt(noise(d), 2000, 8000) * (np.sin(2 * np.pi * 23 * t) > 0)
    return norm(x * env(len(t), 0.005, curve=0.8)) * 0.7


def s_pothole():
    """car hitting a pothole: heavy low thump + suspension clank (0.5 s)."""
    d = 0.5
    t = T(d)
    x = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t * 6) + 35) / SR) * np.exp(-t * 9)
    x += 0.5 * filt(noise(d), 60, 500) * np.exp(-t * 14)
    k = T(0.12)
    cl_ = (np.sin(2 * np.pi * 820 * k) + 0.6 * np.sin(2 * np.pi * 1230 * k)) * np.exp(-k * 40)
    st = int(0.06 * SR)
    x[st:st + len(cl_)] += 0.35 * cl_
    return norm(x) * 0.9

def s_knit():
    """knitting needles at cartoon speed: rapid bright wooden/metal clicks (1.0 s)."""
    d = 1.0
    x = np.zeros(int(SR * d))
    k = T(0.025)
    tk = (np.sin(2 * np.pi * 2600 * k) + 0.7 * np.sin(2 * np.pi * 3900 * k) + 0.4 * filt(noise(0.025), 2000, 9000)) * np.exp(-k * 260)
    tt = 0.0
    i = 0
    while tt < d - 0.03:
        st = int(tt * SR)
        g = 0.55 + 0.45 * ((i * 7) % 3) / 2
        x[st:st + len(tk)] += g * tk * (1 if i % 2 == 0 else 0.8)
        tt += 0.034 + 0.012 * ((i * 5) % 3) / 2
        i += 1
    return norm(x) * 0.6


def s_unravel():
    """yarn being yanked out of a knit: soft fibrous zippy rasp with a rising pitch (0.45 s)."""
    d = 0.45
    t = T(d)
    rasp = filt(noise(d), 900, 5000) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * np.cumsum(40 + 90 * t / d) / SR)))
    tone = 0.25 * np.sin(2 * np.pi * np.cumsum(500 + 900 * t / d) / SR)
    return norm((rasp + tone) * env(len(t), 0.01, curve=1.5)) * 0.55


def s_penguin():
    """small penguin honk: nasal double 'hnk-hnk' (0.35 s)."""
    o = []
    for f0 in (620, 760):
        d = 0.13
        t = T(d)
        ph = np.cumsum(f0 + 60 * np.sin(2 * np.pi * 30 * t)) / SR
        x = 2 * (ph * 1 % 1) - 1
        x = filt(x, 500, 3500) * env(len(t), 0.008, curve=2)
        o.append(x)
        o.append(np.zeros(int(0.04 * SR)))
    return norm(cat(*o)) * 0.55


def s_lick():
    """big wet tongue swipe: slurpy rising 'shlurrp' with a smacky end (0.45 s)."""
    d = 0.45
    t = T(d)
    wet = filt(noise(d), 700, 4200) * (0.55 + 0.45 * np.sin(2 * np.pi * 22 * t) ** 2)
    tone = 0.35 * np.sin(2 * np.pi * np.cumsum(260 + 520 * t / d) / SR)
    x = (wet + tone) * env(len(t), 0.03, curve=1.2)
    k = T(0.05)
    sm = filt(noise(0.05), 1500, 6000) * np.exp(-k * 90)
    st = int(0.36 * SR)
    x[st:st + len(sm)] += 0.8 * sm[: len(x) - st]
    return norm(x) * 0.65


def s_bleh():
    """disgusted tongue-out raspberry 'blehh' (0.6 s, wordless)."""
    d = 0.6
    t = T(d)
    f = 150 + 30 * np.sin(2 * np.pi * 5 * t)
    ph = np.cumsum(f) / SR
    x = np.tanh(4 * np.sin(2 * np.pi * ph)) * (0.55 + 0.45 * np.sin(2 * np.pi * 41 * t))
    x = filt(x, 120, 3000) + 0.25 * filt(noise(d), 800, 4000)
    return norm(x * env(len(t), 0.02, curve=1.1)) * 0.7


def s_chomp():
    """teeth snapping shut on food: hard click + crunchy bite (0.2 s)."""
    d = 0.2
    t = T(d)
    clk = (np.sin(2 * np.pi * 1900 * t) + 0.6 * np.sin(2 * np.pi * 2700 * t)) * np.exp(-t * 120)
    cr = filt(noise(d), 900, 5000) * np.exp(-t * 28) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 70 * t)))
    return norm(0.8 * clk + cr) * 0.8


def s_oven_bell():
    """pizza-oven counter bell: bright double 'ding-ding' with long ring (1.0 s)."""
    o = np.zeros(int(SR * 1.0))
    for st_t, g in ((0.0, 1.0), (0.16, 0.8)):
        d = 0.8
        t = T(d)
        x = (np.sin(2 * np.pi * 1760 * t) + 0.5 * np.sin(2 * np.pi * 4410 * t) + 0.3 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t * 5)
        st = int(st_t * SR)
        o[st:st + len(x)] += g * x[: len(o) - st]
    return norm(o) * 0.6


def s_chute():
    """pizza sliding down a metal chute: smooth rising/falling metallic swish (0.4 s)."""
    d = 0.4
    t = T(d)
    x = filt(noise(d), 1200, 6000) * env(len(t), 0.08, curve=1.0)
    x += 0.25 * np.sin(2 * np.pi * np.cumsum(900 - 500 * t / d) / SR) * env(len(t), 0.05, curve=1.0)
    return norm(x) * 0.5


def s_flush():
    """toilet flush: lever clunk + roaring swirl + gurgling drain (1.6 s)."""
    d = 1.6
    t = T(d)
    cl = filt(noise(0.05), 400, 2500) * env(int(SR * 0.05), 0.001, curve=6)
    rush = filt(noise(d), 300, 3500) * np.minimum(1, t / 0.12) * (1 - t / d) ** 1.3
    rush *= 0.8 + 0.2 * np.sin(2 * np.pi * 6 * t)
    gur = np.zeros(len(t))
    r = np.random.default_rng(31)
    for _ in range(22):
        st = int(r.uniform(0.3, d - 0.12) * SR)
        g = sweep(r.uniform(180, 320), r.uniform(500, 800), 0.07) * np.exp(-T(0.07) * 30)
        gur[st:st + len(g)] += g * r.uniform(0.3, 0.8)
    x = rush + 0.6 * gur
    x[: len(cl)] += cl * 2
    return norm(x) * 0.8


def s_shower():
    """shower spray hiss (1.5 s, loopable bed)."""
    d = 1.5
    t = T(d)
    x = filt(noise(d), 1500, 9000) * (0.85 + 0.15 * np.sin(2 * np.pi * 9 * t))
    x += 0.3 * filt(noise(d), 300, 1200)
    e = np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.08)
    return norm(x * e) * 0.35


def s_sputter():
    """empty shower head coughing: air + spits of water (0.9 s)."""
    d = 0.9
    x = np.zeros(int(SR * d))
    for k, st in enumerate((0.0, 0.18, 0.31, 0.52, 0.7)):
        n = filt(noise(0.07), 600, 5000) * env(int(SR * 0.07), 0.002, curve=2)
        lo = sweep(140, 70, 0.07) * env(int(SR * 0.07), 0.002, curve=2)
        s = int(st * SR)
        x[s:s + len(n)] += (n + 0.7 * lo) * (1 - 0.12 * k)
    return norm(x) * 0.7


def s_plunger():
    """plunger suction pop 'THWOP' (0.35 s)."""
    d = 0.35
    t = T(d)
    pop = sweep(700, 160, 0.09) * np.exp(-T(0.09) * 25)
    suck = filt(noise(d), 200, 1500) * np.exp(-t * 14)
    x = suck * 0.5
    x[: len(pop)] += pop
    return norm(x) * 0.85


def s_yelp():
    """high cartoon yelp of shock (0.4 s)."""
    d = 0.4
    t = T(d)
    f = 500 + 900 * np.sin(np.pi * np.minimum(1, t / 0.25)) ** 0.7
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * (1 + 0.2 * np.sin(2 * np.pi * 30 * t))
    return norm(x * env(len(t), 0.01, curve=1.2)) * 0.6


def s_hairdryer():
    """hair dryer whirr: motor whine + airy hiss (1.6 s bed)."""
    d = 1.6
    t = T(d)
    x = 0.5 * np.sin(2 * np.pi * 330 * t) + 0.25 * np.sin(2 * np.pi * 660 * t) + 0.6 * filt(noise(d), 800, 6000)
    e = np.minimum(1, t / 0.12) * np.minimum(1, (d - t) / 0.1)
    return norm(x * e) * 0.4



def s_xylo():
    """single wooden xylophone/marimba bar (bed slat note)."""
    d = 0.5
    t = T(d)
    f = 660
    x = (np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + 0.35 * np.sin(2 * np.pi * f * 3.9 * t) * np.exp(-t * 30)
         + 0.15 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 60))
    x *= np.minimum(1, t / 0.002)
    return norm(x) * 0.6


def s_pillow():
    """soft pillow WHUMP (muffled thump + fabric swish)."""
    d = 0.32
    t = T(d)
    thump = np.sin(2 * np.pi * (90 + 60 * np.exp(-t * 30)) * t) * np.exp(-t * 18)
    swish = filt(noise(d), 400, 2500) * np.exp(-t * 14) * np.minimum(1, t / 0.02)
    return norm(0.9 * thump + 0.6 * swish) * 0.85



def s_car_horn():
    """small car horn 'meep': two detuned square-ish tones (0.22 s)."""
    d = 0.22
    t = T(d)
    x = sum(np.tanh(4 * np.sin(2 * np.pi * f * t)) for f in (440, 554))
    x = filt(x, 250, 4000) * np.minimum(1, t / 0.008) * np.minimum(1, (d - t) / 0.03)
    return norm(x) * 0.75


def s_rev():
    """engine rev 'vroom': rising then falling growl (0.9 s)."""
    d = 0.9
    t = T(d)
    f = 60 + 120 * np.sin(np.pi * np.minimum(1, t / 0.75)) ** 1.5
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(3 * np.sin(ph)) + 0.6 * np.tanh(2 * np.sin(2 * ph + 0.4)) + 0.3 * np.sin(3 * ph)
    x = filt(x, 40, 2200) + 0.3 * filt(noise(d), 100, 900)
    e = np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.25)
    return norm(x * e) * 0.8


def s_car_alarm():
    """car alarm 'woo-woo' siren sweep (1.2 s)."""
    d = 1.2
    t = T(d)
    f = 900 + 500 * np.abs(np.sin(2 * np.pi * 1.6 * t))
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.6
    x = filt(x, 300, 5000) * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.08)
    return norm(x) * 0.5


def s_tire_screech():
    """tyre screech: noisy high squeal sliding down (0.7 s)."""
    d = 0.7
    t = T(d)
    f = 1500 - 500 * t / d + 60 * np.sin(2 * np.pi * 23 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.7 + 0.7 * filt(noise(d), 1200, 5000)
    e = np.minimum(1, t / 0.02) * (1 - t / d) ** 1.2
    return norm(x * e) * 0.65


def s_glug():
    """deep underwater glug-glug (0.8 s)."""
    d = 0.8
    t = T(d)
    x = np.zeros(len(t))
    for k, (st, f0) in enumerate([(0.0, 160), (0.22, 130), (0.45, 110)]):
        n0 = int(st * SR)
        tt = T(0.25)
        g = np.sin(2 * np.pi * np.cumsum(f0 + 260 * tt) / SR) * np.exp(-tt * 14)
        x[n0:n0 + len(g)] += g[: len(x) - n0]
    x += 0.2 * filt(noise(d), 80, 500) * np.exp(-t * 3)
    return norm(x) * 0.85

def s_micro_hum():
    """microwave running (2 s, loopable bed): mains buzz + fan hiss + slow turntable wobble."""
    d = 2.0
    t = T(d)
    x = 0.45 * np.tanh(3 * np.sin(2 * np.pi * 120 * t)) + 0.25 * np.sin(2 * np.pi * 240 * t)
    x = filt(x, 60, 1200) * (0.85 + 0.15 * np.sin(2 * np.pi * 1.3 * t))
    x += 0.35 * filt(noise(d), 400, 2500)
    e = np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.08)
    return norm(x * e) * 0.32


def s_tummy():
    """hungry stomach growl: wobbly gurgling low groan with bubbly pops (1.0 s)."""
    d = 1.0
    t = T(d)
    f = 70 + 45 * np.sin(2 * np.pi * 1.6 * t) + 20 * np.sin(2 * np.pi * 7 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = filt(np.tanh(2 * np.sin(ph)) + 0.5 * np.sin(2 * ph), 50, 700)
    x *= 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 4.5 * t))
    r = np.random.default_rng(41)
    for k in range(7):
        st = r.uniform(0.05, 0.9)
        tt = T(0.06)
        g = np.sin(2 * np.pi * np.cumsum(300 + 700 * tt / 0.06) / SR) * np.exp(-tt * 70)
        n0 = int(st * SR)
        x[n0:n0 + len(g)] += 0.35 * g[: len(x) - n0]
    return norm(x * env(len(t), 0.08, curve=0.7)) * 0.9


def s_scuffle():
    """cartoon fight-cloud loop (1.2 s): fast random slaps, thumps and whooshes."""
    d = 1.2
    x = np.zeros(int(SR * d))
    r = np.random.default_rng(17)
    tt = 0.0
    while tt < d - 0.1:
        k = r.integers(0, 3)
        n = int(0.09 * SR)
        t = np.arange(n) / SR
        if k == 0:
            g = filt(r.standard_normal(n), 900, 6000) * np.exp(-t * 60)
        elif k == 1:
            g = np.sin(2 * np.pi * (160 - 400 * t) * t) * np.exp(-t * 35)
        else:
            g = filt(r.standard_normal(n), 300, 1500) * np.sin(np.pi * t / t[-1]) * 0.6
        n0 = int(tt * SR)
        x[n0:n0 + n] += g[: len(x) - n0] * r.uniform(0.5, 1.0)
        tt += r.uniform(0.05, 0.11)
    return norm(x) * 0.8



def s_tv_static():
    """TV channel-change static burst (short hiss + blip)."""
    d = 0.32
    t = T(d)
    nz = filt(noise(d), 1500, 9000) * np.exp(-t * 9)
    bl = np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 40) * 0.4
    return norm(nz + bl) * 0.55


def s_crowd_roar():
    """stadium crowd 'GOAL' roar: swelling filtered noise + many cheering voices."""
    d = 1.8
    t = T(d)
    sw = np.minimum(1, t / 0.15) * np.exp(-np.maximum(0, t - 0.6) * 1.6)
    nz = filt(noise(d), 300, 2600) * sw
    ch = np.zeros(len(t))
    for k in range(30):
        st = int(rng.uniform(0, 0.9) * SR)
        dd = rng.uniform(0.25, 0.6)
        f0 = rng.uniform(250, 600)
        y = sweep(f0, f0 * rng.uniform(1.1, 1.5), dd, wave="saw") * env(int(SR * dd), 0.03, curve=1.2)
        y = filt(y, 200, 2500)[: len(ch) - st]
        ch[st:st + len(y)] += y * rng.uniform(0.2, 0.5)
    return norm(nz * 0.8 + ch * 0.6) * 0.9


def s_tv_blare():
    """TV volume at MAX: loud distorted buzzing blare."""
    d = 0.9
    t = T(d)
    y = np.tanh(6 * (np.sin(2 * np.pi * 180 * t) + 0.6 * np.sin(2 * np.pi * 361 * t) + 0.4 * np.sin(2 * np.pi * 543 * t)))
    y = y * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t)) * env(len(t), 0.01, curve=0.6)
    return norm(y + 0.3 * filt(noise(d), 800, 6000) * env(len(t), 0.01, curve=1)) * 0.8


def s_sofa_spring():
    """couch spring 'boing-creak' when someone bounces on a cushion."""
    d = 0.45
    t = T(d)
    b = np.sin(2 * np.pi * (220 + 60 * np.sin(2 * np.pi * 14 * t)) * t) * np.exp(-t * 7)
    cr = filt(noise(d), 600, 2400) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 34 * t))) * np.exp(-t * 10) * 0.5
    th = np.sin(2 * np.pi * 70 * t) * np.exp(-t * 25)
    return norm(b + cr + th) * 0.8


def s_fan_spin():
    """ceiling fan blades whooshing round (periodic whoosh)."""
    d = 1.6
    t = T(d)
    nz = filt(noise(d), 200, 1400)
    am = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(2 * np.pi * 3.2 * t)) ** 2
    return norm(nz * am * env(len(t), 0.1, curve=0.5)) * 0.6

def s_yawn():
    """big sleepy yawn: breathy rising-falling 'haaa-ahh' (1.0 s)."""
    d = 1.0
    t = T(d)
    f = 180 + 120 * np.sin(np.pi * t / d) ** 1.5
    ph = 2 * np.pi * np.cumsum(f) / SR
    v = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * 0.35
    br = filt(noise(d), 500, 3000) * 0.6
    e = np.minimum(1, t / 0.25) * np.minimum(1, (d - t) / 0.35)
    return norm((v + br) * e) * 0.5


def s_brew():
    """capsule coffee machine: pump buzz + gurgle + hiss (1.6 s)."""
    d = 1.6
    t = T(d)
    pump = np.tanh(3 * np.sin(2 * np.pi * 100 * t)) * 0.25 * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t))
    gur = np.zeros_like(t)
    r = np.random.default_rng(11)
    for k in range(26):
        st = r.uniform(0.1, d - 0.15)
        tt = t - st
        m = (tt > 0) & (tt < 0.06)
        gur[m] += np.sin(2 * np.pi * (300 + 900 * tt[m] / 0.06 + r.uniform(0, 300)) * tt[m]) * np.exp(-tt[m] * 50)
    hiss = filt(noise(d), 2500, 9000) * 0.25 * np.minimum(1, t / 0.6)
    e = np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.2)
    return norm((pump + 0.6 * gur + hiss) * e) * 0.6


def s_toaster_pop():
    """toaster spring pop: metallic 'sproing' + clack (0.5 s)."""
    d = 0.5
    t = T(d)
    cl = filt(noise(0.03), 1500, 7000)
    cl = np.concatenate([cl * np.linspace(1, 0, len(cl)), np.zeros(len(t) - len(cl))])
    f = 520 + 260 * np.sin(2 * np.pi * 18 * t) * np.exp(-t * 6)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sp = np.sin(ph) * np.exp(-t * 7) * 0.6 + 0.3 * np.sin(2.7 * ph) * np.exp(-t * 12)
    return norm(cl * 1.2 + sp) * 0.75


def s_vibrate():
    """phone-on-vibrate style rattling buzz (1.0 s)."""
    d = 1.0
    t = T(d)
    x = np.tanh(5 * np.sin(2 * np.pi * 150 * t)) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 23 * t)))
    x += 0.4 * filt(noise(d), 1800, 6000) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 31 * t)))
    e = np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.06)
    return norm(filt(x, 80, 7000) * e) * 0.55


def s_tick_tock():
    """toaster timer ticking (0.9 s)."""
    d = 0.9
    t = T(d)
    x = np.zeros_like(t)
    for k in range(9):
        st = int(k * 0.1 * SR)
        n = int(0.015 * SR)
        x[st:st + n] += np.sin(2 * np.pi * (2400 if k % 2 else 1900) * t[:n]) * np.exp(-t[:n] * 300)
    return norm(x) * 0.5


def s_snow_thump():
    """landing in deep snow: soft low thump + crunchy granular hiss (0.45 s)."""
    d = 0.45
    t = T(d)
    x = np.sin(2 * np.pi * np.cumsum(110 * np.exp(-t * 5) + 45) / SR) * np.exp(-t * 14)
    gr = filt(noise(d), 1200, 7000) * (rng.random(len(t)) > 0.82) * np.exp(-t * 7)
    x += 0.7 * gr + 0.35 * filt(noise(d), 300, 1500) * np.exp(-t * 10)
    return norm(x * np.minimum(1, t / 0.004)) * 0.6


def s_snow_crunch():
    """single crunchy footstep in snow (0.18 s)."""
    d = 0.18
    t = T(d)
    x = filt(noise(d), 900, 6000) * (rng.random(len(t)) > 0.7) * np.exp(-t * 22)
    x += 0.3 * filt(noise(d), 200, 800) * np.exp(-t * 30)
    return norm(x) * 0.45


def s_ka_ching():
    """cash register: drawer clunk + bright double bell (0.8 s)."""
    d = 0.8
    t = T(d)
    clunk = filt(noise(d), 200, 1500) * np.exp(-t * 40) * 0.8
    b = np.zeros_like(t)
    for st, f in ((0.06, 2637), (0.16, 3520)):
        k = t >= st
        tt = t[k] - st
        b[k] += sum(a * np.sin(2 * np.pi * f * m * tt) * np.exp(-tt * dk) for m, a, dk in [(1, 1, 5), (2.01, 0.4, 8), (3.02, 0.2, 12)])
    return norm(clunk + b) * 0.6


def s_blind_snap():
    """roller blind let go: fast ratchet rattle spinning up + a hard top 'clack' (0.55 s)."""
    d = 0.55
    t = T(d)
    rate = 30 + 90 * (t / d)
    ph = np.cumsum(rate) / SR
    ticks = (np.sin(2 * np.pi * ph) > 0.92).astype(float)
    x = filt(noise(d), 1500, 7000) * ticks * 0.8
    x += 0.25 * filt(noise(d), 300, 1500) * (t / d)
    k = t >= 0.42
    tt = t[k] - 0.42
    x[k] += filt(noise(d)[: k.sum()], 400, 4000) * np.exp(-tt * 60) * 2.2
    return norm(x) * 0.7


def s_blind_pull():
    """blind pulled quickly (fabric zip + ratchet, 0.25 s)."""
    d = 0.25
    t = T(d)
    ph = np.cumsum(40 + 0 * t) / SR
    ticks = (np.sin(2 * np.pi * ph) > 0.85).astype(float)
    x = filt(noise(d), 1200, 6000) * (0.35 + ticks) * env(len(t), 0.01, curve=2.0)
    return norm(x) * 0.5


def s_bark():
    """small happy dog 'arf!' (0.22 s, wordless)."""
    d = 0.22
    t = T(d)
    f = 520 + 380 * np.sin(np.pi * np.minimum(1, t / 0.12)) - 300 * t / d
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(3 * (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)))
    x = filt(x, 300, 4500) + 0.25 * filt(noise(d), 1000, 5000)
    return norm(x * env(len(t), 0.004, curve=1.6)) * 0.75


def s_sniff():
    """three quick dog sniffs (0.45 s)."""
    d = 0.45
    o = np.zeros(int(SR * d))
    for k in range(3):
        n = filt(noise(0.09), 1800, 7000) * env(int(SR * 0.09), 0.01, curve=2.2)
        st = int(k * 0.14 * SR)
        o[st:st + len(n)] += n * (0.8 + 0.2 * k)
    return norm(o) * 0.5


def s_fall_whistle():
    """long falling-bomb whistle, high to low (1.6 s)."""
    d = 1.6
    t = T(d)
    f = 2200 * (700 / 2200) ** (t / d)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.06 * filt(noise(d), 1500, 6000)
    e = np.minimum(1, t / 0.3) * (1 - 0.3 * t / d)
    return norm(x * e) * 0.45


def s_cone_snap():
    """crisp waffle-cone snap: dry crack + crumbly tail (0.3 s)."""
    d = 0.3
    t = T(d)
    crack = filt(noise(d), 1500, 8000) * np.exp(-t * 60)
    crumbs = filt(noise(d), 2500, 9000) * np.exp(-t * 14) * (np.random.default_rng(7).random(len(t)) > 0.93)
    return norm(crack + 0.8 * crumbs) * 0.8


def s_sled_run():
    """sled racing downhill on packed snow: rising granular hiss + low rumble + runner scrape (3.4 s)."""
    d = 3.4
    t = T(d)
    sw = np.minimum(1, t / 1.2) * (1 - 0.15 * t / d)
    hiss = filt(noise(d), 1800, 7500) * (0.35 + 0.65 * sw)
    rum = filt(noise(d), 40, 220) * sw * (0.8 + 0.2 * np.sin(2 * np.pi * 7 * t))
    gr = filt(noise(d), 900, 3000) * (rng.random(len(t)) > 0.9) * sw
    return norm(0.6 * hiss + 0.9 * rum + 0.5 * gr) * 0.7


def s_slab_crack():
    """thick snow shelf breaking off: deep crunching crack + creak + heavy slump (1.0 s)."""
    d = 1.0
    t = T(d)
    crack = filt(noise(d), 600, 5000) * np.exp(-t * 18)
    crunch = filt(noise(d), 1200, 6000) * (rng.random(len(t)) > 0.75) * np.exp(-t * 4)
    boom = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t * 3) + 35) / SR) * np.exp(-t * 3.5)
    return norm(0.8 * crack + 0.6 * crunch + 1.0 * boom) * 0.8


def s_jingle():
    """string of lights / bells landing: bright tinkly bell shake, no melody (0.7 s)."""
    d = 0.7
    t = T(d)
    x = np.zeros(len(t))
    r = np.random.default_rng(11)
    for k in range(16):
        st = r.uniform(0, 0.42)
        f = r.choice([2637, 3136, 3520, 3951, 4699])
        e = np.clip((t - st) / 0.002, 0, 1) * np.exp(-np.clip(t - st, 0, None) * 14)
        x += np.sin(2 * np.pi * f * t) * e * (0.6 + 0.4 * r.random())
        x += 0.5 * np.sin(2 * np.pi * f * 1.51 * t) * e
    x += 0.2 * filt(noise(d), 5000, 12000) * env(len(t), 0.01, curve=4)
    return norm(x) * 0.55


def s_needles():
    """fir branch ripping off: crackly snap + needle shower hiss (0.5 s)."""
    d = 0.5
    t = T(d)
    snap = filt(noise(d), 1200, 7000) * np.exp(-t * 40)
    hiss = filt(noise(d), 3500, 11000) * np.exp(-t * 7) * (0.5 + 0.5 * (np.random.default_rng(4).random(len(t)) > 0.6))
    knock = np.sin(2 * np.pi * np.cumsum(180 * np.exp(-t * 8) + 60) / SR) * np.exp(-t * 18)
    return norm(0.9 * snap + 0.6 * hiss + 0.5 * knock) * 0.8


def s_paper_slide():
    """a paper slip shoved across a tablecloth: short soft 'shff' (0.22 s)."""
    d = 0.22
    t = T(d)
    x = filt(noise(d), 1800, 7000) * np.sin(np.pi * t / d) ** 0.8
    x += 0.4 * filt(noise(d), 300, 1200) * np.sin(np.pi * t / d)
    return norm(x) * 0.5


def s_paper_fold():
    """quick paper folding: three crisp creases (0.4 s)."""
    out = []
    for k in range(3):
        d = 0.07
        x = filt(noise(d), 2500, 9000) * env(int(d * SR), 0.002, curve=3)
        out += [x, np.zeros(int(0.06 * SR))]
    return norm(cat(*out)) * 0.5


def s_fwoosh():
    """paper catching fire: rising airy whoosh + crackle (0.8 s)."""
    d = 0.8
    t = T(d)
    x = filt(noise(d), 200, 2500) * (np.minimum(1, t / 0.08)) * np.exp(-t * 2.5)
    r = np.random.default_rng(21)
    for _ in range(14):
        st = int(r.uniform(0.05, d - 0.03) * SR)
        tt = T(r.uniform(0.004, 0.015))
        x[st:st + len(tt)] += r.uniform(0.3, 0.8) * filt(rng.standard_normal(len(tt)), 2000, 8000) * np.exp(-tt * 300)
    return norm(x) * 0.7



def s_squirt():
    """squeeze bottle: wet sputtery 'splort' (0.5 s)."""
    d = 0.5
    t = T(d)
    am = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 23 * t))
    x = filt(noise(d), 150, 1600) * am + 0.35 * sweep(320, 140, d, wave="tri")
    r = np.random.default_rng(31)
    for _ in range(7):
        st = int(r.uniform(0.02, d - 0.05) * SR)
        tt = T(0.03)
        x[st:st + len(tt)] += r.uniform(0.6, 1.2) * np.sin(2 * np.pi * r.uniform(90, 160) * tt) * np.exp(-tt * 120)
    return norm(x * env(len(t), 0.01, curve=1.2)) * 0.7


def s_crinkle():
    """chip bags crinkling / tumbling (0.9 s)."""
    d = 0.9
    x = np.zeros(int(SR * d))
    r = np.random.default_rng(41)
    for _ in range(60):
        st = int(r.uniform(0, d - 0.03) * SR)
        tt = T(r.uniform(0.006, 0.025))
        x[st:st + len(tt)] += r.uniform(0.3, 1.0) * filt(rng.standard_normal(len(tt)), 2500, 11000) * np.exp(-tt * 180)
    for k in range(4):
        st = int((0.05 + k * 0.2) * SR)
        tt = T(0.08)
        x[st:st + len(tt)] += 0.5 * filt(rng.standard_normal(len(tt)), 120, 700) * np.exp(-tt * 40)
    return norm(x * env(len(x), 0.005, curve=0.8)) * 0.65


def s_roller():
    """roller grill motor whine, steady (1.0 s, loop by repeating events; pitch = speed)."""
    d = 1.0
    t = T(d)
    x = 0.5 * np.sin(2 * np.pi * 180 * t) + 0.3 * np.sin(2 * np.pi * 360 * t + 0.4) + 0.25 * filt(noise(d), 600, 3000)
    x *= 0.8 + 0.2 * np.sin(2 * np.pi * 14 * t)
    x *= np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.08)
    return norm(x) * 0.35


def s_blow():
    """blowing on burnt fingers: 'fffoo' breath (0.45 s)."""
    d = 0.45
    t = T(d)
    x = filt(noise(d), 500, 4500) * np.sin(np.pi * t / d) ** 1.5
    return norm(x) * 0.5


def s_launch():
    """rocket-ish launch: rising whistle + airy whoosh (0.7 s)."""
    d = 0.7
    t = T(d)
    x = 0.5 * sweep(300, 2400, d, wave="sine") + 0.6 * filt(noise(d), 400, 5000) * np.exp(-t * 2)
    return norm(x * env(len(t), 0.01, curve=1.3)) * 0.75



def s_doorbell():
    """classic two-tone 'ding-dong' doorbell chime (1.1 s)."""
    d = 1.1
    t = T(d)
    x = np.zeros(len(t))
    for st, f in ((0.0, 659.3), (0.42, 523.3)):
        e = np.clip((t - st) / 0.003, 0, 1) * np.exp(-np.clip(t - st, 0, None) * 3.2)
        x += (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.01 * t) + 0.15 * np.sin(2 * np.pi * f * 3.0 * t)) * e
    return norm(x * np.minimum(1, (d - t) / 0.15)) * 0.6


def s_meow():
    """short cartoon cat 'mrrow' (0.5 s): pitch rise-fall with nasal formant."""
    d = 0.5
    t = T(d)
    f = 520 + 380 * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
    x = filt(x, 300, 3200) * env(len(t), 0.04, curve=1.2)
    return norm(x) * 0.6


def s_peanuts():
    """styrofoam packing peanuts raining: dry squeaky rustle (1.0 s)."""
    d = 1.0
    t = T(d)
    x = np.zeros(len(t))
    r = np.random.default_rng(23)
    for k in range(70):
        st = r.uniform(0, 0.85)
        n = int(r.uniform(0.01, 0.03) * SR)
        i = int(st * SR)
        tt = np.arange(n) / SR
        g = np.sin(2 * np.pi * r.uniform(1800, 4200) * tt) * np.exp(-tt * 160) * r.uniform(0.3, 1.0)
        x[i:i + n] += g[: len(x) - i]
    x += 0.35 * filt(noise(d), 2500, 9000) * env(len(t), 0.02, curve=2)
    return norm(x) * 0.55

def s_bumper_hum():
    """bumper car electric drive: buzzy motor whine + ceiling-contact crackle (2.0 s, loopable bed)."""
    d = 2.0
    t = T(d)
    f = 118 + 6 * np.sin(2 * np.pi * 0.7 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = 0.6 * np.sign(np.sin(ph)) * 0.5 + 0.4 * np.sin(2 * ph) + 0.25 * np.sin(3.01 * ph)
    x = filt(x, 80, 2400)
    r = np.random.default_rng(58)
    cr = np.zeros(len(t))
    for k in range(26):
        i = int(r.uniform(0, d - 0.03) * SR)
        n = int(0.012 * SR)
        cr[i:i + n] += filt(noise(0.012), 2500, 9000)[:n] * r.uniform(0.3, 1.0)
    x = x + 0.55 * cr
    fade = np.minimum(1, np.minimum(t / 0.12, (d - t) / 0.12))
    return norm(x * fade) * 0.45


def s_rubber_bump():
    """bumper car rubber ring hit: deep rubbery 'bwomp' with a short wobble."""
    d = 0.5
    t = T(d)
    f = 95 + 60 * np.exp(-t * 18) + 8 * np.sin(2 * np.pi * 14 * t) * np.exp(-t * 6)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.35 * np.sin(2 * ph)
    x = x * np.exp(-t * 7) * np.clip(t / 0.004, 0, 1)
    k = filt(noise(0.04), 300, 2500) * np.exp(-T(0.04) * 90)
    x[:len(k)] += 0.6 * k
    return norm(x) * 0.85


def s_power_up():
    """electric power coming back on: quick rising whine + zap tick (0.5 s)."""
    a = sweep(120, 900, 0.45, wave="tri") * env(int(SR * 0.45), 0.01, curve=1.2)
    c = filt(noise(0.05), 2000, 9000) * np.exp(-T(0.05) * 80)
    x = np.concatenate([a, np.zeros(int(SR * 0.05))])
    x[:len(c)] += 0.5 * c
    return norm(x) * 0.6

def s_tape_peel():
    """sticky tape peeling slowly: creaky crackle of tiny adhesive pops with a squeaky whine (0.45 s)."""
    d = 0.45
    t = T(d)
    x = np.zeros(len(t))
    r = np.random.default_rng(60)
    for k in range(55):
        i = int(r.uniform(0, d - 0.01) * SR)
        n = int(0.004 * SR)
        x[i:i + n] += filt(noise(0.004), 1500, 7000)[:n] * r.uniform(0.3, 1.0)
    f = 1400 + 500 * np.sin(2 * np.pi * 3 * t)
    sq = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    x = (x + sq) * env(len(t), 0.03, curve=1.5)
    return norm(x) * 0.6


def s_sproing():
    """jack-in-the-box spring: fast metallic 'SPROI-OI-OING' with long wobble (1.0 s)."""
    d = 1.0
    t = T(d)
    f = 220 + 520 * np.exp(-t * 3) * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.4 * np.sin(2.01 * ph) + 0.2 * np.sin(3.7 * ph)
    x = x * np.exp(-t * 3.2) * np.clip(t / 0.003, 0, 1)
    k = filt(noise(0.03), 2000, 8000) * np.exp(-T(0.03) * 120)
    x[:len(k)] += 0.7 * k
    return norm(x) * 0.8


def s_clock_dong():
    """grandfather clock strike: deep bell 'DONNG' with metallic partials (1.6 s)."""
    d = 1.6
    t = T(d)
    x = np.zeros(len(t))
    for f, a, dec in ((196, 1.0, 1.6), (392.5, 0.5, 2.4), (523, 0.3, 3.0), (746, 0.2, 4.0), (1012, 0.12, 5.0)):
        x += a * np.sin(2 * np.pi * f * t) * np.exp(-t * dec)
    x *= np.clip(t / 0.002, 0, 1)
    k = filt(noise(0.02), 1500, 6000) * np.exp(-T(0.02) * 150)
    x[:len(k)] += 0.4 * k
    return norm(x) * 0.8


def s_elec_hum():
    """flickering light bulb: 60/120 Hz electric buzz with stutters (0.6 s)."""
    d = 0.6
    t = T(d)
    x = 0.6 * np.sign(np.sin(2 * np.pi * 120 * t)) + 0.4 * np.sin(2 * np.pi * 60 * t) + 0.25 * filt(noise(d), 2000, 6000)
    gate = np.ones_like(t)
    for a, b in ((0.12, 0.17), (0.3, 0.36), (0.42, 0.45)):
        gate[(t > a) & (t < b)] = 0.1
    x = filt(x, 50, 3000) * gate * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.05)
    return norm(x) * 0.35


def s_breaker():
    """heavy breaker lever: metallic CLACK + low thunk (0.3 s)."""
    d = 0.3
    t = T(d)
    hit = filt(noise(d), 1200, 7000) * np.exp(-t * 60)
    ring = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-k * t) for f, a, k in ((880, 0.5, 30), (1630, 0.35, 40), (2450, 0.2, 55)))
    low = np.sin(2 * np.pi * 95 * t) * np.exp(-t * 25)
    return norm(hit * 1.2 + ring + low * 0.9) * 0.8


def s_growl():
    """cartoon monster growl (0.7 s): low rough purr with rising-falling pitch."""
    d = 0.7
    t = T(d)
    f = 70 + 40 * np.sin(np.pi * t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    am = 0.55 + 0.45 * np.sin(2 * np.pi * 23 * t)
    x = (np.tanh(4 * np.sin(ph)) + 0.5 * filt(noise(d), 80, 900)) * am
    x = filt(x, 40, 1800) * env(len(t), 0.06, curve=1.0)
    return norm(x) * 0.75


def s_light_on():
    """fluorescent-ish power-on: two stutter tinks + warm hum swell (0.5 s)."""
    d = 0.5
    t = T(d)
    hum = (0.5 * np.sin(2 * np.pi * 120 * t) + 0.2 * np.sin(2 * np.pi * 240 * t)) * np.minimum(1, t / 0.3)
    x = hum * 0.6
    for t0 in (0.0, 0.12, 0.2):
        n0 = int(t0 * SR)
        tk = np.sin(2 * np.pi * 3200 * T(0.04)) * np.exp(-T(0.04) * 90)
        x[n0:n0 + len(tk)] += tk * 0.8
    return norm(x * np.minimum(1, (d - t) / 0.05)) * 0.55


def s_seam_rip():
    """fabric seam tearing: stretched creak rising into a ripping zzzip (0.5 s)."""
    d = 0.5
    t = T(d)
    n = len(t)
    zz = filt(noise(d), 900, 6000) * (0.55 + 0.45 * np.sign(np.sin(2 * np.pi * (60 + 140 * t / d) * t)))
    e = np.minimum(1, t / 0.08) * (1 - t / d) ** 0.7
    tone = sweep(300, 900, d, wave="saw") * 0.15 * np.exp(-t * 3)
    return norm((zz + tone) * e) * 0.75


def s_feather_burst():
    """big soft pillow explosion: muffled pouf + long airy flutter tail (1.2 s)."""
    d = 1.2
    t = T(d)
    pouf = np.sin(2 * np.pi * (70 + 80 * np.exp(-t * 25)) * t) * np.exp(-t * 10)
    air = filt(noise(d), 300, 3000) * np.exp(-t * 5) * np.minimum(1, t / 0.01)
    am = 0.6 + 0.4 * np.sin(2 * np.pi * 18 * t) ** 2
    flut = filt(noise(d), 2000, 8000) * am * np.exp(-t * 2.2) * np.minimum(1, t / 0.15) * 0.35
    return norm(pouf + 0.8 * air + flut) * 0.9


def s_rub_squeak():
    """round body squeezed down a tight brick shaft: rubbery balloon-like squeak 'eeerk' (0.16 s)."""
    n = int(SR * 0.16)
    t = np.arange(n) / SR
    f = 620 + 520 * (t / 0.16) + 60 * np.sin(2 * np.pi * 38 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)
    x *= 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 74 * t))
    e = np.minimum(1, t / 0.012) * np.minimum(1, (0.16 - t) / 0.04)
    return norm(filt(x * e, 350, 5200), 0.6)


def s_soot_fall():
    """pile of soot dropping: soft low 'whumpf' + dry crumbly tail (1.0 s)."""
    n = int(SR * 1.0)
    t = np.arange(n) / SR
    rng = np.random.default_rng(64)
    low = np.sin(2 * np.pi * (52 + 60 * np.exp(-t * 18)) * t) * np.exp(-t * 9)
    puff = filt(rng.standard_normal(n), 120, 900) * np.exp(-t * 6)
    grain = filt(rng.standard_normal(n), 1800, 6500) * (rng.random(n) > 0.985) * np.exp(-t * 3.2) * 4
    return norm(low * 1.2 + puff * 1.1 + filt(grain, 1200, 7000) * 0.9, 0.9)


def s_door_creak():
    """front door swinging open: latch-free wooden creak rising 'eeeek' + soft bump (0.5 s)."""
    n = int(SR * 0.5)
    t = np.arange(n) / SR
    rate = 60 + 130 * (t / 0.5) ** 1.5
    ph = np.cumsum(rate) / SR
    pulses = (np.diff(np.floor(ph), prepend=0) > 0).astype(float)
    k = np.arange(int(SR * 0.02)) / SR
    ring = (np.sin(2 * np.pi * 780 * k) + 0.6 * np.sin(2 * np.pi * 1430 * k)) * np.exp(-k * 260)
    x = np.convolve(pulses, ring)[:n] * np.sin(np.pi * np.minimum(1, t / 0.42)) ** 0.5
    bump = np.sin(2 * np.pi * 90 * t) * np.exp(-np.abs(t - 0.42) * 40) * (t > 0.42)
    return norm(np.nan_to_num(x) + 0.6 * bump, 0.7)


def s_freefall():
    """free-fall wind rushing past the ears: broadband roar with slow flutter (2 s, soft edges, overlap every 1.5 s)."""
    d = 2.0
    t = T(d)
    x = filt(noise(d), 250, 1400) * (0.75 + 0.25 * np.sin(2 * np.pi * 5.3 * t)) + 0.35 * filt(noise(d), 1500, 4200) * (0.6 + 0.4 * np.sin(2 * np.pi * 8.1 * t))
    return norm(x * np.minimum(1, np.minimum(t / 0.4, (d - t) / 0.4))) * 0.6


def s_goose_honk():
    """goose HONK: nasal double-reed tone that breaks upward then drops (0.34 s)."""
    d = 0.34
    t = T(d)
    f = np.where(t < 0.07, 310 + 2400 * t, 480 - 330 * (t - 0.07))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(3 * np.sin(ph)) + 0.6 * np.sin(2 * ph + 0.6) + 0.4 * np.sin(3 * ph)
    x = filt(x, 420, 3000) + 0.12 * filt(noise(d), 900, 3500)
    return norm(x * np.minimum(1, t / 0.012) * np.clip((d - t) / 0.09, 0, 1))


def s_chute_open():
    """parachute snapping open: fabric crackle, big airy FWOOMP and rope creak (0.9 s)."""
    d = 0.9
    t = T(d)
    x = filt(noise(d), 90, 500) * np.exp(-((t - 0.1) / 0.09) ** 2) * 1.6
    x += 0.5 * filt(noise(d), 900, 5000) * np.exp(-t * 14)
    x += np.sin(2 * np.pi * np.cumsum(60 + 90 * np.exp(-t * 14)) / SR) * np.exp(-t * 9)
    x += 0.18 * filt(noise(d), 300, 1500) * (0.5 + 0.5 * np.sin(2 * np.pi * 17 * t)) * np.exp(-t * 4)
    return norm(x)


def s_castle_squash():
    """heavy landing in an inflated bouncy castle: rubbery 'fwomp' + squeaky vinyl + air sigh (0.5 s)."""
    d = 0.5
    t = T(d)
    x = np.sin(2 * np.pi * np.cumsum(50 + 110 * np.exp(-t * 10)) / SR) * np.exp(-t * 7)
    x += 0.45 * filt(noise(d), 200, 1100) * np.exp(-t * 8)
    x += 0.16 * np.sin(2 * np.pi * np.cumsum(700 - 500 * t + 60 * np.sin(2 * np.pi * 23 * t)) / SR) * np.exp(-((t - 0.16) / 0.09) ** 2)
    return norm(x)


def s_laser_on():
    """security lasers switching on: low 'VWOOM' rising into a buzzy hum (0.7 s)."""
    d = 0.7
    t = T(d)
    f = 90 + 130 * (1 - np.exp(-t * 9))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(3 * np.sin(ph)) * 0.6 + 0.4 * np.sin(2.01 * ph) + 0.3 * np.sin(8 * ph) * np.exp(-t * 6)
    x = filt(x, 70, 2600) + 0.25 * filt(noise(d), 1500, 6000) * np.exp(-t * 16)
    return norm(x * np.minimum(1, t / 0.03) * np.clip((d - t) / 0.45, 0, 1))


def s_laser_hum():
    """steady laser beam hum bed (1.1 s, soft edges, overlap every 0.9 s)."""
    d = 1.1
    t = T(d)
    x = np.tanh(2 * np.sin(2 * np.pi * 120 * t)) * 0.5 + 0.4 * np.sin(2 * np.pi * 241 * t) + 0.12 * np.sin(2 * np.pi * 1450 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t))
    return norm(filt(x, 90, 2600) * np.clip(t / 0.2, 0, 1) * np.clip((d - t) / 0.2, 0, 1), 0.35)


def s_laser_sweep():
    """laser beam sweeping past: doppler 'vwoo-wum' (0.45 s)."""
    d = 0.45
    t = T(d)
    f = 170 + 260 * np.exp(-((t - 0.2) / 0.1) ** 2)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(3 * np.sin(ph)) + 0.4 * np.sin(3 * ph)
    return norm(filt(x, 120, 2800) * np.exp(-((t - 0.2) / 0.12) ** 2))


def s_stone_grind():
    """stone block sliding: low gritty rumble (0.45 s)."""
    d = 0.45
    t = T(d)
    x = filt(noise(d), 60, 420) * (0.7 + 0.3 * np.sign(np.sin(2 * np.pi * 31 * t))) + 0.25 * filt(noise(d), 900, 2600) * (0.5 + 0.5 * np.sin(2 * np.pi * 47 * t))
    return norm(x * np.minimum(1, t / 0.03) * np.clip((d - t) / 0.08, 0, 1))


def s_stone_tock():
    """something turning to marble / stone on stone: dry heavy 'tock' (0.25 s)."""
    d = 0.25
    t = T(d)
    x = np.sin(2 * np.pi * 330 * t) * np.exp(-t * 34) + 0.7 * np.sin(2 * np.pi * 870 * t) * np.exp(-t * 50) + 0.5 * np.sin(2 * np.pi * 120 * t) * np.exp(-t * 22)
    return norm(x + 0.4 * filt(noise(d), 1500, 6000) * np.exp(-t * 120))


def s_footstep():
    """guard's heavy shoe on marble floor, with a little hall echo (0.4 s)."""
    d = 0.4
    n = int(SR * 0.4)
    t = T(0.12)
    c = np.sin(2 * np.pi * 95 * t) * np.exp(-t * 40) + 0.5 * filt(noise(0.12), 700, 3200) * np.exp(-t * 90)
    x = np.zeros(n)
    for dl, g in ((0, 1.0), (0.09, 0.28), (0.19, 0.12)):
        i = int(dl * SR)
        x[i:i + len(c)] += g * c[: n - i]
    return norm(x)


def s_prism():
    """laser light splitting into a rainbow: airy glassy shimmer cloud, no melody (1.3 s)."""
    d = 1.3
    t = T(d)
    x = np.zeros(len(t))
    for k in range(26):
        t0 = rng.uniform(0, 0.75)
        f = rng.uniform(1700, 5200)
        tt = np.maximum(0, t - t0)
        x += (t >= t0) * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 7) * 0.4
    x += 0.35 * filt(noise(d), 3000, 9000) * np.sin(np.pi * t / d) ** 2
    return norm(x * np.minimum(1, t / 0.01) * np.clip((d - t) / 0.3, 0, 1))


def s_siren():
    """museum burglar alarm: harsh two-tone 'WEE-oo' (0.5 s, repeat every 0.5 s)."""
    d = 0.5
    t = T(d)
    f = np.where(t < 0.25, 880, 620)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = filt(np.tanh(4 * np.sin(ph)) + 0.3 * np.sin(2 * ph), 350, 4000)
    return norm(x * np.minimum(1, t / 0.01) * np.clip((d - t) / 0.02, 0, 1), 0.6)


def s_glass_clang():
    """big glass dome landing on stone: ringing glassy 'KLANNG' + low thump (1.1 s)."""
    d = 1.1
    t = T(d)
    x = sum(a * np.sin(2 * np.pi * f * t + f) * np.exp(-t * k) for f, a, k in ((1180, 1, 4), (1875, 0.7, 5), (2930, 0.5, 7), (4210, 0.3, 10)))
    x += 1.2 * np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14) + 0.5 * filt(noise(d), 1000, 7000) * np.exp(-t * 60)
    return norm(x * np.minimum(1, t / 0.002))


def s_massage():
    """massage-chair motor: low buzzy hum with a kneading pulse (0.95 s, loops; pitch = intensity)."""
    d = 0.95
    t = T(d)
    f = 62 + 4 * np.sin(2 * np.pi * 1.6 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(2.2 * np.sin(ph)) + 0.35 * np.sin(2 * ph) + 0.25 * filt(noise(d), 200, 1400)
    x *= 0.7 + 0.3 * np.sin(2 * np.pi * 9 * t) ** 2
    x *= np.minimum(1, t / 0.06) * np.minimum(1, (d - t) / 0.06)
    return norm(filt(x, 40, 3000)) * 0.4


def s_ahh():
    """contented 'aaahh' sigh: soft voiced vowel with falling pitch + breath."""
    d = 0.9
    t = T(d)
    f0 = 190 * (1 - 0.25 * t / d) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t))
    ph = 2 * np.pi * np.cumsum(f0) / SR
    src = sum(np.sin(k * ph) / k for k in range(1, 14))
    v = filt(src, 600, 1300) * 1.0 + filt(src, 1000, 1500) * 0.6 + filt(src, 2300, 2900) * 0.25
    v += 0.25 * filt(noise(d), 800, 3500)
    e = np.minimum(1, t / 0.08) * (1 - t / d) ** 1.3
    return norm(v * e) * 0.55


def s_flick():
    """thumb flicking a coin: sharp tick + tiny ring."""
    d = 0.25
    t = T(d)
    x = filt(noise(d), 2500, 9000) * np.exp(-t * 200) + 0.4 * np.sin(2 * np.pi * 3400 * t) * np.exp(-t * 25)
    return norm(x) * 0.5


def s_towel_whip():
    """towel snapped like a whip then slapping flat on a cushion (0.45 s)."""
    d = 0.45
    t = T(d)
    x = filt(noise(d), 600, 5000) * np.exp(-((t - 0.05) / 0.04) ** 2) * 0.7
    k = t >= 0.12
    tt = t[k] - 0.12
    x[k] += filt(noise(d)[: k.sum()], 1500, 9000) * np.exp(-tt * 90) * 2.0
    k2 = t >= 0.2
    t2 = t[k2] - 0.2
    x[k2] += (filt(noise(d)[: k2.sum()], 200, 2000) * 1.2 + 0.6 * np.sin(2 * np.pi * 110 * t2)) * np.exp(-t2 * 30)
    return norm(x) * 0.75


def s_inflate():
    """vinyl inflatable stretching as air goes in: squeaky rising rub (0.3 s)."""
    d = 0.3
    t = T(d)
    f = 380 + 500 * (t / d) ** 1.5
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3 * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * t) ** 2)
    x = filt(x, 300, 3500) + 0.25 * filt(noise(d), 2000, 6000)
    return norm(x * env(len(t), 0.03, curve=1.5)) * 0.45


def s_balloon_pop():
    """big inflatable bursting: sharp crack + rubbery boom (0.6 s)."""
    d = 0.6
    t = T(d)
    x = filt(noise(d), 800, 9000) * np.exp(-t * 55) * 1.6
    x += np.sin(2 * np.pi * (90 - 40 * t) * t) * np.exp(-t * 9) * 0.9
    x += filt(noise(d), 100, 600) * np.exp(-t * 12) * 0.6
    return norm(x) * 0.9


def s_clam_snap():
    """folding sun lounger slamming shut: metal hinge clack + cushion thump + rattle (0.7 s)."""
    d = 0.7
    t = T(d)
    x = filt(noise(d), 2000, 8000) * np.exp(-t * 70) * 1.5
    x += np.sin(2 * np.pi * 1350 * t) * np.exp(-t * 25) * 0.4 + np.sin(2 * np.pi * 2100 * t) * np.exp(-t * 30) * 0.25
    x += (filt(noise(d), 80, 500) * 1.4 + np.sin(2 * np.pi * 70 * t)) * np.exp(-t * 14) * 0.8
    k = t >= 0.12
    tt = t[k] - 0.12
    x[k] += filt(noise(d)[: k.sum()], 1500, 6000) * (np.sin(2 * np.pi * 28 * tt) > 0.6) * np.exp(-tt * 9) * 0.5
    return norm(x) * 0.9



def s_kick():
    """football kick: leather slap + low thump (0.35 s)."""
    d = 0.35
    t = T(d)
    x = filt(noise(d), 600, 5000) * np.exp(-t * 90) * 1.4
    x += np.sin(2 * np.pi * (140 - 80 * t) * t) * np.exp(-t * 22) * 1.1
    x += filt(noise(d), 80, 400) * np.exp(-t * 30) * 0.6
    return norm(x) * 0.9


def s_ball_bounce():
    """football bouncing on a head / ground: hollow 'bomf' (0.3 s)."""
    d = 0.3
    t = T(d)
    x = np.sin(2 * np.pi * (220 - 160 * t) * t) * np.exp(-t * 18)
    x += filt(noise(d), 300, 2500) * np.exp(-t * 80) * 0.6
    return norm(x) * 0.85


def s_glove_catch():
    """goalkeeper gloves clamping a ball: padded smack + squeak (0.4 s)."""
    d = 0.4
    t = T(d)
    x = filt(noise(d), 400, 4000) * np.exp(-t * 60) * 1.3
    x += np.sin(2 * np.pi * (110 - 40 * t) * t) * np.exp(-t * 16) * 0.9
    k = t > 0.05
    x[k] += np.sin(2 * np.pi * 1600 * (t[k] - 0.05)) * np.exp(-(t[k] - 0.05) * 30) * 0.15
    return norm(x) * 0.9


def s_net_swish():
    """body/ball hitting a goal net: rope swish + rattle of the frame (0.8 s)."""
    d = 0.8
    t = T(d)
    sw = np.minimum(1, t / 0.02) * np.exp(-t * 5)
    x = filt(noise(d), 1500, 7000) * sw * 0.9
    x += filt(noise(d), 200, 900) * np.exp(-t * 9) * (0.6 + 0.4 * np.sin(2 * np.pi * 14 * t)) * 0.7
    x += np.sin(2 * np.pi * 900 * t) * np.exp(-t * 12) * 0.08
    return norm(x) * 0.85


def s_ref_whistle():
    """referee whistle: two sharp trilled peeps (0.9 s)."""
    out = []
    for d, gap in ((0.22, 0.08), (0.5, 0.1)):
        t = T(d)
        trill = 1 + 0.035 * np.sign(np.sin(2 * np.pi * 38 * t))
        ph = 2 * np.pi * np.cumsum(2900 * trill) / SR
        x = np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.12 * filt(noise(d), 2000, 6000)
        out.append(x * env(len(t), 0.01, curve=0.35))
        out.append(np.zeros(int(SR * gap)))
    return norm(cat(*out)) * 0.6



def s_mirage():
    """dreamy wobbly shimmer for a desert mirage: detuned vibrato glass tones + airy noise (1.4 s)."""
    d = 1.4
    t = T(d)
    x = np.zeros(len(t))
    for f0, ph in ((880, 0.0), (1320, 1.3), (1760, 2.1)):
        f = f0 * (1 + 0.035 * np.sin(2 * np.pi * 6.5 * t + ph))
        x += np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 3 * t + ph))
    x += 0.35 * filt(noise(d), 3000, 9000) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t))
    sw = np.sin(np.pi * t / d) ** 1.2
    return norm(x * sw) * 0.45


def s_sand_plunge():
    """body diving into soft sand: muffled thump + gritty spray (0.6 s)."""
    d = 0.6
    t = T(d)
    thump = np.sin(2 * np.pi * np.cumsum(140 - 80 * t / d) / SR) * np.exp(-t * 14)
    grit = filt(noise(d), 1200, 7000) * np.exp(-t * 6) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 31 * t)))
    return norm(thump + 0.7 * grit) * 0.8



def s_bike_bell():
    """bicycle bell 'ring-ring': two bright metallic trills (0.7 s)."""
    d = 0.7
    t = T(d)
    x = np.zeros_like(t)
    for t0 in (0.0, 0.3):
        k = t - t0
        m = k >= 0
        kk = np.where(m, k, 0)
        trill = 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 34 * kk))
        tone = sum(a * np.sin(2 * np.pi * f * kk) for f, a in [(2640, 1), (3960, 0.5), (5300, 0.25), (1980, 0.3)])
        x += np.where(m, tone * trill * np.exp(-kk * 9) * np.minimum(1, kk / 0.002), 0)
    return norm(x) * 0.8


def s_tire_hiss():
    """tyre going flat: sharp 'PSSSHH' air hiss fading (0.8 s)."""
    d = 0.8
    t = T(d)
    x = filt(noise(d), 2500, 11000) * np.exp(-t * 3.2) * np.minimum(1, t / 0.01)
    x += 0.3 * filt(noise(d), 600, 2000) * np.exp(-t * 8)
    return norm(x) * 0.75


def s_chain_whir():
    """bike freewheel / chain spinning very fast: rapid ticking whir (0.8 s)."""
    d = 0.8
    t = T(d)
    rate = 18 + 60 * t / d
    ph = np.cumsum(rate) / SR
    ticks = (np.sin(2 * np.pi * ph) > 0.92).astype(float)
    x = filt(ticks, 1500, 7000) + 0.25 * filt(noise(d), 400, 2500)
    return norm(x * np.minimum(1, t / 0.05) * (1 - 0.4 * t / d)) * 0.7


def s_snuff():
    """candle flame going out: soft 'pff' + tiny wick sizzle (0.35 s)."""
    d = 0.35
    t = T(d)
    x = filt(noise(d), 300, 2500) * np.exp(-t * 18) * np.minimum(1, t / 0.006)
    x += 0.35 * filt(noise(d), 4000, 9000) * np.exp(-((t - 0.12) / 0.07) ** 2)
    return norm(x) * 0.55


def s_relight():
    """trick candle magically re-lighting: match-strike scratch + bright rising sparkle 'fwip-ting' (0.6 s)."""
    d = 0.6
    t = T(d)
    x = 0.8 * filt(noise(d), 1500, 7000) * np.exp(-t * 30) * np.minimum(1, t / 0.004)
    x += 0.5 * filt(noise(d), 300, 1800) * np.exp(-((t - 0.06) / 0.05) ** 2)
    sp = sweep(900, 2600, 0.18, wave="tri")
    x[:len(sp)] += 0.35 * sp * np.linspace(0, 1, len(sp))
    for k, (st, f) in enumerate(((0.14, 2637), (0.2, 3520), (0.27, 4186))):
        s = int(st * SR)
        tt = np.arange(len(x) - s) / SR
        x[s:] += 0.3 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9)
    return norm(x) * 0.7


def s_party_horn():
    """party blower: buzzy kazoo 'BRRRT' while the paper tongue unrolls + crinkle (0.55 s)."""
    d = 0.55
    t = T(d)
    f = 310 + 40 * np.sin(2 * np.pi * 6 * t) + 60 * t / d
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(5 * np.sin(ph)) * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * t))
    x = filt(x, 250, 4500) + 0.25 * filt(noise(d), 2500, 8000) * (np.sin(2 * np.pi * 23 * t) > 0.6)
    return norm(x * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.06)) * 0.6


def s_foam_blast():
    """fire extinguisher: violent 'FSSHHHH' discharge with a valve clack at the start (1.1 s)."""
    d = 1.1
    t = T(d)
    x = filt(noise(d), 600, 9000) * np.minimum(1, t / 0.03) * (1 - 0.55 * t / d)
    x += 0.5 * filt(noise(d), 80, 500) * np.exp(-t * 3)
    k = filt(noise(0.03), 1500, 6000) * np.exp(-T(0.03) * 120)
    x[:len(k)] += 1.5 * k
    return norm(x * np.minimum(1, (d - t) / 0.1)) * 0.8



def s_match_strike():
    """match struck on a box: rough scratch + small flaring whoosh (0.6 s)."""
    d = 0.6
    t = T(d)
    sc = filt(noise(0.12), 1500, 7000) * np.exp(-T(0.12) * 20) * (0.6 + 0.4 * np.sin(2 * np.pi * 90 * T(0.12)))
    x = 0.55 * filt(noise(d), 300, 3000) * np.minimum(1, np.maximum(0, t - 0.08) / 0.08) * np.exp(-np.maximum(0, t - 0.1) * 5)
    x[:len(sc)] += 1.4 * sc
    return norm(x * np.minimum(1, (d - t) / 0.1)) * 0.7


def s_lighter():
    """lighter: metal flint 'tchk' + soft gas flame 'fff' (0.5 s)."""
    d = 0.5
    t = T(d)
    k = filt(noise(0.025), 2500, 9000) * np.exp(-T(0.025) * 150)
    x = 0.35 * filt(noise(d), 200, 1500) * np.minimum(1, np.maximum(0, t - 0.04) / 0.05)
    x[:len(k)] += 2.0 * k
    x += 0.4 * np.sin(2 * np.pi * 3200 * t) * np.exp(-t * 40)
    return norm(x * np.minimum(1, (d - t) / 0.1)) * 0.65


def s_fuse():
    """burning fuse: crackly spitting hiss (1.5 s)."""
    d = 1.5
    t = T(d)
    x = filt(noise(d), 3000, 10000) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7 * t)))
    for k in range(90):
        st = int(rng.uniform(0, d - 0.01) * SR)
        n = int(0.004 * SR)
        x[st:st + n] += rng.uniform(2.0, 4.0) * filt(noise(0.004), 2000, 10000)[:n]
    return norm(x * np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.1)) * 0.5


def s_dud():
    """fizzled firework: weak 'pfft' + tiny pop (0.5 s)."""
    d = 0.5
    t = T(d)
    x = filt(noise(d), 400, 2500) * np.exp(-t * 9) * np.minimum(1, t / 0.02)
    x += 0.3 * sweep(500, 180, d) * np.exp(-t * 14)
    return norm(x) * 0.5


def s_rocket_zip():
    """bottle rocket zipping around: shrill whistling whizz with doppler wobble (0.6 s)."""
    d = 0.6
    t = T(d)
    f = 2400 + 900 * np.sin(2 * np.pi * 2.2 * t) - 600 * t / d
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = 0.6 * np.sin(ph) + 0.5 * filt(noise(d), 1500, 8000)
    return norm(x * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.12)) * 0.6


def s_fw_boom():
    """big firework: deep boom + long sparkling crackle tail (2.2 s)."""
    d = 2.2
    t = T(d)
    boom = filt(noise(d), 40, 400) * np.exp(-t * 4) + 0.8 * np.sin(2 * np.pi * (55 - 15 * t) * t) * np.exp(-t * 5)
    hit = filt(noise(d), 300, 6000) * np.exp(-t * 18)
    cr = np.zeros(len(t))
    for k in range(260):
        st = int(rng.uniform(0.25, d - 0.02) * SR)
        n = int(0.005 * SR)
        cr[st:st + n] += rng.uniform(0.6, 1.4) * filt(noise(0.005), 2500, 10000)[:n] * (1 - st / len(t))
    x = 1.3 * boom + 0.9 * hit + 0.9 * cr
    return norm(x * np.minimum(1, t / 0.004)) * 0.95


def s_fw_far():
    """distant city firework: muffled pop-boom + faint crackle (1.2 s)."""
    d = 1.2
    t = T(d)
    x = filt(noise(d), 50, 600) * np.exp(-t * 7) + 0.4 * filt(noise(d), 1500, 6000) * np.exp(-t * 4) * (np.sin(2 * np.pi * 37 * t) > 0.3)
    return norm(x * np.minimum(1, t / 0.006)) * 0.5


def s_spray():
    """shaken bottle spraying: pressurised fizzy hiss + splatter (0.9 s)."""
    d = 0.9
    t = T(d)
    x = filt(noise(d), 1200, 9000) * np.exp(-t * 2.2) + 0.4 * filt(noise(d), 200, 1200) * np.exp(-t * 4)
    for k in range(50):
        st = int(rng.uniform(0.05, d - 0.01) * SR)
        n = int(0.005 * SR)
        x[st:st + n] += rng.uniform(0.8, 1.6) * filt(noise(0.005), 2000, 8000)[:n]
    return norm(x * np.minimum(1, t / 0.01) * np.minimum(1, (d - t) / 0.15)) * 0.7


def s_fan_hum():
    """desk fan running: soft airy whoosh + low motor hum, blade flutter (2 s, overlaps cleanly)."""
    d = 2.0
    t = T(d)
    hum = 0.25 * np.sin(2 * np.pi * 100 * t) + 0.12 * np.sin(2 * np.pi * 200 * t)
    air = filt(noise(d), 250, 1800) * (0.8 + 0.2 * np.sin(2 * np.pi * 18 * t))
    x = hum + air
    e = np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.15)
    return norm(x * e) * 0.35


def s_fan_gale():
    """fan on MAX: roaring gale + whining motor (2 s)."""
    d = 2.0
    t = T(d)
    whine = 0.2 * np.sin(2 * np.pi * 330 * t + 0.4 * np.sin(2 * np.pi * 7 * t))
    air = filt(noise(d), 300, 5000) * (0.75 + 0.25 * np.sin(2 * np.pi * 31 * t)) + 0.6 * filt(noise(d), 80, 400)
    e = np.minimum(1, t / 0.12) * np.minimum(1, (d - t) / 0.12)
    return norm((whine + air) * e) * 0.6


def s_cicada():
    """summer cicada buzz: pulsing high rasp that swells and fades (2.6 s)."""
    d = 2.6
    t = T(d)
    car = filt(noise(d), 4000, 7500)
    puls = (0.5 + 0.5 * np.sin(2 * np.pi * 42 * t)) ** 3
    sw = np.sin(np.pi * t / d) ** 1.5
    return norm(car * puls * sw) * 0.35


def s_wind_down():
    """motor spinning down after power loss: falling hum + fading air (1.3 s)."""
    d = 1.3
    t = T(d)
    f = 240 * np.exp(-t * 1.8) + 30
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = 0.5 * np.sin(ph) + 0.25 * np.sin(2 * ph) + filt(noise(d), 200, 2000) * np.exp(-t * 2.5)
    return norm(x * np.exp(-t * 1.2)) * 0.6



def s_heartbeat():
    """low cartoon heartbeat 'lub-dub' (0.7 s)."""
    d = 0.7
    out = np.zeros(int(SR * d))
    for st_t, g in ((0.0, 1.0), (0.2, 0.75)):
        n = int(0.16 * SR)
        tt = np.arange(n) / SR
        y = np.sin(2 * np.pi * (62 - 70 * tt) * tt) * np.exp(-tt * 26) * g
        y += 0.3 * filt(rng.standard_normal(n), 40, 220) * np.exp(-tt * 40) * g
        st = int(st_t * SR)
        out[st:st + n] += y
    return norm(out) * 0.9


def s_scare_sting():
    """horror-movie jump-scare sting: dissonant screeching stab + noise burst (1.0 s)."""
    d = 1.0
    t = T(d)
    x = sum(np.sin(2 * np.pi * f * t * (1 + 0.04 * np.sin(2 * np.pi * 7 * t))) for f in (1180, 1250, 1660, 2350))
    x = np.tanh(2.5 * x) * np.exp(-t * 2.6)
    x += 0.8 * filt(noise(d), 1500, 9000) * np.exp(-t * 9)
    x += 0.7 * np.sin(2 * np.pi * 55 * t) * np.exp(-t * 4)
    return norm(x * np.minimum(1, t / 0.004)) * 0.95


def s_projector():
    """film projector bed: soft rapid clatter + hum (2 s)."""
    d = 2.0
    t = T(d)
    x = 0.25 * np.sin(2 * np.pi * 100 * t)
    clk = np.zeros(len(t))
    for k in range(int(d * 24)):
        st = int(k / 24 * SR)
        n = int(0.006 * SR)
        clk[st:st + n] += filt(rng.standard_normal(n), 1200, 5000) * 0.6
    return norm(x + clk) * 0.35


def s_shiver():
    """freezing 'brrr': fast teeth chatter + wobbly low buzz (0.5 s)."""
    d = 0.5
    t = T(d)
    x = np.zeros(len(t))
    for k in range(14):
        st = int(k * 0.034 * SR)
        n = int(0.012 * SR)
        x[st:st + n] += (np.sin(2 * np.pi * 2600 * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 400))[: len(x) - st]
    x += 0.5 * np.tanh(3 * np.sin(2 * np.pi * (140 + 30 * np.sin(2 * np.pi * 28 * t)) * t)) * np.exp(-t * 2)
    return norm(x) * 0.75


def s_scrub():
    """toothbrush scrubbing: fast bristly 'shk-shk-shk' strokes with a wet foamy tail (1.4 s)."""
    d = 1.4
    t = T(d)
    x = np.zeros(len(t))
    r = np.random.default_rng(80)
    k = 0.0
    while k < d - 0.06:
        st = int(k * SR)
        n = int(0.07 * SR)
        b = filt(r.standard_normal(n), 2500, 9000) * np.sin(np.linspace(0, np.pi, n)) ** 1.5
        x[st:st + n] += b * r.uniform(0.7, 1.0)
        k += 1 / 9.5
    wet = filt(noise(d), 300, 1800) * 0.18 * (0.5 + 0.5 * np.sin(2 * np.pi * 9.5 * t))
    return norm((x + wet) * env(len(t), 0.02, curve=0.6)) * 0.6


def s_pfft():
    """empty tube squeezed: sad little air fart 'pfft' with a tiny wet sputter (0.35 s)."""
    d = 0.35
    t = T(d)
    am = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 38 * t))
    x = filt(noise(d), 200, 1400) * am * 0.8 + 0.4 * sweep(180, 90, d, wave="saw") * am
    return norm(x * env(len(t), 0.01, curve=2.0)) * 0.6


def s_snore_in():
    """snoring inhale: rattly nasal 'hrrrnk' rising (0.55 s)."""
    d = 0.55
    t = T(d)
    am = 0.45 + 0.55 * np.abs(np.sin(2 * np.pi * (26 + 10 * t / d) * t))
    x = filt(noise(d), 120, 900) * am + 0.35 * np.tanh(3 * np.sin(2 * np.pi * np.cumsum(70 + 60 * t / d) / SR)) * am
    e = np.minimum(1, t / 0.35) * (1 - np.clip((t - 0.48) / 0.07, 0, 1))
    return norm(filt(x, 80, 2500) * e) * 0.6


def s_snore_out():
    """snoring exhale: deep fluttering lip rumble 'bwwbbbbrrr' falling off (0.65 s)."""
    d = 0.65
    t = T(d)
    f = 95 - 35 * t / d
    flut = 0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 17 * t))
    x = np.tanh(2.5 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * flut
    x += 0.5 * filt(noise(d), 200, 1200) * flut
    x += 0.25 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR) * flut
    return norm(filt(x, 50, 3000) * env(len(t), 0.02, curve=0.9)) * 0.7


def s_tiny_snore():
    """tiny squeaky snore: little 'hnk' + whistly 'wheee' (0.45 s)."""
    d1, d2 = 0.14, 0.3
    a = filt(noise(d1), 600, 2500) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 45 * T(d1)))) * env(int(SR * d1), 0.02, curve=1.5)
    b = sweep(1500, 2600, d2) * env(int(SR * d2), 0.04, curve=1.4) + 0.15 * filt(noise(d2), 2500, 6000) * env(int(SR * d2), 0.04, curve=2)
    return norm(cat(a * 0.7, b)) * 0.5


def s_cricket():
    """night cricket: two short chirp trains (0.8 s)."""
    d = 0.8
    t = T(d)
    x = np.zeros(len(t))
    for st0 in (0.0, 0.42):
        for k in range(4):
            st = int((st0 + k * 0.045) * SR)
            n = int(0.03 * SR)
            tt = np.arange(n) / SR
            x[st:st + n] += np.sin(2 * np.pi * 4300 * tt) * np.sin(np.pi * tt / 0.03)
    return norm(x) * 0.4


def s_peg_yank():
    """tent peg ripped out of the ground: dirt crunch + metallic ping (0.5 s)."""
    d = 0.5
    t = T(d)
    dirt = filt(noise(d), 300, 3000) * np.exp(-t * 18)
    ping = sum(a * np.sin(2 * np.pi * f * t) for f, a in [(2100, 1), (3400, 0.5), (5200, 0.3)]) * np.exp(-t * 9) * (t > 0.04)
    return norm(dirt + 0.6 * ping) * 0.7


def s_mumble():
    """sleepy mumble 'mnn-mhm-mm' (0.6 s)."""
    d = 0.6
    t = T(d)
    f = 150 + 30 * np.sin(2 * np.pi * 3.2 * t)
    x = np.tanh(2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 2.6 * t)))
    return norm(filt(x, 80, 900) * env(len(t), 0.05, curve=1.0)) * 0.55


def s_pad_mash():
    """frantic gamepad button mashing: 9 plasticky clicks (0.6 s)."""
    d = 0.6
    out = np.zeros(int(SR * d))
    for k in range(9):
        st = int((k * 0.062 + 0.01 * ((k * 7) % 3)) * SR)
        n = int(0.025 * SR)
        tt = np.arange(n) / SR
        c = filt(noise(0.025), 1500, 6000) * np.exp(-tt * 260) + 0.4 * np.sin(2 * np.pi * (2400 + 300 * (k % 3)) * tt) * np.exp(-tt * 300)
        out[st:st + n] += c
    return norm(out) * 0.45


def s_game_engine():
    """tiny 8-bit racing engine buzz coming out of the TV (1.2 s)."""
    d = 1.2
    t = T(d)
    f = 110 + 40 * np.sin(2 * np.pi * 1.3 * t) + 25 * np.sin(2 * np.pi * 7 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5
    x = filt(x, 200, 2500)
    return norm(x * env(len(t), 0.05, curve=0.4)) * 0.28


def s_low_batt():
    """low-battery double beep, falling (0.45 s)."""
    out = []
    for f in (1320, 880):
        d = 0.16
        tt = T(d)
        out.append(np.tanh(3 * np.sin(2 * np.pi * f * tt)) * env(len(tt), 0.004, curve=1.2))
        out.append(np.zeros(int(0.06 * SR)))
    return norm(np.concatenate(out)) * 0.4


def s_beanbag():
    """beanbag squish: crunchy bead rustle + soft thump (0.5 s)."""
    d = 0.5
    t = T(d)
    beads = filt(noise(d), 1500, 9000) * (np.abs(np.sin(2 * np.pi * 37 * t)) ** 3) * np.exp(-t * 6)
    th = np.sin(2 * np.pi * (90 - 40 * t) * t) * np.exp(-t * 14)
    return norm(0.7 * beads + th) * 0.6


def s_eggcrack():
    """eggshell crack: crisp tiny snap + 3 brittle crackles (0.3 s)."""
    d = 0.3
    t = T(d)
    snap = filt(noise(d), lo=2500) * np.exp(-t * 90)
    x = snap.copy()
    r = np.random.default_rng(83)
    for k in range(4):
        st = int((0.025 + k * 0.045 + r.uniform(0, 0.02)) * SR)
        tt = T(0.025)
        c = filt(noise(0.025), 2000, 9000) * np.exp(-tt * 160) * (0.8 - 0.15 * k)
        x[st:st + len(c)] += c[: len(x) - st]
    tok = np.sin(2 * np.pi * 1900 * t) * np.exp(-t * 120) * 0.5
    return norm(x + tok) * 0.7


def s_peep():
    """baby chick peep: quick high rising-falling chirp (0.16 s)."""
    d = 0.16
    t = T(d)
    f = 3200 + 1300 * np.sin(np.pi * t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.18 * np.sin(2 * ph)
    return norm(x * env(len(t), 0.008, curve=1.4)) * 0.5


def s_peck():
    """sharp beak peck: woody tock + click (0.12 s)."""
    d = 0.12
    t = T(d)
    tock = np.sin(2 * np.pi * (1400 - 3000 * t) * t) * np.exp(-t * 70)
    clk = filt(noise(d), lo=3000) * np.exp(-t * 200)
    return norm(tock + 0.6 * clk) * 0.75


def s_sigh():
    """deflating breathy sigh, falling (0.8 s)."""
    d = 0.8
    t = T(d)
    br = filt(noise(d), 300, 1600) * env(len(t), 0.12, curve=1.3)
    vo = np.sin(2 * np.pi * np.cumsum(240 * np.exp(-t * 1.0)) / SR) * env(len(t), 0.1, curve=1.6) * 0.25
    return norm(br + vo) * 0.45



def s_gale():
    """big roaring gust: low rumble + howling band noise, swelling and fading (3.6 s)."""
    d = 3.6
    t = T(d)
    e = np.minimum(1, t / 0.35) * np.minimum(1, (d - t) / 0.9) ** 1.3
    gust = 0.75 + 0.25 * np.sin(2 * np.pi * 1.3 * t) * np.sin(2 * np.pi * 0.7 * t + 1)
    air = filt(noise(d), 250, 3800) * gust + 0.8 * filt(noise(d), 50, 260)
    howl = 0.18 * np.sin(2 * np.pi * np.cumsum(520 + 160 * np.sin(2 * np.pi * 0.9 * t)) / SR)
    return norm((air + howl) * e) * 0.75


def s_kite_flutter():
    """kite fabric rattling hard in the wind: fast amplitude-modulated noise (1.2 s)."""
    d = 1.2
    t = T(d)
    am = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 19 * t + 2 * np.sin(2 * np.pi * 3 * t)))
    x = filt(noise(d), 600, 4500) * (0.35 + 0.65 * am)
    e = np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.25)
    return norm(x * e) * 0.5



def s_oar_dip():
    """oar blade plunging into calm water and pulling through: soft 'blup' + watery swish (0.7 s)."""
    d = 0.7
    t = T(d)
    blup = sweep(420, 140, 0.12) * env(int(SR * 0.12), 0.002, curve=2)
    blup = np.concatenate([blup, np.zeros(len(t) - len(blup))])
    sw = filt(noise(d), 300, 2600) * np.minimum(1, t / 0.08) * np.exp(-t * 4.0) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t))
    gl = 0.25 * np.sin(2 * np.pi * np.cumsum(260 + 80 * np.sin(2 * np.pi * 11 * t)) / SR) * np.exp(-t * 7)
    return norm(0.9 * blup + sw + gl) * 0.8


def s_whirlpool():
    """swirling water loop: rotating band noise + gurgles (2.4 s)."""
    d = 2.4
    t = T(d)
    rot = 0.5 + 0.5 * np.sin(2 * np.pi * (2 + 3 * t / d) * t)
    x = filt(noise(d), 200, 1800) * (0.4 + 0.6 * rot)
    gurg = np.zeros(len(t))
    for k in range(14):
        st = int(rng.uniform(0.05, d - 0.2) * SR)
        b = s_plop() * rng.uniform(0.2, 0.5)
        b = b[: len(t) - st]
        gurg[st:st + len(b)] += b
    e = np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.5)
    return norm((x + gurg) * e) * 0.7


def s_wood_bump():
    """wooden boat hull knocking into a dock: hollow low knock + plank rattle (0.6 s)."""
    d = 0.6
    t = T(d)
    knock = (np.sin(2 * np.pi * 95 * t) + 0.6 * np.sin(2 * np.pi * 190 * t) + 0.3 * np.sin(2 * np.pi * 310 * t)) * np.exp(-t * 14)
    click = filt(noise(d), 800, 5000) * np.exp(-t * 60)
    rat = filt(noise(d), 400, 2000) * np.exp(-t * 9) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 26 * t)))
    return norm(knock + 0.5 * click + 0.25 * rat) * 0.9


def s_spray():
    """water flung off in a quick spray: bright hiss burst (0.5 s)."""
    d = 0.5
    t = T(d)
    return norm(filt(noise(d), 1500, 9000) * np.minimum(1, t / 0.01) * np.exp(-t * 9)) * 0.6


# ---- ep89 game show
def s_gs_wrong():
    """game-show WRONG buzzer: harsh low square buzz with tremolo (0.7 s)."""
    d = 0.7
    t = T(d)
    x = np.tanh(3 * (np.sin(2 * np.pi * 98 * t) + 0.6 * np.sin(2 * np.pi * 147 * t)))
    x *= (0.75 + 0.25 * np.sign(np.sin(2 * np.pi * 18 * t))) * np.minimum(1, t / 0.006) * np.minimum(1, (d - t) / 0.06)
    return norm(filt(x, 60, 2500)) * 0.55


def s_gs_right():
    """game-show RIGHT answer: bright 3-note rising chime (0.8 s)."""
    out = np.zeros(int(SR * 0.8))
    for k, f in enumerate((784, 988, 1319)):
        st = int(SR * 0.09 * k)
        d = 0.8 - 0.09 * k
        t = T(d)
        x = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 5) * np.minimum(1, t / 0.003)
        out[st:st + len(x)] += x[: len(out) - st]
    return norm(out) * 0.5


def s_count_beep():
    """countdown tick: clean mid beep (0.16 s)."""
    d = 0.16
    t = T(d)
    x = np.sin(2 * np.pi * 880 * t) * np.minimum(1, t / 0.003) * np.exp(-t * 14)
    return norm(x) * 0.42


def s_go_beep():
    """countdown GO: higher, longer beep (0.45 s)."""
    d = 0.45
    t = T(d)
    x = (np.sin(2 * np.pi * 1760 * t) + 0.3 * np.sin(2 * np.pi * 3520 * t)) * np.minimum(1, t / 0.003) * np.exp(-t * 4.5)
    return norm(x) * 0.45


def s_trapdoor():
    """trapdoor drop: latch click + wooden flap slam + hinge creak (0.45 s)."""
    d = 0.45
    t = T(d)
    click = filt(noise(d), 2500, 8000) * np.exp(-t * 300)
    slam = filt(noise(d), 120, 900) * np.exp(-np.maximum(0, t - 0.07) * 28) * (t > 0.07)
    knock = np.sin(2 * np.pi * (140 - 60 * t) * t) * np.exp(-np.maximum(0, t - 0.07) * 20) * (t > 0.07)
    creak = filt(noise(d), 700, 2200) * (np.sin(2 * np.pi * 26 * t) ** 2) * np.exp(-t * 6) * 0.25
    return norm(click * 0.5 + slam + knock * 0.8 + creak) * 0.7


def s_ball_pit():
    """landing in a foam/plastic ball pit: soft thump + many hollow plastic clicks (0.7 s)."""
    d = 0.7
    t = T(d)
    out = np.sin(2 * np.pi * (80 + 40 * np.exp(-t * 20)) * t) * np.exp(-t * 14) * 0.9
    out += filt(noise(d), 200, 1200) * np.exp(-t * 16) * 0.4
    for k in range(34):
        st = rng.uniform(0, 0.55) * np.exp(-0.0) 
        st = st ** 1.6 / 0.55 ** 0.6
        n0 = int(st * SR)
        dd = 0.05
        tt = T(dd)
        f = rng.uniform(900, 2400)
        c = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 90) * rng.uniform(0.2, 0.6) * (1 - st / 0.6)
        out[n0:n0 + len(c)] += c[: len(out) - n0]
    return norm(out) * 0.6



def s_ribbit():
    """frog 'rib-bit': two short croaky pulses (ep90)."""
    out = []
    for k, (f0, d) in enumerate([(330, 0.11), (420, 0.14)]):
        t = T(d)
        f = f0 * (1 + 0.15 * np.sin(2 * np.pi * 9 * t)) * (1 - 0.18 * t / d)
        ph = 2 * np.pi * np.cumsum(f) / SR
        am = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 70 * t))
        x = (np.tanh(2.5 * np.sin(ph)) + 0.4 * np.sin(2 * ph)) * am
        x = filt(x, 250, 3000) * env(len(t), 0.005, curve=0.8)
        out.append(x)
        out.append(np.zeros(int(SR * 0.05)))
    return norm(np.concatenate(out)) * 0.6


def s_pipe_rush():
    """rider rushing down an enclosed water-slide pipe: hollow watery whoosh that fades away (1.6 s, ep90)."""
    d = 1.6
    t = T(d)
    x = filt(noise(d), 300, 2600) * (0.7 + 0.3 * np.sin(2 * np.pi * 6 * t))
    hum = np.sin(2 * np.pi * np.cumsum(180 * (1 - 0.4 * t / d)) / SR) * 0.35
    x = x + hum * filt(noise(d), 100, 900) * 2
    x = filt(x, 150, 2200 - 1200 * 0) 
    e = np.minimum(1, t / 0.05) * np.exp(-t * 1.6)
    return norm(x * e) * 0.7


def s_wrap_pop():
    """one crisp bubble-wrap bubble popping: sharp click + airy snap + tiny tonal 'tok' (0.12 s, ep91)."""
    d = 0.12
    t = T(d)
    n = int(SR * d)
    click = filt(noise(d), 2500, 9000) * np.exp(-t * 260)
    snap = filt(noise(d), 700, 3200) * np.exp(-t * 90) * 0.6
    tok = np.sin(2 * np.pi * np.cumsum(1400 * (1 - 0.5 * t / d)) / SR) * np.exp(-t * 70) * 0.35
    return norm((click + snap + tok) * np.minimum(1, t / 0.0004))


def s_wrap_chain():
    """a rapid, accelerating chain of bubble-wrap pops (wringing / stretching), 1.3 s (ep91)."""
    d = 1.3
    out = np.zeros(int(SR * d))
    base = s_wrap_pop()
    tt = 0.0
    k = 0
    lr = np.random.default_rng(91)
    while tt < d - 0.13:
        g = 0.55 + 0.45 * lr.random()
        p = 0.8 + 0.5 * lr.random()
        x = repitch(base, p) * g
        st = int(tt * SR)
        out[st:st + len(x)] += x[: len(out) - st]
        tt += max(0.018, 0.09 * (1 - tt / d) ** 1.5) * (0.6 + 0.8 * lr.random())
        k += 1
    cr = filt(noise(d), 1500, 7000) * 0.08
    return norm(out + cr) * 0.9


def s_idle():
    """small car engine idle putter: low chugging pulses (2.0 s, loopable bed)."""
    d = 2.0
    t = T(d)
    puls = (0.5 + 0.5 * np.sin(2 * np.pi * 11 * t)) ** 3
    x = np.sin(2 * np.pi * 52 * t + 0.6 * np.sin(2 * np.pi * 11 * t)) * 0.6 + filt(noise(d), 60, 400) * 0.8
    x = x * (0.35 + 0.65 * puls)
    e = np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.15)
    return x * e * 0.35


def s_plastic_knock():
    """hollow plastic traffic-cone knock: bright 'tok' + short hollow body (0.3 s)."""
    d = 0.3
    t = T(d)
    x = (np.sin(2 * np.pi * 420 * t) * 0.7 + np.sin(2 * np.pi * 690 * t) * 0.4) * np.exp(-t * 22)
    n = filt(noise(0.03), 800, 5000)
    x[:len(n)] += n * 0.6
    return x * 0.8



# ---------------------------------------------------------------- ep98 (post office chained pen)
def s_scribble():
    """ballpoint scribbling on paper: quick scratchy zig-zag strokes (1.2 s)."""
    d = 1.2
    t = T(d)
    x = np.zeros(len(t))
    r = np.random.default_rng(98)
    k = 0.0
    while k < d - 0.08:
        n = int(r.uniform(0.05, 0.09) * SR)
        st = int(k * SR)
        tt = np.arange(n) / SR
        f = r.uniform(2500, 4200)
        b = filt(r.standard_normal(n), f * 0.6, min(f * 2.2, 16000)) * np.sin(np.linspace(0, np.pi, n)) ** 1.2
        b *= 1 + 0.5 * np.sin(2 * np.pi * r.uniform(30, 60) * tt)
        x[st:st + n] += b[: len(x) - st] * r.uniform(0.6, 1.0)
        k += r.uniform(0.07, 0.11)
    return norm(x) * 0.45


def s_coil_boing():
    """telephone-cord style coil spring wobbling: low rubbery 'boi-oi-oing' (0.8 s)."""
    d = 0.8
    t = T(d)
    f = 130 + 160 * np.exp(-t * 4) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.15 * np.sin(3.1 * ph)
    x = x * np.exp(-t * 4.0) * np.clip(t / 0.004, 0, 1)
    return norm(filt(x, hi=2500)) * 0.75


def s_coil_whip():
    """a stretched coil cord let go: rising zip whistle then a sharp slap (0.5 s)."""
    d = 0.5
    t = T(d)
    z = sweep(500, 2600, 0.3, wave="tri") * np.linspace(0.2, 1, int(SR * 0.3)) ** 2
    x = np.zeros(len(t))
    x[:len(z)] += z * 0.5
    x[:len(z)] += filt(noise(0.3), 1500, 7000) * np.linspace(0, 1, len(z)) ** 2 * 0.5
    k = t >= 0.3
    tt = t[k] - 0.3
    x[k] += (filt(noise(d)[: k.sum()], 800, 9000) * 2.2 + 0.8 * np.sin(2 * np.pi * 160 * tt)) * np.exp(-tt * 45)
    return norm(x) * 0.8


def s_roll_shutter():
    """metal roller shutter slammed down: fast slat rattle then a heavy metal BANG (0.7 s)."""
    d = 0.7
    t = T(d)
    rate = 40 + 60 * (t / 0.22)
    ph = np.cumsum(rate) / SR
    ticks = (np.sin(2 * np.pi * ph) > 0.85).astype(float) * (t < 0.22)
    x = filt(noise(d), 1200, 6000) * ticks * 0.9
    k = t >= 0.22
    tt = t[k] - 0.22
    bang = filt(noise(d)[: k.sum()], 100, 3000) * np.exp(-tt * 18) * 2.0
    for f, a in ((180, 0.9), (410, 0.5), (730, 0.35), (1290, 0.2)):
        bang += a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 9)
    x[k] += bang
    return norm(x) * 0.85


def s_mail_flap():
    """mailbox flap: metallic clack + hollow thunk of something dropping inside (0.45 s)."""
    d = 0.45
    t = T(d)
    x = np.zeros(len(t))
    tt = T(0.06)
    h = np.sin(2 * np.pi * 1900 * tt) * np.exp(-tt * 90) + 0.6 * filt(noise(0.06), 2000, 8000) * np.exp(-tt * 120)
    x[:len(h)] += h
    k = t >= 0.12
    t2 = t[k] - 0.12
    x[k] += (np.sin(2 * np.pi * 95 * t2) + 0.5 * np.sin(2 * np.pi * 210 * t2)) * np.exp(-t2 * 16) * 0.9
    x[k] += filt(noise(d)[: k.sum()], 100, 900) * np.exp(-t2 * 25) * 0.6
    return norm(x) * 0.8


def s_caster_wobble():
    """wonky shopping-cart front caster: rapid plastic flutter + squeaks (0.9 s)."""
    d = 0.9
    tt = T(d)
    flutter = filt(noise(d), 600, 2500) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 14 * tt)))
    sq = np.sin(2 * np.pi * np.cumsum(1800 + 500 * np.sin(2 * np.pi * 7 * tt)) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * tt)) ** 4
    e = np.minimum(1, tt / 0.04) * np.minimum(1, (d - tt) / 0.25)
    return norm((flutter * 0.5 + sq * 0.6) * e) * 0.6


def s_auto_door():
    """automatic sliding shop door: pneumatic hiss + rumble + soft two-note chime (0.9 s)."""
    d = 0.9
    tt = T(d)
    hiss = filt(noise(d), 1500, 6000) * np.exp(-((tt - 0.25) / 0.18) ** 2)
    rumble = filt(noise(d), 80, 400) * np.sin(np.pi * np.minimum(tt / 0.6, 1)) * 0.6
    ch = np.zeros_like(tt)
    for t0, f in ((0.05, 988.0), (0.25, 784.0)):
        k = tt >= t0
        u = tt[k] - t0
        ch[k] += np.sin(2 * np.pi * f * u) * np.exp(-u * 5) * 0.5
    return norm(hiss * 0.5 + rumble + ch) * 0.6



SOUNDS = {k[2:]: v for k, v in globals().items() if k.startswith("s_")}




def repitch(x, p):
    if abs(p - 1) < 1e-3:
        return x
    n = int(len(x) / p)
    return np.interp(np.arange(n) * p, np.arange(len(x)), x)


def main():
    ev = json.load(open(sys.argv[1]))
    dur = float(sys.argv[3])
    mix = np.zeros(int(SR * (dur + 2)))
    cache = {}
    for e in ev:
        name = e["name"]
        if name not in cache:
            cache[name] = SOUNDS[name]()
        x = repitch(cache[name], e.get("pitch", 1.0)) * e.get("gain", 1.0)
        st = int(e["t"] * SR)
        mix[st:st + len(x)] += x[: len(mix) - st]
    mix = mix[: int(SR * dur)]
    mix = np.tanh(mix * 1.1) * 0.9
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.89
    # gentle fade out last 0.4s
    n = int(0.4 * SR)
    mix[-n:] *= np.linspace(1, 0, n)
    st = np.stack([mix, mix], 1)
    wavfile.write(sys.argv[2], SR, (st * 32767).astype(np.int16))
    print("ok", len(ev))


if __name__ == "__main__":
    main()
