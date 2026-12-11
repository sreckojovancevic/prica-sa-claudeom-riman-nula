# kapric/milion — računi otporni na prekid i test P2

*Srećko Jovančević i Claude (Anthropic, Claude Opus 5.5), 10. decembar 2026.*

## Zašto ovaj folder

Račun „za milion nula“ pokrenut je Qwen-ovom skriptom `../dirichlet_scan.py`. Trajao je više od dve nedelje, pa ga je prekinuo nestanak struje. Provera posle toga je pokazala:

- skripta ništa ne upisuje do samog kraja, pa je prekid odneo sve;
- jedno računanje Z u njoj traje 46 ms na t = 1000, 294 ms na t = 10⁴ i 2426 ms na t = 10⁵, pa bi za oko 10⁶ nula L(s, χ₄) račun trajao **reda veličine godina**, ne nedelja;
- `dirichlet_scan.npz` u `../` je stari rezultat od 22. novembra (867 nula do t = 1000), a ne izlaz dugog računa;
- tabela predviđanja za P2 (23. nov.) odnosi se na **Rimanovu zetu**, ne na Dirihleovu funkciju.

## Sadržaj

| fajl | šta radi |
|---|---|
| `scan_delovi.py` | sken Z(t) Rimanove zete **po delovima**: svaki deo se odmah upisuje na disk (atomski), ponovno pokretanje nastavlja od prvog nedostajućeg dela, delovi se računaju paralelno, a na kraju se nule **tačno prebroje** preko argumenta |
| (opcija `--brzo` u `scan_delovi.py`) | brže računanje Z na ravnomernoj mreži, 30–60× za t ≥ 10⁸, ista tačnost |
| `dirichlet_delovi.py` | isto za L(s, χ₄), uz ispravke Qwen-ove skripte (vidi ispod) |
| `p2_analiza.py` | test P2 na izlazu `scan_delovi.py` |
| `bblm.py` | poređenje izmerenog K sa teorijom Bogomolny–Bohigas–Leboeuf–Monastra (bez slobodnih parametara) |
| `visoki_prozor.py` | K na prozoru visoko gore (npr. oko t = 10⁸): 1/L naspram 1/L² |
| `kontrakcija.py`, `gue_tacno.py` | kopije iz `kod/`, dopunjene da čitaju novi format (ključ `z`) i, za Dirihlea, gustinu sa konduktorom q = 4 |
| `odlyzko_poredjenje.py` | poređenje naših nula sa Odlizkovom tabelom `zeros6` |
| `visoke_nule.py` | K na Odlizkovim tabelama `zeros3`, `zeros4` i `zeros5` (nule oko 10¹², 10²¹, 10²²) |
| `krutost.py` | krutost spektra Σ²(ℓ) i stvarni šum za K, izmeren iz samih nula |
| `r2_teorija.py` | puna dvotačkasta korelacija R2 nula na visini t (Bogomolny–Keating), i njen razvoj po 1/ρ |
| `r2_merenje.py` | izmerena R2 naspram GUE, razvoja i pune formule |
| `k_iz_r2.py` | K iz pune R2 uz pretpostavku determinantnog procesa (bez slobodnih parametara) |

**Podaci nisu u repozitorijumu.** Izlazi računa (`*.npz`) se ne čuvaju na GitHub-u: ponovo se dobijaju komandama ispod (milion nula za oko 5 min na 16 jezgara). Odlizkove tabele (`zeros6` je 36 MB) preuzimaju se sa izvora: www-users.cse.umn.edu/~odlyzko/zeta_tables.

Sve se pokreće iz ovog foldera:

```bash
python scan_delovi.py --t-max 600000 --radnika 16     # oko milion nula zete
python p2_analiza.py                                   # test P2
python dirichlet_delovi.py --t-max 10000 --radnika 16  # oko 12000 nula L(s, chi_4)
python kontrakcija.py --ulaz dirichlet_delovi.npz --t-min 10
# prozor od ~100000 nula oko t = 10^8 (test 1/L naspram 1/L^2):
python scan_delovi.py --t-min 100000000 --t-max 100038000 --korak 0.0035 --folder delovi_1e8 --izlaz scan_1e8.npz --radnika 16
python visoki_prozor.py --ulaz scan_1e8.npz
```

Prekid (struja, gašenje): **samo ponovo pokreni istu komandu.** Izgubi se najviše deo koji se tog trenutka računao.

## Kako je provereno da radi

- **Prekid i nastavak:** zeta do t = 100000 prekinuta je posle 10 s (91 od 100 delova na disku, nijedan polovičan). Nastavak je izračunao samo 9 preostalih, a rezultat je **bit-po-bit isti** kao bez prekida. Pokretanje sa drugim parametrima na istom folderu se odbija.
- **Poređenje sa starim računom:** do t = 25000 isti broj nula (29002) i isti položaji (razlika ≤ 4·10⁻¹⁰), kao i isti vrhovi.
- **Tačan broj nula:** N(b) − N(a) = [θ(b) − θ(a) + A(b) − A(a)] / π, gde je A(T) neprekidan argument funkcije duž horizontale od σ = 3 do ½ (Baklundov metod). Rezultat mora biti ceo broj i mora se poklopiti sa brojem prolazaka kroz 0. Poklopio se svuda: 6814 (t ≤ 7100), 29002 (t ≤ 25000), 138069 (t ≤ 10⁵), **999508 (t ≤ 6·10⁵)**. Za Dirihlea 203 (t ≤ 300).
- **Dirihle:** prve nule 6,0209, 10,2438, 12,9881, 16,3426… slažu se sa poznatim vrednostima. Položaji se od starog skena razlikuju najviše 0,00035 (linearna interpolacija na mreži, umesto preciznog traženja korena).

