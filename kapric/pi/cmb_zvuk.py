"""Zvuk ranog svemira: spektar temperature kosmičkog pozadinskog zračenja (CMB), kao zvuk.
Spektar se računa programom CAMB sa parametrima Planck 2018. Multipol l postaje frekvencija
f = l Hz (izbor preslikavanja; tako prvi akustični pik l ≈ 220 pada blizu tona A3 = 220 Hz).
Snaga na frekvenciji l je D_l = l(l+1)C_l/2pi, veličina koja se crta na Planckovim graficima.
Faze su slučajne: CMB je gausovsko slučajno polje, pa nosi samo spektar, ne poruku.
Potrebno: pip install camb numpy"""
import numpy as np, wave, camb
pars = camb.set_params(H0=67.36, ombh2=0.02237, omch2=0.1200, mnu=0.06, omk=0,
                       tau=0.0544, As=2.1e-9, ns=0.9649, lmax=2600)
res = camb.get_results(pars)
D = res.get_cmb_power_spectra(pars, CMB_unit="muK")["total"][:, 0]   # D_l TT, l = 0..lmax
l = np.arange(len(D)); L = 2500
pik = [i for i in range(30, L) if D[i] > D[i-1] and D[i] >= D[i+1]]
print("akustični pikovi (l):", pik[:5])
SR = 44100; N = SR * 8
fr = np.fft.rfftfreq(N, 1/SR)
amp = np.interp(fr, l[2:L], np.sqrt(np.maximum(D[2:L], 0)), left=0, right=0)
rng = np.random.default_rng(7)
x = np.fft.irfft(amp * np.exp(2j*np.pi*rng.random(len(fr))), N)
x /= np.max(np.abs(x)) * 1.05
with wave.open("cmb_rani_svemir.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x*32767).astype(np.int16).tobytes())
P = np.abs(np.fft.rfft(x))**2
f0 = fr[(fr > 100) & (fr < 400)][np.argmax(P[(fr > 100) & (fr < 400)])]
print(f"najjači ton u snimku: {f0:.0f} Hz (prvi pik l = {pik[0]})")
print("snimljeno: cmb_rani_svemir.wav")
