"""Thêm phong cách nhạc KHÔNG BẢN QUYỀN (tự tổng hợp, giai điệu tự viết) — bổ sung cho music.py.

Chạy:  ~/video-tools/whisper-venv/bin/python music2.py <phong-cách> out.wav <tổng-giây> [--seed N]
  game8bit  nhạc game 8-bit nhanh vui (square lead + bass tam giác + trống noise), ~150 bpm.
            Hợp clip TUA NHANH, montage nhiều động tác, "speedrun", hài nhí nhảnh.
  ukulele   ukulele quạt chả (Karplus-Strong) + vỗ tay + huýt sáo glock, ~112 bpm.
            Hợp vlog vui tươi, đời thường nắng ấm, khoe đồ nhẹ nhàng.
Cả hai đều kết bằng hợp âm chủ ngân ~2,2s cuối (câu nhạc trọn vẹn).
"""
import numpy as np, wave, sys

args = sys.argv[1:]
STYLE, OUT, DUR = args[0], args[1], float(args[2])
SEED = int(args[args.index("--seed") + 1]) if "--seed" in args else 7
rng = np.random.default_rng(SEED)
SR = 48000
L = np.zeros(int(SR * (DUR + 6))); R = np.zeros_like(L)


def hz(n): return 440 * 2 ** ((n - 69) / 12)


def put(t, s, vol=1.0, pan=0.0):
    if t >= DUR or t < 0: return
    i = int(t * SR); s = s[:len(L) - i] * vol
    L[i:i + len(s)] += s * np.sqrt((1 - pan) / 2) * 1.41
    R[i:i + len(s)] += s * np.sqrt((1 + pan) / 2) * 1.41


def env(N, a=0.003, d=8.0, rel=0.02):
    t = np.arange(N) / SR
    e = np.minimum(1, t / a) * np.exp(-t * d)
    r = int(rel * SR)
    if r and N > r: e[-r:] *= np.linspace(1, 0, r)
    return e


def square(n, length, duty=0.5, vol=1.0, d=3.0, vib=0.0):
    N = int(length * SR); t = np.arange(N) / SR
    f = hz(n) * (1 + vib * np.sin(2 * np.pi * 6 * t) * np.minimum(1, t / 0.15))
    ph = np.cumsum(f) / SR % 1
    s = np.where(ph < duty, 1.0, -1.0)
    s = np.convolve(s, np.ones(6) / 6, "same")  # bớt chói
    return s * env(N, d=d) * vol


def tri(n, length, vol=1.0):
    N = int(length * SR); t = np.arange(N) / SR
    ph = hz(n) * t % 1
    return (4 * np.abs(ph - 0.5) - 1) * env(N, d=4, rel=0.03) * vol


def noise(length, dec, hp=True):
    N = int(length * SR); s = rng.uniform(-1, 1, N)
    if hp: s = np.diff(s, prepend=0)
    return s * np.exp(-np.arange(N) / SR * dec)


def kick():
    N = int(0.25 * SR); t = np.arange(N) / SR
    f = 50 + 120 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)


def clap():
    N = int(0.17 * SR); s = np.zeros(N)
    for k in (0, 0.01, 0.022):
        x = noise(0.15, 30); i = int(k * SR); m = min(len(x), N - i); s[i:i + m] += x[:m]
    return s * 0.5


def ks(n, length=1.2, bright=0.6):
    """dây gảy Karplus-Strong (ukulele)"""
    N = int(length * SR); p = int(SR / hz(n))
    buf = rng.uniform(-1, 1, p) * bright + rng.uniform(-1, 1, p) * (1 - bright) * 0.3
    out = np.zeros(N)
    for i in range(N):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return out * env(N, a=0.001, d=1.2, rel=0.05)


def glock(n, length=0.6):
    N = int(length * SR); t = np.arange(N) / SR
    s = np.sin(2 * np.pi * hz(n) * t) + 0.25 * np.sin(2 * np.pi * hz(n) * 2.76 * t) * np.exp(-t * 12)
    return s * env(N, a=0.002, d=4)


def fit(bpm, n_end_beats):
    """co giãn nhịp để phần nhạc chính dừng đúng DUR-2,2s rồi hợp âm kết ngân."""
    body = DUR - 2.2
    beats = max(8, round(body / (60 / bpm) / 4) * 4)
    return body / beats, beats


