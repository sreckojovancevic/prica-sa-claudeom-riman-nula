"""Test P2 daleko izvan naseg opsega: Odlizkove tabele zeros3, zeros4, zeros5
(po 10^4 nula oko nule broj 10^12, 10^21, 10^22). U fajlu je gamma - osnova; osnova je u zaglavlju.

Razmaci se odmotavaju lokalnom gustinom (1/2pi) ln(t/2pi) (na prozoru od 10^4 nula gustina je prakticno konstantna).
K = Var(razmaci) / Var(tacna GUE); sum = K za GUE nizove iste duzine.
Predvidjanja zapisana 10. dec 2026. u 14:31, pre preuzimanja tabela (H1: 1/L, H2: 1/L^2; konstante iz merenja do t=25000)."""
import re
import sys
import numpy as np

_argv = sys.argv[:]
sys.argv = ["gue_tacno.py", "--seed", "42"]
_src = open("gue_tacno.py").read()
exec(_src[:_src.index("# ---------- nule zete")])
sys.argv = _argv
var_gue = np.trapezoid(SG ** 2 * P_EX, SG) - np.trapezoid(SG * P_EX, SG) ** 2

fajlovi = sys.argv[1:] or ["zeros3", "zeros4", "zeros5"]
reps = 200
print(f"{'tabela':8} {'n':>6} {'L':>6} {'K':>7} {'+-1sd':>6} | {'H1':>6} {'H2':>6} | {'(K-H1)/sd':>9} {'(K-H2)/sd':>9}")
rez = []
for f in fajlovi:
    tekst = open(f).read()
    osnova = int(re.search(r"gamma\s*-\s*(\d+)", tekst).group(1))
    x = np.array([float(l) for l in tekst.splitlines() if re.fullmatch(r"\s*\d+\.\d+\s*", l)])
    t_sred = osnova + float(np.median(x))
    L = np.log(t_sred / (2 * np.pi))
    s = np.diff(x) * L / (2 * np.pi)                       # odmotano: srednji razmak ~ 1
    s = s / s.mean() if abs(s.mean() - 1) > 0.01 else s
    K = np.var(s) / var_gue
    sd = np.std([np.var(gue_spacings(len(s))) / var_gue for _ in range(reps)], ddof=1)
    h1 = 1 - 0.109 * 8.21 / L
    h2 = 1 - 0.109 * (8.21 / L) ** 2
    rez.append((K, sd, h1, h2))
    print(f"{f:8} {len(s):6d} {L:6.2f} {K:7.4f} {sd:6.4f} | {h1:6.3f} {h2:6.3f} | {(K-h1)/sd:9.2f} {(K-h2)/sd:9.2f}"
          f"   (srednji razmak {np.diff(x).mean()*L/(2*np.pi):.4f})")

R = np.array(rez)
for name, col in (("H1", 2), ("H2", 3)):
    chi2 = np.sum(((R[:, 0] - R[:, col]) / R[:, 1]) ** 2)
    print(f"{name}: chi^2 = {chi2:.2f} (za {len(R)} tabele; oko {len(R)} znaci slaganje)")
w = 1 / R[:, 1] ** 2
Kpros = np.sum(w * R[:, 0]) / w.sum()
print(f"tezinski prosek K = {Kpros:.4f} +- {1/np.sqrt(w.sum()):.4f}; "
      f"H1 prosek {np.sum(w*R[:,2])/w.sum():.4f}, H2 prosek {np.sum(w*R[:,3])/w.sum():.4f}")
