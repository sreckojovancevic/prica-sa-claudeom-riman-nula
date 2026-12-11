"""Poredjenje izmerenog K sa teorijom Bogomolny-Bohigas-Leboeuf-Monastra (J. Phys. A 39 (2006) 10743).

Teorija: nule na visini t ponasaju se kao CUE matrice efektivne velicine
    N_eff = ln(t/2pi) / sqrt(12*Lambda),   Lambda = 1.573151...
Jezgro korelacija (gustina 1/pi, srednji razmak pi), prema arXiv:2507.10193, jedn. (41):
    K(u) = sin u/(pi u) + u sin u/(6 pi N^2) + Q/(sqrt(3) Lambda^1.5) * u^2 cos u/(6 pi N^3),   Q = 2.315846...
Iz jezgra: E(s) = det(I - K) na intervalu duzine pi*s (Bornemann, Gaus-Lezandr kvadratura),
    <s^2> = 2 * integral_0^inf E(s) ds,   Var = <s^2> - 1,   K_teorija = Var(N_eff) / Var(N = inf).
Nema slobodnih parametara. Teorija je asimptotska (veliko N_eff); za N_eff < ~3 (t < ~10^6) nije pouzdana.

Primer: python bblm.py --milion scan_milion.npz --visoko scan_1e8.npz --tabele zeros3 zeros4 zeros5"""
import argparse
import re
import sys
import numpy as np

LAM, Q = 1.573151071, 2.315846384


def jezgro(u, N, red):
    u = np.asarray(u, float)
    with np.errstate(invalid="ignore", divide="ignore"):
        k = np.where(u == 0, 1 / np.pi, np.sin(u) / (np.pi * u))
    if N is not None and red >= 2:
        k = k + u * np.sin(u) / (6 * np.pi * N ** 2)
    if N is not None and red >= 3:
        k = k + Q / (np.sqrt(3) * LAM ** 1.5) * u ** 2 * np.cos(u) / (6 * np.pi * N ** 3)
    return k


def E(s, N, red, m=48):
    x, w = np.polynomial.legendre.leggauss(m)
    a = np.pi * s
    x = (x + 1) * a / 2
    w = w * a / 2
    sw = np.sqrt(w)
    A = sw[:, None] * jezgro(x[:, None] - x[None, :], N, red) * sw[None, :]
    return np.linalg.det(np.eye(m) - A)


def var_razmaka(N, red, s_max=6.0, n=600):
    s, w = np.polynomial.legendre.leggauss(n)
    s = (s + 1) * s_max / 2
    w = w * s_max / 2
    e = np.array([E(si, N, red) for si in s])
    return 2 * np.sum(w * e) - 1


VAR_INF = var_razmaka(None, 0)


def K_teorija(L, red=3):
    return var_razmaka(L / np.sqrt(12 * LAM), red) / VAR_INF


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="izmereno K naspram BBLM teorije")
    ap.add_argument("--milion", default="scan_milion.npz")
    ap.add_argument("--visoko", default="scan_1e8.npz")
    ap.add_argument("--tabele", nargs="*", default=["zeros3", "zeros4", "zeros5"])
    args = ap.parse_args()

    print(f"Var(N=inf) = {VAR_INF:.5f}  (tacna GUE: 0.17999)")
    Nf = lambda t: t / (2 * np.pi) * np.log(t / (2 * np.pi * np.e)) + 7 / 8
    sd_ref_20000 = None
    redovi = []   # (opis, n, L, K)

    d = np.load(args.milion)
    z = d["z"]
    granice = [1000, 2000, 5000, 1e4, 2e4, 5e4, 1e5, 2e5, 4e5, 6e5]
    for a, b in zip(granice[:-1], granice[1:]):
        zz = z[(z >= a) & (z < b)]
        s = np.diff(Nf(zz))
        redovi.append((f"t {a:.0e}-{b:.0e}", len(s), np.log(np.median(zz) / (2 * np.pi)), np.var(s) / VAR_INF))
    zz = np.load(args.visoko)["z"]
    s = np.diff(Nf(zz))
    redovi.append(("t = 1e8 (prozor)", len(s), np.log(np.median(zz) / (2 * np.pi)), np.var(s) / VAR_INF))
    for f in args.tabele:
        tekst = open(f).read()
        osnova = int(re.search(r"gamma\s*-\s*(\d+)", tekst).group(1))
        x = np.array([float(l) for l in tekst.splitlines() if re.fullmatch(r"\s*\d+\.\d+\s*", l)])
        L = np.log((osnova + np.median(x)) / (2 * np.pi))
        s = np.diff(x) * L / (2 * np.pi)
        redovi.append((f"Odlyzko {f}", len(s), L, np.var(s) / VAR_INF))

    # GUE sum za K: sd = 0.43 / sqrt(n) (izmereno: 0.0043 na 100290 razmaka)
    print(f"\n{'deo':22} {'n':>7} {'L':>6} {'N_eff':>6} | {'K izm.':>7} {'+-sd':>6} | {'BBLM 1/N^2':>10} {'BBLM +1/N^3':>11} | {'H1 1/L':>7} | {'(K-BBLM)/sd':>11}")
    for opis, n, L, K in redovi:
        sd = 0.0043 * np.sqrt(100290 / n)
        Ne = L / np.sqrt(12 * LAM)
        k2, k3 = K_teorija(L, 2), K_teorija(L, 3)
        h1 = 1 - 0.109 * 8.21 / L
        print(f"{opis:22} {n:7d} {L:6.2f} {Ne:6.2f} | {K:7.4f} {sd:6.4f} | {k2:10.4f} {k3:11.4f} | {h1:7.4f} | {(K-k3)/sd:+11.1f}")
