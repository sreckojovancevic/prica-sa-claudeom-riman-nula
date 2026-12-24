"""
nestookoPi_zeta: da li se decimale broja pi "poklapaju" sa nulama Rimanove zeta funkcije?

Pitanje Srećkovo; kod Claude. Tri provere:

1. Pravo poklapanje (matematika): pi stoji u samoj zeta funkciji,
   zeta(2) = pi^2/6, zeta(4) = pi^4/90. Računa se i proverava.
2. Cifra po cifra: decimale visina nula (14.134725..., 21.022039..., ...)
   upoređene sa decimalama pi na istim mestima. Očekivano za slučaj: 10 % poklapanja.
3. Ritam: razmaci između nula zete prema razmacima između pikova u pi
   (mesta gde se cifra ponovi bar 3 puta, kao u nestookoPi.py).
   Nule zete se "odbijaju" (GUE, Montgomery-Odlyzko): mali razmaci su retki.
   Slučajni niz (Poisson) nema odbijanje: mali razmaci su česti.

Potrebno: pip install mpmath python-flint
Pokretanje: python nestookoPi_zeta.py            (5000 nula, 100 000 decimala)
"""
import math
import sys

import mpmath

BROJ_NULA = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
DECIMALA = 100_000


def pi_decimale(n):
    mpmath.mp.dps = n + 20
    s = mpmath.nstr(mpmath.pi, n + 10, strip_zeros=False).replace(".", "")
    mpmath.mp.dps = 15
    return s[1 : n + 1]


def nule(n):
    try:  # brzo: python-flint (pip install python-flint), ~15 s za 5000 nula
        import flint
        return [float(z.imag.mid()) for z in flint.acb.zeta_zeros(1, n)]
    except ImportError:  # sporo: mpmath, ~0,2 s po nuli
        print("   (nema python-flint, računam preko mpmath; sporije)")
        mpmath.mp.dps = 15
        return [float(mpmath.zetazero(k).imag) for k in range(1, n + 1)]


def razvij(t):
    """Glatki broj nula do visine t (Riman-fon Mangolt): razmak 1 u proseku."""
    return t / (2 * math.pi) * math.log(t / (2 * math.pi * math.e)) + 7 / 8


def razmaci_pikova(cifre):
    """Normalizovani razmaci između početaka nizova od bar 3 iste cifre."""
    pikovi = []
    i = 0
    while i < len(cifre):
        j = i
        while j < len(cifre) and cifre[j] == cifre[i]:
            j += 1
        if j - i >= 3:
            pikovi.append(i)
        i = j
    r = [b - a for a, b in zip(pikovi, pikovi[1:])]
    sr = sum(r) / len(r)
    return [x / sr for x in r]


def udeo_malih(razmaci, prag=0.25):
    return sum(1 for s in razmaci if s < prag) / len(razmaci)


def main():
    print("1) Pravo poklapanje: pi je u samoj zeta funkciji")
    mpmath.mp.dps = 20
    print(f"   zeta(2) = {mpmath.zeta(2)}   pi^2/6  = {mpmath.pi**2 / 6}")
    print(f"   zeta(4) = {mpmath.zeta(4)}   pi^4/90 = {mpmath.pi**4 / 90}")
    print("   (Ojler, 1734; i funkcionalna jednačina zete sadrži pi^(-s/2))\n")

    print(f"Računam {BROJ_NULA} nula zete i {DECIMALA} decimala pi...")
    g = nule(BROJ_NULA)
    pi = pi_decimale(DECIMALA)

    print("\n2) Cifra po cifra: decimale visine nule prema decimalama pi")
    ukupno = pogodaka = 0
    poz = 0
    for t in g:
        dec = f"{t:.6f}".split(".")[1]  # 6 decimala svake nule
        for c in dec:
            ukupno += 1
            pogodaka += c == pi[poz]
            poz += 1
    print(f"   upoređeno {ukupno} cifara, poklapanja {pogodaka} = {100 * pogodaka / ukupno:.2f} %"
          f"   (slučaj: 10 %)\n")

    print("3) Ritam: normalizovani razmaci (prosek 1)")
    u = [razvij(t) for t in g]
    rz = [b - a for a, b in zip(u, u[1:])]

    rp = razmaci_pikova(pi)
    import random
    random.seed(1)
    kontrola = [razmaci_pikova("".join(random.choice("0123456789") for _ in range(DECIMALA)))
                for _ in range(5)]

    # teorija: GUE (Wignerova pretpostavka beta=2) i Poisson (exp)
    gue = mpmath.quad(lambda s: 32 / math.pi**2 * s * s * math.exp(-4 * s * s / math.pi), [0, 0.25])
    poi = 1 - math.exp(-0.25)
    print(f"   udeo razmaka manjih od 0,25:")
    print(f"     nule zete ({len(rz)} razmaka):   {100 * udeo_malih(rz):6.2f} %   (GUE teorija ~ {100 * float(gue):.2f} %)")
    print(f"     pikovi u pi ({len(rp)} razmaka): {100 * udeo_malih(rp):6.2f} %   (Poisson teorija ~ {100 * poi:.2f} %)")
    print("     kontrola, slučajne cifre (5 nizova): "
          + ", ".join(f"{100 * udeo_malih(k):.1f} %" for k in kontrola))
    var_z = sum((x - 1) ** 2 for x in rz) / len(rz)
    var_p = sum((x - 1) ** 2 for x in rp) / len(rp)
    print(f"   rasipanje razmaka (varijansa): zeta {var_z:.3f} (GUE ~0.18), pi {var_p:.3f} (Poisson 1)\n")

    print("Zaključak: pi je u zeta funkciji kao pravilo (zeta(2) = pi^2/6),")
    print("ali decimale pi i nule zete nemaju isti ritam: nule se odbijaju (GUE),")
    print("a ponavljanja u pi padaju nasumično (Poisson). Cifre se poklapaju koliko i slučajno.")


if __name__ == "__main__":
    main()
