# `config.inc.php` do hloubky

`web/config.inc.php` je konfigurační soubor pro MRBS vlastněný instalací. Obsahuje chování specifické pro web a obvykle obsahuje tajemství. Považujte jej za produkční konfiguraci, nikoli jako zdrojový soubor aplikace.

## Vytvořte soubor

MRBS odesílá `web/config.inc.php-sample`, ale záměrně nezasílá aktivní `config.inc.php`.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Začněte ukázkou ze stejného vydání MRBS. Nepřenášejte starý vzorek v nezměněném stavu.

## Jak se načítá konfigurace

Sdílený bootstrap načte konfiguraci v tomto pořadí:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. interní ověřování a zpracování kompatibility

Pozdější přiřazení přepíší dřívější. To je důvod, proč krátké `config.inc.php` může nahradit výchozí nastavení aplikace bez úpravy souborů vydání.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Hodnoty ploch již uložené v databázi se upravují prostřednictvím **Místnosti**. Změna `areadefaults.inc.php` nebo přepsání v `config.inc.php` nepřepíše existující oblasti.

## PHP syntaxe

Konfigurace je spustitelná PHP. Každý příkaz končí středníkem. Řetězce mohou používat jednoduché nebo dvojité uvozovky:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Použijte skutečné PHP booleany, nikoli řetězce:

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Wrong: this is a non-empty string
```

Pole mohou používat buď podporovanou syntaxi PHP:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Nepřidávejte závěrečnou značku `?>`. Může zavést náhodný výstup a přerušit záhlaví nebo soubory cookie.

## Minimální nastavení

Nový web obvykle potřebuje časové pásmo místnosti a připojení k databázi:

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

Použijte časové pásmo, ve kterém se místnosti nacházejí. Může se lišit od časového pásma serveru.

## Konfigurace databáze

### Vyberte databázi

```php
$dbsys = 'mysql'; // MySQL or MariaDB
```

nebo:

```php
$dbsys = 'pgsql'; // PostgreSQL
```

### Chování připojení

`localhost` může vybrat Unix socket v závislosti na ovladači. Použijte `127.0.0.1` k vynucení TCP pro MySQL. Nestandardní port lze zadat samostatně:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

PostgreSQL instalace s několika schématy lze nastavit:

```php
$db_schema = 'public';
```

Předpona tabulky musí odpovídat nainstalovanému schématu:

```php
$db_tbl_prefix = 'mrbs_';
```

Trvalá připojení jsou ve výchozím nastavení zakázána. Povolte je pouze po změření skutečné potřeby a pochopení jejich interakce s transakcemi a zámky.

## Nastavení URL a reverzního proxy

MRBS obvykle odvozuje svou adresu URL z požadavku. Pokud je to kvůli reverznímu proxy, předponě cesty nebo neobvyklému nastavení virtuálního hostitele nespolehlivé, zkopírujte příslušná nastavení URL z `systemdefaults.inc.php` a nastavte explicitní veřejnou základnu.

Externí adresa URL musí používat schéma a hostitele, které vidí uživatelé. Nakonfigurujte proxy tak, aby předával důvěryhodné schéma a informace o hostiteli a odmítal nedůvěryhodné hlavičky hostitele.

Po změně chování adresy URL otestujte:

- přesměrování po přihlášení;
- odkazy v e-mailu;
- adresy URL iCalendar;
- výstupní odkazy kiosků;
- odkazy na více stránek; a
- HTTP-to-HTTPS přesměrování.

## Autentizace a relace

Autentizace ověřuje identitu; metoda relace jej získává a uchovává.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

Externí systémy přidávají svá vlastní nastavení, například:

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Nekopírujte ukázkové uživatele nebo hesla do produkce. Explicitně mapujte přístup správce a otestujte běžného uživatele i správce. Viz [Autentizace](../authentication/index.md).

## Kontrola přístupu

Nastavení pod `$auth` řídí veřejnou viditelnost a privilegované chování při rezervaci:

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

Společně zkontrolujte související nastavení. Veřejný kalendář, veřejná zpráva, kiosek a soukromá rezervace mohou odhalit různé informace.

## Kalendář a rozhraní

Mezi běžné globální přepisy patří:

```php
$default_view = 'week';
$weekstarts = 1;                 // Monday
$display_mincals = true;
$show_timeline = true;
$kiosk_mode_enabled = false;
```

Formátování data a času je závislé na národním prostředí. Při přepisování formátu raději zkopírujte celý příslušný záznam `$datetime_formats`, než jej částečně rekonstruujte.

## Pravidla rezervace

Mnoho rezervačních pravidel patří do oblasti a je spravováno v databázi. Globální nastavení mohou ukládat limity napříč oblastmi nebo omezit možnosti.

Uchovávejte přepsání zásad v jedné jasně označené sekci a zdokumentujte obchodní důvod:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Otestujte opakované, vícedenní a administrátorské rezervace na hranici zásad.

## Email

Vyberte backend a nakonfigurujte odesílatele, příjemce, události a přenos:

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

Nechte ověření certifikátu zapnuté. Viz [Upozornění e-mailem](email.md).

## Jazyk a místní znění

Nastavte pevný výchozí jazyk pouze v případě, že vyjednávání prohlížeče není vhodné:

```php
$default_language_tokens = 'de';
```

Přepsat jednotlivé štítky bez úprav `web/lang/lang.*`:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Použití `$vocab_override` zachová místní znění během upgradů. Kompletní pracovní postup je pokryt v [Texty a překlady](text-and-translations.md).

## Vlastní pole

Vlastní databázové sloupce lze označovat a tvarovat pomocí konfigurace:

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

Nejprve je nutné provést změny databáze. Vlastní sloupec `entry` vyžaduje identický sloupec v `repeat`. Podporované typy, příklady schémat, ověřování, soukromí, pořadí polí a testování viz [Vlastní pole](custom-fields.md).

## Zahrnout tajemství z jiného souboru

`config.inc.php` může obsahovat další soubor, ale cesta musí být absolutní:

```php
require '/etc/mrbs/database-secrets.php';
```

Zahrnutý soubor by měl vrátit nebo přiřadit pouze očekávané hodnoty a měl by být čitelný pro běhové prostředí PHP. Udržujte jej mimo kořen webu.

Proměnné prostředí lze také číst explicitně:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Místo tichého přijímání prázdného tajného klíče ověřte, zda požadovaná hodnota existuje.

## Multisite

Multisite používá globální konfiguraci plus konfiguraci specifickou pro lokalitu pod `sites/<site>/`. Každý web potřebuje minimálně izolovanou předponu tabulky:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Ověřování, pošta, motiv a další nastavení se mohou lišit podle webu. Viz [Multisite](../operations/multisite.md).

## Ladění

Chování ladění povolte pouze dočasně a nikdy jej nevystavujte nedůvěryhodným uživatelům. Výstup ladění specifický pro integraci může obsahovat data adresáře, záhlaví, podrobnosti o poštovním serveru nebo osobní informace.

Ponechat protokolování přihlašovacích údajů zakázáno:

```php
$auth['log_credentials'] = false;
```

## Údržba bezpečná pro upgrade

Za každý upgrade MRBS:

1. Zálohujte aktivní konfiguraci.
2. Začněte od nového vydání `config.inc.php-sample`.
3. Porovnejte stará přepsání s novými výchozími hodnotami.
4. Přeneste pouze záměrná nastavení.
5. Odstraňte zastaralé proměnné hlášené kontrolami kompatibility.
6. Spusťte ověření syntaxe a funkční testy.

Vyhněte se kopírování kompletních starých výchozích nastavení do nové konfigurace; která skryje nová výchozí nastavení a ztíží pozdější upgrady.

## Kontrolní seznam ověření

```console
php -l /var/www/mrbs/config.inc.php
```

Poté ověřte:

- verze aplikace a databáze na **Nápověda**;
- připojení k databázi a předpona tabulky;
- časové pásmo místnosti a chování při přechodu na letní čas;
- mapování přihlášení, odhlášení, vypršení platnosti a správce;
- veřejné a soukromé pohledy;
- vytvářet, upravovat, mazat, opakovat a hranice zásad;
- odesílatel e-mailu, příjemci a TLS;
- zprávy, exporty, kiosky a více míst, kde se používají; a
- protokoly bez hesel nebo soukromých dat.

## Doporučené rozvržení souboru

Udržujte soubor krátký a seskupený:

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

Každé nezřejmé přepsání by mělo vysvětlit, proč to instalace potřebuje.
