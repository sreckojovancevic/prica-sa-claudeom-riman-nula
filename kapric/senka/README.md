# Ista senka: atomi, prosti i Lenglendsov rečnik (30. dec 2026)

Povod: TikTok, „zašto atomi i prosti brojevi bacaju istu senku“. Pitanja i okvir (senka, izvor svetla, rečnik, vocabulary) su Srećkovi, a činjenice, račun i ograde Claude-ovi.

## 1. Šta je ista senka

Na čaju na Prinstonu 1972. Montgomeri je Dajsonu pokazao formulu za razmake između nula zete, a Dajson je u njoj prepoznao formulu za razmake **nivoa energije teških atomskih jezgara**. Isto nisu same vrednosti, nego **statistika razmaka**: i nule i nivoi se **odbijaju**, pa dve vrednosti skoro nikad ne padnu blizu. Mi smo to izmerili u `../mix/`: rasipanje razmaka nula zete je 0,37, a kod nasumičnog rasporeda bilo bi 1,0.

*Preciznost:* senka nije sasvim ista. Jezgra imaju simetriju vremenskog obrtanja i pripadaju klasi **GOE**, a nule zete klasi **GUE**, bez te simetrije, i odbijaju se jače. Sestre iz iste porodice, ne blizanci.

## 2. Šta je izvor svetla

- **Univerzalnost (dokazano za matrice).** Dajsonov „trostruki put“ (1962): sistem sa nivoima, ako nema skrivenih dodatnih zakona očuvanja, pada u jednu od samo tri klase simetrije (GOE, GUE, GSE), i u svakoj je statistika razmaka ista, bez obzira od čega je sistem napravljen. Za slučajne matrice je to dokazano (Erdeš–Jau, Tao–Vu, oko 2010). Senku ne baca materijal, nego **struktura**: složenost uz datu simetriju.
- **Kvantni haos (hipoteza Bohigas–Đanoni–Šmit, 1984).** Ako je klasična verzija sistema haotična, kvantni nivoi imaju GOE ili GUE senku; ako je uređena, nivoi su nasumični kao Poisson. Kod jezgra haos daju sudari mnogo čestica. Kod zete Gutzwillerova formula traga traži **haotičan klasični sistem čije su periodične orbite prosti brojevi**, sa periodima ln p, i to je tačno ritam koji smo našli u S(t) (`../pi/67/`: vrhovi spektra na prostima 2, 3, 5, 7).
- **Otvoreno.** Zašto se prosti ponašaju kao orbite haotičnog sistema niko ne zna; to je pitanje Hilbert–Pólyinog operatora. Montgomeri je parnu korelaciju dokazao za ograničen opseg, a Odlizko je proverio numerički na milijardama nula.

