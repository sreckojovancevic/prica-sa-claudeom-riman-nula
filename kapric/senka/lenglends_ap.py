"""Lenglendsov rečnik na jednom primeru: isti niz brojeva a_p iz dva potpuno različita jezika.
Jezik 1 (prosti): a_p = p − broj rešenja jednačine y² + y = x³ − x² po modulu p.
Jezik 2 (talasi): koeficijent uz q^p u proizvodu q·Π(1−qⁿ)²(1−q¹¹ⁿ)².
Poklapanje za svaki prost je teorema (Ajhler 1954; opšte: Vajls i saradnici). Kod: Claude."""
N = 200
def ap_kriva(p):
    return p - sum(1 for x in range(p) for y in range(p) if (y*y + y - (x**3 - x*x)) % p == 0)
poly = [0]*N; poly[0] = 1
for n in range(1, N):
    for m in (n, 11*n):
        if m < N:
            for _ in range(2):
                poly = [poly[i] - (poly[i-m] if i >= m else 0) for i in range(N)]
talas = [0] + poly[:N-1]
prosti = [p for p in range(2, N) if all(p % d for d in range(2, int(p**.5)+1))]
print(" p   rešenja  talas")
for p in prosti:
    if p == 11: continue      # 11 je „loš“ prost (konduktor krive), tamo se definicija razlikuje
    a, b = ap_kriva(p), talas[p]
    print(f"{p:3d}  {a:6d}  {b:6d}  {'✓' if a == b else '✗'}")
