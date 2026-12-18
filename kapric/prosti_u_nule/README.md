# kapric/prosti_u_nule — prosti brojevi pokazuju gde su nule

*Ideja: Srećko Jovančević (15. decembar 2026): „zar ne bih mogao da odredim dijapazon prostih brojeva, odnosno granicu, i da mi samo prosti brojevi pokažu gde su nule?“ Kod, predviđanja i provera: Claude (Anthropic, Claude Opus 5.5).*

![prosti u nule](prosti_u_nule.png)

## Šta je ovo

Rimanova eksplicitna formula radi u oba smera: nule zete određuju raspored prostih, a prosti određuju gde su nule. Ako se uzmu samo prosti brojevi i njihovi stepeni do granice X, funkcija

  G_X(t) = −Σ_{n ≤ X} Λ(n) · n^(−1/2) · cos(t · ln n),  gde je Λ(p^k) = ln p,

ima vrhove na visinama t = γ nula zete ½ + iγ. **Ovo je poznat rezultat** (eksplicitna formula viđena „unazad“, prikazano npr. kod Mazura i Štajna, *Prime Numbers and the Riemann Hypothesis*), a ne otkriće. Srodan je i Landauov rezultat (1911; u uniformnom obliku Gonek), koji ide u suprotnom smeru: zbir po nulama, Σ x^ρ, ima istaknute vrednosti na stepenima prostih. *(Dopuna po primedbi Perplexity-ja, 16. dec.)* Ovde je proveren na našim nulama (`../milion/`, uporedo sa Odlizkovom tabelom), sa unapred zapisanim predviđanjima.

Znak (−) i prag za vrh (istaknutost ≥ 0,5·sd(G_X)) izabrani su pre računa: oko nule ρ realni deo ζ′/ζ ima pozitivan vrh, a ζ′/ζ = −Σ Λ(n) n^(−s).

## Prvi pokušaj: oštar rez na X

**Predviđanja (zapisana u razgovoru 15. dec, pre računa):**
- **G1 (granica):** nule se razlikuju tek kad je ln X veće od ln(T/2π), dakle X ≈ T/2π.
- **G2:** X = 10⁴, T = 100: svih 29 nula, greška položaja < 0,1.
- **G3:** greška opada otprilike kao 1/ln X.
- **G4:** iznad granice skoro nema lažnih vrhova.

```
Fejerovo utisavanje: NE (ostar rez na X)

T = 100: granica po G1  X ~ T/2pi = 16
        X |  nula  nadjeno  laznih | greska medijana    maks |  1/ln X
       10 |    29       22       1 |          0.1896   0.769 |   0.434
       30 |    29       28       7 |          0.0430   0.326 |   0.294
      100 |    29       29      21 |          0.0450   0.216 |   0.217
      300 |    29       29      32 |          0.0264   0.128 |   0.175
     1000 |    29       29      46 |          0.0474   0.099 |   0.145
    10000 |    29       29      77 |          0.0415   0.167 |   0.109
   100000 |    29       29     120 |          0.0772   0.177 |   0.087
  1000000 |    29       29     162 |          0.1127   0.209 |   0.072

T = 1000: granica po G1  X ~ T/2pi = 159
        X |  nula  nadjeno  laznih | greska medijana    maks |  1/ln X
       10 |   648      255       1 |          0.2582   0.941 |   0.434
       30 |   648      388       8 |          0.2168   0.696 |   0.294
      100 |   648      489      36 |          0.0988   0.493 |   0.217
      300 |   648      567      87 |          0.0648   0.414 |   0.175
     1000 |   648      603     171 |          0.0461   0.261 |   0.145
    10000 |   648      631     412 |          0.0284   0.167 |   0.109
   100000 |   648      642     721 |          0.0200   0.177 |   0.087
  1000000 |   648      644     937 |          0.0241   0.209 |   0.072
```

- **G1: DELIMIČNO.** Nule počinju da izlaze oko predviđene granice (≈ 16, odnosno ≈ 160), ali granica nije oštra: za T = 1000 kod X = 160 nađeno je oko 80 %.
- **G2: DELIMIČNO.** Svih 29 nula je nađeno, medijana greške je 0,04, ali najveća greška je 0,17 (> 0,1).
- **G3: PALO.** Greška ne opada stalno, a kod T = 100 posle X = 1000 raste.
- **G4: PALO.** Lažnih vrhova je sve više kako X raste (do 937).

**Uzrok (greška u postavci):** zbir sa oštrim rezom na X na samoj kritičnoj liniji ne konvergira. Sa većim X raste i Gibsovo „zvonjenje“, što se vidi na srednjem grafiku.

## Drugi pokušaj: postepeno utišavanje (`--fejer`)

Svaki član se množi sa (1 − ln n / ln X), pa prosti blizu granice postepeno nestaju.

**Predviđanje (zapisano pre računa):** **G4′** mnogo manje lažnih vrhova, broj ne raste sa X; **G3′** greška opada sa X; **cena:** širi vrhovi, pa za isti broj nula treba veće X.

```
Fejerovo utisavanje: DA

T = 100: granica po G1  X ~ T/2pi = 16
        X |  nula  nadjeno  laznih | greska medijana    maks |  1/ln X
       10 |    29       15       0 |          0.3562   0.823 |   0.434
       30 |    29       23       0 |          0.0322   0.600 |   0.294
      100 |    29       28       0 |          0.0181   0.084 |   0.217
      300 |    29       29       0 |          0.0134   0.039 |   0.175
     1000 |    29       29       0 |          0.0061   0.019 |   0.145
    10000 |    29       29       0 |          0.0024   0.016 |   0.109
   100000 |    29       29       0 |          0.0022   0.006 |   0.087
  1000000 |    29       29       4 |          0.0022   0.014 |   0.072

T = 1000: granica po G1  X ~ T/2pi = 159
        X |  nula  nadjeno  laznih | greska medijana    maks |  1/ln X
       10 |   648      178       0 |          0.2148   0.884 |   0.434
       30 |   648      250       0 |          0.3140   0.745 |   0.294
      100 |   648      359       0 |          0.1415   0.536 |   0.217
      300 |   648      451       0 |          0.0302   0.448 |   0.175
     1000 |   648      546       0 |          0.0162   0.360 |   0.145
    10000 |   648      605       1 |          0.0072   0.251 |   0.109
   100000 |   648      629       1 |          0.0047   0.206 |   0.087
  1000000 |   648      640       2 |          0.0028   0.174 |   0.072
```

