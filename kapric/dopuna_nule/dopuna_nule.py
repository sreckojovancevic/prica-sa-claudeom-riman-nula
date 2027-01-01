"""Dopuna nule (1. jan 2027). Provere uz kapric/dopuna_nule/README.md.
Pitanja Srećkova, kod Claude-ov. Pokretanje: python dopuna_nule.py
"""
import mpmath as mp
from itertools import product
from math import gcd, isqrt

mp.mp.dps = 30

def eta(s):
    return mp.altzeta(s)  # Dirihleova eta: 1 - 1/2^s + 1/3^s - ...

print("1. Zbir i proizvod (Ojler), s = 2")
zbir = mp.nsum(lambda n: 1 / n**2, [1, mp.inf])
pros = [p for p in range(2, 20000) if all(p % q for q in range(2, isqrt(p) + 1))]
proizvod = mp.fprod(1 / (1 - mp.mpf(p)**-2) for p in pros)
print(f"   zbir 1/n^2            = {mp.nstr(zbir, 15)}")
print(f"   proizvod po p < 20000 = {mp.nstr(proizvod, 15)}   (razlika od odsecanja)")
print(f"   pi^2/6                = {mp.nstr(mp.pi**2 / 6, 15)}")

print("\n2. Eta na realnom delu trake je pozitivna (nema nula za 0 < s < 1)")
vr = [eta(mp.mpf(k) / 100) for k in range(1, 100)]
print(f"   min eta(s), s = 0.01..0.99: {mp.nstr(min(vr), 8)}  > 0: {min(vr) > 0}")

print("\n3. Prva nula: poništavanje faza")
rho = mp.zetazero(1)
print(f"   rho_1 = {mp.nstr(rho, 15)}")
print(f"   |eta(rho_1)|  = {mp.nstr(abs(eta(rho)), 3)}")
print(f"   |zeta(rho_1)| = {mp.nstr(abs(mp.zeta(rho)), 3)}")
print(f"   imenilac 1 - 2^(1-s) u rho_1: {mp.nstr(1 - 2**(1 - rho), 8)} (nije nula)")

print("\n4. Kutija mod n: delitelji nule i nilpotenti, n = 2..36")
def ima_kvadrat(n):
    return any(n % (d * d) == 0 for d in range(2, isqrt(n) + 1))
def je_prost(n):
    return n > 1 and all(n % q for q in range(2, isqrt(n) + 1))
sve_ok = True
for n in range(2, 37):
    delitelji = sorted({a for a in range(1, n) for b in range(1, n) if a * b % n == 0})
    nilp = [a for a in range(1, n) if any(pow(a, k, n) == 0 for k in range(1, n + 1))]
    ok = (bool(delitelji) == (not je_prost(n))) and (bool(nilp) == ima_kvadrat(n))
    sve_ok &= ok
    if n in (4, 5, 6, 7, 8, 9, 10, 12):
        print(f"   n={n:2d}: delitelji nule {delitelji or '-'}; nilpotenti {nilp or '-'}")
print(f"   pravilo (delitelji akko složen, nilpotenti akko kvadratni činilac): {'važi' if sve_ok else 'PALO'}")

print("\n5. Množenje sa a mod 6: premeštanje ili spajanje")
for a in (5, 2):
    slika = [a * x % 6 for x in range(6)]
    print(f"   a={a}: {list(range(6))} -> {slika}  "
          f"{'premeštanje (gcd=1)' if gcd(a, 6) == 1 else 'spaja, gubi razliku'}")

print("\n6. Kocka stranice 2, centar u 0")
temena = list(product((-1, 1), repeat=3))
zbir = tuple(sum(t[i] for t in temena) for i in range(3))
print(f"   zbir vektora do 8 temena = {zbir}")
print(f"   prostorna dijagonala = {mp.nstr(2 * mp.sqrt(3), 10)}, "
      f"R opisane = {mp.nstr(mp.sqrt(3), 10)} (pola dijagonale), r upisane = 1")