**Ograda:** račun je u običnom pokretnom zarezu (float64), a ne u intervalnoj aritmetici. Rezultat je pouzdan, ali nije rigorozan dokaz u smislu Plata i Tradžijana. Isto važi i za brojanje preko argumenta.

## Ispravke u `dirichlet_delovi.py` u odnosu na Qwen-ov `dirichlet_scan.py`

1. Fazni faktor za neparan karakter χ₄ je Im logΓ(¾ + it/2) + (t/2)·ln(4/π). Qwen je koristio Γ(¼ + it/2) i `mp.arg`, koji je uz to prekidan.
2. Čuvaju se **jedinstvene** nule. Qwen je čuvao parove (z₁, z₂), (z₂, z₃)…, pa je `flatten()` udvostručavao nule.
3. Čuvanje delova, paralelni rad i tačno brojanje nula.

## Rezultat: test P2 na 999508 nula zete (t do 600000)

Račun: `scan_delovi.py --t-max 600000`, oko 5 minuta na 2 jezgra. **Svih 999508 nula je na kritičnoj liniji**, a broj je potvrđen brojanjem preko argumenta.

Predviđanja zapisana 23. novembra, **pre ovog računa**, sa L = ln(t/2π):
- **H0:** kontrakcija ne slabi, K ≈ 0,891;
- **H1:** 1 − K = 0,109 · (8,21 / L);
- **H2:** 1 − K = 0,109 · (8,21 / L)².

Za t ≈ 6·10⁵: H0 0,89, H1 0,92, H2 0,94.

| t | n | L | **K** | ±3σ GUE | H0 | H1 | H2 |
|---|---|---|---|---|---|---|---|
| 1000–2000 | 869 | 5,49 | 0,839 | 0,139 | 0,891 | 0,837 | 0,756 |
| 2000–5000 | 3003 | 6,34 | 0,854 | 0,075 | 0,891 | 0,859 | 0,817 |
| 5000–10⁴ | 5622 | 7,09 | 0,870 | 0,055 | 0,891 | 0,874 | 0,854 |
| 10⁴–2·10⁴ | 12349 | 7,79 | 0,885 | 0,037 | 0,891 | 0,885 | 0,879 |
| 2·10⁴–5·10⁴ | 41028 | 8,64 | 0,895 | 0,020 | 0,891 | 0,896 | 0,901 |
| 5·10⁴–10⁵ | 74549 | 9,39 | 0,905 | 0,015 | 0,891 | 0,905 | 0,917 |
| 10⁵–2·10⁵ | 160131 | 10,09 | 0,913 | 0,010 | 0,891 | 0,911 | 0,928 |
| 2·10⁵–4·10⁵ | 342326 | 10,78 | 0,920 | 0,007 | 0,891 | 0,917 | 0,937 |
| 4·10⁵–6·10⁵ | 358982 | 11,29 | **0,924** | 0,007 | 0,891 | **0,921** | 0,942 |

Slaganje sa hipotezama (χ² preko 9 delova, šum iz GUE simulacije; za dobro slaganje očekuje se χ² oko 9):

| hipoteza | χ² | najveća razlika |
|---|---|---|
| H0 (ne slabi) | 416 | 0,052 → **odbačena** |
| **H1 (1/L)** | **4,1** | **0,005** → **u skladu sa podacima** |
| H2 (1/L²) | 147 | 0,083 → **odbačena** |

Slobodan fit: 1 − K = 1,26 · L^(−1,16 ± 0,14), što je u skladu sa eksponentom 1.

Grafik: `p2_rezultat.png`.

### Zaključak i ograde

- **P2 je potvrđen: kontrakcija slabi sa visinom**, i to po zakonu koji je zapisan unapred (H1, 1/L). Na najvišem delu K = 0,924, a predviđeno je 0,921. H0 i H2 su odbačene.
- **Najvažnija ograda:** konstante u H1 (0,109 i 8,21) uzete su iz merenja do t = 25000, a ti podaci su sadržani i u prvih pet redova tabele. **Pravi nezavisni test su samo delovi iznad t = 25000** (poslednja četiri reda: 0,905 / 0,913 / 0,920 / 0,924 naspram predviđenih 0,905 / 0,911 / 0,917 / 0,921). Oni su svi unutar ±3σ za H1, a H2 promašuje za više od 3σ u svakom od njih.
- **Opseg L je uzak** (od oko 5,5 do 11,3, manje od dvostruko). Razlika između 1/L i 1/L² je ovde jasna, ali tvrdnja o tačnom zakonu za mnogo veće visine zahteva veće visine.
- **Odnos prema teoriji nije proveren.** U literaturi (Bogomolni, Bohigas, Leboef, Monastra, 2006) korekcije konačne visine za raspodelu najbližih razmaka opisuju se preko „efektivne dimenzije“ koja raste sa L. Da li izmereni 1/L zakon za varijansu odgovara njihovoj formuli ili joj protivreči, **ovde nije provereno**. To je sledeći korak pre nego što se rezultat tumači kao išta više od merenja.
- Šum je meren na GUE nizovima. Ako su nule krutije od GUE, stvarni šum je manji, ali to ne menja zaključak.

## Dirihle χ₄: provera novog postupka

`dirichlet_delovi.py --t-max 1000`, pa `kontrakcija.py --ulaz chi4_1000.npz --t-min 10 --delovi 2`:

| | novi postupak | stari (22. nov.) |
|---|---|---|
| broj nula (t ≤ 1000) | 868, potvrđeno brojanjem preko argumenta | 867 (od t = 10, bez prve nule 6,0209) |
| K, ukupno | **0,685** | 0,684 |
| K, donja / gornja polovina | 0,650 / 0,720 | 0,650 / 0,719 |
| GUE šum 99 % | 0,890 – 1,127 → van šuma | 0,883 – 1,140 |