- **G4′: POTVRĐENO.** 0–4 lažna vrha (umesto do 937).
- **G3′: POTVRĐENO.** Greška opada, brže od 1/ln X (kod T = 100 od 0,03 do 0,002), a posle X ≈ 10⁴ se zaustavlja.
- **Cena: POTVRĐENA.** Pri malom X nađe se manje nula nego bez utišavanja.

## Zaključak

- **Granica postoji, ali nije zid, nego otvor sočiva.** Nule počinju da se razaznaju oko X ≈ T/2π, a za skoro sve treba X mnogo veće (za T = 100 dovoljno je X ≈ 300; za T = 1000 i X = 10⁶ ostaje 8 od 648 nenađenih, svih 8 su nule iz tesnih parova, izmereno, vidi V2 i V4 ispod).
- **Kako se granica seče, jednako je važno kao i gde.** Naglo sečenje pravi lažne nule, a postepeno ih uklanja.
- Prosti brojevi i nule nose istu informaciju: od prostih do 10⁴ dobija se položaj prvih 29 nula sa greškom oko 0,002.

## Pokretanje

```bash
python prosti_u_nule.py --nule ../milion/scan_milion.npz           # prvi pokušaj (oštar rez)
python prosti_u_nule.py --nule ../milion/scan_milion.npz --fejer   # drugi pokušaj
```
Oko 30 s po pokretanju. `scan_milion.npz` se dobija iz `../milion/` (`scan_delovi.py --t-max 600000`).

---

# Nastavak 15. decembra: prsten, pojas, torus i zvučnik (`prsten_i_talasi.py`)

*Ideje i slike: Srećko Jovančević. Kod, provere i tumačenja: Claude (Anthropic, Claude Opus 5.5).*

```bash
python prsten_i_talasi.py --nule ../milion/scan_milion.npz
```

## Lenjir kroz prsten (`lenjir_prsten.png`)

![lenjir](lenjir_prsten.png)

G_X(t) za t od −60 do 60, sa prstenom na nuli (Srećkov model lenjira kroz prsten):
- **Sa obe strane je ista slika.** G_X je zbir kosinusa, pa je G_X(−t) = G_X(t). Na ovoj osi nula radi kao čisto ogledalo (za razliku od množenja, gde ogledalo puca).
- **U prstenu je najjači signal, ali nije nula zete.** Duboka dolina oko t = 0 je odjek pola zete u s = 1, odnosno glatkog dela raspodele prostih.
- **Oko prstena je prazan pojas:** nijedne nule za |t| < 14,13. To je poznata činjenica o zeti, a ovde je viđena samo iz prostih brojeva.
- **t = 0 je osa ogledala:** nule dolaze u parovima ½ ± iγ, a na samoj osi nule nema (ζ(½) ≈ −1,46).

## Prazan pojas kao kosinus pola (`pojas_pol.png`)

![pojas](pojas_pol.png)

Srećkovo pitanje: može li se prazan pojas napisati kao sinusna ili kosinusna funkcija? Može. Iz teoreme o prostim brojevima (Σ Λ(n) ≈ ∫ dx) pol u s = 1 daje

G_pol(t) = −∫₀^U e^(u/2)·(1 − u/U)·cos(t·u) du = −Re[ (e^(cU) − 1)/c − (e^(cU)(cU − 1) + 1)/(U·c²) ],  c = ½ + it,  U = ln X

(zatvoren oblik proveren numerički, razlika 2·10⁻⁷).
- U pojasu |t| < 12 sam pol objašnjava **99,7 %** varijacije G_X. Kad se oduzme, sa obe strane ostaju čisti vrhovi na nulama.
- Talasanje u prstenu je kosinus frekvencije ln X. Određuje ga granica X („otvor sočiva“), a ne nule.
- Ostatak u pojasu (blago ispupčenje) je treći sastojak eksplicitne formule: doprinos transformatora χ, odnosno trivijalnih nula. G_X se tako raspada na **pol (prsten) + transformator (trivijalne nule) + netrivijalne nule (vrhovi)**.

## Pol i nule kao vrtlozi

Oko svake nule zete faza napravi pun krug u jednom smeru (namotaj +1). Oko pola u s = 1 napravi krug u suprotnom smeru (namotaj −1): pol je antivrtlog. Princip argumenta zato broji nule minus polove; pol je u brojanju uračunat kroz θ(t).

## Ojlerov proizvod puca na zidu Re s = 1

Ojlerov proizvod Σ n^(−s) = ∏ 1/(1 − p^(−s)) važi samo za Re s > 1. Proizvod faktora različitih od nule nikad nije nula, pa tamo zeta nema nula: **nule postoje samo tamo gde proizvod puca.** *Ograda (primedba Perplexity-ja, 16. dec):* obrnuto ne važi. Na samoj liniji Re s = 1 proizvod više ne konvergira, a zeta ipak nema nula (Hadamard i de la Vallée Poussin, 1896; to je ekvivalent teoreme o prostim brojevima). Sve netrivijalne nule su u traci 0 < Re s < 1. G_X je logaritamski izvod tog proizvoda računat na liniji ½, gde ne konvergira. Zato su u prvom pokušaju pala predviđanja G3 i G4, a postepeno utišavanje je „krpljenje“ proizvoda tamo gde ne važi.

