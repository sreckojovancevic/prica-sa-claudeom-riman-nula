# Kosinusna teorema, i, porodice prostih i pet soba (25. dec 2026)

Pitanja i slike su Srećkove, a račun i ograde Claude-ove.

## 1. Kosinusna teorema i i

c² = a² + b² − 2ab·cos γ. Za γ = 90° je cos γ = 0 i ostaje Pitagora (*Srećko:* „kada je 0, onda je 90“).

- **Za dužine i nije potreban.** Pod korenom je uvek a² + b² − 2ab·cos γ ≥ (a − b)² ≥ 0, pa je c realno. Primer: √2 je dijagonala jediničnog kvadrata (a = b = 1, γ = 90°). Vavilonski postupak x → (x + 2/x)/2 daje 1,5; 1,416667; 1,414215686; 1,414213562375, a pločica YBC 7289 (oko 1800. pre n. e.) ima ga tačno na 6 decimala.
- **Kosinus ne vidi smer** (cos γ = cos(−γ)). Smer nosi i: e^(iγ) = cos γ + i·sin γ. Bez i, okret se može zapisati realnom matricom rotacije, ali je i baš ta matrica za 90°, [[0, −1], [1, 0]], a njen kvadrat je −1. **i se može ne pisati, ali struktura ostaje.**
- **i kao mera nemogućeg** (*Srećko:* „i je nedostatak u kvadratu“). Za nemoguć trougao a = b = 1, c = 3 izlazi cos γ = −3,5, pa je ugao kompleksan: γ = π − i·arccosh(3,5) ≈ π − 1,925i. Imaginarni deo meri koliko trougao ne može da se zatvori.
- **a² + b² nije kvadrat binoma** ((a ± b)² = a² ± 2ab + b²), nego je ono između. Nad realnim brojevima se ne rastavlja, a nad kompleksnim da: a² + b² = (a + ib)(a − ib). Polarno, sa a = r·cos θ i b = r·sin θ: r·e^(iθ)·r·e^(−iθ) = r²·e⁰ = r², odnosno realno cos²θ + sin²θ = 1. **Okret napred i okret nazad poništavaju se u nultoj fazi, a ostaje čista dužina** (u kvantnoj mehanici: |ψ|² = ψ·ψ̄).

## 2. Porodice prostih: dve savršene mreže

Ugao u kosinusnoj teoremi razvrstava proste po **ostatku pri deljenju**:

| ugao | forma | koji prosti | mreža |
|---|---|---|---|
| 90° | a² + b² | 2 i prosti 4k + 1 (5, 13, 17, 29…) (Ferma, Ojler) | kvadratna (Gausovi celi brojevi) |
| 120° (i 60°) | a² + ab + b² | 3 i prosti 3k + 1 (7, 13, 19, 31…) | trougaona/heksagonalna (Ajzenštajnovi, ω = e^(2πi/3)) |

- Samo za cos γ ∈ {0, ±½} forma ostaje u celim brojevima. **Kristalografsko ograničenje:** pravilna mreža u ravni ima okretnu simetriju samo za 2, 3, 4 ili 6 koraka, pa savršene mreže ima tačno **dve**, kvadratna i trougaona. Drugi prosti traže „krive“ forme (npr. 11 = a² + ab + 3b² za a = 1, b = −2).
- **n trouglova oko centra** daje pravilan n-tougao (temena su n-ti koreni jedinice), ali popločanje radi samo za n = 3, 4, 6. Porodice prostih nk + 1 postoje za svako n, a u brojevima od n-tih korena jedinice jedinstveno rastavljanje prvi put puca za n = 23 (Kumer, na putu ka Fermaovoj poslednjoj teoremi).
- Šestougao je i 6 trouglova oko centra i presek dva velika trougla (heksagram {6/2}). Gradnja od trouglova: **lepeza** (n-tougao iz centra) i **simplicijalni kompleks** (opšte ime).

## 3. Trougao kao fiksator (*Srećko:* „trougao fiksira poziciju gradnje“)

- Trougao je jedini krut mnogougao (kvadrat od štapova se izvije u romb). Tri tačke fiksiraju položaj u ravni (triangulacija, GPS); u prostoru je potreban tetraedar. Opšte ime je simpleks.
- **Koliko staje oko trougla:** oko temena tačno 6 jednakostraničnih trouglova; oko kruga 6 jednakih krugova (najgušće pakovanje u ravni, oko 90,7 %). U prostoru oko ivice staje 5 tetraedara, uz procep od oko 7,36°, pa **pravilni tetraedri ne popunjavaju prostor**. Aristotel (*O nebu*, III, 8) tvrdio je da popunjavaju, a greška je stajala vekovima. Oko kugle staje 12 kugli (Njutn–Gregori 1694, dokazano 1953). Najgušće pakovanje kugli, oko 74 % (Kepler), dokazao je Hejls, a dokaz je 2014. formalno proveren računarom (Flyspeck).
- *Srećko:* trougao, kvadrat i krug su osnovni alati gradnje. Precizno: **trougao daje oblik (krutost), kvadrat meru (koordinate), krug kretanje (period, Furije).** I taj pribor ima granicu: kvadratura kruga šestarom i lenjirom je nemoguća (π je transcendentan, Lindeman 1882).

## 4. Pet soba: 25 godina i jedna rupa u papiru

Pravougaonik je podeljen na pola; gornja polovina na 2, donja na 3 jednaka dela (sobe A, B gore; C, D, E dole). Zadatak: jednom neprekinutom linijom preseći svaki od 16 delova zidova **tačno jednom**.

| prostor | A | B | C | D | E | spolja |
|---|---|---|---|---|---|---|
| broj zidova | 5 | 5 | 4 | 5 | 4 | 9 |

Na ravnom papiru zadatak je **nemoguć** (Ojler, 1736). Prostor sa neparnim brojem zidova mora biti početak ili kraj linije, a takva su četiri (A, B, D, spolja), dok linija ima samo dva kraja.

**Srećkovo rešenje** (posle oko 25 godina): *„shvatio sam da postoje dimenzionalna ograničenja, probušio sam papir i išao kroz 3D.“* Matematički, rupa je novi most u Ojlerovom grafu. Tunel kroz poleđinu iz A u B čini A i B parnim, neparni ostaju D i spolja, pa je put moguć. Isto važi na torusu. Ovo je **Ojler na Ojleru**: promena Ojlerove karakteristike (V − E + F: ravan 2, sa ručkom 0) zaobilazi Ojlerovu parnost.

U jeziku Principa: **pravilo (parnost) važi bez izuzetka, ali je primena ograničena sistemom (ravan).** Kad promeniš sistem, menja se primena, a ne pravilo.

*Think outside the box.* Izraz potiče od zagonetke devet tačaka (Sem Lojd, 1914): 4 linije moguće su samo ako izađu van kvadrata. Čak i uz savet „izađite van“ većina je ne reši (Vajsberg i Alba, 1981). Srećko je na jednom matematičkom IRC kanalu danima čekao rešenje, a kad je napisao „izađite iz pravougaonika“, svaki odgovor posle nekoliko sekundi bio je „3D“. **Najteže je videti zid; kad se imenuje, izlaz je očigledan** (funkcionalna fiksiranost, Dunker; Einstellung efekat, Lučins 1942). Pravila daju strukturu i slobodu, ali sama za sebe ne znaju. Uz to važi i „dok radi, ne diraj“, ali treba znati gde je zid.
