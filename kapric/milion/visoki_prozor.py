"""Test 1/L protiv 1/L^2 na prozoru oko t = 10^8 (izlaz scan_delovi.py).

Predvidjanja zapisana 11. dec 2026. pre pokretanja skena (konstante iz merenja do t=25000):
  H1 (1/L):   1-K = 0.109 * 8.21 / L
  H2 (1/L^2): 1-K = 0.109 * (8.21 / L)^2
  na t=10^8, L = ln(t/2pi) = 16.58:  H1 K = 0.946,  H2 K = 0.973.

Odmotavanje: glatka N(t) = t/2pi ln(t/2pi e) + 7/8. K = Var(razmaci)/Var(tacna GUE).
Sum: sd od K izmeren na GUE nizovima od n_ref razmaka, skaliran sa sqrt(n_ref/n);
kontrola: rasipanje K po 10 podblokova prozora.

Primer: python visoki_prozor.py --ulaz scan_1e8.npz"""
import argparse
import sys
import numpy as np


_argv = sys.argv[:]
sys.argv = ["gue_tacno.py", "--seed", "42"]
_src = open("gue_tacno.py").read()
exec(_src[:_src.index("# ---------- nule zete")])
sys.argv = _argv
var_gue = np.trapezoid(SG ** 2 * P_EX, SG) - np.trapezoid(SG * P_EX, SG) ** 2

ap = argparse.ArgumentParser(description="K na visokom prozoru: H1 (1/L) protiv H2 (1/L^2)")
ap.add_argument("--ulaz", default="scan_1e8.npz")
ap.add_argument("--n-ref", type=int, default=20000, help="duzina GUE niza za merenje suma")
ap.add_argument("--reps", type=int, default=60, help="broj GUE ponavljanja")
args = ap.parse_args()

d = np.load(args.ulaz)
z = d["z"]
tb = int(d["tacan_broj"]) if "tacan_broj" in d.files else -1
print(f"nula: {len(z)}, t od {z[0]:.3f} do {z[-1]:.3f}; tacan broj u prozoru: {tb} "
      f"({'POKLAPA SE' if tb == len(z) else 'NE POKLAPA SE ili nije racunat'})")

Nf = lambda t: t / (2 * np.pi) * np.log(t / (2 * np.pi * np.e)) + 7 / 8
s = np.diff(Nf(z))
L = np.log(np.median(z) / (2 * np.pi))
K = np.var(s) / var_gue

sd_ref = np.std([np.var(gue_spacings(args.n_ref)) / var_gue for _ in range(args.reps)], ddof=1)
sd = sd_ref * np.sqrt(args.n_ref / len(s))
blokovi = np.array_split(s, 10)
Kb = np.array([np.var(b) / var_gue for b in blokovi])
sd_blok = Kb.std(ddof=1) / np.sqrt(len(Kb))

h1 = 1 - 0.109 * 8.21 / L
h2 = 1 - 0.109 * (8.21 / L) ** 2
print(f"srednji odmotani razmak: {s.mean():.5f}")
print(f"L = {L:.3f}")
print(f"K = {K:.4f}  +- {sd:.4f} (GUE sum)   +- {sd_blok:.4f} (podblokovi)")
print(f"K po podblokovima: {' '.join(f'{k:.3f}' for k in Kb)}")
print(f"H1 (1/L):   {h1:.4f}   odstupanje {(K-h1)/sd:+.1f} sd")
print(f"H2 (1/L^2): {h2:.4f}   odstupanje {(K-h2)/sd:+.1f} sd")
print(f"H0 (K=0.891, bez trenda): odstupanje {(K-0.891)/sd:+.1f} sd;  GUE (K=1): {(K-1)/sd:+.1f} sd")
p = np.log((1 - K) / 0.109) / np.log(8.21 / L) if K < 1 else float("nan")
print(f"eksponent iz ove tacke: 1-K = 0.109*(8.21/L)^p  ->  p = {p:.2f}")
