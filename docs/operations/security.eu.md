# Segurtasuna

Segurtasuna web-zerbitzariaren, PHPren, datu-basearen, MRBS konfigurazioaren eta hautatutako identitate-hornitzailearen araberakoa da.

## Mantendu softwarea eguneratuta

- **1.14.2** · MRBSk ez dio jaramonik egiten lehengo sinadura-gako ezagunari, eta cookie bidezko saioak bezeroaren IP helbideari lotzen dizkio lehenespenez.
- **1.14.1** · MRBSk blokeatu egiten ditu saioa hasteko esteka manipulatuen bidez beste webgune batzuetara egindako birbideratzeak.
- **1.14.0** · Bertsio honek XSS ahuleziak konpontzen ditu egutegiak inportatzean agertzen diren mezuetan eta DataTables-en inprimatze-ikuspegian.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)

!!! warning

    Kendu `checklang.php` fitxategiaren kopia zaharrak web-direktoriotik.
    [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)

[1.14.0 / 1.14.1 → 1.14.2](upgrading.md) · [MRBS 1.14.2 bertsioaren oharrak](../reference/release-notes.md) · [`SECURITY.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/SECURITY.md)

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
{: #credentials }

```php
$auth['log_credentials'] = false;
```

Lehenespenez, MRBSk erabiltzaile-izenak, pasahitzak eta pasahitzak berrezartzeko eta txostenak ikusteko gakoak ezkutatzen ditu errore-erregistroko GET eta POST datuetan.

## Errutinaren berrikuspena

Berrikusi aldizka:

- administratzaile kontuak;
- eremuko eta gelako administratzaileen kontaktuak;
- txosten publikoaren gakoak;
- identitate-hornitzaileen sekretuak;
- babeskopiak leheneratzeko gaitasuna;
- mendekotasunen eta bertsioen eguneratzeak; eta
- web eta aplikazioen erregistroak ustekabeko sarbidea izateko.
