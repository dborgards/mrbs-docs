# Szczegółowy opis `config.inc.php`

`web/config.inc.php` to plik konfiguracyjny zarządzany przez daną instalację MRBS. Określa zachowanie witryny i zwykle zawiera dane poufne. Traktuj go jako konfigurację produkcyjną, a nie plik źródłowy aplikacji.

## Utwórz plik

MRBS wysyła `web/config.inc.php-sample`, ale celowo nie wysyła aktywnego `config.inc.php`.

```console
cd /var/www/mrbs
cp config.inc.php-sample config.inc.php
```

Zacznij od próbki z tego samego wydania MRBS. Nie należy przenosić starej próbki w niezmienionej postaci.

## Sposób ładowania konfiguracji

Udostępniony bootstrap ładuje konfigurację w następującej kolejności:

1. `systemdefaults.inc.php`
2. `areadefaults.inc.php`
3. `config.inc.php`
4. `site_config.inc`
5. wewnętrzna walidacja i obsługa zgodności

Późniejsze zadania zastępują wcześniejsze. Dlatego krótki `config.inc.php` może zastąpić ustawienia domyślne aplikacji bez modyfikowania plików wersji.

```mermaid
flowchart LR
  System[System defaults] --> Area[New-area defaults]
  Area --> Local[config.inc.php]
  Local --> Site[Site-specific config]
  Site --> Check[Validation and compatibility]
```

!!! important

    Wartości powierzchni już zapisane w bazie danych są edytowane w **Pokoje**. Zmiana `areadefaults.inc.php` lub zastąpienie w `config.inc.php` nie powoduje przepisania istniejących obszarów.

## Składnia PHP

Konfiguracja jest wykonywalna PHP. Każda instrukcja kończy się średnikiem. W ciągach znaków można używać pojedynczych lub podwójnych cudzysłowów:

```php
$timezone = 'Europe/Berlin';
$default_view = "week";
$kiosk_mode_enabled = false;
$search["count"] = 30;
```

Użyj prawdziwych wartości logicznych PHP, a nie ciągów znaków:

```php
$mail_settings['disabled'] = false;   // Correct
$mail_settings['disabled'] = "false"; // Wrong: this is a non-empty string
```

Tablice mogą używać dowolnej obsługiwanej składni PHP:

```php
$auth['admin'] = array('alice', 'bob');
$report_open_areas = [1, 3];
```

Nie dodawaj znacznika zamykającego `?>`. Może wprowadzić przypadkowe dane wyjściowe i złamać nagłówki lub pliki cookie.

## Minimalne ustawienia

Nowa witryna zwykle wymaga strefy czasowej pokoju i połączenia z bazą danych:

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

Zapisz `$db_login` i `$db_password` w pliku poza katalogiem głównym witryny. Wczytaj plik w [`config.inc.php`](../getting-started/installation.md) za pomocą ścieżki bezwzględnej.

Użyj strefy czasowej, w której znajdują się pokoje. Może różnić się od strefy czasowej serwera.

## Konfiguracja bazy danych

### Wybierz bazę danych

```php
$dbsys = 'mysql'; // MySQL or MariaDB
```

Lub:

```php
$dbsys = 'pgsql'; // PostgreSQL
```

### Zachowanie połączenia

`localhost` umożliwia wybranie gniazda Unix w zależności od sterownika. Użyj `127.0.0.1`, aby wymusić TCP dla MySQL. Niestandardowy port można określić osobno:

```php
$db_host = '127.0.0.1';
$db_port = 3306;
```

PostgreSQL instalacje z kilkoma schematami mogą ustawić:

```php
$db_schema = 'public';
```

Prefiks tabeli musi odpowiadać zainstalowanemu schematowi:

```php
$db_tbl_prefix = 'mrbs_';
```

Połączenia trwałe są domyślnie wyłączone. Włącz je dopiero po zmierzeniu rzeczywistej potrzeby i zrozumieniu ich interakcji z transakcjami i blokadami.

## Ustawienia adresu URL i odwrotnego proxy

Przy `db` resetowanie hasła wymaga pełnego publicznego adresu URL w `$url_base` z protokołem, hostem i ścieżką. W przeciwnym razie łącze znika, a żądania wracają do strony logowania.

