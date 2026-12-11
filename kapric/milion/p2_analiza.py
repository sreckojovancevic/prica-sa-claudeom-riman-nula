"""Test P2 (unapred zapisano 23. nov 2026): da li kontrakcija K = Var(razmaci)/Var(GUE) slabi sa visinom?

Hipoteze (L = ln(t/2pi)), polazna tacka: 1-K = 0.109 kod L = 8.21 (t oko 23000):
  H0: K ne slabi              K = 0.891
  H1: 1-K ~ 1/L               1-K = 0.109 * (8.21/L)
  H2: 1-K ~ 1/L^2             1-K = 0.109 * (8.21/L)^2
Predvidjanje za t oko 6e5: H0 0.89, H1 0.92, H2 0.94.

Mera: K po delovima visine (logaritamski razmaknuti), sum = standardna devijacija K za GUE nizove iste duzine
(izmerena simulacijom na n_ref razmaka i skalirana kao 1/sqrt(n)). Uz to: slobodan fit 1-K = c * L^(-p)."""
import argparse
import sys
import numpy as np

_argv = sys.argv[:]
sys.argv = ["gue_tacno.py", "--seed", "42"]
_src = open("gue_tacno.py").read()
exec(_src[:_src.index("# ---------- nule zete")])
sys.argv = _argv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser(description="Test P2 na izlazu scan_delovi.py")
ap.add_argument("--ulaz", default="scan_milion.npz")
ap.add_argument("--n-ref", type=int, default=20000, help="duzina GUE nizova za merenje suma")
ap.add_argument("--reps", type=int, default=60, help="broj GUE nizova za sum")
ap.add_argument("--izlaz", default="p2_rezultat.png")
args = ap.parse_args()

var_gue = np.trapezoid(SG ** 2 * P_EX, SG) - np.trapezoid(SG * P_EX, SG) ** 2
d = np.load(args.ulaz)
z = d["z"]
Nf = lambda t: t / (2 * np.pi) * np.log(t / (2 * np.pi * np.e)) + 7 / 8
s = np.diff(Nf(z))
mid = (z[:-1] + z[1:]) / 2
print(f"nula: {len(z)}, razmaka: {len(s)}, t do {z[-1]:.0f}, srednji odmotan razmak {s.mean():.5f}")

# sum: std K za GUE nizove duzine n_ref
Kref = np.array([np.var(gue_spacings(args.n_ref)) / var_gue for _ in range(args.reps)])
sd_ref = Kref.std(ddof=1)
print(f"GUE sum: za n = {args.n_ref}, K = {Kref.mean():.4f} +- {sd_ref:.4f} (std, {args.reps} nizova)")

ivice = [1000, 2000, 5000, 1e4, 2e4, 5e4, 1e5, 2e5, 4e5, 6e5]
red = []
print(f"\n{'t od':>8} {'t do':>8} {'n':>7} {'L sred':>7} {'K':>7} {'+-3sd':>7} | {'H0':>6} {'H1':>6} {'H2':>6}")
for a, b in zip(ivice[:-1], ivice[1:]):
    m = (mid >= a) & (mid < b)
    n = int(m.sum())
    if n < 100:
        continue
    K = np.var(s[m]) / var_gue
    sd = sd_ref * np.sqrt(args.n_ref / n)
    L = np.log(np.median(mid[m]) / (2 * np.pi))
    h0, h1, h2 = 0.891, 1 - 0.109 * 8.21 / L, 1 - 0.109 * (8.21 / L) ** 2
    red.append((a, b, n, L, K, sd, h0, h1, h2))
    print(f"{a:8.0f} {b:8.0f} {n:7d} {L:7.3f} {K:7.4f} {3*sd:7.4f} | {h0:6.3f} {h1:6.3f} {h2:6.3f}")

R = np.array([r[3:] for r in red])        # L, K, sd, h0, h1, h2
L, K, sd = R[:, 0], R[:, 1], R[:, 2]
print("\nodstupanje od hipoteza (chi^2 = suma ((K - H)/sd)^2, manji je bolji; broj delova =", len(K), "):")
for name, col in (("H0", 3), ("H1", 4), ("H2", 5)):
    chi2 = np.sum(((K - R[:, col]) / sd) ** 2)
    print(f"   {name}: chi^2 = {chi2:10.1f}   najveca razlika = {np.max(np.abs(K - R[:, col])):.4f}")

# slobodan fit: ln(1-K) = ln c - p ln L, tezinski
w = (1 - K) / sd
A = np.vstack([np.ones_like(L), -np.log(L)]).T
coef, *_ = np.linalg.lstsq(A * w[:, None], np.log(1 - K) * w, rcond=None)
c, p = np.exp(coef[0]), coef[1]
res = np.log(1 - K) - (coef[0] - p * np.log(L))
cov = np.linalg.inv((A * w[:, None]).T @ (A * w[:, None])) * max(1.0, np.sum((res * w) ** 2) / (len(K) - 2))
print(f"\nslobodan fit: 1 - K = {c:.3f} * L^(-{p:.2f})   (p = {p:.2f} +- {np.sqrt(cov[1,1]):.2f})")
print(f"K na najvisem delu: {K[-1]:.4f}  (predvidjanja za t~6e5: H0 0.89, H1 0.92, H2 0.94)")

fig, ax = plt.subplots(figsize=(9, 4.8))
LL = np.linspace(L.min() - 0.2, L.max() + 0.3, 200)
ax.plot(LL, np.full_like(LL, 0.891), "k:", label="H0: ne slabi")
ax.plot(LL, 1 - 0.109 * 8.21 / LL, "g--", label="H1: 1-K ~ 1/L")
ax.plot(LL, 1 - 0.109 * (8.21 / LL) ** 2, "m--", label="H2: 1-K ~ 1/L²")
ax.plot(LL, 1 - c * LL ** (-p), color="orange", lw=1, label=f"fit: 1-K ~ L^-{p:.2f}")
ax.errorbar(L, K, yerr=3 * sd, fmt="o", color="#1f5fa8", label="nule zete (±3σ GUE šuma)")
ax.axhline(1, color="gray", lw=0.6)
ax.set_xlabel("L = ln(t / 2π)")
ax.set_ylabel("K = Var(razmaci) / Var(GUE)")
ax.set_title(f"Test P2 na {len(z)} nula zete (t do {z[-1]:.0f})")
ax.legend(fontsize=8, loc="lower right")
plt.tight_layout(); plt.savefig(args.izlaz, dpi=130)
print(f"grafik: {args.izlaz}")
