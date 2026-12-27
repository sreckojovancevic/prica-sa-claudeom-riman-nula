# Broj 67 u decimalama π (26. dec 2026)

Povod: TikTok, devojka izgovara 300 decimala π i primećuje da se 67 ponavlja. Pitanja i slike (stepenice, kvadranti, ogledalo, smer, osmica, referentna tačka 22.071.977) su Srećkove, a račun, kod i ograde Claude-ove. Sve je provereno pokretanjem.

## 1. Koliko puta i gde

U prvih 10.000 decimala π broj 67 se pojavljuje **101 put** (očekivano ~100). Prva pojava je na **98.** decimali (…3421170**67**9…), druga na 234, treća na 350. U drugih 10.000 decimala ima ih 90, a poslednja u prvih 10.000 je na 9998 (…75**67**8…), dok je sledeća odmah na 10.003.

## 2. Stepenice: π prema Rimanu (`pi67_riman.py`)

![](pi67_riman.png)

Stepenice broja pojava 67 i Rimanove stepenice N(t) (isti broj stepenika, 101 nula do t ≈ 238) izgledaju slično, ali to važi za svaku brojačku funkciju. Bez glatkog trenda razlika je jasna:

| odstupanje od trenda | rasipanje | nagib Furijeovog spektra | ritam |
|---|---|---|---|
| 67 u π | 1,8 | −2,06 (braon šum, slučajna šetnja) | nema |
| Riman, S(t) | 0,4 | +0,80 | vrhovi na 26, 42, 61, 74 = **prosti 2, 3, 5, 7** (T·ln p / 2π) |

Rimanov ostatak „svira“ proste brojeve (eksplicitna formula), a 67 u π ne svira ništa: razmaci su od 2 do 593, srednji 99, rasipanje 95 (geometrijska raspodela, bez memorije), autokorelacija razmaka ispod praga, nijedan period iznad slučaja.

## 3. Krug, kvadranti, ogledalo i smer (`pi67_krug.py`, `pi67_smer.py`)

![](pi67_krug.png)

Kvadrant = 10.000 decimala, ceo krug 40.000: **101, 90, 98, 109** pojava (hi-kvadrat p = 0,60). Q1 i Q2 kao ogledalo: 12 parova na ogledalnom mestu (±5), slučajno 10 ± 3. Pokrivenost: 398 pojava × 2 cifre = 796 od 40.000, odnosno **1,99 %**; jedna 67 je 0,018° luka, na krugu obima 10 cm oko 5 µm.

![](pi67_smer.png)

Isti crtež u oba smera iscrtavanja: kvadranti se razmene (Q1↔Q4, Q2↔Q3), a od 398 crtica poklapa se 19 (slučajno 15 ± 5). **Operacija ogledanja je simetrična, a sadržaj nije invarijantan.** *(Srećkova poenta: „poenta je to što nije simetrično“.)*

## 4. Zbir cifara 8 i osmica (`pi_zbir8.py`, `pi_unutra.py`)

Srećkov broj 22071977 ima zbir cifara 35 → **8**. U 22 miliona decimala osmocifrenih nizova sa numerološkim zbirom 8 ima 11,105 % (očekivano 1/9), a sa zbirom tačno 8 ima **1418** (očekivano 1420; prvi na 853. decimali, 01000313).

![](pi_zbir8.png)

Na lemniskati (∞) petlje su popunjene 704 : 714, ali **oblik osmice daje izabrana kriva, ne π**. Unutar kruga (ugao = pozicija, udaljenost = razmak do sledeće) i 67 i zbir 8 daju okrugao oblak, bez petlji:

![](pi_unutra.png)

## 5. Referentna tačka 22.071.977 (`pi67_od_tacke.py`)

Na 22.071.977. decimali je 7, a odmah iza počinje 67 (šansa 1 %). U sledećih 40.000 decimala: **104, 94, 110, 70** po kvadrantu (p = 0,02). Prazan Q4 je jedini rezultat večeri ispod 5 %, ali posle desetak testova jedan takav se očekuje slučajno; **otvorena opaska, ne zaključak** (proverava se na sledećih 40.000 ili na drugoj tački). Osmice nema ni ovde.

![](pi67_od_tacke.png)

## 6. Zaključak

π je za 67 (i za zbir 8) **savršeno ravnomeran i bez ritma**, kao beli šum: koliko god da se traži, daje tačno onoliko koliko slučaj predviđa. Ritam ima samo Rimanov ostatak, i to ritam prostih brojeva. *(Srećko: „ispadne da je π dosadan, i to beskonačno“.)* Da je π normalan broj se opaža kroz trilione cifara, ali nije dokazano.

## Greške i ispravke

- Claude je spisak pozicija od 78. pojave sklopio iz razmaka umesto direktno iz π i dao pogrešne brojeve; ispravljeno posle Srećkove tabele (8, 11, 11, 12, 10, 10, 8, 11, 10, 10 po hiljadama i poslednja pojava na 9998).
- U prikazu cifara oko 9998 Claude je jednom upisao 67 dva puta; stvarno je …525637 5**67**8 56**67**22….
- 6 + 7 = 13 → 4, a ne 8: osmica dolazi od broja 22071977, ne od 67.

## Autori

**Srećko Jovančević**: pitanja, ideje stepenica, kvadranata, ogledala, smera, osmice i referentne tačke, tabela po blokovima. **Claude** (Anthropic, Claude Opus 5.5): račun, kod, grafici, statistički testovi i ograde.

Pokretanje: `pip install mpmath numpy scipy matplotlib gmpy2 python-flint`, pa `python3 <skript>.py`.
