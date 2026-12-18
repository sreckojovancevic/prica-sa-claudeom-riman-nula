# Težina broja

**Informacija, masa i granice fizičkog prostora: od četvorobitnog zapisa do kapaciteta zapremine od 1 cm³**

*Istraživački okvir, 18. decembar 2026. Polazni tekst: Srećko Jovančević (`Informacija_masa_i_fizicki_prostor.docx`, original je u ovom folderu). Proveru brojeva i dorade (odeljci 9–11) uradio je Claude. Svi brojevi se dobijaju skriptom `provera.py`, a izlaz je u `izlaz.txt`.*

> **Povod.** Srećku je neko rekao da u 1 cm³ može da stane beskonačno mnogo brojeva. **Odgovor:** matematički da, fizički ne. Fizika daje konačnu gornju granicu, oko **10⁶⁶ bitova**, i to bez ikakvog modela nosača (odeljak 9).

## Sažetak

Tekst razmatra odnos između apstraktnog informacionog sadržaja i njegove fizičke realizacije. Polazna jedinica je jedna decimalna cifra (0–9), za čije je predstavljanje u fiksnom binarnom kodu potrebno najmanje četiri bita. Četiri bita daju 16 kodnih stanja, od kojih se deset koristi za decimalne cifre.

Zatim se razmatra da li se informaciono stanje može fizički realizovati elektronskim sistemom i da li se promena informacionog stanja može povezati sa promenom energije i ukupne mase sistema. Posebno se razdvajaju masa elektrona, energija fizičkog stanja, Landauerov princip i geometrijska skala klasičnog radijusa elektrona.

Glavni zaključak: beskonačan matematički skup brojeva ne znači da konačan fizički sistem može istovremeno da predstavi ili skladišti beskonačno mnogo međusobno razlikovljivih zapisa.

## 1. Polazna ideja

Informacija se ne sme poistovetiti sa svojim trenutnim fizičkim nosačem. Apstraktni broj je matematički objekat, a njegovo skladištenje ili prenos u fizičkom svetu zahteva konkretno fizičko stanje. Zato treba razlikovati:

- **informacioni sadržaj**: šta zapis predstavlja;
- **kodiranje**: kako se sadržaj preslikava na moguća stanja;
- **fizički nosač**: sistem koji ostvaruje ta stanja;
- **energiju stanja i procesa**: fizičke veličine koje mogu zavisiti od kodiranja i realizacije;
- **masu sistema**: ukupnu masu-energiju fizičkog sistema, a ne neku univerzalnu masu po bitu.

## 2. Zašto su za jednu decimalnu cifru potrebna četiri bita

Cifra ima deset vrednosti. Sa n bitova moguće je 2ⁿ kombinacija, pa tražimo najmanje n za koje je 2ⁿ ≥ 10:

  n = ⌈log₂ 10⌉ = 4,  2⁴ = 16.

Četiri bita su najmanja dužina **fiksnog** binarnog koda za jednu cifru. Od 16 kombinacija koristi se deset, a šest ostaje neiskorišćeno. Praktični formati (tekst, kontrolni bitovi, zaštita od grešaka) mogu zahtevati i više.

## 3. Šesnaest stanja i fizička realizacija

Četiri bita daju 16 logički različitih kombinacija. To je broj stanja koja kod mora da razlikuje, a ne broj elektrona koji je automatski potreban.

Kao misaoni model mogu se zamisliti četiri nezavisna elementa, svaki sa dva pouzdano razlikovljiva stanja: 2⁴ = 16. Ako bi svaki element bio jedan elektron sa dva upotrebljiva stanja, četiri elektrona bila bi deo **tog** modela, ali to nije dokaz da su minimum. Drugi sistem može ostvariti 16 stanja jednim višestanjskim elementom. Primer je QLC NAND flash: jedna ćelija koristi 16 naponskih nivoa za četiri bita, i tu ne postoji pravilo „jedan bit, jedan elektron“.

## 4. Masa elektrona i masa četvoroelektronskog modela

  mₑ = 9,1093837139 · 10⁻³¹ kg,  4mₑ ≈ 3,6437534856 · 10⁻³⁰ kg.

To je masa četiri elektrona, a ne dokazana „masa četiri bita“. Ako se broj elektrona ne menja, promena njihovog rasporeda ne menja zbir masa mirovanja. Ukupna energija sistema ipak može biti različita u različitim stanjima, a razlika energije odgovara razlici mase sistema: Δm = ΔE/c².

## 5. Informaciona promena, energija i Landauerov princip

Za ireverzibilno brisanje jednog bita na temperaturi T okolini se mora predati najmanje

  Q_min = k_B T ln 2  (za četiri bita 4 k_B T ln 2).

Landauer (1991) je to sažeo rečenicom *„information is physical“*: informacija mora imati fizički nosač, a njeno brisanje ima stvarnu cenu. To je ovde opravdanje da informacija fizički **postoji**. Princip, međutim, ne daje uskladištenom bitu sopstvenu masu: energija brisanja je cena procesa, a ne masa zapisa. Na 300 K ta cena je 2,87 · 10⁻²¹ J po bitu; za četiri bita njen maseni ekvivalent je oko 1,3 · 10⁻³⁷ kg, što je zanemarljivo i nije „masa broja“.

