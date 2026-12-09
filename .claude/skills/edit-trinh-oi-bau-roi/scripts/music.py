"""Soạn nhạc nền KHÔNG BẢN QUYỀN (tự tổng hợp bằng numpy) theo PHONG CÁCH clip.

Chạy:  ~/video-tools/whisper-venv/bin/python music.py <phong-cách> out.wav <tổng-giây> [--freeze GIÂY] [--seed N]

Phong cách (chọn theo cảm xúc clip):
  hai       hài / meme: marimba nhảy nhót + pizzicato "bùm-chát" + mõ gỗ, 132 bpm.
            --freeze T: tới giây T nhạc tắt cái "bụp" + tiếng "boing", rồi kèn trombone "oa oa oa oaaa"
            (mẫu meme "đứng hình / quê độ") ngân tới hết video.
  dethuong  dễ thương / em bé / nhật kí: hộp nhạc (glockenspiel) ru 3/4 + piano trầm nhẹ.
  soidong   sôi động / khoe đồ / tập thể dục / quẩy: trống 4/4, vỗ tay, đàn pluck, bass, 118 bpm.
  chill     đời thường / vlog / skincare / ăn uống: lofi e-piano hợp âm 7, trống nhẹ lệch nhịp, tiếng đĩa than.
  tomo      tò mò / câu đố / hồi hộp (vd "trai hay gái?"): pizzicato giọng thứ + tiếng tích tắc, kết bằng hợp âm trưởng.
  thatvong  thất vọng / quê độ: kèn trombone "oa oa oa oaaaa" trọn câu (cần ≥2,2s).
  thatvong2 thất vọng kiểu "vĩ cầm buồn tí hon": vĩ cầm rung rên 3 nốt đi xuống + hợp âm La thứ (cần ≥2s).
  ve        tiếng dế/ve đêm "im lặng ngượng" (meme đứng hình, quê độ) — không phải nhạc, dùng làm hiệu ứng.
  vui       piano vui suốt bài (giống examples/clip12/piano_vui.py).
  (buồn → vui thì dùng piano.py <out> <giây> <giây-chuyển-vui>)

Mọi phong cách đều kết bằng hợp âm chủ ngân ~2,2s cuối (Mira yêu cầu câu nhạc phải trọn vẹn,
không cụt) — script tự co giãn nhịp cho vừa độ dài video.
"""
import numpy as np, wave, sys

args = sys.argv[1:]
STYLE, OUT, DUR = args[0], args[1], float(args[2])
FREEZE = float(args[args.index("--freeze") + 1]) if "--freeze" in args else None
np.random.seed(int(args[args.index("--seed") + 1]) if "--seed" in args else 7)
SR = 48000
L = np.zeros(int(SR * (DUR + 8))); R = np.zeros_like(L)


def hz(n): return 440 * 2 ** ((n - 69) / 12)


def put(t, s, vol=1.0, pan=0.0):
    """Đặt âm thanh s ở giây t; pan -1 trái … 1 phải."""
    if t >= DUR or t < 0: return
    i = int(t * SR); s = s[:len(L) - i] * vol
    L[i:i + len(s)] += s * np.sqrt((1 - pan) / 2) * 1.41
    R[i:i + len(s)] += s * np.sqrt((1 + pan) / 2) * 1.41


def env(N, a=0.004, d=1.0, rel=0.05):
    tt = np.arange(N) / SR
    e = np.minimum(tt / a, 1) * np.exp(-tt * d)
    r = int(SR * rel); e[-r:] *= np.linspace(1, 0, r)
    return e


# ---------- nhạc cụ ----------
def piano(n, length=3.0, vel=0.5):
    f = hz(n); N = int(SR * length); tt = np.arange(N) / SR; s = np.zeros(N); B = 0.0004
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + B * k * k)
        if fk > SR / 2.2: break
        s += (1 / k ** 1.6) * (0.6 + 0.4 * vel) ** k * np.sin(2 * np.pi * fk * tt + np.random.rand() * 6) \
             * np.exp(-tt * (0.9 + 0.55 * k) * (f / 260) ** 0.35)
    return s * env(N, 0.006, 0, 0.3) * vel


