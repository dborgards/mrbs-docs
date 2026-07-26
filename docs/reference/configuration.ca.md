# Referència de configuració

Aquesta pàgina assigna tasques comunes al grup de configuració rellevant a MRBS 1.12.2. Els valors predeterminats i els comentaris detallats es mantenen `web/systemdefaults.inc.php` i `web/areadefaults.inc.php` a partir de la versió 1.12.2.

## Configuració bàsica

| Tasca | Configuració |
| --- | --- |
| Estableix la zona horària de la instal·lació | `$timezone` |
| Seleccioneu MySQL o PostgreSQL | `$dbsys` |
| Configura l'accés a la base de dades | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Canvia el prefix de la taula | `$db_tbl_prefix` |
| Estableix el comportament de l'URL bàsic | `$url_base` i la configuració d'URL relacionada |
| Habilita multilloc | `$multisite` |

## Calendari i visualització

| Tasca | Configuració |
| --- | --- |
| Vista per defecte | `$default_view` |
| Inici de setmana | `$weekstarts` |
| Treballar els dies laborables | `$weekdays` |
| Mini calendaris | `$display_mincals` |
| Cronologia | `$show_timeline` |
| Formats de data i hora | `$datetime_formats` |
| Mode quiosc | `$kiosk_mode_enabled` |

## Autenticació i accés

| Tasca | Configuració |
| --- | --- |
| Seleccioneu autenticació | `$auth["type"]` |
| Seleccioneu el mètode de sessió | `$auth["session"]` |
| Denega l'accés tancat | `$auth['deny_public_access']` |
| Restringeix la reserva als administradors | `$auth['only_admin_can_book']` |
| Exigir que els administradors compleixin la política | `$auth['admin_must_obey_policies']` |
| Configura LDAP | `$ldap_*` configuracions |
| Configura SAML | `$auth['saml']` configuracions |

## Correu electrònic

| Tasca | Configuració |
| --- | --- |
| Seleccioneu el backend | `$mail_settings['admin_backend']` |
| Remitent | `$mail_settings['from']` |
| Destinataris per defecte | `$mail_settings['recipients']` |
| Reserva d'esdeveniments | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| Connexió SMTP | `$smtp_settings` |
| Adjunta iCalendar | `$mail_settings['icalendar']` |

## Informes i exportació

| Tasca | Configuració |
| --- | --- |
| Interval d'informe predeterminat | `$default_report_days` |
| Separadors CSV i codificació | `$csv_*` configuracions |
| Claus d'informe públic | `$report_keys_enabled`, `$report_keys` |
| Llista d'habitacions/zones públiques | `$report_open_areas`, `$report_open_rooms` |

## Per defecte de l'àrea

`web/areadefaults.inc.php` conté els valors predeterminats d'àrea nova per a:

- mode de temps o període;
- resolució i horari d'obertura;
- límits d'avançament i durada;
- límits d'ús;
- privadesa;
- aprovació, recordatoris i confirmació;
- registre; i
- tipus de reserva.

Configureu les àrees existents mitjançant la interfície web.
