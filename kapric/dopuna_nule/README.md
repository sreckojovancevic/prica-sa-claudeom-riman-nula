# Dopuna nule: Ojler, zbir i proizvod, kutija i težište (1. jan 2027)

Razgovor od jednog prepodneva. Pitanja, okvir i slike su Srećkovi („dopunice nulu, da kažem tako“), a činjenice, račun i ograde Claude-ovi. Sve brojke iz ovog teksta daje [`dopuna_nule.py`](dopuna_nule.py).

## 1. Ojlerov proizvod: pravilo postoji, primenjivo je do granice konvergencije

*Srećko:* pravilo postoji, ali je primenjivo do tačke konvergencije.

ζ(s) = ∏ₚ 1/(1 − p⁻ˢ) apsolutno konvergira samo za **Re(s) > 1**; granica je prava Re(s) = 1 (apscisa konvergencije, prava, a ne tačka). Levo od nje funkciju nosi **drugo pravilo**, analitičko produženje i funkcionalna jednačina. Tu je princip ograničene primenljivosti doslovna matematička činjenica: pravilo po prostim brojevima važi bez granice, a primenjuje se do prave konvergencije, i kad ono stane, preuzima drugi nosač.

- Desno od Re(s) = 1 ζ nema nula: **konvergentan** beskonačan proizvod činilaca različitih od nule nije nula. (Bez konvergencije to ne važi: proizvod beskonačno mnogo brojeva manjih od 1 može da teži nuli.)
- Funkcionalna jednačina preslikava s ↦ 1 − s, pa za Re(s) < 0 ζ(s) izražava preko ζ(1 − s), gde proizvod važi; zato su levo samo **trivijalne nule** (−2, −4, …), od sinusa, a ne od prostih.
- Na samoj granici, Re(s) = 1 (i odrazom Re(s) = 0), nula nema; to je teorema o prostim brojevima (Adamar i de la Vale-Pusen, 1896).

**Preciznije:** kritična traka 0 < Re(s) < 1 je **jedino mesto do koga ne dopire proizvod**, ni direktno ni preko ogledala funkcionalne jednačine. *Ograda:* to je potreban, a ne dovoljan uslov; argument kaže gde nule ne mogu biti, a ne da su na Re(s) = ½ (to ostaje RH). Otvoreno je i da li proizvod, pravilno normalizovan, ostavlja trag na kritičnoj pravoj (Duboka Rimanova hipoteza, Goldfeld, Konrad, oko 2005).

## 2. 2 + 2 je zbir: proizvod ne ume da poništi, zbir ume

*Srećko:* zastao sam, zapelo mi je razmišljanje: 2 + 2 je zbir. Ne sporim −2 + 2 = 0. Ali sabiranje može da bude iskazano i množenjem.

- **Proizvod ne može biti nula, zbir može.** 2 · 2 nikad nije 0, a 2 + (−2) jeste; nula zbira nastaje **poništavanjem**, kao dva talasa u protivfazi.
- U traci ζ nosi **zbir koji konvergira**, Dirihleova eta: η(s) = 1 − 1/2ˢ + 1/3ˢ − …, ζ(s) = η(s)/(1 − 2¹⁻ˢ), za Re(s) > 0. Rimanove nule u traci su tačno nule eta-zbira; imenilac se poništava samo na pravoj Re(s) = 1. Provera: |η(ρ₁)| ≈ 10⁻³⁰ u prvoj nuli ρ₁ = ½ + 14,1347…i.
- **2 + 2 nikad nije 0: treba faza.** Na realnom delu trake (0 < s < 1) eta je uvek pozitivna (najmanja vrednost na mreži 0,01…0,99 je 0,502), pa ζ tamo nema nula; sam znak ± nije dovoljan. Nule dolaze tek sa imaginarnim delom t, kad svaki član n⁻ˢ = n⁻σ·e^(−it·ln n) dobije svoju fazu i okreće se svojom brzinom ln n. Nula je **ravnoteža faza**, a ne odsustvo vrednosti: postulat „0 je faza“ u doslovnom obliku.
- **Zbir jeste proizvod.** Ojlerov proizvod je jednakost Σₙ 1/nˢ = ∏ₚ 1/(1 − p⁻ˢ), zbog jedinstvenog rastavljanja na proste činioce (provera za s = 2: oba su π²/6). Postoji i **drugi proizvod**, po nulama (Adamar, vidi Božić 2026 u glavnom README-u): ξ(s) = ξ(0)·∏ᵨ(1 − s/ρ), koji jeste nula tačno u nulama. Ista funkcija, dva proizvoda: po prostima (ne može biti nula) i po nulama (nula je u nulama); eksplicitna formula je most između njih.

