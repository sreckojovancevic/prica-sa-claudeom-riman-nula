"""Zvuk ostatka zete: zbir talasa cos(t ln p)/sqrt(p) za proste p > 7 (sve sto je izvan omotaca 210).
Frekvencija ln p se mapira u Hz linearno: f_Hz = K * ln p. Faze su tacne (t0 = pocetna visina)."""
import numpy as np, wave, sys
SR=44100; DUR=8.0; PMAX=5_000_000; T0=1.0e4
K=100/np.log(11)          # ln 11 -> 100 Hz
# sito
s=np.ones(PMAX+1,bool); s[:2]=False
for i in range(2,int(PMAX**.5)+1):
    if s[i]: s[i*i::i]=False
p=np.nonzero(s)[0]; p=p[p>7]
f=K*np.log(p); a=1/np.sqrt(p)
n=int(SR*DUR); N=n
spec=np.zeros(N//2+1,complex)
b=np.round(f*N/SR).astype(int)
# tacna faza u trenutku t0 (u jedinicama zete): -t0*ln p ; vreme zvuka t_z = t0 + K*... (linearno skaliranje)
ph=-T0*np.log(p)
np.add.at(spec,b,a*np.exp(1j*ph))
x=np.fft.irfft(spec,N)
x/=np.max(np.abs(x))*1.05
# spektar: nagib log snage po log frekvenciji, u opsegu linija
P=np.abs(np.fft.rfft(x))**2; fr=np.fft.rfftfreq(N,1/SR)
lo,hi=f.min()*1.05,f.max()*0.95
edges=np.geomspace(lo,hi,25); c=[];pw=[]
for e1,e2 in zip(edges,edges[1:]):
    m=(fr>=e1)&(fr<e2); c.append(np.sqrt(e1*e2)); pw.append(P[m].mean())
# snaga po jedinici "zeta frekvencije" ln p; f_Hz = K ln p, pa je 1/f u ln p i 1/f u Hz isti nagib
slope=np.polyfit(np.log(c),np.log(pw),1)[0]
print(f"prostih: {len(p)}, opseg {f.min():.0f}-{f.max():.0f} Hz")
print(f"nagib spektra snage (log-log): {slope:.2f}   (beli sum 0, ruzicasti -1, braon -2)")
def save(name,y):
    y=(y*32767).astype(np.int16)
    with wave.open(name,'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(y.tobytes())
save("ostatak_zete.wav",x)
# kontrola: beli sum u istom opsegu
rng=np.random.default_rng(1); W=np.zeros(N//2+1,complex); m=(fr>=lo)&(fr<=hi)
W[m]=rng.normal(size=m.sum())+1j*rng.normal(size=m.sum()); y=np.fft.irfft(W,N); y/=np.max(np.abs(y))*1.05
save("beli_sum_isti_opseg.wav",y)
print("snimljeno: ostatak_zete.wav, beli_sum_isti_opseg.wav")
