#!/usr/bin/env python3
"""Negativna strana zete i aritmetika: zeta(1-k) = -B_k/k.

Testovi N1-N5 (predviđanja zapisana pre računanja, 16. dec 2026):
  N1  zeta(1-k) == -B_k/k  (mpmath, 30 cifara, parni k <= 60)
  N2  imenilac B_k = prod{p : (p-1) | k}  (fon Štaut-Klauzen); 210 | imenilac za 12 | k
  N3  691 | brojilac B_12, 3617 | brojilac B_16; neregularni < 100 = {37, 59, 67}
  N4  udeo neregularnih prostih 3 < p < 2000 u [0.35, 0.43]
  N5  Kumerova kongruencija za p <= 50, k, k' <= 200

Pokretanje:  python3 negativna_strana.py
"""
from fractions import Fraction
from math import comb
import mpmath
import numpy as np

mpmath.mp.dps = 40


def bernoulli(n_max):
    """B_0..B_n_max kao tačni razlomci (B_1 = -1/2)."""
    B = [Fraction(1)]
    for m in range(1, n_max + 1):
        B.append(-sum(comb(m + 1, j) * B[j] for j in range(m)) / (m + 1))
    return B


def prosti(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def neregularan(p):
    """Parni k u [2, p-3] sa p | brojilac B_k.

    Koristi sum_{a=1}^{p-1} a^k = p*B_k (mod p^2) za parne 2 <= k <= p-3,
    pa je p | B_k ako i samo ako p^2 | sum a^k."""
    p2 = p * p
    a = np.arange(1, p, dtype=np.int64)
    a2 = a * a % p2
    x = a2.copy()
    out = []
    for k in range(2, p - 2, 2):
        if int(x.sum() % p2) == 0:
            out.append(k)
        x = x * a2 % p2
    return out


def main():
    B = bernoulli(200)
    rez = {}

    # N1
    maks = mpmath.mpf(0)
    print("N1  zeta(1-k) = -B_k/k")
    for k in range(2, 61, 2):
        tacno = -B[k] / k
        # nezavisno od Bernulija: funkcionalna jednačina + alternirajući red
        # eta(k) = sum (-1)^(n+1)/n^k (ubrzan, bez Bernulijevih brojeva), zeta(k) = eta(k)/(1-2^(1-k))
        eta = mpmath.nsum(lambda n: (-1) ** (n + 1) / n ** k, [1, mpmath.inf], method="alternating")
        zk = eta / (1 - mpmath.mpf(2) ** (1 - k))
        num = 2 * (2 * mpmath.pi) ** -k * mpmath.cos(mpmath.pi * k / 2) * mpmath.factorial(k - 1) * zk
        rel = abs(num - mpmath.mpf(tacno.numerator) / tacno.denominator) / abs(num)
        maks = max(maks, rel)
        if k <= 16:
            print(f"   zeta({1-k:4d}) = {str(tacno):>22s}")
    print(f"   maks. relativna razlika k<=60: {mpmath.nstr(maks, 3)}")
    znaci = all((-B[k] / k > 0) == (k % 4 == 0) for k in range(2, 201, 2))
    rez["N1"] = maks < mpmath.mpf(10) ** -30 and znaci
    print(f"   znaci se smenjuju (k=4m pozitivno): {znaci}")

    # N2
    ok = True
    ok210 = True
    for k in range(2, 201, 2):
        ocek = 1
        for p in prosti(k + 1):
            if k % (p - 1) == 0:
                ocek *= p
        if B[k].denominator != ocek:
            ok = False
        if k % 12 == 0 and B[k].denominator % 210:
            ok210 = False
    print("\nN2  imenilac B_k (fon Štaut-Klauzen)")
    for k in (2, 4, 6, 12, 24, 60):
        print(f"   k={k:3d}  imenilac B_k = {B[k].denominator}")
    print(f"   formula tačna za sve parne k<=200: {ok};  210 | imenilac za 12|k: {ok210}")
    rez["N2"] = ok and ok210

    # N3
    n12, n16 = B[12].numerator, B[16].numerator
    ner = [p for p in prosti(2000) if p > 3 and neregularan(p)]
    print("\nN3  brojioci")
    print(f"   B_12 = {B[12]}   691 | brojilac: {n12 % 691 == 0}")
    print(f"   B_16 = {B[16]}   3617 | brojilac: {n16 % 3617 == 0}")
    print(f"   neregularni < 100: {[p for p in ner if p < 100]}")
    rez["N3"] = n12 % 691 == 0 and n16 % 3617 == 0 and [p for p in ner if p < 100] == [37, 59, 67]

    # N4
    sv = [p for p in prosti(2000) if p > 3]
    udeo = len(ner) / len(sv)
    print(f"\nN4  neregularnih {len(ner)} od {len(sv)} prostih (3<p<2000): udeo {udeo:.4f}"
          f"  (heuristika 1-e^-1/2 = {1 - mpmath.e ** -0.5:.4f})")
    print(f"   prvih 20: {ner[:20]}")
    rez["N4"] = 0.35 <= udeo <= 0.43

    # N5
    def mod_p(x, p):
        return x.numerator * pow(x.denominator, -1, p) % p

    provera = gresaka = 0
    for p in prosti(50):
        if p < 5:
            continue
        ks = [k for k in range(2, 201, 2) if k % (p - 1)]
        for i, k in enumerate(ks):
            a = mod_p((1 - Fraction(p) ** (k - 1)) * (-B[k] / k), p)
            for k2 in ks[i + 1:]:
                if (k2 - k) % (p - 1) == 0:
                    b = mod_p((1 - Fraction(p) ** (k2 - 1)) * (-B[k2] / k2), p)
                    provera += 1
                    gresaka += a != b
    print(f"\nN5  Kumer: {provera} parova proveren, izuzetaka: {gresaka}")
    rez["N5"] = provera > 0 and gresaka == 0

    print("\nISHOD:", ", ".join(f"{k} {'POTVRĐENO' if v else 'PALO'}" for k, v in rez.items()))


if __name__ == "__main__":
    main()