## 6. Klasični radijus elektrona: šta daje, a šta ne

  rₑ ≈ 2,81794 · 10⁻¹⁵ m

Ovo je karakteristična dužina iz klasičnih konstanti, a ne izmereni poluprečnik elektrona. U savremenoj fizici elektron je elementarna čestica bez potvrđene zapremine. Samo kao geometrijska vežba:

  V*ₑ = (4/3)πrₑ³ ≈ 9,37 · 10⁻⁴⁴ m³,  4V*ₑ ≈ 3,75 · 10⁻⁴³ m³ = 3,75 · 10⁻³⁷ cm³.

Zvezdica znači da je to geometrijska referenca, a ne stvarna zapremina zapisa.

## 7. Zašto količnik za 1 cm³ nije fizička granica

  1 cm³ / (3,75 · 10⁻³⁷ cm³) ≈ 2,67 · 10³⁶.

Količnik je matematički tačan, ali se ne može tumačiti kao broj fizički smeštivih zapisa. Pretpostavlja da svaki zapis zauzima samo te sfere, da se sfere mogu nezavisno smestiti i da za čitanje i održavanje stanja ne treba dodatni prostor, a nijedna od tih pretpostavki nije potvrđena. Na tako malim razmerama ne mogu se zanemariti kvantna svojstva, međusobne interakcije, energija lokalizacije i stabilnost.

## 8. Šta je potrebno za fizički proračun dostižnog kapaciteta

Da bi se izračunalo koliko se razlikovljivih zapisa **stvarno može napraviti** u 1 cm³, treba definisati:

- **fizički nosač**: elektronska zamka, tranzistor, spin, atom, foton…;
- **pravilo kodiranja**: koja stanja su 0 i 1, odnosno svih 16 kombinacija;
- **razlikovljivost i stabilnost**: najmanju razliku između stanja i koliko dugo zapis mora ostati čitljiv;
- **energetske uslove**: raspoloživu energiju, temperaturu i dopuštenu potrošnju;
- **prostor i interakcije**: koliko mesta zauzima element i kako susedi utiču jedan na drugog;
- **greške i korekciju**: da li je greška dozvoljena ili su potrebni zaštitni bitovi.

## 9. Gornja granica za 1 cm³ bez ikakvog modela *(dorada, Claude)*

Odeljak 8 važi za **dostižni** kapacitet. Za **gornju granicu** model nosača nije potreban, jer je daju opšti zakoni:

| Granica | Uslov | Najviše bitova u 1 cm³ |
|---|---|---|
| **Holografska** (Bekenstein–Hawking), A/(4 l_P² ln 2) | sve što stane u sferu zapremine 1 cm³ (R = 0,62 cm), bilo kako upakovano | **≈ 6,7 · 10⁶⁵** |
| **Bekensteinova**, 2πRE/(ħc ln 2) | sadržaj mase-energije 1 g | ≈ 1,6 · 10³⁸ |
| Količnik iz odeljka 7 | ilustracija, bez fizike | 2,67 · 10³⁶ zapisa ≈ 1,1 · 10³⁷ bita |

Ako bi se u 1 cm³ pokušalo smestiti više od holografske granice, energija zapisa bi sistem urušila u **crnu rupu**. Crna rupa poluprečnika 0,62 cm imala bi masu oko 4 · 10²⁴ kg, oko 0,7 mase Zemlje. Ni ona ne nosi beskonačno: njena entropija je upravo ta konačna granica.

**Zato je odgovor na povod jasan: u 1 cm³ ne može da stane beskonačno mnogo razlikovljivih brojeva.** Ilustrativni količnik iz odeljka 7 (≈ 10³⁷ bita) je ispod Bekensteinove granice za 1 g, pa nije u suprotnosti sa fizikom. Samo nije dokazan.

## 10. Količina informacije i dužina koda *(dorada, Claude)*

Četiri bita su **dužina koda** za cifru. **Količina informacije** cifre je log₂ 10 ≈ 3,32 bita: toliko se sazna kad se otkrije koja je od deset cifara u pitanju. Sam broj nema bitove. Bitovi zavise od toga **iz kog skupa** je izabran:

| Broj 7 kao… | Informacija |
|---|---|
| jedna od 10 cifara | 3,32 bita |
| jedan od brojeva 1–100 | 6,64 bita |
| ishod bacanja kocke | 2,58 bita |

Informacija je mera izbora među mogućnostima, a ne osobina broja. To odgovara razlici iz glavnog rada, **mesto i uloga** (`razmisljanje.md`): broj je mesto, a bitovi su uloga koju dobija u skupu.

## 11. Beskonačnost kao pravilo i „gužva“ *(Srećkova paralela, uz Claude-ovu ogradu)*