## Ritam 2, 3, 5, 7 i torus (`torus_5_7.png`)

![torus](torus_5_7.png)

- **Obrazac deljivosti sa 2, 3, 5 i 7 ponavlja se tačno na svakih 210 brojeva.** U svakom krugu od 210 samo 48 mesta nije deljivo ni sa jednim od njih, i samo tamo mogu biti prosti veći od 7. Ova periodičnost je osnovna aritmetika (pitagorejci, Euklid), a ne Ojler. Ojlerov doprinos je proizvod iz prethodnog odeljka.
- **Torus (kineska teorema o ostacima):** broj je tačka (n mod 2, n mod 3, n mod 5, n mod 7) na proizvodu četiri prstena. Na slici su dva, mod 7 × mod 5: put brojeva je čvor koji se zatvara posle 35 koraka. **Nula na prstenu znači „deljiv sa p“**, i to je mesto koje prosti zaobilaze.
- **Provera:** svih 24 dozvoljena mesta dobija od prostih do 10⁵ između 388 i 407, praktično jednako (Dirihleova teorema). Ritam ne bira gde će prost pasti, samo isključuje nule.
- **Neprekidni torus (Bor):** za zetu je svaki prost okretanje e^(−it·ln p). Pošto su ln 2, ln 3, ln 5, ln 7 međusobno nesamerljivi, to kretanje se nikad tačno ne ponavlja, nego gusto prekriva torus. Na brojevnoj pravoj ritam se tačno ponavlja (210), a na liniji nula se samo približno vraća. Kretanje koje se ne zatvara u krug, pa ne staje.

## Zvučnik 2, 3, 5, 7 (`zvucnik_2357.wav`, `zvucnik_2357.png`)

Svaki mali prost je ton frekvencije 110 Hz · ln p / ln 2 (2 → 110, 3 → 174, 5 → 255, 7 → 309 Hz) i jačine ln p/√p, kao u eksplicitnoj formuli. Snimak traje 12 s: 3 s samo dvojka, pa se dodaju 3, 5 i 7. Zajedno tonovi „tuku“, ali se obrazac nikad tačno ne ponovi (iracionalni odnosi ln p, Borov torus kao zvuk).

*Ispravka tokom razgovora:* „dvojka je bas sa najvećom amplitudom“ važi za kontrakciju i talase Σ², gde su težine ~ ln²p/p². U ovom zvučniku (eksplicitna formula) težina je ln p/√p, pa je dvojka najtiša, a sedmica najglasnija. Isti prosti, dve različite „smeše“, zavisno od toga šta se meri.

**Zvuk zete kao voz (veza sa idejom od 7. decembra).** Z(t) = Σ n^(−1/2)·cos(θ(t) − t·ln n). Nosilac θ′(t) = ½·ln(t/2π) stalno raste, i to je „ubrzanje voza“. Član n ima frekvenciju ½·ln(t/2π) − ln n, pa su 2, 3, 5 i 7 prisutni na svakoj visini, uvek na istom rastojanju (ln p) od nosioca: **intervali akorda se ne menjaju, menja se samo visina tona.** Broj članova raste kao √(t/2π) (na 10¹⁰ oko 40 000), pa je akord malih prostih sve tiši u ukupnoj masi. Srećkov sažetak: **„isti voz, duža relacija“.**

## Ko „steže“ nule: doprinos svakog prostog kontrakciji (`../milion/ko_stize.py`)

U modelu koji je dao tačan K na 10⁸–10¹⁰ (`../milion/k_iz_r2.py`, puna R2) iz aritmetičkog dela formule (suma i proizvod po prostim) izbacuje se jedan po jedan prost broj. |ζ(1+iε)|² (pol) ostaje netaknut, jer se ne može razdvojiti po prostima bez narušavanja formule, pa je podela delimično stvar izbora.

**Predviđanja zapisana u razgovoru 15. dec, pre računa:**
- **P1:** izbacivanje bilo kog prostog smanjuje kontrakciju.
- **P2:** redosled 2 > 3 > 5 > 7 > …, srazmerno ln²p/(p−1)².
- **P3:** svi prosti veći od 100 zajedno nose manje od 10 %.

**Rezultat na t = 10¹⁰** (`python ko_stize.py 1e10` u `../milion/`, oko 2,5 min): ukupna kontrakcija 1 − K = 0,0323. Od toga aritmetički deo nosi 0,0268 (83 %), a deo vezan za samu ζ (pol i konstante) 0,0055 (17 %).

| izbačen | K | udeo u aritmetičkom delu | prosta težina ln²p/(p−1)² (udeo) |
|---|---|---|---|
| 2 | 0,9797 | **45 %** | 35 % |
| 3 | 0,9746 | 26 % | 22 % |
| 5 | 0,9710 | 12 % | 12 % |
| 7 | 0,9697 | 8 % | 8 % |
| 11 | 0,9686 | 3 % | 4 % |
| 13 | 0,9684 | 3 % | 3 % |
| svi ≤ 13 | 0,9936 | 97 % | |
| svi ≤ 100 | 0,9951 | 102 % | |
| svi > 100 | 0,9672 | −2 % | |

- **P1: prošlo** za svaki mali prost. Za grupu iznad 100 efekat je praktično nula (−0,0005), sa suprotnim znakom.
- **P2: prošlo po redosledu, po srazmeri delimično.** Dvojka steže jače od proste težine (45 % naspram 35 %). *Ispravka zapisa:* u predviđanju su kao „udeli“ stajale sirove težine (0,48 : 0,30 : 0,16); udeli su 0,35 : 0,22 : 0,12.
- **P3: prošlo.**

**Zaključak:** kontrakciju na ovim visinama skoro u potpunosti prave najmanji prosti. Svi prosti do 10 (2, 3, 5, 7) nose oko 91 % aritmetičkog dela, a sama dvojka skoro polovinu. Granica 10 nije posebna, jer udeli opadaju postepeno (11 i 13 po 3 %). Kontrakcija slabi sa visinom jer se uticaj malih prostih razređuje (težina 1/ρ²).

