"""Test: može li se svaki atom „svesti na ln 2“ i upariti sa prostim brojem?
Vodonik = ln 2 (baza), pa za atom sa energijom jonizacije E: ln p = (E/E_H)·ln 2, p = 2^(E/E_H).
Pitanje Srećkovo, kod Claude. Energije prve jonizacije u eV (NIST)."""
import math
E = {"H": 13.598, "He": 24.587, "Li": 5.392, "C": 11.260, "N": 14.534, "O": 13.618,
     "Ne": 21.565, "Na": 5.139, "Fe": 7.902, "Cs": 3.894, "U": 6.194}
print("atom   E (eV)   E/E_H    p = 2^(E/E_H)")
for k, v in E.items():
    r = v / E["H"]
    print(f"{k:4s} {v:8.3f}  {r:7.4f}   {2**r:8.4f}")
print(f"\nNe: log2(3) = {math.log2(3):.5f}, odnos = {E['Ne']/E['H']:.5f}  (razlika {abs(E['Ne']/E['H']-math.log2(3))/math.log2(3)*100:.2f} %)")
from fractions import Fraction as F
print("Vodonik, odnosi linija (racionalni): Lajman α / Balmer α =", (1 - F(1,4)) / (F(1,4) - F(1,9)))
print("Prosti, odnos frekvencija (iracionalan): ln 3 / ln 2 =", math.log(3)/math.log(2))
print("Mozli (rendgenska Kα, Fe, Z = 26): odnos prema H = (Z−1)² = 625 → p = 2^625 ≈ 10^%d" % (625*math.log10(2)))
