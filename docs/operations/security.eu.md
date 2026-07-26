# Segurtasuna

Segurtasuna web zerbitzariaren, PHP, datu-basearen, MRBS konfigurazioaren eta hautatutako identitate-hornitzailearen araberakoa da.

## Mantendu softwarea eguneratuta

MRBS 1.12.2-k segurtasun-konponketak ditu, irekitako birbideratzeen eta zerbitzariaren aldeko eskaera faltsutzearen aurkako babesak barne. Monitoreatu geroagoko bertsioak eta segurtasun-aholkuak 1.12.2 betirako une gisa tratatu beharrean.

Mantendu PHP, datu-basea, web zerbitzaria eta sistema eragilea onartzen diren saltzaileen bizi-zikloetan.

## Babestu konfigurazioa eta garraioa

- Hornitu MRBS HTTPS baino gehiago.
- Mugatu sarbidea `config.inc.php`.
- Mantendu datu-basea, SMTP, LDAP eta API kredentzialak iturburu-kontroletik kanpo.
- Egiaztatu TLS parekoak eta ostalari-izenak.
- Biratu kredentzialak ustezko esposizioaren ondoren.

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

Ez erakutsi probako utilitateak, SQL scriptak, babeskopiak, erregistroak edo konfigurazio kopiak web zerbitzariaren bidez. `testdata.php` bezalako fitxategiak probak egiteko dira eta ezin dira publikoki eskura egon.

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
- babeskopia zaharberritzea;
- mendekotasun eta kaleratze eguneraketak; eta
- web eta aplikazioen erregistroak ustekabeko sarbidea izateko.