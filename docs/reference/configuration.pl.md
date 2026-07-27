# Informacje o konfiguracji

Ta strona przypisuje typowe zadania do odpowiedniej grupy ustawień w MRBS 1.12.2. Wiarygodne wartości domyślne i szczegółowe komentarze pozostają w `web/systemdefaults.inc.php` i `web/areadefaults.inc.php` z wersji 1.12.2.

## Podstawowe ustawienia

| Zadanie | Ustawienie |
| --- | --- |
| Ustaw strefę czasową instalacji | `$timezone` |
| Wybierz MySQL lub PostgreSQL | `$dbsys` |
| Skonfiguruj dostęp do bazy danych | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Zmień prefiks tabeli | `$db_tbl_prefix` |
| Ustaw podstawowe zachowanie adresu URL | `$url_base` i powiązane ustawienia adresu URL |
| Włącz wiele witryn | `$multisite` |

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

## E-mail

| Zadanie | Ustawienie |
| --- | --- |
| Wybierz metodę wysyłania | `$mail_settings['admin_backend']` |
| Nadawca | `$mail_settings['from']` |
| Domyślni odbiorcy | `$mail_settings['recipients']` |
| Rezerwacja wydarzeń | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| Połączenie SMTP | `$smtp_settings` |
| Dołącz iCalendar | `$mail_settings['icalendar']` |

## Raporty i eksport

| Zadanie | Ustawienie |
| --- | --- |
| Domyślny zakres raportu | `$default_report_days` |
| Separatory CSV i kodowanie | Ustawienia `$csv_*` |
| Klucze raportów publicznych | `$report_keys_enabled`, `$report_keys` |
| Lista dozwolonych miejsc/pokojów publicznych | `$report_open_areas`, `$report_open_rooms` |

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