Novi postupak daje isti rezultat. Kontrakcija kod L(s, χ₄) i dalje stoji, a i ovde K raste sa visinom, kao kod zete.

**Za veće visine:** računanje je sporo (mpmath). Do t = 10⁴ (oko 12000 nula) potrebno je oko 85000 s procesorskog vremena, odnosno oko 1,5 h sa 16 paralelnih procesa. Milion nula L(s, χ₄) ovim metodom nije dostižan, za to bi trebala brza formula za L-funkcije (vrsta Riman–Zigelove formule za Dirihleove L-funkcije).

## Reprodukcija i nezavisne provere (10. decembar 2026)

### 1. Reprodukcija na drugom računaru

Srećko je pokrenuo `scan_delovi.py --t-max 600000` i `p2_analiza.py` na svom Windows računaru: **999508 nula, PROVERA PROSLA**, i **sve vrednosti K, χ² i fit identične** na svim ciframa. Rezultat ne zavisi od mašine ni okruženja. Ovo ipak nije provera metoda, jer je kod isti.

### 2. Nezavisna provera metoda: Odlizkova tabela (`odlyzko_poredjenje.py`)

Tabela `zeros6`: prvih 2001052 nula, tačnost 4·10⁻⁹ (A. Odlyzko, www-users.cse.umn.edu/~odlyzko/zeta_tables). Izračunata je potpuno drugim programom.

- **Broj nula do t = 600000: isti, 999508.**
- Položaji: medijana |razlike| **5·10⁻⁶**. Najveća razlika je 7,5·10⁻³, kod nule br. 3 (t ≈ 25), gde je brza Riman–Zigelova formula sa samo jednim korekcionim članom najnetačnija. Za t > 10³ medijana je ~10⁻⁵ ili manja. Ima 11 nula sa razlikom > 10⁻³ (linearna interpolacija na mreži 0,005 kod oštro zakrivljenog Z(t)).
- **P2 na Odlizkovim nulama** (`python p2_analiza.py --ulaz odlyzko_milion.npz`): K po delovima se razlikuje najviše u četvrtoj decimali (vrh 0,9239 naspram naših 0,9241). χ²: H0 412,5, **H1 3,8**, H2 149,4. Fit: p = 1,15 ± 0,14. Grafik: `p2_odlyzko.png`.

**Zaključak:** rezultat P2 ne zavisi od našeg koda za računanje nula.

### 3. Test daleko izvan našeg opsega: visoke nule (`visoke_nule.py`)

Odlizkove tabele `zeros3`, `zeros4` i `zeros5`, po 10⁴ nula oko nule broj 10¹², 10²¹ i 10²². **Predviđanja su zapisana u razgovoru 10. decembra u 14:31, pre preuzimanja tabela**, uz upozorenje da 10⁴ nula po tabeli verovatno nije dovoljno da se H1 i H2 razlikuju.

| tabela | L | **K** | ±1σ GUE | H1 | H2 | (K−H1)/σ | (K−H2)/σ |
|---|---|---|---|---|---|---|---|
| zeros3 (nula 10¹²) | 24,48 | **0,982** | 0,013 | 0,963 | 0,988 | +1,44 | −0,48 |
| zeros4 (nula 10²¹) | 44,58 | **0,997** | 0,016 | 0,980 | 0,996 | +1,09 | +0,07 |
| zeros5 (nula 10²²) | 46,83 | **0,977** | 0,015 | 0,981 | 0,997 | −0,26 | −1,32 |

Ukupno: χ²(H1) = 3,3, χ²(H2) = 2,0 (za 3 tabele se očekuje oko 3). Težinski prosek **K = 0,984 ± 0,008**, naspram H1 0,973 i H2 0,993.

**Zaključak, kako je unapred rečeno:**
- **Između H1 i H2 nema odluke.** Obe su u skladu sa podacima (razlika 1,4σ i 1,0σ). Podaci blago naginju ka bržem slabljenju od H1, ali to nije značajno.
- **H0 je ponovo odbačena, i to snažno:** K = 0,984 ± 0,008 je više od 11σ iznad 0,891. Kontrakcija na ogromnim visinama postoji, ako uopšte postoji, samo kao mali ostatak: 1 − K = 0,016 ± 0,008, oko 2σ od nule.
- Do t = 6·10⁵ (L ≤ 11,3) zakon 1/L se odlično slaže. Na L ≈ 25–47 podaci ne mogu da razluče 1/L od 1/L². **Da li je 1/L pravi asimptotski zakon ili samo dobar opis na umerenim visinama, ostaje otvoreno.** Za odluku bi trebalo mnogo više nula na velikim visinama, za šta Odlizkove tabele od 10⁴ nula nisu dovoljne.

### 4. Dirihle χ₄ do t = 10000 (11. decembar 2026)

`dirichlet_delovi.py --t-max 10000 --radnika 16` na Srećkovom računaru (preko noći): **12349 nula, sve potvrđene brojanjem preko argumenta.**

**Predviđanja zapisana pre merenja** (u razgovoru, 11. dec), izvedena iz dve stare tačke za χ₄ (K = 0,650 i 0,720 za t ≤ 1000), sa L = ln(4t/2π):
- H1χ (1 − K ~ 1/L): K ≈ 0,78 oko t = 5000 i 0,80 oko t = 9000;
- H2χ (1 − K ~ 1/L²): K ≈ 0,83 oko t = 5000 i 0,86 oko t = 9000.

