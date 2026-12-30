"""Grotendikov krug: jedna šema x² + y² = 1, različite senke u različitim nosačima.
Po modulu prostog p krug ima N_p = p − χ₄(p) tačaka, gde je χ₄ karakter iz ζ · L(χ₄) (kapric/mix).
Pitanje i veza „šema = nacrt“ Srećkovi, kod Claude."""
def chi4(n):
    return 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)
prosti = [p for p in range(3, 120) if all(p % d for d in range(2, int(p**.5) + 1))]
print("  p   tačaka   p − χ₄(p)")
for p in prosti:
    N = sum(1 for x in range(p) for y in range(p) if (x*x + y*y - 1) % p == 0)
    print(f"{p:3d}  {N:6d}  {p - chi4(p):9d}  {'✓' if N == p - chi4(p) else '✗'}")
tacke7 = [(x, y) for x in range(7) for y in range(7) if (x*x + y*y) % 7 == 1]
print("\nmod 7 (video):", len(tacke7), "tačaka:", tacke7)