## 3. Kutija: delitelji nule i nilpotenti

*Srećko:* koja dva činioca mogu da daju nulu? Znači, ako je ceo broj različit od nule, nema proizvoda koji je nula. Statički brojevi na krugu ili dinamički? Ne postoji ni koren ijednog broja koji daje nulu. *Ovde ne diram Rimana.*

- U celim, racionalnim, realnim i kompleksnim brojevima: a·b = 0 **ako i samo ako** je a = 0 ili b = 0. Isto za korene: ako je √x = 0, onda je x = 0.
- **U kutiji** (brojevi mod n, na krugu) nula znači „pun krug“, deljivo sa n. Skup je statičan (isti brojčanik), a operacija dinamična: dodavanje 1 je rotacija, a množenje sa a ili **premešta** (kad a i n nemaju zajednički delilac; mod 6: 5 daje 0,5,4,3,2,1) ili **spaja** (2 mod 6 daje 0,2,4,0,2,4: gubi razliku, kao `zid_gubi_razliku` u [tezina-broja](https://github.com/sreckojovancevic/tezina-broja)).
- Stepenasta slika (proverena za n = 2…36):

| veličina kutije | delitelji nule (a·b ≡ 0, a, b ≠ 0) | nilpotenti (aᵏ ≡ 0, a ≠ 0) | primer |
|---|---|---|---|
| prost broj | nema | nema | 5, 7, 11 |
| složen, bez kvadratnog činioca | ima | nema | 6 (2·3 ≡ 0), 10 |
| sa kvadratnim činiocem | ima | ima | 4 (2·2 ≡ 0), 8, 9, 12 (6² ≡ 0) |

Prost broj je kutija bez pukotine: množenje u njoj ne može iz nečega da proizvede nulu (Z/pZ je polje ako i samo ako je p prost).

**Nula je invarijanta.** *Srećko:* u kutiji nula ima isto pravilo kao i van nje; operacije unutra važe isto kao spolja, nula samo postoji, a ponaša se isto kao bilo gde drugo. Tačno: preslikavanje celih brojeva u kutiju čuva sabiranje, množenje, nulu i jedinicu (homomorfizam), pa 0 + a = a i 0·a = 0 važe svuda. Ne prenosi se samo posledica „a·b = 0 ⇒ a = 0 ili b = 0“, a ona nije osobina nule, nego **sistema** (celi brojevi su beskonačni, a krug se zatvara). Pravilo nule je isto; kutija određuje **ko sve stiže do nule**.

## 4. Nula kao težište kocke

*Srećko:* nula je invarijanta sama po sebi, ali u skladu sa primenama u kutiji može da bude tačka balansa: povuci dijagonale iz četiri para temena, u sredini je tačka preseka, balans 3D sistema; drži ivice.

- Kocka ima **četiri prostorne dijagonale**, i sve se seku u centru. Sa temenima (±1, ±1, ±1) centar je **(0, 0, 0)**.
- Centar je **težište**: zbir vektora do svih osam temena je tačno (0, 0, 0), jer se svako teme poništava sa suprotnim. Balans je nula kao zbir, isto poništavanje kao −2 + 2.
- *Ispravka uz Srećkovu sliku:* poluprečnik opisane sfere je **pola** prostorne dijagonale, a cela dijagonala je prečnik. Za stranicu a: dijagonala a√3, R opisane a√3/2, r upisane a/2. Kutija je između dve sfere sa istim centrom, nulom.

*Slika:* nula ne drži ivice silom, nego zato što su simetrično raspoređene oko nje; ukloni jedno teme i težište se pomeri. Balans postoji dok je sistem ceo.
