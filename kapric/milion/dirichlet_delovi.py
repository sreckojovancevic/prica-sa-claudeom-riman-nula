"""Sken nula Dirihleove L-funkcije L(s, chi_4) PO DELOVIMA, otporan na prekid.

Ispravke u odnosu na dirichlet_scan.py (Qwen):
  1. Fazni faktor za neparan karakter chi_4: theta(t) = Im logGamma(3/4 + it/2) + (t/2) ln(4/pi)
     (ranije Gamma(1/4 + it/2) i mp.arg, koji je i prekidan).
  2. Cuvaju se JEDINSTVENE nule (ranije parovi (z1,z2),(z2,z3)... pa je flatten udvostrucavao nule).
  3. Delovi se odmah upisuju na disk (atomski) i preskacu pri ponovnom pokretanju; racunaju se paralelno.
  4. Na kraju: TACAN broj nula u opsegu preko argumenta (Backlund):
     N(b)-N(a) = [theta(b)-theta(a) + A(b)-A(a)] / pi, A(T) = neprekidan arg L(sigma+iT), sigma: 3 -> 1/2.

Polozaj nule = linearna interpolacija na mrezi (dovoljno za statistiku razmaka); vrh = najveci |Z| na mrezi
izmedju dve nule (bez dodatnog preciziranja, radi brzine).

L(s, chi_4) = 4^-s [zeta(s, 1/4) - zeta(s, 3/4)] racuna mpmath, pa je racun spor i raste sa visinom
(oko 0.05 s po tacki na t=1000, 0.3 s na t=10^4). Realan domet: t do oko 10^4 (oko 12000 nula).

Primer:  python dirichlet_delovi.py --t-max 10000 --radnika 16
Prekid:  samo ponovo pokreni istu komandu."""
import argparse
import glob
import os
import sys
import time
import numpy as np

Q = 4


def Z_chi4(t, mp):
    s = mp.mpf("0.5") + 1j * t
    L = mp.power(Q, -s) * (mp.zeta(s, mp.mpf(1) / 4) - mp.zeta(s, mp.mpf(3) / 4))
    th = mp.im(mp.loggamma(mp.mpf(3) / 4 + 0.5j * t)) + 0.5 * t * mp.log(Q / mp.pi)
    return float(mp.re(mp.exp(1j * th) * L))


def ime_dela(folder, j):
    return os.path.join(folder, f"deo_{j:06d}.npz")


def racunaj_deo(argz):
    j, t_min, korak, M, K_max, folder = argz
    import mpmath as mp
    mp.mp.dps = 15
    k0 = j * M
    k1 = min((j + 1) * M, K_max)
    t = t_min + np.arange(k0, k1 + 1) * korak
    Z = np.array([Z_chi4(x, mp) for x in t])
    a = np.abs(Z)
    sc = np.where(np.sign(Z[:-1]) != np.sign(Z[1:]))[0]
    cross_t = t[sc] - Z[sc] * (t[sc + 1] - t[sc]) / (Z[sc + 1] - Z[sc])
    if len(sc) == 0:
        seg = np.zeros(0); head = tail = a.max()
    else:
        seg = np.array([a[sc[i] + 1:sc[i + 1] + 1].max() for i in range(len(sc) - 1)])
        head = a[:sc[0] + 1].max()
        tail = a[sc[-1] + 1:].max() if sc[-1] + 1 < len(a) else 0.0
    privremeni = ime_dela(folder, j).replace(".npz", ".tmp.npz")
    np.savez(privremeni, j=j, cross_t=cross_t, seg=seg, head=head, tail=tail)
    os.replace(privremeni, ime_dela(folder, j))
    return j, len(sc), float(t[0]), float(t[-1])


def tacan_broj(a, b, dps=25):
    import mpmath as mp
    mp.mp.dps = dps

    def L(s):
        return mp.power(Q, -s) * (mp.zeta(s, mp.mpf(1) / 4) - mp.zeta(s, mp.mpf(3) / 4))

    def theta(t):
        return mp.im(mp.loggamma(mp.mpf(3) / 4 + 0.5j * t)) + 0.5 * t * mp.log(Q / mp.pi)

    def A(T):
        sig = mp.mpf(3)
        val = L(sig + 1j * T)
        ukupno = mp.arg(val)                      # |L(3+iT)-1| < 0.21: glavna grana je ispravna
        h = mp.mpf("0.05")
        while sig > mp.mpf("0.5"):
            novi = max(sig - h, mp.mpf("0.5"))
            nova = L(novi + 1j * T)
            d = mp.arg(nova / val)
            if abs(d) > 0.5 and h > mp.mpf("1e-4"):
                h /= 2
                continue
            ukupno += d
            sig, val = novi, nova
            h = min(h * 1.5, mp.mpf("0.05"))
        return ukupno

    return float((theta(b) - theta(a) + A(b) - A(a)) / mp.pi)


