# Konfigurációs hivatkozás

Ez az oldal a gyakori feladatokat az MRBS 1.14.2 megfelelő beállításcsoportjaihoz rendeli. A mérvadó alapértékeket és részletes megjegyzéseket az 1.14.2-s kiadás `web/systemdefaults.inc.php` és `web/areadefaults.inc.php` fájljai tartalmazzák.

## Alapbeállítások

| Feladat | Beállítás |
| --- | --- |
| Állítsa be a telepítési időzónát | `$timezone` |
| Válassza a MySQL vagy a PostgreSQL lehetőséget | `$dbsys` |
| Konfigurálja az adatbázis-hozzáférést | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| A táblázat előtagjának módosítása | `$db_tbl_prefix` |
| Alap URL-viselkedés beállítása | `$url_base` és a kapcsolódó URL-beállítások |
| Több webhely engedélyezése | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Jelszó visszaállítása](../authentication/database.md)

A `db` használatakor a jelszó visszaállításához az `$url_base` értéke a teljes nyilvános URL legyen protokollal, gépnévvel és útvonallal. Máskülönben a hivatkozás eltűnik, és a kérés a bejelentkezéshez irányít.

## Naptár és kijelző

| Feladat | Beállítás |
| --- | --- |
| Alapértelmezett nézet | `$default_view` |
| Hét kezdete | `$weekstarts` |
| Munka hétköznapokon | `$weekdays` |
| Mini naptárak | `$display_mincals` |
| Idővonal | `$show_timeline` |
| Dátum és idő formátumok | `$datetime_formats` |
| Kioszk mód | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Távolítsa el a `$clipped` beállítást. A havi nézet továbbra is a `$clipped_month` beállítást használja.

## Hitelesítés és hozzáférés

| Feladat | Beállítás |
| --- | --- |
| Válassza ki a hitelesítést | `$auth["type"]` |
| Válassza ki a munkamenet módszerét | `$auth["session"]` |
| A kijelentkezett hozzáférés megtagadása | `$auth['deny_public_access']` |
| A foglalás korlátozása adminisztrátorokra | `$auth['only_admin_can_book']` |
| Az adminisztrátorok követeljék meg az irányelvek betartását | `$auth['admin_must_obey_policies']` |
| LDAP konfigurálása | `$ldap_*` beállítások |
| SAML konfigurálása | `$auth['saml']` beállítások |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Jelszó visszaállítása | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

A 24 óra utáni első kérés frissíti a profilt. A 0 érték kikapcsolja a frissítést. A PHP belső kezelőjével az MRBS nem titkosítja a munkameneteket.

## E-mail

| Feladat | Beállítás |
| --- | --- |
| Levélküldési mód kiválasztása | `$mail_settings['admin_backend']` |
| Feladó | `$mail_settings['from']` |
| Alapértelmezett címzettek | `$mail_settings['recipients']` |
| Foglalási események | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP kapcsolat | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| iCalendar csatolása | `$mail_settings['icalendar']` |

## Jelentések és exportálás

| Feladat | Beállítás |
| --- | --- |
| Alapértelmezett jelentéstartomány | `$default_report_days` |
| CSV elválasztók és kódolás | `$csv_*` beállítások |
| Nyilvános jelentési kulcsok | `$report_keys_enabled`, `$report_keys` |
| Nyilvános területek/helyiségek engedélyezési listája | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Terület alapértelmezett beállításai

Az `web/areadefaults.inc.php` új terület alapértelmezett beállításait tartalmazza:

- idő vagy időszak mód;
- felbontás és nyitva tartás;
- előleg- és időtartamkorlátok;
- használati korlátok;
- magánélet;
- jóváhagyás, emlékeztetők és megerősítés;
- regisztráció; és
- foglalási típusok.

Meglévő területek konfigurálása a webes felületen keresztül.

[Foglalási szabályzat](../admin-guide/booking-policies.md) · `$exempt_types`
