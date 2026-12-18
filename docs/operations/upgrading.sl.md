# Nadgradnja

Nadgradnjo MRBS obravnavajte kot spremembo aplikacije in podatkovne zbirke.

## Pred nadgradnjo

1. Preberite opombe ob izdaji za vsako prečkano različico.
2. Varnostno kopirajte bazo podatkov in preverite, ali jo je mogoče obnoviti.
3. Varnostno kopirajte `config.inc.php`, teme po meri, datoteke s pogostimi vprašanji in druge lokalne spremembe.
4. Zabeležite trenutno konfiguracijo PHP, baze podatkov, preverjanja pristnosti in pošte.
5. Načrtujte obdobje vzdrževanja za proizvodne sisteme.

!!! warning

    Ne prepišite namestitve in predvidevajte, da bodo lokalne spremembe preživele. Primerjajte svojo konfiguracijo z novim vzorcem in znova uveljavite namerne preglasitve.

## 1.12.x → 1.13.3

[MRBS Opombe ob izdaji 1.13.3](../reference/release-notes.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/UPGRADE.md)

Za ponastavitev gesla pri `db` v `$url_base` vnesite celoten javni URL s protokolom, gostiteljem in potjo. Sicer se povezava skrije, zahteve pa se preusmerijo na prijavo.

```php
$url_base = "https://example.org/mrbs";
```

- Pri `ext` in `nw` argumente s presledki podajte v polju. Nizi se razdelijo pri presledkih tudi znotraj narekovajev.
- Izvoz CSV pred besedilo, ki se začne z znakom `=`, `+`, `-`, `@`, `TAB`, `CR`, doda opuščaj. Števila se ne spremenijo.
- Odstranite `$clipped`. Mesečni pogled še vedno uporablja `$clipped_month`.

[Zunanji program](../authentication/external.md) · [Iskanje in poročila](../user-guide/search-and-reports.md)

## Zamenjajte datoteke aplikacij

Namestite čisto kopijo nove izdaje. Prenesite datoteke, specifične za spletno mesto, ne starih aplikacijskih datotek.

Zlasti:

- začnite z novim `config.inc.php-sample`;
- prenesite zahtevane vrednosti iz starega `config.inc.php`;
- namenoma ponovno uporabite teme po meri in vsebino pogostih vprašanj; in
- ne zamenjajte novih privzetih datotek s starimi kopijami.

## Nadgradnja baze podatkov

Standardna shema ostaja pri različici 82. Namestitvenih skriptov ne izvajajte znova.

MRBS samodejno nadgradi podprte zgodovinske sheme, ko se aplikacija prvič zažene. Zahteva lahko poverilnice baze podatkov s pravicami do spreminjanja tabel.

Če običajni račun za čas izvajanja ne more spremeniti sheme, uporabite namenski račun za nadgradnjo.

## Preverjanje

Preverite gostitelja in pot v povezavi za ponastavitev gesla. V dveh sejah sočasno rezervirajte isto sobo za isti termin. Uspeti sme le ena rezervacija.

Po nadgradnji preizkusite:

- prijava in odjava;
- skrbniški dostop;
- dnevni, tedenski in mesečni pogledi;
- ustvarjanje, urejanje in brisanje;
- ponavljajoče se rezervacije;
- odobritev in registracija, kjer sta omogočeni;
- iskanje, poročila in izvoz;
- dostava elektronske pošte; in
- postopke preverjanja pristnosti ali povezovanja, kot so LDAP, SAML ali prijava prek CMS.

Preverite skrbniško stran **Help** za pričakovane različice MRBS in sheme.

## Povratek nazaj

Povrnitev zahteva tako prejšnje aplikacije kot tudi združljivo varnostno kopijo baze podatkov. Če obnovite samo datoteke, lahko ostane stara aplikacija povezana z novejšo shemo.