| t | n | L | **K** | ±3σ GUE | H1χ | H2χ |
|---|---|---|---|---|---|---|
| 10–500 | 378 | 5,20 | 0,648 | 0,221 | 0,665 | 0,600 |
| 500–1000 | 489 | 6,18 | 0,716 | 0,194 | 0,718 | 0,717 |
| 1000–2000 | 1089 | 6,87 | 0,746 | 0,130 | 0,746 | 0,771 |
| 2000–3500 | 1780 | 7,47 | 0,788 | 0,102 | 0,767 | 0,806 |
| 3500–5000 | 1886 | 7,91 | 0,804 | 0,099 | 0,780 | 0,827 |
| 5000–7000 | 2623 | 8,25 | 0,807 | 0,084 | 0,789 | 0,841 |
| 7000–10000 | 4102 | 8,60 | **0,824** | 0,067 | 0,797 | 0,854 |

Ukupno K = 0,796, daleko van GUE šuma (±0,012 za 12347 razmaka).

χ² samo na nezavisnim delovima (t > 1000, 5 delova): **H1χ 2,8, H2χ 4,3**, obe u skladu sa podacima. Slobodan fit: 1 − K = 3,80 · L^(−1,43).

**Zaključak:**
- **Kontrakcija postoji i kod L(s, χ₄), i slabi sa visinom** (0,65 → 0,82), kao kod zete.
- **Između 1/L i 1/L² ovde nema odluke.** Podaci su između (eksponent 1,43), a šum je prevelik za 12000 nula.
- **Zapažanje, ne zaključak:** pri istoj gustini nula (L ≈ 8,6) zeta ima K ≈ 0,895, a χ₄ K ≈ 0,824. χ₄ je, dakle, stegnutija za oko 0,07, što je otprilike 3σ za taj deo. Ako je razlika stvarna, kontrakcija zavisi od funkcije (preko karaktera, odnosno aritmetike), a ne samo od gustine nula. To je u skladu sa teorijom da korekcije potiču od prostih brojeva, ali ovde nije posebno testirano.

Provera na Srećkovom računaru (`kontrakcija.py --ulaz dirichlet_delovi.npz --t-min 10`, 6 delova sa jednakim brojem nula): ukupno **K = 0,7957** (GUE šum 99 %: 0,974–1,032), po delovima 0,725 → 0,783 → 0,808 → 0,808 → 0,821 → 0,829, sve van šuma. **Trend rasta K sa visinom je statistički značajan: jednostrani p = 0,005**, Spirmanov ρ = 0,94. Za χ₄ je, dakle, potvrđeno da kontrakcija slabi sa visinom. Tačan zakon (1/L ili 1/L²) ostaje neodlučen.

### 5. Prozor od 100291 nula oko t = 10⁸: 1/L naspram 1/L² (11. decembar 2026)

Odlizkove tabele od 10⁴ nula nisu mogle da razluče H1 od H2 (odeljak 3). Zato je izračunat jedan veliki prozor na visini gde se predviđanja jasno razilaze.

**Predviđanja zapisana u razgovoru 11. dec, pre pokretanja skena** (iste konstante kao ranije, iz merenja do t = 25000), za t = 10⁸ i L = ln(t/2π) = 16,58:
- H1 (1 − K ~ 1/L): **K = 0,946**
- H2 (1 − K ~ 1/L²): **K = 0,973**
- očekivani šum oko ±0,004, pa razdvajanje od oko 6σ

**Račun** (Claude, u oblaku, 2 jezgra, 6 min): `scan_delovi.py --t-min 100000000 --t-max 100038000 --korak 0.0035`.
- Tačnost brze Riman–Zigelove formule na toj visini, u poređenju sa `mpmath.siegelz` u 7 tačaka: razlika ≤ 3,4·10⁻⁷.
- **100291 prolazak kroz nulu = 100291 nula po brojanju preko argumenta. PROVERA PROSLA.**

**Rezultat** (`python visoki_prozor.py --ulaz scan_1e8.npz`):

| | K | odstupanje |
|---|---|---|
| **izmereno** | **0,9535** | ±0,0043 (GUE šum), ±0,0016 (rasipanje po 10 podblokova) |
| H1 (1/L) | 0,9460 | +1,7σ |
| H2 (1/L²) | 0,9733 | **−4,6σ** |
| H0 (bez trenda, 0,891) | | +14,4σ |
| GUE (K = 1) | | −10,8σ |

K po podblokovima od po ~10000 nula: 0,957 0,944 0,961 0,955 0,957 0,952 0,957 0,951 0,948 0,953.

**Reprodukcija:** Srećko je isti račun pokrenuo na svom računaru (16 radnika, 3,4 min) i dobio `scan_1e8_srecko.npz`: 100291 nula, PROVERA PROSLA, i **sve vrednosti iznad identične**. Isti kod, pa ovo potvrđuje ponovljivost, a ne metod.

**Krutost spektra golim okom:** u 38 delova širine po ~1000 broj nula je uvek između 2638 i 2641. Kod nasumičnih (Poasonovih) tačaka rasipanje bi bilo oko ±51.

**Zaključak:**
- **H2 (1/L²) je odbačena:** 4,6σ uz konzervativni GUE šum.
- **H1 (1/L) se slaže na 1,7σ, ali ne savršeno.** K je malo iznad H1, pa kontrakcija slabi malo brže od čistog 1/L. Eksponent iz ove tačke je p = 1,21, u skladu sa ranijim fitom p = 1,16 ± 0,14 (do t = 6·10⁵). Ovo je druga, nezavisna tačka sa istim nagibom.
- **Kontrakcija i na 10⁸ postoji** (10,8σ ispod GUE) i **slabi** (14σ iznad H0).
- **Ograda o šumu:** rasipanje po podblokovima (±0,0016) manje je od GUE šuma (±0,0043). Nule zete su, dakle, u ovoj statistici pravilnije od GUE niza iste dužine. Uz manji šum H1 bi odstupala oko 4,7σ, tj. ni čisti 1/L ne bi prolazio, a podaci bi bili između (p ≈ 1,2). Koji šum je pravi, nije ovde rešeno, pa je u tabeli naveden konzervativniji.
- **Nije provereno:** poređenje sa teorijom Bogomolnog, Bohigasa, Leboefa i Monastre (2006) o efektivnoj veličini matrice za nule zete. To je sledeći korak pre bilo kakve tvrdnje o „zakonu“.

