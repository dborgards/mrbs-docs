# Määritysviite

Tämä sivu yhdistää yleiset tehtävät MRBS 1.12.2:n asiaankuuluviin asetusryhmiin. Viralliset oletusarvot ja yksityiskohtaiset kommentit ovat version 1.12.2 tiedostoissa `web/systemdefaults.inc.php` ja `web/areadefaults.inc.php`.

## Perusasetukset

| Tehtävä | Asetus |
| --- | --- |
| Aseta asennuksen aikavyöhyke | `$timezone` |
| Valitse MySQL tai PostgreSQL | `$dbsys` |
| Määritä tietokantakäyttö | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Vaihda taulukon etuliite | `$db_tbl_prefix` |
| Määritä URL-osoitteen peruskäyttäytyminen | `$url_base` ja niihin liittyvät URL-asetukset |
| Ota monisivusto käyttöön | `$multisite` |

## Kalenteri ja näyttö

| Tehtävä | Asetus |
| --- | --- |
| Oletusnäkymä | `$default_view` |
| Viikon alku | `$weekstarts` |
| Työskentely arkipäivisin | `$weekdays` |
| Minikalenterit | `$display_mincals` |
| Aikajana | `$show_timeline` |
| Päivämäärä- ja aikamuodot | `$datetime_formats` |
| Kioskitila | `$kiosk_mode_enabled` |

## Todennus ja pääsy

| Tehtävä | Asetus |
| --- | --- |
| Valitse todennus | `$auth["type"]` |
| Valitse istuntotapa | `$auth["session"]` |
| Estä uloskirjautuneiden käyttäjien pääsy | `$auth['deny_public_access']` |
| Rajoita varaus järjestelmänvalvojille | `$auth['only_admin_can_book']` |
| Vaadi järjestelmänvalvojia noudattamaan käytäntöjä | `$auth['admin_must_obey_policies']` |
| Määritä LDAP | `$ldap_*` asetukset |
| Määritä SAML | `$auth['saml']` asetukset |

## Sähköposti

| Tehtävä | Asetus |
| --- | --- |
| Valitse lähetystapa | `$mail_settings['admin_backend']` |
| Lähettäjä | `$mail_settings['from']` |
| Oletusvastaanottajat | `$mail_settings['recipients']` |
| Varaustapahtumat, joista ilmoitetaan | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP-yhteys | `$smtp_settings` |
| Liitä iCalendar | `$mail_settings['icalendar']` |

## Raportit ja vienti

| Tehtävä | Asetus |
| --- | --- |
| Raportin oletusajanjakso | `$default_report_days` |
| CSV-erottimet ja koodaus | `$csv_*` asetukset |
| Julkiset raporttiavaimet | `$report_keys_enabled`, `$report_keys` |
| Julkisten alueiden ja huoneiden sallittujen kohteiden luettelot | `$report_open_areas`, `$report_open_rooms` |

## Alueen oletusasetukset

`web/areadefaults.inc.php` sisältää uuden alueen oletusasetukset:

- aika- tai jaksotila;
- resoluutio ja aukioloajat;
- ennakko- ja kestorajoitukset;
- käyttörajoitukset;
- yksityisyys;
- hyväksyntä, muistutukset ja vahvistukset;
- rekisteröinti; ja
- varaustyypit.

Määritä olemassa olevat alueet verkkokäyttöliittymän kautta.
