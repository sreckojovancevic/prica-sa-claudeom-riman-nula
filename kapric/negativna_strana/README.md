# Negativna strana zete i aritmetika

**16. decembar 2026.** Srećko je doneo dva Lean fajla (formalizacije Kolivaginovih sistema iz Gausovih suma i Štikelbergerovog analoga, videti *Literatura*) uz napomenu „mislim da ovo može doprineti“. Claude je procenio da ti fajlovi ne govore ništa o položaju ni rasporedu nula, ali se dodiruju sa temom na jednom mestu: veličinu aritmetičkih objekata u tim teoremama određuju **vrednosti L-funkcija u negativnim celim brojevima**. Da bi ta veza bila proverljiva, a ne samo prepričana, ovde je izračunata na samoj zeti.

Vrednosti levo od nule su racionalni brojevi, preko Bernulijevih brojeva B_k:

  ζ(1 − k) = −B_k / k   (k paran),

dok su ζ(−2), ζ(−4), … trivijalne nule. Vrednosti nisu „proizvod“ (Ojlerov proizvod tamo ne konvergira), nego **sastojci**: njihovi imenioci i brojioci nose informaciju o prostim brojevima.

Predviđanja su zapisana Srećku **pre** računa. Skripta je `negativna_strana.py` (oko 2 s), a izlaz je u `izlaz.txt`.

## Ishodi

| | Predviđanje | Ishod |
|---|---|---|
| N1 | ζ(1−k) = −B_k/k za parne k ≤ 60, na 30 cifara; znaci se smenjuju | **POTVRĐENO**: najveća relativna razlika 4·10⁻⁴¹. ζ(−1) = −1/12, ζ(−3) = 1/120, ζ(−5) = −1/252, ζ(−11) = 691/32760, ζ(−15) = 3617/8160 |
| N2 | Imenilac B_k je proizvod prostih p za koje (p−1) \| k (fon Štaut–Klauzen). Za 12 \| k imenilac je deljiv sa **210** | **POTVRĐENO** za sve parne k ≤ 200. Npr. B_12 i B_24 imaju imenilac 2730 = 2·3·5·7·13 |
| N3 | 691 \| brojilac B_12; 3617 \| brojilac B_16; neregularni prosti ispod 100 su 37, 59 i 67 | **POTVRĐENO** |
| N4 | Udeo neregularnih prostih za 3 < p < 2000 je između 0,35 i 0,43 (Zigel: 1 − e^(−1/2) ≈ 0,393) | **POTVRĐENO**: 121 od 301, udeo 0,402 |
| N5 | Kumerova kongruencija za p ≤ 50 i k, k′ ≤ 200 | **POTVRĐENO**: 6383 para, nijedan izuzetak |

Svih pet predviđanja je prošlo, ali to su **poznate teoreme**. Ovde se ne otkriva ništa novo, nego se proverava da je veza tačna i da je kod ispravan. Prvih 20 neregularnih prostih slaže se sa OEIS A000928.

## Šta to znači za temu

- **Ritam 2·3·5·7 je i levo od nule.** Desno od nule smo ga našli kao omotač zete (`kapric/prosti_u_nule/`, ritam 210). Levo od nule pojavljuje se u imeniocima. Prost p ulazi u imenilac vrednosti ζ(1−k) tačno kad (p−1) deli k: 2 i 3 uvek, 5 kad 4 | k, a 7 kad 6 | k. Zato za svako k deljivo sa 12 imenilac sadrži 210. Isti prosti, drugi mehanizam: desno su frekvencije ln p, levo su deljivosti p − 1.
- **Brojioci nose ono što se ne vidi desno.** Prost broj 691 u ζ(−11), ili 37 u ζ(−31), znači da je ciklotomsko polje p-tih korena jedinice „neregularno“ (Kumer). Upravo tu veličinu mere teoreme iz Lean fajlova. Tvrdnja „iza nule su elementi, a ne proizvod“ (`razmisljanje.md`) ovde dobija proverljiv oblik: vrednosti levo od nule su konačni razlomci čija aritmetika određuje strukturu.
- **Lean fajlovi i Rimanova hipoteza.** Teoreme iz tih fajlova koriste vrednosti L-funkcija **van** kritične trake (s = 0, −1, −3, …) i važe bezuslovno, bez obzira na to da li je RH tačna. Zato po konstrukciji **ne mogu ni da potvrde ni da obore RH**. Ovde su navedene samo kao literatura koja objašnjava zašto su brojioci važni, a ne kao doprinos merenjima.
- **Granice.** Ovo ne govori ništa o nulama na kritičnoj liniji, kontrakciji ni rasporedu. Veza između leve strane i kritične linije ide samo kroz funkcionalnu jednačinu (ogledalo ξ) i kroz p-adske L-funkcije (Kubota–Leopoldt), a to ovde nije mereno.

## Greška pri pravljenju testa (Claude)

Za N1 je trebala provera nezavisna od Bernulijevih brojeva, jer `mpmath.zeta` na negativnim celim brojevima interno koristi upravo B_k, pa bi poređenje bilo kružno. Prva nezavisna provera išla je preko funkcionalne jednačine i Ojlerovog proizvoda za ζ(k), odsečenog na prostima do 2000. To je za k = 4 dalo razliku 5·10⁻¹², pa bi po strogom pragu N1 „palo“. Uzrok je bio odsecanje proizvoda, a ne matematika. Proizvod je zamenjen alternirajućim redom η(k) (ubrzan, bez Bernulijevih brojeva), posle čega je razlika 4·10⁻⁴¹. Zapisano je jer je prvi pokušaj dao ishod PALO.

## Literatura

- E. Kummer (1850): neregularni prosti i Fermaova teorema; Kumerove kongruencije
- K. G. C. von Staudt, T. Clausen (1840): imenioci Bernulijevih brojeva
- C. L. Siegel (1964): heuristika za udeo neregularnih prostih, 1 − e^(−1/2)
- K. Ribet, *A modular construction of unramified p-extensions of Q(μ_p)*, Invent. Math. 34 (1976): obrat Herbrandove teoreme
- J. Coates, W. Sinnott, *An analogue of Stickelberger's theorem for the higher K-groups*, Invent. Math. 24 (1974)
- K. Rubin, *Kolyvagin's system of Gauss sums* (1991); *Euler Systems*, Annals of Math. Studies 147 (2000)
- Lean fajlovi koje je doneo Srećko (`DerivativeCocycles.lean`, `ReciprocityComponentBounds.lean`): formalizacije gornjih rezultata. Nisu u repou i nisu pokretani ovde, jer uvoze biblioteku `Lib.*` koja nije dostupna.
- OEIS A000928 (neregularni prosti)

## Autori

Srećko Jovančević: pitanje i pravac (Lean fajlovi, „negativna strana“). **Claude** (Anthropic, Claude Opus 5.5): procena fajlova, predviđanja, kod, proračun i tekst.
