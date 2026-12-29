# π, zeta i dva omotača (21–23. dec 2026)

Pitanja i slike su Srećkove, a račun, kod i ograde Claude-ove. Sve je provereno pokretanjem, i kod Claude-a i na Srećkovom računaru (Felix).

## 1. Ponavljanja u decimalama π (`nestookoPi.py`)

Decimale π su razvijene duž ispravljene kružnice, a pik je postavljen na svako mesto gde se cifra ponovi bar 3 puta (Srećkova ideja i funkcije, Claude dodao pokretanje i kontrolu).

| dužina niza | π (100 000 decimala) | slučajne cifre | očekivano |
|---|---|---|---|
| 3 | 814 | 834 | ~810 |
| 4 | 81 | 79 | ~81 |
| 5 | 10 | 5 | ~8 |
| 6 | 1 (999999 na 762. decimali, Fajnmanova tačka) | 0 | ~0,8 |

π se po ponavljanjima ne razlikuje od slučajnih cifara. *Ograda:* položaj pika na kružnici je samo dogovor, jer je indeks cifre razvučen na dužinu luka. Ponavljanja zavise od baze 10: u drugoj bazi nema iste Fajnmanove tačke.

## 2. π i nule zete (`nestookoPi_zeta.py`)

| provera | rezultat |
|---|---|
| ζ(2) = π²/6, ζ(4) = π⁴/90 | tačno na 20 decimala (Ojler 1734): π je u zeti kao **pravilo** |
| decimale visina 5000 nula prema decimalama π, cifra po cifra | 10,18 % poklapanja (slučaj 10 %): nema veze |
| udeo malih razmaka (< 0,25) | nule zete **0,94 %** (odbijanje, GUE ~1,6 %); pikovi u π **18,2 %**, slučajne cifre 18,9–22,9 % (Poisson ~22 %) |

Ritmovi su suprotni: nule se odbijaju, a ponavljanja u π padaju nasumično.

## 3. Dva omotača i šum između njih

- **Omotač od malih prostih (ritam 210):** faktori zete za 2, 3, 5, 7 (`../prosti_u_nule/README.md`, „Zeta naspram ritma 210“). Diktiraju visine talasa i lokalnu gustinu nula, ali ne i gde je koja nula.
- **Omotač od „beskonačnog prostog“ (π i Γ):** u ξ(s) = ½ s(s−1) π^(−s/2) Γ(s/2) ζ(s) faktor π^(−s/2) Γ(s/2) je Ojlerov faktor arhimedovskog mesta (Tejtova teza, 1950). On uklanja trivijalne nule (sin(πs/2) u funkcionalnoj jednačini), ispravlja rast i daje ogledalo ξ(s) = ξ(1−s), ali ne određuje gde su Rimanove nule. *(Srećkova slutnja: „π deluje kao omotač, kao ritam 210“; tačna je u ovom smislu.)*
- **Šum između omotača i zete:** svi ostali prosti (11, 13, …), od kojih je svaki rotacija e^(−it·ln p). Oni se ponašaju kao nezavisni slučajni okreti (Bor–Jesen), a log|ζ(½+it)| je približno Gausov šum sa rasipanjem ½·log log t (Selberg). Nule su mesta gde taj šum **preokrene** omotač: amplituda dodirne nulu, a faza skoči za π. Omotač se nikad ne poništava, jer Γ nema nula (ispravka 29. dec, vidi odeljak 6).

## 4. Kako zvuči taj šum (`ostatak_zvuk.py`, `pi_zvuk.py`)

| zvuk | nagib spektra snage | vrsta šuma |
|---|---|---|
| ostatak zete: Σ cos(t ln p)/√p za proste 11 … 5·10⁶ | **−1,04** | ružičasti (1/f) |
| decimale π, jedna cifra po uzorku | **0,00** | beli |

**Izvođenje pre merenja:** frekvencija talasa je ln p, a snaga 1/p. Prostih oko frekvencije f ima ~eᶠ/f po jedinici, pa je snaga po jedinici frekvencije (eᶠ/f)·e⁻ᶠ = 1/f. Integral daje log log t, isto kao Selbergov zakon. Merenje se slaže sa izvođenjem.

Zeta zvuči ružičasto, kao more ili vodopad, a decimale π belo, kao sneg na starom televizoru.

