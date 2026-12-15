# kapric/prosti_u_nule — prosti brojevi pokazuju gde su nule

*Ideja: Srećko Jovančević (15. decembar 2026): „zar ne bih mogao da odredim dijapazon prostih brojeva, odnosno granicu, i da mi samo prosti brojevi pokažu gde su nule?“ Kod, predviđanja i provera: Claude (Anthropic, Claude Opus 5.5).*

![prosti u nule](prosti_u_nule.png)

## Šta je ovo

Rimanova eksplicitna formula radi u oba smera: nule zete određuju raspored prostih, a prosti određuju gde su nule. Ako se uzmu samo prosti brojevi i njihovi stepeni do granice X, funkcija

  G_X(t) = −Σ_{n ≤ X} Λ(n) · n^(−1/2) · cos(t · ln n),  gde je Λ(p^k) = ln p,

ima vrhove na visinama t = γ nula zete ½ + iγ. **Ovo je poznat rezultat** (eksplicitna formula viđena „unazad“, prikazano npr. kod Mazura i Štajna, *Prime Numbers and the Riemann Hypothesis*), a ne otkriće. Ovde je proveren na našim nulama (`../milion/`, uporedo sa Odlizkovom tabelom), sa unapred zapisanim predviđanjima.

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

- **Granica postoji, ali nije zid, nego otvor sočiva.** Nule počinju da se razaznaju oko X ≈ T/2π, a za skoro sve treba X mnogo veće (za T = 100 dovoljno je X ≈ 300; za T = 1000 i X = 10⁶ ostaje 8 od 648 nenađenih, verovatno tesni parovi).
- **Kako se granica seče, jednako je važno kao i gde.** Naglo sečenje pravi lažne nule, a postepeno ih uklanja.
- Prosti brojevi i nule nose istu informaciju: od prostih do 10⁴ dobija se položaj prvih 29 nula sa greškom oko 0,002.

## Pokretanje

```bash
python prosti_u_nule.py --nule ../milion/scan_milion.npz           # prvi pokušaj (oštar rez)
python prosti_u_nule.py --nule ../milion/scan_milion.npz --fejer   # drugi pokušaj
```
Oko 30 s po pokretanju. `scan_milion.npz` se dobija iz `../milion/` (`scan_delovi.py --t-max 600000`).