### 6. Poređenje sa teorijom: Bogomolny, Bohigas, Leboeuf, Monastra (2006) (`bblm.py`)

**Teorija** (J. Phys. A 39 (2006) 10743; konstante iz arXiv:2507.10193): nule na visini t se ponašaju kao CUE matrice efektivne veličine N_eff = ln(t/2π)/√(12Λ), Λ = 1,573151. Jezgro korelacija ima korekcije reda 1/N_eff² (iste kao kod CUE) i 1/N_eff³ (sa konstantom Q = 2,315846 iz suma po prostim brojevima). Iz jezgra se Fredholmovom determinantom (Bornemannov metod) dobija varijansa razmaka, pa i K. **Nema slobodnih parametara.**

**Provera računa:** za N → ∞ daje Var = 0,179994 (tačna GUE: 0,17999). Razvijeno jezgro se sa tačnim CUE_N slaže na 4 decimale od N = 4 naviše.

| deo | L | N_eff | **K izmereno** | ±sd | BBLM (do 1/N³) | H1 (1/L) | (K−BBLM)/sd |
|---|---|---|---|---|---|---|---|
| t 2·10⁴–5·10⁴ | 8,64 | 1,99 | 0,8949 | 0,0067 | 0,836 | 0,896 | (teorija ne važi) |
| t 4·10⁵–6·10⁵ | 11,29 | 2,60 | 0,9241 | 0,0023 | 0,894 | 0,921 | (teorija ne važi) |
| **t = 10⁸** | 16,58 | 3,82 | **0,9535** | 0,0043 | **0,944** | 0,946 | **+2,2** |
| Odlyzko zeros3 | 24,48 | 5,63 | 0,9816 | 0,0136 | 0,972 | 0,963 | +0,7 |
| Odlyzko zeros4 | 44,58 | 10,26 | 0,9974 | 0,0136 | 0,991 | 0,980 | +0,5 |
| Odlyzko zeros5 | 46,83 | 10,78 | 0,9771 | 0,0136 | 0,992 | 0,981 | −1,1 |

(Pun ispis sa svim delovima daje `python bblm.py`.)

**Zaključak:**
- **Za t ispod ~10⁶ (N_eff < 3) teorija nije primenljiva.** Razvoj po 1/N_eff tamo ne konvergira, a predviđanja skaču (npr. 11,4 i 0,42 za najniži deo). Ovo je ograničenje teorije, ne njeno obaranje. **Tu je naš empirijski zakon 1/L jedini dobar opis**, i odlično se slaže.
- **Na t = 10⁸ teorija daje 0,944, gotovo isto kao naš H1 (0,946).** Izmereno 0,9535 je 2,2σ iznad, uz konzervativni GUE šum. Razlika članova 1/N² i 1/N³ tu je 0,019, pa je sledeći član (1/N⁴) verovatno reda 0,005, isto koliko i odstupanje. **Napetost se zato ne može tvrditi.**
- **Na Odlizkovim tabelama (N_eff 5,6–10,8) teorija se slaže** (≤1,1σ).
- **Ispravka ranijeg tumačenja:** teorija kaže da je *asimptotski* zakon 1/L² (vodeći član 1/N_eff²), uz dodatni član 1/L³. Naša H2 sa konstantom iz niskih visina (0,109·(8,21/L)²) je odbačena, ali **to ne obara teorijski 1/L² zakon**, jer on ima drugu konstantu i važi tek visoko. „Eksponent oko 1,2“ je efektivni nagib na umerenim visinama, gde se mešaju članovi različitih redova, a ne asimptotski zakon.
- **Šta ostaje kao nalaz:** (1) kontrakcija K < 1 postoji i slabi, na svim visinama; (2) jednostavan empirijski opis 1 − K ≈ 0,9/L dobro radi od t = 10³ do 10⁸, gde teorija još ne važi; (3) na t = 10⁸ podaci i teorija se slažu u granicama nepoznatog člana višeg reda.
- **Otvoreno:** koji šum je pravi (GUE ±0,0043 ili podblokovi ±0,0016). Uz manji šum odstupanje od teorije na 10⁸ bi bilo ~6σ, ali i tada u granicama neizračunatog člana 1/N⁴.

### 7. Krutost spektra Σ²(ℓ) i stvarni šum za K (11. decembar 2026) (`krutost.py`)

Σ²(ℓ) je varijansa broja nula u intervalu dužine ℓ srednjih razmaka. Za GUE je poznata tačno (sinusno jezgro) i raste kao (1/π²)·ln ℓ bez kraja. Beri (1988) je pokazao da kod nula zete, zbog prostih brojeva, Σ² na velikim intervalima prestaje da raste (saturacija).

**Predviđanja zapisana u razgovoru 11. dec, pre računa:**
- **S1:** za ℓ ≲ 2 zeta se poklapa sa GUE u okviru šuma.
- **S2:** za velike ℓ Σ² zete prestaje da raste i ostaje ispod GUE.
- **S3:** saturacija počinje oko ℓ ≈ L/(2 ln 2): ≈ 8 na t ≈ 5·10⁵ i ≈ 12 na t = 10⁸, dakle kasnije na većoj visini.
- **Šum:** rasipanje K po blokovima iz samih nula biće manje od GUE šuma na svim veličinama bloka, u približno istom odnosu (≈ 0,4).

