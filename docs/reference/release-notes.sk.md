# Poznámky k vydaniu MRBS 1.14.2

[Inovácia](../operations/upgrading.md) · [`NEWS.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/NEWS.md) · [`UPGRADE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/UPGRADE.md)

## [1.14.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.2) · 2026-12-23

- [Relácie s cookies](../operations/upgrading.md#cookie-upgrade) · MRBS ignoruje pôvodný verejne známy podpisový kľúč a predvolene viaže relácie s cookies na IP adresu klienta.
- Každá relácia s cookies si zachová vlastný čas vypršania. Pri ukladaní relácie už v tabuľke `variables` nepribúdajú riadky.
- [Multisite](../operations/multisite.md) · Pre `site` zadajte názov jediného adresára. Pre `.`, `..` alebo názvy obsahujúce `/`, `\` či nulový bajt vráti MRBS HTTP 403.
- [`$auth['log_credentials']`](../operations/security.md#credentials) · MRBS predvolene maskuje v denníku chýb používateľské mená, heslá a kľúče na obnovu hesla a pre zostavy v údajoch GET a POST.

## [1.14.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.1) · 2026-12-23

- [Import kalendára z URL](../operations/upgrading.md#calendar-url) · Použite konečnú URL adresu s protokolom HTTP alebo HTTPS. Názov hostiteľa musí odkazovať len na verejné IP adresy a webový server sa k nemu musí pripojiť priamo. MRBS nesleduje presmerovania.
- MRBS blokuje presmerovania na iné weby cez upravené prihlasovacie odkazy.
- Správcovia používateľov nemôžu upravovať účty s vyššou úrovňou prístupu, než majú sami.
- Pred odoslaním podrobností e-mailom MRBS overí oprávnenie upraviť pôvodnú rezerváciu. Pri vrátení zmeny zahodí čakajúce oznámenia.
- [`$vocab_override`](../admin-guide/text-and-translations.md#calendar-messages) · Správy importu o nových oblastiach, miestnostiach a počtoch udalostí teraz používajú MessageFormatter. Syntax apostrofov ICU funguje aj bez `intl`.

## [1.14.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.14.0) · 2026-12-20

- Táto verzia opravuje chyby XSS v správach pri importe kalendára a v náhľade tlače DataTables.
  [GHSA-3633-4299-j7gp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-3633-4299-j7gp) · [GHSA-42mr-63hc-3hhv](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42mr-63hc-3hhv)
- Metóda [`config`](../authentication/index.md) už neobsahuje vzorové účty. V súbore `config.inc.php` nastavte vlastných používateľov v `$auth['user']`.
  [GHSA-jvcm-rprf-v8w7](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-jvcm-rprf-v8w7)
- Prihlásenie do [LDAP](../authentication/ldap.md) pomocou hesla predvolene vyžaduje LDAPS alebo StartTLS. Ak StartTLS zlyhá, spojenie sa vždy odmietne.
  [GHSA-hrcp-5jwx-32hx](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-hrcp-5jwx-32hx) · [GHSA-xggv-4m88-cf5m](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-xggv-4m88-cf5m)
- [POP3](../authentication/external.md#pop3) s USER/PASS predvolene vyžaduje šifrované spojenie.
  [GHSA-956r-34r9-jw6q](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-956r-34r9-jw6q) · [GHSA-42hc-9jg8-4w97](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-42hc-9jg8-4w97)
- [SMTP](../admin-guide/email.md) s overením predvolene vyžaduje TLS. Ak je `$smtp_settings['secure']` prázdne, použije sa STARTTLS.
  [GHSA-4f28-36q2-hxv8](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-4f28-36q2-hxv8)
- Odstráňte z webového adresára staré kópie `checklang.php`. Spustite [`check_language.php`](../admin-guide/text-and-translations.md) na testovacej kópii. Prístup majú iba správcovia uvedení v `$auth['check_language_users']`.
  [GHSA-rc79-2mv6-326g](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rc79-2mv6-326g)
- Docker · `MRBS_CHECK_LANGUAGE_USERS` → `$auth['check_language_users']`
- Správy o limitoch rezervácií, počte prihlásených a obnovení hesla teraz používajú MessageFormatter. Staršie vzory `sprintf` v `$vocab_override` naďalej fungujú, ale pri pomenovaných hodnotách vyvolajú upozornenie na zastaranú syntax.
- Uložte `$db_login` a `$db_password` do súboru mimo koreňového adresára webu. Načítajte ho v [`config.inc.php`](../admin-guide/config-file.md) pomocou absolútnej cesty.
- Guzzle 7.19.1 · Promises 2.6.2 · PSR-7 2.13.8

## [1.13.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.3) · 2026-12-12

- Pri importe kalendára MRBS pred zobrazením ošetrí názvy súborov proti útokom XSS. [GHSA-8qjw-vcf5-8xfp](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-8qjw-vcf5-8xfp)
- Databázová transakcia zabráni dvojitej rezervácii rovnakej miestnosti na rovnaký čas pri súbežných požiadavkách.
- Po zmene typu rezervácie formulár znova overí maximálne trvanie. Výnimky pre čas a obdobia nastavte samostatne.
- V PostgreSQL možno opäť premenovať miestnosť. Chyby oblasti zobrazujú špeciálne znaky správne. [#4097](https://github.com/meeting-room-booking-system/mrbs-code/issues/4097)
- PHPMailer 7.5.0 · DataTables 3.1.6 · Buttons 4.1.4

## [1.13.2](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.2) · 2026-11-28

- NetWare (`nw`) · [GHSA-r36v-wm3p-29q6](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r36v-wm3p-29q6)
- POP3 · [GHSA-r4hh-fv49-vh6c](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r4hh-fv49-vh6c)
- Pre `ext` a `nw` zadajte argumenty s medzerami v poli. Reťazce sa delia podľa bielych znakov aj v úvodzovkách.
- Odstráňte `$clipped`. Mesačné zobrazenie stále používa `$clipped_month`.

## [1.13.1](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.1) · 2026-11-21

- MessageFormatter · [Zachovajte substitučné markery](../admin-guide/text-and-translations.md)
- [`$auth['session_php']['use_internal_php_handler']`](../admin-guide/config-file.md)

## [1.13.0](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.13.0) · 2026-11-12

- Na obnovenie hesla pri `db` nastavte v `$url_base` úplnú verejnú adresu URL s protokolom, hostiteľom a cestou. Inak sa odkaz skryje a požiadavky sa presmerujú na prihlásenie. [GHSA-73cv-hx7f-9v27](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27)
- Export CSV pridá pred text začínajúci znakom `=`, `+`, `-`, `@`, `TAB`, `CR` apostrof. Čísla zostanú nezmenené. [GHSA-9rvp-v4ff-wpwr](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-9rvp-v4ff-wpwr)
- Ďalšie informácie môžu žiadať len správcovia rezervácií. Bežní používatelia môžu posielať pripomienky iba k vlastným rezerváciám. [GHSA-rgxh-mqpj-353h](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-rgxh-mqpj-353h)
- LDAP · `ldap_escape()` · [GHSA-r543-f38c-cq6v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-r543-f38c-cq6v)

## [1.12.3](https://github.com/meeting-room-booking-system/mrbs-code/releases/tag/v1.12.3) · 2026-11-07

- `ext` · [GHSA-m25x-gcj8-36f9](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-m25x-gcj8-36f9)
- XSS · [GHSA-5wqw-q7gh-j65v](https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-5wqw-q7gh-j65v)
- [`$auth['db']['unique_email']`](../authentication/database.md)
- [`$auth['session_php']['user_refresh_interval']`](../admin-guide/config-file.md)