MRBS zwykle wyprowadza swój adres URL z żądania. Jeśli odwrotne proxy, prefiks ścieżki lub nietypowa konfiguracja hosta wirtualnego sprawiają, że jest to niewiarygodne, skopiuj odpowiednie ustawienia adresu URL z `systemdefaults.inc.php` i ustaw jawną bazę publiczną.

Zewnętrzny adres URL musi korzystać ze schematu i hosta widocznego dla użytkowników. Skonfiguruj serwer proxy tak, aby przekazywał informacje o zaufanym schemacie i hoście oraz odrzucał nagłówki niezaufanych hostów.

Po zmianie zachowania adresu URL przetestuj:

- przekierowania po zalogowaniu;
- linki w e-mailu;
- adresy URL iCalendar;
- linki wyjściowe z kiosku;
- linki do wielu witryn; i
- Przekierowania HTTP-do-HTTPS.

[Resetowanie hasła](../authentication/database.md)

## Uwierzytelnianie i sesje

Uwierzytelnianie weryfikuje tożsamość; metoda sesji uzyskuje ją i zachowuje.

```php
$auth["type"] = "db";
$auth["session"] = "php";
```

Systemy zewnętrzne dodają własne ustawienia, np.:

```php
$auth["type"] = "ldap";
$auth["session"] = "php";
```

Nie kopiuj przykładowych użytkowników ani haseł do środowiska produkcyjnego. Mapuj dostęp administratora jawnie i testuj zwykłego użytkownika oraz administratora. Zobacz [Uwierzytelnianie](../authentication/index.md).

```php
$auth['session_php']['user_refresh_interval'] = 24 * 3600;
$auth['session_php']['use_internal_php_handler'] = false;
```

Pierwsze żądanie po 24 godzinach odświeża profil. Interwał 0 wyłącza odświeżanie. Przy wewnętrznej obsłudze sesji przez PHP system MRBS nie szyfruje danych sesji.

### Sesje oparte na plikach cookie {#session-cookie}

`$auth['session'] = 'cookie'`

Jeśli `$auth['session_cookie']['secret']` nie jest ustawiony, jest pusty lub ma dawną wartość domyślną, MRBS generuje losowy klucz do podpisywania i zapisuje go w bazie danych. Użytkownicy muszą zalogować się ponownie.

Opcja `$auth['session_cookie']['include_ip']` już działa. Przy wartości domyślnej `true` zmiana adresu IP wymaga ponownego logowania. Wybierz `false` tylko wtedy, gdy częste zmiany adresu utrudniają dostęp.

## Kontrola dostępu

Ustawienia w `$auth` kontrolują widoczność publiczną i zachowanie uprzywilejowanych rezerwacji:

```php
$auth['deny_public_access'] = true;
$auth['only_admin_can_book'] = false;
$auth['admin_must_obey_policies'] = true;
```

Przejrzyjcie razem powiązane ustawienia. Kalendarz publiczny, raport publiczny, kiosk i rezerwacja prywatna mogą ujawniać różne informacje.

## Kalendarz i interfejs

Typowe zastąpienia globalne obejmują:

```php
$default_view = 'week';
$weekstarts = 1;                 // Monday
$display_mincals = true;
$show_timeline = true;
$kiosk_mode_enabled = false;
```

Formatowanie daty i godziny uwzględnia ustawienia regionalne. Skopiuj cały odpowiedni wpis `$datetime_formats` podczas zastępowania formatu, zamiast go częściowo rekonstruować.

## Zasady rezerwacji

Wiele reguł rezerwacji należy do obszaru i jest zarządzanych w bazie danych. Ustawienia globalne mogą nakładać ograniczenia na obszary lub ograniczać możliwości.

Zachowaj zastąpienia zasad w jednej wyraźnie oznaczonej sekcji i udokumentuj powód biznesowy:

```php
// Facilities policy: every user may hold at most 20 future bookings.
$max_per_interval_global_enabled['future'] = true;
$max_per_interval_global['future'] = 20;
```

Testuj rezerwacje cykliczne, wielodniowe i administracyjne na granicy zasad.

## E-mail

Wybierz metodę wysyłania i skonfiguruj nadawcę, odbiorców, zdarzenia oraz połączenie:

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

