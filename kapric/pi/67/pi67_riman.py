"""Broj 67 u decimalama pi prema Rimanovim stepenicama (Srećkova ideja, kod Claude).
1) Gde se '67' pojavljuje u prvih 10.000 decimala pi; stepenice broja pojava.
2) Rimanove stepenice N(t), broj nula do visine t, sa istim brojem stepenika.
3) Odstupanja od glatkog trenda i Furijeova analiza odstupanja i njihove razlike.
Potrebno: pip install mpmath numpy matplotlib (i po želji python-flint za brže nule)"""
import numpy as np, mpmath, math, json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

D = 10_000
mpmath.mp.dps = D + 20
cif = mpmath.nstr(mpmath.pi, D + 10, strip_zeros=False).replace(".", "")[1:D+1]
poz = [i + 1 for i in range(D - 1) if cif[i:i+2] == "67"]   # decimala na kojoj počinje "67"
K = len(poz)
print(f"'67' se u prvih {D} decimala pojavljuje {K} puta (očekivano ~{(D-1)/100:.0f})")
print("prvih 10 pozicija:", poz[:10])

try:
    import flint
    nule = [float(z.imag.mid()) for z in flint.acb.zeta_zeros(1, K)]
except ImportError:
    mpmath.mp.dps = 15
    nule = [float(mpmath.zetazero(k).imag) for k in range(1, K + 1)]
T = nule[-1] * 1.002
print(f"Riman: {K} nula do visine {T:.2f}")

M = 4096
x = (np.arange(M) + 0.5) / M                           # zajednička osa 0..1
s_pi = np.searchsorted(np.array(poz) / D, x, side="right")
s_r = np.searchsorted(np.array(nule) / T, x, side="right")
# glatki trendovi: pi -> ravnomerno (D-1)/100 * x ; Riman -> Riman-fon Mangolt N(t)
glad_pi = (D - 1) / 100 * x
t = x * T
glad_r = np.where(t > 2*math.pi*math.e, t/(2*math.pi)*np.log(t/(2*math.pi*math.e)) + 7/8, 0)
o_pi = s_pi - glad_pi
o_r = s_r - glad_r
raz = s_pi / K - s_r / K                               # razlika normalizovanih stepenica

def spektar(y):
    y = y - y.mean()
    P = np.abs(np.fft.rfft(y * np.hanning(len(y))))**2
    f = np.arange(len(P))
    m = (f >= 2) & (f <= 400)
    nag = np.polyfit(np.log(f[m]), np.log(P[m] + 1e-30), 1)[0]
    return f, P, nag

f, P_pi, n_pi = spektar(o_pi)
_, P_r, n_r = spektar(o_r)
_, P_d, n_d = spektar(raz)
print(f"rasipanje odstupanja: pi {o_pi.std():.2f}, Riman {o_r.std():.2f}")
print(f"nagib spektra: pi {n_pi:.2f}, Riman {n_r:.2f}, razlika {n_d:.2f}  (beli 0, ružičasti -1, braon -2)")
json.dump({"K": K, "poz": poz, "T": T, "std_pi": float(o_pi.std()), "std_r": float(o_r.std()),
           "nag_pi": n_pi, "nag_r": n_r, "nag_raz": n_d}, open("rezultat.json", "w"))

B, O, G, INK, SEC = "#257de0", "#f47230", "#666666", "#191919", "#666666"
plt.rcParams.update({"font.size": 11, "axes.edgecolor": "#cccccc", "axes.labelcolor": SEC,
                     "xtick.color": SEC, "ytick.color": SEC, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(3, 1, figsize=(10, 12), constrained_layout=True)
a = ax[0]
a.step(x, s_pi, where="post", color=B, lw=2, label=f"'67' u decimalama π ({K} pojava)")
a.step(x, s_r, where="post", color=O, lw=2, label=f"Rimanove nule ({K} nula do t ≈ {T:.0f})")
a.set_title("Dve stepenice, ista visina", loc="left", color=INK)
a.set_xlabel("udeo puta: decimala / 10.000  ili  t / T"); a.set_ylabel("broj stepenika")
a.legend(frameon=False, loc="upper left"); a.grid(alpha=0.25, lw=0.5)
a = ax[1]
a.plot(x, o_pi, color=B, lw=2, label=f"π: odstupanje od ravnomernog (rasipanje {o_pi.std():.1f})")
a.plot(x, o_r, color=O, lw=2, label=f"Riman: odstupanje od N(t) (rasipanje {o_r.std():.1f})")
a.axhline(0, color=G, lw=0.8); a.set_ylim(-6, 9)
a.set_title("Bez glatkog dela: π luta, Riman se drži uz nulu", loc="left", color=INK)
a.set_xlabel("udeo puta"); a.set_ylabel("stepenici iznad/ispod trenda")
a.legend(frameon=False, loc="upper left", ncol=1); a.grid(alpha=0.25, lw=0.5)
a = ax[2]
m = (f >= 1) & (f <= 1000)
a.loglog(f[m], P_pi[m], color=B, lw=1.5, label=f"π odstupanje (nagib {n_pi:.2f})")
a.loglog(f[m], P_r[m], color=O, lw=1.5, label=f"Riman odstupanje (nagib {n_r:.2f})")
a.loglog(f[m], P_d[m], color=G, lw=1, label=f"razlika normalizovanih stepenica, ÷{K} (nagib {n_d:.2f})")
a.set_title("Furijeov spektar odstupanja", loc="left", color=INK)
a.set_xlabel("frekvencija (broj talasa na celom putu)"); a.set_ylabel("snaga")
a.legend(frameon=False, loc="lower left"); a.grid(alpha=0.25, lw=0.5, which="both")
fig.savefig("pi67_riman.png", dpi=130)
print("snimljeno: pi67_riman.png")
