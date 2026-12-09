"""Soạn nhạc piano không lời (tự tổng hợp, không bản quyền): phần BUỒN → chuyển sang phần VUI đúng lúc chuyển cảnh.

Chạy:  ~/video-tools/whisper-venv/bin/python piano.py out.wav <tổng-giây> <giây-chuyển-sang-vui>
  - Buồn: La thứ, Am–F–C–G, mỗi hợp âm 2s, rải nốt + giai điệu nhẹ.
  - Vui: Đô trưởng (cùng giọng nên không lệch), C–G/B–Am–F (1,4s mỗi hợp âm) → hợp âm kết C ở (chuyển + 5,8s).
  - Hợp âm kết cần ngân ≥1,7s TRƯỚC khi video hết, nếu không câu nhạc bị cụt (Mira đã bắt lỗi này)
    → video phải dài ≥ chuyển + 7,5s. Script sẽ cảnh báo nếu ngắn hơn.
  - Đặt <giây-chuyển> = lúc bắt đầu chuyển mờ sang cảnh vui (offset của xfade).
"""
import numpy as np, wave, sys

out_path, DUR, TURN = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
SR = 48000
np.random.seed(7)
out = np.zeros(int(SR * (DUR + 8)))


def midi(n):
    return 440 * 2 ** ((n - 69) / 12)


def note(t, n, vel=0.5, length=3.5):
    if t >= DUR:
        return
    f = midi(n); N = int(SR * length); tt = np.arange(N) / SR; s = np.zeros(N); B = 0.0004
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + B * k * k)
        if fk > SR / 2.2:
            break
        amp = (1 / k ** 1.6) * (0.6 + 0.4 * vel) ** k
        dec = np.exp(-tt * (0.9 + 0.55 * k) * (f / 260) ** 0.35)
        s += amp * np.sin(2 * np.pi * fk * tt + np.random.rand() * 6) * dec
    s *= np.minimum(tt / 0.006, 1)
    r = int(SR * 0.4); s[-r:] *= np.linspace(1, 0, r)
    i = int(t * SR); out[i:i + N] += vel * s[:len(out) - i]


# --- BUỒN: lặp Am F C G cho tới lúc chuyển ---
sad = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62])]
mel = {0: [(0, 76)], 1: [(0, 77), (1, 76)], 2: [(0, 72)], 3: [(0, 74), (1, 71)]}
i = 0
while i * 2.0 < TURN - 0.5:
    bass, ch = sad[i % 4]; t = i * 2.0 + 0.05
    note(t, bass, 0.55, 4); note(t, bass + 12, 0.25, 4)
    for j, n in enumerate([ch[0], ch[1], ch[2], ch[1]]):
        if t + 0.5 * j < TURN:
            note(t + 0.5 * j, n, 0.32 if j else 0.38, 3)
    if i % 4 in (0, 2):
        note(t + 1.0, ch[2] + 12, 0.22, 3)
    for dt, n in mel[i % 4]:
        if t + dt < TURN:
            note(t + dt, n, 0.3, 3)
    i += 1

# --- VUI: C G/B Am F → C ---
happy = [(48, [64, 67, 72]), (47, [62, 67, 74]), (45, [64, 69, 72]), (41, [65, 69, 72])]
hb = [1.4, 1.4, 1.4, 1.6]; top = [79, 79, 76, 77]; t = TURN
for k, ((bass, ch), d) in enumerate(zip(happy, hb)):
    note(t, bass, 0.6, 4.5); note(t, bass - 12, 0.35, 4.5)
    for j, n in enumerate([ch[0], ch[1], ch[2], ch[1]]):
        note(t + d / 4 * j, n, 0.3, 3)
    note(t, top[k], 0.42, 3.5)
    t += d
final = t
note(t, 36, 0.55, 6); note(t, 48, 0.45, 6)
for j, n in enumerate([60, 64, 67, 72, 76]):
    note(t + 0.12 * j, n, 0.3, 6)
if DUR < final + 1.7:
    print(f"CẢNH BÁO: hợp âm kết ở {final:.2f}s, video chỉ dài {DUR}s → câu nhạc bị cụt. "
          f"Kéo dài cảnh cuối để video ≥ {final + 1.7:.2f}s.")

x = out[:int(SR * DUR)]
rev = np.zeros_like(x)
for d, g in [(0.031, .35), (0.047, .3), (0.071, .25), (0.113, .2), (0.163, .16), (0.229, .12), (0.311, .09)]:
    k = int(d * SR); rev[k:] += g * x[:-k]
x = x + 0.6 * rev
fade = int(SR * 1.3); x[-fade:] *= np.linspace(1, 0, fade) ** 1.5
x = x / np.max(np.abs(x)) * 0.8
y = np.stack([x, np.roll(x, int(SR * 0.012))], 1)
with wave.open(out_path, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((y * 32767).astype(np.int16).tobytes())
print(f"Đã soạn {DUR}s, chuyển vui ở {TURN}s, hợp âm kết ở {final:.2f}s → {out_path}")
