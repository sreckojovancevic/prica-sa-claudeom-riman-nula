"""
nestookoPi: decimale broja pi razvijene duž ispravljene kružnice,
sa pikom na svakom mestu gde se cifra ponavlja (000, 999999...).

Funkcije rectified_peak_signal i gaussian_peak_envelope su Srećkove (donete gotove).
main(): Claude. Računa decimale pi bez spoljnih biblioteka (Machinova formula),
pa iste pikove broji i na slučajnom nizu iste dužine, kao kontrolu.

Pokretanje:  python nestookoPi.py            (100 000 decimala)
             python nestookoPi.py 300000     (više decimala, sporije)
"""
import math
import random
import sys


def rectified_peak_signal(
    digits: str,
    M: float,
    min_run: int = 3,
    gamma: float = 2.0,
    digit_weight: bool = False,
) -> list[tuple[float, int, str, float]]:
    """
    Vraća listu (m, run_len, block_sample, peak_value) za ispravljenu pravu [0, M].
    - digits: string decimala pi (bez tacke/zareza)
    - M: ukupna duzina ispravljene kruznice (npr. 2 * r * pi)
    - min_run: prag ponavljanja (3 za 000..999, 6 za Fajnmanovu tacku)
    - gamma: ostrina pikova
    - digit_weight: opcioni vizuelni ponder (1.0..1.9), van matematike pi
    """
    n = len(digits)
    if n == 0:
        return []

    # 1. Run-length encoding duz niza
    runs: list[tuple[int, int, str]] = []  # (start_idx, length, digit)
    start = 0
    for i in range(1, n + 1):
        if i == n or digits[i] != digits[start]:
            runs.append((start, i - start, digits[start]))
            start = i

    # 2. Pretvaranje u pikove na osi m
    peaks: list[tuple[float, int, str, float]] = []
    denom = max(n - 1, 1)
    for idx, length, ch in runs:
        if length >= min_run:
            m = (idx / denom) * M
            w = (1.0 + 0.1 * int(ch)) if digit_weight else 1.0
            val = w * ((length - min_run + 1) ** gamma)
            peaks.append((m, length, ch * length, val))

    return peaks


def gaussian_peak_envelope(
    m_grid: list[float],
    peaks: list[tuple[float, int, str, float]],
    sigma: float,
) -> list[float]:
    """Opcioni glatki omotac pikova za plotovanje na osi m."""
    inv_2s2 = 1.0 / (2.0 * sigma * sigma)
    out = [0.0] * len(m_grid)
    for m_peak, _, _, val in peaks:
        for j, m in enumerate(m_grid):
            d = m - m_peak
            out[j] += val * math.exp(-(d * d) * inv_2s2)
    return out


# ---------------------------------------------------------------- Claude: pokretanje

def _arctan_inv(x: int, one: int) -> int:
    """arctan(1/x) * one, celobrojno (Tejlorov red)."""
    power = one // x
    total = power
    x2 = x * x
    k = 1
    sign = -1
    while power:
        power //= x2
        total += sign * (power // (2 * k + 1))
        sign = -sign
        k += 1
    return total


def pi_decimale(n: int) -> str:
    """Prvih n decimala broja pi (posle '3.'), Machin: pi = 16 atan(1/5) - 4 atan(1/239)."""
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)  # Python 3.11+: dozvoli dugačke brojeve
    guard = 10
    one = 10 ** (n + guard)
    pi = 4 * (4 * _arctan_inv(5, one) - _arctan_inv(239, one))
    return str(pi)[1 : n + 1]


def broj_po_duzini(peaks) -> dict[int, int]:
    d: dict[int, int] = {}
    for _, length, _, _ in peaks:
        d[length] = d.get(length, 0) + 1
    return dict(sorted(d.items()))


def main() -> None:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 100_000
    r = 1.0
    M = 2 * r * math.pi

    print(f"Računam {n} decimala broja pi...")
    pi_cifre = pi_decimale(n)
    print("Početak:", pi_cifre[:50], "...")

    random.seed(1)
    slucajne = "".join(random.choice("0123456789") for _ in range(n))

    for ime, cifre in (("pi", pi_cifre), ("slučajne", slucajne)):
        pikovi = rectified_peak_signal(cifre, M, min_run=3)
        print(f"\n[{ime}] pikova (niz >= 3): {len(pikovi)}")
        print("  po dužini niza:", broj_po_duzini(pikovi))
        dugi = [p for p in pikovi if p[1] >= 6]
        for m, length, blok, _ in dugi[:10]:
            idx = round(m / M * (n - 1)) + 1
            print(f"  niz >= 6: {blok} na decimali {idx}, m = {m:.6f}")

    # Očekivano za slučajne cifre: niz od tačno L istih počinje sa verovatnoćom
    # ~ 0.9 * 0.1**(L-1) * 0.9 (granice), približno.
    print("\nOčekivano (slučajne cifre, približno):")
    for L in range(3, 8):
        print(f"  dužina {L}: ~{n * 0.81 * 0.1 ** (L - 1):.1f}")

    print("\nFajnmanova tačka: šest devetki počinje na 762. decimali.")
    print("Ako se pi i slučajne cifre ne razlikuju, pikovi su statistika, a ne struktura pi.")


if __name__ == "__main__":
    main()
