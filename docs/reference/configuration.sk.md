# Odkaz na konfiguráciu

Táto stránka priraďuje bežné úlohy k príslušným skupinám nastavení MRBS 1.12.2. Oficiálne predvolené hodnoty a podrobné komentáre nájdete v súboroch `web/systemdefaults.inc.php` a `web/areadefaults.inc.php` verzie 1.12.2.

## Nastavenia jadra

| Úloha | Nastavenie |
| --- | --- |
| Nastavte časové pásmo inštalácie | `$timezone` |
| Vyberte MySQL alebo PostgreSQL | `$dbsys` |
| Nakonfigurujte prístup k databáze | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Zmeniť predponu tabuľky | `$db_tbl_prefix` |
| Nastavte správanie základnej adresy URL | `$url_base` a súvisiace nastavenia adresy URL |
| Povoliť viacero lokalít | `$multisite` |

## Kalendár a displej

| Úloha | Nastavenie |
| --- | --- |
| Predvolené zobrazenie | `$default_view` |
| Začiatok týždňa | `$weekstarts` |
| Pracovné dni v týždni | `$weekdays` |
| Mini kalendáre | `$display_mincals` |
| Časová os | `$show_timeline` |
| Formáty dátumu a času | `$datetime_formats` |
| Kiosk režim | `$kiosk_mode_enabled` |

## Autentifikácia a prístup

| Úloha | Nastavenie |
| --- | --- |
| Vyberte overenie | `$auth["type"]` |
| Vyberte metódu relácie | `$auth["session"]` |
| Zakázať odhlásený prístup | `$auth['deny_public_access']` |
| Obmedziť rezervácie na správcov | `$auth['only_admin_can_book']` |
| Vyžadovať od správcov, aby dodržiavali pravidlá | `$auth['admin_must_obey_policies']` |
| Konfigurovať LDAP | `$ldap_*` nastavenia |
| Konfigurovať SAML | `$auth['saml']` nastavenia |

## Email

| Úloha | Nastavenie |
| --- | --- |
| Vyberte spôsob odosielania | `$mail_settings['admin_backend']` |
| odosielateľ | `$mail_settings['from']` |
| Predvolení príjemcovia | `$mail_settings['recipients']` |
| Rezervácia podujatí | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP pripojenie | `$smtp_settings` |
| Pripojte iCalendar | `$mail_settings['icalendar']` |

## Prehľady a export

| Úloha | Nastavenie |
| --- | --- |
| Predvolený rozsah prehľadu | `$default_report_days` |
| CSV oddeľovače a kódovanie | `$csv_*` nastavenia |
| Kľúče verejnej správy | `$report_keys_enabled`, `$report_keys` |
| Zoznam povolených verejných priestorov/miestností | `$report_open_areas`, `$report_open_rooms` |

## Predvolené hodnoty oblasti

`web/areadefaults.inc.php` obsahuje predvolené hodnoty novej oblasti pre:

- režim času alebo obdobia;
- rozlíšenie a otváracie hodiny;
- vopred a limity trvania;
- limity používania;
- súkromie;
- schválenie, pripomienky a potvrdenie;
- registrácia; a
- typy rezervácií.

Nakonfigurujte existujúce oblasti cez webové rozhranie.
