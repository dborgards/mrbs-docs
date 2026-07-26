# Odkaz na konfiguraci

Tato stránka mapuje běžné úlohy na příslušnou skupinu nastavení v MRBS 1.12.2. Autoritativní výchozí hodnoty a podrobné komentáře zůstávají v `web/systemdefaults.inc.php` a `web/areadefaults.inc.php` od verze 1.12.2.

## Základní nastavení

| Úkol | Nastavení |
| --- | --- |
| Nastavte časové pásmo instalace | `$timezone` |
| Vyberte MySQL nebo PostgreSQL | `$dbsys` |
| Nakonfigurujte přístup k databázi | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Změnit předponu tabulky | `$db_tbl_prefix` |
| Nastavit chování základní adresy URL | `$url_base` a související nastavení URL |
| Povolit více stránek | `$multisite` |

## Kalendář a displej

| Úkol | Nastavení |
| --- | --- |
| Výchozí zobrazení | `$default_view` |
| Začátek týdne | `$weekstarts` |
| Pracovní všední dny | `$weekdays` |
| Mini kalendáře | `$display_mincals` |
| Časová osa | `$show_timeline` |
| Formáty data a času | `$datetime_formats` |
| Kiosk režim | `$kiosk_mode_enabled` |

## Autentizace a přístup

| Úkol | Nastavení |
| --- | --- |
| Vyberte ověření | `$auth["type"]` |
| Vyberte metodu relace | `$auth["session"]` |
| Odepřít přístup bez přihlášení | `$auth['deny_public_access']` |
| Omezit rezervaci na administrátory | `$auth['only_admin_can_book']` |
| Vyžadovat od administrátorů dodržování zásad | `$auth['admin_must_obey_policies']` |
| Nakonfigurujte LDAP | `$ldap_*` nastavení |
| Nakonfigurujte SAML | `$auth['saml']` nastavení |

## E-mail

| Úkol | Nastavení |
| --- | --- |
| Vyberte backend | `$mail_settings['admin_backend']` |
| Odesílatel | `$mail_settings['from']` |
| Výchozí příjemci | `$mail_settings['recipients']` |
| Rezervace akcí | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP připojení | `$smtp_settings` |
| Připojte iCalendar | `$mail_settings['icalendar']` |

## Reporty a export

| Úkol | Nastavení |
| --- | --- |
| Výchozí rozsah přehledu | `$default_report_days` |
| CSV oddělovače a kódování | `$csv_*` nastavení |
| Klíče veřejných hlášení | `$report_keys_enabled`, `$report_keys` |
| Seznam povolených veřejných prostor/místností | `$report_open_areas`, `$report_open_rooms` |

## Výchozí nastavení oblasti

`web/areadefaults.inc.php` obsahuje výchozí hodnoty nové oblasti pro:

- režim času nebo období;
- rozlišení a otevírací doba;
- předem a limity trvání;
- limity použití;
- soukromí;
- schválení, upomínky a potvrzení;
- registrace; a
- typy rezervací.

Konfigurujte stávající oblasti prostřednictvím webového rozhraní.
