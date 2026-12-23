# Odkaz na konfiguráciu

Táto stránka priraďuje bežné úlohy k príslušným skupinám nastavení MRBS 1.14.2. Oficiálne predvolené hodnoty a podrobné komentáre nájdete v súboroch `web/systemdefaults.inc.php` a `web/areadefaults.inc.php` verzie 1.14.2.

## Nastavenia jadra

| Úloha | Nastavenie |
| --- | --- |
| Nastavte časové pásmo inštalácie | `$timezone` |
| Vyberte MySQL alebo PostgreSQL | `$dbsys` |
| Nakonfigurujte prístup k databáze | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Zmeniť predponu tabuľky | `$db_tbl_prefix` |
| Nastavte správanie základnej adresy URL | `$url_base` a súvisiace nastavenia adresy URL |
| Povoliť viacero lokalít | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Obnovenie hesla](../authentication/database.md)

Na obnovenie hesla pri `db` nastavte v `$url_base` úplnú verejnú adresu URL s protokolom, hostiteľom a cestou. Inak sa odkaz skryje a požiadavky sa presmerujú na prihlásenie.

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
| ICU / `strftime` | `$force_strftime = false` |

Odstráňte `$clipped`. Mesačné zobrazenie stále používa `$clipped_month`.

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
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Obnovenie hesla | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Prvá požiadavka po 24 hodinách obnoví profil. Interval 0 obnovenie vypne. Pri použití interného správcu PHP systém MRBS nešifruje údaje relácie.

## Email

| Úloha | Nastavenie |
| --- | --- |
| Vyberte spôsob odosielania | `$mail_settings['admin_backend']` |
| odosielateľ | `$mail_settings['from']` |
| Predvolení príjemcovia | `$mail_settings['recipients']` |
| Rezervácia podujatí | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP pripojenie | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Pripojte iCalendar | `$mail_settings['icalendar']` |

## Prehľady a export

| Úloha | Nastavenie |
| --- | --- |
| Predvolený rozsah prehľadu | `$default_report_days` |
| CSV oddeľovače a kódovanie | `$csv_*` nastavenia |
| Kľúče verejnej správy | `$report_keys_enabled`, `$report_keys` |
| Zoznam povolených verejných priestorov/miestností | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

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

[Zásady rezervácie](../admin-guide/booking-policies.md) · `$exempt_types`