if STYLE == "game8bit":
    beat, nb = fit(150, 4)
    prog = [(60, [60, 64, 67]), (57, [57, 60, 64]), (53, [53, 57, 60]), (55, [55, 59, 62])]  # C Am F G
    # giai điệu tự viết, mỗi ô 8 nốt móc đơn (None = nghỉ)
    mel = [[72, 76, 79, 76, 84, 79, 76, None], [72, 76, 81, 79, 76, 72, 69, None],
           [77, 81, 84, 81, 77, 76, 74, 72], [74, 79, 83, 79, 86, 83, 79, 74],
           [72, 76, 79, 84, 83, 79, 76, 79], [81, 76, 72, 76, 81, 84, 81, 76],
           [77, 76, 74, 77, 81, 79, 77, 81], [79, 83, 86, 83, 79, 74, 71, 74]]
    if SEED % 2: mel = mel[4:] + mel[:4]
    for b in range(nb):
        t0 = b * beat; bar = b // 4; root, ch = prog[bar % 4]
        put(t0, tri(root - 24, beat * 0.9), 0.55)                      # bass tam giác
        put(t0 + beat / 2, tri(root - 12, beat * 0.45), 0.35)
        for k in range(4):                                             # rải hợp âm 16th
            put(t0 + k * beat / 4, square(ch[k % 3] + 12, beat / 4 * 0.9, 0.25, d=10), 0.07, -0.3)
        m = mel[bar % 8][(b % 4) * 2:(b % 4) * 2 + 2]
        for k, n in enumerate(m):
            if n: put(t0 + k * beat / 2, square(n, beat / 2 * 0.95, 0.5, d=2.5, vib=0.004), 0.16, 0.2)
        put(t0, kick() if b % 2 == 0 else noise(0.12, 28, hp=False) * 0.7, 0.55)  # kick / snare noise
        put(t0 + beat / 2, noise(0.04, 90), 0.12, 0.4)                # hi-hat
        put(t0 + beat / 4 * 3, noise(0.03, 120), 0.06, 0.4)
    te = nb * beat                                                      # kết: rải nhanh lên + ngân C
    for k, n in enumerate([60, 64, 67, 72, 76, 79, 84]):
        put(te - 0.35 + k * 0.05, square(n, 0.3, 0.25, d=8), 0.08)
    put(te, square(84, 2.2, 0.5, d=1.2, vib=0.006), 0.15)
    put(te, square(76, 2.2, 0.25, d=1.4), 0.07, -0.3)
    put(te, tri(36, 2.2), 0.6)
    put(te, kick(), 0.6); put(te, noise(1.0, 3), 0.12)

elif STYLE == "ukulele":
    beat, nb = fit(112, 4)
    prog = [[67, 60, 64, 69], [67, 60, 64, 67], [69, 60, 65, 69], [67, 62, 67, 71]]  # C, C, F, G (dây GCEA)
    shapes = {0: [67, 60, 64, 72], 1: [69, 60, 64, 69], 2: [69, 60, 65, 69], 3: [67, 62, 67, 71]}  # C Am F G
    roots = [48, 45, 41, 43]
    strum = [(0, 1, 0.9), (1, 1, 0.5), (1.5, -1, 0.45), (2.5, -1, 0.4), (3, 1, 0.7), (3.5, -1, 0.45)]  # quạt chả
    mel = [[76, None, 79, 76, 72, None, 74, 76], [76, None, 72, None, 69, 72, 76, None],
           [77, None, 81, 79, 77, 76, 74, None], [79, None, 74, 76, 77, 79, 74, None],
           [76, 79, 84, None, 81, 79, 76, None], [72, None, 76, 79, 81, None, 79, 76],
           [77, 76, 74, 77, 81, None, 79, 77], [79, 83, 86, None, 83, 79, 74, None]]
    if SEED % 2: mel = mel[4:] + mel[:4]
    cache = {}
    for bar in range(nb // 4):
        t0 = bar * 4 * beat; ci = bar % 4; sh = shapes[ci]
        for (pos, d, v) in strum:
            order = sh if d > 0 else sh[::-1]
            for k, n in enumerate(order):
                key = (n, round(v, 2))
                if key not in cache: cache[key] = ks(n, 1.0, 0.5 + 0.3 * v)
                put(t0 + pos * beat + k * 0.012, cache[key], 0.16 * v, -0.25)
        put(t0, tri(roots[ci] - 12 + 12, beat * 1.5), 0.3)
        put(t0 + 2 * beat, tri(roots[ci], beat * 1.5), 0.25)
        for b in range(4):
            put(t0 + b * beat, kick() if b % 2 == 0 else clap(), 0.35 if b % 2 == 0 else 0.4, 0.15)
            put(t0 + b * beat + beat / 2, noise(0.05, 70), 0.05, 0.3)
        for k, n in enumerate(mel[bar % 8]):
            if n: put(t0 + k * beat / 2, glock(n + 12, beat * 0.9), 0.11, 0.3)
    te = nb * beat
    for k, n in enumerate([67, 60, 64, 72]):
        put(te + k * 0.03, ks(n, 2.2, 0.8), 0.22, -0.25)
    put(te, tri(36, 2.2), 0.35); put(te, glock(84, 2.2), 0.12, 0.3); put(te, kick(), 0.4)
else:
    sys.exit("phong cách chưa có: " + STYLE)

n = int(DUR * SR); mix = np.stack([L[:n], R[:n]], 1)
fo = int(0.25 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix /= max(1e-9, np.abs(mix).max()) / 0.89
with wave.open(OUT, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype("<i2").tobytes())
print(f"Đã soạn '{STYLE}' {DUR}s, hợp âm kết ở {nb * beat:.2f}s → {OUT}")
