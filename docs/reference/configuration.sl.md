# Referenca konfiguracije

Ta stran povezuje pogosta opravila z ustreznimi skupinami nastavitev MRBS 1.14.2. Uradne privzete vrednosti in podrobni komentarji so v datotekah `web/systemdefaults.inc.php` in `web/areadefaults.inc.php` različice 1.14.2.

## Osnovne nastavitve

| Naloga | Nastavitev |
| --- | --- |
| Nastavite časovni pas namestitve | `$timezone` |
| Izberite MySQL ali PostgreSQL | `$dbsys` |
| Konfigurirajte dostop do baze podatkov | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Spremenite predpono tabele | `$db_tbl_prefix` |
| Nastavite vedenje osnovnega URL-ja | `$url_base` in povezane nastavitve URL-ja |
| Omogoči več strani | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Ponastavitev gesla](../authentication/database.md)

Za ponastavitev gesla pri `db` v `$url_base` vnesite celoten javni URL s protokolom, gostiteljem in potjo. Sicer se povezava skrije, zahteve pa se preusmerijo na prijavo.

## Koledar in zaslon

| Naloga | Nastavitev |
| --- | --- |
| Privzeti pogled | `$default_view` |
| Začetek tedna | `$weekstarts` |
| Delovni delavniki | `$weekdays` |
| Mini koledarji | `$display_mincals` |
| Časovnica | `$show_timeline` |
| Formati datuma in časa | `$datetime_formats` |
| Način kioska | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Odstranite `$clipped`. Mesečni pogled še vedno uporablja `$clipped_month`.

## Avtentikacija in dostop

| Naloga | Nastavitev |
| --- | --- |
| Izberite preverjanje pristnosti | `$auth["type"]` |
| Izberite način seje | `$auth["session"]` |
| Zavrni dostop, ko ste odjavljeni | `$auth['deny_public_access']` |
| Omejite rezervacijo na administratorje | `$auth['only_admin_can_book']` |
| Od skrbnikov zahtevajte, da upoštevajo pravilnik | `$auth['admin_must_obey_policies']` |
| Konfiguriraj LDAP | nastavitve `$ldap_*` |
| Konfiguriraj SAML | nastavitve `$auth['saml']` |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Ponastavitev gesla | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Prva zahteva po 24 urah osveži profil. Interval 0 izklopi osveževanje. Z notranjim upravljalnikom PHP sistem MRBS ne šifrira sej.

## E-pošta

| Naloga | Nastavitev |
| --- | --- |
| Izberite način pošiljanja | `$mail_settings['admin_backend']` |
| Pošiljatelj | `$mail_settings['from']` |
| Privzeti prejemniki | `$mail_settings['recipients']` |
| Rezervacija dogodkov | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP povezava | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Pripni iCalendar | `$mail_settings['icalendar']` |

## Poročila in izvoz

| Naloga | Nastavitev |
| --- | --- |
| Privzeti obseg poročila | `$default_report_days` |
| Ločila in kodiranje CSV | `$csv_*` nastavitve |
| Ključi javnih poročil | `$report_keys_enabled`, `$report_keys` |
| Dovoljeni javni prostor/soba | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Privzete nastavitve področja

`web/areadefaults.inc.php` vsebuje privzete nastavitve novega področja za:

- način časa ali obdobja;
- resolucija in odpiralni čas;
- omejitve vnaprej in trajanja;
- omejitve uporabe;
- zasebnost;
- odobritev, opomniki in potrditve;
- registracija; in
- vrste rezervacij.

Konfigurirajte obstoječa področja prek spletnega vmesnika.

[Pravila rezervacije](../admin-guide/booking-policies.md) · `$exempt_types`
