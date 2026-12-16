"""V4 (16. dec 2026, predlog Perplexity-ja, predvidjanje Claude zapisano pre racuna): par nula na razmaku d razdvaja se
tek kad je X >~ exp(2 pi / d) (uz Fejer verovatno 2-3x vise). Proverava 8 parova nenadjenih na T = 1000, X = 1e6, za X = 1e6, 1e7, 1e8.
Kriterijum (izabran unapred): u okolini para postoje dva lokalna maksimuma G_X, svaki bliži svojoj nuli nego onoj drugoj.
Primer: python parovi_v4.py ../milion/scan_milion.npz   (oko 10 min, ~1 GB RAM za X = 1e8)"""
import sys
import numpy as np
from scipy.signal import argrelmax

z = np.load(sys.argv[1] if len(sys.argv) > 1 else "../milion/scan_milion.npz")["z"]
gam = [415.0189, 540.2129, 564.5060, 630.4745, 728.4052, 750.9665, 947.0789, 963.5671]

def stepeni_prostih(X):
    s = np.ones(X + 1, bool); s[:2] = False
    for i in range(2, int(X ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    p = np.nonzero(s)[0].astype(np.int64)
    n, lam = [p.astype(float)], [np.log(p.astype(float))]
    q = p * p; pp = p
    while True:
        m = q <= X
        if not m.any(): break
        n.append(q[m].astype(float)); lam.append(np.log(pp[m].astype(float))); pp = pp[m]; q = q[m] * pp
    return np.concatenate(n), np.concatenate(lam)

def G_prozor(n, lam, X, t0, korak, broj, m=64, blok=200000):
    out = np.zeros(broj)
    U = np.log(X)
    for b in range(0, len(n), blok):
        ln = np.log(n[b:b + blok]); w = lam[b:b + blok] / np.sqrt(n[b:b + blok]) * (1 - ln / U)
        R = np.exp(-1j * np.outer(ln, np.arange(m) * korak))
        for b0 in range(0, broj, m):
            v = w * np.exp(-1j * (t0 + b0 * korak) * ln)
            k = min(m, broj - b0)
            out[b0:b0 + k] += -np.real(v @ R[:, :k])
    return out

print(f"{'gama':>9} {'sused':>9} {'d':>6} {'exp(2pi/d)':>11} | " + " ".join(f"X={X:.0e}" for X in (10**6, 10**7, 10**8)))
rez = {}
for X in (10**6, 10**7, 10**8):
    n, lam = stepeni_prostih(X)
    for g in gam:
        i = np.argmin(abs(z - g)); levo, desno = z[i] - z[i - 1], z[i + 1] - z[i]
        j = i - 1 if levo < desno else i + 1
        a, b = sorted((z[i], z[j])); d = b - a
        korak = 0.002; t0 = a - 0.6; broj = int((d + 1.2) / korak)
        t = t0 + np.arange(broj) * korak
        G = G_prozor(n, lam, X, t0, korak, broj)
        mx = t[argrelmax(G)[0]]
        sredina = (a + b) / 2
        na = [x for x in mx if x < sredina and abs(x - a) < d / 2 + 0.3]
        nb = [x for x in mx if x >= sredina and abs(x - b) < d / 2 + 0.3]
        rez[(g, X)] = (len(na) > 0 and len(nb) > 0, d)
for g in gam:
    d = rez[(g, 10**6)][1]
    print(f"{g:9.4f} {'':>9} {d:6.4f} {np.exp(2*np.pi/d):11.2e} | " + " ".join(f"{'DA' if rez[(g,X)][0] else 'ne':>7}" for X in (10**6, 10**7, 10**8)))