def marimba(n, length=0.9):
    f = hz(n); N = int(SR * length); tt = np.arange(N) / SR
    s = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 5) + 0.35 * np.sin(2 * np.pi * f * 3.93 * tt) * np.exp(-tt * 22) \
        + 0.12 * np.sin(2 * np.pi * f * 9.2 * tt) * np.exp(-tt * 60)
    return s * env(N, 0.002, 0, 0.05)


def glock(n, length=2.5):
    f = hz(n); N = int(SR * length); tt = np.arange(N) / SR; s = np.zeros(N)
    for r, a, d in [(1, 1, 1.6), (2.76, .35, 4), (5.40, .18, 7), (8.93, .08, 11)]:
        s += a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt * d)
    return s * env(N, 0.001, 0, 0.2)


def pluck(n, length=0.6, bright=0.5):
    """Karplus-Strong: dây gảy (pizzicato / ukulele)."""
    f = hz(n); N = int(SR * length); p = max(2, int(SR / f))
    buf = np.random.uniform(-1, 1, p)
    for _ in range(int((1 - bright) * 4)): buf = 0.5 * (buf + np.roll(buf, 1))   # bớt chói
    out = np.zeros(N); k = 0
    while k < N:
        m = min(p, N - k); out[k:k + m] = buf[:m]
        buf = 0.5 * (buf + np.roll(buf, -1)) * 0.997
        k += p
    return out * env(N, 0.001, 0, 0.05)


def bass(n, length=0.3):
    f = hz(n); N = int(SR * length); tt = np.arange(N) / SR
    return (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * env(N, 0.004, 4, 0.04)


def epiano(n, length=2.0, vel=0.4):
    f = hz(n); N = int(SR * length); tt = np.arange(N) / SR
    s = np.sin(2 * np.pi * f * tt + 0.6 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3)) * np.exp(-tt * 0.6)
    return s * (1 + 0.15 * np.sin(2 * np.pi * 4.5 * tt)) * env(N, 0.004, 0, 0.2) * vel


def kick():
    N = int(SR * 0.3); tt = np.arange(N) / SR
    ph = 2 * np.pi * np.cumsum(45 + 90 * np.exp(-tt * 30)) / SR
    return np.sin(ph) * np.exp(-tt * 12)


def noise_hit(dec=25, length=0.2, hp=True):
    N = int(SR * length); n = np.random.uniform(-1, 1, N)
    if hp: n = np.diff(n, prepend=0) * 0.6
    return n * np.exp(-np.arange(N) / SR * dec)


def clap():
    s = np.zeros(int(SR * 0.25))
    for d in (0, 0.011, 0.022): x = noise_hit(60, 0.2); i = int(d * SR); s[i:i + len(x)] += x[:len(s) - i]
    return s * 0.6


def woodblock(f=900):
    N = int(SR * 0.08); tt = np.arange(N) / SR
    return np.sin(2 * np.pi * f * tt) * np.exp(-tt * 70)


def boing():
    N = int(SR * 0.55); tt = np.arange(N) / SR
    f = 520 * np.exp(-tt * 2.6) * (1 + 0.08 * np.sin(2 * np.pi * 16 * tt))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(N, 0.003, 3, 0.08)


def violin(n, length, vol=1.0):
    """Vĩ cầm (sóng răng cưa cộng hưởng thân đàn + rung, kéo vĩ chậm)."""
    N = int(SR * length); tt = np.arange(N) / SR
    vib = 1 + 0.009 * np.minimum(tt / 0.25, 1) * np.sin(2 * np.pi * 5.8 * tt)
    ph = 2 * np.pi * np.cumsum(hz(n) * vib) / SR; s = np.zeros(N)
    for k in range(1, 16):
        body = 1 + 0.8 * np.exp(-((hz(n) * k - 2800) / 900) ** 2) + 0.6 * np.exp(-((hz(n) * k - 450) / 150) ** 2)
        s += np.sin(k * ph) / k * body
    return s * env(N, 0.12, 0, 0.25) * vol


