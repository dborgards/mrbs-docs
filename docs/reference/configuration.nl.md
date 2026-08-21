# Configuratiereferentie

Deze pagina wijst algemene taken toe aan de relevante instellingengroep in MRBS 1.12.2. De gezaghebbende standaardwaarden en gedetailleerde opmerkingen blijven in `web/systemdefaults.inc.php` en `web/areadefaults.inc.php` uit release 1.12.2.

## Kerninstellingen

| Taak | Instelling |
| --- | --- |
| Stel de installatietijdzone in | `$timezone` |
| Selecteer MySQL of PostgreSQL | `$dbsys` |
| Configureer databasetoegang | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Wijzig het tabelvoorvoegsel | `$db_tbl_prefix` |
| Basis-URL-gedrag instellen | `$url_base` en gerelateerde URL-instellingen |
| Multisite inschakelen | `$multisite` |

## Kalender en display

| Taak | Instelling |
| --- | --- |
| Standaardweergave | `$default_view` |
| Weekstart | `$weekstarts` |
| Doordeweekse dagen werken | `$weekdays` |
| Mini-kalenders | `$display_mincals` |
| Tijdlijn | `$show_timeline` |
| Datum- en tijdformaten | `$datetime_formats` |
| Kioskmodus | `$kiosk_mode_enabled` |

## Authenticatie en toegang

| Taak | Instelling |
| --- | --- |
| Selecteer authenticatie | `$auth["type"]` |
| Selecteer sessiemethode | `$auth["session"]` |
| Uitgelogde toegang weigeren | `$auth['deny_public_access']` |
| Beperk boeking tot beheerders | `$auth['only_admin_can_book']` |
| Vereisen dat beheerders het beleid naleven | `$auth['admin_must_obey_policies']` |
| Configureer LDAP | `$ldap_*` instellingen |
| Configureer SAML | `$auth['saml']` instellingen |

## E-mail

| Taak | Instelling |
| --- | --- |
| Selecteer verzendmethode | `$mail_settings['admin_backend']` |
| Afzender | `$mail_settings['from']` |
| Standaardontvangers | `$mail_settings['recipients']` |
| Evenementen boeken | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP-verbinding | `$smtp_settings` |
| Voeg iCalendar toe | `$mail_settings['icalendar']` |

## Rapporten en exporteren

| Taak | Instelling |
| --- | --- |
| Standaardrapportbereik | `$default_report_days` |
| CSV-scheidingstekens en codering | `$csv_*` instellingen |
| Sleutels voor openbare rapporten | `$report_keys_enabled`, `$report_keys` |
| Toelatingslijst voor openbare ruimtes/ruimtes | `$report_open_areas`, `$report_open_rooms` |

## Standaardwaarden voor gebouw

`web/areadefaults.inc.php` bevat standaardwaarden voor nieuwe gebouwen voor:

- tijd- of periodemodus;
- resolutie en openingstijden;
- voorschot- en looptijdlimieten;
- gebruikslimieten;
- privacy;
- goedkeuring, herinneringen en bevestiging;
- registratie; en
- boekingstypes.

Configureer bestaande gebouwen via de webinterface.
