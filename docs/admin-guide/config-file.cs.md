# Podrobný průvodce souborem `config.inc.php`

Soubor `web/config.inc.php` je místní konfigurací konkrétní instalace MRBS. Určuje její chování a zpravidla obsahuje citlivé údaje. Zacházejte s ním jako s produkční konfigurací, nikoli jako se zdrojovým souborem aplikace.

## Vytvořte soubor

MRBS obsahuje ukázkový soubor `web/config.inc.php-sample`, aktivní soubor `config.inc.php` však záměrně nedodává.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Vždy vycházejte z ukázky dodané se stejnou verzí MRBS. Starší ukázkový soubor nepřebírejte beze změny.

## Jak se načítá konfigurace

Společný zaváděcí kód načítá konfiguraci v tomto pořadí:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. interní ověřování a zpracování kompatibility

Pozdější přiřazení přepisují dřívější. Krátký soubor `config.inc.php` tak může změnit výchozí nastavení aplikace, aniž by bylo nutné upravovat soubory dodané s vydáním.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Hodnoty oblastí již uložené v databázi upravujte v části **Místnosti**. Změna souboru `areadefaults.inc.php` ani odpovídajícího nastavení v `config.inc.php` stávající oblasti nezmění.

## PHP syntaxe

Konfigurace je spustitelný kód PHP. Každý příkaz končí středníkem; řetězce mohou být uzavřeny v jednoduchých nebo dvojitých uvozovkách:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Používejte skutečné logické hodnoty PHP, nikoli řetězce:

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Wrong: this is a non-empty string
```

Pole lze zapsat kteroukoli podporovanou syntaxí PHP:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Nepřidávejte závěrečnou značku `?>`. Může zavést náhodný výstup a přerušit záhlaví nebo soubory cookie.

## Minimální nastavení

Nový web obvykle potřebuje časové pásmo místnosti a připojení k databázi:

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

Uložte `$db_login` a `$db_password` do souboru mimo kořenový adresář webu. Načtěte jej v [`config.inc.php`](../getting-started/installation.md) pomocí absolutní cesty.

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

U instalace PostgreSQL s více schématy lze nastavit:

```php
$db_schema = 'public';
```

Předpona tabulky musí odpovídat nainstalovanému schématu:

```php
$db_tbl_prefix = 'mrbs_';
```

Trvalá připojení jsou ve výchozím nastavení vypnuta. Zapínejte je pouze tehdy, pokud měření prokáže skutečnou potřebu a rozumíte jejich vlivu na transakce a zámky.

## Nastavení adres URL a reverzní proxy

Pro obnovu hesla u `db` zadejte do `$url_base` úplnou veřejnou adresu URL včetně protokolu, hostitele a cesty. Jinak odkaz zmizí a žádosti se přesměrují na přihlášení.

MRBS obvykle odvodí vlastní adresu URL z požadavku. Pokud je to kvůli reverzní proxy, předponě cesty nebo neobvyklému nastavení virtuálního hostitele nespolehlivé, zkopírujte příslušná nastavení ze souboru `systemdefaults.inc.php` a veřejnou základní adresu zadejte výslovně.

Externí adresa URL musí používat protokol a název serveru, které vidí uživatelé. Proxy nastavte tak, aby předávala důvěryhodné údaje o protokolu a serveru a odmítala nedůvěryhodné hlavičky Host.

Po změně chování adresy URL otestujte:

- přesměrování po přihlášení;
- odkazy v e-mailu;
- adresy URL iCalendar;
- výstupní odkazy kiosků;
- odkazy v režimu více webů;
- HTTP-to-HTTPS přesměrování.

[Obnova hesla](../authentication/database.md)

## Ověřování a relace

Metoda ověřování kontroluje identitu; metoda relace ji získává a uchovává.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

Externí systémy přidávají svá vlastní nastavení, například:

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Ukázkové uživatele ani hesla nepřebírejte do produkční konfigurace. Výslovně nastavte přiřazení role správce a otestujte běžného uživatele i správce. Viz kapitola [Ověřování](../authentication/index.md).

```php
$auth['session_php']['user_refresh_interval'] = 24 * 3600;
$auth['session_php']['use_internal_php_handler'] = false;
```

První požadavek po 24 hodinách obnoví profil. Interval 0 obnovu vypne. Při použití interního správce PHP systém MRBS nešifruje data relace.

### Relace s cookies {#session-cookie}

`$auth['session'] = 'cookie'`

Pokud `$auth['session_cookie']['secret']` chybí, je prázdný nebo má původní výchozí hodnotu, MRBS vygeneruje náhodný podpisový klíč a uloží ho do databáze. Uživatelé se musí znovu přihlásit.

Volba `$auth['session_cookie']['include_ip']` nyní funguje. Při výchozím nastavení `true` vyžaduje změna IP adresy nové přihlášení. Hodnotu `false` zvolte jen tehdy, pokud časté změny adresy komplikují přístup.

## Kontrola přístupu

Nastavení pod `$auth` řídí veřejnou viditelnost a privilegované chování při rezervaci:

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

Související nastavení posuzujte společně. Veřejný kalendář, veřejné sestavy, režim kiosku a soukromé rezervace mohou zpřístupnit různé údaje.

## Kalendář a rozhraní

Mezi běžné globální přepisy patří:

```php
$default_view = 'week';
$weekstarts = 1;                 // Monday
$display_mincals = true;
$show_timeline = true;
$kiosk_mode_enabled = false;
```

Formát data a času závisí na národním prostředí. Chcete-li jej změnit, zkopírujte raději celý příslušný záznam `$datetime_formats`, než abyste jej po částech sestavovali znovu.

## Pravidla rezervace

Řada pravidel rezervací přísluší konkrétní oblasti a spravuje se v databázi. Globální nastavení mohou vynucovat limity napříč oblastmi nebo omezovat dostupné možnosti.

Změny pravidel seskupte do jedné zřetelně označené části a zdokumentujte jejich provozní důvod:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Na hranicích nastavených limitů otestujte opakované a vícedenní rezervace i rezervace správců.

## E-mail

Zvolte způsob odesílání a nastavte odesílatele, příjemce, události a přenos:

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

Ověřování certifikátu ponechte zapnuté. Viz kapitola [E-mailová oznámení](email.md).

## Jazyk a místní terminologie

Nastavte pevný výchozí jazyk pouze v případě, že vyjednávání prohlížeče není vhodné:

```php
$default_language_tokens = 'de';
```

Jednotlivé popisky můžete změnit bez úpravy souborů `web/lang/lang.*`:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Pomocí `$vocab_override` zachováte místní terminologii i při aktualizacích. Úplný postup popisuje kapitola [Texty a překlady](text-and-translations.md).

## Vlastní pole

Vlastním databázovým sloupcům lze pomocí konfigurace přiřadit popisek a způsob zobrazení:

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

## Načtení citlivých údajů z jiného souboru

`config.inc.php` může obsahovat další soubor, ale cesta musí být absolutní:

```php
require '/etc/mrbs/database-secrets.php';
```

Vložený soubor má vracet nebo přiřazovat pouze očekávané hodnoty a musí být čitelný pro proces PHP. Uchovávejte jej mimo kořenový adresář webu.

Proměnné prostředí lze také číst explicitně:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Ověřte, že požadovaná hodnota skutečně existuje; prázdný citlivý údaj nikdy bez upozornění nepřijímejte.

## Provoz více webů

Režim více webů používá globální konfiguraci a konfiguraci jednotlivých webů v adresáři `sites/<site>/`. Každý web potřebuje přinejmenším vlastní předponu tabulek:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Ověřování, pošta, motiv a další nastavení se mohou lišit podle webu. Viz kapitola [Provoz více webů](../operations/multisite.md).

## Ladění

Chování ladění povolte pouze dočasně a nikdy jej nevystavujte nedůvěryhodným uživatelům. Výstup ladění specifický pro integraci může obsahovat data adresáře, záhlaví, podrobnosti o poštovním serveru nebo osobní informace.

Zapisování přihlašovacích údajů do protokolu ponechte vypnuté:

```php
$auth['log_credentials'] = false;
```

## Údržba s ohledem na aktualizace

Při každé aktualizaci MRBS:

1. Zálohujte aktivní konfiguraci.
2. Začněte od nového vydání `config.inc.php-sample`.
3. Porovnejte své dosavadní změny s novými výchozími hodnotami.
4. Přeneste pouze záměrná nastavení.
5. Odstraňte zastaralé proměnné hlášené kontrolami kompatibility.
6. Spusťte ověření syntaxe a funkční testy.

Nekopírujte do nové konfigurace kompletní starý soubor s výchozími hodnotami. Skryli byste tím nové výchozí nastavení a zkomplikovali další aktualizace.

## Kontrolní seznam ověření

```console
php -l /var/www/mrbs/config.inc.php
```

Poté ověřte:

- verzi aplikace a databáze na stránce **Nápověda**;
- připojení k databázi a předpona tabulky;
- časové pásmo místnosti a chování při přechodu na letní čas;
- mapování přihlášení, odhlášení, vypršení platnosti a správce;
- veřejné zobrazení a zobrazení soukromých údajů;
- vytváření, úpravu, odstraňování a opakování rezervací i hraniční hodnoty pravidel;
- odesílatel e-mailu, příjemci a TLS;
- sestavy, exporty, režim kiosku a režim více webů, pokud je používáte;
- protokoly bez hesel nebo soukromých dat.

## Doporučené rozvržení souboru

Udržujte soubor krátký a seskupený:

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

U každé méně zřejmé změny uveďte, proč ji instalace potřebuje.
