# Informacje o konfiguracji

Ta strona przypisuje typowe zadania do odpowiedniej grupy ustawień w MRBS 1.14.2. Wiarygodne wartości domyślne i szczegółowe komentarze pozostają w `web/systemdefaults.inc.php` i `web/areadefaults.inc.php` z wersji 1.14.2.

## Podstawowe ustawienia

| Zadanie | Ustawienie |
| --- | --- |
| Ustaw strefę czasową instalacji | `$timezone` |
| Wybierz MySQL lub PostgreSQL | `$dbsys` |
| Skonfiguruj dostęp do bazy danych | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Zmień prefiks tabeli | `$db_tbl_prefix` |
| Ustaw podstawowe zachowanie adresu URL | `$url_base` i powiązane ustawienia adresu URL |
| Włącz wiele witryn | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Resetowanie hasła](../authentication/database.md)

Przy `db` resetowanie hasła wymaga pełnego publicznego adresu URL w `$url_base` z protokołem, hostem i ścieżką. W przeciwnym razie łącze znika, a żądania wracają do strony logowania.

## Kalendarz i wyświetlacz

| Zadanie | Ustawienie |
| --- | --- |
| Widok domyślny | `$default_view` |
| Początek tygodnia | `$weekstarts` |
| Pracujące dni powszednie | `$weekdays` |
| Mini kalendarze | `$display_mincals` |
| Oś czasu | `$show_timeline` |
| Formaty daty i godziny | `$datetime_formats` |
| Tryb kiosku | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Usuń `$clipped`. Widok miesiąca nadal używa `$clipped_month`.

## Uwierzytelnianie i dostęp

| Zadanie | Ustawienie |
| --- | --- |
| Wybierz uwierzytelnianie | `$auth["type"]` |
| Wybierz metodę sesji | `$auth["session"]` |
| Odmów dostępu wylogowanemu | `$auth['deny_public_access']` |
| Ogranicz rezerwację do administratorów | `$auth['only_admin_can_book']` |
| Wymagaj od administratorów przestrzegania zasad | `$auth['admin_must_obey_policies']` |
| Skonfiguruj LDAP | Ustawienia `$ldap_*` |
| Skonfiguruj SAML | Ustawienia `$auth['saml']` |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Resetowanie hasła | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Pierwsze żądanie po 24 godzinach odświeża profil. Interwał 0 wyłącza odświeżanie. Przy wewnętrznej obsłudze sesji przez PHP system MRBS nie szyfruje danych sesji.

## E-mail

| Zadanie | Ustawienie |
| --- | --- |
| Wybierz metodę wysyłania | `$mail_settings['admin_backend']` |
| Nadawca | `$mail_settings['from']` |
| Domyślni odbiorcy | `$mail_settings['recipients']` |
| Rezerwacja wydarzeń | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| Połączenie SMTP | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Dołącz iCalendar | `$mail_settings['icalendar']` |

## Raporty i eksport

| Zadanie | Ustawienie |
| --- | --- |
| Domyślny zakres raportu | `$default_report_days` |
| Separatory CSV i kodowanie | Ustawienia `$csv_*` |
| Klucze raportów publicznych | `$report_keys_enabled`, `$report_keys` |
| Lista dozwolonych miejsc/pokojów publicznych | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Domyślne ustawienia obszaru

`web/areadefaults.inc.php` zawiera domyślne ustawienia nowego obszaru dla:

- tryb czasu lub okresu;
- rozdzielczość czasowa i godziny otwarcia;
- limity zaliczki i czasu trwania;
- limity użytkowania;
- prywatność;
- zatwierdzenie, przypomnienia i potwierdzenie;
- rejestracja; i
- typy rezerwacji.

Skonfiguruj istniejące obszary za pomocą interfejsu internetowego.

[Zasady rezerwacji](../admin-guide/booking-policies.md) · `$exempt_types`
