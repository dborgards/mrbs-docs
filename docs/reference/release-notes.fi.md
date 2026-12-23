# MRBS 1.14.2:n julkaisutiedot

[Päivittäminen](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Evästeistunnot](../operations/upgrading.md#cookie-upgrade) · MRBS ohittaa vanhan, yleisesti tunnetun allekirjoitusavaimen ja sitoo evästeistunnot oletuksena asiakkaan IP-osoitteeseen.
- Jokainen evästeistunto säilyttää oman vanhenemisaikansa. Istunnon tallentaminen ei enää lisää rivejä tauluun `variables`.
- [Multisite](../operations/multisite.md) · Anna parametrille `site` yhden hakemiston nimi. MRBS palauttaa HTTP 403 -virheen arvoille `.` ja `..` sekä nimille, joissa on `/`, `\` tai nollatavu.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · MRBS peittää oletuksena virhelokin GET- ja POST-tiedoista käyttäjänimet, salasanat sekä salasanan palautusavaimet ja raporttiavaimet.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Kalenterin tuonti URL-osoitteesta](../operations/upgrading.md#calendar-url) · Käytä lopullista HTTP- tai HTTPS-osoitetta. Palvelinnimi saa viitata vain julkisiin IP-osoitteisiin, ja verkkopalvelimen on saatava suora yhteys kohteeseen. MRBS ei seuraa uudelleenohjauksia.
- MRBS estää muokattujen kirjautumislinkkien kautta tehdyt uudelleenohjaukset muille sivustoille.
- Käyttäjien ylläpitäjät eivät voi muokata tilejä, joiden käyttöoikeustaso on heidän omaansa korkeampi.
- MRBS tarkistaa oikeuden muokata alkuperäistä varausta ennen tietojen lähettämistä sähköpostitse. Jos muutos perutaan, jonossa olevat ilmoitukset poistetaan.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Uusia alueita, huoneita ja tapahtumamääriä koskevat tuontiviestit käyttävät nyt MessageFormatteria. ICU:n heittomerkkisyntaksi toimii myös ilman `intl`-laajennusta.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Versio korjaa XSS-haavoittuvuuksia kalenterin tuontiviesteissä ja DataTables-tulostusnäkymässä.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Menetelmä [`config`](../authentication/index.md) ei enää sisällä esimerkkitilejä. Määritä omat käyttäjät tiedoston `config.inc.php` kohdassa `$auth['user']`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Salasanalla tehtävä [LDAP](../authentication/ldap.md)-todennus vaatii oletuksena LDAPS- tai StartTLS-yhteyden. Jos StartTLS epäonnistuu, yhteys hylätään aina.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3):n USER/PASS-todennus vaatii oletuksena salatun yhteyden.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Todennettu [SMTP](../admin-guide/email.md) vaatii oletuksena TLS-salauksen. Jos `$smtp_settings['secure']` on tyhjä, käytössä on STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Poista tiedoston `checklang.php` vanhat kopiot verkkohakemistosta. Suorita [`check_language.php`](../admin-guide/text-and-translations.md) testikopiossa. Vain luettelossa `$auth['check_language_users']` mainitut ylläpitäjät voivat käyttää sitä.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Varausrajoja, ilmoittautuneiden määrää ja salasanan palautusta koskevissa viesteissä käytetään nyt MessageFormatter-malleja. Asetuksen `$vocab_override` vanhat `sprintf`-mallit toimivat edelleen, mutta nimetyt arvot aiheuttavat varoituksen vanhentuneesta syntaksista.
- Tallenna `$db_login` ja `$db_password` tiedostoon verkkojuuren ulkopuolelle. Lataa tiedosto kohdassa [`config.inc.php`](../admin-guide/config-file.md) käyttäen absoluuttista polkua.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Kalenterin tuonnissa MRBS koodaa tiedostonimet ennen näyttämistä XSS-hyökkäysten torjumiseksi. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Tietokantatapahtuma estää samanaikaisia pyyntöjä varaamasta samaa tilaa kahdesti samaan aikaan.
- Lomake tarkistaa enimmäiskeston uudelleen, kun varaustyyppi vaihtuu. Määritä poikkeukset erikseen kellonajoille ja jaksoille.
- Tilojen nimeäminen uudelleen toimii taas PostgreSQL-tietokannassa. Alueiden virheilmoitukset näyttävät erikoismerkit oikein. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Anna välilyöntejä sisältävät argumentit taulukkona menetelmissä `ext` ja `nw`. Merkkijonot jaetaan tyhjemerkkien kohdalta myös lainausmerkkien sisällä.
- Poista `$clipped`. Kuukausinäkymä käyttää edelleen asetusta `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Säilytä muotoilumääreet](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Kun käytössä on `db`, salasanan palautus edellyttää, että `$url_base` sisältää koko julkisen URL-osoitteen protokollasta palvelinnimeen ja polkuun. Muuten linkki piilotetaan ja pyynnöt ohjataan kirjautumissivulle. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- CSV-vienti lisää heittomerkin tekstin eteen, jos teksti alkaa merkillä `=`, `+`, `-`, `@`, `TAB`, `CR`. Numerot eivät muutu. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Vain varausten ylläpitäjät voivat pyytää lisätietoja. Käyttäjät voivat lähettää muistutuksia vain omista varauksistaan. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
