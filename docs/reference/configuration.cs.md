# Přehled konfiguračních voleb

Tato stránka přiřazuje běžné úlohy k příslušným skupinám nastavení v MRBS 1.14.2. Závazné výchozí hodnoty a podrobné komentáře najdete v souborech `web/systemdefaults.inc.php` a `web/areadefaults.inc.php` dané verze.

## Základní nastavení

| Úkol | Nastavení |
| --- | --- |
| Nastavte časové pásmo instalace | `$timezone` |
| Vyberte MySQL nebo PostgreSQL | `$dbsys` |
| Nakonfigurujte přístup k databázi | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Změnit předponu tabulek | `$db_tbl_prefix` |
| Nastavit chování základní adresy URL | `$url_base` a související nastavení URL |
| Povolit režim více webů | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Obnova hesla](../authentication/database.md)

Pro obnovu hesla u `db` zadejte do `$url_base` úplnou veřejnou adresu URL včetně protokolu, hostitele a cesty. Jinak odkaz zmizí a žádosti se přesměrují na přihlášení.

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
| ICU / `strftime` | `$force_strftime = false` |

Odstraňte `$clipped`. Měsíční zobrazení stále používá `$clipped_month`.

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
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Obnova hesla | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

První požadavek po 24 hodinách obnoví profil. Interval 0 obnovu vypne. Při použití interního správce PHP systém MRBS nešifruje data relace.

## E-mail

| Úkol | Nastavení |
| --- | --- |
| Vybrat způsob odesílání | `$mail_settings['admin_backend']` |
| Odesílatel | `$mail_settings['from']` |
| Výchozí příjemci | `$mail_settings['recipients']` |
| Události rezervací | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| Připojení SMTP | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Připojit soubor iCalendar | `$mail_settings['icalendar']` |

## Sestavy a export

| Úkol | Nastavení |
| --- | --- |
| Výchozí období sestavy | `$default_report_days` |
| Oddělovače a kódování CSV | nastavení `$csv_*` |
| Klíče veřejných sestav | `$report_keys_enabled`, `$report_keys` |
| Seznam veřejně povolených oblastí/místností | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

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

[Pravidla rezervací](../admin-guide/booking-policies.md) · `$exempt_types`