**Dve različite „visine“** (iz razgovora): na brojevnoj pravoj ritam 2, 3, 5, 7 nikad ne slabi (period 210 zauvek), a na visokim brojevima ređi su prosti, jer se dodaju novi slojevi (11, 13, …). Na lenjiru nula otisak malih prostih slabi sa visinom. Eksplicitna formula prevodi jedno u drugo.

## Zvuk nule: 24 rasporeda 2, 3, 5, 7 (`zvuk_nule_24.wav`, `zvuk_nule_24.py`)

**Zvuk nule** (Srećkov naziv): inicijalni talas malih prostih 2, 3, 5, 7, prvi zvuk posle početka, koji se čuje celim putem kao izvor oscilatorne kontrakcije. Srećkova ideja: ta četiri tona mogu se rasporediti na 4! = 24 načina, dakle 24 zvuka nule do 10. Snimak (≈ 53 s) ih pušta redom, a spisak sa vremenima je u `zvuk_nule_24.txt`. *Ograda:* u eksplicitnoj formuli sva četiri tona sviraju istovremeno (akord), pa je raspored jedan za drugim kompozicija nad tim tonovima, a ne nešto što formula daje.

Koliko „zvukova“ grade 2, 3, 5, 7, zavisno od toga šta se broji: 24 redosleda, 15 akorda (koji tonovi sviraju zajedno) ili beskonačno mnogo brojeva 2ᵃ·3ᵇ·5ᶜ·7ᵈ (do 10: 10, do 100: 46, do 1000: 141, do 10⁶: 1273). Svaki takav broj ima svoj ton a·ln 2 + b·ln 3 + c·ln 5 + d·ln 7, i nijedna dva nisu ista, što garantuje jedinstvena faktorizacija. Muzika isti skup prostih koristi u prirodnom štimovanju („7-limit“: 2/1, 3/2, 5/4, 7/4).

## Zvuk iz ponora: zeta po realnoj osi od −2 do 10 (`zvuk_zete_-2_10.wav`, `zvuk_zete_osa.py`)

![osa](zvuk_zete_-2_10.png)

Jedna sekunda je jedna jedinica s. Vrednost ζ(s) se preslikava u visinu tona f = 220 Hz · 2^(arctan ζ / (π/2)), u opsegu 110–440 Hz, pri čemu je nula 220 Hz (preslikavanje je izbor, ne posledica formule). Zvono je na s = −2 (trivijalna nula), a klikovi samo na prostim 2, 3, 5, 7.
- Od −2 do 1 ton tone: ζ(−1) = −1/12 → 212 Hz, ζ(0) = −½ → 179 Hz. Pred s = 1 zeta ide u −∞, pa ton pada na dno.
- **U s = 1 (pol) ton skače sa dna (110 Hz) na vrh (438 Hz).** Srećkov naziv: *zvuk iz ponora*. Pol je dno i vrh u jednoj tački.
- Od 1 do 10, gde vlada Ojlerov proizvod, ton se smiruje oko 311 Hz (ζ → 1): ζ(2) = π²/6 → 346 Hz, a 5, 7 i 10 se gotovo ne razlikuju.
- Od brojeva 2, 3, 5, 7 i −2, −3, −5, −7 zeta je nula samo u −2, i to zato što je paran (faktor sin(πs/2) u χ), a ne zato što je prost.

## Provera primedbi Perplexity-ja (16. decembar 2026) (`provera_ppl.py`)

Srećko je README dao na pregled Perplexity-ju. Od njegovih primedbi, tri su se mogle proveriti računom. **Predviđanja (Claude, zapisana u razgovoru pre računa):**
- **V1:** ako je plato greške (≈ 0,0022) artefakt mreže po t, sa korakom 0,001 umesto 0,005 medijana pada bar 3 puta.
- **V2:** 8 nenađenih nula (T = 1000, X = 10⁶) su nule iz tesnih parova, sa razmakom do suseda manjim od polovine srednjeg razmaka.
- **V3:** oduzimanje pola (zatvoren oblik G_pol) pre traženja vrhova kod T = 1000 menja malo, a kod T = 100 i malog X više.

**Rezultati** (Fejer), medijana greške:

| | korak 0,005 | korak 0,001 | odnos |
|---|---|---|---|
| T = 100, X = 10⁴ | 0,00235 | 0,00222 | 1,1× |
| T = 100, X = 10⁶ | 0,00216 | 0,00130 | 1,7× |
| T = 1000, X = 10⁴ | 0,00722 | 0,00687 | 1,1× |
| T = 1000, X = 10⁶ | 0,00280 | 0,00253 | 1,1× |

- **V1: PALO.** Finija mreža skoro ne menja grešku, pa plato nije artefakt mreže, nego svojstvo metode na tom X: susedni vrhovi se preklapaju i pomeraju jedan drugog.
- **V2: POTVRĐENO.** Svih 8 nenađenih nula (γ ≈ 415,02; 540,21; 564,51; 630,47; 728,41; 750,97; 947,08; 963,57) ima suseda na samo **0,24–0,31 srednjeg razmaka**. Njihovi razmaci (0,31–0,44) su ispod moći razlučivanja prostih do 10⁶, a ona je 2π/ln X ≈ 0,455. „Verovatno tesni parovi“ je sada izmeren rezultat: **prosti do X ne mogu da razdvoje nule bliže od oko 2π/ln X.** *Ograda posle V4:* ovo važi za jasno istaknute vrhove (detektor iz glavnog eksperimenta). Slabi vrhovi se pojavljuju i nešto ranije, oko 0,82·2π/ln X.
- **V3: DELIMIČNO.** Broj nađenih nula se ni u jednom slučaju ne menja, pa je deo predviđanja za mali X pao. Ali nestaju lažni vrhovi: kod T = 100, X = 10⁶ sa 4 na 0, a kod T = 1000, X = 10⁶ sa 2 na 1. Lažni vrhovi su bili odjek pola. Drugim rečima, pol kvari izgled lažnim vrhovima, a ne položaj pravih.

