# P2: unapred zapisano predviđanje (23. novembar 2026)

*Zapisano pre rezultata uzorka od oko 10⁶ nula. Srećko Jovančević i Claude (Anthropic, Claude Opus 5.5).*

**Pitanje (P2):** da li kontrakcija K = Var(razmaci nula) / Var(GUE) slabi, odnosno raste ka 1, sa visinom t?

**Polazni podaci (t do 25000):** 1 − K = 0,145 oko t ≈ 3400 i 0,109 oko t ≈ 23000. Odnos 0,75 slaže se sa 1/ln(t/2π) (0,77), a ne sa 1/ln²(t/2π) (0,59).

| hipoteza | formula (L = ln(t/2π)) | predviđen K na t ≈ 6·10⁵ |
|---|---|---|
| **H0** ne slabi | K ≈ 0,89 | ≈ 0,89 |
| **H1** slabi kao 1/L | 1 − K = 0,109 · (8,21 / L) | ≈ 0,92 |
| **H2** slabi kao 1/L² | 1 − K = 0,109 · (8,21 / L)² | ≈ 0,94 |

- Šum za K na tom uzorku: reda ±0,01.
- Ako K ≈ 1, padaju sve tri hipoteze.
- **Ograda:** H1 i H2 su iz samo dve tačke. Za gornju granicu različitu od t ≈ 6·10⁵ vrednosti se računaju istom formulom.
- **Kontrola:** broj prolazaka kroz 0 = N(T), pre bilo kakve analize.
