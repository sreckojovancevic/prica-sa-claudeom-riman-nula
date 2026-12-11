"""Krutost spektra Sigma^2(l) i stvarni sum za K, iz samih nula zete.

Sigma^2(l): varijansa broja nula u intervalu duzine l (u srednjim razmacima, posle odmotavanja).
  GUE (tacno, sinusno jezgro): Sigma^2(l) = l - 2 * int_0^l (l - x) (sin(pi x)/(pi x))^2 dx.
  Prozori pocinju na mrezi pomaknutoj za 0.37*l (preklapanje 63 %); sd procene iz 10 podblokova niza.
Sum za K: K = Var(razmaci)/Var_GUE po blokovima od n razmaka iz samih nula (linearni trend uklonjen),
  naspram GUE nizova iste duzine.

Predvidjanja zapisana 11. dec 2026. pre racuna (u razgovoru):
  S1: za l <~ 2 zeta = GUE u okviru suma.
  S2: za velike l Sigma^2 zete prestaje da raste i ostaje ispod GUE (Berijeva saturacija).
  S3: pocetak saturacije oko l ~ L/(2 ln 2): ~8 na t ~ 5e5, ~12 na t = 1e8.
  Sum: rasipanje K po blokovima zete manje od GUE suma na svim n, u priblizno istom odnosu (~0.4).

Primer: python krutost.py --milion scan_milion.npz --visoko scan_1e8.npz"""
import argparse
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

_argv = sys.argv[:]
sys.argv = ["gue_tacno.py", "--seed", "7"]
_src = open("gue_tacno.py").read()
exec(_src[:_src.index("# ---------- nule zete")])
sys.argv = _argv
var_gue = np.trapezoid(SG ** 2 * P_EX, SG) - np.trapezoid(SG * P_EX, SG) ** 2

ap = argparse.ArgumentParser(description="Sigma^2(l) i sum za K")
ap.add_argument("--milion", default="scan_milion.npz")
ap.add_argument("--visoko", default="scan_1e8.npz")
ap.add_argument("--izlaz", default="krutost.png")
args = ap.parse_args()

Nf = lambda t: t / (2 * np.pi) * np.log(t / (2 * np.pi * np.e)) + 7 / 8


def sigma2_gue(l):
    x = np.linspace(1e-9, l, 20001)
    y = (np.sin(np.pi * x) / (np.pi * x)) ** 2
    return l - 2 * np.trapezoid((l - x) * y, x)


def sigma2(u, l):
    """u: odmotani polozaji (srednji razmak 1). Varijansa broja tacaka u [a, a+l)."""
    a = np.arange(u[0], u[-1] - l, 0.37 * l)
    c = np.searchsorted(u, a + l) - np.searchsorted(u, a)
    delovi = np.array_split(c, 10)
    v = np.var(c)
    sd = np.std([np.var(d) for d in delovi], ddof=1) / np.sqrt(10)
    return v, sd


ells = np.array([0.25, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128])
z_m = np.load(args.milion)["z"]
z_v = np.load(args.visoko)["z"]
uzorci = {
    "zeta t 4e5-6e5 (L=11.3)": Nf(z_m[z_m >= 4e5]),
    "zeta t = 1e8 (L=16.6)": Nf(z_v),
}
POOL = gue_spacings(2000000)
g = POOL[:400000]
uzorci["GUE (400000 tacaka)"] = np.concatenate([[0], np.cumsum(g)])

print("Sigma^2(l)")
print(f"{'l':>6} {'GUE tacno':>10} | " + " | ".join(f"{k:>26}" for k in uzorci))
rez = {k: [] for k in uzorci}
teor = []
for l in ells:
    gt = sigma2_gue(l)
    teor.append(gt)
    red = []
    for k, u in uzorci.items():
        v, sd = sigma2(u, l)
        rez[k].append((v, sd))
        red.append(f"{v:8.4f} +-{sd:6.4f} ({(v-gt)/sd:+5.1f}sd)")
    print(f"{l:6.2f} {gt:10.4f} | " + " | ".join(red))

# --- sum za K iz samih nula
print("\nSum za K: sd(K) po blokovima od n razmaka")
s_m = np.diff(uzorci["zeta t 4e5-6e5 (L=11.3)"])
s_v = np.diff(uzorci["zeta t = 1e8 (L=16.6)"])
print(f"{'n':>6} | {'zeta 4e5-6e5':>12} {'blokova':>7} | {'zeta 1e8':>9} {'blokova':>7} | {'GUE':>7} | {'odnos (4e5)':>11} {'odnos (1e8)':>11}")
for n in (2000, 5000, 10000, 20000, 50000):
    def sd_blok(s):
        m = len(s) // n
        k = np.array([np.var(s[i * n:(i + 1) * n]) for i in range(m)]) / var_gue
        x = np.arange(m)
        if m > 3:
            k = k - np.polyval(np.polyfit(x, k, 1), x)
        return np.std(k, ddof=2 if m > 3 else 1), m
    a, ma = sd_blok(s_m)
    b, mb = sd_blok(s_v)
    reps = len(POOL) // n
    gg = POOL
    sg = np.std([np.var(gg[i * n:(i + 1) * n]) for i in range(reps)], ddof=1) / var_gue
    print(f"{n:6d} | {a:12.5f} {ma:7d} | {b:9.5f} {mb:7d} | {sg:7.5f} | {a/sg:11.2f} {b/sg:11.2f}")

fig, ax = plt.subplots(figsize=(8, 5))
ll = np.geomspace(0.2, 140, 200)
ax.plot(ll, [sigma2_gue(x) for x in ll], "k-", lw=1, label="GUE (tacno)")
for k, st in zip(uzorci, ("o", "s", "x")):
    v = np.array(rez[k])
    ax.errorbar(ells, v[:, 0], yerr=v[:, 1], fmt=st, ms=4, capsize=2, label=k)
L1, L2 = 11.3, 16.58
for L, c in ((L1, "C0"), (L2, "C1")):
    ax.axvline(L / (2 * np.log(2)), color=c, ls=":", lw=1)
ax.set_xscale("log")
ax.set_xlabel("l (broj srednjih razmaka)")
ax.set_ylabel("Sigma^2(l)")
ax.set_title("Krutost spektra: nule zete naspram GUE (tackasto: predvidjen pocetak saturacije)")
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(args.izlaz, dpi=120)
print(f"\ngrafik: {args.izlaz}")
