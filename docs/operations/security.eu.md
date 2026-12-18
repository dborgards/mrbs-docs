# Segurtasuna

Segurtasuna web-zerbitzariaren, PHPren, datu-basearen, MRBS konfigurazioaren eta hautatutako identitate-hornitzailearen araberakoa da.

## Mantendu softwarea eguneratuta

Egutegia inportatzean, MRBS sistemak fitxategi-izenak kodetzen ditu erakutsi aurretik XSS erasoak saihesteko.

[GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp) · [MRBS 1.13.3 bertsioaren oharrak](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.13.3/SECURITY.md)

Mantendu PHP, datu-basea, web zerbitzaria eta sistema eragilea onartzen diren saltzaileen bizi-zikloetan.

## Babestu konfigurazioa eta garraioa

- Eskaini MRBS HTTPS bidez.
- Mugatu sarbidea `config.inc.php`.
- Mantendu datu-basea, SMTP, LDAP eta API kredentzialak iturburu-kontroletik kanpo.
- Egiaztatu TLS ziurtagiriak eta ostalari-izenak.
- Aldatu kredentzialak agerian geratu direla susmatzen baduzu.

## Datu-basearen pribilegioak

Erabili exekuzio-denborako datu-baseko kontu dedikatu bat. Eman aplikazioak behar dituen pribilegioak soilik. Erabili eskemak aldatzeko kontu bereizi bat bertsio berritzeko.

Babeskopiek erreserba eta erabiltzaileen datuak dituzte eta ekoizpen datu-basearen babes bera behar dute.

## Sarbide publikoa

Berrikusi saioa amaitutako portaera esplizituki:

- erreserbaren xehetasunen ikusgarritasuna;
- erreserba pribatuak;
- bilaketa eta txosten publikoak;
- kiosko modua;
- egutegi-esportazioak; eta
- erregistro-izenak.

Erabili `$auth['deny_public_access']` sarbide guztiek saio bat behar dutenean.

## Instalazio fitxategiak

Ez argitaratu probako utilitateak, SQL scriptak, babeskopiak, erregistroak edo konfigurazio-kopiak web-zerbitzariaren bidez. `testdata.php` bezalako fitxategiak probetarako dira, eta ez dira publikoki eskuragarri egon behar.

## Erregistratzea

Erregistratu eragiketa-erroreak kredentzial edo erreserba-eduki pribaturik gabe. Kredentzialen erregistroa lehenespenez desgaituta dago eta desgaituta egon beharko luke:

```php
$auth['log_credentials'] = false;
```

## Errutinaren berrikuspena

Berrikusi aldizka:

- administratzaile kontuak;
- eremuko eta gelako administratzaileen kontaktuak;
- txosten publikoaren gakoak;
- identitate-hornitzaileen sekretuak;
- babeskopiak leheneratzeko gaitasuna;
- mendekotasunen eta bertsioen eguneratzeak; eta
- web eta aplikazioen erregistroak ustekabeko sarbidea izateko.
