# Aukeratu autentifikazio-metodo bat

Autentifikazioak bi galdera bereizten ditu:

1. **Saio-metodoa:** nola MRBS erabiltzailearen identitatea lortzen eta gogoratzen duen.
2. **Autentifikazio-metodoa:** nola egiaztatzen dituen MRBS kredentzialak.

Lehenetsiak PHP saioak eta datu-basearen autentifikazioa dira:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

## Sarbide-mailak

MRBS erabiltzaile ezezagunak, autentifikatutako erabiltzaileak eta administratzaileak ezagutzen ditu. Autentifikazioak identitatea ezartzen du; konfigurazioak edo hautatutako backendak sarbide maila zehazten du.

## Eskuragarri dauden metodoak 1.12.2

| Metodoa | Erabili noiz |
| --- | --- |
| `db` | MRBS erabiltzaileak eta pasahitzak kudeatu beharko lituzke |
| `db_ext` | Erabiltzaileak beste SQL datu-base batean gordetzen dira |
| `ldap` | Erakundeak LDAP edo Active Directory du |
| `imap`, `imap_php`, `pop3`, `smtp` | Posta-zerbitzari batek kredentzialak egiaztatzen ditu |
| `cas` | Erakundeak CAS saioa hasteko zerbitzu bakarra erabiltzen du |
| `saml` | SAML identitate-hornitzailea eskuragarri dago SimpleSAMLphp bidez |
| `joomla`, `wordpress`, `wix` | MRBS lehendik dagoen gune-identitatea erabili beharko luke |
| `config` | Nahikoa da lokalean konfiguratutako erabiltzaile-zerrenda txiki bat |
| `ext` | Kanpoko programa fidagarri batek egiaztatzea egiten du |
| `none` | Ez da kredentzial egiaztapenik behar |

!!! warning

    Ez hautatu autentifikazio-metodo bat gaitzeko erraza delako soilik. Kontuan izan pasahitzaren jabetza, kontuaren bizi-zikloa, garraio-segurtasuna, administratzaileen mapak eta berreskuratzeko prozedurak.

## Erabakitzeko gida

- Instalazio autonomorako, hasi [datu-baseen autentifikazioa](database.md).
- Kudeatutako erakundeen direktorio baterako, erabili [LDAP](ldap.md).
- Saio-hasiera bakarra ezarrita ikusteko, ikusi [kanpoko identitate-hornitzaileak](external.md).
- Saihestu `config` instalazio handiak edo Internetera begira.
- Erabili `none` erreserba-ekintzak nahita mugarik gabe daudenean eta beste kontrol batzuek muga egokia eskaintzen dutenean.

## Proba zabaldu aurretik

Egiaztatu saio-hasiera, saioa amaitu, saioaren iraungipena, desgaitutako kontuak, administratzaileen mapak eta portaera, nortasun-hornitzailea erabilgarri ez dagoenean.

Mantendu dokumentatutako berreskuratze-bide bat, identitate-hornitzailearen konfigurazio-errore batek administratzaile guztiak behin betiko blokeatu ez ditzan.