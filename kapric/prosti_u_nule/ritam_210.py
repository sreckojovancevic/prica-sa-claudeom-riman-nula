"""Paralelna slika: talas zete Z(t) i ritam R(t) samo od prostih 2, 3, 5, 7 (Sreckova ideja, 16. dec 2026; kod: Claude).
R(t) = |prod_{p in 2,3,5,7} 1/(1 - p^(-1/2 - it))|.  |zeta| = R * |zbir po 48 slobodnih mesta mod 210|.
Predvidjanja zapisana pre racuna: R1 korelacija ln|zeta| i ln R na t 1000-10000 izmedju 0,4 i 0,8;
R2 R u nulama rasporedjen kao R uopste; R3 najvisi talasi na t 10-100 padaju gde je R visok."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
_arg = sys.argv[:]; sys.argv = ["x"]
exec(open("../milion/scan_delovi.py").read().split("def ime_dela")[0])   # Z_fast, theta
from scipy.stats import ks_2samp

P = [2, 3, 5, 7]
def R(t):
    s = 0.5 + 1j * t
    return np.abs(np.prod([1 / (1 - p ** (-s)) for p in P], axis=0))

sys.argv = _arg
nule = np.load(sys.argv[1] if len(sys.argv) > 1 else "../milion/scan_milion.npz")["z"]
# R1
t = np.arange(1000, 10000, 0.01); Z = Z_fast(t)
m = np.abs(Z) > 1e-6
r1 = np.corrcoef(np.log(np.abs(Z[m])), np.log(R(t[m])))[0, 1]
print(f"R1: korelacija ln|zeta| i ln R (t 1000-10000): {r1:.3f}")
# R2
zz = nule[(nule > 1000) & (nule < 10000)]
Rz = R(zz); Rt = R(np.random.default_rng(1).uniform(1000, 10000, 200000))
ks = ks_2samp(np.log(Rz), np.log(Rt))
print(f"R2: ln R u nulama: sred {np.log(Rz).mean():.4f}, sd {np.log(Rz).std():.4f} | ln R uopste: sred {np.log(Rt).mean():.4f}, sd {np.log(Rt).std():.4f} | KS p = {ks.pvalue:.3f} ({len(zz)} nula)")
# R3 + slika
t2 = np.arange(10, 100, 0.01); Z2 = Z_fast(t2); R2 = R(t2)
from scipy.signal import argrelmax
i = argrelmax(np.abs(Z2))[0]; vis = np.abs(Z2[i])
top = i[np.argsort(vis)[-5:]]
print("R3: 5 najvisih talasa (t, |Z|, R, percentil R):", [(round(t2[k],1), round(abs(Z2[k]),2), round(R2[k],2), round((R2 < R2[k]).mean()*100)) for k in sorted(top)])
fig, axs = plt.subplots(2, 1, figsize=(11, 6), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
axs[0].plot(t2, Z2, lw=0.8, color="C0", label="Z(t): talas zete")
axs[0].plot(t2, R2, lw=1.2, color="C3", label="± R(t): ritam samo od 2, 3, 5, 7")
axs[0].plot(t2, -R2, lw=1.2, color="C3")
axs[0].axhline(0, color="gray", lw=0.5)
for zz_ in nule[nule < 100]: axs[0].axvline(zz_, color="gray", lw=0.4, ls=":")
axs[0].legend(fontsize=8, loc="upper left"); axs[0].set_ylabel("Z(t)")
axs[1].plot(t2, np.abs(Z2) / R2, lw=0.8, color="k", label="|Z| / R: ostatak, zbir po 48 slobodnih mesta (mod 210)")
for zz_ in nule[nule < 100]: axs[1].axvline(zz_, color="gray", lw=0.4, ls=":")
axs[1].legend(fontsize=8, loc="upper left"); axs[1].set_xlabel("t   (sivo: nule zete)")
fig.suptitle(f"Zeta i ritam 2·3·5·7 = 210 paralelno   (korelacija ln|ζ| i ln R na t 1000–10 000: {r1:.2f})", fontsize=10)
fig.tight_layout(); fig.savefig("ritam_210.png", dpi=120)
