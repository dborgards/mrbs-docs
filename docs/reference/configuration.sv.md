# Konfigurationsreferens

Den här sidan kopplar vanliga uppgifter till rätt grupper av inställningar i MRBS 1.14.2. Officiella standardvärden och utförliga kommentarer finns i `web/systemdefaults.inc.php` och `web/areadefaults.inc.php` från version 1.14.2.

## Kärninställningar

| Uppgift | Miljö |
| --- | --- |
| Ställ in installationens tidszon | `$timezone` |
| Välj MySQL eller PostgreSQL | `$dbsys` |
| Konfigurera databasåtkomst | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Ändra tabellprefix | `$db_tbl_prefix` |
| Ställ in grundläggande URL-beteende | `$url_base` och relaterade URL-inställningar |
| Aktivera multisite | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Lösenordsåterställning](../authentication/database.md)

Med `db` kräver lösenordsåterställning att `$url_base` innehåller den fullständiga offentliga webbadressen med protokoll, värd och sökväg. Annars döljs länken och förfrågningar går tillbaka till inloggningen.

## Kalender och display

| Uppgift | Miljö |
| --- | --- |
| Standardvy | `$default_view` |
| Veckans start | `$weekstarts` |
| Jobbar vardagar | `$weekdays` |
| Minikalendrar | `$display_mincals` |
| Tidslinje | `$show_timeline` |
| Datum- och tidsformat | `$datetime_formats` |
| Kioskläge | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Ta bort `$clipped`. Månadsvyn använder fortfarande `$clipped_month`.

## Autentisering och åtkomst

| Uppgift | Miljö |
| --- | --- |
| Välj autentisering | `$auth["type"]` |
| Välj sessionsmetod | `$auth["session"]` |
| Neka utloggad åtkomst | `$auth['deny_public_access']` |
| Begränsa bokningen till administratörer | `$auth['only_admin_can_book']` |
| Kräv att administratörer följer policyn | `$auth['admin_must_obey_policies']` |
| Konfigurera LDAP | `$ldap_*` inställningar |
| Konfigurera SAML | `$auth['saml']` inställningar |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Lösenordsåterställning | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Första förfrågan efter 24 timmar uppdaterar profilen. Intervallet 0 stänger av kontrollen. Med den interna PHP-hanteraren krypterar MRBS inte sessionsdata.

## E-post

| Uppgift | Miljö |
| --- | --- |
| Välj leveransmetod | `$mail_settings['admin_backend']` |
| Avsändare | `$mail_settings['from']` |
| Standardmottagare | `$mail_settings['recipients']` |
| Bokning av evenemang | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP anslutning | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Bifoga iCalendar | `$mail_settings['icalendar']` |

## Rapporter och export

| Uppgift | Miljö |
| --- | --- |
| Standardrapportintervall | `$default_report_days` |
| CSV-separatorer och kodning | `$csv_*` inställningar |
| Offentliga rapportnycklar | `$report_keys_enabled`, `$report_keys` |
| Tillståndslista för offentliga utrymmen/rum | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Områdes standardinställningar

`web/areadefaults.inc.php` innehåller nya områdesstandarder för:

- tids- eller periodläge;
- upplösning och öppettider;
- förskotts- och varaktighetsgränser;
- användningsgränser;
- privatliv;
- godkännande, påminnelser och bekräftelse;
- registrering; och
- bokningstyper.

Konfigurera befintliga områden via webbgränssnittet.

[Bokningspolicy](../admin-guide/booking-policies.md) · `$exempt_types`