Pozostaw weryfikację certyfikatu włączoną. Zobacz [Powiadomienia e-mailowe](email.md).

## Język i lokalne sformułowania

Ustaw stały język domyślny tylko wtedy, gdy negocjacja przeglądarki jest nieodpowiednia:

```php
$default_language_tokens = 'de';
```

Zastąp poszczególne etykiety bez edycji `web/lang/lang.*`:

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

Użycie `$vocab_override` zachowuje lokalne sformułowania podczas aktualizacji. Cały przepływ pracy opisano w [Tekst i tłumaczenia](text-and-translations.md).

## Pola niestandardowe

Niestandardowe kolumny bazy danych można opisywać i kształtować poprzez konfigurację:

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

Najpierw należy zakończyć zmiany w bazie danych. Kolumna niestandardowa `entry` wymaga identycznej kolumny w `repeat`. Zobacz [Pola niestandardowe](custom-fields.md), aby zapoznać się z obsługiwanymi typami, przykładami schematów, walidacją, prywatnością, kolejnością pól i testowaniem.

## Dołącz wpisy tajne z innego pliku

`config.inc.php` może zawierać inny plik, ale ścieżka musi być bezwzględna:

```php
require '/etc/mrbs/database-secrets.php';
```

Dołączony plik powinien zwracać lub przypisywać tylko oczekiwane wartości i być czytelny dla środowiska wykonawczego PHP. Trzymaj go poza katalogiem głównym.

Zmienne środowiskowe można również odczytać jawnie:

```php
$db_password = getenv('MRBS_DB_PASSWORD');
```

Sprawdź, czy istnieje wymagana wartość, zamiast dyskretnie akceptować pusty klucz tajny.

## Wiele witryn

Na wielu serwerach używana jest konfiguracja globalna oraz konfiguracja specyficzna dla witryny pod numerem `sites/<site>/`. Każda witryna potrzebuje co najmniej izolowanego przedrostka tabeli:

```php
$multisite = true;
$db_tbl_prefix = 'berlin_';
```

Uwierzytelnianie, poczta, motyw i inne ustawienia mogą się różnić w zależności od witryny. Zobacz [Wiele witryn](../operations/multisite.md).

## Debugowanie

Włącz działanie debugowania tylko tymczasowo i nigdy nie udostępniaj go niezaufanym użytkownikom. Dane wyjściowe debugowania specyficzne dla integracji mogą zawierać dane katalogowe, nagłówki, szczegóły serwera pocztowego lub dane osobowe.

Pozostaw rejestrowanie danych uwierzytelniających wyłączone:

```php
$auth['log_credentials'] = false;
```

## Konserwacja zapewniająca bezpieczeństwo aktualizacji

Do każdego uaktualnienia MRBS:

1. Utwórz kopię zapasową aktywnej konfiguracji.
2. Zacznij od nowego wydania `config.inc.php-sample`.
3. Porównaj stare zastąpienia z nowymi ustawieniami domyślnymi.
4. Przesyłaj tylko ustawienia zamierzone.
5. Usuń przestarzałe zmienne zgłoszone przez kontrole zgodności.
6. Przeprowadź weryfikację składni i testy funkcjonalne.

Unikaj kopiowania całych starych ustawień domyślnych do nowej konfiguracji; ukrywa to nowe ustawienia domyślne i utrudnia późniejsze aktualizacje.

## Lista kontrolna walidacji

```console
php -l /var/www/mrbs/config.inc.php
```

Następnie sprawdź:

- wersje aplikacji i baz danych na **Help**;
- połączenie z bazą danych i prefiks tabeli;
- strefa czasowa pokoju i zmiana czasu na letni;
- logowanie, wylogowanie, wygaśnięcie i mapowanie administratora;
- poglądy publiczne i prywatne;
- tworzyć, edytować, usuwać, powtarzać się i granice zasad;
- nadawca wiadomości e-mail, odbiorcy i TLS;
- raporty, eksporty, kioski i wiele lokalizacji, jeśli są używane; i
- logi bez haseł i prywatnych danych.

## Zalecany układ pliku

Zachowaj krótki i pogrupowany plik:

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

Każde nieoczywiste zastąpienie powinno wyjaśniać, dlaczego instalacja tego potrzebuje.
