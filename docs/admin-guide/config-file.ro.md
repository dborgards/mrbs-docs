# `config.inc.php` în profunzime

`web/config.inc.php` este fișierul de configurare propriu fiecărei instalări MRBS. Acesta definește comportamentul specific site-ului și conține de obicei date confidențiale. Tratați-l ca pe o configurație de producție, nu ca pe un fișier sursă al aplicației.

## Creați fișierul

MRBS include `web/config.inc.php-sample`, dar nu furnizează în mod intenționat un fișier `config.inc.php` activ.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Începeți cu eșantionul din aceeași versiune MRBS. Nu transportați o probă veche înainte neschimbată.

## Cum se încarcă configurația

Bootstrap-ul partajat încarcă configurația în această ordine:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. validarea internă și gestionarea compatibilității

Misiunile ulterioare le înlocuiesc pe cele anterioare. Acesta este motivul pentru care un scurt `config.inc.php` poate înlocui valorile implicite ale aplicației fără a modifica fișierele de lansare.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Valorile zonei deja stocate în baza de date sunt editate prin **Săli**. Schimbarea `areadefaults.inc.php` sau o modificare în `config.inc.php` nu rescrie zonele existente.

## PHP sintaxă

Configurația este executabilă PHP. Fiecare afirmație se termină cu punct și virgulă. Șirurile pot folosi ghilimele simple sau duble:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Folosiți boolean reale PHP, nu șiruri de caractere:

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Wrong: this is a non-empty string
```

Matricele pot utiliza oricare dintre sintaxa PHP acceptate:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Nu adăugați o etichetă de închidere `?>`. Poate introduce rezultate accidentale și poate întrerupe anteturi sau cookie-uri.

## Setări minime

Un site nou are nevoie în mod normal de un fus orar al sălii și o conexiune la baza de date:

```php
$timezone = 'Europe/Berlin';

