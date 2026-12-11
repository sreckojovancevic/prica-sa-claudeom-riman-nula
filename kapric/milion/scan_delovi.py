"""Sken Z(t) Rimanove zete PO DELOVIMA, otporan na prekid (nestanak struje, gasenje racunara).

- Opseg t se deli na delove (podrazumevano po 1000). Svaki zavrsen deo se ODMAH upisuje na disk
  (atomski: prvo privremeni fajl, pa preimenovanje), u folder --folder.
- Pri ponovnom pokretanju vec zavrseni delovi se preskacu; nastavlja se od onih koji nedostaju.
- Delovi se racunaju paralelno (--radnika), jer su medjusobno nezavisni.
- Kad su svi delovi gotovi: spajanje u jedan .npz (kljucevi z, peaks, rel) i
  TACAN ukupan broj nula u opsegu preko argumenta (Backlund): N(b)-N(a) = [theta(b)-theta(a) + A(b)-A(a)] / pi,
  gde je A(T) neprekidan argument zete duz horizontale od sigma=3 do 1/2. To mora biti ceo broj i mora
  se poklopiti sa brojem prolazaka kroz 0; razlika znaci preskocen tesan par (ili nula van linije).

Z(t) se racuna brzom Riman-Zigelovom formulom (glavna suma + C0 korekcija), isto kao scan.py.

Primer:  python scan_delovi.py --t-max 600000 --radnika 16
         python scan_delovi.py --t-min 1e9 --t-max 1.0001e9 --korak 0.003 --brzo --folder delovi_1e9 --izlaz scan_1e9.npz
Prekid:  samo ponovo pokreni istu komandu."""
import argparse
import glob
import os
import sys
import time
import numpy as np


def theta(t):
    return (t / 2) * np.log(t / (2 * np.pi)) - t / 2 - np.pi / 8 + 1 / (48 * t) + 7 / (5760 * t ** 3)


def Z_fast(t):
    a = np.sqrt(t / (2 * np.pi))
    N = np.floor(a).astype(int)
    p = a - N
    th = theta(t)
    out = np.zeros_like(t)
    for n in range(1, N.max() + 1):
        m = N >= n
        if m.all():
            out += np.cos(th - t * np.log(n)) / np.sqrt(n)
        else:
            out[m] += np.cos(th[m] - t[m] * np.log(n)) / np.sqrt(n)
    out *= 2
    c = np.cos(2 * np.pi * p)
    c = np.where(np.abs(c) < 1e-9, 1e-9, c)
    C0 = np.cos(2 * np.pi * (p * p - p - 1 / 16)) / c
    out += (-1.0) ** (N - 1) * (t / (2 * np.pi)) ** -0.25 * C0
    return out