def trombone(n, length, bend=0.0):
    """Kèn trombone 'oa' (đổi độ sáng theo thời gian + rung)."""
    N = int(SR * length); tt = np.arange(N) / SR
    vib = 1 + (0.012 * np.minimum(tt / 0.5, 1) * np.sin(2 * np.pi * 5.5 * tt) if length > 0.8 else 0)
    f = hz(n) * vib * 2 ** (bend * tt / length / 12)
    ph = 2 * np.pi * np.cumsum(f) / SR
    bright = np.minimum(tt / 0.12, 1) * (0.55 + 0.45 * np.exp(-tt * 2))
    s = np.zeros(N)
    for k in range(1, 14):
        s += np.sin(k * ph) / k * np.exp(-k / (1.2 + 6 * bright))
    return s * env(N, 0.04, 0.3 if length > 0.8 else 0, 0.12)


def fit(beats_total, beat0):
    """Co giãn độ dài phách để hợp âm kết rơi đúng (tổng - 2,2s)."""
    end = DUR - 2.2
    nb = max(4, round(end / beat0 / beats_total) * beats_total)
    return end / nb, nb, end


def final_chord(t, notes, inst=piano, vol=0.35):
    for j, n in enumerate(notes): put(t + 0.03 * j, inst(n, 3.5) if inst is piano else inst(n, 3.0), vol)


# ---------- phong cách ----------
if STYLE == "hai":
    stop = FREEZE if FREEZE else DUR - 2.2
    beat = 60 / 132; nb = max(4, round(stop / beat / 2) * 2); beat = stop / nb if not FREEZE else beat
    prog = [(53, [57, 60, 65]), (48, [58, 60, 64]), (53, [57, 60, 65]), (48, [58, 60, 64]),
            (58, [58, 62, 65]), (53, [57, 60, 65]), (48, [58, 60, 64]), (53, [57, 60, 65])]
    mel = [[72, None, 69, 72, 74, 72, 69, None], [70, None, 67, 70, 72, 70, 67, 64],
           [72, 74, 76, 77, 76, 74, 72, None], [70, 69, 67, 69, 70, 72, 74, None],
           [74, None, 70, 74, 77, 74, 70, None], [72, None, 69, 72, 77, 76, 74, 72],
           [70, 72, 70, 67, 64, 67, 70, 72], [77, None, 72, None, 69, None, 65, None]]
    t = 0.02; k = 0
    while t < stop - 0.01:
        bar = k // 2; bassn, ch = prog[bar % 8]
        put(t, pluck(bassn - 12 if k % 2 == 0 else bassn - 5, 0.35, 0.3), 0.7, -0.2)     # bùm
        put(t + beat / 2, sum(pluck(n, 0.25, 0.4) for n in ch) / 2, 0.45, 0.25)       # chát
        put(t + beat / 2, woodblock(1100 if k % 2 else 900), 0.18, 0.4)
        for j in (0, 1):
            n = mel[bar % 8][(k % 2) * 4 + j * 2]; n2 = mel[bar % 8][(k % 2) * 4 + j * 2 + 1]
            if n and t + j * beat / 2 < stop: put(t + j * beat / 2, marimba(n), 0.5, 0.1)
            if n2 and t + j * beat / 2 + beat / 4 < stop: put(t + j * beat / 2 + beat / 4, marimba(n2), 0.42, 0.1)
        t += beat; k += 1
    if FREEZE:
        # cắt cụt mọi thứ tại FREEZE (kiểu "đứng hình"), rồi boing + trombone quê độ
        i = int(FREEZE * SR); fade = int(SR * 0.03)
        for ch_ in (L, R): ch_[i:i + fade] *= np.linspace(1, 0, fade); ch_[i + fade:] = 0
        put(FREEZE, boing(), 0.55)
        rest = DUR - FREEZE - 0.55; short = min(0.42, (rest - 1.9) / 3)
        t = FREEZE + 0.55
        for n in (65, 64, 63):
            put(t, trombone(n - 12, short * 0.92), 0.5); t += short
        put(t, trombone(62 - 12, DUR - t + 0.3, bend=-0.6), 0.55)
        put(t, bass(38, 1.6), 0.3)
    else:
        final_chord(stop, [41, 53, 57, 60, 65, 69], piano, 0.4); put(stop, marimba(77, 2), 0.4)

