# Referenca za konfiguraciju

Ova stranica povezuje uobičajene zadatke sa odgovarajućim grupama podešavanja u MRBS 1.14.2. Zvanične podrazumevane vrednosti i detaljni komentari nalaze se u datotekama `web/systemdefaults.inc.php` i `web/areadefaults.inc.php` iz verzije 1.14.2.

## Osnovna podešavanja

| Zadatak | Podešavanje |
| --- | --- |
| Podesite vremensku zonu za instalaciju | `$timezone` |
| Izaberite MySQL ili PostgreSQL | `$dbsys` |
| Konfigurišite pristup bazi podataka | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Promenite prefiks tabele | `$db_tbl_prefix` |
| Podesite ponašanje osnovnog URL-a | `$url_base` i srodna podešavanja URL-a |
| Omogući više lokacija | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Resetovanje lozinke](../authentication/database.md)

Za resetovanje lozinke uz `db` unesite u `$url_base` punu javnu URL adresu sa protokolom, imenom servera i putanjom. U suprotnom se veza skriva, a zahtevi vraćaju na prijavu.

## Kalendar i displej

| Zadatak | Podešavanje |
| --- | --- |
| Podrazumevani prikaz | `$default_view` |
| Početak nedelje | `$weekstarts` |
| Radnim danima | `$weekdays` |
| Mini kalendari | `$display_mincals` |
| Vremenska linija | `$show_timeline` |
| Formati datuma i vremena | `$datetime_formats` |
| Režim kioska | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Uklonite `$clipped`. Mesečni prikaz i dalje koristi `$clipped_month`.

## Autentifikacija i pristup

| Zadatak | Podešavanje |
| --- | --- |
| Izaberite autentifikaciju | `$auth["type"]` |
| Izaberite metod sesije | `$auth["session"]` |
| Zabrani pristup odjavljenim | `$auth['deny_public_access']` |
| Ograničite rezervaciju na administratore | `$auth['only_admin_can_book']` |
| Zahtevajte od administratora da poštuju smernice | `$auth['admin_must_obey_policies']` |
| Konfigurišite LDAP | `$ldap_*` podešavanja |
| Konfigurišite SAML | `$auth['saml']` podešavanja |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Resetovanje lozinke | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Prvi zahtev posle 24 sata osvežava profil. Interval 0 isključuje osvežavanje. Uz interni PHP mehanizam MRBS ne šifruje podatke sesije.

## Email

| Zadatak | Podešavanje |
| --- | --- |
| Izaberite način slanja | `$mail_settings['admin_backend']` |
| Sender | `$mail_settings['from']` |
| Podrazumevani primaoci | `$mail_settings['recipients']` |
| Rezervacija događaja | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP veza | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Priložite iCalendar | `$mail_settings['icalendar']` |

## Izveštaji i izvoz

| Zadatak | Podešavanje |
| --- | --- |
| Podrazumevani opseg izveštaja | `$default_report_days` |
| CSV separatori i kodiranje | `$csv_*` podešavanja |
| Ključevi javnih izveštaja | `$report_keys_enabled`, `$report_keys` |
| Lista dozvoljenih javnih površina/prostora | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Podrazumevane vrednosti oblasti

`web/areadefaults.inc.php` sadrži podrazumevane vrednosti nove oblasti za:

- režim vremena ili perioda;
- rezolucija i radno vreme;
- ograničenja unapred i trajanja;
- ograničenja upotrebe;
- privatnost;
- odobrenje, podsetnici i potvrde;
- registracija; i
- vrste rezervacija.

Konfigurišite postojeće oblasti preko veb interfejsa.

[Politika rezervacije](../admin-guide/booking-policies.md) · `$exempt_types`