*Srećko:* za njega haos nije odsustvo reda, nego **neiznađeno pravilo**. To je bliže matematici nego svakodnevnoj reči: deterministički haos (Lorenc, 1963) je potpuno određen, a nepredvidiv (vidi [vreme-tumacenje](https://github.com/sreckojovancevic/vreme-tumacenje), odeljak 10). Pravilo je isto (odbijanje nivoa, mešanje), a nosači su različiti; senka je ista jer je svetlo pravilo, a ne supstanca.

## 3. Lenglendsov rečnik (`lenglends_ap.py`)

Robert Lenglends (program iz 1967, Abelova nagrada 2018) tvrdi da dva sveta matematike, **aritmetika** (prosti, jednačine nad celim brojevima, Galoa) i **harmonijska analiza** (talasi, automorfne forme), daju istu senku: **L-funkciju**, istu porodicu kao ζ i L(χ₄) iz `../mix/`. Andre Vejl je tu ideju 1940, u pismu sestri Simoni Vejl iz zatvora, nazvao **kamenom iz Rozete**. Fermaova teorema (Vajls, 1995) dokazana je kao jedan delić programa; geometrijski Lenglends dokazan je 2024. (Gajcgori, Raskin i saradnici; Breakthrough nagrada 2025), a aritmetički program je uglavnom otvoren.

*Srećko:* to je doslovno njegov **rečnik (vocabulary)** iz `vreme-tumacenje`: posmatrači sa različitim rečnikom vide isto različito, a **invarijanta** je ono što ne zavisi od reči.

Primer koji to pokazuje broj po broj. Jezik 1: za jednačinu y² + y = x³ − x² izbroj rešenja po modulu p i zapiši aₚ = p − (broj rešenja). Jezik 2: razvij proizvod q·Π(1−qⁿ)²(1−q¹¹ⁿ)² i čitaj koeficijent uz qᵖ.

| p | 2 | 3 | 5 | 7 | 13 | 17 | 19 | 31 | 37 |
|---|---|---|---|---|---|---|---|---|---|
| rešenja jednačine | −2 | −1 | 1 | −2 | 4 | −2 | 0 | 7 | 3 |
| talas | −2 | −1 | 1 | −2 | 4 | −2 | 0 | 7 | 3 |

`lenglends_ap.py` proverava svih 45 prostih do 200 (osim 11, „lošeg“ prostog, konduktora krive): sve se poklapa. Da važi za svaki prost je teorema (Ajhler 1954; opšte, Vajls i saradnici). Niz aₚ, upakovan u jednu funkciju, je **L-funkcija**: invarijanta koja ne zavisi od jezika.

**TikTok obično spoji dva rezultata u jednu rečenicu:** Lenglends daje rečnik (isti objekat ima istu L-funkciju), a Montgomeri–Dajson i slučajne matrice daju senku (nule **svake** L-funkcije imaju istu statistiku kao složeni kvantni sistemi; Rudnik–Sarnak).

## 4. Kratak hipotetički okvir: imaju li prosti „frekvenciju“ kao atom?

*Srećkovo pitanje.* Odgovor ima dva dela, jedan je činjenica, drugi slika:
- **Činjenica:** svaki prost p doprinosi ostatku brojanja nula S(t) jedan talas, sin(t·ln p)/√p (eksplicitna formula). Prosti, dakle, **jesu frekvencije**: p nosi frekvenciju ln p / 2π na skali t. Te frekvencije smo izmerili u `../pi/67/` (vrhovi na 26, 42, 61 i 74 za p = 2, 3, 5, 7 na visini t ≈ 238).
- **Uloga u analogiji sa atomom:** u kvantnom haosu nivoi energije (spektralne linije atoma ili jezgra) odgovaraju **nulama**, a prosti odgovaraju **periodičnim orbitama** klasičnog sistema, sa periodima ln p. Prosti nisu linije spektra, nego ritmovi kretanja koje te linije stvara.
- **Granica:** t u zeti nema jedinicu, pa „ista frekvencija kao atom“ u hercima nema smisla. Isti je **oblik** (formula traga: nivoi ↔ orbite), a ne brojna vrednost.

## 5. Test: frekvencija po frekvenciju, atom ↔ prost (`atom_ln2.py`)

*Srećkova pitanja:* koji atom ima istu frekvenciju kao neki prost, može li se napraviti paralelni *match* (elemenata je konačno mnogo), i ako je vodonik baza, može li se svaki atom svesti na ln 2? *Srećko:* to što tvrdnja ne stoji je istraživački jednako važno; **moraš da lutaš da bi imao odgovor.**

**Račun.** Vodonik = ln 2; za atom sa prvom energijom jonizacije E (energija je frekvencija, E = h·f): ln p = (E/E_H)·ln 2, p = 2^(E/E_H).

| atom | E (eV) | E/E_H | p = 2^(E/E_H) |
|---|---|---|---|
| H | 13,598 | 1 | **2** (po izboru) |
| O | 13,618 | 1,0015 | **2,002** |
| N | 14,534 | 1,069 | 2,10 |
| **Ne** | 21,565 | 1,5859 | **3,002** |
| He | 24,587 | 1,808 | 3,50 |
| C | 11,260 | 0,828 | 1,78 |
| Fe | 7,902 | 0,581 | 1,50 |
| U | 6,194 | 0,456 | 1,37 |
| Cs | 3,894 | 0,286 | 1,22 |

**Šta se vidi.**
1. Svođenje na ln 2 je moguće kao račun, ali je to promena jedinice, a ne veza. Energije jonizacije svih elemenata su ~3,9–24,6 eV, pa je p između 1,2 i 3,5: dostupni su samo prosti 2 i 3, a većina atoma pada između prostih, na necele brojeve.
2. **Neon daje 3,002** (odnos 1,5859 prema log₂3 = 1,58496, razlika 0,06 %). Izgleda kao pogodak, ali od 11 atoma bar jedan slučajno padne blizu jednog od dva dostupna prosta: ista lekcija kao 67 u π (pogodak posle gledanja mnogo mesta nije dokaz).
3. **Kiseonik daje 2,002** jer ima skoro istu energiju jonizacije kao vodonik: poznata fizička slučajnost (razmena naelektrisanja O⁺ + H u astrofizici), ne veza sa prostima.
4. Druga osobina daje drugu sliku: po Mozlijevom zakonu rendgenska Kα linija raste kao (Z−1)², pa bi gvožđe dalo p = 2⁶²⁵ ≈ 10¹⁸⁸. Uparivanje zavisi od izbora frekvencije, a atom ih ima stotine. Sa slobodnom skalom poklapanja uvek postoje.

**Zašto tačnog poklapanja ne može biti (struktura).** Atomi poštuju **Ric–Ridbergov princip kombinacije**: svaka linija je razlika dva nivoa, kod vodonika R·(1/n² − 1/m²), pa su odnosi linija **racionalni** (Lajman α / Balmer α = 27/5, tačno). Frekvencije prostih, ln 2, ln 3, ln 5, …, su **linearno nezavisne nad racionalnim brojevima** (iz osnovne teoreme aritmetike: 2ᵃ3ᵇ5ᶜ… = 1 samo ako su svi eksponenti 0), pa je npr. ln 3/ln 2 iracionalan. Atomski spektar je racionalno povezan, frekvencije prostih nisu: struktura se ne može poklopiti ni uz kakvu skalu.

**Šta ostaje.** Lenglends ne govori o atomima i ovim se ne dotiče. „Ista senka“ (Montgomeri–Dajson) nikad nije tvrdila uparivanje frekvencija, nego **statistiku razmaka**. I ne baca svaki atom tu senku: teška jezgra (hiljade gustih rezonanci, haos mnogo tela) imaju GOE senku; **vodonik** je uređen (integrabilan), nivoi 1/n² su pravilni i ne liče na nule. Tačna rečenica: senku bacaju **složeni, haotični sistemi**, a ne atomi kao takvi i ne pojedinačne frekvencije.

## 6. Grotendik: šema je nacrt (`krug_mod_p.py`)

*Povod: TikTok o Aleksandru Grotendiku („what if it was only a shadow?“). Srećko je na pomen šeme reagovao: „u u u… šema, plan, blueprint“.*

Video (81 s) uzima jednu jednačinu, **x² + y² = 1**, i pokazuje njene **tri senke jednog objekta**: krug (realni brojevi), površinu (kompleksni brojevi) i **8 tačaka** na mreži 7 × 7 (računanje po modulu 7). Zajednički objekat iza njih Grotendik je nazvao **šema** (*schéma*, od grčkog σχῆμα: oblik, obris, figura, nacrt). Biografski detalji iz videa su tačni: otac ubijen u Aušvicu (1942), 1970. odlazi na vrhuncu, 1991. nestaje u Pirinejima i ostavlja hiljade stranica; „more koje se diže“ i orah koji se sam razmekša su njegove slike metoda.

**Šema je pravilo, tačke su senke u nosačima.** Šema nije krug ni tačke, nego sama jednačina, nezavisno od toga u koje brojeve se upisuje. Grotendikov „funktor tačaka“: šemi daš nosač (skup brojeva), a ona vrati svoju senku u njemu.

| nosač | senka iste šeme x² + y² = 1 |
|---|---|
| realni brojevi ℝ | krug |
| kompleksni brojevi ℂ | površina |
| brojevi po modulu 7 | 8 tačaka (`krug_mod_p.py` ih ispisuje) |
| brojevi po modulu prostog p | **p − χ₄(p)** tačaka |

Poslednji red je veza sa našim radom koju video ne kaže: χ₄ je isti karakter kao u mixu ζ · L(χ₄) (`../mix/`), porodica Gausovih prostih iz `../kosinus/`. Za proste 4k+3 (kao 7) krug ima p + 1 tačaka, za 4k+1 ima p − 1; `krug_mod_p.py` proverava sve neparne proste do 120. **Senka kruga po prostim brojevima je L(χ₄)**: Grotendikov krug i Riman–Kolac Jazz su ista funkcija.

**Motivi i joga.** Grotendik je pretpostavio da iza svih kohomologija (različitih matematičkih „kamera“) stoji jedan objekat, **motiv**, čije su one projekcije; to je izvor svetla iz odeljka 2, a L-funkcija je senka motiva (srce Lenglendsovog programa). Sam je to nazvao **„joga motiva“** (*yoga des motifs*). *Ograda:* Grotendikove standardne pretpostavke o motivima nisu dokazane; Delinj je njegovim alatima 1974. dokazao Vejlove pretpostavke (Rimanovu hipotezu za krive nad konačnim poljima).

**Veza sa Srećkovim principom.** Pravilo je jedno i ne zavisi od nosača; svaki nosač daje svoju primenu, svoju senku. Da je šema pravilo, a njene tačke senke u nosačima je **matematička definicija**; da je to i Osnovna Nula („početak koji u sebi nosi nacrt celine“, [osnovna-nula](https://github.com/sreckojovancevic/osnovna-nula), [tezina-broja](https://github.com/sreckojovancevic/tezina-broja)) je **poklapanje pojma**, i to doslovno: šema znači nacrt.

## Autori

**Srećko Jovančević**: pitanja (senka, izvor svetla), veza sa rečnikom i vocabularyjem, haos kao neiznađeno pravilo, pitanja o frekvenciji prostih i uparivanju atom ↔ prost, „moraš da lutaš da bi imao odgovor“, šema kao plan i nacrt (Grotendik). **Claude** (Anthropic, Claude Opus 5.5): činjenice, primer sa aₚ, test atom ↔ prost, krug po modulu p i χ₄, kod i ograde.
