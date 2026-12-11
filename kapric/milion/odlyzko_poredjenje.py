"""Nezavisna provera: nase nule (scan_delovi.py) naspram Odlizkove tabele (zeros6: prvih 2001052 nula,
tacnost 4e-9; www-users.cse.umn.edu/~odlyzko/zeta_tables). Odlizkove nule su izracunate potpuno drugim
programom, pa poklapanje proverava nas metod, a ne samo ponovljivost.

1. Broj nula do t_max i polozaj svake nule (najveca i tipicna razlika).
2. Upisuje Odlizkove nule (do t_max) u odlyzko_milion.npz, u istom formatu (kljuc z),
   da se p2_analiza.py moze pokrenuti i nad njima:  python p2_analiza.py --ulaz odlyzko_milion.npz"""
import argparse
import numpy as np

ap = argparse.ArgumentParser(description="Poredjenje nasih nula sa Odlizkovom tabelom")
ap.add_argument("--nase", default="scan_milion.npz", help="izlaz scan_delovi.py")
ap.add_argument("--odlyzko", default="zeros6", help="Odlizkova tabela (tekst, jedna nula po redu)")
ap.add_argument("--izlaz", default="odlyzko_milion.npz")
args = ap.parse_args()

nase = np.load(args.nase)
z = nase["z"]
t_min, t_max = float(nase["t_min"]), float(nase["t_max"])
o_sve = np.loadtxt(args.odlyzko)
o = o_sve[(o_sve > t_min) & (o_sve <= t_max)]
print(f"Odlizko: {len(o_sve)} nula u tabeli, u opsegu ({t_min:.0f}, {t_max:.0f}]: {len(o)}")
print(f"nase:    {len(z)} nula")
if len(o) != len(z):
    print("BROJ SE NE POKLAPA - pozicije se ne mogu porediti jedna-na-jednu")
else:
    d = z - o
    print("broj se POKLAPA")
    print(f"razlika polozaja: najveca |d| = {np.abs(d).max():.3e}, medijana |d| = {np.median(np.abs(d)):.3e}, "
          f"srednja d = {d.mean():+.3e}")
    i = np.argmax(np.abs(d))
    print(f"najveca razlika kod nule br. {i+1}: nase {z[i]:.9f}, Odlizko {o[i]:.9f}")
    for prag in (1e-3, 1e-4, 1e-5, 1e-6):
        print(f"   nula sa |d| > {prag:g}: {int(np.sum(np.abs(d) > prag))}")
    # uticaj na razmake (ono sto K meri)
    ds = np.diff(z) - np.diff(o)
    print(f"razlika razmaka: najveca {np.abs(ds).max():.3e}  (prosecan razmak na vrhu ~0.55)")
np.savez(args.izlaz, z=o, t_min=t_min, t_max=t_max)
print(f"sacuvano: {args.izlaz}  ->  python p2_analiza.py --ulaz {args.izlaz} --izlaz p2_odlyzko.png")