**Napomena o dve „smeše“ težina** (premešteno ovde po predlogu, da se ne mešaju): u zvučniku i u G_X (eksplicitna formula) težina prostog je **ln p/√p**, koja raste do p ≈ 7. U kontrakciji i talasima Σ² (tabela „ko steže“) težina je **~ ln²p/p²**, pa tamo dominira dvojka.

**Ostale primedbe:** predlog da se granica G1 zapiše kao X ≈ (T/2π)^c sa fitovanim c, i da se README podeli na dva fajla (rezultat i prsten, torus, zvuk), nije urađen; to je uredničko pitanje, ostavljeno Srećku. „Zvuk nule“ i „zvuk iz ponora“ su Srećkovi nazivi, a ne standardni termini.

## V4: kada se par razdvaja, exp(2π/d)? (16. dec, predlog Perplexity-ja) (`parovi_v4.py`)

**Predviđanje (Claude, zapisano u razgovoru pre računa):** par nula na razmaku d razdvaja se tek kad je X ≳ exp(2π/d), a zbog Fejerovog utišavanja stvarni prag je verovatno 2–3 puta veći. Konkretno: kod X = 10⁷ razdvojeni su parovi kod 415 i 540, a 963 je na granici; kod X = 10⁸ i 963 i 728, a 564 je na granici, dok tri najtešnja para nisu razdvojena.

**Kriterijum (izabran pre računa):** par je razdvojen ako u njegovoj okolini postoje dva lokalna maksimuma G_X, svaki bliži svojoj nuli nego onoj drugoj. Mreža je 0,002, a uzeti su svi stepeni prostih do X (za X = 10⁸ oko 5,8 miliona članova).

| γ | d | exp(2π/d) | d·ln X/2π kod 10⁶ / 10⁷ / 10⁸ | X = 10⁶ | X = 10⁷ | X = 10⁸ |
|---|---|---|---|---|---|---|
| 415,02 | 0,436 | 1,8·10⁶ | 0,96 / 1,12 / 1,28 | DA | DA | DA |
| 540,21 | 0,419 | 3,3·10⁶ | 0,92 / 1,07 / 1,23 | DA | DA | DA |
| 963,57 | 0,385 | 1,2·10⁷ | 0,85 / 0,99 / 1,13 | DA | DA | DA |
| 728,41 | 0,354 | 5,2·10⁷ | 0,78 / 0,91 / 1,04 | ne | DA | DA |
| 564,51 | 0,345 | 8,1·10⁷ | 0,76 / 0,89 / 1,01 | ne | DA | DA |
| 630,47 | 0,331 | 1,8·10⁸ | 0,73 / 0,85 / 0,97 | ne | DA | DA |
| 947,08 | 0,313 | 5,3·10⁸ | 0,69 / 0,80 / 0,92 | ne | ne | DA |
| 750,97 | 0,311 | 6,1·10⁸ | 0,68 / 0,80 / 0,91 | ne | ne | DA |

- **V4: PALO, i to u suprotnom smeru.** Parovi se razdvajaju 5 do 18 puta **ranije** nego što exp(2π/d) kaže, a ne 2 do 3 puta kasnije.
- **Ali oblik pravila stoji, sa izmerenim faktorom.** Svi razdvojeni slučajevi imaju d·ln X/2π ≥ 0,85, a svi nerazdvojeni ≤ 0,80, na sve tri visine X, bez izuzetka. Prag je **c ≈ 0,82**: par na razmaku d se razdvaja kad je X ≳ exp(2π·0,82/d).
- **Ograda (greška u postavci):** ovaj kriterijum (bilo koja dva lokalna maksimuma) blaži je od detektora u glavnom eksperimentu (istaknutost ≥ 0,5·sd). Zato su kod X = 10⁶ tri para „razdvojena“ ovde, a „nenađena“ u V2. Moć razlučivanja zavisi od toga šta se računa kao vrh: **slab vrh se pojavi oko 0,82·2π/ln X, a jasno istaknut tek oko 2π/ln X.**
- **Provera brojki iz V2** (primedba Perplexity-ja): odnosi 0,24–0,31 i razmaci 0,3106–0,4361 su tačne vrednosti iz izlaza `provera_ppl.py`. Usklađivanje nije bilo potrebno.


## Zeta naspram ritma 210 (16. dec 2026, Srećkova ideja) (`ritam_210.py`, `faza_ritma.py`)

![ritam](ritam_210.png)

**Pitanje (Srećko):** obrazac deljivosti sa 2, 3, 5, 7 ponavlja se na svakih 210 = 2·3·5·7 brojeva. Da li se zeta poklapa sa tim ritmom?

**Kako ritam ulazi u zetu (standard).**

ζ(s) = [∏_{p = 2, 3, 5, 7} 1/(1 − p^(−s))] × Σ n^(−s) po n bez delioca 2, 3, 5, 7

Drugi činilac je zbir samo po **48 slobodnih mesta** u svakom krugu od 210. Na liniji ½ svaki od četiri faktora je periodičan u t, sa periodom 2π/ln p (9,06; 5,72; 3,90; 3,23). Ti periodi se nikad ne poklope (Borov torus). Faktori **nemaju nula** na liniji, jer je |1 − p^(−½−it)| ≥ 1 − 1/√p > 0, pa su **sve nule zete tačno nule zbira po 48 mesta**.

**Zeta je Furijeova transformacija na množenju (Srećko: „liči mi na Furijea“ — tačno).** Σ n^(−½)·e^(−it·ln n) je Furijeov red u promenljivoj ln n (Melinova transformacija). Logaritam pretvara množenje u sabiranje, pa ritam 2, 3, 5, 7 sa brojevne prave u t postaje niz frekvencija k·ln p:

