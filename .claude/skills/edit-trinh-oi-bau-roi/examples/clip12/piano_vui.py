"""Soạn nhạc piano không lời (tự tổng hợp, không bản quyền): phần BUỒN → chuyển sang phần VUI đúng lúc chuyển cảnh.

Chạy:  ~/video-tools/whisper-venv/bin/python piano.py out.wav <tổng-giây> <giây-chuyển-sang-vui>
  - Buồn: La thứ, Am–F–C–G, mỗi hợp âm 2s, rải nốt + giai điệu nhẹ.
  - Vui: Đô trưởng (cùng giọng nên không lệch), C–G/B–Am–F (1,4s mỗi hợp âm) → hợp âm kết C ở (chuyển + 5,8s).
  - Hợp âm kết cần ngân ≥1,7s TRƯỚC khi video hết, nếu không câu nhạc bị cụt (Mira đã bắt lỗi này)
    → video phải dài ≥ chuyển + 7,5s. Script sẽ cảnh báo nếu ngắn hơn.
  - Đặt <giây-chuyển> = lúc bắt đầu chuyển mờ sang cảnh vui (offset của xfade).
"""
import numpy as np, wave, sys

out_path, DUR = sys.argv[1], float(sys.argv[2])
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



# --- VUI suốt bài (clip vui/chia sẻ): C G Am F lặp, mỗi hợp âm 1,2s, rải 8 nốt; kết C ngân ~2,4s cuối ---
happy = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]
mels = [[72, 76, 79, 76], [74, 79, 74, 71], [72, 76, 81, 76], [77, 76, 72, 74]]
D = 1.2; final = DUR - 2.4; nbar = int(final / D); D = final / nbar; t = 0.05
for k in range(nbar):
    bass, ch = happy[k % 4]
    note(t, bass, 0.5, 3); note(t, bass - 12, 0.3, 3)
    pat = [ch[0], ch[1], ch[2], ch[1]] * 2
    for j, n in enumerate(pat):
        note(t + D / 8 * j, n, 0.22, 2)
    m = mels[k % 4] if (k // 4) % 2 == 0 else mels[k % 4][:2]
    for j, n in enumerate(m):
        note(t + D / len(m) * j, n, 0.34 if j == 0 else 0.28, 2.5)
    t += D
note(t, 36, 0.55, 6); note(t, 48, 0.45, 6)
for j, n in enumerate([60, 64, 67, 72, 76]):
    note(t + 0.12 * j, n, 0.3, 6)
TURN = 0
print(f"hợp âm kết ở {t:.2f}s")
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
print(f"Đã soạn {DUR}s, hợp âm kết ở {final:.2f}s → {out_path}")