**Provera metoda:** 400000 simuliranih GUE tačaka daju Σ² u skladu sa tačnom formulom na svim ℓ (sva odstupanja ≤ 1,9σ).

**Rezultat** (grafik `krutost.png`):

| ℓ | GUE tačno | zeta t 4·10⁵–6·10⁵ (L = 11,3) | zeta t = 10⁸ (L = 16,6) |
|---|---|---|---|
| 0,5 | 0,280 | 0,277 | 0,278 |
| 1 | 0,344 | 0,328 | 0,335 |
| 2 | 0,416 | 0,381 | 0,392 |
| 6 | 0,528 | 0,433 | 0,462 |
| 8 | 0,557 | 0,425 | 0,475 |
| 16 | 0,627 | 0,371 | 0,440 |
| 32 | 0,697 | 0,338 | 0,423 |
| 128 | 0,838 | 0,388 | 0,473 |

- **S1: NIJE PROŠLO.** Već na ℓ = 1–2 zeta je ispod GUE, daleko van šuma (−18σ do −83σ). Isti efekat kao kontrakcija K: korekcije konačne visine deluju i na kratkim intervalima. Na 10⁸ je odstupanje manje nego na 5·10⁵ (0,335 naspram 0,328 kod ℓ = 1, a GUE je 0,344), u skladu sa slabljenjem kontrakcije. Predviđanje je bilo pogrešno, jer je zanemarilo da je i K < 1 posledica istog efekta.
- **S2: POTVRĐENO.** Σ² zete prestaje da raste i ostaje u pojasu oko 0,32–0,48, dok GUE raste do 0,84. Na velikim ℓ vrednosti talasaju (npr. 0,45 na ℓ = 24, a 0,34 na ℓ = 32 za L = 11,3). To nije šum, nego oscilacije od malih prostih brojeva (2, 3, 5…), koje Berijeva teorija i predviđa. Ovde nisu kvantitativno upoređene.
- **S3: DELIMIČNO.** Prvi maksimum Σ² je na ℓ ≈ 5,5 (L = 11,3) i ℓ ≈ 9,5 (L = 16,6). Smer je ispravan (kasnije na većoj visini), a vrednosti su 0,67 i 0,79 od grube procene. Na manjoj visini (t 2·10⁴–5·10⁴) „prvi maksimum“ nije dobro određen, jer kriva talasa. Definicija početka saturacije u predviđanju nije bila dovoljno precizna za strogi test, a ovde nije naknadno menjana.

**Šum za K** (sd od K po blokovima od n razmaka iz samih nula, uz uklonjen linearni trend, naspram GUE nizova iste dužine):

| n | zeta 4·10⁵–6·10⁵ | zeta 10⁸ | GUE | odnos (4·10⁵) | odnos (10⁸) |
|---|---|---|---|---|---|
| 2000 | 0,0097 | 0,0174 | 0,0330 | 0,29 | 0,53 |
| 5000 | 0,0038 | 0,0088 | 0,0221 | 0,17 | 0,40 |
| 10000 | 0,0022 | 0,0058 | 0,0156 | 0,14 | 0,37 |
| 20000 | 0,0016 | 0,0039 | 0,0104 | 0,15 | 0,38 |
| 50000 | 0,0004 | 0,0028 | 0,0066 | 0,06 | 0,41 (2 bloka) |

- **Rasipanje je manje od GUE šuma na svim veličinama: POTVRĐENO.** Nule su toliko krute da se i varijansa razmaka u bloku manje koleba nego kod GUE.
- **„U istom odnosu“: na 10⁸ da (≈ 0,4), na 5·10⁵ ne.** Tamo odnos pada sa veličinom bloka (0,29 → 0,06). Kolebanja se, dakle, gase brže od 1/√n, što je u skladu sa saturacijom (S2). Na 10⁸ ima malo blokova, pa je taj red nesiguran.
- **Posledica za odeljak 5:** realan šum za K na prozoru oko 10⁸ je oko 0,4 · 0,0043 ≈ 0,0017, a ne 0,0043.

**Ponovo: K na 10⁸ naspram teorije.** Uz realan šum, izmereno K = 0,9535 je oko 0,0095, odnosno **~5,5σ, iznad teorije BBLM** (0,944). Proverio sam da to ne dolazi od skraćivanja CUE dela: sa tačnim CUE jezgrom svih redova (uz član sa Q) teorija daje 0,9436, praktično isto. Ostaje član reda 1/N_eff⁴ specifičan za zetu, koji nije poznat. Gruba procena njegove veličine je ≈ 0,019/3,8 ≈ 0,005 (član 1/N³ podeljen sa N_eff), dakle istog reda kao odstupanje, ali manji.

**Zaključak:** na t = 10⁸ (N_eff = 3,8) teorija skraćena na 1/N_eff³ **ne opisuje K u potpunosti**. Razlika je statistički jasna, ali je istog reda kao sledeći, neizračunati član teorije. Nova pojava se iz ovoga **ne može tvrditi**. Ovo je, međutim, sada najoštrije otvoreno pitanje u celom radu: proverljivo je drugim prozorom na 10⁹–10¹⁰ (N_eff 4,3–4,8), gde bi se odstupanje, ako potiče od člana 1/N⁴, moralo smanjiti otprilike kao 1/N_eff⁴.

### 8. Prozori na 10⁹ i 10¹⁰: da li razlika od teorije nestaje? (11. decembar 2026)

