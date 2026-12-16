"""Kada se ritam 2,3,5,7 ponovo 'upali'? (Sreckova ideja, 16. dec 2026; kod: Claude.)
R(t) = |prod_{p<=7} 1/(1 - p^(-1/2-it))|, R(0) = 23,49 (sve faze u istoj tacki: 'paljenje' u prstenu).
Prvi prelaz praga se meri POSLE silaska sa pocetnog vrha (ispravka: prvo pokretanje je merilo od t = 0,01, jos na vrhu).
Rekordi do 1e9: kandidati t_k = 2 pi k / ln 2 (faza dvojke ~ 0), fina provera oko kandidata.
Predvidjanja (pre racuna, simulacija na torusu): prag 10/15/18/20 prvi put oko t ~ 60/370/1300/4000 (do faktora 2-3);
svaki visi prag 3-4x kasnije; R(0) se ne dostize, ali se vrhovi priblizavaju.
Z1 (pre racuna): nedostatak 1 - R/R(0) na rekordima opada kao t^(-2/3) (Dirihle, 4 ritma), nagib -0,67 +- 0,2."""
import numpy as np
P = [2, 3, 5, 7]
def R(t):
    out = np.ones_like(t)
    for p in P:
        out /= np.abs(1 - p ** -0.5 * np.exp(-1j * t * np.log(p)))
    return out
R0 = R(np.array([0.0]))[0]
print(f"R(0) = {R0:.3f}")
for c in (10, 15, 18, 20):
    t0, nadjen = 0.0, None
    while t0 < 2e6 and nadjen is None:
        t = t0 + np.arange(0, 1e5, 0.005); r = R(t)
        if t0 == 0.0:
            ispod = np.argmax(r < c); r[:ispod] = 0
        i = np.argmax(r > c)
        if r[i] > c: nadjen = t[i]
        t0 += 1e5
    print(f"prag {c:>2}: prvi ponovni prelaz t = {nadjen:10.2f}" if nadjen else f"prag {c:>2}: nema do t = 2e6")
best, rek = 0.0, []
w2 = 2 * np.pi / np.log(2)
for k0 in range(1, int(1e9 / w2), 2_000_000):
    tk = np.arange(k0, min(k0 + 2_000_000, int(1e9 / w2)), dtype=np.float64) * w2
    rk = R(tk)
    for tc in tk[rk > max(best * 0.85, 12)]:
        tt = tc + np.arange(-0.6, 0.6, 0.0005); rr = R(tt); j = rr.argmax()
        if rr[j] > best:
            best = rr[j]; rek.append((tt[j], rr[j]))
print("rekordi (novi najvisi vrh) do 1e9:")
for tt, rr in rek:
    print(f"   t = {tt:13.2f}   R = {rr:6.3f}   ({rr/R0:.1%} od R(0))")

t_r = np.array([a for a, b in rek if a >= 1500]); d_r = 1 - np.array([b for a, b in rek if a >= 1500]) / R0
k, n0 = np.polyfit(np.log(t_r), np.log(d_r), 1)
res = np.log(d_r) - (k * np.log(t_r) + n0)
se = np.sqrt(np.sum(res ** 2) / (len(t_r) - 2) / np.sum((np.log(t_r) - np.log(t_r).mean()) ** 2))
print(f"Z1: nagib log(1 - R/R0) prema log t na {len(t_r)} rekorda (t >= 1500): {k:.3f} +- {se:.3f}  (predvidjeno -0,67)")
