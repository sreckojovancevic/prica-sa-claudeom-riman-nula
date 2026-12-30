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

## Autori

**Srećko Jovančević**: pitanja (senka, izvor svetla), veza sa rečnikom i vocabularyjem, haos kao neiznađeno pravilo. **Claude** (Anthropic, Claude Opus 5.5): činjenice, primer sa aₚ i kod, ograde.