elif STYLE == "dethuong":
    beat, nb, end = fit(3, 0.42)
    prog = [(48, [60, 64, 67]), (45, [60, 64, 69]), (41, [60, 65, 69]), (43, [59, 62, 67])]
    mel = [[76, 79, 84], [81, 79, 76], [77, 76, 74], [74, 71, 74], [76, 72, 76], [81, 84, 81], [77, 81, 77], [79, 74, 71]]
    for k in range(nb):
        t = 0.03 + k * beat; bar = k // 3; b = k % 3; bassn, ch = prog[bar % 4]
        if b == 0: put(t, piano(bassn, 2.5, 0.4), 0.6)
        else: put(t, piano(ch[b], 1.5, 0.25), 0.35, 0.2 * (b - 1.5))
        put(t, glock(mel[bar % 8][b]), 0.33, 0.15)
    final_chord(end, [36, 48, 60, 64, 67]); put(end, glock(84, 3), 0.35)

elif STYLE == "soidong":
    beat, nb, end = fit(4, 60 / 118)
    prog = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62])]
    hook = [76, 76, 74, 72, 74, 76, 79, 76]
    for k in range(nb):
        t = 0.03 + k * beat; bar = k // 4; bassn, ch = prog[bar % 4]
        put(t, kick(), 0.7)
        if k % 2: put(t, clap(), 0.35, 0.1)
        for h in (0, 0.5): put(t + h * beat, noise_hit(90, 0.06), 0.12 if h else 0.07, 0.35)
        for h in (0, 0.5): put(t + h * beat, bass(bassn - 12, beat * 0.45), 0.5)
        if k % 2 == 1 or bar % 2: put(t + beat / 2, sum(pluck(n, 0.3, 0.7) for n in ch) / 2.5, 0.5, -0.2)
        if bar >= 2: put(t, pluck(hook[(k % 8)] , 0.35, 0.8), 0.32, 0.2)
    put(end, kick(), 0.7); final_chord(end, [45, 57, 60, 64, 69], piano, 0.4)
    put(end, sum(pluck(n, 2.0, 0.6) for n in [57, 60, 64, 69]) / 2, 0.4)

elif STYLE == "chill":
    beat, nb, end = fit(4, 60 / 80)
    prog = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]
    for k in range(nb):
        t = 0.03 + k * beat; bar = k // 4; ch = prog[bar % 4]
        if k % 4 == 0:
            for j, n in enumerate(ch): put(t + 0.02 * j, epiano(n, beat * 4.2), 0.32, -0.15)
            put(t, bass(ch[0] - 12, beat * 2), 0.45)
        if k % 2 == 0: put(t, kick(), 0.45)
        else: put(t + 0.03, noise_hit(30, 0.18), 0.16, 0.1)
        put(t + beat * 0.58, noise_hit(120, 0.04), 0.06, 0.4)
        if k % 4 == 2: put(t + beat / 2, epiano(ch[3] + 12, 1.2, 0.3), 0.3, 0.2)
    for j, n in enumerate([41, 53, 57, 60, 64, 67]): put(end + 0.04 * j, epiano(n, 3.2, 0.4), 0.35)
    crackle = np.zeros(len(L)); idx = np.random.randint(0, int(DUR * SR), int(DUR * 30)); crackle[idx] = np.random.uniform(-1, 1, len(idx))
    L += crackle * 0.05 + np.random.randn(len(L)) * 0.002; R += crackle * 0.05 + np.random.randn(len(L)) * 0.002

elif STYLE == "tomo":
    beat, nb, end = fit(4, 60 / 100)
    line = [45, 52, 48, 52, 45, 52, 47, 52, 44, 52, 47, 52, 45, 52, 48, 51]
    for k in range(nb):
        t = 0.03 + k * beat
        for h in (0, 0.5):
            put(t + h * beat, pluck(line[(2 * k + int(h * 2)) % 16] + 12, 0.3, 0.35), 0.55, -0.2)
        put(t, woodblock(1500 if k % 2 else 1200), 0.14, 0.4)          # tích tắc
        if k % 8 == 6: put(t, pluck(76, 0.6, 0.6), 0.3, 0.2)
        if k % 8 == 7: put(t, pluck(75, 0.6, 0.6), 0.3, 0.2)
    final_chord(end, [33, 45, 57, 61, 64, 69])   # kết La trưởng (sáng ra, như "à hoá ra là…")
    put(end, glock(81, 3), 0.3)

