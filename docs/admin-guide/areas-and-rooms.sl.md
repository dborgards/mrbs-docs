# Področja in prostori

Področja in sobe tvorijo osnovno strukturo vsake namestitve MRBS.

## Načrtujte hierarhijo

Uporabite področje za vire, ki imajo skupno vedenje razporejanja. Dobre meje področja vključujejo:

- stavba ali kampus;
- časovni pas;
- oddelek s svojimi skrbniki;
- urnik ali časovna resolucija; oz
- skupni pravilnik o rezervacijah in zasebnosti.

Uporabite sobe za posamezne vire, ki jih ljudje rezervirajo.

## Nastavitve področja

Področna administracija nadzoruje nastavitve, kot so:

- časovni pas;
- časovno ali obdobno razporejanje;
- odpiralni in zapiralni čas;
- ločljivost časovnega reža in privzeto trajanje;
- okna za predhodne rezervacije in odpovedi;
- najdaljše trajanje rezervacije in omejitve uporabe;
- zasebnost;
- odobritev, opomniki in potrditve;
- registracija; in
- privzeta vrsta rezervacije.

Nastavitve, shranjene za obstoječe področje, so shranjene v bazi podatkov.

!!! important

    `areadefaults.inc.php` zagotavlja privzete nastavitve za **novo** področja. Spreminjanje ne posodobi obstoječih področij. Uredite obstoječa področja prek **Sobe**.

## Nastavitve prostora

Vsakemu prostoru dajte edinstveno, prepoznavno ime. Opisi lahko vključujejo navodila za zmogljivost, opremo, dostopnost ali lokacijo.

Polja za stik skrbnika se lahko uporabljajo za obveščanje in delegirano upravljanje. Poskrbite, da bodo naslovi aktualni, zlasti ko skrbniki področja ali sobe prejmejo sporočila o rezervaciji.

## Način obdobja

Obdobni način zamenja uro z imenovanimi režami, kot so lekcije ali izmene. Določite obdobja v konfiguraciji, preden ustvarite ali spremenite področje, ki jih uporablja.

Spremembe voznega reda v živo lahko vplivajo na prikaz obstoječih rezervacij. Načrtujte in preizkusite pomembne spremembe obdobja, preden jih uporabite v proizvodnji.

## Polja prostora po meri

MRBS lahko prikaže dodatne stolpce baze podatkov v sobah. Polja po meri zahtevajo spremembo sheme in konfiguracijo za oznake ali izbirne možnosti.

Najprej varnostno kopirajte bazo podatkov in upoštevajte pravila za polja po meri v izvirnem dokumentu [`INSTALL.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/INSTALL.md) za MRBS 1.13.3.
