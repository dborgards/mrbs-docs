# MRBS 1.14.2 bertsioaren oharrak

[Berritzea](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Cookie bidezko saioak](../operations/upgrading.md#cookie-upgrade) · MRBSk ez dio jaramonik egiten lehengo sinadura-gako ezagunari, eta cookie bidezko saioak bezeroaren IP helbideari lotzen dizkio lehenespenez.
- Cookie bidezko saio bakoitzak bere iraungitze-ordua gordetzen du. Saioa gordetzean ez da errenkada gehiagorik gehitzen `variables` taulan.
- [Multisite](../operations/multisite.md) · Eman direktorio bakar baten izena `site` parametroan. MRBSk HTTP 403 itzultzen du `.` edo `..` balioetarako eta `/`, `\` edo byte nulua duten izenetarako.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · Lehenespenez, MRBSk erabiltzaile-izenak, pasahitzak eta pasahitzak berrezartzeko eta txostenak ikusteko gakoak ezkutatzen ditu errore-erregistroko GET eta POST datuetan.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Egutegia URL bidez inportatzea](../operations/upgrading.md#calendar-url) · Erabili behin betiko HTTP edo HTTPS URLa. Ostalari-izenak IP helbide publikoetara soilik jo behar du, eta web-zerbitzariak ostalariarekin zuzenean konektatu ahal izan behar du. MRBSk ez ditu birbideratzeak jarraitzen.
- MRBSk blokeatu egiten ditu saioa hasteko esteka manipulatuen bidez beste webgune batzuetara egindako birbideratzeak.
- Erabiltzaileen administratzaileek ezin dituzte beren sarbide-maila baino maila handiagoko kontuak editatu.
- Xehetasunak posta elektronikoz bidali aurretik, MRBSk jatorrizko erreserba editatzeko baimena egiaztatzen du. Aldaketa deseginez gero, zain dauden jakinarazpenak baztertzen ditu.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Eremu eta gela berriei eta gertaera kopuruari buruzko inportazio-mezuek MessageFormatter erabiltzen dute orain. ICUren apostrofoen sintaxiak `intl` gabe ere funtzionatzen du.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Bertsio honek XSS ahuleziak konpontzen ditu egutegiak inportatzean agertzen diren mezuetan eta DataTables-en inprimatze-ikuspegian.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- [`config`](../authentication/index.md) metodoak jada ez dakar adibideko konturik. Zehaztu zure erabiltzaileak `config.inc.php` fitxategiko `$auth['user']` aldagaian.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Pasahitz bidezko [LDAP](../authentication/ldap.md) autentifikazioak LDAPS edo StartTLS behar du lehenespenez. StartTLS negoziazioak huts egiten badu, konexioa beti baztertzen da.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) bidezko USER/PASS autentifikazioak konexio zifratua behar du lehenespenez.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- Autentifikazioa erabiltzen duen [SMTP](../admin-guide/email.md) konexioak TLS behar du lehenespenez. `$smtp_settings['secure']` hutsik badago, STARTTLS erabiltzen da.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Kendu `checklang.php` fitxategiaren kopia zaharrak web-direktoriotik. Exekutatu [`check_language.php`](../admin-guide/text-and-translations.md) probako kopia batean. `$auth['check_language_users']` zerrendako administratzaileek soilik dute sarbidea.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Erreserba-mugei, izen-emate kopuruari eta pasahitza berrezartzeari buruzko mezuek MessageFormatter erabiltzen dute orain. `$vocab_override` aldagaiko `sprintf` eredu zaharrek funtzionatzen dute oraindik, baina izendun balioekin sintaxi zaharkituaren abisua ematen dute.
- Gorde `$db_login` eta `$db_password` web-erroaren kanpoko fitxategi batean. Kargatu fitxategia [`config.inc.php`](../admin-guide/config-file.md) fitxategitik bide absolutua erabiliz.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Egutegia inportatzean, MRBS sistemak fitxategi-izenak kodetzen ditu erakutsi aurretik XSS erasoak saihesteko. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Datu-baseko transakzio batek eragotzi egiten du aldibereko eskaerek baliabide bera ordu berean bi aldiz erreserbatzea.
- Erreserba mota aldatzean, formularioak gehieneko iraupena egiaztatzen du berriro. Zehaztu salbuespenak bereizita orduetarako eta aldietarako.
- PostgreSQL erabiliz baliabideen izenak alda daitezke berriz. Eremuko erroreek zuzen erakusten dituzte karaktere bereziak. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- `ext` eta `nw` erabiltzean, eman zuriuneak dituzten argumentuak array batean. Kateak zuriuneetan banatzen dira, baita komatxoen barruan ere.
- Kendu `$clipped`. Hileko ikuspegiak `$clipped_month` erabiltzen jarraitzen du.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Gorde ordezkapen-markak](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- `db` erabiltzean, pasahitza berrezartzeko, ezarri URL publiko osoa `$url_base` aldagaian, protokoloa, ostalaria eta bidea barne. Bestela, esteka ezkutatu eta eskaerak saioa hasteko orrira bideratzen dira. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- CSV esportazioak apostrofoa gehitzen die `=`, `+`, `-`, `@`, `TAB`, `CR` karaktereekin hasten diren testuei. Zenbakiak ez dira aldatzen. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Erreserba-administratzaileek soilik eska dezakete informazio gehiago. Erabiltzaileek beren erreserben abisuak soilik bidal ditzakete. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
