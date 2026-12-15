"""Zvuk nule (Srecko): 24 rasporeda tonova 2, 3, 5, 7 jedan za drugim. Kod: Claude (Anthropic, Claude Opus 5.5).
Ton prostog p: 110 Hz * ln p / ln 2. Raspored jedan za drugim je kompozicija nad tim tonovima; u eksplicitnoj formuli
svi sviraju istovremeno (akord).  Primer: python zvuk_nule_24.py  -> zvuk_nule_24.wav, zvuk_nule_24.txt"""
import numpy as np, wave, itertools
fs = 44100; P = [2, 3, 5, 7]; f = {p: 110.0 * np.log(p) / np.log(2) for p in P}
ton, pt, pm = 0.35, 0.05, 0.6
def nota(freq):
    t = np.arange(int(ton * fs)) / fs; env = np.minimum(1, t / 0.01) * np.exp(-3 * t)
    return (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(4 * np.pi * freq * t)) * env
delovi, spisak = [], []
for perm in itertools.permutations(P):
    for p in perm: delovi += [nota(f[p]), np.zeros(int(pt * fs))]
    delovi.append(np.zeros(int(pm * fs))); spisak.append("-".join(map(str, perm)))
y = np.concatenate(delovi); y = 0.8 * y / np.abs(y).max()
with wave.open("zvuk_nule_24.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(fs); w.writeframes((y * 32767).astype(np.int16).tobytes())
mel = 4 * (ton + pt) + pm
L = ["Zvuk nule: 24 rasporeda tonova 2, 3, 5, 7 (Sreckova ideja, 15. dec 2026)",
     "Tonovi: 2 = 110 Hz, 3 = 174,3 Hz, 5 = 255,4 Hz, 7 = 308,8 Hz (110 Hz * ln p / ln 2)",
     f"Svaka melodija: 4 tona po {ton} s, pa pauza {pm} s. Ukupno {len(y)/fs:.0f} s.", ""]
L += [f"{i+1:2d}. {s}   (od {i*mel:5.1f} s)" for i, s in enumerate(spisak)]
open("zvuk_nule_24.txt", "w").write("\n".join(L) + "\n")
