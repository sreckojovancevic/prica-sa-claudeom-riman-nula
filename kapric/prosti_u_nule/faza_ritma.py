"""F1-F3 (16. dec 2026): da li faza ritma 2,3,5,7 odredjuje lokalnu gustinu nula?
N(t) = theta(t)/pi + 1 + (1/pi) arg zeta(1/2+it); arg zeta = phi_R(t) + faza zbira po 48 mesta (mod 210),
phi_R(t) = -sum_{p<=7} arg(1 - p^(-1/2-it))  (|p^(-1/2)| < 1, pa nema skokova grane).
Predvidjanja zapisana pre racuna: F1 korelacija viska nula i dphi_R/pi pozitivna; F2 nagib 0,8-1,2; F3 u prozorima
sa najvisih 10 % R visak negativan.  Primer: python faza_ritma.py ../milion/scan_milion.npz"""
import sys
import numpy as np
import mpmath as mp

z = np.load(sys.argv[1] if len(sys.argv) > 1 else "../milion/scan_milion.npz")["z"]
P = [2, 3, 5, 7]
phiR = lambda t: -np.sum([np.angle(1 - p ** (-(0.5 + 1j * t))) for p in P], axis=0)
logR = lambda t: -np.sum([np.log(np.abs(1 - p ** (-(0.5 + 1j * t)))) for p in P], axis=0)
th = lambda t: np.array([float(mp.siegeltheta(x)) for x in np.atleast_1d(t)])

D = 2.0
a = np.arange(100.0, 600000.0 - D, D); b = a + D
broj = np.searchsorted(z, b) - np.searchsorted(z, a)
# glatki deo: (theta(b)-theta(a))/pi; theta racunamo asimptotski (brzo i tacno za t >= 100)
def theta_as(t):
    return t / 2 * np.log(t / (2 * np.pi)) - t / 2 - np.pi / 8 + 1 / (48 * t) + 7 / (5760 * t ** 3)
print("provera theta_as naspram mpmath:", abs(theta_as(np.array([150.0, 5e5])) - th([150.0, 5e5])).max())
visak = broj - (theta_as(b) - theta_as(a)) / np.pi
dphi = (phiR(b) - phiR(a)) / np.pi
r = np.corrcoef(visak, dphi)[0, 1]
nagib, odsecak = np.polyfit(dphi, visak, 1)
n = len(visak)
# greska nagiba: blok-butstrep (20 blokova po visini)
bl = np.array_split(np.arange(n), 20)
nag = [np.polyfit(dphi[i], visak[i], 1)[0] for i in bl]
print(f"prozora: {n}, srednji visak: {visak.mean():+.4f} (treba ~0)")
print(f"F1: korelacija visak ~ dphi_R/pi = {r:.3f}")
print(f"F2: nagib = {nagib:.3f} +- {np.std(nag, ddof=1)/np.sqrt(len(nag)):.3f}   (odsecak {odsecak:+.4f})")
sred = (a + b) / 2; lr = logR(sred)
gore = lr >= np.quantile(lr, 0.9); dole = lr <= np.quantile(lr, 0.1)
print(f"F3: visak nula u prozorima sa najvisih 10% R: {visak[gore].mean():+.4f} (+- {visak[gore].std()/np.sqrt(gore.sum()):.4f}); najnizih 10%: {visak[dole].mean():+.4f}")
print(f"    ocekivano iz faze (nagib 1): gore {dphi[gore].mean():+.4f}, dole {dphi[dole].mean():+.4f}")