$url_base = "https://example.org/mrbs";
$dbsys = 'mysql';
$db_host = 'localhost';
$db_database = 'mrbs';
require '/etc/mrbs/database-secrets.php';
$db_tbl_prefix = 'mrbs_';
$db_persist = false;
```

Salvați `$db_login` și `$db_password` într-un fișier din afara directorului rădăcină al site-ului. Includeți-l în [`config.inc.php`](../getting-started/installation.md) folosind o cale absolută.

Utilizați fusul orar în care sunt situate sălile. Poate diferi de fusul orar al serverului.

## Configurarea bazei de date

### Selectați baza de date

```php
$dbsys = 'mysql'; // MySQL or MariaDB
```

sau:

```php
$dbsys = 'pgsql'; // PostgreSQL
```

### Comportamentul conexiunii

`localhost` poate selecta un socket Unix în funcție de driver. Utilizați `127.0.0.1` pentru a forța TCP pentru MySQL. Un port non-standard poate fi specificat separat:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

PostgreSQL instalațiile cu mai multe scheme pot seta:

```php
$db_schema = 'public';
```

Prefixul tabelului trebuie să se potrivească cu schema instalată:

```php
$db_tbl_prefix = 'mrbs_';
```

Conexiunile persistente sunt dezactivate implicit. Activați-le numai după măsurarea unei nevoi reale și înțelegerea interacțiunii lor cu tranzacțiile și blocările.

## Setări URL și proxy invers

Pentru `db`, resetarea parolei necesită în `$url_base` adresa URL publică completă, cu protocol, gazdă și cale. Altfel, linkul este ascuns, iar cererile revin la autentificare.

MRBS își derivă de obicei adresa URL din solicitare. Când un proxy invers, un prefix de cale sau o configurare neobișnuită a gazdei virtuale face acest lucru nesigur, copiați setările URL relevante din `systemdefaults.inc.php` și setați o bază publică explicită.

Adresa URL externă trebuie să utilizeze schema și gazda văzute de utilizatori. Configurați proxy-ul pentru a transmite informații despre schemă și gazdă de încredere și pentru a respinge anteturile gazdei care nu sunt de încredere.

După modificarea comportamentului adresei URL, testați:

- redirecționări după autentificare;
- link-uri în e-mail;
- URL-uri iCalendar;
- legături de ieșire la chioșc;
- link-uri multisite; şi
- redirecționări HTTP-to-HTTPS.

[Resetarea parolei](../authentication/database.md)

## Autentificare și sesiuni

Autentificarea verifică identitatea; metoda sesiunii o obtine si retine.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

Sistemele externe își adaugă propriile setări, de exemplu:

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Nu copiați exemple de utilizatori sau parole în producție. Hartă accesul administratorului în mod explicit și testează un utilizator normal, precum și un administrator. Vezi [Autentificare](../authentication/index.md).

```php
$auth['session_php']['user_refresh_interval'] = 24 * 3600;
$auth['session_php']['use_internal_php_handler'] = false;
```

Prima cerere după 24 de ore actualizează profilul. Intervalul 0 dezactivează verificarea. Cu gestionarul intern PHP, MRBS nu criptează sesiunile.

### Sesiuni cu module cookie {#session-cookie}

`$auth['session'] = 'cookie'`

Dacă `$auth['session_cookie']['secret']` lipsește, este gol sau păstrează vechea valoare implicită, MRBS generează o cheie de semnare aleatorie și o stochează în baza de date. Utilizatorii trebuie să se autentifice din nou.

Opțiunea `$auth['session_cookie']['include_ip']` funcționează acum. Cu valoarea implicită `true`, schimbarea adresei IP impune o nouă autentificare. Alegeți `false` doar dacă schimbările frecvente îngreunează accesul.

## Control acces

Setările din `$auth` controlează vizibilitatea publică și comportamentul de rezervare privilegiat:

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

Examinați împreună setările asociate. Un calendar public, un raport public, un chioșc și o rezervare privată pot expune diferite informații.

## Calendar și interfață

Modificarile globale comune includ:

```php
$default_view = 'week';
$weekstarts = 1;                 // Monday
$display_mincals = true;
$show_timeline = true;
$kiosk_mode_enabled = false;
```

Formatarea datei și orei ține cont de local. Copiați intrarea completă relevantă `$datetime_formats` atunci când înlocuiți un format, în loc să-l reconstruiți parțial.

## Reguli de rezervare

Multe reguli de rezervare aparțin unei zone și sunt administrate în baza de date. Setările globale pot impune limite în zone sau pot restricționa capabilitățile.

Păstrați modificările politicii într-o secțiune clar etichetată și documentați motivul comercial:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Testați rezervările recurente, pe mai multe zile și ale administratorului la limita politicii.

## E-mail

Alegeți metoda de trimitere și configurați expeditorul, destinatarii, evenimentele și conexiunea:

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

Păstrați activată verificarea certificatului. Vezi [Notificări prin e-mail](email.md).

## Limba și formularea locală

Setați o limbă implicită fixă numai atunci când negocierea browserului nu este adecvată:

```php
$default_language_tokens = 'de';
```

Ignorați etichetele individuale fără a edita `web/lang/lang.*`:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Utilizarea `$vocab_override` păstrează formularea locală în timpul actualizărilor. Fluxul de lucru complet este acoperit în [Text și traduceri](text-and-translations.md).

## Câmpuri personalizate

Coloanele personalizate ale bazei de date pot fi etichetate și modelate prin configurație:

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

Modificările bazei de date trebuie finalizate mai întâi. O coloană personalizată `entry` necesită o coloană identică în `repeat`. Consultați [Câmpuri personalizate](custom-fields.md) pentru tipurile acceptate, exemple de schemă, validare, confidențialitate, ordine de câmp și testare.

## Includeți secrete dintr-un alt fișier

`config.inc.php` poate include un alt fișier, dar calea trebuie să fie absolută:

```php
require '/etc/mrbs/database-secrets.php';
```

Fișierul inclus ar trebui să returneze sau să atribuie numai valorile așteptate și să poată fi citit de PHP. Păstrați-l în afara rădăcinii documentelor web.

Variabilele de mediu pot fi citite și în mod explicit:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Validați că există o valoare necesară în loc să acceptați în tăcere un secret gol.

## Multisite

Multisite utilizează configurația globală plus o configurație specifică site-ului sub `sites/<site>/`. Cel puțin, fiecare site are nevoie de un prefix de tabel izolat:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Autentificarea, e-mailul, tema și alte setări pot diferi în funcție de site. Vezi [Multisite](../operations/multisite.md).

## Depanare

Activați comportamentul de depanare doar temporar și nu îl expuneți niciodată utilizatorilor neîncrezători. Ieșirea de depanare specifică integrării poate conține date de director, anteturi, detalii despre serverul de e-mail sau informații personale.

Păstrați dezactivată înregistrarea acreditărilor:

```php
$auth['log_credentials'] = false;
```

## Întreținere în siguranță pentru upgrade

Pentru fiecare upgrade MRBS:

1. Faceți o copie de rezervă a configurației active.
2. Începeți de la noua versiune `config.inc.php-sample`.
3. Comparați anulări vechi cu valorile implicite noi.
4. Transferați numai setările intenționate.
5. Eliminați variabilele învechite raportate de verificările de compatibilitate.
6. Rulați validarea sintaxelor și teste funcționale.

Evitați copierea setărilor implicite vechi complete în noua configurație; care ascunde noile valori implicite și îngreunează upgrade-urile ulterioare.

## Lista de verificare pentru validare

```console
php -l /var/www/mrbs/config.inc.php
```

Apoi verificați:

- versiunile aplicației și bazei de date pe **Ajutor**;
- conexiune la baza de date și prefix de tabel;
- fusul orar al sălii și comportamentul de vară;
- autentificare, deconectare, expirare și mapare administrator;
- vederi publice și private;
- crearea, editarea, ștergerea, recurența și limitele politicii;
- expeditorul de e-mail, destinatarii și TLS;
- rapoarte, exporturi, chioșc și multisite acolo unde sunt utilizate; şi
- jurnalele fără parole sau date private.

## Aspect recomandat pentru fișiere

Păstrați fișierul scurt și grupat:

```php
<?php
declare(strict_types=1);
namespace MRBS;

// Timezone
$timezone = 'Europe/Berlin';
$url_base = "https://example.org/mrbs";

// Database
$dbsys = 'mysql';
// ...

// Authentication
$auth['type'] = 'db';
$auth['session'] = 'php';

// Site-specific overrides
// ...
```

Fiecare modificare neevidentă ar trebui să explice de ce instalația are nevoie de ea.
