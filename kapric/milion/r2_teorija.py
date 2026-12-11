"""Puna dvotackasta korelacija R2 nula zete na visini E (Bogomolny-Keating), prema BBLM 2006, jedn. 9-13:

  r2(e) = rho^2 + r_diag(e) + r_off(e),   rho = (1/2pi) log(E/2pi),  e u jedinicama t
  r_diag(e) = -(1/4pi^2) d^2/de^2 [ log|zeta(1+ie)|^2 + 2 sum_p sum_{r>=1} ((1-r)/r^2) p^-r cos(e r log p) ]
  r_off(e)  = (1/4pi^2) |zeta(1+ie)|^2 e^{i 2pi rho e} prod_p [1 - (1-p^{ie})^2/(p-1)^2]  + c.c.
  R2(s) = r2(s/rho) / rho^2   (odmotano: srednji razmak 1)

Napomena: koeficijent (1-r)/r^2 i eksponent p^-r su nase citanje (tekst je odstampan nejasno). Proveren je time sto
(a) dijagonalni deo tada daje tacno (1/2pi^2) sum log^2 p p^-r cos(e r log p) (eksplicitna formula), i
(b) razlika pune formule i razvoja opada kao rho^-4 (vidi provere ispod). Citanje (1-r)/r davalo je laznu konstantu.
Razvoj (jedn. 16): R2 = 1 - sin^2(pi s)/(pi s)^2 - Lambda/(pi^2 rho^2) sin^2(pi s) - Q/(2 pi^2 rho^3) s sin(2 pi s) + O(rho^-4)."""
import numpy as np
import mpmath as mp

mp.mp.dps = 30
_P = None


def _prosti(n=200000):
    global _P
    if _P is None:
        s = np.ones(n + 1, bool); s[:2] = False
        for i in range(2, int(n ** 0.5) + 1):
            if s[i]:
                s[i * i::i] = False
        _P = np.nonzero(s)[0].astype(float)
    return _P


def _zeta_delovi(e):
    """-2 Re[(zeta'/zeta)'(1+ie)] (= d^2/de^2 log|zeta(1+ie)|^2) i |zeta(1+ie)|^2."""
    s = mp.mpf(1) + 1j * mp.mpf(e)
    z0, z1, z2 = mp.zeta(s), mp.zeta(s, derivative=1), mp.zeta(s, derivative=2)
    d2 = -2 * mp.re(z2 / z0 - (z1 / z0) ** 2)
    return float(d2), float(abs(z0) ** 2)


def R2_puna(s, rho, rmax=40):
    p = _prosti()
    lp = np.log(p)
    out = []
    for si in np.atleast_1d(s):
        e = si / rho
        d2z, az2 = _zeta_delovi(e)
        r = np.arange(2, rmax + 1)[:, None]
        # d^2/de^2 [2 sum ((1-r)/r^2) p^-r cos(e r lp)] = 2 sum (r-1) lp^2 p^-r cos(e r lp)
        d2p = 2 * np.sum((r - 1) * lp ** 2 * p ** (-r) * np.cos(e * r * lp))
        r_diag = -(d2z + d2p) / (4 * np.pi ** 2)
        pe = np.exp(1j * e * lp)
        prod = np.exp(np.sum(np.log1p(-(1 - pe) ** 2 / (p - 1) ** 2)))
        r_off = 2 * np.real(az2 * np.exp(2j * np.pi * rho * e) * prod) / (4 * np.pi ** 2)
        out.append((rho ** 2 + r_diag + r_off) / rho ** 2)
    return np.array(out)


LAM, Q = 1.573151071, 2.315846384


def R2_razvoj(s, rho, red):
    s = np.asarray(s, float)
    r = 1 - (np.sin(np.pi * s) / (np.pi * s)) ** 2
    if red >= 2:
        r = r - LAM / (np.pi ** 2 * rho ** 2) * np.sin(np.pi * s) ** 2
    if red >= 3:
        r = r - Q / (2 * np.pi ** 2 * rho ** 3) * s * np.sin(2 * np.pi * s)
    return r


if __name__ == "__main__":
    # provera: c0 i Lambda, i da se puna formula za veliko rho slaze sa razvojem
    p = _prosti()
    c0 = np.sum(np.log(p) ** 2 / (p - 1) ** 2)
    g0, g1 = float(mp.euler), float(mp.stieltjes(1))
    print(f"c0 = {c0:.5f},  Lambda = g0^2 + 2 g1 + c0 = {g0**2 + 2*g1 + c0:.5f}  (rad: 1.57314)")
    print(f"Q = sum log^3 p/(p-1)^2 = {np.sum(np.log(p)**3/(p-1)**2):.5f}  (2.315846)")
    ss = np.array([0.3, 0.7, 1.0, 1.5, 2.2])
    for rho in (20.0, 60.0):
        f = R2_puna(ss, rho)
        for red in (0, 2, 3):
            print(f"rho={rho:5.1f} red {red}: max|puna - razvoj| = {np.abs(f - R2_razvoj(ss, rho, red)).max():.2e}")
