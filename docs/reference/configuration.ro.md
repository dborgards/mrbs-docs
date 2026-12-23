# Referință de configurare

Această pagină asociază sarcinile uzuale cu grupurile de setări relevante din MRBS 1.14.2. Valorile implicite oficiale și explicațiile detaliate se află în `web/systemdefaults.inc.php` și `web/areadefaults.inc.php` din versiunea 1.14.2.

## Setări de bază

| Sarcină | Setare |
| --- | --- |
| Setați fusul orar al instalării | `$timezone` |
| Selectați MySQL sau PostgreSQL | `$dbsys` |
| Configurați accesul la baza de date | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Schimbați prefixul tabelului | `$db_tbl_prefix` |
| Setați comportamentul URL de bază | `$url_base` și setările URL aferente |
| Activați mai multe site-uri | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Resetarea parolei](../authentication/database.md)

Pentru `db`, resetarea parolei necesită în `$url_base` adresa URL publică completă, cu protocol, gazdă și cale. Altfel, linkul este ascuns, iar cererile revin la autentificare.

## Calendar și afișaj

| Sarcină | Setare |
| --- | --- |
| Vizualizare implicită | `$default_view` |
| Început de săptămână | `$weekstarts` |
| În zilele lucrătoare | `$weekdays` |
| Mini calendare | `$display_mincals` |
| Cronologie | `$show_timeline` |
| Formate de dată și oră | `$datetime_formats` |
| Modul chioșc | `$kiosk_mode_enabled` |
| ICU / `strftime` | `$force_strftime = false` |

Eliminați `$clipped`. Vizualizarea lunară folosește în continuare `$clipped_month`.

## Autentificare și acces

| Sarcină | Setare |
| --- | --- |
| Selectați autentificare | `$auth["type"]` |
| Selectați metoda de sesiune | `$auth["session"]` |
| Refuzați accesul deconectat | `$auth['deny_public_access']` |
| Restricționați rezervarea la administratori | `$auth['only_admin_can_book']` |
| Solicitați administratorilor să respecte politica | `$auth['admin_must_obey_policies']` |
| Configurați LDAP | `$ldap_*` setări |
| Configurați SAML | `$auth['saml']` setări |
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Resetarea parolei | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Prima cerere după 24 de ore actualizează profilul. Intervalul 0 dezactivează verificarea. Cu gestionarul intern PHP, MRBS nu criptează sesiunile.

## E-mail

| Sarcină | Setare |
| --- | --- |
| Alegeți metoda de trimitere | `$mail_settings['admin_backend']` |
| Expeditorul | `$mail_settings['from']` |
| Destinatari impliciti | `$mail_settings['recipients']` |
| Rezervarea evenimentelor | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP conexiune | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Atașați iCalendar | `$mail_settings['icalendar']` |

## Rapoarte și export

| Sarcină | Setare |
| --- | --- |
| Interval de raport implicit | `$default_report_days` |
| Separatoare CSV și codificare | `$csv_*` setări |
| Chei de raport public | `$report_keys_enabled`, `$report_keys` |
| Lista permisă pentru zonă publică/sala | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

## Setarea implicită a zonei

`web/areadefaults.inc.php` conține valorile implicite ale zonei noi pentru:

- modul de timp sau perioadă;
- rezoluție și program;
- limitele de avans și de durată;
- limite de utilizare;
- confidențialitate;
- aprobare, memento-uri și confirmare;
- înregistrarea; şi
- tipuri de rezervare.

Configurați zonele existente prin interfața web.

[Politici de rezervare](../admin-guide/booking-policies.md) · `$exempt_types`
