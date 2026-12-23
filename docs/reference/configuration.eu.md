# Konfigurazioaren erreferentzia

Orrialde honek ohiko zereginak MRBS 1.14.2 bertsioaren ezarpen-taldeekin lotzen ditu. Balio lehenetsi autoritatiboak eta azalpen zehatzak 1.14.2 bertsioaren `web/systemdefaults.inc.php` eta `web/areadefaults.inc.php` fitxategietan daude.

## Oinarrizko ezarpenak

| Zeregin | Ezarpena |
| --- | --- |
| Ezarri instalazioaren ordu-zona | `$timezone` |
| Hautatu MySQL edo PostgreSQL | `$dbsys` |
| Konfiguratu datu-baserako sarbidea | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Aldatu taularen aurrizkia | `$db_tbl_prefix` |
| Ezarri oinarrizko URL portaera | `$url_base` eta erlazionatutako URL ezarpenak |
| Gaitu gune anitzeko modua | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Pasahitza berrezarri](../authentication/database.md)

`db` erabiltzean, pasahitza berrezartzeko, ezarri URL publiko osoa `$url_base` aldagaian, protokoloa, ostalaria eta bidea barne. Bestela, esteka ezkutatu eta eskaerak saioa hasteko orrira bideratzen dira.

## Egutegia eta pantaila

| Zeregin | Ezarpena |
| --- | --- |
| Ikuspegi lehenetsia | `$default_view` |
| Astearen hasiera | `$weekstarts` |
| Lanegunak | `$weekdays` |
| Egutegi txikiak | `$display_mincals` |
| Denbora-lerroa | `$show_timeline` |
| Data eta ordu formatuak | `$datetime_formats` |
| Kiosko modua | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Kendu `$clipped`. Hileko ikuspegiak `$clipped_month` erabiltzen jarraitzen du.

## Autentifikazioa eta sarbidea

| Zeregin | Ezarpena |
| --- | --- |
| Hautatu autentifikazioa | `$auth["type"]` |
| Hautatu saio metodoa | `$auth["session"]` |
| Ukatu saioa hasi gabeko sarbidea | `$auth['deny_public_access']` |
| Mugatu erreserba administratzaileei | `$auth['only_admin_can_book']` |
| Eskatu administratzaileek politika bete dezaten | `$auth['admin_must_obey_policies']` |
| Konfiguratu LDAP | `$ldap_*` ezarpenak |
| Konfiguratu SAML | `$auth['saml']` ezarpenak |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Pasahitza berrezarri | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

24 orduren ondorengo lehen eskaerak profila eguneratzen du. 0 tarteak eguneratzea desgaitzen du. PHP barne-kudeatzailearekin MRBS sistemak ez ditu saioak zifratzen.

## Posta elektronikoa

| Zeregin | Ezarpena |
| --- | --- |
| Hautatu bidalketa-metodoa | `$mail_settings['admin_backend']` |
| Bidaltzailea | `$mail_settings['from']` |
| Hartzaileak lehenetsiak | `$mail_settings['recipients']` |
| Erreserba-gertaerak | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP konexioa | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Erantsi iCalendar | `$mail_settings['icalendar']` |

## Txostenak eta esportazioa

| Zeregin | Ezarpena |
| --- | --- |
| Txostenen barruti lehenetsia | `$default_report_days` |
| CSV bereizleak eta kodeketa | `$csv_*` ezarpenak |
| Txosten publikoaren gakoak | `$report_keys_enabled`, `$report_keys` |
| Eremu publiko/gela baimenduen zerrenda | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Eremu lehenetsiak

`web/areadefaults.inc.php`-ek eremu berrien lehenetsiak ditu:

- denbora edo aldi modua;
- ebazpena eta ordutegia;
- aurrerapen eta iraupen mugak;
- erabilera mugak;
- pribatutasuna;
- onespena, abisuak eta berrespena;
- erregistroa; eta
- erreserba motak.

Konfiguratu lehendik dauden eremuak web interfazearen bidez.

[Erreserba-politikak](../admin-guide/booking-policies.md) · `$exempt_types`
