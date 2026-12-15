"""Prosti brojevi pokazuju gde su nule (dual eksplicitne formule).

G_X(t) = -sum_{n <= X} Lambda(n) n^(-1/2) cos(t log n), gde je Lambda(p^k) = log p (fon Mangoltova funkcija).
Razlog za znak: zeta'/zeta(s) = -sum Lambda(n) n^-s, a oko nule rho = 1/2 + i*gamma realni deo zeta'/zeta
ima pozitivan vrh, pa G_X ima pozitivne vrhove na nulama (znak je odredjen pre racuna).
Vrhovi: lokalni maksimumi sa istaknutoscu (prominence) >= 0.5 * sd(G_X) (prag izabran pre racuna).
Uparivanje: svaka nula uzima najblizi vrh unutar pola lokalnog razmaka; nesparen vrh je lazan.

Predvidjanja zapisana 15. dec 2026. pre racuna (u razgovoru):
  G1: granica X ~ T/2pi;  G2: X = 1e4, T = 100: svih 29 nula, greska < 0.1;
  G3: greska opada otprilike kao 1/ln X;  G4: iznad granice skoro nema laznih vrhova.

Drugi pokusaj (--fejer), predvidjanje zapisano pre racuna: G4' manje laznih vrhova, ne raste sa X;
  G3' greska opada sa X; cena: siri vrhovi.

Primer: python prosti_u_nule.py --nule scan_milion.npz
        python prosti_u_nule.py --nule scan_milion.npz --fejer"""
import argparse
import numpy as np
from scipy.signal import find_peaks

ap = argparse.ArgumentParser()
ap.add_argument("--nule", default="scan_milion.npz")
ap.add_argument("--fejer", action="store_true", help="tezine (1 - ln n / ln X): bez Gibsovog zvonjenja")
args = ap.parse_args()
nule_sve = np.load(args.nule)["z"]


def mangolt(X):
    s = np.ones(X + 1, bool); s[:2] = False
    for i in range(2, int(X ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    lam = np.zeros(X + 1)
    for p in np.nonzero(s)[0]:
        q = p
        while q <= X:
            lam[q] = np.log(p); q *= p
    n = np.nonzero(lam)[0]
    return n.astype(float), lam[n]


def G(X, t0, korak, broj, m=64, fejer=False):
    n, lam = mangolt(X)
    ln = np.log(n); w = lam / np.sqrt(n)
    if fejer:                                           # postepeno utisavanje prema granici X
        w = w * (1 - ln / np.log(X))
    R = np.exp(-1j * np.outer(ln, np.arange(m) * korak))
    rm = np.exp(-1j * m * korak * ln)
    S = np.empty(broj, complex)
    v = w * np.exp(-1j * t0 * ln)
    for b0 in range(0, broj, m):
        if (b0 // m) % 256 == 0:
            v = w * np.exp(-1j * (t0 + b0 * korak) * ln)
        k = min(m, broj - b0)
        S[b0:b0 + k] = v @ R[:, :k]
        v = v * rm
    return -np.real(S)


def ocena(X, T, t0=10.0, korak=0.005, fejer=False):
    broj = int((T - t0) / korak)
    t = t0 + np.arange(broj) * korak
    g = G(X, t0, korak, broj, fejer=fejer)
    pik, _ = find_peaks(g, prominence=0.5 * g.std())
    tp = t[pik]
    z = nule_sve[(nule_sve > t0 + 1) & (nule_sve < T - 1)]
    nadjene, greske, iskorisceni = 0, [], set()
    for i, g0 in enumerate(z):
        lev = z[i] - z[i - 1] if i > 0 else z[1] - z[0]
        des = z[i + 1] - z[i] if i + 1 < len(z) else lev
        j = np.searchsorted(tp, g0)
        kand = [k for k in (j - 1, j) if 0 <= k < len(tp)]
        if not kand:
            continue
        k = min(kand, key=lambda k: abs(tp[k] - g0))
        d = tp[k] - g0
        if (d < 0 and -d < lev / 2) or (d >= 0 and d < des / 2):
            nadjene += 1; greske.append(abs(d)); iskorisceni.add(k)
    lazni = len(tp) - len(iskorisceni)
    return len(z), nadjene, lazni, (np.median(greske) if greske else np.nan), (np.max(greske) if greske else np.nan)


import sys
FEJER = "--fejer" in sys.argv
print("Fejerovo utisavanje:", "DA" if FEJER else "NE (ostar rez na X)")
for T in (100, 1000):
    print(f"\nT = {T}: granica po G1  X ~ T/2pi = {T/2/np.pi:.0f}")
    print(f"{'X':>9} | {'nula':>5} {'nadjeno':>8} {'laznih':>7} | {'greska medijana':>15} {'maks':>7} | {'1/ln X':>7}")
    for X in (10, 30, 100, 300, 1000, 10000, 100000, 1000000):
        nz, nd, lz, gm, gx = ocena(X, T, fejer=FEJER)
        print(f"{X:9d} | {nz:5d} {nd:8d} {lz:7d} | {gm:15.4f} {gx:7.3f} | {1/np.log(X):7.3f}")
