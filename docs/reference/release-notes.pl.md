# MRBS Informacje o wersji 1.14.2

[Aktualizacja](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Sesje oparte na plikach cookie](../operations/upgrading.md#cookie-upgrade) · MRBS ignoruje dawny, powszechnie znany klucz do podpisywania i domyślnie wiąże sesje oparte na plikach cookie z adresem IP klienta.
- Każda sesja oparta na plikach cookie zachowuje własny termin wygaśnięcia. Zapis sesji nie dodaje już wierszy do tabeli `variables`.
- [Multisite](../operations/multisite.md) · Jako `site` podaj nazwę jednego katalogu. Dla `.`, `..` lub nazw zawierających `/`, `\` albo bajt zerowy MRBS zwraca HTTP 403.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Domyślnie MRBS maskuje nazwy użytkowników, hasła oraz klucze resetowania haseł i raportów w danych GET i POST w dzienniku błędów.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Import kalendarza z adresu URL](../operations/upgrading.md#calendar-url) · Użyj docelowego adresu URL HTTP lub HTTPS. Nazwa hosta musi wskazywać wyłącznie publiczne adresy IP, a serwer WWW musi mieć z nim bezpośrednie połączenie. MRBS nie podąża za przekierowaniami.
- MRBS blokuje przekierowania do innych witryn przez spreparowane odnośniki logowania.
- Administratorzy użytkowników nie mogą edytować kont o wyższym poziomie dostępu niż ich własny.
- Przed wysłaniem szczegółów e-mailem MRBS sprawdza prawo do edycji pierwotnej rezerwacji. Po wycofaniu zmian usuwa oczekujące powiadomienia.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Komunikaty importu o nowych obszarach, salach i liczbie zdarzeń używają teraz MessageFormatter. Składnia apostrofów ICU działa również bez `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Ta wersja usuwa luki XSS w komunikatach importu kalendarza i w widoku wydruku DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Metoda [`config`](../authentication/index.md) nie zawiera już przykładowych kont. Zdefiniuj własnych użytkowników w `$auth['user']` w pliku `config.inc.php`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Logowanie do [LDAP](../authentication/ldap.md) przy użyciu hasła domyślnie wymaga LDAPS lub StartTLS. W razie niepowodzenia StartTLS połączenie jest zawsze odrzucane.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) z USER/PASS domyślnie wymaga szyfrowanego połączenia.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) z uwierzytelnianiem domyślnie wymaga TLS. Jeśli `$smtp_settings['secure']` jest puste, używany jest STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Usuń z katalogu witryny wszystkie stare kopie `checklang.php`. Uruchom [`check_language.php`](../admin-guide/text-and-translations.md) na kopii testowej. Dostęp mają tylko administratorzy wymienieni w `$auth['check_language_users']`.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Komunikaty o limitach rezerwacji, liczbie zapisanych osób i resetowaniu hasła używają teraz MessageFormatter. Starsze wzorce `sprintf` w `$vocab_override` nadal działają, ale przy nazwanych wartościach wywołują ostrzeżenie o przestarzałej składni.
- Zapisz `$db_login` i `$db_password` w pliku poza katalogiem głównym witryny. Wczytaj plik w [`config.inc.php`](../admin-guide/config-file.md) za pomocą ścieżki bezwzględnej.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Przy imporcie kalendarza MRBS koduje nazwy plików przed wyświetleniem, aby zapobiec atakom XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Transakcja w bazie danych zapobiega podwójnej rezerwacji tej samej sali w tym samym czasie przy równoczesnych żądaniach.
- Po zmianie typu rezerwacji formularz ponownie sprawdza maksymalny czas trwania. Ustaw wyjątki oddzielnie dla godzin i okresów.
- W PostgreSQL znowu można zmieniać nazwy sal. Błędy obszaru poprawnie wyświetlają znaki specjalne. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- W przypadku `ext` i `nw` przekaż argumenty ze spacjami w tablicy. Ciągi są dzielone według białych znaków także w cudzysłowach.
- Usuń `$clipped`. Widok miesiąca nadal używa `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Zachowaj znaczniki podstawień](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Przy `db` resetowanie hasła wymaga pełnego publicznego adresu URL w `$url_base` z protokołem, hostem i ścieżką. W przeciwnym razie łącze znika, a żądania wracają do strony logowania. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Eksport CSV poprzedza apostrofem tekst zaczynający się od `=`, `+`, `-`, `@`, `TAB`, `CR`. Liczby pozostają bez zmian. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Tylko administratorzy rezerwacji mogą prosić o dodatkowe informacje. Zwykli użytkownicy mogą wysyłać przypomnienia tylko o własnych rezerwacjach. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