elif STYLE == "vui":
    beat, nb, end = fit(8, 0.15)
    happy = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]
    mels = [[72, 76, 79, 76], [74, 79, 74, 71], [72, 76, 81, 76], [77, 76, 72, 74]]
    for k in range(nb // 8):
        t = 0.05 + k * beat * 8; D = beat * 8; b, ch = happy[k % 4]
        put(t, piano(b, 3, 0.5)); put(t, piano(b - 12, 3, 0.3))
        for j, n in enumerate([ch[0], ch[1], ch[2], ch[1]] * 2): put(t + D / 8 * j, piano(n, 2, 0.22))
        for j, n in enumerate(mels[k % 4]): put(t + D / 4 * j, piano(n, 2.5, 0.32))
    final_chord(end, [36, 48, 60, 64, 67, 72, 76])
elif STYLE == "thatvong":
    # kèn quê độ trọn câu: 3 nốt ngắn đi xuống nửa cung + nốt dài rung, chia theo độ dài
    sh = min(0.42, max(0.25, (DUR - 1.3) / 3.6)); t = 0.03
    for n in (53, 52, 51):
        put(t, trombone(n, sh * 0.9), 0.55); t += sh
    put(t, trombone(50, DUR - t + 0.3, bend=-0.6), 0.6); put(t, bass(38, 1.8), 0.3)
elif STYLE == "thatvong2":
    sh = min(0.5, max(0.3, (DUR - 1.2) / 2.5)); t = 0.03
    for n in (72, 71):
        put(t, violin(n, sh * 1.05), 0.35, 0.15); t += sh
    put(t, violin(69, DUR - t + 0.3), 0.4, 0.15)
    for n in (45, 57, 60, 64): put(t, piano(n, 3.0, 0.35), 0.35, -0.2)
    put(0.03, violin(57, DUR, 0.5), 0.12, -0.3)
elif STYLE == "ve":
    # tiếng dế/ve đêm "im lặng ngượng ngùng" — 3 con dế ở 3 phía + nền đêm rất nhỏ
    for f0, pan, vol, per in [(4300, -0.5, 0.5, 0.46), (4750, 0.55, 0.42, 0.53), (3900, 0.1, 0.22, 0.61)]:
        t = np.random.uniform(0, per)
        while t < DUR:
            for p in range(np.random.choice([3, 4])):
                N = int(SR * 0.024); tt = np.arange(N) / SR
                s = np.sin(2 * np.pi * f0 * tt) * np.sin(np.pi * tt / tt[-1]) ** 2
                put(t + p * 0.04, s, vol * np.random.uniform(0.8, 1.0), pan)
            t += per * np.random.uniform(0.9, 1.1)
    night = np.cumsum(np.random.randn(len(L))); night -= np.convolve(night, np.ones(400) / 400, "same")
    L += night * 0.0015; R += np.roll(night, 999) * 0.0015
else:
    sys.exit("Phong cách không có: " + STYLE)

# ---------- trộn: vang nhẹ, fade cuối, chuẩn hoá ----------
n = int(SR * DUR); x = np.stack([L[:n], R[:n]], 1)
rev = np.zeros_like(x)
for d, g in [(0.029, .3), (0.043, .26), (0.067, .22), (0.109, .17), (0.157, .13), (0.223, .1), (0.307, .07)]:
    k = int(d * SR); rev[k:, 0] += g * x[:-k, 1]; rev[k:, 1] += g * x[:-k, 0]
x = x + (0.25 if STYLE in ("soidong", "hai") else 0.0 if STYLE == "ve" else 0.45) * rev
fade = int(SR * 1.2); x[-fade:] *= (np.linspace(1, 0, fade) ** 1.5)[:, None]
x = x / np.max(np.abs(x)) * 0.85
with wave.open(OUT, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes())
print(f"Đã soạn '{STYLE}' {DUR}s" + (f", đứng hình ở {FREEZE}s" if FREEZE else f", hợp âm kết ở {DUR - 2.2:.2f}s") + f" → {OUT}")