**Brže računanje (`--brzo`).** Na ravnomernoj mreži glavna suma Riman–Zigelove formule računa se po blokovima od 64 tačke kao proizvod vektora i matrice R[n, j] = e^(−i·j·korak·ln n), bez kosinusa po tački. Na svakih 16384 tačke vektor se ponovo računa tačno, pa se greška ne gomila. **Provera:**
- prema `mpmath.siegelz`, ista tačnost kao stara metoda (≤ 10⁻⁵ na 10⁹, ≤ 5·10⁻⁵ na 10¹⁰);
- ponovljen prozor na 10⁸ daje istih 100291 nula, položaje do 1,3·10⁻⁵ i K = 0,9535 na svim ciframa;
- brzina: 4 µs po tački na 10⁸ (bilo je 59–129), 11 na 10⁹ (540) i 38 na 10¹⁰ (1786).

**Predviđanja zapisana u razgovoru 11. dec, pre računa.** Polazna razlika od teorije na 10⁸ je Δ = 0,0095:
- **A** (razlika je neizračunat član 1/N_eff⁴, teorija važi): Δ opada kao 1/N_eff⁴, pa K = 0,9608 na 10⁹ i 0,9669 na 10¹⁰.
- **B** (razlika opada sporo, kao 1/L, što teorija u ovom obliku ne opisuje): K = 0,9635 i 0,9708.
- Ako je izmereno blizu H1 ili ispod BBLM, obe slike su pogrešne.

**Račun** (Claude, 2 jezgra, `--brzo`, korak ≈ 0,009 srednjeg razmaka kao na 10⁸):

| prozor | nula (tačno prebrojano) | L | N_eff | **K izmereno** | ±sd (iz samih nula) | BBLM | A | B | H1 |
|---|---|---|---|---|---|---|---|---|---|
| t 10⁸ + [0, 38000] | 100291 ✓ | 16,58 | 3,82 | **0,9535** | 0,0017 | 0,9440 | (polazna tačka) | | 0,9460 |
| t 10⁹ + [0, 100000] | 300572 ✓ | 18,89 | 4,35 | **0,9628** | 0,0016 | 0,9552 | 0,9608 | 0,9635 | 0,9526 |
| t 10¹⁰ + [0, 89000] | 300123 ✓ | 21,19 | 4,88 | **0,9699** | 0,0017 | 0,9634 | 0,9669 | 0,9708 | 0,9578 |

Razlika od teorije: Δ = 0,0095 → 0,0076 → 0,0065 (svaka oko 4–6σ). Ako je Δ ~ N_eff^(−p), fit daje **p = 1,6 ± 1,3**.

**Zaključak:**
- **H1 (1 − K ≈ 0,9/L) je oboren** na 10⁹ (+4,1σ) i 10¹⁰ (+4,9σ, GUE šum). Kontrakcija iznad 10⁸ slabi brže od 1/L. Empirijski zakon iz odeljaka 2–3 važi samo do oko t ~ 10⁸, kako je teorija i nagoveštavala.
- **Teorija BBLM skraćena na 1/N_eff³ potcenjuje K na sve tri visine** (Δ ≈ 0,007–0,010, 4–6σ). Razlika se smanjuje sa visinom.
- **B se slaže bolje od A** (χ² = 0,5 naspram 4,5 za dve nove tačke). Razlika se, dakle, smanjuje sporije nego što bi bilo da je u pitanju samo član 1/N⁴. **A ipak nije odbačeno** (p ≈ 0,1), a nagib p = 1,6 ± 1,3 obuhvata i 3, pa jedva i 4.
- **Šta se ne tvrdi:** da teorija „ne važi“. N_eff = 3,8–4,9 je malo, pa zbir viših članova sa velikim koeficijentima može na ovom opsegu izgledati kao spor pad. Literatura (Bornemann, Forrester, Mays 2017) nalazi dobro slaganje na N_eff ≈ 11 (nule oko 10²³).
- **Šta se tvrdi:** na t = 10⁸–10¹⁰ izmereno K je sistematski iznad teorije skraćene na 1/N³ za 0,007–0,010, a razlika se smanjuje sa visinom. Prvi korak ka razrešenju je izračunati sledeći član BBLM razvoja ili otići na N_eff ≥ 6 (t ≥ 10¹³) sa velikim uzorkom.

**Za ponavljanje** (kod tebe sa 16 radnika oko 5 i 15 minuta):
```bash
python scan_delovi.py --t-min 1e9 --t-max 1000100000 --korak 0.003 --brzo --folder delovi_1e9 --izlaz scan_1e9.npz --radnika 16
python visoki_prozor.py --ulaz scan_1e9.npz
python scan_delovi.py --t-min 1e10 --t-max 10000089000 --korak 0.0027 --brzo --folder delovi_1e10 --izlaz scan_1e10.npz --radnika 16
python visoki_prozor.py --ulaz scan_1e10.npz
```

### 9. Odakle razlika od teorije: puna R2 umesto razvoja (11. decembar 2026)

Teorija BBLM polazi od dvotačkaste korelacije R2 nula (Bogomolny–Keating), razvija je po 1/ρ (ρ = ln(t/2π)/2π) i to preslikava na razmake preko CUE matrica veličine N_eff. Pri tome **ne pretpostavlja determinantni proces**, nego koristi fizički argument kao prečicu, a pun račun preko Hardi–Litlvudovih korelacija naziva glomaznim. Ovde je proveren svaki korak posebno.

**1. Puna R2 (`r2_teorija.py`).** Formula iz rada (jedn. 9–13), računata bez razvoja: ζ(1+iε) i njeni izvodi preko mpmath, proizvod po prostim brojevima do 2·10⁵. **Provere:**
- daje Λ = 1,5731 i Q = 2,315 iz suma po prostim brojevima, kao u radu;
- razlika od razvoja do ρ⁻³ opada kao ρ⁻⁴.

