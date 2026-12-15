"""Koji prosti broj koliko 'steze' (doprinos kontrakciji K), u modelu iz k_iz_r2.py (puna R2 -> K, determinantno).
Iz aritmetickog dela Bogomolny-Keating formule (suma po prostim u r_diag i proizvod u r_off) izbacuje se skup prostih;
|zeta(1+ie)|^2 (pol i Lorencove konstante) ostaje netaknut. Podela je zato delimicno konvencija.
Predvidjanja zapisana 15. dec 2026. pre racuna: P1 izbacivanje smanjuje kontrakciju; P2 redosled 2>3>5>7, udeli ~ ln^2 p/(p-1)^2
(2:3:5 ~ 0.48:0.30:0.16); P3 prosti > 100 zajedno < 10 % aritmetickog dela."""
import sys
import numpy as np
import r2_teorija as T
from scipy.interpolate import CubicSpline

src = open("k_iz_r2.py").read()
exec(src[src.index("def var_iz_jezgra"):src.index("sinc = lambda")])
V0 = 0.179993877691937


def R2_bez(s, rho, izbaci, rmax=40):
    p = T._prosti()
    if izbaci == "sve":
        maska = np.zeros(len(p), bool)
    else:
        maska = ~np.isin(p, list(izbaci))
    p = p[maska]; lp = np.log(p)
    out = []
    for si in np.atleast_1d(s):
        e = si / rho
        d2z, az2 = T._zeta_delovi(e)
        if len(p):
            r = np.arange(2, rmax + 1)[:, None]
            d2p = 2 * np.sum((r - 1) * lp ** 2 * p ** (-r) * np.cos(e * r * lp))
            pe = np.exp(1j * e * lp)
            prod = np.exp(np.sum(np.log1p(-(1 - pe) ** 2 / (p - 1) ** 2)))
        else:
            d2p, prod = 0.0, 1.0
        r_diag = -(d2z + d2p) / (4 * np.pi ** 2)
        r_off = 2 * np.real(az2 * np.exp(2j * np.pi * rho * e) * prod) / (4 * np.pi ** 2)
        out.append((rho ** 2 + r_diag + r_off) / rho ** 2)
    return np.array(out)


def K(rho, izbaci=()):
    return var_iz_jezgra(jezgro_iz_R2(lambda s: R2_bez(s, rho, izbaci))) / V0


t = float(sys.argv[1]) if len(sys.argv) > 1 else 1e10
rho = np.log(t / 2 / np.pi) / 2 / np.pi
Kp = K(rho); Ks = K(rho, "sve")
print(f"t = {t:.0e}, rho = {rho:.2f}")
print(f"K puna formula            = {Kp:.4f}   (kontrakcija 1-K = {1-Kp:.4f})")
print(f"K bez celog aritm. dela   = {Ks:.4f}   -> aritmeticki deo nosi {Ks-Kp:+.4f} od K")
ar = Ks - Kp
p = T._prosti()
tez = lambda q: np.log(q) ** 2 / (q - 1) ** 2
print(f"\n{'izbacen':>18} | {'K':>7} {'dK':>8} {'udeo aritm.':>11} | {'ln^2p/(p-1)^2 udeo':>18}")
for q in (2, 3, 5, 7, 11, 13):
    k = K(rho, (q,)); print(f"{q:>18d} | {k:7.4f} {k-Kp:+8.4f} {(k-Kp)/ar:11.2f} | {tez(q)/np.sum(tez(p)):18.2f}")
for opis, sk in (("svi <= 13", [2, 3, 5, 7, 11, 13]), ("svi <= 100", list(p[p <= 100])), ("svi > 100", list(p[p > 100]))):
    k = K(rho, sk); print(f"{opis:>18} | {k:7.4f} {k-Kp:+8.4f} {(k-Kp)/ar:11.2f} |")