ln R(t) = Σ_p Σ_k p^(−k/2)·cos(k·t·ln p)/k,  R(t) = |∏_{p ≤ 7} 1/(1 − p^(−½−it))|

To je doslovno Furijeov red ritma. Zeta i ritam 210 se ponašaju kao signal i (deo) njegovog spektra.

**Predviđanja (Claude, zapisana u razgovoru pre računa):**
- **R1:** korelacija ln|ζ(½+it)| i ln R(t) na t od 1000 do 10 000 je između 0,4 i 0,8;
- **R2:** R(t) u nulama je raspoređen kao R(t) uopšte (ritam ne pomera nule);
- **R3:** najviši talasi zete na t od 10 do 100 padaju tamo gde je R visok.

**Rezultati:**
- **R1: POTVRĐENO**, korelacija **0,63**. Na slici se talas zete kreće unutar omotača ±R(t).
- **R3: POTVRĐENO.** Svih 5 najviših talasa (t ≈ 45,6; 63,1; 73,8; 81,1; 90,7) pada gde je R u gornjih 8 % svojih vrednosti.
- **R2: PALO.** U 9493 nule (t od 1000 do 10 000) srednja vrednost ln R je −0,24, a uopšte 0,00 (KS p < 0,001). **Nule se češće javljaju gde je ritam slab.**

**Objašnjenje za R2: faza ritma (F1–F3).** Broj nula do visine t je N(t) = θ(t)/π + 1 + (1/π)·arg ζ(½+it), a arg ζ = φ_R(t) + faza zbira po 48 mesta. Za faktor jednog prostog važi tačna veza: ln|f| = Σ_k a^k·cos(kωt)/k, a d(arg f)/dt = −ω·Σ_k a^k·cos(kωt) (a = p^(−½), ω = ln p). **Gde je faktor najveći, faza najbrže opada, pa se nule proređuju.**

**Predviđanja (zapisana pre računa):** lenjir je podeljen na prozore dužine 2. U svakom se broje nule i oduzima glatki deo θ/π, pa ostaje „višak nula“, koji se poredi sa promenom faze ritma Δφ_R/π u istom prozoru (999 508 nula, t do 6·10⁵, 299 949 prozora).
- **F1:** višak nula i Δφ_R/π su pozitivno korelisani;
- **F2:** nagib je između 0,8 i 1,2, ako je faza zbira po 48 mesta nezavisna od ritma;
- **F3:** u prozorima sa najviših 10 % R višak je negativan.

**Rezultati:**
- **F1: POTVRĐENO**, korelacija **0,66**. Samo 2, 3, 5 i 7 objašnjavaju oko 44 % kolebanja broja nula po prozoru dužine 2.
- **F2: POTVRĐENO**, nagib **1,003 ± 0,002**.
- **F3: POTVRĐENO.** Gde je ritam na vrhu, višak je −0,761 (faza predviđa −0,760). Gde je najniži, višak je +0,659 (faza predviđa +0,659).

**Šta je ovde novo, a šta ne.** Da višak ide sa fazom sledi iz same formule za N(t), pa je to delimično tautologija. Netrivijalan je **nagib tačno 1**: faza zbira po 48 slobodnih mesta je **nezavisna** od faze ritma 2, 3, 5, 7. Faze se samo sabiraju, kao nezavisni signali. To je poznata nezavisnost Ojlerovih faktora (Bor, Selberg), ovde izmerena na milion nula.

**Zaključak:** ritam 210 je čista Euklidova aritmetika (deljivost), a zeta se kreće u njegovom okviru. On je **omotač** zete: diktira visine talasa (R1, R3) i preko faze lokalnu gustinu nula (F1–F3), ali ne određuje gde je koja nula. Nule su u rupama okvira.

```bash
python ritam_210.py ../milion/scan_milion.npz    # R1-R3 i slika (nekoliko sekundi)
python faza_ritma.py ../milion/scan_milion.npz   # F1-F3 (oko 1 s)
```

## Kada se ritam ponovo „upali“ (16. dec 2026, Srećkova ideja) (`ritam_paljenje.py`)

**Srećkova slika:** ritam 2, 3, 5, 7 se „upali“ i drži zetu kao motor; pitanje je kada se ponovo upali, „čekaj, pa opet“.

**Na brojevnoj pravoj** korak se ne menja: za 2, 3, 5, 7 je uvek 210. Uključivanjem sledećih prostih korak raste: 2310 (sa 11), 30 030 (sa 13), 510 510 (sa 17). To su primorijali.

**Na lenjiru zete** u t = 0 sva četiri ritma su u istoj fazi, pa je R(0) = ∏ 1/(1 − p^(−½)) = **23,49**, najveća moguća vrednost: „paljenje“ u prstenu. Posle toga se faze razilaze, a pošto su ln 2, ln 3, ln 5 i ln 7 nesamerljivi (posledica jedinstvene faktorizacije), nikad se više ne slože tačno, nego samo približno (Kroneker).

**Predviđanja (zapisana pre računa, iz simulacije na torusu sa nezavisnim fazama):**
- **K1:** prvi ponovni prelaz praga 10, 15, 18, 20 oko t ≈ 60, 370, 1300, 4000, do faktora 2–3;
- **K2:** svaki viši prag dolazi 3–4 puta kasnije od prethodnog;
- **K3:** R(0) se nikad ne dostiže, ali se rekordni vrhovi približavaju;
- **Z1:** nedostatak 1 − R/R(0) na rekordima opada kao t^(−2/3) (Dirihleova simultana aproksimacija za četiri ritma: greška faza ε ~ t^(−1/3), nedostatak ~ ε²), nagib −0,67 ± 0,2.

**Ispravka tokom računa:** prvo pokretanje je merilo prelaz od t = 0,01, dok je R još na početnom vrhu, pa je javilo besmislen prelaz. Sada se meri posle silaska sa početnog vrha.

