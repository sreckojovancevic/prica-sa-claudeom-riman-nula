"""Provera primedbi Perplexity-ja (16. dec 2026): V1 plato i korak mreze, V2 nenadjene nule (tesni parovi),
V3 oduzimanje pola pre trazenja vrhova. Predvidjanja zapisana pre racuna (u razgovoru).
Primer: python provera_ppl.py ../milion/scan_milion.npz   (oko 2 min)"""
import sys, numpy as np
from scipy.signal import find_peaks
sys.argv=["x","--nule",(sys.argv[1] if len(sys.argv)>1 else "../milion/scan_milion.npz")]
src=open("prosti_u_nule.py").read(); exec(src[:src.index("def ocena")])
def gpol(t,U):
    c=0.5+1j*t
    return -np.real((np.exp(c*U)-1)/c-(np.exp(c*U)*(c*U-1)+1)/(U*c**2))
def ocena(X,T,korak,oduzmi=False,t0=10.0,vrati=False):
    broj=int((T-t0)/korak); t=t0+np.arange(broj)*korak
    g=G(X,t0,korak,broj,fejer=True)
    if oduzmi: g=g-gpol(t,np.log(X))
    pik,_=find_peaks(g,prominence=0.5*g.std()); tp=t[pik]
    z=nule_sve[(nule_sve>t0+1)&(nule_sve<T-1)]
    nd,gr,isk,ned=0,[],set(),[]
    for i,g0 in enumerate(z):
        lev=z[i]-z[i-1] if i>0 else z[1]-z[0]; des=z[i+1]-z[i] if i+1<len(z) else lev
        j=np.searchsorted(tp,g0); kand=[k for k in (j-1,j) if 0<=k<len(tp)]
        ok=False
        if kand:
            k=min(kand,key=lambda k:abs(tp[k]-g0)); d=tp[k]-g0
            if (d<0 and -d<lev/2) or (d>=0 and d<des/2): nd+=1; gr.append(abs(d)); isk.add(k); ok=True
        if not ok: ned.append((g0,min(lev,des)))
    r=(len(z),nd,len(tp)-len(isk),np.median(gr))
    return (r,ned) if vrati else r
print("V1: plato i korak mreze (Fejer)")
for T in (100,1000):
    for X in (10**4,10**6):
        a=ocena(X,T,0.005); b=ocena(X,T,0.001)
        print(f"  T={T} X={X:.0e}: korak 0.005 -> medijana {a[3]:.5f} | korak 0.001 -> medijana {b[3]:.5f}  (odnos {a[3]/b[3]:.1f}x), lazni {a[2]}->{b[2]}")
print("V2: nenadjene nule, T=1000, X=1e6")
r,ned=ocena(10**6,1000,0.005,vrati=True)
sred=lambda g: 2*np.pi/np.log(g/2/np.pi)
for g0,d in ned: print(f"  gamma={g0:9.4f}  razmak do suseda {d:.4f}  srednji {sred(g0):.4f}  odnos {d/sred(g0):.2f}")
print("V3: oduzimanje pola pre trazenja vrhova (Fejer, korak 0.005): nadjeno/lazni")
for T in (100,1000):
    for X in (30,100,1000,10**4,10**6):
        a=ocena(X,T,0.005); b=ocena(X,T,0.005,oduzmi=True)
        print(f"  T={T} X={X:>7}: bez {a[1]}/{a[0]} lazni {a[2]} | sa oduzetim polom {b[1]}/{b[0]} lazni {b[2]}")