> 🔊 **Poslušaj** (otvara se u pregledaču):
> - [**ostatak_zete.wav**](https://raw.githack.com/sreckojovancevic/prica-sa-claudeom-riman-nula/main/kapric/pi/zvuk/ostatak_zete.wav): zeta van omotača 210, ružičasti šum, duboko kao more (100–643 Hz, jer ln p raste sporo)
> - [**decimale_pi.wav**](https://raw.githack.com/sreckojovancevic/prica-sa-claudeom-riman-nula/main/kapric/pi/zvuk/decimale_pi.wav): 352 800 decimala π, jedna cifra po uzorku. **Zvuči kao sneg na starom televizoru bez signala.** *(Srećkovo zapažanje, 23. dec.)*
> - [beli_sum_isti_opseg.wav](https://raw.githack.com/sreckojovancevic/prica-sa-claudeom-riman-nula/main/kapric/pi/zvuk/beli_sum_isti_opseg.wav): kontrola, beli šum u istom opsegu kao ostatak zete, da se čuje razlika između 1/f i ravnog spektra

**Zašto π zvuči kao televizor.** Sneg na analognom televizoru bez signala je uglavnom toplotni šum prijemnika i atmosfere, a mali deo, često se navodi oko 1 %, je kosmičko pozadinsko zračenje iz ranog svemira. Taj šum ima ravan spektar, kao i decimale π, i zato se po zvuku ne razlikuju. *Ograda:* sličnost je u statistici (oba su beli šum), a ne u poreklu. Decimale π nisu izvor snega, niti kosmičko zračenje nosi cifre π. To je razlika GUE prema Poissonu, samo čujna.

*Srećkova slika (24. dec):* „Ako je ružičasto, možemo reći ljubav.“ Ružičasti šum (1/f) je zvuk živih stvari: otkucaji srca, disanje, reka, muzika. Ako je beli šum prazan kanal, ružičasti je onaj u kome nešto kuca. Zeta zvuči kao ljubav, a decimale π kao televizor koji niko ne gleda. *(Slika, ne tvrdnja. U Lean ne ide.)* *Ograda:* „π decimale kao radijacija“ (Srećko) je slika istog obrasca, savršeno određen zakon čija realizacija izgleda kao šum, a ne isti objekat. U zračenju crnog tela učestvuje π kao broj (Štefan–Bolcman: Γ(4)ζ(4) = π⁴/15), a ne njegove decimale.

## 5. Zvuk ranog svemira (`cmb_zvuk.py`)

*Srećkova ideja (24. dec):* ako je deo televizijskog snega zvuk univerzuma, kako zvuči sam univerzum, i da li ima veze sa decimalama π?

Spektar temperature kosmičkog pozadinskog zračenja (CMB) izračunat je programom CAMB, sa parametrima Planck 2018, i pretvoren u zvuk. Multipol ℓ postaje frekvencija ℓ Hz, a snaga je D_ℓ, ista veličina koja se crta na Planckovim graficima. Faze su slučajne, jer je CMB gausovsko slučajno polje.

> 🔊 [**cmb_rani_svemir.wav**](https://raw.githack.com/sreckojovancevic/prica-sa-claudeom-riman-nula/main/kapric/pi/zvuk/cmb_rani_svemir.wav): akustični pikovi na ℓ = **220, 536, 813, 1126, 1421**. Zvučni talasi u vrućoj plazmi, 380 000 godina posle Velikog praska, čuju se kao šumni akord sa dubokim osnovnim tonom.

| zvuk | spektar | potpis |
|---|---|---|
| decimale π | ravan (nagib 0,00) | beli šum, bez strukture |
| ostatak zete | 1/f (nagib −1,04) | ružičasti, šum koji pamti |
| rani svemir | pikovi na 220, 536, 813… | akord, šum sa tonovima |

**Šta pokaz pokazuje.** Univerzum ne zvuči kao decimale π. Svaki od tri šuma ima svoj potpis, pa π nije izvor zvuka univerzuma. **Korelacija** decimala π sa stvarnim snegom ili sa Planckovom mapom neba bila bi nulti test, a očekivani ishod je nula u okviru šuma 1/√N: kosmički fotoni stižu nasumično i ne nose cifre π. Taj test traži prave Planckove mape (nekoliko GB), pa ovde nije urađen.

*Ograde:* preslikavanje ℓ → Hz je izbor; to što prvi pik pada na 220 Hz, odnosno ton A3, posledica je tog izbora, a ne prirode. Ideja zvučnog prikaza CMB-a nije nova; najpoznatije su Big Bang Acoustics M. Whittlea.

```bash
python nestookoPi.py            # 1) ponavljanja (~7 s)
python nestookoPi_zeta.py       # 2) π i nule (pip install mpmath python-flint; ~20 s)
python ostatak_zvuk.py          # 4) ostatak_zete.wav i beli_sum_isti_opseg.wav (numpy)
python pi_zvuk.py               # 4) decimale_pi.wav (pip install gmpy2)
python cmb_zvuk.py              # 5) cmb_rani_svemir.wav (pip install camb)
```

Isti pejzaž u 3D (|ζ| i |ξ| jedno pored drugog, bezdani, stubovi i ogledalo) napravljen je kao posebna stranica u Claude-u i nije deo repoa.

## 6. Spoj: nula kao var omotača i šuma (`gram_spoj.py`, 29. dec 2026)

*Srećkova pitanja:* da li su nule mesta gde prosti poništavaju omotač, ili su u tim trenucima same deo omotača, pa omotač uvek postoji? Ako je nula var (spoj, *weld*), da li ostavlja trag pri oscilaciji, ili se tačka izmesti, ili omotač sam pravi oscilaciju?

**Faktorijel je u zeti.** U ξ(s) = ½ s(s−1) π^(−s/2) **Γ(s/2)** ζ(s) faktor Γ(s/2) je faktorijel (s/2 − 1)!. Njegovi polovi su na mestima trivijalnih nula (−2, −4, …), pa su trivijalne nule otisak faktorijela. Faza iz videa sa Re i Im je faza faktorijela: θ(t) = arg Γ(¼ + it/2) − (t/2) ln π, a iz nje dolazi glatko brojanje, **N(t) = θ(t)/π + 1 + S(t)**: deo θ/π + 1 je od faktorijela, a S(t) od prostih.

**Omotač se ne poništava.** Γ nema nijednu nulu: na kritičnoj pravoj ζ = e^(−iθ)·Z(t), i u nuli je Z = 0, a omotač ostaje netaknut. Reč „poništavanje“ (ranija formulacija u odeljku 3) bila je pogrešna slika.

**Nule su zavarene za mrežu omotača.** Gramove tačke gₙ su mesta gde faza faktorijela pređe nπ, bez ijednog prostog broja:

| prvih 5000 nula | rezultat |
|---|---|
| nula broj n u svom Gramovom polju (gₙ₋₁, gₙ] | **4638 (92,8 %)** |
| prosečan pomak od gₙ | **−0,50 razmaka**, tačno sredina polja |
| najveći pomak | 1,36 razmaka |

Nule nisu iste tačke kao tačke omotača, ali svaka sedi u polju koje je odredio faktorijel, a prosti je pomeraju unutar polja (S(t)). *Ograda:* Gramov zakon nije teorema i na većim visinama sve češće ne važi; u proseku važi tačno, jer S(t) u proseku iznosi nula.

**Dva opisa iste oscilacije.** (1) ζ = e^(−iθ)·Z(t): faza teče glatko, a amplituda Z prolazi kroz nulu iz + u −, kao klatno. (2) ζ = |Z|·e^(i(−θ + π·[Z<0])): amplituda samo dodirne nulu, a **faza u nuli skoči za tačno π**, pa okret pravi omotač. Opisi su matematički isti; razlika je samo gde stoji znak minus. Opis 2 je doslovno Srećkov postulat: **nula je faza.**

**Var bez šava.** Kriva ζ(½+it) prolazi kroz koordinatni početak glatko, jer su sve poznate nule jednostruke (ζ′ ≠ 0): blizu nule ζ(s) ≈ ζ′(ρ)(s − ρ), samo okret i razvlačenje, bez ivice. Šav (prelom krive, skok faze 2π) ostavila bi samo dvostruka nula, a takva nije nađena.

**Spoj tri sloja (odeljak 3):** šum ostalih prostih odlučuje **kada** amplituda pređe nulu, a omotač u tom trenutku preokrene fazu za π. Nula pripada omotaču, koji joj daje polje, i prostima, koji daju tačno mesto u polju: spoj, a ne poništavanje.

*Usput (Srećko, 29. dec):* 0! = 1! = 1, jer je 1 neutralni element množenja, pa je prazan proizvod 1; isto je prazan zbir 0. Kad se ništa ne primeni, ostaje identitet operacije.
