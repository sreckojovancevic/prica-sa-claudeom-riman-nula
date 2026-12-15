"""Slike i zvuk iz razgovora 15. dec 2026 (ideje: Sreko; kod i provere: Claude, Anthropic, Claude Opus 5.5).

  lenjir_prsten.png  G_X(t) za t od -60 do 60 (prosti do 1e4, Fejer): ogledalo, pol u prstenu, prazan pojas |t| < 14,13
  pojas_pol.png      prazan pojas zapisan kao kosinusni integral pola u s = 1; posle oduzimanja ostaju samo nule
  torus_5_7.png      torus mod 7 x mod 5: put brojeva, nule prstenova, prosti <= 1e5 po dozvoljenim mestima
  zvucnik_2357.wav   12 s: tonovi f_p = 110 Hz * ln p / ln 2, jacina ln p / sqrt p; 2, pa +3, +5, +7 (po 3 s)
  zvucnik_2357.png   talasni oblik za svaku fazu

Primer: python prsten_i_talasi.py --nule ../milion/scan_milion.npz"""
import sys, wave
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

_src = open("prosti_u_nule.py").read()
exec(_src[:_src.index("def ocena")])          # mangolt, G, nule_sve (cita --nule)

# ---- 1. lenjir kroz prsten
X = 10000; k = 0.005; t0 = -60.0; n = int(120 / k) + 1; t = t0 + np.arange(n) * k
g = G(X, t0, k, n, fejer=True)
z = nule_sve[nule_sve < 60]
fig, ax = plt.subplots(figsize=(11, 4.6))
ax.plot(t, g, lw=0.9, color="C0")
for zz in z:
    ax.axvline(zz, color="r", lw=0.5, ls=":"); ax.axvline(-zz, color="r", lw=0.5, ls=":")
h = g.max() - g.min()
ax.add_patch(Ellipse((0, (g.max() + g.min()) / 2), 3.2, h * 1.1, fill=False, lw=3, color="k"))
ax.axvspan(-14.1347, 14.1347, color="gray", alpha=0.08)
ax.text(0, g.max() + 0.08 * h, "0 (prsten)", ha="center", fontsize=10)
ax.text(7, g.min() + 0.05 * h, "prazan pojas: |t| < 14,13", fontsize=8, color="gray")
ax.text(37, g.max() * 0.55, "+t: nule ½+iγ", ha="center", fontsize=9)
ax.text(-37, g.max() * 0.55, "−t: nule ½−iγ (odraz)", ha="center", fontsize=9)
ax.set_ylim(g.min() - 0.05 * h, g.max() + 0.18 * h)
ax.set_xlabel("t (lenjir)   crveno: prave nule"); ax.set_yticks([])
ax.set_title("Lenjir kroz prsten: G_X(t) od prostih do X = 10⁴ (postepeno utišavanje)", fontsize=10)
fig.tight_layout(); fig.savefig("lenjir_prsten.png", dpi=120); plt.close(fig)

# ---- 2. prazan pojas = pol (kosinusni integral)
U = np.log(X); t0 = -30.0; n = int(60 / k) + 1; t = t0 + np.arange(n) * k
g = G(X, t0, k, n, fejer=True)
c = 0.5 + 1j * t
gp = -np.real((np.exp(c * U) - 1) / c - (np.exp(c * U) * (c * U - 1) + 1) / (U * c ** 2))
r = g - gp
p = np.abs(t) < 12
print(f"pojas |t|<12: sd(G) = {g[p].std():.3f}, sd(G - G_pol) = {r[p].std():.3f}  -> pol objasnjava {1 - (r[p].std() / g[p].std())**2:.1%}")
fig, axs = plt.subplots(2, 1, figsize=(10, 5.5), sharex=True)
axs[0].plot(t, g, lw=0.9, label="G_X (prosti do 10⁴)")
axs[0].plot(t, gp, "r--", lw=0.9, label="samo pol: G_pol (kosinusni integral)")
axs[1].plot(t, r, lw=0.9, color="k", label="ostatak G_X − G_pol: ostaju samo nule")
for ax in axs:
    ax.axvspan(-14.1347, 14.1347, color="gray", alpha=0.08); ax.legend(fontsize=8); ax.set_yticks([])
    for zz in (14.1347, 21.022, 25.0109):
        ax.axvline(zz, color="r", ls=":", lw=0.6); ax.axvline(-zz, color="r", ls=":", lw=0.6)
axs[1].set_xlabel("t")
fig.suptitle("Prazan pojas |t| < 14,13: pol u s = 1 zapisan kao kosinusni integral", fontsize=10)
fig.tight_layout(); fig.savefig("pojas_pol.png", dpi=120); plt.close(fig)

