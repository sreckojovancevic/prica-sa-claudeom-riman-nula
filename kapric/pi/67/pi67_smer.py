"""Isti crtež 67 u decimalama pi (40.000 decimala, kvadrant = 10.000) u oba smera iscrtavanja.
+ : suprotno od kazaljke (decimala n -> ugao +θ);  − : u smeru kazaljke (n -> −θ). Srećkova ideja, kod Claude."""
import numpy as np, mpmath, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
N = 40000; mpmath.mp.dps = N + 50
s = mpmath.nstr(mpmath.pi, N + 40, strip_zeros=False)[2:N+2]
p = np.array([i + 1 for i in range(N - 1) if s[i:i+2] == "67"])
th = 2*np.pi * p / N
INK, B1, O1 = "#191919", "#257de0", "#f47230"
def kv(t):  # kvadrant iz ugla
    return (np.floor((t % (2*np.pi)) / (np.pi/2))).astype(int)
fig, ax = plt.subplots(1, 3, figsize=(16, 6), constrained_layout=True)
c = np.linspace(0, 2*np.pi, 400)
for a in ax:
    a.plot(np.cos(c), np.sin(c), color="#cccccc", lw=1); a.set_aspect("equal"); a.axis("off")
    a.axhline(0, color="#cccccc", lw=0.8); a.axvline(0, color="#cccccc", lw=0.8)
    a.set_xlim(-1.3, 1.3); a.set_ylim(-1.3, 1.3)
def crtaj(a, t, col, r0=0.9, r1=1.0):
    for u in t: a.plot([r0*np.cos(u), r1*np.cos(u)], [r0*np.sin(u), r1*np.sin(u)], color=col, lw=0.8)
for i, (znak, col, ime) in enumerate([(+1, B1, "+ smer (suprotno od kazaljke)"), (-1, O1, "− smer (u smeru kazaljke)")]):
    t = znak * th; crtaj(ax[i], t, col)
    Q = np.bincount(kv(t), minlength=4)
    for k, (x, y) in enumerate([(0.45, 0.45), (-0.45, 0.45), (-0.45, -0.45), (0.45, -0.45)]):
        ax[i].text(x, y, f"Q{k+1}\n{Q[k]}", ha="center", va="center", color=INK, fontsize=14)
    ax[i].add_patch(FancyArrowPatch((1.18, 0), (1.18*np.cos(znak*0.6), 1.18*np.sin(znak*0.6)),
                    connectionstyle=f"arc3,rad={0.25*znak}", arrowstyle="-|>", mutation_scale=18, color=INK, lw=1.5))
    ax[i].text(1.22, -0.08*znak, "start\n(decimala 1)", fontsize=9, color=INK, va="top" if znak > 0 else "bottom")
    ax[i].set_title(f"{ime}\n398 pojava, 40.000 decimala", color=INK, loc="left")
crtaj(ax[2], th, B1, 0.9, 1.0); crtaj(ax[2], -th, O1, 1.0, 1.1)
poklop = sum(np.min(np.abs(((-th) - u + np.pi) % (2*np.pi) - np.pi)) < 2*np.pi*2/N for u in th)
ax[2].set_title(f"Oba preko jednog kruga\n(unutra +, spolja −); poklapanja: {poklop} od 398", color=INK, loc="left")
fig.savefig("pi67_smer.png", dpi=120, bbox_inches="tight", pad_inches=0.3)
print("poklapanja", poklop)