Srećko: *„Beskonačno mnogo je samo n + 1, gde god da si. Ali ako je prostor ograničen, iako ih ima beskonačno, prave gužvu, ne može da se diše. Ta kutija od 1 cm³ bila bi crna rupa za beskonačnost.“*

- To je stara razlika između **potencijalne** beskonačnosti (Aristotel): uvek može n + 1, kao pravilo bez kraja, i **aktuelne** beskonačnosti: sve odjednom, na jednom mestu. Prva je stvarna kao pravilo i na njoj stoji matematika. Druga u **ograničenom** prostoru fizički ne ide.
- „Gužva“ je kao slika tačna: guranje sve više razlikovljivih stanja u isti prostor podiže energiju dok se sistem ne uruši u crnu rupu, i to mnogo pre beskonačnosti, već oko 10⁶⁶ bitova.
- **Ograde.**
  1. Preko te granice brojevi nisu besmisleni, nego fizički **nerazlikovljivi**: dva zapisa koja se ne mogu razlikovati su jedan zapis.
  2. Prave crne rupe nastaju iz gužve **mase i energije** (urušavanje zvezda), a ne zato što je neko natrpao brojeve. Granica informacije je posledica, a ne uzrok.
  3. Da li je **ceo** svemir beskonačan, otvoreno je pitanje; ovde se tvrdi samo za ograničen prostor.
  4. Paralela je **ilustrativna** (Srećko: „govorim kao ilustrovanu paralelu“).

Jednom rečenicom: **n + 1 je pravilo koje nema kraj, a prostor ima kapacitet koji ima kraj. Kad pravilo pokuša da se ostvari u ograničenom prostoru, gužva energije pravi crnu rupu.**

## 12. Zaključak

1. Matematički skup brojeva je beskonačan. To ne znači da konačan fizički sistem može predstaviti beskonačno mnogo razlikovljivih stanja.
2. Za jednu decimalnu cifru u fiksnom binarnom kodu potrebna su najmanje četiri bita (16 stanja). Količina informacije cifre je 3,32 bita.
3. Iz broja bitova ne sledi univerzalni broj elektrona, masa ni zapremina.
4. **Gornja granica za 1 cm³ je konačna, oko 6,7 · 10⁶⁵ bitova, nezavisno od nosača.** Dostižni kapacitet zahteva model iz odeljka 8.
5. Količnik 2,67 · 10³⁶ zapisa po cm³ ostaje samo ilustracija zasnovana na zamišljenim sferama klasičnog radijusa elektrona.

## 13. Otvorena pitanja

- Može li se definisati fizički minimalan sistem sa 16 pouzdano razlikovljivih stanja?
- Može li se za neki konkretan tip kodiranja dokazati minimalan broj elektrona?
- Kolika je razlika ukupne energije između tih 16 stanja?
- Može li se promena ukupne mase sistema izmeriti ili ograničiti dovoljno precizno?
- Kako se dostižni kapacitet menja sa temperaturom, energijom, tolerancijom greške i vremenom čuvanja?

## Status tvrdnji

Ovo je istraživački okvir, a ne nova fizička teorija. Odvojeni su: (a) matematičke činjenice o kodiranju; (b) poznate konstante i principi (Landauer, Bekenstein, holografska granica); (c) ilustrativne pretpostavke (sfere rₑ, četiri elektrona, „gužva“); (d) otvorena pitanja. Klasični radijus elektrona nije stvarna zapremina, a četiri elektrona nisu dokazani minimum za četiri bita.

## Literatura

- R. Landauer, *Irreversibility and Heat Generation in the Computing Process*, IBM J. Res. Dev. 5 (1961) 183–191
- R. Landauer, *Information is physical*, Physics Today 44 (5) (1991) 23–29
- J. D. Bekenstein, *Universal upper bound on the entropy-to-energy ratio for bounded systems*, Phys. Rev. D 23 (1981) 287–298
- S. W. Hawking, *Particle creation by black holes*, Commun. Math. Phys. 43 (1975) 199–220; G. 't Hooft (1993) i L. Susskind (1995): holografski princip
- R. Bousso, *The holographic principle*, Rev. Mod. Phys. 74 (2002) 825–874
- CODATA 2022 (NIST): masa elektrona, klasični radijus elektrona, ħ, G, k_B
- M. M. Vopson, *The mass-energy-information equivalence principle*, AIP Advances 9 (2019) 095206. Predlog je spekulativan i nije potvrđen kao fizički zakon.
- Aristotel, *Fizika*, knjiga III: potencijalna i aktuelna beskonačnost

## Autori

**Srećko Jovančević**: polazni tekst, pitanje o beskonačnosti u 1 cm³, Landauer kao opravdanje fizičnosti informacije, paralela „gužva / crna rupa za beskonačnost“, naziv „Težina broja“.
**Claude** (Anthropic, Claude Opus 5.5): provera svih brojeva, odeljci 9 i 10, ograde u odeljku 11, skripta `provera.py` i ova GitHub verzija teksta.
