"""67 u decimalama pi na krugu, kvadrant = 10.000 decimala (Srećkova ideja, kod Claude).
Levo: Q1 (0–10k) i Q2 (10k–20k) kao ogledalo preko vertikalne ose. Desno: pun krug, 40.000 decimala = 360°."""
import numpy as np, mpmath, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.stats import ks_2samp, chisquare
N = 40000
mpmath.mp.dps = N + 50
s = mpmath.nstr(mpmath.pi, N + 40, strip_zeros=False)[2:N+2]
p = np.array([i + 1 for i in range(N - 1) if s[i:i+2] == "67"])
Q = np.bincount(((p - 1) // 10000).astype(int), minlength=4)[:4]
A = p[p <= 10000]; B = p[(p > 10000) & (p <= 20000)] - 10000
ks = ks_2samp(A, B); chi = chisquare(Q)
print("kvadranti (po 10.000):", list(Q), "ukupno", Q.sum(), "hi-kvadrat p =", round(chi.pvalue, 2))
print(f"ogledalo Q1/Q2: KS {ks.statistic:.3f}, p = {ks.pvalue:.2f}")
# parovi u ogledalu: pozicija x u Q1 i 10000-x... ne, ogledalo preko vertikale: ugao 90°-a <-> 90°+a, tj. x u Q1 <-> (10000-x) u Q2
Bm = 10000 - B
blizu = sum(np.min(np.abs(Bm - a)) <= 5 for a in A)
rng = np.random.default_rng(1)
sl = [sum(np.min(np.abs(np.sort(rng.integers(1, 10001, len(B))) - a)) <= 5 for a in A) for _ in range(500)]
print(f"pojave iz Q1 koje imaju par u ogledalu u Q2 (±5 decimala): {blizu}; slučajno: {np.mean(sl):.1f} ± {np.std(sl):.1f}")

INK, B1, O1 = "#191919", "#257de0", "#f47230"
fig, ax = plt.subplots(1, 2, figsize=(12, 6.4), constrained_layout=True)
t = np.linspace(0, 2*np.pi, 400)
for a in ax:
    a.plot(np.cos(t), np.sin(t), color="#cccccc", lw=1); a.set_aspect("equal"); a.axis("off")
    a.axhline(0, color="#cccccc", lw=0.8); a.axvline(0, color="#cccccc", lw=0.8)
ang = lambda x: 2*np.pi * x / 40000           # 10.000 decimala = 90°
def crtaj(a, th, c, lab=None):
    a.scatter(np.cos(th), np.sin(th), s=26, color=c, edgecolor="white", lw=1, zorder=3, label=lab)
    for u in th: a.plot([0.9*np.cos(u), np.cos(u)], [0.9*np.sin(u), np.sin(u)], color=c, lw=1)
crtaj(ax[0], ang(A), B1, f"Q1, decimale 1–10.000: {len(A)}")
crtaj(ax[0], ang(B + 10000), O1, f"Q2, decimale 10.001–20.000: {len(B)}")
ax[0].set_ylim(-0.3, 1.1); ax[0].set_xlim(-1.1, 1.1)
ax[0].set_title(f"Q1 i Q2 kao ogledalo preko vertikale\nKS p = {ks.pvalue:.2f}; parova u ogledalu (±5): {blizu}, slučajno {np.mean(sl):.0f}±{np.std(sl):.0f}", color=INK, loc="left")
ax[0].legend(frameon=False, loc="lower center")
for k, c in enumerate([B1, O1, "#00b894", "#f2a600"]):
    crtaj(ax[1], ang(p[(p > k*10000) & (p <= (k+1)*10000)]), c)
for k, (x, y) in enumerate([(0.45, 0.45), (-0.45, 0.45), (-0.45, -0.45), (0.45, -0.45)]):
    ax[1].text(x, y, f"Q{k+1}\n{Q[k]}", ha="center", va="center", color=INK, fontsize=14)
ax[1].set_title(f"Pun krug: 40.000 decimala, kvadrant = 10.000\nočekivano ~100 po kvadrantu; hi-kvadrat p = {chi.pvalue:.2f}", color=INK, loc="left")
fig.savefig("pi67_krug.png", dpi=130, bbox_inches="tight", pad_inches=0.3)
