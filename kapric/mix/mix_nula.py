"""Mix dva plana iz istog početka: ζ(s) · L(s, χ₄) = ζ_Q(i)(s) (Dedekindova zeta Gausovih celih).
Nule ζ, nule L(χ₄) i njihova unija (mix): krutost razmaka i zvuk. Srećkova ideja, kod Claude.
Potrebno: pip install python-flint numpy scipy matplotlib"""
import numpy as np, flint, math, wave, os
os.makedirs("zvuk", exist_ok=True)
from scipy.optimize import brentq
T = 600.0
flint.ctx.prec = 64
# nule ζ
z = np.array([float(r.imag.mid()) for r in flint.acb.zeta_zeros(1, 360)]); z = z[z < T]
# nule L(s, χ4): Hardijeva funkcija Z_χ(t) = e^{iθ(t)} L(1/2+it, χ4), θ = (t/2)ln(4/π) + arg Γ((3/2+it)/2)  (χ4 neparan, koren 1)
chi = flint.dirichlet_char(4, 3)
def Zc(t):
    s = flint.acb(0.5, t)
    th = (t/2)*math.log(4/math.pi) + float(flint.acb(0.75, t/2).lgamma().imag.mid())
    v = flint.acb.dirichlet_l(s, chi) * flint.acb(0, th).exp()
    return float(v.real.mid())
g = np.arange(0.5, T, 0.02); zv = np.array([Zc(t) for t in g])
idx = np.flatnonzero(np.sign(zv[:-1]) * np.sign(zv[1:]) < 0)
l = np.array([brentq(Zc, g[i], g[i+1], xtol=1e-10) for i in idx])
# kontrola: N_χ(T) ≈ (T/2π) ln(4T/(2πe)) − 1/8? proveri sa glatkim brojem
Nl = T/(2*math.pi)*math.log(4*T/(2*math.pi*math.e)) - 1/8 + 7/8 - 3/4
print(f"ζ: {len(z)} nula do {T:.0f};  L(χ4): {len(l)} nula (glatko očekivano ≈ {T/(2*math.pi)*math.log(4*T/(2*math.pi*math.e)):.0f}); prva {l[0]:.4f}")
def razvij(x, q):              # razmaci u jedinicama srednjeg razmaka (lokalna gustina)
    gust = np.log(q * x / (2*math.pi)) / (2*math.pi)
    return np.diff(x) * gust[:-1]
s_z = razvij(z, 1); s_l = razvij(l, 4)
m = np.sort(np.r_[z, l]); gm = (np.log(m/(2*math.pi)) + np.log(4*m/(2*math.pi))) / (2*math.pi)
s_m = np.diff(m) * gm[:-1]
for ime, s in [("ζ", s_z), ("L(χ4)", s_l), ("mix ζ·L(χ4)", s_m)]:
    print(f"{ime:12s}  razmaka {len(s):4d}   blizu (s<0,25): {np.mean(s<0.25)*100:5.1f}%   rasipanje {s.std():.2f}   najmanji {s.min():.3f}")
print("poređenje: GUE blizu ≈ 1,6%, rasipanje ≈ 0,42;  Poisson (bez reda) ≈ 22%, rasipanje 1,0")
# kontrola: isti mix, ali L(χ4) nule pomerene za slučajan pomak (nezavisna superpozicija)
rng = np.random.default_rng(0); bl = []
for _ in range(200):
    lp = np.sort((l - 6 + rng.uniform(0, T - 6)) % (T - 6) + 6)
    mm = np.sort(np.r_[z, lp]); gg = (np.log(mm/(2*math.pi)) + np.log(4*mm/(2*math.pi))) / (2*math.pi)
    bl.append(np.mean(np.diff(mm) * gg[:-1] < 0.25) * 100)
print(f"nezavisna superpozicija (200 slučajnih pomaka): blizu {np.mean(bl):.1f}% ± {np.std(bl):.1f}%")

# ZVUK: svaka nula je udarac; ζ visok ton (880 Hz), L(χ4) dubok (330 Hz); ceo put do T traje 24 s
SR, DUR = 44100, 24.0
def udarci(x, f, amp=0.6):
    y = np.zeros(int(SR*DUR) + SR)
    tt = np.arange(int(0.12*SR)) / SR; ton = amp*np.sin(2*np.pi*f*tt)*np.exp(-tt*30)
    for t0 in x * DUR / T:
        i = int(t0*SR); y[i:i+len(ton)] += ton
    return y
def snimi(ime, y):
    y = y / max(1e-9, np.abs(y).max()) * 0.8
    with wave.open(ime, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype(np.int16).tobytes())
yz, yl = udarci(z, 880), udarci(l, 330)
snimi("zvuk/zeta.wav", yz); snimi("zvuk/L_chi4.wav", yl); snimi("zvuk/mix_zeta_L.wav", yz + yl)
# stereo „Free Jazz“ (Ornette Coleman, 1961: dva kvarteta, levo i desno): ζ levo, L(χ4) desno
st = np.stack([yz, yl], axis=1); st = st / np.abs(st).max() * 0.8
with wave.open("zvuk/free_jazz_stereo.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes())
print("zvuk: zeta.wav, L_chi4.wav, mix_zeta_L.wav, free_jazz_stereo.wav (ζ levo, L(χ4) desno)")

import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
INK, SEC, B1, O1, A1 = "#191919", "#666666", "#257de0", "#f47230", "#00b894"
x = np.linspace(0, 3, 300)
gue = 32/np.pi**2 * x**2 * np.exp(-4*x**2/np.pi)   # Vignerova procena za GUE
fig, ax = plt.subplots(1, 3, figsize=(15, 4.6), sharey=True, constrained_layout=True)
for a, (ime, s, c) in zip(ax, [("ζ (Riman)", s_z, B1), ("L(s, χ₄)", s_l, O1), ("mix ζ · L(χ₄)", s_m, A1)]):
    a.hist(s, bins=np.arange(0, 3.01, 0.125), density=True, color=c, edgecolor="white", lw=2)
    a.plot(x, gue, color=INK, lw=1.5, label="GUE (kruto)"); a.plot(x, np.exp(-x), color=SEC, lw=1.5, ls="--", label="Poisson (bez reda)")
    a.set_title(f"{ime}: blizu (s<0,25) {np.mean(s<0.25)*100:.1f}%", loc="left", color=INK)
    a.set_xlabel("razmak / srednji razmak", color=SEC); a.spines[["top", "right"]].set_visible(False)
ax[0].set_ylabel("gustina", color=SEC); ax[0].legend(frameon=False)
fig.savefig("mix_razmaci.png", dpi=120)
