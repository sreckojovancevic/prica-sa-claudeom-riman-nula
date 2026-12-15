"""Zvuk zete po realnoj osi od s = -2 do s = 10 (Srecko: "sound from abyss"). Kod: Claude (Anthropic, Claude Opus 5.5).
Jedna sekunda = jedna jedinica s. Vrednost zeta(s) -> visina tona: f = 220 Hz * 2^(arctan(zeta)/(pi/2)), opseg 110-440 Hz,
nula = 220 Hz (preslikavanje je izbor, ne posledica formule). Zvono na s = -2 (trivijalna nula); klikovi samo na prostim 2, 3, 5, 7.
Pol u s = 1 se cuje kao skok sa dna (110 Hz) na vrh (438 Hz).
Primer: python zvuk_zete_osa.py   -> zvuk_zete_-2_10.wav, zvuk_zete_-2_10.png"""
import numpy as np, wave, mpmath as mp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

fs = 44100; a, b = -2.0, 10.0
t = np.arange(int((b - a) * fs)) / fs; s = a + t
sg = np.linspace(a, b, 4801); sg = sg[np.abs(sg - 1) > 1e-9]
zv = np.array([float(mp.zeta(x)) for x in sg])
f = 220 * 2 ** (np.arctan(np.interp(s, sg, zv)) / (np.pi / 2))
faza = 2 * np.pi * np.cumsum(f) / fs
y = 0.5 * np.sin(faza) + 0.15 * np.sin(2 * faza)
for p in (2, 3, 5, 7):                                   # klik samo na prostim
    i = int((p - a) * fs); n = int(0.015 * fs); k = np.arange(n)
    y[i:i + n] += 0.8 * np.sin(2 * np.pi * 1500 * k / fs) * np.exp(-k / (0.004 * fs))
n = int(1.2 * fs); tt = np.arange(n) / fs                # zvono na s = -2 (nula)
y[:n] += 0.5 * np.exp(-3 * tt) * (np.sin(2 * np.pi * 880 * tt) + 0.5 * np.sin(2 * np.pi * 1320 * tt))
y = 0.85 * y / np.abs(y).max()
with wave.open("zvuk_zete_-2_10.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(fs); w.writeframes((y * 32767).astype(np.int16).tobytes())

fig, axs = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
axs[0].plot(sg, np.clip(zv, -4, 4), lw=1); axs[0].axhline(0, color="gray", lw=0.5); axs[0].axvline(1, color="r", ls=":", lw=0.8)
for k, lab in ((-2, "nula (−2)"), (1, "pol (1)"), (2, "π²/6"), (-1, "−1/12"), (0, "−½")):
    axs[0].annotate(lab, (k, np.clip(float(mp.zeta(k)) if k != 1 else 3.5, -4, 4)), fontsize=8, xytext=(4, 6), textcoords="offset points")
for p in (2, 3, 5, 7):
    for ax in axs: ax.axvline(p, color="green", lw=0.8, alpha=0.6)
axs[0].set_ylabel("ζ(s) (odsečeno na ±4)"); axs[0].set_ylim(-4.2, 4.2)
axs[1].plot(s[::50], f[::50], lw=1, color="C1"); axs[1].set_ylabel("visina tona (Hz)"); axs[1].axhline(220, color="gray", lw=0.5)
axs[1].set_xlabel("s (sekunda = jedinica; zeleno: klikovi na prostim 2, 3, 5, 7)")
fig.suptitle("Zvuk zete po realnoj osi od −2 do 10 („zvuk iz ponora“): vrednost → visina tona (0 = 220 Hz)", fontsize=10)
fig.tight_layout(); fig.savefig("zvuk_zete_-2_10.png", dpi=120)
