# `config.inc.php` i dybden

`web/config.inc.php` er den installationsejede konfigurationsfil for MRBS. Den indeholder stedspecifik adfærd og indeholder normalt hemmeligheder. Behandl det som produktionskonfiguration, ikke som en programkildefil.

## Opret filen

MRBS sender `web/config.inc.php-sample`, men sender bevidst ikke en aktiv `config.inc.php`.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Start med prøven fra den samme MRBS-udgivelse. Bær ikke en gammel prøve uændret videre.

## Hvordan konfigurationen indlæses

Den delte bootstrap indlæser konfigurationen i denne rækkefølge:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. intern validering og kompatibilitetshåndtering

Senere opgaver tilsidesætter tidligere. Dette er grunden til, at en kort `config.inc.php` kan erstatte applikationsstandarder uden at ændre udgivelsesfiler.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Områdeværdier, der allerede er gemt i databasen, redigeres gennem **Rooms**. Ændring af `areadefaults.inc.php` eller en tilsidesættelse i `config.inc.php` omskriver ikke eksisterende områder.

## PHP syntaks

Konfigurationen er eksekverbar PHP. Hvert udsagn slutter med et semikolon. Strings kan bruge enkelte eller dobbelte anførselstegn:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Brug rigtige PHP booleans, ikke strenge:

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Wrong: this is a non-empty string
```

Arrays kan bruge enten understøttet PHP syntaks:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Tilføj ikke et afsluttende `?>`-tag. Det kan introducere utilsigtet output og bryde overskrifter eller cookies.

## Minimumsindstillinger

Et nyt websted har normalt brug for en tidszone og en databaseforbindelse:

```php
$timezone = 'Europe/Berlin';

$dbsys = 'mysql';
$db_host = 'localhost';
$db_database = 'mrbs';
$db_login = 'mrbs';
$db_password = 'replace-this-password';
$db_tbl_prefix = 'mrbs_';
$db_persist = false;
```

Brug den tidszone, hvor rummene er placeret. Det kan afvige fra serverens tidszone.

## Database konfiguration

### Vælg databasen

```php
$dbsys = 'mysql'; // MySQL or MariaDB
```

eller:

```php
$dbsys = 'pgsql'; // PostgreSQL
```

### Forbindelsesadfærd

`localhost` kan vælge et Unix-stik afhængigt af driveren. Brug `127.0.0.1` til at tvinge TCP til MySQL. En ikke-standard port kan specificeres separat:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

PostgreSQL installationer med flere skemaer kan indstille:

```php
$db_schema = 'public';
```

Tabelpræfikset skal matche det installerede skema:

```php
$db_tbl_prefix = 'mrbs_';
```

Vedvarende forbindelser er som standard deaktiveret. Aktiver dem kun efter at have målt et reelt behov og forstået deres interaktion med transaktioner og låse.

## Indstillinger for URL og omvendt proxy

MRBS udleder normalt sin URL fra anmodningen. Når en omvendt proxy, stipræfiks eller usædvanlig virtuel værtsopsætning gør dette upålideligt, skal du kopiere de relevante URL-indstillinger fra `systemdefaults.inc.php` og angive en eksplicit offentlig base.

Den eksterne URL skal bruge skemaet og værten set af brugerne. Konfigurer proxyen til at videregive betroede skemaer og værtsoplysninger, og afvis ikke-pålidelige værtsheadere.

Efter at have ændret URL-adfærd, test:

- omdirigeringer efter login;
- links i e-mail;
- iCalendar URL'er;
- kiosk exit links;
- multisite links; og
- HTTP-til-HTTPS omdirigeringer.

## Autentificering og sessioner

Autentificering verificerer identitet; sessionsmetoden henter og bevarer den.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

Eksterne systemer tilføjer deres egne indstillinger, for eksempel:

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Kopier ikke prøvebrugere eller adgangskoder til produktion. Kort administratoradgang eksplicit og test en normal bruger såvel som en administrator. Se [Autentificering](../authentication/index.md).

## Adgangskontrol

Indstillinger under `$auth` styrer offentlig synlighed og privilegeret bookingadfærd:

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

Gennemgå relaterede indstillinger sammen. En offentlig kalender, offentlig rapport, kiosk og privat booking kan afsløre forskellige oplysninger.

## Kalender og interface

Almindelige globale tilsidesættelser omfatter:

```php
$default_view = 'week';
$weekstarts = 1;                 // Monday
$display_mincals = true;
$show_timeline = true;
$kiosk_mode_enabled = false;
```

Formatering af dato og klokkeslæt er lokaliseret. Kopier hele den relevante `$datetime_formats`-post, når du tilsidesætter et format i stedet for delvist at rekonstruere det.

## Booking regler

Mange bookingregler hører til et område og administreres i databasen. Globale indstillinger kan pålægge grænser på tværs af områder eller begrænse muligheder.

Gem politiktilsidesættelser i én tydeligt mærket sektion, og dokumentér forretningsårsagen:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Test tilbagevendende, flerdages- og administratorbookinger ved politikgrænsen.

## E-mail

Vælg en backend og konfigurer afsender, modtagere, begivenheder og transport:

```php
$mail_settings['admin_backend'] = 'smtp';
$mail_settings['from'] = 'mrbs@example.org';
$mail_settings['booker'] = true;

