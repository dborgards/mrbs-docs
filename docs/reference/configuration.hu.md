# Konfigurációs hivatkozás

Ez az oldal a gyakori feladatokat leképezi a MRBS 1.12.2 megfelelő beállítási csoportjára. A mérvadó alapértelmezett beállítások és a részletes megjegyzések a `web/systemdefaults.inc.php` és a `web/areadefaults.inc.php` számokban maradnak az 1.12.2-es kiadástól kezdve.

## Alapbeállítások

| Feladat | Beállítás |
| --- | --- |
| Állítsa be a telepítési időzónát | `$timezone` |
| Válassza a MySQL vagy a PostgreSQL lehetőséget | `$dbsys` |
| Konfigurálja az adatbázis-hozzáférést | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| A táblázat előtagjának módosítása | `$db_tbl_prefix` |
| Alap URL-viselkedés beállítása | `$url_base` és a kapcsolódó URL-beállítások |
| Több webhely engedélyezése | `$multisite` |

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

## E-mail

| Feladat | Beállítás |
| --- | --- |
| Háttér kiválasztása | `$mail_settings['admin_backend']` |
| Feladó | `$mail_settings['from']` |
| Alapértelmezett címzettek | `$mail_settings['recipients']` |
| Foglalási események | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP kapcsolat | `$smtp_settings` |
| iCalendar csatolása | `$mail_settings['icalendar']` |

## Jelentések és exportálás

| Feladat | Beállítás |
| --- | --- |
| Alapértelmezett jelentéstartomány | `$default_report_days` |
| CSV elválasztók és kódolás | `$csv_*` beállítások |
| Nyilvános jelentési kulcsok | `$report_keys_enabled`, `$report_keys` |
| Nyilvános területek/helyiségek engedélyezési listája | `$report_open_areas`, `$report_open_rooms` |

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
