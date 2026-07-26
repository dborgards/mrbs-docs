# Kanpoko identitate-hornitzaileak

MRBS 1.12.2 lehendik dauden hainbat identitate sistemarekin integra daiteke. Hobetu zure erakundeak dagoeneko erabiltzen duen eta onartzen duen metodoa.

## CAS

Konfiguratu CAS ostalaria, ataka eta testuingurua, eta eman CA ziurtagiriaren bide fidagarria.

```php
$auth["type"] = "cas";
$auth['cas']['host'] = 'cas.example.org';
$auth['cas']['port'] = 443;
$auth['cas']['context'] = '/cas';
$auth['cas']['ca_cert_path'] = '/path/to/ca-chain.pem';
```

Mantendu zerbitzariaren baliozkotzea gaituta ekoizpenean.

## SAML

SAML laguntzak lehendik dagoen SimpleSAMLphp instalazio bat erabiltzen du. Konfiguratu bere bide absolutua, autentifikazio-iturburua eta atributuen mapak:

```php
$auth["type"] = "saml";
$auth['saml']['ssp_path'] = '/opt/simplesamlphp';
$auth['saml']['authsource'] = 'default-sp';
$auth['saml']['attr']['username'] = 'sAMAccountName';
```

Mapeatu identitate aldaezina eta bakarra MRBS erabiltzaile-izenarekin. Probatu atributuaren falta eta aldaketak, baita bide arrakastatsua ere.

## WordPress eta Joomla

Metodo hauek inguruko CMSa kargatzen dute eta bere kontuak eta rolak berrerabiltzen dituzte. Konfiguratu instalazio bide erlatiboa eta espresuki mapatu erabiltzaile eta administratzaile rolak.

CMSaren eguneratzeak integrazioaren portaeran eragina izan dezake. Probatu MRBS saioa hasi CMS eguneratze bakoitzaren ondoren.

## Wix

Wix integrazioak guneko API gako bat eta bereizgarri edo profilaren informazioa erabiltzen ditu. Mantendu API kredentzialak biltegitik kanpo eta erabili erabilgarri dauden baimenik estuenak.

## Kanpoko datu-basea

`db_ext` erabiltzaileak beste SQL datu-base batetik irakurtzen ditu. Konfiguratu irakurtzeko soilik dedikatu datu-baseko kontu bat ahal den neurrian eta hautatu pasahitz formatu egokia.

## Kanpoko programa

`ext` metodoak konfiguratutako exekutagarri bati autentifikazio-lana pasatzen dio. Tratatu programa eta argumentu guztiak segurtasunarekiko sentikorrak direla. Saihestu shell interpolazioa, mugatu fitxategi-sistemaren baimenak eta inoiz ez erregistratu pasahitzak.

## Indartze-zerrenda

- Egiaztatu identitate-hornitzailea TLS.
- Maparen administratzaileak esplizituki.
- Proba amaitzea eta saioaren iraungitzea.
- Proba desgaitu eta kendutako erabiltzaileak.
- Definitu portaera hornitzailearen geldialdi garaian.
- Mantendu berreskuratze-prozedura bat konfigurazio-akatsetarako.