# Přehled konfiguračních voleb

Tato stránka přiřazuje běžné úlohy k příslušným skupinám nastavení v MRBS 1.12.2. Závazné výchozí hodnoty a podrobné komentáře najdete v souborech `web/systemdefaults.inc.php` a `web/areadefaults.inc.php` dané verze.

## Základní nastavení

| Úkol | Nastavení |
| --- | --- |
| Nastavte časové pásmo instalace | `$timezone` |
| Vyberte MySQL nebo PostgreSQL | `$dbsys` |
| Nakonfigurujte přístup k databázi | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Změnit předponu tabulek | `$db_tbl_prefix` |
| Nastavit chování základní adresy URL | `$url_base` a související nastavení URL |
| Povolit režim více webů | `$multisite` |

## Kalendář a zobrazení

| Úkol | Nastavení |
| --- | --- |
| Výchozí zobrazení | `$default_view` |
| Začátek týdne | `$weekstarts` |
| Pracovní dny | `$weekdays` |
| Mini kalendáře | `$display_mincals` |
| Časová osa | `$show_timeline` |
| Formáty data a času | `$datetime_formats` |
| Režim kiosku | `$kiosk_mode_enabled` |

## Ověřování a přístup

| Úkol | Nastavení |
| --- | --- |
| Vybrat způsob ověřování | `$auth["type"]` |
| Vyberte metodu relace | `$auth["session"]` |
| Odepřít přístup bez přihlášení | `$auth['deny_public_access']` |
| Povolit rezervace pouze správcům | `$auth['only_admin_can_book']` |
| Vyžadovat dodržování pravidel také od správců | `$auth['admin_must_obey_policies']` |
| Nastavit LDAP | nastavení `$ldap_*` |
| Nastavit SAML | nastavení `$auth['saml']` |

## E-mail

| Úkol | Nastavení |
| --- | --- |
| Vybrat způsob odesílání | `$mail_settings['admin_backend']` |
| Odesílatel | `$mail_settings['from']` |
| Výchozí příjemci | `$mail_settings['recipients']` |
| Události rezervací | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| Připojení SMTP | `$smtp_settings` |
| Připojit soubor iCalendar | `$mail_settings['icalendar']` |

## Sestavy a export

| Úkol | Nastavení |
| --- | --- |
| Výchozí období sestavy | `$default_report_days` |
| Oddělovače a kódování CSV | nastavení `$csv_*` |
| Klíče veřejných sestav | `$report_keys_enabled`, `$report_keys` |
| Seznam veřejně povolených oblastí/místností | `$report_open_areas`, `$report_open_rooms` |

## Výchozí nastavení oblasti

`web/areadefaults.inc.php` obsahuje výchozí hodnoty nové oblasti pro:

- režim času nebo období;
- rozlišení a otevírací doba;
- povolený předstih a délku rezervace;
- limity použití;
- soukromí;
- schválení, upomínky a potvrzení;
- registrace; a
- typy rezervací.

Konfigurujte stávající oblasti prostřednictvím webového rozhraní.
