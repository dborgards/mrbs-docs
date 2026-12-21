# Konfiguracija

MRBS prvo učitava podrazumevane vrednosti aplikacije, a zatim primenjuje podešavanja konkretne instalacije.

## Konfiguracioni fajlovi

| File | Svrha | Izmeniti direktno? |
| --- | --- | --- |
| `config.inc.php` | Podešavanja i tajne specifične za sajt | Da |
| `config.inc.php-sample` | Polazna tačka za novu konfiguraciju | Kopiraj |
| `systemdefaults.inc.php` | Dokumentovane podrazumevane vrednosti aplikacije | br |
| `areadefaults.inc.php` | Podrazumevane vrednosti za novostvorene oblasti | br |

Da biste promenili postavku, kopirajte relevantnu dodelu iz podrazumevane datoteke u `config.inc.php`, a zatim promenite kopiranu vrednost.

```php
// Copied from systemdefaults.inc.php and overridden for this site.
$default_view = "week";
```

!!! danger „Ne izlagati konfiguraciju“

    `config.inc.php` sadrži bazu podataka i eventualno akreditive pošte ili dobavljača identiteta. Ograničite pristup datotekama i nikada ne urezujte proizvodnu konfiguraciju.

## Minimalna konfiguracija

Nova instalacija obično zahteva:

```php
$timezone = "Europe/Berlin";

$url_base = "https://example.org/mrbs";
$dbsys = "mysql";
$db_host = "localhost";
$db_database = "mrbs";
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = "mrbs_";
```

Sačuvajte `$db_login` i `$db_password` u datoteci izvan osnovnog direktorijuma veb lokacije. Uključite je u [`config.inc.php`](../getting-started/installation.md) pomoću apsolutne putanje.

[Resetovanje lozinke](../authentication/database.md) · `db` / `$url_base`

## Podrazumevane postavke sistema i područja

Podrazumevane vrednosti sistema se primenjuju globalno osim ako se ne zamene. Podrazumevane vrednosti oblasti inicijalizuju nove zapise oblasti.

Za postojeće oblasti koristite interfejs administracije. Ovo je uobičajen izvor zabune: promena podrazumevane oblasti ne prepisuje postojeće zapise baze podataka.

## Organizujte lokalne zamene

Držite povezane zamene zajedno:

```php
/******************
 * Authentication
 ******************/
$auth["type"] = "db";
$auth["session"] = "php";

/********
 * Email
 ********/
$mail_settings['admin_backend'] = 'smtp';
$smtp_settings['host'] = 'mail.example.org';
```

Dodajte kratak razlog za neočigledna podešavanja. Izbegavajte kopiranje cele podrazumevane datoteke jer to otežava pregled budućih nadogradnji.

## Bezbedno primenite promene

1. Napravi rezervnu kopiju `config.inc.php`.
2. Promenite jednu srodnu grupu podešavanja.
3. Proverite sintaksu PHP:

   ```console
   php -l config.inc.php
   ```

4. Testirajte kao administrator, normalan korisnik i odjavljen posetilac.
5. Držite akreditive van evidencije, snimaka ekrana i izveštaja o problemima.

Koristite [referenca konfiguracije](../reference/configuration.md) da biste pronašli pravu grupu podešavanja. Za kompletan tok podešavanja i održavanja, pogledajte [`config.inc.php` u dubinu](config-file.md).
