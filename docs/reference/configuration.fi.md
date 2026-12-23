# Määritysviite

Tämä sivu yhdistää yleiset tehtävät MRBS 1.14.2:n asiaankuuluviin asetusryhmiin. Viralliset oletusarvot ja yksityiskohtaiset kommentit ovat version 1.14.2 tiedostoissa `web/systemdefaults.inc.php` ja `web/areadefaults.inc.php`.

## Perusasetukset

| Tehtävä | Asetus |
| --- | --- |
| Aseta asennuksen aikavyöhyke | `$timezone` |
| Valitse MySQL tai PostgreSQL | `$dbsys` |
| Määritä tietokantakäyttö | `$db_host`, `$db_port`, `$db_database`, `$db_login`, `$db_password` |
| Vaihda taulukon etuliite | `$db_tbl_prefix` |
| Määritä URL-osoitteen peruskäyttäytyminen | `$url_base` ja niihin liittyvät URL-asetukset |
| Ota monisivusto käyttöön | `$multisite` |
| OPcache | `$debug_opcache_reset = false` (`$debug`) |

[Salasanan palautus](../authentication/database.md)

Kun käytössä on `db`, salasanan palautus edellyttää, että `$url_base` sisältää koko julkisen URL-osoitteen protokollasta palvelinnimeen ja polkuun. Muuten linkki piilotetaan ja pyynnöt ohjataan kirjautumissivulle.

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
| ICU / `strftime` | `$force_strftime = false` |

Poista `$clipped`. Kuukausinäkymä käyttää edelleen asetusta `$clipped_month`.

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
| `auth_basic` | `$auth['auth_basic']['passwd_file']` |
| `ext`, `nw` | `$auth['prog']`, `$auth['params']` |
| `db` | `$auth['db']['unique_email'] = false` |
| `db` · Salasanan palautus | `$auth['db']['reset_key_expiry'] = 86400` |
| `php` | `$auth['session_php']['user_refresh_interval'] = 86400` |
| `php` | `$auth['session_php']['use_internal_php_handler'] = false` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['secret'] = ''` |
| [`cookie`](../admin-guide/config-file.md#session-cookie) | `$auth['session_cookie']['include_ip'] = true` |
| [GET / POST](../operations/security.md#credentials) | `$auth['log_credentials'] = false` |
| [`config`](../authentication/index.md) | `$auth['user'] = []` |
| [LDAP](../authentication/ldap.md) | `$ldap_host`, `$ldap_tls`, `$ldap_allow_insecure_auth = false` |
| [POP3](../authentication/external.md) | `$pop3_host`, `$pop3_port`, `$pop3_allow_insecure_auth = false` |
| [`check_language.php`](../admin-guide/text-and-translations.md) | `$auth['check_language_users'] = []`, `MRBS_CHECK_LANGUAGE_USERS` (Docker) |

Ensimmäinen pyyntö 24 tunnin jälkeen päivittää profiilin. Arvo 0 poistaa päivityksen käytöstä. Kun käytössä on PHP:n sisäinen käsittelijä, MRBS ei salaa istuntotietoja.

## Sähköposti

| Tehtävä | Asetus |
| --- | --- |
| Valitse lähetystapa | `$mail_settings['admin_backend']` |
| Lähettäjä | `$mail_settings['from']` |
| Oletusvastaanottajat | `$mail_settings['recipients']` |
| Varaustapahtumat, joista ilmoitetaan | `$mail_settings['on_new']`, `on_change`, `on_delete` |
| SMTP-yhteys | `$smtp_settings` |
| [SMTP](../admin-guide/email.md) | `$smtp_settings['secure']`, `$smtp_settings['allow_insecure_auth'] = false` |
| Liitä iCalendar | `$mail_settings['icalendar']` |

## Raportit ja vienti

| Tehtävä | Asetus |
| --- | --- |
| Raportin oletusajanjakso | `$default_report_days` |
| CSV-erottimet ja koodaus | `$csv_*` asetukset |
| Julkiset raporttiavaimet | `$report_keys_enabled`, `$report_keys` |
| Julkisten alueiden ja huoneiden sallittujen kohteiden luettelot | `$report_open_areas`, `$report_open_rooms` |
| `report.php` · GET | `$report_unauthenticated_get_enabled = false` |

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

[Varauskäytännöt](../admin-guide/booking-policies.md) · `$exempt_types`
