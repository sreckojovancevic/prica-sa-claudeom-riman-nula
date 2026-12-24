"""Zvuk decimala pi: svaka cifra je jedan uzorak, (d - 4.5)/4.5, 44100 cifara u sekundi."""
import numpy as np, wave, gmpy2
SR=44100; N=SR*8
gmpy2.get_context().precision=int((N+50)*3.33)
d=np.frombuffer(str(gmpy2.const_pi()).replace('.','')[1:N+1].encode(),np.uint8)-48
x=(d-4.5)/4.5
P=np.abs(np.fft.rfft(x))**2; fr=np.fft.rfftfreq(N,1/SR)
edges=np.geomspace(50,20000,25); c=[];pw=[]
for e1,e2 in zip(edges,edges[1:]):
    m=(fr>=e1)&(fr<e2); c.append(np.sqrt(e1*e2)); pw.append(P[m].mean())
print(f"decimala: {N}, nagib spektra snage: {np.polyfit(np.log(c),np.log(pw),1)[0]:.2f}  (beli 0)")
y=(x*0.9*32767).astype(np.int16)
with wave.open("decimale_pi.wav",'wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(y.tobytes())
print("snimljeno: decimale_pi.wav")