# ---- 3. torus mod 7 x mod 5
R, rr = 3.0, 1.1
tor = lambda a, b: ((R + rr * np.cos(b)) * np.cos(a), (R + rr * np.cos(b)) * np.sin(a), rr * np.sin(b))
N = 100000; s = np.ones(N + 1, bool); s[:2] = False
for i in range(2, int(N ** .5) + 1):
    if s[i]: s[i * i::i] = False
cnt = np.zeros((7, 5), int)
for q in np.nonzero(s)[0]:
    cnt[q % 7, q % 5] += 1
print(f"torus: prosti <= 1e5 po 24 dozvoljena mesta: {cnt[1:,1:].min()}..{cnt[1:,1:].max()}; na nulama prstenova: {cnt[0,:].sum()+cnt[:,0].sum()-cnt[0,0]} (samo 5 i 7)")
fig = plt.figure(figsize=(9, 7.5)); ax = fig.add_subplot(111, projection="3d")
u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 60), np.linspace(0, 2 * np.pi, 30))
ax.plot_surface(*tor(u, v), color="lightgray", alpha=0.12, linewidth=0)
tt = np.linspace(0, 35, 2000)
ax.plot(*tor(2 * np.pi * tt / 7, 2 * np.pi * tt / 5), color="C0", lw=0.8, alpha=0.7, label="put brojeva 0, 1, 2, … (vraća se posle 35)")
for i in range(7):
    for j in range(5):
        x, y, zz = tor(2 * np.pi * i / 7, 2 * np.pi * j / 5)
        if i == 0 or j == 0:
            ax.scatter(x, y, zz, color="red", s=40, marker="x")
        else:
            ax.scatter(x, y, zz, color="green", s=8 + cnt[i, j] / 12, alpha=0.85)
ax.scatter([], [], color="red", marker="x", label="nula na nekom prstenu (deljivo sa 5 ili 7): prosti ne mogu")
ax.scatter([], [], color="green", label="dozvoljena mesta (24 od 35); veličina = broj prostih ≤ 10⁵")
ax.set_axis_off(); ax.view_init(elev=38, azim=-60); ax.set_box_aspect((1, 1, 0.42))
ax.legend(loc="lower center", fontsize=8, bbox_to_anchor=(0.5, -0.02))
ax.set_title("Torus mod 7 × mod 5: ritam prostih 5 i 7", fontsize=11)
fig.tight_layout(); fig.savefig("torus_5_7.png", dpi=120); plt.close(fig)

# ---- 4. zvucnik 2, 3, 5, 7
fs = 44100; P = [2, 3, 5, 7]
f = {q: 110.0 * np.log(q) / np.log(2) for q in P}; w = {q: np.log(q) / np.sqrt(q) for q in P}
seg = 3.0; ts = np.arange(int(seg * fs)) / fs
y = np.concatenate([sum(w[q] * np.cos(2 * np.pi * f[q] * (ts + i * seg)) for q in P[:i + 1]) for i in range(4)])
env = np.ones_like(y); rr_ = int(0.02 * fs)
for i in range(4):
    a = i * len(ts); env[a:a + rr_] *= np.linspace(0, 1, rr_); env[a + len(ts) - rr_:a + len(ts)] *= np.linspace(1, 0, rr_)
y = 0.8 * (y * env) / np.abs(y * env).max()
with wave.open("zvucnik_2357.wav", "wb") as wv:
    wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(fs); wv.writeframes((y * 32767).astype(np.int16).tobytes())
fig, axs = plt.subplots(4, 1, figsize=(9, 6.5), sharex=True)
tm = np.arange(int(0.12 * fs)) / fs
for i, ax in enumerate(axs):
    ax.plot(tm * 1000, sum(w[q] * np.cos(2 * np.pi * f[q] * tm) for q in P[:i + 1]), lw=0.9); ax.set_yticks([])
    ax.set_title("zvučnik: " + " + ".join(str(q) for q in P[:i + 1]), fontsize=9, loc="left")
axs[-1].set_xlabel("vreme (ms)")
fig.suptitle("Talas malih prostih: frekvencija ∝ ln p, jačina ln p/√p (eksplicitna formula)", fontsize=10)
fig.tight_layout(); fig.savefig("zvucnik_2357.png", dpi=120); plt.close(fig)
print("napravljeno: lenjir_prsten.png, pojas_pol.png, torus_5_7.png, zvucnik_2357.wav, zvucnik_2357.png")