| prag R | predviđeno | izmereno |
|---|---|---|
| 10 | ~60 | 171,5 |
| 15 | ~370 | 897,6 |
| 18 | ~1300 | 1549,8 |
| 20 | ~4000 | 1549,8 |

| t (rekord) | R | od R(0) |
|---|---|---|
| 1 549,93 | 22,397 | 95,3 % |
| 28 327 | 22,964 | 97,7 % |
| 105 731 | 23,011 | 97,9 % |
| 166 383 | 23,316 | 99,2 % |
| 768 815 | 23,394 | 99,6 % |
| 935 198 | 23,478 | 99,9 % |
| 2,04·10⁷ | 23,484 | 99,96 % |
| 5,17·10⁷ | 23,490 | 99,99 % |
| 1,52·10⁸ — 4,77·10⁸ | 23,490–23,492 | 99,99 % |

- **K1: POTVRĐENO.** Svi prvi prelazi su u okviru faktora 3 od procene.
- **K2: PALO.** Pragovi ne dolaze ravnomerno. Na **t ≈ 1549,93** ritam se odjednom skoro potpuno upali (R = 22,4, 95 % početnog) i preskoči i 18 i 20 u istom trenutku. Ponovno paljenje je **događaj**, a ne postepen rast. U tom t su sva četiri ritma skoro tačno u fazi: dvojka je napravila 171 pun krug, trojka 271, petica 397, a sedmica 480.
- **K3: POTVRĐENO.** Rekordi se sve više približavaju R(0), a nikad ga ne dostignu.
- **Z1: POTVRĐENO.** Nagib log(1 − R/R(0)) prema log t na 11 rekorda od t = 1550 do 4,8·10⁸ je **−0,615 ± 0,049** (predviđeno −0,67). *Ograda:* rekordi nisu nezavisne tačke, pa je stvarna greška nagiba verovatno veća.

**Zaključak:** na lenjiru zete nema stalnog koraka kao 210 na brojevnoj pravoj, nego **naizmenična paljenja na sve većim rastojanjima, svako preciznije od prethodnog**, po zakonu nedostatak ~ t^(−2/3). Trenuci paljenja nisu slučajni, nego se mogu tačno izračunati: to su t u kojima su t·ln p/2π za p = 2, 3, 5, 7 istovremeno skoro celi brojevi. Zbog jedinstvene faktorizacije postoji period 210 na brojevnoj pravoj, i zbog iste te faktorizacije nema perioda na lenjiru zete.

