# MRBS Opombe ob izdaji 1.14.2

[Nadgradnja](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Seje s piškotki](../operations/upgrading.md#cookie-upgrade) · MRBS prezre stari javno znani podpisni ključ in seje s piškotki privzeto poveže z naslovom IP odjemalca.
- Vsaka seja s piškotki ohrani svoj čas poteka. Shranjevanje seje v tabelo `variables` ne dodaja več vrstic.
- [Multisite](../operations/multisite.md) · Za `site` navedite ime enega imenika. Za `.`, `..` ali imena z `/`, `\` ali ničelnim bajtom MRBS vrne HTTP 403.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · MRBS v dnevniku napak privzeto prikrije uporabniška imena, gesla ter ključe za ponastavitev gesel in poročila v podatkih GET in POST.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Uvoz koledarja prek naslova URL](../operations/upgrading.md#calendar-url) · Uporabite končni naslov URL s protokolom HTTP ali HTTPS. Ime gostitelja mora kazati le na javne naslove IP, spletni strežnik pa mora imeti neposreden dostop do gostitelja. MRBS ne sledi preusmeritvam.
- MRBS preprečuje preusmeritve na druga spletna mesta prek prirejenih povezav za prijavo.
- Skrbniki uporabnikov ne morejo urejati računov z višjo ravnjo dostopa od svoje.
- MRBS pred pošiljanjem podrobnosti po e-pošti preveri pravico do urejanja izvirne rezervacije. Ob razveljavitvi spremembe zavrže čakajoča obvestila.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Sporočila ob uvozu o novih območjih, sobah in številu dogodkov zdaj uporabljajo MessageFormatter. Skladnja ICU za opuščaje deluje tudi brez `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Ta različica odpravlja ranljivosti XSS v sporočilih pri uvozu koledarja in v pogledu za tiskanje v DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Metoda [`config`](../authentication/index.md) ne vključuje več vzorčnih računov. V datoteki `config.inc.php` vnesite svoje uporabnike v `$auth['user']`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Prijava v [LDAP](../authentication/ldap.md) z geslom privzeto zahteva LDAPS ali StartTLS. Če StartTLS ne uspe, se povezava vedno zavrne.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) z USER/PASS privzeto zahteva šifrirano povezavo.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) s preverjanjem pristnosti privzeto zahteva TLS. Če je `$smtp_settings['secure']` prazen, se uporabi STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Iz spletnega imenika odstranite stare kopije datoteke `checklang.php`. Zaženite [`check_language.php`](../admin-guide/text-and-translations.md) na preizkusni kopiji. Dostop imajo samo skrbniki na seznamu `$auth['check_language_users']`.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Sporočila o omejitvah rezervacij, številu prijavljenih in ponastavitvi gesla zdaj uporabljajo MessageFormatter. Starejši vzorci `sprintf` v `$vocab_override` še delujejo, vendar pri poimenovanih vrednostih sprožijo opozorilo o zastareli skladnji.
- Shranite `$db_login` in `$db_password` v datoteko zunaj korenskega imenika spletnega mesta. Vključite jo v [`config.inc.php`](../admin-guide/config-file.md) z absolutno potjo.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Pri uvozu koledarja MRBS pred prikazom kodira imena datotek za zaščito pred XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Transakcija v podatkovni zbirki prepreči dvojno rezervacijo iste sobe ob istem času pri sočasnih zahtevah.
- Ob spremembi vrste rezervacije obrazec znova preveri najdaljše trajanje. Izjeme za ure in obdobja določite ločeno.
- S PostgreSQL je spet mogoče preimenovati sobe. Napake območja pravilno prikazujejo posebne znake. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Pri `ext` in `nw` argumente s presledki podajte v polju. Nizi se razdelijo pri presledkih tudi znotraj narekovajev.
- Odstranite `$clipped`. Mesečni pogled še vedno uporablja `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Ohranite nadomestne oznake](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Za ponastavitev gesla pri `db` v `$url_base` vnesite celoten javni URL s protokolom, gostiteljem in potjo. Sicer se povezava skrije, zahteve pa se preusmerijo na prijavo. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Izvoz CSV pred besedilo, ki se začne z znakom `=`, `+`, `-`, `@`, `TAB`, `CR`, doda opuščaj. Števila se ne spremenijo. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Dodatne informacije lahko zahtevajo le skrbniki rezervacij. Uporabniki lahko pošiljajo opomnike samo za lastne rezervacije. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