def spoji(folder, broj_delova, t_min, t_max, izlaz, proveri):
    z_list, peaks, carry, bilo = [], [], None, False
    for j in range(broj_delova):
        d = np.load(ime_dela(folder, j))
        ct, seg, head, tail = d["cross_t"], d["seg"], float(d["head"]), float(d["tail"])
        if len(ct) == 0:
            carry = head if carry is None else max(carry, head)
            continue
        if bilo:
            peaks.append(max(carry, head))
        peaks.extend(seg.tolist())
        z_list.append(ct)
        carry, bilo = tail, True
    z = np.concatenate(z_list)
    peaks = np.array(peaks)
    norm = np.array([np.median(peaks[max(0, i - 50):i + 51]) for i in range(len(peaks))])
    rel = peaks / norm
    print(f"\nspojeno: {len(z)} prolazaka kroz 0, t od {z[0]:.4f} do {z[-1]:.4f}")
    tacno = None
    if proveri:
        print("racunam TACAN broj nula preko argumenta...")
        v = tacan_broj(t_min, t_max)
        tacno = int(round(v))
        print(f"tacan broj nula L(s, chi_4) u ({t_min}, {t_max}]: {v:.4f} -> {tacno}")
        if abs(v - tacno) > 0.05:
            print("UPOZORENJE: rezultat nije blizu celog broja; granica je mozda preblizu nule. Promeni --t-max malo.")
        print("PROVERA PROSLA: broj prolazaka = broj nula." if tacno == len(z) else
              f"PROVERA NIJE PROSLA: razlika {tacno - len(z)} (verovatno tesan par ispod koraka mreze).")
    np.savez(izlaz, z=z, peaks=peaks, rel=rel, t_min=t_min, t_max=t_max, q=Q,
             tacan_broj=-1 if tacno is None else tacno)
    print(f"sacuvano: {izlaz}")


def main():
    ap = argparse.ArgumentParser(description="Sken nula L(s, chi_4) po delovima, otporan na prekid")
    ap.add_argument("--t-max", type=float, default=10000.0, help="gornja granica t (podrazumevano 10000)")
    ap.add_argument("--t-min", type=float, default=1.0, help="donja granica t (podrazumevano 1; prva nula je 6.0209)")
    ap.add_argument("--korak", type=float, default=0.02, help="korak mreze (podrazumevano 0.02)")
    ap.add_argument("--deo", type=float, default=50.0, help="sirina jednog dela u t (podrazumevano 50)")
    ap.add_argument("--folder", default="delovi_chi4", help="folder za delove")
    ap.add_argument("--radnika", type=int, default=max(1, (os.cpu_count() or 2) - 2), help="broj paralelnih procesa")
    ap.add_argument("--izlaz", default="dirichlet_delovi.npz", help="spojeni izlaz")
    ap.add_argument("--bez-provere", action="store_true", help="preskoci tacno brojanje nula na kraju")
    args = ap.parse_args()
    if not (0 < args.t_min < args.t_max) or args.korak <= 0 or args.deo <= args.korak:
        ap.error("neispravni argumenti")

    os.makedirs(args.folder, exist_ok=True)
    meta = os.path.join(args.folder, "parametri.txt")
    param = f"q={Q} t_min={args.t_min} t_max={args.t_max} korak={args.korak} deo={args.deo}"
    if os.path.exists(meta):
        stari = open(meta).read().strip()
        if stari != param:
            sys.exit(f"Folder {args.folder} sadrzi delove sa drugim parametrima:\n  {stari}\n"
                     f"Pokreni sa istim parametrima ili izaberi drugi --folder.")
    else:
        open(meta, "w").write(param)
    for f in glob.glob(os.path.join(args.folder, "*.tmp.npz")):
        os.remove(f)

    M = int(round(args.deo / args.korak))
    K_max = int(np.floor((args.t_max - args.t_min) / args.korak))
    broj_delova = int(np.ceil(K_max / M))
    gotovi = {j for j in range(broj_delova) if os.path.exists(ime_dela(args.folder, j))}
    # najskuplji (najvisi) delovi prvo, da paralelni rad bude ravnomerniji
    ostali = sorted([j for j in range(broj_delova) if j not in gotovi], reverse=True)
    print(f"delova ukupno: {broj_delova}, vec gotovih: {len(gotovi)}, preostalo: {len(ostali)}, radnika: {args.radnika}")

    t0 = time.time()
    if ostali:
        zadaci = [(j, args.t_min, args.korak, M, K_max, args.folder) for j in ostali]
        if args.radnika > 1:
            from multiprocessing import Pool
            with Pool(args.radnika) as pool:
                for n, (j, nc, a, b) in enumerate(pool.imap_unordered(racunaj_deo, zadaci), 1):
                    print(f"  deo {j:5d} (t {a:8.2f}-{b:8.2f}): {nc:4d} prolazaka   [{n}/{len(ostali)}, {(time.time()-t0)/60:.1f} min]", flush=True)
        else:
            for n, z in enumerate(zadaci, 1):
                j, nc, a, b = racunaj_deo(z)
                print(f"  deo {j:5d} (t {a:8.2f}-{b:8.2f}): {nc:4d} prolazaka   [{n}/{len(ostali)}]", flush=True)
    spoji(args.folder, broj_delova, args.t_min, args.t_min + K_max * args.korak, args.izlaz, not args.bez_provere)


if __name__ == "__main__":
    main()
