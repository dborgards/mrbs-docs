# Konfigurazioaren erreferentzia

Orrialde honek ohiko zereginak MRBS 1.12.2 bertsioaren ezarpen-taldeekin lotzen ditu. Balio lehenetsi autoritatiboak eta azalpen zehatzak 1.12.2 bertsioaren `web/systemdefaults.inc.php` eta `web/areadefaults.inc.php` fitxategietan daude.

## Oinarrizko ezarpenak

| Zeregin | Ezarpena |
| --- | --- |
| Ezarri instalazioaren ordu-zona | `$timezone` |
| Hautatu MySQL edo PostgreSQL | `$dbsys` |
| Konfiguratu datu-baserako sarbidea | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Aldatu taularen aurrizkia | `$db_tbl_prefix` |
| Ezarri oinarrizko URL portaera | `$url_base` eta erlazionatutako URL ezarpenak |
| Gaitu gune anitzeko modua | `$multisite` |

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

## Posta elektronikoa

| Zeregin | Ezarpena |
| --- | --- |
| Hautatu bidalketa-metodoa | `$mail_settings['admin_backend']` |
| Bidaltzailea | `$mail_settings['from']` |
| Hartzaileak lehenetsiak | `$mail_settings['recipients']` |
| Erreserba-gertaerak | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP konexioa | `$smtp_settings` |
| Erantsi iCalendar | `$mail_settings['icalendar']` |

## Txostenak eta esportazioa

| Zeregin | Ezarpena |
| --- | --- |
| Txostenen barruti lehenetsia | `$default_report_days` |
| CSV bereizleak eta kodeketa | `$csv_*` ezarpenak |
| Txosten publikoaren gakoak | `$report_keys_enabled`, `$report_keys` |
| Eremu publiko/gela baimenduen zerrenda | `$report_open_areas`, `$report_open_rooms` |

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