def Z_grid(t_min, korak, k0, broj, m=64, sidro=256):
    """Z(t) na ravnomernoj mrezi t = t_min + (k0+j)*korak, j = 0..broj-1 (opcija --brzo).
    Glavna suma S(t) = sum n^(-1/2) e^(-i t ln n) racuna se po blokovima od m tacaka kao proizvod
    vektora i matrice R[n, j] = e^(-i j korak ln n) (bez kosinusa po tacki), a vektor se ponovo
    tacno izracuna svakih sidro*m tacaka, da se greska zaokruzivanja ne gomila.
    Provereno prema mpmath.siegelz: ista tacnost kao Z_fast (do 1e-5 na 1e9, 5e-5 na 1e10), 30-60x brze."""
    t = t_min + (k0 + np.arange(broj)) * korak
    a = np.sqrt(t / (2 * np.pi))
    N = np.floor(a).astype(int)
    p = a - N
    n0, n1 = int(N.min()), int(N.max())
    ln = np.log(np.arange(1, n0 + 1, dtype=float))
    w = np.exp(-0.5 * ln)
    R = np.exp(-1j * np.outer(ln, np.arange(m) * korak))
    rm = np.exp(-1j * m * korak * ln)
    S = np.empty(broj, complex)
    for b0 in range(0, broj, m):
        if (b0 // m) % sidro == 0:
            v = w * np.exp(-1j * t[b0] * ln)
        k = min(m, broj - b0)
        S[b0:b0 + k] = v @ R[:, :k]
        v = v * rm
    th = theta(t)
    out = 2 * np.real(np.exp(1j * th) * S)
    for nn in range(n0 + 1, n1 + 1):                 # clanovi koji se ukljuce unutar dela (N raste)
        mm = N >= nn
        out[mm] += 2 * np.cos(th[mm] - t[mm] * np.log(nn)) / np.sqrt(nn)
    c = np.cos(2 * np.pi * p)
    c = np.where(np.abs(c) < 1e-9, 1e-9, c)
    C0 = np.cos(2 * np.pi * (p * p - p - 1 / 16)) / c
    out += (-1.0) ** (N - 1) * (t / (2 * np.pi)) ** -0.25 * C0
    return out


def ime_dela(folder, j):
    return os.path.join(folder, f"deo_{j:06d}.npz")


def racunaj_deo(argz):
    """Racuna deo j: indeksi mreze k0..k1 (ukljucivo k1, koji je i pocetak sledeceg dela)."""
    j, t_min, korak, M, K_max, folder = argz[:6]
    brzo = len(argz) > 6 and argz[6]
    k0 = j * M
    k1 = min((j + 1) * M, K_max)
    k = np.arange(k0, k1 + 1)
    t = t_min + k * korak
    if brzo:
        Z = np.concatenate([Z_grid(t_min, korak, k0 + i, min(50000, len(t) - i)) for i in range(0, len(t), 50000)])
    else:
        Z = np.concatenate([Z_fast(t[i:i + 100000]) for i in range(0, len(t), 100000)])
    a = np.abs(Z)
    sc = np.where(np.sign(Z[:-1]) != np.sign(Z[1:]))[0]          # prelaz izmedju i i i+1
    cross_t = t[sc] - Z[sc] * (t[sc + 1] - t[sc]) / (Z[sc + 1] - Z[sc])
    if len(sc) == 0:
        seg = np.zeros(0); head = tail = a.max()
    else:
        seg = np.array([a[sc[i] + 1:sc[i + 1] + 1].max() for i in range(len(sc) - 1)])
        head = a[:sc[0] + 1].max()
        tail = a[sc[-1] + 1:].max() if sc[-1] + 1 < len(a) else 0.0
    privremeni = ime_dela(folder, j).replace(".npz", ".tmp.npz")
    np.savez(privremeni, j=j, k0=k0, k1=k1, t_min=t_min, korak=korak, M=M,
             cross_t=cross_t, seg=seg, head=head, tail=tail)
    os.replace(privremeni, ime_dela(folder, j))                   # atomski upis
    return j, len(sc), float(t[0]), float(t[-1])


def tacan_broj(a, b, dps=30):
    """N(b) - N(a) preko argumenta (theta + neprekidan arg zete po horizontali sigma: 3 -> 1/2)."""
    import mpmath as mp
    mp.mp.dps = dps

    def A(T):
        sig = mp.mpf(3)
        val = mp.zeta(sig + 1j * T)
        ukupno = mp.arg(val)                                       # |zeta(3+iT)-1| < 0.21, glavna grana je ispravna
        h = mp.mpf("0.05")
        while sig > mp.mpf("0.5"):
            novi_sig = max(sig - h, mp.mpf("0.5"))
            nova = mp.zeta(novi_sig + 1j * T)
            d = mp.arg(nova / val)
            if abs(d) > 0.5 and h > mp.mpf("1e-4"):                # prevelik skok: smanji korak
                h /= 2
                continue
            ukupno += d
            sig, val = novi_sig, nova
            h = min(h * 1.5, mp.mpf("0.05"))
        return ukupno

    v = (mp.siegeltheta(b) - mp.siegeltheta(a) + A(b) - A(a)) / mp.pi
    return float(v)


def spoji(folder, broj_delova, t_min, t_max, izlaz, proveri_broj):
    z_list, peaks = [], []
    carry = None
    imali_prelaz = False
    for j in range(broj_delova):
        d = np.load(ime_dela(folder, j))
        ct, seg = d["cross_t"], d["seg"]
        head, tail = float(d["head"]), float(d["tail"])
        if len(ct) == 0:
            carry = head if carry is None else max(carry, head)
            continue
        if imali_prelaz:
            peaks.append(max(carry, head))
        peaks.extend(seg.tolist())
        z_list.append(ct)
        carry = tail
        imali_prelaz = True
    z = np.concatenate(z_list)
    peaks = np.array(peaks)
    norm = np.array([np.median(peaks[max(0, i - 50):i + 51]) for i in range(len(peaks))])
    rel = peaks / norm
    print(f"\nspojeno: {len(z)} prolazaka kroz 0, t od {z[0]:.3f} do {z[-1]:.3f}")
    N_smooth = lambda T: T / (2 * np.pi) * np.log(T / (2 * np.pi * np.e)) + 7 / 8
    print(f"glatka procena N(t_max)-N(t_min): {N_smooth(t_max) - N_smooth(max(t_min, 14.0)):.1f}  (nije tacna, samo orijentir)")
    tacno = None
    if proveri_broj:
        print("racunam TACAN broj nula preko argumenta (moze potrajati nekoliko minuta)...")
        v = tacan_broj(t_min, t_max)
        tacno = int(round(v))
        print(f"tacan broj nula u ({t_min}, {t_max}]: {v:.4f} -> {tacno}")
        if abs(v - tacno) > 0.05:
            print("UPOZORENJE: rezultat nije blizu celog broja; tacka t_max je mozda preblizu nule. Promeni --t-max malo.")
        if tacno == len(z):
            print("PROVERA PROSLA: broj prolazaka = broj nula (nijedan par nije preskocen).")
        else:
            print(f"PROVERA NIJE PROSLA: razlika {tacno - len(z)}. Verovatno tesan par ispod koraka mreze; smanji --korak u tom delu.")
    np.savez(izlaz, z=z, peaks=peaks, rel=rel, t_min=t_min, t_max=t_max,
             tacan_broj=-1 if tacno is None else tacno)
    print(f"sacuvano: {izlaz}")


def main():
    ap = argparse.ArgumentParser(description="Sken Z(t) po delovima, otporan na prekid")
    ap.add_argument("--t-max", type=float, default=600000.0, help="gornja granica t (podrazumevano 600000, oko 10^6 nula)")
    ap.add_argument("--t-min", type=float, default=14.0, help="donja granica t (podrazumevano 14)")
    ap.add_argument("--korak", type=float, default=0.005, help="korak mreze (podrazumevano 0.005)")
    ap.add_argument("--deo", type=float, default=1000.0, help="sirina jednog dela u t (podrazumevano 1000)")
    ap.add_argument("--folder", default="delovi_zeta", help="folder za delove (podrazumevano delovi_zeta)")
    ap.add_argument("--radnika", type=int, default=max(1, (os.cpu_count() or 2) - 2), help="broj paralelnih procesa")
    ap.add_argument("--izlaz", default="scan_milion.npz", help="spojeni izlaz (podrazumevano scan_milion.npz)")
    ap.add_argument("--brzo", action="store_true",
                    help="brze racunanje Z na mrezi (30-60x, ista tacnost); preporuceno za t >= 1e8")
    ap.add_argument("--bez-provere", action="store_true", help="preskoci tacno brojanje nula na kraju")
    args = ap.parse_args()
    if not (0 < args.t_min < args.t_max) or args.korak <= 0 or args.deo <= args.korak:
        ap.error("neispravni argumenti")

    os.makedirs(args.folder, exist_ok=True)
    meta = os.path.join(args.folder, "parametri.txt")
    param = f"t_min={args.t_min} t_max={args.t_max} korak={args.korak} deo={args.deo}"
    if os.path.exists(meta):
        stari = open(meta).read().strip()
        if stari != param:
            sys.exit(f"Folder {args.folder} sadrzi delove sa drugim parametrima:\n  {stari}\n"
                     f"Pokreni sa istim parametrima ili izaberi drugi --folder.")
    else:
        open(meta, "w").write(param)
    for f in glob.glob(os.path.join(args.folder, "*.tmp.npz")):   # ostaci prekinutog upisa
        os.remove(f)

    M = int(round(args.deo / args.korak))
    K_max = int(np.floor((args.t_max - args.t_min) / args.korak))
    broj_delova = int(np.ceil(K_max / M))
    gotovi = {j for j in range(broj_delova) if os.path.exists(ime_dela(args.folder, j))}
    ostali = [j for j in range(broj_delova) if j not in gotovi]
    print(f"delova ukupno: {broj_delova}, vec gotovih: {len(gotovi)}, preostalo: {len(ostali)}, radnika: {args.radnika}")

    t0 = time.time()
    if ostali:
        zadaci = [(j, args.t_min, args.korak, M, K_max, args.folder, args.brzo) for j in ostali]
        if args.radnika > 1:
            from multiprocessing import Pool
            with Pool(args.radnika) as pool:
                for n, (j, nc, a, b) in enumerate(pool.imap_unordered(racunaj_deo, zadaci), 1):
                    el = time.time() - t0
                    print(f"  deo {j:5d} (t {a:9.1f}-{b:9.1f}): {nc:5d} prolazaka   [{n}/{len(ostali)}, {el/60:.1f} min]", flush=True)
        else:
            for n, z in enumerate(zadaci, 1):
                j, nc, a, b = racunaj_deo(z)
                print(f"  deo {j:5d} (t {a:9.1f}-{b:9.1f}): {nc:5d} prolazaka   [{n}/{len(ostali)}]", flush=True)
    t_kraj = args.t_min + K_max * args.korak
    spoji(args.folder, broj_delova, args.t_min, t_kraj, args.izlaz, not args.bez_provere)


if __name__ == "__main__":
    main()
