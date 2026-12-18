#!/usr/bin/env python3
"""Težina broja: provera svih brojeva iz README.md (CODATA 2022).

Pokretanje:  python3 provera.py
"""
import math

# CODATA 2022
m_e = 9.1093837139e-31        # kg
r_e = 2.8179403205e-15        # m
hbar = 1.054571817e-34        # J s
c = 299792458.0               # m/s
G = 6.67430e-11               # m^3 kg^-1 s^-2
k_B = 1.380649e-23            # J/K
ln2 = math.log(2)

print("1. Kodiranje jedne decimalne cifre")
print(f"   ceil(log2 10) = {math.ceil(math.log2(10))} bita (dužina koda), 2^4 = {2**4} kombinacija")
print(f"   log2 10 = {math.log2(10):.4f} bita (količina informacije)")
for opis, n in (("jedna od 10 cifara", 10), ("jedan od brojeva 1-100", 100), ("ishod kocke", 6)):
    print(f"   broj 7 kao {opis}: {math.log2(n):.2f} bita")

print("\n2. Masa i Landauer")
print(f"   4 m_e = {4 * m_e:.10e} kg")
T = 300.0
print(f"   k_B T ln2 na {T:.0f} K = {k_B * T * ln2:.3e} J po bitu; za 4 bita {4 * k_B * T * ln2:.3e} J")
print(f"   maseni ekvivalent 4 k_B T ln2 / c^2 = {4 * k_B * T * ln2 / c**2:.3e} kg")

print("\n3. Klasični radijus elektrona (geometrijska vežba)")
V = 4 / 3 * math.pi * r_e**3
print(f"   V*_e = {V:.3e} m^3, 4 V*_e = {4 * V:.3e} m^3 = {4 * V * 1e6:.3e} cm^3")
print(f"   1 cm^3 / (4 V*_e) = {1e-6 / (4 * V):.3e}  (oko {1e-6 / (4 * V) * 4:.1e} bita)")

print("\n4. Gornje granice za 1 cm^3 (bez modela nosača)")
R = (3e-6 / (4 * math.pi)) ** (1 / 3)          # sfera zapremine 1 cm^3
A = 4 * math.pi * R**2
lp2 = hbar * G / c**3
print(f"   poluprečnik sfere zapremine 1 cm^3: R = {R * 100:.3f} cm")
print(f"   holografska granica A/(4 l_P^2 ln2) = {A / (4 * lp2) / ln2:.2e} bita")
E = 1e-3 * c**2
print(f"   Bekenstein, 1 g mase-energije: 2 pi R E/(hbar c ln2) = {2 * math.pi * R * E / (hbar * c) / ln2:.2e} bita")
M_bh = R * c**2 / (2 * G)
print(f"   masa crne rupe Švarcšildovog poluprečnika R: {M_bh:.2e} kg (oko {M_bh / 5.972e24:.1f} Zemljinih masa)")
