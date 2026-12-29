"""Spoj (var): da li su Rimanove nule tačke omotača? Gramove tačke g_n su mesta gde faza
faktorijela (Riman–Zigelova θ) pređe nπ, bez ijednog prostog broja. Provera: koliko nula leži
u svom Gramovom polju i koliki je pomak. Srećkovo pitanje (29. dec 2026), kod Claude.
Potrebno: pip install mpmath numpy python-flint"""
import mpmath as m, numpy as np
from flint import acb
K = 5000
z = np.array([float(r.imag.mid()) for r in acb.zeta_zeros(1, K)])
g = np.array([float(m.grampoint(n)) for n in range(-1, K)])          # g[0] = g_{-1}
u_polju = np.sum((g[:-1] < z) & (z <= g[1:]))
pomak = (z[:-1] - g[1:-1]) / np.diff(g[1:])
print(f"nula broj n u svom Gramovom polju (g_(n-1), g_n]: {u_polju} od {K} ({u_polju/K*100:.1f} %)")
print(f"pomak nule od g_n u razmacima: srednje {pomak.mean():.2f}, najveći |{np.abs(pomak).max():.2f}|")
print("prve nule i Gramove tačke:")
for n in range(6):
    print(f"  g_{n-1:<2} = {g[n]:8.3f}  <  nula {n+1} = {z[n]:8.3f}  ≤  g_{n} = {g[n+1]:8.3f}")
