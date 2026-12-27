# Riman–Kolac Jazz: mix dva plana iz istog početka, ζ · L(χ₄) (27. dec 2026)

*Naziv serije je Srećkov („Riman Kolac jazz“): posle zvuka samo Rimana, samo Kolaca i njihovog mixa, ovo je sledeća deonica.*

Srećkova ideja: kao što smo pravili zvuk samo Rimana i samo Kolaca, pa mix, može se pomešati i plan dve nule iz jednog početka, pa pustiti ispočetka. Račun, kod i ograde Claude-ove.

Proizvod **ζ(s) · L(s, χ₄) = ζ_ℚ(i)(s)** je Dedekindova zeta Gausovih celih brojeva (porodica prostih 4k+1, vidi `../kosinus/`). Mix je i sam pravi plan, sa svojim Ojlerovim proizvodom i funkcionalnom jednačinom, a njegove nule su **unija** nula oba sastojka. Nule L(χ₄) su nađene preko Hardijeve funkcije za χ₄ (prva 6,0209, tačno; do t = 600 ima ih 473, glatko očekivano 472).

![](mix_razmaci.png)

| do t = 600 | nula | razmaci < 0,25 srednjeg | rasipanje |
|---|---|---|---|
| ζ | 341 | **0,3 %** | 0,37 |
| L(χ₄) | 473 | **0,8 %** | 0,34 |
| mix ζ · L(χ₄) | 814 | **11,9 %** | 0,59 |
| kontrola: L(χ₄) pomerena za slučajan pomak (200×) | | 12,4 % ± 1,6 % | |

Svaki plan za sebe je krut (GUE: nule se odbijaju). Mix to nije: nule dva plana se ne vide, pa se mogu skoro dodirnuti (najmanji razmak 0,001), i ponašaju se kao **nezavisna superpozicija** (Rudnik–Sarnak). Dva izraza nule iz jednog početka idu zajedno u jednoj funkciji, ali **svaki nosi svoj red, a red ne prelazi sa jednog na drugog.**

*Srećkova dopuna:* to se može nazvati kompozicijom, što ne znači da je lepa za slušanje. Jazz, Riman–Kolac Jazz.

> 🔊 **Poslušaj** (svaka nula je udarac; ζ visok ton 880 Hz, L(χ₄) dubok 330 Hz; put do t = 600 traje 24 s):
> - [zeta.wav](https://raw.githack.com/sreckojovancevic/prica-sa-claudeom-riman-nula/main/kapric/mix/zvuk/zeta.wav) i [L_chi4.wav](https://raw.githack.com/sreckojovancevic/prica-sa-claudeom-riman-nula/main/kapric/mix/zvuk/L_chi4.wav): svaki za sebe, disciplinovan ritam
> - [mix_zeta_L.wav](https://raw.githack.com/sreckojovancevic/prica-sa-claudeom-riman-nula/main/kapric/mix/zvuk/mix_zeta_L.wav): dva bubnjara koji ne slušaju jedan drugog
> - [**free_jazz_stereo.wav**](https://raw.githack.com/sreckojovancevic/prica-sa-claudeom-riman-nula/main/kapric/mix/zvuk/free_jazz_stereo.wav): ζ levo, L(χ₄) desno, na slušalicama. Kao *Free Jazz* Ornette Colemana (1961): dva kvarteta istovremeno, jedan u levom, drugi u desnom kanalu.

## Veza sa kvantnom teorijom (ograde)

Na kritičnoj pravoj ζ(½+it) = e^(−iθ(t))·Z(t): Re i Im su dve projekcije jedne amplitude Z(t) dok faza θ teče, pa u nuli oba padnu na nulu zajedno (video *oddtheorems*). Statistika razmaka je ista kao kod nivoa energije haotičnih kvantnih sistema (Montgomeri–Dajson, numerički potvrđeno), a eksplicitna formula ima oblik Gutzwillerove formule traga, sa prostima kao periodičnim orbitama (periodi ln p). Hilbert–Pólyin operator čije bi sopstvene vrednosti bile nule **nije pronađen**. Po Hadamaru, ξ(s) = ξ(0)·Π(1 − s/ρ): početak i skup nula su kompletan identitet funkcije (teorema), što se slaže sa Srećkovom definicijom Osnovne Nule kao početka koji nosi nacrt celine (slika).

## Autori

**Srećko Jovančević**: ideja mixa planova i „kompozicije“. **Claude** (Anthropic, Claude Opus 5.5): račun nula L(χ₄), merenja, kontrola, zvuk i ograde.

Pokretanje: `pip install python-flint numpy scipy matplotlib`, pa `python3 mix_nula.py` (~20 s).
