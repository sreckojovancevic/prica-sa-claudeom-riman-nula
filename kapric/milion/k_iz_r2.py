"""K iz pune R2 (Bogomolny-Keating) uz pretpostavku determinantnog procesa: jezgro J(s) = znak(sin pi s) * sqrt(max(0, 1 - R2(s))),
J(0) = 1 (gustina 1). E(s) = det(I - J) na [0, s] (Bornemann), <s^2> = 2 int E, Var = <s^2> - 1, K = Var / Var_GUE.
Znak jezgra je izabran pre racuna kao kod sinusnog jezgra. Nema slobodnih parametara.
Za R2 = GUE (sinc) daje tacno Var = 0.17999 (provera).\nPrimer: python k_iz_r2.py            (visoki prozori, ~2 min)\n        python k_iz_r2.py --nisko    (i delovi miliona nula, jos ~3 min)"""
import sys
import numpy as np
from scipy.interpolate import CubicSpline
import r2_teorija as T

def var_iz_jezgra(J, smax=5.0, m=40, n=300):
    xg, wg = np.polynomial.legendre.leggauss(m)
    def E(s):
        x = (xg + 1) * s / 2; w = wg * s / 2; sw = np.sqrt(w)
        return np.linalg.det(np.eye(m) - sw[:, None] * J(np.abs(x[:, None] - x[None, :])) * sw[None, :])
    s, w = np.polynomial.legendre.leggauss(n)
    s = (s + 1) * smax / 2; w = w * smax / 2
    return 2 * np.sum(w * np.array([E(si) for si in s])) - 1

def jezgro_iz_R2(R2fun):
    g = np.linspace(0, 5.2, 1041)
    r = R2fun(np.maximum(g, 1e-6))
    j = np.sign(np.sin(np.pi * g)) * np.sqrt(np.maximum(0.0, 1 - r))
    j[0] = 1.0
    return CubicSpline(g, j)

sinc = lambda u: np.sinc(u)
V0 = var_iz_jezgra(sinc)
Vg = var_iz_jezgra(jezgro_iz_R2(lambda s: T.R2_razvoj(s, 1e9, 0)))
print(f"provera: Var(sinc) = {V0:.5f}, Var(jezgro iz R2_GUE preko sqrt) = {Vg:.5f}  (tacno 0.17999)")
# izmerene vrednosti: odeljci 2-3, 5, 8 README-a (sd na visokim prozorima iz samih nula, na Odlizkovim tabelama 0.4 * GUE sum)
for t, Kizm, sd in ((1e8, 0.9535, 0.0017), (1e9, 0.9628, 0.0016), (1e10, 0.9699, 0.0017), (1e12, 0.9816, 0.0055), (1e21, 0.9974, 0.0055), (1e22, 0.9771, 0.0055)):
    rho = np.log(t / 2 / np.pi) / 2 / np.pi
    K = var_iz_jezgra(jezgro_iz_R2(lambda s: T.R2_puna(s, rho))) / V0
    print(f"t={t:.0e} rho={rho:5.2f}: K(puna R2, determinantno) = {K:.4f}   izmereno {Kizm:.4f} +- {sd:.4f}   ({(Kizm-K)/sd:+.1f} sd)")

# niske visine: delovi miliona nula (odeljak 2 / bblm.py), sd = GUE sum (konzervativno)
nisko = [(5.49, 0.8401, 0.0462), (6.34, 0.8538, 0.0249), (7.09, 0.8700, 0.0182), (7.79, 0.8847, 0.0123), (8.64, 0.8949, 0.0067),
         (9.39, 0.9051, 0.0050), (10.09, 0.9130, 0.0034), (10.78, 0.9199, 0.0023), (11.29, 0.9241, 0.0023)]
if "--nisko" in sys.argv:
    for L, Kizm, sd in nisko:
        rho = L / (2 * np.pi)
        K = var_iz_jezgra(jezgro_iz_R2(lambda s: T.R2_puna(s, rho))) / V0
        print(f"L={L:5.2f} rho={rho:4.2f}: K(puna R2, determinantno) = {K:.4f}   izmereno {Kizm:.4f} +- {sd:.4f}   ({(Kizm-K)/sd:+.1f} sd)")
