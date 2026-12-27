"""Osmocifreni nizovi u decimalama pi sa zbirom cifara tačno 8 (prvih ~22 miliona decimala).
Levo: krug u 4 kvadranta. Desno: isti nizovi na lemniskati (∞). Srećkova ideja, kod Claude.
Decimale se računaju gmpy2-om pri prvom pokretanju (pip install gmpy2)."""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.stats import chisquare
import os
def pi_cifre(n=22_071_980, ime="pi22m.txt"):
    """Decimale π (bez „3.“); prvi put se računaju gmpy2-om (~40 s) i čuvaju u fajl."""
    if not os.path.exists(ime):
        import gmpy2
        gmpy2.get_context().precision = int((n + 50) * 3.3219281) + 64
        d = gmpy2.mpz(gmpy2.floor(gmpy2.const_pi() * gmpy2.mpz(10) ** (n + 10))).digits(10)
        open(ime, "w").write("3." + d[1:n + 1])
    return open(ime).read()[2:]
s = pi_cifre()
d = np.frombuffer(s.encode(), dtype=np.uint8) - 48
c = np.concatenate([[0], np.cumsum(d, dtype=np.int64)])
w = c[8:] - c[:-8]; n = len(w)
e8 = np.flatnonzero(w == 8) + 1
th = 2*np.pi * e8 / n
Q = np.bincount((th // (np.pi/2)).astype(int), minlength=4)[:4]
L, R = int(((th > np.pi/2) & (th <= 3*np.pi/2)).sum()), None
INK, B1, O1 = "#191919", "#257de0", "#f47230"
fig, ax = plt.subplots(1, 2, figsize=(15, 6.5), constrained_layout=True)
a = ax[0]; t = np.linspace(0, 2*np.pi, 400)
a.plot(np.cos(t), np.sin(t), color="#cccccc", lw=1); a.axhline(0, color="#cccccc", lw=.8); a.axvline(0, color="#cccccc", lw=.8)
for u in th: a.plot([.9*np.cos(u), np.cos(u)], [.9*np.sin(u), np.sin(u)], color=B1, lw=.6)
for k, (x, y) in enumerate([(.45, .45), (-.45, .45), (-.45, -.45), (.45, -.45)]):
    a.text(x, y, f"Q{k+1}\n{Q[k]}", ha="center", va="center", color=INK, fontsize=14)
a.set_aspect("equal"); a.axis("off")
a.set_title(f"Krug: {len(e8)} nizova sa zbirom 8, {n/1e6:.1f} mil. decimala\nočekivano ~{len(e8)/4:.0f} po kvadrantu; hi-kvadrat p = {chisquare(Q).pvalue:.2f}", color=INK, loc="left")
# lemniskata Bernulija: x = cos t/(1+sin² t), y = sin t cos t/(1+sin² t)
a = ax[1]; tt = np.linspace(0, 2*np.pi, 800)
lx = lambda t: np.cos(t)/(1+np.sin(t)**2); ly = lambda t: np.sin(t)*np.cos(t)/(1+np.sin(t)**2)
a.plot(lx(tt), ly(tt), color="#cccccc", lw=1)
desna = (th <= np.pi/2) | (th > 3*np.pi/2)
a.scatter(lx(th[desna]), ly(th[desna]), s=10, color=B1, edgecolor="white", lw=.5, label=f"desna petlja: {int(desna.sum())}")
a.scatter(lx(th[~desna]), ly(th[~desna]), s=10, color=O1, edgecolor="white", lw=.5, label=f"leva petlja: {int((~desna).sum())}")
a.set_aspect("equal"); a.axis("off"); a.legend(frameon=False, loc="lower center", bbox_to_anchor=(.5, -.05), ncol=2)
a.set_title("Isti nizovi na lemniskati (∞)\noblik daje kriva koju sam izabrao, ne π", color=INK, loc="left")
fig.savefig("pi_zbir8.png", dpi=120, bbox_inches="tight", pad_inches=.3)
print(list(Q), int(desna.sum()), int((~desna).sum()), chisquare(Q).pvalue)
