"""Izmerena dvotackasta korelacija R2(s) nula zete naspram teorije (r2_teorija.py).

R2(s) iz podataka: broj parova nula na odmotanom rastojanju u [s, s+ds), podeljen sa (broj nula * ds).
Greska: rasipanje po 10 blokova nula (blokovi po pocetnoj nuli), sd/sqrt(10).
Teorija se usrednjava po binu (5 tacaka).

Predvidjanja zapisana 11. dec 2026. pre merenja (u razgovoru):
  D1: izmerena R2 se slaze sa punom Bogomolny-Keating formulom (chi^2/dof ~ 1) na sve tri visine.
  D2: cista GUE (sinusno jezgro) je odbacena.
  D3: razvoj do rho^-3 je losiji od pune formule, najvise oko s ~ 2.4.

Primer: python r2_merenje.py scan_1e8.npz scan_1e9.npz scan_1e10.npz\n        python r2_merenje.py scan_milion.npz:2e4:5e4 scan_milion.npz:4e5:6e5 --izlaz r2_nisko.png"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import r2_teorija as T

argv = sys.argv[1:]
izlaz = "r2_poredjenje.png"
if "--izlaz" in argv:
    i = argv.index("--izlaz"); izlaz = argv[i + 1]; del argv[i:i + 2]
fajlovi = argv or ["scan_1e8.npz", "scan_1e9.npz", "scan_1e10.npz"]
Nf = lambda t: t / (2 * np.pi) * np.log(t / (2 * np.pi * np.e)) + 7 / 8
ds, smax = 0.05, 3.0
ivice = np.arange(0, smax + ds / 2, ds)
centri = (ivice[:-1] + ivice[1:]) / 2


def R2_podaci(u, nblok=10):
    n = len(u)
    hist = np.zeros((nblok, len(centri)))
    blok = np.minimum((np.arange(n) * nblok) // n, nblok - 1)
    for k in range(1, 12):                                      # do 11 suseda pokriva s <= 3
        d = u[k:] - u[:-k]
        m = d < smax
        idx = np.floor(d[m] / ds).astype(int)
        np.add.at(hist, (blok[:-k][m], idx), 1)
    broj_po_bloku = np.bincount(blok, minlength=nblok)
    r = hist / (broj_po_bloku[:, None] * ds)
    return hist.sum(0) / (n * ds), r.std(0, ddof=1) / np.sqrt(nblok)


def teorija_bin(f):
    pod = np.linspace(-0.4, 0.4, 5) * ds
    return np.mean([f(centri + x) for x in pod], axis=0)


fig, axs = plt.subplots(len(fajlovi), 1, figsize=(8, 3.2 * len(fajlovi)), sharex=True)
axs = np.atleast_1d(axs)
print(f"{'prozor':16} {'rho':>5} | {'chi2/dof GUE':>12} {'do rho^-2':>10} {'do rho^-3':>10} {'puna BK':>9} | najveca |puna - do rho^-3| (s)")
for ax, f in zip(axs, fajlovi):
    if ":" in f:                                                # npr. scan_milion.npz:4e5:6e5
        ime, a, b = f.split(":")
        z = np.load(ime)["z"]
        z = z[(z >= float(a)) & (z < float(b))]
    else:
        z = np.load(f)["z"]
    u = Nf(z)
    rho = np.log(np.median(z) / (2 * np.pi)) / (2 * np.pi)
    R, sd = R2_podaci(u)
    modeli = {
        "GUE": teorija_bin(lambda s: T.R2_razvoj(s, rho, 0)),
        "do rho^-2": teorija_bin(lambda s: T.R2_razvoj(s, rho, 2)),
        "do rho^-3": teorija_bin(lambda s: T.R2_razvoj(s, rho, 3)),
        "puna BK": teorija_bin(lambda s: T.R2_puna(s, rho)),
    }
    ok = centri > 0.1                                           # prvi binovi: R2 ~ s^2, sd ~ 0
    chi = {k: np.sum(((R - v) / sd)[ok] ** 2) / ok.sum() for k, v in modeli.items()}
    raz = np.abs(modeli["puna BK"] - modeli["do rho^-3"])
    print(f"{f:16} {rho:5.2f} | {chi['GUE']:12.2f} {chi['do rho^-2']:10.2f} {chi['do rho^-3']:10.2f} {chi['puna BK']:9.2f} | {raz.max():.4f} ({centri[raz.argmax()]:.2f})")
    gue = modeli["GUE"]
    ax.errorbar(centri, R - gue, yerr=sd, fmt="k.", ms=3, capsize=1, label="podaci - GUE")
    for k, st in (("do rho^-3", "C1--"), ("puna BK", "C0-")):
        ax.plot(centri, modeli[k] - gue, st, lw=1.2, label=f"{k} - GUE")
    ax.axhline(0, color="gray", lw=0.5)
    ax.set_title(f"{f}  (rho = {rho:.2f}, {len(z)} nula)", fontsize=9)
    ax.set_ylabel("R2 - R2_GUE")
    ax.legend(fontsize=7)
axs[-1].set_xlabel("s (srednji razmaci)")
fig.tight_layout()
fig.savefig(izlaz, dpi=120)
print(f"grafik: {izlaz}")
