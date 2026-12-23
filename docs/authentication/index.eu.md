# Aukeratu autentifikazio-metodo bat

Autentifikazioak bi galdera bereizten ditu:

1. **Saio-metodoa:** MRBSk erabiltzailearen identitatea nola lortzen eta gordetzen duen.
2. **Autentifikazio-metodoa:** MRBSk kredentzialak nola egiaztatzen dituen.

Lehenetsiak PHP saioak eta datu-basearen autentifikazioa dira:

```php
$auth["session"] = "php";
$auth["type"] = "db";
```

[Cookie bidezko saioak](../admin-guide/config-file.md#session-cookie) (`$auth['session'] = 'cookie'`)

## Sarbide-mailak

MRBSk saioa hasi ez duten bisitariak, autentifikatutako erabiltzaileak eta administratzaileak bereizten ditu. Autentifikazioak identitatea ezartzen du; konfigurazioak edo hautatutako metodoak sarbide-maila zehazten du.

## Eskuragarri dauden metodoak 1.14.2

| Metodoa | Erabili noiz |
| --- | --- |
| `db` | MRBS erabiltzaileak eta pasahitzak kudeatu beharko lituzke |
| `db_ext` | Erabiltzaileak beste SQL datu-base batean gordetzen dira |
| `ldap` | Erakundeak LDAP edo Active Directory du |
| `imap`, `imap_php`, `pop3` | Posta-zerbitzari batek kredentzialak egiaztatzen ditu |
| `cas` | Erakundeak CAS saio-hasiera bakarreko zerbitzua erabiltzen du |
| `saml` | SAML identitate-hornitzailea eskuragarri dago SimpleSAMLphp bidez |
| `joomla`, `wordpress`, `wix` | MRBS lehendik dagoen gune-identitatea erabili beharko luke |
| `config` | Nahikoa da lokalean konfiguratutako erabiltzaile-zerrenda txiki bat |
| `ext` | Kanpoko programa fidagarri batek egiaztapena egiten du |
| `nw` | NetWare |
| `auth_basic` | Apache (`$auth['auth_basic']['passwd_file']`) |
| `crypt` | `$auth['crypt']['passwd_file']` |
| `idcheck` | mod_idcheck (`remote_user`) |
| `none` | Ez da kredentzial egiaztapenik behar |

`config` metodoak jada ez dakar adibideko konturik. Zehaztu zure erabiltzaileak `config.inc.php` fitxategiko `$auth['user']` aldagaian.

[POP3](external.md#pop3) bidezko USER/PASS autentifikazioak konexio zifratua behar du lehenespenez.

!!! warning

    Ez hautatu autentifikazio-metodo bat gaitzeko erraza delako soilik. Kontuan izan pasahitzaren jabetza, kontuaren bizi-zikloa, garraio-segurtasuna, administratzaileen mapak eta berreskuratzeko prozedurak.

## Erabakitzeko gida

- Instalazio autonomorako, hasi [datu-baseen autentifikazioa](database.md).
- Kudeatutako erakundeen direktorio baterako, erabili [LDAP](ldap.md).
- Lehendik ezarrita dagoen saio-hasiera bakarra erabiltzeko, ikusi [kanpoko identitate-hornitzaileak](external.md).
- Saihestu `config` Internetera begira dauden instalazio handietan.
- Erabili `none` erreserba-ekintzak nahita autentifikaziorik gabe uzten direnean eta beste kontrol batzuek babes egokia eskaintzen dutenean.

## Proba zabaldu aurretik

Egiaztatu saio-hasiera, saioa amaitu, saioaren iraungipena, desgaitutako kontuak, administratzaileen mapak eta portaera, nortasun-hornitzailea erabilgarri ez dagoenean.

Mantendu dokumentatutako berreskuratze-bide bat, identitate-hornitzailearen konfigurazio-errore batek administratzaile guztiak behin betiko blokeatu ez ditzan.
