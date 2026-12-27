"""67 u decimalama pi posle referentne tačke 22.071.977 (sledećih 40.000 decimala, kvadrant = 10.000).
Levo: krug sa kvadrantima. Desno: unutar kruga, ugao = pozicija, udaljenost = razmak do sledeće 67.
Srećkova ideja, kod Claude. Računanje: gmpy2.const_pi (~40 s)."""
import gmpy2, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.stats import chisquare
R, N = 22071977, 40000
gmpy2.get_context().precision = int((R + N + 100) * 3.3219281) + 64
s = gmpy2.mpz(gmpy2.floor(gmpy2.const_pi() * gmpy2.mpz(10) ** (R + N + 10))).digits(10)
seg = s[R:R + N + 1]                         # seg[0] = decimala R (= 7), seg[k] = decimala R+k
print("decimale od", R, ":", seg[:12])
p = np.array([k for k in range(N) if seg[k:k+2] == "67"])   # k = pomak od tačke
print("pojava 67:", len(p), " prve:", list(p[:8] + R))
Q = np.bincount(p // 10000, minlength=4)[:4]; chi = chisquare(Q)
print("kvadranti:", list(Q), "p =", round(chi.pvalue, 2))
th = 2*np.pi * p / N
g = np.diff(np.r_[p, p[0] + N]); r = np.sqrt(g / g.max())
# test za ∞: da li su tačke u desnoj i levoj polovini nagomilane, a u sredini (blizu vertikale kroz centar) prazne
x = r*np.cos(th); centar = (np.abs(x) < 0.15).mean()
print(f"udeo tačaka u središnjoj traci |x|<0.15: {centar:.2f}")
INK, B1, O1 = "#191919", "#257de0", "#f47230"
fig, ax = plt.subplots(1, 2, figsize=(13, 6.5), constrained_layout=True)
t = np.linspace(0, 2*np.pi, 400)
for a in ax:
    a.plot(np.cos(t), np.sin(t), color="#cccccc", lw=1); a.set_aspect("equal"); a.axis("off")
    a.axhline(0, color="#cccccc", lw=.8); a.axvline(0, color="#cccccc", lw=.8)
for u in th: ax[0].plot([.9*np.cos(u), np.cos(u)], [.9*np.sin(u), np.sin(u)], color=B1, lw=.8)
ax[0].plot([.85, 1.05], [0, 0], color=O1, lw=3)
ax[0].text(1.07, 0.03, "22.071.977", color=INK, fontsize=9)
for k, (xx, yy) in enumerate([(.45, .45), (-.45, .45), (-.45, -.45), (.45, -.45)]):
    ax[0].text(xx, yy, f"Q{k+1}\n{Q[k]}", ha="center", va="center", color=INK, fontsize=14)
ax[0].set_title(f"67 posle tačke 22.071.977: {len(p)} pojava u 40.000 decimala\nočekivano ~100 po kvadrantu; hi-kvadrat p = {chi.pvalue:.2f}", color=INK, loc="left")
ax[1].scatter(x, r*np.sin(th), s=12, color=B1, edgecolor="white", lw=.5)
ax[1].set_title("Unutar kruga: ugao = pozicija, udaljenost = razmak do sledeće\nda je ∞, tačke bi bile u dve petlje sa praznom sredinom", color=INK, loc="left")
fig.savefig("pi67_od_tacke.png", dpi=120, bbox_inches="tight", pad_inches=.3)