$smtp_settings['host'] = 'mail.example.org';
$smtp_settings['port'] = 587;
$smtp_settings['auth'] = true;
$smtp_settings['secure'] = 'tls';
$smtp_settings['username'] = 'mrbs@example.org';
$smtp_settings['password'] = 'replace-this-password';
```

Hold certifikatbekræftelse aktiveret. Se [E-mail notifikationer](email.md).

## Sprog og lokal formulering

Indstil kun et fast standardsprog, når browserforhandling er uegnet:

```php
$default_language_tokens = 'de';
```

Tilsidesæt individuelle etiketter uden at redigere `web/lang/lang.*`:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Brug af `$vocab_override` bevarer den lokale formulering under opgraderinger. Hele arbejdsgangen er dækket i [Tekst og oversættelser](text-and-translations.md).

## Brugerdefinerede felter

Brugerdefinerede databasekolonner kan mærkes og formes gennem konfiguration:

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$select_options['entry.catering'] = array(
    'c' => 'Coffee',
    's' => 'Sandwiches',
    'h' => 'Hot lunch'
);
$is_mandatory_field['entry.catering'] = true;
$is_private_field['entry.refreshments'] = true;
```

Databaseændringer skal gennemføres først. En `entry` tilpasset kolonne kræver en identisk kolonne i `repeat`. Se [Brugerdefinerede felter](custom-fields.md) for understøttede typer, skemaeksempler, validering, privatliv, feltrækkefølge og test.

## Inkluder hemmeligheder fra en anden fil

`config.inc.php` kan inkludere en anden fil, men stien skal være absolut:

```php
require '/etc/mrbs/database-secrets.php';
```

Den inkluderede fil bør kun returnere eller tildele de forventede værdier og kunne læses af PHP runtime. Hold det uden for webroden.

Miljøvariabler kan også læses eksplicit:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Bekræft, at der findes en påkrævet værdi i stedet for at acceptere en tom hemmelighed.

## Multisite

Multisite bruger global konfiguration plus en stedspecifik konfiguration under `sites/<site>/`. Som minimum skal hvert websted have et isoleret tabelpræfiks:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Godkendelse, mail, tema og andre indstillinger kan variere fra sted til sted. Se [Multisite](../operations/multisite.md).

## Fejlretning

Aktiver kun fejlretningsadfærd midlertidigt og udsæt den aldrig for upålidelige brugere. Integrationsspecifik debug-output kan indeholde biblioteksdata, overskrifter, mailserverdetaljer eller personlige oplysninger.

Hold logføring af loginoplysninger deaktiveret:

```php
$auth['log_credentials'] = false;
```

## Opgraderingssikker vedligeholdelse

For hver MRBS opgradering:

1. Sikkerhedskopier den aktive konfiguration.
2. Start fra den nye udgivelses `config.inc.php-sample`.
3. Sammenlign gamle tilsidesættelser med nye standardindstillinger.
4. Overfør kun bevidste indstillinger.
5. Fjern forældede variabler rapporteret af kompatibilitetstjek.
6. Kør syntaksvalidering og funktionstest.

Undgå at kopiere de komplette gamle standardindstillinger til den nye konfiguration; der skjuler nye standardindstillinger og gør senere opgraderinger vanskelige.

## Valideringstjekliste

```console
php -l /var/www/mrbs/config.inc.php
```

Bekræft derefter:

- applikations- og databaseversioner på **Hjælp**;
- databaseforbindelse og tabelpræfiks;
- tidszone og sommertid i rummet;
- login, logout, udløb og administratorkortlægning;
- offentlige og private synspunkter;
- oprette, redigere, slette, gentage og politikgrænser;
- e-mail afsender, modtagere og TLS;
- rapporter, eksport, kiosk og multisite, hvor de anvendes; og
- logfiler uden adgangskoder eller private data.

## Anbefalet fillayout

Hold filen kort og grupperet:

```php
<?php
declare(strict_types=1);
namespace MRBS;

// Timezone
$timezone = 'Europe/Berlin';

// Database
$dbsys = 'mysql';
// ...

// Authentication
$auth['type'] = 'db';
$auth['session'] = 'php';

// Site-specific overrides
// ...
```

Enhver ikke-oplagt tilsidesættelse bør forklare, hvorfor installationen har brug for det.
