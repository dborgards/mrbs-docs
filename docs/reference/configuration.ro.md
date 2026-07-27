# Referință de configurare

Această pagină asociază sarcinile uzuale cu grupurile de setări relevante din MRBS 1.12.2. Valorile implicite oficiale și explicațiile detaliate se află în `web/systemdefaults.inc.php` și `web/areadefaults.inc.php` din versiunea 1.12.2.

## Setări de bază

| Sarcină | Setare |
| --- | --- |
| Setați fusul orar al instalării | `$timezone` |
| Selectați MySQL sau PostgreSQL | `$dbsys` |
| Configurați accesul la baza de date | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Schimbați prefixul tabelului | `$db_tbl_prefix` |
| Setați comportamentul URL de bază | `$url_base` și setările URL aferente |
| Activați mai multe site-uri | `$multisite` |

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

## E-mail

| Sarcină | Setare |
| --- | --- |
| Alegeți metoda de trimitere | `$mail_settings['admin_backend']` |
| Expeditorul | `$mail_settings['from']` |
| Destinatari impliciti | `$mail_settings['recipients']` |
| Rezervarea evenimentelor | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP conexiune | `$smtp_settings` |
| Atașați iCalendar | `$mail_settings['icalendar']` |

## Rapoarte și export

| Sarcină | Setare |
| --- | --- |
| Interval de raport implicit | `$default_report_days` |
| Separatoare CSV și codificare | `$csv_*` setări |
| Chei de raport public | `$report_keys_enabled`, `$report_keys` |
| Lista permisă pentru zonă publică/camera | `$report_open_areas`, `$report_open_rooms` |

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
