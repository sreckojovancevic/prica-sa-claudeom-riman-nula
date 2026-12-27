"""Da li se tačke unutar kruga slažu u ∞? Ugao = pozicija u pi, poluprečnik = razmak do sledeće pojave (neutralan izbor).
Srećkova ideja, kod Claude."""
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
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
c = np.concatenate([[0], np.cumsum(d, dtype=np.int64)]); w = c[8:] - c[:-8]
nizovi = {"zbir 8 (22 mil. decimala)": np.flatnonzero(w == 8) + 1,
          "67 (prvih 40.000 decimala)": np.array([i+1 for i in range(39999) if s[i:i+2] == "67"])}
INK, B1 = "#191919", "#257de0"
fig, ax = plt.subplots(1, 2, figsize=(13, 6.5), constrained_layout=True)
for a, (ime, p) in zip(ax, nizovi.items()):
    L = 22071980 if "zbir" in ime else 40000
    g = np.diff(np.r_[p, p[0] + L]); r = np.sqrt(g / g.max()); th = 2*np.pi*p/L
    t = np.linspace(0, 2*np.pi, 400); a.plot(np.cos(t), np.sin(t), color="#cccccc", lw=1)
    a.scatter(r*np.cos(th), r*np.sin(th), s=9, color=B1, edgecolor="white", lw=.4)
    a.set_aspect("equal"); a.axis("off")
    a.set_title(f"{ime}: {len(p)} tačaka\nugao = pozicija, udaljenost od centra = razmak do sledeće", color=INK, loc="left")
fig.savefig("pi_unutra.png", dpi=120, bbox_inches="tight", pad_inches=.3)