**Isto pitanje drugde (iz razgovora; standardne činjenice):**
- **Kolacova hipoteza (3n + 1):** motor dvojke i trojke (×3 + 1, ÷2). U proseku ×¾ po ciklusu, pa nizovi opadaju (heuristika; Tao 2019: „skoro svi“ nizovi). Netrivijalan ciklus bi zahtevao 2^a ≈ 3^b, a to je isto „skoro poklapanje faza“ ln 2 i ln 3. Time su isključeni kratki ciklusi (Štajner; Simons i de Veger). Srećkov „predah“: krug 1 → 4 → 2 → 1, iz koga se ne izlazi. Na pozitivnoj strani poznat je samo taj krug (provereno do oko 2⁷¹), na negativnoj tri (počinju sa −1, −5, −17), a **0 je nepomična tačka** (0/2 = 0). Isto pravilo se sa dve strane nule ponaša nesimetrično.
- **Muzika:** 12 kvinti (3/2) daju skoro tačno 7 oktava, 3¹² ≈ 2¹⁹; razlika od oko 1,4 % je pitagorejska koma. Najbolja poklapanja daje razvoj log₂3 u verižni razlomak: 2/1, 3/2, 8/5, **19/12**, 65/41, 84/53, … Otuda 12 tonova (19/12), a skale od 41 i 53 tona su precizniji sistemi.
- **Oba su motori frekvencija, ali različiti motori** (Srećko: *„it's freakin frequency“*). Isto gorivo, nesamerljive frekvencije prostih brojeva, druga konstrukcija: kod zete se ritmovi sabiraju (faze se linearno slažu, izmereno nagibom 1,003), a kod Kolaca se dvojka i trojka smenjuju po pravilu koje zavisi od samog broja, pa je dinamika nelinearna. Zeta (faze ln p), Kolac (2^a naspram 3^b) i muzika (koma) su tri pojave istog pitanja: koliko blizu mogu da se slože frekvencije prostih brojeva, a da se nikad ne slože tačno.
- **Svaki motor ima svoj ritam i svoj predah** (Srećko). Predah nije gašenje, nego drugo stanje istog kretanja:
  - **zeta:** predah je kad je ritam 2, 3, 5, 7 nizak, između paljenja. Tada **nula ima više** (F3: +0,66 po prozoru dužine 2), pa je predah ritma vreme najveće aktivnosti nula;
  - **Kolac:** predah je krug 1 → 4 → 2 → 1 (tri kruga na negativnoj strani), a potpuni mir je 0;
  - **muzika:** predah je pauza, ali i koma, ono malo što ostane neusklađeno posle 12 kvinti, pa skala mora da „diše“ (temperovanje).
- **„Entropija motora“ (Srećko) i Poenkareov povratak (standard).** U trenutku paljenja (t = 0) sve četiri faze su poravnate: najveći red. Posle se faze razilaze i ravnomerno raspoređuju po torusu (Vejlova ravnomerna raspodela), i u tom stanju „nereda“ motor provodi skoro sve vreme. Ponovna paljenja su retki trenuci kada se red nakratko vrati. To je **Poenkareov povratak**: sistem koji se kreće bez gubitka vraća se proizvoljno blizu početnog stanja, ali sve ređe što treba da bude bliže. Izmereni zakon 1 − R/R(0) ~ t^(−2/3) je zakon vremena povratka za ovaj motor. *Ograda:* „entropija“ je ovde slika (rasutost faza), a ne termodinamička entropija u strogom smislu.

```bash
python ritam_paljenje.py    # oko 3 min
```

## Kolacov i Rimanov talasni motor (18. dec 2026, Srećkova igra) (`kolac_riman_osciloskop.html`)

Interaktivna stranica (otvara se u pregledaču, sa zvukom) koju je napravio Srećko: „nešto sam se sprdao“. Dva motora se čuju zajedno, a osciloskop ih crta uživo:
- **Kolacov motor:** visina tona prati broj na putanji (≈ log₂ n). Na 1 je **predah**, a zatim kreće novi talas od N + broj koraka prethodne runde. To je Srećkovo pravilo „odušak, pa ponovno paljenje“; nije deo Kolacove hipoteze.
- **Rimanov dron:** zbir sinusa frekvencija 110·ln n, sa amplitudama Λ(n)/√n, za n ≤ 49 (prosti i njihovi stepeni). Vreme u zvuku igra ulogu visine t na kritičnoj liniji, pa je to strana prostih iz eksplicitne formule, „zvučnik“ iz `zvucnik_2357.wav`, samo sa više prostih.

Claude-ove ispravke Srećkove prve verzije:
1. Amplitude drona su bile 1/√p, pa je najglasnija bila dvojka. Po eksplicitnoj formuli amplituda je ln p/√p, pa je najglasnija **sedmica** (0,735; zatim 11, 5 i 13). Dodati su i stepeni prostih (4, 8, 9, 16, 25, 27, 32, 49).
2. Posle „Zaustavi“ i ponovnog „Pokreni“ dron je ostajao nem. Ispravljeno.

*Ograda:* dva motora se ne utiču međusobno, nego samo zvuče zajedno. Stranica je ilustracija („oba su motori frekvencija, ali različiti motori“), a ne merenje.

### Bend: Kolac i Riman u ulogama (`kolac_riman_bend.html`)

Nastavak iste igre, na Srećkovu ideju: Kolac kao **ritam sekcija (bubanj)**, a Riman kao **ambijent, pozadinska melodija**. Stranica dozvoljava i obrnute uloge, pa svaki deo može biti ritam, melodija ili ambijent:
- **Kolac kao bubanj:** n/2 je bas-bubanj, 3n+1 je doboš, a 1 je činela i predah, posle kog kreće novi talas od N + broj koraka. **Kolac kao melodija:** visina tona prati log₂ n, na izabranoj lestvici.
- **Riman kao ritam:** prvih 2000 nula (Odlyzko), raspoređenih po odmotanoj visini, pa je u proseku jedna nula po taktu, ali sa stvarnim razmacima. Kratki razmaci (< 0,5) zvuče kao činelica, duži kao tom. Pošto se nule odbijaju (GUE), ritam je neravan, ali se ne zgušnjava. To je ista osobina koju smo merili kao kontrakciju, ovde pretvorena u zvuk. **Riman kao melodija:** svaka nula je jedna nota; razmak do sledeće nule određuje visinu i trajanje. **Riman kao ambijent:** dron prostih, Λ(n)/√n na 110·ln n.

Srećkova ocena posle prvog slušanja: „ovo još i zvuči“. *Ograda* je ista kao gore: motori se ne utiču međusobno, a stranica je ilustracija, ne merenje. Claude je stranicu proverio u Chrome-u bez ekrana (headless; bez grešaka, brojači idu očekivanom brzinom), ali sam zvuk nije mogao da čuje.

### Slušajte zeta funkciju (`zeta_slusaj.html`, 18. dec 2026)

Srećko je na osciloskopu bend stranice video uzanu prugu oko sredine i pitao da li je to 1/2. **Nije:** pruga je bila samo jačina zvuka iz koda, a ta stranica uopšte ne zna za realni deo nula. Da bi se 1/2 zaista videla i čula, napravljena je posebna stranica (Srećkov naziv: „Slušajte zeta funkciju“; link je na vrhu bend stranice):
- Signal je F(t) = e^{iθ(t)}·ζ(σ + it). Ton od 220 Hz dobija jačinu Re F (levi kanal) i Im F (desni kanal), a σ se bira klizačem.
- **Na σ = 1/2** F je realan (Hardijeva Z(t)): desni kanal je nem, a levi **u svakoj nuli prolazi kroz tišinu**, uz klik. **Van linije** javlja se Im, i |ζ| ne pada na nulu, pa nema ni tišine ni klika.
- Ravan Re–Im: na 1/2 tačka klizi po pravoj kroz 0; van linije pravi petlje oko nje.

**Provera (Chrome bez ekrana, šest prozora t ∈ [56, 509], N = ⌊√(t/2π)⌋ stalno u prozoru):**

| σ | prolazi kroz 0 | najmanje \|ζ\| |
|---|---|---|
| 0,50 | 17, 27, 38, 49, 60, 73 = **264**, tačno koliko i pravih nula (Odlyzko) | 0,000 |
| 0,45 | 0 | 0,066–0,086 |
| 0,55 | 0 | 0,055–0,069 |
| 0,30 | 0 | 0,33–0,50 |

Bez Riman–Zigelovog popravnog člana u dva prozora fale po dve nule (36 od 38 i 71 od 73); sa njim se sve poklapa. **Ograde:** da je Z(t) realna na 1/2 je teorema (funkcionalna jednačina) i važi za svako t. Rimanova hipoteza je tvrdnja da |ζ| pada na nulu *samo* na liniji, a ovde je to prikazano samo u šest prozora, kao ilustracija. Vrednosti van linije su približne (približna funkcionalna jednačina, χ po Stirlingu, isti popravni član kao na liniji).

Usput ispravljeno na bend stranici: početna nula veća od 2000 (Srećko je uneo 9000) tiho je skakala na kraj liste. Sada se ograniči na 1999, uz poruku.