**Ispravka tokom rada:** prvo čitanje koeficijenta u dijagonalnoj sumi, (1−r)/r, davalo je lažnu konstantu u R2. Ispravno je (1−r)/r²: tada dijagonalni deo daje tačno (1/2π²) Σ log²p·p⁻ʳ·cos(εr log p) iz eksplicitne formule, a razlika od razvoja opada kako treba. Tekst rada je u PDF-u odštampan nejasno.

**Nalaz pre podataka:** na našim visinama (ρ = 1,4–3,4) **razvoj do ρ⁻³ se od pune formule razlikuje više nego puna formula od GUE** (npr. na 10⁸: do 0,024 naspram 0,020; na 2·10⁴: do 0,14). Razvoj tu loše konvergira.

**2. Izmerena R2 (`r2_merenje.py`).** Predviđanja zapisana u razgovoru 11. dec, pre merenja:
- **D1:** podaci se slažu sa punom formulom (χ²/st.sl. ≈ 1) na 10⁸, 10⁹ i 10¹⁰;
- **D2:** GUE je odbačena;
- **D3:** razvoj do ρ⁻³ je lošiji od pune formule, najviše oko s ≈ 2,4.

| prozor | ρ | χ²/st.sl. GUE | razvoj do ρ⁻² | razvoj do ρ⁻³ | **puna formula** |
|---|---|---|---|---|---|
| t 2·10⁴–5·10⁴ (dodato posle) | 1,37 | 4,96 | 10,51 | 23,40 | **1,84** |
| t 4·10⁵–6·10⁵ (dodato posle) | 1,80 | 16,70 | 21,63 | 25,19 | **1,74** |
| t = 10⁸ | 2,64 | 2,93 | 2,54 | 2,20 | **1,46** |
| t = 10⁹ | 3,01 | 2,73 | 3,60 | 3,33 | **1,31** |
| t = 10¹⁰ | 3,37 | 3,28 | 3,05 | 2,84 | **1,66** |

(57 binova širine 0,05 za 0,1 < s < 3. Greška je iz rasipanja po 10 blokova, pa se zbog procenjene greške i za tačan model očekuje χ²/st.sl. oko 1,3, a ne 1. Grafici: `r2_poredjenje.png`, `r2_nisko.png`.)

- **D1: POTVRĐENO, uz ogradu.** Puna formula je na svim visinama daleko najbolja, sa 1,3–1,8, blizu očekivanih ~1,3. Na 10¹⁰ (1,66) i na niskim visinama (1,7–1,8) je malo iznad, pa je moguća mala sistematska razlika, koja ovde nije dalje ispitana.
- **D2: POTVRĐENO.**
- **D3: POTVRĐENO**, i jače nego što je predviđeno: na niskim visinama je razvoj čak **gori od same GUE**.

**3. K iz pune R2 (`k_iz_r2.py`).** Uz pretpostavku da su nule determinantni proces sa jezgrom |J(s)| = √(1 − R2(s)) (znak kao kod sinusnog jezgra, izabran pre računa; provera: za R2 = GUE daje tačno 0,17999), K se dobija Fredholmovom determinantom, **bez slobodnih parametara**. K na ovim visinama je već bio izmeren, pa ovo nije slepo predviđanje.

| visina | ρ | **K iz pune R2** | K izmereno | odstupanje |
|---|---|---|---|---|
| 10⁸ | 2,64 | **0,9558** | 0,9535 ± 0,0017 | −1,4σ |
| 10⁹ | 3,01 | **0,9622** | 0,9628 ± 0,0016 | +0,4σ |
| 10¹⁰ | 3,37 | **0,9677** | 0,9699 ± 0,0017 | +1,3σ |
| Odlizko 10¹² | 4,11 | 0,9760 | 0,9816 ± 0,0055 | +1,0σ |
| Odlizko 10²¹ | 7,40 | 0,9915 | 0,9974 ± 0,0055 | +1,1σ |
| Odlizko 10²² | 7,77 | 0,9922 | 0,9771 ± 0,0055 | −2,7σ |
| t 2·10⁴–5·10⁴ | 1,38 | 0,9367 | 0,8949 ± 0,0067 | **−6,2σ** |
| t 4·10⁵–6·10⁵ | 1,80 | 0,9396 | 0,9241 ± 0,0023 | **−6,7σ** |

(Za Odlizkove tabele je šum 0,4 · GUE, procena. Za niske visine je uzet GUE šum, konzervativno. Svih 9 niskih delova ima χ² = 293.)

**Zaključak:**
- **Razlika od teorije na 10⁸–10¹⁰ (odeljak 8) je posledica skraćivanja razvoja, a ne nove pojave.** Sa punom R2 model se slaže sa merenjem na sve tri visine (χ² = 3,8 za 3 tačke). Najoštrije otvoreno pitanje iz odeljka 8 je time **zatvoreno**: na tim visinama nije potrebno ništa izvan poznate aritmetike prostih brojeva.
- **Na niskim visinama (t ≤ 6·10⁵) model ne radi**, iako puna R2 i tamo dobro opisuje podatke. Puca, dakle, korak od R2 do razmaka: pretpostavka determinantnog procesa. Razmaci zavise i od korelacija viših redova (Hardi–Litlvud), koje R2 ne sadrži. Na niskim visinama izmerena kontrakcija je **jača** od onoga što R2 sama nosi.
- **Za postulat:** kontrakcija K je na visokim visinama kvantitativno objašnjena prostim brojevima, preko poznate formule bez slobodnih parametara. Na niskim visinama je R2 objašnjena isto tako, a za razmake bi trebalo izračunati i više korelacije. To je poznat, ali glomazan račun, koji ovde nije urađen.
- **Otvoreno:** (a) mala sistematska razlika u R2 (χ²/st.sl. 1,7–1,8 na nekim visinama); (b) K na niskim visinama iz tročlanih i višečlanih korelacija.

