# Baldintzak

MRBS 1.14.2 PHP aplikazio bat da, MySQL, MariaDB edo PostgreSQL datu-basea erabiltzen duena. Prestatu aplikazio-zerbitzaria eta datu-basea fitxategiak instalatu aurretik.

## Onartutako plataforma

| Osagaia | Gutxienekoa | Gomendagarria |
| --- | --- | --- |
| PHP | 7.2.5 | Une honetan onartzen den PHP bertsioa |
| MySQL | 5.5.3 | 5.7.5 edo geroago |
| MariaDB | MySQL bertsio bateragarria | 10.0.2 edo berriagoa |
| PostgreSQL | 8.2 | Une honetan onartzen den PostgreSQL bertsioa |
| Arakatzailea | Arakatzaile modernoa | JavaScript gaituta |

MRBS PHP-k onartzen duen edozein web zerbitzaritan exekutatu daiteke. Apache, nginx PHP-FPM-rekin eta IIS aukera arruntak dira.

!!! note "Bertsio-esparrua"

    Hauek dira MRBS 1.14.2-rekin argitaratutako baldintzak. Zure sistema eragileak eta datu-baseen hornitzaileak onartzen diren bertsio berriak ezar ditzakete.

Windows (`ext`, `nw`) · PHP 8.1.29+ / 8.2.20+ / 8.3.8+ / 8.4+ · [`AUTHENTICATION.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/AUTHENTICATION.md)

## PHP luzapenak

Instalatu erabili nahi duzun datu-basearen luzapena, behean eskatutako eta gomendatutako luzapenekin batera.

| Luzapena | Egoera | Helburua |
| --- | --- | --- |
| `iconv` | Beharrezkoa | Karaktere-multzoen bihurketa eta nazioartekotzea |
| `pdo_mysql` | Beharrezkoa da MySQL/MariaDB | Datu-basearen konexioa |
| `pdo_pgsql` | Beharrezkoa PostgreSQL | Datu-basearen konexioa |
| `intl` | Gomendagarria | Tokaleen araberako formatua eta ordenazioa |
| `mbstring` | Gomendagarria | Byte anitzeko kateen kudeaketa |

Beste funtzio batzuek luzapen gehigarriak behar ditzakete. LDAP autentifikazioak `ldap` behar du; IMAP autentifikazioak, berriz, `imap`; eta integrazio batzuek beren eskakizunak dituzte.

Egiaztatu komando-lerroan aktibo dagoen PHP instalazioa:

```console
php --version
php --modules
```

Web zerbitzariak PHP instalazio desberdin bat erabil dezake. Konfiguratu ondoren, administratzaile batek **Laguntza** MRBSn ireki dezake web aplikazioak erabiltzen duen PHP bertsioa eta kargatutako luzapenak ikusteko.

## Datu-baserako sarbidea

Sortu honako hauek:

- MRBSrako datu-base huts bat;
- MRBSk exekuzioan erabiliko duen datu-baseko kontu bat; eta
- instalazioan eta bertsio-berritzean eskema aldatzeko baimena duten kredentzialak.

Berritze-kontua pribilegio baxuagoko exekuzio-denbora-kontutik bereiz daiteke. Egin beti datu-basearen babeskopiak bertsio berritu aurretik.

## Jarraitu aurretik

Jakin beharko zenuke:

- erreserbatzen ari diren gelen ordu-zona;
- MySQL/MariaDB edo PostgreSQL erabiliko duzun;
- datu-basearen ostalaria, izena, erabiltzaile-izena eta pasahitza;
- MRBS zer URL publikotan egongo den erabilgarri; eta
- zein [autentifikazio metodoa](../authentication/index.md) erabili nahi duzun.

Jarraitu [Instalazioa](installation.md)-rekin.
